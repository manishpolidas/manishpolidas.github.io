// A photo of an open book: finds the fold and gives each of the two pages its own four corners.
// It only measures and works out points. scan.js straightens, cleans and saves.
import { el } from "./core.js";
import { lean } from "./lean.js";
const { min, max, abs, round, floor, hypot } = Math, WIDE = 960, OUT = 0.05, lim = (v, a = 0, b = 1) => min(b, max(a, v)), mid = (a) => { const s = [...a].sort((x, y) => x - y); return s[s.length >> 1] ?? 0; };

/* ---------- Finding the fold ---------- */
/** The map from the unit square to four corners, and a point through it. */
export function mapTo([a, b, c, d]) {
  const x1 = b[0] - c[0], x2 = d[0] - c[0], y1 = b[1] - c[1], y2 = d[1] - c[1], sx = a[0] - b[0] + c[0] - d[0], sy = a[1] - b[1] + c[1] - d[1], n = x1 * y2 - x2 * y1 || 1e-9, g = (sx * y2 - x2 * sy) / n, h = (x1 * sy - sx * y1) / n;
  const m = [b[0] - a[0] + g * b[0], d[0] - a[0] + h * d[0], a[0], b[1] - a[1] + g * b[1], d[1] - a[1] + h * d[1], a[1]];
  return ([u, v]) => { const z = g * u + h * v + 1; return [(m[0] * u + m[1] * v + m[2]) / z, (m[3] * u + m[4] * v + m[5]) / z]; };
}
/** Looks for a fold that runs from the upper to the lower edge of a wide page. quad: its corners in the photo, from the upper left one on. flat(quad, size): that part of the photo laid flat.
 *  -> {fold: [upper end, lower end] in the photo, sure: 0 to 1, why}. sure from 0.5 on: worth the question. loose: the edges of the paper are not known, so the shadow need not reach the upper and lower end, but has to be strong. */
