// Handwriting: text or PDF to handwriting, handwriting to typed PDF, and a clean thumbmark.
import { $, el, L, openJs, openLib, render, savePdf, out, stem, items, rows, allText, rgbOf, toBytes, toBlob, loadImage, canvasOf, drawLine, measure, ocr, ocrWords, langOptions, langStart, keepLang, unspace, textPic, visual, visualSize, embedPic, UserError, plural, tick } from "./core.js";
import { dropzone, fields, results, meter, toast, trackLate, asWords } from "./ui.js";
import { hasRtl, isRtl } from "./langs.js";
const F = new URL("../fonts/hand/", import.meta.url).href, KEY = "pb-hand";
const CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,?!'-:;()&₹";
const SIZES = { A4: [595.28, 841.89], Letter: [612, 792], Legal: [612, 1008] };
const mine = () => { try { return JSON.parse(localStorage[KEY] || "{}"); } catch { return {}; } };
const rng = (s) => () => ((s = (s * 16807) % 2147483647) - 1) / 2147483646;
let deva; const devaFont = () => (deva ||= new FontFace("HandDeva", `url(${F}kalam-devanagari-400-normal.woff2)`).load().then((f) => document.fonts.add(f)));
/** Glyph box: 1 em wide, 1.4 em tall, baseline at 1 em from the top. */
async function pen(doc, o) {
  const P = await L.lib(), { embedTtf } = await import("./own/ttf.js");
  const font = await embedTtf(P, doc, await (await fetch(F + (o.hand === "own" ? "casual" : o.hand) + ".ttf")).arrayBuffer()), set = new Set(font.getCharacterSet());
  const own = o.hand === "own" ? mine() : {}, k = { casual: 1.12, neat: 0.95, cursive: 0.72, own: 1.12 }[o.hand], r = rng(o.seed || 7), pics = new Map(), j = () => (r() - 0.5) * 2, mess = o.mess / 100, col = P.rgb(...rgbOf(o.ink));
  const plain = (s) => [...s].every((c) => own[c] || set.has(c.codePointAt(0)) || c === " ");
  const cw = (c, z) => (own[c] ? own[c].w * z * 1.05 : font.widthOfTextAtSize(c, z * k)), wide = (s, z) => { if (plain(s)) { let w = 0; for (const c of s) w += cw(c, z) + (o.gap || 0) * z * 0.01; return w; } return pic(s, z).w; };
  const pic = (s, z) => { const q = s + z; if (!pics.has(q)) { const K = 4, c = el("canvas"), f = `${z * 0.92 * K}px HandDeva, "Kohinoor Devanagari", "Nirmala UI", "Noto Sans", sans-serif`; let g = c.getContext("2d"); g.font = f; const w = Math.ceil(g.measureText(s).width) + 8; c.width = w; c.height = Math.ceil(z * K * 1.9); g = c.getContext("2d"); g.font = f; g.fillStyle = o.ink; g.textAlign = "left"; g.direction = hasRtl(s) ? "rtl" : "ltr"; g.fillText(s, 2, z * K * 1.3); pics.set(q, { c, w: w / K, h: c.height / K, b: c.height / K - z * 1.3 }); } return pics.get(q); };
  async function word(pg, s, x, y, z, fit) {
    if (!plain(s)) { const p = pic(s, z); p.im ||= await doc.embedPng(await toBytes(p.c)); const q = fit ? Math.min(1.15, fit / p.w) : 1; pg.drawImage(p.im, { x, y: y - p.b + j() * mess * z * 0.06, width: p.w * q, height: p.h, rotate: P.degrees(j() * mess * 1.5) }); return p.w * q; }
    const w0 = wide(s, z), q = fit ? Math.max(0.6, Math.min(1.2, fit / w0)) : 1, drift = j() * mess * 0.05; let X = x, i = 0;
    for (const c of s) {
      const zz = z * (1 + j() * mess * 0.09) * Math.min(1, q + 0.08), yy = y + (j() * 0.05 + drift * i++ * 0.3) * mess * z; const a = j() * mess * 5;
      if (c === " ") { X += cw(c, z) * q; continue; }
      if (own[c]) { const g = own[c]; if (g.p) { g.im ||= new Map(); if (!g.im.has(doc)) g.im.set(doc, await doc.embedPng(await tint(g.p, o.ink))); pg.drawImage(g.im.get(doc), { x: X, y: yy - 0.4 * zz, width: g.iw * zz, height: 1.4 * zz, rotate: P.degrees(a * 0.5) }); } else for (const st of g.s) { const d = st.map(([u, v], n) => { const vx = u + (1 - v) * Math.tan((o.slant * Math.PI) / 180) + j() * mess * 0.012, vy = v + j() * mess * 0.012; return `${n ? "L" : "M"}${(vx * zz).toFixed(2)} ${(vy * zz).toFixed(2)}`; }).join(" ") + (st.length < 2 ? " l0.1 0.1" : ""); pg.drawSvgPath(d, { x: X, y: yy + zz, borderColor: col, borderWidth: o.nib * zz * 0.055, borderLineCap: 1 }); } }
      else pg.drawText(c, { x: X, y: yy, size: zz * k, font, color: col, rotate: P.degrees(a), xSkew: P.degrees(o.slant), ...(o.nib > 1 && { renderMode: P.TextRenderingMode?.FillAndOutline, strokeColor: col, strokeWidth: (o.nib - 1) * 0.35 }) });
      X += (cw(c, z) + (o.gap || 0) * z * 0.01) * q;
    }
    return X - x;
  }
  return { word, wide };
}
/** Words, or words and the spaces between them, in the order in which they stand on the paper from left to right. of: the text of one. */
function placed(l, rtl, of = (w) => w) {
  if (!l.some((w) => hasRtl(of(w)))) return l; const kind = l.map((w) => (hasRtl(of(w)) ? true : /[\p{L}\p{N}]/u.test(of(w)) ? false : null)), v = [];
  kind.forEach((k, i) => { const a = kind.slice(0, i).findLast((q) => q != null) ?? rtl, b = kind.slice(i).find((q) => q != null) ?? rtl, d = k ?? (a === b ? a : rtl), r = v.at(-1); if (r?.d === d) r.l.push(l[i]); else v.push({ d, l: [l[i]] }); });
  for (const r of v) if (r.d) r.l.reverse(); return (rtl ? v.reverse() : v).flatMap((r) => r.l);
}
const tint = async (src, ink) => { const c = canvasOf(await loadImage(src)), g = c.getContext("2d"); g.globalCompositeOperation = "source-in"; g.fillStyle = ink; g.fillRect(0, 0, c.width, c.height); return toBytes(c); };
async function paper(pg, o, W, H) {
  const P = await L.lib(), blue = P.rgb(0.62, 0.74, 0.88), red = P.rgb(0.9, 0.5, 0.5), line = (a, b, c, d, color, t = 0.6) => pg.drawLine({ start: { x: a, y: b }, end: { x: c, y: d }, thickness: t, color });
  if (o.paper === "legal") pg.drawRectangle({ x: 0, y: 0, width: W, height: H, color: P.rgb(1, 0.98, 0.78) });
  if (o.paper === "grid") { for (let x = 0; x < W; x += 14.17) line(x, 0, x, H, blue, 0.3); for (let y = H; y > 0; y -= 14.17) line(0, y, W, y, blue, 0.3); }
  if (o.paper === "ruled" || o.paper === "legal") { for (let y = H - 76; y > 36; y -= o.lead) line(0, y, W, y, blue); line(66, 0, 66, H, red); }
}
async function write(text, o, title, progress) {
  await devaFont().catch(() => {});
  const { PDFDocument } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false }), p = await pen(d, o), [W, H] = SIZES[o.size], x0 = o.paper === "plain" || o.paper === "grid" ? 52 : 76, x1 = W - 40;
  o.lead = o.pt * o.space; let pg, y = 0; const r = rng(99);
  const page = async () => { pg = d.addPage([W, H]); await paper(pg, o, W, H); y = H - 76; }; await page();
  const ls = text.replace(/\r/g, "").split("\n"); let n = 0;
  const nl = async () => { y -= o.lead; if (y < 42) await page(); };
  for (const l of ls) {
    const rtl = isRtl(l), sp = o.pt * 0.32, edge = () => x0 + r() * o.mess * 0.05; let x = x0 + (l.match(/^\s*/)[0].replace(/\t/g, "    ").length * o.pt) / 3.5 + r() * o.mess * 0.05, from = x, line = [];
    const put = async () => { let at = rtl ? Math.max(x0, x1 - (from - x0) - line.reduce((a, w) => a + w.w + w.gap, -(line.at(-1)?.gap || 0))) : from; for (const w of placed(line, rtl, (w) => w.t)) { await p.word(pg, w.t, at, y + 2, o.pt); at += w.w + w.gap; } line = []; };
    const add = (t) => { const w = p.wide(t, o.pt), gap = sp * (1 + (r() - 0.5) * o.mess * 0.01); line.push({ t, w, gap }); x += w + gap; }, turn = async () => { await put(); await nl(); from = x = edge(); };
    for (const w of l.trim().split(/\s+/).filter(Boolean)) {
      let rest = w; if (x + p.wide(w, o.pt) > x1 && (line.length || x > x0 + sp)) await turn();
      while (rest) { let t = rest; while (p.wide(t, o.pt) > x1 - x0 && t.length > 1) t = [...t].slice(0, -1).join(""); add(t); rest = rest.slice(t.length); if (rest) await turn(); }
    }
    await put();
    await nl(); if (++n % 20 === 0) { progress?.(n / ls.length, "Writing…"); await tick(); }
  }
  if (y === H - 76 && d.getPageCount() > 1) d.removePage(d.getPageCount() - 1);
  d.setTitle(title); return savePdf(d);
}
async function inPlace(f, o, progress) {
  await devaFont().catch(() => {});
  const { PDFDocument } = await L.lib(), core = await import("./core.js"), js = await openJs(f.bytes), d = await PDFDocument.create({ updateMetadata: false }), p = await pen(d, o); let worker, any = false;
  try {
    for (let i = 1; i <= js.numPages; i++) {
      progress(i / js.numPages, `Writing page ${i} of ${js.numPages}`);
      const pg = await js.getPage(i), t = await (core.readPage ? core.readPage(pg, { ocr: "off" }) : items(pg)); const c = await render(pg, { scale: 2.2, noText: true });
      if (!t.items.some((x) => x.s.trim())) { const im = await d.embedJpg(await toBytes(c, "image/jpeg", 0.85)); d.addPage([t.w, t.h]).drawImage(im, { x: 0, y: 0, width: t.w, height: t.h }); continue; }
      // A tick that is drawn is still on the picture. One that was a letter went away with the text, and gets a new one.
      const marked = (x) => { const k = c.width / t.w, v = c.getContext("2d").getImageData(x.x * k, (x.y - x.size * 0.7) * k, Math.max(1, x.size * 0.9 * k), Math.max(1, x.size * 0.7 * k)).data; let dark = 0; for (let j = 1; j < v.length; j += 4) if (v[j] < 110) dark++; return dark * 4 > v.length * 0.03; };
      any = true; const n = d.addPage([t.w, t.h]); n.drawImage(await d.embedJpg(await toBytes(c, "image/jpeg", 0.85)), { x: 0, y: 0, width: t.w, height: t.h });
      for (const q of rows(t.items.flatMap((x) => (!x.field || !/^\[[ x]\]$/.test(x.s) ? [x] : x.s === "[x]" && !marked(x) ? [{ ...x, s: "x", w: x.size * 0.5 }] : [])), 0.8)) for (const s of q.segs) { const ws = s.text.trim().split(/(\s+)/), full = p.wide(s.text.trim(), s.size), k = (s.x2 - s.x) / Math.max(1, full); let x = s.x; for (const w of placed(ws, isRtl(s.text))) { const ww = p.wide(w, s.size) * k; if (w.trim()) await p.word(n, w, x, t.h - s.y, s.size, ww); x += ww; } }
      // Text that stands sideways is not in rows. It is turned about the place where it starts.
      const { pushGraphicsState, popGraphicsState, concatTransformationMatrix } = await L.lib(); for (const s of t.items) if (s.ang && s.s.trim()) { const a = (-s.ang * Math.PI) / 180, c = Math.cos(a), b = Math.sin(a); n.pushOperators(pushGraphicsState(), concatTransformationMatrix(c, b, -b, c, s.x, t.h - s.y)); await p.word(n, s.s.trim(), 0, 0, s.size, s.w); n.pushOperators(popGraphicsState()); }
    }
  } finally { js.loadingTask.destroy(); }
  if (!any) throw new UserError("There is no typed text on these pages, only pictures. Choose Notebook paper: scanned pages are then read with OCR first.");
  return savePdf(d);
}
const handOpts = [
  { id: "hand", label: "Handwriting", type: "select", options: [["casual", "Casual"], ["neat", "Neat"], ["cursive", "Cursive"], ["own", "My own letters"]] },
  { id: "ink", label: "Ink", type: "color", def: "#1B3A8C" }, { id: "nib", label: "Pen", type: "select", options: [["1", "Fine"], ["1.6", "Medium"], ["2.4", "Bold"]] },
  { id: "slant", label: "Slant", type: "range", min: -10, max: 25, def: 3, unit: "°" }, { id: "mess", label: "Messiness", type: "range", min: 0, max: 100, def: 45, unit: "%" }];
