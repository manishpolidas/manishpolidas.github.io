// Forms: fill the boxes of a PDF form, or draw new ones on a page.
import { el, uid, L, UserError, openLib, savePdf, stdFont, encodable, visual, unitOf, plural, stem, out, toBytes, FAM } from "./core.js";
import { field, handTo, saveAs, toast } from "./ui.js";
import { viewer, editor, desk, wrap } from "./editor.js";
import { wordsOver, unseenFont } from "./unseen.js";
import { details } from "./details-fill.js";

const clean = (s) => s.replace(/\r\n?/g, "\n"), boxes = (n) => plural(n, "box").replace(/boxs$/, "boxes"), full = (v) => (Array.isArray(v) ? v.length > 0 : !!v);
/** Draw a value the built-in fonts cannot write (Hindi, ₹ ...) as a sharp picture, used as the look of the form box. The same words lie over it unseen, so they can still be found when the form is made final. */
async function picture(doc, w, text, { size, align = 0, multi, fam = "sans", color = "#000000" }) {
  const ctx = doc.context, r = w.getRectangle(), ac = w.getAppearanceCharacteristics(), R = ac?.getRotation() || 0, turn = R % 180 !== 0, W = turn ? r.height : r.width, H = turn ? r.width : r.height, k = 4;
  const c = el("canvas", { width: Math.max(1, Math.min(8000, Math.round(W * k))), height: Math.max(1, Math.min(8000, Math.round(H * k))) }), g = c.getContext("2d"), ls = multi ? wrap({ fam, size, text: clean(text), fix: true, w: W - 4 }) : [clean(text).replace(/\n/g, " ")];
  g.scale(c.width / W, c.height / H); g.font = `${size}px ${FAM[fam][4]}`; g.fillStyle = color; g.textAlign = ["left", "center", "right"][align]; g.textBaseline = multi ? "alphabetic" : "middle";
  const x = [2, W / 2, W - 2][align]; ls.forEach((l, i) => g.fillText(l, x, multi ? 2 + size * (0.95 + i * 1.2) : H / 2 + size * 0.05));
  let over = ""; if (text.trim()) { const up = () => g.measureText("x").fontBoundingBoxAscent, mid = up(); g.textBaseline = "alphabetic"; const low = multi ? 0 : up() - mid; for (const [i, l] of ls.entries()) if (l.trim()) over += await wordsOver(doc, l, { size, x: x - (g.measureText(l).width * align) / 2, y: H - (multi ? 2 + size * (0.95 + i * 1.2) : H / 2 + size * 0.05 + low), room: W, fam: FAM[fam][4] }); }
  const im = await doc.embedPng(await toBytes(c)), bg = ac?.getBackgroundColor(), bc = ac?.getBorderColor(), bw = bc?.length ? w.getBorderStyle()?.getWidth() ?? 1 : 0, col = (a, line) => a.join(" ") + " " + (line ? { 1: "G", 3: "RG", 4: "K" } : { 1: "g", 3: "rg", 4: "k" })[a.length];
  const s = `${bg?.length ? `q ${col(bg)} 0 0 ${W} ${H} re f Q ` : ""}${bw ? `q ${col(bc, true)} ${bw} w ${bw / 2} ${bw / 2} ${W - bw} ${H - bw} re S Q ` : ""}/Tx BMC q ${W} 0 0 ${H} 0 0 cm /Im Do Q ${over}EMC`;
  const m = R === 90 ? [0, 1, -1, 0, H, 0] : R === 180 ? [-1, 0, 0, -1, W, H] : R === 270 ? [0, -1, 1, 0, 0, W] : [1, 0, 0, 1, 0, 0];
  w.setNormalAppearance(ctx.register(ctx.flateStream(s, { Type: "XObject", Subtype: "Form", BBox: [0, 0, W, H], Matrix: m, Resources: { XObject: { Im: im.ref }, ...(over && { Font: { Unseen: (await unseenFont(doc)).ref } }) } })));
}
const sizeOf = (f) => { try { const m = /(-?\d*\.?\d+)\s+Tf/.exec(f.acroField.getDefaultAppearance() || f.acroField.getWidgets()[0]?.getDefaultAppearance() || ""); return m ? Math.abs(+m[1]) : 0; } catch { return 0; } };
const autoSize = (f, h, multi) => sizeOf(f) || (multi ? 11 : Math.max(5, Math.min(12, h * 0.66)));
/** Refresh how a text-like box looks, whatever the script. True when a built-in font was enough. */
async function look(doc, f, text, multi, align = 0) {
  const font = await stdFont(doc, "sans"), ws = f.acroField.getWidgets(), size = autoSize(f, ws[0]?.getRectangle().height || 14, multi);
  if (encodable(font, clean(text).replace(/\n/g, ""))) { try { if (!sizeOf(f)) f.setFontSize(size); } catch {} f.updateAppearances(font); return true; }
  for (const w of ws) await picture(doc, w, text, { size, multi, align });
  return false;
}

