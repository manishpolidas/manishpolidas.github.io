// Bubble answer sheets for practice tests: questions, choices, roll number and set code on A4 or US Letter, one, two or four sheets on a page, and a key sheet with the right bubbles filled.
// A sheet is a list of plain drawing items in mm, y down. The preview (canvas) and the PDF draw the same list, so they agree. Every place is a whole tenth of a mm.
// CODE below puts each sheet's own layout on it as a small QR code. It is off, because nothing reads it yet. readCode() turns that text back into the place of every bubble, for a later tool that reads a photo.
import { L, FAM, el, out, savePdf, PAPERS, paperHere, paperOf, UserError } from "./core.js";
import { fields, meter, results, busy, toast, dialog } from "./ui.js";
import { button } from "./kit.js";

const { min, max, round, floor, ceil, abs } = Math, PT = 72 / 25.4, KEY = "pb-bubble", MOST = 200, SUBS = 8, tenth = (v) => round(v * 10) / 10, clean = (s) => String(s ?? "").normalize("NFC").replace(/[\s\u00a0]+/g, " ").trim();
const SIGNS = { A: [..."ABCDEF"], 1: [..."123456"], H: ["क", "ख", "ग", "घ", "ङ", "च"] }, SETS = [..."ABCDEF"];

/** true: the QR code is printed and the same layout goes into the PDF's Info, for a tool that reads a photo of a filled sheet. */
const CODE = false;

/* ---------- Sizes in mm ---------- */
// m: corner mark to paper edge, mk: side of a corner mark, q: QR code, fh: height of a line to write on, t: sizes in points for the directions, best first.
const CARD = { a4: { 1: { W: 210, H: 297, m: 8, mk: 6, q: 28, fh: 9, z: [15, 12], t: [11] }, 2: { W: 148.5, H: 210, m: 7, mk: 5, q: 23, fh: 8.5, z: [13, 11], t: [11, 10, 9] }, 4: { W: 105, H: 148.5, m: 6, mk: 5, q: 22, fh: 8, z: [11, 9.5], t: [10, 9] } } };
// The same on US Letter. A quarter sheet is 0.05 mm less wide than half the paper, so that its places stay whole tenths.
CARD.letter = Object.fromEntries([[1, 215.9, 279.4], [2, 139.7, 215.9], [4, 107.9, 139.7]].map(([k, W, H]) => [k, { ...CARD.a4[k], W, H }]));
// d: bubble, px and py: steps across and down, g: extra gap after every fifth row, z: size of the question number in points. SMALL is used only when the person asks for it.
const SIZES = [{ d: 6, px: 7.4, py: 7.4, g: 1.6, z: 10.5 }, { d: 5.5, px: 6.8, py: 6.7, g: 1.4, z: 10 }, { d: 5, px: 6.2, py: 6, g: 1.2, z: 9 }], SMALL = { d: 4.5, px: 5.6, py: 5.4, g: 1, z: 9 }, HEAD = { d: 5, px: 6, py: 5.8 };
const NUM = 8.5, BETWEEN = 4, SUBH = 7, SUBGAP = 3, INK = 0.25;
const SAYS = {
  en: { sheet: "Answer sheet", name: "Name", cls: "Class", date: "Date", sign: "Signature", roll: "Roll number", set: "Set", part: "Part", inV: "Write your roll number in the boxes. Fill the same digit below each box.", inH: "Write your roll number in the boxes. Fill each digit beside its box.", pick: "Fill the set written on your question paper.", how: "Fill one bubble for each question, fully and in dark ink.", yes: "Like this", no: "Not like this", key: "ANSWER KEY", got: (n, k) => `${n} question${n === 1 ? "" : "s"}. ${k} answer${k === 1 ? "" : "s"} given.`, lay: "Lay this beside a filled sheet.", foot: "For a practice test", page: (a, b) => `Page ${a} of ${b}` },
  hi: { sheet: "उत्तर पत्र", name: "नाम", cls: "कक्षा", date: "दिनांक", sign: "हस्ताक्षर", roll: "अनुक्रमांक", set: "सेट", part: "भाग", inV: "खानों में अनुक्रमांक लिखें। हर खाने के नीचे वही अंक भरें।", inH: "खानों में अनुक्रमांक लिखें। हर खाने के सामने वही अंक भरें।", pick: "प्रश्नपत्र पर लिखा सेट भरें।", how: "हर प्रश्न का एक ही गोला, गहरे रंग के पेन से पूरा भरें।", yes: "ऐसे", no: "ऐसे नहीं", key: "उत्तर कुंजी", got: (n, k) => `${n} प्रश्न। ${k} के उत्तर दिए गए हैं।`, lay: "इसे भरी हुई शीट की बगल में रखें।", foot: "अभ्यास परीक्षा के लिए", page: (a, b) => `पृष्ठ ${a} / ${b}` },
};

/* ---------- Letters: real text where the PDF fonts have it, otherwise the browser's own shapes traced into outlines ---------- */
const HINDI = /[\u0900-\u097F]/, DEVA = `"Kohinoor Devanagari","Nirmala UI","Noto Sans Devanagari",Mangal`, std = [], ruler = el("canvas", { width: 1, height: 1 }).getContext("2d"), traced = new Map(); let ownDeva = false;
const inkOf = (ch) => { const c = el("canvas", { width: 64, height: 64 }), g = c.getContext("2d", { willReadFrequently: true }); g.font = "40px sans-serif"; g.fillText(ch, 4, 46); return g.getImageData(0, 0, 64, 64).data.join(); };
let started; const start = () => (started ||= (async () => {
  const P = await L.lib(), doc = await P.PDFDocument.create(); for (const n of FAM.sans.slice(0, 2)) { const f = await doc.embedFont(P.StandardFonts[n]); std.push({ f, has: new Set(f.getCharacterSet()) }); }
  if (inkOf("क") === inkOf("म")) { document.fonts.add(await new FontFace("BubbleDeva", `url(${new URL("../fonts/hand/kalam-devanagari-400-normal.woff2", import.meta.url).href})`).load()); ownDeva = true; } // this device has no Hindi letters
})().catch((e) => { started = null; throw e; }));
const css = (t, b, px) => `${b ? 700 : 400} ${px}px ${HINDI.test(t) ? (ownDeva ? "BubbleDeva," : DEVA + ",") : ""}${FAM.sans[4]}`, plain = (t, b) => [...t].every((c) => std[+!!b].has.has(c.codePointAt(0)));
/** Width in mm at z points. */
const wide = (t, z, b) => (plain(t, b) ? std[+!!b].f.widthOfTextAtSize(t, z) : ((ruler.font = css(t, b, 100)), (ruler.measureText(t).width * z) / 100)) / PT;
/** Small pictures have no place in black print. */
const words = (t) => { t = clean(t); return plain(t) ? t : clean(t.replace(/\p{Extended_Pictographic}|[\u200d\ufe0f]/gu, "")); };
/** Edge between ink and paper of a filled picture, as closed rings, without the points that make no difference. */
function rings(a, W, H) {
  const T = 127.5, at = (x, y) => a[(y * W + x) * 4 + 3], next = new Map(), h = (x, y) => (y * W + x) * 2, v = (x, y) => h(x, y) + 1, WAY = [, "lb", "br", "lr", "rt", "ltrb", "bt", "lt", "tl", "tb", "trbl", "tr", "rl", "rb", "bl"];
  for (let y = 0; y < H - 1; y++) for (let x = 0; x < W - 1; x++) { const k = (at(x, y) > T) * 8 + (at(x + 1, y) > T) * 4 + (at(x + 1, y + 1) > T) * 2 + (at(x, y + 1) > T); if (!k || k > 14) continue; const e = { t: h(x, y), b: h(x, y + 1), l: v(x, y), r: v(x + 1, y) }, w = WAY[k]; for (let i = 0; i < w.length; i += 2) next.set(e[w[i]], e[w[i + 1]]); }
  const spot = (e) => { const i = e >> 1, x = i % W, y = floor(i / W), p = at(x, y), t = (T - p) / ((e & 1 ? at(x, y + 1) : at(x + 1, y)) - p); return e & 1 ? [x, y + t] : [x + t, y]; }, all = [];
  while (next.size) {
    const p = []; let e = next.keys().next().value; while (next.has(e)) { const n = next.get(e); next.delete(e); p.push(spot(e)); e = n; } if (p.length < 4) continue;
    const ring = [...p, p[0]], keep = new Set([0]), far = p.reduce((b, q, i) => (Math.hypot(q[0] - p[0][0], q[1] - p[0][1]) > Math.hypot(p[b][0] - p[0][0], p[b][1] - p[0][1]) ? i : b), 0), todo = [[0, far], [far, p.length]]; keep.add(far);
    while (todo.length) { const [i, j] = todo.pop(), [x, y] = ring[i], dx = ring[j][0] - x, dy = ring[j][1] - y, len = Math.hypot(dx, dy) || 1; let w = 0.16, m = 0; for (let k = i + 1; k < j; k++) { const d = abs((ring[k][0] - x) * dy - (ring[k][1] - y) * dx) / len; if (d > w) { w = d; m = k; } } if (m) { keep.add(m); todo.push([i, m], [m, j]); } }
    all.push(p.filter((_, i) => keep.has(i)));
  }
  return all;
}
/** A line as one outline. ops draws it at size 1/k; ink is where its ink lies at size 1. */
function outline(t, b) {
  const key = css(t, b, 1) + "|" + t; let g = traced.get(key); if (g) return g;
  ruler.font = css(t, b, 100); const m = ruler.measureText(t), l = max(0, m.actualBoundingBoxLeft) / 100, r = max(m.width, m.actualBoundingBoxRight) / 100, up = max(0.2, m.actualBoundingBoxAscent / 100), dn = max(0.1, m.actualBoundingBoxDescent / 100), em = min(200, 7500 / (l + r + 0.1)), pad = 3;
  const c = el("canvas", { width: ceil((l + r) * em) + pad * 2, height: ceil((up + dn) * em) + pad * 2 }), q = c.getContext("2d", { willReadFrequently: true }), ox = pad + l * em, oy = pad + up * em; q.font = css(t, b, em); q.fillText(t, ox, oy);
  const ps = rings(q.getImageData(0, 0, c.width, c.height).data, c.width, c.height), xs = ps.flat().map((p) => p[0] - ox), ys = ps.flat().map((p) => p[1] - oy), lo = (v) => v.reduce((a, x) => min(a, x), Infinity), hi = (v) => v.reduce((a, x) => max(a, x), -Infinity);
  g = { k: 1 / em, ops: ps.map((p) => p.map(([x, y], i) => `${+(x - ox).toFixed(1)} ${+(oy - y).toFixed(1)} ${i ? "l" : "m"}`).join(" ") + " h").join("\n") + "\nf*", box: [-ox, oy - c.height, c.width - ox, oy].map((v) => ceil(v)), ink: xs.length ? [lo(xs), lo(ys), hi(xs), hi(ys)].map((v) => v / em) : [0, 0, 0, 0] }; traced.set(key, g); return g;
}
/** Where a text item starts, in mm. mid: x, y is the middle of its ink, as for the letter in a bubble. */
function origin(i) {
  if (i.mid) { if (plain(i.t, i.b)) return [i.x - wide(i.t, i.z, i.b) / 2, i.y + (0.36 * i.z) / PT]; const k = outline(i.t, i.b).ink, s = i.z / PT; return [i.x - ((k[0] + k[2]) / 2) * s, i.y - ((k[1] + k[3]) / 2) * s]; }
  return [i.x - (i.a ? wide(i.t, i.z, i.b) / (i.a === "c" ? 2 : 1) : 0), i.y];
}

