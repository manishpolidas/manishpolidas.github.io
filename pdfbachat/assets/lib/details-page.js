// The page "My details" (my-details). The data is in details.js. Look: details.css.
// It saves at every letter. Before each save it reads what is kept and joins the two, so a second tab or another tool never loses a line. When the browser refuses, everything stays on this page and is tried again.
import { el, uid, plural } from "./core.js";
import { dialog, toast } from "./ui.js";
import { BASE, button, copy } from "./kit.js";
import { FIELDS, people, active, use, keep, drop, onDetails, valueOf, dateText, secret } from "./details.js";

/** Shown or not, with its place kept, so that no box moves while someone types. */
const see = (n, on) => { n.style.visibility = on ? "" : "hidden"; };
const F = new Map(FIELDS.map((f) => [f.k, f])), of = (g) => FIELDS.filter((f) => f.g === g).map((f) => f.k), MOST = 40;
/** Open at once: what nearly every form asks. All others are folded. Income stands with the bank, so that one line can come before everything that is shown as dots. */
const FIRST = ["name", "dob", "gender", "phone", "email"], SPLIT = ["first", "middle", "last"];
const FOLDS = [["about", "More details", ["phone2", "birthplace", "nation", "marital", "blood"]], ["perm", "Permanent address", of("perm")], ["family", "Family", of("family")], ["work", "Work and study", of("work").filter((k) => k !== "income")], ["bank", "Bank and income", [...of("bank"), "income"]], ["ids", "ID numbers", of("ids")]];
const CAPS = { email: "none", name: "words", ...Object.fromEntries(of("ids").map((k) => [k, "characters"])) }, DOTS = (v) => "•".repeat(Math.min(12, v.length)), flat = (v) => v.replace(/\s*\n\s*/g, ", "); // a box of one line would glue the lines of a kept address together
const q = (t) => `“\u2068${t}\u2069”`, val = (p, k) => p?.f[k] || "", fresh = (who = "Me") => ({ id: uid(), who, same: false, f: {}, own: [] }), empty = (p) => !Object.values(p.f).some((v) => v.trim()) && !p.own.some((x) => x.t.trim() || x.v.trim());
const today = () => { const d = new Date(), z = (n) => String(n).padStart(2, "0"); return `${d.getFullYear()}-${z(d.getMonth() + 1)}-${z(d.getDate())}`; }, dateOk = (v) => /^\d{4}-/.test(v) && v >= "1850" && v <= today();
/** What is kept now as text, "" for nothing, null when the browser does not let it be read. */
const raw = () => { try { return localStorage.getItem("pb-details") || ""; } catch { return null; } };

/** Something is kept, but no person can be read from it. */
const damaged = () => !!raw() && !people().length, BROKEN = "The saved details could not be read. Typing starts new ones.";

/** mine: on this page. was: as last seen in storage. now: in storage. What was not changed here follows storage. hold: the box being typed in stays as it is. */
function join(mine, was, now, hold) {
  const pick = (a, b, c, k) => (a !== b || (hold && k === hold) ? a : c), p = { id: mine.id, who: pick(mine.who, was.who, now.who), same: pick(mine.same, was.same, now.same), f: {}, own: [] }, at = (l, k) => l.own.find((x) => x.k === k);
  for (const k of F.keys()) { const v = pick(val(mine, k), val(was, k), val(now, k), k); if (v) p.f[k] = v; }
  for (const x of mine.own) { const w = at(was, x.k), n = at(now, x.k); if (!n && w && w.t === x.t && w.v === x.v && hold !== x.k) continue; p.own.push(n && w ? { k: x.k, t: pick(x.t, w.t, n.t, x.k), v: pick(x.v, w.v, n.v, x.k) } : x); }
  for (const n of now.own) if (!at(mine, n.k) && !at(was, n.k)) p.own.push({ ...n }); return p;
}

