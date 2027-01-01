// Photo and signature fitter: crop to the shape a form asks for, save at exact pixels inside a KB range, then read the saved file back and check it.
// KB: some sites count 1000 bytes, others 1024. The largest limit uses 1000 and the smallest 1024, the stricter side each time, so the file passes either way.
import { el, out, download, loadImage, canvasOf, toBytes, tick, UserError } from "./core.js";
import { dropzone, fields, meter, busy, toDesk, handTo, wayBack, nextLine, headOf, took, wasSaved, watched, unwatched } from "./ui.js";
import { limitsBar } from "./limits.js";

const FULL = 12e6, VIEW = 1200, ZOOM = 10, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), num = (n) => n.toLocaleString("en-IN"), size = (n) => `${num(Math.round(n / 102.4) / 10)} KB`;
const join = (...p) => { const r = new Uint8Array(p.reduce((a, x) => a + x.length, 0)); let i = 0; for (const x of p) { r.set(x, i); i += x.length; } return r; };
const FILL = new TextEncoder().encode("Blank filler, added to reach the smallest file size asked for. ");
const filler = (n) => { const a = new Uint8Array(n).fill(32); a.set(FILL.subarray(0, n)); return a; };

/* ---------- Inside JPG and PNG files ---------- */
const seg = (b, i) => (b[i + 2] << 8) | b[i + 3];
const isJfif = (b) => b[2] === 0xff && b[3] === 0xe0 && b[6] === 0x4a && b[7] === 0x46;
function jpgDpi(b, dpi) {
  if (!isJfif(b)) b = join(b.subarray(0, 2), [0xff, 0xe0, 0, 16, 0x4a, 0x46, 0x49, 0x46, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0], b.subarray(2));
  b[13] = 1; b[14] = b[16] = dpi >> 8; b[15] = b[17] = dpi & 255; return b;
}
/** Comment blocks (FF FE) right after the header. Every reader skips them. One block holds 65,533 bytes at most and costs 4 more. */
function jpgPad(b, to) {
  const at = isJfif(b) ? 4 + seg(b, 2) : 2, p = []; let need = to - b.length;
  while (need > 0) { let n = Math.min(65533, Math.max(0, need - 4)); const left = need - n - 4; if (left > 0 && left < 4) n -= 4; p.push([0xff, 0xfe, (n + 2) >> 8, (n + 2) & 255], filler(n)); need -= n + 4; }
  return join(b.subarray(0, at), ...p, b.subarray(at));
}
const crcT = Uint32Array.from({ length: 256 }, (_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n; });
const u32 = (n) => [(n >>> 24) & 255, (n >>> 16) & 255, (n >>> 8) & 255, n & 255], r32 = (b, i) => ((b[i] << 24) | (b[i + 1] << 16) | (b[i + 2] << 8) | b[i + 3]) >>> 0;
function chunk(name, data) { const d = join([...name].map((c) => c.charCodeAt(0)), data); let c = ~0; for (const x of d) c = crcT[(c ^ x) & 255] ^ (c >>> 8); return join(u32(data.length), d, u32(~c >>> 0)); }
/** Chunks go right after IHDR, which always ends at byte 33. */
const pngAdd = (b, c) => join(b.subarray(0, 33), c, b.subarray(33));
function pngFind(b, name) { for (let i = 8; i + 8 < b.length; i += r32(b, i) + 12) if (String.fromCharCode(...b.subarray(i + 4, i + 8)) === name) return i; return -1; }
function pngDpi(b, dpi) { const i = pngFind(b, "pHYs"); if (i > 0) b = join(b.subarray(0, i), b.subarray(i + 21)); const d = u32(Math.round(dpi / 0.0254)); return pngAdd(b, chunk("pHYs", join(d, d, [1]))); }
const pngPad = (b, to) => (to > b.length ? pngAdd(b, chunk("tEXt", join([...("Comment\0")].map((c) => c.charCodeAt(0)), filler(Math.max(0, to - b.length - 20))))) : b);
const kindOf = (b) => (b[0] === 0xff && b[1] === 0xd8 ? "jpg" : b[0] === 0x89 && b[1] === 0x50 ? "png" : "");
function readDpi(b) { if (kindOf(b) === "jpg") return isJfif(b) && b[13] === 1 ? (b[14] << 8) | b[15] : 0; const i = pngFind(b, "pHYs"); return i > 0 && b[i + 16] === 1 ? Math.round(r32(b, i + 8) * 0.0254) : 0; }
/** A JPG or PNG with its dpi noted. The mark sits near the start, so the rest is not read. Other kinds come back as they are. */
export async function withDpi(blob, dpi) { const b = new Uint8Array(await blob.slice(0, 4096).arrayBuffer()), k = kindOf(b); return k ? new Blob([(k === "jpg" ? jpgDpi : pngDpi)(b, dpi), blob.slice(4096)], { type: blob.type }) : blob; }