/* ---------- The layout ---------- */
/** The parts of the test, each with its first question number. */
function parts(o) { if (!o.subs.length) return [{ name: "", n: o.n, first: o.first ?? 1 }]; let go = 1; return o.subs.map((s, i) => { const first = s.first ?? go; go = first + (s.n || 0); return { name: words(s.name) || `${SAYS[o.lang].part} ${i + 1}`, n: s.n, first, head: true }; }); }
/** Puts the parts into columns no taller than H, breaking only after every fifth row. each: columns on a page; a subject that goes on to the next page has its heading there again. Returns runs of rows, or null when there are more than k columns. */
function flow(ps, k, H, s, each = k) {
  const runs = []; let c = 0, y = 0, q = 0;
  for (const [i, p] of ps.entries()) {
    let run = null; for (let a = 0; a < p.n; a += 5) {
      const n = min(5, p.n - a), hh = !a && p.head ? SUBH + (y ? SUBGAP : 0) : 0, need = hh + n * s.py + (run ? s.g : 0); if (y + need > H + 1e-6) { if (!y || ++c >= k) return null; y = 0; run = null; const again = a && p.head && c % each === 0, h = (!a && p.head) || again ? SUBH : 0; if (h + n * s.py > H + 1e-6) return null; if (again) { runs.push({ c, y, head: i }); y = SUBH; } }
      if (!a && p.head) { if (y) y += SUBGAP; runs.push({ c, y, head: i }); y += SUBH; }
      if (run) y += s.g; else runs.push((run = { c, y, n: 0, part: i, first: p.first + a, q: q + a })); run.n += n; y += n * s.py;
    } q += p.n;
  }
  return runs;
}
const colW = (s, C) => NUM + (C - 1) * s.px + s.d, tall = (runs, s) => max(...runs.map((r) => (r.n ? r.y + r.n * s.py + floor((r.n - 1) / 5) * s.g : 0)));
/** Shortest columns that still hold everything, so that they come out even. */
function even(ps, k, H, s, each) { if (!flow(ps, k, H, s, each)) return null; let a = 0, b = H; for (let i = 0; i < 12; i++) { const m = (a + b) / 2; flow(ps, k, m, s, each) ? (b = m) : (a = m); } return flow(ps, k, b, s, each); }

/** Lines of a title that fit the width, smaller or on two lines when it is long. */
function title(t, z, b, w) {
  if (!t) return []; const need = wide(t, z, b); if (need <= w) return [[t, z]]; if (need * 0.72 <= w) return [[t, (z * w) / need]];
  const ws = t.split(" "); let best = [t], low = need; for (let i = 1; i < ws.length; i++) { const two = [ws.slice(0, i).join(" "), ws.slice(i).join(" ")], m = max(...two.map((x) => wide(x, z, b))); if (m < low) { low = m; best = two; } } const k = min(z, (z * w) / low); return best.map((x) => [x, k]);
}
const wrap = (t, z, w) => { const r = []; let l = ""; for (const x of t.split(" ")) { const j = l ? l + " " + x : x; if (l && wide(j, z) > w) { r.push(l); l = x; } else l = j; } return l ? [...r, l] : r; };

/** Everything above the questions. way: roll number digits side by side ("V") or one below the other ("H"). lv: how much of the directions is left out, 0 nothing to 4 everything. dz: their size in points.
 *  it: on the sheet and on the key. own: only on the sheet. key: the free place on the key. */
