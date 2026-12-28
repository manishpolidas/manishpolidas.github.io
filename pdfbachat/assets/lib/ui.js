// The parts every tool page is made of. Look: assets/site.css.
import { work, stop } from "./awake.js";
import { $, el, intake, size, download, zipAll, plural, UserError, stem, uid } from "./core.js";

/* ---------- Messages and progress ---------- */
/** act: {label, run} adds one button, and the message then stays for eight seconds. */
export function toast(msg, act) {
  let t = $("#toast"); if (!t) document.body.append((t = el("div", { id: "toast", role: "status" })));
  const off = () => t.classList.remove("on"); t.replaceChildren(...[msg, act && el("button.lnk", { type: "button", onclick: () => { off(); act.run(); } }, act.label)].filter(Boolean));
  t.classList.add("on"); clearTimeout(toast.t); toast.t = setTimeout(off, act ? 8000 : 4000);
}
export function dialog(title, body, buttons = [{ label: "Close" }]) {
  return new Promise((done) => {
    let val = null;
    const d = el("dialog.plate.dlg", { "aria-label": title, onclose: () => { d.remove(); done(val); } }, el("form", { method: "dialog", onsubmit: (e) => { e.preventDefault(); const b = e.submitter?.b || buttons[0]; const v = b.value ? b.value() : null; if (v === false) return; val = v; d.close(); } }, el("h2", {}, title), body, el("p.acts", {}, buttons.map((b) => { const n = el("button.btn" + (b.ghost ? ".ghost" : ""), { type: "submit" }, b.label); n.b = b; return n; }))));
    document.body.append(d); d.showModal();
  });
}
export async function askPassword(name, bad) {
  const i = el("input", { type: "password", autocomplete: "off", "aria-label": "Password", placeholder: "Password" });
  return dialog("This PDF is locked", el("div", {}, el("p", {}, `Enter the password for “${name}”. It is used on this device only.`), bad && el("p.bad", {}, "That password did not work."), i), [{ label: "Open", value: () => i.value }, { label: "Leave it out", ghost: true, value: () => null }]);
}
export function errorText(e) {
  if (e instanceof UserError || e?.name === "UserError") return e.message;
  console.error(e);
  if (/memory|allocation|too large/i.test(e?.message)) return "This device ran out of memory. Try fewer pages or a lower quality.";
  return "That did not work on this file. " + (e?.message ? `(${String(e.message).slice(0, 160)})` : "");
}
/** Progress line. set(0..1, "text"), done(), fail(err). */
export function meter() {
  const bar = el("i"), txt = el("span"), box = el("div.meter", { hidden: true, role: "status", "aria-live": "polite" }, txt, el("s", {}, bar));
  return { box, set(p, t) { work(box); box.hidden = false; box.classList.remove("bad"); bar.style.width = Math.round(Math.min(1, Math.max(0.02, p || 0)) * 100) + "%"; if (t) txt.textContent = t; }, done() { stop(box); box.hidden = true; }, fail(e) { stop(box); box.hidden = false; box.classList.add("bad"); bar.style.width = "0"; txt.textContent = errorText(e); } };
}

