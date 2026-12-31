// The theme Simple (simple.css): what can be left alone is folded, in one place for all tools. ui.js loads this only with that theme, and calls dress(false) when another look is chosen, which puts everything back.
import { $, $$, el } from "./core.js";
/** Options that stay in sight, because the tool is about them or they must be filled in. Fields for a file or a password, and a tick that starts with "I ", stay anyway. Everything else has a value that works and goes under "More choices". A new tool with a field that must be filled in has to be named here. */
const ASK = {
  "watermark-pdf": "kind text who why day", "both-sides": "line who why day", "convert-image": "to", "ocr-pdf": "lh lm", "resize-pdf": "size w h", "split-pdf": "mode n ranges mb level drop text", "split-pdf-in-half": "mode at rtl", "extract-pages": "pages", "n-up-pdf": "n",
  "flip-pdf": "way", "qr-on-pdf": "text", "bates-numbering": "prefix start", "pdf-fingerprint": "want", "transcribe-audio": "model lang", "translate-pdf": "to other", "summarize-pdf": "lang", "flashcards-from-pdf": "lang", "handwriting-to-pdf": "mode lang", "dark-mode-pdf": "look",
  "mix-pdf": "rev", "booklet-pdf": "size bind sides", "header-footer": "h1 tl tc tr h2 bl bc br", "gst-filing-prep": "kind ref name first titles mb",
};
/** Here every option is what the page is for. */
const WHOLE = new Set("pdf-metadata sanitize-pdf crop-pdf flatten-pdf overlay-pdf".split(" "));
let on = false; const undo = new Set(), done = new WeakSet(), folds = new Map();

/* ---------- Options ---------- */
/** box: the fields made by fields() in ui.js. Only the parts called "Options", and "Reading the file" or "Scanned pages" (kit.js, about scans), are folded. The rows get a class and stay where they are, and one button stands before the first of them. What stays in sight goes before the button. */
function fold(box) {
  const step = box.closest?.(".step"), h2 = step && $("h2", step), id = $("#tool")?.dataset.tool; if (!on || done.has(box) || !h2 || box.parentNode !== step || !/^\d+\. (Options|Reading the file|Scanned pages)$/.test(h2.textContent)) return; const read = /Reading|Scanned/.test(h2.textContent), name = read ? "Choices for a scan" : "More choices";
  const keep = (ASK[id] || "").split(" "), must = ([o]) => keep.includes(o.id) || /^l_/.test(o.id) || /^(file|password)$/.test(o.type) || /^I /.test(o.label || "");
  const rows = box.asks.filter((r) => !must(r) && r[1].parentNode === box), last = $(":scope>.dk-last", step); done.add(box);
  if (WHOLE.has(id) || !rows.length) { const was = h2.textContent; h2.textContent = was.replace("Options", "Your choices"); return void undo.add(() => { h2.textContent = was; done.delete(box); }); }
  const b = el("button.btn.ghost.sm-more", { type: "button", "aria-expanded": "false", onclick: () => open(!f.open) }, name), f = { open: false, box, b, only: !read && rows.length === box.asks.length };
  const open = (v) => { f.open = v; box.classList.toggle("sm-shut", !v); last?.classList.toggle("sm-gone", !v); b.setAttribute("aria-expanded", String(v)); b.textContent = v ? "Fewer choices" : name; };
  const kids = [...box.childNodes]; for (const r of rows) r[1].classList.add("sm-row"); rows[0][1].before(b); for (const r of box.asks) if (keep.includes(r[0].id) && b.compareDocumentPosition(r[1]) & 4) b.before(r[1]); const was = h2.textContent, only = f.only; h2.textContent = was.replace("Options", "Fill this in"); step.classList.toggle("sm-only-more", only); open(false);
  // A choice that is not the usual one is never out of sight.
  const usual = (o) => o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "");
  f.look = () => { if (!f.open && ((last && !last.classList.contains("dk-none")) || rows.some(([o, r, i]) => i && !r.hidden && String(box.val[o.id] ?? "") !== String(usual(o))))) open(true); };
  f.show = () => open(true); f.look(); folds.set(box, f);
  undo.add(() => { for (const r of rows) r[1].classList.remove("sm-row"); b.remove(); if (kids.some((n, i) => box.childNodes[i] !== n)) box.append(...kids); h2.textContent = was; step.classList.remove("sm-only-more"); box.classList.remove("sm-shut"); last?.classList.remove("sm-gone"); done.delete(box); folds.delete(box); });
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

/** On or off. "Add to favourites" goes from the top of a tool to its foot. */
export function dress(v) {
  if (v === on) return; on = v; order(); if (!v) { for (const f of undo) f(); undo.clear(); return; }
  every(); for (const b of $$(".out:not([hidden])")) if ($(":scope>.verdict", b)) result(b);
  const fav = $("#fav"), at = fav?.parentNode, foot = $(".prose"); if (fav && foot) { foot.after(fav); undo.add(() => at.append(fav)); }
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
