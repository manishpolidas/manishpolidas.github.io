// PDF to other formats.
import { L, UserError, langOptions, langStart, keepLang, glue, isRtl, blocks, esc, el, openJs, openLib, out, pages, pageText, plural, readPage, render, rows, stem, tick, toBlob, toBytes } from "./core.js";
import { PROSE, cut, docxOf, docxPics, epubOf, htmlOf, merged, numberLists, numberOf, pptxOf, textBoxes, unmarked, xlsxOf } from "./office-out.js";
import { Tiff } from "./tiff-out.js";
import { until } from "./stop.js";

/* ---------- Shared options ---------- */
/** One line above the options when the letters of a file come out wrong. */
const oddText = (files, f) => import("./copyable.js").then((m) => m.hint(files, f.box)).catch(() => {});
const PAGES = { id: "pages", label: "Pages", type: "text", placeholder: "All, or 1-3, 5, 8-last", pick: "order" };
const ALLDPI = [72, 100, 150, 200, 300, 400, 600];
const DPI = (def, list, show) => ({ id: "dpi", label: "Sharpness", hint: "150 for screens, 300 for print", type: "select", def: String(def), options: list.map((d) => [String(d), d + " dpi"]), show });
const OCR = [
  { id: "ocr", label: "Read scanned pages (OCR)", hint: "Works page by page, on this device. “Always” helps when copied text comes out as nonsense", type: "select", def: "auto", options: [["auto", "Automatic"], ["always", "Always, every page"], ["off", "Off"]] },
  { id: "langs", label: "Language of the scan", type: "select", def: langStart({ before: true }), options: langOptions({ before: true }), show: (o) => o.ocr !== "off" },
];
const HEADS = { id: "heads", label: "Leave out page numbers and repeated headings", hint: "Only lines that come back on most pages", type: "check", def: true };
const within = (l, f) => l.map((x) => ({ ...x, show: (o) => f(o) && (!x.show || x.show(o)) }));
const list = (ix) => (ix.length > 8 ? ix.slice(0, 8).join(", ") + " and more" : ix.join(", "));
const pad = (i, n) => String(i + 1).padStart(String(n).length, "0");
const iOS = /iP(hone|ad|od)/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1), AREA = iOS ? 16.7e6 : 160e6, SIDE = 32767;
const MIME = { jpg: "image/jpeg", png: "image/png", webp: "image/webp" };
/** Scale of a page at some dpi. A page this browser cannot hold is refused, with the setting that would work. */
function scaleFor(pg, dpi, n, { side = SIDE, area = AREA } = {}) {
  const v = pg.getViewport({ scale: 1 }), s = dpi / 72; if (v.width * s <= side && v.height * s <= side && v.width * v.height * s * s <= area) return s;
  const best = Math.min(side / Math.max(v.width, v.height), Math.sqrt(area / (v.width * v.height))) * 72, ok = ALLDPI.filter((d) => d <= best).pop();
  throw new UserError(`Page ${n} measures ${Math.round((v.width / 72) * 2.54)} × ${Math.round((v.height / 72) * 2.54)} cm, which is too large for this browser at ${dpi} dpi. ${ok ? `Choose ${ok} dpi or less.` : "It cannot be saved as one picture here."}`);
}
const free = (c) => { c.width = c.height = 0; };
const webpOk = (b, t) => { if (t === "webp" && b.type !== MIME.webp) throw new UserError("This browser cannot write WebP pictures. Choose JPG or PNG instead."); return b; };
/** Opens the PDF, runs fn, closes it whatever happens. */
const open = async (f, fn) => { const d = await openJs(f.bytes); try { return await fn(d); } finally { await d.loadingTask.destroy(); } };

/* ---------- Pictures of pages ---------- */
/** Notes the sharpness in a JPG or PNG, so that it prints at the size of the page. */
const marked = async (b, dpi) => (await import("./photo.js")).withDpi(b, dpi);
const picTool = (ext, opts) => ({
  each: true, opts: [{ ...PAGES, pick: true }, DPI(150, ALLDPI), ...opts], action: "Make pictures",
  run: ({ file: f, opts: o, progress }) => open(f, async (d) => {
    const ix = pages(o.pages, d.numPages), res = [];
    for (const [k, i] of ix.entries()) {
      progress(k / ix.length, `Drawing page ${i + 1}`);
      const p = await d.getPage(i + 1); let c = await render(p, { scale: scaleFor(p, +o.dpi, i + 1, ext === "webp" ? { side: 16383 } : {}), max: Infinity, bg: o.clear ? "rgba(0,0,0,0)" : "#fff" });
      if (o.grey) { const g = c.getContext("2d"), step = Math.max(1, Math.floor(4e6 / c.width)); for (let y = 0; y < c.height; y += step) { const im = g.getImageData(0, y, c.width, Math.min(step, c.height - y)), a = im.data; for (let q = 0; q < a.length; q += 4) a[q] = a[q + 1] = a[q + 2] = (a[q] * 77 + a[q + 1] * 150 + a[q + 2] * 29) >> 8; g.putImageData(im, 0, y); } }
      res.push(out(`${stem(f.name)}-${pad(i, d.numPages)}.${ext}`, await marked(webpOk(await toBlob(c, MIME[ext], o.q ? o.q / 100 : undefined), ext), +o.dpi), { note: `${c.width} × ${c.height}` })); free(c); p.cleanup();
    }
    return res;
  }),
});
const Q = { id: "q", label: "Quality", type: "range", def: 88, min: 30, max: 100, step: 1, unit: "%" }, GREY = { id: "grey", label: "Shades of grey", type: "check" };
const CLEAR = { id: "clear", label: "See-through background", hint: "Where the page has no paper colour of its own", type: "check" };

