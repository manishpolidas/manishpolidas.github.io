// UPI counter card: a UPI ID and a name become a pay code to print for the counter, on a page, on a sheet that stands, or as four small ones.
// This is about where money goes. The ID on the paper and the ID in the code are the same text, never corrected. Anything that changes the card throws the made one away at once.
// One card is drawn once by the code of Certificates for a class (cert.js) and then placed on the sheet. The code itself is squares, black on white, with four squares of empty paper on every side.
import { L, FAM, el, out, savePdf, download, toBytes, UserError } from "./core.js";
import { fields, meter, results, lead, busy } from "./ui.js";
import { amount as readAmount } from "./amount.js";
import { choice, button } from "./kit.js";
import { FONT, TALL, RTL, HINDI, clean, start, needHindi, plain, wide, lacks, paint, makePdf, safe } from "./cert.js";

const KEY = "pb-upi", MM = 72 / 25.4, INK = "#000000", PALE = "#8A8A8A", QUIET = 4, { min, max, round } = Math;
FONT.uid ||= { id: "uid", w: 700, std: "CourierBold", fam: FAM.mono[4] }; // l, I and 1 look different in it. Set before start() reads the list of letters.

/* ---------- What is typed. Each check gives plain words, or nothing when all is well ---------- */
const LIKE = "A UPI ID looks like name@bank.";
function idBad(t) {
  if (!t) return `Type your UPI ID. ${LIKE}`; if (/[\s\p{Cf}\p{Cc}]/u.test(t)) return "There is a space or a hidden character in the UPI ID, maybe at the end. Take it out."; const at = t.split("@"), odd = t.match(/[^\w.\-@]/u)?.[0];
  if (odd) return `“${odd}” cannot be in a UPI ID. It has only English letters, digits, dots, hyphens and underscores, with one @.`; if (at.length === 1) return (/^\d+$/.test(t) ? "A number alone is not a UPI ID. " : "There is no @ in this UPI ID. ") + LIKE; if (at.length > 2) return `There is more than one @ in this UPI ID. ${LIKE}`;
  if (at[0].length < 2) return `Something is missing before the @. ${LIKE}`; if (at[1].includes(".")) return `There is a dot after the @, as in an email address. ${LIKE}`; if (!/^[a-z][a-z0-9]+$/i.test(at[1])) return `What comes after the @ cannot be right. ${LIKE}`; return t.length > 60 ? "This UPI ID is too long to print in one clear line. A card can hold 60 letters." : "";
}
/** The name as it is printed and as it goes into the code. Marks that nobody can see are left out of both. */
const nameOf = (t) => clean(String(t).replace(/[\u00ad\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]/g, "")), PICTURE = /\p{Emoji_Presentation}|\ufe0f|(?![©®™])\p{Extended_Pictographic}/u;
function nameBad(t) {
  if (!t) return "Type the name for the card."; if (PICTURE.test(t)) return "Take the small pictures out of the name. The card is plain black print."; if (!/[\p{L}\p{N}]/u.test(t) || /[\p{Cs}\p{Cc}\ufffd]/u.test(t)) return "This name cannot be printed. Type it again."; if ([...t].length > 50) return `This name is too long for the card. Use at most 50 letters. It has ${[...t].length} now.`;
  return lacks(t).length ? "This device has no letters for this name, so empty boxes would be printed. Try another phone or computer." : "";
}
/** "1,250.5" -> {am: "1250.50", show: "₹1,250.50"}, or {bad}. Only text is handled, so no paisa can get lost in a sum. */
function amount(t) {
  const a = readAmount(t); if (a.empty) return { bad: "Type the amount, such as 20." }; const [r, q = ""] = (a.text || "").split("."); if (a.text && q.length > 2) return { bad: "Paise have two digits, such as 20.50." }; if (a.bad || /^[^.,]*,\d{0,2}$/.test(t.replace(/[^\d.,]/g, ""))) return { bad: "Type the amount in digits only, such as 20 or 20.50." };
  const p = q.padEnd(2, "0"); if (!+r && !+p) return { bad: "The amount must be more than 0." }; if (r.length > 7) return { bad: "This amount is too large for a card. Check it." }; return { am: `${r}.${p}`, show: "₹" + r.replace(/(\d)(?=(\d\d)+\d$)/g, "$1,") + (+p ? "." + p : "") };
}
/** The link inside the code, written the way the invoice and the bill write theirs. */
const linkOf = ({ id, name, am }) => `upi://pay?pa=${id}&pn=${encodeURIComponent(name)}${am ? `&am=${am}` : ""}&cu=INR`;

