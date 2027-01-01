// "Only if": the condition on a step of a workflow. A step has none, or one of these: {if: "larger" | "smaller", n, unit: "MB" | "KB"}, {if: "more" | "fewer", n}, {if: "scan"}, {if: "text"}, {if: "name", words}.
// It is held against the file as it is when it reaches the step. Here is what is asked and what is said; pile.js measures the file. Checked by _src/test-only.mjs.
import { plural, size } from "./core.js";
const UNIT = { KB: 1024, MB: 1048576 }, KINDS = ["larger", "smaller", "more", "fewer", "scan", "text", "name"]; // the same KB and MB as size() shows
const SIZE = /^(larger|smaller)$/, PAGES = /^(more|fewer)$/;

/** The fields under the options of a step. Their names start with "only", so that they never meet those of a tool. */
export const ASKS = [
  { id: "only", label: "Run this step", type: "select", wide: true, options: [["", "Always"], ["larger", "Only if the file is larger than"], ["smaller", "Only if the file is smaller than"], ["more", "Only if it has more pages than"], ["fewer", "Only if it has fewer pages than"], ["scan", "Only if it is a scan: no text to select"], ["text", "Only if its text can be selected"], ["name", "Only if the name contains"]] },
  { id: "only_n", label: "Size", type: "text", keys: "decimal", wide: false, def: 2, show: (o) => SIZE.test(o.only) },
  { id: "only_unit", label: "Unit", type: "select", options: [["MB", "MB"], ["KB", "KB"]], show: (o) => SIZE.test(o.only) },
  { id: "only_pages", label: "Number of pages", type: "number", def: 10, min: 1, max: 100000, step: 1, show: (o) => PAGES.test(o.only) },
  { id: "only_words", label: "Words in the name", type: "text", hint: "Put a comma between them: one of them is enough", placeholder: "invoice, bill", show: (o) => o.only === "name" },
];
export const HINT = {
  size: "Measured when the file reaches this step. Pictures and Word files are measured as the PDF they became. 1 MB is 1024 KB here, as in all sizes on this page. Many forms count a little less: for a limit of 1 MB, type 0.95.", scan: "One page is enough: a page that is a picture, with no text or only a little, such as a page number.", text: "On every page that is not empty. A picture that fills the page, with only a little text on it, does not count as text.", name: "The name as it is at this step. Large and small letters are the same.",
};
export const hint = (o) => (!o ? "" : SIZE.test(o.if) ? HINT.size : HINT[o.if] || "") + (o ? " A file that does not fit skips this step and goes on as it is." : "");
/** What was typed as a size -> a number, or null. As text, since a number field of this page drops a comma: 1,5 would become 15. A comma before three digits may be of either kind, so it is not guessed. */
const typed = (v) => { const s = String(v ?? "").trim(), n = /^(\d+[.,]?|\d*[.,]\d+)$/.test(s) && !/^0*[1-9]\d*,\d{3}$/.test(s) ? +s.replace(",", ".") : 0; return n >= 0.01 && n <= 100000 ? n : null; };
/** The fields -> the condition, null for always. */
export const read = (v) => (!KINDS.includes(v.only) ? null : SIZE.test(v.only) ? { if: v.only, n: typed(v.only_n), unit: v.only_unit } : PAGES.test(v.only) ? { if: v.only, n: Number.isInteger(v.only_pages) ? v.only_pages : null } : v.only === "name" ? { if: "name", words: v.only_words.slice(0, 5000) } : { if: v.only });
/** The condition -> what the fields hold. */
export const values = (o) => (!o ? {} : { only: o.if, ...(SIZE.test(o.if) && { only_n: o.n ?? "", only_unit: o.unit }), ...(PAGES.test(o.if) && { only_pages: o.n ?? "" }), ...(o.if === "name" && { only_words: o.words }) });
/** A condition that was kept or came in a file, made clean. Null when it is not one of ours: then nobody may take it for "always". What still has to be filled in stays open. */
export function tidy(o) {
  if (!o || typeof o !== "object" || Array.isArray(o) || !Object.hasOwn(o, "if") || !KINDS.includes(o.if)) return null; const s = SIZE.test(o.if), n = o.n ?? null;
  if (s || PAGES.test(o.if)) { if (n !== null && !(typeof n === "number" && n >= (s ? 0.01 : 1) && n <= 100000)) return null; if (s) return Object.hasOwn(UNIT, o.unit) ? { if: o.if, n, unit: o.unit } : null; return n === null || Number.isInteger(n) ? { if: o.if, n } : null; }
  if (o.if !== "name") return { if: o.if }; return o.words === undefined || (typeof o.words === "string" && o.words.length <= 5000) ? { if: "name", words: o.words ?? "" } : null;
}
const flat = (s) => s.normalize("NFKC").toLowerCase().replace(/\s+/g, " ").trim(), words = (s) => [...new Set(String(s ?? "").split(/[,;،؛、，；]/).map((x) => x.replace(/\s+/g, " ").trim()).filter(Boolean))];
const any = (l) => l.map((w) => `“\u2068${w}\u2069”`).join(" or "); // the words may run the other way
/** What is still missing, as needs() of steps.js gives it, or null. */
export function lacks(o, name) {
  if (SIZE.test(o?.if) && !(o.n > 0)) return { ids: ["only_n", "only_unit"], ask: "Asks for a size", say: `Type a size such as 2 or 1.5 for “Only if” in ${name}` };
  if (PAGES.test(o?.if) && !(o.n > 0 && Number.isInteger(o.n))) return { ids: ["only_pages"], ask: "Asks for a number of pages", say: `Type a whole number of pages for “Only if” in ${name}` };
  if (o?.if === "name" && !words(o.words).length) return { ids: ["only_words"], ask: "Asks for words in the name", say: `Type the words for “Only if the name contains” in ${name}` };
  return null;
}
/** "only if larger than 2 MB" */
export function phrase(o) {
  if (!o) return ""; const n = o.n ?? "…"; if (SIZE.test(o.if)) return `only if ${o.if} than ${n} ${o.unit}`; if (PAGES.test(o.if)) return `only if it has ${o.if} than ${typeof n === "number" ? plural(n, "page") : n + " pages"}`;
  if (o.if === "name") { const l = words(o.words); return `only if the name contains ${l.length ? any(l) : "words that you type"}`; } return o.if === "scan" ? "only if it is a scan" : "only if its text can be selected";
}
/** The name of a step with its condition behind it. */
export const withOnly = (name, o) => (o ? `${name} (${phrase(o)})` : name);
/** The size as the page shows it. That is rounded, so at the limit it could read "2.00 MB, not larger than 2 MB", or even stand on the wrong side of it: then it is said in words. */
const exact = (b, o) => { const s = size(b), [n, u] = s.split(" "), lim = o.n * UNIT[o.unit], r = n * (UNIT[u] || 1), up = o.if === "larger"; return (up ? r < lim : r > lim) ? s : `${b === lim ? "exactly" : up ? "just under" : "just over"} ${o.n} ${o.unit}`; };
/** Whether the file meets it: "" when it does, or why not. x: {size, pages, name, look: as from pages() below} */
export function unmet(o, x) {
  if (!o) return "";
  if (SIZE.test(o.if)) { const lim = o.n * UNIT[o.unit]; return (o.if === "larger" ? x.size > lim : x.size < lim) ? "" : `${exact(x.size, o)}, not ${o.if} than ${o.n} ${o.unit}`; }
  if (PAGES.test(o.if)) return (o.if === "more" ? x.pages > o.n : x.pages < o.n) ? "" : `${plural(x.pages, "page")}, not ${o.if} than ${plural(o.n, "page")}`;
  if (o.if === "name") { const n = flat(x.name), l = words(o.words); return l.some((w) => n.includes(flat(w))) ? "" : `the name does not contain ${any(l)}`; }
  const { scan, text } = x.look; if (o.if === "scan") return scan ? "" : text ? "it is not a scan, its text can be selected" : "no text and no scanned page was found in it";
  return scan ? `page ${scan} is a picture with little or no text to select` : text ? "" : "no text was found in it";
}
/** What one page is: "scan", "text", or "" for one with nothing to read. strs: its pieces of text, cover: how much of it pictures fill, 0 to 1, shapes: how many drawn shapes, ghost: letters of an invisible layer, as reading a scan leaves them.
    A line that is printed again and again, such as a watermark, counts once. */
