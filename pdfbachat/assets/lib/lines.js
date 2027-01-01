// Statement search and total: the lines of a bank statement, a word to find them by, and the total of the ones the person ticks.
// Money is whole paise. Where the statement prints a running balance, every amount and its direction are checked against it.
// What cannot be told for sure is asked about, and stays out of the total until it is answered.
import { L, langSelect, el, esc, out, rows, readPage, render, openJs, intake, tryKey, plural, size, stem, tick, UserError } from "./core.js";
import { dropzone, meter, results, busy, toast } from "./ui.js";
import { button, choice, keepLang } from "./kit.js";
import { pattern, searchable } from "./find.js";
import { balance, kindOf as carried, other, plain, show, styleOf, U, DP } from "./balance.js";
import { dayWay } from "./langs.js";

/* ---------- Money and dates ---------- */
const GROUPS = /^(?:\d+|\d{1,3}(?:,\d{3})+|\d{1,2}(?:,\d{2})*,\d{3})$/;
/** "1,23,456.78 Cr" -> {p: paise, neg, plus, mark, dec, comma}. {bad: true} for something that looks like an amount but is not written soundly. null for anything else. */
export function amount(s) {
  const m = /^([(+\-−–]?)(?:₹|rs\.?|inr)?([+\-−–]?)(\d[\d.,]*)(\)?)([-−+]?)\(?(cr|dr|c|d)?\)?\.?$/i.exec(s.replace(/\s+/g, "")); if (!m) return null;
  let n = m[3]; const tail = /[.,]+$/.exec(n); if (tail) n = n.slice(0, -tail[0].length);
  const [r, d, ...more] = n.split("."), sign = m[1] + m[2] + m[5];
  if (more.length || !GROUPS.test(r) || (d != null && !(DP === 3 ? /^\d{1,3}$/ : /^\d{1,2}$/).test(d)) || r.replace(/,/g, "").length > 12) return /[.,]/.test(n) ? { bad: true, raw: s } : null;
  if ((m[1] === "(") !== !!m[4] && !m[6]) return { bad: true, raw: s };
  return { p: +r.replace(/,/g, "") * U + +(d || "").padEnd(DP, "0"), neg: /[(\-−–]/.test(sign), plus: sign.includes("+"), mark: m[6] ? (/^c/i.test(m[6]) ? "in" : "out") : null, dec: d?.length === DP, comma: r.includes(","), raw: s };
}
const partsIn = (p) => { p = Math.abs(p); return Math.floor(p / U).toLocaleString(DP === 3 ? "en-US" : "en-IN") + "." + String(p % U).padStart(DP, "0"); };
export const inr = (p) => (p < 0 ? "-" : "") + "₹" + partsIn(p);
const inrIn = inr, RUPEE = /₹|\brs\b|\binr\b|\brupees?\b|\bifsc\b|\bupi\b/i, LAKH = /(?<![\d.,])\d{1,2}(,\d\d)+,\d{3}(?!\d)/;
const MON = "jan feb mar apr may jun jul aug sep oct nov dec".split(" "), M = "(jan|feb|mar|apr|may|june?|july?|aug|sept?|oct|nov|dec)[a-z]*";
const D1 = /^(\d{1,2})([-/.])(\d{1,2})\2(\d{4}|\d{2})$/, D2 = new RegExp(`^(\\d{1,2})(?:st|nd|rd|th)?[-/. ,']*${M}\\.?[-/. ,']*(\\d{4}|\\d{2})?$`, "i"), D3 = new RegExp(`^${M}\\.?[- ]*(\\d{1,2})(?:st|nd|rd|th)?(?:[-, ]+(\\d{4}))?$`, "i"), D4 = /^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})$/, D5 = /^(\d{1,2})[/-](\d{1,2})$/, D6 = /^(\d{1,2}) (\d{1,2}) (\d{4})$/;
const CUTDATE = new RegExp(`^\\d{1,2}[-/. ](?:\\d{1,2}|${M})[-/.]$`, "i"), TIME = /^\(?\d{1,2}:\d{2}(?::\d{2})?\)?$|^[ap]\.?m\.?$/i;
/** A date as printed -> {raw, a, b, y, named}: a and b are the two numbers when it is not said which one is the month. */
export function dateOf(s) {
  s = s.trim().replace(/[,;:]$/, ""); let m; const yr = (y) => (y ? (y.length === 2 ? 2000 + +y : +y) : null), mon = (t) => MON.indexOf(t.slice(0, 3).toLowerCase()) + 1, ok = (r) => (r.a > 0 && r.b > 0 && r.a < 32 && r.b < 32 && (r.a < 13 || r.b < 13) && (r.y == null || (r.y > 1949 && r.y < 2100)) ? { raw: s, ...r } : null);
  if ((m = D1.exec(s))) return ok({ a: +m[1], b: +m[3], y: yr(m[4]) }); if ((m = D6.exec(s))) return ok({ a: +m[1], b: +m[2], y: yr(m[3]) });
  if ((m = D2.exec(s))) return ok({ a: +m[1], b: mon(m[2]), y: yr(m[3]), named: true }); if ((m = D3.exec(s))) return ok({ a: +m[2], b: mon(m[1]), y: yr(m[3]), named: true });
  if ((m = D4.exec(s))) return ok({ a: +m[3], b: +m[2], y: +m[1], named: true }); if ((m = D5.exec(s))) return ok({ a: +m[1], b: +m[2], y: null });
  return null;
}
const isoOf = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return t.getUTCMonth() === m - 1 && m > 0 && m < 13 ? t.toISOString().slice(0, 10) : null; };
const nice = (iso) => { const [y, m, d] = iso.split("-"); const M = MON[m - 1][0].toUpperCase() + MON[m - 1].slice(1); return dayWay === "en-US" ? `${M} ${+d}, ${y}` : `${d} ${M} ${y}`; };

