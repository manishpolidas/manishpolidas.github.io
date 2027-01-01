// Size, repair, OCR, colour, locks and cleaning.
import { L, $, el, UserError, idle, trouble, stem, plural, size, openJs, openLib, savePdf, gc, render, rows, toBytes, canvasOf, emptyCanvas, items, out, tick, LANGS, langName, sorted, startLangs, keepLang, laidOut, breadth, unspace, langOrder, withDigits, ocr, ocrWords, shape, turned } from "./core.js";
import { runner, handTo, toast } from "./ui.js";
import { fillLooks, dressed, flattenAnnots, pruneFields, pictureOf, onPage, saveBare, readInfo, weigh } from "./ops-pages.js";
import { suggest, keepsake, made, CHANCE } from "./say-pass.js";
import { dayWay } from "./langs.js";

const lib = async () => (gc.P = await L.lib());
const table = (heads, rows) => el("table.t", {}, el("thead", {}, el("tr", {}, heads.map((h) => el("th", { scope: "col" }, h)))), el("tbody", {}, rows.map((r) => el("tr", {}, r.map((c) => el("td", { style: { overflowWrap: "anywhere" } }, c))))));
/** What goes when pages become pictures, said only where there is such a thing. */
async function gone(bytes) {
  const N = gc.P.PDFName.of; let links = 0, boxes = 0; try { for (const p of (await openLib(bytes)).getPages()) for (const r of p.node.Annots()?.asArray() || []) { const t = p.doc.context.lookup(r)?.get?.(N("Subtype")); if (t === N("Link")) links++; else if (t === N("Widget")) boxes++; } } catch {}
  const l = [links && "links", boxes && "form boxes"].filter(Boolean).join(" and "); return l && ` ${l[0].toUpperCase()}${l.slice(1)} no longer work.`;
}
const hex = (b) => [...b].map((x) => x.toString(16).padStart(2, "0")).join("");
const join = (parts) => { const r = new Uint8Array(parts.reduce((a, x) => a + x.length, 0)); let o = 0; for (const p of parts) { r.set(p, o); o += p.length; } return r; };

/* ---------- Streams ---------- */
const pipe = async (b, t) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(t)).arrayBuffer());
const deflate = (b) => pipe(b, new CompressionStream("deflate"));
function filters(d) {
  const P = gc.P, N = P.PDFName.of, C = d.context, f = C.lookup(d.get(N("Filter"))), p = C.lookup(d.get(N("DecodeParms")) || d.get(N("DP")));
  const names = f instanceof P.PDFName ? [f.decodeText()] : f instanceof P.PDFArray ? f.asArray().map((x) => C.lookup(x).decodeText()) : [], parms = p instanceof P.PDFArray ? p.asArray().map((x) => C.lookup(x)) : [p];
  return names.map((n, i) => ({ n, p: parms[i] instanceof P.PDFDict ? parms[i] : null }));
}
const num = (d, k, def) => { const v = d?.context.lookup(d.get(gc.P.PDFName.of(k))); return v instanceof gc.P.PDFNumber ? v.asNumber() : def; };
/** Undo the row filters of PNG and TIFF style streams. */
function unpredict(b, d) {
  const p = num(d, "Predictor", 1); if (p < 2) return b;
  const n = num(d, "Colors", 1), bits = num(d, "BitsPerComponent", 8), cols = num(d, "Columns", 1), bpp = Math.max(1, (n * bits) >> 3), row = (n * bits * cols + 7) >> 3;
  if (p === 2) { if (bits !== 8) throw new Error("predictor"); const r = b.slice(); for (let y = 0; y + row <= r.length; y += row) for (let x = bpp; x < row; x++) r[y + x] += r[y + x - bpp]; return r; }
  const h = Math.ceil(b.length / (row + 1)), r = new Uint8Array(h * row);
  for (let y = 0, s = 0; y < h; y++, s += row + 1) {
    const t = b[s], o = y * row, u = o - row;
    for (let x = 0; x < row; x++) {
      const v = b[s + 1 + x] || 0, a = x >= bpp ? r[o + x - bpp] : 0, up = y ? r[u + x] : 0; let q = 0;
      if (t === 1) q = a; else if (t === 2) q = up; else if (t === 3) q = (a + up) >> 1;
      else if (t === 4) { const c = y && x >= bpp ? r[u + x - bpp] : 0, z = a + up - c, pa = Math.abs(z - a), pb = Math.abs(z - up), pc = Math.abs(z - c); q = pa <= pb && pa <= pc ? a : pb <= pc ? up : c; }
      r[o + x] = v + q;
    }
  }
  return r;
}
/** Decoded bytes of any stream that is not a photo format. */
async function bytesOf(s) {
  const P = gc.P; if (s instanceof P.PDFContentStream) return s.getUnencodedContents();
  if (!(s instanceof P.PDFRawStream)) return s.getContents();
  const f = filters(s.dict); let b;
  if (f.length === 1 && f[0].n === "FlateDecode") try { b = await pipe(s.contents, new DecompressionStream("deflate")); } catch {}
  b ||= P.decodePDFRawStream(s).decode();
  return f.length && f[f.length - 1].p ? unpredict(b, f[f.length - 1].p) : b;
}
async function pageBytes(page) {
  const P = gc.P, c = page.node.Contents(), list = c instanceof P.PDFArray ? c.asArray().map((r) => page.node.context.lookup(r)) : c ? [c] : [], parts = [];
  for (const s of list) if (s instanceof P.PDFStream) try { parts.push(await bytesOf(s), Uint8Array.of(10)); } catch {}
  return join(parts);
}

/* ---------- Reading page content ---------- */
const WS = new Uint8Array(256), DL = new Uint8Array(256);
for (const c of [0, 9, 10, 12, 13, 32]) WS[c] = 1; for (const c of "()<>[]{}/%") DL[c.charCodeAt(0)] = 1;
/** Operators of a content stream: {op, args, from, to}. Names come with their slash; arrays are flattened. */
function* scan(b) {
  let i = 0, args = [], from = -1; const n = b.length;
  while (i < n) {
    const c = b[i]; if (WS[c]) { i++; continue; }
    if (c === 37) { while (i < n && b[i] !== 10 && b[i] !== 13) i++; continue; }
    if (from < 0) from = i;
    if (c === 40) { let d = 0; do { if (b[i] === 92) i++; else if (b[i] === 40) d++; else if (b[i] === 41) d--; i++; } while (d && i < n); args.push(null); continue; }
    if (c === 60) { if (b[i + 1] === 60) i += 2; else { while (i < n && b[i] !== 62) i++; i++; args.push(null); } continue; }
    if (c === 47) { let j = i + 1; while (j < n && !WS[b[j]] && !DL[b[j]]) j++; args.push(String.fromCharCode(...b.subarray(i, j))); i = j; continue; }
    if (DL[c]) { i++; continue; }
    let j = i; while (j < n && !WS[b[j]] && !DL[b[j]]) j++;
    const t = String.fromCharCode(...b.subarray(i, Math.min(j, i + 40))); i = j;
    if (/^[+-]?[\d.]/.test(t)) { args.push(parseFloat(t) || 0); continue; }
    if (t === "true" || t === "false" || t === "null") { args.push(null); continue; }
    if (t === "BI") { // skip a picture written inside the stream
      while (i < n && !(b[i] === 73 && b[i + 1] === 68 && WS[b[i + 2]] && (WS[b[i - 1]] || DL[b[i - 1]]))) i++; i += 3;
      while (i < n && !(b[i] === 69 && b[i + 1] === 73 && WS[b[i - 1]] && (i + 2 >= n || WS[b[i + 2]]) && !b.subarray(i + 2, i + 12).some((x) => x > 127 || (x < 32 && !WS[x])))) i++; i += 2;
    }
    yield { op: t, args, from, to: i }; args = []; from = -1;
  }
}
const mul = (a, b) => [a[0] * b[0] + a[1] * b[2], a[0] * b[1] + a[1] * b[3], a[2] * b[0] + a[3] * b[2], a[2] * b[1] + a[3] * b[3], a[4] * b[0] + a[5] * b[2] + b[4], a[4] * b[1] + a[5] * b[3] + b[5]];
/** Every picture a page paints: fn(ref, stream, matrix). */
async function pictures(doc, page, fn) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, kept = new Map();
  const walk = async (b, res, m, deep) => {
    const st = [], xo = res && C.lookup(res.get(N("XObject")));
    for (const { op, args } of scan(b)) {
      if (op === "q") st.push(m); else if (op === "Q") m = st.pop() || m; else if (op === "cm" && args.length >= 6) m = mul(args.slice(-6), m);
      else if (op === "Do" && xo instanceof P.PDFDict) {
        const ref = xo.get(N(String(args[0]).slice(1))), s = C.lookup(ref); if (!(s instanceof P.PDFStream)) continue;
        const sub = s.dict.get(N("Subtype"));
        if (sub === N("Image")) fn(ref, s, m);
        else if (sub === N("Form") && deep < 8) { if (!kept.has(s)) kept.set(s, await bytesOf(s).catch(() => new Uint8Array())); const M = C.lookup(s.dict.get(N("Matrix"))), r = C.lookup(s.dict.get(N("Resources"))); await walk(kept.get(s), r instanceof P.PDFDict ? r : res, M instanceof P.PDFArray ? mul(M.asArray().map((x) => C.lookup(x).asNumber()), m) : m, deep + 1); }
      }
    }
  };
  await walk(await pageBytes(page), page.node.Resources(), [1, 0, 0, 1, 0, 0], 0);
}
/** Largest printed size of each picture, in points, and its pages. */
async function places(doc, say) {
  const at = new Map(), ps = doc.getPages(); let late = performance.now();
  for (const [i, p] of ps.entries()) { if (performance.now() - late > 40) { say?.(0.02, `Looking for pictures on page ${i + 1} of ${ps.length}`); await tick(); late = performance.now(); } try { await pictures(doc, p, (ref, s, m) => { const k = ref.tag, o = at.get(k) || { w: 0, h: 0, pages: new Set() }; o.w = Math.max(o.w, Math.hypot(m[0], m[1])); o.h = Math.max(o.h, Math.hypot(m[2], m[3])); o.pages.add(i); at.set(k, o); }); } catch (e) { console.warn(e); } }
  return at;
}

