// Repeat last month's invoices, for many customers at once: next numbers, new dates and month names, checked by the person before anything is made or saved.
// Part of the GST invoice page (business.js), which passes in its own tax, PDF and saving code. Where the right number is not certain, it asks.
import { el, out, plural, tick } from "./core.js";
import { fields, results, meter, busy, errorText } from "./ui.js";
import { numberOf, amount, watch, SAY } from "./amount.js";

/* ---------- Numbers ---------- */
const pad = (n, w = 2) => String(n).padStart(w, "0"), fyOf = (d) => { const [y, m] = d.split("-").map(Number); return m > 3 ? y : y - 1; };
/** "INV/26-27/0012" -> what stands before and after the running number, the number, its width, and the year written in it (tok). null when there is no running number. */
export function split(no, date) {
  const f = fyOf(date), cy = +date.slice(0, 4), rest = (m) => no.slice(0, m.index) + no.slice(m.index + m[0].length); let tok = null;
  // A financial year: 26-27, 2026-27, 2026-2027 or 2627, near the date of the invoice.
  for (const re = /(?<!\d)(20)?(\d\d)([-/]?)(20)?(\d\d)(?!\d)/g; ;) { const m = re.exec(no); if (!m) break; re.lastIndex = m.index + 1; if ((+m[2] + 1) % 100 === +m[5] && Math.abs(2000 + +m[2] - f) < 2 && (m[3] === "-" || /\d/.test(rest(m)))) { tok = { at: m.index, len: m[0].length, a: m[1] || "", sep: m[3], b: m[4] || "" }; break; } }
  if (!tok) for (const m of no.matchAll(/(?<!\d)20\d\d(?!\d)/g)) if ([cy, f].includes(+m[0]) && /\d/.test(rest(m))) { tok = { at: m.index, len: 4, cal: +m[0] === cy }; break; }
  const g = [...no.matchAll(/\d+/g)].filter((m) => !tok || m.index + m[0].length <= tok.at || m.index >= tok.at + tok.len).pop();
  return g && g[0].length < 16 ? { pre: no.slice(0, g.index), post: no.slice(g.index + g[0].length), n: +g[0], w: g[0].length, tok, at: g.index } : null;
}
/** The same series with its year moved to that of the new date. */
function moved(no, S, date) {
  if (!S.tok) return S; const { at, len, a, sep, b, cal } = S.tok, y = fyOf(date), txt = cal === undefined ? a + pad(y % 100) + sep + b + pad((y + 1) % 100) : cal ? date.slice(0, 4) : String(y);
  return at < S.at ? { ...S, pre: no.slice(0, at) + txt + no.slice(at + len, S.at) } : { ...S, post: no.slice(S.at + S.w, at) + txt + no.slice(at + len) };
}
/** Some numbers have the month in them, such as INV/NOV/12 or 202611-03. That part is left alone, so the person is told. */
const hasMonth = (no, d) => { const S = split(no, d), mm = d.slice(5, 7), y = d.slice(0, 4), g = no.match(/\d+/g) || []; return new RegExp(`(?<![a-z])${MON[+mm - 1].slice(0, 3)}`, "i").test(no) || (S && g.length > (S.tok ? (S.tok.sep === "" || S.tok.sep == null ? 1 : 2) : 0) + 1 && g.includes(mm)) || g.some((x) => x.startsWith(y + mm) || (x.length === 4 && [y.slice(2) + mm, mm + y.slice(2)].includes(x))); };
const low = (s) => s.toLowerCase(), sameNo = (a, b) => low(a) === low(b);
/** Is this number taken? Without a year in it, a number may come back in another financial year. */
export const taken = (no, date, list) => list.find((r) => sameNo(r.no, no) && (fyOf(r.date) === fyOf(date) || split(no, r.date)?.tok));
/** The next number after `no`. list: used ones [{no, date}]. made: given out just now, in order. choice: answers to the new-year question. -> {no} | {no, ask} | {none: true} */
export function nextNo({ no, date }, day, list, made = [], block = [], choice = {}) {
  const S = split(no, date); if (!S) return { none: true };
  const N = moved(no, S, day), same = N.pre === S.pre && N.post === S.post, f0 = fyOf(date), f1 = fyOf(day), all = [...list, ...made], tok = !!S.tok;
  const top = (X, f) => { let m = 0; const a = low(X.pre), z = low(X.post); for (const r of all) { const t = low(r.no); if (t.length <= a.length + z.length || !t.startsWith(a) || !t.endsWith(z) || (f != null && fyOf(r.date) !== f)) continue; const d = t.slice(a.length, t.length - z.length); if (/^\d{1,15}$/.test(d)) m = Math.max(m, +d); } return m; };
  const give = (X, n) => { let t; do t = X.pre + pad(n++, S.w) + X.post; while (taken(t, day, all) || block.some((b) => sameNo(b, t))); return t; };
  if (f0 === f1 && (same || S.tok.cal === undefined)) return { no: give(S, Math.max(S.n, top(S, tok ? null : f1)) + 1) };
  // A new year. If numbers of that year are in the list already, follow them. If not, ask.
  if (!same && top(N)) return { no: give(N, top(N) + 1) };
  const ran = all.filter((r) => fyOf(r.date) === f1 && (S.tok?.cal === undefined || r.date.slice(0, 4) === day.slice(0, 4))), had = ran.some((r) => { const t = low(r.no), a = low(S.pre), z = low(S.post); return t.startsWith(a) && t.endsWith(z) && /^\d+$/.test(t.slice(a.length, t.length - z.length)); });
  if (had) return { no: give(S, top(S, tok ? null : f1) + 1) };
  const key = [S.pre, S.post, day.slice(0, 4), f1].join("|"), on = give(S, Math.max(S.n, top(S, tok ? null : f0)) + 1), anew = same && tok ? null : give(N, 1), pick = choice[key];
  return { no: pick === "new" && anew ? anew : pick === "on" ? on : "", ask: { key, like: no, on, anew, pick, year: f0 !== f1 ? `financial year, from 1 April ${f1}` : `year, ${day.slice(0, 4)}` } };
}

