// Read in the wrong language? Sees when the reader finds lines of writing but no words it is sure of, looks at the shape of the letters, and asks with a piece of the page beside the question.
// A guess is never acted on: only the language that is tapped is fetched. Where nothing is clear it stays quiet. Look: script.css.
import { el, canvasOf, langFiles, hasLang, tick, UserError } from "./core.js";
import { until } from "./stop.js";
import { CODE, LANGS, keepLang, langOrder, langOwn, langSize, sorted } from "./langs.js";
import { placed, clean, lean } from "./words.js";

/* ---------- The lines of writing ---------- */
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mid = (a) => (a.length ? [...a].sort((x, y) => x - y)[a.length >> 1] : 0);
/** Ink of a cleaned grey canvas: 1 where it is dark. */
const inkOf = (c) => { const d = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, c.width, c.height).data, r = new Uint8Array(c.width * c.height); for (let i = 0; i < r.length; i++) r[i] = d[i * 4] < 150 ? 1 : 0; return r; };
/** Pieces of ink that hang together: {x, y, w, h, n: dots of ink, holes}. */
function blobs(ink, W, H) {
  const seen = new Uint8Array(W * H), st = new Int32Array(W * H), res = [];
  for (let s = 0; s < ink.length; s++) {
    if (!ink[s] || seen[s]) continue; let top = 0, x0 = W, x1 = 0, y0 = H, y1 = 0, n = 0; st[top++] = s; seen[s] = 1;
    while (top) { const i = st[--top], x = i % W, y = (i / W) | 0; n++; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; for (let b = Math.max(0, y - 1); b <= Math.min(H - 1, y + 1); b++) for (let a = Math.max(0, x - 1); a <= Math.min(W - 1, x + 1); a++) { const j = b * W + a; if (ink[j] && !seen[j]) { seen[j] = 1; st[top++] = j; } } }
    res.push({ x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1, n });
  }
  return res;
}
/** A page made ready to look at: straight, clean, without rules, stains and pictures. -> {c, ink, W, H, list: pieces the size of letters, rows: [{x0, x1, y0, y1, list}] from top to bottom, m: takes a point of src to c} */
export function linesOf(src, max = 1500) {
  const k = Math.min(1, max / Math.max(src.width, src.height)); let c = clean(canvasOf(src, src.width * k, src.height * k, "#fff")), m = new DOMMatrix(); const tilt = lean(c); if (tilt) ({ c, m } = placed(c, -tilt, 1)); m.scaleSelf(k);
  const W = c.width, H = c.height, ink = inkOf(c), big = Math.max(W, H), all = blobs(ink, W, H), list = [];
  for (const b of all) { const lo = Math.min(b.w, b.h), hi = Math.max(b.w, b.h); if (b.h > big * 0.07 || hi > big * 0.3 || (hi > lo * 16 && hi > 40) || (lo > 25 && b.n > b.w * b.h * 0.8)) { if (hi > big * 0.03) for (let y = b.y; y < b.y + b.h; y++) if (b.n > b.w * b.h * 0.4 || lo < 8) ink.fill(0, y * W + b.x, y * W + b.x + b.w); continue; } if (hi > 2) list.push(b); }
  // Rows are sought in three parts of the width, so that columns side by side do not blur each other.
  const sz = mid(list.filter((b) => b.h > 5).map((b) => b.h)), rows = [];
  if (sz) for (let q = 0; q < 3; q++) {
    const X0 = Math.round((W * q) / 3), X1 = Math.round((W * (q + 1)) / 3), my = list.filter((b) => b.x + b.w / 2 >= X0 && b.x + b.w / 2 < X1), p = new Float32Array(H); for (const b of my) for (let y = b.y; y < b.y + b.h; y++) p[y] += b.w;
    const lim = 0.12 * mid([...p].filter((v) => v > 0)); let s = -1; for (let y = 0; y <= H; y++) { const on = y < H && p[y] > lim; if (on && s < 0) s = y; else if (!on && s >= 0) { const l = my.filter((b) => b.y + b.h / 2 >= s && b.y + b.h / 2 < y); if (y - s >= sz * 0.9 && y - s < sz * 4 && l.length > 2) rows.push({ y0: s, y1: y, x0: Math.min(...l.map((b) => b.x)), x1: Math.max(...l.map((b) => b.x + b.w)), list: l }); s = -1; } }
  }
  // Long rows tell most. Short ones are often numbers in a table, and those look the same in many languages.
  const long = rows.filter((r) => r.x1 - r.x0 > (r.y1 - r.y0) * 7), some = long.length > 2, use = some ? long : rows, tall = mid(use.map((r) => r.y1 - r.y0)); return { c, m, ink, W, H, list, tall, some, rows: use.filter((r) => r.y1 - r.y0 > tall * 0.6 && r.y1 - r.y0 < tall * 1.7 && r.x1 - r.x0 > tall * 2).sort((a, b) => a.y0 - b.y0) };
}

