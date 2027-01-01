// Price list and menu maker: items and prices typed once, then printed as a wall list, a folded table menu or small cards.
// Pages are drawn by the code of Certificates for a class (cert.js), on screen and in the PDF from the same plain items. The choice of letter size, columns and sheets is made here.
// A price is printed exactly as it was typed. Only a plain number is ever raised, and old and new are shown first.
import { el, out, download, plural, paperHere, paperSize, UserError } from "./core.js";
import { numberOf } from "./amount.js";
import { dropzone, fields, field, meter, results, busy, dialog } from "./ui.js";
import { button, choice, paperPick } from "./kit.js";
import { purse, usual } from "./currency.js";
import { A4, FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, gridOf, paint, makePdf, safe } from "./cert.js";
import { dayWay } from "./langs.js";

const KEY = "pb-menu", MOST = 400, LONG = [200, 120], { min, max, round, floor, ceil, abs } = Math, PAPER = { a4: "A4", a3: "A3", letter: "US Letter", tabloid: "Tabloid" }, big = (d) => /^(a3|tabloid)$/.test(d.paper), sheetOf = (d) => (/^(letter|tabloid)$/.test(d.paper) ? "letter" : "a4"), MM = 72 / 25.4, EMPTY = () => ({ rows: [], shop: "", line: "", note: "", design: "awning", dark: false, form: "wall", paper: paperHere(), per: 8, small: 0, back: 0 });
const day = () => { const n = new Date(); return `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, "0")}-${String(n.getDate()).padStart(2, "0")}`; };

/* ---------- Reading a pasted list ---------- */
const CUR = "(?:₹|rs\\.?|inr|[$€£¥₩₱₺₫฿]|r\\$|chf|kr|zł|aed|sar|usd|eur|gbp)", NUMP = `(?:${CUR}\\s*)?[\\d०-९][\\d०-९,]*(?:\\.[\\d०-९]+)*(?:,\\d{1,2})?\\s*(?:\\/-|\\/=|${CUR}(?![\\p{L}]))?`, PRICE = new RegExp(`^${NUMP}(?:\\s*[/–-]\\s*${NUMP})*(?:\\s*(?:/|per|each|only|प्रति)\\s*[\\p{L}\\p{M}\\d ]{0,12})?$`, "iu");
const WORDS = /^(as per|ask|market|mrp|m\.r\.p|free|on request|by size|size|पूछ|साइज)/i, SNO = /^(s\.? ?no\.?|sr\.? ?(no\.?)?|sl\.? ?(no\.?)?|serial( no\.?)?|#|no\.?|क्र\.?( ?सं\.?)?|क्रमांक)$/i;
const ITEMS = /^(items?|item name|names?|dish(es)?|products?|particulars|menu|description|नाम|आइटम|सामान|वस्तु|व्यंजन)$/i, GROUP = /^(categor(y|ies)|section|type|group|श्रेणी)$/i, COST = /^(price|rate|mrp|m\.r\.p\.?|cost|amount|rs\.?|₹|inr|दाम|मूल्य|कीमत|क़ीमत|रेट|भाव)(\s*[(\[]?(rs\.?|₹|inr)[)\]]?)?$/i, SIZES = /^(half|full|quarter|small|medium|large|regular|big|plate|cup|glass|single|double|हाफ|फुल|छोटा|बड़ा)$/i;
/** One typed line -> {t, p}. The price is the end of the line, from the first place where all that follows reads as a price. */
function readLine(s) {
  s = clean(s.replace(/\t| {2,}/g, " | ")).replace(/^(?:[•●▪◦*·]\s*|[-–—]\s+)/, "").replace(/^\*(.+)\*$/, "$1").replace(/[\s,;|]+$/, "");
  for (const m of s.matchAll(/[\s.…:=|,\-–—]+/g)) { const p = s.slice(m.index + m[0].length).replace(/\.$/, ""), t = s.slice(0, m.index); if (t && p && (PRICE.test(p) || (/[:=|\-–—]|\.\.|…/.test(m[0]) && WORDS.test(p)))) return { t, p }; }
  return { t: s.replace(/\s*[:|\-–—]+$/, ""), p: "" };
}
function readText(text) { let l = String(text).replace(/\r\n?|\u2028|\u2029/g, "\n").split("\n").filter((x) => clean(x)); const no = /^\s*\(?\d{1,3}[.)]\s+/; if (l.length > 1 && l.filter((x) => no.test(x)).length > l.length * 0.6) l = l.map((x) => x.replace(no, "")); return l.map(readLine).filter((r) => r.t || r.p); }
/** A table from Excel -> {rows, left: columns that were not used}. Several price columns become one price, such as "Half 60 / Full 110". */
function readGrid(grid) {
  const g = grid.map((r) => r.map(clean)).filter((r) => r.some(Boolean)), N = max(0, ...g.map((r) => r.length)); if (N < 2) return { rows: g.map((r) => readLine(r[0])), left: [] };
  const hi = g.slice(0, 6).findIndex((r) => r.filter(Boolean).length > 1 && r.some((c) => ITEMS.test(c) || COST.test(c)) && !r.some((c) => PRICE.test(c))), h = hi < 0 ? [] : g[hi], body = g.slice(hi + 1), ix = [...Array(N).keys()], cells = (i) => body.map((r) => r[i] || "").filter(Boolean), most = (i, f) => { const v = cells(i); return v.length && v.filter(f).length * 2 > v.length; };
  const no = ix.filter((i) => SNO.test(h[i] || "") || (i < N - 1 && cells(i).length > 1 && cells(i).every((x, k) => +x.replace(/[.)]$/, "") === k + 1))), rest = ix.filter((i) => !no.includes(i) && (h[i] || cells(i).length)), group = rest.find((i) => GROUP.test(h[i] || ""));
  const name = rest.find((i) => ITEMS.test(h[i] || "")) ?? rest.find((i) => i !== group && most(i, (x) => /\p{L}/u.test(x) && !PRICE.test(x))) ?? rest[0], other = rest.filter((i) => i !== name && i !== group); let cost = other.filter((i) => COST.test(h[i] || "") || SIZES.test(h[i] || "") || most(i, (x) => PRICE.test(x))); if (!cost.length && other.length === 1) cost = other;
  const rows = g.slice(0, max(0, hi)).map((r) => ({ t: r.filter(Boolean).join(" "), p: "" })); let was = "";
  for (const r of body) { if (group != null && r[group] && r[group] !== was) rows.push({ t: (was = r[group]), p: "" }); const v = cost.filter((i) => r[i]), t = r[name] || ""; if (t || v.length) rows.push({ t, p: v.map((i) => (cost.length > 1 && h[i] && !COST.test(h[i]) ? h[i] + " " : "") + r[i]).join(" / ") }); }
  return { rows, left: other.filter((i) => !cost.includes(i)).map((i) => h[i] || `column ${i + 1}`) };
}

/* ---------- Raising prices ---------- */
/** A plain number, perhaps with ₹ before it or /- after it. Anything else is null and is never touched. */
function number(p) {
  const c = /^(\D*)(\d{1,3}(?:\.\d{3})+|\d+),(\d{1,2})(\D*)$/.exec(clean(p)); if (c) { const q = number(c[1] + c[2].replace(/\./g, "") + "." + c[3] + c[4]); return q && { ...q, point: ",", comma: /\./.test(c[2]) && "de-DE" }; }
  const m = /^((?:₹|rs\.?|inr|[$€£¥₩₱₺₫฿]|r\$|chf|kr|zł|aed|sar|usd|eur|gbp)?\s*)([\d,]+|[०-९,]+)(\.(?:\d{1,2}|[०-९]{1,2}))?(\s*(?:\/-|\/=|[$€£¥₩₱₺₫฿]|chf|kr|zł|aed|sar|usd|eur|gbp)?)$/i.exec(clean(p)); if (!m) return null; const hindi = /[०-९]/.test(m[2]), ascii = (s) => s.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966), w = ascii(m[2]);
  if (!/^(\d{1,9}|\d{1,3}(,\d{2,3})*,\d{3})$/.test(w) || w.length > 13) return null; const dec = ascii(m[3] || "").slice(1); return { pre: m[1], end: m[4], hindi, comma: w.includes(",") && (/^\d{3},\d{3}/.test(w) ? "en-US" : "en-IN"), dec: dec.length, n: +w.replace(/,/g, "") * 100 + +(dec + "00").slice(0, 2) };
}
/** The same price with another amount, written the way it was. n is in paise. */
function written(q, n) { const dec = n % 100 ? (n % 10 || q.dec !== 1 ? 2 : 1) : q.dec, s = q.comma ? (n / 100).toLocaleString(q.comma, { minimumFractionDigits: dec, maximumFractionDigits: dec }) : (n / 100).toFixed(dec).replace(".", q.point || "."); return q.pre + (q.hindi ? s.replace(/\d/g, (c) => String.fromCharCode(0x966 + +c)) : s) + q.end; }
/** -> {to: [{r, was, now}], left: rows not touched}. how: {by, unit "rs" or "pc", step in rupees}. */
function raised(rows, { by, unit, step }) {
  const to = [], left = []; for (const r of rows) { if (!clean(r.p)) continue; const q = number(r.p); if (!q) { left.push(r); continue; } let n = unit === "pc" ? q.n * (1 + by / 100) : q.n + round(by * 100); if (unit === "pc") n = step ? round(n / (step * 100) + 1e-9) * step * 100 : round(n); n = max(n, q.n); to.push({ r, was: r.p, now: n === q.n ? r.p : written(q, n) }); } return { to, left };
}