function header(o, c, way, lv, dz) {
  const T = SAYS[o.lang], it = [], own = [], L0 = c.m, R = c.W - c.m, CW = R - L0, N = o.roll, S = o.sets, X = c.m + c.mk + 3, q = CODE ? c.q : 0, pad = q && q + 5; let y = c.m;
  const names = [[words(o.school), c.z[0], true], [words(o.test), words(o.school) ? c.z[1] : c.z[0], !words(o.school)]].filter((x) => x[0]); if (!names.length) names.push([T.sheet, c.z[0], true]);
  for (const [t, z, b] of names) for (const [s, k] of title(t, z, b, c.W - 2 * X)) { y += k * 0.36; it.push({ t: s, x: c.W / 2, y, z: k, b, a: "c" }); y += k * 0.08; }
  const y0 = tenth(max(y + 3, c.m + c.mk + 2.5));
  // Lines to write on
  const rows = []; { const more = [o.cls && "cls", o.date && "date", o.sign && "sign", !N && "roll"].filter(Boolean); if (o.name) rows.push(["name"]); while (more.length) rows.push(more.splice(0, 2)); }
  const write = (x, y, w, fh = c.fh) => { rows.forEach((r, i) => { const each = (w - (r.length - 1) * 4) / r.length; r.forEach((k, j) => { const a = x + j * (each + 4), b = y + (i + 1) * fh - 1.6; own.push({ t: T[k], x: a, y: b, z: 9 }, { l: [a + wide(T[k], 9) + 1.5, b + 0.6, a + each, b + 0.6], w: INK }); }); }); return rows.length * fh; };
  // Directions: numbered lines, then one bubble filled well and three filled badly. Both give back their height, and draw only when told.
  const orders = [lv < 2 && N && T["in" + way], lv < 1 && S && T.pick, lv < 4 && T.how].filter(Boolean), demo = lv < 3;
  const lines = (x, y, w, draw) => { let h = 0; const ind = orders.length > 1 ? wide("3.", dz) + 1.5 : 0; orders.forEach((t, i) => { if (i) h += dz * 0.1; wrap(t, dz, w - ind).forEach((l, j) => { const b = y + h + dz * 0.34; if (draw) { if (ind && !j) own.push({ t: i + 1 + ".", x, y: b, z: dz }); own.push({ t: l, x: x + ind, y: b, z: dz }); } h += dz * 0.46; }); }); return h; };
  const show = (x, y, w, draw) => {
    const r = 2.5, a = wide(T.yes, dz) + 1.5, b = wide(T.no, dz) + 1.5, one = a + 5 + 7 + b + 17 <= w, two = one || b + 17 <= w; if (!two && max(a + 5, b, 17) > w) return Infinity;
    if (draw) {
      const say = (t, x, cy) => own.push({ t, x, y: cy + dz * 0.127, z: dz }); let cy = y + r; say(T.yes, x, cy); own.push({ o: [x + a + r, cy, r], f: 0 }); let bx = one ? x + a + 12 : x; if (!one) cy += 6.2; say(T.no, bx, cy); if (two) bx += b; else cy += 6.2; bx += r;
      own.push({ l: [bx - 1.4, cy, bx - 0.3, cy + 1.3], w: 0.4 }, { l: [bx - 0.3, cy + 1.3, bx + 1.6, cy - 1.5], w: 0.4 }, { l: [bx + 4.8, cy - 1.2, bx + 7.2, cy + 1.2], w: 0.4 }, { l: [bx + 4.8, cy + 1.2, bx + 7.2, cy - 1.2], w: 0.4 }, { o: [bx + 12, cy, 1], f: 0 }); for (const k of [0, 6, 12]) own.push({ o: [bx + k, cy, r - INK / 2], w: INK });
    } return one ? 5 : two ? 11.2 : 17.4;
  };
  const both = (x, y, w, draw) => { const h = lines(x, y, w, draw), g = h && demo ? 1.8 : 0; return h + (demo ? g + show(x, y + h + g, w, draw) : 0); };
  const step = HEAD; let roll = null, set = null, qr = null, bottom, kw = CW - pad;
  if (N && way === "V") {
    const gw = max(N * step.px, wide(T.roll, 9, true)), RW = gw + (S ? 13 : 0), gx = R - gw, w = CW - RW - 6; if (w < 52) return null;
    own.push({ t: T.roll, x: gx + gw / 2, y: y0 + 2.8, z: 9, b: true, a: "c" }); const x0 = tenth(gx + (gw - N * step.px) / 2 + step.px / 2), yb = tenth(y0 + 15.6);
    for (let i = 0; i < N; i++) own.push({ r: [x0 + i * step.px - 3, y0 + 4.5, 6, 7.5], w: INK }); roll = { way, n: N, x: x0, y: yb }; bottom = yb + 9 * step.py + step.d / 2;
    if (S) { set = { way: "V", n: S, x: tenth(gx - 8), y: yb }; it.push({ t: T.set, x: set.x, y: yb - 4.6, z: 9, b: true, a: "c" }); kw = set.x - 7 - L0; }
    const free = bottom - y0 + 1.5, dh = both(0, 0, w - pad), gap = dh && rows.length ? 3 : 0, need = max(q && q + 3, dh + gap); if (rows.length * c.fh + need > free) return null;
    const fh = write(L0, y0 - 1.5, w, min(12, (free - need) / max(1, rows.length))); both(L0 + pad, y0 - 1.5 + fh + gap, w - pad, true); if (q) qr = [L0, tenth(bottom - q)];
  } else {
    const big = CW > 150, side = N && big ? 73 : 0, w = CW - side - (big || !N ? pad : 0), wh = write(L0 + side, y0 - 1.5, w), rh = N ? 7.4 + (N - 1) * step.py + step.d / 2 : 0; let ry = y0, end = y0;
    if (N && !big) { // the roll number is below the lines, with the directions beside it, or above it when that takes less height
      ry = y0 + (wh ? wh + 0.5 : 0); const bx = L0 + 66.5 + 5, bw = R - pad - bx, tail = S ? 8 : 0, a = bw < 45 ? Infinity : max(rh + tail, both(0, 0, bw) + 1), sh = pad ? Infinity : show(0, 0, bw), aside = demo && orders.length && sh < Infinity && bw < 45, b = aside ? lines(0, 0, CW) + 2 + max(rh + tail, sh + 2) : both(0, 0, CW) + 2 + rh + tail;
      if (a <= b) { both(bx, ry + 1, bw, true); end = ry + 1 + both(0, 0, bw); } else if (lv < 4) { if (aside) { ry += lines(L0, ry, CW, true) + 2; show(bx, ry + 2, bw, true); end = ry + 2 + sh; } else ry += both(L0, ry, CW, true) + 2; } else if (bw < 45 && sh + 1 <= rh + tail) show(bx, ry + 1, bw, true); // the picture stays where it takes no height
      if (q) { qr = [R - q, tenth(ry)]; end = max(end, qr[1] + q); }
    } else { const dy = y0 - 1.5 + wh + (wh && lv < 4 ? 3 : 1.5), dh = both(L0 + side, dy, w, true); end = dh ? dy + dh : y0 + wh - 1.5; if (q) { qr = [R - q, y0]; end = max(end, y0 + q); } }
    if (N) { own.push({ t: T.roll, x: L0, y: ry + 2.8, z: 9, b: true }); const yb = tenth(ry + 7.4), x0 = tenth(L0 + 10); for (let i = 0; i < N; i++) own.push({ r: [L0, yb + i * step.py - step.py / 2, 6, step.py], w: INK }); roll = { way: "H", n: N, x: x0, y: yb }; ry = yb + (N - 1) * step.py + step.d / 2; } else ry = max(end, y0 + 10.5);
    if (S) { const yb = tenth(ry + (N ? step.py - step.d / 2 + 1 : 4)); set = { way: "H", n: S, x: tenth(L0 + 10), y: yb }; it.push({ t: T.set, x: L0, y: yb + 1.1, z: 9, b: true }); ry = yb + step.d / 2; }
    bottom = max(ry, end);
  }
  return { it, own, key: [L0, y0, kw, (set && way === "H" ? set.y - step.d / 2 : q && way === "V" ? qr[1] : bottom) - y0 - 1], roll, set, qr, bottom, lv, dz };
}
/** Every useful top part, best first: all directions, then smaller ones, then fewer. */
let tops = new Map(); function headers(o, c) {
  const id = JSON.stringify([o.paper, o.up, o.lang, o.school, o.test, o.roll, o.sets, o.name, o.cls, o.date, o.sign]); if (tops.has(id)) return tops.get(id); if (tops.size > 20) tops.clear();
  const all = []; for (const lv of [0, 1, 2, 3, 4]) { if ((lv === 1 && !(o.sets && o.roll)) || (lv === 2 && !o.sets && !o.roll)) continue; for (const z of lv > 3 ? c.t.slice(0, 1) : c.t) for (const way of o.roll ? ["V", "H"] : ["H"]) { const h = header(o, c, way, lv, z); if (h) all.push(h); } } tops.set(id, all); return all;
}
/** The best way to fit a test on sheets of this size, or null when it takes more than most pages. */
function plan(o, most = 12) {
  const c = CARD[o.paper][o.up], ps = parts(o), CW = c.W - 2 * c.m, ways = headers(o, c);
  for (let P = 1; P <= most; P++) for (const s of o.small ? [...SIZES, SMALL] : SIZES) { let dead = 0; for (const h of ways) { // directions are left out before the bubbles get smaller
    const top = tenth(h.bottom + 4), room = c.H - c.m - c.mk - 2 - top, w = colW(s, o.c); let best = null; if (room < s.py + SUBH || room <= dead) continue;
    for (let k = floor((CW + BETWEEN) / (w + BETWEEN) + 1e-6); k > 0; k--) {
      const runs = even(ps, k * P, room, s, k); if (!runs || floor(max(...runs.map((r) => r.c)) / k) + 1 < P) continue; const long = max(...Array.from({ length: k * P }, (_, i) => runs.reduce((a, r) => a + (r.c === i && r.n ? r.n : 0), 0))), used = max(...runs.map((r) => r.c)) + 1, all = ps.reduce((a, p) => a + p.n, 0);
      const cost = (1 - all / (long * k * P)) * 1.5 + (k * P - used) * 0.4 + abs((k * w + (k - 1) * 8) / CW - tall(runs, s) / room) * 0.6; if (!best || cost < best.cost) best = { cost, runs, k };
    }
    if (best) { const step = floor(min(CW / best.k, w + 22) * 10) / 10, x0 = tenth(c.W / 2 - ((best.k - 1) * step + w) / 2 + NUM + s.d / 2); return { o: { ...o }, c, s, ps, h, top, room, P, k: best.k, x0, step, runs: best.runs.map((r) => ({ ...r, y: r.n ? tenth(top + r.y + s.py / 2) - s.py / 2 : tenth(top + r.y), p: floor(r.c / best.k), c: r.c % best.k })), all: ps.reduce((a, p) => a + p.n, 0), id: mark(JSON.stringify([ps, o.c, o.let, o.sets, clean(o.test)])) }; } dead = room;
  } }
  return null;
}

