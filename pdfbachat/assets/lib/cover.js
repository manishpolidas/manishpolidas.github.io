// Aadhaar number cover: finds printed 12-digit numbers in a picture or PDF, puts a solid cover on the first eight digits, and paints the checked covers into a new picture or picture-only PDF.
// Words come from the PDF's own text where there is some, and from the text reader for pictures and scans. Nothing of the old file is copied: only pixels, after the covers are painted.
import { L, el, out, intake, loadImage, items, drawn, render, openJs, toBlob, toBytes, ocr, plural, stem, size, tick, UserError } from "./core.js";
import { dropzone, results, meter, busy, askPassword } from "./ui.js";
import { button, put } from "./kit.js";
import { lay } from "./redact.js";
import { exact } from "./editor.js";

const FULL = 16e6, READ = 2400, DPI = 200, SHOW = 30, RAD = Math.PI / 180, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mid = (a) => a.slice().sort((x, y) => x - y)[a.length >> 1];

/* ---------- The number ---------- */
// Verhoeff's check: digits combined as the ten turns and flips of a five-sided shape, each place shuffled once more than the one before it.
const turnFlip = (a, b) => (a < 5 ? (b < 5 ? (a + b) % 5 : 5 + ((a + b) % 5)) : b < 5 ? 5 + ((a - b) % 5) : (a - b + 5) % 5), SHUFFLE = [1, 5, 7, 6, 2, 8, 3, 0, 9, 4];
export const checks = (s) => { let c = 0; for (let i = 0; i < s.length; i++) { let d = +s[s.length - 1 - i]; for (let k = i % 8; k; k--) d = SHUFFLE[d]; c = turnFlip(c, d); } return c === 0; };
const good = (s) => s.length === 12 && s[0] > "1" && checks(s);
const LIKE = { O: 0, o: 0, D: 0, Q: 0, I: 1, l: 1, "|": 1, "!": 1, i: 1, Z: 2, z: 2, S: 5, s: 5, G: 6, b: 6, T: 7, B: 8, g: 9, q: 9 };
/** The same text, letter for letter, with every kind of digit, space and dash made plain. Text read off a picture also gets letters that stand in for digits put right. */
function plain(text, seen) {
  const t = text.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).replace(/[\u00a0\u2000-\u200a\u202f]/g, " ").replace(/[\u2010-\u2015\u2212]/g, "-");
  return !seen ? t : t.replace(/[^\s:]{3,}/g, (w) => { const n = w.replace(/\D/g, "").length; return n >= 2 && n >= w.length * 0.6 ? [...w].map((c) => LIKE[c] ?? c).join("").slice(0, w.length) : w; });
}
/**
 * Numbers in a laid out text: [{at: place of every digit, cut: how many to cover, val, kind: 12 or 16, sure}].
 * A 16-digit number (it may be a virtual ID) is reported as its own kind, never as a 12-digit one.
 */
