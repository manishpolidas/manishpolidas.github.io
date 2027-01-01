// Shared helpers. Everything runs in the tab: no file ever leaves the device.
import { check, inJob, onStop, stopping, until } from "./stop.js";
import { LANGS, asDrawn, breadth, cjk, glue, hasRtl, isRtl, langName, langOptions, langOrder, langStart, readOrder, startsRtl, undirected, undrawn, unspace } from "./langs.js";
export * from "./langs.js";
const V = new URL("../vendor/", import.meta.url).href;
const once = (f) => { let p; return () => (p ||= f().catch((e) => { p = null; throw e; })); }; // one that did not load is asked for again
/** Pages often share one list of fonts and pictures. Drawing on a page would add to that one list and then write all of it into every page, so a long file grew a hundred times. Each page gets a list of its own first. */
/** Page content -> [how many q it needs before it, how many it leaves open]. */
function unclosed(P, node) {
  let s = "", d = 0, low = 0; const c = node.Contents();
  try { for (let i = 0; i < c.size(); i++) { const x = c.lookup(i); if (x instanceof P.PDFStream) s += new TextDecoder("latin1").decode(x instanceof P.PDFRawStream ? P.decodePDFRawStream(x).decode() : x.getUnencodedContents?.() || x.getContents()) + "\n"; } } catch { return [0, 0]; }
  const word = /%[^\r\n]*|\(|<[^<>]*>|\/[^\s()<>[\]{}/%]*|[^\s()<>[\]{}/%]+/g;
  for (let m; (m = word.exec(s)); ) {
    if (m[0] === "q") d++; else if (m[0] === "Q") low = Math.min(low, --d);
    else if (m[0] === "(") { let n = 1, i = word.lastIndex; for (; n && i < s.length; i++) { const k = s[i]; if (k === "\\") i++; else if (k === "(") n++; else if (k === ")") n--; } word.lastIndex = i; }
    else if (m[0] === "BI") { const e = /\sID\s[^]*?\sEI(?=\s|$)(?![^]{0,10}[^\t\n\f\r -~])/g; e.lastIndex = word.lastIndex; if (e.test(s)) word.lastIndex = e.lastIndex; } // a picture written inside the page
  }
  return [-low, d - low];
}
function ownLists(P) {
  const page = P.PDFPageLeaf.prototype, ready = page.normalize, wrap = page.wrapContentStreams, N = P.PDFName.of, dict = (d, k) => { try { return d.lookupMaybe(N(k), P.PDFDict); } catch { /* damaged: left for pdf-lib */ } };
  page.normalize = function () {
    if (!this.normalized) { let r; try { r = this.Resources(); } catch { /* the same */ } if (r) { r = r.clone(this.context); for (const k of ["Font", "XObject", "ExtGState"]) { const d = dict(r, k); if (d) r.set(N(k), d.clone(this.context)); } this.set(N("Resources"), r); } }
    // pdf-lib puts q and Q around what is there. When the page itself leaves a q open, that Q only ends the page's own q, and all that is added later lands moved or scaled. So every open one is closed.
    this.wrapContentStreams = (a, b) => { delete this.wrapContentStreams; const [need, open] = unclosed(P, this), more = (s) => this.context.register(this.context.stream(s)); const ok = wrap.call(this, a, b), l = this.Contents(); if (ok && need) l.insert(0, more("q ".repeat(need))); if (ok && open) l.push(more(" Q".repeat(open))); return ok; };
    try { return ready.call(this); } finally { delete this.wrapContentStreams; }
  };
  // A crop box may reach past the sheet, or lie beside it. Viewers show only the part that is on the sheet, so all places are counted from that part.
  const G = P.PDFPage.prototype, crop = G.getCropBox;
  G.getCropBox = function () {
    // Some files name the corners the other way round.
    const flip = (b) => (b.width < 0 || b.height < 0 ? { x: Math.min(b.x, b.x + b.width), y: Math.min(b.y, b.y + b.height), width: Math.abs(b.width), height: Math.abs(b.height) } : b);
    const c = flip(crop.call(this)), m = flip(this.getMediaBox()), x = Math.max(c.x, m.x), y = Math.max(c.y, m.y), X = Math.min(c.x + c.width, m.x + m.width), Y = Math.min(c.y + c.height, m.y + m.height);
    if (!(X > x && Y > y)) return m; return x === c.x && y === c.y && X === c.x + c.width && Y === c.y + c.height ? c : { x, y, width: X - x, height: Y - y };
  };
  const D = P.PDFDocument.prototype, save = D.save;
  D.save = async function (o) { const b = await save.call(this, o); try { const n = this.getPageCount(), z = n && visualSize(this.getPage(0)); if (n) { const s = { n, r: z.w / z.h || 0.707 }; shape.set(b, s); Object.assign(s, holds(P, this)); } } catch { /* not known, then */ } return b; };
  return P;
}
/** What an open PDF is made of, from its lists only, so nothing is decoded: {gain: about how many bytes Compress can take out, scans: pages that are a picture without words, plain: the same when words put on since it was opened do not count}. */
function holds(P, doc) {
  const N = P.PDFName.of, C = doc.context, get = (d, k) => C.lookup(d.get(N(k))), nr = (d, k) => get(d, k)?.asNumber?.() || 0, word = (x) => x?.decodeText?.() || "", bytes = (s) => s?.contents?.length ?? s?.getContentsSize?.() ?? 0, fresh = new Set(doc.fonts.map((f) => f.ref.tag)), memo = new Map(), sum = { gain: 0, scans: 0, plain: 0 };
  // A picture is taken to fill its page, 150 dpi, a quarter byte for each point. The kinds that ops-optimise.js leaves alone gain nothing.
  const spare = (s, area) => {
    const d = s.dict, F = get(d, "Filter"), cs = get(d, "ColorSpace"), k = word(cs?.asArray ? C.lookup(cs.get(0)) : cs), old = bytes(s);
    if (/JPX|JBIG2|CCITT/.test(word(F?.asArray ? C.lookup(F.asArray().at(-1)) : F)) || nr(d, "BitsPerComponent") !== 8 || !(/RGB|Gray|Indexed/.test(k) || (k === "ICCBased" && nr(C.lookup(cs.get(1)).dict, "N") < 4))) return 0;
    const n = old - Math.min(nr(d, "Width") * nr(d, "Height"), area * 4.34) * 0.25; return n > old * 0.07 ? n : 0;
  };
  /** {font: 1 only new ones, 2 one that was there, px: points of its pictures, ink: bytes of reused drawings} */
  const look = (res, area, deep = 0) => {
    if (!(res instanceof P.PDFDict)) return { font: 0, px: 0, ink: 0 }; if (memo.has(res)) return memo.get(res); const r = { font: 0, px: 0, ink: 0 }, fonts = get(res, "Font"), xs = get(res, "XObject"); memo.set(res, r);
    if (fonts instanceof P.PDFDict) for (const v of fonts.values()) r.font = Math.max(r.font, fresh.has(v.tag) ? 1 : 2);
    if (xs instanceof P.PDFDict) for (const v of xs.values()) {
      const s = C.lookup(v), d = s?.dict, sub = d && word(get(d, "Subtype")); let q = memo.get(s);
      if (!q && sub === "Image") { memo.set(s, (q = { font: 0, px: nr(d, "Width") * nr(d, "Height"), ink: 0 })); sum.gain += spare(s, area); } else if (!q && sub === "Form" && deep < 5) { q = look(get(d, "Resources"), area, deep + 1); memo.set(s, (q = { ...q, ink: q.ink + bytes(s) })); }
      if (q) { r.font = Math.max(r.font, q.font); r.px += q.px; r.ink += q.ink; }
    }
    return r;
  };
  for (const p of doc.getPages()) {
    const { w, h } = visualSize(p), r = look(p.node.Resources(), w * h), c = get(p.node, "Contents"); if (r.font > 1 || r.px < w * h || r.ink + (c?.asArray ? c.asArray().map((x) => C.lookup(x)) : [c]).reduce((a, x) => a + bytes(x), 0) > 4000) continue; // words drawn as lines take more than that
    sum.plain++; if (!r.font) sum.scans++;
  }
  for (const [, s] of C.enumerateIndirectObjects()) if (s instanceof P.PDFRawStream && !s.dict.has(N("Filter")) && !/^(EmbeddedFile|Metadata)$/.test(word(get(s.dict, "Type"))) && word(get(s.dict, "Subtype")) !== "Image") sum.gain += bytes(s) / 2; // never packed
  return sum;
}
/** Bytes or Blob of a PDF made here -> {n: pages, r: width / height of page 1, locked: a password is needed to look, and what holds() says}, so that the place for its pictures is known before it is opened. */
export const shape = new WeakMap();
export const L = {
  lib: once(async () => (L.pdf = ownLists(await import("../vendor/pdf-lib.js")))),
  zip: once(async () => (await import("./own/zip.js")).default),
  marked: once(async () => (await import("./own/md.js")).marked),
  qr: once(async () => (await import("./own/qr.js")).default),
  diff: once(() => import("./own/diff.js")),
  js: once(async () => {
    const m = await import("../vendor/pdfjs/pdf.min.mjs");
    m.GlobalWorkerOptions.workerSrc = V + "pdfjs/pdf.worker.min.mjs";
    return m;
  }),
};
/* ---------- Engines on their way ---------- */
/** Large parts are fetched here first, so that the page can say how far they are; the engine then gets them from the browser. coming.tell(words, "1.2 of 3 MB", share) and, at the end, tell() are set by ui.js, coming.size(url) -> {gz, raw} by offline.js. */
export const coming = { tell: null, size: null }; const way = new Map(), bag = new Map();
function onWay(what) {
  const l = [...bag.values()]; if (!l.length || performance.now() - onWay.t < 200) return; onWay.t = performance.now();
  const all = l.reduce((a, x) => a + x.gz, 0), in1 = l.reduce((a, x) => a + x.gz * (x.raw ? Math.min(1, x.n / x.raw) : 0), 0), mb = (n) => (n / 1048576).toFixed(1);
  if (all > 104858) coming.tell?.(what, `${mb(in1)} of ${mb(all)} MB`, in1 / all);
}
/** One part, once. what: "the reader", as in "Getting the reader". */
export function fetchPart(url, what, init) {
  if (new URL(url, import.meta.url).origin !== new URL(import.meta.url).origin) throw new TypeError("Not a part of this site: " + url); // nothing but our own files
  if (!way.has(url)) way.set(url, (async () => {
    if (await globalThis.caches?.match(url, { ignoreVary: true }).catch(() => null)) return; const x = { n: 0, gz: 0, raw: 0 }; if (!bag.size) onWay.t = performance.now() + 200; bag.set(url, x); // what the browser still has comes at once, and is not worth a word
    try {
      const [r, s] = await Promise.all([fetch(url, init), coming.size?.(url).catch(() => null)]); if (!r.ok) throw new TypeError("Failed to fetch " + url); if (s) Object.assign(x, s); else if (!r.headers.get("content-encoding")) x.gz = x.raw = +r.headers.get("content-length") || 0;
      if (!r.body?.getReader) await r.arrayBuffer(); else for (const rd = r.body.getReader(); ; ) { const { done, value } = await rd.read(); if (done) break; x.n += value.length; onWay(what); } x.n = x.raw; x.in = true;
    } finally { if (!x.in) bag.delete(url); if ([...bag.values()].every((y) => y.in)) { bag.clear(); coming.tell?.(); } }
  })().catch((e) => { way.delete(url); throw e; }));
  return way.get(url);
}
export const $ = (s, r = document) => r.querySelector(s);
export const $$ = (s, r = document) => [...r.querySelectorAll(s)];
/** el("div.cls", {attrs, on: {}}, ...children) */
export function el(tag, at = {}, ...kids) {
  const [t, ...cls] = tag.split(".");
  const n = document.createElement(t || "div");
  if (cls.length) n.className = cls.join(" ");
  for (const k in at) {
    const v = at[k];
    if (v == null || v === false) continue;
    if (k.startsWith("on")) n.addEventListener(k.slice(2), v);
    else if (k === "style" && typeof v === "object") Object.assign(n.style, v);
    else if (k in n && typeof v !== "string") n[k] = v;
    else n.setAttribute(k, v === true ? "" : v);
  }
  n.append(...kids.flat().filter((x) => x != null && x !== false));
  return n;
}
export const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
/** 1 KB is 1,000 bytes, as in the limits of forms and as phones and Macs count. */
export const size = (n) => (n < 1000 ? n + " B" : n < 999500 ? (n / 1e3).toFixed(n < 9950 ? 1 : 0) + " KB" : (n / 1e6).toFixed(n < 99.5e6 ? 2 : 0) + " MB");
const stems = new Set();
export const stem = (n) => { const s = n.replace(/\.[^.]+$/, "") || "file"; stems.add(s); return s; };
/** The name of a file that is made again from a result counts on, "a-signed-2.pdf", in place of "a-signed-signed.pdf". Only words that a tool puts after the person's own name count, so "john-john" stays. */
function again(name) {
  const [, b, end] = /^(.*?)(\.\w+)?$/s.exec(name);
  for (let i = b.length - 1; i > 0; i--) { const own = b.slice(0, i), add = b.slice(i); if (!stems.has(own) || !/^[ ,-].*[^\d\s-]/.test(add) || /-\d+$/.test(add)) continue; if (own.endsWith(add)) return `${own}-2${end || ""}`; const n = /-(\d{1,3})$/.exec(own); if (n && own.slice(0, n.index).endsWith(add)) return `${own.slice(0, n.index)}-${+n[1] + 1}${end || ""}`; }
  return name;
}
export const plural = (n, w) => `${n.toLocaleString("en-IN")} ${w}${n === 1 ? "" : "s"}`;
/** A tab behind another one gets no frames, and its timers are held back. Work goes on there with messages instead. */
const behind = () => typeof document !== "undefined" && document.hidden, soon = (f) => { const c = new MessageChannel(); c.port1.onmessage = () => { c.port1.close(); f(); }; c.port2.postMessage(0); };
/** go() asks the browser for one frame: that comes in a tab behind another one too, or when the tab goes there meanwhile. */
function framed(go) {
  const raf = window.requestAnimationFrame;
  window.requestAnimationFrame = (f) => { let done = false; const run = () => { if (done) return; done = true; document.removeEventListener("visibilitychange", hid); f(performance.now()); }, hid = () => behind() && soon(run); document.addEventListener("visibilitychange", hid); hid(); return raf.call(window, run); };
  try { go(); } finally { window.requestAnimationFrame = raf; }
}
/** Lets the page breathe. In a job that is being stopped it throws. */
export const tick = () => new Promise((r) => (behind() ? soon(r) : setTimeout(r))).then(check);
export const uid = () => Math.random().toString(36).slice(2, 9);
export class UserError extends Error {}
/** There was nothing to do in this file. The tool says so; in a workflow the file goes on to the next step as it is, see pile.js. */
export const idle = (say) => Object.assign(new UserError(say), { idle: true });
export function download(blob, name) {
  if (download.room?.(blob, name)) return; // inside a ZIP it goes back there, see zip-room.js
  const now = Date.now(), twin = download.last; download.last = { name, size: blob.size, at: now }; if (twin && twin.name === name && Math.abs(twin.size - blob.size) < 64 && now - twin.at < 700) return; // the second of two quick clicks
  const a = el("a", { href: URL.createObjectURL(blob), download: name });
  document.body.append(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 60000);
}
export const TYPES = { pdf: "application/pdf", zip: "application/zip", txt: "text/plain", md: "text/markdown", html: "text/html", csv: "text/csv", json: "application/json", jpg: "image/jpeg", png: "image/png", tif: "image/tiff", webp: "image/webp", epub: "application/epub+zip", docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", xlsx: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", pptx: "application/vnd.openxmlformats-officedocument.presentationml.presentation" };
export const out = (name, data, extra = {}) => { name = again(name); const blob = data instanceof Blob ? data : new Blob([data], { type: TYPES[name.split(".").pop()] || "application/octet-stream" }); if (blob !== data && shape.has(data)) shape.set(blob, shape.get(data)); return { name, blob, ...extra }; };
/** For the pictures beside a result, out(name, bytes, {seen: seen(list)}): what was put on which page. list: {p: page from 0, x, y, w, h from its top left, W, H: its size}, or only {p}. */
export function seen(list, word) { const ring = {}, ps = [...new Set(list.map((o) => o.p + 1))].sort((a, b) => a - b); for (const o of list) if (o.W && (ring[o.p + 1] ||= []).length < 6) ring[o.p + 1].push([o.x / o.W, o.y / o.H, o.w / o.W, o.h / o.H]); return { pages: ps, ring, ...(word && { word }) }; }
export async function zipAll(outs, name) {
  const Z = await L.zip(), z = new Z(), used = new Set(), low = (s) => s.normalize("NFC").toLowerCase(); // Windows and Mac take "Bill.pdf" and "bill.pdf" for the same file
  for (const o of outs) {
    let n = o.name, i = 2;
    while (used.has(low(n))) n = o.name.replace(/(\.[^.]+)?$/, ` (${i++})$1`);
    used.add(low(n)); z.file(n, o.blob);
  }
  return out(name, await z.generateAsync({ type: "blob", compression: "STORE" }));
}

/** "1-3, 5, 8-, last, odd" -> zero-based indexes, in the order typed. Empty means every page. */
export function pages(str, n, { empty = true } = {}) {
  const s = String(str || "").trim().toLowerCase().replace(/\s*([-–])\s*/g, "$1");
  if (!s || s === "all") { if (!s && !empty) return []; return [...Array(n).keys()]; }
  const res = [];
  const num = (t) => (t === "last" || t === "end" ? n : /^\d+$/.test(t) ? +t : NaN);
  for (const part of s.split(/[,;\s]+(?![-–])/).filter(Boolean)) {
    if (part === "odd" || part === "even") { for (let i = part === "odd" ? 0 : 1; i < n; i += 2) res.push(i); continue; }
    const m = part.replace(/\s/g, "").match(/^(\d+|last|end)?(?:([-–])(\d+|last|end)?)?$/);
    if (!m || (!m[1] && !m[3])) throw new UserError(`“${part}” is not a page or a range. Try 1-3, 5, 8-last.`);
    const a = m[1] ? num(m[1]) : 1, b = m[2] ? (m[3] ? num(m[3]) : n) : a;
    for (const x of [a, b]) if (x < 1 || x > n) throw new UserError(`Page ${x} does not exist: this file has ${plural(n, "page")}.`);
    if (a <= b) for (let i = a; i <= b; i++) res.push(i - 1); else for (let i = a; i >= b; i--) res.push(i - 1);
  }
  return res;
}
export const rangeName = (ix) => {
  const p = []; let i = 0;
  while (i < ix.length) { let j = i; while (j + 1 < ix.length && ix[j + 1] === ix[j] + 1) j++; p.push(i === j ? `${ix[i] + 1}` : `${ix[i] + 1}-${ix[j] + 1}`); i = j + 1; }
  return p.length > 4 ? p.slice(0, 4).join("_") + "_etc" : p.join("_");
};

/* ---------- Opening ---------- */
const jsTask = async (bytes, password, from) => {
  const m = await L.js();
  return m.getDocument({ fontExtraProperties: true, ...(from || { data: bytes.slice() }), password, cMapUrl: V + "pdfjs/cmaps/", cMapPacked: true, standardFontDataUrl: V + "pdfjs/standard_fonts/", wasmUrl: V + "pdfjs/wasm/", iccUrl: V + "pdfjs/iccs/", isEvalSupported: false, enableXfa: false, verbosity: 0 });
};
/* pdf.js never answers a question that was still open when its file is closed, so in a job each question also ends with the job. */
const cut = (o, ks) => { for (const k of ks) { const f = o[k]; if (f && !Object.hasOwn(o, k)) o[k] = (...a) => until(f.apply(o, a)); } return o; };
/** Closes a file of a stopped job at once. An engine that is still busy with a page a second later is ended the hard way. */
function shut(t) {
  const bye = t.destroy(), end = setTimeout(() => { try { t._transport?.commonObjs.clear(); t._transport?.fontLoader.clear(); t._rendererWorker?.destroy(); t._worker?.destroy(); } catch (e) { console.warn(e); } }, 1000);
  bye.catch(() => {}).then(() => clearTimeout(end)); t.destroy = async () => {};
}
/** A PDF opened from its Blob to look at a few pages. Of a large one only the parts that are needed are read. Gives the task: {promise, destroy()}. */
export async function openBlob(b) {
  const keep = { isImageDecoderSupported: false }; // the browser's own decoder held on to 35 MB for each large photo, long after the file was closed
  if (b.size < 4e6) return jsTask(null, undefined, { ...keep, data: new Uint8Array(await b.arrayBuffer()) });
  const m = await L.js(), range = new m.PDFDataRangeTransport(b.size, null); let t;
  range.requestDataRange = (a, z) => b.slice(a, z).arrayBuffer().then((d) => range.onDataRange(a, new Uint8Array(d))).catch(() => t?.destroy());
  return (t = await jsTask(null, undefined, { ...keep, range, rangeChunkSize: 262144, disableAutoFetch: true, disableStream: true }));
}
/** A file opened for a job is closed when the job is stopped, which ends whatever was being read or drawn from it. */
export async function openJs(bytes, password) {
  const t = await jsTask(bytes, password); if (!inJob()) return t.promise;
  onStop(() => shut(t)); const d = cut(await until(t.promise), ["getMetadata", "getOutline", "getDestination", "getPageIndex", "getPageLabels", "getAttachments", "getFieldObjects", "getPermissions"]), get = d.getPage;
  d.getPage = async (n) => cut(await until(get.call(d, n)), ["getTextContent", "getOperatorList", "getAnnotations"]); return d;
}
export async function openLib(bytes, o = {}) {
  const { PDFDocument } = await L.lib();
  return PDFDocument.load(bytes, { updateMetadata: false, ...o });
}
/* Passwords that worked on this page, newest first, so the next locked file can be tried with them. Only in memory, and gone when the page is left. */
const keys = [], MAXKEYS = 4;
const keepKey = (pw) => { if (!pw) return; const i = keys.indexOf(pw); if (i >= 0) keys.splice(i, 1); keys.unshift(pw); keys.length = Math.min(keys.length, MAXKEYS); };
if (typeof window !== "undefined") addEventListener("pagehide", () => { keys.length = 0; });
const has = (b, t, n = b.length) => { const c = [...t].map((x) => x.charCodeAt(0)); for (let i = b.indexOf(c[0]); i >= 0 && i < n; i = b.indexOf(c[0], i + 1)) if (c.every((x, k) => b[i + k] === x)) return true; return false; };
/** What a file that is not a PDF really is, from its bytes: an ending, "html", "empty", or "" when nothing is known. */
export function sniff(b) {
  if (!b.length) return "empty"; const h = String.fromCharCode(...b.subarray(0, 400));
  if (h.startsWith("\xff\xd8\xff")) return "jpg"; if (h.startsWith("\x89PNG")) return "png"; if (/^GIF8/.test(h)) return "gif"; if (/^RIFF[^]{4}WEBP/.test(h)) return "webp";
  if (h.startsWith("PK\x03\x04")) return has(b, "word/document") ? "docx" : has(b, "xl/workbook") ? "xlsx" : has(b, "ppt/presentation") ? "pptx" : has(b, "application/epub+zip", 200) ? "epub" : "zip";
  return /^\W*<(!doctype\s+html|html|head|body)\b/i.test(h) ? "html" : "";
}
const INSIDE = { jpg: "a picture", png: "a picture", gif: "a picture", webp: "a picture", pdf: "a PDF", docx: "a Word file", xlsx: "an Excel file", pptx: "a PowerPoint file", epub: "an e-book", zip: "a ZIP or an Office file", html: "a web page", old: "an old or locked Office file" };
/** Looks at the first bytes of a file that is not named as a PDF. Says what is wrong when it is empty, or holds something else than its name says, before a tool stumbles over it. "" when nothing speaks against it, also for kinds this does not know. */
export async function wrongInside(f) {
  const x = /\.(\w+)$/.exec(f.name || "")?.[1].toLowerCase() || ""; if (x === "pdf" || f.type === "application/pdf") return ""; if (!f.size) return `“${f.name}” is empty. Save or download it again, then add it.`;
  let b; try { b = new Uint8Array(await f.slice(0, 4100).arrayBuffer()); } catch { return ""; } // the tool says why it cannot be read
  const h = String.fromCharCode(...b.subarray(0, 16)), is = has(b, "%PDF-", 1024) ? "pdf" : h.startsWith("\xd0\xcf\x11\xe0") ? "old" : sniff(b), no = (what) => (is ? `“${f.name}” is not ${what}. It is ${INSIDE[is]} with the wrong name.` : `“${f.name}” is not ${what}, or nothing is left of it. Get the file again if you can.`);
  if (/^(jpe?g|jfif|png|gif|webp)$/.test(x)) return /^(jpg|png|gif|webp)$/.test(is) || (!is && (/^(BM|II\*\0|MM\0\*)|^[^]{4}ftyp/.test(h) || /^\s*</.test(h))) ? "" : no("a picture"); // a photo of an iPhone may be named .jpg
  if (/^(do[ct][xm]|xl[st][xm]|pp[ts][xm]|epub|zip)$/.test(x)) return h.startsWith("PK") || is === "old" ? "" : no({ d: "a Word file", x: "an Excel file", p: "a PowerPoint file", e: "an e-book", z: "a ZIP" }[x[0]]);
  if (/^(txt|text|csv|tsv|tab|md|markdown|mdown|json|x?html?)$/.test(x) && !/^(\xff\xfe|\xfe\xff)/.test(h) && ((is && is !== "html") || b.includes(0))) return no(/html?$/.test(x) ? "a web page" : "a text file");
  return "";
}
/** Is this JPG or PNG cut off, as after a download that stopped? Then its end is missing. The person may still use it, so this only tells. */
export async function cutOff(f) {
  try {
    const u8 = async (x) => new Uint8Array(await x.arrayBuffer()), h = await u8(f.slice(0, 8)), jpg = h[0] === 255 && h[1] === 216 && h[2] === 255, png = h[0] === 137 && h[1] === 80 && h[2] === 78; if (!jpg && !png) return false;
    const t = await u8(f.slice(-12)), n = t.length; if (jpg ? t[n - 2] === 255 && t[n - 1] === 217 : String.fromCharCode(...t.subarray(4, 8)) === "IEND") return false;
    const b = await u8(f), z = b.length, at = (i) => b[i] * 256 + b[i + 1]; let i = jpg ? 2 : 8; // something may follow the end, such as a short film, so all parts are walked through
    if (png) { while (i + 12 <= z) { if (at(i + 4) === 0x4945 && at(i + 6) === 0x4e44) return false; i += 12 + at(i) * 65536 + at(i + 2); } return true; }
    while (i + 1 < z) {
      if (b[i] !== 255) { i = b.indexOf(255, i); if (i < 0) return true; continue; } const m = b[i + 1]; if (m === 217) return false;
      if (m === 255) i++; else if (m === 0 || m === 1 || (m >= 208 && m <= 216)) i += 2; else { if (i + 3 >= z) return true; i += 2 + at(i + 2); }
    } return true;
  } catch { return false; } // the tool says why it cannot be read
}
export const cutWords = (l) => (l.length === 1 ? `“${l[0]}” seems to be cut off: its end is missing, as after a download that stopped. You can still use it, but part of the picture may be missing. Get it again if you can.` : `${l.length} pictures seem to be cut off, as after a download that stopped: ${l.slice(0, 4).map((n) => `“${n}”`).join(", ")}${l.length > 4 ? ` and ${l.length - 4} more` : ""}. You can still use them, but parts may be missing. Get them again if you can.`);
/** An error that a button can help with. kind: locked, damaged, other (really: what it is), gone. The words also stand alone. */
export const trouble = (msg, kind, more) => Object.assign(new UserError(msg), { kind, ...more });
/** Opens with the first of these passwords that fits, in one go, or throws a PasswordException. */
async function openWith(bytes, tries) {
  const task = await jsTask(bytes), left = [...new Set(tries)]; let pw = null, no;
  const none = new Promise((_, j) => (no = j)); none.catch(() => {});
  task.onPassword = (again) => { if (left.length) again((pw = left.shift())); else no(new DOMException("locked", "PasswordException")); };
  try { return { d: await until(Promise.race([task.promise, none])), pw }; } catch (e) { task.destroy().catch(() => {}); throw e; }
}
/** Opens f with one of the passwords and takes the lock off in memory. False when none fits. */
async function open(f, tries) {
  let r; const { bytes } = f; await L.js();
  try { r = await openWith(bytes, tries); } catch (e) {
    if (e?.name === "PasswordException") return false; if (e?.name === "Stopped" || e instanceof RangeError || /memory|allocation|worker/i.test(e?.message)) throw e;
    const is = has(bytes, "%PDF-", 1024) ? "" : sniff(bytes), more = { file: f.file, damaged: f, really: is };
    if (is === "empty") throw trouble(`“${f.name}” is empty. Save or download it again, then add it.`, "gone", more);
    if (is === "html") throw trouble(`“${f.name}” is a web page, not a PDF. The download may not have worked, so get the file again.`, "gone", more);
    if (is && is !== "zip") throw trouble(`“${f.name}” is not a PDF. It is ${{ docx: "a Word file", xlsx: "an Excel file", pptx: "a PowerPoint file", epub: "an e-book" }[is] || "a picture"} with the wrong name.`, "other", more);
    if (!has(bytes, "%PDF-") && !has(bytes, " obj")) throw trouble(`“${f.name}” is not a PDF, or nothing is left of it. Get the file again if you can.`, "gone", more);
    throw trouble(`“${f.name}” is damaged and could not be opened. The Repair tool may be able to recover it.`, "damaged", more);
  }
  const { d, pw } = r; f.pages = d.numPages; keepKey(pw);
  try {
    if (pw == null && (await until(d.getPermissions()).catch(() => null)) == null) return f;
    f.wasLocked = true; f.password = pw || "";
    try { const { PDFDocument } = await L.lib(), src = await PDFDocument.load(bytes, { password: pw || "", updateMetadata: false }); f.bytes = await savePdf(src); f.size = f.bytes.length; } catch (e) { console.warn(e); throw new UserError(`“${f.name}” uses a kind of encryption this tool cannot remove.`); }
    return f;
  } finally { await d.loadingTask.destroy(); }
}
/** One more password for a file that intake() left locked. */
export const tryKey = (f, pw) => open(f, [pw, pw.trim()].filter(Boolean));
/** A File -> {name, bytes, size, pdf, pages}. A locked PDF is tried with the passwords that worked before on this page, then asks for its own, and is decrypted in memory. */
export async function intake(file, askPassword) {
  let bytes; try { bytes = new Uint8Array(await file.arrayBuffer()); } catch (e) { if (/NotReadable|NotFound/.test(e?.name)) throw new UserError(`“${file.name}” could not be read. If it was moved or changed, add it again.`); throw e; }
  const f = { id: uid(), name: file.name || "file", type: file.type, bytes, size: bytes.length, file };
  if (!has(bytes, "%PDF-", 1024) && !/\.pdf$/i.test(f.name)) return f;
  f.pdf = true;
  if (await open(f, keys)) return f;
  for (let bad = false; ; bad = true) {
    const pw = askPassword ? await askPassword(f.name, bad) : null;
    if (pw == null) throw trouble(`“${f.name}” is locked, so it was left out.`, "locked", { file, locked: f });
    if (await tryKey(f, pw)) return f;
  }
}

/* ---------- Saving ---------- */
/** Drop objects nothing points to, then write with object streams. */
export function gc(doc) {
  const P = gc.P, ctx = doc.context, seen = new Set(), st = [];
  const t = ctx.trailerInfo;
  for (const k of ["Root", "Info"]) if (t[k]) st.push(t[k]);
  while (st.length) {
    const o = st.pop();
    if (o instanceof P.PDFRef) { if (seen.has(o.tag)) continue; seen.add(o.tag); const v = ctx.lookup(o); if (v) st.push(v); }
    else if (o instanceof P.PDFDict) st.push(...o.values());
    else if (o instanceof P.PDFArray) st.push(...o.asArray());
    else if (o?.dict instanceof P.PDFDict) st.push(...o.dict.values());
  }
  let n = 0;
  for (const [ref] of ctx.enumerateIndirectObjects()) if (!seen.has(ref.tag)) { ctx.delete(ref); n++; }
  return n;
}
export async function savePdf(doc, o = {}) {
  gc.P = await L.lib();
  await doc.flush();
  const told = said.get(doc); try { if (told && doc.getProducer()?.includes("pdf-lib")) (await import("./tags.js")).speak(doc, told); doc.beforeSave?.(); if (doc.getCreator() === "PDFBachat" && doc.getTitle()) doc.catalog.getOrCreateViewerPreferences().setDisplayDocTitle(true); } catch (e) { console.warn(e); } // the language of what we wrote, the tags (tags.js), and the title in the window
  gc(doc);
  doc.setProducer("PDFBachat");
  return doc.save({ useObjectStreams: true, updateFieldAppearances: false, addDefaultPage: false, ...o });
}
/** New document holding the given pages of src (title kept). */
export async function subset(src, ix) {
  const { PDFDocument } = await L.lib();
  const d = await PDFDocument.create({ updateMetadata: false });
  for (const p of await d.copyPages(src, ix)) d.addPage(p);
  try { const t = src.getTitle(); if (t) d.setTitle(t); } catch {}
  return d;
}

/* ---------- Rendering ---------- */
export async function render(jsPage, { scale = 1, width, height, max = 16e6, canvas, noText = false, bg = "#fff", rotation } = {}) {
  const base = jsPage.getViewport({ scale: 1, ...(rotation != null && { rotation }) });
  let s = width ? width / base.width : height ? height / base.height : scale;
  if (base.width * base.height * s * s > max) s = Math.sqrt(max / (base.width * base.height));
  const vp = jsPage.getViewport({ scale: s, ...(rotation != null && { rotation }) });
  const c = canvas || document.createElement("canvas");
  c.width = Math.max(1, Math.round(vp.width)); c.height = Math.max(1, Math.round(vp.height));
  const g = c.getContext("2d", { willReadFrequently: false });
  const t = jsPage.render({ canvas: c, canvasContext: g, viewport: vp, background: bg, annotationMode: 1, ...(noText && { operationsFilter: noText.call ? noText : (i, ol) => !(ol.fnArray[i] >= 44 && ol.fnArray[i] <= 47) }) }); t.onContinue = framed;
  try { await until(t.promise, () => t.cancel()); } catch (e) { if (stopping()) c.width = c.height = 0; throw e; }
  c.scale = s;
  return c;
}
export const toBlob = (c, type = "image/png", q) => new Promise((r, j) => c.toBlob((b) => (b ? r(b) : j(new UserError("The page is too large for this browser to draw."))), type, q));
export const toBytes = async (c, type, q) => new Uint8Array(await (await toBlob(c, type, q)).arrayBuffer());
export async function loadImage(src) {
  const url = typeof src === "string" ? src : URL.createObjectURL(src);
  const im = new Image(); im.src = url;
  try { await im.decode(); } catch { throw new UserError(`This browser cannot read ${src.name ? "“" + src.name + "”" : "that picture"}.`); }
  return im;
}
/** createImageBitmap() that also takes a photo that is cut off: the browser refuses it there, but shows it in a page. */
export const bitmapOf = (f) => createImageBitmap(f).catch(async () => { const im = await loadImage(f), c = canvasOf(im, im.naturalWidth, im.naturalHeight), b = await createImageBitmap(c); c.width = 0; return b; });
/** An empty canvas of w by h. A phone leaves one that is too large blank without a word (an iPhone with iOS 17: over 16.7 million pixels), so a large one is tried with a dot, and made smaller when it has to be. */
export function emptyCanvas(w, h) {
  const c = el("canvas"), set = (k, f) => { c.width = Math.max(1, f(w * k)); c.height = Math.max(1, f(h * k)); }; set(1, Math.round); if (c.width * c.height <= 16.7e6) return c;
  try { const g = c.getContext("2d"); g.fillRect(0, 0, 1, 1); const ok = g.getImageData(0, 0, 1, 1).data[3] === 255; g.clearRect(0, 0, 1, 1); if (ok) return c; } catch { /* too large */ }
  set(Math.min(Math.sqrt(16.7e6 / (w * h)), 16384 / Math.max(w, h)), Math.floor); return c;
}
export function canvasOf(im, w = im.naturalWidth || im.width, h = im.naturalHeight || im.height, bg) {
  const c = emptyCanvas(w, h);
  const g = c.getContext("2d");
  if (bg) { g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height); }
  g.drawImage(im, 0, 0, c.width, c.height);
  return c;
}

