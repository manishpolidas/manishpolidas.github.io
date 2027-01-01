// Add up numbers, inside the PDF reader: a box drawn on the page, the amounts in it, and their exact total in whole paise.
// A number counts when its middle is inside the box. Dates, phone numbers, serial numbers and the like are shown but left out,
// and what cannot be read for sure is asked about and stays out until it is answered.
import { choices, langOptions, el, rows, readPage, plural, UserError } from "./core.js";
import { button, copy, job, meter, keepLang } from "./kit.js";
import { amount, wordsOf, dateAt } from "./lines.js";
import { styleOf, plain as pointed } from "./balance.js";

/* ---------- Money ---------- */
const CUR = "₹|rs\\.?|inr|re\\.|रुपये|रुपए|रु\\.?|रू\\.?|\\$|€|£|¥|chf|kr\\.?|usd|eur|gbp|[`¹\uE000-\uF8FF\uFFFD]", FRONT = new RegExp(`^([(\\-−–+]*)(${CUR})(?=[(\\-−–+]?[\\d.])`, "i"), BACK = new RegExp(`(\\d)(${CUR}|/[-=–]?|only)$`, "i"), LONE = new RegExp(`^[(\\-−–+]*(${CUR})[-−–]?$`, "i");
const DOT = (c) => ({ usd: "$", eur: "€", gbp: "£", chf: "CHF ", kr: "kr ", "kr.": "kr " })[c.toLowerCase()] || (/[$€£¥]/.test(c) ? c : "₹");
/** Indian digits as 0 to 9, one for one, so that places in the text stay the same. */
const digits = (s) => s.replace(/[\u0966-\u0D6F]/g, (c) => (/\p{Nd}/u.test(c) ? (c.charCodeAt(0) & 127) - 102 : c));
/** A printed amount -> {v: paise, sign, mark: "dr" | "cr", cur, int, dec, comma, pct}, {bad: why, guess} when it is not written soundly, null when it is no amount. */
export function money(s) {
  let t = digits(s).replace(/[\s\u200B-\u200F\u2060\uFEFF]/g, "").replace(/^["'“”‘’*]+|["'“”‘’*;]+$/g, ""), cur = "", m; const pct = /%\)?$/.test(t); if (pct) t = t.replace("%", "");
  if ((m = FRONT.exec(t))) { cur = DOT(m[2]); t = m[1] + t.slice(m[0].length); }
  if ((m = BACK.exec(t.replace(/\.$/, "")))) { if (!/^[/o]/i.test(m[2])) cur ||= DOT(m[2]); t = t.replace(/\.$/, "").slice(0, -m[2].length); }
  t = t.replace(/^([(\-−–+]*)\.(?=\d)/, "$10."); if (!/\d/.test(t)) return null;
  const a = amount(t);
  if (!a) return /^[(\-−–+]*[\dOoIlSB]*[.,][\dOoIlSB.,]*$/.test(t) && /\d/.test(t) ? { bad: "Letters among the digits" } : /^[\d.,]+(l|k|m|mn|bn|lakhs?|lacs?|crores?)$/i.test(t) ? { bad: "Short form, such as lakh or crore" } : null;
  if (a.bad) return { bad: /\.\d{3,}/.test(t) && !/,/.test(t) ? "More than two digits after the point" : (t.match(/[()]/g) || []).length === 1 ? "Only one bracket" : "Commas or points in odd places" };
  const mark = a.mark && (a.mark === "in" ? "cr" : "dr"), one = /\.\d$/.test(t.replace(/\D+$/, "")); if (mark === "cr" && one) return { bad: "Cr can mean credit or crore here" };
  return { v: BigInt(a.p) * (a.neg ? -1n : 1n), neg: a.neg, mark, cur, dec: a.dec || one, comma: a.comma, pct, n: t.replace(/\D/g, ""), list: /^\(?\d{1,3}\)$/.test(t) || /^\d{1,3}\.$/.test(t) };
}
const west = (l) => l.some((s) => /\d,\d{3},\d{3}|[1-9]\d\d,\d{3}/.test(s)) && !l.some((s) => /\d,\d\d,/.test(s));
export const show = (v, w) => { const p = v < 0n ? -v : v; return (v < 0n ? "-" : "") + (p / 100n).toLocaleString(w ? "en-US" : "en-IN") + "." + String(p % 100n).padStart(2, "0"); };
const plain = (v) => show(v).replace(/,/g, "");

/* ---------- The numbers of a page ---------- */
const MONTH = /^(jan(uary)?|feb(ruary)?|mar(ch)?|apr(il)?|may|june?|july?|aug(ust)?|sept?(ember)?|oct(ober)?|nov(ember)?|dec(ember)?)$/i, TIME = /^\(?\d{1,2}:\d{2}(:\d{2})?([ap]\.?m\.?)?\)?$/i;
const NAMED = /^(no|nos|number|phone|ph|mob|mobile|tel|a\/c|pin|ref|id|page|hsn|sac|code|roll|cheque|chq|fy|#)[.:#]*$/i, UNIT = /^(kgs?|gm?s?|grams?|mg|ml|l|lit(re|er)s?|ltrs?|pcs?|nos?|units?|mm|cm|mtrs?|km|ft|sq|hrs?|hours?|days?|months?|years?|yrs?|x|%)\.?$/i, BIG = /^(lakhs?|lacs?|crores?|thousand|million|mn|k|लाख|करोड़|करोड़|हजार|हज़ार)[.)]*$/i, FINE = /^(only|rupees?|रुपये|रुपए|मात्र|paid|cr|dr)[.,)]*$/i;
const HEAD = /(^|[^a-z])(hsn|sac|code|pin|phone|mobile|mob|roll|a\/c|account|cheque|chq|id|year|age|class|no|number|sr|sl)(?![a-z])(?!\.?\s*of)|#|क्र/i, TOTAL = /(^|[^a-z])(sub-?totals?|totals?|kul|net (amount|payable)|amount (due|payable))(?![a-z])|कुल|योग|जोड़|जोड़/i;
const letters = (s) => /[\p{L}]{1}/u.test(s), WHY = { date: "Date", time: "Time", percent: "Percentage", phone: "Phone number", serial: "Serial number", code: "Code or reference number", long: "Long number, such as an account number", start: "Number at the start of a line", word: "Part of the words on the line", year: "Year", total: "Printed total", tilt: "Tilted text" };
/** items as from readPage -> numbers in reading order: {s, x, y, x2, y2 (view of the page as read), ang, row, v, neg, mark, cur} with left = why it is not taken for an amount, or bad = why it is not clear. */
export function numbers(items, scanned) {
  const by = new Map(), res = []; for (const i of items) { const a = i.ang || 0; (by.get(a) || by.set(a, []).get(a)).push(i); }
  for (const [ang, its] of [...by].sort((a, b) => b[1].length - a[1].length)) {
    const c = Math.cos((ang * Math.PI) / 180), n = Math.sin((ang * Math.PI) / 180), flat = its.map((i) => ({ ...i, s: digits(i.s), ang: 0, x: i.x * c + i.y * n, y: -i.x * n + i.y * c }));
    const lines = rows(flat).map((r) => ({ y: r.y, ws: words({ ...r, its: r.its.filter((i) => !(i.sup || i.sub)) }), small: r.its.filter((i) => (i.sup || i.sub) && /\d/.test(i.s)), ns: [] }));
    for (const l of lines) line(l, scanned); columns(lines);
    const tilt = Math.abs(ang % 90) > 9 && Math.abs(ang % 90) < 81;
    for (const l of lines) for (const t of l.ns) {
      const y = l.y - t.z * 0.8, y2 = l.y + t.z * 0.22, xs = [], ys = []; for (const [p, q] of [[t.x, y], [t.x2, y], [t.x, y2], [t.x2, y2]]) { xs.push(p * c - q * n); ys.push(p * n + q * c); }
      res.push({ ...t, l, ang, col: [t.x, t.x2], x: Math.min(...xs), x2: Math.max(...xs), y: Math.min(...ys), y2: Math.max(...ys), ...(tilt && { left: "tilt" }) });
    }
  }
  return res;
}
/** Words of a line, cut where a name and its number are written as one: "Total:500". */
const words = (r) => wordsOf(r, false).flatMap((w) => { const m = /^(.*[\p{L})][:=|]|\|)(?=\S*\d)/u.exec(w.s); if (!m) return [w]; const x = w.x + ((w.x2 - w.x) * m[0].length) / w.s.length; return [{ ...w, s: m[0], x2: x }, { ...w, s: w.s.slice(m[0].length), x }]; });
function line(l, scanned) {
  const ws = l.ws, gap = (i) => (ws[i] && ws[i + 1] ? ws[i + 1].x - ws[i].x2 : 1e9), add = (i, n, o, s) => { const p = ws.slice(i, i + n), t = { s: s ?? p.map((w) => w.s).join(" "), x: p[0].x, x2: p[n - 1].x2, z: p[0].z, at: i, to: i + n - 1, conf: Math.min(...p.map((w) => w.conf ?? 100)), ...o }; l.ns.push(t); return t; };
  for (let i = 0; i < ws.length; i++) {
    const w = ws[i], z = w.z, d = dateAt(ws, i);
    if (d && (d.raw.match(/[a-z]{3,}/gi) || []).every((x) => MONTH.test(x))) { add(i, d.n, { left: "date" }); i += d.n - 1; if (/^(19|20)\d\d$/.test(ws[i + 1]?.s) && gap(i) < z && d.y == null) { l.ns[l.ns.length - 1].x2 = ws[++i].x2; l.ns[l.ns.length - 1].s += " " + ws[i].s; } continue; }
    if (TIME.test(w.s)) { add(i, 1, { left: "time" }); continue; }
    let ph = 0; for (let n = 1, s = ""; n < 5 && ws[i + n - 1] && (n < 2 || gap(i + n - 2) < z * 0.7); n++) { s += ws[i + n - 1].s; if (/^(\(?\+?91\)?-?|0)?[6-9]\d{4}-?\d{5}$/.test(s) || /^\+\d[\d()-]{8,16}$/.test(s)) ph = n; }
    if (ph) { add(i, ph, { left: "phone" }); i += ph - 1; continue; }
    // Signs, brackets and ₹ that stand apart from their number.
    let a = i, s = "", dash = false; const lone = LONE.test(w.s) || /^[(\-−–+]+$/.test(w.s);
    if (lone) { let k = i; while (k < i + 3 && ws[k + 1] && (LONE.test(ws[k].s) || /^[(\-−–+]+$/.test(ws[k].s)) && gap(k) < z * (/[-−–+]$/.test(ws[k].s) ? 0.6 : 1.1)) s += ws[k++].s; if (!s || !/^[(\-−–+]*(?:\D{0,4})[\d.]/.test(ws[k].s)) continue; dash = /^[-−–]$/.test(w.s) && k === i + 1 && i > 0 && gap(i - 1) < z && gap(i) > z * 0.12 && !/\d/.test(ws[i - 1].s); i = k; }
    if (!/\d/.test(ws[i].s)) continue;
    let from = i, why = ""; s += ws[i].s;
    // One number drawn in pieces, or with gaps in it.
    for (; ws[i + 1] && gap(i) < z * 0.5; i++) {
      const g = gap(i) / z, p = ws[i].s, q = ws[i + 1].s; if (!/^[(\-−–+]*(?:\D{0,4})[\d.,]+$/.test(p) || !/^[\d.,]+(\)|-|\/-|%)?$/.test(q)) break;
      const cut = (/[.,]$/.test(p) && /^\d{2,3}(?!\d)/.test(q)) || /^[.,]\d/.test(q), group = g < 0.4 && /^\D*\d{1,3}$/.test(p) && /^\d{3}(?:[.,]\d+)*(?!\d)/.test(q), single = /^\D*\d$/.test(p) && /^\d$/.test(q);
      if (!cut && !group && !single && g > 0.2) break; if (g > (cut ? 0.2 : 0.16)) why = "Written with gaps"; s += q;
    }
    // What follows closely and belongs to it.
    let end = i; for (; ws[i + 1]; i++) { const q = ws[i + 1].s, g = gap(i) / z; if ((/^\)?[-−–]?$/.test(q) && g < (q[0] === ")" ? 1 : 0.6) && !(/^[-−–]$/.test(q) && gap(i + 1) < z * 1.2)) || (/^(\/[-=–]|%)$/.test(q) && g < 0.8)) { s += q; end = i + 1; } else break; }
    const r = money(s), txt = ws.slice(a, end + 1).map((x) => x.s).join(" ");
    if (!r) { if (/^(?=.*\d)[^\s]+$/.test(s)) add(a, end - a + 1, { left: "code" }, txt); continue; }
    const t = add(a, end - a + 1, r, txt); if (why) t.bad = why; if (dash) t.dash = true; if (t.bad) { t.guess = s; continue; }
    // A dash between two numbers can be a minus or a range.
    if (/^[-−–]$/.test(ws[end + 1]?.s) && gap(end) < z * 0.6 && gap(end + 1) < z * 1.2 && /^\D{0,3}\d/.test(ws[end + 2]?.s)) t.bad = "A dash between two numbers";
    const n = ws[end + 1], b = ws[a - 1], near = n && gap(end) < z * 0.8, bare = !t.comma && !t.dec && !t.cur && !t.mark && !t.neg;
    if (l.small.some((q) => q.x > t.x - z * 0.4 && q.x < t.x2 + z * 0.5)) t.bad = "A small raised number is next to it";
    if (near && BIG.test(n.s)) t.bad = "Short form, such as lakh or crore";
    if (t.conf < 87) t.bad = "Hard to read";
    if (t.pct) t.left = "percent"; else if (bare && t.n.length > 8) t.left = "long"; else if (bare && /^0\d/.test(t.n)) t.left = "code";
    else if (/^(19|20)\d\d$/.test(t.n) && bare && b && gap(a - 1) < z && MONTH.test(b.s.replace(/[.,]/g, ""))) t.left = "year";
    else if (bare && b && gap(a - 1) < z * 1.2 && NAMED.test(b.s)) t.left = "code";
    else if (t.list && !a && n && letters(n.s) && !FINE.test(n.s)) t.left = "start";
    else if (near && !t.cur && !t.comma && (UNIT.test(n.s) || (bare && letters(n.s) && !FINE.test(n.s)))) t.left = "word";
    if (t.left) delete t.bad; t.bare = bare; t.scanned = scanned;
  }
  // Dr and Cr that stand apart, also in a column of their own, belong to the number on their left.
  ws.forEach((w, k) => { const m = /^\(?(cr|dr)\.?\)?$/i.exec(w.s); if (!m) return; const p = l.ns.filter((t) => t.to < k).pop(), q = l.ns.find((t) => t.at === k + 1), t = p && p.to === k - 1 && w.x - p.x2 < w.z * 7 ? p : q && q.x - w.x2 < w.z * 1.5 ? q : null; if (t && t.v != null && !t.mark && !t.left) { t.mark = m[1].toLowerCase(); t.bare = false; if (t.mark === "cr" && /\.\d$/.test(t.s)) t.bad = "Cr can mean credit or crore here"; } });
  const good = l.ns.filter((t) => t.v != null && !t.left);
  for (const t of good) { if (!t.bare) continue; const more = l.ns.some((q) => q.at > t.to && (q.v != null || q.bad) && !["percent", "word"].includes(q.left)), b = ws[t.at - 1], n = ws[t.to + 1]; if (more && b && letters(b.s) && t.x - b.x2 < t.z * 0.6 && !LONE.test(b.s)) t.left = "word"; else if (more && t === l.ns[0] && !t.at && n && letters(n.s) && !FINE.test(n.s)) t.left = "start"; }
  l.said = ws.map((w) => w.s).join(" "); const m = TOTAL.exec(l.said); if (m) { let c = 0; const w = ws.find((q) => (c += q.s.length + 1) > m.index + (m[1]?.length || 0)); for (const t of good) if (t.x > w.x) t.sum = true; }
}
/** Serial numbers in a column of their own, and what the heading of a column says. */
function columns(lines) {
  const cols = []; lines.forEach((l) => l.ns.forEach((t) => { if (t.v == null || t.dec || t.comma || t.cur || t.mark || t.pct || t.n.length > 4) return; const c = cols.find((c) => { const q = c[c.length - 1].t; return [t.x - q.x, t.x2 - q.x2, (t.x + t.x2 - q.x - q.x2) / 2].some((d) => Math.abs(d) < t.z * 0.7); }); (c || (cols.push([]), cols[cols.length - 1])).push({ t, l, v: +t.n, first: l.ns.every((q) => q.x >= t.x) }); }));
  for (const c of cols) for (let a = 0, b; a < c.length; a = b) { b = a + 1; while (b < c.length && c[b].v === c[b - 1].v + 1) b++; const run = c.slice(a, b), other = run.every((q) => q.l.ns.length > 1); if (run.every((q) => q.first) && (run.length > 2 || (run.length > 1 && other && run[0].v === 1))) for (const q of run) { q.t.left = "serial"; delete q.t.bad; } }
  lines.forEach((l, i) => l.ns.forEach((t) => {
    if (t.v == null || t.left || t.bad || t.cur || t.comma || t.mark) return;
    for (let k = i - 1; k >= 0; k--) {
      const ws = lines[k].ws, j = ws.findIndex((w) => letters(w.s + (/[%#]/.test(w.s) ? "a" : "")) && w.x < t.x2 + t.z * 0.3 && w.x2 > t.x - t.z * 0.3); if (j < 0) continue;
      let a = j, b = j; while (a && ws[a].x - ws[a - 1].x2 < ws[a].z * 0.7) a--; while (ws[b + 1] && ws[b + 1].x - ws[b].x2 < ws[b].z * 0.7) b++; const h = ws.slice(a, b + 1).map((w) => w.s).join(" "); if (/^\d+([.,]\d+)?%?$/.test(h) || h.length > 28 || lines[k].ns.some((q) => q.v != null && !q.left)) return;
      if (/%/.test(h) && !/amount|amt|₹|rs/i.test(h)) t.left = "percent"; else if (t.bare && /^(s|sr|sl|serial)\b|क्र/i.test(h)) t.left = "serial"; else if (t.bare && HEAD.test(h)) t.left = "code"; if (t.left) delete t.bad; return;
    }
  }));
}

/* ---------- What is in the box ---------- */
/** list: numbers whose middle is in the box. had: what the person said, by number. -> counted, left out, not clear, the total, and what the last total on the paper says. */
export function reckon(list, had = new Map(), dr = "") {
  const l = list.map((t) => ({ t, u: had.get(t) || {}, left: t.left, bad: t.bad })), nums = () => l.filter((q) => !q.left && !q.bad);
  // A dash after the words, on most lines, only parts the words from the number.
  const dashed = nums().filter((q) => q.t.dash), split = dashed.length > 2 && dashed.length >= nums().length * 0.6; if (!split) for (const q of dashed) q.bad = "The dash can be a minus or only part the words from the number";
  const set = nums(); for (const q of set) if (q.t.bare && /^(19|20)\d\d$/.test(q.t.n) && set.length > 2 && set.every((o) => o === q || o.t.dec || o.t.comma)) q.left = "year";
  if (nums().length > 3) for (const q of nums()) if (q.t.scanned && q.t.bare && nums().filter((o) => o.t.dec).length > nums().length * 0.6) q.bad = "The point may be missing";
  const marks = new Set(l.filter((q) => !q.left && (q.u.v != null ? q.u.mark : !q.bad && q.t.mark)).map((q) => (q.u.v != null ? q.u.mark : q.t.mark))), less = dr || (marks.size > 1 ? "dr" : "none");
  const val = (q) => { let v = q.u.v ?? q.t.v; if (v == null) return v; if (q.u.v != null) return q.u.mark && q.u.mark === less ? -v : v; if (split && q.t.dash && v < 0n) v = -v; return q.t.mark && q.t.mark === less ? -v : v; }, base = (q) => !q.left && (!q.bad || (q.u.v != null && q.u.on !== false)), sum = (a) => a.reduce((n, q) => n + (val(q) ?? 0n), 0n);
  // Printed totals: they are compared, not added again.
  let last = null; l.forEach((q, i) => { if (q.t.sum && base(q) && l.slice(0, i).filter((o) => base(o) && !o.t.sum && o.t.l !== q.t.l).length > 1) { q.left = "total"; last = { q, i }; } });
  if (!last) { const b = l.filter(base), e = b[b.length - 1]; if (b.length > 2 && val(e) !== 0n && sum(b.slice(0, -1)) === val(e)) { e.left = "total"; last = { q: e, i: l.indexOf(e) }; } }
  for (const q of l) { q.v = val(q); q.ask = !!q.bad && q.u.v == null; q.on = !q.ask && q.v != null && (q.u.on ?? !q.left); }
  const on = l.filter((q) => q.on), total = sum(on), wide = new Set(on.map((q) => q.t.l)).size < on.length, under = (q) => !wide || (q.t.ang === last.q.t.ang && q.t.col[0] < last.q.t.col[1] && q.t.col[1] > last.q.t.col[0]), above = last && sum(l.slice(0, last.i).filter((q) => q.on && q.left !== "total" && under(q))), v = on.map((q) => q.v);
  return { l, on, total, marks: [...marks], less, split, check: last && !last.q.on ? { says: last.q.v, adds: above, end: !wide && !on.some((q) => l.indexOf(q) > last.i), ok: last.q.v === above } : null, min: v.length ? v.reduce((a, b) => (b < a ? b : a)) : 0n, max: v.length ? v.reduce((a, b) => (b > a ? b : a)) : 0n, minus: on.filter((q) => q.u.v == null && q.t.neg && q.v < 0n).length, curs: [...new Set(on.map((q) => q.t.cur).filter(Boolean))], wide };
}

/* ---------- On the page ---------- */
export function addup({ box, scr, langs, textOf, goto, layout, at, leave }) {
  let on = false, sel = null, now = null, drawing = false, had = new Map(), read = new Map(), open = false, run = 0, small = matchMedia("(max-width:640px)"), inert = [];
  const layer = el("div.aulay"), frame = el("div.aubox", { tabindex: "0", role: "group", "aria-roledescription": "box", onkeydown: keys }), pics = el("div.aumarks");
  const grips = [["l", "t"], ["r", "t"], ["l", "b"], ["r", "b"]].map(([x, y]) => el(`span.augrip.au${x}${y}`, { "aria-hidden": "true", onpointerdown: (e) => drag(e, x, y) })), mover = el("span.augrip.aumove", { "aria-hidden": "true", onpointerdown: (e) => drag(e, "m") });
  frame.append(...grips, mover); layer.append(pics, frame); frame.addEventListener("pointerdown", (e) => { if (e.target === frame && e.pointerType === "mouse") drag(e, "m"); });
  const said = el("p.ausum", { role: "status" }), draw1 = button("Draw a box", () => draws(!drawing), ".ghost.small", { "aria-pressed": "false" }), put1 = button("Put a box here", place, ".ghost.small"), more = el("div.aumore"), m = meter({ stop: "Reading stopped." }), listBtn = button("See the numbers", () => { open = !open; look(); if (open && small.matches) list.scrollIntoView({ block: "start" }); }, ".ghost.small.ausee", { "aria-expanded": "false" }), list = el("div.aulist"), copied = el("span.small", { role: "status" });
  const copyBtn = button("Copy the total", async () => { const s = plain(now.total); copied.of = now.total; copied.textContent = (await copy(s)) ? `Copied ${s}` : "Copying did not work. Select the total and copy it."; }, ".small");
  const back1 = button("Go to the box", () => { goto(sel.i + 1); see(false, [1, -1]); }, ".ghost.small", { hidden: true }); new IntersectionObserver((es) => { back1.hidden = !sel || !on || es[es.length - 1].isIntersecting; }, { root: scr }).observe(frame);
  const tools = el("div.auacts", {}, copyBtn, listBtn, copied), panel = el("section.aup", { hidden: true, "aria-label": "Add up numbers" }, said, m.box, tools, more, el("div.auacts", {}, draw1, put1, back1, button("Close", () => leave(), ".ghost.small.auend")), list); box.querySelector(".vwbody").append(panel);

  /* the box is kept in the units of the file, so turning and zooming do not move it */
  const view = (p) => p.pg.getViewport({ scale: 1, rotation: (p.pg.rotate + at().rot) % 360 });
  const toView = (p, r) => { const v = view(p), [a, b] = v.convertToViewportPoint(r[0], r[1]), [c, d] = v.convertToViewportPoint(r[2], r[3]); return [Math.min(a, c) / v.width, Math.min(b, d) / v.height, Math.max(a, c) / v.width, Math.max(b, d) / v.height]; };
  const flat = (v, r) => { const [a, b] = v.convertToPdfPoint(r[0], r[1]), [c, d] = v.convertToPdfPoint(r[2], r[3]); return [Math.min(a, c), Math.min(b, d), Math.max(a, c), Math.max(b, d)]; };
  const toFile = (p, f) => { const v = view(p); return flat(v, [f[0] * v.width, f[1] * v.height, f[2] * v.width, f[3] * v.height]); };
  const lay = (n, f) => Object.assign(n.style, { left: f[0] * 100 + "%", top: f[1] * 100 + "%", width: (f[2] - f[0]) * 100 + "%", height: (f[3] - f[1]) * 100 + "%" });
  const seat = (p, f) => { lay(frame, f); frame.classList.toggle("aulow", f[1] * p.el.offsetHeight < 40); };
  const page = async (i) => { const p = at().pgs[i]; p.pg ||= await at().d.getPage(i + 1); return p; };

  /** The numbers of a page, once. how: "always" reads the picture. */
  async function numbersOf(i, how, onProgress) {
    if (!how && read.has(i)) return read.get(i); const me = run, p = await page(i), t = !how && at().scans ? await textOf(i) : null;
    const r = t ? { items: t.its, scanned: t.scanned, vp: t.vp, pics: [] } : await readPage(p.pg, { ocr: how || "off", langs: langs.value, onProgress }).then((x) => ({ items: x.items, scanned: x.scanned, needs: x.needs, page: x.page, vp: x.page.getViewport({ scale: 1 }), pics: x.scanned ? [] : x.draw.pics }));
    if (me !== run) return null; r.page ||= p.pg; const sty = styleOf(r.items.map((x) => x.s)); r.ns = numbers(sty.dec === "," ? r.items.map((x) => ({ ...x, s: pointed(x.s, { ...sty, sym: false }) })) : r.items, r.scanned); for (const n of r.ns) n.r = flat(r.vp, [n.x, n.y, n.x2, n.y2]); r.tried = how; read.set(i, r); return r;
  }
  const mid = (r) => [(r[0] + r[2]) / 2, (r[1] + r[3]) / 2], has = (b, [x, y]) => x >= b[0] && x <= b[2] && y >= b[1] && y <= b[3], cross = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1])), area = (a) => (a[2] - a[0]) * (a[3] - a[1]) || 1;

  async function work() {
    if (!sel) return look(); const s = sel, me = run; if (!read.has(s.i)) said.textContent = "Reading the numbers…";
    let r; try { r = await numbersOf(s.i); } catch (e) { console.warn(e); if (me === run && s === sel) { now = null; look("This page could not be read. Try another page."); } return; }
    if (!r || s !== sel) return;
    const pic = r.pics.filter((p) => { const q = flat(r.vp, [p.x, p.y, p.x2, p.y2]); return cross(q, s.r) > area(s.r) * 0.15 && !r.items.some((i) => { if (!i.s.trim()) return false; const c = i.w / 2, a = ((i.ang || 0) * Math.PI) / 180, m = r.vp.convertToPdfPoint(i.x + c * Math.cos(a), i.y + c * Math.sin(a)); return has(q, m) && has(s.r, m); }); }).length > 0;
    const inside = r.ns.filter((n) => has(s.r, mid(n.r))); now = { ...reckon(inside, had, s.dr), r, pic: pic || (r.needs && !inside.length), under: !r.scanned && inside.length > 0 && r.pics.some((p) => (p.x2 - p.x) * (p.y2 - p.y) > r.vp.width * r.vp.height * 0.55), edge: r.ns.filter((n) => n.v != null && !n.left && !has(s.r, mid(n.r)) && cross(n.r, s.r) > 0).length };
    now.west = west(inside.map((n) => n.s)); look();
  }
  const sent = (q) => q.u.v != null ? show(q.u.v, now.west) : q.t.s, set = (q, o) => { had.set(q.t, { ...had.get(q.t), ...o }); copied.textContent = ""; work(); };

  function marks() {
    const p = sel && at().pgs[sel.i]; if (!on || !p?.pg) return layer.remove(); if (layer.parentNode !== p.el) p.el.append(layer);
    seat(p, toView(p, sel.r)); if (!now) return pics.replaceChildren();
    pics.replaceChildren(...now.l.map((q) => { const f = toView(p, q.t.r), v = view(p), b = el("button." + (q.ask ? "ask" : q.on ? "yes" : "no"), { type: "button", tabindex: "-1", "aria-hidden": "true", title: q.ask ? q.bad : q.on ? "Tap to leave it out" : `Left out${q.left ? ": " + WHY[q.left].toLowerCase() : ""}. Tap to add it`, onclick: () => (q.ask || q.v == null ? field(q) : set(q, { on: !q.on })) }); lay(b, [f[0] - 2 / v.width, f[1] - 1 / v.height, f[2] + 2 / v.width, f[3] + 1 / v.height]); q.b = b; return b; }));
  }
  /** Goes to the field of a number that has to be typed. */
  function field(q) { open = true; q.type = true; had.set(q.t, { ...had.get(q.t), type: true }); look(); const n = list.querySelector(`[data-k="f${now.l.indexOf(q)}"]`); n?.focus(); n?.scrollIntoView({ block: "nearest" }); }

  function look(bad) {
    marks(); press(draw1, drawing); box.classList.toggle("audraw", drawing && on); put1.textContent = sel ? "Bring the box to this page" : "Put a box here"; draw1.textContent = sel ? "Draw a new box" : "Draw a box"; listBtn.setAttribute("aria-expanded", String(open)); listBtn.textContent = open ? "Hide the numbers" : "See the numbers"; panel.classList.toggle("auopen", open); tools.hidden = !now?.l.length; const n = now;
    if (!n) { said.textContent = bad || (sel ? said.textContent : "Draw a box round the numbers."); more.replaceChildren(...(sel ? [] : [el("p.small", {}, "Press and drag on the page. A number counts when its middle is inside the box."), matchMedia("(pointer:coarse)").matches && el("p.small", {}, drawing ? "To move the page first, turn Draw a box off." : "Now the page moves. Turn Draw a box on when the numbers are in sight.")].filter(Boolean))); list.replaceChildren(); return; }
    const ask = n.l.filter((q) => q.ask), off = n.l.filter((q) => !q.on && !q.ask), f = (v) => show(v, n.west), c = n.curs.length === 1 && n.on.every((q) => q.t.cur) ? n.curs[0] : "", line = [];
    const sum = n.on.length ? `${plural(n.on.length, "number")}, total ${c}${f(n.total)}` : n.pic ? "Read its words first." : n.l.length ? "No number counted yet" : "No numbers in the box"; if (said.textContent !== sum) said.textContent = sum;
    copyBtn.hidden = !n.on.length; if (copied.of !== n.total) copied.textContent = ""; const note = (t, k = "") => line.push(el("p" + k, {}, t));
    if (n.pic) { note(n.on.length ? "Part of the box is a picture. Numbers in the picture are not counted." : n.r.tried ? "No numbers could be read in this part of the picture." : "This part of the page is a picture, so its numbers cannot be added yet."); line.push(scan()); }
    else if (n.r.tried && !n.l.length) note("No numbers could be read here. Try a tighter box on another part, or type them in a calculator.");
    if (n.check) { const k = n.check; note(k.end ? (k.ok ? "The last one is the total of the others. It matches." : `It says ${f(k.says)}. The numbers add up to ${f(k.adds)}.`) : k.ok ? `The total printed on the page, ${f(k.says)}, matches the numbers above it${n.wide ? " in its column" : ""}.` : `The page says ${f(k.says)}. The numbers above it${n.wide ? " in its column" : ""} add up to ${f(k.adds)}.`, k.ok ? ".auok" : ".auno"); }
    if (ask.length) note(`${ask.length} could not be read for sure and ${ask.length === 1 ? "is" : "are"} not in the total.`, ".auno");
    if (off.length) note(`${off.length} left out: ${[...new Set(off.map((q) => (q.left ? WHY[q.left] : "Left out by you")))].join(", ").toLowerCase()}.`);
    if (n.minus) note(`${plural(n.minus, "number")} with a minus or brackets ${n.minus === 1 ? "counts" : "count"} as less.`);
    if (n.split) note("The dash before the numbers is read as a divider, not as a minus.");
    if (n.marks.length) { const id = "au-dr", sl = el("select", { id, "data-k": "dr", onchange: () => { sel.dr = sl.value; work(); } }, [["dr", "Dr counts as less"], ["cr", "Cr counts as less"], ["none", "Dr and Cr both add"]].map(([v, t]) => el("option", { value: v, selected: v === n.less }, t))); line.push(el("div.audr", {}, el("label", { for: id }, `Numbers marked ${n.marks.map((x) => (x === "dr" ? "Dr" : "Cr")).join(" and ")}`), sl)); }
    if (n.curs.length > 1) note(`These are in different money: ${n.curs.join(" and ")}. Check that they belong together.`, ".auno");
    if (n.wide) note("Some lines have more than one number, and all of them are added. Make the box narrower to add one column.");
    if (n.edge) note(`${plural(n.edge, "number")} at the edge ${n.edge === 1 ? "is" : "are"} not counted: ${n.edge === 1 ? "its" : "their"} middle is outside the box.`);
    if (n.r.scanned) note("Read from a picture. Check each number."); else if (n.under) note("There is a picture behind these numbers. Check them against what you see.");
    if (n.on.length > 1) line.push(el("dl.aufew", {}, el("div", {}, el("dt", {}, "Smallest"), el("dd", {}, f(n.min))), el("div", {}, el("dt", {}, "Largest"), el("dd", {}, f(n.max)))));
    const act = document.activeElement?.dataset?.k, top = panel.scrollTop, lt = list.scrollTop; more.replaceChildren(...line);
    const part = (t, l) => l.length ? [el("h3", {}, t), el("ul", {}, l.map(row))] : []; list.replaceChildren(...part("Not clear", ask), ...part("In the total", n.on), ...part("Left out", off)); panel.scrollTop = top; list.scrollTop = lt;
    if (act) panel.querySelector(`[data-k="${act}"]`)?.focus({ preventScroll: true });
  }
  function row(q) {
    const k = now.l.indexOf(q), id = "au" + k, hot = (v) => q.b?.classList.toggle("hot", v), tick = !q.ask && el("input", { type: "checkbox", id, "data-k": "c" + k, checked: q.on, onchange: () => { if (tick.checked && q.v == null) { tick.checked = false; field(q); } else set(q, { on: tick.checked }); } });
    const name = [el("b", {}, sent(q)), el("small", {}, q.ask ? q.bad : q.u.v != null ? `Typed by you, printed as ${q.t.s}` : q.left ? WHY[q.left] : q.on ? (q.v < 0n ? "Counts as less" : "") : "Left out by you")];
    const li = el("li", { onpointerenter: () => hot(true), onpointerleave: () => hot(false), onfocusin: () => hot(true), onfocusout: () => hot(false) }, tick ? el("label", { for: id }, tick, el("span", {}, name)) : el("div", {}, name));
    if (q.ask || (q.v == null && q.u.type)) {
      const bad = el("p.bad", { hidden: true, role: "alert", id: id + "e" }), inp = el("input", { type: "text", inputmode: "text", "data-k": "f" + k, id: id + "f", value: q.ask ? (money(q.t.guess || q.t.s)?.v != null ? plain(money(q.t.guess || q.t.s).v) : "") : "", autocomplete: "off", "aria-describedby": id + "e", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); go(); } } });
      const go = () => { const r = money(inp.value.trim()); if (!r || r.v == null || r.pct) { bad.hidden = false; bad.textContent = "Type a number, such as 1,250.50 or -40."; return inp.focus(); } set(q, { v: r.v, mark: r.mark || (r.neg ? "" : q.t.mark), on: true }); };
      const pic = el("span.aupic", { role: "img", "aria-label": "How it looks on the page" }); crop(q.t, pic); li.append(pic, el("label.small", { for: id + "f" }, "What does it say?"), el("div.autype", {}, inp, button("Add it", go, ".small")), bad);
    }
    return li;
  }
  /** The number as it looks on the page. */
  async function crop(t, n) {
    const pg = now.r.page, x = t.x - 14, y = t.y - 6, w = t.x2 - t.x + 28, h = t.y2 - t.y + 12, s = Math.min(6, 440 / w, 160 / h);
    try { const c = t.pic || el("canvas", { width: Math.round(w * s), height: Math.round(h * s) }); n.append(c); if (!t.pic) { t.pic = c; await pg.render({ canvas: c, canvasContext: c.getContext("2d"), viewport: pg.getViewport({ scale: s, offsetX: -x * s, offsetY: -y * s }), background: "#fff", annotationMode: 1 }).promise; } } catch (e) { console.warn(e); n.remove(); }
  }
  function scan() {
    const lang = el("select", { "aria-label": "Language of the scan", onchange: () => { langs.value = lang.value; keepLang(lang.value); } }, choices(langOptions(), langs.value)), i = sel.i;
    const b = button(now.r.tried ? "Read it again" : "Read its words", async () => { const me = run; await job(m, b, async (say) => { if (await numbersOf(i, "always", (x) => say(x, `Reading page ${i + 1}, ${Math.round(x * 100)}%`)) && me === run) await work(); }); }, ".small", { "data-k": "ocr" }); return el("div.auacts", {}, lang, b);
  }

  /* ---------- Drawing and moving ---------- */
  const press = (b, v) => b.setAttribute("aria-pressed", String(v)), clip = (v) => Math.min(1, Math.max(0, v));
  const draws = (v) => { drawing = v; look(); };
  async function choose(i, f, focus) { const me = run, p = await page(i); if (me !== run || !on) return; const dr = sel?.dr; if (sel?.i !== i) now = null; sel = { i, r: toFile(p, f), dr }; drawing = false; name(); marks(); if (focus) frame.focus({ preventScroll: true }); await work(); }
  const name = () => frame.setAttribute("aria-label", `Box round the numbers, page ${sel.i + 1}. Arrow keys move it, Shift and arrow keys change its size, Delete takes it away.`);
  /** A box in the middle of what can be seen: the way without a pointer. */
  function place() {
    const a = scr.getBoundingClientRect(); let best = null; for (const p of at().pgs) { const r = p.el.getBoundingClientRect(), t = Math.max(a.top, r.top), b = Math.min(a.bottom, r.bottom); if (b - t > (best?.h || 0)) best = { p, r, t, h: b - t, l: Math.max(a.left, r.left), e: Math.min(a.right, r.right) }; } if (!best) return;
    const { p, r, t, h, l, e } = best; let w = 0.4 * (e - l) / r.width, k = 0.5 * h / r.height; if (sel?.i === p.i) { const f = toView(p, sel.r); w = f[2] - f[0]; k = f[3] - f[1]; } const x = ((l + e) / 2 - r.left) / r.width, y = (t + h / 2 - r.top) / r.height, x0 = Math.min(1 - w, Math.max(0, x - w / 2)), y0 = Math.min(1 - k, Math.max(0, y - k / 2)); choose(p.i, [x0, y0, x0 + w, y0 + k], true);
  }
  let late; function keys(e) {
    if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); e.stopPropagation(); sel = now = null; drawing = true; look(); return draw1.focus(); }
    const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); e.stopPropagation();
    const p = at().pgs[sel.i], v = view(p), f = toView(p, sel.r), x = (d[0] * 6) / v.width, y = (d[1] * 6) / v.height;
    if (e.shiftKey) { f[2] = clip(Math.max(f[0] + 8 / v.width, f[2] + x)); f[3] = clip(Math.max(f[1] + 8 / v.height, f[3] + y)); } else { const a = Math.min(1 - f[2], Math.max(-f[0], x)), b = Math.min(1 - f[3], Math.max(-f[1], y)); f[0] += a; f[2] += a; f[1] += b; f[3] += b; }
    sel.r = toFile(p, f); marks(); see(e.shiftKey, d); clearTimeout(late); late = setTimeout(work, 120);
  }
  /** Keeps the edge that moves in sight. */
  function see(size, d) { const b = frame.getBoundingClientRect(), a = scr.getBoundingClientRect(), y = d[1] < 0 && !size ? b.top : b.bottom, x = d[0] < 0 && !size ? b.left : b.right; if (d[1]) { if (y < a.top + 20) scr.scrollTop += y - a.top - 60; else if (y > a.bottom - 20) scr.scrollTop += y - a.bottom + 60; } if (d[0]) { if (x < a.left + 10) scr.scrollLeft += x - a.left - 40; else if (x > a.right - 10) scr.scrollLeft += x - a.right + 40; } }
  /** Follows the pointer until it is let go, and scrolls when it is held near the edge. */
  function follow(e, p, on, end) {
    e.preventDefault(); let c = [e.clientX, e.clientY], stop = false; const id = e.pointerId, spot = () => { const r = p.el.getBoundingClientRect(); return [clip((c[0] - r.left) / r.width), clip((c[1] - r.top) / r.height)]; };
    const go = (q) => { if (q.pointerId !== id) return; c = [q.clientX, q.clientY]; on(spot()); }, up = (q) => { if (q.pointerId !== undefined && q.pointerId !== id) return; if (q.type === "keydown" && q.key !== "Escape") return; stop = true; removeEventListener("pointermove", go); removeEventListener("pointerup", up); removeEventListener("pointercancel", up); removeEventListener("keydown", up, true); if (q.type === "keydown") q.stopPropagation(); end(q.type === "pointerup"); };
    addEventListener("pointermove", go); addEventListener("pointerup", up); addEventListener("pointercancel", up); addEventListener("keydown", up, true);
    (function roll() { if (stop) return; const a = scr.getBoundingClientRect(), y = c[1] < a.top + 30 ? -8 : c[1] > a.bottom - 30 ? 8 : 0, x = c[0] < a.left + 20 ? -8 : c[0] > a.right - 20 ? 8 : 0; if (x || y) { const t = scr.scrollTop, l = scr.scrollLeft; scr.scrollTop += y; scr.scrollLeft += x; if (scr.scrollTop !== t || scr.scrollLeft !== l) on(spot()); } requestAnimationFrame(roll); })();
    return spot();
  }
  function drag(e, x, y) {
    if (e.button || !sel) return; e.stopPropagation(); const p = at().pgs[sel.i], f0 = toView(p, sel.r), was = sel.r, s = sel; let a = null;
    a = follow(e, p, (c) => { if (s !== sel) return; let f = [...f0]; const dx = c[0] - a[0], dy = c[1] - a[1]; if (x === "m") { const mx = Math.min(1 - f[2], Math.max(-f[0], dx)), my = Math.min(1 - f[3], Math.max(-f[1], dy)); f = [f[0] + mx, f[1] + my, f[2] + mx, f[3] + my]; } else { f[x === "l" ? 0 : 2] = clip(f[x === "l" ? 0 : 2] + dx); f[y === "t" ? 1 : 3] = clip(f[y === "t" ? 1 : 3] + dy); f = [Math.min(f[0], f[2]), Math.min(f[1], f[3]), Math.max(f[0], f[2]), Math.max(f[1], f[3])]; } sel.r = toFile(p, f); seat(p, f); }, (ok) => { if (s !== sel) return; if (!ok) sel.r = was; frame.focus({ preventScroll: true }); marks(); work(); });
  }
  scr.addEventListener("pointerdown", (e) => {
    if (!on || !drawing || e.button || e.target.closest(".aulay button,.augrip")) return; const n = e.target.closest(".vwpg"), p = n && at().pgs[n.i]; if (!p) return; e.stopPropagation();
    const ghost = el("div.aughost"), me = run; n.append(ghost); let f = null, a = null; a = follow(e, p, (c) => { f = [Math.min(a[0], c[0]), Math.min(a[1], c[1]), Math.max(a[0], c[0]), Math.max(a[1], c[1])]; lay(ghost, f); }, (ok) => { ghost.remove(); if (!ok || me !== run || !on) return; const r = n.getBoundingClientRect(); if (f && (f[2] - f[0]) * r.width > 6 && (f[3] - f[1]) * r.height > 6) choose(p.i, f, true); });
  }, true);
  const back = () => { inert.forEach((q) => (q.inert = false)); inert = []; };
  // On a phone the page fills the screen: what lies behind it must not take the focus.
  const front = () => { back(); if (on && small.matches) for (let n = box; n.parentElement; n = n.parentElement) for (const q of n.parentElement.children) if (q !== n && !q.inert && !/^(SCRIPT|STYLE|DIALOG)$/.test(q.tagName) && q.id !== "toast") { q.inert = true; inert.push(q); } }; small.addEventListener("change", front);
  const api = {
    start() { if (!on) { on = true; panel.hidden = false; box.classList.add("auon"); front(); layout(); } if (!sel) drawing = true; look(); work(); },
    stop() { if (!on) return; on = false; drawing = false; panel.hidden = true; box.classList.remove("auon", "audraw"); layer.remove(); back(); layout(); },
    /** Another file: nothing of the first one stays. */
    reset() { run++; sel = now = null; had = new Map(); read = new Map(); open = false; drawing = on; layer.remove(); pics.replaceChildren(); copied.textContent = ""; if (!m.box.hidden) m.box.hidden = true; look(); },
    draw() { if (on) marks(); },
  };
  return api;
}
