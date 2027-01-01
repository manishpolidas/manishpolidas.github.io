// Court paper layout: the paper, margins, space between lines, line numbers and page numbers a court or an office asks for, typed by the person. A part of "Write a PDF" (create.js).
// It knows no court and offers no rules of its own. The lines themselves are laid out by the grid in html2pdf.js. Sets of rules are kept in this browser under pb-rules. Look: paper-rules.css.
import { el, uid, $$, FAM, drawLine, measure, savePdf } from "./core.js";
import { field, dialog, toast } from "./ui.js";
import { newDoc, addHtml, finish, gridOf, family } from "./html2pdf.js";
import { dayWay } from "./langs.js";

const KEY = "pb-rules", MOST = 60, IN = 72, CM = 72 / 2.54, SIDES = ["top", "right", "bottom", "left"], SPACE = { single: 1.15, half: 1.725, double: 2.3 }, SAID = { single: "single space", half: "one and a half space", double: "double space" };
const PAPER = { a4: "A4", letter: "Letter", legal: "Legal", a3: "A3", a5: "A5" }, LETTERS = { serif: "Serif", sans: "Sans", mono: "Fixed width" }, HEAD = 9, HEADH = 14;
const fmt = (n, d = 2) => n.toLocaleString(undefined, { maximumFractionDigits: d }), day = (at) => new Date(at).toLocaleDateString(dayWay, { day: "numeric", month: "short", year: "numeric" });
/** "2.5", "2,5" and the digits of other scripts -> a number, null when empty, NaN when it is no number. */
export function typed(s) {
  s = String(s ?? "").trim().replace(/\p{Nd}/gu, (c) => { const n = c.codePointAt(0); return (n >= 0x900 && n < 0xd80 ? n - 6 : n) & 15; }).replace(/[,\u066b]/, "."); return s === "" ? null : /^(\d+\.?\d*|\.\d+)$/.test(s) ? +s : NaN;
}
/** A whole number may be typed with marks between the thousands: 10,000 or 1,00,000. */
const typedWhole = (s) => typed(String(s ?? "").trim().replace(/[.,\s](?=(?:\p{Nd}{2,3}[.,\s])*\p{Nd}{3}$)/gu, ""));
const inches = (paper) => paper === "letter" || paper === "legal", start = (paper) => ({ unit: inches(paper) ? "in" : "cm", m: Array(4).fill(inches(paper) ? IN : 2 * CM), same: true, size: "12", font: "serif", space: "single", exact: "", gap: false, nums: "none", every: "1", restart: true, count: "", rule: "0", pn: "none", side: "middle", form: "n", pages: "", words: "" });
/** Only what this page can use, from a draft or a kept set. */
function sound(v, paper) {
  const o = start(paper); if (!v || typeof v !== "object") return o; for (const k in o) if (k !== "m" && typeof v[k] === typeof o[k]) o[k] = v[k];
  if (Array.isArray(v.m) && v.m.length === 4 && v.m.every((x) => x === null || (Number.isFinite(x) && x >= 0))) o.m = [...v.m];
  for (const [k, l] of [["unit", "cm in"], ["font", "serif sans mono"], ["space", "single half double exact"], ["nums", "none every fixed"], ["every", "1 5 10"], ["rule", "0 1 2"], ["pn", "none top bottom"], ["side", "start middle end"], ["form", "n page of"]]) if (!l.split(" ").includes(o[k])) o[k] = start(paper)[k];
  return o;
}
const keep = {
  read() { try { const v = JSON.parse(localStorage.getItem(KEY) || "[]"); return Array.isArray(v) ? v.filter((x) => x && typeof x.id === "string" && typeof x.name === "string" && x.v) : []; } catch { return []; } },
  write(l) { try { if (l.length) localStorage.setItem(KEY, JSON.stringify(l)); else localStorage.removeItem(KEY); return true; } catch { toast("This browser did not let the rules be saved. Its storage may be full or turned off."); return false; } },
};
const rtl = (t) => (t.match(/[\p{Script=Arabic}\p{Script=Hebrew}\p{Script=Syriac}\p{Script=Thaana}\p{Script=Nko}]/gu)?.length || 0) > (t.match(/\p{L}/gu)?.length || 0) / 2;