/* ---------- The picture ---------- */
/** Image() turns a phone photo upright by its rotation tag. Only copies of a safe size are kept: one to save from, one to show. */
export async function open(f) {
  let im;
  try { im = await loadImage(f.file); } catch { throw new UserError(/hei[cf]/i.test(f.type + f.name) ? `This browser cannot read “${f.name}”. HEIC photos open in Safari. iPhones can save photos as JPG instead: look under Settings, Camera, Formats.` : `“${f.name}” could not be opened. It is damaged or is not a picture this browser can read.`); }
  const W = im.naturalWidth || 1000, H = im.naturalHeight || 1000, k = Math.min(1, Math.sqrt(FULL / (W * H)));
  await tick(); const full = shrink(im, W * k, H * k); await tick();
  const v = Math.min(1, VIEW / Math.max(full.width, full.height));
  return { name: f.name, bytes: f.size, W, H, full, w: full.width, h: full.height, view: shrink(full, full.width * v, full.height * v) };
}
function shrink(im, w, h) { const c = el("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.drawImage(im, 0, 0, c.width, c.height); return c; }

/** Learns how bright the paper is in each part of the picture (a small map), and how dark the ink gets against it. */
function learnPaper(p) {
  const { width: w, height: h } = p.view, d = p.view.getContext("2d").getImageData(0, 0, w, h).data, s = Math.max(8, Math.round(Math.max(w, h) / 24)), nx = Math.ceil(w / s), ny = Math.ceil(h / s), cell = [];
  for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) {
    const hist = [new Uint32Array(256), new Uint32Array(256), new Uint32Array(256)]; let n = 0;
    for (let j = y * s; j < Math.min(h, (y + 1) * s); j++) for (let i = x * s; i < Math.min(w, (x + 1) * s); i++) { const o = (j * w + i) * 4; for (let c = 0; c < 3; c++) hist[c][d[o + c]]++; n++; }
    cell.push(hist.map((q) => { let a = 0, v = 255; while (v > 0 && (a += q[v]) < n * 0.2) v--; return v; }));
  }
  // A cell full of ink borrows the paper next to it.
  const c = el("canvas"); c.width = nx; c.height = ny; const g = c.getContext("2d"), m = g.createImageData(nx, ny), lum = (v) => v[0] * 0.3 + v[1] * 0.59 + v[2] * 0.11;
  for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { const me = cell[y * nx + x]; let best = me; for (let j = Math.max(0, y - 1); j <= Math.min(ny - 1, y + 1); j++) for (let i = Math.max(0, x - 1); i <= Math.min(nx - 1, x + 1); i++) { const v = cell[j * nx + i]; if (lum(v) > lum(best)) best = v; } const v = lum(me) < lum(best) * 0.75 ? best : me; m.data.set([v[0], v[1], v[2], 255], (y * nx + x) * 4); }
  g.putImageData(m, 0, 0); p.paper = c;
  const b = shrink(c, w, h).getContext("2d").getImageData(0, 0, w, h).data, q = new Uint32Array(101); let a = 0, v = 0;
  for (let i = 0; i < d.length; i += 4) q[Math.min(100, Math.round((100 * (d[i] * 0.3 + d[i + 1] * 0.59 + d[i + 2] * 0.11)) / Math.max(1, b[i] * 0.3 + b[i + 1] * 0.59 + b[i + 2] * 0.11)))]++;
  while (v < 100 && (a += q[v]) < w * h * 0.004) v++;
  p.dark = v / 100;
}
/** Paper goes to white, ink keeps its colour and gets darker. paper: the same view of the paper map. power 0..1. Returns the share of ink. */
function whiten(c, paper, dark, power) {
  const g = c.getContext("2d"), m = g.getImageData(0, 0, c.width, c.height), d = m.data, b = paper.getContext("2d").getImageData(0, 0, c.width, c.height).data, gap = Math.max(0.12, 1 - dark), hi = 1 - gap * (0.1 + 0.5 * power), lo = Math.min(hi - 0.05, 1 - gap * 0.7); let ink = 0;
  for (let i = 0; i < d.length; i += 4) {
    const r = d[i] / Math.max(1, b[i]), e = d[i + 1] / Math.max(1, b[i + 1]), u = d[i + 2] / Math.max(1, b[i + 2]), a = clamp((hi - (r * 0.3 + e * 0.59 + u * 0.11)) / (hi - lo), 0, 1); ink += a;
    d[i] = 255 - a * (255 - Math.min(255, r * 150)); d[i + 1] = 255 - a * (255 - Math.min(255, e * 150)); d[i + 2] = 255 - a * (255 - Math.min(255, u * 150));
  }
  g.putImageData(m, 0, 0); return ink / (d.length / 4);
}

/* ---------- Placing it in the frame ---------- */
/** Size after quarter turns. at = {x, y: middle of the crop in turned pixels, k: zoom, where 1 just fills the frame, turn: 0..3} */
const turned = (p, at) => (at.turn % 2 ? [p.h, p.w] : [p.w, p.h]);
const least = (p, at, ar) => { const [w, h] = turned(p, at); return Math.min(w, h * ar) / Math.max(w, h * ar); };
function crop(p, at, ar) {
  const [w, h] = turned(p, at); at.k = clamp(at.k, least(p, at, ar), ZOOM);
  const cw = Math.min(w, h * ar) / at.k, ch = cw / ar, lim = (v, n, c) => clamp(v, Math.min(c / 2, n - c / 2), Math.max(c / 2, n - c / 2));
  at.x = lim(at.x, w, cw); at.y = lim(at.y, h, ch); return { cw, ch };
}
/** Draws im (the picture at any resolution) so the crop fills x, y, w wide. */
function put(g, im, p, at, cw, x, y, w, h) { const s = w / cw; g.save(); g.translate(x + w / 2, y + h / 2); g.scale(s, s); g.translate(-at.x, -at.y); const [tw, th] = turned(p, at); g.translate(tw / 2, th / 2); g.rotate((at.turn * Math.PI) / 2); g.imageSmoothingQuality = "high"; g.drawImage(im, -p.w / 2, -p.h / 2, p.w, p.h); g.restore(); }
/** The finished pixels. Shrinks in halves so fine lines stay clean. */
async function draw(p, at, W, H, clean) {
  const { cw } = crop(p, at, W / H); let n = 1; while (cw / (W * n) >= 2 && W * H * n * n * 4 <= (clean ? 4e6 : FULL)) n *= 2;
  const make = (im) => { const c = el("canvas"); c.width = W * n; c.height = H * n; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); put(g, im, p, at, cw, 0, 0, W * n, H * n); return c; };
  let c = make(p.full); await tick();
  if (clean) { whiten(c, make(p.paper), p.dark, clean); await tick(); }
  while (n > 2) { n /= 2; c = canvasOf(c, W * n, H * n); }
  // No see-through layer, so a PNG comes out as plain colour.
  const o = el("canvas"); o.width = W; o.height = H; const g = o.getContext("2d", { alpha: false }); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, W, H); return o;
}

