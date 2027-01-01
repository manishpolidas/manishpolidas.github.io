// Spaced revision for Flashcards from PDF: card sets kept in this browser, what to learn today, and three buttons that say when a card comes back.
// Two parts. The rules are plain functions that get the day handed in, so they can be tried with any clock. The page part puts "Your cards" above the tool and gives the deck in ai.js its third way, "Learn for a date".
// Every change reads what is stored, changes one thing and writes it back, so two open tabs never lose a card and the later answer counts.
import { $, el, uid, plural, stem, download } from "./core.js";
import { dialog, toast } from "./ui.js";
import { button, showPage } from "./kit.js";
import { dayWay } from "./langs.js";

export const KEY = "pb-revise", STEPS = [1, 3, 7, 16, 35], EASE = 5;
const row = (x) => x && typeof x === "object" && !Array.isArray(x), int = (x) => (Number.isInteger(x) ? x : null), nat = (x) => Math.max(0, int(x) || 0);

/* ---------- Days. A day is a whole number, counted by the local calendar, and begins at 4 in the morning. ---------- */
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
export const dayNo = (ms = Date.now()) => { const d = new Date(ms); d.setHours(d.getHours() - 4); return Math.round(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5); };
export const iso = (n) => new Date(n * 864e5).toISOString().slice(0, 10), nice = (n) => { const d = new Date(n * 864e5); return dayWay === "en-US" ? `${MON[d.getUTCMonth()]} ${d.getUTCDate()}, ${d.getUTCFullYear()}` : `${d.getUTCDate()} ${MON[d.getUTCMonth()]} ${d.getUTCFullYear()}`; };
const fromIso = (s) => (/^\d{4}-\d\d-\d\d$/.test(s) ? Math.round(Date.parse(s + "T00:00:00Z") / 864e5) : NaN);

/* ---------- The rules ----------
   A card: q, a, n page, b box 0 to 5, f first day, l last day, d the day it is due, w times missed, m last day it was missed, o its box before the last answer, p put aside.
   A set: name, file, exam (a day, null for no date, missing when not asked yet), from (the day the date was chosen), rev (answer first), cards. */
