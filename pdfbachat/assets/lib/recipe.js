// A recipe that leaves this browser or comes in, as a file or as a link: what may go along, how it is written, and the one check for both. Buttons and windows: workflow.js. Checked by _src/test-recipes.mjs.
// File: {made: "PDFBachat", kind: "recipe", v: 1, or 2 when a step has a condition, so that an older copy of the page refuses the file and does not run the step on every file, name, steps: [{step, set: {choice: value}, left: [choices that were filled in but do not go along], only: the condition, see only.js, without typed words}]}
// Link: workflow/#recipe=1.<base64url of [name, [[step, set, left, only], ...]]>. What stands after # is never sent to a server. set holds only the choices that differ from the usual ones, so the link stays short; empty parts at the end are left off.
// Typed text never goes in. What comes in may be from anyone, so every value has to be one that this page could have written itself.
import { phrase, tidy as tidyOnly } from "./only.js";

/** Steps in the middle, and those that can only come last. The build reads the names here to know what the page needs offline. */
export const mid = ["compress-pdf", "ocr-pdf", "watermark-pdf", "page-numbers", "header-footer", "bates-numbering", "overlay-pdf", "qr-on-pdf", "resize-pdf", "n-up-pdf", "booklet-pdf", "extract-pages", "remove-blank-pages", "reverse-pdf", "split-pdf", "grayscale-pdf", "dark-mode-pdf", "flatten-pdf", "sanitize-pdf"];
export const end = ["protect-pdf", "pdf-to-jpg", "pdf-to-png", "pdf-to-word", "pdf-to-excel", "pdf-to-text", "pdf-to-markdown"];
export const STEPS = ["rotate", "merge", "name", ...mid, ...end], MOST = 50, ROOM = 1e5;
/** The longest link that is made, with the address; the longest that becomes a QR code, so that a phone still reads it easily; and the longest part after # that is read. */
export const LONG = 2000, PIC = 700, TAKES = 8000;
const NEVER = /^(file|password|head|more)$/, OURS = ["DRAFT"]; // OURS: words that stand in our own ready recipes, see recipes.js

/** Whether this value may stand in a recipe that is passed on. Of text only what is there from the start, our own words, page numbers, and marks such as {n}. */
export function fits(o, v) {
  if (NEVER.test(o.type)) return false;
  if (o.type === "select") return typeof v === "string" && o.options.some(([x]) => String(x) === v);
  if (o.type === "check") return typeof v === "boolean";
  if (o.type === "number" || o.type === "range") return (v === null && o.type === "number") || (Number.isFinite(v) && v >= (o.min ?? -1e9) && v <= (o.max ?? 1e9) && (o.step !== 1 || Number.isInteger(v)));
  if (typeof v !== "string" || v.length > 200) return false;
  if (o.type === "color") return /^#[0-9a-f]{6}$/i.test(v);
  return v === (o.def ?? "") || (o.type === "text" && !o.pick && OURS.includes(v)) || !(o.pick ? v.replace(/\b(last|end|odd|even|all)\b/gi, "").replace(/[\d\s,;–-]/g, "") : v.replace(/\{(n|N|r|R|page|pages|date|file|title)\}/g, "").replace(/[\s|/.,:()–-]/g, ""));
}
/** A name from outside: one short line, without signs that turn the text around it or cannot be seen. */
export const tidy = (n) => { const t = [...(typeof n === "string" ? n.slice(0, 400) : "").replace(/(?![\u200c\u200d])[\p{Cc}\p{Cf}\p{Cs}\p{Zl}\p{Zp}]+/gu, " ").replace(/\s+/g, " ").trim()].slice(0, 40).join("").trim(); return /[\p{L}\p{N}\p{P}\p{S}]/u.test(t) ? t : "Recipe"; };
/** What a choice holds when nobody touched it, as fields() of ui.js starts it. */
const usual = (o) => o.def ?? (o.type === "check" ? false : o.type === "select" ? String(o.options[0][0]) : ""), base = (os) => Object.fromEntries(os.filter((o) => !/^(head|more)$/.test(o.type)).map((o) => [o.id, usual(o)])), same = (a, b) => String(a ?? "") === String(b ?? ""), optsOf = (d) => (d.opts || []).filter((o) => o.id !== "files");
/** A choice as the page shows it. */
const inWords = (o, v) => (o.type === "select" ? String(o.options.find(([x]) => String(x) === String(v))?.[1] ?? v) : v === true ? "yes" : v === false ? "no" : v == null || v === "" ? "empty" : v + (o.unit || ""));
/** One step for the list in a window: {name, set, only}. ok: the choices that go along. out: those that were left out. */
function tell(id, name, d, ok, only, out = []) {
  const os = optsOf(d), was = base(os), now = { ...was, ...ok }, l = os.filter((o) => out.includes(o.id) || (Object.hasOwn(ok, o.id) && !same(ok[o.id], was[o.id]) && (!o.show || o.show(now))));
  return { name, set: l.length ? l.map((o) => `${o.label}: ${out.includes(o.id) ? "left out" : inWords(o, ok[o.id])}`).join(". ") + "." : "The usual choices.", only: only ? `${phrase(only).replace(/^o/, "O")}.${id === "protect-pdf" ? " All other files will not be locked." : ""}` : "" };
}

