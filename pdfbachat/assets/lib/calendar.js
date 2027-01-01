// Renewal dates to calendar: the end dates of the household papers as one calendar file (.ics), with reminders before each. Opened from papers.js, which owns the list.
// The file follows RFC 5545. Every entry is a whole day, written as a date without a clock, so no time zone can move it. The same paper always has the same UID, so adding a newer file changes the old entry.
// The number of a paper never goes in unless it is ticked, because calendars are shared: digits that look like one are taken out of names and places too.
import { el, plural } from "./core.js";
import { field, meter, results } from "./ui.js";
import { button, choice } from "./kit.js";
import { clean, cut } from "./cert.js";
import { readDate, hide, days, left, nice, shownDay, fresh, flat, ascii, dmy, split, p2, MON, MONH, CAL, LONG, MOST } from "./papers.js";
import { dayWay } from "./langs.js";

/* ---------- The file ---------- */
const bytes = (s) => new TextEncoder().encode(s).length, plus = (e, n) => { const [y, m, d] = split(e), t = new Date(Date.UTC(y, m - 1, d + n)); return `${t.getUTCFullYear()}-${p2(t.getUTCMonth() + 1)}-${p2(t.getUTCDate())}`; }, bare = (e) => e.replace(/-/g, "");
/** Lines of at most 75 bytes. A letter with its signs stays whole; only one too long for a line of its own is cut, and then between characters. */
export function fold(line) {
  if (bytes(line) <= 75) return line; const v = []; let l = "", n = 0;
  const add = (c) => { const b = bytes(c); if (n + b > 75) { v.push(l); l = " "; n = 1; } l += c; n += b; }; for (const c of cut(line)) if (bytes(c) > 74) for (const x of c) add(x); else add(c); v.push(l); return v.join("\r\n");
}
/** Text as a value: no control characters, no half characters, and \ ; , and new lines written as the standard wants. */
export const value = (s) => String(s).replace(/\r\n?/g, "\n").replace(/[\u0000-\u0009\u000b-\u001f\u007f-\u009f]/g, " ").replace(/[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/g, "").replace(/[\\;,]/g, "\\$&").replace(/\n/g, "\\n");
const print = (s) => { let h = 0x811c9dc5; for (const c of new TextEncoder().encode(s)) h = Math.imul(h ^ c, 0x01000193) >>> 0; return h.toString(36); }, core = (r) => print([r.n, r.w, r.p].map(clean).join("\n"));
/** A name or place without what may be a number: 4 digits or more in a row, dates and years apart, and the last 4 of this paper wherever they stand. */
export function unnumbered(s, l = "") {
  const t = ascii(clean(s)), key = ascii(l).toUpperCase(), away = []; let m;
  for (const re = /(?<!\p{Nd})\p{Nd}(?:[ .\-/]?\p{Nd}){3,}(?!\p{Nd})/gu; (m = re.exec(t)); ) if (m[0].replace(/(?<!\d)\d{1,2}[-/. ]\d{1,2}[-/. ](?:19|20)\d\d(?!\d)/g, "").replace(/(?<!\d)(?:19|20)\d\d(?!\d)/g, "").replace(/\P{Nd}/gu, "").length > 3) away.push([m.index, m.index + m[0].length]);
  if (/\p{Nd}/u.test(key)) for (const re = /[\p{L}\p{M}\p{Nd}]+/gu; (m = re.exec(t)); ) if (m[0].toUpperCase() === key || (key.length > 3 && m[0].toUpperCase().endsWith(key))) away.push([m.index, m.index + m[0].length]);
  if (!away.length) return clean(s); const hit = (i) => away.some(([a, b]) => i >= a && i < b); return clean(clean(s).split("").filter((_, i) => !hit(i)).join("")).replace(/\(\s*\)/g, "").replace(/^[\s,.:;\-/]+|[\s,.:;\-/]+$/g, "").replace(/\s+([,;.])/g, "$1").trim();
}
const when = (e, hi) => { const [, m, d] = split(e); return `${d} ${(hi ? MONH : MON)[m - 1]}`; };
const WORDS = {
  en: { none: "A paper", end: (n, e) => `${n} ends on ${when(e)}`, soon: (n, e, k) => `${n} ends in ${k} days, on ${when(e)}`, now: (n) => `${n} ends today`, on: (e) => `Ends on ${nice(e)}.`, p: "Kept in", l: "Number ends in" },
  hi: { none: "काग़ज़", end: (n, e) => `${n}: आख़िरी तारीख ${when(e, true)}`, soon: (n, e, k) => `${n}: ${k} दिन बाकी, आख़िरी तारीख ${when(e, true)}`, now: (n) => `${n}: आज आख़िरी तारीख है`, on: (e) => `आख़िरी तारीख: ${nice(e, true)}.`, p: "कहाँ रखा है", l: "नंबर के आख़िरी अंक" },
};
/** The entries of one paper. o: {rem: [30, 7, 0], days: an entry on each reminder day too, place, num, lang}. late: reminders whose day is not ahead of today. */
export function entries(r, o, today) {
  const W = WORDS[o.lang] || WORDS.en, txt = (s) => (o.num ? clean(s) : unnumbered(s, r.l)), who = txt(r.w), name = (txt(r.n) || W.none) + (who ? ` (${who})` : ""), place = o.place && txt(r.p), id = r.id.replace(/[^A-Za-z0-9-]/g, (c) => "_" + c.charCodeAt(0).toString(16));
  const note = [W.on(r.e), place && `${W.p}: ${place}${/[.।]$/.test(place) ? "" : "."}`, o.num && r.l && `${W.l}: ${r.l}.`].filter(Boolean).join("\n"), ahead = o.rem.filter((n) => plus(r.e, -n) > today), late = o.rem.filter((n) => n && !ahead.includes(n));
  const v = [{ uid: `end-${id}@pdfbachat`, day: r.e, n: 0, title: W.end(name, r.e), note, alarms: ahead.map((n) => [n, n ? W.soon(name, r.e, n) : W.now(name)]) }]; if (o.days) for (const n of ahead) if (n) v.push({ uid: `before${n}-${id}@pdfbachat`, day: plus(r.e, -n), n, title: W.soon(name, r.e, n), note, alarms: [] }); return { v, late, ahead };
}
/** An alert at 9 in the morning, n days before the start of the day. */
const trigger = (n) => (n ? `-P${n - 1}DT15H` : "PT9H");
/** -> {text, marks: Map(id -> what to keep in c)}. A paper that is no longer what the last file said counts one up. */
export function makeIcs(papers, o, today, now = new Date()) {
  const stamp = now.toISOString().replace(/[-:]|\.\d+/g, ""), L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//PDFBachat//Household papers//EN", "CALSCALE:GREGORIAN"], marks = new Map(); let n = 0;
  for (const r of papers) {
    const { v, ahead } = entries(r, r.rem ? { ...o, rem: r.rem } : o, today), was = CAL.exec(r.c || ""), full = print(JSON.stringify(v)), seq = was ? +was[1] + (was[5] === full ? 0 : 1) : 0; marks.set(r.id, [seq, r.e, o.days ? ahead.filter(Boolean).join(".") : "", core(r), full].join("|")); n += v.length;
    for (const x of v) { L.push("BEGIN:VEVENT", `UID:${x.uid}`, `DTSTAMP:${stamp}`, `SEQUENCE:${seq}`, `DTSTART;VALUE=DATE:${bare(x.day)}`, `DTEND;VALUE=DATE:${bare(plus(x.day, 1))}`, `SUMMARY:${value(x.title)}`, `DESCRIPTION:${value(x.note)}`, "TRANSP:TRANSPARENT"); for (const [k, t] of x.alarms) L.push("BEGIN:VALARM", "ACTION:DISPLAY", `DESCRIPTION:${value(t)}`, `TRIGGER:${trigger(k)}`, "END:VALARM"); L.push("END:VEVENT"); }
  }
  L.push("END:VCALENDAR"); return { text: L.map(fold).join("\r\n") + "\r\n", marks, entries: n };
}
/** Is this paper still what the last file said? "" never in a file, "same", "date" or "words". */
export const told = (r) => { const c = CAL.exec(r.c || ""); return !c ? "" : c[2] !== r.e ? "date" : c[4] !== core(r) ? "words" : "same"; };
/** Entries for reminder days that an older file made and this one does not write again, so they stay in the calendar. */
export const stale = (r, o, today) => { const c = CAL.exec(r.c || ""), kept = r.e >= today ? entries(r, o, today).ahead : []; return !c || !c[3] ? [] : c[3].split(".").map(Number).filter((n) => n && !(o.days && kept.includes(n)) && plus(c[2], -n) >= today).map((n) => plus(c[2], -n)); };

/* ---------- The view ---------- */
const kb = (t, fn, at) => button(t, fn, ".ghost.small", at), and = (v) => (v.length > 1 ? v.slice(0, -1).join(", ") + " and " + v.at(-1) : v[0] || ""), smooth = () => (matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth");
/** One box for a day, with the calendar of the device beside it. read() -> the date, or "" after saying what is wrong. */
function dateBox(label, hint, start, enter) {
  const msg = el("p.pp-msg", { role: "status", hidden: true }), say = (t, bad) => { msg.hidden = !t; msg.textContent = t || ""; msg.classList.toggle("bad", !!bad); i.setAttribute("aria-invalid", String(!!bad)); };
  const i = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", maxlength: "30", placeholder: "Day-month-year", onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); enter(); } }, oninput: () => { const v = readDate(i.value).v; say(v ? `${shownDay(v)}, ${left(v).t}` : ""); } }), pick = el("input.pp-pick", { type: "date", tabindex: "-1", "aria-hidden": "true", onchange: () => { if (pick.value) { i.value = dmy(pick.value); i.dispatchEvent(new Event("input")); i.focus(); } } }); i.value = start || "";
  const f = field(label, i, hint), g = el("div.pp-date"), cal = pick.showPicker && kb("Calendar", () => { pick.value = readDate(i.value).v || ""; try { pick.showPicker(); } catch { i.focus(); } }, { "aria-label": `${label}: choose in a calendar` }); i.replaceWith(g); g.append(...[i, cal, cal && pick].filter(Boolean)); f.classList.add("wide"); f.append(msg);
  return { box: f, i, read() { const q = readDate(i.value), leap = /^(?:29)[\s\-/.]*(?:0?2|feb\p{L}*|फ[\p{L}\p{M}]*)[\s\-/.]*(\d{4})$/iu.exec(ascii(clean(i.value))); let bad = q.bad || (!q.v && "Type the day, month and year, such as 14-03-2027."); if (q.bad && leap) bad = `There is no 29 February in ${leap[1]}. Look at the paper: it says 28 February or 1 March.`; if (q.v && left(q.v).n < 0) bad = `${shownDay(q.v)} has already passed. Type the next date on which it ends.`; if (bad) { say(bad, true); i.focus(); return ""; } return q.v; } };
}
/** api: {d the list, now, changed(), save(), close()} from papers.js -> {start, draw, close} */
export function open(root, api) {
  const off = new Set(), o = { place: true, num: false, lang: api.d.lang }, m = meter(), res = el("div.plate.out", { hidden: true }); let edit = null, month = null, closed = false; // edit: {r, box, key} the row whose date is being typed
  const opts = () => ({ ...o, rem: api.d.rem.split(".").filter(Boolean).map(Number), days: api.d.days }), title = (r) => (clean(r.n) || "A paper with no name") + (clean(r.w) ? ` (${clean(r.w)})` : ""), all = () => api.d.papers.filter((r) => [r.n, r.w, r.p, r.l, r.e, r.q].some(clean)), ripe = () => all().filter((r) => r.e >= api.now && r.e).sort((a, b) => (a.e < b.e ? -1 : a.e > b.e ? 1 : 0)), picked = () => ripe().filter((r) => !off.has(r.id));
  const reset = () => { if (!res.hidden) res.hidden = true; if (!m.box.hidden) m.done(); }, edited = () => { reset(); api.changed(); draw(); };

  /* The papers */
  const head = el("h2", { tabindex: "-1" }, "Remind me before they end"), news = el("div"), list = el("ul.ca-list"), some = el("p.acts"), rest = el("details.plus.ca-rest"), notes = el("div"), said = el("p.mn-said", { role: "status", hidden: true }), addBox = el("div"), rows = new Map(), tell = (t) => { said.hidden = !t; said.textContent = t || ""; };
  /** Opens the box for a date in the row of this paper. */
  function ask(r, t) {
    const go = () => { const v = b.read(); if (!v) return; const had = r.c; r.e = v; r.q = ""; edit = null; off.delete(r.id); edited(); tell(`${title(r)} ends on ${shownDay(v)}, ${left(v, api.now).t}.${had ? " Make a new file, so your calendar gets this date." : ""}`); rows.get(r.id)?.querySelector("button")?.focus(); }, b = dateBox("Ends on", "Day, month, year, as printed on the paper", r.e && r.e >= api.now ? dmy(r.e) : r.q, go), no = () => { edit = null; draw(); rows.get(r.id)?.querySelector("button")?.focus(); };
    edit = { r, box: el("div.pp-ed", { role: "group", "aria-label": `${t}: ${title(r)}`, onkeydown: (e) => { if (e.key === "Escape") { e.preventDefault(); no(); } } }, b.box, el("p.acts", {}, button("Save the date", go, ".small"), kb("Cancel", no))) }; tell(); draw(); b.i.focus(); b.i.select();
  }
  function row(r) {
    const on = r.e && r.e >= api.now, l = r.e && left(r.e, api.now), late = on ? entries(r, opts(), api.now).late : [], t = on ? "Change the date" : r.q ? "Correct the date" : r.e ? "Put in the new date" : "Put in the date", was = CAL.exec(r.c || ""), now = told(r);
    const text = el("span", {}, el("b", {}, title(r)), el("span.ca-when", {}, r.e ? shownDay(r.e) : r.q ? `“${r.q}” is not a clear date` : "No end date"), l && el("small", { class: l.k && "ca-" + l.k }, on ? l.t : l.n === -1 ? "This ended yesterday" : `This ${l.t}`), late.length > 0 && el("small", {}, `Too late for the reminder ${and(late.map((n) => n + " days"))} before`), on && now === "date" && el("small", {}, `Your last calendar file said ${shownDay(was[2])}`), !on && was && was[2] >= api.now && el("small", {}, `${shownDay(was[2])} may still be in your calendar. Delete it there.`));
    const tick = on && el("input", { type: "checkbox", id: "ca-" + r.id, onchange: () => { off[tick.checked ? "delete" : "add"](r.id); reset(); tell(); sums(); } }); if (tick) tick.checked = !off.has(r.id);
    const li = el("li" + (on ? "" : ".ca-not"), {}, on ? el("label", {}, tick, text) : el("div", {}, text), edit?.r === r ? edit.box : kb(t, () => ask(r, t), { "aria-label": `${t}: ${title(r)}` })); rows.set(r.id, li); return li;
  }
  /* Two boxes are enough for a new one */
  const name = el("input", { type: "text", autocomplete: "off", maxlength: String(LONG.n), enterkeyhint: "next", onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); nd.i.focus(); } }, oninput: () => { nameBad.hidden = true; } }), nameBad = el("p.bad", { role: "alert", hidden: true }), nameF = field("Paper", name, "Such as car insurance or passport"), addB = kb("Add a paper", () => adding(true)); let nd; nameF.classList.add("wide"); nameF.append(nameBad);
  function adding(on, quiet) {
    if (!on) { addBox.replaceChildren(el("p.acts", {}, addB)); if (!quiet) addB.focus(); return; } tell(); name.value = ""; nameBad.hidden = true;
    nd = dateBox("Ends on", "Day, month, year", "", put); addBox.replaceChildren(el("div.pp-ed", { role: "group", "aria-label": "New paper", onkeydown: (e) => { if (e.key === "Escape") { e.preventDefault(); adding(false); } } }, nameF, nd.box, el("p.acts", {}, button("Add to the list", put, ".small"), kb("Cancel", () => adding(false))))); if (!quiet) name.focus();
  }
  function put() {
    const f = [], t = clean(hide(name.value, f)), no = (x) => { nameBad.textContent = x; nameBad.hidden = false; name.focus(); }; if (!t) return no("Type which paper it is."); if (api.d.papers.length >= MOST) return no(`A list can hold ${MOST} papers.`); const v = nd.read(); if (!v) return;
    const r = fresh(); if (f.length) r.l = f.at(-1); r.n = ((f.length && clean(t.replace(r.l, ""))) || t).slice(0, LONG.n); r.e = v; api.d.papers.push(r); api.d.sug = api.d.sug.filter((s) => flat(s) !== flat(r.n)); adding(false); edited(); tell(`${title(r)} was added to your papers.${f.length ? " Only the last 4 of its number are kept." : ""}`);
  }

  /* When, and what is written */
  const REM = [["30", "30 days before"], ["7", "7 days before"], ["0", "The same day"]], remB = REM.map(([v, t]) => kb(t, () => { const s = new Set(api.d.rem.split(".").filter(Boolean)); s.has(v) ? s.delete(v) : s.add(v); api.d.rem = REM.map((x) => x[0]).filter((x) => s.has(x)).join("."); edited(); }, { "data-v": v }));
  const ck = (label, hint, on, fn) => { const i = el("input", { type: "checkbox", onchange: () => fn(i.checked) }), f = field(label, i, hint); i.checked = on; f.classList.add("ck"); f.i = i; return f; };
  const dayF = ck("Also put an entry on each reminder day", "Some calendar apps ignore the alerts inside a file. An entry on the day still shows.", api.d.days, (v) => { api.d.days = v; edited(); }), placeF = ck("Write where it is kept", "", true, (v) => { o.place = v; reset(); draw(); }), numF = ck("Write the last 4 of its number", "Leave this off if anyone else sees your calendar.", false, (v) => { o.num = v; reset(); draw(); }), lang = choice("Words in the calendar", [["en", "English"], ["hi", "हिन्दी"]], o.lang, (v) => { o.lang = v; reset(); draw(); }), sample = el("p.ca-say", { role: "status" }), cutNote = el("p.small", { hidden: true });

  /* The month, for wide screens */
  const pic = el("div.ca-pic"), side = el("section.step.ct-side.ca-side", {}, el("h2", {}, "In your calendar"), pic);
  function picture(v) {
    const at = new Map(), O = opts(); for (const r of v) for (const x of entries(r, { ...O, days: true }, api.now).v) { if (!at.has(x.day)) at.set(x.day, []); at.get(x.day).push([r, x.n]); } const ms = [...new Set([...at.keys()].map((d) => d.slice(0, 7)))].sort(); if (!ms.length) { month = null; pic.replaceChildren(el("p.small", {}, "Tick a paper to see its dates here.")); return; }
    if (!ms.includes(month)) month = ms.find((x) => x >= (month || "")) || ms.at(-1); const [y, mo] = split(month), i = ms.indexOf(month), first = new Date(Date.UTC(y, mo - 1, 1)).getUTCDay(), n = new Date(Date.UTC(y, mo, 0)).getUTCDate(), step = (k, t) => el("button.ib", { type: "button", "aria-label": t, disabled: !ms[i + k], onclick: () => { month = ms[i + k]; picture(picked()); const b = pic.querySelectorAll(".ib")[k < 0 ? 0 : 1]; (b.disabled ? pic.querySelector(".ib:not(:disabled)") : b)?.focus(); } }, k < 0 ? "‹" : "›");
    const cells = [...Array(first).fill(null), ...Array.from({ length: n }, (_, d) => d + 1)].map((d) => { if (!d) return el("i"); const day = `${month}-${p2(d)}`, q = at.get(day); return el("span", { class: [q && (q.some((x) => !x[1]) ? "ca-end" : "ca-rem"), day === api.now && "ca-now"].filter(Boolean).join(" ") }, String(d)); });
    pic.replaceChildren(el("div.ca-nav", {}, step(-1, "Earlier month with a date"), el("b", { role: "status" }, `${MON[mo - 1]} ${y}`), step(1, "Later month with a date")), el("div.ca-grid", { "aria-hidden": "true" }, ["S", "M", "T", "W", "T", "F", "S"].map((x) => el("small", {}, x)), cells), el("ul.ca-on", {}, [...at].filter(([d]) => d.startsWith(month)).sort((a, b) => (a[0] < b[0] ? -1 : 1)).flatMap(([d, q]) => q.map(([r, k]) => el("li", { class: k ? "ca-rem" : "ca-end" }, el("b", {}, dayWay === "en-US" ? shownDay(d).split(",")[0] : when(d)), el("span", {}, k ? `${title(r)}, ${k} days before` : `${title(r)} ends`))))));
  }

  /* Making it */
  const tally = el("p.pp-count", { role: "status" }), go = el("button.btn", { type: "button", onclick: () => make() }), newB = kb("", () => { const v = new Set(news.ids); for (const r of ripe()) off[v.has(r.id) ? "delete" : "add"](r.id); draw(); make(); });
  /** What depends on the ticks. */
  function sums() {
    const v = picked(), O = opts(), e = v.map((r) => entries(r, O, api.now)), before = e.reduce((a, x) => a + x.ahead.filter(Boolean).length, 0), n = v.length; go.disabled = !n; go.textContent = n ? `Make a calendar file with ${plural(n, "date")}` : ripe().length ? "Tick a paper first" : "Put in a date first";
    tally.hidden = !n; tally.textContent = `${plural(n, "end date")}${before ? O.days ? ` and ${plural(before, "reminder day")}` : `, with ${plural(before, "alert")} before` : ""}`; const w = [], by = new Map(); for (const r of v) by.set(r.e, [...(by.get(r.e) || []), r]);
    for (const [d, q] of by) { if (q.length < 2) continue; const names = q.map(title), twice = names.find((x, i) => names.findIndex((y) => flat(y) === flat(x)) < i); w.push(twice ? `${twice} is ticked twice for ${shownDay(d)}. If it is one paper, untick one of them.` : `${q.length > 4 ? plural(q.length, "paper") : and(names)} end on the same day, ${shownDay(d)}. Each gets its own entry.`); }
    notes.replaceChildren(...w.slice(0, 3).map((t) => el("p.note", {}, t)), ...(w.length > 3 ? [el("p.small", {}, `${plural(w.length - 3, "other day")} also ${w.length === 4 ? "has" : "have"} more than one paper.`)] : []));
    const x = e[0]?.v[0]; sample.hidden = !x; if (x) sample.replaceChildren(el("b", {}, x.title), el("span", {}, x.note)); const c = o.num ? 0 : v.filter((r) => [r.n, r.w, o.place && r.p].some((s) => s && unnumbered(s, r.l) !== clean(s))).length; cutNote.hidden = !c; cutNote.textContent = `Digits in the name or place of ${plural(c, "paper")} are left out, because they may be part of a number.`; picture(v);
  }
  function draw() {
    if (closed) return; const act = document.activeElement, had = act && list.parentNode?.contains(act) && act, at = had?.id, inEd = edit?.box.contains(act), keep = had?.getAttribute?.("aria-label"), v = ripe(), gone = all().filter((r) => r.e && r.e < api.now).sort((a, b) => (a.e < b.e ? 1 : -1)), none = all().filter((r) => !r.e); if (edit && !api.d.papers.includes(edit.r)) edit = null; rows.clear();
    list.replaceChildren(...[...gone, ...v].map(row)); some.hidden = v.length < 4; some.replaceChildren(kb("Tick all", () => { off.clear(); reset(); draw(); }), kb("Untick all", () => { v.forEach((r) => off.add(r.id)); reset(); draw(); }));
    const was = rest.open || (!v.length && !gone.length); rest.hidden = !none.length; rest.replaceChildren(el("summary", {}, `${plural(none.length, "paper")} without an end date`), el("ul.ca-list", {}, none.map(row))); rest.open = was || none.includes(edit?.r);
    remB.forEach((b) => b.setAttribute("aria-pressed", String(api.d.rem.split(".").includes(b.dataset.v)))); dayF.i.checked = api.d.days;
    const ever = all().some((r) => r.c), dated = v.filter((r) => told(r) === "date"), worded = v.filter((r) => told(r) === "words"), fresh1 = ever ? v.filter((r) => !told(r)) : [], ch = dated.length + worded.length, k = ch + fresh1.length; news.ids = [...dated, ...worded, ...fresh1].map((r) => r.id); news.hidden = !k; newB.textContent = k === 1 ? "Make a new file with only this one" : `Make a new file with only these ${k}`;
    if (k) news.replaceChildren(el("div.note", {}, el("p", {}, [ch && `${plural(ch, worded.length ? "paper" : "date")} changed`, fresh1.length && `${fresh1.length} ${fresh1.length === 1 ? "is" : "are"} new`].filter(Boolean).join(" and ") + " since your last calendar file."), k < v.length && el("p.acts", {}, newB)));
    if (inEd) act.focus({ preventScroll: true }); else if (at && !act.isConnected) document.getElementById(at)?.focus({ preventScroll: true }); else if (had && !had.isConnected && keep) [...plate.querySelectorAll("[aria-label]")].find((x) => x.getAttribute("aria-label") === keep)?.focus({ preventScroll: true }); sums();
  }
  function make() {
    if (edit) { const q = edit.box.querySelector(".btn:not(.ghost)"); q.click(); if (edit) return edit.box.scrollIntoView({ block: "center" }); } const v = picked(), O = opts(); if (!v.length) return; reset(); tell();
    try {
      const f = makeIcs(v, O, api.now), old = v.flatMap((r) => stale(r, O, api.now).map((d) => `${title(r)} on ${shownDay(d)}`)), again = v.some((r) => r.c); for (const r of v) r.c = f.marks.get(r.id); api.changed(); api.save(); draw();
      const li = (...t) => el("ol", {}, t.map((x) => el("li", {}, x))), how = el("div.ca-how", {}, el("div.ca-two", {}, el("div", {}, el("h3", {}, "On a phone"), li("Press Download.", "Open the file from your downloads.", "Press Add or Add all in your calendar."), el("p.small", {}, "If no calendar opens it, use a computer with the same calendar account. The dates then come to the phone too.")), el("div", {}, el("h3", {}, "On a computer"), li("Press Download.", "Open the file with a double click and press Add or Import."), el("p.small", {}, "If your calendar is a website, look for Import in its settings and choose this file."))),
        el("p.small", {}, O.rem.length ? `Alerts are set for 9 in the morning. Some calendar apps ignore the alerts inside a file${O.days && O.rem.some(Boolean) ? ", so there is also an entry on each reminder day" : ""}. Open one entry after adding it, and set an alert there if it has none.` : "This file has no alerts. It only shows the day on which each paper ends."), el("p.small", {}, `${again ? "Most calendars change the entries you added before. If yours shows a paper twice, delete the older entry." : "When a date changes, make a new file and add it the same way. Most calendars then change the old entry. If yours shows it twice, delete the older one."} A paper you remove from the list stays in your calendar until you delete it there.`), old.length > 0 && el("p.note", {}, `Older reminder ${old.length === 1 ? "entry that is" : "entries that are"} not in this file and may still be in your calendar: ${and(old.slice(0, 6))}${old.length > 6 ? ` and ${old.length - 6} more` : ""}. Delete ${old.length === 1 ? "it" : "them"} there.`));
      results(res, [{ name: `papers-end-dates-${api.now}.ics`, blob: new Blob([f.text], { type: "text/calendar;charset=utf-8" }) }], { note: `${plural(v.length, "end date")}${f.entries > v.length ? ` and ${plural(f.entries - v.length, "reminder day")}` : ""}.`, html: el("p.note", {}, el("b", {}, "Open the file, then press Add in your calendar.")) }); res.append(how); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: smooth() });
    } catch (e) { m.fail(e); go.focus(); }
  }

  const plate = el("div.plate.work.ca-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, el("section.step", {}, el("p.acts.ca-back", {}, kb("Back to the papers", () => close())), head, news, said, list, some, rest, notes, addBox), el("section.step", {}, el("h2", {}, "Remind me"), el("div.tools", { role: "group", "aria-label": "Remind me" }, remB), dayF), el("section.step", {}, el("h2", {}, "What is written"), sample, cutNote, placeF, numF, el("b.ct-lab", {}, "Words in the calendar"), lang.box)), side), el("section.step.run", {}, tally, el("p.acts", {}, go), m.box));
  function close() { if (closed) return; closed = true; plate.remove(); res.remove(); api.close(); }
  return { draw, close, start() { root.append(plate, res); adding(!all().some((r) => r.e), true); draw(); head.focus({ preventScroll: true }); plate.scrollIntoView({ block: "start" }); } };
}
