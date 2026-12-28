// Both sides on one page: photos of the front and back of a card, straightened and set on one A4 page at the card's real size.
import { L, el, out, savePdf, toBytes, loadImage, canvasOf, openJs, render, embedPic, UserError, tick, FAM } from "./core.js";
import { dropzone, fields, results, meter, toast, busy } from "./ui.js";
import { button, put, job } from "./kit.js";
import { develop } from "./scan.js";

const A4 = [210, 297], GAP = 12, EDGE = 10, ID1 = [85.6, 53.98]; // mm. ID1 is the bank card size in ISO/IEC 7810
const SIDES = ["Front", "Back"], FULL = [[0, 0], [1, 0], [1, 1], [0, 1]], long = (w, h) => Math.max(w, h) / Math.min(w, h);

/* ---------- Finding the card ---------- */
/** Side lengths of the shape itself, up to scale, and how square its corners are (0 is square). Undoes the tilt of the camera, taking a phone's usual view. */
function shape(quad, W, H) {
  const f = Math.max(W, H) * 0.85, [A, B, C, D] = quad.map(([x, y]) => [(x - 0.5) * W, (y - 0.5) * H, f]), x = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], k = x(A, C);
  const s = dot(k, D) / dot(x(B, C), D), t = dot(k, B) / dot(x(D, C), B), u = B.map((v, i) => s * v - A[i]), v = D.map((z, i) => t * z - A[i]), w = Math.hypot(...u), h = Math.hypot(...v); return { w, h, skew: Math.abs(dot(u, v)) / (w * h) };
}
/** How far the marked shape is from the shape of the card: 0 is the same. */
const off = (src, quad, size) => { const { w, h, skew } = shape(quad, src.width, src.height), e = Math.abs(Math.log(long(w, h) / long(...size))); return Number.isFinite(e) ? e + Math.max(0, skew - 0.12) : 9; };
/** How strongly the colour changes at each pixel, and in which direction, on a copy at most n pixels long. */
function slopes(src, n) {
  const k = Math.min(1, n / Math.max(src.width, src.height)), w = Math.max(16, Math.round(src.width * k)), h = Math.max(16, Math.round(src.height * k)); let c = src;
  while (c.width > w * 2) c = shrink(c, c.width / 2, c.height / 2); // in halves, so noise is averaged away
  const d = shrink(c, w, h).getContext("2d").getImageData(0, 0, w, h).data, G = new Float32Array(w * h), X = new Float32Array(w * h), Y = new Float32Array(w * h);
  for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x, p = i * 4, r = w * 4; for (let q = p; q < p + 3; q++) { const gx = (d[q + 4] - d[q - 4]) / 2 + (d[q + 4 - r] - d[q - 4 - r] + d[q + 4 + r] - d[q - 4 + r]) / 4, gy = (d[q + r] - d[q - r]) / 2 + (d[q + r - 4] - d[q - r - 4] + d[q + r + 4] - d[q - r + 4]) / 4, m = Math.hypot(gx, gy); if (m > G[i]) { G[i] = m; X[i] = gx / m; Y[i] = gy / m; } } }
  return { w, h, G, X, Y };
}
function shrink(im, w, h) { const c = el("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); const g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); return c; }
const meet = (a, b) => { const q = a.c * b.s - a.s * b.c; return Math.abs(q) < 1e-6 ? null : [(a.r * b.s - b.r * a.s) / q, (a.c * b.r - b.c * a.r) / q]; };
/** The strongest straight lines: x cos + y sin = r. */
function lines({ w, h, G, X, Y }, floor) {
  const R = Math.ceil(Math.hypot(w, h)), N = 180, V = new Float32Array(N * (2 * R + 1)), cs = [...Array(N)].map((_, i) => [Math.cos((i * Math.PI) / N), Math.sin((i * Math.PI) / N)]);
  for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x; if (G[i] < floor) continue; const a = Math.round((Math.atan2(Y[i], X[i]) * N) / Math.PI), v = Math.sqrt(Math.min(1, G[i] / 40)); for (let t = a - 4; t <= a + 4; t++) { const j = ((t % N) + N) % N; V[j * (2 * R + 1) + Math.round(x * cs[j][0] + y * cs[j][1]) + R] += v; } }
  const all = []; for (let t = 0; t < N; t++) for (let r = 1; r < 2 * R; r++) { const v = V[t * (2 * R + 1) + r]; if (v > 8 && v >= V[t * (2 * R + 1) + r - 1] && v > V[t * (2 * R + 1) + r + 1]) all.push({ t, r: r - R, v }); }
  all.sort((a, b) => b.v - a.v); const kept = [];
  for (const l of all) { if (kept.length > 43) break; let d; if (kept.every((q) => ((d = Math.abs(q.t - l.t)), d < 6 ? Math.abs(q.r - l.r) > 4 : d > N - 6 ? Math.abs(q.r + l.r) > 4 : true))) kept.push(l); }
  return kept.map((l) => ({ ...l, c: cs[l.t][0], s: cs[l.t][1] }));
}
/** Share of one side that lies on a visible edge running the same way. The rounded ends are left out. */
function held({ w, h, G, X, Y }, a, b, floor) { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / L, ny = (a[0] - b[0]) / L; let ok = 0; for (let k = 0; k < 32; k++) { const f = 0.09 + (0.82 * k) / 31, x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f; for (let o = -2; o <= 2; o++) { const u = Math.round(x + nx * o), v = Math.round(y + ny * o), i = v * w + u; if (u > 0 && v > 0 && u < w - 1 && v < h - 1 && G[i] >= floor && Math.abs(X[i] * nx + Y[i] * ny) > 0.96) { ok++; break; } } } return ok / 32; }
/** Four lines that make a card of this size. Returns {quad 0 to 1, score}. */
function boxOf(src, size) {
  const S = slopes(src, 320), { w, h } = S, g = [...S.G].sort((a, b) => a - b), floor = Math.max(7, Math.min(24, g[Math.floor(g.length * 0.6)] * 3)), ls = lines(S, floor), pairs = []; let best = null;
  const turn = (a, b) => { const d = Math.abs(a.t - b.t); return Math.min(d, 180 - d); };
  for (let i = 0; i < ls.length; i++) for (let j = i + 1; j < ls.length; j++) if (turn(ls[i], ls[j]) < 24) pairs.push([ls[i], ls[j]]);
  for (let i = 0; i < pairs.length; i++) for (let j = i + 1; j < pairs.length; j++) {
    const [a, b] = pairs[i], [c, d] = pairs[j]; if (turn(a, c) < 45 || turn(b, d) < 45 || turn(a, d) < 45 || turn(b, c) < 45) continue;
    let q = [meet(a, c), meet(a, d), meet(b, d), meet(b, c)]; if (q.some((p) => !p || p[0] < -w * 0.02 || p[1] < -h * 0.02 || p[0] > w * 1.02 || p[1] > h * 1.02)) continue; q = order(q); const ar = area(q) / (w * h); if (ar < 0.05 || !ar) continue;
    const quad = q.map(([x, y]) => [x / w, y / h]), e = off(src, quad, size); if (e > 0.22) continue; const near = Math.exp(-((e / 0.17) ** 2)) * (0.8 + 0.2 * Math.sqrt(ar)); if (best && near <= best.score) continue;
    let m = 1, sum = 0; for (let k = 0; k < 4; k++) { const v = held(S, q[k], q[(k + 1) % 4], floor); m = Math.min(m, v); sum += v; if (m < 0.35) break; } if (m < 0.35) continue; const score = near * (m * 0.5 + sum / 8); if (!best || score > best.score) best = { score, quad };
  }
  return best;
}
const area = (p) => Math.abs(p.reduce((s, a, i) => { const b = p[(i + 1) % 4]; return s + a[0] * b[1] - b[0] * a[1]; }, 0)) / 2;
/** Clockwise from the corner nearest the top left. */
const order = (p) => { const m = [0, 1].map((k) => p.reduce((s, q) => s + q[k], 0) / 4), s = [...p].sort((a, b) => Math.atan2(a[1] - m[1], a[0] - m[0]) - Math.atan2(b[1] - m[1], b[0] - m[0])); let i = 0; s.forEach((q, j) => { if (q[0] + q[1] < s[i][0] + s[i][1]) i = j; }); return [...s.slice(i), ...s.slice(0, i)]; };
/** Move each side on to the exact edge, seen on a larger copy. */
function settle(src, quad) {
  const S = slopes(src, 1200), { w, h, G, X, Y } = S, q = quad.map(([x, y]) => [x * w, y * h]), mid = [0, 1].map((k) => q.reduce((s, p) => s + p[k], 0) / 4);
  const fit = q.map((a, j) => {
    const b = q[(j + 1) % 4], L = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / L, ny = (a[0] - b[0]) / L; let pts = [];
    for (let k = 0; k < 80; k++) { const f = 0.1 + (0.8 * k) / 79, x = a[0] + (b[0] - a[0]) * f, y = a[1] + (b[1] - a[1]) * f; let top = 0, at = 0; for (let o = -8; o <= 8; o++) { const u = Math.round(x + nx * o), v = Math.round(y + ny * o); if (u < 1 || v < 1 || u > w - 2 || v > h - 2) continue; const i = v * w + u, m = G[i] * Math.abs(X[i] * nx + Y[i] * ny) * (1 - Math.abs(o) * 0.03); if (m > top) { top = m; at = o; } } if (top > 6) pts.push([f, at]); }
    if (pts.length < 20) return [0, 0]; let m = 0, c = 0; for (let n = 0; n < 4; n++) { const N = pts.length, sx = pts.reduce((s, p) => s + p[0], 0) / N, sy = pts.reduce((s, p) => s + p[1], 0) / N, xx = pts.reduce((s, p) => s + (p[0] - sx) ** 2, 0); m = xx ? pts.reduce((s, p) => s + (p[0] - sx) * (p[1] - sy), 0) / xx : 0; c = sy - m * sx; const keep = pts.filter((p) => Math.abs(p[1] - m * p[0] - c) < [5, 3, 2, 2][n]); if (keep.length < 20) break; pts = keep; } return [c, m];
  }).map(([c, m], j) => { const a = q[j], b = q[(j + 1) % 4], L = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = (b[1] - a[1]) / L, ny = (a[0] - b[0]) / L, A = [a[0] + nx * c, a[1] + ny * c], B = [b[0] + nx * (c + m), b[1] + ny * (c + m)], l = Math.hypot(B[0] - A[0], B[1] - A[1]), C = (B[1] - A[1]) / l, Z = (A[0] - B[0]) / l; return { c: C, s: Z, r: A[0] * C + A[1] * Z }; });
  return q.map((p, j) => { const m = meet(fit[(j + 3) % 4], fit[j]); if (!m || Math.hypot(m[0] - p[0], m[1] - p[1]) > 24) return quad[j]; return m.map((v, k) => Math.min(1, Math.max(0, (v + (mid[k] - v) * 0.004) / (k ? h : w)))); }); // a hair inside, so no sliver of table shows
}
/** The part of the picture that is not plain background, a little larger, or null. */
function inked(src) {
  const k = 240 / Math.max(src.width, src.height), c = canvasOf(src, src.width * k, src.height * k), w = c.width, h = c.height, d = c.getContext("2d").getImageData(0, 0, w, h).data, rim = [[], [], []];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (x < 3 || y < 3 || x > w - 4 || y > h - 4) for (let q = 0; q < 3; q++) rim[q].push(d[(y * w + x) * 4 + q]);
  const m = rim.map((a) => a.sort((p, q) => p - q)[a.length >> 1]), X = new Array(w).fill(0), Y = new Array(h).fill(0);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = (y * w + x) * 4; if (Math.hypot(d[i] - m[0], d[i + 1] - m[1], d[i + 2] - m[2]) > 36) { X[x]++; Y[y]++; } }
  const span = (a, n) => { const t = Math.max(2, n * 0.03), i = a.findIndex((v) => v > t), j = a.findLastIndex((v) => v > t); return i < 0 ? null : [i / a.length, (j + 1) / a.length]; }, x = span(X, h), y = span(Y, w); if (!x || !y) return null;
  const mx = (x[1] - x[0]) * 0.15, my = (y[1] - y[0]) * 0.15, b = [Math.max(0, x[0] - mx), Math.max(0, y[0] - my), Math.min(1, x[1] + mx), Math.min(1, y[1] + my)];
  return (b[2] - b[0]) * (b[3] - b[1]) < 0.85 ? b : null;
}
/** Four corners of a card of this size, or null. A card that is small in the picture is looked for in a closer crop too. */
function findCard(src, size) {
  let best = boxOf(src, size); const b = inked(src); if (best && isCard(src, size) && area(best.quad) < 0.35) return null; // a picture cut to the card already: that box is something printed on it
  if (b && !(best?.score > 0.85)) { const [x, y, X, Y] = b, w = X - x, h = Y - y, c = el("canvas"); c.width = Math.max(8, w * src.width); c.height = Math.max(8, h * src.height); c.getContext("2d").drawImage(src, -x * src.width, -y * src.height); const q = boxOf(c, size); if (q && !(best?.score > q.score)) best = { score: q.score, quad: q.quad.map(([u, v]) => [x + u * w, y + v * h]) }; }
  return best?.score > 0.55 ? settle(src, best.quad) : null;
}
const isCard = (src, size) => Math.abs(Math.log(long(src.width, src.height) / long(...size))) < 0.06;
/** Where to start when no edges show: the whole picture if it has the card's shape, else a box of that shape in the middle. */
function guess(src, size) {
  const { width: w, height: h } = src, r = long(...size); if (isCard(src, size)) return FULL;
  let W = w * 0.86, H = W / r; if (H > h * 0.86) { W *= (h * 0.86) / H; H = h * 0.86; }
  const a = (1 - W / w) / 2, b = (1 - H / h) / 2; return [[a, b], [1 - a, b], [1 - a, 1 - b], [a, 1 - b]];
}