const bw = (o) => o.mode === "bw";
const tiff = {
  each: true, action: "Make TIFF",
  opts: [PAGES, DPI(300, ALLDPI), { id: "split", label: "Files", type: "select", def: "one", options: [["one", "One TIFF with all pages"], ["each", "One TIFF for each page"]] }, { id: "mode", label: "Colours", type: "select", def: "rgb", options: [["rgb", "Colour"], ["grey", "Shades of grey"], ["bw", "Black and white"]] },
    { id: "pack", label: "Packing", hint: "None of these loses quality", type: "select", def: "lzw", options: [["lzw", "LZW, opens everywhere"], ["deflate", "Deflate, smaller"], ["packbits", "PackBits"], ["none", "None"]], show: (o) => !bw(o) },
    { id: "packBw", label: "Packing", type: "select", def: "g4", options: [["g4", "CCITT G4 (fax), smallest"], ["lzw", "LZW"], ["packbits", "PackBits"]], show: bw },
    { id: "dither", label: "Show pictures as dots", hint: "Better for photos, larger file. Leave off for text", type: "check", show: bw },
    { id: "level", label: "Darkness", hint: "Higher turns more grey into black", type: "range", def: 55, min: 20, max: 90, step: 1, unit: "%", show: (o) => bw(o) && !o.dither }],
  run: ({ file: f, opts: o, progress }) => open(f, async (d) => {
    const mk = () => new Tiff({ mode: o.mode, pack: bw(o) ? o.packBw : o.pack, level: (o.level / 100) * 255, dither: bw(o) && o.dither }), ix = pages(o.pages, d.numPages), res = [], c = el("canvas"); let t = mk();
    for (const [k, i] of ix.entries()) {
      const p = await d.getPage(i + 1), vp = p.getViewport({ scale: scaleFor(p, +o.dpi, i + 1, { area: Infinity }) }), w = Math.max(1, Math.round(vp.width)), h = Math.max(1, Math.round(vp.height)), rows = Math.max(16, Math.ceil(3e5 / w)), step = Math.min(h, rows * Math.max(1, Math.floor((iOS ? 6e6 : 12e6) / w / rows))); // packed in small strips, so that the page stays alive
      t.page(w, h, +o.dpi);
      for (let y = 0; y < h; y += step) {
        c.width = w; c.height = Math.min(step, h - y); const g = c.getContext("2d", { willReadFrequently: true });
        const r = p.render({ canvas: c, canvasContext: g, viewport: vp, transform: [1, 0, 0, 1, 0, -y], background: "#fff" }); await until(r.promise, () => r.cancel());
        for (let q = 0; q < c.height; q += rows) { progress((k + (y + q) / h) / ix.length, `Drawing page ${i + 1}`); await t.strip(g.getImageData(0, q, w, Math.min(rows, c.height - q)).data); await tick(); }
      }
      p.cleanup(); if (t.at > 4e9) throw new UserError("A TIFF can hold at most 4 GB. Choose fewer pages or a lower sharpness.");
      if (o.split === "each") { res.push(out(`${stem(f.name)}-${pad(i, d.numPages)}.tif`, t.end(), { note: `${w} × ${h}` })); t = mk(); }
    }
    free(c); if (o.split !== "each") res.push(out(stem(f.name) + ".tif", t.end(), { note: plural(ix.length, "page") }));
    return res;
  }),
};

const long = {
  each: true, action: "Join pages",
  opts: [PAGES, { id: "fmt", label: "Format", type: "select", def: "jpg", options: [["jpg", "JPG"], ["png", "PNG"], ["webp", "WebP"]] }, { id: "w", label: "Width", hint: "The height follows from the pages", type: "select", def: "1240", options: [["800", "800 px"], ["1240", "1240 px"], ["1654", "1654 px"], ["2480", "2480 px"]] }, { id: "gap", label: "Space between pages, in px", type: "number", def: 0, min: 0, max: 200 }, { id: "bg", label: "Colour of the space", type: "color", def: "#d9d9d9", show: (o) => o.gap > 0 }, { ...Q, show: (o) => o.fmt !== "png" }],
  run: ({ file: f, opts: o, progress }) => open(f, async (d) => {
    const ix = pages(o.pages, d.numPages), gap = +o.gap || 0, side = o.fmt === "webp" ? 16383 : SIDE, ratio = []; let W = +o.w, note = "";
    for (const i of ix) { const v = (await d.getPage(i + 1)).getViewport({ scale: 1 }); ratio.push(v.height / v.width); }
    const H = (r) => Math.max(1, Math.round(W * r)), fits = () => { const h = ratio.reduce((s, r) => s + H(r), 0) + gap * (ix.length - 1); return h <= side && h * W <= AREA; };
    while (!fits() && W > 640) W = Math.max(640, W - 20); if (W < +o.w) note = `Made ${W} px wide, because browsers cannot draw a taller picture.`;
    const parts = [[]]; let y = 0;
    ratio.forEach((r, k) => { const h = H(r); if (h > side || h * W > AREA) throw new UserError(`Page ${ix[k] + 1} is too tall for one picture.`); if (y && (y + gap + h > side || (y + gap + h) * W > AREA)) { parts.push([]); y = 0; } y += y ? gap : 0; parts[parts.length - 1].push({ i: ix[k], h, y }); y += h; });
    if (parts.length > 1) note = `Too long for one picture, so it was cut between pages into ${parts.length} pictures, ${W} px wide.`;
    const res = []; let n = 0;
    for (const [k, p] of parts.entries()) {
      const c = el("canvas"), l = p[p.length - 1]; c.width = W; c.height = l.y + l.h; const g = c.getContext("2d"); g.fillStyle = o.bg || "#fff"; g.fillRect(0, 0, c.width, c.height);
      for (const q of p) { progress(n++ / ix.length, `Drawing page ${q.i + 1}`); const pg = await d.getPage(q.i + 1), im = await render(pg, { width: W, max: AREA }); g.drawImage(im, 0, q.y, W, q.h); free(im); pg.cleanup(); }
      res.push(out(`${stem(f.name)}-long${parts.length > 1 ? "-" + (k + 1) : ""}.${o.fmt}`, webpOk(await toBlob(c, MIME[o.fmt], o.q / 100), o.fmt), { note: `${c.width} × ${c.height}` })); free(c);
    }
    return { outs: res, note };
  }),
};