/* ---------- Pictures ---------- */
function jpeg(b) {
  if (b[0] !== 255 || b[1] !== 216) return null; let i = 2;
  while (i + 9 < b.length) {
    const m = b[i + 1]; if (b[i] !== 255 || m === 255) { i++; continue; }
    if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xc8 && m !== 0xcc) return { h: (b[i + 5] << 8) | b[i + 6], w: (b[i + 7] << 8) | b[i + 8], n: b[i + 9] };
    i += m === 1 || (m >= 0xd0 && m <= 0xd9) ? 2 : 2 + ((b[i + 2] << 8) | b[i + 3]);
  }
  return null;
}
/** The browser would turn a photo by its EXIF note; a PDF does not. */
function noExif(b) { const keep = [b.subarray(0, 2)]; let i = 2; while (i + 4 < b.length && b[i] === 255 && b[i + 1] !== 0xda) { const n = 2 + ((b[i + 2] << 8) | b[i + 3]); if (b[i + 1] !== 0xe1) keep.push(b.subarray(i, i + n)); i += n; } keep.push(b.subarray(i)); return new Blob(keep, { type: "image/jpeg" }); }
/** Colour space -> {n, idx}; null for the ones a browser cannot show. */
function space(C, cs) {
  const P = gc.P; cs = C.lookup(cs);
  if (cs instanceof P.PDFName) { const n = { DeviceRGB: 3, DeviceGray: 1, DeviceCMYK: 4, CalRGB: 3, CalGray: 1 }[cs.decodeText()]; return n ? { n } : null; }
  if (!(cs instanceof P.PDFArray)) return null;
  const k = C.lookup(cs.get(0))?.decodeText?.();
  if (k === "ICCBased") { const n = num(C.lookup(cs.get(1))?.dict, "N", 0); return [1, 3, 4].includes(n) ? { n } : null; }
  if (k === "CalRGB" || k === "CalGray") return { n: k === "CalRGB" ? 3 : 1 };
  if (/^Device(RGB|Gray|CMYK)$/.test(k)) return space(C, cs.get(0));
  if (k === "Indexed") { const b = space(C, cs.get(1)); return b && b.n < 4 && !b.idx ? { n: b.n, idx: C.lookup(cs.get(3)) } : null; }
  return null;
}
/** A picture inside a PDF -> canvas of its own samples, or a reason it was left alone. */
async function toCanvas(s) {
  const P = gc.P, N = P.PDFName.of, d = s.dict, C = d.context, w = num(d, "Width", 0), h = num(d, "Height", 0), f = filters(d);
  if (C.lookup(d.get(N("ImageMask"))) === P.PDFBool.True) return { skip: "mask" };
  if (C.lookup(d.get(N("Mask"))) instanceof P.PDFArray) return { skip: "key" };
  const sp = space(C, d.get(N("ColorSpace"))), dec = C.lookup(d.get(N("Decode"))), last = f[f.length - 1]?.n;
  if (sp?.n === 4) return { skip: "cmyk" };
  if (dec instanceof P.PDFArray && dec.asArray().some((x, i) => C.lookup(x).asNumber() !== (i % 2 ? (sp?.idx ? 255 : 1) : 0))) return { skip: "decode" };
  if (last === "DCTDecode") {
    let b = s.contents; if (f.length > 1) b = await bytesOf(P.PDFRawStream.of(C.obj({ Filter: f.slice(0, -1).map((x) => x.n) }), b));
    const j = jpeg(b); if (!j || j.n === 4) return { skip: "cmyk" }; if (!sp || sp.idx || sp.n !== j.n) return { skip: "space" };
    const bm = await createImageBitmap(noExif(b), { colorSpaceConversion: "none", premultiplyAlpha: "none" }), c = canvasOf(bm, j.w, j.h); bm.close(); return { c, n: j.n, jpg: true };
  }
  if (last === "JPXDecode") return { skip: "jpx" }; if (last === "JBIG2Decode" || last === "CCITTFaxDecode") return { skip: "bw" };
  if (num(d, "BitsPerComponent", 8) !== 8) return { skip: "bits" };
  if (!sp) return { skip: "space" }; if (w * h > 120e6) return { skip: "big" };
  const b = await bytesOf(s), n = sp.idx ? 1 : sp.n; if (b.length < w * h * n) return { skip: "short" };
  const im = new ImageData(w, h), q = im.data, pal = sp.idx && (sp.idx instanceof P.PDFStream ? await bytesOf(sp.idx) : sp.idx.asBytes()), rgb = sp.n > 1;
  for (let i = 0, j = 0, k = 0; i < w * h; i++, j += 4, k += n) {
    if (pal) { const p = b[k] * sp.n; q[j] = pal[p]; q[j + 1] = pal[rgb ? p + 1 : p]; q[j + 2] = pal[rgb ? p + 2 : p]; }
    else { q[j] = b[k]; q[j + 1] = b[rgb ? k + 1 : k]; q[j + 2] = b[rgb ? k + 2 : k]; }
    q[j + 3] = 255;
  }
  const c = emptyCanvas(w, h); if (c.width < w) { const bm = await createImageBitmap(im); c.getContext("2d").drawImage(bm, 0, 0, c.width, c.height); bm.close(); } else c.getContext("2d").putImageData(im, 0, 0);
  return { c, n: sp.n, idx: !!pal };
}
/** New image stream that keeps the rest of the old one's dictionary. */
function imageLike(s, bytes, w, h, filter, cs) {
  const P = gc.P, N = P.PDFName.of, d = s.dict.clone(); for (const k of ["Filter", "DecodeParms", "DP", "Length", "Decode"]) d.delete(N(k));
  d.set(N("Width"), P.PDFNumber.of(w)); d.set(N("Height"), P.PDFNumber.of(h)); d.set(N("BitsPerComponent"), P.PDFNumber.of(8)); d.set(N("Filter"), N(filter)); if (cs) d.set(N("ColorSpace"), N(cs));
  return P.PDFRawStream.of(d, bytes);
}
const shrink = (c, k) => { if (k >= 1) return c; const o = el("canvas"); o.width = Math.max(1, Math.round(c.width * k)); o.height = Math.max(1, Math.round(c.height * k)); const g = o.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, o.width, o.height); return o; };
/** One grey byte for each pixel. */
const greyBytes = (c) => { const px = c.getContext("2d").getImageData(0, 0, c.width, c.height).data, g = new Uint8Array(c.width * c.height); for (let j = 0; j < g.length; j++) g[j] = px[j * 4]; return g; };
const WHY = { cmyk: "print colours (CMYK)", jpx: "JPEG 2000", key: "colour-key transparency", format: "a rare format", space: "special colours", decode: "special colours" };
/** Recompress the pictures of doc in place. */
async function squeezePics(doc, at, { dpi, q }, progress) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, all = C.enumerateIndirectObjects().filter(([, o]) => o instanceof P.PDFRawStream && o.dict.get(N("Subtype")) === N("Image")), masks = new Map(), why = {}; let done = 0;
  for (const [r, s] of all) { const m = s.dict.get(N("SMask")); if (m instanceof P.PDFRef) masks.set(m.tag, r.tag); }
  for (const [i, [ref, s]] of all.entries()) {
    progress?.(i / all.length, `Picture ${i + 1} of ${all.length}`);
    const old = s.contents.length, soft = masks.has(ref.tag), pl = at.get(masks.get(ref.tag) || ref.tag) || { w: 595, h: 842 }; if (old < 3000) continue;
    try {
      const w = num(s.dict, "Width", 0), h = num(s.dict, "Height", 0), now = Math.min(w / (pl.w / 72 || 1), h / (pl.h / 72 || 1)), k = now > dpi * 1.15 ? Math.min(1, Math.max(dpi / now, 24 / Math.min(w, h))) : 1;
      if (soft && (k >= 1 || s.dict.has(N("Matte")) || filters(s.dict).some((f) => f.n === "DCTDecode"))) continue;
      const t = await toCanvas(s); if (t.skip) { if (!soft) why[t.skip] = (why[t.skip] || 0) + 1; continue; }
      const c = shrink(t.c, (w * k) / t.c.width);
      if (soft) { const b = await deflate(greyBytes(c)); if (b.length < old * 0.95) C.assign(ref, imageLike(s, b, c.width, c.height, "FlateDecode", "DeviceGray")); }
      else { const b = await toBytes(c, "image/jpeg", q); if (b.length < old * 0.93) { C.assign(ref, imageLike(s, b, c.width, c.height, "DCTDecode", t.n === 3 && !t.idx ? null : "DeviceRGB")); done++; } }
      t.c.width = c.width = 0;
    } catch (e) { console.warn("picture", e); why.format = (why.format || 0) + 1; }
    if (i % 4 === 0) await tick();
  }
  return { done, why };
}
/** Savings that change nothing you see: tighter streams, doubles merged, editor leftovers dropped. */
async function tidy(doc, say) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, seen = new Map(), swap = new Map(), PLAIN = ["FlateDecode", "LZWDecode", "ASCII85Decode", "ASCIIHexDecode", "RunLengthDecode"];
  for (const p of doc.getPages()) for (const k of ["Thumb", "PieceInfo"]) p.node.delete(N(k)); doc.catalog.delete(N("PieceInfo"));
  const objs = C.enumerateIndirectObjects(); let nth = 0, at = performance.now();
  for (const [ref, s] of objs) {
    nth++; if (say && performance.now() - at > 200) { say(nth / objs.length); await tick(); at = performance.now(); }
    const type = s?.dict?.get?.(N("Type")); if (!(s instanceof P.PDFRawStream) || type === N("ObjStm") || type === N("XRef")) continue;
    let v = s; const f = filters(s.dict), n = s.contents.length;
    if (n > 60 && n < 3e7 && type !== N("Metadata") && f.every((x) => PLAIN.includes(x.n)) && !f[0]?.p) try {
      const b = await deflate(await bytesOf(s)); if (b.length < n * 0.98) { s.dict.delete(N("DecodeParms")); s.dict.set(N("Filter"), N("FlateDecode")); v = P.PDFRawStream.of(s.dict, b); C.assign(ref, v); }
    } catch {}
    const b = v.contents; let h = 5381; for (let i = 0, st = Math.max(1, b.length >> 12); i < b.length; i += st) h = ((h * 33) ^ b[i]) >>> 0;
    v.dict.delete(N("Length")); const key = `${b.length}:${h}:${v.dict}`, o = seen.get(key);
    if (!o) seen.set(key, { ref, b }); else if (o.b.every((x, i) => x === b[i])) swap.set(ref.tag, o.ref);
  }
  if (!swap.size) return;
  const fix = (o) => { const each = (v, set) => (v instanceof P.PDFRef ? swap.has(v.tag) && set(swap.get(v.tag)) : fix(v)); if (o instanceof P.PDFDict) for (const [k, v] of o.entries()) each(v, (r) => o.set(k, r)); else if (o instanceof P.PDFArray) o.asArray().forEach((v, i) => each(v, (r) => o.set(i, r))); else if (o?.dict) fix(o.dict); };
  for (const [, o] of C.enumerateIndirectObjects()) fix(o);
}
/** Every page as one JPEG. edit(canvas, doc, page, index) may repaint it first. */
export async function raster(bytes, { dpi, q }, progress, edit) {
  await lib(); const doc = await openLib(bytes), js = await openJs(bytes), ps = doc.getPages(), n = ps.length;
  for (let i = 0; i < n; i++) { const pg = await js.getPage(i + 1), v = pg.getViewport({ scale: 1 }); let c = await render(pg, { scale: dpi / 72 }); if (edit) c = await edit(c, doc, ps[i], i); await pictureOf(doc, ps[i], await toBytes(c, "image/jpeg", q), v.width, v.height); c.width = 0; pg.cleanup(); progress?.((i + 1) / n, `Page ${i + 1} of ${n}`); }
  await js.loadingTask.destroy(); pruneFields(doc);
  return doc;
}