/* ---------- The layout as text, for the QR code ---------- */
const D64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_", one = (v) => D64[v], two = (v) => D64[v >> 6] + D64[v & 63], mm = (v) => two(round(v * 10));
const mark = (s) => { let h = 2166136261; for (const c of s) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return one(h & 63) + one((h >> 6) & 63) + one((h >> 12) & 63) + one((h >> 18) & 63); };
/** Fixed places, so nothing has to be searched for. One sign is a number 0 to 63, two signs 0 to 4095, mm are written as tenths. readCode() below is the same list the other way round. */
function codeOf(pl, p, isKey) {
  const { c, s, o, h } = pl, runs = pl.runs.filter((r) => r.n && r.p === p), grid = (g) => (g ? g.way + one(g.n) + mm(g.x) + mm(g.y) : "0"); const secs = []; for (const r of runs) { const l = secs.at(-1); if (l && l.part === r.part) l.n += r.n; else secs.push({ part: r.part, first: r.first, n: r.n }); }
  return "PBA1" + pl.id + (isKey ? "K" : "S") + one(p + 1) + one(pl.P) + mm(c.W) + mm(c.H) + mm(c.m + c.mk / 2) + mm(c.mk) + mm(h.qr[0]) + mm(h.qr[1]) + mm(c.q) + one(o.c) + o.let + mm(s.d) + mm(s.px) + mm(s.py) + mm(s.g) + mm(pl.x0) + mm(pl.step) + two(runs[0].q) + one(runs.length) + runs.map((r) => one(r.c) + mm(r.y + s.py / 2) + one(r.n)).join("") + mm(HEAD.d) + mm(HEAD.px) + mm(HEAD.py) + grid(h.roll) + grid(h.set) + one(secs.length) + secs.map((x) => one(x.part) + two(x.first) + one(x.n >> 6) + one(x.n & 63)).join("");
}
/** The text of a sheet's QR code as places in mm from the top left corner of that sheet. Returns null when it is not one of ours.
 *  marks: middles of the four corner squares, clockwise from the top left. code: the QR code itself, top left corner and side. questions: {q: place in the whole test from 1, part, no: printed number, at: [[x, y] for each choice]}. roll: digits, each with ten places for 0 to 9. set: places for A, B, C. */
export function readCode(t) {
  if (!/^PBA1/.test(t || "")) return null; let i = 4; const n1 = () => D64.indexOf(t[i++]), n2 = () => n1() * 64 + n1(), m = () => n2() / 10, ch = () => t[i++], R = (v) => round(v * 100) / 100;
  const r = { id: t.slice(4, 8) }; i = 8; r.kind = ch() === "K" ? "key" : "sheet"; r.page = n1(); r.pages = n1(); r.w = m(); r.h = m(); const e = m(); r.markSize = m(); r.marks = [[e, e], [R(r.w - e), e], [R(r.w - e), R(r.h - e)], [e, R(r.h - e)]]; r.code = { x: m(), y: m(), side: m() };
  r.choices = n1(); const signs = SIGNS[ch()]; r.bubble = m(); const px = m(), py = m(), g = m(), x0 = m(), step = m(); let q = n2(); r.questions = [];
  for (let k = n1(); k--; ) { const c = n1(), y = m(), n = n1(); for (let j = 0; j < n; j++) r.questions.push({ q: ++q, at: Array.from({ length: r.choices }, (_, a) => [R(x0 + c * step + a * px), R(y + j * py + floor(j / 5) * g)]) }); }
  r.signs = signs.slice(0, r.choices); r.headBubble = m(); const hx = m(), hy = m(), grid = () => { const way = ch(); return way === "0" ? null : { way, n: n1(), x: m(), y: m() }; }, a = grid(), b = grid();
  r.roll = a && Array.from({ length: a.n }, (_, k) => Array.from({ length: 10 }, (_, d) => (a.way === "V" ? [R(a.x + k * hx), R(a.y + d * hy)] : [R(a.x + d * hx), R(a.y + k * hy)]))); r.set = b && Array.from({ length: b.n }, (_, k) => (b.way === "V" ? [b.x, R(b.y + k * hy)] : [R(b.x + k * hx), b.y]));
  let at = 0; for (let k = n1(); k--; ) { const part = n1(), first = n2(), n = n1() * 64 + n1(); for (let j = 0; j < n; j++) Object.assign(r.questions[at++], { part: part + 1, no: first + j }); } return r;
}

/* ---------- Drawing one sheet ---------- */
/** Items of page p. key: {ans: choice or -1 for each question, set} makes the filled key instead. */
async function sheetOf(pl, p, key) {
  const { c, s, o, h } = pl, T = SAYS[o.lang], it = [...h.it], code = CODE ? codeOf(pl, p, !!key) : null, signs = SIGNS[o.let];
  for (const [x, y] of [[c.m, c.m], [c.W - c.m - c.mk, c.m], [c.W - c.m - c.mk, c.H - c.m - c.mk], [c.m, c.H - c.m - c.mk]]) it.push({ r: [x, y, c.mk, c.mk], f: 0 });
  if (key) { // a black bar, and under it what the key holds
    const [x, y, w, H] = h.key, A = T.got(pl.all, key.ans.filter((v) => v >= 0).length), tall = H >= 20 && max(wide(A, 11), wide(T.lay, 11)) <= w, ls = tall ? [A, T.lay] : [A + " " + T.lay, A].filter((t) => wide(t, 9) <= w).slice(0, 1), z = tall ? 11 : 9, bh = min(12, H - (tall ? 11.5 : 4.8)), name = T.key + (key.set == null ? "" : ` · ${T.set} ${SETS[key.set]}`), bz = min(15, bh * 1.7, (15 * (w - 4)) / wide(name, 15, true));
    it.push({ r: [x, y, w, bh], f: 0 }, { t: name, x: x + w / 2, y: y + bh / 2 + bz * 0.127, z: bz, b: true, a: "c", c: 1 }, ...ls.map((t, i) => ({ t, x, y: y + bh + (tall ? 2 : 0.8) + z * 0.34 + i * 5.2, z })));
  } else it.push(...h.own);
  if (CODE) { const Q = (await L.qr())(0, "M"); Q.addData(code); Q.make(); const n = Q.getModuleCount(), u = c.q / n, [qx, qy] = h.qr; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (Q.isDark(y, x)) { let e = x; while (e < n && Q.isDark(y, e)) e++; it.push({ r: [qx + x * u, qy + y * u, (e - x) * u, u], f: 0 }); x = e; } }
  const bubble = (x, y, d, t, on) => { it.push(on ? { o: [x, y, d / 2], f: 0 } : { o: [x, y, d / 2 - INK / 2], w: INK }, { t, x, y, z: HINDI.test(t) ? d * 1.75 : d * 1.5, mid: true, c: on ? 1 : 0 }); };
  const V = (g, k, d) => (g.way === "V" ? [g.x + k * HEAD.px, g.y + d * HEAD.py] : [g.x + d * HEAD.px, g.y + k * HEAD.py]);
  if (h.roll && !key) for (let k = 0; k < h.roll.n; k++) for (let d = 0; d < 10; d++) bubble(...V(h.roll, k, d), HEAD.d, String(d)); if (h.set) for (let k = 0; k < h.set.n; k++) bubble(...V(h.set, 0, k), HEAD.d, SETS[k], key?.set === k);
  it.push({ l: [c.m, pl.top - 1, c.W - c.m, pl.top - 1], w: INK }); const here = pl.runs.filter((r) => r.p === p), cols = max(...here.map((r) => r.c)) + 1, low = max(...here.map((r) => (r.n ? r.y + r.n * s.py + floor((r.n - 1) / 5) * s.g : 0)));
  for (let k = 1; k < cols; k++) { const x = pl.x0 + k * pl.step - s.d / 2 - NUM - (pl.step - colW(s, o.c)) / 2 + 0.6; it.push({ l: [x, pl.top, x, low], w: 0.15 }); }
  for (const r of here) {
    const x = pl.x0 + r.c * pl.step; if (!r.n) { const t = pl.ps[r.head].name, w = colW(s, o.c), z = min(10, (10 * w) / wide(t, 10, true)), X = x - s.d / 2 - NUM + 1; let show = t; if (z < 6.5) { while (show && wide(show + "…", 6.5, true) > w) show = show.slice(0, -1); show = clean(show) + "…"; } it.push({ t: show, x: X, y: r.y + 4.6, z: max(z, 6.5), b: true }, { l: [X, r.y + 6, x + (o.c - 1) * s.px + s.d / 2, r.y + 6], w: INK }); continue; }
    for (let j = 0; j < r.n; j++) { const y = r.y + s.py / 2 + j * s.py + floor(j / 5) * s.g; it.push({ t: String(r.first + j), x: x - s.d / 2 - 1.7, y: y + (0.36 * s.z) / PT, z: s.z, b: true, a: "r" }); for (let a = 0; a < o.c; a++) bubble(x + a * s.px, y, s.d, signs[a], key?.ans[r.q + j] === a); }
  }
  it.push({ t: T.foot + (pl.P > 1 ? " · " + T.page(p + 1, pl.P) : ""), x: c.W / 2, y: c.H - c.m - 1.2, z: 9, a: "c" }); return { it, code };
}
/** Where the sheets go on an A4 page. */
const PAGE = { a4: { 1: { W: 210, H: 297, at: [[0, 0]], cut: [] }, 2: { W: 297, H: 210, at: [[0, 0], [148.5, 0]], cut: [[148.5, 0, 148.5, 210]] }, 4: { W: 210, H: 297, at: [[0, 0], [105, 0], [0, 148.5], [105, 148.5]], cut: [[105, 0, 105, 297], [0, 148.5, 210, 148.5]] } }, letter: { 1: { W: 215.9, H: 279.4, at: [[0, 0]], cut: [] }, 2: { W: 279.4, H: 215.9, at: [[0, 0], [139.7, 0]], cut: [[139.7, 0, 139.7, 215.9]] }, 4: { W: 215.9, H: 279.4, at: [[0, 0], [107.95, 0], [0, 139.7], [107.95, 139.7]], cut: [[107.95, 0, 107.95, 279.4], [0, 139.7, 215.9, 139.7]] } } };
/** Pages as lists of sheets: every place on a page has the same sheet, but keys for different sets go side by side. */
async function pagesOf(pl, keys) {
  const up = pl.o.up, res = []; if (!keys) { for (let p = 0; p < pl.P; p++) res.push({ p, cards: Array(up).fill(await sheetOf(pl, p)) }); return res; }
  for (let i = 0; i < keys.length; i += up) for (let p = 0; p < pl.P; p++) { const ks = keys.slice(i, i + up), cards = []; for (const [j, k] of ks.entries()) cards[up > 1 && p % 2 ? j ^ 1 : j] = await sheetOf(pl, p, k); res.push({ p, sets: ks.map((k) => k.set), cards }); } return res; // the back of a paper is the other way round, left and right
}
/** k: pixels for a mm. */
function paint(g, k, paper, up, page) {
  const S = PAGE[paper][up]; g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = "#fff"; g.fillRect(0, 0, g.canvas.width, g.canvas.height); g.strokeStyle = "#000"; g.setLineDash([2 * k, 2 * k]); g.lineWidth = max(1, 0.2 * k); for (const [a, b, c, d] of S.cut) { g.beginPath(); g.moveTo(a * k, b * k); g.lineTo(c * k, d * k); g.stroke(); } g.setLineDash([]);
  page.cards.forEach((card, n) => {
    const [dx, dy] = S.at[n]; g.setTransform(1, 0, 0, 1, dx * k, dy * k); for (const i of card.it) {
      g.fillStyle = i.f || i.c ? "#fff" : "#000"; if (i.w) g.lineWidth = max(0.6, i.w * k); if (i.r) { const [x, y, w, h] = i.r.map((v) => v * k); i.w ? g.strokeRect(x, y, w, h) : g.fillRect(x, y, w, h); } else if (i.l) { g.beginPath(); g.moveTo(i.l[0] * k, i.l[1] * k); g.lineTo(i.l[2] * k, i.l[3] * k); g.stroke(); } else if (i.o) { g.beginPath(); g.arc(i.o[0] * k, i.o[1] * k, i.o[2] * k, 0, 7); i.w ? g.stroke() : g.fill(); }
      else { const [x, y] = origin(i); g.font = css(i.t, i.b, (i.z / PT) * k); g.fillText(i.t, x * k, y * k); }
    }
  }); g.setTransform(1, 0, 0, 1, 0, 0);
}