/* ---------- Reading the form ---------- */
/** Which boxes can a person see? A form from a stranger may hold boxes that are hidden, off the page, tiny or under another box, to catch what is filled in. at: widget -> {p, z: its place in the page's list}. Returns widget -> true|false. */
function sight(P, doc, form, at) {
  const N = (s) => P.PDFName.of(s), res = new Map(), D = doc.catalog.lookup(N("OCProperties"))?.lookup?.(N("D")), refs = (k) => { const a = D?.lookup?.(N(k)); return new Set(a instanceof P.PDFArray ? a.asArray().map(String) : []); }, off = refs("OFF"), on = refs("ON"), base = String(D?.lookup?.(N("BaseState")) || "");
  const dark = (ref) => { const g = doc.context.lookup(ref); if (!(g instanceof P.PDFDict)) return false; if (g.lookup(N("Type")) === N("OCMD")) { const l = g.get(N("OCGs")), a = doc.context.lookup(l); return (a instanceof P.PDFArray ? a.asArray() : l ? [l] : []).some(dark); } const v = g.lookup(N("Usage"))?.lookup?.(N("View"))?.lookup?.(N("ViewState")); return off.has(String(ref)) || (base === "/OFF" && !on.has(String(ref))) || String(v || "") === "/OFF"; };
  const pages = doc.getPages().map((p) => { const a = p.getCropBox(), b = p.getMediaBox(), x = Math.max(a.x, b.x), y = Math.max(a.y, b.y); return { x, y, w: Math.min(a.x + a.width, b.x + b.width) - x, h: Math.min(a.y + a.height, b.y + b.height) - y, l: [] }; });
  const both = (a, b) => Math.max(0, Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x)) * Math.max(0, Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y));
  for (const f of form.getFields()) for (const w of f.acroField.getWidgets()) {
    const s = at.get(w.dict), r = w.getRectangle(), b = { f, z: s?.z, x: Math.min(r.x, r.x + r.width), y: Math.min(r.y, r.y + r.height), dict: w.dict, w: Math.abs(r.width), h: Math.abs(r.height) }; const oc = w.dict.get(N("OC"));
    const ok = !!s && !((w.dict.lookup(N("F"))?.asNumber?.() || 0) & 34) && !(oc && dark(oc)) && b.w >= 4 && b.h >= 4 && both(b, pages[s.p]) >= b.w * b.h * 0.6; res.set(w.dict, ok); if (ok) pages[s.p].l.push(b);
  }
  for (const { l } of pages) for (const b of l) if (l.reduce((n, c) => n + (c.z > b.z && c.f !== b.f ? both(b, c) : 0), 0) > b.w * b.h * 0.5) res.set(b.dict, false); // later in the list lies on top
  return res;
}
const nice = (n) => { const s = n.split(".").pop().replace(/\[\d+\]/g, "").replace(/([a-z])([A-Z])/g, "$1 $2").replace(/[_-]+/g, " ").trim(); return s ? s[0].toUpperCase() + s.slice(1) : n; };
async function readForm(doc) {
  const P = await L.lib(), N = (s) => P.PDFName.of(s), root = doc.catalog.lookup(N("AcroForm")); if (!(root instanceof P.PDFDict)) return { list: [] };
  const xfa = !!root.get(N("XFA")), form = doc.getForm(), where = new Map(), at = new Map(), list = [], ghosts = []; let other = 0;
  doc.getPages().forEach((p, i) => { const a = p.node.Annots(); for (let k = 0; a && k < a.size(); k++) { const d = a.lookup(k); if (d) { where.set(d, i); at.set(d, { p: i, z: k }); } } }); const seen = sight(P, doc, form, at);
  const str = (v) => (v?.decodeText ? v.decodeText() : "");
  for (const f of form.getFields()) {
    const k = f instanceof P.PDFTextField ? "text" : f instanceof P.PDFCheckBox ? "check" : f instanceof P.PDFRadioGroup ? "radio" : f instanceof P.PDFDropdown ? "drop" : f instanceof P.PDFOptionList ? "list" : null; if (!k) { other++; continue; }
    const dict = f.acroField.dict, wd = f.acroField.getWidgets(), q = { id: uid(), f, k, name: f.getName(), ro: f.isReadOnly(), req: f.isRequired(), ups: [] };
    const tu = str(dict.lookup(N("TU"))); q.tip = !!tu.trim(); q.label = q.tip ? tu : nice(q.name);
    q.ws = wd.map((w, i) => ({ i, p: where.get(w.dict) ?? -1, r: w.getRectangle(), seen: seen.get(w.dict), hide: !!((w.dict.lookup(N("F"))?.asNumber?.() || 0) & 2) })).filter((x) => x.p >= 0 && !x.hide).sort((a, b) => b.seen - a.seen || a.i - b.i); q.unseen = !q.ws.some((x) => x.seen);
    try {
      if (k === "text") { q.multi = f.isMultiline(); q.max = f.getMaxLength(); q.comb = f.isCombed(); q.pass = f.isPassword(); q.align = f.getAlignment(); try { q.val = f.getText() || ""; } catch { q.val = str(dict.lookup(N("V"))); } }
      else if (k === "drop" || k === "list") { q.opts = f.getOptions(); const s = f.getSelected(); q.edit = k === "drop" && f.isEditable(); q.many = k === "list" && f.isMultiselect(); q.val = q.many ? s : s[0] || ""; if (k === "drop" && q.val && !q.opts.includes(q.val)) q.edit = true; }
      else {
        const on = wd.map((w) => str(w.getOnValue())), kinds = [...new Set(on.filter(Boolean))];
        if (k === "check" && kinds.length < 2) q.val = f.isChecked();
        else { // a tick box whose copies carry different values works like a radio group
          q.raw = k === "check"; q.k = "radio"; q.opts = q.raw ? kinds : f.getOptions(); const ex = !q.raw && f.acroField.getExportValues()?.map(str);
          for (const x of q.ws) x.opt = ex?.[x.i] ?? on[x.i]; q.val = q.raw ? str(dict.lookup(N("V"))).replace(/^Off$/, "") : f.getSelected() || "";
        }
      }
    } catch (e) { console.warn(q.name, e); other++; continue; }
    q.was = JSON.stringify(q.val); (q.ws.length ? list : ghosts).push(q);
  }
  list.sort(({ ws: [a] }, { ws: [b] }) => a.p - b.p || (Math.abs(b.r.y - a.r.y) > 6 ? b.r.y - a.r.y : a.r.x - b.r.x));
  return { list, ghosts, xfa, other, calc: !!root.lookup(N("CO")) };
}
/** A copy without its form boxes, to draw under the live inputs. */
async function bare(bytes) {
  const P = await L.lib(), d = await openLib(bytes);
  for (const p of d.getPages()) { const a = p.node.Annots(); for (let i = a ? a.size() - 1 : -1; i >= 0; i--) { const x = a.lookup(i); if (x instanceof P.PDFDict && x.lookup(P.PDFName.of("Subtype")) === P.PDFName.of("Widget")) a.remove(i); } }
  return d.save({ updateFieldAppearances: false, addDefaultPage: false });
}
async function writeForm(bytes, list, flat) {
  const P = await L.lib(), N = (s) => P.PDFName.of(s), doc = await openLib(bytes), form = doc.getForm(), all = new Map(form.getFields().map((f) => [f.getName(), f])), notes = [], font = await stdFont(doc, "sans"); let pics = 0;
  for (const q of list) {
    const f = all.get(q.name); if (!f || JSON.stringify(q.val) === q.was) continue; const ws = f.acroField.getWidgets();
    if (q.k === "check") q.val ? f.check() : f.uncheck();
    else if (q.raw) { const v = N(q.val || "Off"); f.acroField.dict.set(N("V"), v); for (const w of ws) w.setAppearanceState(w.getOnValue() === v ? v : N("Off")); }
    else if (q.k === "radio") q.val ? f.select(q.val) : f.clear();
    else if (q.k === "list") { full(q.val) ? f.select(q.val) : f.clear(); if (encodable(font, q.opts.join(""))) f.updateAppearances(font); else { pics++; for (const w of ws) await picture(doc, w, [].concat(q.val).join("\n"), { size: 10, multi: true }); } }
    else {
      if (q.k === "text") f.setText(q.val || undefined); else if (q.val) { if (!q.opts.includes(q.val)) f.enableEditing(); f.select(q.val); } else f.clear();
      if (!(await look(doc, f, q.val, q.multi, q.align))) pics++;
    }
  }
  // Every box needs a drawn look, or some readers and flattening would show it empty.
  for (const f of form.getFields()) if (f.acroField.getWidgets().some((w) => !w.dict.lookup(N("AP")))) try {
    if (f instanceof P.PDFTextField) { let t = ""; try { t = f.getText() || ""; } catch {} await look(doc, f, t, f.isMultiline(), f.getAlignment()); } else if (f instanceof P.PDFDropdown) await look(doc, f, f.getSelected()[0] || ""); else if (f instanceof P.PDFOptionList) f.updateAppearances(font); else if (f instanceof P.PDFCheckBox || f instanceof P.PDFRadioGroup) f.updateAppearances();
  } catch (e) { console.warn(e); }
  form.acroForm.dict.delete(N("NeedAppearances"));
  if (flat) {
    for (const f of form.getFields()) if (f.acroField.getWidgets().every((w) => !w.dict.lookup(N("AP")) || (w.dict.lookup(N("F"))?.asNumber?.() || 0) & 2)) try { form.removeField(f); } catch {}
    try { form.flatten({ updateFieldAppearances: false }); } catch (e) { console.warn(e); throw new UserError("This form could not be made final. Save it with the boxes kept, then print it to a PDF."); }
  } else if (pics) notes.push("Values with ₹ or in Hindi and other Indian scripts are kept in the form and drawn as sharp pictures. If a reader shows them wrongly after a click, make it again with “Make it final”.");
  return { bytes: await savePdf(doc), notes };
}

