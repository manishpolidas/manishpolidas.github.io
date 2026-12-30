// Paper to PDF: camera or photos, edges found and straightened, shadows removed, optional OCR text layer.
import { L, langOptions, langStart, laidOut, breadth, el, uid, out, plural, stem, savePdf, toBytes, loadImage, canvasOf, ocr, ocrWords, UserError, tick } from "./core.js";
import { dropzone, fields, results, meter, toast, dialog, handTo, busy as barDown } from "./ui.js";
import { choice, button, put, job, keepLang, BASE } from "./kit.js";
import { checkPhoto, LOOKS, tipFor, photoLabel, photoNote } from "./sharp.js";
import { watcher, SAY } from "./autoshot.js";
import { findBook, around, cutAt, sideOf, levelOf, isBent, lighten, foldEdit, foldAsk, foldPicture } from "./fold.js";
import { findSheets, sheetsAsk, pack } from "./sheets.js";
import { offer } from "./script.js";

/* ---------- Finding the sheet ---------- */
const FULL = [[0, 0], [1, 0], [1, 1], [0, 1]];
/** Outline of the paper in a picture, as four corners from 0 to 1, or null. */
export function findSheet(src) {
  const k = 300 / Math.max(src.width, src.height), w = Math.max(8, Math.round(src.width * k)), h = Math.max(8, Math.round(src.height * k)), c = el("canvas"); c.width = w; c.height = h;
  const g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.drawImage(src, 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data, n = w * h;
  const raw = new Float32Array(n); for (let i = 0; i < n; i++) raw[i] = d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11;
  const Y = blur(raw, w, h, 1);
  // How far each pixel is from the colour around the rim of the picture: finds white paper on white-ish tables too.
  const rim = [0, 0, 0]; let rn = 0; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (x < 4 || y < 4 || x > w - 5 || y > h - 5) { const i = (y * w + x) * 4; for (let q = 0; q < 3; q++) rim[q] += d[i + q]; rn++; }
  let far = new Float32Array(n); for (let i = 0; i < n; i++) far[i] = Math.min(255, Math.hypot(d[i * 4] - rim[0] / rn, d[i * 4 + 1] - rim[1] / rn, d[i * 4 + 2] - rim[2] / rn)); far = blur(far, w, h, 1);
  let sat = new Float32Array(n); for (let i = 0; i < n; i++) sat[i] = 255 - Math.min(255, (Math.max(d[i * 4], d[i * 4 + 1], d[i * 4 + 2]) - Math.min(d[i * 4], d[i * 4 + 1], d[i * 4 + 2])) * 2.5) * 0.7 - (255 - Y[i]) * 0.3; sat = blur(sat, w, h, 1);
  const edge = new Float32Array(n); for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; edge[i] = Math.max(Math.hypot(Y[i + 1] - Y[i - 1], Y[i + w] - Y[i - w]), Math.hypot(far[i + 1] - far[i - 1], far[i + w] - far[i - w])); }
  let best = null;
  for (const [m, ts] of [[Y, [otsu(Y), otsu(Y) + 15, otsu(Y) + 30, 200]], [far, [otsu(far), otsu(far) * 0.6]], [sat, [otsu(sat)]]]) for (const t of ts) {
    const q = quadOf(m, t, w, h); if (!q) continue; const s = rate(q.pts, edge, w, h) * q.fill; if (!best || s > best.s) best = { s, pts: q.pts };
  }
  if (!best || best.s < 0.5) return null;
  const cx = best.pts.reduce((a, p) => a + p[0], 0) / 4, cy = best.pts.reduce((a, p) => a + p[1], 0) / 4; // a hair inside, so no sliver of table shows
  return best.pts.map(([x, y]) => [x + (cx - x) * 0.02, y + (cy - y) * 0.02]).map(([x, y]) => [Math.min(1, Math.max(0, x / (w - 1))), Math.min(1, Math.max(0, y / (h - 1)))]);
}
function blur(a, w, h, r) { const o = new Float32Array(a.length), t = new Float32Array(a.length), n = 2 * r + 1; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += a[y * w + Math.min(w - 1, Math.max(0, x + k))]; t[y * w + x] = s / n; } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0; for (let k = -r; k <= r; k++) s += t[Math.min(h - 1, Math.max(0, y + k)) * w + x]; o[y * w + x] = s / n; } return o; }
/** The level that best splits the values in two groups. */
function otsu(a) { const H = new Float64Array(256); let sum = 0; for (const v of a) { H[v & 255]++; sum += v & 255; } let wb = 0, sb = 0, top = 0, at = 128; for (let t = 0; t < 256; t++) { wb += H[t]; if (!wb) continue; const wf = a.length - wb; if (!wf) break; sb += t * H[t]; const v = wb * wf * (sb / wb - (sum - sb) / wf) ** 2; if (v > top) { top = v; at = t; } } return at; }
function quadOf(m, t, w, h) {
  const n = w * h; let on = new Uint8Array(n), er = new Uint8Array(n); for (let i = 0; i < n; i++) on[i] = m[i] > t ? 1 : 0;
  for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; er[i] = on[i] & on[i - 1] & on[i + 1] & on[i - w] & on[i + w]; } // thin bridges go
  const seen = new Uint8Array(n), st = new Int32Array(n); let big = null;
  for (let s = 0; s < n; s++) { if (!er[s] || seen[s]) continue; let p = 0, c = 0; const lo = new Int32Array(h).fill(w), hi = new Int32Array(h).fill(-1); st[p++] = s; seen[s] = 1; while (p) { const i = st[--p], x = i % w, y = (i - x) / w; c++; if (x < lo[y]) lo[y] = x; if (x > hi[y]) hi[y] = x; for (const j of [i - 1, i + 1, i - w, i + w]) if (er[j] && !seen[j]) { seen[j] = 1; st[p++] = j; } } if (!big || c > big.c) big = { c, lo, hi }; }
  if (!big || big.c < n * 0.1) return null;
  const pts = []; for (let y = 0; y < h; y++) if (big.hi[y] >= 0) pts.push([big.lo[y] - 1, y], [big.hi[y] + 1, y]);
  let hull = hullOf(pts); let holes = 0; for (let y = 0; y < h; y++) if (big.hi[y] >= 0) holes += big.hi[y] - big.lo[y] + 1;
  while (hull.length > 4) { // drop the side whose loss adds the least
    let bi = -1, ba = Infinity, bx; const N = hull.length;
    for (let i = 0; i < N; i++) { const a = hull[(i + N - 1) % N], b = hull[i], c = hull[(i + 1) % N], e = hull[(i + 2) % N], X = cross(a, b, e, c); if (!X) continue; const ar = Math.abs((c[0] - b[0]) * (X[1] - b[1]) - (X[0] - b[0]) * (c[1] - b[1])) / 2; if (ar < ba) { ba = ar; bi = i; bx = X; } }
    if (bi < 0) return null; const j = (bi + 1) % N; hull[bi] = bx; hull.splice(j, 1);
  }
  if (hull.length < 4) return null; const A = area(hull); if (A < n * 0.12 || A > n * 0.975) return null;
  for (const [x, y] of hull) if (x < -w * 0.08 || y < -h * 0.08 || x > w * 1.08 || y > h * 1.08) return null;
  return { pts: order(hull), fill: Math.min(1, holes / A) };
}
/** Where the lines a-b and d-c meet beyond b and c. */
function cross(a, b, d, c) { const r = [b[0] - a[0], b[1] - a[1]], s = [c[0] - d[0], c[1] - d[1]], q = r[0] * s[1] - r[1] * s[0]; if (Math.abs(q) < 1e-6) return null; const t = ((d[0] - a[0]) * s[1] - (d[1] - a[1]) * s[0]) / q, u = ((d[0] - a[0]) * r[1] - (d[1] - a[1]) * r[0]) / q; return t >= 1 && u >= 1 ? [a[0] + t * r[0], a[1] + t * r[1]] : null; }
const area = (p) => Math.abs(p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0)) / 2;
function hullOf(p) { p = [...p].sort((a, b) => a[0] - b[0] || a[1] - b[1]); const half = (l) => { const r = []; for (const q of l) { while (r.length > 1) { const a = r[r.length - 2], b = r[r.length - 1]; if ((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) <= 0) r.pop(); else break; } r.push(q); } r.pop(); return r; }; return [...half(p), ...half(p.reverse())]; }
const order = (p) => { const m = [0, 1].map((k) => p.reduce((s, q) => s + q[k], 0) / 4), s = [...p].sort((a, b) => Math.atan2(a[1] - m[1], a[0] - m[0]) - Math.atan2(b[1] - m[1], b[0] - m[0])); let i = 0; s.forEach((q, j) => { if (q[0] + q[1] < s[i][0] + s[i][1]) i = j; }); return [...s.slice(i), ...s.slice(0, i)]; };
/** Share of the outline that lies on a visible edge. */
function rate(p, e, w, h) { let ok = 0, n = 0; for (let i = 0; i < 4; i++) { const a = p[i], b = p[(i + 1) % 4], l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / l, ny = -(b[0] - a[0]) / l; if (l < 20) return 0; for (let k = 1; k < 40; k++) { const x = a[0] + ((b[0] - a[0]) * k) / 40, y = a[1] + ((b[1] - a[1]) * k) / 40; let m = 0; for (let o = -3; o <= 3; o++) { const X = Math.round(x + nx * o), Y = Math.round(y + ny * o); if (X > 0 && Y > 0 && X < w - 1 && Y < h - 1) m = Math.max(m, e[Y * w + X]); } n++; if (m > 14) ok++; } } return ok / n; }

