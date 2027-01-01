// Running balance check: says for the whole statement whether every sum agrees, and shows each place that does not as a sum on paper.
// Works on the lines read by lines.js, or on a sheet from Excel or CSV. Numbers are whole hundredths. Nothing is mended by itself.
import { L, el, out, render, plural, size, stem, UserError } from "./core.js";
import { results, toast } from "./ui.js";
import { button, choice } from "./kit.js";

/* ---------- How the file writes its numbers ---------- */
/** Dinars and the rial of Oman have a thousand parts. U: parts in one, DP: digits after the point. Set for the file that is open. */
export let U = 100, DP = 2; const unit = (three) => { DP = three ? 3 : 2; U = three ? 1000 : 100; };
const THREE = /\b(?:KWD|KD|BHD|BD|OMR|JOD|JD|TND|DT|LYD|IQD)\b|dinars?\b|دينار|د\.ك|د\.ب|ر\.ع/i;
const NB = "'’\u00a0\u202f", SYM = /(?!₹)\p{Sc}/u, digits = (s) => s.replace(/\D/g, "");
/** Looks at all texts of a file: {dec, grp, space, lakh, whole, sym}. One number alone never decides. */
export function styleOf(texts) {
  const all = texts.join("\n"), n = { ".": 0, ",": 0 }, g = {}; let nums = 0, lakh = false, near = 0;
  const count = (re) => (all.match(re) || []).length, two = count(/(?<![\d.,])(?:\d{1,3}(?:,\d{2,3})+|\d+)\.\d{2}(?![\d.,])/g), sure = count(/(?<![\d.,])(?:0|\d{1,3}(?:,\d{3})+)\.\d{3}(?![\d.,])/g), any = count(/(?<![\d.,])(?:\d{1,3}(?:,\d{3})+|\d+)\.\d{3}(?![\d.,])/g); unit(any > two * 4 && (sure > 0 || (any > 1 && THREE.test(all)))); if (DP === 3) return { dec: ".", space: false, lakh: false, whole: false, grp: ",", three: true, sym: SYM.test(all) };
  for (const [dec, sep] of [[".", ","], [",", "."]]) for (const m of all.matchAll(new RegExp(`(?<![\\d.,/'’-])(?:\\d{1,3}(?:[${sep} ${NB}]\\d{2,3})+|\\d+)\\${dec}\\d{2}(?![\\d.,])`, "g"))) {
    n[dec]++; nums++; const r = m[0].slice(0, -3), s = /[^\d]/.exec(r)?.[0]; if (s || r.length > 3) { const k = dec + (s || ""); g[k] = (g[k] || 0) + 1; } if (dec === "." && /^\d{1,2}(,\d\d)+,\d{3}$/.test(r)) lakh = true;
  }
  const whole = !nums; if (whole) { n["."] = (all.match(/(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d.,])/g) || []).length; n[","] = (all.match(/(?<![\d.,])\d{1,3}(?:\.\d{3})+(?![\d.,])/g) || []).length; }
  const dec = n[","] > n["."] ? "," : ".", of = (s) => g[dec + s] || 0; near = Math.max(of(","), of("."), of(""), of("'"), of("’"), of("\u00a0"), of("\u202f"));
  const space = of(" ") > near && of(" ") > nums * 0.2, seps = [" ", ",", ".", "'", "’", "\u00a0", "\u202f", ""].filter((s) => s !== dec && (s !== " " || space)), top = seps.reduce((a, b) => (of(b) > of(a) ? b : a), seps[0]);
  return { dec, space, lakh, whole, grp: of(top) ? top : whole ? (dec === "." ? "," : ".") : dec === "," ? "." : ",", sym: SYM.test(all) && !/₹|\brs\b|\binr\b/i.test(all) };
}
/** Is the writing other than 1,234.50? Then the texts are rewritten before they are read. */
export const other = (st) => st.dec === "," || st.sym || st.space || (st.grp && st.grp !== ",");
/** The same text with its numbers as 1,234.50. The length stays, so the places on the page stay too. */
export function plain(s, st) {
  if (st.sym) s = s.replace(/([-−–+(])((?!₹)\p{Sc})(?=\s?\d)/gu, " $1").replace(/(?!₹)\p{Sc}/gu, " ");
  const sep = `[${st.dec === "," ? "." : ","}${NB}${st.space ? " " : ""}]`;
  if (st.dec === ",") s = s.replace(/^(\s*)(\d\d)\.(\d\d)\.(?=\s|$)/, "$1$2/$3 ");
  return s.replace(new RegExp(`(?<![\\d.,])(?:\\d{1,3}(?:${sep}\\d{2,3})*${sep}\\d{3}(?:\\${st.dec}\\d{1,${DP}})?|\\d+\\${st.dec}\\d{1,${DP}})(?!\\d|[.,]\\d)`, "g"), (m) => { const k = new RegExp(`\\${st.dec}\\d{1,${DP}}$`).exec(m), r = k ? m.slice(0, k.index) : m; return r.replace(/\D/g, ",") + (k ? "." + k[0].slice(1) : ""); });
}
/** A number as the file would write it. */
export function show(p, st) {
  const a = Math.abs(p), r = String(Math.floor(a / U)), d = a % U, i = st.lakh ? r.replace(/(\d)(?=(\d\d)+\d$)/g, "$1,") : r.replace(/\B(?=(\d{3})+$)/g, st.grp);
  return (p < 0 ? "-" : "") + i + (st.whole && !d ? "" : st.dec + String(d).padStart(DP, "0"));
}
/** "1.234,50-" -> {p, neg, mark}. {bad} when it has digits but is not a sound number. null for anything else. */
export function num(s, st) {
  const raw = String(s ?? "").trim(); if (!/\d/.test(raw)) return null;
  const t = plain(raw.replace(/₹|\brs\.?|\binr\b/gi, ""), st).replace(/^[A-Z]{3}(?=[\s\d-])|(?<=[\d\s])(?!CR|DR)[A-Z]{3}$/, "").replace(/\s+/g, ""), m = /^([-−–+(]*)(\d+|\d{1,3}(?:,\d{2,3})*,\d{3})(?:\.(\d{1,3}))?([-−–+)]*)\(?(cr|dr|c|d)?\)?\.?$/i.exec(t);
  if (!m || digits(m[2]).length > 12 || m[3]?.length > DP) return digits(t).length > t.length * 0.5 && !/\d[-/:]\d|\d\.\d+\.\d/.test(t) ? { bad: true, raw } : null;
  return { p: +digits(m[2]) * U + +(m[3] || "").padEnd(DP, "0"), neg: /[-−–(]/.test(m[1] + m[4]), mark: m[5] ? (/^c/i.test(m[5]) ? "in" : "out") : null, raw };
}

/* ---------- The check ---------- */
/* An entry: {kind: line | open | close | carry, am: [{p, dir, bad, free}], bal: whole number or null, neg, count}. It is walked in the order of time. */
const OPEN = /open|initial|previous|\blast\b/i, LOOSE = /current|available/i;
export const kindOf = (t) => (OPEN.test(t) ? "open" : /clos|final/i.test(t) ? "close" : LOOSE.test(t) ? "loose" : "carry");
const signed = (a, k) => (a.dir ? [(a.dir === "in" ? 1 : -1) * k * a.p] : [a.p, -a.p]);
/** What a line may add to the balance. null when its amount could not be read. */
function ways(e, k) {
  if (!e.am.length) return [0]; if (e.am.length === 1) return e.am[0].bad ? null : signed(e.am[0], k);
  const ok = e.am.filter((a) => !a.bad), o = ok.flatMap((a) => signed(a, k)); if (ok.length === e.am.length && ok.every((a) => a.dir)) o.unshift(ok.reduce((s, a) => s + signed(a, k)[0], 0)); return o.length ? o : null;
}
function walk(list, marked, k) {
  const val = (e) => (marked && e.neg ? -e.bal : e.bal), steps = [], un = [], breaks = []; let prev = null, g = [], shut = false, fresh = null, part = 0, fits = 0;
  const alone = (why) => { for (const e of g) if (e.count) un.push({ e, why }); g = []; };
  for (const e of list) {
    if (e.kind === "loose") continue;
    if (e.kind === "open") { alone("end"); if (prev && val(e) !== prev.v) fresh = { e, was: prev.v }; prev = { e, v: val(e) }; shut = false; continue; }
    if (e.kind === "line") { if (fresh) { breaks.push(fresh); fresh = null; part++; } g.push(e); if (e.bal == null) continue; }
    else if (!prev || (e.kind === "close" && prev.e.kind === "open" && !g.length)) { if (e.kind === "carry") { alone("start"); prev = { e, v: val(e) }; } continue; }
    const v = val(e); if (!prev) { alone("start"); prev = { e, v }; continue; }
    const d = v - prev.v, opt = g.map((x) => ways(x, k)), s = { g, e, prev, v, d, part, read: opt.every(Boolean), ok: false };
    if (s.read) { let sums = [0]; for (const o of opt) { sums = [...new Set(sums.flatMap((a) => o.map((b) => a + b)))]; if (sums.length > 4096) sums = sums.slice(0, 4096); } s.s = sums.reduce((a, b) => (Math.abs(d - b) < Math.abs(d - a) ? b : a)); s.err = d - s.s; s.ok = !s.err; }
    if (!s.ok && shut) { breaks.push({ e, was: prev.v }); part++; alone("start"); } else { steps.push(s); if (s.ok && g.some((x) => x.am.length)) fits++; }
    prev = { e, v }; g = []; shut = e.kind === "close";
  }
  alone("end"); return { steps, un, breaks, fits, marked, k };
}
/** Two amounts that one slip of the eye or the finger turns into each other: one digit, two digits changed over, a digit lost, a dot moved. */
export function slip(a, b) {
  const x = String(a), y = String(b); if (a === b) return false; if (a === b * 10 || b === a * 10 || a === b * 100 || b === a * 100) return true;
  if (x.length === y.length) { const w = [...x].flatMap((c, i) => (c === y[i] ? [] : [i])); return w.length === 1 || (w.length === 2 && w[1] === w[0] + 1 && x[w[0]] === y[w[1]] && x[w[1]] === y[w[0]]); }
  const [s, l] = x.length < y.length ? [x, y] : [y, x]; return l.length === s.length + 1 && s.length > 3 && [...l].some((_, i) => l.slice(0, i) + l.slice(i + 1) === s);
}
/** -> {back, marked, k, steps, places, cents, un, breaks, total, checked, fits}. The way of reading that agrees with the most lines is taken. */
export function check(list) {
  const rev = [...list].reverse(); let best = null; for (const back of [false, true]) for (const marked of [true, false]) for (const k of [1, -1]) { const r = walk(back ? rev : list, marked, k); r.back = back; if (!best || r.fits > best.fits) best = r; }
  // Columns without names: the lines that agree show which one is money in.
  const learn = new Map(); for (const s of best.steps) if (s.ok && s.g.length === 1 && s.g[0].am.length === 1) { const f = s.g[0].am[0].free; if (f >= 0) { const l = learn.get(f) || { in: 0, out: 0 }; l[s.d * best.k > 0 ? "in" : "out"]++; learn.set(f, l); } }
  const taught = (a) => { const l = learn.get(a.free); return !l ? null : l.in > 2 && !l.out ? "in" : l.out > 2 && !l.in ? "out" : null; };
  const { steps, k } = best, places = [], cents = [];
  for (let i = 0; i < steps.length; i++) {
    const s = steps[i], n = steps[i + 1], a = s.g.length === 1 && s.g[0].am.length === 1 ? s.g[0].am[0] : null; if (s.ok) continue; const p = { s, src: s.e.src };
    if (!s.read) { places.push({ ...p, type: "unread" }); continue; }
    if (a && !a.dir) { const t = taught(a); if (t) { s.s = (t === "in" ? 1 : -1) * k * a.p; s.err = s.d - s.s; } }
    if (Math.abs(s.err) === 1) { cents.push(s); continue; }
    if (n && !n.ok && n.read && n.prev.e === s.e && n.part === s.part) { // Where the page does not say in or out, any way that makes both agree will do.
      const b = n.g.length === 1 && n.g[0].am.length === 1 ? n.g[0].am[0] : null, free = (x, v) => (x && !x.dir ? [v, -v] : [v]), hit = free(a, s.s).find((v) => free(b, n.s).some((w) => v + w === s.d + n.d)); if (hit != null) { s.s = hit; s.err = s.d - hit; places.push({ ...p, type: "bal", next: n, should: s.v - s.err }); i++; continue; } }
    if (a) { const before = steps[i - 1]?.g; p.twice = s.d === 0 && a.p && before?.length === 1 && before[0].am[0]?.p === a.p; const dir = s.s === 0 ? null : s.s * s.d > 0; p.flip = Math.abs(s.d) === a.p; p.alt = dir && !p.flip ? Math.abs(s.d) : null; p.slip = p.alt != null && slip(p.alt, a.p); }
    p.last = !n || n.part !== s.part; p.first = !steps[i - 1] || steps[i - 1].part !== s.part; places.push({ ...p, type: !s.g.length || !s.g.some((x) => x.am.length) ? "jump" : p.twice ? "twice" : p.flip ? "flip" : "gap" });
  }
  const total = list.filter((e) => e.count).length, lost = places.filter((p) => p.type === "unread").reduce((q, p) => q + p.s.g.filter((e) => e.count).length, 0);
  return { ...best, places, cents, total, checked: total - best.un.length - lost, lines: steps.filter((s) => s.g.some((x) => x.am.length)).length };
}

/* ---------- A sheet from Excel or CSV ---------- */
/** Texts of a sheet, with cells that go over several columns or rows in their place, and the true number behind each one. */
async function sheets(bytes) {
  const { xlsx } = await import("./office-in.js"), w = await xlsx(bytes), Z = await L.zip(), z = await Z.loadAsync(bytes);
  try {
    const list = w.sheets.filter((s) => !s.hidden && !s.empty), got = []; if (!list.length) throw new UserError("This sheet is empty.");
    for (const s of list) {
      const d = new DOMParser().parseFromString(await z.file(s.path.replace(/^\//, "")).async("string"), "text/xml"), raw = new Map(), hid = new Set(); let r = 0, last = 0;
      for (const row of d.getElementsByTagNameNS("*", "row")) { r = +row.getAttribute("r") || r + 1; last = r; if (/^(1|true)$/.test(row.getAttribute("hidden") || "")) hid.add(r); let c = -1; for (const x of row.children) { const ref = /^[A-Z]+/.exec(x.getAttribute("r") || "")?.[0]; c = ref ? [...ref].reduce((a, q) => a * 26 + q.charCodeAt(0) - 64, 0) - 1 : c + 1; const t = x.getAttribute("t"), v = [...x.children].find((q) => q.localName === "v")?.textContent; if ((!t || t === "n") && v) raw.set(r + "," + c, +v); } }
      const h = new DOMParser().parseFromString(s.html()[0].html, "text/html"), rows = [], over = {}; let no = 0;
      for (const tr of h.querySelectorAll("tr")) { do no++; while (hid.has(no)); const cells = []; let c = 0; for (const td of tr.cells) { while (over[no + "," + c]) c++; const col = s.cols[c], t = td.textContent.trim(); if (t) cells[col] = { t, v: raw.get(no + "," + col) }; for (let a = 0; a < td.rowSpan; a++) for (let b = 0; b < td.colSpan; b++) if (a || b) over[no + a + "," + (c + b)] = 1; c++; } rows.push({ no, cells }); }
      got.push({ name: s.name, rows, hidden: hid.size });
    }
    return got;
  } finally { w.free(); }
}
async function openRows(file) {
  const b = new Uint8Array(await file.arrayBuffer()); if (b[0] === 0x50 && b[1] === 0x4b) return sheets(b);
  if (/\.xls[xm]?$/i.test(file.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV and try again.");
  const { decode, csvRows } = await import("./office-in.js"), t = decode(b).replace(/^\ufeff/, ""); if (!t.trim()) throw new UserError(`“${file.name}” is empty.`);
  return [{ name: "", hidden: 0, rows: csvRows(t, /\.tsv$/i.test(file.name) ? "\t" : "").map((r, i) => ({ no: i + 1, cells: r.map((c) => (c.trim() ? { t: c.trim() } : undefined)) })) }];
}
const H = { bal: /\bbal(?:ance)?\b|saldo|solde|saldó|बैलेंस|शेष/i, out: /debit|withdraw|\bout\b|\bdr\b|paid|spent|payment|expense|soll|ausgabe|débit|retiro|cargo|निकासी|नामे/i, in: /credit|deposit|\bin\b|\bcr\b|received|receipt|income|haben|einnahme|crédit|ingreso|abono|जमा/i };
const SUM = /^(?:(?:grand|sub|page|net)[ -]*)?(?:totals?|sum|summe|gesamt|totale?|योग|कुल)\b/i, CARRY = /\b(?:opening|closing|initial|final|previous) bal|\bbal(?:ance)? ?(?:b\/?f|c\/?f|forward)|brought (?:forward|down)|carried (?:forward|down)|^(?:b\/f|c\/f)$|anfangssaldo|endsaldo|saldo inicial|saldo final|solde initial|solde final/i;
/** The cells as numbers, and which columns can hold money. */
function table(sh) {
  const st = styleOf(sh.rows.flatMap((r) => r.cells.filter((c) => c && c.v == null).map((c) => c.t))), cols = new Map();
  for (const r of sh.rows) r.cells.forEach((c, i) => { if (!c) return; const n = num(c.t, c.v == null ? st : { dec: ".", grp: "," , sym: SYM.test(c.t) }); c.n = c.v != null && n ? { p: Math.round(Math.abs(c.v) * U), neg: c.v < 0, mark: n.mark, raw: c.t } : n; const q = cols.get(i) || cols.set(i, { i, n: 0, all: 0, len: 0, mark: 0 }).get(i); q.all++; if (c.n && !c.n.bad) q.n++; else { q.len += c.t.length; if (/^(?:cr|dr|c|d|credit|debit|in|out|\+|-)\.?$/i.test(c.t)) q.mark++; } });
  if (!sh.rows.some((r) => r.cells.some((c) => c && c.v == null && c.n && !c.n.bad))) { const v = sh.rows.flatMap((r) => r.cells.filter((c) => c?.v != null && c.n)); st.whole = v.every((c) => Number.isInteger(c.v)); st.lakh = v.some((c) => /\d,\d\d,\d{3}/.test(c.t)); }
  const l = [...cols.values()], head = sh.rows.find((r) => r.cells.filter((c) => c && !c.n).length > 1 && r.cells.some((c) => c && H.bal.test(c.t))) || null, title = (i) => head?.cells[i]?.t || "";
  return { st, cols: l, money: l.filter((c) => c.n > 0 && c.n >= (c.all - 1) * 0.5), type: l.find((c) => c.mark > 1 && c.mark >= (c.all - 1) * 0.8)?.i, head, title, text: [...l].filter((c) => c.n < c.all * 0.5).sort((a, b) => b.len - a.len)[0]?.i, sh };
}
const letter = (i) => { let s = ""; for (i++; i; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + ((i - 1) % 26)) + s; return s; };
/** Rows to entries, with the three columns known. */
function entries(T, pick, rows = T.sh.rows) {
  const o = []; for (const r of rows) {
    if (r === T.head) continue; const at = (i) => r.cells[i]?.n || null, b = at(pick.bal), one = pick.in === pick.out, words = r.cells.filter((c) => c && !c.n).map((c) => c.t).join(" "), am = [];
    if (one) { const a = at(pick.in), m = T.type != null ? r.cells[T.type]?.t : ""; if (a && (a.bad || a.p)) am.push({ ...a, dir: a.mark || (m ? (/^(?:c|in|\+)/i.test(m) ? "in" : "out") : a.neg ? "out" : pick.signs ? "in" : null) }); }
    else for (const k of ["in", "out"]) { const a = pick[k] == null ? null : at(pick[k]); if (a && (a.bad || a.p)) am.push({ ...a, dir: a.neg && !pick["neg" + k] ? (k === "in" ? "out" : "in") : k }); }
    if (!b && !am.length) continue; const first = r.cells.find((c) => c)?.t || ""; if (SUM.test(first) || (SUM.test(r.cells[T.text]?.t || "") && !/^\d{1,4}[-/. ][A-Za-z\d]{1,9}[-/. ]\d{2,4}\b/.test(first))) continue; const carry = CARRY.test(words) && b && !b.bad;
    o.push({ kind: carry ? kindOf(words.replace(/anfang|inicial|initial/i, "opening").replace(/endsaldo|final/i, "closing")) : "line", am: carry ? [] : am, bal: b && !b.bad ? b.p : null, neg: !!b && (b.neg || b.mark === "out"), badBal: b?.bad ? b.raw : null, marked: !!b?.mark, count: !carry && am.length > 0, src: r, row: r.no, desc: r.cells[T.text]?.t || "", date: r.cells.find((c, i) => c && i !== T.text && !(c.n && !c.n.bad && T.money.some((m) => m.i === i)))?.t || "" });
  } return o;
}
/** Tries the columns and takes those with which the most rows agree. The names at the top decide when the sums do not. */
function guess(T) {
  const m = T.money.slice(-9).map((c) => c.i), rows = T.sh.rows.slice(0, 260), named = (k) => m.find((i) => H[k].test(T.title(i))); let best = null;
  const neg = (i) => { const l = T.sh.rows.map((r) => r.cells[i]?.n).filter((n) => n && !n.bad && n.p); return l.length > 0 && l.every((n) => n.neg); }, some = (i) => T.sh.rows.some((r) => r.cells[i]?.n?.neg);
  for (const bal of m) for (const a of m) if (a !== bal) for (const b of m) if (b !== bal) {
    const p = { bal, in: a, out: b, signs: some(a), negin: neg(a), negout: neg(b) }, e = entries(T, p, rows); if (!e.length) continue; const r = check(e), t = T.title, s = r.fits + (H.bal.test(t(bal)) ? 0.4 : 0) + (r.k > 0 ? 0.1 : 0) + (a === b ? (/amount|betrag|montant|importe/i.test(t(a)) ? 0.3 : 0) : (H.in.test(t(a)) && !H.out.test(t(a)) ? 0.25 : 0) + (H.out.test(t(b)) && !H.in.test(t(b)) ? 0.25 : 0)); if (!best || s > best.s) best = { ...p, s, fits: r.fits };
  }
  if (!best) return null; const o = { ...best };
  // The names win when they say it the other way round, as on a card or a loan.
  if (o.in !== o.out && H.out.test(T.title(o.in)) && !H.in.test(T.title(o.in)) && H.in.test(T.title(o.out)) && !H.out.test(T.title(o.out))) [o.in, o.out] = [o.out, o.in];
  if (o.fits < 2 && named("bal") != null && (named("in") ?? named("out")) != null) { o.bal = named("bal"); o.in = named("in") ?? named("out"); o.out = named("out") ?? named("in"); }
  return o;
}

/* ---------- The part of the page ---------- */
const COUNT = (n) => n.toLocaleString("en-IN"), lineN = (n) => `${COUNT(n)} ${n === 1 ? "line" : "lines"}`, listed = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l[l.length - 1] : String(l[0]));
/** own: {page(no) -> {pg, w, turn}, whole(entry), amount(entry, p, dir), clear(entry), after(result)} from the statement page. */
export function balance(own) {
  const title = el("h2.bal-say", { tabindex: "-1" }), live = el("p.vh", { role: "status" }), facts = el("p.bal-facts"), honest = el("p.small.bal-true", {}, "This means that the numbers fit together. It does not mean that every payment is right, or that the statement is real."), acts = el("p.acts"), body = el("div.bal-body", { hidden: true }), ask = el("div.bal-ask", { hidden: true }), res = el("div.plate.out", { hidden: true }), sec = el("section.step.bal", { hidden: true, "aria-label": "Running balance check" }, ask, title, live, facts, acts, body, honest);
  let src = null, R = null, at = 0, open = false, form = false, seq = 0, fix = new Map(), looked = new Set(), name = "";
  const st = () => src.st, f = (p) => show(p, st()), mark = () => R.marked && src.list.some((e) => e.marked), bal = (v) => (mark() ? f(Math.abs(v)) + (v < 0 ? " Dr" : " Cr") : f(v)), sheet = () => src.kind === "sheet", it = () => (sheet() ? "sheet" : "page");
  const where = (e) => (sheet() ? `Row ${e.row}` : `Page ${e.page}`), named = (e) => [where(e), e.date].filter(Boolean).join(", ");
  function reset() { seq++; src = R = null; fix = new Map(); looked = new Set(); at = 0; open = form = false; sec.hidden = ask.hidden = body.hidden = res.hidden = true; ask.replaceChildren(); body.replaceChildren(); res.replaceChildren(); live.textContent = title.textContent = ""; }
  /** s: {kind: pdf | sheet, name, st, list() -> entries, pics: pages not read, empty, scanned} */
  function put(s) { const same = src?.name === s.name && src.kind === s.kind; src = s; name = s.name; if (!same) { open = form = false; at = 0; } sec.hidden = false; run(); }
  function run() {
    src.list = src.make().map((e) => { const x = fix.get(e.src); return x ? { ...e, ...(x.bal && { bal: x.bal.p, neg: x.bal.neg || x.bal.mark === "out", badBal: null }), ...(x.am && { am: [x.am] }) } : e; });
    R = check(src.list); own.after?.(R, src); if (at >= R.places.length) at = Math.max(0, R.places.length - 1); draw();
  }
  const typed = () => fix.size + (src.typed?.() || 0);

  /* ---------- The sentence ---------- */
  function draw() {
    const { places: P, cents, total, checked, un, breaks } = R, bad = P.filter((p) => p.type !== "unread").length, lost = P.length - bad, seen = P.filter((p) => looked.has(p.src)).length, pics = src.pics || [], n = typed(), few = P.length > 20 || (P.length > 4 && P.length * 3 > R.lines);
    const none = !R.lines, wild = !none && R.lines > 3 && R.fits < R.lines * 0.4, pic = pics.length ? ` ${pics.length > 4 ? `${pics.length} pages are pictures and were not read` : pics.length === 1 ? `Page ${pics[0]} is a picture and was not read` : `Pages ${listed(pics)} are pictures and were not read`}.` : "";
    const parts = breaks.length + 1, lostBal = src.list.filter((e) => e.badBal).length, base = checked === total ? `${lineN(total)} checked.` : `${COUNT(checked)} of ${lineN(total)} checked.`, all = (checked === total && !pics.length && !lostBal ? "All sums agree" : "The sums of these agree") + (parts > 1 ? `, in ${parts} parts that do not follow on from each other` : "");
    title.textContent = none ? "The balance could not be checked." + pic : wild ? `The balance could not be followed. Only ${COUNT(R.fits)} of ${lineN(R.lines)} agree with it.${pic}` : `${base} ${bad ? `${bad === 1 ? "1 place does" : `${bad} places do`} not agree.` : ""}${lost ? ` ${lost === 1 ? "1 place" : `${lost} places`} could not be read.` : ""}${!P.length ? (cents.length ? `${cents.length === 1 ? "1 is" : `${cents.length} are`} off by ${f(1)}, the others agree.` : all + (n ? `, with the ${n === 1 ? "number" : `${n} numbers`} you typed.` : ".")) : ""}${lostBal ? ` ${plural(lostBal, "balance")} could not be read.` : ""}${seen ? ` ${seen === P.length ? (seen === 1 ? "You looked at it." : `You looked at all ${seen}.`) : `You looked at ${seen}.`}` : ""}${pic}`.replace(/ +/g, " ");
    if (live.textContent !== title.textContent) live.textContent = title.textContent;
    const good = !none && !wild && !P.length && !cents.length && !pics.length && !lostBal && parts === 1, starts = un.filter((u) => u.why === "start"), ends = un.filter((u) => u.why === "end"), badBal = src.list.filter((e) => e.badBal), say = [];
    sec.classList.toggle("good", good); sec.classList.toggle("warn", !good); honest.hidden = none || wild || P.length > 0;
    if (none) say.push(src.list.some((e) => e.kind === "line" && e.bal != null) ? "There are too few balances to compare with." : sheet() ? "No balance was found in the column you chose." : "No balance was found after the lines. Some statements do not print one.");
    else {
      if (few || wild) say.push(sheet() ? "Perhaps another column was meant, or the rows are not in their order. Look at the columns first." : src.scanned ? `This was probably read badly. A sharper scan helps more than going through ${P.length} places.` : `This was probably read badly, or the lines are not in their order. Going through ${P.length} places may not help.`);
      if (R.back) say.push("The newest line is at the top, so the check goes from the bottom up.");
      if (starts.length) say.push(starts.length === 1 && !breaks.length ? `The first line in time has no balance before it, so its amount was not checked.` : `${lineN(starts.length)} at a start ${starts.length === 1 ? "has" : "have"} no balance before, so the amount was not checked.`);
      if (ends.length) say.push(`${lineN(ends.length)} ${ends.length === 1 ? "has" : "have"} no balance after ${ends.length === 1 ? "it" : "them"}, so the amount was not checked.`);
      for (const b of breaks.slice(0, 3)) say.push(`${where(b.e)}: the balance starts anew here. Before it was ${bal(b.was)}. That is right if another statement or account begins, otherwise lines may be missing.`); if (breaks.length > 3) say.push(`It starts anew at ${breaks.length - 3} more places.`);
      if (badBal.length) say.push(`${where(badBal[0])} says “${badBal[0].badBal}” as a balance${badBal.length > 1 ? `, and ${badBal.length - 1} more cannot be read` : ""}. Such a line was checked together with the next one.`);
      if (cents.length) say.push(`Off by ${f(1)}: ${listed(cents.slice(0, 5).map((s) => where(s.e).toLowerCase()))}${cents.length > 5 ? ` and ${cents.length - 5} more` : ""}. This comes from rounding, often in converted money.`);
      if (n && P.length) say.push(`You typed ${plural(n, "number")}. The check uses ${n === 1 ? "it" : "them"}.`);
    }
    if (src.hidden) say.push(`${plural(src.hidden, "row")} of the sheet ${src.hidden === 1 ? "is" : "are"} hidden and ${src.hidden === 1 ? "was" : "were"} not read. Show all rows in the sheet and save it again.`); facts.replaceChildren(...say.flatMap((t, i) => (i ? [el("br"), t] : [t]))); facts.hidden = !say.length;
    if (!P.length) open = false;
    acts.replaceChildren(...[P.length > 0 && !open && button(P.length === 1 ? "Show it" : "Show the first", () => { open = true; at = 0; place(true); draw(); body.querySelector("h3")?.focus(); }, few || wild ? ".ghost" : ""), n > 0 && button(n === 1 ? "Take back the number I typed" : "Take back the numbers I typed", back), sheet() && button("Change the columns", () => { src.again(); }), !none && (sheet() || P.length > 0 || cents.length > 0) && button("Make Excel of all lines", save)].filter(Boolean)); acts.hidden = !acts.children.length; body.hidden = !open; if (open) place();
  }
  function back() { const l = src.list, was = new Map(fix), t = src.typed?.() ? src.keep() : null; fix = new Map(); src.clear?.(); run(); title.focus(); toast("The numbers are as they were read.", { label: "Undo", run: () => { if (src?.list == null || !l) return; fix = was; t?.(); run(); } }); }

  /* ---------- One place ---------- */
  const way = (d) => (d * R.k > 0 ? "money in" : "money out");
  function hints(p) {
    const { s } = p, o = [], e = Math.abs(s.err || 0), dir = s.err && way(s.err), line = (sheet() ? "row" : "line");
    if (p.type === "unread") { const u = s.g.filter((x) => x.am.some((a) => a.bad)), raw = u.map((x) => `“${x.am.find((a) => a.bad).raw}”`); o.push(`${listed(raw)} could not be read as an amount.`); if (s.g.length === 1 && s.g[0].am.length === 1 && s.d) o.push(`If it was ${f(Math.abs(s.d))}, ${way(s.d)}, it agrees.`); }
    else if (p.type === "bal") o.push(`It agrees again with the next ${line}, so the balance here is misread or wrong, not the amount.`, `If the balance was ${bal(p.should)}, both agree.`);
    else if (p.type === "jump") o.push(s.g.length ? `This ${line} has a new balance but no amount. It would be ${f(Math.abs(s.d))}, ${way(s.d)}.` : `The balance changes here, but no payment stands between. ${s.e.kind === "close" ? "The last lines" : "A page or some lines"} may be missing, or a number was misread.`);
    else if (p.type === "twice") o.push(`This ${line} may be there twice: the amount and the balance are those of the ${line} before. Without it, all agrees.`);
    else if (p.type === "flip") o.push(`If it was ${way(s.d)}, it agrees.`);
    else {
      const gap = !sheet() && [...(src.pics || [])].filter((x) => x > s.prev.e.page && x < s.e.page); if (gap?.length) return [`${gap.length === 1 ? `Page ${gap[0]} stands` : `Pages ${listed(gap)} stand`} between the two balances and ${gap.length === 1 ? "was" : "were"} not read, because ${gap.length === 1 ? "it is a picture" : "they are pictures"}. Press “Read the words” at the top first.`];
      const miss = `A ${line} may be missing just before this one: ${f(e)}, ${dir}.${s.prev.e.page !== s.e.page ? " If several lines or a page are missing, it is their sum." : ""}`, amt = p.alt != null && `If the amount was ${f(p.alt)}, it agrees.`;
      o.push(...(p.slip ? [amt, "Otherwise: " + miss] : [miss, amt && `Or: ${amt[0].toLowerCase()}${amt.slice(1)}`]).filter(Boolean));
      if (p.last) o.push(`No balance comes after it to compare. The balance may be the wrong number too: ${bal(s.v - s.err)} would agree.`); else o.push(`The ${line} after it fits again, so only this place is off.`); if (p.first && !p.last) o.push(`The balance before it may be wrong too: ${bal(s.prev.v + s.err)} would agree.`);
    }
    return o;
  }
  function sumOf(p) {
    const { s } = p, row = (a, b, c = "") => el("div" + c, {}, el("dt", {}, a), el("dd", {}, b)), o = [row("Before", bal(s.prev.v))];
    if (p.type === "unread") { for (const e of s.g) for (const a of e.am) o.push(row(a.bad ? "the amount" : a.dir ? (a.dir === "in") === R.k > 0 ? "plus" : "minus" : "plus or minus", a.bad ? a.raw : f(a.p))); return [...o, row(`the ${it()} says`, bal(s.v), ".bal-end")]; }
    const parts = s.g.flatMap((e) => (e.am.length === 1 ? [[e, e.am[0]]] : e.am.map((a) => [e, a]))); let sum = 0; const single = parts.length === 1 && s.g.length === 1;
    if (parts.every(([, a]) => a.dir) && !single) { for (const [, a] of parts) sum += signed(a, R.k)[0]; }
    if (single) o.push(row(s.s < 0 ? "minus" : "plus", f(Math.abs(s.s)))); else if (parts.length && sum === s.s && parts.length < 9) for (const [, a] of parts) { const v = signed(a, R.k)[0]; o.push(row(v < 0 ? "minus" : "plus", f(Math.abs(v)))); } else if (parts.length) o.push(row(`${lineN(s.g.length)} together, ${s.s < 0 ? "minus" : "plus"}`, f(Math.abs(s.s))));
    const err = s.err, less = err < 0; return [...o, row("should be", bal(s.v - err), ".bal-end"), row(`the ${it()} says`, bal(s.v), ".bal-no"), el("p", {}, `${f(Math.abs(err))} ${less ? "less" : "more"}`)];
  }
  const pic = el("div.bal-pic"); let shown = null;
  function place(jump) {
    const P = R.places, p = P[at]; if (!p) { body.replaceChildren(); return; } if (jump) form = false; const { s } = p, e = s.g[s.g.length - 1] || s.e, had = body.contains(document.activeElement);
    const go = (i) => { at = i; place(true); body.querySelector("h3").focus({ preventScroll: true }); body.scrollIntoView({ block: "start" }); }, wide = P.length > 1 && P.length < 41;
    const h = el("h3", { tabindex: "-1" }, `${P.length > 1 ? `Place ${at + 1} of ${P.length}: ` : ""}${named(s.e)}`), text = el("p.bal-desc", { dir: "auto" }, (s.g.length ? e.desc : s.e.desc) || "");
    const box = el("div.bal-one", {}, h, text, s.g.length > 1 && el("p.small", {}, `${lineN(s.g.length)} stand between two balances, so they are checked together.`), el("dl.bal-sum", {}, sumOf(p)), el("ul.bal-may", {}, hints(p).map((t) => el("li", {}, t))), looked.has(p.src) && el("p.bal-seen", {}, sheet() ? "You looked at it." : "Looked at. You said it is so on the page.")), ans = el("div.bal-ans", {}, form ? editor(p) : el("p.acts", {}, button(sheet() ? "Try another number" : "The page says something else", () => { form = true; place(); (body.querySelector("#bal-i1") || body.querySelector("form input")).focus(); }), looked.has(p.src) ? button("Not looked at yet", () => { looked.delete(p.src); draw(); }) : button(sheet() ? "I have looked at it" : "It is so on the page", () => { looked.add(p.src); draw(); }), !sheet() && button("Show the whole page", () => own.whole(p)))), nav = P.length > 1 && el("p.acts.bal-nav", {}, button("Previous place", () => go(at - 1), ".ghost", { disabled: at < 1 }), button("Next place", () => go(at + 1), "", { disabled: at === P.length - 1 }));
    const l = wide && el("ol.bal-list", { "aria-label": "All places" }, P.map((q, i) => el("li", {}, el("button", { type: "button", "aria-current": String(i === at), onclick: () => go(i) }, el("b", {}, named(q.s.e)), el("span", {}, q.type === "unread" ? "not read" : `${f(Math.abs(q.s.err))} ${q.s.err < 0 ? "less" : "more"}${looked.has(q.src) ? ", looked at" : ""}`)))));
    const focus = had && [...body.querySelectorAll("button")].indexOf(document.activeElement); body.replaceChildren(...[l, box, !sheet() && pic, ans, nav].filter(Boolean)); body.classList.toggle("flat", sheet()); if (had && !body.contains(document.activeElement) && !form) (focus >= 0 && [...body.querySelectorAll("button")][focus] || h).focus({ preventScroll: true });
    if (!sheet() && shown !== p) { shown = p; paint(p); }
  }
  /** The numbers as they stand on the page. Only those that were changed are taken. */
  function editor(p) {
    const { s } = p, fs = [], bad = el("p.bad", { role: "alert", hidden: true }), add = (label, value, set, zero) => { const i = el("input", { type: "text", inputmode: "text", autocomplete: "off", id: "bal-i" + fs.length, value }); fs.push({ i, was: value, set, zero }); return el("div", {}, el("label", { for: i.id }, label), i); };
    const setBal = (e) => (n) => fix.set(e.src, { ...fix.get(e.src), bal: n }), many = s.g.length > 1, rows = [add("Balance before", bal(s.prev.v), setBal(s.prev.e), true)]; let dir = null, dirs = null;
    for (const e of s.g.slice(0, 8)) { const a = e.am.length === 1 ? e.am[0] : null; rows.push(add(many ? `Amount, ${e.desc.slice(0, 30) || where(e)}` : "Amount", a && !a.bad ? f(a.p) : "", (n) => { const d = (!many && dir) || a?.dir || null; if (sheet()) fix.set(e.src, { ...fix.get(e.src), am: { p: n.p, dir: d, free: a?.free } }); else own.amount(e, n.p, d); })); }
    if (s.g.length === 1) { const a = s.g[0].am[0], d0 = a?.dir || (s.s ? (s.s * R.k > 0 ? "in" : "out") : s.d * R.k > 0 ? "in" : "out"); dirs = choice("Money in or out", [["in", "Money in"], ["out", "Money out"]], d0, (v) => (dir = v)); rows.push(dirs.box); }
    rows.push(add("Balance on this line", bal(s.v), setBal(s.e), true));
    return el("form.bal-form", { onsubmit: (ev) => {
      ev.preventDefault(); const todo = []; for (const x of fs) { const t = x.i.value.trim(), turn = dir && !x.zero; if (t === x.was && !(turn && t)) continue; if (!t && !x.was) continue; const n = num(t, st()); if (!n || n.bad || (!x.zero && (!n.p || n.neg || n.mark))) { bad.textContent = `Type the number as it stands on the ${it()}, such as ${f(125050)}.`; bad.hidden = false; return x.i.focus(); } todo.push([x, n]); }
      if (!todo.length) { bad.textContent = "No number was changed."; bad.hidden = false; return fs[0].i.focus(); }
      const was = new Map(fix), undo = src.keep?.(), before = R.places.length; for (const [x, n] of todo) x.set(n); form = false; looked.delete(p.src); const me = seq; run(); (open ? body.querySelector("h3") : title).focus({ preventScroll: true }); if (!open) sec.scrollIntoView({ block: "start" }); toast(R.places.length < before ? "Checked again. This place agrees now." : "Checked again with your number.", { label: "Undo", run: () => { if (me !== seq) return; fix = was; undo?.(); run(); } });
    }, onkeydown: (ev) => { if (ev.key === "Escape") { form = false; place(); } } }, el("p", {}, sheet() ? "Type the number you think is right. The sheet itself is not changed." : "Type the numbers as they stand on the page. The file itself is not changed."), rows, bad, el("p.acts", {}, el("button.btn", { type: "submit" }, "Check again"), button("Leave it", () => { form = false; place(); body.querySelector("h3").focus(); }, ".ghost")));
  }
  /** The piece of the page, with a frame round each number of the sum. */
  async function paint(p) {
    const me = p, { s } = p, marks = [s.prev.e.bn, ...s.g.flatMap((e) => (e.am.length ? e.nums : [])), s.e.bn, ...(p.type === "bal" ? [p.next.e.bn, ...p.next.g.flatMap((e) => e.nums)] : [])].filter((m) => m?.l), by = new Map(); for (const m of marks) { const l = by.get(m.l.page) || by.set(m.l.page, []).get(m.l.page); if (!l.includes(m)) l.push(m); }
    pic.replaceChildren(el("p.small", {}, "Drawing the page…")); const got = [];
    try {
      for (const [no, ms] of by) {
        const { pg, w, turn } = await own.page(no), z = Math.max(...ms.map((m) => m.l.size)), y1 = Math.max(0, Math.min(...ms.map((m) => m.l.y)) - z * 3.2), y2 = Math.max(...ms.map((m) => m.l.y)) + z * 2.4, need = pic.clientWidth || 320, x2 = Math.min(w, Math.max(...ms.map((m) => m.x2)) + 14), x0 = Math.min(...ms.map((m) => m.x)) - 14, x1 = Math.max(0, Math.min(x0, x2 - need / 2.2)), k = Math.min(2.2, (need - 2) / (x2 - x1)), dpr = Math.min(2, devicePixelRatio || 1), c = await render(pg, { scale: k * dpr, max: 14e6, rotation: turn }); if (shown !== me) return; const q = c.scale, cut = el("canvas", { role: "img", "aria-label": `Piece of page ${no} with ${plural(ms.length, "number")} in a frame` }), g = cut.getContext("2d"); cut.width = (x2 - x1) * q; cut.height = Math.min(c.height - y1 * q, (y2 - y1) * q); cut.style.width = (x2 - x1) * k + "px";
        g.drawImage(c, -x1 * q, -y1 * q); c.width = c.height = 0; g.lineWidth = 2 * dpr; for (const m of ms) { g.strokeStyle = m === s.e.bn ? "#C01F33" : "#2546E8"; g.strokeRect((m.x - x1 - 2.5) * q, (m.l.y - y1 - m.l.size * 0.95) * q, (m.x2 - m.x + 5) * q, m.l.size * 1.3 * q); } got.push(el("figure", {}, cut, el("figcaption", {}, `Page ${no}`)));
      }
      pic.replaceChildren(...got, got.length ? el("p.small", {}, "The red frame is the balance in question.") : "");
    } catch (e) { console.warn(e); if (shown === me) pic.replaceChildren(el("p.small", {}, "The piece of the page could not be shown.")); }
  }

  /* ---------- Saving, with the places in yellow ---------- */
  async function save() {
    const me = seq, { xlsxOf } = await import("./office-out.js"), bad = new Map(), dirs = new Map(); for (const p of R.places) bad.set(p.src, `${p.type === "unread" ? "" : `Should be ${bal(p.s.v - p.s.err)}. `}${hints(p)[0]}${looked.has(p.src) ? (sheet() ? " Looked at." : " Looked at: it is so on the page.") : ""}`); for (const s of R.cents) bad.set(s.e.src, `Off by ${f(1)}, rounding`); for (const s of R.steps) if (s.g.length === 1) dirs.set(s.g[0].src, (s.ok ? s.d : s.s || s.d) * R.k > 0 ? "in" : "out");
    const why = new Map([...R.un.map((u) => [u.e.src, "Not checked"]), ...[...R.places.map((p) => p.s), ...R.cents].flatMap((s) => s.g.filter((e) => e.src !== s.e.src).map((e) => [e.src, "Checked together with the next balance, which does not agree"]))]), T = (t, x = {}) => ({ t: String(t ?? ""), table: true, text: true, ...x }), N = (p, x) => (p == null ? null : { t: f(p), table: true, align: "right", val: { v: p / 100, fmt: st().whole ? "#,##0" : "#,##0.00" }, ...x });
    const rows = [[sheet() ? "Row" : "Page", "Date", "Description", "Money in", "Money out", "Balance", "Check"].map((t) => T(t, { bold: true }))];
    for (const e of src.list) { const x = bad.has(e.src) ? { mark: true } : {}, sum = (d) => { const l = e.am.filter((a) => !a.bad && (a.dir || dirs.get(e.src)) === d); return l.length ? l.reduce((a, b) => a + b.p, 0) : null; }, odd = e.am.filter((a) => a.bad || !(a.dir || dirs.get(e.src))).map((a) => (a.bad ? `“${a.raw}” not read` : `${f(a.p)}, in or out not clear`)); rows.push([T(sheet() ? e.row : e.page, x), T(e.date, x), T(e.desc, x), N(sum("in"), x) || (x.mark ? T(" ", x) : null), N(sum("out"), x) || (x.mark ? T(" ", x) : null), e.bal == null ? T(e.badBal || " ", x) : N(R.marked && e.neg ? -e.bal : e.bal, x), T([bad.get(e.src), why.get(e.src), ...odd].filter(Boolean).join(". ") || (e.count ? "Agrees" : ""), x)]); }
    rows.push([], [null, null, T(title.textContent)], [null, null, T(honest.textContent.replace("This means", "“Agrees” means"))]); try { const b = await xlsxOf([{ name: "Balance check", rows }]); if (me !== seq) return; results(res, [out(stem(name) + "-balance.xlsx", b)], { note: `${title.textContent}${bad.size ? (bad.size === 1 ? " Its row is yellow." : " Those rows are yellow.") : ""}` }); } catch (e) { console.warn(e); toast("The Excel file could not be made."); }
  }

  /* ---------- A sheet: which columns ---------- */
  async function openSheet(file, m) {
    reset(); const me = seq, all = await openRows(file); if (me !== seq) return null; let T, pick;
    const load = (i) => { T = table(all[i]); pick = guess(T); }, tried = all.map((s, i) => { load(i); return pick ? pick.fits : -1; }); let now = tried.indexOf(Math.max(...tried)); load(now);
    if (!pick && T.money.length < 2) throw new UserError("No amounts with a balance were found in this sheet. It needs a column with the amounts and a column with the balance.");
    pick ||= { in: T.money[0].i, out: T.money[0].i, bal: T.money[T.money.length - 1].i, signs: false };
    const label = (i) => `${letter(i)}${T.title(i) ? `: ${T.title(i)}` : ""}`;
    function question() {
      const cols = T.cols.filter((c) => c.n > 0 || T.money.includes(c)).map((c) => c.i).sort((a, b) => a - b), one = pick.in === pick.out, sel = (k, text, extra) => { const s = el("select", { id: "bal-c" + k, onchange: () => { const v = s.value; if (k === "out" && v === "same") pick.out = pick.in; else { const same = pick.in === pick.out; pick[k] = +v; if (k === "in" && same) pick.out = +v; } pick.signs = T.sh.rows.some((r) => r.cells[pick.in]?.n?.neg); question(); ask.querySelector("#bal-c" + k).focus(); } }, k === "out" && el("option", { value: "same", selected: one }, "The same column"), cols.filter((c) => !(k === "out" && c === pick.in)).map((c) => el("option", { value: String(c), selected: pick[k] === c && !(k === "out" && one) }, label(c)))); return el("div", {}, el("label", { for: s.id }, text), s); };
      const five = T.sh.rows.filter((r) => r !== T.head && (r.cells[pick.bal]?.n || r.cells[pick.in]?.n || r.cells[pick.out]?.n)).slice(0, 5), cell = (r, i) => el("td", {}, r.cells[i]?.t || ""), clash = pick.bal === pick.in || pick.bal === pick.out;
      ask.replaceChildren(...[el("h2", {}, "Is this right?"), el("p", {}, "These columns were found. Change them if they are not the right ones."), all.length > 1 ? el("div.bal-cols", {}, el("div", {}, el("label", { for: "bal-sh" }, "Sheet"), (() => { const s = el("select", { id: "bal-sh", onchange: () => { now = +s.value; load(now); pick ||= { in: T.cols[0]?.i ?? 0, out: T.cols[0]?.i ?? 0, bal: T.cols[T.cols.length - 1]?.i ?? 0 }; question(); ask.querySelector("#bal-sh").focus(); } }, all.map((q, i) => el("option", { value: String(i), selected: i === now }, q.name))); return s; })())) : "", el("div.bal-cols", {}, sel("in", "Money in"), sel("out", "Money out"), sel("bal", "Balance")),
        el("div.bal-first", { tabindex: "0", role: "region", "aria-label": "The first lines" }, el("table", {}, el("caption", {}, "The first lines"), el("thead", {}, el("tr", {}, ["Row", ...(one ? ["In or out"] : ["In", "Out"]), "Balance"].map((t) => el("th", { scope: "col" }, t)))), el("tbody", {}, five.map((r) => el("tr", {}, el("td", {}, String(r.no)), cell(r, pick.in), !one && cell(r, pick.out), cell(r, pick.bal)))))), clash && el("p.bad", { role: "alert" }, "The balance needs a column of its own."), el("p.acts", {}, button("Yes, check it", () => { ask.hidden = true; const P = { ...pick }, X = T; fix = new Map(); looked = new Set(); at = 0; open = false; put({ kind: "sheet", name: file.name, st: X.st, hidden: all[now].hidden, make: () => entries(X, P), again: () => question() }); title.focus({ preventScroll: true }); sec.scrollIntoView({ block: "start" }); }, "", { disabled: clash }))].filter(Boolean));
      ask.hidden = false; sec.hidden = false; body.hidden = acts.hidden = honest.hidden = facts.hidden = res.hidden = true; title.textContent = ""; sec.classList.remove("good", "warn");
    }
    question(); return [file.name, size(file.size), plural(all[now].rows.length, "row")].join(" · ");
  }
  /** After pages were read again, what was typed and looked at goes over to the same lines. */
  const carry = (l) => { const f0 = fix, l0 = looked; fix = new Map(); looked = new Set(); for (const [a, b] of l) { if (f0.has(a)) fix.set(b, f0.get(a)); if (l0.has(a)) looked.add(b); } };
  return { box: sec, res, reset, put, openSheet, carry, again: () => { if (src) run(); }, get on() { return !!src; } };
}
