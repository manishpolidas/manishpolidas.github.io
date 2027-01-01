// Medical file by date: prescriptions, reports, bills and photos in order of date, with a first page that lists them and has room for questions.
// It puts papers in order and does nothing else. A date found in a paper is only offered, because a paper also has a date of birth and a next visit on it. Nothing is written into the browser: the saved file carries its own list, so it can be opened here again. Look: visits.css.
import { L, el, out, rows, readPage, render, openBlob, openJs, openLib, savePdf, visual, drawLine, measure, isRtl, loadImage, canvasOf, toBytes, plural, tick, uid, UserError } from "./core.js";
import { dropzone, field, meter, results, busy, toast, trackLate } from "./ui.js";
import { dateOf } from "./lines.js";
import { dayWay } from "./langs.js";

/* ---------- Days, as "2026-03-12" ---------- */
const SHORT = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), two = (n) => String(n).padStart(2, "0");
const isoOf = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return m > 0 && m < 13 && d > 0 && y > 1899 && y < 2100 && t.getUTCMonth() === m - 1 && t.getUTCFullYear() === y ? `${y}-${two(m)}-${two(d)}` : null; };
const nice = (s) => { const [y, m, d] = s.split("-"); return dayWay === "en-US" ? `${SHORT[m - 1]} ${+d}, ${y}` : `${+d} ${SHORT[m - 1]} ${y}`; }, today = () => { const t = new Date(); return isoOf(t.getFullYear(), t.getMonth() + 1, t.getDate()); };
const latin = (s) => s.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).replace(/[٠-٩۰-۹]/g, (c) => c.charCodeAt(0) & 15); // Hindi and Arabic digits
/** The dates with a year in a text -> [{d, alt: the other way to read it, raw}]. Where a day over 12 shows which number is the day, that is used for the whole paper. */
export function datesOf(text) {
  const got = [], top = new Date().getFullYear() + 2;
  for (const line of latin(text).split("\n")) {
    const w = line.replace(/([\p{L})]):(?=\d)/gu, "$1: ").replace(/([:,;(])(?=\d)/g, "$1 ").replace(/(\w)\s+([-/])\s+(?=\w)/g, "$1$2").split(/\s+/).map((s) => s.replace(/^[("'[]+|[)"'\]]+$/g, ""));
    for (let i = 0; i < w.length; i++) for (let n = Math.min(4, w.length - i); n; n--) {
      const raw = w.slice(i, i + n).join(" ").replace(/[.]$/, ""), q = dateOf(raw); if (!q?.y) continue;
      if (q.y > top && /\D\d\d$/.test(raw)) q.y -= 100; if (q.y <= top) got.push(q); i += n - 1; break;
    }
  }
  const l = got.filter((q) => !q.named), dm = l.some((q) => q.a > 12), md = l.some((q) => q.b > 12), one = dm !== md ? (dm ? "d" : "m") : null, res = [];
  for (const q of got) {
    const d = isoOf(q.y, q.b, q.a), m = isoOf(q.y, q.a, q.b), r = q.named || q.a === q.b ? { d } : one === "d" || !m ? { d } : one === "m" || !d ? { d: m } : { d, alt: m };
    if (r.d && !res.some((x) => x.d === r.d && x.alt === r.alt)) res.push({ ...r, raw: q.raw });
  }
  return res;
}

/* ---------- Opening ---------- */
/** A JPEG as it is, without the camera's notes (place, camera), and what they said: {bytes, turn: 1 to 8, shot: the day}. */
function camera(b) {
  const keep = [b.subarray(0, 2)], r = { turn: 1, shot: null }; let p = 2;
  for (let n; p + 4 < b.length && b[p] === 255 && b[p + 1] !== 0xda; p += n) {
    n = 2 + ((b[p + 2] << 8) | b[p + 3]); if (b[p + 1] !== 0xe1) { keep.push(b.subarray(p, p + n)); continue; }
    try {
      if (b[p + 4] !== 69 || b[p + 5] !== 120) continue; const v = new DataView(b.buffer, b.byteOffset + p + 10, n - 10), le = v.getUint8(0) === 73, u2 = (o) => v.getUint16(o, le), u4 = (o) => v.getUint32(o, le);
      const list = (o) => { for (let i = 0, c = u2(o); i < c; i++) { const e = o + 2 + i * 12, t = u2(e); if (t === 0x112) r.turn = u2(e + 8); else if (t === 0x8769) list(u4(e + 8)); else if (t === 0x9003) { let s = ""; for (let k = 0; k < 10; k++) s += String.fromCharCode(v.getUint8(u4(e + 8) + k)); const m = /^(\d{4}):(\d\d):(\d\d)$/.exec(s); if (m) r.shot = isoOf(+m[1], +m[2], +m[3]); } } };
      list(u4(4));
    } catch { /* notes that cannot be read say nothing */ }
  }
  keep.push(b.subarray(p)); return { ...r, bytes: new Uint8Array(keep.reduce((a, x) => { a.set(x, a.at); a.at += x.length; return a; }, Object.assign(new Uint8Array(keep.reduce((a, x) => a + x.length, 0)), { at: 0 }))) };
}
/** A picture -> a PDF of one page in its shape, so that everything after this knows only one kind of paper. */
async function photo(f) {
  const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }); let im;
  try { im = await loadImage(f.file); } catch { throw new UserError(`This browser cannot read “${f.name}”. Save it as a JPG first, then add it.`); }
  const b = f.bytes, c = b[0] === 255 && b[1] === 0xd8 ? camera(b) : null; let pic = null, rot = 0;
  if (c && [1, 3, 6, 8].includes(c.turn)) { try { pic = await d.embedJpg(c.bytes); rot = { 1: 0, 3: 180, 6: 90, 8: 270 }[c.turn]; } catch { /* drawn again below */ } } else if (b[0] === 0x89 && b[1] === 0x50) { try { pic = await d.embedPng(b); await pic.embed(); } catch { pic = null; } }
  if (!pic) { const k = Math.min(1, 4000 / Math.max(im.naturalWidth || 1, im.naturalHeight || 1)); pic = await d.embedJpg(await toBytes(canvasOf(im, (im.naturalWidth || 800) * k, (im.naturalHeight || 600) * k, "#fff"), "image/jpeg", 0.92)); }
  const wide = pic.width > pic.height, k = Math.min((wide ? 842 : 595) / pic.width, (wide ? 595 : 842) / pic.height), pg = d.addPage([pic.width * k, pic.height * k]); pg.drawImage(pic, { x: 0, y: 0, width: pg.getWidth(), height: pg.getHeight() }); pg.setRotation(P.degrees(rot));
  return { blob: new Blob([await savePdf(d)]), shot: c?.shot };
}
const KEY = { paper: "PBPaper", first: "PBFirst", foot: "PBFoot", box: "PBBox" };
const told = (n, k) => { try { return JSON.parse(n.lookup(L.pdf.PDFName.of(k)).decodeText()); } catch { return null; } };
/** A file made here -> its papers, its first page as typed, and the pages as they were before the numbers were put on. Null for any other PDF. */
async function unpack(bytes) {
  const P = await L.lib(), N = P.PDFName.of; let d; try { d = await openLib(bytes); } catch { throw new UserError("could not be read. Repair it first, then add it."); }
  const ps = d.getPages(), mine = ps.map((p) => told(p.node, KEY.paper)); if (!mine.some((x) => x?.i)) return { n: ps.length }; let first = null; const list = [], gone = [];
  for (const [i, p] of ps.entries()) {
    const f = told(p.node, KEY.first); if (f) { first ||= f; gone.push(i); continue; }
    const at = p.node.get(N(KEY.foot)), c = p.node.Contents(); if (at && c instanceof P.PDFArray) for (let k = c.size() - 1; k >= 0; k--) if (String(c.get(k)) === String(at)) { c.remove(k); break; }
    const b = told(p.node, KEY.box); if (b) { p.setMediaBox(...b.m); if (b.c) p.setCropBox(...b.c); else p.node.delete(N("CropBox")); } for (const k of Object.values(KEY)) p.node.delete(N(k));
    const q = mine[i], was = list.at(-1); if (q && was?.i === q.i) was.ix.push(i - gone.length); else if (!q && was && !was.i) was.ix.push(i - gone.length); else list.push({ ...(q || {}), ix: [i - gone.length] });
  }
  for (const i of gone.reverse()) d.removePage(i); d.catalog.delete(N("Outlines")); d.catalog.delete(N("PageMode")); return { first, list, blob: new Blob([await savePdf(d)]) };
}

/* ---------- The file ---------- */
const { min, max } = Math, KINDS = ["Prescription", "Report", "Picture", "Bill", "Letter", "Other"];
/** Text in lines that fit in w points. A word longer than that is cut. */
async function wrap(doc, text, w, o) {
  const res = []; for (const para of text.split("\n")) { let line = ""; for (let word of para.split(/\s+/)) { const t = line ? line + " " + word : word; if ((await measure(doc, t, o)) <= w) { line = t; continue; } if (line) res.push(line); while (word.length > 1 && (await measure(doc, word, o)) > w) { let n = word.length - 1; while (n > 1 && (await measure(doc, word.slice(0, n), o)) > w) n--; res.push(word.slice(0, n)); word = word.slice(n); } line = word; } res.push(line); }
  return res;
}
const cut = (list) => { const ds = list.filter((p) => p.d).map((p) => p.d).sort(); return !ds.length ? "" : ds[0] === ds.at(-1) ? nice(ds[0]) : `${nice(ds[0])} to ${nice(ds.at(-1))}`; };
/** The first page or pages. Drawn once to count them, then for good, when the page numbers are known. list: papers with n (pages), at (first page in the file, from 0). */
async function cover(doc, S, list, me, add) {
  const P = L.pdf, [W, H] = S, M = 50, IN = W - 2 * M, pages = []; let pg, y;
  const next = () => { pg = add(pages.length); pages.push(pg); y = H - 38; }, need = (h) => { if (y - h < 44) { next(); return true; } return false; }, col = (h) => P.rgb(...h), INK = "#111111", SOFT = "#444444";
  const put = async (t, x, w, o) => { const r = isRtl(t); await drawLine(doc, pg, t, { ...o, x: r ? x + w - (await measure(doc, t, o)) : x, y }); }, para = async (t, o, gap = 1.35) => { for (const l of await wrap(doc, t, IN, o)) { need(o.size * gap); y -= o.size * gap; await put(l, M, IN, o); } }, rule = (yy, k = 0.6, c = [0.6, 0.6, 0.6]) => pg.drawLine({ start: { x: M, y: yy }, end: { x: W - M, y: yy }, thickness: k, color: col(c) });
  next(); await para("Medical file", { size: 15, color: SOFT }); if (me.name) await para(me.name, { size: 26, bold: true, color: INK }, 1.4); if (me.born) await para("Date of birth: " + me.born, { size: 13, color: INK }, 1.7);
  const span = cut(list), total = list.reduce((a, p) => a + p.n, 0); await para(`${span ? `Papers from ${span}. ` : ""}${plural(list.length, "paper")}, ${plural(total, "page")}.`, { size: 13, color: INK }, 1.7); y -= 3; await para("This page lists the papers in order of date. It says nothing about what is in them and does not replace the doctor's own file.", { size: 9, color: SOFT }, 1.4); y -= 10;
  // The list: date, what, where, page
  const cols = [[M, 78], [M + 88, 128], [M + 226, IN - 226 - 46]], o = { size: 11.5, color: INK }, head = async () => { y -= 14; for (const [i, t] of ["Date", "What", "Doctor or place"].entries()) await put(t, ...cols[i], { size: 10, bold: true, color: SOFT }); const w = await measure(doc, "Page", { size: 10, bold: true }); await drawLine(doc, pg, "Page", { x: W - M - w, y, size: 10, bold: true, color: SOFT }); y -= 6; rule(y, 1.2, [0.1, 0.1, 0.1]); };
  await head(); let loose = false;
  for (const p of list) {
    if (!p.d && !loose) { loose = true; if (list.some((q) => q.d)) { if (need(60)) await head(); y -= 24; await put("Without a date", M, IN, { size: 11.5, bold: true, color: INK }); y -= 7; rule(y); } }
    const cells = [[p.d ? nice(p.d) : ""], await wrap(doc, p.k || "Paper", cols[1][1], o), await wrap(doc, p.w, cols[2][1], o)], h = max(...cells.map((c) => c.length)) * 14.5 + 9.5; if (need(h)) await head(); const top = y;
    for (const [i, c] of cells.entries()) { y = top - 15.5; for (const l of c) { await put(l, ...cols[i], i ? o : { ...o, bold: true }); y -= 14.5; } } const no = String(p.at + 1), w = await measure(doc, no, { ...o, bold: true }); y = top - 15.5; await drawLine(doc, pg, no, { ...o, bold: true, x: W - M - w, y }); y = top - h; rule(y);
    if (p.ref) { const N = P.PDFName.of, a = doc.context.obj({ Type: "Annot", Subtype: "Link", Rect: [M, y, W - M, top], Border: [0, 0, 0], Dest: [p.ref, "XYZ", null, null, null] }); a.set(N("Contents"), P.PDFHexString.fromText(`Go to page ${no}`)); pg.node.addAnnot(doc.context.register(a)); }
  }
  // Room for questions, always whole
  const q = me.ask.trim() ? await wrap(doc, me.ask.trim(), IN, { size: 13 }) : [], room = 40 + min(20, max(5, q.length)) * 25; y -= 14; need(room); y -= 22; await put("What I want to ask", M, IN, { size: 15, bold: true, color: INK }); y -= 6;
  for (let i = 0; i < max(5, q.length); i++) { need(26); y -= 24; if (q[i]) { y += 4; await put(q[i], M, IN, { size: 13, color: INK }); y -= 4; } rule(y); }
  return pages;
}
/** Where a page number covers nothing: a light and empty place at the foot, 0 middle, 1 right, 2 left. Null: there is none, so the page gets a strip below. */
function empty(c, z) {
  const k = c.width / z.w, w = 40 * z.s * k, h = 17 * z.s * k, g = c.getContext("2d"); for (const [i, x] of [(c.width - w) / 2, c.width - w - 18 * z.s * k, 18 * z.s * k].entries()) { const d = g.getImageData(max(0, Math.floor(x)), max(0, Math.floor(c.height - h - 7 * z.s * k)), Math.ceil(w), Math.ceil(h)).data; let low = 255, sum = 0; for (let q = 0; q < d.length; q += 4) { const v = min(d[q], d[q + 1], d[q + 2]); low = min(low, v); sum += v; } if (low > 190 && sum / (d.length / 4) > 225) return i; }
  return null;
}
const sized = (w, h) => ({ w, h, s: min(5, max(0.6, min(w, h) / 595)) });
async function foot(doc, pg, no, pic) {
  const P = L.pdf, N = P.PDFName.of, R = ((pg.getRotation().angle % 360) + 360) % 360, m = pg.getMediaBox(), c0 = pg.node.lookup(N("CropBox")) || pg.node.lookup(N("Parent"))?.lookup?.(N("CropBox")), c = pg.getCropBox(), z = sized(R % 180 ? c.height : c.width, R % 180 ? c.width : c.height), at = empty(pic, z), t = String(no), size = 10 * z.s, w = await measure(doc, t, { size }), strip = at == null ? 22 * z.s : 0;
  if (strip) {
    const grow = (b) => (R === 0 ? [b.x, b.y - strip, b.width, b.height + strip] : R === 90 ? [b.x, b.y, b.width + strip, b.height] : R === 180 ? [b.x, b.y, b.width, b.height + strip] : [b.x - strip, b.y, b.width + strip, b.height]), l = (b) => [b.x, b.y, b.width, b.height];
    pg.node.set(N(KEY.box), P.PDFHexString.fromText(JSON.stringify({ m: l(m), c: c0 ? l(c) : null }))); const cc = grow(c), x = min(m.x, cc[0]), y = min(m.y, cc[1]); pg.setMediaBox(x, y, max(m.x + m.width, cc[0] + cc[2]) - x, max(m.y + m.height, cc[1] + cc[3]) - y); pg.setCropBox(...cc);
  }
  await visual(pg, async ({ w: W }) => { if (strip) pg.drawRectangle({ x: 0, y: 0, width: W, height: strip, color: P.rgb(1, 1, 1) }); await drawLine(doc, pg, t, { x: at === 1 ? W - 38 * z.s - w / 2 : at === 2 ? 38 * z.s - w / 2 : (W - w) / 2, y: strip ? 7 * z.s : 11 * z.s, size, bold: true, color: "#111111" }); });
  const a = pg.node.Contents(); if (a instanceof P.PDFArray) pg.node.set(N(KEY.foot), a.get(a.size() - 1));
}
function outline(d, list) {
  const P = L.pdf, N = P.PDFName.of, C = d.context, root = C.nextRef(), refs = list.map(() => C.nextRef());
  list.forEach(([t, ref], i) => { const o = C.obj({ Dest: [ref, "XYZ", null, null, null] }); o.set(N("Title"), P.PDFHexString.fromText(t)); o.set(N("Parent"), root); if (i) o.set(N("Prev"), refs[i - 1]); if (refs[i + 1]) o.set(N("Next"), refs[i + 1]); C.assign(refs[i], o); });
  C.assign(root, C.obj({ Type: "Outlines", First: refs[0], Last: refs.at(-1), Count: refs.length })); d.catalog.set(N("Outlines"), root); d.catalog.set(N("PageMode"), N("UseOutlines"));
}
/** The value of a digital signature is only good in its own file. Its picture stays. */
function unsign(pg) { const P = L.pdf, N = P.PDFName.of; let n = 0; for (const r of pg.node.Annots()?.asArray() || []) for (let o = pg.doc.context.lookup(r), k = 0; o instanceof P.PDFDict && k < 4; o = o.lookup(N("Parent")), k++) { const v = o.lookup(N("V")); if (v instanceof P.PDFDict && v.has(N("ByteRange"))) { o.delete(N("V")); n++; } } return n; }

/* ---------- The page ---------- */
function mount(root) {
  let all = [], cur = null, page = 0, added = 0, reading = false, queue = [], large = false, shown = 0; const apart = new Set();
  const btn = (label, onclick, k, cls = ".ghost.small", more) => el("button.btn" + cls, { type: "button", onclick, ...(k && { "data-k": k }), ...more }, label);
  const dz = dropzone({ multi: true, accept: ".pdf,image/*,.heic,.heif,.dcm", label: "Add the papers", onfiles: (l) => { queue.push(...l); return take(); } }), rm = meter({ stop: true }), m = meter({ stop: true });
  const odd = el("p.bad", { role: "alert", hidden: true }), live = el("p.vh", { role: "status" }), list = el("ol.mf-row", { "aria-label": "The papers, newest first" }), seek = el("div.mf-note", { hidden: true }), sum = el("p.mf-sum");
  const cv = el("canvas", { role: "img" }), see = el("div.mf-see", {}, cv), pgs = el("div.mf-turn"), form = el("div.mf-form"), stage = el("div.mf-stage", { tabindex: "-1" }, see, pgs, form);
  const s2 = el("section.step", { hidden: true }, el("h2", {}, "2. The papers in order"), sum, seek, rm.box, live, el("div.mf-desk", {}, list, stage));
  const name = el("input", { type: "text", maxlength: "80", autocomplete: "off", dir: "auto" }), born = el("input", { type: "text", maxlength: "40", autocomplete: "off", placeholder: "Such as 3 Apr 1951" }), ask = el("textarea", { rows: "5", maxlength: "3000", dir: "auto" }), leave = el("input", { type: "checkbox" });
  const wide = (n) => (n.classList.add("wide"), n), s3 = el("section.step", { hidden: true }, el("h2", {}, "3. The first page"), el("p.small", {}, "It lists the papers with their page numbers, so that a new doctor finds each one. What you leave empty is left out."), wide(field("Whose papers are these?", name)), field("Date of birth", born, "Only if you want it on the page."), wide(field("What I want to ask", ask, "One question on each line. Left empty, five lines are printed to write on by hand.")), el("div.fld.ck", {}, el("label", { for: "mf-leave" }, "Leave the name out of the file name", el("small", {}, "It still stands on the first page and in the papers themselves.")), leave)); leave.id = "mf-leave";
  const go = el("button.btn", { type: "button", onclick: () => make() }, "Make the file"), say = el("p.small.mf-say"), run = el("section.step.run", { hidden: true }, el("h2", {}, "Save"), el("p.acts", {}, go), say, m.box), out1 = el("section.plate.out", { hidden: true, "aria-label": "Result" });
  const plate = el("div.plate.work.mf", {}, el("section.step", {}, el("h2", {}, "1. The papers"), dz.box, odd, el("p.small", {}, "PDFs and photos, all at once. To go on with a medical file you made here, add that file too: its list comes back and new papers go to their place."), el("p.small", {}, "This page puts papers in order. It does not read what is in them for you, and it does not replace the doctor's own file. Nothing is kept in this browser.")), s2, s3, run); root.append(plate, out1);
  const sig = () => JSON.stringify([order().map((p) => [p.id, p.d, p.k, p.w, p.pages.map((q) => q.t)]), name.value, born.value, ask.value, leave.checked]); trackLate(out1, plate, sig);
  // Dates and words given here are nowhere else until the file is made, so leaving asks first. Papers that were only added can be added again.
  let kept = null; const given = () => all.length > 0 && kept !== sig(); addEventListener("beforeunload", (e) => { if (given()) { e.preventDefault(); e.returnValue = ""; } });
  const wipe = () => { out1.hidden = true; out1.replaceChildren(); }, order = () => [...all].sort((a, b) => (a.d && b.d ? (a.d < b.d ? 1 : a.d > b.d ? -1 : a.no - b.no) : (a.d ? 0 : 1) - (b.d ? 0 : 1) || a.no - b.no)), title = (p) => [p.d ? nice(p.d) : "No date", p.k, p.w].filter(Boolean).join(", ");

  /* One thing after the other is drawn, and only a few files are open at once: forty photos would not fit in a phone. */
  const open = new Map(); let line = Promise.resolve(); const inLine = (fn) => { const r = line.then(fn); line = r.catch(() => {}); return r; };
  async function jsOf(s) { let t = open.get(s); if (!t) { t = await openBlob(s.blob); while (open.size > 3) { const [k, o] = open.entries().next().value; open.delete(k); o.destroy().catch(() => {}); } } open.delete(s); open.set(s, t); return t.promise; }
  const draw1 = (q, o) => inLine(async () => { const p = await (await jsOf(q.s)).getPage(q.i + 1); return render(p, { ...o, rotation: (p.rotate + q.t) % 360 }); });

  async function take() {
    if (reading) return; reading = true; const mine = given(); wipe(); odd.hidden = true; const bad = [], fresh = []; let k = 0, names = 0; s2.hidden = false; show();
    try {
      for (let seen = 0; queue.length || seen < fresh.length; ) {
        if (!queue.length) { rm.set(seen / fresh.length, `Looking for dates in paper ${seen + 1} of ${fresh.length}`); await look(fresh[seen++], false); continue; }
        const f = queue[0]; rm.set(k / (k + queue.length), `Opening paper ${k + 1} of ${k + queue.length}`); await tick(); const b = f.bytes;
        try {
          if (/\.dcm$/i.test(f.name) || (b[128] === 68 && b[129] === 73 && b[130] === 67 && b[131] === 77)) throw new UserError(`“${f.name}” is a picture from a hospital disc. This page cannot read those. The viewer on the disc can often save it as JPG.`);
          if (!f.pdf) { const { blob, shot } = await photo(f), s = { blob }; fresh.push({ f, shot, scan: true, photo: true, pages: [{ s, i: 0, t: 0 }] }); }
          else {
            let u; try { u = await unpack(f.bytes); } catch (e) { throw e instanceof UserError ? new UserError(`“${f.name}” ${e.message}`) : e; }
            if (!u.list) { const s = { blob: new Blob([f.bytes]) }; fresh.push({ f, pages: Array.from({ length: u.n }, (_, i) => ({ s, i, t: 0 })) }); }
            else {
              const s = { blob: u.blob }; let twice = 0; for (const q of u.list) if (q.i && [...all, ...fresh].some((p) => p.id === q.i)) twice++; else fresh.push({ f, id: q.i, d: q.d || null, k: q.k || "", w: q.w || "", own: true, pages: q.ix.map((i) => ({ s, i, t: 0 })) });
              if (twice) bad.push(`${plural(twice, "paper")} of “${f.name}” ${twice === 1 ? "is" : "are"} already here and ${twice === 1 ? "was" : "were"} not added again.`);
              if (u.first) { if (!name.value.trim()) name.value = u.first.name || ""; else if (u.first.name && u.first.name !== name.value.trim()) bad.push(`The first page of “${f.name}” has the name ${u.first.name}. This page keeps ${name.value.trim()}.`); if (!born.value) born.value = u.first.born || ""; if (!ask.value) ask.value = u.first.ask || ""; if (u.first.leave) leave.checked = true; names++; }
            }
          }
        } catch (e) { if (e?.name === "Stopped") throw e; if (!(e instanceof UserError)) console.warn(e); bad.push(e instanceof UserError ? e.message : `“${f.name}” could not be opened, so it was left out.`); }
        queue.shift(); k++;
      }
      rm.done();
    } catch (e) { queue = []; rm.fail(e, false, { say: "Stopped. The papers opened so far are here." }); }
    for (const p of fresh) { p.id ||= uid(); p.no = added++; p.d ||= null; p.k ||= ""; p.w ||= ""; p.finds ||= []; p.txt ||= ""; } all.push(...fresh); reading = false; if (bad.length) { odd.textContent = bad.join(" "); odd.hidden = false; }
    if (!mine) kept = sig(); if (!all.length) { s2.hidden = s3.hidden = run.hidden = true; return; } busy(true); const twins = fresh.filter(twinOf); if (twins.length || !all.includes(cur)) go2(twins.find((p) => !p.d) || twins.at(-1) || order().find((p) => !p.d) || order()[0], false); else { show(); twin(); }
    if (names) toast("Your medical file is open. New papers go to their place."); // last, so that it stands above the bar in its final height
  }
  /** Looks for dates in the first pages of a paper. ocr: pictures are read too. */
  async function look(p, ocr) {
    const txt = [], src = new Map(); try { for (const q of p.pages.slice(0, 3)) { let d = src.get(q.s); if (!d) src.set(q.s, (d = await openJs(new Uint8Array(await q.s.blob.arrayBuffer())))); const r = await readPage(await d.getPage(q.i + 1), { ocr: ocr ? "auto" : "off" }); if (r.needs) p.scan = true; txt.push(rows(r.items).map((x) => x.segs.map((s) => s.text).join(" ")).join("\n")); } if (ocr) p.read = true; } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); if (ocr) throw e; } finally { for (const d of src.values()) d.loadingTask.destroy().catch(() => {}); }
    p.txt = txt.join("\n"); p.finds = datesOf(p.txt);
  }
  const unread = () => all.filter((p) => p.scan && !p.read && !p.d);
  async function readAll() {
    const l = unread(); reading = true; show(); let got = 0; try { for (const [i, p] of l.entries()) { rm.set(i / l.length, `Reading ${i + 1} of ${l.length}. The first one takes longest.`); await look(p, true); if (p.finds.length) got++; if (p === cur) paint(); } rm.done(); toast(got ? `Dates found in ${got} of ${plural(l.length, "paper")}. Tap the right one in each.` : "No dates were found. Type them from the papers."); } catch (e) { await rm.fail(e, false, { say: "Stopped. What was read so far is kept." }); }
    reading = false; show(); paint(); if (queue.length) await take();
  }

  /* The row of papers */
  function thumb(p) {
    const q = p.pages[0], key = p.pages[0].t; if (p.pic?.key === key) return p.pic.c; const c = el("canvas", { "aria-hidden": "true" }); p.pic = { key, c }; draw1(q, { width: 150 }).then((x) => { c.width = x.width; c.height = x.height; c.getContext("2d").drawImage(x, 0, 0); }).catch((e) => console.warn(e)); return c;
  }
  function show(focus) {
    const l = order(), un = l.filter((p) => !p.d).length, at = focus || document.activeElement?.dataset?.k; s3.hidden = run.hidden = !all.length; list.hidden = stage.hidden = !all.length; const kids = []; let head = false;
    for (const p of l) { if (!p.d && !head) { head = true; kids.push(el("li.mf-cut", {}, "Without a date")); } kids.push(el("li", {}, el("button.mf-one", { type: "button", "data-k": "p" + p.id, "aria-current": String(p === cur), onclick: () => go2(p, true) }, thumb(p), el("span", {}, el("b", {}, p.d ? nice(p.d) : "No date"), el("i", { dir: "auto" }, [p.k, p.w].filter(Boolean).join(", ") || p.f.name), !reading && twinOf(p) && el("em", {}, "Here twice?")))));
    }
    list.replaceChildren(...kids); if (at) plate.querySelector(`[data-k="${at}"]`)?.focus({ preventScroll: true }); const on = list.querySelector("[aria-current=true]"); if (on) { const a = on.getBoundingClientRect(), b = list.getBoundingClientRect(); if (a.left < b.left || a.right > b.right) list.scrollLeft += a.left - b.left - 20; if (a.top < b.top || a.bottom > b.bottom) list.scrollTop += a.top - b.top - 60; }
    sum.textContent = !all.length ? "" : `${plural(all.length, "paper")}, newest first. ${un ? `${un} ${un === 1 ? "has" : "have"} no date yet.` : "All have a date."}`; const r = unread(); seek.hidden = !r.length || reading; if (!seek.hidden) seek.replaceChildren(el("p", {}, `${r.length === 1 ? "1 paper is a photo or scan" : `${r.length} papers are photos or scans`}, so no date was looked for. You can type it, or let this page read the pictures. That happens on this device and takes a while.`), btn("Look for dates in the pictures", readAll, "ocr"));
    go.disabled = reading || !all.length; const bare = l.filter((p) => !p.k); say.replaceChildren(...[un > 0 && `${un} without a date, at the end. `, bare.length > 0 && `${plural(bare.length, "paper")} ${bare.length === 1 ? "does" : "do"} not say what ${bare.length === 1 ? "it is" : "they are"}, so the list only says “Paper” there. `, bare.length > 0 && el("button.lnk", { type: "button", "data-k": "bare", onclick: () => { go2(order().find((p) => !p.k), true); form.querySelector("select")?.focus({ preventScroll: true }); } }, "Show the first one")].filter(Boolean)); say.hidden = !un && !bare.length; nav();
  }
  const neighbour = (d) => { const l = order(); return l[l.indexOf(cur) + d]; };
  function go2(p, move) { cur = p; page = 0; large = false; paint(); show(); if (move && p) { live.textContent = `Paper ${order().indexOf(p) + 1} of ${all.length}. ${title(p)}`; if (innerWidth < 800) stage.scrollIntoView({ block: "start" }); } }

  /* The chosen paper */
  const navBox = el("div.mf-nav"); let twinBox = el("div"), warn = el("p.small.mf-warn", { role: "status" }), chips = el("div"), dateIn = null;
  async function view() {
    if (!cur) return; const n = ++shown, p = cur, q = p.pages[page]; see.classList.toggle("large", large); cv.setAttribute("aria-label", `Page ${page + 1} of ${p.pages.length}, ${title(p)}`);
    pgs.replaceChildren(...[p.pages.length > 1 && btn("Page before", () => { page--; view(); }, "g0", ".ghost.small", { disabled: !page }), p.pages.length > 1 && el("span", {}, `Page ${page + 1} of ${p.pages.length}`), p.pages.length > 1 && btn("Page after", () => { page++; view(); }, "g1", ".ghost.small", { disabled: page > p.pages.length - 2 }), btn(large ? "Smaller" : "Larger", () => { large = !large; view().then(() => pgs.querySelector("[data-k=lg]")?.focus()); }, "lg"), btn("Turn", () => { q.t = (q.t + 90) % 360; view().then(() => pgs.querySelector("[data-k=tn]")?.focus()); show(); }, "tn", ".ghost.small", { "aria-label": "Turn this page to the right" })].filter(Boolean));
    try { const x = await draw1(q, { width: large ? 1500 : 900 }); if (n !== shown) return; cv.width = x.width; cv.height = x.height; cv.getContext("2d").drawImage(x, 0, 0); } catch (e) { if (n === shown) { cv.width = cv.height = 1; console.warn(e); } }
  }
  function setDate(d, typed) { cur.d = d; if (!typed) dateIn.value = d || ""; offers(); show(); later(); live.textContent = d ? `Date ${nice(d)}. Now paper ${order().indexOf(cur) + 1} of ${all.length}.` : "No date."; }
  const later = () => { warn.textContent = cur.d && cur.d > today() ? "This day has not come yet. Is it the date of the next visit?" : ""; warn.hidden = !warn.textContent; };
  function offers() {
    const at = document.activeElement?.dataset?.k, p = cur, chip = (d) => btn(nice(d), () => setDate(p.d === d ? null : d), "d" + d, ".ghost.small.mf-chip", { "aria-pressed": String(p.d === d) }), sure = p.finds.filter((q) => !q.alt).slice(0, 8), un = p.finds.filter((q) => q.alt).slice(0, 4), kids = [];
    if (sure.length) kids.push(el("p", {}, sure.length === 1 && !un.length ? "Found in the paper. Is it the date of the paper?" : "Found in the paper. Which is the date of the paper?"), el("div.mf-chips", {}, sure.map((q) => chip(q.d))), el("p.small", {}, "It can also be a date of birth, a next visit or the day of printing."));
    for (const q of un) kids.push(el("p", {}, `The paper says ${q.raw}. Which day is that?`), el("div.mf-chips", {}, chip(q.d), chip(q.alt)));
    if (p.shot) kids.push(el("p", {}, `The photo was taken on ${nice(p.shot)}. Is that the date of the paper?`), el("div.mf-chips", {}, chip(p.shot)));
    if (!kids.length) kids.push(el("p.small", {}, p.own ? "" : p.scan && !p.read ? "No date was looked for in this picture." : "No date was found in this paper. Type it if you see one.")); chips.replaceChildren(...kids); if (at) chips.querySelector(`[data-k="${at}"]`)?.focus({ preventScroll: true });
  }
  /** The other copy of a paper: the same file, or the same words. */
  const twinOf = (p) => all.find((x) => x !== p && !apart.has([p.id, x.id].sort().join()) && ((x.f !== p.f && x.f.size === p.f.size && x.f.bytes.every((b, i) => b === p.f.bytes[i])) || (x.txt.length > 80 && x.txt === p.txt && x.pages.length === p.pages.length)));
  function twin() {
    const p = cur, q = twinOf(p); twinBox.replaceChildren(...(q ? [el("div.mf-note", {}, el("p", {}, el("b", {}, "This seems to be here twice. "), `The other one is “${q.f.name}”, ${q.d ? nice(q.d) : "without a date"}.`), el("div.mf-chips", {}, btn("Leave this one out", () => drop(p), "tw"), btn("Keep both", () => { apart.add([p.id, q.id].sort().join()); twin(); show(); })))] : []));
  }
  function nav() {
    if (!cur) return; const l = order(), i = l.indexOf(cur), at = document.activeElement?.dataset?.k, rest = l.filter((p) => !p.d && p !== cur), nx = rest.find((p) => p.no > cur.no) || rest[0], pr = neighbour(-1);
    navBox.replaceChildren(...[nx && btn(`Next without a date (${rest.length})`, () => step(nx), "nx", ".small"), btn("Newer paper", () => step(neighbour(-1)), "nw", ".ghost.small", { disabled: i < 1 }), btn("Older paper", () => step(neighbour(1)), "ol", ".ghost.small", { disabled: i > l.length - 2 }), pr && btn("Belongs to the one before", () => join(pr, cur), "jn", ".ghost.small", { title: title(pr) }), cur.was && btn("Take apart again", () => split(cur), "sp"), btn("Leave out", () => drop(cur), "dr")].filter(Boolean)); if (at) navBox.querySelector(`[data-k="${at}"]`)?.focus({ preventScroll: true });
  }
  const step = (p) => { go2(p, true); if (!document.activeElement || document.activeElement === document.body) stage.focus({ preventScroll: true }); };
  function paint() {
    if (!cur) return; const p = cur; see.scrollTo(0, 0); dateIn = el("input", { type: "date", min: "1900-01-01", max: "2099-12-31", value: p.d || "", oninput: () => { const [y, a, b] = dateIn.value.split("-").map(Number), d = dateIn.value ? isoOf(y, a, b) : null; if (d || (!dateIn.value && !dateIn.validity.badInput)) setDate(d, true); } });
    const free = p.k && !KINDS.includes(p.k), own = el("input", { type: "text", maxlength: "60", autocomplete: "off", dir: "auto", value: free ? p.k : "", oninput: () => { p.k = own.value.trim(); show(); } }), ownF = field("In your own words", own); ownF.hidden = !free && p.k !== "\u200b";
    const kind = el("select", { onchange: () => { ownF.hidden = kind.value !== "own"; p.k = kind.value === "own" ? own.value.trim() : kind.value; show(); if (!ownF.hidden) own.focus(); } }, el("option", { value: "" }, "Not said"), KINDS.map((k) => el("option", { value: k, selected: p.k === k }, k)), el("option", { value: "own", selected: !!free }, "Own words"));
    const known = el("datalist", { id: "mf-known" }, [...new Set(all.map((x) => x.w).filter(Boolean))].map((w) => el("option", { value: w }))), where = el("input", { type: "text", maxlength: "80", autocomplete: "off", dir: "auto", list: "mf-known", value: p.w, oninput: () => { p.w = where.value.trim(); show(); } });
    form.replaceChildren(el("p.mf-file", {}, p.f.name), twinBox, chips, field("Date", dateIn), warn, field("What is it?", kind), ownF, field("Doctor or place", where, "May stay empty."), known, navBox); offers(); twin(); later(); view();
  }
  function drop(p) { const l = order(), i = l.indexOf(p); all = all.filter((x) => x !== p); const back = () => { all.push(p); go2(p, false); }; if (all.length) go2(l[i + 1] || l[i - 1], false); else { cur = null; show(); sum.textContent = "No papers are left. Add some above."; } toast("Left out. Your own file is not touched.", { label: "Put it back", run: back }); stage.focus({ preventScroll: true }); }
  function join(a, b) { const j = { ...a, pages: [...a.pages, ...b.pages], d: a.d || b.d, k: a.k || b.k, w: a.w || b.w, finds: [...a.finds, ...b.finds.filter((q) => !a.finds.some((x) => x.d === q.d))], txt: a.txt + b.txt, scan: a.scan || b.scan, read: a.read && b.read, shot: a.shot || b.shot, was: [a, b], id: uid(), pic: null }; all = all.filter((x) => x !== a && x !== b).concat(j); go2(j, true); toast("The two are one paper now.", { label: "Take apart again", run: () => all.includes(j) && split(j) }); }
  function split(j) { all = all.filter((x) => x !== j).concat(j.was); go2(j.was[1], true); }

  /* Saving */
  async function make() {
    const l = order(), me = { name: name.value.trim().replace(/\s+/g, " "), born: born.value.trim(), ask: ask.value.trim(), leave: leave.checked }; wipe(); go.disabled = true; out1.used = sig(); const n = l.reduce((a, p) => a + p.pages.length, 0);
    try {
      m.set(0.02, "Putting the papers in order"); const P = await L.lib(), N = P.PDFName.of, d = await P.PDFDocument.create({ updateMetadata: false }), srcs = new Map(), done = []; let k = 0, signed = 0;
      for (const p of l) for (const q of p.pages) { if (!srcs.has(q.s)) srcs.set(q.s, []); srcs.get(q.s).push(q); }
      const copy = new Map(); for (const [s, qs] of srcs) { m.set(0.02 + 0.28 * (k / n), "Putting the papers in order"); let from; try { from = await openLib(new Uint8Array(await s.blob.arrayBuffer())); (await d.copyPages(from, qs.map((q) => q.i))).forEach((c, i) => copy.set(qs[i], c)); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); const p = l.find((x) => x.pages.includes(qs[0])); throw new UserError(`“${p.f.name}” could not be added. Leave it out, or repair it first.`); } k += qs.length; await tick(); }
      for (const p of l) { p.n = p.pages.length; p.at = done.length; for (const q of p.pages) { const c = d.addPage(copy.get(q)); signed += unsign(c); if (q.t) c.setRotation(P.degrees((c.getRotation().angle + q.t) % 360)); c.node.set(N(KEY.paper), P.PDFHexString.fromText(JSON.stringify({ i: p.id, d: p.d, k: p.k, w: p.w }))); done.push([c, q]); } }
      // The first page is Letter when most of the papers are, else A4. It is drawn in a file of its own first, to count its pages.
      const us = done.filter(([c]) => Math.abs(min(c.getWidth(), c.getHeight()) - 612) < 3).length * 2 > n, S = us ? [612, 792] : [595.28, 841.89], trial = await P.PDFDocument.create(), c = (await cover(trial, S, l.map((p) => ({ ...p, at: 998 })), me, () => trial.addPage(S))).length, list1 = l.map((p) => ({ ...p, ref: done[p.at][0].ref, at: p.at + c }));
      const fronts = await cover(d, S, list1, me, (i) => d.insertPage(i, S)); for (const f of fronts) f.node.set(N(KEY.first), P.PDFHexString.fromText(JSON.stringify(me)));
      let grown = 0; for (const [i, [pg, q]] of done.entries()) { m.set(0.32 + 0.6 * (i / n), `Page number ${i + 1} of ${n}`); const pic = await draw1(q, { width: 600 }); await foot(d, pg, c + i + 1, pic); pic.width = pic.height = 0; if (pg.node.has(N(KEY.box))) grown++; await tick(); }
      for (const [i, f] of fronts.entries()) { const t = String(i + 1), w = await measure(d, t, { size: 10, bold: true }); await drawLine(d, f, t, { x: (S[0] - w) / 2, y: 24, size: 10, bold: true, color: "#111111" }); }
      outline(d, [["First page", fronts[0].ref], ...list1.map((p) => [title(p) === "No date" ? "No date, paper" : title(p), p.ref])]); d.setTitle("Medical file"); m.set(0.95, "Writing the file"); const bytes = await savePdf(d); m.done();
      const safe = me.name.replace(/[\\/:*?"<>|\u0000-\u001f]+/g, " ").trim(), file = ["Medical file", !leave.checked && safe, nice(today())].filter(Boolean).join(", ") + ".pdf";
      results(out1, [out(file, bytes, { of: [...new Set(l.map((p) => p.f.file))], note: `${plural(l.length, "paper")}, ${plural(n + c, "page")}` })], { did: "Put medical papers in order of date", note: ["Keep this file. Next time, add it here together with the new papers.", me.name && (leave.checked ? "The name is not in the file name. It is on the first page." : "The name is in the file name and on the first page."), "These papers say a lot about a person. On a shared computer, delete the download afterwards.", signed && "Joining takes away a digital signature, so keep the original papers too.", grown && `${plural(grown, "page")} got a narrow strip below for the page number, so that nothing is covered.`, bytes.length > 1e7 && "Is it too large to send? Compress makes it smaller, but fine letters may suffer."].filter(Boolean).join(" ") }); kept = out1.used;
    } catch (e) { await m.fail(e, false, { say: "Stopped. Nothing was saved. Your papers are still here." }); } finally { go.disabled = false; }
  }
  return dz;
}
export default { "medical-file": { mount } };
