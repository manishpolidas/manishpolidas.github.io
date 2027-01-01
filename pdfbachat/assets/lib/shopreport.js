// Month report for Shop billing (business.js): sales by day, item and way of paying, for a month or any dates. Loaded when "See a month" is pressed.
// It only reads the bills. A bill counts for its stored total, just as "Today" on the page counts it: after discount and round-off. The page has no returns and no way to remove a bill, so every stored bill counts.
// Money is whole paise and dates are plain "2026-12-29" texts, compared as texts, so no time zone can move a bill to another day.
import { L, el, out, esc, plural, tick, UserError } from "./core.js";
import { busy, field, meter, results } from "./ui.js";
import { button, choice } from "./kit.js";

const MON = "January February March April May June July August September October November December".split(" "), DAYS = "Sun Mon Tue Wed Thu Fri Sat".split(" "), TOP = 10, MANY = 62, BILLS = 50;
export const NOLIST = "Bills without an item list", OFF = "Round-off", NOPAY = "Not noted";
const pad = (n) => String(n).padStart(2, "0"), last = (y, m) => new Date(Date.UTC(y, m, 0)).getUTCDate(), split = (d) => d.split("-").map(Number);
export const real = (d) => { if (typeof d !== "string" || !/^\d{4}-\d\d-\d\d$/.test(d)) return false; const [y, m, x] = split(d); return y > 0 && m > 0 && m < 13 && x > 0 && x <= last(y, m); };
const paise = (n) => { n = typeof n === "string" && n.trim() ? +n : n; return typeof n === "number" && isFinite(n) ? Math.round(n * 100 + (n < 0 ? -1e-6 : 1e-6)) : null; };
const digits = (p) => { p = Math.abs(p); return [Math.floor(p / 100).toLocaleString("en-IN"), pad(p % 100)]; }, sign = (p) => (p < 0 ? "-" : "");
const plain = (p) => sign(p) + digits(p).join("."), inr = (p) => { const [r, q] = digits(p); return `${sign(p)}₹${r}${q === "00" ? "" : "." + q}`; }, num = (n) => n.toLocaleString("en-IN", { maximumFractionDigits: 3 });
const flat = (s) => String(s ?? "").normalize("NFC").replace(/\s+/g, " ").trim(), week = (d) => { const [y, m, x] = split(d); return DAYS[new Date(Date.UTC(y, m - 1, x)).getUTCDay()]; };
const dmy = (d) => d.split("-").reverse().join("-"), long = (d) => { const [y, m, x] = split(d); return `${x} ${MON[m - 1]} ${y}`; }, short = (d) => { const [, m, x] = split(d); return `${x} ${MON[m - 1].slice(0, 3)}`; };
const monthOf = (ym) => { const [y, m] = split(ym); return { from: `${ym}-01`, to: `${ym}-${pad(last(y, m))}` }; }, move = (ym, k) => { const [y, m] = split(ym), n = y * 12 + m - 1 + k; return `${String(Math.floor(n / 12)).padStart(4, "0")}-${pad((n % 12) + 1)}`; }, title = (ym) => { const [y, m] = split(ym); return `${MON[m - 1]} ${y}`; };
/** The items of one bill as [name, how many, price, paise], or null when it has no list that can be read. */
const lines = (b) => { if (!Array.isArray(b.its) || !b.its.length) return null; const r = []; for (const i of b.its) { const a = Array.isArray(i) ? paise(i[3]) : null; if (a == null || !isFinite(+i[1])) return null; r.push([flat(i[0]) || "No name", +i[1], paise(i[2]), a]); } return r; };

