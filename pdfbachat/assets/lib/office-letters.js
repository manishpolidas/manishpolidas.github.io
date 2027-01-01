// Letters to offices: plain letters with yellow gaps, in English and Hindi. A second view of "Write a PDF" (create.js), at /create-pdf/#letter=street. The wording is our own. It names no law and no number of days.
// {gap} is a gap. [[...]] is left out while every gap in it is empty, and is offered on the paper as "+ Pole number". Your name, address and phone are shared by all letters, the rest is kept for each letter.
import { dayWay } from "./langs.js";
import { $, $$, el, esc, out, paperHere, shape } from "./core.js";
import { meter, results, busy, dialog, toast } from "./ui.js";
import { button, choice } from "./kit.js";
import { htmlToPdf, DOC_CSS, SIZES } from "./html2pdf.js";
import { valueOf } from "./details.js";
import { offer, addressLines } from "./details-offer.js";

const KEY = "pb-office-letters", ME = ["name", "address", "phone"], ISO = (d = new Date()) => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
/** A4, or US Letter where the browser says United States or Canada. Nothing is looked up. */
// Many browsers all over the world say "English (United States)", so the clock of the device has to agree.
const PAPERS = [["a4", "A4"], ["letter", "US Letter"]];
export { paperHere };
/** gap: [English, Hindi, kind: text, area, date or a list of choices, hint, hint in Hindi] */
const G = {
  office: ["Name of the office", "कार्यालय का नाम", "text", "Check the name before you send it"], officeAt: ["Address of the office", "कार्यालय का पता", "area"], branch: ["Bank and branch", "बैंक और शाखा का नाम"], date: ["Date of the letter", "पत्र की तारीख", "date"], date2: ["Date of the reminder", "स्मरण पत्र की तारीख", "date"], first: ["Date of the first letter", "पहले पत्र की तारीख", "date"],
  place: ["Place, with a landmark", "जगह, पास की पहचान के साथ", "text", "Such as Hill Road, near the bus stand", "जैसे हिल रोड, बस स्टैंड के पास"], area: ["Area or ward", "मोहल्ला या वार्ड"], since: ["Since which date", "किस तारीख से", "date"], pole: ["Pole number", "खंभे का नंबर"], conn: ["Water connection number", "पानी का कनेक्शन नंबर"], road: ["What is wrong with the road", "सड़क में क्या खराबी है", "area"],
  month: ["Month of the bill", "बिल का महीना"], cons: ["Consumer number", "उपभोक्ता नंबर", "text", "It is printed on the bill"], amount: ["Amount of the bill", "बिल की रकम", "text", "With the currency, such as Rs 1,250 or $80", "मुद्रा के साथ, जैसे 1,250 रुपये"], billno: ["Bill number", "बिल नंबर"], why: ["What looks wrong in the bill", "बिल में क्या गलत लगता है", "area"],
  acct: ["Account number", "खाता संख्या"], need: ["What you need", "आपको क्या चाहिए", [["an updated passbook", "अपडेट की हुई पासबुक"], ["a new passbook", "नई पासबुक"], ["an account statement", "खाते का स्टेटमेंट"]]], from: ["Period from", "अवधि कब से", "date"], to: ["Period to", "अवधि कब तक", "date"],
  kind: ["Which certificate", "कौन सा प्रमाण पत्र"], who: ["Name to be on the certificate", "प्रमाण पत्र किस नाम से"], purpose: ["What it is needed for", "किस काम के लिए"], subject: ["What the letter is about", "पत्र का विषय"], facts: ["What happened, with dates", "क्या हुआ, तारीखों के साथ", "area"], ask: ["What you want them to do", "आप क्या चाहते हैं", "area"],
  ref: ["Earlier complaint number", "पहले की शिकायत का नंबर"], more: ["Anything else they should know", "और कोई ज़रूरी बात", "area"], encl: ["Papers sent with the letter", "पत्र के साथ लगे कागज़", "area", "One on each line"], name: ["Your name", "आपका नाम"], address: ["Your address", "आपका पता", "area"], phone: ["Your phone", "आपका फ़ोन"],
};
const REF = ["[[My earlier complaint number is {ref}.]]", "[[मेरी पहले की शिकायत का नंबर {ref} है।]]"];
/** name: the problem, as on its button. to, sub, facts and ask are [English, Hindi]. find: words people may search with. */
export const LETTERS = {
  street: { name: "Street light not working", file: "street-light", to: ["The Officer in charge (street lights)", "प्रभारी अधिकारी (स्ट्रीट लाइट)"], sub: ["Street light not working at {place}", "{place} पर स्ट्रीट लाइट बंद है"],
    facts: ["The street light at {place}, {area}, has not been working since {since}. [[The number on the pole is {pole}.]]", "{area} में {place} पर लगी स्ट्रीट लाइट {since} से बंद है। [[खंभे का नंबर {pole} है।]]"], ask: ["I request you to have the light repaired, and to let me know when the work will be done.", "निवेदन है कि इस लाइट को ठीक करवाया जाए और काम कब तक होगा, यह बताया जाए।"], find: "street light lights streetlight lamp pole dark batti bijli khamba स्ट्रीट लाइट बत्ती खंभा अंधेरा" },
  water: { name: "No water", file: "no-water", to: ["The Officer in charge (water supply)", "प्रभारी अधिकारी (जल आपूर्ति)"], sub: ["No water supply at {place}", "{place} पर पानी नहीं आ रहा है"],
    facts: ["There has been no water supply at {place}, {area}, since {since}. [[The water connection number is {conn}.]]", "{area} में {place} पर {since} से पानी नहीं आ रहा है। [[पानी का कनेक्शन नंबर {conn} है।]]"], ask: ["I request you to restore the supply, and to let me know the reason for the stoppage.", "निवेदन है कि पानी की आपूर्ति फिर से चालू करवाई जाए और रुकावट का कारण बताया जाए।"], find: "water supply tap jal paani pani nal पानी जल नल" },
  garbage: { name: "Garbage not collected", file: "garbage", to: ["The Officer in charge (cleaning)", "प्रभारी अधिकारी (सफ़ाई)"], sub: ["Garbage not collected at {place}", "{place} से कचरा नहीं उठाया गया है"],
    facts: ["Garbage at {place}, {area}, has not been collected since {since}.", "{area} में {place} पर पड़ा कचरा {since} से नहीं उठाया गया है।"], ask: ["I request you to have it collected, and to let me know the days on which garbage will be collected here.", "निवेदन है कि कचरा उठवाया जाए और यहाँ कचरा उठाने के दिन बताए जाएँ।"], find: "garbage trash waste cleaning dustbin kachra kooda kuda safai कचरा कूड़ा सफाई सफ़ाई" },
  road: { name: "Road broken", file: "broken-road", to: ["The Officer in charge (roads)", "प्रभारी अधिकारी (सड़क)"], sub: ["Broken road at {place}", "{place} पर टूटी सड़क"],
    facts: ["The road at {place}, {area}, is broken. [[It has been like this since {since}.]]\n\nWhat is wrong: {road}", "{area} में {place} पर सड़क टूटी हुई है। [[यह हालत {since} से है।]]\n\nक्या खराबी है: {road}"], ask: ["I request you to have the road inspected and repaired, and to let me know when the work will be done.", "निवेदन है कि सड़क की जाँच करके मरम्मत करवाई जाए और काम कब तक होगा, यह बताया जाए।"], find: "road broken pothole potholes repair sadak gaddha gadda सड़क गड्ढा" },
  bill: { name: "Wrong electricity bill", file: "electricity-bill", to: ["The Officer in charge (billing)", "प्रभारी अधिकारी (बिल)"], sub: ["Please check my electricity bill for {month}", "{month} के बिजली बिल की जाँच के लिए निवेदन"],
    facts: ["I believe there is a mistake in my electricity bill for {month}. My consumer number is {cons}. The amount of the bill is {amount}. [[The bill number is {billno}.]]\n\nWhat looks wrong: {why}", "मुझे लगता है कि मेरे {month} के बिजली बिल में गलती है। उपभोक्ता नंबर {cons} है। बिल की रकम {amount} है। [[बिल नंबर {billno} है।]]\n\nक्या गलत लगता है: {why}"], ask: ["I request you to check the meter reading and the bill. If there is a mistake, please give me a corrected bill.", "निवेदन है कि मीटर की रीडिंग और बिल की जाँच की जाए। गलती मिले तो सही किया हुआ बिल दिया जाए।"], find: "electricity electric power bill meter reading bijli बिजली बिल मीटर" },
  bank: { name: "Bank passbook or statement", file: "bank-request", bank: true, asks: true, to: ["The Branch Manager", "शाखा प्रबंधक"], sub: ["Request for {need}", "निवेदन: {need}"],
    facts: ["I have an account in your branch. The account number is {acct}. I need {need}[[ for the period from {from} to {to}]].", "आपकी शाखा में मेरा खाता है। खाता संख्या {acct} है। मुझे {need} चाहिए। [[अवधि: {from} से {to} तक।]]"], ask: ["I request you to provide this. If a form or any other paper is needed, please let me know.", "निवेदन है कि इसे उपलब्ध करवाया जाए। कोई फ़ॉर्म या कागज़ चाहिए तो कृपया बताएँ।"], find: "bank passbook statement branch account khata बैंक पासबुक खाता स्टेटमेंट शाखा" },
  certificate: { name: "Ask for a certificate", file: "certificate-request", asks: true, to: ["The Officer in charge (certificates)", "प्रभारी अधिकारी (प्रमाण पत्र)"], sub: ["Request for a certificate: {kind}", "प्रमाण पत्र के लिए निवेदन: {kind}"],
    facts: ["I need this certificate: {kind}. The name to be on it is {who}. It is needed for this purpose: {purpose}.", "मुझे यह प्रमाण पत्र चाहिए: {kind}। यह {who} के नाम से चाहिए। यह इस काम के लिए चाहिए: {purpose}।"], ask: ["I request you to issue the certificate. If a form or any other paper is needed, please let me know.", "निवेदन है कि यह प्रमाण पत्र दिया जाए। कोई फ़ॉर्म या कागज़ चाहिए तो कृपया बताएँ।"], find: "certificate birth income caste residence domicile praman patra प्रमाण पत्र प्रमाणपत्र" },
  other: { name: "Something else", file: "letter", to: ["The Officer in charge", "प्रभारी अधिकारी"], sub: ["{subject}", "{subject}"], facts: ["{facts}", "{facts}"], ask: ["What I request: {ask}", "मेरा निवेदन: {ask}"], find: "complaint complain office officer authority authorities municipal municipality corporation council nagar nigam panchayat shikayat shikayati sarkari शिकायत कार्यालय नगर निगम पंचायत" },
};
/** The letter that fits what was typed in the search box, or "". */
export function letterFor(q) {
  const ws = new Set(String(q || "").toLowerCase().match(/[\p{L}\p{M}\p{N}]+/gu) || []); let best = "", most = 0;
  for (const [id, l] of Object.entries(LETTERS)) { const n = l.find.split(" ").filter((w) => ws.has(w)).length; if (n > most) { most = n; best = id; } } return best;
}