/* ---------- Files ---------- */
/** While a file is open the action bar sticks to the bottom and the phone menu steps aside. */
export const busy = (on) => { document.body.classList.toggle("busy", !!on); document.dispatchEvent(new Event("pb-busy")); };
/** ".jpg,.heic,image/*" in plain words. */
const KINDS = [[/^(image\/|\.(jpe?g|png|webp|gif|bmp|svg|hei[cf]|avif|tiff?)$)/, "pictures"], [/^(audio\/|\.(mp3|m4a|wav|ogg|webm)$)/, "sound files"], [/pdf$/, "PDFs"], [/^\.docx?$/, "Word files"], [/^\.xls[xm]?$/, "Excel files"], [/^\.pptx?$/, "PowerPoint files"], [/^\.html?$/, "HTML files"], [/^\.(md|markdown)$/, "Markdown files"], [/^(\.txt|text\/)/, "text files"], [/^\.[ct]sv$/, "CSV files"], [/^\.epub$/, "e-books"], [/json/, "backup files"]];
const words = (accept) => { const l = [...new Set(accept.split(",").map((a) => { a = a.trim().toLowerCase(); return KINDS.find(([r]) => r.test(a))?.[1] || a; }))]; return l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0]; };
/** Drop zone. onfiles gets intake()'d files; locked PDFs have been asked about and opened. */
export function dropzone({ accept = ".pdf", multi = false, label, onfiles, small = false, raw = false }) {
  const inp = el("input.vh", { type: "file", accept, multiple: multi, "aria-label": label || "Choose files" });
  const err = el("p.bad", { hidden: true, role: "alert" });
  const lab = label || (multi ? "Choose files" : "Choose a file");
  const btn = el("button.btn", { type: "button", onclick: () => inp.click() }, lab);
  const box = el("div.drop" + (small ? ".small" : ""), { onclick: (e) => { if (e.target === box) inp.click(); } }, inp, btn, el("p", {}, small ? "or drop them here" : `or drop ${multi ? "them" : "it"} here, or paste. Files stay on this device.`), err);
  const ok = (f) => accept === "*" || accept.split(",").some((a) => { a = a.trim(); return a.startsWith(".") ? f.name.toLowerCase().endsWith(a) : a.endsWith("/*") ? f.type.startsWith(a.slice(0, -1)) : f.type === a; });
  async function take(list) {
    let fs = [...list]; if (!fs.length) return;
    err.hidden = true;
    const bad = fs.filter((f) => !ok(f)); fs = fs.filter(ok);
    const msgs = bad.length ? [`Left out ${bad.map((f) => "“" + f.name + "”").join(", ")}: this tool takes ${words(accept)}.`] : [];
    if (!multi && fs.length > 1) { toast(`This tool opens one file at a time, so only “${fs[0].name}” was opened.`); fs = fs.slice(0, 1); }
    box.classList.add("busy"); btn.disabled = true; btn.textContent = "Opening…";
    const got = [];
    for (const f of fs) try { got.push(raw ? { id: uid(), name: f.name, type: f.type, size: f.size, file: f } : await intake(f, askPassword)); } catch (e) { msgs.push(errorText(e)); if (e.damaged && api.takeDamaged) got.push(e.damaged); }
    box.classList.remove("busy"); btn.disabled = false; inp.value = "";
    if (msgs.length) { err.textContent = msgs.join(" "); err.hidden = false; if (!err.offsetParent) toast(err.textContent); }
    if (got.length) { used = true; busy(true); onfiles(got); }
    face();
  }
  // Once something is open, the main button of the page is the next step, so this one steps back.
  let used = false; const face = () => { if (btn.disabled) return; const on = used && document.body.classList.contains("busy"); btn.classList.toggle("ghost", on); btn.textContent = !on ? lab : multi ? "Add more" : "Choose another"; };
  document.addEventListener("pb-busy", face);
  inp.onchange = () => take(inp.files);
  for (const e of ["dragenter", "dragover"]) box.addEventListener(e, (x) => { x.preventDefault(); box.classList.add("over"); });
  for (const e of ["dragleave", "drop"]) box.addEventListener(e, (x) => { x.preventDefault(); box.classList.remove("over"); });
  box.addEventListener("drop", (e) => { e.stopPropagation(); take(e.dataTransfer.files); });
  document.addEventListener("dragover", (e) => { if (box.isConnected) e.preventDefault(); });
  document.addEventListener("drop", (e) => { if (box.isConnected && !e.defaultPrevented) { e.preventDefault(); take(e.dataTransfer.files); } });
  document.addEventListener("paste", (e) => { if (box.isConnected && !box.closest("[hidden]") && e.clipboardData.files.length && !/INPUT|TEXTAREA/.test(e.target.tagName)) take(e.clipboardData.files); });
  const api = { box, take, inp, err };
  return api;
}