/** All sums for the bills from one date to another. Days, ways of paying and items each add up to the same total. */
export function sums(bills, from, to) {
  const r = { from, to, n: 0, total: 0, odd: 0, bare: 0, bills: [] }, days = new Map(), pays = new Map(), items = new Map(), add = (m, k, p, x) => { let v = m.get(k); if (!v) m.set(k, (v = { k, n: 0, p: 0, ...x })); v.n++; v.p += p; return v; }; let none = 0, off = 0;
  for (const b of bills) {
    if (!b || !real(b.date) || b.date < from || b.date > to) continue;
    let p = paise(b.total); if (p == null) { r.odd++; p = 0; } r.n++; r.total += p; r.bills.push(b);
    add(days, b.date, p, { bills: [] }).bills.push(b); add(pays, flat(b.pay) || NOPAY, p);
    const l = lines(b); if (!l) { r.bare++; none += p; continue; }
    let sum = 0; for (const [name, q, price, a] of l) {
      const k = name.toLowerCase(), v = add(items, k, a, { q: 0, lo: price, hi: price }); v.name = name; v.q += q; sum += a; // the newest spelling is shown
      if (price != null) { v.lo = v.lo == null ? price : Math.min(v.lo, price); v.hi = v.hi == null ? price : Math.max(v.hi, price); }
    }
    off += p - sum;
  }
  r.days = [...days.values()].sort((a, b) => (a.k < b.k ? -1 : 1)); r.pays = [...pays.values()].sort((a, b) => b.p - a.p); r.items = [...items.values()].map((x) => ({ ...x, q: Math.round(x.q * 1000) / 1000 })).sort((a, b) => b.p - a.p || b.q - a.q || a.name.localeCompare(b.name));
  r.none = none; r.off = off; r.best = r.days.reduce((a, d) => (!a || d.p > a.p ? d : a), null); return r;
}
/** The rows that make the items add up to the total of the bills. */
const rest = (r) => [r.bare && { name: NOLIST, n: r.bare, p: r.none }, r.off && { name: OFF, p: r.off }].filter(Boolean);
const priceOf = (x) => (x.lo == null ? "" : x.lo === x.hi ? inr(x.lo) : `${inr(x.lo)} to ${inr(x.hi)}`);
const SKIP = "Stock, costs and profit are not in this report.", RULE = "The same name counts as one item, whatever its price. Capital letters and extra spaces make no difference. Another spelling is another item.", AFTER = "Item amounts include tax and are after discount.", OWED = "Credit is counted as a sale, though the money may still be due.";

