// "Number check after reading", inside PDF to Excel: marks numbers in the tables that look misread, shows each beside its place on the page,
// and puts what the person says into the Excel file. Nothing is changed without a tap. Numbers nobody looked at stay yellow in the file.
import { el, openJs, render, plural, uid } from "./core.js";
import { toast, dialog } from "./ui.js";
import { colName, numberOf, xlsxOf } from "./office-out.js";
import { button, clamp, closeUp, ring } from "./doubt.js";

const MANY = 50, SHOWN = 60;

/* ---------- Reading one number, in either way of writing ---------- */
const CODES = new Set(typeof Intl.supportedValuesOf === "function" ? Intl.supportedValuesOf("currency") : ["USD", "EUR", "GBP", "INR", "CHF", "JPY", "CNY", "AUD", "CAD"]), SIGN = "\\p{L}{0,3}\\p{Sc}\\p{L}?|Rs\\.?|kr\\.?|zł|Kč|Ft|руб\\.?";
const FRONT = new RegExp(`^(?:${SIGN})(?=[\\s(\\-−–+.\\d]|[OoIlSB][\\d.,])\\s*`, "iu"), BACK = new RegExp(`(?<=[\\d.,)OoIl|SBZ\\s])(?:${SIGN})$`, "iu");
/** "(€ 1.234,50)" -> {body: "1.234,50", neg, pct, cur, front: the sign stands before the number}. */
function parts(t) {
  let s = t.replace(/[\u00a0\u2007-\u200a\u202f]/g, " ").replace(/[\u200b-\u200f\ufeff]/g, "").trim(), neg = false, pct = false, cur = "", front = false, was, m; const o = s;
  do {
    was = s; if (/^\(.*\)$/.test(s)) { neg = true; s = s.slice(1, -1).trim(); } if (/^[-−–+]/.test(s)) { neg ||= s[0] !== "+"; s = s.slice(1).trim(); } if (/\d\s?[-−]$/.test(s)) { neg = true; s = s.slice(0, -1).trim(); }
    if (/%$/.test(s)) { pct = true; s = s.slice(0, -1).trim(); } s = s.replace(/(?<=\d)\/-$/, "").replace(/(?<=\d)\s*(cr|dr)\.?$/i, "");
    if (!cur && (m = FRONT.exec(s))) { cur = m[0].trim(); front = true; s = s.slice(m[0].length); } else if (!cur && (m = BACK.exec(s))) { cur = m[0]; s = s.slice(0, -m[0].length).trim(); }
    else if (!cur && (m = /^([A-Z]{3})(?=[\s\d(\-−])\s*/.exec(s)) && CODES.has(m[1])) { cur = m[1]; front = true; s = s.slice(m[0].length); } else if (!cur && (m = /\s*([A-Z]{3})$/.exec(s)) && CODES.has(m[1])) { cur = m[1]; s = s.slice(0, m.index); }
  } while (s !== was && s);
  return { body: s, neg, pct, cur, front, all: o };
}
const SPACED = /^\d{1,3}(?:[ '’]\d{3})+(?:[.,]\d+)?$/, mark = (c) => (c === "." ? "dot" : "comma");
/** st: {dec: "." or ",", sp: thousands are set apart by a gap} -> {n: all digits, d: digits after the mark, ...parts}, {bad: why} when it is written oddly, null when it is no number. */
function parse(t, st) {
  const p = parts(t); let s = p.body; if (!/\d/.test(s) || !/^[\d.,'’ ]+$/.test(s)) return null;
  if (SPACED.test(s) && (st.sp || /[.,]\d+$/.test(s))) s = s.replace(/[ '’]/g, "");
  else if (/['’ ]/.test(s)) return { bad: "There is a gap in it." };
  const D = st.dec, G = D === "." ? "," : ".", odd = { bad: `The ${mark(D)} and the ${mark(G)} are in an odd place.` };
  if (/[.,]{2}/.test(s)) return { bad: /\.\./.test(s) ? "There are two dots in it." : /,,/.test(s) ? "There are two commas in it." : "A dot and a comma stand side by side." };
  const a = s.split(D); if (a.length > 2) return { bad: `There ${a.length === 3 ? "are two" : `are ${a.length - 1}`} ${D === "." ? "dots" : "commas"} in it.` };
  const [int, frac = ""] = a; if (frac.includes(G)) return odd; if (/[.,]$/.test(s)) return { bad: `It ends in a ${mark(s.at(-1))}.` };
  if (int.includes(G)) { const g = int.split(G), n = g.slice(1).map((x) => x.length); if (!g[0] || g[0].length > 3 || !(n.every((x) => x === 3) || (D === "." && g[0].length < 3 && n.pop() === 3 && n.every((x) => x === 2)))) return { bad: `The ${mark(G)} is in an odd place.` }; }
  const i = int.replace(/[.,]/g, ""); return { ...p, i, f: frac, n: BigInt(i + frac || 0) * (p.neg ? -1n : 1n), d: frac.length, wide: /^\d\d?,\d\d,/.test(int) };
}
/** The number for Excel, where numberOf() alone would not read it, or would read it the other way. */
function valueOf(t, st) {
  const p = parse(t, st); if (st.dec === "." && numberOf(t)) return null; if (!p || p.bad || /(cr|dr)\.?$/i.test(t)) return undefined;
  const i = p.i.length > 3 && p.body !== p.i + (p.f && st.dec + p.f) ? p.i.replace(/\B(?=(\d{3})+$)/g, ",") : p.i, v = numberOf((p.neg ? "-" : "") + (i || "0") + (p.f && "." + p.f) + (p.pct ? "%" : "")); if (!v) return undefined;
  return p.cur ? { v: v.v, fmt: p.front ? `"${p.cur} "${v.fmt || "0"}` : `${v.fmt || "0"}" ${p.cur}"` } : v;
}
/** A sum as people here write numbers. */
function say(n, d, st, wide) { const s = String(n < 0n ? -n : n).padStart(d + 1, "0"), i = s.slice(0, s.length - d); return (n < 0n ? "-" : "") + i.replace(wide ? /\B(?=(\d\d)*\d{3}$)/g : /\B(?=(\d{3})+$)/g, st.gap || (st.dec === "." ? "," : ".")) + (d ? st.dec + s.slice(-d) : ""); }

const MONTH = "jan feb mar apr may jun jul aug sep oct nov dec".split(" ");
/** A date -> {ok: this day exists, a, b: its first and second number}, null when it is none. order: "dm" or "md" when the column shows it. */
function dateOf(t, order) {
  let m; const last = (y, mo) => (mo === 2 && y > 2400 ? 29 : new Date(Date.UTC(y < 100 ? 2000 + y : y, mo, 0)).getUTCDate()), good = (y, mo, d) => mo > 0 && mo < 13 && d > 0 && d <= last(y, mo); t = t.trim();
  if ((m = /^(\d{4})([-/.])(\d{1,2})\2(\d{1,2})$/.exec(t))) return { ok: good(+m[1], +m[3], +m[4]) };
  if ((m = /^(\d{1,2})([-/.])(\d{1,2})\2(\d{4}|\d{2})$/.exec(t))) { const [a, b, y] = [+m[1], +m[3], +m[4]]; const ok = (order !== "md" && good(y, b, a)) || (order !== "dm" && good(y, a, b)); return !ok && m[2] === "." && m[4].length === 2 ? null : { ok, a, b }; } // 4.50.00 is no day, but a number with two dots
  if ((m = /^(\d{1,2})[-/. ]+([a-z]{3})[a-z]*\.?[-/., ]+(\d{4}|\d{2})$/i.exec(t)) && MONTH.includes(m[2].toLowerCase())) return { ok: good(+m[3], MONTH.indexOf(m[2].toLowerCase()) + 1, +m[1]) };
  if ((m = /^([a-z]{3})[a-z]*\.?\s+(\d{1,2}),?\s+(\d{4})$/i.exec(t)) && MONTH.includes(m[1].toLowerCase())) return { ok: good(+m[3], MONTH.indexOf(m[1].toLowerCase()) + 1, +m[2]) };
  return null;
}

/* ---------- Letters among digits ---------- */
const LIKE = { O: "0", o: "0", l: "1", I: "1", "|": "1", S: "5", B: "8", Z: "2" }, HASL = /[OolI|SBZ]/;
/** "₹ 4,5O0.00" -> {fix: "₹ 4,500.00", l: "O"}, null when other letters are in it: then it is a code. */
function lettered(t) {
  const { body, all } = parts(t), b = /^[\dOolI|SBZ.,'’/ -]+$/.test(body) && HASL.test(body) && (/\d/.test(body) || /[.,][OolI|SBZ]{2}$/.test(body)) ? body : null; if (!b) return null;
  const at = all.lastIndexOf(b), l = [...new Set(b.match(/[OolI|SBZ]/g))]; return { fix: all.slice(0, at) + b.replace(/[OolI|SBZ]/g, (c) => LIKE[c]) + all.slice(at + b.length), l };
}
const named = (l) => (l === "|" ? "an upright line" : l === "l" ? "a small letter L" : `a letter ${l.toUpperCase()}`);

/* ---------- Which way are numbers written ---------- */
/** Looks at every number of every table. sure: the page shows it. ex: a number that can be read both ways. */
function styleOf(cells) {
  const votes = { ".": 0, ",": 0 }, both = [], ints = []; let sp = 0, big = 0, gap = " ", any = false;
  for (const c of cells) {
    if (dateOf(c.s)) continue; const s = parts(c.s).body; if (!/^[\d.,'’ ]+$/.test(s) || !/\d/.test(s)) continue; let m; if (/[.,]/.test(s)) any = true;
    if (/^\d{1,3}[.,](\d{2,3}[.,])+\d+$/.test(s)) big++;
    if (SPACED.test(s)) { if ((m = /[.,]/.exec(s))) { sp++; gap = /[ '’]/.exec(s)[0]; any = true; votes[m[0]]++; } continue; }
    if (/^\d+$/.test(s)) { if (c.row && !/^(19|20)\d\d$/.test(s)) ints.push(c); } else if ((m = /^\d{1,3}(?:([.,])\d{2,3})+([.,])\d+$/.exec(s)) && m[1] !== m[2]) votes[m[2]]++;
    else if (/^\d{1,3}(,\d{2,3})+,\d{3}$/.test(s)) votes["."]++; else if (/^\d{1,3}(\.\d{3}){2,}$/.test(s)) votes[","]++;
    else if ((m = /^\d*([.,])(\d+)$/.exec(s))) { if (m[2].length !== 3 || !/^[1-9]\d{0,2}[.,]/.test(s)) votes[m[1]]++; else both.push([m[1], c, s]); }
  }
  // 1.234 beside a plain 856, and no plain 2000: the mark parts the thousands. Beside a plain 2000 it does not.
  if (!votes["."] && !votes[","] && both.length) { const near = ints.map((i) => parts(i.s).body).filter((s, k) => both.some((b) => b[1].table === ints[k].table && b[1].col === ints[k].col) && s.length > 1), long = near.filter((s) => s.length > 3).length, [k] = both[0]; if (near.length && (!long || long === near.length) && both.every((b) => b[0] === k)) votes[long ? k : k === "." ? "," : "."] = 1; }
  const p = votes["."], c = votes[","], sure = Math.max(p, c) >= 3 * Math.min(p, c) && p !== c; return { dec: c > p ? "," : ".", sp: sp > 0, gap: sp > big ? gap : "", sure: sure || !both.length, any, ex: both[0]?.[2] };
}

/* ---------- What is marked ---------- */
const TOTAL = /^\W*(grand |sub-?\s?|net |zwischen|gesamt-?|sous-?\s?)?(totals?|totaux|totale|totaal|sum|summe|summa|somme|suma|soma|razem|toplam|итого|всего|jumlah|betrag|合計|合计|总计|小計|小计|총계|합계|المجموع|الإجمالي|مجموع|סה"כ|कुल|योग|जोड़|जोड़|মোট|एकूण)(?![a-z])/iu, NOSUM = /%|\b(rate|price|unit|balance|average|avg|no|code|year|saldo|solde|preis|prix|precio|prezzo|preço)\b/i;
const labelled = (row, c) => row.some((x) => x && x !== c && x.s && x.s.length < 40 && x.s.trim().split(/\s+/).length < 5 && TOTAL.test(x.s));
/** Marks the cells of one table. A cell is {s, was, c: cell of the page, table, row, col, page, why: [], fix}. */
function look(T, st) {
  for (const c of T.all) { c.why = []; c.fix = null; }
  for (let k = 0; k < T.wide; k++) {
    const l = T.rows.slice(T.head ? 1 : 0).map((r) => r[k]).filter((c) => c?.s && !(c.c.cs > 1)); if (!l.length) continue;
    for (const c of l) { c.L = lettered(c.s); c.D = dateOf(c.s); c.P = !c.D && parse(c.s, st); }
    const good = l.filter((c) => c.P && !c.P.bad), dates = l.filter((c) => c.D), days = dates.filter((c) => c.D.ok), odd = l.filter((c) => c.P?.bad), let_ = l.filter((c) => c.L), first = days.some((c) => c.D.a > 12), second = days.some((c) => c.D.b > 12), order = first === second ? "" : first ? "dm" : "md";
    const nums = (good.length + odd.length + let_.length) * 2 >= l.length, dated = (dates.length + let_.length) * 2 >= l.length && days.length;
    for (const c of let_) { const p = parse(c.L.fix, st), d = dateOf(c.L.fix, order); if ((nums && good.length && (p || d) && (good.length >= let_.length || (p && !p.bad && /[.,]\d{2,3}$/.test(p.body)))) || (dated && d)) { c.why.push(`There is ${c.L.l.map(named).join(" and ")} in it.`); c.fix = c.L.fix; } }
    if (dated && days.length >= dates.length - days.length) for (const c of dates) if (!dateOf(c.s, order).ok) c.why.push("This date does not exist.");
    // Almost only numbers here: a cell with other letters in it was perhaps a number too.
    if (good.length > 2 && good.length >= l.length * 0.75) for (const c of l) if (!c.P && !c.D && !c.L && c.s === c.was) { const x = c.s.match(/\p{L}/gu) || []; if (/\d/.test(c.s) ? x.length < 3 : c.unsure) c.why.push(x.length && /\d/.test(c.s) ? `There is ${x.map((q) => `a letter ${q.toUpperCase()}`).join(" and ")} in it.` : /\d/.test(c.s) ? "There is an odd sign in it." : "The others in this column are numbers."); }
    if (nums && good.length >= odd.length) for (const c of odd) c.why.push(c.P.bad);
    const n = good.filter((c) => !c.P.pct && c.P.n), by = {}; for (const c of n) (by[c.P.d] ||= []).push(c); const [most, ml] = Object.entries(by).sort((a, b) => b[1].length - a[1].length)[0] || [];
    if (nums && n.length > 3 && ml.length >= n.length * 0.75) for (const c of n) if (c.P.d !== +most) c.why.push(`${c.P.d ? `It has ${plural(c.P.d, "digit")} after the ${mark(st.dec)}.` : `It has no decimals.`} The others in this column have ${+most || "none"}.`);
  }
  for (const c of T.all) if (c.s === c.was && c.conf < 87 && /\d/.test(c.s) && !c.why.length && (c.P || c.D)) c.why.push("The computer was not sure of this one.");
  sums(T, st);
}
function sums(T, st) {
  for (let k = 0; k < T.wide; k++) {
    if (NOSUM.test(T.head ? T.rows[0][k]?.s || "" : "")) continue; let since = [], all = [], totals = [], prev = null;
    for (const r of T.rows.slice(T.head ? 1 : 0)) {
      const c = r[k]; if (!c?.s || c.c.cs > 1) continue; const p = parse(c.fix || c.s, st), sum = (l) => l.reduce((a, x) => a + up(x.p), 0n); if (!p) continue; if (p.pct) { since = null; break; }
      if (p.bad) break; const q = { c, p }; if (!labelled(r, c)) { since.push(q); all.push(q); continue; }
      const d = Math.max(p.d, ...all.map((x) => x.p.d)); function up(x) { return x.n * 10n ** BigInt(d - x.d); }
      const v = up(p), base = since.length > 1 || !prev ? since : [prev, ...since], tries = [since, all, totals, prev && [prev, ...since]].filter((x) => x?.length), abs = (x) => (x < 0n ? -x : x);
      const fits = tries.some((l) => { const s = sum(l); return s === v || abs(s) === abs(v) || (l.length > 1 && l.some((x) => s - 2n * up(x.p) === v)); }) || (since.length && up(since.at(-1).p) === v), round = p.d === 0 && d > 0 && abs(sum(base) - v) < 10n ** BigInt(d);
      if (!fits && !round && base.length > 1) { c.why.push(`These add up to ${say(sum(base), d, st, p.wide)}. The page says ${say(v, d, st, p.wide)}.`); c.sum = base.map((x) => x.c); } else c.sum = null;
      totals.push(q); prev = q; since = [];
    }
  }
}

/* ---------- One file ---------- */
/** x: {file, pages: from the reader, tables: rows of cells in order, nums: figures become numbers, sheets(see): the rows for Excel, see(cell) -> what to put over it} -> the job for check(), with build(marks) -> Blob. */
export function read({ file, pages, tables, nums, sheets }) {
  const at = new Map(), page = new Map(), J = { file, nums, tables: [], sheet: true, now: 0, saved: 0 };
  for (const p of pages) { p.turn = p.pg.getViewport({ scale: 1 }).rotation; for (const b of p.blocks) if (b.type === "table") for (const r of b.cells) for (const c of r) if (c) page.set(c, { no: p.no, turn: p.turn }); }
  for (const t of tables) {
    const top = t.cells[0].map((c) => c?.text).filter(Boolean), T = { head: t.head || (t.cells.length > 1 && top.some((x) => !/\d/.test(x)) && top.every((x) => !/\d/.test(x) || /^(19|20)\d\d$/.test(x))), job: J, all: [], wide: Math.max(...t.cells.map((r) => r.length)), from: t.from, to: t.to };
    T.rows = t.cells.map((r, row) => r.map((c, col) => { if (!c) return null; const o = { c, s: c.text, was: c.text, table: T, row, col, page: page.get(c), why: [], unsure: c.runs.some((x) => x.conf < 87), conf: Math.min(100, ...c.runs.filter((x) => x.conf != null && /\d/.test(x.s)).map((x) => x.conf)) }; at.set(c, o); if (c.text) T.all.push(o); return o; })); J.tables.push(T);
  }
  J.all = J.tables.flatMap((T) => T.all); J.style = styleOf(J.all); const asked = !J.style.sure;
  J.look = (T) => { for (const t of T ? [T] : J.tables) look(t, J.style); for (const c of J.all) if (c.why.length) c.on = true; else if (!c.done) c.on = false; }; J.look(); J.asked = !asked;
  /** full: with yellow cells and the list of checked numbers. Without it the file is what it was before this check came. */
  J.build = async (full) => {
    const l = J.all.filter((c) => full && (c.on || c.s !== c.was)), rows = sheets((c) => { const o = at.get(c); if (!o) return null; const v = nums && (o.v = valueOf(o.s, J.style)); return { t: o.s, src: o, mark: full && o.on && !o.done, ...(v ? { val: v } : v === undefined && numberOf(o.s) && { text: true }) }; });
    if (full && J.sheet && l.length) {
      const used = new Set(), where = new Map(); for (const s of rows) { let n = s.name, k = 2; while (used.has(n)) n = s.name + " " + k++; used.add(s.name = n); s.rows.forEach((r, y) => r.forEach((c, x) => c?.src && where.set(c.src, (rows.length > 1 ? n + ", " : "") + colName(x) + (y + 1)))); }
      const H = (t) => ({ t, bold: true, table: true }), X = (t) => ({ t, table: true, text: true }); J.where = where;
      rows.push({ name: "Checked numbers", rows: [["Page", "Cell", "Read as", "Changed to", "Why it was marked"].map(H), ...l.map((c) => [{ t: String(c.page.no), table: true }, X(where.get(c) || ""), X(c.was), X(!c.done ? "Not looked at" : c.s === c.was ? "Kept" : c.s || "Left empty"), X(c.reason || c.why.join(" "))])] });
    }
    return xlsxOf(rows, { numbers: nums });
  };
  return J;
}

/* ---------- The panel in the result ---------- */
let panel = null;
/** One panel for all files of a run. job: from read(), with out: its entry in the result. */
export function check(job) { if (!panel || panel.box.isConnected) { panel?.close(); panel = make(); } panel.add(job); return panel.box; }
function make() {
  const jobs = [], id = "nk-" + uid(), box = el("section.dw.nk", { "aria-labelledby": id }), wide = matchMedia("(min-width:761px)"); let cur = null, tab = null, view = null, out = null, off = false, busy = null, idle;
  const all = () => jobs.flatMap((j) => j.all), marked = () => all().filter((c) => c.on), open = () => marked().filter((c) => !c.done);
  const where = (c) => `${jobs.length > 1 ? c.table.job.file.name + ", " : ""}page ${c.page.no}, row ${c.row + 1}, column ${colName(c.col)}`;

  const head = el("h3", { id, tabindex: "-1", role: "status" }), way = el("div.nk-way"), hard = el("p.note", { hidden: true }, "The scan is hard to read. A new scan in better light may save time."), told = el("div.dw-same", { role: "status" });
  const pos = el("p.dw-pos", { role: "status" }), why = el("p.nk-why"), line = el("canvas", { role: "img" }), inp = el("input", { type: "text", id: id + "n", autocomplete: "off", autocapitalize: "none", autocorrect: "off", spellcheck: "false", inputmode: "text", enterkeyhint: "next", oninput: face, onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); use(); } } });
  const yes = button("Keep it", use), next = button("Next", () => step(1)), prev = button("Back", () => step(-1)), one = button("", () => { inp.value = cur.fix; use(); }), many = el("div.nk-many"), added = el("details.plus.nk-add"), undo = el("button.lnk", { type: "button", onclick: () => { const c = cur; set(c, c.was); c.done = false; go(c); inp.focus({ preventScroll: true }); } });
  const card = el("div.dw-card", {}, pos, why, el("div.dw-line", {}, line), el("label", { for: inp.id }, "We read"), inp, el("p.acts.nk-one", {}, one, yes), el("p.acts.nk-go", {}, prev, next), undo, many, added);
  const save = button("Save Excel", () => out?.querySelector(".nk-save")?.click(), ""), end = el("div.dw-end", { hidden: true }, el("p", {}, "You can still tap any number in the table to correct it."), el("p.acts", {}, save));
  const tabT = el("b"), pb = (s, l, fn) => button(s, fn, ".ghost.small", { "aria-label": l }), tb = pb("‹", "Table before", () => turnTab(-1)), tf = pb("›", "Next table", () => turnTab(1)), cells = el("div.nk-cells", { onkeydown: arrows }), table = el("details.plus.nk-t", { ontoggle: () => center() }, el("summary", {}, "See the table"), el("div.dw-bar", {}, tb, tabT, tf), cells);
  const pic = el("canvas", { role: "img", onclick: tap }), picT = el("b"), side = el("details.dw-page", { ontoggle: () => draw() }, el("summary", {}, "See the whole page"), el("div.dw-bar", {}, picT), el("div.dw-sheet", {}, pic));
  const sheet = el("input", { type: "checkbox", id: id + "s", checked: true, onchange: () => { for (const j of jobs) { j.sheet = sheet.checked; j.now++; } later(); } }), extra = el("div.fld.ck.nk-sheet", {}, el("label", { for: sheet.id }, "Add a sheet with the checked numbers", el("small", {}, "Page, cell, what was read and what you changed")), sheet);
  const left = el("div.dw-left", {}, card, end, told), body = el("div.dw-two", {}, left, side), rest = el("p.small.nk-rest", { role: "status" });
  box.append(head, el("p.small", {}, "This finds numbers that look odd. A wrong number that looks normal is not found."), way, hard, body, extra);

  /* On a wide screen the table stands above the number, on a phone it waits below it. */
  const fit = () => { const w = wide.matches, f = document.activeElement; w ? card.before(table) : told.after(table); table.open = side.open = w; if (f && box.contains(f) && f !== document.activeElement) f.focus({ preventScroll: true }); }; fit(); wide.addEventListener("change", fit);
  const ro = new ResizeObserver(() => { if (!out && box.isConnected) begin(); draw(); }); ro.observe(box);
  function begin() {
    out = box.closest(".out"); if (!out) return; out.addEventListener("click", hold, true); const a = [...out.children].find((n) => n.matches(".acts")), b = a && [...a.children].find((n) => /^Download$/.test(n.textContent)); if (b) b.textContent = "Save Excel"; (a?.querySelector(".btn"))?.classList.add("nk-save"); if (a && !b) save.textContent = a.querySelector(".btn").textContent; a?.after(rest);
    visualViewport?.addEventListener("resize", lift); tell(); center();
  }
  /** When the keyboard of a phone comes up, the buttons stay above it. */
  function lift() { if (off || document.activeElement !== inp) return; const v = visualViewport, low = yes.getBoundingClientRect().bottom + 12 - v.offsetTop - v.height; if (low > 0) scrollBy(0, low); }
  function add(j) { jobs.push(j); ways(); const c = open()[0]; if (c) go(c); else finish(); }

  /* Which way numbers are written */
  const unsure = () => jobs.filter((j) => !j.asked && j.nums);
  function ways() {
    const u = unsure()[0], j = u || jobs.find((x) => x.style.any && x.nums), eg = (d, g) => (g ? `1${g}234` : d === "." ? "1,234" : "1.234") + d + "50"; way.replaceChildren(); if (!j) return; const st = j.style, pick = (d) => button(eg(d, st.gap), () => { choose(d); (way.querySelector("button") || head).focus({ preventScroll: true }); }, ".ghost.small");
    if (u) way.append(el("div.note", {}, el("p", {}, el("b", {}, `Is ${/,/.test(st.ex) ? "1,234" : "1.234"} one thousand, or one and a bit?`)), el("p", {}, `This file has numbers such as ${st.ex}. Choose how it writes them.`), el("p.acts", {}, pick(","), pick("."))));
    else { const mix = new Set(jobs.filter((x) => x.style.any).map((x) => x.style.dec)).size > 1; way.append(el("p.nk-as", {}, mix ? "Your files write numbers in two ways. Each is read in its own way." : ["Numbers are read as ", el("b", {}, eg(st.dec, st.gap)), ".  ", el("button.lnk", { type: "button", onclick: () => { choose(st.dec === "." ? "," : "."); way.querySelector("button")?.focus({ preventScroll: true }); } }, `Read as ${eg(st.dec === "." ? "," : ".", st.gap)}`)])); }
  }
  function choose(d) {
    const u = unsure(); for (const j of u.length ? u : jobs) { j.style = { ...j.style, dec: d }; j.asked = true; j.look(); j.now++; } ways(); later(); told.replaceChildren(); const c = cur?.on && !cur.done ? cur : open()[0]; c ? go(c) : finish();
  }

  /* One number at a time */
  function go(c, keep) {
    if (!c) return finish(); cur = c; tab = c.table; card.hidden = false; end.hidden = true; if (!keep) inp.value = c.s; const l = marked(), n = l.indexOf(c); if (c.why.length) c.reason = c.why.join(" ");
    pos.textContent = `${n < 0 ? "Another number" : `Number ${n + 1} of ${l.length}`}: ${where(c)}`; why.textContent = c.why.join(" ") || (c.on ? c.reason : ""); why.hidden = !why.textContent; line.setAttribute("aria-label", `Picture of the place on page ${c.page.no}, with the number outlined`);
    one.hidden = !c.fix || c.done; if (c.fix) one.textContent = `Change to ${c.fix}`; undo.hidden = c.s === c.was; undo.textContent = `Put back “${c.was}”`; group(c); summed(c); face(); tell(); grid(); show(c.page, c.table.job);
  }
  /** The same letter in other numbers: one button for all, with every one of them in view. */
  function group(c) {
    const same = c.fix && !c.done ? open().filter((x) => x.fix && x.L && x.L.l.join() === c.L.l.join()) : []; many.hidden = same.length < 2; if (many.hidden) return many.replaceChildren(); const l = c.L.l;
    many.replaceChildren(el("p", {}, el("b", {}, `The same in ${same.length} numbers`)), el("ul", {}, same.map((x) => el("li", {}, el("s", {}, x.s), " → ", el("b", {}, x.fix)))), button(`Change ${l.map((q) => `${q} to ${LIKE[q]}`).join(" and ")} in all ${same.length}`, () => {
      const was = same.map((x) => x.s); for (const x of same) { x.reason = x.why.join(" "); set(x, x.fix, true); x.done = true; } again(same); toast(`${plural(same.length, "number")} changed.`, { label: "Undo", run: () => { same.forEach((x, i) => { set(x, was[i], true); x.done = false; }); again(same); go(same[0]); } }); const o = open()[0]; o ? (go(o), yes.focus({ preventScroll: true })) : finish(true);
    }));
  }
  function summed(c) { const l = c.on && !c.done && c.why.some((w) => /^These add up/.test(w)) ? c.sum : null; added.hidden = !l; if (l) { added.open = false; added.replaceChildren(el("summary", {}, `The ${l.length} numbers that were added`), el("div.wd-words", {}, l.map((x) => button(x.s, () => { go(x); inp.focus({ preventScroll: true }); }, ".ghost.small")))); } }
  const typed = () => inp.value.replace(/\s+/g, " ").trim();
  /** The words on the button follow what is typed. */
  function face() { const v = typed(), same = v === cur.s; yes.textContent = v ? (same ? `Keep ${v}` : "Use this") : "Leave it empty"; yes.classList.toggle("ghost", same); yes.setAttribute("aria-label", !v ? "Leave it empty" : same ? `Keep ${v}` : `Use this: ${v}`); const n = open().filter((c) => c !== cur).length; next.hidden = !n; prev.hidden = marked().length < 2; }
  function set(c, v, more) { if (c.s === v) return; c.s = v; c.table.job.now++; later(); if (!more) again([c]); }
  /** Totals are added up again after every change. */
  function again(l) {
    const before = new Set(open()); for (const T of new Set(l.map((c) => c.table))) T.job.look(T); const fits = [...before].filter((c) => !c.on && !l.includes(c)), fresh = open().filter((c) => !before.has(c) && !l.includes(c) && c.why.some((w) => /^These add up/.test(w)));
    if (fits.length || fresh.length) told.replaceChildren(el("p.note", {}, fits.length ? `The total ${fits[0].s} fits now.` : `The total ${fresh[0].s} does not fit now, so it is marked.`)); else told.replaceChildren();
  }
  function use() { const c = cur, v = typed(), l = marked(), i = l.indexOf(c); c.reason ||= c.why.join(" "); const same = c.s === v; if (same) told.replaceChildren(); if (c.on || !same) c.done = true; set(c, v); c.done = c.on || c.s !== c.was; c.table.job.now++; later(); step(1, c, i); }
  function step(d, from = cur, i = marked().indexOf(from)) {
    const l = marked(), n = l.length, had = card.contains(document.activeElement), field = document.activeElement === inp; let to = null;
    if (d < 0) to = l[(i < 0 ? n : i) - 1] || l[n - 1]; else for (let k = 1; k <= n && !to; k++) { const c = l[(Math.max(i, -1) + k) % n]; if (!c.done && c !== from) to = c; } to ||= open()[0];
    if (!to) return finish(had); go(to); if (had && (field || document.activeElement === document.body || document.activeElement.hidden)) { (field ? inp : yes).focus({ preventScroll: true }); if (field) inp.select(); }
  }
  function finish(had) { cur = null; card.hidden = true; end.hidden = false; tab ||= jobs.find((j) => j.tables.length)?.tables[0]; end.querySelector("p").hidden = !tab; tell(); grid(); if (tab?.all[0]) show(tab.all[0].page, tab.job); if (had) head.focus({ preventScroll: true }); }
  function tell() {
    const n = open().length, m = marked().length, ch = all().filter((c) => c.s !== c.was).length; head.textContent = n ? `Look at ${plural(n, "number")}` : m ? "Every marked number was looked at" : "No odd numbers found"; hard.hidden = m <= MANY; extra.hidden = !m && !ch;
    rest.textContent = [n && `${plural(n, "marked number")} not looked at yet. ${n === 1 ? "It is" : "They are"} yellow in the file.`, ch && `${plural(ch, "changed number")} in the file.`].filter(Boolean).join(" ");
  }

  /* The table */
  function grid() {
    if (!tab) return (table.hidden = true); const ts = jobs.flatMap((j) => j.tables), i = ts.indexOf(tab), h = tab.head ? 1 : 0, at = cur?.table === tab ? cur.row : 0, a = clamp(at - 20, h, Math.max(h, tab.rows.length - SHOWN)), b = Math.min(tab.rows.length, a + SHOWN); 
    tabT.textContent = `Table${ts.length > 1 ? ` ${i + 1} of ${ts.length}` : ""}, page ${tab.from}${tab.to > tab.from ? ` to ${tab.to}` : ""}${b - a < tab.rows.length - h ? `, rows ${a + 1} to ${b}` : ""}`; tb.hidden = tf.hidden = ts.length < 2; tb.disabled = !i; tf.disabled = i === ts.length - 1;
    const cell = (o, tag) => { if (!o) return null; const at = { colspan: o.c.cs > 1 && o.c.cs, rowspan: o.c.rs > 1 && Math.min(o.c.rs, b - o.row) }, num = o.s !== o.was || o.on || /\d/.test(o.s); if (!num) return el(tag, at, o.s); const q = el(`button${o.on && !o.done ? ".nk-q" : o.done ? ".nk-ok" : ""}${cur?.sum?.includes(o) && !cur.done ? ".nk-in" : ""}${o.P || o.L ? ".nk-n" : ""}`, { type: "button", tabindex: "-1", "aria-current": o === cur && "true", onclick: () => { go(o); if (!wide.matches) { card.scrollIntoView({ block: "nearest" }); } inp.focus({ preventScroll: true }); inp.select(); } }, o.s || "(empty)", o.on && !o.done && el("span.vh", {}, ", marked"), o.done && el("span.vh", {}, ", looked at")); q.o = o; return el(tag, at, q); };
    cells.replaceChildren(el("table", {}, h && el("thead", {}, el("tr", {}, tab.rows[0].map((o) => cell(o, "th")))), el("tbody", {}, tab.rows.slice(a, b).map((r) => el("tr", {}, r.map((o) => cell(o, "td"))))))); table.hidden = false;
    const f = cells.querySelector("[aria-current]") || cells.querySelector("button"); if (f) f.tabIndex = 0; center();
  }
  const center = () => { const p = cells.querySelector("[aria-current]")?.closest("td,th"); if (p && table.open) { cells.scrollTop = p.offsetTop - cells.clientHeight / 2 + p.offsetHeight / 2; cells.scrollLeft = p.offsetLeft - cells.clientWidth / 2 + p.offsetWidth / 2; } };
  function arrows(e) {
    const d = { ArrowUp: [0, -1], ArrowDown: [0, 1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key], b = e.target.closest("button"); if (!d || !b) return; e.preventDefault(); const p = b.getBoundingClientRect(), x = p.left + p.width / 2, y = p.top + p.height / 2; let best = null, far = Infinity;
    for (const q of cells.querySelectorAll("button")) { const r = q.getBoundingClientRect(), dx = r.left + r.width / 2 - x, dy = r.top + r.height / 2 - y, on = dx * d[0] + dy * d[1], off = Math.abs(d[0] ? dy : dx); if (on > 4 && on + off * 4 < far) { far = on + off * 4; best = q; } } if (best) { b.tabIndex = -1; best.tabIndex = 0; best.focus(); }
  }
  function turnTab(d) { const ts = jobs.flatMap((j) => j.tables), t = ts[ts.indexOf(tab) + d]; if (!t) return; tab = t; grid(); const c = t.all[0]; if (c) show(c.page, t.job); if (document.activeElement === document.body) (tb.disabled ? tf : tb).focus({ preventScroll: true }); }

  /* The page */
  const box4 = (c) => { let b = [1e9, 1e9, -1e9, -1e9]; for (const r of c.c.runs) if (r.s.trim()) { const q = r.at || [r.x, r.y - r.size * 0.78, r.x + r.w, r.y + r.size * 0.22]; b = [Math.min(b[0], q[0]), Math.min(b[1], q[1]), Math.max(b[2], q[2]), Math.max(b[3], q[3])]; } return b; };
  async function show(p, j) {
    const key = jobs.indexOf(j) + ":" + p.no; view = { p, j, key }; picT.textContent = `${jobs.length > 1 ? j.file.name + ", p" : "P"}age ${p.no}`;
    if (show.key !== key) { const c = await picture(j, p).catch((e) => { console.warn(e); return null; }); if (view.key !== key || off) return; show.key = key; if (show.c) show.c.width = 0; show.c = c; } draw();
  }
  async function picture(j, p) { j.js ||= openJs(j.file.bytes); const pg = await (await j.js).getPage(p.no), c = await render(pg, { scale: 2.6, max: 6e6, rotation: p.turn }); pg.cleanup(); return c; }
  function draw() {
    const c = show.key === view?.key ? show.c : null, r = Math.min(3, devicePixelRatio || 1); if (!c || off || !box.isConnected) return;
    if (cur && !card.hidden && line.parentNode.clientWidth) closeUp(line, c, box4(cur).map((v) => v * c.scale), r);
    const W = pic.parentNode.clientWidth; if (!side.open || !W) return; const k = W / c.width, q = k * c.scale * r; pic.width = W * r; pic.height = c.height * k * r; pic.style.height = c.height * k + "px"; pic.setAttribute("aria-label", `Page ${view.p.no}, with the marked numbers`); const g = pic.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, pic.width, pic.height);
    for (const o of view.j.all) if (o.page.no === view.p.no && o !== cur && o.on && !o.done) { const [x0, y0, x1, y1] = box4(o).map((v) => v * q); g.globalCompositeOperation = "multiply"; g.fillStyle = "#FFE37A"; g.fillRect(x0 - 2 * r, y0 - 2 * r, x1 - x0 + 4 * r, y1 - y0 + 4 * r); g.globalCompositeOperation = "source-over"; g.fillStyle = "#0D1B5E"; g.font = `700 ${12 * r}px Arial, sans-serif`; g.fillText("?", x1 + 4 * r, y1); }
    if (cur) { const [x0, y0, x1, y1] = box4(cur).map((v) => v * q), s = pic.parentNode, t = y0 / r; ring(g, x0 - 4 * r, y0 - 4 * r, x1 - x0 + 8 * r, y1 - y0 + 8 * r, r * 0.8); if (draw.w !== cur && (t < s.scrollTop + 40 || t > s.scrollTop + s.clientHeight - 60)) s.scrollTop = t - s.clientHeight / 2; draw.w = cur; }
  }
  function tap(e) { if (!show.c || !view) return; const b = pic.getBoundingClientRect(), k = show.c.width / show.c.scale / b.width, x = (e.clientX - b.left) * k, y = (e.clientY - b.top) * k; let best = null, m = 14 * k; for (const o of view.j.all) if (o.page.no === view.p.no && (o.on || /\d/.test(o.s))) { const [x0, y0, x1, y1] = box4(o), d = Math.hypot(Math.max(x0 - x, 0, x - x1), Math.max(y0 - y, 0, y - y1)); if (d < m) { m = d; best = o; } } if (best) { go(best); if (!wide.matches) card.scrollIntoView({ block: "center" }); else inp.focus({ preventScroll: true }); } }

  /* Saving */
  const later = () => { clearTimeout(idle); idle = setTimeout(() => put().catch((e) => console.warn(e)), 500); };
  const put = () => (busy ||= (async () => { await null; clearTimeout(idle); try { for (const j of jobs) while (j.saved !== j.now && !off) { const v = j.now; j.out.blob = await j.build(true); j.saved = v; } } finally { busy = null; } })());
  /** Save waits here: for the way numbers are written, for what was not looked at, and for the file to hold the last change. */
  async function hold(e) {
    const b = e.target.closest("button"); if (!b || off || !box.isConnected || box.contains(b) || !/^(Download|Save|Share)/.test(b.textContent)) return; if (b === hold.pass) return void (hold.pass = null);
    e.preventDefault(); e.stopPropagation(); if (hold.on) return; hold.on = true;
    try {
      if (cur && !card.hidden && typed() !== cur.s) use();
      if (unsure().length) { const ex = unsure()[0].style.ex, a = await dialog(`Is ${/,/.test(ex) ? "1,234" : "1.234"} one thousand, or one and a bit?`, el("p", {}, `The file has numbers such as ${ex}. Choose how it writes them.`), [{ label: "1.234,50", ghost: true, value: () => "," }, { label: "1,234.50", ghost: true, value: () => "." }]); if (!a) return; choose(a); }
      const li = b.closest(".outs li"), only = li && jobs.find((j) => b.getAttribute("aria-label") === "Download " + j.out.name), l = open().filter((c) => !only || c.table.job === only);
      if (l.length) { const a = await dialog(`${plural(l.length, "marked number")} ${l.length === 1 ? "was" : "were"} not looked at`, el("p", {}, `${l.length === 1 ? "Its cell is" : "Their cells are"} yellow in the file, so you can find ${l.length === 1 ? "it" : "them"} later.`), [{ label: "Look now", value: () => "look" }, { label: "Save with yellow cells", ghost: true, value: () => "save" }]); if (a === "look") { go(l[0]); card.scrollIntoView({ block: "center" }); inp.focus({ preventScroll: true }); } if (a !== "save") return; }
      await put(); hold.pass = b; b.click();
    } catch (x) { console.error(x); rest.textContent = "Your changes could not be put in the file. Try once more. If it fails again, convert the file again."; } finally { hold.on = false; }
  }
  function close() { off = true; clearTimeout(idle); ro.disconnect(); wide.removeEventListener("change", fit); visualViewport?.removeEventListener("resize", lift); out?.removeEventListener("click", hold, true); for (const j of jobs) j.js?.then((d) => d.loadingTask.destroy(), () => {}); if (show.c) show.c.width = 0; }
  return { box, add, close };
}
