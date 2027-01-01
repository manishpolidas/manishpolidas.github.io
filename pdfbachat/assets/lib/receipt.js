// Receipt book: numbered receipts for money received, with the amount in words, and a list of all that were given.
// Kept inside the dues book (dues.js, "rec" under pb-dues), so one backup holds both. Money is whole paise, or the smallest part of the one currency of the book. A number is used only once its receipt is made, and a cancelled receipt stays in the list.
import { L, FAM, el, out, savePdf, stdFont, encodable, textPic, toBytes, plural, tick, PAPERS, paperHere, paperOf, paperSize, UserError } from "./core.js";
import { field, meter, results, lead, dialog, busy, trackLate } from "./ui.js";
import { button, choice, BASE } from "./kit.js";
import { words } from "./business.js";
import { moveText } from "./repeat.js";
import { recount } from "./currency.js";
import { wordsOver, allow } from "./unseen.js";
import { keeper, vault, purseOf, iso, nice, dateBad, flat, stamp, ago, byHand, printPdf, REMIND, ID, WHO, DATE, SORT, PAISE, NOTE, FIX } from "./dues.js";

// Kept as "Cheque" in the book. In the United States it is spelled "Check".
const cheque = (t) => (/-US\b/i.test(navigator.language) && /^(America\/|US\/|Pacific\/Honolulu)/.test(Intl.DateTimeFormat().resolvedOptions().timeZone) ? String(t ?? "").replace(/^Cheque/, "Check") : t);
const BY = ["Cash", "UPI", "Cheque", "Bank"], ROWS = 30, TOP = 9999999, today = () => iso(new Date()), tidy = (s, n) => String(s).replace(/\s+/g, " ").trim().slice(0, n);
const MONTH = "January February March April May June July August September October November December".split(" "), called = (m) => `${MONTH[+m.slice(5) - 1]} ${m.slice(0, 4)}`;

/* ---------- The amount in words ---------- */
const HI = "शून्य एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस बयालीस तैंतालीस चौवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे".split(" ");
/** Paise -> "बारह हज़ार तीन सौ पैंतालीस रुपये और पचास पैसे मात्र". Hindi has its own word for every number up to 99. */
export function hindiWords(n) {
  const r = Math.floor(n / 100), p = n % 100, v = []; let x = r;
  for (const [size, name] of [[1e7, "करोड़"], [1e5, "लाख"], [1e3, "हज़ार"], [100, "सौ"]]) { const k = Math.floor(x / size); if (k) v.push(HI[k], name); x %= size; } if (x) v.push(HI[x]);
  return [r && `${v.join(" ")} ${r === 1 ? "रुपया" : "रुपये"}`, p && `${HI[p]} ${p === 1 ? "पैसा" : "पैसे"}`].filter(Boolean).join(" और ") + " मात्र";
}
export const inWords = (n, hi, C = purseOf()) => (C.words ? C.words(n) : hi ? hindiWords(n) : words(n / 100).replace(/^Rupees Zero and /, ""));

