// The theme Simple (simple.css): what can be left alone is folded, in one place for all tools. ui.js loads this only with that theme, and calls dress(false) when another look is chosen, which puts everything back.
import { $, $$, el } from "./core.js";
/** Options that stay in sight, because the tool is about them or they must be filled in. Fields for a file or a password, and a tick that starts with "I ", stay anyway. Everything else has a value that works and goes under "More choices". A new tool with a field that must be filled in has to be named here. */
const ASK = {
  "compress-pdf": "size unit", "compress-image": "kb", "watermark-pdf": "kind text who why day", "both-sides": "who why day", "convert-image": "to", "ocr-pdf": "lh lm txt", "resize-pdf": "size w h", "split-pdf-in-half": "mode at", "extract-pages": "pages", "n-up-pdf": "n",
  "flip-pdf": "way", "qr-on-pdf": "text", "bates-numbering": "pre", "pdf-fingerprint": "want", "transcribe-audio": "lang",
};
/** Here every option is what the page is for. */
const WHOLE = new Set("pdf-metadata sanitize-pdf header-footer crop-pdf gst-filing-prep flatten-pdf overlay-pdf".split(" "));
/** Tools that make a file smaller: the usual value of "mode". Whether a form asks for a size is the first question there, the other values stay under "More choices". */
const SIZE = { "compress-pdf": "balanced", "compress-image": "quality" };
/** What the part with the choices is called, where "Fill this in" says too little. */
const HEAD = { "compress-pdf": "How small must it be?", "compress-image": "How small must it be?", "ocr-pdf": "Which language is it in?" };
/** Buttons in everyday words: by the tool and the words they have elsewhere, or by the words alone. */
const PLAIN = {
  "Compress PDF": "Make it smaller", Compress: "Make it smaller", "Make searchable": "Read the paper", "Convert to Word": "Turn it into Word", "Protect PDF": "Lock it", "Unlock PDF": "Take the lock off",
  "image-to-pdf Choose files": "Choose photos", "image-to-pdf Make PDF": "Make one PDF",
};
let on = false; const undo = new Set(), done = new WeakSet(), folds = new Map();

/* ---------- Options ---------- */
/** box: the fields made by fields() in ui.js. Only a part called "Options" is folded. Nothing is moved: the rows get a class, and one button stands before the first of them. */
function fold(box) {
  const step = box.closest?.(".step"), h2 = step && $("h2", step), id = $("#tool")?.dataset.tool; if (!on || done.has(box) || !h2 || box.parentNode !== step || !/^\d+\. Options$/.test(h2.textContent) || WHOLE.has(id)) return;
  const keep = (ASK[id] || "").split(" "), must = ([o]) => keep.includes(o.id) || /^l_/.test(o.id) || /^(file|password)$/.test(o.type) || /^I /.test(o.label || "");
  const rows = box.asks.filter((r) => !must(r) && r[1].parentNode === box), last = $(":scope>.dk-last", step); if (!rows.length) return; done.add(box);
  const b = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => open(!f.open) }, "More choices"), f = { open: false, box };
  const open = (v) => { f.open = v; box.classList.toggle("sm-shut", !v); last?.classList.toggle("sm-gone", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : "More choices"; };
  for (const r of rows) r[1].classList.add("sm-row"); rows[0][1].before(b); const was = h2.textContent, only = box.asks.every((r) => rows.includes(r)); h2.textContent = was.replace("Options", HEAD[id] || "Fill this in"); const size = SIZE[id] && sizes(box, SIZE[id]), lone = only ? lonely(step) : null; step.classList.toggle("sm-only-more", only); open(false);
  // A choice that is not the usual one is never out of sight.
  const usual = (o) => o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
  f.look = () => { if (!f.open && ((last && !last.classList.contains("dk-none")) || rows.some(([o, r, i]) => i && !r.hidden && !(o.id === "mode" && SIZE[id] && box.val.mode === "target") && String(box.val[o.id] ?? "") !== String(usual(o))))) open(true); };
  f.show = () => open(true); f.look(); folds.set(box, f);
  undo.add(() => { size?.(); lone?.(); for (const r of rows) r[1].classList.remove("sm-row"); b.remove(); h2.textContent = was; step.classList.remove("sm-only-more"); box.classList.remove("sm-shut"); last?.classList.remove("sm-gone"); done.delete(box); folds.delete(box); });
}
/** Two large answers in place of a list. They set the list, so everything else goes on as it does elsewhere. */
function sizes(box, usual) {
  const sel = box.asks.find((r) => r[0].id === "mode")[2], mine = box.asks.filter((r) => /^(size|unit|kb)$/.test(r[0].id)).map((r) => r[1]);
  const one = (v, t, s) => el("label", {}, el("input", { type: "radio", name: "sm-size", value: v, onchange: () => { sel.value = v; sel.dispatchEvent(new Event("change", { bubbles: true })); if (v === "target") mine[0].scrollIntoView({ block: "center" }); } }), el("span", {}, el("b", {}, t), el("small", {}, s)));
  const a = one(usual, "Any size, only smaller", "The usual choice."), b = one("target", "Not over a size that I type", "When a form says, for example, “up to 200 KB”."), set = el("fieldset.sm-pick", {}, el("legend.vh", {}, "How small must it be?"), a, b);
  const show = () => { a.firstChild.checked = sel.value === usual; b.firstChild.checked = sel.value === "target"; }, eye = new MutationObserver(show);
  box.prepend(set, ...mine); box.classList.toggle("sm-two", mine.length > 1); show(); sel.addEventListener("change", show); eye.observe(mine[0], { attributes: true, attributeFilter: ["hidden"] });
  return () => { eye.disconnect(); sel.removeEventListener("change", show); set.remove(); box.classList.remove("sm-two"); box.append(...box.asks.map((r) => r[1])); };
}
/** "1." says that there is a 2. */
function lonely(step) { const h = $$("#tool .step>h2").filter((x) => /^\d+\. /.test(x.textContent)); if (h.length !== 2 || h[1].parentNode !== step) return; const was = h[0].textContent; h[0].textContent = was.slice(3); return () => (h[0].textContent = was); }
/** The words on a button, also when the tool writes them anew. */
function plain(b) {
  if (!on || done.has(b)) return; done.add(b); const id = $("#tool").dataset.tool, get = (t) => PLAIN[id + " " + t] || PLAIN[t]; let was;
  const say = () => { const t = b.textContent, n = get(t); if (n) { was = t; b.textContent = n; } }, eye = new MutationObserver(say); say(); eye.observe(b, { childList: true, characterData: true, subtree: true });
  undo.add(() => { eye.disconnect(); done.delete(b); if (was && b.textContent === get(was)) b.textContent = was; });
}
const every = () => { for (const b of $$("#tool .step.run .btn,#tool .drop>.btn")) plain(b); for (const b of $$("#tool .step>.flds")) if (b.asks) fold(b); };
document.addEventListener("pb-flds", (e) => { if (on) every(); fold(e.detail); });
document.addEventListener("pb-busy", () => { if (!on) return; every(); for (const f of folds.values()) f.look(); });
// The page says that something is wrong with a choice: then the choices are there to see. A file that is broken or locked is no reason.
document.addEventListener("pb-fail", ({ detail: e }) => { if (on && !e?.kind && (e?.name === "UserError" || e?.constructor?.name === "UserError")) for (const f of folds.values()) f.show(); });
document.addEventListener("invalid", (e) => { for (const f of folds.values()) if (f.box.contains(e.target)) f.show(); }, true);

