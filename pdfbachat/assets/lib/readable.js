// A scanned page made ready for the text reader, and read so that no part of it is left out. Shared by all tools that read scans.
// Specks and shadows cost the reader far more than blurred letters: a photo of a page with a shadow gave thousands of words that are not there, and took over a minute.
import { isRtl, scanRules } from "./core.js";
import { clean, lean, placed } from "./words.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
/** Grey values of a canvas. */
function greys(d, n) { const v = new Uint8Array(n); for (let i = 0; i < n; i++) v[i] = d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11; return v; }
/** Is the paper white already, as in a page from a program or a scan that was cleaned before? */
function white(v) { let n = 0, all = 0; for (let i = 0; i < v.length; i += 7) { all++; if (v[i] > 249) n++; } return n > all * 0.6; }
/** Each dot becomes the usual value around it. Takes the specks out and leaves the strokes. On a coarse picture only the nearest dots count, or thin strokes would go too. */
function soften(v, w, h, coarse) {
  const t = new Uint8Array(v.length);
  if (coarse) {
    for (let y = 0; y < h; y++) for (let x = 0, o = y * w; x < w; x++) t[o + x] = (v[o + (x ? x - 1 : 0)] + v[o + (x < w - 1 ? x + 1 : x)] + 2 * v[o + x] + 2) >> 2;
    for (let y = 0; y < h; y++) { const b = Math.max(0, y - 1) * w, c = Math.min(h - 1, y + 1) * w, o = y * w; for (let x = 0; x < w; x++) v[o + x] = (t[b + x] + t[c + x] + 2 * t[o + x] + 2) >> 2; } return;
  }
  for (let y = 0; y < h; y++) for (let x = 0, o = y * w; x < w; x++) { const a = x > 1 ? x - 2 : 0, b = x ? x - 1 : 0, c = x < w - 1 ? x + 1 : x, d = x < w - 2 ? x + 2 : w - 1; t[o + x] = (v[o + a] + v[o + d] + 4 * (v[o + b] + v[o + c]) + 6 * v[o + x] + 8) >> 4; }
  for (let y = 0; y < h; y++) { const a = Math.max(0, y - 2) * w, b = Math.max(0, y - 1) * w, c = Math.min(h - 1, y + 1) * w, d = Math.min(h - 1, y + 2) * w, o = y * w; for (let x = 0; x < w; x++) v[o + x] = (t[a + x] + t[d + x] + 4 * (t[b + x] + t[c + x]) + 6 * t[o + x] + 8) >> 4; }
}
/** How much the paper itself still flickers, 0 to 1. */
function flicker(d, w, h) {
  const q = new Uint32Array(256); let n = 0; for (let y = 5; y < h - 5; y += 5) for (let x = 5; x < w - 5; x += 5) { const a = d[(y * w + x) * 4], b = d[(y * w + x + 4) * 4], c = d[((y + 4) * w + x) * 4]; if (a > 150 && b > 150 && c > 150) { q[Math.abs(a - b)]++; n++; } }
  let i = 0; for (let s = 0; i < 255 && (s += q[i]) < n * 0.9; ) i++; return i / 255;
}
/** Specks go: a dot no larger than a full stop with nothing else around it. d: grey picture, already white and dark. */
function specks(d, w, h, k) {
  const S = new Uint32Array((w + 1) * (h + 1)), W = w + 1; for (let y = 0; y < h; y++) for (let x = 0, s = 0; x < w; x++) { if (d[(y * w + x) * 4] < 190) s++; S[(y + 1) * W + x + 1] = S[y * W + x + 1] + s; }
  const near = Math.max(2, Math.round(k * 0.8)), far = Math.round(k * 4), all = (x, y, r) => { const a = Math.max(0, x - r), b = Math.min(w, x + r + 1), c = Math.max(0, y - r), e = Math.min(h, y + r + 1); return S[e * W + b] - S[c * W + b] - S[e * W + a] + S[c * W + a]; };
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { if (d[(y * w + x) * 4] >= 190) continue; const n = all(x, y, near * 2); if (n > near * near * 4 || n !== all(x, y, far)) continue; for (let q = Math.max(0, y - near * 2); q <= Math.min(h - 1, y + near * 2); q++) for (let p = Math.max(0, x - near * 2); p <= Math.min(w - 1, x + near * 2); p++) { const j = (q * w + p) * 4; d[j] = d[j + 1] = d[j + 2] = 255; } }
}
/** A stamp or a signature in colour across black words is made pale. Colour that has no black under it stays: it may be a heading or a stamp to be read. */
function stamps(d, w, h, k) {
  const tops = [0, 1, 2].map((c) => { const q = new Uint32Array(256); let n = 0; for (let i = c; i < d.length; i += 44) { q[d[i]]++; n++; } let i = 255, s = 0; while (i > 1 && (s += q[i]) < n * 0.25) i--; return i; });
  const z = Math.max(6, Math.round(k * 2.6)), W = Math.ceil(w / z), H = Math.ceil(h / z), col = new Uint16Array(W * H), neu = new Uint16Array(W * H), seen = new Uint8Array(W * H);
  for (let y = 0; y < h; y += 2) for (let x = 0, o = ((y / z) | 0) * W; x < w; x += 2) { const i = (y * w + x) * 4, a = d[i] / tops[0], b = d[i + 1] / tops[1], c = d[i + 2] / tops[2], hi = Math.max(a, b, c), lo = Math.min(a, b, c); if (hi - lo > 0.05 && lo < 0.88) col[o + ((x / z) | 0)]++; else if (hi < 0.62) neu[o + ((x / z) | 0)]++; }
  const need = (z / 2) ** 2 * 0.16;
  for (let s = 0; s < col.length; s++) {
    if (seen[s] || col[s] < need) continue; const st = [s], all = []; seen[s] = 1; let a = 0, b = 0;
    while (st.length) { const i = st.pop(), x = i % W, y = (i / W) | 0; all.push(i); a += col[i]; b += neu[i]; for (let q = Math.max(0, y - 2); q <= Math.min(H - 1, y + 2); q++) for (let p = Math.max(0, x - 2); p <= Math.min(W - 1, x + 2); p++) { const j = q * W + p; if (!seen[j] && col[j] >= need) { seen[j] = 1; st.push(j); } } }
    const ys = all.map((i) => (i / W) | 0); if (all.length < 40 || b < a * 0.032 || (Math.max(...ys) - Math.min(...ys)) * z < k * 28) continue; // one line of colour is a word that was filled in
    for (const i of new Set(all.flatMap((i) => [-W - 1, -W, 1 - W, -1, 0, 1, W - 1, W, W + 1].map((q) => i + q)))) { const X = (i % W) * z, Y = ((i / W) | 0) * z; if (i < 0 || i >= col.length) continue; for (let y = Y; y < Math.min(h, Y + z); y++) for (let x = X; x < Math.min(w, X + z); x++) { const j = (y * w + x) * 4, p = d[j] / tops[0], q = d[j + 1] / tops[1], r = d[j + 2] / tops[2], hi = Math.max(p, q, r); if (hi - Math.min(p, q, r) > 0.03) { const v = clamp((hi - 0.3) / 0.45, 0, 1); for (const c of [0, 1, 2]) d[j + c] = Math.max(d[j + c], tops[c] * v); } } }
  }
}
/** Works in place. Paper that is grey, uneven or full of specks becomes white, with dark letters on it. A white page is left alone, only its long lines go. */
export function ready(c) {
  const w = c.width, h = c.height, g = c.getContext("2d"), im = g.getImageData(0, 0, w, h), d = im.data; stamps(d, w, h, c.scale || Math.max(w, h) / 842); g.putImageData(im, 0, 0); const v = greys(d, w * h);
  if (!white(v)) {
    soften(v, w, h, (c.scale || Math.max(w, h) / 842) < 3.4); for (let i = 0; i < v.length; i++) d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = v[i]; g.putImageData(im, 0, 0); clean(c);
    // What is nearly as light as the paper goes. The more it flickers, the more has to go. On a clear page nearly all stays, or thin strokes would go too.
    const jm = g.getImageData(0, 0, w, h), e = jm.data, top = clamp(1 - 2.5 * flicker(e, w, h), 0.65, 0.97) * 255, k = 255 / (top - 25); for (let i = 0; i < e.length; i += 4) e[i] = e[i + 1] = e[i + 2] = (e[i] - 25) * k; specks(e, w, h, c.scale || Math.max(w, h) / 842); g.putImageData(jm, 0, 0);
  }
  c.scale ||= Math.max(w, h) / 842; return c;
}

