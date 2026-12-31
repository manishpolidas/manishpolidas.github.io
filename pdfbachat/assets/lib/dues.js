// Customer dues book: what each customer took and paid, with a statement for any of them. Kept in localStorage under pb-dues, on this device only.
// Money is whole paise, or the smallest part of the currency of the book. Entries are only ever added: a correction is a new entry that names the old one, which then shows crossed out and no longer counts.
// The receipt book (receipt.js) keeps its receipts in the same book as "rec", so one backup holds both. "rec" is only there once a receipt was given.
// "cur" is the one currency of the book. A book with records and no "cur" is in rupees, as every book was before there was a choice, and it stays as it is.
// "rem" is only there once the person noted that a payment reminder (remind.js) was sent: [{id, who, d: day, t: 1 first, 2 second, 3 last, of: entries, or nothing for the balance}].
import { L, FAM, el, out, savePdf, stdFont, encodable, textPic, toBytes, download, plural, tick, PAPERS, paperOf, paperSize, UserError } from "./core.js";
import { field, meter, results, lead, took, dialog, toast, busy } from "./ui.js";
import { button, paperPick, BASE } from "./kit.js";
import { wordsOver, allow } from "./unseen.js";
import { purse, recount, currencies, usual, known } from "./currency.js";

export const REMIND = 20;
const KEY = "pb-dues", APP = "pb-dues", MAX = 1e11, SHOW = 100, ROWS = 30, wait = (ms) => new Promise((r) => setTimeout(r, ms));
/** kind: [name, what it does to the due]. x only crosses out. */
const KIND = { g: ["Took goods", 1], p: ["Paid", -1], o: ["Old balance", 1], a: ["Paid in advance", -1], x: ["Crossed out", 0] };
export const [ID, WHO, DATE, SORT, PAISE, NOTE, FIX] = [0, 1, 2, 3, 4, 5, 6]; // an entry is a short list, so that 20,000 of them stay small

/* ---------- Money, dates and names ---------- */
/** What was typed -> {n: paise} or {bad: why}. Nothing is guessed: odd commas and a third decimal are asked about. */
export function money(s) {
  s = String(s ?? "").normalize("NFKC").replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).trim().replace(/^(₹|rs\.?|inr)\s*/i, "").replace(/\s*(\/-|\/=|rs\.?|₹|rupees?)$/i, "");
  if (!s) return { bad: "Type the amount." }; if (/^[-−–]/.test(s)) return { bad: "Type the amount without a minus sign." };
  const m = /^([\d,]*)(?:\.(\d*))?$/.exec(s); if (!m || !/\d/.test(s)) return { bad: "Type the amount in numbers, such as 250 or 99.50." };
  if (m[1].includes(",") && !/^\d{1,3}(,\d{2,3})*,\d{3}$/.test(m[1])) return { bad: "Check the comma in the amount. Use a dot for paise, such as 99.50." };
  if ((m[2] || "").length > 2) return { bad: "Paise can have only two digits after the dot." };
  const r = m[1].replace(/,/g, "").replace(/^0+(?=\d)/, ""); if (r.length > 9) return { bad: "That amount is too large for one entry." };
  const n = +(r || 0) * 100 + +(m[2] || "").padEnd(2, "0"); return n > 0 ? { n } : { bad: "The amount should be more than zero." };
}
const parts = (p) => { p = Math.abs(p); return [Math.floor(p / 100).toLocaleString("en-IN"), String(p % 100).padStart(2, "0")]; };
export const inr = (p) => { const [r, q] = parts(p); return "₹" + r + (q === "00" ? "" : "." + q); }, plain = (p) => (p < 0 ? "-" : "") + parts(p).join(".");
export const typed = (p) => (p % 100 ? (p / 100).toFixed(2) : String(p / 100));
const RS = { code: "INR", name: "rupees", sign: "₹", tag: "Rs", dec: 2, money, plain, show: inr, typed, cell: plain, full: (p) => "₹" + parts(p).join("."), paper: (p) => "Rs " + plain(Math.abs(p)) };
/** How amounts are read and shown in one currency, see currency.js. */
export const purseOf = (c) => (!c || c === "INR" ? RS : purse(c));
export const iso = (d) => new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10), today = () => iso(new Date());
const real = (s) => typeof s === "string" && /^\d{4}-\d\d-\d\d$/.test(s) && !isNaN(new Date(s)) && new Date(s).toISOString().slice(0, 10) === s;
export const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), nice = (s) => { const [y, m, d] = s.split("-"); return `${+d} ${MON[m - 1]} ${y}`; };
export const dateBad = (s) => (!s ? "Choose the date." : !real(s) || s < "1950" ? "Check the date." : s > today() ? "That date is after today." : "");
export const flat = (s) => String(s).normalize("NFC").toLowerCase().replace(/\s+/g, " ").trim(), tidy = (s, n) => String(s).replace(/\s+/g, " ").trim().slice(0, n);
/** Ids carry the time they were made, so they also sort by it. */
let last = 0; export const stamp = (after = 0) => (last = Math.max(Date.now(), last + 1, after + 1)).toString(36).padStart(8, "0") + Math.random().toString(36).slice(2, 7).padEnd(5, "0"), when = (id) => parseInt(id.slice(0, 8), 36);