/* ---------- The look of the letters, in numbers ---------- */
/** Numbers that tell one kind of writing from another, for the rows of linesOf(): where the ink lies between top and bottom of a line, how wide and high the pieces are, holes, and which way the edges run. */
export function look({ ink, W, H, rows, tall }) {
  const up = new Float64Array(12), wide = new Float64Array(8), high = new Float64Array(6), dir = new Float64Array(24), gap = new Float64Array(5); let n = 0, holes = 0, len = 0, bar = 0, foot = 0, words = 0, sq = 0, dots = 0, solid = 0;
  for (const r of rows) {
    const h = r.y1 - r.y0; len += (r.x1 - r.x0) / h;
    for (const b of r.list) {
      n++; wide[Math.min(7, (b.w / h / 0.25) | 0)]++; high[Math.min(5, (b.h / h / 0.18) | 0)]++; if (Math.max(b.w, b.h) < h * 0.22) { dots++; continue; } if (b.w > h * 0.5 && b.w < h * 1.15 && b.h > h * 0.55) sq++; solid += b.n / (b.w * b.h);
      // Holes: paper inside a piece that cannot be reached from around it.
      const w = b.w + 2, m = b.h + 2, f = new Uint8Array(w * m), st = [0]; f[0] = 1; const at = (x, y) => (x > 0 && y > 0 && x < w - 1 && y < m - 1 ? ink[(b.y + y - 1) * W + b.x + x - 1] : 0), fill = (q) => { let c = 0; while (q.length) { const i = q.pop(), x = i % w, y = (i / w) | 0; c++; for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + a, Y = y + d; if (X >= 0 && Y >= 0 && X < w && Y < m && !f[Y * w + X] && !at(X, Y)) { f[Y * w + X] = 1; q.push(Y * w + X); } } } return c; };
      fill(st); for (let i = 0; i < f.length; i++) if (!f[i] && !at(i % w, (i / w) | 0)) { f[i] = 1; if (fill([i]) > 3) holes++; }
      // A line along the top of a word, or along its foot.
      if (b.w > h * 0.75) { words++; let best = 0, y = 0; for (let j = 0; j < b.h; j++) { let s = 0; for (let i = 0; i < b.w; i++) s += ink[(b.y + j) * W + b.x + i]; if (s > best) { best = s; y = j; } } if (best > b.w * 0.75) ((b.y + y - r.y0) / h < 0.5 ? bar++ : foot++); }
    }
    for (let y = r.y0; y < r.y1; y++) { const z = Math.min(11, (((y - r.y0) / h) * 12) | 0), q = Math.min(2, (((y - r.y0) / h) * 3) | 0); if (y < 1 || y > H - 2) continue; for (let x = Math.max(1, r.x0); x < Math.min(W - 1, r.x1); x++) { const i = y * W + x; up[z] += ink[i]; const gx = ink[i + 1] - ink[i - 1] + (ink[i + 1 - W] - ink[i - 1 - W] + ink[i + 1 + W] - ink[i - 1 + W]) / 2, gy = ink[i + W] - ink[i - W] + (ink[i + W - 1] - ink[i - W - 1] + ink[i + W + 1] - ink[i - W + 1]) / 2; if (gx || gy) dir[q * 8 + ((Math.round((Math.atan2(gy, gx) / Math.PI) * 8) + 8) % 8)] += Math.hypot(gx, gy); } }
    const xs = r.list.filter((b) => b.h > h * 0.25).sort((a, b) => a.x - b.x); let end = -1; for (const b of xs) { if (end > 0) gap[b.x < end ? 0 : Math.min(4, 1 + ((((b.x - end) / h) / 0.12) | 0))]++; end = Math.max(end, b.x + b.w); }
  }
  const part = (a) => { const s = a.reduce((x, y) => x + y, 0) || 1; return [...a].map((x) => x / s); }; n ||= 1; const m = Math.max(1, n - dots);
  return { n, rows: rows.length, tall, f: [...part(up), ...part(wide), ...part(high), ...part(dir), ...part(gap), holes / m, n / (len || 1) / 4, bar / m, foot / m, bar / (words || 1), foot / (words || 1), words / m, sq / m, dots / n, solid / m] };
}