/* ---------- Straightening and cleaning ---------- */
/** Solve for the map from the unit square's pixels (W x H) to four corners. */
function homography(W, H, q) {
  const A = []; [[0, 0], [W, 0], [W, H], [0, H]].forEach(([x, y], i) => { const [X, Y] = q[i]; A.push([x, y, 1, 0, 0, 0, -x * X, -y * X, X], [0, 0, 0, x, y, 1, -x * Y, -y * Y, Y]); });
  for (let i = 0; i < 8; i++) { let p = i; for (let r = i + 1; r < 8; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r; [A[i], A[p]] = [A[p], A[i]]; if (Math.abs(A[i][i]) < 1e-12) return null; for (let r = 0; r < 8; r++) if (r !== i) { const f = A[r][i] / A[i][i]; for (let c = i; c < 9; c++) A[r][c] -= f * A[i][c]; } }
  return A.map((r, i) => r[8] / r[i]);
}
/** Height to width of the sheet itself. A camera at an angle squeezes one side; the way opposite sides converge tells by how much. 0 when it cannot be told. */
function trueShape(q, w, h) {
  const p = q.map(([x, y]) => [x - w / 2, y - h / 2, 1]), x = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], [A, B, C, D] = p, k = x(A, C);
  const s = dot(k, D) / dot(x(B, C), D), t = dot(k, B) / dot(x(D, C), B), u = B.map((v, i) => s * v - A[i]), v = D.map((z, i) => t * z - A[i]), ff = -(u[0] * v[0] + u[1] * v[1]) / (u[2] * v[2]), f = Math.sqrt(ff), m = Math.max(w, h);
  if (!(f > m * 0.5 && f < m * 4)) return 0; const len = (n) => Math.hypot(n[0] / f, n[1] / f, n[2]), r = len(v) / len(u); return r > 0.2 && r < 5 ? r : 0;
}
/** page: {src, quad, rot, filter, tilt} -> finished canvas, longest side at most max. */
export function develop(page, max = 2400) {
  const { src } = page, sw = src.width, sh = src.height, q = page.quad.map(([x, y]) => [x * sw, y * sh]), len = (a, b) => Math.hypot(q[a][0] - q[b][0], q[a][1] - q[b][1]);
  let W = Math.max(len(0, 1), len(3, 2)), H = Math.max(len(0, 3), len(1, 2)); const whole = page.quad.every((p, i) => p[0] === FULL[i][0] && p[1] === FULL[i][1]);
  const shape = !whole && !page.book && trueShape(q, sw, sh); if (shape) { if (H / W > shape) W = H / shape; else H = W * shape; }
  if (!whole) for (const r of [Math.SQRT2, 1 / Math.SQRT2]) if (Math.abs(H / W / r - 1) < 0.07) H = W * r; // close to A4: make it A4
  const k = Math.min(1, max / Math.max(W, H)); W = Math.max(8, Math.round(W * k)); H = Math.max(8, Math.round(H * k));
  let c = el("canvas"); c.width = W; c.height = H; const g = c.getContext("2d", { willReadFrequently: true });
  if (whole) { g.imageSmoothingQuality = "high"; g.drawImage(src, 0, 0, W, H); } else {
    // Take the pixels from a copy near the final size, so that shrinking does not alias.
    const f = Math.min(1, k * 1.25), s = f < 1 ? canvasOf(src, sw * f, sh * f) : src, w = s.width, h = s.height, S = s.getContext("2d").getImageData(0, 0, w, h).data, m = homography(W, H, q.map(([x, y]) => [(x * w) / sw, (y * h) / sh])), o = g.createImageData(W, H), D = o.data; if (!m) throw new UserError("Those corners do not make a page. Move them apart.");
    const lean = ((page.tilt || 0) * Math.PI) / 180, co = Math.cos(lean), si = Math.sin(lean); // tilt: a few degrees clockwise, for a page of a book whose lines are not level
    for (let Y = 0, i = 0; Y < H; Y++) for (let X = 0; X < W; X++, i += 4) { let x = X, y = Y; if (lean) { x = Math.min(W - 1, Math.max(0, W / 2 + (X - W / 2) * co + (Y - H / 2) * si)); y = Math.min(H - 1, Math.max(0, H / 2 - (X - W / 2) * si + (Y - H / 2) * co)); } const z = m[6] * x + m[7] * y + 1, u = Math.min(w - 1.001, Math.max(0, (m[0] * x + m[1] * y + m[2]) / z)), v = Math.min(h - 1.001, Math.max(0, (m[3] * x + m[4] * y + m[5]) / z)), a = u | 0, b = v | 0, fx = u - a, fy = v - b, p = (b * w + a) * 4; for (let n = 0; n < 3; n++) D[i + n] = (S[p + n] * (1 - fx) + S[p + 4 + n] * fx) * (1 - fy) + (S[p + w * 4 + n] * (1 - fx) + S[p + w * 4 + 4 + n] * fx) * fy; D[i + 3] = 255; }
    g.putImageData(o, 0, 0);
  }
  if (page.book && page.filter !== "photo") lighten(g, W, H, page.side);
  if (page.filter !== "photo") clean(g, W, H, page.filter);
  if (page.rot % 4) { const t = el("canvas"), r = page.rot % 4; t.width = r % 2 ? H : W; t.height = r % 2 ? W : H; const G = t.getContext("2d", { willReadFrequently: true }); G.translate(t.width / 2, t.height / 2); G.rotate((r * Math.PI) / 2); G.drawImage(c, -W / 2, -H / 2); c = t; }
  return c;
}
/** Even out the light: the paper's own brightness is measured in a grid and divided away. */
function clean(g, W, H, how) {
  const im = g.getImageData(0, 0, W, H), d = im.data, n = 32, gw = Math.max(2, Math.round((n * W) / Math.max(W, H))), gh = Math.max(2, Math.round((n * H) / Math.max(W, H)));
  const bg = [0, 1, 2].map((ch) => { let G = new Float32Array(gw * gh); for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) { const v = [], x0 = Math.floor((x * W) / gw), x1 = Math.floor(((x + 1) * W) / gw), y0 = Math.floor((y * H) / gh), y1 = Math.floor(((y + 1) * H) / gh), st = Math.max(1, Math.floor((x1 - x0) / 12)); for (let b = y0; b < y1; b += st) for (let a = x0; a < x1; a += st) v.push(d[(b * W + a) * 4 + ch]); v.sort((a, b) => a - b); G[y * gw + x] = v[Math.floor(v.length * 0.85)] || 1; }
    const m = new Float32Array(G.length); for (let y = 0; y < gh; y++) for (let x = 0; x < gw; x++) { let q = 0; for (let b = -1; b <= 1; b++) for (let a = -1; a <= 1; a++) { const X = x + a, Y = y + b; if (X >= 0 && Y >= 0 && X < gw && Y < gh) q = Math.max(q, G[Y * gw + X]); } m[y * gw + x] = q; } const lo = [...m].sort((a, b) => a - b)[Math.floor(m.length * 0.6)] * 0.45; for (let i = 0; i < m.length; i++) m[i] = Math.max(m[i], lo, 30); return blur(m, gw, gh, 1); });
  for (let y = 0, i = 0; y < H; y++) { const v = Math.min(gh - 1.001, Math.max(0, ((y + 0.5) * gh) / H - 0.5)), b = v | 0, fy = v - b; for (let x = 0; x < W; x++, i += 4) { const u = Math.min(gw - 1.001, Math.max(0, ((x + 0.5) * gw) / W - 0.5)), a = u | 0, fx = u - a, p = b * gw + a; for (let c = 0; c < 3; c++) { const G = bg[c], q = (G[p] * (1 - fx) + G[p + 1] * fx) * (1 - fy) + (G[p + gw] * (1 - fx) + G[p + gw + 1] * fx) * fy; d[i + c] = Math.max(0, Math.min(255, ((d[i + c] / q) * 255 - 25) * 1.16)); } if (how !== "colour") d[i] = d[i + 1] = d[i + 2] = d[i] * 0.3 + d[i + 1] * 0.59 + d[i + 2] * 0.11; } }
  if (how === "bw") { // black where a pixel is clearly darker than its neighbourhood
    const S = new Float64Array((W + 1) * (H + 1)), r = Math.max(6, Math.round(Math.max(W, H) / 60)); for (let y = 0; y < H; y++) { let s = 0; for (let x = 0; x < W; x++) { s += d[(y * W + x) * 4]; S[(y + 1) * (W + 1) + x + 1] = S[y * (W + 1) + x + 1] + s; } }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const x0 = Math.max(0, x - r), x1 = Math.min(W, x + r + 1), y0 = Math.max(0, y - r), y1 = Math.min(H, y + r + 1), m = (S[y1 * (W + 1) + x1] - S[y0 * (W + 1) + x1] - S[y1 * (W + 1) + x0] + S[y0 * (W + 1) + x0]) / ((x1 - x0) * (y1 - y0)), i = (y * W + x) * 4, v = d[i]; d[i + 1] = v < 60 || (v < m * 0.84 && v < 215) ? 0 : 255; }
    for (let i = 0; i < d.length; i += 4) d[i] = d[i + 2] = d[i + 1];
  }
  g.putImageData(im, 0, 0);
}

