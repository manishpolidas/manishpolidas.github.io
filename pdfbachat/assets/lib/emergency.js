// Emergency card: whom to call on the front, health facts on the back. 85 x 54 mm when folded, one side of a sheet.
// Every fact is printed as it was typed. Nothing is filled in by itself, completed or corrected. A tap on “Use my details” fills empty lines (details-offer.js). An odd phone number is only pointed out.
// Health information: kept (pb-sos, this browser only) only while the person ticks to keep it. Pages are drawn by the code of Certificates for a class (cert.js).
import { L, el, out, openLib, savePdf, download, inIndia, plural, PAPERS, paperHere, paperOf, paperSize, UserError } from "./core.js";
import { field, meter, results, busy, dialog } from "./ui.js";
import { button, choice, paperPick } from "./kit.js";
import { valueOf } from "./details.js";
import { offer } from "./details-offer.js";
import { FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, paint, makePdf, safe } from "./cert.js";

const KEY = "pb-sos", MM = 72 / 25.4, { min, max, round, floor } = Math, B = FONT.helvB, R = FONT.helv;
/** key: [label, most letters, name used in messages] */
const TEXT = {
  n: ["Name", 60, "Name"], c1: ["Name", 60, "Call first, name"], r1: ["Who they are to you", 30, "Call first, who they are"], p1: ["Phone number", 40, "Call first, phone number"], c2: ["Name", 60, "Call next, name"], r2: ["Who they are to you", 30, "Call next, who they are"], p2: ["Phone number", 40, "Call next, phone number"],
  bgx: ["Blood group, as your report writes it", 24, "Blood group"], al: ["Allergies", 300, "Allergies"], me: ["Medicines", 300, "Medicines"], il: ["Illness", 300, "Illness"], dr: ["Doctor", 60, "Doctor"], dp: ["Doctor’s phone number", 40, "Doctor’s phone number"], ad: ["Address", 200, "Address"],
};
const GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"], PHONES = ["p1", "p2", "dp"], KEYS = [...Object.keys(TEXT), "bg", "lang", "copies", "month", "paper"], EMPTY = () => ({ ...Object.fromEntries(Object.keys(TEXT).map((k) => [k, ""])), bg: "", lang: "en", copies: 2, month: true, paper: paperHere() });

/* ---------- Looking at a phone number. It is never changed ---------- */
/** -> why a number should be looked at again, or "" */
function phoneNote(t) {
  const s = clean(t); if (!s) return ""; const n = (s.match(/\p{Nd}/gu) || []).length, d = s.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).replace(/\D/g, ""), plus = /^\(?\+/.test(s), tail = " It is printed as you typed it.";
  if (!n) return "There is no number here." + tail; if (/\p{L}/u.test(s)) return "There are letters in this number. Check it." + tail; const say = (w) => `This number has ${plural(n, "digit")}, which looks too ${w}. Check it.${tail}`;
  if ((plus && !/^\+?91/.test(d)) || (!plus && !inIndia())) return n < 8 ? say("short") : n > 15 ? say("long") : ""; const want = plus ? 12 : d[0] === "0" ? 11 : 10; if (n < want) return say("short"); return n > want && !(n === 12 && d.startsWith("91")) && !(n === 11 && d.startsWith("1800")) ? say("long") : "";
}

/* ---------- Words the card itself prints ---------- */
const MON = "January February March April May June July August September October November December".split(" "), MONH = "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split(" ");
const SAY = {
  en: { head: "In an emergency, call", n: "My name", bg: "Blood group", al: "Allergies", me: "Medicines", il: "Illness", dr: "Doctor", ad: "Address", "+": "positive", "-": "negative", on: (y, m) => `Written in ${MON[m]} ${y}`, fold: "Fold", how: "Cut on the solid lines. Fold on the dashed line, with the words outside.", rule: "This line must be 5 cm long. If not, print again at 100%." },
  hi: { head: "आपात स्थिति में फ़ोन करें", n: "मेरा नाम", bg: "रक्त समूह", al: "एलर्जी", me: "दवाइयाँ", il: "बीमारी", dr: "डॉक्टर", ad: "पता", "+": "पॉज़िटिव", "-": "नेगेटिव", on: (y, m) => `${MONH[m]} ${y} में लिखा`, fold: "मोड़ें", how: "बिना टूटी लाइनों पर काटें। बीच की टूटी लाइन पर मोड़ें, लिखाई बाहर रहे।", rule: "यह लाइन 5 सेमी लंबी होनी चाहिए। न हो तो 100% पर फिर छापें।" },
};
const word = (d, k, ...a) => (d.lang === "both" ? ["en", "hi"] : [d.lang === "hi" ? "hi" : "en"]).map((l) => (a.length ? SAY[l][k](...a) : SAY[l][k])).join(" / ");

