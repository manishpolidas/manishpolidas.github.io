// Cover letter from the saved resume: name, contact and up to three of the person's own points, in plain sentences, on one page. A second view of the resume builder, at /resume-builder/#letter.
// Job, company and why are gaps in the letter, written [Job], [Company] and [Why this job]. Nothing is made while one is empty. The page is laid out by form letters (letters.js) and drawn by cert.js. The resume is only read, never written.
import { el, out, paperHere, UserError } from "./core.js";
import { dayWay } from "./langs.js";
import { fields, meter, results, busy, dialog } from "./ui.js";
import { button, choice } from "./kit.js";
import { A4, FONT, HINDI, clean, start, needHindi, wide, lacks, paint, makePdf, safe } from "./cert.js";
import { layout, EMPTY, TOKEN, tokensIn } from "./letters.js";
import { KEY as CV, SAMPLES } from "./resume.js";
import { valueOf } from "./details.js";
import { offer, fromContact } from "./details-offer.js";

const KEY = "pb-cover", [W, H] = paperHere() === "letter" ? [612, 792] : A4, MOST = 3, WHY = "why this job", ME = "your name", { min, max, round, abs, ceil } = Math;
const GAPS = { job: "Job", company: "Company", [WHY]: "Why this job", [ME]: "Your name" }, key = (s) => clean(s).toLowerCase(), has = (s) => /[\p{L}\p{N}]/u.test(s || "") && !EMPTY.test(clean(s));
const WORDS = {
  en: { to: "The Hiring Manager\n[Company]", subject: "Application for [Job]", close: "Yours faithfully,", hello: "Dear Sir or Madam,", points: "Some points from my resume:", own: "Some points about me:", why: "I would like this job because [Why this job].", body: ["I am applying for the job of [Job] at [Company].", "", "My resume is with this letter. I would be glad to meet you or speak on the phone.\n\nThank you for your time."] },
  hi: { to: "सेवा में,\nभर्ती प्रबंधक\n[Company]", subject: "[Job] पद के लिए आवेदन", close: "सादर,", hello: "महोदय/महोदया,", points: "मेरे रिज़्यूमे से कुछ बातें:", own: "मेरे बारे में कुछ बातें:", why: "इस नौकरी में मेरी रुचि का कारण: [Why this job]।", body: ["कृपया [Company] में [Job] पद के लिए मेरा आवेदन स्वीकार करें।", "", "मेरा रिज़्यूमे इस पत्र के साथ है। आपसे मिलकर या फ़ोन पर बात करके मुझे खुशी होगी।\n\nधन्यवाद।"] },
};
const bodyOf = (l) => { const w = WORDS[l]; return [w.hello, w.body[0], w.why, w.body[2]].join("\n\n"); }, today = (l) => new Date().toLocaleDateString(l === "hi" ? "hi-IN" : dayWay, { day: "numeric", month: "long", year: "numeric" });

/* ---------- The resume, read only ---------- */
const str = (s) => (typeof s === "string" ? s : ""), rows = (s) => str(s).split("\n").map((x) => clean(x).replace(/^[•●▪*–-]\s+/, "")).filter(has), arr = (v) => (Array.isArray(v) ? v.filter((x) => x && typeof x === "object") : []);
/** -> {name, contact, groups: [[heading, points]], example}. Null when nothing is saved. What still stands from the made-up example is left out. */
export function readResume() {
  let v; try { v = JSON.parse(localStorage.getItem(CV)); } catch { return null; } if (!v || typeof v !== "object") return null;
  const KS = ["jobs", "proj", "edu"], made = new Set(SAMPLES.flatMap((s) => KS.flatMap((k) => s[k].flatMap((x) => [...rows(x.p), headOf(x)])).concat(rows(s.skills), rows(s.extra)))), mine = SAMPLES.every((s) => clean(str(v.contact)) !== clean(s.contact)), mineName = mine || SAMPLES.every((s) => clean(str(v.name)) !== s.name);
  const own = (l) => l.filter((x) => !made.has(x)), groups = KS.flatMap((k) => arr(v[k]).map((x) => { const h = headOf(x), p = rows(x.p), d = clean(str(x.d)); return [h, own([...new Set(p.length && k !== "edu" ? p : [h, ...p])]).map((t) => (t === h && k === "edu" && d ? `${h}, ${d}` : t))]; }));
  groups.push(["Certificates and awards", own(rows(v.extra))], ["Skills", own(rows(v.skills))]); const seen = new Set(), g = groups.map(([h, p]) => [h || "Other", p.filter((x) => has(x) && !seen.has(x) && seen.add(x))]).filter(([, p]) => p.length);
  const r = { name: mineName ? clean(str(v.name)) : "", contact: mine ? str(v.contact).split("|").map(clean).filter(has).join(" | ") : "", groups: g, all: JSON.stringify(v) }; if (!r.name && !r.contact && !g.length) return !mine ? { example: true } : null; return r;
}
const headOf = (x) => [str(x.a), str(x.b)].map(clean).filter(Boolean).join(", ");

