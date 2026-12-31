// The theme Simple (simple.css): what can be left alone is folded, in one place for all tools. ui.js loads this only with that theme, and calls dress(false) when another look is chosen, which puts everything back.
import { $, $$, el } from "./core.js";
/** Options that stay in sight, because the tool is about them or they must be filled in. Fields for a file or a password, and a tick that starts with "I ", stay anyway. Everything else has a value that works and goes under "More choices". A new tool with a field that must be filled in has to be named here. */
const ASK = {
  "compress-pdf": "size unit", "compress-image": "kb", "watermark-pdf": "kind text who why day", "both-sides": "line who why day", "convert-image": "to", "ocr-pdf": "lh lm txt", "resize-pdf": "size w h", "split-pdf": "mode n ranges mb level drop text", "split-pdf-in-half": "mode at rtl", "extract-pages": "pages", "n-up-pdf": "n",
  "flip-pdf": "way", "qr-on-pdf": "text", "bates-numbering": "prefix start", "pdf-fingerprint": "want", "transcribe-audio": "model lang", "translate-pdf": "to other", "summarize-pdf": "lang", "flashcards-from-pdf": "lang", "handwriting-to-pdf": "mode lang", "dark-mode-pdf": "look",
  "mix-pdf": "rev", "booklet-pdf": "size bind sides", "header-footer": "h1 tl tc tr h2 bl bc br", "gst-filing-prep": "kind ref name first titles mb",
};
/** Here every option is what the page is for. */
const WHOLE = new Set("pdf-metadata sanitize-pdf crop-pdf flatten-pdf overlay-pdf".split(" "));
/** Tools that make a file smaller: the usual value of "mode". Whether a form asks for a size is the first question there, the other values stay under "More choices". */
const SIZE = { "compress-pdf": "balanced", "compress-image": "quality" };
/** What the part with the choices is called, where "Fill this in" says too little. */
const HEAD = { "compress-pdf": "How small must it be?", "compress-image": "How small must it be?", "ocr-pdf": "Which language is it in?" };
/** Buttons in everyday words: by the tool and the words they have elsewhere, or by the words alone. */
const BUTTONS = {
  "Compress PDF": "Make it smaller", Compress: "Make it smaller", "Make searchable": "Read the paper", "Convert to Word": "Turn it into Word", "Protect PDF": "Lock it", "Unlock PDF": "Take the lock off",
  "image-to-pdf Choose files": "Choose photos", "image-to-pdf Make PDF": "Make one PDF",
};
let on = false; const undo = new Set(), done = new WeakSet(), folds = new Map();

