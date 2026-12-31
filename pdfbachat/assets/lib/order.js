// Purchase order: what to buy from a supplier, at which rates and by when, and later what came of it.
// Part of the GST invoice page (business.js), next to the delivery challan (challan.js), whose numbering and paper it shares. Orders are kept beside the invoices as "ord", which is only there once one was made. Suppliers are read from the orders, so they never mix with the customers.
import { el, out, esc, plural, tick, uid, UserError } from "./core.js";
import { fields, results, lead, meter, busy, dialog, trackLate } from "./ui.js";
import { taken } from "./repeat.js";
import { CSS, low, num, real, series, stand, str, marked } from "./challan.js";

export const NAME = "Purchase order";
const TBC = "To be confirmed", GST = { "": "Total (INR)", extra: "Total before GST (INR)", inc: "Total with GST (INR)" }, fin = Number.isFinite, q3 = (x) => +x.toFixed(3);
export const fits = (l) => Array.isArray(l) && l.every((o) => o && typeof o.no === "string" && typeof o.sname === "string" && real(o.date) && (!o.need || real(o.need)) && Array.isArray(o.items) && o.items.every((i) => i && typeof i.name === "string" && fin(i.qty) && (i.price == null || fin(i.price)) && (i.got == null || fin(i.got))));
const POCSS = CSS + ".pg h2{font-size:27px}.po2 td{width:50%}.end{padding-top:26px}";

