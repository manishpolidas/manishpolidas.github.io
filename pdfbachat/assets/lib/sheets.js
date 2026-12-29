// Several papers in one photo, such as six bills on a table: finds each one and gives it its own four corners.
// The first part only measures. It is made to doubt: a single sheet with boxes on it must never be taken for several.
// scan.js straightens, cleans and saves.
import { el } from "./core.js";
const { min, max, abs, round, floor, hypot, sqrt, atan2, PI } = Math, lim = (v, a = 0, b = 1) => min(b, max(a, v)), mid = (l) => { const s = [...l].sort((a, b) => a - b); return s[s.length >> 1] ?? 0; };
const LOOK = 520, FINE = 1200, avg = (l) => l.reduce((s, v) => s + v, 0) / (l.length || 1);
export const MOST = 20;

/* ---------- Shapes ---------- */
const area = (p) => abs(p.reduce((s, a, i) => { const b = p[(i + 1) % p.length]; return s + a[0] * b[1] - b[0] * a[1]; }, 0)) / 2;
const long = (a, b) => hypot(a[0] - b[0], a[1] - b[1]);
const hull = (p) => { p = [...p].sort((a, b) => a[0] - b[0] || a[1] - b[1]); const half = (l) => { const r = []; for (const q of l) { while (r.length > 1) { const a = r[r.length - 2], b = r[r.length - 1]; if ((b[0] - a[0]) * (q[1] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]) <= 0) r.pop(); else break; } r.push(q); } r.pop(); return r; }; return [...half(p), ...half(p.reverse())]; };
/** Where the lines through a-b and c-d meet. */
const meet = (a, b, c, d) => { const r = [b[0] - a[0], b[1] - a[1]], s = [d[0] - c[0], d[1] - c[1]], q = r[0] * s[1] - r[1] * s[0]; if (abs(q) < 1e-9) return null; const t = ((c[0] - a[0]) * s[1] - (c[1] - a[1]) * s[0]) / q; return [a[0] + t * r[0], a[1] + t * r[1]]; };
/** The smallest four-sided shape around these points that keeps their sides: the side whose loss adds the least goes, until four are left. */
function four(pts) {
  const p = hull(pts); if (p.length < 4) return null;
  while (p.length > 4) {
    let at = -1, least = Infinity, put; const n = p.length;
    for (let i = 0; i < n; i++) { const a = p[(i + n - 1) % n], b = p[i], c = p[(i + 1) % n], d = p[(i + 2) % n], x = meet(a, b, c, d); if (!x || (x[0] - b[0]) * (b[0] - a[0]) + (x[1] - b[1]) * (b[1] - a[1]) < 0 || (x[0] - c[0]) * (c[0] - d[0]) + (x[1] - c[1]) * (c[1] - d[1]) < 0) continue; const m = area([b, x, c]); if (m < least) { least = m; at = i; put = x; } }
    if (at < 0) return null; const j = (at + 1) % n; p[at] = put; p.splice(j, 1);
  }
  return order(p);
}
/** From the upper left corner on, clockwise. */
const order = (p) => { const x = avg(p.map((q) => q[0])), y = avg(p.map((q) => q[1])), s = [...p].sort((a, b) => atan2(a[1] - y, a[0] - x) - atan2(b[1] - y, b[0] - x)); let i = 0; s.forEach((q, j) => { if (q[0] + q[1] < s[i][0] + s[i][1]) i = j; }); return [...s.slice(i), ...s.slice(0, i)]; };
export const inside = (p, x, y) => { let on = false; for (let i = 0, j = p.length - 1; i < p.length; j = i++) { const [a, b] = p[i], [c, d] = p[j]; if (b > y !== d > y && x < ((c - a) * (y - b)) / (d - b) + a) on = !on; } return on; };
/** The part that two four-sided shapes share. */
function shared(a, b) { let o = a; for (let i = 0; i < 4 && o.length; i++) { const p = b[i], q = b[(i + 1) % 4], side = (r) => (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]), n = []; o.forEach((r, j) => { const s = o[(j + 1) % o.length], u = side(r), v = side(s); if (u >= 0) n.push(r); if (u >= 0 !== v >= 0) n.push([r[0] + ((s[0] - r[0]) * u) / (u - v), r[1] + ((s[1] - r[1]) * u) / (u - v)]); }); o = n; } return o.length > 2 ? area(o) : 0; }