/* ---------- Options ---------- */
/** opts: [{id,label,hint,type:select|number|text|area|check|color|range|file|date|password,def,options:[[v,label]],min,max,step,unit,placeholder,accept,show:(o)=>bool}] */
export function fields(opts, onchange) {
  const val = {}, rows = [], box = el("div.flds");
  for (const o of opts) {
    if (o.type === "head") { const h = el("h3", {}, o.label); box.append(h); rows.push([o, h]); continue; }
    const id = "o-" + o.id + "-" + uid(); let i;
    val[o.id] = o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
    if (o.type === "select") { i = el("select", { id }, o.options.map(([v, l]) => el("option", { value: String(v), selected: String(v) === String(val[o.id]) }, l))); }
    else if (o.type === "area") i = el("textarea", { id, rows: String(o.rows || 4), placeholder: o.placeholder });
    else i = el("input", { id, type: o.type === "check" ? "checkbox" : o.type || "text", min: o.min?.toString(), max: o.max?.toString(), step: o.step?.toString(), placeholder: o.placeholder, accept: o.accept, autocomplete: "off" });
    if (o.type === "check") i.checked = !!val[o.id]; else if (o.type !== "file" && o.type !== "select") i.value = val[o.id];
    const ro = o.type === "range" && el("output", {}, val[o.id] + (o.unit || ""));
    const read = () => { val[o.id] = o.type === "check" ? i.checked : o.type === "file" ? i.files[0] || null : o.type === "number" || o.type === "range" ? (i.value === "" ? null : Math.min(o.max ?? Infinity, Math.max(o.min ?? -Infinity, +i.value))) : i.value; if (ro) ro.textContent = i.value + (o.unit || ""); upd(); onchange?.(val, o.id); };
    i.addEventListener(o.type === "select" || o.type === "check" || o.type === "file" ? "change" : "input", read);
    const r = el("div.fld" + (o.type === "check" ? ".ck" : o.type === "area" ? ".ar" : o.wide || o.type === "file" || o.type === "text" || o.type === "password" ? ".wide" : ""), {}, el("label", { for: id }, o.label, ro && " ", ro, o.hint && el("small", {}, o.hint)), i);
    box.append(r); rows.push([o, r, i, ro]);
  }
  const upd = () => { for (const [o, r] of rows) r.hidden = o.show ? !o.show(val) : false; };
  upd();
  return { box, val, set(id, v) { const r = rows.find((x) => x[0].id === id); val[id] = v; if (r[0].type === "check") r[2].checked = v; else r[2].value = v; if (r[3]) r[3].textContent = v + (r[0].unit || ""); upd(); onchange?.(val, id); } };
}
export const field = (label, input, hint) => { input.id ||= "f-" + uid(); return el("div.fld", {}, el("label", { for: input.id }, label, hint && el("small", {}, hint)), input); };