/** The light made even and no more, for writing with strokes too fine for the cleaning above: each dot is divided by the paper around it, and what is nearly as light as the paper becomes white. */
function even(c) {
  const w = c.width, h = c.height, g = c.getContext("2d"), im = g.getImageData(0, 0, w, h), d = im.data, v = greys(d, w * h), q = 4, W = Math.ceil(w / q), H = Math.ceil(h / q), n = new Uint32Array(256); if (white(v)) return false; let k = new Float32Array(W * H), m = new Uint8Array(W * H);
  for (let y = 0; y < h; y++) for (let x = 0, o = ((y / q) | 0) * W, r = y * w; x < w; x++) { k[o + ((x / q) | 0)] += v[r + x]; m[o + ((x / q) | 0)]++; } k = k.map((x, i) => x / m[i]); for (const x of k) n[x | 0]++;
  const at = (p) => { let i = 0; for (let s = 0; i < 255 && (s += n[i]) < k.length * p; ) i++; return i; }, top = at(0.9); if (at(0.5) < top * 0.4) return false; // light writing on a dark page
  // The brightest nearby, then the darkest of those, then the usual of those. Writing wider than this is a dark picture or a coloured bar, and is no shadow.
  const z = Math.max(4, Math.round(Math.max(W, H) / 50)), line = (f, dx, dy) => { const o = new Float32Array(k.length); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const a = []; for (let i = -z; i <= z; i++) a.push(k[clamp(y + i * dy, 0, H - 1) * W + clamp(x + i * dx, 0, W - 1)]); o[y * W + x] = f(a); } k = o; };
  for (const f of [(a) => Math.max(...a), (a) => Math.min(...a), (a) => a.reduce((x, y) => x + y) / a.length]) { line(f, 1, 0); line(f, 0, 1); }
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4, p = k[((y / q) | 0) * W + ((x / q) | 0)], t = clamp((p / top - 0.38) / 0.1, 0, 1), b = p * t + top * (1 - t); d[i] = d[i + 1] = d[i + 2] = (v[i >> 2] / b) * 255; }
  const e = clamp(1 - 1.5 * flicker(d, w, h), 0.7, 0.95); for (let i = 0; i < d.length; i += 4) d[i] = d[i + 1] = d[i + 2] = d[i] / e; g.putImageData(im, 0, 0); return true;
}
/** What is white on by, the same page with only its light made even, becomes white on c too: on an empty part of a photo the cleaning above leaves specks, and they would be read as letters. */
function only(c, by) {
  const w = c.width, h = c.height, g = c.getContext("2d"), im = g.getImageData(0, 0, w, h), d = im.data, e = by.getContext("2d").getImageData(0, 0, w, h).data, z = Math.max(6, Math.round(c.scale * 3)), W = Math.ceil(w / z), H = Math.ceil(h / z), n = new Uint16Array(W * H);
  for (let y = 0; y < h; y++) for (let x = 0, o = ((y / z) | 0) * W; x < w; x++) if (e[(y * w + x) * 4] < 246) n[o + ((x / z) | 0)]++;
  const near = (X, Y) => { for (let y = Math.max(0, Y - 1); y <= Math.min(H - 1, Y + 1); y++) for (let x = Math.max(0, X - 1); x <= Math.min(W - 1, X + 1); x++) if (n[y * W + x] >= z * z * 0.05) return true; return false; };
  for (let Y = 0; Y < H; Y++) for (let X = 0; X < W; X++) if (!near(X, Y)) for (let y = Y * z; y < Math.min(h, Y * z + z); y++) for (let x = X * z; x < Math.min(w, X * z + z); x++) { const i = (y * w + x) * 4; d[i] = d[i + 1] = d[i + 2] = 255; }
  g.putImageData(im, 0, 0);
}