/* ---------- Options ---------- */
/** box: the fields made by fields() in ui.js. Only the parts called "Options", and "Reading the file" or "Scanned pages" (kit.js, about scans), are folded. The rows get a class and stay where they are, and one button stands before the first of them. What stays in sight goes before the button. */
function fold(box) {
  const step = box.closest?.(".step"), h2 = step && $("h2", step), id = $("#tool")?.dataset.tool; if (!on || done.has(box) || !h2 || box.parentNode !== step || !/^\d+\. (Options|Reading the file|Scanned pages)$/.test(h2.textContent)) return; const read = /Reading|Scanned/.test(h2.textContent), name = read ? "Choices for a scan" : "More choices";
  const keep = [...(ASK[id] || "").split(" "), ...sized()], must = ([o]) => keep.includes(o.id) || /^l_/.test(o.id) || /^(file|password)$/.test(o.type) || /^I /.test(o.label || "");
  const rows = box.asks.filter((r) => !must(r) && r[1].parentNode === box), last = $(":scope>.dk-last", step); done.add(box);
  if (WHOLE.has(id) || !rows.length) { const was = h2.textContent; h2.textContent = was.replace("Options", "Your choices"); return void undo.add(() => { h2.textContent = was; done.delete(box); }); }
  const b = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => open(!f.open) }, name), f = { open: false, box, b, only: !read && rows.length === box.asks.length };
  const open = (v) => { f.open = v; box.classList.toggle("sm-shut", !v); last?.classList.toggle("sm-gone", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : name; };
  const kids = [...box.childNodes]; for (const r of rows) r[1].classList.add("sm-row"); rows[0][1].before(b); for (const r of box.asks) if (keep.includes(r[0].id) && b.compareDocumentPosition(r[1]) & 4) b.before(r[1]); const was = h2.textContent, only = f.only; h2.textContent = was.replace("Options", HEAD[id] || "Fill this in"); const size = SIZE[id] && !read && sizes(box, SIZE[id]), lone = only ? lonely(step) : null; step.classList.toggle("sm-only-more", only); open(false);
  // A choice that is not the usual one is never out of sight.
  const usual = (o) => o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
  f.look = () => { if (!f.open && ((last && !last.classList.contains("dk-none")) || rows.some(([o, r, i]) => i && !r.hidden && !(o.id === "mode" && SIZE[id] && box.val.mode === "target") && String(box.val[o.id] ?? "") !== String(usual(o))))) open(true); };
  f.show = () => open(true); f.look(); folds.set(box, f);
  undo.add(() => { size?.(); lone?.(); for (const r of rows) r[1].classList.remove("sm-row"); b.remove(); if (kids.some((n, i) => box.childNodes[i] !== n)) box.append(...kids); h2.textContent = was; step.classList.remove("sm-only-more"); box.classList.remove("sm-shut"); last?.classList.remove("sm-gone"); done.delete(box); folds.delete(box); });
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
function button(b) {
  if (!on || done.has(b)) return; done.add(b); const id = $("#tool").dataset.tool, get = (t) => BUTTONS[id + " " + t] || BUTTONS[t]; let was;
  const say = () => { const t = b.textContent, n = get(t); if (n) { was = t; b.textContent = n; } }, eye = new MutationObserver(say); say(); eye.observe(b, { childList: true, characterData: true, subtree: true });
  undo.add(() => { eye.disconnect(); done.delete(b); if (was && b.textContent === get(was)) b.textContent = was; });
}
const every = () => { for (const b of $$("#tool .step.run .btn,#tool .drop>.btn")) button(b); for (const b of $$("#tool .step>.flds")) if (b.asks) fold(b); };
document.addEventListener("pb-flds", (e) => { if (on) every(); fold(e.detail); });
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

/* ---------- Editor, reader, boards and windows ---------- */
/* Long rows of tools are cut to the few that matter, and one button shows the rest. These rows come and go with a file, so the tool is watched while this theme is on. undo puts everything back. */
/** One button for some parts of the page. put(b) sets it in its place. shown: they are open from the start. */
function tuck(nodes, put, { more = "More choices", less = "Fewer choices", shown = false } = {}) {
  nodes = nodes.filter(Boolean); if (!nodes.length) return; let is; const b = el("button.btn.ghost.sm-more", { type: "button", onclick: () => show(!is) });
  const show = (v) => { is = v; for (const n of nodes) n.classList.toggle("sm-tk", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? less : more; };
  put(b); show(shown); undo.add(() => { b.remove(); for (const n of nodes) n.classList.remove("sm-tk"); });
}
const says = (n) => n.getAttribute("aria-label") || n.textContent.trim(), named = (n, list) => [...n.children].filter((x) => list.includes(says(x)));
/** The tools that stay in the bar of the editor. */
const FEW = { "sign-pdf": "sign date", "edit-pdf": "edittext text", "annotate-pdf": "hl note pen" };
function editorBar(top) {
  const box = top.closest(".ed"), id = $("#tool").dataset.tool, ts = $(".ed-ts", box), extra = $(".ed-more", box), mo = $(".mo", box), prop = $(".ed-prop", box), sel = $("[data-t=select]", box), ur = $(".ed-ur", box), were = [...ts.children]; if (!prop || !sel) return;
  box.classList.add("sm-ed"); undo.add(() => { box.classList.remove("sm-ed", "sm-fine"); ts.append(...were); });
  // Nothing in hand is how it starts and needs no button. With a tool in hand the same button ends that.
  if (sel.title === "Select") { const word = sel.lastChild; word.textContent = sel.title = "Done"; sel.classList.add("sm-end"); prop.append(sel); undo.add(() => { word.textContent = sel.title = "Select"; sel.classList.remove("sm-end"); }); }
  if (id !== "create-pdf-form") { const b = el("button.btn.ghost.small.sm-more.sm-set", { type: "button", "aria-expanded": "false", onclick: () => { const v = box.classList.toggle("sm-fine"); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : "More choices"; } }, "More choices"); prop.append(b); undo.add(() => b.remove()); }
  // On a phone a printed line is as high as a grain of rice, and a tap meets the one beside it. So the page comes closer first.
  const near = () => { const stage = $(".ed-stage", box), pg = $(".pg", stage), more = $(".ed-nav [aria-label='Zoom in']", box); if (innerWidth > 640 || !pg) return; let n = 0; while (pg.offsetWidth < stage.clientWidth * 1.5 && n++ < 6) more.click(); if (n) stage.scrollLeft = 0; }, words = $("[data-t=edittext]", box); if (id === "edit-pdf" && words) { words.addEventListener("click", near); undo.add(() => words.removeEventListener("click", near)); }
  if (!mo || !FEW[id]) return;
  const keep = FEW[id].split(" "), redo = ur.lastChild, whole = el("button.tb.sm-fit", { type: "button", onclick: () => $(".ed-nav>.btn", box).click() }, el("span", {}, "Whole page"));
  extra.classList.add("sm-pop"); extra.prepend(...were.filter((b) => b !== sel && b !== mo && !keep.includes(b.dataset.t))); extra.append(redo, whole);
  const shut = () => { if (!extra.hidden) mo.click(); }, pick = (e) => { if (e.target.closest("button")) shut(); }, esc = (e) => { if (e.key === "Escape" && !extra.hidden) { e.stopPropagation(); shut(); mo.focus(); } };
  const out = (e) => { if (!box.isConnected) return stop(); if (!extra.contains(e.target) && !mo.contains(e.target)) shut(); }, stop = () => { document.removeEventListener("pointerdown", out, true); box.removeEventListener("keydown", esc, true); extra.removeEventListener("click", pick); };
  document.addEventListener("pointerdown", out, true); box.addEventListener("keydown", esc, true); extra.addEventListener("click", pick);
  undo.add(() => { stop(); shut(); extra.classList.remove("sm-pop"); whole.remove(); ur.append(redo); });
}
const LESS = { more: "More", less: "Less" }, plain = (o, [q, , i]) => !i || String(o.val[q.id] ?? "") === String(q.def ?? (q.type === "check" ? false : q.type === "select" ? q.options[0][0] : ""));
/** What is folded where: the first word finds the part, the second folds it. */
const PARTS = [
  [".ed-bar", editorBar],
  [".ff-side", (n) => { const acts = $(":scope>.acts", n), next = acts.nextSibling; n.append(acts); undo.add(() => n.insertBefore(acts, next)); tuck([acts], (b) => acts.before(b)); }],
  [".rd-side", (n) => tuck([$$(".ckl", n)[1]], (b) => $(".acts", n).before(b))],
  [".vw", (n) => { const [a, f] = $$(":scope>.tools", n), stay = ["Previous page", "Page number", "Next page", "Zoom out", "Zoom in", "Reading view", "Print"]; tuck([...[...a.children].filter((x) => !stay.includes(says(x)) && (x.nodeName !== "SPAN" || x.className === "vwpct")), f], (b) => a.append(b), LESS); }],
  [".brd", (n) => { const [a, c, z] = $$(":scope>.tools", n), stay = ["Pen", "Eraser", "Text", "Undo"]; tuck([...[...a.children].filter((x) => x.type !== "file" && !stay.includes(says(x))), ...[...c.children].slice(1), ...[...z.children].filter((x) => !["Zoom out", "Zoom in", "Save as", "PNG", "PDF", "Clear board"].includes(says(x)))], (b) => a.append(b), LESS); }],
  [".scpair", (n) => {
    const [a, l] = $$(":scope>.tools", n.parentNode), o = $$("#tool .step>.flds").at(-1); if (!l) return; tuck([...named(a, ["Find edges", "Whole picture", "Several papers", "Earlier", "Later"]), l], (b) => l.before(b));
    if (o?.asks && !met.has(o)) { met.add(o); tuck(o.asks.map((r) => r[1]), (b) => o.before(b), { shown: !o.asks.every((r) => plain(o, r)) }); }
  }],
  [".cr-mm", (n) => tuck([n.parentNode], (b) => n.parentNode.before(b), { more: "Type the size to cut", less: "Hide the sizes" })],
];
let met = new WeakSet();
const parts = () => { if (on) for (const [q, f] of PARTS) for (const n of $$("#tool " + q)) if (!met.has(n)) { met.add(n); try { f(n); } catch (e) { console.warn(e); } } };
const watch = new MutationObserver(parts), windows = new MutationObserver((l) => { for (const m of l) for (const d of m.addedNodes) if (d.nodeName === "DIALOG") { const up = $(".sgt [data-m=upload]", d); if (up) up.textContent = "Picture"; } });
/** Called by dress. */
function rooms(v) { if (!v) { watch.disconnect(); windows.disconnect(); met = new WeakSet(); return; } const t = $("#tool"); if (t) watch.observe(t, { childList: true, subtree: true }); windows.observe(document.body, { childList: true }); parts(); }

/** The answers of the search are under the field, and on a phone that is under the bar or the keyboard. So the field goes to the top of the screen with the first letter. */
const q = ask && $("#q"); q?.addEventListener("input", () => { const l = $("#find .big"); if (on && q.value && l.getBoundingClientRect().top > 100) l.scrollIntoView({ block: "start" }); });

/** On or off. "Add to favourites" goes from the top of a tool to its foot. */
export function dress(v) {
  if (v === on) return; on = v; order(); rooms(v); if (!v) { for (const f of undo) f(); undo.clear(); return; }
  every(); lists(); for (const b of $$(".out:not([hidden])")) if ($(":scope>.verdict", b)) result(b);
  const fav = $("#fav"), at = fav?.parentNode, foot = $(".prose"); if (fav && foot) { foot.after(fav); undo.add(() => at.append(fav)); }
}

/* ========== Lists and organiser ========== */
/** A page for one size, such as "Compress PDF to 200 KB": that size stays in sight. */
function sized() { return /^\d+ *[KM]B$/i.test($("#tool")?.dataset.preset || "") ? ["size", "unit", "kb"] : []; }
/** What other looks say in pictures, here in plain words: [what is there, what is said]. Whole texts, and parts of the texts of the page itself (OURS), never of what was found in a paper. */
const PLAIN = [
  [/^Tap a page to pick it up$/, "Tap a page to choose it"], [/^(.+) is in your hand$/, "$1 is chosen"], [/^(\d+) (pages|pictures) are in your hand$/, "$1 $2 are chosen"], [/^The desk is empty$/, "There is no page here"], [/^Add paper to start$/, "Add a file to start"], [/^Add paper$/, "Add a file"],
  [/^Download all \(ZIP\)$/, "Download all in one file (ZIP)"], [/^Put down$/, "Choose none"], [/^Pick all$/, "Choose all"], [/^Pick pages$/, "Choose pages"], [/^Earlier$/, "Move earlier"], [/^Later$/, "Move later"], [/^Odd$/, "Pages 1, 3, 5"], [/^Even$/, "Pages 2, 4, 6"], [/^Blank$/, "Add empty page"], [/^Reverse$/, "Last page first"],
  [/^Put on the desk$/, "Open it on the start page"], [/^Clear the desk$/, "Take all papers away"], [/^The desk is clear\.$/, "All papers are taken away."], [/^Fix what’s inside a ZIP\.$/, "Open a ZIP"], [/^Straight to one job$/, "Pages for one exact job"],
  [/^(\d+ files?) picked$/, "$1 chosen"], [/^Shrink (\d+)$/, "Make smaller ($1)"], [/^(Stamp|Lock|Number) (\d+)$/, "$1 ($2)"], [/^Zipped up\.$/, "The new ZIP is ready."], [/^Start from a recipe, or add your own steps\.$/, "Choose ready-made steps, or add your own."], [/^Your recipes$/, "Your saved steps"], [/^Show on the desk$/, "Show on the start page"], [/^Save this recipe$/, "Save these steps"], [/^Open a recipe file$/, "Open a file with steps"],
], PHRASES = [
  [/\bpick (it|them) up\b/g, "choose $1"], [/\bPicked up\b/g, "Chosen"], [/\bpicked up\b/g, "chosen"], [/\bPut down (at|where)\b/g, "Now $1"], [/\bputs (it|them) down\b/g, "leaves $1 there"], [/“Clear the desk”/g, "“Take all papers away”"], [/\b(the|your) desk\b/g, "the start page"], [/\bThe desk\b/g, "The start page"], [/\bdesk papers\b/g, "papers on the start page"],
  [/\b(t|T)hen zip (it|them) up again\b/g, "$1hen save $2 as a ZIP again"], [/\bPick (?!up\b)/g, "Choose "], [/\bpick (?!up\b)/g, "choose "], [/\bZip it up\b/g, "Save the ZIP"], [/\bzip it up\b/g, "save the ZIP"], [/\brecipe file\b/g, "file with steps"], [/\bRecipes\b/g, "Saved steps"], [/\brecipes\b/g, "saved steps"], [/\b(a|this|the) recipe\b/g, (m, a) => (a === "a" ? "saved steps" : "these steps")], [/\bThis recipe\b/g, "This list of steps"], [/\b(whole|big) pile\b/g, "$1 set of files"], [/\bin the pile\b/g, "in the list"],
], HINT = /desk|hand$|\(ZIP\)$|pick|recipe|pile|zip |zipped|down|Add paper|inside a ZIP|^\s*(Earlier|Later|Odd|Even|Blank|Reverse|Straight to one job|(Shrink|Stamp|Lock|Number) \d+)\s*$/i, said = new Map();
/** Never inside a paper, a field or the name of a file: those are the words of the reader. */
const THEIRS = "textarea,script,style,[contenteditable=true],.ed-pg,.pv-pg,.papers,.files b,.outs b,bdi,.zd-cap,.zd-bar h1,.rn-list", OURS = ".prose,.lede,.small,.note,.zd,.zd-sheet,.desk,.dlg,#toast,footer,[role=status]:not(.out *),main>.w:not(:has(>#tool))";
function reword(n) {
  const was = n.data; if (!HINT.test(was) || said.get(n)?.[1] === was || n.parentElement?.closest(THEIRS)) return; const text = was.trim();
  if (text === "Put on the desk" && "room" in document.documentElement.dataset) return; // zip-room.js looks for these words
  let t = text; for (const [a, b] of n.parentElement?.closest(OURS) ? [...PLAIN, ...PHRASES] : PLAIN) t = t.replace(a, b); if (t === text) return; t = was.replace(text, () => t); said.set(n, [was, t]); n.data = t;
}
const walk = (n) => { if (n.nodeType === 3) return reword(n); if (n.nodeType !== 1) return; const w = document.createTreeWalker(n, 4); while (w.nextNode()) reword(w.currentNode); };
/** Choices that few people need, outside the options of fields(): one button before them. The styles hide what follows it while it is shut. */
const TUCK = [[".fs", "prepend", "Printing on both sides?", () => $("#fs-ck")?.checked], [".rn-add", "before", "Build the names yourself"]];
function tuckLists() {
  for (const [at, how, words, open] of TUCK) {
    const p = $("#tool " + at), there = p && (how === "prepend" ? p.firstElementChild : p.previousElementSibling); if (!p || there?.matches(".sm-tuck")) continue;
    const b = el("button.btn.ghost.sm-more.sm-tuck", { type: "button", "aria-expanded": String(!!open?.()), onclick: () => b.setAttribute("aria-expanded", String(b.getAttribute("aria-expanded") !== "true")) }, words); p[how](b); undo.add(() => b.remove());
  }
}
function lists() {
  walk(document.body); tuckLists();
  const eye = new MutationObserver((l) => { for (const m of l) if (m.type === "characterData") reword(m.target); else for (const n of m.addedNodes) walk(n); tuckLists(); if (said.size > 600) for (const n of [...said.keys()]) if (!n.isConnected) said.delete(n); }); eye.observe(document.body, { subtree: true, childList: true, characterData: true });
  undo.add(() => { eye.disconnect(); for (const [n, [was, now]] of said) if (n.data === now) n.data = was; said.clear(); });
}

/* == forms and text pages == */
/** "Language of the scan" is folded for a file that has words of its own. For a scan it decides whether the words come out right, so there it stands in sight. */
const scans = new WeakMap(), scan = (file) => { if (!scans.has(file)) scans.set(file, look(file).catch(() => false)); return scans.get(file); };
async function look(file) {
  if (!/\.pdf$/i.test(file.name)) return false; const { openJs, readPage } = await import("./core.js"), d = await openJs(new Uint8Array(await file.arrayBuffer()));
  try { for (let n = 1; n <= Math.min(3, d.numPages); n++) if ((await readPage(await d.getPage(n), { ocr: "off" })).needs) return true; return false; } finally { d.loadingTask?.destroy(); }
}
let turn = 0;
document.addEventListener("pb-busy", async () => {
  if (!on || ![...folds.keys()].some((b) => b.asks.some(([o]) => o.id === "langs"))) return; const me = ++turn, { filesOpen } = await import("./ui.js"); let is = false; for (const f of filesOpen()) if (await scan(f)) { is = true; break; }
  if (me !== turn || !on) return;
  for (const [box, f] of folds) { const r = box.asks.find(([o]) => o.id === "langs"); if (!r) continue; if (r[1].classList.contains("sm-row") !== is) continue; r[1].classList.toggle("sm-row", !is); is ? f.b.before(r[1]) : f.b.after(r[1]); if (is) box.closest(".step").classList.remove("sm-only-more"); else if (f.only) box.closest(".step").classList.add("sm-only-more"); }
});