/* ---------- Compress ---------- */
export const LEVEL = { light: { dpi: 220, q: 0.85 }, balanced: { dpi: 150, q: 0.7 }, strong: { dpi: 100, q: 0.5 } };
const ladder = (a) => a.map(([dpi, q]) => ({ dpi, q }));
const STEPS = ladder([[220, 0.85], [180, 0.78], [150, 0.7], [130, 0.62], [115, 0.55], [100, 0.5], [90, 0.43], [80, 0.37], [72, 0.31], [60, 0.27], [50, 0.22], [40, 0.18], [30, 0.12]]);
export const FLAT = ladder([[170, 0.6], [150, 0.5], [130, 0.45], [110, 0.4], [96, 0.35], [84, 0.3], [72, 0.25], [60, 0.2], [50, 0.15], [40, 0.1]]);
export async function smaller(bytes, set, progress) { await lib(); const d = await openLib(bytes); let r = { done: 0, why: {} }; if (set && d.context.enumerateIndirectObjects().some(([, o]) => o instanceof gc.P.PDFRawStream && o.dict.get(gc.P.PDFName.of("Subtype")) === gc.P.PDFName.of("Image"))) r = await squeezePics(d, await places(d, progress), set, progress); await tidy(d, progress && ((p) => progress(p, `Making it smaller, ${Math.round(p * 100)}%`))); progress?.(0.99, "Writing the file"); await tick(); return { ...r, bytes: await savePdf(d) }; }
/** Gentlest step that fits the limit, found by halving. */
async function search(steps, limit, make, progress) {
  let lo = 0, hi = steps.length - 1, best = null, least = null, k = 0; const tries = Math.ceil(Math.log2(steps.length + 1));
  while (lo <= hi) { const mid = (lo + hi) >> 1, r = await make(steps[mid], (p, t) => progress(Math.min(0.97, (k + p) / tries), `Try ${k + 1}: ${t}`)); k++; r.step = steps[mid]; if (!least || r.bytes.length < least.bytes.length) least = r; if (r.bytes.length <= limit) { best = r; hi = mid - 1; } else lo = mid + 1; }
  return { best, least };
}
/** Bytes in the units of a limit: 1 KB is 1,000 bytes. up: rounded up, so that a file over the limit never reads as the limit itself. */
export const dec = (n, up) => { const [u, w] = n < 1e3 ? [1, "bytes"] : n < 999950 ? [1e3, "KB"] : [1e6, "MB"], k = u === 1 ? 1 : u === 1e6 && n < 1e8 ? 100 : n < 1e5 || up ? 10 : 1; return `${((up ? Math.ceil((n / u) * k - 1e-9) : Math.round((n / u) * k)) / k).toLocaleString()} ${w}`; };
const leftNote = (r) => { const k = Object.entries(r.why || {}).filter(([w]) => WHY[w]); return k.length ? ` ${plural(k.reduce((a, [, n]) => a + n, 0), "picture")} left as before (${[...new Set(k.map(([w]) => WHY[w]))].join(", ")}).` : ""; };
/** Below this many dpi small letters may be lost. */
export const SOFT = 72;
const compress = {
  each: true, saves: true, action: "Compress PDF",
  opts: [
    { id: "mode", label: "How much", type: "select", options: [["balanced", "Balanced"], ["light", "Light, best quality"], ["strong", "Strong"], ["target", "To a size I choose"], ["pictures", "Turn pages into pictures"]], hint: "Text stays sharp and selectable in all but the last. Only the pictures inside get smaller." },
    { id: "size", label: "Largest size", type: "number", def: 200, min: 0.01, step: "any", show: (o) => o.mode === "target" }, { id: "unit", label: "Unit", type: "select", options: [["KB", "KB"], ["MB", "MB"]], show: (o) => o.mode === "target" },
    { id: "raster", label: "If needed, turn pages into pictures", hint: "Used only when nothing gentler reaches the size. Text can then no longer be selected.", type: "check", def: true, show: (o) => o.mode === "target" },
    { id: "dpi", label: "Sharpness", type: "select", def: "120", options: [["170", "170 dpi, sharp"], ["120", "120 dpi, normal"], ["84", "84 dpi, small"]], show: (o) => o.mode === "pictures" }, { id: "q", label: "Picture quality", type: "range", def: 50, min: 10, max: 95, step: 5, unit: "%", show: (o) => o.mode === "pictures" },
  ],
  /** Option values that aim for a file of at most this many bytes. */
  target: (bytes) => ({ mode: "target", size: bytes / 1000, unit: "KB", raster: true }),
  mount(root, tool) {
    const m = /^\s*([\d.]+)\s*(kb|mb)/i.exec($("#tool")?.dataset.preset || ""), set = m && { mode: "target", size: +m[1], unit: m[2].toUpperCase() };
    return runner(root, set ? { ...compress, opts: compress.opts.map((o) => (o.id in set ? { ...o, def: set[o.id] } : o)) } : compress, tool);
  },
  async run({ file, opts: o, progress, of = 1 }) {
    await lib(); const src = file.bytes, was = src.length, name = `${stem(file.name)}-compressed.pdf`, done = (b, note, how) => ({ outs: [out(name, b, { note: b.length < was ? `${size(was)} → ${size(b.length)}` : "" })], note, fact: { was, got: b.length, how } }); // how: the step its pictures went through, flat for pages that became pictures
    if (o.mode === "target") {
      // 1 KB is counted as 1,000 bytes, so the result passes upload limits whichever way they count.
      const v = o.size || 200, want = Math.floor(v * (o.unit === "MB" ? 1e6 : 1e3)), label = `${+v.toFixed(2)} ${o.unit}`; const aim = (x) => { Object.assign(x.fact, { want, label }); if (x.fact.got > want) Object.assign(x.outs[0], { said: dec(x.fact.got, true), note: "still too big" }); return x; }; if (was <= want) return aim(done(src, `The file is already under ${label}, so it is unchanged.`));
      progress(0.03, "Looking at the file"); const plain = await smaller(src, null, (p, t) => progress(0.03 + p * 0.1, t)); if (plain.bytes.length <= want) return aim(done(plain.bytes, `Under ${label} without touching a single picture.`));
      const { best, least } = await search(STEPS, want, (s, p) => smaller(src, s, p), (p, t) => progress(p * 0.6, t)); if (best) return aim(done(best.bytes, `Under ${label} with text kept. Pictures are at most ${best.step.dpi} dpi.${best.step.dpi < 80 && best.step.dpi >= SOFT ? " They will look soft: check small print in them." : ""}${leftNote(best)}`, best.step));
      let low = least, how = least.step; if (plain.bytes.length < low.bytes.length) low = plain, how = null;
      if (o.raster) { const r = await search(FLAT, want, async (s, p) => ({ bytes: await savePdf(await raster(src, s, p)) }), (p, t) => progress(0.6 + p * 0.4, t)); if (r.best) return aim(done(r.best.bytes, `Under ${label}, but only by turning the pages into pictures at ${r.best.step.dpi} dpi. Text can no longer be selected.${await gone(src)}${r.best.step.dpi < 80 && r.best.step.dpi >= SOFT ? " Check that it can still be read." : ""}`, { ...r.best.step, flat: true })); if (r.least.bytes.length < low.bytes.length) low = r.least, how = { ...low.step, flat: true }; }
      const b = low.bytes.length < was ? low.bytes : src;
      return aim(done(b, of > 1 ? `Still too big, ${dec(b.length, true)}.` : `${label} could not be reached. The smallest possible here is ${dec(b.length, true)}.${o.raster ? " Split the PDF or remove pages to go lower." : " Allow pages to become pictures, split the PDF or remove pages to go lower."}`, b === src ? null : how));
    }
    if (o.mode === "pictures") { const b = await savePdf(await raster(src, { dpi: +o.dpi || 120, q: (o.q || 50) / 100 }, progress)); return b.length < was ? done(b, `Every page is now a picture, so text cannot be selected or searched. OCR can bring that back.${await gone(src)}`, { dpi: +o.dpi || 120, q: (o.q || 50) / 100, flat: true }) : done(src, "Pictures of the pages would be larger than the file itself, so you get it back unchanged. Try Balanced instead."); }
    const r = await smaller(src, LEVEL[o.mode] || LEVEL.balanced, progress);
    if (r.bytes.length >= was) return done(src, `This PDF is already as small as this setting can make it, so you get it back unchanged.${leftNote(r)}`);
    return done(r.bytes, `${r.done ? `${plural(r.done, "picture")} made smaller, text kept.` : "No picture could be made smaller. The gain comes from tidier storage."}${leftNote(r)}`, LEVEL[o.mode] || LEVEL.balanced);
  },
  /** Under the result: a limit that was missed is said first, and still-big.js says why. done: [{file, r: what run() gave, opts}], again(): shows the result anew after one of them was changed. */
  after(done, again) {
    const over = (d) => d.r.fact.want && d.r.fact.got > d.r.fact.want, little = (d) => !d.r.fact.want && d.r.fact.got > d.r.fact.was * 0.9, miss = done.filter(over), show = done.filter((d) => over(d) || little(d)), one = done.length === 1, soft = done.filter((d) => d.r.fact.want && !over(d) && d.r.fact.how?.dpi < SOFT && !d.r.fact.seen), eyes = soft.length > 0 && el("div");
    if (eyes) import("./still-big.js").then((m) => m.look(eyes, soft, one)).catch((e) => { console.warn(e); eyes.append(el("p.note", {}, "Small letters may not be readable. Look at the file before you send it.")); });
    const warn = !miss.length && eyes ? "Ready, but look at the small letters" : null;
    if (!show.length && (!one || done[0].r.fact.parts)) return eyes ? { html: eyes, warn } : {}; const box = el("div.sb"), l = show.length ? show : done;
    import("./still-big.js").then((m) => m.why(box, l, { again, one, over, open: show.length > 0 })).catch((e) => { console.warn(e); box.append(el("p.small", {}, "The reasons did not load. Check your connection and try again.")); });
    return { ...(eyes && { html: eyes, warn }), [show.length ? "html" : "foot"]: show.length && eyes ? el("div", {}, box, eyes) : box, note: one && miss.length ? "" : undefined, miss: miss.length ? { name: one ? "Still too big" : `${miss.length} of ${plural(done.length, "file")} ${miss.length === 1 ? "is" : "are"} still too big`, say: `${one ? dec(miss[0].r.fact.got, true) + ". " : ""}You asked for ${miss[0].r.fact.label}.`, save: one ? "Save it anyway" : "Save them all anyway (ZIP)" } : null };
  },
  onfiles: (files, f) => seals(files, f, "Making it smaller"),
};

/** A certificate signature does not survive any change, so it is said before the work starts. what: the work, in words. */
async function seals(files, f, what) {
  const me = (f.sealed = {}), l = []; try { const { sealed } = await import("./zip-acts.js"); for (const x of files) if (await sealed(x.file)) l.push(x.name); } catch (e) { console.warn(e); } if (f.sealed !== me) return;
  f.seal?.remove(); if (l.length) f.box.before((f.seal = el("p.note", { role: "status" }, `${what} breaks the digital signature in ${l.length === 1 ? (files.length === 1 ? "this file" : `“${l[0]}”`) : plural(l.length, "file")}. Keep the original.`)));
}

/* ---------- Size analyser ---------- */
/** What the bytes of an open PDF are used for: {cat: bytes of each kind, big: single items, largest first, sharp: bytes of pictures finer than print needs, files: attached ones, load: bytes only one page needs, for each page}. */
export async function spaceOf(d, total) {
  const P = await lib(), N = P.PDFName.of, C = d.context, at = await places(d), { uses, kg } = weigh(d), on = new Map(), live = new Set(), st = [C.trailerInfo.Root, C.trailerInfo.Info], fonts = new Map();
  uses.forEach((s, i) => s.forEach((t) => { if (!on.has(t)) on.set(t, []); on.get(t).push(i + 1); }));
  while (st.length) { const o = st.pop(); if (o instanceof P.PDFRef) { if (live.has(o.tag)) continue; live.add(o.tag); const v = C.lookup(o); if (v) st.push(v); } else if (o instanceof P.PDFDict) st.push(...o.values()); else if (o instanceof P.PDFArray) st.push(...o.asArray()); else if (o?.dict) st.push(...o.dict.values()); }
  const objs = C.enumerateIndirectObjects(), nameOf = (x) => C.lookup(x)?.decodeText?.() || "";
  for (const [, o] of objs) if (o instanceof P.PDFDict) for (const k of ["FontFile", "FontFile2", "FontFile3"]) if (o.get(N(k)) instanceof P.PDFRef) fonts.set(o.get(N(k)).tag, nameOf(o.get(N("FontName"))).replace(/^[A-Z]{6}\+/, ""));
  const content = new Set(d.getPages().flatMap((p) => { const r = p.node.get(N("Contents")), c = C.lookup(r); return (c instanceof P.PDFArray ? c.asArray() : [r]).map((x) => x?.tag); }));
  const cat = { Pictures: 0, Fonts: 0, "Page content": 0, "Hidden details (metadata)": 0, Attachments: 0, "Unused leftovers": 0 }, big = []; let sharp = 0;
  for (const [ref, s] of objs) {
    if (!(s instanceof P.PDFStream)) continue; const t = nameOf(s.dict.get(N("Type"))), sub = nameOf(s.dict.get(N("Subtype"))), n = s.getContentsSize() + 60; if (t === "ObjStm" || t === "XRef") continue;
    let k, what;
    if (!live.has(ref.tag)) [k, what] = ["Unused leftovers", "Leftover data nothing uses"];
    else if (sub === "Image") { const w = num(s.dict, "Width", 0), pl = at.get(ref.tag), dpi = pl?.w ? Math.round((w / pl.w) * 72) : 0; [k, what] = ["Pictures", `Picture, ${w} × ${num(s.dict, "Height", 0)} pixels${dpi ? `, ${dpi} dpi as placed` : ""}`]; if (dpi > 170) sharp += n; }
    else if (fonts.has(ref.tag)) [k, what] = ["Fonts", `Font ${fonts.get(ref.tag)}`];
    else if (t === "Metadata") [k, what] = ["Hidden details (metadata)", "Metadata"];
    else if (t === "EmbeddedFile") [k, what] = ["Attachments", "Attached file"];
    else if (content.has(ref.tag) || sub === "Form") [k, what] = ["Page content", sub === "Form" ? "Reused drawing" : "Text and drawing of a page"];
    if (k) { cat[k] += n; big.push({ n, what, pages: on.get(ref.tag) || [] }); }
  }
  cat["Structure and the rest"] = Math.max(0, total - Object.values(cat).reduce((a, b) => a + b, 0)); big.sort((a, b) => b.n - a.n);
  const files = []; for (const [, o] of objs) { const e = o instanceof P.PDFDict && C.lookup(o.get(N("EF"))), r = e instanceof P.PDFDict && (e.get(N("F")) || e.get(N("UF"))), s = r && C.lookup(r), nm = s instanceof P.PDFStream && C.lookup(o.get(N("UF")) || o.get(N("F"))); if (nm?.decodeText) files.push({ name: nm.decodeText(), n: s.getContentsSize() + 60 }); }
  return { cat, big, sharp, files, load: uses.map((s) => [...s].reduce((a, t) => a + (on.get(t).length === 1 ? kg.get(t) || 0 : 0), 0)) };
}
const analyse = {
  multi: false, action: "Show what takes the space",
  async run({ file }) {
    const d = await openLib(file.bytes), total = file.bytes.length, { cat, big, sharp } = await spaceOf(d, total);
    const pct = (n) => `${((n / total) * 100).toFixed(n / total < 0.1 ? 1 : 0)}%`, clean = (await savePdf(await openLib(file.bytes))).length, tips = [], link = (id, t) => el("a", { href: `${document.documentElement.dataset.base || "/"}${id}/` }, t), tip = (...x) => tips.push(el("li", {}, x));
    if (cat.Pictures > total * 0.4) tip(sharp > cat.Pictures * 0.3 ? "Most of the size is pictures sharper than a screen or office printer needs. " : "Most of the size is pictures. ", link("compress-pdf", "Compress PDF"), " makes them smaller and keeps the text.");
    if (cat.Fonts > total * 0.3) tip("Fonts take a large part. Export the original document again with “embed only used characters” if your program offers it. The tools here do not cut fonts.");
    if (cat["Page content"] > total * 0.5 && total > 5e5) tip("Detailed drawings or maps take the space. ", link("compress-pdf", "Compress PDF"), " can turn those pages into pictures.");
    if (cat.Attachments) tip("Files are attached inside. ", link("sanitize-pdf", "Remove hidden data"), " removes them.");
    if (total - clean > Math.max(3000, total * 0.03)) tip(`About ${size(total - clean)} is leftovers and loose storage that any compress level removes with no visible change.`);
    if (!tips.length) tip("This file is already lean. There is little to gain without lowering quality.");
    const rows = Object.entries(cat).filter(([, n]) => n > 0).sort((a, b) => b[1] - a[1]), pg = (p) => (!p.length ? "none" : p.length > 6 ? `${p.slice(0, 5).join(", ")} and ${p.length - 5} more` : p.join(", ")), gap = { style: { marginTop: "20px" } };
    const bar = (n) => el("span", { style: { display: "block", height: "6px", marginTop: "4px", background: "var(--acc)", width: `${Math.max(1, (n / total) * 100)}%` } });
    const csv = [["Part", "Bytes", "Pages"], ...rows.map(([k, n]) => [k, Math.round(n), ""]), ...big.slice(0, 500).map((b) => [b.what, b.n, b.pages.join(" ")])].map((r) => r.map((c) => `"${String(c).replace(/"/g, '""')}"`).join(",")).join("\r\n");
    return { outs: [out(`${stem(file.name)}-size.csv`, "\uFEFF" + csv)], note: `${file.name}: ${size(total)}, ${plural(d.getPageCount(), "page")}, ${size(Math.round(total / d.getPageCount()))} a page.${file.wasLocked ? " Measured after unlocking." : ""}`, html: el("div", {}, table(["What", "Size", "Share"], rows.map(([k, n]) => [el("span", {}, k, bar(n)), size(Math.round(n)), pct(n)])), big.length && [el("h3", gap, "Largest items"), table(["Item", "Page", "Size"], big.slice(0, 12).map((b) => [b.what, pg(b.pages), size(b.n)]))], el("h3", gap, "What to do"), el("ul", {}, tips)) };
  },
};

