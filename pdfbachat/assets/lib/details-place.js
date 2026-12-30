// "Use my details" in Edit PDF: puts the values someone keeps in this browser on a form that has no boxes to type in. Tap a value and then the page, or let the page be searched for "Name: ____" and the like.
// What lands on the page is an ordinary text of the editor. Used by editor.js only.
import { el, plural, drawn, render, isRtl, readOrder } from "./core.js";
import { people, active, use, filled, valueOf, dateText, onDetails, secret, FIELDS, GROUPS } from "./details.js";
import { keyFor } from "./details-match.js";
import { spans, letters } from "./editor.js";
import { lineNear, fromRight, touched, again } from "./steps-by.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), MOST = 40, LEAST = 7, DOTS = "••••••", whom = (before) => (people().length > 1 ? `${before} ${active().who}` : ""); // named only when there is a choice
const cap = (t) => t.y - t.size * 0.74, foot = (t) => t.y + t.size * 0.22; // the top and the bottom of printed words
const hits = (t, x, y, x2, y2) => t.x < x2 - 0.5 && t.x2 > x + 0.5 && cap(t) < y2 - 0.5 && foot(t) > y + 0.5;

/* ---------- What is on the page: words, rules, cells and letter boxes, in points from the top left as seen ---------- */
const FILL = /\s{3,}|\s*(?:[_\u2017\uFF3F]\s?){2,}|\s*(?:[.\u00B7\u2024]\s?){4,}|\s*(?:[\u2026\u2025]\s?){2,}|\s*(?:[-\u2013]\s?){6,}/g, ONLY = /^\s*[_\u2017\uFF3F\u2026]+\s*$/;
function pieces(its) {
  const words = [], fills = [];
  for (const i of its) {
    if (i.ang || !i.s.trim()) continue; const at = spans(i); let k = 0;
    const put = (a, b, list) => { while (a < b && /\s/.test(i.s[a])) a++; while (b > a && /\s/.test(i.s[b - 1])) b--; if (a >= b) return; const [p, q] = at(a, b); list.push({ s: i.s.slice(a, b), x: i.x + Math.min(p, q), x2: i.x + Math.max(p, q), y: i.y, size: i.size, bold: i.bold }); };
    if (ONLY.test(i.s)) { put(0, i.s.length, fills); continue; }
    for (const m of i.s.matchAll(FILL)) { put(k, m.index, words); if (m[0].trim()) put(m.index, m.index + m[0].length, fills); k = m.index + m[0].length; }
    put(k, i.s.length, words);
  }
  fills.sort((a, b) => Math.round(a.y - b.y) || a.x - b.x); const res = [];
  for (const f of fills) { const l = res.at(-1); if (l && Math.abs(l.y - f.y) < 2 && f.x - l.x2 < f.size * 0.6) l.x2 = Math.max(l.x2, f.x2); else res.push({ ...f }); }
  return { words, fills: res };
}
/** Pieces of one straight rule become one. */
function joined(l) {
  const res = [], s = [...l].sort((a, b) => a.p - b.p || a.a - b.a);
  for (const q of s) { let m = null; for (let i = res.length - 1; i >= 0 && q.p - res[i].p < 0.9; i--) if (q.a - res[i].b < 2 && res[i].a - q.b < 2) { m = res[i]; break; } if (m) { m.a = Math.min(m.a, q.a); m.b = Math.max(m.b, q.b); m.soft &&= q.soft; } else res.push({ ...q }); }
  return res;
}
/** The drawn page in shades of grey. Without the words when they are known already. */
async function shade(p, k, noText) {
  const c = await render(p.js, { scale: k, noText, max: 4e6 }), W = c.width, H = c.height, d = c.getContext("2d").getImageData(0, 0, W, H).data, lum = new Uint8Array(W * H), tone = new Uint32Array(256); k = W / p.w;
  for (let i = 0; i < lum.length; i++) tone[(lum[i] = (d[i * 4] * 3 + d[i * 4 + 1] * 6 + d[i * 4 + 2]) / 10)]++; c.width = 0;
  const paper = tone.indexOf(Math.max(...tone));
  return { W, H, k, lum, paper, /** How much of a place is taken, 0 to 1. A pale tint counts as paper. */ ink(x, y, x2, y2) {
    const X = clamp(Math.floor(x * k), 0, W - 1), X2 = clamp(Math.ceil(x2 * k), X + 1, W), Y = clamp(Math.floor(y * k), 0, H - 1), Y2 = clamp(Math.ceil(y2 * k), Y + 1, H), t = new Uint32Array(256); let n = 0;
    for (let r = Y; r < Y2; r++) for (let q = X; q < X2; q++) t[lum[r * W + q]]++; const own = t.indexOf(Math.max(...t)); if (paper - own > 70) return 1; for (let q = 0; q < 256; q++) if (Math.abs(q - own) > 45) n += t[q]; return n / ((X2 - X) * (Y2 - Y));
  } };
}
/** The rules of a scan, found in its picture. */
function seenLines({ W, H, k, lum, paper }) {
  const h = [], v = [], dark = (x, y) => paper - lum[y * W + x] > 60;
  const scan = (n, m, at, least, put) => {
    let old = [];
    for (let r = 0; r <= n; r++) {
      const now = []; let a = -1, e = -1; for (let q = 0; r < n && q <= m; q++) { if (q < m && at(q, r)) { if (a < 0) a = q; e = q; } else if (a >= 0 && (q === m || q - e > 2 * k)) { if (e - a > least * k) now.push([a, e]); a = -1; } }
      for (const w of now) { const o = old.find((o) => Math.min(o.b, w[1]) - Math.max(o.a, w[0]) > 0.6 * (w[1] - w[0])); if (o) { o.a = Math.min(o.a, w[0]); o.b = Math.max(o.b, w[1]); o.e = r; } else old.push({ a: w[0], b: w[1], r, e: r }); }
      old = old.filter((o) => { if (o.e === r) return true; if (o.e - o.r < 3 * k) put({ p: (o.r + o.e + 1) / 2 / k, a: o.a / k, b: o.b / k }); return false; });
    }
  };
  scan(H, W, (q, r) => dark(q, r), 30, (l) => h.push(l)); scan(W, H, (q, r) => dark(r, q), 14, (l) => v.push(l)); return { h, v };
}
/** Rows of boxes for one letter each. */
function combs(h, v, words) {
  const cut = v.flatMap((l) => { if (l.b - l.a > 400) return []; const at = [l.a, ...h.filter((q) => q.a <= l.p + 1.5 && q.b >= l.p - 1.5 && q.p > l.a + 2 && q.p < l.b - 2).map((q) => q.p).sort((a, b) => a - b), l.b]; return at.slice(1).map((b, i) => ({ p: l.p, a: at[i], b })); }).filter((l) => l.b - l.a > 5 && l.b - l.a < 42);
  const bands = []; for (const l of cut) { const b = bands.find((q) => Math.abs(q.b - l.b) < 2 && Math.abs(q.a - l.a) < 2); if (b) b.p.push(l.p); else bands.push({ a: l.a, b: l.b, p: [l.p] }); }
  const res = [];
  for (const b of bands) {
    if (b.p.length < 3) continue; const p = b.p.sort((x, y) => x - y).filter((x, i, l) => !i || x - l[i - 1] > 0.8), end = (x, d) => v.find((l) => Math.abs(l.p - x) < 2.5 && l.a < b.b - 3 && l.b > b.b - 3 && (l.p - p.at(d > 0 ? -1 : 0)) * d > 0);
    const w0 = p.slice(1).map((x, i) => x - p[i]).filter((w) => w > 7).sort((x, y) => x - y), w = w0[w0.length >> 1]; if (!w || w > 36 || w > (b.b - b.a) * 3.2) continue;
    const l0 = end(p[0] - w, -1), l1 = end(p.at(-1) + w, 1); if (l0) p.unshift(l0.p); if (l1) p.push(l1.p); // ticks inside a frame: the sides belong to the frame
    let row = []; const done = () => { if (row.length >= 4) { const x = row[0].x, x2 = row.at(-1).x2; res.push({ y: Math.min(b.a, ...(b.b - b.a < 12 ? h.filter((q) => q.p < b.a + 1.5 && q.p > b.b - 32 && q.a < x + 2 && q.b > x2 - 2).slice(-1).map((q) => q.p) : [])), y2: b.b, cells: row, x, x2 }); } row = []; };
    for (let i = 1; i < p.length; i++) { const x = p[i - 1], x2 = p[i], d = x2 - x; if (Math.abs(d - w) < Math.max(1.6, w * 0.1)) { if (row.length && x - row.at(-1).x2 > w * 2.3) done(); row.push({ x, x2 }); } else if (d > w * 2.3) done(); } done();
  }
  for (const c of res) for (const t of words.filter((t) => hits(t, c.x, c.y, c.x2, c.y2))) if (/^[\s/.\-–]+$/.test(t.s)) c.cells = c.cells.filter((q) => (t.x + t.x2) / 2 < q.x || (t.x + t.x2) / 2 > q.x2); else c.full = true;
  return res.filter((c) => c.cells.length > 3);
}
/** The box of a table, or a box of its own, around a point. null outside, or in one as large as a frame around everything. */
function cellAt(G, x, y) {
  let l = null, r = null, t = null, b = null; for (const q of G.v) if (q.a <= y + 1 && q.b >= y - 1) { if (q.p <= x + 0.5 && (!l || q.p > l.p)) l = q; if (q.p > x + 0.5 && (!r || q.p < r.p)) r = q; } if (!l || !r) return null;
  for (const q of G.h) if (q.a <= x + 1 && q.b >= x - 1) { if (q.p <= y && (!t || q.p > t.p)) t = q; if (q.p > y && (!b || q.p < b.p)) b = q; } if (!t || !b || b.p - t.p > 150 || b.p - t.p < 8) return null;
  return { x: l.p, x2: r.p, y: t.p, y2: b.p };
}
/** Everything about one page. look: also at the picture of it, for the search. */
async function read(v, p, look) {
  const G = (p.mp ||= await (async () => { const t = await v.text(p), d = await drawn(p.js), n = t.items.reduce((s, i) => s + i.s.trim().length, 0), up = t.items.reduce((s, i) => s + (i.ang ? 0 : i.s.trim().length), 0); return { ...pieces(t.items), d, n, side: n > 12 && up < n * 0.3, pic: d.pics.some((q) => (q.x2 - q.x) * (q.y2 - q.y) > p.w * p.h * 0.5), w: p.w }; })());
  if (!G.h || (G.pic && !G.px && look)) {
    let { h, v: w } = G.d; if (G.pic && G.n > 12 && look) { const s = seenLines(await shade(p, 2, false)); h = h.concat(s.h); w = w.concat(s.v); G.px = true; }
    G.h = joined(h); G.v = joined(w); G.combs = combs(G.h, G.v, G.words); const inComb = (l) => G.combs.some((c) => l.p > c.y - 2 && l.p < c.y2 + 2 && l.a < c.x2 && l.b > c.x);
    // Places to write on: rules, and rows of _ or dots. p is the top of the ink
    G.lines = [...G.h.filter((l) => !l.soft && l.b - l.a > 24 && !inComb(l)).map((l) => ({ ...l })), ...G.fills.filter((f) => f.x2 - f.x > 7).map((f) => ({ p: f.y + f.size * (/[_\u2017\uFF3F]/.test(f.s) ? 0.08 : /[-\u2013]/.test(f.s) ? -0.2 : -0.12), a: f.x, b: f.x2, y: f.y, fill: true }))].sort((a, b) => a.p - b.p);
  }
  if (look && !G.dark) G.dark = await shade(p, 1.2, !G.pic); return G;
}

