// "Pages that are there twice": exactly the same, looks the same (two scans), or nearly the same (one number is different). Look: twins.css.
// Calling two pages the same when they are not is the worst mistake here. So the words decide where there are words, scans are laid over each other piece by piece, and what is in doubt counts as nearly the same.
import { L, el, items, render, openLib, savePdf, out, stem, plural, tick, isRtl } from "./core.js";
import { dropzone, meter, results, busy, toast } from "./ui.js";
import { carry, keepPages, isBlank } from "./ops-pages.js";
import { papers, large } from "./strip.js";
import { shade, pieces, head as upSide, axis } from "./upright.js";

/* ---------- Two pictures over each other ---------- */
/** Short sign of a page without words: where its ink lies, whatever its lean, shift and size. */
export function signOf(c) {
  const s = shade(c), { W, H, dark, deep } = s, lim = Math.max(14, deep * 0.4), X = [], Y = []; let n = 0; for (let i = 0; i < dark.length; i++) if (dark[i] > lim) n++;
  const every = Math.max(1, Math.round(n / 40000)); let k = 0; for (let i = 0; i < dark.length; i++) if (dark[i] > lim && ++k % every === 0) { X.push(i % W); Y.push((i / W) | 0); }
  if (n < 60) return { empty: true, W, H };
  // The lean: lines stand sharpest in the sum of each row, or of each column when the page lies sideways.
  const sharp = (P, Q, size, t) => { const h = new Float32Array(size + 200); for (let i = 0; i < P.length; i++) { const y = Math.round(P[i] - Q[i] * t) + 100; if (y >= 0 && y < h.length) h[y]++; } let v = 0; for (let i = 1; i < h.length; i++) v += (h[i] - h[i - 1]) ** 2; return v; };
  const best = (P, Q, size) => { let b = [-1, 0]; for (let t = -0.08; t <= 0.0801; t += 0.005) { const v = sharp(P, Q, size, t); if (v > b[0]) b = [v, t]; } for (const st of [0.0025, 0.00125, 0.0006]) for (const t of [b[1] - st, b[1] + st]) { const v = sharp(P, Q, size, t); if (v > b[0]) b = [v, t]; } return b; };
  const across = best(Y, X, H), down = best(X, Y, W), tan = across[0] >= down[0] ? across[1] : -down[1], an = Math.atan(tan), co = Math.cos(an), si = Math.sin(an);
  const U = new Float32Array(X.length), V = new Float32Array(X.length); let mu = 0, mv = 0; for (let i = 0; i < X.length; i++) { mu += U[i] = X[i] * co + Y[i] * si; mv += V[i] = Y[i] * co - X[i] * si; } mu /= X.length; mv /= X.length;
  let r = 0; for (let i = 0; i < X.length; i++) r += (U[i] - mu) ** 2 + (V[i] - mv) ** 2; r = Math.sqrt(r / X.length);
  const N = 96, G = 40, row = new Float32Array(N), col = new Float32Array(N), grid = new Float32Array(G * G), put = (h, p, m) => { const q = Math.floor(p), f = p - q; if (q >= 0 && q + 1 < m) { h[q] += 1 - f; h[q + 1] += f; } };
  for (let i = 0; i < X.length; i++) { const u = (U[i] - mu) / r / 2.2, v = (V[i] - mv) / r / 2.2; put(row, (v + 1) * 0.5 * (N - 1), N); put(col, (u + 1) * 0.5 * (N - 1), N); const gx = Math.floor((u + 1) * 0.5 * G), gy = Math.floor((v + 1) * 0.5 * G); if (gx >= 0 && gy >= 0 && gx < G && gy < G) grid[gy * G + gx]++; }
  const norm = (h) => { let m = 0; for (const x of h) m += x; m /= h.length; let q = 0; for (let i = 0; i < h.length; i++) { h[i] -= m; q += h[i] ** 2; } q = Math.sqrt(q) || 1; for (let i = 0; i < h.length; i++) h[i] /= q; return h; };
  // Soft, so that a cell more or less does not matter
  const soft = new Float32Array(G * G); for (let y = 0; y < G; y++) for (let x = 0; x < G; x++) { let v = 0, w = 0; for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) if (y + a >= 0 && y + a < G && x + b >= 0 && x + b < G) { const z = (2 - Math.abs(a)) * (2 - Math.abs(b)); v += z * grid[(y + a) * G + x + b]; w += z; } soft[y * G + x] = v / w; }
  return { W, H, row: norm(row), col: norm(col), grid: norm(soft), an, mu, mv, r, share: n / dark.length };
}
const rev = (h) => h.slice().reverse(), dot = (a, b, s) => { let v = 0; const n = a.length; for (let i = Math.max(0, -s), e = Math.min(n, n - s); i < e; i++) v += a[i] * b[i + s]; return v; }, slide = (a, b) => { let m = -1; for (let s = -3; s <= 3; s++) { const v = dot(a, b, s); if (v > m) m = v; } return m; };
/** The same sign for a page turned by q quarters clockwise. */
function turned(s, q) {
  if (!q) return s; const G = 40, g = new Float32Array(G * G); for (let y = 0; y < G; y++) for (let x = 0; x < G; x++) { const [X, Y] = q === 1 ? [G - 1 - y, x] : q === 2 ? [G - 1 - x, G - 1 - y] : [y, G - 1 - x]; g[Y * G + X] = s.grid[y * G + x]; }
  return { row: q === 1 ? s.col : q === 2 ? rev(s.row) : rev(s.col), col: q === 1 ? rev(s.row) : q === 2 ? rev(s.col) : s.row, grid: g };
}
/** For each page the few others that may show the same: Map(i -> [[j, quarters, how alike]]), j < i. */
export async function alike(signs, keep = 3) {
  const res = new Map(), at = signs.map((s, i) => (s && !s.empty ? i : -1)).filter((i) => i >= 0), T = new Map(at.map((i) => [i, [0, 1, 2, 3].map((q) => turned(signs[i], q))]));
  const grid = (a, b) => { let m = -1; const G = 40; for (let dy = -1; dy < 2; dy++) for (let dx = -1; dx < 2; dx++) { let v = 0; for (let y = Math.max(0, -dy); y < Math.min(G, G - dy); y++) for (let x = Math.max(0, -dx), o = y * G, p = (y + dy) * G + dx; x < Math.min(G, G - dx); x++) v += a[o + x] * b[p + x]; if (v > m) m = v; } return m; };
  let n = 0; for (const i of at) { if (n++ % 10 === 9) await tick(); let l = []; for (const j of at) { if (j >= i) break; const a = signs[i].share / signs[j].share; if (a > 3 || a < 0.33) continue; for (let q = 0; q < 4; q++) { const t = T.get(j)[q], v = slide(signs[i].row, t.row) + slide(signs[i].col, t.col); if (v > 1.3) l.push([j, q, v]); } } l = l.sort((x, y) => y[2] - x[2]).slice(0, 100).map(([j, q]) => [j, q, grid(signs[i].grid, T.get(j)[q].grid)]).filter((x) => x[2] > 0.8).sort((x, y) => y[2] - x[2]); const seen = new Set(); res.set(i, l.filter((x) => !seen.has(x[0]) && seen.add(x[0])).slice(0, keep)); }
  return res;
}
/** A page drawn for the close look, LONG dots high or wide. A scan is drawn in its own dots first and then made larger softly, as the edges of large dots would look like ink. */
const LONG = 2800;
/** soft: this many dots, for a drawn page that is laid over a scan with so many. */
export async function closeUp(pg, soft) {
  const { OPS: O } = await L.js(), ol = await pg.getOperatorList(), v = pg.getViewport({ scale: 1 }), long = Math.max(v.width, v.height); let own = 0; ol.fnArray.forEach((f, i) => { if (f === O.paintImageXObject || f === O.paintInlineImageXObject || f === O.paintImageMaskXObject) { const a = ol.argsArray[i]; own = Math.max(own, a[1] || a[0]?.width || 0, a[2] || a[0]?.height || 0); } });
  if (soft) own = 0; const c = await render(pg, { scale: Math.max(600, Math.min(LONG, own || soft || LONG)) / long, max: 12e6 }); if (!own && soft) own = Math.min(LONG, soft); if (!own || own >= LONG) return { c, own: LONG };
  const k = LONG / Math.max(c.width, c.height), d = document.createElement("canvas"); d.width = Math.round(c.width * k); d.height = Math.round(c.height * k); const q = d.getContext("2d", { willReadFrequently: true }); q.imageSmoothingQuality = "high"; q.drawImage(c, 0, 0, d.width, d.height); c.width = c.height = 0; return { c: d, own };
}
/** The dots of closeUp() ready to be laid over another page. */
export function plate(c) {
  const { W, H, dark, deep } = shade(c), top = Math.max(24, deep * 0.8), a = new Uint8Array(W * H); for (let i = 0; i < a.length; i++) a[i] = Math.min(255, (dark[i] * 255) / top); const lv = [{ W, H, a }];
  for (let k = 0; k < 3; k++) { const p = lv[k], w = p.W >> 1, h = p.H >> 1, q = new Uint8Array(w * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = 2 * y * p.W + 2 * x; q[y * w + x] = (p.a[o] + p.a[o + 1] + p.a[o + p.W] + p.a[o + p.W + 1] + 2) >> 2; } lv.push({ W: w, H: h, a: q }); }
  const hs = pieces({ W, H, dark, deep }, 0.4).list.map((p) => p[3]).filter((h) => h > 9 && h < 90).sort((x, y) => x - y), at = (q) => hs[Math.floor(hs.length * q)] || 0; return { W, H, lv, faint: deep < 40, small: [at(0.1), at(0.25), at(0.5), at(0.9)] };
}
/** From a place on page A to the place on page B, both as large as their signs were, brought to the size of the plates. */
function guess(sa, sb, q, A, B) {
  // A: u = (R(-an) x - m) / r. The same u stands on page B turned by q quarters.
  const k = sb.r / sa.r, th = sb.an - sa.an - 0, ca = Math.cos(sa.an), za = Math.sin(sa.an), cb = Math.cos(sb.an), zb = Math.sin(sb.an), qc = [1, 0, -1, 0][q], qs = [0, -1, 0, 1][q], fa = A.W / sa.W, fb = B.W / sb.W;
  const go = (x, y) => { x /= fa; y /= fa; const u = (x * ca + y * za - sa.mu) * k, v = (y * ca - x * za - sa.mv) * k, U = u * qc + v * qs + sb.mu, V = -u * qs + v * qc + sb.mv; return [(U * cb - V * zb) * fb, (U * zb + V * cb) * fb]; }; void th;
  const o = go(0, 0), i = go(1, 0), j = go(0, 1); return [i[0] - o[0], j[0] - o[0], o[0], i[1] - o[1], j[1] - o[1], o[1]];
}
function warp(b, m, W, H, z, field) {
  const out = new Uint8Array(W * H), [a, c, e, d, f, g] = [m[0], m[1], m[2] / z, m[3], m[4], m[5] / z];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let X = a * x + c * y + e, Y = d * x + f * y + g; if (field) { const [p, q] = field(x, y); X += p; Y += q; } const i = Math.floor(X), j = Math.floor(Y); if (i < 0 || j < 0 || i + 1 >= b.W || j + 1 >= b.H) continue; const u = X - i, v = Y - j, o = j * b.W + i; out[y * W + x] = (b.a[o] * (1 - u) + b.a[o + 1] * u) * (1 - v) + (b.a[o + b.W] * (1 - u) + b.a[o + b.W + 1] * u) * v; }
  return out;
}
/** How far each tile of p has to move to lie on q: [[x, y, dx, dy, weight]] */
function tiles(p, q, W, H, nx, ny, R) {
  const l = [], w = Math.floor(W / nx), h = Math.floor(H / ny), st = w * h > 9000 ? 2 : 1;
  for (let ty = 0; ty < ny; ty++) for (let tx = 0; tx < nx; tx++) {
    const x0 = Math.max(R, tx * w), y0 = Math.max(R, ty * h), x1 = Math.min(W - R, tx * w + w), y1 = Math.min(H - R, ty * h + h); let ink = 0; for (let y = y0; y < y1; y += st) for (let x = x0; x < x1; x += st) ink += p[y * W + x]; if (ink * st * st < 255 * 12) continue;
    const E = new Float64Array((2 * R + 1) ** 2), far = (k, max) => { const dy = Math.floor(k / (2 * R + 1)) - R, dx = (k % (2 * R + 1)) - R; let s = 0; for (let y = y0; y < y1 && s < max; y += st) for (let x = x0, o = y * W, t = (y + dy) * W + dx; x < x1; x += st) { const v = p[o + x] - q[t + x]; s += v * v; } return s; }; let b = far(E.length >> 1, Infinity), bi = E.length >> 1; for (let k = 0; k < E.length; k++) { const s = far(k, b); if (s < b) { b = s; bi = k; } } { const D = 2 * R + 1; for (const k of [bi - 1, bi + 1, bi - D, bi + D]) if (k >= 0 && k < E.length) E[k] = far(k, Infinity); }
    const D = 2 * R + 1, dx = (bi % D) - R, dy = ((bi / D) | 0) - R, sub = (m, o, n) => { const z = m + n - 2 * o; return z > 0 && m < 1e17 && n < 1e17 ? Math.max(-0.5, Math.min(0.5, (m - n) / (2 * z))) : 0; };
    l.push([(x0 + x1) / 2, (y0 + y1) / 2, dx + (Math.abs(dx) < R ? sub(E[bi - 1], b, E[bi + 1]) : 0), dy + (Math.abs(dy) < R ? sub(E[bi - D], b, E[bi + D]) : 0), Math.sqrt(ink), Math.abs(dx) === R || Math.abs(dy) === R]);
  } return l;
}
/** The straight change (x, y) -> (dx, dy) that fits most tiles. */
function fit(l, few) {
  let w = l.map((t) => t[4] * (t[5] ? 0.2 : 1)), r = null;
  for (let k = 0; k < 6; k++) {
    const S = [[1e-3, 0, 0], [0, 1e-3, 0], [0, 0, 1e-3]], P = [0, 0, 0], Q = [0, 0, 0]; l.forEach((t, i) => { const v = [t[0] / 500, t[1] / 500, 1]; for (let a = 0; a < 3; a++) { for (let b = 0; b < 3; b++) S[a][b] += w[i] * v[a] * v[b]; P[a] += w[i] * v[a] * t[2]; Q[a] += w[i] * v[a] * t[3]; } });
    if (few) { let s = 0, p = 0, q = 0; l.forEach((t, i) => { s += w[i]; p += w[i] * t[2]; q += w[i] * t[3]; }); r = [0, 0, p / (s || 1), 0, 0, q / (s || 1)]; } else { const sol = (R) => { const M = S.map((x, i) => [...x, R[i]]); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) if (j !== i) { const f = M[j][i] / M[i][i]; for (let c = i; c < 4; c++) M[j][c] -= f * M[i][c]; } return M.map((x, i) => x[3] / x[i]); }, a = sol(P), b = sol(Q); r = [a[0] / 500, a[1] / 500, a[2], b[0] / 500, b[1] / 500, b[2]]; }
    const e = l.map((t) => Math.hypot(r[0] * t[0] + r[1] * t[1] + r[2] - t[2], r[3] * t[0] + r[4] * t[1] + r[5] - t[3])), s = Math.max(0.3, [...e].sort((a, b) => a - b)[e.length >> 1] || 0); w = l.map((t, i) => (t[4] * (t[5] ? 0.2 : 1)) / (1 + (e[i] / s / 1.5) ** 4)); r.err = s;
  } return r;
}
/** Change m, and after it the small change f that was found at size z. */
const chain = (m, f, z) => { const E = [1 + f[0], f[1], f[2] * z, f[3], 1 + f[4], f[5] * z]; return [m[0] * E[0] + m[1] * E[3], m[0] * E[1] + m[1] * E[4], m[0] * E[2] + m[1] * E[5] + m[2], m[3] * E[0] + m[4] * E[3], m[3] * E[1] + m[4] * E[4], m[3] * E[2] + m[4] * E[5] + m[5]]; };
/** Are the two alike enough to go on? Two pages of other words lie apart by now. */
function near(p, b, m, z) { const q = warp(b, m, p.W, p.H, z); let a = 0, c = 0, d = 0; for (let i = 0; i < q.length; i++) { a += p.a[i] * q[i]; c += p.a[i] ** 2; d += q[i] ** 2; } near.last = a / Math.sqrt(c * d || 1); return near.last > 0.8; }
/** Largest value within one dot of each place (square of 3) */
function wide(a, W, H) { const t = new Uint8Array(W * H), o = new Uint8Array(W * H); for (let y = 0; y < H; y++) for (let x = 1, i = y * W + 1; x < W - 1; x++, i++) t[i] = Math.max(a[i - 1], a[i], a[i + 1]); for (let i = W; i < W * (H - 1); i++) o[i] = Math.max(t[i - W], t[i], t[i + W]); return o; }
/** A very small picture of a page (350 dots), kept for every page, and how alike two of them are once they lie over each other: 0 to 1. */
export function small(c) { const { W, H, dark, deep } = shade(c), w = W >> 1, h = H >> 1, a = new Uint8Array(w * h), top = Math.max(24, deep * 0.8), v = (i) => Math.min(255, (dark[i] * 255) / top); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = 2 * y * W + 2 * x; a[y * w + x] = (v(o) + v(o + 1) + v(o + W) + v(o + W + 1)) / 4; } return { W: w * 8, H: h * 8, lv: { 3: { W: w, H: h, a } } }; }
export function rough(A, B, sa, sb, q) {
  let m = guess(sa, sb, q, A, B); const p = A.lv[3]; for (const [nx, ny, R] of [[1, 1, 9], [3, 4, 4], [4, 5, 2], [5, 7, 2]]) { const l = tiles(p.a, warp(B.lv[3], m, p.W, p.H, 8), p.W, p.H, nx, ny, R); if (!l.length) return 0; m = chain(m, fit(l, l.length < 5), 8); }
  near(p, B.lv[3], m, 8); return near.last;
}
/**
 * Lays page B over page A and looks for ink that only one of them has.
 * -> {ok: could be laid over, worst: how much ink stands alone at the worst place, at: [x, y, w, h] of it in parts of page A, m: from A to B}
 */