/* ---------- One card as drawing items, in points ---------- */
const SAY = { en: ["Pay here", "English"], hi: ["यहाँ भुगतान करें", "हिन्दी"], mr: ["येथे पैसे द्या", "मराठी"] };
/** Millimetres. code: the black part of the code. name, id, say: [width, height, largest letter in points]. */
const FORMS = {
  page: { t: "Whole page", W: 210, H: 297, code: 130, name: [176, 46, 80, 2], id: [170, 14, 30], say: [170, 24, 46] },
  half: { t: "Half page, stands when folded", W: 210, H: 148.5, code: 92, name: [72, 72, 54, 4], id: [112, 8, 20], say: [72, 34, 34, 2], side: true },
  four: { t: "4 small ones", W: 105, H: 148.5, code: 80, name: [93, 18, 38, 2], id: [95, 6, 16], say: [93, 9, 22] },
};
/** Parts the PDF can hold as real letters, and parts that have to be drawn. */
const runs = (f, t) => { if (RTL.test(t)) return [t]; const v = []; let ok; for (const x of t.split(/( |₹)/)) { if (!x) continue; const p = plain(f, x); if (v.length && (x === " " || p === ok)) v[v.length - 1] += x; else { v.push(x); ok = p; } } return v; }, long = (f, t) => runs(f, t).reduce((a, x) => a + wide(f, x), 0);
/** Words in a box, as large as they can be. A word is never broken. -> {h, put(middle, top)} */
function fit(f, t, [w, h, top, few = 1], c = INK) {
  const o = TALL.test(t) ? { a: 1.02, d: 0.46, lh: 1.45 } : { a: 0.76, d: 0.22, lh: 1.12 }; w *= MM; h *= MM; let z = top, ls, tall;
  for (; ; z *= 0.96) { ls = [""]; for (const x of t.split(" ")) { const j = ls.at(-1) ? ls.at(-1) + " " + x : x; if (ls.at(-1) && long(f, j) * z > w) ls.push(x); else ls[ls.length - 1] = j; } tall = z * (o.a + o.d + o.lh * (ls.length - 1)); if ((ls.length <= few && tall <= h && ls.every((l) => long(f, l) * z <= w)) || z < 3) break; }
  return { h: tall, put: (x, y) => ls.flatMap((l, i) => { let at = x - (long(f, l) * z) / 2; return runs(f, l).map((s) => { const q = { t: s, f, z, ls: 0, x: at, y: y + z * (o.a + o.lh * i), c }; at += wide(f, s) * z; return q; }); }) };
}
const box = (x, y, w, h) => [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]];
/** d: {id, name, say, am, show}. qr: the made code, or nothing, which leaves an empty grey square. -> {W, H, items, code: {x, y, u, n}} */
function card(form, d, qr) {
  const F = FORMS[form], n = qr ? qr.getModuleCount() : 33, u = Math.ceil(((F.code * MM) / n) * 100) / 100, S = u * n, q = u * QUIET, W = F.W * MM, H = F.H * MM, items = [{ d: box(0, 0, W, H), f: "#FFFFFF" }], gap = 3 * MM;
  const name = fit(FONT.helvB, d.name || "Your name", F.name, d.name ? INK : PALE), id = fit(FONT.uid, d.id || "name@bank", F.id, d.id ? INK : PALE), say = fit(FONT.helvB, SAY[d.say][0] + (d.show ? " " + d.show : ""), F.say); let x, y;
  if (F.side) { const all = q + S + q + id.h; x = 8 * MM + q; y = (H - all) / 2 + q; items.push(...id.put(x + S / 2, y + S + q)); const l = x + S + q, m = l + (W - 9 * MM - l) / 2, g = 9 * MM, t = (H - name.h - g - say.h) / 2; items.push(...name.put(m, t), ...say.put(m, t + name.h + g)); }
  else { const all = name.h + q + S + q + id.h + gap + say.h; x = (W - S) / 2; const t = (H - all) / 2; y = t + name.h + q; items.push(...name.put(W / 2, t), ...id.put(W / 2, y + S + q), ...say.put(W / 2, y + S + q + id.h + gap)); }
  if (!qr) items.push({ d: box(x, y, S, S), f: "#D4D4D4" });
  else { const p = []; for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) { if (!qr.isDark(r, c)) continue; const a = c; while (c + 1 < n && qr.isDark(r, c + 1)) c++; p.push(...box(x + a * u, y + r * u, (c + 1 - a) * u, u)); } items.push({ d: p, f: INK, code: true }); }
  return { W, H, items, code: { x, y, u, n } };
}
/** Where the card goes on the A4 sheet: [left, top, turned round]. The upper half of the standing sheet is upside down, so that both sides are upright when it is folded. */
const spots = (form, W, H) => (form === "page" ? [[0, 0]] : form === "half" ? [[0, H], [0, 0, true]] : [[0, 0], [W, 0], [0, H], [W, H]]), sheetOf = (form, c) => [c.W * (form === "four" ? 2 : 1), c.H * (form === "page" ? 1 : 2)];
/** Lines on the sheet: where to cut, or two short marks where to fold. */
const marks = (form, W, H) => (form === "four" ? [[W / 2, 0, W / 2, H], [0, H / 2, W, H / 2]] : form === "half" ? [[0, H / 2, 7 * MM, H / 2], [W - 7 * MM, H / 2, W, H / 2]] : []);
async function sheetPdf(form, c, title) {
  const one = await makePdf({}, { W: c.W, H: c.H, fixed: [], each: (p) => p.items, title }, [{ items: c.items }], new Map()); if (form === "page") return one;
  const P = await L.lib(), doc = await P.PDFDocument.create(), [W, H] = sheetOf(form, c), pg = doc.addPage([W, H]), [e] = await doc.embedPdf(one); for (const [x, y, round] of spots(form, c.W, c.H)) pg.drawPage(e, round ? { x: x + c.W, y: H - y, rotate: P.degrees(180) } : { x, y: H - y - c.H });
  for (const [a, b, x, y] of marks(form, W, H)) pg.drawLine({ start: { x: a, y: H - b }, end: { x, y: H - y }, thickness: 0.5, color: P.rgb(0, 0, 0) }); doc.setTitle(title); doc.setCreator("PDFBachat"); return savePdf(doc);
}
/** A PNG that knows its size on paper, so that it prints as large as the PDF. */
function sized(png, perMetre) {
  const b = new Uint8Array(21), v = new DataView(b.buffer); v.setUint32(0, 9); b.set([112, 72, 89, 115], 4); v.setUint32(8, perMetre); v.setUint32(12, perMetre); b[16] = 1; let k = -1; for (let i = 4; i < 17; i++) { k ^= b[i]; for (let j = 0; j < 8; j++) k = (k >>> 1) ^ (k & 1 ? 0xedb88320 : 0); } v.setUint32(17, ~k >>> 0); return new Blob([png.subarray(0, 33), b, png.subarray(33)], { type: "image/png" });
}
/** One card as a picture, about 300 dots to the inch. Each square of the code is a whole number of dots, so its edges are sharp. */
async function picture(c, qr) {
  const { x, y, u, n } = c.code, m = round((u * 300) / 72), k = m / u, v = el("canvas", { width: round(c.W * k), height: round(c.H * k) }), g = v.getContext("2d"); paint(g, c.items.filter((i) => !i.code), {}, k); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = INK; const X = round(x * k), Y = round(y * k);
  for (let r = 0; r < n; r++) for (let q = 0; q < n; q++) if (qr.isDark(r, q)) g.fillRect(X + q * m, Y + r * m, m, m); return sized(await toBytes(v, "image/png"), round((k * 72) / 0.0254));
}