/* ---------- The PDF ---------- */
/** Chinese, Japanese and Korean letters are twice as wide, as breadth() counts them. */
const WIDE = [0x3001, 0x30ff, 1000, 0x3400, 0x9fff, 1000, 0xac00, 0xd7a3, 1000, 0xff01, 0xff60, 1000];
/** A font that draws nothing and whose codes are the characters themselves, for text that can be found and copied. */
export function ghostFont(doc, P) {
  const x = doc.context, h = (n) => n.toString(16).padStart(4, "0"); let rows = ""; for (let b = 0; b < 256; b++) rows += (b % 100 ? "" : (b ? "endbfrange\n" : "") + Math.min(100, 256 - b) + " beginbfrange\n") + `<${h(b << 8)}> <${h((b << 8) | 255)}> <${h(b << 8)}>\n`;
  const cmap = x.register(x.flateStream(`/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CMapName /Ghost def\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n${rows}endbfrange\nendcmap\nend\nend`));
  const desc = x.register(x.obj({ Type: "FontDescriptor", FontName: "Ghost", Flags: 4, FontBBox: [0, -200, 500, 800], ItalicAngle: 0, Ascent: 800, Descent: -200, CapHeight: 700, StemV: 80 }));
  const kid = x.register(x.obj({ Type: "Font", Subtype: "CIDFontType2", BaseFont: "Ghost", CIDSystemInfo: { Registry: P.PDFString.of("Adobe"), Ordering: P.PDFString.of("Identity"), Supplement: 0 }, FontDescriptor: desc, DW: 500, W: WIDE, CIDToGIDMap: "Identity" }));
  return x.register(x.obj({ Type: "Font", Subtype: "Type0", BaseFont: "Ghost", Encoding: "Identity-H", DescendantFonts: [kid], ToUnicode: cmap }));
}
const SMALL = 7.6; // letters lower than this many dots are hard to read: with 9 the reader found 89 of 100 words, with 7 only 77
const PAPER = { a4: [595.28, 841.89], letter: [612, 792], legal: [612, 1008] }, SIDE = { small: 1500, normal: 2200, high: 3000 };
async function makePdf(list, o, progress) {
  const P = await L.lib(), N = P.PDFName.of, doc = await P.PDFDocument.create(), x = doc.context, w = o.ocr ? await ocr(o.langs, (p) => makePdf.tell?.(p)) : null; let ghost, words = 0, turned = 0; const slots = o.several ? together(list, o) : new Map();
  try {
    if (slots.size) list = list.flatMap((p) => (!p.lot ? [p] : list.find((q) => q.lot === p.lot) === p ? list.filter((q) => q.lot === p.lot) : []));
    for (const [i, pg] of list.entries()) {
      progress(i / list.length, `Page ${i + 1} of ${list.length}`); await tick(); await o.wake(pg); let c = develop(pg, SIDE[o.quality]), read = null;
      if (w) {
        makePdf.tell = (p) => progress((i + p) / list.length, `Page ${i + 1} of ${list.length}: reading the text`);
        const look = async (rot) => { const k = rot === pg.rot ? c : develop({ ...pg, rot }, SIDE[o.quality]), l = ocrWords((await w.recognize(k, {}, { blocks: true })).data).filter((t) => t.s.trim() && t.conf > 30), n = l.reduce((a, t) => a + t.s.length, 0); return { c: k, l, n, sure: l.reduce((a, t) => a + t.conf * t.s.length, 0) / (n || 1) }; };
        await offer(null, c, w); // asks when the writing is not that of the chosen language
        read = await look(pg.rot); if (read.n && read.sure < 65) for (const d of [1, 3, 2]) { const r = await look((pg.rot + d) % 4); if (r.sure > 70 && r.n * r.sure > read.n * read.sure) { read = r; turned++; break; } } c = read.c;
      }
      const W = c.width, H = c.height;
      const slot = slots.get(pg), size = PAPER[o.paper] || (slot && PAPER.a4), wide = !slot && W > H; let pw, ph; if (size) [pw, ph] = wide ? [size[1], size[0]] : size; else { const k = 841.89 / Math.max(W, H); pw = W * k; ph = H * k; }
      const mg = o.margin * 2.8346, k = slot ? Math.min(slot.w / W, slot.h / H) : Math.min((pw - 2 * mg) / W, (ph - 2 * mg) / H), X = slot ? slot.x + (slot.w - W * k) / 2 : (pw - W * k) / 2, Yb = slot ? ph - slot.y - (slot.h + H * k) / 2 : (ph - H * k) / 2, page = slot && slot.on.page ? slot.on.page : doc.addPage([pw, ph]); if (slot) slot.on.page = page;
      let im; if (pg.filter === "bw") { const d = c.getContext("2d").getImageData(0, 0, W, H).data, row = Math.ceil(W / 8), b = new Uint8Array(row * H); for (let y = 0; y < H; y++) for (let q = 0; q < W; q++) if (d[(y * W + q) * 4] > 127) b[y * row + (q >> 3)] |= 128 >> (q & 7); im = x.register(x.flateStream(b, { Type: "XObject", Subtype: "Image", Width: W, Height: H, ColorSpace: "DeviceGray", BitsPerComponent: 1 })); }
      else { im = await doc.embedJpg(await toBytes(c, "image/jpeg", { small: 0.6, normal: 0.78, high: 0.9 }[o.quality])); await im.embed(); im = im.ref; }
      const nm = page.node.newXObject("Scan", im); page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(W * k, 0, 0, H * k, X, Yb), P.drawObject(nm), P.popGraphicsState());
      if (w) {
        const f = page.node.newFontDictionary("Ghost", (ghost ||= ghostFont(doc, P))), num = (v) => P.PDFNumber.of(+v.toFixed(2)), op = (n, ...a) => P.PDFOperator.of(n, a), ops = [P.pushGraphicsState(), op("BT"), op("Tr", num(3))];
        words += read.l.length; for (const t of laidOut(read.l)) { const s = t.s, bl = t.base, run = Math.max(1, bl.x1 - bl.x0), y = bl.y0 + (((t.x0 + t.x1) / 2 - bl.x0) * (bl.y1 - bl.y0)) / run, z = Math.max(3, (t.line.y1 - t.line.y0) * 0.85 * k); const a = -Math.atan2(bl.y1 - bl.y0, run), tx = [...Array(s.length).keys()].map((q) => s.charCodeAt(q).toString(16).padStart(4, "0")).join("") + "0020"; ops.push(op("Tf", f, num(z)), op("Tz", num((((t.x1 - t.x0) * k) / (breadth(s) * 0.5 * z)) * 100)), op("Tm", num(Math.cos(a)), num(Math.sin(a)), num(-Math.sin(a)), num(Math.cos(a)), num(X + t.x0 * k), num(Yb + (H - y) * k)), op("Tj", P.PDFHexString.of(tx))); }
        page.pushOperators(...ops, op("ET"), P.popGraphicsState());
      }
    }
  } finally { w?.terminate(); makePdf.tell = null; }
  doc.setTitle(o.name); doc.setCreator("PDFBachat"); return { bytes: await savePdf(doc), words, turned, pages: doc.getPageCount() };
}
/** Papers that were cut from one photo stand together on a page, as large next to each other as they are. -> for each its place: {on: its page, x, y, w, h}, from the upper left */
function together(list, o) {
  const [W, H] = PAPER[o.paper] || PAPER.a4, mg = Math.max(o.margin, 8) * 2.8346, at = new Map();
  for (const lot of new Set(list.map((p) => p.lot).filter(Boolean))) { const l = list.filter((p) => p.lot === lot), r = pack(l.map((p) => { const w = p.thumb.width, h = p.thumb.height, k = longOf(p) / Math.max(w, h); return [w * k, h * k]; }), W - 2 * mg, H - 2 * mg, 14, l.map((p) => p.high || 0)), on = Array.from({ length: r.pages }, () => ({})); l.forEach((p, i) => { const s = r.at[i]; at.set(p, { on: on[s.page], x: s.x + mg, y: s.y + mg, w: s.w, h: s.h }); }); }
  return at;
}
/** The longer side of a cut paper in dots of its photo. */
function longOf(p) { if (!p.sheet) return p.long; const { w, h } = p.lot, q = p.quad.map(([x, y]) => [x * w, y * h]), l = (a, b) => Math.hypot(q[a][0] - q[b][0], q[a][1] - q[b][1]); return Math.max(l(0, 1), l(3, 2), l(0, 3), l(1, 2)); }

