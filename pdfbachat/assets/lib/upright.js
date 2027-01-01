// Rotate PDF: finds the pages that lie sideways or upside down. Pages with real text are told by their text, scans by the look of their lines, and the text reader is only asked when that is not enough.
import { $$, el, render, canvasOf, loadImage, drawn, ocr, breadth, startLangs, plural, tick } from "./core.js";
import { toast } from "./ui.js";

/* ---------- What the page looks like ---------- */
/** How much darker each dot is than the paper around it, so shadows on a phone photo do not count. deep: the ink of this page, as some scans are faint. */
export function shade(c) {
  const W = c.width, H = c.height, d = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data, N = W * H, g = new Uint8Array(N), S = W + 1, sum = new Float64Array(S * (H + 1));
  for (let y = 0, i = 0; y < H; y++) for (let x = 0, r = 0; x < W; x++, i++) { r += g[i] = (d[i * 4] * 77 + d[i * 4 + 1] * 151 + d[i * 4 + 2] * 28) >> 8; sum[(y + 1) * S + x + 1] = sum[y * S + x + 1] + r; }
  const R = Math.max(12, Math.round(Math.max(W, H) / 45)), dark = new Uint8Array(N), hist = new Uint32Array(256);
  for (let y = 0, i = 0; y < H; y++) { const a = Math.max(0, y - R), b = Math.min(H, y + R + 1); for (let x = 0; x < W; x++, i++) { const l = Math.max(0, x - R), r = Math.min(W, x + R + 1), m = (sum[b * S + r] - sum[a * S + r] - sum[b * S + l] + sum[a * S + l]) / ((b - a) * (r - l)); hist[(dark[i] = Math.max(0, m - g[i]) | 0)]++; } }
  let deep = 255; for (let n = 0; deep > 0 && (n += hist[deep]) < N * 0.0015; ) deep--;
  return { W, H, dark, deep };
}
/** Ink pieces (letters, or whole words where letters touch): [x, y, w, h]. Rules, specks and big shapes are left out. part: how dark, next to the darkest ink, still is ink. */
export function pieces({ W, H, dark, deep }, part) {
  const N = W * H, ink = new Uint8Array(N), lim = Math.max(14, Math.min(100, deep * part)); let all = 0; for (let i = 0; i < N; i++) if (dark[i] > lim) { ink[i] = 1; all++; }
  // Runs of ink in each row, joined with the runs they touch in the row above.
  const up = [], box = [], root = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }; let last = [];
  for (let y = 0; y < H; y++) {
    const row = []; let k = 0;
    for (let x = 0, o = y * W; x < W; x++) if (ink[o + x]) {
      const s = x; while (x < W && ink[o + x]) x++; let id = -1;
      while (k < last.length && last[k][1] < s) k++;
      for (let j = k; j < last.length && last[j][0] <= x; j++) { const q = root(last[j][2]); if (id < 0) id = q; else if (q !== id) { const a = box[id], b = box[q]; up[q] = id; a[0] = Math.min(a[0], b[0]); a[1] = Math.min(a[1], b[1]); a[2] = Math.max(a[2], b[2]); a[3] = Math.max(a[3], b[3]); } }
      if (id < 0) { id = up.length; up.push(id); box.push([s, y, x, y + 1]); } else { const a = box[id]; a[0] = Math.min(a[0], s); a[2] = Math.max(a[2], x); a[3] = y + 1; }
      row.push([s, x, id]);
    }
    last = row;
  }
  const big = Math.max(W, H), res = [];
  up.forEach((u, i) => { if (u !== i) return; const [x, y, X, Y] = box[i], w = X - x, h = Y - y, lo = Math.min(w, h), hi = Math.max(w, h); if (hi < big * 0.004 || lo > big * 0.06 || hi > big * 0.3 || hi > lo * 14 || (lo < 3 && hi > 8)) return; res.push([x, y, w, h]); });
  return { W, H, ink, share: all / N, list: res };
}
/** The pieces with x and y changed over. */
const flip = (l) => l.map(([x, y, w, h]) => [y, x, h, w]);
/** Rows of pieces that stand side by side at the same height: each at least three pieces, or two wide ones. */
function rows(list) {
  const cell = 32, at = new Map(), key = (x, y) => x * 4096 + y;
  list.forEach((p, i) => { for (let y = p[1] / cell | 0; y <= (p[1] + p[3]) / cell; y++) { const k = key(p[0] / cell | 0, y); at.has(k) ? at.get(k).push(i) : at.set(k, [i]); } });
  const near = (p, i) => { let best = -1, gap = 1e9; const s = p[3], end = p[0] + p[2], far = end + s * 1.6; for (let x = p[0] / cell | 0; x <= far / cell; x++) for (let y = p[1] / cell | 0; y <= (p[1] + p[3]) / cell; y++) for (const j of at.get(key(x, y)) || []) { const q = list[j]; if (j === i || q[0] + q[2] / 2 <= p[0] + p[2] / 2) continue; const r = q[3] / s, v = Math.min(p[1] + p[3], q[1] + q[3]) - Math.max(p[1], q[1]), e = q[0] - end; if (r > 0.45 && r < 2.2 && v > Math.min(p[3], q[3]) * 0.5 && e < s * 1.6 && e > -s * 0.6 && e < gap) { gap = e; best = j; } } return [best, Math.max(0, gap)]; };
  return list.map(near);
}
/**
 * Which way the lines run. -> {side: 0..1 (0 = across the page, 1 = up and down), n: pieces that had a say, lh, lv: pieces in long rows, across and up and down}
 * Letters stand closer to the next letter than to the next line. Photos have few long rows, and as many one way as the other.
 */
