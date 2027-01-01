// Payment reminder letter: a polite letter about what one customer still has to pay. A panel of the GST invoice page (business.js) and of the dues book (dues.js), loaded when it is asked for.
// The person ticks what is unpaid and types what was received in part: nothing here can know it. Sums are whole paise, and the total is always the sum of the ticked rows. The invoices and the dues book are only read.
// The one thing that can be kept is a note that a reminder was sent, when the person asks for it. The page that opened the panel saves it.
import { el, out, plural, tick, paperSize, UserError } from "./core.js";
import { fields, meter, results, busy } from "./ui.js";
import { button, choice, copy, tool } from "./kit.js";
import { FONT, TALL, HINDI, clean, start, needHindi, wide, lacks, paint, makePdf, safe } from "./cert.js";
import { layout, wrap } from "./letters.js";
import { purseOf, nice, today } from "./dues.js";
import { dayWay } from "./langs.js";

let size0 = "a4", W, H; // the paper, set by open()
const { min, max, round } = Math, SHOW = 30, MONTHS = { en: "January February March April May June July August September October November December".split(" "), hi: "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split(" ") };
/** Whole calendar days between two dates written 2026-12-29. Both are taken as days, not as moments, so no clock or time zone can move them. */
export const days = (a, b) => { const n = (s) => { const [y, m, d] = s.split("-"); return Date.UTC(+y, m - 1, +d); }; return round((n(b) - n(a)) / 864e5); };
const long = (l) => (s) => { const [y, m, d] = s.split("-"); return l === "en" && dayWay === "en-US" ? `${MONTHS.en[m - 1]} ${+d}, ${y}` : `${+d} ${MONTHS[l][m - 1]} ${y}`; };
const LEVELS = [[1, "First reminder"], [2, "Second reminder"], [3, "Last reminder"]];
/** All the words of the letter. There is no interest, no law and no warning in them, and the last line always leaves a way to say "already paid". */
const WORDS = {
  en: { long: long("en"), day: nice, subject: ["Payment reminder", "Second payment reminder", "Last payment reminder"], dear: (n) => `Dear ${n},`, lead: ["This is a polite reminder.", "This is our second reminder.", "This is our last reminder."], wrote: (d) => `We also wrote to you about payment on ${d}.`, due: "Our records show that the payment below is still to be received.",
    ask: ["Please pay it when you can.", "Please pay it when you can.", "Please pay it, or tell us when you expect to pay."], how: "How to pay:", odd: "If anything here does not match your records, please tell us.", paid: "If you have paid, please tell us the date.", thanks: "Thank you.", close: "Yours faithfully,",
    kind: { i: "Invoice", b: "Bill", d: "Debit note", c: "Credit note", g: "Goods taken", o: "Old balance" }, by: (d) => `Pay by ${d}`, book: (d) => `Balance in our book on ${d}`, what: "Details", date: "Date", days: "Days since", n: "Amount", got: "Received", left: "Still to pay", total: "Total due", part: (g, l) => `Received ${g}, still to pay ${l}` },
  hi: { long: long("hi"), day: long("hi"), subject: ["बकाया भुगतान के लिए अनुस्मारक", "बकाया भुगतान के लिए दूसरा अनुस्मारक", "बकाया भुगतान के लिए अंतिम अनुस्मारक"], dear: (n) => `प्रिय ${n},`, lead: ["यह एक विनम्र अनुस्मारक है।", "यह हमारा दूसरा अनुस्मारक है।", "यह हमारा अंतिम अनुस्मारक है।"], wrote: (d) => `हमने आपको भुगतान के बारे में ${d} को भी लिखा था।`, due: "हमारे रिकॉर्ड के अनुसार नीचे दिया गया भुगतान अभी बाकी है।",
    ask: ["कृपया सुविधा होते ही भुगतान कर दें।", "कृपया सुविधा होते ही भुगतान कर दें।", "कृपया भुगतान कर दें, या हमें बता दें कि आप कब तक भुगतान करेंगे।"], how: "भुगतान कैसे करें:", odd: "यदि यहाँ कुछ आपके रिकॉर्ड से मेल नहीं खाता, तो कृपया हमें बताएँ।", paid: "यदि आप भुगतान कर चुके हैं, तो कृपया हमें तारीख बता दें।", thanks: "धन्यवाद।", close: "सादर,",
    kind: { i: "इनवॉइस", b: "बिल", d: "डेबिट नोट", c: "क्रेडिट नोट", g: "लिया गया सामान", o: "पुराना बकाया" }, by: (d) => `${d} तक भुगतान करें`, book: (d) => `${d} को हमारे बहीखाते में बाकी रकम`, what: "विवरण", date: "तारीख", days: "कितने दिन हुए", n: "रकम", got: "प्राप्त", left: "बाकी", total: "कुल बकाया", part: (g, l) => `प्राप्त ${g}, बाकी ${l}` },
};
/** Every amount of one letter with its decimals, or none of them. x.cur: the currency, rupees when it is not there. */
const amounts = (x) => { const C = purseOf(x.cur), some = [x.total, ...x.list.flatMap((r) => [r.n, r.got])].some((p) => p % 10 ** C.dec); return (p) => (p < 0 ? "-" : "") + (some ? C.full(p) : C.show(p)); };
/** What a row is called on paper: "Invoice INV/26-27/0001" or "Goods taken: rice 5 kg". */
const called = (w, r) => (r.kind === "book" ? w.book(w.long(r.date)) : w.kind[r.kind] + (r.no ? " " + r.no : r.text ? ": " + r.text : ""));

/** The ticked rows as lines for letters.js. The head comes again on every page, and a row is never cut in two. */
function grid(w, x, { tw, z, face }) {
  const amt = amounts(x), part = x.list.some((r) => r.got), F = (b) => FONT[face === "sans" ? (b ? "helvB" : "helv") : b ? "timesB" : "times"];
  const cols = [[w.what, (r) => called(w, r)], [w.date, (r) => (r.kind === "book" ? "" : w.day(r.date))], [w.days, (r) => (r.kind === "book" || r.kind === "c" || r.days < 0 ? "" : String(r.days))], [w.n, (r) => amt(r.n)], part && [w.got, (r) => (r.got ? amt(r.got) : "")], part && [w.left, (r) => amt(r.left)]].filter((c, i) => c && (!i || x.list.some(c[1])));
  const body = x.list.map((r) => cols.map((c) => c[1](r))), tall = TALL.test(JSON.stringify([body, cols.map((c) => c[0])])), GAP = 12, right = (i) => i > 0 && cols[i][0] !== w.date; let s = z, ws;
  for (; ; s -= 0.5) { ws = cols.map((c, i) => (i ? GAP + 1 + max(...c[0].split(" ").map((t) => wide(F(1), t) * s), ...body.map((b) => wide(F(0), b[i]) * s)) : 0)); ws[0] = tw - ws.reduce((a, b) => a + b, 0); if (ws[0] >= 120 || s <= 7.5) break; }
  const xs = ws.map((_, i) => ws.slice(0, i).reduce((a, b) => a + b, 0)), merge = (ls) => { const all = ls.flat(), n = max(...ls.map((l) => l.length)); return Array.from({ length: n }, (_, j) => ({ h: all[0].h, asc: all[0].asc, w: tw, stick: true, items: ls.flatMap((l, i) => (l[j] ? l[j].items.map((t) => ({ ...t, x: t.x + (i ? (right(i) ? xs[i] + ws[i] - l[j].w : xs[i] + GAP) : 0) })) : [])) })); };
  const cells = (v, b) => v.map((t, i) => (t ? wrap([{ t, b }], ws[i] - (i ? GAP : 0) + 0.5, s, face, tall) : [])), line = (rule, o) => ({ gap: true, h: 9, items: [], rule, stick: true, ...o });
  const top = [...merge(cells(cols.map((c) => c[0]), true)), line(1.2)], res = [{ gap: true, h: z * 0.8, items: [], stick: true }, ...top];
  x.list.forEach((r, i) => { const c = cells(body[i]); if (r.due) for (const l of wrap([{ t: w.by(w.day(r.due)) }], ws[0], s - 1, face, tall)) c[0].push(l); const ls = merge(c); if (i === x.list.length - 1) ls.push(line(1.2)); else ls.push(line(0.4, { stick: false })); for (const l of ls) l.top = top; res.push(...ls); });
  const sum = wrap([{ t: amt(x.total), b: true }], tw, z + 1, face, tall)[0], name = wrap([{ t: w.total, b: true }], tw / 2, z + 1, face, tall)[0]; res.push({ ...name, w: tw, top, items: [...name.items, ...sum.items.map((t) => ({ ...t, x: t.x + tw - sum.w }))] });
  return res;
}
/** x: {list, total, level, lang, first, name, addr, from, faddr, pay, on} -> the letter as letters.js lays it out */
export function letterOf(x) {
  const w = WORDS[x.lang], n = x.level - 1, pay = x.pay.trim(), again = n && x.first ? w.wrote(w.long(x.first)) : "";
  const body = [w.dear(x.name), [w.lead[n], again, w.due].filter(Boolean).join(" ") + "\f", w.ask[n], pay && `${w.how}\n${pay}`, `${w.odd} ${w.paid}`, w.thanks].filter(Boolean).join("\n\n").replace("\f\n\n", "\f\n");
  const d = { raw: true, t: { from: [x.from, x.faddr.trim()].filter(Boolean).join("\n"), date: w.long(x.on), to: [x.name, x.addr.trim()].filter(Boolean).join("\n"), subject: w.subject[n], body, close: w.close, sname: x.from, spost: "" }, look: { face: "sans", top: "center", sign: "left", paper: size0 }, pics: {}, lit: [], skip: [], table: (k) => grid(w, x, k) }; let r;
  for (const s of [11, 10.5, 10, 11]) { d.look.size = s; r = layout(d, { name: x.name, v: {} }); if (r.pages.length === 1) break; } return { ...r, d };
}
/** The same facts, short, for a chat. */
export function messageOf(x) {
  const w = WORDS[x.lang], n = x.level - 1, amt = amounts(x), pay = x.pay.trim();
  return [`${w.subject[n]}: ${x.name}`, [w.lead[n], n && x.first ? w.wrote(w.long(x.first)) : "", w.due].filter(Boolean).join(" "), x.list.map((r) => `${called(w, r)}${r.kind === "book" ? "" : `, ${w.day(r.date)}`}: ${amt(r.n)}${r.got ? `. ${w.part(amt(r.got), amt(r.left))}` : ""}`).join("\n") + `\n${w.total}: ${amt(x.total)}`, w.ask[n], pay && `${w.how}\n${pay}`, w.paid, [w.thanks, x.from].filter(Boolean).join("\n")].filter(Boolean).join("\n\n");
}

/** k: what the page lends. {root, back: words of the way back, from() -> {name, addr, pay}, people() -> [{id, name, more, addr, rows, bal, notes}], fresh(), note({who, d, t, of}) -> its id or "", unnote(id), closed(), paper(): "a4" or "letter", A4 when not given, about: a line above the list, cur() -> the currency, if it is not rupees}
 * A row: {id, kind, no, text, date, due, n: paise}. bal is only there for a book with one running balance. notes: [{d, t, of}], of: the rows it was about, or none for the whole customer. */
export function open(k) {
  if (k.root.classList.contains("rmd-on")) return; size0 = k.paper?.() || "a4"; [W, H] = paperSize(size0); const y0 = scrollY, was = document.body.classList.contains("busy"), from = k.from(), C = () => purseOf(k.cur?.()), inr = (p) => C().show(p), money = (s) => C().money(s), signed = (p) => (p < 0 ? "-" : "") + inr(p);
  let who = null, ticks = new Set(), got = new Map(), nodes = new Map(), hand = false, all = false, ready = false, working = false, raf = 0, drawn = "";
  const pick = el("select", { "aria-label": "Customer", onchange: () => choose(pick.value) }), head = el("h2", { tabindex: "-1" }, "Remind about payment"), one = el("p.rmd-who"), list = el("div"), said = el("p.small", { "aria-live": "polite" });
  const level = choice("How to say it", LEVELS, 1, () => { hand = true; changed(); }), lang = choice("Language of the letter", [["en", "English"], ["hi", "हिन्दी"]], "en", () => changed()), way = choice("What to list", [["book", "The balance"], ["rows", "Entries I tick"]], "book", () => { show(); changed(); });
  const T = (id, label, o = {}) => ({ id, label, type: "text", ...o }), f = fields([T("name", "Your business name", { def: from.name || "" }), T("faddr", "Your address and phone", { type: "area", rows: 3, def: from.addr || "" }), T("addr", "Customer’s address", { type: "area", rows: 3 }), T("pay", "How to pay", { type: "area", rows: 3, def: from.pay || "", hint: `${C().code === "INR" ? "Bank or UPI" : "Bank"} details, printed as you type them` })], () => changed());
  const more = el("details.plus", {}, el("summary", {}, "Names, addresses and how to pay"), el("p.small", {}, "Changes here are only for this letter."), f.box), stage = el("div.rmd-stage"), tip = el("p.rmd-tip"), sum = el("p.rmd-sum", { role: "status" }), m = meter(), res = el("div.plate.out", { hidden: true });
  const go = button("Make the letter", make, ""), cp = button("Copy the words", words, ".ghost"), row = (label, x) => el("div.rmd-row", {}, el("b", {}, label), x.box), ways = row("What to list", way);
  const plate = el("div.plate.work.rmd-in", {}, el("section.step", {}, button("‹ " + k.back, close, ".ghost.small"), head, el("p.small", {}, "For many people at once, use ", tool("form-letters", "Mail merge"), ".")),
    el("div.rmd-two", {}, el("div", {}, el("section.step", {}, el("h3", {}, "Customer"), pick, one, ways, list), el("section.step", {}, el("h3", {}, "The letter"), row("How to say it", level), said, row("Language", lang), more)), el("section.step.rmd-side", {}, tip, stage)), el("section.step.run", {}, sum, el("p.acts", {}, go, cp), m.box)), box = el("div.rmd", {}, plate, res);

  /* Opening and closing. The back button of the phone closes the panel. */
  function shut() { removeEventListener("popstate", shut); cancelAnimationFrame(raf); box.remove(); k.root.classList.remove("rmd-on"); if (!was) busy(false); scrollTo(0, y0); k.closed(); }
  function close() { if (history.state?.rd) history.back(); else shut(); }
  k.root.append(box); k.root.classList.add("rmd-on"); busy(true); history.pushState({ rd: 1 }, ""); addEventListener("popstate", shut);

  /* The customer and the rows */
  const cur = () => k.people().find((p) => p.id === who), sig = (p) => JSON.stringify(p && [p.name, p.bal, p.rows, C().code]), label = (p) => p.name + (p.more ? `, ${p.more}` : "");
  function people() { const l = k.people(); pick.hidden = l.length < 2; pick.replaceChildren(el("option", { value: "" }, "Choose a customer"), ...l.map((p) => el("option", { value: p.id }, `${label(p)}, ${plural(p.rows.filter((r) => r.kind !== "c").length, "paper")}`))); pick.value = who || ""; one.hidden = !pick.hidden; one.textContent = l.length === 1 ? label(l[0]) : l.length ? "" : "Nobody here has anything to pay."; }
  function choose(id) { who = id || null; ticks = new Set(); got = new Map(); hand = all = false; const p = cur(); f.set("addr", p?.addr || ""); show(); changed(); }
  const saidOf = (p, r) => { const n = p.notes.filter((x) => x.of?.includes(r.id)).at(-1); return n ? `Reminded ${nice(n.d)}` : ""; };
  function show() {
    const p = cur(), now = today(); drawn = sig(p); nodes = new Map(); ways.hidden = !p || p.bal == null; if (!p) return list.replaceChildren(el("p.small", {}, k.about));
    if (p.bal != null && way.value === "book") return list.replaceChildren(el("p.rmd-bal", {}, `${p.name} owes ${inr(p.bal)}.`), el("p.small", {}, "The letter gives this balance as one line. Print statement in the book makes the list of entries to go with it."));
    const pay = p.rows.filter((r) => r.kind !== "c"), cr = p.rows.filter((r) => r.kind === "c"), up = (l) => [...l].sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0)), top = all ? up(pay) : up(pay).slice(0, SHOW), old = pay.length - top.length;
    const item = (r) => {
      const ck = el("input", { type: "checkbox", checked: ticks.has(r.id), onchange: () => { ck.checked ? ticks.add(r.id) : ticks.delete(r.id); sync(); changed(); } }), n = days(r.date, now), i = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: got.get(r.id) || "", "aria-label": `Received so far for ${called(WORDS.en, r)}, in ${C().name}`, oninput: () => { got.set(r.id, i.value); changed(); } }), bad = el("p.bad", { hidden: true, role: "alert" }), told = el("small.rmd-told"), part = r.kind !== "c" && el("div.rmd-part", {}, el("label", {}, el("span", {}, `Received so far, if any, in ${C().sign}`), i), bad);
      const sync = () => { if (part) part.hidden = !ck.checked; }; sync(); nodes.set(r.id, { ck, i, bad, told, sync, r }); told.textContent = saidOf(p, r); told.hidden = !told.textContent;
      return el("li", {}, el("label.rmd-tick", {}, ck, el("span", {}, el("b", {}, called(WORDS.en, r)), el("small", {}, `${nice(r.date)}, ${n < 0 ? "a date after today" : n === 0 ? "today" : n === 1 ? "1 day ago" : `${n.toLocaleString("en-IN")} days ago`}`), r.due && el("small", {}, `Pay by ${nice(r.due)}${r.due >= now ? ", not past yet" : ""}`), told), el("b.rmd-amt", {}, signed(r.n))), part);
    };
    const every = button("", () => { const on = !top.every((r) => ticks.has(r.id)); for (const r of top) { on ? ticks.add(r.id) : ticks.delete(r.id); const o = nodes.get(r.id); o.ck.checked = on; o.sync(); } changed(); }); nodes.every = () => { every.textContent = top.every((r) => ticks.has(r.id)) ? "Untick all" : "Tick all shown"; }; nodes.every();
    list.replaceChildren(...[el("p", {}, "Tick what is still unpaid. We cannot know it, so nothing is ticked for you."), el("ul.rmd-list", {}, top.map(item)), el("p.acts", {}, top.length > 2 && every, old > 0 && button(`Show ${old.toLocaleString("en-IN")} older`, () => { all = true; show(); list.querySelectorAll("input[type=checkbox]")[SHOW]?.focus(); })), cr.length && el("h3", {}, "Credit notes"), cr.length && el("p.small", {}, "Tick one only if it is not used up yet. It is taken off the total."), cr.length && el("ul.rmd-list", {}, up(cr).map(item)), el("p.small", {}, k.about)].filter(Boolean));
  }

  /* The sum, and what is in the way */
  /** -> the facts of the letter, with no: [what is in the way, where to go] when it cannot be made. */
  function facts() {
    const p = cur(), on = today(), v = f.val, x = { cur: C().code, list: [], total: 0, level: level.value, lang: lang.value, first: "", name: clean(p?.name || ""), addr: v.addr, from: clean(v.name), faddr: v.faddr, pay: v.pay, on, who, of: [] }, stop = (t, at) => { x.no ||= [t, at]; }, book = p?.bal != null && way.value === "book"; for (const o of nodes.values()) o.bad.hidden = true;
    if (!p) { stop(k.people().length ? "Choose the customer." : "Nobody here has anything to pay.", () => pick.focus()); return x; }
    if (book) x.list = [{ id: "", kind: "book", date: on, n: p.bal, got: 0, left: p.bal }];
    else for (const r of p.rows.filter((r) => ticks.has(r.id)).sort((a, b) => (a.kind === "c") - (b.kind === "c") || (a.date < b.date ? -1 : a.date > b.date ? 1 : 0))) {
      const t = r.kind === "c" ? "" : (got.get(r.id) || "").trim(), a = t && !/^0+([.,]0{0,3})?$/.test(t) ? money(t) : { n: 0 }, o = nodes.get(r.id), no = a.bad || (a.n && a.n >= r.n ? (a.n === r.n ? "That is the full amount. If it is paid, untick it." : `That is more than ${inr(r.n)}. Check the amount received.`) : "");
      if (no) { if (o) { o.bad.textContent = no; o.bad.hidden = false; } stop(`${called(WORDS.en, r)}: ${no}`, () => o?.i.focus()); } x.list.push({ ...r, days: days(r.date, on), got: no ? 0 : a.n, left: r.n - (no ? 0 : a.n) });
    }
    x.total = x.list.reduce((a, r) => a + r.left, 0); x.of = x.list.filter((r) => r.kind !== "c").map((r) => r.id);
    if (!x.of.length) stop("Tick what is still unpaid first.", () => list.querySelector("input")?.focus());
    if (x.total <= 0) stop("After the credit notes nothing is left to pay, so there is no letter to make.", () => list.querySelector("input")?.focus());
    if (p.bal != null && x.total > p.bal) stop(`The ticked entries come to ${inr(x.total)}, but the book says ${p.name} owes ${inr(p.bal)}. Type what was received, or untick what is paid.`, () => list.querySelector("input")?.focus());
    // Earlier reminders count only when they were about everything that is ticked now, and only from before today.
    const past = p.notes.filter((n) => n.d < on && (!n.of || x.of.every((id) => n.of.includes(id)))); x.first = past.map((n) => n.d).sort()[0] || ""; x.next = past.length ? min(3, max(...past.map((n) => n.t)) + 1) : 1;
    if (!hand && level.value !== x.next) level.set(x.next, true); x.level = level.value; return x;
  }
  function changed() {
    res.hidden = true; if (!working) m.done(); nodes.every?.(); const x = facts(), n = x.list.length, book = x.list[0]?.kind === "book";
    sum.replaceChildren(...(n ? [el("span", {}, book ? "The balance" : `${n} ticked`), el("b", {}, `Total due ${signed(x.total)}`)] : [el("span", {}, x.name ? "Nothing ticked yet" : "Choose a customer")]));
    said.textContent = x.first ? (x.level > 1 ? `The letter says that you also wrote on ${nice(x.first)}.` : `You noted a reminder on ${nice(x.first)}. The first reminder does not mention it.`) : ""; said.hidden = !x.first;
    cancelAnimationFrame(raf); raf = requestAnimationFrame(() => view(x));
  }
  const letters = async (x) => { if (HINDI.test(JSON.stringify(x))) await needHindi(false).catch(() => {}); };
  async function view(x) {
    const no = x.no?.[0]; tip.hidden = !no && ready; tip.textContent = no ? (x.list.length ? no : "The letter shows here once you have ticked what is unpaid.") : "Getting the letter ready…"; stage.hidden = !!no || !ready; if (no || !ready) return; const me = raf; await letters(x); if (me !== raf || !box.isConnected) return;
    const { pages, d } = letterOf(x), w = stage.clientWidth, k0 = w / W, r = min(3, max(1.5, devicePixelRatio || 1)) * k0; if (!(k0 > 0)) return; while (stage.children.length > pages.length) stage.lastChild.remove();
    pages.forEach((items, i) => { const c = stage.children[i] || stage.appendChild(el("canvas", { role: "img" })); c.width = round(W * r); c.height = round(H * r); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, d, r); c.setAttribute("aria-label", `The letter to ${x.name}, page ${i + 1} of ${pages.length}. Total due ${inr(x.total)}`); });
  }

  /* Making and copying */
  /** The facts, read again from the page behind. Says what is wrong and gives nothing when no letter can be made. */
  async function sure() {
    await k.fresh(); const p = cur();
    if (sig(p) !== drawn) { const has = new Set(p?.rows.map((r) => r.id)); ticks = new Set([...ticks].filter((id) => has.has(id))); if (!p) who = null; people(); show(); changed(); m.fail(new UserError("The list changed in another tab just now. Check what is ticked, then press the button again."), false); return null; }
    const x = facts(); if (!x.no && !x.from) { more.open = true; x.no = ["Type your business name, so that the customer knows who writes.", () => f.box.querySelector("input").focus()]; }
    if (x.no) { changed(); x.no[1]?.(); m.fail(new UserError(x.no[0]), false); return null; } return x;
  }
  async function make() {
    if (working) return; working = go.disabled = cp.disabled = true; let x = null;
    try {
      x = await sure(); if (!x) return; m.set(0.2, "Making the letter…"); await start(); ready = true; await letters(x); await tick(); const { pages, d } = letterOf(x), no = lacks(JSON.stringify(x));
      const pdf = await makePdf(d, { W, H, fixed: [], each: (q) => q.items, title: `Payment reminder, ${x.name}` }, pages.map((items) => ({ name: x.name, items })), new Map()); m.done(); if (!box.isConnected) return;
      results(res, [out(`reminder-${safe(x.name, "customer").replace(/\s+/g, "-")}-${x.on}.pdf`, pdf)], { name: `reminder for ${x.name}`, note: [`Total due ${inr(x.total)}, ${plural(pages.length, "page")}. Read it once before you send it.`, !x.pay.trim() && "It does not say how to pay. You can add that under Names, addresses and how to pay.", no.length && `This device has no letters for ${no.join(" ")}, so they print as empty boxes.`].filter(Boolean).join(" ") }); res.querySelector(".acts").after(sent(x));
    } catch (e) { m.fail(e, false); } finally { working = go.disabled = cp.disabled = false; }
  }
  async function words() {
    if (working) return; const x = await sure(); if (!x) return; m.done(); const t = messageOf(x), ok = await copy(t), a = el("textarea", { readonly: true, rows: String(min(16, t.split("\n").length + 2)), "aria-label": "The words to send" }); a.value = t;
    res.replaceChildren(el("div.verdict", { role: "status" }, el("b", {}, ok ? "Words copied" : "Copy these words"), el("span", {}, ok ? "Paste them into your message." : "This browser did not let us copy. Select the words and copy them.")), a, sent(x)); res.hidden = false; res.scrollIntoView({ block: "nearest" }); if (!ok) { a.focus(); a.select(); }
  }
  /** The note is only made when the person says that the letter went out. */
  function sent(x) {
    const at = el("div.rmd-sent", { role: "status" }), marks = () => { const p = cur(); if (p) for (const { r, told } of nodes.values()) { told.textContent = saidOf(p, r); told.hidden = !told.textContent; } }, put = (t, b) => { at.replaceChildren(el("span", {}, t), b); };
    const ask = (t = "When you have sent it, you can note that here. The next letter then names the date.") => put(t, button("Note that it was sent today", async (e) => {
      const d = today(), b = e.currentTarget; b.disabled = true; const id = await k.note({ who: x.who, d, t: x.level, ...(x.list[0].kind !== "book" && { of: x.of }) }); marks();
      if (!id) { ask("This browser did not save the note. Nothing else was changed."); return at.querySelector("button").focus(); } put(`Noted: ${x.name} was reminded on ${nice(d)}.`, button("Undo", async () => { await k.unnote(id); marks(); ask("The note was taken out."); at.querySelector("button").focus(); })); at.querySelector("button").focus({ preventScroll: true });
    })); ask(); return at;
  }

  people(); const l = k.people(); choose(l.length === 1 ? l[0].id : ""); scrollTo(0, 0); plate.scrollIntoView({ block: "start" }); head.focus({ preventScroll: true });
  start().then(() => { ready = true; box.dataset.ready = "1"; if (box.isConnected) changed(); }).catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and try again. Copy the words still works."), false); });
  let wide0 = innerWidth; addEventListener("resize", function again() { if (!box.isConnected) return removeEventListener("resize", again); if (innerWidth !== wide0) { wide0 = innerWidth; cancelAnimationFrame(raf); raf = requestAnimationFrame(() => view(facts())); } });
}