/* ---------- Reading all of it ---------- */
const abc = (s) => (s.match(/[\p{L}\p{M}]/gu) || []).length, sum = (l, f) => l.reduce((n, x) => n + f(x), 0), mid = (a) => (a.length ? [...a].sort((x, y) => x - y)[a.length >> 1] : 0);
const over = (a, b) => { const w = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), h = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0); return w > 0 && h > 0 ? (w * h) / Math.max(1, Math.min((a.x1 - a.x0) * (a.y1 - a.y0), (b.x1 - b.x0) * (b.y1 - b.y0))) : 0; };
const linesIn = (data) => (data.blocks || []).flatMap((b, i) => b.paragraphs.flatMap((p, k) => p.lines.map((l) => ({ ...l, part: i + "." + k }))));
/** The words of a line in the order they are read. */
const inLine = (ws) => { const d = isRtl(ws.map((x) => x.text).join(" ")) ? -1 : 1; return ws.sort((a, b) => (a.bbox.x0 - b.bbox.x0) * d); }, hangul = (s) => /\p{Script=Hangul}/u.test(s || ""); // Korean words come in pieces, and only the text of the line has their spaces: such lines stay as they are
const boxOf = (ws) => ({ x0: Math.min(...ws.map((w) => w.bbox.x0)), y0: Math.min(...ws.map((w) => w.bbox.y0)), x1: Math.max(...ws.map((w) => w.bbox.x1)), y1: Math.max(...ws.map((w) => w.bbox.y1)) });
const copyOf = (c) => { const o = document.createElement("canvas"); o.width = c.width; o.height = c.height; o.getContext("2d", { willReadFrequently: true }).drawImage(c, 0, 0); return o; };
const inkIn = (c) => { const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 0; i < d.length; i += 12) if (d[i] < 120) n++; return n; };
const baseAt = (l, x) => l.baseline.y0 + ((x - l.baseline.x0) * (l.baseline.y1 - l.baseline.y0)) / Math.max(1, l.baseline.x1 - l.baseline.x0);

/** Runs fn, then sets the reader back. After Stop there is no reader left to set back. */
async function after(fn, back) { let r; try { r = await fn(); } catch (e) { if (e?.name !== "Stopped") await back(); throw e; } await back(); return r; }

/** The reader sometimes leaves out a line, or half of one. What was read is painted over, and what is left is read again. */
async function missed(c, w, lines) {
  const ws = lines.flatMap((l) => l.words), high = mid(ws.map((x) => x.bbox.y1 - x.bbox.y0)); if (!high) return lines;
  const all = inkIn(c), o = copyOf(c), g = o.getContext("2d"), keep = ws.filter((x) => x.confidence >= 20 && x.bbox.y1 - x.bbox.y0 < high * 3), m = Math.round(high * 0.14); g.fillStyle = "#fff"; for (const { bbox: b } of keep) g.fillRect(b.x0 - m, b.y0 - m, b.x1 - b.x0 + 2 * m, b.y1 - b.y0 + 2 * m);
  const left = inkIn(o); if (left < all * 0.025) { o.width = 0; return lines; }
  await w.setParameters({ tessedit_pageseg_mode: "11" }); const { data } = await after(() => w.recognize(o, {}, { blocks: true }), () => w.setParameters({ tessedit_pageseg_mode: "6" })); o.width = 0;
  const fresh = linesIn(data).map((l) => ({ ...l, part: "", words: l.words.filter((x) => { const h = x.bbox.y1 - x.bbox.y0; return x.confidence >= 55 && /[\p{L}\p{N}]/u.test(x.text) && h > high * 0.4 && h < high * 2.2 && !keep.some((q) => over(q.bbox, x.bbox) > 0.3); }) })).filter((l) => l.words.length && sum(l.words, (x) => x.text.length) > 1);
  if (!fresh.length) return lines; const res = lines.map((l) => ({ ...l, words: [...l.words] })), loose = [];
  for (const l of fresh) {
    // A word that belongs into a line goes there, in place of what was read badly at that spot.
    const rest = l.words.filter((x) => {
      const b = x.bbox, y = (b.y0 + b.y1) / 2, r = res.find((q) => q.words.some((t) => over(t.bbox, b) > 0.5)) || res.find((q) => y > q.bbox.y0 && y < q.bbox.y1 && q.bbox.y1 - q.bbox.y0 < high * 3 && Math.abs(baseAt(q, (b.x0 + b.x1) / 2) - baseAt(l, (b.x0 + b.x1) / 2)) < high * 0.35); if (!r) return true;
      const old = r.words.filter((q) => over(q.bbox, b) > 0.3); if (old.some((q) => q.confidence >= x.confidence)) return false; if (!hangul(r.text)) r.words = inLine([...r.words.filter((q) => !old.includes(q)), x]); return false;
    });
    if (rest.length) loose.push({ ...l, words: rest, bbox: boxOf(rest) });
  }
  const got = loose.flatMap((l) => l.words); return [...res.map((l) => ({ ...l, words: l.words.filter((x) => keep.includes(x) || !got.some((q) => over(q.bbox, x.bbox) > 0.3)) })).filter((l) => l.words.length), ...loose];
}

