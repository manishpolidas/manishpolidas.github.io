// What differs between two versions besides the words: pictures, stamps, signatures and lines (by look), the names of table cells, how the words are written, and facts about the files. Used by compare.js. Look: differs.css, names start with dfr-.
// A false alarm is worse here than a missed speck: places are lined up by the words around them, and small shifts, soft edges and packed pictures do not count.
import { L, el, render, tick, plural } from "./core.js";
import { until } from "./stop.js";
import { paper, pageWords } from "./facts.js";
import { dayWay } from "./langs.js";

export const GROUPS = [["key", "Amounts, dates and “not”"], ["words", "Other words"], ["cells", "Tables"], ["misread", "Maybe misread by OCR"], ["pages", "Pages and page numbers"], ["look", "Pictures, stamps and signatures"], ["form", "Font, colour, size and place"], ["facts", "Facts about the files"]];
const cut = (s, n = 90) => (s.length > n ? s.slice(0, n).trimEnd() + "…" : s), same = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase();

/* ---------- Tables ---------- */
/** The cell of a word, by the first cell of its row and the head of its column. Only what stands there once is taken as a name. */
function cellOf(f, w) {
  const u = f.units[w.u], t = u?.tab; if (!t) return null; const c = w.c ?? 0, once = (l, s) => s && l.filter((x) => same(x, s)).length === 1, row = t.rows[u.r]?.[0] || "", col = t.head && u.r ? t.rows[0][c] || "" : "";
  return { key: w.u + ":" + c, u: w.u, c, row: c && (u.r || !t.head) && once(t.rows.map((r) => r[0] || ""), row) ? row : "", col: once(t.rows[0], col) ? col : "", head: !u.r && t.head };
}
/** Puts .cell on each change that lies in a table: "Row “Rent”, column “Per month”", or "" when it can not be named surely. */
export function nameCells(R, F, G) {
  for (const c of R.changes) {
    const of = (f, l) => { const m = new Map(); for (const w of l) { const k = cellOf(f, w); if (!k) return null; m.set(k.key, k); } return [...m.values()]; }, a = of(F, c.del), b = of(G, c.ins); if (!a || !b || (!a.length && !b.length)) continue;
    const l = [...a, ...b], one = (x) => new Set(x.map((k) => k.u)).size < 2, part = (k) => [k.row && `row “${cut(k.row, 40)}”`, k.col && `column “${cut(k.col, 40)}”`].filter(Boolean).join(", "); c.cell = "";
    if (a.length < 2 && b.length < 2) { const [x, y] = [a[0] || b[0], b[0] || a[0]]; c.cell = part({ row: same(x.row, y.row) ? y.row : "", col: same(x.col, y.col) ? y.col : "" }) || (x.head && y.head ? "head of the table" : ""); }
    else if (one(l) && (!a.length || !b.length) && l.length > 1) { const [f, w] = a.length ? [F, c.del[0]] : [G, c.ins[0]], t = f.units[w.u].tab.rows[f.units[w.u].r]; if (l.length === t.filter(Boolean).length) { c.whole = true; c.cell = t[0] ? `whole row “${cut(t[0], 40)}”` : "whole row"; } }
    c.cell = c.cell && c.cell[0].toUpperCase() + c.cell.slice(1);
  }
}
/** To which group a changed word belongs. */
export const groupOf = (c) => (c.misread ? "misread" : c.pageNo ? "pages" : c.flags.some((f) => f !== "look here") ? "key" : c.cell != null ? "cells" : "words");

/* ---------- Whole pages ---------- */
/** A page is only in one file when nearly all its words are. A page that came because the text grew is none: most of its words stand in the other file too. Puts R.pairs right where two pages were paired for a few common words. */
export function pagesOf(R, F, G) {
  const alone = [F, G].map((f, k) => { const all = new Map(), out = new Map(); for (const t of f.toks) if (t.q >= 0 && !t.still) all.set(t.p, (all.get(t.p) || 0) + 1); for (const c of R.changes) if (!c.mv) for (const t of k ? c.ins : c.del) if (t.q >= 0) out.set(t.p, (out.get(t.p) || 0) + 1); return (p) => (out.get(p) || 0) >= (all.get(p) || 0) * 0.85; }), res = [];
  const has = new Set(), l = []; for (const [a, b] of R.pairs) { if (a != null && b != null && alone[0](a) !== alone[1](b) && F.toks.length && G.toks.length) l.push(alone[0](a) ? [a, null] : [a, null, b]); else { l.push([a, b]); if (b != null) has.add(b); } }
  R.pairs = []; for (const [a, b, c] of l) R.pairs.push([a, b]); for (const b of G.dims.keys()) if (!has.has(b)) { has.add(b); let at = R.pairs.findIndex((p) => p[1] != null && p[1] > b); if (at < 0) at = R.pairs.length; R.pairs.splice(at, 0, [null, b]); }
  const free = new Set(R.pairs.filter((p) => p[0] == null).map((p) => p[1])); for (const p of R.pairs) if (p[0] != null && p[1] == null && !alone[0](p[0])) { const c = l.find((x) => x[0] === p[0])?.[2]; if (c != null && free.has(c) && !alone[1](c)) { R.pairs = R.pairs.filter((x) => !(x[0] == null && x[1] === c)); p[1] = c; free.delete(c); } }
  for (const [a, b] of R.pairs) if (a == null && alone[1](b)) res.push({ g: "pages", kind: "added", pa: null, pb: b, title: `Page ${b + 1} is only in the new file`, a: "", b: first(G, b), boxes: [] }); else if (b == null && alone[0](a)) res.push({ g: "pages", kind: "removed", pa: a, pb: null, title: `Page ${a + 1} is only in the old file`, a: first(F, a), b: "", boxes: [] });
  return res;
}
const first = (f, p) => cut(f.toks.filter((t) => t.p === p && t.q >= 0).slice(0, 16).map((t) => t.s).join(" "));