const pageOpts = (show) => [{ id: "paper", label: "Paper", type: "select", options: [["ruled", "Ruled"], ["legal", "Yellow legal pad"], ["plain", "Plain"], ["grid", "Grid"]], show }, { id: "size", label: "Page size", type: "select", options: Object.keys(SIZES).map((x) => [x, x]), show }, { id: "pt", label: "Letter size", type: "range", min: 11, max: 30, def: 17, unit: " pt", show }, { id: "space", label: "Line spacing", type: "range", min: 1.1, max: 2.4, step: 0.1, def: 1.5, show }, { id: "gap", label: "Letter spacing", type: "range", min: -8, max: 20, def: 0, show }];
const norm = (v) => ({ ...v, nib: +v.nib, seed: 1 + Math.floor(Math.random() * 1e6) });

/** Letters drawn on screen, or cut from a photo of the printed sheet. */
function lettersUI(onchange) {
  let cur = 0, strokes = [], got = mine(); const grid = el("div.hw"), pad = el("canvas.pad", { "aria-label": "Draw the letter here" }), lab = el("p", { "aria-live": "polite" }), g = pad.getContext("2d"); pad.width = 300; pad.height = 420; pad.style.width = "200px"; let down;
  const keep = () => { try { localStorage[KEY] = JSON.stringify(got, (k, v) => (k === "im" ? undefined : v)); } catch { toast("This browser has no room to keep your letters."); } onchange?.(); };
  const paintTo = (c, x) => { const q = c.getContext("2d"), w = c.width, h = c.height; q.clearRect(0, 0, w, h); if (!x) return; if (x.p) { loadImage(x.p).then((i) => q.drawImage(i, 0, 0, x.iw * w, h)); return; } q.lineWidth = w * 0.05; q.lineCap = q.lineJoin = "round"; for (const s of x.s) { q.beginPath(); s.forEach(([a, b], i) => q[i ? "lineTo" : "moveTo"](a * w, (b * h) / 1.4)); if (s.length < 2) q.lineTo(s[0][0] * w + 0.5, (s[0][1] * h) / 1.4); q.stroke(); } };
  const redraw = () => { g.clearRect(0, 0, 300, 420); g.strokeStyle = "#E0480F"; g.lineWidth = 1; g.beginPath(); g.moveTo(0, 300); g.lineTo(300, 300); g.stroke(); g.strokeStyle = "#D9D0C0"; g.beginPath(); g.moveTo(0, 165); g.lineTo(300, 165); g.stroke(); g.fillStyle = "rgba(0,0,0,.08)"; g.font = "270px Arial"; g.textAlign = "center"; g.fillText(CHARS[cur], 150, 300); g.strokeStyle = g.fillStyle = "#1B3A8C"; g.lineWidth = 14; g.lineCap = g.lineJoin = "round"; for (const s of strokes) { g.beginPath(); s.forEach(([x, y], i) => g[i ? "lineTo" : "moveTo"](x * 300, y * 300)); if (s.length < 2) g.lineTo(s[0][0] * 300 + 0.5, s[0][1] * 300); g.stroke(); } lab.textContent = `Draw “${CHARS[cur]}”, sitting on the orange line. ${Object.keys(got).length} of ${CHARS.length} done.`; };
  const at = (e) => { const b = pad.getBoundingClientRect(); return [+((e.clientX - b.left) / b.width).toFixed(3), +(((e.clientY - b.top) / b.height) * 1.4).toFixed(3)]; };
  pad.onpointerdown = (e) => { pad.setPointerCapture(e.pointerId); down = [at(e)]; strokes.push(down); redraw(); }; pad.onpointermove = (e) => { if (!down) return; const p = at(e), l = down[down.length - 1]; if (Math.hypot(p[0] - l[0], p[1] - l[1]) > 0.012) { down.push(p); redraw(); } }; pad.onpointerup = pad.onpointercancel = () => (down = null);
  const save = () => { if (strokes.length) { const xs = strokes.flat().map((p) => p[0]), lo = Math.min(...xs), hi = Math.max(...xs); got[CHARS[cur]] = { s: strokes.map((s) => s.map(([x, y]) => [+(x - lo + 0.03).toFixed(3), y])), w: +(hi - lo + 0.12).toFixed(3) }; keep(); } cur = (cur + 1) % CHARS.length; strokes = []; draw(); };
  const draw = () => { grid.replaceChildren(...[...CHARS].map((c, i) => { const cv = el("canvas"); cv.width = 50; cv.height = 70; paintTo(cv, got[c]); return el("button", { type: "button", "aria-current": String(i === cur), "aria-label": `Letter ${c}${got[c] ? ", done" : ""}`, onclick: () => { cur = i; strokes = got[c]?.s ? structuredClone(got[c].s) : []; draw(); } }, cv, c); })); redraw(); };
  const COLS = 10, ROWS = 8, sheet = async () => { const { PDFDocument, rgb } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false }), p = d.addPage(SIZES.A4), X = 60, Y = 90, w = 475 / COLS, h = 660 / ROWS; await drawLine(d, p, "Fill every box with its letter, resting on the line, in dark ink. Then photograph the full sheet.", { x: 60, y: 800, size: 10.5 }); for (const [x, y] of [[X, Y], [X + 475, Y], [X, Y + 660], [X + 475, Y + 660]]) p.drawRectangle({ x: x - 6, y: y - 6, width: 12, height: 12, color: rgb(0, 0, 0) }); for (let i = 0; i < CHARS.length; i++) { const x = X + (i % COLS) * w, y = Y + 660 - (Math.floor(i / COLS) + 1) * h; p.drawRectangle({ x, y, width: w, height: h, borderColor: rgb(0.8, 0.8, 0.8), borderWidth: 0.5 }); p.drawLine({ start: { x: x + 5, y: y + 22 }, end: { x: x + w - 5, y: y + 22 }, thickness: 0.4, color: rgb(0.85, 0.85, 0.85) }); await drawLine(d, p, CHARS[i], { x: x + 3, y: y + h - 11, size: 8, color: "#999999" }); } (await import("./core.js")).download(new Blob([await savePdf(d)], { type: "application/pdf" }), "handwriting-sheet.pdf"); };
  const cut = el("div"), photo = dropzone({ accept: "image/*", label: "Add a photo of the sheet", small: true, onfiles: async ([f]) => {
    const im = await loadImage(new Blob([f.bytes], { type: f.type })), box = el("div.corners", {}, el("img", { src: im.src, alt: "Your sheet" })), pts = [[0.1, 0.1], [0.9, 0.1], [0.9, 0.9], [0.1, 0.9]];
    pts.forEach((p, i) => { const h = el("i", { tabindex: "0", role: "slider", "aria-label": `Corner ${i + 1}` }), set = () => { h.style.left = p[0] * 100 + "%"; h.style.top = p[1] * 100 + "%"; }; set(); h.onpointerdown = (e) => { h.setPointerCapture(e.pointerId); h.onpointermove = (m) => { const b = box.getBoundingClientRect(); p[0] = Math.min(1, Math.max(0, (m.clientX - b.left) / b.width)); p[1] = Math.min(1, Math.max(0, (m.clientY - b.top) / b.height)); set(); }; }; h.onpointerup = () => (h.onpointermove = null); h.onkeydown = (e) => { const m = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (m) { e.preventDefault(); p[0] += m[0] * 0.003; p[1] += m[1] * 0.003; set(); } }; box.append(h); });
    cut.replaceChildren(el("p.small", {}, "Put the four rings on the four black squares."), box, el("p.acts", {}, el("button.btn.small", { type: "button", onclick: () => { try { const n = slice(im, pts); cut.replaceChildren(el("p.good", {}, `${plural(n, "letter")} saved.`)); } catch (e) { toast(e.message); } } }, "Cut out the letters")));
  } });
  function slice(im, pts) {
    const src = canvasOf(im, ...(() => { const k = Math.min(1, 2400 / Math.max(im.naturalWidth, im.naturalHeight)); return [im.naturalWidth * k, im.naturalHeight * k]; })(), "#fff"), S = src.getContext("2d").getImageData(0, 0, src.width, src.height), W = 95 * COLS, H = 165 * ROWS / 1.25 | 0, P4 = pts.map(([x, y]) => [x * src.width, y * src.height]);
    // Perspective map from the unit square to the four corners.
    const [[x0, y0], [x1, y1], [x2, y2], [x3, y3]] = P4, dx1 = x1 - x2, dx2 = x3 - x2, dy1 = y1 - y2, dy2 = y3 - y2, sx = x0 - x1 + x2 - x3, sy = y0 - y1 + y2 - y3, D = dx1 * dy2 - dx2 * dy1, G = (sx * dy2 - dx2 * sy) / D, Hh = (dx1 * sy - sx * dy1) / D, a = x1 - x0 + G * x1, b = x3 - x0 + Hh * x3, d = y1 - y0 + G * y1, e = y3 - y0 + Hh * y3;
    const gray = new Uint8Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const u = x / W, v = y / H, z = G * u + Hh * v + 1, i = (Math.min(src.height - 1, Math.max(0, Math.round((d * u + e * v + y0) / z))) * src.width + Math.min(src.width - 1, Math.max(0, Math.round((a * u + b * v + x0) / z)))) * 4; gray[y * W + x] = (S.data[i] * 3 + S.data[i + 1] * 6 + S.data[i + 2]) / 10; }
    const cw = W / COLS, ch = H / ROWS, lab = ch * 0.16, base = ch * (1 - 22 / 82.5), em = base - lab; let n = 0;
    for (let i = 0; i < CHARS.length; i++) {
      const X = Math.round((i % COLS) * cw), Y = Math.round(Math.floor(i / COLS) * ch), v = []; for (let y = lab; y < ch - 3; y += 2) for (let x = 4; x < cw - 4; x += 2) v.push(gray[(Y + (y | 0)) * W + X + (x | 0)]); v.sort((p, q) => p - q); const bg = v[(v.length * 0.7) | 0], thr = bg - Math.max(45, bg * 0.28); let lo = 1e9, hi = -1, cnt = 0;
      for (let y = lab | 0; y < ch - 3; y++) for (let x = 4; x < cw - 4; x++) if (gray[(Y + y) * W + X + x] < thr) { cnt++; if (x < lo) lo = x; if (x > hi) hi = x; } if (cnt < 12) continue;
      const w = Math.ceil(hi - lo + 5), h = Math.round(em * 1.4), c = el("canvas"); c.width = w; c.height = h; const q = c.getContext("2d"), I = q.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const yy = Math.round(lab + y), xx = lo - 2 + x; if (yy < ch - 3 && xx > 3 && xx < cw - 4) I.data[(y * w + x) * 4 + 3] = Math.max(0, Math.min(255, ((thr + 22 - gray[(Y + yy) * W + X + xx]) / 44) * 255)); } q.putImageData(I, 0, 0); got[CHARS[i]] = { p: c.toDataURL(), iw: +(w / em).toFixed(3), w: +(w / em + 0.04).toFixed(3) }; n++;
    }
    if (n < 5) throw new UserError("Almost no letters were found. Check the four corners and the light."); keep(); draw(); return n;
  }
  draw();
  return el("div", {}, el("p.note", {}, "Letters you leave out use the Casual hand. The letters you draw are saved on this device."), lab, pad, el("div.tools", {}, el("button.btn.small", { type: "button", onclick: save }, "Save and next"), el("button.btn.ghost.small", { type: "button", onclick: () => { strokes = []; redraw(); } }, "Clear"), el("button.btn.ghost.small", { type: "button", onclick: () => { got = {}; keep(); strokes = []; draw(); } }, "Forget all my letters")), grid, el("h3", {}, "Or use a photo of your writing"), el("p", {}, el("button.lnk", { type: "button", onclick: sheet }, "Download the sheet to print")), photo.box, cut);
}
/** Scans that can be written by hand again: languages whose letters the pens have. */
const HANDS = ["eng", "spa", "fra", "deu", "por", "ita", "nld", "ind", "hin", "mar", "ben", "guj", "tam", "tel", "kan"];
function mountHand(root, tool) {
  const pdf = tool.id === "pdf-to-handwriting"; let file; const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), ta = el("textarea", { rows: "9", "aria-label": "Your text", placeholder: "Type or paste your text" }), nm = el("p.small"), book = (o) => !pdf || o.mode === "book";
  const f = fields([...(pdf ? [{ id: "mode", label: "Pages", type: "select", wide: true, options: [["keep", "Keep the design, change the typed text"], ["book", "Write it on notebook paper"]] }, { id: "lang", label: "Language of scanned pages", hint: "Pages without text are read with OCR", type: "select", def: langStart({ before: true, only: HANDS }), options: langOptions({ before: true, only: HANDS }), show: book }] : []), ...handOpts, ...pageOpts(book)], () => (own.hidden = f.val.hand !== "own")), own = el("section.step", { hidden: true }, el("h2", {}, "Your letters"), lettersUI());
  const dz = pdf && dropzone({ onfiles: ([x]) => { file = x; nm.textContent = `${x.name}, ${plural(x.pages, "page")}`; } });
  const go = el("button.btn", { type: "button", onclick: async () => { go.disabled = true; res.hidden = true; try { const o = norm(f.val); let b, n = "handwriting"; if (pdf) { if (!file) throw new UserError("Choose a PDF first."); n = stem(file.name) + "-handwriting"; if (o.mode === "keep") b = await inPlace(file, o, m.set); else { const t = await allText(file.bytes, (p, s) => m.set(p * 0.6, s), { ocr: "auto", langs: o.lang }); if (!t.join("").trim()) throw new UserError("No text was found in this PDF."); b = await write(t.join("\n\n"), o, n, m.set); } } else { if (!ta.value.trim()) throw new UserError("Type or paste some text first."); b = await write(ta.value, o, n, m.set); } m.done(); results(res, [out(n + ".pdf", b)], { note: "For your own notes and designs. Do not use it to copy another person's writing or signature." }); } catch (e) { m.fail(e); } go.disabled = false; } }, "Write it by hand");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, pdf ? "1. Your file" : "1. Your text"), pdf ? dz.box : el("p", {}, ta), nm), el("section.step", {}, el("h2", {}, "2. Style"), f.box), own, el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  return dz && { take: dz.take };
}