export function axis({ list }) {
  const a = rows(list), b = rows(flip(list)), len = (r) => { const to = r.map((x) => x[0]), from = new Set(to), n = new Uint16Array(r.length); r.forEach((_, i) => { if (from.has(i)) return; const l = []; for (let j = i; j >= 0 && l.length < 400 && !l.includes(j); j = to[j]) l.push(j); for (const j of l) n[j] = Math.max(n[j], l.length); }); return n; }, la = len(a), lb = len(b);
  let h = 0, v = 0; const sz = list.map((p) => Math.min(p[2], p[3])).sort((x, y) => x - y), mid = sz[sz.length >> 1] || 1;
  list.forEach((p, i) => {
    if (Math.max(p[2], p[3]) < mid * 0.7) return; const wide = p[2] / p[3];
    // A long flat piece is a word of joined letters.
    if (wide > 2.2 && p[2] > mid * 2.5) h += Math.min(4, wide / 1.5); else if (wide < 1 / 2.2 && p[3] > mid * 2.5) v += Math.min(4, 1 / wide / 1.5);
    const x = la[i] > 2, y = lb[i] > 2; if (x && (!y || a[i][1] < b[i][1] * 0.8)) h++; else if (y && (!x || b[i][1] < a[i][1] * 0.8)) v++;
  });
  return { side: v / (h + v || 1), n: h + v, lh: la.filter((x) => x > 5).length, lv: lb.filter((x) => x > 5).length };
}
/**
 * Which edge of the lines is the top, for lines that run across (or up the page, side = true: "top" is then the left edge).
 * English: more letters rise above the small ones than hang below. Hindi: the head line lies at the top of each word. -> {abc, bar}: above 0 = top is up, in standard deviations.
 */