/* ---------- The book ---------- */
const empty = () => ({ app: APP, v: 1, shop: { name: "", addr: "" }, people: [], log: [], back: 0 });
const full = (v) => !!(v.people.length || v.log.length || v.rec?.length), curOf = (v) => v.cur || (full(v) ? "INR" : usual());
const total = (v) => [...(v.cur && v.cur !== "INR" ? [v.cur] : []), v.people.length, v.log.length, v.log.reduce((a, e) => (a + e[PAISE]) % 1e12, 0), ...(v.rec ? [v.rec.length, v.rec.reduce((a, r) => (a + r.n) % 1e12, 0)] : [])];
/** Receipts of two copies of the book as one list, oldest first. A receipt is never lost here: its number was given to somebody. */
const join = (a, b) => { const m = new Map(); for (const r of [...(a || []), ...(b || [])]) if (!(m.get(r.id)?.at > r.at)) m.set(r.id, r); return [...m.values()].sort((x, y) => (x.id < y.id ? -1 : 1)); };
/** Notes of reminders that were sent. One that cannot be read is passed over: it is no reason to refuse the book. */
export const rems = (v) => (Array.isArray(v.rem) ? v.rem.filter((x) => x && typeof x.id === "string" && typeof x.who === "string" && real(x.d) && [1, 2, 3].includes(x.t) && (x.of === undefined || Array.isArray(x.of))) : []);
/** How many receipts cannot be read. x: when it was cancelled. due: the payment in the log it was given for. */
const oddRec = (l) => { const s = (...x) => x.every((t) => typeof t === "string"), had = new Set(); return l.filter((r) => { const ok = r && s(r.id, r.name, r.why, r.by, r.ref, r.date) && /^[0-9a-z]{13}$/.test(r.id) && !had.has(r.id) && Number.isSafeInteger(r.no) && r.no > 0 && r.name.trim() && Number.isSafeInteger(r.n) && r.n > 0 && r.n < MAX && real(r.date) && r.from && s(r.from.name, r.from.addr) && Number.isFinite(r.at) && (r.x == null || Number.isFinite(r.x)) && (r.due == null || s(r.due)); if (ok) had.add(r.id); return !ok; }).length; };
/** Why this is not a sound book, or "". Used on storage, on backups, and by “Clear this browser”. */
export function wrong(v) {
  if (!v || typeof v !== "object" || v.app !== APP || !Array.isArray(v.people) || !Array.isArray(v.log)) return "This is not a backup of a dues book.";
  if (v.v !== 1) return "This was saved by a newer copy of this page. Reload the page and try again.";
  if (v.cur !== undefined && !known(v.cur)) return "This book is in a currency that this page does not know. Reload the page and try again.";
  const who = new Set(), seen = new Map(), str = (x) => typeof x === "string"; let n = 0;
  if (!v.shop || !str(v.shop.name) || !str(v.shop.addr) || !Number.isFinite(v.back)) return "This backup is damaged: the shop details cannot be read.";
  for (const p of v.people) { if (!p || !str(p.id) || !p.id || who.has(p.id) || !str(p.name) || !p.name.trim() || !str(p.phone) || !Number.isFinite(p.at)) n++; else who.add(p.id); }
  if (n) return `This backup is damaged: ${plural(n, "customer")} cannot be read.`;
  for (const e of v.log) {
    const ok = Array.isArray(e) && str(e[ID]) && /^[0-9a-z]{13}$/.test(e[ID]) && !seen.has(e[ID]) && who.has(e[WHO]) && real(e[DATE]) && Object.hasOwn(KIND, e[SORT]) && Number.isSafeInteger(e[PAISE]) && (e[SORT] === "x" ? e[PAISE] === 0 && e[FIX] : e[PAISE] > 0 && e[PAISE] < MAX) && str(e[NOTE]) && (e[FIX] == null || seen.get(e[FIX]) === e[WHO]);
    if (ok) seen.set(e[ID], e[WHO]); else n++;
  }
  if (!n && v.rec !== undefined) { const k = Array.isArray(v.rec) ? oddRec(v.rec) : 1; if (k) return `This backup is damaged: ${plural(k, "receipt")} cannot be read.`; }
  return n ? `This backup is damaged: ${n === 1 ? "1 entry" : n.toLocaleString("en-IN") + " entries"} cannot be read.` : "";
}
export const fits = (v) => !wrong(v);
/** Who owes what. Of all the versions of one entry only the newest counts, so two corrections of it from two tabs cannot both add up. */
export function tally(v) {
  const root = new Map(), win = new Map(), ids = new Map(), per = new Map(v.people.map((p) => [p.id, { p, list: [], bal: 0, day: "" }]));
  for (const e of v.log) { ids.set(e[ID], e); const r = e[FIX] ? root.get(e[FIX]) : e[ID]; root.set(e[ID], r); const w = win.get(r); if (!w || e[ID] > w[ID]) win.set(r, e); per.get(e[WHO]).list.push(e); }
  const newest = (e) => win.get(root.get(e[ID])), live = (e) => newest(e) === e && e[SORT] !== "x"; let due = 0, extra = 0, owed = 0;
  for (const c of per.values()) { for (const e of c.list) if (live(e)) { c.bal += KIND[e[SORT]][1] * e[PAISE]; if (e[DATE] > c.day) c.day = e[DATE]; } if (c.bal > 0) due += c.bal; else if (c.bal < 0) { owed -= c.bal; extra++; } }
  const key = (e) => e[DATE] + (/[oa]/.test(e[SORT]) ? 0 : 1) + root.get(e[ID]) + e[ID];
  /** One customer, oldest first: [{e, live, bal after it, newest: the entry that took its place}] */
  const lines = (id) => { let b = 0; return (per.get(id)?.list || []).filter((e) => e[SORT] !== "x").map((e) => [key(e), e]).sort((x, y) => (x[0] < y[0] ? -1 : 1)).map(([, e]) => { const l = live(e); if (l) b += KIND[e[SORT]][1] * e[PAISE]; return { e, live: l, bal: b, newest: newest(e) }; }); };
  return { ids, per, live, lines, due, owed, extra };
}
/** The book with the same numbers in another currency, or null when one of them cannot be written there. */
function recoin(v, to) {
  const from = curOf(v); let ok = true; const f = (n) => { const r = recount(n, from, to); if (r == null) ok = false; return r; }, r = { ...v, cur: to, log: v.log.map((e) => e.map((x, i) => (i === PAISE ? f(x) : x))) }; if (v.rec) r.rec = v.rec.map((x) => ({ ...x, n: f(x.n) })); return ok ? r : null;
}
/** A change with amounts says in cu which currency they are in. In a book that has another one by now it has no place. */
const off = (v, c) => !!c.cu && c.cu !== curOf(v);
/* A change is {people, log, rec, rem, unrem, drop, shop, back, cu}, {cur} or {book}. It is put on top of whatever is stored at that moment, never saved as a whole old copy. */
function apply(v, c) {
  if (c.cur) return recoin(v, c.cur) || v; const r = put(v, c), was = curOf(v); if (!c.book && curOf(r) !== was) r.cur = was; return r; // the first record settles the currency, and a book that was emptied keeps it
}
function put(v, c) {
  if (c.book) return c.exact || !v.rec ? c.book : { ...c.book, rec: join(v.rec, c.book.rec) }; const r = { ...v }; if (c.rec) r.rec = join(v.rec, c.rec);
  if (c.drop) { r.people = r.people.filter((p) => p.id !== c.drop); r.log = r.log.filter((e) => e[WHO] !== c.drop); }
  if (c.rem || c.unrem || (c.drop && r.rem)) { const l = rems(v).filter((x) => x.id !== c.unrem && x.who !== c.drop), has = new Set(l.map((x) => x.id)); r.rem = l.concat((c.rem || []).filter((x) => !has.has(x.id))); if (!r.rem.length) delete r.rem; }
  if (c.people) { const m = new Map(r.people.map((p) => [p.id, p])); for (const p of c.people) if (!(m.get(p.id)?.at > p.at)) m.set(p.id, p); r.people = [...m.values()]; }
  if (c.log) { const has = new Set(r.log.map((e) => e[ID])); r.log = r.log.concat(c.log.filter((e) => !has.has(e[ID]))); }
  if (c.shop) r.shop = c.shop; if (c.paper) r.paper = c.paper; if (c.back) r.back = Math.max(r.back, c.back); return r;
}
const holds = (v, t, c) => c.book || ((!c.people || c.people.every((p) => t.per.get(p.id)?.p.at >= p.at)) && (!c.log || c.log.every((e) => t.ids.has(e[ID]))) && (!c.drop || !t.per.has(c.drop)) && (!c.back || v.back >= c.back) && (!c.rem || c.rem.every((x) => rems(v).some((y) => y.id === x.id))) && (!c.rec || c.rec.every((r) => v.rec?.some((q) => q.id === r.id && q.at >= r.at))));
const homeless = (t, c) => c.rem?.some((x) => !t.per.has(x.who) && !c.people?.some((p) => p.id === x.who)) || c.log?.some((e) => (!t.per.has(e[WHO]) && !c.people?.some((p) => p.id === e[WHO])) || (e[FIX] && !t.ids.has(e[FIX]) && !c.log.some((x) => x[ID] === e[FIX])));