/* ---------- Words of a line, with their places ---------- */
let ruler; const FF = { sans: "Arial, sans-serif", serif: "'Times New Roman', serif", mono: "'Courier New', monospace" };
export function wordsOf(r, join = true) {
  const ws = []; let last = null;
  for (const i of r.its) {
    if (/\S\s+\S/.test(i.s.trim())) { ruler ||= document.createElement("canvas").getContext("2d"); ruler.font = `100px ${FF[i.fam] || FF.sans}`; }
    const all = /\S\s+\S/.test(i.s.trim()) ? ruler.measureText(i.s).width || 1 : 0, at = (k) => (all ? (ruler.measureText(i.s.slice(0, k)).width / all) * i.w : (k / i.s.length) * i.w);
    for (const m of i.s.matchAll(/\S+/g)) {
      const w = { s: m[0], x: i.x + at(m.index), x2: i.x + at(m.index + m[0].length), z: i.size, conf: i.conf };
      // One word that was drawn in two pieces.
      if (last && !m.index && last.end && i.conf == null && w.x - last.w.x2 < i.size * 0.1 && w.x - last.w.x2 > -i.size * 0.3) { last.w.s += w.s; last.w.x2 = w.x2; last.end = m.index + m[0].length === i.s.length; continue; }
      ws.push(w); last = { w, end: m.index + m[0].length === i.s.length };
    }
  }
  if (!join) return ws;
  const o = []; for (const w of ws) { const p = o[o.length - 1]; if (p && /^\(?[-−–+]?(?:₹|rs\.?|inr|(?<=[-−–+]))$/i.test(p.s) && /^\(?[-−+]?\d/.test(w.s) && w.x - p.x2 < w.z * (/[a-z₹]/i.test(p.s) ? 1 : 0.4)) { p.s += w.s; p.x2 = w.x2; } else o.push(w); }
  return o;
}
/** A date that starts at word i: {n: words used, ...}. */
export function dateAt(ws, i) {
  let n = 1; while (n < 4 && ws[i + n] && ws[i + n].x - ws[i + n - 1].x2 < ws[i].z * 0.95) n++;
  for (; n; n--) { const d = dateOf(ws.slice(i, i + n).map((w) => w.s).join(" ")); if (d) return { ...d, n }; }
  return null;
}

/* ---------- The line with the names of the columns ---------- */
const VOC = new Set("date dt dated txn tran trans transaction transactions value val post posting posted amount amt inr rs rupees no number ref reference chq cheque cheq instrument balance bal closing running available withdrawal withdrawals withdrawn deposit deposits deposited debit debits credit credits dr cr paid money in out type mode particulars particular details detail description narration remarks remark branch code id sr sl s serial spent received payment payments receipt receipts of and or by to init time name outstanding overdue".split(" "));
const vocab = (ws) => { let y = 0, n = 0; for (const w of ws) for (const p of w.s.toLowerCase().split(/[^a-z\u0900-\u0dff]+/)) if (/^[a-z]/.test(p)) VOC.has(p) ? y++ : n++; return y && y / (y + n); };
const OUT = /debit|withdraw|(?:paid|money) out|\bdr\b|spent|\bpayments?\b(?! (?:mode|details?|type|method|ref))/, IN = /credit|deposit|(?:paid|money) in|\bcr\b|received|\breceipts?\b/;
function kindOf(t) {
  t = t.toLowerCase().replace(/[^a-z\u0900-\u0dff/ ]+/g, " ").replace(/\s+/g, " ").trim(); const o = OUT.test(t), i = IN.test(t), a = /amount|\bamt\b/.test(t);
  if (/\bbal(?:ance)?\b|outstanding/.test(t)) return "bal"; if (o && i) return a ? "amt" : "type"; if (o) return "out"; if (i) return "in"; if (/\bdate\b|\bdt\b/.test(t)) return "date"; if (/particular|description|narration|remark|detail/.test(t)) return "desc"; if (a) return "amt"; if (/^type$/.test(t)) return "type"; return "other";
}
const MONEY = { out: 1, in: 1, amt: 1, bal: 1 };
/** Pieces of the header line, where a wide gap is a new column. Two names that sit close together are cut apart. */
function pieces(ws) {
  const o = []; for (const w of ws) { const p = o[o.length - 1]; if (p && w.x - p.b < w.z * 0.8) { p.ws.push(w); p.b = w.x2; } else o.push({ a: w.x, b: w.x2, ws: [w] }); }
  return o.flatMap((p) => { for (let k = 1; k < p.ws.length; k++) { const a = p.ws.slice(0, k), b = p.ws.slice(k), t = (l) => l.map((w) => w.s).join(" "), ka = kindOf(t(a)), kb = kindOf(b[0].s); if (MONEY[ka] && ka !== "bal" && MONEY[kb] && ka !== kb && kb !== "amt" && !(ka === "amt" && kb !== "bal") && !/[/&]$|^[/&(]|\bor$/i.test(a[k - 1].s) && !/^[/&(]/.test(b[0].s)) return [{ a: a[0].x, b: a[k - 1].x2, ws: a }, { a: b[0].x, b: p.b, ws: b }]; } return [p]; });
}
function headerAt(ls, i) {
  const fine = (l) => l && l.ws.length < 26 && !l.ws.some((w) => /\d/.test(w.s)) && vocab(l.ws) >= 0.7; if (!fine(ls[i])) return null;
  let n = 1; while (n < 4 && fine(ls[i + n]) && ls[i + n].y - ls[i + n - 1].y < ls[i].size * 2.1) n++;
  const cols = []; for (const l of ls.slice(i, i + n)) for (const p of pieces(l.ws)) { const hit = cols.find((c) => Math.min(c.b, p.b) - Math.max(c.a, p.a) > 0.5); if (hit) { hit.a = Math.min(hit.a, p.a); hit.b = Math.max(hit.b, p.b); hit.t += " " + p.ws.map((w) => w.s).join(" "); } else cols.push({ a: p.a, b: p.b, t: p.ws.map((w) => w.s).join(" ") }); }
  for (const c of cols) c.k = kindOf(c.t); cols.sort((a, b) => a.a - b.a); const has = (k) => cols.some((c) => c.k === k);
  return cols.length > 2 && (has("date") || has("desc")) && (has("amt") || has("out") || has("in")) ? { cols, n } : null;
}

/* ---------- Which column an amount stands in ---------- */
const middle = (l) => [...l].sort((a, b) => a - b)[l.length >> 1];
/** Amounts that end at the same place (or start there) are one column. */
function groups(cs, tol) {
  const by = (f) => { const g = []; for (const c of [...cs].sort((a, b) => f(a) - f(b))) { const p = g[g.length - 1]; if (p && f(c) - p.at < tol) { p.l.push(c); p.at = f(c); } else g.push({ l: [c], at: f(c) }); } return g; }, r = by((c) => c.x2), l = by((c) => c.x), left = l.length < r.length * 0.6, g = left ? l : r, few = cs.length < 8 ? 1 : 2;
  g.sort((a, b) => a.at - b.at); return g.filter((q) => q.l.length >= few).map((q) => ({ l: q.l, e: left ? "x" : "x2", a: Math.min(...q.l.map((c) => c.x)), b: Math.max(...q.l.map((c) => c.x2)) })).sort((p, q) => p.a + p.b - q.a - q.b);
}
const cost = (g, c) => { const o = Math.min(g.b, c.b) - Math.max(g.a, c.a); return o > 0 ? -Math.min(1, o / Math.min(g.b - g.a, c.b - c.a)) : -o; };
/** Groups to named columns, left to right, so that a group never jumps over another. */
function place(gs, cols) {
  let best = null; const go = (i, from, c, pick) => { if (best && c > best.c + gs.length) return; if (i === gs.length) { if (!best || c < best.c) best = { c, pick }; return; } for (let k = from; k < cols.length; k++) { const again = pick[i - 1] === k && gs[i].a > gs[i - 1].b - 2; go(i + 1, k, c + cost(gs[i], cols[k]) + (again ? 60 : 0), [...pick, k]); } }; go(0, 0, 0, []);
  gs.forEach((g, i) => { g.col = cols[best.pick[i]]; const c0 = cost(g, g.col); g.weak = c0 > 0 && cols.some((c) => c !== g.col && MONEY[c.k] && c.k !== g.col.k && !gs.some((q, j) => j !== i && cols[best.pick[j]] === c) && cost(g, c) < c0 + 14); });
}

/* ---------- Pages -> lines of the statement ---------- */
const FORWARD = /^(?:by |to )?(?:(?:opening|closing|initial|available|previous|last|current|final) bal(?:ance)?\b|(?:bal(?:ance)?|amount|page|page total|total)\s*(?:b\/?\s?f|c\/?\s?f|b\/?d|c\/?d|brought|carried|forward|fwd)\b|(?:brought|carried) (?:forward|fwd|down|over)\b|(?:b\/f|c\/f|b\/d|c\/d|bf|cf|b f|c f)\.?(?: bal(?:ance)?)?$)/i;
const TOTAL = /^(?:(?:page|sub|grand|statement|net|period|account)[- ]*)?totals?\b/i, SUMMARY = /^(?:(?:statement|account|transaction) summary|summary|no\.? of|(?:dr|cr|debit|credit)s? count|total (?:debits?|credits?|withdrawals?|deposits?)|end of statement|\*+ ?end)/i;
/** pages: [{no, items, h: rules, scanned}] -> {tx, skips, empty: pages without a line, full: dates seen} */
export function statement(pages) {
  const lines = [], full = []; let words = "";
  for (const p of pages) {
    const ls = rows(p.items).map((r) => ({ page: p.no, y: r.y, size: r.size, ws: wordsOf(r), rules: p.h || [], scanned: p.scanned })).filter((l) => l.ws.length);
    for (let i = 0; i < ls.length; i++) { words += " " + ls[i].ws.map((w) => w.s).join(" "); for (let k = 0; k < ls[i].ws.length; k++) { const d = dateAt(ls[i].ws, k); if (d) { if (d.y) full.push(d); k += d.n - 1; } } const h = headerAt(ls, i); if (h) { for (let k = 0; k < h.n; k++) ls[i + k].head = k ? "more" : h; i += h.n - 1; } }
    lines.push(...ls);
  }
  let r = lines.some((l) => l.head?.cols) ? build(lines, true) : null; if (!r?.tx.some((t) => !t.undated)) r = build(lines, false);
  if (r.tx.filter((t) => t.date).length < (r.named ? 1 : 2)) r.tx = [];
  dates(r.tx, full); check(r, /credit card|loan (?:account|a\/c)|card statement|outstanding|overdraft|cash credit/i.test(words)); 
  const on = new Set(r.tx.map((t) => t.page)); r.empty = pages.filter((p) => !on.has(p.no)).map((p) => p.no); r.tx.forEach((t, i) => (t.id = i)); return r;
}

function build(lines, named) {
  // First look: the date of a line, and what could be an amount.
  let lay = null; const lays = [];
  for (const l of lines) {
    if (l.head?.cols) { const c = l.head.cols, same = lays.find((q) => q.cols?.length === c.length && q.cols.every((x, i) => x.k === c[i].k && Math.abs(x.a - c[i].a) < 3 && Math.abs(x.b - c[i].b) < 3)); lay = same || { cols: c, cs: [] }; if (!same) lays.push(lay); }
    if (!named && !lay) lays.push((lay = { cols: null, cs: [] }));
    l.lay = lay; l.nums = []; l.date = null; l.used = new Set(); if (l.head || !lay) continue;
    const { ws } = l, dc = lay.cols?.filter((c) => c.k === "date") || [], near = (w) => dc[0] && w.x < dc[0].b + 14 && w.x2 > dc[0].a - 14;
    for (let i = 0; i < Math.min(ws.length, 4); i++) { if (dc.length ? !near(ws[i]) : ws.slice(0, i).some((w) => !/^\d{1,5}[.)]?$/.test(w.s))) continue; const d = dateAt(ws, i); if (d) { l.date = d; for (let k = 0; k < i; k++) if (/^\d{1,5}[.)]?$/.test(ws[k].s)) l.used.add(k); for (let k = i; k < i + d.n; k++) l.used.add(k); for (let k = i + d.n; TIME.test(ws[k]?.s || ""); k++) l.used.add(k); break; } }
    if (!l.date && dc.length) { const k = ws.findIndex(near), s = ws[k]?.s; if (k >= 0 && k < 3) { const j = ws[k + 1] && ws[k + 1].x - ws[k].x2 < l.size && ws[k + 1].x < dc[0].b + 14 ? s + " " + ws[k + 1].s : s; if (CUTDATE.test(j)) { l.part = j; l.used.add(k); if (j !== s) l.used.add(k + 1); } else if (/^(?:19|20)\d\d$/.test(s) || (/^\d\d$/.test(s) && ws.length < 9)) { l.year = s; l.yearAt = k; } else if (TIME.test(s)) { l.used.add(k); if (TIME.test(ws[k + 1]?.s || "")) l.used.add(k + 1); } } }
    // A second date, such as the value date, is not part of the description.
    for (let k = 0; k < ws.length; k++) if (!l.used.has(k)) { const d = dateAt(ws, k); if (d?.y && ((l.date && l.used.has(k - 1)) || dc.some((c) => ws[k].x < c.b + 8 && ws[k].x2 > c.a - 8))) for (let q = 0; q < d.n; q++) l.used.add(k + q); }
    ws.forEach((w, k) => { if (!l.used.has(k) && (CUTDATE.test(w.s) || TIME.test(w.s) || /^(?:19|20)\d\d$/.test(w.s)) && dc.slice(1).some((c) => w.x < c.b + 8 && w.x2 > c.a - 8)) l.used.add(k); });
    ws.forEach((w, k) => {
      if (l.used.has(k) || dateOf(w.s)?.y) return; let a = amount(w.s); if (!a && /\d.*[.,]|[.,].*\d/.test(w.s) && w.s.replace(/[^\dOolISB]/g, "").length > w.s.length * 0.6 && /[OolISB]/.test(w.s) && lay.cols) a = { bad: true, raw: w.s }; if (!a) return;
      const p = ws[k - 1], alone = p && /^[-−–(]+$/.test(p.s) && w.x - p.x2 < w.z * 3, gap = p && !l.used.has(k - 1) ? w.x - p.x2 : 99; lay.cs.push(Object.assign(a, { x: w.x, x2: w.x2, k, l, glued: gap < w.z * 0.75 && !(p && (amount(p.s) || /^\(?(cr|dr)\)?\.?$/i.test(p.s))), int: !a.bad && !a.dec && !a.comma, z: w.z, alone }));
    });
  }
  // Second look: columns.
  for (const q of lays) {
    const strong = q.cs.filter((c) => !c.bad && !c.glued && (c.dec || c.comma || q.cols) && (q.cols || c.l.date)), dec = strong.filter((c) => c.dec).length > strong.length * 0.6, use = strong.filter((c) => !(dec && c.int)), tol = use.some((c) => c.l.scanned) ? 5 : 2.6; let gs = use.length ? groups(use, tol) : [];
    if (gs.length > 9) gs = gs.sort((a, b) => b.l.length - a.l.length).slice(0, 9).sort((a, b) => a.a + a.b - b.a - b.b);
    if (q.cols) { if (gs.length) place(gs, q.cols); } else {
      const top = Math.max(0, ...gs.map((g) => g.l.length)); gs = gs.filter((g) => g.l.length >= Math.max(1, top * 0.04)); const dated = new Set(use.map((c) => c.l)).size, end = gs[gs.length - 1], two = end && gs.length > 1 && end.l.length >= dated * 0.6;
      gs.forEach((g, i) => (g.col = { k: two && g === end ? "bal" : "amt", a: g.a, b: g.b, t: "", free: i }));
    }
    for (const g of gs) for (const c of g.l) { c.col = g.col; c.weak = g.weak; }
    for (const c of q.cs) if (!c.col) {
      const line = gs.find((g) => MONEY[g.col.k] && Math.abs(middle(g.l.map((o) => o[g.e])) - c[g.e]) < (c.glued ? 1.6 : tol + 1));
      if (line) { c.col = line.col; c.weak = line.weak; if (dec && c.int) c.odd = true; }
      else if (!c.glued && q.cols) { const b = q.cols.reduce((x, y) => (cost(c2(c), y) < cost(c2(c), x) ? y : x)); if (cost(c2(c), b) < (c.int || c.bad ? 1 : 25)) { c.col = b; if (dec && c.int) c.odd = true; if (cost(c2(c), b) > 0) c.weak = true; } }
      else if (!c.glued && !c.int && !c.bad && c.l.date) c.col = { k: "amt", free: -1, a: c.x, b: c.x2, t: "" };
    }
    for (const c of q.cs) if (c.col && MONEY[c.col.k]) { c.l.nums.push(c); c.l.used.add(c.k); } else if (c.dec && !c.glued) (c.l.loose ||= []).push(c);
  }
  // Cr and Dr that stand apart from their number.
  for (const l of lines) {
    if (!l.nums.length) continue; l.nums.sort((a, b) => a.x - b.x); const types = l.lay.cols?.filter((c) => c.k === "type") || [];
    l.ws.forEach((w, k) => {
      if (l.used.has(k)) return; const m = /^\(?(cr|dr|c|d|credit|debit)\)?\.?$/i.exec(w.s); if (!m) return; const inType = types.some((c) => w.x < c.b + 8 && w.x2 > c.a - 8), long = m[1].length === 2, prev = [...l.nums].reverse().find((n) => n.x < w.x), next = l.nums.find((n) => n.x > w.x), to = /^c/i.test(m[1]) ? "in" : "out";
      const clear = (a, b) => !l.ws.some((o, j) => o.x >= a && o.x < b && !l.used.has(j) && j !== k);
      if (prev && !prev.mark && clear(prev.x2, w.x) && (inType || (w.x - prev.x2 < w.z * (long ? 2.5 : 0.8) && m[1].length < 3))) { prev.mark = to; l.used.add(k); } else if (next && !next.mark && (inType || (long && next.x - w.x2 < w.z * 1.5 && k && !l.used.has(k - 1) && w.x - l.ws[k - 1].x2 > w.z)) && !(prev && !clear(prev.x2, w.x))) { next.mark = to; l.used.add(k); }
    });
    l.ws.forEach((w, k) => { if (!l.used.has(k) && /^(?:-+|–|—|nil|₹|rs\.?|inr)$/i.test(w.s) && l.lay.cols?.some((c) => MONEY[c.k] && w.x < c.b + 10 && w.x2 > c.a - 10)) l.used.add(k); });
  }
  return { ...join(lines, named), named };
}
const c2 = (c) => ({ a: c.x, b: c.x2 });

/** Third look: lines that belong together become one entry. */
function join(lines, named) {
  const seq = [], skips = [], tx = []; let cur = null, last = null, ended = false, buf = [], first = 0, firsts = 0, fresh = false;
  const text = (l) => { const c = l.lay?.cols?.filter((x) => x.k === "other") || [], a = [], b = []; l.ws.forEach((w, k) => { if (!l.used.has(k)) (c.some((o) => w.x < o.b + 1 && w.x2 > o.a - 1 && (!k || w.x - l.ws[k - 1].x2 > w.z * 0.8 || b.length)) ? b : a).push(w.s); }); return [a.join(" "), b.join(" ")]; };
  const box = (l) => ({ page: l.page, y: l.y, size: l.size, x: Math.min(...l.ws.map((w) => w.x)), x2: Math.max(...l.ws.map((w) => w.x2)) });
  for (const l of lines) if (l.head) fresh = true; else if (l.lay) { if (fresh && named) { firsts++; if (!l.date && !l.nums.length && text(l)[0] && !l.part) first++; } fresh = false; }
  const mid = first && first >= firsts * 0.5, ruled = (a, b) => a.page === b.page && a.rules.some((r) => r.p > a.y + 0.5 && r.p < b.y - b.size * 0.5);
  /** Lines of words between two entries: which belong to the one above, which to the one below. */
  const share = (next) => {
    if (!buf.length) return []; const all = [cur?.at, ...buf, next].filter(Boolean); let cut = buf.length; const z = buf[cut - 1], half = next && next.page === z.page && next.y - z.y < next.size * 0.85; // set beside the middle of a taller cell
   
    const rule = all.slice(1).findIndex((l, i) => ruled(all[i], l)); if (cur && next && rule >= 0) cut = rule; else if (!cur) cut = 0; else if ((mid || half) && next) { const gaps = all.slice(1).map((l, i) => (l.page !== all[i].page ? 1e3 : l.y - all[i].y)), top = Math.max(...gaps), low = Math.min(...gaps); cut = top > low * 1.12 ? gaps.indexOf(top) : Math.ceil(buf.length / 2); }
    const up = buf.slice(0, cut), down = next && (mid || half || rule >= 0) ? buf.slice(cut) : []; if (cur) cur.lines.push(...up); buf = []; return down;
  };
  const flush = (next) => { const down = share(next); if (cur) shut(cur); cur = null; return down; };
  const skip = (l, why, nums) => skips.push({ page: l.page, text: l.ws.map((w) => w.s).join(" ").slice(0, 160), why, nums, date: l.date || last, boxes: [box(l)] });
  function shut(g) {
    const main = g.lines, t = main.map(text), desc = [...t.map((x) => x[0]), ...t.map((x) => x[1])].filter(Boolean).join(" ").replace(/\s+/g, " ").trim(), nums = g.nums, bal = nums.find((n) => n.col.k === "bal" && !n.bad), am = nums.filter((n) => n.col.k !== "bal" && (n.bad || n.p > 0));
    if (g.date) last = g.date; const at = g.at; if (!nums.length) { if (named && at.loose) skip(at, "An amount outside the money columns", at.loose); return; }
    if (FORWARD.test(desc) && desc.length < 60) { const v = bal || (am.length === 1 && !am[0].bad ? am[0] : null); if (v) seq.push({ bal: v.p, neg: v.neg || v.mark === "out", bn: v, desc, page: at.page, boxes: main.map(box), why: "A balance carried over, not a payment" }); skip(at, "A balance carried over, not a payment", nums); return; }
    if ((g.date ? /^(?:(?:page|sub|grand)[- ]*)?totals?$/i : TOTAL).test(desc)) { ended = true; skip(at, "A total, not a payment", nums); return; }
    if (!am.length && !bal) return; if (!am.length && !g.date) { skip(at, "A balance on its own", nums); return; }
    const e = { page: at.page, boxes: main.map(box), date: g.date || g.under, undated: !g.date, desc, am, bal: bal ? bal.p : null, neg: bal && (bal.neg || bal.mark === "out"), scanned: main.some((l) => l.scanned), bn: bal || nums.find((n) => n.col.k === "bal") }; seq.push(e); tx.push(e);
  }
  for (const l of lines) {
    if (l.head) { if (l.head.cols) { flush(null); ended = false; } continue; } if (!l.lay) continue;
    const [a, b] = text(l), words = a || b, money = l.nums.length > 0; let raw = l.ws.map((w) => w.s).join(" ");
    if (!l.date && !cur && !money && !words && !l.part) continue;
    if (!l.date && SUMMARY.test(raw)) { flush(null); ended = true; if (money) skip(l, "A total, not a payment", l.nums); continue; }
    if (l.date || l.part) { const down = flush(l); ended = false; cur = { at: l, date: l.date, part: l.part, nums: [...l.nums], lines: [...down, l] }; continue; }
    if (cur && l.year && !cur.nums.some((n) => n.l === l) && (cur.part || (cur.date && !cur.date.y))) { const d = dateOf((cur.part || cur.date.raw).replace(/[\s]$/, "") + (cur.part ? "" : " ") + l.year); if (d) { cur.date = d; cur.part = null; l.used.add(l.yearAt); if (!text(l).join("") && !money) continue; } }
    if (money) {
      const only = l.nums.every((n) => n.col.k === "bal"), t = text(l)[0];
      if (cur && !cur.nums.length && !buf.some((x, i) => ruled(i ? buf[i - 1] : cur.at, x))) { const top = cur.lines; cur.nums = [...l.nums]; cur.lines = [...top, ...buf, l]; buf = []; cur.at = l; continue; }
      if (cur && only && !cur.nums.some((n) => n.col.k === "bal") && !t) { cur.nums.push(...l.nums); cur.lines.push(...buf, l); buf = []; continue; }
      if (ended && !FORWARD.test(t)) { skip(l, "After a total, without a date", l.nums); continue; }
      if (!last && !cur?.date && !FORWARD.test(t) && !TOTAL.test(t)) { if (named) skip(l, "No date was found for it", l.nums); continue; }
      const down = flush(l); cur = { at: l, date: null, under: last, nums: [...l.nums], lines: [...down, l] }; continue;
    }
    if (ended || !words) continue; const p = buf[buf.length - 1] || cur?.at, dc = l.lay.cols, d = dc?.find((c) => c.k === "desc"), x0 = l.ws.find((w, k) => !l.used.has(k)).x;
    // Notes at the foot of the page are not part of the last entry.
    if (cur && p.page === l.page && l.y - p.y > l.size * 2.4) { if (mid) { buf.push(l); continue; } flush(null); ended = true; continue; }
    if (d ? x0 < Math.min(d.a, dc[dc.indexOf(d) - 1]?.b ?? 0) - 2 : cur && x0 < Math.min(...cur.at.ws.filter((w, k) => !cur.at.used.has(k)).map((w) => w.x)) - 6) { continue; }
    if (cur || mid) buf.push(l);
  }
  flush(null); return { tx, skips, seq };
}

function dates(tx, full) {
  const all = [...full, ...tx.map((t) => t.date).filter(Boolean)].filter((d) => !d.named), us = all.some((d) => d.b > 12) && !all.some((d) => d.a > 12);
  const iso = (d, y = d.y) => (y ? (us && !d.named ? isoOf(y, d.a, d.b) : isoOf(y, d.b, d.a)) : null), seen = full.map((d) => iso(d)).filter(Boolean).sort(), lo = seen[0], hi = seen[seen.length - 1];
  for (const t of tx) { const d = t.date; t.raw = d?.raw || ""; t.iso = d && iso(d); if (d && !d.y && lo) { const c = []; for (let y = +lo.slice(0, 4); y <= +hi.slice(0, 4); y++) { const i = iso(d, y); if (i && i >= lo && i <= hi) c.push(i); } if (c.length === 1) t.iso = c[0]; } }
}

/* ---------- Checking against the running balance ---------- */
const flip = (d) => (d === "in" ? "out" : "in");
function check({ tx, skips, seq }, owedWords) {
  const am = tx.flatMap((t) => t.am.filter((a) => a.col.k === "amt" && !a.bad)), minus = am.some((a) => a.neg), marks = am.some((a) => a.mark), colNeg = {};
  for (const k of ["out", "in"]) { const l = tx.flatMap((t) => t.am.filter((a) => a.col.k === k && !a.bad)); colNeg[k] = l.length && l.every((a) => a.neg); }
  const dirOf = (a) => { if (a.alone) return null; if (a.col.k === "amt") return a.mark && !a.neg ? a.mark : a.mark || marks || a.col.free != null && !a.neg && !a.plus ? null : a.plus ? (owedWords ? null : "in") : owedWords ? null : a.neg ? "out" : minus ? "in" : null; const d = a.col.k; return (a.mark && a.mark !== d) || (a.neg && !colNeg[d]) ? null : d; };
  for (const t of tx) {
    const ok = t.am.filter((a) => !a.bad); t.amt = null; t.dir = null; t.ask = false; t.why = ""; t.seen = false; t.fit = false;
    if (t.am.length === 1 && ok.length) { const a = ok[0]; t.amt = a.p; t.dir = dirOf(a); t.weak = !!a.weak; t.odd = !!a.odd; t.src = a.col.k === "amt" && !a.mark && !a.neg && !a.plus ? "" : "said"; t.free = a.col.free; }
  }
  // Oldest first or newest first, and balances with or without their Cr and Dr: whichever agrees with the most lines.
  const run = (l, marked) => {
    const r = new Map(); let prev = null, g = []; const val = (e) => (marked && e.neg ? -e.bal : e.bal);
    for (const e of l) { if (!e.am) { prev = val(e); g = []; continue; } g.push(e); if (e.bal == null) continue; if (prev != null) { const d = val(e) - prev; for (const x of g) r.set(x, { d, g }); } prev = val(e); g = []; } let n = 0;
    for (const [t, { d, g }] of r) if (g.length === 1 ? t.amt != null && Math.abs(d) === t.amt : fits(g, d, 1) || fits(g, d, -1)) n++;
    return { r, n };
  };
  const sum = (g, k) => g.reduce((s, t) => s + (t.dir === "in" ? t.amt : -t.amt) * k, 0), fits = (g, d, k) => g.every((t) => t.amt != null && t.dir) && sum(g, k) === d;
  const back = [...seq].reverse(), best = [run(seq, true), run(seq, false), run(back, true), run(back, false)].reduce((a, b) => (b.n > a.n ? b : a)), near = [...best.r];
  const one = near.filter(([t, { d, g }]) => g.length === 1 && t.dir && t.amt && Math.abs(d) === t.amt), says = (t, d) => (d > 0 ? "in" : "out") === t.dir, wrong = one.filter(([t, { d }]) => !says(t, d));
  // A loan or card counts what is owed, so its balance moves the other way. That is taken as proven only when it holds for both kinds of line.
  const owed = wrong.length > 2 && wrong.length === one.length && new Set(wrong.map(([t]) => t.dir)).size === 2, k = owed ? -1 : 1;
  for (const [t, { d, g }] of near) {
    t.seen = true; if (g.length > 1) { const un = g.filter((x) => x.amt != null && !x.dir); if (fits(g, d, k)) t.fit = true; else if (un.length === 1 && g.every((x) => x.amt != null) && g[g.length - 1] === t) { for (const way of ["in", "out"]) { un[0].dir = way; if (fits(g, d, k)) { g.forEach((x) => (x.fit = x.seen = true)); un[0].by = true; break; } un[0].dir = null; } } continue; }
    const way = d * k > 0 ? "in" : "out";
    if (t.am.length > 1 || t.amt == null) { t.hint = Math.abs(d) || null; const c = t.am.filter((a) => !a.bad && a.p === Math.abs(d) && (a.col.k === "amt" || a.col.k === way)); if (c.length === 1 && t.am.length === 2 && t.am.every((a) => !a.bad)) { t.amt = c[0].p; t.dir = way; t.fit = true; } continue; }
    if (Math.abs(d) !== t.amt) continue; if (!t.dir) { if (owedWords && !owed && t.src !== "said" && !marks) { t.fit = true; continue; } t.dir = way; t.by = true; t.fit = true; } else if (t.dir === way) t.fit = true; else { t.clash = t.dir; t.dir = null; t.fit = true; }
  }
  // Columns without names: once the balance has shown which one is money in, the lines it could not check follow.
  const learn = {}; for (const t of tx) if (t.by && t.free >= 0) (learn[t.free] ||= new Set()).add(t.dir).n = (learn[t.free].n || 0) + 1;
  const cols = Object.values(learn), clear = cols.length === 2 && cols.every((s) => s.size === 1 && s.n > 2) && new Set(cols.map((s) => [...s][0])).size === 2;
  for (const t of tx) {
    if (clear && !t.dir && !t.seen && learn[t.free] && !t.clash) t.dir = [...learn[t.free]][0];
    if (t.clash) t.why = `The column says money ${t.clash}, but the balance went the other way.`;
    else if (!t.dir && t.amt != null) t.why = "The page does not say it clearly.";
    if (t.weak && !t.fit) { t.dir = null; t.why = "The amount stands between two columns."; }
    if (t.amt == null) { t.ask = true; t.why = t.am.length > 1 ? "There is more than one amount on this line." : t.am.length ? `“${t.am[0].raw}” could not be read as an amount.` : "No amount was found on this line."; }
    else if (t.seen && !t.fit) { t.ask = true; t.why = "The running balance does not agree with it."; }
    else if (!t.fit && t.scanned) { t.ask = true; t.why = "It was read from a picture, and no balance confirms it."; }
    else if (!t.fit && t.odd) { t.ask = true; t.why = "It is written differently from the other amounts."; }
    t.was = t.amt; delete t.date;
  }
  // A line with no amount whose balance did not move is only a note.
  for (let i = tx.length; i--; ) if (!tx[i].am.length && !tx[i].hint) { const [t] = tx.splice(i, 1); skips.push({ page: t.page, text: t.desc, why: "Only a balance, no payment", nums: [], boxes: t.boxes }); }
  // Undated lines are only taken for granted where the statement prints a date once for several lines.
  const un = tx.filter((t) => t.undated), kind = un.length > tx.length * 0.08 || un.some((t) => t.fit); for (const t of un) if (!t.fit && !(kind && un.filter((x) => x.fit).length >= un.length * 0.5) && !t.ask) { t.ask = true; t.why = "No date is printed beside it. It may not be a payment."; }
}

/* ---------- Searching ---------- */
// Short ways banks write the same word. They are offered, never added without asking.
const SHORT = [["interest", "int"], ["salary", "sal"], ["dividend", "div"], ["charges", "chg", "chgs", "chrg"], ["withdrawal", "wdl"], ["transfer", "trf", "tfr"], ["deposit", "dep"]];
const FIRST = /^(?:interest|int|dividend|salary|rent|refund|tds|tax|charges|insurance|emi|loan|pension|fd|rd)$/i, DULL = new Set("the and for from with ref via pvt ltd bank txn being your account of india dated amount transaction payment no branch".split(" "));
/** Several words with commas between them: a line with any of them is found. A word of up to three letters has to stand alone. */
const asked = (q) => q.split(",").map((s) => s.trim()).filter(Boolean).map((s) => pattern(s, /^\p{L}{1,3}$/u.test(s)));
const any = (res, t) => res.some((r) => ((r.lastIndex = 0), r.test(t)));
function common(tx) { const n = new Map(); for (const t of tx) for (const w of new Set((t.desc.match(/[\p{L}\p{M}]{3,}/gu) || []).map((x) => x.toLowerCase()))) if (!DULL.has(w)) n.set(w, (n.get(w) || 0) + 1); return [...n].filter(([w, c]) => c > 1 || FIRST.test(w)).sort((a, b) => FIRST.test(b[0]) - FIRST.test(a[0]) || b[1] - a[1]).slice(0, 8); }

/* ---------- The page ---------- */
const lineN = (n) => plural(n, "line"), STEP = 60;
const mount = (root) => {
  // Texts whose numbers are not written as 1,234.50 are rewritten before they are read, and shown again in their own way, without a sign for money.
  let sty = null, alien = false, bare = false; const parts = (p) => (bare ? show(Math.abs(p), sty) : partsIn(p)), inr = (p) => (bare ? (p < 0 ? "-" : "") + parts(p) : inrIn(p)), typedAmount = (s) => amount(alien ? plain(s.trim(), sty) : s.trim());
  let f = null, doc = null, seq = 0, pgs = [], data = null, tx = [], shown = [], limit = STEP, query = "", only = false, cur = null, wait;
  const wide = matchMedia("(min-width:900px)"), node = new Map();

  /* ---------- 1. The statement ---------- */
  const dz = dropzone({ accept: ".pdf,.xlsx,.xlsm,.csv,.tsv", label: "Choose a statement", raw: true, onfiles: (x) => openFile(x[0].file) }), m = meter({ stop: true }), name = el("p.stm-file", { hidden: true });
  const pw = el("input", { type: "password", id: "stm-pw", autocomplete: "off", autocapitalize: "none", spellcheck: "false" }), pwSay = el("p.bad", { role: "alert", hidden: true });
  const eye = button("Show", () => { const on = pw.type === "password"; pw.type = on ? "text" : "password"; eye.setAttribute("aria-pressed", String(on)); }, ".ghost.small", { "aria-pressed": "false", "aria-label": "Show password" });
  let locked = null; const lockBox = el("form.stm-lock", { hidden: true, onsubmit: async (e) => {
    e.preventDefault(); const x = locked; if (!x || lockBox.dataset.on) return; if (!pw.value) { pwSay.textContent = "Type the password first."; pwSay.hidden = false; return pw.focus(); }
    lockBox.dataset.on = "1"; try { const ok = await tryKey(x, pw.value); if (locked !== x) return; if (ok) { pw.value = ""; lockBox.hidden = true; locked = null; read(x, ++seq); } else { pwSay.textContent = "That password did not open it. Check capitals and spaces."; pwSay.hidden = false; pw.select(); } } catch (err) { if (locked === x) { lockBox.hidden = true; m.fail(err); } } finally { delete lockBox.dataset.on; }
  } }, el("label", { for: "stm-pw" }, "This statement is locked. Type its password"), el("div", {}, pw, eye, el("button.btn", { type: "submit" }, "Open")), pwSay, el("p.small", {}, "Used on this device only. Your bank decides the password, and it is often explained in the mail that brought the statement."));
  function reset() { seq++; doc?.loadingTask.destroy(); doc = null; f = data = cur = locked = null; tx = []; shown = []; pgs = []; query = box.value = from.value = to.value = ""; only = false; way.set("", true); limit = STEP; node.clear(); list.replaceChildren(); words.replaceChildren(); res.hidden = lockBox.hidden = name.hidden = pwSay.hidden = true; lockBox.hidden = true; pw.value = ""; first = null; alien = false; B.reset(); m.done(); unview(); look(); }
  async function openFile(file) {
    reset(); const me = seq; name.textContent = file.name; name.hidden = false; busy(true); m.set(0.02, "Opening…"); let x;
    if (/\.(?:xls[xm]?|csv|tsv)$/i.test(file.name)) { try { const t = await B.openSheet(file); if (me !== seq) return; name.textContent = t; m.done(); B.box.scrollIntoView({ block: "start" }); } catch (e) { if (me === seq) m.fail(e); } return; }
    try { x = await intake(file); } catch (e) { if (me !== seq) return; if (e.kind === "locked") { m.done(); locked = e.locked; lockBox.hidden = false; pw.focus(); return; } m.fail(e); return; }
    if (me === seq) read(x, me);
  }
  async function read(x, me) {
    f = x; name.textContent = [x.name, size(x.size), plural(x.pages, "page"), x.password && "opened with its password"].filter(Boolean).join(" · ");
    try {
      const d = await openJs(x.bytes); if (me !== seq) return void d.loadingTask.destroy(); doc = d; const got = [];
      for (let i = 1; i <= d.numPages; i++) { m.set((i - 1) / d.numPages, `Reading page ${i} of ${d.numPages}`); const pg = await d.getPage(i), r = await readPage(pg, { ocr: "off" }); if (me !== seq) return; got.push(keep(i, r)); pg.cleanup(); if (!(i % 5)) await tick(); }
      pgs = got; m.done(); work();
    } catch (e) { if (me === seq) m.fail(e, undefined, { acts: [button("Read the file again", () => read(x, ++seq))] }); }
  }
  const keep = (no, r) => { const vis = r.items.reduce((n, i) => n + i.s.trim().length, 0), pic = r.draw.pics.reduce((n, p) => n + (p.x2 - p.x) * (p.y2 - p.y), 0); return { no, items: r.items, h: r.draw.h, w: r.w, ht: r.h, scanned: r.scanned, pic: !r.scanned && (r.needs || (vis < 120 && pic > r.w * r.h * 0.55)), turn: r.page.getViewport({ scale: 1 }).rotation }; };
  function work() {
    const old = new Map(tx.map((t) => [t.page + "|" + t.desc + "|" + t.was, t]));
    const read = pgs.filter((p) => !p.pic), moved = []; sty = styleOf(read.flatMap((p) => p.items.map((i) => i.s))); alien = other(sty); const all = pgs.flatMap((p) => p.items.map((i) => i.s)).join("\n"); bare = alien || !RUPEE.test(all); // the sign of the rupee stands only where the file is in rupees
    if (bare && !alien) sty = { ...sty, lakh: sty.lakh || LAKH.test(all) };
    data = statement(alien ? read.map((p) => ({ ...p, items: p.items.map((i) => ({ ...i, s: plain(i.s, sty) })) })) : read); tx = data.tx; first = null; for (const t of tx) { const o = old.get(t.page + "|" + t.desc + "|" + t.was); t.on = !!o?.on; t.said = o?.said || null; t.sure = o?.sure || false; if (o) moved.push([o, t]); if (o?.typed) { t.typed = true; t.amt = o.amt; } t.hay = searchable([t.desc, t.raw, t.amt != null ? parts(t.amt) : ""].join(" \t")); }
    cur = null; unview(); node.clear(); draw(); if (!tx.length) { B.reset(); return; }
    B.carry(moved); B.put({ kind: "pdf", name: f.name, st: sty, make: entriesNow, pics: pgs.filter((p) => p.pic).map((p) => p.no), scanned: pgs.some((p) => p.scanned), typed: () => tx.filter((t) => t.typed).length, keep, clear: () => { for (const t of tx) if (t.typed) { t.typed = t.sure = false; t.amt = t.was; } } }); B.box.scrollIntoView({ block: "start" });
    function keep() { const l = tx.map((t) => [t, t.amt, t.typed, t.sure, t.said]); return () => { for (const [t, a, b, c, d] of l) { t.amt = a; t.typed = b; t.sure = c; t.said = d; } }; }
  }

  /* ---------- The running balance ---------- */
  /** The lines as they are printed, with the direction the page gives, not the one the balance gave. */
  const entriesNow = () => data.seq.map((e) => (!e.am ? { kind: carried(e.desc), am: [], bal: e.bal, neg: e.neg, bn: e.bn, marked: !!e.bn.mark, count: false, page: e.page, desc: e.desc, src: e, nums: [] } : {
    kind: "line", src: e, page: e.page, desc: e.desc, date: dateText(e), nums: e.am, bn: e.bn, bal: e.bal, neg: e.neg, badBal: e.bal == null && e.bn ? e.bn.raw : null, marked: !!e.bn?.mark, count: tx.includes(e) || e.am.length > 0,
    am: e.typed ? [{ p: e.amt, dir: e.said || (e.by ? null : e.clash || e.dir) }] : e.am.length === 1 ? [{ p: e.am[0].p, bad: e.am[0].bad, raw: e.am[0].raw, free: e.am[0].col.free, dir: e.said || (e.by ? null : e.clash || e.dir) }] : e.am.map((a) => ({ p: a.p, bad: a.bad, raw: a.raw, dir: a.col.k === "amt" ? a.mark : a.col.k })) }));
  let first = null, ret = null;
  const B = balance({
    page: async (no) => { const p = pgs.find((x) => x.no === no); return { pg: await doc.getPage(no), w: p.w, turn: p.turn }; },
    whole: (p) => { ret = document.activeElement; view((p.s.g[p.s.g.length - 1] || p.s.e).src, false, true); },
    amount: (e, p, dir) => { const t = e.src; t.amt = p; t.typed = t.sure = true; t.editing = false; if (dir && (dir !== t.dir || t.said)) t.said = dir; },
    // The list below says the same as the check: a line whose balance was typed anew is judged anew.
    after: (R, s) => {
      if (s.kind !== "pdf") return; const now = new Map(R.steps.flatMap((x) => x.g.map((e) => [e.src, x]))); if (!first) { first = new Map([...now].map(([t, x]) => [t, x.ok])); return; }
      for (const t of tx) { if (t.b0) { Object.assign(t, t.b0); t.b0 = null; } const x = now.get(t); if (!x || t.typed || x.ok === first.get(t)) continue; t.b0 = { ask: t.ask, fit: t.fit, why: t.why, dir: t.dir, by: t.by }; if (!x.ok) { t.fit = false; t.ask = true; t.why = "The running balance does not agree with it."; } else { t.fit = true; if (/^The running/.test(t.why)) t.ask = false; if (!t.dir && x.g.length === 1) { t.dir = x.d * R.k > 0 ? "in" : "out"; t.by = true; } } }
      res.hidden = true; for (const t of node.keys()) paint(t); look(); total();
    },
  });

  /* ---------- Pages that are pictures ---------- */
  const lang = langSelect({ "aria-label": "Language of the picture", onchange: () => keepLang(lang.value) }), picSay = el("p"), readB = button("Read the words", readPics, ""), pics = el("div.stm-note", { hidden: true }, picSay, el("div.stm-ocr", {}, lang, readB), el("p.small", {}, "This happens on your device and takes some seconds a page. Reading a picture can mix up digits, so an amount that no balance confirms is asked about."));
  async function readPics() {
    const me = seq, todo = pgs.filter((p) => p.pic); readB.disabled = true;
    try {
      for (const [i, p] of todo.entries()) { const say = (x) => me === seq && m.set((i + (x || 0)) / todo.length, `Reading the words on page ${p.no}, ${i + 1} of ${todo.length}`); say(0); const pg = await doc.getPage(p.no), r = await readPage(pg, { langs: lang.value, onProgress: say }); if (me !== seq) return; Object.assign(p, keep(p.no, r), { pic: false, tried: true, scanned: true }); }
      m.done(); work(); toast(tx.length ? `${lineN(tx.length)} found. Check the amounts against the page.` : "The words were read, but no statement lines were found in them.");
    } catch (e) { const some = m.stopping && todo.some((p) => !p.pic); if (me === seq) m.fail(/import|fetch|network/i.test(e?.message) ? new UserError("The text reader did not load. Check your connection and try again.") : e); if (some && me === seq) work(); } finally { readB.disabled = false; }
  }

  /* ---------- 2. Find lines ---------- */
  const box = el("input", { type: "search", id: "stm-q", autocomplete: "off", spellcheck: false, enterkeyhint: "search", maxlength: "200", oninput: () => { clearTimeout(wait); wait = setTimeout(find, 140); }, onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); find(); box.blur(); step3.scrollIntoView({ block: "start" }); } } });
  const words = el("div.stm-words", { role: "group", "aria-label": "Words that come up often" }), also = el("p.stm-also", { hidden: true });
  const way = choice("Which lines", [["", "In and out"], ["in", "Money in"], ["out", "Money out"]], "", () => find(true)), from = el("input", { type: "date", id: "stm-from", onchange: () => find(true) }), to = el("input", { type: "date", id: "stm-to", onchange: () => find(true) }), none = el("p.small");
  const plusBox = el("details.plus", {}, el("summary", {}, "More ways to adjust"), el("div.stm-dates", {}, el("div", {}, el("label", { for: "stm-from" }, "From date"), from), el("div", {}, el("label", { for: "stm-to" }, "To date"), to)), none);
  function find(force) { clearTimeout(wait); const q = box.value.trim().normalize("NFC"); if (force !== true && q === query && !only) return; query = q; only = false; limit = STEP; draw(); }
  const dirOf = (t) => t.said || t.dir, open = (t) => !dirOf(t) || t.amt == null || (t.ask && !t.sure), counted = (t) => t.on && !open(t);
  const inDates = (t) => !t.iso || ((!from.value || t.iso >= from.value) && (!to.value || t.iso <= to.value));
  function pick(q) { const res = asked(q), bad = res.some((r) => !r); return tx.filter((t) => (!q || (!bad && any(res, t.hay))) && (!way.value || !dirOf(t) || dirOf(t) === way.value) && inDates(t)); }

  /* ---------- 3. Check the lines ---------- */
  const sum = el("p.stm-sum", { role: "status" }), facts = el("p.small.stm-facts"), allB = button("", tickAll), askB = button("", () => showAsk(tx.filter(open))), mine = button("", () => { only = !only; limit = STEP; draw(); step3.scrollIntoView({ block: "start" }); }), ask2 = el("div.stm-note", { hidden: true }), list = el("ol.stm-list"), more = button("", () => { const at = limit; limit += STEP; rowsNow(); list.children[at]?.querySelector("input")?.focus(); }), left = el("details.plus.stm-left", { hidden: true });
  /** Only the lines with a question. They stay in view while they are answered. */
  let asks = []; function showAsk(l) { asks = l; only = "ask"; limit = STEP; draw(); step3.scrollIntoView({ block: "start" }); (list.querySelector(".stm-ask button") || list.querySelector("input"))?.focus({ preventScroll: true }); }
  function tickAll() {
    const was = shown.filter((t) => !t.on), on = was.length > 0, set = on ? was : [...shown]; for (const t of set) t.on = on; changed(); set.forEach(paint);
  }
  const changed = (sums) => { res.hidden = true; total(); if (sums) B.again(); };
  /** The words that were asked for, marked in the text of the line. */
  function marked(t) {
    if (!query || only) return [t.desc || "No description"]; const k = searchable(t.desc, true), spots = []; for (const r of asked(query)) if (r) for (const x of k.t.matchAll(r)) spots.push([k.from[x.index], k.to[x.index + x[0].length - 1]]);
    spots.sort((a, b) => a[0] - b[0]); const o = []; let at = 0; for (const [a, b] of spots) { if (a < at) continue; o.push(t.desc.slice(at, a), el("mark", {}, t.desc.slice(a, b))); at = b; } o.push(t.desc.slice(at)); return o;
  }
  const dateText = (t) => (t.iso ? nice(t.iso) : t.raw || "No date"), says = { in: "Money in", out: "Money out" };
  function rowOf(t) {
    if (node.has(t)) return paint(t), node.get(t).li; const n = {}; node.set(t, n);
    n.tick = el("input", { type: "checkbox", "aria-label": `Tick ${dateText(t)}, ${t.desc.slice(0, 60)}`, onchange: () => { t.on = n.tick.checked; changed(); paint(t); } });
    n.desc = el("span.stm-desc", { dir: "auto" }); n.amt = el("b.stm-amt"); n.dir = el("span.stm-dir"); n.go = el("button.stm-go", { type: "button", onclick: () => view(t, true) }, el("span.stm-date", {}, dateText(t)), n.desc, el("span.stm-money", {}, n.amt, n.dir), el("span.stm-page", {}, `Page ${t.page}`)); n.say = el("p.stm-say"); n.ask = el("div.stm-ask");
    n.li = el("li", {}, el("label.stm-tick", {}, n.tick), n.go, n.say, n.ask); paint(t); return n.li;
  }
  function paint(t) {
    const n = node.get(t); if (!n) { return; } const d = dirOf(t), q = open(t); n.tick.checked = t.on; n.li.classList.toggle("on", t.on); n.li.classList.toggle("open", q); n.go.setAttribute("aria-current", String(cur === t));
    n.desc.replaceChildren(...marked(t).map((x) => (x.nodeType ? x : x.replace(/\//g, "/\u200b")))); n.amt.textContent = t.amt == null ? "Amount?" : inr(t.amt); n.dir.textContent = d ? says[d] : "In or out?"; n.dir.className = "stm-dir stm-" + (d || "none");
    const fit = t.fit && !t.typed, good = fit && !q; n.say.className = "stm-say" + (good ? " good" : q ? " warn" : "");
    n.say.textContent = t.typed ? `Amount typed by you${t.was != null ? `, read as ${inr(t.was)}` : ""}` : good ? "Matches the balance" : t.ask && !t.sure ? "Check this amount" : t.ask ? "Checked by you" : d ? "No balance to check it with" : ""; n.say.hidden = !n.say.textContent;
    const had = n.ask.contains(document.activeElement), kids = [];
    if (t.amt != null && !t.dir) kids.push(el("p", {}, el("b", {}, "Is this money in or out?"), " " + (t.said ? "You answered. Press the other one to change it." : t.why)), el("div.acts", {}, ["in", "out"].map((k) => button(says[k], () => { t.said = k; changed(true); paint(t); }, ".ghost.small", { "aria-pressed": String(t.said === k) }))));
    if (t.ask && !t.sure && !t.editing) kids.push(el("p", {}, t.why), el("div.acts", {}, t.amt != null && button("The amount is right", () => { t.sure = true; changed(); paint(t); }), button(t.amt == null ? "Type the amount" : "Change the amount", () => { t.editing = true; paint(t); n.ask.querySelector("input").focus(); })));
    if ((t.typed || (t.ask && t.sure)) && !t.editing) kids.push(el("div.acts", {}, button("Change my answer", () => { t.typed = t.sure = false; t.amt = t.was; changed(true); paint(t); })));
    if (t.editing) { const i = el("input", { inputmode: "decimal", autocomplete: "off", id: "stm-a" + t.id, value: t.amt != null ? parts(t.amt) : "" }), e = el("p.bad", { hidden: true, role: "alert" }), done = () => { const v = typedAmount(i.value); if (!v || v.bad || !v.p || v.neg || v.mark) { e.textContent = `Type the amount in numbers, such as ${parts(125050)}.`; e.hidden = false; return i.focus(); } t.amt = v.p; t.typed = t.sure = true; t.editing = false; if (!t.dir && t.am.length !== 1 && !t.said) t.why = "Choose one."; changed(true); paint(t); n.tick.focus(); }; i.onkeydown = (x) => { if (x.key === "Enter") { x.preventDefault(); done(); } else if (x.key === "Escape") { t.editing = false; paint(t); } };
      kids.push(el("label", { for: i.id }, "Amount as printed on the page"), t.hint ? el("p.small", {}, `The balance changed by ${inr(t.hint)} here. Look at the page before you type.`) : "", i, e, el("div.acts", {}, button("Use this amount", done), button("Leave it", () => { t.editing = false; paint(t); }))); }
    n.ask.replaceChildren(...kids.filter(Boolean)); n.ask.hidden = !kids.length; if (had && !n.ask.contains(document.activeElement)) (n.ask.querySelector("button,input") || n.tick).focus();
  }
  function rowsNow() { list.replaceChildren(...shown.slice(0, limit).map(rowOf)); more.hidden = shown.length <= limit; more.textContent = `Show ${Math.min(STEP, shown.length - limit)} more of ${shown.length.toLocaleString("en-IN")}`; }

  function draw() {
    const on = tx.filter((t) => t.on); if (only === true && !on.length) only = false; shown = only === "ask" ? asks.filter((t) => tx.includes(t)) : only ? on : pick(query);
    // The short form of a word is often how the bank prints it.
    const ql = query.toLowerCase().split(",").map((s) => s.trim()), have = new Set(shown), offers = only ? [] : SHORT.filter(([w]) => ql.some((x) => x.length > 2 && (w.startsWith(x) || x.startsWith(w)))).flatMap(([, ...s]) => s).filter((s) => !ql.includes(s)).map((s) => [s, pick(s).filter((t) => !have.has(t)).length]).filter(([, n]) => n);
    also.replaceChildren(...offers.map(([s, n]) => button(`Also find “${s}”: ${n} more ${n === 1 ? "line" : "lines"}`, () => { box.value = query + ", " + s; find(); box.focus(); }))); also.hidden = !offers.length;
    for (const b of words.children) b.setAttribute("aria-pressed", String(ql.includes(b.dataset.w)));
    const short = asked(query).some((r) => !r); sum.textContent = only === "ask" ? `${lineN(shown.length)} with a question` : only ? `Your ${lineN(on.length)} with a tick` : short ? "Type at least two letters or digits." : query || way.value || from.value || to.value ? (shown.length ? `${lineN(shown.length)} found` : "No line found") : `All ${lineN(tx.length)}`;
    rowsNow(); look(); total(); if (wide.matches && cur && !shown.includes(cur)) unview();
  }
  function look() {
    const pic = pgs.filter((p) => p.pic), n = tx.length; pics.hidden = !pic.length; picSay.textContent = pic.length === pgs.length ? (pgs.length === 1 ? "This is a picture. Read its words first." : "These pages are pictures. Read their words first.") : `${pic.length === 1 ? `Page ${pic[0]?.no} is a picture` : `Pages ${pic.map((p) => p.no).join(", ")} are pictures`}, so nothing on ${pic.length === 1 ? "it" : "them"} is in the list yet.`; readB.classList.toggle("ghost", !!n);
    noneBox.hidden = !data || n > 0 || (pic.length && pic.length === pgs.length); noneSay.textContent = pgs.some((p) => p.tried) ? "No statement lines were found in the words of this picture. A sharper or straighter scan can help." : "No statement lines were found in this file. This tool looks for lines with a date and an amount, as in a bank statement.";
    step2.hidden = step3.hidden = bar.hidden = !n; if (!n) return;
    if (!words.children.length) words.append(...common(tx).map(([w, c]) => button(`${w} (${c})`, () => { box.value = query.toLowerCase() === w ? "" : w; find(); }, ".ghost.small", { "data-w": w, "aria-pressed": "false" })));
    const ds = tx.map((t) => t.iso).filter(Boolean).sort(), fit = tx.filter((t) => t.fit && !t.ask && !t.clash).length, un = tx.filter((t) => !t.iso).length;
    facts.textContent = [`${lineN(n)} on ${plural(pgs.length, "page")}${ds.length ? `, ${nice(ds[0])} to ${nice(ds[ds.length - 1])}` : ""}.`, fit ? `${fit === n ? "All of them match" : `${fit} match`} the running balance.` : tx.some((t) => t.bal != null) ? "" : "This statement has no running balance, so amounts could not be checked against one.", data.empty.length && `No lines were found on page ${data.empty.join(", ")}.`, pgs.some((p) => p.scanned) && "Words read from a picture can be wrong, so a search can miss a line. Look through all the lines too."].filter(Boolean).join(" ");
    none.textContent = un ? `${lineN(un)} ${un === 1 ? "has" : "have"} no full date and always ${un === 1 ? "stays" : "stay"} in the list.` : "";
    left.hidden = !data.skips.length; const was = left.open; left.replaceChildren(el("summary", {}, `${lineN(data.skips.length)} left out, such as balances and totals`), el("ul", {}, data.skips.map((s) => el("li", {}, el("span", {}, el("b", {}, s.why), " ", s.text), button(`Page ${s.page}`, () => view(s, true), ".ghost.small", { "aria-label": `Show page ${s.page}` }), s.nums.some((x) => !x.bad && x.p) && button("Put in the list", () => putBack(s), ".ghost.small"))))); left.open = was;
  }
  /** A line that was taken for a balance or a total goes back in the list, with a question. */
  function putBack(s) {
    const n = s.nums.find((x) => !x.bad && x.p && x.col?.k !== "bal") || s.nums.find((x) => !x.bad && x.p), many = s.nums.filter((x) => !x.bad && x.p && x.col?.k !== "bal").length > 1, full = s.date?.y ? isoOf(s.date.y, s.date.b, s.date.a) : null, t = { id: tx.length, page: s.page, boxes: s.boxes, desc: s.text, am: many ? s.nums : [n], bal: null, amt: many ? null : n.p, was: many ? null : n.p, dir: null, ask: many, why: many ? "There is more than one amount on this line." : "You put this line in the list.", raw: s.date?.raw || "", iso: full, on: false, said: null }; t.hay = searchable(t.desc);
    data.skips.splice(data.skips.indexOf(s), 1); const at = tx.findIndex((x) => x.page > s.page || (x.page === s.page && x.boxes[0].y > s.boxes[0].y)); tx.splice(at < 0 ? tx.length : at, 0, t); draw(); changed();
    toast("The line is in the list. Say if it is money in or out.", { label: "Undo", run: () => { tx.splice(tx.indexOf(t), 1); data.skips.push(s); draw(); changed(); } });
  }

  /* ---------- The page of the statement ---------- */
  let vs = 0, zoom = 1, on = null; const vpos = el("b"), vtext = el("span", { dir: "auto" }), scr = el("div.stm-scr", { tabindex: "0", role: "region", "aria-label": "Page of the statement" }), ib = (t, l, fn) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: fn }, t), resize = (x) => { zoom = Math.min(4, Math.max(1, zoom * x)); if (cur) view(cur); }, less = ib("−", "Smaller", () => resize(1 / 1.4)), plus = ib("+", "Bigger", () => resize(1.4));
  const prev = button("Previous", () => step(-1), ".ghost"), next = button("Next", () => step(1), ".ghost"), vt = button("Tick", () => { cur.on = !cur.on; changed(); paint(cur); face(); }, ".ghost", { "aria-pressed": "false" }), back = button("Back to the lines", () => full.close(), "");
  const pane = el("div.stm-view", { hidden: true }, el("div.stm-vh", {}, el("p", {}, vpos, vtext), less, plus), scr, el("div.stm-vf", {}, prev, vt, next, back)), hint = el("p.stm-hint", {}, "Press a line to see it on the page of the statement."), dock = el("div.stm-dock", {}, hint, pane);
  const full = el("dialog.stm-full", { "aria-label": "Page of the statement", onclose: () => { if (!full.contains(pane)) return; const t = cur; dock.append(pane); unview(); if (ret) { const b = ret.isConnected ? ret : B.box.querySelector("h3,h2"); ret = null; b.focus({ preventScroll: true }); return; } const r = node.get(t)?.go; r?.focus({ preventScroll: true }); r?.scrollIntoView({ block: "center" }); } });
  wide.addEventListener("change", () => { const t = cur; if (!t) return; if (full.open) { dock.append(pane); full.close(); } unview(); if (wide.matches) view(t); });
  function unview() { vs++; const t = cur; cur = null; if (full.open) full.close(); pane.hidden = true; hint.hidden = false; on = null; scr.replaceChildren(); if (t) paint(t); }
  const step = (n) => { const t = shown[shown.indexOf(cur) + n]; if (t) { if (shown.indexOf(t) >= limit) { limit += STEP; rowsNow(); } view(t, true); } };
  function face() { const i = shown.indexOf(cur); prev.disabled = i < 1; next.disabled = i < 0 || i === shown.length - 1; vt.hidden = !tx.includes(cur); vt.textContent = cur.on ? "Ticked" : "Tick"; vt.setAttribute("aria-pressed", String(!!cur.on)); }
  async function view(t, asked, big) {
    const me = ++vs, was = cur; cur = t; if (was) paint(was); paint(t); vpos.textContent = `Page ${t.page} of ${doc.numPages}`; vtext.textContent = t.amt === undefined ? t.why : [t.amt == null ? "Amount not clear" : inr(t.amt), dirOf(t) ? says[dirOf(t)].toLowerCase() : tx.includes(t) ? "in or out not clear" : ""].filter(Boolean).join(", "); face(); hint.hidden = true; pane.hidden = false;
    if ((big || !wide.matches) && !full.open) { full.append(pane); full.showModal(); scr.focus(); } else if (asked && wide.matches) node.get(t)?.li.scrollIntoView({ block: "nearest" }); less.disabled = zoom <= 1; plus.disabled = zoom >= 4;
    try {
      const p = pgs.find((x) => x.no === t.page), W = scr.clientWidth, key = [t.page, zoom, W].join(), k = (Math.max(200, W - 2) / p.w) * zoom;
      if (on?.key !== key) { if (on?.page !== t.page) scr.replaceChildren(el("p.stm-wait", {}, "Drawing the page…")); const pg = await doc.getPage(t.page), c = await render(pg, { scale: k * Math.min(2.5, devicePixelRatio || 1), max: 12e6, rotation: p.turn }); if (me !== vs) return; c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${t.page} of the statement`); const hl = el("div.stm-hl"); scr.replaceChildren(el("div.stm-pg", { style: { width: p.w * k + "px", height: p.ht * k + "px" } }, c, hl)); on = { key, page: t.page, hl }; }
      const bs = t.boxes.filter((b) => b.page === t.page), x = Math.min(...bs.map((b) => b.x)) - 4, x2 = Math.max(...bs.map((b) => b.x2)) + 4, y = Math.min(...bs.map((b) => b.y - b.size)) - 2, y2 = Math.max(...bs.map((b) => b.y + b.size * 0.3)) + 2;
      const i = el("i", { style: { left: x * k + "px", top: y * k + "px", width: (x2 - x) * k + "px", height: (y2 - y) * k + "px" } }); on.hl.replaceChildren(i); scr.scrollTop = y * k - scr.clientHeight / 3; scr.scrollLeft = zoom > 1 && x2 * k > scr.clientWidth ? x2 * k - scr.clientWidth : 0;
    } catch (e) { if (me !== vs) return; on = null; console.warn(e); scr.replaceChildren(el("p.bad", {}, "This page could not be shown.")); }
  }
  let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { if (cur && !pane.hidden && on && !on.key.endsWith("," + scr.clientWidth)) view(cur); }, 200); });

  /* ---------- The total, and the files ---------- */
  const say = el("p.stm-total", { role: "status" }), wait2 = el("p.stm-wait2"), xl = button("Make Excel of ticked", () => save("xlsx"), ""), pdf = button("As PDF", () => save("pdf"), ".ghost", { "aria-label": "Make PDF of ticked" }), res = el("div.plate.out", { hidden: true });
  function sums() { const l = tx.filter(counted), of = (k) => l.filter((t) => dirOf(t) === k), add = (a) => a.reduce((s, t) => s + t.amt, 0); return { l, in: add(of("in")), out: add(of("out")), nIn: of("in").length, nOut: of("out").length, left: tx.filter((t) => t.on && open(t)) }; }
  function total() {
    const s = sums(), n = s.l.length, on = n + s.left.length;
    say.replaceChildren(...(s.nIn && s.nOut ? [`${lineN(n)}. Money in `, el("b", {}, inr(s.in)), ", money out ", el("b", {}, inr(s.out))] : n ? [`Total of ${lineN(n)}: `, el("b", {}, inr(s.in + s.out)), s.nIn ? " money in" : " money out"] : [s.left.length ? "Nothing in the total yet" : "Tick the lines you want to add up"]));
    wait2.textContent = s.left.length ? `${s.left.length === 1 ? "1 ticked line is" : s.left.length + " ticked lines are"} not in the total until you answer.` : ""; wait2.hidden = !s.left.length; if (s.left.length) wait2.append(" ", el("button.lnk", { type: "button", onclick: () => showAsk(s.left) }, s.left.length === 1 ? "Show it" : `Show the ${s.left.length}`));
    const op = tx.filter(open).length; askB.hidden = !op || only === "ask"; askB.textContent = op === 1 ? "Show 1 line to check" : `Show ${op} lines to check`; xl.disabled = pdf.disabled = !n; if (xl.parentNode) xl.parentNode.hidden = !n; // with nothing ticked the bar is one line
    const all = shown.length > 0 && shown.every((t) => t.on); allB.textContent = all ? (shown.length === 1 ? "Untick it" : `Untick all ${shown.length}`) : shown.length === 1 ? "Tick it" : `Tick all ${shown.length}`; allB.hidden = !shown.length || only; mine.hidden = !on && !only; mine.textContent = only ? (query ? "Back to the search" : "Show all lines") : `Show my ${on} ticked`;
    const un = s.left.filter((t) => t.amt != null && !dirOf(t)); ask2.hidden = un.length < 2; if (un.length > 1) ask2.replaceChildren(el("p", {}, `${un.length} ticked lines do not say clearly if they are money in or out.`), el("div.acts", {}, ["in", "out"].map((k) => button(`All ${un.length} are ${says[k].toLowerCase()}`, () => { for (const t of un) t.said = k; changed(true); un.forEach(paint); toast("Answered for all of them.", { label: "Undo", run: () => { for (const t of un) t.said = null; changed(true); un.forEach(paint); } }); }))));
  }
  const proof = (t) => (t.typed ? `Amount typed by you${t.was != null ? `, read as ${parts(t.was)}` : ""}` : t.ask ? "Checked by you" : t.said ? `Money ${t.said} chosen by you` : t.fit ? "Matches the balance" : "No balance to check it with");
  async function save(kind) {
    const s = sums(), me = seq; if (!s.l.length) return; xl.disabled = pdf.disabled = true; res.hidden = true; m.set(0.2, "Making the file…");
    try {
      const base = stem(f.name) + "-total", why = "Check each line. This is not tax advice.", about = [query && !only && `Last search: ${query}`, (from.value || to.value) && `Dates: ${from.value ? nice(from.value) : "start"} to ${to.value ? nice(to.value) : "end"}`].filter(Boolean).join(". "), foot = s.left.length ? `${lineN(s.left.length)} with a tick ${s.left.length === 1 ? "is" : "are"} not in the total, because ${s.left.length === 1 ? "it was" : "they were"} not clear.` : ""; let o;
      if (kind === "xlsx") {
        const { xlsxOf } = await import("./office-out.js"), T = (t, x = {}) => ({ t: String(t), table: true, text: true, ...x }), N = (p, x = {}) => ({ t: parts(p), table: true, align: "right", ...(bare && { val: { v: p / U, fmt: DP === 3 ? "#,##0.000" : "#,##0.00" } }), ...x }), H = (...a) => a.map((t) => T(t, { bold: true })), row = (t) => [T(dateText(t)), T(t.desc), dirOf(t) === "in" ? N(t.amt) : null, dirOf(t) === "out" ? N(t.amt) : null, { t: String(t.page), table: true }, T(proof(t))];
        const rs = [H("Date", "Description", "Money in", "Money out", "Page", "Check"), ...s.l.map(row), [null, T(`Total of ${lineN(s.l.length)}`, { bold: true }), s.nIn ? N(s.in, { bold: true }) : null, s.nOut ? N(s.out, { bold: true }) : null], [], [null, T(`From ${f.name}`)], [null, T(why)]]; if (about) rs.push([null, T(about)]);
        if (s.left.length) rs.push([], [null, T("Ticked, but not in the total because they were not clear", { bold: true })], ...s.left.map((t) => [T(dateText(t)), T(t.desc), null, null, { t: String(t.page), table: true }, T(t.amt == null ? "Amount not clear" : `${parts(t.amt)}, ${dirOf(t) ? "money " + dirOf(t) + ", amount not confirmed" : "in or out not clear"}`)]));
        o = out(base + ".xlsx", await xlsxOf([{ name: "Lines", rows: rs }]));
      } else {
        const { htmlToPdf, DOC_CSS } = await import("./html2pdf.js"), td = (t, r) => `<td${r ? ' class="r"' : ""}>${esc(t)}</td>`, both = s.nIn && s.nOut, rs = (p) => (bare ? "" : "Rs. ") + parts(p), big = both ? `Money in ${rs(s.in)}, money out ${rs(s.out)}` : `${rs(s.in + s.out)} money ${s.nIn ? "in" : "out"}`;
        const html = `<h1>Total of ${lineN(s.l.length)}</h1><p class="big">${esc(big)}</p><p>From ${esc(f.name)}${about ? `<br>${esc(about)}` : ""}</p><table><thead><tr><th class="d">Date</th><th>Description</th><th class="m r">Money in</th><th class="m r">Money out</th><th class="p">Page</th><th class="c">Check</th></tr></thead><tbody>${s.l.map((t) => `<tr>${td(dateText(t))}${td(t.desc)}${td(dirOf(t) === "in" ? parts(t.amt) : "", 1)}${td(dirOf(t) === "out" ? parts(t.amt) : "", 1)}${td(t.page)}${td(proof(t))}</tr>`).join("")}<tr class="t"><td></td><td>Total</td>${td(s.nIn ? parts(s.in) : "", 1)}${td(s.nOut ? parts(s.out) : "", 1)}<td></td><td></td></tr></tbody></table>${foot ? `<p>${foot}</p><ul>${s.left.map((t) => `<li>${esc(dateText(t))}, ${esc(t.desc)}, page ${t.page}</li>`).join("")}</ul>` : ""}<p>${why}</p>`;
        o = out(base + ".pdf", await htmlToPdf(html, { labels: "en", title: "Total of statement lines", margin: 40, footer: "{page} / {pages}", css: DOC_CSS + "body{font-size:9.5pt}h1{font-size:17pt;margin-top:0}.big{font-size:14pt;font-weight:bold}table{width:100%;table-layout:fixed}.d{width:78px}.m{width:82px}.p{width:38px}.c{width:96px}.r{text-align:right}.t td{font-weight:bold}" }));
      }
      if (me !== seq) return; m.done(); results(res, [o], { note: `${lineN(s.l.length)}. ${foot} ${why}`.replace(/ +/g, " ") });
    } catch (e) { if (me === seq) m.fail(e); } finally { total(); }
  }

  /* ---------- Putting it together ---------- */
  const noneSay = el("p"), noneBox = el("div.stm-note", { hidden: true, role: "alert" }, noneSay);
  const step2 = el("section.step", { hidden: true }, el("h2", {}, "2. Find lines"), el("div.stm-find", {}, el("label", { for: "stm-q" }, "Word on the line, such as interest"), box), words, also, way.box, plusBox), step3 = el("section.step", { hidden: true }, el("h2", {}, "3. Check the lines"), sum, facts, el("p.acts.stm-acts", {}, allB, mine, askB), ask2, el("div.stm-two", {}, el("div", {}, list, more, left), dock));
  const bar = el("div.stm-bar", { hidden: true }, el("div", {}, say, wait2, el("p.stm-tax", {}, "Check each line. This is not tax advice.")), el("p.acts", {}, xl, pdf));
  root.append(el("div.plate.work.stm", {}, el("section.step", {}, el("h2", {}, "1. Your statement"), dz.box, el("p.small.bal-kinds", {}, "A list in Excel or CSV works too, to check its running balance."), name, lockBox, noneBox, pics), B.box, step2, step3, el("section.step.run", {}, bar, m.box)), B.res, res, full);
  return { take: dz.take };
};
export default { "statement-total": { mount } };
