// Signature cleaner: a photo of ink on paper becomes dark ink on clean white, or on nothing, trimmed close and saved at the size a form asks for.
// How it finds the ink: how dark is each point against the paper right next to it (so shadows drop out), which marks are straight lines that cross the whole picture (ruled paper, folds), and which marks hold at least one clearly dark part (so faint ends of real strokes stay and faint dirt goes).
import { el, download, plural, UserError } from "./core.js";
import { dropzone, fields, meter, busy, dialog, toDesk, toast, headOf, wasSaved, watched, unwatched } from "./ui.js";
import { open, ask, pixels, wanted, finish } from "./photo.js";
import { limitsBar } from "./limits.js";

const { min, max, round, floor, ceil, abs, sqrt, hypot, PI } = Math, clamp = (v, a, b) => min(b, max(a, v));
const LOOK = 1100, FINE = 1800; // longest side for finding the signature, and for cleaning it

/* ---------- Small helpers on grids of numbers ---------- */
/** Middle-weighted average of each point and its neighbours. */
function soft(a, w, h) {
  const t = new Float32Array(a.length), o = new Float32Array(a.length);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) t[i] = (a[x ? i - 1 : i] + 2 * a[i] + a[x < w - 1 ? i + 1 : i]) / 4;
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) o[i] = (t[y ? i - w : i] + 2 * t[i] + t[y < h - 1 ? i + w : i]) / 4;
  return o;
}
/** Largest value within r points, in a square. s = -1 gives the smallest. */
function most(a, w, h, r, s = 1) {
  const run = (src, n, m, step, next) => {
    const o = new Float32Array(src.length), q = new Int32Array(n + r + 1);
    for (let k = 0; k < m; k++) { const b = k * next; let f = 0, e = 0; for (let i = 0; i < n + r; i++) { if (i < n) { const v = src[b + i * step] * s; while (e > f && src[b + q[e - 1] * step] * s <= v) e--; q[e++] = i; } const c = i - r; if (c >= 0) { while (q[f] < c - r) f++; o[b + c * step] = src[b + q[f] * step]; } } }
    return o;
  };
  return run(run(a, w, h, 1, w), h, w, w, 1);
}
function halve(a, w, h) { const W = ceil(w / 2), H = ceil(h / 2), o = new Float32Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * 2 * w + x * 2, r = x * 2 + 1 < w ? 1 : 0, d = y * 2 + 1 < h ? w : 0; o[y * W + x] = (a[i] + a[i + r] + a[i + d] + a[i + r + d]) / 4; } return [o, W, H]; }
/** Reads grid g (gw x gh, one value every s points, first one at off) at x, y. */
function at(g, gw, gh, x, y) { x = clamp(x, 0, gw - 1); y = clamp(y, 0, gh - 1); const u = min(gw - 2, floor(x)), v = min(gh - 2, floor(y)); if (gw < 2 || gh < 2) return g[round(y) * gw + round(x)]; const p = x - u, q = y - v, i = v * gw + u; return (g[i] * (1 - p) + g[i + 1] * p) * (1 - q) + (g[i + gw] * (1 - p) + g[i + gw + 1] * p) * q; }
const part = (list, p) => { const l = Float32Array.from(list).sort(); return l.length ? l[min(l.length - 1, floor(l.length * p))] : 0; };
const flip = (a, w, h) => { const o = new Float32Array(a.length); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) o[x * h + y] = a[y * w + x]; return o; };