export function findFold(src, quad, flat, loose) {
  const to = mapTo(quad), c = flat([[-OUT, -OUT], [1 + OUT, -OUT], [1 + OUT, 1 + OUT], [-OUT, 1 + OUT]].map(to), WIDE), W = c.width, H = c.height, d = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data, G = new Uint8Array(W * H), all = 1 + 2 * OUT;
  for (let i = 0, j = 0; i < G.length; i++, j += 4) G[i] = (d[j] * 77 + d[j + 1] * 151 + d[j + 2] * 28) >> 8;
  const X = (u) => ((u + OUT) / all) * W, U = (x) => (x / W) * all - OUT, V = (y) => (y / H) * all - OUT, Yv = (v) => ((v + OUT) / all) * H, px = W / all; // px: dots in the width of the book
  // The paper alone, in bands from top to bottom: the bright end of each short piece of a column, so that letters do not count.
  const N = 26, y0 = Yv(0.012), y1 = Yv(0.988), P = [], ink = [], tall = floor((y1 - y0) / N), tmp = new Uint8Array(tall);
  for (let b = 0; b < N; b++) {
    const row = new Float32Array(W), low = new Float32Array(W), top = round(y0 + ((y1 - y0) * b) / N);
    for (let x = 0; x < W; x++) { for (let y = 0; y < tall; y++) tmp[y] = G[(top + y) * W + x]; tmp.sort(); row[x] = tmp[floor(tall * 0.8)]; low[x] = tmp[floor(tall * 0.05)]; }
    const p = [...row.subarray(round(X(0.05)), round(X(0.95)))].sort((a, z) => a - z)[floor(W * 0.6)] || 1; for (let x = 0; x < W; x++) { low[x] = (row[x] - low[x]) / p; row[x] /= p; } P.push(row); ink.push(low);
  }
  const at = (row, x) => { x = lim(x, 0, W - 1.001); const i = floor(x); return row[i] + (row[i + 1] - row[i]) * (x - i); };
  // Every nearly upright line near the middle: how dark is the paper on it, next to the paper beside it, in most of the bands
  const weigh = (top) => P.map((r) => { const s = new Float64Array(W + 1), o = new Float32Array(W); for (let x = 0; x < W; x++) s[x + 1] = s[x] + r[x]; const avg = (a, z) => { a = lim(round(a), 0, W - 1); z = lim(round(z), a + 1, W); return (s[z] - s[a]) / (z - a); }, w = px * 0.012, k = px * 0.035; for (let x = 0; x < W; x++) { const m = avg(x - 1, x + 2), n = min(avg(x - w - 2, x - w + 3), avg(x + w - 2, x + w + 3)) - m, f = min(avg(x - k - 4, x - k + 5), avg(x + k - 4, x + k + 5)) - avg(x - 2, x + 3); o[x] = lim(n, -0.03, top) + 0.5 * lim(f, -0.05, top); } return o; }); let near = weigh(0.12); // held down, so that one dark band does not decide
  let best = null; const step = 2, from = X(0.27), upto = X(0.73), tilt = px * 0.07;
  for (let a = from; a <= upto; a += step) for (let z = a - tilt; z <= a + tilt; z += step) { let s = 0; for (let b = 0; b < N; b++) s += near[b][round(lim(a + ((z - a) * (b + 0.5)) / N, 0, W - 1))]; if (!best || s > best.s) best = { s, a, z }; }
  near = weigh(0.35); best.s = -1; // then the darkest line of the shadow
  for (const st of [2, 1, 0.5]) for (let again = true, n = 0; again && n < 20; n++) { again = false; for (const [i, j] of [[st, 0], [-st, 0], [0, st], [0, -st], [st, st], [-st, -st], [st, -st], [-st, st]]) { let s = 0; for (let b = 0; b < N; b++) s += at(near[b], best.a + i + ((best.z - best.a + j - i) * (b + 0.5)) / N); if (s > best.s + 1e-6) { best = { s, a: best.a + i, z: best.z + j }; again = true; } } }
  const on = (b) => best.a + ((best.z - best.a) * (b + 0.5)) / N, side = (b, u) => at(P[b], on(b) + u * px), prof = (u) => mid(P.map((_, b) => (side(b, u - 0.002) + side(b, u) + side(b, u + 0.002)) / 3));
  // In how many bands is it there, the first and the last ones too: a dark column of a table does not reach the edge of the paper
  const deep = P.map((_, b) => min((side(b, -0.05) + side(b, -0.04)) / 2, (side(b, 0.05) + side(b, 0.04)) / 2) - min(side(b, -0.002), side(b, 0), side(b, 0.002))), thin = P.map((_, b) => min(side(b, -0.012), side(b, 0.012)) - min(side(b, -0.002), side(b, 0), side(b, 0.002)));
  const share = (l, t) => l.filter((v) => v > t).length / N, ends = (l, t) => [l.slice(0, 2), l.slice(-2)].every((p) => p.some((v) => v > t));
  const L = [0.01, 0.02, 0.035, 0.06, 0.1].map((u) => prof(-u)), R = [0.01, 0.02, 0.035, 0.06, 0.1].map(prof), core = prof(0), soft = (s) => min(s[1] - s[0], 0.05) + min(s[2] - s[1], 0.05) + min(s[3] - s[2], 0.05), slope = [soft(L), soft(R)];
  const clear = 1 - mid(ink.map((r, b) => { let m = 0; for (let u = -0.012; u <= 0.012; u += 0.001) m = max(m, at(r, on(b) + u * px)); return m; }));
  // The outline of the paper dips at the fold, since the fold lies deeper than the pages
  const edge = (x, up) => { const lo = up ? 6 : H - 7, hi = up ? Yv(0.09) : Yv(0.91), s = up ? 1 : -1; let t = -1, y = lo; for (let q = lo; up ? q < hi : q > hi; q += s) { let p = 0; for (let k = 1; k <= 5; k++) for (const e of [-1, 0, 1]) p += G[(q + s * k) * W + x + e] - G[(q - s * k) * W + x + e]; p = abs(p) / 15; if (p > t) { t = p; y = q; } } return t > 9 ? V(y + 0.5) * (up ? 1 : -1) + (up ? 0 : 1) : null; };
  const rim = (u, up, x) => { const l = []; for (let q = -6; q <= 6; q += 2) { const e = edge(round(lim(x + u * px + q, 3, W - 4)), up); if (e != null) l.push(e); } return l.length > 3 ? mid(l) : null; };
  const dip = [true, false].map((up) => { const x = up ? best.a : best.z, m = rim(0, up, x), v = [-0.2, -0.1, 0.1, 0.2].map((u) => rim(u, up, x)); if (m == null || v.some((e) => e == null)) return { y: m, d: 0, known: false }; const k = v.map((e) => m - e), l = 2 * v[1] - v[0], r = 2 * v[2] - v[3]; return { y: m, known: true, d: min(k[1], k[2]) * (H / W), bow: min(m - l, m - r) * (H / W) }; });
  c.width = c.height = 0;
  // What speaks for a fold: a shadow that grows softly up to one dark line, all the way from edge to edge. Or a fine line, or only the bend, with an outline that dips at both ends.
  const [l, r] = slope, lineAt = max(L[0], R[0]) - core, cusp = lineAt > 0.2 * (max(L[4], R[4]) - core), bent = (d) => d.known && abs(d.y) < 0.045 && d.d > 0.0018 && d.d < 0.03 && d.bow < d.d * 1.5, both = dip.every(bent), dips = min(dip[0].d, dip[1].d);
  const why = loose && share(deep, 0.03) >= 0.8 && share(thin, 0.012) >= 0.8 && max(l, r) > 0.09 && l + r > 0.14 && min(l, r) > 0 && cusp && clear > 0.85 ? "shadow" : share(deep, 0.03) >= 0.7 && ends(deep, 0.03) && share(thin, 0.012) >= 0.75 && max(l, r) >= 0.045 && l + r >= 0.065 && min(l, r) > -0.01 && cusp ? "shadow" : both && clear > 0.9 && share(thin, 0.012) >= 0.75 && ends(thin, 0.012) ? "line" : both && dips > 0.0035 && clear > 0.93 ? "bend" : "";
  const yy = [dip[0].known && abs(dip[0].y) < 0.06 ? dip[0].y : 0, dip[1].known && abs(dip[1].y) < 0.06 ? 1 - dip[1].y : 1], xAt = (v) => U(best.a + ((best.z - best.a) * (Yv(v) - y0)) / (y1 - y0));
  return { fold: yy.map((v) => to([xAt(v), v])), sure: { shadow: 1, line: 0.8, bend: 0.6 }[why] || (clear > 0.93 ? 0.3 : 0.1), why };
}
const turned = (q, n) => [0, 1, 2, 3].map((i) => q[(i + 4 - (n % 4)) % 4]), long = (a, b, w, h) => hypot((a[0] - b[0]) * w, (a[1] - b[1]) * h);
/** Is this photo an open book? quad: the page that was found, or the whole picture. rot: quarter turns the reader gave it. tools: {flat(quad, size), find(canvas) -> quad or null}
 *  -> {pts: [upper left, fold on top, upper right, lower right, fold below, lower left], sure, wide, aside}. aside: the book lies on its side, so it may have to be turned by around(). The points stand in the order of someone who reads the book, however it lies in the photo. */