export function overlay(A, B, sa, sb, q = 0) {
  let m = sa ? guess(sa, sb, q, A, B) : [B.W / A.W, 0, 0, 0, B.H / A.H, 0], err = 0;
  for (const [k, nx, ny, R] of [[3, 1, 1, 9], [3, 3, 4, 4], [3, 4, 5, 3], [2, 5, 7, 3], [1, 6, 9, 2], [0, 8, 12, 2]]) {
    const p = A.lv[k], z = 1 << k, w = warp(B.lv[k], m, p.W, p.H, z), l = tiles(p.a, w, p.W, p.H, nx, ny, R); if (!l.length) return { ok: false, worst: 1e3 };
    // w(x + d) = p(x): the place on B for x is M(x + d)
    const f = fit(l, l.length < 5), next = chain(m, f, z); err = f.err; m = next; if (k === 2 && !near(p, B.lv[k], m, z)) return { ok: false, worst: 1e3 };
  }
  const { W, H, a } = A.lv[0]; let w = warp(B.lv[0], m, W, H, 1);
  // Paper is never quite flat: each small field may still move by a dot or two, and follows its neighbours.
  const nx = Math.round(W / 90), ny = Math.round(H / 70), F = tiles(a, w, W, H, nx, ny, 2), g = new Float32Array(nx * ny * 2), ow = Math.floor(W / nx), oh = Math.floor(H / ny); { const c = new Float32Array(nx * ny), s = new Float32Array(nx * ny * 2); for (const t of F) { if (t[5]) continue; const i = Math.min(ny - 1, Math.floor(t[1] / oh)) * nx + Math.min(nx - 1, Math.floor(t[0] / ow)); c[i] = t[4]; s[2 * i] = t[2] * t[4]; s[2 * i + 1] = t[3] * t[4]; } for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { let u = 0, v = 0, n = 20; for (let b = -1; b < 2; b++) for (let d = -1; d < 2; d++) if (y + b >= 0 && y + b < ny && x + d >= 0 && x + d < nx) { const i = (y + b) * nx + x + d, z = b || d ? 0.35 : 1; u += z * s[2 * i]; v += z * s[2 * i + 1]; n += z * c[i]; } g[2 * (y * nx + x)] = u / n; g[2 * (y * nx + x) + 1] = v / n; } }
  const field = (x, y) => { const X = Math.max(0, Math.min(nx - 1.001, x / ow - 0.5)), Y = Math.max(0, Math.min(ny - 1.001, y / oh - 0.5)), i = X | 0, j = Y | 0, u = X - i, v = Y - j, o = 2 * (j * nx + i), p = o + 2 * nx, mix = (k) => (g[o + k] * (1 - u) + g[o + 2 + k] * u) * (1 - v) + (g[p + k] * (1 - u) + g[p + 2 + k] * u) * v, dx = mix(0), dy = mix(1); return [m[0] * dx + m[1] * dy, m[3] * dx + m[4] * dy]; };
  w = warp(B.lv[0], m, W, H, 1, field);
  const wa = wide(a, W, H), wb = wide(w, W, H), S = W + 1, sum = [new Float64Array(S * (H + 1)), new Float64Array(S * (H + 1))]; for (let y = 0; y < H; y++) { let r = 0, t = 0; for (let x = 0; x < W; x++) { const i = y * W + x; r += Math.max(0, a[i] - wb[i] - 40); t += Math.max(0, w[i] - wa[i] - 40); const o = (y + 1) * S + x + 1; sum[0][o] = sum[0][o - S] + r; sum[1][o] = sum[1][o - S] + t; } }
  const Z = 12, box = (o, x, y, X, Y) => { x = Math.max(0, x); y = Math.max(0, y); X = Math.min(W, X); Y = Math.min(H, Y); return X > x && Y > y ? (o[Y * S + X] - o[y * S + X] - o[Y * S + x] + o[y * S + x]) / 255 : 0; };
  const inkSum = new Float64Array(S * (H + 1)); for (let y = 0; y < H; y++) { let r = 0; for (let x = 0; x < W; x++) { const v = a[y * W + x] + w[y * W + x]; r += v > 70 ? v : 0; inkSum[(y + 1) * S + x + 1] = inkSum[y * S + x + 1] + r; } }
  // A speck of dust that lies alone on the paper is no difference. One beside a letter could be a dot, so it counts.
  const dust = (x, y) => { const on = box(inkSum, x - 6, y - 6, x + Z + 6, y + Z + 6); return on < 45 && box(inkSum, x - 24, y - 24, x + Z + 24, y + Z + 24) - on < 1; };
  const hot = []; for (let y = 0; y + Z <= H; y += 4) for (let x = 0; x + Z <= W; x += 4) for (let k = 0; k < 2; k++) { const v = box(sum[k], x, y, x + Z, y + Z); if (v > 0.6 && !dust(x, y)) hot.push([v, x, y, k]); }
  hot.sort((x, y) => y[0] - x[0]); const [worst, X, Y, side] = hot[0] || [0, 0, 0, 0], ink = box(inkSum, 0, 0, W, H) / 2, alone = (box(sum[0], 0, 0, W, H) + box(sum[1], 0, 0, W, H)) / 2, frames = []; for (const h of hot) { if (h[0] < Math.max(1, worst * 0.25)) break; const f = frames.find((f) => h[1] < f[2] + 40 && h[1] + Z > f[0] - 40 && h[2] < f[3] + 26 && h[2] + Z > f[1] - 26); if (f) { f[0] = Math.min(f[0], h[1]); f[1] = Math.min(f[1], h[2]); f[2] = Math.max(f[2], h[1] + Z); f[3] = Math.max(f[3], h[2] + Z); } else if (frames.length < 6) frames.push([h[1], h[2], h[1] + Z, h[2] + Z]); }
  const top = []; for (const h of hot) if (!top.some((t) => Math.hypot(t[1] - h[1], t[2] - h[2]) < 40) && top.push(h) > 5) break;
  return { ok: err < 2.5, top: top.map((t) => t[0]), hot: hot.map(([v, x, y]) => [v, x / W, y / H]), z: [Z / W, Z / H], like: near.last, worst, side, m: [m[0] * W / B.W, m[1] * H / B.W, m[2] / B.W, m[3] * W / B.H, m[4] * H / B.H, m[5] / B.H], other: alone / (ink || 1), frames: frames.map(([x, y, q, r]) => [(x - 5) / W, (y - 5) / H, (q - x + 10) / W, (r - y + 10) / H]) };
}