/* ---------- Straight lines that cross the whole picture ---------- */
/** Finds lines that run mostly left to right. d: darkness, floor: what counts as a mark. */
function trackLines(d, w, h, low) {
  const K = 26, sw = w / K, thick = max(10, max(w, h) * 0.02), on = new Uint8Array(w * h); for (let i = 0; i < d.length; i++) on[i] = d[i] > low ? 1 : 0;
  /** For each row: the share of one upright strip that is dark along slope t. */
  const share = (k, t, step) => { const x0 = floor(k * sw), x1 = min(w, floor((k + 1) * sw)), mid = (x0 + x1) / 2, o = new Float32Array(h); let n = 0; for (let x = x0 + (step >> 1); x < x1; x += step) { n++; const s = round((x - mid) * t); for (let y = max(0, -s), e = min(h, h - s); y < e; y++) o[y] += on[(y + s) * w + x]; } for (let y = 0; y < h; y++) o[y] /= n; return o; };
  // Strips beside the paper were blanked, so the paper starts and ends where they stop.
  const bare = Array.from({ length: K }, (_, k) => { let n = 0, z = 0; for (let y = 1; y < h; y += 5) for (let x = floor(k * sw); x < min(w, (k + 1) * sw); x += 3) { n++; if (d[y * w + x] === 0) z++; } return z > n * 0.5; }), from = max(0, bare.indexOf(false)), to = bare.lastIndexOf(false);
  const seen = []; for (let g = -14; g <= 14; g += 0.5) { const t = Math.tan((g * PI) / 180); let s = 0; for (let k = 0; k < K; k += 2) { const o = share(k, t, 4); for (let y = 1; y < h - 1; y++) { const v = max(o[y - 1], o[y], o[y + 1]) - 0.6; if (v > 0 && o[y] >= o[y - 1]) s += v * v; } } s *= 1 - abs(g) * 0.004; seen.push([s, g]); }
  // The strongest slope may be the signer's own underline, so the next ones are looked at too.
  seen.sort((a, b) => b[0] - a[0]); const leans = []; for (const [v, g] of seen) if (leans.length < 3 && v > seen[0][0] * 0.03 && v > 0 && leans.every((q) => abs(q - g) >= 3)) leans.push(g);
  return leans.flatMap((lean) => family(lean));

  function family(lean) {
  const marks = []; for (let k = 0; k < K; k++) {
    const best = new Float32Array(h), tilt = new Float32Array(h);
    for (let g = -2; g <= 2; g += 0.5) { const t = Math.tan(((lean + g) * PI) / 180), o = share(k, t, w > 900 ? 2 : 1); for (let y = 0; y < h; y++) { const v = o[y] - abs(g) * 0.004; if (v > best[y]) { best[y] = v; tilt[y] = t; } } }
    const l = []; for (let y = 0; y < h; y++) if (best[y] > 0.52) { let e = y, s = 0, c = 0, t = 0, v = 0; while (e < h && best[e] > 0.52) { s += best[e]; c += best[e] * e; if (best[e] > v) { v = best[e]; t = tilt[e]; } e++; } if (e - y <= thick) l.push({ y: c / s, t, n: e - y }); y = e; }
    marks.push(l);
  }
  // Join the marks of neighbouring strips. A line may hide for a few strips, under ink or a blur.
  const gone = (k, v) => { let n = 0; for (let x = floor(k * sw), e = min(w, x + ceil(sw)); x < e; x++) { const j = round(v) * w + x; if (d[j] === 0) n++; } return n > sw * 0.5; };
  const used = new Set(), lines = [];
  for (let k = 0; k < K * 0.7; k++) for (const a of marks[k]) {
    if (used.has(a)) continue; const run = [[k, a]]; let last = a, at0 = k, slope = a.t;
    for (let q = k + 1; q < K && q - at0 < 6; q++) { const go = last.y + slope * sw * (q - at0); let m = null, off = 2 + 1.2 * (q - at0) + last.n * 0.3; for (const b of marks[q]) if (!used.has(b) && abs(b.y - go) < off) { off = abs(b.y - go); m = b; } if (m && abs((m.y - last.y) / (sw * (q - at0)) - Math.tan((lean * PI) / 180)) > 0.09) m = null; if (m) { const s = (m.y - last.y) / (sw * (q - at0)); slope = run.length < 3 ? (slope + s) / 2 : slope * 0.7 + s * 0.3; run.push([q, m]); last = m; at0 = q; } }
    // It has to reach both sides, or leave through the top or bottom.
    const back = a.y - a.t * sw * (k + 0.5), on2 = last.y + slope * sw * (K - at0 - 0.5), out = (v) => v < 3 || v > h - 4; if (run.length < max(6, (at0 - k + 1) * 0.65) || (k > from + 1 && !out(back) && !gone(k - 1, a.y - a.t * sw)) || (at0 < to - 1 && !out(on2) && !gone(at0 + 1, last.y + slope * sw)) || abs((last.y - a.y) / max(1, (at0 - k) * sw) - Math.tan((lean * PI) / 180)) > 0.05) continue; run.forEach(([, m]) => used.add(m)); lines.push(run);
  }
  const made = lines.map((run) => {
    const y = new Float32Array(w), px = run.map(([k, m]) => [(k + 0.5) * sw, m.y]), first = px[0], end = px.at(-1), n = px.length, s0 = (px[min(3, n - 1)][1] - first[1]) / (px[min(3, n - 1)][0] - first[0]), s1 = (end[1] - px[max(0, n - 4)][1]) / (end[0] - px[max(0, n - 4)][0]);
    for (let x = 0, j = 0; x < w; x++) { while (j < n - 2 && x > px[j + 1][0]) j++; y[x] = x < first[0] ? first[1] + (x - first[0]) * s0 : x > end[0] ? end[1] + (x - end[0]) * s1 : px[j][1] + ((x - px[j][0]) * (px[j + 1][1] - px[j][1])) / (px[j + 1][0] - px[j][0]); }
    return { y, n: part(run.map(([, m]) => m.n), 0.5), K, sw, from, to };
  });
  // Ruled paper is regular, so a line that hides behind the ink is known from its neighbours.
  const mid = (l) => l.y[w >> 1]; made.sort((a, b) => mid(a) - mid(b)); const gaps = made.slice(1).map((l, i) => mid(l) - mid(made[i])).filter((g) => g > max(w, h) * 0.014), step = part(gaps, 0.4); if (gaps.length > 2) for (let i = made.length - 1; i > 0; i--) { const a = made[i - 1], b = made[i], n = round((mid(b) - mid(a)) / step); if (n > 1 && n < 6 && abs((mid(b) - mid(a)) / n / step - 1) < 0.14) for (let j = 1; j < n; j++) made.push({ y: a.y.map((v, x) => v + ((b.y[x] - v) * j) / n), n: min(a.n, b.n), K, sw, from, to }); }
  for (const l of made) l.alone = made.length < 3; return made;
  }
}
/** Takes one line out of d. Ink on top of it stays, because ink darkens the line further. band: how dark the line was, for a stricter look there. */
function dropLine(d, band, w, h, line, inkLevel, alone) {
  const R = ceil(line.n / 2 + 3), N = 2 * R + 1, { K, sw, y } = line, prof = [], read = (x, v) => { const j = floor(v), p = v - j; return j < 0 || j >= h - 1 ? 0 : d[j * w + x] * (1 - p) + d[(j + 1) * w + x] * p; };
  // Follow small bends: in each strip, move to where the line is darkest.
  { const off = [], got = []; for (let k = 0; k < K; k++) { let top = 0, best = 0; for (let o = -R; o <= R; o += 0.5) { const l = []; for (let x = floor(k * sw); x < min(w, (k + 1) * sw); x += 3) l.push(min(inkLevel, (read(x, y[x] + o - 0.5) + read(x, y[x] + o + 0.5)) / 2)); const v = part(l, 0.45) - abs(o) * 0.0008; if (v > top) { top = v; best = o; } } off.push(best); got.push(top); }
    const fair = part(got, 0.5) * 0.6, o2 = off.map((o, k) => (got[k] > fair ? o : 0)), o3 = o2.map((_, k) => part([o2[max(0, k - 1)], o2[k], o2[min(K - 1, k + 1)]], 0.5)); for (let x = 0; x < w; x++) { const f = clamp((x + 0.5) / sw - 0.5, 0, K - 1), k = min(K - 2, floor(f)); y[x] += o3[k] * (1 - f + k) + o3[k + 1] * (f - k); } }
  for (let k = 0; k < K; k++) { const row = new Float32Array(N); for (let o = -R; o <= R; o++) { const l = []; for (let x = floor(k * sw); x < min(w, (k + 1) * sw); x += 2) l.push(max(0, read(x, y[x] + o))); row[o + R] = part(l, 0.45); } prof.push(row); }
  const usual = Float32Array.from({ length: N }, (_, i) => part(prof.map((p) => p[i]), 0.5)), peak = max(...usual);
  // One lone line as dark as the pen may be the signer's own.
  if (alone && peak > inkLevel * 0.85) return 0;
  // A stroke that is dark in the middle and gone at the edge of the paper is an underline.
  const each = prof.map((p) => max(...p)), ends = [line.from, line.from + 1, line.to - 1, line.to].map((k) => { const v = y[floor((k + 0.5) * sw)]; return v < R || v > h - R ? 9 : each[k]; }); if (min((ends[0] + ends[1]) / 2, (ends[2] + ends[3]) / 2) < 0.6 * part(each.slice(line.from + 4, line.to - 3), 0.5) && peak > 0.3 * inkLevel) return 0;
  const lim = prof.map((p, k) => Float32Array.from({ length: N }, (_, i) => min(part([prof[max(0, k - 1)][i], p[i], prof[min(K - 1, k + 1)][i]], 0.34), usual[i] * 1.5 + 0.02)));
  for (let x = 0; x < w; x++) { const f = clamp((x + 0.5) / sw - 0.5, 0, K - 1), k = min(K - 2, floor(f)), p = f - k, a = floor(y[x]) - R; for (let j = max(0, a); j <= min(h - 1, a + N); j++) { const o = clamp(j - y[x] + R, 0, N - 1), i = min(N - 2, floor(o)), q = o - i, g = (t) => t[i] * (1 - q) + t[i + 1] * q, v = g(lim[k]) * (1 - p) + g(lim[k + 1]) * p, c = j * w + x; d[c] = 1 - (1 - d[c]) / max(0.15, 1 - v); band[c] = max(band[c], v); } }
  return peak;
}

