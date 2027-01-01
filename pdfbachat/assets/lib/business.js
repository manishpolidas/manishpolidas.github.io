// GST invoice and shop billing. Everything typed here stays in localStorage on this device.
import { el, L, out, esc, UserError, drawLine, measure, savePdf, download, plural } from "./core.js";
import { fields, results, meter, toast, dialog, busy, trackLate } from "./ui.js";
import { repeater } from "./repeat.js";
import { challans, stand, fits as chalFit, NAME as CHALLAN } from "./challan.js";
import { orders, fits as ordFit, NAME as ORDER } from "./order.js";
import { amount, numberOf, watch, under } from "./amount.js";
import { stock, sell, counted, leftTag, askCount, startCount, clearCount, countText, UNITS } from "./stock.js";

export const STATES = { "01": "Jammu and Kashmir", "02": "Himachal Pradesh", "03": "Punjab", "04": "Chandigarh", "05": "Uttarakhand", "06": "Haryana", "07": "Delhi", "08": "Rajasthan", "09": "Uttar Pradesh", 10: "Bihar", 11: "Sikkim", 12: "Arunachal Pradesh", 13: "Nagaland", 14: "Manipur", 15: "Mizoram", 16: "Tripura", 17: "Meghalaya", 18: "Assam", 19: "West Bengal", 20: "Jharkhand", 21: "Odisha", 22: "Chhattisgarh", 23: "Madhya Pradesh", 24: "Gujarat", 26: "Dadra and Nagar Haveli and Daman and Diu", 27: "Maharashtra", 29: "Karnataka", 30: "Goa", 31: "Lakshadweep", 32: "Kerala", 33: "Tamil Nadu", 34: "Puducherry", 35: "Andaman and Nicobar Islands", 36: "Telangana", 37: "Andhra Pradesh", 38: "Ladakh", 97: "Other territory" };
const UTGST = ["04", "26", "31", "35", "38", "97"], stOpts = Object.entries(STATES).sort((a, b) => a[1].localeCompare(b[1])).map(([k, v]) => [k, `${v} (${k})`]);
const NEW = [18, 5, 12, 40, 3, 1.5, 0.25, 0], OLD = [18, 5, 12, 28, 3, 1.5, 0.25, 0];
const pct = (r) => [r, r === 12 ? "12% (bricks, roofing tiles)" : r + "%"];
export const ratesFor = (date) => (date && date > "2017-07" && date < "2025-09-22" ? OLD : NEW);
export function gstin(s) {
  s = (s || "").trim().toUpperCase(); if (!s) return null;
  if (!/^\d{2}[A-Z]{5}\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]$/.test(s) || !STATES[s.slice(0, 2)]) return "This does not have the shape of a GSTIN (15 characters, such as 29ABCDE1234F1Z5).";
  const A = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; let t = 0;
  for (let i = 0; i < 14; i++) { const p = A.indexOf(s[i]) * (i % 2 ? 2 : 1); t += Math.floor(p / 36) + (p % 36); }
  return A[(36 - (t % 36)) % 36] === s[14] ? null : "The last character does not match, so there is a typing mistake somewhere.";
}
const r2 = (n) => Math.round(+(n * 100).toPrecision(15)) / 100; // 10.075 * 100 is 1007.4999999999999 to the computer, and has to be 10.08
/** A price as it was typed: with a third or fourth figure behind the point where there is one, so that the line adds up. */
export const rated = (n) => (n < 0 ? "-" : "") + Math.abs(n).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 4 });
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
    const g = i.qty * i.price * (1 - (i.disc || 0) / 100) + (i.odd || 0), rt = noTax ? 0 : +i.rate, all = r2(g), tax = inc && !noTax ? (g * rt) / (100 + rt) : (all * rt) / 100;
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
const PAPER = `body{font:12px/1.45 Arial,Helvetica,sans-serif;color:#17130F}h1{font-size:21px;margin:4px 0}h2{font-size:18px;margin:0 0 6px}h3{font-size:13px;margin:14px 0 4px}table{width:100%;border-collapse:collapse}td,th{vertical-align:top;text-align:left}.n{text-align:right}.top td{width:50%;padding:0}.to{border-top:2px solid #17130F;margin:12px 0;padding-top:8px}.it th{border-bottom:2px solid #17130F;padding:5px 6px}.it td{border-bottom:1px solid #D9D0C0;padding:5px 6px}.tot{width:260px;margin:10px 0 0 auto}.tot td{padding:3px 6px}.g td{border-top:2px solid #17130F}.foot{margin-top:18px}`;
/** The paper, for the PDF and for the picture beside the form. The tax is always worked out here, from the items. pic: the address of the logo. */
async function paperOf(A, o, use, pic) {
  const k = optOf(A, o), { lines, t } = tally(use, k), st = UTGST.includes(A.state) ? "UTGST" : "SGST", n = (x) => `<td class="n">${x}</td>`, br = (x) => esc(x || "").replace(/\n/g, "<br>");
  const rate = {}; for (const x of lines) { const q = (rate[(x.hsn || "-") + "|" + (k.noTax ? 0 : x.rate)] ||= { hsn: x.hsn || "-", rate: k.noTax ? 0 : x.rate, taxable: 0, igst: 0, cgst: 0, sgst: 0 }); for (const y of ["taxable", "igst", "cgst", "sgst"]) q[y] = r2(q[y] + x[y]); }
  const logo = pic ? `<img src="${pic}" style="max-height:60px;max-width:170px">` : "";
  const upi = o.kind !== "Credit note" && t.total > 0 && (A.bank || "").match(/[\w.\-]{2,}@[a-zA-Z][a-zA-Z0-9]+(?![\w.])/)?.[0]; let qr = "";
  if (upi) { const q = (await L.qr())(0, "M"); q.addData(`upi://pay?pa=${upi}&pn=${encodeURIComponent(A.name)}&am=${dueTo(o, t).toFixed(2)}&cu=INR&tn=${encodeURIComponent(o.no)}`); q.make(); qr = `<img src="${q.createDataURL(4, 4)}" style="width:92px;height:92px"><div>Scan to pay by UPI</div>`; }
  const html = `<table class="top"><tr><td>${logo}<h1>${esc(A.name)}</h1>${br(A.addr)}<br>${esc(A.contact || "")}${A.gstin ? `<br><b>GSTIN: ${esc(A.gstin.trim().toUpperCase())}</b>` : ""}<br>State: ${STATES[A.state]} (${A.state})</td><td style="text-align:right"><h2>${o.kind.toUpperCase()}</h2><b>No. ${esc(o.no)}</b><br>Date: ${dmy(o.date)}${o.due ? `<br>Pay by: ${dmy(o.due)}` : ""}${o.ref && /note/i.test(o.kind) ? `<br>Against: ${esc(o.ref)}` : ""}${o.chal ? `<br>Challan: ${o.chal.map((c) => `<span style="white-space:nowrap">${esc(c)}</span>`).join(", ")}` : ""}<br>Reverse charge: ${o.rcm ? "Yes" : "No"}</td></tr></table>
<div class="to"><b>Bill to</b><br><b>${esc(o.bname)}</b><br>${br(o.baddr)}${o.bgstin ? `<br>GSTIN: ${esc(o.bgstin.trim().toUpperCase())}` : ""}${o.kind === "Export invoice" && o.country ? `<br>Country of destination: ${esc(o.country)}` : ""}<br>Place of supply: ${o.pos === "96" ? "Outside India" : `${STATES[o.pos]} (${o.pos})`}</div>
${o.kind === "Export invoice" ? `<p>${o.lut ? "Supply meant for export under letter of undertaking without payment of integrated tax" : "Supply meant for export on payment of integrated tax"}</p>` : ""}
<table class="it"><thead><tr><th>#</th><th>Item</th><th>HSN/SAC</th><th class="n">Qty</th><th class="n">Rate</th>${lines.some((x) => x.disc) ? '<th class="n">Disc %</th>' : ""}<th class="n">Taxable</th>${k.noTax ? "" : '<th class="n">GST %</th><th class="n">GST</th>'}<th class="n">Amount</th></tr></thead><tbody>${lines.map((x, i) => `<tr><td>${i + 1}</td><td>${esc(x.name)}</td><td>${esc(x.hsn)}</td>${n(x.qty + " " + esc(x.unit))}${n(rated(x.price))}${lines.some((y) => y.disc) ? n(x.disc || 0) : ""}${n(inr(x.taxable))}${k.noTax ? "" : n(x.rate) + n(inr(x.igst + x.cgst + x.sgst))}${n(inr(x.taxable + x.igst + x.cgst + x.sgst))}</tr>`).join("")}</tbody></table>
<table class="tot"><tr><td>Taxable value</td>${n(inr(t.taxable))}</tr>${k.noTax ? "" : k.inter ? `<tr><td>IGST</td>${n(inr(t.igst))}</tr>` : `<tr><td>CGST</td>${n(inr(t.cgst))}</tr><tr><td>${st}</td>${n(inr(t.sgst))}</tr>`}${t.off ? `<tr><td>Round off</td>${n(inr(t.off))}</tr>` : ""}<tr class="g"><td><b>Total (INR)</b></td><td class="n"><b>${inr(t.total)}</b></td></tr></table>
<p><b>${words(t.total)}</b></p>${dueTo(o, t) !== t.total ? `<p><b>GST is payable by the customer to the government under reverse charge. Amount to ${o.kind === "Credit note" ? "credit" : "pay"} without GST: ₹${inr(dueTo(o, t))}</b></p>` : ""}${k.noTax ? "" : `<h3>Tax summary</h3><table class="it"><thead><tr><th>HSN/SAC</th><th class="n">Taxable</th><th class="n">Rate %</th>${k.inter ? '<th class="n">IGST</th>' : `<th class="n">CGST</th><th class="n">${st}</th>`}</tr></thead><tbody>${Object.values(rate).map((q) => `<tr><td>${esc(q.hsn)}</td>${n(inr(q.taxable))}${n(q.rate)}${k.inter ? n(inr(q.igst)) : n(inr(q.cgst)) + n(inr(q.sgst))}</tr>`).join("")}</tbody></table>`}
<table class="top foot"><tr><td>${A.bank ? `<b>Payment</b><br>${br(A.bank)}<br>` : ""}${qr}${o.notes ? `<p>${br(o.notes)}</p>` : ""}</td><td style="text-align:right">For <b>${esc(A.name)}</b><br><br><br><br>Authorised signatory</td></tr></table>`;
  return { html, t, rate };
}
/** One invoice as a PDF. */
async function pdfOf(A, o, use) {
  const { html, t, rate } = await paperOf(A, o, use, A.logo ? await dataUrl(A.logo) : "");
  const { htmlToPdf } = await import("./html2pdf.js");
  const pdf = await htmlToPdf(html, { size: [595.28, 841.89], margin: 36, labels: "en", title: `${o.kind} ${o.no}`, css: PAPER });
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
  const full = { baddr: o.baddr, due: o.due, ref: o.ref, ...(o.kind === "Export invoice" && o.country && { country: o.country }), lut: !!o.lut, inc: !!o.inc, round: !!o.round, rcm: !!o.rcm, notes: o.notes, items: use.map(({ name, hsn, qty, unit, price, disc, rate }) => ({ name, hsn, qty, unit, price, disc: disc || 0, rate: +rate })), by: { name: A.name, gstin: A.gstin, state: A.state }, logo: !!A.logo, ...(from && { from }) };
  return { kind: o.kind, no: o.no, date: o.date, bname: o.bname, bgstin: o.bgstin, pos: o.pos, total: t.total, ...(dueTo(o, t) !== t.total && { pay: dueTo(o, t) }), rates, ...(JSON.stringify(full).length <= ONE && { full }) };
}
/** Asks before an invoice is made without something that the rules want on it. -> true: go on, or the box to fill in */
async function whole0(o, use, k) {
  const l = [], t = tally(use, k).t, no = (s) => !String(s || "").trim(); if (/note/i.test(o.kind) && no(o.ref)) l.push(["ref", "the number and date of the invoice it belongs to"]); if (o.kind === "Export invoice" && no(o.country)) l.push(["country", "the country it goes to"]);
  if (/^(Tax|Export) invoice$|note/i.test(o.kind) && no(o.bgstin) && t.taxable >= 50000) { if (no(o.bname)) l.push(["bname", "the name of the customer"]); if (no(o.baddr)) l.push(["baddr", "the address of the customer"]); } if (!l.length) return true;
  const go = await dialog("Something is missing", el("div", {}, el("p", {}, `The GST rules ask for this on ${/^[aeiou]/i.test(o.kind) ? "an" : "a"} ${o.kind.toLowerCase()}:`), el("ul", {}, l.map((x) => el("li", {}, x[1][0].toUpperCase() + x[1].slice(1))))), [{ label: "Fill it in", value: () => 0 }, { label: "Make it without", ghost: true, value: () => 1 }]); return go === 1 || l[0][0];
}
/** Asks before a named item goes on the paper without a price or a quantity. true: go on. priced: missing rates were already asked about. */
async function noPrice(use, priced) {
  const l = use.filter((i) => !i.qty || (!priced && !i.price)), what = (i) => (i.qty ? "no price" : i.price || priced ? "no quantity" : "no price and no quantity"); if (!l.length) return true;
  return !!(await dialog(l.length === 1 ? `“${l[0].name.trim()}” has ${what(l[0])}` : `${l.length} items have ${l.every((i) => i.qty) ? "no price" : l.every((i) => i.price) ? "no quantity" : "no price or no quantity"}`, el("div", {}, l.length > 1 && el("p", {}, l.slice(0, 5).map((i) => i.name.trim()).join(", ") + (l.length > 5 ? ` and ${l.length - 5} more` : "") + "."), el("p", {}, `${l.length === 1 ? "It" : "They"} would be on the paper at ₹0.00.`)), [{ label: l.every((i) => i.qty) ? "Add the price" : "Go back and add it", value: () => null }, { label: "Make it anyway", ghost: true, value: () => true }]));
}
/** The words under a box of a fields() group, made when they are first needed. at(f, id) gives { input, say }, clear(f, id) takes the words away. */
function boxes() {
  const all = new Map(), at = (f, id) => { const g = all.get(f) || all.set(f, {}).get(f); return (g[id] ||= (() => { const row = f.box.children[Object.keys(f.val).indexOf(id)], input = row.querySelector("input,select,textarea"); return { input, row, say: under(row, input) }; })()); };
  return { at, has: (f, id) => !!all.get(f)?.[id], clear: (f, id) => all.get(f)?.[id]?.say("") };
}
const goTo = (n) => { n.focus({ preventScroll: true }); n.scrollIntoView({ block: "center" }); };
function invoice(root) {
  const KEY = "pb-inv", s = get(KEY, { seller: {}, buyers: [], reg: [] });
  const kinds = [["Tax invoice", "Tax invoice"], ["Bill of supply", "Bill of supply (no tax)"], ["Credit note", "Credit note"], ["Debit note", "Debit note"], ["Export invoice", "Export invoice"], ["Proforma invoice", "Proforma or quotation"], [CHALLAN, CHALLAN], [ORDER, ORDER]];
  const next = (date = today()) => { const f = fy(date), last = s.reg.filter((r) => r.no.startsWith("INV/" + f + "/")).map((r) => +r.no.split("/").pop() || 0); return `INV/${f}/${String(Math.max(0, ...last) + 1).padStart(4, "0")}`; };
  const V = (id, label, o = {}) => ({ id, label, type: "text", ...o });
  let auto = next(), day = today(), mute = false, made = null, making = false; // auto: the number the page gave, day: the date it gave, made: the invoice that still stands in the form
  let home = s.seller.state || "29"; // the place of supply follows it until another one is chosen
  const a = fields([V("name", "Business name", { def: s.seller.name }), V("addr", "Address", { type: "area", rows: 2, def: s.seller.addr }), V("gstin", "Your GSTIN", { def: s.seller.gstin, hint: "Leave empty if not registered" }), V("state", "Your state", { type: "select", options: stOpts, def: s.seller.state || "29" }), V("contact", "Phone and email", { def: s.seller.contact }), V("bank", "Bank or UPI details", { type: "area", rows: 2, def: s.seller.bank, hint: "Printed at the foot. A UPI id on its own line also prints a pay QR." }), V("logo", "Logo", { type: "file", accept: "image/*" })], (v, id) => { if (mute) return; clear(a, id); if (id === "gstin") { check(a, id); if (!gstin(v.gstin) && v.gstin) a.set("state", v.gstin.trim().slice(0, 2)); } if (id === "state") { if (b.val.pos === home && !(b.val.bgstin || "").trim()) b.set("pos", v.state); home = v.state; } show(); ch.sellerChanged(); po.sellerChanged(); });
  const b = fields([V("kind", "Document", { type: "select", options: kinds }), V("no", "Number", { def: auto, hint: "At most 16 characters, in one unbroken series for the year" }), V("date", "Date", { type: "date", def: today() }), V("due", "Pay by", { type: "date" }), V("ref", "Original invoice no. and date", { show: (o) => /note/i.test(o.kind) }), V("country", "Country it goes to", { show: (o) => o.kind === "Export invoice" }), V("bname", "Customer name"), V("baddr", "Customer address", { type: "area", rows: 2 }), V("bgstin", "Customer GSTIN", { hint: "For business customers" }), V("pos", "Place of supply", { type: "select", options: [...stOpts, ["96", "Outside India"]], def: s.seller.state || "29", hint: "Decides CGST and SGST, or IGST" }), V("lut", "Export under LUT, no tax charged", { type: "check", show: (o) => o.kind === "Export invoice" }), V("inc", "Prices include GST", { type: "check" }), V("round", "Round to the nearest rupee", { type: "check", def: true }), V("rcm", "Tax payable on reverse charge", { type: "check" }), V("notes", "Notes", { type: "area", rows: 2, def: s.seller.notes })], (v, id) => { if (mute) return; clear(b, id); if (id === "bgstin") { check(b, id); if (v.bgstin && !gstin(v.bgstin)) b.set("pos", v.bgstin.trim().slice(0, 2)); } if (id === "kind") { check(a, "gstin"); const d = { [CHALLAN]: ch, [ORDER]: po }[v.kind]; if (d) { b.set("kind", was); res.hidden = true; return d.open(); } if (v.kind !== was) res.hidden = true; const ex = "Export invoice"; if (v.kind === ex && v.pos === home) b.set("pos", "96"); if (was === ex && v.kind !== ex && v.pos === "96") b.set("pos", home); was = v.kind; } if (id === "date") { const y = b.val.no.match(/^INV\/(\d\d-\d\d)\/\d+$/); if (v.date && y && y[1] !== fy(v.date)) b.set("no", (auto = next(v.date))); draw(); } show(); });
  const { at, has, clear } = boxes(), check = (f, id) => { const g = f.val[id] || ""; if (has(f, id) || g.length > 14) at(f, id).say(g.length > 14 ? gstin(g) : ""); };
  const blank = (rate = 18) => ({ name: "", hsn: "", qty: "1", unit: "Nos", price: "", disc: "", rate });
  let rp, ch, po, was = kinds[0][0]; let items = [blank()]; // quantity, rate and discount stay as they were typed
  /** One item with its numbers. NaN where a box cannot be read. */
  const nums = (i) => ({ name: i.name, hsn: i.hsn, qty: numberOf(i.qty, { cur: "" }) ?? 0, unit: i.unit, price: numberOf(i.price) ?? 0, disc: numberOf(i.disc, { cur: "", unit: "%" }) ?? 0, rate: +i.rate });
  const odd = (i) => [i.qty, i.price, i.disc].some(isNaN) || i.disc > 100, some = (i) => i.name.trim() || i.price.trim() || i.hsn.trim() || i.disc.trim();
  const tb = el("div"), sum = el("div"), m = meter(), res = el("div.plate.out", { hidden: true }), reg = el("div"), marks = new Map();
  function draw() {
    const rs = ratesFor(b.val.date); marks.clear();
    tb.replaceChildren(...items.map((it, i) => {
      const w = {}; marks.set(it, w);
      const c = (k, lab, how, ok) => { const n = el("input", { type: "text", value: it[k], autocomplete: "off", "data-k": k, "aria-label": `${lab}, item ${i + 1}`, inputmode: how ? "decimal" : null }), l = el("label.bz-" + k, {}, el("span", {}, lab), n); w[k] = { input: n, lab, ...(how ? watch(l, n, how, ok) : { say: under(l, n) }) }; n.addEventListener("input", () => { it[k] = n.value; w.name.say(""); show(); }); return l; };
      if (!rs.includes(+it.rate)) it.rate = 18; const sl = el("select", { "aria-label": `GST rate, item ${i + 1}`, onchange: () => { it.rate = +sl.value; show(); } }, rs.map((r) => el("option", { value: String(r), selected: +it.rate === r }, r + "%")));
      return el("div.bz", {}, c("name", "Item or service"), c("qty", "Quantity", { cur: "" }), c("unit", "Unit"), c("price", "Rate", {}), c("disc", "Discount %", { cur: "", unit: "%" }, (n) => n > 100 && "A discount can be at most 100%."), c("hsn", "HSN or SAC"), el("label", {}, el("span", {}, "GST %"), sl), el("button.ib", { type: "button", "aria-label": `Remove item ${i + 1}`, disabled: items.length < 2, onclick: () => { items.splice(i, 1); draw(); } }, "×"));
    }));
    for (const w of marks.values()) for (const k of ["qty", "price", "disc"]) w[k].look(true); show();
  }
  const opt = () => optOf(a.val, b.val);
  function show() {
    if (!making) m.done(); const l = items.map(nums), bad = l.some(odd), { t } = tally(bad ? [] : l, opt()), i = opt(); rp?.refresh(); ch?.look(l); paint();
    sum.replaceChildren(el("p", { "aria-live": "polite" }, ...(bad ? ["The total comes when the marked box is right."] : [i.noTax ? "" : `Taxable ${inr(t.taxable)} · ` + (i.inter ? `IGST ${inr(t.igst)}` : `CGST ${inr(t.cgst)} · ${UTGST.includes(a.val.state) ? "UTGST" : "SGST"} ${inr(t.sgst)}`) + " · ", el("b", {}, "Total ₹" + inr(t.total)), dueTo(b.val, t) !== t.total ? /credit/i.test(b.val.kind) ? ` · To credit without GST (reverse charge): ₹${inr(dueTo(b.val, t))}` : ` · The customer pays you ₹${inr(dueTo(b.val, t))} and pays the GST to the government (reverse charge)` : ""])));
    const stands = asMade(), n = items.filter((x) => x.name.trim()).length; bsum.textContent = stands ? `${made.no} is made` : bad ? "Check the marked box" : n ? `${plural(n, "item")}, ₹${inr(t.total).replace(/\.00$/, "")}` : "No items yet"; go.textContent = stands ? "Next invoice" : "Make the PDF"; keep();
  }
  /* The paper beside the form. It waits for a pause in the typing, and while a box cannot be read the last one stays. */
  const { fold, sheet, fit } = stand("How the invoice will look", PAPER.replace("body{", ".sheet{")), late = el("p.small", { hidden: true }, "This is the paper from before. It follows when the marked box is right."); fold.children[0].after(late); let soon = 0, turn = 0, pic = null, picUrl = "";
  const paint = () => { clearTimeout(soon); if (fold.open) soon = setTimeout(async () => {
    const mine = ++turn, l = items.filter(some).map(nums); late.hidden = !l.some(odd); if (!late.hidden) return;
    if (a.val.logo !== pic) { if (picUrl) URL.revokeObjectURL(picUrl); pic = a.val.logo; picUrl = pic ? URL.createObjectURL(pic) : ""; }
    try { const { html } = await paperOf(a.val, b.val, l, picUrl); if (mine === turn) { sheet.innerHTML = html; fit(); } } catch (e) { console.warn(e); }
  }, 150); }; fold.addEventListener("toggle", paint);
  /* What is typed and not made yet stays in this browser, apart from the list. It is written only when the form differs from an empty one, so opening the page saves nothing. */
  const DRAFT = "pb-invoice-draft", OWN = ["name", "addr", "gstin", "state", "contact", "bank"], text = (v) => (v == null ? "" : String(v)), kept = el("small.iv-kept", { role: "status" }), said = el("div.ch-from.iv-said"); let timer = 0, base = "", stuck = false, stored = false;
  const raw = () => ({ b: { ...b.val }, items: items.map((i) => ({ ...i })), auto, made, link: ch?.held() || null });
  /** Only what the person changed: business details that are not saved yet, and a number or a date only when it was typed. */
  function mine() {
    const x = {}, y = { ...b.val }; for (const k of OWN) if (text(a.val[k]) !== text(s.seller[k] ?? (k === "state" ? "29" : ""))) x[k] = text(a.val[k]);
    if (y.no === auto) delete y.no; if (y.date === day) delete y.date; if (y.pos === home) delete y.pos; return JSON.stringify({ v: 1, a: x, b: y, items });
  }
  const whole = () => JSON.stringify([a.val, a.val.logo?.name, b.val, items]), asMade = () => !!made && whole() === made.form, changed = () => !asMade() && mine() !== base;
  const forget = () => { clearTimeout(timer); timer = 0; stuck = false; if (stored) try { delete localStorage[DRAFT]; } catch { } stored = false; };
  function write() {
    clearTimeout(timer); timer = 0; const l = ch.held(); if (!changed()) forget();
    else try { localStorage[DRAFT] = JSON.stringify({ ...JSON.parse(mine()), ...(a.val.logo && { logo: 1 }), ...(l && { link: l }) }); stored = true; stuck = false; } catch { stuck = true; } keptSay();
  }
  const keptSay = () => { kept.textContent = stuck ? "Not saved in this browser" : stored ? "Saved in this browser" : ""; anew.hidden = !stored && !stuck && !changed(); said.hidden = anew.hidden && !news.textContent && back.hidden; };
  function keep() { if (base) { clearTimeout(timer); timer = setTimeout(write, 400); keptSay(); } }
  const news = el("span", { role: "status" }), anew = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: () => swap(null, "The form is empty again.") }, "Start a new one"), back = el("button.btn.ghost.small", { type: "button", hidden: true }, "Put back what was there"); said.append(news, back, anew);
  /** Puts another invoice in the form, or an empty one. */
  function load(r) {
    mute = true; try {
      const k = r ? r.b.kind : b.val.kind, z = { kind: k, no: "", date: r ? day : b.val.date, due: "", ref: "", country: "", bname: "", baddr: "", bgstin: "", pos: k === "Export invoice" ? "96" : home, lut: b.val.lut, inc: b.val.inc, round: b.val.round, rcm: false, notes: b.val.notes, ...r?.b };
      auto = next(z.date); if (!z.no || z.no === r?.auto) z.no = auto; for (const id in z) if (id in b.val) b.set(id, z[id]); was = z.kind;
    } finally { mute = false; }
    items = r?.items.length ? r.items.map((i) => ({ ...i })) : [blank(items.at(-1)?.rate)]; made = r?.made || null; for (const id in b.val) clear(b, id); ch.hold(r?.link); draw(); if (!r) base = mine(); ch.refresh();
  }
  function swap(r, words) { const old = raw(), had = changed(); load(r); news.textContent = words; back.hidden = !had; back.onclick = () => swap(old, "It is back."); write(); top2.focus({ preventScroll: true }); top2.scrollIntoView({ block: "start" }); }
  /** After one is made. The customer, dates and items of the last one never go into the next in silence. */
  function another() { load(null); news.textContent = ""; back.hidden = true; keptSay(); if (matchMedia("(pointer:coarse)").matches) top2.focus({ preventScroll: true }); else at(b, "bname").input.focus({ preventScroll: true }); steps[0].scrollIntoView({ block: "start" }); }
  /** Fills the form with what was kept the last time. A draft that does not fit is left alone and never breaks the page. */
  function recall() {
    let v; try { v = JSON.parse(localStorage[DRAFT] || "null"); } catch { return; } const obj = (x) => x && typeof x === "object" && !Array.isArray(x), date = (x) => x === "" || /^\d{4}-\d\d-\d\d$/.test(x); if (!obj(v) || v.v !== 1 || !obj(v.a) || !obj(v.b) || !Array.isArray(v.items)) return;
    const y = {}; for (const k in b.val) { const x = v.b[k]; if (typeof x !== typeof b.val[k] || (/^(date|due)$/.test(k) && !date(x)) || (k === "pos" && x !== "96" && !STATES[x]) || (k === "kind" && (x === CHALLAN || x === ORDER || !kinds.some(([q]) => q === x)))) continue; y[k] = x; }
    mute = true; try { for (const k of OWN) if (typeof v.a[k] === "string" && (k !== "state" || STATES[v.a[k]])) a.set(k, v.a[k]); home = a.val.state; } finally { mute = false; }
    load({ b: { kind: b.val.kind, pos: home, ...y }, items: v.items.filter(obj).map((i) => ({ ...blank(), ...Object.fromEntries(["name", "hsn", "qty", "unit", "price", "disc"].map((k) => [k, text(i[k])])), rate: +i.rate || 0 })), link: obj(v.link) ? v.link : null });
    stored = true; const who = b.val.bname.trim(); news.textContent = (who ? `Your invoice for ${who} is still here.` : "What you typed last time is still here.") + (v.logo ? " Pictures are not kept, so choose the logo again." : ""); check(a, "gstin"); check(b, "bgstin"); keptSay();
  }
  addEventListener("pagehide", () => timer && write()); document.addEventListener("visibilitychange", () => document.hidden && timer && write()); addEventListener("beforeunload", (e) => { if (timer) write(); if (stuck && changed()) e.preventDefault(); });
  const backB = () => el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("invoice-backup.json", JSON.stringify(s)); download(x.blob, x.name); } }, "Back up"), restB = () => el("button.btn.ghost.small", { type: "button", onclick: () => { const i = el("input", { type: "file", accept: ".json" }); i.onchange = async () => { try { const v = JSON.parse(await i.files[0].text()); if (!v.seller || !Array.isArray(v.buyers) || !Array.isArray(v.reg) || !v.reg.every((r) => typeof r?.no === "string" && Array.isArray(r.rates)) || (v.chal !== undefined && !chalFit(v.chal)) || (v.ord !== undefined && !ordFit(v.ord))) throw 0; const kc = !v.chal?.length && s.chal?.length, ko = !v.ord?.length && s.ord?.length; if (s.reg.length + s.buyers.length + (s.chal?.length || 0) + (s.ord?.length || 0) && !(await dialog("Replace what is here?", el("p", {}, `The invoices, ${s.chal?.length && !kc ? "challans, " : ""}${s.ord?.length && !ko ? "purchase orders, " : ""}customers${remsOf(s.rem).length ? ", reminder notes" : ""} and business details in this browser will be replaced by the backup.${kc ? ` It has no delivery challans in it, so your ${plural(kc, "challan")} will stay.` : ""}${ko ? ` It has no purchase orders in it, so your ${plural(ko, "order")} will stay.` : ""}`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; if (put(KEY, { seller: v.seller, buyers: v.buyers, reg: v.reg, ...((kc || v.chal?.length) && { chal: kc ? s.chal : v.chal }), ...((ko || v.ord?.length) && { ord: ko ? s.ord : v.ord }), ...(remsOf(v.rem).length && { rem: remsOf(v.rem) }) })) { loose(); location.reload(); } } catch { toast("That is not a backup from this page."); } }; i.click(); } }, "Restore a backup");
  /** The business details of a backup count, not those of an invoice that is not finished. */
  const loose = () => { if (timer) write(); try { const v = JSON.parse(localStorage[DRAFT] || "null"); if (v?.a) localStorage[DRAFT] = JSON.stringify({ ...v, a: {} }); } catch { } };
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
    reg.replaceChildren(el("section.step", {}, ...(s.reg.length ? [el("h2", {}, "Invoices made in this browser"), el("p.small", {}, plural(s.reg.length, "document") + ". Clearing browser data removes this list, so export it often."), el("table.t", {}, el("tbody", {}, s.reg.slice(-8).reverse().map((r) => el("tr", {}, el("td", {}, r.no), el("td", {}, dmy(r.date)), el("td", {}, r.bname, told(r)), el("td", {}, "₹" + inr(r.total)))))), el("p.acts", {}, owing().length > 0 && el("button.btn.ghost.small.rmd-ask", { type: "button", onclick: remind }, "Remind about payment"), el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("sales-register.csv", csv([["Type", "Number", "Date", "Customer", "GSTIN", "Place of supply", "Rate %", "Taxable", "IGST", "CGST", "SGST/UTGST", "Invoice total"], ...s.reg.flatMap((r) => r.rates.map((q) => [r.kind, r.no, dmy(r.date), r.bname, r.bgstin, r.pos, q.rate, q.taxable, q.igst, q.cgst, q.sgst, r.total]))])); download(x.blob, x.name); } }, "Sales register (CSV)"), backB(), restB(), el("button.btn.ghost.small", { type: "button", onclick: async () => { if (await dialog("Clear the list?", el("p", {}, `This removes the invoice list${s.chal?.length ? `, ${plural(s.chal.length, "delivery challan")}` : ""}${s.ord?.length ? `, ${plural(s.ord.length, "purchase order")}` : ""} and saved business details from this browser.`), [{ label: "Clear", value: () => true }, { label: "Keep", ghost: true, value: () => null }])) { s.reg = []; s.seller = {}; s.buyers = []; delete s.chal; delete s.ord; delete s.rem; put(KEY, s); stored = true; forget(); keptSay(); register(); buyers(); ch.refresh(); po.refresh(); } } }, "Clear"))] : [el("p.acts", {}, (s.chal?.length > 0 || s.ord?.length > 0) && backB(), restB())]))); rp?.refresh();
  }
  const pick = el("select", { "aria-label": "Saved customers" });
  const buyers = () => { pick.hidden = !s.buyers.length; pick.replaceChildren(el("option", { value: "" }, "Fill from a saved customer…"), ...s.buyers.map((x, i) => el("option", { value: String(i) }, x.bname))); };
  pick.onchange = () => { const x = s.buyers[+pick.value]; if (pick.value !== "" && x) for (const k of ["bname", "baddr", "bgstin", "pos"]) b.set(k, x[k] || ""); };
  const go = el("button.btn", { type: "button", onclick: () => (asMade() ? another() : make()) }, "Make the PDF"), bsum = el("p.qp-sum"), bar = el("section.step.run", {}, el("div.qp-row", {}, el("div.iv-bar", {}, bsum, kept), el("button.btn.ghost.small.bz-see", { type: "button", onclick: () => { fold.open = true; fold.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); } }, "See the paper")), el("p.acts", {}, go), m.box);
  const toSeller = () => { a.box.scrollIntoView({ block: "center" }); a.box.querySelector("input").focus({ preventScroll: true }); };
  // Old invoices without items open here instead, with everything but the items filled in.
  const toForm = (o) => { if (asMade()) load(null); for (const k of ["kind", "date", "no", "bname", "baddr", "bgstin", "pos"]) b.set(k, o[k] || ""); tb.querySelector("input").focus({ preventScroll: true }); tb.scrollIntoView({ block: "center" }); toast("The customer, number and date are filled in. Add the items."); };
  rp = repeater({ s, seller: () => a.val, today, dmy, fy, tally, optOf, noPrice, wrongA, wrong, badNo, pdfOf, rowOf, ratesFor, inr, stOpts, UTGST, fresh, toForm, toSeller,
    keep(A, rows) { for (const x of rows) keepWho(A, { ...x, notes: s.seller.notes, baddr: x.full?.baddr || "" }); s.reg = [...s.reg, ...rows]; const said = store(rows); register(); buyers(); if (b.val.no === auto || rows.some((r) => r.no === b.val.no)) b.set("no", (auto = next(b.val.date))); return said; } });
  const step = (...x) => el("section.step", {}, x), first = step(el("h2", {}, "1. Your business"), a.box), steps = [], top2 = el("h2", { tabindex: "-1" }, "2. Invoice and customer");
  const lend = { s, KEY, root, first, steps, kinds, noPrice, seller: () => a.val, day: () => b.val.date, today, dmy, fy, tally, optOf, wrongA, badNo, ratesFor, inr, rated, stOpts, STATES, UTGST, gstin, dataUrl, fresh, keepWho, save: saveAll, backB, restB, toSeller, saved: () => { register(); buyers(); },
    /** To the first item with no rate. */
    toRate: () => { const x = items.find((i) => i.name.trim() && !nums(i).price); if (x) setTimeout(() => goTo(marks.get(x).price.input)); },
    kind: (v) => { b.set("kind", v); b.box.querySelector("select").focus({ preventScroll: true }); },
    /** Fills the form from challans. go() runs once it is certain that nothing typed here is lost by it. */
    async toInvoice(o, its, go) {
      if (items.some((i) => i.name.trim()) && !asMade() && !(await dialog("Replace the items in the invoice?", el("p", {}, "The invoice form already has items in it. The items of the challan take their place."), [{ label: "Replace", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return false;
      if (asMade()) load(null); go(); if (!a.val.gstin) b.set("kind", "Bill of supply"); else if (!/^(Tax|Export) invoice$/.test(b.val.kind)) b.set("kind", "Tax invoice"); for (const k of ["bname", "baddr", "bgstin", "pos", "inc"]) b.set(k, o[k]);
      items = its.map((i) => ({ name: text(i.name), hsn: text(i.hsn), qty: text(i.qty || ""), unit: text(i.unit), price: text(i.price || ""), disc: text(i.disc || ""), rate: i.rate })); draw(); buyers(); const x = items.find((i) => !i.price); marks.get(x || items[0])[x ? "price" : "name"].input.focus({ preventScroll: true }); steps[0].scrollIntoView({ block: "start" }); return true;
    } }; ch = challans(lend); po = orders(lend);
  steps.push(step(top2, said, ch.strip, ch.due, po.due, pick, b.box), step(el("h2", {}, "3. Items"), tb, el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { items.push(blank(items.at(-1).rate)); draw(); marks.get(items.at(-1)).name.input.focus(); } }, "Add an item")), sum, el("p.small", {}, "Since 22 September 2025, the 12% rate is for bricks and roofing tiles. Check rates and the place of supply with your accountant. This does not create an e-invoice or IRN.")), fold, bar, el("div.plate.work", {}, reg));
  root.append(rp.box, rp.res, el("div.plate.work.iv", {}, el("div.ch-two.iv-two", {}, el("div", {}, first, steps[0], steps[1]), fold), bar, ch.box, ch.run, po.box, po.run), res, steps[4], ch.res, po.res, ch.list, po.list); busy(true);
  /** Everything that is in the way, each with its box and the words for it. */
  function faults(A, o) {
    const l = [], add = (f, id, say) => l.push({ ...at(f, id), text: say }), item = (x, k, say, full = say) => { const w = marks.get(x)[k]; l.push({ input: w.input, say: w.say, text: say, full }); }, use = items.filter((i) => i.name.trim());
    if (!A.name.trim()) add(a, "name", "Enter your business name."); const g = gstin(A.gstin); if (g) add(a, "gstin", "Your GSTIN: " + g); else if (!A.gstin && o.kind === "Tax invoice" && use.some((i) => +i.rate)) add(a, "gstin", "Only a GST-registered business can charge GST. Enter your GSTIN, or choose Bill of supply.");
    const n = badNo(o.no); if (n) add(b, "no", n); if (!o.bname.trim() && o.kind !== "Bill of supply") add(b, "bname", "Enter the customer name. For a walk-in sale, type Cash sale."); const h = gstin(o.bgstin); if (h) add(b, "bgstin", "Customer GSTIN: " + h);
    for (const [i, x] of items.entries()) { if (!x.name.trim() && some(x)) item(x, "name", "This item has no name.", `Item ${i + 1} has no name.`); for (const k of ["qty", "price", "disc"]) { const w = marks.get(x)[k], bad = w.look(true); if (bad) item(x, k, bad, `${w.lab} of ${x.name.trim() ? `“${x.name.trim()}”` : "item " + (i + 1)}: ${bad}`); } }
    if (!use.length && !items.some(some)) item(items[0], "name", "Add at least one item with a name."); return l;
  }
  async function make() {
    if (making) return; making = true;
    try {
      const A = a.val, o = { ...b.val }; for (const f of [a, b]) for (const id in f.val) clear(f, id); const l = faults(A, o); for (const x of l) x.say(x.text);
      if (l.length) { goTo(l[0].input); return m.fail(new UserError((l[0].full || l[0].text) + (l.length > 1 ? ` ${l.length - 1} more ${l.length > 2 ? "boxes are" : "box is"} marked.` : "")), false); }
      const use = items.filter((i) => i.name.trim()).map(nums), no = wrongA(A) || wrong(A, o, use) || badNo(o.no); if (no) throw new UserError(no);
      fresh(); const n = next(o.date);
      if (s.reg.some((r) => r.no === o.no && r.kind === o.kind)) { const v = await dialog("This number was used before", el("p", {}, `${o.no} is already in your list. Numbers must be unique within the year. “Use it again” puts this one in the place of the first.`), [{ label: `Use ${n}`, value: () => 2 }, { label: "Use it again", ghost: true, value: () => 1 }, { label: "Go back", ghost: true, value: () => null }]); if (!v) return; if (v === 2) b.set("no", (o.no = auto = n)); }
      if (!(await ch.ok(o, use))) return; const from = ch.on(o);
      if (!(await noPrice(use, !!from))) { const x = items.find((i) => { const q = nums(i); return i.name.trim() && (!q.qty || (!from && !q.price)); }); return goTo(marks.get(x)[nums(x).qty ? "price" : "qty"].input); }
      const lack = await whole0(o, use, optOf(A, o)); if (lack !== true) return goTo(at(b, lack).input);
      m.set(0.3, "Making the PDF…");
      const pdf = await pdfOf(A, from ? { ...o, chal: from.map((c) => `${c.no} (${dmy(c.date)})`) } : o, use);
      const x = rowOf(A, o, use, pdf), kept = o.kind !== "Proforma invoice"; keepWho(A, o);
      if (kept) s.reg = [...s.reg.filter((r) => !(r.no === o.no && r.kind === o.kind && fy(r.date) === fy(o.date))), x]; if (from) ch.mark(from, o);
      const said = store(kept ? [x] : []); auto = ""; made = { no: o.no, form: whole() }; news.textContent = ""; back.hidden = true; stored = true; forget(); register(); buyers(); ch.refresh(); m.done(); res.used = res.sig(); results(res, [out(o.no.replace(/\//g, "-") + ".pdf", pdf.pdf)], { name: `${o.kind.toLowerCase()} ${o.no}`, note: [said || "Saved to the list below the form.", from && `${from.map((c) => c.no).join(", ")} ${from.length > 1 ? "are" : "is"} now marked as billed in ${o.no}.`].filter(Boolean).join(" ") });
    } catch (e) { m.fail(e); } finally { making = false; if (asMade()) show(); }
  }
  trackLate(res, root, whole); base = mine(); draw(); register(); buyers(); ch.refresh(); po.refresh(); recall();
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
  let cart = [], wait = [], quiet = false, st, last = "", working = false; const mark = boxes(); // last: the number of the bill just made
  // The page may be open twice, and each copy writes the whole shop. So what is stored is read again before every change, and "wait" keeps the changes that could not be saved, to make them again.
  function load() {
    let v; try { v = localStorage[KEY]; } catch { return; } try { v = JSON.parse(v); } catch { v = null; } v = { shop: {}, items: [], bills: [], n: 0, ...v }; v.items.forEach((x, i) => (x.id ??= "i" + i));
    for (const k of Object.keys(s)) delete s[k]; Object.assign(s, v); for (const f of wait) f(s);
  }
  function change(fn, save = () => put(KEY, s)) { load(); fn(s); const r = save(); if (r == null || r === false) wait.push(fn); else wait = []; face(); st.refresh(); return r; }
  load();
  const shop = fields([{ id: "name", label: "Shop name", type: "text", def: s.shop.name }, { id: "addr", label: "Address and phone", type: "area", rows: 2, def: s.shop.addr }, { id: "gstin", label: "GSTIN", type: "text", def: s.shop.gstin, hint: "Leave empty if not registered; no tax is then shown" }, { id: "upi", label: "UPI id for a pay QR", type: "text", def: s.shop.upi }, { id: "w", label: "Paper", type: "select", options: [["80", "80 mm roll"], ["58", "58 mm roll"]], def: s.shop.w || "80" }, { id: "foot", label: "Line at the end", type: "text", def: s.shop.foot || "Thank you. Visit again." }], (v, id) => { mark.clear(shop, id); if (quiet) return; const now = v[id]; change((d) => { d.shop = { ...v, ...d.shop, [id]: now }; }); draw(); });
  const it = fields([{ id: "name", label: "Item", type: "text" }, { id: "price", label: "Price, tax included", type: "text", keys: "decimal", wide: false }, { id: "rate", label: "GST rate", type: "select", options: NEW.map(pct), def: 5 }, { id: "hsn", label: "HSN", type: "text" }, { id: "code", label: "Barcode or short code", type: "text" }, ...askCount], (v, id) => mark.clear(it, id));
  const bill = fields([{ id: "disc", label: "Discount on the bill, %", type: "text", keys: "decimal", wide: false }, { id: "cust", label: "Customer name or phone", type: "text" }, { id: "pay", label: "Paid by", type: "select", options: ["Cash", "UPI", "Card", "Credit"].map((x) => [x, x]) }, { id: "got", label: "Cash received", type: "text", keys: "decimal", wide: false, show: (o) => o.pay === "Cash" }], () => draw());
  /** Name, discount and cash belong to one bill, not to the next. */
  const nextBill = () => { cart = []; for (const k of ["disc", "cust", "got"]) bill.set(k, ""); money.disc.clear(); money.got.clear(); draw(); };
  const boxOf = (f, id) => { const row = f.box.children[Object.keys(f.val).indexOf(id)]; return [row, row.querySelector("input")]; }, PC = { cur: "", unit: "%" };
  const money = { disc: watch(...boxOf(bill, "disc"), PC, (n) => n > 100 && "A discount can be at most 100%."), got: watch(...boxOf(bill, "got"), {}) }, priceW = watch(...boxOf(it, "price"), {});
  /** Discount and cash as numbers. NaN when the box cannot be read. */
  const disc = () => { const n = numberOf(bill.val.disc, PC) ?? 0; return n > 100 ? NaN : n; }, got = () => (bill.val.pay === "Cash" ? numberOf(bill.val.got) ?? 0 : 0), unread = () => cart.some((c) => c.bad != null) || isNaN(disc()) || isNaN(got());
  const q = el("input", { type: "search", placeholder: "Type a name or scan a barcode", "aria-label": "Find an item" }), grid = el("div.posg"), cl = el("ol.files"), tot = el("p", { "aria-live": "polite" }), m = meter(), res = el("div.plate.out", { hidden: true }), day = el("div"), rh = el("div"); let rep;
  const addTo = (x) => { const c = cart.find((y) => y.id === x.id); last = ""; if (c) { c.qty++; delete c.bad; } else cart.push({ ...x, qty: 1 }); draw(); };
  q.oninput = () => draw(); q.onkeydown = (e) => { if (e.key !== "Enter") return; e.preventDefault(); const v = q.value.trim().toLowerCase(); if (!v) return; const h = s.items.find((x) => x.code && x.code.toLowerCase() === v) || found()[0]; if (h) { addTo(h); q.value = ""; draw(); } else toast("No item matches that."); };
  const found = () => { const v = q.value.trim().toLowerCase(); return s.items.filter((x) => !v || (x.name + " " + (x.code || "")).toLowerCase().includes(v)); };
  /** The discount is one amount for the whole bill, as it is printed. What rounding line by line would add or lose goes to the largest line. */
  const lessOf = () => { const p = disc(), gross = r2(cart.reduce((a, c) => a + r2(c.qty * c.price), 0)); return { gross, less: r2((gross * p) / 100) }; };
  const calc = () => tally((() => {
    const l = cart.map((c) => ({ ...c, disc: disc() })), { gross, less } = lessOf(), odd = r2(gross - less - l.reduce((a, c) => a + r2(c.qty * c.price * (1 - c.disc / 100)), 0));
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
    const f = fields([{ id: "name", label: "Item", type: "text", def: x.name }, { id: "price", label: "Price, tax included", type: "text", keys: "decimal", wide: false, def: String(x.price) }, { id: "rate", label: "GST rate", type: "select", options: rates.map(pct), def: +x.rate }, { id: "code", label: "Barcode or short code", type: "text", def: x.code || "" }, { id: "unit", label: "Counted in", type: "select", options: UNITS, def: x.unit || "", show: () => counted(now()) }], () => (bad.hidden = true)), pw = watch(...boxOf(f, "price"), {});
    // The number itself is changed in the window for counting, which opens over this one. What was typed here stays
    const left = el("span"), more = el("button.btn.ghost.small", { type: "button", onclick: async () => { const y = now(); if (!y) return; await (counted(y) ? st.count(y) : st.goods(y, "Count an item")); x = { ...x, unit: now()?.unit }; f.set("unit", x.unit || ""); told(); } }), told = () => { const y = now(); left.textContent = countText(y); more.textContent = counted(y) ? "Count again" : "Start the count"; }; told();
    const v = await dialog("Change an item", el("div.stk-dlg", {}, f.box, el("p.stk-now", {}, left, more), el("p.small", {}, "Bills already made stay as they are."), bad), [{ label: "Save", value: () => { const o = f.val, name = o.name.trim(); const price = numberOf(o.price); if (!name || !(price > 0)) { const odd = pw.look(true); bad.textContent = name && odd ? `Price: ${odd}` : "Enter a name and a price."; bad.hidden = false; boxOf(f, name ? "price" : "name")[1].focus(); return false; } return { name, price, rate: +o.rate, code: o.code.trim(), ...(counted(now()) && { unit: o.unit }) }; } }, { label: "Cancel", ghost: true, value: () => null }, { label: "Remove this item", ghost: true, value: () => REMOVE }]); if (v === REMOVE) return drop(x);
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
    day.replaceChildren(el("h3", {}, "Today"), el("p", {}, d.length ? `${plural(d.length, "bill")}, ₹${inr(d.reduce((a, b) => a + b.total, 0))}. ` + Object.entries(by).map(([k, v]) => `${k} ₹${inr(v)}`).join(", ") : "No bills yet."), el("p.acts", {}, s.bills.length > 0 && el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("bills.csv", csv([["Bill", "Date", "Time", "Customer", "Paid by", "Taxable", "CGST", "SGST/UTGST", "Total"], ...s.bills.map((b) => [b.no, dmy(b.date), b.time, b.cust, b.pay, b.taxable, b.cgst, b.sgst, b.total])])); download(x.blob, x.name); } }, "All bills (CSV)"), el("button.btn.ghost.small", { type: "button", onclick: () => { const x = out("shop-backup.json", JSON.stringify(s)); download(x.blob, x.name); } }, "Back up"), el("button.btn.ghost.small", { type: "button", onclick: restore }, "Restore")));
  }
  const stays = el("p.small", { role: "status", hidden: true });
  function draw() {
    face();
    const o = cart.filter((c) => s.items.some((x) => x.id === c.id && x.price !== c.price)); stays.hidden = !o.length; stays.textContent = o.map((c) => `${c.name} stays at ₹${inr(c.price)} in this bill. The catalogue now says ₹${inr(s.items.find((x) => x.id === c.id).price)}.`).join(" ");
    cl.replaceChildren(...cart.map((c) => { const li = el("li.pos-c", {}, el("span", {}, el("b", {}, c.name), el("i", {}, `₹${inr(c.price)} each`)), el("button.ib", { type: "button", "aria-label": `One less ${c.name}`, onclick: () => { delete c.bad; c.qty = r2(c.qty - 1); if (c.qty <= 0) cart = cart.filter((x) => x !== c); draw(); } }, "−"), (() => { const n = el("input", { type: "text", inputmode: "decimal", value: c.bad ?? String(c.qty), "data-q": c.id, "aria-label": `Quantity of ${c.name}`, style: { width: "64px", textAlign: "center" } }); n.onchange = () => { const v = numberOf(n.value, { cur: "" }); if (isNaN(v)) { c.bad = n.value; return draw(); } delete c.bad; c.qty = v || 0; if (!c.qty) cart = cart.filter((x) => x !== c); draw(); }; return n; })(), el("button.ib", { type: "button", "aria-label": `One more ${c.name}`, onclick: () => { delete c.bad; c.qty = r2(c.qty + 1); draw(); } }, "+"), el("b", { style: { width: "84px", textAlign: "end" } }, c.bad == null ? "₹" + inr(c.qty * c.price) : "")); if (c.bad != null) under(li, li.querySelector("input"))(amount(c.bad, { cur: "" }).bad); return li; }));
    if (!working) m.done(); const no = unread(), { t } = no ? { t: { total: 0 } } : calc(); tot.replaceChildren(...(no ? ["The total comes when the marked box is right."] : [el("b", { style: { font: "600 28px var(--c)" } }, "₹" + inr(t.total)), got() > t.total ? `  Change ₹${inr(got() - t.total)}` : ""]));
    const next = last && !cart.length; bsum.textContent = next ? `Bill ${last} is made` : no ? "Check the marked box" : cart.length ? `${plural(cart.length, "item")}, ₹${inr(t.total).replace(/\.00$/, "")}` : "No items yet"; go.textContent = next ? "Next customer" : "Make the bill"; go.disabled = !cart.length && !next; res.classList.toggle("late", cart.length > 0); seeB.hidden = !cart.length;
  }
  function restore() { const i = el("input", { type: "file", accept: ".json" }); i.onchange = async () => { try { const v = JSON.parse(await i.files[0].text()); if (!Array.isArray(v.items) || !Array.isArray(v.bills)) throw 0; if (s.items.length + s.bills.length && !(await dialog("Replace what is here?", el("p", {}, "The items and bills in this browser will be replaced by the backup."), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; wait = []; change((d) => Object.assign(d, { shop: v.shop || {}, items: v.items, bills: v.bills, n: +v.n || 0 })); location.reload(); } catch { toast("That is not a backup from this page."); } }; i.click(); }
  const addB = el("button.btn.ghost", { type: "button", onclick: () => { const v = it.val, price = numberOf(v.price); if (!v.name.trim() || !(price > 0)) { const odd = priceW.look(true); if (!v.name.trim()) mark.at(it, "name").say("Enter a name and a price."); else if (!odd) priceW.say("Enter a name and a price."); return goTo(boxOf(it, v.name.trim() ? "price" : "name")[1]); } const x = { id: Date.now() + "" + Math.random(), name: v.name.trim(), price, rate: +v.rate, hsn: v.hsn, code: v.code.trim(), ...startCount(v, today()) }; change((d) => d.items.push({ ...x })); for (const k of ["name", "price", "hsn", "code"]) it.set(k, ""); priceW.clear(); clearCount(it); draw(); toast("Added."); } }, "Add item");
  const calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth", h1 = el("h2", { tabindex: "-1" }, "1. Pick items"), h2 = el("h2", { tabindex: "-1" }, "2. Bill");
  const go = el("button.btn", { type: "button", onclick: () => (last && !cart.length ? another() : make()) }, "Make the bill"), bsum = el("p.qp-sum"), seeB = el("button.btn.ghost.small.pos-see", { type: "button", onclick: () => { h2.focus({ preventScroll: true }); h2.scrollIntoView({ block: "start", behavior: calm() }); } }, "See the bill"), bar = el("section.step.run", {}, el("div.qp-row", {}, el("div.iv-bar", {}, bsum), seeB), el("p.acts", {}, go), m.box);
  function another() { last = ""; q.value = ""; draw(); (matchMedia("(pointer:coarse)").matches ? h1 : q).focus({ preventScroll: true }); h1.scrollIntoView({ block: "start", behavior: calm() }); }
  st = stock({ data: () => s, change, today, date: dmy, about: (x) => "₹" + inr(x.price) });
  const old = el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => st.goods(null, "Count an item") }, "Count an item you already have"));
  // Another tab made a bill or changed something
  const again = () => { const n = s.bills.length; load(); quiet = true; for (const k of ["name", "addr", "gstin", "upi", "w", "foot"]) if (s.shop[k] != null && s.shop[k] !== shop.val[k]) shop.set(k, s.shop[k]); quiet = false; draw(); st.refresh(); if (s.bills.length !== n) rep?.refresh(); };
  addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) again(); }); addEventListener("pageshow", (e) => { if (e.persisted) again(); });
  const see = el("button.btn.ghost", { type: "button", onclick: async () => { try { if (!rep) { const M = await import("./shopreport.js"); if (!rep) rh.append((rep = M.report({ data: () => s, today, closed: () => { see.focus({ preventScroll: true }); see.scrollIntoView({ block: "center" }); } })).box); } rep.open(); } catch (e) { console.warn(e); toast("The report did not load. Check your connection and try again."); } } }, "See a month");
  const details = el("details", { open: !s.shop.name }, el("summary", {}, "Shop details"), shop.box);
  root.append(el("div.plate.work.iv", {}, el("section.step", {}, h1, q, grid, el("details", {}, el("summary", {}, "Catalogue: add or change an item"), it.box, el("p.acts", {}, addB), old, cat), details), el("section.step", {}, h2, cl, stays, bill.box, tot, el("p.acts", {}, el("button.btn.ghost", { type: "button", onclick: nextBill }, "Clear")), st.notice), el("section.step", {}, el("h2", {}, "3. Sales"), st.box, day, el("p.acts", {}, see), el("p.small", {}, "Items and bills are kept in this browser on this device only. Clearing browser data removes them, so back up often.")), bar), res, rh); busy(true);
  /** One bill at a time, also over two tabs, so that no number is given twice. */
  async function make() {
    if (working || !cart.length) return; working = true;
    try {
      load(); const l = [], add = (id, text, full = text) => l.push({ ...mark.at(shop, id), text, full, open: true }), g = gstin(s.shop.gstin), upi = (s.shop.upi || "").trim(); for (const id in shop.val) mark.clear(shop, id);
      const c = cart.find((c) => c.bad != null); if (c) l.push({ input: cl.querySelector(`[data-q="${CSS.escape(String(c.id))}"]`), full: `Quantity of ${c.name}: ${amount(c.bad, { cur: "" }).bad}` });
      for (const [id, lab] of [["disc", "Discount"], ["got", "Cash received"]]) if (id === "disc" || bill.val.pay === "Cash") { const w = money[id].look(true); if (w) l.push({ input: boxOf(bill, id)[1], full: `${lab}: ${w}` }); }
      if (!s.shop.name) add("name", "Enter your shop name.", "Enter your shop name under “Shop details”."); if (g) add("gstin", "GSTIN: " + g);
      if (upi && !/^[\w.\-]{2,}@[a-z][a-z0-9]+$/i.test(upi)) add("upi", "The UPI id under “Shop details” cannot be right, so its pay code would not work. A UPI id looks like name@bank.");
      for (const x of l) x.say?.(x.text); if (l.length) { if (l[0].open) details.open = true; goTo(l[0].input); return m.fail(new UserError(l[0].full + (l.length > 1 ? ` ${l.length - 1} more ${l.length > 2 ? "boxes are" : "box is"} marked.` : "")), false); }
      if (!(await noPrice(cart))) return; go.disabled = true; await (navigator.locks ? navigator.locks.request(KEY, oneBill) : oneBill());
    } catch (e) { m.fail(e); } finally { working = false; go.disabled = !cart.length && !last; }
  }
  async function oneBill() {
    try {
      if (!cart.length) return; load();
      if (!s.shop.name) throw new UserError("Enter your shop name under “Shop details”."); const g = gstin(s.shop.gstin); if (g) throw new UserError("GSTIN: " + g);
      const upi = (s.shop.upi || "").trim(); if (upi && !/^[\w.\-]{2,}@[a-z][a-z0-9]+$/i.test(upi)) throw new UserError("The UPI id under “Shop details” cannot be right, so its pay code would not work. A UPI id looks like name@bank.");
      const { lines, t } = calc(), P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), W = +s.shop.w * 2.8346, pad = 8, z = W < 180 ? 7.5 : 9, no = `${fy(today())}/${String(s.n + 1).padStart(5, "0")}`, time = new Date().toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" });
      const rows = [], C = (x, b, k = 1) => rows.push({ c: x, b, k }), LR = (a, b, bold) => rows.push({ l: a, r: b, b: bold }), HR = () => rows.push({ hr: 1 });
      const wrap = async (x, max, sz, b) => { const o = []; for (const p of String(x || "").split("\n")) { let l = ""; for (const w of p.split(" ")) { const y = l ? l + " " + w : w; if (l && (await measure(d, y, { size: sz, bold: b })) > max) { o.push(l); l = w; } else l = y; } o.push(l); } return o; };
      for (const x of await wrap(s.shop.name, W - 16, z * 1.5, 1)) C(x, 1, 1.5); for (const x of await wrap(s.shop.addr, W - 16, z)) C(x); const reg = (s.shop.gstin || "").trim(); if (reg) C("GSTIN " + reg.toUpperCase()); C(reg ? "TAX INVOICE" : "BILL OF SALE", 1); HR(); LR("Bill " + no, dmy(today())); LR(bill.val.cust || "", time); HR();
      for (const x of lines) { for (const y of await wrap(x.name, W - 16, z, 1)) rows.push({ l: y, r: "", b: 1 }); LR(`${x.qty} x ${rated(x.price)}${reg ? `  GST ${x.rate}%` : ""}`, inr(x.qty * x.price)); } HR();
      if (disc()) LR(`Discount ${disc()}%`, "-" + inr(lessOf().less)); if (reg) { LR("Taxable value", inr(t.taxable)); LR("CGST", inr(t.cgst)); LR(UTGST.includes(reg.slice(0, 2)) ? "UTGST" : "SGST", inr(t.sgst)); } if (t.off) LR("Round off", inr(t.off)); rows.push({ l: "TOTAL INR", r: inr(t.total), b: 1, k: 1.4 }); LR("Paid by", bill.val.pay); if (got() > t.total) { LR("Received", inr(got())); LR("Change", inr(got() - t.total)); } HR(); 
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
      last = no; nextBill(); res.used = res.sig(); results(res, [out(`bill-${no.replace(/[\\/:*?"<>|]+/g, "-")}.pdf`, pdf)], { name: `bill ${no}`, done: true, note: ["Use Preview to print on a receipt printer.", said === false ? "This browser did not save this bill, because its storage is full or turned off. Download the bill and note the total yourself." : said].filter(Boolean).join(" ") }); rep?.refresh(); res.hidden = false; m.done();
    } catch (e) { m.fail(e); }
  }
  trackLate(res, root, () => JSON.stringify([cart, bill.val])); draw(); st.refresh();
}
export default { "gst-invoice": { mount: invoice }, "pos-billing": { mount: pos } };