/** Is this a paper with a grey ground, but clear? */
function calm(c) { const w = c.width, h = c.height, d = c.getContext("2d").getImageData(0, 0, w, h).data; return !white(greys(d, w * h)) && flicker(d, w, h) < 0.05; }
/** Only these lines of a picture, on white, or on the grey of the paper so that no edge shows. */
function alone(c, lines, ground = "#fff") {
  const o = document.createElement("canvas"); o.width = c.width; o.height = c.height; const g = o.getContext("2d", { willReadFrequently: true }), m = 4; g.fillStyle = ground; g.fillRect(0, 0, o.width, o.height);
  for (const { bbox: b } of lines) g.drawImage(c, b.x0 - m, b.y0 - m, b.x1 - b.x0 + 2 * m, b.y1 - b.y0 + 2 * m, b.x0 - m, b.y0 - m, b.x1 - b.x0 + 2 * m, b.y1 - b.y0 + 2 * m); return o;
}
const same = (l) => l.map((x) => x.text).join(" "), mean = (l) => sum(l, (x) => x.confidence * x.text.length) / sum(l, (x) => x.text.length);
/** The usual grey of a page. */
function paperOf(c) { const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data, n = new Uint32Array(256); let k = 0; for (let i = 0; i < d.length; i += 28) n[(d[i] * 2 + d[i + 1] * 5 + d[i + 2]) >> 3]++, k++; let v = 0; for (let t = 0; v < 255 && (t += n[v]) < k / 2; v++); return `rgb(${v},${v},${v})`; }
/** On a clear page the whitening can close a small gap in a letter: B becomes 8. So lines that are not sure are read as they are too. Where the two differ a third look decides, or else the surer one counts. c: the page as it is. */
async function again(c, w, lines) {
  const read = async (q) => linesIn((await w.recognize(q, {}, { blocks: true })).data).flatMap((l) => l.words).filter((x) => /[\p{L}\p{N}]/u.test(x.text)), unsure = lines.filter((l) => !hangul(l.text) && l.words.some((x) => x.confidence <= 95)); if (!unsure.length) return lines;
  const part = alone(c, unsure, paperOf(c)), more = await read(part), open = []; part.width = 0; // only lines with an unsure word: noise on the empty part of a page would be read as thousands of letters
  for (const l of unsure) { const done = new Set(); for (const x of l.words) {
    if (done.has(x) || x.confidence > 95) continue; const n = more.filter((t) => over(t.bbox, x.bbox) > 0.5); if (!n.length) continue; const o = l.words.filter((t) => n.some((q) => over(q.bbox, t.bbox) > 0.5)); if (!o.length || o.some((t) => done.has(t))) continue; o.forEach((t) => done.add(t)); if (same(o) !== same(n)) open.push({ l, o, n });
  } }
  if (!open.length) return lines; let third = []; const q = alone(c, [...new Set(open.map((x) => x.l))]); clean(q); third = await read(q); q.width = 0;
  for (const { l, o, n } of open) { const box = boxOf([...o, ...n]), t = same(inLine(third.filter((x) => over(x.bbox, box) > 0.5))), sw = t === same(n) || (t !== same(o) && mean(n) > mean(o)); if (sw) l.words = inLine([...l.words.filter((t) => !o.includes(t)), ...n]); }
  return lines;
}