/* ---------- From a picture to the darkness of its ink ---------- */
/** c: a canvas. thick: known pen width, from an earlier look. */
function darkness(c, thick) {
  const w = c.width, h = c.height, p = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, w, h).data, n = w * h; let g = new Float32Array(n);
  for (let i = 0, k = 0; k < n; i += 4, k++) g[k] = p[i] * 0.45 + p[i + 1] * 0.45 + p[i + 2] * 0.1 + 1;
  g = soft(g, w, h);
  // The paper: fill in everything dark that is narrower than a few pen widths. The edge of a shadow is left where it is.
  const [q, qw, qh] = halve(g, w, h), R = round(clamp(thick ? thick * 1.0 : 0, max(qw, qh) * 0.016, max(qw, qh) * 0.07)), B = most(most(q, qw, qh, R), qw, qh, R, -1), d = new Float32Array(n);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) d[i] = 1 - g[i] / at(B, qw, qh, x / 2 - 0.25, y / 2 - 0.25);
  // Grain makes the filled paper a touch too bright. Measure that in small squares, and how rough each square is.
  const s = max(12, round(max(w, h) / 48)), nx = ceil(w / s), ny = ceil(h / s), lift = new Float32Array(nx * ny), rough = new Float32Array(nx * ny), col = [0, 1, 2].map(() => new Float32Array(nx * ny));
  for (let v = 0; v < ny; v++) for (let u = 0; u < nx; u++) { const l = [], c3 = [[], [], []]; for (let y = v * s; y < min(h, v * s + s); y += 1) for (let x = u * s; x < min(w, u * s + s); x += 2) { const i = y * w + x; l.push(d[i]); if (!(y % 2)) for (let k = 0; k < 3; k++) c3[k].push(p[i * 4 + k]); } const o = v * nx + u, m = part(l, 0.42); lift[o] = m; rough[o] = max(0.003, (m - part(l, 0.1)) / 1.1); for (let k = 0; k < 3; k++) col[k][o] = max(8, part(c3[k], 0.75)); }
  const lm = part(lift, 0.5), rm = part(rough, 0.5); for (let i = 0; i < lift.length; i++) { lift[i] = clamp(lift[i], 0, lm * 2 + 0.01); rough[i] = clamp(rough[i], rm * 0.6, rm * 2.5); }
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) d[i] -= at(lift, nx, ny, x / s - 0.5, y / s - 0.5);
  // Beside the paper: a table or a cloth that reaches the edge of the picture and has another colour, or is far darker than any shadow.
  const lum = (o) => col[0][o] * 0.45 + col[1][o] * 0.45 + col[2][o] * 0.1, mid = [], hue = (o) => [col[0][o] / col[1][o], col[2][o] / col[1][o]]; for (let v = floor(ny * 0.25); v < ny * 0.75; v++) for (let u = floor(nx * 0.25); u < nx * 0.75; u++) mid.push(v * nx + u);
  const L0 = part(mid.map(lum), 0.5), hr = part(mid.map((o) => hue(o)[0]), 0.5), hb = part(mid.map((o) => hue(o)[1]), 0.5), off = new Uint8Array(nx * ny), other = (o) => { const l = lum(o) / L0, [r, b] = hue(o); return l < 0.13 || (l < 0.6 && abs(r - hr) + abs(b - hb) > 0.35); }, todo = [];
  for (let v = 0; v < ny; v++) for (let u = 0; u < nx; u++) if (!u || !v || u === nx - 1 || v === ny - 1) { const o = v * nx + u; if (other(o)) { off[o] = 1; todo.push(o); } }
  while (todo.length) { const o = todo.pop(), u = o % nx, v = floor(o / nx); for (const [a, b] of [[u - 1, v], [u + 1, v], [u, v - 1], [u, v + 1]]) if (a >= 0 && b >= 0 && a < nx && b < ny && !off[b * nx + a] && other(b * nx + a)) { off[b * nx + a] = 1; todo.push(b * nx + a); } }
  let beside = 0; for (let v = 0; v < ny; v++) for (let u = 0; u < nx; u++) if (off[v * nx + u]) { beside++; for (let y = max(0, (v - 1) * s); y < min(h, (v + 2) * s); y++) d.fill(0, y * w + max(0, (u - 1) * s), y * w + min(w, (u + 2) * s)); }
  return { d, w, h, s, nx, ny, rough, noise: rm, col, pix: p, beside: beside / off.length };
}
/** How dark the pen is: the level most of its darker points reach. */
function penLevel(d, noise) { const l = []; for (let i = 0; i < d.length; i += 3) if (d[i] > max(5 * noise, 0.09)) l.push(d[i]); if (l.length < 20) return 0; const hi = part(l, 0.985); return part(l.filter((v) => v > hi * 0.4), 0.72); }

