// Certificates for a whole class: paste the names, pick a design, get one page for each person. Every design here is drawn by our own code.
// A page is a list of plain drawing items in points, y down. The preview (canvas) and the PDF both draw the same list, so they agree.
// Letters the built-in PDF fonts lack (Hindi and others) are shaped by the browser, traced word by word into outlines, and each word is stored once.
import { dayWay } from "./langs.js";
import { L, FAM, el, out, savePdf, openJs, openLib, render, toBytes, loadImage, download, zipAll, tick, plural, rgbOf, startsRtl, stem, PAPERS, paperHere, paperOf, paperSize, inIndia, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, toast, dialog } from "./ui.js";
import { button, choice, onlyOwn, paperPick } from "./kit.js";

const { PI, sin, cos, min, max, round, abs, ceil } = Math, clamp = (v, a, b) => min(b, max(a, v)), n2 = (v) => +v.toFixed(2), A4 = [595.28, 841.89], KEY = "pb-cert", MOST = 2000, NAMES3 = inIndia() ? ["Asha Verma", "Ravi Kumar", "Meena Joshi"] : ["Maria Lopez", "James Okafor", "Li Wei"];

/* ---------- Shapes. A path is a list of [letter, ...points] ---------- */
const poly = (pts, open) => [...pts.map(([x, y], i) => [i ? "L" : "M", x, y]), ...(open ? [] : [["Z"]])], rect = (x, y, w, h) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]);
const move = (p, [a, b, c, d, e, f]) => p.map(([k, ...v]) => { const r = [k]; for (let i = 0; i < v.length; i += 2) r.push(a * v[i] + c * v[i + 1] + e, b * v[i] + d * v[i + 1] + f); return r; });
/** Turned by an angle in degrees, made k times larger, then put at x, y. */
const put = (p, x, y, deg = 0, k = 1) => { const r = (deg * PI) / 180; return move(p, [cos(r) * k, sin(r) * k, -sin(r) * k, cos(r) * k, x, y]); };
const Q = 0.5523, circ = (x, y, r) => [["M", x + r, y], ["C", x + r, y + r * Q, x + r * Q, y + r, x, y + r], ["C", x - r * Q, y + r, x - r, y + r * Q, x - r, y], ["C", x - r, y - r * Q, x - r * Q, y - r, x, y - r], ["C", x + r * Q, y - r, x + r, y - r * Q, x + r, y], ["Z"]];
const around = (n, f) => Array.from({ length: n }, (_, i) => f(i, (i / n) * 2 * PI)), polar = (x, y, n, r) => poly(around(n, (i, a) => [x + r(a) * sin(a), y - r(a) * cos(a)]));
const star = (x, y, r, k = 0.45, n = 5) => poly(around(n * 2, (i, a) => [x + r * (i % 2 ? k : 1) * sin(a), y - r * (i % 2 ? k : 1) * cos(a)]));
const scallop = (x, y, r, n, deep) => polar(x, y, n * 5, (a) => r - deep + deep * abs(cos((a * n) / 2)) ** 0.7);
/** A petal from the origin up to -l, widest at b of its length. */
const petal = (l, w, b = 0.45) => [["M", 0, 0], ["C", -w * 0.9, -l * b * 0.6, -w * 0.75, -l * (b + 0.25), 0, -l], ["C", w * 0.75, -l * (b + 0.25), w * 0.9, -l * b * 0.6, 0, 0], ["Z"]];
const quarter = (s) => [["M", 0, 0], ["L", s, 0], ["C", s, s * Q, s * Q, s, 0, s], ["Z"]];
const F = (d, f) => ({ d, f }), S = (d, s, w = 1) => ({ d, s, w }), CLIP = (d) => ({ clip: d }), END = { end: 1 };
const mix = (a, b, t) => "#" + rgbOf(a).map((v, i) => round((v + (rgbOf(b)[i] - v) * t) * 255).toString(16).padStart(2, "0")).join("");

/* ---------- Letters ---------- */
const DEVA = `"Noto Serif Devanagari","Kohinoor Devanagari","Nirmala UI","Noto Sans Devanagari",Mangal`, ASC = 0.76, DESC = 0.25;
const font = (id, o) => ({ id, w: 400, ...o }), FONT = {
  times: font("times", { std: "TimesRoman", fam: FAM.serif[4] }), timesB: font("timesB", { std: "TimesRomanBold", fam: FAM.serif[4], w: 700 }), timesI: font("timesI", { std: "TimesRomanItalic", fam: FAM.serif[4], it: true }), timesBI: font("timesBI", { std: "TimesRomanBoldItalic", fam: FAM.serif[4], w: 700, it: true }),
  helv: font("helv", { std: "Helvetica", fam: FAM.sans[4] }), helvB: font("helvB", { std: "HelveticaBold", fam: FAM.sans[4], w: 700 }),
  hand: font("hand", { ttf: true, fam: "CertHand", deva: true }), gab: font("gab", { fam: "Gabarito", w: 800 }), gabM: font("gabM", { fam: "Gabarito", w: 600 }),
};
/** Scripts whose signs sit above and below the letters, and must never be spaced out or slanted. */
const TALL = /[\u0590-\u109F\u1780-\u17FF\uFB1D-\uFDFF\uFE70-\uFEFC]/, RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/, HINDI = /[\u0900-\u097F]/, EMOJI = /\p{Extended_Pictographic}/u;
const ruler = el("canvas", { width: 1, height: 1 }).getContext("2d"), here = new URL("../fonts/hand/", import.meta.url).href;
let std = {}, handFile, ownDeva = false, sysDeva; const widths = new Map(), glyphs = new Map();
/** The browser's font line for a text. Our own Hindi letters are used for handwriting, or when the device has none. */
const css = (f, t, px) => { const d = HINDI.test(t) ? (f.deva || (ownDeva && !sysDeva) ? "CertDeva," : DEVA + ",") : "", at = f.fam.lastIndexOf(","); return `${f.it && !TALL.test(t) ? "italic " : ""}${f.w} ${px}px ${at < 0 ? f.fam + "," + d + "sans-serif" : f.fam.slice(0, at + 1) + d + f.fam.slice(at + 1)}`; };
const inkOf = (ch, line = "40px serif") => { const c = el("canvas", { width: 64, height: 64 }), g = c.getContext("2d", { willReadFrequently: true }); g.font = line; g.fillText(ch, 4, 46); return g.getImageData(0, 0, 64, 64).data.join(); };
/** Loads what these words need before anything is measured. */
let started; const start = () => (started ||= (async () => {
  const P = await L.lib(), doc = await P.PDFDocument.create(); for (const f of Object.values(FONT)) if (f.std) { const e = await doc.embedFont(P.StandardFonts[f.std]); std[f.id] = { has: new Set(e.getCharacterSet()), w: (c) => e.widthOfTextAtSize(c, 1) }; }
  handFile = await (await fetch(here + "casual.ttf")).arrayBuffer(); const { readTtf } = await import("./own/ttf.js"), t = readTtf(handFile); std.hand = { has: new Set(t.map.keys()), w: (c) => t.wide(t.map.get(c.codePointAt(0)) || 0) / 1000 };
  document.fonts.add(await new FontFace("CertHand", handFile.slice(0)).load()); await Promise.all([document.fonts.load("800 20px Gabarito", "Aā₹"), document.fonts.load("600 20px Gabarito", "Aā₹")]).catch(() => {});
  sysDeva = inkOf("क") !== inkOf("म");
})());
const needHindi = async (hand) => { if (ownDeva || (sysDeva && !hand)) return; document.fonts.add(await new FontFace("CertDeva", `url(${here}kalam-devanagari-400-normal.woff2)`).load()); ownDeva = true; widths.clear(); glyphs.clear(); };
/** True when the PDF can hold the text as real letters. */
const plain = (f, t) => { const s = std[f.id]; if (!s) return false; for (const c of t) if (!s.has.has(c.codePointAt(0))) return false; return true; };
const pieces = (t, ls) => (RTL.test(t) ? [t] : ls && !TALL.test(t) ? [...t] : t.split(/( )/).filter(Boolean));
/** Width of a line when its size is 1. ls: extra space between letters. */
function wide(f, t, ls = 0) {
  const k = f.id + ls + "|" + t; let w = widths.get(k); if (w != null) return w;
  if (plain(f, t)) { w = 0; for (const c of t) w += std[f.id].w(c); w += ls * max(0, [...t].length - 1); }
  else { const p = pieces(t, ls); w = p.reduce((a, x) => { ruler.fontKerning = "auto"; ruler.font = css(f, t, 100); return a + ruler.measureText(x).width / 100; }, 0) + (TALL.test(t) ? 0 : ls * (p.length - 1)); }
  if (widths.size > 60000) widths.clear(); widths.set(k, w); return w;
}
/** Outline of a filled picture: walks the edge between ink and paper, then drops the points that make no difference. */
function trace(a, W, H) {
  const next = new Int32Array(W * H * 2).fill(-1), at = (x, y) => a[(y * W + x) * 4 + 3], T = 127.5, h = (x, y) => (y * W + x) * 2, v = (x, y) => (y * W + x) * 2 + 1;
  for (let y = 0; y < H - 1; y++) for (let x = 0; x < W - 1; x++) {
    const k = (at(x, y) > T ? 8 : 0) | (at(x + 1, y) > T ? 4 : 0) | (at(x + 1, y + 1) > T ? 2 : 0) | (at(x, y + 1) > T ? 1 : 0); if (!k || k === 15) continue;
    const t = h(x, y), b = h(x, y + 1), l = v(x, y), r = v(x + 1, y);
    if (k === 1) next[l] = b; else if (k === 2) next[b] = r; else if (k === 3) next[l] = r; else if (k === 4) next[r] = t; else if (k === 5) { next[l] = t; next[r] = b; } else if (k === 6) next[b] = t; else if (k === 7) next[l] = t; else if (k === 8) next[t] = l; else if (k === 9) next[t] = b; else if (k === 10) { next[t] = r; next[b] = l; } else if (k === 11) next[t] = r; else if (k === 12) next[r] = l; else if (k === 13) next[r] = b; else next[b] = l;
  }
  const spot = (e) => { const i = e >> 1, x = i % W, y = (i / W) | 0, p = at(x, y), q = e & 1 ? at(x, y + 1) : at(x + 1, y), t = (T - p) / (q - p); return e & 1 ? [x, y + t] : [x + t, y]; }, rings = [];
  for (let e = 0; e < next.length; e++) {
    if (next[e] < 0) continue; const p = []; for (let q = e; q >= 0 && next[q] >= 0; ) { p.push(spot(q)); const n = next[q]; next[q] = -1; q = n; } if (p.length < 4) continue;
    let far = 0, best = 0; p.forEach((q, i) => { const d = (q[0] - p[0][0]) ** 2 + (q[1] - p[0][1]) ** 2; if (d > best) { best = d; far = i; } }); const keep = new Uint8Array(p.length + 1), ring = p.concat([p[0]]), st = [[0, far], [far, p.length]]; keep[0] = keep[far] = 1;
    while (st.length) { const [i, j] = st.pop(), [x, y] = ring[i], dx = ring[j][0] - x, dy = ring[j][1] - y, len = Math.hypot(dx, dy) || 1; let m = 0, w = 0; for (let k = i + 1; k < j; k++) { const d = abs((ring[k][0] - x) * dy - (ring[k][1] - y) * dx) / len; if (d > w) { w = d; m = k; } } if (w > 0.16) { keep[m] = 1; st.push([i, m], [m, j]); } }
    rings.push(p.filter((_, i) => keep[i]));
  }
  return rings;
}
const facing = (g, t) => { if (startsRtl(t)) { g.direction = "rtl"; g.textAlign = "left"; } };
/** One shaped word: {ops, k} where k turns its units into a size of 1, or a small picture for an emoji. */
function glyph(f, t, line) {
  const key = css(f, line, 1) + "|" + t; let g = glyphs.get(key); if (g) return g;
  ruler.fontKerning = "auto"; ruler.font = css(f, line, 100); const m = ruler.measureText(t), l = max(0, m.actualBoundingBoxLeft) / 100, r = max(m.width, m.actualBoundingBoxRight) / 100, up = max(0.2, m.actualBoundingBoxAscent / 100), dn = max(0.1, m.actualBoundingBoxDescent / 100), em = min(160, 7000 / (l + r + 0.1)), pad = 3;
  const c = el("canvas", { width: ceil((l + r) * em) + pad * 2, height: ceil((up + dn) * em) + pad * 2 }), q = c.getContext("2d", { willReadFrequently: true }), ox = pad + l * em, oy = pad + up * em; q.fontKerning = "auto"; q.font = css(f, line, em); facing(q, t); q.fillText(t, ox, oy);
  if (EMOJI.test(t)) g = { pic: picOf(c), k: 1 / em, x: -ox, y: -oy };
  else { const s = []; for (const p of trace(q.getImageData(0, 0, c.width, c.height).data, c.width, c.height)) s.push(p.map(([x, y], i) => `${+(x - ox).toFixed(1)} ${+(y - oy).toFixed(1)} ${i ? "l" : "m"}`).join(" ") + " h"); g = { ops: s.length ? s.join("\n") + "\nf*" : "", k: 1 / em, box: [-ox, -oy, c.width - ox, c.height - oy].map(ceil) }; }
  g.id = glyphs.size; glyphs.set(key, g); return g;
}
/** The device's own letters are missing for these: they would print as empty boxes. */
const boxed = new Map(), lacks = (t) => [...new Set(t)].filter((c) => { if (c < "\u0370" || /[\s\p{M}\p{P}\p{Cf}\p{S}]/u.test(c) || HINDI.test(c)) return false; if (!boxed.has(c)) { const b = (lacks.b ||= inkOf("\u0378")); boxed.set(c, inkOf(c) === b); } return boxed.get(c); });