function mount(root) {
  let list = people(), P = active() && list.find((p) => p.id === active().id), base = new Map(list.map((p) => [p.id, structuredClone(p)])), seen = raw(), failed = seen === null, typing = "", mine = false;
  const rows = new Map(), folds = new Map(), lines = new Map(); if (!P) list.push((P = fresh()));

  /* ---------- Keeping ---------- */
  /** Takes in what is kept now. true: the person on the screen was deleted elsewhere, so nothing of them stays here. */
  function sync() {
    const r = raw(); if (r === null || r === seen) return false; seen = r; const now = people(), { id, who: called } = P, away = base.has(id) && !now.some((p) => p.id === id);
    list = list.flatMap((p) => { const n = now.find((x) => x.id === p.id), w = base.get(p.id); return n ? [join(p, w || n, n, p.id === id && typing)] : w ? [] : [p]; });
    for (const n of now) if (!list.some((p) => p.id === n.id)) list.push(structuredClone(n)); base = new Map(now.map((p) => [p.id, p]));
    if (away) { if (!list.length) list.push(fresh()); P = list.find((p) => p.id === active()?.id) || list[0]; wipe(); tell(damaged() ? BROKEN : now.length ? `${q(called)} was deleted in another tab.` : "Your details were deleted in another tab or with “Clear what this site saved”."); }
    else if (now.length && !base.has(id) && empty(P)) { list = list.filter((p) => p.id !== id); P = list.find((p) => p.id === active().id); tell(); } else P = list.find((p) => p.id === id);
    return away;
  }
  const shut = (open) => { for (const r of [...rows.values(), ...lines.values()]) { r.shown = false; if (open) r.open = false; } };
  /** Empties every box at once, also a date that is only half typed. */
  function wipe() { typing = ""; shut(true); for (const r of rows.values()) r.i.value = ""; toast.off?.(); }
  const quiet = (fn) => { mine = true; try { return fn(); } finally { mine = false; } }, noted = () => { seen = raw(); base = new Map(people().map((p) => [p.id, p])); };
  function save() {
    if (sync()) return paint();
    // One person with nothing in it is nothing to keep
    if (list.length === 1 && P.who === "Me" && empty(P)) failed = raw() === null || (base.has(P.id) && !quiet(() => drop(P.id)));
    else { const late = failed ? list.filter((p) => p !== P) : []; failed = !quiet(() => [...late, P].every((p) => keep(p))); }
    if (!failed) noted(); paint();
  }
  const follow = () => { if (!mine) { sync(); paint(); } };
  onDetails(follow); addEventListener("pageshow", follow); document.addEventListener("visibilitychange", () => { if (!document.hidden) return follow(); shut(); paint(); }); // a number opened with Show closes when the person looks elsewhere
  const atRisk = () => list.some((p) => !empty(p) && failed && JSON.stringify(p) !== JSON.stringify(base.get(p.id)));
  addEventListener("beforeunload", (e) => { if (atRisk()) e.preventDefault(); });

  /* ---------- One box ---------- */
  const link = (t, label, fn) => el("button.lnk", { type: "button", "aria-label": label, onclick: fn }, t), copied = async (t) => toast((await copy(t)) ? "Copied" : "This browser did not let it be copied");
  const next = (e) => { if (e.key !== "Enter" || e.isComposing || e.target.tagName !== "INPUT" || e.target.type === "checkbox") return; e.preventDefault(); if (e.target.readOnly) return e.target.click(); const v = [...form.querySelectorAll("input,select")].filter((x) => x.getClientRects().length), n = v[v.indexOf(e.target) + 1]; n?.focus(); };
  function box(k) {
    const f = F.get(k), id = "myd-" + k, note = f.type === "date" && el("p.small", { id: id + "-n", role: "status" }), r = { f, shown: false };
    r.i = f.opts ? el("select", { id }, el("option", { value: "" }, "Not chosen"), f.opts.map((o) => el("option", { value: o }, o))) : el("input", { id, type: f.type || "text", autocomplete: f.ac || "off", autocapitalize: CAPS[k], spellcheck: "false", maxlength: f.type === "date" ? null : "400", enterkeyhint: "next", dir: /^(tel|email|date)$/.test(f.type) ? null : "auto", ...(note && { min: "1850-01-01", max: today(), "aria-describedby": id + "-n" }) });
    const set = () => {
      if (r.i.readOnly) return; const v = r.i.value; if (note && (r.i.validity.badInput || (v && !dateOk(v)))) return; // half a date never replaces a whole one
      typing = k; if (v) P.f[k] = v; else delete P.f[k]; save();
    };
    r.i.addEventListener("input", set); r.i.addEventListener("change", () => { set(); if (note) dateNote(r); });
    r.i.addEventListener("blur", () => { if (typing === k) { typing = ""; follow(); } });
    if (f.hide) { r.see = link("Show", "Show " + f.t, () => { r.shown = !r.shown; r.open = false; paint(); if (r.shown) r.i.focus(); }); r.i.addEventListener("click", () => { if (r.i.readOnly) { r.shown = true; paint(); } }); } // a tap on the dots asks for the number too
    r.copy = link("Copy", "Copy " + f.t, () => copied(valueOf(P, k))); r.note = note;
    r.n = el("div.fld.myd-f", {}, el("label", { for: id }, f.t, f.hint && el("small", {}, f.hint)), r.i, note, el("span.myd-do", {}, r.see, r.copy)); // the box comes first for the Tab key, the style puts the buttons above it
    // A number typed into an empty box can be read until the person leaves it
    if (f.hide) { r.n.addEventListener("focusin", () => { if (!val(P, k)) r.open = true; }); r.n.addEventListener("focusout", (e) => { if (r.open && !r.n.contains(e.relatedTarget)) { r.open = false; paint(); } }); }
    rows.set(k, r); return r.n;
  }
  function dateNote(r) {
    const v = r.i.value, a = +valueOf(P, "age"), t = r.i.validity.badInput ? "This date is not complete, so it is not saved." : v && !dateOk(v) ? "Check the year. This date is not saved." : v ? dateText(v, "text") + (a ? `, ${plural(a, "year")} old` : "") : "";
    if (r.note.textContent !== t) r.note.textContent = t; r.note.classList.toggle("bad", / not saved/.test(t));
  }

  /* ---------- Lines the person names ---------- */
  function line(x) {
    const o = { k: x.k, shown: false, open: false }, at = () => P.own.find((y) => y.k === x.k), put = (n) => () => { const y = at(); if (!y || o[n].readOnly) return; if (n === "v") o.open = true; typing = x.k; y[n] = o[n].value; save(); }, i = (n, t, ph) => el("input", { type: "text", id: `myd-${x.k}-${n}`, "aria-label": t, placeholder: ph, autocomplete: "off", spellcheck: "false", maxlength: n === "t" ? "80" : "400", dir: "auto", enterkeyhint: "next", oninput: put(n), onblur: () => { if (typing === x.k) { typing = ""; follow(); } } });
    o.t = i("t", "What it is", "Such as Roll number"); o.v = i("v", "Text or number", "Text or number"); o.v.addEventListener("click", () => { if (o.v.readOnly) { o.shown = true; paint(); } }); o.see = link("Show", "Show this line", () => { o.shown = !o.shown; o.open = false; paint(); if (o.shown) o.v.focus(); }); o.copy = link("Copy", "Copy this line", () => copied(at().v)); o.note = el("p.small.bad", { role: "status", hidden: true }, "Say what it is. Without that, this line is not saved.");
    o.n = el("div.myd-line", { role: "group", "aria-label": "Your own line" }, o.t, o.v, el("span.myd-do", {}, o.see, o.copy, link("Delete", "Delete this line", () => {
      const j = P.own.findIndex((y) => y.k === x.k), y = P.own[j], who = P.id; P.own.splice(j, 1); save(); addB.focus(); if (y.t || y.v) toast("Line deleted", { label: "Undo", run() { const p = list.find((z) => z.id === who); if (!p) return; p.own.splice(j, 0, y); go(who); save(); } });
    })), o.note); o.n.addEventListener("focusin", () => { if (!at()?.v) o.open = true; }); o.n.addEventListener("focusout", (e) => { if (!o.n.contains(e.relatedTarget)) o.open = false; setTimeout(paint); }); return o;
  }
  function drawLines() {
    const had = document.activeElement; for (const [k, o] of lines) if (!P.own.some((x) => x.k === k)) { o.n.remove(); lines.delete(k); }
    P.own.forEach((x, j) => { let o = lines.get(x.k); if (!o) lines.set(x.k, (o = line(x))); if (ownBox.children[j] !== o.n) ownBox.insertBefore(o.n, ownBox.children[j] || null); const hide = !!x.v && secret(x), dots = hide && !o.shown && !o.open, show = { t: flat(x.t), v: dots ? DOTS(x.v) : flat(x.v) }; o.v.readOnly = dots; for (const n of ["t", "v"]) if (o[n].value !== show[n]) o[n].value = show[n]; see(o.see, hide); o.see.textContent = dots ? "Show" : "Hide"; o.see.setAttribute("aria-label", `${o.see.textContent} ${x.t || "this line"}`); see(o.copy, x.v.trim()); if (!o.n.contains(had)) o.note.hidden = !(x.v.trim() && !x.t.trim()); });
    addB.disabled = P.own.length >= MOST;
  }

  /* ---------- People ---------- */
  const takes = (n, but) => list.some((p) => p.id !== but && p.who.trim().toLowerCase() === n.toLowerCase());
  async function askName(title, label, old = "", but, more) {
    const i = el("input", { type: "text", id: "myd-who", maxlength: "40", autocomplete: "off", dir: "auto", value: old, "aria-describedby": "myd-who-e", oninput: () => { err.hidden = true; } }), err = el("p.bad", { id: "myd-who-e", role: "alert", hidden: true }), bad = (t) => { err.textContent = t; err.hidden = false; i.focus(); return false; };
    const p = dialog(title, el("div", {}, el("div.fld.ar", {}, el("label", { for: "myd-who" }, "Name for this list", el("small", {}, "Such as Child or Mother. It is not put on any form.")), i), err, more), [{ label, value: () => { const n = i.value.trim(); return !n ? bad("Type a word or a name.") : takes(n, but) ? bad("You already have one with that name.") : n; } }, { label: "Cancel", ghost: true }]); i.focus(); i.select(); return p;
  }
  /** Shows one person. Numbers are dots again. */
  function go(id) { sync(); const p = list.find((x) => x.id === id); if (!p) return paint(); typing = ""; if (p !== P) { shut(true); tell(damaged() ? BROKEN : ""); } P = p; if (base.has(id) && !failed) { quiet(() => use(id)); seen = raw(); } paint(); }
  async function add() {
    const from = P, tick = el("input", { type: "checkbox", id: "myd-same" }), has = of("home").some((k) => val(from, k)), n = await askName("Add a person", "Add", "", "", has && el("label.myd-tick", {}, tick, el("span", { dir: "auto" }, `Copy the address of ${q(from.who)}`))); if (!n) return;
    const p = fresh(n); if (has && tick.checked) { sync(); if (list.some((x) => x.id === from.id)) for (const k of of("home")) if (val(from, k)) p.f[k] = from.f[k]; } list.push(p); go(p.id); save(); rows.get("name").i.focus();
  }
  async function rename() { const id = P.id, n = await askName("Rename", "Rename", P.who, id), p = list.find((x) => x.id === id); if (!n || !p) return; go(id); P.who = n; save(); nameB.focus(); }
  /** Puts a person back where they stood. details.js adds at the end, so the order is set in one write; if that fails, only the order differs. */
  function backAt(p, i) {
    list.splice(i, 0, p); go(p.id); save(); if (failed || !base.has(p.id)) return;
    try { const v = JSON.parse(raw()), at = (x) => list.findIndex((y) => y.id === x.id); v.list.sort((a, b) => at(a) - at(b)); localStorage.setItem("pb-details", JSON.stringify(v)); quiet(() => use(p.id)); noted(); } catch { /* it is kept, at the end */ }
  }
  async function remove() {
    const id = P.id; if (!(await dialog(`Delete all details of ${q(P.who)}?`, "", [{ label: "Delete", value: () => true }, { label: "Keep", ghost: true }]))) return delB.focus();
    const p = list.find((x) => x.id === id); if (!p) return; const i = list.indexOf(p), broken = damaged(), was = base.has(id) || broken; if (was && !quiet(() => drop(p.id))) { failed = true; paint(); return toast("This browser did not let it be deleted"); }
    list = list.filter((x) => x !== p); noted(); const blank = !list.length && fresh(); if (blank) list.push(blank); go((list.find((x) => x.id === active()?.id) || list[0]).id); (who.querySelector("[aria-pressed=true]") || addP).focus({ preventScroll: true }); who.scrollIntoView({ block: "nearest" });
    tell("Letters, drafts and papers you filled are kept apart. ", el("a", { href: BASE() + "clear-browser/" }, "Clear what this site saved"), " removes them."); if (broken) return toast("Your details are deleted");
    toast(blank ? "Your details are deleted" : `${q(p.who)} is deleted`, { label: "Undo", run() { if (blank && empty(blank)) list = list.filter((x) => x.id !== blank.id); backAt(p, i); tell(); } });
  }

  /* ---------- The page ---------- */
  const who = el("div.myd-who", { role: "group", "aria-label": "Whose details" }), addP = button("Add a person", add), said = el("span"), state = el("span", { role: "status" }, said), again = link("Try again", "Try to save again", save), name = el("b", { dir: "auto" }), useA = el("a.lnk", { href: "#myd-use" }, "Use in a form"), bar = el("div.myd-bar", {}, el("div", {}, name, " ", state), again, useA), news = el("p.myd-news", { role: "status" });
  /** One message under the bar. It stays until another person is chosen, so that no box moves while someone types. */
  function tell(...t) { news.replaceChildren(...t.filter(Boolean)); }
  const split = el("details.plus.myd-split", {}, el("summary", {}, "My form asks for first and last name apart"), el("p.small", {}, "Some forms ask for them apart. Where a grey word is right, leave the box empty."), el("div.myd-grid", {}, SPLIT.map(box)));
  const fold = (id, t, ...kids) => { const n = el("small"), d = el("details.myd-fold", {}, el("summary", {}, el("b", {}, t), n), ...kids); folds.set(id, { d, n }); return d; }, inFold = ([id, t, ks]) => fold(id, t, el("div.myd-grid", {}, ks.map(box)));
  const same = el("input", { type: "checkbox", onchange: () => { P.same = same.checked; save(); } }), addr = link("Copy whole address", "Copy whole address", () => copied(valueOf(P, "address"))), ownBox = el("div"), addB = button("Add a line", () => { const x = { k: uid(), t: "", v: "" }; P.own.push(x); paint(); lines.get(x.k).t.focus(); });
  const own = fold("own", "Anything else", el("p.small", {}, "What else your forms ask for, such as a roll number or a member number."), ownBox, el("p.acts", {}, addB)), at = FOLDS.findIndex((x) => x[0] === "bank");
  const form = el("form.myd-form", { autocomplete: "on", onsubmit: (e) => e.preventDefault(), onkeydown: next },
    el("section.step", {}, el("h2", {}, "Asked most often"), el("p.small", {}, "Fill in what you like. You can stop at any time and come back."), box("name"), split, el("div.myd-grid", {}, FIRST.slice(1).map(box))),
    el("section.step", {}, el("div.myd-head", {}, el("h2", {}, "Address"), addr), el("div.myd-grid", {}, of("home").map(box)), el("label.myd-tick", {}, same, el("span", {}, "Permanent address is the same"))),
    el("section.step", {}, el("h2", {}, "Asked now and then"), FOLDS.slice(0, at).map(inFold), own, el("p.note", {}, "The dots hide these only from people beside you. Anyone who uses this browser can open them."), FOLDS.slice(at).map(inFold)));
  const nameB = button("Rename", rename), delB = button("", remove);
  root.append(el("div.plate.work.myd-page", {}, el("div.myd-top", {}, who, addP), bar, news, el("p.small.myd-say", {}, "Kept only in this browser and never sent to us. On a shared phone, other people can read it."), form, el("section.step", { id: "myd-use", tabindex: "-1" }, el("h2", {}, "Fill a form with these"), el("p", {}, "Open your PDF there. Then tap Use my details."), el("p.acts", {}, el("a.btn", { href: BASE() + "fill-pdf-form/" }, "Fill a PDF form"), el("a.btn.ghost", { href: BASE() + "edit-pdf/" }, "Write on a PDF"))), el("p.acts.myd-end", {}, nameB, delB)));

  function paint() {
    const sig = JSON.stringify(list.map((p) => [p.id, p.who])), on = who.contains(document.activeElement) && document.activeElement.dataset.id;
    if (who.dataset.sig !== sig) { who.dataset.sig = sig; who.replaceChildren(...list.map((p) => el("button.btn.ghost.small", { type: "button", "data-id": p.id, dir: "auto", onclick: () => go(p.id) }, p.who))); if (on) [...who.children].find((b) => b.dataset.id === on)?.focus(); }
    for (const b of who.children) b.setAttribute("aria-pressed", String(b.dataset.id === P.id));
    for (const [k, r] of rows) {
      const v = val(P, k), dots = !!r.f.hide && !!v && !r.shown && !r.open, t = dots ? DOTS(v) : flat(v); if (r.f.opts && v && ![...r.i.options].some((o) => o.value === v)) r.i.append(el("option", { value: v }, v)); if (r.f.hide) { r.i.readOnly = dots; see(r.see, v); r.see.textContent = dots ? "Show" : "Hide"; r.see.setAttribute("aria-label", `${dots ? "Show" : "Hide"} ${r.f.t}`); }
      if (r.i.value !== t && !(r.note && document.activeElement === r.i && typing)) r.i.value = t; see(r.copy, v.trim()); if (r.note && document.activeElement !== r.i) dateNote(r); if (SPLIT.includes(k) || k === "name") r.i.placeholder = v ? "" : valueOf(P, k);
    }
    same.checked = P.same; see(addr, valueOf(P, "address")); drawLines(); folds.get("perm").d.hidden = P.same;
    for (const [id, , ks] of FOLDS) { const n = ks.filter((k) => val(P, k).trim()).length; folds.get(id).n.textContent = n ? `${n} of ${ks.length} filled` : "Optional"; } const n = P.own.filter((x) => x.t.trim() && x.v.trim()).length; folds.get("own").n.textContent = n ? `${n} filled` : "Optional";
    const off = failed, t = off ? "Not saved. The storage of this browser is full or turned off. What you type stays on this page until you close it." : base.has(P.id) ? "Saved in this browser" : "Saves by itself";
    name.textContent = P.who; if (said.textContent !== t) said.textContent = t; bar.classList.toggle("off", off); again.hidden = !off; useA.hidden = off; see(useA, base.has(P.id)); delB.textContent = `Delete ${q(P.who)}`; delB.disabled = empty(P) && !base.has(P.id) && list.length === 1 && !damaged();
  }
  if (damaged()) tell(BROKEN); paint();
}
export default { "my-details": { mount } };
