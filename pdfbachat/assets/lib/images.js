// Pictures: make smaller, change format. Drawing them again also drops EXIF (place, camera, date).
import { out, stem, size, loadImage, canvasOf, toBlob, UserError } from "./core.js";
import { compressPage } from "./limits.js";
import { runner } from "./ui.js";

const EXT = { "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" }, MIME = { jpg: "image/jpeg", png: "image/png", webp: "image/webp" };
const kind = (b, t) => (b[0] === 0xff && b[1] === 0xd8 ? "image/jpeg" : b[0] === 0x89 && b[1] === 0x50 ? "image/png" : b[0] === 0x52 && b[8] === 0x57 ? "image/webp" : t || "");
/** A GIF, or a WebP or PNG that moves. */
export const FIRST = "Only the first frame of an animation is kept.", text = (b, i, n) => String.fromCharCode(...b.subarray(i, i + n));
export function moves(b, t) { if (t === "image/webp") return text(b, 12, 4) === "VP8X" && (b[20] & 2) > 0; if (t === "image/png") { for (let i = 8, k; i + 8 < b.length && (k = text(b, i + 4, 4)) !== "IDAT"; i += new DataView(b.buffer, b.byteOffset + i, 4).getUint32(0) + 12) if (k === "acTL") return true; return false; } return /gif/i.test(t); }
async function open(f) {
  const t = kind(f.bytes, f.type); let im;
  try { im = await loadImage(new Blob([f.bytes], { type: t })); URL.revokeObjectURL(im.src); } catch { throw new UserError(/hei[cf]/i.test(t + f.name) ? `This browser cannot read “${f.name}”. HEIC photos open in Safari. iPhones can save photos as JPG instead: look under Settings, Camera, Formats.` : /tiff?$/i.test(t + f.name) ? `This browser cannot read “${f.name}”, a TIFF picture. Image to PDF on this site can read it, and PDF to JPG makes a picture from that PDF.` : `This browser cannot read “${f.name}”.`); }
  const w = im.naturalWidth || 1000, h = im.naturalHeight || Math.round(1000 * (im.height / im.width || 1)); return { im, w, h, t };
}
/** Shrinks in halves, so fine lines stay clean. */
function fit(im, w, h, W, H, bg) { let s = im, a = w, b = h; while (a / 2 > W && b / 2 > H) { a = Math.round(a / 2); b = Math.round(b / 2); const n = canvasOf(s, a, b); if (s !== im) s.width = 0; s = n; } const c = canvasOf(s, W, H, bg); if (s !== im) s.width = 0; return c; }
const seeThrough = (im, w, h) => { const k = Math.min(1, 400 / Math.max(w, h)), c = canvasOf(im, w * k, h * k), d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < d.length; i += 4) if (d[i] < 250) return true; return false; };
async function encode(c, type, q) { const b = await toBlob(c, type, q); if (b.type !== type) throw new UserError(`This browser cannot write ${EXT[type].toUpperCase()} files. Choose JPG.`); return b; }
/** A WebP holds at most 16,383 pixels a side. Chrome cuts off the rest without a word. */
const WEBP = 16383, TALL = "A WebP picture can be at most 16,383 pixels long, so this one was made smaller. Choose JPG or PNG to keep the size.", most = (type, max) => (type === MIME.webp ? Math.min(max || WEBP, WEBP) : max), shrunk = (type, w, h, max) => type === MIME.webp && Math.max(w, h) > WEBP && !(max && max <= WEBP);
const HOLD = "This device cannot hold the full size, so the picture was made smaller.", noWebp = async () => (await toBlob(canvasOf(new Image(), 1, 1), MIME.webp)).type !== MIME.webp; // Safari cannot write it
const limit = (w, h, max) => (max && Math.max(w, h) > max ? [Math.max(1, Math.round((w * max) / Math.max(w, h))), Math.max(1, Math.round((h * max) / Math.max(w, h)))] : [w, h]);