/* ---------- Hitting the KB range ---------- */
async function fit(c, o, progress) {
  const jpg = o.type === "jpg", most = o.max ? o.max * 1000 : Infinity, min = o.min ? Math.ceil(o.min * 1024) : 0, notes = []; let b, step = 0;
  const enc = async (q) => { progress(0.2 + 0.07 * Math.min(10, step++), "Trying sizes…"); const x = await toBytes(c, jpg ? "image/jpeg" : "image/png", q); return !o.dpi ? x : jpg ? jpgDpi(x, o.dpi) : pngDpi(x, o.dpi); };
  /** Best quality between lo (known to fit) and hi (known not to). */
  const between = async (lo, hi) => { for (let k = 0; k < 6; k++) { const q = (lo + hi) / 2, x = await enc(q); if (x.length <= most) { lo = q; b = x; } else hi = q; } return lo; };
  if (jpg) {
    let q = 0.94; b = await enc(q);
    if (b.length > most) { let ok = false; for (const lo of [0.35, 0.1, 0]) { b = await enc(lo); if (b.length <= most) { q = await between(lo, q); ok = true; break; } q = lo; } if (ok && q < 0.45) notes.push("It had to be squeezed hard to fit the largest size. Look closely to check that it is still clear."); }
    else if (b.length < min) { const was = b.length, top = await enc(1); if (top.length <= most) b = top; else await between(q, 1); if (b.length > was) notes.push("Quality was raised to bring the file closer to the smallest size."); }
  } else b = await enc();
  if (b.length < min && b.length <= most) { const had = b.length; b = (jpg ? jpgPad : pngPad)(b, Math.min(most, min + 100)); notes.push(`The picture alone came to ${size(had)}, so ${size(b.length - had)} of blank filler was added inside the file to reach the smallest size. It opens and looks the same, but it is no sharper.`); }
  return { b, notes };
}
/** Reads the finished file again and compares it with what was asked. */
async function check(b, o, blob) {
  const im = await loadImage(blob), w = im.naturalWidth, h = im.naturalHeight, n = b.length, dpi = readDpi(b), k = kindOf(b), rows = [[`${num(o.W)} × ${num(o.H)} pixels`, `${num(w)} × ${num(h)}`, w === o.W && h === o.H]];
  if (o.min) rows.push([`At least ${o.min} KB`, size(n), n >= o.min * 1024]);
  if (o.max) rows.push([`At most ${o.max} KB`, size(n), n <= o.max * 1000]);
  rows.push([`${o.type.toUpperCase()} file`, k.toUpperCase(), k === o.type]);
  if (o.dpi) rows.push([`${o.dpi} dpi`, dpi ? dpi + " dpi" : "none", dpi === o.dpi]);
  return rows;
}