/* ---------- The letter ---------- */
const T = { to: ["To,", "सेवा में,"], date: ["Date: ", "दिनांक: "], sub: ["Subject: ", "विषय: "], again: ["Reminder: ", "स्मरण पत्र: "], dear: ["Dear Sir or Madam,", "महोदय/महोदया,"], thanks: ["Thank you.", "धन्यवाद।"], close: ["Yours faithfully,", "सादर,"], phone: ["[[Phone: {phone}]]", "[[फ़ोन: {phone}]]"], encl: ["[[Sent with this letter:\n{encl}]]", "[[पत्र के साथ:\n{encl}]]"],
  wrote: ["I wrote to your office on {first} about the matter below. [[The complaint number is {ref}.]] As far as I know, it is still open.", "मैंने {first} को नीचे लिखे विषय के बारे में आपके कार्यालय को पत्र लिखा था। [[शिकायत का नंबर {ref} है।]] मेरी जानकारी में यह मामला अभी बाकी है।"],
  blank: { name: ["Name: ", "नाम: "], address: ["Address: ", "पता: "] }, copy: ["Copy for the office stamp", "कार्यालय की मुहर के लिए प्रति"], got: ["Received by (name, date and stamp):", "प्राप्तकर्ता (नाम, तारीख और मुहर):"] };