/* ---------- The page ---------- */
const MANY = { look: "Looking for the papers", found: "Papers seen", close: "Move closer", back: "Move back a little. All papers must show", none: "No papers seen. Use a darker table or tap the button." };
/** The corners around all papers in the picture of the camera. */
function spread(c) { const l = findSheets(c).list.flatMap((s) => s.pts); if (!l.length) return null; const x = l.map((p) => Math.min(1, Math.max(0, p[0]))), y = l.map((p) => Math.min(1, Math.max(0, p[1]))), a = Math.min(...x), b = Math.min(...y), z = Math.max(...x), d = Math.max(...y); return [[a, b], [z, b], [z, d], [a, d]]; }
const FILTERS = [["colour", "Clean colour"], ["grey", "Clean grey"], ["bw", "Black and white"], ["photo", "Original"]];
const scan = { mount(root) {
  let list = [], cur = null, cam = null, last = "colour", name = "scan", tm, redo = null, todo = [], row = false, book = "", busy = false; // book: is it an open book? "" not asked, "yes", "no". busy: photos are coming in. redo: the page the next photo replaces. todo: the ones after it. row: only those, then the camera closes
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), strip = el("ol.thumbs.scstrip"), ed = el("div", { hidden: true }), go = button("Make PDF", make, "", { disabled: true });
  const dz = dropzone({ accept: "image/*", multi: true, label: "Choose photos", onfiles: async (fs) => { busy = true; await job(m, null, async (p) => { const no = []; for (const [i, f] of fs.entries()) { p(i / fs.length, `Looking for the page in “${f.name}”`); await tick(); const from = new Blob([f.bytes], { type: f.type }), im = await loadImage(from).catch(() => null); if (!im) { no.push(`“${f.name}”`); continue; } if (!list.length) name = stem(f.name); const q = add(im, im.naturalWidth, im.naturalHeight, from); URL.revokeObjectURL(im.src); im.removeAttribute("src"); if (q.aside) { await upend(q); if (q === cur) edit(); } } if (no.length) throw new UserError(`This browser cannot read ${no.join(", ")}.${fs.length > no.length ? " The other photos were added." : ""}`); }).finally(() => { busy = false; draw(); if (waiting().includes(cur)) edit(); }); } });
  /* Taking the picture by itself: autoshot.js decides, this part shows it. */
  const PK = "pb-scan", pref = (() => { try { return JSON.parse(localStorage.getItem(PK)) || {}; } catch { return {}; } })(), rightFirst = () => pref.right ?? /^(ara|fas|heb|urd|pus|snd|uig|yid|syr|div|kur|ckb)/.test(langStart()), save = () => { try { localStorage.setItem(PK, JSON.stringify(pref)); } catch {} };
  const eye = watcher((c) => (pref.many ? spread(c) : findSheet(c))), calmer = matchMedia("(prefers-reduced-motion: reduce)"), auto = el("input", { type: "checkbox", checked: !!pref.auto, onchange: () => { pref.auto = auto.checked; save(); sound(); mode(); look(); if (auto.checked && cam) toTop(); } }), said = el("p.scsay", { role: "status" }), num = el("b.scnum", { hidden: true, "aria-hidden": "true" }), corner = el("button.sclast", { type: "button", hidden: true, onclick: peek });
  let newest = null, taken = 0, fill = 0, saidAt = 0, stillAt = -1e9, ac = null; // newest: the page that was photographed last. taken: pages this camera took by itself
  const video = el("video", { playsinline: true, muted: true, autoplay: true }), mask = svg("polygon"), over = svg("svg"); over.append(mask); const under = svg("polyline"), line = svg("polyline"); under.setAttribute("class", "u"); line.setAttribute("class", "f"); over.append(under, line); over.setAttribute("preserveAspectRatio", "none"); over.setAttribute("viewBox", "0 0 1 1");
  const cams = el("select", { "aria-label": "Camera", hidden: true, onchange: () => openCam(cams.value) }), cnote = el("p.small", { role: "status" }), snap = button("Take photo", () => shoot(), ""), ask = el("div", { role: "status" }), camBox = el("div.sccam", { hidden: true }, el("div.scview", {}, video, over, num, said, corner), cnote, el("label.scauto", {}, auto, el("span", {}, "Take by itself", el("small", {}, "Only while this camera is open. The button always works too."))), ask, el("p.acts", {}, snap, cams, button("Close camera", () => { closeCam(); sum(); }, ".ghost")));
  const aim = svg("svg"), kind = choice("What lies there", [["page", "Page"], ["book", "Book"], ["many", "Several papers"]], pref.many ? "many" : pref.book ? "book" : "page", (v) => { pref.book = v === "book"; pref.many = v === "many"; save(); guide(); if (cam) { eye.reset(performance.now()); look(); } }); for (const k of ["fo-mid fo-u", "fo-mid"]) { const l = svg("line"); l.setAttribute("class", k); for (const [a, v] of [["x1", 0.5], ["x2", 0.5], ["y1", 0.03], ["y2", 0.97]]) l.setAttribute(a, v); aim.append(l); } aim.setAttribute("viewBox", "0 0 1 1"); aim.setAttribute("preserveAspectRatio", "none"); aim.setAttribute("aria-hidden", "true"); over.after(aim); video.addEventListener("resize", guide);
  camBox.querySelector(".scauto").before(el("div.fo-kind", {}, kind.box));
  function guide() { aim.style.display = pref.book ? "" : "none"; } guide();
  const camBtn = button("Use the camera", () => { if (auto.checked) sound(); openCam(); }, ".ghost"); over.onclick = () => { if (auto.checked) document.activeElement?.blur(); };
  const f = fields([{ id: "paper", label: "Page size", type: "select", options: [["a4", "A4"], ["fit", "Shape of the scan"], ["letter", "US Letter"], ["legal", "US Legal"]] }, { id: "margin", label: "Margin", type: "range", min: 0, max: 25, def: 0, unit: " mm" }, { id: "quality", label: "Quality", type: "select", def: "normal", options: [["small", "Smaller file"], ["normal", "Normal"], ["high", "Sharper, larger file"]] }, { id: "ocr", label: "Make the text searchable (OCR)", type: "check", hint: "Reads the words on this device and puts them behind the picture. Pages that lie sideways are turned upright. Takes a few seconds a page." }, { id: "langs", label: "Language on the paper", type: "select", def: langStart(), options: langOptions(), show: (o) => o.ocr }]);
  const manyBox = el("div", { tabIndex: -1 }), onPage = choice("Papers cut from a photo", [["many", "Several on a page"], ["one", "One on each page"]], "many", () => (res.hidden = true)), layBox = el("div.rct-how", { hidden: true }, el("b.small", {}, "Papers cut from a photo"), onPage.box), pics = button("Save as pictures", savePics, ".ghost", { hidden: true }), claim = button("Make a claim", toClaim, ".ghost", { hidden: true }), bookBox = el("div", { role: "status", tabIndex: -1 }), doubt = el("div", { role: "status" }), other = el("input.vh", { type: "file", accept: "image/*", tabIndex: -1, "aria-hidden": "true", onchange: () => { const fl = other.files[0], p = other.for; other.value = ""; if (fl && list.includes(p)) job(m, null, async () => { const im = await loadImage(fl); swap(p, im, im.naturalWidth, im.naturalHeight, fl); }); } });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Photos of the paper"), dz.box, el("p.acts", {}, camBtn), camBox), el("section.step", {}, el("h2", {}, "2. Pages"), el("p.small.scnone", {}, "Lay the paper flat on a darker surface, with all four corners in view."), manyBox, bookBox, doubt, strip, ed, other), el("section.step", {}, el("h2", {}, "3. PDF"), layBox, f.box, el("p.acts", {}, pics, claim)), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  function svg(t) { return document.createElementNS("http://www.w3.org/2000/svg", t); }
  function read(im, w, h, from) { const k = Math.min(1, 3200 / Math.max(w, h)), src = canvasOf(im, w * k, h * k), q = findSheet(src), p = { src, from: { b: from || null }, quad: q || FULL, found: !!q, rot: 0, kept: false, shot: false, fold: null, one: false, aside: false, many: null, sheet: null }; check(p); seek(p); several(p); if (!from) src.toBlob((b) => (p.from.b = b), "image/jpeg", 0.95); used(p); return p; }
  function add(im, w, h, from) { const p = { id: uid(), filter: last, ...read(im, w, h, from) }; list.push(p); follow(p); thumb(p); rest(); pick(p); return p; }
  /** A new photo in the place of an old one. In the place of a page of a book it replaces both. */
  function swap(p, im, w, h, from) {
    const at = list.indexOf(p), B = p.book, was = B ? pairOf(p) : [p], old = { ...p }, n = nameOf(p); if (p.src) held.add(p.src); for (const q of was) if (q !== p) list.splice(list.indexOf(q), 1); p.book = null; p.tilt = 0; if (p.sheet) { p.long = longOf(p); p.sheet.pages = p.sheet.pages.filter((q) => q !== p); } Object.assign(p, read(im, w, h, from)); if (p.lot) p.high = highOf(p); if (B) split(p); else follow(p); if (p.aside) upend(p).then(() => p === cur && edit()); thumb(p); if (p.book) pairOf(p).forEach(thumb); rest(); pick(p);
    toast(`${n} replaced.`, { label: "Undo", run: () => { if (!list.includes(p)) return; const now = pairOf(p), i = Math.min(...now.map((q) => list.indexOf(q))); for (const q of now) list.splice(list.indexOf(q), 1); Object.assign(p, old); if (p.sheet) p.sheet.pages.push(p); if (B) B.sides[p.side] = p; list.splice(i, 0, ...was); pick(p); } });
  }

  /* An open book: one photo that gives two pages. Both are pages like all others and share their photo and what is known of the book: B = {pts, close, sides, guess, moved, was}. */
  /* Several papers: one photo that gives a page for each. They share their photo and G = {pages, photo: the page it was before, w, h}. Nothing is cut before the answer. */
  let asked = null; const kin = (p) => (p.book ? p.book.sides : p.sheet ? [...p.sheet.pages, p.sheet.photo] : [p]), photoOf = (p) => p.book || p.sheet || p, waiting = () => list.filter((p) => p.many?.ask && !p.book && !p.sheet), sheets = () => [...new Set(list.map((p) => p.sheet).filter(Boolean))];
  function several(p) { if (byBook()) return; try { p.many = findSheets(p.src, rightFirst()); } catch { return; } if (cam && pref.many) p.many.ask = true; if (p.many.ask) { p.many.fold = p.fold; p.fold = null; p.aside = false; } }
  /** Opens the photo with its frames, also when the page was not sure or found none. */
  async function mark(p) { await wake(p); p.many ||= { list: [] }; if (!p.many.ask) { p.many.ask = true; p.many.fold = p.fold; p.fold = null; } p.many.first = true; draw(); edit(); manyBox.focus({ preventScroll: true }); }
  /** The question and its answers, both on the screen: as much of it as fits, from its top. */
  function inView(n) { if (!n?.isConnected) return; const r = n.getBoundingClientRect(), e = 12, by = r.height > innerHeight - e * 2 || r.top < e ? r.top - e : Math.max(0, r.bottom + e - innerHeight); if (Math.abs(by) > 2) scrollBy({ top: by, behavior: calmer.matches ? "auto" : "smooth" }); }
  function drawMany() {
    const w = busy ? [] : waiting(), p = w.find((q) => q.many.first) || w[0]; layBox.hidden = pics.hidden = claim.hidden = !list.some((q) => q.lot); pics.textContent = `Save as ${plural(list.length, "picture")}`; if (busy && asked) return;
    if (!p) { asked = null; return put(manyBox, sumMany()); } if (!p.src) return void wake(p).then(draw); if (asked?.p === p && asked.many === p.many && manyBox.contains(asked.node)) return;
    const photos = [...new Set(list.map(photoOf))], n = photos.indexOf(p) + 1; asked = { p, many: p.many, node: sheetsAsk(p.src, { list: p.many.list, more: p.many.more, rtl: rightFirst(), before: photos.length > 1 ? `Photo ${n} of ${photos.length}.` : "", make: (quad) => develop({ src: p.src, quad, rot: 0, filter: p.filter }, 220), yes: (l) => cutUp(p, l), no: () => { p.many.ask = p.many.first = false; if (p.many.fold) p.fold = p.many.fold; draw(); edit(); manyBox.focus({ preventScroll: true }); }, change: (l) => { p.many.list = l; } }) }; put(manyBox, asked.node); if (!cam) requestAnimationFrame(() => inView(asked?.node));
  }
  async function cutUp(p, l) {
    const at = list.indexOf(p), G = { pages: [], photo: p, w: p.src.width, h: p.src.height }; p.many.ask = p.many.first = false; busy = true;
    G.pages = l.map((s) => ({ id: uid(), src: p.src, from: p.from, filter: p.filter, quad: s.pts.map((q) => [...q]), first: s.pts, found: true, rot: 0, kept: false, shot: p.shot, fold: null, one: true, aside: false, many: null, sheet: G, lot: G }));
    await job(m, null, async (go) => { for (const [i, q] of G.pages.entries()) { go(i / l.length, `Cutting out paper ${i + 1} of ${l.length}`); await tick(); check(q); thumb(q); } }); busy = false; asked = null; if (!list.includes(p)) return draw(); for (const q of G.pages) if (!q.thumb) { check(q); thumb(q); } list.splice(at, 1, ...G.pages); pick(G.pages[0]); manyBox.focus({ preventScroll: true }); upright(G);
  }
  /** Papers on a table lie in all directions. Those whose writing shows it are turned, the others stay as they lie. */
  async function upright(G) {
    G.turned = 0; const todo = [...G.pages]; let R; try { const { wayOf, readers } = await import("./upright.js"); R = readers(8000); const t0 = performance.now(); for (const [i, q] of todo.entries()) { if (!root.isConnected || !list.includes(q) || q.sheet !== G || q.touched) continue; G.now = `Checking which way up they lie: ${i + 1} of ${todo.length}`; tellMany(); await tick(); await wake(q); const c = develop({ ...q, rot: 0, filter: "photo" }, 1100), r = await wayOf({ src: c.toDataURL("image/jpeg", 0.9) }, performance.now() - t0 < 60000 ? R.get : undefined).catch(() => null); c.width = c.height = 0; if (r?.by && !q.touched && list.includes(q) && q.sheet === G) { q.rot = r.by / 90; G.turned++; await wake(q); thumb(q); const h = res.hidden; draw(); res.hidden = h && res.hidden; if (q === cur) edit(); } rest(); } } catch {} finally { R?.end(); } G.now = ""; tellMany();
  }
  const highOf = (p) => { const r = p.seen; if (!r || r.words < 8) return 0; const q = p.quad, w = p.src.width, h = p.src.height, x = q.map((a) => a[0] * w), y = q.map((a) => a[1] * h); return r.tall / Math.min(1, 1500 / Math.max(Math.max(...x) - Math.min(...x), Math.max(...y) - Math.min(...y))); };
  const count = (l) => l.map((p) => list.indexOf(p) + 1).sort((a, b) => a - b).join(", ").replace(/, (\d+)$/, " and $1"), nowMany = el("span", { role: "status" });
  function tellMany() { const g = sheets(), now = g.find((G) => G.now)?.now, n = g.reduce((s, G) => s + (G.turned || 0), 0), t = now ? ` ${now}.` : n ? ` ${n === 1 ? "One was" : `${n} were`} turned upright. Look if that is right.` : ""; if (nowMany.textContent !== t) nowMany.textContent = t; }
  /** After the cut: what came out of the photo, and what to look at. */
  function sumMany() {
    const g = sheets(); if (!g.length) return null; const l = list.filter((p) => p.sheet), faint = l.filter((p) => p.high && p.high < SMALL && !p.kept), over = l.filter((p) => p.quad.some(([x, y]) => x < 0.004 || y < 0.004 || x > 0.996 || y > 0.996)); tellMany();
    return el("div.rct-sum", {}, el("p", {}, el("b", {}, `${g.length > 1 ? `${g.length} photos` : "The photo"} gave ${plural(l.length, "page")}.`), " Check that every paper is there.", over.length > 0 && ` ${count(over)} ${over.length > 1 ? "go" : "goes"} over the edge of the photo.`, nowMany), faint.length > 0 && el("p", {}, `The writing on ${count(faint)} is small. Take ${faint.length > 1 ? "these" : "it"} closer, if somebody has to read ${faint.length > 1 ? "them" : "it"}.`), faint.length > 0 && button(`Take ${count(faint.slice(0, 1))} again`, () => again(faint[0], canCam ? faint.slice(1) : [], true)), g.length === 1 && button("Back to the photo", () => backTo(g[0])));
  }
  /** The photo as it was, with its frames as they are now. Pages that were left out come back as frames too. */
  async function backTo(G) { const l = list.filter((p) => p.sheet === G), at = list.indexOf(l[0]), p = G.photo; await wake(l[0]); p.src = l[0].src; p.filter = l[0].filter; p.many = { list: G.pages.map((q) => ({ pts: q.quad })), ask: true, fold: p.many?.fold, first: true }; for (const q of l) list.splice(list.indexOf(q), 1); list.splice(at, 0, p); thumb(p); asked = null; res.hidden = true; pick(p); manyBox.focus({ preventScroll: true }); }
  /** Each page as a picture, in the look that was chosen. */
  async function pictures(p) { const o = []; for (const [i, q] of [...list].entries()) { p(i / list.length, `Picture ${i + 1} of ${list.length}`); await tick(); rest(); await wake(q); const c = develop(q, 3000); o.push(out(`Receipt ${i + 1}.jpg`, await toBytes(c, "image/jpeg", 0.9), { note: `${c.width} × ${c.height} pixels` })); c.width = c.height = 0; } return o; }
  const unanswered = () => { const n = waiting().length; return n ? ` ${n === 1 ? "One photo still waits" : `${n} photos still wait`} for your answer in step 2 and ${n === 1 ? "is" : "are"} kept as one page${n === 1 ? "" : " each"}.` : ""; };
  async function savePics() { await job(m, pics, async (p) => { closeCam(); const o = await pictures(p); results(res, o, { zip: "Receipts", note: `${plural(o.length, "picture")}. Check that every paper is there.${unanswered()}` }); }); }
  async function toClaim() { await job(m, claim, async (p) => { closeCam(); const o = await pictures(p); await handTo(BASE() + "expense-claim/", o); }); }

  const tools = { flat: null, find: findSheet }, byBook = () => !!cam && !!pref.book, pairOf = (p) => (p.book ? list.filter((q) => q.book === p.book) : [p]), books = () => [...new Set(list.map((p) => p.book).filter(Boolean))];
  const nameOf = (p, small) => { const l = pairOf(p).map((q) => list.indexOf(q) + 1).sort((a, b) => a - b); return `${small ? "page" : "Page"} ${l.join(" and ")}`; };
  function seek(p, manual) { try { tools.flat = (quad, size) => develop({ src: p.src, quad, rot: 0, filter: "photo", book: true }, size); p.fold = findBook(p.src, p.quad, p.rot, p.found && (p.quad !== FULL), tools); p.aside = p.fold.aside && !manual; } catch { p.fold = null; } return p.fold; }
  const sure = (p) => p.fold?.sure >= 0.5 && !p.one && !p.book, unclear = (p) => (p.book ? p.book.guess : p.fold?.wide && !p.one);
  /** The book lies on its side in the photo: is it upside down now? Told by the letters, or by reading a line, on this device. */
  async function upend(p) { p.aside = false; const f = p.fold, q = [f.pts[0], f.pts[1], f.pts[4], f.pts[5]]; let R; try { const { wayOf, readers } = await import("./upright.js"), c = develop({ src: p.src, quad: q, rot: 0, filter: "photo", book: true }, 1100), r = await wayOf({ src: c.toDataURL("image/jpeg", 0.9) }, (R = readers()).get); c.width = c.height = 0; if (r?.by !== 180) return; } catch { return; } finally { R?.end(); } f.pts = around(f.pts); if (p.book && !p.book.moved) { p.book.pts = f.pts; pairOf(p).forEach((s) => (s.quad = null)); lay(p.book); p.book.sides.forEach(thumb); draw(); } }
  /** After the first yes the others follow by themselves. With the camera set to a book each photo is one, unless it shows a single page. */
  function follow(p) { if (byBook()) { if (sure(p)) split(p); else if (p.fold?.wide || p.quad === FULL) { split(p, 0.5); p.book.guess = true; } } else if (book === "yes" && sure(p)) split(p); }
  /** One photo becomes two pages in the list. at: where the line is, across the photo, when no fold was found. */
  function split(p, at) {
    const pts = p.fold?.sure >= 0.5 ? p.fold.pts : at != null || !p.fold?.pts ? cutAt(p.quad, p.rot, at) : p.fold.pts, B = { pts, close: !!pref.close, was: { quad: p.quad, rot: p.rot }, guess: !(p.fold?.sure >= 0.5) }, first = rightFirst() ? 1 : 0;
    const a = Object.assign(p, { book: B, side: first, rot: 0, one: false }), b = { ...p, id: uid(), side: 1 - first }; B.sides = first ? [b, a] : [a, b]; list.splice(list.indexOf(p) + 1, 0, b); lay(B); thumb(a); thumb(b);
  }
  /** Gives both pages their corners, and turns each one level by itself. quick: while the line still moves. */
  function lay(B, quick) { const w = B.sides[0].src.width, h = B.sides[0].src.height; B.sides.forEach((s, i) => { s.quad = sideOf(B.pts, i, w, h, B.close); if (quick) return; s.tilt = 0; s.bent = null; try { const c = develop({ ...s, filter: "photo" }, 1200); s.tilt = levelOf(c, i); c.width = c.height = 0; } catch {} check(s); }); }
  /** Back to one page. */
  function join(p) { const B = p.book, l = pairOf(p), i = Math.min(...l.map((q) => list.indexOf(q))); for (const q of l) list.splice(list.indexOf(q), 1); Object.assign(p, B.was, { book: null, side: 0, tilt: 0, one: true }); list.splice(i, 0, p); check(p); thumb(p); return p; }
  async function each(l, text, fn) { busy = true; await job(m, null, async (p) => { for (const [i, q] of l.entries()) { p(i / l.length, text(i + 1)); await tick(); await wake(q); fn(q); rest(); } }); busy = false; if (cur && !list.includes(cur)) cur = list[0] || null; pick(cur); }
  async function answer(yes) { book = yes ? "yes" : "no"; if (yes) { const l = list.filter(sure); await each(l, (n) => `Photo ${n} of ${l.length}: cutting at the fold`, (q) => split(q)); } else draw(); bookBox.focus({ preventScroll: true }); }
  /** What is asked or said about books, above the pages. */
  function drawBook() {
    const l = busy || waiting().length ? [] : list.filter(sure), B = books(), photos = new Set(list.map(photoOf)).size, dim = B.length && !busy ? list.filter((p, i) => unclear(p) && (!p.book || list.findIndex((q) => q.book === p.book) === i)) : [];
    if (l.length && !book) { const p = l[0]; if (!p.src) return wake(p).then(draw); return put(bookBox, foldAsk(foldPicture(p.src, p.fold.pts), photos < 2 ? "This looks like an open book. Two pages?" : `${l.length > 1 ? `${l.length} of ${photos} photos look` : `One of ${photos} photos looks`} like an open book. Two pages${l.length > 1 ? " each" : ""}?`, l.length > 1 && "Your answer counts for all of them.", button("Yes, cut", () => answer(true), ""), button("No, one page", () => answer(false), ".ghost"))); }
    if (!B.length) return put(bookBox);
    const pages = list.filter((p) => p.book).length, order = choice("Order of the pages", [["l", "Left page first"], ["r", "Right page first"]], rightFirst() ? "r" : "l", (v) => { pref.right = v === "r"; save(); for (const b of B) { const [x, y] = b.sides.map((s) => list.indexOf(s)); if (x >= 0 && y >= 0 && Math.abs(x - y) === 1 && x < y === pref.right) [list[x], list[y]] = [list[y], list[x]]; } draw(); edit(); });
    put(bookBox, el("div.fo-sum", {}, el("p", {}, `${plural(B.length, "photo")} cut into ${plural(pages, "page")}.` + (dim.length ? ` ${dim.length} ${dim.length > 1 ? "are" : "is"} not clear.` : "")), dim.length > 0 && button(dim.length > 1 ? "Look at them" : "Look at it", () => { const p = dim[(dim.findIndex((q) => (q.book || q) === (cur?.book || cur)) + 1) % dim.length]; pick(p); ed.scrollIntoView({ block: "start", behavior: calmer.matches ? "auto" : "smooth" }); }), order.box));
  }

  /* Many photos do not fit in the memory of a phone. With more than six, only the last few are kept open; the others are opened from their file when they are needed. */
  const held = new WeakSet(), fresh = [], openings = new Map(); function used(p) { const i = fresh.findIndex((x) => x === p.src); if (i >= 0) fresh.splice(i, 1); fresh.push(p.src); }
  function rest() { if (new Set(list.map(photoOf)).size < 7) return; const keep = new Set(fresh.slice(-4)); if (cur?.src) keep.add(cur.src); for (const s of new Set(list.filter((p) => p.src && p.from.b && !keep.has(p.src)).map((p) => p.src))) { for (const p of new Set(list.flatMap(kin))) if (p.src === s) p.src = null; if (!held.has(s)) s.width = s.height = 0; const i = fresh.indexOf(s); if (i >= 0) fresh.splice(i, 1); } }
  async function wake(p) { if (!p.src) { const f = p.from; if (!openings.has(f)) openings.set(f, loadImage(f.b).then((im) => { URL.revokeObjectURL(im.src); const w = im.naturalWidth, h = im.naturalHeight, k = Math.min(1, 3200 / Math.max(w, h)); const c = canvasOf(im, w * k, h * k); im.removeAttribute("src"); return c; }).finally(() => setTimeout(() => openings.delete(f)))); const s = await openings.get(f); for (const q of kin(p)) q.src ||= s; } used(p); return p; }
  /* Blurred, dark or shiny photos: said once, never in the way. */
  function check(p) { if (p.src) try { p.seen = checkPhoto(p.src, p.quad); p.why = p.seen.why; if (p.sheet) { p.high = highOf(p); if (p.high && p.high < SMALL && p.why === "blurred") p.why = ""; } } catch { p.seen = null; p.why = ""; } }
  const tip = (p) => (p.sheet && p.why === "blurred" ? "Take this paper by itself, from closer." : tipFor(p.why)), bad = (p) => p.why && !p.kept, looks = (p) => `Page ${list.indexOf(p) + 1} ${LOOKS[p.why][1]}.`, canCam = !!navigator.mediaDevices?.getUserMedia;
  function keep(p, back) { p.kept = true; if (redo === p) redo = null; const r = res.hidden; draw(); res.hidden = r; if (p === cur) warn(); askCam(); (back || strip.children[list.indexOf(p)]?.querySelector("button"))?.focus(); }
  async function again(p, more = [], only = false) { if (p === newest) eye.forget(); if (!cam) { if (auto.checked) sound(); await openCam(); } redo = p; todo = more; row = only; if (!cam) { redo = null; todo = []; row = false; if (list.includes(p)) other.for = p, other.click(); return; } askCam(); snap.focus(); }
  function askCam(p) {
    if (redo && !list.includes(redo)) redo = null; const n = list.indexOf(redo) + 1; snap.textContent = redo ? `Take ${nameOf(redo, true)} again` : "Take photo";
    ask.replaceChildren(...(redo ? [photoNote(`The next photo replaces ${nameOf(redo, true)}.`, tip(redo), button("Do not replace it", () => { redo = todo.shift() || null; if (row && !redo) return closeCam(); askCam(); snap.focus(); }))] : p && bad(p) ? [photoNote(looks(p), "", button("Take again", () => again(p), ".small"), button("Keep it", () => keep(p, snap)))] : []));
  }
  function thumb(p) { if (!p.src) return; try { p.thumb = develop(p, 300); } catch { p.thumb = canvasOf(p.src, 60, 80); } if (p === newest) small(); }
  async function openCam(id) {
    closeCam(); if (!navigator.mediaDevices?.getUserMedia) return toast("This browser gives no access to a camera here. Take photos with the camera app and choose them instead.");
    try { const got = await navigator.mediaDevices.getUserMedia({ audio: false, video: { ...(id ? { deviceId: { exact: id } } : { facingMode: { ideal: "environment" } }), width: { ideal: 3840 }, height: { ideal: 2160 } } }); cam?.getTracks().forEach((t) => t.stop()); cam = got; } catch (e) { return toast(e.name === "NotAllowedError" ? "This site may not use the camera yet. Give permission from the address bar and try again." : e.name === "NotFoundError" ? "This device has no camera we can use." : "The camera could not be started. Another app may be using it."); }
    video.srcObject = cam; camBox.hidden = false; camBtn.hidden = true; await video.play().catch(() => {}); toTop();
    const l = (await navigator.mediaDevices.enumerateDevices()).filter((d) => d.kind === "videoinput"), on = cam.getVideoTracks()[0].getSettings().deviceId; cams.hidden = l.length < 2; cams.replaceChildren(...l.map((d, i) => el("option", { value: d.deviceId, selected: d.deviceId === on }, d.label || `Camera ${i + 1}`)));
    eye.reset(performance.now()); mode(); askCam(); look();
  }
  /** The picture at the top of the screen, so that the switch and the buttons under it can be seen too. */
  function toTop() { video.parentElement.scrollIntoView({ block: "start", behavior: calmer.matches ? "auto" : "smooth" }); }
  function look() { clearTimeout(tm); if (!cam) return; if (!root.isConnected) return closeCam(); if (auto.checked) return watch(); if (video.videoWidth) { const s = canvasOf(video, 400, (400 * video.videoHeight) / video.videoWidth), q = pref.many ? spread(s) : findSheet(s); mask.setAttribute("points", q ? q.map((p) => p.join(",")).join(" ") : ""); cnote.textContent = pref.many ? (q ? "Papers seen. Hold still and take the photo." : "No papers seen yet. You can still take the photo and mark them yourself.") : pref.book ? "Put the fold on the line and take the photo." : q ? "Page found. Hold still and take the photo." : "No page edges seen yet. You can still take the photo and set the corners yourself."; } tm = setTimeout(look, 450); }
  function shoot() {
    if (!video.videoWidth) return; const c = canvasOf(video, video.videoWidth, video.videoHeight), by = auto.checked; if (by) eye.taken(c, performance.now()); let p;
    if (redo && list.includes(redo)) { p = redo; do redo = todo.shift() || null; while (redo && !list.includes(redo)); swap(p, c, c.width, c.height); p.shot = true; warn(); askCam(p); if (row && !redo) { closeCam(); taken = 0; if (list.some(bad)) doubt.scrollIntoView({ block: "center" }); } }
    else { p = add(c, c.width, c.height); p.shot = true; if (p.aside) upend(p).then(() => p === cur && edit()); warn(); askCam(p); if (!p.why && !by) toast(`${nameOf(p)} taken.`); }
    newest = p; small(); if (by && cam) shown(p); return p;
  }
  function watch() {
    const t = performance.now(); let wait = 250;
    if (video.videoWidth) {
      const why = idle();
      if (why != null) { eye.reset(t); trace(); tell(why); snap.classList.remove("scring"); } else {
        if (newest && !list.includes(newest)) { newest = null; eye.forget(); small(); }
        const r = eye.look(video, t); if (r.say === "still") stillAt = t; else if (t - stillAt < 2000 && /^(look|found)$/.test(r.say)) r.say = "still"; trace(r.quad, r.hold, t); snap.classList.toggle("scring", r.lost);
        if (r.shoot) { taken++; click(); const p = shoot(); if (p) p.auto = true; if (p && !pref.seen) { pref.seen = true; save(); } if (!cam) return; draw(); }
        else tell(r.say === "again" ? `This looks like ${nameOf(newest, true)} again. Change the page or tap the button.` : r.say === "next" && redo ? `Now ${nameOf(redo, true)}` : pref.book && /look|found/.test(r.say) ? "Put the fold on the line" : pref.many && MANY[r.say] ? MANY[r.say] : r.say === "hold" && !calmer.matches ? SAY.still : !pref.seen && /look|found/.test(r.say) ? SAY.start : SAY[r.say], r.say === "hold");
        wait = r.say === "next" ? 250 : Math.max(120, Math.min(600, (performance.now() - t) * 3)); // never more than a quarter of the time
      }
    }
    clearTimeout(tm); tm = setTimeout(look, wait);
  }
  /** Why nothing is taken just now, or null. The camera has to be in view, and nobody busy with a page. */
  function idle() { if (document.hidden || document.querySelector("dialog[open]")) return ""; const b = video.getBoundingClientRect(); if (Math.min(b.bottom, innerHeight) - Math.max(b.top, 0) < b.height / 2) return ""; return manyBox.contains(document.activeElement) || ed.contains(document.activeElement) || strip.contains(document.activeElement) ? "Paused while you work on a page. Tap the picture to go on." : null; }
  function tell(t, now) { if (said.textContent === t || (!now && performance.now() - saidAt < 700)) return; said.textContent = t; saidAt = performance.now(); }
  function trace(q, hold = 0, at = 0) {
    cancelAnimationFrame(fill); mask.setAttribute("points", q ? q.map((p) => p.join(",")).join(" ") : ""); const part = (f) => { const o = q ? [q[0]] : []; f *= 4; for (let i = 0; q && i < 4 && f > 0; i++, f--) { const a = q[i], b = q[(i + 1) % 4], k = Math.min(1, f); o.push([a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]); } const s = o.length > 1 ? o.map((p) => p.join(",")).join(" ") : ""; under.setAttribute("points", s); line.setAttribute("points", s); };
    if (!hold || calmer.matches) return part(0); const step = () => { const f = Math.min(1, hold + (performance.now() - at) / 1000); part(f); if (f < 1) fill = requestAnimationFrame(step); }; step();
  }
  function mode() { const on = auto.checked; camBox.classList.toggle("by", on); cnote.hidden = on; said.hidden = !on; said.textContent = ""; num.hidden = true; snap.classList.remove("scring"); trace(); eye.reset(performance.now()); small(); }
  function shown(p) { num.textContent = nameOf(p); num.hidden = false; num.classList.remove("pop"); void num.offsetWidth; num.classList.add("pop"); trace(); said.textContent = `${nameOf(p)} taken. ` + (redo ? `Now ${nameOf(redo, true)}` : SAY.next); saidAt = performance.now() + 900; }
  function small() { const n = list.indexOf(newest) + 1; corner.hidden = !n || !auto.checked; if (n) { corner.setAttribute("aria-label", `Look at ${nameOf(newest, true)} or take ${newest.book ? "them" : "it"} again`); corner.replaceChildren(canvasOf(newest.thumb, newest.thumb.width, newest.thumb.height)); } }
  async function peek() { const p = await wake(newest), l = pairOf(p).map((q) => { const c = develop(q, 1100); c.setAttribute("role", "img"); c.setAttribute("aria-label", "The page as it was taken"); return c; }); if (await dialog(nameOf(p), el("div.scpeek" + (l.length > 1 ? ".fo-two" : ""), {}, ...l), [{ label: "Take again", value: () => true }, { label: "Close", ghost: true }])) again(p); }
  /** After the last page: what was taken, and what to look at. */
  function sum() { if (!taken) return; taken = 0; if (list.some(bad)) doubt.scrollIntoView({ block: "center" }); else toast(`${plural(list.length, "page")}. Have a look below before you make the PDF.`); }
  function sound() { try { ac ||= new AudioContext(); ac.resume(); } catch { ac = null; } }
  function click() { navigator.vibrate?.(60); if (ac?.state !== "running") return; const n = Math.round(ac.sampleRate * 0.03), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0), s = ac.createBufferSource(); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * 0.35 * Math.exp(-i / (n / 6)); s.buffer = b; s.connect(ac.destination); s.start(); }
  function closeCam() { clearTimeout(tm); cam?.getTracks().forEach((t) => t.stop()); cam = null; video.srcObject = null; camBox.hidden = true; camBtn.hidden = false; redo = null; todo = []; row = false; trace(); snap.classList.remove("scring"); askCam(); if (list.length) barDown(true); }
  addEventListener("pagehide", closeCam);
  let warn = () => {};
  function pick(p) { cur = p; draw(); if (!p || p.src) { if (p) used(p); return edit(); } wake(p).then(() => { rest(); if (p === cur) edit(); }); }
  const shift = (p, d) => { if (pairOf(p).length > 1) return shiftBook(p, d); const i = list.indexOf(p), j = i + d; if (j < 0 || j >= list.length) return; list.splice(i, 1); list.splice(j, 0, p); draw(); edit(); };
  /** Both pages of a book move together, past a whole book if there is one. */
  function shiftBook(p, d) { const l = pairOf(p).sort((a, b) => list.indexOf(a) - list.indexOf(b)), i = list.indexOf(l[0]), j = d < 0 ? i - 1 : list.indexOf(l[l.length - 1]) + 1, o = list[j]; if (!o) return; const near = pairOf(o); for (const q of l) list.splice(list.indexOf(q), 1); const at = near.map((q) => list.indexOf(q)); list.splice(d < 0 ? Math.min(...at) : Math.max(...at) + 1, 0, ...l); draw(); edit(); }
  function draw() {
    go.disabled = !list.length || busy; if (list.length && !cam) barDown(true); res.hidden = true; if (!list.length && !busy) book = ""; root.querySelector(".scnone").hidden = !!list.length; const l = list.filter(bad); drawMany(); drawBook();
    doubt.replaceChildren(...(l.length ? [photoNote(list.some((p) => p.auto) ? `${plural(list.length, "page")}. ${l.length} ${l.length > 1 ? "look" : "looks"} unclear: ${l.map((p) => list.indexOf(p) + 1).join(", ").replace(/, (\d+)$/, " and $1")}.` : `${l.length} of ${plural(list.length, "page")} may be hard to read.`, "", canCam && list.some((p) => p.auto) && button(l.length > 1 ? "Take only those again" : "Take it again", () => again(l[0], l.slice(1), true)), button(l.length > 1 ? "Show them" : "Show it", () => { pick(l[(l.indexOf(cur) + 1) % l.length]); ed.querySelector(".schint").scrollIntoView({ block: "center" }); ed.querySelector(".shp-a button")?.focus({ preventScroll: true }); }))] : []));
    strip.replaceChildren(...list.map((p, i) => { const li = el("li" + (p === cur ? ".on" : ""), { draggable: true }, el("button", { type: "button", "aria-label": `Edit page ${i + 1}` + (bad(p) ? `, ${LOOKS[p.why][1]}` : ""), "aria-current": String(p === cur), onclick: () => { if (waiting().includes(p)) { for (const q of waiting()) q.many.first = q === p; pick(p); return inView(asked?.node); } pick(p); if (ed.getBoundingClientRect().top > innerHeight * 0.6) ed.scrollIntoView({ block: "start", behavior: calmer.matches ? "auto" : "smooth" }); } }, el("span.pg", {}, p.thumb), el("small", {}, `Page ${i + 1}`), bad(p) && photoLabel(p.why))); li.ondragstart = (e) => e.dataTransfer.setData("text/x-i", String(i)); li.ondragover = (e) => { e.preventDefault(); li.classList.add("to"); }; li.ondragleave = () => li.classList.remove("to"); li.ondrop = (e) => { const a = e.dataTransfer.getData("text/x-i"); if (a === "") return; e.preventDefault(); e.stopPropagation(); const [q] = list.splice(+a, 1); list.splice(i, 0, q); draw(); edit(); }; return li; }));
  }
  function edit() {
    const open = cur && !busy && waiting().includes(cur); ed.hidden = !cur || open; if (!cur || open) { warn = () => {}; return ed.replaceChildren(); } if (!cur.src) return pick(cur); if (cur.book) return editBook(); const p = cur, i = list.indexOf(p), V = partOf(p), view = V[2] < 1 || V[3] < 1 ? closeUp(p.src, V) : canvasOf(p.src, ...((k) => [p.src.width * k, p.src.height * k])(Math.min(1, 1000 / Math.max(p.src.width, p.src.height)))), poly = svg("polygon"), s = svg("svg"); s.setAttribute("viewBox", V.join(" ")); s.setAttribute("preserveAspectRatio", "none"); s.append(poly); view.setAttribute("aria-hidden", "true");
    const box = el("div.scedit", {}, view, s), shot = el("div.scres"), note = el("p.small", { role: "status" }, p.found ? "The page edges were found. Drag a corner if one is off." : "No clear edges were found, so the whole picture is used. Drag the corners to the page if you want it cropped.");
    const hint = el("div.schint"); warn = () => { hint.hidden = !bad(p); put(hint, bad(p) && photoNote(looks(p), tip(p), canCam && button("Take again", () => again(p), ".small"), (!canCam || !p.shot) && button("Choose another", () => { other.for = p; other.click(); }), button("Keep it", () => keep(p)))); }; warn();
    let look2; const recheck = () => { clearTimeout(look2); look2 = setTimeout(() => { if (p.book) return; const was = p.why; check(p); if (p.why !== was && list.includes(p)) { draw(); if (p === cur) warn(); } }, 400); }; // other corners, other page
    let wait; const show = () => { poly.setAttribute("points", p.quad.map((q) => q.join(",")).join(" ")); hs.forEach((h, k) => { h.style.left = ((p.quad[k][0] - V[0]) / V[2]) * 100 + "%"; h.style.top = ((p.quad[k][1] - V[1]) / V[3]) * 100 + "%"; }); clearTimeout(wait); wait = setTimeout(() => { if (!p.src || p.book) return; try { const c = develop(p, 900); c.setAttribute("role", "img"); c.setAttribute("aria-label", "The finished page"); shot.replaceChildren(c); thumb(p); strip.children[list.indexOf(p)]?.querySelector(".pg").replaceChildren(p.thumb); } catch (e) { shot.replaceChildren(el("p.bad", {}, e.message)); } }, 90); };
    const set = (k, x, y) => { const q = p.quad.map((a) => [...a]); q[k] = [Math.min(1, Math.max(0, x)), Math.min(1, Math.max(0, y))]; for (let j = 0; j < 4; j++) { const a = q[j], b = q[(j + 1) % 4], c = q[(j + 2) % 4]; if ((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) < 0.004 * V[2] * V[3]) return; } p.quad = q; res.hidden = true; show(); recheck(); };
    const hs = ["Top left", "Top right", "Bottom right", "Bottom left"].map((n, k) => el("button.sch", { type: "button", "aria-label": `${n} corner. Use the arrow keys to move it`, onpointerdown: (e) => { e.preventDefault(); const h = e.currentTarget; h.focus(); h.setPointerCapture(e.pointerId); h.onpointermove = (v) => { const r = box.getBoundingClientRect(); set(k, V[0] + ((v.clientX - r.left) / r.width) * V[2], V[1] + ((v.clientY - r.top) / r.height) * V[3]); }; h.onpointerup = h.onpointercancel = () => (h.onpointermove = null); }, onkeydown: (e) => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return; e.preventDefault(); const t = e.shiftKey ? 0.03 : 0.004; set(k, p.quad[k][0] + d[0] * t * V[2], p.quad[k][1] + d[1] * t * V[3]); } })); box.append(...hs);
    const fl = choice("Look", FILTERS, p.filter, (v) => { p.filter = last = v; res.hidden = true; show(); }), turn = (n) => { res.hidden = true; p.touched = true; p.rot = (p.rot + n + 4) % 4; show(); };
    put(ed, book === "yes" && unclear(p) && foldAsk(null, "Is this an open book too?", "The fold is not clear in this photo.", button("Two pages", () => { seek(p, true); split(p); pick(p); }, ""), button("No, one page", () => { p.one = true; draw(); edit(); })), el("div.tools", {}, el("b", {}, `Page ${i + 1} of ${list.length}`), button("Turn left", () => turn(-1)), button("Turn right", () => turn(1)), button("Find edges", () => { const q = p.sheet ? p.first : findSheet(p.src); if (q) { p.quad = q; res.hidden = true; recheck(); } note.textContent = q ? "Page edges found." : "No clear edges were found. Drag the corners by hand."; show(); }), button("Whole picture", () => { p.quad = FULL; res.hidden = true; show(); recheck(); }), p.sheet ? button("Back to the photo", () => backTo(p.sheet)) : !p.many?.ask && button("Several papers", () => mark(p)), !p.sheet && (p.fold?.wide || sure(p) || p.one) && button("Cut into two pages", () => { seek(p, true); split(p); pick(p); }), el("span.sep"), button("Earlier", () => shift(p, -1), ".ghost.small", { disabled: !i }), button("Later", () => shift(p, 1), ".ghost.small", { disabled: i === list.length - 1 }), button("Remove", () => { list.splice(i, 1); pick(list[Math.min(i, list.length - 1)] || null); })), fl.box, list.length > 1 && button("Use this look on every page", async () => { for (const q of list) { q.filter = p.filter; await wake(q); thumb(q); rest(); await tick(); } draw(); toast("Done."); }), note, el("div.scpair", {}, hint, el("div", {}, el("b.small", {}, "Photo"), box), el("div", {}, el("b.small", {}, "Result"), shot)), p.many?.hint && !p.many.ask && !p.sheet && !p.many.no && el("div.rct-hint", {}, el("span", {}, "Several papers in this photo?"), button("Mark them", () => mark(p)), button("No", () => { p.many.no = true; edit(); }))); show();
  }
  /** The part of the photo that is shown while the corners are set: all of it, or a cut paper with a little around it. */
  function partOf(p) { if (!p.sheet) return [0, 0, 1, 1]; const x = p.quad.map((q) => q[0]), y = p.quad.map((q) => q[1]), w = p.src.width, h = p.src.height, e = Math.max((Math.max(...x) - Math.min(...x)) * w, (Math.max(...y) - Math.min(...y)) * h) * 0.12, a = Math.max(0, Math.min(...x) - e / w), b = Math.max(0, Math.min(...y) - e / h); return [a, b, Math.min(1, Math.max(...x) + e / w) - a, Math.min(1, Math.max(...y) + e / h) - b]; }
  function closeUp(src, [x, y, w, h]) { const W = src.width * w, H = src.height * h, k = Math.min(1, 1000 / Math.max(W, H)), c = el("canvas"); c.width = Math.max(1, Math.round(W * k)); c.height = Math.max(1, Math.round(H * k)); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(src, src.width * x, src.height * y, W, H, 0, 0, c.width, c.height); return c; }
  /** The photo of an open book with its line, and the two pages that come out of it. */
  function editBook() {
    const p = cur, B = p.book, S = B.sides, inList = (s) => list.includes(s), l = () => S.filter(inList).sort((a, b) => list.indexOf(a) - list.indexOf(b)), hint = el("div.schint"), note = el("p.small", { role: "status" }), figs = S.map(() => el("figure")), where = ["left", "right"];
    warn = () => { const b = l().filter(bad); hint.hidden = !b.length && !B.guess; put(hint, B.guess && foldAsk(null, "Is the line on the fold?", "The fold is not clear in this photo. Drag the two yellow grips if the line is off.", button("Yes, it is right", () => { B.guess = false; draw(); warn(); }, ""), button("One page, do not cut", one)), b.map((q) => photoNote(looks(q), tipFor(q.why), canCam && button("Take again", () => again(q), ".small"), (!canCam || !q.shot) && button("Choose another", () => { other.for = q; other.click(); }), button("Keep it", () => { keep(q); warn(); })))); };
    const one = () => { const q = join(p); pick(q); ed.querySelector("button")?.focus({ preventScroll: true }); };
    const show = (final) => {
      figs.forEach((f, i) => {
        const s = S[i], on = inList(s), k = list.indexOf(s) + 1; f.className = on ? (s === cur ? "on" : "") : "fo-off"; let c; try { c = develop(s, 900); } catch (e) { return put(f, el("p.bad", {}, e.message)); } c.setAttribute("role", "img"); c.setAttribute("aria-label", on ? `Page ${k}, finished` : `The ${where[i]} page, left out`);
        const said = f.contains(document.activeElement); put(f, c, el("figcaption", {}, el("b", {}, on ? `Page ${k}` : "Left out"), on && (s.tilt ? `. Turned by ${Math.abs(s.tilt).toFixed(1)} degrees so that its lines are level.` : "")), on ? l().length > 1 && button(`Leave out the ${where[i]} one`, () => { const at = list.indexOf(s); list.splice(at, 1); if (cur === s) cur = S[1 - i]; draw(); edit(); figs2()[i]?.querySelector("button")?.focus(); }) : button("Put it back", () => { const o = list.indexOf(S[1 - i]), after = rightFirst() ? i === 0 : i === 1; list.splice(o + (after ? 1 : 0), 0, s); check(s); draw(); edit(); figs2()[i]?.querySelector("button")?.focus(); })); if (said) f.querySelector("button")?.focus();
        if (final) { thumb(s); if (on) strip.children[k - 1]?.querySelector(".pg").replaceChildren(s.thumb); }
      });
      if (final) S.forEach((s, i) => { if (s.bent == null) try { const c = develop({ ...s, filter: "photo" }, 1200); s.bent = isBent(c, i); c.width = c.height = 0; } catch { s.bent = false; } }); const bent = !B.guess && S.some((s) => s.bent && inList(s)); note.textContent = (B.moved ? "" : B.guess ? "" : "The fold was found. Drag a yellow grip if the line is off. ") + (bent ? "The lines are bent near the fold and stay bent. Press the book flat, or take each page by itself." : "");
    }, figs2 = () => [...ed.querySelectorAll(".fo-two figure")];
    let wait; const moved = (pts, done) => { B.pts = pts; B.moved = true; B.guess = false; res.hidden = true; clearTimeout(wait); wait = setTimeout(() => { if (!p.src || p.book !== B) return; lay(B, !done); if (!done) for (const s of S) s.tilt = 0; show(done); if (done) { draw(); warn(); } }, done ? 60 : 90); };
    const fl = choice("Look", FILTERS, p.filter, (v) => { for (const s of S) s.filter = last = v; res.hidden = true; show(true); }), near = el("input", { type: "checkbox", checked: B.close, onchange: async () => { pref.close = near.checked; save(); await each(books().map((b) => b.sides[0]), (n) => `Photo ${n} of ${books().length}`, (q) => { q.book.close = near.checked; lay(q.book); q.book.sides.forEach(thumb); }); ed.querySelector(".fo-row input")?.focus({ preventScroll: true }); } });
    const nums = l().map((q) => list.indexOf(q) + 1), first = Math.min(...nums) === 1, end = Math.max(...nums) === list.length; warn();
    put(ed, el("div.tools.fo-tools", {}, el("b", {}, `${nameOf(p)} of ${list.length}`), button("Find the fold", () => { const q = { ...p, ...B.was, book: null, rot: B.was.rot }; const f = findBook(q.src, q.quad, q.rot, q.found, { flat: (quad, size) => develop({ src: q.src, quad, rot: 0, filter: "photo", book: true }, size), find: findSheet }); if (f.sure < 0.5) return toast("The fold is not clear in this photo. Set the line by hand."); B.pts = f.pts; B.guess = B.moved = false; lay(B); S.forEach(thumb); draw(); edit(); toast("Fold found."); }), button("Turn the book around", () => { B.pts = around(B.pts); lay(B); S.forEach(thumb); draw(); edit(); }), button("One page, do not cut", one), el("span.sep"), button("Earlier", () => shift(p, -1), ".ghost.small", { disabled: first }), button("Later", () => shift(p, 1), ".ghost.small", { disabled: end }), button("Remove", () => { const i = Math.min(...l().map((q) => list.indexOf(q))); for (const q of l()) list.splice(list.indexOf(q), 1); pick(list[Math.min(i, list.length - 1)] || null); })), fl.box, list.length > S.length && button("Use this look on every page", async () => { await each(list.filter((q) => q.filter !== p.filter), () => "Changing the look", (q) => { q.filter = p.filter; thumb(q); }); toast("Done."); }), note, el("div.scpair", {}, hint, el("div", {}, el("b.small", {}, "Photo"), foldEdit(p.src, B.pts, moved)), el("div", {}, el("b.small", {}, "Two pages"), el("div.fo-two", {}, ...figs))), el("div.fo-row", {}, el("label", {}, near, el("span", {}, "Keep more of the inner edge"))));
    setTimeout(() => ed.contains(figs[0]) && show(true));
  }
  async function make() { await job(m, go, async (p) => { closeCam(); taken = 0; const vague = books().length ? list.filter((q) => !q.book && unclear(q)).length : 0; keepLang(f.val.langs); const r = await makePdf([...list], { ...f.val, several: onPage.value === "many" && list.some((q) => q.lot), wake: async (q) => { rest(); await wake(q); }, margin: f.val.margin || 0, name }, p); results(res, [out(name + ".pdf", r.bytes)], { note: (r.pages !== list.length ? `${plural(list.length, "paper")} on ${plural(r.pages, "page")}. Check that every paper is there.` : `${plural(list.length, "page")}.`) + unanswered() + (vague ? ` ${plural(vague, "photo")} may still show two pages on one. ${vague > 1 ? "Look at them" : "Look at it"} in step 2.` : "") + (r.turned ? ` ${plural(r.turned, "page")} turned upright.` : "") + (f.val.ocr ? (r.words ? ` ${plural(r.words, "word")} can be searched and copied. OCR makes mistakes: check names and numbers.` : " No words were recognised on these pages.") : "") }); }); }
  return dz;
} };
export default { "scan-to-pdf": scan };