/* ---------- Handwriting to typed PDF ---------- */
/** Even out the light: divide by a blurred copy. */
export function flatten(c) {
  const g = c.getContext("2d", { willReadFrequently: true }), W = c.width, H = c.height, s = el("canvas"); s.width = Math.max(1, W >> 4); s.height = Math.max(1, H >> 4); const q = s.getContext("2d"); q.filter = "blur(4px)"; q.drawImage(c, 0, 0, s.width, s.height); if (!("filter" in g)) { q.imageSmoothingQuality = "high"; q.drawImage(canvasOf(s, s.width / 7, s.height / 7), 0, 0, s.width, s.height); } /* Safari has no blur */ const bg = el("canvas"); bg.width = W; bg.height = H; const b = bg.getContext("2d"); b.imageSmoothingQuality = "high"; b.drawImage(s, 0, 0, W, H);
  const I = g.getImageData(0, 0, W, H), B = b.getImageData(0, 0, W, H).data, out = new Uint8ClampedArray(W * H); for (let i = 0, k = 0; k < out.length; i += 4, k++) { const l = I.data[i] * 0.3 + I.data[i + 1] * 0.59 + I.data[i + 2] * 0.11, m = B[i] * 0.3 + B[i + 1] * 0.59 + B[i + 2] * 0.11; out[k] = Math.min(255, (l / Math.max(20, m)) * 245); } return { g: out, W, H, I };
}
const typed = {
  accept: ".pdf,image/*", multi: true, each: true, action: "Turn into text",
  opts: [{ id: "mode", label: "Result", type: "select", wide: true, options: [["place", "Typed text, same layout"], ["flow", "Typed text in paragraphs"], ["scan", "Clean scan, keep my handwriting"]] }, { id: "lang", label: "Language", type: "select", def: langStart({ before: true }), options: langOptions({ before: true }), show: (o) => o.mode !== "scan" }, { id: "fam", label: "Font", type: "select", options: [["sans", "Sans"], ["serif", "Serif"], ["mono", "Typewriter"]], show: (o) => o.mode !== "scan" }],
  async run({ file, opts: o, progress }) {
    const { PDFDocument } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false }), js = file.pdf ? await openJs(file.bytes) : null, N = js?.numPages || 1; let w, text = [], conf = [], i = 1;
    if (o.mode !== "scan") keepLang(o.lang), w = await ocr(o.lang, (p) => progress((i - 1 + p) / N, `Reading page ${i} of ${N}`));
    try {
      for (; i <= N; i++) {
        progress((i - 1) / N, `Page ${i} of ${N}`); let c, pw, ph;
        if (js) { const p = await js.getPage(i), v = p.getViewport({ scale: 1 }); pw = v.width; ph = v.height; c = await render(p, { scale: 2200 / Math.max(pw, ph) }); } else { const im = await loadImage(file.file || new Blob([file.bytes], { type: file.type })), k = Math.min(1, 2400 / Math.max(im.naturalWidth, im.naturalHeight)); c = canvasOf(im, im.naturalWidth * k, im.naturalHeight * k, "#fff"); const z = 841.89 / Math.max(c.width, c.height); pw = c.width * z; ph = c.height * z; }
        const f = flatten(c); for (let a = 0, k = 0; k < f.g.length; a += 4, k++) { const v = Math.max(0, Math.min(255, (f.g[k] - 95) * 1.9)); f.I.data[a] = f.I.data[a + 1] = f.I.data[a + 2] = v; f.I.data[a + 3] = 255; } c.getContext("2d").putImageData(f.I, 0, 0);
        if (o.mode === "scan") { d.addPage([pw, ph]).drawImage(await d.embedJpg(await toBytes(c, "image/jpeg", 0.8)), { x: 0, y: 0, width: pw, height: ph }); continue; }
        const { data } = await w.recognize(c, {}, { blocks: true, text: true }), ws = ocrWords(data).filter((x) => x.s.trim() && x.conf > 20), k = pw / c.width; text.push(unspace(data.text.trim())); conf.push(...ws.map((x) => x.conf));
        if (o.mode === "place") { const pg = d.addPage([pw, ph]); for (const x of ws) { const lh = (x.line.y1 - x.line.y0) * k; let z = Math.min(24, Math.max(7, lh * 0.72)); const m = await measure(d, x.s, { size: z, fam: o.fam }), room = (x.x1 - x.x0) * k * 1.08; if (m > room) z = Math.max(5, (z * room) / m); await drawLine(d, pg, x.s, { x: x.x0 * k, y: ph - x.line.y1 * k + lh * 0.22, size: z, fam: o.fam }); } }
      }
    } finally { js?.loadingTask.destroy(); await w?.terminate(); }
    const n = stem(file.name); if (o.mode === "scan") return { outs: [out(n + "-clean.pdf", await savePdf(d))] };
    const all = text.join("\n\n"); if (!all.trim()) throw new UserError("No words could be read. Try a sharper photo in even light, and check the language.");
    const sure = Math.round(conf.reduce((a, b) => a + b, 0) / Math.max(1, conf.length)); let pdf;
    if (o.mode === "flow") { const { htmlToPdf } = await import("./html2pdf.js"), { esc } = await import("./core.js"); pdf = await htmlToPdf(all.split(/\n\s*\n/).map((p) => `<p dir="auto">${esc(unspace(p.replace(/\n/g, " ")))}</p>`).join(""), { size: SIZES.A4, margin: 56, title: n, css: `body{font:15px/1.6 ${{ sans: "Arial", serif: "'Times New Roman'", mono: "'Courier New'" }[o.fam]}}` }); } else pdf = await savePdf(d);
    return { outs: [out(n + "-typed.pdf", pdf), out(n + ".txt", all)], note: `The reader was ${sure}% sure on average. It is made for print, so neat, separate letters work best and joined writing often fails. Check every line.` };
  },
};

