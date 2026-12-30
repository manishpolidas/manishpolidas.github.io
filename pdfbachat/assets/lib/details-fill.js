// "Use my details" in Fill PDF form: puts what the person typed once in My details into the boxes of a form. Which box wants what: details-match.js. Look: details-fill.css.
import { el, uid, items, plural } from "./core.js";
import { toast } from "./ui.js";
import { FIELDS, people, active, use, keep, drop, onDetails, valueOf, dateText, filled, secret } from "./details.js";
import { match, keyFor } from "./details-match.js";

const FLD = new Map(FIELDS.map((x) => [x.k, x])), DOTS = "••••••••", boxes = (n) => plural(n, "box").replace(/boxs$/, "boxes"), PAGE = () => document.documentElement.dataset.base + "my-details/";
const btn = (t, fn, at = {}, cls = ".ghost.small") => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, t), low = (s) => String(s).trim().toLowerCase();
/** Names a program gave a box, which tell a person nothing: "Text 12", "undefined 3". */
const JUNK = /^(?:text|text ?field|text ?box|field|untitled|undefined|check ?box|button|radio|group|combo|combo ?box|list|list ?box|drop ?down|fill|box|tx|cb|[a-z])?[\s\d._-]*$/i;
const ready = () => people().filter((p) => filled(p).length), nameOf = (p) => { const n = valueOf(p, "name"); return !n ? p.who : p.who === "Me" || low(n) === low(p.who) ? n : `${p.who} (${n})`; };
/** The person in a sentence. No name typed: "you" and "your details". */
const called = (p) => valueOf(p, "name") || (p.who === "Me" ? "you" : p.who), whose = (p) => (called(p) === "you" ? "your details" : `${called(p)}'s details`), cap = (t) => t[0].toUpperCase() + t.slice(1);
/** Parts and joins that match() can give but that are no line of My details. */
const PART = { day: "Day of birth", month: "Month of birth", year: "Year of birth", age: "Age", address: "Whole address", paddress: "Whole permanent address" };
/** Nothing of the person's own in it: empty, only a pattern like __/__/____, or a list that still says "Choose one". */
const empty = (q) => (Array.isArray(q.val) ? !q.val.length : !q.val || (q.k !== "radio" && q.k !== "check" && /^[\s_./-]*$/.test(q.val)) || (q.k === "drop" && JSON.stringify(q.val) === q.was && /^(?:-+\s*)?(?:please|select|choose|pick)\b/i.test(q.val)));
/** The value as this box can take it: {v, cut: letters that fit when not all do}. null when it cannot. */
function fits(q, v) {
  if (q.ro || q.pass || v == null || v === "" || v === false) return null;
  if (q.k === "check") return v === true || !/^(?:no|off|false|0)$/i.test(v) ? { v: true } : null;
  const one = q.opts && (q.opts.includes(v) ? v : q.opts.find((o) => low(o) === low(v)));
  if (q.opts && !q.edit) return one == null ? null : { v: q.many ? [one] : one };
  v = String(one ?? v); if (!q.multi) v = v.replace(/\s*\n\s*/g, ", ");
  if (!q.max || v.length <= q.max) return { v };
  const bare = v.replace(/[\s./,-]/g, ""); if (/\d/.test(v) && !/[^\d\s./,+()-]/.test(v)) return bare.length <= q.max ? { v: bare } : null; // half a number, date or email is of no use
  return /@|\d{4}/.test(v) ? null : { v: v.slice(0, q.max).trim(), cut: q.max };
}
const same = (q, v) => (Array.isArray(v) ? JSON.stringify(v) === JSON.stringify(q.val) : typeof v === "string" ? low(v) === low(q.val) : v === q.val);
const words = (q, v) => (v === true ? "Tick this box" : [].concat(v).join(", "));