/* ---------- How the words are written ---------- */
const rgb = (c) => (/^#[0-9a-f]{6}/i.test(c || "") ? [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16)) : null);
const inkName = (c) => { const [r, g, b] = rgb(c), hi = Math.max(r, g, b), lo = Math.min(r, g, b); if (hi - lo < 32) return hi < 60 ? "black" : hi > 225 ? "white" : "grey"; const h = hi === r ? ((g - b) / (hi - lo) + 6) % 6 : hi === g ? (b - r) / (hi - lo) + 2 : (r - g) / (hi - lo) + 4, n = h < 0.4 || h > 5.6 ? "red" : h < 0.8 ? "orange" : h < 1.2 ? "yellow" : h < 2.6 ? "green" : h < 3.3 ? "turquoise" : h < 4.4 ? "blue" : h < 5 ? "purple" : "pink"; return hi < 120 ? "dark " + n : n; };
/** Same words, another font, size, weight or colour. What changed in nearly the whole file is said once. */
export function stylesOf(R) {
  const all = R.ops.filter((h) => h.t === "same" && h.o?.st && h.n?.st), res = [], count = new Map(), say = (o, n) => {
    const l = [], [a, b] = [o.st, n.st], x = rgb(a.color), y = rgb(b.color), k = b.size / a.size;
    if (a.bold !== b.bold) l.push(b.bold ? "now bold" : "no longer bold"); if (a.italic !== b.italic) l.push(b.italic ? "now slanted" : "no longer slanted"); if (x && y && Math.max(...x.map((v, i) => Math.abs(v - y[i]))) > 48) { const p = inkName(a.color), q = inkName(b.color); l.push(p === q ? `another ${p}` : `${p}, now ${q}`); }
    if (Math.abs(b.size - a.size) > 0.6 && Math.abs(k - 1) > 0.05) l.push(`size ${+a.size.toFixed(1)}, now ${+b.size.toFixed(1)}`); if (a.font && b.font && a.font !== b.font) l.push(`${a.font}, now ${b.font}`); else if (a.fam !== b.fam) l.push(`${FAMS[a.fam]}, now ${FAMS[b.fam]}`); return l;
  };
  for (const h of all) { h.say = say(h.o, h.n); for (const s of h.say) count.set(s, (count.get(s) || 0) + 1); }
  const wide = new Set([...count].filter(([, n]) => n > 30 && n > all.length * 0.6).map((x) => x[0])); for (const s of wide) res.push({ g: "form", kind: "changed", pa: null, pb: null, title: `In most of the file: ${s}`, a: "", b: "", boxes: [] });
  let cur = null, was = -1; R.ops.forEach((h, i) => {
    const l = (h.say || []).filter((s) => !wide.has(s)), k = l.join("; "); delete h.say; if (h.t !== "same" || !k) return; const fresh = !cur || cur.k !== k || cur.pb !== h.n.p || i - was > 1 || h.n.u !== cur.u; was = i;
    if (fresh) { cur = { g: "form", kind: "changed", k, u: h.n.u, pa: h.o.p, pb: h.n.p, title: k[0].toUpperCase() + k.slice(1), a: "", b: "", boxes: [], ws: [] }; res.push(cur); } cur.ws.push((h.n.sp && cur.ws.length ? " " : "") + h.n.s); for (const [s, t] of [[0, h.o], [1, h.n]]) for (const b of t.boxes) cur.boxes.push([s, t.p, b.x, b.y, b.w, b.h]);
  });
  for (const r of res) if (r.ws) { r.b = r.ws.join(""); delete r.ws; } return res.slice(0, 600);
}
const FAMS = { sans: "Plain letters", serif: "Letters with feet", mono: "Typewriter letters" };

/* ---------- Pictures of the pages without their words ---------- */
const INK = 36, CELL = 4, NEAR = 2;
/** Dots of a page without its words. The words in stamps and notes stay, those in form boxes are words. */
async function bare(pg, z) {
  const { OPS: O } = await L.js(), box = new Set((await pg.getAnnotations().catch(() => [])).filter((a) => a.subtype === "Widget").map((a) => a.id)), hide = []; let done = 0, mark = false, last = null;
  const keep = (i, ol) => { if (ol !== last) { last = ol; done = 0; hide.length = 0; mark = false; } for (; done <= i; done++) { const f = ol.fnArray[done]; if (f === O.beginAnnotation) mark = !box.has(ol.argsArray[done][0]); else if (f === O.endAnnotation) mark = false; hide.push(!mark && f >= 44 && f <= 47); } return !hide[i]; };
  const c = await render(pg, { scale: z, noText: keep, max: 9e6 }), g = c.getContext("2d", { willReadFrequently: true }), r = { W: c.width, H: c.height, d: g.getImageData(0, 0, c.width, c.height).data }; c.width = c.height = 0; return parts(r);
}
/** Finds what stands together: kind 1 pictures and drawings, 2 and 3 thin straight lines. */
function parts(P) {
  const { W, H, d } = P, n = W * H, k = new Uint8Array(n), hr = new Uint16Array(n), vr = new Uint16Array(n); for (let i = 0; i < n; i++) if (255 - Math.min(d[4 * i], d[4 * i + 1], d[4 * i + 2]) > INK) k[i] = 1;
  for (let y = 0; y < H; y++) for (let x = 0, o = y * W; x < W; x++) if (k[o + x]) { let e = x; while (e < W && k[o + e]) e++; hr.fill(e - x, o + x, o + e); x = e; }
  for (let x = 0; x < W; x++) for (let y = 0; y < H; y++) if (k[y * W + x]) { let e = y; while (e < H && k[e * W + x]) e++; for (let v = y; v < e; v++) vr[v * W + x] = e - y; y = e; }
  const thin = new Uint8Array(n); for (let i = 0; i < n; i++) if (k[i]) thin[i] = Math.min(hr[i], vr[i]) < 5 ? 1 : 0; for (let y = 3; y < H - 3; y++) for (let x = 3, i = y * W + 3; x < W - 3; x++, i++) if (k[i] && !thin[i]) { const v = d[4 * i + 1]; if (Math.min(d[4 * (i - 3) + 1], d[4 * (i + 3) + 1]) - v > 30 || Math.min(d[4 * (i - 3 * W) + 1], d[4 * (i + 3 * W) + 1]) - v > 30) thin[i] = 1; } P.thin = thin; for (let i = 0; i < n; i++) if (k[i]) k[i] = hr[i] >= 24 && vr[i] <= 5 ? 2 : vr[i] >= 24 && hr[i] <= 5 ? 3 : 1;
  P.k = k; P.w = Math.ceil(W / CELL); P.h = Math.ceil(H / CELL); P.list = [1, 2, 3].flatMap((q) => together(P, q, (i) => k[i] === q, q === 1 ? NEAR : 1)); return P;
}
/** Cells of dots that touch or nearly touch. -> [{q, x, y, x2, y2, n, cells}] in dots */
function together(P, q, on, reach, few = 1) {
  const { W, H, w, h } = P, c = new Uint8Array(w * h), res = []; for (let y = 0; y < H; y++) for (let x = 0, o = y * W, r = (y >> 2) * w; x < W; x++) if (on(o + x)) c[r + (x >> 2)]++;
  const seen = new Uint8Array(w * h); for (let s = 0; s < c.length; s++) { if (c[s] < few || seen[s]) continue; const st = [s], cells = []; seen[s] = 1; let n = 0, x0 = w, y0 = h, x1 = 0, y1 = 0; while (st.length) { const i = st.pop(), X = i % w, Y = (i / w) | 0; cells.push(i); n += c[i]; if (X < x0) x0 = X; if (X > x1) x1 = X; if (Y < y0) y0 = Y; if (Y > y1) y1 = Y; for (let b = -reach; b <= reach; b++) for (let a = -reach; a <= reach; a++) { const u = X + a, v = Y + b; if (u < 0 || v < 0 || u >= w || v >= h) continue; const j = v * w + u; if (c[j] >= few && !seen[j]) { seen[j] = 1; st.push(j); } } } res.push({ q, n, cells, x: x0 * CELL, y: y0 * CELL, x2: Math.min(W, (x1 + 1) * CELL), y2: Math.min(H, (y1 + 1) * CELL) }); }
  return res;
}
/** The dots of one part of A that B does not have at the same place, moved by dx, dy. */
function missing(A, q, B, dx, dy, tol) {
  const { W, H, d, k, w, thin } = A, e = B.d, bad = [], far = (i, j) => Math.max(Math.abs(d[i] - e[j]), Math.abs(d[i + 1] - e[j + 1]), Math.abs(d[i + 2] - e[j + 2])), at = (x, y) => (x < 0 || y < 0 || x >= B.W || y >= B.H ? -1 : (y * B.W + x) * 4), pts = []; let all = 0;
  const each = (fn) => { for (const c of q.cells) { const X = (c % w) * CELL, Y = ((c / w) | 0) * CELL; for (let y = Y; y < Math.min(H, Y + CELL); y++) for (let x = X; x < Math.min(W, X + CELL); x++) if (k[y * W + x] === q.q || (q.sub && k[y * W + x])) fn(x, y); } };
  const st = Math.max(1, Math.floor(q.n / 500)); each((x, y) => { if (all++ % st === 0) pts.push([x, y]); }); let best = [Infinity, dx, dy];
  for (let r = 0; r < 49; r++) { const u = dx + [0, -1, 1, -2, 2, -3, 3][r % 7], v = dy + [0, -1, 1, -2, 2, -3, 3][(r / 7) | 0]; let s = 0; for (const [x, y] of pts) { const j = at(x + u, y + v); s += Math.min(120, j < 0 ? 120 : far((y * W + x) * 4, j)); if (s >= best[0]) break; } if (s < best[0]) best = [s, u, v]; }
  [, dx, dy] = best; each((x, y) => { // Edges are drawn softer or harder by each program: a dot is fine when its colour lies between those around the same place, or when a thin line is there but paler.
    const i = (y * W + x) * 4; for (let c = 0; c < 3; c++) { let lo = 255, hi = 0; for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) { const j = at(x + dx + a, y + dy + b), v = j < 0 ? 255 : e[j + c]; if (v < lo) lo = v; if (v > hi) hi = v; } const v = 255 - d[i + c], ink = 255 - lo; if (v > Math.max(ink + tol, thin[y * W + x] ? ink * 2.5 : 0) || v < 255 - hi - tol) { bad.push(y * W + x); return; } } }); return { bad, share: bad.length / (all || 1), dx, dy, all };
}
/** A small grey picture of a part, to know it again at another place or in another size. */
function thumb(P, q) {
  const G = 24, t = new Float32Array(G * G), w = q.x2 - q.x, h = q.y2 - q.y, n = new Uint32Array(G * G); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = ((q.y + y) * P.W + q.x + x) * 4, o = Math.min(G - 1, ((y * G) / h) | 0) * G + Math.min(G - 1, ((x * G) / w) | 0); t[o] += 255 - (P.d[i] * 0.3 + P.d[i + 1] * 0.59 + P.d[i + 2] * 0.11); n[o]++; }
  let m = 0, s = 0; for (let i = 0; i < t.length; i++) m += (t[i] = n[i] ? t[i] / n[i] : 0); m /= t.length; for (let i = 0; i < t.length; i++) { t[i] -= m; s += t[i] ** 2; } s = Math.sqrt(s) || 1; for (let i = 0; i < t.length; i++) t[i] /= s; return { t, a: w / h, m };
}
const alike = (a, b) => { if (Math.abs(Math.log(a.a / b.a)) > 0.12 || Math.abs(a.m - b.m) > 20) return 0; let s = 0; for (let i = 0; i < a.t.length; i++) s += a.t[i] * b.t[i]; return s; };
const plainArea = (P, q) => { const i0 = q.cells[q.cells.length >> 1], at = (i) => (Math.min(P.H - 1, ((i / P.w) | 0) * CELL + 2) * P.W + Math.min(P.W - 1, (i % P.w) * CELL + 2)) * 4, o = at(i0); let n = 0; for (const i of q.cells) { const j = at(i); if ([0, 1, 2].every((c) => Math.abs(P.d[o + c] - P.d[j + c]) < 12)) n++; } return n > q.cells.length * 0.9 && q.n > (q.x2 - q.x) * (q.y2 - q.y) * 0.8; };