const last = (c, t) => (c.l > t + 1 ? t - 1 : c.l), known = (c, t) => c.l != null && c.b > 0 && last(c, t) >= t, dated = (s) => s.exam != null;
/** With a date the steps shrink so that all of them fit into the time there is, but each is still longer than the one before. */
export const wait = (s, b) => Math.max(b, Math.round(STEPS[b - 1] * (dated(s) ? Math.min(1, Math.max(1, s.exam - 2 - s.from) / STEPS.reduce((x, y) => x + y)) : 1)));
/** The day for a card that was known: its step, moved by a day or two to where fewer cards are waiting. Never later than two days before the exam. */
function place(s, c, b, t) {
  const w = wait(s, b), end = dated(s) ? s.exam - 2 : Infinity, want = t + w; if (want >= end) return Math.max(t, end);
  const r = w > 6 ? 2 : w > 2 ? 1 : 0; if (!r) return want;
  const n = {}; for (const x of s.cards) if (x !== c && x.d != null && !x.p) n[x.d] = (n[x.d] || 0) + 1;
  let best = want; for (const k of [1, -1, 2, -2]) if (Math.abs(k) <= r && want + k < end && (n[want + k] || 0) < (n[best] || 0)) best = want + k; return best;
}
const inEnd = (s, t) => dated(s) && t >= s.exam - 2;
/** What an answer would do. g: 0 again, 1 good, 2 easy. -> {b, d}, d is null when it is not needed again before the exam */
export const next = (s, c, g, t) => { if (!g) return { b: 0, d: t }; const b = Math.min(EASE, c.b + g); return { b, d: inEnd(s, t) ? null : place(s, c, b, t) }; };
export function answer(s, c, g, t) { if (c.l === t && c.b > 0) c.b = c.o; const x = next(s, c, g, t); c.o = c.b; if (c.f == null) c.f = t; c.b = x.b; c.d = x.d ?? s.exam; c.l = t; if (!g) { c.w++; c.m = t; } }
export const anew = (c) => Object.assign(c, { b: 0, f: null, l: null, d: null, w: 0, m: null });
export function setDate(s, exam, t) { s.exam = exam; s.from = t; for (const c of s.cards) if (c.l != null && c.b > 0) c.d = Math.min(c.l + wait(s, c.b), exam == null ? Infinity : exam - 2); }
/** What is to be done on day t. -> {ids, waiting: more that are due but too many for one day, total: all that are due, end: the last two days} */
export function today(s, t, all) {
  const on = s.cards.filter((c) => !c.p), hard = (x, y) => y.w - x.w || x.b - y.b || (x.d ?? 1e9) - (y.d ?? 1e9), done = on.filter((c) => known(c, t)).length, again = (c) => c.b === 0 && c.l != null && last(c, t) >= t;
  if (inEnd(s, t)) {
    const left = on.filter((c) => c.l == null || c.b === 0 || last(c, t) < s.exam - 2).sort(hard), first = left.filter(again), rest = left.filter((c) => !again(c)), n = Math.ceil((left.length + done) / Math.max(1, s.exam - t)) - done - first.length;
    return { ids: [...first, ...(all ? rest : rest.slice(0, Math.max(0, n)))].map((c) => c.id), waiting: 0, total: left.length, end: true };
  }
  const rev = on.filter((c) => c.l != null && !known(c, t) && (c.b === 0 || c.d == null || c.d <= t || c.l > t + 1)).sort(hard), first = rev.filter(again), rest = rev.filter((c) => !again(c)), over = rest.some((c) => c.d < t || c.l > t + 1), stop = dated(s) ? s.exam - 2 : 0;
  const cap = Math.max(15, dated(s) ? Math.max(Math.round((on.length * 4.8) / Math.max(1, stop - s.from)), Math.ceil(rest.length / (stop - t))) : Math.ceil(on.length / 4)), room = Math.max(0, cap - done - first.length), take = all || !over ? rest : rest.slice(0, room);
  const fresh = on.filter((c) => c.l == null), born = on.filter((c) => c.f === t).length; let per = 10;
  if (dated(s)) { const half = s.from + Math.round((stop - s.from) * 0.5), end = Math.max(t, t <= half ? Math.min(half, stop - 2) : stop - 2); per = Math.max(5, Math.ceil((fresh.length + born) / (end - t + 1))); }
  let more = Math.max(0, per - born); if (over) more = Math.min(more, Math.max(0, room - take.length));
  return { ids: [...first, ...take, ...fresh.slice(0, more)].map((c) => c.id), waiting: rest.length - take.length, total: rev.length, end: false };
}
/** Runs the days ahead with the same rules. miss: every how-manieth answer is wrong. -> cards on each day, from day t on */
export function ahead(s, t, days, miss = 0) {
  const x = { ...s, cards: s.cards.map((c) => ({ ...c })) }, by = new Map(x.cards.map((c) => [c.id, c])), out = []; let k = 0;
  for (let i = 0; i < days; i++) { const ids = dated(x) && t + i >= x.exam ? [] : today(x, t + i).ids; for (const id of ids) { if (miss && ++k % miss === 0) answer(x, by.get(id), 0, t + i); answer(x, by.get(id), 1, t + i); } out.push(ids.length); }
  return out;
}

/* ---------- What is kept ---------- */
const card = (c) => ({ id: typeof c.id === "string" && c.id ? c.id : uid(), q: String(c.q), a: String(c.a), n: nat(c.n), b: Math.min(EASE, nat(c.b)), f: int(c.f), l: int(c.l), d: int(c.d), w: nat(c.w), m: int(c.m), o: Math.min(EASE, nat(c.o)), ...(c.p && { p: 1 }) });
/** Checks stored or opened data. -> the sets, or null */
export function read(v) {
  if (!row(v) || v.app !== KEY || v.v !== 1 || !Array.isArray(v.sets) || !v.sets.every((s) => row(s) && typeof s.name === "string" && Array.isArray(s.cards) && s.cards.every((c) => row(c) && typeof c.q === "string" && typeof c.a === "string"))) return null;
  return v.sets.map((s) => { const seen = new Set(), exam = s.exam === null ? null : int(s.exam) ?? undefined; return { id: typeof s.id === "string" && s.id ? s.id : uid(), name: s.name.trim().slice(0, 80) || "Cards", file: typeof s.file === "string" ? s.file : "", exam, from: int(s.from) ?? dayNo(), rev: !!s.rev, cards: s.cards.map(card).map((c) => { if (seen.has(c.id)) c.id = uid(); seen.add(c.id); return c; }) }; });
}
const raw = () => { try { return localStorage.getItem(KEY); } catch { return null; } }, pack = (sets) => JSON.stringify({ app: KEY, v: 1, sets });
/** -> the sets, or null when something is there that cannot be read. It is then never written over. */
export function load() { const r = raw(); if (r == null) return []; try { return read(JSON.parse(r)); } catch { return null; } }
const ears = new Set(), tellAll = () => { for (const f of [...ears]) f(); };
const FULL = "There is no room left in this browser, so this could not be kept. Save the set to a file, or remove something under “Clear what this site saved”.", BAD = "The cards kept here could not be read. They were left as they are.";
/** fn changes the list and gives false to stop. -> "" or what went wrong */
function change(fn, spare = 0) {
  const sets = load(); if (!sets) return BAD; if (fn(sets) === false) return "gone";
  try { if (sets.length) { const t = pack(sets); if (spare) localStorage.setItem(KEY, t + " ".repeat(spare)); localStorage.setItem(KEY, t); } else localStorage.removeItem(KEY); } catch { return FULL; }
  tellAll(); return "";
}
const inSet = (id, fn, spare) => change((l) => { const s = l.find((x) => x.id === id); return s ? fn(s, l) : false; }, spare), get = (id) => load()?.find((s) => s.id === id);
const same = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase(), free = (l, name) => { let n = name, i = 2; while (l.some((x) => same(x.name, n))) n = `${name} ${i++}`; return n; };
addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) tellAll(); });