/* ---------- Handing a file to the next tool ---------- */
// One store, still version 1, so a tab left open on an older copy of the site keeps working. Key "next" is a handover, "desk:<time>:<id>" is a paper on the home desk.
const db = () => new Promise((r, j) => { const q = indexedDB.open("pdfbachat", 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("hand"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
const tx = async (mode, fn) => { const d = await db(); try { return await new Promise((r, j) => { const t = d.transaction("hand", mode), q = fn(t.objectStore("hand")); t.oncomplete = () => r(q?.result); t.onabort = t.onerror = () => j(t.error || new Error("storage is full or blocked")); }); } finally { d.close(); } };
export async function handTo(href, outs) { await tx("readwrite", (s) => s.put({ at: Date.now(), to: new URL(href, location.href).pathname, files: outs.map((o) => ({ name: o.name, blob: o.blob })) }, "next")); location.href = href; }
/** Files another page passed to this one, once. Anything older than ten minutes is dropped. */
export async function handed() {
  try { const v = await tx("readonly", (s) => s.get("next")); if (!v || (v.to && v.to !== location.pathname)) return []; await tx("readwrite", (s) => s.delete("next")); return Date.now() - v.at < 6e5 ? v.files.map((f) => new File([f.blob], f.name, { type: f.blob.type })) : []; } catch { return []; }
}

/* ---------- Papers the home desk remembers ---------- */
const HOUR = 36e5, span = (a = "desk:", b = "desk;") => IDBKeyRange.bound(a, b), oldest = () => "desk:" + (Date.now() - HOUR);
export const desk = {
  life: HOUR, cap: 1e8,
  key: (i = 0) => `desk:${Date.now()}:${String(i).padStart(4, "0")}${uid()}`,
  expired: (key) => key < oldest(),
  /** [[key, File]] of what is still in date, oldest first. */
  async all() { const v = []; await tx("readonly", (s) => { s.openCursor(span(oldest())).onsuccess = (e) => { const c = e.target.result; if (c) { v.push([c.key, new File([c.value.blob], c.value.name, { type: c.value.blob.type })]); c.continue(); } }; }); return v; },
  async put(key, f) {
    // Passing papers to a tool needs a second copy for a moment, so leave room for it.
    const e = await navigator.storage?.estimate?.().catch(() => null); if (e?.quota && e.quota - e.usage < f.size * 3) throw new Error("no room");
    await tx("readwrite", (s) => s.put({ name: f.name, blob: f }, key)); tidy();
  },
  del: (key) => tx("readwrite", (s) => s.delete(key)),
  clear: () => tx("readwrite", (s) => s.delete(span())),
};
/** Deletes papers over an hour old and forgotten handovers. Runs on every page with a tool or the desk, and again when the next paper is due. */
async function tidy() {
  clearTimeout(tidy.t);
  try {
    const now = Date.now(), keys = await tx("readwrite", (s) => { s.delete(span("desk:", oldest())); s.delete(span("desk:" + (now + 6e4))); const g = s.get("next"); g.onsuccess = () => { if (g.result && now - g.result.at > 6e5) s.delete("next"); }; return s.getAllKeys(span()); });
    if (keys.length) tidy.t = setTimeout(() => tidy().then(() => dispatchEvent(new Event("pb-tidy"))), Math.max(1000, +keys[0].split(":")[1] + HOUR - now + 50));
  } catch { /* storage is blocked, so there is nothing to delete */ }
}
if (typeof document !== "undefined") { tidy(); document.addEventListener("visibilitychange", () => { if (!document.hidden) tidy(); }); }

/* ---------- Last settings of a standard tool ---------- */
// Only choices, numbers, ticks and colours. Never typed text, dates, passwords or files, and never a tick that says "I may".
const LAST = "pb-last", lasts = () => { try { return JSON.parse(localStorage.getItem(LAST)) || {}; } catch { return {}; } };
const canKeep = (o) => /^(select|number|range|check|color)$/.test(o.type) && !/^I /.test(o.label || "") && o.keep !== false;
function lastSettings(id, opts, f) {
  const os = opts.filter(canKeep), norm = { ...f.val }, same = (a, b) => os.every((o) => !(o.id in a) || String(a[o.id] ?? "") === String(b[o.id] ?? ""));
  const fits = (o, v) => (o.type === "select" ? o.options.some(([x]) => String(x) === String(v)) : o.type === "check" ? typeof v === "boolean" : o.type === "color" ? /^#[0-9a-f]{6}$/i.test(v) : v === null || (typeof v === "number" && v >= (o.min ?? -Infinity) && v <= (o.max ?? Infinity)));
  const read = () => { const v = lasts()[id] || {}; return Object.fromEntries(os.filter((o) => o.id in v && fits(o, v[o.id])).map((o) => [o.id, v[o.id]])); };
  let was = read();
  const put = (v, said, to) => { for (const o of os) if (o.id in v) f.set(o.id, v[o.id]); f.box.dispatchEvent(new Event("change", { bubbles: true })); say.textContent = said; (to.hidden ? f.box.querySelector("select,input,textarea") : to).focus(); };
  const last = el("button.btn.ghost.small", { type: "button", onclick: () => put(was, "Your last settings are in place.", back) }, "Use last settings"), back = el("button.btn.ghost.small", { type: "button", onclick: () => put(norm, "The normal settings are back.", last) }, "Back to normal settings"), say = el("span.vh", { role: "status" });
  const box = el("p.acts.dk-last", {}, last, back, say);
  const show = () => { last.hidden = !Object.keys(was).length || same(was, f.val); back.hidden = same(norm, f.val); box.classList.toggle("dk-none", last.hidden && back.hidden); };
  show();
  return { box, show, keep() { const v = Object.fromEntries(os.map((o) => [o.id, f.val[o.id]])), all = lasts(); if (same(norm, v)) delete all[id]; else all[id] = v; try { localStorage.setItem(LAST, JSON.stringify(all)); was = read(); } catch { /* not remembered */ } show(); } };
}

/* ---------- Results ---------- */
const pass = async (href, fs, b) => { b.disabled = true; try { await handTo(href, fs); } catch { toast("This browser could not pass the file on. Download it, then open it from there."); } b.disabled = false; };
/** "Put on the desk", for what the desk has tools for: PDFs and pictures, and not a whole stack of them. */
export function toDesk(outs) { const l = outs.filter((x) => x.blob.size && /^(application\/pdf|image\/(jpeg|png|webp))$/.test(x.blob.type)); return l.length > 0 && l.length <= 30 && el("button.btn.ghost", { type: "button", onclick: (e) => pass(document.documentElement.dataset.base, l, e.currentTarget) }, "Put on the desk"); }
/** Show outputs. outs: [{name, blob, note}]; o: {before: bytes in, note, html: Node} */
export function results(box, outs, o = {}) {
  const base = document.documentElement.dataset.base, total = outs.reduce((a, x) => a + x.blob.size, 0), one = outs.length === 1;
  const isPdf = one && outs[0].blob.type === "application/pdf";
  const saved = o.before && one && total < o.before ? Math.round((1 - total / o.before) * 100) : 0;
  const list = el("ul.outs", {}, outs.slice(0, 200).map((x) => {
    const pic = x.blob.type.startsWith("image/") && x.blob.type !== "image/tiff" && outs.length <= 60;
    return el("li", {}, pic && el("img", { src: URL.createObjectURL(x.blob), alt: "", loading: "lazy" }), el("span", {}, el("b", {}, x.name), el("i", {}, size(x.blob.size) + (x.note ? " · " + x.note : ""))), el("button.btn.ghost.small", { type: "button", "aria-label": "Download " + x.name, onclick: () => download(x.blob, x.name) }, "Download"));
  }));
  const view = isPdf && el("button.btn.ghost", { type: "button", onclick: () => window.open(URL.createObjectURL(outs[0].blob), "_blank") }, "Preview");
  const share = navigator.canShare?.({ files: [new File([outs[0].blob], outs[0].name, { type: outs[0].blob.type })] }) && el("button.btn.ghost", { type: "button", onclick: () => navigator.share({ files: outs.slice(0, 10).map((x) => new File([x.blob], x.name, { type: x.blob.type })) }).catch(() => {}) }, "Share");
  const pdfs = outs.filter((x) => x.blob.type === "application/pdf");
  const next = pdfs.length && el("p.next", {}, el("b", {}, "Next: "), (pdfs.length > 1 ? [["merge-pdf", "Merge"], ["compress-pdf", "Compress"], ["protect-pdf", "Protect"]] : [["compress-pdf", "Compress"], ["sign-pdf", "Sign"], ["protect-pdf", "Protect"], ["watermark-pdf", "Watermark"], ["pdf-to-jpg", "To JPG"]]).filter(([id]) => !location.pathname.includes("/" + id + "/")).map(([id, n]) => el("button.lnk", { type: "button", onclick: (e) => pass(base + id + "/", pdfs, e.currentTarget) }, n)));
  box.replaceChildren(...[el("div.verdict", {}, el("b", {}, one ? "Done" : `Done: ${plural(outs.length, "file")}`), el("span", {}, saved > 0 ? `${size(o.before)} → ${size(total)}, ${saved}% smaller` : size(total))),
    o.note && el("p.small", {}, o.note), o.html, el("p.acts", {}, el("button.btn", { type: "button", onclick: async (e) => { if (one) return download(outs[0].blob, outs[0].name); e.target.disabled = true; const z = await zipAll(outs, (o.zip || "pdfbachat") + ".zip"); download(z.blob, z.name); e.target.disabled = false; } }, one ? "Download" : "Download all (ZIP)"), toDesk(outs), view, share), (!one || !isPdf) && list, next].filter(Boolean));
  box.hidden = false; box.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
}

/* ---------- The standard page: files, options, run, result ---------- */
/** def: {accept, multi, min, opts, action, run({files, file, opts, progress}) -> outs | {outs, note, html}, each: true to run once per file, damaged} */
export function runner(root, def, tool) {
  let files = [];
  const list = el("ol.files"), m = meter(), res = el("div.plate.out", { hidden: true });
  let last; const f = fields(def.opts || [], () => last?.show());
  // Pages with a limit of their own, such as "to 200 KB", always start from that limit.
  if ((def.opts || []).some(canKeep) && !$("#tool")?.dataset.preset) last = lastSettings(tool.id, def.opts, f);
  const go = el("button.btn", { type: "button", disabled: true, onclick: run }, def.action || tool.name);
  const dz = dropzone({ accept: def.accept || ".pdf", multi: def.multi !== false, raw: def.raw, onfiles: (x) => { files = def.multi === false ? x : files.concat(x); draw(); } });
  if (def.damaged) dz.takeDamaged = true;
  const s2 = el("section.step", { hidden: !(def.opts || []).length }, el("h2", {}, "2. Options"), last?.box, f.box);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. " + (def.multi === false ? "Your file" : "Your files")), dz.box, list), s2, el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  const move = (i, d) => { const [x] = files.splice(i, 1); files.splice(i + d, 0, x); draw(); };
  function draw() {
    list.replaceChildren(...files.map((x, i) => {
      const li = el("li", { draggable: files.length > 1 }, el("span", {}, el("b", {}, x.name), el("i", {}, [size(x.size), x.pages && plural(x.pages, "page"), x.wasLocked && "opened with its password"].filter(Boolean).join(" · "))),
        def.order && files.length > 1 && el("button.ib", { type: "button", "aria-label": "Move up", disabled: !i, onclick: () => move(i, -1) }, "↑"), def.order && files.length > 1 && el("button.ib", { type: "button", "aria-label": "Move down", disabled: i === files.length - 1, onclick: () => move(i, 1) }, "↓"),
        el("button.ib", { type: "button", "aria-label": "Remove " + x.name, onclick: () => { files.splice(i, 1); draw(); } }, "×"));
      li.ondragstart = (e) => { e.dataTransfer.setData("text/x-i", i); e.dataTransfer.effectAllowed = "move"; };
      li.ondragover = (e) => e.preventDefault();
      li.ondrop = (e) => { const a = e.dataTransfer.getData("text/x-i"); if (a !== "") { e.preventDefault(); e.stopPropagation(); move(+a, i - a); } };
      return li;
    }));
    go.disabled = files.length < (def.min || 1); res.hidden = true; busy(files.length);
    def.onfiles?.(files, f);
  }
  async function run() {
    go.disabled = true; res.hidden = true; m.set(0.02, "Working…");
    try {
      let r;
      if (def.each) { const outs = [], notes = []; for (let i = 0; i < files.length; i++) { const x = await def.run({ files: [files[i]], file: files[i], opts: f.val, progress: (p, t) => m.set((i + (p || 0)) / files.length, files.length > 1 ? `${files[i].name}: ${t || ""}` : t) }); outs.push(...(x.outs || x)); if (x.note) notes.push(files.length > 1 ? `${files[i].name}: ${x.note}` : x.note); if (x.html) r = { html: x.html }; } r = { ...r, outs, note: notes.join(" ") }; }
      else r = await def.run({ files, file: files[0], opts: f.val, progress: (p, t) => m.set(p, t) });
      const outs = r.outs || r; if (!outs.length) throw new UserError(r.note || "There was nothing to save.");
      last?.keep(); m.done(); results(res, outs, { before: def.saves && files.length === 1 ? files[0].size : 0, note: r.note, html: r.html, zip: stem(files[0].name) + "-" + tool.id });
    } catch (e) { m.fail(e); }
    go.disabled = files.length < (def.min || 1);
  }
  return { take: dz.take };
}