export function findBook(src, quad, rot, found, { flat, find }) {
  const w = src.width, h = src.height, shape = (q) => (long(q[0], q[1], w, h) + long(q[3], q[2], w, h)) / (long(q[0], q[3], w, h) + long(q[1], q[2], w, h)), q = turned(quad, rot), r = shape(q), tries = [];
  const look = (q, k, loose) => { const f = findFold(src, q, flat, loose); tries.push({ pts: [q[0], f.fold[0], q[1], q[2], f.fold[1], q[3]], q, side: k, sure: f.sure, why: f.why }); return f.sure >= 0.5; };
  /** The fold runs on to the edges of the pages that were found, if it lies well between them. */
  const onto = (t, q) => {
    const [a, b] = [t.pts[1], t.pts[4]], cross = (c, d) => { const dx = b[0] - a[0], dy = b[1] - a[1], ex = d[0] - c[0], ey = d[1] - c[1], n = dx * ey - dy * ex; if (abs(n) < 1e-9) return null; const u = ((a[1] - c[1]) * dx - (a[0] - c[0]) * dy) / (ey * dx - ex * dy); return u > 0.3 && u < 0.7 ? [c[0] + u * ex, c[1] + u * ey] : null; }, up = cross(q[0], q[1]), low = cross(q[3], q[2]);
    if (up && low && shape(q) > 1.02) { t.pts = [q[0], up, q[1], q[2], low, q[3]]; t.q = q; }
  };
  const done = () => { const t = tries.reduce((a, b) => (b.sure > a.sure ? b : a)); return { pts: t.pts, sure: t.sure, why: t.why, wide: r > 1.02, aside: !!t.side && t.sure >= 0.5 }; };
  if (r > 1.02 && look(q, 0, !found)) return done();
  if (r < 0.98 && !rot && look(turned(q, 1), 1, !found)) return done();
  if (found) { // a deep shadow can end the page at the fold: then the other page lies beside it
    const k = 500 / max(w, h), c = el("canvas"), W = (c.width = round(w * k)), H = (c.height = round(h * k)), g = c.getContext("2d", { willReadFrequently: true }); g.drawImage(src, 0, 0, W, H); const d = g.getImageData(0, 0, W, H).data, rim = [[], [], []];
    for (let x = 0; x < W; x += 3) for (const y of [2, H - 3]) for (let e = 0; e < 3; e++) rim[e].push(d[(y * W + x) * 4 + e]); for (let y = 0; y < H; y += 3) for (const x of [2, W - 3]) for (let e = 0; e < 3; e++) rim[e].push(d[(y * W + x) * 4 + e]);
    g.fillStyle = g.strokeStyle = `rgb(${rim.map(mid)})`; g.lineWidth = max(W, H) * 0.016; g.beginPath(); quad.forEach((p, i) => g[i ? "lineTo" : "moveTo"](p[0] * W, p[1] * H)); g.closePath(); g.fill(); g.stroke(); const o = find(c); c.width = c.height = 0;
    if (o) for (const n of rot ? [0] : [0, 1]) { const a = turned(quad, rot + n), b = turned(o, rot + n), m = (q) => q.reduce((s, p) => s + p[0] * (a[1][0] - a[0][0]) * w * w + p[1] * (a[1][1] - a[0][1]) * h * h, 0), [l, z] = m(a) < m(b) ? [a, b] : [b, a], tall = long(l[1], l[2], w, h); if (abs(long(z[0], z[3], w, h) / tall - 1) > 0.15 || long(l[1], z[0], w, h) > tall * 0.12 || long(l[2], z[3], w, h) > tall * 0.12) continue; const j = [l[0], z[1], z[2], l[3]]; if (shape(j) > 1.02 && look(j, n)) return done(); }
  }
  if (found) for (const n of rot ? [0] : [0, 1]) { const a = turned([[0, 0], [1, 0], [1, 1], [0, 1]], rot + n); if (shape(a) > 1.02 && look(a, n, true)) { onto(tries.at(-1), turned(quad, rot + n)); return done(); } } // a book that fills the picture
  if (!tries.length) return { pts: null, sure: 0, wide: r > 1.02 }; return done();
}
/** The same book the other way up. */
export const around = (p) => [...p.slice(3), ...p.slice(0, 3)];
/** A cut down the middle, or along the line x = at of the photo. */
export function cutAt(quad, rot, at) { const q = turned(quad, rot), to = mapTo(q), up = [0, 1].map((v) => { let u = 0.5; if (at != null) { let a = 0.2, b = 0.8; const s = to([0, v])[0] < to([1, v])[0]; for (let i = 0; i < 24; i++) { u = (a + b) / 2; if (to([u, v])[0] < at === s) a = u; else b = u; } } return to([u, v]); }); return [q[0], up[0], q[1], q[2], up[1], q[3]]; }
/** The four corners of one page. It ends about 2 mm before the fold, unless close: true. A page is taken to be about 24 cm high. */
export function sideOf(p, side, w, h, close) {
  const [o, f, g, u] = side ? [p[2], p[1], p[4], p[3]] : [p[0], p[1], p[4], p[5]], n = close ? 0 : lim(((2 / 240) * long(f, g, w, h)) / ((long(o, f, w, h) + long(u, g, w, h)) / 2 || 1), 0, 0.03), F = f.map((v, i) => v + (o[i] - v) * n), G = g.map((v, i) => v + (u[i] - v) * n);
  return side ? [F, o, u, G] : [o, F, G, u];
}