/* ---------- Thumbmark ---------- */
function thumb(root) {
  let base; const m = meter(), res = el("div.plate.out", { hidden: true }), view = el("canvas.pic.chk", { hidden: true, "aria-label": "Your thumbprint" }); view.style.maxHeight = "360px";
  const f = fields([{ id: "ink", label: "Ink", type: "select", options: [["#111111", "Black"], ["#1B3A8C", "Blue"], ["#B42318", "Red"], ["#5B2A86", "Violet"]] }, { id: "sens", label: "Sensitivity", hint: "Lower keeps only dark ridges, higher keeps faint ones", type: "range", min: 0, max: 100, def: 50 }, { id: "white", label: "White background", hint: "For forms that refuse transparent pictures; saved as JPG", type: "check" }, { id: "kb", label: "Largest size, KB", hint: "JPG only", type: "number", min: 5, def: 50, show: (o) => o.white }], () => draw());
  const dz = dropzone({ accept: "image/*", label: "Choose or take a photo", onfiles: async ([x]) => {
    base = null; view.hidden = res.hidden = go.disabled = true; m.done(); let im;
    try { im = await loadImage(new Blob([x.bytes], { type: x.type })); } catch { return m.fail(new UserError(/hei[cf]/i.test(x.type + x.name) ? `This browser cannot read “${x.name}”. HEIC photos open in Safari. iPhones can save photos as JPG instead: look under Settings, Camera, Formats.` : `“${x.name}” could not be opened. It is damaged or is not a picture this browser can read.`), false); }
    const k = Math.min(1, 1400 / Math.max(im.naturalWidth, im.naturalHeight)); base = flatten(canvasOf(im, im.naturalWidth * k, im.naturalHeight * k, "#fff")); draw(); if (!base.clear) m.fail(new UserError("No clear print was found in this photo. Use dark ink on plain white paper, go closer, and take it again in daylight."), false);
  } });
  function draw() {
    if (!base) return; const { g, W, H } = base, h = new Array(256).fill(0); for (const v of g) h[v]++; let sum = 0, sb = 0, wb = 0, best = 0, T = 128; h.forEach((n, i) => (sum += i * n)); let apart = 0; for (let i = 0; i < 256; i++) { wb += h[i]; if (!wb) continue; const wf = g.length - wb; if (!wf) break; sb += i * h[i]; const q = wb * wf * (sb / wb - (sum - sb) / wf) ** 2; if (q > best) { best = q; T = i; apart = (sum - sb) / wf - sb / wb; } } base.clear = apart > 20;
    const t = T + (f.val.sens - 50) * 0.9, al = new Uint8ClampedArray(g.length); for (let i = 0; i < g.length; i++) al[i] = ((t + 16 - g[i]) / 32) * 255;
    // Trim to where the ink is: ignore rows and columns with only specks.
    const rx = new Array(W).fill(0), ry = new Array(H).fill(0); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (al[y * W + x] > 128) { rx[x]++; ry[y]++; } const span = (a, n) => { const z = Math.max(3, n * 0.02); let i = a.findIndex((v) => v > z), j = a.length - 1; while (j > i && a[j] <= z) j--; return i < 0 ? [0, a.length - 1] : [Math.max(0, i - 12), Math.min(a.length - 1, j + 12)]; }, [x0, x1] = span(rx, H), [y0, y1] = span(ry, W);
    view.width = x1 - x0 + 1; view.height = y1 - y0 + 1; const q = view.getContext("2d"), I = q.createImageData(view.width, view.height), c = rgbOf(f.val.ink).map((v) => v * 255); for (let y = 0; y < view.height; y++) for (let x = 0; x < view.width; x++) { const i = (y * view.width + x) * 4; I.data[i] = c[0]; I.data[i + 1] = c[1]; I.data[i + 2] = c[2]; I.data[i + 3] = al[(y + y0) * W + x + x0]; } q.putImageData(I, 0, 0); view.hidden = false; go.disabled = !base.clear;
  }
  const go = el("button.btn", { type: "button", disabled: true, onclick: async () => { go.disabled = true; res.used = res.sig(); let warn; try { let o, n = 0; m.set(0.1, "Saving…"); if (f.val.white) { const c = canvasOf(view, view.width, view.height, "#fff"); let b, q = 0.92, k = 1; do { m.set(0.1 + n++ * 0.05, "Trying sizes…"); b = await toBlob(k < 1 ? canvasOf(c, c.width * k, c.height * k, "#fff") : c, "image/jpeg", q); if (q > 0.4) q -= 0.12; else k *= 0.8; } while (b.size > (f.val.kb || 1e9) * 1000 && k > 0.1); o = out("thumbmark.jpg", b); if (b.size > (f.val.kb || 1e9) * 1000) warn = `Ready, but still over ${f.val.kb} KB`; } else o = out("thumbmark.png", await toBlob(view)); m.done(); results(res, [o], { note: "Use only your own thumbprint. Place it on a form with Sign PDF.", ...(warn && { warn }) }); } catch (e) { m.fail(e); } go.disabled = false; } }, "Make thumbprint");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Photo of your inked thumbprint"), dz.box, view), el("section.step", {}, el("h2", {}, "2. Clean it up"), f.box), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res); trackLate(res, root.firstChild, () => asWords(f.val));
  return { take: dz.take };
}
const h = { mount: mountHand };
export default { "text-to-handwriting": h, "pdf-to-handwriting": h, "handwriting-to-pdf": typed, "thumbmark-generator": { mount: thumb } };