/* ---------- Drawing on pages ---------- */
/** A few large drawings count in more than 1/72 inch. What is seen is that much bigger than what the page says. */
export const unitOf = (page) => { try { const k = [...page.node.keys()].find((x) => x.asString() === "/UserUnit"), v = k && page.node.lookup(k)?.asNumber?.(); return v > 0 ? v : 1; } catch { return 1; } };
/** Draw in the space the reader sees (origin bottom left), whatever /Rotate and the crop box say. */
export async function visual(page, fn, { under = false } = {}) {
  const P = await L.lib();
  const box = page.getCropBox(), R = ((page.getRotation().angle % 360) + 360) % 360;
  const { width: W, height: H, x, y } = box;
  const u = unitOf(page), m = (R === 90 ? [0, 1, -1, 0, x + W, y] : R === 180 ? [-1, 0, 0, -1, x + W, y + H] : R === 270 ? [0, -1, 1, 0, x, y + H] : [1, 0, 0, 1, x, y]).map((v, i) => (i < 4 ? v / u : v));
  const w = (R % 180 ? H : W) * u, h = (R % 180 ? W : H) * u;
  page.contentStream = undefined;
  page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...m));
  await fn({ w, h, m });
  page.pushOperators(P.popGraphicsState());
  if (under) {
    const c = page.node.Contents();
    if (c instanceof P.PDFArray && c.size() > 1) { const last = c.get(c.size() - 1); c.remove(c.size() - 1); c.insert(0, last); }
  }
  page.contentStream = undefined;
}
/** The size in the units of the page itself. */
export const rawSize = (page) => { const b = page.getCropBox(), r = page.getRotation().angle % 180; return r ? { w: b.height, h: b.width } : { w: b.width, h: b.height }; };
/** The size as it is seen. */
export const visualSize = (page) => { const s = rawSize(page), u = unitOf(page); return { w: s.w * u, h: s.h * u }; };
export const rgbOf = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);
export const FAM = { sans: ["Helvetica", "HelveticaBold", "HelveticaOblique", "HelveticaBoldOblique", "Arial, 'Liberation Sans', Helvetica, sans-serif"], serif: ["TimesRoman", "TimesRomanBold", "TimesRomanItalic", "TimesRomanBoldItalic", "'Times New Roman', 'Liberation Serif', Times, serif"], mono: ["Courier", "CourierBold", "CourierOblique", "CourierBoldOblique", "'Courier New', 'Liberation Mono', Courier, monospace"] };
const fonts = new WeakMap();
export async function stdFont(doc, fam = "sans", bold, italic) {
  const P = await L.lib(); let m = fonts.get(doc); if (!m) fonts.set(doc, (m = {}));
  const n = FAM[fam][(bold ? 1 : 0) + (italic ? 2 : 0)];
  return (m[n] ||= doc.embedFont(P.StandardFonts[n]));
}
const enc = new Map();
export function encodable(font, s) {
  let set = enc.get(font); if (!set) enc.set(font, (set = new Set(font.getCharacterSet())));
  for (const ch of s) if (!set.has(ch.codePointAt(0))) return false;
  return true;
}
/** Arabic and Hebrew lines run from the right, so that their full stop and brackets stand where they belong. x stays the left end. */
const facing = (g, t) => { if (startsRtl(t)) { g.direction = "rtl"; g.textAlign = "left"; } };
export function textPic(text, { size: sz, fam = "sans", bold, italic, color = "#000000", k = 4 }) {
  const c = el("canvas"), f = `${italic ? "italic " : ""}${bold ? "bold " : ""}${sz * k}px ${FAM[fam][4]}`;
  let g = c.getContext("2d"); g.font = f; facing(g, text);
  const w = Math.max(1, Math.ceil(g.measureText(text).width + sz * k * 0.1));
  c.width = Math.min(w, 8000); c.height = Math.ceil(sz * k * 1.6);
  g = c.getContext("2d"); g.font = f; facing(g, text); g.fillStyle = color; g.textBaseline = "alphabetic";
  g.fillText(text, 0, sz * k * 1.15);
  return { canvas: c, w: c.width / k, h: c.height / k, base: c.height / k - sz * 1.15 };
}
/** Measure one line; works for every script. */
export async function measure(doc, text, o) {
  const f = await stdFont(doc, o.fam, o.bold, o.italic);
  if (encodable(f, text)) return f.widthOfTextAtSize(text, o.size);
  return textPic(text, o).w;
}
const said = new WeakMap(); // what was written with drawLine, to tell its language
/** One line at a baseline. Scripts the built-in PDF fonts lack (Hindi, Tamil, ₹ ...) are drawn as a sharp picture. */
export async function drawLine(doc, page, text, { x, y, size: sz, fam, bold, italic, color = "#000000", opacity = 1, rotate = 0 }) {
  if (!text) return; const was = said.get(doc) || ""; if (was.length < 20000) said.set(doc, was + text + "\n");
  const P = await L.lib(), f = await stdFont(doc, fam, bold, italic);
  if (encodable(f, text)) return page.drawText(text, { x, y, size: sz, font: f, color: P.rgb(...rgbOf(color)), opacity, rotate: P.degrees(rotate) });
  const t = textPic(text, { size: sz, fam, bold, italic, color });
  const im = await doc.embedPng(await toBytes(t.canvas)), a = (rotate * Math.PI) / 180;
  page.drawImage(im, { x: x + Math.sin(a) * t.base, y: y - Math.cos(a) * t.base, width: t.w, height: t.h, opacity, rotate: P.degrees(rotate) });
  // The same words lie over the picture unseen, so that they can be found and copied. A page is saved without them rather than not at all.
  try { await (await import("./unseen.js")).layWords(doc, page, text, { size: sz, x, y, rotate, room: t.w, style: `${italic ? "italic " : ""}${bold ? "bold" : ""}`, fam: FAM[fam || "sans"][4] }); } catch (e) { console.warn(e); }
}
export async function embedPic(doc, bytes) {
  if (bytes[0] === 0xff && bytes[1] === 0xd8) { try { return await doc.embedJpg(bytes); } catch {} }
  if (bytes[0] === 0x89 && bytes[1] === 0x50) { try { return await doc.embedPng(bytes); } catch {} }
  const im = await loadImage(new Blob([bytes]));
  return doc.embedPng(await toBytes(canvasOf(im)));
}
/** The same, but a phone photo that carries a turn note stands as people see it. */
export async function uprightPic(doc, bytes) {
  if (bytes[0] !== 0xff || (await import("./html2pdf.js")).jpegTurn(bytes) < 2) return embedPic(doc, bytes);
  const im = await loadImage(new Blob([bytes], { type: "image/jpeg" })); try { return await doc.embedJpg(await toBytes(canvasOf(im), "image/jpeg", 0.92)); } finally { URL.revokeObjectURL(im.src); }
}