/* ---------- Repair ---------- */
/** A file that was cut off ends in half an object. Without that half the reader does not search the rest again for every figure in it. */
function ended(b) {
  const at = (s, from) => { const c = [...s].map((x) => x.charCodeAt(0)); for (let i = from; i >= 0; i--) { let k = 0; while (k < c.length && b[i + k] === c[k]) k++; if (k === c.length) return i; } return -1; }, e = at("endobj", b.length - 6);
  return e < 0 || b.length - e < 2000 || at("startxref", b.length - 9) > e ? b : b.slice(0, e + 7);
}
/** Whatever pages can still be read from the bytes. */
async function salvage(bytes) {
  const P = await lib(), N = P.PDFName.of; let head = new TextDecoder("latin1").decode(bytes.subarray(0, 4096)).indexOf("%PDF-"), b = head > 0 ? bytes.slice(head) : head < 0 ? join([new TextEncoder().encode("%PDF-1.7\n"), bytes]) : bytes; b = ended(b);
  try { const d = await openLib(b, { ignoreEncryption: true }); if (d.isEncrypted) return null; if (d.getPageCount() && d.getPages().every((p) => p.getSize().width > 0)) return { d, how: "tree", head }; } catch {}
  // No usable page list: collect every page object that survived.
  let C; try { C = await P.PDFParser.forBytesWithOptions(b, Infinity, false).parseDocument(); } catch { return null; }
  if (C.lookup(C.trailerInfo.Encrypt)) return null;
  const refs = C.enumerateIndirectObjects().filter(([, o]) => o instanceof P.PDFPageLeaf); if (!refs.length) return null;
  const d = await P.PDFDocument.create({ updateMetadata: false }), cp = P.PDFObjectCopier.for(C, d.context);
  for (const [r, o] of refs) { for (const k of ["Resources", "MediaBox", "CropBox", "Rotate"]) for (let q = C.lookup(o.get(N("Parent"))), n = 0; !o.has(N(k)) && q instanceof P.PDFDict && n < 40; q = C.lookup(q.get(N("Parent"))), n++) if (q.has(N(k))) o.set(N(k), q.get(N(k))); o.delete(N("Parent")); if (!(C.lookup(o.get(N("MediaBox"))) instanceof P.PDFArray)) o.set(N("MediaBox"), C.obj([0, 0, 595.28, 841.89])); cp.traversedObjects.set(r, P.PDFNull); }
  for (const [, o] of refs) { const node = cp.copy(o), ref = d.context.register(node); d.addPage(P.PDFPage.of(node, ref, d)); }
  return { d, how: "loose", head };
}
const probe = async (bytes) => { let d; try { d = await openJs(bytes); } catch { return null; } const bad = [], n = d.numPages; for (let i = 1; i <= n; i++) try { const p = await d.getPage(i), o = await p.getOperatorList(); if (!o.fnArray.length) bad.push(i); p.cleanup(); } catch { bad.push(i); } await d.loadingTask.destroy(); return { n, bad }; };
async function rebuildPictures(bytes, progress) {
  const P = await lib(), js = await openJs(bytes), d = await P.PDFDocument.create({ updateMetadata: false });
  for (let i = 1; i <= js.numPages; i++) { let w = 595.28, h = 841.89, b = null; try { const pg = await js.getPage(i), v = pg.getViewport({ scale: 1 }); w = v.width; h = v.height; b = await toBytes(await render(pg, { scale: 180 / 72 }), "image/jpeg", 0.85); } catch (e) { console.warn(e); } const p = d.addPage([w, h]); if (b) p.drawImage(await d.embedJpg(b), { x: 0, y: 0, width: w, height: h }); progress(0.5 + (0.5 * i) / js.numPages, `Page ${i} of ${js.numPages}`); }
  await js.loadingTask.destroy(); return d;
}
/** Does this packed text of a page open to its end? A line break behind it and a wrong check sum are common and harmless, a break inside is not. */
async function whole(b) {
  const open = async (x, kind) => { try { await new Response(new Blob([x]).stream().pipeThrough(new DecompressionStream(kind))).arrayBuffer(); return true; } catch { return false; } };
  if (await open(b, "deflate")) return true; let n = b.length; while (n > b.length - 2 && (b[n - 1] === 10 || b[n - 1] === 13)) if (await open(b.subarray(0, --n), "deflate")) return true;
  return n > 6 && open(b.subarray(2, n - 4), "deflate-raw");
}
/** Bytes written as letters (ASCII85 or hex), some programs do that. null when a letter does not belong there. */
function letters(b, five) {
  const o = []; let v = 0, n = 0; const base = five ? 85 : 16, group = five ? 5 : 2;
  for (const c of b) {
    if (c <= 32) continue; if (c === (five ? 126 : 62)) break; if (five && c === 122 && !n) { o.push(0, 0, 0, 0); continue; } const x = five ? c - 33 : parseInt(String.fromCharCode(c), 16); if (!(x >= 0 && x < base)) return null;
    v = v * base + x; if (++n === group) { if (five) o.push((v >>> 24) & 255, (v >>> 16) & 255, (v >>> 8) & 255); o.push(v & 255); v = n = 0; }
  }
  if (five && n > 1) { for (let i = n; i < 5; i++) v = v * 85 + 84; for (let i = 0; i < n - 1; i++) o.push(Math.floor(v / 256 ** (3 - i)) & 255); } return new Uint8Array(o);
}
/** Numbers of the pages whose drawing breaks off in the middle. They still show something, so a look at them is not enough. */
export async function broken(d) {
  const P = L.pdf, N = P.PDFName.of, C = d.context, bad = []; if (typeof DecompressionStream === "undefined") return bad;
  for (const [i, p] of d.getPages().entries()) {
    const c = C.lookup(p.node.get(N("Contents"))), l = c instanceof P.PDFArray ? c.asArray().map((x) => C.lookup(x)) : [c];
    for (const s of l) { if (!(s instanceof P.PDFRawStream)) continue; const v = C.lookup(s.dict.get(N("Filter"))), f = v instanceof P.PDFArray ? v.asArray().map((x) => C.lookup(x)) : [v], raw = s.contents, five = f[0] === N("ASCII85Decode"), text = five || f[0] === N("ASCIIHexDecode"); if (text) f.shift();
      if (f.length !== 1 || f[0] !== N("FlateDecode") || !raw.length) continue; const b = text ? letters(raw, five) : raw; if (!b || !(await whole(b))) { bad.push(i + 1); break; } }
  } return bad;
}
const repair = {
  each: true, damaged: true, action: "Repair PDF",
  after: (done) => { const w = done.length === 1 && done[0].r.words; return w ? { ...(w.lost ? { miss: { name: "No page could be put together", say: `But ${w.say}`, save: w.save } } : {}), foot: w.foot } : done.some((d) => d.r.cut) ? { warn: "Ready, but some pages are damaged" } : ((n) => (n ? { warn: `Ready, but ${plural(n, "page")} ${n === 1 ? "is" : "are"} empty` } : {}))(done.reduce((a, d) => a + (d.r.empty || 0), 0)); },
  opts: [{ id: "way", label: "Method", type: "select", def: typeof document !== "undefined" && $("#tool")?.dataset.preset === "words" ? "words" : "auto", options: [["auto", "Rebuild, keep text"], ["pictures", "Save what can be seen as pictures"], ["words", "Save only the words that are left"]], hint: "Use pictures only if the rebuilt file still gives trouble." }],
  async run({ file, opts: o, progress, of = 1 }) {
    // Words that are left in loose pieces: words-left.js. lost: no page could be put together.
    const words = async (lost) => { const M = await import("./words-left.js"), w = await M.found(file, progress, { all: !lost }); if (!w.none) return { outs: w.outs, note: lost && of > 1 ? `No page could be put together, but ${w.say} ${w.note}` : lost ? w.note : `${w.say[0].toUpperCase()}${w.say.slice(1).replace(/ (is|are) still in the file/, " saved")} ${w.note}`, html: of > 1 ? null : w.html, words: { ...w, lost } }; throw new UserError(`${lost ? "No page" : "No text"} could be found in “${file.name}”.${w.far ? " " + w.far : ""} If it came by email or download, get it again: it may be incomplete.`); };
    if (o.way === "words") return words(false);
    await lib(); progress(0.1, "Looking for pages"); const was = await probe(file.bytes), name = `${stem(file.name)}-repaired.pdf`, facts = [], good = (x) => x.n - x.bad.length, some = (l) => l.slice(0, 20).join(", ") + (l.length > 20 ? " and more" : "");
    let got = null; try { const s = await salvage(file.bytes); if (s) { progress(0.5, "Rebuilding"); const b = await savePdf(s.d), now = await probe(b); if (now?.n) got = { b, now, s, cut: (await broken(s.d)).filter((n) => !now.bad.includes(n)) }; } } catch (e) { console.warn(e); }
    // Only empty pages came out: words in loose pieces are worth more, and a damaged lock is named.
    if (got && !was && o.way !== "pictures" && got.now.bad.length === got.now.n) try { return await words(true); } catch (e) { if (e.lock || e.name === "Stopped") throw e; }
    if (got && o.way !== "pictures" && (!was || good(got.now) >= good(was))) {
      if (!was) facts.push("The file could not be opened before."); if (got.s.head) facts.push(got.s.head < 0 ? "The start of the file was missing." : "There was foreign data before the start."); if (got.s.how === "loose") facts.push("The list of pages was lost. Pages are in the order they were stored, which may differ from the original. Bookmarks and form fields could not be saved.");
      if (got.now.bad.length) facts.push(`Nothing readable on ${got.now.bad.length === 1 ? "page" : "pages"} ${some(got.now.bad)}: empty there before, or lost.`);
      const k = got.cut.length; if (k) facts.unshift(k === 1 ? `Page ${got.cut[0]} is damaged and stops early. What came after that place is missing.` : `${plural(k, "page")} are damaged and stop early: ${some(got.cut)}. What came after that place is missing.`);
      let html = null; if (of === 1) try { const M = await import("./words-left.js"), bad = [...got.cut, ...got.now.bad].sort((a, b) => a - b); if (bad.length || got.s.how === "loose" || M.cutOff(file.bytes)) html = await M.askMore({ file, fixed: got.b, bad, n: got.now.n, loose: got.s.how === "loose" }); } catch (e) { console.warn(e); }
      return { outs: [out(name, got.b)], cut: k, empty: !was || got.s.how === "loose" ? got.now.bad.length : got.now.bad.filter((x) => !was.bad.includes(x)).length, html, note: `${plural(got.now.n, "page")} written with a fresh structure. ${facts.join(" ") || "No serious damage was found."} Data missing from the file cannot be brought back.` };
    }
    const see = was || got?.now;
    if (see) return { outs: [out(name, await savePdf(await rebuildPictures(was ? file.bytes : got.b, progress)))], note: `${plural(see.n, "page")} kept as pictures${o.way === "pictures" ? "" : ", because the inner structure was too damaged to rebuild"}. Text cannot be selected. OCR can bring that back.${see.bad.length ? ` Nothing could be seen on ${see.bad.length === 1 ? "page" : "pages"} ${some(see.bad)}.` : ""}` };
    return words(true);
  },
};

