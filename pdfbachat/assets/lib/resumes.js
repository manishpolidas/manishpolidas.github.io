// Several resumes in this browser, for the resume builder: what is kept, the row of papers above the form, and the count of an advert's words for each.
// "pb-cv" is always the open one, in the form it has had from the start, so the cover letter and an older copy of this page can read it. With two or more, "pb-cvs" holds all of them with their names. Where both hold the open one, "pb-cv" is the newer.
// The name of a resume is only for the person. It stands in "pb-cvs" and on this screen, never in the resume itself, so it cannot get into a file.
import { el, uid } from "./core.js";
import { dialog } from "./ui.js";
import { wordsOf, reader, MOST } from "./advert.js";
import { KEY, SAMPLES, sample } from "./resume.js";
import { dayWay } from "./langs.js";

export const SET = "pb-cvs", FIRST = "1", MINE = "My resume";
const TEXT = ["name", "role", "contact", "summary", "skills", "extra"], LISTS = ["jobs", "edu", "proj"], row = (x) => x && typeof x === "object" && !Array.isArray(x), str = (s) => (typeof s === "string" ? s : "");

/* ---------- One resume ---------- */
export const blank = () => ({ name: "", role: "", contact: "", summary: "", jobs: [{ a: "", b: "", c: "", d: "", p: "" }], edu: [{ a: "", b: "", c: "", d: "", p: "" }], proj: [], skills: "", extra: "" });
/** What was stored, ready for the form. A part that was never stored comes from the example, as it always has. */
export function full(v) {
  const o = { ...structuredClone(sample), ...structuredClone(v) }; delete o.id; delete o.at;
  for (const k of TEXT) o[k] = str(o[k]); for (const k of LISTS) o[k] = Array.isArray(o[k]) ? o[k].filter(row).map((x) => ({ ...x, a: str(x.a), b: str(x.b), c: str(x.c), d: str(x.d), p: str(x.p) })) : []; return o;
}
const words = (o) => JSON.stringify([TEXT.map((k) => o[k]), LISTS.map((k) => o[k].map((x) => [x.a, x.b, x.c, x.d, x.p]))]);
/** Two resumes with the same body are the same. */
export const body = (v) => { const o = full(v); return words(o) + (o.t || "classic") + (o.paper || ""); };
export const example = (v) => { const w = words(full(v)); return SAMPLES.some((s) => w === words(full(s))); }, empty = (v) => words(full(v)) === words(full(blank()));
export const rowsOf = (d) => { const lines = (s) => s.split("\n").map((x) => x.trim()).filter(Boolean); return [d.role, d.summary, ...LISTS.flatMap((k) => d[k].flatMap((x) => [x.a, x.b, ...lines(x.p)])), ...lines(d.skills), ...lines(d.extra)]; };