/* ---------- Is an old company's name still in the text? ---------- */
const FORM = /[\s,.]+(?:pvt|private|ltd|limited|llp|inc|corp|corporation|co|company|\(india\)|प्रा|प्राइवेट|लिमिटेड|कंपनी)\.?$/i, core = (n) => { n = clean(n); for (let q; (q = n.replace(FORM, "").replace(/[\s,.]+$/, "")) !== n && has(q); ) n = q; return n; };
/** Names of companies that are ordinary words too. They count only where a company would stand, as in "at Target". */
const PLAIN = new Set("access action active advance agile alpha amazon ambition analyst apple asian aspire balance bajaj bank best bharat blue bridge bright building business canvas capital career care centre challenge circle city class cloud college connect core creative data delta design digital discovery dream eagle east education elite energy engine excel excellence express finance first flash focus force foundation future general global gold good google great green group growth health home hope ideal impact indeed india indian insight inspire junction king knowledge learning life light link linkedin lotus magic manager market master matrix meta metro microsoft mind mission modern momentum motion national nature network new next north notion office one open optimum oracle orange paper partner path people perfect phoenix pioneer planet platform plus power premier prime professional progress project quality quest quick rapid reliance reliable retail rise royal safe sales school science service services shell signal silver simple slack smart solution solutions source south spark square standard star start strategy strength success summit sun support swift synergy target team tech technology thrive titan together top total trade training trust union unique unity universal urban value vision visa vital voice wave west win wonder word work works world young zoom".split(" "));
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/\s+/g, "\\s+"), whole = (n) => new RegExp(`(?<![\\p{L}\\p{M}\\p{N}])${esc(n)}(?![\\p{L}\\p{M}\\p{N}])`, "giu");
/** Places [from, to] in t where the company n is named. now: the company of this letter. common: words used in lower case elsewhere. */
export function named(t, n, now = "", common = new Set()) {
  const c = core(n), one = !/[\s&-]/.test(c), cased = c.toLowerCase() !== c.toUpperCase(); if (!has(c) || c.length < 2 || (one && !cased)) return []; const cur = has(now) ? [...t.matchAll(whole(core(now)))].map((m) => [m.index, m.index + m[0].length]) : [], full = whole(clean(n)), v = [];
  if (core(now).toLowerCase() === c.toLowerCase()) return [];
  for (const m of t.matchAll(whole(c))) {
    const a = m.index, s = m[0], b = a + s.length; if (cur.some(([x, y]) => x <= a && y >= b)) continue;
    if (cased && !(s === clean(n) && !one) && !s.split(/[\s&-]+/).every((w) => w.length < 4 && !one ? true : /^[\p{Lu}\p{N}]/u.test(w))) continue;
    if (one && (PLAIN.has(c.toLowerCase()) || common.has(c.toLowerCase())) && !/(?:^|\s)(?:at|join|joining|about)\s+$/i.test(t.slice(0, a))) continue;
    full.lastIndex = a; const f = full.exec(t); v.push([a, f?.index === a ? a + f[0].length : b]);
  }
  return v;
}