/* ---------- What is printed beside the boxes ---------- */
/** For every box the words on the page that name it, {here: beside or above it, nearest first, head: the heading over it}. */
async function labels(list, v, spots) {
  const res = new Map(), at = new Map(); list = list.filter((q) => spots.get(q)?.length); for (const q of list) at.set(q, spots.get(q)[0]);
  for (const p of new Set([...at.values()].map((s) => s.p))) {
    const qs = list.filter((q) => at.get(q).p === p), all = list.flatMap((q) => spots.get(q).filter((s) => s.p === p)); let segs = [];
    try {
      for (const i of (await items(v.pages[p].js)).items) {
        if (!i.s.trim() || i.ang || i.field) continue; const l = segs.at(-1);
        if (l && Math.abs(l.y - i.y) < 2 && i.x - l.x - l.w < i.size * 1.2 && i.x > l.x && !all.some((s) => s.x > l.x + l.w - 3 && s.x + s.w < i.x + 3 && Math.abs(s.y + s.h / 2 - i.y + i.size * 0.35) < s.h / 2 + 2)) { l.s += (i.x - l.x - l.w > i.size * 0.16 ? " " : "") + i.s; l.w = i.x + i.w - l.x; } else segs.push({ s: i.s, x: i.x, y: i.y, w: i.w, size: i.size });
      }
    } catch (e) { console.warn(e); }
    segs = segs.map((s) => ({ ...s, s: s.s.replace(/[\s_.…]*[_.…]{3,}/g, " ").replace(/\s+/g, " ").trim() })).filter((s) => /\p{L}/u.test(s.s)); const used = new Set(), own = new Map();
    for (const q of qs) if (q.k === "check" || q.k === "radio") for (const o of spots.get(q)) for (const s of segs) if (o.p === p && s.x >= o.x + o.w - 3 && s.x - o.x - o.w < 40 && Math.abs(s.y - s.size * 0.35 - o.y - o.h / 2) < o.h) used.add(s); // the words of a choice name no other box, and are no heading
    const caps = new Set(used), over = (b) => segs.filter((s) => !caps.has(s) && s.y <= b.y + 3 && b.y - s.y < s.size * 1.5 && s.x < b.x + b.w && s.x + s.w > b.x).sort((s, t) => t.y - s.y || Math.abs(s.x - b.x) - Math.abs(t.x - b.x))[0], below = (b) => segs.filter((s) => !caps.has(s) && s.y > b.y + b.h && s.y - s.size - b.y - b.h < 6 && s.x < b.x + b.w && s.x + s.w > b.x).sort((s, t) => s.y - t.y)[0];
    // Some forms print the name of a box below it. Then more boxes have words below than above, and what is above belongs to the row before.
    let sum = 0; for (const q of qs) if (q.k !== "check" && q.k !== "radio") { const b = at.get(q); sum += !!below(b) - !!over(b); } const flip = sum > 0;
    for (const q of qs) {
      const b = at.get(q), tick = q.k === "check" || q.k === "radio", mid = b.y + b.h / 2, on = (s) => s.y > b.y - 1 && s.y - s.size * 0.7 < b.y + b.h + 1, free = (x1, x2) => !all.some((o) => o !== b && o.x + o.w > x1 + 2 && o.x < x2 - 2 && Math.abs(o.y + o.h / 2 - mid) < Math.max(4, b.h / 2));
      const left = segs.filter((s) => s.x + s.w <= b.x + 4 && on(s) && free(s.x + s.w, b.x)).sort((s, t) => t.x + t.w - s.x - s.w)[0], right = tick && segs.filter((s) => s.x >= b.x + b.w - 3 && on(s) && s.x - b.x - b.w < 40).sort((s, t) => s.x - t.x)[0];
      const [above, under] = flip && !tick ? [below(b), over(b)] : [over(b), below(b)];
      const near = left && b.x - left.x - left.w < 60 ? [left, above] : [above, left], got = (q.k === "radio" ? [...near, right] : [right, ...near]).filter(Boolean); if (!got.length && under && !flip) got.push(under); own.set(q, got); if (got[0]) used.add(got[0]); if (tick && got[1]) used.add(got[1]);
    }
    qs.forEach((q) => {
      const b = at.get(q), got = own.get(q), heads = segs.filter((s) => !used.has(s) && got[0] !== s && s.y < b.y && s.s.length < 60).sort((s, t) => t.y - s.y);
      const line = heads.filter((s) => Math.abs(s.y - heads[0].y) < 3), mine = line.filter((s) => s.x < b.x + b.w).sort((s, t) => t.x - s.x)[0] || line[0]; // headings side by side: the one of this column
      res.set(q, { own: got[0]?.s || "", near: { here: got.map((s) => s.s), head: mine?.s || "" } });
    });
  }
  return res;
}