/* ---------- Which writing it may be ---------- */
/** Kinds of writing told apart, with the languages of each that can be read. Those without any are only known so that they are not taken for another. */
const KIND = { latn: "eng spa fra deu por ita nld pol tur ind vie", cyrl: "rus ukr", grek: "", arab: "ara", hebr: "", deva: "hin mar", guru: "", beng: "ben", gujr: "guj", taml: "tam", telu: "tel kan", mlym: "", thai: "", hani: "chi_sim jpn", hang: "kor" }, KEYS = Object.keys(KIND), kindOf = (l) => KEYS.find((k) => KIND[k].split(" ").includes(l));
// Learned here from pages drawn in many typefaces: usual value and spread of each number of look(), then how much it speaks for each kind.
const nums = (s) => s.split(" ").map(Number), MU = nums(".05 .043 .061 .112 .121 .091 .121 .104 .108 .071 .078 .04 .133 .189 .465 .119 .042 .017 .011 .025 .061 .046 .063 .279 .31 .241 .05 .026 .035 .029 .062 .028 .032 .022 .166 .054 .041 .02 .039 .018 .032 .04 .069 .03 .034 .027 .053 .028 .036 .028 .039 .422 .283 .076 .181 .473 .34 .101 .059 .433 .257 .215 .577 .063 .506"), SD = nums(".029 .023 .027 .032 .023 .016 .019 .025 .03 .024 .034 .023 .078 .108 .188 .1 .047 .029 .025 .074 .058 .054 .088 .138 .138 .11 .024 .011 .01 .01 .034 .01 .01 .01 .041 .024 .01 .01 .02 .01 .011 .011 .03 .011 .01 .01 .022 .01 .01 .01 .073 .213 .19 .095 .103 .257 .077 .145 .076 .258 .205 .182 .214 .052 .08"), WT = `-14 11 19 0 7 7 2 -17 -3 14 -11 -1 -3 -8 -1
-25 0 13 0 2 1 -7 -1 -6 -3 -3 1 -1 16 14
-7 -1 0 -3 5 5 -15 8 -10 -12 18 2 -1 11 0
14 3 -1 -10 4 12 6 4 -10 -2 2 1 -14 -7 -4
8 12 -4 -15 1 -2 8 3 2 3 -5 6 -8 -6 -3
-9 19 1 -6 -14 7 -24 13 14 1 -11 12 5 -2 -4
-11 7 -3 7 -19 0 -6 6 18 19 1 -3 -2 -9 -6
-6 2 8 17 -16 8 1 -9 10 8 -11 -5 -1 -5 -2
3 0 11 11 -6 -1 0 -4 3 -5 -10 0 0 -4 0
-10 -14 -17 -2 7 -2 0 3 5 1 7 -8 14 15 1
17 -17 -16 0 10 -23 16 3 -4 -6 10 -2 10 6 -3
22 -10 -8 0 6 -5 5 -4 -4 -10 7 -1 5 -9 5
7 -18 3 11 11 5 -8 7 6 0 -6 -18 -7 9 -3
2 -5 3 3 -4 -5 13 -10 1 -20 4 5 9 7 -2
7 4 10 -5 -5 -3 -8 2 -3 14 -5 -4 5 -10 -1
-8 8 -16 -5 4 -3 -8 -8 6 5 5 7 -8 9 12
-12 -5 -11 1 4 3 -1 -8 -3 -2 16 17 -7 12 -5
-8 -3 -4 3 0 -3 22 5 -3 7 4 7 -4 -15 -7
-6 -1 -4 5 1 6 5 20 -7 -6 -4 5 -2 -8 -5
-6 10 0 1 -2 10 10 10 -4 -13 -3 -4 -1 -7 -2
9 -2 -7 11 -9 1 12 0 -5 3 -5 -10 -6 12 -4
-10 -13 4 0 0 -18 10 2 -1 3 15 -8 5 16 -6
-7 0 -18 0 9 3 -10 -6 -3 28 0 4 -2 -6 9
5 1 10 -2 -7 -2 -6 1 8 -6 5 5 10 -18 -3
1 1 19 1 1 7 -10 8 -3 -15 -4 7 -6 -1 -6
-1 5 -17 -5 5 1 14 -8 0 0 -5 -10 -3 14 8
-4 28 -6 8 -5 -6 -4 -4 1 0 -17 -1 -7 -4 20
-11 15 27 0 -3 -5 -5 -3 -3 7 -4 -9 -5 1 2
0 -1 26 -5 -16 -14 -8 6 -9 11 10 0 -4 13 -7
18 -3 12 -6 -15 -9 -8 9 -12 -4 5 14 -2 4 -2
-6 -14 5 -10 10 29 3 -3 -10 0 1 -8 -5 4 2
12 -10 -2 -9 20 -19 5 10 -5 -8 -1 17 -4 -4 -2
2 5 -8 -8 17 6 0 -17 9 -3 -1 6 -9 5 -4
-9 15 1 -1 11 4 -4 -14 9 -6 -1 2 -7 -2 0
13 18 -1 -4 2 7 -9 -1 5 9 -20 0 0 -6 -10
-2 6 13 -2 4 3 -7 2 -1 1 -8 9 -5 -7 -6
-3 -5 -15 4 -13 -5 -1 13 8 -4 12 14 -4 -3 2
-10 -9 -12 9 -14 -4 -1 15 15 -6 13 -1 4 -4 5
-7 -6 -19 8 -11 19 20 -29 4 3 7 -1 -2 1 12
-8 -19 -6 7 -5 -8 -5 16 5 -1 23 0 8 -7 0
-21 -22 4 5 -12 0 -13 16 3 7 27 5 8 -6 0
-14 -13 34 2 -8 -7 -15 15 -4 -8 13 15 8 -11 -7
2 -9 -7 -6 8 4 3 3 -4 -16 -3 -1 23 -1 5
5 12 -22 -3 17 -8 8 4 -10 -9 -1 0 14 4 -9
-10 11 -16 5 11 -18 8 -2 -7 8 10 -4 4 15 -15
4 -3 0 13 1 -16 7 -4 -2 9 6 -8 -4 8 -11
12 -15 -7 14 0 -16 5 -7 -10 13 3 -3 -8 6 13
12 -6 16 2 -18 -14 14 -2 10 -7 7 -9 -8 9 -6
0 -5 9 -6 -11 -5 7 7 21 -10 7 -12 -3 5 -6
6 1 -7 -6 -1 -11 7 10 21 -13 -2 -2 3 -3 -5
-18 -15 -6 -6 6 -16 -6 13 11 -8 10 15 -2 6 15
10 6 5 -5 -2 -9 -7 2 -5 4 0 11 -3 2 -8
-3 5 -1 1 -2 14 9 -16 -6 -5 -9 -9 13 7 3
-6 -6 4 7 -2 3 2 21 2 7 0 -26 -1 -2 -4
4 -8 -5 5 4 6 -2 -4 15 -1 7 7 -14 -17 3
0 -5 -14 -11 -22 4 -7 12 -18 29 -2 30 -8 20 -10
4 6 6 -1 0 -11 -6 -2 -3 -16 -1 -6 9 16 4
-11 6 -2 -6 1 16 5 9 -8 -3 -6 -2 -3 8 -3
1 3 -13 9 -2 -5 -3 -11 -5 6 9 0 -3 0 17
1 -5 7 -8 3 12 5 8 -16 2 -8 -3 -1 8 -5
0 6 -10 9 -5 -5 -5 -8 -11 6 6 -5 10 -4 16
-13 7 -14 0 1 5 3 2 -1 -1 6 7 -8 3 1
6 11 4 -6 0 -2 -10 -1 3 4 0 -4 -2 2 -6
10 -8 11 7 -5 5 -7 7 -3 11 -2 -14 -6 3 -10
11 19 -10 -3 12 -1 3 -12 -11 -2 -11 -4 7 -5 8
173 19 -46 -102 -56 -157 -92 -155 -20 -47 -129 -96 -46 -51 -94`.split("\n").map(nums);
/** Kinds of writing from likely to unlikely, [[kind, 0..1]], or null where there is too little to go by. */
export function kinds(L) {
  if (!L.some) return null; const all = []; for (let i = 0; i < L.rows.length; i += 14) { const q = L.rows.slice(i, i + 14); if (q.length > 5 || !i) all.push(look({ ...L, rows: q }).f); }
  const v = KEYS.map((_, k) => all.reduce((n, f) => n + f.reduce((s, x, i) => s + clamp((x - MU[i]) / SD[i], -4, 4) * WT[i][k], WT.at(-1)[k]), 0) / all.length / 50), top = Math.max(...v), e = v.map((x) => Math.exp(x - top)), sum = e.reduce((a, b) => a + b, 0);
  return KEYS.map((k, i) => [k, e[i] / sum]).sort((a, b) => b[1] - a[1]);
}

