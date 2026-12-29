// Question paper, the part without a page: reads typed questions, counts marks, mixes sets, and lays out the paper.
// The picture on the page and the PDF are drawn from one list of items in points, y down. Right answers never enter the list of the pupils' paper: layout() leaves them out, answers() has them.
import { L, FAM, el, savePdf, encodable, isRtl, cjk, UserError } from "./core.js";

const { min, max, ceil, floor, round } = Math, f2 = (v) => String(round(v * 100) / 100);

/* ---------- Reading what was typed ---------- */
/** Digits of any script as 0 to 9, sign for sign, so places in the text stay the same. */
const dig = (s) => s.replace(/[\u0660-\u0669\u06f0-\u06f9\uff10-\uff19]/g, (c) => c.charCodeAt(0) & 15).replace(/[\u0966-\u096f\u09e6-\u09ef\u0a66-\u0a6f\u0ae6-\u0aef\u0b66-\u0b6f\u0be6-\u0bef\u0c66-\u0c6f\u0ce6-\u0cef\u0d66-\u0d6f]/g, (c) => (c.charCodeAt(0) & 15) - 6);
const rex = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const NUMQ = /^(?:(?:q(?:ues(?:tion)?)?|प्रश्न|प्र|س|سؤال)\s*\.?\s*(?:no\s*\.?\s*)?(\d{1,3})(?!\d)\s*[.):\-–]*\s*|\(?(\d{1,3})\s*[.):．、）]\)?(?!\d)\s*|(\d{1,3})\t\s*)/i, QDOT = /^q(?:uestion)?\s*[.:)]\s+/i, BARE = /^(\d{1,3})\s+(?=[\p{Lu}\p{Lo}])/u;
const SETS = ["abcdefgh", "ABCDEFGH", "कखगघङच", "أبجدهو", "ابجدهو", "абвгде", "АБВГДЕ", "ａｂｃｄ"].map((s) => [...s]), ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"], ROM = /^\(?(viii|vii|vi|v|iv|ix|iii|ii|i|x)[.)]\s*(?=\S|$)/i;
const NOT = "(?<!sqrt|root)", UNIT = "marks?|points?|pts?|m|अंक|درجات?|درجة|علامات?|puntos?|punkte?|баллов|балла?|分";
const HEADW = "section|part|unit|group|भाग|खंड|खण्ड|القسم|الجزء|sección|seccion|parte|partie|teil|abschnitt|раздел|часть", ORS = "or|अथवा|या|أو|یا|oder|ou|или|或";
const WORDN = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10 }, ANY = /\bany\s+(\d{1,2}|one|two|three|four|five|six|seven|eight|nine|ten)\b(?:\s*(?:questions?|parts?)?\s*(?:out\s+of|of|from)\s*(?:the\s+)?(?:following\s+)?(?:(\d{1,3})\b)?)?/i;
const TIMES = /[([]?\s*(\d{1,3})\s*[x×*]\s*(\d{1,3}(?:[.,]5)?)\s*(?:=\s*(\d{1,4}(?:[.,]5)?))?\s*(?:marks?|points?)?\s*[)\]]?\s*$/i, EACH = /(\d{1,3}(?:[.,]5)?)\s*(?:marks?|points?)\s*(?:for\s+)?each|each\b[^.\d]*?(\d{1,3}(?:[.,]5)?)\s*(?:marks?|points?)/i;
const ORDERS = /^(answer|attempt|choose|solve|do|write|fill|tick|all|each|give)\b.*\b(questions?|any|marks?|all|blanks?|answers?|points?)\b|^\(?\s*\d+\s*[x×]\s*\d+/i, READ = /^read\s+(this|the|these)\b/i, ANSW = /^(?:ans(?:wer)?s?|correct answer|key|उत्तर|الإجابة|الجواب)\s*[.:\-–)]\s*(?=[^\s_.…])/i;
const num = (s) => +String(s).replace(",", ".").replace("½", ".5"), one = (s) => s.replace(/[\t ]+/g, " ").trim();