/* ---------- The paper and the workbook ---------- */
const CSS = `body{font:12px/1.4 Arial,Helvetica,sans-serif;color:#17130F;overflow-wrap:anywhere}h1{font-size:22px;line-height:1.2;margin:0 0 2px}h2{font-size:15px;margin:20px 0 4px}p{margin:4px 0}table{width:100%;border-collapse:collapse}td,th{text-align:left;vertical-align:top;padding:4px 6px;border-bottom:1px solid #D9D0C0}th{border-bottom:2px solid #17130F}.n{text-align:right;white-space:nowrap}.g td{border-top:2px solid #17130F;border-bottom:0;font-weight:bold}.big{font-size:18px;font-weight:bold;margin:12px 0 2px}.s{font-size:10.5px;color:#4a443c}`;
function paper(r, o) {
  const n = (t) => `<td class="n">${esc(t)}</td>`, table = (head, rows, foot) => `<table><thead><tr>${head.map((h, i) => `<th${i ? ' class="n"' : ""}>${h}</th>`).join("")}</tr></thead><tbody>${rows.map((x) => `<tr><td>${esc(x[0])}</td>${x.slice(1).map(n).join("")}</tr>`).join("")}<tr class="g"><td>Total</td>${foot.map(n).join("")}</tr></tbody></table>`;
  return `${o.shop ? `<p>${esc(o.shop)}</p>` : ""}<h1>Sales, ${esc(o.name)}</h1><p>${esc([o.part, `Made on ${long(o.today)}. Amounts are in rupees.`].filter(Boolean).join(". "))}</p><p class="big">Total ${plain(r.total)}</p><p>${plural(r.n, "bill")}. Best day: ${week(r.best.k)} ${long(r.best.k)}, ${plain(r.best.p)}.</p>
<h2>How people paid</h2>${table(["Paid by", "Bills", "Amount"], r.pays.map((x) => [x.k, num(x.n), plain(x.p)]), [num(r.n), plain(r.total)])}
<h2>By item</h2>${table(["Item", "How many", "Amount"], [...r.items.map((x) => [x.name, num(x.q), plain(x.p)]), ...rest(r).map((x) => [x.n ? `${x.name} (${num(x.n)})` : x.name, "", plain(x.p)])], ["", plain(r.total)])}<p class="s">${esc([r.items.length && AFTER, r.items.length && RULE, o.since].filter(Boolean).join(" "))}</p>
<h2>By day</h2>${table(["Date", "Bills", "Amount"], r.days.map((x) => [`${dmy(x.k)}, ${week(x.k)}`, num(x.n), plain(x.p)]), [num(r.n), plain(r.total)])}
<p class="s">${esc([r.pays.some((x) => x.k === "Credit") && OWED, o.odd, "Made from the bills in one browser only.", SKIP].filter(Boolean).join(" "))}</p>`;
}
/** Amounts and counts are numbers, dates are real dates and each total is a sum, so the lists can be sorted and changed. */
async function book(r, o) {
  const { xlsxOf } = await import("./office-out.js"), T = (t, x = {}) => ({ t: String(t ?? ""), table: true, text: true, ...x }), H = (...a) => a.map((t) => T(t, { bold: true })), N = (n, x = {}) => ({ t: String(n), table: true, ...x }), M = (p, x = {}) => (p == null ? null : { t: `${sign(p)}${Math.floor(Math.abs(p) / 100)}.${pad(Math.abs(p) % 100)}`, table: true, ...x }), B = { bold: true }, D = (d) => T(dmy(d));
  const sheets = [
    { name: "Summary", rows: [[T("Shop", B), T(o.shop)], [T("Dates", B), T(`${dmy(r.from)} to ${dmy(r.to)}`)], [T("Made on", B), T(dmy(o.today))], [T("Bills", B), N(r.n)], [T("Total (Rs)", B), M(r.total, B)], [], ...[AFTER, RULE, o.since, r.pays.some((x) => x.k === "Credit") && OWED, o.odd, "Made from the bills in one browser only.", SKIP].filter(Boolean).map((t) => [T(t)])] },
    { name: "By day", date: "A", sum: ["B", "C"], rows: [H("Date", "Bills", "Amount (Rs)"), ...r.days.map((x) => [D(x.k), N(x.n), M(x.p)]), [T("Total", B), N(r.n, B), M(r.total, B)]] },
    { name: "By item", sum: ["C"], rows: [H("Item", "How many", "Amount (Rs)", "Lowest price (Rs)", "Highest price (Rs)"), ...r.items.map((x) => [T(x.name), N(x.q), M(x.p), M(x.lo), M(x.hi)]), ...rest(r).map((x) => [T(x.name), null, M(x.p)]), [T("Total", B), null, M(r.total, B)]] },
    { name: "How people paid", sum: ["B", "C"], rows: [H("Paid by", "Bills", "Amount (Rs)"), ...r.pays.map((x) => [T(x.k), N(x.n), M(x.p)]), [T("Total", B), N(r.n, B), M(r.total, B)]] },
    { name: "Bills", date: "B", sum: ["I"], rows: [H("Bill", "Date", "Time", "Customer", "Paid by", "Taxable (Rs)", "CGST (Rs)", "SGST/UTGST (Rs)", "Total (Rs)"), ...r.bills.map((b) => [T(b.no), D(b.date), T(b.time), T(b.cust), T(b.pay), M(paise(b.taxable)), M(paise(b.cgst)), M(paise(b.sgst)), M(paise(b.total))]), [T("Total", B), ...Array(7).fill(null), M(r.total, B)]] },
  ];
  const Z = await L.zip(), z = await Z.loadAsync(await xlsxOf(sheets)); let st = await z.file("xl/styles.xml").async("string"); const id = +st.match(/<cellXfs count="(\d+)"/)[1];
  const more = '<xf numFmtId="300" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1" applyAlignment="1"><alignment horizontal="left" vertical="top"/></xf></cellXfs>', fmt = '<numFmt numFmtId="300" formatCode="dd\\-mm\\-yyyy"/>';
  st = (/<numFmts /.test(st) ? st.replace(/<numFmts count="(\d+)">/, (_, k) => `<numFmts count="${+k + 1}">${fmt}`) : st.replace("<fonts ", `<numFmts count="1">${fmt}</numFmts><fonts `)).replace(/<cellXfs count="\d+">/, `<cellXfs count="${id + 1}">`).replace("</cellXfs>", more); z.file("xl/styles.xml", st);
  for (const [i, s] of sheets.entries()) {
    if (!s.sum) continue; const at = `xl/worksheets/sheet${i + 1}.xml`, end = s.rows.length; let x = await z.file(at).async("string"); const days = s.name === "Bills" ? r.bills.map((b) => b.date) : r.days.map((d) => d.k);
    if (s.date) x = x.replace(new RegExp(`<c r="${s.date}(\\d+)"[^>]*><v>\\d+</v></c>`, "g"), (all, n) => { const d = days[n - 2]; if (!d) return all; const [y, m, q] = split(d); return `<c r="${s.date}${n}" s="${id}"><v>${Date.UTC(y, m - 1, q) / 864e5 + 25569}</v></c>`; });
    for (const c of s.sum) x = x.replace(new RegExp(`(<c r="${c}${end}"[^>]*>)<v>`), `$1<f>SUM(${c}2:${c}${end - 1})</f><v>`); z.file(at, x);
  }
  return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
}