/* ---------- Pictures inside the PDF ---------- */
/** Colours in a JPEG: 1 grey, 3 colour, 4 print colours. */
function jpegParts(b) { for (let i = 2; i < b.length - 9 && b[i] === 0xff;) { const m = b[i + 1]; if (m === 0xff) { i++; continue; } if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return b[i + 9]; i += 2 + (b[i + 2] << 8) + b[i + 3]; } return 0; }
/** pdf.js picture data (1 bit, RGB or RGBA) on a canvas. */
function canvasFrom(g) {
  const c = el("canvas"), { width: w, height: h, data: s } = g; c.width = w; c.height = h; const q = c.getContext("2d");
  if (g.bitmap) { q.drawImage(g.bitmap, 0, 0); return c; }
  const im = q.createImageData(w, h), t = im.data, rb = (w + 7) >> 3;
  if (g.kind === 3) t.set(s.subarray(0, t.length)); else for (let i = 0, b = 0; b < t.length; i++, b += 4) { if (g.kind === 2) { t[b] = s[i * 3]; t[b + 1] = s[i * 3 + 1]; t[b + 2] = s[i * 3 + 2]; } else t[b] = t[b + 1] = t[b + 2] = (s[Math.floor(i / w) * rb + ((i % w) >> 3)] >> (7 - ((i % w) & 7))) & 1 ? 255 : 0; t[b + 3] = 255; }
  q.putImageData(im, 0, 0); return c;
}
const extract = {
  each: true, action: "Find pictures",
  opts: [{ ...PAGES, pick: true }, { id: "min", label: "Skip small pictures", hint: "Icons, lines and bullets", type: "select", def: "40", options: [["0", "Keep all"], ["40", "Under 40 px"], ["100", "Under 100 px"], ["300", "Under 300 px"]] }, { id: "fmt", label: "Pictures that are not JPG", hint: "JPG photos come out exactly as stored", type: "select", def: "png", options: [["png", "Save as PNG"], ["jpg", "Save as JPG"]] }],
  async run({ file: f, opts: o, progress }) {
    const P = await L.lib(), doc = await openLib(f.bytes), np = doc.getPageCount(), ix = pages(o.pages, np), N = (s) => P.PDFName.of(s), ctx = doc.context, found = [], seen = new Set(), dims = new Set(), min = +o.min; let small = 0, big = 0;
    const text = (v) => (v instanceof P.PDFName ? v.decodeText() : ""), num = (v) => v?.asNumber?.() || 0;
    const walk = (res, page, depth) => {
      if (!(res instanceof P.PDFDict) || depth > 6) return;
      for (const x of [res.lookup(N("XObject")), res.lookup(N("Pattern"))]) if (x instanceof P.PDFDict) for (const [, ref] of x.entries()) {
        const s = ctx.lookup(ref), key = ref instanceof P.PDFRef ? ref.tag : s; if (!s?.dict || seen.has(key)) continue; seen.add(key);
        if (text(s.dict.lookup(N("Subtype"))) !== "Image") { walk(s.dict.lookup(N("Resources")), page, depth + 1); continue; }
        const w = num(s.dict.lookup(N("Width"))), h = num(s.dict.lookup(N("Height")));
        if (!w || !h) continue; dims.add(w + "x" + h); if (Math.min(w, h) < min) small++; else found.push({ s, ref, w, h, page });
      }
    };
    for (const i of ix) walk(doc.getPage(i).node.Resources(), i, 0);
    const outs = [], hash = new Set(), rest = [];
    const add = async (page, b, ext, note) => { const h = String(new Uint8Array(await crypto.subtle.digest("SHA-256", b))); if (!hash.has(h)) { hash.add(h); outs.push({ page, b, ext, note }); } };
    for (const x of found) {
      const fl = x.s.dict.lookup(N("Filter")), names = fl instanceof P.PDFArray ? fl.asArray().map((q) => text(ctx.lookup(q))) : [text(fl)]; let b = null;
      if (names.pop() === "DCTDecode") try { b = x.s.contents; if (names.length) b = P.decodePDFRawStream(P.PDFRawStream.of(ctx.obj({ Filter: names }), b)).decode(); } catch { b = null; }
      if (b?.[0] === 0xff && ["SMask", "Mask", "Decode"].every((k) => !x.s.dict.lookup(N(k))) && [1, 3].includes(jpegParts(b))) await add(x.page, b, "jpg", `${x.w} × ${x.h}, original`); else rest.push(x);
    }
    const save = async (c, page) => {
      const g = c.getContext("2d"), a = g.getImageData(0, 0, c.width, c.height).data, jpg = o.fmt === "jpg"; let clear = false; for (let i = 3; i < a.length; i += 4) if (a[i] < 250) { clear = true; break; }
      if (jpg && clear) { g.globalCompositeOperation = "destination-over"; g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); }
      await add(page, await toBytes(c, jpg ? MIME.jpg : MIME.png, 0.92), jpg ? "jpg" : "png", `${c.width} × ${c.height}${clear && !jpg ? ", see-through" : ""}`); free(c);
    };
    // Everything else is put alone on a page of its own size, so the PDF engine does the decoding.
    for (let k = 0; k < rest.length; k += 10) {
      const m = await P.PDFDocument.create(), cp = P.PDFObjectCopier.for(ctx, m.context), use = [];
      for (const x of rest.slice(k, k + 10)) {
        if (x.w * x.h > AREA || Math.max(x.w, x.h) > SIDE) { big++; continue; }
        const pg = m.addPage([x.w, x.h]), ref = x.ref instanceof P.PDFRef ? cp.copy(x.ref) : m.context.register(cp.copy(x.s));
        pg.node.set(N("Resources"), m.context.obj({ XObject: { I: ref } })); pg.node.set(N("Contents"), m.context.register(m.context.stream(`${x.w} 0 0 ${x.h} 0 0 cm /I Do`))); use.push(x);
      }
      if (use.length) await open({ bytes: await m.save() }, async (d) => { for (const [i, x] of use.entries()) { progress((k + i) / rest.length, `Saving picture ${k + i + 1} of ${rest.length}`); await save(await render(await d.getPage(i + 1), { scale: 1, max: Infinity, bg: "rgba(0,0,0,0)" }), x.page); } });
    }
    // Pictures written straight into the page.
    const { OPS } = await L.js();
    await open(f, async (d) => { for (const i of ix) { const pg = await d.getPage(i + 1), ol = await pg.getOperatorList(); for (let k = 0; k < ol.fnArray.length; k++) { const a = ol.argsArray[k], held = ol.fnArray[k] === OPS.paintImageXObject; if (held ? dims.has(a[1] + "x" + a[2]) : ol.fnArray[k] !== OPS.paintInlineImageXObject) continue; const g = held ? await new Promise((r) => (a[0].startsWith("g_") ? pg.commonObjs : pg.objs).get(a[0], r)) : a[0]; if (!g) continue; if (Math.min(g.width, g.height) < min) small++; else await save(canvasFrom(g), i); } pg.cleanup(); } });
    const note = [small && `${plural(small, "small picture")} skipped.`, big && `${plural(big, "picture")} too large for this browser.`].filter(Boolean).join(" "), nth = {};
    if (!outs.length) throw new UserError(`No pictures were found in “${f.name}”. ${note ? note + " " : ""}Drawings made of lines are not pictures: use PDF to PNG for those.`);
    return { outs: outs.sort((a, b) => a.page - b.page).map((x) => out(`${stem(f.name)}-page${pad(x.page, np)}-${(nth[x.page] = (nth[x.page] || 0) + 1)}.${x.ext}`, x.b, { note: x.note })), note };
  },
};