/* ---------- Points inside the text of the letter ---------- */
const DOT = /^\s*•\s*/, wordsOf = (s) => new Set(key(s).match(/[\p{L}\p{M}\p{N}]+/gu) || []), alike = (a, b) => { const x = wordsOf(a), y = wordsOf(b); let n = 0; for (const w of x) if (y.has(w)) n++; return n / max(x.size, y.size, 1); };
/** point -> its line in the text. A point the person has changed a little by hand is still that point. */
function linesOf(body, pts) {
  const ls = body.split("\n").map((l, i) => [i, l]).filter(([, l]) => DOT.test(l)).map(([i, l]) => [i, clean(l.replace(DOT, ""))]), m = new Map(), used = new Set(); for (const p of pts) { const l = ls.find(([i, t]) => t === p && !used.has(i)); if (l) { m.set(p, l[0]); used.add(l[0]); } }
  for (const [i, t] of ls) { if (used.has(i)) continue; const p = pts.filter((q) => !m.has(q)).map((q) => [alike(q, t), q]).sort((a, b) => b[0] - a[0])[0]; if (p && p[0] >= 0.6) { m.set(p[1], i); used.add(i); } } return { at: m, n: ls.length };
}
const INTROS = Object.values(WORDS).flatMap((w) => [w.points, w.own]);
function putPoint(body, p, lang, own) {
  const l = body.split("\n"), last = l.findLastIndex((x) => DOT.test(x)); if (last >= 0) { l.splice(last + 1, 0, "• " + p); return l.join("\n"); }
  const rest = WORDS[lang].body[2].split("\n")[0]; let i = l.findIndex((x) => tokensIn(x).includes(WHY)); if (i < 0) i = l.indexOf(rest); const add = [WORDS[lang][own ? "own" : "points"], "• " + p]; if (i < 0) return body.trimEnd() + "\n\n" + add.join("\n"); l.splice(i, 0, ...add, ""); return l.join("\n");
}
function dropLine(body, i) { const l = body.split("\n"); l.splice(i, 1); if (!l.some((x) => DOT.test(x)) && INTROS.includes(clean(l[i - 1]))) { l.splice(i - 1, 1); if (!clean(l[i - 1])) l.splice(i - 1, 1); } return l.join("\n"); }

/* ---------- The draft ---------- */
const TEXT = ["job", "company", "why", "body", "to", "subject", "close"];
function kept() {
  const d = { job: "", company: "", why: "", body: "", to: "", subject: "", close: "", lang: "en", own: [], old: [], face: "serif", top: "left", alone: false }; let v; try { v = JSON.parse(localStorage.getItem(KEY)); } catch { /* damaged, or storage is blocked */ }
  if (v && typeof v === "object") { if (WORDS[v.lang]) d.lang = v.lang; for (const k of [...TEXT, "name", "contact", "date"]) if (typeof v[k] === "string") d[k] = v[k]; for (const k of ["own", "old"]) if (Array.isArray(v[k])) d[k] = v[k].filter((x) => typeof x === "string"); if (v.face === "sans") d.face = "sans"; if (["center", "right"].includes(v.top)) d.top = v.top; d.alone = v.alone === true; d.was = true; }
  if (!d.was) { const w = WORDS[d.lang]; Object.assign(d, { body: bodyOf(d.lang), to: w.to, subject: w.subject, close: w.close }); } return d;
}
/** Ends the sentence "I would like this job because ..." well: no second "because", no second full stop. */
const LOW = /^(The|It|It’s|It's|My|Your|You|We|This|That|There|They|Of|In|As|A|An|To|Because)(?=\s)/, because = (s, en) => { s = clean(s).replace(/[\s.।]+$/, ""); return en ? s.replace(/^because\s+(?:of\s+)?/i, (m) => (/of/i.test(m) ? "of " : "")).replace(LOW, (w) => w.toLowerCase()) : s; };

export default function mount(root) {
  const cv = readResume(), real = !!cv && !cv.example, d = kept(), page = el("div"); root.append(page); let api = {};
  const open = () => { page.replaceChildren(); api = letter(page, real ? cv : { name: "", contact: "", groups: [] }, d, real); };
  if (real || d.was) open(); else {
    const again = () => { d.alone = true; open(); page.querySelector("input")?.focus(); };
    page.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "No resume is saved in this browser."), el("p", {}, cv?.example ? "Only the made-up example is here. Put your own details in it, and your name, contact and best points come into the letter by themselves." : "With a resume here, your name, contact and best points come into the letter by themselves."), el("p.acts", {}, el("a.btn", { href: "#resume" }, "Start a resume"), button("Write without one", again, ".ghost")))));
  }
  return { keep: () => api.keep?.() };
}