/* ---------- Reading text ---------- */
const mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3], m[0] * n[4] + m[2] * n[5] + m[4], m[1] * n[4] + m[3] * n[5] + m[5]];
const at = (m, x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]];
const pale = (c) => /^#f[a-f0-9]f[a-f0-9]f[a-f0-9]$/i.test(c);
/** What is drawn on a page, in view coordinates: straight rules (h, v), shapes, pictures, and the ink colour of each piece of text. each: also where every letter stands, as ink[].at = [[letter, left, right, true when it was painted over later]]. */
export async function drawn(pg, each) {
  const { OPS: O } = await L.js(), ol = await pg.getOperatorList(), vp = pg.getViewport({ scale: 1 }), W = vp.width, H = vp.height;
  const h = [], v = [], shapes = [], pics = [], ink = [], st = [], lids = [];
  let c = { m: vp.transform, fill: "#000000", stroke: "#000000", tm: [1, 0, 0, 1, 0, 0], lx: 0, ly: 0, x: 0, lead: 0, cs: 0, ws: 0, hs: 1, rise: 0, size: 1, fm: 0.001, mode: 0, lw: 1 };
  const bbox = (pts) => { const xs = pts.map((p) => p[0]), ys = pts.map((p) => p[1]); return { x: Math.min(...xs), y: Math.min(...ys), x2: Math.max(...xs), y2: Math.max(...ys) }; };
  const line = (a, b, soft) => { if (Math.abs(a[1] - b[1]) < 0.7 && Math.abs(a[0] - b[0]) > 5) h.push({ p: (a[1] + b[1]) / 2, a: Math.min(a[0], b[0]), b: Math.max(a[0], b[0]), soft, c: soft ? c.fill : c.stroke, w: soft ? 0 : c.lw * Math.hypot(c.m[2], c.m[3]) }); else if (Math.abs(a[0] - b[0]) < 0.7 && Math.abs(a[1] - b[1]) > 5) v.push({ p: (a[0] + b[0]) / 2, a: Math.min(a[1], b[1]), b: Math.max(a[1], b[1]), soft }); else return Math.hypot(a[0] - b[0], a[1] - b[1]) > 5; };
  const pic = (m, extra) => { const b = bbox([at(m, 0, 0), at(m, 1, 0), at(m, 0, 1), at(m, 1, 1)]); b.x = Math.max(0, b.x); b.y = Math.max(0, b.y); b.x2 = Math.min(W, b.x2); b.y2 = Math.min(H, b.y2); if (b.x2 - b.x > 3 && b.y2 - b.y > 3) pics.push({ ...b, ...extra }); };
  const move = (x, y) => { c.x = c.lx += x; c.ly += y; };
  const show = (gl) => {
    const m = mul(c.m, c.tm); let s = "", p = at(m, c.x, c.ly + c.rise); const al = each && [];
    for (const g of gl || []) { if (g?.unicode?.trim() && !s.trim()) p = at(m, c.x, c.ly + c.rise); if (typeof g === "number") c.x -= (g * c.size * c.hs) / 1000; else if (g) { s += g.unicode || ""; const x0 = c.x; c.x += (g.width * c.size * c.fm + (g.isSpace ? c.ws : 0) + c.cs) * c.hs; if (al && g.unicode?.trim()) al.push([g.unicode, at(m, x0, 0)[0], at(m, x0 + g.width * c.size * c.fm * c.hs, 0)[0]]); } }
    if (s.trim()) ink.push({ s, x: p[0], y: p[1], x2: at(m, c.x, c.ly)[0], c: c.fill, hidden: c.mode === 3, ...(al && { at: al }) });
  };
  for (let i = 0; i < ol.fnArray.length; i++) {
    const a = ol.argsArray[i];
    switch (ol.fnArray[i]) {
      case O.save: case O.beginGroup: st.push({ ...c }); break;
      case O.restore: case O.paintFormXObjectEnd: case O.endGroup: case O.endAnnotation: if (st.length) c = st.pop(); break;
      case O.paintFormXObjectBegin: st.push({ ...c }); if (a[0]) c.m = mul(c.m, a[0]); break;
      case O.beginAnnotation: st.push({ ...c }); c = { ...c, m: mul(mul(vp.transform, a[2] || [1, 0, 0, 1, 0, 0]), a[3] || [1, 0, 0, 1, 0, 0]) }; break;
      case O.transform: c.m = mul(c.m, a); break;
      case O.setFillRGBColor: c.fill = a[0]; break;
      case O.setStrokeRGBColor: c.stroke = a[0]; break;
      case O.setLineWidth: c.lw = a[0]; break;
      case O.setGState: for (const [k, q] of a[0] || []) if (k === "ca") c.al = q; else if (k === "BM") c.bm = q !== "source-over" && q !== "Normal"; break;
      case O.setFillColorN: c.fill = "#808080"; break;
      case O.beginText: c.tm = [1, 0, 0, 1, 0, 0]; c.x = c.lx = c.ly = 0; break;
      case O.setTextMatrix: c.tm = a[0].length ? a[0] : a; c.x = c.lx = c.ly = 0; break;
      case O.moveText: move(a[0], a[1]); break;
      case O.setLeadingMoveText: c.lead = a[1]; move(a[0], a[1]); break;
      case O.setLeading: c.lead = -a[0]; break;
      case O.nextLine: move(0, c.lead); break;
      case O.setFont: c.size = a[1]; c.fm = 0.001; try { c.fm = pg.commonObjs.get(a[0]).fontMatrix?.[0] || 0.001; } catch {} break;
      case O.setCharSpacing: c.cs = a[0]; break;
      case O.setWordSpacing: c.ws = a[0]; break;
      case O.setHScale: c.hs = a[0] / 100; break;
      case O.setTextRise: c.rise = a[0]; break;
      case O.setTextRenderingMode: c.mode = a[0]; break;
      case O.showText: case O.showSpacedText: show(a[0]); break;
      case O.nextLineShowText: move(0, c.lead); show(a[0]); break;
      case O.nextLineSetSpacingShowText: c.ws = a[0]; c.cs = a[1]; move(0, c.lead); show(a[2]); break;
      case O.paintImageXObject: case O.paintInlineImageXObject: case O.paintImageMaskXObject: pic(c.m, { obj: a[0] }); break;
      case O.paintImageXObjectRepeat: case O.paintImageMaskXObjectRepeat: { const q = a[a.length - 1], k = a.length > 4 ? [a[1], a[2], a[3], a[4]] : [a[1], 0, 0, a[2]]; for (let j = 0; j < q.length; j += 2) pic(mul(c.m, [...k, q[j], q[j + 1]])); break; }
      case O.paintInlineImageXObjectGroup: for (const e of a[1]) pic(mul(c.m, e.transform)); break;
      case O.paintImageMaskXObjectGroup: for (const e of a[0]) pic(mul(c.m, e.transform)); break;
      case O.shadingFill: break;
      case O.constructPath: {
        const [op, [d], mm] = a; if (!d || !mm || op === O.endPath) break;
        const sk = [O.stroke, O.closeStroke].includes(op), both = [O.fillStroke, O.eoFillStroke, O.closeFillStroke, O.closeEOFillStroke].includes(op);
        if (![sk, both].some(Boolean) && op !== O.fill && op !== O.eoFill) break;
        const col = sk || both ? c.stroke : c.fill, all = [], subs = []; let curvy = false, cur = null;
        for (let j = 0; j < d.length;) {
          const k = d[j++];
          if (k === 0) subs.push((cur = [at(c.m, d[j], d[j + 1])])), (j += 2);
          else if (k === 1) { cur?.push(at(c.m, d[j], d[j + 1])); j += 2; }
          else if (k === 2) { curvy = true; cur?.push(at(c.m, d[j + 4], d[j + 5])); j += 6; }
          else if (k === 3) { curvy = true; cur?.push(at(c.m, d[j + 2], d[j + 3])); j += 4; }
          else if (k === 4 && cur) cur.push(cur[0]);
        }
        for (const s of subs) {
          const b = bbox(s), bw = b.x2 - b.x, bh = b.y2 - b.y; if (b.x2 < 0 || b.y2 < 0 || b.x > W || b.y > H) continue;
          let odd = curvy; if (each && !sk && !curvy && s.length < 6 && bw > 3 && bh > 3 && (c.al ?? 1) > 0.99 && !c.bm && s.every((q) => (q[0] - b.x < 0.1 || b.x2 - q[0] < 0.1) && (q[1] - b.y < 0.1 || b.y2 - q[1] < 0.1))) lids.push({ ...b, n: ink.length });
          if (!curvy && !sk && bh < 2.6 && bw > 5) { if (!pale(col)) h.push({ p: (b.y + b.y2) / 2, a: b.x, b: b.x2, c: c.fill, w: bh }); }
          else if (!curvy && !sk && bw < 2.6 && bh > 5) { if (!pale(col)) v.push({ p: (b.x + b.x2) / 2, a: b.y, b: b.y2 }); }
          else if (!curvy) { const q = sk ? s : s.concat([s[0]]); for (let j = 1; j < q.length; j++) if (pale(col) && sk) break; else if (line(q[j - 1], q[j], !sk && !both)) odd = true; }
          if (!(pale(c.fill) && !sk && !both)) all.push({ ...b, odd, fill: !sk && bw > 3 && bh > 3 });
        }
        if (all.length) { const x = { x: Math.min(...all.map((q) => q.x)), y: Math.min(...all.map((q) => q.y)), x2: Math.max(...all.map((q) => q.x2)), y2: Math.max(...all.map((q) => q.y2)), odd: all.some((q) => q.odd), fill: all.some((q) => q.fill) }; if ((x.x2 - x.x) * (x.y2 - x.y) < W * H * 0.7) shapes.push(x); }
      }
    }
  }
  for (const l of lids) for (const k of ink.slice(0, l.n)) if (k.y > l.y && k.y < l.y2) for (const q of k.at) if ((q[1] + q[2]) / 2 > l.x && (q[1] + q[2]) / 2 < l.x2) q[3] = true; // painted over
  return { h, v, shapes, pics, ink, w: W, h_: H };
}
let ruler;
const PRE = "\u093F\u09BF\u09C7\u09C8\u0A3F\u0ABF\u0BC6-\u0BC8", CONS = "[\u0915-\u0939\u0958-\u095F\u0995-\u09B9\u09DC-\u09DF\u0A15-\u0A39\u0A95-\u0AB9\u0B95-\u0BB9][\u093C\u09BC\u0A3C\u0ABC]?", VIR = "[\u094D\u09CD\u0A4D\u0ACD\u0BCD]";
const early = new RegExp(`(^|[^\u0915-\u0939\u0958-\u095F\u0995-\u09B9\u09DC-\u09DF\u0A15-\u0A39\u0A95-\u0AB9\u0B95-\u0BB9\u093C\u09BC\u0A3C\u0ABC])[${PRE}]`, "g"), swap = new RegExp(`([${PRE}])((?:${CONS}${VIR})*${CONS})`, "g");
/** Some PDFs (Chrome's among them) store Indian vowel signs in the order they are drawn: put them back after their letter. */
const unswap = (its) => { let bad = 0, all = 0; for (const i of its) if (/[\u0900-\u0BFF]/.test(i.s)) { bad += (i.s.match(early) || []).length; all += (i.s.match(new RegExp(`[${PRE}]`, "g")) || []).length; } if (bad && bad > all * 0.15) for (const i of its) i.s = i.s.replace(swap, "$2$1"); };
/** A page whose text mostly runs sideways, seen turned so that it reads upright. */
export async function upright(pg) {
  const t = await pg.getTextContent(), v = pg.getViewport({ scale: 1 }), n = {};
  for (const i of t.items) if (i.str?.trim()) { const m = i.transform, a = ((Math.round((Math.atan2(v.transform[1] * m[0] + v.transform[3] * m[1], v.transform[0] * m[0] + v.transform[2] * m[1]) * 2) / Math.PI) * 90) % 360 + 360) % 360; n[a] = (n[a] || 0) + i.str.length; }
  const a = +(Object.entries(n).sort((x, y) => y[1] - x[1])[0]?.[0] || 0);
  return a ? new Proxy(pg, { get: (o, k) => { if (k === "getViewport") return (q) => o.getViewport({ ...q, rotation: (v.rotation - a + 360) % 360 }); const x = o[k]; return typeof x === "function" ? x.bind(o) : x; } }) : pg;
}
const FONTS = /^(arial|helvetica|times|courier|calibri|cambria|georgia|verdana|tahoma|garamond|trebuchet|consolas|segoe|nirmala|mangal|aptos|candara|constantia|corbel|century|bookman|palatino|kokila|utsaah|aparajita|roboto|lato|open ?sans|noto|montserrat|poppins|inter|liberation|dejavu)/i;
const fontName = (n) => { const s = n.replace(/^[A-Z]{6}\+/, "").replace(/[-,](bold|italic|oblique|regular|roman|medium|light|semi|black|book|ital|bd|mt).*$/i, "").replace(/(PS)?MT$/, "").replace(/PS$/, "").replace(/([a-z])([A-Z])/g, "$1 $2").trim(); return FONTS.test(s) ? s : ""; };
/* Some makers (browsers and office programs among them) draw joined letters, above all Indian ones, as shapes and note the real text beside them. The PDF engine passes over that note, so letters would go missing: read it here and put it in place. */
const SPACE = /\s/;
function notesIn(code) {
  const out = []; let next = null;
  for (const m of code.matchAll(/\/ActualText\s*(<[0-9A-Fa-f\s]*>|\((?:\\[\s\S]|[^\\)])*\))|(?<![\w\/])(BDC|BMC)(?!\w)|\((?:\\[\s\S]|[^\\()])*\)/g)) {
    if (m[2]) { out.push(next); next = null; } else if (m[1]) {
      let b = m[1][0] === "<" ? (m[1].replace(/[^0-9A-Fa-f]/g, "").match(/../g) || []).map((x) => parseInt(x, 16)) : [...m[1].slice(1, -1).replace(/\\([0-7]{1,3}|[\s\S])/g, (_, c) => (/[0-7]/.test(c) ? String.fromCharCode(parseInt(c, 8)) : { n: "\n", r: "\r", t: "\t", b: "\b", f: "\f" }[c] ?? c))].map((c) => c.charCodeAt(0) & 255);
      if (b[0] === 0xfe && b[1] === 0xff) { let s = ""; for (let i = 2; i + 1 < b.length; i += 2) s += String.fromCharCode(b[i] * 256 + b[i + 1]); next = s; } else next = String.fromCharCode(...b);
    }
  }
  return out;
}
const files = new WeakMap(), told = new WeakMap(), IND = /[\u0900-\u0DFF]/;
/** The drawing orders of a page, as written in the file. */
async function orders(pg) {
  const f = pg._transport; if (!files.has(f)) files.set(f, f.getData().then((b) => openLib(b)));
  const P = await L.lib(), doc = await files.get(f), c = doc.getPage(pg.pageNumber - 1).node.Contents(), l = c instanceof P.PDFArray ? c.asArray().map((x) => doc.context.lookup(x)) : [c];
  return l.map((q) => { const b = P.decodePDFRawStream(q).decode(); let s = ""; for (let k = 0; k < b.length; k += 8192) s += String.fromCharCode(...b.subarray(k, k + 8192)); return s; }).join("\n");
}
/** getTextContent() of a page with no Indian letter missing. A page without Indian letters comes as the engine gives it, unless all is set. Use this, not pg.getTextContent(), for text that people will read or search. */
export function content(pg, all = false) {
  let k = told.get(pg); if (!k) told.set(pg, (k = {}));
  return (k[all] ||= (async () => {
    let t = await pg.getTextContent(); const ind = t.items.some((i) => IND.test(i.str)); if (!pg._transport || !(ind || all)) return t;
    try { t = await spelled(pg, t); } catch (e) { console.warn(e); }
    if (ind) { const l = t.items.map((i) => ({ ...i, s: i.str || "" })); unswap(l); t = { ...t, items: l.map(({ s, ...i }) => ({ ...i, str: s })) }; }
    return t;
  })());
}
/** The text of a page with those notes written in. Items that changed have n: for each letter, how many drawn ones come before it, and at the end how many there are. */
async function spelled(pg, was) {
  const { OPS: O, normalizeUnicode: plain } = await L.js(), ol = await pg.getOperatorList(), marks = [], lone = [], real = new Map(); let n = 0, form = 0, open = [], all = "";
  for (let i = 0; i < ol.fnArray.length; i++) {
    const f = ol.fnArray[i], a = ol.argsArray[i];
    if (f === O.paintFormXObjectBegin || f === O.beginAnnotation) form++; else if (f === O.paintFormXObjectEnd || f === O.endAnnotation) form--;
    else if (f === O.beginMarkedContent || f === O.beginMarkedContentProps) { const m = { a: all.length, gap: false, pre: real.get(all.length) || 0 }; if (!form) marks[n++] = m; m.own = !form && f === O.beginMarkedContentProps && a[0] === "Span" && a[1] == null; open.push(m); }
    else if (f === O.endMarkedContent) { const m = open.pop(); if (m) { m.b = all.length; m.end = real.get(m.b) || 0; } }
    else if (f === O.showText || f === O.showSpacedText || f === O.nextLineShowText || f === O.nextLineSetSpacingShowText) for (const g of a[a.length - 1] || []) if (g?.unicode != null) { if (/^[ \u00A0\u2000-\u200A\u3000]$/.test(g.unicode) || (/^\s$/.test(g.unicode) && !open.some((m) => m.own))) { real.set(all.length, (real.get(all.length) || 0) + 1); const m = open[open.length - 1]; if (m?.own) (m.in ||= []).push(all.length); } const t = g.unicode.replace(/\s/g, ""); if (/^\p{Cf}$/u.test(t)) { if (g.width > 0 || t !== "\u00AD") lone.push({ a: all.length, b: all.length, t: t === "\u00AD" ? "-" : t }); continue; } all += t; if (!t && open.length) open[open.length - 1].gap = true; }
  }
  // The engine also drops hyphens that the file calls "soft" though they are drawn, and the signs that join or part Indian letters.
  const own = marks.some((m) => m.own);
  if (!own && !lone.length) return was;
  let said = own ? await orders(pg).then(notesIn, () => []) : []; if (said.length !== marks.length) said = [];
  const t = await pg.getTextContent({ disableNormalization: true }), bare = t.items.map((x) => (x.str || "").replace(/\s/g, "")); let sum = 0; const kin = (q) => [...q].sort().join("");
  // The engine turns Arabic and Hebrew pieces round, so there only the letters have to be the same, not their order. Such a piece stays as it is.
  const back = bare.map((b) => { const q = all.slice(sum, (sum += b.length)); return b === q ? 0 : hasRtl(b) && kin(b) === kin(q) ? 1 : 2; }); if (sum !== all.length || back.includes(2)) return was;
  const cuts = marks.map((m, i) => ({ ...m, t: said[i] })).filter((m) => m.t != null && m.b != null && all.slice(m.a, m.b) !== m.t.replace(/\s/g, "") && (m.t.trim() || m.a === m.b)); for (const m of lone) if (!cuts.some((q) => q.a < m.a && q.b > m.a)) cuts.push(m); cuts.sort((p, q) => p.a - q.a || p.b - q.b); let k = 0, at = 0;
  // A joined letter can be coded as a space.
  marks.forEach((m, i) => { if (m.in && said[i] && !SPACE.test(said[i])) for (const p of m.in) { const c = real.get(p) - 1; c > 0 ? real.set(p, c) : real.delete(p); } });
  // Where the file writes its spaces out, a gap inside an Indian word is only a gap.
  // Some files draw all the spaces of a line before its words: there the gaps are all we have.
  const lines = marks.filter((m) => !m.own && real.get(m.a) > m.pre && m.b > m.a && ![...real.keys()].some((p) => p > m.a && p < m.b));
  const hole = new Set(marks.flatMap((m) => (m.own && m.gap ? [m.a, m.b] : []))), strict = real.size > all.length * 0.02, tight = (p) => strict && !real.has(p) && (hole.has(p) || !lines.some((m) => p > m.a && p < m.b)) && IND.test((all[p - 1] || "") + (all[p] || "")), from = [];
  const list = t.items.map((x, i) => {
    from[i] = at; if (back[i]) { at += bare[i].length; while (cuts[k] && cuts[k].a < at) k++; return { ...x, str: plain(x.str) }; } if (x.str && !bare[i] && tight(at) && (hole.has(at) || x.width < Math.hypot(x.transform[2], x.transform[3]) * 0.45)) return { ...x, str: "" };
    const from0 = at, to = (at += bare[i].length); const soft = () => cuts[k]?.gap && cuts[k].a === cuts[k].b && cuts[k].a === at; if (!bare[i] || !x.str) { if (x.str && soft()) { const m = cuts[k++]; return { ...x, str: m.put || !m.t.trim() ? "" : (m.pre ? " " : "") + m.t + (real.get(m.b) > m.end && t.items[i + 1]?.str && bare[i + 1] && !SPACE.test(t.items[i + 1].str[0]) ? " " : "") }; } return x; } let s = "", p = from0, done = false; const n = [], put = (q) => { s += q; while (n.length < s.length) n.push(p - from0); };
    for (let q = 0; q <= x.str.length; q++) {
      const c = x.str[q];
      while (k < cuts.length && cuts[k].a === p && !(c == null && soft()) && (p < to || cuts[k].a === cuts[k].b) && !cuts[k].put && (c == null || !SPACE.test(c) || cuts[k].a === cuts[k].b)) { const m = cuts[k]; m.put = true; if (m.a === m.b && /^\s?$/.test(m.t)) { k++; continue; } put(m.t); if (m.a === m.b) { k++; if (m.gap && c != null && SPACE.test(c)) { done = true; break; } } else break; }
      if (done) { done = false; continue; } if (c == null) break; if (SPACE.test(c)) { if (!tight(p)) put(c); continue; }
      const m = cuts[k]; if (m?.put && p >= m.a && p < m.b) { if (++p >= m.b) k++; } else { put(c); p++; while (k < cuts.length && cuts[k].b < p) k++; }
    }
    if (s === x.str) return { ...x, str: plain(s) };
    const fit = (q) => plain(q).normalize("NFC"), str = fit(s), m = []; for (let q = 0; q < s.length; q++) m[str.length === s.length ? q : fit(s.slice(0, q)).length] ??= n[q]; m.length = str.length; for (let q = 1; q < m.length; q++) m[q] ??= m[q - 1]; m.push(to - from0);
    return { ...x, str, n: m };
  });
  list.forEach((x, i) => { if (!x.str?.trim() || Math.abs(x.transform[1]) > 0.01) return; let j = i + 1; while (list[j] && !list[j].str && !list[j].hasEOL) j++; const y = list[j]; if (y?.str && !y.str.trim() && real.has(from[j]) && !y.hasEOL && Math.abs(y.transform[5] - x.transform[5]) < 0.1) { const w = y.transform[4] - x.transform[4]; if (w > x.width * 0.7 && w < x.width) x.width = w; } if (!y?.str?.trim() || !tight(from[j]) || Math.abs(y.transform[5] - x.transform[5]) > x.height * 0.1) return; const w = y.transform[4] - x.transform[4]; if (w > 0 && w < t.items.slice(i, j).reduce((n, q, k) => n + (bare[i + k] ? q.width : Math.min(q.width, x.height * 0.4)), x.height * 0.6)) x.width = w; });
  return { ...t, items: list };
}
/** Words on a page, in view coordinates at scale 1 (y down, y is the baseline). With fontsInfo each also has bold, italic, fam, font, color, href. */
export async function items(pg, { fontsInfo = false, draw, all } = {}) {
  const vp = pg.getViewport({ scale: 1 }), t = await content(pg, all), drew = new Map();
  const d = fontsInfo ? draw || (await drawn(pg)) : null, fi = {};
  const font = (n) => {
    if (fi[n]) return fi[n];
    let name = "", fam = t.styles[n]?.fontFamily || ""; const o = (fi[n] = {});
    if (fontsInfo) try { if (pg.commonObjs.has(n)) { const f = pg.commonObjs.get(n); name = f.name || ""; o.bold = !!(f.bold || f.black); o.italic = !!f.italic; o.font = fontName(name); } } catch {}
    o.bold ||= /bold|black|heavy|semibold|demi/i.test(name); o.italic ||= /ital|obliq/i.test(name);
    o.fam = /mono|courier|consol|menlo/i.test(name + fam) ? "mono" : (/serif/i.test(fam) && !/sans/i.test(fam) && !/arial|helvet|sans|gothic|calibri|verdana/i.test(name)) || /times|georgia|garamond|roman|cambria|serif/i.test(name) && !/sans/i.test(name) ? "serif" : "sans";
    return o;
  };
  const v = vp.transform; let res = [];
  for (const i of t.items) {
    if (!i.str) { if (i.hasEOL && res.length) res[res.length - 1].eol = true; continue; }
    const m = i.transform, a = v[0] * m[0] + v[2] * m[1], b = v[1] * m[0] + v[3] * m[1], c = v[0] * m[2] + v[2] * m[3], e = v[1] * m[2] + v[3] * m[3];
    const [x, y] = at(v, m[4], m[5]);
    let ang = Math.round((Math.atan2(b, a) * 180) / Math.PI); if (Math.abs(ang) < 4) ang = 0;
    if (x < -20 || y < -5 || x > vp.width + 5 || y > vp.height + 20) continue;
    res.push({ s: i.str, x, y, w: i.width, size: Math.hypot(c, e) || i.height || 10, ang, eol: i.hasEOL, ...(i.dir === "rtl" && { back: true }), ...font(i.fontName) }); if (i.n) drew.set(res[res.length - 1], i.n);
  }
  unswap(res);
  // The same words drawn twice to look bold.
  const seen = new Map();
  res = res.filter((i) => { if (!i.s.trim()) return true; const k = i.s + "|" + Math.round(i.y / 2), p = seen.get(k); if (p?.some((x) => Math.abs(x - i.x) < Math.min(1.5, i.w / 2))) return false; seen.set(k, (p || []).concat(i.x)); return true; });
  if (fontsInfo) {
    const by = new Map(); for (const k of d.ink) { const y = Math.round(k.y); (by.get(y) || by.set(y, []).get(y)).push(k); }
    const bare = (s) => s.replace(/\s/g, "").length;
    res = res.flatMap((i) => {
      if (i.ang || !i.s.trim()) return [i];
      const on = [-1, 0, 1].flatMap((q) => by.get(Math.round(i.y) + q) || []).filter((k) => Math.abs(k.y - i.y) < 1.2 && k.x > i.x - 1.5 && k.x < i.x + i.w - 0.2).sort((a, b) => a.x - b.x);
      const first = on[0], n = drew.get(i); let sum = 0; if (!first) return [i];
      if (on.every((k) => k.c === first.c) || on.reduce((n, k) => n + bare(k.s), 0) !== (n ? n[n.length - 1] : bare(i.s))) return [{ ...i, color: first.c }];
      const parts = []; let p = 0;
      on.forEach((k, o) => {
        let q = p, left = bare(k.s); while (q < i.s.length && left > 0) { if (/\S/.test(i.s[q])) left--; q++; }
        if (n) { sum += bare(k.s); q = p; while (q < i.s.length && n[q] < sum) q++; }
        if (o === on.length - 1) q = i.s.length;
        const l = parts[parts.length - 1], s = i.s.slice(p, q); p = q;
        if (l && l.color === k.c) { l.s += s; l.w = k.x2 - l.x; } else parts.push({ ...i, s, x: k.x, w: k.x2 - k.x, color: k.c });
      });
      return parts;
    });
    // Links, and what was typed in form fields.
    for (const n of await pg.getAnnotations().catch(() => [])) {
      const [x1, y1] = vp.convertToViewportPoint(n.rect[0], n.rect[1]), [x2, y2] = vp.convertToViewportPoint(n.rect[2], n.rect[3]), X = Math.min(x1, x2), Y = Math.min(y1, y2), w = Math.abs(x2 - x1), h = Math.abs(y2 - y1);
      if (n.subtype === "Link" && /^(https?|mailto|tel):/i.test(n.url || "")) res = res.flatMap((i) => {
        if (i.ang || !i.s.trim() || i.y < Y || i.y - i.size * 0.5 > Y + h || i.x + i.w < X + 2 || i.x > X + w - 2) return [i];
        // Only some words of a line may be the link: cut at the words nearest to its edges.
        const g = (ruler ||= document.createElement("canvas").getContext("2d")); g.font = `100px ${i.fam === "serif" ? "Times New Roman, serif" : i.fam === "mono" ? "monospace" : "Arial, sans-serif"}`;
        const all = g.measureText(i.s).width || 1, pos = (k) => i.x + (g.measureText(i.s.slice(0, k)).width / all) * i.w, cuts = [0, ...[...i.s.matchAll(/\s+(?=\S)|(?<=\w)(?=[.,;:)])/g)].map((m) => m.index + m[0].length), i.s.length], near = (x) => cuts.reduce((b, k) => (Math.abs(pos(k) - x) < Math.abs(pos(b) - x) ? k : b), 0), a = near(X), b = near(X + w);
        return b <= a ? [i] : [[0, a], [a, b, n.url], [b, i.s.length]].filter(([p, q]) => q > p).map(([p, q, u]) => ({ ...i, s: i.s.slice(p, q), x: pos(p), w: pos(q) - pos(p), href: u || i.href }));
      });
      else if (n.subtype === "Widget" && !n.hidden && !n.password) {
        const val = n.checkBox || n.radioButton ? (n.fieldValue && n.fieldValue !== "Off" && n.fieldValue === (n.exportValue || n.buttonValue) ? "[x]" : "[ ]") : n.fieldType === "Tx" || n.fieldType === "Ch" ? [].concat(n.fieldValue ?? "").join(", ") : "";
        const size = Math.min(12, Math.max(6, n.defaultAppearanceData?.fontSize || h * 0.65));
        val.split(/\r\n?|\n/).forEach((s, k) => { if (s.trim()) res.push({ s, x: X + 2, y: n.multiLine ? Y + size * (1.1 + k * 1.2) : Y + h / 2 + size * 0.35, w: Math.min(w - 4, s.length * size * 0.5), size, ang: 0, eol: true, bold: false, italic: false, fam: "sans", field: true }); });
      }
    }
  }
  for (const i of res) i.s = undrawn(i.s);
  return { items: res, w: vp.width, h: vp.height };
}
/** The space between two pieces of a line, where the file has none. Chinese and Japanese letters stand apart without meaning a space. */
const gapOf = (a, i, g) => (g > i.size * 0.16 && !/\s$/.test(a) && !/^\s/.test(i.s) && (g > i.size * 0.9 || glue(a, i.s)) ? " " : "");
/** Puts the pieces of a segment in the order they are read, when that is not from left to right on the paper. mir: seen as in a mirror, see mirror(). */
function reread(g) {
  const m = !!g.runs[0].mir, rtl = isRtl(g.text); if (rtl === m && !(rtl && g.runs.some((i) => !hasRtl(i.s) && /\p{L}/u.test(i.s)))) return;
  const cut = g.runs.map((i) => (/^ \S/.test(i.s) && i.conf != null ? { ...i, s: i.s.slice(1) } : i)); let l = rtl === m ? cut : [...cut].reverse(); if (rtl) l = l.every((i) => i.seq != null) ? l.sort((a, b) => a.seq - b.seq) : readOrder(l);
  g.text = ""; g.runs = l.map((i, k) => { const p = l[k - 1], sp = p ? gapOf(g.text, i, Math.max(i.x - p.x - p.w, p.x - i.x - i.w)) : ""; g.text += sp + i.s; return sp ? { ...i, s: sp + i.s } : i; });
}
/** A page seen as in a mirror. Arabic and Urdu run from right to left: laid out that way, all the rules for left to right hold. */
export const mirror = (its, d, w) => [its.map((i) => (i.ang ? i : { ...i, x: w - i.x - i.w, mir: !i.mir })), { ...d, h: d.h.map((l) => ({ ...l, a: w - l.b, b: w - l.a })), v: d.v.map((l) => ({ ...l, p: w - l.p })), shapes: d.shapes.map((s) => ({ ...s, x: w - s.x2, x2: w - s.x })), pics: d.pics.map((s) => ({ ...s, x: w - s.x2, x2: w - s.x })) }];
/** Turns the places in finished blocks back again, and says which blocks run from right to left. */
function unmirror(res, w) {
  const done = new Set(), run = (i) => { if (done.has(i)) return; done.add(i); if (i.mir) { i.x = w - i.x - i.w; delete i.mir; } }, box = (b) => { if (done.has(b)) return; done.add(b); if (b.x2 != null) [b.x, b.x2] = [w - b.x2, w - b.x]; };
  for (const b of res) {
    if (b.turned != null) continue; box(b); b.runs?.forEach(run); if (b.tx != null) b.tx = w - b.tx; if (b.left != null) [b.left, b.right] = [w - b.right, w - b.left]; b.rtl = b.type === "table" || (b.type !== "pic" && (isRtl(b.text) || !/\p{L}/u.test(b.text)));
    if (b.cols) for (const c of b.cols) if (!done.has(c)) { done.add(c); [c.a, c.b] = [w - c.b, w - c.a]; }
    for (const c of b.cells?.flat() || []) if (c) { box(c); c.runs?.forEach(run); for (const l of c.lines || []) { box(l); l.runs.forEach(run); } }
    if (b.type !== "table" && b.type !== "pic" && !b.rtl) b.align = { left: "right", right: "left" }[b.align] || b.align;
  }
}
/** Rows from top to bottom, each split in segments wherever there is a wide gap. */
export function rows(its, gap = 1.3) {
  const flat = its.filter((i) => i.ang === 0 && i.s.trim()).sort((a, b) => a.y - b.y || a.x - b.x), rs = [];
  for (const i of flat) {
    let r = null;
    for (let k = rs.length - 1; k >= 0 && k > rs.length - 5; k--) {
      const q = rs[k], d = Math.abs(q.y - i.y), lo = Math.min(q.size, i.size), hi = Math.max(q.size, i.size);
      if (d < lo * 0.45 || (lo < hi * 0.86 && d < hi * 0.56 && q.its.some((o) => Math.abs(o.x + o.w - i.x) < hi * 0.4 || Math.abs(i.x + i.w - o.x) < hi * 0.4))) { r = q; break; }
    }
    if (!r) rs.push((r = { y: i.y, size: i.size, its: [] }));
    r.its.push(i); if (i.size > r.size) { r.size = i.size; r.y = i.y; }
  }
  for (const r of rs) {
    r.its.sort((a, b) => a.x - b.x); r.segs = [];
    const bySize = {}; for (const i of r.its) bySize[i.size.toFixed(1)] = (bySize[i.size.toFixed(1)] || 0) + i.s.trim().length;
    const main = +Object.entries(bySize).sort((a, b) => b[1] - a[1])[0][0];
    let s = null;
    r.its = r.its.map((i, k) => {
      if (i.sup || i.sub) i = { ...i, sup: false, sub: false }; if (i.size > main * 0.86 || i.s.trim().length > 12 || i.conf != null) return i;
      const by = [r.its[k - 1], r.its[k + 1]].some((o, n) => o && o.size > i.size * 1.15 && (n ? o.x - i.x - i.w : i.x - o.x - o.w) < main * 0.4), dy = i.y - r.y;
      return by && dy < -main * 0.15 ? { ...i, sup: true } : by && dy > main * 0.07 ? { ...i, sub: true } : i;
    });
    for (const i of r.its) {
      const g = s ? i.x - s.x2 : 0;
      if (!s || g > gap * Math.max(6, Math.min(i.size, s.size))) r.segs.push((s = { x: i.x, x2: i.x + i.w, y: r.y, size: i.size, text: i.s, runs: [i] }));
      else { const sp = gapOf(s.text, i, g); s.text += sp + i.s; s.runs.push(sp ? { ...i, s: sp + i.s } : i); s.x2 = Math.max(s.x2, i.x + i.w); s.size = Math.max(s.size, i.size); }
    }
    for (const g of r.segs) if (g.runs[0].mir || hasRtl(g.text)) reread(g);
    r.size = main;
  }
  return rs.sort((a, b) => a.y - b.y);
}
const over = (a, b, c, d) => Math.min(b, d) - Math.max(a, c);
export const NUM = /^[(\-−+]?\s?(?:₹|Rs\.?|INR|\$|€|£)?\s?[(\-−+]?\d[\d,]*(?:\.\d+)?\)?\s?-?%?(?:\s?(?:Cr|Dr)\.?)?$/i;
/** Column spans of a run of rows. The rows with the most pieces set them, the others may add what is missing. */
function columns(rs) {
  const most = Math.max(...rs.map((r) => r.segs.length)), full = rs.filter((r) => r.segs.length === most), cols = [];
  for (let k = 0; k < most; k++) cols.push({ a: Math.min(...full.map((r) => r.segs[k].x)), b: Math.max(...full.map((r) => r.segs[k].x2)), n: full.length });
  // Full rows that do not line up: keep the spans of the first and let the rest vote.
  for (let k = 1; k < most; k++) if (cols[k].a < cols[k - 1].b) { const f = full[0].segs; cols[k].a = Math.max(f[k].x, Math.min(cols[k].a, f[k].x)); if (cols[k - 1].b > cols[k].a) { cols[k - 1].b = Math.max(f[k - 1].x2, Math.min(cols[k - 1].b, cols[k].a - 1)); cols[k].a = Math.max(cols[k].a, cols[k - 1].b); } }
  for (const r of rs) if (r.segs.length > 1) for (const s of r.segs) {
    const hit = cols.filter((c) => over(s.x, s.x2, c.a, c.b) > 0);
    if (hit.length === 1) { const i = cols.indexOf(hit[0]); hit[0].a = Math.max(Math.min(hit[0].a, s.x), cols[i - 1]?.b ?? -1e9); hit[0].b = Math.min(Math.max(hit[0].b, s.x2), cols[i + 1]?.a ?? 1e9); }
    else if (!hit.length) { cols.push({ a: s.x, b: s.x2, n: 1 }); cols.sort((a, b) => a.a - b.a); }
  }
  return cols;
}
const cellOf = (segs) => {
  // A line that stops short was broken on purpose; the others only ran out of room.
  const runs = [], far = Math.max(...segs.map((s) => s.x2)); let p = null;
  for (const s of segs) { s.runs.forEach((r, i) => { const n = { ...r }; if (!i && p) n.s = (p.y !== s.y && p.x2 + (cjk(s.text) ? 2 : s.text.trim().match(/^\S+/)?.[0].length || 1) * s.size * 0.5 < far - 2 ? "\n" : glue(p.text, n.s)) + n.s.trimStart(); runs.push(n); }); p = s; }
  return { runs, text: unspace(runs.map((r) => r.s).join("").replace(/\n/g, " ").replace(/ {2,}/g, " ").trim()), cs: 1, rs: 1, x: Math.min(...segs.map((s) => s.x)), x2: Math.max(...segs.map((s) => s.x2)) };
};
const blank = () => ({ runs: [], text: "", cs: 1, rs: 1 });
function gridOf(rs, cols) {
  return rs.map((r) => {
    const cell = cols.map(() => []);
    for (const s of r.segs) {
      const put = (x, y, seg) => { let k = 0, best = -Infinity; cols.forEach((c, i) => { const o = over(x, y, c.a, c.b); if (o > best) { best = o; k = i; } }); cell[k].push(seg); };
      const hit = cols.filter((c) => over(s.x, s.x2, c.a, c.b) > 1);
      if (hit.length > 1 && s.runs.length > 1) for (const i of s.runs) put(i.x, i.x + i.w, { x: i.x, x2: i.x + i.w, y: s.y, text: i.s, runs: [i] }); else put(s.x, s.x2, s);
    }
    return cell.map((c) => (c.length ? cellOf(c) : blank()));
  });
}
export const tableOf = (rs) => gridOf(rs, columns(rs)).map((r) => r.map((c) => c.text));
const joinCell = (a, b) => (!b.text ? a : !a.text ? { ...b } : { ...a, runs: a.runs.concat(b.runs.map((r, i) => (i ? r : { ...r, s: "\n" + r.s.trimStart() }))), text: a.text + glue(a.text, b.text) + b.text, x: Math.min(a.x, b.x), x2: Math.max(a.x2, b.x2) });
const table = (cells, o) => {
  const cols = o.cols || [];
  cols.forEach((c, k) => { const full = cells.map((r) => r[k]).filter((x) => x?.text && x.cs === 1), num = full.filter((x) => NUM.test(x.text)).length; if (num && num >= full.length * 0.6) c.num = true; const lo = Math.min(...full.map((x) => x.x)), hi = Math.max(...full.map((x) => x.x2)); const dl = full.reduce((s, x) => s + x.x - lo, 0), dr = full.reduce((s, x) => s + hi - x.x2, 0), n = full.length || 1; c.align = n > 1 && ((dr / n < 1.5 && dl / n > 3) || (c.num && k && dr <= dl && dr / n < 1.5)) ? "right" : n > 1 && dl / n > 3 && Math.abs(dl - dr) / n < 2 ? "center" : "left"; });
  for (const r of cells) r.forEach((c, k) => { if (c && !c.align) c.align = cols[k]?.align || "left"; });
  return { type: "table", cells, rows: cells.map((r) => r.map((c) => c?.text || "")), head: cells.length > 1 && cells[0].some((c) => c?.text) && cells[0].every((c) => !c?.text || !NUM.test(c.text)), ...o };
};

/** Tables with drawn rules: groups of crossing lines become a grid, joined cells included. */
function ruled(its, d) {
  const join = (ls) => { const o = []; for (const l of [...ls].sort((a, b) => a.p - b.p || a.a - b.a)) { const m = o.find((q) => Math.abs(q.p - l.p) < 1.6 && l.a < q.b + 3 && l.b > q.a - 3); if (m) { m.a = Math.min(m.a, l.a); m.b = Math.max(m.b, l.b); } else o.push({ ...l }); } return o; };
  const hs = join(d.h), vs = join(d.v); if (hs.length + vs.length > 3000) return { tables: [], hs };
  const par = [...hs, ...vs].map((_, i) => i), find = (i) => (par[i] === i ? i : (par[i] = find(par[i])));
  hs.forEach((h, i) => vs.forEach((v, j) => { if (v.p > h.a - 3 && v.p < h.b + 3 && h.p > v.a - 3 && h.p < v.b + 3) par[find(i)] = find(hs.length + j); }));
  const sets = {}; [...hs, ...vs].forEach((l, i) => { const s = (sets[find(i)] ||= { h: [], v: [] }); (i < hs.length ? s.h : s.v).push(l); });
  const uniq = (a) => a.sort((x, y) => x - y).filter((x, i, l) => !i || x - l[i - 1] > 3).reduce((o, x) => (o.length && x - o[o.length - 1] < 3 ? o : o.concat(x)), []);
  const tables = [];
  for (const { h, v } of Object.values(sets)) {
    if (h.length < 2 || !v.length) continue;
    const xs = uniq([...v.map((l) => l.p), Math.min(...h.map((l) => l.a)), Math.max(...h.map((l) => l.b))]), ys = uniq([...h.map((l) => l.p), Math.min(...v.map((l) => l.a)), Math.max(...v.map((l) => l.b))]);
    const C = xs.length - 1, R = ys.length - 1; if (C < 2 || R < 1 || C * R > 6000) continue;
    const [X0, X1, Y0, Y1] = [xs[0], xs[C], ys[0], ys[R]], mine = its.filter((i) => !i.ang && i.s.trim() && i.x + i.w / 2 > X0 && i.x + i.w / 2 < X1 && i.y - i.size * 0.3 > Y0 && i.y - i.size * 0.3 < Y1);
    const has = (ls, p, a, b) => { let n = 0; for (const l of ls) if (Math.abs(l.p - p) < 3) n += Math.max(0, over(l.a, l.b, a, b)); return n > (b - a) * 0.5; };
    const own = Array.from({ length: R }, (_, r) => Array.from({ length: C }, (_, c) => [r, c])), top = (r, c) => { const o = own[r][c]; return o[0] === r && o[1] === c ? o : (own[r][c] = top(...o)); };
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      if (c && !has(v, xs[c], ys[r], ys[r + 1])) { const a = top(r, c - 1), b = top(r, c); if (a !== b) own[b[0]][b[1]] = a; }
      if (r && !has(h, ys[r], xs[c], xs[c + 1])) { const a = top(r - 1, c), b = top(r, c); if (a !== b) { const [k, l] = a[0] < b[0] || (a[0] === b[0] && a[1] <= b[1]) ? [a, b] : [b, a]; own[l[0]][l[1]] = k; } }
    }
    const bag = {}, find1 = (a, p) => { let k = a.findIndex((x) => x > p) - 1; return k < 0 ? 0 : k; };
    for (const i of mine) { const o = top(Math.min(R - 1, find1(ys, i.y - i.size * 0.3)), Math.min(C - 1, find1(xs, i.x + Math.min(i.w / 2, (i.x + i.w) / 2)))); (bag[o] ||= []).push(i); }
    const filled = Object.keys(bag).length; if (filled < 2 || (R > 1 && filled < C * R * 0.12) || (R === 1 && (C < 3 || filled < 3) && !Object.values(bag).some((b) => rows(b).length > 1)) ) continue;
    // A chart: many crossings, few words.
    if (d.shapes.filter((s) => s.odd && s.x > X0 - 2 && s.x2 < X1 + 2 && s.y > Y0 - 2 && s.y2 < Y1 + 2).length > 4 && filled < C * R * 0.4) continue;
    let cells = Array.from({ length: R }, () => Array(C).fill(null)); const line = [];
    for (let r = 0; r < R; r++) for (let c = 0; c < C; c++) {
      const [a, b] = top(r, c); if (a !== r || b !== c) continue;
      let cs = 1, rs = 1; while (c + cs < C && top(r, c + cs)[0] === r && top(r, c + cs)[1] === c) cs++; while (r + rs < R && top(r + rs, c)[0] === r && top(r + rs, c)[1] === c) rs++;
      const ls = bag[[r, c]] ? rows(bag[[r, c]], 4).map((q) => q.segs.map((s) => ({ ...s, y: q.y }))).flat() : [];
      const o = ls.length ? cellOf(ls) : blank(); o.cs = cs; o.rs = rs; o.lines = ls;
      if (o.text) { const l = o.x - xs[c], rt = xs[c + cs] - o.x2; o.align = Math.abs(l - rt) < 3 && l > 6 ? "center" : rt < l - 3 && rt < 14 ? "right" : "left"; }
      cells[r][c] = o;
    }
    // Only column rules between the lines of a bill: split such a row at its numbers.
    cells = cells.flatMap((row) => {
      if (row.some((c) => !c || c.rs > 1 || c.cs > 1)) return [row];
      const multi = row.filter((c) => (c.lines || []).length > 1); if (multi.length < 2) return [row];
      const keys = multi.filter((c) => c.lines.every((l) => NUM.test(l.text.trim()))).sort((a, b) => b.lines.length - a.lines.length);
      const key = keys.find((k) => multi.some((o) => o !== k && k.lines.filter((l) => o.lines.some((q) => Math.abs(q.y - l.y) < 2)).length >= 2)); if (!key) return [row];
      const ysK = key.lines.map((l) => l.y), first = Math.min(...row.flatMap((c) => c.lines.map((l) => l.y))), cut = first < ysK[0] - 3 ? [first, ...ysK] : ysK;
      return cut.map((y, i) => row.map((c) => { const ls = c.lines.filter((l) => (!i || l.y > y - 3) && (i === cut.length - 1 || l.y <= cut[i + 1] - 3)); return ls.length ? { ...cellOf(ls), align: c.align } : blank(); }));
    });
    const keepC = xs.slice(0, C).map((_, c) => cells.some((r) => r[c] && (r[c].text || r[c].cs > 1)) || cells.every((r) => r[c])), keepR = cells.filter((r) => r.some((c) => c?.text) || r.some((c) => !c || c.rs > 1));
    if (keepC.every(Boolean)) cells = keepR;
    tables.push(table(cells, { x: X0, x2: X1, y: Y0, y2: Y1, ruled: !h.every((l) => l.soft), size: mine[0].size, cols: xs.slice(0, C).map((x, i) => ({ a: x, b: xs[i + 1] })), its: new Set(mine) }));
  }
  // A frame around another table is not a table itself.
  return { tables: tables.filter((t) => !tables.some((o) => o !== t && o.its.size && [...o.its].every((i) => t.its.has(i)) && (o.its.size < t.its.size || o.cells.length * o.cells[0].length > t.cells.length * t.cells[0].length))), hs };
}

