// Tools that turn other files into PDF.
import { L, $, el, esc, out, stem, plural, tick, loadImage, canvasOf, toBytes, savePdf, UserError, FAM } from "./core.js";
import { fields, dropzone, meter, results, runner, beside } from "./ui.js";
import { htmlToPdf, addHtml, addFooter, finish, newDoc, sealed, byScripts, DOC_CSS, SIZES, pageOpts, pageOf, jpegTurn, turnMatrix, embedCanvas } from "./html2pdf.js";
import create from "./create.js";
import { FIRST, moves } from "./images.js";

const office = () => import("./office-in.js");
const pdfName = (n) => stem(n) + ".pdf";
const left = (n, what = "picture or chart", plu = what.replace(" or ", "s or ") + "s") => (n ? `${n} ${n === 1 ? what + " was" : plu + " were"} left out because this tool cannot draw ${n === 1 ? "it" : "them"}.` : "");
async function save(doc, footer, margin) { await finish(doc); if (footer) await addFooter(doc, footer, { bottom: margin[2] }); return savePdf(doc); }

/* ---------- Pictures ---------- */
/** A picture file -> [{w, h, dpi, embed(doc)}]; w and h are as seen, after any EXIF turn. */
/** Does this GIF hold more than one picture? */
function frames(b) {
  let i = 13 + (b[10] & 128 ? 3 << ((b[10] & 7) + 1) : 0), n = 0; const skip = () => { while (i < b.length && b[i]) i += b[i] + 1; i++; };
  while (i < b.length) { if (b[i] === 0x21) { i += 2; skip(); } else if (b[i] === 0x2c) { if (++n > 1) return true; i += 10 + (b[i + 9] & 128 ? 3 << ((b[i + 9] & 7) + 1) : 0) + 1; skip(); } else break; } return false;
}
/** The turn that is noted in a PNG, 1 when there is none. */
function pngTurn(b) {
  const v = new DataView(b.buffer, b.byteOffset, b.length); for (let i = 8; i + 12 <= b.length; ) { const n = v.getUint32(i), t = String.fromCharCode(...b.subarray(i + 4, i + 8)); if (t === "IDAT" && i > 5e6) return 1; if (t === "eXIf" && n > 13 && i + 8 + n <= b.length) { const s = i + 8, le = b[s] === 0x49, d = v.getUint32(s + 4, le), k = v.getUint16(s + d, le); for (let j = 0; j < k && s + d + 2 + j * 12 + 12 <= b.length; j++) { const e = s + d + 2 + j * 12; if (v.getUint16(e, le) === 0x112) return v.getUint16(e + 8, le); } return 1; } i += n + 12; }
  return 1;
}
async function pictures(f, small) {
  const b = f.bytes, P = await L.lib(), shrink = async (im, w, h, clear) => { const k = small ? Math.min(1, 2000 / Math.max(w, h)) : 1, c = canvasOf(im, w * k, h * k, clear ? undefined : "#fff"); return { w, h, embed: async (d) => (clear ? { ref: embedCanvas(d, P, c) } : d.embedJpg(await toBytes(c, "image/jpeg", small ? 0.8 : 0.93))) }; };
  if ((b[0] === 0x49 && b[1] === 0x49 && b[2] === 42) || (b[0] === 0x4d && b[1] === 0x4d && b[3] === 42)) {
    const res = [], l = await (await import("./tiff.js")).decodeTiff(b, f.name), x = l.lost, n = x.length; res.note = [n && `${n === 1 ? `Page ${x[0]}` : n > 8 ? `${n} pages` : `Pages ${x.join(", ")}`} of “${f.name}” could not be read and ${n === 1 ? "is" : "are"} missing here.`, l.cut && `“${f.name}” is damaged, so pages after the last one here may be missing.`].filter(Boolean).join(" ");
    for (const t of l) { const p = await shrink(t.canvas, t.width, t.height, t.plain); res.push({ ...p, ...(t.turn > 4 && { w: t.height, h: t.width }), turn: t.turn, dpi: t.dpi }); await tick(); }
    return res;
  }
  if (!small && b[0] === 0xff && b[1] === 0xd8) {
    const im = await loadImage(f.file || new Blob([b], { type: "image/jpeg" })), turn = jpegTurn(b); let bad = false;
    try { const t = await (await newDoc()).embedJpg(b); await t.embed(); } catch { bad = true; }
    if (!bad) return [{ w: im.naturalWidth, h: im.naturalHeight, turn, embed: (d) => d.embedJpg(b) }];
  }
  const svg = /svg/.test(f.type) || /\.svg$/i.test(f.name); let im;
  try { im = await loadImage(new Blob([b], { type: svg ? "image/svg+xml" : f.type || "" })); } catch { throw new UserError(/\.hei[cf]$/i.test(f.name) ? `This browser cannot read the HEIC photo “${f.name}”. Open this page in Safari, or save the photo as JPG first.` : `This browser cannot read “${f.name}”.`); }
  let w = im.naturalWidth || 800, h = im.naturalHeight || 600; const jpg = b[0] === 0xff && b[1] === 0xd8;
  if (svg) { const k = 2400 / Math.max(w, h), p = await shrink(canvasOf(im, w * k, h * k), Math.round(w * k), Math.round(h * k), true); return [{ ...p, w, h }]; }
  if (!small && b[0] === 0x89 && b[1] === 0x50 && pngTurn(b) > 1) return [await shrink(im, w, h, true)]; // the browser turns it, so its pixels are taken from there
  if (!small && b[0] === 0x89 && b[1] === 0x50) return [{ w, h, embed: async (d) => { try { const q = await (await import("./png-pdf.js")).embedPng(d, P, b); if (q) return q; } catch (e) { console.warn(e); } try { const p = await d.embedPng(b); await p.embed(); return p; } catch { return { ref: embedCanvas(d, P, canvasOf(im)) }; } } }];
  let clear = false; if (!jpg) { const c = canvasOf(im, Math.min(w, 200), Math.min(h, 200)), d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i] < 250) { clear = true; break; } }
  return [await shrink(im, w, h, clear || (!small && /gif|bmp/.test(f.type)))];
}
const bytesOf = async (f) => { try { return new Uint8Array(await f.file.arrayBuffer()); } catch (e) { if (/NotReadable|NotFound/.test(e?.name)) throw new UserError(`“${f.name}” could not be read. If it was moved or changed, add it again.`); throw e; } };
const GRID = { 1: [1, 1], 2: [1, 2], 4: [2, 2], 6: [2, 3], 9: [3, 3] };
const imageToPdf = {
  accept: "image/*,.jpg,.jpeg,.jfif,.png,.webp,.gif,.bmp,.avif,.svg,.tif,.tiff,.heic,.heif", action: "Make PDF", raw: true, // the photos stay on the device until it is their turn: a hundred of them do not fit in the memory of a phone
  opts: [
    { id: "size", label: "Page size", type: "select", options: [["fit", "Same shape as the picture"], ["a4", "A4"], ["letter", "Letter"], ["a3", "A3"], ["a5", "A5"], ["legal", "Legal"]] },
    { id: "orient", label: "Page direction", type: "select", options: [["auto", "Automatic"], ["portrait", "Portrait"], ["landscape", "Landscape"]], show: (o) => o.size !== "fit" },
    { id: "per", label: "Pictures on each page", type: "select", options: [["1", "1"], ["2", "2"], ["4", "4"], ["6", "6"], ["9", "9"]], show: (o) => o.size !== "fit" },
    { id: "margin", label: "Margin", type: "range", min: 0, max: 30, step: 1, def: 0, unit: " mm" },
    { id: "quality", label: "Picture quality", hint: "JPG files keep their exact data unless you pick smaller", type: "select", options: [["keep", "Original"], ["small", "Smaller file"]] },
    { id: "each", label: "A separate PDF for each picture", type: "check" },
  ],
  async mount(root, tool) { return runner(root, { ...imageToPdf, shelf: (await import("./photo-grid.js")).photos }, tool); },
  async run({ files, opts: o, progress }) {
    const outs = [], notes = [], per = o.size === "fit" ? 1 : +o.per || 1, [gx, gy] = GRID[per], m = ((o.margin || 0) * 72) / 25.4, P = await L.lib(); let doc = null, cell = 0, page, n = 0;
    const start = (t) => newDoc(t), put = async (p) => {
      const pic = await p.embed(doc), landscapeCells = o.orient === "landscape" || (o.orient === "auto" && per === 1 && p.w > p.h);
      if (cell % per === 0) {
        let S; if (o.size === "fit") { const k = p.dpi ? 72 / p.dpi : Math.min(0.75, 1190 / Math.max(p.w, p.h)); S = [Math.max(3, p.w * k) + 2 * m, Math.max(3, p.h * k) + 2 * m]; } else { S = SIZES[o.size]; if (landscapeCells) S = [S[1], S[0]]; }
        const z = Math.min(1, 14000 / Math.max(...S)); page = doc.addPage(S.map((v) => v * z));
      }
      const W = page.getWidth(), H = page.getHeight(), land = W > H, [cx, cy] = land ? [gy, gx] : [gx, gy], gap = per > 1 ? 10 : 0, i = cell % per, w = (W - 2 * m - gap * (cx - 1)) / cx, h = (H - 2 * m - gap * (cy - 1)) / cy, k = Math.min(w / p.w, h / p.h), pw = p.w * k, ph = p.h * k;
      const x = m + (i % cx) * (w + gap) + (w - pw) / 2, y = H - m - Math.floor(i / cx) * (h + gap) - h + (h - ph) / 2, name = page.node.newXObject("Pic", pic.ref);
      page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(p.turn || 1, x, y, pw, ph)), P.drawObject(name), P.popGraphicsState()); cell++; n++;
    };
    for (const [i, f] of files.entries()) {
      progress(i / files.length, `Adding ${f.name}`); await tick();
      const ps = await pictures(f.bytes ? f : { ...f, bytes: await bytesOf(f) }, o.quality === "small"); if (ps.note) notes.push(ps.note); { const b = f.bytes || (await bytesOf(f)), t = b[0] === 0x47 ? "image/gif" : b[0] === 0x89 ? "image/png" : b[0] === 0x52 && b[8] === 0x57 ? "image/webp" : ""; if (t && t !== "image/gif" ? moves(b, t) : t && frames(b)) notes.push(files.length > 1 ? `“${f.name}”: only the first frame of the animation is kept.` : FIRST); } if (!doc || o.each) { doc = await start(stem(f.name)); cell = 0; }
      for (const p of ps) await put(p);
      if (o.each) outs.push(out(pdfName(f.name), await savePdf(doc)));
    }
    if (!o.each) { progress(0.95, "Saving"); outs.push(out(files.length > 1 ? stem(files[0].name) + ` and ${files.length - 1} more.pdf` : pdfName(files[0].name), await savePdf(doc), { note: plural(n, "picture") })); }
    return notes.length ? { outs, note: notes.join(" ") } : outs;
  },
};