/* ---------- Text into lines ---------- */
const cut = (t) => (Intl.Segmenter ? [...new Intl.Segmenter().segment(t)].map((s) => s.segment) : t.match(/\P{M}\p{M}*/gu) || []);
function wrap(f, t, w, ls) {
  const fit = (w, done = []) => { let l = ""; for (let x of t.split(" ")) { while (wide(f, x, ls) > w && x.length > 1) { const c = cut(x); let n = c.length - 1; while (n > 1 && wide(f, c.slice(0, n).join(""), ls) > w) n--; if (l) done.push(l); l = ""; done.push(c.slice(0, n).join("")); x = c.slice(n).join(""); } const j = l ? l + " " + x : x; if (l && wide(f, j, ls) > w) { done.push(l); l = x; } else l = j; } if (l) done.push(l); return done; };
  const r = fit(w); if (r.length < 2) return r; let a = w * 0.5, b = w; for (let i = 0; i < 7; i++) { const m = (a + b) / 2; fit(m).length > r.length ? (a = m) : (b = m); } return fit(b); // evens out the lines
}
/** Lines and size for one text in a box w wide. b: {f, s, ls, lines: most lines}. A name or heading shrinks a little first, then takes two lines, then shrinks on. */
function fitText(b, pars, w, k = 1) {
  const S0 = b.s * k; if (!pars.length) return { lines: [], size: S0, h: 0, top: 0 };
  const tall = pars.some((t) => TALL.test(t)), asc = tall ? 1.02 : ASC, desc = tall ? 0.45 : DESC, lh = max(b.lh || 1.2, tall ? 1.5 : 0); let lines, size;
  if (b.lines === 1 || b.lines === 2) {
    const t = pars.join(" "); size = min(S0, w / wide(b.f, t, b.ls)); lines = [t];
    if (b.lines === 2 && size < S0 * 0.72 && t.includes(" ")) { const v = t.split(" "); let best; for (let i = 1; i < v.length; i++) { const two = [v.slice(0, i).join(" "), v.slice(i).join(" ")], m = max(...two.map((x) => wide(b.f, x, b.ls))); if (!best || m < best.m) best = { m, two }; } const s = min(S0 * 0.72, w / best.m); if (s > size) { size = s; lines = best.two; } }
  } else for (size = S0; ; size *= 0.96) { lines = pars.flatMap((p) => wrap(b.f, p, w / size, b.ls)); if (lines.length <= b.lines || size < S0 * 0.5) break; }
  return { lines, size, asc, desc, lh, h: size * (asc + desc + lh * (lines.length - 1)) };
}

/* ---------- The five designs ---------- */
/** Fine interlaced lines, as on bank notes. */
function lace(x, y, w, h, c, d) {
  const o = [], side = w > h, len = side ? w : h, n = max(3, round(len / 58)), m = ceil(len / 2.6);
  for (let j = 0; j < 9; j++) { const ph = (j / 9) * 2 * PI, pts = []; for (let i = 0; i <= m; i++) { const t = i / m, a = t * n * 2 * PI, v = (0.62 * sin(a + ph) + 0.38 * sin(2 * a - ph)) * 0.5; pts.push(side ? [x + t * w, y + h / 2 + v * h] : [x + w / 2 + v * w, y + t * h]); } o.push(S(poly(pts, true), j % 3 ? c : d, 0.45)); }
  return o;
}
const rosette = (x, y, r, c, w, n = 12, rings = 6, k = 0.24) => around(rings, (i, a) => S(polar(x, y, n * 16, (t) => r * (1 - k + k * cos(n * t + a))), c, w));
function marigold(x, y, r, a, b) { return [F(scallop(x, y, r, 11, r * 0.24), a), F(scallop(x, y, r * 0.74, 9, r * 0.2), b), F(scallop(x, y, r * 0.44, 7, r * 0.14), a)]; }
/** Rings of petals about a point: [petals, from, to, width, fill, line]. */
function mandala(x, y, k, c) {
  const o = []; const ring = (n, a, b, w, f, s, turn = 0) => { for (let i = 0; i < n; i++) { const g = ((i + turn) / n) * 360, r = (g * PI) / 180, p = put(petal((b - a) * k, w * k), x + sin(r) * a * k, y - cos(r) * a * k, g); o.push(F(p, f)); if (s) o.push(S(p, s, 0.7)); } }, dots = (n, r, z, f, turn = 0) => { for (let i = 0; i < n; i++) { const a = ((i + turn) / n) * 2 * PI; o.push(F(circ(x + sin(a) * r * k, y - cos(a) * r * k, z * k), f)); } };
  dots(48, 98, 1.5, c.a); ring(24, 60, 92, 9.5, mix(c.b, "#ffffff", 0.45), c.a); ring(24, 60, 82, 6, c.b, 0, 0.5); o.push(F(circ(x, y, 63 * k), c.a), F(circ(x, y, 59.5 * k), c.p)); dots(32, 55.5, 1.7, c.d);
  ring(16, 26, 51, 8.5, c.d); ring(16, 28, 44, 4.4, mix(c.d, "#ffffff", 0.55)); o.push(F(circ(x, y, 29 * k), c.b), F(circ(x, y, 26 * k), c.p)); ring(12, 6, 24, 6, c.a); o.push(F(circ(x, y, 8.5 * k), c.b), F(circ(x, y, 4 * k), c.a)); return o;
}
function tile(s, x, y, z, b, f, g) {
  const o = [F(rect(x, y, z + 0.3, z + 0.3), b)], at = (p, r = 0) => put(p, x + (r === 1 || r === 2 ? z : 0), y + (r > 1 ? z : 0), r * 90), k = s[0], r = +s[1] || 0;
  if (k === "q") o.push(F(at(quarter(z), r), f), ...(g ? [F(at(quarter(z * 0.5), r), g)] : [])); else if (k === "o") o.push(F(circ(x + z / 2, y + z / 2, z * 0.36), f), ...(g ? [F(circ(x + z / 2, y + z / 2, z * 0.15), g)] : []));
  else if (k === "t") o.push(F(at(poly([[0, 0], [z, 0], [0, z]]), r), f)); else if (k === "l") o.push(F(at([["M", 0, 0], ["C", z * Q, 0, z, z * (1 - Q), z, z], ["C", z * (1 - Q), z, 0, z * Q, 0, 0], ["Z"]], r), f)); else if (k === "s") for (let i = 0; i < 4; i++) o.push(F(r % 2 ? rect(x + (z * (i * 2 + 0.5)) / 8, y, z / 8, z) : rect(x, y + (z * (i * 2 + 0.5)) / 8, z, z / 8), f));
  else if (k === "r") for (const [v, c] of [[1, f], [0.76, b], [0.52, g || f], [0.28, b]]) o.push(F(at(quarter(z * v), r), c)); else if (k === "d") for (let i = 0; i < 9; i++) o.push(F(circ(x + z * (0.2 + 0.3 * (i % 3)), y + z * (0.2 + 0.3 * ((i / 3) | 0)), z * 0.075), f)); else if (k === "*") o.push(F(star(x + z / 2, y + z / 2, z * 0.42), f));
  return o;
}
function kite(x, y, k, deg, a, b, line) {
  const top = [0, -30], l = [-24, -4], r = [24, -4], bot = [0, 34], o = [], P = (p) => put(p, x, y, deg, k); let s = [["M", 0, 34], ["C", -14, 62, 22, 84, 2, 112], ["C", -12, 134, 14, 148, 4, 172]];
  o.push(S(P(s), line, 0.9)); for (const [tx, ty, tr] of [[1, 62, 20], [9, 90, -25], [-2, 126, 15]]) for (const m of [-1, 1]) o.push(F(P(put(poly([[0, 0], [m * 9, -5], [m * 9, 5]]), tx, ty, tr)), m > 0 ? a : b));
  o.push(F(P(poly([top, r, bot, l])), a), F(P(poly([top, r, [0, -4]])), b), F(P(poly([bot, l, [0, -4]])), b), S(P([["M", ...l], ["C", -14, -22, 14, -22, ...r]]), line, 0.9), S(P(poly([top, bot], true)), line, 0.9), F(P(put(poly([[0, 0], [-8, 13], [8, 13]]), 0, 32)), a)); return o;
}
const cloud = (x, y, k, c) => [[0, 0, 15], [17, -9, 19], [38, -3, 16], [54, 3, 11], [-13, 5, 10]].map(([a, b, r]) => F(circ(x + a * k, y + b * k, r * k), c)).concat(F(rect(x - 13 * k, y + 3 * k, 67 * k, 12 * k), c));
const laurel = (x, y, r, c) => [-1, 1].flatMap((m) => Array.from({ length: 8 }, (_, i) => { const a = 200 + i * 18, g = (a * PI) / 180; return [0, 1].map((k) => F(put(petal(r * 0.34, r * 0.1), x - m * sin(g) * r * (k ? 0.96 : 1.04) * -1, y - cos(g) * r * (k ? 0.96 : 1.04), m * (a + (k ? 62 : 8))), c)); }).flat());
const line2 = (x, y, w, c) => [S(poly([[x, y], [x + w, y]], true), c, 0.8)];