export function findNumbers(text, seen = false) {
  const t = plain(text, seen), hits = [], add = (at, kind, sure) => { if (!hits.some((h) => h.at[0] <= at[at.length - 1] && at[0] <= h.at[h.at.length - 1])) hits.push({ at, kind, sure, cut: at.length - 4, val: at.map((i) => t[i]).join("") }); };
  const spots = (m) => [...m[0].matchAll(/\d/g)].map((x) => m.index + x.index), val = (at) => at.map((i) => t[i]).join("");
  // One digit to a box, as on forms.
  for (const m of t.matchAll(/(?<![^\s|:])\d(?:[ \t|]{1,4}\d){11,15}(?![ \t|]{0,4}\d)(?![^\s|.,])/g)) { const at = spots(m), v = val(at); if (at.length === 12) add(at, 12, good(v)); else if (at.length === 16) add(at, 16, false); }
  for (const m of t.matchAll(seen ? /\d(?: {0,2}[-.,'’`:;|_~]? {0,2}\d)*/g : /\d(?: {0,3}[-.]? {0,3}\d)*/g)) {
    let at = spots(m), g = [], before = t.slice(Math.max(0, m.index - 24), m.index); if (at.length < 12) continue;
    at.forEach((x, i) => (i && x === at[i - 1] + 1 ? g[g.length - 1]++ : g.push(1)));
    // The year of a date just before the number is not part of it.
    if (/\d ?[/.-]$/.test(before) && g.length > 1) { at = at.slice(g[0]); g = g.slice(1); before = " "; }
    if (/[+]\s?$/.test(before) || /^2,(10|5,5|3,3,4|4,6|6,4|5,3,2)$/.test(g)) continue; // a phone number with its country code
    const v = val(at), n = at.length, vid = /v\W?[i1l]\W?d|virtual/i.test(before), stuck = /[A-Za-z]$/.test(before) || /[A-Za-z]/.test(t[at[n - 1] + 1] || "");
    if (vid && n < 16 && !good(v)) { add(at, 16, false); continue; } // a virtual ID that was not read in full
    if (n === 12) { // A narrow gap between groups is easily lost when a picture is read, and a digit can come loose, so there it is enough that no group runs across a gap in a wrong place.
      let sum = 0; const ends = g.map((q) => (sum += q)), shape = /^(4,4,4|12)$/.test(g) || (seen && g.length < 5 && (ends.includes(4) || ends.includes(8))); if (good(v)) add(at, 12, !stuck && (shape || seen)); else if (shape && !stuck) add(at, 12, false); continue; }
    if (n === 16 && (/^(4,4,4,4|16)$/.test(g) || seen)) { const own = checks(v) || vid, w = [0, 4].find((k) => good(v.slice(k, k + 12))); if (own || w == null || g.length === 1) add(at, 16, false); else add(at.slice(w, w + 12), 12, false); continue; }
    // A longer row of numbers: look for groups of 4, 4 and 4 that pass the check.
    for (let k = 0, p = 0; k < g.length - 2; p += g[k++]) if (g[k] === 4 && g[k + 1] === 4 && g[k + 2] === 4 && good(v.slice(p, p + 12))) { add(at.slice(p, p + 12), 12, false); p += 8; k += 2; }
  }
  // Three groups of four, set far apart. In exact text that could be a row of a table, so there it must pass the check.
  for (const m of t.matchAll(/(?<!\d[ \t]*)\d{4}[ \t]+\d{4}[ \t]+\d{4}(?![ \t]*\d)/g)) { const at = spots(m), v = val(at), vid = /v\W?[i1l]\W?d\W*$/i.test(t.slice(Math.max(0, m.index - 9), m.index)); if (good(v)) add(at, 12, seen); else if (seen && !vid) add(at, 12, false); }
  // Broken over two lines.
  for (const m of t.matchAll(/(?<!\d[ -]?)\d{4}(?:[ -]?\d{4} ?-?\s?\n\s?\d{4}| ?-?\s?\n\s?\d{4}[ -]?\d{4})(?![ -]?\d)/g)) { const at = spots(m); if (good(val(at))) add(at, 12, false); }
  return hits.sort((a, b) => a.at[0] - b.at[0]);
}

/* ---------- Pixels ---------- */
/** The same picture in grey with shadows, waves and dark surroundings evened out. */
function even(c) {
  const { g, w, h } = grey(c), S = sums(g, w, h), r = Math.max(16, Math.round(Math.max(w, h) / 40)), o = el("canvas"); o.width = w; o.height = h; const q = o.getContext("2d"), m = q.createImageData(w, h);
  for (let y = 0, j = 0; y < h; y++) for (let x = 0; x < w; x++, j += 4) { m.data[j] = m.data[j + 1] = m.data[j + 2] = clamp(((g[y * w + x] + 8) / (S(x, y, r) + 8)) * 215, 0, 255); m.data[j + 3] = 255; } q.putImageData(m, 0, 0); return o;
}
/** Average brightness around any pixel, up to r away. */
function sums(g, w, h) {
  const S = new Float64Array((w + 1) * (h + 1)); for (let y = 0; y < h; y++) for (let x = 0, s = 0; x < w; x++) S[(y + 1) * (w + 1) + x + 1] = S[y * (w + 1) + x + 1] + (s += g[y * w + x]);
  return (x, y, r) => { const y0 = Math.max(0, y - r) * (w + 1), y1 = Math.min(h, y + r) * (w + 1), x0 = Math.max(0, x - r), x1 = Math.min(w, x + r); return (S[y1 + x1] - S[y0 + x1] - S[y1 + x0] + S[y0 + x0]) / ((x1 - x0) * ((y1 - y0) / (w + 1))); };
}
/** Any canvas turned by a (degrees) and scaled by k, on white. M maps the first onto the second. */
function turn(c, a, k) {
  const s = Math.abs(Math.sin(a * RAD)), q = Math.abs(Math.cos(a * RAD)), W = Math.max(1, Math.round((c.width * q + c.height * s) * k)), H = Math.max(1, Math.round((c.width * s + c.height * q) * k)), o = el("canvas"), M = new DOMMatrix().translateSelf(W / 2, H / 2).rotateSelf(a).scaleSelf(k).translateSelf(-c.width / 2, -c.height / 2);
  o.width = W; o.height = H; const g = o.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, W, H); g.imageSmoothingQuality = "high"; g.setTransform(M); g.drawImage(c, 0, 0); return { c: o, M };
}
function grey(c) { const { width: w, height: h } = c, d = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, w, h).data, g = new Uint8Array(w * h); for (let i = 0, j = 0; i < g.length; i++, j += 4) g[i] = (d[j] * 77 + d[j + 1] * 150 + d[j + 2] * 29) >> 8; return { g, w, h }; }
/** How far the lines of writing lean, in degrees (-45 to 45), and whether they run up the page. */
function lean(c, max = 45) {
  const k = Math.min(1, 700 / Math.max(c.width, c.height)), { g, w, h } = grey(turn(c, 0, k).c), hist = new Uint32Array(256); let lim = 255, n = 0;
  const e = (x, y) => Math.min(255, Math.abs(g[y * w + x] - g[y * w + x + 1]) + Math.abs(g[y * w + x] - g[(y + 1) * w + x]));
  for (let y = 4; y < h - 5; y++) for (let x = 4; x < w - 5; x++) hist[e(x, y)]++;
  while (lim > 12 && (n += hist[lim]) < w * h * 0.12) lim--;
  // Square by square. Writing is ragged across its lines and smooth along them. Woven cloth, tiles and noise look alike both ways inside a square, so taking the difference leaves them out.
  const Z = Math.max(60, Math.round(Math.max(w, h) / 5)), sq = [], R = Math.ceil(Z * 1.5), bins = new Float64Array(2 * R + 2);
  for (let y0 = 4; y0 < h - Z / 2; y0 += Z >> 1) for (let x0 = 4; x0 < w - Z / 2; x0 += Z >> 1) { const pts = []; for (let y = y0; y < Math.min(h - 5, y0 + Z); y++) for (let x = x0; x < Math.min(w - 5, x0 + Z); x++) if (e(x, y) >= lim) pts.push(x - x0, y - y0); if (pts.length > Z * 2) sq.push(pts); }
  const rough = (pts, u, v) => { bins.fill(0); for (let i = 0; i < pts.length; i += 2) { const d = pts[i] * u + pts[i + 1] * v + R, j = Math.floor(d), f = d - j; bins[j] += 1 - f; bins[j + 1] += f; } let t = 0; for (let i = 3; i < bins.length; i++) t += (bins[i] + bins[i - 1] - bins[i - 2] - bins[i - 3]) ** 2; return t; };
  const diff = (a) => { const s = Math.sin(a * RAD), q = Math.cos(a * RAD); let t = 0; for (const pts of sq) t += (rough(pts, -s, q) - rough(pts, q, s)) / pts.length; return t; }; let best = { a: 0, s: diff(0) * 1.05 };
  for (const [from, to, by] of [[-max, max, 1.5], [-1.5, 1.5, 0.25]]) { const c0 = by < 1 ? best.a : 0; for (let a = c0 + from; a <= c0 + to; a += by) { const s = diff(a); if (Math.abs(s) > Math.abs(best.s)) best = { a, s }; } }
  best.up = best.s < 0;
  return best;
}
/** Dark or light for every pixel, against the brightness around it. */
function ink({ g, w, h }) {
  const S = sums(g, w, h), r = Math.max(12, Math.round(Math.max(w, h) / 22)), b = new Uint8Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) b[y * w + x] = g[y * w + x] < S(x, y, r) * 0.9 ? 1 : 0;
  return b;
}
/** Rows of 8 to 20 separate marks of one height standing side by side, as printed digits do: [[{x0,y0,x1,y1}]]. */
function rowsOf(px) {
  const { w, h } = px, b = ink(px), st = new Int32Array(w * h), ms = [];
  for (let i = 0; i < b.length; i++) if (b[i] === 1) {
    let n = 1, x0 = w, x1 = 0, y0 = h, y1 = 0, area = 0; st[0] = i; b[i] = 2;
    while (n) { const p = st[--n], x = p % w, y = (p - x) / w; area++; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; for (let dy = -1; dy < 2; dy++) for (let dx = -1; dx < 2; dx++) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= w || Y >= h) continue; const q = Y * w + X; if (b[q] === 1) { b[q] = 2; st[n++] = q; } } }
    const W = x1 - x0 + 1, H = y1 - y0 + 1; if (H > 9 && H < h / 4 && W < H * 1.25 && W > H * 0.06 && area > H * 1.2) ms.push({ x0, y0, x1: x1 + 1, y1: y1 + 1, h: H, x: (x0 + x1) / 2, y: (y0 + y1) / 2 });
  }
  ms.sort((p, q) => p.x - q.x); const res = [];
  for (const m of ms) {
    let best = null; for (const r of res) { const e = r[r.length - 1], gap = m.x0 - e.x1, H = r.H; if (gap < -H * 0.2 || gap > H * 2.4 || Math.abs(m.h - H) > H * 0.14 + 1 || Math.abs(m.y - e.y) > H * 0.12 + Math.abs(m.x - e.x) * 0.2) continue; if (!best || gap < m.x0 - best[best.length - 1].x1) best = r; }
    if (best) { best.push(m); best.H = mid(best.map((q) => q.h)); } else { const r = [m]; r.H = m.h; res.push(r); }
  }
  return res.filter((r) => r.length > 7 && r.length < 21);
}
/** QR codes, found by the three square eyes in their corners: dark, light, dark, light, dark in the widths 1 1 3 1 1. */
function findQr(px) {
  const { w, h } = px, b = ink(px), at = (x, y) => b[y * w + x], eyes = [];
  const fits = (r) => { const m = (r[0] + r[1] + r[2] + r[3] + r[4]) / 7; return m >= 1 && [1, 1, 3, 1, 1].every((n, i) => Math.abs(r[i] - n * m) <= Math.max(0.9, n * m * 0.5)) && m; };
  /** The five runs through a point, along x or y: [middle, module size]. */
  const cross = (x, y, dx, dy, max) => { if (!at(x, y)) return null; const r = [0, 0, 0, 0, 0], end = [0, 0]; for (const [d, side] of [[-1, 0], [1, 1]]) { let px = x, py = y, on = 1; for (let k = 0; k < 3; k++) { let n = 0; while (px >= 0 && py >= 0 && px < w && py < h && at(px, py) === on && n < max) { n++; px += dx * d; py += dy * d; } if (!n || n >= max) return null; if (k) r[2 + d * k] = n; else { r[2] += n - (side ? 1 : 0); end[side] = n; } on ^= 1; } } const m = fits(r); return m ? [(dx ? x : y) + (end[1] - end[0]) / 2, m] : null; };
  for (let y = 1; y < h; y++) {
    const r = [0, 0, 0, 0, 0]; let c = 0, x0 = 0;
    for (let x = 0; x <= w; x++) {
      const v = x < w ? at(x, y) : 2; if (v === c) continue; r.shift(); r.push(x - x0); x0 = x; const was = c; c = v; if (was !== 1) continue;
      const m = fits(r); if (!m) continue; const cx = Math.round(x - r[4] - r[3] - r[2] / 2), v1 = cross(cx, y, 0, 1, m * 5); if (!v1) continue; const cy = Math.round(v1[0]), h1 = cross(cx, clamp(cy, 0, h - 1), 1, 0, m * 5); if (!h1 || Math.max(h1[1], v1[1]) > 1.6 * Math.min(h1[1], v1[1])) continue;
      const s = (h1[1] + v1[1]) / 2, row = clamp(cy, 0, h - 1) * w; if (px.g[row + clamp(Math.round(h1[0] + 2 * s), 0, w - 1)] - px.g[row + Math.round(h1[0])] < 45) continue; const e = eyes.find((q) => Math.hypot(q.x - h1[0], q.y - cy) < 2.5 * Math.max(s, q.m)); if (e) { e.x += (h1[0] - e.x) / ++e.n; e.y += (cy - e.y) / e.n; e.m += (s - e.m) / e.n; } else eyes.push({ x: h1[0], y: cy, m: s, n: 1 });
    }
  }
  const es = eyes.filter((e) => e.n > 1 && e.n > e.m).sort((a, b) => b.n - a.n).slice(0, 60), res = [];
  for (const A of es) for (const B of es) for (const C of es) {
    if (A === B || A === C || B === C) continue; const ux = B.x - A.x, uy = B.y - A.y, vx = C.x - A.x, vy = C.y - A.y; if (ux * vy - uy * vx <= 0) continue;
    const p = Math.hypot(ux, uy), q = Math.hypot(vx, vy), m = (A.m + B.m + C.m) / 3, d = (p + q) / 2, bad = Math.abs(p - q) / d + Math.abs((ux * vx + uy * vy) / (p * q)) + (Math.max(A.m, B.m, C.m) / Math.min(A.m, B.m, C.m) - 1) / 3; if (bad > 0.42 || d < 11 * m || d > 210 * m) continue;
    // Inside must be a fine mix of dark and light.
    let dark = 0, flips = 0, last = -1, n = 0; for (const f of [0.3, 0.42, 0.55, 0.68]) for (let i = 0; i < 200; i++) { const x = Math.round(A.x + ux * (i / 200) + vx * f), y = Math.round(A.y + uy * (i / 200) + vy * f); if (x < 0 || y < 0 || x >= w || y >= h) continue; const v = at(x, y); n++; dark += v; if (v !== last) flips++; last = v; }
    if (n < 700 || dark < n * 0.25 || dark > n * 0.75 || flips < 28) continue;
    const a = Math.atan2(uy, ux) / RAD, side = d + 11 * m; res.push({ bad, used: [A, B, C], x: (B.x + C.x) / 2, y: (B.y + C.y) / 2, w: side, h: side, a: a - Math.round(a / 90) * 90 });
  }
  const keep = []; for (const r of res.sort((a, b) => a.bad - b.bad)) if (!keep.some((k) => Math.hypot(k.x - r.x, k.y - r.y) < (k.w + r.w) / 2)) keep.push(r); return keep;
}