/* ---------- Reading pages ---------- */
const CHAPTER = /^\W*(?:chapter|part|section|unit|lesson|module|appendix|exercise|kapitel|teil|abschnitt|chapitre|partie|leçon|cap[ií]tulo|parte|lecci[oó]n|unidad|capitolo|hoofdstuk|rozdział|глава|часть|урок|अध्याय|पाठ|भाग|الفصل|الباب|第)(?![\p{L}])[^\p{L}]*#/iu;
/** Drops lines at the top and bottom that come back on most pages. The first page keeps its heading, not its number, and "Chapter 3" stays where it stands for the first time. */
function dropRepeats(ps) {
  if (ps.length < 3) return;
  const key = (r) => r.segs.map((s) => s.text.trim()).join(" ").replace(/\d+/g, "#"), edge = (p) => rows(p.items).filter((r) => r.y < p.h * 0.09 || r.y > p.h * 0.915), id = (i) => i.s.trim() + Math.round(i.x) + "," + Math.round(i.y), seen = {};
  for (const p of ps) for (const k of new Set(edge(p).map(key))) seen[k] = (seen[k] || 0) + 1;
  // Rows of a table can look alike too, such as "12 05/12/2025 10,084.00". Where more than one number changes it is not a page number.
  const nums = {}; for (const p of ps) for (const r of edge(p)) (nums[key(r)] ||= []).push(r.segs.map((s) => s.text).join(" ").match(/\d+/g) || []);
  const row = (k) => nums[k][0].filter((x, i) => nums[k].some((l) => l[i] !== x)).length > 1;
  // A heading that counts up, such as "Chapter 3": it says so, or its letters are larger than those of the text.
  const sizes = ps.flatMap((p) => p.items.filter((i) => i.s.trim()).map((i) => i.size)).sort((a, b) => a - b), usual = sizes[sizes.length >> 1] || 0, had = new Set();
  const heads = (r, k, p) => { if (!/#/.test(k) || r.y > p.h * 0.5 || !/\p{L}/u.test(k) || /^\W*(?:page|pg|seite|pagina|página|strana|sivu|side|sida|стр\p{L}*|पृष्ठ)(?!\p{L})/iu.test(k)) return false; if (!CHAPTER.test(k) && !(r.size > usual * 1.25)) return false; const t = r.segs.map((s) => s.text.trim()).join(" "); return !had.has(t) && had.add(t); };
  ps.forEach((p, n) => { const drop = new Set(); for (const r of edge(p)) { const k = key(r); if (heads(r, k, p)) continue; if (seen[k] >= Math.max(3, ps.length * 0.6) && (n || /#/.test(k)) && !row(k)) for (const i of r.its) drop.add(id(i)); } if (drop.size) p.items = p.items.filter((i) => !drop.has(id(i))); });
}
/** Reads the chosen pages, scans included, hands them to fn and tells what was read by OCR. how: {pics, plain (no blocks), heads}, or a function of the options. */
const using = (fn, how = {}) => (x) => open(x.file, async (d) => {
  const { file: f, opts: o, progress } = x, h = typeof how === "function" ? how(o) : how, ix = pages(o.pages, d.numPages), ps = [], left = [], odd = [];
  for (const [k, i] of ix.entries()) {
    const say = (p, t) => progress(((k + p) / ix.length) * 0.8, t); say(0, `Reading page ${i + 1}`);
    const r = await readPage(await d.getPage(i + 1), { ocr: o.ocr, langs: o.langs, onProgress: (p) => say(p, `Reading the picture of page ${i + 1}`) }); if (r.scanned) { const ws = r.items.filter((x) => x.s.trim() && x.conf != null); if (ws.length && (await import("./script.js")).poor(ws)) odd.push(i + 1); else keepLang(o.langs); }
    if (r.needs) left.push(i + 1); r.draw.ink = []; ps.push({ no: i + 1, pg: r.page, draw: r.draw, items: r.items, w: r.w, h: r.h, scan: r.scanned }); await tick();
  }
  if (h.heads ?? o.heads) dropRepeats(ps);
  if (!h.plain) for (const [k, p] of ps.entries()) {
    progress(0.8 + (k / ps.length) * 0.15, `Setting out page ${p.no}`);
    p.blocks = (await blocks(p.pg, { its: p.items, draw: p.draw, pics: h.pics })).blocks; const pics = p.blocks.filter((b) => b.type === "pic"), drawnAs = {};
    for (const b of pics) b.png = await cut((drawnAs[!!b.words] ||= await render(p.pg, { scale: Math.min(3, Math.sqrt(12e6 / (p.w * p.h))), noText: !b.words })), b); Object.values(drawnAs).forEach(free); await tick();
  }
  if (!h.empty && !ps.some((p) => p.items.some((i) => i.s.trim()))) throw new UserError(left.length ? `“${f.name}” is a scan: its pages are pictures without text. Set “Read scanned pages (OCR)” to Automatic.` : `No text was found in “${f.name}”.`);
  { const used = [...new Set(ps.flatMap((p) => (p.blocks || []).map((b) => b.head).filter((n) => n > 0)))].filter(Number.isInteger).sort(), over = []; for (const p of ps) for (const b of p.blocks || []) if (b.type !== "table" && b.head > 0) { b.rank = used[0] + used.indexOf(b.head); while (over.length && over.at(-1).rank >= b.rank) over.pop(); b.head = over.length ? over.at(-1).head + 1 : b.rank; over.push(b); } } // no step is left out between two headings. rank: by the size of the letters alone
  const y = await fn({ ...x, pages: ps, doc: d }), read = ps.filter((p) => p.scan).map((p) => p.no);
  return { ...(odd.length && { warn: "Look at this first" }), outs: y.outs || y, html: y.html, note: [odd.length && `Page ${list(odd)} ${odd.length > 1 ? "were" : "was"} not read well. If the writing is in another language, choose it under Language of the scan and make the file again.`, y.note, read.length && `Read with OCR: page ${list(read)}. Check names and figures.`, left.length && `Left out, because OCR is off: page ${list(left)}.`].filter(Boolean).join(" ") };
});
const same = (a, b) => a.length === b.length && a.every((c, i) => (c?.text || "") === (b[i]?.text || ""));
/** Does table t go on where p stopped? 1: yes, 2: yes, and its first row repeats the header. */
const carriesOn = (p, t, top) => p.cols.length !== t.cols.length ? 0 : same(p.cells[0], t.cells[0]) ? 2 : top && Math.abs(p.x - t.x) < 25 && Math.abs(p.x2 - t.x2) < 40 && !(t.head && t.cells[0].every((c) => !c?.text || c.runs.every((r) => r.bold || !r.s.trim()))) ? 1 : 0;
/** All pages as one flow: a sentence cut by the page edge is joined again. */
function flow(ps) {
  const o = [];
  for (const p of ps) p.blocks.forEach((b, k) => {
    const l = o[o.length - 1], c = !k && l?.type === "table" && b.type === "table" && carriesOn(l, b, true); if (c) { o[o.length - 1] = { ...l, cells: l.cells.concat(b.cells.slice(c - 1)) }; return; }
    if (k || l?.type !== "p" || b.type !== "p" || b.bullet || l.toc || !/^\p{Ll}/u.test(b.text) || /[.!?:।]$/.test(l.text)) return o.push(b);
    const e = l.runs[l.runs.length - 1]; e.s = /[a-z]-$/.test(e.s) ? e.s.slice(0, -1) : e.s + glue(e.s, b.text); l.runs.push(...b.runs); l.text += glue(l.text, b.text) + b.text;
  });
  return o;
}
const infoOf = (d) => d.getMetadata().then((m) => m.info || {}, () => ({})), titleOf = async (d, f) => (await infoOf(d)).Title?.trim() || stem(f.name);

/* ---------- Word ---------- */
const edit = (o) => o.mode === "edit";
const wordEdit = using(async ({ pages: ps, doc, file: f, opts: o }) => [out(stem(f.name) + ".docx", await docxOf(ps, { breaks: o.breaks, title: await titleOf(doc, f) }))], (o) => ({ pics: o.pics, empty: o.pics }));
const word = {
  each: true, action: "Convert to Word", onfiles: oddText,
  opts: [{ id: "mode", label: "Result", type: "select", def: "edit", options: [["edit", "Text you can edit"], ["look", "Exact look, as pictures"]] }, PAGES,
    ...within([{ id: "pics", label: "Keep pictures and drawings", type: "check", def: true }, { id: "breaks", label: "Start each page on a new page", type: "check", def: true }, { ...HEADS, def: false }, ...OCR], edit)],
  run: (x) => (edit(x.opts) ? wordEdit(x) : open(x.file, async (d) => {
    const { file: f, opts: o, progress } = x, ix = pages(o.pages, d.numPages), pics = [];
    for (const [k, i] of ix.entries()) { progress(k / ix.length, `Drawing page ${i + 1}`); const p = await d.getPage(i + 1), v = p.getViewport({ scale: 1 }), c = await render(p, { scale: 200 / 72 }); pics.push({ jpg: await toBytes(c, MIME.jpg, 0.88), w: v.width, h: v.height }); free(c); p.cleanup(); }
    return { outs: [out(stem(f.name) + ".docx", await docxPics(pics, { title: await titleOf(d, f) }))], note: "Pages are pictures, so their words cannot be edited." };
  })),
};

/* ---------- Tables ---------- */
/** Tables in order; one that carries on over the page edge stays one, its repeated header dropped. */
function tablesOf(ps) {
  // A table under a heading of its own, such as "February" after "January", is a new one even when its columns are the same.
  const heads = new Set(), name = (b) => b.text.replace(/\bpage\s*\d+(\s*(of|\/)\s*\d+)?|\(?\b(continued|contd|cont)\b\.?\)?/gi, "").replace(/[\s:.,-]+/g, " ").trim().toLowerCase(), own = (p, t) => p.blocks.slice(0, p.blocks.indexOf(t)).some((b) => b.head && b.text && name(b) && !heads.has(name(b)));
  const all = []; let last = null;
  for (const p of ps) {
    let prev = last; last = null; const ts = p.blocks.filter((b) => b.type === "table");
    ts.forEach((t, k) => {
      const c = prev && !own(p, t) && carriesOn(prev, t, p.blocks[0] === t);
      if (c) { prev.cells.push(...t.cells.slice(c - 1)); prev.to = p.no; last = prev; prev = null; }
      else { const n = { ...t, cells: [...t.cells], from: p.no, to: p.no }; all.push(n); if (k === ts.length - 1) last = n; }
    });
    for (const b of p.blocks) if (b.head && b.text) heads.add(name(b));
  }
  return all;
}
const cellX = (c, put, way = {}) => c && { t: c.text, bold: c.runs.length > 0 && c.runs.every((r) => r.bold || !r.s.trim()), align: way[c.align] || c.align, cs: c.cs, rs: c.rs, table: true, ...put?.(c) };
const lineX = (b) => b.runs.map((r) => r.s).join("").split("\t").map((t) => ({ t: t.replace(/ {2,}/g, " ").trim(), bold: !!b.head }));
const noTables = (f) => new UserError(`No tables were found in “${f.name}”. Choose “Everything” to get all of its text.`);
const excel = {
  each: true, action: "Convert to Excel",
  opts: [{ id: "what", label: "Take", type: "select", def: "tables", options: [["tables", "Tables only"], ["all", "Everything, text as well"]] }, { id: "sheets", label: "Sheets", type: "select", def: "page", options: [["page", "One for each page"], ["table", "One for each table"], ["one", "All in one"]] }, { id: "nums", label: "Turn figures into numbers", hint: "1,23,456.78, (500) and 12% can then be added up. Dates and codes stay as text", type: "check", def: true }, PAGES, ...within([HEADS], (o) => o.what === "all"), ...OCR],
  run: using(async ({ pages: ps, file: f, opts: o, of }) => {
    const every = o.what === "all" && o.sheets !== "table", ts = tablesOf(ps); if (!every && !ts.length) throw noTables(f);
    const sheets = (put) => {
      const grid = (t) => t.cells.map((r) => r.map((c) => cellX(c, put, t.rtl ? { left: "right", right: "left" } : {}))), all = (bs) => bs.flatMap((b, i) => (b.type === "table" ? [...(i ? [[]] : []), ...grid(b), ...(i < bs.length - 1 && bs[i + 1].type !== "table" ? [[]] : [])] : b.type === "pic" ? [] : [lineX(b)]));
      return o.sheets === "table" ? ts.map((t) => ({ name: t.from === t.to ? `Page ${t.from}` : `Page ${t.from}-${t.to}`, rows: grid(t), rtl: t.rtl })) : o.sheets === "one" ? [{ name: "All pages", rows: all(every ? ps.flatMap((p) => p.blocks) : ts), rtl: ts.some((t) => t.rtl) }] : ps.map((p) => ({ name: `Page ${p.no}`, rows: all(p.blocks.filter((b) => every || b.type === "table")), rtl: p.blocks.some((b) => b.rtl) })).filter((s) => s.rows.length);
    };
    // Numbers that look misread are marked, only where a person sees the result. Without that part of the page the file is still made.
    const N = ts.length && (await import("./numcheck.js").catch((e) => { console.warn(e); })), job = N && N.read({ file: f, pages: ps, tables: ts, nums: o.nums, sheets }), x = out(stem(f.name) + ".xlsx", job ? await job.build(!!of) : await xlsxOf(sheets(), { numbers: o.nums }));
    if (job) job.out = x; return { outs: [x], html: job && of && N.check(job), note: `${plural(ts.length, "table")} found.` };
  }, (o) => ({ heads: o.what !== "all" || o.heads })),
};
const csv = {
  each: true, action: "Convert to CSV",
  opts: [{ id: "what", label: "Take", type: "select", def: "each", options: [["each", "One CSV for each table"], ["one", "All tables in one CSV"], ["all", "Everything, text as well"]] }, { id: "sep", label: "Between columns", type: "select", def: ",", options: [[",", "Comma"], [";", "Semicolon"], ["\t", "Tab"]] }, { id: "nums", label: "Plain numbers", hint: "1,23,456.78 becomes 123456.78, and (500) becomes -500", type: "check" }, PAGES, ...OCR],
  run: using(async ({ pages: ps, file: f, opts: o }) => {
    const q = (s) => { const n = o.nums && !/%/.test(s) && numberOf(s); if (n) s = String(n.v); else if (/^\s*[=@+-]/.test(s) && !/^[\s\d.,%()+-]*$/.test(s)) s = "'" + s; /* a cell from a stranger's PDF must not run as a formula */ return s.includes(o.sep) || /["\n\r]/.test(s) ? `"${s.replace(/"/g, '""')}"` : s; };
    const text = (rs) => "\ufeff" + rs.map((r) => r.map(q).join(o.sep)).join("\r\n") + "\r\n", grid = (t) => t.cells.map((r) => r.map((c) => c?.text || "")), n = stem(f.name);
    if (o.what === "all") return [out(n + ".csv", text(ps.flatMap((p) => p.blocks).flatMap((b) => (b.type === "table" ? [...grid(b), []] : [lineX(b).map((c) => c.t)]))))];
    const ts = tablesOf(ps); if (!ts.length) throw noTables(f);
    if (o.what === "one" || ts.length === 1) return [out(n + ".csv", text(ts.flatMap((t, i) => [...(i ? [[]] : []), ...grid(t)])))];
    return ts.map((t, i) => out(`${n}-table${pad(i, ts.length)}-page${t.from}.csv`, text(grid(t)), { note: plural(t.cells.length, "row") }));
  }, { heads: true }),
};

/* ---------- PowerPoint ---------- */
/** A page as a slide background, PNG for drawings and JPG for photos; null when it is blank. */
async function slidePic(pg, noText) {
  const c = await render(pg, { scale: 2.5, noText }), a = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let ink = false;
  for (let i = 0; i < a.length; i += 4) if (a[i] < 252 || a[i + 1] < 252 || a[i + 2] < 252) { ink = true; break; }
  if (!ink) { free(c); return null; }
  const j = await toBytes(c, MIME.jpg, 0.9), p = await toBytes(c, MIME.png); free(c); return p.length < j.length * 1.3 ? { bytes: p, ext: "png" } : { bytes: j, ext: "jpg" };
}
const pptEdit = using(async ({ pages: ps, doc, file: f, progress }) => {
  const s = []; for (const [k, p] of ps.entries()) { progress(0.8 + (k / ps.length) * 0.2, `Making slide ${k + 1}`); s.push({ w: p.w, h: p.h, pic: await slidePic(p.pg, !p.scan), boxes: textBoxes(p.items), cover: p.scan }); }
  return { outs: [out(stem(f.name) + ".pptx", await pptxOf(s, { title: await titleOf(doc, f) }))], note: ps.some((p) => p.scan) ? "Text read from a scan sits on white boxes over the picture." : "" };
}, { plain: true, heads: false, empty: true });
const ppt = {
  each: true, action: "Convert to PowerPoint",
  opts: [{ id: "mode", label: "Slides", type: "select", def: "edit", options: [["edit", "Text you can edit"], ["look", "Pictures of the pages"]] }, PAGES, ...within(OCR, edit)],
  run: (x) => (edit(x.opts) ? pptEdit(x) : open(x.file, async (d) => {
    const { file: f, opts: o, progress } = x, ix = pages(o.pages, d.numPages), s = [];
    for (const [k, i] of ix.entries()) { progress(k / ix.length, `Drawing page ${i + 1}`); const p = await d.getPage(i + 1), v = p.getViewport({ scale: 1 }); s.push({ w: v.width, h: v.height, pic: await slidePic(p, false) }); p.cleanup(); }
    return [out(stem(f.name) + ".pptx", await pptxOf(s, { title: await titleOf(d, f) }))];
  })),
};

/* ---------- HTML, Markdown, text, EPUB, JSON ---------- */
const b64 = (u) => { let s = ""; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s); };
const SCRIPTS = { hi: /[\u0900-\u097F]/g, bn: /[\u0980-\u09FF]/g, gu: /[\u0A80-\u0AFF]/g, ta: /[\u0B80-\u0BFF]/g, te: /[\u0C00-\u0C7F]/g, kn: /[\u0C80-\u0CFF]/g };
const langOf = (ps) => { const t = ps.flatMap((p) => p.items).map((i) => i.s).join("").slice(0, 2e5), n = (r) => (t.match(r) || []).length, [k, c] = Object.entries(SCRIPTS).map(([k, r]) => [k, n(r)]).sort((a, b) => b[1] - a[1])[0]; return c > n(/[a-z]/gi) ? k : "en"; };
const f1 = (n) => +n.toFixed(1), look = (o) => o.mode === "look", readable = (o) => !look(o);
const html = {
  each: true, action: "Convert to HTML",
  opts: [{ id: "mode", label: "Page", type: "select", def: "read", options: [["read", "Clean, for reading"], ["look", "Exact look, text can be selected"]] }, PAGES, ...within([{ id: "pics", label: "Keep pictures and drawings", hint: "They are stored inside the one HTML file", type: "check", def: true }, HEADS], readable), DPI(150, [100, 150, 200, 300], look), ...OCR],
  run: using(async ({ pages: ps, doc, file: f, opts: o, progress }) => {
    const title = await titleOf(doc, f), wrap = (css, b) => [out(stem(f.name) + ".html", `<!DOCTYPE html>\n<html lang="${langOf(ps)}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">\n<title>${esc(title)}</title>\n<style>${css}</style>\n</head>\n<body>\n${b}</body>\n</html>\n`)];
    if (readable(o)) return wrap(`body{max-width:46em;margin:2em auto;padding:0 1.2em;font:17px/1.6 system-ui,"Noto Sans Devanagari","Nirmala UI",sans-serif;color:#1a1a1a;background:#fff}${PROSE}`, htmlOf(flow(ps), (b) => b.png && "data:image/png;base64," + b64(b.png)));
    let b = "";
    for (const [k, p] of ps.entries()) {
      progress(0.8 + (k / ps.length) * 0.2, `Drawing page ${p.no}`); const c = await render(p.pg, { scale: +o.dpi / 72 }), j = await toBytes(c, MIME.jpg, 0.88); free(c);
      const segs = rows(p.items, 0.9).flatMap((r) => r.segs).concat(p.items.filter((i) => i.ang && i.s.trim()).map((i) => ({ ...i, x2: i.x + i.w, text: i.s, runs: [i] })));
      const lines = segs.map((s) => { const t = `<text x="${f1(s.x)}" y="${f1(s.y)}" font-size="${f1(s.size)}" textLength="${f1(s.x2 - s.x)}" lengthAdjust="spacingAndGlyphs"${s.ang ? ` transform="rotate(${s.ang} ${f1(s.x)} ${f1(s.y)})"` : ""}>${esc(s.text)}</text>`, h = s.runs.find((r) => r.href)?.href; if (h && s.runs.every((r) => r.href || !r.s.trim())) return `<a href="${esc(h)}">${t}</a>`; return !h ? t : t + s.runs.filter((r) => r.href && r.s.trim() && r.w > 0).map((r) => `<a href="${esc(r.href)}"${s.ang ? ` transform="rotate(${s.ang} ${f1(s.x)} ${f1(s.y)})"` : ""}><title>${esc(r.s.trim())}</title><rect x="${f1(r.x)}" y="${f1(r.y - r.size * 0.85)}" width="${f1(r.w)}" height="${f1(r.size * 1.15)}"/></a>`).join(""); }).join("\n");
      b += `<svg viewBox="0 0 ${f1(p.w)} ${f1(p.h)}" aria-label="Page ${p.no}">\n<image width="${f1(p.w)}" height="${f1(p.h)}" href="data:image/jpeg;base64,${b64(j)}"/>\n${lines}\n</svg>\n`;
    }
    return wrap('body{margin:0;background:#ddd}svg{display:block;width:min(100%,900px);height:auto;margin:16px auto;background:#fff;box-shadow:0 1px 4px #0004}a rect{fill:transparent}text{fill:transparent;font-family:Arial,"Nirmala UI",sans-serif;white-space:pre;cursor:text}text::selection{fill:transparent;background:#3b82f666}@media print{body{background:none}svg{margin:0;width:100%;box-shadow:none;break-after:page}}', b);
  }, (o) => ({ pics: readable(o) && o.pics, plain: look(o), heads: readable(o) && o.heads, empty: look(o) })),
};

const mdText = (s) => s.replace(/([\\`*_[\]<>])/g, "\\$1");
const mdRuns = (runs, bold = true) => merged(runs.map((r) => ({ s: r.s.replace(/\s*[\t\n]\s*/g, (m) => (/\t/.test(m) ? "   " : " ")), bold: bold && r.bold, italic: r.italic, fam: r.fam === "mono" ? "mono" : "", href: r.href, sup: r.sup, sub: r.sub }))).map((r) => {
  const [, a, t, z] = r.s.match(/^(\s*)([\s\S]*?)(\s*)$/); if (!t) return r.s;
  const e = r.fam ? "`" + t.replace(/`/g, "'") + "`" : r.sup ? `<sup>${mdText(t)}</sup>` : r.sub ? `<sub>${mdText(t)}</sub>` : mdText(t), m = (r.bold ? "**" : "") + (r.italic ? "*" : ""), s = m + e + m;
  return a + (r.href ? `[${s}](${r.href.replace(/[()\s]/g, (c) => "%" + c.charCodeAt(0).toString(16))})` : s) + z;
}).join("").trim();
function mdOf(bs, pic) {
  numberLists(bs); let o = "";
  bs.forEach((b, i) => {
    if (b.type === "table") { const row = (r) => "| " + r.map((c) => (c ? mdRuns(c.runs, r !== b.cells[0]).replace(/\|/g, "\\|") : "")).join(" | ") + " |\n"; o += row(b.cells[0]) + "|" + b.cols.map((c) => ({ right: " ---: |", center: " :---: |" })[c.align] || " --- |").join("") + "\n" + b.cells.slice(1).map(row).join("") + "\n"; }
    else if (b.type === "pic") { const n = pic(b); if (n) o += `![](${encodeURIComponent(n).replace(/[()]/g, (c) => (c === "(" ? "%28" : "%29"))})\n\n`; }
    else if (b.head) o += "#".repeat(b.head) + " " + mdRuns(b.runs, false) + "\n\n";
    else if (b.bullet) o += "    ".repeat(b.level) + (b.num ? b.num.no + ". " : "- ") + mdRuns(unmarked(b)) + (bs[i + 1]?.bullet && !!bs[i + 1].num === !!b.num ? "\n" : "\n\n");
    else o += mdRuns(b.runs).replace(/^(#{1,6}\s|[-+]\s|\d+\.\s)/, (m) => m.replace(/[#+.-]/, "\\$&")) + "\n\n";
  });
  return o.trim() + "\n";
}
const MARKS = { id: "mark", label: "Mark where each page starts", type: "check" };
const md = {
  each: true, action: "Convert to Markdown",
  opts: [PAGES, { id: "pics", label: "Save pictures too", hint: "As PNG files next to the text", type: "check" }, HEADS, MARKS, ...OCR],
  run: using(async ({ pages: ps, file: f, opts: o, taken = [] }) => {
    // The text names its pictures, so a second file with the same name needs names of its own. Capital letters make no difference.
    const low = (s) => s.toLowerCase(), had = taken.map((x) => low(x.name)), names = (k) => { const n = stem(f.name) + (k > 1 ? ` (${k})` : ""), p = n.replace(/\s+/g, "-") + "-picture"; return had.some((x) => x === low(n + ".md") || (x.startsWith(low(p)) && /^\d+\.png$/.test(x.slice(p.length)))) ? names(k + 1) : [n, p]; };
    const [n, p] = names(1), files = [], pic = (b) => { if (!b.png) return ""; const m = `${p}${files.length + 1}.png`; files.push(out(m, b.png)); return m; };
    return [out(n + ".md", o.mark ? ps.map((p) => `<!-- page ${p.no} -->\n\n${mdOf(p.blocks, pic)}`).join("\n") : mdOf(flow(ps), pic)), ...files];
  }, (o) => ({ pics: o.pics })),
};
const text = {
  each: true, action: "Convert to text", onfiles: oddText,
  opts: [{ id: "mode", label: "Layout", type: "select", def: "read", options: [["read", "Reading order"], ["keep", "Keep the layout with spaces"]] }, PAGES, MARKS, { ...HEADS, def: false }, ...OCR],
  run: using(async ({ pages: ps, file: f, opts: o }) => {
    const ts = []; let late = performance.now(); for (const p of ps) { if (performance.now() - late > 40) { await tick(); late = performance.now(); } ts.push((o.mark ? `----- Page ${p.no} -----\n\n` : "") + (await pageText(p.pg, o.mode === "keep", { its: p.items, draw: p.draw }))); }
    return [out(stem(f.name) + ".txt", ts.join(o.mode === "keep" ? "\n\n\n" : "\n\n") + "\n")];
  }, { plain: true }),
};
const epub = {
  each: true, action: "Convert to EPUB",
  opts: [{ id: "title", label: "Title", type: "text", placeholder: "Taken from the PDF" }, { id: "author", label: "Author", type: "text", placeholder: "Taken from the PDF" }, { id: "ch", label: "Chapters", type: "select", def: "head", options: [["head", "At headings"], ["page", "Each page"], ["none", "No chapters"]] }, { id: "cover", label: "Use the first page as the cover", type: "check", def: true }, { id: "pics", label: "Keep pictures and drawings", type: "check", def: true }, HEADS, PAGES, ...OCR],
  run: using(async ({ pages: ps, doc, file: f, opts: o }) => {
    const title = o.title?.trim() || (await titleOf(doc, f)), author = o.author?.trim() || (await infoOf(doc)).Author || "", pics = [], ch = [];
    const src = (b) => { if (!b.png) return ""; const name = `p${pics.length + 1}.png`; pics.push({ name, bytes: b.png }); return name; }, add = (t, bs) => { const h = htmlOf(bs, src); if (h.trim()) ch.push({ title: t.slice(0, 120), html: h }); };
    const bs = o.ch === "page" ? [] : flow(ps), lv = o.ch === "head" && [1, 2, 3].find((n) => bs.filter((b) => b.rank === n).length > 1);
    const bare = (l) => !ch.length && l.every((x) => x.type === "p") && l.reduce((n, x) => n + x.text.length, 0) < 90; // only the line at the top of the page: no chapter of its own
    if (o.ch === "page") ps.forEach((p) => add(`Page ${p.no}`, p.blocks)); else if (!lv) add(title, bs);
    else { let cur = [], t = title; for (const b of bs) { const top = b.type === "h" && b.rank <= lv; if (top && !bare(cur) && cur.some((x) => x.type !== "h" || (x.rank <= lv && b.rank <= x.rank))) { add(t, cur); cur = []; } if (top && (!cur.length || bare(cur))) t = b.text; cur.push(b); } add(t, cur); }
    let cover = null; if (o.cover) { const c = await render(ps[0].pg, { width: 1200 }); cover = await toBytes(c, MIME.jpg, 0.85); free(c); }
    return { outs: [out(stem(f.name) + ".epub", await epubOf({ title, author, lang: langOf(ps), chapters: ch, pics, cover }))], note: `${plural(ch.length, "chapter")}.` };
  }, (o) => ({ pics: o.pics })),
};
const json = {
  each: true, action: "Convert to JSON",
  opts: [{ id: "what", label: "Hold", type: "select", def: "both", options: [["both", "Text with positions, and structure"], ["words", "Text with positions"], ["blocks", "Structure only"]] }, { id: "nice", label: "Easy to read", hint: "Indented, larger file", type: "check", def: true }, PAGES, ...OCR],
  run: using(async ({ pages: ps, doc, file: f, opts: o }) => {
    const m = await infoOf(doc), r = (n) => Math.round(n * 100) / 100, info = {}; for (const k of ["Title", "Author", "Subject", "Keywords", "Creator", "Producer", "CreationDate", "ModDate"]) if (m[k]) info[k] = m[k];
    const item = (i) => ({ text: i.s, x: r(i.x), y: r(i.y), width: r(i.w), size: r(i.size), angle: i.ang || undefined, font: i.font || undefined, family: i.fam, bold: i.bold || undefined, italic: i.italic || undefined, color: i.color, link: i.href, confidence: i.conf });
    const block = (b) => (b.type === "table" ? { type: "table", x: r(b.x), y: r(b.y), rows: b.rows } : { type: b.head ? "heading" : b.bullet ? "listItem" : "paragraph", level: b.head || undefined, depth: b.bullet ? b.level : undefined, x: r(b.x), y: r(b.y), align: b.align, text: b.text });
    const data = { file: f.name, pageCount: doc.numPages, info, units: "points from the top left, y is the baseline", pages: ps.map((p) => ({ page: p.no, width: r(p.w), height: r(p.h), ocr: p.scan, ...(o.what !== "blocks" && { text: p.items.filter((i) => i.s.trim()).map(item) }), ...(o.what !== "words" && { blocks: p.blocks.map(block) }) })) };
    return [out(stem(f.name) + ".json", JSON.stringify(data, null, o.nice ? 2 : 0))];
  }),
};

export default {
  "pdf-to-jpg": picTool("jpg", [Q, GREY]), "pdf-to-png": picTool("png", [CLEAR, GREY]), "pdf-to-webp": picTool("webp", [Q, GREY]), "pdf-to-tiff": tiff, "pdf-to-long-image": long, "extract-images": extract,
  "pdf-to-word": word, "pdf-to-excel": excel, "pdf-to-csv": csv, "pdf-to-powerpoint": ppt, "pdf-to-html": html, "pdf-to-markdown": md, "pdf-to-text": text, "pdf-to-epub": epub, "pdf-to-json": json,
};
