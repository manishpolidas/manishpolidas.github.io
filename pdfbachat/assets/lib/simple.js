// The theme Simple (simple.css): what can be left alone is folded, in one place for all tools. ui.js loads this only with that theme, and calls dress(false) when another look is chosen, which puts everything back.
import { $, $$, el } from "./core.js";
/** Options that stay in sight, because the tool is about them or they must be filled in. Fields for a file or a password, and a tick that starts with "I ", stay anyway. Everything else has a value that works and goes under "More choices". A new tool with a field that must be filled in has to be named here. */
const ASK = {
  "watermark-pdf": "kind text who why day", "both-sides": "who why day", "convert-image": "to", "ocr-pdf": "lh lm", "resize-pdf": "size w h", "split-pdf-in-half": "mode at", "extract-pages": "pages", "n-up-pdf": "n",
  "flip-pdf": "way", "qr-on-pdf": "text", "bates-numbering": "pre", "pdf-fingerprint": "want", "transcribe-audio": "lang",
};
/** Here every option is what the page is for. */
const WHOLE = new Set("pdf-metadata sanitize-pdf header-footer crop-pdf gst-filing-prep flatten-pdf overlay-pdf".split(" "));
let on = false; const undo = new Set(), done = new WeakSet(), folds = new Map();

/* ---------- Options ---------- */
/** box: the fields made by fields() in ui.js. Only a part called "Options" is folded. Nothing is moved: the rows get a class, and one button stands before the first of them. */
function fold(box) {
  const step = box.closest?.(".step"), h2 = step && $("h2", step), id = $("#tool")?.dataset.tool; if (!on || done.has(box) || !h2 || box.parentNode !== step || !/^\d+\. Options$/.test(h2.textContent) || WHOLE.has(id)) return;
  const keep = [...(ASK[id] || "").split(" "), ...sized()], must = ([o]) => keep.includes(o.id) || /^l_/.test(o.id) || /^(file|password)$/.test(o.type) || /^I /.test(o.label || "");
  const rows = box.asks.filter((r) => !must(r) && r[1].parentNode === box), last = $(":scope>.dk-last", step); if (!rows.length) return; done.add(box);
  const b = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => open(!f.open) }, "More choices"), f = { open: false, box };
  const open = (v) => { f.open = v; box.classList.toggle("sm-shut", !v); last?.classList.toggle("sm-gone", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : "More choices"; };
  for (const r of rows) r[1].classList.add("sm-row"); ((sized().length && rows.find((r) => box.asks.indexOf(r) > box.asks.findLastIndex(must))) || rows[0])[1].before(b); const was = h2.textContent, only = box.asks.every((r) => rows.includes(r)); h2.textContent = was.replace("Options", "Fill this in"); step.classList.toggle("sm-only-more", only); open(false);
  // A choice that is not the usual one is never out of sight.
  const usual = (o) => o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
  f.look = () => { if (!f.open && ((last && !last.classList.contains("dk-none")) || rows.some(([o, r, i]) => i && !r.hidden && String(box.val[o.id] ?? "") !== String(usual(o))))) open(true); };
  f.show = () => open(true); f.look(); folds.set(box, f);
  undo.add(() => { for (const r of rows) r[1].classList.remove("sm-row"); b.remove(); h2.textContent = was; step.classList.remove("sm-only-more"); box.classList.remove("sm-shut"); last?.classList.remove("sm-gone"); done.delete(box); folds.delete(box); });
}
const every = () => { for (const b of $$("#tool .step>.flds")) if (b.asks) fold(b); };
document.addEventListener("pb-flds", (e) => fold(e.detail));
document.addEventListener("pb-busy", () => { if (!on) return; every(); for (const f of folds.values()) f.look(); });
// The page says that something is wrong with a choice: then the choices are there to see. A file that is broken or locked is no reason.
document.addEventListener("pb-fail", ({ detail: e }) => { if (on && !e?.kind && (e?.name === "UserError" || e?.constructor?.name === "UserError")) for (const f of folds.values()) f.show(); });
document.addEventListener("invalid", (e) => { for (const f of folds.values()) if (f.box.contains(e.target)) f.show(); }, true);

/* ---------- Results ---------- */
/** One large Download, one line that says where the file goes, and what else can be done under one button. */
const SIDE = /^(Put on the desk|Open it on the start page|Earlier versions|Keep in My papers|Save to a folder)/;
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

/** On or off. "Add to favourites" goes from the top of a tool to its foot. */
export function dress(v) {
  if (v === on) return; on = v; order(); if (!v) { for (const f of undo) f(); undo.clear(); return; }
  every(); lists(); for (const b of $$(".out:not([hidden])")) if ($(":scope>.verdict", b)) result(b);
  const fav = $("#fav"), at = fav?.parentNode, foot = $(".prose"); if (fav && foot) { foot.after(fav); undo.add(() => at.append(fav)); }
}