const compress = { accept: "image/*", each: true, saves: true, action: "Compress",
  opts: [
    { id: "mode", label: "Aim for", type: "select", options: [["quality", "A quality level"], ["target", "A file size"]] },
    { id: "q", label: "Quality", type: "range", min: 20, max: 95, step: 5, def: 75, unit: "%", show: (o) => o.mode === "quality" },
    { id: "kb", label: "Largest size", type: "number", def: 200, min: 5, max: 50000, hint: "In KB, for each picture. The picture is made smaller if lower quality is not enough.", show: (o) => o.mode === "target" },
    { id: "max", label: "Longest side", type: "number", min: 16, max: 16000, placeholder: "Keep", hint: "In pixels. Smaller pictures are left alone." },
    { id: "format", label: "Format", type: "select", options: [["auto", "Best fit"], ["jpg", "JPG"], ["webp", "WebP"]], hint: "Best fit is JPG, or WebP for see-through pictures." },
    { id: "bg", label: "Colour behind see-through parts", type: "color", def: "#ffffff", show: (o) => o.format === "jpg" },
  ],
  async run({ file, opts, progress }) {
    const { im, w, h, t } = await open(file), clear = opts.format === "auto" && t !== "image/jpeg" && seeThrough(im, w, h), png = clear && (await noWebp()), type = MIME[opts.format === "auto" ? (png ? "png" : clear ? "webp" : "jpg") : opts.format];
    let [W, H] = limit(w, h, most(type, opts.max)), blob, note = shrunk(type, w, h, opts.max) ? TALL : png ? "This browser cannot write WebP, so it is a PNG." : ""; const bg = type === "image/jpeg" ? opts.bg || "#ffffff" : null; let c = fit(im, w, h, W, H, bg); if (c.width < W) { [W, H] = [c.width, c.height]; note = HOLD; }
    if (opts.mode === "quality") { progress(0.5, "Compressing…"); blob = await encode(c, type, (opts.q || 75) / 100); }
    else {
      const most = (opts.kb || 200) * (opts.unit || 1024), full = Math.min(most, Math.max(2048, file.size)); let goal = full;
      for (let r = 0; r < 14; r++) {
        progress((r + 1) / 15, `Trying ${W} × ${H}`); let lo = 0.35, hi = 0.95, ok = null, b = await encode(c, type, lo);
        if (b.size <= goal) { ok = b; const top = await encode(c, type, hi); if (top.size <= goal) ok = top; else for (let k = 0; k < 6; k++) { const q = (lo + hi) / 2; b = await encode(c, type, q); if (b.size <= goal) { lo = q; ok = b; } else hi = q; } }
        blob = ok || b; if (ok || Math.max(W, H) < 40) break; if (!r && goal < most) { goal = most; continue; } const s = Math.min(0.9, Math.max(0.4, Math.sqrt(goal / b.size) * 0.98)); W = Math.max(1, Math.round(W * s)); H = Math.max(1, Math.round(H * s)); c.width = 0; c = fit(im, w, h, W, H, bg);
      }
      if (blob.size > most) note = `${opts.kb} KB could not be reached. This is the smallest usable version.`;
    }
    c.width = 0; im.src = ""; if (moves(file.bytes, t)) note = [note, FIRST].filter(Boolean).join(" ");
    if (blob.size >= file.size && W === w && H === h && !note) note = "This picture was already well compressed, so the new file is not smaller. Lower the quality or the longest side.";
    return { outs: [out(`${stem(file.name)}-small.${EXT[type]}`, blob, { note: `${W} × ${H}, was ${size(file.size)}${W !== w ? ` and ${w} × ${h}` : ""}` })], note };
  } };
const convert = { accept: "image/*", each: true, action: "Convert",
  opts: [
    { id: "to", label: "Convert to", type: "select", options: [["jpg", "JPG"], ["png", "PNG"], ["webp", "WebP"]] },
    { id: "q", label: "Quality", type: "range", min: 30, max: 100, step: 5, def: 90, unit: "%", show: (o) => o.to !== "png" },
    { id: "bg", label: "Colour behind see-through parts", type: "color", def: "#ffffff", hint: "JPG has no transparency.", show: (o) => o.to === "jpg" },
    { id: "max", label: "Longest side", type: "number", min: 16, max: 16000, placeholder: "Keep", hint: "In pixels." },
  ],
  async run({ file, opts, progress }) {
    progress(0.4, "Converting…"); const { im, w, h, t } = await open(file), type = MIME[opts.to], [W, H] = limit(w, h, most(type, opts.max)), c = fit(im, w, h, W, H, opts.to === "jpg" ? opts.bg || "#ffffff" : null), b = await encode(c, type, (opts.q || 90) / 100), a = c.width, z = c.height; c.width = 0; im.src = "";
    return { outs: [out(`${stem(file.name)}.${opts.to}`, b, { note: `${a} × ${z}` })], note: [a < W && HOLD, shrunk(type, w, h, opts.max) && TALL, moves(file.bytes, t) && FIRST].filter(Boolean).join(" ") };
  } };
/** A page such as "compress image to 50 KB" or "PNG to JPG" opens with its size or format chosen. runner() in ui.js neither reads nor keeps the last choices on such a page. */
function forPage(def) {
  const p = document.querySelector("#tool")?.dataset.preset || "", m = /^(\d+)\s*kb$/i.exec(p), set = m ? { mode: "target", kb: +m[1], format: "jpg" } : MIME[p] ? { to: p } : {};
  return { ...def, opts: def.opts.map((o) => (o.id in set ? { ...o, def: set[o.id] } : o)) };
}
export default { "compress-image": { ...compress, mount: (root, tool) => compressPage(root, tool, forPage(compress)) }, "convert-image": { ...convert, mount: (root, tool) => runner(root, forPage(convert), tool) } };