/** Saves the finished pixels inside the limits and checks the saved file. */
export async function finish(c, o, name, progress) {
  const r = await fit(c, o, progress), file = out(name, r.b), rows = await check(r.b, o, file.blob), n = r.b.length;
  if (o.max && n > o.max * 1000) r.notes.push(o.type === "png" ? `A PNG keeps every pixel, so it cannot be squeezed further. Choose JPG if the form takes it, or raise the largest size to ${Math.ceil(n / 1000)} KB or more.` : `This is as small as it gets at ${o.W} × ${o.H} pixels. Raise the largest size to ${Math.ceil(n / 1000)} KB or more, or use fewer pixels if the form allows it.`);
  return { ...file, rows, notes: r.notes, met: rows.every((x) => x[2]) };
}

/* ---------- What the form asks for ---------- */
const PER = { px: 0, cm: 2.54, mm: 25.4, in: 1 };
export const ask = (d) => [
  { id: "w", label: "Width", type: "number", step: "any" }, { id: "h", label: "Height", type: "number", step: "any" },
  { id: "unit", label: "Measured in", type: "select", options: [["px", "Pixels"], ["cm", "Centimetres"], ["mm", "Millimetres"], ["in", "Inches"]] },
  { id: "dpi", label: "Dpi", type: "number", step: "1", hint: "Dots per inch. For pixels, only if the form asks." },
  { id: "min", label: "Smallest file, in KB", type: "number", step: "any", hint: "Leave empty if there is no limit." }, { id: "max", label: "Largest file, in KB", type: "number", step: "any", hint: "Leave empty if there is no limit." },
  { id: "type", label: "Save as", type: "select", options: [["jpg", "JPG"], ["png", "PNG"]] },
  ...(d.sign ? [{ id: "clean", label: "Clean the paper", type: "check", def: true, hint: "Turns the paper white and the ink darker." }, { id: "power", label: "Paper to remove", type: "range", min: 0, max: 100, step: 5, def: 35, unit: "%", hint: "Less keeps thin strokes. More clears marks and shadows.", show: (o) => o.clean }] : []),
];
/** Pixels asked for, or null while the numbers are not there yet. */
export function pixels(v) { const k = PER[v.unit]; if (!(v.w > 0 && v.h > 0) || (k && !(v.dpi > 0))) return null; const f = k ? Math.round(v.dpi) / k : 1; return [Math.round(v.w * f), Math.round(v.h * f)]; }
export function wanted(all) {
  const v = Object.fromEntries(Object.entries(all).map(([k, x]) => [k, x === "" ? null : x]));
  if (!(v.w > 0) || !(v.h > 0)) throw new UserError("Type the width and the height the form asks for.");
  if (v.dpi != null && (v.dpi < 1 || v.dpi > 5000)) throw new UserError("Dpi should be a number from 1 to 5000.");
  if (PER[v.unit] && !v.dpi) throw new UserError("Type the dpi as well. Without it, a size on paper cannot be turned into pixels. If the form gives none, 300 is a common choice for print.");
  const [W, H] = pixels(v);
  if (W < 8 || H < 8) throw new UserError(`That comes to ${W} × ${H} pixels, which is too small for a picture. Check the numbers and the unit.`);
  if (W > 8000 || H > 8000 || W * H > FULL) throw new UserError(`That comes to ${num(W)} × ${num(H)} pixels, which is more than this tool can make. Check the numbers and the unit.`);
  for (const [k, n] of [["min", "smallest"], ["max", "largest"]]) if (v[k] != null && !(v[k] > 0)) throw new UserError(`The ${n} file size should be more than 0, or empty.`);
  if (v.min > 20000) throw new UserError("The smallest file size is in KB, and this one is over 20,000. Check the number.");
  if (v.min && v.max && v.min > v.max) throw new UserError("The smallest size is more than the largest. Swap the two numbers.");
  if (v.min && v.max && v.min * 1024 > v.max * 1000) throw new UserError(`${v.min} KB and ${v.max} KB are too close together. Some sites count a KB as 1000 bytes and others as 1024, and no file can pass both ways. Lower the smallest size or raise the largest a little.`);
  return { W, H, min: v.min, max: v.max, dpi: v.dpi ? Math.round(v.dpi) : 0, type: v.type };
}