/** Keeps the book in step with storage. changed(why) runs after anything moved. */
export function keeper(changed) {
  let S = empty(), T = tally(S), raw = null, held = [], mine = [], state = ""; // state: "" | unread | lost | blocked. held: changes storage would not take, still on the screen
  const set = (v) => { S = v; T = tally(v); }, read = () => localStorage.getItem(KEY);
  /** Takes in what another tab saved. */
  function sync() {
    let now; try { now = read(); } catch { if (state !== "blocked") { state = "blocked"; return true; } return false; }
    if (now === raw && state !== "blocked") return false; if (state === "blocked") state = "";
    if (now == null) { if (raw != null && (S.people.length || S.rec)) state = "lost"; raw = null; return true; }
    let v; try { v = JSON.parse(now); } catch {} raw = now;
    if (wrong(v)) { state = "unread"; return true; }
    state = ""; for (const c of held) { if (!homeless(tally(v), c) && !off(v, c)) v = apply(v, c); } set(v); return true;
  }
  /** Writes and reads back. false: storage did not take it. */
  function write(v) { const s = JSON.stringify({ ...v, chk: total(v) }); try { localStorage.setItem(KEY, s); if (read() !== s) return false; raw = s; return true; } catch { return false; } }
  /** One tab at a time. The short wait lets the others see the new copy before they write. */
  async function alone(fn) {
    let r, ran = false; const once = async () => { ran = true; r = fn(); await wait(30); };
    try { if (navigator.locks) await navigator.locks.request(KEY, { signal: AbortSignal.timeout(3000) }, once); } catch {}
    if (!ran) await once(); return r;
  }
  /** Returns "" when saved, "held" when it is only on this page, or a sentence when it was refused and nothing changed. */
  async function commit(c, guard) {
    if ((c.log || c.rec) && !c.cu) c = { ...c, cu: curOf(S) };
    if (c.unrem && held.some((h) => h.rem?.some((x) => x.id === c.unrem))) { held = held.filter((h) => !h.rem?.some((x) => x.id === c.unrem)); set(apply(S, c)); changed(); return ""; } // it was never saved
    const r = await alone(() => {
      sync(); if (state === "unread" && !c.book) return "The book kept in this browser could not be read, so nothing was added.";
      if (homeless(T, c)) return "This customer was deleted in another tab, so nothing was added."; if (off(S, c)) return "The currency of this book was changed in another tab, so nothing was added. Look at the amount again."; const why = guard?.(S, T); if (why) return why;
      if (c.book) held = []; set(apply(S, c)); if (state !== "lost" || c.book) { if (write(S)) { held = []; state = ""; return ""; } }
      if (c.book) held = [{ ...c }]; else held.push(c); return "held";
    });
    if (r && r !== "held") { changed(); return r; }
    const ids = new Set([c.drop, ...(c.people || []).map((p) => p.id)].filter(Boolean)); mine = c.book ? [] : mine.filter((x) => !(c.drop || c.people) || !(ids.has(x.c.drop) || x.c.people?.some((p) => ids.has(p.id)) || x.c.log?.some((e) => ids.has(e[WHO])) || x.c.rem?.some((e) => ids.has(e.who))));
    if (c.unrem) mine = mine.filter((x) => !x.c.rem?.some((y) => y.id === c.unrem)); // taken back, so it is not put back again
    if (!r) { mine.push({ c, t: Date.now() }); setTimeout(look, 700); } changed(); return r;
  }
  /** After a change elsewhere: takes it in, and puts back anything of ours that the other tab wrote over in the same moment. */
  async function look() {
    const moved = sync(); mine = mine.filter((x) => Date.now() - x.t < 3000);
    if (!state && !held.length) { const gone = mine.filter((x) => !holds(S, T, x.c)); if (gone.length) await alone(() => { sync(); let v = S; for (const { c } of gone) if (!homeless(tally(v), c) && !off(v, c)) v = apply(v, c); if (v !== S) { set(v); if (!write(v)) held.push(...gone.map((x) => x.c)); } }); if (gone.length) return changed(); }
    if (moved) changed();
  }
  sync(); addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) look(); }); addEventListener("pageshow", look); document.addEventListener("visibilitychange", () => { if (!document.hidden) look(); });
  return {
    get v() { return S; }, get t() { return T; }, get state() { return state; }, get held() { return held; }, get raw() { return raw; }, get cur() { return curOf(S); }, commit, look,
    retry: () => alone(() => { sync(); if (state === "unread" || !write(S)) return false; held = []; state = ""; return true; }).then((r) => { changed(); return r; }),
    fresh() { held = []; mine = []; state = ""; set(empty()); changed(); },
  };
}

/* ---------- Backup, restore and trouble, for the dues book and the receipt book ---------- */
/** o: {file: what a backup is called, no: says why a restore was refused, done: after one, box: where trouble is told, what: "dues book", pick: asks for a backup file, empty: before starting empty, words: how unsaved changes are named} */
export function vault(B, o) {
  const small = (t, fn) => button(t, fn);
  async function backup() {
    await B.commit({ back: Date.now() }, () => B.state === "unread" && "The book could not be read, so there is nothing to back up."); if (B.state === "unread") return;
    const name = `${o.file}-${today()}.json`; download(new Blob([JSON.stringify({ ...B.v, chk: total(B.v) })], { type: "application/json" }), name); toast(`Backup made: ${name}. Check that it is in your Downloads, and keep a copy on another device.`);
  }
  const tell = (v) => { const t = tally(v), d = v.log.length ? v.log.reduce((a, e) => (e[ID] > a ? e[ID] : a), "") : ""; return `${plural(v.people.length, "customer")}, ${v.log.length === 1 ? "1 entry" : v.log.length.toLocaleString("en-IN") + " entries"}, ${purseOf(curOf(v)).show(t.due)} to collect` + (d ? `, last entry made on ${nice(iso(new Date(when(d))))}` : "") + (v.rec ? `, ${plural(v.rec.length, "receipt")}` : ""); };
  async function restore(f) {
    o.no(""); let v; try { v = JSON.parse((await f.text()).replace(/^\ufeff/, "")); } catch { return o.no(`“${f.name}” is not a backup, or it is cut short. Nothing was changed.`); }
    const why = wrong(v); if (why) return o.no(why + " Nothing was changed."); B.look();
    const here = B.v, any = B.state === "unread" || here.people.length > 0 || !!here.rec, odd = v.chk && String(v.chk) !== String(total(v)), less = any && (v.log.length < here.log.length || v.people.length < here.people.length), has = new Set((v.rec || []).map((r) => r.id)), stay = (here.rec || []).filter((r) => !has.has(r.id)).length, clash = (s) => curOf(s) !== curOf(v) && s.rec?.some((r) => !v.rec?.some((x) => x.id === r.id && x.at >= r.at)) && `The backup is in ${purseOf(curOf(v)).name} and this book is in ${purseOf(curOf(s)).name}. Receipts given here are never dropped, and a book has only one currency, so the two cannot be put together. Open the backup in another browser instead. Nothing was changed.`;
    if (B.state !== "unread" && clash(here)) return o.no(clash(here));
    delete v.chk;
    if (any || odd) { const y = await dialog("Replace the book in this browser?", el("div", {}, el("p", {}, el("b", {}, "In this browser: "), B.state === "unread" ? "a book that could not be read" : tell(here) + "."), el("p", {}, el("b", {}, "In the backup: "), tell(v) + "."), less && el("p.bad", {}, "The backup has less in it than this browser."), odd && el("p.bad", {}, "The totals in this file do not match its entries. It may have been changed after it was saved."), any && el("p", {}, "The backup takes the place of everything here. The two are not joined."), stay > 0 && el("p", {}, `Receipts are the exception. ${stay === 1 ? "1 receipt here is not in the backup, and it stays" : `${stay} receipts here are not in the backup, and they stay`}, so that no number is given twice.`)), [{ label: "Replace", value: () => "yes" }, ...(any && B.state !== "unread" ? [{ label: "Back up this one first", ghost: true, value: () => "first" }] : []), { label: "Cancel", ghost: true }]); if (!y) return; if (y === "first") { await backup(); return restore(f); } }
    const was = B.v, r = await B.commit({ book: { ...empty(), ...v } }, (s) => B.state !== "unread" && clash(s)), now = B.v; if (r && r !== "held") return o.no(r); o.done(); toast(`${r ? "Opened, but not saved" : "Backup restored"}: ${tell(B.v)}.`, any && { label: "Undo", run: async () => { if (B.v !== now) return toast("The book has changed since, so this cannot be undone."); await B.commit({ book: was, exact: true }); toast("Your earlier book is back."); } });
  }
  /** The one currency of the book. A change with records inside is asked about, and no amount is ever worked out anew. */
  const coinE = el("p.bad", { role: "alert", hidden: true }), no = (t) => { coinE.textContent = t; coinE.hidden = !t; if (t) coinE.scrollIntoView({ block: "center" }); };
  const coin = el("select", { onchange: recur }, currencies().map(([c, n]) => el("option", { value: c }, n)));
  async function recur() {
    const to = coin.value, v = B.v, was = B.cur, C = purseOf(was), D = purseOf(to), said = [v.people.length && plural(v.people.length, "customer"), v.log.length && plural(v.log.length, "entry").replace(/entrys$/, "entries"), v.rec?.length && plural(v.rec.length, "receipt")].filter(Boolean), n = v.log.find((e) => e[PAISE])?.[PAISE] || v.rec?.[0]?.n; coin.value = was; no(""); if (to === was) return;
    const cannot = (s) => !recoin(s, to) && `Some amounts in this book cannot be written in ${D.name}, so it stays in ${C.name}. Nothing was changed.`; if (cannot(v)) return no(cannot(v));
    if (full(v)) { const y = await dialog(`Change this book to ${D.name}?`, el("div", {}, el("p", {}, `This book has ${said.length > 1 ? said.slice(0, -1).join(", ") + " and " + said.at(-1) : said[0]} in ${C.name}.`), el("p", {}, `Nothing is converted. Every number stays and only the currency changes${n ? `, so ${C.show(n)} becomes ${D.show(recount(n, was, to))}` : ""}.${v.rec?.length ? ` A receipt you print again then says ${D.name} too.` : ""}`), el("p", {}, `Do this only if the amounts were in ${D.name} all along.`)), [{ label: `Change to ${D.name}`, value: () => "yes" }, { label: "Back up first", ghost: true, value: () => "first" }, { label: `Keep ${C.name}`, ghost: true }]); if (!y) return; if (y === "first") { await backup(); coin.value = to; return recur(); } }
    const r = await B.commit({ cur: to }, (s) => (curOf(s) !== was ? "The currency was changed in another tab just now. Nothing was changed here." : cannot(s))); if (r && r !== "held") return no(r);
    if (full(v)) toast(`The book is now in ${D.name}.${r ? " Not saved yet." : ""}`, { label: "Undo", run: async () => { const x = await B.commit({ cur: was }, (s) => (curOf(s) !== to || !recoin(s, was)) && "x"); toast(x && x !== "held" ? "The book has changed since, so this cannot be undone." : `The book is in ${C.name} again.`); } });
  }
  /** Says it on top of the page when the book cannot be read, was removed, or is not being saved. */
  function alarm() {
    coin.value = B.cur; coin.disabled = B.state === "unread";
    const has = B.v.people.length > 0 || !!B.v.rec, h = B.held.reduce((a, c) => a + (c[o.key]?.length || 0), 0), [one, many] = o.words;
    const [t, ...bs] = B.state === "unread" ? [`The ${o.what} kept in this browser could not be read. Nothing in it was changed, and nothing can be added until it is replaced.`, small("Save what is there as a file", () => download(new Blob([B.raw], { type: "application/json" }), "dues-book-unread.json")), small("Restore a backup", o.pick)]
      : B.state === "lost" ? [`The ${o.what} was removed from this browser in another tab. What you see is now only on this page.`, small("Save a backup", backup), small("Keep this book", async () => { if (!(await B.retry())) toast("This page has stopped saving. Save a backup, then reload the page."); }), small("Start empty", () => { o.empty?.(); B.fresh(); })]
      : B.held.length || B.state === "blocked" ? [B.held.length ? `Not saved. This browser’s storage is full or turned off. ${h ? `The last ${h === 1 ? `${one} is` : `${h} ${many} are`}` : "Your last change is"} only on this page and will be lost when you close it.` : "This browser is not keeping data, so a book made here will be lost when you close the page.", has && small("Save a backup", backup), small("Try again", async () => { if (await B.retry()) toast("Saved."); else toast("Still not saved."); })] : [""];
    o.box.hidden = !t; if (o.box.dataset.t !== t) { o.box.dataset.t = t; o.box.replaceChildren(...(t ? [el("p", {}, t), el("p.acts", {}, bs.filter(Boolean))] : [])); }
  }
  addEventListener("beforeunload", (e) => { if (B.held.length || (B.state === "lost" && (B.v.people.length || B.v.rec))) e.preventDefault(); });
  return { backup, restore, alarm, coin, coinE };
}
export const ago = (t) => { const d = Math.round((new Date(today()) - new Date(iso(new Date(t)))) / 864e5); return d <= 0 ? "today" : d === 1 ? "yesterday" : `${d} days ago`; };
/** Can this device print a PDF from inside the page? If not, the person opens it and prints from there. */
export const byHand = () => navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent)); // an iPad calls itself a Mac
export function printPdf(blob, title) {
  URL.revokeObjectURL(printPdf.u); const u = (printPdf.u = URL.createObjectURL(blob)), fr = el("iframe.du-print", { src: u, title, tabindex: "-1" }); document.querySelector(".du-print")?.remove(); fr.onload = () => setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { toast("Press Preview below, then print from there."); } }, 300); document.body.append(fr);
}