/* ---------- OCR ---------- */
/** A TrueType font with no shapes at all. It gives invisible text in any script a place in the file. */
function emptyFont() {
  const u16 = (...a) => a.flatMap((x) => [(x >> 8) & 255, x & 255]), u32 = (...a) => a.flatMap((x) => [(x >>> 24) & 255, (x >>> 16) & 255, (x >>> 8) & 255, x & 255]), nm = u16(...[..."GlyphLessFont"].map((c) => c.charCodeAt(0)));
  const T = {
    cmap: [...u16(0, 1, 3, 1), ...u32(12), ...u16(4, 24, 0, 2, 2, 0, 0, 0xffff, 0, 0xffff, 1, 0)], glyf: [0, 0, 0, 0],
    head: [...u32(0x10000, 0x10000, 0, 0x5f0f3cf5), ...u16(3, 1000), ...Array(16).fill(0), ...u16(0, 0, 500, 1000, 0, 8, 2, 0, 0)],
    hhea: [...u32(0x10000), ...u16(800, 0xff38, 0, 500, 0, 0, 500, 1, 0, 0, 0, 0, 0, 0, 0, 2)], hmtx: u16(500, 0, 500, 0), loca: u16(0, 0, 0), maxp: [...u32(0x10000), ...u16(2, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)],
    name: [...u16(0, 1, 18, 3, 1, 0x409, 6, nm.length, 0), ...nm], post: [...u32(0x30000, 0), ...u16(0, 0), ...u32(1, 0, 0, 0, 0)],
  };
  const tags = Object.keys(T).sort(), sum = (b) => { let s = 0; for (let i = 0; i < b.length; i += 4) s = (s + (((b[i] || 0) << 24) | ((b[i + 1] || 0) << 16) | ((b[i + 2] || 0) << 8) | (b[i + 3] || 0))) >>> 0; return s; };
  const dir = [...u32(0x10000), ...u16(tags.length, 128, 3, tags.length * 16 - 128)], body = [], start = 12 + 16 * tags.length; let hp = 0;
  for (const t of tags) { if (t === "head") hp = start + body.length; dir.push(...[...t].map((c) => c.charCodeAt(0)), ...u32(sum(T[t]), start + body.length, T[t].length)); body.push(...T[t]); while (body.length % 4) body.push(0); }
  const all = [...dir, ...body]; u32((0xb1b0afba - sum(all)) >>> 0).forEach((v, i) => (all[hp + 8 + i] = v));
  return new Uint8Array(all);
}
/** Chinese, Japanese and Korean letters are twice as wide, as breadth() counts them. */
const WIDE = [0x3001, 0x30ff, 1000, 0x3400, 0x9fff, 1000, 0xac00, 0xd7a3, 1000, 0xff01, 0xff60, 1000];
/** Type0 font whose codes are plain UTF-16, so any script can be searched and copied. */
export function ghostFont(doc) {
  const P = gc.P, C = doc.context, hx = (n) => n.toString(16).padStart(2, "0").toUpperCase(), gid = new Uint8Array(131072); for (let i = 1; i < gid.length; i += 2) gid[i] = 1;
  let cm = "/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n";
  for (let i = 0; i < 256; i += 100) { const k = Math.min(100, 256 - i); cm += `${k} beginbfrange\n`; for (let j = i; j < i + k; j++) cm += `<${hx(j)}00> <${hx(j)}FF> <${hx(j)}00>\n`; cm += "endbfrange\n"; }
  cm += "endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend";
  const ttf = emptyFont(), reg = (o) => C.register(o);
  const desc = reg(C.obj({ Type: "FontDescriptor", FontName: "GlyphLessFont", Flags: 4, FontBBox: [0, -200, 500, 800], ItalicAngle: 0, Ascent: 800, Descent: -200, CapHeight: 800, StemV: 80, FontFile2: reg(C.flateStream(ttf, { Length1: ttf.length })) }));
  const cid = reg(C.obj({ Type: "Font", Subtype: "CIDFontType2", BaseFont: "GlyphLessFont", CIDSystemInfo: { Registry: P.PDFString.of("Adobe"), Ordering: P.PDFString.of("Identity"), Supplement: 0 }, FontDescriptor: desc, DW: 500, W: WIDE, CIDToGIDMap: reg(C.flateStream(gid)) }));
  return reg(C.obj({ Type: "Font", Subtype: "Type0", BaseFont: "GlyphLessFont", Encoding: "Identity-H", DescendantFonts: [cid], ToUnicode: reg(C.flateStream(cm)) }));
}
/** Invisible words over a page. words: ocrWords() output in canvas pixels at the given scale. -> put(words): the same layer again with other words. */
export async function ghostText(doc, page, font, words, scale) {
  const P = gc.P, C = doc.context, key = page.node.newFontDictionary("Ghost", font), op = (n, ...a) => P.PDFOperator.of(n, a), nm = (x) => P.PDFNumber.of(+x.toFixed(3)); let H, m;
  const draw = (words, h) => {
    const ops = [P.beginText(), op("Tr", P.PDFNumber.of(3))];
    for (const w of laidOut(words)) {
      const s = w.s, t = s + (w.last ? "" : " "), b = w.base && w.base.x1 !== w.base.x0 ? w.base : null, k = b ? (b.y1 - b.y0) / (b.x1 - b.x0) : 0, a = Math.atan(k), y = b ? b.y0 + (w.x0 - b.x0) * k : w.y1;
      const sz = Math.max(2, w.tall / scale); let codes = ""; for (let i = 0; i < t.length; i++) codes += t.charCodeAt(i).toString(16).padStart(4, "0");
      ops.push(op("Tf", key, nm(sz)), op("Tz", nm((100 * (w.x1 - w.x0)) / scale / (breadth(s) * 0.5 * sz))), op("Tm", ...[Math.cos(a), -Math.sin(a), Math.sin(a), Math.cos(a), w.x0 / scale, h - y / scale].map(nm)), op("Tj", P.PDFHexString.of(codes.toUpperCase())));
    }
    return [...ops, P.endText()];
  };
  await onPage(page, (v) => { H = v.h; m = v.m; page.pushOperators(...draw(words, H)); });
  const all = page.node.Contents(), ref = all.get(all.size() - 1);
  return (words) => C.assign(ref, C.flateStream([P.pushGraphicsState(), P.concatTransformationMatrix(...m), ...draw(words, H), P.popGraphicsState()].join("\n")));
}
/** Do some lines of this page read like rows of a table? At least three with three parts, one of them a number. */
const tabled = (p) => rows(p.words.map((w) => ({ s: w.s, x: w.x0, y: w.base ? (w.base.y0 + w.base.y1) / 2 : w.y1, w: w.x1 - w.x0, size: w.line ? Math.min(w.line.y1 - w.line.y0, (w.y1 - w.y0) * 1.6) : w.y1 - w.y0, ang: 0 }))).filter((r) => r.segs.length > 2 && r.segs.some((s) => /^\D{0,4}\d[\d.,\s]*\D{0,4}$/.test(s.text.trim()))).length > 2;
/** Languages to tick: the last ones used, those of the browser and English in sight, the others in a fold. */
const [LFIRST, LREST] = sorted(), LON = startLangs(), tickOf = (id) => ({ id: "l_" + id, label: langName(id), type: "check", def: LON.includes(id), hint: id === LFIRST[0] ? "Tick only the ones you need. Each one makes reading slower." : undefined });
const ocrPdf = {
  each: true, action: "Make searchable", after: (did) => (did.length === 1 && did[0].r.miss ? { miss: did[0].r.miss, note: "" } : null),
  opts: [
    { type: "head", id: "lh", label: "Languages in the document" }, ...LFIRST.map(tickOf), { type: "more", id: "lm", label: "More languages" }, ...LREST.map(tickOf),
    { type: "head", id: "oh", label: "Reading" }, { id: "skip", label: "Pages that already have text", type: "select", options: [["skip", "Leave as they are"], ["all", "Read them too"]] }, { id: "dpi", label: "Care", type: "select", options: [["300", "Careful"], ["200", "Faster, for large print"]] }, { id: "txt", label: "Also save the text as a file", type: "check" },
  ],
  async run({ file, of, opts: o, progress }) {
    const langs = Object.keys(LANGS).filter((k) => o["l_" + k]); if (!langs.length) throw new UserError("Tick at least one language."); const own = langOrder(langs.join("+")), both = withDigits(own); let bare = false;
    await lib(); const doc = await openLib(file.bytes), js = await openJs(file.bytes), ps = doc.getPages(), n = ps.length, all = []; let font, w, now = 0, done = 0, had = 0, words = 0, conf = 0, fresh = true, S; const ways = {}, seen = [], odd = [], left = [], bits = [], fits = {}, why = {}, name = (l) => l.map((i) => i + 1).reduce((r, i) => (i === r.at(-1)?.[1] + 1 ? (r.at(-1)[1] = i) : r.push([i, i]), r), []).flatMap(([a, b]) => (b - a > 1 ? [`${a} to ${b}`] : b > a ? [a, b] : [a])).join(", ").replace(/, ([^,]+)$/, " and $1"), pageNo = (l) => `${l.length > 1 ? "Pages" : "Page"} ${name(l)}`;
    progress(0.01, "Getting the reader ready");
    /* Pages whose writing is not that of the chosen language are never filled with wrong words. The first one is asked about at once, the others together at the end. Without a person to ask they stay pictures. */
    const load = async () => (S ||= await import("./script.js")), waits = () => progress(Math.max(0.02, now / n), "Waiting for your answer");
    // tried: this is the second language. bit: only what was read well, from a page where the rest was not. Gives what judge() has against the page, or nothing once its words are written.
    const read = async (i, c, { tried, bit } = {}) => {
      w.way = 0; const k = Object.assign(canvasOf(c), { scale: c.scale }), { data, first } = await (await import("./readable.js")).readWhole(k, w).finally(() => (k.width = 0)), seenAs = ocrWords(first).filter((x) => x.s.trim() && x.conf > 10), ws = ocrWords(data).map((x, k) => ({ ...x, k })).filter((x) => x.s.trim() && x.x1 > x.x0 && x.y1 > x.y0 && x.conf >= (bit ? 45 : 0)), j = !bit && w.lgs !== "kept" && (await load()).poor(seenAs) && (await S.judge(c, w, { words: seenAs }));
      if (!j && !bit && w.way && !ways[i]) { const by = (ways[i] = w.way); w.way = 0; ps[i].setRotation(gc.P.degrees((ps[i].getRotation().angle + by) % 360)); return page(i, null, (c) => read(i, c, { tried })); } // it lay on its side or its head: turned upright, and read again
      if (j && !(tried && j.part)) return j; all[i] = (bit ? ws.map((x) => x.s + (x.last ? "\n" : " ")).join("") : data.text || "").trim(); if (bit) bits.push(i); fits[w.langs] = (fits[w.langs] || 0) + 1; if (ws.length) { font ||= ghostFont(doc); const put = await ghostText(doc, ps[i], font, ws, c.scale); seen.push({ i, words: ws, scale: c.scale, put, at: i, by: ways[i] || 0 }); words += ws.length; conf += ws.reduce((a, x) => a + x.conf, 0); }
    };
    const page = async (i, say, fn) => { if (say) progress(i / n, say); const pg = turned(await js.getPage(i + 1), ways[i] || 0), c = await render(pg, { scale: +o.dpi / 72 }); try { return await fn(c); } finally { c.width = 0; } };
    const leave = (i, j) => (j.part ? page(i, null, (c) => read(i, c, { bit: true })) : (left.push(i), (why[i] = w.lgsWhy === "strange")));
    // cut: stopped after this many pages. What was read is worth keeping, so ui.js offers it.
    const close = async (cut) => {
      const outs = [out(`${stem(file.name)}-searchable.pdf`, await savePdf(doc))]; if (o.txt && (words || !left.length || had)) outs.push(out(`${stem(file.name)}.txt`, "\uFEFF" + unspace(all.filter((x) => x !== undefined).join("\n\n")))); const most = Object.entries(fits).sort((a, b) => b[1] - a[1])[0]?.[0]; keepLang(most && most !== own && most !== both ? most : langs.join("+")); // a language that was only right for a page or two is not the start for the next file
      // The check of doubtful words, only where a person sees the result. The workflow has no place for it.
      const html = of && words && (await import("./doubt.js").then((d) => d.check({ file, doc, pages: seen, texts: all, outs }), (e) => { console.warn(e); }));
      // A table among the words: its numbers can be checked in PDF to Excel. That page reads the scan again by itself, because it takes the lines of a table out first and so reads numbers better.
      const t = of === 1 && html ? seen.find((p) => tabled(p)) : null, more = t && el("p.note", {}, `There is a table on page ${t.i + 1}. `, el("button.lnk", { type: "button", onclick: () => handTo(document.documentElement.dataset.base + "pdf-to-excel/", [{ name: file.name, blob: file.file || new Blob([file.bytes], { type: "application/pdf" }) }]).catch(() => toast("This browser could not pass the file on. Download it, then open it in PDF to Excel.")) }, "Check its numbers and save it as Excel"), ". The page is read again there.");
      const odds = (l, text) => (l.length ? ` ${pageNo(l)} ${l.length > 1 ? "stay pictures" : "stays a picture"}, because ${text}` : ""), weird = left.filter((i) => why[i]), vague = left.filter((i) => !why[i]);
      // Nothing new in the file: said in the head of the result, not under a green "Ready".
      const miss = !words && left.length && { name: "Not made searchable", say: `${weird.length ? "We cannot read this writing yet." : "The writing was not read well."} Your file is as it was.`, save: "Download it anyway" };
      return { miss, outs, html: more ? el("div", {}, html, more) : html, note: (cut ? `${pageNo(seen.map((x) => x.i))} ${seen.length > 1 ? "are" : "is"} searchable now. ${pageNo(Array.from({ length: n - cut }, (_, i) => cut + i))} ${n - cut > 1 ? "are" : "is"} not read yet. To finish, open the new file here again.${o.skip !== "all" ? " Pages that are done will be skipped." : ""} ` : "") + (miss ? `${miss.name}. ${miss.say}` : (words ? `Read ${plural(words, "word")} on ${plural(seen.length, "page")}${had ? `, ${plural(had, "page")} already had text` : ""}. ${Object.keys(ways).length ? `${pageNo(Object.keys(ways).map(Number))} ${Object.keys(ways).length > 1 ? "were" : "was"} turned upright.` : "The pages look the same as before."} ${conf / words < 70 ? "The reader was unsure of many words, so search may miss some." : "Read through names and figures, since OCR can slip."}${bare ? " Numbers can be missing, because English did not load and it is needed for them. Compare every number with the page." : all.some((x) => /(?![0-9])\p{Nd}/u.test(x || "")) ? " Numbers in figures such as १२३ are misread more often. Compare every number with the page." : ""}` : "No words were found. Check that the pages are upright and the right language is ticked.") + odds(weird, "we cannot read this writing yet.") + odds(vague, `the writing was not read well.${of ? "" : " Tick the right language in OCR PDF to read it."}`) + (bits.length ? ` ${pageNo(bits)} ${bits.length > 1 ? "were" : "was"} read only in part.` : "")) };
    };
    try {
      for (let i = 0; i < n; i++) {
        now = i; const pg = await js.getPage(i + 1), txt = (await items(pg)).items.map((x) => x.s).join(" ").trim();
        if (o.skip !== "all" && breadth(txt.replace(/\s/g, "")) > 25) { had++; all[i] = txt; continue; }
        all[i] = ""; const start = fresh && of, say = `Reading page ${i + 1} of ${n}`; const told = (p) => progress((now + p) / n, `Reading page ${now + 1} of ${n}`); w ||= await ocr(both, told).catch((e) => { if (both === own || e?.name === "Stopped") throw e; bare = true; return ocr(own, told); }); // offline, with only the one language on this device progress(i / n, say);
        let r = "same", j; await page(i, say, async (c) => { if (start) r = await (await load()).settle(c, w, { early: true, batch: of > 1, wait: waits }); if (r === "same") j = await read(i, c); });
        if (r === "new") j = await page(i, say, (c) => read(i, c, { tried: true })); else if (j && start) { r = await S.settle(null, w, { j, batch: of > 1, wait: waits }); if (r !== "none") j = await page(i, say, (c) => read(i, c, { tried: true })); }
        if (j) !start && of ? odd.push({ i, j }) : await leave(i, j); else if (r === "none") { left.push(i); why[i] = w.lgsWhy === "strange"; }
        if (all[i] || j || r !== "same") fresh = false; // an empty page or a photo tells nothing, so the next one is asked about
        done++; pg.cleanup();
      }
      if (odd.length && w.lgs !== "kept") {
        // The same question for all of them: they are read again with the language that is picked.
        const r = await S.settle(null, w, { j: odd[0].j, batch: of > 1, pages: pageNo(odd.map((x) => x.i)), done: seen.length > 0 && `${pageNo(seen.map((x) => x.i))} ${seen.length > 1 ? "are" : "is"} read.`, wait: waits });
        for (const { i, j } of odd) { now = i; const bad = r === "none" ? j : await page(i, `Reading page ${i + 1} again`, (c) => read(i, c, { tried: true })); if (bad) await leave(i, bad); }
      } else for (const { i } of odd) await page(i, `Reading page ${i + 1} again`, (c) => read(i, c)); seen.sort((a, b) => a.i - b.i); left.sort((a, b) => a - b); bits.sort((a, b) => a - b);
    } catch (e) { if (e?.name === "Stopped" && seen.length) e.part = { label: "Save what is done so far", say: `Stopped. ${seen.length} of ${n} pages can be searched now${had ? `, ${had} already had text` : ""}. The new file keeps all ${n} pages.`, make: () => { seen.sort((a, b) => a.i - b.i); return close(Math.max(...seen.map((x) => x.i), now - 1) + 1); } }; throw e; } finally { await w?.terminate(); await js.loadingTask.destroy(); }
    if (!done) throw idle(`Every page of “${file.name}” already has text, so there is nothing to read. Choose “Read them too” to do it anyway.`);
    return close();
  },
};

