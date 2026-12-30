// Notes beside the slides: each slide of a PDF or PowerPoint set next to ruled lines, on paper to print and write on.
// layout() gives one page as plain drawing items (points, y down). The preview and the file are both drawn from it, so they match.
// Slides stay real page content: their text is sharp and can be searched. Dark slides go through the "Dark PDF to white" colours of dark-mode-pdf.
import { L, el, out, openJs, openLib, render, savePdf, subset, items, rows, pages, measure, drawLine, stem, size, plural, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy } from "./ui.js";
import { button, choice } from "./kit.js";
import { asForms } from "./ops-pages.js";

const KEY = "pb-slides", MM = 72 / 25.4, PAPER = { a4: ["A4", 595.28, 841.89], letter: ["Letter", 612, 792] }, FACE = "Arial, 'Liberation Sans', Helvetica, sans-serif", { min, max, floor, ceil, round, abs } = Math;
const START = { n: 3, kind: "lines", gap: 8, cell: 5, left: false, nums: true, titles: false, holes: false, both: false, paper: "a4", big: "normal" };
const CAN = { n: [2, 3, 4], kind: ["lines", "squares", "dots", "empty"], gap: [7, 8, 10], cell: [5, 7, 10], paper: ["a4", "letter"], big: ["small", "normal", "large"] };
/** 3, 4, 5, 9 as "3 to 5 and 9". */
const span = (v) => { const r = []; for (const x of v) { const l = r.at(-1); if (l && x === l[1] + 1) l[1] = x; else r.push([x, x]); } const t = r.flatMap(([a, b]) => (b > a + 1 ? [`${a} to ${b}`] : b > a ? [`${a}`, `${b}`] : [`${a}`])); return t.length < 2 ? t.join("") : t.slice(0, -1).join(", ") + " and " + t.at(-1); };
const slidesOf = (v) => (v.length === 1 ? "slide " : "slides ") + span(v), cap = (s) => s[0].toUpperCase() + s.slice(1);