/* ---------- Office files ---------- */
const wordToPdf = {
  accept: ".docx,.docm,.dotx,.doc", each: true, action: "Make PDF",
  opts: [...pageOpts({ doc: true }), { id: "hf", label: "Headers and footers from the file", type: "check", def: true }],
  async run({ file, opts: o, progress }) {
    const d = await (await office()).docx(file.bytes);
    try {
      const doc = await newDoc(stem(file.name)); let pg;
      for (const [i, s] of d.sections.entries()) {
        pg = pageOf(o, { size: s.size, margin: s.margin }); const n = d.sections.length;
        await addHtml(doc, s.html, { ...pg, footer: o.hf ? s.footer : null, header: o.hf ? s.header : null, css: d.plain ? DOC_CSS : `body{font:11pt ${FAM.sans[4]};color:#000}img{object-fit:fill}h1,h2,h3,h4,h5,h6{font-size:inherit}`, progress: (p, t) => progress((i + p) / n, t) });
      }
      return { outs: [out(pdfName(file.name), await save(doc, pg.footer, pg.margin))], note: [left(d.missing), d.cols && "Text in two or more columns is set as one column here, so it may need more pages.", d.plain && "The layout could not be read in full, so this is a plain version."].filter(Boolean).join(" ") };
    } finally { d.free(); }
  },
};
const TABLE_OPTS = pageOpts({ orient: "auto", margin: "narrow" });
const usable = (pg) => (pg.size[0] - pg.margin[1] - pg.margin[3]) / 0.75;
const excelToPdf = {
  accept: ".xlsx,.xlsm,.xltx,.csv,.xls", each: true, action: "Make PDF",
  opts: [
    { id: "sheets", label: "Sheets", hint: "Names or numbers, like 1, 3. Empty means all that are not hidden", type: "text", placeholder: "All" },
    ...TABLE_OPTS,
    { id: "fit", label: "Wide sheets", type: "select", options: [["width", "Shrink to the page width"], ["full", "Keep size, use more pages"]] },
    { id: "grid", label: "Gridlines", type: "check" }, { id: "repeat", label: "Repeat the first row on every page", type: "check" },
    { id: "wrap", label: "Wrap long text", hint: "Off: long text is cut at the next filled cell, as in Excel", type: "check" }, { id: "names", label: "Print sheet names", type: "check" },
  ],
  async run({ file, opts: o, progress }) {
    if (/\.csv$/i.test(file.name)) return csvToPdf.run({ file, opts: { ...o, delim: "", head: true, font: 9 }, progress });
    const d = await (await office()).xlsx(file.bytes);
    try {
      let list = d.sheets.filter((s) => !s.hidden && !s.empty); const want = (o.sheets || "").trim();
      if (want) list = want.split(",").map((w) => w.trim()).filter(Boolean).map((w) => { const s = d.sheets.find((x) => x.name.toLowerCase() === w.toLowerCase()) || (/^\d+$/.test(w) && d.sheets[w - 1]); if (!s) throw new UserError(`There is no sheet “${w}”. This file has: ${d.sheets.map((x) => x.name).join(", ")}.`); return s; }).filter((s) => !s.empty);
      if (!list.length) throw new UserError("Those sheets are empty, so there is nothing to print.");
      const doc = await newDoc(stem(file.name)); let pg, tiny = false;
      for (const [i, s] of list.entries()) {
        pg = pageOf({ ...o, orient: "portrait" }); const land = o.orient === "auto" ? s.landscape || s.width > usable(pg) * 1.1 : o.orient === "landscape"; pg = pageOf({ ...o, orient: land ? "landscape" : "portrait" });
        const room = usable(pg), scale = o.fit === "full" ? 1 : Math.min(1, Math.max(0.3, room / (s.width + 2))); if (o.fit !== "full" && s.width * 0.45 > room) tiny = true;
        for (const [k, b] of s.html({ grid: o.grid, repeat: o.repeat, wrap: o.wrap, max: room / scale + 1 }).entries()) await addHtml(doc, (o.names && !k ? `<p style="font:bold 12pt Arial;margin:0 0 6pt">${esc(s.name)}</p>` : "") + b.html, { ...pg, footer: null, scale, progress: (p, t) => progress((i + p) / list.length, `${s.name}: ${t}`) });
      }
      return { outs: [out(pdfName(file.name), await save(doc, pg.footer, pg.margin))], note: [left(d.missing), d.dry && `${plural(d.dry, "formula")} in this file ${d.dry === 1 ? "has" : "have"} no saved result, so ${d.dry === 1 ? "that cell is" : "those cells are"} empty here. Open the file in Excel or another spreadsheet program, save it, and try again.`, tiny && "Some sheets are very wide, so their text is small. Pick a larger page or “Keep size, use more pages”."].filter(Boolean).join(" ") };
    } finally { d.free(); }
  },
};
const csvToPdf = {
  accept: ".csv,.tsv,.tab,.txt", each: true, action: "Make PDF",
  opts: [
    ...TABLE_OPTS, { id: "delim", label: "Columns are split by", type: "select", options: [["", "Find out"], [",", "Comma"], [";", "Semicolon"], ["\t", "Tab"], ["|", "Bar |"]] },
    { id: "head", label: "The first row is a heading", hint: "It is repeated on every page", type: "check", def: true }, { id: "font", label: "Text size", type: "range", min: 6, max: 14, step: 1, def: 9, unit: " pt" },
  ],
  async run({ file, opts: o, progress }) {
    const { csvRows, decode, isNumber } = await office(), rows = csvRows(decode(file.bytes), o.delim || (/\.(tsv|tab)$/i.test(file.name) ? "\t" : "")); if (!rows.length) throw new UserError(`“${file.name}” has no rows.`);
    const n = rows.reduce((a, r) => Math.max(a, r.length), 0), body = o.head && rows.length > 1 ? rows.slice(1) : rows, num = Array.from({ length: n }, (_, c) => { const v = body.map((r) => r[c]).filter((x) => x?.trim()); return v.length > 0 && v.filter(isNumber).length > v.length * 0.8; });
    const need = Array.from({ length: n }, (_, c) => Math.min(40, rows.slice(0, 500).reduce((a, r) => Math.max(a, (r[c] || "").length), 2))).reduce((a, b) => a + b + 2.5, 0) * o.font * 0.5;
    let pg = pageOf({ ...o, orient: "portrait" }); pg = pageOf(o, { landscape: need > usable(pg) * 0.75 * 1.05 });
    const cell = (r, c, t) => { const v = r[c] ?? ""; return `<${t}${num[c] ? ' class="n"' : /\S{28}/.test(v) ? ' class="b"' : ""} dir="auto">${esc(v).replace(/\n/g, "<br>")}</${t}>`; }, line = (r, t) => "<tr>" + Array.from({ length: n }, (_, c) => cell(r, c, t)).join("") + "</tr>";
    const html = `<table>${o.head && rows.length > 1 ? `<thead>${line(rows[0], "th")}</thead>` : ""}<tbody>${body.map((r) => line(r, "td")).join("")}</tbody></table>`;
    const css = `body{font:${o.font}pt/1.3 ${FAM.sans[4]}}table{border-collapse:collapse;min-width:50%}td,th{border:.75px solid #aaa;padding:3px 6px;text-align:start;vertical-align:top}th{background:#ece8de}.n{text-align:right;white-space:nowrap}.b{overflow-wrap:anywhere;min-width:12em}tbody tr:nth-child(even) td{background:#f8f7f3}`;
    return { outs: [out(pdfName(file.name), await htmlToPdf(html, { ...pg, css, title: stem(file.name), progress }), { note: `${plural(body.length, "row")}, ${plural(n, "column")}` })] };
  },
};
const powerpointToPdf = {
  accept: ".pptx,.pptm,.ppsx,.potx,.ppt", each: true, action: "Make PDF",
  opts: [{ id: "page", label: "Page size", type: "select", options: [["slide", "Same as the slides"], ["a4", "A4 landscape"], ["letter", "Letter landscape"]] }, { id: "hidden", label: "Include hidden slides", type: "check" }],
  async run({ file, opts: o, progress }) {
    const d = await (await office()).pptx(file.bytes, { hidden: o.hidden });
    try {
      const [w, h] = d.size; let pg = { size: d.size, margin: 0 };
      if (o.page !== "slide") { const [b, a] = SIZES[o.page], S = w >= h ? [a, b] : [b, a], k = Math.min((S[0] - 40) / w, (S[1] - 40) / h), x = (S[0] - w * k) / 2, y = (S[1] - h * k) / 2; pg = { size: S, margin: [y, x, y, x], scale: k }; }
      return { outs: [out(pdfName(file.name), await htmlToPdf(d.slides.join(""), { ...pg, css: d.css, fit: false, title: stem(file.name), progress }), { note: plural(d.slides.length, "slide") })], note: left(d.missing) };
    } finally { d.free(); }
  },
};