const SCRIPT = { hin: "Devanagari", mar: "Devanagari", ben: "Bengali", guj: "Gujarati", tam: "Tamil", tel: "Telugu", kan: "Kannada", ara: "Arabic", rus: "Cyrillic", ukr: "Cyrillic", kor: "Hangul", chi_sim: "Han", jpn: "Han" };
const INDIA = /hin|mar|ben|guj|tam|tel|kan/;
/** With two languages at once, a word of one is sometimes taken for letters of the other. Such lines are read again in their own language alone, and only the strange words are changed. */
async function strange(c, w, lines) {
  const langs = w.langs || "", l = langs.split("+"), own = l.find((k) => SCRIPT[k]); if (l.length !== 2 || !own || !l.includes("eng")) return lines;
  const mine = new RegExp(`\\p{Script=${SCRIPT[own]}}`, "gu"), latin = /[A-Za-z]/g, count = (s, r) => (s.match(r) || []).length, jobs = [];
  for (const x of lines) { const a = sum(x.words, (q) => (q.confidence > 60 ? count(q.text, mine) : 0)), b = sum(x.words, (q) => (q.confidence > 60 ? count(q.text, latin) : 0)); const bad = sum(x.words, (q) => q.confidence) / x.words.length < 72 && a <= b * 1.5 && sum(x.words, (q) => count(q.text, latin)) > 3; // a line that is read badly in the other letters
    if (!bad && (a + b < 6 || a <= b * 1.5)) continue; const odd = x.words.filter((q) => q.confidence < 88 && (count(q.text, latin) || (!/[\p{L}\p{N}]/u.test(q.text) && q.confidence < 60 && q.bbox.x1 - q.bbox.x0 > (x.bbox.y1 - x.bbox.y0) * 0.5))); if (odd.length) jobs.push({ x, odd, bad }); }
  if (!jobs.length) return lines;
  await after(async () => {
    const o = alone(c, jobs.map((j) => j.x));
    await w.reinitialize(own); await w.setParameters({ tessedit_pageseg_mode: "6" }); const { data } = await w.recognize(o, {}, { blocks: true }); o.width = 0; const again = linesIn(data).flatMap((q) => q.words);
    for (const { x, odd, bad } of jobs) for (const q of odd) {
      const at = x.words.indexOf(q); if (at < 0) continue; const r = again.filter((t) => over(t.bbox, q.bbox) > 0.5 && (t.bbox.x0 + t.bbox.x1) / 2 > x.bbox.x0 && (t.bbox.y0 + t.bbox.y1) / 2 > x.bbox.y0 && (t.bbox.y0 + t.bbox.y1) / 2 < x.bbox.y1); if (!r.length || !r.some((t) => count(t.text, mine))) continue;
      // The new word may be wider and stand for its neighbours too: those go only when they are as strange.
      const near = x.words.filter((t) => r.some((n) => over(n.bbox, t.bbox) > 0.5)), sure = sum(r, (t) => t.confidence) / r.length, was = sum(near, (t) => t.confidence) / near.length; if (sure < (bad ? Math.max(60, was + 5) : Math.max(45, was - 25)) || near.some((t) => !odd.includes(t) && t.confidence > sure)) continue;
      x.words = inLine([...x.words.filter((t) => !near.includes(t)), ...r]);
    }
  }, async () => { await w.reinitialize(langs); await w.setParameters({ tessedit_pageseg_mode: "6" }); });
  return lines;
}

/** English leads in Indian writing, as it knows the figure 1. But it takes figures of that writing for its own: ११ becomes 22. So on a page with such figures, and where a number is not sure, the numbers are read again in the own language alone. Only a sure reading in figures of that writing counts. */
async function figures(c, w, lines) {
  const langs = w.langs || "", [a, own, more] = langs.split("+"); if (a !== "eng" || !SCRIPT[own] || more) return lines;
  const theirs = /^[\p{P}\p{S}]*(?:(?![0-9])\p{Nd}[\p{P}\p{S}]*)+$/u, page = lines.some((l) => l.words.some((x) => theirs.test(x.text))), mine = new RegExp(`\\p{Script=${SCRIPT[own]}}`, "u"), jobs = []; if (!lines.some((l) => mine.test(l.words.map((x) => x.text).join("")))) return lines;
  // 3१/०१/२०२६: one number in two kinds of figures. The few follow the many, and the word stays one to be checked.
  for (const l of lines) for (const x of l.words) { const own = x.text.match(/(?![0-9])\p{Nd}/gu), few = x.text.match(/[0-9]/g); if (own && few && own.length >= few.length) { const z = own[0].codePointAt(0); let zero = z; while (/\p{Nd}/u.test(String.fromCodePoint(zero - 1))) zero--; x.text = x.text.replace(/[0-9]/g, (d) => String.fromCodePoint(zero + +d)); x.confidence = Math.min(x.confidence, 50); } }
  for (const l of lines) { const odd = l.words.filter((x) => !/\p{L}/u.test(x.text) && (theirs.test(x.text) ? x.confidence < 85 : /\d/.test(x.text) ? page || x.confidence < 75 : page && /\p{S}/u.test(x.text) && x.confidence < 88)); if (odd.length) jobs.push({ l, odd }); } if (!jobs.length) return lines;
  await after(async () => {
    const o = alone(c, jobs.map((j) => j.l)); await w.reinitialize(own); await w.setParameters({ tessedit_pageseg_mode: "6" }); const more = linesIn((await w.recognize(o, {}, { blocks: true })).data).flatMap((l) => l.words); o.width = 0;
    for (const { l, odd } of jobs) for (const x of odd) { const n = more.filter((t) => over(t.bbox, x.bbox) > 0.5); if (n.length === 1 && (theirs.test(x.text) ? n[0].confidence >= Math.max(65, x.confidence + 10) : n[0].confidence >= 80 || (page && x.confidence < 75 && n[0].confidence > Math.max(50, x.confidence))) && theirs.test(n[0].text) && Math.abs(n[0].bbox.x1 - n[0].bbox.x0 - x.bbox.x1 + x.bbox.x0) < (x.bbox.y1 - x.bbox.y0) * 0.8) l.words = inLine([...l.words.filter((t) => t !== x), n[0]]); }
  }, async () => { await w.reinitialize(langs); await w.setParameters({ tessedit_pageseg_mode: "6" }); });
  return lines;
}