/* ---------- The page ---------- */
const read = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, str = (v) => (typeof v === "string" ? v : "");
/** Name and UPI ID typed on the billing and invoice pages. An ID that is not clear is passed over. */
function shops() {
  const a = read("pb-pos")?.shop, b = read("pb-inv")?.seller, ids = [...new Set(str(b?.bank).split(/[\s,;:()]+/).filter((t) => t.includes("@") && !idBad(t)))], v = [];
  if (a && !idBad(str(a.upi))) v.push({ from: "Shop billing", id: a.upi, name: nameOf(str(a.name)) }); if (ids.length === 1) v.push({ from: "GST invoice", id: ids[0], name: nameOf(str(b.name)) });
  if (v.length > 1 && v[0].id === v[1].id && (v[0].name === v[1].name || !v[1].name)) v.pop(); if (!v.length) { const n = nameOf(str(a?.name)) || nameOf(str(b?.name)); if (n) v.push({ from: str(a?.name).trim() ? "Shop billing" : "GST invoice", id: "", name: n }); } return v;
}
function mount(root) {
  const kept = read(KEY), old = kept?.app === KEY && kept.v === 1 && !idBad(str(kept.id)) ? kept : null, found = old ? [] : shops(), first = found.length === 1 ? found[0] : null;
  let form = FORMS[old?.form] ? old.form : "page", say = SAY[old?.say] ? old.say : "en", ready = false, working = false, made = null, turn = 0, frame = 0, raf;
  const m = meter(), res = el("div.plate.out", { hidden: true }), stage = el("div.ct-paper.uc-paper"), info = el("p.small", { role: "status" });
  const f = fields([{ id: "id", label: "UPI ID", hint: "Exactly as your payment app shows it", type: "text", def: old?.id || first?.id || "" }, { id: "name", label: "Name on the card", hint: "Your shop or your own name", type: "text", def: str(old?.name) || first?.name || "" }, { id: "fixed", label: "Fixed amount", hint: "A card for one price, such as parking", type: "check", def: !!old?.amount }, { id: "amount", label: "Amount in ₹", type: "text", def: str(old?.amount), show: (v) => v.fixed }], (v, k) => { edited(); if (k === "fixed") { wrong(k); if (v.fixed) inputs.amount.focus(); } else if (!errs[k].hidden) wrong(k); });
  const inputs = {}, errs = {}; for (const [i, k] of ["id", "name", "fixed", "amount"].entries()) {
    const r = f.box.children[i], x = (inputs[k] = r.querySelector("input")), e = (errs[k] = el("p.bad", { id: "uc-e-" + k, role: "alert", hidden: true })); r.append(e); r.classList.add("uc-f"); if (k === "fixed") continue; x.setAttribute("aria-describedby", e.id); x.addEventListener("blur", () => { if (x.value) wrong(k); }); x.addEventListener("keydown", (q) => { if (q.key === "Enter" && !q.isComposing) { q.preventDefault(); make(); } }); if (k !== "name") for (const a of ["autocapitalize", "autocorrect"]) x.setAttribute(a, "none"); x.setAttribute("spellcheck", "false"); if (k !== "name") x.setAttribute("inputmode", k === "id" ? "email" : "decimal");
  }
  /** Shows what is wrong with one field under it. -> true when something is */
  function wrong(k) {
    if (k === "fixed") k = "amount"; const v = f.val, t = k === "id" ? idBad(v.id) : k === "name" ? (ready ? nameBad(nameOf(v.name)) : "") : v.fixed && (document.activeElement !== inputs.amount || v.amount) ? amount(v.amount).bad || "" : ""; errs[k].hidden = !t; if (errs[k].textContent !== t) errs[k].textContent = t; inputs[k].setAttribute("aria-invalid", String(!!t)); return !!t;
  }
  const forms = choice("Size", Object.entries(FORMS).map(([k, x]) => [k, x.t]), form, (v) => { form = v; edited(); }), says = choice("Line below the code", Object.entries(SAY).map(([k, x]) => [k, x[0]]), say, (v) => { say = v; edited(); }); says.box.querySelectorAll("button").forEach((b, i) => { b.title = Object.values(SAY)[i][1]; b.lang = Object.keys(SAY)[i]; });
  const from = el("p.small", { role: "status" }), use = (x) => { f.set("id", x.id); if (x.name) f.set("name", x.name); for (const k of ["id", "name"]) wrong(k); from.textContent = `Filled in from ${x.from}. Check both.`; };
  const keepT = el("input", { type: "checkbox", id: "uc-keep", checked: !!old, onchange: () => { if (keepT.checked) keep(); else { try { localStorage.removeItem(KEY); told.textContent = "Not kept in this browser any more."; } catch { told.textContent = ""; } } } }), told = el("p.small", { role: "status" });
  const go = el("button.btn", { type: "button", disabled: true, onclick: () => make() }, "Make the card"), side = el("section.step.ct-side", {}, el("h2", {}, "The card"), stage, info);
  const work = el("div.plate.work.ct-work.uc-work", {}, el("div.ct-two", {}, side, el("div.ct-a", {}, el("section.step", {}, el("h2", {}, "Who gets the money"), found.length > 1 && el("div.note", {}, el("p", {}, "Two sets of details are saved on this device. Which one is for this card?"), el("p.acts", {}, found.map((x) => button(`${x.id}, from ${x.from}`, () => use(x))))), from, f.box), el("section.step", {}, el("h2", {}, "The paper"), el("p.uc-lab", {}, "Size"), forms.box, el("p.uc-lab", {}, "Line below the code"), says.box, el("div.fld.ck.uc-keep", {}, el("label", { for: "uc-keep" }, "Remember this card", el("small", {}, "Only in this browser. Do not tick this on a shared computer.")), keepT), told))), el("section.step.run", {}, el("p.acts", {}, go), m.box)); root.append(work, res);
  if (first) from.textContent = `Filled in from ${first.from}. ${first.id ? "Check both." : "Check it."}`;

  /** Only a card that was made is kept, so a half typed ID never comes back. */
  function keep() {
    if (!keepT.checked) return; if (!made) { told.textContent = "It is kept when you make the card."; return; } const { id, name, amount: a } = made.typed; try { localStorage.setItem(KEY, JSON.stringify({ app: KEY, v: 1, id, name, amount: a, say, form })); told.textContent = "Kept only in this browser, for next time."; } catch { keepT.checked = false; told.textContent = "This browser is not keeping data, so the card was not saved."; }
  }
  /** Something about the card changed. What was made before must not be printed, saved or shared any more. */
  function edited() {
    turn++; const had = !!made; made = null; res.hidden = true; res.replaceChildren(); clearTimeout(frame); document.querySelector(".uc-print")?.remove(); if (!m.box.hidden && !working) m.done(); if (had) told.textContent = keepT.checked ? "It is kept again when you make the new card." : ""; from.textContent = ""; busy(!!(f.val.id || f.val.name)); draw(); if (had) info.textContent = "You changed something, so the old card was cleared. Make it again.";
    if (ready && HINDI.test(f.val.name)) { const t = turn; needHindi().then(() => t === turn && draw()).catch(() => {}); }
  }
  /** The sheet as it will print. Drawn at once: a changed card must not show the old code for a moment. */
  function draw() {
    if (!ready) return; const v = f.val, a = v.fixed ? amount(v.amount) : {}, c = made?.card || card(form, { id: v.id.trim(), name: nameOf(v.name), say, show: a.show }), [W, H] = sheetOf(form, c), w = stage.clientWidth - 24, desk = matchMedia("(min-width:900px)").matches, k = min(w / W, (desk ? max(320, innerHeight - 440) : max(230, innerHeight * 0.4)) / H); if (!(k > 0)) return;
    const r = min(3, max(2, devicePixelRatio || 1)) * k, one = el("canvas", { width: round(c.W * r), height: round(c.H * r) }), all = el("canvas", { width: round(W * r), height: round(H * r), role: "img", "aria-label": made ? `The card for ${made.name}, ${made.id}${made.show ? ", " + made.show : ""}` : "The card, with an empty square where the code will be" }), g = all.getContext("2d"); paint(one.getContext("2d"), c.items, {}, r); g.fillStyle = "#fff"; g.fillRect(0, 0, all.width, all.height);
    for (const [x, y, up] of spots(form, c.W, c.H)) { g.setTransform(up ? -1 : 1, 0, 0, up ? -1 : 1, round((x + (up ? c.W : 0)) * r), round((y + (up ? c.H : 0)) * r)); g.drawImage(one, 0, 0); } g.setTransform(r, 0, 0, r, 0, 0); g.strokeStyle = INK; g.lineWidth = 0.6; for (const [a0, b0, x, y] of marks(form, W, H)) { g.beginPath(); g.moveTo(a0, b0); g.lineTo(x, y); g.stroke(); }
    all.style.width = W * k + "px"; stage.replaceChildren(all); info.textContent = made ? "Ready." : "The code comes in the grey square when you make the card.";
  }
  async function make() {
    if (working || !ready) return; const bad = ["id", "name", ...(f.val.fixed ? ["amount"] : [])].filter((k) => { const b = wrong(k); return b || (k === "amount" && amount(f.val.amount).bad); });
    if (bad.length) { if (bad[0] === "amount") { errs.amount.textContent = amount(f.val.amount).bad; errs.amount.hidden = false; inputs.amount.setAttribute("aria-invalid", "true"); } inputs[bad[0]].focus(); inputs[bad[0]].scrollIntoView({ block: "center" }); return; }
    edited(); const me = turn, a = f.val.fixed ? amount(f.val.amount) : {}, d = { id: f.val.id, name: nameOf(f.val.name), say, am: a.am, show: a.show, form, typed: { id: f.val.id, name: nameOf(f.val.name), amount: f.val.fixed ? f.val.amount.trim() : "" } }; working = go.disabled = work.inert = true; m.set(0.2, "Making the card…"); let pdf, pic, err;
    try { if (HINDI.test(d.name + SAY[say][0])) await needHindi(); await new Promise((r) => setTimeout(r, 20)); const qr = (await L.qr())(0, "M"); qr.addData(linkOf(d)); qr.make(); d.card = card(form, d, qr); const file = `UPI card - ${safe(d.name, "card")}${d.am ? ` - Rs ${d.am}` : ""}`; pdf = out(file + ".pdf", await sheetPdf(form, d.card, `${d.name} - UPI card`)); m.set(0.7, "Making the picture…"); pic = out(file + ".png", await picture(d.card, qr)); m.done(); } catch (e) { err = e; }
    working = go.disabled = work.inert = false; if (me !== turn) return; if (err) { m.fail(err); go.focus(); return; } made = d; draw(); keep(); show(d, pdf, pic, me);
  }
  function show(d, pdf, pic, me) {
    const said = el("p.small", { role: "status" }), png = new File([pic.blob], pic.name, { type: "image/png" }), can = navigator.canShare?.({ files: [png] }), tick = el("input", { type: "checkbox", id: "uc-ok", onchange: () => { said.textContent = tick.checked ? "Good. If you change anything, scan the new card again." : ""; } }), live = (fn) => () => me === turn && fn();
    const how = form === "half" ? "Print on A4 at actual size. Fold it across the middle, at the two small marks, with the print outside. It then stands like a tent and can be read from both sides. Thick paper stands better." : form === "four" ? "Print on A4 at actual size and cut along the lines." : "Print on A4 at actual size. If the edges are cut off, choose Fit to page.";
    results(res, [pdf], { html: el("div.uc-res", {}, el("div.note", {}, el("p", {}, el("b", {}, "Scan one card with your own phone before you print many.")), el("p", {}, `The name that opens must be yours${d.show ? `, and the amount must be ${d.show}` : ""}. You do not have to pay. If another name opens, do not use the card: check the UPI ID and make it again.`), el("p", {}, `UPI ID in this code: `, el("b.uc-id", {}, d.id)), el("label.uc-ok", { for: "uc-ok" }, tick, "I checked it")),
      el("p.acts", {}, button("Print", live(() => print(pdf, said)), ".uc-pr"), button("Save as picture", live(() => { download(pic.blob, pic.name); said.textContent = "The picture is one card. It was given to your browser to save."; }), ".ghost"), can && button("Share it to another phone", live(() => navigator.share({ files: [png] }).catch((e) => { if (e.name !== "AbortError") said.textContent = "Sharing did not work here. Press Save as picture and send that."; })), ".ghost")), said, el("p.small", {}, `${how} A phone cannot scan its own screen, so share the picture to another phone, or print one card and scan that.`)) });
    res.late = res.seenBy = null; res.querySelector(".lo")?.remove(); // this page clears an old card itself, and its own picture of the sheet is above
    res.querySelector(".next")?.remove(); // a watermark or a signature could land on the code
    const dl = [...res.querySelectorAll(".acts .btn")].find((b) => b.textContent === "Download"); lead(res, res.querySelector(".uc-pr")); if (dl) { dl.textContent = "Save as PDF"; } const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  /** A computer prints from here. A phone gets its own list, where Print often is, or the saved file. */
  async function print(o, said) {
    const phone = navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent)), x = new File([o.blob], o.name, { type: "application/pdf" });
    if (phone) { if (navigator.canShare?.({ files: [x] })) { said.textContent = "Choose Print in the list. If it is not there, press Save as PDF and print that file."; try { await navigator.share({ files: [x] }); return; } catch (e) { if (e.name === "AbortError") return; } } download(o.blob, o.name); said.textContent = "This browser cannot print from here, so the PDF was saved. Open it and print it."; return; }
    document.querySelector(".uc-print")?.remove(); const u = URL.createObjectURL(o.blob), fr = el("iframe.uc-print", { src: u, title: "Card to print", tabindex: "-1" }), no = () => { said.textContent = "No print window opened. Press Save as PDF and print that file."; };
    fr.onload = () => { frame = setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { no(); } }, 300); }; document.body.append(fr); said.textContent = "If no print window opens, press Save as PDF and print that file.";
  }
  busy(!!(f.val.id || f.val.name)); let wide0 = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { const t = info.textContent; draw(); if (t) info.textContent = t; }); } }).observe(stage);
  start().then(async () => { await needHindi().catch(() => {}); ready = true; go.disabled = false; draw(); root.dataset.upi = "1"; }).catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
}
/** For checks. */
export { idBad, nameBad, nameOf, amount, linkOf, card };
export default { "upi-card": { mount } };
