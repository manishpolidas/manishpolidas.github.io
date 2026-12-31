// Join screenshots: several screenshots of one chat or page become one long picture. What stands in two of them is kept once, and every place where two meet can be looked at and moved.
// A picture is read once into P.g, its rows at full height and about 360 cells across. match(A, B) finds how far B is scrolled on from A: row y of B is then row y + s of A.
// The rule for taking something out: every row that goes has to stand in the other picture, either s rows further (it repeats) or at the same height (a bar at the top or foot). Where that is not so, all of it stays and the page asks.
// Nothing is kept: pictures and joints live in this page's memory only.
import { el, L, out, loadImage, toBlob, toBytes, tick, savePdf, plural, uid, UserError } from "./core.js";
import { dropzone, fields, meter, busy, toast, results, handTo, trackLate } from "./ui.js";

const CELLS = 360, BINS = 24, INK = 16, num = (n) => Math.round(n).toLocaleString("en"), clamp = (v, a, b) => Math.min(Math.max(a, b), Math.max(a, v)), abs = Math.abs;
const button = (t, fn, cls = ".ghost.small", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, t);

/* ---------- Reading a picture ---------- */
/** Fills in g (cells), sig (the same in 24 bins, for the first search), ink (cells of a row that hold an edge) and hash (one number for each row). Read in bands, so that no large canvas is needed. */
export async function read(im) {
  const W = im.naturalWidth || im.width, H = im.naturalHeight || im.height, cell = Math.max(1, Math.round(W / CELLS)), w = Math.ceil(W / cell), g = new Uint8Array(w * H), sig = new Uint8Array(BINS * H), ink = new Uint16Array(H), hash = new Uint32Array(H), edge = Math.ceil(w * 0.02);
  const c = el("canvas"), band = 512; c.width = W; c.height = Math.min(band, H); const x = c.getContext("2d", { willReadFrequently: true }), many = new Uint16Array(w); for (let i = 0; i < W; i++) many[(i / cell) | 0]++;
  for (let y0 = 0; y0 < H; y0 += band) {
    const n = Math.min(band, H - y0); x.fillStyle = "#fff"; x.fillRect(0, 0, W, band); x.drawImage(im, 0, y0, W, n, 0, 0, W, n); const d = x.getImageData(0, 0, W, n).data, sum = new Float32Array(w);
    for (let r = 0, i = 0; r < n; r++) {
      sum.fill(0); for (let q = 0; q < W; q++, i += 4) sum[(q / cell) | 0] += d[i] * 0.34 + d[i + 1] * 0.5 + d[i + 2] * 0.16; const o = (y0 + r) * w; let h = 2166136261; for (let q = 0; q < w; q++) { const v = (g[o + q] = sum[q] / many[q] + 0.5); if (q >= edge && q < w - edge) h = Math.imul(h ^ v, 16777619); } hash[y0 + r] = h >>> 0;
    }
    if (y0 % 2048 === 0) await tick();
  }
  c.width = c.height = 0;
  for (let y = 0; y < H; y++) {
    const o = y * w; let k = 0; for (let q = 1; q < w; q++) if (abs(g[o + q] - g[o + q - 1]) > INK || (y && abs(g[o + q] - g[o + q - w]) > INK)) k++; ink[y] = k;
    for (let b = 0; b < BINS; b++) { const a = Math.floor((b * w) / BINS), z = Math.max(a + 1, Math.floor(((b + 1) * w) / BINS)); let t = 0; for (let q = a; q < z; q++) t += g[o + q]; sig[y * BINS + b] = t / (z - a) + 0.5; }
  }
  return { W, H, w, cell, g, sig, ink, hash };
}