/* ---------- What a page says ---------- */
const say = (l) => l.map((x) => x.s).join(" ").normalize("NFKC").replace(/\s+/g, " ").trim();
/** Words with their places, in parts of the page: [{s, x, y, w, h}] */
function wordsOf(its, W, H) { return its.flatMap((t) => { const s = t.s.normalize("NFKC"), n = s.length || 1; return [...s.matchAll(/\S+/g)].map((m) => { const up = Math.abs(t.ang || 0) > 45, a = isRtl(s) ? 1 - (m.index + m[0].length) / n : m.index / n, w = (t.w * m[0].length) / n; return up ? { s: m[0] } : { s: m[0], x: (t.x + t.w * a) / W, y: (t.y - t.size * 0.85) / H, w: w / W, h: (t.size * 1.1) / H }; }); }); }
/** The places where two lists of words part: [[words of a, words of b]] */
function parted(a, b) {
  let i = 0; while (i < a.length && i < b.length && a[i].s === b[i].s) i++; let x = a.length, y = b.length; while (x > i && y > i && a[x - 1].s === b[y - 1].s) x--, y--;
  const p = a.slice(i, x), q = b.slice(i, y); if (!p.length || !q.length || p.length * q.length > 1e6) return [[p, q]]; const n = p.length, m = q.length, T = new Uint16Array((n + 1) * (m + 1)), M = m + 1;
  for (let u = n - 1; u >= 0; u--) for (let v = m - 1; v >= 0; v--) T[u * M + v] = p[u].s === q[v].s ? T[(u + 1) * M + v + 1] + 1 : Math.max(T[(u + 1) * M + v], T[u * M + v + 1]);
  const res = []; let u = 0, v = 0, c = null; while (u < n || v < m) { if (u < n && v < m && p[u].s === q[v].s) { u++; v++; c = null; continue; } if (!c) res.push((c = [[], []])); if (v >= m || (u < n && T[(u + 1) * M + v] >= T[u * M + v + 1])) c[0].push(p[u++]); else c[1].push(q[v++]); } return res;
}
const around = (l) => { l = l.filter((w) => w.w); if (!l.length) return null; const f = l[0], g = l.filter((w) => Math.abs(w.y - f.y) < f.h), x = Math.min(...g.map((w) => w.x)), y = Math.min(...g.map((w) => w.y)); return [x - 0.004, y - 0.003, Math.max(...g.map((w) => w.x + w.w)) - x + 0.008, Math.max(...g.map((w) => w.y + w.h)) - y + 0.006]; };
/** How much of the words two pages share, 0 to 1. a, b: sorted numbers */
const shared = (a, b) => { let i = 0, j = 0, n = 0; while (i < a.length && j < b.length) if (a[i] === b[j]) { n++; i++; j++; } else if (a[i] < b[j]) i++; else j++; return (2 * n) / (a.length + b.length || 1); };