/* ---------- Labels and the empty places beside them ---------- */
const SEP = /^[\s:\uFF1A\-–—]+$/, OTHER = /nominee|guarantor|witness|referee|reference|introducer|dependen|emergency|spouse|father|mother|parent|guardian|child|नामांकित|नामिनी|गवाह|संदर्भ/i, OFFICE = /(office|official|bank|branch) use|for office|कार्यालय (उपयोग|प्रयोग)/i, PERM = /permanent|स्थायी|دائم/i, HOME = /^(line1|line2|city|district|state|pin|country|address)$/;
// Words of a part that somebody else fills in: the office, or the person who signs
const JOB = /designation|पदनाम|पदनाव/i, SEAL = /\bseal\b|\bstamp\b|(issuing|attesting|medical|competent|certifying|appointing) (authority|officer)|authority issuing|gazetted|principal|head ?master|registrar|magistrate|tehsildar|authori[sz]ed signatory|मुहर|मोहर|प्राधिकारी|प्रधानाचार्य|ختم/i, SIGN = /signature|\bsigned\b|sign here|हस्ताक्षर|توقيع/i, OWN = /candidate|applicant|student|\bmy\b|\byour\b|उम्मीदवार|अभ्यर्थी|आवेदक|छात्र/i, SELF = /^(dob|day|month|year|age|father|mother|spouse|guardian|gender|birthplace|nation|marital|blood|aadhaar|pan|passport|voter|licence|degree)$/;
/** Marks the labels of such a part with auth. */
function others(G, segs, keys) {
  const words = segs.map((s) => s.s).join(" "), vouch = /certif(y|ied) that|\bcertificate\b|प्रमाणित/i.test(words), start = segs.find((s) => /certif(y|ied) that|प्रमाणित/i.test(s.s))?.y ?? 0, same = (a, b) => a && b && Math.abs(a.x - b.x) < 1 && Math.abs(a.y - b.y) < 1, photo = (s) => s.C && segs.some((q) => same(q.C, s.C) && /photo/i.test(q.s));
  const seals = segs.filter((s) => SEAL.test(s.s) && s.s.length < 110 && !/should|shall|must|^note/i.test(s.s) && !photo(s));
  for (const L of keys) {
    if (OWN.test(L.s) || SELF.test(L.k)) continue;
    if (L.C) { const l = segs.filter((s) => same(s.C, L.C)); if (l.some((s) => seals.includes(s)) || (l.some((s) => JOB.test(s.s)) && l.some((s) => SIGN.test(s.s)))) { L.auth = true; continue; } }
    // The labels right above and below, as far as they can belong together: up to six, and not past one that asks about a person
    const col = segs.filter((s) => Math.abs(s.x - L.x) < 8 && s.x2 - s.x < G.w * 0.6).sort((a, b) => a.y - b.y), at = col.indexOf(L), near = [L];
    for (const d of [-1, 1]) for (let i = at + d, n = 0; col[i] && n < 6 && Math.abs(col[i].y - col[i - d].y) < Math.max(42, L.size * 3.6) && !SELF.test(col[i].k || "") && !(col[i].k && OWN.test(col[i].s)); i += d, n++) near.push(col[i]);
    const seal = near.some((s) => seals.includes(s)), job = near.some((s) => JOB.test(s.s)), sign = near.some((s) => SIGN.test(s.s));
    if ((job && (seal || sign)) || (vouch && L.y > start && (seal || seals.some((s) => s.y > start && Math.abs(s.y - L.y) < 45)))) L.auth = true;
  }
}