/* ---------- Page ---------- */
/** The size typed or picked, in mm. */
function sizeOf(o) {
  if (o.size === "id1") return ID1; const { w, h } = o; if (!(w > 0 && h > 0)) throw new UserError("Type the width and the height of the card in millimetres.");
  if (Math.min(w, h) < 20 || Math.max(w, h) > A4[0] - 2 * EDGE) throw new UserError(`Each edge of the card must be between 20 and ${A4[0] - 2 * EDGE} mm.`); return [w, h];
}
/** Places in mm from the top left of the page. A side that stands upright is placed upright. */
function layout(shapes, size) {
  const [a, b] = [Math.max(...size), Math.min(...size)], at = shapes.map((up) => (up ? { w: b, h: a } : { w: a, h: b })), all = at.reduce((s, r) => s + r.h, 0) + GAP * (at.length - 1);
  if (all > A4[1] - 2 * EDGE) throw new UserError("Both sides at this size do not fit above each other on one A4 page. Turn the sides so that they lie flat, or check the size.");
  let y = (A4[1] - all) / 2; for (const r of at) { r.x = (A4[0] - r.w) / 2; r.y = y; y += r.h + GAP; } return at;
}
/** The line over the pictures, from what was typed, in up to two parts. */
const partsOf = (o) => { const t = (s) => (s || "").replace(/\s+/g, " ").trim(), who = t(o.who), why = t(o.why), day = o.day && new Date(o.day + "T12:00").toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }); return [who ? `Copy for ${who} only` : "Copy", [why && "For: " + why, day].filter(Boolean).join(". ")].filter(Boolean); };
const lined = (o) => o.line && !!o.who?.trim(); // no name, no line: a bare date only covers the card
const lineOf = (o) => partsOf(o).join(". ");
/** One side ready for the page: k pixels a mm, grey and the line put into the picture itself. */
function face(s, r, k, o) {
  const d = develop({ src: s.src, quad: s.quad, rot: s.rot, filter: "photo" }, Math.round(Math.max(r.w, r.h) * k * 1.15)), c = el("canvas"); c.width = Math.round(r.w * k); c.height = Math.round(r.h * k);
  const g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.drawImage(d, 0, 0, c.width, c.height);
  if (o.look === "grey") { const im = g.getImageData(0, 0, c.width, c.height), p = im.data; for (let i = 0; i < p.length; i += 4) p[i] = p[i + 1] = p[i + 2] = p[i] * 0.3 + p[i + 1] * 0.59 + p[i + 2] * 0.11; g.putImageData(im, 0, 0); }
  if (lined(o)) write(g, r, k, partsOf(o)); return c;
}
/** The line on a slant from edge to edge, repeated. The browser draws it, so Hindi and other scripts come out right. */
function write(g, { w, h }, k, parts) {
  const a = Math.atan2(h, w) * 0.62, room = Math.min(w / Math.cos(a), h / Math.sin(a)) * 0.88, wide = (t, z) => { g.font = `bold ${z * k}px ${FAM.sans[4]}`; return g.measureText(t).width / k; };
  const fit = (l) => Math.min(4.6, ...l.map((t) => (4 * room) / wide(t, 4))), wrap = (t, n) => { const l = [""], most = t.length / n + 6; for (const v of t.split(" ")) { const j = l.length - 1; if (l[j] && l[j].length + v.length > most) l.push(v); else l[j] = (l[j] + " " + v).trim(); } return l; };
  let rows = [parts.join(". ")]; if (fit(rows) < 3) rows = parts; for (let n = 2; fit(rows) < 2.4 && n < 4; n++) rows = parts.flatMap((t) => (fit([t]) < 2.4 ? wrap(t, n) : [t])); const z = fit(rows);
  wide("", z); g.save(); g.translate((w * k) / 2, (h * k) / 2); g.rotate(-a); g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = z * k * 0.2; g.strokeStyle = "rgba(255,255,255,.42)"; g.fillStyle = "rgba(20,20,60,.6)";
  const lead = z * 1.25, step = rows.length * lead + Math.max(8, h / 5), far = Math.ceil(Math.hypot(w, h) / 2 / step);
  for (let n = -far; n <= far; n++) rows.forEach((t, i) => { const y = (n * step + (i - (rows.length - 1) / 2) * lead) * k; g.strokeText(t, 0, y); g.fillText(t, 0, y); }); g.restore();
}
const upright = (s) => { const { w, h } = shape(s.quad, s.src.width, s.src.height); return s.rot % 2 ? w > h : h > w; };
async function makePdf(list, o, progress) {
  const size = sizeOf(o), at = layout(list.map(upright), size), P = await L.lib(), doc = await P.PDFDocument.create(), u = 72 / 25.4, page = doc.addPage([A4[0] * u, A4[1] * u]);
  for (const [i, s] of list.entries()) {
    progress(i / list.length, `Setting side ${i + 1} of ${list.length}`); await tick(); const r = at[i], q = s.quad.map(([x, y]) => [x * s.src.width, y * s.src.height]), px = Math.max(...q.map((p, j) => Math.hypot(p[0] - q[(j + 1) % 4][0], p[1] - q[(j + 1) % 4][1])));
    const im = await embedPic(doc, await toBytes(face(s, r, Math.min(16, Math.max(12, px / Math.max(r.w, r.h))), o), "image/jpeg", 0.88)); page.drawImage(im, { x: r.x * u, y: (A4[1] - r.y - r.h) * u, width: r.w * u, height: r.h * u });
  }
  doc.setTitle("Card copy"); doc.setCreator("PDFBachat"); return savePdf(doc);
}