/* ---------- E-books ---------- */
const CHAPTER = /^\s*(?:(?:chapter|part|book|section|canto|act)\s+(?:[\divxlc]+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|twenty[\w-]*|thirty[\w-]*)\b.{0,70}|prologue|epilogue|introduction|preface|foreword|afterword|conclusion|(?:अध्याय|भाग|पाठ)\s*.{0,60})\s*$/i;
function textBook(t, name) {
  const blocks = t.replace(/\r\n?/g, "\n").split(/\n\s*\n+/).filter((b) => b.trim()), list = []; let html = "", open = false; const wrapped = blocks.filter((b) => b.split("\n").length > 2).length > blocks.length * 0.15;
  for (const b of blocks) {
    const ls = b.trim().split("\n");
    if (ls.length < 3 && CHAPTER.test(ls[0]) && ls.join(" ").length < 100) { const s = ls.map((x) => x.trim()).join(": "), id = "c" + list.length; list.push({ id, t: s }); html += `${open ? "</section>" : ""}<section id="${id}" class="ch"><h2>${esc(s)}</h2>`; open = true; }
    else if (wrapped && ls.reduce((a, l) => a + l.length, 0) / ls.length > 45) html += `<p>${esc(ls.map((x) => x.trim()).join(" "))}</p>`;
    else html += wrapped ? `<p>${ls.map((x) => esc(x.trim())).join("<br>")}</p>` : ls.map((x) => `<p>${esc(x.trim())}</p>`).join("");
  }
  return { title: name, author: "", html: html + (open ? "</section>" : ""), chapters: list, missing: 0, free() {} };
}
function htmlBook(t, name) {
  const d = new DOMParser().parseFromString(t, "text/html"), hs = [...d.body.querySelectorAll("h1,h2")], list = []; for (const n of d.querySelectorAll("style,script,link")) n.remove(); for (const n of d.body.querySelectorAll("[style],[class]")) { n.removeAttribute("style"); n.removeAttribute("class"); }
  hs.forEach((h, i) => { const s = h.textContent.replace(/\s+/g, " ").trim(); if (!s) return; h.id ||= "c-" + i; if (!(h.localName === "h2" && hs[i - 1]?.nextElementSibling === h)) h.className = "ch"; list.push({ id: h.id, t: s.slice(0, 160) }); });
  return { title: d.title.trim() || name, author: d.querySelector('meta[name="author"]')?.content || "", html: d.body.innerHTML, chapters: list, missing: 0, free() {} };
}
const epubToPdf = {
  accept: ".epub,.txt,.html,.htm,.xhtml", each: true, action: "Make PDF",
  opts: [
    { id: "font", label: "Font", type: "select", options: [["serif", "Serif, like a printed book"], ["sans", "Sans"]] }, { id: "pt", label: "Text size", type: "range", min: 8, max: 20, step: 1, def: 11, unit: " pt" },
    ...pageOpts({ size: "a5", margin: "normal", orient: false, numbers: true }),
    { id: "cover", label: "Cover page", type: "check", def: true }, { id: "toc", label: "Contents page with links", type: "check", def: true }, { id: "breaks", label: "Start each chapter on a new page", type: "check", def: true }, { id: "justify", label: "Straight right edge", type: "check", def: true },
  ],
  async run({ file, opts: o, progress }) {
    const O = await office(), name = stem(file.name), zip = file.bytes[0] === 0x50 && file.bytes[1] === 0x4b, b = zip ? await O.epub(file.bytes) : /\.epub$/i.test(file.name) ? (() => { throw new UserError("This EPUB will not open. It may be damaged."); })() : (/\.txt$/i.test(file.name) ? textBook : htmlBook)(O.decode(file.bytes), name);
    try {
      const pg = pageOf(o), title = b.title || name, H = pg.size[1] - pg.margin[0] - pg.margin[2] - 2; let html = "";
      if (o.cover) html += b.cover ? `<div style="height:${H}pt;text-align:center;break-after:page"><img src="${b.cover}" style="width:100%;height:${H}pt;object-fit:contain"></div>` : `<div style="height:${H * 0.9}pt;break-after:page;text-align:center;padding-top:${H * 0.3}pt;box-sizing:border-box"><p style="font-size:2.1em;line-height:1.2;font-weight:bold;text-align:center;text-indent:0;margin:0 0 .6em">${esc(title)}</p>${b.author ? `<p style="font-size:1.2em;text-align:center;text-indent:0">${esc(b.author)}</p>` : ""}</div>`;
      if (o.toc && b.chapters.length > 1) html += `<div style="break-after:page"><h2 style="margin-top:0">Contents</h2>${b.chapters.map((c) => `<div class="toc"><a href="#${esc(c.id)}">${esc(c.t)}</a><i></i><a href="#${esc(c.id)}"><span data-pg="#${esc(c.id)}">000</span></a></div>`).join("")}</div>`;
      const css = DOC_CSS + `body{font:${o.pt}pt/1.5 ${FAM[o.font][4]}}p{margin:0;text-indent:1.4em;text-align:${o.justify ? "justify" : "left"}}h1+p,h2+p,h3+p,blockquote p,li p,td p{text-indent:0}h1{font-size:1.8em}h2{font-size:1.5em}h3{font-size:1.2em}section>h1:first-child,section>h2:first-child{margin-top:1.5em}img{max-width:100%}.toc{display:flex;gap:6px;align-items:baseline;margin:.35em 0}.toc a{color:inherit;text-decoration:none}.toc i{flex:1;border-bottom:1px dotted #777;min-width:20px}.toc a:last-child{white-space:nowrap}` + (o.breaks ? ".ch{break-before:page}" : "section{break-before:auto!important;margin-bottom:2em}");
      const foot = o.numbers ? { all: `<p style="text-align:center;text-indent:0;font-size:9pt;color:#555"><span data-pg="1">00</span></p>`, first: o.cover ? null : undefined, at: Math.max(10, pg.margin[2] / 2 - 8) } : null;
      const doc = await newDoc(title); if (b.author) doc.setAuthor(b.author);
      await addHtml(doc, html + b.html, { ...pg, footer: foot, css, progress });
      return { outs: [out(pdfName(file.name), await save(doc), { note: plural(doc.getPageCount(), "page") })], note: left(b.missing, "picture", "pictures") };
    } finally { b.free(); }
  },
};