/** -> [[class, text with gaps], ...] from the top of the page to the bottom */
const script = (l, n, two) => [["to", `${T.to[n]}\n${l.to[n]}\n{${l.bank ? "branch" : "office"}}[[\n{officeAt}]]`], ["date", `${T.date[n]}{${two ? "date2" : "date"}}`], ["sub", T.sub[n] + (two ? T.again[n] : "") + l.sub[n]], ["", T.dear[n]], ...(two ? [["", l.asks ? T.wrote[n].replace(/\[\[.*?\]\] /, "") : T.wrote[n]]] : []), ...l.facts[n].split("\n\n").map((t) => ["", t]), ...(two || l.asks ? [] : [["", REF[n]]]), ["", "[[{more}]]"], ["", l.ask[n]], ["", T.thanks[n]], ["", T.close[n]], ["sign", ""], ["", `{name}\n{address}[[\n${T.phone[n].slice(2, -2)}]]`], ["encl", T.encl[n]]];
const idsIn = (s) => [...s.matchAll(/\{(\w+)\}/g)].map((m) => m[1]), day = (v, n) => { const d = new Date(v + "T00:00"); return isNaN(d) ? v : d.toLocaleDateString(n ? "hi-IN" : dayWay, { day: "numeric", month: "long", year: "numeric" }); };
/** Words that say where by themselves, so that the letter does not say "at near the bus stand" or "के पास पर". */
const WHERE = /^(near|opposite|behind|beside|in front of|next to|outside|inside|between|along|at|in|on)(?=\s)/i, WHERE_HI = /(^|\s)(पास|सामने|पीछे|आगे|बगल में|में|पर|बाहर|अंदर|नीचे|ऊपर|किनारे)$/, low = (w) => w.toLowerCase();
/** Makes what was typed fit the words around it: a word that would stand twice is written once, also a full stop. ps is changed and given back. */
function join(ps, n) {
  ps.forEach((x, i) => {
    if (!x.v) return; const a = typeof ps[i - 1] === "string" ? ps[i - 1] : "", b = typeof ps[i + 1] === "string" ? ps[i + 1] : "", last = /(\S+) $/.exec(a)?.[1], w = !n && x.g === "place" && / at $/.test(a) && WHERE.exec(x.v)?.[0];
    if (w) { ps[i - 1] = a.slice(0, -3); x.v = low(w) + x.v.slice(w.length); } else if (last && !/[:,]$/.test(last) && low(x.v).startsWith(low(last) + " ")) x.v = x.v.slice(last.length).trim();
    if (n && x.g === "place" && b.startsWith(" पर ") && WHERE_HI.test(x.v)) ps[i + 1] = b.slice(3); else for (let k = 3; k; k--) { const m = new RegExp(`^(?: [^\\s.।,]+){${k}}(?=[\\s.।,]|$)`).exec(b); if (m && x.v.endsWith(m[0])) { ps[i + 1] = b.slice(m[0].length); break; } }
    if (/^[.।]/.test(ps[i + 1] || "")) x.v = x.v.replace(/[.।]+$/, "");
  }); return ps;
}
/** One text -> parts: a string, {g: gap, v: what is in it}, or {add: gaps} for a part that is left out while empty. */
function parts(s, has, n) {
  const flat = (t) => t.split(/(\{\w+\})/).filter(Boolean).map((x) => { const id = /^\{(\w+)\}$/.exec(x)?.[1]; if (!id) return x; const v = has(id), k = G[id][2]; return { g: id, v: !v ? "" : Array.isArray(k) ? k[v][n] : k === "date" ? day(v, n) : v }; });
  return join(s.split(/(\[\[[^]*?\]\])/).filter(Boolean).flatMap((x) => { if (!x.startsWith("[[")) return flat(x); const ids = idsIn(x); return ids.some(has) ? flat(x.slice(2, -2)) : [{ add: ids, own: x[2] === "\n" }]; }), n);
}
const CSS = DOC_CSS + "p{margin:0 0 .85em}.date{text-align:right}.sub{font-weight:bold}.sign{height:40px;margin:0}.ln{white-space:nowrap}.rule{display:block;border-bottom:1px solid #555;height:27px}.copy{text-align:center;font-weight:bold;border-bottom:1px solid #555;padding-bottom:5px}.got{border:1px solid #555;padding:7px 10px;margin-top:14px;break-inside:avoid}";
function asHtml(l, n, two, has, edit) {
  return script(l, n, two).map(([c, s]) => {
    if (c === "sign") return edit ? "<p><br></p>" : '<p class="sign"></p>';
    const h = parts(s, has, n).map((x) => { if (typeof x === "string") return esc(x); if (x.add) return ""; if (x.v) return esc(x.v); if (edit) return `[${esc(G[x.g][n])}]`; const k = G[x.g][2]; return (T.blank[x.g]?.[n] || "") + (k === "area" ? '<span class="rule"></span><span class="rule"></span>' : `<span class="ln">${"_".repeat(k === "date" ? 18 : 26)}</span>`); }).join("").trim().replace(/\n/g, "<br>");
    return h && (edit ? `<p${c === "date" ? ' style="text-align:right"' : ""}>${c === "sub" ? `<b>${h}</b>` : h}</p>` : `<p class="${c}">${h}</p>`);
  }).join("");
}