/** A line that was found later goes above or below the one nearest to it. */
function inOrder(lines) {
  const o = lines.filter((l) => l.part !== "");
  for (const l of lines.filter((l) => l.part === "").sort((a, b) => a.bbox.y0 - b.bbox.y0)) {
    const at = o.findIndex((q) => q.bbox.y0 > l.bbox.y0 && Math.min(q.bbox.x1, l.bbox.x1) > Math.max(q.bbox.x0, l.bbox.x0)); if (at < 0) o.push({ ...l, part: "last" }); else o.splice(at, 0, { ...l, part: o[at].part });
  } return o;
}

/** The words of a table with lines, row by row. The reader often takes its columns for columns of text. rule: from scanRules(), k: dots for each point. */
function byRows(lines, rule, k) {
  const hs = rule.h.map((q) => ({ p: q.p * k, a: q.a * k, b: q.b * k })).sort((a, b) => a.p - b.p), vs = rule.v.map((q) => ({ p: q.p * k, a: q.a * k, b: q.b * k })), used = new Set();
  for (const top of hs) {
    if (used.has(top)) continue; const near = (a, b) => Math.abs(a - b) < 12 * k, g = [top]; used.add(top);
    // Lines of the same width below each other, with upright lines between them.
    for (const q of hs) if (!used.has(q) && q.p > g.at(-1).p && near(q.a, top.a) && near(q.b, top.b) && vs.filter((v) => v.p > top.a - 12 * k && v.p < top.b + 12 * k && v.a < q.p - 2 * k && v.b > g.at(-1).p + 2 * k).length > 2) { used.add(q); if (q.p - g.at(-1).p > 6 * k) g.push(q); }
    if (g.length < 3) continue; const cuts = [...new Set(vs.filter((v) => v.p > top.a + 12 * k && v.p < top.b - 12 * k && v.a < g.at(-1).p && v.b > top.p).map((v) => Math.round(v.p)))].sort((a, b) => a - b), rows = g.slice(1).map((q, i) => ({ y0: g[i].p, y1: q.p, ws: [] })), rest = []; let at = -1;
    for (const l of lines) {
      const out = []; for (const x of l.words) { const y = (x.bbox.y0 + x.bbox.y1) / 2, m = (x.bbox.x0 + x.bbox.x1) / 2, row = !hangul(l.text) && m > top.a - 4 * k && m < top.b + 4 * k && rows.find((q) => y > q.y0 && y < q.y1); if (row) row.ws.push({ x, l, c: cuts.filter((v) => v < m).length }); else out.push(x); }
      if (out.length < l.words.length && at < 0) at = rest.length; if (out.length) rest.push(out.length === l.words.length ? l : { ...l, words: out, bbox: boxOf(out) });
    }
    if (at < 0) continue; const made = [], make = (ws) => { const words = inLine(ws.map((w) => w.x)), a = ws.reduce((p, q) => (q.x.bbox.x0 < p.x.bbox.x0 ? q : p)), b = ws.reduce((p, q) => (q.x.bbox.x1 > p.x.bbox.x1 ? q : p)), box = boxOf(words); made.push({ ...a.l, words, part: "t" + top.p, text: "", bbox: box, baseline: { ...a.l.baseline, x0: box.x0, y0: baseAt(a.l, a.x.bbox.x0), x1: box.x1, y1: baseAt(b.l, b.x.bbox.x1) } }); };
    for (const { ws } of rows) {
      if (!ws.length) continue; const high = mid(ws.map((w) => w.x.bbox.y1 - w.x.bbox.y0)), base = (w) => baseAt(w.l, (w.x.bbox.x0 + w.x.bbox.x1) / 2), split = (l) => { const o = []; for (const w of [...l].sort((a, b) => base(a) - base(b))) { const q = o.at(-1); if (q && base(w) - base(q.at(-1)) < high * 0.6) q.push(w); else o.push([w]); } return o; };
      const rs = split(ws), full = rs.filter((l) => new Set(l.map((w) => w.c)).size > 2).length; if (rs.length === 1 || full > 1) rs.forEach(make); else for (let c = 0; c <= cuts.length; c++) split(ws.filter((w) => w.c === c)).forEach(make); // a cell with several lines is read to its end
    }
    // It stands where its first words stood, or below the words above it.
    const above = rest.findLastIndex((l) => l.bbox.y1 < top.p + 6 * k && l.bbox.x1 > top.a && l.bbox.x0 < top.b); rest.splice(above < 0 ? Math.min(at, rest.length) : above + 1, 0, ...made); lines = rest;
  } return lines;
}

