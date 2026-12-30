// Rename files by pattern: blocks in a row (words, number, date, old name, first line, words from the page: spot.js) make the new names, seen at once beside the old ones.
// The files themselves are never opened for saving: the same bytes go under a new name into a ZIP or a folder. Look: rename.css.
import { el, download, items, openBlob, rows, tick, UserError } from "./core.js";
import { dropzone, meter, busy, toast, room } from "./ui.js";
import { onStop, until } from "./stop.js";
import { cleanPath, packZip } from "./own/unzip.js";
import { button, choice } from "./kit.js";
import { askNew, canFolder, taken, writeAll } from "./to-folder.js";
import { isPdf, spots } from "./spot.js";

const num = (n) => n.toLocaleString("en"), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`, byName = (a, b) => a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });

/* ---------- Names, without a page ---------- */
const MAX = 240, enc = new TextEncoder(), weigh = (s) => enc.encode(s).length; // bytes: a phone or a Mac allows 255 for a name, and a ZIP program may add " (2)"
const HIDDEN = /[\x00-\x1f\x7f-\x9f\u200e\u200f\u202a-\u202e\u2066-\u2069\ufeff]/g, SIGNS = /[\\/:*?"<>|]/g, KEPT = /^(con|prn|aux|nul|com[\d¹²³]|lpt[\d¹²³])(?=\s*(\.|$))/i;
/** "scan.01.pdf" -> ["scan.01", ".pdf"]. "Report v1.2" and ".profile" have no ending. */
export const split = (n) => { const m = /^(.+?)((?:\.tar)?\.(?=[\w+~-]*[a-z]|\d{3}$)[\w+~-]{1,12})$/i.exec(n); return m ? [m[1], m[2]] : [n, ""]; };
const low = (s) => s.normalize("NFC").toLowerCase(), tidy = (s) => s.replace(/^[\s\-_.]+|[\s\-_]+$/g, "");
/** Without the signs that Windows does not allow. note(words) is called when a sign was replaced. */
const legal = (s, note) => { const t = s.replace(HIDDEN, "").replace(/\s/g, " "), r = t.replace(SIGNS, "-"); if (r !== t) note?.(`Windows does not allow ${[...new Set(t.match(SIGNS))].join(" ")} in a name, so “-” is used`); return r.trim(); };
const quote = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + (/[\p{L}\p{M}]$/u.test(s) ? "(?!\\p{M})" : ""); // a letter is not cut from its vowel sign
/** An old name without some words ("scan, copy"), and without the signs that stood around them. */
export function without(s, words) {
  const l = words.normalize("NFC").split(",").map((w) => w.trim()).filter(Boolean).sort((a, b) => b.length - a.length); if (!l.length) return s;
  const r = s.replace(new RegExp(`([\\s\\-_.]*)(?:${l.map(quote).join("|")})([\\s\\-_.]*)`, "giu"), (_, a, b) => a || b); return r === s ? s : tidy(r.replace(/\(\s*\)|\[\s*\]/g, "").replace(/\s+/g, " "));
}
export const swap = (s, find, to) => (find ? s.replace(new RegExp(quote(find.normalize("NFC")), "giu"), () => to) : s);
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), two = (n) => String(n).padStart(2, "0");
const FORMS = { iso: (y, m, d) => `${y}-${two(m)}-${two(d)}`, flat: (y, m, d) => `${y}${two(m)}${two(d)}`, words: (y, m, d) => `${d} ${MON[m - 1]} ${y}`, month: (y, m) => `${y}-${two(m)}`, year: (y) => String(y) };
export const dateText = (t, form = "iso") => { const d = new Date(t); return FORMS[form](d.getFullYear(), d.getMonth() + 1, d.getDate()); };
const graphemes = (s) => (Intl.Segmenter ? [...new Intl.Segmenter().segment(s)].map((x) => x.segment) : [...s]);
/** docs in their order: {name, path, date, hand, line, got}. p: {blocks, sep, short}. -> for each {name, stem, end, notes: [[words, class]], bad: "" | same | long, wait, check: why it should be looked at, base: the name before " (2)"} */
export function namesOf(docs, { blocks, sep, short }) {
  const n = docs.length, seen = new Map(), out = docs.map((d, i) => {
    const [old0, end] = split(d.name), old = old0.normalize("NFC"), notes = [], note = (t, c = "warn") => notes.some((x) => x[0] === t) || notes.push([t, c]); let wait = false, stem, kept = blocks.some((b) => b.type === "old"); const check = [];
    if (d.hand != null) { stem = legal(d.hand.normalize("NFC"), note); note("Typed by you", ""); }
    else {
      const parts = blocks.map((b) => {
        let s = "";
        if (b.type === "words") s = b.text;
        else if (b.type === "num") { const last = String(b.start + n - 1).length; s = String(b.start + i).padStart(b.digits === "auto" ? Math.max(2, last) : +b.digits, "0"); }
        else if (b.type === "date") { s = b.from === "file" ? dateText(d.date, b.form) : dateText(b.from === "pick" && b.day ? b.day + "T12:00" : Date.now(), b.form); if (b.from === "file" && d.undated) note("The date of this file is not known, so today is used. Add the file here again to get it."); }
        else if (b.type === "old") s = b.how === "less" ? without(old, b.less) : b.how === "swap" ? swap(old, b.find, b.to) : old;
        else if (b.type === "spot") { const g = d.got?.[b.id]; if (!g || g.wait) { wait = true; note("Reading", ""); } else { check.push(...g.why); g.why.slice(0, 2).forEach((w) => note(w)); s = g.date && b.form !== "raw" ? FORMS[b.form](g.date.y, g.date.m, g.date.d) : g.s; if (!s && !kept) { kept = true; s = old; note("The old name is used", ""); } } }
        else if (!d.line) { wait = true; note("Reading", ""); }
        else if (d.line.s) s = d.line.s; else { const own = blocks.some((x) => x.type === "old"); note(d.line.no + (own ? "" : ", so the old name is used")); s = own ? "" : old; }
        return { cut: b.type !== "num" && b.type !== "date", s: legal(s.normalize("NFC"), b.type === "spot" ? (t) => note(t, "") : note) };
      }).filter((x) => x.s);
      stem = parts.map((x) => x.s).join(sep); let over = weigh(stem + end) - MAX;
      if (short && over > 0) { const l = parts.filter((x) => x.cut).map((x) => ({ x, g: graphemes(x.s) })); while (over > 0) { const a = l.sort((a, b) => b.g.length - a.g.length)[0]; if (!a || a.g.length < 2) break; over -= weigh(a.g.pop()); } for (const { x, g } of l) x.s = g.join("").trim(); stem = parts.map((x) => x.s).join(sep); note("Shortened", ""); }
      if (!wait && !tidy(stem)) { stem = legal(old, note); note(blocks.length ? "Nothing would be left, so the old name is used" : "The old name is used, because there is no block", ""); }
    }
    if (short && d.hand != null && weigh(stem + end) > MAX) { const g = graphemes(stem); let k = weigh(stem + end); while (k > MAX && g.length) k -= weigh(g.pop()); stem = g.join("").trim(); note("Shortened", ""); }
    const same = stem === old; if (!same && /^\./.test(stem)) { stem = stem.replace(/^[.\s]+/, ""); note("A dot at the start would hide the file, so it was left out"); }
    if (/[.\s]$/.test(stem) && !(same && end)) { stem = stem.replace(/[.\s]+$/, ""); note("A dot at the end was left out"); }
    if (KEPT.test(stem)) { stem = stem.replace(KEPT, "$1-"); note("Windows keeps this name for itself, so “-” was added"); }
    if (!stem && !wait) { stem = "File"; note("This name was empty"); }
    if (!end) note("No ending", ""); const name = stem + end, r = { name, stem, end, notes, check, base: stem, bad: weigh(name) > MAX && !(same && weigh(name) < 256) ? "long" : "", wait }; if (r.bad) note("Too long", "bad");
    r.at = d.path + "/"; r.hand = d.hand != null; return r;
  });
  if (blocks.some((b) => b.type === "spot")) apart(out); for (const r of out) if (!r.wait) { const k = low(r.at + r.name); seen.set(k, [...(seen.get(k) || []), r]); }
  for (const l of seen.values()) if (l.length > 1) for (const r of l) { r.bad ||= "same"; r.notes.unshift([`Same name as ${l.length === 2 ? "another file" : num(l.length - 1) + " other files"}`, "bad"]); }
  return out;
}
/** Two names from pages can be the same, such as a bill that is there twice. The later one gets " (2)", and both lines say so. A name that was typed is left alone. */
function apart(out) {
  const by = new Map(), used = new Set(), twin = (r) => r.check.some((w) => / files have “/.test(w)); for (const r of out) if (!r.wait) { const k = low(r.at + r.name); used.add(k); by.set(k, [...(by.get(k) || []), r]); }
  for (const l of by.values()) if (l.length > 1) { const own = l.filter((r) => r.hand); let c = 2; for (const r of own.length ? l.filter((x) => !x.hand) : l.slice(1)) { let s; do s = `${r.stem} (${c++})`; while (used.has(low(r.at + s + r.end))); r.stem = s; r.name = s + r.end; used.add(low(r.at + r.name)); r.notes.unshift([twin(r) ? `“(${c - 1})” was added` : `${num(l.length)} files would have this name, so “(${c - 1})” was added`, "warn"]); } if (!own.length && !twin(l[0])) l[0].notes.unshift([`${num(l.length)} files would have this name. The others got a number`, "warn"]); }
}
/** Blocks for the first look. Names that a scanner or a camera gave say nothing, so only their kind stays. */
export function guess(docs) {
  const kind = (d) => { const s = split(d.name)[0].replace(/_/g, " "), w = /^\W*(scan|img|image|dsc[fn]?|pxl|photo|picture|doc|untitled|new|file)/i.exec(s); return w && !/\p{L}/u.test(s.replace(/(?<!\p{L})(scan(ned)?|img|image|dsc[fn]?|pxl|photo|picture|doc(ument)?|untitled|new|file|copy|wa)(?!\p{L})/giu, "")) && w[1].toLowerCase(); }, junk = docs.map(kind), n = docs.length;
  if (junk.every(Boolean)) { const word = junk.every((j) => j === "scan") ? "Scan" : junk.every((j) => /^(im|ds|px|ph|pi)/.test(j)) ? "Photo" : junk.every((j) => /^doc/.test(j)) ? "Document" : "File"; return [!docs.some((d) => d.undated) && { type: "date", from: "file" }, { type: "words", text: word }, n > 1 && { type: "num" }].filter(Boolean); }
  return n > 1 ? [{ type: "num" }, { type: "old" }] : [{ type: "date", from: "file" }, { type: "old" }];
}

/* ---------- A line of a PDF as people read it ---------- */
const RTL_LETTER = /(?=[\u0590-\u08ff\ufb1d-\ufdff\ufe70-\ufeff])\p{L}/gu, count = (s, re) => (s.match(re) || []).length;
/** A row of core.js goes from left to right. In Arabic, Hebrew and Urdu it is read from the right, but numbers and Latin words in it are not. */
export function lineText(row) {
  const plain = row.segs.map((s) => s.text.trim()).join(" "); if (count(plain, RTL_LETTER) <= count(plain, /[a-z]/gi)) return plain.replace(/\s+/g, " ").trim();
  const its = row.its, own = its.map((i) => /[\p{N}A-Za-z]/u.test(i.s) && !count(i.s, RTL_LETTER)), ltr = own.map((o, k) => o || (/^[.,:/-]$/.test(its[k].s) && own[k - 1] && own[k + 1])), gap = (a, b) => (b.x - a.x - a.w > Math.min(a.size, b.size) * 0.16 ? " " : ""); let out = "";
  for (let k = its.length - 1; k >= 0; k--) { let j = k; while (ltr[k] && j > 0 && ltr[j - 1]) j--; for (let q = j; q <= k; q++) out += (q > j ? gap(its[q - 1], its[q]) : "") + its[q].s; if (j) out += gap(its[j - 1], its[j]); k = j; }
  return out.replace(/[\ufb1d-\ufdff\ufe70-\ufefc]/g, (c) => c.normalize("NFKC")).replace(/\s+/g, " ").trim();
}

/* ---------- The page ---------- */
const KINDS = { words: "Words", num: "Number", date: "Date", old: "Old name", line: "First line of each PDF", spot: "Words from the page" };
const FRESH = { words: { text: "" }, num: { start: 1, digits: "auto" }, date: { from: "today", form: "iso", day: "" }, old: { how: "all", less: "", find: "", to: "" }, line: {}, spot: { form: "iso", order: "" } };
let nb = 0; const fresh = (b) => ({ ...FRESH[b.type], ...b, id: ++nb });
/** Files of a dropped folder, with the folders they are in. */
async function walk(e, path, res) {
  if (e.isFile) return new Promise((r) => e.file((f) => { res.push([f, path]); r(); }, r));
  for (const rd = e.createReader(); ;) { const l = await new Promise((r) => rd.readEntries(r, () => r([]))); if (!l.length) return; for (const x of l) await walk(x, path + e.name + "/", res); }
}
/** Drag by a grip. at(x, y) gives the item under the pointer. The place is shown with a line, and drop(item, after) moves it at the end, so nothing jumps under the finger. */
function dragBy(grip, me, at, flow, drop) {
  grip.addEventListener("pointerdown", (e) => {
    if (e.button || !e.isPrimary) return; const x0 = e.clientX, y0 = e.clientY, id = e.pointerId; let x = x0, y = y0, on = false, to = null, after = false, over = false;
    const mark = () => { to?.classList.remove("rn-pre", "rn-post"); to = null; }, see = () => { const n = at(x, y); if (n === to && !n) return; mark(); if (!n || n === me) return; const r = n.getBoundingClientRect(), rtl = getComputedStyle(n).direction === "rtl"; after = flow ? (x > r.left + r.width / 2) !== rtl : y > r.top + r.height / 2; (to = n).classList.add(after ? "rn-post" : "rn-pre"); };
    const roll = () => { if (over) return; const d = y < 90 ? -9 : y > innerHeight - 150 ? 9 : 0; if (d) { scrollBy(0, d); see(); } requestAnimationFrame(roll); };
    const move = (q) => { if (q.pointerId !== id) return; x = q.clientX; y = q.clientY; if (!on) { if (Math.hypot(x - x0, y - y0) < 6) return; on = true; me.classList.add("rn-drag"); if (!flow) roll(); } see(); };
    const end = (q) => { if (q.type === "keydown" ? q.key !== "Escape" : q.pointerId !== id) return; over = true; for (const t of ["pointermove", "pointerup", "pointercancel"]) removeEventListener(t, t === "pointermove" ? move : end); removeEventListener("keydown", end, true); me.classList.remove("rn-drag"); const n = to; mark(); if (!on) return; if (q.type === "keydown") q.preventDefault(); addEventListener("click", (c) => { c.stopPropagation(); c.preventDefault(); }, { capture: true, once: true, signal: AbortSignal.timeout(60) }); if (n && q.type === "pointerup") drop(n, after); };
    addEventListener("pointermove", move); addEventListener("pointerup", end); addEventListener("pointercancel", end); addEventListener("keydown", end, true);
  });
}

function mount(root) {
  // d: {file, name, path, date, undated, n: as chosen, hand: a typed name, line: {s} or {no: why there is none}, tr}
  let docs = [], blocks = [], sep = " ", by = "name", short = false, names = [], seq = 0, reading = false, working = false, changed = false, saved = true;

  /* ---------- Undo ---------- */
  const past = []; let lastKey = "", lastAt = 0;
  /** Before each change. Typing in one field is one step. */
  function snap(key) { toast.off?.(); const t = Date.now(), again = key && key === lastKey && t - lastAt < 3000; lastKey = key || ""; lastAt = t; changed = true; saved = false; if (again) return; past.push({ docs: [...docs], hands: docs.map((d) => [d.hand, d.fix, d.ok]), blocks: blocks.map((b) => ({ ...b })), sep, by, short }); if (past.length > 80) past.shift(); }
  function undo() {
    const p = past.pop(); if (!p) return; toast.off?.(); lastKey = ""; p.docs.forEach((d, i) => { [d.hand, d.fix, d.ok] = p.hands[i]; d.open = false; }); ({ docs, blocks, sep, by, short } = p); docs = [...docs]; S.order(); busy(docs.length > 0); between.set(sep, true); drawBlocks(); draw(); pump(); if (undoB.disabled) sortSel.focus();
  }
  const undoToast = (t) => { const at = past.length; toast(t, { label: "Undo", run: () => { if (past.length >= at) undo(); } }); };

  /* ---------- 1. The files ---------- */
  const dz = dropzone({ multi: true, raw: true, accept: "*", label: "Choose files", onfiles: (l) => add(l.map((x) => [x.file, ""])) }), pick = dz.box.querySelector(".btn");
  const dir = el("input.vh", { type: "file", multiple: true, tabindex: "-1", "aria-label": "Choose a folder", onchange: () => { const l = [...dir.files].map((f) => [f, (f.webkitRelativePath || "").replace(/[^/]*$/, "")]); dir.value = ""; if (l.length) add(l, true); } }), added = el("p.small", { hidden: true, role: "status" });
  if ("webkitdirectory" in dir) { dir.webkitdirectory = true; pick.after(button("Choose a folder", () => dir.click(), ".ghost"), dir); dz.box.append(el("p.rn-ask", {}, "For a folder, your browser may ask to “upload” it. Nothing is sent: it is only opened here.")); }
  dz.box.querySelector("p").textContent = "Any kind of file. Or drop files or a folder here.";
  // The browser hands over a dropped folder in its own way, so every drop is taken here first.
  document.addEventListener("drop", async (e) => {
    if (!root.isConnected || !e.dataTransfer?.types.includes("Files")) return; e.preventDefault(); e.stopImmediatePropagation(); dz.box.classList.remove("over");
    const es = [...e.dataTransfer.items].map((i) => i.webkitGetAsEntry?.()).filter(Boolean), loose = [...e.dataTransfer.files], res = []; if (es.length) for (const x of es) await walk(x, "", res); else res.push(...loose.map((f) => [f, ""])); add(res, es.some((x) => x.isDirectory));
  }, true);
  function add(list, folder, passed) {
    if (working) return; const l = folder ? list.filter(([f]) => !/^(\._.*|\.DS_Store|Thumbs\.db|desktop\.ini)$/i.test(f.name)) : list, first = !docs.length, have = new Set(docs.map((d) => d.key)); let twice = 0; const news = [];
    for (const [file, p] of l) { const key = [p, file.name, file.size, file.lastModified].join("|"); if (!passed && have.has(key)) { twice++; continue; } have.add(key); news.push(row({ key, file, name: file.name, path: cleanPath(p).split("/").map((s) => legal(s)).join("/"), date: file.lastModified || Date.now(), undated: !!passed || !file.lastModified, n: seq++, hand: null })); }
    added.textContent = [folder && !l.length && "That folder has no files.", twice && `${many(twice, "file")} already in the list.`].filter(Boolean).join(" "); added.hidden = !added.textContent; if (!news.length) return;
    if (!first) snap(); docs = [...docs, ...news]; if (first && !changed) blocks = guess(docs).map(fresh); if (first) saved = true; if (by !== "own") arrange(); busy(true); drawBlocks(); draw(); pump(); if (first && asked() && !S.on() && S.first()) S.open(S.first(), { fresh: true });
  }
  /** The short page "Name files by content", or a link that asks for it. */
  const asked = () => document.querySelector("#tool")?.dataset.preset === "spot" || location.hash === "#spot";

  /* ---------- 2. The pattern ---------- */
  const line = el("div.rn-blocks", { role: "group", "aria-label": "The pattern, in order" }), quick = el("div.rn-quick", { role: "group", "aria-label": "Start quickly" }), more = el("div.rn-add", { role: "group", "aria-label": "Add a block" });
  const between = choice("Between the blocks", [[" ", "Space"], ["-", "-"], ["_", "_"]], sep, (v) => { snap(); sep = v; draw(); }); for (const [i, t] of [[1, "Hyphen"], [2, "Underscore"]]) between.box.children[i].setAttribute("aria-label", t);
  const startWith = (l, id, field) => { snap(); blocks = l.map(fresh); drawBlocks(); draw(); pump(); const n = line.querySelector(`[data-t=${id}] [data-f=${field}]`); n?.focus(); n?.select?.(); };
  function move(i, to) { if (to < 0 || to >= blocks.length || to === i) return; snap(); const b = blocks[i]; blocks.splice(i, 1); blocks.splice(to, 0, b); drawBlocks(); draw(); say.textContent = `${KINDS[b.type]} is now number ${to + 1} of ${blocks.length}.`; }
  function drawBlocks() {
    const f = document.activeElement, back = line.contains(f) && [f.closest("[data-id]")?.dataset.id, f.dataset.f];
    line.replaceChildren(...blocks.map(blockCard), ...(blocks.length ? [] : [el("p.small", {}, "Add a block to make the new names.")])); if (back) { const n = line.querySelector(`[data-id="${back[0]}"]`), t = n?.querySelector(`[data-f=${back[1]}]`); (t?.disabled ? n.querySelector(".rn-mv:not(:disabled)") : t || n?.querySelector("button"))?.focus(); }
    const n = docs.length, seq2 = n > 1; quick.replaceChildren(...[el("span", {}, "Start quickly"), docs.some(isPdf) && button("Words from the page", () => S.open(S.first(), { fresh: true }), "", { disabled: blocks.filter((b) => b.type === "spot").length > 2 }), button(seq2 ? "Invoice 01, 02, 03" : "Invoice 01", () => startWith([{ type: "words", text: "Invoice" }, { type: "num" }], "words", "text")), button(`${dateText(Date.now())} Invoice${seq2 ? " 01" : ""}`, () => startWith([{ type: "date" }, { type: "words", text: "Invoice" }, ...(seq2 ? [{ type: "num" }] : [])], "words", "text")), button("Change some words", () => startWith([{ type: "old", how: "swap" }], "old", "find"))].filter(Boolean));
    more.replaceChildren(el("span", {}, "Add a block"), ...Object.entries(KINDS).map(([type, t]) => button("+ " + t, () => { if (type === "spot") return S.open(S.first(), { fresh: true }); snap(); const b = fresh({ type }); blocks.push(b); drawBlocks(); draw(); pump(); const c = line.lastElementChild; (c.querySelector("input,select") || c.querySelector("button"))?.focus(); }, ".ghost.small", { disabled: type === "spot" ? !docs.some(isPdf) || blocks.filter((b) => b.type === type).length > 2 : type !== "words" && blocks.some((b) => b.type === type) })));
  }
  function blockCard(b, i) {
    const n = blocks.length, set = (k, v, key) => { snap(key && b.id + k); b = blocks.find((x) => x.id === b.id) || b; b[k] = v; draw(); }, id = (k) => `rn-${b.id}-${k}`, lab = (k, t, c) => el("div.rn-f", {}, el("label", { for: id(k) }, t), c);
    const text = (k, t, at = {}) => lab(k, t, el("input", { id: id(k), "data-f": k, type: "text", value: b[k], dir: "auto", autocomplete: "off", spellcheck: "false", ...at, oninput: (e) => set(k, e.target.value, true) }));
    const list = (k, t, l, again) => lab(k, t, el("select", { id: id(k), "data-f": k, onchange: (e) => { set(k, e.target.value); if (again) drawBlocks(); } }, l.map(([v, s]) => el("option", { value: v, selected: v === b[k] }, s))));
    const now = Date.now(), body = { words: () => [text("text", "Your words")], old: () => [list("how", "Use", [["all", "The whole name"], ["less", "Without some words"], ["swap", "Change some words"]], true), b.how === "less" && text("less", "Leave out", { placeholder: "scan, copy" }), b.how === "swap" && text("find", "Find"), b.how === "swap" && text("to", "Put in its place")],
      num: () => [lab("start", "Start at", el("input", { id: id("start"), "data-f": "start", type: "number", inputmode: "numeric", min: "0", max: "99999999", step: "1", value: String(b.start), oninput: (e) => { const v = Math.floor(+e.target.value); if (e.target.value !== "" && v >= 0 && v < 1e8) set("start", v, true); }, onchange: (e) => { e.target.value = b.start; } })), list("digits", "Written as", [["auto", "As needed"], ["1", "1"], ["2", "01"], ["3", "001"], ["4", "0001"]])],
      date: () => [list("from", "Which", [["today", "Today"], ["file", "Date of the file"], ["pick", "Choose"]], true), b.from === "pick" && lab("day", "Day", el("input", { id: id("day"), "data-f": "day", type: "date", value: b.day, onchange: (e) => set("day", e.target.value) })), list("form", "Written as", Object.keys(FORMS).map((k) => [k, dateText(now, k)])), b.from === "file" && el("p.small", {}, "The day it was last changed.")],
      line: () => [el("p.small", {}, "The first line of words on page 1. Check the names, the line may not be the title.")],
      spot: () => [el("p.small.spt-ab", {}, S.about(b)), b.kind === "date" && list("form", "Written as", [...["iso", "words", "month", "year"].map((k) => [k, dateText(now, k)]), ["raw", "As on the page"]]), button("Choose other words", () => { const d = docs.find((x) => x.fix?.[b.id]) || S.first(); if (d) S.open(d, { b, fresh: true, page: b.page }); }, ".ghost.small", { "data-f": "again" })] }[b.type]();
    const mv = (t, to, dis) => el("button.ib.rn-mv", { type: "button", "data-f": to < i ? "pre" : "post", "aria-label": `Move ${KINDS[b.type]} ${t}`, disabled: dis, onclick: () => move(i, to) }, el("i." + (to < i ? "rn-l" : "rn-r"), { "aria-hidden": "true" }));
    const head = el("b", {}, KINDS[b.type]), c = el("div.rn-b", { "data-id": String(b.id), "data-t": b.type, role: "group", "aria-label": KINDS[b.type] }, el("div.rn-bh", {}, head, mv("earlier", i - 1, !i), mv("later", i + 1, i === n - 1), el("button.ib", { type: "button", "data-f": "x", "aria-label": `Take out ${KINDS[b.type]}`, onclick: () => { snap(); blocks.splice(i, 1); drawBlocks(); draw(); (line.children[Math.min(i, blocks.length - 1)]?.querySelector("[data-f=x]") || more.querySelector("button")).focus(); } }, "×")), el("div.rn-bf", {}, body.filter(Boolean)));
    dragBy(head, c, (x, y) => document.elementFromPoint(x, y)?.closest(".rn-b"), true, (to, after) => { let k = [...line.children].indexOf(to) + (after ? 1 : 0); if (k > i) k--; move(i, k); }); return c;
  }

  /* ---------- The first line of each PDF ---------- */
  async function firstLine(d) {
    if (!/\.pdf$/i.test(d.name) && d.file.type !== "application/pdf") return { no: "Not a PDF" }; let task, t;
    try {
      task = await openBlob(d.file); const pg = await until((await until(task.promise)).getPage(1)), r = rows((await until(items(pg))).items).map(lineText).find((s) => (s.match(/[\p{L}\p{N}]/gu) || []).length > 1);
      if (!r) return { no: "No text found" }; if (r.length <= 70) return { s: r }; t = graphemes(r).slice(0, 70).join(""); return { s: t.replace(/\s+\S*$/, "") || t };
    } catch (e) { if (e?.name === "Stopped") throw e; return { no: e?.name === "PasswordException" ? "This PDF is locked" : "This PDF could not be read" }; } finally { task?.destroy().catch(() => {}); }
  }
  async function pump() {
    if (reading || S.reading) return; const left = () => docs.find((d) => !d.line); if (!blocks.some((b) => b.type === "line") || !left()) return S.pump(); reading = true; draw();
    try { for (let d; (d = left()) && blocks.some((b) => b.type === "line");) { m.set(docs.filter((x) => x.line).length / docs.length, `Reading file ${num(docs.filter((x) => x.line).length + 1)} of ${num(docs.length)}`); await tick(); let t; const r = await Promise.race([until(firstLine(d)), new Promise((ok) => (t = setTimeout(ok, 30000, { no: "This PDF took too long to read" })))]).finally(() => clearTimeout(t)); d.line = r; if (performance.now() - drawn > 250) draw(); } m.done(); reading = false; S.pump(); } catch (e) {
      reading = false; const rest = docs.filter((d) => !d.line); for (const d of rest) d.line = { no: "Not read yet" }; m.fail(e, false, { acts: [button("Read the rest", () => { for (const d of rest) d.line = null; pump(); })] });
    } draw();
  }

  /* ---------- 3. The names ---------- */
  function row(d) {
    const [s, end] = split(d.name); d.nm = el("bdi"); d.go = el("button.rn-new", { type: "button", onclick: () => type(d) }, d.nm, el("bdi.rn-end", { dir: "ltr" }, end)); d.tags = el("div.rn-tags"); d.side = el("div.rn-side", { hidden: true });
    d.grip = el("button.rn-grip", { type: "button", "aria-expanded": "false", onclick: () => { d.open = !d.open; side(d); }, onkeydown: (e) => { const i = docs.indexOf(d), to = { ArrowUp: i - 1, ArrowDown: i + 1, Home: 0, End: docs.length - 1 }[e.key]; if (to === undefined || e.altKey || e.ctrlKey || e.metaKey) return; e.preventDefault(); place(d, to, "k" + d.n); } }, el("i", { "aria-hidden": "true" }));
    d.cell = el("td.rn-n", {}, d.go, d.tags, d.side); d.tr = el("tr", {}, el("td.rn-g", {}, d.grip), el("td.rn-o", {}, el("bdi", {}, s), el("bdi.rn-end", { dir: "ltr" }, end), d.path && el("span.rn-path", {}, el("bdi", {}, d.path))), d.cell);
    dragBy(d.grip, d.tr, (x, y) => { const n = document.elementFromPoint(x, y)?.closest(".rn-list tbody tr:not(.spt-hd)"); return n || null; }, false, (to, after) => { const i = docs.indexOf(d); let k = docs.findIndex((x) => x.tr === to) + (after ? 1 : 0); if (k > i) k--; place(d, k); }); return d;
  }
  function side(d) { d.grip.setAttribute("aria-expanded", String(!!d.open)); d.side.hidden = !d.open; if (d.open) d.side.replaceChildren(button("Move up", () => place(d, docs.indexOf(d) - 1, "k" + d.n)), button("Move down", () => place(d, docs.indexOf(d) + 1, "k" + d.n)), button("Take off the list", () => drop(d))); }
  function place(d, to, key) {
    const i = docs.indexOf(d); if (to < 0 || to >= docs.length || to === i) return; snap(key); docs.splice(i, 1); docs.splice(to, 0, d); by = "own"; draw(); say.textContent = `${d.name} is now ${num(to + 1)} of ${num(docs.length)}.`; const r = d.tr.getBoundingClientRect(); if (r.top < 60 || r.bottom > innerHeight - 160) d.tr.scrollIntoView({ block: "center" });
  }
  function drop(d) { const i = docs.indexOf(d); snap(); docs = docs.filter((x) => x !== d); d.open = false; side(d); if (!docs.length) busy(false); draw(); (docs[Math.min(i, docs.length - 1)]?.grip || pick).focus(); undoToast(`${d.name} is off the list.`); }
  const arrange = () => { docs.sort({ name: (a, b) => byName(a.name, b.name) || byName(a.path, b.path) || a.n - b.n, date: (a, b) => a.date - b.date || byName(a.name, b.name), chosen: (a, b) => a.n - b.n }[by]); };
  /** One name by hand. Enter keeps it, Escape does not. */
  function type(d) {
    if (working || d.field) return; const r = names[docs.indexOf(d)], i = (d.field = el("input", { type: "text", value: r.stem, dir: "auto", autocomplete: "off", spellcheck: "false", "aria-label": `New name for ${d.name}` + (r.end ? `. The ending ${r.end} stays` : "") })); let over = false;
    const end = (keep, stay) => { if (over) return; over = true; let v = i.value.trim(); if (r.end && low(v).endsWith(low(r.end))) v = v.slice(0, -r.end.length); d.field = null; box.replaceWith(d.go); if (keep && v !== r.stem) { snap(); d.hand = v || null; } draw(); if (stay) d.go.focus(); }, box = el("div.rn-type", {}, i, r.end && el("bdi.rn-end", { dir: "ltr" }, r.end));
    i.addEventListener("keydown", (e) => { if (e.isComposing) return; if (e.key === "Enter" || e.key === "Escape") { e.preventDefault(); e.stopPropagation(); end(e.key === "Enter", true); } }); i.addEventListener("blur", () => end(true)); d.go.replaceWith(box); i.focus(); i.select();
  }
  function fill(d, r) {
    const t = r.stem || (r.wait ? "…" : ""); if (d.nm.textContent !== t) d.nm.replaceChildren(...t.split(/(\s+)/).filter(Boolean).map((w) => (w.length < 19 && /\p{N}/u.test(w) && /\P{L}/u.test(w) ? el("span.spt-nb", {}, w) : w))); const key = JSON.stringify([r.notes, d.hand != null]); d.tr.classList.toggle("rn-bad", !!r.bad); if (d.was !== key) { d.was = key; d.tags.replaceChildren(...r.notes.map(([t, c]) => el("span" + (c ? "." + c : ""), {}, t)), ...(d.hand != null ? [el("button.lnk", { type: "button", "aria-label": `Use the pattern again for ${d.name}`, onclick: () => { snap(); d.hand = null; draw(); d.go.focus(); } }, "Use the pattern")] : [])); }
    d.go.setAttribute("aria-label", `${r.name || "Reading"}. Tap to type this name yourself`); d.grip.setAttribute("aria-label", `Place of ${d.name}. Arrow keys move it, press for more`);
  }
  let drawn = 0;
  function draw() {
    drawn = performance.now(); S.settle(); names = namesOf(docs, { blocks, sep, short }); const n = docs.length; docs.forEach((d, i) => { fill(d, names[i]); if (S.on() || d.spt) S.row(d, names[i]); }); const first = S.on() ? docs.filter((d) => d.front) : [], some = sort(first), rest = first.filter((d) => !d.grp), same1 = first.filter((d) => d.grp), f = document.activeElement, lay = (box, l) => { if (box.children.length === l.length && l.every((d, i) => box.children[i] === d.tr)) return; box.replaceChildren(...l.map((d) => d.tr)); if (box.contains(f)) f.focus({ preventScroll: true }); };
    lay(proof, some); lay(doubt, rest); lay(group, same1); lay(body, first.length ? docs.filter((d) => !d.front && !d.smp) : docs); const open = todo(), left = open.length, far = open.filter((d) => d.grp).length; proof.hidden = head0.hidden = !some.length; head1.hidden = !first.length; doubt.hidden = !rest.length; group.hidden = headG.hidden = !same1.length; footG.hidden = !far || S.reading; allOk.textContent = far === 1 ? "This one is right" : `All ${num(far)} of these are right`; head2.hidden = !first.length || first.length + some.length === n;
    if (some.length) head0.rows[0].cells[0].textContent = `${many(docs.filter((d, i) => !d.front && !names[i].wait && S.good(d)).length, "name")} found, for example`; headG.rows[0].cells[0].textContent = far ? `${num(far)} found at another place on the page` : "Found at another place on the page"; head1.rows[0].cells[0].textContent = left ? `${num(left)} of ${num(n)} to check` : "All of these are checked"; head2.rows[0].cells[0].textContent = "The others"; still.hidden = !left; stillT.textContent = `${many(left, "name")} still to check.`; grid.classList.toggle("spt-two", !S.aside.hidden); if (lead && !S.reading) setTimeout(toList, 60);
    const of = (k) => names.filter((r) => r.bad === k).length, same = of("same"), long = of("long"), diff = names.filter((r, i) => r.name !== docs[i].name.normalize("NFC")).length, wait = names.some((r) => r.wait);
    S.after(); sideRow.hidden = !S.side.children.length; if (!S.aside.hidden || S.on()) { grid.style.setProperty("--spt-top", `${getComputedStyle(line).position === "sticky" ? line.offsetHeight : 0}px`); grid.style.setProperty("--spt-run", `${save.closest(".run").offsetHeight}px`); } step.hidden = !n; sortSel.value = by; own.hidden = own.disabled = by !== "own"; eg.hidden = !n; egName.textContent = names[0]?.name || ""; undoB.disabled = !past.length || working; sum.textContent = `${many(n, "file")}. ${diff === n ? (n === 1 ? "It gets a new name." : "All get a new name.") : diff ? `${num(diff)} ${diff === 1 ? "gets" : "get"} a new name.` : "No name changes yet."}`;
    const t = same ? `${num(same)} files would have the same name.` : long ? `${many(long, "name")} ${long === 1 ? "is" : "are"} too long.` : !wait && S.on() && S.unclear() ? `Say first what ${S.unclear()} means.` : ""; if (warn.textContent !== t) warn.textContent = t; trouble.hidden = !t; addNum.hidden = !same; cut.hidden = !!same || !long;
    save.textContent = room ? `Rename ${many(n, "file")}` : n ? `Save ${many(n, "file")} as a ZIP` : "Save as a ZIP"; save.disabled = into.disabled = !n || !!t || wait || working || S.reading || !diff; if (!saved) foot.textContent = S.on() ? `Check the names before you save. Reading can go wrong. ${room ? "Only the names change." : "Your old files stay as they are."}` : COPIES; S.asks.inert = S.aside.inert = working; line.inert = quick.inert = more.inert = between.box.inert = table.inert = tools.inert = working;
  }
  const unsure = (d) => { const r = names[docs.indexOf(d)]; return !!r?.check.length && !r.wait && d.ok !== r.base; };
  let lead = false; for (const t of ["wheel", "pointerdown", "keydown"]) addEventListener(t, () => (lead = false), { passive: true, capture: true });
  /** After the choice the new names come into view, and once more when all are read, but not after the person has moved on. */
  const toList = () => { if (!lead) return; (S.asks.children.length ? S.asks : S.aside.hidden ? table : grid).scrollIntoView({ block: "start" }); if (!S.reading) lead = false; };
  /** The names to check, in the order of the list. */
  const spot = (d) => (d.grp ? 1e7 : 0) + docs.indexOf(d), todo = () => { const l = S.on() ? docs.filter((d, i) => { const r = names[i]; return !!r?.check.length && !r.wait && d.ok !== r.base; }) : []; return [...l.filter((d) => !d.grp), ...l.filter((d) => d.grp)]; };
  const next = (d) => { const l = todo().filter((x) => x !== d && !Object.values(x.got || {}).some((g) => g?.ask)), k = d ? spot(d) : -1; return l.find((x) => spot(x) > k) || l[0] || null; };
  const okay = (l) => { snap(); for (const d of l) d.ok = names[docs.indexOf(d)].base; S.moved(); draw(); };
  /** Puts doubtful names with the same harmless reason together, and gives two good names that show how the others came out. */
  function sort(first) {
    const g = first.filter((d) => S.far(d)); for (const d of first) d.grp = g.length > 1 && g.includes(d); if (!first.length) return [];
    if (S.wants) { const l = docs.filter((d, i) => !d.front && !names[i].wait && !names[i].check.length && S.good(d) && !d.fix).slice(0, 2); if (l.length > 1 || !S.reading) { S.wants = false; for (const d of docs) d.smp = l.includes(d); } } return docs.filter((d) => d.smp && !d.front);
  }
  /** What is said after saving about names nobody looked at. */
  const unlooked = () => { const l = todo(), k = l.filter((d) => names[docs.indexOf(d)].name === d.name.normalize("NFC")).length; return l.length ? ` ${many(l.length, "name")} ${l.length === 1 ? "was" : "were"} not checked${k ? (k === l.length ? `, and ${k === 1 ? "it is" : "they are"} still the old ${k === 1 ? "one" : "ones"}` : `, and ${num(k)} of them ${k === 1 ? "is" : "are"} still the old ${k === 1 ? "one" : "ones"}`) : ""}.` : ""; };
  /** A new block with words from the page, a changed one, or the right words for one file. */
  function put(b, d, got, all) {
    const { old, ...rest } = b || {}, plain = JSON.stringify(blocks.map(({ id, ...x }) => x)) === JSON.stringify(guess(docs).map(({ id, ...x }) => ({ ...FRESH[x.type], ...x }))), gone = !old && b && plain; snap(); let id = old || got.id;
    if (old) { blocks = blocks.map((x) => (x.id === old ? { ...x, ...rest } : x)); if (all) for (const x of docs) if (x.fix) x.fix = { ...x.fix, [old]: undefined }; } else if (b) { const n = fresh(rest); id = n.id; if (gone) blocks = [n]; else blocks.push(n); }
    d.fix = { ...d.fix, [id]: got }; if (!all) { d.hand = null; } S.order(); drawBlocks(); draw(); pump(); say.textContent = all ? "The names are being made." : `New name: ${names[docs.indexOf(d)].name}`; if (gone) say.textContent += " The name is now made of these words alone."; if (all) { lead = true; setTimeout(toList, 60); }
  }
  /** Files with the same name: a Number block for all, or when there is one already, a number behind the typed name. */
  function addNumber() {
    snap(); if (!blocks.some((b) => b.type === "num") && docs.some((d, i) => names[i].bad === "same" && d.hand == null)) blocks.push(fresh({ type: "num" })); drawBlocks(); names = namesOf(docs, { blocks, sep, short }); const used = new Set(names.map((r, i) => low(docs[i].path + "/" + r.name))), had = new Set();
    docs.forEach((d, i) => { const r = names[i], k = low(d.path + "/" + r.name); if (r.bad !== "same") return; if (!had.has(k)) return had.add(k); let c = 2; while (used.has(low(`${d.path}/${r.stem}${sep}${c}${r.end}`))) c++; d.hand = `${r.stem}${sep}${c}`; used.add(low(`${d.path}/${d.hand}${r.end}`)); }); draw(); (save.disabled ? undoB : save).focus(); undoToast("A number was added.");
  }

  /* ---------- Saving ---------- */
  const COPIES = room ? "Only the names change. What is in the files stays the same." : "Your old files stay as they are. These are copies.";
  const gone = (e, d) => (/NotReadable|NotFound/.test(e?.name) ? new UserError(`“${d?.name || "A file"}” could not be read. If it was moved or changed, take it off the list and add it again.`) : e);
  async function job(fn) { working = true; draw(); m.set(0.02, "Saving…"); try { const t = await fn(); m.done(); if (t) { saved = true; foot.textContent = t; } } catch (e) { m.fail(e, false, { say: e.said || "Stopped. Nothing was saved. Your names are still here." }); } working = false; draw(); if (document.activeElement === document.body) save.focus(); }
  const save = button("Save as a ZIP", () => {
    if (save.disabled) return; const l = docs.map((d, i) => [d, names[i]]); if (room) { changed = false; return room.done(l.sort((a, b) => a[0].n - b[0].n).map(([d, r]) => ({ name: r.name, blob: d.file, at: d.n })), "Renamed"); }
    return job(async () => {
      const c = new AbortController(), back = onStop(() => c.abort()); for (const [d] of l) try { await d.file.slice(0, 1).arrayBuffer(); } catch (e) { throw gone(e, d); }
      let z; try { z = await packZip(l.map(([d, r]) => ({ path: (d.path ? d.path + "/" : "") + r.name, blob: d.file, date: new Date(d.date) })), { signal: c.signal, progress: (p, at) => m.set(p, at ? `Packing ${at}` : "Packing") }); } catch (e) { throw gone(e, l.find(([, r]) => e.path?.endsWith(r.name))?.[0]); } finally { back(); }
      const f = `renamed-files-${dateText(Date.now())}.zip`; download(z, f); return `Saved: ${f}, ${many(l.length, "file")}.${unlooked()} Your old files stay as they are.`;
    });
  }, "");
  /** Into a folder of the computer. Nothing there is ever written over. */
  const into = button("Save into a folder", async () => {
    const l = docs.map((d, i) => ({ path: d.path, name: names[i].name, blob: d.file })), all = l.length; let to; try { to = await window.showDirectoryPicker({ id: "renamed", mode: "readwrite" }); } catch (e) { if (e?.name !== "AbortError") m.fail(new UserError("This browser cannot save into that folder. Choose another one, or save a ZIP."), false); return; }
    try { const hit = await taken(to, l); if (hit && !(to = await askNew(to, hit, `Renamed ${dateText(Date.now())}`))) return; } catch (e) { console.warn(e); return m.fail(new UserError(`The browser may not write into “${to.name}”. ${many(0, "file")} saved.`), false); }
    job(async () => {
      const c = new AbortController(), back = onStop(() => c.abort()); let r; try { r = await writeAll(to, l, { signal: c.signal, step: (i) => m.set(i / all, `Saving file ${num(i + 1)} of ${num(all)}`) }); } finally { back(); }
      const n = r.done.length, left = r.left.map((x) => x.name), of = `${many(n, "file")} of ${num(all)} ${n === 1 ? "is" : "are"} saved`; if (r.end === "stopped" || m.stopping) throw Object.assign(new Error(), { name: "Stopped", said: `Stopped. ${of} in “${to.name}”.` });
      if (r.end === "full") throw new UserError(`The disk is full. ${of}.`); if (r.end === "denied") throw new UserError(`The browser may not write into “${to.name}”. ${many(n, "file")} saved.`);
      if (left.length) throw new UserError(`${many(n, "file")} saved in “${to.name}”. ${left.length === 1 ? "1 was" : `${num(left.length)} were`} not: ${left.slice(0, 3).join(", ")}${left.length > 3 ? " and more" : ""}. Save a ZIP to get ${left.length === 1 ? "it" : "them"}.`); return `Saved: ${many(n, "file")} in “${to.name}”.${unlooked()} Your old files stay as they are.`;
    });
  }, ".ghost"); into.hidden = !canFolder();

  const S = spots({ docs: () => docs, blocks: () => blocks, snap, draw: () => draw(), put, get meter() { return m; }, tell: (t) => { say.textContent = t; }, next, left: () => todo().length, unsure: (d) => unsure(d), okay, focus: (at) => { const d = at && docs.includes(at) ? at : next(null); if (at && d === at) d.tr.scrollIntoView({ block: "center" }); (d?.spt?.acts.querySelector("button") || line.querySelector("[data-t=spot] button[data-f=again]") || pick).focus({ preventScroll: true }); }, text: ({ y, m, d }, form) => FORMS[form](y, m, d), working: () => working, nameOf: (d) => names[docs.indexOf(d)] });
  const m = meter({ stop: "Stopping after this file." }), say = el("span.vh", { role: "status" }), sum = el("p.rn-sum"), warn = el("b", { role: "status" }), addNum = button("Add a number", addNumber), cut = button("Shorten them", () => { snap(); short = true; draw(); (save.disabled ? undoB : save).focus(); undoToast("Long names are shortened. The numbers stay."); });
  const trouble = el("div.rn-warn", { hidden: true }, warn, addNum, cut, button("Show me", () => { const d = docs[names.findIndex((r) => r.bad)]; if (!d) { S.asks.scrollIntoView({ block: "center" }); S.asks.querySelector("[role=group] button")?.focus({ preventScroll: true }); return; } d.tr.scrollIntoView({ block: "center" }); d.go.focus({ preventScroll: true }); })), foot = el("p.rn-foot", { role: "status" }, COPIES), egName = el("bdi"), eg = el("p.rn-eg", { "aria-hidden": "true" }, "First: ", egName);
  const own = el("option", { value: "own", hidden: true }, "Moved by you"), sortSel = el("select", { id: "rn-sort", onchange: () => { snap(); by = sortSel.value; arrange(); draw(); } }, el("option", { value: "name" }, "Name"), el("option", { value: "date" }, "Date"), el("option", { value: "chosen" }, "As chosen"), own), undoB = button("Undo", undo);
  const heading = () => el("tbody", { hidden: true }, el("tr.spt-hd", {}, el("th", { colspan: "3", scope: "rowgroup" }))), head1 = heading(), doubt = el("tbody", { hidden: true }), head2 = heading(), head0 = heading(), proof = el("tbody", { hidden: true }), headG = heading(), group = el("tbody", { hidden: true }), row1 = (n) => el("tbody", { hidden: true }, el("tr.spt-hd", {}, el("td", { colspan: "3" }, n))), sideRow = row1(S.side), allOk = button("", (e) => { const l = todo().filter((d) => d.grp), d = l.find((x) => !x.met); if (S.early() || e.detail > 1 || !l.length) return; if (d) { d.tr.scrollIntoView({ block: "center" }); S.moved(); say.textContent = "Look at these first."; return; } okay(l); undoToast(`${many(l.length, "name")} checked.`); (allOk.closest("[hidden]") ? undoB : allOk).focus({ preventScroll: true }); }), footG = row1(allOk), stillT = el("b"), still = el("div.rn-warn.spt-still", { hidden: true }, stillT, button("Show me", () => { const d = next(null) || todo()[0]; if (!d) return; d.tr.scrollIntoView({ block: "center" }); (d.spt.acts.querySelector("button") || d.go).focus({ preventScroll: true }); }));
  const body = el("tbody"), table = el("table.rn-list", { "aria-label": "Old and new names" }, el("thead", {}, el("tr", {}, el("td"), el("th", { scope: "col" }, "Old name"), el("th", { scope: "col" }, "New name, tap to type"))), head0, proof, head1, sideRow, doubt, headG, group, footG, head2, body), tools = el("div.rn-tools", {}, sum, el("div.rn-sort", {}, el("label", { for: "rn-sort" }, "Sort by"), sortSel), undoB, button("Clear the list", () => { const n = docs.length; snap(); docs = []; busy(false); draw(); pick.focus(); undoToast(`${many(n, "file")} off the list.`); }));
  const grid = el("div.spt-grid", {}, S.aside, el("div", {}, tools, table)), step = el("section.step", { hidden: true }, el("h2", {}, "2. The new names"), quick, line, more, el("div.rn-sep", {}, el("span", { "aria-hidden": "true" }, "Between the blocks"), between.box), S.asks, grid);
  root.append(el("div.plate.work.rn", {}, el("section.step", {}, el("h2", {}, "1. Your files"), dz.box, added), step, el("section.step.run", {}, trouble, still, eg, el("p.acts", {}, save, into), foot, m.box, say)));
  document.addEventListener("keydown", (e) => { if (!root.isConnected || !(e.ctrlKey || e.metaKey) || e.shiftKey || e.key.toLowerCase() !== "z" || e.target.closest?.("input,textarea,dialog") || working || !past.length) return; e.preventDefault(); undo(); });
  addEventListener("beforeunload", (e) => { if (docs.length && !saved && (room ? changed : docs.some((d) => d.hand != null || d.fix))) e.preventDefault(); });
  drawBlocks(); draw(); return { take: (fs) => add([...fs].map((f) => [f, ""]), false, true) };
}
export default { "rename-files": { mount } };