/* ---------- The four designs ---------- */
const poly = (v) => [...v.map(([x, y], i) => [i ? "L" : "M", x, y]), ["Z"]], rect = (x, y, w, h) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]), F = (d, f) => ({ d, f }), S = (d, s, w) => ({ d, s, w }), line = (x, y, u, v, c, w) => S([["M", x, y], ["L", u, v]], c, w), Q = 0.5523;
const circ = (x, y, r) => [["M", x + r, y], ["C", x + r, y + r * Q, x + r * Q, y + r, x, y + r], ["C", x - r * Q, y + r, x - r, y + r * Q, x - r, y], ["C", x - r, y - r * Q, x - r * Q, y - r, x, y - r], ["C", x + r * Q, y - r, x + r, y - r * Q, x + r, y], ["Z"]];
const gem = (x, y, r) => poly([[x, y - r], [x + r, y], [x, y + r], [x - r, y]]), INK = { p: "#FFFFFF", ink: "#1B1B1B" };
/** A paper is W by H, u is its width against A4, hh the height of the shop's name on it. top and foot: room the drawing takes. cap: height of a figure in the letters used, when their size is 1. */
const DESIGNS = [
  { id: "awning", name: "Stall roof", cap: 0.72, item: "helv", price: "helvB", head: "gab", title: "gab", lead: "dots", hs: 1.2,
    light: { p: "#FFFDF7", ink: "#24211B", sub: "#5F584A", a: "#B3260F", pr: "#B3260F", ln: "#CDBFA5", s1: "#D23A20", s2: "#FFFFFF" }, dark: { p: "#14322B", ink: "#F8F4E6", sub: "#CFD8CB", a: "#FFD05A", pr: "#FFD05A", ln: "#4F7468", s1: "#F2B632", s2: "#FFF8E4" },
    top: (u) => 90 * u, foot: (u) => 16 * u, art(W, H, c, u) { const n = 14, w = W / n, h = 52 * u, o = [F(rect(0, 0, W, H), c.p)]; for (let i = 0; i < n; i++) o.push(F([["M", w * i, 0], ["L", w * (i + 1), 0], ["L", w * (i + 1), h], ["C", w * (i + 1), h + w * 0.66, w * i, h + w * 0.66, w * i, h], ["Z"]], i % 2 ? c.s2 : c.s1)); for (let i = 1; i < n; i += 2) o.push(S([["M", w * i, h], ["C", w * i, h + w * 0.66, w * (i + 1), h + w * 0.66, w * (i + 1), h]], c.s1, max(0.5, 1.2 * u))); o.push(F(rect(0, h - 5 * u, W, 3 * u), c.ln), F(rect(0, H - 9 * u, W, 9 * u), c.s1)); return o; } },
  { id: "slate", name: "Slate", cap: 0.7, item: "gabM", price: "gab", head: "hand", title: "hand", lead: "", hs: 1.62, ts: 1.4,
    light: { p: "#FFFFFF", ink: "#1D2B45", sub: "#4C5870", a: "#1F5FA8", pr: "#C2410C", ln: "#B9C6D8", w1: "#D9B27C", w2: "#B98A4E" }, dark: { p: "#26332E", ink: "#F5F5EE", sub: "#CBD5CE", a: "#FFE08A", pr: "#A9E3CE", ln: "#5C6F67", w1: "#A8743C", w2: "#7C5226" },
    top: (u) => 36 * u, foot: (u) => 24 * u, art(W, H, c, u) { const b = 15 * u, o = [F(rect(0, 0, W, H), c.w1), F(rect(b, b, W - 2 * b, H - 2 * b), c.p), S(rect(b, b, W - 2 * b, H - 2 * b), c.w2, max(0.6, 2 * u))]; for (const [x, y, s, t] of [[0, 0, 1, 1], [W, 0, -1, 1], [0, H, 1, -1], [W, H, -1, -1]]) o.push(line(x, y, x + s * b, y + t * b, c.w2, max(0.4, u))); for (const x of [b / 2, W - b / 2]) for (const y of [b / 2, H - b / 2]) o.push(F(circ(x, y, 1.9 * u), c.w2)); return o; } },
  { id: "classic", name: "Classic", cap: 0.66, item: "times", price: "timesB", head: "timesB", title: "timesB", lead: "dots", hs: 1.14, mid: true, big: 1.08,
    light: { p: "#FFFCF4", ink: "#2A1C14", sub: "#66503F", a: "#7A1F2B", pr: "#2A1C14", ln: "#B8963E" }, dark: { p: "#3B1119", ink: "#FCF1DC", sub: "#E3CBB0", a: "#EBC676", pr: "#EBC676", ln: "#B8963E" },
    top: (u) => 50 * u, foot: (u) => 38 * u, art(W, H, c, u) { const b = 17 * u, e = 24 * u, o = [F(rect(0, 0, W, H), c.p), S(rect(b, b, W - 2 * b, H - 2 * b), c.ln, max(0.6, 2 * u)), S(rect(e, e, W - 2 * e, H - 2 * e), c.ln, max(0.3, 0.7 * u))]; for (const x of [e, W - e]) for (const y of [e, H - e]) o.push(F(circ(x, y, 11 * u), c.p), F(gem(x, y, 9 * u), c.ln), F(gem(x, y, 4.500 * u), c.p)); return o; } },
  { id: "bold", name: "Big and plain", cap: 0.72, item: "helvB", price: "helvB", head: "helvB", title: "helvB", lead: "rule", hs: 0.98, bar: true, band: true,
    light: { p: "#FFFFFF", ink: "#161616", sub: "#4A4A4A", a: "#13508F", on: "#FFFFFF", pr: "#13508F", ln: "#C9D3DE" }, dark: { p: "#111A24", ink: "#FFFFFF", sub: "#C6D0DB", a: "#FFC629", on: "#111A24", pr: "#FFC629", ln: "#42505F" },
    top: (u) => 26 * u, foot: (u) => 18 * u, art: (W, H, c, u, hh) => [F(rect(0, 0, W, H), c.p), F(rect(0, 0, W, hh ? hh + max(17, 48 * u) : 12 * u), c.a), F(rect(0, H - 9 * u, W, 9 * u), c.a)] },
];
const designOf = (d) => DESIGNS.find((x) => x.id === d.design) || DESIGNS[0], sideOf = (u) => max(17, 44 * u);

/* ---------- Text ---------- */
let memo = new Map();
/** Parts of a line the PDF can hold as real letters, and parts it has to draw. So a price stays searchable beside a ₹ or a Hindi word. */
const runs = (f, t) => { if (RTL.test(t)) return [t]; const v = []; let ok; for (const x of t.split(/( |₹)/)) { if (!x) continue; const p = plain(f, x); if (v.length && (x === " " || p === ok)) v[v.length - 1] += x; else { v.push(x); ok = p; } } return v; };
const long = (f, t) => { const k = f.id + "|" + t; let w = memo.get(k); if (w == null) { if (memo.size > 30000) memo.clear(); w = runs(f, t).reduce((a, x) => a + wide(f, x), 0); memo.set(k, w); } return w; };
const write = (f, t, z, x, y, c) => runs(f, t).map((s) => { const i = { t: s, f, z, ls: 0, x, y, c }; x += wide(f, s) * z; return i; });
/** Lines no wider than w at size 1. A word is broken only when it cannot fit alone, and that is said: .cut */
function wrap(f, t, w) {
  const v = []; let l = "", broke = false; for (let x of t.split(" ")) { const j = l ? l + " " + x : x; if (long(f, j) <= w) { l = j; continue; } if (l) v.push(l); l = ""; while (long(f, x) > w) { const c = cut(x); if (c.length < 2) break; let n = c.length - 1; while (n > 1 && long(f, c.slice(0, n).join("")) > w) n--; broke = true; v.push(c.slice(0, n).join("")); x = c.slice(n).join(""); } l = x; } if (l) v.push(l); v.cut = broke; return v;
}
const tone = (t) => (TALL.test(t) ? { a: 1.02, d: 0.46, lh: 1.5 } : { a: 0.78, d: 0.24, lh: 1.14 });
/** A line of its own, such as the shop's name: made smaller until it takes few enough lines. -> {h, put(x, y, side)} */
function para(f, t, w, size, few, least) { let z = size, ls; for (; ; z *= 0.95) { ls = wrap(f, t, w / z); if ((ls.length <= few && !ls.cut) || z < least) break; } const o = tone(t), W = max(...ls.map((l) => long(f, l))) * z; return { h: z * (o.a + o.d + o.lh * (ls.length - 1)), w: W, put: (x, y, c) => ls.flatMap((l, i) => write(f, l, z, x + (w - long(f, l) * z) / 2, y + z * (o.a + o.lh * i), c)) }; }