/* ---------- The PDF: lines, circles and letters, no pictures ---------- */
async function makePdf(pl, pages, isKey, name) {
  const P = await L.lib(), doc = await P.PDFDocument.create(), x = doc.context, up = pl.o.up, S = PAGE[pl.o.paper][up], N = (v) => +(v * PT).toFixed(3), fonts = [], forms = new Map(), made = new Map(), dict = (o) => x.obj(o);
  for (const n of FAM.sans.slice(0, 2)) fonts.push(await doc.embedFont(P.StandardFonts[n]));
  const card = (c) => {
    if (made.has(c)) return made.get(c); const H = pl.c.H, X = N, Y = (v) => N(H - v), ops = [], xo = {}, put = (s) => ops.push(s); let ink = 0;
    for (const i of c.it) {
      const col = i.f ?? i.c ?? 0; if (!i.w && col !== ink) put(`${(ink = col)} g`); if (i.w) put(`${N(i.w)} w`);
      if (i.r) put(`${X(i.r[0])} ${Y(i.r[1] + i.r[3])} ${N(i.r[2])} ${N(i.r[3])} re ${i.w ? "S" : "f"}`); else if (i.l) put(`${X(i.l[0])} ${Y(i.l[1])} m ${X(i.l[2])} ${Y(i.l[3])} l S`);
      else if (i.o) { const [cx, cy, r] = i.o, q = r * 0.5522848; const c4 = (...v) => v.map((a, j) => (j % 2 ? Y(cy - a) : X(cx + a))).join(" ") + " c"; put(`${X(cx + r)} ${Y(cy)} m ${c4(r, q, q, r, 0, r)} ${c4(-q, r, -r, q, -r, 0)} ${c4(-r, -q, -q, -r, 0, -r)} ${c4(q, -r, r, -q, r, 0)} h ${i.w ? "S" : "f"}`); }
      else if (i.t) { const [a, b] = origin(i); if (plain(i.t, i.b)) put(`BT /F${+!!i.b} ${+i.z.toFixed(2)} Tf ${X(a)} ${Y(b)} Td ${fonts[+!!i.b].encodeText(i.t)} Tj ET`); else { const g = outline(i.t, i.b); if (!forms.has(g)) forms.set(g, x.register(x.flateStream(g.ops, { Type: "XObject", Subtype: "Form", BBox: g.box, Resources: {} }))); const k = (g.k * i.z).toFixed(6), id = "G" + [...forms.keys()].indexOf(g); xo[id] = forms.get(g); put(`q ${k} 0 0 ${k} ${X(a)} ${Y(b)} cm /${id} Do Q`); } }
    }
    const ref = x.register(x.flateStream(ops.join("\n"), { Type: "XObject", Subtype: "Form", BBox: [0, 0, N(pl.c.W), N(H)], Resources: { Font: { F0: fonts[0].ref, F1: fonts[1].ref }, XObject: xo } })); made.set(c, ref); return ref;
  };
  for (const pg of pages) {
    const page = doc.addPage([N(S.W), N(S.H)]), xo = {}, cut = S.cut.map(([a, b, c, d]) => `q [${N(2)}] 0 d ${N(0.2)} w ${N(a)} ${N(S.H - b)} m ${N(c)} ${N(S.H - d)} l S Q`); const s = pg.cards.map((c, i) => { xo["S" + i] = card(c); const [dx, dy] = S.at[i]; return `q 1 0 0 1 ${N(dx)} ${N(S.H - dy - pl.c.H)} cm /S${i} Do Q`; });
    page.node.set(P.PDFName.of("Contents"), x.register(x.flateStream([...cut, ...s].join("\n")))); page.node.set(P.PDFName.of("Resources"), dict({ XObject: xo }));
  }
  doc.setTitle(name); doc.setCreator("PDFBachat"); if (CODE) { // The same layout as in the QR codes, with the names of the subjects, for a tool that has the file.
  const about = { v: 1, kind: isKey ? "key" : "sheet", id: pl.id, sheetsOnPage: S.at.map(([a, b]) => [a, b, pl.c.W, pl.c.H]), parts: pl.ps.map(({ name, n, first }) => ({ name, questions: n, first })), choices: SIGNS[pl.o.let].slice(0, pl.o.c), pages: pages.map((p) => ({ page: p.p + 1, codes: p.cards.map((c) => c.code), ...(p.sets && { sets: p.sets.map((s) => (s == null ? null : SETS[s])) }) })) };
  x.lookup(x.trailerInfo.Info).set(P.PDFName.of("AnswerSheetLayout"), P.PDFHexString.fromText(JSON.stringify(about))); }
  const v = doc.catalog.getOrCreateViewerPreferences(); v.setPrintScaling(P.PrintScaling.None); if (pl.P > 1) v.setDuplex(up === 2 ? P.Duplex.DuplexFlipShortEdge : P.Duplex.DuplexFlipLongEdge); return savePdf(doc);
}