/** Steps -> what goes along and what stays here. l: [{id, name, d, val, only}]. -> {steps: for a file, link: for a link, left: names of what is not in it, tells} */
export function give(l) {
  const left = [], link = [], tells = [], steps = l.map(({ id, name, d, val, only }) => {
    const os = optsOf(d), was = base(os), set = {}, few = {}, out = [];
    for (const o of os) { const v = val[o.id], on = !o.show || o.show(val); if (fits(o, v)) { set[o.id] = v; if (on && !same(v, was[o.id])) few[o.id] = v; } else if (!NEVER.test(o.type) && on) { out.push(o.id); left.push(`${o.label} (${name})`); } }
    const c = only && (only.if === "name" ? { if: "name" } : only); if (only?.words) left.push(`Words in the name (${name})`);
    const x = [id, few, out, c || 0]; while (x.length > 1 && (!x.at(-1) || !Object.keys(x.at(-1)).length)) x.pop(); link.push(x); tells.push(tell(id, name, d, few, c, out)); return { step: id, set, left: out, ...(c && { only: c }) };
  });
  return { steps, link, left: [...new Set(left)], tells };
}
export const toFile = (name, steps) => JSON.stringify({ made: "PDFBachat", kind: "recipe", v: steps.some((s) => s.only) ? 2 : 1, name: tidy(name), steps }, null, 1);
/** The part after #. */
export const toLink = (name, link) => "recipe=1." + btoa(String.fromCharCode(...new TextEncoder().encode(JSON.stringify([tidy(name), link])))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");

const row = (x) => x && typeof x === "object" && !Array.isArray(x), NO = " Nothing was changed.";
/** Text of a recipe file -> what stands in it, or null. */
export function fromFile(text) { try { return JSON.parse(text); } catch { return null; } }
/** What stood behind #recipe= -> the same as in a file, or {no: what to say}. */
export function fromLink(t) {
  const cut = { no: "This recipe link is not whole or was changed on the way. Copy it again, or ask for it once more." + NO }; if (t.length > TAKES) return { no: "This link is too long for a recipe link." + NO };
  const [, v, b] = /^(\d{1,6})\.(.*)$/s.exec(t) || []; if (!v) return cut; if (v !== "1") return { no: "This recipe link is from a newer version of this page. Load the page again, then open the link once more." + NO };
  let x; try { const s = b.replace(/[^\w-]+$/, ""); if (!/^[\w-]+$/.test(s)) return cut; x = JSON.parse(new TextDecoder("utf-8", { fatal: true }).decode(Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0)))); } catch { return cut; } // a chat may put a full stop behind the link
  if (!Array.isArray(x) || x.length !== 2 || typeof x[0] !== "string" || !Array.isArray(x[1]) || !x[1].every((s) => Array.isArray(s) && s.length > 0 && s.length < 5 && typeof s[0] === "string" && (s[1] === undefined || row(s[1])) && (s[2] === undefined || (Array.isArray(s[2]) && s[2].every((k) => typeof k === "string"))) && (s[3] === undefined || row(s[3])))) return cut;
  return { made: "PDFBachat", kind: "recipe", v: 2, name: x[0], steps: x[1].map(([step, set = {}, left = [], only]) => ({ step, set, left, ...(only && { only }) })) };
}
/** The check for both. v: from fromFile() or fromLink(). how: {def(id) the step itself, nm(id) its name, link: true for a link}. -> {no: what to say} or {name, list: for use(), tells, gone: how many steps are not known, odd: values that do not fit, pass: how many of them for a password, left}.
    A file may be older or newer than the page: a step or value that is not known is left out of it, and that is said. A link holds little and is taken whole or not at all. */
