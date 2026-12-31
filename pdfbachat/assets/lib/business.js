// GST invoice and shop billing. Everything typed here stays in localStorage on this device.
import { el, L, out, esc, UserError, drawLine, measure, savePdf, download, plural } from "./core.js";
import { fields, results, meter, toast, dialog } from "./ui.js";
import { repeater } from "./repeat.js";
import { challans, fits as chalFit, NAME as CHALLAN } from "./challan.js";
import { orders, fits as ordFit, NAME as ORDER } from "./order.js";
import { dot } from "./repeat.js";
import { stock, sell, counted, leftTag, askCount, startCount, clearCount, countText, UNITS } from "./stock.js";

export const STATES = { "01": "Jammu and Kashmir", "02": "Himachal Pradesh", "03": "Punjab", "04": "Chandigarh", "05": "Uttarakhand", "06": "Haryana", "07": "Delhi", "08": "Rajasthan", "09": "Uttar Pradesh", 10: "Bihar", 11: "Sikkim", 12: "Arunachal Pradesh", 13: "Nagaland", 14: "Manipur", 15: "Mizoram", 16: "Tripura", 17: "Meghalaya", 18: "Assam", 19: "West Bengal", 20: "Jharkhand", 21: "Odisha", 22: "Chhattisgarh", 23: "Madhya Pradesh", 24: "Gujarat", 26: "Dadra and Nagar Haveli and Daman and Diu", 27: "Maharashtra", 29: "Karnataka", 30: "Goa", 31: "Lakshadweep", 32: "Kerala", 33: "Tamil Nadu", 34: "Puducherry", 35: "Andaman and Nicobar Islands", 36: "Telangana", 37: "Andhra Pradesh", 38: "Ladakh", 97: "Other territory" };
const UTGST = ["04", "26", "31", "35", "38"], stOpts = Object.entries(STATES).sort((a, b) => a[1].localeCompare(b[1])).map(([k, v]) => [k, `${v} (${k})`]);
const NEW = [18, 5, 40, 3, 1.5, 0.25, 0], OLD = [18, 5, 12, 28, 3, 1.5, 0.25, 0];
export const ratesFor = (date) => (date && date > "2017-07" && date < "2025-09-22" ? OLD : NEW);
export function gstin(s) {
  s = (s || "").trim().toUpperCase(); if (!s) return null;
  if (!/^\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]$/.test(s) || !STATES[s.slice(0, 2)]) return "This does not have the shape of a GSTIN (15 characters, such as 29ABCDE1234F1Z5).";
  const A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; let t = 0;
  for (let i = 0; i < 14; i++) { const p = A.indexOf(s[i]) * (i % 2 ? 2 : 1); t += Math.floor(p / 36) + (p % 36); }
  return A[(36 - (t % 36)) % 36] === s[14] ? null : "The last character does not match, so there is a typing mistake somewhere.";
}
const r2 = (n) => Math.round(+(n * 100).toPrecision(15)) / 100; // 10.075 * 100 is 1007.4999999999999 to the computer, and has to be 10.08
export const inr = (n) => (n < 0 ? "-" : "") + Math.abs(r2(n)).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
export function words(n) {
  const a = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"], b = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"];
  const two = (x) => (x < 20 ? a[x] : b[Math.floor(x / 10)] + (x % 10 ? " " + a[x % 10] : "")), three = (x) => (x > 99 ? a[Math.floor(x / 100)] + " Hundred" + (x % 100 ? " " + two(x % 100) : "") : two(x));
  const all = (x) => { let s = ""; const c = Math.floor(x / 1e7); if (c) s += all(c) + " Crore "; x %= 1e7; const l = Math.floor(x / 1e5); if (l) s += two(l) + " Lakh "; x %= 1e5; const t = Math.floor(x / 1e3); if (t) s += two(t) + " Thousand "; return (s + three(x % 1e3)).trim(); };
  n = r2(Math.abs(n)); const p = Math.round((n % 1) * 100), w = Math.floor(n); const q = p ? `Paise ${two(p)}` : ""; return `${w || !p ? `Rupees ${all(w) || "Zero"}${p ? " and " : ""}` : ""}${q} Only`;
}
const today = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
const dmy = (s) => (s ? s.split("-").reverse().join("-") : ""), fy = (s) => { const [y, m] = (s || today()).split("-").map(Number), a = m > 3 ? y : y - 1; return `${String(a).slice(2)}-${String(a + 1).slice(2)}`; };
const get = (k, d) => { try { return JSON.parse(localStorage[k]) ?? d; } catch { return d; } }, put = (k, v) => { try { localStorage[k] = JSON.stringify(v); return true; } catch { toast("This browser is not keeping data, so nothing was saved."); } };
export const csv = (rows) => "\ufeff" + rows.map((r) => r.map((c) => { let s = String(c ?? ""); if (/^\s*[=+@-]/.test(s) && !/^-?[\d.]+$/.test(s)) s = "'" + s; return /[",\r\n]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; }).join(",")).join("\r\n");
/** items: {rate, qty, price, disc%}. inc: prices include tax. */
export function tally(items, { inter, inc, round, noTax }) {
  /* Prices with tax inside: the price the person typed stays the total. The two halves must be equal, so an odd paisa goes to the taxable value. */
  const lines = items.map((i) => {
    const g = i.qty * i.price * (1 - (i.disc || 0) / 100) + (i.odd || 0), rt = noTax ? 0 : +i.rate, all = r2(g), tax = inc && !noTax ? g - g / (1 + rt / 100) : (all * rt) / 100;
    const igst = inter ? r2(tax) : 0, half = inter ? 0 : r2(tax / 2);
    return { ...i, taxable: inc && !noTax ? r2(all - igst - 2 * half) : all, igst, cgst: half, sgst: half };
  });
  const sum = (k) => r2(lines.reduce((a, x) => a + x[k], 0)), t = { taxable: sum("taxable"), igst: sum("igst"), cgst: sum("cgst"), sgst: sum("sgst") };
  const raw = r2(t.taxable + t.igst + t.cgst + t.sgst); t.total = round ? Math.round(raw) : raw; t.off = r2(t.total - raw);
  return { lines, t };
}

/* ---------- GST invoice ---------- */
const optOf = (A, o) => { const noTax = o.kind === "Bill of supply" || (o.kind === "Export invoice" && o.lut); return { inter: o.kind === "Export invoice" || o.pos !== A.state, inc: o.inc, round: o.round, noTax }; };
/** What the seller is to get. Under reverse charge the customer pays the GST to the government, so it is part of the invoice value but not of this. */
const dueTo = (o, t) => (o.rcm ? (o.round ? Math.round(t.taxable) : t.taxable) : t.total);
/** What is wrong with the business details, or with one invoice, in plain words. */
const wrongA = (A) => { if (!A.name) return "Enter your business name."; const g = gstin(A.gstin); return g && "Your GSTIN: " + g; };
function wrong(A, o, use) {
  if (!o.bname && o.kind !== "Bill of supply") return "Enter the customer name. For a walk-in sale, type Cash sale.";
  if (!use.length) return "Add at least one item with a name.";
  if (use.some((i) => i.disc > 100)) return "A discount can be at most 100%.";
  const g = gstin(o.bgstin); if (g) return "Customer GSTIN: " + g;
  if (!A.gstin && o.kind === "Tax invoice" && use.some((i) => +i.rate)) return "Only a GST-registered business can charge GST. Enter your GSTIN, or choose Bill of supply.";
}
const badNo = (no) => !/^[A-Za-z0-9/-]{1,16}$/.test(no) && "The number can have at most 16 characters: letters, digits, / and - only.";
/** One invoice as a PDF. The tax is always worked out here, from the items. */
async function pdfOf(A, o, use) {
  const k = optOf(A, o), { lines, t } = tally(use, k), st = UTGST.includes(A.state) ? "UTGST" : "SGST", n = (x) => `<td class="n">${x}</td>`, br = (x) => esc(x || "").replace(/\n/g, "<br>");
  const rate = {}; for (const x of lines) { const q = (rate[(x.hsn || "-") + "|" + (k.noTax ? 0 : x.rate)] ||= { hsn: x.hsn || "-", rate: k.noTax ? 0 : x.rate, taxable: 0, igst: 0, cgst: 0, sgst: 0 }); for (const y of ["taxable", "igst", "cgst", "sgst"]) q[y] = r2(q[y] + x[y]); }
  let logo = ""; if (A.logo) logo = `<img src="${await dataUrl(A.logo)}" style="max-height:60px;max-width:170px">`;
  const upi = o.kind !== "Credit note" && t.total > 0 && (A.bank || "").match(/[\w.\-]{2,}@[a-zA-Z]{2,}(?![\w.])/)?.[0]; let qr = "";
  if (upi) { const q = (await L.qr())(0, "M"); q.addData(`upi://pay?pa=${upi}&pn=${encodeURIComponent(A.name)}&am=${dueTo(o, t).toFixed(2)}&cu=INR&tn=${encodeURIComponent(o.no)}`); q.make(); qr = `<img src="${q.createDataURL(4, 4)}" style="width:92px;height:92px"><div>Scan to pay by UPI</div>`; }
  const html = `<table class="top"><tr><td>${logo}<h1>${esc(A.name)}</h1>${br(A.addr)}<br>${esc(A.contact || "")}${A.gstin ? `<br><b>GSTIN: ${esc(A.gstin.trim().toUpperCase())}</b>` : ""}<br>State: ${STATES[A.state]} (${A.state})</td><td style="text-align:right"><h2>${o.kind.toUpperCase()}</h2><b>No. ${esc(o.no)}</b><br>Date: ${dmy(o.date)}${o.due ? `<br>Pay by: ${dmy(o.due)}` : ""}${o.ref && /note/i.test(o.kind) ? `<br>Against: ${esc(o.ref)}` : ""}${o.chal ? `<br>Challan: ${o.chal.map((c) => `<span style="white-space:nowrap">${esc(c)}</span>`).join(", ")}` : ""}<br>Reverse charge: ${o.rcm ? "Yes" : "No"}</td></tr></table>
<div class="to"><b>Bill to</b><br><b>${esc(o.bname)}</b><br>${br(o.baddr)}${o.bgstin ? `<br>GSTIN: ${esc(o.bgstin.trim().toUpperCase())}` : ""}<br>Place of supply: ${o.pos === "96" ? "Outside India" : `${STATES[o.pos]} (${o.pos})`}</div>
${o.kind === "Export invoice" ? `<p>${o.lut ? "Supply meant for export under letter of undertaking without payment of integrated tax" : "Supply meant for export on payment of integrated tax"}</p>` : ""}
<table class="it"><thead><tr><th>#</th><th>Item</th><th>HSN/SAC</th><th class="n">Qty</th><th class="n">Rate</th>${lines.some((x) => x.disc) ? '<th class="n">Disc %</th>' : ""}<th class="n">Taxable</th>${k.noTax ? "" : '<th class="n">GST %</th><th class="n">GST</th>'}<th class="n">Amount</th></tr></thead><tbody>${lines.map((x, i) => `<tr><td>${i + 1}</td><td>${esc(x.name)}</td><td>${esc(x.hsn)}</td>${n(x.qty + " " + esc(x.unit))}${n(inr(x.price))}${lines.some((y) => y.disc) ? n(x.disc || 0) : ""}${n(inr(x.taxable))}${k.noTax ? "" : n(x.rate) + n(inr(x.igst + x.cgst + x.sgst))}${n(inr(x.taxable + x.igst + x.cgst + x.sgst))}</tr>`).join("")}</tbody></table>
<table class="tot"><tr><td>Taxable value</td>${n(inr(t.taxable))}</tr>${k.noTax ? "" : k.inter ? `<tr><td>IGST</td>${n(inr(t.igst))}</tr>` : `<tr><td>CGST</td>${n(inr(t.cgst))}</tr><tr><td>${st}</td>${n(inr(t.sgst))}</tr>`}${t.off ? `<tr><td>Round off</td>${n(inr(t.off))}</tr>` : ""}<tr class="g"><td><b>Total (INR)</b></td><td class="n"><b>${inr(t.total)}</b></td></tr></table>
<p><b>${words(t.total)}</b></p>${dueTo(o, t) !== t.total ? `<p><b>GST is payable by the customer to the government under reverse charge. Amount to ${o.kind === "Credit note" ? "credit" : "pay"} without GST: ₹${inr(dueTo(o, t))}</b></p>` : ""}${k.noTax ? "" : `<h3>Tax summary</h3><table class="it"><thead><tr><th>HSN/SAC</th><th class="n">Taxable</th><th class="n">Rate %</th>${k.inter ? '<th class="n">IGST</th>' : `<th class="n">CGST</th><th class="n">${st}</th>`}</tr></thead><tbody>${Object.values(rate).map((q) => `<tr><td>${esc(q.hsn)}</td>${n(inr(q.taxable))}${n(q.rate)}${k.inter ? n(inr(q.igst)) : n(inr(q.cgst)) + n(inr(q.sgst))}</tr>`).join("")}</tbody></table>`}
<table class="top foot"><tr><td>${A.bank ? `<b>Payment</b><br>${br(A.bank)}<br>` : ""}${qr}${o.notes ? `<p>${br(o.notes)}</p>` : ""}</td><td style="text-align:right">For <b>${esc(A.name)}</b><br><br><br><br>Authorised signatory</td></tr></table>`;
  const { htmlToPdf } = await import("./html2pdf.js");
  const pdf = await htmlToPdf(html, { size: [595.28, 841.89], margin: 36, labels: "en", title: `${o.kind} ${o.no}`, css: `body{font:12px/1.45 Arial,Helvetica,sans-serif;color:#17130F}h1{font-size:21px;margin:4px 0}h2{font-size:18px;margin:0 0 6px}h3{font-size:13px;margin:14px 0 4px}table{width:100%;border-collapse:collapse}td,th{vertical-align:top;text-align:left}.n{text-align:right}.top td{width:50%;padding:0}.to{border-top:2px solid #17130F;margin:12px 0;padding-top:8px}.it th{border-bottom:2px solid #17130F;padding:5px 6px}.it td{border-bottom:1px solid #D9D0C0;padding:5px 6px}.tot{width:260px;margin:10px 0 0 auto}.tot td{padding:3px 6px}.g td{border-top:2px solid #17130F}.foot{margin-top:18px}` });
  const byRate = {}; for (const q of Object.values(rate)) { const z = (byRate[q.rate] ||= { rate: q.rate, taxable: 0, igst: 0, cgst: 0, sgst: 0 }); for (const y of ["taxable", "igst", "cgst", "sgst"]) z[y] = r2(z[y] + q[y]); }
  return { pdf, t, rates: Object.values(byRate) };
}
/* The list in this browser: { seller, buyers, reg }, "chal" once a delivery challan was made (challan.js) "ord" once a purchase order was (order.js), and "rem" once the person noted that a payment reminder was sent (remind.js): [{id, d: day, t: 1 first, 2 second, 3 last, of: invoices, by paperId}]. A reg row has the totals; since repeating was added it also has "full", with the items and the rest. Rows without it are from before. */
const ROOM = 1.6e6, ONE = 3e4;
/** One customer: the name with its GSTIN, so that two branches stay apart. */
const buyerId = (r) => `${String(r.bname || "").normalize("NFC").toLowerCase().replace(/\s+/g, " ").trim()}|${String(r.bgstin || "").trim().toUpperCase()}`, paperId = (r) => [r.kind, r.no, r.date, buyerId(r)].join("|"), DUES = { "Tax invoice": "i", "Export invoice": "i", "Bill of supply": "b", "Debit note": "d", "Credit note": "c" };
const remsOf = (v) => (Array.isArray(v) ? v.filter((x) => x && typeof x.id === "string" && /^\d{4}-\d\d-\d\d$/.test(x.d) && [1, 2, 3].includes(x.t) && Array.isArray(x.of)) : []);
/** The row for the list. from: the invoice it was repeated from. */
function rowOf(A, o, use, { t, rates }, from) {
  const full = { baddr: o.baddr, due: o.due, ref: o.ref, lut: !!o.lut, inc: !!o.inc, round: !!o.round, rcm: !!o.rcm, notes: o.notes, items: use.map(({ name, hsn, qty, unit, price, disc, rate }) => ({ name, hsn, qty, unit, price, disc: disc || 0, rate: +rate })), by: { name: A.name, gstin: A.gstin, state: A.state }, logo: !!A.logo, ...(from && { from }) };
  return { kind: o.kind, no: o.no, date: o.date, bname: o.bname, bgstin: o.bgstin, pos: o.pos, total: t.total, ...(dueTo(o, t) !== t.total && { pay: dueTo(o, t) }), rates, ...(JSON.stringify(full).length <= ONE && { full }) };
}
function invoice(root) {
  const KEY = "pb-inv", s = get(KEY, { seller: {}, buyers: [], reg: [] });
  const kinds = [["Tax invoice", "Tax invoice"], ["Bill of supply", "Bill of supply (no tax)"], ["Credit note", "Credit note"], ["Debit note", "Debit note"], ["Export invoice", "Export invoice"], ["Proforma invoice", "Proforma or quotation"], [CHALLAN, CHALLAN], [ORDER, ORDER]];
  const next = (date = today()) => { const f = fy(date), last = s.reg.filter((r) => r.no.startsWith("INV/" + f + "/")).map((r) => +r.no.split("/").pop() || 0); return `INV/${f}/${String(Math.max(0, ...last) + 1).padStart(4, "0")}`; };
  const V = (id, label, o = {}) => ({ id, label, type: "text", ...o });
  let home = s.seller.state || "29"; // the place of supply follows it until another one is chosen
  const a = fields([V("name", "Business name", { def: s.seller.name }), V("addr", "Address", { type: "area", rows: 2, def: s.seller.addr }), V("gstin", "Your GSTIN", { def: s.seller.gstin, hint: "Leave empty if not registered" }), V("state", "Your state", { type: "select", options: stOpts, def: s.seller.state || "29" }), V("contact", "Phone and email", { def: s.seller.contact }), V("bank", "Bank or UPI details", { type: "area", rows: 2, def: s.seller.bank, hint: "Printed at the foot. A UPI id on its own line also prints a pay QR." }), V("logo", "Logo", { type: "file", accept: "image/*" })], (v, id) => { if (id === "gstin") { check(v.gstin, e1); if (!gstin(v.gstin) && v.gstin) a.set("state", v.gstin.trim().slice(0, 2)); } if (id === "state") { if (b.val.pos === home && !(b.val.bgstin || "").trim()) b.set("pos", v.state); home = v.state; } show(); ch.sellerChanged(); po.sellerChanged(); });
  const b = fields([V("kind", "Document", { type: "select", options: kinds }), V("no", "Number", { def: next(), hint: "At most 16 characters, in one unbroken series for the year" }), V("date", "Date", { type: "date", def: today() }), V("due", "Pay by", { type: "date" }), V("ref", "Original invoice no. and date", { show: (o) => /note/i.test(o.kind) }), V("bname", "Customer name"), V("baddr", "Customer address", { type: "area", rows: 2 }), V("bgstin", "Customer GSTIN", { hint: "For business customers" }), V("pos", "Place of supply", { type: "select", options: [...stOpts, ["96", "Outside India"]], def: s.seller.state || "29", hint: "Decides CGST and SGST, or IGST" }), V("lut", "Export under LUT, no tax charged", { type: "check", show: (o) => o.kind === "Export invoice" }), V("inc", "Prices include GST", { type: "check" }), V("round", "Round to the nearest rupee", { type: "check", def: true }), V("rcm", "Tax payable on reverse charge", { type: "check" }), V("notes", "Notes", { type: "area", rows: 2, def: s.seller.notes })], (v, id) => { if (id === "bgstin") { check(v.bgstin, e2); if (v.bgstin && !gstin(v.bgstin)) b.set("pos", v.bgstin.trim().slice(0, 2)); } if (id === "kind") { res.hidden = true; const d = { [CHALLAN]: ch, [ORDER]: po }[v.kind]; if (d) { b.set("kind", was); return d.open(); } const ex = "Export invoice"; if (v.kind === ex && v.pos === home) b.set("pos", "96"); if (was === ex && v.kind !== ex && v.pos === "96") b.set("pos", home); was = v.kind; } if (id === "date") { const y = b.val.no.match(/^INV\/(\d\d-\d\d)\/\d+$/); if (v.date && y && y[1] !== fy(v.date)) b.set("no", next(v.date)); draw(); } show(); });
  const e1 = el("p.bad", { hidden: true }), e2 = el("p.bad", { hidden: true }), check = (g, e) => { const m = g.length > 14 ? gstin(g) : null; e.hidden = !m; e.textContent = m || ""; };
  let rp, ch, po, was = kinds[0][0], done = ""; let items = [{ name: "", hsn: "", qty: 1, unit: "Nos", price: 0, disc: 0, rate: 18 }];
  const tb = el("div"), sum = el("div"), m = meter(), res = el("div.plate.out", { hidden: true }), reg = el("div");
  const cell = (i, k, lab, o = {}) => { const n = el("input", { type: "text", value: String(items[i][k] || (o.num ? "" : "")), placeholder: lab, "aria-label": `${lab}, item ${i + 1}`, inputmode: o.num ? "decimal" : null }); n.oninput = () => { items[i][k] = o.num ? Math.max(0, parseFloat(dot(n.value)) || 0) : n.value; show(); }; return n; };
  function draw() {
    const rs = ratesFor(b.val.date);
    tb.replaceChildren(...items.map((it, i) => el("div.bz", {}, cell(i, "name", "Item or service"), cell(i, "hsn", "HSN or SAC"), cell(i, "qty", "Quantity", { num: 1 }), cell(i, "unit", "Unit"), cell(i, "price", "Rate", { num: 1 }), cell(i, "disc", "Discount %", { num: 1 }), (() => { if (!rs.includes(+it.rate)) it.rate = 18; const sl = el("select", { "aria-label": `GST rate, item ${i + 1}` }, rs.map((r) => el("option", { value: String(r), selected: +it.rate === r }, r + "%"))); sl.onchange = () => { it.rate = +sl.value; show(); }; return sl; })(), el("button.ib", { type: "button", "aria-label": `Remove item ${i + 1}`, disabled: items.length < 2, onclick: () => { items.splice(i, 1); draw(); } }, "×"))));
    show();
  }
  const opt = () => optOf(a.val, b.val);
  function show() { const { t } = tally(items, opt()), i = opt(); rp?.refresh(); ch?.look(items); sum.replaceChildren(el("p", { "aria-live": "polite" }, i.noTax ? "" : `Taxable ${inr(t.taxable)} · ` + (i.inter ? `IGST ${inr(t.igst)}` : `CGST ${inr(t.cgst)} · ${UTGST.includes(a.val.state) ? "UTGST" : "SGST"} ${inr(t.sgst)}`) + " · ", el("b", {}, "Total ₹" + inr(t.total)), dueTo(b.val, t) !== t.total ? /credit/i.test(b.val.kind) ? ` · To credit without GST (reverse charge): ₹${inr(dueTo(b.val, t))}` : ` · The customer pays you ₹${inr(dueTo(b.val, t))} and pays the GST to the government (reverse charge)` : "")); }
  const backB = () => el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("invoice-backup.json", JSON.stringify(s)); download(x.blob, x.name); } }, "Back up"), restB = () => el("button.btn.ghost.small", { type: "button", onclick: () => { const i = el("input", { type: "file", accept: ".json" }); i.onchange = async () => { try { const v = JSON.parse(await i.files[0].text()); if (!v.seller || !Array.isArray(v.buyers) || !Array.isArray(v.reg) || !v.reg.every((r) => typeof r?.no === "string" && Array.isArray(r.rates)) || (v.chal !== undefined && !chalFit(v.chal)) || (v.ord !== undefined && !ordFit(v.ord))) throw 0; const kc = !v.chal?.length && s.chal?.length, ko = !v.ord?.length && s.ord?.length; if (s.reg.length + s.buyers.length + (s.chal?.length || 0) + (s.ord?.length || 0) && !(await dialog("Replace what is here?", el("p", {}, `The invoices, ${s.chal?.length && !kc ? "challans, " : ""}${s.ord?.length && !ko ? "purchase orders, " : ""}customers${remsOf(s.rem).length ? ", reminder notes" : ""} and business details in this browser will be replaced by the backup.${kc ? ` It has no delivery challans in it, so your ${plural(kc, "challan")} will stay.` : ""}${ko ? ` It has no purchase orders in it, so your ${plural(ko, "order")} will stay.` : ""}`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; if (put(KEY, { seller: v.seller, buyers: v.buyers, reg: v.reg, ...((kc || v.chal?.length) && { chal: kc ? s.chal : v.chal }), ...((ko || v.ord?.length) && { ord: ko ? s.ord : v.ord }), ...(remsOf(v.rem).length && { rem: remsOf(v.rem) }) })) location.reload(); } catch { toast("That is not a backup from this page."); } }; i.click(); } }, "Restore a backup");
  /** Another tab may have added invoices since this page opened. */
  let unsaved = false; const fresh = () => { const v = !unsaved && get(KEY, null); if (v && Array.isArray(v.reg) && Array.isArray(v.buyers) && v.seller) { Object.assign(s, v); if (!v.chal) delete s.chal; if (!v.ord) delete s.ord; if (!v.rem) delete s.rem; } };
  /** Saves a change to the challans or orders. false when the browser did not keep it. */
  const saveAll = () => { if (!s.chal?.length) delete s.chal; if (!s.ord?.length) delete s.ord; try { localStorage[KEY] = JSON.stringify(s); return !(unsaved = false); } catch { unsaved = true; return false; } };
  function keepWho(A, o) {
    s.seller = { name: A.name, addr: A.addr, gstin: A.gstin, state: A.state, contact: A.contact, bank: A.bank, notes: o.notes };
    const by = { bname: o.bname, baddr: o.baddr, bgstin: o.bgstin, pos: o.pos }; if (String(by.bname || "").trim()) s.buyers = [by, ...s.buyers.filter((x) => x.bname !== by.bname)].slice(0, 100);
  }
  /** Saves the list. When it does not fit: first the items of invoices from over a year ago go, then those of the new rows. Totals stay. Gives back what the person should know, or "". */
  function store(now) {
    const was = s.reg, bare = ({ full, ...r }) => r, write = (cap) => { const v = JSON.stringify(s); if (cap && v.length - [s.chal, s.ord, s.rem].reduce((n, x) => n + (x ? JSON.stringify(x).length : 0), 0) > ROOM) return false; try { localStorage[KEY] = v; return !(unsaved = false); } catch { return false; } };
    const long = now.some((r) => !r.full) ? "The items of a very long invoice were not kept, so that one cannot be repeated later." : "";
    if (write(true)) return long;
    const cut = `${+today().slice(0, 4) - 1}-${today().slice(5, 7)}`, old = (r) => r.full && r.date.slice(0, 7) < cut && !now.includes(r);
    if (was.some(old)) { s.reg = was.map((r) => (old(r) ? bare(r) : r)); if (write(true)) return "Space for this list ran out, so the items of invoices from before " + dmy(cut) + " were let go. Their totals are still in the list."; }
    s.reg = was.map((r) => (now.includes(r) ? bare(r) : r)); if (write()) return now.length ? "Space for this list is full. The totals are in the list, but the items were not kept, so this cannot be repeated later. Save a backup below, then clear the list to make room." : "";
    s.reg = was; unsaved = true; return "This browser did not save the list. Download what was made now, and note the numbers yourself.";
  }
  /* Payment reminders (remind.js). The list is only read; a note that one was sent is kept beside it when the person asks for that. */
  const told = (r) => { const id = paperId(r), n = remsOf(s.rem).findLast((x) => x.of.includes(id)); return n && el("small.inv-told", {}, `Reminded ${dmy(n.d)}`); };
  /** Customers with at least one paper that asks for money, by name. Quotations and proforma papers ask for none. */
  function owing() {
    const by = new Map(), seen = new Map(), notes = remsOf(s.rem);
    for (const r of s.reg) {
      const kind = DUES[r.kind], n = Math.round((r.pay ?? (r.full?.rcm ? (r.rates || []).reduce((x, q) => x - q.igst - q.cgst - q.sgst, r.total) : r.total)) * 100), who = buyerId(r); if (!kind || !(n > 0) || who[0] === "|" || !/^\d{4}-\d\d-\d\d$/.test(r.date)) continue; let id = paperId(r); const c = (seen.get(id) || 0) + 1; seen.set(id, c); if (c > 1) id += "#" + c;
      const p = by.get(who) || by.set(who, { id: who, name: "", addr: "", gst: who.slice(who.lastIndexOf("|") + 1), rows: [] }).get(who); p.name = String(r.bname).trim(); p.addr = r.full?.baddr || p.addr; p.rows.push({ id, kind, no: r.no, date: r.date, due: r.full?.due || "", n: kind === "c" ? -n : n });
    }
    const l = [...by.values()].filter((p) => p.rows.some((r) => r.kind !== "c")).sort((x, y) => x.name.localeCompare(y.name)), names = l.map((p) => p.id.slice(0, p.id.lastIndexOf("|")));
    return l.map((p, i) => ({ ...p, addr: p.addr || s.buyers.find((b) => buyerId(b) === p.id)?.baddr || "", more: names.indexOf(names[i]) === names.lastIndexOf(names[i]) ? "" : p.gst ? "GSTIN " + p.gst : "no GSTIN", notes: notes.filter((x) => p.rows.some((r) => x.of.includes(r.id))) }));
  }
  /** Changes the notes, and puts them back as they were when the browser does not keep the change. */
  const keepRem = (f) => { fresh(); const was = s.rem, un = unsaved, l = f(remsOf(was)); if (l.length) s.rem = l; else delete s.rem; const ok = saveAll(); if (!ok) { if (was) s.rem = was; else delete s.rem; unsaved = un; } register(); return ok; };
  async function remind() {
    let R; try { R = await import("./remind.js"); } catch { return toast("This part did not load. Check your connection and try again."); }
    R.open({ root, back: "Back to the invoices", about: "Quotations and proforma papers are not bills, so they are not in this list. Nor are papers without a customer name.", from: () => ({ name: a.val.name, addr: [a.val.addr, a.val.contact].filter((x) => x?.trim()).join("\n"), pay: a.val.bank }), fresh, people: owing,
      note({ d, t, of }) { const x = { id: Date.now().toString(36) + Math.random().toString(36).slice(2, 7), d, t, of }; return keepRem((l) => [...l, x]) ? x.id : ""; }, unnote: (id) => keepRem((l) => l.filter((x) => x.id !== id)), closed: () => (reg.querySelector(".rmd-ask") || go).focus({ preventScroll: true }) });
  }
  function register() {
    reg.replaceChildren(...(s.reg.length ? [el("h3", {}, "Invoices made in this browser"), el("p.small", {}, plural(s.reg.length, "document") + ". Clearing browser data removes this list, so export it often."), el("table.t", {}, el("tbody", {}, s.reg.slice(-8).reverse().map((r) => el("tr", {}, el("td", {}, r.no), el("td", {}, dmy(r.date)), el("td", {}, r.bname, told(r)), el("td", {}, "₹" + inr(r.total)))))), el("p.acts", {}, owing().length > 0 && el("button.btn.ghost.small.rmd-ask", { type: "button", onclick: remind }, "Remind about payment"), el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("sales-register.csv", csv([["Type", "Number", "Date", "Customer", "GSTIN", "Place of supply", "Rate %", "Taxable", "IGST", "CGST", "SGST/UTGST", "Invoice total"], ...s.reg.flatMap((r) => r.rates.map((q) => [r.kind, r.no, dmy(r.date), r.bname, r.bgstin, r.pos, q.rate, q.taxable, q.igst, q.cgst, q.sgst, r.total]))])); download(x.blob, x.name); } }, "Sales register (CSV)"), backB(), restB(), el("button.btn.ghost.small", { type: "button", onclick: async () => { if (await dialog("Clear the list?", el("p", {}, `This removes the invoice list${s.chal?.length ? `, ${plural(s.chal.length, "delivery challan")}` : ""}${s.ord?.length ? `, ${plural(s.ord.length, "purchase order")}` : ""} and saved business details from this browser.`), [{ label: "Clear", value: () => true }, { label: "Keep", ghost: true, value: () => null }])) { s.reg = []; s.seller = {}; s.buyers = []; delete s.chal; delete s.ord; delete s.rem; put(KEY, s); register(); ch.refresh(); po.refresh(); } } }, "Clear"))] : [el("p.acts", {}, (s.chal?.length > 0 || s.ord?.length > 0) && backB(), restB())])); rp?.refresh();
  }
  const pick = el("select", { "aria-label": "Saved customers" });
  const buyers = () => { pick.hidden = !s.buyers.length; pick.replaceChildren(el("option", { value: "" }, "Fill from a saved customer…"), ...s.buyers.map((x, i) => el("option", { value: String(i) }, x.bname))); };
  pick.onchange = () => { const x = s.buyers[+pick.value]; if (pick.value !== "" && x) for (const k of ["bname", "baddr", "bgstin", "pos"]) b.set(k, x[k] || ""); };
  const go = el("button.btn.main", { type: "button", onclick: make }, "Make the PDF");
  const toSeller = () => { a.box.scrollIntoView({ block: "center" }); a.box.querySelector("input").focus({ preventScroll: true }); };
  // Old invoices without items open here instead, with everything but the items filled in.
  const toForm = (o) => { for (const k of ["kind", "date", "no", "bname", "baddr", "bgstin", "pos"]) b.set(k, o[k] || ""); tb.querySelector("input").focus({ preventScroll: true }); tb.scrollIntoView({ block: "center" }); toast("The customer, number and date are filled in. Add the items."); };
  rp = repeater({ s, seller: () => a.val, today, dmy, fy, tally, optOf, wrongA, wrong, badNo, pdfOf, rowOf, ratesFor, inr, stOpts, UTGST, fresh, toForm, toSeller,
    keep(A, rows) { for (const x of rows) keepWho(A, { ...x, notes: s.seller.notes, baddr: x.full?.baddr || "" }); s.reg = [...s.reg, ...rows]; const said = store(rows); register(); buyers(); if (s.reg.some((r) => r.no === b.val.no)) b.set("no", next(b.val.date)); return said; } });
  const step = (...x) => el("section.step", {}, x), first = step(el("h2", {}, "1. Your business"), a.box, e1), steps = [];
  const lend = { s, KEY, root, first, steps, kinds, seller: () => a.val, day: () => b.val.date, today, dmy, fy, tally, optOf, wrongA, badNo, ratesFor, inr, stOpts, STATES, UTGST, gstin, dataUrl, fresh, keepWho, save: saveAll, backB, restB, toSeller, saved: () => { register(); buyers(); },
    /** To the first item with no rate. */
    toRate: () => { const i = items.findIndex((x) => x.name.trim() && !x.price); if (i >= 0) setTimeout(() => { const n = tb.children[i].children[4]; n.focus({ preventScroll: true }); n.scrollIntoView({ block: "center" }); }); },
    kind: (v) => { b.set("kind", v); b.box.querySelector("select").focus({ preventScroll: true }); },
    /** Fills the form from challans. go() runs once it is certain that nothing typed here is lost by it. */
    async toInvoice(o, its, go) {
      if (items.some((i) => i.name.trim()) && JSON.stringify(items) !== done && !(await dialog("Replace the items in the invoice?", el("p", {}, "The invoice form already has items in it. The items of the challan take their place."), [{ label: "Replace", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return false;
      go(); if (!a.val.gstin) b.set("kind", "Bill of supply"); else if (!/^(Tax|Export) invoice$/.test(b.val.kind)) b.set("kind", "Tax invoice"); for (const k of ["bname", "baddr", "bgstin", "pos", "inc"]) b.set(k, o[k]);
      items = its; draw(); buyers(); const i = items.findIndex((x) => !x.price); tb.children[Math.max(0, i)].children[i < 0 ? 0 : 4].focus({ preventScroll: true }); steps[0].scrollIntoView({ block: "start" }); return true;
    } }; ch = challans(lend); po = orders(lend);
  steps.push(step(el("h2", {}, "2. Invoice and customer"), ch.strip, ch.due, po.due, pick, b.box, e2), step(el("h2", {}, "3. Items"), tb, el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { items.push({ name: "", hsn: "", qty: 1, unit: "Nos", price: 0, disc: 0, rate: items[items.length - 1].rate }); draw(); } }, "Add an item")), sum), step(el("p.acts", {}, go), el("p.small", {}, "Check rates and the place of supply with your accountant. This does not create an e-invoice or IRN."), m.box, reg));
  root.append(rp.box, rp.res, el("div.plate.work", {}, first, steps, ch.box, ch.run, po.box, po.run), res, ch.res, po.res, ch.list, po.list);
  let making = false;
  async function make() {
    if (making) return; making = true;
    try {
      const A = a.val, o = { ...b.val }, use = items.filter((i) => i.name.trim());
      const no = wrongA(A) || wrong(A, o, use) || badNo(o.no); if (no) throw new UserError(no);
      fresh();
      if (s.reg.some((r) => r.no === o.no && r.kind === o.kind) && !(await dialog("This number was used before", el("p", {}, `${o.no} is already in your list. Numbers must be unique within the year.`), [{ label: "Use it again", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return;
      if (!(await ch.ok(o, use))) return; const from = ch.on(o);
      m.set(0.3, "Making the PDF…");
      const made = await pdfOf(A, from ? { ...o, chal: from.map((c) => `${c.no} (${dmy(c.date)})`) } : o, use);
      const x = rowOf(A, o, use, made), kept = o.kind !== "Proforma invoice"; keepWho(A, o);
      if (kept) s.reg = [...s.reg.filter((r) => !(r.no === o.no && r.kind === o.kind && fy(r.date) === fy(o.date))), x]; if (from) ch.mark(from, o);
      const said = store(kept ? [x] : []); done = JSON.stringify(items); register(); buyers(); ch.refresh(); m.done(); results(res, [out(o.no.replace(/\//g, "-") + ".pdf", made.pdf)], { name: `${o.kind.toLowerCase()} ${o.no}`, note: [said || "Saved to the list below the form.", from && `${from.map((c) => c.no).join(", ")} ${from.length > 1 ? "are" : "is"} now marked as billed in ${o.no}.`].filter(Boolean).join(" ") }); b.set("no", next(o.date));
    } catch (e) { m.fail(e); } finally { making = false; }
  }
  draw(); register(); buyers(); ch.refresh(); po.refresh();
}
const dataUrl = (f) => new Promise((r, j) => { const x = new FileReader(); x.onload = () => r(x.result); x.onerror = j; x.readAsDataURL(f); });

/* ---------- Shop billing ---------- */
/* A bill has its totals. Since the month report (shopreport.js) was added a new one also has "its": [[name, how many, price, amount with tax after discount]], and for a counted item (stock.js) its id as the fifth. Older bills do not, and are never changed. */
const SHOPROOM = 3e6;
/** Saves the shop. When it does not fit, the item lists of the oldest bills go first, never a bill or a total. Gives back what the person should know, or "". false: nothing was saved. */
function keepShop(KEY, s) {
  const bills = s.bills, write = (cap) => { const v = JSON.stringify(s); if (cap && v.length > SHOPROOM) return v.length - SHOPROOM; try { localStorage[KEY] = v; return 0; } catch { return -1; } };
  let over = write(true), i = 0, room = 2e4, day = ""; if (!over) return "";
  while (over) {
    let free = Math.max(over, 0) + room; const from = i; if (over < 0) room *= 2; s.bills = s.bills.slice();
    for (; i < bills.length && free > 0; i++) if (bills[i].its) { const { its, ...b } = bills[i]; free -= JSON.stringify(its).length + 7; s.bills[i] = b; day = b.date; }
    if (i === from) { if (over > 0 && !write()) break; s.bills = bills; return false; } over = write(true);
  }
  return day && `Space for this list ran out, so the item lists of bills up to ${dmy(day)} were let go. Every bill and its total is kept.`;
}
function pos(root) {
  const KEY = "pb-pos", s = { shop: {}, items: [], bills: [], n: 0 };
  let cart = [], wait = [], quiet = false, st;
  // The page may be open twice, and each copy writes the whole shop. So what is stored is read again before every change, and "wait" keeps the changes that could not be saved, to make them again.
  function load() {
    let v; try { v = localStorage[KEY]; } catch { return; } try { v = JSON.parse(v); } catch { v = null; } v = { shop: {}, items: [], bills: [], n: 0, ...v }; v.items.forEach((x, i) => (x.id ??= "i" + i));
    for (const k of Object.keys(s)) delete s[k]; Object.assign(s, v); for (const f of wait) f(s);
  }
  function change(fn, save = () => put(KEY, s)) { load(); fn(s); const r = save(); if (r == null || r === false) wait.push(fn); else wait = []; face(); st.refresh(); return r; }
  load();
  const shop = fields([{ id: "name", label: "Shop name", type: "text", def: s.shop.name }, { id: "addr", label: "Address and phone", type: "area", rows: 2, def: s.shop.addr }, { id: "gstin", label: "GSTIN", type: "text", def: s.shop.gstin, hint: "Leave empty if not registered; no tax is then shown" }, { id: "upi", label: "UPI id for a pay QR", type: "text", def: s.shop.upi }, { id: "w", label: "Paper", type: "select", options: [["80", "80 mm roll"], ["58", "58 mm roll"]], def: s.shop.w || "80" }, { id: "foot", label: "Line at the end", type: "text", def: s.shop.foot || "Thank you. Visit again." }], (v, id) => { if (quiet) return; const now = v[id]; change((d) => { d.shop = { ...v, ...d.shop, [id]: now }; }); draw(); });
  const it = fields([{ id: "name", label: "Item", type: "text" }, { id: "price", label: "Price, tax included", type: "number", min: 0, step: 0.01 }, { id: "rate", label: "GST rate", type: "select", options: NEW.map((r) => [r, r + "%"]), def: 5 }, { id: "hsn", label: "HSN", type: "text" }, { id: "code", label: "Barcode or short code", type: "text" }, ...askCount]);
  const bill = fields([{ id: "disc", label: "Discount on the bill, %", type: "number", min: 0, max: 100 }, { id: "cust", label: "Customer name or phone", type: "text" }, { id: "pay", label: "Paid by", type: "select", options: ["Cash", "UPI", "Card", "Credit"].map((x) => [x, x]) }, { id: "got", label: "Cash received", type: "number", min: 0, show: (o) => o.pay === "Cash" }], () => draw());
  /** Name, discount and cash belong to one bill, not to the next. */
  const nextBill = () => { cart = []; for (const k of ["disc", "cust", "got"]) bill.set(k, ""); bill.val.disc = bill.val.got = null; draw(); };
  const q = el("input", { type: "search", placeholder: "Search an item, or scan a barcode and press Enter", "aria-label": "Find an item" }), grid = el("div.posg"), cl = el("ol.files"), tot = el("p", { "aria-live": "polite" }), m = meter(), res = el("div.plate.out", { hidden: true }), day = el("div"), rh = el("div"); let rep;
  const addTo = (x) => { const c = cart.find((y) => y.id === x.id); if (c) c.qty++; else cart.push({ ...x, qty: 1 }); draw(); };
  q.oninput = () => draw(); q.onkeydown = (e) => { if (e.key !== "Enter") return; e.preventDefault(); const v = q.value.trim().toLowerCase(); if (!v) return; const h = s.items.find((x) => x.code && x.code.toLowerCase() === v) || found()[0]; if (h) { addTo(h); q.value = ""; draw(); } else toast("No item matches that."); };
  const found = () => { const v = q.value.trim().toLowerCase(); return s.items.filter((x) => !v || (x.name + " " + (x.code || "")).toLowerCase().includes(v)); };
  /** The discount is one amount for the whole bill, as it is printed. What rounding line by line would add or lose goes to the largest line. */
  const lessOf = () => { const p = bill.val.disc || 0, gross = r2(cart.reduce((a, c) => a + r2(c.qty * c.price), 0)); return { gross, less: r2((gross * p) / 100) }; };
  const calc = () => tally((() => {
    const l = cart.map((c) => ({ ...c, disc: bill.val.disc || 0 })), { gross, less } = lessOf(), odd = r2(gross - less - l.reduce((a, c) => a + r2(c.qty * c.price * (1 - c.disc / 100)), 0));
    if (odd) l.reduce((a, c) => (c.qty * c.price > a.qty * a.price ? c : a)).odd = odd; return l;
  })(), { inter: false, inc: true, round: true, noTax: !s.shop.gstin?.trim() });
  const drop = (x) => {
    const at = s.items.findIndex((y) => y.id === x.id), kept = s.items[at], bs = () => [...rows.querySelectorAll("[data-at]")], n = bs().findIndex((b) => b.dataset.at === x.id), focus = (b) => (b || cq).focus({ preventScroll: true }); if (!kept) return toast(gone(x));
    change((d) => { d.items = d.items.filter((y) => y.id !== x.id); }); focus(bs()[Math.min(Math.max(n, 0), bs().length - 1)]);
    toast(`${x.name} is removed from the catalogue.`, { label: "Undo", run: () => { change((d) => { if (!d.items.some((y) => y.id === x.id)) d.items.splice(Math.min(at, d.items.length), 0, { ...kept }); }); focus(bs().find((b) => b.dataset.at === x.id)); } });
  }, gone = (x) => `${x.name} is not in the catalogue any more.`;
  /** The items in the catalogue, each with "Change". */
  const cq = el("input", { type: "search", autocomplete: "off", placeholder: "Search by name or code", "aria-label": "Find an item to change" }), rows = el("ul.stk-rows.stk-cat"), rest = el("p.small"), cat = el("div", {}, el("h3", {}, "Change or remove an item"), cq, rows, rest); cq.oninput = () => listed();
  function listed() {
    const v = cq.value.trim().toLowerCase(), h = s.items.filter((x) => !v || `${x.name} ${x.code || ""}`.toLowerCase().includes(v)); cat.hidden = !s.items.length;
    rows.replaceChildren(...h.slice(0, 6).map((x) => { const b = el("button.btn.ghost.small", { type: "button", "aria-label": `Change ${x.name}`, onclick: () => edit(x) }, "Change"); b.dataset.at = x.id; return el("li", {}, el("div", {}, el("b", {}, x.name), " ", el("small", {}, `₹${inr(x.price)}`)), b); }));
    rest.textContent = h.length > 6 ? `${plural(h.length - 6, "more item")}. Type more of the name.` : h.length ? "" : "No item matches that."; rest.hidden = !rest.textContent;
  }
  /** Only what was changed is written, so the id, the count and a change from another tab stay. */
  async function edit(x) {
    const rates = NEW.includes(+x.rate) ? NEW : [...NEW, +x.rate], REMOVE = {}, now = () => s.items.find((y) => y.id === x.id), bad = el("p.bad", { role: "alert", hidden: true });
    const f = fields([{ id: "name", label: "Item", type: "text", def: x.name }, { id: "price", label: "Price, tax included", type: "number", min: 0, step: 0.01, def: x.price }, { id: "rate", label: "GST rate", type: "select", options: rates.map((r) => [r, r + "%"]), def: +x.rate }, { id: "code", label: "Barcode or short code", type: "text", def: x.code || "" }, { id: "unit", label: "Counted in", type: "select", options: UNITS, def: x.unit || "", show: () => counted(now()) }], () => (bad.hidden = true));
    // The number itself is changed in the window for counting, which opens over this one. What was typed here stays
    const left = el("span"), more = el("button.btn.ghost.small", { type: "button", onclick: async () => { const y = now(); if (!y) return; await (counted(y) ? st.count(y) : st.goods(y, "Count an item")); x = { ...x, unit: now()?.unit }; f.set("unit", x.unit || ""); told(); } }), told = () => { const y = now(); left.textContent = countText(y); more.textContent = counted(y) ? "Count again" : "Start the count"; }; told();
    const v = await dialog("Change an item", el("div.stk-dlg", {}, f.box, el("p.stk-now", {}, left, more), el("p.small", {}, "Bills already made stay as they are."), bad), [{ label: "Save", value: () => { const o = f.val, name = o.name.trim(); if (!name || !(o.price > 0)) { bad.textContent = "Enter a name and a price."; bad.hidden = false; return false; } return { name, price: +o.price, rate: +o.rate, code: o.code.trim(), ...(counted(now()) && { unit: o.unit }) }; } }, { label: "Cancel", ghost: true, value: () => null }, { label: "Remove this item", ghost: true, value: () => REMOVE }]); if (v === REMOVE) return drop(x);
    const keys = v ? Object.keys(v).filter((k) => v[k] !== (k === "rate" ? +x.rate : x[k] ?? "")) : [];
    if (keys.length) {
      const set = (fn) => { change((d) => { const y = d.items.find((z) => z.id === x.id); if (y) fn(y); }); draw(); }, old = {}; let was, there = false;
      set((y) => { there = true; for (const k of keys) old[k] = y[k]; was = y.was; if (y.name !== v.name || y.price !== v.price) y.was = [[y.name, y.price], ...(y.was || [])].slice(0, 10); for (const k of keys) y[k] = v[k]; });
      if (there) toast(`${v.name} is changed.`, { label: "Undo", run: () => { set((y) => { for (const k of keys) if (old[k] === undefined) delete y[k]; else y[k] = old[k]; if (was) y.was = was; else delete y.was; }); back(); } }); else toast(gone(x));
    }
    const back = () => { if (!document.activeElement || document.activeElement === document.body) ([...rows.querySelectorAll("[data-at]")].find((b) => b.dataset.at === x.id) || cq).focus({ preventScroll: true }); }; back();
  }
  /** Everything that comes from the stored shop. draw() adds the bill being made. */
  function face() {
    grid.replaceChildren(...found().slice(0, 60).map((x) => el("button.btn.ghost", { type: "button", onclick: () => addTo(x) }, x.name, el("small", {}, "₹" + inr(x.price)), leftTag(x))));
    if (!s.items.length) grid.append(el("p.small", {}, "Add your first item under “Catalogue”."));
    listed(); old.hidden = !s.items.length || s.items.some(counted);
    const d = s.bills.filter((b) => b.date === today()), by = {}; d.forEach((b) => (by[b.pay] = (by[b.pay] || 0) + b.total));
    day.replaceChildren(el("h3", {}, "Today"), el("p", {}, d.length ? `${plural(d.length, "bill")}, ₹${inr(d.reduce((a, b) => a + b.total, 0))}. ` + Object.entries(by).map(([k, v]) => `${k} ₹${inr(v)}`).join(", ") : "No bills yet."), el("p.acts", {}, s.bills.length > 0 && el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("bills.csv", csv([["Bill", "Date", "Time", "Customer", "Paid by", "Taxable", "CGST", "SGST", "Total"], ...s.bills.map((b) => [b.no, dmy(b.date), b.time, b.cust, b.pay, b.taxable, b.cgst, b.sgst, b.total])])); download(x.blob, x.name); } }, "All bills (CSV)"), el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("shop-backup.json", JSON.stringify(s)); download(x.blob, x.name); } }, "Back up"), el("button.btn.ghost.small", { type: "button", onclick: restore }, "Restore")));
  }
  const stays = el("p.small", { role: "status", hidden: true });
  function draw() {
    face();
    const o = cart.filter((c) => s.items.some((x) => x.id === c.id && x.price !== c.price)); stays.hidden = !o.length; stays.textContent = o.map((c) => `${c.name} stays at ₹${inr(c.price)} in this bill. The catalogue now says ₹${inr(s.items.find((x) => x.id === c.id).price)}.`).join(" ");
    cl.replaceChildren(...cart.map((c) => el("li", {}, el("span", {}, el("b", {}, c.name), el("i", {}, `₹${inr(c.price)} each`)), el("button.ib", { type: "button", "aria-label": `One less ${c.name}`, onclick: () => { c.qty = r2(c.qty - 1); if (c.qty <= 0) cart = cart.filter((x) => x !== c); draw(); } }, "−"), (() => { const n = el("input", { type: "text", inputmode: "decimal", value: String(c.qty), "aria-label": `Quantity of ${c.name}`, style: { width: "64px", textAlign: "center" } }); n.onchange = () => { c.qty = Math.max(0, parseFloat(dot(n.value)) || 0); if (!c.qty) cart = cart.filter((x) => x !== c); draw(); }; return n; })(), el("button.ib", { type: "button", "aria-label": `One more ${c.name}`, onclick: () => { c.qty = r2(c.qty + 1); draw(); } }, "+"), el("b", { style: { width: "84px", textAlign: "end" } }, "₹" + inr(c.qty * c.price)))));
    const { t } = calc(); tot.replaceChildren(el("b", { style: { font: "600 28px var(--c)" } }, "₹" + inr(t.total)), bill.val.pay === "Cash" && bill.val.got > t.total ? `  Change ₹${inr(bill.val.got - t.total)}` : "");
    go.disabled = !cart.length; res.classList.toggle("late", cart.length > 0); // the next bill has begun
  }
  function restore() { const i = el("input", { type: "file", accept: ".json" }); i.onchange = async () => { try { const v = JSON.parse(await i.files[0].text()); if (!Array.isArray(v.items) || !Array.isArray(v.bills)) throw 0; if (s.items.length + s.bills.length && !(await dialog("Replace what is here?", el("p", {}, "The items and bills in this browser will be replaced by the backup."), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; wait = []; change((d) => Object.assign(d, { shop: v.shop || {}, items: v.items, bills: v.bills, n: +v.n || 0 })); location.reload(); } catch { toast("That is not a backup from this page."); } }; i.click(); }
  const addB = el("button.btn.ghost", { type: "button", onclick: () => { const v = it.val; if (!v.name.trim() || !(v.price > 0)) return toast("Enter a name and a price."); const x = { id: Date.now() + "" + Math.random(), name: v.name.trim(), price: +v.price, rate: +v.rate, hsn: v.hsn, code: v.code.trim(), ...startCount(v, today()) }; change((d) => d.items.push({ ...x })); for (const k of ["name", "price", "hsn", "code"]) it.set(k, ""); it.val.price = null; clearCount(it); draw(); toast("Added."); } }, "Add item");
  const go = el("button.btn.main", { type: "button", onclick: make }, "Generate bill");
  st = stock({ data: () => s, change, today, date: dmy, about: (x) => "₹" + inr(x.price) });
  const old = el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => st.goods(null, "Count an item") }, "Count an item you already have"));
  // Another tab made a bill or changed something
  const again = () => { const n = s.bills.length; load(); quiet = true; for (const k of ["name", "addr", "gstin", "upi", "w", "foot"]) if (s.shop[k] != null && s.shop[k] !== shop.val[k]) shop.set(k, s.shop[k]); quiet = false; draw(); st.refresh(); if (s.bills.length !== n) rep?.refresh(); };
  addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) again(); }); addEventListener("pageshow", (e) => { if (e.persisted) again(); });
  const see = el("button.btn.ghost", { type: "button", onclick: async () => { try { if (!rep) { const M = await import("./shopreport.js"); if (!rep) rh.append((rep = M.report({ data: () => s, today, closed: () => { see.focus({ preventScroll: true }); see.scrollIntoView({ block: "center" }); } })).box); } rep.open(); } catch (e) { console.warn(e); toast("The report did not load. Check your connection and try again."); } } }, "See a month");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Pick items"), q, grid, el("details", {}, el("summary", {}, "Catalogue: add or change an item"), it.box, el("p.acts", {}, addB), old, cat), el("details", { open: !s.shop.name }, el("summary", {}, "Shop details"), shop.box)), el("section.step", {}, el("h2", {}, "2. Bill"), cl, stays, bill.box, tot, el("p.acts", {}, go, el("button.btn.ghost", { type: "button", onclick: nextBill }, "Clear")), m.box, st.notice), el("section.step", {}, el("h2", {}, "3. Sales"), st.box, day, el("p.acts", {}, see), el("p.small", {}, "Items and bills are kept in this browser on this device only. Clearing browser data removes them, so back up often."))), res, rh);
  /** One bill at a time, also over two tabs, so that no number is given twice. */
  function make() { return navigator.locks ? navigator.locks.request(KEY, oneBill) : oneBill(); }
  async function oneBill() {
    try {
      if (!cart.length) return; load();
      if (!s.shop.name) throw new UserError("Enter your shop name under “Shop details”."); const g = gstin(s.shop.gstin); if (g) throw new UserError("GSTIN: " + g);
      const upi = (s.shop.upi || "").trim(); if (upi && !/^[\w.\-]{2,}@[a-z][a-z0-9]+$/i.test(upi)) throw new UserError("The UPI id under “Shop details” cannot be right, so its pay code would not work. A UPI id looks like name@bank.");
      const { lines, t } = calc(), P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), W = +s.shop.w * 2.8346, pad = 8, z = W < 180 ? 7.5 : 9, no = `${fy(today())}/${String(s.n + 1).padStart(5, "0")}`, time = new Date().toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" });
      const rows = [], C = (x, b, k = 1) => rows.push({ c: x, b, k }), LR = (a, b, bold) => rows.push({ l: a, r: b, b: bold }), HR = () => rows.push({ hr: 1 });
      const wrap = async (x, max, sz, b) => { const o = []; for (const p of String(x || "").split("\n")) { let l = ""; for (const w of p.split(" ")) { const y = l ? l + " " + w : w; if (l && (await measure(d, y, { size: sz, bold: b })) > max) { o.push(l); l = w; } else l = y; } o.push(l); } return o; };
      for (const x of await wrap(s.shop.name, W - 16, z * 1.5, 1)) C(x, 1, 1.5); for (const x of await wrap(s.shop.addr, W - 16, z)) C(x); const reg = (s.shop.gstin || "").trim(); if (reg) C("GSTIN " + reg.toUpperCase()); C(reg ? "TAX INVOICE" : "BILL OF SALE", 1); HR(); LR("Bill " + no, dmy(today())); LR(bill.val.cust || "", time); HR();
      for (const x of lines) { for (const y of await wrap(x.name, W - 16, z, 1)) rows.push({ l: y, r: "", b: 1 }); LR(`${x.qty} x ${inr(x.price)}${reg ? `  GST ${x.rate}%` : ""}`, inr(x.qty * x.price)); } HR();
      if (bill.val.disc) LR(`Discount ${bill.val.disc}%`, "-" + inr(lessOf().less)); if (reg) { LR("Taxable value", inr(t.taxable)); LR("CGST", inr(t.cgst)); LR("SGST", inr(t.sgst)); } if (t.off) LR("Round off", inr(t.off)); rows.push({ l: "TOTAL INR", r: inr(t.total), b: 1, k: 1.4 }); LR("Paid by", bill.val.pay); if (bill.val.pay === "Cash" && bill.val.got > t.total) { LR("Received", inr(bill.val.got)); LR("Change", inr(bill.val.got - t.total)); } HR(); 
      let qr; if (upi) { const x = (await L.qr())(0, "M"); x.addData(`upi://pay?pa=${upi}&pn=${encodeURIComponent(s.shop.name)}&am=${t.total.toFixed(2)}&cu=INR&tn=${encodeURIComponent(no)}`); x.make(); qr = x; }
      for (const x of await wrap(s.shop.foot, W - 16, z)) rows.push({ c: x, tail: 1 });
      const H = rows.reduce((a, r) => a + (r.hr ? 7 : z * 1.4 * (r.k || 1)), 0) + (qr ? 96 : 0) + 24, p = d.addPage([W, H]); let y = H - 10, drawn = !qr;
      for (const r of rows) {
        if (r.tail && !drawn) { drawn = true; const n = qr.getModuleCount(), u = 88 / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (qr.isDark(i, j)) p.drawRectangle({ x: W / 2 - 44 + j * u, y: y - 4 - (i + 1) * u, width: u + 0.05, height: u + 0.05 }); y -= 96; }
        if (r.hr) { y -= 3; p.drawLine({ start: { x: pad, y }, end: { x: W - pad, y }, thickness: 0.5, dashArray: [2, 2] }); y -= 4; continue; }
        const sz = z * (r.k || 1); y -= sz * 1.4; const o = { y: y + sz * 0.3, size: sz, bold: !!r.b };
        if (r.c != null) await drawLine(d, p, r.c, { ...o, x: (W - (await measure(d, r.c, o))) / 2 }); else { await drawLine(d, p, r.l, { ...o, x: pad }); if (r.r) await drawLine(d, p, r.r, { ...o, x: W - pad - (await measure(d, r.r, o)) }); }
      }
      d.setTitle("Bill " + no); const pdf = await savePdf(d); const n = s.n + 1, b = { no, date: today(), time, cust: bill.val.cust, pay: bill.val.pay, taxable: t.taxable, cgst: t.cgst, sgst: t.sgst, total: t.total, its: lines.map((x) => [x.name, x.qty, x.price, r2(x.taxable + x.cgst + x.sgst), ...(counted(s.items.find((y) => y.id === x.id)) ? [x.id] : [])]) };
      const said = change((v) => { v.n = Math.max(+v.n || 0, n); v.bills.push(b); sell(v.items, lines); }, () => keepShop(KEY, s)); st.billed(lines);
      results(res, [out(`bill-${no.replace(/[\\/:*?"<>|]+/g, "-")}.pdf`, pdf)], { note: ["Use Preview to print on a receipt printer.", said === false ? "This browser did not save this bill, because its storage is full or turned off. Download the bill and note the total yourself." : said].filter(Boolean).join(" ") }); nextBill(); rep?.refresh(); res.hidden = false; m.done();
    } catch (e) { m.fail(e); }
  }
  draw(); st.refresh();
}
export default { "gst-invoice": { mount: invoice }, "pos-billing": { mount: pos } };