/* ---------- The statement ---------- */
const M = 42, NW = 150;
const f2 = (n) => String(Math.round(n * 100) / 100);
/** o: {shop, person, lines, from, to, crossed, paper, cur}. Every page ends with the balance carried forward and the next one starts with it. */
async function statement(o, progress) {
  const C = purseOf(o.cur), { plain } = C, [W, H] = paperSize(o.paper), COL = [M + 6, M + 82, W - 203.28, W - 127.28, W - M - 6], P = await L.lib(), doc = await P.PDFDocument.create({ updateMetadata: false }), F = [await stdFont(doc), await stdFont(doc, "sans", true)], pics = new Map(), ruler = el("canvas").getContext("2d"), N = P.PDFName.of.bind(P.PDFName), pages = []; let s = "", y = 0;
  const wide = (t, z, b) => { if (encodable(F[+!!b], t)) return F[+!!b].widthOfTextAtSize(t, z); ruler.font = `${b ? "bold " : ""}${z * 4}px ${FAM.sans[4]}`; return ruler.measureText(t).width / 4; };
  const wrap = (t, max, z, b) => { const r = []; for (const line of String(t).split("\n")) { let l = ""; for (let w of line.trim().split(/\s+/)) { if (l && wide(l + " " + w, z, b) <= max) { l += " " + w; continue; } if (l) r.push(l); while (wide(w, z, b) > max) { const g = [...w]; let k = g.length - 1; while (k > 1 && wide(g.slice(0, k).join(""), z, b) > max) k--; r.push(g.slice(0, k).join("")); w = g.slice(k).join(""); } l = w; } r.push(l); } return r.filter(Boolean); };
  /** Letters the PDF fonts have are written as text. Others, such as Hindi, are a sharp picture with the same words over it unseen, so that they can be found and copied. */
  async function put(t, x, at, { z = 9.5, b = false, right = false, grey = 0 } = {}) {
    if (!t) return 0; const f = +!!b, w = wide(t, z, b), X = right ? x - w : x;
    if (encodable(F[f], t)) { s += `BT ${grey} g /F${f} ${z} Tf ${f2(X)} ${f2(at)} Td ${F[f].encodeText(t)} Tj ET\n`; return w; }
    const k = [z, f, grey, t].join("|"); if (!pics.has(k)) { const q = textPic(t, { size: z, bold: b, color: grey ? "#666666" : "#000000" }), im = await doc.embedPng(await toBytes(q.canvas)); pics.set(k, { ...q, im, n: "I" + pics.size }); }
    const q = pics.get(k); page().use.add(q); const u = await wordsOver(doc, t, { size: z, x: X, y: at, room: q.w, style: b ? "bold" : "", fam: FAM.sans[4] }); s += `q ${f2(q.w)} 0 0 ${f2(q.h)} ${f2(X)} ${f2(at - q.base)} cm /${q.n} Do Q\n${u}`; return w;
  }
  const page = () => pages.at(-1), rule = (at, w = 0.5, g = 0.75, a = M, b = W - M) => (s += `${g} G ${w} w ${f2(a)} ${f2(at)} m ${f2(b)} ${f2(at)} l S\n`), save = () => { if (page()) page().s = s; };
  async function heads() { s += `0.92 g ${M} ${f2(y - 20)} ${f2(W - 2 * M)} 20 re f\n`; for (const [i, t] of ["Date", "Details", "Took goods", "Paid", "Balance"].entries()) await put(t, COL[i], y - 14, { b: 1, right: i > 1 }); y -= 20; }
  async function row(c, { b, dim, lines = [c[1]] } = {}) {
    const h = Math.max(1, lines.length) * 12 + 7, at = y - 13, g = dim ? 0.4 : 0; await put(c[0], COL[0], at, { b, grey: g }); for (const [i, t] of lines.entries()) await put(t, COL[1], at - i * 12, { b, grey: g });
    for (const i of [2, 3, 4]) { const w = await put(c[i], COL[i], at, { b, right: true, grey: g }); if (dim && w) rule(at + 3, 0.8, 0.4, COL[i] - w - 1, COL[i] + 1); } y -= h; rule(y);
  }
  const { shop, person: p } = o, before = o.lines.filter((l) => l.live && o.from && l.e[DATE] < o.from).at(-1)?.bal || 0, use = o.lines.filter((l) => (l.live || o.crossed) && (!o.from || l.e[DATE] >= o.from) && (!o.to || l.e[DATE] <= o.to)), last = o.to && o.to < today() ? o.to : today();
  pages.push({ use: new Set() }); y = H - M - 14;
  for (const t of wrap(shop.name || "", W - 2 * M, 18, 1)) { await put(t, M, y, { z: 18, b: 1 }); y -= 22; } for (const t of wrap(shop.addr || "", W - 2 * M, 10)) { await put(t, M, y, { z: 10 }); y -= 14; }
  if (shop.name || shop.addr) { rule(y + 2, 1.2, 0); y -= 20; }
  await put("Statement of dues", M, y, { z: 15, b: 1 }); await put("Made on " + nice(today()), W - M, y, { right: true }); y -= 22;
  for (const t of wrap(p.name, W - 2 * M, 13, 1)) { await put(t, M, y, { z: 13, b: 1 }); y -= 17; } if (p.phone) { await put("Phone " + p.phone, M, y, { z: 10 }); y -= 14; }
  await put(`${o.from ? `From ${nice(o.from)} to ${nice(last)}` : `Up to ${nice(last)}`}. Amounts are in ${C.name}.`, M, y, { z: 10 }); y -= 12; await heads();
  let bal = before, goods = 0, paid = 0; if (o.from) await row(["", `Balance before ${nice(o.from)}`, "", "", plain(before)], { b: 1 });
  const turn = async () => { await row(["", "Carried forward", plain(goods), plain(paid), plain(bal)], { b: 1 }); save(); pages.push({ use: new Set() }); s = ""; y = H - M - 12; const [t] = wrap(p.name, W - 2 * M - 160, 11, 1); await put(t, M, y, { z: 11, b: 1 }); await put("Statement of dues, continued", W - M, y, { right: true }); y -= 12; await heads(); await row(["", "Brought forward", plain(goods), plain(paid), plain(bal)], { b: 1 }); };
  const foot = M + 26, end = 96;
  for (const [i, l] of use.entries()) {
    const e = l.e, k = KIND[e[SORT]], words = [k[0], !l.live && "crossed out", l.live && e[FIX] && "correction"].filter(Boolean).join(", ") + (e[NOTE] ? ": " + e[NOTE] : ""), ls = wrap(words, NW + 70, 9.5), h = ls.length * 12 + 7;
    if (y - h - 19 - (i === use.length - 1 ? end : 0) < foot) { await turn(); if (pages.length % 4 === 0) { progress?.(i / use.length, `Page ${pages.length}`); await tick(); } }
    if (l.live) { bal += k[1] * e[PAISE]; if (e[SORT] === "g") goods += e[PAISE]; if (e[SORT] === "p") paid += e[PAISE]; }
    const minus = !l.live && k[1] < 0; await row([nice(e[DATE]), "", k[1] > 0 && (e[SORT] === "g" || !l.live) ? plain(e[PAISE]) : "", (e[SORT] === "p" || minus) ? plain(e[PAISE]) : "", l.live ? plain(bal) : ""], { dim: !l.live, lines: ls });
  }
  if (!use.length) await row(["", o.from || o.to ? "No entries between these dates" : "No entries yet", "", "", ""]);
  await row(["", "Total", plain(goods), plain(paid), plain(bal)], { b: 1 }); y -= 26;
  await put(bal > 0 ? `Balance as of ${nice(last)}: ${C.paper(bal)}` : bal < 0 ? `Paid extra as of ${nice(last)}: ${C.paper(bal)}` : `Nothing to pay as of ${nice(last)}`, M, y, { z: 14, b: 1 }); y -= 18;
  if (bal < 0 || before < 0 || use.some((l) => l.live && l.bal < 0)) await put("A minus sign in Balance means the customer has paid extra.", M, y, { z: 9 }); save();
  for (const [i, g] of pages.entries()) {
    s = g.s; await put(`Page ${i + 1} of ${pages.length}`, W - M, M - 8, { z: 9, right: true }); const pg = doc.addPage([W, H]); F.forEach((f, j) => pg.node.setFontDictionary(N("F" + j), f.ref)); for (const q of g.use) pg.node.setXObject(N(q.n), q.im.ref); allow(doc, pg);
    pg.node.set(N("Contents"), doc.context.register(doc.context.flateStream(s)));
  }
  doc.setTitle(`Statement of dues, ${p.name}`); doc.setCreator("PDFBachat"); progress?.(0.98, "Saving"); return { bytes: await savePdf(doc), pages: pages.length, bal, last, shown: use.length };
}