const DESIGNS = [
  { id: "lace", name: "Fine lines", pals: [["Navy and gold", { p: "#FFFDF5", ink: "#15254A", sub: "#4C587A", a: "#1F3A78", b: "#B08A2E", m: "#EFE9D8" }], ["Green and gold", { p: "#FCFDF6", ink: "#123D2E", sub: "#45645A", a: "#1C6148", b: "#B08A2E", m: "#E6ECDD" }], ["Maroon and gold", { p: "#FFFCF7", ink: "#4E1020", sub: "#75505A", a: "#8A1F36", b: "#B08A2E", m: "#F3E6DE" }], ["Grey", { p: "#FFFFFF", ink: "#222222", sub: "#555555", a: "#4A4A4A", b: "#8C8C8C", m: "#EEEEEE" }]],
    art(W, H, c) {
      const o = [F(rect(22, 22, W - 44, H - 44), c.p), S(rect(22, 22, W - 44, H - 44), c.a, 2), S(rect(26.5, 26.5, W - 53, H - 53), c.a, 0.5), ...rosette(W / 2, H / 2, min(W, H) * 0.36, c.m, 0.5, 18, 9, 0.3), ...rosette(W / 2, H / 2, min(W, H) * 0.19, c.m, 0.5, 10, 6, 0.4)], b = 31, z = 22, e = 38;
      o.push(...lace(b + e, b, W - 2 * (b + e), z, c.a, c.b), ...lace(b + e, H - b - z, W - 2 * (b + e), z, c.a, c.b), ...lace(b, b + e, z, H - 2 * (b + e), c.a, c.b), ...lace(W - b - z, b + e, z, H - 2 * (b + e), c.a, c.b), S(rect(57.5, 57.5, W - 115, H - 115), c.b, 0.6), S(rect(61, 61, W - 122, H - 122), c.b, 1.5));
      for (const [x, y] of [[50, 50], [W - 50, 50], [50, H - 50], [W - 50, H - 50]]) o.push(F(rect(x - 21, y - 21, 42, 42), c.p), S(rect(x - 21, y - 21, 42, 42), c.a, 1.2), S(rect(x - 18, y - 18, 36, 36), c.b, 0.5), ...rosette(x, y, 16, c.a, 0.4, 8, 5, 0.34), F(circ(x, y, 3.4), c.b)); return o;
    },
    area: (W, H, land) => (land ? [104, 82, W - 208, H - 82 - 150] : [92, 100, W - 184, H - 100 - 190]), foot: (W, H, land) => ({ x: land ? 104 : 88, w: W - (land ? 208 : 176), y: H - (land ? 104 : 118) }),
    st: { school: ["timesB", 17, "a", { ls: 0.06, gap: 15 }], head: ["timesB", 40, "ink", { ls: 0.02, gap: 14 }], lead: ["timesI", 16, "sub", { gap: 14 }], name: ["timesBI", 46, "a", { gap: 10 }], words: ["times", 16, "ink", { gap: 12 }] }, fnt: ["times", "timesB"], small: "sub",
    rule: (x, y, w, c) => { const m = x + w / 2; return [S(poly([[m - 130, y], [m - 9, y]], true), c.b, 0.9), S(poly([[m + 9, y], [m + 130, y]], true), c.b, 0.9), F(poly([[m, y - 4], [m + 5, y], [m, y + 4], [m - 5, y]]), c.b)]; },
    seal: (x, y, c) => [F(poly([[x - 17, y + 14], [x - 3, y + 20], [x - 12, y + 50], [x - 18, y + 41], [x - 27, y + 45]]), c.a), F(poly([[x + 17, y + 14], [x + 3, y + 20], [x + 12, y + 50], [x + 18, y + 41], [x + 27, y + 45]]), c.a), F(scallop(x, y, 33, 24, 3.4), c.b), S(circ(x, y, 26), "#ffffff", 0.8), ...rosette(x, y, 24, "#ffffff", 0.35, 14, 4, 0.2), F(circ(x, y, 14.5), c.b), F(star(x, y, 11.5), "#ffffff")] },
  { id: "toran", name: "Toran", pals: [["Maroon and marigold", { p: "#FFFFFF", ink: "#5A1022", sub: "#7A4A3A", a: "#9C1C38", b: "#F0940E", d: "#1F7A4D", y: "#FFC83A" }], ["Blue and marigold", { p: "#FFFFFF", ink: "#17305F", sub: "#4B5A7C", a: "#20489A", b: "#F0940E", d: "#1F7A4D", y: "#FFC83A" }], ["Purple and pink", { p: "#FFFFFF", ink: "#431B5E", sub: "#6A4C7C", a: "#6A2C91", b: "#E0559A", d: "#1F8A7A", y: "#FFB0D2" }]],
    art(W, H, c, land) {
      const o = [F(rect(24, 24, W - 48, H - 48), c.p)], R = land ? 1.2 : 1.12, f = 31; for (const x of [f, W - f]) o.push(CLIP(rect(f, f, W - 2 * f, H - 2 * f)), ...mandala(x, H - f, R, c), END); o.push(S(rect(24, 24, W - 48, H - 48), c.a, 2.6), S(rect(30, 30, W - 60, H - 60), c.b, 0.9));
      const x0 = 31, w = W - 62, n = land ? 6 : 4, y = 34, sw = w / n, leaf = ceil(w / 17), dark = mix(c.d, "#000000", 0.25); for (let i = 0; i < leaf; i++) { const x = x0 + ((i + 0.5) * w) / leaf, l = i % 2 ? 27 : 22, p = put(petal(l, 8.6, 0.4), x, y + 1, 180); o.push(F(p, i % 2 ? c.d : dark), S(poly([[x, y + 4], [x, y + l - 4]], true), mix(c.d, "#ffffff", 0.5), 0.5)); }
      o.push(F(rect(x0, y - 3, w, 5), c.a)); for (let i = 0; i < n; i++) for (let j = 1; j < (land ? 11 : 11); j++) { const t = j / 11, x = x0 + sw * (i + t); o.push(...marigold(x, y + 4 + 4 * 30 * t * (1 - t), 7.4, j % 2 ? c.b : c.y, j % 2 ? mix(c.b, "#7a2a00", 0.25) : c.b)); }
      for (let i = 0; i <= n; i++) { const x = x0 + sw * i, side = i === 0 ? 9 : i === n ? -9 : 0; for (let j = 0; j < 3; j++) o.push(...marigold(x + side, y + 24 + j * 12, 7 - j, j % 2 ? c.y : c.b, j % 2 ? c.b : c.y)); o.push(F(put(petal(17, 6), x + side, y + 52, 180), c.d), ...marigold(x + side, y + 7, 12, c.a, mix(c.a, "#ffffff", 0.3))); } return o;
    },
    area: (W, H, land) => (land ? [92, 106, W - 184, H - 106 - 148] : [66, 116, W - 132, H - 116 - 252]), foot: (W, H, land) => (land ? { x: 184, w: W - 368, y: H - 92 } : { x: 66, w: W - 132, y: H - 192 }),
    st: { school: ["timesB", 18, "d", { ls: 0.03, gap: 14 }], head: ["timesB", 40, "a", { gap: 12 }], lead: ["times", 16, "sub", { gap: 12 }], name: ["hand", 62, "ink", { gap: 6 }], words: ["times", 16.5, "ink", { gap: 12 }] }, fnt: ["times", "timesB"], small: "sub",
    rule: (x, y, w, c) => { const m = x + w / 2, o = []; for (const s of [-1, 1]) { o.push(S(poly([[m + s * 16, y], [m + s * 120, y]], true), c.b, 1)); for (const d of [0, 1, 2]) o.push(F(put(petal(11 - d * 2, 4), m, y + 4, s * d * 38), d ? c.b : c.a)); } return o; } },
  { id: "blocks", name: "Blocks", left: true, pals: [["Blue, red and yellow", { p: "#FFFFFF", ink: "#14213D", sub: "#4A5673", a: "#14213D", b: "#E4572E", d: "#F3B61F", e: "#2E86AB", g: "#F1ECE0" }], ["Green and coral", { p: "#FFFFFF", ink: "#0F3B39", sub: "#47625F", a: "#0F4C4A", b: "#FF7F6A", d: "#FFD08A", e: "#3FA796", g: "#EEF3EA" }], ["Purple and lime", { p: "#FFFFFF", ink: "#2B1B52", sub: "#5B4F78", a: "#35206B", b: "#8B5CF6", d: "#C6E05A", e: "#F472B6", g: "#F1EEFA" }]],
    art(W, H, c, land) {
      const z = (land ? H : W) / 8, set = [["q0", "a", "b", "d"], ["l0", "g", "e"], ["o", "d", "a", "d"], ["r2", "b", "g"], ["t0", "g", "b"], ["q1", "e", "d"], ["d", "a", "d"], ["q3", "g", "a", "b"], ["l1", "b", "d"], ["s0", "g", "e"], ["*", "e", "g"], ["q2", "d", "b", "a"], ["r1", "g", "a", "e"], ["t2", "d", "e"], ["q0", "b", "g"], ["o", "a", "b", "g"]];
      const o = [F(rect(0, 0, W, H), c.p), CLIP(land ? rect(0, 0, z * 2, H) : rect(0, 0, W, z * 2))]; set.forEach(([s, b, f, g], i) => { const u = i >> 1, v = i % 2; o.push(...tile(s, (land ? v : u) * z, (land ? u : v) * z, z, c[b], c[f], g && c[g])); });
      o.push(END); const q = z / 2; [["t2", "p", "b"], ["q2", "p", "d"], ["o", "p", "e"]].forEach(([s, b, f], i) => o.push(...tile(s, W - q * (i + 1) - 24, land ? 24 : z * 2 + 24, q - 0.3, c[b], c[f]))); return o;
    },
    area: (W, H, land) => (land ? [H / 4 + 50, 70, W - H / 4 - 100, H - 70 - 142] : [60, W / 4 + 76, W - 120, H - W / 4 - 76 - 160]), foot: (W, H, land) => ({ x: land ? H / 4 + 50 : 60, w: land ? W - H / 4 - 100 : W - 120, y: H - 86 }),
    st: { school: ["gabM", 17, "b", { gap: 10 }], head: ["gab", 44, "a", { gap: 20, lh: 1.02 }], lead: ["helv", 14.5, "sub", { gap: 12 }], name: ["gab", 48, "b", { gap: 12 }], words: ["helv", 15, "ink", { gap: 10, lh: 1.35 }] }, fnt: ["helv", "helvB"], small: "sub",
    rule: (x, y, w, c) => [F(rect(x, y - 2.5, 64, 5), c.d), F(rect(x + 64, y - 2.5, 24, 5), c.e)] },
  { id: "kites", name: "Kites", pals: [["Morning sky", { p: "#E9F5FD", ink: "#1D3A5F", sub: "#44617F", a: "#D6336C", b: "#FFB627", d: "#2A9D8F", e: "#3D6FD9", h1: "#A9DCA0", h2: "#83C882", sun: "#FFDD7A" }], ["Evening sky", { p: "#FFF0E3", ink: "#5B2140", sub: "#7D5063", a: "#C2255C", b: "#FF9F1C", d: "#6A4C93", e: "#1982C4", h1: "#E3BCD3", h2: "#CC9AC0", sun: "#FFC55C" }], ["Less ink", { p: "#FFFFFF", ink: "#1D3A5F", sub: "#44617F", a: "#D6336C", b: "#FFB627", d: "#2A9D8F", e: "#3D6FD9", h1: "#E3F3DF", h2: "#CFEACB", sun: "#FFE9A8" }]],
    art(W, H, c, land) {
      const o = [CLIP(rect(0, 0, W, H)), F(rect(0, 0, W, H), c.p)], sx = W / 2, sy = H - (land ? 88 : 118), sk = land ? 0.76 : 1, white = "#ffffff"; for (let i = 0; i < 16; i++) o.push(F(put(poly([[-5, -58], [5, -58], [1.5, -82 - (i % 2) * 12], [-1.500, -82 - (i % 2) * 12]]), sx, sy, i * 22.5, sk), c.sun)); o.push(F(circ(sx, sy, 50 * sk), c.sun));
      o.push(...(land ? [[34, 118, 1.1], [W - 92, 96, 0.9], [44, 452, 0.9], [W - 104, 440, 1]] : [[150, 104, 1.1], [W - 190, 148, 0.9], [20, H - 210, 0.9], [W - 84, H - 236, 1]]).flatMap(([x, y, k]) => cloud(x, y, k, white)));
      o.push(F([["M", 0, H - 74], ["C", W * 0.2, H - 140, W * 0.42, H - 118, W * 0.6, H - 82], ["C", W * 0.75, H - 54, W * 0.9, H - 74, W, H - 100], ["L", W, H], ["L", 0, H], ["Z"]], c.h1), F([["M", 0, H - 46], ["C", W * 0.25, H - 24, W * 0.5, H - 92, W * 0.75, H - 66], ["C", W * 0.88, H - 52, W * 0.95, H - 50, W, H - 58], ["L", W, H], ["L", 0, H], ["Z"]], c.h2));
      const n = land ? 3 : 2, col = [c.a, c.b, c.e, c.d]; let q = 0; for (let i = 0; i < n; i++) { const w = W / n, y = (t) => 14 + 4 * 24 * t * (1 - t), k = land ? 8 : 8; o.push(S(poly(Array.from({ length: 21 }, (_, j) => [w * (i + j / 20), y(j / 20)]), true), c.ink, 1.2)); for (let j = 0; j < k; j++) { const a = (j + 0.12) / k, b = (j + 0.88) / k; o.push(F(poly([[w * (i + a), y(a)], [w * (i + b), y(b)], [w * (i + (a + b) / 2), (y(a) + y(b)) / 2 + 27]]), col[q++ % 4])); } }
      o.push(...kite(land ? 88 : 66, land ? 184 : 132, land ? 1.1 : 0.8, 14, c.a, c.b, c.ink), ...kite(W - (land ? 84 : 62), land ? 168 : 128, land ? 1 : 0.76, -16, c.e, c.b, c.ink));
      for (const [x, y, r, k] of land ? [[0.15, 0.24, 7, 1], [0.05, 0.66, 8, 2], [0.95, 0.6, 8, 0], [0.86, 0.68, 6, 3], [0.14, 0.69, 6, 0], [0.86, 0.2, 6, 1]] : [[0.27, 0.225, 7, 1], [0.5, 0.15, 8, 2], [0.74, 0.225, 7, 0], [0.06, 0.5, 8, 2], [0.94, 0.55, 8, 3], [0.08, 0.68, 6, 1]]) o.push(F(put(star(0, 0, r), W * x, H * y, 14), col[k])); return [...o, END];
    },
    area: (W, H, land) => (land ? [156, 78, W - 312, H - 78 - 170] : [76, 222, W - 152, H - 222 - 210]), foot: (W, H, land) => ({ x: land ? 92 : 56, w: W - (land ? 184 : 112), y: H - (land ? 66 : 72) }),
    st: { school: ["gabM", 18, "e", { gap: 11 }], head: ["gab", 42, "a", { gap: 10, lh: 1.05 }], lead: ["hand", 23, "sub", { gap: 6 }], name: ["hand", 72, "e", { gap: 4 }], words: ["hand", 23, "ink", { gap: 8, lh: 1.1 }] }, fnt: ["hand", "gabM"], fz: 1.35, small: "ink",
    rule: (x, y, w, c) => { const m = x + w / 2, p = [["M", m - 110, y]]; for (let i = 0; i < 11; i++) p.push(["C", m - 110 + i * 20 + 6, y - 6, m - 110 + i * 20 + 14, y + 6, m - 90 + i * 20, y]); return [S(p, c.b, 2.4)]; } },
  { id: "medal", name: "Medal", left: true, pals: [["Red", { p: "#FFFFFF", ink: "#1E1E24", sub: "#5C5C66", a: "#B3202C", b: "#C79A3B", d: "#7F121C" }], ["Blue", { p: "#FFFFFF", ink: "#1A2233", sub: "#566074", a: "#1D4E9E", b: "#C79A3B", d: "#123367" }], ["Green", { p: "#FFFFFF", ink: "#1B2620", sub: "#56645C", a: "#1E7048", b: "#C79A3B", d: "#114A2E" }], ["Black", { p: "#FFFFFF", ink: "#17171A", sub: "#5A5A60", a: "#2B2B31", b: "#A9A9AF", d: "#0E0E11" }]],
    art(W, H, c, land) {
      const w = land ? 84 : 60, x = land ? 64 : 40, m = x + w / 2, cy = land ? H * 0.56 : H * 0.43, r = land ? 62 : 43, pale = mix(c.b, "#ffffff", 0.55), o = [F(rect(0, 0, W, H), c.p)];
      o.push(F(poly([[m - w * 0.42, cy], [m - 2, cy], [m - w * 0.1, cy + r * 2.05], [m - w * 0.36, cy + r * 1.78], [m - w * 0.68, cy + r * 1.92]]), c.d), F(poly([[m + w * 0.42, cy], [m + 2, cy], [m + w * 0.1, cy + r * 2.05], [m + w * 0.36, cy + r * 1.78], [m + w * 0.68, cy + r * 1.92]]), c.d));
      o.push(F(rect(x, 0, w, cy), c.a), F(rect(x + w * 0.1, 0, w * 0.045, cy), pale), F(rect(x + w * 0.855, 0, w * 0.045, cy), pale), F(rect(m - w * 0.13, 0, w * 0.26, cy), c.d)); o.push(F(scallop(m, cy, r + 12, 28, 6), c.a), F(scallop(m, cy, r + 4, 28, 4), c.d), F(circ(m, cy, r - 3), c.b), S(circ(m, cy, r - 7), "#ffffff", 1), F(circ(m, cy, r - 11), pale), S(circ(m, cy, r - 11), c.b, 0.8), ...laurel(m, cy + 1, (r - 11) * 0.7, c.b), F(star(m, cy, (r - 11) * 0.46), c.a));
      const L0 = x + w + 26; o.push(S(poly([[L0, 40], [W - 40, 40], [W - 40, H - 40], [L0, H - 40]], true), c.b, 1), S(poly([[L0, 45], [W - 45, 45], [W - 45, H - 45], [L0, H - 45]], true), c.b, 0.4)); return o;
    },
    area: (W, H, land) => (land ? [212, 74, W - 212 - 80, H - 74 - 146] : [152, 96, W - 152 - 66, H - 96 - 170]), foot: (W, H, land) => ({ x: land ? 212 : 152, w: land ? W - 292 : W - 218, y: H - (land ? 98 : 106) }),
    st: { school: ["helvB", 12.5, "a", { ls: 0.12, up: true, gap: 12 }], head: ["times", 48, "ink", { gap: 20, lh: 1.02 }], lead: ["timesI", 17, "sub", { gap: 14 }], name: ["timesI", 52, "a", { gap: 12 }], words: ["times", 17, "ink", { gap: 12, lh: 1.32 }] }, fnt: ["times", "timesB"], small: "sub",
    rule: (x, y, w, c) => line2(x, y, w, c.b) },
];
const NAMEFONT = { formal: "timesBI", hand: "hand", strong: "gab" };