/* ---------- What is kept ---------- */
const obj = (v) => (v && typeof v === "object" && !Array.isArray(v) ? v : {});
function read() {
  let v; try { v = JSON.parse(localStorage.getItem(KEY)); } catch { /* damaged, or storage is blocked */ } v = obj(v); const d = { lang: v.lang === 1 ? 1 : 0, paper: SIZES[v.paper] && PAPERS.some(([k]) => k === v.paper) ? v.paper : "", me: {}, of: {} }, take = (from, to, ids) => { for (const k of ids) if (typeof from[k] === "string") to[k] = from[k]; };
  take(obj(v.me), d.me, ME); for (const id in LETTERS) { const w = obj(obj(v.of)[id]); if (!Object.keys(w).length) continue; take(w, (d.of[id] = {}), [...Object.keys(G), "made", "two"]); const x = d.of[id]; if (x.need && !G.need[2][x.need]) delete x.need; } return d;
}

/** o: {root, back(): to the editor, edit(html, name): opens the text there} */
export function openLetter(id, { root, back, edit }) {
  const l = LETTERS[id], d = read(), me0 = { ...d.me }, wide = matchMedia("(min-width:900px)"); let mine = (d.of[id] ||= { date: ISO() }), two = mine.two === "1", ids = [], cur = "", timer, warned = false;
  const has = (k) => { const v = ME.includes(k) ? d.me[k] : mine[k]; return v?.trim() ? v.trim() : ""; }, put = (k, v) => ((ME.includes(k) ? d.me : mine)[k] = v), nameOf = (k) => G[k][0];
  const needed = () => [...new Set(script(l, d.lang, two).flatMap(([, s]) => parts(s, has, d.lang)).filter((x) => x.g && !x.v).map((x) => x.g))];
  const paper = el("div.ol-paper", { role: "group", "aria-label": "The letter" }), left = el("b", { role: "status" }), form = el("div.ol-list"), kept = el("p.small", { role: "status" }), res = el("div.plate.out", { hidden: true }), m = meter(), go = button("Make the letter", () => make(), "");
  const nextB = button("Next gap", () => next(), ".ghost.small"), lang = choice("Language of the letter", [[0, "English"], [1, "हिन्दी (Hindi)"]], d.lang, (v) => { d.lang = v; changed(); build(); }), which = choice("First letter or reminder", [[false, "First letter"], [true, "Letter 2, a reminder"]], two, turn), sheet = choice("Paper", PAPERS, d.paper || paperHere(), (v) => { d.paper = v; changed(); });
  const said = el("p.ol-said", { "aria-hidden": "true" }), panel = el("div.ol-gaps", { onkeydown: (e) => { if (e.key === "Escape") shut(true); } }, form, el("div.ol-nav", {}, button("Back", () => step(-1), ".ghost"), button("Done", () => shut(true), ".ghost"), said, button("Next", () => next(), "")));
  const side = el("div.ol-side", {}, el("div.ol-bar", {}, left, nextB), paper, el("p.small", {}, "A plain letter, not legal advice. Check the name of the office."));
  // The account number belongs to the branch beside it, so the two never come from different banks.
  const bankOf = (p) => [valueOf(p, "bankname"), valueOf(p, "branch")].filter(Boolean).join(", "), pair = (of, other, its) => (p, alone) => (alone || !has(other) || has(other) === its(p).trim() ? of(p) : ""), acctOf = (p) => valueOf(p, "account");
  const ours = { name: (p) => valueOf(p, "name"), address: (p) => addressLines(p, false), phone: (p) => valueOf(p, "phone"), branch: pair(bankOf, "acct", acctOf), acct: pair(acctOf, "branch", bankOf) };
  const mo = offer({ lines: () => Object.keys(ours).filter((k) => ids.includes(k)).map((k) => ({ id: k, t: nameOf(k), get: () => has(k), of: ours[k], max: G[k][2] === "area" ? 900 : 120, ask: k === "acct" && "Also fill in my account number. It will be printed in the letter." })), put(o) { for (const k in o) put(k, o[k]); changed(); build(); }, at: (k) => $("#ol-" + k, form), typed: () => [["name", "name"], ["phone", "phone"], ["address", "address"], ["acct", "account"]].filter(([k]) => ids.includes(k)).map(([k, to]) => ({ k: to, t: k === "address" ? "Address" : "", v: has(k) })) });
  const all = el("div.ol", {}, el("div.plate.work", {}, el("p.acts.ol-top", {}, button("All letters", back)), el("section.step", {}, el("h2", {}, l.name), el("div.ol-pick", {}, lang.box, sheet.box, which.box), mo.box), el("div.ol-two", {}, panel, side), mo.after,
    el("section.step.run", {}, el("p.acts", {}, go, button("Change the words", () => edit(asHtml(l, d.lang, two, has, true), l.file, sheet.value), ".ghost"), button("Clear", clear, ".ghost")), m.box)), kept, res);
  root.replaceChildren(all);

  /* The gaps, in the order of the letter */
  function build() {
    ids = [...new Set(script(l, d.lang, two).flatMap(([, s]) => idsIn(s)))]; const opt = new Set(script(l, d.lang, two).flatMap(([, s]) => [...s.matchAll(/\[\[[^]*?\]\]/g)].flatMap((x) => idsIn(x[0]))));
    form.replaceChildren(...ids.map((k) => {
      const [en, hi, kind = "text", tip, tipHi] = G[k], hint = (d.lang && tipHi) || tip, at = { id: "ol-" + k, "aria-describedby": hint ? "ol-h-" + k : null, "data-g": k, dir: /^(text|area)$/.test(kind) ? "auto" : null, lang: d.lang && kind !== "date" ? "hi" : null, onfocus: () => mark(k), oninput: (e) => { put(k, e.target.value); changed(); } }, v = (ME.includes(k) ? d.me[k] : mine[k]) || "";
      const i = Array.isArray(kind) ? el("select", at, el("option", { value: "" }, "Choose"), kind.map((o, x) => el("option", { value: String(x), selected: v === String(x) }, d.lang ? `${o[1]} (${o[0]})` : o[0]))) : kind === "area" ? el("textarea", { ...at, rows: "2", maxlength: "900" }) : el("input", { ...at, type: kind, maxlength: kind === "text" ? "120" : null, autocomplete: { name: "name", phone: "tel" }[k] || "off", inputmode: k === "phone" ? "tel" : null, enterkeyhint: "next", onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); next(); } } });
      if (!Array.isArray(kind)) i.value = v;
      return el("div.ol-f", { "data-f": k }, el("label", { for: "ol-" + k }, d.lang ? [el("span", { lang: "hi" }, hi), " · ", en] : en, el("small", {}, opt.has(k) && "Only if you want it in the letter")), i, hint && el("small", { id: "ol-h-" + k, lang: d.lang && tipHi ? "hi" : null }, hint));
    })); draw(); if (cur && ids.includes(cur)) mark(cur); else cur = "";
  }
  function draw() {
    const n = d.lang, miss = needed(), tap = (k, cls, t) => el("span.ol-g" + cls, { role: "button", tabindex: "0", "data-g": k, "aria-label": `${nameOf(k)}${cls === ".empty" ? ", empty" : ""}`, onclick: () => fill(k), onkeydown: (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fill(k); } } }, t);
    paper.lang = n ? "hi" : "en"; paper.replaceChildren(...script(l, n, two).map(([c, s]) => { const ps = parts(s, has, n); return el("p" + (c ? ".ol-" + c : ""), {}, c === "sign" ? el("span.ol-hint", { lang: "en" }, "Space to sign") : ps.map((x) => (typeof x === "string" ? x : x.add ? tap(x.add[0], ".add", (x.own ? "\n+ " : "+ ") + G[x.add[0]][n]) : tap(x.g, x.v ? "" : ".empty", x.v || G[x.g][n])))); }));
    const t = miss.length ? (miss.length === 1 ? "1 gap left" : miss.length + " gaps left") : "No gaps left"; if (left.textContent !== t) said.textContent = left.textContent = t; nextB.hidden = !miss.length; which.box.hidden = !mine.made && !two; light(); mo.draw();
  }
  const light = () => { for (const g of $$(".ol-g", paper)) g.classList.toggle("on", g.dataset.g === cur); };
  function mark(k) { cur = k; for (const f of form.children) f.classList.toggle("cur", f.dataset.f === k); light(); if (all.classList.contains("typing")) see(); }
  /** Opens one gap. On a phone it stands alone above the keyboard. */
  function fill(k) { if (!wide.matches) { all.classList.add("typing"); mark(k); lift(); } const i = $("#ol-" + k, form); i.focus({ preventScroll: !wide.matches }); if (wide.matches) i.scrollIntoView({ block: "nearest" }); else see(); }
  function step(by) { const i = ids.indexOf(cur) + by; if (i >= 0 && i < ids.length) fill(ids[i]); }
  /** The next empty gap after this one, optional ones too. At the end it goes back to those the letter needs. */
  function next() { const miss = needed(), at = ids.indexOf(cur), k = cur && all.contains(document.activeElement) ? ids.slice(at + 1).find((x) => !has(x)) || miss.find((x) => x !== cur) : miss[0]; if (k) fill(k); else if (miss.length) { toast(`Still empty: ${nameOf(miss[0]).toLowerCase()}.`); fill(miss[0]); } else { shut(); go.focus(); } }
  function shut(home) { if (!all.classList.contains("typing")) return; all.classList.remove("typing"); if (home) $(`.ol-g[data-g="${cur}"]`, paper)?.focus({ preventScroll: true }); }
  const vv = window.visualViewport, lift = () => { if (vv) panel.style.setProperty("--kb", Math.max(0, Math.round(innerHeight - vv.height - vv.offsetTop)) + "px"); }, moved = () => { if (!all.classList.contains("typing")) return; lift(); }, sized = () => { moved(); if (all.classList.contains("typing")) see(); };
  /** Brings the gap on the paper above the panel. */
  function see() { requestAnimationFrame(() => { const g = $(`.ol-g[data-g="${cur}"]`, paper); if (!g || !all.classList.contains("typing")) return; const r = g.getBoundingClientRect(), top = vv?.offsetTop || 0, end = panel.getBoundingClientRect().top; if (r.top < top + 12 || r.bottom > end - 16) scrollBy(0, r.top - top - Math.max(12, (end - top) / 3)); }); }
  const over = () => shut(); wide.addEventListener("change", over); vv?.addEventListener("resize", sized); vv?.addEventListener("scroll", moved);

  function changed() { res.hidden = true; draw(); clearTimeout(timer); kept.textContent = ""; timer = setTimeout(save, 500); }
  /** What to keep. Another tab may have written another letter meanwhile, so only this letter goes in, and of the name, address and phone what was changed here. */
  function joined(own) { const now = read(), of = { ...now.of }, me = now.me; if (own) of[id] = own; else delete of[id]; for (const k of ME) if ((d.me[k] || "") !== (me0[k] || "")) me[k] = me0[k] = d.me[k] || ""; return { ...d, me, of }; }
  function save() { clearTimeout(timer); mine.two = two ? "1" : ""; try { localStorage.setItem(KEY, JSON.stringify(joined(mine))); kept.textContent = "Kept in this browser, so you can write a reminder later."; } catch { kept.textContent = "This browser cannot keep the letter. Save the PDF before you leave."; if (!warned) toast(kept.textContent); warned = true; } }
  function turn(v) { two = v; if (which.value !== v) which.set(v, true); if (v) { mine.first ||= mine.made || mine.date || ""; if (!mine.date2 && mine.first !== ISO()) mine.date2 = ISO(); } cur = ""; changed(); build(); }
  function clear() { const was = structuredClone(d), wasTwo = two; d.of[id] = mine = { date: ISO() }; d.me = {}; two = false; which.set(false, true); cur = ""; changed(); build(); clearTimeout(timer); try { const k = joined(); if (Object.keys(k.of).length) localStorage.setItem(KEY, JSON.stringify(k)); else localStorage.removeItem(KEY); } catch { /* storage is blocked */ } kept.textContent = "";
    toast("Letter cleared, with your name, address and phone.", { label: "Undo", run: () => { Object.assign(d, was); mine = d.of[id]; two = wasTwo; which.set(two, true); lang.set(d.lang, true); sheet.set(d.paper || paperHere(), true); changed(); build(); } }); }

  /** Makes the PDF on one page, with smaller letters if it has to. copy: a second page for the stamp. */
  async function make(copy = false) {
    shut(); const miss = needed(); if (miss.length && !copy) {
      const r = await dialog(miss.length === 1 ? "1 gap is empty" : `${miss.length} gaps are empty`, el("p", {}, `${miss.map((k) => nameOf(k).toLowerCase()).join(", ")}. ${miss.length === 1 ? "It prints as a line" : "They print as lines"} to write on.`), [{ label: "Fill them", value: () => "fill" }, { label: "Print with lines", ghost: true, value: () => "go" }]); if (r === "fill") { cur = ""; fill(miss[0]); } if (r !== "go") return;
    }
    go.disabled = true; res.hidden = true;
    try {
      const n = d.lang, one = asHtml(l, n, two, has), html = copy ? `${one}<div style="break-before:page"></div><p class="copy">${T.copy[n]}</p>${one}<div class="got">${T.got[n]}<br><br><br><br>${"_".repeat(26)}</div>` : one, want = copy ? 2 : 1, name = l.file + (two ? "-reminder" : "") + (copy ? "-with-copy" : "") + ".pdf"; let b, got;
      for (const z of [12.5, 12, 11.5, 11, 10.5, 10, 9.5, 9, 8.5]) { m.set(0.3, "Making the letter…"); b = await htmlToPdf(html, { size: SIZES[sheet.value], margin: copy ? [48, 60, 44, 60] : [60, 60, 56, 60], title: `${l.name}${two ? ", reminder" : ""}`, css: CSS + `body{font-size:${z}pt${z < 10 ? ";line-height:1.3" : ""}}` }); got = shape.get(b)?.n; if (got <= want) break; }
      m.done(); if (!two) mine.made = mine.date || ""; save(); draw();
      const more = el("div.ol-after", {}, el("p.acts", {}, !copy && button("Add an office copy", () => make(true)), !two && mine.made && button("Letter 2, a reminder", () => { turn(true); all.scrollIntoView(); })), !copy && el("p.small", {}, "The office copy is a second page with a box for the stamp. Keep that page."));
      results(res, [out(name, b)], { html: more, note: [miss.length && `${miss.length === 1 ? "1 gap is a line" : miss.length + " gaps are lines"} to write on.`, got > want && `The text is long, so this file has ${got} pages.`, "Read it once and sign it before you send it."].filter(Boolean).join(" ") });
    } catch (e) { m.fail(e, false); } go.disabled = false;
  }
  build(); busy(true); scrollTo(0, 0);
  return { close() { if (timer) save(); clearTimeout(timer); wide.removeEventListener("change", over); vv?.removeEventListener("resize", sized); vv?.removeEventListener("scroll", moved); root.replaceChildren(); busy(false); } };
}
