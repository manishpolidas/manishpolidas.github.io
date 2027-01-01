// Highlights to study sheet: collects every highlight, underline, note and boxed area from one or more PDFs, with its page number, into one short PDF or Word file.
// Marks are read from the file's own mark list (pdf-lib), words from the place of every letter on the page (pdf.js drawing commands), so only the marked letters are taken. Marks that were made part of the page are looked for in the drawing itself.
import { L, el, esc, out, openJs, openLib, items, render, toBytes, plural, stem, size, tick, uid, UserError } from "./core.js";
import { dropzone, results, meter, busy, toast, errorText, handTo } from "./ui.js";
import { button } from "./kit.js";

/* ---------- Letters and shapes of a page, in the page's own space (y up) ---------- */
const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3], m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
const at = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]], ONE = [1, 0, 0, 1, 0, 0];
const near = (a, b, e = 0.002) => Math.abs(a - b) < e, square = (m) => near(Math.hypot(m[0], m[1]), 1) && near(m[0], m[3]) && near(m[1], -m[2]), right = (m) => square(m) && (near(m[0], 0) || near(m[1], 0));
const boxOf = (ps) => { const xs = ps.map((p) => p[0]), ys = ps.map((p) => p[1]); return { x: Math.min(...xs), y: Math.min(...ys), x2: Math.max(...xs), y2: Math.max(...ys) }; };
const corners = (b) => [[b.x, b.y], [b.x2, b.y], [b.x2, b.y2], [b.x, b.y2]];
/** The words a file gives for groups of letters it draws in its own way (/ActualText), one entry for each marked part, in the order they come. Joined Indian letters need it. */
function given(src) {
  if (!src.includes("/ActualText")) return null; const res = []; let i = 0, act = null, depth = 0;
  const hexed = (h) => { h = h.replace(/[^0-9a-f]/gi, ""); if (h.length % 2) h += "0"; return (h.match(/../g) || []).map((x) => parseInt(x, 16)); }, text = (b) => { if (b[0] === 0xfe && b[1] === 0xff) { let s = ""; for (let k = 2; k + 1 < b.length; k += 2) s += String.fromCharCode((b[k] << 8) | b[k + 1]); return s; } return String.fromCharCode(...b); };
  const ESC = { n: 10, r: 13, t: 9, b: 8, f: 12 }, word = /[^\s()<>[\]{}/%]+/y, name = /\/[^\s()<>[\]{}/%]*/y; let key = "";
  while (i < src.length) {
    const c = src[i]; let v = null;
    if (c === "(") { let d = 1; v = []; for (i++; i < src.length && d; i++) { const x = src[i]; if (x === "\\") { const o = src.slice(i + 1, i + 4).match(/^[0-7]{1,3}/); if (o) { v.push(parseInt(o[0], 8) & 255); i += o[0].length; } else { i++; if (src[i] !== "\n" && src[i] !== "\r") v.push(ESC[src[i]] ?? src.charCodeAt(i)); } } else { if (x === "(") d++; else if (x === ")" && !--d) break; v.push(x.charCodeAt(0)); } } i++; }
    else if (c === "<" && src[i + 1] === "<") { i += 2; continue; }
    else if (c === "<") { const e = src.indexOf(">", i); if (e < 0) break; v = hexed(src.slice(i, e)); i = e + 1; }
    else if (c === "/") { name.lastIndex = i; const m = name.exec(src)[0]; i += m.length; key = m; continue; }
    else if (c === "%") { const e = src.slice(i).search(/[\r\n]/); if (e < 0) break; i += e; continue; }
    else { word.lastIndex = i; const m = word.exec(src); if (!m) { i++; continue; } i += m[0].length; if (m[0] === "BDC" || m[0] === "BMC") { res.push(act); act = null; } else if (m[0] === "ID") { const e = src.slice(i).search(/\sEI\s/); if (e < 0) break; i += e + 4; } key = ""; continue; }
    if (key === "/ActualText") act = text(v); key = "";
  }
  return res;
}
/** {g: letters in the order they are drawn, paths, pics}. own: the shape sits in the frames our own page editor writes. */
export async function letters(pg, words) {
  const { OPS: O } = await L.js(), ol = await pg.getOperatorList({ annotationMode: 0 }), g = [], paths = [], pics = [], st = [];
  let c = { m: ONE, tm: ONE, x: 0, lx: 0, ly: 0, lead: 0, cs: 0, ws: 0, hs: 1, rise: 0, size: 1, fm: 0.001, fill: "#000000", stroke: "#000000", a: 1, A: 1, bm: "", lw: 1, tf: [] }, prev = -1, block = 0, part = 0, form = 0; const parts = [], keep = [];
  const push = () => st.push({ ...c }), pop = () => { if (st.length) c = st.pop(); }, move = (x, y) => { c.x = c.lx += x; c.ly += y; };
  const show = (gl) => {
    const m = mul(c.m, c.tm), z = c.size, up = [m[2] * z, m[3] * z], sz = Math.hypot(...up) || 1, adv = Math.hypot(m[0], m[1]) || 1, dir = [m[0] / adv, m[1] / adv], typed = c.tf.length > 1 && square(c.tf.at(-1)) && right(c.tf.at(-2)) && z > 0 && [0.947, 0.937, 0.866].some((k) => { const r = (-c.tm[5] / z - k) / 1.2; return r > -0.01 && near(r, Math.round(r), 0.01); }) ? c.block : 0; // the line places our own page editor uses
    for (const q of gl || []) {
      if (typeof q === "number") { c.x -= (q * z * c.hs) / 1000; continue; } if (!q) continue;
      const w = q.width * z * c.fm * c.hs, [x, y] = at(m, c.x, c.ly + c.rise), wide = w * adv * Math.sign(z || 1);
      if (q.unicode) g.push({ c: q.unicode.replace(/[\uFB00-\uFB06\uFB1D-\uFDFF\uFE70-\uFEFE]/g, (k) => k.normalize("NFKC")), x, y, w: wide, d: dir, up, size: sz, i: g.length, n: paths.length, typed });
      c.x += w + ((q.isSpace ? c.ws : 0) + c.cs) * c.hs;
    }
  };
  for (let i = 0; i < ol.fnArray.length; i++) {
    const fn = ol.fnArray[i], a = ol.argsArray[i];
    switch (fn) {
      case O.save: case O.beginGroup: push(); break;
      case O.restore: case O.endGroup: case O.paintFormXObjectEnd: if (fn === O.paintFormXObjectEnd) form--; pop(); break;
      case O.beginMarkedContent: case O.beginMarkedContentProps: parts.push({ t: form ? null : words?.[part++], n: g.length }); break;
      case O.endMarkedContent: { const q = parts.pop(), l = q?.t != null ? g.splice(q.n) : []; if (!l.length) break; const f = l[0], z = l.at(-1), end = l.reduce((s, k) => Math.max(s, (k.x - f.x) * f.d[0] + (k.y - f.y) * f.d[1] + k.w), 0); let t = q.t; if (/[\u0900-\u0DFF]/.test(t)) { t = String.fromCodePoint(0xf0000 + keep.length); keep.push(q.t); } g.push({ ...f, c: t, w: Math.min(end, l.reduce((s, k) => s + k.w, 0) * 1.5) || z.w, i: q.n }); break; }
      case O.paintFormXObjectBegin: form++; push(); if (a[0]) c.m = mul(c.m, a[0]); break;
      case O.transform: c.m = mul(c.m, a); if (prev === O.save) { c.tf = [...c.tf, a]; c.block = ++block; } break;
      case O.setGState: for (const [k, v] of a[0]) { if (k === "ca") c.a = v; else if (k === "CA") c.A = v; else if (k === "BM") c.bm = String(v); else if (k === "LW") c.lw = v; else if (k === "Font") c.size = v[1]; } break;
      case O.setFillRGBColor: c.fill = a[0]; break;
      case O.setStrokeRGBColor: c.stroke = a[0]; break;
      case O.setFillColorN: c.fill = ""; break;
      case O.setLineWidth: c.lw = a[0]; break;
      case O.beginText: c.tm = ONE; c.x = c.lx = c.ly = 0; break;
      case O.setTextMatrix: c.tm = a[0].length ? a[0] : a; c.x = c.lx = c.ly = 0; break;
      case O.moveText: move(a[0], a[1]); break;
      case O.setLeadingMoveText: c.lead = a[1]; move(a[0], a[1]); break;
      case O.setLeading: c.lead = -a[0]; break;
      case O.nextLine: move(0, c.lead); break;
      case O.setFont: c.size = a[1]; c.fm = 0.001; try { c.fm = pg.commonObjs.get(a[0]).fontMatrix?.[0] || 0.001; } catch { /* not there: the usual scale */ } break;
      case O.setCharSpacing: c.cs = a[0]; break;
      case O.setWordSpacing: c.ws = a[0]; break;
      case O.setHScale: c.hs = a[0] / 100; break;
      case O.setTextRise: c.rise = a[0]; break;
      case O.showText: case O.showSpacedText: show(a[0]); break;
      case O.nextLineShowText: move(0, c.lead); show(a[0]); break;
      case O.nextLineSetSpacingShowText: c.ws = a[0]; c.cs = a[1]; move(0, c.lead); show(a[2]); break;
      case O.paintImageXObject: case O.paintInlineImageXObject: case O.paintImageMaskXObject: pics.push(boxOf([at(c.m, 0, 0), at(c.m, 1, 0), at(c.m, 0, 1), at(c.m, 1, 1)])); break;
      case O.constructPath: {
        const [op, [d]] = a; if (!d || op === O.endPath) break;
        const line = op === O.stroke || op === O.closeStroke, fill = op === O.fill || op === O.eoFill, subs = []; let cur = null, bent = false;
        for (let j = 0; j < d.length;) { const k = d[j++]; if (k === 0) { subs.push((cur = [[d[j], d[j + 1]]])); j += 2; } else if (k === 1) { cur?.push([d[j], d[j + 1]]); j += 2; } else if (k === 2) { bent = true; cur?.push([d[j], d[j + 1]], [d[j + 2], d[j + 3]], [d[j + 4], d[j + 5]]); j += 6; } else if (k === 3) { bent = true; cur?.push([d[j], d[j + 1]], [d[j + 2], d[j + 3]]); j += 4; } }
        const last = c.tf.at(-1), own = c.tf.length > 2 && !!last && last[0] > 0 && last[3] < 0 && !last[1] && !last[2] && !last[4] && !last[5] && square(c.tf.at(-2)) && right(c.tf.at(-3));
        const k = Math.sqrt(Math.abs(c.m[0] * c.m[3] - c.m[1] * c.m[2]));
        paths.push({ line, fill, bent, own, sym: own && c.lw === 13, col: line ? c.stroke : c.fill, a: line ? c.A : c.a, bm: c.bm, lw: c.lw * k, n: g.length, quads: subs.filter((s) => s.length > 1).map((s) => corners(boxOf(s)).map((p) => at(c.m, ...p))) }); break;
      }
    }
    prev = fn;
  }
  return { g, paths, pics, keep };
}