/* ---------- Fill ---------- */
const fill = { mount(root, tool) {
  const flat = el("input", { type: "checkbox" }), btn = (t, fn) => el("button.btn.ghost.small", { type: "button", onclick: fn }, t);
  const take = desk(root, tool, { title: "Fill the form", action: "Make filled PDF", async build(f, host, { s3, res }) {
    const { list, ghosts, xfa, other, calc } = await readForm(await openLib(f.bytes));
    if (!list.length) {
      const go = () => handTo(document.documentElement.dataset.base + "edit-pdf/", [{ name: f.name, blob: new Blob([f.bytes], { type: "application/pdf" }) }]);
      host.append(el("p.note", {}, xfa ? "This is an Adobe XFA form, which only Adobe Reader can fill. " : "This PDF has no form boxes to fill. It may be a scan or a plain document. ", "You can still type on it, tick boxes and sign it with Edit PDF."), el("p.acts", {}, el("button.btn", { type: "button", onclick: go }, "Open it in Edit PDF")));
      return { nosave: true, destroy() {} };
    }
    const v = await viewer(await bare(f.bytes)), rows = el("div.ff-list"), st = el("p.small", { role: "status" }), spots = new Map(); open = el("p.small", { hidden: true }, "This file is not locked. It holds what you typed, also ID numbers."); let changed = false, my;
    const count = () => { const miss = list.filter((q) => q.req && !full(q.val)).length; st.textContent = `${list.filter((q) => full(q.val)).length} of ${boxes(list.length)} filled${miss ? `, ${miss} required still empty` : ""}.`; open.hidden = !my.secret(); };
    const set = (q, val, from, mine) => { q.val = val; changed = true; for (const u of q.ups) if (u.src !== from) u.show(); count(); if (!mine) my.edited(q); };
    /** One control bound to a field: used in the list and on the page. */
    const control = (q, opt) => {
      let n, show, extra; const off = q.ro;
      if (q.k === "text" || q.edit) {
        n = q.multi ? el("textarea", { rows: "3", disabled: off }) : el("input", { type: q.pass ? "password" : "text", autocomplete: "off", disabled: off }); if (q.max) n.maxLength = q.max; n.oninput = () => set(q, n.value, n); show = () => (n.value = q.val);
        if (q.edit) { const id = "dl" + uid(); n.setAttribute("list", id); extra = el("datalist", { id }, q.opts.map((o) => el("option", { value: o }))); }
      } else if (q.k === "check") { n = el("input", { type: "checkbox", disabled: off, onchange: () => set(q, n.checked, n) }); show = () => (n.checked = !!q.val); }
      else if (q.k === "radio") { n = el("input.rad", { type: "checkbox", disabled: off, onchange: () => set(q, n.checked ? opt : "") }); show = () => (n.checked = q.val === opt); }
      else { n = el("select", { disabled: off, multiple: !!q.many, onchange: () => set(q, q.many ? [...n.selectedOptions].map((o) => o.value) : n.value, n) }, !q.many && el("option", { value: "" }, "Choose"), q.opts.map((o) => el("option", { value: o }, o))); if (q.many) n.size = Math.min(6, q.opts.length); show = () => { if (q.many) for (const o of n.options) o.selected = q.val.includes(o.value); else n.value = q.val; }; }
      q.ups.push({ src: n, show }); show(); return { n, extra };
    };
    const hot = (q) => { host.querySelectorAll(".ff-hot").forEach((e) => e.classList.remove("ff-hot")); spots.get(q).forEach((s) => s.n.classList.add("ff-hot")); }, show = (q) => { hot(q); const here = spots.get(q), s = here.find((x) => x.opt === q.val) || here[0]; s ? v.goto(s.p, s.y) : v.goto(q.ws[0].p); };
    my = details({ list, ghosts, v, spots, set, show }); let page = -1;
    for (const q of list) {
      if (q.ws[0].p !== page) { page = q.ws[0].p; if (v.n > 1) rows.append(el("h3", {}, "Page " + (page + 1))); }
      const hint = [q.unseen && "This box cannot be seen on the page", q.ro && "Locked by the form", q.req && !q.ro && "Required", q.max && `Up to ${q.max} letters`].filter(Boolean).join(" · "); let row;
      if (q.k === "radio") row = el("fieldset.ff-r", {}, el("legend", {}, q.label, hint && el("small", {}, hint)), q.opts.map((o) => el("label.ckl", {}, control(q, o).n, el("span", {}, o))));
      else { const c = control(q); row = field(q.label, c.n, hint); if (c.extra) row.append(c.extra); row.classList.add(q.k === "check" ? "ck" : "ar"); }
      const here = []; spots.set(q, here); row.title = q.name; rows.append(row); my.tool(q, row);
      row.addEventListener("focusin", () => show(q));
      for (const x of q.ws) {
        if (!x.seen) continue; const p = v.pages[x.p], u = p.js.userUnit || 1, T = p.js.getViewport({ scale: 1 }).transform, at = (a, b) => [T[0] * a + T[2] * b + T[4], T[1] * a + T[3] * b + T[5]], [a, b] = at(x.r.x, x.r.y), [c, d] = at(x.r.x + x.r.width, x.r.y + x.r.height), w = Math.abs(c - a), h = Math.abs(d - b), y = Math.min(b, d), { n, extra } = control(q, x.opt);
        n.classList.add("ff"); n.setAttribute("aria-label", q.k === "radio" ? `${q.label}: ${x.opt}` : q.label); n.title = q.label; n.addEventListener("focus", () => hot(q));
        Object.assign(n.style, { left: Math.min(a, c) + "px", top: y + "px", width: w + "px", height: h + "px", fontSize: Math.min(autoSize(q.f, h / u, q.multi) * u, h * 0.9) + "px", textAlign: ["left", "center", "right"][q.align || 0] });
        if (q.comb && q.max) Object.assign(n.style, { fontFamily: FAM.mono[4], letterSpacing: `calc(${w / q.max}px - 1ch)`, paddingLeft: `calc(${w / q.max / 2}px - .5ch)`, paddingRight: "0" });
        p.ov.append(n, extra || ""); here.push({ n, x: Math.min(a, c), y, w, h, p: x.p, opt: x.opt });
      }
    }
    count();
    const imp = el("input.vh", { type: "file", accept: ".json,application/json", tabindex: "-1", "aria-label": "Saved values", onchange: async () => {
      const file = imp.files[0]; if (!file) return; let d; try { d = JSON.parse(await file.text()); } catch {} imp.value = ""; if (!d || typeof d !== "object") return toast("That file does not hold saved form values.");
      let n = 0;
      for (const q of list) {
        if (q.ro || !Object.hasOwn(d, q.name)) continue; let x = d[q.name];
        if (q.k === "check") x = !!x; else if (q.many) x = [].concat(x).map(String).filter((o) => q.opts.includes(o)); else { x = String(x ?? ""); if (x && q.opts && !q.edit && !q.opts.includes(x)) continue; if (q.max) x = x.slice(0, q.max); }
        set(q, x); n++;
      }
      toast(n ? `Filled ${boxes(n)} from the file.` : "None of the names in that file match this form.");
    } });
    const keep = () => saveAs(out(stem(f.name) + "-values.json", JSON.stringify(Object.fromEntries(list.map((q) => [q.name, q.val])), null, 2)));
    const side = el("aside.ff-side", {}, st, el("p.acts", {}, btn("Load values", () => imp.click()), btn("Save values", keep), btn("Clear all", () => list.forEach((q) => !q.ro && set(q, q.k === "check" ? false : q.many ? [] : "")))), open, imp, rows);
    if (calc) host.append(el("p.note", {}, "This form adds up some boxes by itself in Adobe Reader. That does not happen here, so check the totals."));
    if (other) host.append(el("p.small", {}, `${other === 1 ? "One button or signature box is" : other + " buttons or signature boxes are"} left as in the file.`));
    host.append(my.box); res.after(my.end); s3.querySelector(".run").before(my.left);
    host.append(el("div.ff-g", {}, side, el("div.ed", {}, v.box)));
    if (!s3.querySelector(".ff-flat")) s3.querySelector(".run").before(el("label.ckl.ff-flat", {}, flat, el("span", {}, el("b", {}, "Make it final"), ": answers turn into normal page text, with no boxes left to fill")));
    my.ready(); return { list, my, destroy() { my.destroy(); v.destroy(); }, get dirty() { return changed; }, clean() { changed = false; } };
  }, async save({ list, my }, f) {
    my.saving();
    const r = await writeForm(f.bytes, list, flat.checked), miss = list.filter((q) => q.req && !full(q.val));
    if (miss.length) r.notes.unshift(`Still empty but marked as required: ${miss.slice(0, 5).map((q) => q.label).join(", ")}${miss.length > 5 ? " and more" : ""}.`);
    my.saved().catch((e) => console.warn(e));
    return { outs: [out(`${stem(f.name)}-filled.pdf`, r.bytes)], note: r.notes.join(" ") };
  } });
  return { take };
} };