/* ---------- The list in columns ---------- */
/** How tall every row is when the letters have size z and a column is w wide. */
function sizes(D, rows, z, w) {
  const v = []; let cutAny = false, wraps = 0; for (const r of rows) {
    if (!r.p) { const f = FONT[D.head], hz = z * D.hs, o = tone(r.t), pad = D.bar ? z * 0.4 : 0, ls = wrap(f, r.t, (w - pad * 2 - (D.mid ? z * 1.6 : 0)) / hz); cutAny ||= ls.cut; v.push({ r, head: true, f, z: hz, o, ls, pad, pre: z * (D.bar ? 0.75 : 0.85), h: hz * (o.a + o.d + o.lh * (ls.length - 1)) + (D.bar ? z * 0.36 : z * 0.12) }); continue; }
    const f = FONT[D.item], g = FONT[D.price], pw = long(g, r.p) * z, under = pw > w * 0.5, o = tone(r.t + r.p), ls = wrap(f, r.t, under ? w / z : (w - pw) / z - 0.9), ps = under ? wrap(g, r.p, w / z) : [r.p]; cutAny ||= ls.cut || ps.cut; if (ls.length > 1 || under) wraps++;
    v.push({ r, f, g, z, o, ls, ps, under, pre: z * (D.lead === "rule" ? 0.5 : 0.4), h: z * (o.a + o.d + o.lh * (ls.length - 1 + (under ? ps.length : 0))) });
  } v.cut = cutAny; v.wraps = wraps; return v;
}
/** Fills up to n columns, each h tall. A heading is never the last thing in a column. */
function pack(v, n, h) {
  const cols = [[]]; let y = 0; for (let i = 0; i < v.length; i++) { const b = v[i]; let need = b.h; for (let j = i; v[j]?.head && v[j + 1]; j++) need += v[j + 1].pre + v[j + 1].h; if (y && y + b.pre + need > h) { if (cols.length === n) return null; cols.push([]); y = 0; } if (!y && need > h) return null; if (y) y += b.pre; cols.at(-1).push({ b, y }); y += b.h; cols.at(-1).h = y; } return cols;
}
/** The largest letters with which all rows go on so many faces. null when even the least size is too large. */
function solve(D, rows, w, h, faces, big, least) {
  let best = null; for (let C = 1; C <= 4; C++) {
    const at = (z) => { const gap = C > 1 ? max(z * 1.5, 12) : 0, cw = (w - gap * (C - 1)) / C; if (cw < z * 7) return null; const v = sizes(D, rows, z, cw); if ((v.cut && z > least * 1.02) || (v.wraps && z > big * 0.72)) return null; const cols = pack(v, C * faces, h); return cols && { z, C, cw, gap, v, cols }; };
    let lo = least, hi = big, r = at(lo); if (!r) continue; const top = at(big); if (top) r = top; else for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2, q = at(m); if (q) { r = q; lo = m; } else hi = m; } if (!best || r.z > best.z * 1.12) best = r;
  }
  if (!best) return null; let lo = 0, hi = h; for (let i = 0; i < 12; i++) { const m = (lo + hi) / 2, q = pack(best.v, best.C * faces, m); if (q) { best.cols = q; hi = m; } else lo = m; } // evens out the columns
  const tall = max(...best.cols.map((c) => c.h)), gaps = max(1, ...best.cols.map((c) => c.length - 1)); best.more = min((h - tall) / gaps, best.z * 0.9); best.down = (h - tall - best.more * gaps) * 0.3; return best;
}
/** The rows of one face as drawing items. */
function drawCols(D, c, r, face, x0, y0, u, h) {
  const o = [], mine = r.cols.slice(face * r.C, (face + 1) * r.C), thin = max(0.4, 0.8 * u);
  mine.forEach((col, n) => {
    const x = x0 + n * (r.cw + r.gap), w = r.cw; if (n) o.push(line(x - r.gap / 2, y0 + r.down, x - r.gap / 2, y0 + r.down + max(...mine.map((q) => q.h + r.more * (q.length - 1))), c.ln, thin));
    col.forEach(({ b, y }, i) => {
      const Y = y0 + r.down + y + r.more * i, z = b.z, base = (k) => Y + z * (b.o.a + b.o.lh * k);
      if (b.head) {
        const e = r.z * (TALL.test(b.r.t) ? 0.18 : 0.27), col = D.bar ? c.on : c.a; if (D.bar) o.push(F(rect(x, Y, w, b.h), c.a)); b.ls.forEach((l, k) => { const q = long(b.f, l) * z, lx = D.mid ? x + (w - q) / 2 : x + b.pad; o.push(...write(b.f, l, z, lx, base(k) + (D.bar ? e : 0), col)); if (D.mid && !k && b.ls.length === 1) for (const s of [-1, 1]) { const m = x + w / 2, a = q / 2 + r.z * 0.45, t = base(0) - z * 0.26; if (w / 2 - a > r.z * 0.5) o.push(line(m + s * a, t, m + (s * w) / 2, t, c.ln, thin)); } }); return;
      }
      b.ls.forEach((l, k) => o.push(...write(b.f, l, z, x, base(k), c.ink))); const at = b.ls.length - 1; b.ps.forEach((l, k) => { const q = long(b.g, l) * z, K = b.under ? at + 1 + k : at, px = x + w - q, yy = base(K); o.push(...write(b.g, l, z, px, yy, c.pr));
        if (D.lead === "dots" && !b.under) { const a = x + long(b.f, b.ls[at]) * z + z * 0.35, g = z * 0.32, s = z * 0.055, d = []; for (let t = px - z * 0.35; t > a; t -= g) d.push(...rect(t - s, yy - s * 2, s * 2, s * 2)); if (d.length) o.push(F(d, c.ln)); } });
      if (D.lead === "rule" && i < col.length - 1 && !col[i + 1].b.head) { const t = Y + b.h + (b.pre + r.more) / 2; o.push(line(x, t, x + w, t, c.ln, thin)); }
    });
  }); return o;
}