/* ---------- New answers, to keep ---------- */
/** A made-up person with every box full. What match() puts where then shows what each box asks for, and how it wants a date. */
const PROBE = { id: "probe", who: "Me", same: false, own: [], f: { ...Object.fromEntries(FIELDS.map((x) => [x.k, x.opts ? x.opts[0] : x.type === "tel" ? "9876543210" : "Sample"])), name: "Asha Rani Devi", first: "Asha", middle: "Rani", last: "Devi", dob: "1999-04-07", email: "a@b.co", pin: "110001", ppin: "110001", account: "123456789" } };
const MON = "jan feb mar apr may jun jul aug sep oct nov dec".split(" "), month = (s) => (/^\d+$/.test(s) ? +s : MON.indexOf(low(s).slice(0, 3)) + 1);
const isoOf = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return +y > 1000 && t.getUTCMonth() === m - 1 && t.getUTCDate() === +d ? t.toISOString().slice(0, 10) : ""; };
/** A date typed in a form -> "1999-04-07". how: the made-up date as this box wanted it, which tells the order. */
function dateOf(s, how) {
  const t = /^(\d{1,2})[\s-]*(\p{L}{3,})[\s.,-]*(\d{4})$/u.exec(s.trim()); if (t) return month(t[2]) ? isoOf(t[3], month(t[2]), t[1]) : "";
  const at = ["1999", "04", "07"].map((x) => String(how || "").indexOf(x)), ord = at.includes(-1) ? "dmy" : [..."ymd"].sort((a, b) => at["ymd".indexOf(a)] - at["ymd".indexOf(b)]).join(""); let g = s.match(/\d+/g) || [];
  if (g.length === 1 && g[0].length === 8) { let i = 0; g = [...ord].map((c) => g[0].slice(i, (i += c === "y" ? 4 : 2))); } if (g.length !== 3) return ""; const o = Object.fromEntries([...(g[0].length === 4 ? "ymd" : ord)].map((c, i) => [c, g[i]])); return isoOf(o.y, +o.m, +o.d);
}