function letter(root, cv, d, real) {
  const kb = (t, fn, at) => button(t, fn, ".ghost.small", at), m = meter(), res = el("div.plate.out", { hidden: true }), said = [0, 1, 2].map(() => el("p.fl-said", { role: "status", hidden: true })), hush = () => said.forEach((n) => (n.hidden = true));
  const tell = (n, t, undo) => { hush(); n.replaceChildren(t + " ", el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo")); n.hidden = false; };
  let ready = false, working = false, quiet = false, dirty = false, gone = false, timer = 0, raf, zones = [], view = 1, okBrackets = "", all = false, before = "", w0 = 0;
  const nameOf = () => clean(d.name ?? cv.name), contactOf = () => d.contact ?? cv.contact, dateOf = () => d.date ?? today(d.lang), snap = () => structuredClone(d), back = (s, n) => () => { for (const k of ["name", "contact", "date"]) delete d[k]; Object.assign(d, s); fill(); changed(); n?.focus(); };

  /* 1. The job */
  const F = (id, label, hint, o = {}) => ({ id, label, hint, type: "text", ...o }), on = (v, k) => { if (quiet) return; const x = v[k]; if (k === "name" || k === "contact") { if (clean(x) === clean(cv[k])) delete d[k]; else d[k] = x; } else if (k === "date") { if (x === today(d.lang)) delete d.date; else d.date = x; } else d[k] = x; hush(); changed(); };
  const f1 = fields([F("job", "Job", "As the company writes it"), F("company", "Company"), F("why", "Why this job", "Ends the sentence “I would like this job because”", { type: "area", rows: 2 })], on), f0 = fields([F("name", "Your name"), F("contact", "Contact", "Phone, email and city. Separate with |")], on), inputs = {}, grab = (f, ks) => f.box.querySelectorAll("input,textarea,select").forEach((i, n) => (inputs[ks[n]] = i)); grab(f1, ["job", "company", "why"]); grab(f0, ["name", "contact"]);
  inputs.name.dir = "auto"; const mo = offer({ lines: () => [{ id: "name", t: "Your name", get: nameOf, of: (p) => valueOf(p, "name") }, { id: "contact", t: "Contact", get: contactOf, of: (p) => ["phone", "email", "city"].map((k) => valueOf(p, k)).filter(Boolean).join(" | ") }], put(o) { for (const k in o) if (clean(o[k]) === clean(cv[k])) delete d[k]; else d[k] = o[k]; fill(); changed(); }, at: (id) => inputs[id], typed: () => [{ k: "name", v: nameOf() }, ...fromContact(contactOf())] }), mineF = [mo.box, f0.box];
  const first = !has(cv.name) || !has(cv.contact), stale0 = el("div.cl-stale", { role: "status" }), again = kb("Same letter, new company", next);
  inputs.company.addEventListener("focus", () => (before = d.company)); inputs.company.addEventListener("change", () => { const was = before; before = d.company; if (has(was) && key(was) !== key(d.company)) { remember(was); changed(); } });
  const s1 = el("section.step", {}, el("h2", {}, "1. The job"), said[0], ...(first ? [...mineF, mo.after] : []), f1.box, stale0, el("p.acts", {}, again));

  /* 2. Points */
  const list = el("div.cl-pts"), full = el("p.small", { role: "status" }), ownIn = el("input", { type: "text", id: "cl-own", autocomplete: "off", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); addOwn(); } } }), ownB = kb("Add it", addOwn);
  const s2 = el("section.step", {}, el("h2", {}, real ? "2. Points from your resume" : "2. Points about you"), el("p.small", {}, real ? (cv.groups.length ? "Tick up to three. They go in just as you wrote them." : "Your resume has no points of your own yet. Add them there, or write one here.") : "Up to three things you have done. They go in just as you write them."), list, full, el("div.cl-own", {}, el("label", { for: "cl-own" }, real && cv.groups.length ? "Another point, in your words" : "A point in your words"), el("div", {}, ownIn, ownB)), said[1]);

  /* The letter on paper */
  const near = (e) => { const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / view, y = (e.clientY - r.top) / view; return zones.find((z) => x > z.x - 6 && x < z.x + z.w + 6 && y > z.y - 6 && y < z.y + z.h + 6); };
  const c = el("canvas", { role: "img", onclick: (e) => { const z = near(e); if (z) goTo(z.k); }, onmousemove: (e) => (c.style.cursor = near(e) ? "text" : "") }), stage = el("div.ct-paper.cl-paper", {}, c), tip = el("p.small", { role: "status" }), side = el("section.step.ct-side", {}, el("h2", {}, "Your letter"), stage, tip);

  /* 3. The words */
  const body = (inputs.body = el("textarea", { id: "cl-body", rows: "12", oninput: () => { d.body = body.value; hush(); changed(); } })), backing = el("div.fl-back", { "aria-hidden": "true" }), lost = el("div"), lang = choice("Language of the letter", [["en", "English"], ["hi", "हिन्दी"]], d.lang, speak);
  body.addEventListener("beforeinput", (e) => { if (e.inputType !== "deleteContentBackward") return; const a = body.selectionStart, p = a === body.selectionEnd && /\[[^[\]\n]{1,40}\]$/.exec(body.value.slice(0, a)); if (!p || !GAPS[key(p[0].slice(1, -1))]) return; e.preventDefault(); body.setRangeText("", p.index, a, "end"); body.dispatchEvent(new Event("input")); });
  const f3 = fields([F("to", "Written to", "Add the address if you know it", { type: "area", rows: 3 }), F("date", "Date"), F("subject", "Subject"), F("close", "Closing words"), { id: "face", label: "Letters", type: "select", options: [["serif", "Formal"], ["sans", "Plain"]] }, { id: "top", label: "Your name and contact", type: "select", options: [["left", "On the left"], ["center", "In the middle"], ["right", "On the right"]] }], on); grab(f3, ["to", "date", "subject", "close", "face", "top"]);
  const more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), !first && mineF, f3.box), moreSave = !first && mo.after, keepNote = el("p.small", {}, "This letter stays in this browser until you clear it.");
  const s3 = el("section.step.ct-words", {}, el("h2", {}, "3. Finish the words"), el("p.small", {}, "Change anything you like. The marked words fill themselves in from the job above."), el("p.cl-lang", {}, "Language of the letter"), lang.box, el("label.ct-lab", { for: "cl-body" }, "The letter"), el("div.fl-ed", {}, backing, body), said[2], lost, more, moreSave, el("div.ct-keep", {}, keepNote, kb("Clear this letter", wipe)));
  const warn = el("p.small.ct-unused", { hidden: true, role: "status" }), go = el("button.btn", { type: "button", disabled: true, onclick: run }), plate = el("div.plate.work.ct-work.cl-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), side, s3), el("section.step.run", {}, warn, el("p.acts", {}, go), m.box)); root.append(plate, res); busy(true);

  function fill() { quiet = true; for (const k of ["job", "company", "why"]) f1.set(k, d[k]); f0.set("name", d.name ?? cv.name); f0.set("contact", contactOf()); f3.set("date", dateOf()); for (const k of ["to", "subject", "close", "face", "top"]) f3.set(k, d[k]); lang.set(d.lang, true); body.value = d.body; quiet = false; }
  function keep() { clearTimeout(timer); timer = 0; if (!dirty || gone) return; const v = Object.fromEntries(Object.entries(d).filter(([k]) => k !== "was")); try { localStorage.setItem(KEY, JSON.stringify(v)); dirty = false; } catch { keepNote.textContent = "This browser does not keep your work. Finish before you close the page."; } }
  async function wipe() { if (!(await dialog("Clear this letter?", el("p", {}, "The letter is removed from this browser. Your resume and the files you saved stay."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; gone = true; clearTimeout(timer); try { localStorage.removeItem(KEY); } catch { /* blocked */ } busy(false); location.reload(); }

  /* Points */
  const points = () => [...cv.groups.flatMap(([, p]) => p), ...d.own];
  function drawPoints() {
    const { at, n } = linesOf(d.body, points()), had = document.activeElement?.closest?.(".cl-pt")?.dataset.p, gs = [...cv.groups, ...(d.own.length ? [["Your own words", d.own]] : [])], total = points().length, few = 8, v = []; let i = 0;
    for (const [h, ps] of gs) { const show = ps.filter((p) => i++ < few || all || at.has(p) || h === "Your own words"); if (show.length) v.push(el("div", { role: "group", "aria-label": h }, el("b", {}, h), show.map((p) => { const on = at.has(p); return el("label.cl-pt", { "data-p": p }, el("input", { type: "checkbox", checked: on, disabled: !on && n >= MOST, onchange: () => tick(p, !on) }), el("span", {}, p)); }))); }
    if (!all && total > few + 2) v.push(kb(`Show all ${total} points`, () => { all = true; drawPoints(); list.querySelector("input:not(:disabled)")?.focus(); })); else all = true;
    list.replaceChildren(...v); full.textContent = n > MOST ? `${n} points are in the letter. Three are easier to read.` : n === MOST ? "That is three, enough for one page. Untick one to choose another." : ""; full.hidden = !full.textContent; if (had) [...list.querySelectorAll(".cl-pt")].find((x) => x.dataset.p === had)?.firstChild.focus({ preventScroll: true }); ownIn.disabled = ownB.disabled = n >= MOST;
  }
  function tick(p, on) {
    hush(); const s = snap(); if (on) d.body = putPoint(d.body, p, d.lang, !real); else { const i = linesOf(d.body, points()).at.get(p); if (i != null) { const was = clean(d.body.split("\n")[i].replace(DOT, "")); d.body = dropLine(d.body, i); if (was !== p) tell(said[1], "The line you changed is out of the letter.", back(s)); } } body.value = d.body; changed();
  }
  function addOwn() { const p = clean(ownIn.value).replace(DOT, ""); if (!has(p)) return ownIn.focus(); if (!points().includes(p)) d.own.push(p); ownIn.value = ""; if (!linesOf(d.body, points()).at.has(p)) tick(p, true); else changed(); (ownIn.disabled ? list.querySelector("input:checked") : ownIn).focus(); }
  function speak(l) {
    const s = snap(), a = WORDS[d.lang], b = WORDS[l]; if (l === d.lang) return; const dots = d.body.split("\n").filter((x) => DOT.test(x)); for (const k of ["to", "subject", "close"]) if (d[k].trim() === a[k]) d[k] = b[k]; d.lang = l; d.body = bodyOf(l); for (const x of dots) d.body = putPoint(d.body, clean(x.replace(DOT, "")), l, !real);
    fill(); changed(); tell(said[2], l === "hi" ? "The letter is in Hindi now. Your points stay as you wrote them." : "The letter is in English now. Your points stay as you wrote them.", back(s, body));
  }

  /* One letter for each company */
  const texts = () => { const own = new Set(linesOf(d.body, points()).at.values()); return { to: d.to, subject: d.subject, close: d.close, why: d.why, job: d.job, body: d.body.split("\n").map((l, i) => (own.has(i) ? l.replace(/\S/g, "\u0001") : l)).join("\n") }; }; // points from the resume may well name a company
  const common = () => new Set((JSON.stringify([cv.all, d.body, d.why]).match(/(?<![\p{L}\p{M}])\p{Ll}[\p{L}\p{M}]*/gu) || []));
  const find = (n) => { const w = common(); return Object.entries(texts()).map(([k, t]) => [k, named(t, n, d.company, w)]).filter(([, v]) => v.length); }, stale = () => d.old.map((n) => [n, find(n)]).find(([, v]) => v.length);
  function remember(n) { n = clean(n); d.old = [...d.old.filter((x) => key(x) !== key(n)), ...(find(n).length ? [n] : [])].slice(-6); }
  function swap([n, hits]) { const s = snap(); let c = 0; for (const [k, v] of hits) { const put = k === "why" || k === "job" ? clean(d.company) : "[Company]"; if (!put) continue; for (const [a, b] of [...v].reverse()) { d[k] = d[k].slice(0, a) + put + d[k].slice(b); c++; } } d.old = d.old.filter((x) => x !== n); fill(); changed(); tell(said[0], `Changed in ${c === 1 ? "1 place" : c + " places"}.`, back(s, inputs.company)); }
  const right = (n) => { d.old = d.old.filter((x) => x !== n); changed(); };
  /** Keeps the letter and empties what belongs to one company: job, name, why, and an address or person's name written by hand. */
  function next() {
    const s = snap(), w = WORDS[d.lang], was = d.company; d.job = d.company = d.why = ""; const l = d.to.split("\n"), i = l.findIndex((x) => tokensIn(x).includes("company")); let too = "";
    if (d.to.trim() !== w.to) { const t = i < 0 || /(^|\s)(mr|mrs|ms|miss|dr|prof|shri|smt|श्री|श्रीमती|डॉ)\b\.?/iu.test(l.slice(0, i).join(" ")) ? w.to : l.slice(0, i + 1).join("\n"); if (t !== d.to.trim()) { d.to = t; too = "The old address is out too."; } }
    const b = d.body.split("\n"), h = b.findIndex((x) => clean(x)); if (h >= 0 && /^(dear\b|प्रिय|आदरणीय|महोदय|hello\b|hi\b|respected\b)/i.test(clean(b[h])) && clean(b[h]).length < 80 && !/^(dear|respected) (sir|madam|hiring|team|recruit|hr\b|all)/i.test(clean(b[h])) && clean(b[h]) !== w.hello) { too = (too ? "The old address is out, and " : "") + `“${clean(b[h])}” is “${w.hello}” again.`; b[h] = w.hello; d.body = b.join("\n"); }
    if (has(was)) remember(was); fill(); res.hidden = true; changed(); tell(said[0], `Job, company and why are empty. ${too}`.trim(), back(s, inputs.job)); s1.scrollIntoView({ block: "start" }); inputs.job.focus({ preventScroll: true });
  }

  /* What is still open */
  const IN = { job: "job", company: "company", [WHY]: "why", [ME]: "name" }, value = (k) => (k === ME ? nameOf() : k === WHY ? because(d.why, d.lang === "en") : clean(d[k])), used = () => new Set([ME, ...["to", "subject", "body", "close"].flatMap((k) => tokensIn(d[k]))]), gaps = () => { const u = used(); return [...(first ? [ME] : []), "job", "company", WHY, ...(first ? [] : [ME])].filter((k) => u.has(k) && !has(value(k))); };
  const goTo = (k) => { const i = inputs[IN[k]]; if (more.contains(i)) more.open = true; i.scrollIntoView({ block: "center" }); i.focus({ preventScroll: true }); };
  /** Square brackets that are not one of ours: a blank left from somewhere else, or half of one of ours. */
  const brackets = () => ["body", "to", "subject"].flatMap((k) => d[k].split("\n").filter((l) => !DOT.test(l)).flatMap((l) => (l.replace(TOKEN, (x, n) => (GAPS[key(n)] ? "" : x)).match(/\[[^[\]]*\]?|[^\s[\]]*\]/g) || []).map((t) => [k, t])));
  function plan(show) {
    const z = 12, w = W - 136, f = FONT[d.face === "sans" ? "helv" : "times"], lines = []; for (const p of contactOf().split("|").map(clean).filter(has)) { const j = lines.length ? lines.at(-1) + "  |  " + p : p; if (lines.length && wide(f, j) * z <= w) lines[lines.length - 1] = j; else lines.push(p); }
    const t = { from: ["[Your name]", ...lines].join("\n"), date: dateOf(), to: d.to, subject: d.subject, body: d.body, close: d.close, sname: "[Your name]", spost: "" }, v = Object.fromEntries(Object.keys(GAPS).map((k) => [k, has(value(k)) ? value(k) : ""])), q = { t, look: { face: d.face, size: z, top: d.top, sign: "left", room: 0 }, pics: {}, skip: [], hang: true, blank: GAPS, lit: Object.values(t).flatMap(tokensIn).filter((k) => !GAPS[k]) }, p = { name: nameOf() || "Letter", nameKey: "", v }; let r;
    for (const s of [12, 11.5, 11, 10.5, 10]) { q.look.size = s; r = layout(q, p, show); if (r.pages.length === 1) break; } if (r.pages.length > 1) { q.look.size = 11; r = layout(q, p, show); } return { ...r, d: q, p };
  }
  function changed() { dirty = true; if (!timer) timer = setTimeout(keep, 500); touch(); }
  function touch() { if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working) m.done(); drawPoints(); ink(); notes(); cancelAnimationFrame(raf); raf = requestAnimationFrame(async () => { if (ready && HINDI.test(JSON.stringify([d, nameOf(), contactOf()]))) await needHindi(false).catch(() => {}); show(); }); }
  function ink() { backing.replaceChildren(...body.value.split(/(\[[^[\]\n]{1,200}\])/).map((t, i) => (i % 2 && GAPS[key(t.slice(1, -1))] ? el("mark", {}, t) : t)), "\n"); body.style.height = "auto"; body.style.height = body.scrollHeight + 4 + "px"; }
  let sig = ""; function notes() {
    mo.draw();
    const st = stale(), u = used(), off = ["job", "company", WHY].filter((k) => has(d[k === WHY ? "why" : k]) && !u.has(k)), g = gaps(), now = JSON.stringify([st, off]); again.hidden = !["job", "company", "why"].some((k) => has(d[k])); go.textContent = g.length ? `Fill ${g.length} gap${g.length > 1 ? "s" : ""}` : "Make the letter"; go.disabled = working || !ready;
    if (now === sig) return; sig = now; stale0.replaceChildren(...(st ? [el("div.note", {}, el("p", {}, `This still says ${core(st[0])}. Change it?`), el("p.acts", {}, kb("Change it", () => { swap(stale() || st); inputs.company.focus(); }), kb("It is right", () => { right(st[0]); inputs.company.focus(); })))] : []));
    lost.replaceChildren(...(off.length ? [el("div.note", {}, el("p", {}, `${off.map((k) => GAPS[k]).join(" and ")} ${off.length > 1 ? "are" : "is"} not in the letter now, so what you typed there is not printed.`), off.includes(WHY) && el("p.acts", {}, kb("Put the sentence back", () => { const l = d.body.split("\n"), i = l.indexOf(WORDS[d.lang].body[2].split("\n")[0]); if (i < 0) l.push("", WORDS[d.lang].why); else l.splice(i, 0, WORDS[d.lang].why, ""); d.body = body.value = l.join("\n"); changed(); body.focus(); })))] : []));
  }
  function show() {
    if (!ready || !root.isConnected) return; const r = plan(true), n = r.pages.length, w = min(stage.clientWidth - 24, 620); if (!(w > 0)) return; view = w / W; const k = min(3, max(1.5, devicePixelRatio || 1)) * view, gapH = 26; c.width = round(W * k); c.height = round((H * n + gapH * (n - 1)) * k); c.style.width = w + "px"; const g = c.getContext("2d"); zones = [];
    r.pages.forEach((items, i) => { const o = document.createElement("canvas"); o.width = round(W * k); o.height = round(H * k); const q = o.getContext("2d"); q.fillStyle = "#fff"; q.fillRect(0, 0, o.width, o.height); paint(q, items, r.d, k); const y = i * (H + gapH); g.drawImage(o, 0, round(y * k)); for (const x of items) if (/^gap:/.test(x.mark || "")) zones.push({ k: x.mark.slice(4), x: x.x, y: y + x.y - x.z, w: x.w, h: x.z * 1.36 }); }); if (n > 1) { g.fillStyle = getComputedStyle(stage).backgroundColor; for (let i = 1; i < n; i++) g.fillRect(0, round((i * (H + gapH) - gapH) * k), c.width, ceil(gapH * k)); }
    const e = gaps(), bad = lacks(JSON.stringify([d, nameOf(), contactOf()])), say = n > 1 ? `This runs to ${n} pages. Shorten the words, or untick a point.` : bad.length ? "This device has no letters for some of these words, so they would print as empty boxes. Try another phone or computer." : ""; warn.textContent = say; warn.hidden = !say;
    tip.textContent = e.length ? "Press a yellow gap to fill it." : !/@|\d{5}/.test(contactOf().replace(/[\s-]/g, "")) ? "There is no phone number or email in the letter." : r.d.look.size < 12 && n === 1 ? "The letters are a little smaller, so all of it fits on one page." : ""; tip.hidden = !tip.textContent; c.setAttribute("aria-label", e.length ? `The letter, with empty places for ${e.map((x) => GAPS[x].toLowerCase()).join(", ")}` : `The letter to ${clean(d.company) || "the company"}, ${n === 1 ? "one page" : n + " pages"}`);
  }
  new ResizeObserver(() => { if (abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; show(); ink(); } }).observe(stage);

  async function settle() {
    for (let st; (st = stale()); ) { const a = await dialog(`This still says ${core(st[0])}. Change it?`, el("p", {}, `This letter is for ${clean(d.company) || "another company"}.`), [{ label: "Change it", value: () => 1 }, { label: "It is right", ghost: true, value: () => 2 }, { label: "Go back", ghost: true, value: () => null }]); if (a === 1) swap(st); else if (a === 2) right(st[0]); else return false; if (gaps().length) { goTo(gaps()[0]); return false; } }
    const b = brackets(), k = b.map((x) => x[1]).join(); if (b.length && k !== okBrackets) { const a = await dialog(`The letter still has “${b[0][1]}” in it.`, el("p", {}, "It looks like a place that was meant to be filled in."), [{ label: "Fill it in", value: () => 1 }, { label: "Print it as it is", ghost: true, value: () => 2 }]); if (a === 2) okBrackets = k; else { if (a) { const i = inputs[b[0][0]], at = i.value.indexOf(b[0][1]); if (more.contains(i)) more.open = true; i.scrollIntoView({ block: "center" }); i.focus({ preventScroll: true }); i.setSelectionRange(at, at + b[0][1].length); } return false; } }
    return true;
  }
  async function run() {
    const g = gaps(); if (g.length) return goTo(g[0]); if (working || !(await settle())) return; hush(); keep(); working = true; plate.inert = true; go.disabled = true; m.set(0.4, "Making the letter…"); let b, r, e; await new Promise((q) => setTimeout(q, 20));
    try { r = plan(false); b = await makePdf(r.d, { W, H, fixed: [], each: (q) => q.items, title: `Cover letter, ${nameOf()}` }, r.pages.map((items) => ({ name: nameOf(), items })), new Map()); } catch (x) { e = x; } working = false; plate.inert = false; go.disabled = false; if (e) { m.fail(e); return go.focus(); } m.done();
    const n = r.pages.length, to = used().has("company") ? " " + clean(d.company) : "", file = safe(`${nameOf()} cover letter${to}`, "letter") + ".pdf"; results(res, [out(file, b, { note: n === 1 ? "1 page" : n + " pages" })], { note: `${n === 1 ? "One page" : n + " pages"}, A4. ${file}`, html: el("p.note", {}, "Read it once before you send it. ", el("b", {}, "To print, choose A4 and Print at 100%.")) }); res.querySelector(".acts").append(button("Same letter, new company", next, ".ghost")); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true });
  }

  fill(); touch(); (async () => { await start(); ready = true; touch(); root.dataset.letter = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  return { keep };
}