/* ---------- Text on paper ---------- */
const runs = (f, t) => { if (RTL.test(t)) return [t]; const v = []; let ok; for (const x of t.split(/( )/)) { if (!x) continue; const p = plain(f, x); if (v.length && (x === " " || p === ok)) v[v.length - 1] += x; else { v.push(x); ok = p; } } return v; };
const long = (f, t) => runs(f, t).reduce((a, x) => a + wide(f, x), 0), write = (f, t, z, x, y, c) => runs(f, t).map((s) => { const i = { t: s, f, z, ls: 0, x, y, c }; x += wide(f, s) * z; return i; });
const glue = (t) => t.replace(/ /g, "\u00a0"), rect = (x, y, w, h) => [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]], INK = "#111111", RED = "#B3182B", GREY = "#8A8A8A", NONE = "#767676";
/** Lines of each paragraph at size 1. a: room on the very first line, after a label. bad: a single word is wider than a line. */
function wrap(f, t, w, a) { const v = []; let l = "", room = a; const end = () => { v.push(l); l = ""; room = w; }; for (const p of String(t).split("\n").map(clean).filter(Boolean)) { if (v.length || l) end(); for (const x of p.split(" ")) { const j = l ? l + " " + x : x; if (long(f, j) <= room) { l = j; continue; } if (l || room < w) end(); l = x; if (long(f, x) > w) v.bad = true; } } if (l) v.push(l); return v; }
/** A label in bold and what was typed after it, w wide. Letters of tall scripts are made one eighth larger. */
function block(lead, t, z, w, { f = R, c = INK, lc = INK } = {}) {
  const tall = TALL.test(lead + t), a = tall ? 1.0 : 0.76, d = tall ? 0.4 : 0.23, lh = tall ? 1.4 : 1.2; z *= tall ? 1.125 : 1; let ld = lead ? long(B, lead + ": ") : 0; const own = ld > (w / z) * 0.6, ls = wrap(f, t, w / z, own || !t ? w / z : w / z - ld); if (own && t) ls.unshift(""); if (own) ld = 0;
  return { bad: ls.bad || (own && long(B, lead + ":") > w / z), n: ls.length, line: z * lh, h: z * (a + d + lh * (max(1, ls.length) - 1)), put: (x, y) => [...(lead ? write(B, lead + ":", z, x, y + z * a, lc) : []), ...ls.flatMap((l, i) => (l ? write(f, l, z, x + (i ? 0 : ld * z), y + z * (a + lh * i), c) : []))] };
}