/* ---------- One picture: its numbers, its crop, its finished file ---------- */
function slot(d, changed) {
  const me = { ...d, pic: null, done: null, at: { x: 0, y: 0, k: 1, turn: 0 } }, at = me.at;
  const px = el("p.note", { role: "status" }), hint = el("p.small", { role: "status" }), cv = el("canvas"), file = el("p.small.ph-file");
  const stage = el("div.ph-stage", { tabindex: "0", role: "application", "aria-label": "Your picture behind the frame. Arrow keys move it, plus and minus zoom.", onkeydown: key }, cv);
  const zoom = el("input", { type: "range", min: "0", max: "1000", step: "1", "aria-label": "Zoom", oninput: () => { const a = least(me.pic, at, ar()); at.k = a * (ZOOM / a) ** (zoom.value / 1000); touch(); } });
  const ib = (t, n, f) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: f }, t), bt = (t, f) => el("button.btn.ghost.small", { type: "button", onclick: f }, t);
  const tools = el("div", {}, el("div.ph-zoom", {}, ib("−", "Zoom out", () => by(1 / 1.15)), zoom, ib("+", "Zoom in", () => by(1.15))),
    el("div.ph-tools", {}, ib("←", "Move picture left", () => move(-0.03, 0)), ib("↑", "Move picture up", () => move(0, -0.03)), ib("↓", "Move picture down", () => move(0, 0.03)), ib("→", "Move picture right", () => move(0.03, 0)), bt("Quarter turn", turn), bt("Fill the frame", () => { at.k = 1; touch(); }), bt("Show it all", () => { at.k = 0; touch(); })));
  const f = fields(ask(d), (v, id) => { if (id === "unit" && PER[v.unit]) extra.open = true; if (/clean|power/.test(id)) cleanView(); touch(); me.limits.sync(); });
  me.limits = limitsBar({ get: () => f.val, set: (l) => { for (const k of ["w", "h", "unit", "dpi", "min", "max", "type"]) f.set(k, l[k]); if (l.dpi || l.type === "png") extra.open = true; } });
  const place = el("section.step", { hidden: true }, el("h2", {}, "2. Place it in the frame"), stage, hint, tools);
  me.f = f; me.file = file; me.box = el("div.ph-two", { hidden: true }, place, el("section.step", {}, el("h2", {}, "3. What the form asks for"), me.limits.box, f.box, px));
  // Dpi and the kind of file are rarely needed, so they wait under More until the unit calls for dpi.
  const few = ["dpi", "type"].map((n) => [...f.box.children].find((r) => r.querySelector("label").textContent.startsWith({ dpi: "Dpi", type: "Save as" }[n]))), extra = el("details.plus", {}, el("summary", {}, "More: dpi and file type"), few); f.box.append(extra);
  const ar = () => { const p = pixels(f.val); if (p && p[0] > 0 && p[1] > 0) return clamp(p[0] / p[1], 0.05, 20); if (f.val.w > 0 && f.val.h > 0) return clamp(f.val.w / f.val.h, 0.05, 20); const [w, h] = turned(me.pic, at); return clamp(w / h, 0.05, 20); };
  me.ar = ar;

  function key(e) { const s = e.shiftKey ? 0.1 : 0.02, a = { ArrowLeft: [-s, 0], ArrowRight: [s, 0], ArrowUp: [0, -s], ArrowDown: [0, s] }[e.key]; if (e.ctrlKey || e.metaKey || e.altKey) return; if (a) move(...a); else if (/^[+=]$/.test(e.key)) by(1.1); else if (/^[-_]$/.test(e.key)) by(1 / 1.1); else return; e.preventDefault(); }
  function move(x, y) { const c = crop(me.pic, at, ar()); at.x -= x * c.cw; at.y -= y * c.ch; touch(); }
  function by(k) { at.k *= k; touch(); }
  function turn() { const [, h] = turned(me.pic, at), x = at.x; at.x = h - at.y; at.y = x; at.turn = (at.turn + 1) % 4; touch(); }
  function touch() { me.done = null; if (me.pic) crop(me.pic, at, ar()); paint(); changed(me); }
  function cleanView() { const p = me.pic; if (!p) return; p.look = p.view; me.warn = ""; if (!f.val.clean) return; if (!p.paper) learnPaper(p); const c = canvasOf(p.view); const ink = whiten(c, shrink(p.paper, c.width, c.height), p.dark, f.val.power / 100); p.look = c; me.warn = p.dark > 0.85 ? "No clear ink was found on this picture. Try a sharper photo, or switch off “Clean the paper”." : ink > 0.35 ? "This does not look like ink on light paper. Switch off “Clean the paper” if the result looks wrong." : ""; }
  function text() {
    const v = f.val, p = pixels(v); px.textContent = p ? (v.unit === "px" ? `The file will be exactly ${num(p[0])} × ${num(p[1])} pixels.` : `At ${Math.round(v.dpi)} dpi that is ${num(p[0])} × ${num(p[1])} pixels.`) : PER[v.unit] && v.w > 0 && v.h > 0 ? "Type the dpi to turn this size into pixels." : "Type the width and height, and the frame takes that shape.";
    if (!me.pic) return; const c = crop(me.pic, at, ar()), [w, h] = turned(me.pic, at), n = [];
    if (me.warn) n.push(me.warn); if (c.cw > w + 1 || c.ch > h + 1) n.push("Part of the frame is empty. It will be saved as white.");
    if (p && c.cw < p[0] * 0.97) n.push(`This part of your picture is only ${num(Math.round(c.cw))} pixels wide, so it will be stretched and may look soft.`);
    hint.textContent = n.join(" ") || "Drag the picture, or use the arrow keys or buttons.";
  }
  let raf; const paint = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame(now); };
  function now() {
    text(); const p = me.pic, w = stage.clientWidth; if (!p || !w) return;
    const h = stage.clientHeight, r = Math.min(2, devicePixelRatio || 1), a = ar(), { cw } = crop(p, at, a), pad = 22, fw = Math.min(w - pad * 2, (h - pad * 2) * a), fh = fw / a, x = (w - fw) / 2, y = (h - fh) / 2;
    if (cv.width !== Math.round(w * r) || cv.height !== Math.round(h * r)) { cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    const g = cv.getContext("2d"); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = "#fff"; g.fillRect(x, y, fw, fh); put(g, p.look, p, at, cw, x, y, fw, fh);
    g.globalAlpha = 0.62; g.fillStyle = getComputedStyle(stage).getPropertyValue("--tray"); g.beginPath(); g.rect(0, 0, w, h); g.rect(x, y, fw, fh); g.fill("evenodd"); g.globalAlpha = 1; g.lineWidth = 2; g.strokeStyle = "#fff"; g.strokeRect(x - 1, y - 1, fw + 2, fh + 2);
    const lo = least(p, at, a); zoom.value = Math.round((1000 * Math.log(at.k / lo)) / Math.log(ZOOM / lo)); zoom.setAttribute("aria-valuetext", Math.round(at.k * 100) + "%"); me.scale = cw / fw;
  }
  // One finger or the mouse moves, two fingers zoom.
  const on = new Map();
  stage.onpointerdown = (e) => { if (e.button) return; stage.setPointerCapture(e.pointerId); on.set(e.pointerId, [e.clientX, e.clientY]); };
  stage.onpointermove = (e) => { const was = on.get(e.pointerId); if (!was || !me.scale) return; const o = [...on].find(([i]) => i !== e.pointerId)?.[1], n = on.size > 1 ? 2 : 1; at.x -= ((e.clientX - was[0]) * me.scale) / n; at.y -= ((e.clientY - was[1]) * me.scale) / n; if (o) at.k *= Math.hypot(e.clientX - o[0], e.clientY - o[1]) / Math.max(10, Math.hypot(was[0] - o[0], was[1] - o[1])); on.set(e.pointerId, [e.clientX, e.clientY]); touch(); };
  stage.onpointerup = stage.onpointercancel = (e) => on.delete(e.pointerId);
  stage.addEventListener("wheel", (e) => { if (!e.ctrlKey) return; e.preventDefault(); by(Math.exp(-e.deltaY / 200)); }, { passive: false });
  new ResizeObserver(paint).observe(stage);

  me.set = (p) => { me.pic = p; at.turn = 0; at.k = 1; at.x = p.w / 2; at.y = p.h / 2; cleanView(); place.hidden = false; file.textContent = `${p.name} · ${size(p.bytes)} · ${num(p.W)} × ${num(p.H)} pixels`; touch(); };
  me.make = async (progress) => {
    const v = f.val, o = wanted(v), name = `${d.id}-${o.W}x${o.H}.${o.type}`; progress(0.1, "Drawing…"); await tick();
    return finish(await draw(me.pic, at, o.W, o.H, v.clean ? Math.max(0.01, v.power / 100) : 0), o, name, progress);
  };
  return me;
}

