// "Sign here" marks: small flags that point at the place to sign. They are saved as PDF comments with a look of their own, so they show and print everywhere,
// and Sign PDF can find them, lead from one to the next and take them out of the signed copy. Used by editor.js only.
import { L, el, uid, FAM, openJs, openLib, savePdf, drawLine, measure, rgbOf, plural } from "./core.js";
import { dialog, toast } from "./ui.js";
import { atTop } from "./steps-by.js";

const KINDS = { sign: ["Signature", "Sign here", 128, 44], initials: ["Initials", "Initials here", 54, 34], date: ["Date", "Date here", 80, 20], other: ["Something else", "Fill in here", 128, 20] }; // name, words, room for what goes there
const TAG = "signflag-", SUBJ = "Sign here mark", KEEP = "pb-flag-words", INK = "#17130F", PAPER = "#ffd23f", H = 26, TIP = 13, GAP = 4, SIZE = 12, MAXW = 210;
const clamp = (v, a, b) => Math.min(Math.max(a, b), Math.max(a, v));
const words = () => { try { const v = JSON.parse(localStorage.getItem(KEEP)); return v && typeof v === "object" ? v : {}; } catch { return {}; } };
const wordFor = (k) => { const w = words()[k]; return typeof w === "string" && w.trim() ? w.trim().slice(0, 30) : KINDS[k][1]; };
const keepWord = (k, t) => { const w = words(); if (t && t !== KINDS[k][1]) w[k] = t; else delete w[k]; try { Object.keys(w).length ? localStorage.setItem(KEEP, JSON.stringify(w)) : localStorage.removeItem(KEEP); } catch {} };
const rtl = (t) => { const m = t.match(/\p{L}/u); return !!m && /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/.test(m[0]); };
const g = document.createElement("canvas").getContext("2d"), wide = (t) => { g.font = `bold 100px ${FAM.sans[4]}`; return (g.measureText(t).width * SIZE) / 100; };
const widthOf = (t) => clamp(wide(t) + TIP + 14, 90, MAXW);

/* ---------- Geometry, in points from the top left of the page as seen. side: where the arrow points, -1 left, 1 right ---------- */
/** The middle of the place a flag points at. */
const spotOf = (o) => ({ x: (o.side < 0 ? o.x : o.x + o.w) + o.side * (GAP + KINDS[o.k][2] / 2), y: o.y + o.h / 2 });
/** A flag for the place around (cx, cy): beside it, on the other side where the page ends. */
function flagAt({ p, k, text, cx, cy, side = rtl(text) ? 1 : -1 }, pg) {
  const w = widthOf(text), far = GAP + KINDS[k][2] / 2, x = (s) => (s < 0 ? cx + far : cx - far - w), ok = (s) => x(s) >= 0 && x(s) + w <= pg.w;
  if (!ok(side) && ok(-side)) side = -side;
  return { t: "flag", p, k, text, side, x: x(side), y: cy - H / 2, w, h: H };
}
const flip = (o, pg) => { const c = spotOf(o), n = flagAt({ ...o, cx: c.x, cy: c.y, side: -o.side }, pg); return { side: n.side, x: n.x }; };
const outline = (w, h, side) => { const a = 0.8, x = (n) => (side < 0 ? n : w - n); return [[x(a), h / 2], [x(TIP), a], [x(w - a), a], [x(w - a), h - a], [x(TIP), h - a]]; };
const SVG = "http://www.w3.org/2000/svg";
function look(o) {
  const s = document.createElementNS(SVG, "svg"), p = document.createElementNS(SVG, "path"), size = Math.min(SIZE, ((o.w - TIP - 10) / (wide(o.text) || 1)) * SIZE);
  s.setAttribute("width", o.w); s.setAttribute("height", o.h); s.setAttribute("aria-hidden", "true"); p.setAttribute("d", "M" + outline(o.w, o.h, o.side).map((q) => q.join(" ")).join("L") + "Z"); p.setAttribute("fill", PAPER); p.setAttribute("stroke", INK); p.setAttribute("stroke-width", 1.4); p.setAttribute("stroke-linejoin", "round"); s.append(p);
  return [s, el("span.sf-w", { dir: "auto", style: { left: (o.side < 0 ? TIP : 0) + "px", right: (o.side < 0 ? 0 : TIP) + "px", fontSize: size + "px", fontFamily: FAM.sans[4] } }, o.text)];
}