/* ---------- Does the language fit? ---------- */
const CLEAR = 0.85, POOR = 55, abc = (s) => (s.match(/\p{L}/gu) || []).length;
/** How sure the reader was of the letters: {n, sure}. Figures are left out, since they look the same in most languages. */
export function certainty(words) { let n = 0, s = 0; for (const w of words) { const k = abc(w.s); n += k; s += k * w.conf; } return { n, sure: n ? s / n : 0 }; }
const LOW = 45, low = (words) => words.filter((w) => w.conf < LOW);
/** Quick look at words that were read: worth a closer one? Either all of it was read badly, or a good part. */
export const poor = (words) => { const { n, sure } = certainty(words); const bad = low(words).filter((w) => /[\p{L}\p{N}]/u.test(w.s)); return n < 12 || sure < POOR || certainty(bad).n > Math.max(60, n * 0.25) || bad.length > Math.max(10, words.length * 0.18); }; // Kannada, read as English, gives few letters and many figures
/** The rows that were read badly on a page that was read well elsewhere. words: with their boxes on the page as it was read. */
function badRows(L, words) {
  const ws = words.filter((w) => abc(w.s)).map((w) => ({ ...w, p: L.m.transformPoint({ x: (w.x0 + w.x1) / 2, y: (w.y0 + w.y1) / 2 }) }));
  return L.rows.filter((r) => { const { n, sure } = certainty(ws.filter((w) => w.p.y > r.y0 && w.p.y < r.y1 && w.p.x > r.x0 - L.tall && w.p.x < r.x1 + L.tall)); return n > 2 && sure < LOW; });
}
/** Four lines from the thick of the writing, cut from src, the picture that L was made from. */
function strip({ c, m, rows, tall, W }, src) {
  let best = -1, at = null; for (const r of rows) { const end = r.y0 + tall * 6.2, l = rows.filter((q) => q.y0 >= r.y0 && q.y1 <= end), v = l.reduce((n, q) => n + q.x1 - q.x0, 0); if (v > best * 1.02) { best = v; at = l; } }
  const p = tall * 0.35, y0 = Math.max(0, Math.min(...at.map((r) => r.y0)) - p), y1 = Math.min(c.height, Math.max(...at.map((r) => r.y1)) + p * 0.6), x0 = Math.max(0, Math.min(...at.map((r) => r.x0)) - p), x1 = Math.min(W, Math.max(...at.map((r) => r.x1)) + p), k = clamp(38 / tall, 1, 3), o = el("canvas"); o.width = Math.round((x1 - x0) * k); o.height = Math.round((y1 - y0) * k);
  const g = o.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, o.width, o.height); g.imageSmoothingQuality = "high"; g.setTransform(new DOMMatrix().scale(k).translate(-x0, -y0).multiply(m)); g.drawImage(src, 0, 0); g.resetTransform(); return o;
}
/** How steep the edges of the letters are, 0 to 1, on lines of the height that strip() gives. Writing that is blurred can not be judged by its letters. */
function crisp(s) {
  const W = s.width, d = s.getContext("2d").getImageData(0, 0, W, s.height).data, v = new Uint32Array(256), e = new Uint32Array(256), at = (h, part) => { let n = 0, i = 255; for (const all = h.reduce((a, b) => a + b, 0); i > 0 && (n += h[i]) < all * part; ) i--; return i; };
  for (let i = 0; i < W * s.height; i++) { v[d[i * 4 + 1]]++; if (i % W > 1) e[Math.abs(d[i * 4 + 1] - d[i * 4 - 7])]++; } return at(e, 0.03) / Math.max(20, at(v, 0.05) - at(v, 0.98));
}
const wordsIn = async (w, c) => { const { data } = await w.recognize(c, {}, { blocks: true }); return (data.blocks || []).flatMap((b) => b.paragraphs.flatMap((p) => p.lines.flatMap((l) => l.words.map((x) => ({ s: x.text, conf: x.confidence }))))); };
const good = (words) => { const { n, sure } = certainty(words); return n > 11 && sure >= POOR; }, turned = (c, by) => placed(c, by, 1).c;
/**
 * Looks closely at a page. c: the page as it was read. w: a worker from ocr(). early: before the page is read, so only when its letters look like another writing.
 * -> null where the language fits, or nothing can be said, or the page lies on its side or head (then w.way says how far to turn it); words: what was read, then a page that was read well in part can be told too -> else {strip: picture of a few lines, order: languages, likely ones first, lead: kind of writing, when one is clear, side: it lies on its side, part: only a part of the page is meant}
 */