/* ---------- The list ---------- */
const clean = (s) => String(s ?? "").normalize("NFC").replace(/[\u200b\u2060\ufeff]/g, "").replace(/[\s\u00a0]+/g, " ").trim(), LET = /\p{L}/u;
const NUMBER = /^\s*(?:[([]?[\d०-९]{1,4}\s*[)\].:\-–]+\s*|[\d०-९]{1,4}\s+|[•●▪◦*·\-–—]+\s*)(?=\p{L})/u, bare = (s) => s.replace(NUMBER, "");
const SNO = /^(s\.? ?no\.?|sr\.? ?(no\.?)?|sl\.? ?(no\.?)?|serial( no\.?| number)?|#|no\.|क्र\.?( ?सं\.?)?|क्रमांक|क्रम)$/i, NAMED = /^((full |student'?s? |child'?s? |candidate'?s? |participant'?s? |pupil'?s? )?names?( of (the )?(student|child|participant|candidate))?|naam|students?|participants?|नाम|(विद्यार्थी|छात्र|बच्चे|प्रतिभागी)( का नाम)?|पूरा नाम)$/i, FIRST = /^first ?name$/i, LAST = /^(last ?name|surname)$/i;
const HEADS = /^(class|std\.?|standard|grade|section|sec\.?|division|div\.?|prize|position|rank|place|award|event|roll( ?no\.?| number)?|adm\.? ?no\.?|house|team|group|marks|score|percentage|date|school|father'?s? name|mother'?s? name|कक्षा|वर्ग|अनुभाग|पुरस्कार|स्थान|रोल नंबर|अनुक्रमांक|प्रतियोगिता)$/i;
const CLASS = /^(class|std\.?|grade|कक्षा)?\s*(\d{1,2}|[०-९]{1,2}|[IVX]{1,4}|nursery|lkg|ukg|kg)\s*(st|nd|rd|th|वीं|वी)?\s*[-– ]?\s*["']?[A-H]?["']?$/i, PRIZE = /^(first|second|third|1st|2nd|3rd|winner|runner|gold|silver|bronze|consolation|special|participat|merit|प्रथम|द्वितीय|तृतीय|सांत्वना)/i;
/** Text as people paste it -> {people: [{name, v, row}], cols: [{n, label}], heads, notes}. o.head forces the first line, o.name the column of names. */
async function readList(raw, o = {}) {
  const { csvRows } = await import("./office-in.js"), text = String(raw).replace(/\r\n?/g, "\n").replace(/\u2028|\u2029/g, "\n"), full = text.split("\n").filter((l) => l.trim());
  let split = /\t/.test(text) ? "\t" : text.includes(",") ? "," : text.includes(";") ? ";" : /\S ?\| ?\S/.test(text) ? "|" : "\t", rows = csvRows(text, split), notes = [];
  // Names typed on one line, with commas between them.
  if (full.length === 1 && split !== "\t") { const c = rows.flat().map(clean).filter(Boolean); if (c.length > 2 && c.every((x) => LET.test(bare(x)) && !/\d/.test(bare(x)) && !PRIZE.test(x) && !CLASS.test(x))) { rows = c.map((x) => [x]); notes.push("The names were on one line, so each comma starts a new name."); } }
  rows = rows.map((r, i) => ({ row: i + 1, c: r.map(clean) })).filter((r) => r.c.some(Boolean)); if (!rows.length) return { people: [], cols: [], notes: [] };
  const N = max(...rows.map((r) => r.c.length)), col = (i, rs = rows) => rs.map((r) => r.c[i] || ""), h = rows[0].c, guess = h.some((x) => NAMED.test(x) || FIRST.test(x)) || (N > 1 && h.filter(Boolean).filter((x) => HEADS.test(x) || SNO.test(x)).length * 2 >= h.filter(Boolean).length), head = o.head ?? guess, body = head ? rows.slice(1) : rows;
  const idx = [...Array(N).keys()].filter((i) => (head && h[i]) || col(i, body).some(Boolean)), counted = (i) => { const v = col(i, body).filter(Boolean); return v.length > 1 && v.every((x, k) => +x.replace(/[^\d]/g, "") === k + 1 && /^[\d.)( ]+$/.test(x)); };
  const wordy = (i) => col(i, body).filter((x) => LET.test(bare(x)) && !CLASS.test(x) && !PRIZE.test(x)).length; let ni = head ? idx.find((i) => NAMED.test(h[i])) : undefined, li; if (ni == null && head) { ni = idx.find((i) => FIRST.test(h[i])); if (ni != null) li = idx.find((i) => LAST.test(h[i])); }
  if (ni == null) ni = idx.find((i) => wordy(i) * 2 > body.length) ?? idx.find((i) => wordy(i)) ?? idx[0]; if (o.name != null && idx.includes(o.name)) { ni = o.name; li = undefined; }
  const used = new Set(["name"]), cols = []; for (const i of idx) { const v = col(i, body).filter(Boolean); if (i === ni || i === li || (head && SNO.test(h[i])) || !v.length || (!(head && h[i]) && i < ni && counted(i))) continue; let n = (head && h[i]?.replace(/[[\]]/g, "")) || (v.filter((x) => CLASS.test(x)).length * 2 > v.length ? "Class" : v.filter((x) => PRIZE.test(x)).length * 2 > v.length ? "Prize" : "Column " + (i + 1)); while (used.has(n.toLowerCase())) n += " 2"; used.add(n.toLowerCase()); cols.push({ i, n }); }
  const people = [], none = []; for (const r of body) { const name = clean([bare(r.c[ni] || ""), li != null && r.c[li]].filter(Boolean).join(" ")); if (!LET.test(name)) { none.push(r.row); continue; } people.push({ name, row: r.row, v: Object.fromEntries(cols.map((c) => [c.n.toLowerCase(), r.c[c.i] || ""])) }); }
  if (none.length) notes.push(`${none.length === 1 ? "Line " + none[0] + " has" : "Lines " + (none.length > 5 ? none.slice(0, 5).join(", ") + " and more" : none.slice(0, -1).join(", ") + " and " + none.at(-1)) + " have"} no name, so ${none.length === 1 ? "it was" : "they were"} left out.`);
  return { people, cols, notes, head, ni, sep: split, multi: N > 1, all: idx.map((i) => [i, (head && h[i]) || `Column ${i + 1}: ${(col(i, body).find(Boolean) || "").slice(0, 24)}`]) };
}
/** Same name twice. Only rows that are the same in every column can be taken out by the button. */
function repeats(people) {
  const by = new Map(), k = (p) => p.name.toLowerCase(); people.forEach((p) => by.set(k(p), [...(by.get(k(p)) || []), p])); const groups = [...by.values()].filter((g) => g.length > 1), same = []; for (const g of groups) { const seen = new Set(); for (const p of g) { const s = JSON.stringify(p.v).toLowerCase(); if (seen.has(s)) same.push(p.row); seen.add(s); } } return { groups, same };
}

/* ---------- Putting a page together ---------- */
const TOKEN = /\[([^[\]\n]{1,60})\]/g;
/** The lines of a text for one person. A line that needs an empty cell is left out, or keeps a gap. */
function linesOf(t, p, gap) { const r = []; for (const l of String(t || "").split("\n")) { let empty = false; const s = clean(l.replace(TOKEN, (m, k) => { k = clean(k).toLowerCase(); const v = k === "name" ? p.name : p.v[k]; if (v == null) return m; if (!v) empty = true; return v; })); if (s && !(empty && gap === "out")) r.push(s.replace(/ ([,.;])/g, "$1")); } return r; }
const tokensIn = (t) => [...String(t || "").matchAll(TOKEN)].map((m) => clean(m[1]).toLowerCase());
const sizeOf = (d) => (d.design === "own" && d.own ? [d.own.w, d.own.h] : d.way === "l" ? paperSize(d.paper).reverse() : paperSize(d.paper));
/** A picture as the design takes the size of the paper. A PDF keeps its own. */
function fitOwn(o, paper) { if (!o?.img) return o; const r = o.c.width / o.c.height, [a, b] = paperSize(paper), s = r > 1 ? [b, a] : [a, b]; [o.w, o.h] = abs(r / (s[0] / s[1]) - 1) < 0.02 ? s : r > 1 ? [b, b / r] : [b * r, b]; return o; }
/** -> {W, H, fixed: items on every page, each(person): items on that page only} */
function plan(d, people) {
  const [W, H] = sizeOf(d), text = (b, r, x, y, w, col, left) => r.lines.map((t, i) => ({ t, f: b.f, z: r.size, ls: TALL.test(t) ? 0 : b.ls || 0, x: left ? x : x + (w - wide(b.f, t, b.ls) * r.size) / 2, y: y + r.size * (r.asc + r.lh * i), c: col }));
  if (d.design === "own") {
    const fixed = d.own ? [{ page: 1 }] : [], parts = Object.entries(d.pos).filter(([k]) => ownHas(d, k)); return { W, H, fixed, spots: parts.map(([k]) => k), each: (p) => parts.flatMap(([k, o]) => {
      const cx = o.x * W, w = max(40, min(o.w ?? 1, 2 * min(o.x, 1 - o.x) - 0.04, 0.92) * W); if (k === "sign") { const q = d.pics.sign1, h = o.s * 2, a = min(h / q.h, w / q.w); return [{ pic: q, x: cx - (q.w * a) / 2, y: o.y * H - (q.h * a) / 2, w: q.w * a, h: q.h * a, k }]; }
      const b = { f: FONT[NAMEFONT[o.f || "formal"]], s: o.s, lines: k === "name" ? 2 : k === "date" ? 1 : 6, lh: 1.25 }; if (k !== "name") b.f = FONT[{ timesBI: "times", hand: "hand", gab: "gabM" }[b.f.id]]; const r = fitText(b, k === "name" ? [p.name] : linesOf(k === "date" ? d.t.ownDate : d.t.ownWords, p, d.gap), w); return text(b, r, cx - w / 2, o.y * H - r.h / 2, w, o.c).map((i) => ({ ...i, k }));
    }) };
  }
  const D = DESIGNS.find((x) => x.id === d.design), c = D.pals[d.pal[D.id] || 0][1], land = d.way === "l", [ax, ay, aw, ah] = D.area(W, H, land), left = !!D.left, t = d.t, art = D.art(W, H, c, land), dev = [t.head, t.words].some((x) => HINDI.test(x));
  const st = (k) => { const [f, s, col, o] = D.st[k], big = k === "name"; return { k, f: FONT[big && d.nameFont ? NAMEFONT[d.nameFont] : f], s: s * (big ? d.nameSize / 100 : 1) * (big && d.nameFont ? { formal: 0.95, hand: 1.3, strong: 0.95 }[d.nameFont] * (f === "hand" ? 0.78 : 1) : 1), c: c[col], lines: k === "words" ? 5 : 2, ...o }; };
  const blocks = [d.pics.logo && { k: "logo", gap: 10 }, ...["school", "head", "lead", "name", "words"].filter((k) => k === "name" || clean(t[k])).map(st)].filter(Boolean), list = people.length ? people : [{ name: NAMES3[0], v: {} }], up = (b, v) => (b.up ? v.map((x) => x.toUpperCase()) : v);
  const parts = (b, p) => up(b, b.k === "name" ? [p.name] : linesOf(t[b.k], p, d.gap)), dyn = (b) => b.k === "name" || (b.k !== "logo" && tokensIn(t[b.k]).length > 0);
  // The tallest text of the whole list decides the room, so every certificate has its lines in the same place.
  let k = 1, tot, hs; const fits = (b, p) => fitText(b, parts(b, p), aw, k); for (; ; k *= 0.95) { hs = blocks.map((b) => (b.k === "logo" ? (land ? 58 : 70) * k : max(...(dyn(b) ? list : list.slice(0, 1)).map((p) => fits(b, p).h)))); const gaps = blocks.reduce((a, b) => a + b.gap * k, 0) + 14 * k; tot = hs.reduce((a, h) => a + h, 0) + gaps; if (tot <= ah || k < 0.3) { const sp = clamp((ah - tot) / gaps / 2, 0, land ? 0.6 : 1.5); hs.g = k * (1 + sp); tot += gaps * sp; break; } }
  let y = ay + max(0, (ah - tot) / 2); const fixed = [...art], live = []; blocks.forEach((b, i) => {
    const h = hs[i], top = y; if (b.k === "logo") { const q = d.pics.logo, a = min(h / q.h, (aw * 0.6) / q.w); fixed.push({ pic: q, x: left ? ax : ax + (aw - q.w * a) / 2, y: top, w: q.w * a, h: q.h * a }); }
    else { const draw = (p) => { const r = fits(b, p); return text(b, r, ax, top + (b.k === "name" ? (h - r.h) / 2 : 0), aw, b.c, left); }; if (dyn(b)) live.push(draw); else fixed.push(...draw(list[0])); }
    y += h + b.gap * hs.g; if (b.k === "name") { fixed.push(...D.rule(ax, y + 3 * k, aw, c)); y += 14 * hs.g; }
  });
  // The foot: date, seal, signatures.
  const f = D.foot(W, H, land), z = D.fz || 1, [fa, fb] = D.fnt.map((x) => FONT[x]), sg = (n) => ({ pic: d.pics["sign" + n], name: clean(t[`s${n}n`]), role: clean(t[`s${n}r`]) }), some = (s) => s.pic || s.name || s.role, one = sg(1), two = sg(2); let cs = [clean(t.date) && { date: t.date }, some(two) && two, some(one) && one].filter(Boolean); const n0 = cs.length; const need = max(0, ...[[t.date, fa], [one.name, fb], [two.name, fb], [one.role, fa], [two.role, fa]].map(([x, b]) => wide(b, clean(x)) * 12)); if (D.seal && n0 && min(170, (f.w - 22 * n0) / (n0 + 1)) > max(82, need * 0.8)) cs.splice(ceil(n0 / 2), 0, { seal: true });
  const n = cs.length, gapx = 22, cw = n ? min(170, (f.w - gapx * (n - 1)) / n) : 0, small = c[D.small]; cs.forEach((q, i) => {
    const x = left ? f.x + i * (cw + gapx) : n === 1 ? f.x + f.w - cw : f.x + ((f.w - cw) * i) / (n - 1), say = (t, b, s, base, col, lines = 1) => { const r = fitText({ f: b, s: s * z, lines }, [t], cw); return text({ f: b }, r, x, base - r.size * r.asc, cw, col, left); };
    if (q.seal) return fixed.push(...D.seal(x + cw / 2, f.y - 4, c)); fixed.push(...line2(x, f.y, cw, small));
    if (q.date) { live.push((p) => linesOf(q.date, p, "gap").slice(0, 1).flatMap((v) => say(v, fa, 13, f.y - (TALL.test(v) ? 9 : 7), c.ink))); return fixed.push(...say(dev ? "दिनांक" : "Date", fa, 11, f.y + (dev ? 18 : 14.5) * (z > 1 ? 1.1 : 1), small)); }
    if (q.pic) { const a = min(44 / q.pic.h, (cw - 8) / q.pic.w); fixed.push({ pic: q.pic, x: left ? x + 4 : x + (cw - q.pic.w * a) / 2, y: f.y - 2 - q.pic.h * a, w: q.pic.w * a, h: q.pic.h * a }); }
    const gap = (t) => (TALL.test(t) ? 18 : 14.5) * (z > 1 ? 1.12 : 1); let yy = f.y; for (const [t, b, s, col] of [[q.name, fb, 12, c.ink], [q.role, fa, 11, small]]) if (t) { const v = say(t, b, s, yy + gap(t), col, 2); fixed.push(...v); yy = v.at(-1).y; }
  });
  return { W, H, fixed, each: (p) => live.flatMap((g) => g(p)) };
}
const ownHas = (d, k) => (k === "name" ? true : k === "words" ? !!clean(d.t.ownWords) : k === "date" ? !!clean(d.t.ownDate) : !!d.pics.sign1);

/* ---------- Drawing on the screen ---------- */
function paint(g, items, d, k) {
  const path = (p) => { g.beginPath(); for (const [c, ...v] of p) c === "M" ? g.moveTo(...v) : c === "L" ? g.lineTo(...v) : c === "C" ? g.bezierCurveTo(...v) : g.closePath(); };
  g.setTransform(k, 0, 0, k, 0, 0); g.lineJoin = "round"; g.textBaseline = "alphabetic"; g.imageSmoothingQuality = "high";
  for (const i of items) {
    if (i.clip) { g.save(); path(i.clip); g.clip(); } else if (i.end) g.restore(); else if (i.page) g.drawImage(d.own.c, 0, 0, d.own.w, d.own.h); else if (i.pic) g.drawImage(i.pic.c, i.x, i.y, i.w, i.h);
    else if (i.d) { path(i.d); if (i.f) { g.fillStyle = i.f; g.fill(); } if (i.s) { g.strokeStyle = i.s; g.lineWidth = i.w; g.stroke(); } }
    else {
      g.save(); g.translate(i.x, i.y); g.scale(i.z / 100, i.z / 100); g.fillStyle = i.c; g.font = css(i.f, i.t, 100);
      if (plain(i.f, i.t)) { g.fontKerning = "none"; if (i.ls) { let x = 0; for (const c of i.t) { g.fillText(c, x, 0); x += (std[i.f.id].w(c) + i.ls) * 100; } } else { const w = g.measureText(i.t).width; if (w) g.scale((wide(i.f, i.t) * 100) / w, 1); g.fillText(i.t, 0, 0); } }
      else { g.fontKerning = "auto"; facing(g, i.t); let x = 0; for (const p of pieces(i.t, i.ls)) { g.fillText(p, x, 0); x += g.measureText(p).width + i.ls * 100; } } g.restore();
    }
  }
}

/* ---------- The PDF ---------- */
const squeeze = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer());
/** A picture for screen and PDF: {c, w, h}. Its PDF bytes are made once and shared by all files. */
const picOf = (c) => ({ c, w: c.width, h: c.height });
async function packed(p) {
  if (p.zz) return p.zz; const a = p.c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, p.w, p.h).data; let clear = false; for (let i = 3; i < a.length; i += 4) if (a[i] < 255) { clear = true; break; }
  if (!clear) { const j = await toBytes(p.c, "image/jpeg", 0.92); if (p.photo || j.length < a.length / 12) return (p.zz = { jpg: j }); } const rgb = new Uint8Array(p.w * p.h * 3), al = new Uint8Array(p.w * p.h); for (let i = 0, k = 0; i < a.length; i += 4, k++) { al[k] = a[i + 3]; if (al[k]) { rgb[k * 3] = a[i]; rgb[k * 3 + 1] = a[i + 1]; rgb[k * 3 + 2] = a[i + 2]; } else rgb[k * 3] = rgb[k * 3 + 1] = rgb[k * 3 + 2] = 255; }
  return (p.zz = { rgb: await squeeze(rgb), al: clear && (await squeeze(al)) });
}
/** One document for these people. shared: what several documents of one run have in common. */
async function makePdf(d, pl, people, shared, progress) {
  const P = await L.lib(), { embedTtf } = await import("./own/ttf.js"), doc = await P.PDFDocument.create({ updateMetadata: false }), x = doc.context, { W, H, fixed, each } = pl, fonts = {}, made = new Map(), N = (s) => P.PDFName.of(s);
  const stream = async (s, dict, keep) => { let zz = keep && shared.get(s); if (!zz) { zz = typeof s === "string" ? await squeeze(s) : s; if (keep) shared.set(s, zz); } return x.register(P.PDFRawStream.of(x.obj({ ...dict, Filter: "FlateDecode", Length: zz.length }), zz)); };
  const fontOf = async (f) => (fonts[f.id] ||= f.ttf ? await embedTtf(P, doc, handFile, "Caveat") : await doc.embedFont(P.StandardFonts[f.std])), once = async (k, f) => { if (!made.has(k)) made.set(k, await f()); return made.get(k); };
  const image = (p) => once(p, async () => { const z = await packed(p), base = { Type: "XObject", Subtype: "Image", Width: p.w, Height: p.h, BitsPerComponent: 8 }; if (z.jpg) return x.register(P.PDFRawStream.of(x.obj({ ...base, ColorSpace: "DeviceRGB", Filter: "DCTDecode", Length: z.jpg.length }), z.jpg)); const m = z.al && (await stream(z.al, { ...base, ColorSpace: "DeviceGray" })); return stream(z.rgb, { ...base, ColorSpace: "DeviceRGB", ...(m && { SMask: m }) }); });
  const col = (c) => rgbOf(c).map(n2).join(" "), path = (p) => p.map(([c, ...v]) => (v.length ? v.map(n2).join(" ") + " " : "") + { M: "m", L: "l", C: "c", Z: "h" }[c]).join("\n");
  async function write(items, res) {
    const o = [], use = (kind, name, ref) => { res[kind][name] = ref; return "/" + name; };
    for (const i of items) {
      if (i.clip) o.push("q", path(i.clip), "W n"); else if (i.end) o.push("Q");
      else if (i.page) { const e = d.own; if (e.src) { const [pg] = await once("own", async () => { const s = e.src.getPage(0), b = s.getCropBox(); return doc.embedPages([s], [{ left: b.x, bottom: b.y, right: b.x + b.width, top: b.y + b.height }]); }), r = e.turn, w = pg.width, h = pg.height, m = r === 90 ? [0, -1, 1, 0, 0, w] : r === 180 ? [-1, 0, 0, -1, w, h] : r === 270 ? [0, 1, -1, 0, h, 0] : [1, 0, 0, 1, 0, 0]; o.push(`q 1 0 0 -1 0 ${n2(H)} cm ${m.map(n2).join(" ")} cm ${use("XObject", "Own", pg.ref)} Do Q`); } else o.push(`q ${n2(W)} 0 0 ${n2(-H)} 0 ${n2(H)} cm ${use("XObject", "Own", await image(e.img))} Do Q`); }
      else if (i.pic) o.push(`q ${n2(i.w)} 0 0 ${n2(-i.h)} ${n2(i.x)} ${n2(i.y + i.h)} cm ${use("XObject", "P" + (await image(i.pic)).objectNumber, await image(i.pic))} Do Q`);
      else if (i.d) o.push(i.f ? col(i.f) + " rg" : "", i.s ? `${col(i.s)} RG ${n2(i.w)} w` : "", path(i.d), i.f ? "f" : "S");
      else if (plain(i.f, i.t)) { const f = await fontOf(i.f); o.push(`${col(i.c)} rg BT ${use("Font", "F_" + i.f.id, f.ref)} ${n2(i.z)} Tf ${(i.ls * i.z).toFixed(3)} Tc 1 0 0 -1 ${n2(i.x)} ${n2(i.y)} Tm ${f.encodeText(i.t)} Tj ET`); }
      else {
        let at = 0; ruler.fontKerning = "auto"; for (const p of pieces(i.t, i.ls)) {
          ruler.font = css(i.f, i.t, 100); const w = ruler.measureText(p).width / 100; if (p.trim()) { const g = glyph(i.f, p, i.t), k = (g.k * i.z).toFixed(5), X = n2(i.x + at * i.z); if (g.pic) o.push(`q ${n2(g.pic.w * k)} 0 0 ${n2(-g.pic.h * k)} ${n2(+X + g.x * k)} ${n2(i.y + (g.y + g.pic.h) * k)} cm ${use("XObject", "P" + (await image(g.pic)).objectNumber, await image(g.pic))} Do Q`); else if (g.ops) o.push(`q ${col(i.c)} rg ${k} 0 0 ${k} ${X} ${n2(i.y)} cm ${use("XObject", "G" + g.id, await once(g, () => stream(g.ops, { Type: "XObject", Subtype: "Form", BBox: g.box, Resources: {} }, true)))} Do Q`); } at += w + i.ls;
        }
        // Outlines cannot be searched, so the same words lie over them unseen where the built-in font has them.
        if (plain(FONT.helv, i.t)) { const f = await fontOf(FONT.helv); o.push(`q BT 3 Tr ${use("Font", "F_helv", f.ref)} ${n2(i.z)} Tf ${n2((wide(i.f, i.t, i.ls) / (wide(FONT.helv, i.t) || 1)) * 100)} Tz 1 0 0 -1 ${n2(i.x)} ${n2(i.y)} Tm ${f.encodeText(i.t)} Tj ET Q`); }
      }
    }
    return o.filter(Boolean).join("\n");
  }
  const sheet = { Font: {}, XObject: {} }, base = await stream("0 J 1 j\n" + (await write(fixed, sheet)), { Type: "XObject", Subtype: "Form", BBox: [0, 0, W, H].map(n2), Resources: sheet }, true); let t = Date.now();
  for (const [i, p] of people.entries()) { const res = { Font: {}, XObject: { Base: base } }, s = `q 1 0 0 -1 0 ${n2(H)} cm\n/Base Do\n${await write(each(p), res)}\nQ`, page = doc.addPage([W, H].map(n2)); page.node.set(N("Contents"), await stream(s, {})); page.node.set(N("Resources"), x.obj(res)); if (progress && Date.now() - t > 60) { progress(i + 1); await tick(); t = Date.now(); } }
  doc.setTitle(pl.title || (people.length === 1 ? "Certificate - " + people[0].name : "Certificates")); doc.setCreator("PDFBachat"); return savePdf(doc);
}
/** A file name every system can keep. */
const safe = (s, what = "certificate") => { s = clean(s).replace(/[\\/:*?"<>|\u0000-\u001f\u007f]/g, " ").replace(/\s+/g, " ").replace(/^[. ]+/, ""); s = cut(s).slice(0, 60).join("").replace(/[. ]+$/, ""); return !s || /^(con|prn|aux|nul|com\d|lpt\d)$/i.test(s) ? what + " " + s : s; };

/* ---------- Pictures ---------- */
const shot = (im, most) => { const w = im.naturalWidth || im.width || 600, h = im.naturalHeight || im.height || 600, k = min(1, most / max(w, h)), c = el("canvas", { width: max(1, round(w * k)), height: max(1, round(h * k)) }), g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); return c; };
/** A signature photographed on paper: the paper becomes clear, and the picture is trimmed to the ink. */
function lift(c) {
  const g = c.getContext("2d", { willReadFrequently: true }), { width: W, height: H } = c, d = g.getImageData(0, 0, W, H), a = d.data, light = (i) => 0.3 * a[i] + 0.59 * a[i + 1] + 0.11 * a[i + 2]; let clear = 0; for (let i = 3; i < a.length; i += 4) if (a[i] < 128) clear++; let x0 = W, y0 = H, x1 = -1, y1 = -1;
  // The paper is judged in small squares, so a shadow across the photo is not taken for ink.
  if (clear < a.length / 80) { const z = max(12, ceil(max(W, H) / 24)), nx = ceil(W / z), ny = ceil(H / z), bg = new Float32Array(nx * ny); for (let v = 0; v < ny; v++) for (let u = 0; u < nx; u++) { const l = []; for (let y = v * z; y < min(H, v * z + z); y += 2) for (let x = u * z; x < min(W, u * z + z); x += 2) l.push(light((y * W + x) * 4)); l.sort((p, q) => p - q); bg[v * nx + u] = l[(l.length * 0.85) | 0]; } const B = (u, v) => bg[clamp(v, 0, ny - 1) * nx + clamp(u, 0, nx - 1)]; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const fx = x / z - 0.5, fy = y / z - 0.5, u = Math.floor(fx), v = Math.floor(fy), p = fx - u, q = fy - v, b = (B(u, v) * (1 - p) + B(u + 1, v) * p) * (1 - q) + (B(u, v + 1) * (1 - p) + B(u + 1, v + 1) * p) * q, i = (y * W + x) * 4; a[i + 3] = round(clamp((b - light(i) - b * 0.13) / (b * 0.32), 0, 1) * 255); } g.putImageData(d, 0, 0); }
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (a[(y * W + x) * 4 + 3] > 90) { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y); } if (x1 < 0) throw new UserError("No ink was found in that picture. Sign in dark ink on white paper and take the photo again."); const m = 4, o = el("canvas", { width: x1 - x0 + 1 + m * 2, height: y1 - y0 + 1 + m * 2 }); o.getContext("2d", { willReadFrequently: true }).drawImage(c, m - x0, m - y0); return o;
}
async function openOwn(f) {
  if (f.pdf) { const js = await openJs(f.bytes), pg = await js.getPage(1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { width: 1600, max: 6e6 }), src = await openLib(f.bytes); js.loadingTask.destroy(); return { c, w: v.width, h: v.height, src, turn: ((src.getPage(0).getRotation().angle % 360) + 360) % 360, name: f.name, pages: f.pages }; }
  if (/\.(hei[cf])$/i.test(f.name) && !(await createImageBitmap(f.file).catch(() => null))) throw new UserError(`This browser cannot open “${f.name}”. Save it as a JPG or PNG and choose it again.`);
  const im = shot(await loadImage(f.file), 3500), c = el("canvas", { width: im.width, height: im.height }), g = c.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, 0, 0); return { c, img: { ...picOf(c), photo: true }, name: f.name };
}