/* ---------- Putting papers together ---------- */
const shift = (v, dx, dy) => v.map((i) => (i.d ? { ...i, d: i.d.map(([k, ...p]) => [k, ...p.map((n, j) => n + (j % 2 ? dy : dx))]) } : { ...i, x: i.x + dx, y: i.y + dy })), said = (d, k) => clean(d[k]);
/** What will be printed: rows with words, without what is sold out today and without headings that have nothing left under them. */
function shown(d) {
  const t = day(), v = []; let head = -1, hid = false, got = false; const close = () => { if (head >= 0 && hid && !got) v.splice(head, 1); };
  for (const r of d.rows) { const w = { t: clean(r.t), p: clean(r.p) }; if (!w.t) continue; if (!w.p) { close(); head = v.length; hid = got = false; v.push(w); } else if (r.o === t) hid = true; else { got = true; v.push(w); } } close(); return v;
}
/** One face: the board, the shop's name, the line at the foot, and the room that is left for the list. */
function board(d, W, H, o = {}) {
  const D = designOf(d), c = d.dark ? D.dark : D.light, u = W / A4[0], side = sideOf(u), w = W - side * 2, items = [], ts = D.ts || 1; let y = max(D.top(u), D.band ? 0 : 17), hh = 0; if (D.band) y = max(17, 26 * u);
  const name = o.bare ? "" : said(d, "shop"), ln = o.bare ? "" : said(d, "line"), top = y; if (name) { const p = para(FONT[D.title], name, w, 50 * u * ts, 2, 15 * u); items.push(...p.put(side, y, D.band ? c.on : c.a)); y += p.h; } if (ln) { const p = para(FONT[D.band ? "helvB" : D.item], ln, w, max(7, 19 * u), 2, max(5.5, 9 * u)); y += name ? 4 * u : 0; items.push(...p.put(side, y, D.band ? c.on : c.sub)); y += p.h; } hh = y - top;
  if (hh) y += (D.band ? 44 : 20) * u; else y = max(D.top(u), 17) + (D.band ? 12 * u : 0);
  let end = H - max(17, D.foot(u) + 24 * u); const foot = [o.bare ? "" : said(d, "note"), o.of].filter(Boolean); for (const t of foot.reverse()) { const p = para(FONT[D.item], t, w, max(6.5, (t === o.of ? 11 : 15) * u), 2, max(5.5, 8 * u)); end -= p.h; items.push(...p.put(side, end, c.sub)); end -= 4 * u; } if (foot.length) end -= 8 * u;
  return { D, c, u, W, H, x: side, y, w, h: end - y, items: [...D.art(W, H, c, u, hh), ...items] };
}
/** The front of the folded menu, and its back when no items are needed there. */
function cover(d, W, H, front) {
  const D = designOf(d), c = d.dark ? D.dark : D.light, u = W / A4[0], side = sideOf(u) + 10 * u, w = W - side * 2, o = D.art(W, H, c, u, 0), words = shown(d).map((r) => r.t).join(""), deva = (words.match(/[\u0900-\u097F]/g) || []).length > (words.match(/[a-z]/gi) || []).length, v = [], add = (f, t, z, few, col, gap) => t && v.push({ ...para(FONT[f], t, w, z, few, z * 0.4), col, gap });
  if (front) { add(D.title, said(d, "shop") || (deva ? "मेनू" : "Menu"), 92 * u * (D.ts || 1), 4, c.a, 26 * u); if (said(d, "shop")) add(D.head, deva ? "मेनू" : "Menu", 40 * u * (D.head === "hand" ? 1.3 : 1), 1, c.ink, 22 * u); } else { add(D.title, said(d, "shop"), 38 * u * (D.ts || 1), 3, c.a, 12 * u); add(D.item, said(d, "note"), 24 * u, 4, c.ink, 12 * u); } add(D.item, said(d, "line"), 25 * u, 3, c.sub, 0);
  const all = v.reduce((a, p) => a + p.h + p.gap, 0), top = D.top(u) + 10 * u; let y = max(top, top + (H - top - D.foot(u) - all) / 2); v.forEach((p, i) => { o.push(...p.put(side, y, p.col)); y += p.h; if (front && !i && v.length > 1) o.push(F(gem(W / 2, y + p.gap / 2, 5 * u), c.ln), line(W / 2 - 90 * u, y + p.gap / 2, W / 2 - 12 * u, y + p.gap / 2, c.ln, 1.4 * u), line(W / 2 + 12 * u, y + p.gap / 2, W / 2 + 90 * u, y + p.gap / 2, c.ln, 1.4 * u)); y += p.gap; }); return o;
}
/** Smallest letters used without being asked, and when the person asks for smaller ones. On the wall a figure is 6 mm tall, for reading at two metres. */
const LEAST = { wall: (D) => (6 * MM) / D.cap, fold: (D) => 11 * (D.big || 1), card: (D) => 7.5 * (D.big || 1) }, SMALL = { wall: 8, fold: 7, card: 5.5 };
/** -> {W, H, pages: [items], z, faces, sheets, mm: height of a figure, need: sheets or faces at the usual size, names: what each page is} */
function layout(d) {
  const rows = shown(d), [PW, PH] = paperSize(sheetOf(d)), D = designOf(d), kind = d.form, least = LEAST[kind](D), tiny = SMALL[kind], go = (b, n, l) => (rows.length ? solve(D, rows, b.w, b.h, n, max(l, { wall: 58, fold: 44, card: 40 }[kind] * b.u * (D.big || 1)), l) : { z: least, C: 1, cols: [], more: 0, down: 0 });
  const first = (list, b) => { const at = (l) => { for (const n of list) { const r = go(b(n), n, l); if (r) return { r, n }; } return null; }; const a = at(least), s = at(tiny); if (!a || !d.small || !s || s.n >= a.n) return { ...(a || s), need: a?.n, tight: a ? min(a.n, s?.n ?? a.n) : s?.n }; const h = d.small === 2 && a.n > 3 && ceil(a.n / 2) > s.n && ceil(a.n / 2), t = h && go(b(h), h, tiny); return { ...(t ? { r: t, n: h } : s), need: a.n, tight: s.n }; }, draw = (b, r, i) => [...b.items, ...drawCols(D, b.c, r, i, b.x, b.y, b.u, b.h)], mm = (r) => (r.z * D.cap) / MM, upTo = (n) => Array.from({ length: n }, (_, i) => i + 1), none = () => { throw new UserError("One item is too long to fit. Make its name or price shorter."); };
  if (kind === "wall") {
    const [W, H] = big(d) ? [PH, PW * 2] : [PW, PH], b = (n, i) => board(d, W, H, { of: n > 1 && `${i ? i : n} / ${n}` }), q = first(upTo(40), (n) => b(n)); if (!q.r) none(); return { W, H, z: q.r.z, C: q.r.C, mm: mm(q.r), need: q.need, tight: q.tight, faces: q.n, sheets: q.n, pages: upTo(q.n).map((i) => draw(b(q.n, i), q.r, i - 1)), names: upTo(q.n).map((i) => (q.n > 1 ? `Sheet ${i} of ${q.n}` : "")) };
  }
  if (kind === "fold") {
    // Panels are numbered as they are read: 1 is the front, the last one the back. A sheet holds four: back and front outside, the next two inside.
    const W = PH / 2, H = PW, b = board(d, W, H, { bare: true }), few = rows.length < 7, list = few ? [1, 2, 3] : []; for (let s = 1; s < 21; s++) list.push(s * 4 - 2, s * 4 - 1); const q = first(list, () => b); if (!q.r) none(); const S = ceil((q.n + 1) / 4), N = S * 4, panel = (k) => (k === 1 ? cover(d, W, H, true) : q.n === 1 ? (k === 3 ? draw(b, q.r, 0) : k === 2 ? cover(d, W, H) : b.items) : k - 2 < q.n ? draw(b, q.r, k - 2) : k === N ? cover(d, W, H) : b.items), pages = [], names = [];
    for (let s = 0; s < S; s++) { const t = S > 1 ? `Sheet ${s + 1}, ` : ""; for (const [l, r, n] of [[N - 2 * s, 1 + 2 * s, "outside"], [2 + 2 * s, N - 1 - 2 * s, "inside"]]) { pages.push([...panel(l), ...shift(panel(r), W, 0)]); names.push(t + (s ? `pages ${l} and ${r}` : n === "outside" ? `${t ? "outside" : "Outside"}: back and front` : t ? "inside" : "Inside")); } }
    return { W: W * 2, H, z: q.r.z, C: q.r.C, mm: mm(q.r), need: q.need && ceil((q.need + 1) / 4), tight: q.tight && ceil((q.tight + 1) / 4), faces: q.n, sheets: S, pages, names, fold: true };
  }
  const [cx, cy, W, H] = d.per === 8 ? [4, 2, PH / 4, PW / 2] : d.per === 4 ? [2, 2, PW / 2, PH / 2] : [2, 1, PH / 2, PW], b = (n, i) => board(d, W, H, { of: n > 1 && `${i ? i : n} / ${n}` }), q = first(upTo(60), (n) => b(n)); if (!q.r) none(); const pw = W * cx, ph = H * cy, cuts = [...upTo(cx - 1).map((i) => line(W * i, 0, W * i, ph, "#9A9A9A", 0.4)), ...upTo(cy - 1).map((i) => line(0, H * i, pw, H * i, "#9A9A9A", 0.4))];
  return { W: pw, H: ph, z: q.r.z, C: q.r.C, mm: mm(q.r), need: q.need, tight: q.tight, faces: q.n, sheets: ceil(q.n / 2), pages: upTo(q.n).map((i) => { const f = draw(b(q.n, i), q.r, i - 1); return [...upTo(cx * cy).flatMap((k) => shift(f, ((k - 1) % cx) * W, floor((k - 1) / cx) * H)), ...cuts]; }), names: upTo(q.n).map((i) => (q.n > 1 ? `Side ${i} of ${q.n}` : "")), cards: cx * cy };
}
const SAMPLE = [["Hot drinks", ""], ["Tea", "10"], ["Masala chai", "15"], ["Coffee", "20/35"], ["Snacks", ""], ["Samosa", "15"], ["Bread pakora", "20"]].map(([t, p]) => ({ t, p }));

/* ---------- What is kept ---------- */
/** True for a list or a backup of this tool. “Clear this browser” asks the same in its own words. */
const fits = (v) => !!v && typeof v === "object" && v.app === KEY && Array.isArray(v.rows) && v.rows.every((r) => r && typeof r === "object" && typeof r.t === "string" && typeof r.p === "string");
function sound(v) { const d = EMPTY(); d.rows = v.rows.slice(0, MOST).map((r) => ({ t: r.t.slice(0, LONG[0]), p: r.p.slice(0, LONG[1]), ...(typeof r.o === "string" && { o: r.o }) })); for (const k of ["shop", "line", "note"]) if (typeof v[k] === "string") d[k] = v[k]; if (DESIGNS.some((x) => x.id === v.design)) d.design = v.design; if (LEAST[v.form]) d.form = v.form; if (Object.hasOwn(PAPER, v.paper)) d.paper = v.paper; if ([8, 4, 2].includes(v.per)) d.per = v.per; d.dark = v.dark === true; if ([1, 2].includes(v.small)) d.small = v.small; if (Number.isFinite(v.back)) d.back = v.back; return d; }