export async function judge(c, w, { early, words } = {}) {
  w.way = 0; // how far the page must be turned to be read, when that is what is wrong with it
  const own = new Set((w.langs || "").split("+").map(kindOf)); let L = linesOf(c), part = false; await tick();
  // Korean on its head is read as other Korean letters, and the reader is half sure of them. So a page that is only half sure is looked at the other way up too.
  if (words && good(words) && certainty(words).sure < 70 && L.rows.length > 2) { const s = strip(L, c), a = certainty(await wordsIn(w, s)), b = certainty(await wordsIn(w, turned(s, 180))); if (b.n > 23 && b.sure >= 70 && b.sure > a.sure + 15) { w.way = 180; return null; } }
  if (words && good(words)) { const rows = badRows(L, words); if (rows.length < 4) return null; part = true; L = { ...L, rows, some: rows.filter((r) => r.x1 - r.x0 > L.tall * 7).length > 2 }; }
  // The letters look right, or there are no lines of writing: nothing to ask.
  const on = L.rows.length > 2; let k = on && kinds(L); const fits = k && own.has(k[0][0]) && k[0][1] >= 0.6; if (early ? !on || !k || k[0][1] < CLEAR || own.has(k[0][0]) : fits && !words) return null;
  let s = on && strip(L, c), side = 0, seen = 0; // way: turned from how it was given. Then a handful of lucky letters is not enough.
  const reads = async (x, way) => { const ws = await wordsIn(w, x), { n, sure } = certainty(ws); seen = Math.max(seen, n); return way ? n > 23 && sure >= 70 : good(ws); }; if (s && (await reads(s))) return null;
  // Before a question: perhaps the page only lies on its side or on its head.
  const head = (x) => reads(turned(x, 180), true); if (s && (await head(s))) { w.way = 180; return null; }
  const lie = part ? null : turned(c, 90), long = (l) => l.rows.reduce((n, r) => n + r.x1 - r.x0, 0), T = lie && linesOf(lie); if (T && T.rows.length > 3) { const x = strip(T, lie); if (await reads(x, true)) { w.way = 90; return null; } if (await head(x)) { w.way = 270; return null; } if (long(T) > long(L) * 1.5) { L = T; side = 1; s = x; k = kinds(L); } }
  if (fits) return null; // the right writing, only hard to read. Korean looks right on its head too, so that was asked first
  if (!s || (!side && !k && L.rows.length < 4) || crisp(s) < 0.24) return null; // blurred: a sharper photo is what helps
  // The letters are looked at both ways up. Where the two disagree, nothing is claimed.
  const over = part ? null : kinds(linesOf(turned(L.c, 180))), p = (x, l) => l?.find((q) => q[0] === x)?.[1] || 0, claims = (l) => l && l[0][1] >= CLEAR; const lead = claims(k) && !own.has(k[0][0]) && !side && !(claims(over) && over[0][0] !== k[0][0]) ? k[0][0] : null;
  const all = KEYS.map((x) => [x, Math.max(p(x, k), p(x, over) * (side ? 1 : 0.5))]).sort((a, b) => b[1] - a[1]); if (!lead && (early || seen < 12)) return null; // bricks, grass and the like give rows too, but hardly any letters
  return { strip: s, lead, order: likely(all, own, w.langs || ""), side, part };
}
/** Languages to offer: those of the likely kinds first, then one of each kind. The languages of the browser lead within a kind. */
export function likely(k, own, langs) {
  const has = langs.split("+"), [front, rest] = sorted(), mine = [...front, ...rest], from = (x) => KIND[x].split(" ").filter((l) => l && !has.includes(l)).sort((a, b) => (front.includes(b) ? 1 : 0) - (front.includes(a) ? 1 : 0)), o = [];
  for (const [x, p] of k || []) if (p > 0.04 && !own.has(x)) o.push(...from(x)); o.push(...front.filter((l) => !has.includes(l) && !own.has(kindOf(l))));
  for (const x of ["deva", "arab", "cyrl", "hani", "taml", "beng", "hang", "telu", "gujr", "latn"]) if (!own.has(x)) o.push(from(x)[0]);
  return [...new Set([...o, ...mine])].filter((l) => l && !has.includes(l));
}