/* ---------- Reading a typed key ---------- */
/** "ABCD...", "A B C", or "1 A" on each line. ps: parts of the test. Returns {ans, bad}: ans has the choice for each question, -1 where there is none. */
export function readKey(text, ps, C, signs) {
  const nos = ps.flatMap((p) => Array.from({ length: p.n }, (_, i) => p.first + i)), ans = Array(nos.length).fill(-1), list = SIGNS[signs].slice(0, C), t = String(text || "").normalize("NFC").replace(/[\u0966-\u096f]/g, (d) => d.charCodeAt(0) - 0x966), bad = (s) => ({ ans, bad: s });
  if (!t.trim()) return { ans }; const digits = signs === "1", pick = (c) => { c = c.toUpperCase(); const i = list.indexOf(c); return i >= 0 ? i : digits && /\d/.test(c) ? -1 : SETS.indexOf(c) < C ? SETS.indexOf(c) : -1; }, ONE = "[A-Za-z\u0915-\u0939" + (digits ? "0-9" : "") + "]", say = (c) => `“${c}” is not one of the choices. This sheet has ${list.join(", ")}.`;
  // With numbers as choices, "1 2" may be a question and its answer. That is only taken so when every line looks like it and the numbers go up.
  const rows = t.split(/\n/).map((l) => l.trim()).filter(Boolean), pair = new RegExp(`\\(?(\\d{1,3})\\s*${digits ? "[.):=\\-]+" : "[.):=\\-]*"}\\s*\\(?(${ONE})\\)?(?![A-Za-z\u0915-\u0939${digits ? "0-9" : ""}])`, "g"), lineRe = new RegExp(`^\\(?(\\d{1,3})[\\s.):=,\\-]+\\(?(${ONE}|[-_*?])\\)?[\\s,;.]*$`);
  let got = null; const ls = rows.map((l) => l.match(lineRe)); if (ls.every(Boolean) && (!digits || (rows.length > 1 && ls.every((m, i) => !i || +m[1] === +ls[i - 1][1] + 1 || nos.includes(+m[1]) && +m[1] < +ls[i - 1][1])))) got = ls; else { const all = [...t.matchAll(pair)]; if (all.length && !/[^\s,;|/.]/.test(t.replace(pair, ""))) got = all; }
  if (got) { let last = -1; for (const [, no, c] of got) { const none = /[-_*?]/.test(c), i = none ? -1 : pick(c); if (!none && i < 0) return bad(`Question ${no}: ${say(c)}`); let at = nos.indexOf(+no, last + 1); if (at < 0) at = nos.findIndex((v, k) => v === +no && ans[k] < 0); if (at < 0) return bad(nos.includes(+no) ? `Question ${no} is in the key twice.` : `There is no question ${no} on this sheet.`); if (ans[at] >= 0) return bad(`Question ${no} is in the key twice.`); ans[at] = i; last = at; } return { ans }; }
  let k = 0; for (const c of t.replace(/[\s,;|/.]+/g, "")) { const none = /[-_*?]/.test(c), i = none ? -1 : pick(c); if (!none && i < 0) return bad(/\d/.test(c) && !digits ? "Some answers have a question number and some do not. Type all of them the same way, such as 1 A, 2 C." : `Answer ${k + 1}: ${say(c)}`); if (k < ans.length) ans[k] = i; k++; }
  return k > ans.length ? bad(`The key has ${k} answers, but the sheet has ${ans.length} questions.`) : { ans };
}