/* ---------- Gaps in a sentence: "certify that Mr./Ms. ____ son of ____" ---------- */
const HON = "(?:(?:shri|sri|sh|smt|kum|kumari|mr|mrs|ms|miss|dr)\\b[.\\s/,*]*)", REL = "(?:[sdwc]\\s*/\\s*o\\b\\.?|\\b(?:son|daughter|wife|ward)\\b)", KIN = new RegExp(`(${REL}(?:[\\s/,*\\-–]*${REL})*)[\\s*]*(of\\b)?[\\s*]*(?:late\\s+)?${HON}*$`, "i"), MRS = new RegExp(`(^|[^/\\w])${HON}+$`, "i");
/** -> the key a gap asks for, or "". was: the words before it since the last gap, next: the words after it. parent: the paper is about the parent of the person. */
function gapKey(was, next, parent) {
  if (/^\s*\(\s*name of (the )?(candidate|applicant|student)/i.test(next)) return "name"; if (/^\s*\(\s*name of (the )?state\b/i.test(next)) return "state";
  if (/^\s*\(\s*(name|nature)\b/i.test(next)) return "none"; const said = was.split(/[.;:]\s+(?=[A-Z0-9])/).at(-1); if (/scribe|nominee|witness|guarantor|his qualification/i.test(said)) return "";
  if (parent) return /(his|her|their)\s+(son|daughter|ward)[\s/]*(son|daughter|ward)?\s*$/i.test(was) ? "name" : KIN.test(was) || MRS.test(was) ? "none" : "";
  const kin = KIN.exec(was); if (kin && (kin[2] || /\/\s*o/i.test(kin[1]))) return /^[\s/]*(w\s*\/\s*o|wife)[\s.]*$/i.test(kin[1]) ? "spouse" : "father";
  if (/^\s*(\d+\s*[.)]\s*)?I\s*,?\s*$/.test(was)) return /^\s*(,|\(|son|daughter|s\/|d\/|a |am |do |hereby)/i.test(next) ? "name" : "";
  const m = MRS.exec(was); if (!m) return ""; if (/^\s*(father|mother)/i.test(next)) return "none"; const before = was.slice(0, m.index + m[1].length).trim();
  return /\b(of|to|by|before|from|with)\s*$/i.test(before) && !/(father|mother)[\s/*]*(father|mother)?[\s/*]*of\s*$/i.test(before) ? "none" : "name";
}
/** The gaps of a page with their words: [{l: the rule, was, next, y, x, x2, tail: the word before}]. */
function gaps(G) {
  const rows = [], toks = [...G.words.map((t) => ({ t, x: t.x, x2: t.x2, y: t.y, size: t.size })), ...G.lines.filter((l) => l.b - l.a > 20 && l.b - l.a < G.w * 0.8 && !cellAt(G, (l.a + l.b) / 2, l.p - 4)).map((l) => ({ l, x: l.a, x2: l.b, y: l.y ?? l.p - 1.5, size: 10 }))].sort((a, b) => a.y - b.y);
  for (const t of toks) { const r = rows.at(-1); if (r && Math.abs(r.y - t.y) < 4) r.l.push(t); else rows.push({ y: t.y, l: [t] }); }
  for (const r of rows) r.l.sort((a, b) => a.x - b.x); const res = [], close = (a, b) => a && b && b.y - a.y < 32;
  rows.forEach((r, i) => r.l.forEach((g, n) => {
    if (!g.l) return; const text = (row, k, d) => { const l = []; for (; row?.l[k]?.t; k += d) l[d < 0 ? "unshift" : "push"](row.l[k].t); return [l, k]; }; let [a, k] = text(r, n - 1, -1), [b, e] = text(r, n + 1, 1);
    if (k < 0 && close(rows[i - 1], r)) a = [...text(rows[i - 1], rows[i - 1].l.length - 1, -1)[0], ...a]; if (e >= r.l.length && close(r, rows[i + 1])) b = [...b, ...text(rows[i + 1], 0, 1)[0]]; const join = (l) => l.map((t) => t.s).join(" ");
    res.push({ l: g.l, was: join(a), next: join(b), y: g.y, x: Math.max(g.x, ...r.l.filter((q) => q.t && q.x < g.x + 2).map((q) => q.x2 + 7)), x2: Math.min(g.x2, ...r.l.filter((q) => q.t && q.x > g.x + 2).map((q) => q.x - 1)), tail: a.at(-1) });
  }));
  return res;
}
function segments(G) {
  const res = [], rows = [], seps = G.words.filter((t) => SEP.test(t.s));
  for (const t of G.words.filter((t) => !SEP.test(t.s)).sort((a, b) => a.y - b.y)) { const r = rows.at(-1); if (r && Math.abs(r[0].y - t.y) < 0.35 * Math.min(r[0].size, t.size)) r.push(t); else rows.push([t]); }
  for (const r of rows) { r.sort((a, b) => a.x - b.x); let s = null; for (const t of r) { if (s && t.x - s.x2 < 0.85 * t.size && !G.v.some((l) => l.p > s.x2 - 1 && l.p < t.x + 1 && l.a < t.y - 2 && l.b > t.y - 4)) { s.run.push(t); s.x2 = Math.max(s.x2, t.x2); } else res.push((s = { run: [t], x: t.x, x2: t.x2, y: t.y, size: t.size, bold: t.bold })); } }
  for (const s of res) { s.rtl = isRtl(s.run.map((t) => t.s).join(" ")); s.s = (s.rtl ? readOrder([...s.run].reverse()) : s.run).reduce((a, t, i, l) => a + (i && Math.max(t.x - l[i - 1].x2, l[i - 1].x - t.x2) > t.size * 0.16 ? " " : "") + t.s, ""); s.colon = /[:\uFF1A]\s*$/.test(s.s); s.end = s.rtl ? s.x : s.x2; }
  // A colon that stands alone, in a column of its own, belongs to the label before it.
  for (const c of seps) { const s = res.filter((s) => Math.abs(s.y - c.y) < 3 && (s.rtl ? s.x >= c.x2 - 2 && s.x - c.x2 < 200 : s.x2 <= c.x + 2 && c.x - s.x2 < 200)).sort((a, b) => Math.abs(a.end - c.x) - Math.abs(b.end - c.x))[0]; if (s) { s.end = s.rtl ? Math.min(s.end, c.x) : Math.max(s.end, c.x2); s.colon = true; } }
  return res.sort((a, b) => a.y - b.y || a.x - b.x);
}
/** The labels that keyFor knows, each with an empty place: [{k, s: the printed words, sp: the place, other: maybe somebody else's}]. */
function places(G) {
  const segs = segments(G), used = [], out = [], body = [...segs].map((s) => s.size).sort((a, b) => a - b)[segs.length >> 1] || 10, inks = G.words.filter((t) => !SEP.test(t.s)), left = Math.min(...segs.map((s) => s.x)), right = Math.max(...segs.map((s) => s.x2), G.w - left), keyed = new Set();
  const free = (x, y, x2, y2, but) => x2 - x > 5 && !inks.some((t) => !but?.includes(t) && hits(t, x, y, x2, y2)) && !used.some((u) => u.x < x2 - 1 && u.x2 > x + 1 && u.y < y2 - 1 && u.y2 > y + 1);
  const near = (y, size) => inks.filter((t) => Math.abs(t.y - y) < 0.75 * Math.max(size, t.size));
  /** The empty stretch beside a label, up to the next words. */
  const beside = (L) => { const r = near(L.y, L.size).filter((t) => !L.run.includes(t)); return L.rtl ? [Math.max(0, ...r.filter((t) => t.x2 <= L.end + 1).map((t) => t.x2 + 3)), L.end - 2] : [L.end + 2, Math.min(G.w, ...r.filter((t) => t.x >= L.end - 1).map((t) => t.x - 3))]; };
  const head = (l) => { const t = inks.filter((t) => t.y > l.p - 14 && t.y < l.p + 5); return t.some((t) => t.x2 <= l.a + 4 && l.a - t.x2 < (keyed.has(t) ? 230 : 40) && !G.lines.some((q) => q !== l && Math.abs(q.p - l.p) < 3 && q.a > t.x2 - 4 && q.b < l.a + 4)) || t.some((t) => t.x >= l.b - 4 && t.x - l.b < 40 && isRtl(t.s)); }; // this rule has a label of its own
  const line = (l, x, x2, L) => ({ x: x + 2, x2: x2 - 1, base: l.p - (l.fill ? 1.2 : 2), h: l.p - Math.max(l.p - 26, ...inks.filter((t) => !L.run.includes(t) && t.x < x2 && t.x2 > x && foot(t) < l.p - 6).map(foot), ...G.h.filter((q) => !q.soft && q.p < l.p - 6 && q.a < x2 && q.b > x).map((q) => q.p)) });
  /** Empty rules below the first, for a long address. */
  const more = (l0, sp, L) => { const all = [sp]; let p = l0.p; for (const l of G.lines) { if (l.p < p + 9 || all.length > 4) continue; if (l.p > p + 42) break; if (l.b < sp.x + 40 || l.a > sp.x2 - 40 || l.b - l.a < 90) continue; if (head(l) || !free(l.a, l.p - 9, l.b, l.p - 0.5)) break; all.push(line(l, l.a, l.b, L)); p = l.p; } return all; };
  const claim = (L, sp) => { L.sp = sp; for (const r of sp.lines ? sp.lines.map((l) => ({ x: l.x, x2: l.x2, y: l.base - 8, y2: l.base })) : sp.rows || [sp]) used.push(r); return true; };
  const boxed = (x, y, x2, y2, but) => (x2 - x > 26 && y2 - y > 8 && free(x + 1, y + 1, x2 - 1, y2 - 1, but) ? { x, y, x2, y2 } : null), long = (L) => /address|line1/.test(L.k), PRINTED = "letters are printed in its boxes";

  const PASS = [
    /* letter boxes, a rule or a cell in the same row */
    (L) => {
      const [a, b] = beside(L), mid = L.y - L.size * 0.35, C = L.C;
      const rows = (c) => { const l = [c]; while (l.length < 4) { const e = l.at(-1), q = G.combs.find((q) => !q.full && q.y > e.y2 - 3 && q.y < e.y2 + 16 && Math.abs(q.x - e.x) < 4 && free(q.x, q.y, q.x2, q.y2) && !segs.some((s) => Math.abs(s.y - (q.y + q.y2) / 2) < 8 && s.x2 <= q.x + 2)); if (!q) break; l.push(q); } return { rows: l }; }, take = (c) => (c.full ? ((L.why = PRINTED), false) : claim(L, rows(c)));
      let c = G.combs.filter((c) => c.y < mid + 6 && c.y2 > mid - 6 && (L.rtl ? c.x2 <= L.end + 4 && c.x2 > a - 4 : c.x >= L.end - 4 && c.x < b + 4) && !used.includes(c)).sort((p, q) => (L.rtl ? q.x2 - p.x2 : p.x - q.x))[0]; if (c) return take(c);
      c = G.combs.find((c) => c.y > L.y - 2 && c.y < L.y + 16 && (L.rtl ? Math.abs(c.x2 - L.x2) < 24 : Math.abs(c.x - L.x) < 24) && !used.includes(c)); if (c) return take(c);
      // __ / __ / ____
      const bits = G.lines.filter((l) => l.fill && Math.abs(l.y - L.y) < 3 && l.b - l.a < 60 && (L.rtl ? l.b <= L.end + 2 : l.a >= L.end - 2)).sort((p, q) => p.a - q.a); if (L.k === "dob" && bits.length > 2 && bits[2].b - bits[0].a < 190 && inks.every((t) => Math.abs(t.y - L.y) > 3 || t.x2 < bits[0].a + 1 || t.x > bits[2].b - 1 || /^[\s/.\-–]+$/.test(t.s))) return claim(L, { rows: [{ x: bits[0].a, x2: bits[2].b, y: L.y - L.size, y2: L.y + 1.5, base: L.y - 0.6, parts: bits.slice(0, 3).map((q) => [q.a, q.b]) }] });
      if (b - a > 14) for (const l of G.lines) { if ((C && !l.fill) || l.p < L.y - 0.3 * L.size || l.p > L.y + 0.8 * L.size + 2) continue; const x = Math.max(a, l.a), x2 = Math.min(b, l.b, ...G.v.filter((q) => q.p > x + 4 && q.a < l.p - 3 && q.b > l.p - 6).map((q) => q.p)); if (x2 - x < 24 || (L.rtl ? L.end - x2 : x - L.end) > 230 || !free(x, l.p - 8, x2, l.p - 0.5)) continue; const s = line(l, x, x2, L); return claim(L, { lines: long(L) ? more(l, s, L) : [s] }); }
      if (!C) return false; const x0 = L.rtl ? C.x : Math.max(a, C.x), x9 = L.rtl ? Math.min(b, C.x2) : C.x2, rest = (L.rtl ? b - Math.max(a, C.x) : Math.min(b, C.x2) - a) - 2;
      const N = cellAt(G, L.rtl ? C.x - 3 : C.x2 + 3, mid), next = N && Math.abs(N.y - C.y) < 9 && Math.abs(N.y2 - C.y2) < 9 && boxed(N.x, N.y, N.x2, N.y2);
      if (next && !(L.colon && rest > Math.max(90, (L.x2 - L.x) * 2.2))) return claim(L, next);
      if (N && !next && !L.colon) { const t = segs.filter((s) => s !== L && s.x > N.x - 1 && s.x2 < N.x2 + 1 && s.y > N.y && s.y < N.y2 + 1); L.doubt = t.length > 0 && !t.some((s) => s.k || s.colon); } // the cell beside it may be the answer already
      const wing = [L.x - C.x, C.x2 - L.x2]; if (!L.colon && !next && Math.min(...wing) > 7 && Math.abs(wing[0] - wing[1]) < (C.x2 - C.x) * 0.2) return false; // words in the middle of a cell are a heading
      const low = C.y2 - C.y > L.size * 2.3 + 4 && C.y2 - L.y > L.size * 1.35 && boxed(C.x + 1, L.y + L.size * 0.3, C.x2, C.y2, L.run); if (low && (!L.colon || C.y2 - C.y > L.size * 3 || rest < 90)) return claim(L, low);
      const D = cellAt(G, (C.x + C.x2) / 2, C.y2 + 5), same = D && Math.abs(D.x - C.x) < 3 && Math.abs(D.x2 - C.x2) < 3 && free(D.x + 1, D.y + 1, D.x2 - 1, D.y2 - 1), room = rest > 40 && (L.colon || !same); // a heading of a column has its place below
      if (room) { const r = boxed(x0, L.y - L.size * 0.95, x9, Math.min(C.y2, L.y + L.size * 0.6), L.run); if (r) return claim(L, { ...r, base: L.y }); } if (low) return claim(L, low);
      if (room || !same) return false; const E = cellAt(G, (D.x + D.x2) / 2, D.y2 + 5), list = E && Math.abs(E.x - D.x) < 3 && free(E.x + 1, E.y + 1, E.x2 - 1, E.y2 - 1); // two empty cells below a heading: a list of several people or years
      const d = !list && boxed(D.x, D.y, D.x2, D.y2); return d ? claim(L, d) : false;
    },
    /* a rule above or below the label */
    (L) => {
      if (L.C) return false; const on = (l) => !l.used && l.a < L.x + 24 && l.b > L.x2 - 24 && !head(l) && !(l.b - l.a > G.w * 0.6 && L.x2 - L.x < 60 && !l.fill && !/address|name|line1/.test(L.k));
      const up = G.lines.filter((l) => on(l) && cap(L) - l.p > -1.5 && cap(L) - l.p < 6 && l.a > L.x - 200).at(-1), down = G.lines.find((l) => on(l) && l.p > L.y + 10 && l.p < L.y + 3.2 * L.size + 6);
      const row = near(L.y, L.size).filter((t) => !L.run.includes(t)), lim = (l) => (L.rtl ? [Math.max(l.a, ...row.filter((t) => t.x2 < L.x - 4 && t.x2 > l.a).map((t) => t.x2 + 6)), l.b] : [l.a, Math.min(l.b, ...row.filter((t) => t.x > L.x2 + 4 && t.x < l.b).map((t) => t.x - 6))]);
      for (const l of [up, down]) { if (!l) continue; const [x, x2] = l === up ? [l.a, l.b] : lim(l); if (x2 - x < 40 || !free(x, l.p - 10, x2, l.p - 0.5)) continue; l.used = true; const s = line(l, x, x2, L); return claim(L, { lines: l === down && long(L) ? more(l, s, L) : [s] }); }
      return false;
    },
    /* only a colon and white paper */
    (L) => {
      if (!L.colon || L.C) return false; const [a, b] = beside(L), x = L.rtl ? Math.max(a, left) : a + 3, x2 = L.rtl ? b - 3 : Math.min(b, right); if (x2 - x < 70 || (long(L) && inks.some((t) => t.y > L.y + 4 && t.y < L.y + 1.7 * L.size && t.x < L.x2 && t.x2 > L.x))) return false;
      return free(x, L.y - L.size * 0.8, x2, L.y + L.size * 0.2) && claim(L, { lines: [{ x, x2, base: L.y, h: 16 }] });
    },
  ];
  for (const l of G.lines) l.used = false;
  for (const s of segs) { s.C = cellAt(G, (s.x + s.x2) / 2, s.y - s.size * 0.35); if (s.C && (s.C.x2 < s.x2 - 2 || s.C.x > s.x + 2)) s.C = null; }
  const ask = (t) => (t.length < 90 ? keyFor(t) || "" : "");
  for (const s of segs) {
    if (s.gone) continue; const mates = s.C ? segs.filter((q) => q !== s && q.C && Math.abs(q.C.x - s.C.x) < 1 && Math.abs(q.C.y - s.C.y) < 1) : []; // a label on two lines of one cell
    if (mates.length && mates.length < 3 && mates.every((q) => q.y > s.y && q.y - s.y < s.size * 3)) { const all = [s, ...mates], t = all.map((q) => q.s).join(" "), k = ask(t); if (k) { s.k = k; s.s = t; s.run = all.flatMap((q) => q.run); s.x = Math.min(...all.map((q) => q.x)); s.x2 = Math.max(...all.map((q) => q.x2)); s.end = s.rtl ? s.x : s.x2; s.y = mates.at(-1).y; s.colon ||= mates.some((q) => q.colon); mates.forEach((q) => (q.gone = true)); } }
    s.k ||= ask(s.s); if (!s.k) { const t = s.s.split(/[,;.:]\s+(?=\S)/).at(-1); if (t !== s.s && t.length > 2) s.k = ask(t); } if (s.k) s.run.forEach((t) => keyed.add(t));
  }
  // Sentences first: what they say about a gap counts for more than the one word before it
  const parent = /for (his|her|their)\s+(son|daughter|ward)/i.test(segs.map((s) => s.s).join(" ")), told = [];
  for (const g of gaps(G)) {
    const k = gapKey(g.was, g.next, parent); if (!k) continue; const s = segs.find((s) => s.run.includes(g.tail)); if (s && s.run.at(-1) === g.tail && /^(name|father|spouse|mother|guardian)$/.test(s.k || "") && !s.colon) s.k = ""; if (s?.k && k !== "none") continue;
    if (!free(g.x, g.l.p - 8, g.x2, g.l.p - 0.5)) continue; const L = { k, s: "", x: g.x, y: g.y, size: g.tail?.size || 10, run: [], look: true, told: true }; claim(L, { lines: [line(g.l, g.x, g.x2, L)] }); if (k !== "none") told.push(L);
  }
  const keys = segs.filter((s) => s.k && !s.gone); others(G, segs, keys); for (const L of keys) if (!L.auth && (SIGN.test(L.s) || (parent && !OWN.test(L.s)))) L.why = "-"; else if (JOB.test(L.s)) L.look = true;
  for (const f of PASS) for (const L of keys) if (!L.sp && !L.why && !L.auth) f(L); keys.push(...told); keys.sort((a, b) => a.y - b.y || a.x - b.x);
  // Whose part of the form is this? The nearest heading above says it.
  const heads = segs.filter((s) => !s.sp && !s.gone && s.s.length < 70 && (s.bold || s.size > body * 1.1 || (s.s === s.s.toUpperCase() && /[A-Z]{4}/.test(s.s)) || s.colon || (s.k && !s.why))), count = {};
  for (const L of keys) {
    if (L.auth) { out.push({ auth: true }); continue; } if (L.why === "-") continue; const part = heads.filter((h) => h.y < L.y - 2 && h.x < L.x + 12).sort((a, b) => b.y - a.y || b.x - a.x)[0]?.s || ""; if (OFFICE.test(part)) { out.push({ auth: true }); continue; } let k = L.k; if (HOME.test(k) && PERM.test(part)) k = "p" + k;
    if (!L.sp) { if (L.why) out.push({ k, s: L.s, y: L.y, why: L.why }); continue; } const n = (count[k] = (count[k] || 0) + 1); out.push({ k, s: L.s, x: L.x, y: L.y, size: L.size, sp: { ...L.sp, rtl: L.rtl }, other: n > 1 || L.doubt || L.look || (OTHER.test(part) && !/father|mother|spouse|guardian|sos/.test(k)) });
  }
  return out;
}

/* ---------- A value in a place ---------- */
/** What the form wants in letter boxes: numbers without spaces, else capitals. */
function forBoxes(k, v, n) {
  if (/^p?pin$/.test(k)) return letters(v.replace(/\s/g, "").toUpperCase()); const digits = v.replace(/\D/g, ""), num = /^(phone2?|sosphone|account|aadhaar)$/.test(k) || /^[\d\s+()\-/.]+$/.test(v);
  if (!num) return letters(/^(pan|passport|licence|voter|ifsc)$/.test(k) ? v.replace(/\s/g, "").toUpperCase() : k === "email" ? v : v.toUpperCase());
  return letters(/phone/.test(k) && digits.length > n && /^\s*(\+|0)/.test(v) ? digits.slice(-n) : digits);
}
const wordOrder = (s) => (/m\s*m\s*[/.\- ]*\s*d\s*d/i.test(s) ? "mdy" : /y\s*y\s*[/.\- ]*\s*m\s*m/i.test(s) ? "ymd" : "dmy");
/** -> the texts to add, or null when it does not fit. want: the size of the printed words beside it. */
function write(ed, p, { k, t, v, date, order = "dmy" }, sp, want) {
  const { color, fam, bold, italic } = ed.def.text, look = { t: "text", nm: t, p, color, fam, bold, italic, op: 1, align: "left" }, make = (text, size, x) => ed.fit({ w: 4, h: 4, x: 0, y: 0, ...look, text, size, ...x }), wide = (text, size) => make(text, size).w, r1 = (n) => Math.round(n * 10) / 10, put = (o, x, base) => ({ ...o, x, y: base - ed.foot(o) });
  if (sp.rows?.[0].parts) {
    if (!date) return null; const q = sp.rows[0], d = dateText(date, order, ""), cut = order === "ymd" ? [4, 6] : [2, 4], size = r1(clamp(want, 8, 13)); // __ / __ / ____
    const at = [d.slice(0, cut[0]), d.slice(cut[0], cut[1]), d.slice(cut[1])].flatMap((s, i) => { const [a, b] = q.parts[i], w = Math.min((b - a) / s.length, size * 0.62), x = a + (b - a - w * s.length) / 2; return [...s].map((_, j) => x + w * (j + 0.5)); }); return [put(make(d, size, { slots: at.map((a) => r1(a - q.x)) }), q.x, q.base)];
  }
  if (sp.rows) {
    const cells = sp.rows.map((c) => (sp.rtl ? [...c.cells].reverse() : c.cells)), n = cells[0].length, lines = []; let rest = date ? letters(n === 6 ? dateText(date, order, "").replace(order === "ymd" ? /^\d\d/ : /\d\d(?=\d\d$)/, "") : dateText(date, order, "")) : forBoxes(k, v, n);
    while (rest.length) { const c = cells[lines.length]; if (!c) return null; if (rest.length <= c.length) { lines.push(rest); break; } let e = c.length; if (rest[e] !== " ") while (e > 0 && rest[e - 1] !== " ") e--; if (e < 1) e = c.length; lines.push(rest.slice(0, e)); rest = rest.slice(e); while (rest[0] === " ") rest = rest.slice(1); }
    return lines.map((s, i) => { const c = sp.rows[i], q = cells[i], w = q[0].x2 - q[0].x, h = c.y2 - c.y, big = Math.min(h * 0.72, w * 0.95, 15), size = r1(clamp(big * Math.min(1, (w * 0.94) / Math.max(...s.map((c) => wide(c, big)))), 6, 15)); return put(make(s.join(""), size, { slots: q.map((b) => r1((b.x + b.x2) / 2 - c.x)) }), c.x, (c.y + c.y2) / 2 + size * 0.35); });
  }
  if (sp.lines) {
    const l0 = sp.lines[0], top = r1(clamp(Math.min(want, (l0.h || 20) * 0.8), LEAST, 14)), at = (s, size, l) => { const o = make(s, size); return put(o, sp.rtl ? l.x2 - o.w : l.x, l.base); }, W = l0.x2 - l0.x, one = wide(v, top);
    if (one <= W) return [at(v, top, l0)]; const thin = Math.floor((top * W * 10) / one) / 10; if (thin >= Math.min(8, top)) return [at(v, thin, l0)];
    if (sp.lines.length > 1) for (const size of [Math.min(top, 10), 9, 8, 7]) { if (size > top) continue; const w = v.split(/\s+/), l = []; for (const q of sp.lines) { let s = ""; while (w.length && wide((s ? s + " " : "") + w[0], size) <= q.x2 - q.x) s += (s ? " " : "") + w.shift(); if (s) l.push(at(s, size, q)); if (!w.length) return l; } }
    return thin >= LEAST ? [at(v, thin, l0)] : null;
  }
  const W = sp.x2 - sp.x - 6, H = sp.y2 - sp.y, top = r1(clamp(Math.min(want, H * 0.7), LEAST, 14)), o = make(v, top), at = (o) => (sp.rtl ? sp.x2 - 3 - o.w : sp.x + 3), mid = (sp.y + sp.y2) / 2;
  if (o.w <= W) return [put(o, at(o), sp.base ?? (H > 44 ? sp.y + 4 + top : mid + top * 0.35))]; const thin = Math.floor((top * W * 10) / o.w) / 10;
  if (thin >= Math.min(8, top) || (thin >= LEAST && H < 17)) { const n = make(v, thin); return [put(n, at(n), sp.base ?? mid + thin * 0.35)]; }
  for (let s = Math.min(top, 10); s >= LEAST; s -= 0.5) { const n = make(v, s, { fix: true, w: W, align: sp.rtl ? "right" : "left" }); if (n.h <= H - 1.5 && v.split(/\s+/).every((w) => wide(w, s) <= W)) return [{ ...n, x: sp.x + 3, y: sp.y + (H - n.h) / 2 }]; }
  return null;
}
/** The box around the letters themselves. */
const inkOf = (ed, o) => ({ x: o.x, x2: o.x + o.w, y: o.y + ed.foot(o) - o.size * 0.72, y2: o.y + o.h - o.size + ed.foot(o) });

/** The place under a tap. null: nothing there to write on. */
function under(G, a, need, rtl) {
  const c = G.combs.find((c) => !c.full && a.x > c.x - 4 && a.x < c.x2 + 4 && a.y > c.y - 4 && a.y < c.y2 + 4); if (c) return { rows: [c], rtl };
  const start = (x, x2) => { const w = Math.min(need, x2 - x), edge = Math.max(30, (x2 - x) * 0.2); return rtl ? [x, x2 - a.x < edge ? x2 : clamp(a.x, x + w, x2)] : [a.x - x < edge ? x : clamp(a.x, x, x2 - w), x2]; }; // near the start of a line means the start
  const C = cellAt(G, a.x, a.y), line = G.lines.filter((l) => a.x > l.a - 6 && a.x < l.b + 6 && l.p > a.y - 7 && l.p < a.y + 15 && (!C || l.fill)).sort((p, q) => Math.abs(p.p - a.y - 3) - Math.abs(q.p - a.y - 3))[0], y = line ? line.p : a.y;
  const row = G.words.filter((t) => t.y > y - (line ? 9 : 2) && cap(t) < y + (line ? -1 : 4)), cut = (x, x2) => start(Math.max(x, ...row.filter((t) => (t.x + t.x2) / 2 < a.x && t.x2 > x).map((t) => t.x2 + 2)), Math.min(x2, ...row.filter((t) => (t.x + t.x2) / 2 >= a.x && t.x < x2).map((t) => t.x - 2)));
  if (line) { const [x, x2] = cut(line.a, line.b); return x2 - x > 12 ? { lines: [{ x: x + 1.5, x2: x2 - 1, base: line.p - (line.fill ? 1.2 : 2), h: 20 }], rtl } : null; }
  if (!C) return null; const inn = G.words.filter((t) => !row.includes(t) && hits(t, C.x, C.y, C.x2, C.y2)), top = Math.max(C.y, ...inn.filter((t) => foot(t) < a.y).map(foot)), low = Math.min(C.y2, ...inn.filter((t) => cap(t) > a.y).map(cap)), [x, x2] = cut(C.x, C.x2); return x2 - x > 16 && low - top > 8 ? { x, x2, y: top, y2: low, rtl } : null;
}

/* ---------- The button and its list ---------- */
const link = (id, t) => el("a", { href: document.documentElement.dataset.base + id + "/", target: "_blank", rel: "noopener" }, t), name = (k) => FIELDS.find((f) => f.k === k)?.t || { address: "Whole address", paddress: "Whole permanent address", day: "Day of birth", month: "Month of birth", year: "Year of birth", age: "Age" }[k];
const QUIET = { preventScroll: true };
export function detailsTool() {
  let ed, v, cur = null, list = null, opened = null, busy = false, home; const shown = new Set(), ghosts = [];
  const btn = (t, f, cls = "", at = {}) => el("button.btn" + cls, { type: "button", onclick: f, ...at }, t), box = el("div.mp-box", { hidden: true, role: "region", "aria-label": "My details" }), voice = el("p.vh", { role: "status" }), tell = (t) => { voice.textContent = ""; setTimeout(() => (voice.textContent = t), 60); };
  const T = { name: "Use my details", how: "click", hint: "", open: () => (box.hidden ? open() : again(opened) || close()), place, props: () => [btn("Choose another", open, ".ghost.small")] };
  const show = (on) => { box.hidden = !on; ed.box.classList.toggle("mp-on", on); home.setAttribute("aria-expanded", String(on)); };
  const clear = () => { ghosts.splice(0).forEach((g) => g.remove()); list = null; }, close = (back = true) => { clear(); show(false); if (back) home.focus(QUIET); };
  function open() { ed.stopEdit(); clear(); shown.clear(); opened = touched(); if (ed.tool !== "select") ed.setTool("select"); show(true); draw(); (box.querySelector("button.mp-find") || box.querySelector("a"))?.focus(QUIET); if (innerHeight < 480 || box.getBoundingClientRect().top < 0) ed.box.scrollIntoView({ block: "start" }); }
  const top = (t, ...kids) => el("div.mp-top", {}, el("b", {}, t), ...kids, btn("Close", () => close(), ".ghost.small")), para = (...kids) => el("p.mp-p", {}, ...kids);
  const eye = (k, v, out) => { const b = el("button.lnk", { type: "button", "aria-label": `Show ${name(k)}`, "aria-pressed": String(shown.has(k)), onclick: () => { shown.has(k) ? shown.delete(k) : shown.add(k); const on = shown.has(k); b.textContent = on ? "Hide" : "Show"; b.setAttribute("aria-pressed", String(on)); out.textContent = on ? v : DOTS; paint(); } }, shown.has(k) ? "Hide" : "Show"); return b; };

  function draw() {
    const all = people(), me = active(), have = filled(me); if (me && valueOf(me, "pline1") && !me.same) have.push({ k: "paddress", t: name("paddress"), v: valueOf(me, "paddress"), g: "perm" });
    const who = all.length > 1 && el("label.pf", {}, el("span", {}, "Person"), el("select", { onchange: (e) => { use(e.target.value); shown.clear(); draw(); box.querySelector("select").focus(QUIET); } }, all.map((p) => el("option", { value: p.id, selected: p.id === me.id }, p.who || valueOf(p, "name")))));
    if (!have.length) return box.replaceChildren(top("My details", who || ""), para("Nothing is saved yet. Type your name, address and more once in ", link("my-details", "My details"), ", then come back here."));
    const groups = [...GROUPS, ["own", "Your own lines"]].map(([g, t]) => [t, have.filter((x) => x.g === g)]).filter(([, l]) => l.length);
    box.replaceChildren(top("My details", who || ""), el("div.mp-go", {}, btn("Find the places", find, ".small.mp-find"), el("p.small", {}, "Looks for words such as Name and Address with an empty place beside them. Nothing is written before you agree.")), para("Or tap a value, then tap the page."),
      ...groups.map(([t, l]) => el("div.mp-g", { role: "group", "aria-label": t }, l.map((x) => { const val = el("span", { dir: "auto" }, x.hide && !shown.has(x.k) ? DOTS : x.v); return el("div.mp-i", {}, el("button.mp-v", { type: "button", onclick: () => arm(x) }, el("small", {}, x.t), val), x.hide && eye(x.k, x.v, val)); }))), para(link("my-details", "Change my details")));
  }
  function arm(x) { cur = { ...x, date: x.k === "dob" ? active()?.f.dob : "" }; T.hint = `${x.t}${whom(" of")}: tap where it should go.`; clear(); show(false); ed.setTool("details"); tell(T.hint + " Or use the button Put one in the middle, then the arrow keys."); [...ed.box.querySelectorAll(".ed-prop .pr button")].at(-1)?.focus(QUIET); }

  const taken = (i, b) => ed.objs.some((o) => o.p === i && o.x < b.x2 - 0.5 && o.x + o.w > b.x + 0.5 && o.y + o.h * 0.15 < b.y2 && o.y + o.h * 0.85 > b.y), printed = (G, b) => G.words.some((t) => !SEP.test(t.s) && hits(t, b.x, b.y, b.x2, b.y2));
  /** A tap on the page, or mid: the button that needs no tap. That one looks for an empty line near the middle. */
  async function place(p, a, mid) {
    const c = cur; if (!c || busy) return; busy = true; let G = null; try { G = await read(v, p); } catch (e) { console.warn(e); } busy = false; if (cur !== c || ed.tool !== "details") return;
    const rtl = fromRight(c.v), near = G?.words.map((t) => [Math.abs(t.y - a.y) * 3 + Math.max(0, t.x - a.x, a.x - t.x2), t.size]).sort((x, y) => x[0] - y[0])[0], want = near && near[0] < 260 ? clamp(near[1], 10, 13) : ed.def.text.size, need = ed.fit({ ...ed.def.text, t: "text", text: c.v, size: want, w: 1 }).w + 3; let os = null;
    if (G && mid) { const spots = [...G.combs.filter((q) => !q.full).map((q) => ({ x: (q.x + q.x2) / 2, y: (q.y + q.y2) / 2 })), ...G.lines.map((l) => ({ x: l.a + 4, y: l.p - 5 }))].sort((x, y) => Math.abs(x.y - a.y) - Math.abs(y.y - a.y)); for (const q of spots) { if (Math.abs(q.y - a.y) * v.z > v.stage.clientHeight / 2) break; const sp = under(G, q, need, rtl), l = sp && write(ed, p.i, c, sp, want); if (l?.every((o) => { const b = inkOf(ed, o); return !printed(G, b) && !taken(p.i, b); })) { os = l; break; } } }
    else if (G) { const sp = under(G, a, need, rtl); if (sp) os = write(ed, p.i, c, sp, want); }
    if (!os) { const l = !mid && p.cv ? lineNear(p, rtl ? a.x - need : a.x, a.y, need) : null, far = need > p.w - 12, W = Math.min(need, p.w - 12), o = ed.fit({ ...ed.def.text, t: "text", nm: c.t, p: p.i, text: c.v, size: want, w: W, h: 9, ...(far && { fix: true }) }); os = [{ ...o, x: clamp(rtl ? a.x - o.w : a.x, 6, Math.max(6, p.w - o.w - 6)), y: (l != null ? l - 2 : a.y + want * 0.3) - ed.foot(o) }]; }
    os.forEach((o, i) => ed.add(o, { commit: i === os.length - 1 })); ed.setTool("select", true); ed.steps.see(); tell(`${c.t} is on the page.`); if (mid) v.box.querySelector(".ob.on")?.focus(QUIET);
  }

  /* ---------- Find the places ---------- */
  async function find() {
    const me = active(), from = v.n > MOST ? v.cur : 0, pages = v.pages.slice(from, from + MOST), run = (list = { l: [] }), say = para("Reading the page…"); box.replaceChildren(top("My details"), say); box.querySelector("button").focus(QUIET);
    const got = [], late = [], miss = new Set(), scans = [], sides = [], broken = [], full = new Set(); let boxes = false, words = 0, office = false;
    for (const p of pages) {
      if (pages.length > 1) say.textContent = `Reading page ${p.i + 1} of ${v.n}…`;
      try {
        const G = await read(v, p, true), { dark } = G; G.dark = null; if (list !== run) return;
        if (G.n < 12) { if (G.pic || G.d.pics.length || G.d.shapes.length > 20) scans.push(p.i + 1); continue; } words++; if (G.side) { sides.push(p.i + 1); continue; }
        boxes ||= (await p.js.getAnnotations().catch(() => [])).some((n) => n.subtype === "Widget" && n.fieldType === "Tx"); if (list !== run) return;
        const hid = (k) => secret(me.own.find((x) => x.k === k) || k); // also a line the person named, such as "Card number"
        for (const q of places(G)) {
          if (q.auth) { office = true; continue; } const val = valueOf(me, q.k), t = name(q.k) || q.s.replace(/[\s:*]+$/, ""); if (!val) { miss.add(t); continue; } if (q.why) { late.push(`${t}: ${q.why}`); continue; }
          const order = wordOrder(q.s), date = q.k === "dob" ? me.f.dob : "", os = write(ed, p.i, { k: q.k, t, v: date ? dateText(date, order) : val, date, order }, q.sp, clamp(q.size, 10, 13)); if (!os) { late.push(`${t}: too long for its place`); continue; }
          if (os.some((o) => taken(p.i, inkOf(ed, o)))) { full.add(t); continue; }
          if (!q.sp.rows && os.some((o) => { const b = inkOf(ed, o); return printed(G, b) || dark.ink(b.x, b.y, b.x2, q.sp.lines ? o.y + ed.foot(o) - 0.5 : b.y2) > 0.03; })) { late.push(`${t}: something is printed there`); continue; }
          got.push({ ...q, t, v: val, p: p.i, os, hide: hid(q.k), on: !hid(q.k) && !q.other });
        }
      } catch (e) { console.warn(e); broken.push(p.i + 1); }
    }
    const pg = (l) => `${l.length > 1 ? "Pages" : "Page"} ${l.length > 6 ? l.slice(0, 6).join(", ") + " and more" : l.join(", ")}`, one = v.n === 1, notes = [
      scans.length && para(one ? "This page is a picture" : scans.length > 1 ? `${pg(scans)} are pictures` : `${pg(scans)} is a picture`, ", so the words can not be read here. Make them readable first with ", link("ocr-pdf", "OCR PDF"), ". Or tap a value, then tap the page."),
      sides.length && para(`The words on ${one ? "this page" : pg(sides).toLowerCase()} run sideways. Turn it first with `, link("rotate-pdf", "Rotate PDF"), ", then open it again."),
      broken.length && para(`${pg(broken)} could not be read.`), boxes && para("This file has boxes to type in. ", link("fill-pdf-form", "Fill PDF form"), " fills those."),
      full.size > 0 && para(`Already filled on the page: ${[...full].slice(0, 4).join(", ")}${full.size > 4 ? " and more" : ""}. To change one, tap it on the page and press Delete first.`),
      miss.size && para(`Asked for, but not in your details: ${[...miss].slice(0, 8).join(", ")}.`), office && para("Left out: a part for the office or the person who signs."), late.length && para(`Left out. ${late.slice(0, 6).join(". ")}.`), v.n > MOST && para(`Only pages ${from + 1} to ${from + pages.length} were searched.`)].filter(Boolean);
    if (!got.length) { box.replaceChildren(top("My details"), full.size ? para(`Nothing new to place${whom(" for")}.`) : words > sides.length || !notes.length ? para(`No empty places were found for what you have saved${whom(" for")}. Tap a value, then tap the page.`) : "", ...notes, el("p.acts", {}, btn("Back to my details", () => { clear(); draw(); box.querySelector("button.mp-find")?.focus(QUIET); }, ".small"))); tell(box.querySelector(".mp-p")?.textContent || ""); return box.querySelector(".acts button").focus(QUIET); }
    list.l = got; list.notes = notes; review(); v.goto(got[0].p, got[0].y); tell(`${plural(got.length, "place")} found. Nothing is written yet.`); box.querySelector("input").focus(QUIET);
  }
  function review() {
    const l = list.l, on = () => l.filter((q) => q.on), go = btn("", () => accept(on()), ".small"), ask = el("b"), all = el("button.lnk", { type: "button", onclick: () => { const none = !on().length; for (const q of l) q.box.checked = q.on = none && !q.hide && !q.other; if (none && !on().length) for (const q of l) q.box.checked = q.on = true; list.sum(); } });
    list.sum = () => { const n = on().length; ask.textContent = n ? `Place ${n === 1 ? "this one" : `these ${n}`}${whom(" for")}?` : `Tick what to place${whom(" for")}`; go.textContent = n ? `Place ${n}` : "Place"; go.disabled = !n; all.textContent = n ? "Untick all" : "Tick all"; paint(); };
    box.replaceChildren(el("div.mp-top.mp-ask", {}, ask, all, go, btn("✕", () => close(), ".ghost.small", { "aria-label": "Close", title: "Close" })), el("ul.mp-l", {}, l.map((q) => {
      const val = el("span", { dir: "auto" }, q.hide && !shown.has(q.k) ? DOTS : q.v); q.box = el("input", { type: "checkbox", checked: q.on, onchange: () => { q.on = q.box.checked; list.sum(); v.goto(q.p, q.y); } });
      return el("li", {}, el("label", {}, q.box, el("span", {}, el("small", {}, q.t + (v.n > 1 ? `, page ${q.p + 1}` : "") + (q.other ? ". Look first, this may be for something else" : "")), val)), q.hide && eye(q.k, q.v, val), btn("Place", () => accept([q], true), ".ghost.small", { "aria-label": `Place ${q.t}` }));
    })), ...list.notes); list.sum();
  }
  /** The pale words on the page. */
  function paint() {
    ghosts.splice(0).forEach((g) => g.remove()); if (!list) return;
    for (const q of list.l) for (const o of q.os) { const g = el("div.mp-gh.ob", { "aria-hidden": "true", onpointerdown: (e) => e.stopPropagation(), onclick: () => { q.on = q.box.checked = !q.on; list.sum(); } }, ...ed.look(q.hide && !shown.has(q.k) ? { ...o, text: o.text.replace(/\S/gu, "•") } : o)); g.classList.toggle("mp-no", !q.on); Object.assign(g.style, { left: o.x + "px", top: o.y + "px", width: o.w + "px", height: o.h + "px" }); v.pages[q.p].under.append(g); ghosts.push(g); }
  }
  function accept(l, single) {
    if (!l.length) return; for (const o of l.flatMap((q) => q.os)) ed.add(o, { pick: false, commit: false }); ed.commit(); ed.pick(null); const at = list.l.indexOf(l[0]), left = list.l.filter((q) => !l.includes(q)), text = whom("") ? `${l.length === 1 ? l[0].t : l.length} placed${whom(" for")}.` : l.length === 1 ? `${l[0].t} is on the page.` : `${l.length} are on the page.`;
    if (single && left.length) { list.l = left; review(); box.querySelectorAll(".mp-l li")[Math.min(at, left.length - 1)].querySelector("li>.btn").focus(QUIET); } else { close(false); v.stage.focus(QUIET); }
    ed.steps.hint(text, 8000, true);
  }
  return {
    into: (own) => ({ ...own, tools: { ...own.tools, details: T }, defs: { ...own.defs, details: {} } }),
    start(e, w) {
      ed = e; v = w; const prop = ed.box.querySelector(".ed-prop"); prop.before(box); prop.after(voice); home = [...ed.box.querySelectorAll(".ed-bar .tb")].find((b) => b.title === T.name); home.setAttribute("aria-expanded", "false");
      const set = ed.setTool; ed.setTool = (id, keep) => { if (!box.hidden && id !== "select") close(false); set(id, keep); };
      box.addEventListener("keydown", (e) => { if (e.key === "Escape") { e.preventDefault(); close(); } if (!e.ctrlKey && !e.metaKey) e.stopPropagation(); }); // else the arrow keys would move the thing in hand
      v.listen("end", onDetails(() => { if (ed.box.isConnected && !box.hidden && !list) draw(); }));
    },
  };
}