/* ---------- On the page ---------- */
/** k: {data(): what the shop page holds, today, closed()}. The report goes where box is put. */
export function report(k) {
  let ym, own = false, by = "p", all = false, whole = false, r, o, ver = 0; const open = new Map();
  const h = el("h2.sr-name", { tabindex: "-1", role: "status" }), prev = el("button.ib", { type: "button", "aria-label": "Month before", onclick: () => go(-1) }, "‹"), next = el("button.ib", { type: "button", "aria-label": "Month after", onclick: () => go(1) }, "›");
  const from = el("input", { type: "date" }), to = el("input", { type: "date" }), dates = el("div.flds.sr-dates", { hidden: true }, field("From", from), field("To", to)), bad = el("p.bad", { role: "alert", hidden: true });
  const swap = button("Choose dates", () => { own = !own; if (own) { from.value ||= r.from; to.value ||= r.to; } fresh(); if (own) from.focus({ preventScroll: true }); }), shut = button("Close the report", () => { close(); k.closed(); });
  const head = el("div.sr-head", {}, prev, h, next), body = el("div"), m = meter(), res = el("div.plate.out", { hidden: true });
  const pdfB = el("button.btn", { type: "button", onclick: () => save("pdf") }, "Make the report"), xlB = el("button.btn.ghost", { type: "button", onclick: () => save("xlsx") }, "Excel");
  const sort = choice("Order of the items", [["p", "By amount"], ["q", "By number"]], by, (v) => { by = v; drawItems(); }), items = el("div");
  const plate = el("section.plate.work.sr", { "aria-label": "Sales report" }, el("div.step", {}, head, el("p.acts.sr-pick", {}, swap, shut), dates, bad, body), el("section.step.run", {}, el("p.acts", {}, pdfB, xlB), m.box)), box = el("div", { hidden: true }, plate, res);
  for (const i of [from, to]) i.addEventListener("change", () => fresh());
  const bills = () => k.data().bills, go = (n) => { ym = move(ym, n); fresh(); };
  const fresh = () => { all = whole = false; open.clear(); draw(); };
  function range() {
    if (!own) return monthOf(ym); const [a, b] = [from.value, to.value];
    return !real(a) || !real(b) ? { why: "Choose both dates." } : a > b ? { why: "The first date is after the last date." } : { from: a, to: b };
  }
  /** Sums, words and lists for the dates chosen now. */
  function draw() {
    ver++; res.hidden = true; m.done(); const g = range(), t = k.today(), list = bills(), known = list.filter((b) => b && real(b.date)); let lo = t, hi = t; for (const b of known) { if (b.date < lo) lo = b.date; if (b.date > hi) hi = b.date; }
    dates.hidden = !own; swap.textContent = own ? "Back to months" : "Choose dates"; prev.hidden = next.hidden = own; prev.disabled = ym <= lo.slice(0, 7); next.disabled = ym >= hi.slice(0, 7);
    bad.hidden = !g.why; bad.textContent = g.why || ""; if (g.why) { h.textContent = "Your dates"; body.replaceChildren(); r = { n: 0, from: "", to: "" }; pdfB.disabled = xlB.disabled = true; return; }
    r = sums(list, g.from, g.to); pdfB.disabled = xlB.disabled = !r.n; const name = own ? (g.from === g.to ? long(g.from) : `${long(g.from)} to ${long(g.to)}`) : title(ym); h.textContent = name;
    let first = ""; for (const b of known) if (lines(b) && (!first || b.date < first)) first = b.date;
    const lost = list.length - known.length, part = t >= g.from && t < g.to && !(r.n && r.days.at(-1).k > t) ? `Up to ${long(t).replace(/ \d+$/, "")}` : "";
    o = { name, part, today: t, shop: flat(k.data().shop?.name), since: !r.bare ? "" : first ? `Items are counted from ${long(first)}, the first bill with items.` : "The bills here have no item list. Items are counted from the next bill you make.", odd: [r.odd && `${plural(r.odd, "bill")} with no readable amount counted as 0.`, lost && `${plural(lost, "bill")} with no readable date left out.`].filter(Boolean).join(" ") };
    if (!r.n) { body.replaceChildren(el("p.sr-none", {}, own ? "No bills between these dates." : "No bills in this month."), ...[part && el("p.small", {}, part + "."), o.odd && el("p.small", {}, o.odd)].filter(Boolean)); return; }
    drawItems(); body.replaceChildren(
      el("p.sr-total", {}, el("span", {}, "Total "), inr(r.total)), el("p.sr-line", {}, plural(r.n, "bill")), el("p.sr-line", {}, `Best day: ${week(r.best.k)} ${short(r.best.k)}, ${inr(r.best.p)}`), ...[[part, against(part && t)].filter(Boolean).join(". ")].filter(Boolean).map((x) => el("p.small", {}, x + ".")),
      el("div.sr-two", {}, el("div", {}, el("h3", {}, "Best-selling items"), items), el("div", {}, el("h3", {}, "How people paid"), el("ul.sr-list", {}, r.pays.map((x) => row(x.k, plural(x.n, "bill"), x.p, r.pays[0].p))), r.pays.some((x) => x.k === "Credit") && el("p.small", {}, OWED), el("h3", {}, "By day"), days())),
      el("p.small", {}, [o.odd, "Made from the bills in this browser only.", SKIP].filter(Boolean).join(" ")));
  }
  /** "₹6,200 more than November up to the same date" */
  function against(t) {
    if (own) return ""; const b = move(ym, -1), w = monthOf(b), end = t ? `${b}-${pad(Math.min(+t.slice(8), +w.to.slice(8)))}` : w.to, q = sums(bills(), w.from, end); if (!q.n) return "";
    const d = r.total - q.total, name = MON[+b.slice(5) - 1], tail = t && end !== w.to ? `${name} up to the same date` : name; return d ? `${inr(Math.abs(d))} ${d > 0 ? "more" : "less"} than ${tail}` : `The same as ${tail}`;
  }
  const inside = (name, note, p, top) => [el("span", {}, el("b", {}, name), note && el("small", {}, note)), el("b.sr-amt", {}, inr(p)), top > 0 && el("i.sr-bar", { "aria-hidden": "true" }, el("i", { style: { width: Math.max(0, Math.min(100, (p / top) * 100)) + "%" } }))].filter(Boolean), row = (...a) => el("li", {}, inside(...a));
  function drawItems() {
    const l = by === "p" ? r.items : [...r.items].sort((a, b) => b.q - a.q || b.p - a.p), show = all ? l : l.slice(0, TOP), top = Math.max(0, ...l.map((x) => x[by])), had = new Set(r.items.map((x) => x.name.toLowerCase())), unsold = r.bare ? [] : [...new Map(k.data().items.map((x) => [flat(x?.name).toLowerCase(), flat(x?.name)])).entries()].filter(([a]) => a && !had.has(a)).map(([, b]) => b);
    items.replaceChildren(...[l.length > 1 && sort.box, el("ul.sr-list", {}, show.map((x) => { const li = row(x.name, `${num(x.q)} sold${x.lo == null ? "" : ` at ${priceOf(x)}`}`, x.p, 0); li.append(el("i.sr-bar", { "aria-hidden": "true" }, el("i", { style: { width: (top > 0 ? Math.max(0, (x[by] / top) * 100) : 0) + "%" } }))); return li; }), rest(r).map((x) => row(x.name, x.n && plural(x.n, "bill"), x.p, 0))),
      l.length > show.length && button(`Show all ${num(l.length)} items`, () => { const at = items.querySelectorAll("li").length; all = true; drawItems(); focusOn(items.querySelectorAll(".sr-list li")[Math.min(TOP, at)]); }), o.since && el("p.small", {}, o.since), l.length > 0 && el("p.small", {}, `${AFTER} ${RULE}`),
      unsold.length > 0 && el("details.plus", {}, el("summary", {}, `${plural(unsold.length, "item")} with 0 sold`), el("p.small", {}, unsold.slice(0, 200).join(", ") + (unsold.length > 200 ? ` and ${num(unsold.length - 200)} more` : "") + "."))].filter(Boolean));
  }
  const focusOn = (n) => { if (!n) return; n.tabIndex = -1; n.focus({ preventScroll: true }); };
  function days() {
    const wrap = el("div"), top = Math.max(0, r.best.p), put = () => wrap.replaceChildren(...[el("ul.sr-list", {}, (whole ? r.days : r.days.slice(0, MANY)).map((d) => {
      const more = el("div.sr-bills", { hidden: true }), b = el("button.sr-day", { type: "button", "aria-expanded": "false", onclick: () => flip() }, inside(`${week(d.k)} ${short(d.k)}${r.from.slice(0, 4) === r.to.slice(0, 4) ? "" : " " + d.k.slice(0, 4)}`, plural(d.n, "bill"), d.p, top));
      const flip = () => { const on = more.hidden; more.hidden = !on; b.setAttribute("aria-expanded", String(on)); on ? open.set(d.k, 1) : open.delete(d.k); if (on && !more.firstChild) fill(more, d, BILLS); }; const li = el("li", {}, b, more); if (open.has(d.k)) flip(); return li;
    })), r.days.length > MANY && !whole && button(`Show all ${num(r.days.length)} days`, () => { whole = true; put(); focusOn(wrap.querySelectorAll(".sr-list>li")[MANY]); })].filter(Boolean)); put(); return wrap;
  }
  const fill = (n, d, most) => n.replaceChildren(...[el("ul", {}, d.bills.slice(0, most).map((b) => { const p = paise(b.total), l = lines(b); return el("li", {}, el("span", {}, [`Bill ${flat(b.no) || "with no number"}`, flat(b.time), flat(b.pay) || NOPAY, flat(b.cust)].filter(Boolean).join(", "), l && el("small", {}, l.map((x) => `${num(x[1])} × ${x[0]}`).join(", "))), el("b", {}, p == null ? "No amount" : inr(p))); })), d.bills.length > most && button(`Show all ${num(d.bills.length)} bills`, () => { fill(n, d, Infinity); focusOn(n.querySelectorAll("li")[most]); })].filter(Boolean));
  async function save(kind) {
    res.hidden = true; const at = ver; pdfB.disabled = xlB.disabled = true;
    try {
      m.set(0.2, kind === "pdf" ? "Making the PDF…" : "Making the Excel file…"); await tick(); const [use, w] = [r, o], file = "sales-" + (own ? (r.from === r.to ? dmy(r.from) : `${dmy(r.from)}-to-${dmy(r.to)}`) : ym);
      const x = kind === "pdf" ? out(file + ".pdf", await (await import("./html2pdf.js")).htmlToPdf(paper(use, w), { size: [595.28, 841.89], margin: 42, labels: "en", title: `Sales, ${w.name}`, footer: "{page} / {pages}", css: CSS })) : out(file + ".xlsx", await book(use, w));
      if (at !== ver || box.hidden) return; m.done(); results(res, [x], { name: `sales, ${w.name}`, done: true, note: `${plural(use.n, "bill")}, total ${inr(use.total)}. ${kind === "pdf" ? "Press Preview to print it." : "It has lists by day, item and way of paying, and every bill."}` });
    } catch (e) { if (at === ver) m.fail(e instanceof UserError ? e : Object.assign(new UserError("The file could not be made. Try again, or choose fewer days."), { cause: e }), false); } finally { pdfB.disabled = xlB.disabled = !r.n; }
  }
  function close() { box.hidden = true; ver++; busy(false); }
  return { box, close, get shown() { return !box.hidden; }, refresh() { if (!box.hidden) draw(); },
    open() { if (box.hidden) { ym = k.today().slice(0, 7); own = false; from.value = to.value = ""; } box.hidden = false; busy(true); fresh(); plate.scrollIntoView({ block: "start" }); h.focus({ preventScroll: true }); } };
}