/** Marks that hang together. Returns a number for each point and {n, seed, x0, y0, x1, y1, mass} for each mark. */
function pieces(on, strong, d, w, h) {
  const id = new Int32Array(w * h), list = [null], stack = new Int32Array(w * h);
  for (let i0 = 0; i0 < on.length; i0++) if (on[i0] && !id[i0]) {
    const m = { n: 0, seed: 0, mass: 0, x0: w, y0: h, x1: 0, y1: 0 }, k = list.push(m) - 1; let e = 0; stack[e++] = i0; id[i0] = k;
    while (e) { const i = stack[--e], x = i % w, y = (i - x) / w; m.n++; m.mass += d[i]; if (strong[i]) m.seed++; if (x < m.x0) m.x0 = x; if (x > m.x1) m.x1 = x; if (y < m.y0) m.y0 = y; if (y > m.y1) m.y1 = y; for (let b = max(0, y - 1); b <= min(h - 1, y + 1); b++) for (let a = max(0, x - 1); a <= min(w - 1, x + 1); a++) { const j = b * w + a; if (on[j] && !id[j]) { id[j] = k; stack[e++] = j; } } }
  }
  return { id, list };
}
/** Typical width of a stroke: area of the marks against the length of their edge. */
function penWidth(id, list, keep, w, h) { let area = 0, edge = 0; for (let y = 1, i; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { i = y * w + x; if (!keep[id[i]]) continue; area++; if (!id[i - 1] || !id[i + 1] || !id[i - w] || !id[i + w]) edge++; } return edge ? max(1, (2 * area) / edge) : 1; }

/** Everything about the ink in one picture. */
function study(c, thick) {
  const s = darkness(c, thick), { w, h, noise } = s; let { d } = s, band = new Float32Array(w * h), lines = 0, level = penLevel(d, noise); if (!level) return null;
  const low = max(2.2 * noise, 0.03);
  for (let turn = 0; turn < 2; turn++) {
    const a = trackLines(d, w, h, low), t = flip(d, w, h), b = trackLines(t, h, w, low); if (!a.length && !b.length) break;
    for (const l of a) if (dropLine(d, band, w, h, l, level, l.alone)) lines++;
    if (b.length) { const t2 = flip(d, w, h), b2 = new Float32Array(w * h); for (const l of b) if (dropLine(t2, b2, h, w, l, level, l.alone)) lines++; d = flip(t2, h, w); const bb = flip(b2, h, w); for (let i = 0; i < band.length; i++) band[i] = max(band[i], bb[i]); }
  }
  level = penLevel(d, noise); if (!level) return null; return Object.assign(s, { d, band, lines, level, thick });
}
/** Which points are ink. k: 1 is normal, less keeps fainter marks. */
function choose(s, k = 1) {
  const { d, band, w, h, level, noise } = s, on = new Uint8Array(w * h), strong = new Uint8Array(w * h), hi = max(5.5 * noise, 0.4 * level) * sqrt(k);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { if (d[i] < 0.02) continue; const r = at(s.rough, s.nx, s.ny, x / s.s - 0.5, y / s.s - 0.5), t = max(2.9 * r, 0.13 * level) * k + band[i] * 0.32; if (d[i] > t) on[i] = 1; if (d[i] > hi + band[i] * 0.5) strong[i] = 1; }
  // Something broad that is paler than the pen is a shadow, not a stroke.
  const pen0 = s.thick || (s.thick0 ||= (() => { const g = pieces(on, strong, d, w, h); return penWidth(g.id, g.list, g.list.map((m) => m && m.seed > 2), w, h); })()), r0 = max(3, round(pen0 * 0.95)), mk = Float32Array.from(on), core = most(mk, w, h, r0, -1); let broad = false; for (let i = 0; i < core.length; i++) if (core[i]) { if (d[i] < 0.68 * level) broad = true; else core[i] = 0; }
  if (broad) { const grown = most(core, w, h, r0 + 3); for (let i = 0; i < on.length; i++) if (grown[i] && d[i] < 0.68 * level) on[i] = strong[i] = 0; }
  const b = s.box, side = b && ((m) => (m.x0 < 3 && b.x0 > 9) || (m.y0 < 3 && b.y0 > 9) || (m.x1 > w - 4 && b.x1 < w - 10) || (m.y1 > h - 4 && b.y1 < h - 10));
  const { id, list } = pieces(on, strong, d, w, h), keep = new Uint8Array(list.length), least = max(6, (max(w, h) / 500) ** 2); let faint = 0;
  // What is left of a ruled line lies along it and is paler than the pen.
  if (s.lines) for (let i = 0; i < on.length; i++) if (id[i] && band[i] > 0.008) list[id[i]].along = (list[id[i]].along || 0) + 1;
  for (let i = 1; i < list.length; i++) { const m = list[i]; if (side && side(m) && (m.x1 < b.x0 || m.x0 > b.x1 || m.y1 < b.y0 || m.y0 > b.y1)) continue; if (m.along > m.n * 0.6 && m.mass / m.n < 0.6 * level) continue; if (m.seed >= 3 && m.n >= least) keep[i] = 1; else if (m.n >= least * 2) faint++; }
  return { on, id, list, keep, faint, pen: penWidth(id, list, keep, w, h) };
}
/** Puts marks that lie near each other together. Each group is one signature, or a stray mark. */
function groups(sel, w, h) {
  const l = sel.list.map((m, i) => (sel.keep[i] ? { ...m, ids: [i] } : null)).filter(Boolean); if (!l.length) return [];
  const big = l.reduce((a, b) => (b.mass > a.mass ? b : a)), gap = max(max(w, h) * 0.035, min(big.y1 - big.y0, h * 0.4) * 0.45);
  for (let go = true; go; ) { go = false; for (let i = 0; i < l.length; i++) for (let j = l.length - 1; j > i; j--) { const a = l[i], b = l[j]; if (max(a.x0, b.x0) - min(a.x1, b.x1) < gap && max(a.y0, b.y0) - min(a.y1, b.y1) < gap * 0.8) { l[i] = { x0: min(a.x0, b.x0), y0: min(a.y0, b.y0), x1: max(a.x1, b.x1), y1: max(a.y1, b.y1), mass: a.mass + b.mass, n: a.n + b.n, ids: a.ids.concat(b.ids) }; l.splice(j, 1); go = true; } } }
  return l.sort((a, b) => b.mass - a.mass);
}

const cut = (im, x, y, w, h, W, H) => { const c = el("canvas"); c.width = max(1, round(W)); c.height = max(1, round(H)); const g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, x, y, w, h, 0, 0, c.width, c.height); return c; };
/** First look, at a small size: where is the signature? Boxes are in points of the picture given. */
export function find(im) {
  const W = im.width, H = im.height, k = min(1, LOOK / max(W, H)), s = study(cut(im, 0, 0, W, H, W * k, H * k)); if (!s) return null;
  const sel = choose(s), g = groups(sel, s.w, s.h); if (!g.length) return null;
  const main = g.filter((x) => x.mass > g[0].mass * 0.22 && (x.x1 - x.x0) * 2 > g[0].x1 - g[0].x0 * 1).slice(0, 6), box = (b) => ({ x: b.x0 / k, y: b.y0 / k, w: (b.x1 - b.x0 + 1) / k, h: (b.y1 - b.y0 + 1) / k });
  // Numbered as they are read: from the top, and from the left where they stand side by side.
  if (!main.length) main.push(g[0]); main.sort((a, b) => (min(a.y1, b.y1) - max(a.y0, b.y0) > min(a.y1 - a.y0, b.y1 - b.y0) * 0.5 ? a.x0 - b.x0 : a.y0 - b.y0));
  return { boxes: main.map(box), first: main.indexOf(g[0]), stray: g.length - max(1, main.length), pen: sel.pen / k };
}
/** Second look, close up on one box. Keeps what the slider and the colours need, so changing them is quick. */
export function close(im, box, pen, bare) {
  const mx = max(box.w * 0.16, pen * 6, 12), my = max(box.h * 0.3, pen * 6, 12), x = max(0, box.x - mx), y = max(0, box.y - my), w = min(im.width, box.x + box.w + mx) - x, h = min(im.height, box.y + box.h + my) - y, k = min(FINE / max(w, h), max(1, min(2, 700 / max(w, h)))), c = cut(im, x, y, w, h, w * k, h * k), s = study(c, pen * k); if (!s) return null;
  return Object.assign(s, { x, y, k, box: bare ? null : { x0: (box.x - x) * k, y0: (box.y - y) * k, x1: (box.x + box.w - x) * k, y1: (box.y + box.h - y) * k } });
}
/** The finished ink: how solid each point is, 0 to 255. ink: -1 lighter to 1 darker. */
export function inkOf(s, ink = 0) {
  const { w, h } = s, sel = choose(s, 2 ** (-0.9 * ink)), d = s.noise > 0.028 * s.level ? (s.calm ||= soft(s.d, w, h)) : s.d, g = groups(sel, w, h); if (!g.length) return null;
  // Only the marks that belong to the box that was picked.
  const b = s.box, over = (m) => !b || (m.x1 >= b.x0 - 4 && m.x0 <= b.x1 + 4 && m.y1 >= b.y0 - 4 && m.y0 <= b.y1 + 4), ok = new Uint8Array(sel.list.length); let n = 0; for (const m of g) if (over(m)) for (const i of m.ids) { ok[i] = 1; n++; } if (!n) return null;
  const mask = new Float32Array(w * h); for (let i = 0; i < mask.length; i++) if (ok[sel.id[i]] && sel.id[i]) mask[i] = d[i];
  // Each stroke is measured against its own darkest point close by, so a light stroke comes out as dark as a heavy one.
  const r = max(2, round(sel.pen * 0.6)), top = soft(most(mask, w, h, r), w, h), near = most(mask, w, h, 1), full = 0.7 * s.level, a = new Uint8Array(w * h), lo = 0.3 - 0.14 * ink, hi = 0.68 - 0.2 * ink; let x0 = w, y0 = h, x1 = -1, y1 = -1;
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { if (!near[i]) continue; const v = clamp((d[i] / min(top[i], full) - lo) / (hi - lo), 0, 1); a[i] = round(255 * v * v * (3 - 2 * v)); if (a[i] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } }
  return x1 < 0 ? null : { a, w, h, x0, y0, x1, y1, pen: sel.pen, faint: sel.faint };
}
/** The colour of the pen, freed from the light in the room. */
export function penColour(s) {
  const { d, w, h, level, pix, col, nx, ny } = s, t = [0, 0, 0]; let n = 0; const l = []; for (let i = 0; i < d.length; i += 5) if (d[i] > level) l.push(d[i]); const hi = part(l, 0.5);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) if (d[i] > hi) { n++; for (let k = 0; k < 3; k++) t[k] += pix[i * 4 + k] / at(col[k], nx, ny, x / s.s - 0.5, y / s.s - 0.5); }
  if (!n) return [17, 17, 17]; const c = t.map((v) => v / n), m = max(...c), lo = min(...c), grey = m - lo < 0.13; if (grey) return [20, 20, 22];
  // Take the paper that shines through out of the colour, then set it dark enough to print.
  const v = c.map((q) => clamp((q - lo * 0.75) * 1.15, 0, 1)), k = min(1, 0.62 / max(...v)); return v.map((q) => round(255 * q * k));
}