/* ---------- Words to start from ---------- */
const TEXTS = {
  part: ["Taking part", { head: "Certificate of Participation", lead: "This certificate is given to", words: "for taking part with skill and good spirit." }], prize: ["Prize", { head: "Certificate of Merit", lead: "This certificate is given to", words: "for winning a prize." }], attend: ["Full attendance", { head: "Certificate of Attendance", lead: "This certificate is given to", words: "for coming to school every day this year." }], course: ["Course finished", { head: "Certificate of Completion", lead: "This is to certify that", words: "has completed the course." }], thanks: ["Thank you", { head: "Certificate of Thanks", lead: "With thanks to", words: "for time and help freely given to our school." }],
  hpart: ["हिन्दी: भाग लेने पर", { head: "प्रमाण पत्र", lead: "प्रमाणित किया जाता है कि", words: "ने कुशलता और उत्साह के साथ भाग लिया है।" }], hprize: ["हिन्दी: पुरस्कार", { head: "योग्यता प्रमाण पत्र", lead: "प्रमाणित किया जाता है कि", words: "ने पुरस्कार जीता है।" }],
};
const today = () => new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" }), SPOTS = { name: ["Name", { x: 0.5, y: 0.5, s: 44, c: "#15254A" }], words: ["Words", { x: 0.5, y: 0.62, s: 17, c: "#222222", w: 0.8 }], date: ["Date", { x: 0.25, y: 0.84, s: 14, c: "#222222" }], sign: ["Signature", { x: 0.75, y: 0.8, s: 24, c: "#222222" }] };
const fresh = () => ({ list: "", read: {}, gap: "out", design: "lace", pal: {}, way: "l", paper: paperHere(), nameFont: "", nameSize: 100, pics: {}, t: { ...TEXTS.part[1], school: "", date: today(), s1n: "", s1r: "Principal", s2n: "", s2r: "", ownWords: "", ownDate: "" }, pos: Object.fromEntries(Object.entries(SPOTS).map(([k, v]) => [k, { ...v[1] }])) });
/** What was kept, taken only where it still makes sense. */
function kept() {
  const d = fresh(); try { const v = JSON.parse(localStorage.getItem(KEY)); if (!v || typeof v !== "object") return d; if (typeof v.list === "string") d.list = v.list; if (v.read && typeof v.read === "object") d.read = v.read; if (v.gap === "gap") d.gap = "gap"; if (DESIGNS.some((x) => x.id === v.design)) d.design = v.design; for (const x of DESIGNS) if (x.pals[v.pal?.[x.id]]) d.pal[x.id] = v.pal[x.id]; if (v.way === "p") d.way = "p"; d.paper = paperOf(v.paper); if (NAMEFONT[v.nameFont]) d.nameFont = v.nameFont; if (v.nameSize >= 60 && v.nameSize <= 140) d.nameSize = v.nameSize; for (const k in d.t) if (typeof v.t?.[k] === "string") d.t[k] = v.t[k]; for (const k in d.pos) for (const q of ["x", "y", "s"]) if (Number.isFinite(v.pos?.[k]?.[q])) d.pos[k][q] = v.pos[k][q]; for (const k in d.pos) { if (/^#[0-9a-f]{6}$/i.test(v.pos?.[k]?.c)) d.pos[k].c = v.pos[k].c; if (NAMEFONT[v.pos?.[k]?.f]) d.pos[k].f = v.pos[k].f; } d.urls = v.pics && typeof v.pics === "object" ? v.pics : {}; d.was = true; } catch { /* nothing kept, or storage is blocked */ } return d;
}

/* ---------- The page ---------- */
function mount(root) {
  const d = kept(), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  let R = { people: [], cols: [], notes: [] }, at = 0, sel = "name", ready = false, working = false, raf, turn = 0, okTwice = "", okGap = "", sheetNote = null, shown = null;

  /* 1. The names */
  const box = el("textarea", { id: "ct-names", rows: "8", spellcheck: false, autocomplete: "off", placeholder: NAMES3.join("\n"), oninput: () => { d.list = box.value; sheetNote = null; d.read = {}; soon(read, 150); } }); box.value = d.list;
  const count = el("p.ct-count", { role: "status" }), also = el("div.small", { hidden: true }), notes = el("div.ct-notes");
  const dz = dropzone({ accept: ".csv,.tsv,.txt,.xlsx,.xlsm", label: "Choose a list", small: true, raw: true, onfiles: ([f]) => openList(f) }); dz.box.querySelector("p").textContent = "Excel or CSV. Or drop it here.";
  const how = el("details.plus", { hidden: true }, el("summary", {}, "Change how the list is read")), s1 = el("section.step.ct-list", {}, el("h2", {}, "1. The names"), el("label.ct-lab", { for: "ct-names" }, "One name on each line", el("small", {}, "Class, prize and more can follow, as copied from Excel or with commas between.")), box, dz.box, count, also, notes, how);

  /* 2. The certificate */
  const thumbs = el("div.ct-picks", { role: "group", "aria-label": "Design" }), pals = el("div.ct-pals", { role: "group", "aria-label": "Colours" }), ownName = el("p.small", { hidden: true });
  const paper = paperPick(d.paper, (v) => { d.paper = v; fitOwn(d.own, v); touch(); }), way = choice("Which way round", [["l", "Wide (landscape)"], ["p", "Tall (portrait)"]], d.way, (v) => { d.way = v; drawThumbs(); touch(); }), own = dropzone({ accept: ".pdf,image/*,.heic,.heif", label: "Choose your design", small: true, onfiles: ([f]) => addOwn(f) }); own.box.hidden = true; own.box.querySelector("p").textContent = "A picture or PDF with an empty space for the name.";
  const pickB = [...DESIGNS.map((x) => [x.id, x.name]), ["own", "Use my own design"]].map(([id, name]) => el("button.ct-pick", { type: "button", "aria-pressed": String(d.design === id), onclick: () => pick(id) }, id === "own" ? el("span.ct-plus", { "aria-hidden": "true" }, "+") : el("canvas", { "aria-hidden": "true" }), el("b", {}, name))); thumbs.append(...pickB);
  const s2 = el("section.step.ct-design", {}, el("h2", {}, "2. The certificate"), thumbs, own.box, ownName, paper.box, way.box, pals);

  /* Preview */
  const cv = el("canvas", { role: "img" }), stage = el("div.ct-paper", {}, cv), who = el("select", { "aria-label": "Show the certificate of", onchange: () => { at = +who.value; touch(); } }), prev = el("button.ib", { type: "button", "aria-label": "Previous", onclick: () => step(-1) }, "←"), next = el("button.ib", { type: "button", "aria-label": "Next", onclick: () => step(1) }, "→"), tell = el("p.small", { role: "status" }), miss = el("p.note", { hidden: true, role: "status" }), oneB = kb("Save only this one", saveOne);
  const place = el("div.ct-place", { hidden: true }), side = el("section.step.ct-side", {}, el("h2", {}, "Preview"), stage, el("div.ct-nav", {}, prev, who, next), tell, miss, place, el("p.acts", {}, oneB));

  /* 3. The words */
  let last = "words"; const T = (id, label, hint, o = {}) => ({ id, label, hint, type: "text", def: d.t[id], ...o }), change = (v, id) => { d.t[id] = v[id]; if (/Words|Date|words|head|lead|date/.test(id)) marks(); touch(); };
  const start0 = el("select", { id: "ct-start", onchange: () => { const x = TEXTS[start0.value]; if (!x) return; const was = { ...d.t }; set(x[1]); start0.value = ""; toast(`“${x[0]}” words are in place.`, { label: "Undo", run: () => set(was) }); } }, el("option", { value: "" }, "Choose"), Object.entries(TEXTS).map(([k, v]) => el("option", { value: k }, v[0])));
  const f = fields([T("school", "School or group"), T("head", "Heading"), T("lead", "Line above the name"), T("words", "Words below the name", "Add the event if there was one, such as the Annual Sports Day.", { type: "area", rows: 3 })], change), g = fields([T("date", "Date"), T("s1n", "Name of the person who signs"), T("s1r", "Their post")], change), g2 = fields([T("s2n", "Second person who signs"), T("s2r", "Their post")], change), fo = fields([T("ownWords", "Words to add", "Leave it empty if your design already has them.", { type: "area", rows: 3 }), T("ownDate", "Date to add")], change);
  const areaOf = (b, id) => b.box.querySelectorAll("input,textarea")[id], inputs = { school: areaOf(f, 0), head: areaOf(f, 1), lead: areaOf(f, 2), words: areaOf(f, 3), date: areaOf(g, 0), ownWords: areaOf(fo, 0), ownDate: areaOf(fo, 1) }; for (const k in inputs) inputs[k].addEventListener("focus", () => (last = k));
  const marksBox = el("div.ct-marks"), look = fields([{ id: "nameFont", label: "Letters of the name", type: "select", def: d.nameFont, options: [["", "As the design has it"], ["formal", "Formal"], ["hand", "Handwritten"], ["strong", "Strong"]] }, { id: "nameSize", label: "Size of the name", type: "range", min: 60, max: 140, step: 5, unit: "%", def: d.nameSize }], (v) => { d.nameFont = v.nameFont; d.nameSize = v.nameSize; touch(); });
  const logo = picRow("logo", "Logo", "It goes at the top."), sign1 = picRow("sign1", "Signature picture", "Sign on white paper and take a photo. The paper is taken away."), sign2 = picRow("sign2", "Second signature picture", "");
  const words = el("div", {}, el("div.fld", {}, el("label", { for: "ct-start" }, "Start with", el("small", {}, "Ready words you can change")), start0), logo.box, f.box, marksBox), ownWords = el("div", { hidden: true }, fo.box), foot = el("div", {}, g.box), more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), look.box, g2.box, sign2.box);
  const wipeB = kb("Clear this certificate", wipe), keepNote = el("p.small", {}, "Your list and words stay in this browser until you clear them."), s3 = el("section.step.ct-words", {}, el("h2", {}, "3. The words"), words, ownWords, foot, sign1.box, more, el("div.ct-keep", {}, keepNote, wipeB));

  const unused = el("p.small.ct-unused", { hidden: true, role: "status" }), go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }), plate = el("div.plate.work.ct-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), side, s3), el("section.step.run", {}, unused, el("p.acts", {}, go), m.box)); root.append(plate, res);

  /* Keeping the draft. Only what the person typed and chose, and small copies of the pictures. */
  const timers = {}; function soon(fn, ms) { clearTimeout(timers[fn.name]); timers[fn.name] = setTimeout(fn, ms); }
  const bare = onlyOwn(KEY), asNew = ({ own, was, urls, ...v }) => JSON.stringify(v); // only what is kept counts, so not the design file of one's own
  let gone = false; function keep() { if (gone || bare(asNew(d) === asNew(fresh()))) return; const v = { list: d.list, read: d.read, gap: d.gap, design: d.design, pal: d.pal, way: d.way, paper: d.paper, nameFont: d.nameFont, nameSize: d.nameSize, t: d.t, pos: d.pos, pics: Object.fromEntries(Object.entries(d.pics).filter(([, p]) => p).map(([k, p]) => [k, p.url])) }, put = (x) => { try { localStorage.setItem(KEY, JSON.stringify(x)); return true; } catch { return false; } }; const all = put(v), some = all || put({ ...v, pics: {} }); keepNote.textContent = all ? "Your list and words stay in this browser until you clear them." + (d.own ? " Your own design file is not kept." : "") : some ? "Your list and words stay in this browser. The pictures were too large to keep." : "This browser does not keep your work. Finish before you close the page."; }
  addEventListener("pagehide", () => { if (timers.keep) keep(); });
  async function wipe() {
    if (!(await dialog("Clear this certificate?", el("p", {}, "The names, words and pictures are removed from this browser. Files you saved stay where they are."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; clearTimeout(timers.keep); timers.keep = 0; try { localStorage.removeItem(KEY); } catch { /* blocked */ } gone = true; busy(false); location.reload();
  }

  /* Reading the list */
  async function openList(x) {
    m.set(0.3, "Reading the list…"); try { const o = await import("./office-in.js"), b = new Uint8Array(await x.file.arrayBuffer()); if (b[0] === 0x50 && b[1] === 0x4b) { const w = await o.xlsx(b); try { const all = w.sheets.filter((s) => !s.hidden && !s.empty); if (!all.length) throw new UserError(`“${x.name}” has no names in it.`); const take = (s) => { fill(gridOf(s)); sheetNote = all.length > 1 ? { now: s.name, all: all.map((q) => [q.name, gridOf(q)]) } : null; }; take(all.find((s) => gridOf(s).slice(0, 1).some((r) => r.some((c) => NAMED.test(clean(c)) || FIRST.test(clean(c))))) || all[0]); } finally { w.free(); } } else if (/\.xls[xm]?$/i.test(x.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV, or copy the names and paste them."); else { const t = o.decode(b); if (!t.trim()) throw new UserError(`“${x.name}” is empty.`); sheetNote = null; fill(o.csvRows(t, /\.tsv$/i.test(x.name) || /\t/.test(t) ? "\t" : "")); } m.done(); await read(); } catch (e) { m.fail(e); }
  }
  function fill(rows) { const was = d.list; d.list = box.value = rows.map((r) => r.map(clean).join("\t").replace(/\t+$/, "")).join("\n").replace(/^\n+|\n+$/g, ""); d.read = {}; if (was.trim() && was !== d.list) toast("The new list took the place of the old one.", { label: "Undo", run: () => { d.list = box.value = was; sheetNote = null; read(); } }); }
  let seq = 0; async function read() {
    const me = ++seq, was = R.people[at], long = R.people.length; let r = await readList(d.list, d.read); if (me !== seq) return; if (r.people.length > MOST) { r.notes.push(`Only the first ${MOST.toLocaleString("en-IN")} names are used. Make the rest in a second go.`); r.people = r.people.slice(0, MOST); }
    R = r; await letters(); if (me !== seq) return; const again = was && long ? R.people.findIndex((p) => p.name === was.name && p.row === was.row) : -1; at = again >= 0 && R.people.length === long ? again : longest(); busy(R.people.length); names(); tips(); marks(); touch();
  }
  /** The widest name comes first, because that is where a layout breaks. */
  const longest = () => { if (!ready) return 0; let b = 0, w = 0; R.people.forEach((p, i) => { const v = wide(FONT.timesBI, p.name); if (v > w) { w = v; b = i; } }); return b; };
  const letters = async () => { if (!ready) return; const t = d.list + Object.values(d.t).join(); if (HINDI.test(t)) await needHindi(true).catch(() => {}); };
  function names() { who.replaceChildren(...(R.people.length ? R.people.map((p, i) => el("option", { value: String(i) }, `${i + 1}. ${p.name}`)) : [el("option", { value: "0" }, "Sample name")])); who.disabled = !R.people.length; }
  const list = (v) => (v.length < 3 ? v.join(" and ") : v.length === 3 ? `${v[0]}, ${v[1]} and ${v[2]}` : `${v[0]}, ${v[1]} and ${v.length - 2} others`), used = () => [...new Set((d.design === "own" ? [d.t.ownWords, d.t.ownDate] : [d.t.school, d.t.head, d.t.lead, d.t.words, d.t.date]).flatMap(tokensIn))];
  /** What was noticed in the list, each with what can be done about it. */
  function tips() {
    const n = R.people.length, v = [], note = (t, ...b) => v.push(el("div.note.ct-tip", {}, el("p", {}, t), b.length > 0 && el("p.acts", {}, b)));
    const pk = [...dz.box.querySelectorAll(".btn")].find((b) => /^Choose/.test(b.textContent)); if (pk) { pk.classList.toggle("ghost", n > 0); pk.textContent = n ? "Choose another list" : "Choose a list"; }
    say(count, n ? `${plural(n, "name")} read` : d.list.trim() ? "No names were found yet" : ""); unusedCols(n);
    if (sheetNote) note(`This file has ${sheetNote.all.length} sheets. The names are from “${sheetNote.now}”.`, ...sheetNote.all.filter(([k]) => k !== sheetNote.now).slice(0, 6).map(([k, rows]) => kb(`Use “${k}”`, () => { const s = sheetNote; fill(rows); sheetNote = { ...s, now: k }; read(); })));
    R.notes.forEach((t) => note(t)); const { groups, same } = repeats(R.people), key = groups.map((q) => q.map((p) => p.row)).join("|"), rows = (q) => `${q[0].name} (lines ${list(q.map((p) => p.row))})`;
    if (groups.length && key !== okTwice) { const other = groups.filter((q) => !q.some((p) => same.includes(p.row))); note(`${groups.length === 1 ? "1 name appears" : groups.length + " names appear"} more than once: ${groups.slice(0, 4).map(rows).join(", ")}${groups.length > 4 ? " and more" : ""}. ${other.length === groups.length ? "Their other details differ, so they may be different people." : "Keep them all?"}`, kb("Keep all", () => { okTwice = key; tips(); box.focus(); }), same.length > 0 && kb(same.length === 1 ? "Take out the repeat" : `Take out ${same.length} repeats`, () => drop(same))); }
    for (const k of used()) { if (k === "name") continue; const col = R.cols.find((c) => c.n.toLowerCase() === k); if (!col || !n) continue; const e = R.people.filter((p) => !p.v[k]), id = k + e.map((p) => p.row); if (!e.length || okGap === id) continue; note(`No ${col.n.toLowerCase()} for ${list(e.map((p) => p.name))}. ${d.gap === "out" ? "The line that needs it is left out for them." : "The line stays, with nothing in that place."}`, kb(d.gap === "out" ? "Keep the line" : "Leave the line out", () => { d.gap = d.gap === "out" ? "gap" : "out"; tips(); touch(); }), kb(e.length === 1 ? "Show it" : "Show the first", () => { at = R.people.indexOf(e[0]); touch(); stage.scrollIntoView({ block: "nearest" }); })); }
    if (ready) { const odd = R.people.filter((p) => lacks(p.name).length); if (odd.length) note(`This device has no letters for ${list(odd.map((p) => p.name))}, so ${odd.length === 1 ? "that name" : "those names"} would print as empty boxes. Try another phone or computer.`); }
    notes.replaceChildren(...v); how.hidden = !(n && (R.multi || R.head)); if (!how.hidden) { const h = fields([{ id: "ni", label: "The names are in", type: "select", def: String(R.ni), options: R.all.map(([i, t]) => [String(i), t]) }, { id: "head", label: "The first line is headings, not a person", type: "check", def: !!R.head }], (q, id) => { d.read = id === "head" ? { head: q.head } : { ...d.read, name: +q.ni }; read(); }), had = how.contains(document.activeElement) ? document.activeElement.type : ""; how.replaceChildren(how.firstChild, h.box); if (had) h.box.querySelector(had === "checkbox" ? "input" : "select")?.focus(); }
  }
  /** Columns that were read but are not on the certificates yet: said beside the list and again above the main button. */
  let added = null; function unusedCols(n) {
    const u = used(), left = R.cols.filter((c) => !u.includes(c.n.toLowerCase())).map((c) => c.n), k = d.design === "own" ? "ownWords" : "words", had = also.contains(document.activeElement);
    if (added && !(n && d.t[k] === added.now && added.k === k)) added = null;
    also.hidden = !(n && R.cols.length); also.replaceChildren(el("p", {}, `Also read: ${R.cols.map((c) => c.n).join(", ")}.${((v) => (v.length ? ` ${list(v.map((c, i) => (i ? c.toLowerCase() : c)))} ${v.length > 1 ? "are" : "is"} in the words.` : ""))(R.cols.map((c) => c.n).filter((c) => !left.includes(c)))}`), el("p.acts", {}, added && kb("Undo", () => put(added.was)), left.slice(0, 4).map((c) => kb(`Put the ${c.toLowerCase()} in the words`, () => { const was = d.t[k], now = (was.trim() ? was.trimEnd() + "\n" : "") + `${c}: [${c}]`; added = { n: c, was, now, k }; put(now); }))));
    if (had) (also.querySelector("button") || box).focus();
    const l = left.map((c, i) => (i ? c.toLowerCase() : c)); say(unused, n && left.length ? `${list(l)} ${left.length > 1 ? "are" : "is"} not on the certificates.` : "");
    function put(v) { const i = inputs[k]; i.value = v; i.dispatchEvent(new Event("input", { bubbles: true })); }
  }
  /** Takes whole lines out of what was pasted. */
  async function drop(rows) { const was = d.list, { csvRows } = await import("./office-in.js"), sep = /\t/.test(was) ? "\t" : was.includes(",") ? "," : was.includes(";") ? ";" : "\t", all = csvRows(was.replace(/\r\n?/g, "\n"), sep), q = (c) => (c.includes(sep) || /["\n]/.test(c) ? `"${c.replace(/"/g, '""')}"` : c); if (all.filter((r) => r.some((c) => c.trim())).length < 2) { const n = was.split(sep).filter((x) => clean(x)); d.list = n.filter((_, i) => !rows.includes(i + 1)).join(sep); } else d.list = all.filter((_, i) => !rows.includes(i + 1)).map((r) => r.map(q).join(sep)).join("\n"); box.value = d.list; await read(); toast(rows.length === 1 ? "1 repeat taken out." : `${rows.length} repeats taken out.`, { label: "Undo", run: () => { d.list = box.value = was; read(); } }); box.focus(); }

  /** Buttons that put a column into the words. */
  function marks() {
    const cols = [...R.cols.map((c) => c.n)], mine = d.design === "own", v = [...(mine ? [] : ["Name"]), ...cols], bad = used().filter((k) => k !== "name" && !R.cols.some((c) => c.n.toLowerCase() === k));
    marksBox.replaceChildren(...[(cols.length || !mine) && el("p.small", {}, cols.length ? "Press one to put it into the words. Each person gets their own." : "Each person's name can go inside the words too. Paste a list with class or prize beside the names to use those."), v.length && el("p.acts", {}, v.map((n) => kb(n, () => insert(n), { "aria-label": `Put ${n} into the words` }))), bad.length > 0 && R.people.length > 0 && el("p.bad", { role: "status" }, `Your list has no column called ${bad.map((k) => "“" + k + "”").join(" or ")}, so [${bad[0]}] prints as it is.`)].filter(Boolean)); tips();
  }
  function insert(n) { const k = d.design === "own" ? (last === "ownDate" ? last : "ownWords") : inputs[last] && !/^own/.test(last) ? last : "words", i = inputs[k], a = i.selectionStart ?? i.value.length, b = i.selectionEnd ?? a, end = document.activeElement !== i && !i.dataset.at ? i.value.length : a, p = i.value.slice(0, end), q = i.value.slice(Math.max(b, end)), t = (p && !/[\s(]$/.test(p) ? " " : "") + `[${n}]` + (q && !/^[\s.,;)]/.test(q) ? " " : ""); i.value = p + t + q; i.focus(); i.selectionStart = i.selectionEnd = (p + t).length; i.dispatchEvent(new Event("input", { bubbles: true })); }
  function set(v) { for (const b of [f, g, g2, fo]) for (const k in b.val) if (k in v) b.set(k, v[k]); }

  /* Design */
  async function pick(id) { d.design = id; pickB.forEach((b, i) => b.setAttribute("aria-pressed", String((DESIGNS[i]?.id || "own") === id))); face(); marks(); touch(); }
  function face() {
    const mine = d.design === "own", D = DESIGNS.find((x) => x.id === d.design); own.box.hidden = !mine; side.classList.toggle("mine", mine); way.box.hidden = pals.hidden = mine; paper.box.hidden = mine && !d.own?.img; words.hidden = foot.hidden = more.hidden = mine; ownWords.hidden = !mine; place.hidden = !(mine && d.own); (mine ? ownWords : words).append(marksBox); say(ownName, mine && d.own ? d.own.name + (d.own.pages > 1 ? ` · page 1 of ${d.own.pages} is used` : "") : "");
    if (D) { const now = d.pal[D.id] || 0; pals.replaceChildren(...D.pals.map(([n, c], i) => el("button.ct-pal", { type: "button", "aria-pressed": String(i === now), onclick: () => { d.pal[D.id] = i; face(); drawThumbs(); touch(); pals.children[i].focus(); } }, el("i", { "aria-hidden": "true", style: { background: `linear-gradient(90deg,${c.a} 0 50%,${c.b} 50%)` } }), n))); }
    if (mine && d.own) places();
  }
  function drawThumbs() { if (!ready) return; const s = { ...fresh(), way: d.way, pal: d.pal, paper: "a4" }; s.t.school = "Your school"; s.t.words = "for taking part"; s.t.date = ""; s.t.s1r = ""; DESIGNS.forEach((D, i) => { const c = pickB[i].querySelector("canvas"), p = plan({ ...s, design: D.id }, []), k = 300 / max(p.W, p.H); c.width = round(p.W * k); c.height = round(p.H * k); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, [...p.fixed, ...p.each({ name: NAMES3[0], v: {} })], s, k); }); thumbs.classList.toggle("tall", d.way === "p"); }
  async function addOwn(x) { m.set(0.3, "Opening your design…"); try { d.own = fitOwn(await openOwn(x), d.paper); d.design = "own"; m.done(); await pick("own"); toast("Now put the name in its place. The buttons are under the preview."); } catch (e) { m.fail(e); } }

  /* Moving the words on a design of one's own */
  function places() {
    const has = Object.keys(SPOTS).filter((k) => ownHas(d, k)); if (!has.includes(sel)) sel = "name"; const o = d.pos[sel], had = place.contains(document.activeElement) && document.activeElement.dataset.k, B = (k, t, n, x, y) => el("button.ib", { type: "button", "aria-label": n, "data-k": k, onclick: () => nudge(x, y) }, t);
    const col = el("input", { type: "color", value: o.c, id: "ct-col", "data-k": "col", oninput: () => { o.c = col.value; touch(); } }), ft = el("select", { id: "ct-ft", "data-k": "ft", onchange: () => { o.f = ft.value; touch(); } }, [["formal", "Formal"], ["hand", "Handwritten"], ["strong", "Strong"]].map(([v, t]) => el("option", { value: v, selected: v === (o.f || "formal") }, t)));
    place.replaceChildren(...[el("p.small", {}, "Drag the words on the preview, or use these buttons. Arrow keys work on the preview too."), el("div.tools", { role: "group", "aria-label": "Which words to move" }, has.map((k) => kb(SPOTS[k][0], () => { sel = k; places(); touch(); }, { "aria-pressed": String(k === sel), "data-k": "s" + k }))), el("div.ct-move", { role: "group", "aria-label": "Move and size" }, B("l", "←", "Move left", -1, 0), B("u", "↑", "Move up", 0, -1), B("d", "↓", "Move down", 0, 1), B("r", "→", "Move right", 1, 0), el("button.ib", { type: "button", "aria-label": "Smaller", "data-k": "-", onclick: () => grow(0.93) }, "−"), el("button.ib", { type: "button", "aria-label": "Larger", "data-k": "+", onclick: () => grow(1 / 0.93) }, "+")), sel !== "sign" && el("div.fld", {}, el("label", { for: "ct-ft" }, "Letters"), ft), sel !== "sign" && el("div.fld", {}, el("label", { for: "ct-col" }, "Colour"), col)].filter(Boolean)); if (had) place.querySelector(`[data-k="${had}"]`)?.focus();
  }
  function nudge(x, y, k = 0.008) { const o = d.pos[sel]; o.x = clamp(o.x + x * k, 0.04, 0.96); o.y = clamp(o.y + y * k, 0.03, 0.97); touch(); } function grow(k) { const o = d.pos[sel]; o.s = clamp(o.s * k, 7, 160); touch(); }
  stage.onkeydown = (e) => { if (d.design !== "own" || !d.own || e.ctrlKey || e.metaKey || e.altKey) return; const a = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key], k = e.shiftKey ? 0.04 : 0.008; if (a) nudge(...a, k); else if (e.key === "+" || e.key === "=") grow(1 / 0.93); else if (e.key === "-") grow(0.93); else return; e.preventDefault(); };
  let drag = null; const ptOf = (e) => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]; };
  cv.onpointerdown = (e) => { if (d.design !== "own" || !d.own || e.button) return; const [x, y] = ptOf(e), near = Object.keys(SPOTS).filter((k) => ownHas(d, k)).map((k) => [k, abs(y - d.pos[k].y) * 3 + abs(x - d.pos[k].x)]).sort((a, b) => a[1] - b[1])[0][0]; sel = near; const o = d.pos[sel]; drag = [x - o.x, y - o.y]; cv.setPointerCapture(e.pointerId); stage.focus({ preventScroll: true }); places(); touch(); };
  cv.onpointermove = (e) => { if (!drag) return; const [x, y] = ptOf(e), o = d.pos[sel]; o.x = clamp(x - drag[0], 0.04, 0.96); o.y = clamp(y - drag[1], 0.03, 0.97); if (abs(o.x - 0.5) < 0.012) o.x = 0.5; touch(); }; cv.onpointerup = cv.onpointercancel = () => (drag = null);

  /* Pictures: logo and signatures */
  function picRow(k, label, hint) {
    const inp = el("input.vh", { type: "file", accept: "image/*", tabindex: "-1", "aria-hidden": "true" }), b = kb("Choose a picture", () => inp.click(), { "aria-label": label + ": choose a picture" }), x = kb("Take it off", () => { delete d.pics[k]; show(); touch(); b.focus(); }, { "aria-label": label + ": take it off" }), im = el("img", { alt: "" }), err = el("p.bad", { role: "alert", hidden: true });
    const show = () => { const p = d.pics[k]; x.hidden = im.hidden = !p; if (p) im.src = p.url; b.textContent = p ? "Choose another" : "Choose a picture"; if (k === "sign1") { d.own && places(); } };
    inp.onchange = async () => { const q = inp.files[0]; inp.value = ""; if (!q) return; say(err); try { let c = shot(await loadImage(q), k === "logo" ? 700 : 1000); if (k !== "logo") c = shot(lift(c), 600); d.pics[k] = { ...picOf(c), url: c.toDataURL("image/png") }; show(); touch(); } catch (e) { say(err, e instanceof UserError ? e.message : `“${q.name}” could not be opened. Choose another picture.`); } };
    return { show, box: el("div.fld.ct-pic", {}, el("div", {}, el("b", {}, label), hint && el("small", {}, hint)), el("div.ct-pic-b", {}, im, b, x, inp), err) };
  }

  /* Showing */
  function step(n) { const c = R.people.length || 1; at = (at + n + c) % c; touch(); }
  function touch() { if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working) m.done(); if (ready) soon(keep, 500); cancelAnimationFrame(raf); raf = requestAnimationFrame(async () => { if (HINDI.test(Object.values(d.t).join()) && !ownDeva && ready) await letters(); show(); }); }
  function show() {
    const n = R.people.length, mine = d.design === "own", p = R.people[at] || { name: NAMES3[0], v: {} }; at = min(at, max(0, n - 1)); go.disabled = working || !ready || !n || (mine && !d.own); go.textContent = !n ? "Paste the names first" : mine && !d.own ? "Choose your design first" : `Make ${plural(n, "certificate")}`; oneB.hidden = !n || (mine && !d.own); who.value = String(at); prev.disabled = next.disabled = n < 2; if (!ready) return;
    say(tell, mine && !d.own ? "Your design shows here once you choose it." : !n ? "This is a sample. Paste your list to see the real names." : n > 1 && at === longest() ? "The longest name is shown first. That is where words may not fit." : ""); stage.hidden = mine && !d.own; if (stage.hidden) return; if (mine) { stage.tabIndex = 0; stage.setAttribute("role", "group"); stage.setAttribute("aria-label", "Preview. Arrow keys move the chosen words, plus and minus change their size."); } else stage.removeAttribute("tabindex");
    const pl = plan(d, R.people), items = [...pl.fixed, ...pl.each(p)], k0 = min((stage.clientWidth - 24) / pl.W, (matchMedia("(min-width:900px)").matches ? max(300, innerHeight * (mine ? 0.5 : 0.62)) : 560) / pl.H); if (!(k0 > 0)) return; const r = min(3, (devicePixelRatio || 1) * 1.5) * k0; cv.style.width = pl.W * k0 + "px"; cv.width = round(pl.W * r); cv.height = round(pl.H * r); const q = cv.getContext("2d"); q.fillStyle = "#fff"; q.fillRect(0, 0, cv.width, cv.height); paint(q, items, d, r);
    if (mine) { const v = items.filter((i) => i.k === sel); if (v.length) { let x0 = 1e9, y0 = 1e9, x1 = 0, y1 = 0; for (const i of v) { const a = i.pic ? [i.x, i.y, i.x + i.w, i.y + i.h] : [i.x, i.y - i.z, i.x + wide(i.f, i.t, i.ls) * i.z, i.y + i.z * 0.35]; x0 = min(x0, a[0]); y0 = min(y0, a[1]); x1 = max(x1, a[2]); y1 = max(y1, a[3]); } q.setLineDash([5, 4]); q.lineWidth = 1.2; q.strokeStyle = "#2546E8"; q.strokeRect(x0 - 5, y0 - 3, x1 - x0 + 10, y1 - y0 + 6); q.setLineDash([]); } }
    cv.setAttribute("aria-label", `Certificate for ${p.name}`); const small = items.filter((i) => i.t && i.z < 9); say(miss, small.length ? "Some words are very small now. Use fewer words, or remove a line." : "");
  }
  let wide0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making the files */
  const base = () => safe([clean(d.t.head).replace(TOKEN, "") || "Certificates", d.design === "own" ? "" : clean(d.t.school).replace(TOKEN, "")].filter(Boolean).join(" - ")), names0 = (ps) => { const w = String(ps.length).length; return ps.map((p, i) => `${String(i + 1).padStart(max(2, w), "0")} ${safe(p.name)}.pdf`); };
  const still = (on) => { for (const x of plate.children) if (!x.contains(m.box)) x.inert = on; }; // all but the line with the Stop button
  async function work(fn) { if (working) return; working = true; still(true); oneB.disabled = true; go.disabled = true; let e, r; m.set(0.05, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); try { await letters(); r = await fn(); m.done(); } catch (err) { e = err; r = null; } working = false; still(false); oneB.disabled = false; show(); if (e) { m.fail(e); go.focus(); } return r; }
  async function saveOne() { const p = R.people[at], r = p && (await work(() => makePdf(d, plan(d, R.people), [p], new Map()))); if (r) { download(new Blob([r], { type: "application/pdf" }), safe(p.name) + " certificate.pdf"); toast(`The certificate for ${p.name} is saved.`); oneB.focus(); } }
  async function run() {
    clearTimeout(timers.read); await read(); const ps = R.people, n = ps.length; if (!n || go.disabled) return; const snap = { ...d, t: { ...d.t }, pics: { ...d.pics }, pos: structuredClone(d.pos) }, pl = plan(snap, ps), file = base(), r = await work(() => makePdf(snap, pl, ps, new Map(), (i) => m.set(i / n, `Certificate ${i} of ${n}`))); if (!r) return; const [W, H] = [pl.W, pl.H], on = snap.design === "own" && !snap.own.img ? (abs(min(W, H) - 612) < 3 && abs(max(W, H) - 792) < 3 ? "letter" : "a4") : snap.paper;
    const told = el("p.small", { role: "status" }), zm = meter({ stop: true }), z = button(n === 1 ? "Save as a ZIP" : `Save ${n} files in a ZIP`, async () => {
      z.disabled = true; told.textContent = ""; try { zm.set(0.02, "Working…"); const shared = new Map(), outs = [], nm = names0(ps); let t = Date.now(); for (const [i, p] of ps.entries()) { outs.push(out(nm[i], await makePdf(snap, pl, [p], shared))); if (Date.now() - t > 80) { zm.set((i + 1) / n, `Certificate ${i + 1} of ${n}`); await tick(); t = Date.now(); } } const q = await zipAll(outs, file + ".zip"); zm.done(); download(q.blob, q.name); told.textContent = `Saved: ${plural(n, "file")}, such as “${nm[0]}”.`; } catch (e) { if (zm.stopping) zm.fail(null, false, { say: "Stopped. No ZIP was saved." }); else { zm.done(); m.fail(e); told.textContent = "The ZIP could not be made on this device. Use the PDF instead."; } } z.disabled = false;
    }, ".ghost");
    results(res, [out(file + ".pdf", r)], { note: `${plural(n, "certificate")}, one on each page.`, html: el("p.note", {}, el("b", {}, `Print on ${PAPERS[on][0]}, ${W > H ? "landscape" : "portrait"}.`), " Thick paper looks best. Print one page first to check the colours. If a border is cut off, choose Fit to page.") });
    if (n > 1) res.querySelector(".acts").after(el("div.ct-zip", {}, el("div", {}, el("b", {}, "Sending them one by one?"), el("p.small", {}, "Get a file for each person, with the name in the file name."), told, zm.box), z)); const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  face(); show(); (async () => {
    await start(); for (const k of ["logo", "sign1", "sign2"]) if (/^data:image\/png/.test(d.urls?.[k] || "")) try { d.pics[k] = { ...picOf(shot(await loadImage(d.urls[k]), 1000)), url: d.urls[k] }; } catch { /* a damaged picture is dropped */ } logo.show(); sign1.show(); sign2.show(); ready = true; await letters(); drawThumbs(); await read(); root.dataset.cert = "1";
  })().catch((e) => { console.error(e); m.fail(new UserError("The letters for the certificate did not load. Check your connection and reload the page.")); });
  /** From the desk: a list fills the names, a picture or PDF becomes the design. */
  return { take(fs) { for (const x of [...fs]) /\.(csv|tsv|txt|xls[xm]?)$/i.test(x.name) ? dz.take([x]) : own.take([x]); } };
}
/** Rows of a sheet as plain words, read from the table our Excel reader makes. */
function gridOf(s) { if (s.grid) return s.grid; const t = new DOMParser().parseFromString(s.html({})[0].html, "text/html"); return (s.grid = [...t.querySelectorAll("tr")].map((r) => [...r.cells].flatMap((c) => [c.textContent, ...Array(c.colSpan - 1).fill("")]))); }
/** Shared with letters.js and practice.js: reading a list, the letters and pictures, and drawing on screen and in the PDF. */
export { A4, FONT, TALL, RTL, HINDI, NAMED, FIRST, clean, cut, bare, css, start, needHindi, glyph, plain, wide, lacks, readList, repeats, gridOf, picOf, shot, lift, paint, makePdf, safe };
export default { certificates: { mount } };