/** Share of the two that they have in common. */
export const overlap = (a, b) => { const x = shared(a, b); return x / (area(a) + area(b) - x || 1); };

/* ---------- Finding ---------- */
/** Light over the letters: each dot takes the lightest of its neighbours, and then the darkest of those. Fine print and thin lines go, edges stay. */
function noInk(a, w, h, r = 1) {
  const run = (s, f) => { const t = new Uint8Array(w * h), o = new Uint8Array(w * h); for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { let v = s[i]; for (let k = 1; k <= r; k++) { if (x >= k) v = f(v, s[i - k]); if (x < w - k) v = f(v, s[i + k]); } t[i] = v; } for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { let v = t[i]; for (let k = 1; k <= r; k++) { if (y >= k) v = f(v, t[i - k * w]); if (y < h - k) v = f(v, t[i + k * w]); } o[i] = v; } return o; };
  return run(run(a, max), min);
}
/** The outline of a piece of the mask, dot by dot. */
function outline(lab, id, s, w, h) {
  const on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && lab[y * w + x] === id, D = [[1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1], [0, -1], [1, -1]], x0 = s % w, y0 = (s - x0) / w, p = []; let x = x0, y = y0, d = 6, n = 0;
  do { p.push([x, y]); let k = 0; for (; k < 8; k++) { const e = (d + 6 + k) % 8; if (on(x + D[e][0], y + D[e][1])) { x += D[e][0]; y += D[e][1]; d = e; break; } } if (k === 8) break; } while ((x !== x0 || y !== y0) && ++n < 8000);
  return p;
}
const fit = (p) => { const q = four(p); if (!q) return null; const A = area(q), l = [0, 1, 2, 3].map((i) => long(q[i], q[(i + 1) % 4])); return { q, fill: (area(p) + l.reduce((a, b) => a + b) / 2) / (A || 1), A, thin: min(...l), long: max(...l) }; }; // the outline runs through the middle of the outer dots
/** Fewer points for the same outline, never more than e away from it. */
function plain(p, e) { const n = p.length; if (n < 8) return p; const on = new Uint8Array(n), go = (a, b) => { const A = p[a], B = p[b % n], l = long(A, B); let top = e, i = -1; for (let t = a + 1; t < b; t++) { const q = p[t], v = l < 1e-6 ? long(A, q) : abs((B[0] - A[0]) * (q[1] - A[1]) - (B[1] - A[1]) * (q[0] - A[0])) / l; if (v > top) { top = v; i = t; } } if (i >= 0) { on[i] = 1; go(a, i); go(i, b); } }; let f = 0; p.forEach((q, i) => { if (long(q, p[0]) > long(p[f], p[0])) f = i; }); on[0] = on[f] = 1; go(0, f); go(f, n); return p.filter((_, i) => on[i]); }
/** Points no further than e apart along the outline. */
const dense = (p, e) => p.flatMap((a, i) => { const b = p[(i + 1) % p.length], m = max(1, round(long(a, b) / e)); return Array.from({ length: m }, (_, t) => [a[0] + ((b[0] - a[0]) * t) / m, a[1] + ((b[1] - a[1]) * t) / m]); });
/** Two papers that touch make one shape with a notch. Cut it from the notch to the place where both parts come out four-sided. */
function parts(p, least, deep = 0) {
  const f = fit(p); if (!f) return []; const H = hull(p); if (f.fill > 0.955 || deep > 4 || around(p) > around(H) * 1.5) return [f]; // a ragged shape is a pattern, not paper
  const o = dense(p, max(3, around(H) / 90)), n = o.length, at = [], dents = []; H.forEach((q) => { const i = o.findIndex((r) => abs(r[0] - q[0]) + abs(r[1] - q[1]) < 0.01); if (i >= 0) at.push(i); }); at.sort((a, b) => a - b);
  at.forEach((a, k) => { const b = at[(k + 1) % at.length], m = (b - a + n) % n; let top = 0, i = -1; for (let t = 1; t < m; t++) { const q = o[(a + t) % n], A = o[a], B = o[b], e = abs((B[0] - A[0]) * (q[1] - A[1]) - (B[1] - A[1]) * (q[0] - A[0])) / (long(A, B) || 1); if (e > top) { top = e; i = (a + t) % n; } } if (top > max(3, sqrt(f.A) * 0.03)) dents.push([top, i]); });
  let best = null; dents.sort((a, b) => b[0] - a[0]);
  for (const [, i] of dents.slice(0, 3)) for (let k = 3; k < n - 2; k++) { const j = (i + k) % n, cut = (a, b) => (a < b ? o.slice(a, b + 1) : [...o.slice(a), ...o.slice(0, b + 1)]), one = cut(i, j), two = cut(j, i), a1 = area(one), a2 = area(two); if (min(a1, a2) < least || abs(a1 + a2 - area(o)) > 1) continue; const F = fit(one), G = fit(two); if (!F || !G || min(F.thin, G.thin) < 12) continue; const v = (min(1, F.fill) * a1 + min(1, G.fill) * a2) / (a1 + a2) - (long(o[i], o[j]) / sqrt(a1 + a2)) * 0.02; if (!best || v > best.v) best = { v, one, two }; }
  if (!best || best.v < f.fill + 0.02) return [f];
  const l = [...parts(best.one, least, deep + 1), ...parts(best.two, least, deep + 1)]; return l.every((x) => x.fill > 0.9) ? l.map((x) => ({ ...x, cut: true })) : [f];
}
const around = (p) => p.reduce((s, a, i) => s + long(a, p[(i + 1) % p.length]), 0);
/** d: the dots of the photo (red, green, blue, -), W x H, about 1200 long. -> {list: [{pts, sure, edge: over the edge of the photo}], ask, hint, more}. The points go from 0 to 1. */
export function sheetsIn(d, W, H, want) {
  const k = min(1, LOOK / max(W, H)), w = max(8, round(W * k)), h = max(8, round(H * k)), n = w * h, C = [0, 1, 2].map(() => new Uint8Array(n)), Y = new Uint8Array(n);
  for (let y = 0, i = 0; y < h; y++) { const y0 = floor((y * H) / h), y1 = max(y0 + 1, floor(((y + 1) * H) / h)); for (let x = 0; x < w; x++, i++) { const x0 = floor((x * W) / w), x1 = max(x0 + 1, floor(((x + 1) * W) / w)); let r = 0, g = 0, b = 0, m = 0; for (let v = y0; v < y1; v++) for (let u = x0, j = (v * W + x0) * 4; u < x1; u++, j += 4) { r += d[j]; g += d[j + 1]; b += d[j + 2]; m++; } C[0][i] = r / m; C[1][i] = g / m; C[2][i] = b / m; Y[i] = (r * 0.3 + g * 0.59 + b * 0.11) / m; } }
  const P = C.map((c) => noInk(c, w, h)), L = noInk(Y, w, h), low = new Uint8Array(n), far = new Uint8Array(n), sat = new Uint8Array(n), rim = [[], [], []];
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i++) { low[i] = min(P[0][i], P[1][i], P[2][i]); sat[i] = max(P[0][i], P[1][i], P[2][i]) - low[i]; if (x < 3 || y < 3 || x > w - 4 || y > h - 4) for (let c = 0; c < 3; c++) rim[c].push(P[c][i]); }
  const R = rim.map(mid); for (let i = 0; i < n; i++) far[i] = min(255, hypot(P[0][i] - R[0], P[1][i] - R[1], P[2][i] - R[2]));
  let grain = 0; { const g = []; for (let i = w + 1; i < n - w - 1; i += 37) g.push(abs(L[i] * 2 - L[i - 1] - L[i + 1])); grain = mid(g); }

  // Every level of light gives other shapes. A paper keeps its shape over several of them.
  const least = n * 0.006, thin = max(14, LOOK * 0.03), cand = [], tags = new Map(), lab = new Int32Array(n), st = new Int32Array(n), on = new Uint8Array(n);
  for (const [m, ts] of [[low, Array.from({ length: 22 }, (_, i) => 34 + i * 10)], [far, [12, 18, 26, 36, 50, 66, 86, 110, 140]], [sat, [16, 24, 34, 48, 66]], [L, [80, 110, 140, 170, 195, 215]]]) for (const t of ts) {
    on.fill(0); lab.fill(0); let id = 0, some = 0; for (let y = 1; y < h - 1; y++) for (let x = 1, i = y * w + 1; x < w - 1; x++, i++) if (m[i] > t && m[i - 1] > t && m[i + 1] > t && m[i - w] > t && m[i + w] > t) { on[i] = 1; some++; } if (some < least) continue;
    for (let s = 0; s < n; s++) { if (!on[s] || lab[s]) continue; id++; let p = 0, c = 0; st[p++] = s; lab[s] = id; while (p) { const i = st[--p]; c++; if (on[i - 1] && !lab[i - 1]) { lab[i - 1] = id; st[p++] = i - 1; } if (on[i + 1] && !lab[i + 1]) { lab[i + 1] = id; st[p++] = i + 1; } if (on[i - w] && !lab[i - w]) { lab[i - w] = id; st[p++] = i - w; } if (on[i + w] && !lab[i + w]) { lab[i + w] = id; st[p++] = i + w; } } if (c < least * 0.7 || c > n * 0.985) continue; const o = plain(outline(lab, id, s, w, h), 0.8), a0 = area(o); if (a0 < least || o.length > 400) continue; const X = avg(o.map((q) => q[0])), Z = avg(o.map((q) => q[1])), tag = `${round(a0 / (6 + a0 * 0.004))},${round(X / 2)},${round(Z / 2)}`; if (tags.has(tag)) { tags.get(tag).forEach((q) => q.n++); continue; } const got = []; tags.set(tag, got); for (const f of parts(o, least)) if (f.A > least && f.thin > thin && f.fill > 0.84) { const q = { ...f, n: 1, q: grow(f.q, 1) }; cand.push(q); got.push(q); } }
  }
  const view = { P, C, L, Y, w, h, grain }, seen = [];
  for (const c of cand) { if (c.q.some(([x, y]) => x < -w * 0.09 || y < -h * 0.09 || x > w * 1.09 || y > h * 1.09)) continue; const same = seen.find((s) => s.q.every((p, i) => long(p, c.q[i]) < 1.6)); if (same) { same.n += c.n; continue; } seen.push(c); }
  for (const c of seen) weigh(c, view);
  // The same place found several times: the best one stays. A large one that holds smaller ones is the paper they are printed on, or two papers that touch, or the table.
  const light = (c) => (c.col[0] + c.col[1] + c.col[2]) / 3, good = seen.filter((c) => c.edge > 0.5).sort((a, b) => b.s - a.s); let keep = [];
  for (const c of good) {
    const same = keep.filter((o) => shared(c.q, o.q) > min(c.A, o.A) * 0.25), held = same.filter((o) => o.A < c.A * 0.7 && shared(c.q, o.q) > o.A * 0.7); if (!same.length) { keep.push(c); continue; }
    if (held.length < same.length || c.edge < 0.8 || c.fill < 0.88 || held.some((o) => light(o) > light(c) * 1.15 + 6)) continue;
    if (held.length > 1 && held.reduce((s, o) => s + o.A, 0) > c.A * 0.8 && avg(held.map((o) => o.s)) > c.s + 0.12) continue; // two that touch, and the shape around both fits worse
    keep = keep.filter((o) => !held.includes(o)); keep.push(c);
  }
  keep = across(keep.filter((c) => c.ink > 0.015 && c.s > 0.35 && c.sides.filter((t) => t >= 0 && t < 0.4).length < 2));
  for (const c of keep) c.sure = c.s > 0.55 && c.edge > 0.7 && c.ink > 0.02 && c.fill > 0.88 && square(c.q);
  const clear = keep.filter((c) => c.sure), dim = keep.filter((c) => !c.sure), all = clear.reduce((s, c) => s + c.A, 0); let why = "";
  if (clear.length > 1) { if (alikeGrid(clear)) why = "grid"; else if (clear.some((a, i) => clear.some((b, j) => j > i && a.A + b.A > all * 0.7 && halves(a.q, b.q)))) why = "halves"; }
  return { list: (clear.length > 1 ? keep.filter((c) => c.sure || (c.s > 0.6 && c.ink > 0.05)) : keep).map((c) => ({ ...c, pts: finer(band(c, view), d, W, H, W / w).map(([x, y]) => [lim(x / (W - 1), -0.06, 1.06), lim(y / (H - 1), -0.06, 1.06)]) })), ask: !why && clear.length > 1 && clear.length > dim.length, hint: why !== "halves" && keep.filter((c) => square(c.q)).length > 1, why };
}
/** Is it a paper seen from above or a little from the side, and not a chance shape? */
const square = (q) => { const l = [0, 1, 2, 3].map((i) => long(q[i], q[(i + 1) % 4])); return max(l[0] / l[2], l[2] / l[0], l[1] / l[3], l[3] / l[1]) < 1.35 && q.every((p, i) => { const a = q[(i + 3) % 4], b = q[(i + 1) % 4], u = [a[0] - p[0], a[1] - p[1]], v = [b[0] - p[0], b[1] - p[1]]; return abs(u[0] * v[0] + u[1] * v[1]) / (hypot(...u) * hypot(...v)) < 0.28; }); };
/** Two halves of one sheet or of an open book: sides of the same length face each other, end to end, with little between them. */
const halves = (a, b) => [0, 1, 2, 3].some((i) => [0, 1, 2, 3].some((j) => { const p = a[i], q = a[(i + 1) % 4], r = b[(j + 1) % 4], s = b[j], l = long(p, q), m = long(r, s), wide = avg([long(q, a[(i + 2) % 4]), long(s, b[(j + 3) % 4])]), ux = (q[0] - p[0]) / l, uy = (q[1] - p[1]) / l, off = (x, y) => [abs((y[0] - x[0]) * ux + (y[1] - x[1]) * uy), abs((y[0] - x[0]) * uy - (y[1] - x[1]) * ux)], e = off(p, r), f = off(q, s); return abs(l / m - 1) < 0.12 && max(e[0], f[0]) < l * 0.1 && min(e[1], f[1]) < wide * 0.2 && max(e[1], f[1]) < wide * 0.42; }));
/** A paper that lies across another leaves two ends of it in sight: together they are one paper. */
function across(l) {
  for (const b of l) for (const c of l) { if (b === c || l.indexOf(c) < l.indexOf(b)) continue; const q = four([...b.q, ...c.q]); if (!q || !square(q)) continue; const A = area(q), rest = A - b.A - c.A; if (rest < A * 0.06) continue; const a = l.find((a) => a !== b && a !== c && shared(q, a.q) > rest * 0.85 && shared(q, a.q) < a.A * 0.8); if (a) return across([...l.filter((x) => x !== b && x !== c), { ...b, q, A, s: min(b.s, c.s), under: true }]); }
  return l;
}
/** A dark band with the name of the shop at one end looks like the ground. It is still paper when the ground beside it has another colour. */
function band(c, { P, w, h }) {
  const at = (x, y) => (x < 1 || y < 1 || x > w - 2 || y > h - 2 ? null : P.map((p) => p[round(y) * w + round(x)])), far = (a, b) => hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  for (let s = 0; s < 4; s++) {
    if (c.sides[s] < 0.6) continue; const a = c.q[s], b = c.q[(s + 1) % 4], u = c.q[(s + 3) % 4], v = c.q[(s + 2) % 4], la = long(a, u), lb = long(b, v), n = floor(min(la, lb) * 0.35), l = long(a, b), ex = (b[0] - a[0]) / l, ey = (b[1] - a[1]) / l; let end = 0, miss = 0;
    for (let o = 1; o <= n && miss < 2; o++) {
      const A = [a[0] + ((a[0] - u[0]) / la) * o, a[1] + ((a[1] - u[1]) / la) * o], B = [b[0] + ((b[0] - v[0]) / lb) * o, b[1] + ((b[1] - v[1]) / lb) * o], row = [], outs = [A, B].map(([x, y], i) => [4, 6, 8].map((e) => at(x + ex * e * (i ? 1 : -1), y + ey * e * (i ? 1 : -1))).filter(Boolean));
      for (let t = 0.06; t < 0.95; t += 0.04) { const p = at(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t); if (p) row.push(p); } if (row.length < 12 || outs.some((r) => !r.length)) break;
      const m = [0, 1, 2].map((e) => mid(row.map((r) => r[e]))), ok = outs.every((r) => r.filter((x) => far(x, m) > 15).length > r.length / 2) && far(m, c.col) > 40 && row.filter((r) => far(r, m) < 22).length > row.length * 0.6; if (ok) { end = o; miss = 0; } else if (o > 2) miss++;
    }
    if (end > max(4, min(la, lb) * 0.03) && end < n - 1) { c.q[s] = [a[0] + ((a[0] - u[0]) / la) * end, a[1] + ((a[1] - u[1]) / la) * end]; c.q[(s + 1) % 4] = [b[0] + ((b[0] - v[0]) / lb) * end, b[1] + ((b[1] - v[1]) / lb) * end]; c.A = area(c.q); }
  }
  return c;
}
/** The corners once more in the larger picture: along each side the place where the ground changes, and the straight line that leaves no paper outside. */
function finer(c, d, W, H, k) {
  const G = (x, y, e) => { const X = round(lim(x, 0, W - 1)), Z = round(lim(y, 0, H - 1)); return d[(Z * W + X) * 4 + e]; }, q = c.q.map(([x, y]) => [(x + 0.5) * k - 0.5, (y + 0.5) * k - 0.5]), R = 9, lines = [];
  for (let s = 0; s < 4; s++) {
    const a = q[s], b = q[(s + 1) % 4], l = long(a, b), nx = (b[1] - a[1]) / l, ny = -(b[0] - a[0]) / l, m = max(16, min(70, round(l / 6))), P = []; lines.push([a, b]); if (c.sides[s] < 0.45) continue;
    for (let i = 0; i < m; i++) {
      const u = 0.03 + (0.94 * i) / (m - 1), x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u; if (x + nx * 4 < 0 || y + ny * 4 < 0 || x + nx * 4 > W || y + ny * 4 > H) continue; const v = [0, 1, 2].map((e) => { const o = []; for (let t = -R - 3; t <= R + 3; t++) o.push((G(x + nx * t, y + ny * t, e) * 2 + G(x + nx * t + ny, y + ny * t - nx, e) + G(x + nx * t - ny, y + ny * t + nx, e)) / 4); return o; });
      let top = 0, at = 0; for (let t = -R; t <= R; t++) { const j = t + R + 3; let g = 0; for (let e = 0; e < 3; e++) { const w = v[e]; g += abs(w[j + 1] + w[j + 2] - w[j - 1] - w[j - 2]) / 2 + abs(w[j + 1] - w[j - 1]) / 2 + (abs(w[j - 3] - c.col[e]) < 25 ? 3 : 0); } if (g > top) { top = g; at = t; } } if (top > 24) P.push([u * l, at]);
    }
    if (P.length < m * 0.5) continue; let best = null; for (let i = 0; i < P.length; i += 2) for (let j = i + (P.length >> 2); j < P.length; j += 3) { const f = (P[j][1] - P[i][1]) / (P[j][0] - P[i][0]), g = P[i][1] - f * P[i][0]; let n = 0; for (const p of P) { const e = abs(p[1] - g - f * p[0]); n += e < 1.6 ? 1 : e < 3 ? 0.4 : 0; } if (!best || n > best.n) best = { n, f, g }; }
    if (!best || best.n < P.length * 0.5) continue; const over = P.map((p) => p[1] - best.g - best.f * p[0]).filter((e) => abs(e) < 6).sort((x, y) => x - y), g = best.g + max(0, over[floor(over.length * 0.93)] - 0.8); // a bent side: the line lies at its outer end
    lines[s] = [[a[0] + nx * g, a[1] + ny * g], [b[0] + nx * (g + best.f * l), b[1] + ny * (g + best.f * l)]];
  }
  const o = [0, 1, 2, 3].map((i) => meet(...lines[(i + 3) % 4], ...lines[i])); return o.every((p, i) => p && long(p, q[i]) < R * 3.5) ? o : q;
}
/** Boxes of a form lie in rows, all at the same angle. Papers put down by hand do not. Seen as the largest one lies flat. */
function alikeGrid(l) {
  const big = l.reduce((a, b) => (b.A > a.A ? b : a)), to = flatOn(big.q), S = l.filter((c) => c !== big).map((c) => c.q.map(to)), k = (long(big.q[0], big.q[1]) + long(big.q[2], big.q[3])) / (long(big.q[1], big.q[2]) + long(big.q[3], big.q[0]));
  return S.every((q) => {
    const tilt = avg([[q[0], q[1]], [q[3], q[2]]].map(([a, b]) => atan2((b[1] - a[1]) / k, b[0] - a[0]))), lean = avg([[q[0], q[3]], [q[1], q[2]]].map(([a, b]) => atan2((b[0] - a[0]) * k, b[1] - a[1]))), deg = 180 / PI;
    const x0 = (q[0][0] + q[3][0]) / 2, x1 = (q[1][0] + q[2][0]) / 2, y0 = (q[0][1] + q[1][1]) / 2, y1 = (q[2][1] + q[3][1]) / 2, near = (v) => min(abs(v), abs(v - 1)) < 0.03; return abs(tilt * deg) < 1 && abs(lean * deg) < 1 && (l.length > 3 || near(x0) || near(x1) || near(y0) || near(y1));
  });
}
/** Four corners -> the map that makes them the unit square. */
function flatOn([a, b, c, d]) {
  const x1 = b[0] - c[0], x2 = d[0] - c[0], y1 = b[1] - c[1], y2 = d[1] - c[1], sx = a[0] - b[0] + c[0] - d[0], sy = a[1] - b[1] + c[1] - d[1], n = x1 * y2 - x2 * y1 || 1e-9, g = (sx * y2 - x2 * sy) / n, h = (x1 * sy - sx * y1) / n;
  const A = b[0] - a[0] + g * b[0], B = d[0] - a[0] + h * d[0], C = a[0], D = b[1] - a[1] + g * b[1], E = d[1] - a[1] + h * d[1], F = a[1];
  return ([x, y]) => { const p = A - x * g, q = B - x * h, r = D - y * g, s = E - y * h, m = p * s - q * r || 1e-9, X = x - C, Y = y - F; return [(X * s - q * Y) / m, (p * Y - X * r) / m]; };
}
const grow = (q, by) => { const c = [0, 1, 2, 3].map((i) => { const a = q[i], b = q[(i + 1) % 4], l = long(a, b) || 1, nx = ((b[1] - a[1]) / l) * by, ny = (-(b[0] - a[0]) / l) * by; return [[a[0] + nx, a[1] + ny], [b[0] + nx, b[1] + ny]]; }); return [0, 1, 2, 3].map((i) => meet(...c[(i + 3) % 4], ...c[i]) || q[i]); };
/** Does another ground begin at each side? Lines on a paper do not count: behind them the same paper goes on. */
function weigh(c, { P, C, L, Y, w, h, grain }) {
  const at = (x, y) => round(y) * w + round(x), tell = []; let ok = 0, all = 0, rim = 0, len = 0; const inner = [];
  for (let s = 0; s < 4; s++) {
    const a = c.q[s], b = c.q[(s + 1) % 4], l = long(a, b), nx = (b[1] - a[1]) / l, ny = -(b[0] - a[0]) / l, m = max(8, round(l / 3)), ins = [], outs = []; let over = 0, yes = 0, cnt = 0;
    for (let i = 0; i < m; i++) {
      const u = 0.04 + (0.92 * (i + 0.5)) / m, x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u, get = (o) => { const X = x + nx * o, Z = y + ny * o; return X < 0.5 || Z < 0.5 || X > w - 1.5 || Z > h - 1.5 ? -1 : at(X, Z); };
      const O = [2, 3, 4, 5, 6].map(get), I = [-3, -4, -5, -6, -7, -8].map(get).filter((v) => v >= 0); if (O[1] < 0) { over++; ins.push(null); outs.push(null); continue; } if (!I.length) { ins.push(null); outs.push(null); continue; }
      const best = I.reduce((p, v) => (L[v] > L[p] ? v : p)); ins.push(P.map((q) => q[best])); outs.push(O.filter((v) => v >= 0).map((v) => P.map((q) => q[v])));
    }
    const sm = ins.map((v, i) => { const r = ins.slice(max(0, i - 4), i + 5).filter(Boolean); return v && [0, 1, 2].map((q) => mid(r.map((e) => e[q]))); });
    sm.forEach((v, i) => { if (!v) return; const D = outs[i].map((o) => hypot(o[0] - v[0], o[1] - v[1], o[2] - v[2])), lv = (v[0] + v[1] + v[2]) / 3; let t = 0; for (let j = 0; j + 1 < D.length; j++) t = max(t, min(D[j], D[j + 1])); cnt++; if (t > max(11, lv * 0.075, grain * 5)) yes++; inner.push(v); });
    const part = over / m; rim += part > 0.3 ? 1 : 0; tell.push(cnt ? yes / cnt : -1); ok += yes * (l / m); all += cnt * (l / m); len += l;
  }
  c.sides = tell; c.over = rim; c.edge = all > len * 0.3 ? ok / all : 0; c.col = [0, 1, 2].map((q) => mid(inner.map((v) => v[q])));
  // Writing on it: dots darker than the paper around them.
  let ink = 0, m = 0; const xs = c.q.map((p) => p[0]), ys = c.q.map((p) => p[1]), z = grow(c.q, -3); for (let y = max(0, floor(min(...ys))); y < min(h, max(...ys)); y++) for (let x = max(0, floor(min(...xs))); x < min(w, max(...xs)); x++) if (inside(z, x, y)) { const i = y * w + x; m++; if (L[i] - Y[i] > max(4, L[i] * 0.03)) ink++; } c.ink = ink / (m || 1);
  c.s = c.edge * c.edge * min(1, c.fill) ** 2 * (1 - 0.08 * c.over) * (0.9 + 0.1 * min(1, c.n / 4));
}