/** Pictures and drawings worth keeping as pictures: [{x,y,x2,y2,words}] (words: labels belong to it). */
function artOf(its, d, tables) {
  const inT = (b) => tables.some((t) => b.x > t.x - 4 && b.x2 < t.x2 + 4 && b.y > t.y - 4 && b.y2 < t.y2 + 4);
  const group = (bs, gap) => { const g = []; for (const b of bs) { let n = { ...b, n: [b] }; for (let i = g.length - 1; i >= 0; i--) if (over(g[i].x, g[i].x2, n.x, n.x2) > -gap && over(g[i].y, g[i].y2, n.y, n.y2) > -gap) { const o = g.splice(i, 1)[0]; n = { x: Math.min(n.x, o.x), y: Math.min(n.y, o.y), x2: Math.max(n.x2, o.x2), y2: Math.max(n.y2, o.y2), n: n.n.concat(o.n) }; i = g.length; } g.push(n); } return g; };
  const page = d.w * d.h_, res = [], txt = its.filter((i) => i.s.trim()), inside = (b, g = 0) => txt.filter((i) => i.x + i.w / 2 > b.x - g && i.x + i.w / 2 < b.x2 + g && i.y - i.size * 0.3 > b.y - (i.s.trim().length < 5 ? g + 5 : Math.min(g, 4)) && i.y - i.size * 0.3 < b.y2 + g);
  for (const p of group(d.pics, 1.5)) if (p.x2 - p.x > 11 && p.y2 - p.y > 11 && !(txt.length > 8 && (p.x2 - p.x) * (p.y2 - p.y) > page * 0.8)) res.push(p);
  const sh = d.shapes.filter((s) => !inT(s)); if (sh.length > 1 && sh.length < 6000) for (const g of group(sh, 5)) {
    const w = g.x2 - g.x, h = g.y2 - g.y; if (w < 24 || h < 24 || w * h > page * 0.7) continue;
    const odd = g.n.filter((s) => s.odd).length, bars = g.n.filter((s) => s.fill && !s.odd), t = inside(g), chars = t.reduce((n, i) => n + i.s.trim().length, 0), full = bars.filter((b) => inside(b).length).length;
    if (!(odd >= 3 || (odd && !chars) || (bars.length >= 3 && full < bars.length * 0.4)) || chars > 300 || t.some((i) => i.s.length > 60)) continue;
    const near = inside(g, 10).filter((i) => t.includes(i) || i.s.length < 25);
    res.push({ x: Math.max(0, Math.min(g.x - 1, ...near.map((i) => i.x))), x2: Math.min(d.w, Math.max(g.x2 + 1, ...near.map((i) => i.x + i.w))), y: Math.max(0, Math.min(g.y - 1, ...near.map((i) => i.y - i.size * 0.8))), y2: Math.min(d.h_, Math.max(g.y2 + 1, ...near.map((i) => i.y + i.size * 0.3))), words: new Set(near) });
  }
  return res.map(({ n, obj, ...p }) => ({ type: "pic", ...p }));
}