/** The page is read as one block, line after line across the whole width, since the reader's own search for columns loses lines. Columns are taken apart here: a white lane down several lines, with sentences on both sides of it. */
function lanes(lines, dark, deep = 0) {
  if (lines.length < 4 || deep > 3) return lines; const high = mid(lines.map((l) => l.bbox.y1 - l.bbox.y0)), cand = [], table = (l) => l.part[0] === "t" || hangul(l.text);
  for (const l of lines) if (!table(l)) { const w = [...l.words].sort((a, b) => a.bbox.x0 - b.bbox.x0); for (let i = 1; i < w.length; i++) if (w[i].bbox.x0 - w[i - 1].bbox.x1 > high * 0.9) cand.push((w[i].bbox.x0 + w[i - 1].bbox.x1) / 2); }
  let best = null; const side = (l, x, right) => l.words.filter((w) => (w.bbox.x0 + w.bbox.x1) / 2 > x === right);
  for (const x of cand) {
    let from = 0; const end = (to, at = from) => {
      const l = lines.slice(at, to), both = l.filter((q) => side(q, x, false).length && side(q, x, true).length); if (both.length < 4 || both.length <= (best?.n || 0)) return;
      const wide = (q) => Math.min(...side(q, x, true).map((w) => w.bbox.x0)) - Math.max(...side(q, x, false).map((w) => w.bbox.x1)), gap = both.map(wide).sort((p, q) => p - q); if (gap[Math.floor(gap.length / 5)] < high * 0.7) return; // spaces between words that happen to stand below each other
      const edge = (q) => (isRtl(q.text) ? Math.max(...side(q, x, false).map((w) => w.bbox.x1)) : Math.min(...side(q, x, true).map((w) => w.bbox.x0))), usual = mid(both.map(edge)), slim = both.find((q) => wide(q) < gap[gap.length >> 1] * 0.5 && Math.abs(edge(q) - usual) > high * 0.5), n = lines.indexOf(slim); if (slim) return n - at < to - n ? end(to, n + 1) : end(n, at); // a heading across both columns
      const text = [false, true].every((r) => { const q = l.map((y) => side(y, x, r)).filter((y) => y.length), wide = q.map((y) => { const b = boxOf(y); return b.x1 - b.x0; }), top = Math.max(...wide); return top > high * 5 && mid(wide) > top * 0.72 && mid(q.map((y) => sum(y, (z) => z.text.length))) > 9; }); if (text && dark(x, Math.min(...both.map((q) => q.bbox.y0)), Math.max(...both.map((q) => q.bbox.y1))) < 0.08) best = { x, from: at, to, n: both.length };
    };
    lines.forEach((l, i) => { if (table(l) || l.words.some((w) => w.confidence > 60 && w.text.length > 1 && w.bbox.x0 < x && w.bbox.x1 > x)) { end(i); from = i + 1; } }); end(lines.length);
  }
  if (!best) return lines; const { x, from, to } = best, half = (r) => lines.slice(from, to).flatMap((l) => { const words = side(l, x, r); if (!words.length) return []; const bbox = boxOf(words); return [{ ...l, words, bbox, part: `${l.part}${r ? "r" : "l"}${deep}`, baseline: { ...l.baseline, x0: bbox.x0, y0: baseAt(l, bbox.x0), x1: bbox.x1, y1: baseAt(l, bbox.x1) } }]; }), a = lanes(half(false), dark, deep + 1), b = lanes(half(true), dark, deep + 1), rtl = isRtl(lines.slice(from, to).map((l) => l.text).join(" "));
  return [...lines.slice(0, from), ...(rtl ? [...b, ...a] : [...a, ...b]), ...lines.slice(to)];
}

/** Takes a point from the straightened page back to the page as it was. */
function backTo(m, l) {
  const pt = (x, y) => m.transformPoint({ x, y }), box = (b) => { const p = pt((b.x0 + b.x1) / 2, (b.y0 + b.y1) / 2), w = (b.x1 - b.x0) / 2, h = (b.y1 - b.y0) / 2; return { ...b, x0: p.x - w, y0: p.y - h, x1: p.x + w, y1: p.y + h }; };
  const a = pt(l.baseline.x0, l.baseline.y0), b = pt(l.baseline.x1, l.baseline.y1), words = l.words.map((x) => ({ ...x, bbox: box(x.bbox) })); return { ...l, words, bbox: boxOf(words), baseline: { ...l.baseline, x0: a.x, y0: a.y, x1: b.x, y1: b.y } };
}
/**
 * Reads page picture c with w, a worker from ocr(). -> {data: as from the reader, in dots of c, rule: long lines on the page, in points}
 * first: all that was read at first, the bad parts too. It tells if the language is wrong.
 * c is changed: it comes back white and clean, as far as that was needed.
 */