/* ---------- What is still the made-up person's ---------- */
const cut = (s) => s.split("\n").map((x) => x.trim()).filter(Boolean), parts = (s) => s.split("|").map((x) => x.trim()).filter(Boolean);
/** Looks for words of the example that nobody changed. -> {parts: ["contact", "2 jobs"], contact: it is hers, rest: the resume without them}. A town, a title or a degree alone may well be true, so it does not count by itself. */
export function leftOver(d) {
  const all = { parts: [], contact: false, rest: d }; for (const s of SAMPLES) { const r = leftFrom(all.rest, s); if (!r.parts.length) continue; all.parts.push(...r.parts.filter((x) => !all.parts.includes(x))); all.contact ||= r.contact; all.rest = r.rest; } return all.parts.length ? all : { ...all, rest: structuredClone(d) };
}
function leftFrom(d, sample) {
  const o = structuredClone(d), say = [], hers = parts(sample.contact).filter((x) => /[@/]|\d{5}/.test(x.replace(/ /g, ""))), her = parts(d.contact).filter((x) => hers.includes(x)), contact = her.length > 0;
  if (contact) { if (d.name.trim() === sample.name) { say.push("name"); o.name = ""; } if (d.role.trim() === sample.role) { say.push("headline"); o.role = ""; } say.push("contact"); o.contact = d.contact.trim() === sample.contact ? "" : parts(d.contact).filter((x) => !her.includes(x)).join(" | "); }
  const said = sample.summary.split(/(?<=\.) /); if (said.some((x) => d.summary.includes(x))) { say.push("summary"); for (const x of said) o.summary = o.summary.replace(x, ""); o.summary = o.summary.trim(); }
  for (const [k, one] of [["jobs", "job"], ["proj", "project"], ["edu", "education"]]) {
    let n = 0; o[k] = o[k].filter((x) => {
      const y = sample[k].find((y) => (k === "jobs" ? x.b.trim() === y.b : k === "proj" ? x.a.trim() === y.a : x.a.trim() === y.a && x.b.trim() === y.b) || cut(x.p).some((l) => cut(y.p).includes(l))); if (!y) return true;
      n++; for (const f of ["a", "b", "c", "d"]) if (x[f].trim() === y[f]) x[f] = ""; x.p = cut(x.p).filter((l) => !cut(y.p).includes(l)).join("\n"); return [x.a, x.b, x.c, x.d, x.p].some((v) => v.trim());
    }); if (n) say.push(k === "edu" ? one : `${n} ${one}${n > 1 ? "s" : ""}`); if (!o[k].length && k !== "proj") o[k] = blank()[k];
  }
  for (const [k, w] of [["skills", "skills"], ["extra", "certificates"]]) { const its = cut(sample[k]); if (cut(d[k]).some((l) => its.includes(l))) { say.push(w); o[k] = cut(d[k]).filter((l) => !its.includes(l)).join("\n"); } }
  return { parts: say, contact, rest: o };
}
export const inWords = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0] || "");
/** The name of the file: the person and the headline, which differs from job to job. Never the name of the resume. */
export function fileOf(d) { const c = (t) => t.replace(/[\\/:*?"<>|\p{Cc}]/gu, " ").replace(/\s+/g, " ").trim(), n = c(d.name), h = c(d.role), at = h.length > 60 ? h.lastIndexOf(" ", 60) : -1; return (h ? `${n}, ${h.length > 60 ? h.slice(0, at > 20 ? at : 60) : h}` : `${n} resume`).replace(/[\s.,]+$/, ""); }

/* ---------- All of them ---------- */
const get = (k) => { try { return localStorage.getItem(k); } catch { return null; } }, parse = (raw) => { try { return JSON.parse(raw); } catch { return undefined; } };
const good = (v) => row(v) && v.v === 1 && Array.isArray(v.list) && v.list.length > 0 && v.list.every((x) => row(x) && typeof x.id === "string" && typeof x.name === "string" && row(x.d));
export const free = (list, name) => { let n = name, i = 2; while (list.some((x) => same(x.name, n))) n = `${name} ${i++}`; return n; };
const same = (a, b) => a.trim().toLowerCase() === b.trim().toLowerCase();
/** Reads, never writes. -> {list: [{id, name, at, d}], open: id, set: names are kept, bad: they are there but cannot be read, stale: the list is behind the open one}. The made-up example does not count. */
export function load() {
  const raw = get(SET), set = raw == null ? null : parse(raw), ok = good(set), v = parse(get(KEY)), cv = row(v) ? v : null, s = { list: ok ? set.list.map((x) => ({ ...x })) : [], open: ok ? set.open : FIRST, set: ok, bad: raw != null && !ok };
  if (cv) {
    const { id, at, ...d } = cv; let it = s.list.find((x) => x.id === id);
    if (it) { s.stale = body(it.d) !== body(d); Object.assign(it, { d, at }); } else if (typeof id === "string" || !ok) { if (id || !example(cv)) s.list.push((it = { id: typeof id === "string" ? id : FIRST, name: free(s.list, MINE), at, d })); }
    // An older copy of this page wrote it, and does not know of the others. It never takes the place of one of them.
    else if (!(it = s.list.find((x) => body(x.d) === body(cv))) && !example(cv) && !empty(cv)) { let n = 0, k = FIRST; while (s.list.some((x) => x.id === k)) k = `old${n++ || ""}`; s.list.push((it = { id: k, name: free(s.list, MINE), at, d })); s.stale = true; }
    if (it) s.open = it.id;
  }
  if (!s.list.some((x) => x.id === s.open)) s.open = s.list[0]?.id || FIRST; return s;
}
/** Writes all of it or changes nothing. The list goes first: until the open one is written, both places still hold every resume. */
export function commit(s) {
  const it = s.list.find((x) => x.id === s.open), many = s.set || s.list.length > 1, was = get(SET); if (!it || (many && s.bad)) return false;
  try {
    if (many) localStorage.setItem(SET, JSON.stringify({ v: 1, open: s.open, list: s.list.map(({ id, name, at, d }) => ({ id, name, at, d })) }));
    localStorage.setItem(KEY, JSON.stringify({ ...it.d, at: it.at, ...(many && { id: it.id }) })); s.set = many; return true;
  } catch { try { if (many && was == null) localStorage.removeItem(SET); else if (many) localStorage.setItem(SET, was); } catch { /* blocked */ } return false; }
}
export const add = (s, name, d, after) => { const it = { id: uid(), name, at: Date.now(), d: structuredClone(d) }; s.list.splice(s.list.findIndex((x) => x.id === after) + 1 || s.list.length, 0, it); return it; };

/* ---------- On the page ---------- */
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
export const day = (at) => { const d = new Date(at); return !at || isNaN(d) ? "" : `Changed ${dayWay === "en-US" ? `${MON[d.getMonth()]} ${d.getDate()}, ${d.getFullYear()}` : `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`}`; };
/** A name inside a sentence, whichever way it is written. */
export const q = (n) => `“\u2068${n}\u2069”`;
/** Asks for a name. -> the name, or null */
export async function askName(title, go, def, list) {
  const i = el("input", { type: "text", id: "rs-name", dir: "auto", maxlength: "80", autocomplete: "off", "aria-describedby": "rs-hint rs-err" }), err = el("p.bad", { id: "rs-err", role: "alert", hidden: true }), no = (t) => { err.textContent = t; err.hidden = false; i.focus(); return false; }; i.value = def;
  const p = dialog(title, el("div.rs-ask", {}, el("label", { for: "rs-name" }, "Name of this resume"), el("p.small", { id: "rs-hint" }, "Such as Sales or Office. Only you see this name."), i, err), [{ label: go, value: () => { const n = i.value.replace(/[\p{Cc}\s]+/gu, " ").trim(); return !n ? no("Type a name.") : list.some((x) => same(x.name, n)) ? no("Another resume has this name.") : n; } }, { label: "Cancel", ghost: true, value: () => null }]);
  i.focus(); i.select(); return p;
}
const FEW = 4;
/** The papers. on: {open(id), copy(), fresh(), rename(), remove()} */
export function shelf(on) {
  const box = el("section.step.rs"), b = (t, fn, cls = ".ghost.small", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, t); let all = false, more = false, sig = "";
  function draw(s, id, focus) {
    const n = s.list.length, now = s.list.find((x) => x.id === id), next = JSON.stringify([s.list.map((x) => [x.id, x.name, day(x.at)]), id, all, more, n]); box.hidden = !n; if (next === sig && !focus) return; sig = next; const had = focus || (box.contains(document.activeElement) && document.activeElement.dataset.f);
    if (n < 2) { more = false; box.replaceChildren(...(n ? [el("div.rs-one", {}, el("b", { dir: "auto" }, s.list[0].name), el("span", {}, b("Make a copy for another job", on.copy, undefined, { "data-f": "copy" }), s.set && b("Rename", on.rename, undefined, { "data-f": "rename" })))] : [])); }
    else {
      const some = all || n <= FEW ? s.list : s.list.slice(0, FEW); if (now && !some.includes(now)) some[FEW - 1] = now;
      const paper = (x) => { const me = x.id === id, in2 = [el("b", { dir: "auto" }, x.name), el("span", {}, day(x.at))]; return el("li", {}, me ? el("div.rs-p.on", { "aria-current": "true" }, el("em", {}, "✓ Open"), in2, b(more ? "Less" : "More", () => { more = !more; draw(load(), id, "more"); }, undefined, { "data-f": "more", "aria-expanded": String(more), "aria-label": `${more ? "Less" : "More"} for ${x.name}` })) : el("button.rs-p", { type: "button", "data-f": x.id, onclick: () => on.open(x.id) }, in2)); };
      box.replaceChildren(el("h2", {}, "Your resumes"), el("ul.rs-l", {}, some.map(paper), el("li", {}, el("button.rs-p.rs-new", { type: "button", "data-f": "new", onclick: on.fresh }, el("b", {}, "+ New one")))),
        ...(more && now ? [el("div.rs-more", { role: "group", "aria-label": now.name }, el("b", { dir: "auto" }, now.name), el("p.acts", {}, b("Rename", on.rename, undefined, { "data-f": "rename" }), b("Copy", on.copy, undefined, { "data-f": "copy" }), b("Delete", on.remove, undefined, { "data-f": "del" })))] : []),
        ...(n > FEW ? [el("p", {}, el("button.lnk", { type: "button", "data-f": "all", "aria-expanded": String(all), onclick: () => { all = !all; draw(load(), id, "all"); } }, all ? "Show fewer" : `Show all ${n.toLocaleString()}`))] : []));
    }
    if (had) (box.querySelector(`[data-f="${had}"]`) || box.querySelector('[data-f="more"],[data-f="copy"]'))?.focus();
  }
  return { box, draw, shut() { more = false; } };
}
/** Under the advert: how many of its words each resume mentions. It counts the same way as the lists above it. ad: the box of advert.js, now(): {id, d} of the open one */
export function against(ad, now, open) {
  const box = el("div.rs-ad", { hidden: true }), ta = ad.querySelector("textarea"), memo = new Map(); let text = "", ws = [], sig = "";
  function draw() {
    const s = load(), t = ta.value.slice(0, MOST), none = ad.querySelector(".av-res").hidden || ad.querySelector(".av-miss").hidden; if (t !== text) { text = t; ws = none ? [] : wordsOf(t); memo.clear(); } else if (!none && !ws.length) ws = wordsOf(t);
    if (none || !ws.length || s.list.length < 2) { box.hidden = true; sig = ""; return; }
    const me = now(), count = (d) => { const r = rowsOf(d), k = JSON.stringify(r); if (!memo.has(k)) { if (memo.size > 60) memo.clear(); const has = reader(r); memo.set(k, ws.filter((w) => has(w)).length); } return memo.get(k); };
    const l = s.list.map((x) => ({ ...x, n: count(x.id === me.id ? me.d : full(x.d)) })), next = JSON.stringify([l.map((x) => [x.id, x.name, x.n]), me.id, ws.length]); box.hidden = false; if (next === sig) return; sig = next; const had = box.contains(document.activeElement);
    box.replaceChildren(el("h3", { tabindex: "-1" }, "Each of your resumes"), el("ul", {}, l.map((x) => el("li", {}, el("span", {}, el("bdi", {}, x.name), ` mentions ${x.n.toLocaleString()} of ${ws.length.toLocaleString()} words.`), x.id === me.id ? el("em", {}, "✓ Open") : el("button.btn.ghost.small", { type: "button", onclick: () => open(x.id), "aria-label": `Open ${x.name}` }, "Open")))), el("p.small", {}, "This is a count of words, not a chance of getting the job."));
    if (had) box.querySelector("h3").focus({ preventScroll: true });
  }
  new MutationObserver(draw).observe(ad, { childList: true, subtree: true, attributes: true, attributeFilter: ["hidden"] }); return { box, draw };
}