/** Columns of prose: [{its, atoms}] in reading order. */
function regions(its, atoms, a, b, depth = 0) {
  const all = [{ its, atoms }], W = b - a; if (depth > 2 || W < 150) return all;
  const rs = rows(its, 0.75); if (rs.length < 6) return all;
  const boxes = rs.map((r) => ({ y: r.y, size: r.size, segs: r.segs })).concat(atoms.map((t) => ({ y: t.y, size: 10, atom: t, segs: [{ x: t.x, x2: t.x2, text: "" }] }))).sort((p, q) => p.y - q.y);
  const med = (l) => [...l].sort((p, q) => p - q)[l.length >> 1] || 0;
  let best = null;
  for (let x = a + W * 0.22; x <= b - W * 0.22; x += 2) {
    const bands = []; let cur = null, score = 0;
    for (const r of boxes) {
      const cross = r.segs.some((s) => s.x < x - 1 && s.x2 > x + 1);
      if (!cur || cur.cross !== cross) bands.push((cur = { cross, r: [] })); cur.r.push(r);
    }
    for (const k of bands) if (!k.cross) {
      const l = k.r.flatMap((r) => r.segs.filter((s) => s.x2 <= x + 1 && !r.atom)), r = k.r.flatMap((q) => q.segs.filter((s) => s.x >= x - 1 && !q.atom));
      const lx = Math.min(...l.map((s) => s.x)), lb = Math.max(...l.map((s) => s.x2)), rx = Math.min(...r.map((s) => s.x)), rb = Math.max(...r.map((s) => s.x2));
      if (l.length > 2 && r.length > 2 && med(l.map((s) => breadth(s.text))) > 19 && med(r.map((s) => breadth(s.text))) > 19 && med(l.map((s) => (s.x2 - s.x) / (lb - lx))) > 0.62 && med(r.map((s) => (s.x2 - s.x) / (rb - rx))) > 0.62 && rx - lb > 5) { k.two = true; score += l.length + r.length; }
    }
    if (score > (best?.score || 7)) best = { score, x, x2: x, bands }; else if (best && score === best.score && best.x2 === x - 2) best.x2 = x;
  }
  if (!best) return all;
  const x = (best.x + best.x2) / 2, res = [];
  let one = null;
  for (const k of best.bands) {
    const at = (f) => ({ its: k.r.filter((r) => !r.atom).flatMap((r) => r.segs.filter(f).flatMap((s) => s.runs)), atoms: k.r.filter((r) => r.atom && f(r.segs[0])).map((r) => r.atom) });
    if (k.two) { one = null; for (const [f, p, q] of [[(s) => s.x + s.x2 < 2 * x, a, x], [(s) => s.x + s.x2 >= 2 * x, x, b]]) { const o = at(f); res.push(...regions(o.its, o.atoms, p, q, depth + 1).map((g) => ({ ...g, col: true }))); } }
    else { const o = at(() => true); if (!one) res.push((one = { its: [], atoms: [] })); one.its.push(...o.its); one.atoms.push(...o.atoms); }
  }
  return res;
}