/* ---------- The paper ---------- */
const M = 40, f2 = (n) => String(Math.round(n * 100) / 100);
/** C: the currency, see purseOf(). One receipt on half a sheet, which is A5 for A4, or twice on a sheet with a line to cut along. r.p: the paper, nothing means A4. again: the day of a second print, which then says so. */
export async function paper(r, again, C = purseOf()) {
  const [W, TALL] = paperSize(r.p), HALF = Math.floor(TALL * 50) / 100, P = await L.lib(), doc = await P.PDFDocument.create({ updateMetadata: false }), F = [await stdFont(doc), await stdFont(doc, "sans", true)], N = P.PDFName.of.bind(P.PDFName), pics = new Map(), ruler = el("canvas").getContext("2d"); let s = "";
  const wide = (t, z, b) => { if (encodable(F[+!!b], t)) return F[+!!b].widthOfTextAtSize(t, z); ruler.font = `${b ? "bold " : ""}${z * 4}px ${FAM.sans[4]}`; return ruler.measureText(t).width / 4; };
  const wrap = (t, max, z, b) => { const v = []; for (const line of String(t).split("\n")) { let l = ""; for (let w of line.trim().split(/\s+/)) { if (l && wide(l + " " + w, z, b) <= max) { l += " " + w; continue; } if (l) v.push(l); while (wide(w, z, b) > max) { const g = [...w]; let k = g.length - 1; while (k > 1 && wide(g.slice(0, k).join(""), z, b) > max) k--; v.push(g.slice(0, k).join("")); w = g.slice(k).join(""); } l = w; } v.push(l); } return v.filter(Boolean); };
  /** Letters the PDF fonts have are written as text. Others, such as Hindi, are a sharp picture with the same words over it unseen, so that they can be found and copied. */
  async function put([t, x, y, z, b, right, grey]) {
    const X = right ? x - wide(t, z, b) : x, g = grey ? 0.35 : 0; if (encodable(F[+!!b], t)) { s += `BT ${g} g /F${+!!b} ${f2(z)} Tf ${f2(X)} ${f2(y)} Td ${F[+!!b].encodeText(t)} Tj ET\n`; return; }
    const k = [z, !!b, g, t].join("|"); if (!pics.has(k)) { const q = textPic(t, { size: z, bold: b, color: grey ? "#595959" : "#000000" }); pics.set(k, { ...q, im: await doc.embedPng(await toBytes(q.canvas)), n: "I" + pics.size }); }
    const q = pics.get(k), u = await wordsOver(doc, t, { size: z, x: X, y, room: q.w, style: b ? "bold" : "", fam: FAM.sans[4] }); s += `q ${f2(q.w)} 0 0 ${f2(q.h)} ${f2(X)} ${f2(y - q.base)} cm /${q.n} Do Q\n${u}`;
  }
  const line = (x, y, x2, w = 0.8, g = 0) => (s += `${g} G ${w} w ${f2(x)} ${f2(y)} m ${f2(x2)} ${f2(y)} l S\n`);
  /** Places everything at size k and tells how low it came. */
  function plan(k, top, who) {
    const v = [], rules = [], lines = r.from.addr.split("\n").map((t) => t.trim()).filter(Boolean); let y = top - 50, side = top - 50; const right = (t, z, b, gap) => { v.push([t, W - M, side, z, b, true]); side -= gap; };
    if (who) v.push([who, W - M, top - 26, 9.5, false, true, true]);
    right("RECEIPT", 18, true, 22); right(`No. ${r.no}`, 15, true, 19); right(`Date: ${nice(r.date)}`, 11, false, 16); if (r.x) right("CANCELLED", 16, true, 20);
    for (const t of wrap(r.from.name, 330, 18 * k, true)) { v.push([t, M, y, 18 * k, true]); y -= 22 * k; } for (const t of wrap(lines.length > 5 ? lines.join(", ") : r.from.addr, 330, 10.5 * k)) { v.push([t, M, y, 10.5 * k]); y -= 14 * k; }
    y = Math.min(y, side) + 2; rules.push(y); y -= 28 * k;
    const row = (label, t, z, b) => { if (!t) return; v.push([label, M, y, 10.5, false, false, true]); for (const l of wrap(t, W - 2 * M - 110, z * k, b)) { v.push([l, M + 110, y, z * k, b]); y -= z * k * 1.35; } y -= Math.max(9 * k, 15 - z * k * 1.35); };
    row("Received from", r.name, 15, true); row("Amount", C.paper(r.n), 21, true); row("In words", inWords(r.n, r.hi, C), 12.5); row("For", r.why, 12.5); row("Paid by", r.by && cheque(r.by) + (r.ref ? `, number ${r.ref}` : ""), 12.5);
    return { v, rules, y };
  }
  const size = r.two ? [W, TALL] : [W, HALF], slots = r.two ? [["Theirs", TALL], ["Yours", HALF]] : [["", HALF]];
  for (const [who, top] of slots) {
    const low = top - HALF + 88; let p; for (const k of [1, 0.92, 0.84, 0.76, 0.68, 0.6, 0.52, 0.44]) { p = plan(k, top, who); if (p.y >= low) break; }
    for (const y of p.rules) line(M, y, W - M, 1.2); for (const t of p.v) await put(t);
    const f = top - HALF + 52; line(W - M - 190, f, W - M); await put(["Signature", W - M, f - 14, 10, false, true, true]); if (r.x) await put([`Cancelled on ${nice(iso(new Date(r.x)))}`, M, f, 10, true]); if (again) await put([`Printed again on ${nice(again)}`, M, f - 14, 10, false, false, true]);
  }
  if (r.two) { s += "[6 5] 0 d\n"; line(0, HALF, W, 0.8, 0.45); s += "[] 0 d\n"; }
  const pg = doc.addPage(size); F.forEach((f, i) => pg.node.setFontDictionary(N("F" + i), f.ref)); for (const q of pics.values()) pg.node.setXObject(N(q.n), q.im.ref); allow(doc, pg); pg.node.set(N("Contents"), doc.context.register(doc.context.flateStream(s)));
  doc.setTitle(`Receipt ${r.no}`); doc.setCreator("PDFBachat"); return savePdf(doc);
}