/** o: {page: the editor, paper: {get() -> {size: "a4", orient, pt: [w, h]}, set(size, orient)}, head() the heading line, changed() after every change, touched() the text was changed here} */
export function paperRules({ page, paper, head, changed, touched }) {
  let v = start(paper.get().size), on = false, own = false, bad = [], g = null, chosen = null, managing = false, left = false, undo = null, dir = false; const me = {}, used = new Set();
  const unit = () => (v.unit === "in" ? IN : CM), long = (pt) => `${fmt(pt / unit())} ${v.unit}`, put = (i, s) => { if (i.value !== s) i.value = s; };
  const edit = (f) => (e) => { f(e.target); on = own = true; me.sync(); changed(); };
  const text = (k, mode = "decimal") => el("input", { type: "text", inputmode: mode, autocomplete: "off", maxlength: "8", "data-k": k, oninput: edit((i) => (v[k] = i.value)), onblur: () => { used.add(k); show(); } });
  const list = (k, opts) => el("select", { "data-k": k, onchange: edit((i) => (v[k] = i.value)) }, opts.map(([a, b]) => el("option", { value: a }, b))), tick = (k, label, f) => { const i = el("input", { type: "checkbox", "data-k": k, onchange: edit((i) => (f ? f(i.checked) : (v[k] = i.checked))) }), r = field(label, i); r.classList.add("ck"); return r; };
  const err = () => el("p.bad.pr-bad", { hidden: true, role: "alert" }), E = { margin: err(), size: err(), space: err(), nums: err(), pn: err(), limit: err() };

  // The fields, in the order rules mostly come in
  const use = el("input", { type: "checkbox", onchange: () => { on = own = use.checked; if (on) own = true; me.sync(); changed(); } }), useRow = field("Use these rules for this document", use); useRow.classList.add("ck");
  const sheet = el("span"), toSheet = el("button.lnk", { type: "button", onclick: () => paper.focus() }, "Change it above"), where = el("p.pr-paper", {}, sheet, " ", toSheet);
  const units = el("select", { "data-k": "unit", onchange: edit((i) => (v.unit = i.value)) }, el("option", { value: "cm" }, "cm"), el("option", { value: "in" }, "inches"));
  const mi = [...SIDES, "all"].map((s, n) => el("input", { type: "text", inputmode: "decimal", autocomplete: "off", maxlength: "8", "data-k": "m-" + s, oninput: edit((i) => { const t = typed(i.value), pt = t === null || Number.isNaN(t) ? null : t * unit(); if (n === 4) v.m = Array(4).fill(pt); else v.m[n] = pt; }), onblur: () => { used.add("m"); show(); } }));
  const one = field("Margins", mi[4]), four = el("div.pr-four", { role: "group", "aria-label": "Margins" }, [["Top", 0], ["Bottom", 2], ["Left", 3], ["Right", 1]].map(([l, n]) => field(l, mi[n])));
  const same = tick("same", "All the same", (c) => { v.same = c; if (c) v.m = Array(4).fill(v.m.find((x) => x != null) ?? null); });
  const size = text("size"), space = list("space", [["single", "Single"], ["half", "One and a half"], ["double", "Double"], ["exact", "Exact, in points"]]), spaceRow = field("Space between lines", space), exact = field("Points from line to line", text("exact")), setBy = el("p.pr-set"), spaceSay = el("p.small.pr-say");
  const nums = list("nums", [["none", "None"], ["every", "Every line of text"], ["fixed", "Fixed numbers down the page"]]), numRow = field("Line numbers", nums), every = field("Show", list("every", [["1", "Every number"], ["5", "Every 5"], ["10", "Every 10"]])), again = tick("restart", "Start again on each page"), count = field("How many on a page", text("count", "numeric")), rule = field("Line beside the text", list("rule", [["0", "None"], ["1", "Single"], ["2", "Double"]])), numSay = el("p.small.pr-say", {}, "Numbers are added in the PDF. You do not see them while you write.");
  const pn = field("Page numbers", list("pn", [["none", "None"], ["top", "At the top"], ["bottom", "At the foot"]])), side = field("Place", list("side", [["start", "Start of the line"], ["middle", "Middle"], ["end", "End of the line"]])), form = field("Form", list("form", [["n", "3"], ["page", "Page 3"], ["of", "3 of 12"]]));
  const limit = el("p.small", { role: "status" }), limits = el("details.plus", {}, el("summary", {}, "Limits"), el("p.small", {}, "This only counts for you. Nothing is cut."), field("Most pages", text("pages", "numeric")), field("Most words", text("words", "numeric")), E.limit, limit);
  numRow.classList.add("wide"); const inputs = () => $$("[data-k]", me.box);

  // A drawing of the measures
  const NS = "http://www.w3.org/2000/svg", svg = document.createElementNS(NS, "svg"), lab = SIDES.map((s) => el("span.pr-" + s)), sketch = el("figure.pr-sk", {}, el("figcaption", {}, "Sketch"), el("div.pr-draw", { dir: "ltr" }, ...lab, svg)); svg.setAttribute("role", "img");
  function draw() {
    const [w, h] = paper.get().pt, m = v.m.map((x) => x ?? 0), n = (t, a, s) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (s) e.textContent = s; svg.append(e); }; svg.replaceChildren(); svg.setAttribute("viewBox", `0 0 ${w} ${h}`); svg.style.setProperty("--r", w / h);
    lab.forEach((l, i) => (l.textContent = v.m[i] == null ? "?" : long(v.m[i]))); const W = w - m[1] - m[3], H = h - m[0] - m[2], z = typed(v.size) || 12; n("rect", { width: w, height: h, class: "pr-pg" }); if (W <= 0 || H <= 0) return svg.setAttribute("aria-label", "Sketch: the margins leave no room");
    n("rect", { x: m[3], y: m[0], width: W, height: H, class: "pr-area" }); const k = g || { pitch: z * SPACE.single, tall: z * 1.15, lines: Math.floor(H / z / 1.15) }, x0 = dir ? w - m[1] : m[3];
    for (let i = 0; i < Math.min(k.lines, 200); i++) {
      const y = m[0] + i * k.pitch + z * 0.9, short = i % 7 === 6 ? 0.55 : 1; n("rect", { x: dir ? x0 - W * short : x0, y: y - z * 0.5, width: W * short, height: z * 0.5, class: "pr-ln" });
      if (v.nums === "fixed" && g?.count || v.nums === "every" && (i + 1) % v.every === 0) n("text", { x: x0 + (dir ? 9 : -9), y, "font-size": z, "text-anchor": dir ? "start" : "end", class: "pr-no" }, String(i + 1));
    }
    if (v.nums === "fixed") for (const q of [5, 7.5].slice(0, +v.rule)) n("line", { x1: x0 + (dir ? q : -q), x2: x0 + (dir ? q : -q), y1: m[0], y2: h - m[2], class: "pr-ru" });
    if (v.pn !== "none") n("text", { x: v.side === "middle" ? w / 2 : (v.side === "start") !== dir ? m[3] : w - m[1], y: v.pn === "top" ? m[0] / 2 + 5 : h - m[2] / 2 + 5, "font-size": 14, "text-anchor": v.side === "middle" ? "middle" : (v.side === "start") !== dir ? "start" : "end", class: "pr-no" }, { n: "3", page: "Page 3", of: "3 of 12" }[v.form]);
    svg.setAttribute("aria-label", `Sketch of the page. Margins: ${SIDES.map((s, i) => `${s} ${v.m[i] == null ? "not typed" : long(v.m[i])}`).join(", ")}.${g ? ` ${k.lines} lines.` : ""}`);
  }

  // What fits and what does not. bad: [[field, words, true when it waits for something to be typed]]
  function check() {
    bad = []; g = null; const no = (k, t, wait) => bad.push([k, t, wait]), [w, h] = paper.get().pt, z = typed(v.size), whole = (s) => { const n = typedWhole(s); return n === null ? null : Number.isInteger(n) && n > 0 ? n : NaN; }, least = (pt) => `${fmt(Math.ceil((pt / unit()) * 10 - 1e-6) / 10)} ${v.unit}`;
    if (!(z >= 8 && z <= 20)) no("size", "Type a text size from 8 to 20 points.", z === null);
    if (v.m.some((x) => x == null)) { const odd = (v.same ? [4] : [0, 1, 2, 3]).some((i) => mi[i].value.trim() && Number.isNaN(typed(mi[i].value))); no("margin", odd ? `Type a number, such as ${fmt(2.5)}.` : "Type all the margins.", !odd); }
    else if (w - v.m[1] - v.m[3] < 3 * CM) no("margin", w - v.m[1] - v.m[3] > 0 ? `The text is only ${long(w - v.m[1] - v.m[3])} wide. It needs ${least(3 * CM)}.` : "The margins leave no room for text."); else if (h - v.m[0] - v.m[2] < 3 * CM) no("margin", h - v.m[0] - v.m[2] > 0 ? `The text is only ${long(h - v.m[0] - v.m[2])} high. It needs ${least(3 * CM)}.` : "The margins leave no room for text.");
    const ok = !bad.length, n = whole(v.count), x = typed(v.exact), p = { size: [w, h], margin: v.m };
    if (v.nums === "fixed") {
      if (n === null) no("nums", "Type how many numbers the rules ask for.", true); else if (!(n > 0)) no("nums", "Type a whole number, such as 25.");
      else if (ok) { const most = gridOf({ ...p, grid: { size: z, pitch: z } }).lines; if (n > most) no("nums", `${fmt(n)} numbers do not fit with ${fmt(z)} point text. The most is ${fmt(most)}.`); else g = gridOf({ ...p, grid: { size: z, count: n } }); }
    } else if (v.space === "exact" && !(x >= z)) no("space", x === null ? "Type how many points the rules ask for." : x < z ? `Lines ${fmt(x)} points apart are too tight for ${fmt(z)} point text. Use at least ${fmt(z)}.` : `Type a number, such as ${fmt(24)}.`, x === null); else if (ok && v.space === "exact" && x > h - v.m[0] - v.m[2]) no("space", "That is more than the height of the text."); else if (ok) g = gridOf({ ...p, grid: { size: z, pitch: v.space === "exact" ? x : z * SPACE[v.space] } });
    if (ok && v.nums !== "none") { const digits = v.nums === "fixed" ? String(n || 10).length : v.restart ? 2 : 4, need = digits * z * (v.font === "mono" ? 0.6 : v.font === "sans" ? 0.556 : 0.5) + (v.nums === "fixed" && v.rule !== "0" ? 12 : 9) + 8, i = dir ? 1 : 3; if (v.m[i] < need) no("margin", `The ${SIDES[i]} margin is ${long(v.m[i])}. The line numbers need ${least(need)}.`); }
    // The heading line and the page numbers stand in the margins and must not push the text down
    if (ok) { const hd = !!head(), tn = v.pn === "top", need = hd && tn ? 46 : hd ? 30 : tn ? 26 : 0; if (v.m[0] < need) no("margin", `The top margin is ${long(v.m[0])}. The ${hd && tn ? "heading line and the page number need" : hd ? "heading line needs" : "page number needs"} ${least(need)}.`); if (v.pn === "bottom" && v.m[2] < 26) no("margin", `The bottom margin is ${long(v.m[2])}. The page number needs ${least(26)}.`); }
    if (Number.isNaN(whole(v.pages)) || Number.isNaN(whole(v.words))) no("limit", "Type a whole number, or leave it empty.");
  }
  function show() { for (const k in E) { const b = on && bad.find((x) => x[0] === k); E[k].hidden = !b; if (b && E[k].textContent !== b[1]) E[k].textContent = b[1]; E[k].classList.toggle("pr-wait", !!b?.[2] && !used.has({ nums: "count", space: "exact", margin: "m", size: "size" }[k])); } }

  // Sets kept under a name
  const now = () => { const p = paper.get(); return { ...v, m: [...v.m], paper: p.size, orient: p.orient }; }, eq = (a, b) => Object.keys(now()).every((k) => JSON.stringify(a[k]) === JSON.stringify(b[k]));
  const said = (x) => [PAPER[x.paper] + (x.orient === "landscape" ? " landscape" : ""), x.nums === "fixed" ? `${x.count} lines` : x.space === "exact" ? `${x.exact} points` : SAID[x.space]].join(", ");
  async function askName(title, was = "", free) {
    const i = el("input", { type: "text", maxlength: "40", value: was, autocomplete: "off", dir: "auto" }), no = el("p.bad", { role: "alert", hidden: true }), stop = (t) => { no.textContent = t; no.hidden = false; i.focus(); return false; };
    return dialog(title, el("div", {}, field("Name", i, "Such as City court, civil"), no), [{ label: free ? "Save the name" : "Save these rules", value: () => { const s = i.value.replace(/\s+/g, " ").trim(); return !s ? stop("Type a name first.") : keep.read().some((x) => x.id !== free && x.name.toLowerCase() === s.toLowerCase()) ? stop("You already have rules with this name. Type another.") : s; } }, { label: "Cancel", ghost: true, value: () => null }]);
  }
  function take(x) { paper.set(PAPER[x.v.paper] ? x.v.paper : paper.get().size, x.v.orient === "landscape" ? "landscape" : "portrait"); v = sound(x.v, x.v.paper); on = own = true; chosen = x.id; me.sync(); changed(); say.textContent = `Set for ${x.name}.`; }
  const row = el("div.lm-row", { role: "group", "aria-label": "Your rules" }), manage = el("button.lnk", { type: "button", "aria-expanded": "false", onclick: () => { managing = !managing; sets(); } }, "Manage"), listed = el("ul.lm-list", { hidden: true }), kept = el("div.lm", {}, el("div.lm-head", {}, el("h3", {}, "Your rules"), manage), row, listed, el("p.small", {}, "You typed these. Rules change, so look at them again now and then.")), say = el("p.lm-say", { role: "status" });
  const small = (t, f, o = {}) => el("button.btn.ghost.small", { type: "button", ...o, onclick: f }, t);
  const save = small("Save these rules", async () => { const l = keep.read(); if (l.length >= MOST) return toast(`${MOST} sets of rules is the most that can be kept. Delete one under Manage first.`); const name = await askName("Save these rules"); if (!name) return; const x = { id: uid(), name, at: Date.now(), v: now() }; if (keep.write([...keep.read(), x])) { chosen = x.id; sets(); say.textContent = `Saved as ${name}, in this browser only.`; } });
  const redo = small("Save the change", () => { const l = keep.read(), x = l.find((y) => y.id === chosen); if (x && keep.write(l.map((y) => (y === x ? { ...y, at: Date.now(), v: now() } : y)))) { sets(); say.textContent = `${x.name} is changed.`; } });
  function sets() {
    const l = keep.read(), x = l.find((y) => y.id === chosen), n = now(), same = x && on && eq({ ...sound(x.v, x.v.paper), paper: x.v.paper, orient: x.v.orient }, n), had = document.activeElement?.dataset?.lm; if (!l.length) managing = false; kept.hidden = !l.length;
    row.replaceChildren(...l.map((y) => el("button.lm-b", { type: "button", "data-lm": y.id, "aria-pressed": String(y.id === chosen && !!same), onclick: () => take(y) }, el("b", { dir: "auto" }, y.name), el("span", {}, said(y.v)), y.at > 0 && el("i", {}, "Saved " + day(y.at)))));
    if (had) [...row.children].find((b) => b.dataset.lm === had)?.focus({ preventScroll: true });
    manage.textContent = managing ? "Done" : "Manage"; manage.setAttribute("aria-expanded", String(managing)); listed.hidden = !managing;
    listed.replaceChildren(...(managing ? l : []).map((y) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, y.name), el("i", {}, said(y.v))), small("Rename", async () => { const name = await askName("Rename these rules", y.name, y.id); if (name) { keep.write(keep.read().map((z) => (z.id === y.id ? { ...z, name } : z))); sets(); } }, { "aria-label": "Rename " + y.name }),
      small("Delete", () => { const all = keep.read(), at = all.findIndex((z) => z.id === y.id); if (at < 0 || !keep.write(all.filter((z) => z.id !== y.id))) return; say.textContent = ""; sets(); (listed.querySelector("button") || save).focus(); toast(`${y.name} deleted.`, { label: "Undo", run: () => { const l2 = keep.read(); l2.splice(at, 0, y); if (keep.write(l2)) sets(); } }); }, { "aria-label": "Delete " + y.name }))));
    if (say.textContent && x && !same) say.textContent = ""; save.disabled = !on || bad.length > 0 || !!same; redo.hidden = !x || !on || same || bad.length > 0; if (!redo.hidden) redo.textContent = `Save the change in ${x.name}`;
  }

  // Text brought in with sizes or letters of its own
  const others = () => { const z = typed(v.size); return $$("[style],font,small,big", page).filter((e) => /\S/.test(e.textContent) && !e.closest("pre,code,sub,sup") && ((/font-size/.test(e.getAttribute("style")) || e.matches("font[size],small,big")) && Math.abs(parseFloat(getComputedStyle(e).fontSize) * 0.75 - z) > 0.1 || (/font-family/.test(e.getAttribute("style")) || e.matches("font[face]")) && family(getComputedStyle(e).fontFamily) !== v.font)); };
  const goal = () => `${fmt(typed(v.size))} points, ${LETTERS[v.font].toLowerCase()}`, mixSay = el("p", { role: "status" }), mixActs = el("p.acts"), mix = el("div.note.pr-mix", { hidden: true }, mixSay, mixActs);
  const settle = (all) => {
    if (!all) { left = true; mixed(); return; } const was = page.innerHTML; for (const e of others()) { if (e.matches("small,big")) { e.replaceWith(...e.childNodes); continue; } e.style.removeProperty("font-size"); e.style.removeProperty("font-family"); e.removeAttribute("size"); e.removeAttribute("face"); if (!e.getAttribute("style")) e.removeAttribute("style"); }
    undo = { was, is: page.innerHTML }; mixed(); touched();
  };
  function mixed() {
    if (undo && undo.is !== page.innerHTML) undo = null; const some = on && !undo && !bad.some((b) => b[0] === "size") && others().length > 0, ask = some && !left; mix.hidden = !on || (!some && !undo); if (mix.hidden) return false;
    const key = undo ? "undo" : (ask ? "" : "left ") + goal(); if (mix.dataset.of === key) return ask; mix.dataset.of = key; mixSay.textContent = undo ? "All text now has one size and one kind of letters." : ask ? "Some text has other sizes or letters." : "Some text has other sizes or letters. You left it so.";
    mixActs.replaceChildren(...(undo ? [small("Undo", () => { page.innerHTML = undo.was; undo = null; left = true; mixed(); touched(); })] : [small(`Make it all ${goal()}`, () => settle(true)), ask && small("Leave it", () => settle(false))].filter(Boolean))); return ask;
  }
  /** Before the PDF is made: the question, if it was not answered yet. false: do not go on. */
  me.ask = async () => { if (!mixed()) return true; const r = await dialog("Some text has other sizes or letters", el("p", {}, "It was brought in with them, or set by hand."), [{ label: `Make it all ${goal()}`, value: () => "all" }, { label: "Leave it", ghost: true, value: () => "left" }]); if (!r) return false; settle(r === "all"); return true; };

  me.box = el("details.plus.pr", {}, el("summary", {}, "Follow the rules of a court or an office"), el("p.pr-first", {}, "Type what the rules say. We do not know the rules of your court."), kept, el("div.pr-two", {}, sketch, el("div.pr-flds", {}, useRow, where, field("Measure in", units), one, four, same, E.margin,
    field("Text size, in points", size), field("Letters", list("font", Object.entries(LETTERS))), E.size, mix, spaceRow, setBy, exact, spaceSay, E.space, tick("gap", "Empty line between paragraphs"),
    numRow, every, again, count, rule, E.nums, numSay, pn, side, form, limits)), el("p.acts.pr-acts", {}, save, redo), say);
  /** Fields, sketch and messages from v. */
  me.sync = () => {
    const p = paper.get(); if (!own) v = { ...v, ...(({ unit, m }) => ({ unit, m }))(start(p.size)) }; dir = rtl(page.textContent.slice(0, 20000)); page.dir = on && dir ? "rtl" : ""; if (!page.dir) page.removeAttribute("dir");
    use.checked = on; sheet.textContent = `Paper: ${PAPER[p.size]}, ${p.orient}.`; for (const i of inputs()) { const k = i.dataset.k; if (k.startsWith("m-") || i === document.activeElement && i.type === "text") continue; if (i.type === "checkbox") i.checked = !!v[k]; else put(i, v[k]); }
    mi.forEach((i, n) => { const x = n === 4 ? v.m[0] : v.m[n]; if (i !== document.activeElement && !(x == null && Number.isNaN(typed(i.value)))) put(i, x == null ? "" : (x / unit()).toLocaleString(undefined, { maximumFractionDigits: 2, useGrouping: false })); });
    one.hidden = !v.same; four.hidden = v.same; check(); const fixed = v.nums === "fixed", z = typed(v.size); spaceRow.hidden = fixed; setBy.hidden = !fixed; exact.hidden = fixed || v.space !== "exact"; setBy.textContent = g && fixed ? `Space between lines: set by the ${v.count} numbers on the page, ${fmt(g.pitch, 1)} points from line to line.` : "Space between lines: set by the numbers on the page.";
    spaceSay.hidden = fixed || v.space === "exact" || !(z > 0); spaceSay.textContent = `${fmt(z * SPACE[v.space], 1)} points from line to line${g ? `, ${g.lines} lines on a page` : ""}. If the rules give points, choose Exact.`;
    every.hidden = again.hidden = v.nums !== "every"; count.hidden = rule.hidden = !fixed; numSay.hidden = v.nums === "none"; side.hidden = form.hidden = v.pn === "none"; show(); draw(); sets(); me.count(); mixed();
    // The editor takes the same size, letters and space, so a line looks like a line
    page.classList.toggle("pr-on", on); const s = page.style; for (const [k, x] of [["font-size", z + "pt"], ["font-family", FAM[v.font][4]], ["line-height", g ? g.pitch + "pt" : ""], ["--pr-gap", v.gap && g ? g.pitch + "pt" : "0"]]) on && !bad.length ? s.setProperty(k, x) : s.removeProperty(k);
  };
  /** Words are counted while writing. */
  me.count = () => { const most = typedWhole(v.words), t = page.innerText.trim(), n = t ? t.split(/\s+/).length : 0; limit.textContent = most > 0 ? against(n, most, "word") : ""; };
  me.later = () => { const d = rtl(page.textContent.slice(0, 20000)); if (d !== dir) me.sync(); else { me.count(); mixed(); if (bad.length || on) { check(); show(); } } };
  me.brought = () => { left = false; undo = null; };
  me.state = () => ({ on, own, v });
  me.load = (s) => { if (s && typeof s === "object") { v = sound(s.v, paper.get().size); on = s.on === true; own = s.own === true; } };
  me.open = () => { me.box.open = true; me.box.scrollIntoView({ block: "start" }); me.box.querySelector("summary").focus({ preventScroll: true }); };
  Object.defineProperties(me, { on: { get: () => on }, margin: { get: () => (v.m.every((x) => x != null) ? v.m : null) }, blank: { get: () => on && v.nums === "fixed" }, bad: { get: () => (on ? bad : []) } });

  /** -> {bytes, note} */
  me.pdf = async (html, { title, css, line, progress }) => {
    const p = paper.get(), z = typed(v.size), top = v.pn === "top", m = v.m, st = {}, both = line && top, at = line ? Math.max(12, (m[0] - HEADH - (top ? 14 : 0)) / 2) : 0, doc = await newDoc(title);
    await addHtml(doc, html, { size: p.pt, margin: m, css, progress, stats: st, header: line ? { all: `<p style="text-align:center;font:${HEAD}pt/1.4 ${FAM[v.font][4]};color:#000;margin:0"${dir ? ' dir="rtl"' : ""}>${line}</p>`, at } : null,
      grid: { size: z, font: v.font, gap: v.gap, rtl: dir, ...(v.nums === "fixed" ? { count: typed(v.count) } : { pitch: g.pitch }), numbers: v.nums === "none" ? null : v.nums === "fixed" ? { fixed: true, restart: true, rule: +v.rule } : { every: +v.every, restart: v.restart, rule: 0 } } });
    await finish(doc); const n = doc.getPageCount();
    if (v.pn !== "none") for (const [i, q] of doc.getPages().entries()) { const s = Math.min(12, z), t = { n: `${i + 1}`, page: `Page ${i + 1}`, of: `${i + 1} of ${n}` }[v.form], w = await measure(doc, t, { size: s, fam: v.font }); await drawLine(doc, q, t, { size: s, fam: v.font, x: v.side === "middle" ? (p.pt[0] - w) / 2 : (v.side === "start") !== dir ? m[3] : p.pt[0] - m[1] - w, y: top ? p.pt[1] - (both ? at + HEADH + 12 : m[0] / 2 + s * 0.35) : m[2] / 2 - s * 0.35 }); }
    const most = typedWhole(v.pages), mostW = typedWhole(v.words), text = page.innerText.trim(), nw = text ? text.split(/\s+/).length : 0, over = [most > 0 && n > most && `${plural(n - most, "page")} too many: ${plural(n, "page")}, the most is ${most.toLocaleString()}.`, mostW > 0 && nw > mostW && `${plural(nw - mostW, "word")} too many: ${plural(nw, "word")}, the most is ${mostW.toLocaleString()}.`, others().length > 0 && "Some text has other sizes or letters."].filter(Boolean), wide = m.every((x) => Math.abs(x - m[0]) < 0.01) ? `margins ${long(m[0])}` : `margins ${SIDES.map((s, i) => `${s} ${long(m[i])}`).join(", ")}`;
    return { bytes: await savePdf(doc), over, note: `${PAPER[p.size]}${p.orient === "landscape" ? " landscape" : ""}, ${wide}, ${v.nums === "fixed" ? "" : v.space === "exact" ? `${fmt(typed(v.exact))} points from line to line, ` : SAID[v.space] + ", "}${plural(st.lines, "line")} on a page, ${plural(n, "page")}${most > 0 && n <= most ? `, the most is ${most.toLocaleString()}` : ""}.` };
  };
  me.sync(); return me;
}
const plural = (n, w) => `${n.toLocaleString()} ${w}${n === 1 ? "" : "s"}`, against = (n, most, w) => `${n.toLocaleString()} of ${plural(most, w)}` + (n > most ? `, ${plural(n - most, w)} too many` : "");