/* ---------- From an area to its words ---------- */
/** The corners in order around the middle, however the reader app wrote them down. */
const ring = (ps) => { const x = ps.reduce((s, p) => s + p[0], 0) / ps.length, y = ps.reduce((s, p) => s + p[1], 0) / ps.length; return ps.slice().sort((a, b) => Math.atan2(a[1] - y, a[0] - x) - Math.atan2(b[1] - y, b[0] - x)); };
const inside = (ps, [x, y]) => { let on = false; for (let i = 0, j = ps.length - 1; i < ps.length; j = i++) { const [a, b] = ps[i], [c, d] = ps[j]; if (b > y !== d > y && x < ((c - a) * (y - b)) / (d - b) + a) on = !on; } return on; };
const point = (q, f, h = 0.3) => [q.x + q.d[0] * q.w * f + q.up[0] * h, q.y + q.d[1] * q.w * f + q.up[1] * h], blank = (q) => !q.c.trim(), letter = (q) => !!q && /[\p{L}\p{M}\p{N}\u{F0000}-\u{FFFFD}]/u.test(q.c);
/** Do these two letters stand side by side in one word? */
const touch = (a, b) => { if (!a || !b || blank(a) || blank(b)) return false; const [x, y] = point(a, 1, 0), dx = b.x - x, dy = b.y - y; return Math.hypot(dx, dy) < Math.max(a.size, b.size) * 0.16; };
/** Letters whose middle lies in one of the areas. A last letter that is only half covered still belongs, a stray letter of the next word does not. */
export function pick(page, quads) {
  const G = page.g, got = new Set();
  for (const q of quads.map(ring)) {
    const b = boxOf(q), mine = [];
    for (const k of G) if (k.x > b.x - 60 && k.x < b.x2 + 60 && k.y > b.y - 60 && k.y < b.y2 + 60 && inside(q, point(k, 0.5))) mine.push(k);
    for (const k of mine) got.add(k);
    for (const k of mine) for (const s of [-1, 1]) { const o = G[k.i + s]; if (o && !got.has(o) && letter(o) && letter(k) && (s > 0 ? touch(k, o) : touch(o, k)) && inside(q, point(o, s > 0 ? 0.3 : 0.7))) got.add(o); }
    for (const k of mine) if (letter(k)) for (const s of [-1, 1]) {
      const word = G[k.i + s], gap = G[k.i - s]; // one letter at the edge of the mark, its word outside it
      if (letter(word) && !got.has(word) && (s > 0 ? touch(k, word) : touch(word, k)) && !(s > 0 ? touch(gap, k) : touch(k, gap)) && mine.length > 1 && !inside(q, point(k, s > 0 ? 0.85 : 0.15))) got.delete(k);
    }
  }
  return [...got].filter((k) => k.w > 0 || !blank(k)).sort((a, b) => a.i - b.i);
}
const RTL = /[\u0590-\u08FF]/;
/** Letters -> lines of text in reading order: [{s, first, last}]. */
export function linesOf(gs) {
  if (!gs.length) return [];
  const turn = {}; for (const k of gs) if (!blank(k)) { const a = Math.round(Math.atan2(k.d[1], k.d[0]) * 57.3 / 3); turn[a] = (turn[a] || 0) + 1; }
  const a = (+(Object.entries(turn).sort((x, y) => y[1] - x[1])[0]?.[0] || 0) * 3) / 57.3, cs = Math.cos(a), sn = Math.sin(a), f = gs.find((k) => !blank(k)) || gs[0], flip = -sn * f.up[0] + cs * f.up[1] < 0 ? -1 : 1;
  const P = gs.map((k) => ({ k, u: k.x * cs + k.y * sn, v: (-k.x * sn + k.y * cs) * flip, w: k.w }));
  // Runs of letters that follow each other on one line, then runs on the same line put side by side.
  const runs = []; let r = null;
  for (const p of P) {
    const l = r?.at(-1); if (l && p.k.i - l.k.i < 3 && Math.abs(p.v - l.v) < Math.max(p.k.size, l.k.size) * 0.45 && p.u > l.u - l.k.size * 0.9 && p.u - l.u - l.w < p.k.size * 1.6) r.push(p); else runs.push((r = [p]));
  }
  const lines = [];
  for (const q of runs.filter((x) => x.some((p) => !blank(p.k)))) {
    const o = { ps: [q], v: q[0].v, size: Math.max(...q.map((p) => p.k.size)), a: Math.min(...q.map((p) => p.u)), b: Math.max(...q.map((p) => p.u + p.w)), i: q[0].k.i };
    const big = q.find((p) => p.k.size === o.size); o.v = big.v;
    const m = lines.find((l) => Math.abs(l.v - o.v) < Math.max(l.size, o.size) * 0.45 && o.a < l.b + l.size * 1.6 && o.b > l.a - l.size * 1.6);
    if (m) { m.ps.push(q); m.a = Math.min(m.a, o.a); m.b = Math.max(m.b, o.b); if (o.size > m.size) { m.size = o.size; m.v = o.v; } m.i = Math.min(m.i, o.i); } else lines.push(o);
  }
  // The order they were drawn in is the reading order, unless a later line sits above an earlier one in the same column.
  const share = (p, q) => Math.min(p.b, q.b) - Math.max(p.a, q.a) > 0.3 * Math.min(p.b - p.a, q.b - q.a);
  if (lines.some((p, i) => lines.slice(i + 1).some((q) => share(p, q) && q.v > p.v + p.size * 0.5))) {
    const cols = []; for (const l of [...lines].sort((p, q) => p.a - q.a)) { const c = cols.find((k) => l.a < k.b - l.size); if (c) { c.l.push(l); c.b = Math.max(c.b, l.b); } else cols.push({ b: l.b, l: [l] }); }
    lines.splice(0, lines.length, ...cols.flatMap((c) => c.l.sort((p, q) => q.v - p.v)));
  }
  return lines.map((l) => {
    const rtl = l.ps.flat().filter((p) => RTL.test(p.k.c)).length > l.ps.flat().length * 0.4;
    const seen = []; l.ps = l.ps.filter((q) => { const t = q.map((p) => p.k.c).join(""), two = seen.some((o) => o.t === t && Math.abs(o.u - q[0].u) < 2); seen.push({ t, u: q[0].u }); return !two; }); // drawn twice to look bold
    let ps = l.ps.sort((p, q) => p[0].u - q[0].u).flat(); if (rtl) ps = ps.slice().sort((p, q) => p.u - q.u);
    const gaps = ps.slice(1).map((p, i) => (blank(p.k) || blank(ps[i].k) ? null : p.u - ps[i].u - ps[i].w)).filter((x) => x != null).sort((x, y) => x - y), base = Math.max(0, gaps.length < 2 ? 0 : gaps.length < 6 ? gaps[0] : gaps[(gaps.length - 1) >> 1]);
    let s = ""; const parts = [];
    ps.forEach((p, i) => { const o = ps[i - 1]; if (o && !blank(p.k) && !blank(o.k) && p.u - o.u - o.w > (base > l.size * 0.08 ? base * 1.5 : 0) + l.size * 0.17) parts.push(" "); parts.push(p.k.c); });
    if (rtl) { parts.reverse(); s = parts.join("").replace(/[0-9A-Za-z][0-9A-Za-z.,:/-]*[0-9A-Za-z]/g, (x) => [...x].reverse().join("")); } else s = parts.join("");
    return { s: s.replace(/[\u0000-\u001F\u007F-\u009F\uFFFD]/g, "").replace(/\s+/g, " ").trim(), first: ps[0].k, last: ps.at(-1).k };
  }).filter((l) => l.s);
}
/** Lines -> one string. A word cut at the end of a line is joined again, but not one the page always writes with a hyphen. */
export function joined(ls, page = "") {
  let t = "";
  for (const s of ls) {
    if (!t) { t = s; continue; }
    const m = t.match(/([\p{L}\p{M}]+)[-\u2010\u00AD]$/u), n = s.match(/^\p{Ll}[\p{L}\p{M}]*/u);
    if (m && n) t = (page.includes(m[1] + "-" + n[0]) && !page.includes(m[1] + n[0]) ? t : t.replace(/.$/u, "")) + s; else t += (/[-\u2013\u2014/]$/.test(t) && !/\s[-\u2013\u2014/]$/.test(t) ? "" : " ") + s;
  }
  return t.replace(/\u00AD/g, "").replace(/\s+/g, " ").trim();
}
/** Indian vowel signs that a PDF stores in the order they are drawn go back after their letter. core.js knows how, for the lines of a page. */
async function mended(texts, all) {
  if (![...texts, ...all].some((s) => /[\u0900-\u0BFF]/.test(s))) return texts;
  const list = [...all, ...texts].map((s) => s || " "), page = { getViewport: () => ({ transform: ONE, width: 1e9, height: 1e9 }), getTextContent: async () => ({ styles: {}, items: list.map((str, i) => ({ str, transform: [10, 0, 0, 10, 0, i * 40], width: 100, height: 10, fontName: "f" })) }) };
  const r = (await items(page)).items; return r.length === list.length ? r.slice(all.length).map((x) => x.s.trim()) : texts;
}