/* ---------- The list as Excel ---------- */
/** Dates are real dates and the total is a sum. Cancelled amounts have a column of their own, so they cannot be added in. */
export async function listXlsx(l, C = purseOf()) {
  const { xlsxOf } = await import("./office-out.js"), n = l.length, T = (t, x = {}) => ({ t: String(t), table: true, text: true, ...x }), A = (p, x = {}) => ({ t: C.cell(p), table: true, align: "right", ...x }), sum = l.reduce((a, r) => a + (r.x ? 0 : r.n), 0), z0 = { t: C.cell(0), table: true };
  const rows = [["Receipt", "Date", "Received from", `Amount (${C.tag})`, `Cancelled amount (${C.tag})`, "For", "Paid by", cheque("Cheque or payment number")].map((t) => T(t, { bold: true })), ...l.map((r) => [{ t: String(r.no), table: true }, T(r.date), T(r.name), r.x ? null : A(r.n), r.x ? A(r.n) : null, T(r.why), T(cheque(r.by)), T(r.ref)]), [null, null, T("Total", { bold: true }), sum ? A(sum, { bold: true }) : { ...z0, bold: true }]];
  const Z = await L.zip(), z = await Z.loadAsync(await xlsxOf([{ name: "Receipts", rows }])), at = "xl/worksheets/sheet1.xml"; let x = await z.file(at).async("string"), st = await z.file("xl/styles.xml").async("string"); const id = +st.match(/<cellXfs count="(\d+)"/)[1];
  st = st.replace(/<numFmts count="(\d+)">/, (_, k) => `<numFmts count="${+k + 1}"><numFmt numFmtId="300" formatCode="dd\\-mm\\-yyyy"/>`).replace(/<cellXfs count="\d+">/, `<cellXfs count="${id + 1}">`).replace("</cellXfs>", '<xf numFmtId="300" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1" applyAlignment="1"><alignment horizontal="left" vertical="top"/></xf></cellXfs>');
  x = x.replace(/<c r="B(\d+)"[^>]*><v>\d+<\/v><\/c>/g, (all, k) => (k < 2 || k > n + 1 ? all : `<c r="B${k}" s="${id}"><v>${Math.round(Date.parse(l[k - 2].date) / 864e5) + 25569}</v></c>`)).replace(new RegExp(`(<c r="D${n + 2}"[^>]*>)<v>`), `$1<f>SUM(D2:D${n + 1})</f><v>`);
  z.file(at, x); z.file("xl/styles.xml", st); return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
}