/* ---------- The question ---------- */
const names = (langs) => { const l = String(langs).split("+").map((k) => LANGS[k]); return l.length > 2 ? "the languages you chose" : l.join(" or "); };
const button = (label, fn, cls = ".ghost", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, ...[label].flat());
export const STRANGE = "We cannot read this writing yet.";
/** The language that is clearly ahead, when there is just one, and has not been tried. */
const ahead = (j, tried = []) => { const l = (j.lead ? KIND[j.lead] : "").split(" ").filter(Boolean); return l.length === 1 && !tried.includes(l[0]) ? l[0] : null; };
const lower = (s) => s[0].toLowerCase() + s.slice(1), calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches;
/** The frame both boxes share: a few lines of the page, a headline, then what is given. get(l, b): fetches a language and answers with it. */
function frame(j, title) {
  let done; const picked = new Promise((r) => (done = r)), id = "lgs-" + Math.random().toString(36).slice(2, 8), head = el("h2.lgs-h", { id, tabindex: "-1" }, title), say = el("p.lgs-say", { role: "status" }), here = new Set(), pic = el("canvas", { role: "img", "aria-label": "A few lines of the page" });
  pic.width = j.strip.width; pic.height = j.strip.height; pic.getContext("2d").drawImage(j.strip, 0, 0); const box = el("section.lgs", { role: "group", "aria-labelledby": id }, el("div.lgs-pic" + (/arab|hebr/.test(j.lead) ? ".lgs-rtl" : ""), {}, pic), head);
  const get = async (l, b, not = "") => {
    const all = [...box.querySelectorAll("button:not(:disabled)")]; for (const x of all) x.disabled = true; say.textContent = (await hasLang(l)) ? "" : `Getting ${LANGS[l]}, ${langSize(l)}.`;
    try { await langFiles(l); done(l); } catch (e) {
      if (!box.isConnected) return; for (const x of all) x.disabled = false; const ready = Object.keys(LANGS).filter((k) => here.has(k) && !not.split("+").includes(k));
      say.textContent = (e instanceof UserError ? `${LANGS[l]} did not load. It is not on this device yet, and the connection failed.` : "That did not work. Try again.") + (ready.length ? ` On this device now: ${ready.map((k) => LANGS[k]).join(", ")}.` : ""); b.focus({ preventScroll: true });
    }
  };
  return { box, picked, done, head, say, here, get, focus() { box.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); head.focus({ preventScroll: true }); } };
}
/**
 * The question as a box: {box, picked: a promise}. The promise gives a language code, "keep" (read on as it is) or "none" (this writing can not be read).
 * j: from judge(). langs: what it was read with. o.pages: "Page 4". o.done: which pages are finished. o.tried: languages that did not read it either. o.none: said when the language is not among those here.
 */