let now = null; onDetails(() => now?.());
/** c: {list, v, spots: q -> its places on the page, set(q, value), show(q)}. Returns {box, end: goes under the result, left: goes above the save button, tool(q, row), edited(q), saving(), saved(), destroy()} */
export function details(c) {
  const box = el("div.mdf-bar"), end = el("div.plate.mdf-keep", { hidden: true }), { list, set } = c, marks = new Map(), rows = new Map(), hand = new Set(), no = new Set(), left = el("p.note.mdf-left", { role: "status", hidden: true }); const HIDE = (k) => secret(who?.own.find((x) => x.k === k) || k); let who = null, by = null, quiet = false, at = null, asks = [], print, open = null, dead = false;
  const say = el("span", { role: "status" }), undo = btn("Undo", back, { hidden: true }), walk = btn("Check them one by one", () => step(-1), { hidden: true }), line = el("div.mdf-say", { hidden: true }, say, el("p.acts", {}, undo, walk)), blind = el("p.small", { role: "status", hidden: true }), ask = el("div.mdf-ask", { hidden: true }), head = el("div.mdf-top");
  const tell = (t) => { say.textContent = t; line.hidden = !t; undo.hidden = walk.hidden = !marks.size; };
  const read = () => (print ||= labels(list, c.v, c.spots)), title = (q, pr) => (JUNK.test(q.label) && pr.get(q)?.own) || q.label, shown = (q, pr) => (q.tip && !JUNK.test(q.label) ? q.label : pr.get(q)?.own || q.label); // shown: the words the person can find on the page
  const mayFill = (q) => !q.ro && !q.pass && !q.unseen, forMatch = (pr, l = list.filter(mayFill)) => l.map((q) => ({ id: q.id, tip: q.tip || (JUNK.test(q.label) && !!pr.get(q)?.own), label: title(q, pr), name: q.name, k: q.k, opts: q.opts, max: q.max, comb: q.comb, multi: q.multi, page: q.ws[0]?.p ?? -1, near: pr.get(q)?.near || { here: [], head: "" } }));

  /* Marks on what came from the details, until the person changes it */
  const mark = (q, on) => { rows.get(q)?.classList.toggle("mdf-in", on); for (const s of c.spots.get(q) || []) s.n.classList.toggle("mdf-in", on && (q.k !== "radio" || s.opt === q.val)); };
  // by: whose values the marked boxes hold. A form never keeps the values of two people.
  function put(q, v, hide = false) { if (!marks.has(q)) marks.set(q, { old: q.val, hand: hand.has(q) }); marks.get(q).hide = hide; by = who; asks = asks.filter((a) => a.q !== q); rows.get(q).querySelector(".mdf-tag").textContent = `From ${whose(who)}`; set(q, v, null, true); hand.delete(q); mark(q, true); }
  const total = () => tell(`${boxes(marks.size)} filled for ${called(by)}. Check ${marks.size === 1 ? "it" : "each one"}.${told}`);
  function takeOut() { const n = marks.size; for (const [q, x] of marks) { set(q, x.old, null, true); if (x.hand) hand.add(q); mark(q, false); } marks.clear(); by = null; asks = []; blind.hidden = true; drawAsks(); stop(); return n; }
  function back() { const n = takeOut(); tell(`${boxes(n)} put back as ${n === 1 ? "it was" : "they were"}.`); head.querySelector(".mdf-go")?.focus(); }

  /* What the form itself had chosen in its lists */
  const PRE = new Set(list.filter((q) => /^(?:drop|list|radio)$/.test(q.k) && mayFill(q) && !empty(q))); let told = "";
  const untold = (q) => { if (PRE.delete(q)) rows.get(q)?.classList.remove("mdf-pre"); };
  function tellPre(pr) { const ls = [...PRE].filter((q) => !marks.has(q)); for (const q of ls) rows.get(q).classList.add("mdf-pre"); const t = ls.filter((q) => !asks.some((a) => a.q === q)).map((q) => shown(q, pr)); told = t.length ? ` ${boxes(t.length)} ${t.length === 1 ? "was" : "were"} already filled by the form: ${t.slice(0, 3).join(", ")}${t.length > 3 ? ` and ${t.length - 3} more` : ""}.` : ""; }

  /* One by one through the marked boxes. "Next" has the focus and not the box, so that no keyboard opens on a phone. */
  const next = btn("Next", () => step(list.indexOf(at))), count = el("span.small"), nav = el("div.mdf-nav", {}, next, count);
  const stop = () => { at = null; nav.remove(); };
  function step(i) {
    const q = list.find((x, k) => k > i && marks.has(x)); if (!q) { stop(); return (walk.hidden ? head.querySelector(".mdf-go") : walk).focus(); }
    const all = list.filter((x) => marks.has(x)), k = all.indexOf(q), row = rows.get(q), v = words(q, q.val); at = q; next.textContent = k + 1 < all.length ? "Next" : "Done"; count.textContent = `${k + 1} of ${all.length}`; next.setAttribute("aria-label", `${next.textContent}. This is ${q.label}: ${v === "Tick this box" ? "ticked" : v}`); row.append(nav); next.focus({ preventScroll: true }); row.scrollIntoView({ block: "center" });
  }

  /** The name of a detail, also of the parts and joins of one. */
  const same9 = (a, b) => !!a && String(a).replace(/[\s-]/g, "") === String(b).replace(/[\s-]/g, "");
  const what = (k, v) => PART[k] || (FLD.get(k)?.type === "tel" && String(v).replace(/\D/g, "").length < 6 ? "Country code" : FLD.get(k === "pan" && !same9(valueOf(who, "pan"), v) && same9(valueOf(who, "aadhaar"), v) ? "aadhaar" : k)?.t || filled(who).find((x) => x.k === k)?.t || "Best guess");
  const soft = (t) => (/^[A-Z][a-z]/.test(t) && !/^Aadhaar/.test(t) && !who.own.some((x) => x.t === t) ? t[0].toLowerCase() + t.slice(1) : t);
  /** Boxes nobody can see are never filled. Each is looked at alone, only to say how many there are. */
  function tellBlind(pr) { const n = [...c.ghosts, ...list.filter((q) => q.unseen)].filter((q) => !q.ro && !q.pass && empty(q) && match(forMatch(pr, [q]), who).size).length; blind.hidden = !n; blind.textContent = n ? `${n === 1 ? "1 box" : n + " boxes"} on this form cannot be seen on the page. ${n === 1 ? "It was" : "They were"} left empty.` : ""; }

  /* The one button */
  async function fill() {
    const go = head.querySelector(".mdf-go"); go.disabled = true; let n = 0;
    try {
      const pr = await read(); if (dead || !who) return; if (by && by.id !== who.id) takeOut(); stop(); left.hidden = true; const m = match(forMatch(pr), who); asks = [];
      for (const q of list) {
        const g = m.get(q.id), f = g && fits(q, g.v); if (!f || same(q, f.v)) continue;
        if (g.sure && !HIDE(g.k) && !f.cut && empty(q)) { put(q, f.v); n++; } else asks.push({ q, ...f, k: g.k, t: `Your ${soft(what(g.k, g.v))}, into the box ${shown(q, pr)}`, hide: HIDE(g.k), now: empty(q) ? "" : words(q, q.val), head: pr.get(q)?.near.head });
      }
      asks.sort((a, b) => !!a.now - !!b.now || a.hide - b.hide); drawAsks(); tellPre(pr); tellBlind(pr);
      if (n) total(); else tell((asks.length ? "Nothing was filled by itself. Look at the list below." : marks.size ? `All boxes that match ${whose(who)} are filled.` : `No empty box here matches ${whose(who)} for sure. Tap a box in the list, then My details beside it.`) + told);
    } finally { go.disabled = false; if (document.activeElement === document.body) go.focus({ preventScroll: true }); }
  }
  function drawAsks() {
    ask.hidden = !asks.length; if (!left.hidden) saving(); if (!asks.length) return ask.replaceChildren();
    const many = c.v.n > 1, twice = (a) => a.head && asks.some((b) => b !== a && b.t === a.t); // two boxes called "City" need their heading
    const take = (a, yes) => { const i = asks.indexOf(a); asks.splice(i, 1); if (yes) { put(a.q, a.v, a.hide); total(); } drawAsks(); (ask.querySelectorAll(".mdf-yes")[Math.min(i, asks.length - 1)] || (undo.hidden ? head.querySelector(".mdf-go") : undo)).focus({ preventScroll: !asks.length }); };
    const group = (t, ls, yes, no) => ls.length > 0 && [el("h3", {}, t), el("ul", { "aria-label": t }, ls.map((a) => {
      const val = el("span.mdf-v", {}, a.hide && !a.open ? el("span", { "aria-label": "Hidden" }, DOTS) : words(a.q, a.v));
      return el("li", { onfocusin: () => c.show(a.q) }, el("div", {}, el("b", {}, a.t, (many || twice(a)) && el("small", {}, " " + [twice(a) && a.head, many && `page ${a.q.ws[0].p + 1}`].filter(Boolean).join(", "))), a.now && el("small", {}, `Now it says: ${HIDE(a.k) && !a.open ? DOTS : a.now}`), a.now && el("small", {}, `In ${whose(who)}:`), val, a.hide && btn(a.open ? "Hide" : "Show", () => { a.open = !a.open; const i = asks.indexOf(a); drawAsks(); ask.querySelectorAll("li")[i].querySelector(".mdf-eye").focus(); }, { class: "lnk mdf-eye", "aria-label": `${a.open ? "Hide" : "Show"} ${a.t}` }), a.cut && el("small", {}, `Only the first ${a.cut} letters fit`)),
        el("p.acts", {}, btn(yes, () => take(a, true), { "aria-label": `${yes}: ${a.t}`, class: "btn ghost small mdf-yes" }), btn(no, () => take(a), { "aria-label": `${no}: ${a.t}` })));
    }))];
    const fresh = asks.filter((a) => !a.now), seen = fresh.filter((a) => !a.hide || a.open), others = asks.filter((a) => a.now); // "all" is never for boxes that hold an answer
    ask.replaceChildren(...[group("Not sure about these. Put them in?", fresh, "Put in", "Leave out"), fresh.length > 2 && el("p.acts", {}, seen.length > 1 && btn(seen.length < fresh.length ? "Put in all that are shown" : "Put in all", () => { for (const a of seen) put(a.q, a.v, a.hide); asks = asks.filter((a) => !seen.includes(a)); total(); drawAsks(); undo.focus(); }), btn("Leave out all", () => { asks = others; drawAsks(); (ask.querySelector(".mdf-yes") || head.querySelector(".mdf-go")).focus(); })), group("Replace what is there?", others, "Replace", "Keep")].flat().filter(Boolean));
  }
  /** Save was tapped, or an answer was given after that: says what is still open. Saving goes on. */
  function saving() { const n = asks.length; left.hidden = !n; left.textContent = n ? `${n === 1 ? "1 question is" : n + " questions are"} not answered. ${n === 1 ? "That box is" : "Those boxes are"} ${asks.some((a) => a.now) ? "left as " + (n === 1 ? "it was" : "they were") : "not filled"}.` : ""; }

  /* "My details" beside one box */
  function shut(focus) { if (!open) return; const o = open; open = null; o.pane.remove(); o.b.setAttribute("aria-expanded", "false"); o.row.classList.remove("mdf-open"); if (focus) o.row.querySelector("input,textarea,select").focus({ preventScroll: true }); }
  async function pick(q, row, b) {
    if (open?.q === q) return shut(true); shut(); const pr = await read(); if (dead || !who) return;
    const g = match(forMatch(pr), who).get(q.id), key = g?.k || keyFor(title(q, pr)), dob = who.f.dob, ls = [], seen = new Set(), add = (k, t, v) => { const f = fits(q, v); if (!f || (f.cut && q.max < 10) || seen.has(low(f.v))) return; seen.add(low(f.v)); ls.push({ k, t, ...f, v: f.v }); };
    if (by && by.id !== who.id) takeOut();
    if (g) add(g.k, what(g.k, g.v), g.v); else if (key) add(key, what(key, valueOf(who, key)), valueOf(who, key));
    for (const x of filled(who)) { add(x.k, x.t, x.v); if (x.k === "dob") { add("dob", "Date of birth in words", dateText(dob, "text")); add("dob", "Date of birth, month first", dateText(dob, "mdy")); add("dob", "Date of birth, year first", dateText(dob, "ymd", "-")); add("age", "Age", valueOf(who, "age")); } }
    const pane = el("div.mdf-pick", { id: "mdf-" + uid(), role: "group", "aria-label": `Details of ${nameOf(who)}`, onkeydown: (e) => {
      const all = [...pane.querySelectorAll(".mdf-one")], i = all.indexOf(document.activeElement), to = { ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: all.length - 1 }[e.key]; if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); return shut(true); } if (to != null && all[to]) { e.preventDefault(); all[to].focus(); }
    } }, ls.length ? ls.map((x) => {
      const val = el("b", {}, HIDE(x.k) ? DOTS : words(q, x.v)), one = el("button.mdf-one", { type: "button", onclick: () => { put(q, x.v, HIDE(x.k)); total(); drawAsks(); shut(true); } }, el("small", {}, x.t), val, x.cut && el("small", {}, `Only the first ${x.cut} letters fit`));
      return el("div", {}, one, HIDE(x.k) && el("button.lnk", { type: "button", "aria-label": `Show ${x.t}`, onclick: (e) => { const on = val.textContent === DOTS; val.textContent = on ? x.v : DOTS; e.currentTarget.textContent = on ? "Hide" : "Show"; e.currentTarget.setAttribute("aria-label", `${on ? "Hide" : "Show"} ${x.t}`); } }, "Show"));
    }) : el("p.small", {}, "None of your details fit this box."));
    b.setAttribute("aria-expanded", "true"); b.setAttribute("aria-controls", pane.id); row.classList.add("mdf-open"); row.append(pane); open = { q, row, b, pane }; (pane.querySelector(".mdf-one") || b).focus({ preventScroll: true }); pane.scrollIntoView({ block: "nearest" });
  }
  /** Called for each row of the list. */
  function tool(q, row) {
    rows.set(q, row); row.append(el("small.mdf-tag"), PRE.has(q) ? el("small.mdf-ptag", {}, "The form chose this. Is it right?") : ""); if (!mayFill(q) || q.k === "check" || q.k === "radio") return;
    const b = el("button.lnk.mdf-my", { type: "button", "aria-expanded": "false", "aria-label": `My details for ${q.label}`, onpointerdown: (e) => e.preventDefault(), onmousedown: (e) => e.preventDefault(), onclick: () => pick(q, row, b) }, "My details"); // the press must not take the focus from the box, or the button would go before the click
    row.classList.add("mdf-can"); row.querySelector("input,textarea,select").after(b);
  }

  /* The bar at the top, again whenever the details change, here or in another tab */
  function draw() {
    const ps = ready(), on = active(), was = who; who = ps.find((p) => p.id === on?.id) || ps[0] || null; box.classList.toggle("on", !!who); document.querySelectorAll(".ff-list").forEach((n) => n.classList.toggle("mdf-on", !!who));
    if (was && !quiet && JSON.stringify(was) !== JSON.stringify(who)) {
      const from = by || was, other = who?.id !== from.id; shut(); const n = takeOut(); left.hidden = true;
      if (n) tell((other ? `${cap(whose(from))} are taken out.` : `${cap(whose(from))} have changed. The boxes filled from them are put back.`) + (who ? ` Tap Use my details to fill ${other ? "for " + called(who) : "again"}.` : "")); else tell("");
    }
    const f = head.contains(document.activeElement) && document.activeElement.tagName;
    const link = (t) => el("a", { href: PAGE(), target: "_blank", rel: "noopener", title: "Opens in a new tab, this form stays open" }, t); // the form would be lost in this one
    if (!who) return head.replaceChildren(el("p.small", {}, "Type your details once and fill forms with one tap. ", link("Add my details")));
    const sel = ps.length > 1 && el("select", { onchange: () => use(sel.value) }, ps.map((p) => el("option", { value: p.id, selected: p.id === who.id }, nameOf(p))));
    head.replaceChildren(...[sel && el("label.mdf-for", {}, el("span", {}, "For"), sel), btn("Use my details", fill, {}, ".mdf-go"), !sel && el("b.mdf-who", {}, nameOf(who)), el("span.small", {}, link("Change my details"))].filter(Boolean)); if (f) head.querySelector(f)?.focus();
  }
  now = draw; draw(); box.append(head, line, blind, ask);

  /* After saving: new answers that My details does not have yet */
  async function saved() {
    end.hidden = true; if (![...hand].some((q) => !empty(q))) return; const pr = await read(); if (dead) return;
    const m = match(forMatch(pr), PROBE), found = new Map(), part = {}, put1 = (k, v, sure) => { v = String(v || "").trim().slice(0, 400); if (v && FLD.has(k) && !no.has(k) && !found.has(k)) found.set(k, { v, sure: sure && !HIDE(k) }); };
    for (const q of list) {
      if (!hand.has(q) || empty(q) || q.k === "check" || q.k === "list") continue; const g = m.get(q.id), k = g?.k || keyFor(title(q, pr)), v = String(q.val), sure = g ? g.sure : true; if (!k) continue;
      if (k === "day" || k === "month" || k === "year") part[k] ??= v; else if (k === "dob") put1(k, dateOf(v, g?.v), sure); else if (FLD.get(k)?.opts) { const o = FLD.get(k).opts.filter((x) => low(x).startsWith(low(v))); if (o.length === 1) put1(k, o[0], sure); } else if (FLD.get(k)?.type !== "tel" || v.replace(/\D/g, "").length > 5) put1(k, v, sure); // a box for +91 alone is no phone number
    }
    if (part.day && part.month && part.year) put1("dob", isoOf(part.year.trim(), month(part.month.trim()), part.day.trim()), true); if (!found.size) return;
    const ps = people(), sel = el("select", { "aria-label": "Keep them for", onchange: show }, ps.map((p) => el("option", { value: p.id, selected: p.id === who?.id }, nameOf(p))), el("option", { value: "" }, "Someone new")), ul = el("ul"), go = btn("Keep these", store, {}, ""), none = el("p.small", { role: "status" });
    const nm = found.get("name")?.v, mine = nm ? ps.find((p) => low(valueOf(p, "name")) === low(nm)) || (who && !valueOf(who, "name") && who) : who; sel.value = mine?.id || ""; // another name in the form: these are the answers of someone new
    const ticks = new Map([...found].map(([k, x]) => [k, x.sure]));
    function show() {
      const p = people().find((x) => x.id === sel.value), ks = [...found].filter(([k]) => !valueOf(p, k)); const some = () => { go.disabled = !ks.some(([k]) => ticks.get(k)); }; none.textContent = ks.length ? "" : `${nameOf(p)} has all of these already.`;
      ul.replaceChildren(...ks.map(([k, x]) => { const text = k === "dob" ? dateText(x.v, "text") : x.v, val = el("span", {}, HIDE(k) ? DOTS : text), eye = HIDE(k) && el("button.lnk", { type: "button", "aria-label": `Show ${FLD.get(k).t}`, onclick: () => { const on = val.textContent === DOTS; val.textContent = on ? text : DOTS; eye.textContent = on ? "Hide" : "Show"; eye.setAttribute("aria-label", `${on ? "Hide" : "Show"} ${FLD.get(k).t}`); } }, "Show");
        return el("li", {}, el("label.ckl", {}, el("input", { type: "checkbox", checked: ticks.get(k), onchange: (e) => { ticks.set(k, e.target.checked); some(); } }), el("span", {}, el("b", {}, (FLD.get(k).g === "perm" ? "Permanent: " : "") + FLD.get(k).t), val)), eye); })); some(); return ks.length;
    }
    function store() {
      const old = people().find((x) => x.id === sel.value), was = active()?.id, f = {}; for (const [k, x] of found) if (ticks.get(k) && !valueOf(old, k)) f[k] = x.v; const n = Object.keys(f).length;
      const p = old ? { ...old, f: { ...old.f, ...f } } : { id: uid(), who: people().length ? f.name || f.first || "Someone new" : "Me", same: false, f, own: [] }; quiet = true; const ok = keep(p); if (was) use(was); quiet = false; if (!ok) return toast("This browser did not keep them. It may be full, or in private mode.");
      end.hidden = true; toast(`${n === 1 ? "1 answer" : n + " answers"} kept in My details.`, { label: "Undo", run: () => { quiet = true; if (old) keep(old); else drop(p.id); if (was) use(was); quiet = false; end.hidden = false; show(); } });
    }
    if (!show()) return;
    end.replaceChildren(...[el("h2", {}, "Keep these in My details?"), el("p.small", {}, "They stay in this browser. Next time one tap puts them in a form. Do not do this on a shared phone or computer."), ps.length > 0 && el("label.mdf-for", {}, el("span", {}, "For"), sel), ul, none, el("p.acts", {}, go, btn("Not now", () => { for (const k of found.keys()) no.add(k); end.hidden = true; }, {}, ".ghost"))].filter(Boolean)); end.hidden = false;
  }
  /** Is an ID or bank number, or a password, among the answers? */
  const holds = () => list.some((q) => { if (q.k !== "text" || !q.val) return false; if (q.pass) return true; const k = keyFor(q.label); return (marks.has(q) && marks.get(q).hide) || (k ? secret(k) : !/@/.test(q.val) && secret({ k: "", t: q.label, v: String(q.val) })); });
  return { box, end, left, secret: holds, tool, saving, saved, ready: draw, edited(q) { end.hidden = true; hand.add(q); untold(q); if (marks.delete(q)) { mark(q, false); undo.hidden = walk.hidden = !marks.size; if (!marks.size) { by = null; tell(""); } } const i = asks.findIndex((a) => a.q === q); if (i >= 0) { asks.splice(i, 1); drawAsks(); } }, destroy() { dead = true; if (now === draw) now = null; end.remove(); left.remove(); } };
}