/* ---------- From ink to a finished picture ---------- */
/** The ink in one colour on nothing, after rubbing out and turning, trimmed to what is left. rubs: [{r, p: [[x, y]]}] in points of the ink. grow: thicken by this many points, for very small forms. */
function drawInk(o, colour, rubs, angle, grow = 0) {
  let { a, w, h } = o; if (grow >= 0.5) { const r = ceil(grow), f = Float32Array.from(a), wide = most(f, w, h, r), k = grow / r; a = Uint8Array.from(wide, (v, i) => f[i] + (v - f[i]) * k); }
  const c = el("canvas"); c.width = w; c.height = h; const g = c.getContext("2d", { willReadFrequently: true }), m = g.createImageData(w, h); for (let i = 0; i < a.length; i++) if (a[i]) { m.data[i * 4] = colour[0]; m.data[i * 4 + 1] = colour[1]; m.data[i * 4 + 2] = colour[2]; m.data[i * 4 + 3] = a[i]; } g.putImageData(m, 0, 0);
  g.globalCompositeOperation = "destination-out"; g.lineCap = g.lineJoin = "round"; for (const q of rubs) { g.lineWidth = q.r * 2; g.beginPath(); g.moveTo(...q.p[0]); for (const x of q.p) g.lineTo(...x); g.lineTo(q.p.at(-1)[0] + 0.01, q.p.at(-1)[1]); g.stroke(); }
  let t = c; if (angle) { const z = (angle * PI) / 180, W = ceil(abs(w * Math.cos(z)) + abs(h * Math.sin(z))), H = ceil(abs(w * Math.sin(z)) + abs(h * Math.cos(z))); t = el("canvas"); t.width = W; t.height = H; const q = t.getContext("2d", { willReadFrequently: true }); q.imageSmoothingQuality = "high"; q.translate(W / 2, H / 2); q.rotate(z); q.drawImage(c, -w / 2, -h / 2); }
  const d = t.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, t.width, t.height).data; let x0 = t.width, y0 = t.height, x1 = -1, y1 = -1; for (let y = 0, i = 3; y < t.height; y++) for (let x = 0; x < t.width; x++, i += 4) if (d[i] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  return x1 < 0 ? null : { c: t, dark: colour, x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 };
}
const edgeOf = (W, H) => max(2, round(min(W, H) * 0.05));
/** Puts the ink in the middle of W x H, with a small margin. Shrinks in halves so thin strokes stay smooth. */
function place(ink, W, H, white) {
  const e = edgeOf(W, H), k = min((W - 2 * e) / ink.w, (H - 2 * e) / ink.h), w = ink.w * k, h = ink.h * k; let s = ink.c, sx = ink.x, sy = ink.y, sw = ink.w, sh = ink.h;
  while (sw / 2 > w) { const c = el("canvas"); c.width = max(1, round(sw / 2)); c.height = max(1, round(sh / 2)); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(s, sx, sy, sw, sh, 0, 0, c.width, c.height); s = c; sx = sy = 0; sw = c.width; sh = c.height; }
  const o = el("canvas"); o.width = W; o.height = H; const g = o.getContext("2d", { alpha: !white }); if (white) { g.fillStyle = "#fff"; g.fillRect(0, 0, W, H); } g.imageSmoothingQuality = "high"; g.drawImage(s, sx, sy, sw, sh, (W - w) / 2, (H - h) / 2, w, h);
  // Thin strokes lose strength when a picture shrinks a lot. Give some of it back.
  if (white && k < 0.6) { const m = g.getImageData(0, 0, W, H), d = m.data; for (let i = 0; i < d.length; i++) if (i % 4 < 3) d[i] = max(ink.dark[i % 4], 255 - (255 - d[i]) * 1.3); g.putImageData(m, 0, 0); } return o;
}

