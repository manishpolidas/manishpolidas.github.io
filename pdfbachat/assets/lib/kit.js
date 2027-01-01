// Small pieces shared by the reading, comparing and drawing tools.
import { L, LANGS, langOptions, langStart, keepLang, PAPERS, el, openJs, blocks, pageText, readPage, items, size, plural, UserError, render, uid } from "./core.js";
import { dropzone, dialog, meter, fields } from "./ui.js";

export const BASE = () => document.documentElement.dataset.base || "/";
export const tool = (id, label) => el("a", { href: BASE() + id + "/" }, label);

/** Card with step 1 (one file). Returns {plate, step(title, ...kids), dz, info}. */
export function shell(root, { accept = ".pdf", title = "Your file", label, onfile }) {
  const info = el("p.small"), plate = el("div.plate.work");
  const dz = dropzone({ accept, label, onfiles: ([f]) => { info.textContent = [f.name, size(f.size), f.pages && plural(f.pages, "page"), f.password && "opened with its password"].filter(Boolean).join(" · "); onfile(f); } });
  let n = 1;
  const step = (t, ...kids) => { const s = el("section.step", {}, el("h2", {}, `${n++}. ${t}`), ...kids); plate.append(s); return s; };
  step(title, dz.box, info);
  root.append(plate);
  return { plate, step, dz, info };
}
/** Row of toggle buttons that behave as one choice. */
export function choice(label, list, value, on) {
  const bs = list.map(([v, t]) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(v === value), onclick: () => api.set(v) }, t));
  const api = { box: el("div.tools", { role: "group", "aria-label": label }, bs), value, set(v, quiet) { api.value = v; bs.forEach((b, i) => b.setAttribute("aria-pressed", String(list[i][0] === v))); if (!quiet) on?.(v); } };
  return api;
}
export const paperPick = (value, on) => choice("Paper", Object.entries(PAPERS).map(([k, [t]]) => [k, t]), value, on);
export const button = (label, onclick, cls = ".ghost.small", at = {}) => el("button.btn" + cls, { type: "button", onclick, ...at }, label);