/* ---------- What was typed, kept in this browser ---------- */
const fresh = () => ({ school: "", test: "", n: 50, c: 4, let: "A", roll: 4, name: true, cls: true, date: true, sign: false, sets: 0, first: 1, lang: "en", up: 1, paper: paperHere(), small: false, subs: [], keys: {} });
function kept() {
  const d = fresh(); try {
    const v = JSON.parse(localStorage.getItem(KEY)); if (!v || typeof v !== "object") return d; const int = (x, a, b) => Number.isInteger(x) && x >= a && x <= b; for (const k of ["school", "test"]) if (typeof v[k] === "string") d[k] = v[k].slice(0, 90); for (const k of ["name", "cls", "date", "sign", "small"]) if (typeof v[k] === "boolean") d[k] = v[k];
    if (int(v.n, 1, MOST)) d.n = v.n; if (int(v.c, 2, 6)) d.c = v.c; if (SIGNS[v.let]) d.let = v.let; if (int(v.roll, 0, 10) && v.roll !== 1) d.roll = v.roll; if (int(v.sets, 2, 6)) d.sets = v.sets; if (int(v.first, 1, 999)) d.first = v.first; if (SAYS[v.lang]) d.lang = v.lang; if (CARD.a4[v.up]) d.up = v.up; d.paper = paperOf(v.paper);
    if (Array.isArray(v.subs)) d.subs = v.subs.slice(0, SUBS).filter((s) => s && typeof s === "object").map((s) => ({ name: String(s.name || "").slice(0, 40), n: int(s.n, 1, MOST) ? s.n : null, first: int(s.first, 1, 999) ? s.first : null })); if (v.keys && typeof v.keys === "object") for (const k of ["", ...SETS]) if (typeof v.keys[k] === "string") d.keys[k] = v.keys[k].slice(0, 5000); d.was = true;
  } catch { /* nothing kept, or storage is blocked */ } return d;
}
const safe = (s) => clean(s).replace(/[\\/:*?"<>|\u0000-\u001f]/g, " ").replace(/\s+/g, " ").replace(/^[. ]+|[. ]+$/g, "").slice(0, 60).trim();

/* ---------- The page ---------- */
async function mount(root) {
  await start().catch(() => { throw new Error("The letters for the sheet did not load."); });
  const d = kept(), m = meter(), res = el("div.plate.out", { hidden: true }), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; }, small = (t, fn, at) => button(t, fn, ".ghost.small", at);
  let pl = null, keys = [], view = "s0", working = false, raf, late, timer, gone = false, langSet = d.was, setNow = "";

  /* The paper */
  const cv = el("canvas", { role: "img" }), stage = el("div.bs-stage", { tabindex: "0", role: "region", "aria-label": "Your sheet" }, el("div", {}, cv)), which = el("select", { "aria-label": "Show", onchange: () => { view = which.value; draw(); } }), zoom = small("Look closer", () => { const on = stage.classList.toggle("near"); zoom.textContent = on ? "Whole page" : "Look closer"; draw(); if (on) stage.scrollLeft = (stage.scrollWidth - stage.clientWidth) / 2; stage.scrollTop = 0; });
  const count = el("p.bs-count", { role: "status" }), tip = el("p.small", { hidden: true }), tips = el("p.acts", { hidden: true }), side = el("section.step.bs-side", {}, el("h2", {}, "Your sheet"), stage, el("div.bs-bar", {}, which, zoom));
  /* The questions about it */
  const T = (id, label, hint, ph) => ({ id, label, hint, type: "text", def: d[id], placeholder: ph }), set = (v, id) => { let x = v[id]; if (["c", "roll", "sets", "up"].includes(id)) x = +x; d[id] = x; if (id === "let" && !langSet) { d.lang = x === "H" ? "hi" : "en"; if (g.val.lang !== d.lang) { g.set("lang", d.lang); langSet = false; } } if (id === "lang") langSet = true; change(); };
  const f = fields([T("school", "School or class name", "", "Bright Star Classes"), T("test", "Test name", "", "Weekly test 5"), { id: "n", label: "Questions", hint: `1 to ${MOST}`, type: "number", step: "1", def: d.n }, { id: "c", label: "Choices for each question", type: "select", def: d.c, options: [2, 3, 4, 5, 6].map((v) => [v, String(v)]) }, { id: "let", label: "Letters or numbers", type: "select", def: d.let, options: [["A", "A B C D"], ["1", "1 2 3 4"], ["H", "क ख ग घ"]] }, { id: "roll", label: "Roll number digits", hint: "Bubbles for each digit", type: "select", def: d.roll, options: [[0, "Only a line to write on"], ...[2, 3, 4, 5, 6, 7, 8, 9, 10].map((v) => [v, String(v)])] }], set);
  const ticks = fields([["name", "Name"], ["cls", "Class"], ["date", "Date"], ["sign", "Signature"]].map(([id, label]) => ({ id, label, type: "check", def: d[id] })), set); ticks.box.classList.add("bs-ticks");
  const g = fields([{ id: "up", label: "Sheets on each page", type: "select", def: d.up, options: [[1, "1, full page"], [2, "2, cut in half"], [4, "4, cut in four"]] }, { id: "paper", label: "Paper", type: "select", def: d.paper, options: Object.entries(PAPERS).map(([k, [t]]) => [k, t]) }, { id: "sets", label: "Set or booklet code", hint: "When neighbours get different papers", type: "select", def: d.sets, options: [[0, "None"], ...[2, 3, 4, 5, 6].map((v) => [v, SETS.slice(0, v).join(" ")])] }, { id: "lang", label: "Words on the sheet", type: "select", def: d.lang, options: [["en", "English"], ["hi", "हिन्दी"]] }, { id: "first", label: "First question number", type: "number", step: "1", def: d.first }], set);
  for (const b of [f, g]) b.box.querySelectorAll("input[type=number]").forEach((i) => (i.inputMode = "numeric")); f.box.querySelectorAll("input[type=text]").forEach((i) => (i.maxLength = 90));
  const rowOf = (b, i) => b.box.children[i], nRow = rowOf(f, 2), firstRow = rowOf(g, 4), subBox = el("div"), addB = small("Add a subject", () => { const n = d.subs.at(-1)?.n || (d.subs.length ? 10 : d.n || 25); d.subs.push({ name: "", n: d.subs.length ? min(n, max(1, MOST - total())) : n, first: null }); subs(); change(); subBox.lastChild.querySelector("input").focus(); }), subSay = el("p.small", {}, "Each subject gets its own heading. Numbers carry on from the last subject unless you type a first number.");
  const total = () => (d.subs.length ? d.subs.reduce((a, s) => a + (s.n || 0), 0) : d.n);
  function subs() {
    subBox.replaceChildren(...d.subs.map((s, i) => { const inp = (id, label, type, at = {}) => { const x = el("input", { id: `bs-${id}${i}`, type, autocomplete: "off", ...(type === "number" ? { step: "1", inputmode: "numeric" } : { maxlength: "40" }), ...at, oninput: () => { s[id] = type === "number" ? (x.value === "" ? null : +x.value) : x.value; change(); } }); x.value = s[id] ?? ""; return el("div.bs-in.bs-" + id, {}, el("label", { for: x.id }, label), x); }; return el("div.bs-sub", { role: "group", "aria-label": `Subject ${i + 1}` }, inp("name", `Subject ${i + 1}`, "text", { placeholder: i ? "" : "Physics" }), inp("n", "Questions", "number"), inp("first", "First number", "number"), el("button.ib", { type: "button", "aria-label": `Remove subject ${i + 1}`, title: "Remove", onclick: () => { const was = d.subs.splice(i, 1)[0]; subs(); change(); addB.focus(); toast("Subject removed.", { label: "Undo", run: () => { d.subs.splice(i, 0, was); subs(); change(); } }); } }, "×")); }));
    addB.textContent = d.subs.length ? "Add another subject" : "Add a subject"; addB.disabled = d.subs.length >= SUBS; nRow.hidden = firstRow.hidden = !!d.subs.length;
  }
  const more = el("details.plus", { open: !!(d.subs.length || d.sets || d.up > 1) }, el("summary", {}, "More: sheets on a page, paper, set code, subjects"), g.box, el("h3.bs-h", {}, "Subjects"), subSay, subBox, el("p.acts", {}, addB));
  const bad = el("p.bad", { role: "alert", hidden: true }), fix = el("p.acts", { hidden: true });
  const kSet = el("select", { id: "bs-kset", onchange: () => { setNow = kSet.value; kText.value = d.keys[setNow] || ""; change(); if (keys.some((k) => SETS[k.set] === setNow)) { view = "k" + SETS.indexOf(setNow) + "-0"; draw(); } } }), kSetRow = el("div.fld", {}, el("label", { for: "bs-kset" }, "Key for set"), kSet), kText = el("textarea", { id: "bs-key", rows: "4", spellcheck: false, autocomplete: "off", autocapitalize: "characters", oninput: () => { d.keys[setNow] = kText.value; change(); } }), kSay = el("p.small", { role: "status" }), kBad = el("p.bad", { role: "alert", hidden: true }), kHint = el("small");
  // A set without a key: said under the box with a way to it, and once more above the button
  const kNone = el("p.small", { role: "status", hidden: true }), kAdd = small("", () => { setNow = kAdd.to; kSet.value = setNow; kText.value = d.keys[setNow] || ""; change(); kText.focus(); }), kActs = el("p.acts", { hidden: true }, kAdd), runNone = el("p.bs-none", { hidden: true }), list = (v) => (v.length > 1 ? `sets ${v.slice(0, -1).join(", ")} and ${v.at(-1)}` : `set ${v[0]}`);
  const form = el("div.bs-form", {}, el("section.step", {}, el("h2", {}, "1. Your test"), el("p.note", {}, "For practice tests and checking by hand. A marking machine needs its own sheet."), f.box, bad, fix, el("h3.bs-h", {}, "Space to write"), ticks.box, more), el("section.step", {}, el("h2", {}, "2. Answer key, if you have it"), kSetRow, el("div.fld.ar", {}, el("label", { for: "bs-key" }, "Right answers in order", kHint), kText), kBad, kSay, kNone, kActs), el("div.bs-keep", {}, el("p.small", {}, "What you type stays in this browser until you clear it."), small("Clear this sheet", wipe)));
  side.append(count, tip, tips); const go = el("button.btn", { type: "button", onclick: run }), plate = el("div.plate.work.bs-work", {}, el("div.bs-two", {}, side, form), el("section.step.run", {}, runNone, el("p.acts", {}, go), m.box)); root.append(plate, res); busy(true);

  /* Working it out */
  const opts = (more) => ({ ...d, ...more }), whole = (v, a, b) => Number.isInteger(v) && v >= a && v <= b;
  /** Most questions, in steps of five, that fit on so many pages. Only without subjects. */
  const holds = (more, pages) => { for (let n = MOST; n >= 5; n -= 5) if (plan(opts({ ...more, n }), pages)) return n; return 0; };
  function wrong() {
    if (d.subs.length) { for (const [i, s] of d.subs.entries()) { const w = words(s.name) || `Subject ${i + 1}`; if (s.n == null) return { ask: "Type how many questions", soft: true }; if (!whole(s.n, 1, MOST)) return { ask: "Check the questions", bad: `${w}: type a whole number of questions, 1 or more.` }; if (s.first != null && !whole(s.first, 1, 999)) return { ask: "Check the numbers", bad: `${w}: the first number can be 1 to 999.` }; } if (total() > MOST) return { ask: "Check the questions", bad: `That is ${total()} questions in all. One sheet can have up to ${MOST}.` }; }
    else { if (d.n == null) return { ask: "Type how many questions", soft: true }; if (!whole(d.n, 1, MOST)) return { ask: "Check the questions", bad: d.n > MOST ? `One sheet can have up to ${MOST} questions. For more, make a second sheet that starts at ${MOST + 1}.` : "Type a whole number of questions, 1 or more." }; if (d.first == null) return { ask: "Type the first number", soft: true }; if (!whole(d.first, 1, 999)) return { ask: "Check the first number", bad: "The first question number can be 1 to 999." }; }
    if (parts(d).some((p) => p.first + p.n > 1000)) return { ask: "Check the numbers", bad: "Question numbers can go up to 999." }; return null;
  }
  function change() { res.hidden = true; if (!m.box.hidden && !working) m.done(); clearTimeout(timer); timer = setTimeout(keep, 300); cancelAnimationFrame(raf); raf = requestAnimationFrame(show); }
  function keep() { timer = 0; if (gone) return; const { was, ...v } = d; try { localStorage.setItem(KEY, JSON.stringify(v)); } catch { /* storage is blocked or full */ } }
  addEventListener("pagehide", () => { if (timer) keep(); });
  async function wipe() { if (!(await dialog("Clear this sheet?", el("p", {}, "The names, choices and answer keys are removed from this browser. Files you saved stay where they are."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; clearTimeout(timer); timer = 0; try { localStorage.removeItem(KEY); } catch { /* blocked */ } gone = true; busy(false); location.reload(); }

  function show() {
    let w = wrong(), fixes = []; const n = total(), ch = SIGNS[d.let].slice(0, d.c); if (!w) {
      const q = plan(d, d.up > 1 ? 2 : 12); if (q) pl = q; else { const size = d.up === 2 ? "half a page" : "a quarter page", cap = d.subs.length ? 0 : holds({}, 1); w = { ask: "Choose what fits", bad: `${n} question${n === 1 ? "" : "s"} do${n === 1 ? "es" : ""} not fit on ${size}, not even on both sides.` + (cap ? ` ${cap} fit on one side.` : "") }; if (d.up === 4 && plan(opts({ up: 2 }), 2)) fixes.push(["Put 2 on a page", () => g.set("up", 2)]); if (!d.small && plan(opts({ small: true }), 2)) fixes.push(["Use smaller bubbles", () => tiny(true)]); fixes.push(["Use a full page", () => g.set("up", 1)]); if (cap) fixes.push([`Keep to ${cap}`, () => few(cap)]); }
    }
    const few = (v) => { const was = d.n; f.set("n", v); toast(`Now ${v} questions.`, { label: "Undo", run: () => f.set("n", was) }); };
    const tiny = (v) => { d.small = v; change(); toast(v ? "Now with smaller bubbles." : "Now with larger bubbles.", { label: "Undo", run: () => { d.small = !v; change(); } }); };
    clearTimeout(late); if (!w?.bad) { say(bad); fix.hidden = true; } else late = setTimeout(() => { say(bad, w.bad); fix.replaceChildren(...fixes.map(([t, fn]) => small(t, fn))); fix.hidden = !fixes.length; }, 600);
    // The key
    if (d.sets) { const l = SETS.slice(0, d.sets); if (!l.includes(setNow)) setNow = "A"; if (kSet.length !== l.length) kSet.replaceChildren(...l.map((s) => el("option", { value: s }, s))); kSet.value = setNow; } else setNow = ""; kSetRow.hidden = !d.sets; if (kText.value !== (d.keys[setNow] || "")) kText.value = d.keys[setNow] || "";
    say(kHint, `Such as ${ch.slice(0, 4).join(" ")}, or one on each line with its number. Type - where there is no answer.`); keys = []; let kw = null; if (!w || pl) for (const s of d.sets ? SETS.slice(0, d.sets) : [""]) { if (!clean(d.keys[s])) continue; const r = readKey(d.keys[s], parts(d), d.c, d.let), have = r.ans.filter((v) => v >= 0).length; if (!w && !r.bad && have) keys.push({ set: s ? SETS.indexOf(s) : null, ans: r.ans, have }); if (r.bad && !w) kw ||= { s, bad: (d.sets ? `Set ${s}. ` : "") + r.bad }; }
    clearTimeout(show.k); if (!kw) say(kBad); else show.k = setTimeout(() => say(kBad, kw.bad), 600); const mine = keys.find((k) => (k.set == null ? "" : SETS[k.set]) === setNow), nos = mine && parts(d).flatMap((p) => Array.from({ length: p.n }, (_, i) => p.first + i)), left = mine ? nos.filter((_, i) => mine.ans[i] < 0) : [];
    say(kSay, mine ? `${mine.have} of ${n} answers read.` + (left.length ? ` None for question ${left.slice(0, 6).join(", ")}${left.length > 6 ? ` and ${left.length - 6} more` : ""}.` : "") : ""); w ||= kw && { ask: "Check the answer key", soft: true };
    const none = !w && d.sets && keys.length ? SETS.slice(0, d.sets).filter((s) => !keys.some((k) => SETS[k.set] === s)) : [], noneSay = none.length ? `S${list(none).slice(1)} ha${none.length > 1 ? "ve" : "s"} no key yet.` : ""; say(kNone, noneSay); say(runNone, noneSay); kActs.hidden = !none.length || none.includes(setNow); if (!kActs.hidden) say(kAdd, `Add the key for set ${(kAdd.to = none[0])}`);
    // What the button says, and what is worth knowing
    go.disabled = working || !!w; go.textContent = w?.ask || (keys.length ? `Make the sheet and the ${keys.length > 1 ? `${keys.length} keys` : "key"}` : "Make the answer sheet"); go.dataset.ok = w ? "" : "1"; tips.hidden = true; tips.replaceChildren(); say(tip); if (!w || w.soft) {
      const offers = []; if (pl) { say(count, `${pl.all} question${pl.all === 1 ? "" : "s"}, ${pl.o.up > 1 ? `${pl.o.up} sheets on a page` : pl.P > 1 ? `${pl.P} pages` : "one page"}`); let t = ""; if (pl.P > 1) { t = `${pl.all} questions need ${pl.P} pages. ${pl.P === 2 ? "Print them on both sides of one paper." : "Print on both sides to save paper."} Each page has its own place for the ${d.roll || !d.name ? "roll number" : "name"}.`; if (!w && !d.small && plan(opts({ small: true }), 1)) { t += ` Smaller bubbles, ${SMALL.d} mm, fit it on one${pl.o.up > 1 ? " side" : " page"}.`; offers.push(["Use smaller bubbles", () => tiny(true)]); } const cap = d.subs.length || w ? 0 : holds({}, 1); if (cap) offers.push([`Fit ${cap} on one`, () => few(cap)]); } else if (!w && pl.o.up < 4) { const u = [4, 2].find((u) => u > d.up && plan(opts({ up: u }), 1)); if (u) { t = `This test also fits ${u === 4 ? "4 times" : "twice"} on a page.`; offers.push([`Put ${u} on a page`, () => { more.open = true; g.set("up", u); toast(`Now ${u} sheets on each page.`, { label: "Undo", run: () => g.set("up", 1) }); }]); } } if (pl.s === SMALL) { t = `The bubbles are ${SMALL.d} mm, so that it fits. ` + t; offers.unshift(["Use larger bubbles", () => tiny(false)]); } say(tip, t.trim()); } tips.replaceChildren(...offers.map(([t, fn]) => small(t, fn))); tips.hidden = !offers.length;
    } else say(count, w.ask + ", and the sheet is drawn again.");
    if (pl) { const vs = []; for (let p = 0; p < pl.P; p++) vs.push(["s" + p, pl.P > 1 ? `Page ${p + 1}` : "Answer sheet"]); for (const k of keys) for (let p = 0; p < pl.P; p++) vs.push([`k${k.set ?? 0}-${p}`, `Key${k.set == null ? "" : " " + SETS[k.set]}${pl.P > 1 ? `, page ${p + 1}` : ""}`]); if (!vs.some((v) => v[0] === view)) view = "s0"; const sig = JSON.stringify(vs); if (which.sig !== sig) { which.sig = sig; which.replaceChildren(...vs.map(([v, t]) => el("option", { value: v }, t))); } which.value = view; which.hidden = vs.length < 2; }
    draw();
  }
  let turn = 0; async function draw() {
    if (!pl) return; const me = ++turn, k = view.match(/^k(\d)-(\d)/), key = k && keys.find((x) => (x.set ?? 0) === +k[1]), p = k ? +k[2] : +view.slice(1); const card = await sheetOf(pl, min(p, pl.P - 1), key || undefined); if (me !== turn) return;
    const S = PAGE[pl.o.paper][pl.o.up], near = stage.classList.contains("near"), cs = getComputedStyle(stage), W = stage.clientWidth - 24, H = max(120, parseFloat(cs.maxHeight) - 24 || 600), s = near ? max(W, 620) / S.W * (S.W > 250 ? 1.3 : 1) : min(W / S.W, H / S.H), r = min(3, max(2, devicePixelRatio || 1)); cv.style.width = S.W * s + "px"; cv.width = round(S.W * s * r); cv.height = round(S.H * s * r); paint(cv.getContext("2d"), s * r, pl.o.paper, pl.o.up, { cards: Array(key ? 1 : pl.o.up).fill(card) });
    cv.setAttribute("aria-label", `${key ? "Answer key" : "Answer sheet"}: ${pl.all} questions with ${pl.o.c} choices, bubbles of ${pl.s.d} mm`); root.dataset.drawn = me;
  }
  let was = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - was) > 2) { was = stage.clientWidth; draw(); } }).observe(stage);

  async function run() {
    show(); if (working || go.disabled) return; const q = pl, ks = keys.slice(), base = safe(words(d.test) || words(d.school)) || "Test"; let e, outs; working = true; plate.inert = true; go.disabled = true; m.set(0.3, "Drawing the sheet…"); await new Promise((r) => setTimeout(r, 30));
    try { outs = [out(`${base} - answer sheet.pdf`, await makePdf(q, await pagesOf(q), false, `${base} - answer sheet`))]; if (ks.length) { m.set(0.7, "Drawing the key…"); outs.push(out(`${base} - answer key.pdf`, await makePdf(q, await pagesOf(q, ks), true, `${base} - answer key`))); } } catch (err) { console.error(err); e = err instanceof UserError ? err : new UserError("The sheet could not be made on this device. Your choices are still here. Reload the page and try again."); }
    working = false; plate.inert = false; show(); if (e) { m.fail(e, false); go.focus(); return; } m.done(); const up = q.o.up, on = PAPERS[q.o.paper][0];
    results(res, outs, { zip: base + " - answer sheet and key", note: `${q.all} question${q.all === 1 ? "" : "s"}, ${q.o.c} choices each, bubbles of ${q.s.d} mm. ${up > 1 ? `${up} sheets on each ${on} page. Cut along the dashed line${up > 2 ? "s" : ""}.` : q.P > 1 ? `${q.P} ${on} pages.` : `One ${on} page.`}`, html: el("div", {}, el("p.note", {}, el("b", {}, `Print on ${on} at 100%, or Actual size.`), ` Turn off Fit to page. ${q.P > 1 ? "Choose both sides, so that all pages of a sheet stay together. " : ""}Print one and look at it before you make copies.`), ks.length > 0 && el("p.small", {}, "The key has the same layout as the sheet. Lay it beside a filled sheet to check it, and keep it away from the students."), ks.length > 0 && ks.length < q.o.sets && el("p", {}, el("b", {}, `The key${ks.length > 1 ? "s are" : " is"} for ${list(ks.map((k) => SETS[k.set]))} only.`)), ks.some((k) => k.have < q.all) && el("p.bad", {}, "Some questions have no answer in the key. Their bubbles are left empty.")) });
    const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  subs(); show(); return {};
}
export default { "answer-sheet": { mount } };
