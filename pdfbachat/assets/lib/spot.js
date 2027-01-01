// Words from the page: the person taps words on one PDF, and the same thing is found in all the others. Used by rename.js.
// First part: words with their places, dates, and the rules (after a word, under a word, at a place). Second part: the page that is tapped and the rows of the list. Look: spot.css.
// Whatever is not sure says why, so that it is looked at before a name is saved. Nothing is decided without a word.
import { el, glue, hasRtl, isRtl, langSelect, openBlob, readOrder, readPage, render, rows, unspace } from "./core.js";
import { askPassword } from "./ui.js";
import { button, keepLang } from "./kit.js";
import { dayWay } from "./langs.js";

/* ---------- Words of a page, with their places ---------- */
const DIGIT = /\p{N}/u, LETTER = /\p{L}/u, COLON = /[:：]$/, mid = (l) => l.reduce((n, w) => n + w.z, 0) / l.length;
/** Digits of any script as 0 to 9. */
export const fold = (s) => s.replace(/\p{Nd}/gu, (c) => { const k = c.codePointAt(0); let n = 0; if (k < 58) return c; while (n < 9 && /\p{Nd}/u.test(String.fromCodePoint(k - n - 1))) n++; return n; });
/** A word as it is compared: small letters and digits, without signs. */
const key = (s) => fold(s.normalize("NFKC")).toLowerCase().replace(/[^\p{L}\p{M}\p{N}#]+|\u0640/gu, "");
/** "Invoice:12", "No.12", "#12" and Chinese or Korean words that touch a number are two words. */
const CUTS = /(?<=[\p{L}\p{M}.)#][:：])(?=[^\s/\\])|(?<=^[\p{L}\p{M}.]*[№#＃])(?=[\p{L}\p{N}])|(?<=^\p{L}{1,10}\.)(?=\p{Nd})|(?<=[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}]{2})(?=[A-Za-z0-9])/u;
let ruler; const FF = { sans: "Arial, sans-serif", serif: "'Times New Roman', serif", mono: "'Courier New', monospace" }, wide = (s) => ruler.measureText(s).width;
function wordsIn(i) {
  const t = [...i.s.matchAll(/\S+/g)], one = (m, x, x2) => ({ s: m[0], x, x2, y: i.y, z: i.size, conf: i.conf, at: i.at, pre: m.index > 0, post: m.index + m[0].length < i.s.length }); if (!t.length) return []; if (t.length === 1 && i.at) return [one(t[0], i.x, i.x + i.w)];
  ruler ||= document.createElement("canvas").getContext("2d"); ruler.font = `100px ${FF[i.fam] || FF.sans}`; const k = i.w / (wide(i.s) || 1);
  if (!isRtl(i.s)) return t.map((m) => one(m, i.x + wide(i.s.slice(0, m.index)) * k, i.x + wide(i.s.slice(0, m.index + m[0].length)) * k));
  let x = i.x + i.w; if (/^\s/.test(i.s)) x -= wide(" ") * k; return readOrder(t, (m) => m[0]).map((m) => { const w = wide(m[0]) * k, r = one(m, x - w, x); x -= w + wide(" ") * k; return r; });
}
function parted(w) {
  const l = w.s.split(CUTS); if (l.length < 2) return [w]; const rtl = hasRtl(l[0]), k = (w.x2 - w.x) / (w.s.length || 1); let at = 0;
  return l.map((s, n) => { const a = at * k, b = (at += s.length) * k; return { ...w, s, x: rtl ? w.x2 - b : w.x + a, x2: rtl ? w.x2 - a : w.x + b, tight: n > 0 }; });
}
/** The words as they are read. */
export function say(ws) { let s = "", p = null; for (const w of ws) { s += (p && !w.tight ? glue(p.s, w.s) : "") + w.s; p = w; } return unspace(s).replace(/\s+/g, " ").trim(); }
const boxOf = (ws) => ws.some((w) => !w.at) ? [Math.min(...ws.map((w) => w.x)), Math.min(...ws.map((w) => w.y - w.z * 0.82)), Math.max(...ws.map((w) => w.x2)), Math.max(...ws.map((w) => w.y + w.z * 0.26))] : [Math.min(...ws.map((w) => w.at[0])), Math.min(...ws.map((w) => w.at[1])), Math.max(...ws.map((w) => w.at[2])), Math.max(...ws.map((w) => w.at[3]))];
/** "العميل: Rosa Diaz": most letters are Latin, but the line opens with a word on the right. */
const fromRight = (ws) => { const a = ws.findIndex((w) => hasRtl(w.s)); return a > 0 && ws.slice(a).every((w) => hasRtl(w.s) || !/[\p{L}\p{N}]/u.test(w.s)) && COLON.test(ws[a].s) || (a > 1 && COLON.test(ws[a - 1].s) && !LETTER.test(ws[a - 1].s)); };
/** items of core.js -> rows: [{y, ps: [{ws, x, x2}]}]. A piece ends at a wide gap. Its words stand in the order they are read, the pieces from left to right. */
export function layout(its) {
  return rows(its).map((r, n) => {
    const l = []; for (const w of r.its.flatMap(wordsIn).sort((a, b) => a.x - b.x)) {
      const p = l.at(-1), g = p && w.x - p.x2; if (p && !w.at && !p.at && !w.pre && !p.post && g < w.z * 0.1 && g > -w.z * 0.3) { const back = hasRtl(p.s) || hasRtl(w.s); p.s = back ? w.s + p.s : p.s + w.s; p.x2 = Math.max(p.x2, w.x2); p.post = w.post; continue; } l.push(w);
    }
    const ps = []; for (const w of l.flatMap(parted).sort((a, b) => a.x - b.x)) { const p = ps.at(-1); if (p && w.x - p.x2 < Math.min(w.z, p.ws.at(-1).z) * 0.95) { p.ws.push(w); p.x2 = Math.max(p.x2, w.x2); } else ps.push({ ws: [w], x: w.x, x2: w.x2 }); }
    ps.forEach((p, q) => { if (p.ws.some((w) => hasRtl(w.s)) && (isRtl(p.ws.map((w) => w.s).join(" ")) || fromRight(p.ws))) { p.ws = readOrder(p.ws.reverse()); p.ws.forEach((w) => (w.rtl = true)); } p.ws.forEach((w, k) => Object.assign(w, { r: n, p: q, k, key: key(w.s) })); }); return { y: r.y, z: r.size, ps };
  });
}

/* ---------- Dates ---------- */
const LOC = "en es fr de pt it nl pl tr id vi ru uk hi mr bn gu ta te kn ar-EG ar-SY ar-MA ar-TN sv da nb fi cs sk ro hu el he fa ur ms fil sw bg".split(" "); let MONTHS, DAYS;
/** Names of the months and days in many languages, from the browser itself. A name that means two months is left out. */
function names() {
  if (MONTHS) return; MONTHS = new Map(); DAYS = new Set(); const put = (s, m) => { const k = bare(s); if (LETTER.test(k)) MONTHS.set(k, MONTHS.has(k) && MONTHS.get(k) !== m ? 0 : m); };
  for (const l of LOC) try {
    for (const o of [{ month: "long" }, { month: "short" }, { month: "long", day: "numeric" }, { month: "short", day: "numeric" }]) { const f = new Intl.DateTimeFormat(l, { ...o, calendar: "gregory", timeZone: "UTC" }); for (let m = 0; m < 12; m++) put(f.formatToParts(Date.UTC(2026, m, 15)).find((p) => p.type === "month")?.value || "", m + 1); }
    for (const w of ["long", "short"]) { const f = new Intl.DateTimeFormat(l, { weekday: w, timeZone: "UTC" }); for (let d = 1; d < 8; d++) DAYS.add(bare(f.format(Date.UTC(2026, 1, d)))); }
  } catch { /* a language this browser does not have */ } put("sept", 9);
}
const bare = (s) => s.normalize("NFKC").toLowerCase().replace(/[.,،]/g, "").trim(), FILL = /^(de|del|di|do|of|the|den|le|la|el|dne|den|dated|anul|г|р|року|года|ngày)$/u;
const real = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return y > 1969 && y < new Date().getFullYear() + 11 && m > 0 && m < 13 && t.getUTCMonth() === m - 1 && t.getUTCDate() === d ? { y, m, d } : null; }, full = (y) => (y.length === 2 ? 2000 + +y : +y);
const same = (a, b) => a.y === b.y && a.m === b.m && a.d === b.d;
/** Words -> {y, m, d}, or {ways: {dmy, mdy, ymd}} when the order of day and month is not clear, or null. "own" is the only order that fits, for a date in numbers. */
export function dateOf(s) {
  const t = fold(s.normalize("NFKC")).toLowerCase().replace(/\u200f|\u200e/g, "").trim().replace(/[,;.]+$/, ""); let m; if (!/\d/.test(t) || t.length > 45) return null;
  if ((m = /^(\d{4})\s*[-/.年년]\s*(\d{1,2})\s*[-/.月월]\s*(\d{1,2})\s*[日일]?$/.exec(t))) return real(+m[1], +m[2], +m[3]);
  if ((m = /^(?:ngày )?(\d{1,2}) tháng (\d{1,2})(?: năm |[ ,/]+)(\d{4})$/.exec(t))) return real(+m[3], +m[2], +m[1]);
  if ((m = /^(\d{1,2})\s?([-/.])\s?(\d{1,2})\s?\2\s?(\d{4}|\d{2})$/.exec(t))) {
    const [a, b] = [+m[1], +m[3]], y = full(m[4]), ways = { dmy: real(y, b, a), mdy: real(y, a, b), ymd: m[4].length === 2 && m[1].length === 2 ? real(full(m[1]), b, +m[4]) : null }, l = Object.entries(ways).filter(([, v]) => v); if (!l.length) return null;
    return l.every(([, v]) => same(v, l[0][1])) ? { ...l[0][1], own: l.length === 1 ? l[0][0] : undefined } : { ways: Object.fromEntries(l) };
  }
  if (!LETTER.test(t)) return null; names();
  const w = t.replace(/(\d)(st|nd|rd|th|er|º|ª)(?![\p{L}])/gu, "$1").match(/[\p{L}\p{M}]+|\d+/gu) || [], n = []; let mon = 0, at = -1;
  for (let i = 0; i < w.length; i++) { const two = MONTHS.get(w[i] + " " + w[i + 1]), one = MONTHS.get(w[i]); if (/^\d/.test(w[i])) n.push(w[i]); else if (two || one) { if (mon) return null; mon = two || one; at = n.length; if (two) i++; } else if (!FILL.test(w[i]) && !(DAYS.has(w[i]) && !n.length && !mon)) return null; }
  if (!mon || n.length !== 2) return null; const [a, b] = n; if (a.length === 4) return at === 1 && b.length < 3 ? real(+a, mon, +b) : null; return a.length < 3 && (b.length === 4 || b.length === 2) && at < 2 ? real(full(b), mon, +a) : null;
}
/** A date made of words. In a line from right to left "3 March 2026" comes as "March 2026 3". */
function dateIn(ws) { const s = say(ws), d = dateOf(s); if (d || !ws[0]?.rtl) return d; const m = /^(\p{L}[\p{L}\p{M}]+) (\d{4}) (\d{1,2})$/u.exec(fold(s)); return m && dateOf(`${m[3]} ${m[1]} ${m[2]}`); }
/** The longest date that starts at word k: {b: its last word, date}. */
function dateFrom(ws, k) { for (let n = Math.min(7, ws.length - k); n; n--) { const date = dateIn(ws.slice(k, k + n)); if (date) return { a: k, b: k + n - 1, date }; } return null; }

const DAYWORD = /(?:^|[\s(])(?:dated?|datum|fecha|data|dato|dag|tarih|tanggal|ngày|дата|दिनांक|तारीख|तिथि|التاريخ|تاريخ|日期|日付|날짜)\s*[:：.]?$/iu, OTHERDAY = /birth|born|\bdob\b|\bdue\b|expir|valid|until|naissance|geburt|geboren|nacimiento|nascimento|nascita|vencimiento|échéance|fällig|जन्म|वैध|الميلاد|الانتهاء/iu;
/** The date of a paper, from the items of its first page: one that stands behind the word "Date" before the first other one, never a day of birth or a last day. order: dmy | mdy for dates in numbers, else other dates of the page decide. -> {date} or {unclear: its words} or {} */
export function dayOf(its, order) {
  const l = []; for (const R of layout(its)) R.ps.forEach((P, p) => { for (let k = 0; k < P.ws.length; k++) { const d = dateFrom(P.ws, k); if (!d) continue; const near = R.ps[p + (P.ws[0].rtl ? 1 : -1)], pre = say(P.ws.slice(0, k)) || (near ? say(near.ws) : ""); l.push({ ...d.date, s: say(P.ws.slice(k, d.b + 1)), day: DAYWORD.test(pre) && !OTHERDAY.test(pre), not: OTHERDAY.test(pre) }); k = d.b; } });
  const own = [...new Set(l.map((d) => d.own).filter(Boolean))], by = order || (own.length === 1 ? own[0] : ""), d = l.find((x) => x.day) || l.find((x) => !x.not); if (!d) return {};
  const r = d.ways ? d.ways[by] : d; return r ? { date: { y: r.y, m: r.m, d: r.d } } : { unclear: d.s };
}

/* ---------- One thing among the words ---------- */
/** The words that belong to word k: a date, a number, or the words up to a colon or a number. -> {a, b, date} */
export function group(ws, k) {
  for (let a = Math.max(0, k - 6); a <= k; a++) { const d = dateFrom(ws, a); if (d && d.b >= k) return d; }
  const num = (w) => w && DIGIT.test(w.s) && !COLON.test(w.s); let a = k, b = k;
  if (num(ws[k]) || lead(ws, k)) { if (!num(ws[k])) b++; while (num(ws[a - 1])) a--; while (num(ws[b + 1])) b++; if (lead(ws, a - 1)) a--; return { a, b }; }
  while (a > 0 && !COLON.test(ws[a - 1].s)) a--; while (b < ws.length - 1 && !COLON.test(ws[b].s) && !COLON.test(ws[b + 1].s)) b++; if (b + 1 < ws.length && COLON.test(ws[b + 1].s) && b === k && !COLON.test(ws[b].s)) b++;
  while (b > k && num(ws[b])) b--; return { a, b };
}
/** "INV" before "2026 0418": a few capital letters that open a number. After another word it is more likely a "NO". */
function lead(ws, k) { const w = ws[k], n = ws[k + 1]; return !!w && !!n && /^\p{Lu}{1,5}[-/]?$/u.test(w.s) && DIGIT.test(n.s) && (!k || COLON.test(ws[k - 1].s)); }
const isCode = (l) => l.some((w) => DIGIT.test(w.s)) && l.every((w, i) => DIGIT.test(w.s) || !LETTER.test(w.s) || (!i && l.length > 1 && /^\p{Lu}{1,5}[-/]?$/u.test(w.s))), kindOf = (l, date) => (date ? "date" : isCode(l) ? "code" : "text");
/** The found words as they go into a name. */
function clean(ws) { let s = say(ws).replace(/^[\s:#＃№,;.\-–]+|[\s:,;.]+$/gu, ""); for (const [a, b] of ["()", "[]"]) if (s.includes(a) !== s.includes(b)) s = s.replace(a, "").replace(b, ""); return s.trim(); }
/** "INV-2026-0418" -> ["A3", "-", "94", ...]: what kind of signs, and how many. */
const shape = (s) => (fold(s).match(/\p{L}[\p{L}\p{M}]*|\d+|\s+|./gu) || []).map((x) => (LETTER.test(x) ? "A" : /\d/.test(x) ? "9" : /\s/.test(x) ? " " : x) + (/[\p{L}\d]/u.test(x) ? x.length : ""));
const alike = (a, b) => a.length === b.length && a.every((x, i) => x === b[i] || (x[0] === "9" && b[i][0] === "9" && Math.abs(x.slice(1) - b[i].slice(1)) < 2)), MONEY = /^\D{0,4}\d{1,3}([.,' ]\d{2,3})*[.,]\d{2}\D{0,4}$/;

/* ---------- The rules ---------- */
const over = (w, L, z) => w.x < L.x2 + z * 0.3 && w.x2 > L.x - z * 0.3, span = (l) => ({ x: Math.min(...l.map((w) => w.x)), x2: Math.max(...l.map((w) => w.x2)) });
/** Words that name what follows: the last few without a number. start: nothing stands before them. */
function namer(ws, end) { let a = end; while (a > 0 && end - a < 5 && !DIGIT.test(ws[a - 1].s) && !(a < end && COLON.test(ws[a - 1].s))) a--; const l = ws.slice(a, end); return key(say(l)).length > 0 && (LETTER.test(say(l)) || /#/.test(say(l))) ? { l, start: !a || !(end - a === 5) } : null; }
const named = (n) => say(n.l).replace(/[\s:：]+$/, "");
/** Where the words of a rule stand from the words that name them, in heights of a letter. */
const distance = (L, V, rtl) => { const l = span(L), v = span(V), z = mid(V); return { gap: (rtl ? l.x - v.x2 : v.x - l.x2) / z, end: (rtl ? l.x - v.x : v.x2 - l.x2) / z }; };
/** Words without numbers and where they stand. Two pages of one form share them. */
const fixtures = (pg) => (pg.fixed ||= pg.rows.flatMap((R) => R.ps.filter((p) => !p.ws.some((w) => DIGIT.test(w.s)) && LETTER.test(say(p.ws))).map((p) => ({ p, key: key(say(p.ws)), x: p.x, y: R.y }))));
const oneForm = (l, pg) => { const o = fixtures(pg), n = l.filter((a) => o.some((b) => b.key === a.key && Math.abs(a.x - b.x) < 5 && Math.abs(a.y - b.y) < 5)).length; return n > 2 && n >= Math.min(l.length, o.length) * 0.35; };
/** What follows word e of a piece: here in the same piece, any: also in the next one. */
const after = (R, P, e) => { const here = P.ws.slice(e + 1).some((w) => w.key), n = R.ps[R.ps.indexOf(P) + (hasRtl(say(P.ws)) ? -1 : 1)]; return { here, any: here || (!!n && n.ws.some((w) => w.key)), look: [P.ws.slice(e).find((w, i) => (i ? !w.key : true) && COLON.test(w.s)) ? ":" : "", n && COLON.test(n.ws.at(-1).s) ? ":" : ""].join() }; };
/** The ways to find these words again, the safest first. pg: a read page, at: {r, p, a, b, date} */
export function waysOf(pg, at) {
  const R = pg.rows[at.r], P = R.ps[at.p], V = P.ws.slice(at.a, at.b + 1), kind = kindOf(V, at.date), ways = [], next = P.ws[at.b + 1], more = { kind, stop: next ? next.key : null, shape: shape(clean(V)), len: V.length };
  const beside = (n, rtl, same) => ways.push({ how: "after", label: key(say(n.l)), raw: named(n), start: n.start, geo: { same, ...distance(n.l, V, rtl) }, ...more });
  const here = namer(P.ws, at.a); if (here) beside(here, isRtl(say(P.ws)), true);
  else if (!at.a) {
    const l = R.ps[at.p - 1], r = R.ps[at.p + 1], fit = (q, rtl) => { if (!q || q.ws.some((w) => DIGIT.test(w.s)) || hasRtl(say(q.ws)) !== rtl) return null; const n = namer(q.ws, q.ws.length); return n && Math.abs(rtl ? q.x - P.x2 : P.x - q.x2) < 32 * R.z ? n : null; };
    const a = fit(l, false), b = fit(r, true); if (b && isRtl(say(V))) beside(b, true, false); if (a) beside(a, false, false); if (b && !isRtl(say(V))) beside(b, true, false);
  }
  const vs = span(V); for (let q = at.r - 1; q >= 0 && R.y - pg.rows[q].y < 4 * R.z; q--) {
    const p = pg.rows[q].ps.find((x) => x.ws.some((w) => over(w, vs, 0))); if (!p) continue; const some = p.ws.length > 5 ? p.ws.filter((w) => over(w, vs, R.z)) : p.ws; if (some.some((w) => DIGIT.test(w.s)) || !LETTER.test(say(some))) break;
    ways.push({ how: "under", label: key(say(some)), raw: named({ l: some }), start: some === p.ws, geo: { dy: (R.y - pg.rows[q].y) / R.z, ...(({ any, look }) => ({ alone: !any, look }))(after(pg.rows[q], p, p.ws.indexOf(some.at(-1)))) }, ...more }); break;
  }
  const good = ways.filter((w) => { const g = find(pg, w); return g.clean.length === 1 && g.clean[0].s === clean(V); });
  return [...good, { how: "place", box: boxOf(V), w: pg.w, h: pg.h, label: ways[0]?.label || "", geo: {}, ...more, ...(good[0] ? { peer: good[0] } : { fixed: fixtures(pg).filter((f) => f.p !== P) }) }];
}
/** Fewer than two letters apart. For words read from a picture. */
function near(a, b) { if (Math.abs(a.length - b.length) > 1) return false; let i = 0; while (i < a.length && a[i] === b[i]) i++; let j = 0; while (j < a.length - i && j < b.length - i && a[a.length - 1 - j] === b[b.length - 1 - j]) j++; return Math.max(a.length, b.length) - i - j <= 1; }
/** Every place where the naming words stand: [{r, p, a, e, full}] */
function labels(pg, rule) {
  const res = [], T = rule.label; pg.rows.forEach((R, r) => R.ps.forEach((P, p) => P.ws.forEach((w, e) => {
    if (!w.key) return; let s = "", a = e, part = null; for (let k = e; k >= 0 && s.length < T.length + 1; k--) { s = P.ws[k].key + s; a = k; if (s === T || (pg.loose && T.length > 5 && near(s, T))) { const b = P.ws[k - 1]; return res.push({ r, p, a, e, full: !rule.start || !b || COLON.test(b.s) || DIGIT.test(b.s) || !b.key }); } if (s.length > 4 && s.length >= T.length * 0.5 && T.endsWith(s)) part = k; else if (!T.endsWith(s) && !pg.loose) break; }
    if (part != null) res.push({ r, p, a: part, e, full: false });
  }))); return res;
}
const WHY = { part: "The words before it are a little different", far: "It stands at another place than in the page you tapped", more: "More words follow on the line", other: "It looks different from the others", date: "This is not a date I can read", two: "Found more than once", form: "This page does not look like the one you tapped", pair: "The word before it also stands elsewhere, with something else", empty: "nothing stands there", move: "It stands a little elsewhere on the page", next: "It may go on in the next line", signs: "Some letters could not be read", long: "This is long for a name" };
/** From words that may start with the wanted ones: {ws, date, why} or null. */
function take(ws, rule) {
  let i = 0; while (i < ws.length && !ws[i].key) i++; ws = ws.slice(i); if (!ws.length || (COLON.test(ws[0].s) && !DIGIT.test(ws[0].s))) return null; const why = [];
  if (rule.kind === "date") { const d = dateFrom(ws, 0); if (d) return { ws: ws.slice(0, d.b + 1), date: d.date, why }; if (!DIGIT.test(say(ws.slice(0, 3)))) return null; return { ws: ws.slice(0, 3), why: ["date"] }; }
  if (rule.kind === "code") {
    const pre = !DIGIT.test(ws[0].s); if (pre && !(ws[1] && /^\p{Lu}{1,5}[-/]?$/u.test(ws[0].s) && DIGIT.test(ws[1].s))) return null; let n = pre ? 2 : 1; while (ws[n] && DIGIT.test(ws[n].s) && !COLON.test(ws[n].s) && ws[n].key !== rule.stop) n++;
    const r = ws[n]; if (r && r.key && r.key !== rule.stop) why.push("more"); if (dateFrom(ws, 0)) why.push("other"); return { ws: ws.slice(0, n), why, next: r && /^\p{L}[\p{L}\p{M}]{2,}$/u.test(r.key) ? r.key : "" };
  }
  let n = 0; while (n < ws.length && !(rule.stop && ws[n].key === rule.stop) && !COLON.test(ws[n].s)) n++; if (!n) return null; if (n === ws.length ? rule.stop : ws[n].key !== rule.stop) why.push("more");
  const l = ws.slice(0, n), s = say(l); if (!LETTER.test(s)) return null; if (l.some((w) => DIGIT.test(w.s))) why.push("other"); if (s.length > 80) why.push("long"); return { ws: l, why };
}
/** A long name that fills its column goes on below: then only half of it was read. */
function goesOn(pg, V) {
  const s = say(V), R = pg.rows[V[0].r]; if (/[-–/&,]$/.test(s)) return true; if (s.length < 24 || DIGIT.test(s)) return false; const v = span(V), z = R.z; let k = V[0].r + 1; const b = pg.rows[k]?.ps.find((p) => over(p, v, 0)); if (!b || pg.rows[k].y - R.y > z * 1.8 || !(Math.abs(b.x - v.x) < z * 0.6 || Math.abs(b.x2 - v.x2) < z * 0.6)) return false;
  return pg.rows.slice(k, k + 4).every((q) => q.ps.every((p) => !over(p, v, 0) || p.x2 - p.x <= v.x2 - v.x + z));
}
const memo = new WeakMap();
/** What a rule finds on a page: {clean: [...], odd: [...], seen: the naming words are there}. Each: {ws, s, date, why: [], geo: a name for its place, tag: words that name it} */
export function find(pg, rule) {
  let m = memo.get(pg); if (!m) memo.set(pg, (m = new Map())); if (m.has(rule)) return m.get(rule); const res = [], put = (t, why, geo, tag) => { if (!t) return; const s = clean(t.ws); if (!s) return; if (/[\uFFFD\uE000-\uF8FF]/.test(s)) t.why.push("signs"); if (rule.kind === "text" && goesOn(pg, t.ws)) t.why.push("next"); if (rule.kind === "code" && /[-/]$/.test(say(t.ws))) t.why.push("next"); res.push({ ...t, s, why: [...why, ...t.why], geo, tag }); }; let seen = false, whole = false;
  if (rule.how === "place") place(pg, rule, put);
  else for (const h of labels(pg, rule)) {
    seen = true; if (h.full) whole = true; const R = pg.rows[h.r], P = R.ps[h.p], L = P.ws.slice(h.a, h.e + 1), z = R.z, why = h.full ? [] : ["part"], rtl = hasRtl(say(L)), g = rule.geo;
    const side = () => { const rest = P.ws.slice(h.e + 1).filter((w) => w.key), Q = rest.length ? P : R.ps[h.p + (rtl ? -1 : 1)], t = Q && take(rest.length ? P.ws.slice(h.e + 1) : Q.ws, rule); if (!t) return; const d = distance(L, t.ws, rtl), ok = rest.length || d.gap < 1.6 || (rule.how === "after" && !g.same && (Math.abs(d.gap - g.gap) <= 3 || Math.abs(d.end - g.end) <= 1)); if (d.gap < 40) put(t, why, ok && rule.how === "after" ? "" : "a" + (rest.length ? 0 : 1 + Math.round(d.gap / 3)), L); return true; };
    const below = () => { const l = span(L), most = Math.max(2.6, (g.dy || 0) * 1.6 + 0.5); for (let q = h.r + 1; q < pg.rows.length; q++) { const B = pg.rows[q], dy = (B.y - R.y) / z; if (dy > most) return; const p = B.ps.find((x) => x.ws.some((w) => over(w, l, z))); if (!p) continue; let k = p.ws.findIndex((w) => over(w, l, z)); if (rule.kind !== "text" || p.ws.some((w) => COLON.test(w.s))) k = group(p.ws, k).a; else k = 0; const t = take(p.ws.slice(k), rule); if (t) put(t, k && !p.ws[k - 1].key ? [...why, "more"] : why, rule.how === "under" && !odd && dy <= (g.dy || 0) * 1.6 + 0.5 ? "" : "u" + Math.round(dy), L); return !!t; } };
    const f = after(R, P, h.e), odd = rule.how === "under" && (f.here || (f.any && (g.alone || f.look !== g.look))); if (rule.how === "after" || odd) side() || below(); else below() || side(); // a value beside its word, where the example has it below
  }
  const r = { clean: res.filter((x) => !x.why.includes("part")), odd: whole ? [] : res.filter((x) => x.why.includes("part")), seen }; m.set(rule, r); return r;
}
function place(pg, rule, put) {
  const fx = Math.abs(pg.w - rule.w) > 3 ? pg.w / rule.w : 1, fy = Math.abs(pg.h - rule.h) > 3 ? pg.h / rule.h : 1, [x0, y0, x1, y1] = rule.box, X = { x: x0 * fx, x2: x1 * fx }, Y = ((y0 + y1) / 2) * fy; let best = null;
  for (const R of pg.rows) for (const P of R.ps) { const b = boxOf(P.ws), dy = Math.abs((b[1] + b[3]) / 2 - Y) / R.z; if (dy < 1.3 && (!best || dy < best.dy)) { const k = P.ws.map((w, i) => i).filter((i) => over(P.ws[i], X, R.z)); if (k.length) best = { R, P, dy, k }; } } if (!best) return;
  const { P, R, dy, k } = best; let t = null, i = 0; for (const q of k) { const g = group(P.ws, q); i = rule.kind === "text" && !P.ws.some((w) => COLON.test(w.s)) && !rule.label ? 0 : g.a; if ((t = take(P.ws.slice(i), rule))) break; } if (!t) return;
  const v = span(t.ws), why = [], z = R.z, by = i ? null : R.ps[R.ps.indexOf(P) - 1]?.ws, n = i ? namer(P.ws, i) : by && !by.some((w) => DIGIT.test(w.s)) ? namer(by, by.length) : null; if (dy > 0.6 || (Math.abs(v.x - X.x) > 1.5 * z && Math.abs(v.x2 - X.x2) > 1.5 * z)) why.push("move");
  const s = clean(t.ws), q = rule.peer && find(pg, rule.peer).clean; // the word that names it has to say the same
  if (q ? !q.some((x) => x.s === s && !x.geo && !x.why.length) : rule.label && !(n && key(say(n.l)).endsWith(rule.label))) why.push("part"); if (!q && !oneForm(rule.fixed, pg)) why.push("form"); if (q?.some((x) => x.s !== s)) why.push("pair"); put(t, why, "", n?.l);
}

/* ---------- All files together ---------- */
const FEW = 3, uniq = (l) => l.filter((x, i) => l.findIndex((y) => fold(y.s).toLowerCase() === fold(x.s).toLowerCase()) === i), many = (n, w) => `${n.toLocaleString("en")} ${w}${n === 1 ? "" : "s"}`;
/** Finds the words of block b in every file. Puts d.got[b.id] = {s, date, ws, page, why: [words], wait} there. why is empty only when everything speaks for it. */
export function settle(docs, b) {
  const l = docs.map((d) => {
    const pg = d.pg?.[b.page], fix = d.fix?.[b.id]; if (fix) return { d, g: { ...fix, why: [], by: "you" } }; if (!pg) return { d, g: { s: "", why: [], wait: true } }; if (pg.no) return { d, g: { s: "", why: [pg.no], shut: true } };
    const all = b.rules.map((r) => [r, find(pg, r)]), clean = uniq(all.flatMap(([r, x]) => x.clean.map((q) => ({ ...q, rule: r })))), odd = uniq(all.flatMap(([r, x]) => x.odd.map((q) => ({ ...q, rule: r })))), g = clean[0] || odd[0];
    if (!g) return { d, g: { s: "", why: [all.some(([, x]) => x.seen) ? `“${b.rules.find((r) => r.raw)?.raw}” is there, but ${WHY.empty}` : b.rules.length > 1 ? "None of your examples fits here" : b.rules[0].how === "place" ? "Nothing found at that place" : `“${b.rules[0].raw}” is not on this page`] } };
    const why = g.why.map((k) => WHY[k]); if (clean.length > 1) why.unshift(`${WHY.two}: ${clean.slice(0, 3).map((x) => x.s).join(", ")}`); return { d, g: { ...g, page: b.page, why, note: pg.scanned ? "Read from a picture. Compare each letter" : pg.earlier ? "This scan was read by another program. Compare each letter" : "" } };
  });
  const found = l.filter(({ g }) => g.s && !g.by), codes = b.kind === "code"; for (const x of found) x.sh = shape(x.g.s);
  for (const x of found) {
    const { g, sh } = x, fine = ({ g: q }) => !q.why.length || (codes && !!q.next && q.next === g.next && q.why.length === 1 && q.why[0] === WHY.more), plain = (y) => fine(y) && !MONEY.test(y.g.s), kin = new Set(), crowd = codes && plain(x) && found.some((y) => { if (y.g.geo === g.geo && alike(y.sh, sh) && plain(y)) kin.add(y.g.s); return kin.size >= FEW; }), one = b.rules.some((r) => alike(r.shape, sh)); x.odd = []; x.free = codes && crowd; // many numbers of one kind with the same word behind them
    if (g.geo && !(codes && crowd)) x.odd.push(WHY.far); if (codes && !one && !crowd && !g.why.includes(WHY.other)) x.odd.push(`${WHY.other}: ${many(g.s.length, "letter or number").replace("letter or numbers", "letters and numbers")}`);
  }
  for (const x of found) if (x.free) x.g.why = []; for (const x of found) x.g.why.push(...x.odd.filter((t) => !x.g.why.includes(t))); const twins = new Map();
  if (codes) { for (const { g } of l) if (g.s) { const k = fold(g.s).toLowerCase(); twins.set(k, [...(twins.get(k) || []), g]); } for (const t of twins.values()) if (t.length > 1) for (const g of t) g.why.push((g.twin = `${many(t.length, "file")} have “${g.s}”`)); }
  if (b.kind === "date" && b.form !== "raw") {
    const ds = l.filter(({ g }) => g.date), said = new Set(ds.map(({ g }) => g.date.own).filter(Boolean)); for (const { g } of ds) { const w = g.date.ways; if (!w) continue; const v = b.order && w[b.order]; if (v) { g.date = { ...v }; if ([...said].some((o) => o !== b.order)) g.why.push("Other files here write day and month the other way round"); } else { g.ask = w; g.date = null; g.why.push(`Day or month first in ${g.s}?`); } }
  }
  for (const { d, g } of l) { if (g.note && g.s && !g.by) g.why.push(g.note); (d.got ||= {})[b.id] = g; }
}
/** A number that may lead to an account or a person. */
export const secret = (s) => { const t = fold(s).replace(/[\s-]/g, ""); return /^\+?\d{9,19}$/.test(t) || /^[A-Z]{5}\d{4}[A-Z]$/i.test(t) || /^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/i.test(t) || /@/.test(t); };

/* ---------- Reading: one thing at a time, what the person looks at comes first ---------- */
const queue = []; let running = false;
const lane = (rank, fn, limit = 30000) => new Promise((ok, no) => { queue.push({ rank, fn, ok, no, limit }); if (!running) go(); });
async function go() { running = true; while (queue.length) { let k = 0; queue.forEach((q, i) => { if (q.rank > queue[k].rank) k = i; }); const [q] = queue.splice(k, 1); let t; try { q.ok(await Promise.race([q.fn(), new Promise((_, no) => (t = setTimeout(() => no(new Error("slow")), q.limit)))])); } catch (e) { q.no(e); } clearTimeout(t); } running = false; }
let held = null; // the file that was opened last stays open for a moment
const letGo = () => { clearTimeout(held?.t); held?.task.destroy().catch(() => {}); held = null; };
/** The open PDF of a file of the list. Only inside lane(). */
async function opened(d) {
  if (held?.d === d && held.pw === d.pw) return held.doc; letGo(); const task = await openBlob(d.file); let tried = false;
  const doc = await new Promise((ok, no) => { task.onPassword = (again) => { if (d.pw && !tried) { tried = true; again(d.pw); } else no(new DOMException("locked", "PasswordException")); }; task.promise.then(ok, no); }).catch((e) => { task.destroy().catch(() => {}); throw e; });
  held = { d, doc, task, pw: d.pw, t: setTimeout(function end() { if (running) held.t = setTimeout(end, 5000); else letGo(); }, 20000) }; return doc;
}
export const isPdf = (d) => /\.pdf$/i.test(d.name) || d.file.type === "application/pdf";
const LOCKED = "This PDF is locked", PICTURE = "This page is a picture, and its words are not read yet";
const keepPage = (d, n, r, more) => { const v = r.page.getViewport({ scale: 1 }); return (d.pg[n] = { rows: layout(r.items), w: v.width, h: v.height, rot: v.rotation, ...more }); };
/** Reads page n (from 0) of a file. Puts d.pg[n] = {rows, w, h, rot} or {no: why not} there. */
async function readOne(d, n) {
  d.pg ||= {}; if (!isPdf(d)) return (d.pg[n] = { no: "Not a PDF" });
  try {
    const doc = await opened(d); d.sheets = doc.numPages; if (n >= doc.numPages) return (d.pg[n] = { no: `This PDF has no page ${n + 1}` });
    const r = await readPage(await doc.getPage(n + 1), { ocr: "off" }), ink = r.draw.ink, len = (l) => l.reduce((x, k) => x + k.s.trim().length, 0), pg = keepPage(d, n, r, { earlier: len(ink.filter((k) => k.hidden)) > len(ink) * 0.5 });
    if (r.needs) Object.assign(pg, { no: PICTURE, needs: true, rows: [] }); else if (!pg.rows.length) pg.no = "No words on this page"; return pg;
  } catch (e) { if (e?.name === "Stopped") throw e; return (d.pg[n] = e?.name === "PasswordException" ? { no: LOCKED, locked: true } : { no: e?.message === "slow" ? "This PDF took too long to read" : "This PDF could not be read" }); }
}
async function readPicture(d, n, langs, onProgress) {
  const r = await readPage(await (await opened(d)).getPage(n + 1), { ocr: "always", langs, onProgress }); if (!r.scanned) return Object.assign(d.pg[n], { no: "No words could be read in this picture", needs: false, tried: true });
  const pg = keepPage(d, n, r, { scanned: true, loose: true }); if (!pg.rows.length) pg.no = "No words could be read in this picture"; return pg;
}
/** A small cut of the page: what was read, with what stands before it. */
async function snip(d, g, W) {
  const pg = await (await opened(d)).getPage(g.page + 1), P = d.pg[g.page], [x0, y0, x1, y1] = g.box, near = g.tag?.length && boxOf(g.tag), z = mid(g.ws), dpr = Math.min(3, devicePixelRatio || 1), k = Math.max(0.35, Math.min(19 / z, (W - 24) / (x1 - x0))), over = near && near[3] < y0 + z * 0.3 && y0 - near[1] < z * 5 ? near[1] : y0, H = Math.max(44, Math.min(110, (y1 - over) * k + 20));
  const u = near && Math.abs((near[1] + near[3]) / 2 - (y0 + y1) / 2) < z ? [Math.min(x0, near[0]), Math.max(x1, near[2])] : [x0, x1], whole = (u[1] - u[0]) * k < W - 20, up = over < y0 && (y1 - over) * k + 20 <= 110, cx = whole ? (u[0] + u[1]) / 2 : near && near[0] > x0 ? x0 + (W / 2 - 12) / k : x1 - (W / 2 - 12) / k, X = cx - W / 2 / k, Y = ((up ? over : y0) + y1) / 2 - H / 2 / k, s = k * dpr, c = el("canvas", { role: "img", "aria-label": `Cut from the page: ${g.s}` });
  c.width = Math.round(W * dpr); c.height = Math.round(H * dpr); c.style.width = W + "px"; c.style.height = H + "px"; const x = c.getContext("2d"); await pg.render({ canvas: c, canvasContext: x, viewport: pg.getViewport({ scale: s, rotation: P.rot, offsetX: -X * s, offsetY: -Y * s }), background: "#fff", annotationMode: 1 }).promise;
  x.setTransform(1, 0, 0, 1, 0, 0); const b = [(x0 - X) * s - 4 * dpr, (y0 - Y) * s - 3 * dpr, (x1 - x0) * s + 8 * dpr, (y1 - y0) * s + 6 * dpr]; for (const [q, w] of [["#0D1B5E", 4], ["#FFD23F", 2]]) { x.strokeStyle = q; x.lineWidth = w * dpr; x.strokeRect(...b); } return c;
}

/* ---------- Answers only to what was there to be seen ---------- */
const seenAt = { list: 0, card: 0 }, CALM = 500;
/** Something new came up in the list, on the card of the page, or in both. For a moment no tap there counts as an answer, so the second tap of a double tap says nothing. */
const moved = (...l) => { for (const k of l.length ? l : ["list", "card"]) seenAt[k] = performance.now(); }, early = (k = "list") => performance.now() - seenAt[k] < CALM, sure = (fn, k) => (...a) => { if (!early(k) && !(a[0]?.detail > 1)) return fn(...a); };

const MONTH = "January February March April May June July August September October November December".split(" "), longDate = ({ y, m, d }) => dayWay === "en-US" ? `${MONTH[m - 1]} ${d}, ${y}` : `${d} ${MONTH[m - 1]} ${y}`;
const quoted = (r) => (r.how === "place" ? "At this place on the page" : `${r.how === "under" ? "Under" : "After"} ${/\s/.test(r.raw) ? "the words" : "the word"} “${r.raw}”`);

/* ---------- On the page of Rename ---------- */
/** api: {docs(), blocks(), snap(), draw(), put(block, d, fix): a new or changed block, meter, tell(words), focus(d), text(date, form), working(), next(d): the next name to check, left(): how many, unsure(d), okay(list)} */
export function spots(api) {
  const big = matchMedia("(min-width:1000px)"), docs = api.docs, mine = () => api.blocks().filter((b) => b.type === "spot"), on = () => mine().length > 0; let want = null, reading = false;
  const pagesOf = () => [...new Set([...mine().map((b) => b.page), ...(want != null ? [want] : [])])], unread = () => { for (const n of pagesOf()) for (const d of docs()) if (!d.pg?.[n]) return [d, n]; return null; };

  /* ----- the page that is tapped ----- */
  let v = null, turn = 0, zoom = 1, cur = 0; // v: {d, b: block or null, page, sel: {r, p, a, b, date}, ways, way}
  const pic = el("canvas", { "aria-hidden": "true" }), marks = el("div.spt-ms"), sheet = el("div.spt-pg", { tabindex: "0", role: "listbox", "aria-label": "Words on the page. Arrow keys go from one to the next, Enter takes it" }, pic, marks), scroller = el("div.spt-sc", {}, sheet), name = el("bdi"), hint = el("p.spt-h", { role: "status" }), card = el("div.spt-card"), pageNo = el("span"), back = button("Page before", () => leaf(-1)), forth = button("Next page", () => leaf(1)), pager = el("div.spt-pn", {}, back, pageNo, forth);
  const less = button("Smaller", () => size(-1), ".ghost.small", { "aria-label": "Make the page smaller" }), plus = button("Larger", () => size(1), ".ghost.small", { "aria-label": "Make the page larger" }), shut = button("Close", () => close()), which = el("div.spt-wh", { role: "group", "aria-label": "Which words" });
  const view = el("div.spt-v", {}, el("div.spt-top", {}, el("p.spt-n", {}, name), shut), which, hint, el("div.spt-bar", {}, pager, less, plus), scroller, card), aside = el("aside.spt-side", { hidden: true, "aria-label": "The page" }), box = el("dialog.spt-d", { "aria-label": "The page", oncancel: (e) => { e.preventDefault(); close(); } });
  const seat = () => { if (!v) return; if (big.matches) { if (box.open) box.close(); aside.append(view); aside.hidden = false; } else { aside.hidden = true; box.append(view); if (!box.isConnected) document.body.append(box); if (!box.open) box.showModal(); } }; big.addEventListener("change", () => { seat(); draw(); if (!big.matches && v && !v.sel && !v.fresh) close(); });
  const SIZES = [1, 1.5, 2.2, 3.2]; function size(by) { zoom = Math.min(SIZES.length - 1, Math.max(0, zoom - 1 + by)) + 1; const x = (scroller.scrollLeft + scroller.clientWidth / 2) / sheet.clientWidth, y = (scroller.scrollTop + scroller.clientHeight / 2) / sheet.clientHeight; fit(); scroller.scrollLeft = x * sheet.clientWidth - scroller.clientWidth / 2; scroller.scrollTop = y * sheet.clientHeight - scroller.clientHeight / 2; paint(); }
  const fit = () => { sheet.style.width = SIZES[zoom - 1] * 100 + "%"; less.disabled = zoom === 1; plus.disabled = zoom === SIZES.length; };
  const page = () => v && v.d.pg?.[v.page];
  /** Shows a file. fresh: words for a new block, or for b anew. */
  async function open(d, { b = null, fresh = false, page: n, quiet, step } = {}) {
    if (api.working()) return; const was = v; b = mine().find((x) => x.id === b?.id) || (fresh ? null : mine().find((x) => !d.got?.[x.id]?.s) || mine().find((x) => d.got[x.id].why?.length) || mine()[0] || null); v = { d, b, fresh, page: n ?? (fresh ? 0 : d.fix?.[b?.id]?.page ?? b?.page ?? 0), sel: null, ways: [], way: 0, step: step || (quiet && was?.step), from: quiet ? null : document.activeElement }; if (quiet && was) v.from = was.from; if (fresh) want = v.page; zoom = 1; fit(); seat(); moved(); await look(); if (v?.d === d && step && !view.contains(document.activeElement)) sheet.focus({ preventScroll: true }); if (!quiet && (v?.d === d || v?.fresh)) { sheet.focus({ preventScroll: true }); if (big.matches) aside.parentNode.scrollIntoView({ block: "start" }); }
  }
  function close() { const f = !v?.step && v?.from, at = v?.step && v.d; v = null; turn++; over(); want = null; if (box.open) box.close(); aside.hidden = true; for (const c of [pic]) c.width = c.height = 1; moved(); api.draw(); if (f?.isConnected && !f.disabled) f.focus({ preventScroll: true }); else api.focus?.(at); }
  /** On a wide screen the choices stand beside the page, over the list, so the page keeps its size. */
  const over = () => { const o = !!v?.sel && big.matches; aside.classList.toggle("spt-over", o); if (aside.nextElementSibling) aside.nextElementSibling.inert = o; };
  async function leaf(by) { if (!v) return; v.page = Math.min((v.d.sheets || 1) - 1, Math.max(0, v.page + by)); v.sel = null; if (v.fresh) want = v.page; await look(); const l = by < 0 ? back : forth; if (l.disabled && document.activeElement === document.body) sheet.focus(); }
  /** The first file whose words can be tapped. One that could not be read is passed over. */
  const shutOut = (d) => Object.values(d.pg || {}).some((p) => p.no && !p.needs && !p.later && !p.locked && !/has no page/.test(p.no)), first = () => { const l = docs().filter(isPdf); return l.find((d) => !shutOut(d)) || l[0]; };
  async function look() {
    const me = ++turn, { d, page: n } = v; v.shown = false; marks.replaceChildren(); pic.style.opacity = "0"; draw(); let pg = d.pg?.[n]; if (!pg) { hint.textContent = "Opening the page…"; try { pg = await lane(3, () => readOne(d, n)); } catch { pg = d.pg?.[n]; } } if (me !== turn) return;
    if (v.fresh && !v.b && !n && pg?.no && shutOut(d)) { const x = first(); if (x && !shutOut(x)) { api.tell(`${d.name}: ${pg.no}. The next file is open.`); v.d = x; return look(); } }
    sheet.style.aspectRatio = pg?.w ? `${pg.w}/${pg.h}` : "3/2"; if (!pg?.w) v.shown = true; draw(); paint(); if (v.fresh && !on()) pump(); else api.draw();
  }
  async function paint() {
    const me = turn, { d, page: n } = v, pg = page(); if (!pg?.w) return; const W = Math.min(2600, Math.max(280, sheet.clientWidth) * Math.min(2.5, devicePixelRatio || 1));
    for (let k = 0; k < 2; k++) try { await lane(3, async () => { if (me !== turn) return; const c = await render(await (await opened(d)).getPage(n + 1), { width: W, rotation: pg.rot }); if (me !== turn) return; pic.width = c.width; pic.height = c.height; pic.getContext("2d").drawImage(c, 0, 0); pic.style.opacity = ""; c.width = c.height = 0; if (!v.shown) { v.shown = true; if (v.step) moved("card"); } }); return; } catch (e) { if (k) console.warn(e); }
    if (me === turn) v.shown = true;
  }
  /** The pieces of the page that can be tapped, in the order they are read. */
  const piecesOf = (pg) => (pg.tap ||= pg.rows.flatMap((R, r) => (isRtl(say(R.ps.flatMap((p) => p.ws))) ? [...R.ps].reverse() : R.ps).flatMap((P) => { const l = []; for (let k = 0; k < P.ws.length; ) { const g = group(P.ws, k), b = Math.max(k, g.b), a = Math.max(k, g.a); if (/[\p{L}\p{N}]/u.test(say(P.ws.slice(a, b + 1)))) l.push({ r, p: P.ws[0].p, a, b, date: a === g.a ? g.date : dateIn(P.ws.slice(a, b + 1)), box: boxOf(P.ws.slice(a, b + 1)) }); k = b + 1; } return l; })));
  const wordsOf = (s) => page().rows[s.r].ps[s.p].ws.slice(s.a, s.b + 1), put = (n, [x0, y0, x1, y1], pg, m = 2) => { Object.assign(n.style, { left: ((x0 - m) / pg.w) * 100 + "%", top: ((y0 - m) / pg.h) * 100 + "%", width: ((x1 - x0 + 2 * m) / pg.w) * 100 + "%", height: ((y1 - y0 + 2 * m) / pg.h) * 100 + "%" }); return n; };
  function draw() {
    if (!v) return; const { d, b, sel, fresh } = v, pg = page(), g = b && d.got?.[b.id], f = document.activeElement, at = view.contains(f) && f.dataset.k; name.textContent = d.name; pageNo.textContent = `Page ${v.page + 1} of ${d.sheets || "…"}`; pager.hidden = !(d.sheets > 1); back.disabled = !v.page; forth.disabled = v.page + 1 >= (d.sheets || 1);
    const two = mine(); which.hidden = fresh || two.length < 2; which.replaceChildren(...two.map((x) => button(x.rules[0].raw || "Place", () => { v.b = x; v.sel = null; v.page = d.fix?.[x.id]?.page ?? x.page; look(); }, ".ghost.small", { "aria-pressed": String(x === b), "data-k": "w" + x.id })));
    hint.textContent = pg?.no ? pg.no + "." : fresh ? (sel ? "" : "Tap the words that should be the name.") : sel ? "" : g?.s ? "Not right? Tap the right words on the page." : `Tap the words for ${two.length > 1 ? "this part of " : ""}the name of this file.`; hint.hidden = !hint.textContent;
    const l = pg && !pg.no ? piecesOf(pg) : [], shown = []; cur = Math.min(cur, Math.max(0, l.length - 1)); marks.replaceChildren();
    if (pg && !pg.no) {
      l.forEach((s, i) => { const o = put(el("div.spt-w", { id: "spt-w" + i, role: "option", "aria-selected": String(!!sel && s.r === sel.r && s.p === sel.p && s.a <= sel.b && s.b >= sel.a), "aria-label": say(pg.rows[s.r].ps[s.p].ws.slice(s.a, s.b + 1)) }), s.box, pg, 1); if (i === cur) o.classList.add("spt-cur"); shown.push(o); }); const tag = sel ? v.ways[v.way]?.tag : v.page === g?.page && g.tag, done = sel ? wordsOf(sel) : v.page === g?.page && g?.ws;
      if (tag?.length) shown.push(put(el("i.spt-tag"), boxOf(tag), pg)); if (done?.length) shown.push(put(el("i.spt-on"), g && !sel ? g.box || boxOf(done) : boxOf(done), pg, 3)); marks.append(...shown); sheet.setAttribute("aria-activedescendant", "spt-w" + cur);
    }
    over(); card.replaceChildren(...(sel ? choose() : fresh ? [] : state())); card.hidden = !card.children.length; if (at) [...view.querySelectorAll("[data-k]")].find((x) => x.dataset.k === at)?.focus({ preventScroll: true });
  }
  function pick(s) { const same = v.sel && s.r === v.sel.r && s.p === v.sel.p && s.a === v.sel.a && s.b === v.sel.b; if (same) return; v.sel = s; v.done = false; const pg = page(); v.ways = waysOf(pg, s).map((r) => ({ ...r, tag: r.how === "place" ? null : find(pg, r).clean[0].tag })); v.way = 0; moved("card"); draw(); api.tell(`Taken: ${say(wordsOf(s))}`); if (!big.matches) requestAnimationFrame(() => { const m = marks.querySelector(".spt-on"), a = m?.getBoundingClientRect(), z = scroller.getBoundingClientRect(); if (a && (a.bottom > z.bottom - 8 || a.top < z.top)) scroller.scrollTop += a.top - z.top - z.height / 2; }); }
  sheet.addEventListener("click", (e) => {
    const pg = page(); if (!pg || pg.no || early("card")) return; const r = sheet.getBoundingClientRect(), k = r.width / pg.w, x = (e.clientX - r.left) / k, y = (e.clientY - r.top) / k; let best = null, far = 26 / k;
    piecesOf(pg).forEach((s, i) => { const [a, b, c, q] = s.box, n = Math.hypot(Math.max(a - x, 0, x - c), Math.max(b - y, 0, y - q) * 1.4); if (n < far) { far = n; best = i; } }); if (best != null) { cur = best; pick(piecesOf(pg)[best]); }
  });
  sheet.addEventListener("keydown", (e) => {
    const pg = page(); if (!pg || pg.no || e.ctrlKey || e.metaKey || e.altKey) return; const l = piecesOf(pg), at = l[cur]; if (!at) return; let to = null;
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); if (!e.repeat) pick(at); return; } const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (step) to = cur + step * (hasRtl(say(pg.rows[at.r].ps[at.p].ws)) ? -1 : 1); else if (e.key === "Home") to = 0; else if (e.key === "End") to = l.length - 1;
    else if (/^Arrow(Up|Down)$/.test(e.key)) { const s = e.key === "ArrowUp" ? -1 : 1, rs = l.map((q) => q.r).filter((r) => (r - at.r) * s > 0), r = s < 0 ? Math.max(...rs) : Math.min(...rs), c = (at.box[0] + at.box[2]) / 2; let n = 1e9; l.forEach((q, i) => { const w = Math.max(q.box[0] - c, 0, c - q.box[2]); if (q.r === r && w < n) { n = w; to = i; } }); if (to == null) to = cur; } else return;
    e.preventDefault(); if (to < 0 || to >= l.length) return; marks.children[cur]?.classList.remove("spt-cur"); cur = to; const o = marks.children[cur]; o.classList.add("spt-cur"); sheet.setAttribute("aria-activedescendant", o.id); o.scrollIntoView({ block: "nearest", inline: "nearest" });
  });
  /** Nothing is tapped: is this name right, and on to the next one. The answer counts only when the page was there to be seen. */
  function state() {
    const { d, b } = v, r = api.nameOf(d), open = r && api.unsure(d), n = api.left(); if (!r || !on() || reading || r.wait || (!open && !n)) return [];
    const whole = mine().every((x) => d.got?.[x.id]?.s), asked = mine().some((x) => d.got?.[x.id]?.ask), next = api.next(d);
    return [el("p.spt-t", {}, v.done ? "New name: " : "Name now: ", el("bdi", {}, r.name), open && el("small", {}, `${r.check[0]}.`)), el("p.acts", {}, open && !asked && button(whole ? "It is right" : "Keep this name", sure(() => { if (!v?.shown) return; api.okay([d]); if (api.left()) go2(); else { api.tell("All names are checked."); if (big.matches) { draw(); sheet.focus({ preventScroll: true }); } else close(); } }, "card"), ".ghost", { "data-k": "right" }), next && next !== d && button(open ? `Skip, ${many(n - 1, "other")} left` : `Next one, ${n} left`, sure(go2, "card"), open ? ".ghost" : "", { "data-k": "next" }))];
  }
  const go2 = () => { const x = v && api.next(v.d); if (x) { const wide = big.matches; open(x, { quiet: true, step: true }); if (wide) bring(x, 0); } };
  /** The next name to check comes to the place of the one just answered. */
  const bring = (x, y) => requestAnimationFrame(() => { const top = x.tr.getBoundingClientRect().top; if (y || top < 180 || top > innerHeight * 0.55) scrollBy(0, top - (y || innerHeight * 0.3)); });
  /** What a rule would do for all files: how many it finds. */
  const reach = (rule, n) => { let hit = 0, all = 0; for (const d of docs()) { const pg = d.pg?.[n]; if (!pg) continue; all++; if (!pg.no && find(pg, rule).clean.length) hit++; } return { hit, all }; };
  function choose() {
    const { sel, d, b, fresh, ways } = v, pg = page(), P = pg.rows[sel.r].ps[sel.p].ws, V = wordsOf(sel), date = dateIn(V), s = clean(V), res = [], left = docs().filter((x) => !x.pg?.[v.page]).length;
    res.push(el("p.spt-t", {}, "Take: ", el("bdi", {}, s), date && el("small", {}, date.ways ? " Which is the day and which the month is asked next." : ` It is written as ${api.text(date, b?.form && b.form !== "raw" ? b.form : "iso")}.`)));
    if (P.length > 1) { const from = Math.max(0, Math.min(sel.a - 4, P.length - 12)); res.push(el("div.spt-ch", { role: "group", "aria-label": "Tap a word to add it or to leave it out" }, P.slice(from, Math.max(from + 12, sel.b + 2)).map((w, i) => { const k = from + i, in_ = k >= sel.a && k <= sel.b; return button(w.s, () => { let { a, b: z } = sel; if (!in_) { a = Math.min(a, k); z = Math.max(z, k); } else if (a === z) return; else if (k === a) a++; else if (k === z) z--; else a = z = k; const t = { ...sel, a, b: z }; t.date = dateIn(P.slice(a, z + 1)); pick(t); }, ".ghost.small", { "aria-pressed": String(in_), dir: "auto", "data-k": "c" + k }); }))); }
    if (!s) return [...res, el("p.small", {}, "Tap words with letters or numbers.")];
    if (secret(s)) res.push(el("p.spt-pr", {}, "This number will be in the file name. Everybody who sees the file sees it."));
    if (fresh) {
      if (docs().length > 1) res.push(el("fieldset.spt-f", {}, el("legend", {}, "How to find it in the other files"), ways.map((r, i) => { const { hit, all } = reach(r, v.page); return el("label", {}, el("input", { type: "radio", name: "spt-way", checked: i === v.way, "data-k": "r" + i, onchange: () => { v.way = i; draw(); } }), el("span", {}, el("b", {}, quoted(r)), el("small", {}, `${r.how === "place" ? "For forms that are always the same. " : ""}Finds something in ${hit} of ${all}${left ? " files read so far" : all === 1 ? " file" : " files"}.`))); })));
      res.push(el("p.acts", {}, button("Use these words", sure(() => use(true), "card"), "", { "data-k": "ok" }), button("Cancel", () => close(), ".ghost", { "data-k": "no" })));
    } else {
      const more = ways.map((r) => ({ r: { ...r, kind: b.kind }, n: docs().filter((x) => { const g = x.got?.[b.id], q = x.pg?.[v.page]; return x !== d && v.page === b.page && g && !g.s && !g.by && q && !q.no; }).filter((x) => find(x.pg[v.page], r).clean.length).length })).sort((x, y) => y.n - x.n)[0], fits = more?.n > 0 && kindOf(V, date) === b.kind && b.rules.length < 5;
      if (b.kind === "date" && !date) res.push(el("p.small", {}, "The other files have a date here. These words are used as they are."));
      res.push(el("p.acts", {}, fits && button(`Use it, and for ${many(more.n, "more file")} like it`, sure(() => use(false, more.r), "card"), "", { "data-k": "all" }), button(fits ? "Only for this file" : "Use for this file", sure(() => use(false), "card"), fits ? ".ghost" : "", { "data-k": "ok" }), button("Cancel", () => { v.sel = null; moved(); if (big.matches) { draw(); sheet.focus(); } else close(); }, ".ghost", { "data-k": "no" })), fits && el("p.small", {}, `“For ${many(more.n, "more file")}” means: ${quoted(more.r).replace(/^./, (c) => c.toLowerCase())}, where nothing was found before.`));
    } return res.filter(Boolean);
  }
  function use(all, extra) {
    const { d, sel, ways, way, page: n } = v, b = mine().find((x) => x.id === v.b?.id), V = wordsOf(sel), date = dateIn(V) || undefined, got = { id: b?.id, s: clean(V), ws: V, date, box: boxOf(V), page: n, tag: ways[way]?.tag || null }, rule = all ? ways[way] : extra; const rest = rule && Object.fromEntries(Object.entries(rule).filter(([k]) => k !== "tag"));
    want = null; moved(); const block = all ? { type: "spot", page: n, kind: kindOf(V, date), rules: [rest], form: "iso", order: "", ...(b && { old: b.id }) } : extra && { ...b, rules: [...b.rules, rest], old: b.id }; const keepOpen = big.matches; v.sel = null; v.fresh = false;
    api.put(block, d, got, all); if (!keepOpen && (all || !api.left())) { close(); return; } if (v && !all) { v.done = v.step = true; moved("card"); } if (v) { v.b = mine().find((x) => (all && !b ? x === mine().at(-1) : x.id === (b?.id))) || mine()[0]; draw(); (card.querySelector("[data-k=next]") || sheet).focus({ preventScroll: true }); }
  }

  /* ----- reading them all ----- */
  async function pump() {
    if (reading || api.working() || !unread()) return; reading = true; const m = api.meter; let last = 0, gap = 300; // a long list is drawn less often
    try { for (let x; (x = unread()) && !api.working(); ) { const n = docs().length, k = docs().filter((d) => d.pg?.[x[1]]).length; m.set(k / n, `Reading file ${(k + 1).toLocaleString("en")} of ${n.toLocaleString("en")}`); await lane(1, () => readOne(...x)).catch((e) => { if (e?.name === "Stopped") throw e; x[0].pg ||= {}; x[0].pg[x[1]] ||= { no: "This PDF took too long to read" }; letGo(); }); const now = performance.now(); if (now - last > gap) { api.draw(); if (v?.fresh && v.sel) draw(); last = performance.now(); gap = Math.max(300, (last - now) * 8); } } m.done(); } catch (e) { for (const n of pagesOf()) for (const d of docs()) (d.pg ||= {})[n] ||= { no: "Not read yet", later: true }; m.fail(e, false, { say: "Stopped. Files that were not read keep their old name.", acts: [button("Read the rest", rest)] }); }
    reading = false; order(); api.draw(); if (v) draw();
  }
  const rest = () => { for (const d of docs()) for (const n in d.pg) if (d.pg[n].later) delete d.pg[n]; pump(); };
  /** Which files come first in the list. Only set anew when something was read or chosen, so that no line runs away under a finger. */
  const order = () => { for (const d of docs()) d.front = d.smp = false; smp = true; moved("list"); }; let smp = false; // smp: some good names are to be shown first

  /* ----- questions for all files at once ----- */
  const asks = el("div.spt-asks"), side = el("div.spt-asks"), lang = langSelect({ id: "spt-lang", onchange: () => keepLang(lang.value) }); let askKey = "", sideKey = "", wide = false;
  const pics = () => mine().flatMap((b) => docs().filter((d) => d.pg?.[b.page]?.needs).map((d) => [d, b.page])).filter(([d, n], i, l) => l.findIndex((x) => x[0] === d && x[1] === n) === i), locked = () => docs().filter((d) => pagesOf().some((n) => d.pg?.[n]?.locked));
  async function readPics() {
    const l = pics(), m = api.meter; reading = true; api.draw(); let k = 0;
    try { for (const [d, n] of l) { const t = `Reading picture ${k + 1} of ${l.length}`; m.set(k / l.length, t); await lane(1, () => readPicture(d, n, lang.value, (p) => { if (!m.stopping) try { m.set((k + p) / l.length, t); } catch { /* stopped just now */ } }), 180000).catch((e) => { if (e?.name === "Stopped" || e?.constructor?.name === "UserError") throw e; Object.assign(d.pg[n], { no: "This picture could not be read", needs: false }); letGo(); }); k++; api.draw(); } m.done(); } catch (e) { letGo(); m.fail(e, false, { say: `Stopped. ${k} of ${l.length} pictures were read.` }); }
    reading = false; order(); api.draw(); if (v) look();
  }
  async function unlock() {
    for (let no = false; ; no = true) {
      const l = locked(); if (!l.length) return; const pw = await askPassword(l[0].name, no); if (pw == null) return; let ok = 0; reading = true; api.draw();
      for (const d of l) for (const n of Object.keys(d.pg)) if (d.pg[n].locked) { const old = d.pw; d.pw = pw; delete d.pg[n]; const pg = await lane(2, () => readOne(d, +n)).catch(() => (d.pg[n] = { no: LOCKED, locked: true })); if (pg.locked) d.pw = old; else ok++; } reading = false; order(); api.draw(); if (v) look(); if (ok) return;
    }
  }
  function drawAsks() {
    const l = [], z = [], p = pics(), k = locked(), n = p.length; if (!n) wide = false;
    if (!reading && n) z.push(["pic" + n + wide, () => (wide ? el("div.spt-ask", {}, el("b", {}, `Read ${n === 1 ? "the picture" : `the ${n} pictures`}`), el("p.small", {}, "It happens on this device and takes a few seconds for each. A picture can be misread, so each of these names stays marked until you have looked at it."), el("div.spt-row", {}, el("label", { for: "spt-lang" }, "Language"), lang, button("Read the pictures", sure(readPics), "", { "data-a": "read" }))) : el("div.spt-line", {}, el("b", {}, `${n} ${n === 1 ? "is a picture" : "are pictures"}, not read yet.`), button(n === 1 ? "Read it" : "Read them", sure(() => { wide = true; drawAsks(); lang.focus({ preventScroll: true }); }), ".ghost.small", { "aria-expanded": "false" })))]);
    if (!reading && k.length) z.push(["lock" + k.length, () => el("div.spt-line", {}, el("b", {}, `${k.length} ${k.length === 1 ? "is" : "are"} locked.`), button("Enter the password", sure(unlock), ".ghost.small"), k.length > 1 && el("span.small", {}, "One password is tried on all of them."))]);
    for (const b of mine()) { const all = docs().filter((d) => d.got?.[b.id]?.ask), a = all[0]?.got[b.id]; if (!a || reading) continue; l.push(["ask" + b.id + a.s + all.length, () => el("div.spt-ask", { role: "group", "aria-label": "Day or month first" }, el("b", {}, "What does ", el("bdi", {}, a.s), " mean?"), el("p.small", {}, `The answer is used for ${many(all.length, "file")} where day and month could be mixed up.`), el("div.spt-row", {}, Object.entries(a.ask).filter(([, x], i, z) => z.findIndex(([, y]) => same(x, y)) === i).map(([o, x]) => button(longDate(x), sure(() => { api.snap(); const now = mine().find((q) => q.id === b.id); now.order = o; order(); api.draw(); api.tell("Dates are set."); api.focus?.(); }), "")))) ]); }
    const key2 = z.map((x) => x[0]).join(); if (key2 !== sideKey) { sideKey = key2; side.replaceChildren(...z.map((x) => x[1]())); moved("list"); } const key = l.map((x) => x[0]).join(); if (key === askKey) return; askKey = key; const had = asks.contains(document.activeElement); asks.replaceChildren(...l.map((x) => x[1]())); moved("list"); if (had && !l.length) api.focus?.();
  }

  /* ----- the rows of the list ----- */
  const eye = new IntersectionObserver((l) => { for (const e of l) { const d = e.target.spt; if (d) { d.near = e.isIntersecting; if (d.near) { d.met = true; cuts(d); } } } }, { rootMargin: "300px" }), cache = new WeakMap();
  /** The small cuts of the page beside a name. They are drawn when the row comes near. */
  function cuts(d) {
    for (const b of mine()) {
      const g = d.got?.[b.id], h = d.spt?.[b.id]; if (!h) continue; const id = g?.box || (g?.ws && boxOf(g.ws)); if (!g?.s || !id) { if (h.at) { h.at = ""; h.btn.replaceChildren(); } h.btn.hidden = true; continue; } h.btn.hidden = false; h.btn.setAttribute("aria-label", `Read on the page: ${g.s}. Open the page of ${d.name}`); const at = [g.page, ...id].join(); if (h.at === at || !d.near) continue; h.at = at; const W = Math.min(340, Math.max(180, d.cell.clientWidth - 16)); g.box ||= id;
      let c = cache.get(d); if (!c) cache.set(d, (c = {})); const k = at + "|" + W; if (c[k]) { h.btn.replaceChildren(c[k]); continue; } h.btn.replaceChildren(el("span.spt-wait", {}, "…"));
      lane(2, () => (h.at === at && d.tr.isConnected ? snip(d, g, W) : null)).then((n) => { if (n && h.at === at) h.btn.replaceChildren((c[k] = n)); else if (!n) h.at = ""; }, () => { if (h.at === at) h.btn.replaceChildren(el("span", {}, "Show the page")); });
    }
  }
  /** One row: the cuts, and the buttons for a name that is not sure. r: from namesOf(). */
  function row(d, r) {
    if (!d.spt) { d.spt = { box: el("div.spt-cuts"), acts: el("div.spt-acts") }; d.cell.prepend(d.spt.box); d.tags.after(d.spt.acts); d.tr.spt = d; eye.observe(d.tr); d.tr.addEventListener("focusin", () => { if (big.matches && v && !v.sel && !v.fresh && v.d !== d && on()) { clearTimeout(row.t); row.t = setTimeout(() => { if (v && !v.sel && !v.fresh && d.tr.contains(document.activeElement)) open(d, { b: v.b && mine().find((x) => x.id === v.b.id), quiet: true }); }, 160); } });
      d.tr.addEventListener("keydown", (e) => { const by = { ArrowUp: "previousElementSibling", ArrowDown: "nextElementSibling" }[e.key], f = e.target; if (!by || !on() || e.altKey || e.ctrlKey || e.metaKey || f.matches("input,.rn-grip")) return; const c = f.classList.contains("spt-cut") ? ".spt-cut:not([hidden])" : f.dataset.a ? `[data-a=${f.dataset.a}]` : ".rn-new"; let n = d.tr[by]; const g = d.tr.parentNode[by]; if (!n) { let t = g; while (t && !t.querySelector(".rn-new")) t = t[by]; n = t && (e.key === "ArrowUp" ? t.lastElementChild : t.firstElementChild); } if (!n) return; e.preventDefault(); (n.querySelector(c) || n.querySelector(".rn-new"))?.focus(); }); }
    const l = mine(), ids = l.map((b) => b.id).join(); if (d.spt.ids !== ids) { for (const k of Object.keys(d.spt)) if (/^\d+$/.test(k)) delete d.spt[k]; d.spt.ids = ids; d.spt.box.replaceChildren(...l.map((b) => { const btn = el("button.spt-cut", { type: "button", hidden: true, onclick: () => { if (!early()) open(d, { b: mine().find((x) => x.id === b.id) }); } }); d.spt[b.id] = { btn }; return btn; })); } d.spt.box.hidden = !l.length; cuts(d);
    const check = r.check?.length > 0, done = check && d.ok === r.base, key = [check, done, !!l.length, r.wait, d.hand != null, l.every((b) => d.got?.[b.id]?.s), l.some((b) => d.got?.[b.id]?.shut), l.some((b) => d.got?.[b.id]?.ask)].join(); if (check && !done && !r.wait) d.front = true; if (d.spt.key === key) return; d.spt.key = key; const had = d.spt.acts.contains(document.activeElement) && document.activeElement.dataset.a;
    d.spt.acts.replaceChildren(...(!l.length || r.wait || (!check && !d.fix) ? [] : [check && !l.some((b) => d.got?.[b.id]?.ask) && button(done ? "Checked by you" : l.every((b) => d.got?.[b.id]?.s) ? "It is right" : "Keep this name", sure(() => (done ? unsay(d) : right(d))), done ? ".small" : ".ghost.small", { "aria-pressed": String(done), "data-a": "ok", "aria-label": `${done ? "Checked by you" : "It is right"}: ${r.name}` }), isPdf(d) && !l.some((b) => d.got?.[b.id]?.shut) && button("Tap other words", () => { if (!early()) open(d); }, ".ghost.small", { "data-a": "tap", "aria-label": `Tap other words on the page of ${d.name}` })].filter(Boolean))); if (had) d.spt.acts.querySelector(`[data-a=${had}]`)?.focus({ preventScroll: true });
  }
  const unsay = (d) => { api.snap(); d.ok = null; moved("list"); api.draw(); api.tell("Not checked."); };
  /** "It is right" in the list. The cut has to be there, and the next one comes up in the same place. */
  function right(d) {
    if (d.spt.box.querySelector(".spt-cut:not([hidden]) .spt-wait")) return; const y = d.tr.getBoundingClientRect().top; api.okay([d]); const x = api.next(d); if (!x) return api.tell("All names are checked.");
    if (v && big.matches) open(x, { quiet: true, step: true }); (x.spt?.acts.querySelector("button") || x.go).focus({ preventScroll: true }); bring(x, Math.max(y, 90)); api.tell(`Checked. ${api.left()} left. Next: ${x.name}`);
  }
  /** Names whose only doubt is the place on the page, and which are no numbers, can be answered together. */
  const far = (d) => { const l = mine().map((b) => [b, d.got?.[b.id]]); return l.every(([b, g]) => g?.s && !g.ask && (!g.why.length || (b.kind !== "code" && g.why.every((w) => w === WHY.far)))); };
  addEventListener("pagehide", letGo);
  return {
    aside, asks, side, on, far, early, moved, get wants() { return smp; }, set wants(x) { smp = x; }, good: (d) => mine().every((b) => d.got?.[b.id]?.s), open, pump, cuts: () => docs().forEach(cuts), row, get reading() { return reading; }, order,
    /** Before the names are made. */
    settle() { for (const b of mine()) settle(docs(), b); },
    after() { drawAsks(); if (v && !docs().includes(v.d)) close(); else if (v && !v.fresh && !on()) close(); },
    first,
    /** The date that has to be explained before anything is saved. */
    unclear: () => mine().flatMap((b) => docs().map((d) => d.got?.[b.id]).filter((g) => g?.ask))[0]?.s,
    /** What the block says about itself. */
    about: (b) => (b.rules.length > 1 ? `${b.rules.length} examples: ` : "") + b.rules.map(quoted).join(", or ").replace(/, or (After|Under|At)/g, (_, w) => ", or " + w.toLowerCase()) + (b.page ? `. On page ${b.page + 1}` : ""),
  };
}
