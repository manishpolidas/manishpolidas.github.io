// Which pages of a PDF have colour, a little of it, or none. One measure for the tools about printing: "Split colour and black pages" and "Ready for the print shop".
// It measures against the paper: on a scan the tint of the paper is not colour. The stricter colourful() in ops-optimise.js answers another question, whether anything is left that is not grey.
import { L, el, openJs, toBlob, drawn } from "./core.js";
import { until } from "./stop.js";

export const KINDS = { colour: "Colour", little: "Little colour", black: "Black" };
/** Less than this share of the page: "Little colour". A link, a stamp or a small logo is below it, a passport photo above. */
export const LITTLE = 0.015;
const AREA = 5e5, spread = (r, g, b) => Math.max(r, g, b) - Math.min(r, g, b);

/** The page as it goes to a printer: notes that are only seen on the screen stay out. */
async function printed(pg, canvas) {
  const v = pg.getViewport({ scale: 1 }), vp = pg.getViewport({ scale: Math.min(4, Math.sqrt(AREA / Math.max(1, v.width * v.height))) }), c = canvas || el("canvas");
  c.width = Math.max(1, Math.round(vp.width)); c.height = Math.max(1, Math.round(vp.height));
  const t = pg.render({ canvas: c, canvasContext: c.getContext("2d", { willReadFrequently: true }), viewport: vp, background: "#fff", annotationMode: 1, intent: "print" }); await until(t.promise, () => t.cancel()); return c;
}
/** The colour most of the light part of a page has: {rgb, share}. */
function paperOf(d) {
  const n = new Uint32Array(32768); let top = 0, rgb = [0, 0, 0], k = 0;
  for (let i = 0; i < d.length; i += 4) if (d[i] + d[i + 1] + d[i + 2] > 420) n[((d[i] >> 3) << 10) | ((d[i + 1] >> 3) << 5) | (d[i + 2] >> 3)]++;
  for (let i = 1; i < n.length; i++) if (n[i] > n[top]) top = i; const c = [(top >> 10) * 8 + 4, ((top >> 5) & 31) * 8 + 4, (top & 31) * 8 + 4];
  for (let i = 0; i < d.length; i += 4) if (Math.abs(d[i] - c[0]) < 22 && Math.abs(d[i + 1] - c[1]) < 22 && Math.abs(d[i + 2] - c[2]) < 22) { rgb[0] += d[i]; rgb[1] += d[i + 1]; rgb[2] += d[i + 2]; k++; }
  return { rgb: k ? rgb.map((x) => x / k) : [255, 255, 255], share: k / (d.length / 4) };
}
/** Share of the page with colour, measured against white. */
function plain(d) { let n = 0; for (let i = 0; i < d.length; i += 4) if (spread(d[i], d[i + 1], d[i + 2]) > 18) n++; return n < 6 ? 0 : n / (d.length / 4); }
/** The same for a scan, measured against its paper. Light falls unevenly on paper, so each square of the page has a paper colour of its own. Single specks do not count. */
function onPaper(d, w, h, { rgb, share }) {
  if (share < 0.2 || spread(...rgb) > 75) rgb = [255, 255, 255];
  const S = 40, X = Math.ceil(w / S), Y = Math.ceil(h / S), sum = new Float64Array(X * Y * 4), on = new Uint8Array(w * h); let n = 0;
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i += 4) if (Math.abs(d[i] - rgb[0]) < 48 && Math.abs(d[i + 1] - rgb[1]) < 48 && Math.abs(d[i + 2] - rgb[2]) < 48) { const t = (((y / S) | 0) * X + ((x / S) | 0)) * 4; sum[t] += d[i]; sum[t + 1] += d[i + 1]; sum[t + 2] += d[i + 2]; sum[t + 3]++; }
  for (let t = 0; t < sum.length; t += 4) for (let c = 0, ok = sum[t + 3] > S * S * 0.15; c < 3; c++) sum[t + c] = 255 / (ok ? sum[t + c] / sum[t + 3] : rgb[c]);
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i += 4) { const t = (((y / S) | 0) * X + ((x / S) | 0)) * 4; if (spread(Math.min(255, d[i] * sum[t]), Math.min(255, d[i + 1] * sum[t + 1]), Math.min(255, d[i + 2] * sum[t + 2])) > 42) on[y * w + x] = 1; }
  for (let y = 1; y < h - 1; y++) for (let x = 1, i = y * w + 1; x < w - 1; x++, i++) if (on[i] && on[i - w - 1] + on[i - w] + on[i - w + 1] + on[i - 1] + on[i + 1] + on[i + w - 1] + on[i + w] + on[i + w + 1] > 1) n++;
  return n < 60 ? 0 : n / (w * h);
}
/** One page of pdf.js -> {kind: "colour" | "little" | "black", share, scan}. canvas: used again for each page, it holds the picture afterwards. scan is only looked up where it can matter. */
export async function colourOf(pg, canvas) {
  const c = await printed(pg, canvas), d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let share = plain(d), scan = false;
  if (share) { const v = pg.getViewport({ scale: 1 }), { pics } = await drawn(pg); scan = pics.reduce((a, p) => a + (p.x2 - p.x) * (p.y2 - p.y), 0) > v.width * v.height * 0.6; if (scan) share = onPaper(d, c.width, c.height, paperOf(d)); }
  return { kind: !share ? "black" : share < LITTLE ? "little" : "colour", share, scan };
}
/** Every page of a PDF, as a list of what colourOf gives. each(i, n, page) is called after each one. thumb: also a small picture of it, as a Blob. A page that cannot be drawn is {kind: "colour", failed: true}, so that it is never printed black unseen. */
export async function colourPages(bytes, each, { thumb = 0 } = {}) {
  await L.js(); const j = await openJs(bytes), n = j.numPages, res = [], c = el("canvas"), s = el("canvas");
  try {
    for (let i = 0; i < n; i++) {
      let r; try {
        const pg = await j.getPage(i + 1); r = await colourOf(pg, c); pg.cleanup();
        if (thumb) { const k = Math.min(1, thumb / Math.max(c.width, c.height)); s.width = Math.max(1, Math.round(c.width * k)); s.height = Math.max(1, Math.round(c.height * k)); const g = s.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, s.width, s.height); r.pic = await toBlob(s, "image/jpeg", 0.8); r.w = s.width; r.h = s.height; }
      } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); r = { kind: "colour", share: 1, scan: false, failed: true }; }
      res.push(r); await each?.(i, n, r);
    }
  } finally { c.width = s.width = 0; j.loadingTask.destroy(); }
  return res;
}