/* ---------- The tool ---------- */
const card = { mount(root) {
  const side = [null, null], slots = SIDES.map((n) => el("section.cd-side", { "aria-label": n })), m = meter(), work = meter(), res = el("div.plate.out", { hidden: true }), d = new Date(), today = [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((n) => String(n).padStart(2, "0")).join("-");
  const open = [false, false]; let want = null, stream = null, camFor = 0, wait, wait2;
  const f = fields([
    { id: "size", label: "Card size", type: "select", options: [["id1", "Standard card"], ["own", "Type the size"]], hint: "Bank cards and most plastic cards are standard: 85.60 × 53.98 mm." },
    { id: "w", label: "Width in mm", type: "number", step: "any", placeholder: "85.6", show: (o) => o.size === "own" }, { id: "h", label: "Height in mm", type: "number", step: "any", placeholder: "54", show: (o) => o.size === "own" },
    { id: "look", label: "Colour or grey", type: "select", options: [["colour", "Colour"], ["grey", "Grey"]] },
    { id: "line", label: "Write who the copy is for across it", type: "check", def: true, hint: "This makes the copy awkward to use anywhere else. It discourages misuse but cannot prevent it." },
    { id: "who", label: "Who is the copy for?", type: "text", placeholder: "Name of the bank, office or person", show: (o) => o.line }, { id: "why", label: "What is it for?", type: "text", placeholder: "Opening an account", show: (o) => o.line }, { id: "day", label: "Date", type: "date", def: today, show: (o) => o.line },
  ], (_, id) => { if (/^(size|w|h)$/.test(id)) { clearTimeout(wait2); wait2 = setTimeout(() => { for (const s of side) if (s && !s.moved) seek(s); draw(); }, 350); } show(); });
  for (const i of f.box.querySelectorAll("input[type=text]")) i.maxLength = 80;
  const dz = dropzone({ accept: "image/*,.pdf", multi: true, label: "Choose photos", onfiles: take }), page = el("canvas.cd-page", { role: "img" }), say = el("p.small", { role: "status" }), go = button("Make PDF", make, "", { disabled: true });
  const video = el("video", { playsinline: true, muted: true, autoplay: true, "aria-label": "Camera picture" }), camSay = el("b", { role: "status" }), cam = el("div.cd-cam", { hidden: true }, camSay, el("div.cd-view", {}, video, el("i")), el("p.acts", {}, button("Take photo", shoot, ""), button("Close camera", closeCam, ".ghost")));
  const proof = el("section.step", { hidden: true }, el("h2", {}, "3. Check the page"), page, say);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Photos of the card"), el("p.small", {}, "Add the front, then the back. You can pick both at once. A plain table in a different colour helps us find the edges."), dz.box, m.box, cam, el("div.cd-pair", {}, slots)), el("section.step", {}, el("h2", {}, "2. Options"), f.box), proof, el("section.step.run", {}, el("p.acts", {}, go), work.box)), res);

  /* Adding a side */
  const size = () => { try { return sizeOf(f.val); } catch { return ID1; } };
  function seek(s) { const q = findCard(s.src, size()); s.found = !!q; s.quad = q || guess(s.src, size()); s.moved = false; }
  function add(i, im, w, h) { const k = Math.min(1, 3200 / Math.max(w, h)), c = el("canvas"); c.width = Math.max(8, Math.round(w * k)); c.height = Math.max(8, Math.round(h * k)); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); const s = { src: c, rot: 0 }; seek(s); side[i] = s; }
  async function take(files) {
    const to = want == null ? [0, 1].filter((i) => !side[i]) : [want, ...[0, 1].filter((i) => i !== want && !side[i])]; want = null; if (!to.length) return toast("Both sides have a photo already. Use Replace photo on the side you want to change.");
    let left = 0; await job(m, null, async (p) => {
      for (const x of files) {
        if (!to.length) { left++; continue; } p(0.4, `Looking for the card in “${x.name}”`); await tick();
        if (!x.pdf) { const im = await loadImage(x.file || new Blob([x.bytes], { type: x.type })); if (!im.naturalWidth) throw new UserError(`“${x.name}” has no size, so it cannot be used here.`); add(to[0], im, im.naturalWidth, im.naturalHeight); to.shift(); draw(); continue; }
        const js = await openJs(x.bytes); try { for (let n = 1; n <= js.numPages; n++) { if (!to.length) { left++; break; } const pg = await js.getPage(n), b = pg.getViewport({ scale: 1 }), c = await render(pg, { scale: 3200 / Math.max(b.width, b.height) }); add(to.shift(), c, c.width, c.height); draw(); } } finally { await js.loadingTask.destroy(); }
      }
    });
    draw(); if (left) toast("A card has two sides, so the rest was left out.");
  }
  const pick = (i) => { want = i; dz.inp.click(); }; dz.inp.addEventListener("cancel", () => (want = null));
  slots.forEach((b, i) => { b.addEventListener("dragover", (e) => { e.preventDefault(); b.classList.add("over"); }); b.addEventListener("dragleave", () => b.classList.remove("over")); b.addEventListener("drop", (e) => { e.preventDefault(); e.stopPropagation(); b.classList.remove("over"); if (e.dataTransfer.files.length) { want = i; dz.take(e.dataTransfer.files); } }); });

  /* Camera */
  async function openCam(i) {
    camFor = i; camSay.textContent = `Now the ${SIDES[i].toLowerCase()}. Fill the frame with the card.`; if (stream) return cam.scrollIntoView({ block: "center" });
    if (!navigator.mediaDevices?.getUserMedia) return toast("This browser gives no access to a camera here. Take a photo with the camera app and choose it instead.");
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: "environment" }, width: { ideal: 3840 }, height: { ideal: 2160 } } }); } catch (e) { return toast(e.name === "NotAllowedError" ? "This site may not use the camera yet. Give permission from the address bar and try again." : e.name === "NotFoundError" ? "This device has no camera we can use." : "The camera could not be started. Another app may be using it."); }
    video.srcObject = stream; cam.hidden = false; busy(true); await video.play().catch(() => {}); cam.scrollIntoView({ block: "center" });
  }
  function shoot() { if (!video.videoWidth) return; add(camFor, video, video.videoWidth, video.videoHeight); draw(); const n = side.indexOf(null); if (n < 0) { closeCam(); slots[camFor].scrollIntoView({ block: "nearest" }); } else openCam(n); }
  function closeCam() { stream?.getTracks().forEach((t) => t.stop()); stream = null; video.srcObject = null; cam.hidden = true; }
  addEventListener("pagehide", closeCam);

  /* The two sides */
  function draw() { side.forEach((s, i) => (s ? edit(s, i) : empty(i))); dz.box.hidden = side.every(Boolean); busy(side.some(Boolean)); show(); }
  const empty = (i) => { slots[i].classList.add("none"); put(slots[i], el("h3", {}, SIDES[i]), el("p.small", {}, "No photo yet."), el("div.tools", {}, button("Choose photo", () => pick(i), ".ghost.small", { "aria-label": `Choose a photo of the ${SIDES[i].toLowerCase()}` }), button("Use the camera", () => openCam(i), ".ghost.small", { "aria-label": `Use the camera for the ${SIDES[i].toLowerCase()}` }))); };
  function edit(s, i) {
    const NS = "http://www.w3.org/2000/svg", poly = document.createElementNS(NS, "polygon"), svg = document.createElementNS(NS, "svg"), k = Math.min(1, 1000 / Math.max(s.src.width, s.src.height)), view = canvasOf(s.src, s.src.width * k, s.src.height * k), lens = el("canvas.cd-lens", { hidden: true, width: 132, height: 132, "aria-hidden": "true" }), note = el("p.small", { role: "status" }), shot = el("div.cd-shot"), n = SIDES[i];
    svg.setAttribute("viewBox", "0 0 1 1"); svg.setAttribute("preserveAspectRatio", "none"); svg.setAttribute("aria-hidden", "true"); svg.append(poly); view.setAttribute("role", "img"); view.setAttribute("aria-label", `Your photo of the ${n.toLowerCase()}`); let t;
    const place = () => { poly.setAttribute("points", s.quad.map((q) => q.join(",")).join(" ")); hs.forEach((h, j) => { h.style.left = s.quad[j][0] * 100 + "%"; h.style.top = s.quad[j][1] * 100 + "%"; }); };
    const fresh = () => { place(); show(); clearTimeout(t); t = setTimeout(() => {
      try { const e = off(s.src, s.quad, size()), up = develop({ src: s.src, quad: s.quad, rot: s.rot, filter: "photo" }, 700); up.setAttribute("role", "img"); up.setAttribute("aria-label", `${n}, straightened`); put(shot, up);
        note.className = e > 0.13 ? "small bad" : "small"; note.textContent = e > 0.13 ? "The marked shape is not the shape of this card, so the copy will look stretched. Move the corners, or check the card size." : s.moved ? "Corners set by you." : s.found ? "Edges found. Check the corners and move any that are off." : s.quad === FULL ? "This picture is cut to the card already, so all of it is used." : "No clear edges were found. Move the four corners to the corners of the card."; } catch (e) { put(shot, el("p.bad", {}, e.message)); } }, 80); };
    const set = (j, x, y) => { const q = s.quad.map((a) => [...a]); q[j] = [Math.min(1, Math.max(0, x)), Math.min(1, Math.max(0, y))]; for (let b = 0; b < 4; b++) { const A = q[b], B = q[(b + 1) % 4], C = q[(b + 2) % 4]; if ((B[0] - A[0]) * (C[1] - B[1]) - (B[1] - A[1]) * (C[0] - B[0]) < 0.002) return; } s.quad = q; s.moved = true; fresh(); };
    const zoom = (j) => { const [x, y] = s.quad[j], g = lens.getContext("2d"), z = Math.max(s.src.width, s.src.height) / 16; lens.hidden = false; lens.classList.toggle("far", x < 0.5 && y < 0.55); g.fillStyle = "#222"; g.fillRect(0, 0, 132, 132); g.drawImage(s.src, x * s.src.width - z / 2, y * s.src.height - z / 2, z, z, 0, 0, 132, 132); g.strokeStyle = "#FF6A2B"; g.lineWidth = 2; g.beginPath(); for (const v of [s.quad[(j + 3) % 4], s.quad[(j + 1) % 4]]) { g.moveTo(66, 66); g.lineTo(66 + ((v[0] - x) * s.src.width * 132) / z, 66 + ((v[1] - y) * s.src.height * 132) / z); } g.stroke(); };
    const hs = ["Top left", "Top right", "Bottom right", "Bottom left"].map((c, j) => el("button.cd-h", { type: "button", "aria-label": `${n}: ${c.toLowerCase()} corner. Use the arrow keys to move it`, onblur: () => (lens.hidden = true),
      onpointerdown: (e) => { e.preventDefault(); const h = e.currentTarget, r = box.getBoundingClientRect(), dx = e.clientX - r.left - s.quad[j][0] * r.width, dy = e.clientY - r.top - s.quad[j][1] * r.height; h.focus(); h.setPointerCapture(e.pointerId); zoom(j); h.onpointermove = (v) => { const r = box.getBoundingClientRect(); set(j, (v.clientX - r.left - dx) / r.width, (v.clientY - r.top - dy) / r.height); zoom(j); }; h.onpointerup = h.onpointercancel = () => { h.onpointermove = null; lens.hidden = true; }; },
      onkeydown: (e) => { const v = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!v) return; e.preventDefault(); const u = e.shiftKey ? 0.03 : 0.003; set(j, s.quad[j][0] + v[0] * u, s.quad[j][1] + v[1] * u); zoom(j); } })), box = el("div.cd-edit", {}, view, svg, hs, lens);
    const b = (label, fn) => button(label, fn, ".ghost.small", { "aria-label": `${label}: ${n.toLowerCase()}` }), turn = (r) => { s.rot = (s.rot + r) % 4; fresh(); };
    slots[i].classList.remove("none"); put(slots[i], el("h3", {}, n), box, note, shot, el("div.tools", {}, b("Turn", () => turn(1)), b("Replace photo", () => pick(i))), el("details.cd-more", { open: open[i], ontoggle: (e) => (open[i] = e.currentTarget.open) }, el("summary", {}, "More ways to adjust"), el("div.tools", {}, b("Turn left", () => turn(3)), b("Find edges", () => { seek(s); fresh(); }), b("Whole photo", () => { s.quad = FULL; s.moved = true; fresh(); }), b("Swap sides", () => { side.reverse(); open.reverse(); draw(); slots[1 - i].querySelector(".cd-swap")?.focus(); }), b("Remove", () => { side[i] = null; draw(); slots[i].querySelector("button").focus(); }))));
    [...slots[i].querySelectorAll("button")].find((x) => x.textContent === "Swap sides").classList.add("cd-swap"); fresh();
  }

  /* The page as it will be saved */
  function show() {
    res.hidden = true; const list = side.filter(Boolean); go.disabled = !list.length; proof.hidden = !list.length; clearTimeout(wait); if (!list.length) return;
    wait = setTimeout(() => {
      const k = 4, g = page.getContext("2d"); page.width = A4[0] * k; page.height = A4[1] * k; g.fillStyle = "#fff"; g.fillRect(0, 0, page.width, page.height); say.className = "small";
      try { const at = layout(list.map(upright), sizeOf(f.val)); at.forEach((r, i) => g.drawImage(face(list[i], r, 8, f.val), r.x * k, r.y * k, r.w * k, r.h * k)); page.hidden = false; const what = list.length > 1 ? "Front above back" : `Only the ${SIDES[side.findIndex(Boolean)].toLowerCase()} so far`; page.setAttribute("aria-label", `The A4 page. ${what}.` + (lined(f.val) ? ` Written across it: ${lineOf(f.val)}` : "")); say.textContent = `${what}, ${at.map((r) => `${+r.w.toFixed(2)} × ${+r.h.toFixed(2)} mm`).filter((t, i, a) => a.indexOf(t) === i).join(" and ")} on A4.` + (f.val.line && !lined(f.val) ? " Nothing is written across it yet. Type who the copy is for in step 2." : ""); } catch (e) { page.hidden = true; say.className = "small bad"; say.textContent = e.message; }
    }, 120);
  }
  async function make() { await job(work, go, async (p) => { closeCam(); const list = side.filter(Boolean), bytes = await makePdf(list, f.val, p); results(res, [out("card-copy.pdf", bytes)], { note: (list.length < 2 ? `Only the ${SIDES[side.findIndex(Boolean)].toLowerCase()} is on this page. ` : "") + "When you print, choose Actual size or 100%, not Fit to page, or the card will not come out at its real size." }); }); }
  draw(); return { take: dz.take };
} };
export default { "both-sides": card };