/* ---------- By look ---------- */
const meets = (a, b, by = 0) => a.x < b.x2 + by && a.x2 > b.x - by && a.y < b.y2 + by && a.y2 > b.y - by, SIGN = /sign|unterschr|firma|assinat|podpis|подпис|हस्ताक्षर|সাক্ষর|স্বাক্ষর|توقيع|署名|签名|簽名|서명/iu;
/** How much larger everything is in the new file: 1, or another size when a page was fitted to other paper. */
function growth(R) {
  const by = new Map(), l = []; for (const h of R.ops) if (h.t === "same" && h.o?.boxes[0] && h.n?.boxes[0]) { const k = h.o.p + "," + h.n.p; (by.get(k) || by.set(k, []).get(k)).push([h.o.boxes[0], h.n.boxes[0]]); }
  for (const p of by.values()) { if (p.length < 20) continue; const span = (n, c) => { const v = p.map((x) => x[n][c]); let a = 0, b = 0; v.forEach((q, i) => { if (p[i][0][c] < p[a][0][c]) a = i; if (p[i][0][c] > p[b][0][c]) b = i; }); return v[b] - v[a]; }, x = span(1, "x") / span(0, "x"), y = span(1, "y") / span(0, "y"); l.push(Math.abs(x / y - 1) < 0.012 ? y : 1); }
  l.sort((a, b) => a - b); const k = l[l.length >> 1] || 1; return Math.abs(k - 1) > 0.01 && k > 0.4 && k < 2.5 && l.filter((v) => Math.abs(v / k - 1) < 0.01).length > l.length * 0.6 ? k : 1;
}
/** W: both files as read by readBoth(). -> one(pair): what it found there, end(): what only stands elsewhere, pair(): for scans without words. */
export function looker(W, R, tol) {
  const Zm = Math.min(1.5, Math.sqrt(3.2e6 / Math.max(1, ...W.flatMap((f) => f.dims.map((d) => d.w * d.h))))), grown = growth(R), zs = [Zm, Zm / grown], kept = [new Map(), new Map()], changed = [new Set(R.changes.flatMap((c) => c.del)), new Set(R.changes.flatMap((c) => c.ins))], toks = W.map((f) => { const m = new Map(); for (const t of f.toks) if (t.boxes.length) (m.get(t.p) || m.set(t.p, []).get(t.p)).push(t); return m; });
  // Where each unchanged word went: the picture beside it went the same way.
  const went = [new Map(), new Map()]; for (const h of R.ops) if (h.t === "same" && h.o?.boxes[0] && h.n?.boxes[0]) for (const [k, s, t] of [[0, h.o, h.n], [1, h.n, h.o]]) (went[k].get(s.p) || went[k].set(s.p, []).get(s.p)).push([s.boxes[0], t.p, t.boxes[0].x * zs[1 - k] - s.boxes[0].x * zs[k], t.boxes[0].y * zs[1 - k] - s.boxes[0].y * zs[k]]);
  const pageOf = async (k, n) => { const m = kept[k]; let x = m.get(n); if (x) { m.delete(n); m.set(n, x); return x; } x = await bare(W[k].pg[n], zs[k]); W[k].pg[n].cleanup(); m.set(n, x); if (m.size > 4) m.delete(m.keys().next().value); return x; };
  const words = (k, p) => (toks[k].get(p) || []), touched = (k, p, b, by) => { const q = { x: b.x / zs[k], y: b.y / zs[k], x2: b.x2 / zs[k], y2: b.y2 / zs[k] }; return words(k, p).some((t) => changed[k].has(t) && t.boxes.some((w) => meets(q, { x: w.x, y: w.y, x2: w.x + w.w, y2: w.y + w.h }, by))); };
  /** Pages and shifts where a part may stand now, the likeliest first. */
  function places(k, p, to, q) {
    const l = went[k].get(p) || [], x = (q.x + q.x2) / 2 / zs[k], y0 = q.y / zs[k], y1 = q.y2 / zs[k], far = ([b]) => Math.max(0, b.y - y1, y0 - b.y - b.h) + Math.abs(b.x + b.w / 2 - x) * 0.15, n = []; let up = null, dn = null; for (const e of l) { const f = far(e); if (e[0].y + e[0].h / 2 < (y0 + y1) / 2) { if (!up || f < up[0]) up = [f, e]; } else if (!dn || f < dn[0]) dn = [f, e]; }
    for (const e of [[0, [null, to, 0, 0]], ...[up, dn].filter(Boolean).sort((a, b) => a[0] - b[0])]) { const [, [, t, dx, dy]] = e, v = [t, Math.round(dx), Math.round(dy)]; if (t != null && !n.some((z) => z[0] === t && Math.abs(z[1] - v[1]) < 2 && Math.abs(z[2] - v[2]) < 2)) n.push(v); } return n;
  }
  /** Parts of page p that the other file does not have: whole ones, or the places in them that differ. */
  async function lone(k, p, to) {
    const A = await pageOf(k, p), res = []; let n = 0; const list = A.list.sort((a, b) => b.n - a.n).slice(0, 1500);
    for (const q of list) {
      if (q.q === 1 && Math.max(q.x2 - q.x, q.y2 - q.y) < 7 * Zm) continue; if (n++ % 40 === 39) await tick();
      let best = null; for (const [t, dx, dy] of places(k, p, to, q)) { const B = await pageOf(1 - k, t), r = missing(A, q, B, dx, dy, tol); r.to = t; if (!best || r.bad.length < best.bad.length) best = r; if (r.share < 0.01) break; } if (!best) continue;
      if (q.q > 1) { if (best.share > 0.3 && best.bad.length > 24) res.push({ ...q, p, k, rule: true, m: best, whole: true }); continue; }
      const holes = async (r, deep) => { const s = new Uint8Array(A.W * A.H); for (const i of r.bad) s[i] = 1; const out = []; for (const h of together(A, 1, (i) => s[i], NEAR, 3)) { if (h.n < 26 || Math.max(h.x2 - h.x, h.y2 - h.y) < 5 * Zm) continue; let ok = false; h.sub = true; if (deep) for (const [t, dx, dy] of places(k, p, to, h)) { const u = missing(A, h, await pageOf(1 - k, t), dx, dy, tol); if (u.share < 0.15) { ok = true; break; } } if (!ok) out.push(h); } return out; };
      if (best.bad.length < 26) continue; const hs = await holes(best, true); if (!hs.length) continue; const lost = hs.reduce((s, h) => s + h.n, 0);
      if (best.share > 0.55 && lost > q.n * 0.5) res.push({ ...q, p, k, m: best, whole: true, flat: plainArea(A, q), th: thumb(A, q) }); else for (const h of hs) res.push({ ...h, p, k, m: best, flat: plainArea(A, h) });
    } return res;
  }
  const near = (k, p, q) => { let m = null, d = 60; const by = words(k, p).filter((t) => SIGN.test(t.s) && meets({ x: q.x / zs[k] - 130, y: q.y / zs[k] - 26, x2: q.x2 / zs[k] + 40, y2: q.y2 / zs[k] + 26 }, { x: t.boxes[0].x, y: t.boxes[0].y, x2: t.boxes[0].x + t.boxes[0].w, y2: t.boxes[0].y + t.boxes[0].h })); const X = (q.x + q.x2) / 2 / zs[k], Y = (q.y + q.y2) / 2 / zs[k]; if (by.length) d = 400; for (const t of by.length ? by : words(k, p)) { const b = t.boxes[0], v = Math.max(0, b.y - q.y2 / zs[k], q.y / zs[k] - b.y - b.h) * 1.5 + Math.max(0, b.x - q.x2 / zs[k], q.x / zs[k] - b.x - b.w) + Math.abs(b.x + b.w / 2 - X) * 0.05 + Math.abs(b.y + b.h / 2 - Y) * 0.05; if (v < d && /[\p{L}\p{N}]/u.test(t.s)) { d = v; m = t; } } if (!m) return ""; const y = m.boxes[0].y, l = words(k, p).filter((t) => Math.abs(t.boxes[0].y - y) < m.boxes[0].h * 0.5 && t.u === m.u && (t.c ?? 0) === (m.c ?? 0)), i = l.indexOf(m), a = Math.max(0, Math.min(i - 3, l.length - 7)); return l.slice(a, a + 7).map((t, n) => (n && t.sp ? " " : "") + t.s).join("").replace(/\s*_{3,}\s*/g, " ").trim(); };
  const NAMES = { Stamp: "Stamp", Ink: "Drawing with a pen", Highlight: "Highlighted words", StrikeOut: "Crossed out words", Underline: "Line under words", FreeText: "Typed note", Text: "Note", Line: "Drawn line", Square: "Drawn frame", Circle: "Drawn circle", Polygon: "Drawing", PolyLine: "Drawing", FileAttachment: "Attached file sign", Caret: "Mark" };
  /** Stamps, notes and boxes of a page with their places in dots. */
  const annots = async (k, p) => { const pg = W[k].pg[p], vp = pg.getViewport({ scale: zs[k] }); return (await pg.getAnnotations().catch(() => [])).filter((a) => a.subtype !== "Link" && a.subtype !== "Popup").map((a) => { const [x, y] = vp.convertToViewportPoint(a.rect[0], a.rect[1]), [u, v] = vp.convertToViewportPoint(a.rect[2], a.rect[3]); return { a, x: Math.min(x, u), y: Math.min(y, v), x2: Math.max(x, u), y2: Math.max(y, v) }; }); };
  const inside = (b, r, part) => { const w = Math.min(b.x2, r.x2) - Math.max(b.x, r.x), h = Math.min(b.y2, r.y2) - Math.max(b.y, r.y); return w > 0 && h > 0 && w * h > (b.x2 - b.x) * (b.y2 - b.y) * part; };
  /** What it is, as far as the file says it. */
  async function what(k, p, b, flat) {
    for (const r of await annots(k, p)) if (inside(b, r, 0.5)) { if (r.a.subtype === "Widget") return r.a.fieldType === "Sig" ? "Signature" : "Form box"; if (NAMES[r.a.subtype]) return NAMES[r.a.subtype]; }
    const t = near(k, p, b); if (SIGN.test(t)) return "Mark or signature"; if (flat) return "Coloured area"; const c = { x: b.x / zs[k], y: b.y / zs[k], x2: b.x2 / zs[k], y2: b.y2 / zs[k] }; return W[k].look[p].pics.some((q) => meets(q, c) && (q.x2 - q.x) * (q.y2 - q.y) < (c.x2 - c.x) * (c.y2 - c.y) * 4) ? "Picture" : "Drawing or mark";
  }
  const lost = [[], []], form = [], VERB = { added: "added", removed: "removed", changed: "looks different" }; let shaky = 0;
  const box = (q, by = 0) => [q.k, q.p, q.x / zs[q.k] - by, q.y / zs[q.k] - by, (q.x2 - q.x) / zs[q.k] + 2 * by, (q.y2 - q.y) / zs[q.k] + 2 * by];
  async function drawnPair(a, b) {
    const L0 = [await lone(0, a, b), await lone(1, b, a)], res = [], same = (went[0].get(a) || []).filter((e) => e[1] === b), steady = same.length ? same.filter((e) => Math.abs(e[2]) < 3 * Zm && Math.abs(e[3]) < 3 * Zm).length > same.length * 0.95 && ![[0, a], [1, b]].some(([k, p]) => words(k, p).some((t) => changed[k].has(t))) : !words(0, a).length && !words(1, b).length, frames = [[], []];
    for (const l of L0) for (const q of l) {
      if (!q.rule) continue; q.used = true; const lv = q.q === 2, on = lv ? words(q.k, q.p).filter((t) => { const w = t.boxes[0], y = ((q.y + q.y2) / 2 / zs[q.k] - w.y) / w.h, o = Math.min(q.x2 / zs[q.k], w.x + w.w) - Math.max(q.x / zs[q.k], w.x); return y > 0.28 && y < 1.3 && o > w.w * 0.6 && ((t.at = y), true); }) : [], cross = on.filter((t) => t.at < 0.74), text = (l) => l.map((t, i) => (i && t.sp ? " " : "") + t.s).join(""), under = on.filter((t) => t.at >= 0.74), cover = under.reduce((s, t) => s + t.boxes[0].w, 0) * zs[q.k];
      if (cross.length && cross.some((t) => /[\p{L}\p{N}]/u.test(t.s))) res.push({ kind: q.k ? "added" : "removed", title: q.k ? "Words crossed out by a line" : "A line through words is gone", b: text(cross), a: "", boxes: [box(q, 2)] }); else if (cover > (q.x2 - q.x) * 0.6 && !under.some((t) => changed[q.k].has(t))) form.push({ g: "form", kind: "changed", pa: a, pb: b, title: q.k ? "Now underlined" : "No longer underlined", a: "", b: text(under), boxes: [box(q, 2)] }); else if (steady) frames[q.k].push(q);
    }
    // The frame of a stamp belongs to the stamp.
    const own = L0.map((l) => l.filter((q) => !q.rule)); for (const [k, p] of [[0, a], [1, b]]) for (const r of await annots(k, p)) for (const q of own[k]) if (inside(q, r, 0.7)) Object.assign(q, { x: Math.min(q.x, r.x), y: Math.min(q.y, r.y), x2: Math.max(q.x2, r.x2), y2: Math.max(q.y2, r.y2) });
    for (const k of [0, 1]) frames[k] = frames[k].filter((q) => !own[k].some((o) => meets(o, q, 5 * Zm)));
    for (const k of [0, 1]) if (frames[k].length) res.push({ kind: k ? "added" : "removed", title: `${plural(frames[k].length, "line")} ${k ? "added" : "removed"}`, a: "", b: near(k, frames[k][0].p, frames[k][0]), near: true, boxes: frames[k].slice(0, 40).map((q) => box(q, 2)) });
    // Coloured fields and small signs come and go with the words that stand in them.
    const [X, Y] = L0.map((l) => l.filter((q) => !q.rule && !(q.flat && touched(q.k, q.p, q, 2)) && !(Math.max(q.x2 - q.x, q.y2 - q.y) < 14 * Zm && touched(q.k, q.p, { ...q, x: 0, x2: 1e5 }, 0)))), glue = (l) => { const o = []; for (const q of l) { const f = o.filter((g) => meets(g, q, 9 * Zm) && !g.whole === !q.whole); const n = { ...q, m: q.m }; for (const g of f) { n.x = Math.min(n.x, g.x); n.y = Math.min(n.y, g.y); n.x2 = Math.max(n.x2, g.x2); n.y2 = Math.max(n.y2, g.y2); n.n += g.n; n.flat &&= g.flat; n.th = null; o.splice(o.indexOf(g), 1); } o.push(n); } return o; }, A = glue(X), B = glue(Y);
    for (const q of A) { const s = { x: q.x + q.m.dx, y: q.y + q.m.dy, x2: q.x2 + q.m.dx, y2: q.y2 + q.m.dy }, r = q.m.to === b && B.find((t) => !t.used && meets(s, t) && (Math.min(s.x2, t.x2) - Math.max(s.x, t.x)) * (Math.min(s.y2, t.y2) - Math.max(s.y, t.y)) > Math.min((s.x2 - s.x) * (s.y2 - s.y), (t.x2 - t.x) * (t.y2 - t.y)) * 0.3); if (!r) continue; q.used = r.used = true; if (q.th && r.th && alike(q.th, r.th) > 0.985 && Math.abs(q.th.m - r.th.m) < 4) { form.push({ g: "form", kind: "changed", pa: a, pb: b, title: "A picture has another size or place", a: "", b: near(1, b, r), near: true, boxes: [box(q, 2), box(r, 2)] }); continue; } res.push({ kind: "changed", title: `${await what(1, b, r, r.flat)} ${VERB.changed}`, a: "", b: near(1, b, r), near: true, boxes: [box(q, 2), box(r, 2)] }); }
    for (const [k, l] of [[0, A], [1, B]]) for (const q of l) { if (q.used) continue; const o = { g: "look", kind: k ? "added" : "removed", pa: a, pb: b, title: `${await what(k, q.p, q, q.flat)} ${k ? "added" : "removed"}`, a: "", b: near(k, q.p, q), near: true, boxes: [box(q, 2)] }; if (q.whole && q.th && Math.max(q.x2 - q.x, q.y2 - q.y) > 12 * Zm) lost[k].push([q, o]); res.push(o); }
    return res.map((r) => ({ g: "look", pa: a, pb: b, ...r }));
  }
  /** Pages that are pictures: laid over each other as a whole. */
  let T = null; const signs = [new Map(), new Map()];
  const signAt = async (k, n) => { if (!signs[k].has(n)) { const p = W[k].pg[n], v = p.getViewport({ scale: 1 }), c = await render(p, { scale: 700 / Math.max(v.width, v.height) }); signs[k].set(n, T.signOf(c)); c.width = c.height = 0; } return signs[k].get(n); };
  /** ref: what is known of the scan that this drawn page will be laid over. The drawn page gets the same soft edges, and no colour when the scan has none. */
  const plateAt = async (k, n, ref) => {
    const { c, own } = await T.closeUp(W[k].pg[n], ref?.own), g = c.getContext("2d", { willReadFrequently: true }), w = c.width, h = c.height, im = g.getImageData(0, 0, w, h), d = im.data; let ink = 0, hue = 0; for (let i = 0; i < d.length; i += 28) { const lo = Math.min(d[i], d[i + 1], d[i + 2]); if (lo < 200) { ink++; if (Math.max(d[i], d[i + 1], d[i + 2]) - lo > 36) hue++; } }
    if (ref) { const t = new Uint16Array(w * h * 3), grey = ref.grey; for (let i = 0, o = 0; i < d.length; i += 4, o += 3) { if (grey) d[i] = d[i + 1] = d[i + 2] = d[i] * 0.3 + d[i + 1] * 0.59 + d[i + 2] * 0.11; } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = y * w + x, l = x ? o - 1 : o, r = x < w - 1 ? o + 1 : o; for (let q = 0; q < 3; q++) t[3 * o + q] = d[4 * l + q] + 2 * d[4 * o + q] + d[4 * r + q]; } for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = y * w + x, u = y ? o - w : o, v = y < h - 1 ? o + w : o; for (let q = 0; q < 3; q++) d[4 * o + q] = (t[3 * u + q] + 2 * t[3 * o + q] + t[3 * v + q]) >> 4; } g.putImageData(im, 0, 0); }
    const x = T.plate(c); c.width = c.height = 0; x.own = own; x.grey = hue < Math.max(20, ink * 0.004); return x;
  };
  const back = (m, x, y, X, Y) => { const e = m[0] * m[4] - m[1] * m[3], q = (x, y) => [(m[4] * (x - m[2]) - m[1] * (y - m[5])) / e, (m[0] * (y - m[5]) - m[3] * (x - m[2])) / e], a = q(x, y), b = q(X, Y); return [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[0], b[0]), Math.max(a[1], b[1])]; };
  async function laid(a, b) {
    T ||= await import("./twins.js"); const sa = await signAt(0, a), sb = await signAt(1, b); if (sa.empty && sb.empty) return []; const odd = (title) => [{ g: "look", kind: "changed", pa: a, pb: b, title, a: "", b: "", boxes: [] }]; if (sa.empty !== sb.empty) return odd(sa.empty ? "The old page is empty, the new one is not" : "The new page is empty, the old one is not");
    const drawn = W[0].look[a].scan ? 1 : 0, P = []; for (const k of drawn ? [0, 1] : [1, 0]) { P[k] = await plateAt(k, [a, b][k], W[k].look[[a, b][k]].scan ? null : P[1 - k]); await tick(); } const [A, B] = P; let r = T.overlay(A, B, sa, sb, 0); if (!r.ok) { await tick(); r = T.overlay(A, B, null, null, 0); } W[0].pg[a].cleanup(); W[1].pg[b].cleanup(); if (!r.ok || r.other > 0.4) return odd("The two pages do not lie on each other. Look at both");
    // Small letters or few dots: what is seen there is less sure.
    const low = Math.min(A.small[1], B.small[1]), T0 = low < 17 ? 2.6 : r.top[2] > r.worst * 0.5 ? 4.2 : 3.5; if (low < 15 || Math.min(A.own, B.own) < 1400 || A.faint || B.faint) shaky++;
    const D = W.map((f, k) => f.dims[[a, b][k]]), res = [], frames = [], [zw, zh] = r.z;
    // A PDF without its own fonts is drawn with a font that only looks like the right one, so its letters never match the paper exactly. The words themselves are compared elsewhere: inside one only heavy ink counts here.
    const lent = [], own = (v, x, y) => v < 80 && lent.some((w) => x + zw / 2 > w[0] && x + zw / 2 < w[2] && y + zh / 2 > w[1] && y + zh / 2 < w[3]); for (const k of [0, 1]) { const p = [a, b][k]; if (W[k].look[p].scan) continue; let no = false; try { for (const [, o] of W[k].pg[p].commonObjs) no ||= !!o?.missingFile; } catch { /* unknown: every place counts */ } if (no) for (const t of words(k, p)) for (const z of t.boxes) { const [x, y, X, Y] = [(z.x - 3) / D[k].w, (z.y - 3) / D[k].h, (z.x + z.w + 3) / D[k].w, (z.y + z.h + 3) / D[k].h]; lent.push(k ? back(r.m, x, y, X, Y) : [x, y, X, Y]); } }
    { // places next to each other are one, whatever its shape
      const g = new Map(), nx = 100, ny = 140; for (const [v, x, y] of r.hot) { if (v < T0) break; if (own(v, x, y)) continue; const k = Math.floor((y + zh / 2) * ny) * 1000 + Math.floor((x + zw / 2) * nx), o = g.get(k); if (o) { o.x = Math.min(o.x, x); o.y = Math.min(o.y, y); o.x2 = Math.max(o.x2, x + zw); o.y2 = Math.max(o.y2, y + zh); } else g.set(k, { x, y, x2: x + zw, y2: y + zh }); }
      while (g.size) { const [k0, n] = g.entries().next().value, st = [k0]; g.delete(k0); while (st.length) { const k = st.pop(); for (let v = -1; v < 2; v++) for (let u = -2; u < 3; u++) { const q = k + v * 1000 + u, f = g.get(q); if (!f) continue; g.delete(q); st.push(q); n.x = Math.min(n.x, f.x); n.y = Math.min(n.y, f.y); n.x2 = Math.max(n.x2, f.x2); n.y2 = Math.max(n.y2, f.y2); } } frames.push(n); } frames.sort((p, q) => p.y - q.y); }
    // A word that the reader took for another one, while the page looks the same there: most likely misread.
    const seen = r.hot.filter((h) => h[0] > 1.5), S = W.map((f, k) => new Set(f.scanned.includes([a, b][k] + 1) ? [1] : [])); if (S[0].size || S[1].size) for (const c of R.changes) if (!c.mv && [...c.del.map((t) => [t, 0, a]), ...c.ins.map((t) => [t, 1, b])].every(([t, k, p]) => t.p === p && t.boxes.length && t.boxes.every((w) => { let [x, y, X, Y] = [w.x / D[k].w, w.y / D[k].h, (w.x + w.w) / D[k].w, (w.y + w.h) / D[k].h]; if (k) [x, y, X, Y] = back(r.m, x, y, X, Y); return !seen.some((h) => h[1] < X && h[1] + zw > x && h[2] < Y && h[2] + zh > y); }))) c.misread = true;
    for (const f0 of frames.slice(0, 40)) {
      const [x, y, w, h] = [f0.x, f0.y, f0.x2 - f0.x, f0.y2 - f0.y];
      const q = (x, y) => [r.m[0] * x + r.m[1] * y + r.m[2], r.m[3] * x + r.m[4] * y + r.m[5]], [u, v] = q(x, y), [U, V] = q(x + w, y + h), f = [[0, a, x * D[0].w, y * D[0].h, w * D[0].w, h * D[0].h], [1, b, u * D[1].w, v * D[1].h, (U - u) * D[1].w, (V - v) * D[1].h]];
      // A changed word is in the list of words already.
      const c = f.reduce((s, [k, p, x, y, w, h]) => Math.max(s, words(k, p).filter((t) => changed[k].has(t)).reduce((n, t) => n + t.boxes.reduce((m, z) => m + Math.max(0, Math.min(x + w, z.x + z.w + 3) - Math.max(x, z.x - 3)) * Math.max(0, Math.min(y + h, z.y + z.h + 3) - Math.max(y, z.y - 3)), 0), 0) / (w * h || 1)), 0); if (c > 0.6) continue;
      const g = { x: f[1][2] * zs[1], y: f[1][3] * zs[1], x2: (f[1][2] + f[1][4]) * zs[1], y2: (f[1][3] + f[1][5]) * zs[1] }, t = near(1, b, g); res.push({ g: "look", kind: "changed", pa: a, pb: b, title: SIGN.test(t) ? "Mark or signature: this place looks different" : "This place looks different", a: "", b: t, near: true, boxes: f });
    } return res;
  }
  return {
    get shaky() { return shaky; },
    async one([a, b]) { if (a == null || b == null) return []; const x = W[0].look[a], y = W[1].look[b]; if (x.scan || y.scan) return laid(a, b); if (!x.n && !y.n && !(await marks(a, b))) return []; return drawnPair(a, b); },
    /** At the end: a picture that is gone here and new there only stands somewhere else. */
    end() { const gone = new Set(); for (const [q, o] of lost[0]) { let m = null, v = 0.95; for (const [t, x] of lost[1]) if (!gone.has(x)) { const s = alike(q.th, t.th); if (s > v) { v = s; m = x; } } if (!m) continue; gone.add(o).add(m); form.push({ g: "form", kind: "changed", pa: o.pa, pb: m.pb, title: m.pb === o.pb ? "A picture has another size or place" : `A picture went from page ${o.pa + 1} to page ${m.pb + 1}`, a: "", b: m.b, near: true, boxes: [...o.boxes, ...m.boxes] }); } kept[0].clear(); kept[1].clear(); return { gone, form }; },
    /** Scans without words and with another number of pages: which page belongs to which. */
    async pair(tell) {
      T ||= await import("./twins.js"); const [n, m] = W.map((f) => f.dims.length), S = []; for (let k = 0; k < 2; k++) for (let i = 0; i < (k ? m : n); i++) { tell((S.length / (n + m)) * 0.5, `Looking for pages that belong together, ${S.length + 1} of ${n + m}`); S.push(await signAt(k, i)); }
      const al = await T.alike(S, 8), s = (i, j) => al.get(n + j)?.find((x) => x[0] === i && !x[1])?.[2] || 0, V = Array.from({ length: n + 1 }, () => new Float32Array(m + 1)); for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) V[i][j] = Math.max(V[i + 1][j], V[i][j + 1], V[i + 1][j + 1] + s(i, j));
      const r = []; let i = 0, j = 0; while (i < n || j < m) { if (i < n && j < m && s(i, j) && V[i][j] === Math.fround(V[i + 1][j + 1] + s(i, j))) r.push([i++, j++]); else if (j >= m || (i < n && V[i + 1][j] >= V[i][j + 1])) r.push([i++, null]); else r.push([null, j++]); } return r;
    },
  };
  async function marks(a, b) { for (const [k, p] of [[0, a], [1, b]]) if ((await W[k].pg[p].getAnnotations().catch(() => [])).some((n) => !/^(Link|Popup|Widget)$/.test(n.subtype))) return true; return false; }
}