/* ---------- The question, and the page to set the line ---------- */
const svg = (t, at) => { const n = document.createElementNS("http://www.w3.org/2000/svg", t); for (const k in at) n.setAttribute(k, at[k]); return n; }, path = (l) => l.map((p) => p.join(",")).join(" ");
/** How often the photo must be turned clockwise so that the book stands upright, and points there and back. */
function upright(p, w, h) { const k = (4 - round(Math.atan2((p[2][1] - p[0][1]) * h, (p[2][0] - p[0][0]) * w) / (Math.PI / 2)) + 4) % 4, once = ([x, y]) => [1 - y, x], times = (q, n) => { for (; n > 0; n--) q = once(q); return q; }; return { k, to: (q) => times(q, k), back: (q) => times(q, (4 - k) % 4) }; }
/** The photo, upright and small, on a canvas. */
function shown(src, k, size) { const f = min(1, size / max(src.width, src.height)), w = max(1, round(src.width * f)), h = max(1, round(src.height * f)), c = el("canvas"), g = ((c.width = k % 2 ? h : w), (c.height = k % 2 ? w : h), c.getContext("2d")); g.imageSmoothingQuality = "high"; g.translate(c.width / 2, c.height / 2); g.rotate((k * Math.PI) / 2); g.drawImage(src, -w / 2, -h / 2, w, h); return c; }
const drawing = (...kids) => { const s = svg("svg", { viewBox: "0 0 1 1", preserveAspectRatio: "none", "aria-hidden": "true" }); s.append(...kids); return s; };
/** The small photo with a dashed line at the fold. */
export function foldPicture(src, pts) { const u = upright(pts, src.width, src.height), p = pts.map(u.to), c = shown(src, u.k, 520); c.setAttribute("role", "img"); c.setAttribute("aria-label", "The photo with a dashed line where the fold seems to be"); return el("div.fo-pic", {}, c, drawing(svg("polygon", { points: path(p) }), svg("polyline", { class: "fo-u", points: path([p[1], p[4]]) }), svg("polyline", { class: "fo-l", points: path([p[1], p[4]]) }))); }
/** A question with its picture beside it. */
export const foldAsk = (pic, text, tip, ...btns) => el("div.fo-ask", {}, pic, el("div", {}, el("p", {}, el("b", {}, text), tip && el("span", {}, " " + tip)), el("div.fo-acts", {}, ...btns)));