/* ---------- One half of the card ---------- */
const CW = 85 * MM, CH = 54 * MM, EDGE = 3.5 * MM, IN = CW - 2 * EDGE, LEAST = 8, LEASTN = 13, lerp = (a, b, s) => a + (b - a) * s, tel = (t) => glue(clean(t)), who = (d, i) => [clean(d["c" + i]), clean(d["r" + i])].filter(Boolean).join(", ");
/** Letters as large as fit, never smaller than LEAST. build(s) -> {parts: [{k, b}], room, gap, draw(left)}; s from 0 to 1. -> {items} or {full: keys to shorten, over} */
function largest(build) {
  const look = (s) => { const r = build(s); r.h = r.parts.reduce((a, p) => a + p.b.h, 0) + r.gap * max(0, r.parts.length - 1); r.ok = r.h <= r.room && !r.parts.some((p) => p.b.bad); return r; };
  let best = look(0); if (!best.ok) { const wide1 = best.parts.filter((p) => p.b.bad).flatMap((p) => p.k); if (wide1.length) return { full: wide1, wide: true }; let over = best.h - best.room; const v = []; for (const p of [...best.parts].filter((q) => q.k.length && q.b.n > 1).sort((a, b) => b.b.n - a.b.n)) { if (over <= 0) break; v.push(...p.k); over -= p.b.line * (p.b.n - 1); } return { full: v.length ? v : best.parts.flatMap((p) => p.k) }; }
  const top = look(1); if (top.ok) return { items: top.draw(top.room - top.h), s: 1 }; let lo = 0, hi = 1; for (let i = 0; i < 9; i++) { const m = (lo + hi) / 2, r = look(m); if (r.ok) { best = r; lo = m; } else hi = m; } return { items: best.draw(best.room - best.h), s: lo };
}
/** ghost: grey words where something can still be typed, on the screen only. */
function front(d, ghost) {
  const head = word(d, "head"), hz = min(14, (IN - 8) / long(B, head)), tall = TALL.test(head), bh = hz * (tall ? 1.55 : 1.35) + 5, y0 = 2 * MM, band = [{ d: rect(2 * MM, y0, CW - 4 * MM, bh), f: RED }, ...write(B, head, hz, EDGE + 4, y0 + bh / 2 + hz * (tall ? 0.28 : 0.35), "#FFFFFF")];
  const list = [1, 2].map((i) => ({ i, w: who(d, i), p: tel(d["p" + i]) })).filter((x) => x.w || x.p); if (ghost && !list.length) list.push({ i: 1, w: "Name", p: "Phone number", g: true }); const name = clean(d.n), top = y0 + bh + 2 * MM, room = CH - 2.6 * MM - top;
  return largest((s) => {
    const nums = list.filter((x) => x.p), N = min(lerp(LEASTN, 30, s), ...nums.map((x) => IN / long(B, x.p))), small = (a, b) => max(LEAST, min(lerp(a, b, s), N * 0.72)), parts = [];
    for (const x of list) { const c = x.g ? NONE : INK; if (x.w) parts.push({ k: ["c" + x.i, "r" + x.i].filter((k) => clean(d[k])), b: block("", x.w, small(LEAST, 14), IN, { c }) }); if (x.p) { const a = TALL.test(x.p) ? 1 : 0.76, z = N; parts.push({ k: ["p" + x.i], num: true, b: { bad: long(B, x.p) * LEASTN > IN + 0.01, n: 1, line: z, h: z * (a + 0.16) + 3.5, put: (X, y) => write(B, x.p, z, X, y + z * a, c) } }); } }
    if (name || ghost) parts.push({ k: name ? ["n"] : [], foot: true, b: block(word(d, "n"), name || "Name", small(LEAST, 12), IN, { f: name ? B : R, c: name ? INK : NONE }) });
    const gap = 2.5; return { parts, room, gap, draw(left) { const o = [...band], own = parts.filter((p) => !p.foot), foot = parts.find((p) => p.foot), groups = max(1, list.length), add = min(left / (groups + (foot ? 0.5 : 1)), 16); let y = top + (foot || list.length > 1 ? min(add * 0.4, 5) : left / 2), was; for (const p of own) { if (was?.num) y += add * 0.8; o.push(...p.b.put(EDGE, y)); y += p.b.h + gap; was = p; } if (foot) o.push(...foot.b.put(EDGE, top + room - foot.b.h)); return o; } };
  });
}
function blood(d) { return d.bg === "x" ? { t: clean(d.bgx), s: "" } : GROUPS.includes(d.bg) ? { t: d.bg.replace("-", "–"), s: `(${word(d, d.bg.slice(-1))})` } : { t: "" }; }
function back(d, ghost, now = new Date()) {
  const g = blood(d), rows = [["al"], ["me"], ["il"], ["dr", "dp"], ["ad"]].map((k) => [k.filter((x) => clean(d[x])), k[0]]).filter(([k]) => k.length), body = (k) => k.map((x) => (x === "dp" ? tel(d.dp) : d[x])).join(k.length > 1 ? ", " : ""), date = d.month && word(d, "on", now.getFullYear(), now.getMonth());
  if (ghost && !g.t && !rows.length) return { items: ["Nothing on this side yet.", "Blood group and health facts", "are printed here when you fill them in."].flatMap((t, i) => write(R, t, 10, (CW - long(R, t) * 10) / 2, CH / 2 - 10 + i * 14, NONE)) };
  return largest((s) => {
    const z = lerp(LEAST, 12, s), parts = [];
    if (g.t) { const lead = word(d, "bg"), q = z * (TALL.test(lead + g.t + g.s) ? 1.125 : 1), a = long(B, lead + ": ") * q, sw = g.s ? long(R, " " + g.s) * q : 0, Z0 = lerp(13, 24, s), one = (IN - a - sw) / long(B, g.t), two = one < 12, Z = min(Z0, two ? (IN - sw) / long(B, g.t) : one), up = TALL.test(g.t) ? 1 : 0.76, y1 = two ? q * 1.4 : 0; parts.push({ k: d.bg === "x" ? ["bgx"] : [], b: { bad: Z < LEAST, n: two ? 2 : 1, line: Z, h: y1 + max(Z * (up + 0.2), q * 1.2), put: (x, y) => { const base = y + y1 + max(Z * up, two ? 0 : q), X = two ? x : x + a; return [...write(B, lead + ":", q, x, two ? y + q : base, INK), ...write(B, g.t, Z, X, base, INK), ...(g.s ? write(R, g.s, q, X + (long(B, g.t) * Z + long(R, " ") * q), base, INK) : [])]; } } }); }
    for (const [k, l] of rows) parts.push({ k, b: block(word(d, l), body(k).replace(/(\p{Nd}) (?=(mg|ml|mcg|g|iu|units?|मिग्रा|मिली)(?![\p{L}\p{M}]))/giu, "$1\u00a0"), z, IN, { f: l === "al" ? B : R }) }); if (date) parts.push({ k: [], foot: true, b: block("", date, LEAST, IN, {}) });
    const gap = lerp(1.5, 4, s), top = 3.2 * MM, room = CH - top - 2.6 * MM; return { parts, room, gap, draw(left) { const o = [], add = min(left / max(1, parts.length), 7); let y = top; for (const p of parts) { if (p.foot) { o.push(...p.b.put(EDGE, top + room - p.b.h)); continue; } o.push(...p.b.put(EDGE, y)); y += p.b.h + gap + add; } return o; } };
  });
}
/** Both halves. error: what to say when one of them is too full. */
function layout(d, ghost, now) {
  const f = front(d, ghost), b = back(d, ghost, now), v = []; for (const [r, n] of [[f, "front"], [b, "back"]]) if (r.full) v.push({ side: n, keys: r.full, t: r.wide ? `The ${n} of this card is full: something is too long for one line.` : `The ${n} of this card is full. Keep the most important words.` }); return { f, b, full: v };
}