export function question(j, langs, o = {}) {
  const sure = ahead(j, o.tried), what = j.part ? `Part of ${o.pages ? lower(o.pages) : "this page"}` : o.pages || "This", many = /^Pages/.test(what), who = names(langs);
  const f = frame(j, j.lead ? `${what} ${many ? "do" : "does"} not look like ${who}.` : `${j.part ? "Some of the writing" : "The writing"}${o.pages ? ` on ${lower(o.pages)}` : ""} was not read well as ${who}.`), { box, done, head, say, here } = f;
  const ask = el("p.lgs-q", {}, sure ? `${many ? "They look" : "It looks"} like ${LANGS[sure]}. Read ${many ? "them" : "it"} as ${LANGS[sure]}?` : many ? "Which looks like your pages?" : "Which looks like your page?", o.done && el("small.lgs-done", {}, o.done)), grid = el("div.lgs-all"), rest = el("div.lgs-all", { hidden: true }), all = [];
  // Its own writing on the first line, its name and size on the second, so all of them are equally high.
  const make = (l) => { const size = el("small"), no = o.tried?.includes(l), b = button([el("b", { dir: "auto", lang: CODE[l] }, langOwn(l)), size], () => f.get(l, b, langs), l === sure ? ".lgs-b.lgs-top" : ".ghost.lgs-b", { disabled: no }); all.push([l, size, no]); return b; };
  const sizes = () => Promise.all(all.map(async ([l, s, no]) => { if (await hasLang(l)) here.add(l); s.textContent = [langOwn(l) === LANGS[l] ? "" : LANGS[l].split(",")[0], no ? "tried" : here.has(l) ? "" : langSize(l)].filter(Boolean).join(", "); }));
  const few = j.order.slice(0, 6), more = j.order.slice(6), foot = el("p.acts.lgs-foot"), once = el("p.small.lgs-once", { hidden: true }, "A language is fetched once, when you tap it.");
  const keep = button(langs.split("+").length > 2 ? "It is in the languages I chose, read on" : `${many ? "They are in" : "It is"} ${who}, read on`, () => done("keep"), ".ghost.lgs-one"), open = button("More languages", () => { rest.hidden = false; rest.append(...more.map(make)); sizes(); feet(); rest.querySelector("button:not(:disabled)")?.focus({ preventScroll: true }); });
  const out = el("button.lnk", { type: "button", onclick: () => { const was = rest.hidden; grid.hidden = rest.hidden = ask.hidden = once.hidden = true; say.textContent = o.none || `${STRANGE} The scan stays a picture, and nothing is lost.`; foot.replaceChildren(button("Go on", () => done("none"), ""), button("Back to the list", () => { grid.hidden = ask.hidden = false; rest.hidden = was; say.textContent = ""; feet(); head.focus({ preventScroll: true }); })); foot.firstChild.focus({ preventScroll: true }); } }, "Mine is not here");
  const feet = () => foot.replaceChildren(...[keep, rest.hidden && more.length > 0 && open, out].filter(Boolean));
  grid.append(...few.map(make)); feet(); sizes().then(() => { once.hidden = grid.hidden || few.every((l) => here.has(l)); }); box.append(ask, grid, rest, say, once, foot); return f;
}
/**
 * Said when the picked language did not read it either. tried: all that were picked so far. The promise gives "again" (back to the list), a language code, "keep" or "none".
 * leave: {label, run}: the last button does run() and the box stays.
 */