export async function read(v, { def, nm, link = false }) {
  if (v?.no) return v; const what = link ? "link" : "file";
  if (v?.made !== "PDFBachat" || v.kind !== "recipe" || !Array.isArray(v.steps) || !v.steps.length || v.steps.length > MOST) return { no: (link ? "This is not a recipe link from this page, or it is damaged." : "This is not a recipe file from this page, or it is damaged.") + NO };
  if (v.v !== 1 && v.v !== 2) return { no: "This recipe file is from a newer version of this page. Load the page again, then open the file." + NO };
  // A condition that cannot be read is never taken for "always": then the whole recipe stays closed.
  if (v.steps.some((s) => s && typeof s === "object" && s.only !== undefined && (v.v !== 2 || !tidyOnly(s.only)))) return { no: `The condition of a step in this ${what} is damaged, so the ${what} was not opened.` + NO };
  const r = { name: tidy(v.name), list: [], tells: [], gone: 0, odd: 0, pass: 0, left: [] };
  for (const s of v.steps) {
    const id = STEPS.find((x) => x === s?.step), d = id && (await def(id).catch((e) => { if (link) throw e; return null; })); if (!d?.run) { r.gone++; r.tells.push(null); continue; }
    const set = row(s.set) ? s.set : {}, left = Array.isArray(s.left) ? s.left : [], ok = {}, os = optsOf(d), out = [];
    for (const o of os) if (Object.hasOwn(set, o.id) && fits(o, set[o.id])) ok[o.id] = set[o.id]; else if (!NEVER.test(o.type) && left.includes(o.id)) { r.left.push(`${o.label} (${nm(id)})`); out.push(o.id); if (/^(text|area|date)$/.test(o.type)) ok[o.id] = ""; } // empty, so that the usual words do not end up on a page in place of those that were left out
    r.odd += Object.keys(set).filter((k) => !Object.hasOwn(ok, k) || out.includes(k)).length; r.pass += os.filter((o) => o.type === "password" && Object.hasOwn(set, o.id)).length; if (link) r.odd += left.filter((k) => !os.some((o) => o.id === k && !NEVER.test(o.type))).length;
    const only = s.only ? tidyOnly(s.only) : null; if (only) { r.odd += Object.keys(s.only).filter((k) => !Object.hasOwn(only, k)).length; if (only.if === "name") { if (only.words) r.odd++; only.words = ""; r.left.push(`Words in the name (${nm(id)})`); } }
    r.list.push([id, ok, only]); r.tells.push(tell(id, nm(id), d, ok, only, out));
  }
  r.left = [...new Set(r.left)]; if (link && (r.gone || r.odd)) return { no: "This link has a step or a choice that this page does not know or does not take from a link. It is from another version of the page, or it was changed on the way. Load the page again, then open the link once more." + NO };
  return r.list.length ? r : { no: `None of the steps in this ${what} are known here.` + NO };
}
