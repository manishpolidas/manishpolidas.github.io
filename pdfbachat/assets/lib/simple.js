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
  const keep = (ASK[id] || "").split(" "), must = ([o]) => keep.includes(o.id) || /^l_/.test(o.id) || /^(file|password)$/.test(o.type) || /^I /.test(o.label || "");
  const rows = box.asks.filter((r) => !must(r) && r[1].parentNode === box), last = $(":scope>.dk-last", step); if (!rows.length) return; done.add(box);
  const b = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => open(!f.open) }, "More choices"), f = { open: false, box };
  const open = (v) => { f.open = v; box.classList.toggle("sm-shut", !v); last?.classList.toggle("sm-gone", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : "More choices"; };
  for (const r of rows) r[1].classList.add("sm-row"); rows[0][1].before(b); const was = h2.textContent, only = box.asks.every((r) => rows.includes(r)); h2.textContent = was.replace("Options", "Fill this in"); step.classList.toggle("sm-only-more", only); open(false);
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

/** On or off. "Add to favourites" goes from the top of a tool to its foot. */
export function dress(v) {
  if (v === on) return; on = v; order(); rooms(v); if (!v) { for (const f of undo) f(); undo.clear(); return; }
  every(); for (const b of $$(".out:not([hidden])")) if ($(":scope>.verdict", b)) result(b);
  const fav = $("#fav"), at = fav?.parentNode, foot = $(".prose"); if (fav && foot) { foot.after(fav); undo.add(() => at.append(fav)); }
}