/* ---------- One page ---------- */
let ruler; const wide = (t, s) => { ruler ||= el("canvas").getContext("2d"); ruler.font = `bold ${s * 10}px ${FACE}`; return ruler.measureText(t).width / 10; };
/** Up to two lines of a title. What does not fit ends in dots. */
function wrap(t, w, s) {
  const v = [""]; for (const x of t.split(" ")) { const k = v.length - 1, both = (v[k] + " " + x).trim(); if (!v[k] || wide(both, s) <= w) v[k] = both; else if (k) { v[k] = both; break; } else v.push(x); }
  return v.map((l) => { if (wide(l, s) <= w) return l; const c = [...l]; while (c.length && wide(c.join("") + "…", s) > w) c.pop(); return c.join("").trimEnd() + "…"; });
}
/** all: the slides that are printed, [{i, w, h, title}]. k: which page. The slides column is as wide as the widest of all of them, so every page looks the same. */
export function layout(o, all, k) {
  const [, W, H] = PAPER[o.paper], edge = 10 * MM, top = 12 * MM, hole = o.holes ? 12 * MM : 0, back = o.both && k % 2, L0 = edge + (back ? 0 : hole), R0 = W - edge - (back ? hole : 0), n = o.n, gap = 7 * MM, rowH = (H - 2 * top - (n - 1) * gap) / n, band = o.nums ? 4.6 * MM : 0, res = [];
  const share = { small: 0.42, normal: 0.5, large: 0.58 }[o.big] + (n === 2 ? 0.05 : 0), mw = (R0 - L0) * share, mh = rowH - band, fit = (s) => min(mw / s.w, mh / s.h), col = max(...all.map((s) => s.w * fit(s))), a = o.left ? L0 : L0 + col + 6 * MM, b = o.left ? R0 - col - 6 * MM : R0;
  all.slice(k * n, k * n + n).forEach((s, r) => {
    const y = top + r * (rowH + gap), f = fit(s), w = s.w * f, h = s.h * f, x = o.left ? R0 - w : L0, end = y + rowH; let y0 = y; const g = (o.kind === "lines" ? o.gap : o.cell) * MM, across = floor((b - a) / g + 0.01), ax = o.left || o.kind === "lines" || o.kind === "empty" ? a : b - across * g;
    res.push({ t: "slide", i: s.i, x, y, w, h }); if (o.nums) res.push({ t: "text", s: `Slide ${s.i + 1}`, x, y: y + h + 3.7 * MM, size: 8, w });
    if (o.titles && s.title) { const v = wrap(s.title, b - ax, 11); v.forEach((l, j) => res.push({ t: "text", s: l, x: ax, y: y + 9 + j * 13.5, size: 11, bold: true, w: b - ax })); y0 += v.length * 13.5 + 1; }
    if (o.kind === "empty") return; const free = y + h + band + 2 * MM, low = n === 2 && end - free > 3 * g;
    if (o.kind === "lines") { for (let q = y0 + g; q <= end + 0.5; q += g) { const u = low && q - g >= free; res.push({ t: "line", x: u && !o.left ? L0 : a, y: q, x2: u && o.left ? R0 : b, y2: q }); } return; }
    // Whole squares only. With two slides on a page they go on under the slide, on the same grid.
    const down = floor((end - y0 - (y0 > y ? 2 * MM : 0)) / g + 0.01), t = y0 > y ? y0 + 2 * MM : y0, bx = ax + across * g, from = low ? ceil((free - t) / g) : down, more = down - from >= 2 ? floor((o.left ? R0 - bx : ax - L0) / g + 0.01) : 0;
    const lo = o.left ? ax : ax - more * g, hi = o.left ? bx + more * g : bx, wideAt = (j) => more && j >= from;
    if (o.kind === "dots") for (let j = 0; j <= down; j++) res.push({ t: "dots", x: wideAt(j) ? lo : ax, y: t + j * g, x2: wideAt(j) ? hi : bx, y2: t + j * g, g });
    else { for (let j = 0; j <= down; j++) res.push({ t: "grid", x: wideAt(j) ? lo : ax, y: t + j * g, x2: wideAt(j) ? hi : bx, y2: t + j * g }); for (let i = 0; i <= across + more; i++) { const q = lo + i * g, inner = q > ax - 1 && q < bx + 1; res.push({ t: "grid", x: q, y: inner ? t : t + from * g, x2: q, y2: t + down * g }); } }
  });
  return { W, H, items: res };
}
const PEN = { line: [0.55, 0.5], grid: [0.68, 0.4], dots: [0.45, 1.2] };
/** pics(i) gives the picture of a slide, or nothing while it is being drawn. */
function paint(g, p, q, pics) {
  g.setTransform(q, 0, 0, q, 0, 0); g.fillStyle = "#fff"; g.fillRect(0, 0, p.W, p.H);
  for (const i of p.items) {
    if (i.t === "slide") { const c = pics(i.i); if (c) g.drawImage(c, i.x, i.y, i.w, i.h); else { g.fillStyle = "#EEF0F6"; g.fillRect(i.x, i.y, i.w, i.h); if (c === null) { g.fillStyle = "#5A648F"; g.font = `600 ${i.h / 7}px ${FACE}`; g.textAlign = "center"; g.fillText("Your slide", i.x + i.w / 2, i.y + i.h * 0.55); g.textAlign = "left"; } } g.strokeStyle = "#777"; g.lineWidth = max(0.5, 1 / q); g.strokeRect(i.x, i.y, i.w, i.h); }
    else if (i.t === "text") { g.fillStyle = i.bold ? "#000" : "#444"; g.font = `${i.bold ? "bold " : ""}${i.size}px ${FACE}`; g.fillText(i.s, i.x, i.y); }
    else { const [c, w] = PEN[i.t], d = i.t === "dots"; g.strokeStyle = `rgb(${[c, c, c].map((x) => round(x * 255)).join()})`; g.lineWidth = d ? max(w, 1.6 / q) : max(w, 0.9 / q); g.lineCap = d ? "round" : "butt"; g.setLineDash(d ? [0.01, i.g - 0.01] : []); g.beginPath(); g.moveTo(i.x, i.y); g.lineTo(i.x2 + (d ? 0.1 : 0), i.y2); g.stroke(); g.setLineDash([]); }
  }
}
/** The slides come from the file itself, and the dark ones from their light copy when there is one. */
async function makePdf(o, all, { bytes, light, title, progress }) {
  const P = await L.lib(), N = P.PDFName.of, d = await P.PDFDocument.create({ updateMetadata: false }), form = new Map(), rgb = d.context.obj({ Type: "Group", S: "Transparency", CS: "DeviceRGB", I: true }), two = [all.filter((s) => !light?.at.has(s.i)), all.filter((s) => light?.at.has(s.i))];
  for (const [k, l] of two.entries()) if (l.length) { const f = await asForms(d, await openLib(k ? light.bytes : bytes), l.map((s) => (k ? light.at.get(s.i) : s.i))); l.forEach((s, j) => { form.set(s.i, f[j]); if (k) d.context.lookup(f[j].ref).dict.set(N("Group"), rgb); }); }
  const total = ceil(all.length / o.n);
  for (let k = 0; k < total; k++) {
    const p = layout(o, all, k), pg = d.addPage([p.W, p.H]), Y = (y) => p.H - y; let on = "";
    for (const i of p.items) if (i.t === "slide") { const f = form.get(i.i); pg.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(i.w / f.w, 0, 0, i.h / f.h, i.x, Y(i.y + i.h)), P.drawObject(pg.node.newXObject("Slide", f.ref)), P.popGraphicsState()); if (light?.at.has(i.i)) pg.node.set(N("Group"), rgb); pg.pushOperators(P.pushGraphicsState(), P.setLineWidth(0.5), P.setStrokingGrayscaleColor(0.47), P.rectangle(i.x, Y(i.y + i.h), i.w, i.h), P.stroke(), P.popGraphicsState()); }
    pg.pushOperators(P.pushGraphicsState());
    for (const i of p.items) if (PEN[i.t]) { if (on !== i.t) { on = i.t; const [c, w] = PEN[on]; pg.pushOperators(P.setStrokingGrayscaleColor(c), P.setLineWidth(w), P.setLineCap(on === "dots" ? 1 : 0), P.setDashPattern(on === "dots" ? [0.01, i.g - 0.01] : [], 0)); } pg.pushOperators(P.moveTo(i.x, Y(i.y)), P.lineTo(i.x2 + (on === "dots" ? 0.1 : 0), Y(i.y2)), P.stroke()); }
    pg.pushOperators(P.popGraphicsState());
    for (const i of p.items) if (i.t === "text") { const w = await measure(d, i.s, { size: i.size, bold: i.bold }), s = w > i.w && i.bold ? (i.size * i.w) / w : i.size; await drawLine(d, pg, i.s, { x: i.x, y: Y(i.y), size: s, bold: i.bold, color: i.bold ? "#000000" : "#444444" }); }
    progress?.((k + 1) / total, `Page ${k + 1} of ${total}`);
  }
  d.setTitle(title); return savePdf(d);
}