/* ---------- The sheet ---------- */
const moved = (items, x, y) => items.map((i) => (i.d ? { ...i, d: i.d.map(([c, ...v]) => [c, ...v.map((n, j) => n + (j % 2 ? y : x))]) } : { ...i, x: i.x + x, y: i.y + y })), line = (x, y, X, Y, s = GREY, w = 0.5) => ({ d: [["M", x, y], ["L", X, Y]], s, w });
/** The front on the left, the back on the right. Folded behind and turned like a page, both stand upright. */
function sheet(d, p) {
  const o = [], [W, H] = paperSize(d.paper), low = H < 800 ? [35, 60.5] : [38, 62], x = (W - 2 * CW) / 2, rx = x, ry = 16 * MM, two = (k) => word(d, k).replace(" / ", "\n"), fold = word(d, "fold"), h1 = block("", two("how"), 9.5, 2 * CW), h2 = block("", two("rule"), 9.5, 2 * CW - 54 * MM); o.push(...h1.put(x, 7 * MM), line(rx, ry + 9 * MM, rx + 50 * MM, ry + 9 * MM, INK, 1), line(rx, ry + 7 * MM, rx, ry + 11 * MM, INK, 1), line(rx + 50 * MM, ry + 7 * MM, rx + 50 * MM, ry + 11 * MM, INK, 1), ...h2.put(rx + 54 * MM, ry + 9 * MM - h2.h / 2));
  for (let i = 0; i < d.copies; i++) { const y = low[0] * MM + i * low[1] * MM; o.push(...moved(p.f.items, x, y), ...moved(p.b.items, x + CW, y), { d: rect(x, y, 2 * CW, CH), s: GREY, w: 0.5 }); for (let a = 0; a < CH; a += 6) o.push(line(x + CW, y + a, x + CW, y + min(a + 3, CH))); const z = 8 * (TALL.test(fold) ? 1.125 : 1); o.push(...write(R, fold, z, x + CW - (long(R, fold) * z) / 2, y - 4, "#555555")); }
  return o;
}
async function make(d, now) {
  const p = layout(d, false, now); if (p.full.length) throw new UserError(p.full.map((q) => q.t).join(" ")); const [W, H] = paperSize(d.paper), b = await makePdf({}, { W, H, fixed: [], each: (q) => q.items, title: "Emergency card" }, [{ name: "", items: sheet(d, p) }], new Map()), P = await L.lib(), doc = await openLib(b); doc.catalog.getOrCreateViewerPreferences().setPrintScaling(P.PrintScaling.None); return { p, b: await savePdf(doc) };
}

/* ---------- What is kept ---------- */
const fits = (v) => !!v && typeof v === "object" && v.app === KEY && v.v === 1 && Object.entries(TEXT).every(([k, [, n]]) => typeof v[k] === "string" && v[k].length <= n) && ["", "?", "x", ...GROUPS].includes(v.bg) && ["en", "hi", "both"].includes(v.lang) && [1, 2, 4].includes(v.copies) && typeof v.month === "boolean";
const take = (v) => Object.fromEntries(KEYS.map((k) => [k, k === "paper" ? paperOf(v[k]) : v[k]])), pack = (d) => JSON.stringify({ app: KEY, v: 1, ...take(d) }), parse = (s) => { try { const v = JSON.parse(s); return fits(v) ? take(v) : null; } catch { return null; } };