export function head(P, side) {
  const { W, ink } = P, list = side ? flip(P.list) : P.list, nx = rows(list), from = new Set(nx.map((x) => x[0])), px = side ? (x, y) => ink[x * W + y] : (x, y) => ink[y * W + x]; let up = 0, down = 0, bu = 0, bd = 0;
  const seen = new Uint8Array(list.length);
  list.forEach((_, i) => {
    if (from.has(i)) return; const l = []; for (let j = i; j >= 0 && !seen[j]; j = nx[j][0]) { seen[j] = 1; l.push(list[j]); } if (l.length < 6) return;
    // Straight line through the middle half of the tops, and one through the bottoms, so a tilted line is no trouble.
    const xs = l.map((p) => p[0] + p[2] / 2), hs = l.map((p) => p[3]).sort((a, b) => a - b), h = hs[hs.length >> 1];
    const fit = (ys) => { let k = xs.map((_, j) => j), a = 0, b = 0; for (let t = 0; t < 4; t++) { let sx = 0, sy = 0, xx = 0, xy = 0; for (const j of k) { sx += xs[j]; sy += ys[j]; xx += xs[j] * xs[j]; xy += xs[j] * ys[j]; } const n = k.length, q = n * xx - sx * sx; a = q > 1 ? (n * xy - sx * sy) / q : 0; if (Math.abs(a) > 0.15) a = 0; b = (sy - a * sx) / n; const e = xs.map((x, j) => Math.abs(ys[j] - a * x - b)), lim = [...e].sort((x, y) => x - y)[Math.floor(e.length * 0.6)]; k = xs.map((_, j) => j).filter((j) => e[j] <= lim + 0.01); } return (j) => ys[j] - a * xs[j] - b; };
    const t = fit(l.map((p) => p[1])), b = fit(l.map((p) => p[1] + p[3])), m = Math.max(1.6, h * 0.16);
    l.forEach((p, j) => { if (p[3] < h * 0.6 || p[3] > h * 2.2) return; const o = -t(j), u = b(j); if (o > m && u < m * 0.7) up++; else if (u > m && o < m * 0.7) down++; });
  });
  for (const [x, y, w, h] of list) { // The fullest row of a word.
    if (w < h * 1.4 || h < 7) continue; let best = 0, at = 0, tot = 0; const r = []; for (let j = 0; j < h; j++) { let n = 0; for (let i = 0; i < w; i++) n += px(x + i, y + j); r.push(n); tot += n; if (n > best) { best = n; at = j; } }
    if (best < w * 0.8 || best < (tot / h) * 1.7) continue; const q = (at + 0.5) / h; if (q < 0.45) bu++; else if (q > 0.55) bd++;
  }
  const z = (a, b) => (a - b) / Math.sqrt(a + b + 4); return { abc: z(up, down), bar: z(bu, bd), up, down, bu, bd };
}