const NAMES = ["Upper left corner", "Fold, upper end", "Upper right corner", "Lower right corner", "Fold, lower end", "Lower left corner"], good = (p) => [[0, 1, 4, 5], [1, 2, 3, 4]].every((f) => f.every((_, i) => { const [a, b, c] = [0, 1, 2].map((n) => p[f[(i + n) % 4]]); return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) > 0.002; }));
/** The photo with four corners and the line at the fold. The line is held at two grips outside the page, so that the thumb does not lie on it. on(pts, done): while it moves, and when it rests. */
export function foldEdit(src, pts, on) {
  const { k, to, back } = upright(pts, src.width, src.height), view = shown(src, k, 1100), area = svg("polygon", {}), under = svg("polyline", { class: "fo-u" }), line = svg("polyline", { class: "fo-l" }), lens = el("canvas.fo-lens", { hidden: true, width: 264, height: 264, "aria-hidden": "true" }), said = el("p.vh", { role: "status" }), box = el("div.fo-box", {}, view, drawing(area, under, line), lens, said); let p = pts.map(to), tm; view.setAttribute("aria-hidden", "true");
  // The way out of the page along the fold, in dots of the screen
  const out = (i) => { const r = box.getBoundingClientRect(), x = (p[1][0] - p[4][0]) * r.width, y = (p[1][1] - p[4][1]) * r.height, n = hypot(x, y) || 1, s = i === 1 ? 34 : -34; return [(x / n) * s, (y / n) * s]; };
  const place = () => { area.setAttribute("points", path(p)); for (const l of [under, line]) l.setAttribute("points", path([p[1], p[4]])); hs.forEach((h, i) => { const o = i % 3 === 1 ? out(i) : [0, 0]; h.style.left = `calc(${p[i][0] * 100}% + ${o[0]}px)`; h.style.top = `calc(${p[i][1] * 100}% + ${o[1]}px)`; if (h.stem) { h.stem.style.height = "34px"; h.stem.style.transform = `rotate(${Math.atan2(o[1], o[0]) / (Math.PI / 180) + 90}deg)`; } }); };
  const move = (i, x, y) => { const q = p.map((a) => [...a]); q[i] = [lim(x), lim(y)]; if (!good(q)) return; p = q; place(); on(p.map(back), false); };
  const rest = (i) => { lens.hidden = true; on(p.map(back), true); clearTimeout(tm); tm = setTimeout(() => (said.textContent = `${NAMES[i]}: ${round(p[i][0] * 100)} percent from the left, ${round(p[i][1] * 100)} percent from the top.`), 350); };
  /** The place under the line, three times as large, above the finger or beside it. */
  const look = (i) => {
    const r = box.getBoundingClientRect(), g = lens.getContext("2d"), z = (view.width / r.width) * (132 / 3), x = p[i][0] * view.width, y = p[i][1] * view.height; g.fillStyle = "#222"; g.fillRect(0, 0, 264, 264); g.drawImage(view, x - z / 2, y - z / 2, z, z, 0, 0, 264, 264); const f = 264 / z, L = (n) => [132 + (p[n][0] * view.width - x) * f, 132 + (p[n][1] * view.height - y) * f]; for (const [w, c, ds] of [[7, "#0D1B5E", []], [3, "#FFD23F", i % 3 === 1 ? [14, 9] : []]]) { g.lineWidth = w; g.strokeStyle = c; g.setLineDash(ds); g.beginPath(); for (const [a, b] of i % 3 === 1 ? [[1, 4]] : [[i, (i + 1) % 6], [i, (i + 5) % 6]]) { g.moveTo(...L(a)); g.lineTo(...L(b)); } g.stroke(); }
    const o = i % 3 === 1 ? out(i) : [0, 0], hx = p[i][0] * r.width + o[0], hy = p[i][1] * r.height + o[1], over = r.top + hy - 180 > 0; lens.style.left = lim(over ? hx - 66 : hx > r.width / 2 ? hx - 190 : hx + 58, 0, r.width - 132) + "px"; lens.style.top = (over ? hy - 172 : hy - 20) + "px"; lens.hidden = false;
  };
  const hs = NAMES.map((n, i) => { const b = el("button.fo-h" + (i % 3 === 1 ? ".fo-g" : ""), { type: "button", "aria-label": `${n}. Use the arrow keys to move it`, onpointerdown: (e) => {
    if (e.button) return; e.preventDefault(); b.focus({ preventScroll: true }); b.setPointerCapture(e.pointerId); const r = box.getBoundingClientRect(), dx = p[i][0] - e.clientX / r.width, dy = p[i][1] - e.clientY / r.height; look(i);
    b.onpointermove = (v) => { move(i, v.clientX / r.width + dx, v.clientY / r.height + dy); look(i); }; b.onpointerup = b.onpointercancel = () => { b.onpointermove = b.onpointerup = b.onpointercancel = null; rest(i); };
  }, onkeydown: (e) => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return; e.preventDefault(); const t = e.shiftKey ? 0.02 : 0.002; move(i, p[i][0] + d[0] * t, p[i][1] + d[1] * t); rest(i); } }); if (i % 3 === 1) { b.stem = el("i.fo-stem"); b.append(b.stem); } return b; });
  box.append(...hs); const seen = new ResizeObserver(() => (box.isConnected ? place() : seen.disconnect())); seen.observe(box); place(); return el("div.fo-edit", {}, box);
}