/* ---------- The same content in the file ---------- */
const SKIP = new Set(["P", "Parent", "StructParent", "StructParents", "Metadata", "PieceInfo", "LastModified", "Dest", "A", "AA", "NM", "M", "Popup", "IRT", "Tabs", "B", "Annots", "Length", "Thumb", "ID", "Kids"]);
/** In these lists the keys are names that the maker of the file chose, so none is passed over. N, D and R: the looks of a box. */
const NAMED = new Set(["XObject", "Font", "ExtGState", "ColorSpace", "Pattern", "Shading", "Properties", "CharProcs", "N", "D", "R"]);
/** A sign for each page that is only equal when all it shows is equal, byte for byte. */
async function exact(bytes, say) {
  const P = await L.lib(), doc = await openLib(bytes), C = doc.context, memo = new Map(), hex = async (u) => { const h = new Uint8Array(await crypto.subtle.digest("SHA-256", u)); return btoa(String.fromCharCode(...h)); }, enc = new TextEncoder();
  const of = async (o, deep = 0, free = false) => {
    if (o instanceof P.PDFRef) { if (memo.has(o.tag)) return memo.get(o.tag); memo.set(o.tag, "round"); const v = await hex(enc.encode(await of(C.lookup(o), deep + 1, free))); memo.set(o.tag, v); return v; } if (deep > 60) return "deep" + Math.random();
    if (o instanceof P.PDFStream) { const u = o.contents || o.getContents?.(); return "S" + (await of(o.dict, deep + 1)) + (u ? await hex(u) : Math.random()); }
    if (o instanceof P.PDFDict) { const l = []; for (const [k, v] of o.entries()) { const n = k.decodeText(); if (free || !SKIP.has(n)) l.push(n + "=" + (await of(v, deep + 1, !free && NAMED.has(n)))); } return "<" + l.sort().join(";") + ">"; }
    if (o instanceof P.PDFArray) { const l = []; for (const v of o.asArray()) l.push(await of(v, deep + 1)); return "[" + l.join(",") + "]"; } return String(o);
  };
  const res = []; for (const [i, p] of doc.getPages().entries()) { const n = p.node, N = P.PDFName.of, an = n.Annots?.()?.asArray() || [], l = []; for (const a of an) { const d = C.lookup(a); if (d instanceof P.PDFDict) { const f = d.lookupMaybe?.(N("Parent"), P.PDFDict); l.push((await of(d)) + (f?.has(N("V")) ? await of(f.get(N("V"))) : "")); } } const c = n.get(N("Contents")), box = p.getCropBox(), m = p.getMediaBox(); res.push(await hex(enc.encode([c ? await of(c) : "", await of(n.Resources() || P.PDFNull), JSON.stringify([box, m, p.getRotation().angle]), l.join("|")].join("\n")))); if (i % 10 === 9) { say?.(i); await tick(); } } return res;
}
/** Same picture to the dot? And if not, is a colour another one? */
function dots(a, b) {
  if (Math.abs(a.width - b.width) > 1 || Math.abs(a.height - b.height) > 1) return { same: false, far: 0 }; const W = Math.min(a.width, b.width), H = Math.min(a.height, b.height), p = a.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data, q = b.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data; let n = 0; for (let i = 0; i < p.length; i++) if (p[i] !== q[i]) { n = 1; break; } if (!n && a.width === b.width && a.height === b.height) return { same: true, far: 0 };
  // Fields of 12 dots, so that sharp edges a hair apart do not count
  const Z = 12, gray = (d) => { for (let i = 0; i < d.length; i += 40) if (Math.max(d[i], d[i + 1], d[i + 2]) - Math.min(d[i], d[i + 1], d[i + 2]) > 14) return false; return true; }, oneGray = gray(p) !== gray(q); let far = 0; const all = []; for (let y = 0; y + Z <= H; y += Z) for (let x = 0; x + Z <= W; x += Z) { const s = [0, 0, 0, 0, 0, 0]; for (let j = 0; j < Z; j++) for (let i = 0; i < Z; i++) { const o = ((y + j) * W + x + i) * 4; for (let k = 0; k < 3; k++) { s[k] += p[o + k]; s[k + 3] += q[o + k]; } } const d = Math.max(...[0, 1, 2].map((k) => Math.abs(s[k] - s[k + 3]))) / (Z * Z); if (d > 6) all.push([d, x, y, x + Z, y + Z]); if (d > far) far = d; }
  // Fields near each other make one frame
  const at = []; for (const [d, x, y, X, Y] of all) { if (d < far * 0.15) continue; const f = at.filter((q) => x < q[2] + 40 && X > q[0] - 40 && y < q[3] + 30 && Y > q[1] - 30), n = [x, y, X, Y]; for (const q of f) { n[0] = Math.min(n[0], q[0]); n[1] = Math.min(n[1], q[1]); n[2] = Math.max(n[2], q[2]); n[3] = Math.max(n[3], q[3]); at.splice(at.indexOf(q), 1); } at.push(n); }
  return { same: false, far: oneGray ? 0 : far, at: at.slice(0, 12).map(([x, y, X, Y]) => [x / W, y / H, (X - x) / W, (Y - y) / H]) };
}
/** Everything about the pages of one file: [{words, text, bag, notes, signed, blank, sign, hash, scan, w, h}] */
export async function facts(f, src, say) {
  await src.ready; const res = []; let hash = [];
  for (let i = 0; i < src.n; i++) {
    say((i / src.n) * 0.85, `Looking at page ${i + 1} of ${src.n}`); const pg = await src.page(i), o = { i, words: [], text: "", notes: 0, signed: 0, blank: false, sign: null, big: false };
    try {
      const t = await items(pg); o.w = t.w; o.h = t.h; o.words = wordsOf(t.items, t.w, t.h); o.text = o.words.map((w) => w.s).join(" "); const c4 = [0, 0, 0, 0]; for (const x of t.items) c4[((Math.round((x.ang || 0) / 90) % 4) + 4) % 4] += x.s.length; o.ang = c4.indexOf(Math.max(...c4)); const an = await pg.getAnnotations().catch(() => []), more = [];
      for (const a of an) { if (a.subtype === "Widget") { if (a.fieldType === "Sig") o.signed += a.fieldValue || a.hasAppearance ? 1 : 0; else more.push(JSON.stringify(a.fieldValue ?? "")); } else if (a.subtype !== "Link" && a.subtype !== "Popup") { o.notes++; more.push(a.subtype + (a.contentsObj?.str || "") + (a.rect || []).map(Math.round)); } } o.more = more.join("|") + "#" + o.signed;
      const { OPS: O } = await L.js(), ol = await pg.getOperatorList(); let pic = 0, inkOps = 0; for (const [k, x] of ol.fnArray.entries()) { if (x === O.paintImageXObject || x === O.paintInlineImageXObject || x === O.paintImageMaskXObject) { const a = ol.argsArray[k]; pic = Math.max(pic, (a[1] || a[0]?.width || 0) * (a[2] || a[0]?.height || 0)); } if (x === O.constructPath || x === O.shadingFill) inkOps++; } o.big = pic > 4e5; o.bare = !pic && !inkOps && !o.text && !o.notes && !o.signed;
      if (o.bare) o.blank = true; else if (o.text.length < 40 || o.big) { const c = await render(pg, { height: t.h >= t.w ? 700 : undefined, width: t.h >= t.w ? undefined : 700 }); o.see = true; if (!o.text && !o.notes && !o.signed && isBlank(c, "normal")) o.blank = true; else { o.sign = signOf(c); o.small = small(c); if (o.sign.empty && !o.text) o.blank = true; } c.width = c.height = 0; }
    } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); o.odd = true; } pg.cleanup(); res.push(o); if (i % 6 === 5) await tick();
  }
  say(0.88, "Comparing the files byte by byte"); try { hash = await exact(f.bytes); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); } res.forEach((o, i) => { o.hash = hash[i] || null; o.bag = Uint32Array.from(o.text.split(" ").filter(Boolean).map((w) => { let h = 2166136261; for (let k = 0; k < w.length; k++) h = Math.imul(h ^ w.charCodeAt(k), 16777619); return h >>> 0; })).sort(); }); return res;
}