/* ---------- The answer for one page ---------- */
/** by: how far the page must be turned clockwise to read well, 0 to 270, or null when that is not clear. side: it lies sideways, though which way may not be known. */
const say = (by, more) => ({ by, side: by === 90 || by === 270, ...more }), MARK = 5, FINE = 3.5;
/** From the letters of a PDF page: how many run right, down, left and up as the page is shown. */
async function letters(pg) {
  const t = await pg.getTextContent(), M = pg.getViewport({ scale: 1 }).transform, way = [0, 0, 0, 0]; let n = 0;
  for (const i of t.items) {
    const k = (i.str || "").replace(/\s/g, "").length; if (!k || t.styles[i.fontName]?.vertical) continue; n += k;
    const [a, b, c, d] = i.transform, x = a * M[0] + b * M[2], y = a * M[1] + b * M[3], u = c * M[0] + d * M[2], v = c * M[1] + d * M[3]; if (x * v - y * u > 0) continue; // mirrored
    const q = Math.atan2(y, x) / (Math.PI / 2), r = Math.round(q); if (Math.abs(q - r) < 0.12) way[(r + 4) % 4] += k;
  }
  const top = way.indexOf(Math.max(...way)), by = ((4 - top) % 4) * 90; return { n, by: !n ? null : way[top] >= n * 0.85 ? by : way[0] >= n * 0.6 ? 0 : null };
}
/** Pages are asked for as pictures, longest side given. */
const picOf = (it) => (it.pg ? (z) => { const v = it.pg.getViewport({ scale: 1 }); return render(it.pg, { scale: z / Math.max(v.width, v.height) }); } : async (z) => { const im = await loadImage(it.src), k = Math.min(1, z / Math.max(im.naturalWidth, im.naturalHeight)); return canvasOf(im, im.naturalWidth * k, im.naturalHeight * k, "#fff"); });
export function spin(c, by, [x, y, w, h] = [0, 0, c.width, c.height]) {
  const o = el("canvas"); o.width = by % 180 ? h : w; o.height = by % 180 ? w : h; const g = o.getContext("2d"); g.translate(o.width / 2, o.height / 2); g.rotate((by * Math.PI) / 180); g.drawImage(c, x, y, w, h, -w / 2, -h / 2, w, h); return o;
}
/** What the look of the lines says. Without a clear answer: ask = the ways worth reading, hindi, and the busiest band of lines. */
function look(c) {
  const D = shade(c), P = pieces(D, 0.25), a = axis(P), few = a.n < 6, S = pieces(D, 0.5);
  if (P.share < 0.0006 || D.deep < 20 || (P.list.length < 4 && P.share < 0.002)) return say(null, { blank: true });
  if (few) return say(null);
  const side = a.side > 0.5, part = side ? a.side : 1 - a.side, long = side ? a.lv : a.lh, cross = side ? a.lh : a.lv, sure = a.n >= 40 && (part >= 0.85 || (part >= 0.65 && long >= 40 && long > cross * 5));
  if (!sure && part < 0.85 && (long < 20 || long < cross * 2.5)) return say(null);
  const h = head(S, side), hindi = h.bu + h.bd >= 8 && Math.max(h.bu, h.bd) > 3 * Math.min(h.bu, h.bd) && h.bu + h.bd > (h.up + h.down) * 0.4;
  const z = Math.abs(h.bar) > Math.abs(h.abc) ? h.bar : h.abc, no = z === h.bar ? h.abc : h.bar, clear = no * Math.sign(z) > -2, by = side ? (z > 0 ? 90 : 270) : z > 0 ? 0 : 180;
  // Letters hang the other way in Tamil and in rows of numbers, so without a head line a turn is always checked by reading. In Arabic they do so too, and its base line looks like a head line, so where it is read here even an upright page is checked.
  if (sure && clear && Math.abs(z) >= (by || z !== h.bar ? MARK : FINE) && (by ? hindi && z === h.bar : !startLangs().includes("ara"))) return say(by);
  const near = side ? (z < 0 ? [270, 90] : [90, 270]) : z < 0 ? [180, 0] : [0, 180], L = P.list, w = side ? c.width : c.height, k = side ? 0 : 1, bin = new Float64Array(21); for (const p of L) bin[Math.min(19, Math.floor(((p[k] + p[k + 2] / 2) / w) * 20))]++;
  let best = -1, at = 0; for (let i = 0; i <= 15; i++) { let n = 0; for (let j = i; j < i + 5; j++) n += bin[j]; if (n > best) { best = n; at = i; } }
  return { by: null, side: sure && side, ask: near, hindi, band: side ? [at / 20, 0, 5 / 20, 1] : [0, at / 20, 1, 5 / 20] };
}
/** Makes a scan easy to read: white paper, dark ink, no shadows. Table lines get in the way, so long straight ones are painted over. across and down: how long counts as long, longer than any head line of a Hindi word. */
function wipe(c, across, down) {
  const W = c.width, H = c.height, g = c.getContext("2d"), im = g.getImageData(0, 0, W, H), d = im.data, D = shade(c), { dark, deep } = D, lim = Math.max(14, deep * 0.35), a = deep * 0.2, k = 255 / Math.max(12, deep * 0.45);
  // Only what looks like letters is kept, with a little room for dots and signs: noise and pictures make reading very slow.
  const L = pieces(D, 0.3).list, x = rows(L), y = rows(flip(L)), keep = new Uint8Array(W * H), by = new Set([...x, ...y].map((q) => q[0]));
  L.forEach(([l, t, w, h], i) => { if (x[i][0] < 0 && y[i][0] < 0 && !by.has(i)) return; const e = Math.round(Math.min(w, h, 40) * 0.5) + 2; for (let q = Math.max(0, t - e); q < Math.min(H, t + h + e); q++) keep.fill(1, q * W + Math.max(0, l - e), q * W + Math.min(W, l + w + e)); });
  for (let i = 0; i < dark.length; i++) d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = keep[i] ? 255 - (dark[i] - a) * k : 255;
  const go = (n, len, at, min) => { for (let a = 0; a < n; a++) for (let b = 0, s = -1; b <= len; b++) { if (b < len && dark[at(a, b)] > lim) { if (s < 0) s = b; } else if (s >= 0) { if (b - s >= min) for (let q = s; q < b; q++) for (let e = Math.max(0, a - 1); e <= Math.min(n - 1, a + 1); e++) { const i = at(e, q) * 4; d[i] = d[i + 1] = d[i + 2] = 255; } s = -1; } } };
  go(H, W, (a, b) => a * W + b, across); go(W, H, (a, b) => b * W + a, down); g.putImageData(im, 0, 0);
}
/** Reads the same lines each way: real words come out one way only. */
async function read(shot, r, reader) {
  const c = await shot(2200), late = () => performance.now() > t0 + 10000, W = c.width, H = c.height, up = r.ask[0] % 180; wipe(c, up ? 90 : 300, up ? 300 : 90);
  const score = async (w, by, box) => { const data = await w(spin(c, by, box)); if (!data) return null; let n = 0, s = 0; for (const b of data.blocks || []) for (const p of b.paragraphs) for (const l of p.lines) for (const x of l.words) { const t = x.text.replace(/[^\p{L}\p{M}]/gu, ""); if (/^[\d.,/-]{6,}$/.test(x.text) && x.confidence > 80) { n++; s += 4; } else if (breadth(t) > 2 && x.confidence > 60 && t.length > x.text.length * 0.6) { n++; s += ((x.confidence - 50) / 50) * Math.min(10, t.length); } } return { by, n, s }; };
  let t0 = Infinity; const band = r.band.map((v, i) => Math.round(v * (i % 2 ? H : W)));
  // The busiest lines first, then the same in the other script, then the whole page.
  for (const [hi, box] of [[r.hindi, band], [!r.hindi, band], [r.hindi, undefined]]) {
    const w = await reader(hi), l = []; if (t0 === Infinity) t0 = performance.now(); for (const by of r.ask) { if (late()) return null; const q = await score(w, by, box); if (!q) return null; if (q.n >= 10 && q.s > 60) return by; l.push(q); }
    l.sort((a, b) => b.s - a.s); const [a, b] = l; if (((a.n >= 4 && a.s > 12) || (a.n > 2 && a.s > 15)) && a.s > b.s * 2.5 + 4) return a.by;
  }
  return null;
}
/** Letters without the bar of Hindi: English, with the language that is read most here. */
const other = () => [...startLangs().filter((k) => !/^(eng|hin|mar|ben|guj|tam|tel|kan)$/.test(k)).slice(0, 1), "eng"].join("+");
/** The text reader, loaded when first asked for. A picture full of noise can keep it busy for a minute, so each reading has a limit; then, or on stop, it is let go and the answer is null. */
export function readers(limit = 12000) {
  const w = {}; let halt = () => {}; const me = { bad: false, off: false,
    async get(hi) { const k = hi ? 1 : 0; let q; if (me.bad) throw new Error("no text reader"); try { q = await (w[k] ||= ocr(hi ? "hin+eng" : other())); } catch (e) { delete w[k]; me.bad = true; throw e; }
      return async (c) => { if (me.off) return null; let t; const r = await Promise.race([q.recognize(c, {}, { blocks: true }).then((x) => x.data, () => null), new Promise((ok) => { halt = () => ok(null); t = setTimeout(halt, limit); })]); clearTimeout(t); if (!r) { delete w[k]; q.terminate().catch(() => {}); } return r; }; },
    end() { me.off = true; halt(); for (const k in w) { w[k].then((q) => q.terminate(), () => {}); delete w[k]; } } }; return me;
}
/** it: {pg} or {src: picture address}. reader from readers(); without it only the cheap signs are used. */
export async function wayOf(it, reader, stopped = () => false) {
  let t = { n: 0, by: null }, under = null;
  if (it.pg) {
    t = await letters(it.pg);
    if (t.n >= 12) {
      if (!reader) return say(t.by);
      const d = await drawn(it.pg), A = d.w * (d.h_ || 1) || 0, v = it.pg.getViewport({ scale: 1 }), cover = Math.max(0, ...d.pics.map((p) => (p.x2 - p.x) * (p.y2 - p.y))) / (A || v.width * v.height), len = (l) => l.reduce((n, x) => n + x.s.length, 0), hidden = len(d.ink.filter((x) => x.hidden)) > len(d.ink) * 0.6;
      if (cover < 0.55 || (!hidden && t.n > 200)) return say(t.by);
      under = hidden ? "text" : "stamp"; // A scan, with words read earlier or a line stamped on it.
    }
  }
  const shot = picOf(it), c = await shot(1500), r = look(c); c.width = c.height = 0;
  if (r.by != null) return r; const fits = under === "text" && !(r.side && !(t.by % 180)); if (fits && (!reader || !r.ask || r.ask[0] === t.by)) return say(t.by);
  if (!r.ask) return t.n && t.by === 0 && !r.blank ? say(0) : r;
  if (reader && !stopped()) { const by = await read(shot, r, reader); if (by != null) return say(by); }
  return fits ? say(t.by) : under === "stamp" && t.by === 0 && !r.side ? say(0) : r;
}