/** k: everything business.js lends. Gives back { box, run, res, list, due, open, refresh, sellerChanged }. */
export function orders(k) {
  const { s, inr, dmy } = k, all = () => (Array.isArray(s.ord) ? s.ord : []), key = (o) => o.id ?? o.no, byId = (o) => all().find((x) => key(x) === key(o)), next = (date) => series(all(), date, "PO", k);
  let shown = false, own = false, its = [], cur = 0, auto = "", made = "", pend = null, working = false, more = false, mute = false, pic = null, picUrl = "";
  // An empty rate stays "" here and null in the list. It is never turned into 0.
  const blankItem = () => ({ name: "", qty: "", unit: "Nos", price: "" });
  const missing = (o) => o.items.filter((i) => (i.got || 0) < i.qty), touched = (o) => o.off || o.items.some((i) => i.got), again = (o) => o.rest && all().find((x) => key(x) === o.rest && !x.off), waits = (o) => !o.off && missing(o).length > 0 && !again(o);

  /* The form */
  const F = (o) => fields(o, (v, id) => !mute && changed(id)), T = (id, label, o = {}) => ({ id, label, type: "text", ...o });
  const f1 = F([T("kind", "Document", { type: "select", options: k.kinds, def: NAME }), T("no", "Order number", { hint: "Orders have their own numbers" }), T("date", "Date", { type: "date", def: k.today() }), T("need", "Needed by", { type: "date" })]);
  const f2 = F([T("sname", "Order to", { hint: "The supplier" }), T("saddr", "Supplier’s address", { type: "area", rows: 2 })]);
  const f3 = F([T("del", "Deliver to", { type: "area", rows: 3, hint: "Leave empty for your own address" })]), f4 = F([T("gst", "The rates are", { type: "select", options: [["", "Not said on the order"], ["extra", "Without GST"], ["inc", "With GST"]] }), T("sgstin", "Supplier’s GSTIN"), T("notes", "Notes on the order", { type: "area", rows: 2 })]);
  const FS = [f1, f2, f3, f4], vals = () => Object.assign({}, ...FS.map((f) => f.val)), set = (id, v) => { mute = true; try { FS.find((f) => id in f.val).set(id, v); } finally { mute = false; } }, input = (f, i) => f.box.querySelectorAll("input,select,textarea")[i];
  const saidBox = el("div", { role: "status" }), lsaid = el("div", { role: "status" }), e2 = el("p.bad", { hidden: true, role: "alert" }), WHO = ["sname", "saddr", "sgstin"];
  /** Suppliers, the one ordered from last first. The items come from the last full order: one for "the rest" has only a part of them. */
  function suppliers() { const by = new Map(), part = new Set(all().map((o) => o.rest).filter(Boolean)), good = (o) => !o.off && !part.has(key(o)); for (const o of [...all()].reverse()) { const n = low(o.sname), x = by.get(n); if (!x) by.set(n, { who: o, last: o }); else if (!good(x.last) && good(o)) x.last = o; } return [...by.values()]; }
  const known = (name) => suppliers().find((x) => low(x.who.sname) === low(name));
  const pick = el("select", { "aria-label": "Suppliers you ordered from", onchange: () => { const x = suppliers()[+pick.value]; if (pick.value !== "" && x) fill(x.who); pick.value = ""; } }), fill = (x) => { for (const id of WHO) set(id, str(x[id])); changed("sgstin"); };
  input(f2, 0).addEventListener("change", () => { const v = vals(), x = known(v.sname); if (x && !v.saddr.trim() && !v.sgstin.trim()) fill(x.who); });
  const head = el("h2", { tabindex: "-1" }), from = el("p.ch-from"), anew = el("button.btn.ghost.small", { type: "button", onclick: () => { swap(empty(), "The form is empty again."); input(f2, 0).focus({ preventScroll: true }); } }, "Start a new one"), redo = el("button.btn.ghost.po-redo", { type: "button", hidden: true, onclick: () => redo.x && repeat(redo.x) }), link = el("div.ch-say", { hidden: true });
  const ul = el("ol.po-its"), names = el("datalist", { id: "po-names" }), sum = el("p.ch-sum", { "aria-live": "polite" }), warn = el("div", { "aria-live": "polite" }), addTo = () => { if (its.at(-1)?.name.trim()) its.push(blankItem()); show(its.length - 1); }, add = (c) => el("button.btn.ghost" + c, { type: "button", onclick: addTo }, "Add an item");
  const plus = (t, ...n) => el("details.plus", {}, el("summary", {}, t), ...n), where = plus("Deliver to another address", f3.box), extra = plus("GST and notes", f4.box, e2), { fold, sheet, fit } = stand("How the order will look", POCSS);
  const form = el("div.ch-form", {}, f1.box, pick, f2.box, redo, link, el("h3", {}, "Items"), ul, names, el("p.acts.ch-wide", {}, add(".small")), sum, warn, where, extra);
  const box = el("section.step.ch.po", { hidden: true }, head, from, saidBox, el("div.ch-two", {}, fold, form)), go = el("button.btn", { type: "button", onclick: make }, "Make the order"), m = meter({ stop: true });
  const run = el("section.step.run", { hidden: true }, el("p.acts", {}, add(".ch-phone"), go), m.box), res = el("div.plate.out", { hidden: true }), list = el("div.plate.work.ch-all", { hidden: true }), due = el("div.ch-say", { hidden: true });

  const tell = (at, text, act, bad) => { at.replaceChildren(...(text ? [el("p.ch-say" + (bad ? ".bad" : ""), {}, el("span", {}, text), act && el("button.btn.ghost.small", { type: "button", onclick: act.run }, act.label))] : [])); };
  const raw = () => { const { kind, ...v } = vals(); return { ...v, items: its.map((i) => ({ ...i })) }; }, empty = () => { const d = k.today(); return { no: next(d), date: d, items: [blankItem()] }; };
  /** What the person typed, without number and date. */
  const asOne = () => JSON.stringify([{ ...raw(), no: 0 }, k.seller()]), core = (r) => JSON.stringify([...[...WHO, "need", "del", "gst", "notes"].map((x) => str(r[x]).trim()), r.items.map((i) => [i.name, i.qty, i.unit, i.price].map(str))]), none = (r) => core(r) === core({ items: [blankItem()] });
  function load(r) {
    mute = true; try { for (const f of FS) for (const id in f.val) if (id !== "kind") f.set(id, str(r[id])); } finally { mute = false; }
    its = (r.items.length ? r.items : [blankItem()]).map((i) => ({ name: str(i.name), qty: str(i.qty), unit: str(i.unit), price: str(i.price), ...(i.old && { old: true }) }));
    cur = its.length === 1 ? 0 : -1; auto = r.no === next(r.date) ? r.no : ""; where.open = !!str(r.del).trim(); extra.open = !!(r.gst || r.sgstin || r.notes); e2.hidden = true; m.done(); draw();
  }
  /** Puts something else in the form. What was there can always be had back. of: the order this one is the rest of. */
  function swap(r, text, of = null) { const was = raw(), wasOf = pend, keep = !none(was); pend = of; res.hidden = true; load(r); tell(saidBox, text, keep && { label: "Put back what was there", run: () => { swap(was, "Put back.", wasOf); head.focus({ preventScroll: true }); } }); }
  const start = (o) => ({ ...empty(), ...Object.fromEntries([...WHO, "del", "gst"].map((x) => [x, o[x]])) }), toForm = (i) => { box.scrollIntoView({ block: "start" }); if (i == null) head.focus({ preventScroll: true }); else focusOn(i, "qty"); };
  /** The items of the last order, with empty quantities. Those left empty are not ordered. */
  function repeat(o) { swap({ ...start(o), items: o.items.map((i) => ({ ...i, qty: "", old: true })) }, `The items and rates are from ${o.no} of ${dmy(o.date)}. Type the quantities. An item left without one is not ordered.`); toForm(0); }
  function rest(o) { const l = missing(o); if (l.length) { swap({ ...start(o), items: l.map((i) => ({ ...i, qty: q3(i.qty - (i.got || 0)) })) }, `What did not come with ${o.no} is in the form. Check it, then make the order.`, { id: key(o), no: o.no, who: low(o.sname) }); toForm(); } }
  function changed(id) {
    const v = vals();
    if (id === "kind" && v.kind !== NAME) { set("kind", NAME); return close(v.kind); }
    if (id === "date" && auto && v.no === auto && real(v.date)) set("no", (auto = next(v.date)));
    if (id === "sgstin") { const g = v.sgstin.trim(), bad = g.length > 14 && k.gstin(g); e2.hidden = !bad; e2.textContent = bad || ""; }
    paint();
  }
  const skip = (i) => i.old && !i.qty.trim(), usable = () => its.filter((i) => i.name.trim() && !skip(i)), clean = (i) => ({ name: i.name.trim(), qty: num(i.qty) || 0, unit: i.unit.trim(), price: i.price.trim() && !isNaN(num(i.price)) ? num(i.price) : null });
  const focusOn = (i, f) => { const x = ul.children[i]?.querySelector(`[data-k=${f}]`); if (!x) return; if (!x.offsetParent) return show(i, f); x.focus({ preventScroll: true }); x.select(); x.scrollIntoView({ block: "center", behavior: "auto" }); };
  /** On a phone one item is open and the others are one line with their quantity. On a wide screen all fields stand in a table. The styles choose. */
  function draw() {
    ul.replaceChildren(...its.map((it, i) => {
      const line = el("small"), title = el("b"), face = () => { title.textContent = it.name.trim() || `Item ${i + 1}`; line.textContent = [it.unit.trim(), it.price.trim() ? (isNaN(num(it.price)) ? it.price : `₹${inr(num(it.price))} each`) : "no rate"].filter(Boolean).join(", "); };
      const c = (f, lab, n) => { const x = el("input", { type: "text", value: it[f], autocomplete: "off", inputmode: n ? "decimal" : null, list: f === "name" ? "po-names" : null, enterkeyhint: "next", "data-k": f, "aria-label": `${lab}, ${f !== "name" && it.name.trim() ? it.name.trim() : "item " + (i + 1)}`, oninput: () => { it[f] = x.value; face(); paint(); }, onchange: () => f === "name" && recall(it, i), onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); onward(it, i, f); } } }); const l = el("label.po-" + f, {}, el("span", {}, lab), x); return n ? marked(l, x) : l; };
      const off = el("button.ib", { type: "button", "aria-label": `Remove item ${i + 1}`, disabled: its.length < 2, onclick: () => { const [x] = its.splice(i, 1); cur = -1; draw(); tell(saidBox, `“${x.name.trim() || "Item " + (i + 1)}” removed.`, { label: "Put it back", run: () => { its.splice(i, 0, x); tell(saidBox); show(i); } }); saidBox.querySelector("button").focus({ preventScroll: true }); saidBox.scrollIntoView({ block: "nearest" }); } }, "×");
      face(); return el("li" + (i === cur ? ".now" : ""), {}, el("button.ch-line", { type: "button", "aria-label": `Change ${it.name.trim() || "item " + (i + 1)}`, onclick: () => show(i) }, title, line), c("name", "Item"), c("qty", "Quantity", 1), c("unit", "Unit"), c("price", "Agreed rate", 1), off);
    })); paint();
  }
  function show(i, f = "name") { cur = i; draw(); focusOn(i, f); }
  /** Enter, or Next on a phone keyboard: from quantity to quantity, and at the last item on to its rate or a new item. */
  function onward(it, i, f) {
    const last = i === its.length - 1; if (f === "name") return it.name.trim() || !last || !i ? focusOn(i, "qty") : go.focus(); if (f === "unit") return focusOn(i, "price");
    if (!last) return focusOn(i + 1, "qty"); if (f === "qty" && !it.price.trim() && !it.old) return focusOn(i, "price"); f === "price" && it.name.trim() && !it.old ? addTo() : go.focus();
  }
  /** An item bought from this supplier before brings its unit and rate. The prices of the invoices are never used here. */
  function recall(it, i) {
    if (!it.name.trim() || it.price.trim() || it.unit.trim() !== "Nos") return; const who = low(vals().sname), o = [...all()].reverse().find((x) => !x.off && low(x.sname) === who && x.items.some((y) => low(y.name) === low(it.name))), y = o?.items.find((z) => low(z.name) === low(it.name)); if (!y || (y.price == null && low(y.unit) === "nos")) return;
    it.unit = str(y.unit); it.price = str(y.price); for (const f of ["unit", "price"]) ul.children[i].querySelector(`[data-k=${f}]`).value = it[f]; paint(); tell(saidBox, `The unit${y.price == null ? "" : " and rate"} of “${it.name.trim()}” ${y.price == null ? "is" : "are"} from ${o.no} of ${dmy(o.date)}.`);
  }

  /** The order on paper. The total is only there when every rate is. */
  function page(A, v, use, logo, of) {
    const h = (x) => esc(str(x).trim()), br = (x) => h(x).replace(/\n/g, "<br>"), n = (x) => `<td class="n">${x}</td>`, some = use.some((x) => x.price != null), { lines, t } = sums(use), row = (a, x) => (x ? `${a}: ${x}<br>` : "");
    return `<div class="pg"><table class="top"><tr><td>${logo ? `<img src="${logo}" style="max-height:60px;max-width:170px"><br>` : ""}<h1>${h(A.name)}</h1>${[br(A.addr), h(A.contact), A.gstin && `<b>GSTIN: ${h(A.gstin).toUpperCase()}</b>`].filter(Boolean).join("<br>")}</td><td style="text-align:right"><h2>PURCHASE ORDER</h2>${str(v.no).trim() ? `<b>No. ${h(v.no)}</b><br>` : ""}${row("Date", v.date && h(dmy(v.date)))}${v.need ? `<b>Needed by: ${h(dmy(v.need))}</b><br>` : ""}${row("Rest of order", of && h(of))}</td></tr></table>
<div class="to"><table class="po2"><tr><td><b>Order to</b><br><b>${h(v.sname)}</b><br>${br(v.saddr)}${str(v.saddr).trim() ? "<br>" : ""}${row("GSTIN", h(v.sgstin).toUpperCase())}</td><td><b>Deliver to</b><br>${str(v.del).trim() ? br(v.del) : `<b>${h(A.name)}</b><br>${br(A.addr)}`}</td></tr></table></div>
<table class="it"><thead><tr><th style="width:34px">#</th><th>Item</th><th class="n">Quantity</th><th class="n">Rate</th>${some ? '<th class="n">Amount</th>' : ""}</tr></thead><tbody>${lines.map((x, i) => `<tr><td>${i + 1}</td><td>${h(x.name)}</td>${n(`${h(x.qty || "")} ${h(x.unit)}`)}${n(x.price == null ? TBC : inr(x.price))}${some ? n(x.price == null ? "" : inr(x.taxable)) : ""}</tr>`).join("")}</tbody></table>
${t ? `<table class="tot"><tr class="g"><td><b>${GST[v.gst] || GST[""]}</b></td><td class="n"><b>${inr(t.total)}</b></td></tr></table>` : ""}${lines.length ? `<p>${plural(lines.length, "item")}.${v.gst === "extra" ? " Rates are without GST." : v.gst === "inc" ? " Rates are with GST." : ""}</p>` : ""}${str(v.notes).trim() ? `<p>${br(v.notes)}</p>` : ""}
<div class="end"><p><b>Please confirm the rates and date.</b></p><div class="sg">For <b>${h(A.name)}</b><br><br><br>Authorised signatory</div></div></div>`;
  }
  /** t is null unless every item has a rate. */
  const sums = (use) => { const { lines, t } = k.tally(use, { noTax: true, round: false }); return { lines, t: use.length && use.every((x) => x.price != null) ? t : null }; };
  const ofNo = (v) => (pend && low(v.sname) === pend.who ? pend.no : "");
  const notes = (use, done) => { const n = use.filter((x) => x.price == null).length, l = its.filter((i) => i.name.trim() && skip(i)).length; return [n && `${plural(n, "item")} ${n === 1 ? "has" : "have"} no rate. The order ${done ? "says" : "will say"} rate to be confirmed.`, l && `${plural(l, "item")} from last time ${l === 1 ? "has" : "have"} no quantity and ${done ? (l === 1 ? "was" : "were") : "will be"} left off.`].filter(Boolean); };
  function paint() {
    if (!shown) return; if (!working) m.done(); const v = vals(), A = k.seller(), use = usable().map(clean), { t } = sums(use), odd = usable().some((i) => (i.price.trim() && isNaN(num(i.price))) || !(num(i.qty) > 0));
    if (A.logo !== pic) { if (picUrl) URL.revokeObjectURL(picUrl); pic = A.logo; picUrl = pic ? URL.createObjectURL(pic) : ""; if (picUrl) { const i = new Image(); i.onload = fit; i.src = picUrl; } }
    sheet.innerHTML = page(A, v, use, picUrl, ofNo(v)); fit();
    sum.hidden = !t || odd; sum.replaceChildren(el("b", {}, t ? `${GST[v.gst].replace(" (INR)", "")} ₹${inr(t.total)}` : ""));
    const w = [...notes(use), use.length > 0 && !v.del.trim() && !str(A.addr).trim() && "There is no delivery address yet, only your name."].filter(Boolean), said = w.join("|"); if (warn.said !== said) { warn.said = said; warn.replaceChildren(...w.map((x) => el("p.po-warn", {}, x))); }
    const x = v.sname.trim() ? known(v.sname) : suppliers()[0]; redo.x = its.some((i) => i.name.trim()) ? null : x?.last; redo.hidden = !redo.x; redo.textContent = redo.x ? `Order again from ${redo.x.sname}` : "";
    link.hidden = !pend; const lt = pend?.no; if (link.said !== lt) { link.said = lt; link.replaceChildren(...(pend ? [el("span", {}, `This is the rest of ${pend.no}.`), el("button.btn.ghost.small", { type: "button", onclick: () => { pend = null; paint(); head.focus({ preventScroll: true }); } }, "Make it a separate order")] : [])); }
    anew.hidden = none(raw()); from.replaceChildren(own ? "" : el("span", {}, "From ", el("b", {}, A.name)), own ? "" : el("button.btn.ghost.small", { type: "button", onclick: () => { own = true; stage(); paint(); k.toSeller(); } }, "Change your details"), anew); head.textContent = own ? `2. ${NAME}` : NAME;
  }
  const stage = () => { k.steps.forEach((n) => (n.hidden = shown)); k.first.hidden = shown && !own; k.root.classList.toggle("ch-on", shown); box.hidden = run.hidden = list.hidden = !shown; if (!shown) res.hidden = true; busy(true); };
  function open() {
    shown = true; k.fresh(); own = !!k.wrongA(k.seller()); stage(); if (!its.length) load(empty()); else { const v = vals(); if (auto && v.no === auto) set("no", (auto = next(v.date))); draw(); }
    refresh(); input(f1, 0).focus({ preventScroll: true }); (own ? k.first : box).scrollIntoView({ block: "nearest" });
  }
  function close(kind) { shown = false; stage(); refresh(); k.kind(kind); }

  /** What is in the way, and where. */
  function wrong(A, v) {
    const no = k.wrongA(A), at = (f, i, d) => () => { if (d) d.open = true; input(f, i).focus(); };
    if (no) return [no, () => { own = true; stage(); paint(); k.toSeller(); }];
    if (!v.sname.trim()) return ["Enter who the order goes to.", at(f2, 0)];
    if (!real(v.date)) return ["Choose the date.", at(f1, 2)];
    if (v.need && !real(v.need)) return ["Choose the needed by date again, or leave it empty.", at(f1, 3)];
    if (v.need && v.need < v.date) return ["The needed by date is before the date of the order.", at(f1, 3)];
    for (const [i, x] of its.entries()) {
      const n = `“${x.name.trim()}”`, to = (f) => () => focusOn(i, f); if (!x.name.trim()) { if (x.price.trim() || x.qty.trim()) return [`Item ${i + 1} has no name.`, to("name")]; continue; }
      if (!skip(x) && !(num(x.qty) > 0)) return [`Type the quantity of ${n} as a number, such as 12 or 2.5. The unit has its own box.`, to("qty")];
      if (!skip(x) && x.price.trim() && isNaN(num(x.price))) return [`Type the rate of ${n} as a number, or leave it empty.`, to("price")];
    }
    if (!usable().length) return its.some(skip) ? ["Type the quantity of at least one item.", () => focusOn(0, "qty")] : ["Add at least one item with a name.", () => focusOn(0, "name")];
    const g = k.gstin(v.sgstin); if (g) return ["Supplier’s GSTIN: " + g, at(f4, 1, extra)];
    const b = k.badNo(v.no.trim()); if (b) return [b, at(f1, 1)];
  }
  async function pdfOf(A, v, use, of) {
    m.set(0.2, "Making the PDF…"); await tick(); const logo = A.logo ? await k.dataUrl(A.logo) : "", { htmlToPdf } = await import("./html2pdf.js");
    return htmlToPdf(page(A, v, use, logo, of), { size: [595.28, 841.89], margin: 36, labels: "en", title: `${NAME} ${v.no}`, footer: `${NAME} ${v.no}`, css: POCSS });
  }
  /** Orders go by message, so where the browser can share a file, that button comes first. */
  function give(v, pdf, note) {
    res.used = asOne(); results(res, [out(v.no.replace(/\//g, "-") + ".pdf", pdf)], { name: `purchase order ${v.no}`, note }); const l = [...res.querySelectorAll(".acts .btn")], sh = l.find((b) => b.textContent === "Share"), dl = l.find((b) => b.textContent === "Download");
    if (sh && dl) { lead(res, sh); dl.before(sh); }
    const h = res.querySelector(".verdict"); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
  }
  const lock = (on) => { working = go.disabled = box.inert = list.inert = on; };
  async function make() {
    if (working) return; const A = { ...k.seller() }, v = vals(), no = wrong(A, v); if (no) { no[1](); return m.fail(new UserError(no[0]), false); }
    k.fresh(); for (const x of ["no", "sname"]) v[x] = v[x].trim(); m.done();
    // The number shown was free when it was given; another tab may have used it since.
    if (auto && v.no === auto) set("no", (v.no = auto = next(v.date)));
    let hit = taken(v.no, v.date, all()), over = null; const nx = next(v.date);
    if (hit) {
      const shut = touched(hit), how = await dialog("This number is in your list", el("p", {}, `${hit.no} is the order to ${hit.sname} of ${dmy(hit.date)}. ${hit.off ? "It was cancelled, and its number is not given again." : shut ? "Goods have come for it, so it stays as it is." : "Replace it with this one, or give this one the next free number? If the first one was sent, send the new one too."}`), [!shut && { label: "Replace it", value: () => "over" }, { label: `Use ${nx}`, ghost: !shut, value: () => "next" }, { label: "Go back", ghost: true, value: () => null }].filter(Boolean));
      if (!how) return; if (how === "next") set("no", (v.no = auto = nx)); else over = key(hit);
    } else if (made === core(raw()) && !(await dialog("Make another one?", el("p", {}, `This order was already made. ${v.no} would be a second one for the same goods.`), [{ label: "Make another", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return;
    const use = usable().map(clean), said = notes(use, true), of = pend; lock(true); res.hidden = true;
    try {
      const pdf = await pdfOf(A, v, use, ofNo(v)); m.set(0.95, "Saving…"); await tick();
      // Only now is the number used: a stopped or failed one leaves the list as it was.
      k.fresh(); const l = all(), at = over == null ? -1 : l.findIndex((o) => key(o) === over);
      if (at >= 0 && touched(l[at])) throw new UserError(`${v.no} was changed in another tab just now, so it was not replaced. Give this order another number.`);
      if (at < 0 && taken(v.no, v.date, l)) { set("no", (auto = next(v.date))); throw new UserError(`Another tab used ${v.no} just now, so this one has the next number. Press the button again.`); }
      const { kind, ...o } = v, x = { id: at < 0 ? uid() : key(l[at]), ...(at >= 0 && l[at].rest && { rest: l[at].rest }), ...o, sgstin: v.sgstin.trim().toUpperCase(), items: use };
      s.ord = (at < 0 ? [...l, x] : l.map((y, i) => (i === at ? x : y))).map((y) => { if (of && key(y) === of.id && y !== x) return { ...y, rest: x.id }; if (y.rest !== x.id) return y; const { rest: _, ...z } = y; return z; });
      s.seller = { name: A.name, addr: A.addr, gstin: A.gstin, state: A.state, contact: A.contact, bank: A.bank, notes: s.seller.notes };
      const kept = k.save(); m.done(); pend = null; made = core(raw()); tell(saidBox); own = false; stage(); k.saved(); refresh();
      give(v, pdf, [kept ? "Saved in the list of orders below. When the goods come, tick them there." : "This browser did not save the list. Download what was made now, and note the number yourself.", ...said].join(" "));
      set("no", (auto = next(v.date))); paint();
    } catch (e) { m.fail(e, false, { say: "Stopped. Nothing was saved and no number was used up." }); } finally { lock(false); }
  }

  /* The list, and what came */
  const save = (text, act) => { const ok = k.save(); refresh(); k.saved(); tell(lsaid, ok ? text : "This browser did not save that change.", ok && act, !ok); lsaid.querySelector("button")?.focus({ preventScroll: true }); lsaid.scrollIntoView({ block: "nearest" }); };
  const edit = (x, f) => { k.fresh(); const y = byId(x); if (y) s.ord = all().map((z) => (z === y ? f(y) : z)); return !!y; }, sig = (o) => JSON.stringify(o.items.map((i) => [i.name, i.qty, i.unit]));
  const state = (o) => { const n = o.items.length, m = missing(o).length, some = o.items.filter((i) => i.got).length, r = again(o); return o.off ? "Cancelled" : !m ? "All came" : (some ? (n - m ? `${n - m} of ${plural(n, "item")} came` : "Came in part") : r ? "Did not come" : "Not here yet") + (r ? `, rest in ${r.no}` : ""); };
  async function came(x) {
    const err = el("p.bad", { hidden: true, role: "alert" }), rows = x.items.map((i) => { const n = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: i.got ? str(i.got) : "", "aria-label": `How many came, ${i.name}`, oninput: () => { ck.checked = num(n.value) >= i.qty; } }), ck = el("input", { type: "checkbox", checked: (i.got || 0) >= i.qty, onchange: () => { n.value = ck.checked ? str(i.qty) : ""; } }); return { i, n, ck }; }), r = again(x);
    const read = () => { const g = rows.map(({ n }) => (n.value.trim() ? num(n.value) : 0)), bad = g.findIndex(isNaN); if (bad < 0) return g; err.textContent = `Type how many of “${rows[bad].i.name}” came as a number.`; err.hidden = false; rows[bad].n.focus(); return false; };
    const v = await dialog("What came?", el("div", {}, el("p", {}, `${x.no}, ${x.sname}. Tick what came in full. If only a part came, type how many.${r ? ` The rest was ordered in ${r.no}.` : ""}`), el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { for (const { i, n, ck } of rows) { ck.checked = true; if (!(num(n.value) >= i.qty)) n.value = str(i.qty); } } }, "All of it came")), el("ul.po-came", {}, rows.map(({ i, n, ck }) => el("li", {}, el("label", {}, ck, el("span", {}, el("b", {}, i.name), el("small", {}, `${i.qty} ${str(i.unit)} ordered`))), n))), err),
      [{ label: "Save", value: () => { const g = read(); return g && { g }; } }, !r && { label: "Save and order the rest", ghost: true, value: () => { const g = read(); return g && { g, rest: true }; } }, { label: "Go back", ghost: true, value: () => null }].filter(Boolean)); if (!v) return;
    const put = (g) => edit(x, (y) => ({ ...y, items: y.items.map(({ got, ...i }, j) => ({ ...i, ...(g[j] > 0 && { got: g[j] }) })) })), was = x.items.map((i) => i.got || 0); k.fresh(); const now = byId(x);
    if (!now || sig(now) !== sig(x)) { refresh(); return tell(lsaid, `${x.no} was changed in another tab, so nothing was ticked. Open it again.`, null, true); }
    put(v.g); const y = byId(x); save(missing(y).length ? `Saved what came with ${x.no}.` : `All of ${x.no} came.`, { label: "Undo", run: () => { put(was); save(`${x.no} is as it was before.`); } }); if (v.rest && !y.off) rest(y);
  }
  async function reprint(x) {
    const A = { ...k.seller() }, no = k.wrongA(A); if (no) { own = true; stage(); paint(); k.toSeller(); return m.fail(new UserError(no), false); }
    if (working) return; lock(true); res.hidden = true; const of = all().find((y) => y.rest === key(x)); try { const pdf = await pdfOf(A, x, x.items, of && low(of.sname) === low(x.sname) ? of.no : ""); m.done(); give(x, pdf, `${x.no} again, as it was ordered. Your own details are as they are now.`); } catch (e) { m.fail(e, false); } finally { lock(false); }
  }
  function row(o) {
    const b = (t, f, g = true) => el("button.btn.small" + (g ? ".ghost" : ""), { type: "button", "aria-label": `${t}, ${o.no}`, onclick: () => { k.fresh(); const x = byId(o); if (x) f(x); else refresh(); } }, t), w = waits(o), some = o.items.some((i) => i.got), t = sums(o.items).t, un = ({ off, ...x }) => x;
    return el("li", {}, el("div", {}, el("b", {}, o.no), el("span", {}, `${dmy(o.date)}, ${o.sname}`), el("small", {}, [str(o.items[0]?.name) + (o.items.length > 1 ? ` and ${o.items.length - 1} more` : ""), t && `₹${inr(t.total)}`, w && o.need && `needed by ${dmy(o.need)}`].filter(Boolean).join(", "))), el("p.ch-st" + (o.off || w ? "" : ".ok"), {}, state(o)), el("div.ch-do", {},
      w && some && b("Order the rest", rest, false), !o.off && b("What came?", came, !w || some), b("Order again", repeat),
      el("details.plus", {}, el("summary", { "aria-label": `More for ${o.no}` }, "More"), el("p.acts", {},
        !touched(o) && b("Change it", (x) => { const p = all().find((y) => y.rest === key(x)); swap(x, `${x.no} is in the form. Making it again takes the place of the first one.`, p && { id: key(p), no: p.no, who: low(p.sname) }); auto = ""; toForm(); }),
        !o.off && b("Make the PDF again", reprint),
        o.off ? b("Not cancelled after all", (x) => { edit(x, un); save(`${x.no} counts again.`); }) : b("Cancel the order", (x) => { edit(x, (y) => ({ ...y, off: true })); save(`${x.no} is cancelled here and stays in the list, so its number is not given again. Tell ${x.sname} yourself.`, { label: "Undo", run: () => { edit(x, un); save(`${x.no} counts again.`); } }); })))));
  }
  /** Called when the list or the business details change. */
  function refresh() {
    const l = all(), n = l.filter(waits).length, cap = more ? l.length : 8, who = suppliers(); due.hidden = !n; due.replaceChildren(el("span", {}, `${plural(n, "purchase order")} still to come.`), el("button.btn.ghost.small", { type: "button", onclick: () => { open(); list.scrollIntoView({ block: "start" }); list.querySelector("h2").focus({ preventScroll: true }); } }, "See the orders"));
    if (!shown) return; if (auto && vals().no === auto && auto !== next(vals().date)) set("no", (auto = next(vals().date)));
    pick.hidden = !who.length; pick.replaceChildren(el("option", { value: "" }, "Fill in a supplier you ordered from…"), ...who.map((x, i) => el("option", { value: String(i) }, x.who.sname)));
    // Only the names of what was sold are offered here, never the prices.
    const seen = new Map(); for (const x of [...l, ...(s.chal || []), ...s.reg.map((r) => r.full)].reverse()) for (const i of (Array.isArray(x?.items) && x.items) || []) { const t = str(i?.name).trim(); if (t && !seen.has(low(t))) seen.set(low(t), t); } names.replaceChildren(...[...seen.values()].slice(0, 300).map((v) => el("option", { value: v })));
    list.replaceChildren(el("section.step", {}, el("h2", { tabindex: "-1" }, "Orders made in this browser"), lsaid, el("p.small", {}, l.length ? `${plural(l.length, "order")}, ${n || "none"} still to come. Clearing browser data removes this list, so back it up often.` : "None yet. Each one you make is listed here, and you can tick what came."),
      l.length > 0 && el("ul.ch-list", {}, l.slice(-cap).reverse().map(row)), l.length > cap && el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { more = true; refresh(); list.querySelectorAll(".ch-list>li")[8]?.querySelector("button").focus({ preventScroll: true }); } }, `Show all ${l.length}`)),
      l.length > 0 && el("p.small", {}, "The backup holds your orders, invoices, challans and customers."), el("p.acts", {}, l.length > 0 && k.backB(), k.restB())));
    paint();
  }
  addEventListener("storage", (e) => { if (e.key === k.KEY && e.newValue && !working) { k.fresh(); refresh(); } });
  trackLate(res, k.root, asOne); return { box, run, res, list, due, open, refresh, sellerChanged: () => shown && paint() };
}