/* ---------- In the file ---------- */
/* MadeAs keeps the words the mark was made with. When its comment says something else, a person wrote it: said, which is never cut or dropped. */
const flat = (t) => t.replace(/\s+/g, " ").trim();
/** What a person wrote into a mark, as a plain note where the mark was. */
const noteOf = (o) => ({ t: "note", id: uid(), r: 0, p: o.p, x: o.x + (o.side < 0 ? o.w - 20 : 0), y: o.y + 3, w: 20, h: 20, text: o.said, by: o.by, stroke: PAPER });
/** One flag as a comment of the kind "stamp". o: the flag, rect: its box in the space of the page, m: that space as seen (core visual). */
export async function flagAnnot(doc, o, rect, m) {
  const P = await L.lib(), ctx = doc.context, tmp = P.PDFPage.create(doc), pts = outline(o.w, o.h, o.side), full = await measure(doc, o.text, { size: SIZE, fam: "sans", bold: true }), size = Math.min(SIZE, ((o.w - TIP - 10) / (full || 1)) * SIZE), tw = (full * size) / SIZE;
  tmp.pushOperators(P.setFillingRgbColor(...rgbOf(PAPER)), P.setStrokingRgbColor(...rgbOf(INK)), P.setLineWidth(1.4), P.setLineJoin(1), ...pts.map(([x, y], i) => (i ? P.lineTo : P.moveTo)(x, o.h - y)), P.closePath(), P.fillAndStroke());
  await drawLine(doc, tmp, o.text, { size, fam: "sans", bold: true, color: INK, x: (o.side < 0 ? TIP : 0) + (o.w - TIP - tw) / 2, y: o.h / 2 - size * 0.355 });
  const ap = ctx.register(ctx.formXObject(tmp.getContentStream().operators, { BBox: [0, 0, o.w, o.h], Matrix: [m[0], m[1], m[2], m[3], 0, 0], Resources: tmp.node.Resources() || {} }));
  const dir = (Math.round((Math.atan2(m[1] * o.side, m[0] * o.side) * 180) / Math.PI) + 360) % 360; // where the arrow points on the page itself, which stays true when the page is turned later
  return { Type: "Annot", Subtype: "Stamp", Rect: rect, Contents: P.PDFHexString.fromText(o.said || o.text), MadeAs: P.PDFHexString.fromText(o.text), ...(o.by && { T: P.PDFHexString.fromText(o.by) }), Subj: P.PDFString.of(SUBJ), NM: P.PDFString.of(`${TAG}${o.k}-${dir}-${o.id || uid()}`), F: 4, C: rgbOf(PAPER), M: P.PDFString.fromDate(new Date()), AP: { N: ap } };
}
/** Looks for flags and signature boxes. A file with neither is not touched: {bytes, flags: [], boxes: [], certified: false}. Else bytes is the file without its flags. */
export async function findFlags(js, bytes) {
  const none = { bytes, flags: [], boxes: [], certified: false }; let hit = false;
  for (let i = 0; i < js.numPages && !hit; i += 40) await Promise.all([...Array(Math.min(40, js.numPages - i)).keys()].map(async (k) => { try { if ((await (await js.getPage(i + k + 1)).getAnnotations()).some((a) => a.subtype === "Stamp" || a.fieldType === "Sig")) hit = true; } catch (e) { console.warn(e); } }));
  if (!hit) return none;
  try {
    const P = await L.lib(), doc = await openLib(bytes), N = P.PDFName.of, C = doc.context, res = { ...none, flags: [], boxes: [] }, gone = new Set(), isD = (d) => d instanceof P.PDFDict, str = (d, k) => { try { return d.lookup(N(k))?.decodeText?.() || ""; } catch { return ""; } };
    const up = (d, k) => { for (let n = 0; isD(d) && n < 9; n++, d = d.lookup(N("Parent"))) { const v = d.lookup(N(k)); if (v) return v; } };
    const pages = doc.getPages(), lists = pages.map((pg) => { try { return pg.node.Annots(); } catch { return null; } });
    pages.forEach((page, p) => {
      const a = lists[p]; if (!a) return; const b = page.getCropBox(), R = ((page.getRotation().angle % 360) + 360) % 360, m = R === 90 ? [0, 1, -1, 0, b.x + b.width, b.y] : R === 180 ? [-1, 0, 0, -1, b.x + b.width, b.y + b.height] : R === 270 ? [0, -1, 1, 0, b.x, b.y + b.height] : [1, 0, 0, 1, b.x, b.y], pg = R % 180 ? { w: b.height, h: b.width } : { w: b.width, h: b.height };
      const see = (x, y) => [m[0] * (x - m[4]) + m[1] * (y - m[5]), pg.h - m[2] * (x - m[4]) - m[3] * (y - m[5])];
      for (let i = a.size() - 1; i >= 0; i--) {
        const d = a.lookup(i); if (!isD(d)) continue; const sub = d.lookup(N("Subtype")), nm = str(d, "NM"), mine = sub === N("Stamp") && (nm.startsWith(TAG) || str(d, "Subj") === SUBJ), sig = sub === N("Widget") && up(d, "FT") === N("Sig"); if (!mine && !sig) continue;
        const q = d.lookup(N("Rect"))?.asArray().map((n) => C.lookup(n).asNumber()); if (q?.length !== 4) continue; const [x0, y0] = see(q[0], q[1]), [x1, y1] = see(q[2], q[3]), box = { p, x: Math.min(x0, x1), y: Math.min(y0, y1), w: Math.abs(x1 - x0), h: Math.abs(y1 - y0) };
        if (sig) { if (up(d, "V")) res.certified = true; else if (box.w > 8 && box.h > 5) res.boxes.push({ ...box, k: "sign", text: "Signature box", box: true }); continue; }
        const [, k0, deg] = nm.startsWith(TAG) ? nm.split("-") : [], k = Object.hasOwn(KINDS, k0) ? k0 : "other", now = str(d, "Contents"), made = flat(str(d, "MadeAs")), text = (made || (flat(now).length <= 30 && flat(now)) || KINDS[k][1]).slice(0, 60), said = flat(now) && flat(now) !== (made || KINDS[k][1]) ? now.replace(/\r\n?/g, "\n").trim() : "", by = str(d, "T"), at = (+deg || 0) * Math.PI / 180, vx = deg == null ? -1 : m[0] * Math.cos(at) + m[1] * Math.sin(at), vy = deg == null ? 0 : -(m[2] * Math.cos(at) + m[3] * Math.sin(at));
        // Turned after it was made: a new flag for the same place, upright again.
        const far = GAP + KINDS[k][2] / 2, tall = Math.abs(vy) > 0.5, side = vx > 0 ? 1 : -1;
        res.flags.push({ id: uid(), r: 0, ...(said && { said, by }), ...(tall ? flagAt({ p, k, text, cx: box.x + box.w / 2, cy: vy > 0 ? box.y + box.h + far : box.y - far }, pg) : { ...box, t: "flag", k, text, side }) });
        const ref = a.get(i); if (ref instanceof P.PDFRef) gone.add(ref.tag); const pop = d.get(N("Popup")); if (pop instanceof P.PDFRef) gone.add(pop.tag); a.remove(i);
      }
    });
    if (gone.size) for (const a of lists) for (let i = (a?.size() || 0) - 1; i >= 0; i--) { // its own small window goes too; answers of others stay
      const ref = a.get(i), d = a.lookup(i); if (!isD(d)) continue; const par = d.get(N("Parent")), irt = d.get(N("IRT"));
      if ((ref instanceof P.PDFRef && gone.has(ref.tag)) || (d.lookup(N("Subtype")) === N("Popup") && par instanceof P.PDFRef && gone.has(par.tag))) a.remove(i); else if (irt instanceof P.PDFRef && gone.has(irt.tag)) { d.delete(N("IRT")); d.delete(N("RT")); }
    }
    const order = (l) => l.sort((a, b) => a.p - b.p || a.y - b.y || a.x - b.x); order(res.flags); order(res.boxes);
    if (res.flags.length) res.bytes = await savePdf(doc);
    return res;
  } catch (e) { console.warn(e); return none; }
}

