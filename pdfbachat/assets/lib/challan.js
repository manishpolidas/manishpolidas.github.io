// Delivery challan: a numbered note that goes with the goods, and can become an invoice later.
// Part of the GST invoice page (business.js), which lends its business details, customers, tax sums and saving. Challans are kept beside the invoices as "chal", which is only there once one was made.
import { el, out, esc, plural, tick, uid, UserError } from "./core.js";
import { fields, results, meter, busy, dialog, trackLate } from "./ui.js";
import { nextNo, taken } from "./repeat.js"; // what is exported besides NAME, fits and challans is for order.js
import { numberOf, watch } from "./amount.js";

export const NAME = "Delivery challan";
const COPIES = ["Copy for the receiver", "Copy for the transporter", "Copy for us"], BILLS = /^(Tax invoice|Bill of supply|Export invoice)$/, WHY = ["Sale", "Job work", "On approval", "Return", "Other"];
export const real = (d) => /^\d{4}-\d\d-\d\d$/.test(d || "") && !isNaN(Date.parse(d)), str = (v) => (v == null ? "" : String(v)), low = (v) => str(v).trim().toLowerCase();
/** What was typed as a number. NaN when it is not one, so that "12 boxes" is asked about and never read as 12. */
export const num = (v) => numberOf(v) ?? NaN, val0 = (v) => num(v) || 0;
/** A discount, which may be typed with its sign. */
const PC = { cur: "", unit: "%" }, pct = (v) => numberOf(v, PC) ?? NaN;
/** Marks a number box of an item that cannot be read. l: its label, n: the box. */
export const marked = (l, n, how = {}, ok) => { watch(l, n, how, ok).look(true); return l; };
export const fits = (l) => Array.isArray(l) && l.every((c) => c && typeof c === "object" && typeof c.no === "string" && real(c.date) && Array.isArray(c.items) && c.items.every((i) => i && typeof i === "object"));

/* ---------- The paper ---------- */
export const CSS = `.pg{font:13px/1.45 Arial,Helvetica,sans-serif;color:#17130F;overflow-wrap:anywhere}.pg *{box-sizing:border-box}.pg h1{font-size:21px;line-height:1.2;margin:4px 0}.pg h2{font-size:20px;line-height:1.2;margin:0 0 6px}.pg p{margin:10px 0 0}.pg table{width:100%;border-collapse:collapse}.pg td,.pg th{vertical-align:top;text-align:left}.pg .n{text-align:right}.top td{width:50%;padding:0}.cp{margin:0 0 8px;font-weight:bold;text-align:right}.to{border-top:2px solid #17130F;margin:14px 0;padding-top:8px}.to td{padding:0 12px 0 0}
.it{font-size:15px}.it th{border-bottom:2px solid #17130F;padding:7px 6px}.it td{border-bottom:1px solid #D9D0C0;padding:9px 6px}.it.v{font-size:13px}.it.v td{padding:7px 6px}.pg .tot{width:270px;margin:10px 0 0 auto}.tot td{padding:3px 6px}.g td{border-top:2px solid #17130F}.end{break-inside:avoid;padding-top:20px}.bx td{border:1.5px solid #17130F;padding:6px 8px;font-weight:bold}.sg{margin-top:18px;text-align:right}`;
const boxes = `<table class="bx"><tr><td style="width:66%;height:78px">Received by</td><td style="height:78px">Date</td></tr><tr><td colspan="2" style="height:92px">Items short or damaged</td></tr></table>`;

/** The next number of a list's own series: it follows the last one made. Invoice numbers are never looked at. */
export function series(all, date, pre, k) {
  const l = all.filter((c) => real(c.date)), last = l.at(-1), day = real(date) ? date : k.today(), x = last && nextNo(last, day, l);
  if (x && !x.none) return x.no || (/(20)?\d\d[-/]?(20)?\d\d/.test(last.no) && x.ask.anew) || x.ask.on;
  let n = 1, no; do no = `${pre}/${k.fy(day)}/${String(n++).padStart(4, "0")}`; while (taken(no, day, l)); return no;
}
/** The paper beside the form: what is put in sheet shows as an A4 page at the size there is room for. */
export function stand(label, css) {
  const wide = matchMedia("(min-width:900px)"), host = el("div.ch-host", { role: "img", "aria-label": label }), paper = el("div.ch-paper", {}, host), fold = el("details.plus.ch-side", { open: wide.matches }, el("summary", {}, "See the paper"), paper), sh = host.attachShadow({ mode: "open" });
  sh.innerHTML = `<style>:host{all:initial;display:block}.sheet{width:794px;min-height:1123px;padding:48px;box-sizing:border-box;background:#fff;transform-origin:0 0}${css}</style><div class="sheet"></div>`; const sheet = sh.lastChild;
  const fit = () => { const w = paper.clientWidth - 24; if (w < 1) return; const z = Math.min(1, w / 794, wide.matches ? Math.max(0.35, (innerHeight - 150) / 1123) : 1); sheet.style.transform = `scale(${z})`; host.style.width = 794 * z + "px"; host.style.height = sheet.offsetHeight * z + "px"; };
  new ResizeObserver(fit).observe(paper); wide.addEventListener?.("change", () => { fold.open = wide.matches; }); return { fold, sheet, fit };
}