/* ---------- Colours ---------- */
const hex = (c) => "#" + c.map((v) => Math.round(Math.min(1, Math.max(0, v)) * 255).toString(16).padStart(2, "0")).join(""), rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
const colour = (n) => (n.length === 1 ? hex([n[0], n[0], n[0]]) : n.length === 3 ? hex(n) : n.length === 4 ? hex([0, 1, 2].map((i) => (1 - n[i]) * (1 - n[3]))) : "");
const hsl = (h) => { const [r, g, b] = rgb(h), a = Math.max(r, g, b), z = Math.min(r, g, b), d = a - z, l = (a + z) / 2; return [d ? (60 * (a === r ? (g - b) / d + 6 : a === g ? (b - r) / d + 2 : (r - g) / d + 4)) % 360 : 0, d ? d / (1 - Math.abs(2 * l - 1)) : 0, l, d]; };
/** A colour in one plain word. */
export function colourName(h) {
  if (!h) return "No colour"; const [a, , l, d] = hsl(h);
  if (d < 0.09) return l > 0.9 ? "White" : l < 0.25 ? "Black" : "Grey";
  if (a < 14 || a >= 345) return l > 0.72 ? "Pink" : "Red"; if (a < 42) return l < 0.36 ? "Brown" : l > 0.85 && a < 25 ? "Pink" : "Orange"; if (a < 70) return "Yellow"; if (a < 163) return "Green"; if (a < 200) return "Sky blue"; if (a < 250) return "Blue"; if (a < 288) return "Purple"; return l < 0.36 ? "Purple" : "Pink";
}
const lab = (h) => { const f = (t) => (t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116), [r, g, b] = rgb(h).map((v) => (v > 0.04045 ? ((v + 0.055) / 1.055) ** 2.4 : v / 12.92)), x = f((0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.9505), y = f(0.2126 * r + 0.7152 * g + 0.0722 * b), z = f((0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.089); return [116 * y - 16, 500 * (x - y), 200 * (y - z)]; };
/** Colours used -> {colour: name}. Shades that look alike get one name, the one used most. Two clearly different greens stay two. */
export function colourNames(list) {
  const n = {}; for (const c of list) n[c] = (n[c] || 0) + 1;
  const all = Object.keys(n).filter(Boolean).sort((a, b) => n[b] - n[a]), sets = [];
  for (const c of all) { const v = lab(c), s = sets.find((k) => Math.hypot(...k.v.map((x, i) => x - v[i])) < 16); if (s) s.of.push(c); else sets.push({ v, of: [c], name: colourName(c) }); }
  const res = { "": "No colour" }, by = {}; for (const s of sets) (by[s.name] ||= []).push(s);
  for (const [name, ss] of Object.entries(by)) { const ls = ss.map((s) => s.v[0]), a = Math.min(...ls), b = Math.max(...ls); for (const s of ss) for (const c of s.of) res[c] = b - a > 28 && !/Black|White|Grey|colour/.test(name) ? `${s.v[0] > (a + b) / 2 ? "Light" : "Dark"} ${name.toLowerCase()}` : name; }
  return res;
}

/* ---------- The mark list of a file ---------- */
const KIND = { Highlight: "hl", Underline: "ul", Squiggly: "sq", StrikeOut: "st", Text: "note", Caret: "note", FreeText: "text", Square: "area", Circle: "area", Polygon: "area", PolyLine: "area", Line: "area", Ink: "ink", Stamp: "area" };
/** Every mark of every page, as plain data. */
export async function listed(bytes) {
  const P = await L.lib(), doc = await openLib(bytes), N = (k) => P.PDFName.of(k), num = (v) => (v instanceof P.PDFNumber ? v.asNumber() : NaN), str = (v) => { try { return v?.decodeText ? v.decodeText() : ""; } catch { return ""; } };
  const nums = (v) => (v instanceof P.PDFArray ? Array.from({ length: v.size() }, (_, i) => num(v.lookup(i))) : []), get = (d, k) => { try { return d.lookup(N(k)); } catch { return undefined; } };
  const textOf = (v) => (v instanceof P.PDFStream ? "" : str(v)), rich = (v) => { const s = textOf(v); return s ? (new DOMParser().parseFromString(s.replace(/<\/(p|div)>|<br\s*\/?>/gi, "$&\n"), "text/html").body.textContent || "").trim() : ""; };
  const body = (d) => { const s = textOf(get(d, "Contents")).trim() || rich(get(d, "RC")); return s.replace(/\r\n?/g, "\n").replace(/[\u0000-\u0008\u000B-\u001F]/g, "").trim(); };
  /** Colour written only in the drawing of the mark. */
  const drawnIn = (d) => { try { let s = get(get(d, "AP"), "N"); if (s instanceof P.PDFDict) s = s.lookup(s.keys()[0]); const t = new TextDecoder("latin1").decode(P.decodePDFRawStream(s).decode()).match(/((?:[\d.]+\s+){1,4})(rg|RG|g|G|k|K)\b/); return t ? colour(t[1].trim().split(/\s+/).map(Number)) : ""; } catch { return ""; } };
  const pages = doc.getPages().map((page) => {
    const list = []; let arr; try { arr = page.node.Annots(); } catch { return list; } if (!arr) return list;
    const seen = new Map();
    for (let i = 0; i < arr.size(); i++) {
      const ref = arr.get(i), d = ref instanceof P.PDFRef ? doc.context.lookup(ref) : ref; if (!(d instanceof P.PDFDict)) continue; const key = ref instanceof P.PDFRef ? ref.tag : "d" + i; if (seen.has(key)) continue;
      const sub = get(d, "Subtype"), type = sub instanceof P.PDFName ? sub.asString().slice(1) : "", F = num(get(d, "F")) || 0, irt = d.get(N("IRT")), rt = get(d, "RT"), rect = nums(get(d, "Rect"));
      const q = nums(get(d, "QuadPoints")), quads = []; for (let k = 0; k + 7 < q.length; k += 8) { const p = [0, 2, 4, 6].map((j) => [q[k + j], q[k + j + 1]]); if (p.flat().every(Number.isFinite)) quads.push(p); }
      const pop = get(d, "Popup"), C = nums(get(d, "C")).filter(Number.isFinite), ink = type === "Ink" ? get(d, "InkList") : null, bs = get(d, "BS");
      const o = { key, type, kind: KIND[type], hidden: !!(F & 2) || !!(F & 32), rect: [Math.min(rect[0], rect[2]), Math.min(rect[1], rect[3]), Math.max(rect[0], rect[2]), Math.max(rect[1], rect[3])], quads, col: colour(C), text: body(d) || (pop instanceof P.PDFDict ? body(pop) : ""), who: textOf(get(d, "T")).trim(), to: irt instanceof P.PDFRef ? irt.tag : "", group: rt instanceof P.PDFName && rt.asString() === "/Group", state: !!get(d, "State"), op: num(get(d, "CA")), when: textOf(get(d, "CreationDate")) || textOf(get(d, "M")) };
      if (ink instanceof P.PDFArray) { o.ink = Array.from({ length: ink.size() }, (_, k) => nums(ink.lookup(k))); o.lw = bs instanceof P.PDFDict ? num(get(bs, "W")) || 1 : nums(get(d, "Border"))[2] || 1; }
      if (!o.col && o.kind && type !== "Text") o.col = drawnIn(d);
      if (type === "FreeText") { const m = textOf(get(d, "DA")).match(/((?:[\d.]+\s+){1,4})(rg|g|k)\b/); if (!o.col && m) o.col = colour(m[1].trim().split(/\s+/).map(Number)); }
      seen.set(key, o); list.push(o);
    }
    return list;
  });
  const src = (i) => { try { const c = doc.getPages()[i].node.Contents(), l = c instanceof P.PDFArray ? Array.from({ length: c.size() }, (_, k) => c.lookup(k)) : [c]; return given(l.map((s) => new TextDecoder("latin1").decode(s instanceof P.PDFRawStream ? P.decodePDFRawStream(s).decode() : s.getContents())).join("\n")); } catch { return null; } };
  let made = ""; try { made = doc.getProducer() || ""; } catch { /* no details */ }
  return { pages, src, ours: /PDFBachat/.test(made) };
}

/* ---------- Marks of one page ---------- */
const flatW = (s) => s.toLowerCase().replace(/[^\p{L}\p{N}]/gu, ""), grown = (b, n) => ({ x: b.x - n, y: b.y - n, x2: b.x2 + n, y2: b.y2 + n }), meets = (a, b) => a.x < b.x2 && a.x2 > b.x && a.y < b.y2 && a.y2 > b.y, area = (b) => Math.max(0, b.x2 - b.x) * Math.max(0, b.y2 - b.y);
/** Marks that are part of the page: see-through bands, the lines and shapes of our own editor, and solid bands that hug the words (soft: only likely). */
function printed(page, ours) {
  const res = [], G = page.g; if (!G.length && !page.paths.length) return res;
  const em = (gs) => gs.reduce((s, k) => s + k.size, 0) / gs.length;
  for (const p of page.paths) {
    if (!p.quads.length || !p.col) continue; const [, , l, d] = hsl(p.col), clear = p.a < 0.95 || /multiply|darken/i.test(p.bm);
    if (p.fill && (clear || !p.own) && d > 0.12 && !(p.own && !clear)) {
      if (!clear && (l < 0.45 || p.quads.length > 40)) continue;
      const bs = p.quads.filter((q) => { const b = boxOf(q); return Math.min(b.x2 - b.x, b.y2 - b.y) > 4; }), gs = bs.length ? pick(page, bs) : [];
      if (!gs.some(letter)) { if (p.own && clear && bs.length && ours) res.push({ kind: "hl", col: p.col, quads: bs, gs: [], flat: true }); continue; }
      const z = em(gs), ok = bs.every((q) => { const s = [Math.hypot(q[0][0] - q[1][0], q[0][1] - q[1][1]), Math.hypot(q[1][0] - q[2][0], q[1][1] - q[2][1])]; return Math.min(...s) > z * 0.4 && Math.min(...s) < z * 2.7; });
      if (!ok) continue;
      if (!clear) { // painted under the words, with no margin around them
        const u = gs.filter((k) => !blank(k)), f = u.map((k) => ({ a: k.x * k.d[0] + k.y * k.d[1], w: k.w })), A = Math.min(...f.map((x) => x.a)), B = Math.max(...f.map((x) => x.a + x.w)), e = bs.flat().map((q) => q[0] * u[0].d[0] + q[1] * u[0].d[1]);
        if (gs[0].i < p.n || A - Math.min(...e) > z * 0.3 || Math.max(...e) - B > z * 0.5 || bs.some((q) => { const b = boxOf(q); return Math.min(b.x2 - b.x, b.y2 - b.y) > z * 1.75; })) continue;
      }
      res.push({ kind: "hl", col: p.col, quads: bs, gs, flat: true, soft: !clear });
    } else if (ours && p.own && p.fill && !p.bent) {
      // Underline and strike-out lines: look for the words just above the line, or across it.
      const ks = []; let n = 0; for (const q of p.quads) { const b = boxOf(q); if (Math.min(b.x2 - b.x, b.y2 - b.y) > 3) { n = -99; break; } n++; const m = [(b.x + b.x2) / 2, (b.y + b.y2) / 2], long = b.x2 - b.x > b.y2 - b.y ? [b.x2 - b.x, 0] : [0, b.y2 - b.y], len = Math.hypot(...long); let best = null;
        for (const k of G) if (letter(k)) { const c = [(k.x + (k.d[0] * k.w) / 2 - m[0]), (k.y + (k.d[1] * k.w) / 2 - m[1])], al = Math.abs(c[0] * k.d[0] + c[1] * k.d[1]), h = -(c[0] * k.up[0] + c[1] * k.up[1]) / (k.size * k.size); if (al < len / 2 && h > -0.45 && h < 0.5 && (!best || Math.abs(h) < Math.abs(best.h))) best = { h, k }; }
        if (best) { const u = best.k.up.map((v) => v * (0.3 - best.h)); ks.push({ h: best.h, q: [[b.x, b.y], [b.x2, b.y2]].flatMap(([x, y]) => [[x + u[0] - best.k.up[0] * 0.2, y + u[1] - best.k.up[1] * 0.2], [x + u[0] + best.k.up[0] * 0.2, y + u[1] + best.k.up[1] * 0.2]]) }); } }
      if (n > 0 && ks.length) { const gs = pick(page, ks.map((x) => x.q)); if (gs.some(letter)) res.push({ kind: ks[0].h > 0.08 ? "st" : "ul", col: p.col, quads: ks.map((x) => x.q), gs, flat: true }); }
    } else if (ours && p.own && p.line && !p.sym) res.push({ kind: "ink", col: p.col, quads: [corners(grown(boxOf(p.quads.flat()), p.lw / 2))], gs: [], flat: true });
  }
  // Text boxes typed with our own editor.
  if (ours) { const by = new Map(); for (const k of G) if (k.typed) (by.get(k.typed) || by.set(k.typed, []).get(k.typed)).push(k); for (const gs of by.values()) if (gs.some(letter)) res.push({ kind: "text", col: "", quads: [corners(boxOf(gs.flatMap((k) => [[k.x, k.y], point(k, 1, 0.8)])))], gs: [], text: linesOf(gs).map((l) => l.s).join("\n"), flat: true }); }
  return res;
}
/** All marks of one page, merged and in reading order. Each: {kind, col, quads, gs, text, notes, flat, soft, sort}. */
export async function marksOf(page, list, ours) {
  const live = list.filter((o) => !o.hidden && o.kind), by = new Map(live.map((o) => [o.key, o])), all = [], made = new Map(), late = [];
  const root = (o) => { const seen = new Set(); while (o.to && by.has(o.to) && !seen.has(o.key)) { seen.add(o.key); o = by.get(o.to); } return o; };
  for (const o of live) {
    if (o.state) continue; if (o.to && root(o) !== o) { late.push(o); continue; }
    const b = o.rect.every(Number.isFinite) ? { x: o.rect[0], y: o.rect[1], x2: o.rect[2], y2: o.rect[3] } : null, m = { kind: o.kind, col: o.col, notes: [], text: "", gs: [], quads: o.quads.length ? o.quads : b ? [corners(b)] : [] };
    if (!m.quads.length) { if (!o.text) continue; m.kind = "note"; }
    if (/^(hl|ul|sq|st)$/.test(o.kind)) {
      m.gs = pick(page, m.quads); if (!m.gs.some(letter) && page.g.length) { const thin = m.quads.map((q) => { const c = boxOf(q); return c.y2 - c.y < 5 && c.x2 - c.x > 8 ? corners({ ...c, y2: c.y2 + 8 }) : q; }), g2 = pick(page, thin); if (g2.some(letter)) m.gs = g2; }
      if (o.text) m.notes.push({ who: o.who, text: o.text });
    } else if (o.kind === "ink") {
      // A wide stroke along the words is a highlighter; anything else is a drawing.
      const wide = o.lw >= 5 && (o.lw >= 9 || o.op < 0.9), hs = !wide ? [] : o.ink.flatMap((p) => { const r = []; for (let i = 0; i + 3 < p.length; i += 2) { const [x, y, X, Y] = p.slice(i, i + 4), n = Math.hypot(X - x, Y - y) || 1, a = ((Y - y) / n) * o.lw * 0.5, c = ((X - x) / n) * o.lw * 0.5; if ([x, y, X, Y].every(Number.isFinite)) r.push([[x + a, y - c], [x - a, y + c], [X - a, Y + c], [X + a, Y - c]]); } return r; });
      const gs = hs.length ? pick(page, hs) : []; if (gs.filter(letter).length > 1) { m.kind = "hl"; m.gs = gs; } if (o.text) m.notes.push({ who: o.who, text: o.text });
    } else if (o.kind === "area") {
      const c = m.quads.length && boxOf(m.quads.flat()), gs = c && /Square|Circle|Polygon$/.test(o.type) ? pick(page, [corners(c)]) : [], n = gs.filter(letter).length;
      const art = c && (page.pics.some((p) => meets(p, c) && area(p) < area(c) * 40) || page.paths.filter((p) => p.quads.length && meets(boxOf(p.quads.flat()), c)).length > 2);
      if (n > 7 && !art && gs.reduce((s, k) => s + k.w * k.size, 0) > area(c) * 0.3) m.gs = gs; if (o.text) m.notes.push({ who: o.who, text: o.text });
    } else { if (!o.text) { if (o.type !== "FreeText") continue; m.kind = "area"; } m.text = o.text; m.who = o.who; if (o.type === "Caret") m.text = "Put in: " + o.text; }
    m.via = o.kind; made.set(o.key, m); all.push(m);
  }
  for (const o of late) { const m = made.get(root(o).key); if (!m || !o.text) continue; const r = { who: o.who, text: o.group ? (o.type === "Caret" ? "Put in: " : "") + o.text : o.text, reply: !o.group }; if (!m.notes.some((n) => n.text === r.text && n.who === r.who)) m.notes.push(r); }
  // A mark can be both in the list and in the drawing, such as after a partial flatten.
  const share = (a, b) => { const s = new Set(b.gs); return a.gs.filter((k) => s.has(k)).length; };
  for (const p of printed(page, ours)) if (!all.some((m) => !m.flat && m.gs.length && share(p, m) > p.gs.length * 0.5)) all.push(p);
  // The same place marked twice.
  const LINE = /hl|ul|sq|st/; let res = [];
  for (const m of all) {
    m.notes ||= []; m.text ||= ""; const same = res.find((o) => {
      if (LINE.test(m.kind) && LINE.test(o.kind) && m.gs.length && o.gs.length) { const n = share(m, o), a = m.gs.filter((k) => !blank(k)).length, b = o.gs.filter((k) => !blank(k)).length; if (!n) return false; return n >= Math.max(a, b) * 0.9 || (o.kind === m.kind && (n >= Math.min(a, b) * 0.9 || (o.col === m.col || colourName(o.col) === colourName(m.col)))); }
      if (m.gs.length || o.gs.length || m.kind !== o.kind || m.text !== (o.text || "") || !m.quads.length || !o.quads.length) return false;
      const a = boxOf(m.quads.flat()), b = boxOf(o.quads.flat()); return meets(a, b) && area({ x: Math.max(a.x, b.x), y: Math.max(a.y, b.y), x2: Math.min(a.x2, b.x2), y2: Math.min(a.y2, b.y2) }) > 0.85 * Math.max(area(a), area(b));
    });
    if (!same) { res.push(m); continue; }
    if (same.kind !== m.kind) (same.also ||= []).push(m.kind); if (same.kind !== "hl" && m.kind === "hl") { same.also = [...new Set([...(same.also || []).filter((k) => k !== "hl"), same.kind])]; same.kind = "hl"; same.col = m.col; }
    same.gs = [...new Set([...same.gs, ...m.gs])].sort((a, b) => a.i - b.i); if (m.gs.length) same.quads = [...same.quads, ...m.quads];
    for (const n of m.notes) if (!same.notes.some((x) => x.text === n.text)) same.notes.push(n);
  }
  // Pen strokes close together are one drawing.
  for (let i = 0; i < res.length; i++) if (res[i].kind === "ink") for (let j = i + 1; j < res.length; j++) if (res[j].kind === "ink" && meets(grown(boxOf(res[i].quads.flat()), 9), grown(boxOf(res[j].quads.flat()), 9))) { const [o] = res.splice(j, 1); res[i].quads.push(...o.quads); res[i].notes.push(...o.notes); j = i; }
  // Words, notes and places.
  const lines = linesOf(page.g), whole = lines.map((l) => l.s).join(" "); page.lines = lines;
  for (const m of res) if (m.gs.length) m.ls = linesOf(m.gs).map((l) => l.s);
  const ws = res.filter((m) => m.ls?.length), fixed = await mended(ws.map((m) => joined(m.ls, whole)), lines.map((l) => l.s)); ws.forEach((m, i) => { m.text = fixed[i].replace(/[\u{F0000}-\u{FFFFD}]/gu, (c) => page.keep[c.codePointAt(0) - 0xf0000] ?? ""); if (m.gs.some((k) => /[\u0000-\u001F\uFFFD]/.test(k.c))) { m.odd = m.text; m.text = ""; } }); // letters without a meaning: a picture of them is honest, half a word is not
  for (const m of res) { const t = m.gs.length ? flatW(m.text) : ""; if (t) m.notes = m.notes.filter((n) => n.reply || !(flatW(n.text) === t || (flatW(n.text).length > 24 && (t.startsWith(flatW(n.text)) || t.includes(flatW(n.text)))))); m.pic = !m.text && m.quads.length > 0; }
  res = res.filter((m) => m.text || m.pic || m.notes.length);
  for (const m of res) {
    const f = m.gs.find((k) => !blank(k)); if (f) { m.sort = f.i; m.end = m.gs.filter((k) => !blank(k)).at(-1).i; continue; }
    if (!m.quads.length) { m.sort = 1e9; continue; } const b = boxOf(m.quads.flat()), x = b.x, y = b.y2; let d = 1e9; m.sort = 0; for (const k of page.g) if (letter(k)) { const q = Math.hypot((k.x - x) * 0.15, k.y - y) + (k.x > b.x2 ? 40 : 0); if (q < d) { d = q; m.sort = k.i - 0.5; } } if (!page.g.length) m.sort = -y;
  }
  res.sort((a, b) => a.sort - b.sort);
  return joinRuns(res, page, whole);
}
const same = (a, b) => a.kind === b.kind && a.kind !== "ink" && !!a.gs.length && !!b.gs.length && !a.soft === !b.soft && (a.col === b.col || colourName(a.col) === colourName(b.col)), goesOn = (a, b) => !/[.!?:;\u0964\u0965]["'\u201D\u2019)\]]?$/.test(a.text) && !/^[\u2022\u25CF\u25AA*-]\s/.test(b.text);
/** One mark a line, as some readers save them: put together when the words run on to the next line. */
function joinRuns(ms, page, whole) {
  const res = []; for (const m of ms) {
    const o = res.at(-1), k = o && same(o, m) && goesOn(o, m) && page.g.slice(o.end + 1, m.sort).every(blank) && !m.notes.length, a = k && page.g[o.end], b = k && page.g[m.sort], down = k && ((b.x - a.x) * a.up[0] + (b.y - a.y) * a.up[1]) / (a.size * a.size);
    if (k && down < -0.6 && down > -3) { o.gs.push(...m.gs); o.quads = [...o.quads, ...m.quads]; o.text = joined([o.text, m.text], whole); o.end = m.end; } else res.push(m);
  } return res;
}
/** Does the last mark of a page run on to the first of the next? Only a footer and a header may stand between them. */
export function runsOver(a, pa, b, pb) {
  if (!a || !b || !same(a, b) || !goesOn(a, b) || !/^\p{Ll}|^[\p{Lo}\d(]/u.test(b.text) || b.notes.length) return false;
  const rows = (gs) => linesOf(gs).length, level = (p, q) => p && q && Math.abs((q.x - p.x) * p.up[0] + (q.y - p.y) * p.up[1]) < p.size * p.size * 0.4, A = pa.g[a.end], B = pb.g[b.sort];
  if (level(A, pa.g.slice(a.end + 1).find((k) => !blank(k))) || level(B, pb.g.slice(0, b.sort).findLast((k) => !blank(k)))) return false; return rows(pa.g.slice(a.end + 1)) <= 2 && rows(pb.g.slice(0, b.sort)) <= 2;
}

/* ---------- A mark without words, as a small picture ---------- */
async function snap(pg, ms) {
  const c = await render(pg, { scale: 2.2, max: 12e6 }), vp = pg.getViewport({ scale: c.scale });
  for (const m of ms) {
    let b = boxOf(m.quads.flat().map((p) => vp.convertToViewportPoint(...p))); const k = c.scale, pad = (v, n) => Math.max(5, (n - v) / 2) * k; b = { x: b.x - pad((b.x2 - b.x) / k, 40), y: b.y - pad((b.y2 - b.y) / k, 18), x2: b.x2 + pad((b.x2 - b.x) / k, 40), y2: b.y2 + pad((b.y2 - b.y) / k, 18) };
    const x = Math.max(0, Math.floor(b.x)), y = Math.max(0, Math.floor(b.y)), w = Math.min(c.width, Math.ceil(b.x2)) - x, h = Math.min(c.height, Math.ceil(b.y2)) - y; if (w < 4 || h < 4) { m.pic = null; continue; }
    const s = el("canvas"); s.width = w; s.height = h; s.getContext("2d").drawImage(c, x, y, w, h, 0, 0, w, h); const png = await toBytes(s); m.pic = { png, w: w / k, h: h / k, url: URL.createObjectURL(new Blob([png], { type: "image/png" })) }; s.width = s.height = 0;
  }
  c.width = c.height = 0;
}

/* ---------- The study sheet ---------- */
const SAID = { hl: "highlight", ul: "underlined", sq: "underlined", st: "crossed out", note: "Note", text: "Typed text", area: "Boxed", ink: "Drawing" };
const where = (m) => (m.n2 != null ? `Pages ${m.n + 1} and ${m.n2 + 1}` : `Page ${m.n + 1}`), noteOf = (n) => (n.reply ? `Reply${n.who ? " from " + n.who : ""}: ` : "Note: ") + n.text;
const label = (m, under) => { const more = [...new Set((m.also || []).map((k) => SAID[k]))].filter((k) => k !== SAID[m.kind]).join(", "); return (/^(hl|ul|sq|st)$/.test(m.kind) ? (under ? (m.kind === "hl" ? "" : SAID[m.kind]) : `${m.name}${m.name === "No colour" ? "," : ""} ${SAID[m.kind]}`) : SAID[m.kind]) + (more ? (under && m.kind === "hl" ? "" : ", ") + more : ""); };
/** Rows -> headings with their rows. */
function plan(ms, docs, byColour, means) {
  if (!byColour) return docs.map((d) => ({ title: docs.length > 1 ? stem(d.name) : "", ms: ms.filter((m) => m.d === d) })).filter((g) => g.ms.length);
  const gs = new Map(); for (const m of ms) (gs.get(m.group) || gs.set(m.group, []).get(m.group)).push(m);
  return [...gs].map(([k, l]) => ({ title: (means[k] || "").trim() || k, sub: (means[k] || "").trim() ? k : "", col: l[0].col, ms: l }));
}
const NICE = `body{font:11pt/1.45 Arial,Helvetica,"Nirmala UI","Noto Sans Devanagari",sans-serif;color:#17191F}h1{font-size:20pt;line-height:1.2;margin:0 0 4px;overflow-wrap:anywhere}h2{font-size:14pt;line-height:1.25;margin:22px 0 8px;break-after:avoid;overflow-wrap:anywhere}h2 span{font-size:10pt;font-weight:400;color:#555B68}.s{font-size:9.5pt;color:#555B68;margin:0 0 16px;overflow-wrap:anywhere}.i{display:grid;grid-template-columns:minmax(0,1fr) 112px;gap:0 16px;border-left:5px solid #C9CDD6;padding:1px 0 1px 12px;margin:0 0 13px;break-inside:avoid}.i p{margin:0;overflow-wrap:anywhere;white-space:pre-line}.i .n{margin-top:4px;font-size:10pt;color:#3D4350}.i .p{font-size:9.5pt;line-height:1.35;color:#555B68;text-align:right;padding-top:2px}.p b{color:#17191F}.p span{display:block}img{max-width:100%}`;
async function pdfOf(title, about, groups, docs, progress) {
  const { htmlToPdf, SIZES } = await import("./html2pdf.js"), url = async (p) => { let s = ""; for (let i = 0; i < p.png.length; i += 32768) s += String.fromCharCode(...p.png.subarray(i, i + 32768)); return "data:image/png;base64," + btoa(s); }; let h = `<h1 dir="auto">${esc(title)}</h1><p class="s">${esc(about)}</p>`;
  for (const g of groups) {
    if (g.title) h += `<h2 dir="auto">${esc(g.title)}${g.sub ? ` <span>${esc(g.sub)}</span>` : ""}</h2>`;
    for (const m of g.ms) h += `<div class="i" style="border-left-color:${m.col || "#C9CDD6"}"><div>${m.pic ? `<img alt="" src="${await url(m.pic)}" style="width:${Math.round(Math.min(m.pic.w * 1.25, 540))}px">` : `<p dir="auto">${m.kind === "st" ? `<s>${esc(m.text)}</s>` : esc(m.text)}</p>`}${m.notes.map((n) => `<p class="n" dir="auto">${esc(noteOf(n))}</p>`).join("")}</div><div class="p"><b>${where(m)}</b>${docs.length > 1 && g.title !== stem(m.d.name) ? `<span>${esc(stem(m.d.name).length > 40 ? [...stem(m.d.name)].slice(0, 38).join("") + "…" : stem(m.d.name))}</span>` : ""}<span>${esc(label(m, g.col != null))}</span></div></div>`;
  }
  return htmlToPdf(h, { size: SIZES.a4, margin: 50, css: NICE, title, footer: "{page} / {pages}", progress });
}
async function wordOf(title, about, groups, docs) {
  const { docxOf } = await import("./office-out.js"), W = 595.28, H = 841.89, X = 56, R = { fam: "sans", size: 11 }, pages = []; let y = 0, bs;
  const start = () => { y = 68; bs = []; pages.push({ w: W, h: H, blocks: bs }); }, put = (runs, sz, gap, o = {}) => { y += gap + sz; bs.push({ type: o.head ? "h" : "p", head: o.head || 0, runs: runs.map((r) => ({ ...R, size: sz, ...r })), size: sz, x: X + (o.in || 0), x2: W - X, y, y2: y, left: X, n: 1, align: "left" }); }, dark = (h) => { const [r, g, b] = rgb(h), k = 0.299 * r + 0.587 * g + 0.114 * b > 0.62 ? 0.75 : 1; return hex([r * k, g * k, b * k]); };
  start(); put([{ s: title, bold: true }], 20, 0, { head: 1 }); put([{ s: about, color: "#555B68" }], 9.5, 6);
  for (const g of groups) {
    if (g.title) { start(); put([{ s: "\u00A0" }], 6, 0); put([{ s: g.title, bold: true }, ...(g.sub ? [{ s: "  " + g.sub, size: 10, color: "#555B68" }] : [])], 14, 8, { head: 2 }); }
    for (const m of g.ms) {
      start(); put([{ s: "\u00A0" }], 5, 0); const tag = label(m, g.col != null), end = [{ s: "   " + where(m), bold: true, size: 9.5, color: "#555B68" }, { s: [docs.length > 1 && g.title !== stem(m.d.name) && stem(m.d.name), tag].filter(Boolean).map((t) => ", " + t).join(""), size: 9.5, color: "#555B68" }], dot = m.col ? [{ s: "\u25A0 ", color: dark(m.col) }] : [];
      if (m.pic) { const k = Math.min(1, (W - 2 * X) / m.pic.w, 420 / m.pic.h); bs.push({ type: "pic", png: m.pic.png, x: X, x2: X + m.pic.w * k, y, y2: (y += m.pic.h * k) }); put([...dot, { ...end[0], s: where(m) }, end[1]], 11, 3); } else put([...dot, { s: m.text }, ...end], 11, 2);
      for (const n of m.notes) put([{ s: noteOf(n), italic: true, color: "#3D4350" }], 10.5, 3, { in: 14 });
    }
  }
  return docxOf(pages, { breaks: false, title });
}

/* ---------- The page ---------- */
const KEEP = "pb-marks", kept = () => { try { return JSON.parse(localStorage.getItem(KEEP)) || {}; } catch { return {}; } };
const mount = (root) => {
  let docs = [], ms = [], job = null, filter = "", cur = null, limit = 150, vs = 0, vd = null, zoom = 1, on = null, auto, lines; const mem = kept(), means = { ...mem.means }, wide = matchMedia("(min-width:900px)"), still = matchMedia("(prefers-reduced-motion:reduce)");
  const found = (n) => `${n.toLocaleString("en-IN")} highlight${n === 1 ? "" : "s"}`, both = (n) => `${n.toLocaleString("en-IN")} ${n === 1 ? "highlight or note" : "highlights and notes"}`;

  /* ---------- 1. Files ---------- */
  const files = el("ol.files"), dz = dropzone({ accept: ".pdf,application/pdf", multi: true, label: "Choose PDFs", onfiles: add });
  function add(fs) {
    const twice = fs.filter((f) => docs.some((d) => d.name === f.name && d.size === f.size)); if (twice.length) toast(`“${twice[0].name}” is already here.`);
    for (const f of fs) if (f.pdf && !twice.includes(f)) docs.push({ ...f, id: uid(), next: 0, marks: [], said: "" });
    if (!docs.length) return busy(false); drop(); look(); pump();
  }
  function remove(d) { docs = docs.filter((x) => x !== d); d.gone = true; for (const m of d.marks) if (m.pic?.url) URL.revokeObjectURL(m.pic.url); d.marks = []; if (job?.d === d) job.off = true; if (cur?.d === d) unview(); if (vd?.d === d) shut(); if (!docs.length) { busy(false); filter = ""; } drop(); gather(); look(); (files.querySelector(".ib") || dz.box.querySelector(".btn")).focus(); }

  /* ---------- Reading ---------- */
  const m = meter(), stop = button("Stop", () => { if (job) job.off = job.stop = true; }, ".ghost.small"), rest = button("Look at the rest", () => { for (const d of docs) d.held = false; pump(); look(); }), live = el("span.vh", { role: "status" });
  async function pump() {
    if (job) return; let d;
    while ((d = docs.find((x) => x.next < x.pages && !x.held && !x.bad))) {
      const j = (job = { d }); look();
      try { await read(d, j); } catch (e) { console.warn(e); d.bad = errorText(e); } finally { job = null; }
      if (j.stop) for (const x of docs) if (x.next < x.pages) x.held = true;
      if (!d.gone) gather();
    }
    m.done(); look(); live.textContent = ms.length ? `${both(ms.length)} found.` : docs.length ? "No highlights were found." : ""; clearTimeout(auto); if (wide.matches && !cur) auto = setTimeout(() => { const r = shown()[0]; if (r && !cur && !job && wide.matches) view(r); }, 300);
  }
  async function read(d, j) {
    const total = () => docs.reduce((n, x) => n + x.pages, 0), done = () => docs.reduce((n, x) => n + x.next, 0), tell = () => m.set(done() / total(), `Looking at page ${(done() + 1).toLocaleString("en-IN")} of ${total().toLocaleString("en-IN")}. ${found(docs.reduce((n, x) => n + x.marks.length, 0))} so far.`); tell(); await tick();
    if (!d.list) { try { d.list = await listed(d.bytes); } catch (e) { console.warn(e); throw new UserError("Its marks could not be read. The Repair tool may be able to help."); } } if (j.off) return;
    const js = await openJs(d.bytes); let t = performance.now();
    try {
      for (; d.next < d.pages && !j.off; d.next++) {
        const n = d.next; if (performance.now() - t > 120) { tell(); await tick(); t = performance.now(); if (j.off) break; }
        try {
          const pg = await js.getPage(n + 1), page = await letters(pg, d.list.src(n)), got = await marksOf(page, d.list.pages[n] || [], d.list.ours), pics = got.filter((x) => x.pic); if (pics.length) await snap(pg, pics); if (d.gone) return;
          const mine = got.filter((x) => x.text || x.pic || x.notes.length), f = mine[0], l = d.last; let was = null;
          if (f && l?.n === n - 1 && runsOver(l.m, l.page, f, page)) { l.m.text = joined([l.m.text, f.text]); l.m.n2 = n; l.m.quads2 = f.quads; mine.shift(); was = l.m; }
          for (const x of mine) { Object.assign(x, { id: uid(), d, n, take: !x.soft }); if (x.soft) d.soft = true; d.marks.push(x); }
          const e = mine.filter((x) => x.gs.length).sort((a, b) => a.end - b.end).at(-1); d.last = e && !(e === f && was) ? { n, m: e, page } : null; pg.cleanup();
        } catch (e) { console.warn(e); (d.lost ||= []).push(n + 1); }
        if (d.marks.length !== d.drawn) { d.drawn = d.marks.length; if (!read.t) read.t = setTimeout(() => { read.t = 0; gather(); }, 400); }
      }
    } finally { await js.loadingTask.destroy(); if (d.next >= d.pages) { d.list = null; d.last = null; for (const x of d.marks) x.gs = []; } }
  }
  /** Every mark gets its colour name and its group, over all files at once. */
  function gather() {
    ms = docs.flatMap((d) => d.marks); const names = colourNames(ms.map((x) => x.col));
    for (const x of ms) { x.name = names[x.col]; x.group = /^(hl|ul|sq)$/.test(x.kind) ? x.name : x.kind === "st" ? "Crossed out" : x.kind === "note" || x.kind === "text" ? "Notes" : "Boxes and drawings"; }
    if (filter && !ms.some((x) => x.group === filter)) filter = ""; list(); look();
  }

  /* ---------- 2. The list ---------- */
  const head = el("h2", { tabindex: "-1" }, "2. Your highlights"), say = el("p.mk-say"), warn = el("div.mk-warn"), tabs = el("div.tools.mk-tabs", { role: "group", "aria-label": "Show" }), all = button("Tick all", () => tickAll(true)), none = button("Untick all", () => tickAll(false)), rows = el("ol.mk-list"), more = button("Show more", () => { const n = limit; limit += 150; list(); rows.children[n]?.querySelector("button")?.focus(); });
  const shown = () => ms.filter((x) => !filter || x.group === filter), row = (x) => rows.querySelector(`[data-id="${x.id}"]`);
  const tickAll = (v) => { for (const x of shown()) x.take = v; list(); drop(); look(); };
  const chip = (c) => el("i.mk-chip", { style: { background: c || "transparent" } });
  function list() {
    const had = document.activeElement?.closest?.("[data-id]"), sel = had && [had.dataset.id, document.activeElement.type === "checkbox" ? "input" : "button"], groups = new Map(); for (const x of ms) groups.set(x.group, [...(groups.get(x.group) || []), x]);
    const tab = (k, t, c) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(filter === k), onclick: () => { filter = k; limit = 150; list(); look(); tabs.querySelector("[aria-pressed=true]")?.focus(); } }, c != null && chip(c), t);
    tabs.replaceChildren(...(groups.size > 1 ? [tab("", `All ${ms.length}`), ...[...groups].map(([k, l]) => tab(k, `${k} ${l.length}`, /^(Crossed|Notes|Boxes)/.test(k) ? null : l[0].col))] : [])); tabs.hidden = groups.size < 2;
    const vis = shown(); more.hidden = vis.length <= limit;
    rows.replaceChildren(...vis.slice(0, limit).map((x, i) => {
      const id = "mk-" + x.id, p = `${where(x)}${docs.length > 1 ? `, ${x.d.name}` : ""}`;
      return el("li", { "data-id": x.id }, el("label.mk-tick", { for: id }, el("input", { type: "checkbox", id, checked: x.take, "aria-label": `Put in the sheet: ${(x.text || label(x)).slice(0, 80)}, ${p}`, onchange: (e) => { x.take = e.target.checked; drop(); look(); } })),
        el("button.mk-row", { type: "button", "aria-current": cur === x ? "true" : "false", "aria-label": `${label(x)}, ${p}. ${x.text || "A picture"}${x.notes.map((n) => ". " + noteOf(n)).join("")}. Show the page`, onclick: () => view(x, true) }, el("span.mk-top", {}, chip(x.col), el("span", {}, label(x) + (x.flat ? ", part of the page" : "")), el("b", {}, where(x))), docs.length > 1 && el("small", { dir: "auto" }, x.d.name), x.pic ? el("img", { src: x.pic.url, alt: "", loading: "lazy" }) : el("span.mk-t" + (x.kind === "st" ? ".mk-st" : ""), { dir: "auto" }, x.text), x.notes.map((n) => el("span.mk-n", { dir: "auto" }, noteOf(n)))));
    }));
    if (sel) row({ id: sel[0] })?.querySelector(sel[1])?.focus({ preventScroll: true });
    drawMeans(groups);
  }

  /* ---------- The page with its mark ---------- */
  const vname = el("b", { dir: "auto" }), vpos = el("span", { role: "status" }), scr = el("div.mk-scr", { tabindex: "0", role: "region", "aria-label": "Page" }), ib = (t, l, f) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: f }, t), bigger = (k) => { zoom = Math.min(4, Math.max(1, zoom * k)); if (cur) view(cur); }, less = ib("−", "Smaller", () => bigger(1 / 1.4)), plus = ib("+", "Bigger", () => bigger(1.4)), prev = button("Previous", () => go(-1), ".ghost"), next = button("Next", () => go(1), ".ghost"), back = button("Back to the list", () => full.close(), "");
  const pane = el("div.mk-view", { hidden: true }, el("div.mk-vh", {}, el("p", {}, vname, vpos), less, plus), scr, el("div.mk-vf", {}, prev, next, back)), dock = el("div.mk-dock", {}, pane);
  const full = el("dialog.mk-full", { "aria-label": "Page with the mark", onclose: () => { if (!full.contains(pane)) return; const c = cur; dock.append(pane); unview(); const r = c && row(c)?.querySelector("button"); r?.focus({ preventScroll: true }); r?.scrollIntoView({ block: "center" }); } });
  function shut() { vs++; vd?.js.loadingTask.destroy(); vd = null; on = null; scr.replaceChildren(); }
  function unview() { vs++; cur = null; if (full.open) full.close(); pane.hidden = true; rows.querySelector("[aria-current=true]")?.setAttribute("aria-current", "false"); }
  const go = (n) => { const l = shown(), x = l[l.indexOf(cur) + n]; if (x) { if (l.indexOf(x) >= limit) { limit += 150; list(); } view(x, true); } };
  async function view(x, asked) {
    const me = ++vs, l = shown(), i = l.indexOf(x); clearTimeout(auto); cur = x; rows.querySelectorAll("[aria-current=true]").forEach((r) => r.setAttribute("aria-current", "false")); const r = row(x)?.querySelector("button"); r?.setAttribute("aria-current", "true"); if (asked && wide.matches && r && r !== document.activeElement) r.scrollIntoView({ block: "nearest" });
    vname.textContent = x.d.name; vpos.textContent = `${where(x)}${i >= 0 ? `. ${i + 1} of ${l.length}` : ""}`; prev.disabled = i <= 0; next.disabled = i < 0 || i >= l.length - 1; pane.hidden = false; less.disabled = zoom <= 1; plus.disabled = zoom >= 4;
    if (!wide.matches && !full.open) { full.append(pane); full.showModal(); scr.focus(); }
    try {
      const W = scr.clientWidth, key = [x.d.id, x.n, zoom, W].join();
      if (on?.key !== key) {
        if (on?.at !== x.d.id + x.n) { on = null; scr.replaceChildren(el("p.mk-wait", {}, "Drawing the page…")); }
        if (vd?.d !== x.d) { const o = vd; vd = null; o?.js.loadingTask.destroy(); const js = await openJs(x.d.bytes); if (me !== vs) return void js.loadingTask.destroy(); vd = { d: x.d, js }; }
        const pg = await vd.js.getPage(x.n + 1), base = pg.getViewport({ scale: 1 }), k = (Math.max(200, W - 2) / base.width) * zoom, c = await render(pg, { scale: k * Math.min(2.5, devicePixelRatio || 1), max: 12e6 }); if (me !== vs) return;
        c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${x.n + 1} of ${x.d.name}`); lines = el("div.mk-out"); scr.replaceChildren(el("div.mk-pg", { style: { width: base.width * k + "px", height: base.height * k + "px" } }, c, lines)); on = { key, at: x.d.id + x.n, vp: pg.getViewport({ scale: k }) };
      }
      lines.replaceChildren(...x.quads.slice(0, 200).map((q) => { const b = boxOf(q.map((p) => on.vp.convertToViewportPoint(...p))); return el("i", { style: { left: b.x - 3 + "px", top: b.y - 3 + "px", width: b.x2 - b.x + 6 + "px", height: b.y2 - b.y + 6 + "px" } }); }));
      const a = lines.firstChild?.getBoundingClientRect(), b = scr.getBoundingClientRect(); if (a) { scr.scrollTop += a.top - b.top - b.height / 3; if (a.left < b.left + 8 || a.right > b.right - 8) scr.scrollLeft += a.left - b.left - 20; }
    } catch (e) { if (me !== vs) return; console.warn(e); on = null; scr.replaceChildren(el("p.bad", {}, "This page could not be shown.")); }
  }
  let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { if (cur && !pane.hidden && on && !on.key.endsWith("," + scr.clientWidth)) view(cur); }, 200); });
  wide.addEventListener("change", () => { if (!cur) return; if (wide.matches && full.open) { const c = cur; dock.append(pane); full.close(); view(c); } else if (!wide.matches) unview(); });

  /* ---------- 3. The sheet ---------- */
  const order = el("select", { id: "mk-o", onchange: () => { save(); drop(); look(); } }, [["page", "By page"], ["colour", "By colour"]].map(([v, t]) => el("option", { value: v, selected: v === mem.order }, t))), title = el("input", { type: "text", id: "mk-t", maxlength: "120", autocomplete: "off", dir: "auto", oninput: () => { title.own = !!title.value.trim(); drop(); } }), mBox = el("div.mk-means"), mHint = el("p.small", {}, "What you type here is kept in this browser for next time.");
  const save = () => { try { const w = Object.fromEntries(Object.entries(means).filter(([, v]) => v.trim())); if (Object.keys(w).length || order.value !== "page") localStorage.setItem(KEEP, JSON.stringify({ order: order.value, means: w })); else localStorage.removeItem(KEEP); } catch { /* not kept */ } };
  function drawMeans(groups) {
    const ks = [...groups.keys()], key = ks.join("|"); if (mBox.key === key) return; mBox.key = key;
    mBox.replaceChildren(...ks.filter((k) => !/^(Crossed|Notes|Boxes|No colour)/.test(k)).map((k) => { const id = "mk-m" + uid(); return el("div.fld.wide", {}, el("label", { for: id }, `${k} means`), el("input", { type: "text", id, maxlength: "60", autocomplete: "off", dir: "auto", value: means[k] || "", placeholder: k === "Yellow" ? "Such as Definitions" : "", oninput: (e) => { means[k] = e.target.value; save(); drop(); } })); }), mHint);
  }
  const res = el("div.plate.out", { hidden: true }), drop = () => { res.hidden = true; m.box.classList.contains("bad") && m.done(); }, pdfB = button("Make the study sheet", () => make("pdf"), ""), docB = button("Word file", () => make("docx"), ".ghost", { "aria-label": "Make a Word file" });
  let making = false;
  async function make(kind) {
    const use = ms.filter((x) => x.take); if (!use.length || making) return; making = true; look(); drop(); m.set(0.1, "Making the study sheet…"); await tick();
    try {
      const ds = docs.filter((d) => use.some((x) => x.d === d)), t = title.value.trim() || title.placeholder, left = docs.filter((d) => d.next < d.pages), about = `${both(use.length)} from ${ds.length > 3 ? plural(ds.length, "file") : ds.map((d) => d.name).join(", ")}`, gs = plan(use, ds, order.value === "colour", means);
      const data = kind === "pdf" ? await pdfOf(t, about, gs, ds, (p, s) => m.set(p, s)) : await wordOf(t, about, gs, ds), name = `${stem(ds[0].name)}${ds.length > 1 ? `-and-${ds.length - 1}-more` : ""}-study-sheet.${kind}`;
      m.done(); results(res, [out(name, data)], { note: `${both(use.length)} put in, each with its page number.${left.length ? " Some pages were not looked at, because you stopped." : ""}${kind === "docx" ? "" : " It is set for A4 paper."}` });
    } catch (e) { m.fail(e); } making = false; look();
  }

  /* ---------- Bringing the page up to date ---------- */
  function look() {
    const open = docs.length > 0, n = ms.length, take = ms.filter((x) => x.take).length, held = docs.filter((d) => d.next < d.pages && !d.bad), busyNow = !!job || docs.some((d) => d.next < d.pages && !d.held && !d.bad);
    files.replaceChildren(...docs.map((d) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, d.name), el("i" + (d.bad ? ".bad" : ""), {}, d.bad || [size(d.size), plural(d.pages, "page"), d.wasLocked && "opened with its password", d.next >= d.pages && docs.length > 1 && (d.marks.length ? both(d.marks.length) : "nothing marked")].filter(Boolean).join(" · "))), el("button.ib", { type: "button", "aria-label": "Remove " + d.name, onclick: () => remove(d) }, "×"))));
    s2.hidden = !open; s3.hidden = !n; two.hidden = tools.hidden = !n; say.textContent = !n ? (busyNow ? "Nothing yet." : "") : `${both(n)}. ${take < n ? `${take.toLocaleString("en-IN")} of ${n.toLocaleString("en-IN")}` : n === 1 ? "It is" : "All"} ticked.`; if (!n) more.hidden = tabs.hidden = true;
    const w = [], soft = ms.filter((x) => x.soft), lost = docs.filter((d) => d.lost);
    if (!busyNow && held.length) w.push(el("p", {}, `You stopped at page ${held[0].next.toLocaleString("en-IN")} of ${held[0].pages.toLocaleString("en-IN")}${docs.length > 1 ? ` of “${held[0].name}”` : ""}. Later pages were not looked at.`));
    if (soft.length) w.push(el("p", {}, `${plural(soft.length, "coloured band")} ${soft.length === 1 ? "is" : "are"} part of the page, so ${soft.length === 1 ? "it" : "they"} may be design and not a highlight. ${soft.length === 1 ? "It is" : "They are"} not ticked. Tick the ones you want.`));
    if (lost.length) w.push(el("p", {}, `Could not be read: ${lost.map((d) => `page ${d.lost.join(", ")} of “${d.name}”`).join("; ")}.`));
    const bad = docs.length && docs.every((d) => d.bad);
    if (open && !n && !busyNow && !held.length && !bad) w.push(el("p", {}, el("b", {}, "No highlights were found."), " Marks drawn by hand or printed on the paper cannot be read here."), el("p", {}, button("Highlight this PDF", async (e) => { e.target.disabled = true; try { await handTo(document.documentElement.dataset.base + "annotate-pdf/", [{ name: docs[0].name, blob: new Blob([docs[0].bytes], { type: "application/pdf" }) }]); } catch { toast("This browser could not pass the file on. Open it in Highlight and annotate."); } e.target.disabled = false; }, ".ghost")));
    warn.replaceChildren(...w); warn.hidden = !w.length;
    const seen = shown(); all.disabled = seen.every((x) => x.take); none.disabled = !seen.some((x) => x.take);
    const multi = docs.length > 1; title.placeholder = docs.length ? `Study sheet: ${stem(docs[0].name)}${multi ? ` and ${docs.length - 1} more` : ""}` : ""; mBox.hidden = order.value !== "colour";
    stop.hidden = !busyNow; rest.hidden = busyNow || !held.length; pdfB.hidden = docB.hidden = !open || (!n && !busyNow); pdfB.disabled = docB.disabled = busyNow || making || !take; pdfB.textContent = busyNow ? "Looking for highlights" : !take && n ? "Tick a highlight first" : `Make a sheet of ${take.toLocaleString("en-IN")}`; const part = filter && !busyNow && ms.some((x) => x.take && x.group !== filter); only.hidden = !part; if (part) only.replaceChildren(el("span", {}, /^(Crossed|Notes|Boxes|No colour)/.test(filter) ? `“${filter}” is only a view. Everything ticked goes in.` : `${filter} is only a view. All ticked colours go in.`), button(`Only ${filter.toLowerCase()}`, () => {
      const was = new Map(ms.map((x) => [x, x.take])), name = filter; for (const x of ms) x.take = x.group === filter; list(); drop(); look(); pdfB.focus(); toast(`Only ${name.toLowerCase()} is ticked now.`, { label: "Undo", run: () => { for (const x of ms) if (was.has(x)) x.take = was.get(x); list(); drop(); look(); } });
    }, ".ghost.small")); bar.hidden = !open; docB.hidden ||= busyNow; run.hidden = !open || (pdfB.hidden && stop.hidden && rest.hidden && m.box.hidden);
  }
  const tools = el("div.mk-tools", {}, tabs, el("div.tools", {}, all, none)), two = el("div.mk-two", {}, el("div", {}, rows, more), dock), s2 = el("section.step", {}, head, say, warn, tools, two), s3 = el("section.step", {}, el("h2", {}, "3. The study sheet"), el("div.fld.wide", {}, el("label", { for: "mk-o" }, "Order"), order), mBox, el("div.fld.wide", {}, el("label", { for: "mk-t" }, "Title"), title)), bar = el("p.acts", {}, pdfB, docB, stop, rest), only = el("div.mk-only", { hidden: true }), run = el("section.step.run", {}, only, bar, m.box, live);
  root.append(el("div.plate.work.mk", {}, el("section.step", {}, el("h2", {}, "1. Your marked PDF"), dz.box, files), s2, s3, run), res, full); look();
  return { take: dz.take };
};
export default { "highlights-to-notes": { mount } };