/* ---------- Colour ---------- */
/** Colour operators -> grey ones; null when there were none. */
function greyOps(b, csOf) {
  const parts = [], te = new TextEncoder(), st = []; let at = 0, cs = { f: 1, s: 1 };
  const lum = (c) => { if (c.length === 4) { const k = 1 - c[3]; c = [(1 - c[0]) * k, (1 - c[1]) * k, (1 - c[2]) * k]; } return Math.min(1, Math.max(0, 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2])).toFixed(3); };
  for (const { op, args, from, to } of scan(b)) {
    let v = null; const a = args.filter((x) => typeof x === "number"), low = op.toLowerCase(), k = op === low ? "f" : "s", g = k === "f" ? "g" : "G";
    if (op === "q") st.push({ ...cs }); else if (op === "Q") cs = st.pop() || cs;
    else if (low === "cs") cs[k] = csOf(args[0]);
    else if ((low === "rg" && a.length === 3) || (low === "k" && a.length === 4)) { v = `${lum(a)} ${g}`; cs[k] = 0; }
    else if ((low === "sc" || low === "scn") && cs[k] > 2 && a.length === cs[k]) v = `${lum(a)} ${g}`;
    if (v) { parts.push(b.subarray(at, from), te.encode(v)); at = to; }
  }
  return parts.length ? join([...parts, b.subarray(at)]) : null;
}
const blend = (doc, page, mode) => page.node.newExtGState("GSb", doc.context.obj({ Type: "ExtGState", BM: mode, ca: 1, CA: 1 }));
/** Cover the whole page with one colour in a blend mode; under: a plain backdrop. */
const wash = (doc, page, mode, rgb, under) => onPage(page, ({ w, h }) => { const P = gc.P; page.pushOperators(...(mode ? [P.setGraphicsState(blend(doc, page, mode))] : []), P.setFillingRgbColor(...rgb), P.rectangle(-1, -1, w + 2, h + 2), P.fill()); }, under);
export const colourful = (c) => { const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (Math.max(d[i], d[i + 1], d[i + 2]) - Math.min(d[i], d[i + 1], d[i + 2]) > 14) n++; return n > 2; };
const RASTER = [{ id: "how", label: "Method", type: "select", options: [["text", "Keep text selectable"], ["pictures", "Pictures of the pages"]], hint: "Pictures look the same in every reader but are larger and cannot be searched." }, { id: "dpi", label: "Sharpness of the pictures", type: "select", def: "150", options: [["110", "110 dpi"], ["150", "150 dpi"], ["220", "220 dpi"]], show: (o) => o.how === "pictures" }];
export const greyCanvas = (c) => { const o = el("canvas"); o.width = c.width; o.height = c.height; const s = c.getContext("2d").getImageData(0, 0, c.width, c.height), d = s.data; for (let i = 0; i < d.length; i += 4) d[i] = d[i + 1] = d[i + 2] = (d[i] * 77 + d[i + 1] * 150 + d[i + 2] * 29) >> 8; o.getContext("2d").putImageData(s, 0, 0); return o; };
const greyscale = {
  each: true, action: "Make it grey", opts: RASTER,
  async run({ file, opts: o, progress }) {
    const P = await lib(), N = P.PDFName.of, name = `${stem(file.name)}-grey.pdf`;
    if (o.how === "pictures") return { outs: [out(name, await savePdf(await raster(file.bytes, { dpi: +o.dpi || 150, q: 0.8 }, progress, greyCanvas)))], note: "Every page is now a grey picture." };
    const doc = await openLib(file.bytes), C = doc.context, ps = doc.getPages();
    const csIn = (res) => { const m = res && C.lookup(res.get(N("ColorSpace"))); return (n) => { n = String(n).slice(1); const s = space(C, N(n)) || (m instanceof P.PDFDict && space(C, m.get(N(n)))); return s && !s.idx ? s.n : 0; }; };
    let late = performance.now(); for (const p of ps) { if (performance.now() - late > 40) { await tick(); late = performance.now(); } const b = greyOps(await pageBytes(p), csIn(p.node.Resources())); if (b) p.node.set(N("Contents"), C.register(C.flateStream(b))); }
    const objs = C.enumerateIndirectObjects();
    for (const [i, [ref, s]] of objs.entries()) {
      if (!(s instanceof P.PDFRawStream)) continue; const sub = s.dict.get(N("Subtype"));
      try {
        if (sub === N("Form") || num(s.dict, "PatternType", 0) === 1) { const b = greyOps(await bytesOf(s), csIn(C.lookup(s.dict.get(N("Resources"))))); if (b) { for (const k of ["DecodeParms", "Length"]) s.dict.delete(N(k)); s.dict.set(N("Filter"), N("FlateDecode")); C.assign(ref, P.PDFRawStream.of(s.dict, await deflate(b))); } }
        else if (sub === N("Image")) { const t = await toCanvas(s); if (!t.c || t.n === 1) continue; const c = greyCanvas(t.c); C.assign(ref, t.jpg ? imageLike(s, await toBytes(c, "image/jpeg", 0.88), c.width, c.height, "DCTDecode", "DeviceRGB") : imageLike(s, await deflate(greyBytes(c)), c.width, c.height, "FlateDecode", "DeviceGray")); }
      } catch (e) { console.warn(e); }
      if (i % 40 === 0) { progress(0.6 * (i / objs.length), "Changing colours"); await tick(); }
    }
    let bytes = await savePdf(doc), rest = 0, cv; const js = await openJs(bytes);
    for (let i = 0; i < ps.length; i++) { cv = await render(await js.getPage(i + 1), { width: 400, canvas: cv }); if (colourful(cv)) { flattenAnnots(await dressed(doc), ps[i], { links: true }); await wash(doc, ps[i], "Color", [0.5, 0.5, 0.5]); rest++; } progress(0.6 + (0.4 * i) / ps.length, `Checking page ${i + 1}`); }
    await js.loadingTask.destroy(); if (rest) { pruneFields(doc); bytes = await savePdf(doc); }
    return { outs: [out(name, bytes)], note: `Text stays selectable.${rest ? ` On ${plural(rest, "page")} some colours could not be rewritten, so a grey filter lies over the page. It looks and prints grey, but the colours are still stored underneath.` : ""}` };
  },
};
const LOOK = { dark: { inv: true, tone: [0.9, 0.9, 0.88] }, white: { inv: true }, sepia: { tone: [0.97, 0.9, 0.77] }, grey: { tone: [0.82, 0.82, 0.82] } };
/** Matrices of the photos on a page; a scan that fills the page does not count. */
async function photos(doc, page) {
  const res = [], b = page.getCropBox(), seen = new Set(), IM = gc.P.PDFName.of("ImageMask");
  try { await pictures(doc, page, (ref, s, m) => { const area = Math.abs(m[0] * m[3] - m[1] * m[2]), k = m.map((x) => x.toFixed(1)).join(); if (area > b.width * b.height * 0.6 || area < 200 || seen.has(k) || s.dict.lookup(IM) === gc.P.PDFBool.True || num(s.dict, "BitsPerComponent", 8) === 1) return; seen.add(k); res.push(m); }); } catch {}
  return res;
}
/** The corners of a picture, always round the same way, so that two that lie on each other are filled as one. */
const corners = (m) => { const l = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]); return m[0] * m[3] - m[1] * m[2] < 0 ? l.reverse() : l; };
/** Page space -> pixels of its upright picture. */
const toView = (p, w, h) => { const b = p.getCropBox(), R = ((p.getRotation().angle % 360) + 360) % 360; return (x, y) => { const u = (x - b.x) / b.width, v = (y - b.y) / b.height, [a, c] = R === 90 ? [v, u] : R === 180 ? [1 - u, v] : R === 270 ? [1 - v, 1 - u] : [u, 1 - v]; return [a * w, c * h]; }; };
const dark = {
  each: true, action: "Change the colours",
  opts: [
    { id: "look", label: "Look", type: "select", options: [["dark", "Dark pages, light text"], ["white", "Dark PDF to white, for printing"], ["sepia", "Sepia"], ["grey", "Soft grey paper"]] },
    { id: "keep", label: "Keep photos natural", hint: "Off turns them into negatives. Scanned pages always change as a whole.", type: "check", def: true, show: (o) => LOOK[o.look].inv }, ...RASTER,
  ],
  async run({ file, opts: o, progress }) {
    const P = await lib(), k = LOOK[o.look], name = `${stem(file.name)}-${o.look}.pdf`;
    if (o.how === "pictures") {
      const d = await raster(file.bytes, { dpi: +o.dpi || 150, q: 0.82 }, progress, async (c, doc, page) => {
        const w = c.width, h = c.height, r = el("canvas"); r.width = w; r.height = h; const g = r.getContext("2d"); g.drawImage(c, 0, 0);
        if (k.tone) { g.globalCompositeOperation = "multiply"; g.fillStyle = `rgb(${k.tone.map((x) => Math.round(x * 255)).join()})`; g.fillRect(0, 0, w, h); }
        if (k.inv) { g.globalCompositeOperation = "difference"; g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); const v = toView(page, w, h); g.beginPath(); for (const m of o.keep ? await photos(doc, page) : []) { corners(m).forEach((q, i) => g[i ? "lineTo" : "moveTo"](...v(...q))); g.closePath(); } g.fill(); }
        return r;
      });
      return { outs: [out(name, await savePdf(d))], note: `Every page is now a picture, so text cannot be selected.${await gone(file.bytes)}` };
    }
    const doc = await openLib(file.bytes), ps = doc.getPages(); let left = 0, late = performance.now(), boxes = 0; try { boxes = doc.getForm().getFields().length; } catch {}
    for (const [i, p] of ps.entries()) {
      if (performance.now() - late > 40) { await tick(); late = performance.now(); }
      left += flattenAnnots(await dressed(doc), p, { links: true }).left; const ph = k.inv && o.keep ? await photos(doc, p) : [];
      await wash(doc, p, null, [1, 1, 1], true); if (k.tone) await wash(doc, p, "Multiply", k.tone);
      if (k.inv) await wash(doc, p, "Difference", [1, 1, 1]);
      if (ph.length) { p.contentStream = undefined; const gs = blend(doc, p, "Difference"); p.pushOperators(P.pushGraphicsState(), P.setGraphicsState(gs), P.setFillingRgbColor(1, 1, 1), ...ph.flatMap((m) => corners(m).map((q, i) => (i ? P.lineTo(...q) : P.moveTo(...q))).concat(P.closePath())), P.fill(), P.popGraphicsState()); p.contentStream = undefined; }
      progress((i + 1) / ps.length, `Page ${i + 1} of ${ps.length}`);
    }
    pruneFields(doc);
    return { outs: [out(name, await savePdf(doc))], note: `Text stays selectable. The new colours are a layer over the page. Very simple readers may ignore it: use the picture method for those.${left ? ` ${plural(left, "comment")} kept the old colours.` : ""}${boxes ? ` ${boxes === 1 ? "1 form box" : `${boxes} form boxes`} became part of the drawing and can no longer be filled.` : ""}` };
  },
};