/** k: everything business.js lends. Gives back { box, run, res, list, strip, due, open, close, refresh, look, ok, on, mark }. */
export function challans(k) {
  const { s, inr, rated, dmy } = k, all = () => (Array.isArray(s.chal) ? s.chal : []);
  let shown = false, own = false, its = [], cur = 0, auto = "", made = "", pend = null, working = false, more = false, mute = false, pic = null, picUrl = "";
  const blankItem = () => ({ name: "", hsn: "", qty: "1", unit: "Nos", price: "", disc: "", rate: its.at(-1)?.rate ?? 18 });
  const next = (date) => series(all(), date, "DC", k);

  /* The form */
  const F = (o) => fields(o, (v, id) => !mute && changed(id)), T = (id, label, o = {}) => ({ id, label, type: "text", ...o });
  const f1 = F([T("kind", "Document", { type: "select", options: k.kinds, def: NAME }), T("no", "Number", { hint: "Challans have their own numbers" }), T("date", "Date", { type: "date", def: k.today() })]);
  const f2 = F([T("bname", "Send to"), T("baddr", "Address", { type: "area", rows: 2 })]), f3 = F([T("bgstin", "Their GSTIN", { hint: "For business customers" }), T("pos", "Place of supply", { type: "select", options: [...k.stOpts, ["96", "Outside India"]], def: k.seller().state })]);
  const f4 = F([T("why", "Why it is sent", { type: "select", options: WHY.map((w) => [w, w]) }), T("other", "The reason, in your words", { show: (o) => o.why === "Other" })]);
  const f5 = F([T("val", "Show values", { type: "check", hint: "Rates typed here are also used for the invoice" }), T("inc", "Prices include GST", { type: "check", show: (o) => o.val && !!k.seller().gstin })]);
  const f6 = F([T("veh", "Vehicle number"), T("by", "Transporter"), T("driver", "Driver’s name"), T("phone", "Driver’s phone")]), f7 = F([T("notes", "Notes on the challan", { type: "area", rows: 2 }), T("three", "Three copies", { type: "check", hint: "For the receiver, for the transporter, for us" })]);
  const FS = [f1, f2, f3, f4, f5, f6, f7], vals = () => Object.assign({}, ...FS.map((f) => f.val)), set = (id, v) => { mute = true; try { FS.find((f) => id in f.val).set(id, v); } finally { mute = false; } }, input = (f, i) => f.box.querySelectorAll("input,select,textarea")[i];
  const e2 = el("p.bad", { hidden: true, role: "alert" }), saidBox = el("div", { role: "status" }), lsaid = el("div", { role: "status" });
  const pick = el("select", { "aria-label": "Saved customers", onchange: () => { const x = s.buyers[+pick.value]; if (pick.value !== "" && x) fill(x); pick.value = ""; } });
  const fill = (x) => { for (const id of ["bname", "baddr", "bgstin", "pos"]) set(id, str(x[id]) || (id === "pos" ? k.seller().state : "")); changed(); };
  // A name typed in full brings the saved address and GSTIN, as long as nothing else was typed.
  input(f2, 0).addEventListener("change", () => { const v = vals(), x = s.buyers.find((b) => low(b.bname) === low(v.bname)); if (x && !v.baddr.trim() && !v.bgstin.trim()) fill(x); });
  const head = el("h2", { tabindex: "-1" }), from = el("p.ch-from"), anew = el("button.btn.ghost.small", { type: "button", onclick: () => { swap(empty(), "The form is empty again."); input(f2, 0).focus({ preventScroll: true }); } }, "Start a new one");
  const ul = el("ol.ch-its"), sum = el("p.ch-sum", { "aria-live": "polite" }), addTo = () => { if (its.at(-1)?.name.trim()) its.push(blankItem()); show(its.length - 1, 0); }, add = (c) => el("button.btn.ghost" + c, { type: "button", onclick: addTo }, "Add an item");
  const plus = (t, ...n) => el("details.plus", {}, el("summary", {}, t), ...n), who = plus("Their GSTIN and place of supply", f3.box, e2), car = plus("Vehicle and driver", f6.box);
  const { fold, sheet, fit } = stand("How the challan will look", CSS);
  const form = el("div.ch-form", {}, f1.box, pick, f2.box, who, f4.box, el("h3", {}, "Items"), ul, el("p.acts.ch-wide", {}, add(".small")), f5.box, sum, car, f7.box, el("p.note", {}, "Check with your accountant what your goods need. This is not an e-way bill."));
  const box = el("section.step.ch", { hidden: true }, head, from, saidBox, el("div.ch-two", {}, form, fold)), go = el("button.btn", { type: "button", onclick: make }, "Make the challan"), m = meter({ stop: true });
  const run = el("section.step.run", { hidden: true }, el("p.acts", {}, add(".ch-phone"), go), m.box), res = el("div.plate.out", { hidden: true }), list = el("div.plate.work.ch-all", { hidden: true }), strip = el("div.ch-say", { hidden: true, role: "status" }), due = el("div.ch-say", { hidden: true });

  const tell = (where, text, act, bad) => { where.replaceChildren(...(text ? [el("p.ch-say" + (bad ? ".bad" : ""), {}, el("span", {}, text), act && el("button.btn.ghost.small", { type: "button", onclick: act.run }, act.label))] : [])); };
  const raw = () => { const { kind, ...v } = vals(); return { ...v, items: its.map((i) => ({ ...i })) }; }, empty = () => { const d = k.today(); return { no: next(d), date: d, pos: k.seller().state, why: WHY[0], items: [{ ...blankItem(), rate: 18 }] }; };
  /** What the person typed, without number and date. */
  const asOne = () => JSON.stringify([{ ...raw(), no: 0 }, k.seller()]), core = (r) => JSON.stringify([...["bname", "baddr", "bgstin", "why", "other", "veh", "by", "driver", "phone", "notes"].map((x) => str(r[x]).trim()), !!r.val, r.items.map((i) => [i.name, i.qty, i.unit, i.price, i.hsn, i.disc, i.rate].map(str))]), none = (r) => core(r) === core({ why: WHY[0], items: [{ ...blankItem(), rate: r.items[0]?.rate }] });
  function load(r) {
    mute = true; try { for (const f of FS) for (const id in f.val) if (id !== "kind") f.set(id, typeof f.val[id] === "boolean" ? !!r[id] : str(r[id]) || (id === "why" ? WHY[0] : id === "pos" ? k.seller().state : "")); } finally { mute = false; }
    its = (r.items.length ? r.items : [blankItem()]).map((i) => ({ ...blankItem(), ...i, name: str(i.name), hsn: str(i.hsn), unit: str(i.unit), qty: str(i.qty), price: i.price === 0 && !r.val ? "" : str(i.price), disc: i.disc === 0 ? "" : str(i.disc), rate: +i.rate || 0 }));
    cur = its.length === 1 ? 0 : -1; auto = r.no === next(r.date) ? r.no : ""; who.open = !!r.bgstin; car.open = !!(r.veh || r.by || r.driver || r.phone); e2.hidden = true; m.done(); draw();
  }
  /** Puts something else in the form. What was there can always be had back, and so can what replaced it. */
  function swap(r, text) { const was = raw(), keep = !none(was); load(r); tell(saidBox, text, keep && { label: "Put back what was there", run: () => { swap(was, "Put back."); head.focus({ preventScroll: true }); } }); }
  function changed(id) {
    const v = vals();
    if (id === "kind" && v.kind !== NAME) { set("kind", NAME); return close(v.kind); }
    if (id === "date" && auto && v.no === auto && real(v.date)) set("no", (auto = next(v.date)));
    if (id === "bgstin") { const g = v.bgstin.trim(), bad = g.length > 14 && k.gstin(g); e2.hidden = !bad; e2.textContent = bad || ""; if (g && !k.gstin(g)) set("pos", g.slice(0, 2)); }
    id === "date" || id === "val" ? draw() : paint();
  }
  const tax = (A, v) => ({ ...k.optOf(A, { kind: A.gstin ? NAME : "Bill of supply", pos: v.pos, inc: v.inc, round: false }) });
  const usable = () => its.filter((i) => i.name.trim()), clean = (i) => ({ name: i.name.trim(), hsn: i.hsn.trim(), qty: val0(i.qty), unit: i.unit.trim(), price: val0(i.price), disc: pct(i.disc) || 0, rate: +i.rate });
  /** One card is open at a time; the others are one line each. */
  function draw() {
    const v = vals(), A = k.seller(), rs = k.ratesFor(v.date);
    ul.replaceChildren(...its.map((it, i) => {
      const off = el("button.ib", { type: "button", "aria-label": `Remove item ${i + 1}`, disabled: its.length < 2, onclick: () => { const [x] = its.splice(i, 1); cur = -1; draw(); tell(saidBox, `“${x.name.trim() || "Item " + (i + 1)}” removed.`, { label: "Put it back", run: () => { its.splice(i, 0, x); tell(saidBox); show(i, 0); } }); (ul.children[Math.min(i, its.length - 1)].querySelector("button") || head).focus({ preventScroll: true }); } }, "×");
      const line = () => it.name.trim() ? `${str(it.qty).trim()} ${it.unit}`.trim() + (v.val && it.price.trim() ? (isNaN(num(it.price)) ? `, ${it.price.trim()}` : `, ₹${rated(num(it.price))} each`) : "") : "";
      if (i !== cur) return el("li", {}, el("button.ch-line", { type: "button", "aria-expanded": "false", onclick: () => show(i, 0) }, el("b", {}, it.name.trim() || `Item ${i + 1}`), el("small", {}, line() || "Not filled in")), off);
      const c = (key, lab, n) => { const x = el("input", { type: "text", value: it[key], autocomplete: "off", inputmode: n ? "decimal" : null, "data-k": key, "aria-label": `${lab}, item ${i + 1}`, oninput: () => { it[key] = x.value; paint(); } }), l = el("label", {}, el("span", {}, lab), x); return n ? marked(l, x, key === "disc" ? PC : {}, (v) => key === "disc" && v > 100 && "A discount can be at most 100%.") : l; };
      const opts = rs.includes(+it.rate) ? rs : [it.rate, ...rs], rate = el("select", { "data-k": "rate", "aria-label": `GST rate, item ${i + 1}`, onchange: () => { it.rate = +rate.value; paint(); } }, opts.map((r) => el("option", { value: String(r), selected: +r === +it.rate }, r + "%" + (rs.includes(+r) ? "" : ", old"))));
      return el("li.now", {}, el("div.ch-c", {}, c("name", "Item"), c("qty", "Quantity", 1), c("unit", "Unit"), v.val && c("price", "Rate", 1), v.val && c("disc", "Discount %", 1), v.val && c("hsn", "HSN or SAC"), v.val && A.gstin && el("label", {}, el("span", {}, "GST %"), rate)), off);
    })); paint();
  }
  function show(i, at) { cur = i; draw(); const n = ul.children[i], x = typeof at === "string" ? n.querySelector(`[data-k=${at}]`) : n.querySelector("input"); x?.focus({ preventScroll: true }); n.scrollIntoView({ block: "center", behavior: "auto" }); }

  /** One copy of the challan. Only what was filled in is printed; the boxes at the foot are for writing by hand. */
  function page(A, v, use, copy, logo) {
    const h = (x) => esc(str(x).trim()), br = (x) => h(x).replace(/\n/g, "<br>"), n = (x) => `<td class="n">${x}</td>`, row = (t, x) => (str(x).trim() ? `${t}: ${h(x)}<br>` : ""), q = (x) => +x.toFixed(3);
    const o = tax(A, v), { lines, t } = k.tally(use, o), disc = lines.some((x) => x.disc), hsn = v.val && lines.some((x) => x.hsn), by = {}; for (const x of lines) by[x.unit] = (by[x.unit] || 0) + x.qty;
    const why = v.why === "Other" ? v.other : v.why, gst = v.val && !o.noTax, way = row("Vehicle", v.veh) + row("Transporter", v.by) + row("Driver", v.driver) + row("Driver’s phone", v.phone), st = k.UTGST.includes(A.state) ? "UTGST" : "SGST";
    return `<div class="pg">${copy ? `<p class="cp">${copy}</p>` : ""}<table class="top"><tr><td>${logo ? `<img src="${logo}" style="max-height:60px;max-width:170px"><br>` : ""}<h1>${h(A.name)}</h1>${[br(A.addr), h(A.contact), A.gstin && `<b>GSTIN: ${h(A.gstin).toUpperCase()}</b>`].filter(Boolean).join("<br>")}</td><td style="text-align:right"><h2>DELIVERY CHALLAN</h2>${str(v.no).trim() ? `<b>No. ${h(v.no)}</b><br>` : ""}${v.date ? `Date: ${h(dmy(v.date))}<br>` : ""}${row("Sent for", why)}</td></tr></table>
<div class="to"><table><tr><td><b>Send to</b><br><b>${h(v.bname)}</b><br>${br(v.baddr)}${str(v.baddr).trim() ? "<br>" : ""}${v.bgstin.trim() ? `GSTIN: ${h(v.bgstin).toUpperCase()}<br>` : ""}${gst ? `Place of supply: ${v.pos === "96" ? "Outside India" : `${h(k.STATES[v.pos])} (${h(v.pos)})`}` : ""}</td>${way ? `<td style="width:42%">${way}</td>` : ""}</tr></table></div>
<table class="it${v.val ? " v" : ""}"><thead><tr><th style="width:34px">#</th><th>Item</th>${hsn ? "<th>HSN/SAC</th>" : ""}<th class="n">Quantity</th>${v.val ? `<th class="n">Rate</th>${disc ? '<th class="n">Disc %</th>' : ""}${gst ? '<th class="n">Taxable</th><th class="n">GST %</th><th class="n">GST</th>' : ""}<th class="n">Amount</th>` : ""}</tr></thead><tbody>${lines.map((x, i) => `<tr><td>${i + 1}</td><td>${h(x.name)}</td>${hsn ? `<td>${h(x.hsn)}</td>` : ""}${n(`${h(x.qty)} ${h(x.unit)}`)}${v.val ? n(rated(x.price)) + (disc ? n(h(x.disc || 0)) : "") + (gst ? n(inr(x.taxable)) + n(h(x.rate)) + n(inr(x.igst + x.cgst + x.sgst)) : "") + n(inr(x.taxable + x.igst + x.cgst + x.sgst)) : ""}</tr>`).join("")}</tbody></table>
${lines.length ? `<p><b>${plural(lines.length, "item")}. Total quantity: ${Object.entries(by).map(([u, x]) => `${q(x)} ${h(u)}`.trim()).join(", ")}</b></p>` : ""}${v.val ? `<table class="tot">${gst ? `<tr><td>Taxable value</td>${n(inr(t.taxable))}</tr>${o.inter ? `<tr><td>IGST</td>${n(inr(t.igst))}</tr>` : `<tr><td>CGST</td>${n(inr(t.cgst))}</tr><tr><td>${st}</td>${n(inr(t.sgst))}</tr>`}` : ""}<tr class="g"><td><b>Total value (INR)</b></td><td class="n"><b>${inr(t.total)}</b></td></tr></table>` : ""}${v.notes.trim() ? `<p>${br(v.notes)}</p>` : ""}
<div class="end">${boxes}<div class="sg">For <b>${h(A.name)}</b><br><br><br>Authorised signatory</div></div></div>`;
  }
  function paint() {
    if (!shown) return; if (!working) m.done(); const v = vals(), A = k.seller(), use = usable().map(clean), o = tax(A, v), { t } = k.tally(use, o);
    if (A.logo !== pic) { if (picUrl) URL.revokeObjectURL(picUrl); pic = A.logo; picUrl = pic ? URL.createObjectURL(pic) : ""; if (picUrl) { const i = new Image(); i.onload = fit; i.src = picUrl; } }
    const no = (x) => str(x).trim() && isNaN(num(x)), odd = usable().some((i) => no(i.qty) || (v.val && (no(i.price) || (str(i.disc).trim() && !(pct(i.disc) <= 100))))); if (!odd) { sheet.innerHTML = page(A, v, use, v.three && COPIES[0], picUrl); fit(); } // a box that cannot be read is never shown as 0
    sum.hidden = !v.val; sum.replaceChildren(...(odd ? ["The total comes when the marked box is right."] : [o.noTax ? "" : `Taxable ₹${inr(t.taxable)}, ` + (o.inter ? `IGST ₹${inr(t.igst)}` : `CGST ₹${inr(t.cgst)}, ${k.UTGST.includes(A.state) ? "UTGST" : "SGST"} ₹${inr(t.sgst)}`) + ". ", el("b", {}, `Total ₹${inr(t.total)}`)]));
    anew.hidden = none(raw()); from.replaceChildren(own ? "" : el("span", {}, "From ", el("b", {}, A.name)), own ? "" : el("button.btn.ghost.small", { type: "button", onclick: () => { own = true; stage(); paint(); k.toSeller(); } }, "Change your details"), anew); head.textContent = own ? `2. ${NAME}` : NAME;
  }
  const stage = () => { k.steps.forEach((n) => (n.hidden = shown)); k.first.hidden = shown && !own; k.root.classList.toggle("ch-on", shown); box.hidden = run.hidden = list.hidden = !shown; if (!shown) res.hidden = true; busy(true); };
  function open() {
    shown = true; k.fresh(); own = !!k.wrongA(k.seller()); stage(); if (!its.length) load(empty()); else { const v = vals(); if (auto && v.no === auto) set("no", (auto = next(v.date))); draw(); }
    refresh(); input(f1, 0).focus({ preventScroll: true }); (own ? k.first : box).scrollIntoView({ block: "nearest" });
  }
  function close(kind) { shown = false; stage(); refresh(); if (kind) k.kind(kind); }

  /** What is in the way, and where. */
  function wrong(A, v) {
    const no = k.wrongA(A), at = (f, i, d) => () => { if (d) d.open = true; input(f, i).focus(); };
    if (no) return [no, () => { own = true; stage(); paint(); k.toSeller(); }];
    if (!v.bname.trim()) return ["Enter who the goods go to.", at(f2, 0)];
    if (!real(v.date)) return ["Choose the date.", at(f1, 2)];
    const g = k.gstin(v.bgstin); if (g) return ["Their GSTIN: " + g, at(f3, 0, who)];
    if (!usable().length) return ["Add at least one item with a name.", () => show(0, 0)];
    for (const [i, x] of its.entries()) {
      const n = `“${x.name.trim()}”`, go = (key) => () => show(i, key); if (!x.name.trim()) { if (x.price.trim() || x.hsn.trim() || !["", "1"].includes(x.qty.trim())) return [`Item ${i + 1} has no name.`, go("name")]; continue; }
      if (!(num(x.qty) > 0)) return [`Type the quantity of ${n} as a number, such as 12 or 2.5. The unit has its own box.`, go("qty")];
      if (!v.val) continue;
      if (isNaN(num(x.price))) return [`Type the rate of ${n} as a number, or untick “Show values”.`, go("price")];
      if (x.disc.trim() && !(pct(x.disc) <= 100)) return [`The discount on ${n} has to be a number up to 100.`, go("disc")];
      if (A.gstin && !k.ratesFor(v.date).includes(+x.rate)) return [`${x.rate}% is not a GST rate on this date. Choose the rate for ${n}.`, go("rate")];
    }
    const b = k.badNo(v.no.trim()); if (b) return [b, at(f1, 1)];
  }
  async function make() {
    if (working) return; const A = { ...k.seller() }, v = vals(), no = wrong(A, v); if (no) { no[1](); return m.fail(new UserError(no[0]), false); }
    k.fresh(); v.no = v.no.trim(); v.bname = v.bname.trim(); m.done();
    // The number shown was free when it was given; another tab may have used it since.
    if (auto && v.no === auto) set("no", (v.no = auto = next(v.date)));
    let hit = taken(v.no, v.date, all()), over = null;
    if (hit) {
      const how = await dialog("This number is in your list", el("p", {}, `${hit.no} is the challan for ${hit.bname} of ${dmy(hit.date)}. Replace it with this one, or give this one the next free number?`), [{ label: "Replace it", value: () => "over" }, { label: `Use ${next(v.date)}`, ghost: true, value: () => "next" }, { label: "Go back", ghost: true, value: () => null }]);
      if (!how) return; if (how === "next") { set("no", (v.no = auto = next(v.date))); hit = null; } else over = hit.id ?? hit.no;
    } else if (made === core(raw()) && !(await dialog("Make another one?", el("p", {}, `This challan was already made. ${v.no} would be a second one with the same goods.`), [{ label: "Make another", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return;
    const use = usable().map(clean); working = true; go.disabled = box.inert = list.inert = true; res.hidden = true;
    try {
      m.set(0.2, "Making the PDF…"); await tick(); const logo = A.logo ? await k.dataUrl(A.logo) : "", { htmlToPdf } = await import("./html2pdf.js");
      const pdf = await htmlToPdf((v.three ? COPIES : [""]).map((c, i) => `<div${i ? ' style="break-before:page"' : ""}>${page(A, v, use, c, logo)}</div>`).join(""), { size: [595.28, 841.89], margin: 36, labels: "en", title: `${NAME} ${v.no}`, footer: `${NAME} ${v.no}`, css: CSS });
      m.set(0.95, "Saving…"); await tick();
      // Only now is the number used: a stopped or failed one leaves the list as it was.
      k.fresh(); const l = all(), at = over == null ? -1 : l.findIndex((c) => (c.id ?? c.no) === over);
      if (over == null && taken(v.no, v.date, l)) { set("no", (auto = next(v.date))); throw new UserError(`Another tab used ${v.no} just now, so this one has the next number. Press the button again.`); }
      const { kind, ...rest } = v, c = { id: at < 0 ? uid() : l[at].id ?? uid(), ...rest, bgstin: v.bgstin.trim().toUpperCase(), items: use, ...(l[at]?.bill && { bill: l[at].bill }) };
      s.chal = at < 0 ? [...l, c] : l.map((x, i) => (i === at ? c : x));
      const b = s.buyers.find((x) => x.bname === c.bname); k.keepWho(A, { bname: c.bname, baddr: c.baddr || str(b?.baddr), bgstin: c.bgstin || str(b?.bgstin), pos: c.bgstin || !b?.bgstin ? c.pos : b.pos, notes: s.seller.notes });
      const kept = k.save(); m.done(); made = core(raw()); tell(saidBox); own = false; stage(); k.saved(); refresh();
      res.used = asOne(); results(res, [out(v.no.replace(/\//g, "-") + ".pdf", pdf)], { name: `challan ${v.no}`, note: (v.three ? "Three copies in one file, each with its name at the top. " : "") + (kept ? "Saved in the list of challans below." : LOST) });
      set("no", (auto = next(v.date))); paint();
    } catch (e) { m.fail(e, false, { say: "Stopped. Nothing was saved and no number was used up." }); } finally { working = false; go.disabled = box.inert = list.inert = false; }
  }
  const LOST = "This browser did not save the list. Download what was made now, and note the number yourself.";

  /* The list, and billing */
  const byId = (c) => all().find((x) => (x.id ?? x.no) === (c.id ?? c.no)), save = (text, act) => { const ok = k.save(); refresh(); k.saved(); tell(lsaid, ok ? text : "This browser did not save that change.", ok && act, !ok); lsaid.querySelector("button")?.focus({ preventScroll: true }); lsaid.scrollIntoView({ block: "nearest" }); };
  const nos = (l) => l.map((c) => c.no).join(", "), sold = (c) => !["Return", "Job work"].includes(c.why);
  /** Customers with two or more challans to bill. Two GSTINs under one name are kept apart. */
  function groups() {
    const by = new Map(), names = {}; const open = all().filter((c) => !c.bill); for (const c of open) if (c.bgstin) (names[low(c.bname)] ||= new Set()).add(c.bgstin);
    for (const c of open) { const q = low(c.bname) + ((names[low(c.bname)]?.size || 0) > 1 ? "|" + c.bgstin : ""); by.set(q, [...(by.get(q) || []), c]); } return [...by.values()].filter((l) => l.filter(sold).length > 1);
  }
  async function together(l) {
    const ck = l.map((c) => el("input", { type: "checkbox", checked: sold(c) })), err = el("p.bad", { hidden: true, role: "alert" });
    const v = await dialog("Bill these together", el("div", {}, el("p", {}, `One invoice for ${l[0].bname}, with the items of:`), el("ul.ch-ck", {}, l.map((c, i) => el("li", {}, el("label", {}, ck[i], el("span", {}, el("b", {}, c.no), ` ${dmy(c.date)}, ${str(c.why).toLowerCase()}, ${brief(c)}`))))), err), [{ label: "Go to the invoice", value: () => { const x = l.filter((_, i) => ck[i].checked); if (x.length) return x; err.textContent = "Tick at least one."; err.hidden = false; return false; } }, { label: "Go back", ghost: true, value: () => null }]);
    if (v) bill(v);
  }
  /** Fills the invoice form. Nothing is marked as billed until that invoice is made. */
  async function bill(l) {
    k.fresh(); l = l.map(byId).filter((c) => c && !c.bill).sort((a, b) => (a.date < b.date ? -1 : a.date > b.date ? 1 : 0)); if (!l.length) return refresh();
    const z = [...l].reverse(), g = z.find((c) => c.bgstin), priced = l.filter((c) => c.items.some((i) => i.price)), mixed = new Set(priced.map((c) => !!c.inc)).size > 1, extra = [];
    if (mixed) extra.push("Some rates had GST in them and some did not, so the rates were left empty. Type them again."); if (new Set(l.map((c) => c.pos)).size > 1) extra.push("The challans had different places of supply. Check the one below.");
    const items = l.flatMap((c) => c.items).map((i) => ({ name: str(i.name), hsn: str(i.hsn), qty: +i.qty || 0, unit: str(i.unit), price: mixed ? 0 : +i.price || 0, disc: +i.disc || 0, rate: +i.rate || 0 }));
    if (k.seller().gstin && items.some((i) => !k.ratesFor(k.day()).includes(i.rate))) extra.push("A GST rate on the challan is not used on the date of the invoice. Check the rates.");
    const went = await k.toInvoice({ bname: z[0].bname, baddr: z.find((c) => str(c.baddr).trim())?.baddr || "", bgstin: g?.bgstin || "", pos: (g || z[0]).pos, inc: !mixed && !!priced[0]?.inc }, items, () => { pend = { l, tax: l.some((c) => !c.val), extra: extra.join(" ") }; close(); }); if (!went) return;
  }
  /** Above the invoice form while it is filled from challans. */
  function look(items) {
    strip.hidden = !pend; if (!pend) return strip.replaceChildren(); const use = items.filter((i) => i.name.trim()), n = use.filter((i) => !i.price).length, gst = pend.tax && k.seller().gstin && use.length ? `GST is set to ${use.every((i) => +i.rate === +use[0].rate) ? use[0].rate + "%" : "different rates"}` : "", no = n && `${plural(n, "item")} ${n === 1 ? "has" : "have"} no rate yet`, t = `Billing ${nos(pend.l)} for ${pend.l[0].bname}. The customer and items are copied. ${no && gst ? `${no}, and ${gst}. Check both for each item. ` : no ? no + ". " : gst ? `${gst}. Check it for each item. ` : ""}${pend.extra}`.trim(); if (strip.said === t) return; strip.said = t;
    strip.replaceChildren(el("span", {}, t), el("button.btn.ghost.small", { type: "button", onclick: () => { pend = null; strip.said = ""; look(items); refresh(); } }, `Do not link ${pend.l.length > 1 ? "these challans" : "this challan"}`));
  }
  const still = () => pend.l.map(byId).filter(Boolean);
  /** Before an invoice is made: asks about missing rates, and about a challan billed in the meantime. */
  async function ok(o, use) {
    if (!pend || !BILLS.test(o.kind)) return true; const bad = still().filter((c) => c.bill), n = use.filter((i) => !i.price).length, ask = (t, p, stay, go) => dialog(t, el("p", {}, p), [{ label: stay, value: () => null }, { label: go, ghost: true, value: () => true }]);
    if (bad.length && !(await ask("Already billed", bad.map((c) => `${c.no} was billed in ${c.bill.no}.`).join(" "), "Go back", "Make it anyway"))) return false;
    if (!n || (await ask("Some items have no rate", `${plural(n, "item")} would be on the invoice at ₹0.`, "Type the rates", "Make it at ₹0"))) return true;
    k.toRate(); return false;
  }
  const on = (o) => { const l = pend && BILLS.test(o.kind) ? still() : []; return l.length ? l : null; };
  function mark(l, o) { const set = new Set(l.map((c) => c.id ?? c.no)); s.chal = all().map((c) => (set.has(c.id ?? c.no) ? { ...c, bill: { no: o.no, date: o.date, kind: o.kind } } : c)); pend = null; strip.said = ""; strip.hidden = true; }

  const brief = (c) => str(c.items[0]?.name) + (c.items.length > 1 ? ` and ${c.items.length - 1} more` : "");
  function row(c) {
    const b = (t, run, g = true) => el("button.btn.small" + (g ? ".ghost" : ""), { type: "button", "aria-label": `${t}, ${c.no}`, onclick: () => { k.fresh(); const x = byId(c); if (x) run(x); else refresh(); } }, t), edit = (x, bill) => { s.chal = all().map((y) => { if (y !== x) return y; const { bill: _, ...z } = x; return bill ? { ...z, bill } : z; }); };
    return el("li", {}, el("div", {}, el("b", {}, c.no), el("span", {}, `${dmy(c.date)}, ${c.bname}`), el("small", {}, `${brief(c)}. ${c.why === "Other" ? str(c.other) : c.why}`.trim())), el("p.ch-st" + (c.bill ? ".ok" : ""), {}, c.bill ? `Billed in ${c.bill.no}` : "Not billed"), el("div.ch-do", {},
      c.bill ? b("Mark as not billed", (x) => { const was = x.bill; edit(x); save(`${x.no} is not billed again. Invoice ${was.no} was not changed.`, { label: "Undo", run: () => { k.fresh(); const y = byId(x); if (y) edit(y, was); save(`${x.no} is billed in ${was.no}.`); } }); }) : b("Make the invoice", (x) => bill([x])),
      el("details.plus", {}, el("summary", { "aria-label": `More for ${c.no}` }, "More"), el("p.acts", {}, b("Open in the form", (x) => { swap(x, `${x.no} is in the form. Making it again takes the place of the first one.`); auto = ""; head.focus({ preventScroll: true }); box.scrollIntoView({ block: "start" }); }),
        !c.bill && b("Billed elsewhere", async (x) => { const i = el("input", { type: "text", autocomplete: "off", id: "ch-el" }), err = el("p.bad", { hidden: true, role: "alert" }), no = await dialog("Billed elsewhere", el("div", {}, el("p", {}, `If ${x.no} is on an invoice you made another way, type the number of that invoice.`), el("div.fld.wide", {}, el("label", { for: "ch-el" }, "Invoice number"), i), err), [{ label: "Mark as billed", value: () => { if (i.value.trim()) return i.value.trim(); err.textContent = "Type the invoice number."; err.hidden = false; i.focus(); return false; } }, { label: "Go back", ghost: true, value: () => null }]); if (!no) return; k.fresh(); const y = byId(x); if (y) edit(y, { no }); save(`${x.no} is billed in ${no}.`); }),
        b("Remove", (x) => { const at = all().indexOf(x); s.chal = all().filter((y) => y !== x); save(`${x.no} removed. Its number can come up again, so if the paper was given to someone, put it back.`, { label: "Put it back", run: () => { k.fresh(); const l = [...all()]; if (!l.some((y) => (y.id ?? y.no) === (x.id ?? x.no))) l.splice(at, 0, x); s.chal = l; save(`${x.no} is back.`); } }); })))));
  }
  /** Called when the list, the customers or the business details change. */
  function refresh() {
    const l = all(), n = l.filter((c) => !c.bill).length, cap = more ? l.length : 8; due.hidden = !n || !!pend; due.replaceChildren(el("span", {}, `${plural(n, "delivery challan")} not billed yet.`), el("button.btn.ghost.small", { type: "button", onclick: () => { open(); list.scrollIntoView({ block: "start" }); list.querySelector("h2").focus({ preventScroll: true }); } }, "See the challans"));
    pick.hidden = !s.buyers.length; pick.replaceChildren(el("option", { value: "" }, "Fill from a saved customer…"), ...s.buyers.map((x, i) => el("option", { value: String(i) }, x.bname)));
    if (!shown) return; if (auto && vals().no === auto && auto !== next(vals().date)) set("no", (auto = next(vals().date)));
    list.replaceChildren(el("section.step", {}, el("h2", { tabindex: "-1" }, "Challans made in this browser"), lsaid, l.length ? el("p.small", {}, `${plural(l.length, "challan")}, ${n ? `${n} not billed` : l.length > 1 ? "all billed" : "billed"}. Clearing browser data removes this list, so back it up often.`) : el("p.small", {}, "None yet. Each one you make is listed here, and can become an invoice later."),
      ...groups().map((g) => { const x = g.filter(sold).length; return el("div.ch-say", {}, el("span", {}, `${g[0].bname} has ${x} challans to bill.`), el("button.btn.ghost.small", { type: "button", onclick: () => together(g) }, `Bill these ${x} together`)); }),
      l.length > 0 && el("ul.ch-list", {}, l.slice(-cap).reverse().map(row)), l.length > cap && el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { more = true; refresh(); list.querySelectorAll(".ch-list>li")[8]?.querySelector("button").focus({ preventScroll: true }); } }, `Show all ${l.length}`)),
      l.length > 0 && el("p.small", {}, `The backup holds your invoices, challans${s.ord?.length ? ", orders" : ""} and customers.`), el("p.acts", {}, l.length > 0 && k.backB(), k.restB())));
    paint();
  }
  addEventListener("storage", (e) => { if (e.key === k.KEY && e.newValue && !working) { k.fresh(); refresh(); } });
  /** What the form is filled from, to keep it with an invoice that is not finished, and to take it up again. Challans billed or removed since are left out. */
  const held = () => pend && { ids: pend.l.map((c) => c.id ?? c.no), tax: !!pend.tax, extra: str(pend.extra) };
  const hold = (x) => { const l = Array.isArray(x?.ids) ? all().filter((c) => x.ids.includes(c.id ?? c.no) && !c.bill) : []; pend = l.length ? { l, tax: !!x.tax, extra: str(x.extra) } : null; strip.said = ""; };
  trackLate(res, k.root, asOne); return { box, run, res, list, strip, due, open, refresh, look, ok, on, mark, held, hold, sellerChanged: () => shown && draw() };
}