/* ---------- The page ---------- */
function mount(root) {
  const m = meter(), res = el("div.plate.out", { hidden: true }), sign = /^#form=.*%22sign%22%3A1/.test(location.hash), // the first one made takes the sizes in the address
    two = [{ id: "photo", name: "Photo" }, { id: "signature", name: "Signature", sign: true }], made = (sign ? two.reverse() : two).map((d) => slot(d, (s) => { if (s === cur) sync(); })), all = sign ? made.reverse() : made;
  let cur = all[sign ? 1 : 0], working = false, shown = "";
  const name = () => cur.name.toLowerCase(), seg = all.map((s) => el("button.btn.ghost", { type: "button", onclick: () => pick(s) }, s.name)), head = el("p.small.ph-file", { role: "status" });
  const go = el("button.btn", { type: "button", onclick: run }), first = el("button.lnk", { style: { minHeight: "44px" }, type: "button", hidden: true, onclick: () => handTo(document.documentElement.dataset.base + "crop-picture/", [{ name: cur.src.name, blob: cur.src }]).catch(() => m.fail(new UserError("This browser could not pass the picture on. Open Crop and straighten a picture and add it there."))) }, "Crop or level this picture first");
  const dz = dropzone({ accept: "image/*,.heic,.heif", label: "Choose a picture", raw: true, onfiles: ([f]) => add(f) });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your picture"), el("div.ph-seg", { role: "group", "aria-label": "What are you fitting?" }, seg), dz.box, head, first), ...all.map((s) => s.box), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  function sync() {
    all.forEach((s, i) => { s.box.hidden = s !== cur; seg[i].setAttribute("aria-pressed", s === cur); seg[i].disabled = working; });
    head.textContent = cur.pic ? cur.file.textContent : `Add your ${name()}. You can do the ${cur.sign ? "photo" : "signature"} afterwards.`;
    first.hidden = !cur.pic; go.disabled = working || !cur.pic; go.textContent = `Make the ${name()}`; busy(!!cur.pic); if (!working && !m.box.hidden) m.done(); finished();
  }
  function pick(s) { if (s !== cur) { cur = s; sync(); } }
  async function add(f) {
    if (working) return; const s = cur; working = true; sync(); m.set(0.3, "Opening the picture…"); await new Promise((r) => setTimeout(r, 40)); let bad;
    try { const p = await open(f); m.set(0.8); await tick(); s.src = f.file; s.set(p); } catch (e) { bad = e; }
    working = false; sync(); if (bad) m.fail(bad);
  }
  async function run() {
    if (working || !cur.pic) return; const s = cur, had = document.activeElement === go; let bad, made; working = true; s.box.inert = true; dz.box.inert = true; sync(); m.set(0.05, "Working…");
    try { made = await s.make(m.set); } catch (e) { bad = e; }
    working = false; s.box.inert = false; dz.box.inert = false; s.done = made || null; sync(); if (had) go.focus({ preventScroll: true }); if (bad) return m.fail(bad);
    res.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  /** Finished pictures stay here while you do the other one. Changing a picture takes its old file away. */
  function finished() {
    const d = all.filter((s) => s.done), k = d.map((s) => s.done.key ||= Math.random()).join() + cur.id; if (k === shown) return; shown = k; res.hidden = !d.length; if (!d.length) { unwatched(res); return res.replaceChildren(); }
    const outs = d.map((s) => s.done), take = el("button", { type: "button", hidden: true, onclick: () => outs.filter((r) => !took.has(r.blob)).forEach((r) => download(r.blob, r.name)) }); // for “Download and go”
    const bad = d.flatMap((s) => s.done.rows).filter((r) => !r[2]).length; headOf(res, d.map((s) => s.done), { warn: bad ? "Not everything fits" : "" });
    res.replaceChildren(el("div.verdict" + (bad ? ".ph-no" : ""), { role: "status" }, el("b", {}, res.says()), el("span", {}, bad ? `${bad} of your numbers ${bad > 1 ? "are" : "is"} not met` : "It matches every number you typed")),
      ...d.map((s) => card(s)), el("p.small", {}, "Checked by opening the finished file again. KB is counted as 1000 bytes for the largest size and 1024 for the smallest, so the file passes whichever way a site counts. A form may have other rules, such as the background or the size of the face. Those are not checked here."), take); watched({ box: res, outs, o: {}, dl: take });
  }
  function card(s) {
    const r = s.done, back = r.met && s === all[sign ? 1 : 0] && wayBack([r]), other = all.find((x) => x !== s), url = URL.createObjectURL(r.blob), file = new File([r.blob], r.name, { type: r.blob.type });
    return el("section.ph-card", {}, el("div.ph-pic", {}, el("img", { src: url, alt: "Finished " + s.id })), el("div", {}, el("h3", {}, r.name), el("p.ph-size", {}, `${r.rows[0][1]} pixels, ${size(r.blob.size)} (${num(r.blob.size)} bytes)`),
      el("ul.ph-rules", {}, r.rows.map(([a, b, ok]) => el("li" + (ok ? ".good" : ".bad"), {}, el("b", {}, ok ? "Met" : "Not met"), el("span", {}, a), !ok && el("i", {}, "It is " + b)))), r.notes.map((n) => el("p.note", {}, n)),
      s === cur && s.limits.offer(), el("p.acts", {}, back && back.btn, el("button.btn" + (back ? ".ghost" : s === cur && r.met ? ".main" : ""), { type: "button", onclick: (e) => { const b = e.currentTarget; download(r.blob, r.name); import("./unsaved.js").then(() => took.say(b)).catch(() => {}); } }, r.met ? "Download " + s.id : "Download anyway"), toDesk([r]), navigator.canShare?.({ files: [file] }) && el("button.btn.ghost", { type: "button", onclick: () => navigator.share({ files: [file] }).then(() => wasSaved([r], "Shared"), () => {}) }, "Share"),
        s === cur && !back && !other.done && el("button.btn.ghost", { type: "button", onclick: () => { pick(other); root.scrollIntoView({ block: "start" }); (other.pic ? go : dz.box.querySelector("button")).focus({ preventScroll: true }); } }, `Now do the ${other.id}`)), r.met && !back && nextLine([r], s.sign ? "photo-fitter signature" : "photo-fitter")));
  }
  sync(); return { take: dz.take };
}
export default { "photo-fitter": { mount } };