/* ---------- Results ---------- */
/** One large Download, one line that says where the file goes, and what else can be done under one button. */
const SIDE = /^(Put on the desk|Earlier versions|Keep in My papers|Save to a folder)/;
function result(box) {
  const acts = $(":scope>.acts", box); if (!on || !acts || $(":scope>.acts>.sm-where", box)) return;
  const more = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => { const v = box.classList.toggle("sm-more-on"); more.setAttribute("aria-expanded", String(v)); more.textContent = v ? "Show less" : "What else can I do with it?"; } }, "What else can I do with it?");
  const say = el("span.sm-where", {}, "Your browser saves it on this device, most often in the folder “Downloads”."), next = $(":scope>.next", box);
  // The button stands before what it shows, so that nothing appears above the finger.
  const tag = () => { for (const b of $$(":scope>.btn:not(.sm-more)", acts)) b.classList.toggle("sm-side", SIDE.test(b.textContent)); const first = $(":scope>.sm-side", acts); if (more.parentNode !== acts || (first && !(more.compareDocumentPosition(first) & 4))) acts.insertBefore(more, first); more.hidden = !$(".sm-side", box) && !next?.isConnected; }, eye = new MutationObserver(tag);
  box.classList.add("sm-res"); box.classList.remove("sm-more-on"); const main = $(":scope>.main", acts), less = $(":scope>.acts~.sb", box); main ? main.after(say) : acts.append(say); less?.classList.add("sm-side"); tag(); eye.observe(acts, { childList: true });
  undo.add(() => { eye.disconnect(); say.remove(); more.remove(); box.classList.remove("sm-res", "sm-more-on"); });
}
document.addEventListener("pb-out", (e) => result(e.detail));

/* ---------- The start page ---------- */
/** Without a paper the question comes first and the place for a paper last. With one, the paper comes first. The parts really change places, so that the keyboard and a screen reader meet them in the order they are seen. */
const ask = $("#simple"), desk = $("#desk"), tray = $(".tray"), order = () => { if (!ask) return; const last = on && !document.body.classList.contains("has"); if (last !== (tray.nextElementSibling === desk)) { if (last) return tray.after(desk); ask.before(desk); if (on && scrollY) scrollTo(0, 0); } };
if (ask) new MutationObserver(order).observe(document.body, { attributes: true, attributeFilter: ["class"] });

/** The answers of the search are under the field, and on a phone that is under the bar or the keyboard. So the field goes to the top of the screen with the first letter. */
const q = ask && $("#q"); q?.addEventListener("input", () => { const l = $("#find .big"); if (on && q.value && l.getBoundingClientRect().top > 100) l.scrollIntoView({ block: "start" }); });

/** On or off. "Add to favourites" goes from the top of a tool to its foot. */
export function dress(v) {
  if (v === on) return; on = v; order(); if (!v) { for (const f of undo) f(); undo.clear(); return; }
  every(); for (const b of $$(".out:not([hidden])")) if ($(":scope>.verdict", b)) result(b);
  const fav = $("#fav"), at = fav?.parentNode, foot = $(".prose"); if (fav && foot) { foot.after(fav); undo.add(() => at.append(fav)); }
}