/* ---------- The page ---------- */
const COL = { black: [17, 17, 17], blue: [18, 48, 140] }, KEEP = "pdfbachat.signature", num = (v) => v.toLocaleString("en-IN"), inKb = (v) => `${num(round(v / 102.4) / 10)} KB`, still = () => matchMedia("(prefers-reduced-motion:reduce)").matches;
const paint = () => new Promise((r) => setTimeout(r, 40));
function mount(root) {
  let pic = null, found = null, pickAt = 0, s = null, o = null, own = COL.black, rubs = [], quarter = 0, ink = null, colour = "own", working = false, rubbing = false, photo = false, spot = null, late;
  const m = meter(), res = el("div.plate.out", { hidden: true }), file = el("p.small.sig-file", { role: "status" });
  const dz = dropzone({ accept: "image/*,.heic,.heif", label: "Choose a photo", raw: true, onfiles: ([f]) => add(f) });
  const cam = el("input.vh", { type: "file", accept: "image/*", capture: "environment", "aria-label": "Take a photo", tabindex: "-1", onchange: () => { const l = [...cam.files]; cam.value = ""; dz.take(l); } }), camB = matchMedia("(pointer:coarse)").matches && el("button.btn", { type: "button", onclick: () => cam.click() }, "Take a photo");
  if (camB) dz.box.querySelector(".btn").before(camB, cam);

  /* Clean it */
  const before = el("canvas", { role: "img", "aria-label": "Your photo" }), marks = el("div.sig-marks"), left = el("figure.sig-fig.sig-photo", {}, el("figcaption", {}, "Photo"), el("div.sig-pic", {}, el("div.sig-in", {}, before, marks)));
  const after = el("canvas", { role: "img", "aria-label": "The cleaned signature", onkeydown: rubKey }), ring = el("i.sig-ring", { hidden: true }), right = el("figure.sig-fig.sig-clean", {}, el("figcaption", {}, "Cleaned"), el("div.sig-pic", {}, el("div.sig-in", {}, after, ring)));
  const flip = (v) => { photo = v; flipB.textContent = v ? "Show the cleaned one" : "Show the photo"; two.classList.toggle("sig-see", v); }, flipB = el("button.btn.ghost.small.sig-flip", { type: "button", onclick: () => flip(!photo) }, "Show the photo"), two = el("div.sig-two", {}, left, right);
  const which = el("div.sig-which", { hidden: true, role: "group", "aria-label": "Which signature?" }), about = el("p.note", { role: "status", hidden: true });
  const slide = el("input", { type: "range", min: "-100", max: "100", step: "10", value: "0", id: "sig-ink", "aria-valuetext": "Normal", oninput: () => { const v = +slide.value; slide.setAttribute("aria-valuetext", v ? `${abs(v)}% ${v > 0 ? "darker" : "lighter"}` : "Normal"); stale(); clearTimeout(late); late = setTimeout(reink, 90); } });
  const cols = [["own", "As written"], ["black", "Black"], ["blue", "Blue"]].map(([id, t]) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(id === colour), onclick: (e) => { colour = id; for (const b of cols) b.setAttribute("aria-pressed", String(b === e.currentTarget)); stale(); redraw(); } }, t));
  const lean = el("input", { type: "range", min: "-20", max: "20", step: "1", value: "0", id: "sig-lean", "aria-valuetext": "0 degrees", oninput: () => { leanT.textContent = `${lean.value}°`; lean.setAttribute("aria-valuetext", `${lean.value} degrees`); stale(); redraw(); } }), leanT = el("output", {}, "0°");
  const b = (t, f, at = {}) => el("button.btn.ghost.small", { type: "button", onclick: f, ...at }, t);
  const rubB = b("Rub out a mark", () => { rubbing = !rubbing; spot = null; showRub(); if (rubbing) { if (photo) flipB.click(); after.focus({ preventScroll: true }); right.scrollIntoView({ block: "nearest" }); } }, { "aria-pressed": "false" }), undoB = b("Undo", () => { rubs.pop(); stale(); showRub(); redraw(); if (undoB.disabled) rubB.focus(); }, { disabled: true }), rubT = el("p.small", { role: "status", hidden: true }, "Drag over the mark. With the keyboard, the arrow keys move the ring and Space rubs.");
  const wide = el("input", { type: "range", min: "1", max: "10", step: "1", value: matchMedia("(pointer:coarse)").matches ? "6" : "3", id: "sig-wide", oninput: () => showRub() }), wideF = el("div.fld", { hidden: true }, el("label", { for: "sig-wide" }, "Size of the rubber"), wide);
  const clean = el("section.step", { hidden: true }, el("h2", {}, "2. Clean it"), which, two, flipB, about, el("div.fld.sig-ink", {}, el("label", { for: "sig-ink" }, "Ink"), el("div", {}, slide, el("p.sig-ends", { "aria-hidden": "true" }, el("span", {}, "Lighter"), el("span", {}, "Darker")))), el("div.sig-cols", { role: "group", "aria-label": "Ink colour" }, el("b", {}, "Ink colour"), cols),
    el("details.plus", {}, el("summary", {}, "More: rub out a mark, turn"), el("p.acts", {}, rubB, undoB, b("Quarter turn", () => { quarter = (quarter + 90) % 360; stale(); redraw(); })), rubT, wideF, el("div.fld", {}, el("label", { for: "sig-lean" }, "Straighten ", leanT), lean)));

  /* For the form */
  const px = el("p.note", { role: "status" }), f = fields(ask({}).filter((x) => x.id !== "type"), (v, id) => { if (id === "unit" && v.unit !== "px") extra.open = true; stale(); sizes(); bar.sync(); });
  f.box.querySelectorAll("input").forEach((i) => (i.inputMode = "decimal"));
  const set = /^(\d+)\s*kb$/i.exec(document.querySelector("#tool")?.dataset.preset || ""); // a page such as "signature to 20 KB" opens with that limit
  const rowOf = (id) => f.box.children[["w", "h", "unit", "dpi", "min", "max"].indexOf(id)], few = [rowOf("unit"), rowOf("dpi")], extra = el("details.plus", {}, el("summary", {}, "More: cm, mm, inches and dpi"), few); f.box.append(extra);
  const bar = limitsBar({ keys: ["w", "h", "unit", "dpi", "min", "max"], get: () => f.val, set: (l) => { for (const k of ["w", "h", "unit", "dpi", "min", "max"]) f.set(k, l[k]); if (l.unit !== "px" || l.dpi) extra.open = true; }, said: (l) => (l.type === "png" ? "The form takes a PNG. Press See-through PNG, or ask if a JPG is fine." : "") });
  const form = el("section.step", { hidden: true }, el("h2", {}, "3. For the form"), el("p.small", {}, "Copy the numbers from your form. Leave them empty to keep the signature at its own size."), bar.box, f.box, px);
  const go = el("button.btn", { type: "button", onclick: () => run("jpg") }, "Save signature"), goP = el("button.btn.ghost", { type: "button", onclick: () => run("png") }, "See-through PNG");
  const plate = el("div.plate.work.sig", {}, el("section.step", {}, el("h2", {}, "1. Your signature"), dz.box, el("p.small", {}, "Dark pen, plain white paper, daylight. Use only your own signature. Some forms also refuse edited pictures, so read the rules."), file), clean, form, el("section.step.run", {}, el("p.acts", {}, go, goP), m.box)); root.append(plate, res);

  const stale = () => { unwatched(res); res.hidden = true; res.replaceChildren(); if (!m.box.hidden && !working) m.done(); }, colourOf = () => (colour === "own" ? own : COL[colour]), tell = (t) => { about.textContent = t; about.hidden = !t; };
  function sync() { clean.hidden = !found; form.hidden = !found; go.disabled = goP.disabled = working || !ink; busy(!!pic); if (camB) camB.classList.toggle("ghost", !!pic); }
  function sizes() { const p = pixels(f.val), { w, h, unit, dpi } = f.val; px.textContent = p ? `The file will be exactly ${num(p[0])} × ${num(p[1])} pixels.` : unit !== "px" && w > 0 && h > 0 && !dpi ? "Type the dpi to turn this size into pixels." : w > 0 || h > 0 ? `Type the ${w > 0 ? "height" : "width"} too.` : ink ? `Its own size is ${natural().map(num).join(" × ")} pixels.` : ""; }
  const natural = () => { const e = 1.1; let W = ink.w, H = ink.h; const k = min(1, 1600 / max(W, H)); W *= k; H *= k; const m2 = edgeOf(W, H); return [round(W * e) || 8, round(H + 2 * m2 + H * 0.02)].map((v) => max(16, v)); };

  async function add(x) {
    if (working) return; working = true; const had = pic; pic = found = s = o = ink = null; rubs = []; quarter = 0; lean.value = "0"; leanT.textContent = "0°"; slide.value = "0"; slide.setAttribute("aria-valuetext", "Normal"); pickAt = 0; show.told = false; flip(false); rubbing = false; spot = null; file.textContent = ""; tell(""); stale(); showRub(); sync(); m.set(0.15, "Opening the photo…"); await paint(); let e;
    try { pic = await open(x); file.textContent = `${pic.name} · ${inKb(pic.bytes)} · ${num(pic.W)} × ${num(pic.H)} pixels`; m.set(0.35, "Looking for the signature…"); await paint(); found = find(pic.full); pickAt = found?.first || 0; if (!found) throw new UserError("No clear ink was found in this photo. Sign with a dark pen on white paper, go closer, and take it again in daylight."); m.set(0.6, "Cleaning the paper…"); await paint(); near(); } catch (y) { e = y; found = null; if (!pic && had) file.textContent = ""; }
    working = false; sync(); if (e) return m.fail(e); m.done(); show();
  }
  const boxes = () => (found.boxes.length > 1 && pickAt === found.boxes.length ? [found.boxes.reduce((a, q) => { const x = min(a.x, q.x), y = min(a.y, q.y); return { x, y, w: max(a.x + a.w, q.x + q.w) - x, h: max(a.y + a.h, q.y + q.h) - y }; })] : [found.boxes[pickAt]]);
  function near() { s = close(pic.full, boxes()[0], found.pen); own = s ? penColour(s) : COL.black; o = s && inkOf(s, slide.value / 100); if (!o) throw new UserError("The ink in this photo is too faint to clean. Use a darker pen, go closer and take it again in daylight."); }
  /** Draws both pictures after a new photo or another pick. */
  function show() {
    const many = found.boxes.length > 1, { x, y, w, h, k } = s, q = many ? { x: 0, y: 0, w: pic.w, h: pic.h } : { x, y, w: w / k, h: h / k }, z = min(1, 900 / max(q.w, q.h)); before.width = round(q.w * z); before.height = round(q.h * z); const g = before.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(pic.full, q.x, q.y, q.w, q.h, 0, 0, before.width, before.height);
    const names = found.boxes.map((_, i) => `Signature ${i + 1}`), choose1 = async (i) => { if (working) return; if (i === pickAt) return flip(false); const was = pickAt; pickAt = i; rubs = []; working = true; stale(); sync(); m.set(0.5, "Cleaning the paper…"); await paint(); let e; try { near(); } catch (y2) { e = y2; pickAt = was; try { near(); } catch { /* stays as it was */ } } working = false; m.done(); if (!e) flip(false); show(); which.querySelectorAll("button")[pickAt]?.focus({ preventScroll: true }); if (e) m.fail(e); };
    which.hidden = !many; if (many) { which.replaceChildren(el("b", {}, "Which one?"), el("div", {}, [...names, "All of it"].map((t, i) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(i === pickAt), onclick: () => choose1(i) }, t)))); if (!photo && !matchMedia("(min-width:900px)").matches && !show.told) { show.told = true; flip(true); } }
    marks.replaceChildren(...(many ? found.boxes.map((v, i) => el("button.sig-box" + (i === pickAt || pickAt === names.length ? ".on" : ""), { type: "button", tabindex: "-1", "aria-hidden": "true", style: { left: (v.x / pic.w) * 100 + "%", top: (v.y / pic.h) * 100 + "%", width: (v.w / pic.w) * 100 + "%", height: (v.h / pic.h) * 100 + "%" }, onclick: () => choose1(i) }, el("b", {}, String(i + 1)))) : []));
    notes(); showRub(); redraw();
  }
  function notes() {
    let area = 0; for (let i = 0; i < o.a.length; i += 7) if (o.a[i] > 128) area++; const share = area / (o.a.length / 7);
    tell([share > 0.33 && "This does not look like a signature on paper. Check the cleaned picture.", s.lines > 0 && "Lines or folds in the paper were found and taken out. Look closely where they touched your signature. Plain, flat paper gives the best result.", s.level < 0.35 && "The ink is faint in this photo. A darker pen gives a better result.", (s.w / s.k) < 260 && "The signature is small in this photo, so it may look soft. Go closer and take it again.", found.stray > 0 && `${plural(found.stray, "other mark")} away from the signature ${found.stray > 1 ? "were" : "was"} left out.`].filter(Boolean).join(" "));
  }
  function reink() { if (!s || working) return; const n = inkOf(s, slide.value / 100); if (!n) return tell("Nothing is left at this setting. Move Ink towards Darker."); o = n; notes(); redraw(); }
  const turnBy = () => (quarter + +lean.value) % 360;
  /** While rubbing, the whole close-up is shown unturned, so the marks are where they are in the photo. */
  function redraw() {
    if (!o) return; ink = drawInk(o, colourOf(), rubs, turnBy()); const g = after.getContext("2d");
    if (rubbing) { const all = drawInk(o, colourOf(), rubs, 0), z = min(1, 1000 / max(o.w, o.h)); after.width = round(o.w * z); after.height = round(o.h * z); g.fillStyle = "#fff"; g.fillRect(0, 0, after.width, after.height); g.imageSmoothingQuality = "high"; if (all) g.drawImage(all.c, 0, 0, after.width, after.height); }
    else if (ink) { const W = round(clamp((right.clientWidth || 340) * min(3, devicePixelRatio || 1), 300, 1100)), H = max(40, round((W * ink.h) / ink.w)); after.width = W; after.height = H + 20; g.drawImage(place(ink, W, H + 20, true), 0, 0); } else { after.width = 400; after.height = 160; g.fillStyle = "#fff"; g.fillRect(0, 0, 400, 160); }
    if (!ink) tell("Everything has been rubbed out. Press Undo."); sizes(); sync();
  }

  /* Rubbing out */
  const rad = () => (o ? max(3, (max(o.w, o.h) / 260) * wide.value * 1.4) : 5);
  function showRub() { rubB.setAttribute("aria-pressed", String(rubbing)); rubB.textContent = rubbing ? "Stop rubbing out" : "Rub out a mark"; undoB.disabled = !rubs.length; rubT.hidden = wideF.hidden = !rubbing; after.classList.toggle("sig-rub", rubbing); if (rubbing) after.tabIndex = 0; else after.removeAttribute("tabindex"); ring.hidden = !rubbing || !spot; if (rubbing && spot && o) { const k = 100 / o.w, v = 100 / o.h; Object.assign(ring.style, { left: (spot[0] - rad()) * k + "%", top: (spot[1] - rad()) * v + "%", width: rad() * 2 * k + "%", height: rad() * 2 * v + "%" }); } if (o && showRub.was !== rubbing) { showRub.was = rubbing; redraw(); } }
  const spotOf = (e) => { const r = after.getBoundingClientRect(); return [clamp(((e.clientX - r.left) / r.width) * o.w, 0, o.w), clamp(((e.clientY - r.top) / r.height) * o.h, 0, o.h)]; }; let held = null;
  const quick = () => { const g = after.getContext("2d"), z = after.width / o.w, p = held.p; g.strokeStyle = "#fff"; g.lineCap = g.lineJoin = "round"; g.lineWidth = held.r * 2 * z; g.beginPath(); g.moveTo(p.at(-2)?.[0] * z || p[0][0] * z, p.at(-2)?.[1] * z || p[0][1] * z); g.lineTo(p.at(-1)[0] * z + 0.01, p.at(-1)[1] * z); g.stroke(); };
  after.onpointerdown = (e) => { if (!rubbing || e.button) return; e.preventDefault(); after.setPointerCapture(e.pointerId); spot = spotOf(e); held = { r: rad(), p: [spot] }; stale(); quick(); showRub(); };
  after.onpointermove = (e) => { if (!rubbing) return; spot = spotOf(e); if (held) { held.p.push(spot); quick(); } showRub(); };
  after.onpointerup = after.onpointercancel = () => { if (!held) return; rubs.push(held); held = null; showRub(); redraw(); };
  function rubKey(e) { if (!rubbing || e.ctrlKey || e.metaKey || e.altKey) return; const q = (e.shiftKey ? 0.06 : 0.015) * max(o.w, o.h), a = { ArrowLeft: [-q, 0], ArrowRight: [q, 0], ArrowUp: [0, -q], ArrowDown: [0, q] }[e.key]; spot ||= [o.w / 2, o.h / 2]; if (a) spot = [clamp(spot[0] + a[0], 0, o.w), clamp(spot[1] + a[1], 0, o.h)]; else if (e.key === " " || e.key === "Enter") { rubs.push({ r: rad(), p: [[...spot]] }); stale(); redraw(); } else return; e.preventDefault(); showRub(); }

  /* Saving */
  async function run(type) {
    if (working || !ink) return; clearTimeout(late); reink(); const from2 = document.activeElement; let e, r; working = true; sync(); plate.inert = true; m.set(0.1, "Drawing…"); await paint();
    try {
      const v = { ...f.val, type }, free = !(v.w > 0) && !(v.h > 0); if (free) { [v.w, v.h] = natural(); v.unit = "px"; } let q = wanted(v); const white = type === "jpg";
      for (let turn = 0; ; turn++) {
        // Strokes that would come out thinner than a point are made a little wider first, so they do not fade away.
        const k = min(q.W / ink.w, q.H / ink.h), grow = o.pen * k < 2 ? min(8, (2 / k - o.pen) / 2) : 0, pen = grow > 0.4 ? drawInk(o, colourOf(), rubs, turnBy(), grow) : ink;
        r = await finish(place(pen, q.W, q.H, white), q, `signature-${q.W}x${q.H}.${type}`, m.set); if (grow > 0.4) r.notes.push("The strokes were made slightly thicker, so that they stay clear at this small size.");
        // With no size asked for, the picture itself may shrink to meet the KB limit.
        if (!free || (r.met && !r.notes.some((t) => /squeezed/.test(t))) || !q.max || turn > 8 || min(q.W, q.H) < 24) break; q = { ...q, W: round(q.W * 0.8), H: round(q.H * 0.8) };
      }
    } catch (x) { e = x; }
    working = false; plate.inert = false; sync(); if (e) { m.fail(e); from2?.focus?.({ preventScroll: true }); return; } m.done(); if (r.met) download(r.blob, r.name); done(r);
  }
  function done(r) {
    const url = URL.createObjectURL(r.blob), fl = new File([r.blob], r.name, { type: r.blob.type }), bad = r.rows.filter((x) => !x[2]).length; headOf(res, [r], { warn: bad ? "Not everything fits" : "" }); const head = el("div.verdict" + (bad ? ".ph-no" : ""), { tabindex: "-1", role: "status" }, el("b", {}, res.says()), el("span", {}, bad ? `${bad} of your numbers ${bad > 1 ? "are" : "is"} not met` : set ? "It is within the limits set on this page" : "It matches every number you typed"));
    if (!bad && !(f.val.w > 0) && !f.val.max && !f.val.min) head.lastChild.textContent = "At its own size";
    res.replaceChildren(head, el("section.ph-card", {}, el("div.ph-pic", {}, el("img", { src: url, alt: "The finished signature" })), el("div", {}, el("h3", {}, r.name), el("p.ph-size", {}, `${r.rows[0][1]} pixels, ${inKb(r.blob.size)} (${num(r.blob.size)} bytes)`), el("ul.ph-rules", {}, r.rows.map(([a, v, ok]) => el("li" + (ok ? ".good" : ".bad"), {}, el("b", {}, ok ? "Met" : "Not met"), el("span", {}, a), !ok && el("i", {}, "It is " + v)))), r.notes.map((n) => el("p.note", {}, n)), bar.offer(),
      el("p.acts", {}, el("button.btn" + (bad ? "" : ".main"), { type: "button", onclick: () => download(r.blob, r.name) }, bad ? "Download anyway" : "Download again"), el("button.btn.ghost", { type: "button", onclick: toPdf }, "Use it on a PDF"), toDesk([r]), navigator.canShare?.({ files: [fl] }) && el("button.btn.ghost", { type: "button", onclick: () => navigator.share({ files: [fl] }).then(() => wasSaved([r], "Shared"), () => {}) }, "Share")))),
      el("p.small", {}, "Checked by opening the finished file again. KB is counted as 1000 bytes for the largest size and 1024 for the smallest, so the file passes whichever way a site counts. A form may have other rules. Those are not checked here."));
    if (bad) watched({ box: res, outs: [r], o: {}, dl: res.querySelector(".acts .btn") }); // the one that fits was downloaded already
    res.hidden = false; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "nearest", behavior: still() ? "auto" : "smooth" });
  }
  /** Sign PDF offers the signature it finds under this name. It is the same place its own "Remember" uses. */
  async function toPdf() {
    if (!ink) return; let all = {}; try { all = JSON.parse(localStorage.getItem(KEEP) || "{}") || {}; } catch { /* starts again */ }
    const yes = await dialog("Use it on a PDF", el("p", {}, `Sign PDF opens next. Add your PDF, press Signature, and choose “Use the remembered one”. For that, the signature is kept in this browser until you press “Forget it” there.${all.sign ? " It takes the place of the signature that is kept now." : ""}`), [{ label: "Keep it and open Sign", value: () => true }, { label: "Stay here", ghost: true, value: () => null }]); if (!yes) return;
    const k = min(1, 900 / max(ink.w, ink.h)), c = el("canvas"); c.width = max(1, round(ink.w * k)); c.height = max(1, round(ink.h * k)); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(ink.c, ink.x, ink.y, ink.w, ink.h, 0, 0, c.width, c.height);
    try { localStorage.setItem(KEEP, JSON.stringify({ ...all, sign: { png: c.toDataURL() } })); } catch { return toast("This browser could not keep the signature. Save the see-through PNG and add it in Sign PDF."); } location.href = document.documentElement.dataset.base + "sign-pdf/";
  }
  if (set) f.set("max", +set[1]);
  sync(); return { take: dz.take };
}
export default { "signature-cleaner": { mount } };
