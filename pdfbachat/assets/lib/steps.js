// Saved steps: the recipes of the Workflow page, kept in this browser, and their buttons on the home desk. Look: steps.css.
// Recipes that are passed on: recipe.js. The ready ones: recipes.js.
// The recipes stay as they always were, under pb-recipes: {name: [[tool, {choices}], ...]}. A step with a condition: see the end of only.js. What is not shown on the desk and what ran last is kept beside them, under pb-steps: {hide: [names], last: {name: time}, pin: [names that come first]}.
import { $, el, plural } from "./core.js";
import { lacks, pack, unpack, withOnly } from "./only.js";
const KEY = "pb-recipes", MORE = "pb-steps";
const get = (k) => { try { const v = JSON.parse(localStorage.getItem(k)); return v && typeof v === "object" && !Array.isArray(v) ? v : {}; } catch { return {}; } };
const put = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } };
const more = () => { const m = get(MORE); return { hide: Array.isArray(m.hide) ? m.hide : [], last: m.last && typeof m.last === "object" ? m.last : {}, pin: Array.isArray(m.pin) ? m.pin.filter((n) => typeof n === "string") : [] }; };
const without = (o, name) => Object.entries(o).filter(([n]) => n !== name);

/** {name: [[tool, {choices}, condition], ...]}, in the order they were saved. */
export const recipes = () => Object.fromEntries(Object.entries(get(KEY)).filter(([, l]) => Array.isArray(l) && l.length && l.every((s) => Array.isArray(s) && typeof s[0] === "string")).map(([n, l]) => [n, l.map(unpack)]));
/** Keeps a recipe, the newest at the end. False when this browser does not keep it. */
export const save = (name, steps) => put(KEY, Object.fromEntries([...without(get(KEY), name), [name, steps.map(pack)]])) && (used(name), true);
/** Takes a recipe away. Gives back a function that brings it back as it was. */
export function forget(name) { const a = get(KEY), b = get(MORE), m = more(); put(KEY, Object.fromEntries(without(a, name))); put(MORE, { ...m, hide: m.hide.filter((n) => n !== name), last: Object.fromEntries(without(m.last, name)), pin: m.pin.filter((n) => n !== name) }); return () => { put(KEY, a); put(MORE, b); }; }
export const shown = (name) => !more().hide.includes(name);
export function show(name, on) { const m = more(); put(MORE, { ...m, hide: m.hide.filter((n) => n !== name).concat(on ? [] : name) }); }
export const pinned = (name) => more().pin.includes(name);
export const pin = (name, on) => { const m = more(); return put(MORE, { ...m, pin: m.pin.filter((n) => n !== name).concat(on ? name : []) }); };
/** Names with the pinned ones first, all else as it was. */
export const pinsFirst = (l) => { const p = more().pin; return [...l.filter((n) => p.includes(n)), ...l.filter((n) => !p.includes(n))]; };
export function used(name) { if (!(name in recipes())) return; const m = more(); put(MORE, { ...m, last: Object.fromEntries([...without(m.last, name), [name, Date.now()]]) }); }

/** The steps that only the workflow has. */
export const OWN = { rotate: "Rotate all pages", merge: "Merge into one", name: "Name by what is in it" };
const TOPDF = { docx: "word-to-pdf", xlsx: "excel-to-pdf", pptx: "powerpoint-to-pdf", html: "html-to-pdf", htm: "html-to-pdf", md: "markdown-to-pdf", txt: "text-to-pdf", csv: "csv-to-pdf", tsv: "csv-to-pdf", epub: "epub-to-pdf", ...Object.fromEntries("jpg jpeg jfif png webp gif bmp svg avif heic heif tif tiff".split(" ").map((x) => [x, "image-to-pdf"])) };
export const ACCEPT = ".pdf,application/pdf,image/*," + Object.keys(TOPDF).map((x) => "." + x).join(",");
/** The tool that turns this file into a PDF first. */
export const maker = (f) => TOPDF[f.name.split(".").pop().toLowerCase()] || "image-to-pdf";

/** What a step still has to ask before it can run: {ids: fields, ask: for the button, say: in full, note}. Null when it has all it needs. v: its choices; passwords and files are never in a saved recipe. */
export function needs(id, v = {}, name = id) {
  const no = (k) => !String(v[k] ?? "").trim();
  if (id === "protect-pdf") {
    const limits = ["print", "copy", "edit", "note"].some((k) => v[k] === false);
    if (limits ? !v.owner : !v.pw) return limits ? { ids: ["owner", "pw", "pw2"], ask: "Asks for a password", say: `Type a password for ${name}`, note: "These steps limit what readers may do. The first password lifts those limits. To ask for a password when the file is opened too, fill in the other two." } : { ids: ["pw", "pw2"], ask: "Asks for a password", say: `Type a password for ${name}` };
    if (v.pw && v.pw !== v.pw2) return { ids: ["pw", "pw2"], ask: "Asks for a password", say: `The two passwords for ${name} are not the same`, first: "pw2" };
  }
  if (id === "overlay-pdf" && !v.pdf) return { ids: ["pdf"], ask: "Asks for a file", say: `Choose the file for ${name}` };
  if (id === "watermark-pdf" && v.kind === "image" && !v.img) return { ids: ["img"], ask: "Asks for a picture", say: `Choose a picture for ${name}` };
  if (id === "watermark-pdf" && v.kind === "who" && no("who")) return { ids: ["who", "why"], ask: "Asks who the copy is for", say: `Type who the copy is for in ${name}` };
  if (id === "qr-on-pdf" && no("text")) return { ids: ["text"], ask: "Asks for a link or text", say: `Type the link or text for ${name}` };
  if (id === "name" && v.main === "words" && no("words")) return { ids: ["words"], ask: "Asks for the words of the name", say: `Type the words for ${name}` };
  return null;
}