/* ---------- Dates and month names ---------- */
const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"], ix = (ym) => +ym.slice(0, 4) * 12 + +ym.slice(5, 7) - 1, ym = (i) => `${Math.floor(i / 12)}-${pad((i % 12) + 1)}`, called = (m) => `${MON[+m.slice(5, 7) - 1]} ${m.slice(0, 4)}`;
export const lastDay = (m) => new Date(Date.UTC(+m.slice(0, 4), +m.slice(5, 7), 0)).getUTCDate();
/** The same day in another month, or its last day when the month is shorter. */
export const moveDate = (d, m) => `${m}-${pad(Math.min(+d.slice(8), lastDay(m)))}`;
const addDays = (d, n) => new Date(Date.parse(d + "T00:00:00Z") + n * 864e5).toISOString().slice(0, 10), days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 864e5), real = (d) => /^\d{4}-\d\d-\d\d$/.test(d || "") && !isNaN(Date.parse(d));
const NAME = /(?<![\p{L}\p{N}])(?:(\d{1,2})(st|nd|rd|th)?([ -]))?(January|February|March|April|May|June|July|August|September|October|November|December|Sept|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?![\p{L}\p{M}])(?:(\.?,? ?['’]?|[-/])(20\d\d|\d\d)(?![\p{L}\p{N}]))?/giu, NUMS = /\b\d{1,2}[/.-]\d{1,2}[/.-](?:20)?\d\d\b|\b(?:0?[1-9]|1[0-2])[/-]20\d\d\b/;
/** Moves the month name in a text forward: only one near the month of the invoice, and only when the text names a single month. look: a date is in there that was not changed. */
export function moveText(text, src, by) {
  const s = String(text || ""), at = ix(src), hits = [...s.matchAll(NAME)].filter((m) => !/^(may|march|mar|jan|dec|sun)$/.test(m[4])), num = (m) => MON.findIndex((x) => low(x).startsWith(low(m[4]).slice(0, 3)));
  if (!by || (!hits.length && !NUMS.test(s))) return { text: s };
  // "Dec 15, 2025": the day stands between month and year. It is left for the person.
  if (!hits.length || NUMS.test(s) || new Set(hits.map(num)).size > 1 || hits.some((m) => /^(?: ?\d{1,2}(?:st|nd|rd|th)?)?,? 20\d\d(?!\d)/i.test(s.slice(m.index + m[0].length)))) return { text: s, look: true };
  let from, to, off = false; const t = s.replace(NAME, (all, d, th, gap, name, sep, yr) => {
    const m = hits.find((h) => h[0] === all); if (!m) return all;
    const mi = num(m), near = ((mi - (at % 12) + 18) % 12) - 6; if (Math.abs(near) > 1) { off = true; return all; }
    const was = at + near, y = yr && +(yr.length === 4 ? yr : "20" + yr), isYear = yr && y === Math.floor(was / 12); if (yr && !isYear && (yr.length === 4 || !/ $/.test(sep))) { off = true; return all; }
    const is = was + by, full = MON[is % 12], short = name.length < 5 && name.length !== MON[mi].length ? full.slice(0, 3) : full, nm = name === name.toUpperCase() ? short.toUpperCase() : name === low(name) ? low(short) : short;
    let dd = d; if (d && +d <= 31) { const end = lastDay(ym(was)), e2 = lastDay(ym(is)); if (+d === end || +d > e2) dd = String(e2); }
    const sfx = th && (dd === d ? th : { 1: "st", 2: "nd", 3: "rd" }[dd % 10] && ![11, 12, 13].includes(+dd) ? { 1: "st", 2: "nd", 3: "rd" }[dd % 10] : "th");
    const y2 = isYear ? sep + (yr.length === 4 ? Math.floor(is / 12) : pad(Math.floor(is / 12) % 100)) : yr ? sep + yr : "";
    const res = (d ? dd + (sfx || "") + gap : "") + nm + y2; const cut = (x) => (dd === d && d ? x.slice(d.length + (th || "").length + gap.length) : x); from ||= cut(all); to ||= cut(res); return res;
  });
  return { text: t, from, to, look: off };
}

/* ---------- The panel ---------- */
const good = (r) => r.full && typeof r.full === "object" && Array.isArray(r.full.items) && r.full.items.length > 0 && r.full.items.every((i) => i && typeof i === "object") && real(r.date);
const HOW = { qty: { cur: "" }, price: {}, disc: { cur: "", unit: "%" } };
/** A number as it was saved. */
const num = (v) => Math.max(0, (typeof v === "number" ? v : numberOf(v, { cur: "" })) || 0), str = (v) => (v == null ? "" : String(v));
/** k: everything business.js lends. Gives back { box, res, refresh }. */
export function repeater(k) {
  const { s, inr, dmy } = k, wide = matchMedia("(min-width:900px)");
  let open = false, rows = [], src = "", to = "", how = "same", choice = {}, cur = null, ed = null, working = false, outs = [], logo = null, asks = [];
  const box = el("div.plate.work.rp", { hidden: true }), res = el("div.plate.out", { hidden: true }), m = meter({ stop: true }), tag = el("small"), body = el("div.rp-in", { hidden: true, id: "rp-in" });
  const door = el("button.rp-door", { type: "button", "aria-expanded": "false", "aria-controls": "rp-in", onclick: () => flip(!open) }, el("span", {}, el("b", {}, "Repeat last month’s invoices"), tag), el("i", { "aria-hidden": "true" }));
  const h = el("h2", { tabindex: "-1" }), top = el("div"), tell = el("div"), ul = el("ul.rp-list"), side = el("div.rp-side"), go = el("button.btn", { type: "button", onclick: make }), left = el("p.rp-left", { hidden: true, "aria-live": "polite" });
  body.append(h, top, tell, el("div.rp-two", {}, el("div", {}, el("div.rp-head", { "aria-hidden": "true" }, ["", "Customer and items", "Total", "New number", "New date"].map((t) => el("span", {}, t))), ul), side));
  const bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), left, m.box);
  box.append(door, body, bar); wide.addEventListener?.("change", () => { if (open) { const c = cur || (wide.matches && first()); c && show(c, false); } });

  const months = () => { const c = {}; for (const r of s.reg) if (real(r.date)) { const q = r.date.slice(0, 7); c[q] = (c[q] || 0) + 1; } return Object.entries(c).sort((a, b) => (a[0] < b[0] ? 1 : -1)); };
  /** Last month if it has invoices, or else the newest month before this one, or else the newest there is. */
  const usual = (ms) => { const now = k.today().slice(0, 7); return (ms.find(([q]) => q < now) || ms[ms.length - 1])[0]; };
  function flip(on) {
    open = on; door.setAttribute("aria-expanded", String(on)); body.hidden = bar.hidden = !on; busy(true); if (!on) { res.hidden = true; return refresh(); }
    k.fresh(); choice = {}; how = "same"; logo = null; m.done(); pickMonth(usual(months())); h.focus({ preventScroll: true });
  }
  function pickMonth(q) { src = q; to = ym(Math.max(ix(src) + 1, ix(k.today()))); build(); }
  /** Rows of one month, from what is kept. */
  function build() {
    res.hidden = true; outs = []; cur = null; m.done();
    const seen = new Map(); for (const r of s.reg) if (r.full?.from) seen.set(r.full.from.kind + "|" + r.full.from.no + "|" + r.full.from.date + "|" + r.date.slice(0, 7), r.no);
    rows = s.reg.filter((r) => r.date?.slice(0, 7) === src && real(r.date)).map((r) => {
      const f = r.full, ok = good(r); if (!ok) return { r, ok };
      return { r, ok, own: "", o: { kind: r.kind, ref: str(f.ref), country: str(f.country), bname: str(r.bname), baddr: str(f.baddr), bgstin: str(r.bgstin), pos: str(r.pos), lut: !!f.lut, inc: !!f.inc, round: !!f.round, rcm: !!f.rcm, notes: str(f.notes) }, items: f.items.map((i) => ({ name: str(i.name), hsn: str(i.hsn), unit: str(i.unit), qty: num(i.qty), price: num(i.price), disc: num(i.disc), rate: num(i.rate) })), base: f.items.map((i) => str(i.name)), marks: [], due: f.due, seen };
    });
    for (const w of rows) if (w.ok) { w.on = !/note/i.test(w.r.kind) && !again(w); w.node = line(w); } else w.node = line(w);
    ul.replaceChildren(...rows.map((w) => w.node)); derive(); head(); if (wide.matches && first()) show(first(), false); else side.replaceChildren();
  }
  const first = () => rows.find((w) => w.ok && w.on) || rows.find((w) => w.ok), again = (w) => w.seen.get(w.r.kind + "|" + w.r.no + "|" + w.r.date + "|" + to);
  /** Dates and month names for the chosen month. What was typed by hand stays. */
  function derive() {
    const by = ix(to) - ix(src);
    for (const w of rows) if (w.ok && !w.made) {
      if (!w.ownDate) w.date = how === "today" ? k.today() : how === "end" ? `${to}-${pad(lastDay(to))}` : moveDate(w.r.date, to);
      if (!w.ownDue) w.o.due = real(w.due) && real(w.date) ? addDays(w.date, days(w.r.date, w.due)) : "";
      w.marks = w.items.map((it, i) => { if (it.own) return null; const x = moveText(w.base[i] ?? "", src, by); if (w.base[i] == null) return null; it.name = x.text; return x; });
      if (!w.ownNotes) { const x = moveText(w.r.full.notes, src, by); w.o.notes = x.text; w.note = x; } else w.note = null;
    }
  }
  function head() {
    const ms = months(), now = ix(k.today()), end = Math.max(now, ix(src)) + 1, pick = [];
    for (let i = ix(src) + 1; i <= end; i++) pick.push(ym(i));
    h.textContent = `Invoices from ${called(src)}`;
    const f = fields([
      { id: "src", label: "Repeat the invoices from", type: "select", options: ms.map(([q, n]) => [q, `${called(q)} (${n})`]), def: src },
      how !== "today" && { id: "to", label: "Make them for", type: "select", options: pick.map((q) => [q, called(q)]), def: to },
      { id: "how", label: "New date", type: "select", options: [["same", "Same day as before"], ["end", "Last day of the month"], ["today", "Today"]], def: how },
    ].filter(Boolean), (v, id) => {
      if (id === "src") pickMonth(v.src);
      else { if (id === "how") { how = v.how; if (how === "today") to = k.today().slice(0, 7); if (ix(to) <= ix(src) && how !== "today") to = ym(ix(src) + 1); for (const w of rows) w.ownDate = false; } else to = v.to; for (const w of rows) if (w.ok && !w.made && !/note/i.test(w.r.kind)) w.on = !again(w); derive(); head(); if (cur) show(cur, false); }
      top.querySelectorAll("select")[id === "src" ? 0 : id === "how" ? top.querySelectorAll("select").length - 1 : 1]?.focus({ preventScroll: true });
    });
    f.box.classList.add("rp-top"); top.replaceChildren(f.box); paint();
  }

  /** What is in the way (bad), and what to look at. */
  function check(w, A) {
    const v = [], o = w.o, use = w.items.filter((i) => i.name.trim()), rs = k.ratesFor(w.date), note = (t, fix) => v.push({ t, fix }), bad = (t, fix) => v.push({ t, fix, bad: true });
    if (!real(w.date)) bad("Choose the new date.", { label: "Choose the date", run: () => show(w, true, "date") });
    for (const [i, x] of w.items.entries()) for (const [key, lab] of [["qty", "Quantity"], ["price", "Rate"], ["disc", "Discount %"]]) if (isNaN(x[key])) bad(`${lab} of ${x.name.trim() ? `“${x.name.trim()}”` : "item " + (i + 1)}: ${amount(x.t?.[key], HOW[key]).bad || SAY}`, { label: "Open it", run: () => show(w, true, key + i) });
    const lost = w.items.findIndex((x) => !x.name.trim() && x.price); if (lost >= 0) bad(`Item ${lost + 1} has no name.`, { label: "Open it", run: () => show(w, true, "name" + lost) });
    const e = k.wrong(A, o, use); if (e) bad(e, { label: "Open it", run: () => show(w, true) });
    const old = !k.optOf(A, o).noTax && use.find((i) => !rs.includes(+i.rate)); if (old) bad(`${old.rate}% is not a GST rate on this date. Choose the rate for “${old.name}”.`, { label: "Choose the rate", run: () => show(w, true, "rate" + w.items.indexOf(old)) });
    if (w.own) { const b = k.badNo(w.own); if (b) bad(b); }
    if (o.pos !== "96" && !k.stOpts.some(([c]) => c === o.pos)) bad("Choose the place of supply.", { label: "Open it", run: () => { w.more = true; show(w, true); } });
    const g = again(w); if (g) note(`Already repeated for ${called(to)}: ${g}.`);
    for (const x of [...w.marks, w.note]) if (x?.from) note(`Changed: ${x.from} to ${x.to}`);
    if ([...w.marks, w.note].some((x) => x?.look)) note("An item or a note has a date in it that was not changed. Check it.");
    const d = +w.r.date.slice(8), q = real(w.date) && w.date.slice(0, 7); if (q && how === "same" && !w.ownDate && d === lastDay(w.r.date) && d < lastDay(q)) note(`${d} ${MON[+w.r.date.slice(5, 7) - 1]} was the last day of the month.`, { label: `Use ${lastDay(q)} ${MON[+q.slice(5) - 1]}`, run: () => { w.date = `${q}-${lastDay(q)}`; w.ownDate = true; derive(); paint(); if (cur === w) show(w, false); } });
    if (o.due && real(w.date) && o.due < w.date) note("Pay by is before the date.");
    if (A.gstin && w.r.full.by?.gstin && low(A.gstin) !== low(str(w.r.full.by.gstin))) note("The first one had another GSTIN of yours. This one uses the GSTIN below, under Your business.");
    const c = s.buyers.find((b) => b.bname === o.bname); if (c && !w.own2 && (str(c.baddr) !== o.baddr || str(c.bgstin) !== o.bgstin || str(c.pos) !== o.pos)) note("The saved customer has newer details.", { label: "Use the saved details", run: () => { w.own2 = true; for (const x of ["baddr", "bgstin", "pos"]) o[x] = str(c[x]); paint(); if (cur === w) show(w, false); } });
    w.t = k.tally(use, k.optOf(A, o)).t; if (isNaN(w.t.total)); else if (!w.t.total) note("The total is zero.");
    else if (!w.touched && Math.abs(w.t.total - w.r.total) > 0.005) note(`It was ₹${inr(w.r.total)} before. Tax is worked out again from the items.`);
    if (/note/i.test(o.kind)) note(`This is a ${low(o.kind)}. Check the original invoice number in it.`);
    return v;
  }
  /** Gives out numbers in the order of the list, skipping rows that cannot be made, so there is no gap. */
  function number(list, A) {
    const block = list.filter((w) => w.own).map((w) => w.own), given = rows.filter((w) => w.made).map((w) => ({ no: w.no, date: w.date })); asks = [];
    for (const w of list) {
      const used = [...s.reg, ...given]; w.no = "";
      if (w.issues.some((i) => i.bad)) { w.no = w.own; continue; }
      const free = () => nextNo(w.r, w.date, s.reg, given, block, choice);
      if (w.own) {
        w.no = w.own; const hit = taken(w.own, w.date, used), n = hit && free().no;
        if (hit) { w.issues.unshift({ bad: true, t: `${w.own} is already used.` + (n ? ` Next free: ${n}.` : ""), fix: n && { label: `Use ${n}`, run: () => { w.own = ""; paint(); if (cur === w) ed?.sync(true); } } }); continue; }
        if (s.reg.some((r) => sameNo(r.no, w.own))) w.issues.push({ t: "This number was also used in an earlier financial year." });
      } else {
        const x = free(); if (x.ask && !asks.some((a) => a.key === x.ask.key)) asks.push(x.ask);
        if (x.none) { w.issues.unshift({ bad: true, t: `${w.r.no} has no running number to go on from.`, fix: { label: "Type a number", run: () => show(w, true, "no") } }); continue; }
        if (!x.no) { w.wait = true; continue; }
        w.no = x.no; const b = k.badNo(x.no); if (b) { w.issues.unshift({ bad: true, t: `${x.no}: ${low(b[0]) + b.slice(1)}`, fix: { label: "Type a number", run: () => show(w, true, "no") } }); w.no = ""; continue; }
      }
      if (!w.own && hasMonth(w.r.no, w.r.date)) w.issues.push({ t: "The number may have the month in it. Check it." });
      given.push({ no: w.no, date: w.date });
    }
  }
  const ready = (w) => w.on && !w.made && w.no && !w.issues.some((i) => i.bad);
  /** Everything on the screen that follows from the rows. */
  function paint() {
    if (!open) return; const A = k.seller(), mine = k.wrongA(A);
    for (const w of rows) if (w.ok && !w.made) { w.wait = false; w.no = ""; w.issues = check(w, A); }
    number(rows.filter((w) => w.ok && w.on && !w.made), A);
    const live = rows.filter((w) => w.ok && w.on && !w.made), n = live.filter(ready).length, stuck = live.filter((w) => w.issues.some((i) => i.bad)).length, late = live.filter((w) => real(w.date) && w.date > k.today()), none = rows.filter((w) => !w.ok).length, wait = live.some((w) => w.wait);
    const old = document.activeElement?.dataset?.k;
    tell.replaceChildren(...[
      mine && el("p.rp-say.bad", {}, el("span", {}, mine), el("button.btn.ghost.small", { type: "button", onclick: k.toSeller }, "Go to your business")),
      ...asks.map((a) => el("div.rp-ask", { role: "group", "aria-label": "Numbers in the new year" }, el("b", {}, `These dates are in a new ${a.year}`), el("p", {}, a.anew ? `Last time the number was ${a.like}. Do these numbers start again, or carry on? If you are not sure, ask your accountant.` : "Your numbers can carry on, or open a row and type your own. If you are not sure, ask your accountant."), el("p.acts", {}, a.anew && el("button.btn.ghost.small", { type: "button", "data-k": a.key + "n", "aria-pressed": String(a.pick === "new"), onclick: () => { choice[a.key] = "new"; paint(); } }, `Start again at ${a.anew}`), el("button.btn.ghost.small", { type: "button", "data-k": a.key + "o", "aria-pressed": String(a.pick === "on"), onclick: () => { choice[a.key] = "on"; paint(); } }, `Carry on at ${a.on}`)))),
      late.length && how !== "today" && el("p.rp-say", {}, el("span", {}, late.length === 1 ? `1 invoice is dated after today, ${dmy(late[0].date)}.` : `${late.length} invoices are dated after today.`), el("button.btn.ghost.small", { type: "button", onclick: () => { how = "today"; to = k.today().slice(0, 7); for (const w of rows) w.ownDate = false; derive(); head(); if (cur) show(cur, false); top.querySelectorAll("select")[1].focus({ preventScroll: true }); } }, "Use today for all")),
      none > 0 && none === rows.length && el("p.note", {}, "Only the totals of these were kept, so they cannot be repeated. From now on, every invoice you make here is kept with its items."),
      rows.some((w) => w.ok && w.r.full.logo && !w.made) && !A.logo && !logo && el("p.rp-say", {}, el("span", {}, "Your logo was on these. Pictures are not kept, so choose it again if you want it."), pickLogo()),
      logo && el("p.rp-say", {}, el("span", {}, `Logo: ${logo.name}`), el("button.btn.ghost.small", { type: "button", onclick: () => { logo = null; paint(); } }, "Leave it out")),
    ].filter(Boolean));
    if (old) tell.querySelector(`[data-k="${CSS.escape(old)}"]`)?.focus({ preventScroll: true });
    for (const w of rows) dress(w);
    ed?.sync(); go.disabled = working || !n || !!mine; go.textContent = n ? `Make ${plural(n, "invoice")}` : wait ? "Choose the numbers above" : rows.some((w) => w.made) ? "All made" : live.length ? "Fix the rows above" : "Tick what to make";
    left.hidden = !n || !stuck; left.textContent = `${plural(stuck, "invoice")} ${stuck === 1 ? "needs" : "need"} a fix and will be left out.`;
  }
  const pickLogo = () => { const i = el("input.vh", { type: "file", accept: "image/*", tabindex: "-1", "aria-hidden": "true", onchange: () => { logo = i.files[0] || null; paint(); } }); return el("span.rp-pick", {}, i, el("button.btn.ghost.small", { type: "button", onclick: () => i.click() }, "Choose the logo")); };

  /* One row of the list */
  function line(w) {
    const who = str(w.r.bname) || "No name";
    if (!w.ok) return el("li.rp-r.rp-old", {}, el("span.rp-ck"), el("div.rp-b", {}, el("span.rp-n", {}, el("b", {}, who), el("small", {}, `${w.r.no}, ${dmy(w.r.date)}`)), el("span.rp-t", {}, "₹" + inr(num(w.r.total)))), el("div.rp-is", {}, el("p", {}, el("span", {}, "No items saved. Open and add them."), el("button.btn.ghost.small", { type: "button", onclick: () => old(w) }, "Open in the form"))));
    w.ck = el("input", { type: "checkbox", checked: w.on, onchange: () => { w.on = w.ck.checked; paint(); } });
    w.nm = el("b"); w.sub = el("small"); w.tot = el("span.rp-t"); w.num = el("span.rp-no"); w.day = el("span.rp-d"); w.is = el("div.rp-is"); w.slot = el("div.rp-slot");
    w.btn = el("button.rp-b", { type: "button", "aria-expanded": "false", onclick: () => (cur === w && !wide.matches ? shut() : show(w, true)) }, el("span.rp-n", {}, w.nm, w.sub), w.tot, w.num, w.day);
    return el("li.rp-r", {}, el("label.rp-ck", {}, w.ck), w.btn, w.is, w.slot);
  }
  function dress(w) {
    if (!w.ok) return; const use = w.items.filter((i) => i.name.trim()), bad = w.on && w.issues.some((i) => i.bad), who = w.o.bname || "No name";
    w.ck.checked = w.on; w.ck.disabled = !!w.made; w.ck.setAttribute("aria-label", `Make the invoice for ${who}, last ${w.r.no}`);
    w.nm.textContent = who; w.sub.textContent = (w.o.kind === "Tax invoice" ? "" : w.o.kind + ": ") + (use[0]?.name || "No items") + (use.length > 1 ? ` and ${use.length - 1} more` : "");
    w.tot.textContent = isNaN(w.t.total) ? "Check it" : "₹" + inr(w.t.total); w.num.textContent = w.made ? w.no : !w.on ? "Not ticked" : w.no || (w.wait ? "Choose above" : "Needs a fix"); w.day.textContent = real(w.date) ? dmy(w.date) : "No date";
    w.node.classList.toggle("off", !w.on && !w.made); w.node.classList.toggle("bad", bad); w.node.classList.toggle("made", !!w.made); w.node.classList.toggle("now", cur === w);
    w.btn.disabled = !!w.made; w.btn.setAttribute("aria-expanded", String(cur === w));
    const say = [w.made && el("p.rp-ok", {}, el("span", {}, "Made")), w.err && !w.made && el("p.bad", { role: "alert" }, el("span", {}, "Not made. " + w.err)), ...(w.made ? [] : w.on || again(w) ? w.issues : []).map((i) => el("p" + (i.bad ? ".bad" : ""), {}, el("span", {}, i.t), i.fix && el("button.btn.ghost.small", { type: "button", "aria-label": `${i.fix.label}, ${who}`, onclick: () => { i.fix.run(); if (!document.activeElement || document.activeElement === document.body) w.btn.focus({ preventScroll: true }); } }, i.fix.label)))].filter(Boolean);
    const key = say.map((p) => p.className + p.textContent).join("|"); if (key !== w.key) { w.key = key; w.is.replaceChildren(...say); }
  }
  function old(w) {
    const c = s.buyers.find((b) => b.bname === w.r.bname) || {}, date = how === "today" ? k.today() : how === "end" ? `${to}-${pad(lastDay(to))}` : moveDate(w.r.date, to), n = nextNo(w.r, date, s.reg, [], [], choice);
    flip(false); k.toForm({ kind: w.r.kind, date, no: n.no || "", bname: w.r.bname, baddr: c.baddr, bgstin: w.r.bgstin, pos: w.r.pos });
  }

  /* The chosen invoice: beside the list on a wide screen, inside its card on a phone */
  function shut() { const w = cur; cur = null; ed = null; side.replaceChildren(); for (const x of rows) x.slot?.replaceChildren(); paint(); w?.btn.focus({ preventScroll: true }); }
  function show(w, move, at) {
    if (!w?.ok || w.made) return; cur = w; for (const x of rows) x.slot?.replaceChildren(); side.replaceChildren();
    const o = w.o; let mute = false; const seen = () => { w.touched = true; w.err = ""; paint(); };
    const f = fields([
      { id: "no", label: "Number", type: "text", def: w.own || w.no, hint: "Clear the box to get the next free number" }, { id: "date", label: "Date", type: "date", def: w.date }, { id: "due", label: "Pay by", type: "date", def: o.due },
      { id: "ref", label: "Original invoice no. and date", type: "text", def: o.ref, show: () => /note/i.test(o.kind) },
      { id: "bname", label: "Customer name", type: "text", def: o.bname }, { id: "baddr", label: "Customer address", type: "area", rows: 2, def: o.baddr },
    ], (v, id) => {
      if (mute) return;
      if (id === "no") { w.own = v.no.trim(); w.err = ""; return paint(); }
      if (id === "date") { w.date = v.date; w.ownDate = true; w.err = ""; derive(); return paint(); }
      if (id === "due") w.ownDue = true; o[id] = v[id]; if (id === "bname" || id === "baddr") w.own2 = id === "baddr" || w.own2; seen();
    });
    const g = fields([
      { id: "bgstin", label: "Customer GSTIN", type: "text", def: o.bgstin }, { id: "pos", label: "Place of supply", type: "select", options: [...k.stOpts, ["96", "Outside India"]], def: o.pos },
      { id: "lut", label: "Export under LUT, no tax charged", type: "check", def: o.lut, show: () => o.kind === "Export invoice" }, { id: "inc", label: "Prices include GST", type: "check", def: o.inc }, { id: "round", label: "Round to the nearest rupee", type: "check", def: o.round }, { id: "rcm", label: "Tax payable on reverse charge", type: "check", def: o.rcm }, { id: "notes", label: "Notes", type: "area", rows: 2, def: o.notes },
    ], (v, id) => { if (mute) return; if (id === "notes") w.ownNotes = true; else if (id === "bgstin" || id === "pos") w.own2 = true; o[id] = v[id]; if (id === "bgstin" && v.bgstin.trim().length === 15 && k.stOpts.some(([c]) => c === v.bgstin.slice(0, 2))) { mute = true; g.set("pos", v.bgstin.slice(0, 2)); mute = false; o.pos = v.bgstin.slice(0, 2); } seen(); });
    const its = el("div"), sum = el("p.rp-sum", { "aria-live": "polite" }), inputs = {};
    const cell = (it, i, key, lab, isNum) => { const how = isNum && HOW[key]; const n = el("input", { type: "text", value: isNum ? it.t?.[key] ?? (it[key] ? String(it[key]) : "") : String(it[key]), inputmode: isNum ? "decimal" : null, "aria-label": `${lab}, item ${i + 1}`, oninput: () => { if (isNum) { it[key] = numberOf(n.value, how) ?? 0; (it.t ||= {})[key] = n.value; } else it[key] = n.value; if (key === "name") { it.own = true; w.marks[i] = null; } if (key === "name") n.closest(".rp-it").querySelector("p")?.remove(); seen(); } }), l = el("label", {}, el("span", {}, lab), n); if (isNum) watch(l, n, how, (v) => key === "disc" && v > 100 && "A discount can be at most 100%.").look(true); inputs[key + i] = n; return l; };
    const items = () => its.replaceChildren(...w.items.map((it, i) => {
      const rs = k.ratesFor(w.date), all = rs.includes(+it.rate) ? rs : [it.rate, ...rs], rate = el("select", { "aria-label": `GST rate, item ${i + 1}`, onchange: () => { it.rate = +rate.value; seen(); } }, all.map((r) => el("option", { value: String(r), selected: r === it.rate }, rs.includes(+r) ? r + "%" : r + "%, old"))); inputs["rate" + i] = rate;
      const x = w.marks[i], c = (a, b, n) => cell(it, i, a, b, n);
      return el("div.rp-it", {}, c("name", "Item or service"), x?.from && el("p", {}, el("span", {}, `Changed: ${x.from} to ${x.to}`), el("button.btn.ghost.small", { type: "button", "aria-label": `Put back ${x.from}, item ${i + 1}`, onclick: () => { it.name = w.base[i]; it.own = true; w.marks[i] = null; items(); paint(); its.querySelectorAll(".rp-it")[i].querySelector("input").focus(); } }, "Put back")),
        el("div.rp-c", {}, c("qty", "Quantity", 1), c("price", "Rate", 1), el("label", {}, el("span", {}, "GST %"), rate), c("unit", "Unit"), c("hsn", "HSN or SAC"), c("disc", "Discount %", 1)),
        w.items.length > 1 && el("button.btn.ghost.small", { type: "button", "aria-label": `Remove item ${i + 1}`, onclick: () => { w.items.splice(i, 1); w.base.splice(i, 1); w.marks.splice(i, 1); items(); seen(); add.focus(); } }, "Remove this item"));
    }));
    const add = el("button.btn.ghost.small", { type: "button", onclick: () => { w.items.push({ name: "", hsn: "", qty: 1, unit: "Nos", price: 0, disc: 0, rate: w.items.at(-1).rate, own: true }); w.base.push(null); items(); seen(); its.lastChild.querySelector("input").focus(); } }, "Add an item");
    items(); const hd = el("h3", { tabindex: "-1" }), n = el("section.rp-ed", {}, hd, f.box, el("h4", {}, "Items"), its, el("p.acts", {}, add), el("details.plus", { open: w.more, ontoggle: (e) => { w.more = e.target.open; } }, el("summary", {}, "GSTIN, place of supply and notes"), g.box), sum, el("p.acts", {}, el("button.btn.ghost", { type: "button", onclick: () => shut() }, "Done with this one")));
    const at0 = document.activeElement, box2 = (v, id) => v.box.querySelectorAll("input,textarea,select")[id];
    let day = w.date; ed = { sync(force) {
      hd.textContent = o.bname || "No name"; const A = k.seller(), t = w.t, q = k.optOf(A, o);
      sum.replaceChildren(...(isNaN(t.total) ? ["The total comes when the marked box is right."] : [q.noTax ? "" : `Taxable ₹${inr(t.taxable)}, ` + (q.inter ? `IGST ₹${inr(t.igst)}` : `CGST ₹${inr(t.cgst)}, ${k.UTGST.includes(A.state) ? "UTGST" : "SGST"} ₹${inr(t.sgst)}`) + ". ", el("b", {}, `Total ₹${inr(t.total)}`)]));
      const set = (i, v) => { const x = box2(f, i); if ((force || document.activeElement !== x) && x.value !== v) { x.value = v; } }; if (!w.own || force) set(0, w.no); set(2, o.due || "");
      if (day !== w.date) { day = w.date; items(); }
    } };
    (wide.matches ? side : w.slot).append(n); paint();
    if (move) { const x = at === "no" ? box2(f, 0) : at === "date" ? box2(f, 1) : at ? inputs[at] : hd; x?.focus({ preventScroll: true }); (at ? x : hd).scrollIntoView({ block: at ? "center" : "nearest", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); } else if (at0?.isConnected && at0 !== document.body) at0.focus({ preventScroll: true });
  }

  /* Nothing is made or saved before this */
  async function make() {
    if (working) return; k.fresh(); paint(); // another tab may have used a number since
    const A = { ...k.seller() }; if (logo) A.logo = logo; const list = rows.filter(ready); if (!list.length) return; if (!(await k.noPrice(list.flatMap((w) => w.items.filter((x) => x.name.trim()))))) return void show(list.find((w) => w.items.some((x) => x.name.trim() && !(x.price && x.qty))), true);
    working = true; body.inert = true; door.disabled = true; go.disabled = true; left.hidden = true; res.hidden = true; const made = []; let fail = 0;
    for (const [i, w] of list.entries()) {
      try { m.set((i + 0.3) / list.length, `Making ${i + 1} of ${list.length}: ${w.o.bname || w.no}`); await tick(); } catch { break; } w.err = "";
      // Numbers follow the invoices really made, so a failed one leaves no gap.
      if (fail && !w.own) { const x = nextNo(w.r, w.date, s.reg, made.map((x) => x.row), list.filter((y) => y.own).map((y) => y.own), choice); if (x.no) w.no = x.no; }
      try {
        const o = { ...w.o, no: w.no, date: w.date }, use = w.items.filter((x) => x.name.trim()), r = await k.pdfOf(A, o, use);
        made.push({ w, pdf: r.pdf, row: k.rowOf(A, o, use, r, { kind: w.r.kind, no: w.r.no, date: w.r.date }) });
      } catch (e) { if (m.stopping) break; fail++; w.err = errorText(e); }
    }
    // Stopped: no invoice is kept and no number is used up.
    if (m.stopping) { working = false; body.inert = false; door.disabled = false; k.fresh(); paint(); return m.fail(null); }
    const said = made.length ? k.keep(A, made.map((x) => x.row)) : "";
    for (const { w, pdf } of made) { w.made = true; outs.push(out(`${w.no.replace(/\//g, "-")} ${w.o.bname}`.replace(/[\\/:*?"<>|\u0000-\u001f]+/g, " ").trim().slice(0, 80).trim() + ".pdf", pdf, { note: `${w.o.bname || w.o.kind}, ₹${inr(w.t.total)}` })); }
    working = false; body.inert = false; door.disabled = false; if (cur?.made) { cur = null; ed = null; side.replaceChildren(el("p.small.rp-end", {}, "The invoices are below.")); for (const w of rows) w.slot?.replaceChildren(); }
    m.done(); paint(); if (!made.length) return m.fail({ name: "UserError", message: "None could be made. The reason is on each row." });
    results(res, outs, { done: true, note: [said || "Saved to the list below the form.", fail && `${plural(fail, "invoice")} could not be made. The reason is on the row, and the numbers after it moved up.`].filter(Boolean).join(" "), zip: `invoices-${to}` });
  }
  /** Called when the list or the form changes. */
  function refresh() {
    const ms = months(), any = ms.length > 0; if (working) return; box.hidden = !any;
    if (!any) { if (open) { open = false; body.hidden = bar.hidden = true; door.setAttribute("aria-expanded", "false"); } res.hidden = true; return; }
    if (!open) { const q = usual(ms), n = ms.find((x) => x[0] === q)[1]; tag.textContent = `${n} from ${called(q)}. You check them before anything is made.`; return; }
    if (!s.reg.some((r) => r.date?.slice(0, 7) === src)) return flip(false);
    paint();
  }
  return { box, res, refresh };
}