/* ---------- One set on the page ---------- */
const quo = (n) => `“\u2068${n}\u2069”`, files = new Map(), gone = [], say = (n) => n.toLocaleString(), inDays = (n) => (n <= 0 ? "today" : n === 1 ? "tomorrow" : `in ${say(n)} days`), mins = (n) => plural(Math.max(1, Math.round(n / 3)), "minute");
const tidy = (n) => n.replace(/[\\/:*?"<>|\p{Cc}]/gu, " ").replace(/\s+/g, " ").trim() || "Cards";
const keep = (s) => download(new Blob([pack([s])], { type: "application/json" }), `${tidy(s.name)} cards ${iso(dayNo())}.json`);
/** Next day with cards after t. */
const later = (s, t) => { const v = ahead(s, t, dated(s) ? Math.max(1, Math.min(120, s.exam - t)) : 60), i = v.findIndex((n, k) => k && n); return i < 0 ? "" : i === 1 ? `Tomorrow ${say(v[1])}.` : `Next: ${say(v[i])} on ${nice(t + i)}.`; };
function status(s, t) {
  if (s.exam === undefined) return { t: `${plural(s.cards.length, "card")}, not started` }; if (dated(s) && s.exam < t) return { t: `The exam was on ${nice(s.exam)}` };
  const d = today(s, t); return d.ids.length ? { n: d.ids.length, t: d.waiting ? `${plural(d.total, "card")} waiting` : dated(s) ? (s.exam === t ? "The exam is today" : `Exam ${inDays(s.exam - t)}`) : "No date" } : { t: `Done for today. ${later(s, t)}` };
}
async function nameOf(title, go, def, id) {
  const l = load() || [], i = el("input", { type: "text", id: "rv-name", dir: "auto", maxlength: "80", autocomplete: "off", "aria-describedby": "rv-err" }), err = el("p.bad", { id: "rv-err", role: "alert", hidden: true }), no = (t) => { err.textContent = t; err.hidden = false; i.focus(); return false; }; i.value = def;
  const p = dialog(title, el("div.rv-ask", {}, el("label", { for: "rv-name" }, "Name of this set"), i, err), [{ label: go, value: () => { const n = i.value.replace(/[\p{Cc}\s]+/gu, " ").trim(); return !n ? no("Type a name.") : l.some((x) => x.id !== id && same(x.name, n)) ? no("Another set has this name.") : n; } }, { label: "Cancel", ghost: true, value: () => null }]); i.focus(); i.select(); return p;
}
/** There is one view. It stands above the tool or in the deck, wherever it was opened last. */
const view = (() => {
  const box = el("div.rv", { hidden: true }); let id = null, run = null, open = false, edit = false, ask = false, more = false, note = "", shut = null, prev = null, at = 0; // prev: the last answer, to take it back. at: when the last tap changed the card. run: {day, q, n} the cards of this sitting
  const b = (t, fn, cls = ".ghost.small", at) => button(t, fn, cls, at), wrong = (t) => { note = t === "gone" ? "This set is no longer here. It was removed in another tab." : t; return !!t; };
  const home = () => { run = prev = null; edit = false; draw(true); }, focus = (n) => n?.focus({ preventScroll: true });
  const remove = () => { let was; if (wrong(change((l) => { const i = l.findIndex((x) => x.id === id); if (i < 0) return false; was = l.splice(i, 1)[0]; gone.push(was); }))) return draw(); close(); $(".rv-gone button:last-of-type")?.focus(); };
  function close() { const f = shut; id = null; run = prev = null; box.hidden = true; shut = null; f?.(); tellAll(); }
  function begin(all) {
    note = ""; const t = dayNo(), s = get(id); if (!s) return draw(true); if (wrong(inSet(id, () => {}, s.cards.length * 60))) return draw(true); // is there room for the answers? Better said before than after
    const q = today(s, t, all).ids; if (!q.length) return draw(true); run = { day: t, q, n: q.length }; prev = null; open = edit = false; draw(true); box.scrollIntoView({ block: "start" });
  }
  const PLACE = ["b", "f", "l", "d", "w", "m", "o"]; // where a card stands in the plan
  /** The second of two quick taps would answer a card nobody has read, so a tap counts only when the new buttons have stood for a moment. Keys (detail 0) count at once. */
  const calm = (fn) => (e) => { if (e?.detail) { const t = performance.now(); if (t - at < 400) return; at = t; } fn(); };
  function grade(g) {
    const cid = run.q[0], was = { id: cid, run: { ...run, q: [...run.q] } }; if (wrong(inSet(id, (s) => { const c = s.cards.find((x) => x.id === cid); if (c) { was.c = Object.fromEntries(PLACE.map((k) => [k, c[k]])); answer(s, c, g, run.day); } }))) return draw(true);
    note = ""; prev = was.c ? was : null; run.q.shift(); if (!g) run.q.splice(Math.min(4, run.q.length), 0, cid); open = false; draw(true);
  }
  function takeBack() {
    const p = prev; prev = null; if (wrong(inSet(id, (s) => { const c = s.cards.find((x) => x.id === p.id); if (!c) return false; Object.assign(c, p.c); }))) return draw(true);
    const there = new Set(get(id).cards.map((c) => c.id)); note = ""; run = { ...p.run, q: p.run.q.filter((x) => there.has(x)) }; open = edit = false; draw(true);
  }
  const lastCard = () => prev && b("Back to the last card", takeBack);
  function keys(e) {
    if (!run || edit || box.hidden || !box.isConnected || !box.getClientRects().length || e.repeat || e.ctrlKey || e.metaKey || e.altKey || e.isComposing || $("dialog[open]") || e.target.closest?.("input,textarea,select,[contenteditable]")) return;
    if (!open && e.key === " " && !e.target.closest?.("button,a,summary")) { e.preventDefault(); show(); } else if (open && /^[123]$/.test(e.key)) { e.preventDefault(); grade(e.key - 1); }
  }
  addEventListener("keydown", keys); const show = () => { open = true; draw(true); };
  /* A card */
  function drawCard(s, c) {
    const [q, a] = s.rev ? [c.a, c.q] : [c.q, c.a], t = run.day, f = files.get(id), when = (g) => { const x = next(s, c, g, t); return !g ? "in a few minutes" : x.d == null ? "done till the exam" : inDays(x.d - t); };
    const face = el("div.rv-face" + (open ? ".back" : ""), { tabindex: "0", role: "group", "aria-label": open ? "Question and answer" : "Question", onclick: calm(() => { if (!open && !String(getSelection())) show(); }) }, el("div", {}, el("small", {}, "Question"), el(open ? "p" : "b", { dir: "auto" }, q)), open && el("div", {}, el("small", {}, "Answer"), el("b", { dir: "auto" }, a)));
    const three = ["Again", "Good", "Easy"].map((w, g) => b(el("span", {}, el("b", {}, w), el("small", {}, when(g))), calm(() => grade(g)), ".ghost", { "aria-keyshortcuts": String(g + 1) })), first = b("Show answer", calm(show), "");
    box.replaceChildren(el("p.rv-top", {}, el("b", { dir: "auto" }, s.name), el("span", { role: "status" }, `${plural(run.q.length, "card")} left`)), ...said(), face, el("div.rv-3", {}, open ? three : first),
      el("p.acts", {}, b("Change this card", () => { edit = true; draw(true); }), lastCard(), c.n && f ? b("Show page", () => showPage(f, c.n)) : null, b("Stop for now", home)), ...(c.n || s.file ? [el("p.small", { dir: "auto" }, [c.n && `Page ${say(c.n)}`, s.file].filter(Boolean).join(" in "))] : []), el("p.small.rv-keys", {}, "Keys: space shows the answer, then 1, 2 or 3."));
    return open ? face : first;
  }
  function drawEdit(s, c) {
    const ta = (l, v) => { const i = el("textarea", { rows: "3", dir: "auto", id: "rv-" + uid() }); i.value = v; return [el("label", { for: i.id }, l), i]; }, [ql, q] = ta("Question", c.q), [al, a] = ta("Answer", c.a), err = el("p.bad", { role: "alert", hidden: true });
    const save = async () => {
      if (!q.value.trim() || !a.value.trim()) { err.textContent = "A card needs a question and an answer."; err.hidden = false; return (q.value.trim() ? a : q).focus(); }
      const fresh = a.value !== c.a && c.l != null && (await dialog("Start this card anew?", el("p", {}, "The answer is different now. Anew means it comes back soon, like a card you have not seen."), [{ label: "Start it anew", value: () => 1 }, { label: "Keep its place", ghost: true, value: () => 0 }]));
      if (wrong(inSet(id, (x) => { const k = x.cards.find((y) => y.id === c.id); if (k) { k.q = q.value; k.a = a.value; if (fresh) anew(k); } }))) { err.textContent = note; err.hidden = false; return; } edit = false; draw(true);
    };
    const del = () => { const at = s.cards.findIndex((x) => x.id === c.id); if (wrong(inSet(id, (x) => { x.cards = x.cards.filter((y) => y.id !== c.id); }))) return draw(true); run.q.shift(); edit = open = false; draw(true); toast("Card deleted.", { label: "Undo", run: () => { if (!inSet(id, (x) => { if (!x.cards.some((y) => y.id === c.id)) x.cards.splice(at, 0, c); })) { run?.q.unshift(c.id); open = false; draw(true); } } }); };
    box.replaceChildren(el("h3", {}, "Change this card"), el("div.rv-edit", {}, ql, q, al, a, err), el("p.acts", {}, b("Save", save, ".small"), b("Cancel", () => { edit = false; draw(true); }), s.cards.length > 1 && b("Delete this card", del))); return q;
  }
  const said = () => (note ? [el("p.bad", { role: "alert" }, note)] : []);
  /* When is the exam? */
  function dateBox(s, t) {
    const err = el("p.bad", { role: "alert", hidden: true }), i = el("input", { type: "date", id: "rv-date", min: iso(t), value: dated(s) && s.exam >= t ? iso(s.exam) : "", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); go(); } } });
    const put = (d) => { if (!wrong(inSet(id, (x) => setDate(x, d, dayNo())))) { ask = false; } draw(true); }, go = () => { const d = fromIso(i.value), bad = Number.isNaN(d) ? "Choose the day, the month and the year." : d < t ? "That day is over. Choose a later one." : d > t + 3660 ? "That is more than ten years away. Check the year." : ""; if (bad) { err.textContent = bad; err.hidden = false; i.focus(); } else put(d); };
    return el("div.rv-date", {}, el("label", { for: "rv-date" }, "When is the exam?"), el("div", {}, i, b("Use this date", go, ".small"), b("No date", () => put(null))), err);
  }
  function plan(s, t) {
    const n = s.cards.filter((c) => !c.p).length; if (!dated(s)) return [el("p", {}, `${plural(n, "card")}, no date. Up to 10 new cards a day.`)];
    const left = s.exam - t; if (!left) return [el("p", {}, `${plural(n, "card")}. The exam is today.`)];
    const v = ahead(s, t, Math.min(120, left), 5), busy = v.filter(Boolean), av = Math.round(busy.reduce((x, y) => x + y, 0) / (busy.length || 1)), out = [el("p", {}, `${plural(n, "card")}, ${plural(left, "day")}, exam on ${nice(s.exam)}.${av ? ` About ${plural(av, "card")} a day, ${mins(av)}.` : ""}`)];
    const fresh = s.cards.filter((c) => !c.p && c.l == null); if (fresh.length / left < 25) return out;
    const missed = fresh.filter((c) => c.w), some = missed.length && missed.length < fresh.length ? missed : fresh.slice(0, Math.max(15, Math.min(30, 15 * left))); if (some.length === fresh.length) return out;
    const ids = new Set(some.map((c) => c.id)); out.push(el("div.note", {}, el("p", {}, `${plural(fresh.length, "new card")} in ${plural(left, "day")} is a lot. Start with the ${some === missed ? `${say(some.length)} you missed in the quiz` : `first ${say(some.length)}`}?`), el("p.acts", {}, b(`Start with ${say(some.length)}`, () => { if (!wrong(inSet(id, (x) => { for (const c of x.cards) if (c.l == null && !ids.has(c.id)) c.p = 1; }))) begin(); else draw(true); }))));
    return out;
  }
  async function calendar(s, t) {
    const i = el("input", { type: "time", id: "rv-time", value: "18:00" }), n = Math.max(1, Math.min(365, dated(s) ? s.exam - t : 30)), v = ahead(s, t, Math.min(60, n), 5), m = Math.max(10, Math.ceil(v.reduce((x, y) => x + y, 0) / v.length / 3 / 5) * 5);
    const at = await dialog("A time for your cards", el("div.rv-ask", {}, el("label", { for: "rv-time" }, "Every day at"), i, el("p.small", {}, `This makes a file for your calendar with ${m} minutes a day, ${dated(s) ? "until the day before the exam" : "for 30 days"}. This page cannot remind you by itself when it is closed.`)), [{ label: "Make the file", value: () => i.value || false }, { label: "Cancel", ghost: true, value: () => null }]); if (!at) return;
    const { fold, value } = await import("./calendar.js"), day = iso(t).replace(/-/g, ""), title = value(`Study cards: ${s.name}`);
    download(new Blob([["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Study cards//EN", "CALSCALE:GREGORIAN", "BEGIN:VEVENT", `UID:${s.id}-${Date.now()}@study-cards`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, "")}`, `DTSTART:${day}T${at.replace(":", "")}00`, `DURATION:PT${m}M`, `RRULE:FREQ=DAILY;COUNT=${n}`, `SUMMARY:${title}`, "BEGIN:VALARM", "ACTION:DISPLAY", `DESCRIPTION:${title}`, "TRIGGER:PT0M", "END:VALARM", "END:VEVENT", "END:VCALENDAR"].map(fold).join("\r\n") + "\r\n"], { type: "text/calendar" }), `${tidy(s.name)} study times.ics`);
  }
  /* The set */
  function drawHome(s) {
    const t = dayNo(), head = el("h3", { tabindex: "-1", dir: "auto" }, s.name), kids = [head, ...said()], over = dated(s) && s.exam < t, aside = s.cards.filter((c) => c.p).length;
    if (over && !ask) kids.push(el("p", {}, `The exam was ${s.exam === t - 1 ? "yesterday" : "on " + nice(s.exam)}. Keep the cards without a date, or delete them?`), el("p.acts", {}, b("Keep without a date", () => { wrong(inSet(id, (x) => setDate(x, null, dayNo()))); draw(true); }, ".small"), b("Another date", () => { ask = true; draw(true); }), b("Delete the set", remove)));
    else if (s.exam === undefined || ask) kids.push(dateBox(s, t));
    else {
      const d = today(s, t), seen = s.cards.filter((c) => c.l === t && !d.ids.includes(c.id)), ok = seen.filter((c) => c.m !== t).length; kids.push(...plan(s, t));
      if (d.ids.length) kids.push(...(d.waiting ? [el("p", {}, `${plural(d.total, "card")} are waiting. Do ${say(d.ids.length)} today? The rest is spread over the next days.`)] : d.end && d.total > d.ids.length ? [el("p", {}, "The last two days: every card comes once, the hard ones first.")] : []), el("p.acts", {}, b(d.waiting ? `Do ${say(d.ids.length)} today` : `${seen.length ? "Go on" : "Start"}: ${plural(d.ids.length, "card")}`, () => begin(), ""), d.waiting > 0 && b(`Do all ${say(d.total)}`, () => begin(true), ".ghost")));
      else kids.push(el("p.rv-done", { role: "status" }, el("b", {}, "Done for today."), ` ${seen.length ? `${plural(seen.length, "card")}, ${say(ok)} known. ` : ""}${d.end && !d.total ? "Every card is done for the exam." : later(s, t)}`), ...(prev ? [el("p.acts", {}, lastCard())] : []), ...(d.waiting ? [el("p.acts", {}, b(`Do ${say(d.waiting)} more that are waiting`, () => begin(true)))] : []));
      const v = ahead(s, t, 8).slice(1); if (v.some(Boolean)) kids.push(el("ol.rv-week", { "aria-label": "Cards on the next seven days" }, v.map((n, i) => { const x = new Date((t + 1 + i) * 864e5); return el("li", {}, el("b", {}, say(n)), el("span", {}, dayWay === "en-US" ? `${MON[x.getUTCMonth()]} ${x.getUTCDate()}` : `${x.getUTCDate()} ${MON[x.getUTCMonth()]}`)); })));
      if (aside) kids.push(el("p", {}, `${plural(aside, "card")} put aside. `, el("button.lnk", { type: "button", onclick: () => { wrong(inSet(id, (x) => { for (const c of x.cards) delete c.p; })); draw(true); } }, "Bring them in")));
    }
    const rev = el("input", { type: "checkbox", id: "rv-rev", checked: s.rev, onchange: () => { if (wrong(inSet(id, (x) => { x.rev = rev.checked; }))) draw(); } });
    kids.push(el("details.plus", { open: more, ontoggle: (e) => { more = e.target.open; } }, el("summary", {}, "More for this set"), el("p.acts", {}, s.exam !== undefined && !ask && b(dated(s) ? "Change the date" : "Set a date", () => { ask = true; draw(true); $("#rv-date")?.focus(); }), b("Rename", async () => { const n = await nameOf("Rename this set", "Rename", s.name, id); if (n) { wrong(inSet(id, (x) => { x.name = n; })); draw(true); } }), b("Save to a file", () => keep(get(id) || s)), s.exam !== undefined && !over && b("Put it in your calendar", () => calendar(get(id) || s, dayNo())), b("Delete the set", remove)), el("div.fld.ck", {}, el("label", { for: "rv-rev" }, "Ask the other way round", el("small", {}, "The answer first. Good for words of a language.")), rev)),
      el("p.acts", {}, b("Close", close)), el("p.small", {}, `Only in this browser. Clearing it deletes the cards, so save them to a file now and then. The PDF is not kept. Cards made by the page can be wrong: mend them when you see it.`));
    box.replaceChildren(...kids); return head;
  }
  function draw(move) {
    if (!id) return; const s = get(id); if (!s) { run = null; box.replaceChildren(el("p", { tabindex: "-1" }, load() ? "This set is no longer here." : BAD), el("p.acts", {}, b("Close", close))); return; }
    if (run) while (run.q.length && !s.cards.some((c) => c.id === run.q[0] && !known(c, run.day))) { run.q.shift(); open = edit = false; } if (run && !run.q.length) run = null;
    const c = run && s.cards.find((x) => x.id === run.q[0]), at = !c ? drawHome(s) : edit ? drawEdit(s, c) : drawCard(s, c); if (move) focus(at);
  }
  // A change from elsewhere: a card on screen stays, unless it is gone. What is being typed stays too.
  ears.add(() => { if (!id || box.hidden) return; const s = get(id); if (!s || (run ? !s.cards.some((c) => c.id === run.q[0]) : !box.contains(document.activeElement))) draw(); });
  document.addEventListener("visibilitychange", () => { if (!document.hidden) { if (id && !run && !box.contains(document.activeElement)) draw(); tellAll(); } });
  return { box, close, get id() { return box.isConnected ? id : null; }, show(to, host, { start, onclose } = {}) { if (id !== to || shut !== onclose) { const f = shut; shut = null; if (id && f && f !== onclose) f(); } if (id !== to) { run = prev = null; ask = more = false; note = ""; } id = to; shut = onclose || null; host.append(box); box.hidden = false; tellAll(); if (start && !run) begin(); else draw(true); } };
})();

/* ---------- For the deck in ai.js ---------- */
/** d: {f the PDF, cards its list, missed() cards missed in the quiz, changed() draw the deck again, back() leave "Learn for a date"} -> {box, bar, open(), shut(), edited()} */
export function keeper(d) {
  let id = null; const box = el("div", { hidden: true }), bar = el("p.acts"), msg = el("p.small", { role: "status" });
  const store = (name) => {
    for (const c of d.cards) c.id ||= uid(); const miss = d.missed(), it = { id: uid(), file: d.f.name, from: dayNo(), rev: false, cards: d.cards.map((c) => ({ ...card({ q: c.q, a: c.a, n: c.n, id: c.id }), w: miss.has(c) ? 1 : 0 })) };
    const e = change((l) => { it.name = free(l, name); l.unshift(it); }, d.cards.length * 60); if (e) { msg.className = "bad"; msg.textContent = e; return false; } id = it.id; files.set(id, d.f); msg.className = "small"; msg.textContent = ""; draw(); return it.name;
  };
  const draw = () => { const s = id && get(id); if (id && !s) id = null; bar.replaceChildren(s ? el("span.small", {}, `Kept in this browser as ${quo(s.name)}. The PDF is not kept.`) : button("Keep these cards in this browser", async () => { const n = await nameOf("Keep these cards", "Keep", free(load() || [], stem(d.f.name).slice(0, 80))); if (n) store(n); })); };
  // The list under the deck and the kept set are the same cards. Changes go both ways.
  const pull = () => { if (!bar.isConnected) return ears.delete(pull); const s = id && get(id); if (s) { let n = 0; for (const c of d.cards) { const k = s.cards.find((x) => x.id === c.id); if (k && (k.q !== c.q || k.a !== c.a)) { c.q = k.q; c.a = k.a; n++; } } for (let i = d.cards.length; i--; ) if (!s.cards.some((x) => x.id === d.cards[i].id)) { d.cards.splice(i, 1); n++; } if (n) d.changed(); } draw(); };
  setTimeout(() => { ears.add(pull); tellAll(); }); draw();
  return { box, bar: el("div", {}, bar, msg),
    open() { if (!id) { const n = store(stem(d.f.name).slice(0, 80)); if (!n) return d.back(); } else if (d.missed().size) inSet(id, (s) => { for (const c of d.missed()) { const k = s.cards.find((x) => x.id === c.id); if (k && k.l == null) k.w = 1; } }); box.hidden = false; view.show(id, box, { onclose: d.back }); },
    shut() { box.hidden = true; if (box.contains(view.box)) view.close(); },
    edited() { if (!id) return; if (!d.cards.length) return this.shut(); const e = inSet(id, (s) => { const by = new Map(d.cards.map((c) => [c.id, c])); s.cards = s.cards.filter((c) => by.has(c.id)); for (const c of s.cards) { c.q = by.get(c.id).q; c.a = by.get(c.id).a; } }); if (e && e !== "gone") { msg.className = "bad"; msg.textContent = e; } } };
}

/* ---------- Above the tool: your cards ---------- */
const root = $("#tool");
if (root?.dataset.tool === "flashcards-from-pdf") {
  const top = el("section.plate.work.rv-shelf", { "aria-label": "Your cards", hidden: true }), list = el("div"), host = el("div"), err = el("p.bad", { role: "alert", hidden: true }), pick = el("input.vh", { type: "file", accept: ".json,application/json", tabindex: "-1", "aria-hidden": "true" }), below = el("p.rv-below", {}, "Cards from another device? ", el("button.lnk", { type: "button", onclick: () => pick.click() }, "Open a saved set"), pick); let all = false, sig = "";
  pick.onchange = async () => {
    const f = pick.files[0]; pick.value = ""; if (!f) return; let v = null; try { v = f.size < 6e6 ? read(JSON.parse(await f.text())) : null; } catch {} v = v?.filter((s) => s.cards.length); err.hidden = true;
    const bad = !v?.length ? `${quo(f.name)} is not a saved set of cards. Choose a file that was saved here with “Save to a file”.` : change((l) => { for (const s of v) { if (l.some((x) => x.id === s.id)) s.id = uid(); s.name = free(l, s.name); l.push(s); } }); if (bad) { err.textContent = bad; err.hidden = false; return; }
    toast(`${v.length === 1 ? quo(v[0].name) + " is" : plural(v.length, "set") + " are"} now kept in this browser.`); if (v.length === 1) { view.show(v[0].id, host); top.scrollIntoView({ block: "nearest" }); }
  };
  const draw = () => {
    const l = load(), t = dayNo(), v = (l || []).map((s) => ({ s, ...status(s, t) })).sort((a, b) => !!b.n - !!a.n), next = JSON.stringify([l && v.map((x) => [x.s.id, x.s.name, x.n, x.t]), gone.map((s) => s.id), all, view.id]); if (next === sig) return; sig = next; const had = list.contains(document.activeElement) && document.activeElement.dataset.f;
    top.hidden = l && !v.length && !gone.length; const some = all || v.length <= 5 ? v : v.slice(0, 4), go = (x, start) => view.show(x.s.id, host, { start });
    list.replaceChildren(...(v.length || !l ? [el("h2", {}, "Your cards")] : []), ...(l ? [] : [el("p.bad", {}, BAD)]), el("ul.rv-sets", {}, some.map((x) => el("li", {}, el("div", {}, el("b", {}, el("bdi", {}, x.s.name), x.n ? `: ${plural(x.n, "card")} today` : ""), el("span", {}, x.t)), x.s.id === view.id ? el("em", {}, "✓ Open") : el("span.rv-do", {}, x.n && button("Start", () => go(x, true), ".small", { "data-f": x.s.id, "aria-label": `Start ${x.s.name}` }), button("Open", () => go(x), ".ghost.small", { "data-f": x.n ? "o" + x.s.id : x.s.id, "aria-label": `Open ${x.s.name}` }))))),
      v.length > some.length || (all && v.length > 5) ? el("p", {}, el("button.lnk", { type: "button", "data-f": "all", "aria-expanded": String(all), onclick: () => { all = !all; draw(); } }, all ? "Show fewer" : `Show all ${say(v.length)}`)) : "",
      ...gone.map((s) => el("p.rv-gone", {}, el("span", {}, `${quo(s.name)} was deleted.`), el("button.lnk", { type: "button", onclick: () => { const e = change((l) => { if (!l.some((x) => x.id === s.id)) { s.name = free(l, s.name); l.unshift(s); } }); err.textContent = e; err.hidden = !e; if (!e) { gone.splice(gone.indexOf(s), 1); draw(); } } }, "Bring it back"))));
    if (had) list.querySelector(`[data-f="${had}"]`)?.focus();
  };
  top.append(list, host); root.before(top); root.after(below, err); ears.add(draw); draw();
  new MutationObserver(() => { if (sig && !view.box.isConnected) draw(); }).observe(root, { childList: true, subtree: true }); // new cards take the place of the deck and the view in it
}