/** How many marks a file has, for tools that make them part of the page. */
export async function countFlags(bytes) { const js = await openJs(bytes); try { return (await findFlags(js, bytes)).flags.length; } finally { js.loadingTask.destroy(); } }

/* ---------- Putting flags on: the tool for the editor ---------- */
export function flagTool(v) {
  const pg = (o) => v.pages[o.p];
  const fit = (o) => {
    const w = widthOf(o.text), p = pg(o), n = { ...o, w, h: H, x: o.side > 0 ? o.x + o.w - w : o.x }; n.x = clamp(n.x, 0, p.w - w); n.y = clamp(n.y, 0, p.h - H);
    const c = spotOf(n).x; if (c < 0 || c > p.w) n.side = -n.side; return n; // the arrow never points off the page
  };
  const props = (d, C, o, ed) => {
    const mem = ed.def.flag, inp = el("input", { type: "text", dir: "auto", value: d.text, maxlength: "30", autocomplete: "off", oninput: () => say(inp.value, false), onchange: () => { say(inp.value, true); keepWord(cur().k, cur().text); } }), cur = () => (o ? ed.get(o.id) : mem);
    const say = (t, done) => { const c = cur(), text = t.trim() || KINDS[c.k][1]; mem.text = text; if (!o) return; ed.put(o.id, { text }); const n = ed.get(o.id); if (rtl(text) !== rtl(c.text)) ed.put(o.id, flip(n, pg(n))); if (done) ed.commit(); };
    const kind = C.pickOne("k", "For", Object.entries(KINDS).map(([k, x]) => [k, x[0]]), (k) => { mem.k = k; mem.text = wordFor(k); inp.value = mem.text; if (o) { ed.put(o.id, { k }); say(mem.text, true); } });
    return [o?.said && el("button.btn.ghost.small", { type: "button", onclick: () => dialog("Comment in this mark", el("div", {}, el("p.sf-said", { dir: "auto" }, o.said), el("p.small", {}, "It is kept in full, also when Sign PDF takes the mark out."))) }, "Read the comment"), kind, el("label.pf", {}, el("span", {}, "Words"), inp),
      o ? el("button.btn.ghost.small", { type: "button", onclick: () => { const n = ed.get(o.id); ed.put(o.id, flip(n, pg(n))); ed.commit(); } }, "Other side")
        : el("button.btn.ghost.small", { type: "button", onclick: () => ed.put1({ t: "flag", ...mem, side: rtl(mem.text) ? 1 : -1, w: widthOf(mem.text), h: H }) }, "Put one in the middle")];
  };
  return {
    tools: { flag: { name: "Sign here", how: "click", hint: "Click the place to sign. The mark stands beside it, and Sign PDF takes it out again.", make: ({ p, x, y, k, text }) => flagAt({ p, k, text, cx: x, cy: y }, v.pages[p]) } },
    types: { flag: { name: "Sign mark", view: look, fit, handles: [], props } }, defs: { flag: { k: "sign", text: wordFor("sign") } },
  };
}
/** The pages may be scrolled out of the window, above or below. */
const bring = (ed) => { const t = ed.box.getBoundingClientRect().top; if (t < -4 || t > (innerWidth < 641 ? 8 : innerHeight * 0.1)) atTop(ed.box); };
/** The list below the pages. */
export function flagList(ed, v) {
  const box = el("section.sf-list", { hidden: true, "aria-label": "Sign marks" }); let was, every = false;
  const paint = () => {
    const l = ed.objs.filter((o) => o.t === "flag").sort((a, b) => a.p - b.p || a.y - b.y || a.x - b.x), key = l.map((o) => o.id + o.p + o.text).join(); if (key === was) return; was = key; box.hidden = !l.length; if (!l.length) return box.replaceChildren();
    box.replaceChildren(...[el("p.sf-n", { role: "status" }, el("b", {}, `${plural(l.length, "mark")} on ${plural(new Set(l.map((o) => o.p)).size, "page")}`)),
      el("ul", {}, l.slice(0, every ? l.length : 12).map((o) => el("li", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { ed.setTool("select"); bring(ed); v.goto(o.p, o.y, o.x + o.w / 2); ed.pick(o.id); } }, el("span", {}, el("bdi", {}, o.text), ` · page ${o.p + 1}${o.said ? " · has a comment" : ""}`))))),
      l.length > 12 && !every && el("p", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { every = true; was = ""; paint(); box.querySelectorAll("li button")[12]?.focus(); } }, `Show all ${l.length}`)),
      el("p.small", {}, "The marks show where to sign. They do not check who signs. Sign PDF takes them out of the signed copy. In other programs they are comments and can be deleted there."),
      el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { ed.setTool("select"); const c = l.filter((o) => o.said).length; ed.objs = ed.objs.flatMap((o) => (o.t !== "flag" ? [o] : o.said ? [noteOf(o)] : [])); ed.put(); ed.commit(); if (c) toast(`${plural(c, "mark")} had a comment in ${c > 1 ? "them" : "it"}. Kept as ${c > 1 ? "notes" : "a note"}.`); v.stage.focus({ preventScroll: true }); } }, l.length > 1 ? "Remove all marks" : "Remove the mark"))].filter(Boolean));
  };
  ed.onchange(paint); paint(); return box;
}
/** A file signed with a certificate: ask before it is changed. */
export const askCertified = () => dialog("This file is signed with a certificate", el("p", {}, "Adding marks changes the file, and that signature stops being valid. Put the marks on a copy that is not signed yet, if you have one."), [{ label: "Save anyway", value: () => true }, { label: "Go back", ghost: true, value: () => null }]);