export const count = (strs) => [...new Set(strs.map((s) => s.trim()))].join("").replace(/\s/g, "").length;
export const LOTS = 120;
export function pageIs(n, { cover = 0, shapes = 0, ghost = 0 } = {}) {
  if (n >= LOTS) return "text"; if (cover > 0.55) return ghost > 3 ? "text" : "scan"; return n > 3 ? "text" : cover > 0.2 || shapes > 30 ? "scan" : n ? "text" : "";
}
/** Goes through the pages until the answer is sure: one scanned page settles it. page(i) -> "scan", "text" or "". */
export async function pages(n, page) { let text = 0; for (let i = 1; i <= n; i++) { const k = await page(i); if (k === "scan") return { scan: i, text }; if (k) text++; } return { scan: 0, text }; }
/** The words for the list. skips: [{name, why, as: the name at that step, where the list shows another}], of: how many files stood before the step. */
export function skipped(step, skips, of) {
  if (of === 1) return `${step} skipped: ${skips[0].why}${skips[0].as ? `. At this step it is “\u2068${skips[0].as}\u2069”` : ""}`; const l = skips.slice(0, 3).map((s) => `${s.name} (${s.why})`), more = skips.length - l.length; return `${step} skipped for ${skips.length} of ${of} files: ${l.join(", ")}${more ? ` and ${more} more` : ""}`;
}

/* ---------- As it is kept ---------- */
// A step with a condition is kept as [tool + "?", {choices}, condition]. An older copy of the site knows no such tool: it says that a step is not here any more and does not start by itself, where it would else run the step on every file.
export const pack = ([id, v, o]) => (o ? [id.replace(/\??$/, "?"), v ?? {}, o] : v === undefined ? [id] : [id, v]);
export const unpack = (s) => { const o = s[0].endsWith("?") && tidy(s[2]); return o ? [s[0].slice(0, -1), s[1], o] : s[2] != null ? [s[0].replace(/\??$/, "?"), s[1], s[2]] : s; }; // one that cannot be read is no known step, never one for every file