/* ---------- Text ---------- */
/** For counting: an address of the web or of mail, and a date such as 1/2/2027, are one word each. */
export const COUNTED = /(?:(?:https?|ftp):\/\/|www\.)\S+|[^\s@<>()]+@[^\s@<>()]+|[\p{L}\p{N}-]+(?:\.[\p{L}\p{N}-]+)*\.[a-zA-Z]{2,}\/\S*|\d+(?:[/:]\d+)+|\d{1,4}\/[a-zA-Z]{3,9}\/\d{2,4}|[\p{L}\p{M}\p{N}]+(?:['’.,\-][\p{L}\p{M}\p{N}]+)*/gu;
export const WORD = /[\p{L}\p{M}\p{N}]+(?:['’.,\-][\p{L}\p{M}\p{N}]+)*/gu;
const STOP = new Set(("a about above after again against all also am an and any are as at be because been before being below between both but by can cannot could did do does doing down during each either etc few for from further had has have having he her here hers him his how however i if in into is it its itself just may me might more most much must my no nor not now of off on once one only or other our out over own per same shall she should so some such than that the their them then there therefore these they this those through thus to too two under until up upon us very was we were what when where which while who whom whose why will with within without would yes you your " +
  "का के की को से में है हैं और या यह वह इस उस ये वे पर ने कि जो तो भी ही था थी थे एक हो होता होती होते कर करने किया करता गया गई लिए साथ तक नहीं अपने अपनी अपना हम आप मैं कुछ जैसे द्वारा तथा एवं").split(" "));
export const isStop = (w) => STOP.has(w) || (w.length < 2 && !/\p{Lo}/u.test(w)) || /^[\d.,\-]+$/.test(w);
export const stemWord = (w) => { w = w.toLowerCase(); if (!/^[a-z]+$/.test(w) || w.length < 5) return w; return w.replace(/(?:ations?|ments?|ingly|edly|ing|ed|ies|es|s|ly)$/, (m) => (m === "ies" ? "y" : w.length - m.length < 3 ? m : "")).replace(/e$/, "").replace(/([bdfgmnprt])\1$/, "$1"); };
export const terms = (t) => (t.match(WORD) || []).map((w) => w.toLowerCase()).filter((w) => !isStop(w)).map(stemWord);
const ABBR = /(?:^|[\s(])(?:mr|mrs|ms|dr|prof|sr|jr|st|rs|no|nos|vs|etc|e\.g|i\.e|fig|figs|sec|para|vol|pp?|approx|inc|ltd|co|dept|govt|art|cl|ref|eq|al|[A-Z])\.$/i;
export function sentences(text) {
  const res = [];
  for (const block of text.split(/\n{2,}/)) {
    if (block.includes("\t")) continue;
    let buf = "";
    for (const p of block.replace(/\s+/g, " ").trim().split(/(?<=[。！？][」』”’）]?)(?![」』”’）。！？])|(?<=[.!?؟।॥…]["'”’)\]]?)\s+(?=["'“‘(\[]?[\p{Lu}\p{Lo}\p{N}₹])/u)) {
      buf += (buf ? " " : "") + p.trim();
      if (ABBR.test(buf)) continue;
      res.push(buf); buf = "";
    }
    if (buf) res.push(buf);
  }
  return res.filter((s) => /[\p{L}\p{N}]/u.test(s));
}
export const NOTEXT = "No text could be read in this file, not even with OCR. If it is a scan, check the language of the scan.";
/* Scans: which pages to read with OCR, and in what language. The last language is remembered. */
export { keepLang };
export const ocrOpts = () => [
  { id: "ocr", label: "Scanned pages", type: "select", options: [["auto", "Read with OCR"], ["always", "OCR on every page"], ["off", "Leave out"]], hint: "OCR runs on this device. Allow a few seconds a page." },
  { id: "langs", label: "Language of the scan", type: "select", def: langStart(), options: langOptions(), show: (o) => o.ocr !== "off" },
];
/** Runs read(opts, progress) for the open file, again when the OCR choice changes. A newer run stops an older one. */
export function reader(read) {
  let run = 0; const m = meter({ stop: true }); const f = fields(ocrOpts(), (v, id) => { if (id === "langs") keepLang(v.langs); if (api.file && (id === "ocr" || api.scans)) go(); });
  async function go() { const me = ++run, x = api.file; await job(m, null, async (p) => { const r = await read(x, { ocr: f.val.ocr, langs: f.val.langs }, (a, t) => { if (me !== run) throw Object.assign(new DOMException("", "AbortError"), { old: true }); p(a, t); }); if (me === run) api.done?.(x, r); }, { acts: [button("Read the file again", go)] }); }
  const api = { box: f.box, meter: m.box, file: null, scans: false, get langs() { return f.val.langs; }, open(x) { api.file = x; api.scans = false; return go(); } };
  return api;
}
const ocrNames = (l) => l.split("+").map((x) => LANGS[x]).join(" and ");
/** Says which pages came from OCR, or were left out. */
export function ocrNote(r, langs) {
  const list = (n) => (n.length > 12 ? plural(n.length, "page") : `${n.length === 1 ? "page" : "pages"} ${n.join(", ")}`), cap = (s) => s[0].toUpperCase() + s.slice(1);
  if (r.scanned?.length) return `${cap(list(r.scanned))} had no usable text and ${r.scanned.length === 1 ? "was" : "were"} read with OCR in ${ocrNames(langs)}. OCR makes mistakes: check names and numbers.`;
  return r.needs?.length ? `${cap(list(r.needs))} ${r.needs.length === 1 ? "is a scan and was" : "are scans and were"} left out. Turn on OCR to read ${r.needs.length === 1 ? "it" : "them"}.` : "";
}
/** Every page through fn(page read by core readPage), with scanned and needs lists on the result. */
async function each(f, o, progress, fn) {
  const d = await openJs(f.bytes), res = []; res.scanned = []; res.needs = [];
  try {
    for (let i = 1; i <= d.numPages; i++) {
      const t = `Reading page ${i} of ${d.numPages}`; progress?.((i - 1) / d.numPages, t);
      const p = await d.getPage(i), r = await readPage(p, { ocr: "off", ...o, onProgress: (x) => { try { progress?.((i - 1 + x) / d.numPages, t + " with OCR"); } catch {} } });
      if (r.scanned) res.scanned.push(i); else if (r.needs) res.needs.push(i);
      res.push(await fn(r)); p.cleanup();
    }
  } finally { d.loadingTask.destroy(); }
  return res;
}
/** Plain text of every page. */
export const plainText = (f, progress, o = {}) => each(f, o, progress, (r) => pageText(r.page, false, { its: r.items, draw: r.draw }));
const PAGENO = /^(?:page|pg|p|seite|página|pagina|strona|sida|side|sivu|sayfa|стр|पृष्ठ)?\.?\s*[-–—|]?\s*(\d{1,4})\s*[-–—|]?(?:\s*(?:of|\/|von|de|sur|di|из)\s*\d{1,4})?$/iu, TAGGED = /^(.{3,}?)\s*(?:[|·•–—]|\bpage|\bseite)\s*(\d{1,4})$|^(\d{1,4})\s*[|·•–—]\s*(.{3,})$/iu;
/**
 * Which blocks are only running heads and page numbers. pg: [{list, h}]. -> a Set of blocks.
 * A number counts as one only if it goes up with the pages. Of two such rows only the one nearest to 1, 2, 3 counts: the other, and a bare number from 1000 up, may be a bill number or a year. A repeated line counts only if it is the very same, at the edge of the paper and without money. Totals, names and "Chapter 2" are never taken for one. What repeats is kept once.
 */
export function running(pg) {
  const out = new Set(), N = pg.length, steps = new Map(), same = new Map(), near = (p, b) => b.text && (!(p.h > 0) || b.y == null || b.y < p.h * 0.13 || (b.y2 ?? b.y) > p.h * 0.87), put = (m, k, i, b) => { const l = m.get(k) || m.set(k, new Map()).get(k); if (!l.has(i)) l.set(i, b); };
  pg.forEach((p, i) => { for (const b of new Set([...p.list.slice(0, 2), ...p.list.slice(-2)])) {
    const t = (b.text || "").trim(); if (!t || t.length > 119) continue; const n = PAGENO.exec(t), g = !n && TAGGED.exec(t);
    if (n) { if (N > 1) { if (n[1] < 1000 || N > 300 || /[^\d\s]/.test(t)) put(steps, "#" + (n[1] - i), i, b); } else if (/[^\d\s]/.test(t)) out.add(b); } else if (!near(p, b)) continue; else if (g) put(steps, (g[1] || g[4]) + "#" + ((g[2] || g[3]) - i), i, b); else if (!/\d[.,]\d{2}(?!\d)|(?:[₹$€£]|\b(?:rs|inr|total|amount|due|balance|paid)\b).*\d/i.test(t)) put(same, t, i, b);
  } });
  const own = [...steps].filter(([k, l]) => k[0] === "#" && l.size > 1 && l.size > N * 0.6).map(([k]) => k).sort((a, b) => Math.abs(a.slice(1) - 1) - Math.abs(b.slice(1) - 1));
  for (const [k, l] of steps) if ((k[0] !== "#" || k === own[0]) && l.size > 1 && l.size > N * 0.6) for (const b of l.values()) out.add(b);
  if (N > 3) for (const l of same.values()) if (l.size > N * 0.6) [...l.values()].slice(1).forEach((b) => out.add(b));
  return out;
}
/** Every page as plain blocks, without the running heads and page numbers. */
export async function readDoc(f, progress, { md = false, ...o } = {}) {
  const pg = await each(f, o, progress, async (r) => { const b = await blocks(r.page, { its: r.items, draw: r.draw }); return { list: b.blocks, h: b.h }; }), gone = running(pg);
  const cell = (s) => s.replace(/\|/g, "\\|");
  const text = pg.map((p) => p.list.filter((b) => !gone.has(b))
    .map((b) => (b.type === "table" ? (md ? b.rows.map((r, i) => "| " + r.map(cell).join(" | ") + " |" + (i ? "" : "\n|" + " --- |".repeat(r.length))).join("\n") : b.rows.map((r) => r.join("\t")).join("\n")) : md && b.head ? "#".repeat(b.head) + " " + b.text : md && b.bullet ? b.text.replace(/^[•◦▪‣●○■–*]\s+/, "- ") : b.text)).filter(Boolean).join("\n\n"));
  text.scanned = pg.scanned; text.needs = pg.needs;
  if (!text.join("").trim()) throw new UserError(o.ocr === "off" ? "This file has no text layer. Turn on OCR to read the scanned pages." : NOTEXT);
  return text;
}
/** Words with their boxes at scale 1, in the order the file stores them. A word cut in pieces has several boxes. */
let ruler;
export async function wordBoxes(pg, o) {
  const r = o ? await readPage(pg, o) : { ...(await items(pg)), page: pg }, { items: its, w, h } = r, res = [];
  ruler ||= document.createElement("canvas").getContext("2d");
  let prev = null, open = false;
  for (const i of its) {
    const near = prev && open && i.ang === prev.ang && Math.hypot(i.x - (prev.x + prev.w * Math.cos((prev.ang * Math.PI) / 180)), i.y - (prev.y + prev.w * Math.sin((prev.ang * Math.PI) / 180))) < i.size * 0.16;
    ruler.font = `100px ${i.fam === "serif" ? "Times New Roman, serif" : i.fam === "mono" ? "monospace" : "Arial, sans-serif"}`;
    const all = ruler.measureText(i.s).width || 1;
    for (const m of i.s.matchAll(/\S+/g)) {
      const a = (ruler.measureText(i.s.slice(0, m.index)).width / all) * i.w, b = (ruler.measureText(i.s.slice(0, m.index + m[0].length)).width / all) * i.w;
      const r = (i.ang * Math.PI) / 180, c = Math.cos(r), s = Math.sin(r), up = i.size * 0.86, dn = i.size * 0.24;
      const xs = [], ys = []; for (const t of [a, b]) for (const v of [-up, dn]) { xs.push(i.x + t * c - v * s); ys.push(i.y + t * s + v * c); }
      const x = Math.min(...xs), y = Math.min(...ys), box = { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y };
      const last = res[res.length - 1];
      if (!m.index && near && !r.scanned && last) { last.s += m[0]; last.boxes.push(box); } else res.push({ s: m[0], size: i.size, boxes: [box] });
    }
    if (i.s.trim()) { prev = i; open = !/\s$/.test(i.s) && !i.eol; } else open = false;
  }
  return { ...r, words: res, w, h };
}

/* ---------- Showing a page ---------- */
export async function showPage(f, n, title) {
  const box = el("div.kpage", {}, el("p.small", {}, "Drawing the page…"));
  dialog(title || `Page ${n}`, box);
  const d = await openJs(f.bytes);
  const c = await render(await d.getPage(n), { width: 1000 });
  c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${n} of ${f.name}`);
  box.replaceChildren(c);
  await d.loadingTask.destroy();
}
export async function copy(text) { try { await navigator.clipboard.writeText(text); return true; } catch { const t = el("textarea", { style: { position: "fixed", opacity: 0 } }); t.value = text; document.body.append(t); t.select(); const ok = document.execCommand("copy"); t.remove(); return ok; } }
/** Lets a mount show progress and friendly errors around an async job. */
/** o: what m.fail() adds to a stop. A run that a newer one took over leaves the line to that one. */
export async function job(m, btn, fn, o) {
  const had = btn && document.activeElement === btn; if (btn) btn.disabled = true; m.set(0.02, "Working…");
  try { const r = await fn((p, t) => m.set(p, t)); m.done(); return r; } catch (e) { if (e?.old) return; if (e?.name === "AbortError" && !m.stopping) m.done(); else m.fail(e, undefined, o); } finally { if (btn) btn.disabled = false; if (had) setTimeout(() => (document.activeElement || document.body) === document.body && btn.focus({ preventScroll: true }), 300); } // switched off it lost the focus: back to it, unless the result took it
}
/** Markdown from outside, made safe: known tags only, no attributes, no pictures, http links only. */
const OK = new Set("P H1 H2 H3 H4 H5 H6 UL OL LI STRONG EM B I CODE PRE BLOCKQUOTE TABLE THEAD TBODY TR TH TD BR HR DEL A".split(" "));
export async function safeMarkdown(text) {
  const mk = await L.marked(), r = new mk.Renderer(), e = (s) => String(s).replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
  r.html = (t) => e(t.text ?? t.raw ?? t); r.image = (t) => e(t.text || "");
  const src = new DOMParser().parseFromString(mk.parse(String(text), { renderer: r, gfm: true, breaks: false }), "text/html").body;
  const walk = (n, to) => {
    for (const c of n.childNodes) {
      if (c.nodeType === 3) to.append(c.data);
      else if (c.nodeType === 1 && OK.has(c.tagName)) {
        const k = document.createElement(c.tagName);
        if (c.tagName === "A") { const h = c.getAttribute("href") || ""; if (/^https?:\/\//i.test(h)) { k.href = h; k.rel = "noopener noreferrer nofollow"; k.target = "_blank"; } }
        if (c.tagName === "TABLE") k.className = "t";
        if (c.tagName === "OL" && c.start > 1) k.start = c.start;
        walk(c, k); to.append(k);
      } else if (c.nodeType === 1 && !/^(SCRIPT|STYLE|IFRAME|OBJECT|TEMPLATE)$/.test(c.tagName)) walk(c, to);
    }
    return to;
  };
  return walk(src, el("div.md"));
}
export { meter, uid };
/** replaceChildren that skips false, null and 0, like el() does. */
export const put = (n, ...kids) => n.replaceChildren(...kids.flat().filter((x) => x || x === ""));
/** A PDF rectangle in viewport pixels: [left, top, width, height]. */
export function viewRect(vp, [a, b, c, d]) { const m = vp.transform, p = (x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]], [x1, y1] = p(a, b), [x2, y2] = p(c, d); return [Math.min(x1, x2), Math.min(y1, y2), Math.abs(x2 - x1), Math.abs(y2 - y1)]; }
/** For pages that keep a draft. -> bare(empty): call it before each save, with true when the page holds nothing of the person's own. It then says true, and nothing is to be saved: a page that was only opened leaves no draft, and one that was emptied again takes its own away. What another tab wrote meanwhile stays. */
export function onlyOwn(key) {
  const get = () => { try { return localStorage.getItem(key); } catch { return null; } }; let last = get(), mine = false;
  return (empty) => { if (!empty) { mine = true; return false; } if (mine || get() === last) try { localStorage.removeItem(key); } catch { /* blocked */ } mine = false; last = null; return true; };
}