/* ---------- From digits to a cover ---------- */
/** Place of one laid out letter, in the frame of its page: middle, width, height, angle. */
function spot(chars, n, back) {
  const [i, k] = chars[n]; if (i.sym) { const s = i.sym[k], p = new DOMPoint((s.x0 + s.x1) / 2, (s.y0 + s.y1) / 2).matrixTransform(back.M); return { x: p.x, y: p.y, w: (s.x1 - s.x0) / back.k, h: (s.y1 - s.y0) / back.k, a: back.a }; }
  const [l, r] = i.span(k, k + 1); if (i.box) return { x: i.box.x + 2 + (l + r) / 2, y: i.box.y + i.box.h / 2, w: r - l, h: i.size, a: 0 };
  const u = (l + r) / 2, v = -i.size * 0.35, c = Math.cos(i.ang * RAD), s = Math.sin(i.ang * RAD); return { x: i.x + u * c - v * s, y: i.y + u * s + v * c, w: r - l, h: i.size * 0.74, a: i.ang };
}
/** One cover for each line the covered digits stand on. px: the page in grey, k pixels to a unit. */
function toCovers(hit, chars, back, px, k) {
  const all = hit.at.map((n) => spot(chars, n, back)), H = mid(all.map((s) => s.h)), W = mid(all.map((s) => s.w)), lines = []; let a = all[0].a;
  all.forEach((s, i) => { const l = lines[lines.length - 1], p = all[i - 1], c = Math.cos(s.a * RAD), n = Math.sin(s.a * RAD); if (p && Math.abs(-(s.x - p.x) * n + (s.y - p.y) * c) < H * 0.9 && (s.x - p.x) * c + (s.y - p.y) * n > 0) l.push(i); else lines.push([i]); });
  return lines.filter((l) => l[0] < hit.cut).map((l) => {
    const f = all[l[0]], e = all[l[l.length - 1]]; if (back && Math.hypot(e.x - f.x, e.y - f.y) > H * 3) a = Math.atan2(e.y - f.y, e.x - f.x) / RAD; else a = f.a; if (Math.abs(a) < 0.6) a = 0;
    const c = Math.cos(a * RAD), n = Math.sin(a * RAD), uv = l.map((i) => { const s = all[i]; return { u: s.x * c + s.y * n, v: -s.x * n + s.y * c, w: s.w, h: s.h }; }), cov = uv.slice(0, hit.cut - l[0]), kept = uv[cov.length], last = cov[cov.length - 1];
    const v0 = Math.min(...cov.map((q) => q.v)) - H * 0.72, v1 = Math.max(...cov.map((q) => q.v)) + H * 0.72, u0 = cov[0].u - Math.max(cov[0].w, W) / 2 - H * 0.28; let u1 = last.u + Math.max(last.w, W) / 2 + H * 0.28;
    if (kept) u1 = quiet(px, k, c, n, v0 + H * 0.2, v1 - H * 0.2, last.u, kept.u);
    const U = (u0 + u1) / 2, V = (v0 + v1) / 2; return { x: U * c - V * n, y: U * n + V * c, w: u1 - u0, h: v1 - v0, a };
  });
}
/** Where between two digits the paper is clear, so the cover hides all of one and none of the other. */
function quiet(px, k, c, n, v0, v1, from, to) {
  const N = Math.max(8, Math.round((to - from) * k)), dark = []; for (let i = 0; i <= N; i++) { const u = from + ((to - from) * i) / N; let lo = 255; for (let j = 0; j <= 24; j++) { const v = v0 + ((v1 - v0) * j) / 24, x = Math.round((u * c - v * n) * k), y = Math.round((u * n + v * c) * k); if (x >= 0 && y >= 0 && x < px.w && y < px.h) lo = Math.min(lo, px.g[y * px.w + x]); } dark.push(lo); }
  const hi = Math.max(...dark), lim = hi - (hi - Math.min(...dark)) * 0.35; let best = null, s = -1; for (let i = 0; i <= N + 1; i++) { if (i <= N && dark[i] >= lim) { if (s < 0) s = i; } else if (s >= 0) { if (!best || i - s > best[1] - best[0]) best = [s, i]; s = -1; } }
  return best ? from + ((to - from) * (best[0] + (best[1] - 1 - best[0]) * 0.55)) / N : (from + to) / 2;
}