/* ---------- The page ---------- */
function mount(root) {
  const B = keeper(draw), recs = () => B.v.rec || [], taken = (n) => recs().some((r) => r.no === n), lastOne = () => recs().at(-1);
  const C = () => purseOf(B.cur), inr = (p) => C().show(p), money = (s) => C().money(s), typed = (p) => C().typed(p);
  let own = 0, coin0 = "", due = null, seen = "", more = false, working = false, touched = false;
  /** The number after the last receipt made. A number that was given is passed over. */
  const next = () => { const had = new Set(recs().map((r) => r.no)); let n = (lastOne()?.no || 0) + 1; while (had.has(n)) n++; return n; }, num = () => own || next();
  const small = (t, fn, at) => button(t, fn, ".ghost.small", at), inp = (at, fn) => el("input", { type: "text", autocomplete: "off", ...at, oninput: fn }), say = (p, t) => { p.hidden = !t; if (p.textContent !== t) p.textContent = t; }, line = (box, t, ...bs) => box.replaceChildren(...(t ? [el("p.rc-say", {}, el("span", {}, t), ...bs.filter(Boolean))] : []));

  /* The receipt */
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), alert = el("div.du-alert", { role: "alert", hidden: true }), from = el("div", { role: "status" });
  const shopName = inp({ maxlength: "80" }, () => { touched = true; look(); }), addr = el("textarea", { rows: "2", maxlength: "300", oninput: () => { touched = true; look(); } }), mine = el("div.rc-mine", {}, field("Your name or shop", shopName, "Printed at the top"), field("Address and phone", addr, "If you like"));
  const head = el("b.rc-shop"), no = el("b.rc-no"), amt = inp({ inputmode: "decimal", enterkeyhint: "next", placeholder: "0" }, look), said = el("p.rc-words", { "aria-live": "polite" }), tongue = choice("Amount in words", [[false, "English"], [true, "हिन्दी"]], false, look);
  const name = inp({ maxlength: "80", enterkeyhint: "next" }, () => { hint = true; look(); }), pick = el("div.du-pick"), again = el("div", { role: "status" }), why = inp({ maxlength: "120", placeholder: "Such as fee for December" }, look), by = choice("Paid by", BY.map((b) => [b, cheque(b)]), "", look), ref = inp({ maxlength: "40" }, look), refBox = field(cheque("Cheque or payment number"), ref, "If you like"), date = el("input", { type: "date", value: today(), max: today(), oninput: look });
  const start = inp({ inputmode: "numeric", maxlength: "7" }, () => { const t = start.value.trim(); own = /^\d{1,7}$/.test(t) && +t && !taken(+t) ? +t : 0; const bad = t && !own; say(startBad, !bad ? "" : taken(+t) ? `Receipt ${+t} was already given, so its number cannot be used again.` : "Type a number, such as 48."); look(); }), startBad = el("p.bad", { role: "alert", hidden: true }), sheet = choice("Paper", [["a4-1", "One on A5"], ["a4-2", "Two on A4, one to keep"], ["letter-1", "One on half US Letter"], ["letter-2", "Two on US Letter, one to keep"]], paperHere() + "-1", look);
  const coinAt = el("div"), amtL = el("label", { for: (amt.id = "rc-amt") }), plus = el("details.plus", {}, el("summary", {}, "Your name, paper, currency and number"), el("div.rc-lab", {}, "Paper"), sheet.box, coinAt, field("Next number", start, "To go on from your paper book"), startBad); let hint = false;
  tongue.box.classList.add("rc-lang"); const f = (l, i, h) => { const x = field(l, i, h); x.classList.add("ar"); return x; };
  const slip = el("div.rc-slip", {}, el("div.rc-head", {}, head, el("span", {}, "Receipt", no)), mine, el("div.fld.ar.rc-amt", {}, amtL, amt), said, tongue.box, f("Received from", name), pick, again, f("For", why), el("div.rc-lab", {}, "Paid by"), by.box, refBox, f("Date", date));
  refBox.classList.add("ar"); const left = el("section.step.rc-left", {}, el("h2.vh", {}, "New receipt"), from, slip, plus), go = el("button.btn", { type: "button", onclick: make });
  for (const [a, b] of [[amt, name], [name, why], [why, null], [ref, null]]) a.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); (b || go).focus(); } });

  /* The list */
  const q = inp({ type: "search", "aria-label": "Find a receipt", placeholder: "Name, number or amount" }, () => { more = false; list(); }), month = el("select", { "aria-label": "Month", onchange: () => { more = false; list(); } }), sum = el("p.du-sum", { role: "status" }), also = el("p.small"), lsaid = el("div", { role: "status" }), ul = el("ul.rc-list"), all = el("p.acts"), xl = small("Make Excel list", excel);
  const safe = el("span"), backB = small("Back up the book", () => V.backup()), warn = el("p.note.du-warn", { hidden: true }), file = el("input.vh", { type: "file", accept: ".json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const x = file.files[0]; file.value = ""; if (x) V.restore(x); } }), bad = el("p.bad", { role: "alert", hidden: true });
  const find = el("div.rc-find", {}, q, month), right = el("section.step.rc-right", {}, el("h2", { tabindex: "-1" }, "Receipts given"), find, sum, also, lsaid, ul, all, el("p.acts", {}, xl), warn, el("p.du-safe", {}, safe, backB, small("Restore a backup", () => file.click()), file), bad);
  const plate = el("div.plate.work.du.rc", {}, alert, el("div.rc-two", {}, left, right), el("section.step.run", {}, el("p.acts", {}, go), m.box)); root.append(plate, res);
  const V = vault(B, { file: "receipts-and-dues-backup", what: "book", key: "rec", words: ["receipt", "receipts"], box: alert, pick: () => file.click(), done: () => { month.value = ""; touched = false; draw(); line(lsaid, `The next number is ${next()}. If you gave receipts after that backup was made, change it under “Your name, paper, currency and number”.`); }, no: (t) => { say(bad, t); if (t) bad.scrollIntoView({ block: "center" }); } }); coinAt.replaceWith(field("Currency", V.coin, "One for this book and the dues book"), V.coinE);

  function look() {
    if (!working && !m.box.hidden) m.done(); const a = money(amt.value), shop = tidy(shopName.value, 80);
    say(said, a.n ? inWords(a.n, tongue.value, C()) : amt.value.trim() ? a.bad : "The amount in words comes here."); said.lang = a.n && tongue.value && !C().words ? "hi" : "en"; said.classList.toggle("bad", !a.n && !!amt.value.trim());
    head.textContent = shop || "Your name"; no.textContent = `No. ${num()}`; go.textContent = `Make receipt ${num()}`; refBox.hidden = !by.value || by.value === BY[0]; start.placeholder = String(next()); people();
  }
  /** Names already in the book, and the last receipt of this person, which often only needs the next month. */
  function people() {
    const s = flat(name.value), had = new Map(); for (const p of B.v.people) had.set(flat(p.name), p.name); for (const r of recs()) had.set(flat(r.name), r.name); // the newest spelling wins
    const hits = !s || !hint || had.has(s) ? [] : [...had].filter(([k]) => s.split(" ").every((w) => k.includes(w))).sort((a, b) => b[0].startsWith(s) - a[0].startsWith(s) || a[0].localeCompare(b[0])).slice(0, 4), sig = hits.map((h) => h[1]).join("|");
    if (pick.dataset.s !== sig) { pick.dataset.s = sig; pick.replaceChildren(...hits.map(([, n]) => small(n, () => { name.value = n; hint = false; look(); (again.querySelector("button") || why).focus(); }))); }
    const r = s && !due && recs().findLast((x) => !x.x && flat(x.name) === s), d = date.value || today(); let t = "", run;
    if (r && !amt.value.trim() && !why.value.trim()) {
      const by0 = (+d.slice(0, 4) - +r.date.slice(0, 4)) * 12 + +d.slice(5, 7) - +r.date.slice(5, 7), x = by0 > 0 ? moveText(r.why, r.date, by0) : { text: r.why }, now = tidy(x.text, 120);
      t = `Last time: ${[inr(r.n), r.why, nice(r.date)].filter(Boolean).join(", ")}.`; run = small(now && now !== r.why ? `Use ${inr(r.n)}, ${now}` : `Use ${inr(r.n)} again`, () => { amt.value = typed(r.n); why.value = now; by.set(BY.includes(r.by) && (r.by !== "UPI" || !C().words) ? r.by : "", true); look(); go.focus({ preventScroll: true }); });
    }
    const sig2 = t + (run?.textContent || ""); if (again.dataset.s !== sig2) { again.dataset.s = sig2; line(again, t, run); }
  }
  /** A payment from the dues book, named by its id in the address. It is only read there. */
  const paidFor = (id) => { const e = B.t.ids.get(id); return e && e[SORT] === "p" && B.t.live(e) ? e : null; }, given = (id) => recs().find((r) => r.due === id && !r.x), dues = () => el("a.btn.ghost.small", { href: BASE() + "dues-book/" }, "Back to the dues book"), clean = () => { if (location.hash) history.replaceState(history.state, "", location.pathname + location.search); };
  function fromDues(id) {
    const e = paidFor(id), g = given(id); if (g || !e) { due = null; clean(); line(from, g ? `Receipt ${g.no} was given for this payment.` : "That payment is no longer in the dues book, or it was corrected.", g && small("Print it again", () => reprint(g)), dues()); return; }
    due = id; amt.value = typed(e[PAISE]); name.value = B.t.per.get(e[WHO]).p.name; why.value = e[NOTE] || "Payment of dues"; date.value = e[DATE]; hint = false; let o = e, was; while (o?.[FIX] && !was) { o = B.t.ids.get(o[FIX]); was = o && given(o[ID]); }
    line(from, `For the ${inr(e[PAISE])} that ${name.value} paid on ${nice(e[DATE])}. It is already in the dues book and is not added again.${was ? ` Receipt ${was.no} was given before this payment was corrected. If it is wrong, cancel it in the list.` : ""}`, small("Not for this payment", () => { due = null; clean(); clear(); line(from); amt.focus(); }), dues());
  }
  function clear() { amt.value = name.value = why.value = ref.value = ""; date.value = today(); by.set("", true); hint = false; look(); }

  function draw() {
    const v = B.v, l = recs(), last = lastOne(), since = l.reduce((a, r) => a + (parseInt(r.id.slice(0, 8), 36) > v.back), 0); V.alarm(); busy(true);
    // UPI and the Hindi words are for rupees. An amount already typed keeps its number when the currency changes.
    if (coin0 !== B.cur) { if (coin0 && !working) res.hidden = true; const a = coin0 && purseOf(coin0).money(amt.value).n, rs = B.cur === "INR"; if (a) { const n = recount(a, coin0, B.cur); if (n) amt.value = typed(n); } coin0 = B.cur; amtL.textContent = `Amount in ${C().sign}`; tongue.box.hidden = by.box.children[1].hidden = !rs; if (!rs && by.value === "UPI") by.set("", true); }
    if (!touched) { shopName.value = v.shop.name; addr.value = v.shop.addr; }
    const at = l.length && v.shop.name ? plus : slip; if (mine.parentNode !== at && !mine.contains(document.activeElement)) at === slip ? slip.firstChild.after(mine) : plus.firstChild.after(mine);
    if (last && seen !== last.id) { if (!seen) { tongue.set(!!last.hi, true); sheet.set(`${paperOf(last.p)}-${last.two ? 2 : 1}`, true); } } seen = last?.id || seen; if (own && taken(own)) { own = 0; start.value = ""; }
    if (due && (given(due) || !paidFor(due)) && !working) { fromDues(due); clear(); }
    say(safe, "Kept only in this browser. " + (v.back ? `Last backup: ${ago(v.back)}.` : l.length ? "No backup yet." : "") + (v.people.length ? " The backup also holds your dues book." : "")); backB.hidden = !l.length; backB.classList.toggle("du-now", since >= REMIND);
    say(warn, since >= REMIND ? `${plural(since, "new receipt")} ${v.back ? "since the last backup" : "and no backup yet"}. A browser can clear its data, so back up the book now.` : ""); look(); list();
  }
  const amount = (s) => { const a = money(s); return a.n || 0; };
  /** Receipts on the screen: this month, or what was searched for. Months are read from the date as it is written, so no time zone can move a receipt. */
  const shown = () => { const s = flat(q.value), n = amount(q.value), w = s.split(" ").filter(Boolean); return recs().filter((r) => (!month.value || month.value === "all" || r.date.slice(0, 7) === month.value) && (!s || String(r.no) === s || r.n === n || w.every((x) => flat(`${r.name} ${r.why} ${r.ref} ${nice(r.date)}`).includes(x)))); };
  function list() {
    const l = recs(), now = today().slice(0, 7), was = month.value || now, ms = [...new Set([now, ...(was !== "all" ? [was] : []), ...l.map((r) => r.date.slice(0, 7))])].sort().reverse(), sig = ms.join(); if (month.dataset.s !== sig) { month.dataset.s = sig; month.replaceChildren(...ms.map((x) => el("option", { value: x }, called(x))), el("option", { value: "all" }, "All months")); } month.value = was;
    const hit = shown().reverse(), ok = hit.filter((r) => !r.x), top = more ? hit : hit.slice(0, ROWS), off = hit.length - ok.length, twice = new Map(); for (const r of l) twice.set(r.no, (twice.get(r.no) || 0) + 1);
    find.hidden = xl.parentNode.hidden = sum.hidden = !l.length; xl.disabled = !hit.length; sum.textContent = inr(ok.reduce((a, r) => a + r.n, 0)); const held = new Set(B.held.flatMap((x) => (x.rec || []).map((r) => r.id)));
    say(also, !l.length ? "None yet. Each receipt you make is listed here." : `${month.value === "all" ? "All months" : called(month.value)}${q.value.trim() ? `, “${q.value.trim()}”` : ""}: ${plural(ok.length, "receipt")}.${off ? ` ${off} cancelled, not counted.` : ""}`);
    ul.replaceChildren(...top.map((r) => el("li" + (r.x ? ".rc-x" : ""), {}, el("div", {}, el("b", {}, `${r.no}. `, r.x ? el("s", {}, r.name) : r.name), el("i", {}, [nice(r.date), r.why, cheque(r.by)].filter(Boolean).join(" · ")), r.x && el("i", {}, `Cancelled on ${nice(iso(new Date(r.x)))}`), twice.get(r.no) > 1 && el("i.bad", {}, "This number is on two receipts"), held.has(r.id) && el("i.bad", {}, "Not saved yet")), el("b.rc-n", {}, r.x ? el("s", {}, inr(r.n)) : inr(r.n)),
      el("p.acts", {}, small("Print again", () => reprint(r), { "aria-label": `Print receipt ${r.no} again` }), !r.x && small("Cancel", () => cancel(r), { "aria-label": `Cancel receipt ${r.no}` })))));
    all.replaceChildren(...(hit.length > top.length ? [small(`Show all ${hit.length.toLocaleString("en-IN")}`, () => { more = true; list(); ul.children[ROWS]?.querySelector("button").focus(); })] : [])); all.hidden = !all.firstChild;
  }

  /** What is in the way, and where. */
  function wrong() {
    const a = money(amt.value); if (a.bad) return [a.bad, amt]; if (!tidy(name.value, 80)) return ["Type who the money came from.", name]; const d = dateBad(date.value); if (d) return [d, date];
    if (!tidy(shopName.value, 80)) return ["Type your name or shop, so the receipt says who took the money.", shopName]; if (!startBad.hidden) return [startBad.textContent, start]; if (num() > TOP) return ["The next number is too long. Choose a smaller one.", start];
    const e = due && paidFor(due); if (e && e[PAISE] !== a.n) return [`The dues book says ${inr(e[PAISE])} for this payment. Type the same amount here, or press “Not for this payment”.`, amt];
  }
  let of = ""; trackLate(res, root, () => JSON.stringify(of ? [month.value, q.value] : [amt, name, why, ref, date, by, tongue, sheet, shopName, addr].map((x) => x.value))); // what the result on the page is made from
  async function make() {
    if (working) return; await B.look(); if (B.state === "unread") return m.fail(new UserError("The book kept in this browser could not be read, so the next number is not known. See the message at the top."), false);
    const no = wrong(); if (no) { const d = no[1].closest("details"); if (d) d.open = true; no[1].focus(); return m.fail(new UserError(no[0]), false); }
    const shop = { name: tidy(shopName.value, 80), addr: addr.value.trim() }, cu = B.cur, r = { id: stamp(), no: num(), name: tidy(name.value, 80), n: money(amt.value).n, why: tidy(why.value, 120), by: by.value, ref: refBox.hidden ? "" : tidy(ref.value, 40), date: date.value, hi: tongue.value, two: sheet.value.endsWith("2"), p: sheet.value.slice(0, -2), from: shop, ...(due && { due }), at: Date.now() };
    working = true; go.disabled = plate.querySelector(".rc-two").inert = true; res.hidden = true; let ok = false;
    try {
      m.set(0.2, "Making the receipt…"); await tick(); const pdf = out(`receipt-${r.no}.pdf`, await paper(r, "", purseOf(cu))); m.set(0.9, "Saving…"); await tick(); m.done();
      // Only now is the number used: a stopped or failed one leaves the book as it was. From here it cannot be stopped.
      const kept = await B.commit({ rec: [r], cu, ...(JSON.stringify(shop) !== JSON.stringify(B.v.shop) && { shop }) }, (v, t) => {
        const e = r.due && t.ids.get(r.due), g = r.due && v.rec?.find((x) => x.due === r.due && !x.x); if (g) return `Receipt ${g.no} was given for this payment just now in another tab.`; if (r.due && !(e && t.live(e))) return "This payment was just changed in the dues book, so no receipt was made.";
        return v.rec?.some((x) => x.no === r.no) && `Another tab used ${r.no} just now, so this one has the next number. Press the button again.`;
      });
      if (kept && kept !== "held") throw new UserError(kept); ok = true; own = 0; start.value = ""; touched = false; due = null; clean(); line(from); line(lsaid); if (month.value !== "all") { month.replaceChildren(el("option", { value: r.date.slice(0, 7) })); month.dataset.s = ""; } q.value = ""; show(pdf, r, kept ? `This browser did not save it in the list. Download it now, and note number ${r.no} yourself.` : "Saved in the list.");
    } catch (e) { m.fail(e, false, { say: "Stopped. Nothing was saved and no number was used up." }); } finally { working = false; go.disabled = plate.querySelector(".rc-two").inert = false; if (ok) { clear(); res.used = res.sig(); } draw(); }
  }
  function show(pdf, r, note, name = `receipt ${r.no}`) {
    of = ""; res.used = res.sig(); results(res, [pdf], { name, note: `${inr(r.n)} from ${r.name}. ${note} ${r.two ? `Print on ${PAPERS[r.p || "a4"][0]} at 100%, then cut along the line.` : r.p === "letter" ? "Print on half US Letter. On US Letter it fills half the sheet at 100%." : "Print on A5. On A4 it fills half the sheet at 100%."}`, html: el("p.acts", {}, button("Print", () => { if (byHand()) window.open(URL.createObjectURL(pdf.blob), "_blank"); else printPdf(pdf.blob, "Receipt to print"); }, ".rc-pr"), button("Next receipt", () => { res.hidden = true; left.scrollIntoView({ block: "start" }); amt.focus({ preventScroll: true }); }, ".ghost"), r.due && dues()) });
    const [d] = [...res.querySelectorAll(".acts .btn")].filter((b) => b.textContent === "Download"); if (d) lead(res, res.querySelector(".rc-pr")); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true });
  }
  async function reprint(r) {
    if (working) return; working = true; go.disabled = true; res.hidden = true;
    try { r = recs().find((x) => x.id === r.id) || r; m.set(0.3, `Making receipt ${r.no} again…`); await tick(); const pdf = out(`receipt-${r.no}.pdf`, await paper(r, today(), C())); m.done(); show(pdf, r, `${r.x ? "It says that it is cancelled. " : ""}The same receipt, marked “Printed again”.`, `receipt ${r.no} again`); } catch (e) { m.fail(e, false, { say: "Stopped. Nothing was changed." }); } finally { working = false; go.disabled = false; }
  }
  /** Changes only the mark. The receipt itself is never edited or removed. */
  async function mark(r, x) { const now = recs().find((y) => y.id === r.id) || r, { x: _, ...rest } = now, k = await B.commit({ rec: [{ ...rest, ...(x && { x }), at: Math.max(Date.now(), now.at + 1) }] }, (v) => x && v.rec?.find((y) => y.id === r.id)?.x && `Receipt ${r.no} was already cancelled in another tab.`); if (k && k !== "held") { line(lsaid, k); return false; } return true; }
  async function cancel(r) {
    if (!(await dialog(`Cancel receipt ${r.no}?`, el("div", {}, el("p", {}, `${inr(r.n)} from ${r.name}, ${nice(r.date)}. It stays in the list, crossed out, and no longer counts in the total. Its number is not used again.`), el("p", {}, `Ask for the paper back if you gave it.${r.due ? " The payment in the dues book is not changed." : ""}`)), [{ label: "Cancel this receipt", value: () => true }, { label: "Keep it", ghost: true }]))) return;
    if (!(await mark(r, Date.now()))) return; res.hidden = true;
    line(lsaid, `Receipt ${r.no} is cancelled.`, small("Undo", async () => { if (r.due && given(r.due)) return line(lsaid, `Receipt ${given(r.due).no} was given for the same payment since, so ${r.no} stays cancelled.`); if (await mark(r, 0)) line(lsaid, `Receipt ${r.no} counts again.`); }), small("Write a new one", () => { line(lsaid); if (r.due && paidFor(r.due)) fromDues(r.due); else { amt.value = typed(r.n); name.value = r.name; why.value = r.why; date.value = r.date; } by.set(r.by, true); ref.value = r.ref; hint = false; look(); left.scrollIntoView({ block: "start" }); amt.focus({ preventScroll: true }); }));
    lsaid.querySelector("button").focus({ preventScroll: true }); lsaid.scrollIntoView({ block: "nearest" });
  }
  async function excel() {
    if (working) return; working = true; xl.disabled = true; res.hidden = true;
    try { m.set(0.3, "Making the list…"); await tick(); const l = shown().sort((a, b) => a.no - b.no || (a.id < b.id ? -1 : 1)), all = month.value === "all", o = out(`receipts-${all ? "all" : month.value}.xlsx`, await listXlsx(l, C())), ok = l.filter((r) => !r.x); m.done(); of = "list"; res.used = res.sig(); results(res, [o], { name: "list of receipts", note: `${also.textContent} Total ${inr(ok.reduce((a, r) => a + r.n, 0))}.` }); } catch (e) { m.fail(e, false, { say: "Stopped. Nothing was changed." }); } finally { working = false; xl.disabled = false; }
  }
  /** A new day while the page is open: the date moves on, unless another day was chosen or the receipt is for a payment in the dues book. */
  let day = today(); const turn = () => { const d = today(); if (d === day) return; if (!working && !due && date.value === day) date.value = d; date.max = d; day = d; look(); }; document.addEventListener("visibilitychange", () => { if (!document.hidden) turn(); }); setInterval(turn, 30000);
  draw(); const id = location.hash.slice(1); if (/^[0-9a-z]{13}$/.test(id)) { fromDues(id); look(); }
  addEventListener("hashchange", () => { const id = location.hash.slice(1); if (!working && /^[0-9a-z]{13}$/.test(id)) { fromDues(id); look(); } });
}
export default { "receipt-book": { mount } };
