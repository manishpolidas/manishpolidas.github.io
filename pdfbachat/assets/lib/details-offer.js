// "Use my details" for tools that ask for a name, an address and so on. One small control: a tap fills the empty lines that fit, says so and can be undone.
// With no details kept yet it offers the other way: to keep what was typed. Each tool says by hand which of its lines is which detail, nothing is guessed here.
import { el, uid } from "./core.js";
import { dialog, toast } from "./ui.js";
import { tool } from "./kit.js";
import { FIELDS, active, drop, keep, onDetails, people, use, valueOf } from "./details.js";

const live = new Set(), clean = (s) => String(s ?? "").trim(), names = (l) => l.reduce((o, x, i) => (x.with && l[i - 1]?.id === x.with[0] ? `${o} and ${x.with[1]}` : `${o}${i ? ", " : ""}${x.t.replace(/^your /i, "").toLowerCase()}`), ""), up = (t) => t.charAt(0).toUpperCase() + t.slice(1), same = (a, b) => clean(a).toLowerCase() === clean(b).toLowerCase(), n = (c, w = "line") => `${c} ${w}${c === 1 ? "" : "s"}`;
onDetails(() => { for (const f of [...live]) f(); });

/** Is it the same person's name? Case, spaces, accents and order do not matter, and a name in the middle may be missing or an initial. A missing first or last name is not enough: "Ravi Kumar" may be the father of "Arjun Ravi Kumar". */
export function sameName(a, b) {
  const [s, l] = [a, b].map((t) => String(t || "").normalize("NFD").replace(/[\u0300-\u036f'’]/g, "").toLowerCase().split(/[^\p{L}\p{M}\p{N}]+/u).filter(Boolean)).sort((x, y) => x.length - y.length); if (!s.length) return false; if ([...s].sort().join(" ") === [...l].sort().join(" ")) return true;
  const ends = [l[0], l.at(-1)], mid = l.slice(1, -1), rest = s.filter((x) => !ends.includes(x)); return s.length > 1 && ends.every((x) => s.includes(x)) && rest.every((x) => mid.some((y) => x === y || (x.length === 1 && y[0] === x) || (y.length === 1 && x[0] === y)));
}

/* ---------- Values some tools share ---------- */
/** The address in lines, as on a letter. land: with the country. An address kept as one line is used as it is, until its parts are typed. */
export function addressLines(p, land = true) { const g = (k) => valueOf(p, k); const one = p.own.find((x) => x.k === "address"); if (one && g("address") === one.v) return one.v; return [g("line1"), g("line2"), [g("city"), !same(g("district"), g("city")) && g("district")].filter(Boolean).join(", "), [g("state"), g("pin")].filter(Boolean).join(" "), land && g("country")].filter(Boolean).join("\n"); }
/** A line the person named: only when it has just this name. */
export const ownLine = (p, t) => p.own.find((x) => same(x.t, t))?.v || "";
// One box in My details is for the employer or the school. The occupation tells which of the two it is.
const learns = (p) => !valueOf(p, "job") || /\bstudent\b/i.test(valueOf(p, "job"));
export const school = (p) => (learns(p) ? valueOf(p, "company") : ""), employer = (p) => (learns(p) ? "" : valueOf(p, "company"));
/** Phone and email out of a contact line such as "a@b.com | +1 555 0100 | Pune". The rest can be anything, so it is not kept. */
export function fromContact(s) { const v = String(s || "").split("|").map(clean), mail = v.find((x) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(x)), tel = v.find((x) => /^\+?[\d\s().\-/]+$/.test(x) && x.replace(/\D/g, "").length > 6); return [{ k: "phone", v: tel }, { k: "email", v: mail }]; }

/* ---------- The control ---------- */
/** lines(): [{id, t: its label, get(): what is in it, of(person, alone): what would go in, alone: as if the page were empty, was(): what Undo puts back when that is not get(), max: most letters, ask: words of a tick, without it the line is not filled, with: [id of the line before, words after "and"]}] of the lines on the page now
    put({id: text}, undo): writes them and shows them. at(id): the box of a line. typed(): [{k: key in My details, or own: a name for a line of its own, v}]
    -> {box: goes before the first of the lines, after: goes behind them, draw(): after every change, reset(): another paper is open} */
export function offer({ lines, put, at, typed }) {
  let did = {}, by = "", shown = false, info = null, only = false, fine = "", kept = null; const marks = new Map();
  const go = el("button.btn.ghost.small", { type: "button", onclick: run }), tick = el("input", { type: "checkbox" }), tickT = el("span"), tickF = el("label.mo-t", { hidden: true }, tick, tickT), said = el("p.mo-s", { role: "status", hidden: true }), box = el("div.mo", { hidden: true }, tickF, go, said);
  const ask = el("button.lnk", { type: "button", onclick: save }, "Save these for other forms"), ksaid = el("p.mo-s", { role: "status", hidden: true }), after = el("div.mo", { hidden: true }, ask, ksaid), lnk = (t, f) => el("button.lnk", { type: "button", onclick: f }, t);
  const val = (l, p) => clean(l.of(p)), free = (l, p) => !(l.id in did) && !clean(l.get()) && !!val(l, p), long = (l, p) => l.max && val(l, p).length > l.max, still = (l) => l.id in did && clean(l.get()) === clean(did[l.id][1]), some = () => Object.keys(did).length > 0;
  /** What was said, the buttons first: with large letters the end of it can be under the bar at the foot. t: one sentence on each line. */
  const say = (n, t, ...more) => { const k = t.join() + more.map((x) => x && x.textContent); n.hidden = !t.length; if (n.dataset.k === k) return; n.dataset.k = k; n.replaceChildren(...(t.length ? [...more.filter(Boolean), el("span", { dir: "auto" }, t.map((x) => el("span.mo-l", {}, x)))] : [])); };
  const able = () => { const ls = lines(), on = active()?.id; return people().filter((p) => ls.some((l) => clean(l.of(p, true)))).sort((a, b) => (b.id === on) - (a.id === on)); };
  const named = (ls) => ls.find((l) => /^(name|n)$/.test(l.id)), typedName = (ls) => clean(named(ls)?.get());
  /** Two people are never mixed. Once something of one person was filled, only that person is offered. Else a name on the page decides alone, for a family shares numbers and addresses. Without a name the other lines tell. */
  const whose = (all) => { if (some()) return all.filter((p) => p.id === by); const ls = lines(), name = typedName(ls); if (name) { const hit = all.filter((p) => sameName(name, valueOf(p, "name"))); return hit.length ? hit : all; } const hit = all.length > 1 ? all.filter((p) => ls.some((l) => clean(l.get()) && same(l.get(), l.of(p)))) : []; return hit.length === 1 ? hit : all; };
  /** The words are made new each time, so they never name a line that has changed since. */
  function words(ls) {
    if (!info) return []; const mine = ls.filter(still), of = (ids, ok) => names(ls.filter((l) => ids.includes(l.id) && !(l.id in did) && ok(l))), stay = of(info.stay, (l) => clean(l.get())), wait = of(info.wait, (l) => !clean(l.get())), big = of(info.big, (l) => !clean(l.get()));
    return [mine.length ? `Filled for ${info.who}: ${names(mine)}.` : !wait && !big && "Nothing is filled. These lines already hold something.", mine.length > 0 && stay && `Left as you typed: ${stay}.`, wait && `${up(wait)} not filled.`, big && `Too long for this page: ${big}.`].filter(Boolean);
  }
  function draw(told) {
    const ls = lines(), all = able(); if (!some() && told !== true) info = null; if (some() && !ls.some(still)) { did = {}; info = null; by = ""; }
    const ps = whose(all), left = ls.filter((l) => ps.some((p) => free(l, p) && !(some() && long(l, p)))), wants = left.filter((l) => l.ask), b = ps.length > 0 && (left.length > 0 || (shown && !some())), others = all.filter((p) => p.id !== by); if (b) shown = true; only = ps.length === 1 && wants.length > 0 && wants.length === left.length;
    const name = only ? `Add the ${names(wants)}` : some() || (ps.length === 1 && all.length > 1) ? `Fill the rest (${ps[0]?.who})` : ps.length === 1 ? `Use my details (${ps[0].who})` : "Use my details", t = wants.map((l) => l.ask).join(" "); go.hidden = !b; if (go.textContent !== name) go.textContent = name; tickF.hidden = !b || !wants.length || only; if (tickF.hidden) tick.checked = false; if (tickT.textContent !== t) tickT.textContent = t;
    const w = words(ls); say(said, w, some() && lnk("Undo", () => undo()), some() && others.length > 0 && lnk(others.length === 1 ? `Use ${others[0].who} instead` : "Someone else", other)); box.hidden = !b && !w.length; const k = !all.length && !w.length && have().length > 0; ask.hidden = !k; if (kept && !people().some((p) => p.id === kept.id)) kept = null; say(ksaid, kept ? [kept.t] : [], kept && lnk("Undo", kept.undo), kept && tool("my-details", "My details")); after.hidden = !k && !kept;
    for (const id of new Set([...marks.keys(), ...Object.keys(did)])) { const l = ls.find((x) => x.id === id), i = l && still(l) && at(id); if (!i) { marks.get(id)?.remove(); marks.delete(id); continue; } if (!marks.has(id)) marks.set(id, el("p.mo-from", {}, "From My details")); if (i.nextSibling !== marks.get(id)) i.after(marks.get(id)); }
  }
  /** -> one of these people, or null. again: what is filled now goes out first, so those lines count as empty. */
  async function pick(ps, again) {
    if (ps.length < 2) return ps[0] || null; const ls = lines(), can = (l, p) => (again ? (still(l) || !clean(l.get())) && clean(l.of(p, true)) : free(l, p)) && !long(l, p) && (!l.ask || (!again && tick.checked));
    const id = await dialog("Whose details?", el("div.mo-who", {}, ps.map((p) => { const c = ls.filter((l) => can(l, p)).length, b = el("button.btn.ghost", { type: "submit" }, el("bdi", {}, p.who), el("small", {}, c ? `${n(c)} to fill` : "Nothing to fill here")); b.b = { value: () => p.id }; b.disabled = !c; return b; })), [{ label: "Cancel", ghost: true, value: () => null }]);
    return (id && people().find((x) => x.id === id)) || null; // it may be taken away in another tab
  }
  /** Details of one person on the page of another can do harm, such as a wrong blood group. again: a name that was filled goes out, so it does not count. */
  async function agree(p, again) {
    const ls = lines(), l = named(ls), name = typedName(ls), its = valueOf(p, "name"), key = p.id + name; if (!name || (again && still(l)) || sameName(name, its) || fine === key) return true;
    const ok = await dialog(`This page is for ${name}`, el("p", {}, `You chose the details of ${its || p.who}. Fill them in anyway?`), [{ label: "Do not fill", value: () => null }, { label: "Fill anyway", ghost: true, value: () => true }]); if (ok) fine = key; return !!ok;
  }
  async function run() { const add = only, p = await pick(whose(able())); if (!p || !(await agree(p))) { draw(); return go.focus({ preventScroll: true }); } fill(p, add || tick.checked); }
  /** Another person takes the place of this one. Nothing changes before the choice is made. */
  async function other() { const p = await pick(able().filter((x) => x.id !== by), true); if (!p || !(await agree(p, true))) return [...said.querySelectorAll("button")].at(-1)?.focus({ preventScroll: true }); undo(); fill(p, false); }
  function fill(p, asked) {
    const all = lines().filter((l) => free(l, p)), big = all.filter((l) => long(l, p)), wait = all.filter((l) => l.ask && !asked), now = all.filter((l) => !big.includes(l) && !wait.includes(l)), ids = (l) => l.map((x) => x.id); info = { who: p.who, stay: ids(lines().filter((l) => !(l.id in did) && clean(l.get()) && val(l, p) && !same(l.get(), l.of(p)))), wait: ids(wait), big: ids(big) };
    if (now.length) { by = p.id; const o = {}; for (const l of now) did[l.id] = [l.was ? l.was() : l.get(), (o[l.id] = val(l, p))]; put(o, false); if (active()?.id !== p.id) use(p.id); }
    for (const l of lines()) if (l.id in did) for (let d = at(l.id)?.closest("details"); d; d = d.parentElement.closest("details")) d.open = true;
    tick.checked = false; draw(true); (said.querySelector("button") || go).focus({ preventScroll: true }); said.scrollIntoView({ block: "nearest" });
  }
  /** Takes out what was filled. A line that was changed since then is the person's own and stays. */
  function undo() { const o = {}; for (const l of lines()) if (still(l)) o[l.id] = did[l.id][0]; did = {}; info = null; by = ""; put(o, true); draw(); if (!go.hidden) go.focus({ preventScroll: true }); }

  /* Keeping what was typed */
  function have() { return typed().map((x) => ({ ...x, f: FIELDS.find((f) => f.k === x.k), v: clean(x.v).slice(0, 400) })).filter((x) => x.v).map((x) => ({ ...x, t: x.own || x.t || x.f.t })); }
  async function save() {
    const l = have(), ps = people(), full = clean(l.find((x) => x.k === "name")?.v), first = full.split(/\s+/).find((x) => !/^.{0,4}\.$/.test(x) && x.length > 1) || full; if (!l.length) return draw();
    const who = el("input", { type: "text", id: "mo-who", maxlength: "40", autocomplete: "off", dir: "auto" }), whoF = el("div.mo-f", {}, el("label", { for: "mo-who" }, "Whose details are these?"), who), sel = ps.length > 0 && el("select", { id: "mo-for", onchange: () => (whoF.hidden = !!sel.value) }, ps.map((p) => el("option", { value: p.id }, p.who)), el("option", { value: "" }, "Another person")), bad = el("p.bad", { role: "alert", hidden: true }); who.value = first || "Me"; whoF.hidden = !!sel;
    const rows = l.map((x) => { const i = el("input", { type: "checkbox" }); i.checked = !x.f?.hide; return [i, x, el("label.mo-i", {}, i, el("span", {}, el("b", {}, x.t), el("span", { dir: "auto" }, x.f?.hide ? "••••••" : x.v)))]; });
    const r = await dialog("Save these for other forms?", el("div", {}, el("p", {}, "They go into My details, in this browser only. Then one tap fills them in."), rows.map((x) => x[2]), sel && el("div.mo-f", {}, el("label", { for: "mo-for" }, "Save them for"), sel), whoF, bad), [{ label: "Save", value: () => { const v = rows.filter(([i]) => i.checked).map((x) => x[1]); if (v.length) return v; bad.textContent = "Tick at least one line."; bad.hidden = false; return false; } }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!r) return ask.focus({ preventScroll: true });
    const old = sel && people().find((p) => p.id === sel.value), p = old ? structuredClone(old) : { id: uid(), who: clean(who.value) || "Me", f: {}, own: [], same: false };
    const f = {}, own = []; for (const x of r) if (x.k && x.k !== "address") { if (!p.f[x.k]) p.f[x.k] = f[x.k] = x.v; } else if (!p.own.some((y) => same(y.t, x.t))) { const o = { k: x.k || uid(), t: x.t, v: x.v }; p.own.push(o); own.push({ ...o }); } // a whole address is not cut into town and postcode by guessing
    if (!keep(p)) { toast("This browser could not save them. Its storage may be full or turned off."); return ask.focus({ preventScroll: true }); }
    kept = { id: p.id, t: `Saved in My details for ${p.who.replace(/\.$/, "")}.`, undo: () => {
      // Only what this put in goes out again. The person is read anew, for another tab may have added or changed something since.
      kept = null; const q = people().find((x) => x.id === p.id); if (q) { for (const k in f) if (q.f[k] === f[k]) delete q.f[k]; q.own = q.own.filter((y) => !own.some((o) => o.k === y.k && o.t === y.t && o.v === y.v)); if (old || Object.keys(q.f).length || q.own.length) keep(q); else drop(q.id); }
      draw(); if (!ask.hidden) ask.focus({ preventScroll: true }); } }; draw(); ksaid.querySelector("button")?.focus({ preventScroll: true });
  }
  live.add(function again() { if (box.isConnected || after.isConnected) draw(); else live.delete(again); });
  return { box, after, draw, reset() { did = {}; info = null; by = fine = ""; kept = null; shown = false; draw(); } };
}