/* ---------- Signing: from place to place ---------- */
export function flagGuide(ed, v, { flags, boxes }, s3) {
  const all = [...flags.map((f) => ({ ...f, ...spotOf(f), f })), ...boxes.map((b) => ({ ...b, bx: b, x: b.x + b.w / 2, y: b.y + b.h / 2 }))].sort((a, b) => a.p - b.p || a.y - b.y || a.x - b.x), n = all.length; let cur = -1, done = new Set(), forced = false, near = false; const guess = all.some((a) => a.guess); // found by its looks: shown as a guess, and never asked about
  const room = (a) => (a.bx ? a.bx : { x: a.x - KINDS[a.k][2] / 2, y: a.y - 32, w: KINDS[a.k][2], h: 40 });
  /* what is on a place: each thing counts for the nearest one it touches */
  const check = () => {
    done = new Set();
    for (const o of ed.objs) {
      if (/^(mark|link|note)$/.test(o.t) || o.nm === "Whiteout" || (o.t === "text" && !o.text.trim())) continue; let best = -1, far = Infinity;
      all.forEach((a, i) => { if (a.p !== o.p) return; const r = room(a); if (Math.min(r.x + r.w, o.x + o.w) - Math.max(r.x, o.x) < 3 || Math.min(r.y + r.h, o.y + o.h) - Math.max(r.y, o.y) < 3) return; const d = Math.hypot(o.x + o.w / 2 - r.x - r.w / 2, o.y + o.h / 2 - r.y - r.h / 2); if (d < far) { far = d; best = i; } });
      if (best >= 0) done.add(best);
    }
  };
  const bar = el("div.sf-bar", { role: "group", "aria-label": "Places to sign" }), line = el("p", { role: "status" }), acts = el("p.sf-a");
  bar.append(line, acts);
  const ring = el("i.sf-ring", { "aria-hidden": "true" });
  all.forEach((a, i) => { a.el = a.f ? el("button.sf-f" + (a.f.side > 0 ? ".sf-r" : ""), { type: "button", tabindex: "-1", onpointerdown: (e) => e.stopPropagation(), onclick: () => { goTo(i, false); if (!done.has(i)) act(); }, style: { left: a.f.x + "px", top: a.f.y + "px", width: a.f.w + "px", height: a.f.h + "px" } }, look(a.f)) : el("i.sf-b", { hidden: guess, style: { left: a.bx.x + "px", top: a.bx.y + "px", width: a.bx.w + "px", height: a.bx.h + "px" } }); v.pages[a.p].under.append(a.el); });
  const btn = (t, f, ghost) => el("button.btn.small" + (ghost ? ".ghost" : ""), { type: "button", onclick: f }, t);
  const next = () => { for (let s = 1; s <= n; s++) { const i = (cur + s + n) % n; if (!done.has(i) && i !== cur) return i; } return (cur + 1) % n; };
  /* A signature in hand that stands on no place yet, and the place it can go to. */
  const loose = () => { const o = ed.get(); if (!o || !/^(Signature|Initials)$/.test(o.nm)) return null; const i = done.has(cur) || cur < 0 ? next() : cur, a = all[i], r = a && !done.has(i) && all.every((q) => { if (q.p !== o.p) return true; const s = room(q); return Math.min(s.x + s.w, o.x + o.w) - Math.max(s.x, o.x) < 3 || Math.min(s.y + s.h, o.y + o.h) - Math.max(s.y, o.y) < 3; }); return r && a.k === { Signature: "sign", Initials: "initials" }[o.nm] ? { o, i, a } : null; };
  const take1 = () => { const l = loose(); if (!l) return false; cur = l.i; ed.put(l.o.id, onto(l.o, l.a)); ed.commit(); goTo(l.i); ed.pick(l.o.id); return true; }, goes = (l) => `Put it on the ${l.a.bx && !l.a.guess ? "box" : l.a.f ? "place" : "line"}, page ${l.a.p + 1}`;
  /** For the row of buttons: the same, while it asks where the signature goes. */
  ed.line = () => { check(); const l = loose(); return l ? { label: goes(l), run: take1 } : null; };
  const DO = { sign: "Add my signature", initials: "Add my initials", date: "Add the date", other: "Type here" };
  let was;
  const paint = () => {
    check(); const left = n - done.size, a = all[cur], ok = done.has(cur), hand = loose(), key = [cur, [...done].sort(), hand && hand.o.id + hand.i].join("|"); if (key === was) return; was = key;
    all.forEach((x, i) => { x.el.classList.toggle("on", done.has(i)); if (x.f) x.el.setAttribute("aria-label", `${x.text}, page ${x.p + 1}${done.has(i) ? ", done" : ""}`); });
    if (a) { const r = room(a); Object.assign(ring.style, { left: r.x + "px", top: r.y + "px", width: r.w + "px", height: r.h + "px" }); ring.classList.toggle("ok", ok); v.pages[a.p].under.append(ring); }
    const rest = left ? `${left === n ? "" : `${done.size} of ${n} done. `}${a ? `${plural(left, "place")} still empty.` : ""}` : "Every place has something on it.";
    line.replaceChildren(...(a ? [el("b", {}, guess && !ok && n < 2 ? "" : `${ok ? "✓ Done" : `Place ${cur + 1} of ${n}`}: `, el("bdi", {}, a.text), `, page ${a.p + 1}`), " ", el("span", {}, guess ? (ok ? "" : "Is this the right place?") : rest), a.f?.said && el("span.sf-c", {}, el("b", {}, "Comment: "), el("bdi", {}, a.f.said))].filter(Boolean) : guess ? [el("b", {}, n > 1 ? `${n} places look like signing lines.` : "This looks like the signing line: "), n < 2 && el("bdi", {}, all[0].text), n < 2 && `, page ${all[0].p + 1}`].filter(Boolean) : [el("b", {}, `${plural(n, "place")} to sign`), " ", el("span", {}, rest)]));
    const had = acts.contains(document.activeElement);
    acts.replaceChildren(...(hand ? [btn(goes(hand), take1)] : a ? [!ok && btn(DO[a.k], act), n > 1 && btn("Next place", () => goTo(next()), !ok || !left)].filter(Boolean) : [btn(guess ? "Go to the signing line" : n > 1 ? "Go to the first" : "Go to it", () => goTo(next()))]));
    if (had) (acts.querySelector("button") || v.stage).focus({ preventScroll: true });
  };
  function goTo(i, move = true) {
    ed.stopEdit(); cur = i; const a = all[i]; paint(); if (!done.has(i)) ed.setTool({ date: "date", other: "text" }[a.k] || "select"); else ed.setTool("select");
    if (!move) return; bring(ed); if (!near && v.z < 0.6) v.setZoom(0.8); near = true; // on a phone the words are too small to read; "Fit" goes back
    const p = v.pages[a.p], S = v.stage, t = S.getBoundingClientRect(), seen = Math.max(120, Math.min(t.bottom, innerHeight - 90) - Math.max(t.top, 0)), mid = a.f ? (a.x + a.f.x + a.f.w / 2) / 2 : a.x; S.scrollTo({ top: p.el.offsetTop + a.y * v.z - seen / 2, left: Math.max(0, p.el.offsetLeft + mid * v.z - S.clientWidth / 2) });
  }
  async function act() {
    const a = all[cur], r = room(a); if (!a || done.has(cur)) return;
    if (a.k === "sign" || a.k === "initials") { forced = true; try { await ed.now(a.k, true); } finally { forced = false; } }
    else { ed.setTool(a.k === "date" ? "date" : "text"); ed.place(v.pages[a.p], { x: r.x + 4, y: a.y - 6 }); }
    if (done.has(cur) && a.k !== "other") acts.querySelector("button")?.focus({ preventScroll: true });
  }
  /** Where a new signature goes: on the place that is open and in view, else as always. */
  ed.aim = (o) => {
    const a = all[cur]; if (!a || done.has(cur) || o.nm !== { sign: "Signature", initials: "Initials" }[a.k]) return null; const p = v.pages[a.p], s = v.stage.getBoundingClientRect(), y = p.el.getBoundingClientRect().top + a.y * v.z; if (!forced && (y < s.top || y > s.bottom)) return null;
    return onto(o, a);
  };
  function onto(o, a) {
    const p = v.pages[a.p], [mw, mh] = a.bx ? [a.bx.w * 0.94, a.guess ? Math.max(24, a.bx.h) : a.bx.h * 0.9] : KINDS[a.k].slice(2), k = Math.min(mw / o.w, mh / o.h), w = o.w * k, h = o.h * k;
    return { p: a.p, w, h, x: clamp(a.guess ? a.bx.x + Math.min(8, (a.bx.w - w) / 2) : a.x - w / 2, 0, p.w - w), y: clamp(a.guess ? a.bx.line - 0.5 - h : a.bx ? a.y - h / 2 : a.y - h * 0.88, 0, p.h - h) };
  }
  const take = el("input", { type: "checkbox", checked: true }), row = flags.length > 0 && el("label.ckl.sf-t", {}, take, el("span", {}, "Take the marks out of the signed copy")); if (row) s3.prepend(row);
  ed.onchange(paint); ed.onpanel = paint; paint();
  return {
    bar, destroy: () => row && row.remove(),
    /** Asks when places are empty. Null: do not save. Else {add: what goes into the file besides, note: what to say about the marks}. */
    async ask() {
      check(); if (guess) return { add: [], note: "" }; const l = all.map((a, i) => [a, i]).filter(([, i]) => !done.has(i)), open = l.flatMap(([a]) => (a.f ? [a.f] : [])), one = l.length === 1, asks = open.length > 0 && take.checked; let go = "all";
      if (l.length) go = await dialog(l.every(([a]) => a.k === "sign") ? `${plural(l.length, "place")} ${one ? "has" : "have"} no signature yet` : `${plural(l.length, "place")} ${one ? "is" : "are"} still empty`, el("div", {}, asks && el("p", {}, one ? "Is it for somebody else?" : "Are they for somebody else?"), el("ul.sf-e", {}, l.slice(0, 6).map(([a]) => el("li", {}, el("bdi", {}, a.text), `, page ${a.p + 1}`)), l.length > 6 && el("li", {}, `and ${l.length - 6} more`))),
        [...(asks ? [{ label: open.length === 1 ? "Keep that mark" : `Keep those ${open.length} marks`, value: () => "keep" }, { label: flags.length > 1 ? "Take all marks out" : "Take the mark out", ghost: true, value: () => "all" }] : [{ label: "Save anyway", value: () => "all" }]), { label: one ? "Go to it" : "Go to the first", ghost: true, value: () => "go" }]);
      if (go === "go") goTo(l[0][1]); if (!go || go === "go") return null; if (!row) return { add: [], note: "" };
      const stay = !take.checked ? flags : go === "keep" ? open : [], gone = flags.filter((f) => !stay.includes(f)), kept = gone.filter((f) => f.said), n = gone.length, m = stay.length, c = kept.length, is = m > 1 ? "are" : "is";
      return { add: [...stay, ...kept.map(noteOf)], note: [n && `${plural(n, "sign mark")} ${n > 1 ? "were" : "was"} taken out.`, m && (go === "keep" ? `${n ? m : plural(m, "sign mark")} ${is} left for the next person.` : `${plural(m, "sign mark")} ${is} still in the file.`), c && `${plural(c, "mark")} had a comment in ${c > 1 ? "them. The comments are" : "it. The comment is"} kept.`].filter(Boolean).join(" ") };
    },
  };
}