export async function readWhole(c, w) {
  // Chinese, Japanese and Korean signs have more fine strokes than the cleaning can keep. Only the light is made even and the page put straight. Then it is read as it is.
  if (/chi|jpn|kor/.test(w.langs || "")) {
    even(c); const tilt = lean(c), r = tilt && placed(c, -tilt, 1), k = tilt ? r.c : c, m = tilt && r.m.inverse(); k.scale = c.scale;
    await w.setParameters({ tessedit_pageseg_mode: "6", user_defined_dpi: String(Math.round(c.scale * 72)) }); const { data } = await w.recognize(k, {}, { blocks: true, text: true }); if (tilt) k.width = 0;
    for (const b of data.blocks || []) for (const p of b.paragraphs) { for (const l of p.lines) l.words = l.words.filter((x) => x.confidence > 10); if (tilt) p.lines = p.lines.filter((l) => l.words.length).map((l) => backTo(m, l)); } return { rule: scanRules(c), first: data, data };
  }
  // The share of rows with ink in them down a lane: a gap between words that comes from a stamp is not a lane.
  const dark = (x, y0, y1) => { const y = Math.round(y0), n = Math.max(1, Math.round(y1) - y), d = k.getContext("2d").getImageData(Math.max(0, Math.round(x) - 1), y, 3, n).data; let s = 0; for (let i = 0; i < n; i++) if (Math.min(d[i * 12], d[i * 12 + 4], d[i * 12 + 8]) < 120) s++; return s / n; };
  const sign = (x, l) => (/[\p{L}\p{N}]/u.test(x.text) ? x.confidence < (/\d/.test(x.text) ? 25 : x.text.replace(/[^\p{L}]/gu, "").length < 3 ? 35 : l.confidence > 70 ? 0 : 8) : x.confidence < 60 || (/^[|_~"'“”‘’.,:=«»\\/+-]+$/.test(x.text) && (x.confidence < 90 || /^[|_~]+$/.test(x.text)))); // specks and ends of lines
  const plain = calm(c) ? copyOf(c) : null, soft = INDIA.test(w.langs || "") && copyOf(c), on = soft && even(soft); ready(c); if (on) only(c, soft); if (soft) soft.width = 0; let k = c, back = null; const tilt = lean(c); if (tilt) { const r = placed(c, -tilt, 1); k = r.c; k.scale = c.scale; back = r.m.inverse(); }
  // One block is best everywhere but in Arabic, where the reader's own search for lines keeps more of the dots.
  const rule = scanRules(k); await w.setParameters({ tessedit_pageseg_mode: /ara/.test(w.langs || "") ? "3" : "6", user_defined_dpi: String(Math.round(c.scale * 72)) }); const all = linesIn((await w.recognize(k, {}, { blocks: true })).data).map((l) => ({ ...l, words: l.words.filter((x) => x.text.trim()) })).filter((l) => l.words.length); let lines = all.map((l) => ({ ...l, words: l.words.filter((x) => hangul(l.text) || !(x.bad = sign(x, l))) })).filter((l) => l.words.length);
  // Read badly all over: another language or another way up is what helps, and closer looks would only take time.
  const ws = lines.flatMap((l) => l.words), good = ws.length > 0 && sum(ws, (x) => x.confidence * x.text.length) / sum(ws, (x) => x.text.length) > 55;
  if (good) {
    lines = await missed(k, w, lines);
    // What looks like dirt may be a word that was read very badly: it stands in a line, as high as the others. It gets its chance in the next looks.
    const lost = all.flatMap((l) => l.words.filter((x) => { const h = x.bbox.y1 - x.bbox.y0, b = l.bbox.y1 - l.bbox.y0; return x.bad && h > b * 0.45 && h < b * 1.3 && x.bbox.x1 - x.bbox.x0 > h * 0.6; }));
    for (const x of lost) { const y = (x.bbox.y0 + x.bbox.y1) / 2, l = lines.find((q) => !hangul(q.text) && y > q.bbox.y0 && y < q.bbox.y1 && x.bbox.x0 > q.bbox.x0 - (q.bbox.y1 - q.bbox.y0) * 3 && x.bbox.x1 < q.bbox.x1 + (q.bbox.y1 - q.bbox.y0) * 3); if (l && !l.words.some((q) => over(q.bbox, x.bbox) > 0.3)) { l.words = inLine([...l.words, x]); } }
    if (plain) { const q = tilt ? placed(plain, -tilt, 1).c : plain; if (tilt) plain.width = 0; q.scale = c.scale; scanRules(q); lines = await again(q, w, lines); q.width = 0; }
    lines = await figures(k, w, await strange(k, w, lines)); if (lines.some((l) => l.words.some((x) => /[०-९]/.test(x.text)))) try { lines = (await import("./digits.js")).shapes(k, lines); } catch { /* the reading stays as it was */ }
    lines = lines.map((l) => ({ ...l, words: l.words.filter((x) => !x.bad) })).filter((l) => l.words.length);
  } lines = lanes(byRows(inOrder(lines), rule, k.scale), dark); if (tilt) { lines = lines.map((l) => backTo(back, l)); k.width = 0; const q = (p, x, y, s) => ({ ...p, ...s(back.transformPoint({ x: x * c.scale, y: y * c.scale })) }); rule.h = rule.h.map((p) => q(p, (p.a + p.b) / 2, p.p, (z) => ({ p: z.y / c.scale, a: z.x / c.scale - (p.b - p.a) / 2, b: z.x / c.scale + (p.b - p.a) / 2 }))); rule.v = rule.v.map((p) => q(p, p.p, (p.a + p.b) / 2, (z) => ({ p: z.x / c.scale, a: z.y / c.scale - (p.b - p.a) / 2, b: z.y / c.scale + (p.b - p.a) / 2 }))); }
  if (plain) plain.width = 0;
  // One form for each word, and no joiner at its end: nothing shows it, and a search in another program would miss the word.
  for (const l of lines) l.words = l.words.map((x) => ({ ...x, text: x.text.normalize("NFC").replace(/[\u200B-\u200D\uFEFF]+$/, "") }));
  const parts = []; for (const l of lines) { const text = hangul(l.text) ? l.text.trim() : l.words.map((x) => x.text).join(" "), q = { ...l, text }; if (parts.at(-1)?.[0].part === l.part) parts.at(-1).push(q); else parts.push([q]); }
  return { rule, first: { blocks: [{ paragraphs: [{ lines: tilt ? all.map((l) => backTo(back, l)) : all }] }] }, data: { text: parts.map((p) => p.map((l) => l.text).join("\n")).join("\n\n"), blocks: parts.map((p) => ({ paragraphs: [{ lines: p }] })) } };
}