/* ========== Lists and organiser ========== */
/** A page for one size, such as "Compress PDF to 200 KB": that size stays in sight. */
function sized() { return /^\d+ *[KM]B$/i.test($("#tool")?.dataset.preset || "") ? ["size", "unit", "kb"] : []; }
/** What other looks say in pictures, here in plain words: [what is there, what is said]. Whole texts, and parts of the texts of the page itself (OURS), never of what was found in a paper. */
const PLAIN = [
  [/^Tap a page to pick it up$/, "Tap a page to choose it"], [/^(.+) is in your hand$/, "$1 is chosen"], [/^(\d+) (pages|pictures) are in your hand$/, "$1 $2 are chosen"], [/^The desk is empty$/, "There is no page here"], [/^Add paper to start$/, "Add a file to start"], [/^Add paper$/, "Add a file"],
  [/^Put down$/, "Choose none"], [/^Pick all$/, "Choose all"], [/^Pick pages$/, "Choose pages"], [/^Earlier$/, "Move earlier"], [/^Later$/, "Move later"], [/^Odd$/, "Pages 1, 3, 5"], [/^Even$/, "Pages 2, 4, 6"], [/^Blank$/, "Add empty page"], [/^Reverse$/, "Last page first"],
  [/^Put on the desk$/, "Open it on the start page"], [/^Clear the desk$/, "Take all papers away"], [/^The desk is clear\.$/, "All papers are taken away."], [/^Fix what’s inside a ZIP\.$/, "Open a ZIP"], [/^Straight to one job$/, "Pages for one exact job"],
  [/^(\d+ files?) picked$/, "$1 chosen"], [/^Shrink (\d+)$/, "Make smaller ($1)"], [/^(Stamp|Lock|Number) (\d+)$/, "$1 ($2)"], [/^Zipped up\.$/, "The new ZIP is ready."], [/^Start from a recipe, or add your own steps\.$/, "Choose ready-made steps, or add your own."], [/^Your recipes$/, "Your saved steps"], [/^Show on the desk$/, "Show on the start page"], [/^Save this recipe$/, "Save these steps"], [/^Open a recipe file$/, "Open a file with steps"],
], PARTS = [
  [/\bpick (it|them) up\b/g, "choose $1"], [/\bPicked up\b/g, "Chosen"], [/\bpicked up\b/g, "chosen"], [/\bPut down (at|where)\b/g, "Now $1"], [/\bputs (it|them) down\b/g, "leaves $1 there"], [/“Clear the desk”/g, "“Take all papers away”"], [/\b(the|your) desk\b/g, "the start page"], [/\bThe desk\b/g, "The start page"], [/\bdesk papers\b/g, "papers on the start page"],
  [/\b(t|T)hen zip (it|them) up again\b/g, "$1hen save $2 as a ZIP again"], [/\bPick (?!up\b)/g, "Choose "], [/\bpick (?!up\b)/g, "choose "], [/\bZip it up\b/g, "Save the ZIP"], [/\bzip it up\b/g, "save the ZIP"], [/\brecipe file\b/g, "file with steps"], [/\bRecipes\b/g, "Saved steps"], [/\brecipes\b/g, "saved steps"], [/\b(a|this|the) recipe\b/g, (m, a) => (a === "a" ? "saved steps" : "these steps")], [/\bThis recipe\b/g, "This list of steps"], [/\b(whole|big) pile\b/g, "$1 set of files"], [/\bin the pile\b/g, "in the list"],
], HINT = /desk|hand$|pick|recipe|pile|zip |zipped|down|Add paper|inside a ZIP|^\s*(Earlier|Later|Odd|Even|Blank|Reverse|Straight to one job|(Shrink|Stamp|Lock|Number) \d+)\s*$/i, said = new Map();
/** Never inside a paper, a field or the name of a file: those are the words of the reader. */
const THEIRS = "textarea,script,style,[contenteditable=true],.ed-pg,.pv-pg,.papers,.files b,.outs b,bdi,.zd-cap,.zd-bar h1,.rn-list", OURS = ".prose,.lede,.small,.note,.zd,.zd-sheet,.desk,.dlg,#toast,footer,[role=status]:not(.out *),main>.w:not(:has(>#tool))";
function plain(n) {
  const was = n.data; if (!HINT.test(was) || said.get(n)?.[1] === was || n.parentElement?.closest(THEIRS)) return; const text = was.trim();
  if (text === "Put on the desk" && "room" in document.documentElement.dataset) return; // zip-room.js looks for these words
  let t = text; for (const [a, b] of n.parentElement?.closest(OURS) ? [...PLAIN, ...PARTS] : PLAIN) t = t.replace(a, b); if (t === text) return; t = was.replace(text, () => t); said.set(n, [was, t]); n.data = t;
}
const walk = (n) => { if (n.nodeType === 3) return plain(n); if (n.nodeType !== 1) return; const w = document.createTreeWalker(n, 4); while (w.nextNode()) plain(w.currentNode); };
/** Choices that few people need, outside the options of fields(): one button before them. The styles hide what follows it while it is shut. */
const TUCK = [[".fs", "prepend", "Printing on both sides?", () => $("#fs-ck")?.checked], [".rn-add", "before", "Build the names yourself"]];
function tuck() {
  for (const [at, how, words, open] of TUCK) {
    const p = $("#tool " + at), there = p && (how === "prepend" ? p.firstElementChild : p.previousElementSibling); if (!p || there?.matches(".sm-tuck")) continue;
    const b = el("button.btn.ghost.sm-more.sm-tuck", { type: "button", "aria-expanded": String(!!open?.()), onclick: () => b.setAttribute("aria-expanded", String(b.getAttribute("aria-expanded") !== "true")) }, words); p[how](b); undo.add(() => b.remove());
  }
}
function lists() {
  walk(document.body); tuck();
  const eye = new MutationObserver((l) => { for (const m of l) if (m.type === "characterData") plain(m.target); else for (const n of m.addedNodes) walk(n); tuck(); if (said.size > 600) for (const n of [...said.keys()]) if (!n.isConnected) said.delete(n); }); eye.observe(document.body, { subtree: true, childList: true, characterData: true });
  undo.add(() => { eye.disconnect(); for (const [n, [was, now]] of said) if (n.data === now) n.data = was; said.clear(); });
}