/* ---------- On the desk of Rotate PDF ---------- */
const MAXTEXT = 300, MAXPIC = 20, ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12a7 7 0 1 1-2-5M19 3v5h-5"/></svg>';
/** d: the parts of the desk in organizer.js. Returns what to do each time the desk is drawn. */
export default function (d) {
  // got: answers by page of a file. seen: what was done with a paper on the desk {st: turned | check, was, ok: looked at, no: put back by hand}.
  const got = new Map(), seen = new Map(), key = (p) => p.src + ":" + (p.i ?? 0); let mode = "", known = 0, stop = false, note = "", quick = 0, offer = [], at = 0, engine = null, unread = false;
  const ask = el("div.up-ask", { role: "status", hidden: true }), see = el("div.up-see", { hidden: true }), list = el("ol.up-list", { "aria-label": "Pages to check" }), nth = el("b"), prev = el("button.btn.ghost.small", { type: "button", onclick: () => go(-1) }, "Previous"), next = el("button.btn.ghost.small", { type: "button", onclick: () => go(1) }, "Next");
  see.append(list, el("div.up-nav", {}, prev, nth, next)); d.info.closest(".dockin").before(ask); d.grid.parentNode.after(see);
  const is = (p) => { const s = seen.get(p.id); return !s ? "" : s.st === "turned" ? (p.rot !== s.was ? "turned" : "") : !s.ok && p.rot === s.was ? "check" : ""; };
  const by = (st) => d.list.filter((p) => is(p) === st), num = (p) => p.tag || String(d.list.indexOf(p) + 1), stopAsk = () => { quick++; offer = []; ask.hidden = true; };
  const item = async (p) => { const s = d.srcs.get(p.src); return s.pdf ? { pg: await s.js.getPage(p.i + 1) } : { src: (s.url ||= URL.createObjectURL(new Blob([s.bytes]))) }; };
  const lying = (n, l) => { const s = l.filter((x) => x.side).length; return `${plural(n, "page")} look${n === 1 ? "s" : ""} ${s === l.length ? "sideways" : s ? "sideways or upside down" : "upside down"}`; };

  /** Once for each new file, and only from what costs little: the text of the pages, and the look of a few scans. */
  async function peek() {
    const me = ++quick; let pics = 0; offer = []; await new Promise((r) => setTimeout(r, 500));
    for (const p of d.list.slice(0, MAXTEXT)) {
      if (me !== quick) return; if (p.blank || got.has(key(p)) || seen.has(p.id)) continue;
      try { const it = await item(p); if ((!it.pg || !(await it.pg.getTextContent()).items.length) && ++pics > MAXPIC) continue; const r = await wayOf(it); if (r.by || r.side) offer.push({ id: p.id, side: r.side }); } catch { /* said when asked */ }
      await tick();
    }
    if (me === quick) d.mark();
  }
  async function find() {
    stopAsk(); mode = "work"; stop = false; note = ""; show(false); d.sel.clear(); d.mark(); d.hb.querySelector("button")?.focus();
    const R = (engine = readers()), done = new Set(); let blank = 0, k = 0;
    for (;;) {
      const p = d.list.find((x) => !done.has(x.id)); if (!p || stop) break; done.add(p.id); k = d.list.indexOf(p) + 1; d.m.set(done.size / (d.list.length + 1), `Looking at page ${k} of ${d.list.length}`);
      if (p.blank || got.has(key(p))) continue;
      try { const r = await wayOf(await item(p), R.get, () => stop); if (!stop) got.set(key(p), r); } catch (e) { console.warn(e); if (!stop && !R.bad) got.set(key(p), say(null)); else if (R.bad) got.delete(key(p)); done.bad = true; }
      await tick();
    }
    R.end(); engine = null; d.m.done(); const total = d.list.length; let n = 0;
    const plan = d.list.filter((p) => done.has(p.id) && !p.blank && !seen.get(p.id)?.no).map((p) => [p, got.get(key(p)) || (stop ? null : say(null))]).filter((x) => x[1]);
    if (plan.some(([p, r]) => r.by != null && r.by !== p.rot)) d.keep();
    for (const [p, r] of plan) {
      if (r.blank) { blank++; continue; }
      if (r.by == null) { if (!seen.get(p.id)?.ok) seen.set(p.id, { st: "check", was: p.rot }); } else if (r.by !== p.rot) { seen.set(p.id, { st: "turned", was: p.rot }); p.rot = r.by; n++; }
    }
    known = d.srcs.size; const t = by("turned").length, c = by("check").length, own = d.list.filter((p) => done.has(p.id) && seen.get(p.id)?.no && got.get(key(p))?.by !== p.rot).length; mode = "said"; unread = R.bad;
    note = [stop && `Stopped at page ${k} of ${total}.`, own && `${plural(own, "page")} you put back ${own === 1 ? "was" : "were"} left alone.`, !t && !own && (stop || c ? `No ${c && !stop ? "other " : ""}sideways pages found${stop ? " so far" : ""}.` : blank === plan.length && blank ? "Only blank pages here." : "All pages look the right way up. Do they lean a little? Straighten scans turns them level."), done.bad && R.bad && "The text reader did not load, so some scans could not be checked. They are marked. Check your connection."].filter(Boolean).join(" ");
    if (!n) d.mark(); else d.draw(); d.hb.querySelector("button")?.focus();
  }
  const unturn = (ps) => { d.keep(); for (const p of ps) { const s = seen.get(p.id); p.rot = s.was; s.no = true; } };
  function allBack() { const t = by("turned"); if (t.length) unturn(t); for (const p of by("check")) seen.get(p.id).ok = true; mode = ""; show(false); d.draw(); toast(t.length ? `${plural(t.length, "page")} put back.` : "Marks taken off."); }

  /* The pages to check, large. On a phone one at a time. */
  let cards = [];
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { io.unobserve(e.target); paint(e.target); } }), { rootMargin: "400px" });
  async function paint(li) {
    const p = d.list.find((x) => x.id === li.p); if (!p) return; const box = li.querySelector(".up-pic"), me = (li.n = (li.n || 0) + 1);
    try { const c = await picOf(await item(p))(1100), o = p.rot ? spin(c, p.rot) : c; if (me === li.n) { o.setAttribute("role", "img"); o.setAttribute("aria-label", `Page ${num(p)} as it will be saved`); box.replaceChildren(o); } } catch { box.textContent = "This page could not be drawn."; }
  }
  function go(n) { const l = $$("li", list); at = Math.max(0, Math.min(l.length - 1, at + n)); l.forEach((x, i) => x.classList.toggle("now", i === at)); nth.textContent = l.length ? `${at + 1} of ${l.length}` : ""; prev.disabled = !at; next.disabled = at >= l.length - 1; if (l[at] && !l[at].n) paint(l[at]); if (n && see.getBoundingClientRect().top < 0) see.scrollIntoView({ block: "start" }); }
  function card(id) {
    const p = d.list.find((x) => x.id === id), s = seen.get(id), li = el("li"); li.p = id; if (!p) return null;
    const tag = el("span.up-tag"), back = el("button.lnk", { type: "button", onclick: () => { unturn([p]); fresh(true); } }, "Put back"), good = el("button.btn.small", { type: "button", onclick: () => { s.ok = true; if (cards.every((x) => seen.get(x)?.ok)) { mode = ""; show(false); d.mark(); toast("All of these are checked."); d.hb.querySelector("button")?.focus(); return; } fresh(); const l = $$("li", list), k = [...l.keys()].map((i) => (at + 1 + i) % l.length).find((i) => !seen.get(l[i].p)?.ok); if (matchMedia("(max-width:760px)").matches) { go(k - at); l[k].querySelector("button")?.focus(); } } }, "Right way up"), turn = el("button.btn.ghost.small", { type: "button", onclick: () => { d.keep(); p.rot = (p.rot + 90) % 360; s.ok = false; fresh(true); } }, "Turn");
    const fresh = (pic) => { const st = s.ok ? "ok" : is(p); tag.className = "up-tag " + (st || "none"); tag.innerHTML = st === "turned" ? ARROW : ""; tag.append(st === "ok" ? "Checked" : st === "turned" ? "Turned" : st === "check" ? "Check this page" : "As it was"); back.hidden = p.rot === s.was; if (pic) { paint(li); d.draw(); } };
    li.append(el("p.up-cap", {}, el("b", {}, `Page ${num(p)}`), tag), el("div.up-pic"), el("div.acts", {}, good, turn, back)); fresh(); return li;
  }
  function show(on) {
    io.disconnect(); see.hidden = !on; d.s2.classList.toggle("up-only", on); if (!on) { list.replaceChildren(); cards = []; return; }
    d.sel.clear(); cards = [...by("turned"), ...by("check")].map((p) => p.id); const at0 = new Map(d.list.map((p, i) => [p.id, i])); cards.sort((a, b) => at0.get(a) - at0.get(b)); cards.forEach((id) => { seen.get(id).ok = false; });
    list.replaceChildren(...cards.map(card).filter(Boolean)); at = 0; go(0); $$("li", list).forEach((x) => io.observe(x)); see.scrollIntoView({ block: "start" });
  }

  const B = (label, pic, fn) => d.B(label, pic, fn);
  return () => {
    if (d.srcs.size > known && mode !== "work") { known = d.srcs.size; mode = ""; note = ""; if (!see.hidden) show(false); if (d.list.length) peek(); }
    if (!d.list.length) { stop = true; stopAsk(); if (mode !== "work") mode = ""; if (!see.hidden) show(false); }
    // A page taken away or put back with Undo leaves the large view too.
    if (!see.hidden) { for (const li of $$("li", list)) if (!d.list.some((p) => p.id === li.p)) li.remove(); if (!list.children.length) show(false); }
    for (const li of $$("li", d.grid)) {
      const p = d.list.find((x) => x.id === li.dataset.id), st = p && is(p), old = li.querySelector(".up-tag"); if (old?.st === st) continue; old?.remove(); li.setAttribute("aria-label", li.getAttribute("aria-label").replace(/, (turned|check this page)$/, "") + (st ? `, ${st === "turned" ? "turned" : "check this page"}` : "")); if (!st) continue;
      const t = el("span.up-tag." + st); t.st = st; t.innerHTML = st === "turned" ? ARROW : ""; t.append(st === "turned" ? "Turned" : "Check this page"); li.append(t);
    }
    const l = offer.filter((o) => { const p = d.list.find((x) => x.id === o.id); return p && !p.rot; }), was = [...d.hb.children].indexOf(document.activeElement), t = by("turned"), c = by("check");
    ask.hidden = !l.length || !!mode; if (!ask.hidden && ask.n !== l.length) { ask.n = l.length; ask.replaceChildren(el("b", {}, `${lying(l.length, l)}. Turn ${l.length === 1 ? "it" : "them"}?`), el("span.acts", {}, el("button.btn.small", { type: "button", onclick: find }, l.length === 1 ? "Turn it" : "Turn them"), el("button.lnk", { type: "button", onclick: () => { stopAsk(); d.mark(); } }, "Not now"))); }
    if (ask.hidden) ask.n = 0;
    if (mode === "said" && !note && !t.length && !c.length) { mode = ""; if (!see.hidden) show(false); }
    d.hb.classList.remove("six"); if (mode === "work") {
      d.go.disabled = true; d.info.textContent = "Finding sideways pages"; d.hb.replaceChildren(B("Stop", "blank", () => { stop = true; d.m.set(1, "Stopping"); engine?.end(); }));
    } else if (d.sel.size) {
      const h = t.filter((p) => d.sel.has(p.id)); if (h.length) { d.hb.append(B("Put back", "left", () => { unturn(h); d.sel.clear(); d.draw(); })); d.hb.classList.add("six"); }
    } else if (mode === "said") {
      d.info.textContent = [note, t.length && `${plural(t.length, "page")} turned. Check ${t.length === 1 ? "it" : "them"}.`, c.length && !unread && `${plural(c.length, "page")} ${c.length === 1 ? "has" : "have"} too few clear words to tell.`].filter(Boolean).join(" ");
      d.hb.replaceChildren(...(t.length + c.length ? [see.hidden ? B("Show only these", "blank", () => { show(true); d.mark(); d.hb.querySelector("button")?.focus({ preventScroll: true }); }) : B("Show all pages", "blank", () => { show(false); d.mark(); d.hb.querySelector("button")?.focus({ preventScroll: true }); }), t.length && B("Put all back", "left", allBack)] : []).filter(Boolean), B("Done", "all", () => { mode = ""; note = ""; show(false); d.mark(); d.hb.querySelector("button")?.focus(); }));
    } else if (d.hb.children.length === 3) { const b = B("Find sideways pages", "swap", find); b.disabled = !d.list.length; d.hb.children[1].after(b); }
    if (was >= 0 && !d.hb.contains(document.activeElement)) (d.hb.children[was] || d.hb.lastChild)?.focus();
  };
}