/* ---------- One page by itself ---------- */
/** The shadow at the fold is too narrow and too deep for the cleaning of the scan. Here the paper of each column near the fold is made as light as the paper further in. */
export function lighten(g, W, H, side) {
  const n = round(W * 0.2), x0 = side ? 0 : W - n, im = g.getImageData(x0, 0, n, H), d = im.data, st = max(1, floor(H / 400)), at = (i) => (side ? i : n - 1 - i), light = []; // i: columns away from the fold
  for (let i = 0; i < n; i++) { const v = []; for (let y = floor(H * 0.04); y < H * 0.96; y += st) { const j = (y * n + at(i)) * 4; v.push(d[j] * 0.3 + d[j + 1] * 0.59 + d[j + 2] * 0.11); } v.sort((a, b) => a - b); light.push(v[floor(v.length * 0.8)]); }
  const goal = mid(light.slice(floor(n * 0.75))); let top = 0; const level = light.map((_, i) => (top = max(top, mid(light.slice(max(0, i - 2), i + 3))))); // it only gets lighter away from the fold
  for (let i = 0; i < n; i++) { const f = lim(goal / max(level[i], 12), 1, 4); if (f > 1.004) for (let y = 0, j = at(i) * 4; y < H; y++, j += n * 4) for (let k = 0; k < 3; k++) d[j + k] *= f; }
  g.putImageData(im, x0, 0);
}