/* ---------- The page ---------- */
function mount(root) {
  const C = () => purseOf(B.cur), inr = (p) => C().show(p), money = (s) => C().money(s), typed = (p) => C().typed(p), owes = (name, b) => (b > 0 ? `${name} owes ${inr(b)}` : b < 0 ? `You owe ${name} ${inr(b)}` : `${name} owes nothing`);
  let at = null, paid = null, all = false, older = false, working = false; const B = keeper(draw), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true });
  const ghost = (t, fn, at) => button(t, fn, ".ghost", at), small = (t, fn, at) => button(t, fn, ".ghost.small", at), wideScreen = matchMedia("(min-width:900px)");
  /* Left: everyone */
  const sum = el("p.du-sum", { role: "status" }), also = el("p.small.du-also"), safe = el("span"), backB = small("Back up", () => backup()), alert = el("div.du-alert", { role: "alert", hidden: true }), warn = el("p.note.du-warn", { hidden: true });
  const q = el("input", { type: "search", "aria-label": "Find a customer", placeholder: "Find a customer", autocomplete: "off", oninput: () => { all = false; people(); } }), hint = el("p.small.du-also"), offer = el("div.du-offer"), list = el("ul.du-list"), more = el("p.acts"), none = el("p.du-none", { role: "status" });
  const sName = el("input", { type: "text", autocomplete: "off", maxlength: "80" }), sAddr = el("textarea", { rows: "2", maxlength: "300" }), put = () => { clearTimeout(put.t); const v = { name: tidy(sName.value, 80), addr: sAddr.value.trim() }; if (v.name !== B.v.shop.name || v.addr !== B.v.shop.addr) B.commit({ shop: v }); };
  for (const i of [sName, sAddr]) { i.addEventListener("input", () => { clearTimeout(put.t); put.t = setTimeout(put, 500); }); i.addEventListener("change", put); }
  const coinAt = el("div"), file = el("input.vh", { type: "file", accept: ".json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = file.files[0]; file.value = ""; if (f) restore(f); } }), said = el("p.bad", { role: "alert", hidden: true });
  const shop = el("details.plus", {}, el("summary", {}, "Shop details, currency and restore"), field("Shop name", sName, "Printed on statements"), field("Address and phone", sAddr), coinAt, el("p.acts", {}, small("Restore a backup", () => file.click()), file), said);
  const left = el("section.step.du-left", {}, el("h2.vh", {}, "All customers"), sum, also, warn, el("p.du-safe", {}, safe, backB), el("div.du-find", {}, q, small("New customer", () => person())), hint, offer, list, more, none, shop);
  /* Right: one customer */
  const name = el("h2", { tabindex: "-1" }), phone = el("p.small"), bal = el("p.du-sum"), acts = el("p.acts.du-acts"), log = el("ol.du-log"), old = el("p.acts"), blank = el("p.du-none", {}, "Choose a customer to see their entries.");
  const from = el("input", { type: "date" }), to = el("input", { type: "date" }), cross = el("input", { type: "checkbox" }), prB = ghost("Print statement", () => make("print")), shB = ghost("Share statement", () => make("share")), rdB = ghost("Remind about payment", remind), told = el("p.small", { hidden: true }); rdB.classList.add("rmd-ask");
  for (const i of [from, to, cross]) i.addEventListener("change", () => { res.hidden = true; });
  const ck = field("Show crossed-out entries", cross); ck.classList.add("ck"); acts.append(prB, shB, rdB);
  const paper = paperPick(paperOf(B.v.paper), (v) => { res.hidden = true; B.commit({ paper: v }); }), adj = el("details.plus", {}, el("summary", {}, "Statement options"), field("Statement from", from, "Empty means from the start"), field("Statement up to", to, "Empty means today"), ck, el("div.fld", {}, el("b", {}, "Paper"), paper.box));
  const full = el("div", {}, el("button.lnk.du-backto", { type: "button", onclick: () => leave() }, "‹ All customers"), name, phone, bal, told, acts, adj, el("h3", {}, "Entries"), log, old, el("p.acts.du-end", {}, small("Edit name or phone", () => person(cur().p)), small("Delete customer", remove))), right = el("section.step.du-right", {}, full, blank);
  const go = el("button.btn", { type: "button", onclick: () => (B.v.people.length ? entry({ who: cur()?.p }) : person()) }), bar = el("div.du-paid", { role: "status", hidden: true }), plate = el("div.plate.work.du", {}, alert, el("div.du-two", {}, left, right), el("section.step.run", {}, bar, el("p.acts", {}, go), m.box));
  root.append(plate, res);
  const { backup, restore, alarm, coin, coinE } = vault(B, { file: "dues-backup", what: "dues book", key: "log", words: ["entry", "entries"], box: alert, pick: () => file.click(), empty: () => { at = null; }, done: () => { at = null; draw(); }, no: (t) => { said.textContent = t; said.hidden = !t; if (t) { shop.open = true; said.scrollIntoView({ block: "center" }); } } }); coinAt.replaceWith(field("Currency", coin, "One for the whole book"), coinE);
  const cur = () => at && B.t.per.get(at);
  /* Receipts for payments. The receipt page reads the payment from this book by its id, so nothing about the customer is in the link. */
  const given = (id) => B.v.rec?.find((r) => r.due === id && !r.x), toReceipt = (e, cls) => { const g = given(e[ID]); return el("a" + cls, { href: `${BASE()}receipt-book/#${e[ID]}`, "aria-label": g ? `Receipt ${g.no}, given for ${inr(e[PAISE])}` : `Give a receipt for ${inr(e[PAISE])}, ${nice(e[DATE])}` }, g ? `Receipt ${g.no}` : "Give a receipt"); };
  function paidBar() {
    const e = paid && B.t.ids.get(paid), c = e && B.t.live(e) && B.t.per.get(e[WHO]); if (!c) paid = null; bar.hidden = !c; if (!c) return bar.replaceChildren(); const held = B.held.some((x) => x.log?.some((l) => l[ID] === paid));
    bar.replaceChildren(el("span", {}, `${c.p.name}: paid, ${inr(e[PAISE])}. ${owes(c.p.name, c.bal)}.${held ? " Not saved yet." : ""}`), ...[!held && toReceipt(e, ".btn.ghost.small"), small("Correct", () => { open(c.p.id); correct(e); }), small("Close", () => { paid = null; paidBar(); go.focus(); })].filter(Boolean));
  }

  /* Drawing */
  function draw() {
    if (at && !B.t.per.has(at)) { at = null; toast("This customer is no longer in the book."); }
    const v = B.v, n = v.people.length, since = v.log.reduce((a, e) => a + (when(e[ID]) > v.back), 0);
    busy(n > 0); plate.classList.toggle("du-one", !!at); plate.classList.toggle("du-new", !n); go.textContent = n ? "Add an entry" : "Add your first customer";
    say(sum, `To collect ${inr(B.t.due)}`); say(also, B.t.extra ? `You owe ${inr(B.t.owed)} to ${plural(B.t.extra, "customer")} who paid extra.` : n ? "" : "Write down who took goods and who paid. The book adds it up.");
    say(safe, "Kept only in this browser. " + (v.back ? `Last backup: ${ago(v.back)}.` : n ? "No backup yet." : "")); backB.hidden = !n && !v.rec; say(warn, since >= REMIND ? `${since.toLocaleString("en-IN")} new entries ${v.back ? "since the last backup" : "and no backup yet"}. A browser can clear its data, so save a backup now.` : "");
    say(hint, n && v.log.length < REMIND ? "Quick way: type a name and an amount here, such as asha 200." : "");
    backB.classList.toggle("du-now", since >= REMIND);
    if (v.paper) paper.set(paperOf(v.paper), true); for (const [i, x] of [[sName, v.shop.name], [sAddr, v.shop.addr]]) if (document.activeElement !== i && i.value.trim() !== x) i.value = x;
    alarm(); paidBar();
    people(); one(); res.hidden = true;
  }
  const say = (p, t) => { p.hidden = !t; if (p.textContent !== t) p.textContent = t; };
  const rank = (a, b) => (b.bal > 0) - (a.bal > 0) || (b.bal < 0) - (a.bal < 0) || Math.abs(b.bal) - Math.abs(a.bal) || a.p.name.localeCompare(b.p.name);
  const find = (s) => { const w = flat(s).split(" ").filter(Boolean); return [...B.t.per.values()].filter((c) => { const h = flat(c.p.name + " " + c.p.phone); return w.every((x) => h.includes(x)); }).sort(rank); };
  const quick = () => { const x = C().sign.replace(/[$./]/g, "\\$&"); return new RegExp(`^(.*\\S)\\s+((?:${x})?\\s?[\\d०-९٠-٩][^\\s]*(?:\\s${x})?)$`, "u"); };
  function people() {
    const n = B.v.people.length, s = q.value, hit = find(s), top = all ? hit : hit.slice(0, ROWS), foc = document.activeElement?.dataset?.id; left.querySelector(".du-find").hidden = !n;
    list.replaceChildren(...top.map((c) => el("li", {}, el("button.du-row", { type: "button", "data-id": c.p.id, "aria-current": c.p.id === at ? "true" : null, onclick: () => open(c.p.id) }, el("span", {}, el("b", {}, c.p.name), el("i", {}, [c.p.phone, c.day && nice(c.day)].filter(Boolean).join(" · ") || "No entries yet")), el("span.du-amt", {}, el("b", {}, inr(c.bal)), el("i", {}, c.bal > 0 ? "to collect" : c.bal < 0 ? "you owe" : "settled"))))));
    if (foc) list.querySelector(`[data-id="${foc}"]`)?.focus({ preventScroll: true });
    more.replaceChildren(...(hit.length > top.length ? [small(`Show all ${hit.length.toLocaleString("en-IN")}`, () => { all = true; people(); })] : [])); more.hidden = !more.firstChild;
    // "asha 200" offers the two entries it could mean. Nothing is added until one is pressed.
    const g = quick().exec(s.trim()), a = g && money(g[2]), offers = []; if (a?.n) { const w = find(g[1]).slice(0, 3); for (const c of w) for (const k of ["g", "p"]) offers.push(small(`${c.p.name} ${KIND[k][0].toLowerCase()}, ${inr(a.n)}`, () => { q.value = ""; add(c.p, k, a.n, today(), ""); })); if (!w.length) offers.push(small(`New customer “${tidy(g[1], 80)}”, ${inr(a.n)}`, () => entry({ text: tidy(g[1], 80), amt: typed(a.n) }))); }
    offer.replaceChildren(...offers); say(none, n && !hit.length && !offers.length ? "No customer matches that." : "");
  }
  function one() {
    const c = cur(); full.hidden = !c; blank.hidden = !!c || !B.v.people.length; if (!c) return; const l = B.t.lines(at).reverse(), top = older ? l : l.slice(0, SHOW), held = new Set(B.held.flatMap((x) => (x.log || []).map((e) => e[ID])));
    say(name, c.p.name); say(phone, c.p.phone); say(bal, c.bal > 0 ? `Owes ${inr(c.bal)}` : c.bal < 0 ? `You owe ${inr(c.bal)}` : "Owes nothing"); bal.className = "du-sum" + (c.bal < 0 ? " du-min" : ""); const rd = sentTo(at).at(-1); rdB.hidden = !(c.bal > 0); say(told, rd && c.bal > 0 ? `Reminded ${nice(rd.d)}` : "");
    log.replaceChildren(...top.map(({ e, live, bal, newest }) => { const [k, s] = KIND[e[SORT]]; return el("li" + (live ? "" : ".du-x"), {}, el("span", {}, el("b", {}, live ? k : el("s", {}, k)), el("i", {}, [nice(e[DATE]), e[NOTE]].filter(Boolean).join(" · ")), !live && el("i", {}, `Crossed out on ${nice(iso(new Date(when(newest[ID]))))}`), live && e[FIX] && el("i", {}, "Correction"), ((live && e[SORT] === "p" && !held.has(e[ID])) || given(e[ID])) && toReceipt(e, ".lnk.du-rc"), held.has(e[ID]) && el("i.bad", {}, "Not saved yet")),
      el("span.du-amt", {}, el("b", {}, live ? `${s > 0 ? "+" : "−"}${inr(e[PAISE])}` : el("s", {}, inr(e[PAISE]))), live && el("i", {}, bal < 0 ? `You owe ${inr(bal)}` : `Balance ${inr(bal)}`)), live ? small("Correct", () => correct(e), { "aria-label": `Correct ${k}, ${inr(e[PAISE])}, ${nice(e[DATE])}` }) : el("span")); }));
    if (!l.length) log.append(el("li", {}, el("span", {}, "No entries yet."))); old.replaceChildren(...(l.length > top.length ? [small(`Show all ${l.length.toLocaleString("en-IN")} entries`, () => { older = true; one(); })] : [])); old.hidden = !old.firstChild;
  }
  /* On a phone the customer is a screen of its own, so the back button of the phone returns to the list. */
  function open(id) { const was = at; at = id; if (was !== id) { from.value = to.value = ""; cross.checked = false; older = false; res.hidden = true; m.done(); } plate.classList.add("du-one"); people(); one(); if (!wideScreen.matches) { if (!was) { open.y = scrollY; history.pushState({ du: 1 }, ""); } plate.scrollIntoView({ block: "start" }); } name.focus({ preventScroll: true }); }
  function leave(back) { if (!at) return; const id = at; at = null; res.hidden = true; m.done(); plate.classList.remove("du-one"); people(); one(); if (!back && history.state?.du) history.back(); if (!wideScreen.matches) scrollTo(0, open.y || 0); (list.querySelector(`[data-id="${id}"]`) || q).focus({ preventScroll: true }); }
  addEventListener("popstate", () => { if (!root.classList.contains("rmd-on") && at && !wideScreen.matches) leave(true); });

  /* Adding */
  async function add(p, kind, n, date, note, fresh, cu) {
    const e = [stamp(), p.id, date, kind, n, note], r = await B.commit({ log: [e], cu, ...(fresh && { people: [p] }) }); if (r && r !== "held") return toast(r); paid = kind === "p" ? e[ID] : null; paidBar(); if (paid) return toast.off?.();
    toast(`${p.name}: ${KIND[kind][0].toLowerCase()}, ${inr(n)}. ${owes(p.name, B.t.per.get(p.id).bal)}.${r ? " Not saved yet." : ""}`, { label: "Correct", run: () => { const x = B.t.ids.get(e[ID]); if (x && B.t.live(x)) { open(p.id); correct(x); } } });
  }
  const box = (label, i, hint) => field(label, i, hint), when_ = (v = today()) => el("input", { type: "date", value: v, max: today() }), cash = (v = "") => el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: v }), note_ = (v = "") => el("input", { type: "text", maxlength: "120", autocomplete: "off", value: v });
  const Bad = () => { const p = el("p.bad", { role: "alert", hidden: true }); return { p, no(t, i) { p.textContent = t; p.hidden = false; i?.focus(); return false; } }; };
  const dress = (i, err) => { const f = i.closest("form"); f.noValidate = true; f.addEventListener("input", () => (err.p.hidden = true)); i.closest("dialog").classList.add("du-dlg"); }; // our own words, not the browser's, say what is wrong
  const noEnter = (...is) => is.forEach((i) => i.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); i.closest("form").querySelector(".acts button").focus(); } })); // Enter must not pick “Took goods” by itself
  async function entry({ who, text = "", amt: a0 = "" }) {
    const cu = B.cur; let p = who; const nm = el("input", { type: "text", autocomplete: "off", maxlength: "80", value: text }), pick = el("div.du-pick"), info = el("p.small", { role: "status" }), amt = cash(a0), date = when_(), note = note_(), err = Bad();
    const same = () => [...B.t.per.values()].filter((c) => flat(c.p.name) === flat(nm.value)), label = (c) => [c.p.name, c.p.phone, c.bal < 0 ? `you owe ${inr(c.bal)}` : c.bal ? `owes ${inr(c.bal)}` : "settled"].filter(Boolean).join(", ");
    const choose = (c) => { p = c.p; nm.value = c.p.name; look(); amt.focus(); };
    function look() {
      const s = nm.value.trim(), eq = same(); if (p && flat(p.name) !== flat(s)) p = null; if (!p && eq.length === 1) p = eq[0].p;
      const c = p && B.t.per.get(p.id), hits = p || !s ? [] : find(s).slice(0, 5); pick.replaceChildren(...hits.map((c) => small(label(c), () => choose(c))));
      say(info, c ? owes(c.p.name, c.bal) + (c.p.phone ? `. Phone ${c.p.phone}` : "") + "." : !s ? "" : eq.length > 1 ? `${eq.length} customers have this name. Pick one.` : `New customer. “${tidy(s, 80)}” will be added.`);
    }
    nm.oninput = look; if (who) nm.value = who.name; look(); noEnter(nm, amt, date, note);
    const take = (kind) => () => {
      const s = tidy(nm.value, 80); if (!s) return err.no("Type the customer’s name.", nm); if (!p && same().length > 1) return err.no("More than one customer has this name. Pick one.", nm);
      const a = money(amt.value); if (a.bad) return err.no(a.bad, amt); const d = dateBad(date.value); if (d) return err.no(d, date); return { kind, n: a.n, date: date.value, note: tidy(note.value, 120), name: s };
    };
    const wait = dialog("Add an entry", el("div", {}, box("Customer", nm), info, pick, box(`Amount in ${C().sign}`, amt), box("Date", date), box("Note", note, "If you like, such as rice 5 kg"), err.p), [{ label: "Took goods", value: take("g") }, { label: "Paid", value: take("p") }, { label: "Cancel", ghost: true }]);
    dress(nm, err); (nm.value ? amt : nm).focus(); const v = await wait; if (!v) return; const fresh = !p; if (fresh) p = { id: stamp(), name: v.name, phone: "", at: Date.now() };
    await add(p, v.kind, v.n, v.date, v.note, fresh, cu); q.value = ""; people();
  }
  /** A new customer, with what was owed before this book; or a new name and phone for one already here. */
  async function person(p) {
    const cu = B.cur, nm = el("input", { type: "text", autocomplete: "off", maxlength: "80", value: p?.name || "" }), ph = el("input", { type: "tel", autocomplete: "off", maxlength: "30", value: p?.phone || "" }), amt = cash(), dir = el("select", {}, el("option", { value: "o" }, "They owe me"), el("option", { value: "a" }, "I owe them")), date = when_(), err = Bad();
    const ok = () => {
      const name = tidy(nm.value, 80), phone = tidy(ph.value, 30), twin = [...B.t.per.values()].find((c) => c.p.id !== p?.id && flat(c.p.name) === flat(name) && flat(c.p.phone) === flat(phone)); if (!name) return err.no("Type the customer’s name.", nm);
      if (twin) return err.no(`${twin.p.name} is already in the book. If this is someone else, add a phone number or a mark, such as ${name} (tailor).`, nm);
      if (p || !amt.value.trim()) return { name, phone }; const a = money(amt.value); if (a.bad) return err.no(a.bad, amt); const d = dateBad(date.value); return d ? err.no(d, date) : { name, phone, n: a.n, kind: dir.value, date: date.value };
    };
    const w = dialog(p ? "Edit name or phone" : "New customer", el("div", {}, box("Name", nm), box("Phone", ph, "If you like"), !p && box(`Old balance in ${C().sign}`, amt, "From before this book. Leave empty if none"), !p && box("Who owes it", dir), !p && box("Date", date), err.p), [{ label: p ? "Save" : "Add customer", value: ok }, { label: "Cancel", ghost: true }]);
    dress(nm, err); nm.focus(); const v = await w; if (!v) return; const id = p?.id || stamp(), r = await B.commit({ people: [{ id, name: v.name, phone: v.phone, at: Math.max(Date.now(), (p?.at || 0) + 1) }], ...(v.n && { log: [[stamp(), id, v.date, v.kind, v.n, ""]], cu }) }, (s, t) => p && !t.per.has(id) && "This customer was deleted in another tab, so nothing was changed.");
    if (r && r !== "held") return toast(r); q.value = ""; people(); open(id); if (!p) toast(`${v.name} added.${r ? " Not saved yet." : ""}`);
  }
  async function correct(e) {
    const cu = B.cur, c = B.t.per.get(e[WHO]), old = /[oa]/.test(e[SORT]), amt = cash(typed(e[PAISE])), kind = el("select", {}, (old ? [["o", "They owed me"], ["a", "I owed them"]] : [["g", "Took goods"], ["p", "Paid"]]).map(([v, t]) => el("option", { value: v, selected: v === e[SORT] }, t))), date = when_(e[DATE]), note = note_(e[NOTE]), err = Bad();
    const ok = () => { const a = money(amt.value); if (a.bad) return err.no(a.bad, amt); const d = dateBad(date.value); if (d) return err.no(d, date); const n = tidy(note.value, 120); return a.n === e[PAISE] && kind.value === e[SORT] && date.value === e[DATE] && n === e[NOTE] ? err.no("Nothing is different yet.", amt) : [kind.value, a.n, date.value, n]; };
    const w = dialog("Correct an entry", el("div", {}, el("p", {}, `${c.p.name}: ${KIND[e[SORT]][0].toLowerCase()}, ${inr(e[PAISE])}, ${nice(e[DATE])}. It stays in the book, crossed out, and the new one takes its place.`), box(`Amount in ${C().sign}`, amt), box("What happened", kind), box("Date", date), box("Note", note), err.p), [{ label: "Save the correction", value: ok }, { label: "Only cross it out", ghost: true, value: () => ["x", 0, e[DATE], ""] }, { label: "Cancel", ghost: true }]);
    dress(amt, err); amt.focus(); amt.select(); const v = await w; if (!v) return; const [k, n, d, t] = v;
    const r = await B.commit({ log: [[stamp(when(e[ID])), e[WHO], d, k, n, t, e[ID]]], cu }, (s, y) => !(y.ids.has(e[ID]) && y.live(y.ids.get(e[ID]))) && "This entry was already corrected in another tab, so nothing was changed. Look at it again.");
    if (r && r !== "held") return toast(r); toast(`${k === "x" ? "Crossed out" : "Corrected"}. ${owes(c.p.name, B.t.per.get(e[WHO]).bal)}.${r ? " Not saved yet." : ""}`); name.focus({ preventScroll: true });
  }
  async function remove() {
    const c = cur(), i = el("input", { type: "text", autocomplete: "off" }), err = Bad(), cu = B.cur, n = c.list.length, had = c.list.slice(), sent = rems(B.v).filter((x) => x.who === c.p.id), p = c.p, must = c.bal !== 0;
    const w = dialog(`Delete ${p.name}?`, el("div", {}, el("p", {}, `${must ? owes(p.name, c.bal) + ". " : ""}${n ? `${n === 1 ? "1 entry goes" : n.toLocaleString("en-IN") + " entries go"} too. ` : ""}Print or back up first if you may need this later.`), must && box(`Type ${p.name} to delete`, i), err.p), [{ label: "Delete", value: () => (must && flat(i.value) !== flat(p.name) ? err.no("The name does not match.", i) : true) }, { label: "Keep", ghost: true }]);
    if (!(await w)) return; const r = await B.commit({ drop: p.id }, (s, t) => t.per.get(p.id)?.list.length !== n && "This customer has changed in another tab, so nothing was deleted. Look again."); if (r && r !== "held") return toast(r);
    toast(`${p.name} deleted.${r ? " Not saved yet." : ""}`, { label: "Undo", run: async () => { const x = await B.commit({ people: [{ ...p, at: Date.now() }], log: had, cu, ...(sent.length && { rem: sent }) }); if (!x || x === "held") { open(p.id); toast(`${p.name} is back.`); } } });
  }

  /* A reminder about payment, for one customer who owes something. The entries are only read. */
  /** Reminders since this customer last owed nothing. Older ones were about money that has come. */
  const sentTo = (id) => { const l = rems(B.v).filter((x) => x.who === id); if (!l.length) return l; const z = B.t.lines(id).findLast((x) => x.live && x.bal <= 0)?.e[DATE] || ""; return l.filter((x) => x.d > z).sort((a, b) => (a.d < b.d ? -1 : a.d > b.d ? 1 : 0)); };
  async function remind() {
    const id = at; let R; try { R = await import("./remind.js"); } catch { return toast("This part did not load. Check your connection and try again."); } if (at !== id) return;
    R.open({ root, cur: () => B.cur, back: "Back to the customer", about: "The book does not know which payment was for which entry, so type what was received for an entry you tick.", from: () => ({ name: B.v.shop.name, addr: B.v.shop.addr }), fresh: () => B.look(), paper: () => paper.value,
      people: () => { const c = B.t.per.get(id); return c && c.bal > 0 ? [{ id, name: c.p.name, addr: "", bal: c.bal, notes: sentTo(id), rows: B.t.lines(id).filter((x) => x.live && /[go]/.test(x.e[SORT])).map(({ e }) => ({ id: e[ID], kind: e[SORT], text: e[NOTE], date: e[DATE], n: e[PAISE] })) }] : []; },
      async note(n) { const x = { id: stamp(), ...n }, r = await B.commit({ rem: [x] }); return r ? (r === "held" && (await B.commit({ unrem: x.id })), "") : x.id; }, unnote: (x) => B.commit({ unrem: x }), closed: () => { draw(); (rdB.hidden ? name : rdB).focus({ preventScroll: true }); } });
  }

  /* Statement */
  async function make(how) {
    const c = cur(); if (working || !c) return; working = true; prB.disabled = shB.disabled = true; res.hidden = true; let pdf;
    try {
      await B.look(); const f = from.value, t = to.value; if (f && t && f > t) { adj.open = true; throw new UserError("“Statement from” is after “Statement up to”. Change one of them."); }
      m.set(0.05, "Making the statement…"); await tick(); const id = c.p.id, on = paper.value, snap = B.v.log, crossed = cross.checked, ls = B.t.lines(id), now = cur(), hid = crossed ? 0 : ls.filter((l) => !l.live && (!f || l.e[DATE] >= f) && (!t || l.e[DATE] <= t)).length;
      const r = await statement({ shop: B.v.shop, person: now.p, lines: ls, from: f, to: t, crossed, paper: on, cur: B.cur }, (p, s) => m.set(p, s)); pdf = out(`statement-${now.p.name.replace(/[\\/:*?"<>|\u0000-\u001f.]+/g, " ").trim().replace(/\s+/g, "-").slice(0, 60) || "customer"}-${r.last}.pdf`, r.bytes);
      if (at !== id) return m.done(); if (B.v.log !== snap) throw new UserError("The book changed while this was being made. Press the button again."); m.done(); const fl = new File([pdf.blob], pdf.name, { type: "application/pdf" }), can = navigator.canShare?.({ files: [fl] }), hand = how === "print" && byHand();
      results(res, [pdf], { note: [hand ? "Your statement is ready. Press Preview, then print from there." : how !== "print" && !can && "This browser cannot share a file. Download it, then attach it to your message.", `${plural(r.pages, "page")}, ${r.shown === 1 ? "1 entry" : r.shown.toLocaleString("en-IN") + " entries"}. ${r.bal > 0 ? `${now.p.name} owes ${inr(r.bal)}` : r.bal < 0 ? `${now.p.name} has paid ${inr(r.bal)} extra` : `${now.p.name} owes nothing`} as of ${nice(r.last)}.`, hid && `${plural(hid, "crossed-out entry").replace(/entrys$/, "entries")} not shown.`, !B.v.shop.name && "Your shop name is not on it. Add it under Shop details.", `Print on ${PAPERS[on][0]} at 100%.`].filter(Boolean).join(" ") });
      if (how === "print") { const [dl, pv] = ["Download", "Preview"].map((t) => [...res.querySelectorAll(".acts .btn")].find((b) => b.textContent === t)); if (dl && pv) { lead(res, pv); dl.before(pv); } if (!hand) printPdf(pdf.blob, "Statement to print"); } else if (can) await navigator.share({ files: [fl] }).then(() => { took.add(pdf.blob); res.taken([pdf], "Shared"); }, (e) => { if (e.name !== "AbortError") toast("Press Share below to send it."); });
    } catch (e) { m.fail(e); } finally { working = false; prB.disabled = shB.disabled = false; }
  }
  draw();
}
export default { "dues-book": { mount } };