/* ---------- Finding what repeats ---------- */
/** Is the value v at place i of m, or between it and its neighbours above and below? A picture that was made smaller lies half a pixel off. */
const near = (m, i, step, v, t) => { const a = m[i], b = m[i - step] ?? a, c = m[i + step] ?? a; return v >= Math.min(a, b, c) - t && v <= Math.max(a, b, c) + t; };
/** The stretch of rows with the best score. mark(y): above 0 fits, below 0 does not. */
function stretch(n, mark, by = 1) { let best = 0, p = 0, q = 0, sum = 0, from = 0; for (let y = 0; y < n; y += by) { sum += mark(y); if (sum <= 0) { sum = 0; from = y + by; } else if (sum > best) { best = sum; p = from; q = Math.min(n, y + by); } } return { score: best, p, q }; }
/** Rows that are the same to the last value, and stand only a few times in A, vote for a distance. Fast, but only for pictures that were never saved again as JPG. */
function votes(A, B) {
  const at = (A.at ||= (() => { const m = new Map(); for (let y = 0; y < A.H; y++) if (A.ink[y]) { const l = m.get(A.hash[y]); if (!l) m.set(A.hash[y], [y]); else if (l.length < 5) l.push(y); } return m; })()), n = new Uint16Array(A.H);
  for (let y = 0; y < B.H; y++) { if (!B.ink[y]) continue; const l = at.get(B.hash[y]); if (l && l.length < 5) for (const a of l) if (a > y) n[a - y]++; }
  return [...n.keys()].filter((s) => n[s] >= 12).sort((a, b) => n[b] - n[a]).slice(0, 4);
}
/** The distance s, or one pixel beside it, where the edges lie on each other best. */
function exact(A, B, s) { let best = 1e9, at = s; const w = A.w; for (const d of [s, s - 1, s + 1]) { if (d < 1) continue; const n = Math.min(B.H, A.H - s - 1); let sum = 0, k = 0; for (let y = 0; y < n; y++) if (B.ink[y]) for (let c = y % 5; c < w; c += 5) { k++; sum += Math.min(40, abs(B.g[y * w + c] - A.g[(y + d) * w + c])); } if (sum / k < best) { best = sum / k; at = d; } } return at; }
/** Every distance is tried on every twelfth row, the better ones on every fourth. Returns the most promising. A row counts in full only when something in it has moved: a bar that stands still is no sign of a repeat. */
function search(A, B) {
  const least = Math.max(20, Math.round(Math.min(A.H, B.H) * 0.015)), a = A.sig, b = B.sig, T = 6, one = (s, by) => {
    const n = Math.min(B.H, A.H - s); let best = 0, sum = 0;
    for (let y = by >> 1; y < n; y += by) {
      const i = y * BINS, j = i + s * BINS, blank = !A.ink[y + s] && !B.ink[y]; let bad = 0, moved = 0;
      if (blank) { if (abs(a[j] - b[i]) > T || abs(a[j + 12] - b[i + 12]) > T) bad = 2; }
      else for (let k = 0; k < BINS; k++) {
        const v = b[i + k], u = a[j + k], still = abs(a[i + k] - v) <= T; if (abs(u - v) <= T) { if (!still) moved = 1; continue; }
        let lo = u, hi = u; const p = j + k - BINS, q = j + k + BINS; if (p >= 0) { if (a[p] < lo) lo = a[p]; if (a[p] > hi) hi = a[p]; } if (q < a.length) { if (a[q] < lo) lo = a[q]; if (a[q] > hi) hi = a[q]; } if (v >= lo - T && v <= hi + T) { if (!still) moved = 1; continue; }
        if (still && y + s < B.H && abs(u - b[j + k]) <= T) continue; if (++bad > 1) break;
      }
      sum += bad > 1 ? -0.6 : blank || !moved ? 0.02 : bad ? 0.4 : 1; if (sum < 0) sum = 0; else if (sum > best) best = sum;
    }
    return best;
  };
  const top = (list, score, most, floor, gap) => { const l = []; for (const s of list.sort((x, y) => score.get(y) - score.get(x))) { if (score.get(s) < floor || l.length >= most) break; if (!l.some((x) => abs(x - s) < gap)) l.push(s); } return l; };
  const rough = new Map(), close = new Map(); for (let s = 1; s < A.H - least; s++) rough.set(s, one(s, 12)); for (const s of top([...rough.keys()], rough, 60, 1.5, 1)) close.set(s, one(s, 4)); return [...new Set(top([...close.keys()], close, 8, 5, 2).map((s) => exact(A, B, s)))];
}
/** Lines of writing, or whatever else stands apart, between two rows. */
function bands(P, from, to, gap = 2) { const l = []; let a = -1, last = -9; for (let y = from; y < to; y++) if (P.ink[y]) { if (a < 0 || y - last > gap) { if (a >= 0) l.push([a, last + 1]); a = y; } last = y; } if (a >= 0) l.push([a, last + 1]); return l; }
/** Do the rows from..to of P stand at the same height in Q? off: Q's row is off rows further, for pictures of different height. A clock may move on and a name may change its second line, so a part of each line is enough. */
function standing(P, Q, from, to, off, clock) {
  if (to - from <= 3) return true; const w = P.w; let all = 0, same = 0; if (from + off < 0 || to + off > Q.H) return false;
  for (let y = from; y < to; y++) for (let c = 0; c < w; c++) { all++; if (abs(P.g[y * w + c] - Q.g[(y + off) * w + c]) <= 14) same++; }
  if (same < all * 0.7) return false;
  return bands(P, from, to, 3).every(([a, z]) => { let ink = 0, ok = 0; for (let y = a; y < z; y++) for (let c = 1; c < w; c++) { const i = y * w + c; if (abs(P.g[i] - P.g[i - 1]) <= INK && (y === 0 || abs(P.g[i] - P.g[i - w]) <= INK)) continue; ink++; if (abs(P.g[i] - Q.g[i + off * w]) <= 14) ok++; } return ink < 4 || ok >= ink * (z <= clock ? 0.3 : 0.5); });
}
/** Is the overlap the same thing again and again, as in "ok, ok, ok"? Then its place can not be known. One line in seven may be another. */
function again(B, p, q, bad) {
  for (let d = 12; d <= (q - p) * 0.62; d++) {
    let n = 0, no = 0; const most = (q - d - p) * 0.05; for (let y = p; y < q - d && no <= most; y += 4) { if (!B.ink[y] && !B.ink[y + d]) continue; n++; const i = y * BINS, j = (y + d) * BINS; for (let k = 0; k < BINS; k++) if (abs(B.sig[i + k] - B.sig[j + k]) > 6 && !near(B.sig, j + k, BINS, B.sig[i + k], 6)) { no++; break; } }
    if (no > n * 0.15) continue; n = no = 0; for (let y = p; y < q - d; y++) { if (!B.ink[y] && !B.ink[y + d]) continue; n++; let k = 0; for (let c = 0; c < B.w && k < 2; c++) if (bad(B, y, B, y + d, c)) k++; if (k > 1) no++; }
    if (no <= n * 0.15 && bands(B, p, q - d).some(([a, z]) => z - a > 5)) return d;
  }
  return 0;
}
/** Looks closely at one distance. p..q: the rows of B that repeat. why: what speaks against taking them out, or "". */
function look(A, B, s) {
  const w = A.w, edge = Math.ceil(w * 0.02);
  const loose = (P, y, Q, z, c, t = 14) => { const i = y * w + c, j = z * w + c; return !near(P.g, i, w, Q.g[j], t) || !near(Q.g, j, w, P.g[i], t); }, sharp = (P, y, Q, z, c) => abs(P.g[y * w + c] - Q.g[z * w + c]) > 7;
  if (s < 1 || s >= A.H - 8) return null; const n = Math.min(B.H, A.H - s); let fit = 0, all = 0;
  for (let y = 0; y < n; y += 3) { if (!B.ink[y]) continue; all++; let ok = true; for (let c = edge; c < w - edge && ok; c++) ok = !sharp(B, y, A, y + s, c); if (ok) fit++; }
  const strict = fit > all * 0.4 && fit > 12, off = strict ? sharp : loose, u = new Uint16Array(n), moved = new Uint16Array(n), wrong = (y, c) => off(B, y, A, y + s, c) && !(y + s < B.H && y < A.H && !off(A, y + s, B, y + s, c) && !off(A, y, B, y, c)); // the last part: a wallpaper that stands still behind the chat
  for (let y = 0; y < n; y++) { let k = 0, still = 0; for (let c = edge; c < w - edge; c++) { if (off(B, y, A, y + s, c)) { if (wrong(y, c)) k++; else still++; } else if (y >= A.H || off(A, y, B, y, c)) moved[y]++; } u[y] = still > w * 0.5 ? w : k; } // a row that nearly all stands still is a part of a bar
  const r = stretch(n, (y) => (u[y] > 1 ? -0.6 : B.ink[y] && moved[y] > 1 ? 1 : 0.01)); let { p, q } = r; if (q - p < 8) return null; while (p > 0 && u[p - 1] < 2) p--; while (q < n && u[q] < 2) q++;
  // The bars: rows that are the same at the same height, from the top down and from the foot up. The stretch never goes on into them, also when they have the colour of the page.
  const dh = B.H - A.H, still = (P, Q, y, z) => { let n = 0; for (let c = 0; c < w && n < 3; c++) if (abs(P.g[y * w + c] - Q.g[z * w + c]) > 14) n++; return n < 3; };
  let t = Math.round(B.H * 0.07), f = A.H; while (t < Math.min(A.H, B.H) * 0.3 && still(B, A, t, t)) t++; if (dh > -A.H * 0.3) while (f > A.H * 0.55 && still(A, B, f - 1, f - 1 + dh)) f--;
  if (B.ink.subarray(0, t).some((v) => v) && standing(B, A, 0, t, 0, B.H * 0.07)) p = Math.max(p, t); if (f < A.H && A.ink.subarray(f).some((v) => v)) q = Math.min(q, f - s); if (q - p < 8) return null;
  // What differs inside, put together to patches on a coarse grid.
  const patchesOf = () => {
  const gw = Math.ceil(w / 4), gh = Math.ceil((q - p) / 8), grid = new Uint16Array(gw * gh), patches = [];
  for (let y = p; y < q; y++) if (u[y]) for (let c = edge; c < w - edge; c++) if (wrong(y, c) && (strict || loose(B, y, A, y + s, c, 28))) grid[(((y - p) / 8) | 0) * gw + ((c / 4) | 0)]++;
  for (let i = 0; i < grid.length; i++) if (grid[i]) { const st = [i], o = { n: 0, x0: gw, x1: 0, y0: gh, y1: 0 }; o.n += grid[i]; grid[i] = 0; while (st.length) { const j = st.pop(), x = j % gw, y = (j / gw) | 0; o.x0 = Math.min(o.x0, x); o.x1 = Math.max(o.x1, x + 1); o.y0 = Math.min(o.y0, y); o.y1 = Math.max(o.y1, y + 1); for (let b = -2; b < 3; b++) for (let a = -2; a < 3; a++) { const X = x + a, Y = y + b, k = Y * gw + X; if (X >= 0 && X < gw && Y >= 0 && Y < gh && grid[k]) { o.n += grid[k]; grid[k] = 0; st.push(k); } } } patches.push(o); }
  const list = []; for (const o of patches) {
    if (o.n <= (strict ? 2 : 3)) continue; const x0 = o.x0 * 4, x1 = Math.min(w, o.x1 * 4), y0 = p + o.y0 * 8, y1 = Math.min(q, p + o.y1 * 8), area = (x1 - x0) * (y1 - y0);
    // A round button or a date that floats above the page: near the misfit something stands at the same height in both pictures, and does not go along.
    const floats = (at, to) => { if (x1 - x0 > w * 0.3 || y1 - y0 > B.H * 0.12) return false; let n = 0; for (let y = Math.max(t, at - 48); y < Math.min(f, B.H, at + y1 - y0 + 48); y++) for (let c = Math.max(1, x0 - 12); c < Math.min(w, x1 + 12); c++) { const i = y * w + c; if (abs(A.g[i] - A.g[i - 1]) > INK && abs(A.g[i] - B.g[i]) <= 14 && (y + to < 0 || y + to >= (to < 0 ? B.H : A.H) || abs(A.g[i] - (to < 0 ? B : A).g[i + to * w]) > 14)) n++; } return n > 24; };
    if (floats(y0 + s, -s)) list.push({ kind: "low", n: o.n, y0, y1, x0, x1 }); else if (floats(y0, s)) list.push({ kind: "high", n: o.n, y0, y1, x0, x1 });
    else list.push({ n: o.n, kind: x1 - x0 >= w * 0.12 && y1 - y0 >= w * 0.08 && o.n >= area * 0.55 ? "picture" : "words", y0, y1, x0, x1 });
  }
  // Not more than one place for each: in a table of rows that look alike, every number that differs has something still beside it.
  for (const k of ["low", "high"]) { const l = list.filter((x) => x.kind === k); if (l.length && Math.max(...l.map((x) => x.y1)) - Math.min(...l.map((x) => x.y0)) > B.H * 0.1) for (const x of l) x.kind = "words"; }
  return list; };
  let list = patchesOf();
  // Where a floating thing lies close to a bar, the stretch ends too soon. Then it is taken up to the bar, if nothing but that thing is in between.
  { const was = [p, q, list]; if (t < p && p - t < B.H * 0.15 && !standing(B, A, 0, p, 0, B.H * 0.07)) p = t; if (f - s > q && f - s <= n && f - s - q < B.H * 0.15 && !standing(A, B, q + s, A.H, dh, 0)) q = f - s; if (p !== was[0] || q !== was[1]) { list = patchesOf(); if (list.some((x) => x.kind === "words" || x.kind === "picture")) [p, q, list] = was; } }
  // A bar can have the colour of the page, and then the stretch runs on into it. Where all from the first misfit on stands still, that is the bar.
  const ends = list.filter((x) => x.kind === "words" && x.y0 > p + (q - p) * 0.6), starts = list.filter((x) => x.kind === "words" && x.y1 < p + (q - p) * 0.4);
  const cutTo = (from, to) => { while (from < to && u[from]) from++; while (to > from && u[to - 1]) to--; list = list.filter((x) => x.y1 > from && x.y0 < to); p = from; q = to; };
  if (ends.length) for (let y = Math.min(...ends.map((x) => x.y0)), z = Math.min(q, y + 10); y < z; y++) if (A.H - y - s <= A.H * 0.45 && standing(A, B, y + s, A.H, dh, 0)) { cutTo(p, y); break; }
  if (starts.length) for (let y = Math.max(...starts.map((x) => x.y1)), z = Math.max(p, y - 10); y > z; y--) if (y <= B.H * 0.3 && standing(B, A, 0, y, 0, B.H * 0.07)) { cutTo(y, q); break; }
  const H = Math.min(A.H, B.H), top = p <= H * 0.3 && standing(B, A, 0, p, 0, H * 0.07), foot = A.H - q - s <= H * 0.45 && standing(A, B, q + s, A.H, B.H - A.H, 0), rows = bands({ ink: moved.map((v, y) => (v > 1 && B.ink[y] ? 1 : 0)) }, p, q, 4), lines = rows.filter(([a, z]) => z - a > 4).length, inked = rows.reduce((t, [a, z]) => t + z - a, 0);
  let mass = 0; for (const [a, z] of rows) for (let y = a; y < z; y++) for (let c = 1; c < w; c++) { const i = y * w + c; if (abs(B.g[i] - B.g[i - 1]) > INK && !off(B, y, A, y + s, c) && (y >= A.H || off(A, y, B, y, c))) mass++; }
  const d = lines > 1 || inked > H * 0.1 ? again(B, p, q, loose) : 0, why = (inked < Math.min(B.W, H) * 0.09 && mass < 1200) || (lines < 2 && inked < H * 0.1) || inked < list.reduce((k, x) => k + (x.kind === "words" ? 0 : x.y1 - x.y0), 0) ? "little" : d ? "again" : list.some((x) => x.kind === "words") ? "words" : !top || !foot ? "edge" : list.some((x) => x.kind === "picture") ? "picture" : "";
  // May the page ask "is this the same?" at all. Not for very little, not for "ok, ok, ok", where a yes would take out some that were really sent, and not where nearly every line differs in something: then a yes would take out lines that stand there only once.
  let clean = 0, whole = 0; for (const [a, z] of rows) if (!list.some((x) => x.kind === "words" && x.y0 < z && x.y1 > a)) { whole++; for (let y = a; y < z; y++) for (let c = 1; c < w; c++) { const i = y * w + c; if (abs(B.g[i] - B.g[i - 1]) > INK && !off(B, y, A, y + s, c) && (y >= A.H || off(A, y, B, y, c))) clean++; } }
  // What stands beside the stretch in one of them only, such as a bar that was hidden later: rows of A at its foot, or of B at its top.
  const alone = { foot: foot ? null : [q + s, f], top: top ? null : [t < p && standing(B, A, 0, t, 0, B.H * 0.07) ? t : 0, p] }, far = (x) => x && x[1] - x[0] > H * 0.15, offer = !!why && why !== "little" && why !== "again" && why !== "picture" && clean >= 1200 && whole > 1 && !(alone.foot && alone.top) && !far(alone.foot) && !far(alone.top);
  return { s, p, q, t, f, offer, alone, why, mass, d, top, foot, lines, inked, list, strict, score: r.score };
}
/** How B goes on from A. null: nothing repeats. why "": sure. "picture": sure of the place, but a picture in it is not the same in both. Anything else is only a guess, and nothing is taken out for it. quick: only exact rows. */
export function match(A, B, quick) {
  if (A.W !== B.W) return null; const sure = (m) => m && (!m.why || m.why === "picture"), tried = new Map(), test = (l) => { for (const s of l) if (!tried.has(s)) tried.set(s, look(A, B, s)); return [...tried.values()].filter(Boolean); };
  let l = test(votes(A, B)).filter((m) => m.strict); if (!l.some(sure)) { if (quick) return null; l = test(search(A, B)); }
  // Of those that hold, the longest repeat wins. One pixel beside it is the same place: there the better fit counts.
  const good = l.filter(sure).sort((a, b) => a.s - b.s); if (good.length) { const first = good[0]; return good.filter((m) => m.s - first.s < 3).sort((a, b) => (a.why ? 1 : 0) - (b.why ? 1 : 0) || b.score - a.score)[0]; }
  const maybe = l.filter((m) => (m.offer || m.why === "again") && A.H - m.q - m.s < A.H * 0.5 && m.p < B.H * 0.5).sort((a, b) => b.score - a.score); if (!maybe.length) return null;
  const best = maybe[0], twin = maybe.filter((m) => m.why === "again" && m.score > best.score * 0.5).sort((a, b) => a.s - b.s); return twin[0] || best;
}
/** The same picture again? Only the clock, at the very top, may differ. */
export function same(A, B) {
  if (A.W !== B.W || A.H !== B.H) return false; const from = Math.round(A.H * 0.07), w = A.w; let n = 0; for (let i = from * w; i < A.g.length; i++) if (abs(A.g[i] - B.g[i]) > 8 && ++n > 2) return false; return standing(B, A, 0, from, 0, A.H);
}
/** The cut for a yes of the person: one whole piece goes, from the upper or from the lower picture, so that it can be shown before. null: not possible. */
export function chosen(m, A, low = 0) {
  if (!m?.offer) return null; if (m.alone.top) return m.q + m.s < low ? null : { a: m.q + m.s, b: m.q, of: "B", from: m.t < m.q ? m.t : 0, to: m.q };
  const b = Math.max(m.p, low - m.s); return b >= m.q ? null : { a: b + m.s, b, of: "A", from: b + m.s, to: Math.max(b + m.s, m.f) };
}
/** Where to go over from A to B: a calm row near the middle of the repeat, not under anything that floats there. low: B may not begin before this row. */
export function seam(m, B, low = 0) {
  const { p, q, s } = m, from = clamp(Math.max(p, low), 0, q), mid = Math.max(from, (p + q) / 2); let best = 1e9, at = from; const r = Math.max(2, Math.round((q - p) * 0.01));
  for (let c = from; c <= q; c++) { let k = (abs(c - mid) / (q - p + 1)) * 60; for (let y = Math.max(0, c - r); y < Math.min(B.H, c + r); y++) k += (B.ink[y] * 4) / r; for (const x of m.list) if (x.kind === "low" ? c > x.y0 : x.kind === "high" ? c < x.y1 : c > x.y0 && c < x.y1) k += 1000; if (k < best) { best = k; at = c; } }
  return { a: at + s, b: at };
}