/* ---------- Flatten ---------- */
const flatten = {
  each: true, action: "Flatten PDF",
  // "Sign here" marks can be taken out by Sign PDF only while they are comments, so it is said before.
  async onfiles(files, f) {
    const line = (f.signs ||= el("p.note", { role: "status", hidden: true })), turn = (f.turn = {}); line.hidden = true; if (!line.isConnected) { f.box.before(line); f.box.addEventListener("change", () => setTimeout(() => f.sign?.())); } f.sign = null; let n = 0;
    try { const { countFlags } = await import("./sign-flags.js"); for (const x of files) n += x.signs ??= await countFlags(x.bytes); } catch (e) { console.warn(e); }
    if (f.turn !== turn || !n) return; line.textContent = `${plural(n, "sign mark")} ${n > 1 ? "become" : "becomes"} part of the page and cannot be taken out later.`; (f.sign = () => (line.hidden = f.val.what === "forms"))();
  },
  opts: [{ id: "what", label: "Make permanent", type: "select", options: [["all", "Form boxes and comments"], ["forms", "Form boxes only"], ["notes", "Comments and drawings only"], ["pictures", "Everything: each page becomes a picture"]] }, { id: "links", label: "Keep links working", type: "check", def: true, show: (o) => o.what !== "pictures" }, { id: "dpi", label: "Sharpness", type: "select", def: "200", options: [["150", "150 dpi"], ["200", "200 dpi"], ["300", "300 dpi"]], show: (o) => o.what === "pictures" }],
  async run({ file, opts: o, progress }) {
    const P = await lib(), N = P.PDFName.of, name = `${stem(file.name)}-flat.pdf`;
    if (o.what === "pictures") return { outs: [out(name, await savePdf(await raster(file.bytes, { dpi: +o.dpi || 200, q: 0.85 }, progress)))], note: "Every page is now one picture. Nothing on it can be edited or selected." };
    const doc = await openLib(file.bytes), C = doc.context, af = C.lookup(doc.catalog.get(N("AcroForm"))); let done = 0, left = 0, sig = false;
    if (o.what !== "notes" && af instanceof P.PDFDict) {
      const r = await fillLooks(doc); done += r.done; sig = r.sig;
    }
    const only = o.what === "forms" ? (s) => s === "Widget" : o.what === "notes" ? (s) => s !== "Widget" : null;
    for (const p of doc.getPages()) { const r = flattenAnnots(doc, p, { links: o.links, only }); done += r.done; left += r.left; }
    pruneFields(doc);
    if (!done) throw (left ? (t) => new UserError(t) : idle)(left ? `The ${plural(left, "comment")} in “${file.name}” store no look of their own. Use the picture method.` : `“${file.name}” has no ${o.what === "forms" ? "form boxes" : o.what === "notes" ? "comments" : "form boxes or comments"} to flatten.`);
    return { outs: [out(name, await savePdf(doc))], note: `${plural(done, "item")} became part of the page.${left ? ` ${plural(left, "comment")} had no stored look and stayed as before. Use the picture method to include them.` : ""}${sig ? " The digital signature is now only its picture and can no longer be checked." : ""}` };
  },
};