/* ---------- Comparing all pages ---------- */
const DIGIT = /\p{Nd}/u;
/** pages: facts with .src. -> {same: Map("i,j" -> 1 | 2), near: [{i, j, ...}], looked} */
export async function compare(pages, say) {
  const n = pages.length, up = pages.map((_, i) => i), root = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, join = (i, j) => { const a = root(i), b = root(j); up[Math.max(a, b)] = Math.min(a, b); }, kind = new Map(), near = [], live = pages.map((p, i) => (p.blank || p.odd ? -1 : i)).filter((i) => i >= 0), turn = new Map(), how = new Map();
  const link = (i, j, k, x) => { join(i, j); kind.set(j, Math.max(kind.get(j) || 0, k)); if (x) how.set(i + "," + j, x); };
  const by = new Map(); for (const i of live) { const h = pages[i].hash; if (!h) continue; if (by.has(h)) link(by.get(h), i, 1); else by.set(h, i); }
  const signs = async (l) => { for (const i of l) if (!pages[i].sign) { const p = pages[i], pg = await p.src.page(p.i), c = await render(pg, { scale: 700 / Math.max(p.w, p.h) }); p.sign = signOf(c); c.width = c.height = 0; pg.cleanup(); } };
  /** Which of two scans stands upright: more letters rise above the line than hang below it. */
  const right = async (i) => { const p = pages[i], pg = await p.src.page(p.i), c = await render(pg, { scale: 1500 / Math.max(p.w, p.h) }), D = shade(c); pg.cleanup(); c.width = c.height = 0; if (axis(pieces(D, 0.25)).side > 0.5) return -99; const h = upSide(pieces(D, 0.5), false); return Math.abs(h.bar) > Math.abs(h.abc) ? h.bar : h.abc; };
  const plates = new Map(), plateOf = async (i) => { if (plates.has(i)) { const x = plates.get(i); plates.delete(i); plates.set(i, x); return x; } const pg = await pages[i].src.page(pages[i].i), { c, own } = await closeUp(pg), x = plate(c); c.width = c.height = 0; pg.cleanup(); x.own = own; if (own >= LONG) x.sure = true; plates.set(i, x); if (plates.size > 8) plates.delete(plates.keys().next().value); return x; };
  /** One page over the other. -> kind 2, 3 or 0 and why */
  const look = async (i, j, q, flat0) => {
    const A = await plateOf(i), B = await plateOf(j); await tick(); const r = overlay(A, B, flat0 ? null : pages[i].sign, flat0 ? null : pages[j].sign, q); await tick(); if (!r.ok) return { k: 0 };
    const C = q % 2 ? A : B, low = Math.min(A.small[1], C.small[1]), mid = Math.min(A.small[2], C.small[2]), words = pages[i].text && pages[j].text && !pages[i].big && !pages[j].big, tiny = !words && ((mid && low < 15 && mid < 18) || Math.min(A.own, B.own) < 1400 || A.faint || B.faint), T = low < 15 ? 1.9 : low < 17 ? 2.6 : r.top[2] > r.worst * 0.5 ? 4.2 : 3.5; // many places alike: one scan is only less sharp
    if (r.worst < T && !tiny) return { k: 2, m: r.m, q }; if (r.other > 0.12 || r.like < 0.75) return { k: 0 }; return { k: 3, m: r.m, q, frames: r.worst < T ? [] : r.frames, tiny: r.worst < T, side: r.side };
  };
  // Pages with words: first those with all words the same
  const reps = () => live.filter((i) => root(i) === i), word = (i) => pages[i].text.length >= 40 && !pages[i].big, T = new Map(); let step = 0;
  for (const i of reps().filter(word)) { const k = pages[i].text; if (!T.has(k)) T.set(k, []); T.get(k).push(i); }
  const sets = [...T.values()].filter((l) => l.length > 1), all = sets.reduce((a, l) => a + l.length - 1, 0);
  for (const l of sets) { const seen = [l[0]]; for (const j of l.slice(1)) {
    say(0.05 + (0.35 * step++) / all, `Comparing, ${step} of ${all} pages with the same words`); let hit = 0, bad = null;
    for (const i of seen.slice(0, 4)) {
      if (pages[i].more !== pages[j].more) { bad ||= { i, j, more: true }; continue; }
      const draw = async (p) => { const pg = await p.src.page(p.i), c = await render(pg, { scale: 1.6 }); pg.cleanup(); return c; }, a = await draw(pages[i]), b = await draw(pages[j]), d = dots(a, b), q = (pages[j].ang - pages[i].ang + 4) % 4; a.width = a.height = b.width = b.height = 0; await tick(); if (q) await signs([i, j]); if (d.same) { link(i, j, 1); hit = 1; break; }
      if (d.far > 14 && !q) { bad ||= { i, j, frames: d.at || [], look: true }; } else { const r = await look(i, j, q, !q); if (r.k === 2) { link(i, j, 2, r); if (q) turn.set(j, pages[i].ang && !pages[j].ang); hit = 1; break; } bad ||= { i, j, frames: r.frames || [], look: true, m: r.m }; }
    } if (!hit) { seen.push(j); if (bad) near.push(bad); } } }
  // Then those with nearly all
  const w = reps().filter(word); for (let y = 0; y < w.length; y++) { const j = w[y], b = pages[j].bag, b2 = pages[j].words; let best = null; for (let x = 0; x < y; x++) { const i = w[x], a = pages[i].bag; if (pages[i].text === pages[j].text || a.length > b.length * 1.4 || b.length > a.length * 1.4) continue; const s = shared(a, b); if (s > 0.84 && (!best || s > best[1])) best = [i, s]; } if (best) { const a = pages[best[0]].words, d = parted(a, b2), out = d.reduce((n, [p, q]) => n + p.length + q.length, 0); if (out < (a.length + b2.length) * 0.2) near.push({ i: best[0], j, diff: d }); } if (y % 20 === 19) await tick(); }
  // Scans and pictures: the short sign first, then one over the other
  const eyes = new Set(reps().filter((i) => pages[i].sign && !pages[i].sign.empty)), al = await alike(pages.map((p, i) => (eyes.has(i) ? p.sign : null))), todo = [...al].filter(([, l]) => l.length); step = 0;
  for (const [j, l] of todo) {
    say(0.42 + (0.57 * step++) / todo.length, `Laying pages over each other, ${step} of ${todo.length}`); let bad = null;
    const best = []; for (const [i, q] of l) { if (word(i) && word(j)) continue; const v = rough(pages[i].small, pages[j].small, pages[i].sign, pages[j].sign, q); if (v > 0.875) best.push([i, q, v]); if (v > 0.93) break; }
    for (const [i, q] of best.sort((x, y) => y[2] - x[2]).slice(0, 3)) {
      const a = pages[i], b = pages[j]; if (root(i) === root(j)) break; const r = await look(i, j, q); if (!r.k) continue;
      // Words that were read from both pictures: another digit is a doubt
      if (r.k === 2 && a.text && b.text) { const d = parted(a.words, b.words).filter((x) => x.some((s) => s.some((v) => DIGIT.test(v.s)))); if (d.length) { bad ||= { i, j, diff: d, m: r.m, q }; continue; } } if (r.k === 2 && a.more !== b.more) { bad ||= { i, j, more: true, m: r.m, q }; continue; }
      if (r.k === 2) { link(i, j, 2, r); if (q) { const a = await right(i), b = await right(j); turn.set(j, b > a + 2 || (a < 0 && b > 0)); } bad = null; break; } bad ||= { i, j, frames: r.frames, tiny: r.tiny, look: true, m: r.m, q };
    } if (bad && root(bad.i) !== root(bad.j)) near.push(bad);
  }
  return { root: pages.map((_, i) => root(i)), kind, near: near.filter((x, k) => root(x.i) !== root(x.j) && near.findIndex((y) => y.j === x.j) === k), how, turn, looked: live.length };
}
/** Pages with the same sign as rows, as pairs, or as one page that comes again and again. ends: where a file begins. */
export function sort(pages, { root, kind }, starts) {
  const n = pages.length, cls = pages.map((p, i) => (p.blank ? "b" : p.odd ? "o" + i : root[i])), res = [], gone = new Set(), k2 = (i, j) => Math.max(kind.get(i) || 1, kind.get(j) || 1), size = new Map(); cls.forEach((c) => size.set(c, (size.get(c) || 0) + 1)); const cand = [];
  if (size.size < n) for (let d = 1; d < n; d++) { let a = -1; const end = (e) => { if (a < 0) return; let s = a, z = e; a = -1; while (s < z && cls[s] === "b") s++; while (z > s && cls[z - 1] === "b") z--; for (let q = s; q < z; q += d) { const m = Math.min(d, z - q); if (m > 1 && new Set(cls.slice(q, q + m).filter((c) => c !== "b")).size > 1) cand.push([q, d, m]); } }; for (let i = 0; i + d < n; i++) { if (a >= 0 && (starts.has(i) || starts.has(i + d))) end(i); if (cls[i] === cls[i + d]) { if (a < 0) a = i; } else end(i); } end(n - d); }
  for (const [a, d, m] of cand.sort((x, y) => y[2] - x[2] || x[0] - y[0] || x[1] - y[1])) { const go = Array.from({ length: m }, (_, i) => a + d + i); if (go.some((j) => gone.has(j)) || go.some((_, i) => gone.has(a + i))) continue; const l = go.map((j, i) => ({ keep: a + i, go: j })), real = l.filter((x) => cls[x.go] !== "b"); res.push({ type: "row", list: l, kind: Math.max(...real.map((x) => k2(x.keep, x.go))) }); go.forEach((j) => gone.add(j)); }
  const m = new Map(); cls.forEach((c, i) => { if (typeof c === "number" && !gone.has(i)) (m.get(c) || m.set(c, []).get(c)).push(i); });
  for (const l of m.values()) { if (l.length < 2) continue; const often = l.length > 2 && l.every((x, i) => !i || x - l[i - 1] > 1); res.push({ type: l.length > 2 ? "many" : "pair", often, list: l.slice(1).map((j) => ({ keep: l[0], go: j })), kind: Math.max(...l.map((x) => kind.get(x) || 1)) }); }
  return res.sort((x, y) => x.list[0].go - y.list[0].go);
}