const strip = (page, x, y, w, h) => { const c = el("canvas"), W = page.width, H = page.height; c.width = round(W * w); c.height = round(H * h); c.getContext("2d", { willReadFrequently: true }).drawImage(page, -round(W * x), -round(H * y)); const l = lean(c, { most: 14 }); c.width = c.height = 0; return l; };
/** Each page is a little askew in its own way. page: the page laid flat, as a canvas. -> the degrees clockwise that make its lines level, 0 when it is straight or not clear */
export function levelOf(page, side) {
  const a = lean(page, { most: 10 }); let by = a.sure >= 0.5 ? a.angle : 0;
  if (a.sure < 0.5 && !a.down) { const o = strip(page, side ? 0.5 : 0, 0, 0.5, 1); if (o.sure >= 0.9 && abs(o.angle) > 1.2 && !o.down) by = o.angle; } // the half away from the fold may tell it alone
  return abs(by) >= 0.3 && abs(by) <= 8 ? -by : 0;
}
/** Do the lines bend strongly? The fold lies deeper than the page: near it the upper lines run down and the lower ones up. */
export function isBent(page, side) { const x = side ? 0 : 0.4, up = strip(page, x, 0.05, 0.6, 0.35), low = strip(page, x, 0.6, 0.6, 0.35); return !up.down && !low.down && max(up.sure, low.sure) > 0.8 && !!up.angle && !!low.angle && (low.angle - up.angle) * (side ? -1 : 1) > 1.15; }