/* ---------- Reading a picture ---------- */
/** Words of one pass as items for lay(): one straight frame, a box for every letter. */
function wordsOf(data, lift) {
  const its = [];
  for (const b of data.blocks || []) for (const p of b.paragraphs) for (const l of p.lines) for (const w of l.words) {
    const ch = [], sym = []; for (const s of w.symbols || []) for (const c of s.text) { ch.push(c); sym.push(s.bbox); } if (!ch.length) continue; const bb = w.bbox, slope = (l.baseline.y1 - l.baseline.y0) / Math.max(1, l.baseline.x1 - l.baseline.x0), hs = mid(sym.map((s) => s.y1 - s.y0));
    its.push({ s: ch.join(""), sym, x: bb.x0, y: l.baseline.y0 + ((bb.x0 + bb.x1) / 2 - l.baseline.x0) * (Math.abs(slope) < 0.2 ? slope : 0), w: bb.x1 - bb.x0, size: Math.max(6, hs * 1.35), ang: 0, ocr: true, conf: w.confidence });
  }
  return its;
}
/** Everything found on one page picture. src: canvas, k pixels to a page unit. */
async function readPicture(src, k, px, W, say, single) {
  const found = [], s0 = Math.min(READ / Math.max(src.width, src.height), 2.5), way = (c, max) => { const l = lean(c, max); return -l.a + (l.up ? -90 : 0); }, base = way(src), late = []; let mode = "";
  const set = async (m) => { if (mode !== m) await W.setParameters({ tessedit_pageseg_mode: m === "line" ? "7" : m, tessedit_char_whitelist: m === "line" ? "0123456789 " : "" }); mode = m; };
  const keep = (hits, chars, back) => { for (const h of hits) { const cs = toCovers(h, chars, back, px, k), old = found.find((f) => cs.some((c) => f.covers.some((o) => over(o, c)))); if (!old) found.push({ ...h, covers: cs }); else if (h.kind === 12 && h.sure && !old.sure) Object.assign(old, h, { covers: cs }); } };
  async function pass(a, m, scale, from = src) {
    await set(m); const { c, M } = turn(from, a, scale), back = { M: new DOMMatrix().scaleSelf(1 / k).multiplySelf(M.inverse()), k: scale * k, a: -a }, { data } = await W.recognize(c, {}, { blocks: true, text: false }); c.width = c.height = 0;
    const its = wordsOf(data), { text, chars } = lay(its), hits = findNumbers(text, true); keep(hits, chars, back);
    const w = its.filter((i) => /[A-Za-z0-9]{3}/.test(i.s)), n = w.reduce((t, i) => t + i.s.length, 0), sure = n ? w.reduce((t, i) => t + i.conf * i.s.length, 0) / n : 0; return { a, M, scale, from, text, chars, hits, back, n, sure, score: n * Math.max(0, sure - 35) };
  }
  // Read as digits only, the strokes of a date turn into ones and sevens.
  const slash = /\d ?[/\\] ?\d|\bd\W?o\W?b\b/i;
  /** Lines with enough digits for a number but no good reading: once more, larger, looking for digits only. */
  async function closer(r) {
    let p = 0, tries = 0; for (const line of r.text.split("\n")) {
      const a = p; p += line.length + 1; const n = plain(line, true).replace(/\D/g, "").length; if (n < 7 || n > 24 || tries > 5 || slash.test(line) || /\bv\W?[i1l]\W?d\b|virtual/i.test(line) || r.hits.some((h) => h.sure && h.at[0] >= a && h.at[0] < p)) continue; tries++;
      const sy = [], all = []; for (let i = a; i < p - 1; i++) { const q = r.chars[i]; if (!q) continue; const s = q[0].sym[q[1]]; all.push(s); if (/\d/.test(line[i - a])) sy.push(s); } if (!sy.length) continue;
      const h = mid(sy.map((s) => s.y1 - s.y0)), x0 = Math.min(...all.map((s) => s.x0)), x1 = Math.max(...all.map((s) => s.x1)), y0 = mid(sy.map((s) => s.y0)), y1 = mid(sy.map((s) => s.y1)), { hits, chars, back } = await strip(r, (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, h, 0, "line");
      for (const x of hits) if (x.sure) keep([x], chars, back); else if (n > 9) late.push([[x], chars, back]);
    }
  }
  /** One line cut out of the picture, set straight, large and alone, and read. x, y, w, h in the frame of pass r; lean of the line in degrees. */
  async function strip(r, x, y, w, h, a, m) {
    const z = clamp(42 / h, 0.3, 4), c = el("canvas"); c.width = clamp(Math.round((w + h * 2) * z), 20, 4000); c.height = Math.round(h * 2.1 * z); const T = new DOMMatrix().translateSelf(c.width / 2, c.height / 2).scaleSelf(z).rotateSelf(-a).translateSelf(-x, -y).multiplySelf(r.M), g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = "high"; g.setTransform(T); g.drawImage(r.from, 0, 0);
    await set(m); const { data } = await W.recognize(c, {}, { blocks: true, text: false }), l = lay(wordsOf(data)), n = l.text.replace(/\s/g, "").length; return { hits: findNumbers(l.text, true), chars: l.chars, back: { M: new DOMMatrix().scaleSelf(1 / k).multiplySelf(T.inverse()), k: r.scale * k * z, a: a - r.a }, part: n ? plain(l.text, true).replace(/\D/g, "").length / n : 0, text: l.text };
  }
  /** When reading the whole picture finds nothing: pick out rows of marks that stand like digits, and read each one alone. */
  async function rows(r) {
    const z = Math.min(1, 1700 / Math.max(r.from.width, r.from.height)), t = turn(r.from, r.a, z), q = { ...r, M: t.M, scale: z }, rs = rowsOf(grey(t.c)); t.c.width = t.c.height = 0; let tries = 0;
    for (const row of rs.sort((a, b) => Math.abs(a.length - 12) - Math.abs(b.length - 12) || b.H - a.H).slice(0, 8)) {
      const f = row[0], e = row[row.length - 1], a = Math.atan2(e.y - f.y, e.x - f.x) / RAD, l = await strip(q, (f.x0 + e.x1) / 2, (f.y + e.y) / 2, e.x1 - f.x0, row.H, a, "7"); let hit = l.hits; if (l.part < 0.5) continue;
      if (hit.some((x) => x.sure || x.kind === 16)) { keep(hit, l.chars, l.back); continue; } if (row.length < 10 || slash.test(l.text)) continue;
      const d = await strip(q, (f.x0 + e.x1) / 2, (f.y + e.y) / 2, e.x1 - f.x0, row.H, a, "line"); if (d.hits.some((x) => x.sure)) { keep(d.hits, d.chars, d.back); continue; } if (hit.length) { keep(hit, l.chars, l.back); continue; } if (d.hits.length) { keep(d.hits, d.chars, d.back); continue; }
      // Perhaps the card stands on its head: the same row, read the other way up.
      const u = await strip(q, (f.x0 + e.x1) / 2, (f.y + e.y) / 2, e.x1 - f.x0, row.H, a + 180, "line"); if (u.hits.some((x) => x.sure)) { keep(u.hits, u.chars, u.back); continue; }
      // Not readable for certain, but twelve marks in three groups of four: show it, marked as not sure.
      const gaps = row.slice(1).map((m, i) => m.x0 - row[i].x1), wide = gaps.map((g, i) => [g, i + 1]).sort((p, q) => q[0] - p[0]); if (row.length === 12 && wide[0][1] + wide[1][1] === 12 && Math.abs(wide[0][1] - wide[1][1]) === 4 && wide[1][0] > wide[2][0] * 1.5) keep([{ at: row.map((_, i) => i), kind: 12, sure: false, cut: l.part > u.part + 0.15 || d.part > u.part + 0.15 ? 8 : 12, val: "" }], row.map((_, i) => [{ sym: row }, i]), { M: new DOMMatrix().scaleSelf(1 / k).multiplySelf(t.M.inverse()), k: z * k, a: -r.a });
    }
  }
  const good12 = () => found.some((f) => f.sure), any = () => found.some((f) => f.kind === 12); say(0);
  let r = await pass(base, "11", s0), best = r;
  const better = (q) => { if (q.score > best.score * 1.25 || q.hits.some((h) => h.kind === 12)) best = q; }, poor = () => !any() && (best.sure < 72 || best.n < 40);
  if (!any()) { say(0.15); await rows(r); }
  // Uneven light or a dark table can drown the writing. Even it out, look again at how it leans, and read once more.
  if (poor()) { say(0.2); const e = even(src), a = way(e); if (Math.abs(a - base) > 1) { r = { ...r, a, from: e }; await rows(r); } if (!any()) better(await pass(a, "11", s0, e)); if (best.from !== e) e.width = e.height = 0; }
  // A pattern can still pull the guess far off. Most cards are held nearly straight, so try the best guess close to that.
  if (poor()) { const a = way(src, 20); if (Math.abs(a - base) > 1 && Math.abs(a - best.a) > 1) { await rows({ ...best, a, from: src }); if (!any()) better(await pass(a, "11", s0)); } }
  // Little that reads like words: the page may be lying on its side or upside down.
  if (poor()) for (const t of [180, 90, 270]) { say(0.3 + t / 1200); better(await pass(best.a + t, "11", Math.min(s0, 1700 / Math.max(src.width, src.height)), best.from)); if (any()) break; }
  say(0.6); await closer(best);
  // A second way of reading often finds what the first one skipped.
  if (good12()) { if (single) await rows(best); } else { say(0.75); const q = await pass(best.a, "3", s0, best.from); if (!good12()) await closer(q); }
  if (!any()) for (const x of late) keep(...x);
  return found;
}
/** The same place on the page, read twice. */
const over = (a, b) => { const c = Math.cos(a.a * RAD), s = Math.sin(a.a * RAD), x = b.x - a.x, y = b.y - a.y; return Math.abs(x * c + y * s) < (a.w + b.w) * 0.35 && Math.abs(y * c - x * s) < (a.h + b.h) * 0.35; };

/* ---------- The file ---------- */
/** pages: [{w, h, covers, draw(k) -> canvas with k pixels to a unit}]. */
async function openFile(file) {
  const f = await intake(file, askPassword);
  if (f.pdf) {
    const d = await openJs(f.bytes), pages = [];
    for (let i = 1; i <= d.numPages; i++) { const js = await d.getPage(i), v = js.getViewport({ scale: 1 }); pages.push({ js, w: v.width, h: v.height, draw: (k) => render(js, { scale: k, max: FULL }) }); }
    return { name: f.name, pdf: true, pages, close: () => d.loadingTask.destroy() };
  }
  let im; try { im = await loadImage(file); } catch { throw new UserError(/^(image\/|$)/.test(file.type) || /hei[cf]$/i.test(file.name) ? `This browser cannot open “${file.name}”. Open it on your device, take a screenshot of it, and choose the screenshot.` : `“${file.name}” is not a picture or a PDF. Choose a photo, a screenshot or a PDF.`); }
  const W = im.naturalWidth || 1200, H = im.naturalHeight || 1200, k = Math.min(1, Math.sqrt(FULL / (W * H))), full = el("canvas"); full.width = Math.round(W * k); full.height = Math.round(H * k); const g = full.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, full.width, full.height); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, full.width, full.height); URL.revokeObjectURL(im.src);
  return { name: file.name, was: [W, H], png: !/jpe?g|hei[cf]|webp/i.test(file.type || file.name), small: k < 1, pages: [{ w: full.width, h: full.height, full, draw: async (z) => turn(full, 0, z).c }], close: () => (full.width = full.height = 0) };
}
/** Covers for one page: [{covers, kind, sure, val}] and QR codes. reader() gives the text reader, started when first needed. */
async function searchPage(p, reader, say, single) {
  let found = [], look = !p.js;
  if (p.js) {
    const { items: its } = await items(p.js, { fontsInfo: true }), T = p.js.getViewport({ scale: 1 }); if (its.length) await exact(p.js, its);
    for (const a of await p.js.getAnnotations().catch(() => [])) { const s = a.subtype === "FreeText" ? a.contentsObj?.str : ""; if (!s) continue; const [x0, y0] = T.convertToViewportPoint(a.rect[0], a.rect[1]), [x1, y1] = T.convertToViewportPoint(a.rect[2], a.rect[3]), b = { x: Math.min(x0, x1), y: Math.min(y0, y1), w: Math.abs(x1 - x0), h: Math.abs(y1 - y0) }; its.push({ s: s.replace(/\s+/g, " "), x: b.x, y: b.y + b.h * 0.7, w: b.w, size: Math.min(b.h * 0.7, 12), ang: 0, fam: "sans", box: b }); }
    const { text, chars } = lay(its), d = await drawn(p.js), n = text.replace(/\s/g, "").length; p.words = { text, chars };
    // A page can hold typed words and a photo of a card at the same time.
    look = d.pics.some((q) => (q.x2 - q.x) * (q.y2 - q.y) > p.w * p.h * 0.03) || (n < 12 && d.shapes.length > 30);
  }
  const src = p.full || (await p.draw(Math.min(250 / 72, READ * 1.3 / Math.max(p.w, p.h)))), k = src.width / p.w, px = grey(src);
  if (p.words) found = findNumbers(p.words.text).map((h) => ({ ...h, covers: toCovers(h, p.words.chars, null, px, k) }));
  let eyes = findQr(px); const tip = !eyes.length && look && lean(src).a;
  // Leaning codes are easier to see once straightened.
  if (tip) { const t = turn(src, -tip, 1), back = t.M.inverse(); eyes = findQr(grey(t.c)).map((q) => { const o = new DOMPoint(q.x, q.y).matrixTransform(back); return { ...q, x: o.x, y: o.y, a: q.a + tip }; }); }
  const qr = eyes.map((q) => ({ x: q.x / k, y: q.y / k, w: q.w / k, h: q.h / k, a: q.a }));
  let bad; if (look) try { for (const h of await readPicture(src, k, px, await reader(), say, single)) if (!found.some((f) => f.covers.some((o) => h.covers.some((c) => over(o, c))))) found.push(h); } catch (e) { bad = e; }
  if (!p.full) src.width = src.height = 0; return { found: found.filter((h) => h.covers.length), qr, bad };
}