/* ---------- The page ---------- */
function mount(root) {
  let raw = null, base = null, on = false, unread = false, shut = false, ready = false, working = false, timer = 0, raf, seq = 0, side = "front", P0 = null; try { raw = localStorage.getItem(KEY); } catch { shut = true; }
  let d = EMPTY(); if (raw != null) { base = parse(raw); if (base) { d = { ...base }; on = true; } else unread = true; }
  const m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; }, filled = () => !!d.bg || Object.keys(TEXT).some((k) => clean(d[k])), calm = () => (matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth");

  /* Boxes */
  const box = {}, notes = {}, F = (k, hint, at = {}, tag = "input") => {
    const [label, most, full] = TEXT[k], tel1 = PHONES.includes(k), i = el(tag, { ...(tag === "input" ? { type: tel1 ? "tel" : "text", enterkeyhint: "next" } : { rows: "2" }), dir: tel1 ? null : "auto", autocomplete: "off", spellcheck: "false", maxlength: String(most), "data-k": k, "aria-label": k.match(/\d$/) ? full : null, oninput: () => { d[k] = i.value; if (tel1) checkPhone(k, true); edited(true); }, onchange: () => tel1 && checkPhone(k), onfocus: () => show1(/^(n|[crp]\d)$/.test(k) ? "front" : "back"), onkeydown: (e) => { if (e.key !== "Enter" || e.isComposing || tag !== "input") return; e.preventDefault(); const v = [...plate.querySelectorAll("[data-k]")].filter((x) => x.offsetParent && !x.closest("details:not([open])")), n = v[v.indexOf(i) + 1]; (n || go).focus(); }, ...at }), f = field(label, i, hint); f.classList.add(tag === "input" ? "wide" : "ar"); box[k] = i; i.value = d[k];
    if (tel1) { notes[k] = el("p.sos-msg", { role: "status", hidden: true }); f.append(notes[k]); } return f;
  };
  /** While typing, only a number already too long is mentioned. A short one waits until the box is left. */
  function checkPhone(k, typing) { const t = phoneNote(d[k]); say(notes[k], typing && !/too long|letters/.test(t) ? "" : t); }
  const same = el("p.sos-msg", { role: "status", hidden: true }), sign = (g) => (g.endsWith("+") ? "positive" : "negative"), pick = choice("Blood group", [["?", "I do not know"], ...GROUPS.map((g) => [g, [el("b", {}, g.replace("-", "–")), el("small", {}, sign(g))]]), ["x", "Written another way"]], d.bg, (v) => { d.bg = v; face(); show1("back"); edited(); if (v === "x") box.bgx.focus(); }), bgNote = el("p.small", { role: "status" }); pick.box.classList.add("sos-bg");
  const bgx = F("bgx", "Printed exactly as you type it"), lang = choice("Words on the card", [["en", "English"], ["hi", "हिन्दी"], ["both", "Both"]], d.lang, (v) => { d.lang = v; edited(); }), copies = choice("How many cards", [[1, "1"], [2, "2"], [4, "4"]], d.copies, (v) => { d.copies = v; edited(); }), paper = paperPick(d.paper, (v) => { d.paper = v; edited(); }), month = el("input", { type: "checkbox", onchange: () => { d.month = month.checked; show1("back"); edited(); } });
  const call = (i, t, h) => el("fieldset.sos-call", {}, el("legend", {}, t), h && el("p.small", {}, h), F("c" + i), F("r" + i, "Such as son, daughter or neighbour"), F("p" + i));
  const more = el("details.plus", {}, el("summary", {}, "More: allergies, medicines, illness, doctor, address"), F("al", "If you leave this empty, the card says nothing about allergies.", {}, "textarea"), F("me", "Copy the names from the strip or the prescription.", {}, "textarea"), F("il", "Such as diabetes or a heart condition", {}, "textarea"), F("dr"), F("dp"), F("ad", "Think first: anyone who finds the card can read where you live.", {}, "textarea"), (() => { const f = field("Print the month it was written", month, "So people can tell how old the card is"); f.classList.add("ck"); return f; })());
  const s1 = el("section.step", {}, el("h2", {}, "1. Whom to call"), F("n", "The person who carries the card"), call(1, "Call first"), call(2, "Call next", "Leave empty if there is no second person. This page adds no emergency number by itself. If you want one on the card, type it here."), same);
  const s2 = el("section.step", {}, el("h2", {}, "2. Health facts"), el("b.ct-lab", {}, "Blood group", el("small", {}, "Choose only what a report says.")), pick.box, bgx, bgNote, more), s3 = el("section.step", {}, el("h2", {}, "3. On paper"), el("b.ct-lab", {}, "Words on the card", el("small", {}, "This changes the words we print, such as Allergies. What you type stays as it is.")), lang.box, el("b.ct-lab", {}, "How many cards", el("small", {}, "One to carry, one for a bag, one for home. All on one sheet.")), copies.box, el("b.ct-lab", {}, "Paper"), paper.box);

  /* My details. A name and a number of the first call go together, so a number never lands under another person. The address waits for a tick. */
  const groupOf = (t) => { const m = /^(ab|a|b|o)\s*(?:(\+|pos)|([-−–]|neg))(?:ve|itive|ative)?$/i.exec(clean(t)); return m ? m[1].toUpperCase() + (m[2] ? "+" : "-") : ""; }, whom = (k, other, its) => (p, alone) => (alone || (!clean(d.r1) && (!clean(d[other]) || clean(d[other]) === clean(valueOf(p, its)))) ? valueOf(p, k) : ""), at1 = (k, t, of, more) => ({ id: k, t, of, get: () => d[k], max: TEXT[k][1], ...more });
  const mo = offer({ lines: () => [at1("n", "Name", (p) => valueOf(p, "name")), { id: "bg", t: "Blood group", max: TEXT.bgx[1], of: (p) => { const t = valueOf(p, "blood"); return groupOf(t) || t; }, get: () => (d.bg === "x" ? d.bgx : d.bg), was: () => d.bg }, at1("c1", "Whom to call", whom("sosname", "p1", "sosphone")), at1("p1", "Phone number to call", whom("sosphone", "c1", "sosname"), { with: ["c1", "their number"] }), at1("ad", "Address", (p) => valueOf(p, "address"), { ask: "Also fill in my address. It will be printed on the card." })],
    at: (k) => (k !== "bg" ? box[k] : d.bg === "x" ? box.bgx : pick.box),
    put(o) { for (const k in o) if (k === "bg" && o.bg && !["?", "x", ...GROUPS].includes(o.bg)) { d.bg = "x"; d.bgx = o.bg; } else { if (k === "bg") d.bgx = ""; d[k] = o[k]; } said.hidden = true; face(true); edited(); },
    typed: () => [{ k: "name", v: d.n }, { k: "sosname", v: d.c1 }, { k: "sosphone", v: d.p1 }, { k: "blood", v: blood(d).t && (d.bg === "x" ? d.bgx : d.bg) }, { k: "address", t: "Address", v: d.ad }] });

  /* Keeping it, only when asked */
  const tick = el("input", { type: "checkbox", onchange: () => (tick.checked ? keepOn() : keepOff()) }), tickF = field("Remember on this device", tick, "For a new card later. It is health information, and anyone who uses this browser can open it."), keepNote = el("p.small", { role: "status" }), alert = el("div.mn-alert", { role: "alert", hidden: true }), said = el("p.mn-said", { role: "status", hidden: true }), clearB = kb("Clear the card", wipe); tickF.classList.add("ck");
  const s4 = el("section.step", {}, el("h2", {}, "4. Keep it for later"), tickF, keepNote, el("p.acts", {}, clearB), said), tell = (t, undo) => { said.replaceChildren(...[el("span", {}, t), undo && el("button.lnk", { type: "button", onclick: () => { said.hidden = true; undo(); } }, "Undo")].filter(Boolean)); said.hidden = false; };
  function keepSay() {
    tick.checked = on; tick.disabled = unread; clearB.hidden = !filled(); say(keepNote, unread ? "" : shut ? "This browser does not let this page keep anything." : on ? "Kept in this browser. Untick to remove it from here." : "Not kept. It is gone when you close this page.");
    alert.hidden = !unread; if (unread && !alert.firstChild) alert.replaceChildren(el("p", {}, "The card kept in this browser could not be read. It has not been changed, and nothing new is kept until you choose."), el("p.acts", {}, kb("Save what is there as a file", () => download(new Blob([raw], { type: "application/json" }), "emergency-card-unread.json")), kb("Remove it from this browser", () => { try { localStorage.removeItem(KEY); raw = base = null; unread = false; alert.replaceChildren(); } catch { shut = true; } keepSay(); tick.focus(); })));
  }
  /** Takes in what another tab did. false: nothing may be written now. */
  function sync() {
    let s; try { s = localStorage.getItem(KEY); } catch { shut = true; on = false; return false; } if (s === raw) return !unread; const was = raw; raw = s; if (s == null) { base = null; unread = false; alert.replaceChildren(); if (on && was != null) { on = false; if (filled()) tell("The kept card was removed in another tab. What you see is now only on this page."); return false; } return true; }
    const v = parse(s); if (!v) { unread = true; on = false; base = null; return false; } unread = false; alert.replaceChildren(); if (!on && filled()) { base = null; tell("Another tab keeps a card in this browser. This page has not changed it."); return false; }
    const b = base || EMPTY(), before = pack(d); for (const k of KEYS) if (d[k] === b[k]) d[k] = v[k]; base = v; on = true; if (pack(d) !== before) { face(true); edited(false, true); tell("The kept card was changed in another tab, so this page shows the change. Read the card again."); } return true;
  }
  function keep() { clearTimeout(timer); timer = 0; if (on && sync() && on) try { if (filled()) { const s = pack(d); localStorage.setItem(KEY, s); raw = s; base = { ...d }; } else { localStorage.removeItem(KEY); raw = base = null; } shut = false; } catch { shut = true; on = false; } keepSay(); }
  async function keepOn() {
    let s = null; try { s = localStorage.getItem(KEY); } catch { shut = true; return keepSay(); } if (s != null && s !== raw) { raw = s; base = null; } if (s != null) { const v = parse(s); if (!v) { unread = true; return keepSay(); } if (filled() && pack(v) !== pack(d) && !(await dialog("Replace the kept card?", el("p", {}, `This browser already keeps a card${clean(v.n) ? ` for ${clean(v.n)}` : ""}. Only one is kept. The card on this page would take its place.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return keepSay(); if (!filled()) { d = { ...v }; face(true); edited(false, true); } base = v; }
    on = true; said.hidden = true; keep();
  }
  function keepOff() { clearTimeout(timer); timer = 0; try { localStorage.removeItem(KEY); raw = base = null; on = false; tell("Removed from this browser. It is still on this page until you close it. A PDF you saved stays where it is."); } catch { shut = true; } keepSay(); }
  function wipe() { const was = { ...d }; d = { ...EMPTY(), lang: d.lang, copies: d.copies, paper: d.paper }; face(true); edited(); keep(); tell("The card was cleared.", () => { d = was; face(true); edited(); keep(); }); said.querySelector("button").focus({ preventScroll: true }); }
  addEventListener("pagehide", () => { if (timer) keep(); }); addEventListener("pageshow", (e) => { if (e.persisted) { sync(); keepSay(); } }); addEventListener("storage", (e) => { if (e.key !== KEY && e.key !== null) return; const wait = !!timer; clearTimeout(timer); timer = 0; sync(); keepSay(); if (wait && on) timer = setTimeout(keep, 400); });

  s1.firstChild.after(mo.box); s1.append(mo.after);

  /* The card on the screen */
  const cv = { front: el("canvas", { role: "img" }), back: el("canvas", { role: "img" }) }, figs = Object.entries(cv).map(([k, c]) => el("figure", { "data-s": k }, c, el("figcaption", {}, k === "front" ? "Front" : "Back"))), stage = el("div.ct-paper.sos-paper", {}, figs), turn = choice("Side of the card", [["front", "Front"], ["back", "Back"]], side, (v) => show1(v)), fit = el("div.sos-fit", { role: "status" }), info = el("p.small", {}, "85 x 54 mm when folded, the size of a bank card. The letters are as large as fit, and never smaller than 8 point (9 point in Hindi)."), odd = el("div"); turn.box.classList.add("sos-turn");
  const cardS = el("section.step.ct-side.sos-side", {}, el("h2", {}, "The card"), stage, turn.box, fit, odd, info, el("p.note", {}, "Anyone who finds this card can read it. Ask your doctor if you are not sure about a word."));
  function show1(v) { side = v; turn.set(v, true); figs.forEach((f) => f.classList.toggle("off", f.dataset.s !== v)); }
  const spoken = (k) => { const L = k === "front" ? [word(d, "head"), ...[1, 2].map((i) => [who(d, i), clean(d["p" + i])].filter(Boolean).join(", ")), clean(d.n)] : [blood(d).t && `Blood group ${d.bg === "x" ? clean(d.bgx) : d.bg.slice(0, -1) + " " + sign(d.bg)}`, ...["al", "me", "il", "dr", "dp", "ad"].map((x) => clean(d[x]) && `${TEXT[x][0]}: ${clean(d[x])}`)]; return `${k === "front" ? "Front" : "Back"} of the card. ${L.filter(Boolean).join(". ")}`; };
  function draw(c, items, w) { const q = (w / CW) * min(3, max(2, devicePixelRatio || 1)); c.width = round(CW * q); c.height = round(CH * q); c.style.width = w + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, {}, q); }
  const goto = (k) => { if (more.contains(box[k])) more.open = true; box[k].focus({ preventScroll: true }); box[k].scrollIntoView({ block: "center", behavior: calm() }); }, fullItems = () => write(B, "Too much text for this side", 12, (CW - long(B, "Too much text for this side") * 12) / 2, CH / 2, RED);
  const letters = async () => { if (d.lang !== "en" || HINDI.test(Object.keys(TEXT).map((k) => d[k]).join())) await needHindi().catch(() => {}); };
  async function show() {
    if (!ready) return; const me = ++seq; await letters(); if (me !== seq) return; const p = (P0 = layout(d, true)), w = min(stage.clientWidth - 24, 420); if (w > 40) for (const k in cv) { draw(cv[k], (k === "front" ? p.f : p.b).items || fullItems(), w); cv[k].setAttribute("aria-label", spoken(k)); }
    const sig = JSON.stringify(p.full); if (fit.dataset.s !== sig) { fit.dataset.s = sig; fit.replaceChildren(...p.full.map((q) => el("div.note", {}, el("p.bad", {}, q.t), el("p.small", {}, "The letters are already the smallest this page prints. Shorten:"), el("p.acts", {}, q.keys.map((k) => kb(TEXT[k][2], () => goto(k))))))); }
    const no = Object.keys(TEXT).filter((k) => lacks(d[k]).length); odd.replaceChildren(...(no.length ? [el("div.note", {}, el("p", {}, `This device has no letters for some words in “${TEXT[no[0]][2]}”, so empty boxes would be printed. Try another phone or computer.`))] : []));
  }
  let w0 = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making it */
  const go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }, "Make the card"), plate = el("div.plate.work.ct-work.sos-work", {}, alert, el("div.ct-two", {}, cardS, el("div.ct-a", {}, s1, s2, s3, s4)), el("section.step.run", {}, el("p.acts", {}, go), m.box)); root.append(plate, res);
  /** all: the boxes too, when something other than typing changed them. */
  function face(all) { if (all) { for (const k in box) if (box[k].value !== d[k]) box[k].value = d[k]; for (const k of PHONES) checkPhone(k); pick.set(d.bg, true); lang.set(d.lang, true); copies.set(d.copies, true); paper.set(d.paper, true); month.checked = d.month; if (["al", "me", "il", "dr", "dp", "ad"].some((k) => clean(d[k]))) more.open = true; } bgx.hidden = d.bg !== "x"; }
  function edited(typed, quiet) {
    if (typed) said.hidden = true; if (!res.hidden) { res.hidden = true; res.replaceChildren(); } if (!m.box.hidden && !working) m.done(); busy(filled()); clearB.hidden = !filled(); const t = blood(d).t; mo.draw(); say(bgNote, t ? "" : d.bg === "x" ? "Until you type it, no blood group is printed." : d.bg === "?" ? "The card will have no blood group line." : "Until you choose, no blood group is printed.");
    const a = clean(d.p1).replace(/\D/g, ""); say(same, a && a === clean(d.p2).replace(/\D/g, "") ? "Both numbers are the same. Check them." : ""); if (!quiet && on) { clearTimeout(timer); timer = setTimeout(keep, 400); } clearTimeout(raf); raf = setTimeout(show, typed ? 120 : 0);
  }
  async function run() {
    if (working || !ready) return; const need = !clean(d.p1) && !clean(d.p2) ? "p1" : ["p1", "p2"].find((k) => clean(d[k]) && !/\p{Nd}/u.test(d[k])); if (need) { m.fail(new UserError(need === "p1" && !clean(d.p1) ? "Type a phone number to call first." : `“${TEXT[need][2]}” has no number in it.`), false); return goto(need); }
    working = true; plate.inert = true; m.set(0.3, "Making the card…"); await new Promise((q) => setTimeout(q, 30)); let r, err; try { await letters(); const p = layout(d); if (p.full.length) throw Object.assign(new UserError(`${p.full.map((q) => q.t).join(" ")} Shorten: ${p.full.flatMap((q) => q.keys.map((k) => TEXT[k][2])).join("; ")}.`), { at: p.full[0].keys[0] }); r = await make(d); m.done(); } catch (e) { err = e; } working = false; plate.inert = false; if (err) { m.fail(err, false); return err.at ? goto(err.at) : go.focus(); }
    const pics = [r.p.f, r.p.b].map((q, i) => { const c = el("canvas", { role: "img", "aria-label": spoken(i ? "back" : "front") }); draw(c, q.items, 340); return c; }), looks = PHONES.filter((k) => phoneNote(d[k])).map((k) => el("li", {}, el("b", {}, `${TEXT[k][2]}: ${clean(d[k])}`), " ", phoneNote(d[k])));
    results(res, [out(`${safe(clean(d.n) ? `Emergency card ${clean(d.n)}` : "Emergency card", "card")}.pdf`, r.b)], { note: `${plural(d.copies, "card")} on one ${PAPERS[d.paper][0]} sheet, printed on one side.`, html: el("div.sos-read", {}, el("h3", {}, "Read the card once before you print it"), el("p", {}, "Check every digit of the phone numbers, the blood group and the names of medicines. This page cannot know if they are right."), el("div.sos-pics", {}, pics), looks.length > 0 && el("ul.sos-looks", {}, looks), !blood(d).t && el("p.note", {}, "This card has no blood group on it."), el("p.note", {}, el("b", {}, `Print on ${PAPERS[d.paper][0]} at 100% or actual size.`), " Measure the 5 cm line with a ruler. Cut, then fold the back behind the front. Anyone who finds this card can read it.")) });
    const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() });
  }
  face(true); show1("front"); edited(false, true); keepSay(); (async () => { await start(); ready = true; go.disabled = false; await show(); root.dataset.sos = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  return { take() { m.fail(new UserError("This page does not open files. Type what the card should say."), false); } };
}
/** For checks. */
export { layout, phoneNote, fits };
export default { "emergency-card": { mount } };