/* ---------- Locks ---------- */
/** Encrypt and write. pdf-lib leaves texts outside object streams unencrypted, which readers would then garble, so they are done here. */
export async function lockPdf(doc, { user = "", owner, permissions }) {
  const P = await lib(), N = P.PDFName.of, C = doc.context; doc.setProducer("PDFBachat"); await doc.flush(); gc(doc);
  const x = C.lookup(doc.catalog.get(N("Metadata"))); let pdfa = false; if (x instanceof P.PDFStream) try { pdfa = /pdfaid/.test(new TextDecoder().decode(await bytesOf(x))); } catch {} if (pdfa) doc.catalog.delete(N("Metadata"));
  if (!(C.trailerInfo.ID instanceof P.PDFArray)) C.trailerInfo.ID = C.obj([0, 1].map(() => P.PDFHexString.of(hex(crypto.getRandomValues(new Uint8Array(16))).toUpperCase())));
  doc.encrypt({ userPassword: user, ownerPassword: owner, permissions, algorithm: "AES-256" });
  const hide = (fn, o) => {
    const one = (v, set) => (v instanceof P.PDFString || v instanceof P.PDFHexString ? set(P.PDFHexString.of(hex(fn(v.asBytes())).toUpperCase())) : hide(fn, v));
    if (o instanceof P.PDFDict) { const sig = o.get(N("Type")) === N("Sig"); for (const [k, v] of o.entries()) if (!sig || k !== N("Contents")) one(v, (r) => o.set(k, r)); }
    else if (o instanceof P.PDFArray) o.asArray().forEach((v, i) => one(v, (r) => o.set(i, r)));
    else if (o instanceof P.PDFStream) hide(fn, o.dict);
  };
  const E = C.trailerInfo.Encrypt?.tag, loose = [P.PDFStream, P.PDFCatalog, P.PDFPageTree, P.PDFPageLeaf];
  for (const [ref, o] of C.enumerateIndirectObjects()) if (ref.tag !== E && (loose.some((k) => o instanceof k) || ref.generationNumber || (o instanceof P.PDFDict && o.get(N("Type")) === N("Sig")))) hide(C.security.getEncryptFn(ref.objectNumber, ref.generationNumber), o);
  const bytes = await doc.save({ useObjectStreams: true, updateFieldAppearances: false, addDefaultPage: false }), s = shape.get(bytes); if (s && user) s.locked = true; return { bytes, pdfa };
}
/** Rough strength of a password: 0 to 4 and a word. */
export function strength(p) {
  if (!p) return [0, ""]; if (made.has(p)) return [4, CHANCE]; const kinds = [/[a-z]/, /[A-Z]/, /\d/, /[^A-Za-z0-9]/].filter((r) => r.test(p)).length, few = new Set(p).size; let bits = few < 5 ? few * 4 : p.length * Math.log2([0, 26, 40, 64, 90][kinds]);
  if (/^(password|admin|welcome|qwerty|india|1234|abcd|iloveyou)/i.test(p) || /^\d+$/.test(p)) bits = Math.min(bits, 34); if (/^[A-Za-z]+[@#]?\d{1,4}$/.test(p)) bits *= 0.75;
  const k = bits < 30 ? 1 : bits < 50 ? 2 : bits < 70 ? 3 : 4; return [k, ["", "Weak: a computer guesses it quickly", "Fair: add a few more letters", "Good", "Strong"][k]];
}
const protect = {
  each: true, action: "Protect PDF",
  opts: [
    { id: "pw", label: "Password to open", type: "password", hint: "Several unrelated words are easy to remember and hard to guess." }, { id: "pw2", label: "The same again", type: "password" },
    { type: "head", id: "ph", label: "What readers may do" }, { id: "print", label: "Print", type: "check", def: true }, { id: "copy", label: "Copy text and pictures", type: "check", def: true }, { id: "edit", label: "Change the document", type: "check", def: true }, { id: "note", label: "Comment and fill in forms", type: "check", def: true },
    { id: "owner", label: "Separate password to lift these limits", hint: "Honest PDF readers follow the limits, but they are a request, not a lock.", type: "password", show: (o) => !o.print || !o.copy || !o.edit || !o.note },
  ],
  mount(root, tool) {
    let n = 1; const tips = [], api = runner(root, { ...protect, onfiles: (l, f) => { n = l.length; tips.forEach((t) => t.count()); return seals(l, f, "Locking"); } }, tool), ins = [...root.querySelectorAll("input[type=password]")], bar = el("i"), txt = el("span"), box = el("div.meter", { hidden: true, role: "status" }, txt, el("s", {}, bar));
    ins.forEach((i) => i.setAttribute("autocomplete", "new-password")); ins[0].closest(".fld").after(box);
    ins[0].addEventListener("input", () => { const [k, t] = strength(ins[0].value); box.hidden = !k; txt.textContent = t; bar.style.width = k * 25 + "%"; bar.style.background = `var(--${k < 2 ? "red" : k < 3 ? "warn" : "green"})`; });
    const see = el("input", { type: "checkbox", id: "see-pw", onchange: () => ins.forEach((i) => (i.type = see.checked ? "text" : "password")) });
    ins[1].closest(".fld").after(el("div.fld.ck", {}, el("label", { for: "see-pw" }, "Show the passwords"), see));
    const show = () => { const was = see.checked, set = (on) => { see.checked = on; see.dispatchEvent(new Event("change")); }; set(true); return () => set(was); }, go = $(".run .btn", root);
    const next = () => { const to = go.disabled ? $(".drop .btn", root) : go; to.focus(); };
    for (const [fields, at] of [[ins.slice(0, 2), box], [[ins[2]], ins[2].closest(".fld")]]) suggest({ fields, show, next, files: () => n, not: () => ins.filter((i) => !fields.includes(i)).map((i) => i.value) }).then((t) => { if (!t) return; tips.push(t); at.after(t.box); if (at !== box) { const hide = () => (t.box.hidden = at.hidden); new MutationObserver(hide).observe(at, { attributes: true, attributeFilter: ["hidden"] }); hide(); } }, (e) => console.warn(e));
    $(".step.run", root).before(el("p.note", {}, "Write the password down. Nobody can recover it, not even this site: it never leaves your device."));
    return api;
  },
  async run({ file, of, opts: o }) {
    const limits = !(o.print && o.copy && o.edit && o.note), big = (s) => new TextEncoder().encode(s || "").length > 127;
    if (!o.pw && !limits) throw new UserError("Type a password to open the file, or untick something readers may not do.");
    if (o.pw && o.pw !== o.pw2) throw new UserError("The two passwords are not the same."); if (big(o.pw) || big(o.owner)) throw new UserError("The password is too long. Use at most 127 characters.");
    if (limits && !o.owner) throw new UserError("Type a separate password for the limits, or tick everything again."); if (limits && o.owner === o.pw) throw new UserError("The password for the limits must differ from the one that opens the file.");
    const { bytes, pdfa } = await lockPdf(await openLib(file.bytes), { user: o.pw || "", owner: limits ? o.owner : undefined, permissions: { printing: o.print ? "highResolution" : false, copying: !!o.copy, modifying: !!o.edit, documentAssembly: !!o.edit, annotating: !!o.note, fillingForms: !!o.note, contentAccessibility: true } });
    const known = [["Password to open", o.pw], ["Password to lift the limits", limits && o.owner]].filter(([, p]) => p && made.has(p)); // only the ones suggested here
    const back = await openJs(bytes, o.pw || "").catch(() => null); if (!back || (file.pages && back.numPages !== file.pages)) throw new Error("the locked file did not pass its check"); await back.loadingTask.destroy();
    return { outs: [out(`${stem(file.name)}-protected.pdf`, bytes)], note: `${o.pw ? "Locked with AES-256. Keep the password safe: it cannot be recovered." : "Anyone can open this file. Only the limits are set, and some programs ignore them."}${file.wasLocked ? " The old password no longer applies." : ""}${pdfa ? " The PDF/A mark was removed, because an archive PDF may not be locked." : ""}`, html: known.length ? keepsake(known, of) : null };
  },
};
const unlock = {
  each: true, action: "Unlock PDF",
  opts: [{ id: "right", label: "I may remove this lock", hint: "The file is mine, or its owner agreed. You need to know the password if it has one to open.", type: "check" }],
  async run({ file, of, opts: o }) {
    if (!o.right) throw new UserError("Please confirm first that you may remove the lock."); if (!file.wasLocked) throw of > 1 ? trouble(`“${file.name}” is not locked, so it was left as it is.`, "same") : new UserError(`“${file.name}” has no password and no limits, so there is nothing to unlock.`);
    return { outs: [out(`${stem(file.name)}-unlocked.pdf`, file.bytes)], note: of > 1 ? "The new copies have no password and no limits. Anyone can open them." : file.password ? "The password is gone. Anyone can open this copy." : "The limits on printing, copying and editing are gone." };
  },
};

/* ---------- Clean ---------- */
const RISKY = /^(JavaScript|Launch|SubmitForm|ImportData|ResetForm|Rendition|Movie|Sound|GoToE|RichMediaExecute|SetOCGState|Trans)$/;
const sanitize = {
  each: true, action: "Remove hidden data", onfiles: (files, f) => seals(files, f, "Cleaning"),
  opts: [
    { id: "meta", label: "Author, dates and other details", type: "check", def: true }, { id: "js", label: "Scripts and automatic actions", type: "check", def: true }, { id: "files", label: "Attached files", type: "check", def: true },
    { id: "hidden", label: "Hidden comments, thumbnails and editor data", type: "check", def: true }, { id: "notes", label: "All visible comments too", hint: "Form boxes stay.", type: "check" }, { id: "links", label: "Links to websites too", type: "check" },
  ],
  async run({ file, opts: o }) {
    const P = await lib(), N = P.PDFName.of, d = await openLib(file.bytes), C = d.context, cat = d.catalog, found = [], add = (what, n, t) => n && found.push([what, t || `${n} removed`]), D = (x) => { x = C.lookup(x); return x instanceof P.PDFDict ? x : null; }, S = (x) => C.lookup(x)?.decodeText?.() || "";
    // Every dictionary in the file, nested ones included.
    const all = []; { const st = C.enumerateIndirectObjects().map(([, v]) => v), seen = new Set(); while (st.length) { const v = st.pop(); if (!v || v instanceof P.PDFRef || seen.has(v)) continue; if (v instanceof P.PDFDict) { seen.add(v); all.push(v); st.push(...v.values()); } else if (v instanceof P.PDFArray) { seen.add(v); st.push(...v.asArray()); } else if (v instanceof P.PDFStream) st.push(v.dict); } }
    const drop = (k) => { let n = 0; for (const x of all) if (x.has(N(k))) { x.delete(N(k)); n++; } return n; }, names = D(cat.get(N("Names"))); let att = 0, hid = 0, com = 0, web = 0;
    if (o.meta) {
      const had = Object.entries(readInfo(d)).filter(([, v]) => v); add("Details", had.length, had.map(([k, v]) => `${k}: ${v instanceof Date ? v.toLocaleDateString(dayWay, { day: "numeric", month: "short", year: "numeric" }) : v}`).join("; ").slice(0, 300) + ". Removed."); delete C.trailerInfo.Info; delete C.trailerInfo.ID;
      add("Hidden XMP records", drop("Metadata")); drop("LastModified");
    }
    if (o.exif ?? o.meta) add("Place, time and camera in photos", (await import("./privacy.js")).barePhotos(d, P));
    if (o.js) {
      let n = 0, k = 0; if (names?.has(N("JavaScript"))) { names.delete(N("JavaScript")); n++; }
      for (const x of all) { const a = D(x.get(N("A"))); if (a && RISKY.test(S(a.get(N("S"))))) { x.delete(N("A")); n++; } else if (a?.has(N("Next"))) { a.delete(N("Next")); n++; } }
      const oa = cat.has(N("OpenAction")) && D(cat.get(N("OpenAction"))); if (oa && S(oa.get(N("S"))) !== "GoTo") k++; cat.delete(N("OpenAction"));
      add("Scripts and risky buttons", n); add("Actions that run by themselves", k + drop("AA")); add("XFA form programs", drop("XFA"));
    }
    if (o.files) { const ef = names && D(names.get(N("EmbeddedFiles"))); if (ef) { try { att += d.getAttachments().length || 1; } catch { att++; } names.delete(N("EmbeddedFiles")); } cat.delete(N("Collection")); drop("AF"); }
    const gone = new Set();
    for (const p of d.getPages()) {
      const list = p.node.Annots(); if (!list) continue;
      p.node.set(N("Annots"), C.obj(list.asArray().filter((r) => {
        const a = D(r); if (!a) return false; const s = S(a.get(N("Subtype"))), F = num(a, "F", 0), act = D(a.get(N("A")));
        if (o.files && s === "FileAttachment") return void att++; if (o.js && /^(RichMedia|Screen|Movie|Sound|3D)$/.test(s)) return void hid++;
        if (o.hidden && !/^(Widget|Popup|Link)$/.test(s) && F & 34) return void hid++;
        if (o.notes && !/^(Widget|Link)$/.test(s)) return void (s !== "Popup" && com++);
        if (o.links && s === "Link" && act && /^(URI|GoToR|Launch)$/.test(S(act.get(N("S"))))) return void web++;
        return true;
      })));
      const kept = new Set(p.node.Annots().asArray().map(D)); for (const r of list.asArray()) { const a = D(r); if (a && !kept.has(a)) gone.add(a); }
    }
    // The small window of a comment, its answers and the outline for screen readers still point at what was taken out, and would keep its words or its file alive.
    if (gone.size) { for (const p of d.getPages()) { const l = p.node.Annots(); if (l) p.node.set(N("Annots"), C.obj(l.asArray().filter((r) => !gone.has(D(D(r)?.get(N("Parent"))))))); } for (const a of gone) for (const k of a.keys()) a.delete(k); }
    if (o.links) for (const x of all) { const a = D(x.get(N("A"))); if (a && x.has(N("Title")) && S(a.get(N("S"))) === "URI") { x.delete(N("A")); web++; } }
    add("Attached files", att); add("Hidden or multimedia comments", hid); add("Comments", com); add("Web links", web);
    if (o.hidden) { add("Page thumbnails", drop("Thumb")); let e = drop("PieceInfo"); for (const k of ["SpiderInfo", "Threads"]) if (cat.has(N(k))) { cat.delete(N(k)); e++; } add("Editor data", e); }
    pruneFields(d); await d.flush(); const count = () => C.enumerateIndirectObjects().filter(([, v]) => !/ObjStm|XRef/.test(S(v?.dict?.get?.(N("Type"))))).length, before = count(), bytes = await (o.meta ? saveBare(d) : savePdf(d)); add("Data nothing uses any more", Math.max(0, before - count()));
    const oc = D(cat.get(N("OCProperties")))?.has(N("OCGs"));
    return { outs: [out(`${stem(file.name)}-clean.pdf`, bytes)], note: `${found.length ? "" : "Nothing hidden was found. "}What is printed on the pages is not changed: use Redact PDF for that.${oc ? " This PDF has layers, which may hold content that is switched off. Flatten to pictures to be sure." : ""}`, html: found.length ? table(["Found", "Result"], found) : null };
  },
};

/* ---------- Fingerprint ---------- */
/** MD5, which browsers do not offer. Told how far it is every 4 MB, so the page stays alive. */
export async function md5(b, say) {
  const K = Int32Array.from({ length: 64 }, (_, i) => Math.floor(Math.abs(Math.sin(i + 1)) * 4294967296)), R = [7, 12, 17, 22, 5, 9, 14, 20, 4, 11, 16, 23, 6, 10, 15, 21], n = b.length, full = n - (n % 64), tail = new Uint8Array(n % 64 < 56 ? 64 : 128), M = new Int32Array(16), H = Int32Array.of(0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476), tv = new DataView(tail.buffer);
  tail.set(b.subarray(full)); tail[n % 64] = 128; tv.setUint32(tail.length - 8, (n * 8) >>> 0, true); tv.setUint32(tail.length - 4, Math.floor(n / 536870912), true);
  const eat = (v, from, end) => {
    for (let o = from; o < end; o += 64) {
      for (let i = 0; i < 16; i++) M[i] = v.getInt32(o + i * 4, true); let [A, B, C, D] = H;
      for (let i = 0; i < 64; i++) { const q = i >> 4, f = q === 0 ? (B & C) | (~B & D) : q === 1 ? (D & B) | (~D & C) : q === 2 ? B ^ C ^ D : C ^ (B | ~D), g = (q === 0 ? i : q === 1 ? 5 * i + 1 : q === 2 ? 3 * i + 5 : 7 * i) & 15, x = (f + A + K[i] + M[g]) | 0, r = R[q * 4 + (i & 3)]; A = D; D = C; C = B; B = (B + ((x << r) | (x >>> (32 - r)))) | 0; }
      H[0] += A; H[1] += B; H[2] += C; H[3] += D;
    }
  };
  const all = new DataView(b.buffer, b.byteOffset, n), step = 4194304; for (let o = 0; o < full; o += step) { eat(all, o, Math.min(full, o + step)); if (full > step) { say?.(o / full); await tick(); } } eat(tv, 0, tail.length);
  const r = new DataView(new ArrayBuffer(16)); H.forEach((x, i) => r.setInt32(i * 4, x, true)); return hex(new Uint8Array(r.buffer));
}
const print = {
  accept: "*", raw: true, damaged: true, action: "Work out fingerprints",
  opts: [{ id: "want", label: "Fingerprint to compare with", type: "text", hint: "Optional. Paste the code you were given; any of the four kinds works." }],
  async run({ files, opts: o, progress }) {
    const line = o.want.match(/(?<![0-9a-f])(?:[0-9a-f]{128}|[0-9a-f]{64}|[0-9a-f]{40}|[0-9a-f]{32})(?![0-9a-f])/i), want = line ? line[0].toLowerCase() : o.want.toLowerCase().replace(/^\s*(sha-?\d+|md5)\s*[:=]?\s*(?=[0-9a-f]{8})/, "").replace(/[^0-9a-f]/g, ""), sets = [], text = []; let hit = null;
    // Files of the same name are told apart by their place in the list.
    const called = (f, i) => (files.some((x) => x !== f && x.name === f.name) ? `${f.name} (file ${i + 1})` : f.name);
    if (o.want.trim() && ![32, 40, 64, 128].includes(want.length)) throw new UserError("The code to compare is not complete. It should have 32, 40, 64 or 128 characters.");
    for (const [i, f] of files.entries()) {
      progress(i / files.length, f.name); const b = new Uint8Array(await f.file.arrayBuffer()), h = [], rows = [], name = called(f, i); for (const k of ["SHA-256", "SHA-1", "SHA-512"]) h.push([k, hex(new Uint8Array(await crypto.subtle.digest(k, b)))]); h.push(["MD5", await md5(b, (p) => progress((i + 0.2 + p * 0.8) / files.length, f.name))]);
      text.push(`${name} (${b.length} bytes)`, ...h.map(([k, v]) => `${k}: ${v}`), "");
      for (const [k, v] of h) { const same = want && v === want; if (same) hit = [name, k]; rows.push([el("span", { style: { whiteSpace: "nowrap" } }, k), el("code", {}, v, same && el("b.good", {}, " matches"))]); }
      sets.push([name, table(["Kind", "Fingerprint"], rows)]);
    }
    return { outs: [out(`${stem(files[0].name)}-fingerprint.txt`, text.join("\r\n"))], note: want ? (hit ? `Match: ${hit[0]} has this ${hit[1]} fingerprint, so it is the same file.${/MD5|SHA-1$/.test(hit[1]) ? " MD5 and SHA-1 can be forged on purpose. Ask for SHA-256 if trust matters." : ""}` : `No match. ${files.length > 1 ? "None of the files has" : "The file does not have"} this fingerprint: it was changed, or the code belongs to another file.`) : "If one bit of the file changes, these codes change completely. Send the SHA-256 along so others can check their copy.", html: files.length > 1 ? el("div", {}, sets.flatMap(([n, t]) => [el("h3", { dir: "auto", style: { overflowWrap: "anywhere", marginTop: "24px" } }, n), t])) : sets[0][1] };
  },
};

export default { "compress-pdf": compress, "pdf-size-analyzer": analyse, "repair-pdf": repair, "ocr-pdf": ocrPdf, "grayscale-pdf": greyscale, "dark-mode-pdf": dark, "flatten-pdf": flatten, "protect-pdf": protect, "unlock-pdf": unlock, "sanitize-pdf": sanitize, "pdf-fingerprint": print };