/* ---------- Painting and checking ---------- */
function paint(c, covers, k) {
  const g = c.getContext("2d"); g.fillStyle = "#000";
  for (const q of covers) { g.save(); if (!q.a) { const x = Math.floor((q.x - q.w / 2) * k), y = Math.floor((q.y - q.h / 2) * k); g.fillRect(x, y, Math.ceil((q.x + q.w / 2) * k) - x, Math.ceil((q.y + q.h / 2) * k) - y); } else { g.translate(q.x * k, q.y * k); g.rotate(q.a * RAD); g.fillRect((-q.w / 2) * k - 0.8, (-q.h / 2) * k - 0.8, q.w * k + 1.6, q.h * k + 1.6); } g.restore(); }
}
/** Reads the finished picture back: every cover must be plain black all over. */
function solid(c, covers, k) {
  const g = c.getContext("2d"); return covers.every((q) => { const cs = Math.cos(q.a * RAD), sn = Math.sin(q.a * RAD); for (let i = 0; i <= 24; i++) for (let j = 0; j <= 6; j++) { const u = (i / 24 - 0.5) * q.w * 0.94, v = (j / 6 - 0.5) * q.h * 0.86, x = Math.round((q.x + u * cs - v * sn) * k), y = Math.round((q.y + u * sn + v * cs) * k); if (x < 0 || y < 0 || x >= c.width || y >= c.height) continue; const d = g.getImageData(x, y, 1, 1).data; if (d[0] + d[1] + d[2] > 120) return false; } return true; });
}
async function save(f, progress) {
  const bad = () => new UserError("The finished copy did not pass our check, so it was not saved. Make the covers a little larger and try again."), nums = f.pages.flatMap((p) => p.covers.filter((c) => c.val).map((c) => c.val)), name = stem(f.name), ds = name.replace(/\D/g, ""), leak = findNumbers(name.replace(/_/g, " ")).length || nums.some((v) => ds.includes(v.slice(0, 8))), base = leak ? "aadhaar-covered" : name + "-covered";
  if (!f.pdf) {
    const p = f.pages[0], c = await p.draw(1); progress(0.3, "Painting the covers"); paint(c, p.covers, 1); const o = out(base + (f.png ? ".png" : ".jpg"), await toBlob(c, f.png ? "image/png" : "image/jpeg", 0.92)); progress(0.7, "Checking the copy");
    const im = await loadImage(o.blob), t = turn(im, 0, 1).c; URL.revokeObjectURL(im.src); if (!solid(t, p.covers, 1)) throw bad(); return { o, leak, pics: [o.blob] };
  }
  const { PDFDocument } = await L.lib(), doc = await PDFDocument.create({ updateMetadata: false }), n = f.pages.length;
  for (const [i, p] of f.pages.entries()) { progress((i / n) * 0.85, `Drawing page ${i + 1} of ${n}`); const c = await p.draw(DPI / 72); paint(c, p.covers, c.width / p.w); const im = await doc.embedJpg(await toBytes(c, "image/jpeg", 0.9)); c.width = c.height = 0; doc.addPage([p.w, p.h]).drawImage(im, { x: 0, y: 0, width: p.w, height: p.h }); await tick(); }
  doc.setProducer("PDFBachat"); const bytes = await doc.save({ addDefaultPage: false }), d = await openJs(bytes);
  const pics = [];
  try {
    for (const [i, p] of f.pages.entries()) {
      progress(0.88 + (i / n) * 0.1, "Checking the copy"); const js = await d.getPage(i + 1); if ((await js.getTextContent()).items.length) throw bad(); if (!p.covers.length && pics.length >= SHOW) continue;
      const c = await render(js, { scale: DPI / 72 }); if (p.covers.length && !solid(c, p.covers, c.width / p.w)) throw bad(); if (pics.length < SHOW) { const t = turn(c, 0, Math.min(1, 1100 / Math.max(c.width, c.height))).c; pics.push(await toBlob(t, "image/jpeg", 0.85)); t.width = t.height = 0; } c.width = c.height = 0;
    }
  } finally { d.loadingTask.destroy(); }
  return { o: out(base + ".pdf", bytes), leak, pics };
}