/* ---------- Create ---------- */
const KIND = { ftext: "Text box", fcheck: "Tick box", fdrop: "Dropdown", fradio: "Radio button" };
const choices = (o) => (o.opts || "").split(/[\n,]/).map((s) => s.trim()).filter(Boolean);
/** Settings of the picked box. C.set writes to it. */
function boxProps(d, C, o, ed) {
  if (!o) return [];
  const type = (k, t, at = {}) => { const i = el("input", { type: "text", autocomplete: "off", ...at }); i.value = o[k] ?? ""; i.onchange = () => { let s = i.value.trim(); if (k === "name") { s = s.replace(/\./g, "_"); if (!s) { i.value = o.name; return; } } C.set(k, s); if (k === "opts") fillPick(); }; return el("label.pf", {}, el("span", {}, t), i); };
  const pick = el("select", { onchange: (e) => C.set("def", e.target.value) }), fillPick = () => { const n = ed.get(o.id) || o; pick.replaceChildren(el("option", { value: "" }, "None"), ...choices(n).map((x) => el("option", { value: x, selected: x === n.def }, x))); };
  const team = (fn) => { if (o.k === "fradio") ed.objs = ed.objs.map((q) => (q.k === "fradio" && q.name === ed.get(o.id).name && q.id !== o.id ? { ...q, ...fn } : q)); };
  const tickBox = (k, t, before) => el("label.pf", {}, el("input", { type: "checkbox", checked: !!o[k], onchange: (e) => { before?.(e.target.checked); C.set(k, e.target.checked); } }), el("span", {}, t));
  const res = [type("name", o.k === "fradio" ? "Group name" : "Name")];
  if (o.k === "ftext") res.push(type("def", "Filled in"), tickBox("multi", "Many lines", (x) => x && (ed.get(o.id).h < 50) && ed.put(o.id, { h: 54 })), type("max", "Most letters", { class: "n", inputmode: "numeric", placeholder: "Any" }));
  if (o.k === "fdrop") res.push(type("opts", "Choices", { class: "wd", placeholder: "One, Two, Three" }), el("label.pf", {}, el("span", {}, "Chosen"), pick)), fillPick();
  if (o.k === "fradio") res.push(type("opt", "This choice"));
  if (o.k === "fradio" || o.k === "fcheck") res.push(tickBox("def", o.k === "fcheck" ? "Ticked" : "Chosen", (x) => x && team({ def: false })));
  if (o.size) res.push(C.num("size", "Size", 5, 40));
  return [...res, tickBox("req", "Required", (x) => team({ req: x }))];
}
const create = { mount(root, tool) {
  const take = desk(root, tool, { title: "Place the form boxes", action: "Make the form", blank: true, async build(f, host) {
    const old = await openLib(f.bytes), P = await L.lib(), had = old.catalog.lookup(P.PDFName.of("AcroForm")) instanceof P.PDFDict ? old.getForm().getFields().map((x) => x.getName()) : [], v = await viewer(f.bytes);
    const next = (ed, b) => { let i = 1; while (ed.objs.some((o) => o.name === b + i) || had.includes(b + i)) i++; return b + i; };
    const mk = (k, base) => ({ big, ...o }, ed) => {
      const r = { ...o, t: "fld", k, nm: KIND[k] }; if (big) Object.assign(r, { x: o.x - big / 2, y: o.y - big / 2, w: big, h: big });
      if (k !== "fradio") return { ...r, name: next(ed, base) };
      const g = ed.objs.filter((q) => q.k === k).pop(); return { ...r, name: g?.name || next(ed, base), req: g?.req || false, def: false, opt: String(ed.objs.filter((q) => q.k === k && q.name === g?.name).length + 1) };
    };
    const ed = editor(v, { tools: ["select", "ftext", "fcheck", "fdrop", "fradio"], noPics: true, flat: true, own: {
      tools: {
        select: { name: "Select", hint: "Click a box to move it or change its settings." },
        ftext: { name: "Text box", icon: "box", how: "drag", click: [180, 22], hint: "Drag where the answer should go, or click for the usual size.", make: mk("ftext", "Text ") },
        fcheck: { name: "Tick box", icon: "check", how: "click", hint: "Click where the tick box goes.", make: mk("fcheck", "Tick ") },
        fdrop: { name: "Dropdown", icon: "drop", how: "drag", click: [160, 22], hint: "Drag where the list should go, or click for the usual size.", make: mk("fdrop", "List ") },
        fradio: { name: "Radio button", icon: "radio", how: "click", stay: true, hint: "Click once for each choice. Buttons with the same group name belong together.", make: mk("fradio", "Choice ") },
      },
      defs: { ftext: { size: 11, def: "", req: false, multi: false, max: "" }, fcheck: { big: 14, def: false, req: false }, fdrop: { size: 11, opts: "One, Two, Three", def: "", req: false }, fradio: { big: 14 } },
      types: { fld: { name: "Form box", min: 8, handles: ["nw", "n", "ne", "e", "se", "s", "sw", "w"], props: boxProps, view: (o) => [el("div.fb" + (o.k === "fradio" ? ".round" : "") + (o.req ? ".rq" : ""), {}, o.k === "fcheck" || o.k === "fradio" ? el("b", {}, o.def ? (o.k === "fcheck" ? "✓" : "●") : "") : el("span", { style: { fontSize: Math.min(o.size, o.h * 0.8) + "px" } }, o.def || o.name), o.k === "fdrop" && el("u", {}, "▾"))] } },
    } });
    const copy = ed.copyOf; ed.copyOf = (o, p, s) => { const n = copy(o, p, s); return o.k === "fradio" ? { ...n, opt: String(ed.objs.filter((q) => q.k === o.k && q.name === o.name).length + 1), def: false } : { ...n, name: next(ed, o.name.replace(/\s*\d+$/, "") + " ") }; };
    if (had.length) host.append(el("p.small", {}, `This file already has ${boxes(had.length)}. They are kept, and the new ones are added.`)); host.append(ed.box);
    return { ed, had, destroy: v.destroy, get dirty() { return ed.dirty; }, clean: ed.clean };
  }, async save({ ed, had }, f) {
    const os = ed.objs, seen = new Set(had), groups = new Map(); if (!os.length) throw new UserError("Nothing has been placed yet. Choose a box above the page first.");
    for (const o of os.filter((x) => x.k !== "fradio")) { if (seen.has(o.name)) throw new UserError(`Two boxes are called “${o.name}”. Give each its own name.`); seen.add(o.name); if (o.k === "fdrop" && !choices(o).length) throw new UserError(`“${o.name}” has no choices yet.`); }
    for (const o of os.filter((x) => x.k === "fradio")) { if (seen.has(o.name)) throw new UserError(`“${o.name}” is used by a radio group and by another box. Give one of them another name.`); const g = groups.get(o.name) || new Set(); if (!o.opt || g.has(o.opt)) throw new UserError(`Each choice in the group “${o.name}” needs its own words.`); g.add(o.opt); groups.set(o.name, g); }
    const P = await L.lib(), doc = await openLib(f.bytes), form = doc.getForm(), font = await stdFont(doc, "sans"), pgs = doc.getPages(), radio = {};
    for (const o of os) {
      const page = pgs[o.p], u = unitOf(page); let at; await visual(page, ({ h, m }) => { const y = h - o.y - o.h; at = { x: m[0] * o.x + m[2] * y + m[4], y: m[1] * o.x + m[3] * y + m[5] }; });
      const box = { ...at, width: o.w / u, height: o.h / u, rotate: P.degrees(((page.getRotation().angle % 360) + 360) % 360), textColor: P.rgb(0, 0, 0), borderColor: P.rgb(0.35, 0.35, 0.35), backgroundColor: P.rgb(1, 1, 1), borderWidth: 0.7 / u, font }; let t;
      if (o.k === "ftext") {
        t = form.createTextField(o.name); if (o.multi) t.enableMultiline(); t.addToPage(page, box); t.setFontSize(o.size / u); const n = parseInt(o.max), d = n > 0 ? o.def.slice(0, n) : o.def; if (n > 0) t.setMaxLength(n);
        if (d) { t.setText(d); t.acroField.dict.set(P.PDFName.of("DV"), P.PDFHexString.fromText(d)); } await look(doc, t, d, o.multi);
      } else if (o.k === "fcheck") { t = form.createCheckBox(o.name); t.addToPage(page, box); if (o.def) t.check(); }
      else if (o.k === "fdrop") { t = form.createDropdown(o.name); const ls = choices(o), d = ls.includes(o.def) ? o.def : ""; t.addOptions(ls); t.addToPage(page, box); t.setFontSize(o.size / u); if (d) t.select(d); await look(doc, t, d); }
      else { t = radio[o.name] ||= form.createRadioGroup(o.name); t.addOptionToPage(o.opt, page, box); if (o.def) t.select(o.opt); }
      if (o.req) t.enableRequired();
    }
    return { outs: [out(`${stem(f.name)}-form.pdf`, await savePdf(doc))], note: `Added ${boxes(os.length)}. People can fill them in a PDF reader, or here with Fill PDF form.` };
  } });
  return { take };
} };
export default { "fill-pdf-form": fill, "create-pdf-form": create };