export function unread(j, langs, tried, leave) {
  const f = frame(j, `It was not read well as ${names(langs.replace(/^eng\+|\+eng/, ""))} either.`), sure = ahead(j, tried), hand = tried.length > 1 && "It may be handwriting, or not sharp enough.", b = sure && button(`Read it as ${LANGS[sure]}`, () => f.get(sure, b, langs));
  f.box.classList.add("lgs-un"); f.box.append(el("p.lgs-q", {}, [sure && `It looked like ${LANGS[sure]}.`, hand].filter(Boolean).join(" ") || "Another language may fit."), f.say, el("p.acts.lgs-foot", {}, ...[button("Choose another language", () => f.done("again"), ""), b, button("Read it anyway", () => f.done("keep")), button(leave?.label || "Leave it as a picture", leave?.run || (() => f.done("none")))].filter(Boolean))); return f;
}
/** Shows a box where the work is going on, in place of the choices, and waits for the answer. A stopped job takes it away. Of the bar at the foot only Stop is left, so that it does not cover the answers. */
async function put(q, at) {
  const line = [...document.querySelectorAll(".st-run")].find((x) => x.offsetParent), run = line?.closest(".step.run"), host = at || run || line || document.querySelector(".plate.work .step:last-child"), was = document.activeElement, opts = host?.matches(".step.run") && host.previousElementSibling?.querySelector(".flds") ? host.previousElementSibling : null, hid = opts?.hidden;
  host ? (at ? host.append(q.box) : host.before(q.box)) : document.body.append(q.box); if (opts) opts.hidden = true; run?.classList.add("lgs-wait"); q.focus();
  const away = () => { q.box.remove(); run?.classList.remove("lgs-wait"); if (opts) opts.hidden = hid; }; try { return await until(q.picked, away); } finally { const mine = q.box.contains(document.activeElement); away(); if (mine && was?.isConnected && !was.disabled) was.focus({ preventScroll: true }); }
}
/** Gives worker w another language. */
export async function change(w, langs) { langs = langOrder(langs); if (w.langs === langs) return; await until(langFiles(langs)); await until(w.reinitialize(langs)); w.langs = langs; }
/** What to read with, once a language was picked: English is read as well. */
export const withEnglish = (l) => (l === "eng" ? l : langOrder(l + "+eng"));
let picked = null; // the language that was tapped last
/**
 * The whole of it for one page: asks when the language of w does not fit page c, gives w the one that is picked, and tries it on the same lines. -> "same", "new" (w has another language now) or "none" (leave this page as a picture; w.lgsWhy: "strange" when the person said that the language is not here, else "unread")
 * o: early as in judge(), j: what judge() found already, box: where the question goes (without it, beside the progress line), batch: one of several files, wait: called when an answer is awaited, and those of question().
 */
export async function settle(c, w, o = {}) {
  if (w.lgs === "kept") return "same"; const j = o.j || (await judge(c, w, o)); if (!j) return "same";
  // A page was left as a picture before: not asked again for each page, only once more when a page clearly shows another writing.
  const no = (w.lgsNo ||= {}), kind = j.lead || "", old = no[kind] || (!kind && Object.values(no)[0]); if (old) { w.lgsWhy = old; return "none"; }
  // The next file of a batch: what was picked for the one before it is tried first, and only kept when it reads well.
  const from = w.langs; if (o.batch && picked && picked !== from) { await change(w, picked); if (good(await wordsIn(w, j.strip))) return "new"; await change(w, from); }
  const tried = [], ask = () => put(question(j, from, { ...o, tried }), o.box); o.wait?.(); let l = await ask();
  for (;;) {
    if (l === "again") l = await ask(); // back to the list, with what was tried marked
    if (l === "keep") { await change(w, from); w.lgs = "kept"; return "same"; } if (l === "none") { await change(w, from); w.lgsWhy = no[kind] = "strange"; return "none"; }
    tried.push(l); await change(w, withEnglish(l)); if (good(await wordsIn(w, j.strip)) || (j.side && good(await wordsIn(w, turned(j.strip, 180))))) { picked = w.langs; return "new"; }
    l = await put(unread(j, w.langs, tried), o.box); if (l === "keep") { w.lgs = "kept"; return "new"; } if (l === "none") { await change(w, from); w.lgsWhy = no[kind] = "unread"; return "none"; }
  }
}
/**
 * For a tool that reads page after page with its own worker: one line before a page is read. box: where the question goes, or null. page: its picture. w: the worker.
 * A page that is to stay a picture is then read as empty.
 */
export async function offer(box, page, w) {
  if (!w) return; w.lgsRead ||= w.recognize; w.recognize = w.lgsRead; const r = await settle(page, w, { box, early: true }).catch((e) => { if (e?.name === "Stopped" || e instanceof UserError) throw e; console.warn(e); return "same"; }); if (r === "none") w.recognize = async () => ({ data: { blocks: [], text: "" } });
  // Remembered for next time only where most pages were read with it.
  else { const n = (w.lgsPages ||= {}); n[w.langs] = (n[w.langs] || 0) + 1; if (r === "new") w.lgsNew = true; if (w.lgsNew && n[w.langs] * 2 > Object.values(n).reduce((a, b) => a + b, 0)) keepLang(w.langs); } return r;
}