/* ---------- On the desk ---------- */
const ONE = { zip: "ZIP", sound: "recording" };
/** The buttons on the paper. d: {base, names() the list of tools, fits(paper), kinds(papers) in words, go(name, papers), drop(name, FileList)}. Gives back a function to call with the papers in use and how many are out. */
export function desk(d) {
  const list = el("ul.ys-list"), all = el("a.ys-all", { href: d.base + "workflow/", "data-n": "Workflow builder" }, "All my steps"), box = el("section.ys", { hidden: true, "aria-labelledby": "ys-h" }, el("h3", { id: "ys-h" }, "Your steps"), list, el("p.small.ys-new", {}, "Your papers stay as they are. You get new copies."), all);
  const ready = el("p.small.ys-ready", { hidden: true }, "Your steps are ready. Add papers first."), quiet = el("a.ys-quiet", { href: d.base + "workflow/", "data-n": "Workflow builder", hidden: true }, "Do several steps at once");
  $("#fits").before(box); $("#fits").after(quiet); $("#paper .pb").after(ready);
  let rows = [], ts = null, any = false, ps = [], n = 0, turn = 0;
  const known = (id) => id in OWN || ts.some((t) => t.id === id), name = (id) => OWN[id] || ts?.find((t) => t.id === id)?.name || "";
  /** fresh: the page was just opened, so the last used goes first. Later the order stays, and only what is new comes in front. */
  async function read(fresh) {
    const me = ++turn, r = recipes(), m = more(), at = (x) => +m.last[x] || 0; if (Object.keys(r).length && !ts) ts = await d.names().catch(() => null); if (me !== turn) return;
    any = Object.keys(r).length > 0; let l = Object.keys(r).filter((x) => !m.hide.includes(x)).reverse().sort((a, b) => at(b) - at(a));
    if (!fresh) { const was = rows.map((x) => x.name).filter((x) => l.includes(x)); l = l.filter((x) => !was.includes(x)).concat(was); }
    l = pinsFirst(l);
    const same = l.length === rows.length && l.every((x, i) => rows[i].name === x && rows[i].pin === m.pin.includes(x) && JSON.stringify(rows[i].steps) === JSON.stringify(r[x]));
    if (!same) { rows = l.map((x) => row(x, r[x], m.pin.includes(x))); list.replaceChildren(...rows.slice(0, 5).map((x) => x.li)); }
    all.className = "ys-all" + (rows.length > 5 || Object.keys(r).length > rows.length ? "" : rows.length > 3 ? " ys-ph" : " ys-no"); paint();
  }
  function row(x, steps, pin) {
    const words = steps.map(([id, , o]) => name(id) && withOnly(name(id), o)).filter(Boolean).join(", "), say = el("small"), b = el("button.ys-b", { type: "button" }, el("b", { dir: "auto" }, x), words && el("span", {}, words), say, el("i", { "aria-hidden": "true" }, "Drop to run")), li = el("li" + (pin ? ".ys-top" : ""), {}, b), it = { name: x, steps, pin, li, b, say, words };
    b.onclick = () => d.go(x, ps.filter(d.fits));
    // A file from outside can be dropped straight on the steps.
    const over = (e, on) => { if (![...e.dataTransfer.types].includes("Files")) return; e.preventDefault(); li.classList.toggle("ys-over", on); };
    li.addEventListener("dragenter", (e) => over(e, true)); li.addEventListener("dragover", (e) => over(e, true)); li.addEventListener("dragleave", (e) => { if (!li.contains(e.relatedTarget)) over(e, false); });
    li.addEventListener("drop", (e) => { li.classList.remove("ys-over"); $("#paper").classList.remove("over"); if (!e.dataTransfer.files.length) return; e.preventDefault(); e.stopPropagation(); d.drop(x, e.dataTransfer.files); });
    return it;
  }
  function paint() {
    const good = ps.filter(d.fits), bad = ps.filter((p) => !d.fits(p)), out = {}; for (const p of bad) { const w = ONE[p.k] || "file"; out[w] = (out[w] || 0) + 1; }
    box.hidden = !n || !any; ready.hidden = !!n || !rows.length; quiet.hidden = any || n < 2 || !good.length; list.hidden = !rows.length; $(".ys-new", box).hidden = !rows.length; if (!rows.length) all.className = "ys-all";
    for (const a of [all, quiet]) if (good.length) a.dataset.t = "workflow"; else delete a.dataset.t; // with papers it takes them along, without it is a plain link
    for (const r of rows) {
      const gone = ts ? r.steps.filter(([id]) => !known(id)).length : 0, asks = [...new Set(r.steps.flatMap(([id, v, o]) => [needs(id, v)?.ask, lacks(o)?.ask]).filter(Boolean))], slow = good.length >= 20 || r.steps.some(([id]) => id === "ocr-pdf");
      const t = !ps.length ? ["Tick a paper first"] : !good.length ? [`Cannot use ${d.kinds(bad)}`] : [gone && (gone === 1 ? "One step is not here any more" : `${gone} steps are not here any more`), ...asks, bad.length && "Leaves out " + Object.entries(out).map(([w, k]) => plural(k, w)).join(" and "), slow && "This can take some minutes"].filter(Boolean);
      r.b.disabled = !good.length; r.say.textContent = t.join(". "); r.say.hidden = !t.length; r.b.setAttribute("aria-label", [r.name, r.pin && "Pinned", r.words, ...t].filter(Boolean).join(". "));
    }
  }
  addEventListener("pageshow", (e) => { if (e.persisted) read(true); });
  document.addEventListener("visibilitychange", () => { if (!document.hidden) read(); });
  read(true);
  return (use, count) => { ps = use; n = count; paint(); };
}