/** The marks at the end of a line: "(5)", "[2.5 marks]", "5 marks", "[5 x 2 = 10]". Above 100 it is a year or a price. -> {v, s: the line without them} */
export function takeMarks(s, word = "") {
  const d = dig(s), u = word ? UNIT + "|" + rex(word) : UNIT, no = { v: null, s };
  let m = d.match(new RegExp(`(^|[^\\p{L}\\p{N}]|\\p{L}{4}${NOT})[(\\[]\\s*(\\d{1,3}(?:[.,]\\d)?|\\d?½)\\s*(?:${u})?\\s*[)\\]]\\s*$`, "iu")); if (m) { const v = num(m[2]); return v > 0 && v <= 100 ? { v, s: s.slice(0, m.index + m[1].length).trim() } : no; }
  m = d.match(/(^|\s)[([]\s*\d{1,3}\s*[x×*]\s*\d{1,3}\s*=\s*(\d{1,3})\s*(?:marks?|points?)?\s*[)\]]\s*$/i); if (m) return +m[2] <= 100 ? { v: +m[2], s: s.slice(0, m.index).trim() } : no;
  m = d.match(new RegExp(`(^|\\s)[-–:,]?\\s*(\\d{1,3}(?:[.,]\\d)?)\\s*(?:marks?|points?|अंक${word ? "|" + rex(word) : ""})\\s*$`, "iu")); if (m && num(m[2]) > 0 && num(m[2]) <= 100) return { v: num(m[2]), s: s.slice(0, m.index).trim() }; return no;
}
/** Choices of a line that begins with a letter: also several on one line, "a) Rome b) Oslo". */
function lettered(s, first = true) {
  for (const A of SETS) {
    const re = (c, a) => new RegExp(`${a ? "^" : "(?:^|\\s)"}(\\*?)\\s*(\\(?)${c}(?:\\)\\s*|\\.\\s+|\\.$)(\\*?)`), k = first ? A.findIndex((c) => re(c, true).test(s)) : 0; if (k < 0 || (!first && !/\(\S\)/.test(s))) continue;
    const res = []; let at = first ? 0 : -1, i = k, m = re(A[i], first).exec(s); if (!m || (!first && !m[2])) continue; if (!first) at = m.index; const lead = first ? "" : s.slice(0, at), open = m[2];
    while (m) { const from = at + m[0].length, rest = s.slice(from), n = A[i + 1] && re(A[i + 1]).exec(rest), next = n && n[2] === open ? n : null; res.push({ t: (next ? rest.slice(0, next.index) : rest).trim(), ok: !!(m[1] || m[3]) }); if (!next) break; at = from + next.index; m = next; i++; }
    if (!first && res.length < 2) continue; return { res, lead: lead.trim(), abc: SETS.indexOf(A) };
  } return null;
}
const starEnd = (c) => { const m = /\s\*$/.exec(c.t); return m ? { ...c, t: c.t.slice(0, m.index).trim(), ok: true } : c; };
export function isHead(s, word = "") {
  if (s.length > 160 || /[?？؟]$/.test(s)) return false; const d = dig(s); if (new RegExp(`^(?:${HEADW}${word ? "|" + rex(word) : ""})\\s*[-–:]?\\s*(?:[\\p{Lu}\\p{Lo}]|\\d{1,2}|[IVX]{1,4})(?![\\p{L}\\p{M}])`, "iu").test(d) && !new RegExp(`^(?:${HEADW})\\s+[a-z]\\b`, "u").test(d.replace(/^\p{L}/u, (c) => c.toLowerCase()))) return true;
  const l = takeMarks(s).s.match(/\p{L}/gu) || []; return l.length > 3 && !/\p{Ll}/u.test(s) && l.filter((c) => /\p{Lu}/u.test(c)).length > l.length * 0.9 && !/_{2,}|[=]/.test(s);
}
/** Text -> [{type: "head", text, sub} | {type: "note", text} | {type: "read", text, pics} | {type: "q", text, items: [{t, ok, marks}], parts: "" | "a" | "i", marks, pics, space, or, ans}], each with s and e, its first and last line. */
export function parse(text, w = {}) {
  const lines = String(text || "").normalize("NFC").replace(/\r\n?/g, "\n").replace(/[\u00a0\u2007\u202f]/g, " ").split("\n"), out = [], or = new RegExp(`^[-–—(\\s]*(?:${ORS}${w.or ? "|" + rex(w.or) : ""})[-–—)\\s]*$`, "i"); let bare = new Set(), numbered = false;
  { let want = 1; const l = []; lines.forEach((s, i) => { const m = BARE.exec(dig(s.trim())); if (m && +m[1] === want) { l.push(i); want++; } }); if (l.length > 1) bare = new Set(l); numbered = l.length > 1 || lines.some((s) => NUMQ.test(dig(s.trim())) || QDOT.test(s.trim())); }
  let gap = false, orNext = false; const last = () => out.at(-1), cur = () => (last()?.type === "q" ? last() : null);
  const newQ = (s, i) => { const m = takeMarks(one(s), w.marks), q = { type: "q", text: m.s, items: [], parts: "", marks: m.v, pics: [], space: null, or: !!orNext, orw: orNext || "", ans: "", s: i, e: i }, l = lettered(m.s, false); if (l) { q.text = l.lead; q.items = l.res.map(starEnd); q.abc = l.abc; } orNext = false; out.push(q); };
  lines.forEach((full, i) => {
    const raw = full.trim(); if (!raw) { gap = true; return; } const was = gap; gap = false; const d = dig(raw), q = cur(), L1 = last(); let m; const end = () => { if (last()) last().e = i; };
    if ((m = /^\[\s*picture\s+(\d{1,3})(?:\s+(small|large))?\s*\]$/i.exec(d)) && (q || L1?.type === "read")) { L1.pics.push({ id: +m[1], size: (m[2] || "").toLowerCase() }); return end(); }
    if ((m = /^\[\s*(?:(no)\s+(?:space|lines?)|(\d{1,2})\s+lines?|box\s+(\d{1,2}))\s*\]$/i.exec(d)) && q) { q.space = m[1] ? { k: "none", n: 0 } : m[2] ? { k: "lines", n: +m[2] } : { k: "box", n: +m[3] }; return end(); }
    if (raw[0] === ">") { const t = raw.slice(1).trim(); if (L1?.type === "read") L1.text += "\n" + t; else out.push({ type: "read", text: t, pics: [], s: i, e: i }); return end(); }
    if (raw[0] === "#") { orNext = false; out.push({ type: "head", text: one(raw.replace(/^#+\s*/, "")), sub: [], s: i, e: i }); return; }
    if (or.test(raw) && out.some((x) => x.type === "q")) { orNext = raw.replace(/^[-–—(\s]+|[-–—)\s]+$/g, ""); return end(); }
    if ((m = NUMQ.exec(d))) return newQ(raw.slice(m[0].length), i); if ((m = QDOT.exec(raw))) return newQ(raw.slice(m[0].length), i); if (bare.has(i)) return newQ(raw.slice(BARE.exec(d)[0].length), i);
    if (isHead(raw, w.section)) { orNext = false; out.push({ type: "head", text: one(raw), sub: [], s: i, e: i }); return; }
    if (q && (m = ROM.exec(raw)) && (q.parts === "i" || (!q.items.length && m[1].toLowerCase() === "i"))) { const k = takeMarks(one(raw.slice(m[0].length)), w.marks); q.parts = "i"; q.items.push({ t: k.s, ok: false, marks: k.v }); return end(); }
    if (q && !orNext) {
      const l = lettered(one(raw)); if (l) { q.abc ??= l.abc; l.res.forEach((c, j) => { const k = j === l.res.length - 1 ? takeMarks(c.t, w.marks) : { v: null, s: c.t }; q.items.push(starEnd({ t: k.s, ok: c.ok, marks: k.v })); }); return end(); }
      if ((m = /^(?:[-–•]\s+(\*?)\s*|(\*)\s*(?=[^*\s]))(.*)$/.exec(raw)) || (raw === "-" && (m = ["", "", "", ""]))) { const k = takeMarks(one(m[3]), w.marks); q.items.push(starEnd({ t: k.s, ok: !!(m[1] || m[2]), star: !!m[2], marks: k.v })); return end(); }
      if ((m = ANSW.exec(raw))) { q.ans = (q.ans ? q.ans + "\n" : "") + one(raw.slice(m[0].length)); return end(); }
    }
    if (L1?.type === "read" && L1.open && (numbered || !was)) { L1.text += "\n" + one(raw); return end(); }
    const k = takeMarks(one(raw), w.marks), done = q && (q.marks != null || q.items.length > 0 || q.ans);
    if (READ.test(raw) && k.v == null && (!q || was || done)) { out.push({ type: "read", text: one(raw), pics: [], open: true, s: i, e: i }); return; }
    if (!q) { if (L1?.type === "head" && (numbered || ORDERS.test(raw))) { L1.sub.push(one(raw)); return end(); } if (numbered && (!L1 || L1.type === "note")) { if (L1) { L1.text += "\n" + one(raw); return end(); } out.push({ type: "note", text: one(raw), s: i, e: i }); return; } return newQ(raw, i); }
    if (!numbered || orNext || (was && done) || (k.v != null && q.marks != null)) return newQ(raw, i);
    if (k.v != null) q.marks = k.v; const it = !was && q.items.at(-1); if (it) it.t += " " + k.s; else if (k.s) { const p = q.text.split("\n").at(-1); q.text += (p.length > 60 && /^\p{Ll}/u.test(k.s) ? " " : q.text ? "\n" : "") + k.s; } end();
  });
  for (const q of out) if (q.type === "q") {
    const l = q.items, w = l.filter((c) => c.marks != null); if (l.length > 1 && l.every((c) => c.star)) l.forEach((c) => (c.ok = false));
    if (w.length === 1 && w[0] === l.at(-1) && l.length > 1 && q.marks == null && q.parts !== "i") { q.marks = w[0].marks; w[0].marks = null; } else if (w.length && !q.parts) q.parts = "a"; if (q.parts) l.forEach((c) => (c.ok = false));
    if (q.ans && l.length && !q.parts && !l.some((c) => c.ok)) { const m = /^\(?(\p{L}|\d)[).]?(?:\s|$)/u.exec(dig(q.ans)), k = m ? max(...SETS.map((A) => A.indexOf(m[1])), /\d/.test(m[1]) ? +m[1] - 1 : -1) : -1, same = l.findIndex((c) => c.t.toLowerCase() === q.ans.toLowerCase()), at = same >= 0 ? same : k; if (l[at]) { l[at].ok = true; if (same >= 0 || q.ans.length < 4) q.ans = ""; } }
  }
  return out;
}
/** The letters that were typed before the choices: which row of SETS, A B C when there were none. */
const typed = (items) => items.find((x) => x.type === "q" && x.abc != null && !x.parts)?.abc ?? 1;
export const typedSigns = (items) => SETS[typed(items)];
/** The other way round, for the cards. */
export function write(items, w = {}) {
  let n = 0; const A = SETS[typed(items)], val = (v) => (v == null ? "" : ` (${v})`), res = [], pic = (p) => `[picture ${p.id}${p.size ? " " + p.size : ""}]`, tidy = (t) => String(t || "").split("\n").map((s) => s.trim()).filter(Boolean);
  for (const x of items) {
    if (x.type === "head") res.push([(isHead(x.text, w.section) ? "" : "# ") + x.text, ...x.sub]); else if (x.type === "note") res.push([x.text]); else if (x.type === "read") res.push([...(tidy(x.text).length ? tidy(x.text) : [""]).map((s) => "> " + s), ...x.pics.map(pic)]);
    else { if (!x.or || !n) n++; const t = tidy(x.text), l = [...(x.or && res.length ? [x.orw || w.or || "Or"] : []), `${n}. ${t.join("\n")}${val(x.marks)}`]; x.items.forEach((c, i) => l.push(`${c.ok ? "*" : ""}${x.parts === "i" ? `(${ROMAN[i] || i + 1})` : (x.parts ? SETS[0] : A)[i] ? (x.parts ? SETS[0] : A)[i] + ")" : "-"} ${one(c.t)}${val(c.marks)}`)); if (x.space) l.push(x.space.k === "none" ? "[no space]" : x.space.k === "box" ? `[box ${x.space.n}]` : `[${x.space.n} lines]`); l.push(...x.pics.map(pic)); if (x.ans) l.push(...tidy(x.ans).map((s) => "Answer: " + s)); res.push(l); }
  }
  return res.map((l) => l.join("\n")).join("\n\n");
}

/* ---------- Counting ---------- */
const list = (l) => (l.length > 1 ? `${l.slice(0, 8).slice(0, l.length > 8 ? 8 : -1).join(", ")} and ${l.length > 8 ? `${l.length - 8} more` : l.at(-1)}` : String(l[0])), some = (l, a, b) => `Question${l.length > 1 ? "s" : ""} ${list(l)} ${l.length > 1 ? b : a}`;
export const fmt = (n) => n.toLocaleString();
/** Numbers the questions and adds up. o: {restart, words, want}. -> {items, secs, n, total, marked, says: [what is worth a look]} */
export function count(items, o = {}) {
  const secs = []; let sec = null, no = 0, n = 0; const says = [];
  for (const x of items) { if (x.type === "head" || !sec) { secs.push((sec = { head: x.type === "head" ? x : null, units: [], qs: [] })); if (o.restart) no = 0; } if (x.type !== "q") continue; x.given = false; const own = x.items.map((c) => c.marks).filter((v) => v != null), any = x.parts && ANY.exec(dig(x.text)), k = any && (WORDN[any[1].toLowerCase()] || +any[1]); x.sum = x.marks ?? (own.length ? (k && k < own.length && new Set(own).size === 1 ? k * own[0] : own.reduce((a, b) => a + b, 0)) : null); const u = sec.units.at(-1); if (x.or && u) { x.no = no; u.push(x); } else { x.or = false; x.no = ++no; n++; sec.units.push([x]); } sec.qs.push(x); }
  let total = 0, marked = false;
  for (const s of secs) {
    const h = s.head, q1 = s.units.map((u) => u[0]), name = h ? `“${h.text.length > 40 ? h.text.slice(0, 38) + "…" : h.text}”` : ""; let each = null, typed = null, any = null; if (h) {
      h.show = h.text; h.subs = [...h.sub]; const cut = (fn) => { for (const [i, t] of [h.show, ...h.subs].entries()) { const r = fn(t); if (r != null) { i ? (h.subs[i - 1] = r) : (h.show = r); return; } } };
      const all = dig([h.text, ...h.sub].join("\n")), m = ANY.exec(all); if (m) any = { n: WORDN[m[1].toLowerCase()] || +m[1], of: m[2] ? +m[2] : null };
      cut((t) => { const m = TIMES.exec(dig(t)); if (!m || !(m[3] || /[([]/.test(m[0]))) return; const a = +m[1], b = num(m[2]), c = any?.n || q1.length; each = a === c ? b : b === c ? a : b; typed = m[3] ? num(m[3]) : null; return t.slice(0, m.index).replace(/[\s:,\-–]+$/, ""); });
      const e = EACH.exec(all); if (each == null && e) each = num(e[1] || e[2]); if (typed == null) cut((t) => { if (EACH.test(dig(t))) return; const m = takeMarks(t, o.words?.marks); if (m.v == null) return; typed = m.v; return m.s.replace(/[\s:,\-–]+$/, ""); }); h.subs = h.subs.filter(Boolean);
    }
    if (each != null) for (const q of s.qs) if (q.sum == null) { q.sum = each; q.given = true; }
    const vs = q1.map((q) => q.sum), have = vs.filter((v) => v != null), same = have.length === vs.length && new Set(vs).size === 1; let sum = have.reduce((a, b) => a + b, 0), k = q1.length;
    if (any && k) { if (any.of && any.of !== k) says.push(`${name}: it says ${any.n} of ${any.of}, but ${k === 1 ? "1 question stands" : `${k} questions stand`} there.`); if (any.n > k) says.push(`${name}: any ${any.n} are asked, but there ${k === 1 ? "is 1 question" : `are ${k} questions`}.`); else if (same) sum = (k = any.n) * vs[0]; else if (have.length) { if (typed != null) sum = typed; else { const top = [...have].sort((a, b) => b - a).slice(0, any.n).reduce((a, b) => a + b, 0); sum = top; says.push(`${name}: the marks differ, so the sum can not be counted. Type it at the end of the heading, such as “(${top})”. Until then the highest marks are counted.`); } } }
    if (!have.length && typed != null) sum = typed; else if (typed != null && have.length && typed !== sum) says.push(`${name}: it says ${fmt(typed)}, but the questions give ${fmt(sum)}.`);
    s.total = have.length || typed != null ? sum : null; s.line = s.total == null ? "" : same && k > 1 && sum === k * vs[0] ? `${k} × ${fmt(vs[0])} = ${fmt(sum)}` : fmt(sum); if (s.total != null) { marked = true; total += s.total; } s.any = any;
    for (const u of s.units) if (u.length > 1 && new Set(u.map((q) => q.sum)).size > 1) says.push(`Question ${u[0].no}: the two sides of “Or” have different marks. The first one is counted.`);
  }
  const qs = items.filter((x) => x.type === "q"), nos = (f) => [...new Set(qs.filter(f).map((q) => q.no))], only = secs.filter((s) => s.total != null && s.qs.every((q) => q.sum == null)).flatMap((s) => s.qs);
  if (marked) { const l = nos((q) => q.sum == null && !only.includes(q)); if (l.length) says.push(some(l, "has no marks.", "have no marks.")); }
  const empty = nos((q) => !q.text && !q.pics.length); if (empty.length) says.push(some(empty, "has no text.", "have no text.")); const gap = nos((q) => q.items.some((c) => !c.t)); if (gap.length) says.push(some(gap, "has an empty choice.", "have an empty choice."));
  for (const q of qs) { const l = q.items.map((i) => i.marks); if (q.parts && q.marks != null && l.every((v) => v != null) && !ANY.test(dig(q.text))) { const v = l.reduce((a, b) => a + b, 0); if (v !== q.marks) says.push(`Question ${q.no}: it has ${fmt(q.marks)} marks, but its parts give ${fmt(v)}.`); } }
  const mcq = (q) => q.items.length > 0 && !q.parts; if (qs.some((q) => mcq(q) && q.items.some((c) => c.ok))) { const l = nos((q) => mcq(q) && !q.items.some((c) => c.ok) && !q.ans); if (l.length) says.push(some(l, "has no right answer marked.", "have no right answer marked.")); }
  total = round(total * 100) / 100; if (o.want && marked && total !== o.want) says.unshift(`You want ${fmt(o.want)}. The questions give ${fmt(total)}.`); return { items, secs, n, total, marked, says, keyed: qs.some((q) => q.ans || q.items.some((c) => c.ok)) };
}

/* ---------- Sets ---------- */
const LAST = /\b(all|none|both|any|neither|either)\s+(of\s+)?(the\s+)?(above|these|those|them)\b|^(all|none|both|neither)( of (these|them))?\.?$|उपर्युक्त|उपरोक्त|इनमें से|सभी|جميع|كل ما|لا شيء|\b(todas|ninguna|toutes|aucune?)\b|\b(alle|keine) (davon|der)/i, LETTERS = /(^|[\s(])[a-hA-H1-6कखगघ][).]?\s*(and|or|&|,|और|و|y|et|und)\s*\(?[a-hA-H1-6कखगघ][).]?(\s|$|\.)|\b(both|only)\s+\(?[a-hA-H1-6]\b/i, YES = /^(true|false|yes|no|t|f|right|wrong|correct|incorrect|सही|गलत|सत्य|असत्य|हाँ|नहीं|صح|خطأ|نعم|لا)\.?$/i;
const dice = (seed) => { let a = seed >>> 0; return () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
const shuffled = (l, r) => { if (l.length < 2) return l; for (let k = 0; k < 20; k++) { const a = [...l]; for (let i = a.length - 1; i > 0; i--) { const j = floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } if (a.some((x, i) => x !== l[i])) return a; } return l; };
/** The same questions in another order. Only within a section, and choices change place with choices, so that a bubble sheet fits all sets. What follows a text to read stays with it. c: a counted paper, k: which set, 0 stays as typed. */
export function mix(c, k, seed, { qs = true, choices = true } = {}) {
  const r = dice(seed * 31 + k * 7919), copy = (q) => ({ ...q, was: q.no, items: q.items.map((x) => ({ ...x })), pics: q.pics }), out = []; if (!k) return c.items.map((x) => (x.type === "q" ? copy(x) : { ...x }));
  let sec = []; const flush = () => { const free = []; let tied = false; for (const [i, x] of sec.entries()) if (Array.isArray(x)) { if (!tied) free.push(i); } else tied = true; const kind = (u) => u.map((q) => (q.items.length && !q.parts ? "c" : "t")).join(""); for (const t of qs ? new Set(free.map((i) => kind(sec[i]))) : []) { const at = free.filter((i) => kind(sec[i]) === t), l = shuffled(at.map((i) => sec[i]), r); at.forEach((i, j) => (sec[i] = l[j])); } out.push(...sec.flat()); sec = []; };
  for (const x of c.items) { if (x.type === "head" || x.type === "note") { flush(); out.push({ ...x }); } else if (x.type === "read") sec.push({ ...x }); else if (x.or && Array.isArray(sec.at(-1))) sec.at(-1).push(copy(x)); else sec.push([copy(x)]); } flush();
  if (choices) for (const q of out) if (q.type === "q" && q.items.length > 1 && !q.parts && !q.items.some((x) => LETTERS.test(x.t)) && !q.items.every((x) => YES.test(x.t))) { const n = q.items.length, stay = q.items.map((x) => LAST.test(x.t)), go = q.items.filter((_, i) => !stay[i]), end = q.items.filter((_, i) => stay[i]); if (n) q.items = [...shuffled(go, r), ...end]; }
  return out;
}
/** Questions that name another question by its number, which is another one in a mixed set. */
export const pointing = (c) => c.items.filter((x) => x.type === "q" && /\b(?:questions?|q)\s*\.?\s*(?:no\.?\s*)?\d|\b(previous|last|above|next)\s+(?:question|answer|sum)|प्रश्न\s*\d/i.test(dig(x.text))).map((q) => q.no);

/* ---------- Letters and lines ---------- */
const std = {}, wide = new Map(), pen = el("canvas", { width: 1, height: 1 }).getContext("2d", { willReadFrequently: true }), RUN = 0.68;
let ready; export const start = () => (ready ||= (async () => { const P = await L.lib(), doc = await P.PDFDocument.create(); for (const f of ["sans", "serif"]) std[f] = [await doc.embedFont(P.StandardFonts[FAM[f][0]]), await doc.embedFont(P.StandardFonts[FAM[f][1]])]; })().catch((e) => { ready = null; throw e; }));
const plain = (t, S, b) => encodable(std[S.fam][+!!b], t), css = (S, b, px) => `${b ? 700 : 400} ${px}px ${FAM[S.fam][4]}`, calm = (g) => { try { g.fontKerning = "none"; } catch { /* older browser */ } };
/** Width of a piece at size 1. */
function width(t, S, b, dir) {
  const k = S.fam[2] + (b ? 1 : 0) + (dir || "") + t; let v = wide.get(k); if (v != null) return v;
  if (plain(t, S, b)) { const f = std[S.fam][+!!b]; v = 0; for (const c of t) { const q = S.fam[2] + (b ? 1 : 0) + "\u0001" + c; let w = wide.get(q); if (w == null) wide.set(q, (w = f.widthOfTextAtSize(c, 1))); v += w; } } else { pen.font = css(S, b, 100); calm(pen); pen.direction = dir || "ltr"; v = pen.measureText(t).width / 100; }
  if (wide.size > 60000) wide.clear(); wide.set(k, v); return v;
}
const inks = new Map(), inkOf = (ch) => { const c = el("canvas", { width: 48, height: 48 }), g = c.getContext("2d", { willReadFrequently: true }); g.font = `28px ${FAM.sans[4]}`; g.fillText(ch, 6, 34); return g.getImageData(0, 0, 48, 48).data.join(); };
/** Letters that this device has no shape for. */
export function missing(text) {
  const no = [], box = (inks.get("") ?? inks.set("", [inkOf("\u0378"), inkOf("\u{1FFFE}")]).get("")); for (const c of new Set(text)) { if (c < "\u0250" || !/[\p{L}\p{N}\p{S}]/u.test(c)) continue; let v = inks.get(c); if (v == null) inks.set(c, (v = box.includes(inkOf(c)))); if (v) no.push(c); } return no;
}
const LOOSE = /[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff]/, UP = { 0: "⁰", 1: "¹", 2: "²", 3: "³", 4: "⁴", 5: "⁵", 6: "⁶", 7: "⁷", 8: "⁸", 9: "⁹", "+": "⁺", "-": "⁻", "−": "⁻", n: "ⁿ", "(": "⁽", ")": "⁾" };
const POW = /(?<=\S)\^(\{[^}]*\}|\([^)\s]*\)|[-+−]?[\p{L}\p{N}]+)|(?<=[\p{L})\]])_(\{[^}]*\}|\d{1,2})(?![\p{Ll}\p{Lo}\p{N}_])|(?<![\p{L}\p{N}/.,])(\d{1,2})\/(\d{1,2})(?![\p{L}\p{N}/]|[.,]\d)/gu, bald = (s) => s.replace(/^[{(]|[})]$/g, "");
const SUM = /[(√]?[A-Za-z0-9.,²³√π]+[)%]?(?:\s*(?:[+\-−×÷*/=<>≤≥^]|(?<=[\d) ])x(?=\s?\d))\s*[(√]?[A-Za-z0-9.,²³√π⁰-⁹ⁿ]*[)%]?)+/g;
/** A word -> pieces: up 1 raised, -1 lowered. */
function pieces(s, S) { if (!S.math) return [{ t: s, up: 0 }]; const r = []; let at = 0; for (const m of s.matchAll(POW)) { if (m.index > at) r.push({ t: s.slice(at, m.index), up: 0 }); if (m[1]) r.push({ t: bald(m[1]), up: 1 }); else if (m[2]) r.push({ t: bald(m[2]), up: -1 }); else r.push({ t: m[3], up: 1, frac: true }, { t: "/", up: 0 }, { t: m[4], up: -1 }); at = m.index + m[0].length; } if (at < s.length) r.push({ t: s.slice(at), up: 0 }); return r.filter((x) => x.t); }
/** One paragraph in lines of width w: [{runs: [{t, dx, up}], w, dir}] */
function wrap(text, S, z, b, w) {
  text = one(text); if (!text) return [{ runs: [], w: 0, dir: "ltr" }]; const dir = isRtl(text) || (S.rtl && !/\p{L}/u.test(text)) ? "rtl" : "ltr"; if (dir === "rtl") { if (S.math) text = text.replace(/(?<=\S)\^(\{[^}]*\}|[-+−]?[\dn]+)/g, (m, a) => ([...bald(a)].every((c) => UP[c]) ? [...bald(a)].map((c) => UP[c]).join("") : m)); text = text.replace(SUM, (m) => (/\d/.test(m) ? "\u2066" + m.trim().replace(/ /g, "\u00a0") + "\u2069" + (/ $/.test(m) ? " " : "") : m)); }
  const ws = []; for (const part of text.split(" ")) { let sp = ws.length > 0; const bits = LOOSE.test(part) || cjk(part) ? [...new Intl.Segmenter(undefined, { granularity: "word" }).segment(part)].map((x) => x.segment).reduce((a, s) => (a.length && /^[\p{P}\p{S}\p{M}]+$/u.test(s) && !/^[\p{Ps}\p{Pi}]/u.test(s) ? [...a.slice(0, -1), a.at(-1) + s] : [...a, s]), []) : [part]; for (const t of bits) { ws.push({ ps: dir === "rtl" ? [{ t, up: 0 }] : pieces(t, S), sp }); sp = false; } }
  const W = (p) => width(p.t, S, b, dir) * z * (p.up ? RUN : 1), of = (ps) => ps.reduce((a, p) => a + W(p), 0), space = width(" ", S, b) * z, lines = []; let l = [], lw = 0; const put = (x, xw) => { l.push(x); lw += xw; }, cut = () => { lines.push(l); l = []; lw = 0; };
  for (const x of ws) {
    let xw = of(x.ps); const gap = l.length && x.sp ? space : 0; if (l.length && lw + gap + xw > w) cut(); if (xw <= w) { put(x, xw + (l.length && x.sp ? space : 0)); continue; }
    for (const p of x.ps) { let t = ""; for (const { segment: c } of new Intl.Segmenter(undefined, { granularity: "grapheme" }).segment(p.t)) { if (t && lw + W({ ...p, t: t + c }) > w) { put({ ps: [{ ...p, t }], sp: false }, 0); cut(); t = ""; } t += c; } if (t) put({ ps: [{ ...p, t }], sp: false }, W({ ...p, t })); }
  } if (l.length) cut();
  return lines.map((l) => { const runs = []; for (const [i, x] of l.entries()) x.ps.forEach((p, j) => { const t = (i && x.sp && !j ? " " : "") + p.t, a = runs.at(-1); if (a && !a.up && (!p.up || t[0] === " ")) { if (!p.up) a.t += t; else { a.t += " "; runs.push({ ...p }); } } else if (a && t[0] === " ") runs.push({ t: " ", up: 0 }, { ...p }); else runs.push({ ...p }); }); const m = []; for (const r of runs) { const a = m.at(-1); if (a && a.up === r.up) a.t += r.t; else m.push(r); } let x = 0; for (const r of m) { r.dx = x; x += W(r); } return { runs: m, w: x, dir }; });
}

/* ---------- The layout ---------- */
export const PAPER = { a4: [595.28, 841.89], letter: [612, 792] }, LINE = 23;
export const SIGNS = { A: [..."ABCDEFGHIJ"], a: [..."abcdefghij"], 1: "1 2 3 4 5 6 7 8 9 10".split(" "), H: [..."कखगघङच"] };
export const WORDS = { subject: "Subject", cls: "Class", date: "Date", time: "Time", max: "Maximum marks", name: "Name", roll: "Roll number", note: "Instructions", marks: "marks", or: "Or", set: "Set", teacher: "For the teacher", answers: "Answers" };
/** Sheets are built from chunks: {h, it, stick: not alone at the foot of a page}. x is counted from the side where reading starts, so that a paper from right to left is the same list, mirrored. */
function sheets(S) {
  const [W, H] = S.page, M = 48, top = 42, bottom = H - 44, pages = []; let pg, y; const open = () => { pages.push((pg = { W, H, it: [], areas: [] })); y = top; }; open();
  const X = (x, w) => (S.rtl ? W - x - w : x);
  function put(c, src) {
    for (const i of c.it) {
      if (i.line) { const l = i.line, x0 = X(i.x - (i.a === "c" ? l.w / 2 : i.a === "e" ? l.w : 0), l.w); for (const r of l.runs) if (r.t.trim()) pg.it.push({ t: r.t, x: x0 + r.dx, y: y + i.y - (r.up > 0 ? 0.34 : r.up < 0 ? -0.12 : 0) * i.z, z: i.z * (r.up ? RUN : 1), b: i.b, dir: l.dir, c: i.c, w: width(r.t, S, i.b, l.dir) * i.z * (r.up ? RUN : 1), ...(r.up > 0 && !r.frac && [...r.t].every((c) => UP[c]) && { say: [...r.t].map((c) => UP[c]).join("") }) }); }
      else if (i.l) { const [a, b, c, d] = i.l; pg.it.push({ l: S.rtl ? [W - c, y + b, W - a, y + d] : [a, y + b, c, y + d], w: i.w || 0.6 }); } else if (i.r) pg.it.push({ ...i, r: [X(i.r[0], i.r[2]), y + i.r[1], i.r[2], i.r[3]] });
    }
    if (src && c.it.length) { const a = pg.areas.at(-1); if (a && a.src === src) a.h = y + c.h - a.y; else pg.areas.push({ src, y, h: c.h }); } y += c.h;
  }
  /** blocks: [{cs: chunks, src}], kept together when a page can hold them. */
  function place(blocks) {
    const h = (l) => l.reduce((a, b) => a + b.cs.reduce((q, c) => q + (c.loose ? 0 : c.h), 0), 0), all = h(blocks), room = bottom - top;
    if (all <= room) { if (y + all > bottom + 0.5) open(); for (const b of blocks) for (const c of b.cs) if (!(c.loose && (y === top || y + c.h > bottom))) put(c, b.src); return; }
    if (blocks.length > 1) { const k = blocks.length - 1; place(blocks.slice(0, k)); return place(blocks.slice(k)); }
    const [b] = blocks; b.cs.forEach((c, i) => { const n = c.stick && b.cs[i + 1]; if (y + c.h + (n ? n.h : 0) > bottom + 0.5 && y > top) { if (c.loose) return; open(); } if (!(c.loose && y === top)) put(c, b.src); });
  }
  return { pages, place, W, M, H, room: bottom - top, cw: W - 2 * M };
}
const text = (S, t, { x, w, z = S.z, b, a, c }) => String(t).split("\n").flatMap((p) => wrap(p, S, z, b, w)).map((line) => ({ h: z * 1.36, it: [{ line, x, y: z * 1.02, z, b, a, c }] }));
const line1 = (S, t, z, b) => wrap(t, S, z, b, 1e6)[0], loose = (h) => ({ h, it: [], loose: true });
export const markText = (v, S) => { const w = S.words.marks || WORDS.marks; return S.look === "word" ? `${fmt(v)} ${v === 1 && /^(marks|points)$/.test(w) ? w.slice(0, -1) : w}` : S.look === "[" ? `[${fmt(v)}]` : `(${fmt(v)})`; };
/** S: how it looks and what stands on top: {page, z, fam, rtl, math, words, look, signs, space, school, test, info: [[label, value]], name, roll, note, pics}. */
function head(S, sh, set, teacher) {
  const { M, W, cw } = sh, cs = [], w = S.words, z = S.z;
  if (teacher) { const l = line1(S, w.teacher || WORDS.teacher, min(24, (24 * (cw - 20)) / max(1, width(w.teacher || WORDS.teacher, S, true, "ltr") * 24)), true), hz = l.runs.length ? min(24, (24 * (cw - 20)) / max(1, width(l.runs[0].t, S, true, l.dir) * 24)) : 24; cs.push({ h: 48, it: [{ r: [M, 0, cw, 38], fill: 0 }, { line: line1(S, w.teacher || WORDS.teacher, hz, true), x: W / 2, y: 27, z: hz, b: true, a: "c", c: 1 }] }); }
  const lab = set == null ? null : line1(S, `${w.set || WORDS.set} ${"ABCD"[set]}`, 14, true), side = lab ? lab.w + 24 : 0, t0 = cs.length;
  if (teacher) cs.push(...text(S, w.answers || WORDS.answers, { x: W / 2, w: cw - 2 * side, z: 15, b: true, a: "c" })); if (S.school) cs.push(...text(S, S.school, { x: W / 2, w: cw - 2 * side, z: teacher ? 13 : 16, b: true, a: "c" })); if (S.test) cs.push(...text(S, S.test, { x: W / 2, w: cw - 2 * side, z: 13, b: true, a: "c" }));
  if (lab) { if (cs.length === t0) cs.push({ h: 24, it: [] }); cs[t0].it.push({ r: [W - M - lab.w - 14, 0, lab.w + 14, 22], w: 1.2 }, { line: lab, x: W - M - 7, y: 16, z: 14, b: true, a: "e" }); if (cs.slice(t0).reduce((a, c) => a + c.h, 0) < 24) cs.at(-1).h += 8; }
  if (cs.length) cs.push({ h: 5, it: [] }); const half = cw / 2 - 8; let row = []; const info = S.info.filter((x) => x[1]); // short ones stand two on a line
  const pair = () => { if (!row.length) return; const n = max(...row.map((r) => r.length)); for (let i = 0; i < n; i++) cs.push({ h: z * 1.42, it: row.flatMap((r, k) => (r[i] ? [{ line: r[i], x: k ? W - M : M, y: z * 1.05, z, a: k ? "e" : "" }] : [])) }); row = []; };
  for (const [l, v] of info) { row.push(wrap(`${l}: ${v}`, S, z, false, half)); if (row.length === 2) pair(); } pair(); if (cs.length) cs.push({ h: 8, it: [{ l: [M, 4, W - M, 4], w: 1 }] });
  if (!teacher) {
    const f = [S.name && [w.name || WORDS.name, 0.6], S.roll && [w.roll || WORDS.roll, 0.4]].filter(Boolean); if (f.length) { let x = M; const it = []; for (const [t, k] of f) { const l = line1(S, t + ":", z), wd = f.length > 1 ? cw * k - 6 : cw; it.push({ line: l, x, y: 18, z }, { l: [x + l.w + 5, 20, x + wd, 20] }); x += wd + 12; } cs.push({ h: 30, it }); }
    if (S.note) { cs.push(...text(S, (w.note || WORDS.note) + ":", { x: M, w: cw, b: true }), ...text(S, S.note, { x: M, w: cw })); cs.push({ h: 8, it: [{ l: [M, 5, W - M, 5] }] }); }
  } if (cs.length) { cs.push({ h: 4, it: [] }); sh.place([{ cs }]); }
}
const foot = (S, sh, set) => sh.pages.forEach((p, i) => { const t = `${set == null ? "" : "ABCD"[set] + " · "}${i + 1} / ${sh.pages.length}`, w = width(t, S) * 9; p.it.push({ t, x: (p.W - w) / 2, y: p.H - 24, z: 9, dir: "ltr", w }); });
/** The word that was typed between the two questions, unless the page has another one. */
const orWord = (S, x) => (S.own.or || (x.orw && !/^or$/i.test(x.orw) ? x.orw : "")) || WORDS.or;
/** Letter of choice i. */
export const sign = (S, i) => S.signs[i] ?? String(i + 1);
/** The paper for the pupils. c: count(...), set: 0 to 3 or null. */
export function layout(c, S, set = null) {
  const sh = sheets(S), { M, W, cw } = sh, z = S.z, qs = c.items.filter((x) => x.type === "q"), nw = max(16, ...qs.slice(-1).concat(qs[0] || []).map((q) => width(`${max(q.no, 10)}.`, S, true) * z + 7)), marks = qs.flatMap((q) => [q.sum, ...q.items.map((i) => i.marks)]).filter((v) => v != null), mw = marks.length ? max(...[...new Set(marks)].map((v) => line1(S, markText(v, S), z).w)) + 12 : 0, tx = M + nw, tw = cw - nw - mw; head(S, sh, set, false);
  const outer = (cs, v) => { const l = cs.at(-1); if (v != null && l) l.it.push({ line: line1(S, markText(v, S), z), x: W - M, y: z * 1.02, z, a: "e" }); };
  const pics = (l, x, w) => l.flatMap((p) => { const g = S.pics[p.id]; if (!g) return []; let pw = w * ({ small: 0.3, large: 1 }[p.size] || 0.55), ph = (pw * g.h) / g.w; const most = sh.room * (p.size === "large" ? 0.7 : 0.4); if (ph > most) { pw *= most / ph; ph = most; } return [{ h: ph + 10, it: [{ r: [x, 5, pw, ph], im: p.id }] }]; });
  let wait = []; const secOf = new Map(c.secs.filter((s) => s.head).map((s) => [s.head, s]));
  for (const x of c.items) {
    if (x.type === "head") { const s = secOf.get(x), hz = z + 2, sum = s?.line ? line1(S, s.line, z, true) : null, cs = [loose(z * 0.6), ...text(S, x.show ?? x.text, { x: M, w: cw - (sum ? sum.w + 14 : 0), z: hz, b: true })]; if (sum) cs[1].it.push({ line: sum, x: W - M, y: hz * 1.02, z, b: true, a: "e" }); for (const t of x.subs || x.sub) cs.push(...text(S, t, { x: M, w: cw })); cs.push({ h: z * 0.45, it: [] }); cs.forEach((k) => (k.stick = true)); if (wait.length) sh.place(wait); wait = [{ cs, src: x }]; continue; }
    if (x.type === "note") { wait.push({ cs: [...text(S, x.text, { x: M, w: cw }), { h: z * 0.6, it: [] }], src: x }); continue; }
    if (x.type === "read") { const cs = text(S, x.text, { x: M + 12, w: cw - 12 }).concat(pics(x.pics, M + 12, cw - 12)); for (const k of cs) k.it.push({ l: [M + 3, 0, M + 3, k.h], w: 1.2 }); wait.push({ cs: [...cs, { h: z * 0.6, it: [] }], src: x }); continue; }
    const cs = []; if (x.or) cs.push(...text(S, orWord(S, x), { x: W / 2, w: cw, b: true, a: "c" }), { h: 3, it: [] }); cs.forEach((k) => (k.stick = true)); const t = text(S, x.text, { x: tx, w: tw }); t[0].it.push({ line: line1(S, `${x.no}.`, z, true), x: M, y: z * 1.02, z, b: true }); outer(t, x.parts && x.marks == null ? null : x.sum); if (x.parts || x.items.length) t.at(-1).stick = true; cs.push(...t, ...pics(x.pics, tx, tw));
    if (x.items.length) {
      const l = x.items.map((i, k) => ({ i, s: line1(S, x.parts ? `(${x.parts === "i" ? ROMAN[k] || k + 1 : SIGNS.a[k] || k + 1})` : `${sign(S, k)})`, z) })), lw = max(...l.map((k) => k.s.w)) + 6, need = max(...l.map((k) => k.i.t ? line1(S, k.i.t, z).w : 20)) + lw + 12, n = l.length, cols = x.parts ? 1 : (n === 2 ? [2, 1] : n === 3 ? [3, 1] : [4, 2, 1]).find((k) => k === 1 || need <= tw / k), rows = []; cs.push({ h: 3, it: [], stick: true });
      for (let r = 0; r < n; r += cols) { const cells = l.slice(r, r + cols).map((k, j) => { const x0 = tx + (tw / cols) * j, cc = text(S, k.i.t, { x: x0 + lw, w: tw / cols - lw - (cols > 1 ? 8 : 0) }); cc[0].it.push({ line: k.s, x: x0, y: z * 1.02, z }); if (x.parts) outer(cc, k.i.marks); return cc; }), h = max(...cells.map((k) => k.length)); const it = []; cells.forEach((cc) => cc.forEach((k, j) => k.it.forEach((q) => it.push({ ...q, y: q.y + j * z * 1.36 })))); rows.push({ h: h * z * 1.36 + 2, it }); }
      const all = rows.reduce((a, r) => a + r.h, 0); if (x.parts || all > sh.room * 0.8) cs.push(...rows); else { let y = 0; const it = []; for (const r of rows) { it.push(...r.it.map((q) => ({ ...q, y: q.y + y }))); y += r.h; } cs.push({ h: y, it }); }
    }
    const sp = x.space || S.space; if (sp && sp.k !== "none" && (x.space || !x.items.length || x.parts)) { if (sp.k === "box") { const h = min(sh.room - 40, sp.n * LINE); cs.push({ h: h + 8, it: [{ r: [tx, 5, W - M - tx, h], w: 0.8 }] }); } else for (let i = 0; i < sp.n; i++) cs.push({ h: LINE, it: [{ l: [tx, LINE - 2, W - M, LINE - 2], w: 0.5 }] }); }
    cs.push(loose(z * 0.75)); wait.push({ cs, src: x }); sh.place(wait); wait = [];
  }
  if (wait.length) sh.place(wait); foot(S, sh, set); return sh.pages;
}
/** The teacher's pages: what was marked as right, question by question. */
export function answers(c, S, set = null) {
  const sh = sheets(S), { M, W, cw } = sh, z = S.z; head(S, sh, set, true); let hd = null; const secOf = new Map(c.secs.filter((s) => s.head).map((s) => [s.head, s]));
  for (const x of c.items) {
    if (x.type === "head") { const s = secOf.get(x), cs = [loose(z * 0.5), ...text(S, x.show ?? x.text, { x: M, w: cw - 90, z: z + 1, b: true })]; if (s?.line) cs[1].it.push({ line: line1(S, s.line, z, true), x: W - M, y: (z + 1) * 1.02, z, b: true, a: "e" }); hd = { cs, src: x }; continue; } if (x.type !== "q") continue;
    const right = x.items.map((i, k) => (i.ok ? `${sign(S, k)}) ${i.t}` : "")).filter(Boolean), from = set ? `${S.words.set || WORDS.set} A: ${x.was}` : "", fl = from && line1(S, from, z - 1.5), t = [...right, x.ans].filter(Boolean).join("\n") || "–", cs = text(S, t, { x: M + 58, w: cw - 58 - 60 - (fl ? fl.w + 12 : 0), b: right.length > 0 }), no = line1(S, `${x.or ? orWord(S, x) + " " : ""}${x.no}.`, z, true); cs[0].it.push({ line: no, x: M + 48, y: z * 1.02, z, b: true, a: "e" }); if (x.sum != null) cs[0].it.push({ line: line1(S, markText(x.sum, S), z), x: W - M, y: z * 1.02, z, a: "e" }); if (fl) cs[0].it.push({ line: fl, x: W - M - 60, y: z * 1.02, z: z - 1.5, a: "e" }); cs.push({ h: 5, it: [{ l: [M, 2, W - M, 2], w: 0.25 }] }); sh.place([hd, { cs, src: x }].filter(Boolean)); hd = null;
  } foot(S, sh, set); return sh.pages;
}

/* ---------- Picture and PDF ---------- */
/** k: pixels for a point. pics: id -> loaded picture. on: what is being typed, marked beside it. */
export function paint(cv, page, k, S, pics, on) {
  cv.width = round(page.W * k); cv.height = round(page.H * k); const g = cv.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, cv.width, cv.height); g.setTransform(k, 0, 0, k, 0, 0); for (const a of page.areas) if (a.src.s === on) { g.fillStyle = "#FFF0B3"; g.fillRect(34, a.y - 2, page.W - 68, a.h + 2); g.fillStyle = "#2546E8"; g.fillRect(S.rtl ? page.W - 34 : 30, a.y - 2, 4, a.h + 2); }
  for (const i of page.it) { g.strokeStyle = "#000"; g.fillStyle = i.c ? "#fff" : "#000"; g.lineWidth = i.w || 0.6; if (i.l) { g.beginPath(); g.moveTo(i.l[0], i.l[1]); g.lineTo(i.l[2], i.l[3]); g.stroke(); } else if (i.r) { const p = i.im != null && pics.get(i.im); if (i.im != null) { if (p) g.drawImage(p, ...i.r); } else if (i.fill != null) g.fillRect(...i.r); else g.strokeRect(...i.r); } else { g.font = css(S, i.b, i.z); calm(g); g.direction = i.dir; g.textAlign = "left"; g.fillText(i.t, i.x, i.y); } }
}
const hex = (s) => { let h = "FEFF"; for (let i = 0; i < s.length; i++) h += s.charCodeAt(i).toString(16).padStart(4, "0"); return `<${h}>`; }, bare = (s) => s.replace(/[\u2066-\u2069]/g, "").replace(/\u00a0/g, " ");
/** Text is text where the PDF fonts have the letters. Other scripts are drawn at 600 dots per inch, with their letters behind them, so that they too can be searched and copied. */
export async function makePdf(groups, S, title, step = () => {}) {
  const P = await L.lib(), doc = await P.PDFDocument.create(), x = doc.context, N = P.PDFName.of, F = [await doc.embedFont(P.StandardFonts[FAM[S.fam][0]]), await doc.embedFont(P.StandardFonts[FAM[S.fam][1]])], masks = new Map(), ims = new Map(), pages = groups.flat();
  const mask = (i) => {
    const key = [i.t, i.b, i.dir, i.z].join("\u0001"); let m = masks.get(key); if (m) return m; const px = (i.z * 600) / 72, pad = ceil(px * 0.4), w = min(9000, ceil((i.w / i.z) * px) + 2 * pad), up = ceil(px * 1.35), h = up + ceil(px * 0.6), c = el("canvas", { width: w, height: h }), g = c.getContext("2d", { willReadFrequently: true }); g.font = css(S, i.b, px); calm(g); g.direction = i.dir; g.textAlign = "left"; g.fillText(i.t, pad, up);
    const a = g.getImageData(0, 0, w, h).data, bw = ceil(w / 8), bits = new Uint8Array(bw * h); for (let y = 0; y < h; y++) for (let q = 0; q < w; q++) if (a[(y * w + q) * 4 + 3] > 127) bits[y * bw + (q >> 3)] |= 128 >> (q & 7); const u = 72 / 600;
    m = { id: "T" + masks.size, ref: x.register(x.flateStream(bits, { Type: "XObject", Subtype: "Image", Width: w, Height: h, ImageMask: true, BitsPerComponent: 1, Decode: [1, 0] })), w: w * u, h: h * u, dx: pad * u, dy: (h - up) * u }; masks.set(key, m); return m;
  };
  for (const [n, pg] of pages.entries()) {
    if (n % 3 === 0) { step(n / pages.length); await new Promise((r) => setTimeout(r)); } const page = doc.addPage([pg.W, pg.H]), Y = (v) => f2(pg.H - v), xo = {}, ops = [];
    for (const i of pg.it) {
      if (i.l) ops.push(`${f2(i.w)} w ${f2(i.l[0])} ${Y(i.l[1])} m ${f2(i.l[2])} ${Y(i.l[3])} l S`);
      else if (i.r) { const [a, b, w, h] = i.r; if (i.im != null) { const g = S.pics[i.im]; if (!ims.has(i.im)) { const b = Uint8Array.from(atob(g.d.split(",")[1]), (c) => c.charCodeAt(0)); ims.set(i.im, b[0] === 0xff ? await doc.embedJpg(b) : await doc.embedPng(b)); } xo["P" + i.im] = ims.get(i.im).ref; ops.push(`q ${f2(w)} 0 0 ${f2(h)} ${f2(a)} ${Y(b + h)} cm /P${i.im} Do Q`); } else ops.push(i.fill != null ? `0 g ${f2(a)} ${Y(b + h)} ${f2(w)} ${f2(h)} re f` : `${f2(i.w)} w ${f2(a)} ${Y(b + h)} ${f2(w)} ${f2(h)} re S`); }
      else { const col = i.c ? "1 g" : "0 g"; if (plain(i.t, S, i.b)) { const t = `${col} BT /F${+!!i.b} ${f2(i.z)} Tf ${f2(i.x)} ${Y(i.y)} Td ${F[+!!i.b].encodeText(i.t)} Tj ET`; ops.push(i.say ? `/Span <</ActualText ${hex(i.say)}>> BDC ${t} EMC` : t); } else { const m = mask(i); xo[m.id] = m.ref; ops.push(`/Span <</ActualText ${hex(bare(i.t))}>> BDC q ${col} ${f2(m.w)} 0 0 ${f2(m.h)} ${f2(i.x - m.dx)} ${f2(pg.H - i.y - m.dy)} cm /${m.id} Do Q BT 3 Tr /F0 ${f2(i.z)} Tf ${f2((i.w / i.z / width("x", S)) * 100)} Tz ${f2(i.x)} ${Y(i.y)} Td (x) Tj 100 Tz 0 Tr ET EMC`); } }
    }
    page.node.set(N("Contents"), x.register(x.flateStream(ops.join("\n")))); page.node.set(N("Resources"), x.obj({ Font: { F0: F[0].ref, F1: F[1].ref }, XObject: xo }));
  }
  doc.setTitle(title); doc.catalog.getOrCreateViewerPreferences().setPrintScaling(P.PrintScaling.None); try { return await savePdf(doc); } catch (e) { throw e instanceof UserError ? e : new UserError("The paper could not be made on this device. Your questions are still here."); }
}