/* ---------- The page ---------- */
const and = (l) => (l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " and " + l.at(-1)), span = (l) => { const r = []; for (const x of [...l].sort((a, b) => a - b)) { const q = r.at(-1); if (q && q[1] === x - 1) q[1] = x; else r.push([x, x]); } return and(r.map(([a, b]) => (a === b ? a : b === a + 1 ? `${a}, ${b}` : `${a} to ${b}`)).flatMap((t) => String(t).split(", "))); };
const dpr = () => Math.min(2, devicePixelRatio || 1);
function mount(root) {
  let files = [], pages = [], found = [], near = [], looked = 0, job = 0, quiet = 0, open = false, ticked = new Set(), stages = [];
  const m = meter({ stop: true }), m2 = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), listBox = el("ul.twn-files", { hidden: true }), head = el("h2", { tabIndex: -1 }, "What was found"), sayBox = el("div", { role: "status" }), cards = el("div"), calm = el("div"), nearBox = el("div"), saveB = el("button.btn", { type: "button", onclick: save });
  const dz = dropzone({ multi: true, label: "Choose a PDF, or several", onfiles: add }), step = el("section.step.twn-res", { hidden: true }, head, sayBox, cards, calm, nearBox), run = el("section.step.run", { hidden: true }, el("p.acts", {}, saveB), m2.box); dz.others = () => files.map((f) => f.f.file);
  root.append(el("div.plate.work.twn", {}, el("section.step", {}, el("h2", {}, "Your files"), dz.box, listBox, m.box), step, run), res);

  /* ---------- Files ---------- */
  function add(l) { for (const f of l) files.push({ f, src: papers(new Blob([f.bytes], { type: "application/pdf" })), facts: null }); go(); }
  function drop(x) { x.src.close(); files = files.filter((y) => y !== x); if (files.length) return go(); job++; wipe(); listBox.hidden = step.hidden = run.hidden = res.hidden = true; busy(false); dz.box.querySelector(".btn").focus(); }
  const names = () => { listBox.hidden = !files.length; listBox.replaceChildren(...files.map((x) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, x.f.name), x.facts && el("small", {}, plural(x.facts.length, "page"))), el("button.btn.ghost", { type: "button", "aria-label": "Take " + x.f.name + " out of the list", onclick: () => drop(x) }, "Remove")))); };
  async function go() {
    const me = ++job; res.hidden = step.hidden = run.hidden = true; wipe(); names(); busy(true); try {
      for (const [k, x] of files.entries()) if (!x.facts) { const l = await facts(x.f, x.src, (p, t) => m.set(((k + p) / files.length) * 0.5, files.length > 1 ? `${x.f.name}: ${t}` : t)); if (me !== job) { if (!files.length) m.done(); return; } x.facts = l; names(); }
      pages = files.flatMap((x) => x.facts.map((p) => ({ ...p, file: x, src: x.src }))); const starts = new Set(); let n = 0; for (const x of files) { starts.add(n); n += x.facts.length; }
      const r = await compare(pages, (p, t) => m.set(0.5 + p * 0.5, t)); if (me !== job) return; found = sort(pages, r, starts); looked = r.looked; near = r.near; ticked = new Set(); open = false;
      const info = (x, f) => { x.how = r.how.get(x.keep + "," + x.go) || null; const a = pages[x.keep], b = pages[x.go], turned = r.turn.get(x.go); if (f && f.list.length === 1 && (b.signed > a.signed || b.notes > a.notes || turned)) { [x.keep, x.go] = [x.go, x.keep]; x.how = null; } x.turned = r.turn.has(x.go) || r.turn.has(x.keep); };
      for (const f of found) { for (const x of f.list) info(x, f); if (f.kind === 1 && !f.often) for (const x of f.list) ticked.add(x.go); }
      near = near.map((x) => { const y = { type: "near", list: [{ keep: x.i, go: x.j }], kind: 3, why: x }, a = pages[x.i], b = pages[x.j]; if (b.signed > a.signed || (b.signed === a.signed && b.notes > a.notes)) flip(y); return y; }); m.done(); draw(); head.focus({ preventScroll: true }); step.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
    } catch (e) { if (me !== job) { if (!files.length) m.done(); return; } await m.fail(e, undefined, { say: "Stopped. The pages were not all compared, so there is no answer yet.", acts: [el("button.btn", { type: "button", onclick: go }, "Compare the pages again")] }); }
  }
  /** The other one of the two is the one that can go. */
  function flip(f) { const x = f.list[0]; [x.keep, x.go] = [x.go, x.keep]; x.how = null; if (f.why) { const w = f.why; if (w.diff) w.diff = w.diff.map(([a, b]) => [b, a]); w.back = !w.back; } }

  /* ---------- What is shown ---------- */
  const many = () => files.length > 1, no = (i) => pages[i].i + 1, name = (i) => (many() ? `page ${no(i)} of “${pages[i].file.f.name}”` : `page ${no(i)}`), Name = (i) => name(i).replace("p", "P"), range = (l) => { const f = pages[l[0]].file, t = l.length > 1 ? `${no(l[0])} ${l.length > 2 ? "to" : "and"} ${no(l.at(-1))}` : no(l[0]); return `${t}${many() ? ` of “${f.f.name}”` : ""}`; };
  const wipe = () => { for (const s of stages) s.stop(); stages = []; };
  function draw() {
    wipe(); step.hidden = run.hidden = false; const all = found.flatMap((f) => f.list.filter((x) => !pages[x.go].blank)), sure = found.filter((f) => f.kind === 1 && !f.often).flatMap((f) => f.list).filter((x) => !pages[x.go].blank).length, rest = all.length - sure, blank = pages.filter((p) => p.blank).length, odd = pages.filter((p) => p.odd).length;
    const H = []; if (sure) H.push(`${plural(sure, "page")} ${sure === 1 ? "is" : "are"} there twice.`); if (rest && !sure && found.every((f) => f.often)) H.push(found.length > 1 ? `${found.length} pages come again and again.` : "One page comes again and again."); else if (rest) H.push(sure ? `${rest} more ${rest === 1 ? "looks" : "look"} like another one.` : `${plural(rest, "page")} ${rest === 1 ? "looks" : "look"} the same as another one.`); if (!all.length) H.push("No page is there twice.");
    sayBox.replaceChildren(el("p.twn-say" + (all.length ? "" : ".twn-ok"), {}, H.join(" ")), el("p", {}, `Compared: ${plural(looked, "page")}${many() ? ` in ${files.length} files` : ""}.${near.length ? ` ${plural(near.length, "page")} ${near.length === 1 ? "looks like another one but is" : "look alike but are"} not the same. ${near.length === 1 ? "It stays." : "They stay."}` : ""}`));
    let shown = 12; const show = (l, box, big) => { const more = () => { const k = l.slice(0, shown).map((f) => box.has(f) || box.set(f, card(f, big)).get(f)); return [...k, l.length > shown && el("p.acts", {}, el("button.btn.ghost", { type: "button", onclick: (e) => { const at = shown; shown += 20; host.replaceChildren(...more().filter(Boolean)); host.children[at]?.querySelector("h3")?.focus(); void e; } }, `Show ${Math.min(20, l.length - shown)} more`))]; }, host = el("div"); host.append(...more().filter(Boolean)); return host; };
    cards.replaceChildren(show(found, new Map())); const C = [];
    if (blank) C.push(el("p", {}, `${plural(blank, "empty page")} ${blank === 1 ? "was" : "were"} not compared, as all empty pages look the same. `, el("a", { href: document.documentElement.dataset.base + "remove-blank-pages/" }, "Remove blank pages"), " finds them.")); if (odd) C.push(el("p", {}, `${plural(odd, "page")} could not be read and ${odd === 1 ? "was" : "were"} not compared: ${span(pages.flatMap((p, i) => (p.odd ? [no(i)] : [])))}.`)); calm.replaceChildren(...C);
    const b = near.length > 0 && el("button.btn.ghost", { type: "button", "aria-expanded": "false", onclick: () => { open = !open; b.setAttribute("aria-expanded", String(open)); b.textContent = label(); host.replaceChildren(...(open ? [el("p", {}, "These are not twice. Something on them is different, and it is framed. They stay unless you take one out."), show(near, new Map())] : [])); } }), host = el("div"), label = () => (open ? "Hide the pages that are nearly the same" : `Show ${near.length} that ${near.length === 1 ? "is" : "are"} nearly the same`); if (b) b.textContent = label(); nearBox.replaceChildren(...(b ? [el("p.acts", {}, b), host] : [])); count();
  }
  const going = () => [...ticked].sort((a, b) => a - b);
  function count() { const n = ticked.size; run.hidden = !n; saveB.textContent = `Make a copy without ${plural(n, "page")}`; res.hidden = true; }
  /** Ticks or unticks. One of two always stays. */
  function set(l, on) {
    const keepOf = new Map([...found, ...near].flatMap((f) => f.list).filter((x) => ticked.has(x.go) || l.includes(x)).map((x) => [x.go, x.keep])); if (on) for (const x of l) { let k = x.keep, n = 0; while (n++ < 999 && k !== x.go && (ticked.has(k) || l.some((y) => y.go === k)) && keepOf.has(k)) k = keepOf.get(k); if (k === x.go || n > 999) { toast(`${Name(x.keep)} is taken out already. One of the two has to stay.`); return false; } }
    for (const x of l) if (on) ticked.add(x.go); else ticked.delete(x.go); count(); return true;
  }
  const quote = (l) => { const t = l.map((w) => w.s).join(" "); return t.length > 60 ? t.slice(0, 57) + "…" : t; };
  /** What is different, in words, and where: {text, a: frames on the one that stays, b: on the other} */
  function apart(f) {
    const w = f.why, x = f.list[0], a = pages[x.keep], b = pages[x.go]; if (!w) return null; const L = [], A = [], B = [];
    if (w.diff) { for (const [p, q] of w.diff) { const i = around(p), j = around(q); if (i) A.push(i); if (j) B.push(j); if (L.length < 3) L.push(p.length && q.length ? `${quote(p)} and ${quote(q)}` : `${quote(p.length ? p : q)}, only on ${name(p.length ? x.keep : x.go)}`); } const n = w.diff.length; return { text: `Different here: ${L.join("; ")}${n > 3 ? `, and ${n - 3} more ${n === 4 ? "place" : "places"}` : ""}.`, a: A, b: B }; }
    if (a.signed !== b.signed) return { text: `${Name(a.signed > b.signed ? x.keep : x.go)} is signed, the other one is not.`, a: [], b: [] }; if (a.notes !== b.notes) return { text: `${Name(a.notes > b.notes ? x.keep : x.go)} has notes on it${Math.min(a.notes, b.notes) ? " that the other one does not have" : ""}.`, a: [], b: [] }; if (w.more) return { text: "The notes or the filled boxes are different.", a: [], b: [] };
    if (w.tiny) return { text: "No difference was seen, but the print is too small or too pale to be sure.", a: [], b: [] }; const fr = w.frames || []; return { text: fr.length ? "Different in the frame." : "The two do not look the same.", a: fr, b: fr, over: true };
  }
  /** One finding: two pages, the button that changes one for the other in the same place, and the tick. */
  function card(f) {
    let at = 0; const row = f.list.length > 1 && f.type === "row", n = f.list.length, title = el("h3.twn-say", { tabIndex: -1 }), more = el("p"), A = stage(), B = stage(), capA = el("p.twn-cap"), capB = el("p.twn-cap"), swapT = el("button.btn.ghost", { type: "button", onclick: () => { A.other = !A.other; paint(); } }), pos = el("p.twn-pos", { role: "status" }), prev = el("button.btn.ghost", { type: "button", onclick: () => move(-1) }, "Previous"), next = el("button.btn.ghost", { type: "button", onclick: () => move(1) }, "Next");
    const x = () => f.list[at], tickAll = el("input", { type: "checkbox", onchange: () => { if (!set(f.list, tickAll.checked)) tickAll.checked = false; marks(); } }), tickOne = el("input", { type: "checkbox", onchange: () => { if (!set([x()], tickOne.checked)) tickOne.checked = false; marks(); } }), textAll = el("span"), textOne = el("span"), other = el("button.btn.ghost", { type: "button", onclick: () => { if (performance.now() < quiet) return; quiet = performance.now() + 700; const on = ticked.has(x().go); set([x()], false); flip(f); if (on) set([x()], true); A.other = false; paint(); marks(); } });
    const gap = el("p.twn-why"), one = n === 1, oneL = el("label.twn-tick", {}, tickOne, textOne), allL = el("label.twn-tick", { hidden: one }, tickAll, textAll);
    const marks = () => { tickOne.checked = ticked.has(x().go); const k = f.list.filter((y) => ticked.has(y.go)).length; tickAll.checked = k === n; tickAll.indeterminate = k > 0 && k < n; };
    function move(d) { at = Math.max(0, Math.min(n - 1, at + d)); A.other = false; paint(); marks(); if (document.activeElement?.disabled) (d > 0 ? prev : next).focus(); }
    function paint() {
      const { keep, go: g, how, turned } = x(), why = apart(f), warp = how?.m || (f.why?.m && !f.why.back ? f.why.m : null), q = how?.q || f.why?.q || 0;
      const keeps = f.list.map((y) => y.keep), goes = f.list.map((y) => y.go);
      title.textContent = f.type === "row" ? `Pages ${range(goes)} ${f.kind === 1 ? "are" : "look"} the same as ${range(keeps)}.` : f.often ? `${Name(keep)} comes ${n + 1} times, always after another page.` : n > 1 ? `${Name(keep)} is there ${n + 1} times.` : f.kind === 1 ? `${Name(g)} is the same as ${name(keep)}.` : f.kind === 2 ? `${Name(g)} looks the same as ${name(keep)}.` : `${Name(g)} is nearly the same as ${name(keep)}.`;
      more.textContent = f.often ? "Is it the back of each sheet? Then leave all as they are." : f.kind === 1 ? (n > 1 && !row ? "All are exactly the same. The first one stays." : "Exactly the same.") : f.kind === 2 ? "Have a look before you leave one out." : ""; more.hidden = !more.textContent; if (turned) more.textContent += " One of them is turned.";
      gap.textContent = why?.text || ""; gap.hidden = !why; pos.textContent = one ? "" : `Pair ${at + 1} of ${n}`; prev.disabled = !at; next.disabled = at === n - 1; textOne.textContent = `Leave out ${name(g)}`; textAll.textContent = `Leave out ${n > 2 ? `all ${n}` : "both"}: ${many() ? and(f.list.slice(0, 30).map((y) => name(y.go))) : "pages " + span(goes.map(no))}`; if (row) textAll.textContent = `Leave out ${n > 2 ? `all ${n}` : "both"}: pages ${range(goes)}`; other.textContent = `Keep ${name(g)} instead`;
      swapT.textContent = A.other ? `Back to ${name(keep)}` : "Change to the other"; swapT.setAttribute("aria-pressed", String(!!A.other)); capA.replaceChildren(el("b", {}, Name(A.other ? g : keep)), A.other ? ", the other one" : ", stays"); capB.replaceChildren(el("b", {}, Name(g)), ", can go");
      const ring = (other) => (why ? (other ? why.b : why.a) : []); A.show(A.other ? { i: g, on: keep, warp, q, rings: warp ? ring(false) : ring(true) } : { i: keep, rings: ring(false) }, A.other ? { i: keep, rings: ring(false) } : { i: g, on: keep, warp, q, rings: warp ? ring(false) : ring(true) }); B.show({ i: g, on: keep, warp, q, rings: warp ? ring(false) : ring(true) });
      const cells = [keep, g].map((i, k) => ({ src: pages[i].src, i: pages[i].i, key: "t" + i, say: Name(i), p: i, ring: (k ? (why?.over ? null : why?.b) : why?.over && f.why.back ? null : why?.a)?.[0] })); A.tap = () => large(cells, A.other ? 1 : 0, { head: (c) => Name(c.p), frame: (c) => c.ring, back: A.box }); B.tap = () => large(cells, 1, { head: (c) => Name(c.p), frame: (c) => c.ring, back: B.box }); A.box.setAttribute("aria-label", `${Name(A.other ? g : keep)}. See it large`); B.box.setAttribute("aria-label", `${Name(g)}. See it large`);
    }
    const node = el("article.twn-card", {}, title, more, gap, allL, !one && el("div.twn-step", {}, prev, pos, next), el("p.acts.twn-acts", {}, swapT, one && (f.kind > 1) && other), oneL, el("div.twn-two", {}, el("div", {}, capA, A.box), el("div.twn-b", {}, capB, B.box))); stages.push(A, B); paint(); marks(); return node;
  }
  /** A place for one page. The page after it is drawn too, so that the change is at once. */
  function stage() {
    let job = 0, want = null, then = null, near = false, w0 = 0; const kept = new Map(), me = { other: false, tap: null, box: el("button.twn-stage", { type: "button", onclick: () => me.tap?.() }) };
    const free = () => { for (const c of kept.values()) c.width = c.height = 0; kept.clear(); };
    const pic = async (o, w) => {
      const k = o.i + (o.warp ? "w" : ""); if (kept.has(k)) return kept.get(k); const p = pages[o.i]; let c = await p.src.pic(p.i, w, { stop: () => !near }); if (!c) return null;
      if (o.warp) { const a = pages[o.on], d = document.createElement("canvas"); d.width = w; d.height = Math.round((w * a.h) / a.w); const g = d.getContext("2d"), [A, C, E, B, D, F] = o.warp, W = d.width, H = d.height; g.fillStyle = "#fff"; g.fillRect(0, 0, W, H); if (o.q && c.width < w * 1.1) { const b = await p.src.pic(p.i, Math.round(w * 1.3), { stop: () => !near }); if (b) { c.width = c.height = 0; c = b; } }
        // The page is laid over the other one, turned and moved as it was compared.
        const m = new DOMMatrix([(A * c.width) / W, (B * c.height) / W, (C * c.width) / H, (D * c.height) / H, E * c.width, F * c.height]).inverse(); g.setTransform(m); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0); c.width = c.height = 0; c = d; }
      if (kept.size > 1) { const [x, y] = kept.entries().next().value; y.width = y.height = 0; kept.delete(x); } kept.set(k, c); return c;
    };
    async function draw() {
      if (!near || !want) return; const my = ++job, w = Math.round(me.box.clientWidth * dpr()); if (!w) return; if (Math.abs(w - w0) > 40) { free(); w0 = w; } const r = pages[want.on ?? want.i]; me.box.style.setProperty("--r", (r.w / r.h).toFixed(4));
      try { const c = await pic(want, w); if (my !== job || !c) return; me.box.replaceChildren(c, ...(want.rings || []).filter(Boolean).slice(0, 12).map(([x, y, a, b]) => el("u.stp-ring", { "aria-hidden": "true", style: { left: x * 100 + "%", top: y * 100 + "%", width: a * 100 + "%", height: b * 100 + "%" } }))); if (then) { const o = then; then = null; await pic(o, w); } } catch (e) { if (my === job) me.box.replaceChildren(el("span", {}, "This page could not be shown.")); console.warn(e?.message || e); }
    }
    const eye = new IntersectionObserver((l) => { near = l.at(-1).isIntersecting; if (near) draw(); else { job++; me.box.replaceChildren(); free(); } }, { rootMargin: "400px" }); eye.observe(me.box);
    me.show = (o, p) => { want = o; then = p; draw(); }; me.stop = () => { eye.disconnect(); near = false; job++; free(); }; return me;
  }

  /* ---------- Save ---------- */
  /** Links and bookmarks that lead to a page that goes lead to its twin. */
  async function lead(doc, to) {
    const P = await L.lib(), all = doc.getPages(), m = new Map([...to].map(([a, b]) => [all[a].ref.tag, all[b].ref])), go = (o, deep) => { if (deep > 40) return; if (o instanceof P.PDFArray) { const f = o.size() > 1 && o.get(0); if (f instanceof P.PDFRef && m.has(f.tag) && o.get(1) instanceof P.PDFName) o.set(0, m.get(f.tag)); for (const v of o.asArray()) if (!(v instanceof P.PDFRef)) go(v, deep + 1); } else if (o instanceof P.PDFDict) for (const [, v] of o.entries()) if (!(v instanceof P.PDFRef)) go(v, deep + 1); }; for (const [, o] of doc.context.enumerateIndirectObjects()) go(o, 0);
  }
  async function save() {
    if (saveB.disabled) return; saveB.disabled = true; res.hidden = true; try {
      const gone = going(), P = await L.lib(), outs = [], notes = [], keepOf = new Map([...found, ...near].flatMap((f) => f.list).filter((x) => ticked.has(x.go)).map((x) => [x.go, x.keep])), last = (i) => { let n = 0; while (ticked.has(i) && keepOf.has(i) && n++ < 999) i = keepOf.get(i); return i; }, left = await P.PDFDocument.create({ updateMetadata: false }); let base = 0;
      for (const [k, x] of files.entries()) {
        const n = x.facts.length, mine = gone.filter((i) => i >= base && i < base + n), stay = Array.from({ length: n }, (_, i) => i).filter((i) => !ticked.has(base + i)); m2.set(0.05 + (0.9 * k) / files.length, files.length > 1 ? `Writing ${x.f.name}` : "Writing the file"); await tick(); const b = base; base += n; if (!mine.length) continue;
        const doc = await openLib(x.f.bytes); for (const p of await carry(left, doc, mine.map((i) => i - b))) left.addPage(p); const which = many() ? `“${x.f.name}”: ` : "";
        if (!stay.length) { notes.push(`${which}all its pages are in the other files, so there is no new file for it.`); continue; } const to = new Map(); for (const i of mine) { const t = last(i); if (t >= b && t < b + n) to.set(i - b, t - b); } await lead(doc, to); keepPages(doc, stay); outs.push(out(stem(x.f.name) + "-without-copies.pdf", await savePdf(doc))); notes.push(`${which}${which ? "left out" : "Left out"}: ${span(mine.map((i) => i - b + 1))}. ${plural(stay.length, "page")} ${stay.length === 1 ? "stays" : "stay"}.`); await tick();
      }
      m2.set(0.97, "Keeping the pages that were left out"); const spare = out("left-out-pages.pdf", await savePdf(left)); m2.done(); const btn = el("button.btn.ghost", { type: "button", onclick: () => { const u = URL.createObjectURL(spare.blob), a = el("a", { href: u, download: spare.name }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 6e4); } }, `Save the ${plural(gone.length, "page")} that ${gone.length === 1 ? "was" : "were"} left out`);
      results(res, outs.length ? outs : [spare], { did: "Took out pages that were there twice", note: notes.join(" ") + " Your own file is not changed.", html: outs.length ? el("p.acts", {}, btn) : null });
    } catch (e) { await m2.fail(e, false, { say: "Stopped. Nothing was saved." }); } finally { saveB.disabled = false; }
  }
  addEventListener("pagehide", (e) => { if (!e.persisted) { wipe(); for (const x of files) x.src.close(); } });
  return { take: dz.take };
}
export default { "repeated-pages": { mount } };
