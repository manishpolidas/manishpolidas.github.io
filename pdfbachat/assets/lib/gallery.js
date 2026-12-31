// The ready recipes on the Workflow page: groups to open, a search over all of them, and a button for each. The recipes stand in recipes.js. Look: steps.css.
import { el, plural } from "./core.js";
import { hear } from "./ui.js";
import { needs } from "./steps.js";
import { phrase } from "./only.js";
import { GROUPS } from "./recipes.js";
const flat = (s) => s.normalize("NFKC").toLowerCase(), READS = /^(ocr-pdf|pdf-to-(word|excel|text|markdown))$/, EMPTY = /^(a|an|and|as|for|from|in|into|is|it|my|of|on|or|the|to|with|pdf|pdfs|recipe|recipes|workflow)$/;
/** o: {nm(id) the name of a step, use(name, steps), wide: open the first group}. -> {box, close()} */
export function gallery(o) {
  let at = o.wide ? 0 : -1; const n = GROUPS.reduce((a, [, l]) => a + l.length, 0), q = el("input", { type: "search", id: "rg-q", autocomplete: "off", spellcheck: "false", placeholder: "email, scan, invoice", oninput: () => { draw(); tell(); }, onkeydown: (e) => { if (e.key === "Escape" && q.value) { e.preventDefault(); q.value = ""; draw(); } } }), list = el("ul.rg-l", { id: "rg-l" });
  const tabs = GROUPS.map(([g, l], i) => el("button.btn.ghost.small", { type: "button", "aria-controls": "rg-l", onclick: () => { at = at === i && !q.value ? -1 : i; q.value = ""; draw(); if (at >= 0) hear(`${g}: ${plural(l.length, "recipe")}.`); } }, g));
  const none = el("p.small", { hidden: true }), all = GROUPS.flatMap(([g, l], i) => l.map((r) => ({ i, r, li: null, hay: flat([r[0], r[1], r[3], g, ...r[2].map((s) => o.nm(s[0]))].join(" ")).split(/[^\p{L}\p{N}\p{M}]+/u) })));
  const card = (x) => (x.li ||= make(x.r));
  function make([name, use, steps]) {
    const asks = steps.map(([id, v]) => needs(id, v)?.ask).filter(Boolean), more = [...new Set(asks), steps.some(([id]) => READS.test(id)) && "Reads English unless you choose another language"].filter(Boolean);
    return el("li", {}, el("div", {}, el("h4", {}, name), el("p", {}, use), more.length > 0 && el("p.small", {}, more.join(". ") + ".")), el("ol", { "aria-label": "Steps" }, steps.map(([id, , c, say]) => el("li", {}, el("b", {}, o.nm(id)), [say, c && phrase(c)].filter(Boolean).map((t) => ", " + t)))), el("button.btn.small", { type: "button", "aria-label": `Use this recipe: ${name}`, onclick: () => o.use(name, steps.map((s) => s.slice(0, 3))) }, "Use this recipe"));
  }
  const words = () => flat(q.value).split(/[^\p{L}\p{N}\p{M}]+/u).filter((w) => w && !EMPTY.test(w)), hits = () => { const w = words().map((x) => (x.length > 3 ? x.replace(/s$/, "") : x)); return w.length ? all.filter((x) => w.every((a) => x.hay.some((b) => b.startsWith(a)))) : []; };
  function draw() {
    const find = q.value.trim(), l = find ? hits() : all.filter((x) => x.i === at); tabs.forEach((b, i) => b.setAttribute("aria-expanded", String(!find && i === at))); list.replaceChildren(...l.map(card)); list.hidden = !l.length; none.hidden = !find || l.length > 0; none.textContent = words().length ? "No ready recipe fits these words. Try fewer words, open a group, or add your own steps below." : "Type what the job is about, such as scan or email.";
  }
  let late; const tell = () => { clearTimeout(late); late = setTimeout(() => q.value.trim() && hear(hits().length ? `${plural(hits().length, "recipe")} found.` : none.textContent), 700); };
  const box = el("div.rg", {}, el("h3.ys-kind", {}, "Ready-made by PDFBachat"), el("div.rg-q", {}, el("label", { for: "rg-q" }, `Search ${n} recipes`), q), el("div.rg-t", { role: "group", "aria-label": "Kinds of recipes" }, tabs), none, list); draw();
  return { box, close() { at = -1; q.value = ""; draw(); } };
}