/* ---------- The page ---------- */
const FORMS = { wall: ["Wall list", "One large sheet", "Make the wall list"], fold: ["Table menu", "One sheet, folded once", "Make the table menu"], card: ["Small card", "Several on a sheet", "Make the small cards"] };
function mount(root) {
  let raw = null, unread = false, shut = false, gone = false; try { raw = localStorage.getItem(KEY); } catch { shut = true; } let v0; if (raw != null) { try { v0 = JSON.parse(raw); } catch { /* said below */ } unread = !fits(v0); }
  const d = raw != null && !unread ? sound(v0) : EMPTY(), m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  let ready = false, working = false, raf, view = d.rows.some((r) => clean(r.t)) ? "prices" : "items", open = null, msg = null, sheets = null, L0 = null; const lis = new Map(), filled = () => d.rows.some((r) => clean(r.t) || clean(r.p)), name = (r) => clean(r.t) || "this row", priced = () => d.rows.filter((r) => clean(r.t) && clean(r.p));
  const some = (v) => { const n = v.map((r) => `“${clean(r.t) || clean(r.p)}”`); return n.length < 3 ? n.join(" and ") : n.length < 5 ? n.slice(0, -1).join(", ") + " and " + n.at(-1) : `${n.slice(0, 3).join(", ")} and ${n.length - 3} more`; };

  /* A message stands where the work was done. undo: puts it back. firm: later typing does not make the undo unsafe. */
  const said0 = el("p.mn-said", { role: "status" }), top = el("div"), hush = () => { msg = null; said0.remove(); };
  function tell(t, undo, { at, firm, more } = {}) { msg = { firm, undo }; said0.replaceChildren(el("span", {}, t), ...[undo && el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo"), ...(more || [])].filter(Boolean)); const li = at && lis.get(at); if (li) li.after(said0); else (at === "raise" ? raiseBox : top)[at === "raise" ? "append" : "replaceChildren"](said0); requestAnimationFrame(() => said0.scrollIntoView({ block: "nearest" })); }

  /* 1. The list */
  const ol = el("ol.mn-list", { onfocusout: () => setTimeout(noticed) }), notes = el("div"), views = choice("What to change", [["prices", "Change prices"], ["items", "Change items"]], view, (v) => { view = v; open = null; draw(); showRaise(); noticed(); }), hint = el("p.small.mn-hint"), backAll = kb("Put them all back", () => { const t = day(), was = d.rows.filter((r) => r.o === t); was.forEach((r) => delete r.o); draw(); edited(); tell("They will be printed again.", () => { was.forEach((r) => (r.o = t)); draw(); edited(); }, { firm: true }); }), outNote = el("p.small", { role: "status" }), outBox = el("div.mn-out", { hidden: true }, outNote, backAll);
  const addB = kb("Add a row", () => { if (view !== "items") { view = "items"; views.set(view, true); showRaise(); } const l = d.rows.at(-1); if (!l || clean(l.t) || clean(l.p)) d.rows.push({ t: "", p: "" }); draw(); focus(d.rows.at(-1), "t"); });
  const area = el("textarea", { rows: "6", placeholder: "Hot drinks\nTea 10\nMasala chai 15", spellcheck: "false" }), useB = button("Add these to the list", async () => { if (!clean(area.value)) return area.focus(); await insert(area.value, d.rows.length); area.value = ""; pasteD.open = false; }, ".small"), dz = dropzone({ accept: ".csv,.tsv,.txt,.xlsx,.xlsm", label: "Choose a list", small: true, raw: true, onfiles: ([f]) => openList(f) }); dz.box.querySelector("p").textContent = "Excel or CSV. Or drop it here.";
  const pasteD = el("details.plus", {}, el("summary", {}, "Paste or open a whole list"), field("Paste it here", area, "One item on each line, with its price at the end. A line without a price becomes a heading."), el("p.acts", {}, useB), dz.box); pasteD.querySelector(".fld").classList.add("ar"); area.addEventListener("keydown", (e) => { if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) useB.click(); });
  const s1 = el("section.step", {}, el("h2", {}, "1. Your list"), views.box, top, hint, ol, el("p.acts", {}, addB), outBox, notes, pasteD);

  const focus = (r, k) => { const i = lis.get(r)?.querySelector(`[data-k="${k}"]`) || lis.get(r)?.querySelector("input"); if (i) { i.focus(); i.select?.(); } return !!i; };
  /** To the row above or below, in the same column. Headings have no price to change. */
  const walk = (r, k, by) => { let i = d.rows.indexOf(r) + by; while (d.rows[i] && k === "p" && view === "prices" && !clean(d.rows[i].p) && !lis.get(d.rows[i])?.querySelector("input")) i += by; return d.rows[i] ? focus(d.rows[i], k) : false; };
  function keys(e, r, k) {
    if (e.isComposing) return; if (e.key === "ArrowDown" || e.key === "ArrowUp") { if (walk(r, k, e.key === "ArrowDown" ? 1 : -1)) e.preventDefault(); return; } if (e.key !== "Enter") return; e.preventDefault();
    if (k === "t") return focus(r, "p"); const n = d.rows[d.rows.indexOf(r) + 1]; if (view === "prices") { if (!walk(r, "p", 1)) (seeB.offsetParent ? seeB : go).focus(); return; } if (n) return focus(n, clean(n.t) && clean(n.p) ? "p" : "t"); d.rows.push({ t: "", p: "" }); draw(); focus(d.rows.at(-1), "t");
  }
  async function pasted(e, r) { const t = e.clipboardData?.getData("text/plain") || ""; if (!/[\n\t]/.test(t.trim())) return; e.preventDefault(); const i = d.rows.indexOf(r); await insert(t, clean(r.t) || clean(r.p) ? i + 1 : i); }
  function draw() {
    const act = document.activeElement, had = act?.dataset?.k && [...lis].find(([, li]) => li.contains(act))?.[0], hk = act?.dataset?.k; if (view === "items" && !d.rows.length) for (let i = 0; i < 4; i++) d.rows.push({ t: "", p: "" }); lis.clear(); const t = day(), ph = !filled() ? [["Hot drinks", ""], ["Tea", "10"], ["Masala chai", "15"], ["Coffee", "20/35"]] : [];
    for (const r of view === "prices" ? d.rows.filter((r) => clean(r.t) || clean(r.p)) : d.rows) {
      const n = d.rows.indexOf(r) + 1, type = (k, at) => { const i = el("input", { type: "text", autocomplete: "off", enterkeyhint: "next", maxlength: String(LONG[k === "t" ? 0 : 1]), "data-k": k, oninput: () => { r[k] = i.value; look(r); edited(true); }, onkeydown: (e) => keys(e, r, k), ...at }); i.value = r[k]; return i; }, li = el("li");
      if (view === "prices") { const isHead = !clean(r.p) && !r.was; if (isHead) li.append(el("b.mn-head", {}, r.t)); else { r.was = true; const b = kb("Sold out", () => { if (r.o === day()) delete r.o; else r.o = day(); b.setAttribute("aria-pressed", String(r.o === day())); look(r); edited(); }, { "aria-pressed": String(r.o === t), "aria-label": `Sold out today: ${name(r)}`, "data-k": "o" }); li.append(el("span", {}, clean(r.t) || "(no name)"), type("p", { "aria-label": `Price of ${name(r)}` }), b); } }
      else {
        const q = ph[n - 1] || ["", ""], b = el("button.ib", { type: "button", "aria-label": `Move or take out row ${n}`, "aria-expanded": String(open === r), "data-k": "m", onclick: () => { open = open === r ? null : r; draw(); focus(r, "m"); } }, "⋯"); li.append(type("t", { "aria-label": `Item ${n}`, placeholder: q[0], onpaste: (e) => pasted(e, r) }), type("p", { "aria-label": `Price ${n}`, onblur: () => look(r) }), b); li.lastChild.previousSibling.dataset.ph = q[1];
        if (open === r) li.append(el("div.mn-more", {}, el("button.btn.ghost.small", { type: "button", "data-k": "up", disabled: n === 1, onclick: () => move(r, -1, "up") }, "Move up"), el("button.btn.ghost.small", { type: "button", "data-k": "down", disabled: n === d.rows.length, onclick: () => move(r, 1, "down") }, "Move down"), kb("Add a row above", () => { const x = { t: "", p: "" }; d.rows.splice(d.rows.indexOf(r), 0, x); open = null; draw(); focus(x, "t"); }), kb("Take it out", () => take(r))));
      } lis.set(r, li); look(r);
    }
    ol.replaceChildren(...lis.values()); ol.classList.toggle("mn-prices", view === "prices"); views.box.hidden = !filled(); say(hint, view === "prices" ? "Type over a price. Enter goes to the next one." : "Enter goes to the next box. A row without a price becomes a heading, such as Hot drinks."); if (msg && !said0.isConnected) hush(); if (had && lis.has(had) && !lis.get(had).contains(document.activeElement)) focus(had, hk);
  }
  /** A row that has words but no price is shown as the heading it will be. */
  function look(r) { const li = lis.get(r); if (!li) return; const p = li.querySelector('[data-k="p"]'), h = !!clean(r.t) && !clean(r.p); li.classList.toggle("mn-h", view === "items" && h && document.activeElement !== p); li.classList.toggle("mn-long", clean(r.p).length > 7); li.classList.toggle("mn-gone", r.o === day() && !h); if (p && view === "items") p.placeholder = h ? "Heading" : p.dataset.ph || "Price"; }
  function move(r, by, k) { const i = d.rows.indexOf(r); d.rows.splice(i, 1); d.rows.splice(i + by, 0, r); draw(); focus(r, lis.get(r).querySelector(`[data-k="${k}"]`).disabled ? "m" : k); edited(); }
  function take(r) { const i = d.rows.indexOf(r); d.rows.splice(i, 1); open = null; draw(); const near = d.rows[i - 1] || null; edited(); tell(`${clean(r.t) || clean(r.p) ? `“${name(r)}”` : "The empty row"} was taken out.`, () => { d.rows.splice(min(near ? d.rows.indexOf(near) + 1 : 0, d.rows.length), 0, r); draw(); edited(); focus(r, "t"); }, { at: near, firm: true }); said0.querySelector("button").focus({ preventScroll: true }); }
  async function insert(text, at) {
    let r = { rows: [], left: [] }; if (/\t/.test(text)) { const { csvRows } = await import("./office-in.js"); r = readGrid(csvRows(text.replace(/\r\n?/g, "\n"), "\t")); } else r.rows = readText(text); if (!r.rows.length) return; add(r, at);
  }
  /** Puts read rows into the list. at null: in place of all of it. */
  function add({ rows, left }, at, from = "") {
    const book = sheets, room = MOST - (at == null ? 0 : d.rows.filter((r) => clean(r.t) || clean(r.p)).length), over = rows.length - room; rows = rows.slice(0, max(0, room)); const cutOff = rows.filter((r) => r.t.length > LONG[0] || r.p.length > LONG[1]).length; rows = rows.map((r) => ({ t: r.t.slice(0, LONG[0]), p: r.p.slice(0, LONG[1]) })); const was = d.rows, had = filled(), heads = rows.filter((r) => !r.p).length, n = rows.length - heads, k = (q) => q.filter((r) => clean(r.t) || clean(r.p));
    d.rows = at == null ? rows : [...k(d.rows.slice(0, at)), ...rows, ...k(d.rows.slice(at))]; draw(); edited(); const undo = at == null ? () => { d.rows = was; draw(); edited(); } : () => { d.rows = d.rows.filter((r) => !rows.includes(r)); draw(); edited(); };
    tell(`${from}${plural(n, "item")}${heads ? ` and ${plural(heads, "heading")}` : ""} ${at == null && had ? "took the place of your list" : "added"}. Check the prices.${left.length ? ` Not used: ${left.join(", ")}.` : ""}${over > 0 ? ` A list can hold ${MOST} rows, so ${over} ${over === 1 ? "was" : "were"} left out.` : ""}${cutOff ? ` ${plural(cutOff, "very long row")} cut short.` : ""}`, undo, { firm: at != null, more: book?.all.filter(([q]) => q !== book.now).slice(0, 5).map(([q, g]) => el("button.lnk", { type: "button", onclick: () => { d.rows = was; sheets = { ...book, now: q }; add(readGrid(g), null, `From “${q}”: `); sheets = null; } }, `Use the sheet “${q}”`)) });
  }
  async function openList(x) {
    m.set(0.3, "Reading the list…"); try {
      const o = await import("./office-in.js"), b = new Uint8Array(await x.file.arrayBuffer()); sheets = null; let r;
      if (b[0] === 0x50 && b[1] === 0x4b) { const w = await o.xlsx(b); try { const all = w.sheets.filter((s) => !s.hidden && !s.empty).map((s) => [s.name, gridOf(s)]); if (!all.length) throw new UserError(`“${x.name}” has nothing in it.`); if (all.length > 1) sheets = { now: all[0][0], all }; r = readGrid(all[0][1]); } finally { w.free(); } }
      else if (/\.xls[xm]?$/i.test(x.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV, or copy the cells and paste them.");
      else { const t = o.decode(b), g = o.csvRows(t.replace(/\r\n?/g, "\n"), /\t/.test(t) ? "\t" : ""); r = /\.txt$/i.test(x.name) && !/\t/.test(t) ? { rows: readText(t), left: [] } : readGrid(g); }
      if (!r.rows.length) throw new UserError(`No items were found in “${x.name}”.`); m.done(); add(r, null, sheets ? `From “${sheets.now}”: ` : ""); sheets = null; pasteD.open = false;
    } catch (e) { m.fail(e); }
  }

  /* Raising all prices: nothing changes before the person has seen old and new */
  const by = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", "aria-label": "How much", oninput: () => showRaise(), onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); (raiseBox.querySelector(".mn-use") || by).focus(); } if (e.key === "Escape") { by.value = ""; showRaise(); } } }), cash = purse(usual()), unit = el("select", { "aria-label": "Amount or percent", onchange: () => showRaise() }, el("option", { value: "rs" }, cash.sign), el("option", { value: "pc" }, "%")), near = el("select", { onchange: () => showRaise() }, [["1", cash.code === "INR" ? "whole rupees" : `whole ${cash.name}`], ["5", `the nearest ${cash.show(5 * 10 ** cash.dec)}`], ["10", `the nearest ${cash.show(10 * 10 ** cash.dec)}`], ...(cash.dec ? [["0", cash.code === "INR" ? "paise, no rounding" : "no rounding"]] : [])].map(([v, t]) => el("option", { value: v }, t))), nearBox = field("Round to", near), table = el("div"), raiseBox = el("div.mn-raise", {}, el("div.mn-by", {}, el("b", {}, "Raise all by"), by, unit), nearBox, table); nearBox.classList.add("wide");
  let R = null; function showRaise() {
    raiseBox.hidden = view !== "prices" || !priced().length; nearBox.hidden = unit.value !== "pc" || !clean(by.value); const t = clean(by.value), typed = numberOf(t, { cur: "any", unit: "%" }), n = typed != null && typed < 1e6 && typed === +typed.toFixed(2) ? typed : NaN; R = null; if (msg && raiseBox.contains(said0) && t) hush(); if (!t) return table.replaceChildren(); if (!(n > 0) || (unit.value === "pc" && n > 500)) return table.replaceChildren(el("p.bad", { role: "alert" }, unit.value === "pc" ? "Type a percent from 0.01 to 500." : "Type an amount above 0, such as 2."));
    R = raised(priced(), { by: n, unit: unit.value, step: +near.value }); const ch = R.to.filter((x) => x.now !== x.was).length, sc = table.querySelector(".mn-tab")?.scrollTop || 0;
    table.replaceChildren(...[R.to.length > 0 && el("div.mn-tab", { tabindex: "0", role: "region", "aria-label": "Old and new prices" }, el("table.t", {}, el("thead", {}, el("tr", {}, el("th", {}, "Item"), el("th", {}, "Old"), el("th", {}, "New"))), el("tbody", {}, R.to.map((x) => el("tr", {}, el("td", {}, clean(x.r.t)), el("td", {}, x.was), el("td", {}, x.now === x.was ? "no change" : el("b", {}, x.now))))))),
      R.left.length > 0 && el("div.note", {}, el("p", {}, `Left as ${R.left.length === 1 ? "it is, because the price is" : "they are, because these prices are"} not one plain number. Change ${R.left.length === 1 ? "it" : "them"} by hand if needed.`), el("ul", {}, R.left.map((r) => el("li", {}, `${clean(r.t)}: ${clean(r.p)}`)))),
      el("p.acts", {}, ch > 0 && button("Use new prices", useRaise, ".small.mn-use"), kb("Not now", () => { by.value = ""; showRaise(); by.focus(); }))].filter(Boolean)); const s = table.querySelector(".mn-tab"); if (s) s.scrollTop = sc;
  }
  function useRaise() { const v = R.to.filter((x) => x.now !== x.was), left = R.left.length; v.forEach((x) => (x.r.p = x.now)); by.value = ""; draw(); edited(); tell(`${plural(v.length, "price")} changed.${left ? ` ${left} left as ${left === 1 ? "it was" : "they were"}.` : ""}`, () => { v.forEach((x) => { if (x.r.p === x.now) x.r.p = x.was; }); draw(); edited(); }, { at: "raise", firm: true }); said0.querySelector("button").focus({ preventScroll: true }); }
  s1.insertBefore(raiseBox, hint);

  /* What was noticed */
  function noticed() {
    const v = [], note = (t, ...b) => v.push(el("div.note", {}, el("p", {}, t), b.length > 0 && el("p.acts", {}, b))), rs = d.rows.filter((r) => clean(r.t) || clean(r.p)), alone = rs.filter((r, i) => clean(r.t) && !clean(r.p) && !(rs[i + 1] && clean(rs[i + 1].p))), bare = rs.filter((r) => !clean(r.t)), typing = lis.get(alone.at(-1))?.contains(document.activeElement);
    const lone = typing ? alone.slice(0, -1) : alone, to = (r, k) => () => { if (view !== "items") { view = "items"; views.set(view, true); draw(); showRaise(); } focus(r, k); }; if (lone.length) note(`No price for ${some(lone)}, so ${lone.length === 1 ? "it prints as a heading" : "they print as headings"} with nothing under ${lone.length === 1 ? "it" : "them"}.`, kb("Type the price", to(lone[0], "p")));
    if (bare.length && !lis.get(bare[0])?.contains(document.activeElement)) note(`The price ${some(bare)} has no item name, so it is not printed.`, kb("Type the name", to(bare[0], "t"))); if (ready) { const odd = rs.filter((r) => lacks(r.t + r.p).length); if (odd.length) note(`This device has no letters for ${some(odd)}, so empty boxes would be printed. Try another phone or computer.`); }
    const sig = v.map((x) => x.textContent).join("|"); if (notes.dataset.s !== sig) { notes.dataset.s = sig; notes.replaceChildren(...v); } const n = d.rows.filter((r) => r.o === day() && clean(r.t) && clean(r.p)).length; outBox.hidden = !n; if (n) say(outNote, `${plural(n, "item")} sold out today and not printed. Tomorrow ${n === 1 ? "it is" : "they are"} back in the list.`);
  }

  /* 2. Where it goes */
  const tile = (id, label, sub, on, fn, cls = "") => el("button.ct-pick" + cls, { type: "button", "aria-pressed": String(on), onclick: fn, "data-id": id }, el("canvas", { "aria-hidden": "true" }), el("b", {}, label), sub && el("small", {}, sub)), press = (box, id) => [...box.children].forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.id === id)));
  const forms = el("div.ct-picks.mn-forms", { role: "group", "aria-label": "Where it goes" }, Object.entries(FORMS).map(([k, [n, s]]) => tile(k, n, s, d.form === k, () => { d.form = k; press(forms, k); face(); edited(); }))), paper = choice("Paper", [["a4", "A4"], ["a3", "A3, twice as large"], ["letter", "US Letter"], ["tabloid", "Tabloid (11 x 17 inches), twice as large"]], d.paper, (v) => { d.paper = v; edited(); }), paper1 = paperPick(sheetOf(d), (v) => { if (v !== sheetOf(d)) d.paper = v; edited(); }), per = choice("Cards on a sheet", [[8, "8 on a sheet"], [4, "4 on a sheet"], [2, "2 on a sheet"]], d.per, (v) => { d.per = v; edited(); });
  const s2 = el("section.step", {}, el("h2", {}, "2. Where it goes"), forms, paper.box, paper1.box, per.box), face = () => { paper.set(d.paper, true); paper1.set(sheetOf(d), true); paper.box.hidden = d.form !== "wall"; paper1.box.hidden = d.form === "wall"; per.box.hidden = d.form !== "card"; };
  function drawForms() {
    const P = "#FFFFFF", G = "#8792BF", E = "#2546E8", W = "#DCE2FA", bars = (x, y, w, n, g, t) => Array.from({ length: n }, (_, i) => [F(rect(x, y + i * g, w * (i % 3 ? 0.52 : 0.62), t), G), F(rect(x + w * 0.8, y + i * g, w * 0.2, t), E)]).flat(), pics = { wall: [F(rect(0, 0, 300, 212), W), F(rect(88, 14, 124, 176), "#A9B4DD"), F(rect(84, 10, 124, 176), P), F(rect(100, 24, 92, 14), E), ...bars(100, 54, 92, 7, 18, 7), F(circ(146, 15, 3), "#C01F33")], fold: [F(rect(0, 0, 300, 212), W), F(rect(0, 168, 300, 44), "#C5CEF3"), F(poly([[150, 30], [236, 46], [236, 190], [150, 174]]), "#EEF1FF"), F(poly([[150, 30], [64, 46], [64, 190], [150, 174]]), P), ...[0, 1, 2, 3, 4, 5].flatMap((i) => [F(poly([[78, 70 + i * 18], [118, 63 + i * 18], [118, 69 + i * 18], [78, 76 + i * 18]]), G), F(poly([[128, 61 + i * 18], [140, 59 + i * 18], [140, 65 + i * 18], [128, 67 + i * 18]]), E), F(poly([[162, 60 + i * 18], [200, 67 + i * 18], [200, 73 + i * 18], [162, 66 + i * 18]]), G), F(poly([[210, 69 + i * 18], [224, 72 + i * 18], [224, 78 + i * 18], [210, 75 + i * 18]]), E)])], card: [F(rect(0, 0, 300, 212), W), F(rect(34, 24, 232, 164), P), ...[0, 1, 2, 3, 4, 5, 6, 7].flatMap((i) => { const x = 34 + (i % 4) * 58, y = 24 + (i > 3 ? 82 : 0); return [F(rect(x + 10, y + 10, 38, 7), E), ...bars(x + 10, y + 26, 38, 5, 10, 4)]; }), ...[1, 2, 3].map((i) => line(34 + i * 58, 24, 34 + i * 58, 188, G, 1)), line(34, 106, 266, 106, G, 1)] };
    for (const b of forms.children) { const c = b.querySelector("canvas"); c.width = 600; c.height = 424; paint(c.getContext("2d"), pics[b.dataset.id], {}, 2); }
  }

  /* 3. The look */
  const looks = el("div.ct-picks.tall.mn-looks", { role: "group", "aria-label": "Design" }, DESIGNS.map((x) => tile(x.id, x.name, "", d.design === x.id, () => { d.design = x.id; press(looks, x.id); edited(); }))), board0 = choice("Board", [[false, "Light board"], [true, "Dark board"]], d.dark, (v) => { d.dark = v; thumbs(); edited(); }), f = fields([["shop", "Shop name", "", 80], ["line", "Phone or address", "Printed under the name", 120], ["note", "Line at the bottom", "If you want one, such as your opening hours", 140]].map(([id, label, h]) => ({ id, label, hint: h, type: "text", def: d[id] })), (v, k) => { d[k] = v[k].slice(0, 160); edited(true); });
  const keepNote = el("p.small", { role: "status" }), file = el("input.vh", { type: "file", accept: ".json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const x = file.files[0]; file.value = ""; if (x) restore(x); } }), backB = kb("Back up", backup), wipeB = kb("Clear the list", wipe), odd = el("p.bad", { role: "alert", hidden: true }), said1 = el("p.mn-said", { role: "status", hidden: true });
  const s3 = el("section.step", {}, el("h2", {}, "3. The look"), looks, board0.box, el("p.small", {}, "A dark board uses a lot of ink."), f.box, el("div.mn-keep", {}, keepNote, el("p.acts", {}, backB, kb("Restore a backup", () => file.click()), wipeB, file), said1, odd));
  function thumbs() { if (!ready) return; for (const b of looks.children) { const p = layout({ ...EMPTY(), rows: SAMPLE.slice(0, 4), shop: "Tea stall", design: b.dataset.id, dark: d.dark, paper: "a4" }), c = b.querySelector("canvas"), k = 300 / p.W; c.width = 300; c.height = round(p.H * k); paint(c.getContext("2d"), p.pages[0], {}, k); } }

  /* The paper */
  const stage = el("div.ct-paper.mn-paper", { tabindex: "0", role: "group", "aria-label": "Preview" }), info = el("p.small", { role: "status" }), fit = el("div.mn-fit", { role: "status" }), side = el("section.step.ct-side", {}, el("h2", { tabindex: "-1" }, "Preview"), fit, stage, info), alert = el("div.mn-alert", { role: "alert", hidden: true });
  const seeB = button("See it", () => { side.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); side.firstChild.focus({ preventScroll: true }); }, ".ghost.mn-see"), go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }), plate = el("div.plate.work.ct-work.mn-work", {}, alert, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2, s3), side), el("section.step.run", {}, el("p.acts", {}, seeB, go), m.box)); root.append(plate, res);

  /* Keeping it. The list may be the only copy, so a list that could not be read is never written over. */
  const timers = {}; function soon(k, fn, ms) { clearTimeout(timers[k]); timers[k] = setTimeout(() => { timers[k] = 0; fn(); }, ms); }
  const packed = () => JSON.stringify({ app: KEY, v: 1, ...d, rows: d.rows.filter((r) => clean(r.t) || clean(r.p)).map(({ t, p, o }) => ({ t, p, ...(o && o === day() && { o }) })) });
  function keep() {
    if (unread || gone) return keepSay(); try { if (!filled() && !["shop", "line", "note"].some((k) => said(d, k))) localStorage.removeItem(KEY); else localStorage.setItem(KEY, packed()); shut = false; } catch { shut = true; } keepSay();
  }
  function keepSay() {
    const n = filled(); backB.hidden = wipeB.hidden = !n; say(keepNote, unread || gone ? "" : shut ? "This browser does not keep your list. Back it up before you close the page." : "Kept only in this browser, for next time. " + (!n ? "" : d.back ? `Last backup: ${new Date(d.back).toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" })}.` : "No backup yet."));
    alert.hidden = !(unread || gone); if (unread) alert.replaceChildren(el("p", {}, "The price list kept in this browser could not be read. It has not been changed, and nothing new is kept until you choose."), el("p.acts", {}, kb("Save what is there as a file", () => download(new Blob([raw], { type: "application/json" }), "price-list-unread.json")), kb("Start a new list", () => { unread = false; keep(); }), kb("Restore a backup", () => file.click())));
    if (gone) alert.replaceChildren(el("p", {}, "The price list was removed from this browser in another tab. What you see is now only on this page."), el("p.acts", {}, kb("Save a backup", backup), kb("Keep this list", () => { gone = false; keep(); if (shut) say(odd, "This page has stopped saving. Save a backup, then reload the page."); })));
  }
  addEventListener("pagehide", () => { if (timers.keep) keep(); });
  addEventListener("storage", (e) => { if (e.key !== KEY && e.key !== null) return; let now = null; try { now = localStorage.getItem(KEY); } catch { return; } if (now == null) { if (filled() && raw !== null) { clearTimeout(timers.keep); timers.keep = 0; gone = true; keepSay(); } return; } let v; try { v = JSON.parse(now); } catch { return; } if (!fits(v) || now === packed()) return; clearTimeout(timers.keep); timers.keep = 0; const was = { ...d }; gone = unread = false; all(sound(v)); tell("The list was changed in another tab, so this page shows the new one.", () => { all(was); edited(); }); });
  /** Takes over a whole saved list with its choices. */
  function all(v) { Object.assign(d, v); for (const k of ["shop", "line", "note"]) f.set(k, d[k]); press(forms, d.form); press(looks, d.design); per.set(d.per, true); board0.set(d.dark, true); open = null; view = filled() ? "prices" : "items"; views.set(view, true); face(); draw(); thumbs(); keepSay(); edited(false, true); }
  const tell1 = (t, undo) => { say(odd); said1.replaceChildren(...[el("span", {}, t), undo && el("button.lnk", { type: "button", onclick: () => { said1.hidden = true; undo(); } }, "Undo")].filter(Boolean)); said1.hidden = false; };
  function backup() { d.back = Date.now(); const n = `price-list-backup-${day()}.json`; download(new Blob([packed()], { type: "application/json" }), n); keep(); tell1(`Backup made: ${n}. Check that it is in your Downloads, and keep a copy on another device.`); }
  async function restore(x) {
    said1.hidden = true; say(odd); let v; try { v = JSON.parse((await x.text()).replace(/^\ufeff/, "")); } catch { /* said below */ } if (!fits(v)) return say(odd, `“${x.name}” is not a backup of a price list. Nothing was changed.`); const n = (r) => plural(r.filter((q) => clean(q.t) && clean(q.p)).length, "item");
    if ((filled() || unread) && !(await dialog("Replace the list in this browser?", el("p", {}, `In this browser: ${unread ? "a list that could not be read" : n(d.rows)}. In the backup: ${n(v.rows)}. The backup takes the place of what is here.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; const was = { ...d }, lost = unread; unread = gone = false; all(sound(v)); keep(); tell1(`Backup restored: ${n(d.rows)}.`, !lost && filled() && was.rows.some((r) => clean(r.t)) ? () => { all(was); keep(); } : null);
  }
  function wipe() { const was = { ...d }; clearTimeout(timers.keep); all(EMPTY()); keep(); tell1("The list was cleared from this browser. Backups and saved PDFs stay where they are.", () => { all(was); keep(); }); }

  /* Showing */
  const letters = async () => { if (ready && HINDI.test(d.rows.map((r) => r.t + r.p).join() + d.shop + d.line + d.note)) { await needHindi(designOf(d).head === "hand").catch(() => {}); } memo.clear(); };
  /** typed: only words changed, so an undo that would lose them goes away. */
  function edited(typed, quiet) { if (typed && msg && !msg.firm) hush(); said1.hidden = said1.hidden || !!typed; if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working) m.done(); busy(filled()); showRaise(); noticed(); views.box.hidden = !filled(); if (!quiet) soon("keep", keep, 400); label(); cancelAnimationFrame(raf); if (typed) soon("show", show, 180); else raf = requestAnimationFrame(show); }
  const label = () => { const n = shown(d).length; go.disabled = working || !ready || !n; go.textContent = n ? FORMS[d.form][2] : filled() ? "Nothing to print" : "Write the list first"; seeB.disabled = !filled(); }, real = () => (shown(d).length ? d : { ...d, rows: SAMPLE });
  let seq = 0; async function show() {
    if (!ready) return; const me = ++seq; await letters(); if (me !== seq) return; let p; try { p = L0 = layout(real()); } catch (e) { stage.replaceChildren(); fit.replaceChildren(el("p.bad", {}, e instanceof UserError ? e.message : "This list could not be laid out.")); go.disabled = true; if (!(e instanceof UserError)) console.error(e); return say(info); }
    const w = stage.clientWidth - 24, tall = matchMedia("(min-width:900px)").matches ? max(300, innerHeight * 0.66) : 1e4, k = min(w / p.W, tall / p.H); if (!(k > 0)) return; const r = min(3, max(1.5, devicePixelRatio || 1)) * k;
    stage.replaceChildren(...p.pages.map((items, i) => { const c = el("canvas", { role: "img", "aria-label": `${FORMS[d.form][0]}${p.names[i] ? ", " + p.names[i] : ""}` }), W = round(p.W * r); c.width = W; c.height = round(p.H * r); c.style.width = p.W * k + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, {}, r); if (p.fold) { g.setTransform(1, 0, 0, 1, 0, 0); g.setLineDash([7, 6]); g.lineWidth = 1.5; g.strokeStyle = "#8A8A8A"; g.beginPath(); g.moveTo(W / 2, 0); g.lineTo(W / 2, c.height); g.stroke(); } return el("figure", {}, c, p.names[i] && el("figcaption", {}, p.names[i])); })); fits0(p); label();
  }
  /** Too long for one sheet: more sheets or smaller letters, both as buttons. */
  function fits0(p) {
    const wall = d.form === "wall", card = d.form === "card", smp = !shown(d).length, need = p.need || p.faces, many = need > p.tight, half = !p.fold && need > 3 && ceil(need / 2) > p.tight ? ceil(need / 2) : 0, v = [], mm = p.mm.toFixed(p.mm < 5 ? 1 : 0), far = floor((p.mm / 3) * 2) / 2, had = fit.contains(document.activeElement) && document.activeElement.dataset.k, B = (k, t, on, fn) => kb(t, fn, { "aria-pressed": String(on), "data-k": k });
    const says = (n) => (card ? (n === 1 ? "one side of the card" : n === 2 ? "both sides of the card" : `${ceil(n / 2)} cards`) : plural(n, "sheet"));
    if (!smp && many) { v.push(el("p", {}, `This needs ${says(need)}, or smaller letters.`), el("p.acts", {}, B("s", card ? (need === 2 ? "Use both sides" : `Make ${says(need)}`) : `Use ${says(need)}`, !d.small, () => { d.small = 0; edited(); }), half > 0 && B("h", `Use ${says(half)}`, d.small === 2, () => { d.small = 2; edited(); }), B("m", `Smaller letters${p.tight === 1 ? (card ? ", one side" : ", 1 sheet") : `, ${says(p.tight)}`}`, !!d.small && !(half && d.small === 2), () => { d.small = 1; edited(); }), wall && !big(d) && kb(`Use ${d.paper === "a4" ? "A3" : "Tabloid"} paper`, () => { d.paper = d.paper === "a4" ? "a3" : "tabloid"; face(); edited(); }), card && d.per > 2 && kb(`Larger cards, ${d.per / 2} on a sheet`, () => { d.per /= 2; per.set(d.per, true); edited(); }))); }
    fit.replaceChildren(...v); if (had) (fit.querySelector(`[data-k="${had}"]`) || stage).focus({ preventScroll: true });
    say(info, smp ? (filled() ? "Nothing is left to print, so this is a sample." : "This is a sample. Write your list to see it here.") : wall ? `The figures are ${mm} mm tall. ${far >= 1 ? `Most people can read that from about ${far} ${far === 1 ? "metre" : "metres"}.` : "That can be read only from close by."}` : `The figures are ${mm} mm tall.${p.mm < 1.6 ? " That is very small. Print one and try to read it." : ""}`);
  }
  let wide0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making the file */
  async function run() {
    if (working) return; working = true; plate.inert = true; label(); m.set(0.05, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); let b, p, err; try { await letters(); p = layout(d); b = await makePdf({}, { W: p.W, H: p.H, fixed: [], each: (q) => q.items, title: `${said(d, "shop") || "Price list"} - ${FORMS[d.form][0].toLowerCase()}` }, p.pages.map((items) => ({ name: "", items })), new Map(), (i) => m.set(i / p.pages.length, `Page ${i} of ${p.pages.length}`)); m.done(); } catch (e) { err = e; } working = false; plate.inert = false; label(); if (err) { m.fail(err); go.focus(); return; }
    const n = shown(d).filter((r) => r.p).length, hid = d.rows.filter((r) => r.o === day() && clean(r.t) && clean(r.p)).length, size = PAPER[d.form === "wall" ? d.paper : sheetOf(d)], two = p.pages.length > 1, B = (t) => el("b", {}, t);
    const how = p.fold ? [B(`Print on both sides of ${size}, and choose “flip on short edge”.`), ` Then ${p.sheets > 1 ? "put each sheet inside the one before it and fold them" : "fold it"} down the middle, with the front outside. If your printer prints one side only, print page 1, put the paper back and print page 2. Try one sheet first.`] : p.cards ? [B(two ? `Print on both sides of ${size}, and choose “flip on ${p.W > p.H ? "short" : "long"} edge”.` : `Print on ${size} at actual size.`), " Thick paper is best. Cut along the grey lines."] : [B(`Print on ${size} at actual size.`), p.W > 800 ? ` Most home printers take ${PAPER[sheetOf(d)]} only. A print shop can print ${size}.` : two ? " Hang the sheets side by side." : " If the edges are cut off, choose Fit to page."];
    results(res, [out(`${safe(said(d, "shop") || "Price list", "list")} - ${FORMS[d.form][0].toLowerCase()}.pdf`, b)], { note: `${plural(n, "item")} on ${p.cards ? `${p.cards} cards a sheet` : plural(p.sheets, "sheet")}.${hid ? ` ${plural(hid, "item")} sold out today ${hid === 1 ? "is" : "are"} not on it.` : ""}`, html: el("p.note", {}, how) }); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  draw(); face(); busy(filled()); showRaise(); label(); keepSay(); drawForms(); (async () => { await start(); ready = true; await letters(); thumbs(); noticed(); await show(); label(); root.dataset.menu = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  /** From the desk: an Excel or CSV list, or a backup. */
  return { take(fs) { const x = [...fs]; const j = x.find((q) => /\.json$/i.test(q.name)); if (j) restore(j); else { pasteD.open = true; dz.take(x); } } };
}
/** For checks: the page as drawing items, and how text and prices are read. */
export { layout, readText, readGrid, raised, number, fits };
export default { "price-list": { mount } };