/* ---------- Order ---------- */
const natural = new Intl.Collator("en", { numeric: true, sensitivity: "base" }).compare, stamp = (n) => { const m = n.match(/(20\d\d)[-_. ]?([01]\d)[-_. ]?([0-3]\d)\D{0,4}([0-2]\d)[-_.: ]?([0-5]\d)[-_.: ]?([0-5]\d)?/); if (!m) return ""; const v = m.slice(1).map((x) => x || "00"), ap = /^[\s\u202f]*([ap])\.?m\b/i.exec(n.slice(m.index + m[0].length)); if (ap) v[3] = String((+v[3] % 12) + (/p/i.test(ap[1]) ? 12 : 0)).padStart(2, "0"); return v.join(""); };
export function byTime(l) { const named = l.every((x) => stamp(x.name)); return [...l].sort((a, b) => (named ? stamp(a.name).localeCompare(stamp(b.name)) : Math.floor(a.time / 2000) - Math.floor(b.time / 2000)) || natural(a.name, b.name)); }

/* ---------- The page ---------- */
const WHY = {
  words: "These look like the same lines, but the marked places are not the same.",
  edge: "These look like the same lines, but there is more beside them in one picture only.",
};
function mount(root) {
  let place = null, pics = [], links = new Map(), pairs = new Map(), free = true, turned = "", open = null, busyNow = false, turn = 0, dirty = false; const phone = () => innerWidth < 1000;

  /* What is there */
  const live = () => pics.filter((p) => !p.like), nr = (p) => pics.indexOf(p) + 1, joints = () => live().slice(1).map((b, i) => links.get(live()[i].id + ">" + b.id)).filter(Boolean), todo = () => joints().filter((j) => j.ask && !j.seen);
  const pair = (A, B, quick) => { const k = A.id + ">" + B.id, had = pairs.get(k); if (had !== undefined && (quick || had !== "quick")) return had === "quick" ? null : had; const v = match(A, B, quick); pairs.set(k, v || !quick ? v : "quick"); return v; }, sure = (x) => x && x !== "quick" && (!x.why || x.why === "picture");
  /** Heights of the bars that were proved by a repeat: for each picture, and for the whole. */
  function barsOf() { const l = live(), top = [], foot = []; l.forEach((b, i) => { const a = l[i - 1], x = a && pairs.get(a.id + ">" + b.id); if (sure(x)) { top[i] = Math.max(top[i] || 0, x.p); top[i - 1] = Math.max(top[i - 1] || 0, x.p); foot[i - 1] = Math.max(foot[i - 1] || 0, a.H - x.q - x.s); foot[i] = Math.max(foot[i] || 0, a.H - x.q - x.s); } }); return { top, foot, known: [...top, ...foot].some((v) => v > 12) }; }

  const dz = dropzone({ accept: "image/*", multi: true, raw: true, label: "Add screenshots", onfiles: add }); dz.others = () => pics.map((p) => p.file); const odd = el("div", { role: "alert" });
  const say = el("p.sts-say", { role: "status" }), note = el("div.sts-note", { hidden: true }), long = el("div.sts-long"), rows = el("ol.sts-list"), sum = el("summary"), order = el("details.plus.sts-order", {}, sum, rows), told = el("span.vh", { role: "status" });
  const panel = el("div.sts-panel", { role: "group", "aria-label": "The place where two pictures meet" }), aside = el("div.sts-side", {}, panel), dlg = el("dialog.dlg.plate.sts-dlg", { "aria-label": "The place where two pictures meet", onclose: () => { const j = open; open = null; aside.append(panel); draw(); if (j) long.querySelector(`[data-j="${j.key}"]`)?.focus({ preventScroll: true }); } });
  const US = /-(US|CA|MX|PH|CO|CL|VE)\b/i.test(navigator.language || "");
  const opts = fields([
    { id: "bars", label: "Bars at the top and foot", hint: "The clock, the name of the chat, the line to write in", type: "select", options: [["once", "Once"], ["none", "None"]], show: () => barsOf().known },
    { id: "word", label: "Words on the line at a gap", hint: "In any language", type: "text", def: "Next picture" },
    { id: "more", label: "More ways to adjust", type: "more" },
    { id: "type", label: "Kind of picture", type: "select", options: [["auto", "The best for these"], ["png", "PNG, sharpest"], ["jpg", "JPG, smaller file"]] },
    { id: "parts", label: "If the picture is very long", type: "select", options: [["cut", "Cut it into parts most apps can open"], ["one", "Keep it in one, if this device can"]] },
    { id: "page", label: "Paper for the PDF", type: "select", def: US ? "letter" : "a4", options: [["a4", "A4"], ["letter", "Letter"]] },
    { id: "big", label: "Size in the PDF", type: "select", def: "mid", options: [["full", "As wide as the page"], ["mid", "Middle"], ["small", "Small, less paper"]] },
  ], () => { if (pics.length) draw(); });
  const cover = el("p.note", {}, "To cover a name, a number or a face, use ", el("button.lnk", { type: "button", onclick: (e) => passOn(e.currentTarget) }, "Cover faces and plates in photos"), ". The joined picture goes with you. This page then closes.");
  const work = el("section.step.sts-work", { hidden: true }, el("h2", { tabindex: "-1" }, "2. Look at the joined picture"), say, note, el("div.sts-grid", {}, order, long, aside), el("div.sts-opts", {}, opts.box, cover, el("p.small", {}, "Only what stands twice is taken out, unless you move a joint yourself. A joined picture can be changed by anybody. Keep the single screenshots as well.")), told);
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), check = button("", () => { const j = todo()[0]; if (j) show(j); else long.scrollIntoView({ block: "start" }); }, ".ghost.sts-check"), pdf = button("Make a PDF", () => save("pdf"), ".ghost"), main = button("Make picture", () => save("pic"), ".sts-main");
  const bar = el("section.step.run.sts-bar", {}, el("p.acts", {}, check, pdf, main), m.box);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Add the screenshots, in any order"), dz.box, odd), work, bar), res, dlg);
  trackLate(res, root, () => JSON.stringify([opts.val, live().map((p) => p.id), joints().map((j) => [j.a, j.b, j.line])])); addEventListener("beforeunload", (e) => { if (dirty) e.preventDefault(); });

  async function add(fs) {
    const me = ++turn; odd.replaceChildren(); res.hidden = true; busyNow = true; state(); const bad = [], fresh = []; toast.off?.();
    try {
      for (const [i, x] of fs.entries()) {
        m.set((i / fs.length) * 0.5, `Opening ${i + 1} of ${fs.length}`); let im; try { im = await loadImage(x.file); if (!im.naturalWidth) throw 0; } catch { bad.push(/hei[cf]/i.test(x.type + x.name) ? `This browser cannot read “${x.name}”, an iPhone photo. Open this page in Safari, or save it as JPG first.` : `“${x.name}” could not be opened. It is damaged, or it is not a picture.`); continue; }
        const p = { id: uid(), name: x.name, bytes: x.size, file: x.file, time: x.file.lastModified || 0, png: /png|bmp|gif|webp/i.test(x.type), ...(await read(im)) }, k = Math.min(1, 640 / p.W), c = el("canvas"); c.width = Math.round(p.W * k); c.height = Math.max(1, Math.round(p.H * k)); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); p.url = URL.createObjectURL(await toBlob(c, "image/jpeg", 0.86)); c.width = c.height = 0; URL.revokeObjectURL(im.src); fresh.push(p); await tick();
      }
      const at = place ? pics.indexOf(place) : -1; place = null; if (at >= 0) { free = false; pics.splice(at, 0, ...byTime(fresh)); if (dlg.open) dlg.close(); } else if (free) pics = byTime([...pics, ...fresh]); else pics.push(...byTime(fresh)); if (bad.length) odd.append(...bad.map((t) => el("p.bad", {}, t)));
      if (!pics.length) { busyNow = false; m.done(); busy(false); return state(); } await join(fresh); m.done();
    } catch (e) { if (!pics.includes(fresh[0])) pics.push(...fresh); settle(); m.fail(e, false, { say: "Stopped. The pictures are here, but not every place was looked at." }); }
    busyNow = false; busy(true); work.hidden = false; build(); if (me === turn && fs.length) { const h = work.querySelector("h2"), a = document.activeElement; if (!a || a === document.body || dz.box.contains(a)) h.focus({ preventScroll: true }); }
  }
  /** Finds what repeats between neighbours, and where nothing does, whether another order fits. */
  async function join(fresh = []) {
    for (const b of fresh) { const a = pics.find((x) => x !== b && !x.like && !b.like && same(x, b)); if (a) (pics.indexOf(a) < pics.indexOf(b) ? b : a).like = pics.indexOf(a) < pics.indexOf(b) ? a.id : b.id; }
    const look = async (l, part, of) => { for (let i = 1; i < l.length; i++) { m.set(part + (of * i) / l.length, `Looking for repeats, ${i} of ${l.length - 1}`); await tick(); pair(l[i - 1], l[i]); } };
    let l = live(); await look(l, 0.5, 0.3); turned = "";
    if (free && l.length > 1 && l.length < 61 && l.some((b, i) => i && !sure(pair(l[i - 1], b)))) {
      const was = l.map((p) => p.id).join(), next = new Map(), prev = new Map(), found = [], end = Date.now() + 15000; l.forEach((b, i) => { if (i && sure(pair(l[i - 1], b))) { next.set(l[i - 1], b); prev.set(b, l[i - 1]); } });
      const tails = l.filter((p) => !next.has(p)), heads = l.filter((p) => !prev.has(p)), all = tails.flatMap((a) => heads.map((b) => [a, b])).filter(([a, b]) => a !== b && a.W === b.W).sort(([a, b], [c, d]) => abs(l.indexOf(a) - l.indexOf(b)) - abs(l.indexOf(c) - l.indexOf(d)));
      let done = 0; for (const quick of [true, false]) for (const [a, b] of all) { if (next.has(a) || prev.has(b) || Date.now() > end) continue; if (done++ % 4 === 0) { m.set(0.8 + (0.18 * done) / (all.length * 2), "Trying another order"); await tick(); } const x = pair(a, b, quick); if (!sure(x)) continue; let t = b; while (next.has(t)) t = next.get(t); if (t === a) continue; next.set(a, b); prev.set(b, a); found.push(x); }
      // The first pair found may have jumped over a picture (6 also repeats a little of 8). One that is left alone is tried between two that are joined.
      if (found.length) for (const p of l) { if (next.has(p) || prev.has(p)) continue; for (const [a, b] of [...next]) { if (Date.now() > end + 5000) break; if (a.W !== p.W || b.W !== p.W) continue; await tick(); if (!sure(pair(a, p)) || !sure(pair(p, b))) continue; next.set(a, p); prev.set(p, a); next.set(p, b); prev.set(b, p); break; } }
      // What is left is put where it seems to go on, though the place itself stays a question.
      if (found.length) for (const [a, b] of all.filter(([a, b]) => { const x = pairs.get(a.id + ">" + b.id); return x?.why && x.why !== "little" && x.why !== "again" && x.lines > 1 && x.inked > 150; }).sort(([a, b], [c, d]) => pairs.get(c.id + ">" + d.id).score - pairs.get(a.id + ">" + b.id).score)) { if (next.has(a) || prev.has(b)) continue; let t = b; while (next.has(t)) t = next.get(t); if (t !== a) { next.set(a, b); prev.set(b, a); } }
    if (found.length) { const chain = [], used = new Set(); for (const p of l) { if (used.has(p)) continue; let h = p; while (prev.has(h)) h = prev.get(h); for (let q = h; q; q = next.get(q)) { used.add(q); chain.push(q); } } if (chain.map((p) => p.id).join() !== was) { turned = JSON.stringify(pics.map((p) => p.id)); pics = [...chain, ...pics.filter((p) => p.like)]; } for (let i = 1; i < chain.length; i++) pair(chain[i - 1], chain[i]); }
    }
    settle();
  }
  /** Gives each place its cut. What a person set stays. */
  function settle() {
    const l = live(), B = barsOf(); let low = 0;
    for (let i = 1; i < l.length; i++) {
      const a = l[i - 1], b = l[i], key = a.id + ">" + b.id, x = pairs.get(key), had = links.get(key); if (had?.mine) { low = had.b; continue; }
      const j = { key, A: a, B: b, m: x === "quick" ? null : sure(x) || x?.offer || x?.why === "again" ? x : null, ask: !sure(x) || x.why === "picture", line: !sure(x), seen: had?.seen }; Object.assign(j, sure(x) ? seam(x, b, low - x.s) : apart(j, B, i)); if (j.a < low) j.a = a.H; links.set(key, j); low = j.b;
    }
  }
  /** Both pictures whole, one under the other. Only bars that were proved elsewhere, and stand here too, are kept once. */
  function apart(j, B = barsOf(), i = live().indexOf(j.B)) { const a = j.A, b = j.B, t = Math.min(B.top[i] || 0, B.top[i - 1] || B.top[i] || 0), f = Math.min(B.foot[i - 1] || 0, B.foot[i] || B.foot[i - 1] || 0), ok = a.W === b.W && a.H === b.H; return { a: ok && f && standing(a, b, a.H - f, a.H, 0, 0) ? a.H - f : a.H, b: ok && t && standing(b, a, 0, t, 0, b.H * 0.07) ? t : 0 }; }

  /* The rows of each picture that are seen */
  /** Pieces from top to foot: {p, from, to} or {line}. */
  function pieces() {
    const l = live(), v = opts.val, B = barsOf(), none = v.bars === "none" && B.known, o = []; if (!l.length) return o;
    l.forEach((p, i) => { const up = links.get(l[i - 1]?.id + ">" + p.id), dn = links.get(p.id + ">" + l[i + 1]?.id); if (up?.line) o.push({ line: 1, j: up }); const from = up ? up.b : none ? B.top[0] || 0 : 0, to = dn ? dn.a : none ? p.H - (B.foot[i] || 0) : p.H; o.push({ p, from: Math.min(from, to), to, j: up }); }); return o;
  }
  const widthOf = () => { const l = live().map((p) => p.W).sort((a, b) => a - b); return l.length ? Math.max(l[0], Math.round(l[l.length >> 1] * 0.6)) : 0; }, lineH = (W) => Math.round(W * 0.075);

  /* ---------- On the screen ---------- */
  function build() {
    const l = live(); order.open = !phone() || order.open; long.replaceChildren(...l.flatMap((p, i) => { const im = el("img", { src: p.url, alt: `Picture ${nr(p)}`, decoding: "async", draggable: false }), box = el("div.sts-pc", { "data-p": p.id }, im); if (!i) return [box]; const key = l[i - 1].id + ">" + p.id; return [el("div.sts-gap", { "data-l": key, hidden: true }, el("span", { dir: "auto" })), el("div.sts-at", {}, el("button.sts-mark", { type: "button", "data-j": key, onclick: () => show(links.get(key)) }, el("i", { "aria-hidden": "true" }), el("span"))), box]; }));
    rows.replaceChildren(...pics.map(row)); if (!phone()) { const j = open && links.get(open.key); open = joints().includes(j) ? j : todo()[0] || joints()[0] || null; } draw();
  }
  function draw() {
    const l = live(), n = todo().length, W = widthOf(); state(); if (!pics.length) { work.hidden = true; return; } order.classList.toggle("sts-one", pics.length < 2); sum.textContent = `${plural(pics.length, "picture")}, change the order`; long.style.setProperty("--w", `min(${Math.round(Math.min(460, Math.max(240, W)))}px,100%)`);
    for (const x of pieces()) {
      if (x.line) continue; const box = long.querySelector(`[data-p="${x.p.id}"]`); if (!box) return build(); const h = Math.max(0, x.to - x.from); box.style.aspectRatio = `${x.p.W}/${Math.max(1, h)}`; box.hidden = !h; if (h) { box.firstChild.style.top = `${(-x.from / h) * 100}%`; box.firstChild.style.height = `${(x.p.H / h) * 100}%`; }
      const j = x.j; if (!j) continue; const g = long.querySelector(`[data-l="${j.key}"]`), k = long.querySelector(`[data-j="${j.key}"]`); if (g) { g.hidden = !j.line; g.firstChild.textContent = opts.val.word; } if (k) { const ask = j.ask && !j.seen, t = saying(j); const own = j.moved || j.gone || (j.seen && j.line); k.className = "sts-mark" + (ask ? " sts-q" : own ? " sts-own" : "") + (open === j ? " sts-on" : ""); k.firstChild.textContent = ask ? "?" : j.moved ? "↕" : j.gone ? "−" : "✓"; k.lastChild.textContent = t; k.setAttribute("aria-label", `Between picture ${nr(j.A)} and ${nr(j.B)}: ${t} Look at it`); k.setAttribute("aria-pressed", String(open === j)); }
    }
    say.textContent = l.length < 2 ? "Add at least one more screenshot. Then the joined picture shows here." : n ? `${n === 1 ? "One place needs" : `${n} places need`} a look. Tap the question mark beside the picture.` : `${num(height())} px long. Tap a mark beside the picture to look at a joint.`;
    note.hidden = !turned; if (turned && !note.firstChild) note.append(el("span", {}, "The order was changed, because the repeats fit that way."), button("Back to the first order", () => { const ids = JSON.parse(turned); turned = ""; note.replaceChildren(); free = false; pics.sort((a, b) => ids.indexOf(a.id) - ids.indexOf(b.id)); again2(); })); if (!turned) note.replaceChildren(); paint(); res.late?.();
  }
  const height = () => { const W = widthOf(); return pieces().reduce((t, x) => t + (x.line ? lineH(W) : Math.round(((x.to - x.from) * W) / x.p.W)), 0); };
  function state() { const n = pics.length, q = todo().length; for (const b of [main, pdf]) b.disabled = busyNow || live().length < 1; check.hidden = !n; check.textContent = q ? `Check ${plural(q, "place")}` : plural(n, "picture"); check.classList.toggle("ghost", !q); main.classList.toggle("ghost", q > 0); check.disabled = busyNow; }
  /** What a joint says for itself. */
  function saying(j) {
    if (j.moved) return "Placed by you."; if (j.gone) return `${num(j.gone)} px taken out, as you chose.`; if (!j.line && j.m && j.a < j.A.H) return j.m.why === "picture" && !j.seen ? `${num(j.m.q - j.m.p)} px repeated, taken out. A picture in it is not the same in both.` : `${num(j.m.q - j.m.p)} px repeated, taken out.`; if (j.seen) return j.line ? "Both left whole, as you chose." : "Both left whole. You took the line away."; if (j.A.W !== j.B.W) return "These have different widths, so no repeat was looked for."; if (j.m?.why === "again") return "The same lines stand here several times, so both were left in."; if (j.m) return "Are these the same lines?"; return "No repeat found here. Is a picture missing?";
  }

  /* The list */
  function row(p) {
    const i = pics.indexOf(p), like = p.like && pics.find((x) => x.id === p.like), at = `Picture ${i + 1} of ${pics.length}`, grip = el("button.sts-grip", { type: "button", "aria-label": `${at}, ${p.name}. Drag it, or press the arrow keys`, onkeydown: (e) => { const d = { ArrowUp: -1, ArrowDown: 1 }[e.key]; if (d) { e.preventDefault(); move(p, i + d, ".sts-grip"); } } }, "⠿");
    const li = el("li" + (like ? ".sts-like" : ""), { "data-r": p.id }, grip, el("img", { src: p.url, alt: "" }), el("span", {}, el("b", {}, String(i + 1)), like ? el("i", {}, `The same as ${nr(like)}, left out. `, el("button.lnk", { type: "button", onclick: () => { p.like = null; free = false; again2(); } }, "Put it back")) : el("i", {}, p.name)),
      el("div", {}, el("button.ib.sts-up", { type: "button", "aria-label": `Move picture ${i + 1} up`, disabled: !i, onclick: () => move(p, i - 1, ".sts-up") }, "↑"), el("button.ib.sts-dn", { type: "button", "aria-label": `Move picture ${i + 1} down`, disabled: i === pics.length - 1, onclick: () => move(p, i + 1, ".sts-dn") }, "↓"), el("button.ib", { type: "button", "aria-label": `Remove picture ${i + 1}, ${p.name}`, onclick: () => remove(p) }, "×")));
    grip.addEventListener("pointerdown", (e) => {
      if (e.button) return; e.preventDefault(); grip.focus({ preventScroll: true }); grip.setPointerCapture(e.pointerId); li.classList.add("sts-drag"); let to = i, y = e.clientY, timer = setInterval(() => { const d = y < 70 ? -9 : y > innerHeight - 150 ? 9 : 0; if (d) { scrollBy(0, d); over(); } }, 16);
      const over = () => { const all = [...rows.children]; to = all.filter((x) => x !== li).filter((x) => { const r = x.getBoundingClientRect(); return y > r.top + r.height / 2; }).length; all.forEach((x) => x.classList.remove("sts-to", "sts-end")); if (to !== i) { const rest = all.filter((x) => x !== li); if (to < rest.length) rest[to].classList.add("sts-to"); else rest.at(-1)?.classList.add("sts-end"); } }, mv = (x) => { y = x.clientY; over(); };
      const up = (x) => { clearInterval(timer); grip.removeEventListener("pointermove", mv); grip.removeEventListener("pointerup", up); grip.removeEventListener("pointercancel", up); li.classList.remove("sts-drag"); [...rows.children].forEach((q) => q.classList.remove("sts-to", "sts-end")); if (x.type === "pointerup" && to !== i) move(p, to, ".sts-grip"); }; grip.addEventListener("pointermove", mv); grip.addEventListener("pointerup", up); grip.addEventListener("pointercancel", up);
    });
    return li;
  }
  async function move(p, to, focus) { const i = pics.indexOf(p); if (busyNow || to < 0 || to >= pics.length || to === i) return; free = false; turned = ""; pics.splice(i, 1); pics.splice(to, 0, p); dirty = true; await again2(); const r = rows.querySelector(`[data-r="${p.id}"]`), b = r?.querySelector(focus); (b && !b.disabled ? b : r?.querySelector(".sts-grip"))?.focus(); told.textContent = `${p.name}, ${to + 1} of ${pics.length}`; }
  function remove(p) { if (busyNow) return; const i = pics.indexOf(p), was = [...pics], likes = pics.filter((x) => x.like === p.id); pics.splice(i, 1); if (likes[0]) { likes[0].like = null; for (const x of likes.slice(1)) x.like = likes[0].id; } if (!pics.length) { busy(false); dirty = false; } again2().then(() => (rows.children[Math.min(i, pics.length - 1)]?.querySelector(".sts-grip") || dz.box.querySelector("button"))?.focus({ preventScroll: true })); toast(`Picture ${i + 1} removed.`, { label: "Undo", run: () => { pics = was; for (const x of likes) x.like = p.id; busy(true); again2(); } }); }
  /** The same pictures in another order: neighbours that were not compared before are compared now. */
  async function again2() { busyNow = true; res.hidden = true; state(); const keep = free; free = false; try { await join(); m.done(); } catch (e) { settle(); m.fail(e, false); } free = keep; busyNow = false; work.hidden = !pics.length; build(); }

  /* ---------- One joint, large ---------- */
  const stage = el("canvas.sts-stage", { tabindex: "0", role: "img" }), two = el("div.sts-two"), title = el("h3", { tabindex: "-1" }), text = el("p"), up = button("↑ Up", () => 0, ".ghost.sts-step", { "aria-label": "Move the lower picture up by one pixel. Hold to go on" }), down = button("↓ Down", () => 0, ".ghost.sts-step", { "aria-label": "Move the lower picture down by one pixel. Hold to go on" });
  const yes = button("Yes, take the repeat out", () => take(open)), whole = button("Put them under each other", () => under(open)), fine = button("It is right as it is", () => { open.seen = true; answered(open, saying(open)); }), miss = button("Add the missing one", () => more.click(), ""), more = el("input.vh", { type: "file", accept: "image/*", multiple: true, tabindex: "-1", "aria-hidden": "true", onchange: () => { place = open?.B; if (more.files.length) dz.take(more.files); more.value = ""; } }), next = button("", () => show(todo()[0]), ".sts-next"), back = button("Undo", () => undo(open.key)), tickb = el("input", { type: "checkbox", id: "sts-" + uid(), onchange: () => { open.line = tickb.checked; open.mine = open.seen = dirty = true; draw(); } }), line = el("div.fld.ck", {}, el("label", { for: tickb.id }, "Show the line between them", el("small")), tickb);
  const cutA = el("input", { type: "number", min: "0", inputmode: "numeric", id: "sts-" + uid(), onchange: () => put(open, open.A.H - Math.round(+cutA.value || 0), open.b) }), cutB = el("input", { type: "number", min: "0", inputmode: "numeric", id: "sts-" + uid(), onchange: () => put(open, open.a, Math.round(+cutB.value || 0)) });
  const exact = el("details.plus", {}, el("summary", {}, "Cut by numbers"), el("div.fld", {}, el("label", { for: cutA.id }, "Taken off the foot of the upper picture", el("small", {}, "In pixels")), cutA), el("div.fld", {}, el("label", { for: cutB.id }, "Taken off the top of the lower picture", el("small", {}, "In pixels")), cutB));
  const before = el("button.ib", { type: "button", "aria-label": "Joint before", onclick: () => step(-1) }, "↑"), after = el("button.ib", { type: "button", "aria-label": "Next joint", onclick: () => step(1) }, "↓"), shut = button("Close", () => dlg.close(), ".ghost.small.sts-shut");
  panel.append(el("div.sts-head", {}, title, before, after, shut), text, two, el("p.acts.sts-yes", {}, miss, yes, fine, next), more, el("div.sts-stagew", {}, stage), el("div.sts-mv", {}, up, down), el("p.small.sts-tip", {}, "This moves the lower picture. You can also drag it."), el("p.acts", {}, back, whole), line, exact);
  function show(j) { if (!j || busyNow) return; open = j; if (phone()) { if (!dlg.open) { dlg.append(panel); dlg.showModal(); } dlg.scrollTop = 0; } else { long.querySelector(`[data-j="${j.key}"]`)?.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); } draw(); title.focus({ preventScroll: true }); }
  const step = (d) => { const l = joints(), i = l.indexOf(open) + d; if (l[i]) show(l[i]); };
  const cutOf = (j) => sure(j.m) ? { ...seam(j.m, j.B, lowOf(j) - j.m.s), sure: 1 } : chosen(j.m, j.A, lowOf(j));
  /** After an answer: said, and with a way back. */
  function answered(j, t) { dirty = true; settle(); told.textContent = t; draw(); (next.offsetParent ? next : title).focus({ preventScroll: true }); if (!dlg.open) toast(t, { label: "Undo", run: () => undo(j.key) }); }
  function undo(key) { links.delete(key); settle(); told.textContent = "Back to how it was."; const j = links.get(key); if (j) show(j); else draw(); }
  function take(j) { const c = cutOf(j); if (!c) return; Object.assign(j, { a: c.a, b: c.b, line: false, mine: true, seen: true, moved: false, gone: c.sure ? 0 : c.to - c.from }); answered(j, c.sure ? "The repeat was taken out." : saying(j)); }
  const lowOf = (j) => { const l = live(), i = l.indexOf(j.A); return i ? links.get(l[i - 1].id + ">" + j.A.id)?.b || 0 : 0; };
  function under(j) { Object.assign(j, apart(j), { line: true, mine: true, seen: true, moved: false, gone: 0 }); answered(j, "Both pictures are whole, one under the other."); }
  function put(j, a, b) { if (!j) return; const l = live(), i = l.indexOf(j.B), next = l[i + 1] && links.get(j.B.id + ">" + l[i + 1].id); j.a = clamp(a, lowOf(j), j.A.H); j.b = clamp(b, 0, next ? next.a : j.B.H); j.gone = 0; j.mine = j.moved = j.seen = dirty = true; settle(); draw(); }
  const nudge = (d) => { const a = open.a; put(open, open.a + d, open.b); told.textContent = open.a === a ? "It cannot go further." : `The upper picture now shows ${num(open.a)} of ${num(open.A.H)} rows.`; };
  for (const [b, d] of [[up, -1], [down, 1]]) { let t, n = 0; const off = () => clearTimeout(t); b.addEventListener("pointerdown", (e) => { if (e.button) return; n = 0; const go = () => { n++; if (n > 1) nudge(d * (n > 40 ? 16 : n > 14 ? 5 : 1)); t = setTimeout(go, n === 1 ? 400 : 50); }; go(); }); for (const e of ["pointerup", "pointerleave", "pointercancel"]) b.addEventListener(e, off); b.addEventListener("click", () => { if (n < 2) nudge(d); n = 0; }); b.addEventListener("keydown", (e) => { if (e.key === "ArrowUp" || e.key === "ArrowDown") { e.preventDefault(); nudge((e.key === "ArrowUp" ? -1 : 1) * (e.shiftKey ? 20 : 1)); } }); b.addEventListener("contextmenu", (e) => e.preventDefault()); }
  stage.addEventListener("keydown", (e) => { if (e.key === "ArrowUp" || e.key === "ArrowDown") { e.preventDefault(); nudge((e.key === "ArrowUp" ? -1 : 1) * (e.shiftKey ? 20 : 1)); } });
  stage.addEventListener("pointerdown", (e) => { if (e.button || !open) return; stage.setPointerCapture(e.pointerId); const y = e.clientY, a = open.a, k = open.A.W / stage.clientWidth, j = open, mv = (x) => { if (abs(x.clientY - y) > 3 || j.a !== a) { stage.drag = true; put(j, a + Math.round((x.clientY - y) * k), j.b); } }, end = () => { stage.drag = false; stage.removeEventListener("pointermove", mv); stage.removeEventListener("pointerup", end); stage.removeEventListener("pointercancel", end); paint(); }; stage.addEventListener("pointermove", mv); stage.addEventListener("pointerup", end); stage.addEventListener("pointercancel", end); });

  // The pictures of the joint in sight, at full size. Only two are held.
  const held = new Map(); async function full(p) { if (held.has(p.id)) return held.get(p.id); if (held.size > 2) { const [k, v] = held.entries().next().value; Promise.resolve(v).then((im) => URL.revokeObjectURL(im.src), () => 0); held.delete(k); } const v = loadImage(p.file); held.set(p.id, v); const im = await v; held.set(p.id, im); return im; }
  function paint() {
    const j = open && links.get(open.key); aside.hidden = !j; if (!j) return; open = j; const guess = !!(j.m?.offer && j.ask && !j.seen), l = joints(), i = l.indexOf(j);
    const c = guess && cutOf(j), left = todo().length; title.textContent = `Between picture ${nr(j.A)} and ${nr(j.B)}`; text.textContent = c ? `${WHY[j.m.why] || ""} Everything was left in.` : saying(j) + (j.m?.why === "again" && j.ask && !j.seen ? " The pictures do not show how many of them repeat. If you know it, move the lower picture." : ""); two.hidden = !c; const sureOne = sure(j.m); yes.hidden = !(c || (sureOne && (j.line || j.moved))); yes.textContent = c ? `Yes, take it out (${num(c.to - c.from)} px)` : "Take the repeat out"; fine.hidden = !(j.ask && !j.seen); fine.textContent = c ? "No, leave both in" : j.m?.why === "again" ? "Leave both in" : j.m && sureOne ? "It is right as it is" : "Nothing is missing"; miss.hidden = !(j.ask && !j.seen && !j.m && j.A.W === j.B.W); back.hidden = !(j.mine || (j.seen && j.ask)); next.hidden = !(j.seen && left); next.textContent = `${left} left. Next one to check`;
    whole.hidden = (j.line && !j.moved) || !!c;
    line.hidden = !(j.line || !j.m || j.moved || (j.mine && j.a === j.A.H)); tickb.checked = j.line; line.querySelector("small").textContent = j.line ? `It says “${opts.val.word}”, so that everybody sees where two pictures meet.` : "Without it, nobody sees that something may be missing here."; before.disabled = i < 1; after.disabled = i >= l.length - 1; shut.hidden = !phone(); if (document.activeElement !== cutA) cutA.value = j.A.H - j.a; if (document.activeElement !== cutB) cutB.value = j.b;
    stage.setAttribute("aria-label", `The end of picture ${nr(j.A)} above, picture ${nr(j.B)} below. Arrow keys move the lower one.`); requestAnimationFrame(() => paint2(j, guess).catch((e) => console.warn(e)));
  }
  async function paint2(j, guess) {
    if (!stage.clientWidth) return; const a = await full(j.A), b = await full(j.B); if (open !== j) return; const r = Math.min(2, devicePixelRatio || 1), W = stage.clientWidth, H = stage.clientHeight; if (stage.width !== Math.round(W * r) || stage.height !== Math.round(H * r)) { stage.width = Math.round(W * r); stage.height = Math.round(H * r); }
    const g = stage.getContext("2d"), k = W / j.A.W, kb = W / j.B.W, mid = H / 2, gap = j.line ? Math.max(28, lineH(W)) : 0; g.setTransform(r, 0, 0, r, 0, 0); g.imageSmoothingQuality = "high"; g.fillStyle = "#59628C"; g.fillRect(0, 0, W, H);
    const up = mid - gap / 2, dn = mid + gap / 2, low = lowOf(j), ha = Math.min(j.a - low, up / k); g.drawImage(a, 0, j.a - ha, j.A.W, ha, 0, up - ha * k, W, ha * k); const hb = Math.min(j.B.H - j.b, (H - dn) / kb); g.drawImage(b, 0, j.b, j.B.W, hb, 0, dn, W, hb * kb);
    if (j.line) strip(g, 0, up, W, gap, opts.val.word);
    if (stage.drag) { g.globalAlpha = 0.45; const o = Math.min(j.A.H - j.a, (H - dn) / k); if (o > 0) g.drawImage(a, 0, j.a, j.A.W, o, 0, dn, W, o * k); g.globalAlpha = 1; }
    g.fillStyle = "#FFD23F"; g.strokeStyle = "#0D1B5E"; g.lineWidth = 1.5; for (const x of [0, W]) { const d = x ? -1 : 1; g.beginPath(); g.moveTo(x, mid - 9); g.lineTo(x + d * 14, mid); g.lineTo(x, mid + 9); g.closePath(); g.fill(); g.stroke(); }
    const c = guess && cutOf(j); if (!c) return; const { p, q, s, list, alone } = j.m, words = list.filter((x) => x.kind === "words"), w = two.clientWidth, P = j.A, most = (190 * P.W) / w;
    // The same lines of both, as wide as there is room. When there are too many, those around the first misfit.
    const from = c.of === "A" ? c.b : p, tall = Math.min(q - from, most), top = clamp(words.length ? words[0].y0 - tall * 0.35 : from, from, q - tall);
    const crop = (im, y, h, cap, cls, marks) => { const v = el("canvas"); v.width = w * r; v.height = Math.max(1, (h * w * r) / P.W); const x = v.getContext("2d"), z = v.width / P.W; x.drawImage(im, 0, y, P.W, h, 0, 0, v.width, v.height); if (marks) for (const m of words) { x.lineWidth = 2.5 * r; x.strokeStyle = "#E0202B"; const X = m.x0 * P.cell - 6, Y = m.y0 + (im === a ? s : 0) - y - 4; x.strokeRect(X * z, Y * z, ((m.x1 - m.x0) * P.cell + 12) * z, (m.y1 - m.y0 + 8) * z); } return el("figure" + cls, {}, el("figcaption", {}, cap), v); };
    const A1 = `the end of picture ${nr(j.A)}`, B1 = `the start of picture ${nr(j.B)}`, up1 = c.of === "A", some = tall < q - from ? ", a part of it" : "", only = up1 ? alone.foot : alone.top;
    two.replaceChildren(...[crop(a, top + s, tall, `${up1 ? "This would go" : "This stays"}: ${A1}${some}`, up1 ? ".sts-go" : "", 1), crop(b, top, tall, `${up1 ? "This stays" : "This would go"}: ${B1}${some}`, up1 ? "" : ".sts-go", 1), only && only[1] > only[0] && crop(up1 ? a : b, only[0], only[1] - only[0], `This would go too. It stands only in picture ${nr(up1 ? j.A : j.B)}`, ".sts-go", 0)].filter(Boolean));
  }

  /* ---------- Saving ---------- */
  /** The line that shows where a new picture begins. It is put between the pictures and covers nothing. */
  function strip(g, x, y, w, h, words) {
    g.fillStyle = "#fff"; g.fillRect(x, y, w, h); g.fillStyle = "#141414"; g.textAlign = "center"; g.textBaseline = "middle"; let f = h * 0.5; const t = (words || "").trim(); do { g.font = `600 ${f}px Arial, "Noto Sans", system-ui, sans-serif`; f *= 0.92; } while (t && g.measureText(t).width > w * 0.8 && f > 5); const half = t ? g.measureText(t).width / 2 + h * 0.4 : 0; if (t) g.fillText(t, x + w / 2, y + h * 0.52); const e = Math.max(1, Math.round(h * 0.05)), m = Math.round(y + h / 2 - e / 2); if (t) { g.fillRect(x, m, w / 2 - half, e); g.fillRect(x + w / 2 + half, m, w / 2 - half, e); } else g.fillRect(x, m, w, e);
  }
  function layout() {
    const W = widthOf(), l = []; let y = 0; for (const x of pieces()) { const h = x.line ? lineH(W) : Math.round(((x.to - x.from) * W) / x.p.W); if (h > 0) l.push({ ...x, y, h }); y += h; } const words = opts.val.word;
    const ink = (r) => { const x = l.find((q) => r < q.y + q.h); return !x || x.line ? (x && r > x.y ? 200 : 0) : x.p.ink[Math.min(x.p.H - 1, x.from + Math.floor(((r - x.y) * x.p.W) / W))]; };
    /** The best row for a cut between two rows: calm, and as far down as that goes. */
    const cut = (from, to) => { const r = Math.max(3, Math.round(W * 0.012)); let sum = 0, best = 1e9, at = to; for (let i = from - r; i < from + r; i++) sum += ink(Math.max(0, i)); for (let c = from; c <= to; c++) { const v = sum + ((to - c) / (to - from + 1)) * 6; if (v < best) { best = v; at = c; } sum += ink(Math.min(y - 1, c + r)) - ink(Math.max(0, c - r)); } return at; };
    let last = null; const im = async (p) => { if (last?.p !== p) { if (last) URL.revokeObjectURL(last.im.src); last = { p, im: await loadImage(p.file) }; } return last.im; };
    /** Draws the rows from..to on g. */
    const paintTo = async (g, from, to) => { g.fillStyle = "#fff"; g.fillRect(0, 0, W, to - from); for (const x of l) { if (x.y >= to || x.y + x.h <= from) continue; if (x.line) strip(g, 0, x.y - from, W, x.h, words); else { g.imageSmoothingEnabled = x.p.W !== W; g.imageSmoothingQuality = "high"; g.drawImage(await im(x.p), 0, x.from, x.p.W, x.to - x.from, 0, x.y - from, W, x.h); } } };
    return { W, H: y, cut, paintTo, end: () => { if (last) URL.revokeObjectURL(last.im.src); } };
  }
  /** A canvas of this size, or null. One that is too large stays empty without a word, so a dot is painted and read back. */
  const canvas = (w, h) => { const c = el("canvas"); c.width = w; c.height = h; try { const g = c.getContext("2d", { willReadFrequently: true }); g.fillRect(w - 1, h - 1, 1, 1); if (g.getImageData(w - 1, h - 1, 1, 1).data[3] === 255) return { c, g }; } catch { /* too large */ } c.width = c.height = 0; return null; };
  async function make(set, prog) {
    const v = opts.val, S = layout(), png = v.type === "png" || (v.type === "auto" && live().every((p) => p.png)), type = png ? "image/png" : "image/jpeg", ext = png ? "png" : "jpg", outs = [], name = "joined-screenshots";
    try {
      if (set === "pdf") {
        const P = await L.lib(), doc = await P.PDFDocument.create(), [pw, ph] = v.page === "letter" ? [612, 792] : [595.28, 841.89], edge = 28, w = (pw - edge * 2) * (S.W > S.H * 0.9 || v.big === "full" ? 1 : v.big === "mid" ? 0.62 : 0.42), rows = Math.floor(((ph - edge * 2) * S.W) / w); doc.setTitle("Joined screenshots"); let y = 0;
        while (y < S.H) { prog(y / S.H, "Making the PDF"); const end = S.H - y <= rows ? S.H : S.cut(y + Math.round(rows * 0.6), y + rows), k = canvas(S.W, end - y); if (!k) throw new UserError("This device ran out of memory. Close other pages, or join fewer pictures."); await S.paintTo(k.g, y, end); const b = await toBytes(k.c, type, 0.92), im = png ? await doc.embedPng(b) : await doc.embedJpg(b), h = ((end - y) * w) / S.W; k.c.width = 0; doc.addPage([pw, ph]).drawImage(im, { x: (pw - w) / 2, y: ph - edge - h, width: w, height: h }); y = end; await tick(); }
        const n = doc.getPageCount(); return { outs: [out(name + ".pdf", await savePdf(doc), { note: plural(n, "page") })], note: "" };
      }
      let most = v.parts === "one" ? Math.min(S.H, png ? 1e6 : 65000) : 16000, y = 0, forced = false;
      while (y < S.H) { prog(y / S.H, "Making the picture"); const end = S.H - y <= most ? S.H : S.cut(y + Math.round(most * 0.7), y + most), k = canvas(S.W, end - y); if (!k) { most = Math.min(most * 0.6, Math.floor(16.7e6 / S.W)); forced = true; if (most < 300) throw new UserError("This device ran out of memory. Close other pages, or join fewer pictures."); continue; } await S.paintTo(k.g, y, end); await tick(); let b; try { b = await toBlob(k.c, type, 0.92); } catch { most = Math.round((end - y) * 0.6); forced = true; k.c.width = 0; if (most < 300) throw new UserError("This device ran out of memory. Close other pages, or join fewer pictures."); continue; } outs.push({ b, h: end - y }); k.c.width = k.c.height = 0; y = end; }
      const n = outs.length; return { outs: outs.map((x, i) => out(`${name}${n > 1 ? "-" + (i + 1) : ""}.${ext}`, x.b, { note: `${num(S.W)} × ${num(x.h)} pixels` })), note: n < 2 ? "" : v.parts === "one" || forced ? `This device cannot hold it in one picture, so it was cut into ${n} parts, between lines where that was possible.` : `It is ${num(S.H)} pixels long. Many apps cannot open that, so it was cut into ${n} parts, between lines where that was possible.` };
    } finally { S.end(); }
  }
  async function save(kind) {
    if (busyNow) return; busyNow = true; state(); res.hidden = true; res.used = res.sig();
    try { const r = await make(kind, (p, t) => m.set(p, t)), n = todo().length; m.done(); dirty = false; results(res, r.outs, { note: [r.note, n && `${n === 1 ? "One place was" : `${n} places were`} not checked by you.`].filter(Boolean).join(" "), zip: "joined-screenshots", foot: el("p.small", {}, "Look at it once from top to foot before you send it. Keep the single screenshots as well.") }); } catch (e) { m.fail(e, false); }
    busyNow = false; state();
  }
  async function passOn(b) { if (busyNow || !live().length) return; b.disabled = busyNow = true; state(); try { const r = await make("pic", (p, t) => m.set(p, t)); m.done(); dirty = false; await handTo(document.documentElement.dataset.base + "hide-in-photo/", r.outs); } catch (e) { e instanceof UserError ? m.fail(e, false) : toast("This browser could not pass the picture on. Save it, then open it there."); } b.disabled = busyNow = false; state(); }

  let was = innerWidth; addEventListener("resize", () => { if (innerWidth === was) return; was = innerWidth; if (!phone() && dlg.open) dlg.close(); if (pics.length) build(); });
  draw(); return { take: dz.take };
}
export default { "join-screenshots": { mount } };