/* ---------- Pasted or opened text ---------- */
/** One box to type or paste in, or files. o: {accept, label, placeholder, mono, opts, make(text, val) -> {html, css, width}, preview} */
const paste = (o) => ({ mount(root, tool) {
  let many = [], name = "", timer;
  const area = el("textarea", { rows: "12", placeholder: o.placeholder, "aria-label": o.label, spellcheck: !o.mono, style: o.mono ? "font-family:ui-monospace,Consolas,monospace;font-size:14px" : "" }), info = el("p.small", { role: "status" }), clear = el("button.lnk", { type: "button", onclick: () => { many = []; name = ""; area.value = ""; draw(); } }, "Clear");
  const view = o.preview && el("iframe", { sandbox: "", title: "Preview", style: "width:100%;height:420px;border:1px solid var(--rule);background:#fff;margin-top:14px" });
  const f = fields(o.opts, () => draw()), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), go = el("button.btn", { type: "button", onclick: run }, "Make PDF");
  const dz = dropzone({ accept: o.accept, multi: true, small: true, label: "Open files", onfiles: async (fs) => { const { decode } = await office(); const all = fs.map((x) => ({ name: x.name, text: decode(x.bytes) })), t = all.filter((x) => x.text.trim()), no = all.filter((x) => !x.text.trim()); if (no.length) { dz.err.textContent = no.map((x) => `“${x.name}” is empty.`).join(" "); dz.err.hidden = false; } if (!t.length) return; if (t.length === 1) { many = []; name = t[0].name; area.value = t[0].text; } else many = t; draw(); } });
  area.addEventListener("input", () => draw()); area.addEventListener("paste", (e) => e.stopPropagation());
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. " + o.label), o.note && el("p.small", {}, o.note), dz.box, el("div", { style: "margin-top:12px" }, area), el("p.acts", { style: "align-items:center;margin-top:4px" }, info, clear)), el("section.step", {}, el("h2", {}, "2. Options"), f.box), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res); if (view) beside($(".work", root), el("section.step.pv-at", {}, el("h2", {}, "Preview"), view));
  function draw() {
    area.hidden = many.length > 0; go.disabled = !many.length && !area.value.trim(); clear.hidden = go.disabled; res.hidden = true;
    info.textContent = many.length ? `${plural(many.length, "file")}: ${many.map((x) => x.name).join(", ")}` : name || (area.value.trim() ? plural(area.value.trim().split(/\s+/).length, "word") : "");
    if (view) { clearTimeout(timer); timer = setTimeout(async () => { const t = many[0]?.text ?? area.value; if (!t.trim()) { view.srcdoc = ""; return; } const r = await o.make(t, f.val, true); view.srcdoc = sealed(r.html, r.css + `body{padding:20px!important}`); }, 250); }
  }
  async function run() {
    go.disabled = true; res.hidden = true; m.set(0.02, "Working…");
    try {
      const list = many.length ? many : [{ name: name || o.name, text: area.value }], outs = [], bare = []; let miss = 0;
      for (const [i, x] of list.entries()) { if (o.bare?.(x.text)) { bare.push(`“${x.name}”`); continue; } const r = await o.make(x.text, f.val), stats = {}, pg = pageOf(f.val); outs.push(out(pdfName(x.name), await htmlToPdf(r.html, { ...pg, css: r.css, width: r.width, title: r.title || stem(x.name), stats, progress: (p, t) => m.set((i + p) / list.length, t) }))); miss += stats.missing || 0; }
      const none = bare.length && `${bare.join(", ")} ${bare.length === 1 ? "has" : "have"} no words or pictures until scripts run, and scripts are not run here, so no PDF was made of ${bare.length === 1 ? "it" : "them"}. Open the page in your browser and print it to PDF there.`; if (!outs.length) throw new UserError(none);
      m.done(); results(res, outs, { note: [none, miss && `${plural(miss, "picture")} left out: only pictures stored inside the file can be used, because this page never fetches from other sites.`].filter(Boolean).join(" "), zip: tool.id });
    } catch (e) { m.fail(e); }
    go.disabled = false;
  }
  draw(); return { take: dz.take };
} });
const FONT = { id: "font", label: "Font", type: "select", options: [["sans", "Sans"], ["serif", "Serif"]] }, ptSize = (def) => ({ id: "pt", label: "Text size", type: "range", min: 7, max: 20, step: 1, def, unit: " pt" });
const htmlTool = paste({
  accept: ".html,.htm,.xhtml", name: "page.html", label: "Your HTML", mono: true, placeholder: "<h1>Hello</h1>\n<p>Paste HTML and CSS here, or open a file.</p>", preview: true,
  note: "Web addresses do not work here: browsers do not let one site read another. Save the page as an HTML file first, or paste its code. Scripts are not run, and only pictures stored inside the file show up.",
  opts: [{ id: "layout", label: "Layout width", hint: "Wider fits more on a page, with smaller text", type: "select", options: [["", "Page width"], ["800", "Tablet, 800 px"], ["1200", "Desktop, 1200 px"]] }, ...pageOpts({ margin: "narrow" })],
  bare: byScripts, make: (t, v) => ({ html: t, css: "body{line-height:1.4}", width: +v.layout || undefined, title: new DOMParser().parseFromString(t, "text/html").title.trim() }),
});
const markdownTool = paste({
  accept: ".md,.markdown,.mdown,.txt", name: "document.md", label: "Your Markdown", mono: true, placeholder: "# Title\n\nWrite **Markdown** here. Lists, tables, code and task lists work.", preview: true,
  opts: [FONT, ptSize(11), ...pageOpts()],
  async make(t, v) { const md = await L.marked(); return { html: await md.parse(t.replace(/^\ufeff?---\r?\n[\s\S]*?\r?\n---\r?\n/, "")), css: DOC_CSS + `body{font-family:${FAM[v.font][4]};font-size:${v.pt}pt}h1{font-size:2em}h2{font-size:1.5em}h3{font-size:1.2em}li:has(>input){list-style:none;margin-left:-1.4em}` }; },
});
const textTool = paste({
  accept: ".txt,.text,.log,.js,.ts,.jsx,.tsx,.py,.java,.c,.h,.cpp,.cs,.go,.rs,.rb,.php,.css,.html,.xml,.json,.yaml,.yml,.toml,.ini,.sh,.bat,.sql,.kt,.swift,.r,.md,.csv,.srt,text/*", name: "text.txt", label: "Your text", placeholder: "Type or paste text or code",
  opts: [{ id: "font", label: "Font", type: "select", options: [["sans", "Sans"], ["serif", "Serif"], ["mono", "Fixed width, for code"]] }, ptSize(11), { id: "lines", label: "Line numbers", type: "check" }, ...pageOpts()],
  make(t, v) {
    const ls = t.replace(/\r\n?/g, "\n").replace(/\f/g, "\n").replace(/\n+$/, "").split("\n"), w = String(ls.length).length, code = v.font === "mono";
    return { html: ls.map((l, i) => `<div dir="auto">${v.lines ? `<b>${i + 1}</b>` : ""}${esc(l) || (v.lines ? "" : "<br>")}</div>`).join(""), css: `body{font:${v.pt}pt/${code ? 1.35 : 1.45} ${FAM[v.font][4]};color:#111}div{white-space:pre-wrap;overflow-wrap:anywhere;tab-size:4;min-height:1.35em;${v.lines ? `position:relative;padding-left:${w * 0.62 + 1.2}em` : ""}}b{position:absolute;left:0;width:${w * 0.62}em;text-align:right;color:#888;font-weight:normal}` };
  },
});

export default {
  "image-to-pdf": imageToPdf, "word-to-pdf": wordToPdf, "excel-to-pdf": excelToPdf, "powerpoint-to-pdf": powerpointToPdf, "csv-to-pdf": csvToPdf,
  "html-to-pdf": htmlTool, "markdown-to-pdf": markdownTool, "text-to-pdf": textTool, "epub-to-pdf": epubToPdf, ...create,
};