export const MARK = /^(?:[•◦▪▫‣●○■□❖➢➤✓✔·∙\uE000-\uF8FF–—*-]|o(?=\s)|\(?\d{1,3}[.)]|\(?[a-zA-Z][.)]|\(?[ivx]{1,5}[.)])\s+(?=\S)/, ALONE = /^(?:[•◦▪▫‣●○■□❖➢➤✓✔·∙\uE000-\uF8FF–—*-]|o|\(?\d{1,3}[.)]?|\(?[a-zA-Z][.)]|\(?[ivx]{1,5}[.)])$/;
const strip = (r) => r.runs.map((x) => x.s).join("");
/** One region from top to bottom: paragraphs, headings, list items and tables without rules. */
function linear(its, atoms, { w, body, hs, dots = [], ext }) {
  const g = rows(its), res = []; let i = 0, para = null, prev = null;
  atoms = [...atoms].sort((a, b) => a.y - b.y);
  // A bullet or number that stands apart belongs to the text after it; dot leaders become a tab.
  const loose = (r) => { const [a, b] = r.segs[0].runs; return b && ALONE.test(a.s.trim()) && !/^\d+[.)]|\p{L}[.)]/u.test(a.s.trim()) && b.x - a.x - a.w > r.size * 0.35 ? a : null; }, nums = g.map(loose).filter((a) => a && /^\d+$/.test(a.s.trim()));
  for (const r of g) {
    const dot = dots.find((o) => o.x2 < r.segs[0].x && r.segs[0].x - o.x2 < r.size * 2 && o.y2 < r.y + 1 && o.y > r.y - r.size * 0.8), a = loose(r), s = r.segs[0];
    if (dot) { const k = { ...s.runs[0], s: "•", x: dot.x, w: dot.x2 - dot.x, bold: false, href: null }; r.its.unshift(k); r.segs.unshift({ x: dot.x, x2: dot.x2, y: r.y, size: r.size, text: "•", runs: [k] }); }
    else if (a && (!/^\d+$/.test(a.s.trim()) || nums.some((q) => q !== a && Math.abs(q.x - a.x) < 6 && Math.abs(q.s - a.s) === 1))) r.segs.splice(0, 1, { ...s, x2: a.x + a.w, text: a.s, runs: [a], num: true }, { ...s, x: s.runs[1].x, text: s.runs.slice(1).map((x) => x.s).join("").trimStart(), runs: s.runs.slice(1).map((x, n) => (n ? x : { ...x, s: x.s.trimStart() })) });
  }
  const marked = (r) => r.segs.length >= 2 && ALONE.test(r.segs[0].text.trim()) && r.segs[1].x - r.segs[0].x2 < 4 * r.size;
  for (let k = 0; k < g.length; k++) {
    const r = g[k];
    if (/\.{5,}|(?:\. ){4,}|…{2,}/.test(r.its.map((x) => x.s).join(""))) { const runs = r.segs.flatMap((s, n) => (n ? [{ ...s.runs[0], s: "\t" }] : []).concat(s.runs)).map((x) => ({ ...x, s: x.s.replace(/\s*(?:\.{5,}|(?:\. ){4,}\.?|…{2,})\s*/g, "\t") })); r.segs = [{ ...r.segs[0], x2: r.segs[r.segs.length - 1].x2, text: runs.map((x) => x.s).join("").replace(/\s*\t\s*/g, "\t"), runs: runs.filter((x, n) => x.s !== "\t" || !/\t\s*$/.test(runs[n - 1]?.s || "")).map((x, n, l) => (n && /\t$/.test(l[n - 1].s) ? { ...x, s: x.s.trimStart() } : x)), toc: true }]; continue; }
    if (marked(r) && (r.segs.length === 2 || !/\d/.test(r.segs[0].text)) && (r.segs[0].num || /[^\d]/.test(r.segs[0].text.trim()) || (r.segs[1].text.length > 12 && !NUM.test(r.segs[1].text)) || [g[k - 1], g[k + 1]].some((q) => q && marked(q) && q.segs.length === 2 && Math.abs(q.segs[0].x - r.segs[0].x) < 6))) {
      const [a, b] = r.segs, m = /^\d+$/.test(a.text.trim()) ? a.text.trim() + "." : a.text.trim();
      r.segs.splice(0, 2, { ...b, x: a.x, tx: b.x, text: m + " " + b.text, runs: [{ ...a.runs[0], s: m + " " }, ...b.runs], mark: true });
    }
  }
  const single = g.filter((r) => r.segs.length === 1), left = Math.min(...g.map((r) => r.segs[0].x)), right = Math.max(...(single.length ? single : g).map((r) => r.segs[r.segs.length - 1].x2));
  const [L0, R0] = ext || [left, right];
  const flush = () => { if (para) res.push(para); para = null; };
  const wall = (y0, y1) => atoms.some((t) => t.y > y0 && t.y <= y1);
  const lined = (r, q) => r.segs.some((s) => q.segs.some((t) => Math.abs(s.x - t.x) < 4 || Math.abs(s.x2 - t.x2) < 4 || Math.abs(s.x + s.x2 - t.x - t.x2) < 6));
  const score = (rr) => { let n = 0, k = 0; for (let a = 1; a < rr.length; a++) for (const s of rr[a].segs) { n++; if (rr.slice(Math.max(0, a - 4), a).some((q) => q.segs.some((t) => Math.abs(s.x - t.x) < 3 || Math.abs(s.x2 - t.x2) < 3 || Math.abs(s.x + s.x2 - t.x - t.x2) < 4))) k++; } return n ? k / n : 0; };
  while (i < g.length) {
    const r = g[i];
    while (atoms.length && atoms[0].y <= r.y - r.size * 0.4) { flush(); prev = null; res.push(atoms.shift()); }
    if (r.segs.length > 1) {
      let j = i + 1, last = i;
      while (j < g.length) {
        const q = g[j], gap = q.y - g[j - 1].y; if (wall(g[j - 1].y, q.y)) break;
        if (q.segs.length > 1) { if (gap > 4.5 * q.size || (j === i + 1 && !lined(r, q))) break; last = j++; continue; }
        // One piece only: a wrapped cell or a label. Keep it when the table goes on right after.
        let k = j; while (k < g.length && k < j + 4 && g[k].segs.length === 1 && g[k].y - g[k - 1].y < 2.4 * g[k].size) k++;
        const tail = g.slice(i, last + 1), col = columns(tail), one = g.slice(j, k).every((z) => col.filter((c) => over(z.segs[0].x, z.segs[0].x2, c.a, c.b) > 1).length <= 1 && z.segs[0].x > col[0].a - 3), go = k < g.length && g[k].segs.length > 1 && g[k].y - g[k - 1].y < 3 * g[k].size && lined(g[k], g[last]);
        if (go && (one || k === j + 1) && !wall(g[last].y, g[k].y)) { last = k; j = k + 1; continue; }
        // Wrapped lines under the last row.
        const n0 = j; while (one && j < k && tail.length > 1 && g[j].y - g[j - 1].y < 1.35 * g[j].size && g[j].segs[0].x > col[0].b - 1 && !wall(g[j - 1].y, g[j].y)) last = j++;
        if (j === n0) break; break;
      }
      // Lines above the header row (name, period) are not part of the table.
      const all = g.slice(i, last + 1), most = Math.max(...all.map((q) => q.segs.length)), f = all.findIndex((q) => q.segs.length === most);
      if (most > 3 && f > 0 && f < 12 && all.length - f > 2 && all.slice(0, f).every((q) => q.segs.length <= most * 0.6) && (all[f].y - all[f - 1].y > 1.5 * all[f].size || all[f].its.every((x) => x.bold))) last = i + f - 1;
      const rr = g.slice(i, last + 1), multi = rr.filter((q) => q.segs.length > 1);
      const fits = multi.length >= 2 && score(multi) > (multi.length < 4 ? 0.7 : 0.55) && !(multi.length < 3 && Math.max(...multi.map((q) => q.segs.length)) === 2 && multi.some((q) => q.segs.some((s) => s.text.length > 70)));
      if (fits) {
        flush(); prev = null;
        const cols = columns(rr), grid = gridOf(rr, cols), out = [], ys = [];
        const xa = cols[0].a, xb = cols[cols.length - 1].b, rules = hs.filter((l) => l.a < xa + 12 && l.b > xb - 12 && l.p > rr[0].y - rr[0].size && l.p < rr[rr.length - 1].y + 4), sep = rules.length > 2 && rules.length >= multi.length * 0.5;
        const gaps = rr.slice(1).map((q, k) => q.y - rr[k].y), wide = Math.max(...gaps);
        rr.forEach((q, k) => {
          const row = grid[k], p = out[out.length - 1], gap = k ? gaps[k - 1] : 0;
          const cont = p && (sep ? !rules.some((l) => l.p > rr[k - 1].y && l.p < q.y - q.size * 0.3) : gap < 1.4 * q.size && gap < wide * 0.92 && !row[0].text && row.every((c) => !c.text || !NUM.test(c.text)) && row.filter((c) => c.text).length < cols.length && row.every((c, n) => !c.text || p[n].text));
          if (cont) out[out.length - 1] = p.map((c, n) => joinCell(c, row[n])); else { out.push(row); ys.push(q.y); }
        });
        res.push(table(out, { cols, x: xa, x2: xb, y: r.y - r.size, y2: rr[rr.length - 1].y + 3, size: r.size })); i = last + 1; continue;
      }
    }
    const segs = r.segs, runs = segs.flatMap((s, k) => (k ? [{ ...s.runs[0], s: "\t", href: null }] : []).concat(s.runs)), text = runs.map((x) => x.s).join("").trim(), toc = segs[0].toc;
    const sz = r.size, bold = r.its.every((x) => x.bold || !x.s.trim()), x0 = segs[0].x, x1 = segs[segs.length - 1].x2, mid = (x0 + x1) / 2, mk = toc ? null : text.match(MARK)?.[0].trim() || null;
    const big = sz > body * 1.7 ? 1 : sz > body * 1.3 ? 2 : sz > body * 1.12 ? 3 : 0;
    const head = !toc && segs.length === 1 && /[\p{L}\p{N}]/u.test(text) && text.length < 160 ? (big && (big < 3 || bold || text.length < 90) ? big : bold && text.length < 90 && !/[.,;:]$/.test(text) && !segs[0].mark && !NUM.test(text) ? 3 : 0) : 0;
    const bullet = !!mk && !(head && !/^[•◦▪●○■\uE000-\uF8FF]/.test(mk));
    const mid0 = L0 > w * 0.4 || R0 < w * 0.6 ? (L0 + R0) / 2 : w / 2, align = x0 > L0 + 14 && R0 - x1 > 8 && (Math.abs(mid - mid0) < 6 || Math.abs(mid - (L0 + R0) / 2) < 4) ? "center" : x0 > L0 + (R0 - L0) * 0.4 && R0 - x1 < 4 && x0 > L0 + 60 ? "right" : "left";
    const gap = prev ? r.y - prev.y : 0, word = (cjk(text.slice(0, 2)) ? 3 : text.match(/^\S+/)?.[0].length || 1) * sz * 0.5, room = right - (prev?.x1 ?? 0);
    const same = para && prev && !toc && !para.toc && segs.length === 1 && !bullet && gap > 0 && head === para.head && Math.abs(sz - para.size) < 1.1 && gap < sz * (para.head ? 1.6 : hasRtl(text) || cjk(text) ? 2.2 : 1.95) && (para.n < 2 || gap < para.lead * 1.25 + 0.5) && !wall(prev.y, r.y);
    const full = align === "center" && para?.align === "center" ? room + (prev?.x0 - left) < word * 1.6 + 30 : para?.bullet || para?.head ? room < word + (right - left) * 0.25 : room < word + (right - left) * 0.12;
    const indent = para && !para.bullet && para.n > 1 && x0 > para.x + sz * 0.9 && prev.x0 < para.x + 4, under = para && (!para.bullet || x0 > para.x + 3 || (x0 > para.x - 2 && full && gap < para.size * 1.5));
    const fits2 = same && full && !indent && under && (align === para.align || (!head && (para.align !== "center" || para.n > 1 || para.x - x0 < sz * 4) && para.align !== "right" && align !== "right" && (para.n > 1 || x0 <= para.x + 2 || para.bullet)));
    if (fits2) {
      const last = para.runs[para.runs.length - 1];
      if (/[a-z]-$/.test(last.s) && /^[a-z]/.test(text)) { last.s = last.s.slice(0, -1); last.hy = true; } else if (!/\s$/.test(last.s)) last.s += glue(last.s, text);
      para.runs.push(...runs.map((x) => ({ ...x }))); if (align === "left" || para.align !== "center") para.align = para.align === "center" && x0 > L0 + 14 ? "center" : align === "right" ? para.align : "left";
      para.lead = para.n > 1 ? Math.max(para.lead, gap) : gap; para.n++; para.y2 = r.y; para.x2 = Math.max(para.x2, x1); if (para.n === 2 && !para.bullet && x0 < para.x - 6) { para.first = para.x - x0; para.x = x0; } if (para.bullet && para.n === 2) para.tx = x0; para.edge.push([x0, x1]);
    } else {
      flush();
      para = { type: head ? "h" : "p", head, bullet, mark: bullet ? mk : null, size: sz, align: bullet ? "left" : align, y: r.y, y2: r.y, x: x0, x2: x1, tx: segs[0].tx, left, right, n: 1, lead: 0, toc, runs: runs.map((x) => ({ ...x })), edge: [[x0, x1]] };
    }
    prev = { y: r.y, x0, x1 }; i++;
  }
  flush(); res.push(...atoms);
  // Justified text: every line but the last ends at the same place.
  for (const b of res) if (b.edge) { const e = b.edge.slice(0, -1); if (b.align === "center" && b.n > 1 && b.edge.every((q) => Math.abs(q[0] - b.x) < 2.5)) b.align = "left"; if (b.align === "left" && e.length > 1 && e.every((q) => Math.abs(q[1] - e[0][1]) < 1.5)) b.align = "justify"; delete b.edge; }
  // Depth of nested list items.
  let xs = []; for (const b of res) if (b.bullet) { while (xs.length && b.x < xs[xs.length - 1] - 5) xs.pop(); if (!xs.length || b.x > xs[xs.length - 1] + 5) xs.push(b.x); b.level = xs.length - 1; } else if (b.type !== "p" || b.x < (xs[0] ?? 0) + 3) xs = [];
  return res;
}
export const turned = (pg, by) => (by ? new Proxy(pg, { get: (o, k) => { if (k === "getViewport") return (q) => o.getViewport({ ...q, rotation: (o.getViewport({ scale: 1 }).rotation + by + 360) % 360 }); const x = o[k]; return typeof x === "function" ? x.bind(o) : x; } }) : pg);
/** Text that is only noise: glyphs without a meaning, or Indian letters mixed with stray signs. */
function garbage(s) {
  s = s.replace(/\s/g, ""); if (s.length < 12) return false;
  const bad = (s.match(/[\uFFFD\uE000-\uF8FF\u0000-\u001f\u007f-\u009f]/g) || []).length, ind = (s.match(/[\u0900-\u0DFF]/g) || []).length, odd = (s.match(/[\u0900-\u0DFF][!"#$%&*+<=>@^~]/g) || []).length;
  return bad > s.length * 0.3 || (ind > 20 && odd > ind * 0.03);
}
/** Straight lines in a scan. They are taken out of the picture, because the OCR trips over them. */
export function scanRules(c) {
  const g = c.getContext("2d"), W = c.width, H = c.height, im = g.getImageData(0, 0, W, H), px = new Uint8Array(W * H), d = im.data, k = c.scale, long = Math.round(26 * k), h = [], v = [];
  const lum = (i) => d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11; let sum = 0, cnt = 0; for (let i = 0; i < px.length; i += 97) { sum += lum(i); cnt++; } const lim = Math.min(185, (sum / cnt) * 0.78);
  for (let i = 0; i < px.length; i++) px[i] = lum(i) < lim ? 1 : 0;
  const scan = (n, len, at, res, min) => {
    let open = [];
    for (let a = 0; a < n; a++) {
      const runs = []; let s = -1, gap = 0;
      for (let b = 0; b <= len; b++) { const on = b < len && px[at(a, b)]; if (on) { if (s < 0) s = b; gap = 0; } else if (s >= 0 && (++gap > 2 || b === len)) { const e = b - gap + 1; if (e - s >= min) runs.push([s, e]); s = -1; gap = 0; } }
      const next = [];
      for (const [s, e] of runs) { const o = open.find((q) => q.last >= a - 2 && s < q.b + 3 && e > q.a - 3); if (o) { o.a = Math.min(o.a, s); o.b = Math.max(o.b, e); o.last = a; if (!next.includes(o)) next.push(o); } else { const q = { p0: a, a: s, b: e, last: a }; res.push(q); next.push(q); } }
      open = open.filter((q) => q.last >= a - 2 && !next.includes(q)).concat(next);
    }
  };
  scan(H, W, (a, b) => a * W + b, h, long); scan(W, H, (a, b) => b * W + a, v, Math.round(11 * k));
  // The line along the top of Hindi and Bengali words is part of the letters, and so is the one at the foot of Arabic words: ink hangs from it or stands on it all along. A real line has little beside it.
  const hung = (q) => { const m = Math.max(3, Math.round(k)); if (q.b - q.a > W * 0.45) return false; return [q.last + m, q.p0 - m].some((y) => { let n = 0; if (y >= 0 && y < H) for (let x = q.a; x < q.b; x++) n += px[y * W + x]; return n > (q.b - q.a) * 0.12; }); };
  const thin = (l) => l.filter((q) => { const t = q.last - q.p0 + 1; return t < 4.5 * k && q.b - q.a > t * 6; }), hs = thin(h).filter((q) => !hung(q)), near = (x, y) => hs.some((q) => x > q.a - 2 * k && x < q.b + 2 * k && y > q.p0 - 2 * k && y < q.last + 2 * k), vs = thin(v).filter((q) => q.b - q.a >= long || (near(q.p0, q.a) && near(q.p0, q.b)));
  g.fillStyle = "#fff"; for (const q of hs) g.fillRect(q.a - 1, q.p0 - 1, q.b - q.a + 2, q.last - q.p0 + 3); for (const q of vs) g.fillRect(q.p0 - 1, q.a - 1, q.last - q.p0 + 3, q.b - q.a + 2);
  const to = (q) => ({ p: (q.p0 + q.last + 1) / 2 / k, a: q.a / k, b: q.b / k }); return { h: hs.map(to), v: vs.map(to) };
}
let shared = null;
/** One text reader for the whole tab, kept while it is in use and let go after a quiet minute. */
const dropOcr = () => { const s = shared; shared = null; s?.w.then((w) => w.terminate(), () => {}); };
async function sharedOcr(langs, onProgress) {
  langs = langOrder(langs);
  if (shared?.langs !== langs) { const old = shared; shared = { langs, w: ocr(langs, (p) => shared?.tell?.(p)) }; old?.w.then((w) => w.terminate(), () => {}); shared.w.catch(() => (shared = null)); }
  onStop(dropOcr); const s = shared; s.tell = onProgress; restOcr(s); return s.w;
}
const restOcr = (s) => { clearTimeout(s.t); s.t = setTimeout(() => { if (shared === s && !s.busy) { shared = null; s.w.then((w) => w.terminate()); } }, 60000); };
async function ocrPage(pg, w, scale = /ara/.test(w.langs || "") ? 300 / 72 : 2.8) {
  const c = await render(pg, { scale, max: 14e6 }), k = c.scale, vp = pg.getViewport({ scale: 1 }), { data, rule } = await (await import("./readable.js")).readWhole(c, w); c.width = c.height = 0;
  const yen = /chi_sim|jpn/.test(w.langs || ""); (data.blocks || []).forEach((b) => b.paragraphs.forEach((p) => p.lines.forEach((l) => apart(l.words.map((x) => x.bbox), l.words.map((x) => x.text)))));
  const lines = (data.blocks || []).flatMap((b) => b.paragraphs.flatMap((p) => p.lines)).map((l) => ({ l, ws: wordsOf(l).map((x) => ({ ...x, text: undirected(yen ? x.text : x.text.replace(/¥(?=\s?[\d-])/g, "₹")).replace(/^[|\[\]]+(?=.)|(?<=.)[|\[\]]+$/g, "").trim() })).filter((x) => x.text && (x.confidence > 40 || /[\p{L}\p{N}₹]/u.test(x.text)) && !/^[|_~]+$/.test(x.text)) })).filter((x) => { const q = x.ws.filter((y) => /[\p{L}\p{N}]/u.test(y.text)); return q.length && q.reduce((n, y) => n + y.confidence, 0) / q.length > 28; });
  for (const { ws } of lines) if (ws.length > 1 && /^[«*¢°+»©®]$/.test(ws[0].text)) ws[0].text = "•";
  // A page laid slightly askew: straighten it, or lines and columns fall apart.
  const sl = lines.filter(({ l }) => l.baseline.x1 - l.baseline.x0 > c.width * 0.2 + 150).map(({ l }) => (l.baseline.y1 - l.baseline.y0) / (l.baseline.x1 - l.baseline.x0)).filter((q) => Math.abs(q) < 0.1).sort((a, b) => a - b), tilt = sl.length ? sl[sl.length >> 1] : 0, X = vp.width / 2, Y = vp.height / 2;
  const res = [], sizes = {}; let sure = 0;
  for (const { l, ws } of lines) {
    const hs = ws.map((x) => x.bbox.y1 - x.bbox.y0).sort((a, b) => a - b), ra = l.rowAttributes, run = Math.max(1, l.baseline.x1 - l.baseline.x0), said = ws.map((x) => x.text).join(""), wide = Math.max(...ws.map((x) => x.bbox.x1)) - Math.min(...ws.map((x) => x.bbox.x0)),
      // The row height the reader gives is far off for Arabic, Chinese, Japanese and Korean. There the ink tells the size.
      ink = hasRtl(said) ? (Math.max(...ws.map((x) => x.bbox.y1)) - Math.min(...ws.map((x) => x.bbox.y0)) - Math.abs(tilt) * wide) / 1.22 : breadth(said) > said.length ? Math.min(hs[hs.length >> 1], l.bbox.y1 - l.bbox.y0) * 1.06 : 0, raw = Math.max(4, (ink || (ra?.rowHeight > 4 ? ra.rowHeight * 1.06 : hs[hs.length >> 1] * 1.3)) / k), sp = Math.abs((l.baseline.y1 - l.baseline.y0) / run) < 0.12 ? (l.baseline.y1 - l.baseline.y0) / run : tilt, m = (Math.min(ws[0].bbox.x0, ws[ws.length - 1].bbox.x0) + Math.max(ws[0].bbox.x1, ws[ws.length - 1].bbox.x1)) / 2, y = (l.baseline.y0 + (m - l.baseline.x0) * sp) / k - tilt * (m / k - X);
    for (const x of ws) { sure += x.confidence * x.text.length; res.push({ s: x.text, x: x.bbox.x0 / k + tilt * (x.bbox.y0 / k - Y), y, w: (x.bbox.x1 - x.bbox.x0) / k, size: raw, ang: 0, eol: x === ws[ws.length - 1], bold: false, italic: false, fam: "sans", color: "#000000", conf: Math.round(x.confidence), at: [x.bbox.x0, x.bbox.y0, x.bbox.x1, x.bbox.y1].map((v) => v / k), seq: res.length }); }
    const r = Math.round(raw); sizes[r] = (sizes[r] || 0) + ws.reduce((n, x) => n + x.text.length, 0);
  }
  // Measured heights wobble from line to line: those near the usual size take it.
  const body = +(Object.entries(sizes).sort((a, b) => b[1] - a[1])[0]?.[0] || 11); for (const i of res) i.size = i.size > body * 0.62 && i.size < body * 1.26 ? body : Math.round(i.size);
  return { items: res, sure, chars: res.reduce((n, i) => n + i.s.length, 0), wide: res.reduce((n, i) => n + breadth(i.s), 0), h: rule.h.map((q) => ({ p: q.p - tilt * ((q.a + q.b) / 2 - X), a: q.a, b: q.b })), v: rule.v.map((q) => ({ p: q.p + tilt * ((q.a + q.b) / 2 - Y), a: q.a, b: q.b })) };
}
/** Lines of writing leave stripes: do they run up the page? */
async function sideways(pg) {
  const c = await render(pg, { width: 500 }), { width: W, height: H } = c, d = c.getContext("2d").getImageData(0, 0, W, H).data, r = new Float64Array(H), q = new Float64Array(W); c.width = c.height = 0;
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i += 4) { const v = 255 - d[i + 1]; r[y] += v; q[x] += v; }
  const rough = (a, n) => { let s = 0; for (let i = 2; i < a.length - 2; i++) s += Math.abs(a[i] * 2 - a[i - 2] - a[i + 2]); return s / n / a.length; };
  return rough(q, H) > rough(r, W) * 1.5;
}
/**
 * Words of a page whatever it is made of. ocr: "auto" (only pages without usable text), "always" or "off"; langs: "eng", "hin+eng" ...
 * -> {items, w, h, scanned, needs, page, draw}: items as from items(), those read by OCR also with conf and at: [x0, y0, x1, y1] on the page as it lies; scanned = read by OCR; needs = a scan that was left unread (ocr off); page = the page turned upright, to be used for drawing.
 * worker: from ocr(); without one a shared worker is used and closed by itself.
 */
export async function readPage(pg, { ocr: how = "auto", langs = "eng", worker, onProgress, all } = {}) {
  pg = await upright(pg);
  const draw = await drawn(pg), got = await items(pg, { fontsInfo: true, draw, all }), txt = got.items.map((i) => i.s).join(""), n = breadth(txt.replace(/\s/g, "")), A = got.w * got.h, cover = Math.max(0, ...draw.pics.map((p) => ((p.x2 - p.x) * (p.y2 - p.y)) / A), draw.pics.reduce((s, p) => s + (p.x2 - p.x) * (p.y2 - p.y), 0) / A), junk = garbage(txt);
  const scan = junk || (n < 4 && (cover > 0.2 || draw.shapes.length > 30)) || (n < 120 && cover > 0.55), base = { ...got, scanned: false, needs: false, page: pg, draw };
  if (how === "off" || (how === "auto" && !scan)) return { ...base, needs: scan && (junk || n < 4) };
  if (langs === "eng" && junk && /[\u0900-\u097F]/.test(txt)) langs = "hin+eng";
  const w = worker || (await sharedOcr(langs, onProgress)); if (!worker) shared.busy = true;
  try {
    let by0 = (await sideways(pg)) ? 90 : 0, page = turned(pg, by0), r = await ocrPage(page, w), avg = (q) => q.sure / Math.max(1, q.chars);
    if (r.wide < 12 || avg(r) < 62) { // Perhaps the paper lay sideways or upside down.
      let best = { by: by0, score: r.sure * avg(r) }; for (const by of by0 ? [270, 0] : [180, 90, 270]) { const q = await ocrPage(turned(pg, by), w, 1.8), score = q.sure * avg(q); if (score > best.score * 1.3 && avg(q) > 50) best = { by, score }; if (best.by !== by0 && avg(q) > 75) break; }
      if (best.by !== by0) { page = turned(pg, best.by); r = await ocrPage(page, w); }
    }
    if (!junk && how === "auto" && r.wide < n * 1.3) return base;
    if (!r.chars) return { ...base, needs: false };
    const vp = page.getViewport({ scale: 1 }), small = page === pg ? draw.pics.filter((p) => (p.x2 - p.x) * (p.y2 - p.y) < A * 0.3) : [];
    return { items: r.items, w: vp.width, h: vp.height, scanned: true, needs: false, page, draw: { h: r.h, v: r.v, shapes: [], pics: small, ink: [], w: vp.width, h_: vp.height } };
  } finally { if (!worker && shared) { shared.busy = false; restOcr(shared); } }
}
/** Page -> blocks in reading order: headings, paragraphs, list items, tables and pictures ({pics:true}). its/draw may be given (from readPage, or with repeated lines taken out); with ocr, langs ... scans are read too. */
export async function blocks(pg, { its, draw, pics = false, mirrored = false, ...o } = {}) {
  let scanned = false;
  if (!its && o.ocr) ({ items: its, draw, page: pg, scanned } = await readPage(pg, o)); else if (!its && !draw) pg = await upright(pg);
  let d = draw || (await drawn(pg)); const vp = pg.getViewport({ scale: 1 }), w = vp.width, h = vp.height;
  its ||= (await items(pg, { fontsInfo: true, draw: d })).items; const real = its, rtl = !mirrored && isRtl(its.map((i) => i.s).join(" ")); if (rtl) [its, d] = mirror(its, d, w);
  const { tables, hs } = ruled(its, d), art = artOf(its, d, tables).filter((a) => pics || a.words), used = new Set();
  for (const t of tables) { for (const i of t.its) used.add(i); delete t.its; }
  for (const a of art) { if (pics) for (const i of a.words || []) used.add(i); if (a.words) a.words = true; }
  const free = its.filter((i) => !used.has(i)), sizes = {}; for (const i of its) if (i.s.trim()) sizes[i.size.toFixed(1)] = (sizes[i.size.toFixed(1)] || 0) + i.s.length;
  const body = +(Object.entries(sizes).sort((a, b) => b[1] - a[1])[0]?.[0] || 11);
  const up = free.filter((i) => !i.ang && i.s.trim()), ext = [Math.min(...up.map((i) => i.x), ...tables.map((t) => t.x)), Math.max(...up.map((i) => i.x + i.w), ...tables.map((t) => t.x2))];
  const dots = d.shapes.filter((s) => { const a = s.x2 - s.x, b = s.y2 - s.y; return a > 1 && a < 7 && Math.abs(a - b) < 1 && a < body * 0.7; });
  const res = regions(free.filter((i) => !i.ang && i.s.trim()), [...tables, ...(pics ? art : [])], 0, w).flatMap((g) => linear(g.its, g.atoms, { w, body, hs, dots, ext: g.col ? null : ext }).map((b) => (g.col ? { ...b, col: true } : b)));
  // Text that runs up, down or upside down comes last.
  const side = {}; for (const i of free) if (i.ang && i.s.trim()) (side[i.ang] ||= []).push(i);
  for (const a in side) {
    const t = (-a * Math.PI) / 180, c = Math.cos(t), s = Math.sin(t), o = side[a].map((i) => ({ ...i, ang: 0, x: i.x * c - i.y * s, y: i.x * s + i.y * c }));
    for (const b of linear(o, [], { w: 1e4, body, hs: [] })) res.push({ ...b, turned: +a, align: "left", x: 40, x2: w - 40, y: h, y2: h });
  }
  for (const b of res) if (b.runs) b.text = strip(b).replace(/ {2,}/g, " ").trim();
  if (rtl) unmirror(res, w); return { blocks: res, w, h, body, items: real, scanned, page: pg };
}
export async function pageText(pg, layout, o = {}) {
  if (layout) {
    if (!o.its && o.ocr) { const r = await readPage(pg, o); o = { its: r.items }; pg = r.page; }
    const { items: its, w } = o.its ? { items: o.its, w: pg.getViewport({ scale: 1 }).width } : await items(pg, { fontsInfo: true }); const rs = rows(its, 0.9); let last = 0;
    const cw = its.filter((i) => !i.ang && i.s.trim().length > 3).map((i) => i.w / breadth(i.s)).sort((a, b) => a - b), u = Math.max(w / 160, cw[cw.length >> 1] || w / 110), x0 = Math.min(...rs.map((r) => r.segs[0].x));
    return rs.map((r) => { let s = ""; for (const g of r.segs) s += " ".repeat(Math.max(s ? 2 : 0, Math.round((g.x - x0) / u) - breadth(s))) + g.text.trim(); const gap = last && r.y - last > r.size * 2 ? "\n" : ""; last = r.y; return gap + s; }).join("\n");
  }
  const { blocks: b } = await blocks(pg, o);
  return b.filter((x) => x.type !== "pic").map((x, i, a) => (x.type === "table" ? x.rows.map((r) => r.join("\t")).join("\n") : x.text) + (x.bullet && a[i + 1]?.bullet ? "\n" : "\n\n")).join("").trim();
}
/** Text of every page. o as for readPage: {ocr: "auto", langs: "hin+eng"} reads scans as well. */
export async function allText(bytes, progress, o = {}) {
  const d = await openJs(bytes), res = [];
  for (let i = 1; i <= d.numPages; i++) { const p = await d.getPage(i), t = `Reading page ${i} of ${d.numPages}`; progress?.((i - 1) / d.numPages, t); res.push(await pageText(p, false, { ...o, onProgress: (x) => progress?.((i - 1 + x) / d.numPages, t + " (OCR)") })); p.cleanup(); progress?.(i / d.numPages, t); }
  await d.loadingTask.destroy();
  return res;
}

/* ---------- OCR ---------- */
/** Fetches language files before the engine asks for them: it would wait for ever for one that did not load. The browser keeps them, so the engine gets them from there. */
const got = new Set(), READER = "the reader";
/** Relaxed SIMD: the reader has one program for browsers that know it and one for the others. */
export const RELAXED = (() => { try { return WebAssembly.validate(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0, 1, 5, 1, 96, 0, 1, 123, 3, 2, 1, 0, 10, 15, 1, 13, 0, 65, 0, 253, 15, 65, 0, 253, 15, 253, 128, 2, 11])); } catch { return false; } })();
/** The program goes along the first time, so that what is said is the size of it all. */
export async function langFiles(langs) {
  const prog = window.Tesseract ? [] : ["tesseract.min.js", "worker.min.js", `core/tesseract-core-${RELAXED ? "relaxed" : ""}simd-lstm.wasm.js`].map((f) => fetchPart(`${V}tesseract/${f}`, READER).catch(() => { throw new UserError("The text reader did not load. Check your connection."); }));
  await Promise.all([...prog, ...langs.split("+").filter((l) => !got.has(l)).map(async (l) => { try { await fetchPart(`${V}tesseract/lang/${l}.traineddata.gz`, READER); got.add(l); } catch { throw new UserError(`The reading file for ${langName(l)} did not load. Check your connection and try again.`); } })]);
}
/** Is the reading file of this language on the device already? */
export const hasLang = async (l) => got.has(l) || (await globalThis.caches?.match(`${V}tesseract/lang/${l}.traineddata.gz`).catch(() => null)) != null;
/** A list of languages to choose from. o as for langOptions(). */
export const langSelect = (attrs = {}, o) => el("select", attrs, choices(langOptions(o), langStart(o)));
/** Options for a select: [[value, label, group]]. Those of one group stand together under its name. */
export function choices(list, value) {
  const r = []; let g = null; for (const [v, l, name] of list) { const o = el("option", { value: String(v), selected: String(v) === String(value) }, l); if (!name) r.push(o); else { if (g?.label !== name) r.push((g = el("optgroup", { label: name }))); g.append(o); } } return r;
}
export async function ocr(langs, onProgress) {
  langs = langOrder(langs); await until(langFiles(langs));
  if (!window.Tesseract) await new Promise((r, j) => document.head.append(el("script", { src: V + "tesseract/tesseract.min.js", onload: r, onerror: () => j(new UserError("The text reader did not load. Check your connection.")) })));
  const end = (w) => w.terminate(), w = await until(window.Tesseract.createWorker(langs, 1, { workerPath: V + "tesseract/worker.min.js", corePath: V + "tesseract/core/", langPath: V + "tesseract/lang", workerBlobURL: false, cacheMethod: "none", logger: (m) => m.status === "recognizing text" && !stopping() && onProgress?.(m.progress) }), null, end), read = w.recognize;
  w.terminate = async () => w.worker.terminate(); // its own way forgets the worker, and a page that is just being handed over then fails with an error nobody can catch
  w.recognize = (...a) => until(read(...a), () => end(w)); w.langs = langs; // a stopped job does not wait for the page being read
  return w;
}
/** The words of a line. The reader cuts Korean words into syllables, and only the text of the line says where the spaces are, so those pieces are put together again. */
export function wordsOf(l) {
  if (!/\p{Script=Hangul}/u.test(l.text || "")) return l.words; const o = []; let at = 0;
  for (const w of l.words) {
    const i = l.text.indexOf(w.text, at), p = o.at(-1), near = i >= 0 && !/\s/.test(l.text.slice(at, i)); if (i >= 0) at = i + w.text.length;
    if (p && near) { const a = p.bbox, b = w.bbox, n = p.text.length, m = w.text.length; Object.assign(p, { text: p.text + w.text, confidence: (p.confidence * n + w.confidence * m) / (n + m), bbox: { x0: Math.min(a.x0, b.x0), y0: Math.min(a.y0, b.y0), x1: Math.max(a.x1, b.x1), y1: Math.max(a.y1, b.y1) } }); } else o.push({ ...w, bbox: { ...w.bbox } });
  } return o;
}
/** The reader draws the boxes of Chinese and Japanese words far too wide: each ends where the next begins. */
export function apart(boxes, texts) { if (texts.some(cjk)) for (let i = 1; i < boxes.length; i++) { const a = boxes[i - 1], b = boxes[i]; if (b.x0 > a.x0 + 1 && a.x1 > b.x0) a.x1 = b.x0; } }
/** Tesseract page -> words with boxes in canvas pixels. */
export const ocrWords = (data) => (data.blocks || []).flatMap((b) => b.paragraphs.flatMap((p) => p.lines.flatMap((l) => { const r = wordsOf(l).map((w, i, a) => ({ s: undirected(w.text), ...w.bbox, base: l.baseline, last: i === a.length - 1, line: l.bbox, conf: w.confidence })); apart(r, r.map((w) => w.s)); return r; })));