/* ---------- Facts about a file ---------- */
const DAY = (v) => { const m = /^D:(\d{4})(\d\d)?(\d\d)?(\d\d)?(\d\d)?/.exec(v || ""); return m ? new Date(Date.UTC(m[1], (m[2] || 1) - 1, m[3] || 1)).toLocaleDateString(dayWay, { timeZone: "UTC", day: "numeric", month: "short", year: "numeric" }) + (m[4] ? `, ${m[4]}:${m[5] || "00"}` : "") : ""; };
/** One file -> {facts: [[name, text, minor]], notes, links, boxes}. x: the file as the drop place gave it. */
export async function factsOf(d, x, W) {
  const info = (await d.getMetadata().catch(() => null))?.info || {}, sizes = new Map(); W.dims.forEach((q, i) => { const n = paper(q.w, q.h); (sizes.get(n) || sizes.set(n, []).get(n)).push(i + 1); });
  const att = await d.getAttachments().catch(() => null), files = [...(att instanceof Map ? att.values() : Object.values(att || {}))].map((f) => f.filename || f.rawFilename || "file"), notes = [], links = [], boxes = new Map(); let t = performance.now();
  for (let i = 0; i < d.numPages; i++) {
    const pg = await d.getPage(i + 1); for (const a of await pg.getAnnotations().catch(() => [])) { if (a.subtype === "Popup") continue; if (a.subtype === "Link") { if (a.url) links.push(`${a.url} (page ${i + 1})`); continue; } if (a.subtype === "Widget") { if (a.fieldName && !boxes.has(a.fieldName)) boxes.set(a.fieldName, i + 1); continue; } const s = (a.contentsObj?.str || "").replace(/\s+/g, " ").trim(), by = a.titleObj?.str; if (s) notes.push(`“${cut(s, 160)}”${by ? `, by ${by}` : ""}, page ${i + 1}`); }
    if (performance.now() - t > 60) { await tick(); t = performance.now(); }
  }
  const b = x.wasLocked && x.file ? new Uint8Array(await until(x.file.arrayBuffer()).catch(() => new ArrayBuffer(0))) : x.bytes; let sig = 0, was = ""; const de = new TextDecoder("latin1"); for (let i = 0; i < b.length; i += 2e6) { const s = was + de.decode(b.subarray(i, i + 2e6)); for (const m of s.matchAll(/\/ByteRange\s*\[\s*\d+\s+\d+\s+\d*[1-9]\d*\s+\d+\s*\]/g)) if (m.index + m[0].length > was.length) sig++; was = s.slice(-90); }
  const say = (s) => (typeof s === "string" ? s.trim() : "");
  return { notes, links, files, boxes: [...boxes.keys()], facts: [["Pages", String(d.numPages)], ["Page size", [...sizes].map(([n, l]) => (sizes.size < 2 ? n : `${n} (${pageWords(l, 6)})`)).join(", ")], ["Password", x.wasLocked ? (x.password ? "needed to open it" : "for changes only") : "none"], ["Digital signature", sig ? String(sig) : "none"], ["Title", say(info.Title), 1], ["Author", say(info.Author), 1], ["Made", DAY(info.CreationDate), 1], ["Last changed", DAY(info.ModDate), 1], ["Made with", [say(info.Creator), say(info.Producer)].filter((s, i, l) => s && !(i && x.wasLocked) && l.indexOf(s) === i).join(", "), 1]] };
}
/** Two of them -> {rows: [[name, old, new]] that differ, same: names of those that do not}. */
export function factsDiffer(p, q) {
  const rows = [], eq = [], less = (a, b) => { const l = [...b]; return a.filter((s) => { const i = l.indexOf(s); if (i < 0) return true; l.splice(i, 1); return false; }); }, few = (l) => (l.length > 12 ? [...l.slice(0, 12), `and ${l.length - 12} more`] : l).join("; ");
  p.facts.forEach(([n, a], i) => { const b = q.facts[i][1]; if (a === b) eq.push(n.toLowerCase()); else rows.push([n, a || "none", b || "none"]); });
  for (const [n, k] of [["Form boxes", "boxes"], ["Notes", "notes"], ["Attached files", "files"], ["Links", "links"]]) { const a = less(p[k], q[k]), b = less(q[k], p[k]); if (!a.length && !b.length) eq.push(n.toLowerCase()); else rows.push([n, a.length ? `only here: ${few(a)}` : p[k].length ? "nothing more" : "none", b.length ? `only here: ${few(b)}` : q[k].length ? "nothing more" : "none"]); }
  return { rows, same: eq };
}
export const factTable = ({ rows, same: eq }) => el("div", {}, rows.length ? el("div.dfr-t", { tabindex: "0", role: "region", "aria-label": "Facts that differ" }, el("table.t", {}, el("thead", {}, el("tr", {}, el("th", { scope: "col" }, "Fact"), el("th", { scope: "col" }, "Old"), el("th", { scope: "col" }, "New"))), el("tbody", {}, rows.map((r) => el("tr", {}, el("th", { scope: "row" }, r[0]), el("td", { dir: "auto" }, r[1]), el("td", { dir: "auto" }, r[2])))))) : "", eq.length ? el("p.small", {}, `The same in both: ${eq.join(", ")}.`) : "");
/** One line for each finding, for the report and at the end of the redline. */
export const lineOf = (x) => { const p = x.g === "pages" || (x.pa == null && x.pb == null) ? "" : x.kind === "added" ? `, page ${x.pb + 1} of the new file` : x.kind === "removed" ? `, page ${x.pa + 1} of the old file` : x.pa === x.pb ? `, page ${x.pa + 1}` : `, page ${x.pa + 1}, now ${x.pb + 1}`, s = x.b || x.a; return `${x.title}${p}${s ? `${x.near ? ", near" : ":"} “${cut(s, 160)}”` : ""}`; };