/* ---------- The page ---------- */
function mount(root) {
  let f = null, cur = 0, sel = null, z = 1, run = 0, seq = 0, searching = false, saving = false, gone = null, qrOn = false;
  const calm = () => (matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth");
  /* Step 1 */
  const info = el("p.small", { role: "status" }), open = meter(), dz = dropzone({ accept: "*", raw: true, label: "Choose a file", onfiles: ([x]) => take(x.file) }), pick = dz.box.querySelector(".btn"); dz.inp.accept = "image/*,application/pdf,.heic,.heif";
  const camIn = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { if (camIn.files.length) dz.take(camIn.files); camIn.value = ""; } }), cam = button("Use the camera", () => camIn.click(), ".ghost.nc-cam"); pick.after(cam, camIn);
  /* Step 2 */
  const lead = el("p.nc-lead", { role: "status" }), look = meter(), first = el("p.acts", { hidden: true }), acts = el("p.acts"), stop = button("Stop searching", () => { run++; searching = false; look.done(); f.stopped = true; p().seen = true; all(); });
  const view = el("canvas"), layer = el("div.nc-layer"), inner = el("div.nc-page", {}, view, layer), stage = el("div.nc-stage", { tabindex: "0", role: "region", "aria-label": "Your page" }, inner);
  const prev = button("Previous page", () => go(cur - 1)), next = button("Next page", () => go(cur + 1)), where = el("b", { role: "status" }), pager = el("div.nc-pager", {}, prev, where, next), ib = (t, n, fn) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: fn }, t), zout = ib("−", "Zoom out", () => zoom(z / 1.5)), zin = ib("+", "Zoom in", () => zoom(z * 1.5));
  const addB = button("Add a cover", add), undo = button("Bring back the last cover", bring), selT = el("b"), more = el("details.nc-more.plus", {}, el("summary", {}, "More ways to adjust")), selBox = el("div.nc-sel", {}, el("div.nc-row", {}, selT, button("Remove", () => remove(sel))), more);
  const nudge = (t, n, fn) => ib(t, n, () => sel && (fn(sel, p().w * 0.006), moved()));
  more.append(el("div.nc-pad", { role: "group", "aria-label": "Move the cover" }, el("span", {}, "Move"), nudge("←", "Move left", (c, s) => (c.x -= s)), nudge("↑", "Move up", (c, s) => (c.y -= s)), nudge("↓", "Move down", (c, s) => (c.y += s)), nudge("→", "Move right", (c, s) => (c.x += s))),
    el("div.nc-pad", { role: "group", "aria-label": "Size of the cover" }, el("span", {}, "Size"), ...[["Wider", 1, 0], ["Narrower", -1, 0], ["Taller", 0, 1], ["Shorter", 0, -1]].map(([t, a, b]) => button(t, () => { if (sel) { grow(sel, a, b); moved(); } }))),
    el("div.nc-pad", { role: "group", "aria-label": "Turn the cover" }, el("span", {}, "Turn"), button("Left", () => tilt(-2)), button("Right", () => tilt(2))), el("p.small", {}, "Keyboard: arrow keys move a cover, Shift with arrow keys changes its size, Delete removes it."));
  const list = el("ul.nc-list"), listH = el("h3", {}, "Covers"), qrC = el("input", { type: "checkbox", id: "nc-qr", onchange: () => { qrOn = qrC.checked; dirty(); setQr(); all(); } }), qrRow = el("label.nc-qr", { for: "nc-qr", hidden: true }, qrC, el("span", {}, "Cover the QR code too", el("small", {}, "It can hold the name, birth date and address. On some older cards it holds the full number.")));
  const drop = button("Remove every “Not sure” cover", () => { dirty(); for (const q of f.pages) q.covers = q.covers.filter((c) => c.sure !== false); sel = null; all(); listH.focus(); }); listH.tabIndex = -1;
  const s2 = el("section.step", { hidden: true }, el("h2", {}, "2. Check the covers"), lead, first, look.box, el("p.acts.nc-stop", {}, stop), el("div.nc-two", {}, el("div", {}, stage, el("div.nc-bar", {}, el("div.nc-zoom", {}, zout, zin), pager), selBox), el("aside", {}, listH, list, acts, qrRow)));
  /* Save */
  const ok = el("input", { type: "checkbox", id: "nc-ok", onchange: gate }), okT = el("small", { role: "status" }), okL = el("label.nc-ok", { for: "nc-ok" }, ok, el("span", {}, "I have checked every page", okT)), saveB = el("button.btn", { type: "button", disabled: true, onclick: doSave }, "Make covered copy"), m = meter(), res = el("div.plate.out", { hidden: true });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your picture or PDF"), dz.box, open.box, info), s2, el("section.step.run", {}, okL, el("p.acts", {}, saveB), m.box)), res);

  const p = () => f.pages[cur], covers = () => (f ? f.pages.flatMap((q) => q.covers) : []), label = (c) => (c.kind === "qr" ? "QR code" : `Cover ${c.n}`), tell = (c) => (c.kind === "qr" ? "" : c.val ? `Ends in ${c.val.slice(-4)}` : c.hit ? "Not read in full" : "Added by you");
  const make = (q, x) => ({ n: ++seq, kind: 12, sure: true, val: "", ...x, x: q.x, y: q.y, w: q.w, h: q.h, a: q.a || 0 });
  /** The next page nobody has opened yet, or -1. Pages looked at while the search was still running do not count. */
  const unopened = () => { if (!f || searching) return -1; const n = f.pages.length; for (let i = 1; i <= n; i++) if (!f.pages[(cur + i) % n].seen) return (cur + i) % n; return -1; };
  function gate() {
    const u = unopened(), n = f ? f.pages.filter((q) => !q.seen).length : 0; okL.hidden = !f; if (u >= 0) ok.checked = false; ok.disabled = !f || searching || saving || u >= 0;
    saveB.textContent = u >= 0 ? `See page ${u + 1}` : "Make covered copy"; saveB.disabled = !f || searching || saving || (u < 0 && !ok.checked); okT.textContent = u >= 0 ? `${plural(n, "page")} still to open.` : "";
  }
  /** Any change takes the tick and the old result away. */
  function dirty() { ok.checked = false; res.hidden = true; if (!saving) m.done(); gate(); }

  async function take(file) {
    const me = ++run; searching = false; look.done(); if (f) dirty(); open.set(0.3, "Opening the file"); pick.disabled = cam.disabled = true; let x;
    try { x = await openFile(file); } catch (e) { if (f) { f.stopped = true; all(); } busy(!!f); pick.disabled = cam.disabled = false; if (f) pick.textContent = "Choose another"; return open.fail(e); }
    pick.disabled = cam.disabled = false; open.done(); if (me !== run) return x.close(); f?.close(); f = x; cur = 0; sel = gone = null; z = 1; seq = 0; qrOn = qrC.checked = false; for (const q of f.pages) Object.assign(q, { covers: [], maybe: [], qr: [], seen: false });
    pick.textContent = "Choose another"; pick.classList.add("ghost"); s2.hidden = false; info.textContent = [f.name, size(file.size), f.pdf ? plural(f.pages.length, "page") : f.was.map((n) => n.toLocaleString("en-IN")).join(" × ") + " pixels"].join(" · "); dirty(); searching = true; all(); if (innerWidth < 900) s2.scrollIntoView({ block: "start", behavior: calm() }); await show(); search(me);
  }
  async function search(me) {
    let W = null, said = () => {}; const n = f.pages.length, t0 = (i) => (n > 1 ? `Reading page ${i + 1} of ${n}` : f.pdf ? "Reading page 1 of 1" : "Reading the picture"), reader = async () => (W ||= await ocr("eng", (q) => said(q))); let bad;
    // The reader is only let go between two readings. A newer file, or Stop, ends this search at the next step.
    const live = () => { if (me !== run) throw new DOMException("", "AbortError"); };
    for (const [i, q] of f.pages.entries()) {
      if (me !== run) break; let part = 0; const say = (x) => { live(); part = x; look.set((i + x) / n, t0(i)); }; said = (x) => me === run && look.set((i + Math.min(0.98, part + x * 0.2)) / n, t0(i)); let r;
      try { say(0.02); r = await searchPage(q, reader, say, !f.pdf); } catch (e) { r = { found: [], qr: [], bad: e }; } if (me !== run) break;
      bad ||= r.bad; q.qr = r.qr; for (const h of r.found.sort((a, b) => a.covers[0].y - b.covers[0].y || a.covers[0].x - b.covers[0].x)) (h.kind === 16 ? q.maybe : q.covers).push(...h.covers.map((c) => make(c, { kind: h.kind, sure: h.sure, val: h.val, hit: h }))); all();
    }
    W?.terminate(); if (me !== run) return;
    // Number them as they stand in the file.
    seq = 0; for (const q of f.pages) for (const c of q.covers) c.n = ++seq; searching = false; look.done(); p().seen = true; all();
    if (bad) { console.warn(bad); look.fail(new UserError(`${bad instanceof UserError ? bad.message : "Some pictures could not be read."} You can still add covers by hand.`)); }
    const at = f.pages.findIndex((q) => q.covers.length); if (at > 0 && cur === 0 && !sel) { p().seen = false; cur = at; await show(); }
  }
  function setQr() { for (const q of f.pages) { q.covers = q.covers.filter((c) => c.kind !== "qr"); if (qrOn) q.covers.push(...q.qr.map((c) => make(c, { kind: "qr" }))); } if (sel?.kind === "qr") sel = null; let n = 0; for (const c of covers()) if (c.kind !== "qr") n = Math.max(n, c.n); seq = n; }

  /* Showing the page */
  async function show() {
    const q = p(), me = (show.n = (show.n || 0) + 1); q.seen ||= !searching; all(); fit();
    const c = await q.draw(Math.min(2000 / Math.max(q.w, q.h), f.pdf ? 9 : 1)); if (me !== show.n) return; view.width = c.width; view.height = c.height; view.getContext("2d").drawImage(c, 0, 0); c.width = c.height = 0;
  }
  function go(i) { cur = clamp(i, 0, f.pages.length - 1); sel = null; z = 1; show(); stage.scrollIntoView({ block: innerWidth < 900 ? "start" : "nearest", behavior: calm() }); }
  const base = () => { const q = p(); return Math.min(stage.clientWidth || 300, Math.max(300, innerHeight * (innerWidth < 900 ? 0.62 : 0.74)) * (q.w / q.h)); };
  function fit() { if (!f || s2.hidden) return; const q = p(), w = base() * z; inner.style.width = w + "px"; inner.style.height = (w * q.h) / q.w + "px"; zout.disabled = z <= 1; zin.disabled = z >= 8; place(); }
  function zoom(to) { const x = (stage.scrollLeft + stage.clientWidth / 2) / inner.offsetWidth, y = (stage.scrollTop + stage.clientHeight / 2) / inner.offsetHeight; z = clamp(to < 1.05 ? 1 : to, 1, 8); fit(); if (sel) centre(sel); else { stage.scrollLeft = x * inner.offsetWidth - stage.clientWidth / 2; stage.scrollTop = y * inner.offsetHeight - stage.clientHeight / 2; } }
  const centre = (c) => { const k = inner.offsetWidth / p().w; stage.scrollLeft = c.x * k - stage.clientWidth / 2; stage.scrollTop = c.y * k - stage.clientHeight / 2; };
  new ResizeObserver(() => fit()).observe(stage);
  /** Puts every cover where it belongs on the screen. */
  function place() {
    const k = inner.clientWidth / p().w; for (const n of layer.children) { const c = n.cover, w = c.w * k, h = c.h * k; Object.assign(n.style, { left: c.x * k - w / 2 + "px", top: c.y * k - h / 2 + "px", width: w + "px", height: h + "px", transform: c.a ? `rotate(${c.a}deg)` : "" }); const tiny = h < 13 && c !== sel; n.classList.toggle("tag", h < 21 || w < 74); if (c.kind !== "qr") n.firstChild.textContent = p().maybe.includes(c) ? (tiny ? "?" : "Not covered") : tiny ? c.n : label(c); n.classList.toggle("tiny", tiny); n.classList.toggle("low", c.y * k - h / 2 < 26); }
  }
  function drawCovers() {
    const had = layer.contains(document.activeElement);
    layer.replaceChildren(...p().maybe.map((c) => { const n = el("div.nc-maybe", { "aria-hidden": "true" }, el("span", {}, "Not covered")); n.cover = c; return n; }), ...p().covers.map((c) => {
      const n = el("div.nc-cov" + (c === sel ? ".on" : ""), { tabindex: "0", role: "button", "aria-pressed": String(c === sel), "aria-label": [label(c), tell(c), c.sure ? "" : "Not sure"].filter(Boolean).join(". ") + ". Arrow keys move it.", onkeydown: (e) => key(e, c), onpointerdown: (e) => drag(e, c), onfocus: () => select(c), onclick: () => select(c) }, el("span", {}, label(c)), c === sel && [-1, 1].map((d) => el("i" + (d < 0 ? ".a" : ".b"), { "aria-hidden": "true", onpointerdown: (e) => drag(e, c, d) }))); n.cover = c; return n; })); place(); if (had && sel) node(sel)?.focus({ preventScroll: true });
  }
  const node = (c) => [...layer.children].find((n) => n.cover === c);
  function select(c) { if (sel === c) return; sel = c; drawCovers(); side(); }
  function moved() { const q = p(), c = sel; c.hand = true; c.x = clamp(c.x, 0, q.w); c.y = clamp(c.y, 0, q.h); dirty(); place(); }
  function grow(c, a, b) { const s = p().w * 0.012; c.w = Math.max(p().w * 0.006, c.w + a * s); c.h = Math.max(p().w * 0.006, c.h + b * s); }
  function tilt(d) { if (sel) { sel.a = (((sel.a + d + 540) % 360) - 180); if (Math.abs(sel.a) < 0.01) sel.a = 0; moved(); } }
  function key(e, c) { if (e.ctrlKey || e.metaKey || e.altKey) return; const s = p().w * 0.004, a = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (a) { sel = c; if (e.shiftKey) grow(c, a[0], a[1]); else { c.x += a[0] * s; c.y += a[1] * s; } moved(); } else if (e.key === "Delete" || e.key === "Backspace") remove(c); else if (e.key === "Enter" || e.key === " ") select(c); else return; e.preventDefault(); }
  /** Drag a cover, or with d one of its two corners while the other stays put. */
  function drag(e, c, d = 0) {
    if (e.button) return; e.preventDefault(); e.stopPropagation(); if (saving) return; select(c); node(c)?.focus({ preventScroll: true });
    const x0 = e.clientX, y0 = e.clientY, was = { ...c }, k = inner.clientWidth / p().w, id = e.pointerId, cs = Math.cos(c.a * RAD), sn = Math.sin(c.a * RAD), least = p().w * 0.006; let on = false;
    const mv = (x) => { if (x.pointerId !== id || sel !== c) return; const dx = (x.clientX - x0) / k, dy = (x.clientY - y0) / k; if (!on && Math.hypot(dx, dy) * k < 4) return; on = true; if (!d) { c.x = was.x + dx; c.y = was.y + dy; } else { const u = Math.max(least, was.w + d * (dx * cs + dy * sn)), v = Math.max(least, was.h + d * (-dx * sn + dy * cs)), pu = (d * (u - was.w)) / 2, pv = (d * (v - was.h)) / 2; c.w = u; c.h = v; c.x = was.x + pu * cs - pv * sn; c.y = was.y + pu * sn + pv * cs; } moved(); };
    const up = (x) => { if (x.pointerId === id) { removeEventListener("pointermove", mv); removeEventListener("pointerup", up); removeEventListener("pointercancel", up); } }; addEventListener("pointermove", mv); addEventListener("pointerup", up); addEventListener("pointercancel", up);
  }
  function add() {
    dirty(); const q = p(), k = inner.offsetWidth / q.w, vw = Math.min(stage.clientWidth, inner.offsetWidth) / k, vh = Math.min(stage.clientHeight, inner.offsetHeight) / k, c = make({ x: clamp(stage.scrollLeft / k + vw / 2, 0, q.w), y: clamp(stage.scrollTop / k + vh / 2, 0, q.h), w: Math.max(vw * 0.36, 60 / k), h: Math.max(vw * 0.07, 26 / k) }, { hand: true });
    q.covers.push(c); sel = c; all(); stage.scrollIntoView({ block: "nearest", behavior: calm() }); node(c)?.focus({ preventScroll: true });
  }
  function remove(c) { const q = f.pages.find((x) => x.covers.includes(c)); if (!q) return; const had = layer.contains(document.activeElement) || selBox.contains(document.activeElement) || list.contains(document.activeElement); dirty(); q.covers = q.covers.filter((x) => x !== c); if (c.kind === 16) q.maybe.push(c); else gone = { q, c }; if (sel === c) sel = null; if (c.kind === "qr" && !covers().some((x) => x.kind === "qr")) qrOn = qrC.checked = false; all(); if (had) (undo.hidden ? addB : undo).focus(); }
  async function bring() { if (!gone) return; dirty(); const { q, c } = gone; q.covers.push(c); q.covers.sort((a, b) => a.n - b.n); if (c.kind === "qr") qrOn = qrC.checked = true; gone = null; await reach(c); }
  async function coverIt(c) { dirty(); const q = f.pages.find((x) => x.maybe.includes(c)); q.maybe = q.maybe.filter((x) => x !== c); c.n = Math.max(0, ...covers().filter((x) => x.kind !== "qr").map((x) => x.n)) + 1; seq = Math.max(seq, c.n); q.covers.push(c); await reach(c); }
  /** Opens the page of a cover, large enough to judge it. */
  async function reach(c) { const i = f.pages.findIndex((q) => q.covers.includes(c) || q.maybe.includes(c)); if (i !== cur) { cur = i; z = 1; show(); } sel = p().covers.includes(c) ? c : null; const w = (c.w * base()) / p().w; z = clamp(Math.max(z, 150 / w), 1, 8); all(); fit(); centre(c); stage.scrollIntoView({ block: "nearest", behavior: calm() }); node(c)?.focus({ preventScroll: true }); }

  /* Words and lists */
  function side() { selBox.classList.toggle("none", !sel); selT.textContent = sel ? [label(sel), tell(sel)].filter(Boolean).join(". ") : "Tap a cover to move, resize or remove it."; more.hidden = selBox.querySelector(".btn").hidden = !sel; for (const li of list.children) li.classList.toggle("on", li.cover === sel); }
  function all() {
    if (!f) return; const cs = covers(), nums = cs.filter((c) => c.kind === 12 && c.hit), may = f.pages.flatMap((q) => q.maybe), n = new Set(nums.map((c) => c.hit)).size, many = f.pages.length > 1, row = (c, head, text, unsure, ...bs) => { const li = el("li", {}, el("span", {}, el("b", {}, head), text && el("i", {}, text), unsure && el("em", {}, "Not sure"), many && el("i", {}, `Page ${f.pages.findIndex((q) => q.covers.includes(c) || q.maybe.includes(c)) + 1}`)), el("div", {}, bs)); li.cover = c; return li; };
    lead.hidden = searching; stop.parentNode.hidden = !searching; lead.textContent = f.stopped && !nums.length ? "The search was stopped. Look at every page and add covers by hand." : nums.length ? `${plural(n, "number")} found. Look at every page. Some may be missed.` : "We did not find a 12-digit number. Add a cover by hand.";
    put(list, ...cs.map((c) => row(c, label(c), tell(c), !c.sure, button("Show", () => reach(c), ".ghost.small", { "aria-label": `Show ${label(c)}` }), button("Remove", () => remove(c), ".ghost.small", { "aria-label": `Remove ${label(c)}` }))), ...may.map((c) => row(c, c.val.length === 16 ? "16-digit number" : "Longer number", `${c.val.length === 16 ? `Ends in ${c.val.slice(-4)}.` : "It was not read in full."} This may be a virtual ID or a card number, so it is not covered.`, true, button("Show", () => reach(c), ".ghost.small", { "aria-label": `Show the 16-digit number ending in ${c.val.slice(-4)}` }), button("Cover it", () => coverIt(c), ".ghost.small", { "aria-label": `Cover the 16-digit number ending in ${c.val.slice(-4)}` }))));
    // With nothing found, adding a cover is the next thing to do, so the button stands right under the message.
    const bare = !searching && !cs.length; first.hidden = !bare; if (addB.parentNode !== (bare ? first : acts)) (bare ? first : acts).prepend(addB);
    if (!list.children.length) list.append(el("li.none", {}, searching ? "Looking for numbers." : "No covers yet."));
    undo.hidden = !gone; drop.hidden = searching || cs.filter((c) => !c.sure).length < 4; const qr = f.pages.reduce((t, q) => t + q.qr.length, 0); qrRow.hidden = !qr; qrRow.querySelector("span").firstChild.data = qr > 1 ? "Cover the QR codes too" : "Cover the QR code too";
    pager.hidden = !many; prev.disabled = !cur; next.disabled = cur === f.pages.length - 1; where.textContent = `Page ${cur + 1} of ${f.pages.length}`; stage.setAttribute("aria-label", many ? `Page ${cur + 1}` : "Your page"); drawCovers(); side(); gate(); busy(true);
  }

  async function doSave() {
    const u = unopened(); if (u >= 0) return go(u); if (saving || !ok.checked) return; if (!covers().length) return m.fail(new UserError("There is no cover yet. Press “Add a cover” first.")); saving = true; s2.inert = dz.box.inert = true; gate(); m.set(0.05, "Working"); await tick(); let r, bad;
    try { r = await save(f, m.set); } catch (e) { bad = e; } saving = false; s2.inert = dz.box.inert = false; gate(); if (bad) return m.fail(bad); m.done();
    const left = f.pages.reduce((t, q) => t + q.maybe.length, 0), qrLeft = f.pages.some((q) => q.qr.length) && !covers().some((c) => c.kind === "qr"), note = [covers().some((c) => c.hand) ? "Only what is under the black covers was removed. Look at the copy before you share it." : "The covered digits are not in this copy.", f.pdf ? "Every page is now a picture, so its words cannot be searched or copied." : "", left ? left > 1 ? `${left} long numbers were left as they are.` : "A long number was left as it is." : "", qrLeft ? "The QR code was left as it is. On some older cards it holds the full number." : "", r.leak ? "The old file name held a number, so the copy has a plain name." : "", f.small ? "The picture was very large, so the copy has fewer pixels." : ""].filter(Boolean).join(" ");
    results(res, [r.o], { note });
    const many = f.pages.length, shots = r.pics.map((b, i) => el("figure", {}, el("img", { src: URL.createObjectURL(b), alt: f.pdf ? `Page ${i + 1} of the new copy` : "The new copy", loading: "lazy" }), many > 1 && el("figcaption", {}, `Page ${i + 1}`)));
    res.querySelector(".acts").after(el("h3", {}, f.pdf ? "The new pages" : "The new picture"), el("div.nc-shots" + (many > 1 ? ".many" : ""), { tabindex: "0", role: "region", "aria-label": "The new copy" }, shots), many > shots.length && el("p.small", {}, `The first ${shots.length} pages are shown. Open the file to see the rest.`) || ""); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); h.scrollIntoView({ block: "start", behavior: calm() });
  }
  acts.append(addB, undo, drop); side(); gate(); return { take: dz.take };
}
export default { "number-cover": { mount } };