/* ---------- Looking at a slide ---------- */
const LOOK = 360, NUMBER = /^(?:page|slide)?\s*[-–|]?\s*\d{1,4}(?:\s*(?:\/|of|\|)\s*\d{1,4})?\s*[-–|]?$/i, letters = (s) => (s.match(/\p{L}/gu) || []).length;
/** Fonts that show Hindi with codes meant for English letters: the text behind them is not what is seen. */
const OLD = /kruti|devlys|chanakya|shusha|walkman|akruti|shivaji|4c ?gandhi|aarti|agra|hemant|richa|susha|dv-?tt|aps-/i;
/** False when the letters in the file may differ from the ones on the page: broken codes, lost letters, pulled apart words. */
export function sound(s) {
  if (letters(s) < 3 || s.length > 140 || /[\p{Co}\p{Cn}\p{Cc}\uFFFD\u25A0-\u25FF]/u.test(s)) return false;
  const w = s.split(" "), lat = s.match(/[A-Za-z]/g)?.length || 0; if (w.length > 3 && w.filter((x) => letters(x) === 1 && x.length === 1 && !/[aAI]/.test(x)).length > w.length * 0.3) return false;
  if (/[A-Za-z][^\p{L}\p{M}\p{N}\s\-‐‑'’.,:;/&()–—+*"“”?!=@#→]+[A-Za-z]/u.test(s) || /\p{L}["“”;]\p{L}/u.test(s) || /[A-Za-z][\u0900-\u0DFF]|[\u0900-\u0DFF][A-Za-z]/.test(s)) return false;
  // Indian scripts: a word cannot start with a vowel sign, end in a half letter, or have two vowel signs together.
  if (/[\u0900-\u0DFF]/.test(s) && w.some((x) => /^[\p{M}]/u.test(x) || /[\u094D\u09CD\u0A4D\u0ACD\u0B4D\u0BCD\u0C4D\u0CCD\u0D4D](?:$|(?=\p{M}))/u.test(x) || /[\u093E-\u094C]{2}/.test(x))) return false;
  if (lat > 7 && lat > letters(s) * 0.7 && !/^[^a-z]{0,14}$/.test(s) && (s.match(/[aeiouy]/gi)?.length || 0) < lat * 0.15) return false; return true;
}
/** The title of a slide, or "" when it is not clear which line that is. */
export function titleOf(rs, h) {
  const v = rs.map((r) => ({ y: r.y, size: r.size, segs: r.segs.length, its: r.its, s: r.segs.map((x) => x.text).join(" ").normalize("NFKC").replace(/\s+/g, " ").trim() })).filter((r) => r.s && !(NUMBER.test(r.s) && r.size < h * 0.05)), main = v.filter((r) => letters(r.s) > 1); if (!main.length) return "";
  const big = max(...main.map((r) => r.size)), k = main.findIndex((r) => r.size > big * 0.93), t = [main[k]]; for (let i = k + 1; i < main.length && main[i].size > big * 0.93 && main[i].y - t.at(-1).y < big * 1.7; i++) t.push(main[i]);
  const rest = main.filter((r) => !t.includes(r)), next = max(0, ...rest.map((r) => r.size)), y = t[0].y / h, s = t.map((r) => r.s).join(" ");
  if (big < h * 0.03 || t.length > 3 || t.some((r) => r.segs > 1) || (next && big < next * 1.12) || y > (big > next * 1.3 ? 0.62 : 0.35) || !sound(s)) return ""; return Object.assign([s], { rows: t });
}
/** One slide: what it looks like, small, and what it says. */
async function look(pg) {
  const c = await render(pg, { width: LOOK, max: 4e5 }), w = c.width, h = c.height, px = c.getContext("2d").getImageData(0, 0, w, h).data, k = c.scale; let sum = 0; for (let i = 0; i < px.length; i += 4) sum += px[i] * 0.299 + px[i + 1] * 0.587 + px[i + 2] * 0.114;
  let title = "", words = [], skip = []; try {
    const t = await items(pg), names = new Set((await pg.getTextContent()).items.map((i) => i.fontName).filter(Boolean)); let bad = false; for (const n of names) try { if (pg.commonObjs.has(n) && OLD.test(pg.commonObjs.get(n).name || "")) bad = true; } catch { /* not loaded, so not known */ }
    const rs = rows(t.items), small = (i) => NUMBER.test(i.s.trim()) && i.size < t.h * 0.05 && (i.y < t.h * 0.12 || i.y > t.h * 0.88);
    skip = t.items.filter(small).map((i) => [(i.x - 2) * k - 3, (i.y - i.size) * k - 3, (i.x + i.w + 2) * k + 3, (i.y + i.size * 0.3) * k + 3]);
    words = rows(t.items.filter((i) => !small(i))).flatMap((r) => r.segs.map((s) => s.text).join(" ").split(/\s+/)).filter(Boolean);
    const T = bad ? "" : titleOf(rs, t.h); if (T) { // The words must also be there to see.
      const r = T.rows[0], i = r.its[0], l = r.its.at(-1); let lo = 255, hi = 0; for (let y = max(0, floor((r.y - r.size * 0.8) * k)); y < min(h, r.y * k); y++) for (let x = max(0, floor(i.x * k)); x < min(w, (l.x + l.w) * k); x++) { const j = (y * w + x) * 4, v = px[j] * 0.299 + px[j + 1] * 0.587 + px[j + 2] * 0.114; lo = min(lo, v); hi = max(hi, v); }
      if (hi - lo > 50) title = T[0]; }
  } catch (e) { console.warn(e); }
  return { c, w, h, px, title, words, skip, dark: sum / (w * h) < 110 };
}
/** Is there an edge of something in a at this pixel? */
const edgeAt = (a, x, y) => { const j = (y * a.w + x) * 4; for (const [u, v] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + u, Y = y + v; if (X < 0 || Y < 0 || X >= a.w || Y >= a.h) continue; const q = (Y * a.w + X) * 4; if (abs(a.px[j] - a.px[q]) > 22 || abs(a.px[j + 1] - a.px[q + 1]) > 22 || abs(a.px[j + 2] - a.px[q + 2]) > 22) return true; } return false; };
const busyOf = (a) => { let n = 0; for (let y = 0; y < a.h; y += 2) for (let x = 0; x < a.w; x += 2) if (edgeAt(a, x, y)) n++; return n * 4; };
/** "same", "grown" when b shows everything a shows and more, or "" when that is not quite sure. */
export function grown(a, b) {
  if (a.w !== b.w || a.h !== b.h) return ""; const left = new Map(); for (const x of b.words) left.set(x, (left.get(x) || 0) + 1); for (const x of a.words) { const n = left.get(x) || 0; if (!n) return ""; left.set(x, n - 1); }
  const skip = [...a.skip, ...b.skip]; let diff = 0, lost = 0;
  for (let y = 0; y < a.h; y++) for (let x = 0; x < a.w; x++) { const j = (y * a.w + x) * 4; if (abs(a.px[j] - b.px[j]) < 24 && abs(a.px[j + 1] - b.px[j + 1]) < 24 && abs(a.px[j + 2] - b.px[j + 2]) < 24) continue; if (skip.some(([p, q, r, s]) => x >= p && x <= r && y >= q && y <= s)) continue; diff++; if (edgeAt(a, x, y) && ++lost > (a.words.length ? 12 : 4)) return ""; }
  const n = busyOf(a); if (n < 120) return ""; if (diff < 6) return a.words.length === b.words.length ? "same" : "";
  return (a.title && a.title === b.title) || n > busyOf(b) * 0.25 ? "grown" : "";
}
const lightOf = async (bytes, ix, progress) => { const f = { name: "slides.pdf", bytes: await savePdf(await subset(await openLib(bytes), ix)) }, r = await (await import("./ops-optimise.js")).default["dark-mode-pdf"].run({ file: f, files: [f], opts: { look: "white", how: "text", keep: true }, progress: progress || (() => {}) }), b = new Uint8Array(await r.outs[0].blob.arrayBuffer()); return { bytes: b, at: new Map(ix.map((i, k) => [i, k])), js: await openJs(b) }; };

/* ---------- The page ---------- */
function kept() { const o = { ...START }; try { const v = JSON.parse(localStorage.getItem(KEY)) || {}; for (const k in o) if (CAN[k] ? CAN[k].includes(v[k]) : typeof v[k] === "boolean") o[k] = v[k]; } catch { /* nothing kept, or storage is blocked */ } return o; }
function mount(root) {
  const o = kept(), m = meter(), res = el("div.plate.out", { hidden: true }), EMPTY = [0, 1, 2, 3].map((i) => ({ i, w: 16, h: 9, title: "" })); let work = null, seq = 0, page = 0, making = false, light = false, only = null, raf, view = 0;
  let line = Promise.resolve(); const inTurn = (fn) => (line = line.then(fn, fn)); // one page is drawn at a time
  const keep = () => { try { if (Object.keys(START).every((k) => o[k] === START[k])) localStorage.removeItem(KEY); else localStorage.setItem(KEY, JSON.stringify(o)); } catch { /* not remembered */ } };

  /* 1. The slides */
  const dz = dropzone({ accept: ".pdf,.pptx,.pptm,.ppsx,.potx,.ppt", label: "Choose slides", onfiles: ([f]) => open(f) }), info = el("p.small.sn-info"), said = el("div"), grow = el("div.sn-grow", { hidden: true }), s1 = el("section.step", {}, el("h2", {}, "1. Your slides"), el("p.small", {}, "A PDF or a PowerPoint file."), dz.box, info, said, grow);
  /* 2. The page */
  const c = el("canvas", { role: "img" }), stage = el("div.ct-paper.sn-paper", {}, c), at = el("span.sn-at", { role: "status" }), prev = button("Previous", () => go(-1)), next = button("Next", () => go(1)), nav = el("div.sn-nav", { hidden: true }, prev, at, next), hint = el("p.small", {}, "This is how a page looks. Your own slides show here once you choose them.");
  const side = el("section.step.ct-side", {}, el("h2", {}, "2. Your page"), stage, nav, hint);
  /* 3. Choices */
  const row = (label, k, list, more = {}) => { const h = el("p.ct-lab", {}, label), q = choice(label, list, o[k], (v) => { o[k] = v; changed(k); }), box = el("div.sn-row", {}, h, q.box); return { box, q, ...more }; };
  const nR = row("Slides on each page", "n", CAN.n.map((x) => [x, String(x)])), kR = row("Beside them", "kind", [["lines", "Lines"], ["squares", "Squares"], ["dots", "Dots"], ["empty", "Empty"]]), gR = row("Line gap", "gap", CAN.gap.map((x) => [x, x + " mm"])), cR = row("Size of the squares", "cell", CAN.cell.map((x) => [x, x + " mm"]));
  const tick = (id, label, hint) => ({ id, label, hint, type: "check", def: o[id] }), set = (v, id) => { o[id] = v[id]; changed(id); };
  const ticks = fields([tick("left", "Lines on the left", "For left-handers"), tick("nums", "Slide numbers"), tick("titles", "Put the title above the lines"), tick("holes", "Punch-hole space")], set), found = el("p.small.sn-under", { role: "status", hidden: true });
  const bR = row("You will print on", "both", [[false, "One side"], [true, "Both sides"]]), bSay = el("p.small", {}, "On both sides, the hole space moves to the right on every second page.");
  const inkSay = el("p", {}), inkPics = el("div.sn-two"), inkF = fields([{ id: "light", label: "Dark slides in light colours", type: "check", def: false }], (v) => { light = v.light; lighten(); }), ink = el("div.sn-ink", { hidden: true }, inkSay, inkPics, inkF.box);
  const oddSay = el("p.bad", { role: "alert", hidden: true }), more = fields([{ id: "big", label: "Size of the slides", type: "select", def: o.big, options: [["small", "Smaller, more room to write"], ["normal", "Normal"], ["large", "Larger"]] }, { id: "paper", label: "Paper", type: "select", def: o.paper, options: [["a4", "A4"], ["letter", "Letter"]] }, { id: "only", label: "Only these slides", hint: "Such as 2-10, 14. Empty means all.", type: "text" }], (v, id) => { if (id === "only") { pickOnly(v.only); work?.say?.(); changed(); } else set(v, id); });
  const s3 = el("section.step.ct-words", {}, el("h2", {}, "3. What goes on it"), ink, nR.box, kR.box, gR.box, cR.box, el("div.sn-ticks", {}, ticks.box), found, el("div.sn-both", {}, bR.box, bSay), el("details.plus", {}, el("summary", {}, "More ways to adjust"), more.box, oddSay), el("p.small", {}, "These choices are kept in this browser for next time."));
  const make = el("button.btn", { type: "button", disabled: true, onclick: run }, "Make pages to print"), plate = el("div.plate.work.ct-work.sn-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1), side, s3), el("section.step.run", {}, el("p.acts", {}, make), m.box)); root.append(plate, res);

  /* Opening */
  async function open(f) {
    const me = ++seq, live = () => me === seq; close(); info.textContent = ""; said.replaceChildren(); m.set(0.03, `Opening ${f.name}`); changed();
    try {
      let bytes = f.bytes, note = ""; const ppt = !f.pdf;
      if (ppt) { const r = await (await import("./ops-to.js")).default["powerpoint-to-pdf"].run({ file: f, files: [f], opts: { page: "slide", hidden: false }, progress: (p, t) => live() && m.set(0.03 + (p || 0) * 0.5, t || "Turning the PowerPoint file into pages") }); if (!live()) return; bytes = new Uint8Array(await r.outs[0].blob.arrayBuffer()); note = r.note || ""; }
      const js = await openJs(bytes), w = { f, name: f.name, bytes, js, slides: [], groups: [], looked: false, pics: new Map(), light: null }; if (!live()) return js.loadingTask.destroy();
      for (let i = 0; i < js.numPages; i++) { const v = (await js.getPage(i + 1)).getViewport({ scale: 1 }); w.slides.push({ i, w: v.width, h: v.height, title: "" }); } if (!live()) return js.loadingTask.destroy();
      work = w; info.textContent = [f.name, size(f.file?.size || f.size), plural(js.numPages, "slide"), f.wasLocked && "opened with its password"].filter(Boolean).join(" · ");
      said.replaceChildren(...[ppt && el("p.note", {}, el("b", {}, "The layout can change."), ` This PowerPoint file is turned into pages here. Fonts, charts and effects may differ from PowerPoint, and hidden slides are left out, so look through the pages before you print. For an exact copy, save it as PDF in PowerPoint and choose that file.${note ? " " + note : ""}`), f.wasLocked && el("p.note", {}, "This file was locked. The pages made here open without a password.")].filter(Boolean)); changed();
      // Every slide is looked at once: its title, whether it is dark, and whether the next one only adds to it.
      let a = null, run = null; const dark = [];
      for (const s of w.slides) {
        const n = w.slides.length; m.set((ppt ? 0.55 : 0.05) + ((ppt ? 0.45 : 0.95) * s.i) / n, `Looking at slide ${s.i + 1} of ${n}`);
        const b = await inTurn(async () => { if (!live()) return null; const pg = await js.getPage(s.i + 1); return look(pg); }); if (!live()) return; s.title = b.title; if (b.dark) dark.push(s.i);
        const g = a && grown(a, b); if (g) { if (!run) w.groups.push((run = { all: [s.i - 1], pics: [a.c], same: true, last: null })); run.all.push(s.i); run.pics.push(b.c); run.same &&= g === "same"; } else run = null; a = b;
      }
      const seen = {}; for (const s of w.slides) if (s.title) seen[s.title] = (seen[s.title] || 0) + 1; if (w.slides.length > 4) for (const s of w.slides) if (seen[s.title] > w.slides.length * 0.6) s.title = ""; // the name of the course, not of the slide
      w.dark = dark; w.looked = true; m.done(); if (dark.length) await offer(w, live); if (live()) { growing(); changed(); }
    } catch (e) { if (live()) { if (work && !work.looked) close(); m.fail(e); changed(); } }
  }
  function close() { const w = work; work = null; if (w) inTurn(() => { w.js.loadingTask.destroy(); w.light?.js.loadingTask.destroy(); }).catch(() => {}); page = 0; light = false; inkF.val.light = false; inkF.box.querySelector("input").checked = false; only = null; more.val.only = ""; more.box.querySelector("input[type=text]").value = ""; oddSay.hidden = true; ink.hidden = grow.hidden = true; grow.replaceChildren(); }

  /* Dark slides */
  async function offer(w, live) {
    const d = w.dark, i = d.find((x) => x) ?? d[0], all = d.length > w.slides.length / 2; inkSay.replaceChildren(el("b", {}, all ? "These slides use a lot of ink." : `${plural(d.length, "slide")} ${d.length === 1 ? "is" : "are"} dark and ${d.length === 1 ? "uses" : "use"} a lot of ink.`));
    try { const t = await lightOf(w.bytes, [i]); const [x, y] = await inTurn(async () => [await render(await w.js.getPage(i + 1), { width: LOOK }), await render(await t.js.getPage(1), { width: LOOK })]); t.js.loadingTask.destroy(); if (!live()) return; inkPics.replaceChildren(...[[x, "Now"], [y, "In light colours"]].map(([p, s]) => { p.setAttribute("role", "img"); p.setAttribute("aria-label", `Slide ${i + 1}, ${s.toLowerCase()}`); return el("figure", {}, p, el("figcaption", {}, s)); })); ink.hidden = false; } catch (e) { console.warn(e); } // cannot be changed, so not offered
  }
  async function lighten() {
    const w = work; if (!w) return; if (light && !w.light) { const me = seq; making = true; changed(); try { m.set(0.05, "Changing the dark slides"); const l = await lightOf(w.bytes, w.dark, (p, t) => m.set(0.05 + p * 0.9, t)); if (me !== seq) return l.js.loadingTask.destroy(); w.light = l; m.done(); } catch (e) { if (me === seq) { light = false; inkF.val.light = false; inkF.box.querySelector("input").checked = false; m.fail(e); } } finally { making = false; } } changed();
  }

  /* Slides that grow line by line. Nothing is left out before it is asked. */
  function growing() {
    const w = work, g = w.groups; grow.hidden = !g.length; if (!g.length) return; const one = g.length === 1, num = (x) => x.all.map((i) => i + 1), state = el("p.small", { role: "status" }), each = [];
    const say = () => { const cut = g.filter((x) => x.last && lastIn(x)), v = cut.flatMap((x) => num(x).slice(0, -1).filter((n) => !only || only.has(n - 1))); state.textContent = v.length ? `${cap(slidesOf(v))} ${v.length === 1 ? "is" : "are"} left out. The last of each shows everything on them.` : g.every((x) => x.last === false) ? "All slides are kept." : g.some((x) => x.last != null) ? "The last of these is not printed, or every step is kept, so nothing is left out." : "Until you choose, all slides are kept."; if (one && v.length) state.textContent = `${cap(slidesOf(v))} ${v.length === 1 ? "is" : "are"} left out. Slide ${num(g[0]).at(-1)} shows everything on ${v.length === 1 ? "it" : "them"}.`; const f = g[0].last; whole.set(g.every((x) => x.last === f) ? f : null, true); each.forEach((q, i) => q.set(g[i].last, true)); };
    const whole = choice("Slides that grow step by step", [[true, one ? "Keep only the last" : "Keep only the last of each"], [false, "Keep all"]], null, (v) => { for (const x of g) x.last = v; say(); page = 0; changed(); });
    const card = (x) => { const q = choice(cap(slidesOf(num(x))), [[true, "Only the last"], [false, "All"]], x.last, (v) => { x.last = v; say(); page = 0; changed(); }); each.push(q); return el("div.sn-g", {}, el("p.ct-lab", {}, `${cap(slidesOf(num(x)))}${x.same ? ", all the same" : ""}`), strip(x), q.box); };
    const q = one ? `Slides ${num(g[0]).length > 2 ? num(g[0])[0] + " to " + num(g[0]).at(-1) : num(g[0]).join(" and ")} look ${g[0].same ? "the same" : "like one slide growing"}. Keep only the last?` : `${g.length} slides seem to grow step by step${g.some((x) => x.same) ? " or repeat" : ""}. Keep only the last of each?`;
    grow.replaceChildren(...[el("h3", {}, q), strip(g[0]), whole.box, state, one ? null : el("details.plus", {}, el("summary", {}, "See them and choose one by one"), g.map(card))].filter(Boolean)); w.say = say; say();
  }
  /** Pictures of one group: the first, some on the way, and the last. Copies, because they can show in two places. */
  function strip(x) {
    const v = x.pics.map((p, i) => [p, x.all[i] + 1]), l = v.length > 4 ? [v[0], v[1], null, v.at(-1)] : v;
    return el("div.sn-strip", {}, l.map((q) => { if (!q) return el("span", { "aria-hidden": "true" }, "…"); const [p, n] = q, k = el("canvas", { width: p.width, height: p.height, role: "img", "aria-label": `Slide ${n}` }); k.getContext("2d").drawImage(p, 0, 0); return el("figure", {}, k, el("figcaption", {}, String(n))); }));
  }
  function pickOnly(t) { only = null; oddSay.hidden = true; if (!work || !t.trim()) return; try { only = new Set(pages(t, work.slides.length)); if (!only.size) throw new UserError("No slide has that number."); } catch (e) { only = null; oddSay.textContent = `${e instanceof UserError ? e.message : "Type numbers such as 2-10, 14."} All slides are used until this is right.`.replace(/\bpage/g, "slide").replace(/\bPage/g, "Slide"); oddSay.hidden = false; } }
  const lastIn = (g) => !only || only.has(g.all.at(-1));
  /** The slides that are printed. A growing one is only left out while its last step is printed. */
  function shown() { if (!work) return EMPTY.slice(0, o.n); const off = new Set(work.groups.flatMap((g) => (g.last && lastIn(g) ? g.all.slice(0, -1) : []))); return work.slides.filter((s) => !off.has(s.i) && (!only || only.has(s.i))); }

  /* Showing */
  const go = (d) => { page += d; show(); };
  function changed(k) { if (k) keep(); if (!res.hidden) res.hidden = true; gR.box.hidden = o.kind !== "lines"; cR.box.hidden = !/squares|dots/.test(o.kind); cR.box.firstChild.textContent = o.kind === "dots" ? "Gap between the dots" : "Size of the squares"; bR.box.parentNode.hidden = !o.holes; bSay.hidden = !o.both; cancelAnimationFrame(raf); raf = requestAnimationFrame(show); }
  /** The slides of the page being looked at, drawn as large as needed. The last twelve are remembered. */
  function pic(i, px) { const w = work, l = light && w.light?.at.has(i) ? w.light : null, key = (l ? "l" : "") + i, had = w.pics.get(key); if (had && (had.px >= px || had.wait)) return had.c || undefined; const e = { px, wait: true, c: had?.c }; w.pics.delete(key); w.pics.set(key, e); if (w.pics.size > 12) w.pics.delete(w.pics.keys().next().value);
    inTurn(async () => { if (work !== w) return; try { e.c = await render(await (l || w).js.getPage((l ? l.at.get(i) : i) + 1), { width: px, max: 3e6 }); } catch (x) { console.warn(x); } e.wait = false; if (work === w) { cancelAnimationFrame(raf); raf = requestAnimationFrame(show); } }); return e.c; }
  function show() {
    const all = shown(), n = ceil(all.length / o.n), w = work, ready = !!w?.looked && !making; page = max(0, min(page, n - 1)); busy(!!w); make.disabled = !ready; make.textContent = ready ? `Make ${plural(n, "page")} to print` : "Make pages to print"; hint.hidden = !!w; nav.hidden = !w || n < 2; at.textContent = `Page ${page + 1} of ${n}`; const act = document.activeElement; prev.disabled = !page; next.disabled = page > n - 2; if (act === prev && prev.disabled) next.focus(); else if (act === next && next.disabled) prev.focus();
    const t = w?.looked && o.titles ? all.filter((s) => s.title).length : -1; found.hidden = t < 0; found.textContent = t < 0 ? "" : !t ? "No title could be read for certain, so none are printed." : t < all.length ? `Titles found on ${t} of ${plural(all.length, "slide")}. The others are left without one.` : "Titles found on every slide. Check them on the page.";
    const p = layout(o, all, page), tall = innerWidth >= 900 ? max(380, innerHeight - 300) : 900, W = min(stage.clientWidth - (innerWidth < 640 ? 16 : 24), (tall * p.W) / p.H, 560); if (!(W > 0)) return; view = W / p.W; const q = min(3, max(1.5, devicePixelRatio || 1)) * view; c.width = round(p.W * q); c.height = round(p.H * q); c.style.width = W + "px";
    paint(c.getContext("2d"), p, q, (i) => (w ? pic(i, ceil(p.items.find((x) => x.t === "slide" && x.i === i).w * q)) : null)); const on = p.items.filter((x) => x.t === "slide").map((x) => x.i + 1), by = { lines: "lines", squares: "squares", dots: "dots", empty: "empty space" }[o.kind]; c.setAttribute("aria-label", w ? `Page ${page + 1} of ${n}: ${slidesOf(on)}, with ${by} on the ${o.left ? "left" : "right"}` : `Example page: ${o.n} slides with ${by} on the ${o.left ? "left" : "right"}`);
  }
  let w0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making it */
  async function run() {
    const w = work; if (!w?.looked || making) return; const all = shown(), n = ceil(all.length / o.n), two = ceil(n / 2), me = seq; making = true; plate.inert = true; make.disabled = true; m.set(0.05, "Putting the slides on the pages"); let r, bad;
    try { r = await makePdf(o, all, { bytes: w.bytes, light: light ? w.light : null, title: `${stem(w.name)}, for notes`, progress: (p, t) => me === seq && m.set(0.4 + p * 0.55, t) }); } catch (e) { bad = e; }
    making = false; plate.inert = false; show(); if (me !== seq) return; if (bad) { m.fail(bad); return make.focus(); } m.done(); const paper = PAPER[o.paper][0], left = w.slides.length - all.length;
    const sheets = n === 1 ? "It fits on one sheet." : o.holes ? (o.both ? `Print on both sides, turned on the long edge: ${plural(two, "sheet")}. The hole space is on the left of the front and the right of the back.` : `Print on one side: ${plural(n, "sheet")}. The hole space is on the left of every page. To print on both sides, choose “Both sides” above first.`) : `One side takes ${plural(n, "sheet")}. Both sides takes ${plural(two, "sheet")} and saves ${n - two}.`;
    results(res, [out(`${stem(w.name)}-for-notes.pdf`, r)], { note: `${plural(all.length, "slide")} on ${plural(n, "page")}.${left ? ` ${plural(left, "slide")} left out, as you chose.` : ""} Your own file is not changed.`, html: el("div.note.sn-done", {}, el("p", {}, el("b", {}, `Print on ${paper} at 100%. `), sheets), light && w.light && el("p", {}, "The light colours are a layer over the slides. Look at one page in your reader before you print them all."), w.f.pdf ? null : el("p", {}, "It was a PowerPoint file, so look through the pages before you print.")) });
    const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  changed(); return { take: dz.take };
}
export default { "slide-notes": { mount } };
