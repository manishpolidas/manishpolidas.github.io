// Words from a picture: evens out the light, straightens the lines, reads the chosen languages with the shared OCR engine, then marks the words it is not sure of.
// Every word keeps its place in the text and its corners on the picture, so a doubtful word can be shown in both.
import { el, out, loadImage, canvasOf, tick, stem, plural, UserError, ocr, size, apart, wordsOf, langOptions, langStart, langFiles, langOrder, keepLang, glue, isRtl, undirected } from "./core.js";
import { dropzone, fields, meter, busy, saveAs, toast, dialog, nextLine } from "./ui.js";
import { STRANGE, judge, poor, question, unread } from "./script.js";
import { ready as whiten, readWhole } from "./readable.js";

const KEEP = 3200, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches;
export const letters = (s) => (s.match(/[\p{L}\p{N}]/gu) || []).length;

/* ---------- Getting the picture ready to read ---------- */
const canvas = (w, h) => { const c = el("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; };
/** Draws src turned by deg (clockwise) and scaled by k on white. m takes a point on src to a point on the new canvas. */
export function placed(src, deg, k) {
  const a = (deg * Math.PI) / 180, s = Math.abs(Math.sin(a)), t = Math.abs(Math.cos(a)), w = src.width * k, h = src.height * k, c = canvas(w * t + h * s, w * s + h * t), g = c.getContext("2d", { willReadFrequently: true });
  const m = new DOMMatrix().translate(c.width / 2, c.height / 2).rotate(deg).scale(k).translate(-src.width / 2, -src.height / 2);
  g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = "high"; g.setTransform(m); g.drawImage(src, 0, 0); g.resetTransform(); return { c, m };
}
/** Grey, with the paper made even and white and the ink dark. Works in place. Light words on a dark ground are flipped. */
export function clean(c) {
  const w = c.width, h = c.height, g = c.getContext("2d"), im = g.getImageData(0, 0, w, h), d = im.data, n = w * h, v = new Uint8Array(n);
  for (let i = 0; i < n; i++) v[i] = d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11;
  const s = Math.max(16, Math.round(Math.max(w, h) / 24)), nx = Math.ceil(w / s), ny = Math.ceil(h / s), hist = [];
  for (let y = 0; y < ny; y++) for (let x = 0; x < nx; x++) { const q = new Uint32Array(256); for (let j = y * s; j < Math.min(h, y * s + s); j++) for (let i = x * s; i < Math.min(w, x * s + s); i++) q[v[j * w + i]]++; hist.push(q); }
  const at = (q, part) => { let all = 0, a = 0, i = 0; for (const x of q) all += x; while (i < 255 && (a += q[i]) < all * part) i++; return i; };
  // Each part with something written in it votes: is the ground lighter or darker than the marks on it?
  let vote = 0; for (const q of hist) { const lo = at(q, 0.03), hi = at(q, 0.97), mid = at(q, 0.5); if (hi - lo > 30) vote += Math.sign(hi - mid - (mid - lo)) * (hi - lo); }
  const flip = vote > 0; if (flip) for (let i = 0; i < n; i++) v[i] = 255 - v[i];
  // The ground, on a small copy: the brightest nearby, then the darkest of those. That fills in the letters and still follows the edge of a shadow.
  const q = 4, sw = Math.ceil(w / q), sh = Math.ceil(h / q), reach = Math.max(3, Math.round(Math.max(sw, sh) / 60)); let near = new Float32Array(sw * sh), count = new Uint16Array(sw * sh);
  for (let y = 0; y < h; y++) for (let x = 0, o = ((y / q) | 0) * sw; x < w; x++) { near[o + ((x / q) | 0)] += v[y * w + x]; count[o + ((x / q) | 0)]++; } near = near.map((x, i) => x / count[i]);
  const pass = (src, best, dx, dy) => { const o = new Float32Array(src.length); for (let y = 0; y < sh; y++) for (let x = 0; x < sw; x++) { let b = src[y * sw + x]; for (let i = -reach; i <= reach; i++) b = best(b, src[clamp(y + i * dy, 0, sh - 1) * sw + clamp(x + i * dx, 0, sw - 1)]); o[y * sw + x] = b; } return o; };
  for (const best of [Math.max, Math.min]) for (const [dx, dy] of [[1, 0], [0, 1]]) near = pass(near, best, dx, dy);
  const small = canvas(sw, sh), sg = small.getContext("2d"), sm = sg.createImageData(sw, sh); near.forEach((p, i) => sm.data.set([p, p, p, 255], i * 4)); sg.putImageData(sm, 0, 0);
  const ground = canvasOf(small, sw * q, sh * q).getContext("2d").getImageData(0, 0, w, h).data, r = new Float32Array(n), all = new Uint32Array(256);
  for (let i = 0; i < n; i++) all[Math.round((r[i] = Math.min(1, v[i] / Math.max(1, ground[i * 4]))) * 255)]++;
  // How dark the ink is: as the darkest hundredth of the page. A few lines on a whole page are less than that, and then the grain of the paper would be taken for ink and made black. There the ink is measured by itself.
  const half = at(all, 0.5), low = at(all, 0.0003), grain = half - at(all, 0.16); let deep = at(all, 0.01);
  if (half - deep < (half - low) * 0.2) { let ink = 0; for (let i = 0; i <= (half + low) / 2; i++) ink += all[i]; deep = at(all, (ink / n) * 0.85); }
  if (half - deep < grain * 3.5) deep = half - grain * 8; // nothing but grain: an empty page stays empty
  const dark = clamp(deep / 255, 0, 0.92), span = Math.max(0.05, 0.97 - dark);
  for (let i = 0; i < n; i++) d[i * 4] = d[i * 4 + 1] = d[i * 4 + 2] = 255 * clamp((r[i] - dark) / span, 0, 1);
  g.putImageData(im, 0, 0); return c;
}
/** How far the lines lean, in degrees. Adds the ink up along slanted rows: rows are sharpest at the true angle. */
export function lean(c) {
  const k = Math.min(1, 900 / Math.max(c.width, c.height)), t = canvasOf(c, c.width * k, c.height * k), w = t.width, h = t.height, d = t.getContext("2d").getImageData(0, 0, w, h).data, xs = [], ys = [];
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (d[(y * w + x) * 4] < 140) { xs.push(x); ys.push(y); }
  if (xs.length < 200 || xs.length > w * h * 0.4) return 0;
  const sharp = (deg) => { const a = (deg * Math.PI) / 180, s = Math.sin(a), q = Math.cos(a), row = new Float32Array(w + h * 2 + 4); for (let i = 0; i < xs.length; i++) row[Math.round(ys[i] * q - xs[i] * s) + w]++; let z = 0; for (let i = 1; i < row.length; i++) z += (row[i] - row[i - 1]) ** 2; return z; };
  const flat = sharp(0); let best = 0, top = flat; const go = (a, b, by) => { for (let x = a; x <= b; x += by) { const z = sharp(x); if (z > top) { top = z; best = x; } } };
  go(-24, 24, 1); go(best - 0.75, best + 0.75, 0.25); return Math.abs(best) >= 0.5 && top > flat * 1.08 ? best : 0;
}

/* ---------- Reading ---------- */
const DEV = /\p{Script=Devanagari}/u, meet = (a, b) => { const w = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), h = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0); return w > 0 && h > 0 ? (w * h) / Math.min((a.x1 - a.x0) * (a.y1 - a.y0), (b.x1 - b.x0) * (b.y1 - b.y0)) : 0; };
const rawLines = (blocks) => (blocks || []).flatMap((b, i) => b.paragraphs.flatMap((p) => p.lines.map((l) => (apart(l.words.map((w) => w.bbox), l.words.map((w) => w.text)), { b: i, y0: l.bbox.y0, y1: l.bbox.y1, base: (l.baseline.y0 + l.baseline.y1) / 2, ws: wordsOf(l).filter((w) => w.text.trim() && w.bbox.x1 > w.bbox.x0).map((w) => ({ s: undirected(w.text).trim(), conf: w.confidence, ...w.bbox })).filter((w) => w.s) }))));
/** The Hindi reader loses the figure 1, and the English one takes ११ for 99. So figures are read by both and each keeps its own kind. */
function figures(lines, more, hindi) {
  const theirs = more.flatMap((l) => l.ws), ours = () => lines.flatMap((l) => l.ws);
  if (!hindi) { for (const w of ours()) if (/^\d+$/.test(w.s)) { const x = theirs.find((t) => /^[०-९]+$/.test(t.s) && t.conf > 80 && meet(t, w) > 0.6); if (x) { w.s = x.s; w.conf = x.conf; } } return; }
  for (const t of theirs) {
    if (!/\d/.test(t.s) || t.conf < 50) continue; const on = ours().filter((w) => meet(t, w) > 0.4); if (on.some((w) => w.conf >= 60 && !/^\d/.test(w.s))) continue;
    const l = lines.find((x) => (on.length ? x.ws.includes(on[0]) : t.y0 < x.base && t.y1 > x.y0 + (x.y1 - x.y0) * 0.4)); if (!l) continue;
    l.ws = l.ws.filter((w) => !on.includes(w)).concat({ ...t }).sort((a, b) => a.x0 - b.x0);
  }
}
/** The share of the ink that lies inside words. */
function covered(c, lines) {
  const w = c.width, h = c.height, d = c.getContext("2d").getImageData(0, 0, w, h).data, on = new Uint8Array(w * h); let all = 0, got = 0;
  for (const l of lines) for (const x of l.ws) for (let j = Math.max(0, x.y0 - 3); j < Math.min(h, x.y1 + 3); j++) on.fill(1, j * w + Math.max(0, x.x0 - 3), j * w + Math.min(w, x.x1 + 3));
  for (let i = 0; i < w * h; i += 3) if (d[i * 4] < 120) { all++; got += on[i]; } return all ? got / all : 1;
}
/** Takes out what is not writing. m: src point -> read point. Each word gets its corners on src. */
function tidy(lines, m) {
  const back = m.inverse(), keep = []; let left = 0;
  for (const l of lines) {
    // Edges, stains and patterns come out as stray signs or as whole lines of guesses.
    const n = l.ws.reduce((a, w) => a + letters(w.s), 0), sure = l.ws.reduce((a, w) => a + w.conf * letters(w.s), 0) / Math.max(1, n);
    let good = sure < 30 ? [] : l.ws.filter((w) => w.conf >= (letters(w.s) ? 5 : 50)); left += l.ws.filter((w) => !good.includes(w) && letters(w.s) > 1).length;
    // A full stop in Hindi is often read as an upright bar.
    good.forEach((w, i) => { const p = good[i - 1]; if (/^[|।]$/.test(w.s) && p && DEV.test(p.s.at(-1)) && p.s.at(-1) !== "।") { p.s += "।"; p.x1 = w.x1; w.s = ""; } else if (/.\|$/.test(w.s) && DEV.test(w.s.at(-2))) w.s = w.s.slice(0, -1) + "।"; });
    good = good.filter((w) => w.s); if (good.length) keep.push({ ...l, ws: good.map((w) => ({ ...w, box: [[w.x0, w.y0], [w.x1, w.y0], [w.x1, w.y1], [w.x0, w.y1]].map(([x, y]) => { const q = back.transformPoint({ x, y }); return [q.x, q.y]; }) })) });
  }
  return { lines: keep, left };
}
/** Lines stay as they are in the picture. A wider gap than usual, or a new column, gives an empty line, and a wide space inside a line a tab. */
function textOf(lines) {
  const gaps = lines.slice(1).map((l, i) => l.base - lines[i].base).filter((g) => g > 0).sort((a, b) => a - b), usual = gaps[gaps.length >> 1] || 0, high = lines.map((l) => l.y1 - l.y0).sort((a, b) => a - b)[lines.length >> 1]; let text = ""; const words = [];
  lines.forEach((l, i) => {
    if (i) { const g = l.base - lines[i - 1].base; text += g < 0 || g > Math.max(usual * 1.45, high * 1.3) ? "\n\n" : "\n"; }
    const back = isRtl(l.ws.map((w) => w.s).join(" "));
    l.ws.forEach((w, j) => { const p = l.ws[j - 1]; if (j) text += (back ? p.x0 - w.x1 : w.x0 - p.x1) > high * 2.2 ? "\t" : /^[।॥,.;:!?)\]]$/.test(w.s) ? "" : glue(p.s, w.s); words.push({ s: w.s, conf: w.conf, box: w.box, from: text.length, to: text.length + w.s.length }); text += w.s; });
  });
  return { text, words };
}
/** Reads src (a canvas). lang: both (English and Hindi), or codes of the reader such as "hin" or "spa+eng". worker: from ocr(). ask: gives odd, what judge() in script.js has against the language. say(text) names each look. Tries the plain picture, or another way up, when the first look is poor. */
const codes = (lang) => (lang === "both" ? "eng+hin" : langOrder(lang));
export async function readPicture(src, { worker, lang = "both", turn = 0, free = true, ask = false, say = () => {} }) {
  const long = Math.max(src.width, src.height), k = clamp(KEEP / long, Math.min(1, KEEP / long), 3), main = codes(lang); let now = worker.pbLangs;
  const use = async (l, mode) => { if (now !== l) { await langFiles(l); await worker.reinitialize(l); worker.langs = worker.pbLangs = now = l; } await worker.setParameters({ tessedit_pageseg_mode: mode, user_defined_dpi: "200" }); };
  const read = async (c, l, mode = "3") => { await use(l, mode); return rawLines((await worker.recognize(c, {}, { blocks: true, text: false })).data.blocks); };
  const all = async (c) => { await use(main, "3"); const r = await readWhole(c, worker); return Object.assign(rawLines(r.data.blocks), { first: rawLines(r.first.blocks).flatMap((l) => l.ws) }); };
  const scored = (raw, o) => {
    const ws = raw.flatMap((l) => l.ws), first = raw.first || ws, all = first.reduce((x, w) => x + letters(w.s), 0), n = ws.reduce((x, w) => x + letters(w.s), 0), long = ws.filter((w) => letters(w.s) > 2);
    // The engine can read lines that run up the page. The picture is still on its side then, so such a look counts for half.
    const part = long.length && long.filter((w) => w.y1 - w.y0 > w.x1 - w.x0).length > long.length / 2 ? 0.5 : 1;
    return { ...o, raw, first, n, sure: all ? (part * first.reduce((x, w) => x + w.conf * letters(w.s), 0)) / all : 0, mark: part * ws.reduce((x, w) => x + (w.conf > 55 ? (w.conf / 100) ** 2 * letters(w.s) : 0), 0) };
  };
  const look = async (tn, plain, name) => {
    say(name); await tick(); const a = placed(src, tn * 90, k), ready = whiten(plain ? canvasOf(a.c) : a.c); await tick(); const tilt = lean(ready); let c = plain ? a.c : ready, m = a.m;
    if (tilt) { const r = placed(c, -tilt, 1); c = r.c; m = r.m.multiply(m); }
    const one = scored(plain ? await read(c, main) : await all(c), { c, m, turn: tn, tilt, plain }); if (plain || covered(c, one.raw) > 0.85) return one;
    // Lists and tables are sometimes skipped by the reader's own layout. Then all of it is read as one block.
    const two = scored(await read(c, main, "6"), { c, m, turn: tn, tilt, plain, block: true }); return two.mark > one.mark * 1.03 ? two : one;
  };
  let best = await look(turn, false, "Reading"); const more = async (...a) => { const r = await look(...a); if (r.mark > best.mark * 1.1) best = r; };
  // Writing of another kind is told by its letters. Then more looks in the same language would only take time.
  let odd = ask && poor(best.first) ? await judge(best.c, worker, { early: true }) : null; const quick = !!odd; if (odd) free = false;
  if (!quick && (best.sure < 80 || best.n < 8)) await more(turn, true, "Taking a second look");
  if (free && (best.sure < 70 || best.n < 8)) for (const t of [1, 3, 2]) { await more((turn + t) % 4, false, "Trying it another way up"); if (best.turn !== turn && best.sure > 82) break; }
  const ws = best.raw.flatMap((l) => l.ws), hindi = ws.some((w) => DEV.test(w.s) && w.conf > 60);
  if (ask && !quick && poor(best.first)) { await use(main, "3"); odd = await judge(best.c, worker, { words: best.first }); }
  if (hindi && (lang === "hin" || (lang === "both" && ws.some((w) => /^\d+$/.test(w.s))))) { say("Checking the numbers"); figures(best.raw, await read(best.c, lang === "hin" ? "eng" : "hin"), lang === "hin"); }
  const t = tidy(best.raw, best.m); return { turn: best.turn, tilt: best.tilt, plain: best.plain, sure: best.sure, odd, left: t.left, ...textOf(t.lines) };
}

/* ---------- The engine: one at a time, shared by every reading ---------- */
let engine, tell = () => {};
const NOENGINE = "The reader did not load. Check your connection, then press “Read again”.";
/** Starts with the languages that were chosen. Others are loaded when they are asked for. */
const ready = (lang) => (engine ||= (async () => {
  const l = codes(lang); await langFiles(l);
  let t; const late = new Promise((_, j) => (t = setTimeout(() => j(new UserError(NOENGINE)), 120000)));
  const w = await Promise.race([ocr(l, (p) => tell(p)), late]).catch((e) => { throw e instanceof UserError ? new UserError(NOENGINE) : e; }); clearTimeout(t); w.pbLangs = l; return w;
})().catch((e) => { engine = null; throw e; }));
const dropEngine = () => { const e = engine; engine = null; e?.then((w) => w.terminate(), () => {}); };

/* ---------- Things worth copying on their own ---------- */
const PHONE = /(?<![\d/.,:+-])(?:\+\d{1,3}[ -]?(?:\d[ -]?){7,11}\d|0\d{2,4}[ -]?\d{6,8}|[6-9]\d{4}[ -]?\d{5}|[6-9]\d{2}[ -]\d{3}[ -]\d{4}|18[06]0[ -]?(?:\d[ -]?){5,6}\d)(?![\d/]|[.,:-]\d)/g;
const MAIL = /[\w.+-]+@[\w-]+(?:\.[\w-]+)+/g, WEB = /(?:https?:\/\/|www\.)[^\s"'<>()।]+|(?<![@\w.-])(?:[a-z\d-]+\.)+(?:com|in|org|net|edu|gov|co)(?:\/[^\s"'<>()।]*)?(?![\w.-]*@)(?!\w)/gi;
/** Phone numbers, web and mail addresses in the text, as they are written there: [{from, to, s}] */
export function finds(text) {
  const all = []; for (const re of [MAIL, WEB, PHONE]) for (const x of text.matchAll(re)) { const s = x[0].replace(/[.,;:!?)\]]+$/, ""), f = { from: x.index, to: x.index + s.length, s }; if (!all.some((o) => o.s === s || (f.from < o.to && f.to > o.from))) all.push(f); }
  return all.sort((a, b) => a.from - b.from).slice(0, 8);
}

/* ---------- The page ---------- */
/** Hindi keeps its own ways here: with English, where each reads its own numbers, or alone. In India both are the start, elsewhere the language of the browser is. */
const CHOICES = langOptions().flatMap(([v, l, g]) => (v === "hin+eng" ? [["both", l, g], ["hin", l.replace(" + English", ""), g]] : [[v, l, g]]));
const START = (() => { const v = langStart(); let old; try { old = localStorage.getItem("pb-ocr-lang"); } catch { /* blocked */ } if (old === "hin") return "hin"; return v === "hin+eng" || (v === "eng" && !old && (navigator.languages || []).some((l) => /-IN$|^hi/i.test(l))) ? "both" : v; })();
const NONE = "We could not find words here. Try a closer, brighter photo.";
const PLAIN = /^[-–—&+/:•*=?!.,;।]+$/;
/** Was the reader unsure of this word? Shared with doubt.js. */
export const unsure = (w) => w.conf < 87 || (!letters(w.s) && !PLAIN.test(w.s));
const button = (label, fn, cls = ".ghost", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, label);
async function open(f) {
  if (/pdf$/i.test(f.type) || /\.pdf$/i.test(f.name)) throw new UserError(`“${f.name}” is a PDF. This tool reads pictures. For a scanned PDF, use OCR PDF.`);
  let im; try { im = await loadImage(f.file); } catch { throw new UserError(/hei[cf]/i.test(f.type + f.name) ? `This browser cannot read “${f.name}”, an iPhone photo. Open this page in Safari, or take a screenshot of the photo and choose that.` : `“${f.name}” could not be opened. It is damaged, or it is not a picture. Choose another.`); }
  const w = im.naturalWidth || 1200, h = im.naturalHeight || 1200, k = Math.min(1, KEEP / Math.max(w, h)); await tick(); return { name: f.name, W: w, H: h, src: canvasOf(im, w * k, h * k, "#fff") };
}
function mount(root) {
  let pic, turn = 0, free = true, cur = null, stash = [], sel = null, run = 0, halt = null, wait, first = false, stream, asked = null, lgs = null, still = false; // asked: the question about this picture {j, from: the first choice, tried: languages picked since} or "keep". still: the choice is set without reading
  const file = el("p.small", { style: { margin: "10px 0 0", overflowWrap: "anywhere" } }), m = meter(), h2 = el("h2", { tabindex: "-1" }, "2. The words"), say = el("p.small", { role: "status" }), told = el("span.vh", { role: "status" });

  /* 1. The picture */
  const f = fields([{ id: "lang", label: "Language in the picture", type: "select", options: CHOICES, def: START }], (v) => { keepLang(v.lang === "both" ? "hin+eng" : v.lang); if (pic && !still) go(); });
  // Every kind of file is let in, so that this tool can say in plain words what is wrong with it.
  const dz = dropzone({ accept: "*", label: "Choose a picture", raw: true, onfiles: ([x]) => add(x) }); dz.inp.accept = "image/*";
  const pick = dz.box.querySelector("button"), snap = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { dz.take(snap.files); snap.value = ""; } });
  pick.after(button("Use the camera", () => (matchMedia("(pointer:coarse)").matches ? snap.click() : openCam()), ".ghost.wd-camb"), snap);
  new MutationObserver(() => { if (pic && pick.textContent === "Choose a picture") pick.textContent = "Choose another"; }).observe(pick, { childList: true });
  const video = el("video", { playsinline: true, muted: true, autoplay: true, "aria-label": "Camera picture" }), cam = el("div.wd-cam", { hidden: true }, video, el("p.acts", {}, button("Take photo", shoot, ""), button("Close camera", closeCam)));

  /* 2. The words */
  const cv = el("canvas"), frame = el("button.wd-frame", { type: "button", "aria-label": "Enlarge the picture", onclick: enlarge }, cv), box = el("textarea.wd-text", { spellcheck: false, dir: "auto", "aria-label": "The words, ready to edit", oninput: edited });
  const turnB = el("button.lnk", { type: "button", onclick: turnIt }, "Turn the picture"), whole = el("button.lnk", { type: "button", hidden: true, onclick: () => { sel = null; draw(); list(); turnB.focus(); } }, "Show all of it"), back = el("button.lnk", { type: "button", hidden: true, onclick: bring }), right1 = el("button.lnk", { type: "button", hidden: true, onclick: agree }, "This one is right");
  const none = el("div.wd-none", { hidden: true }, el("p", {}, NONE), el("p.acts", {}, button("Turn the picture", turnIt), button("Choose another", () => dz.inp.click())));
  const right = el("div.wd-side", {}, el("p.wd-lab", {}, el("b", {}, "Text"), right1, back), box, none), odd = el("div"), check = el("div.wd-check"), quick = el("div.wd-quick");
  const two = el("section.step", { hidden: true }, h2, el("div.wd-two", {}, el("div.wd-side", {}, el("p.wd-lab", {}, el("b", {}, "Picture"), whole, turnB), frame), right), odd, say, check, quick);
  const asText = () => out(stem(cur?.pic.name || "picture") + "-words.txt", box.value), on = el("div", { hidden: true }, nextLine([{ name: "words.txt", blob: new Blob([]) }], undefined, () => [asText()]));
  const main = button("Copy the words", () => copy(0, box.value.length, main), "", { disabled: true }), save = button("Save as text file", () => saveAs(asText()), ".ghost", { hidden: true }), again = button("Read again", () => go(), "", { hidden: true });
  const share = navigator.share && button("Share", () => navigator.share({ text: box.value }).catch((e) => { if (e.name !== "AbortError") toast("The words could not be shared. Copy them instead."); }), ".ghost", { hidden: true });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your picture"), dz.box, file, cam, el("div.wd-lang", {}, f.box)), two, el("section.step.run", {}, el("p.acts.wd-run", {}, again, main, save, share), m.box, on, told)));
  new ResizeObserver(draw).observe(frame);
  // The page leaves pasting inside a text box alone, so a pasted picture is caught here.
  box.addEventListener("paste", (e) => { if (e.clipboardData.files.length && !e.clipboardData.getData("text")) { e.preventDefault(); dz.take(e.clipboardData.files); } });

  async function add(x) {
    let p; try { p = await open(x); } catch (e) { dz.err.textContent = e.message; dz.err.hidden = false; busy(!!pic); return; }
    closeCam(); pic = p; turn = 0; free = true; asked = null; first = true; pick.textContent = "Choose another"; pick.classList.add("ghost"); two.hidden = false;
    // The words of the picture before must not sit under this one. Only words the person typed are kept, behind "Bring back my text".
    stash = [...stash, cur].filter((x) => x && x.text !== x.read); cur = null; box.value = ""; file.textContent = `${p.name} · ${size(x.size)} · ${p.W.toLocaleString("en-IN")} × ${p.H.toLocaleString("en-IN")} pixels`; go();
  }
  function stop() { clearTimeout(wait); run++; if (halt) { halt(); halt = null; dropEngine(); } }
  async function go() {
    stop(); const me = run, stopped = new Promise((_, j) => (halt = () => j(new DOMException("", "AbortError")))); stopped.catch(() => {});
    sel = null; none.hidden = true; again.hidden = true; main.hidden = false; let label = "Reading"; m.set(0.02, "Getting the reader ready"); show();
    tell = (p) => { if (me === run) m.set(0.05 + p * 0.95, `${label}, ${Math.round(p * 20) * 5}%`); };
    try {
      const r = await Promise.race([(async () => readPicture(pic.src, { worker: await ready(f.val.lang), lang: f.val.lang, turn, free, ask: asked !== "keep", say: (t) => { label = t; tell(0); } }))(), stopped]);
      halt = null; const auto = r.turn !== turn, old = cur; turn = r.turn; m.done();
      if (old && (old.text !== old.read || (!r.text && old.text && old.pic === pic))) stash.push(old);
      cur = { text: r.text, read: r.text, words: r.words, pic, odd: r.odd, note: [auto && "We turned the picture so the words stand upright.", r.left && "Some marks could not be read and were left out."].filter(Boolean) }; put();
      if (r.odd) return (first = false, askLang()); if (first) { first = false; const a = document.activeElement; if (!a || a === document.body || dz.box.contains(a)) h2.focus({ preventScroll: true }); two.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); }
    } catch (e) { if (me !== run) return; halt = null; if (!(e instanceof UserError)) dropEngine(); m.fail(e); again.hidden = false; main.hidden = true; show(); }
  }
  /** Puts cur on the page. */
  function put() { box.value = cur.odd ? "" : cur.text; box.scrollTop = 0; sel = null; show(); }
  /** The picture does not look like the chosen language: ask before any words are shown. */
  function askLang() {
    const top = () => { h2.scrollIntoView({ block: "start" }); h2.focus({ preventScroll: true }); }, mine = cur, now = f.val.lang, set = (v, quiet) => { still = quiet; f.set("lang", v); still = false; }, own = (l) => { const v = CHOICES.map((x) => x[0]); return l === "hin" ? "both" : v.includes(l + "+eng") ? l + "+eng" : l; }; if (!asked || asked === "keep") asked = { j: cur.odd, from: now, tried: [] };
    const { j, from, tried } = asked, last = codes(now).split("+").find((k) => k !== "eng") || "eng"; if (now !== from && !tried.includes(last)) tried.push(last); // it may also have been changed in the list above
    const ask = (q) => {
      lgs = q; odd.replaceChildren(q.box); q.focus();
      q.picked.then((l) => {
        if (cur !== mine || lgs !== q) return; if (l === "again") return ask(list1()); lgs = null; odd.replaceChildren(); const back = now !== from;
        if (l === "none") { set(from, true); cur.odd = null; cur.text = cur.read = ""; cur.words = []; cur.away = true; put(); return top(); }
        if (l === "keep") { const other = back && q.list; asked = "keep"; top(); if (other) return set(from); const part = cur.odd.part; cur.odd = null; return part || cur.text ? put() : go(); }
        tried.push(l); set(own(l)); top();
      });
    };
    const list1 = () => Object.assign(question(j, codes(from), { tried, none: `${STRANGE} Your picture is as it was, and nothing is lost.` }), { list: true }); ask(now === from ? list1() : unread(j, codes(now), tried, { label: "Choose another picture", run: () => dz.inp.click() }));
  }
  function show() {
    const reading = !!halt, held = !!cur?.odd && cur.pic === pic && !reading, any = !held && (!!cur?.text || !!box.value), here = cur?.pic === pic; if (!held) { lgs = null; odd.replaceChildren(); } two.querySelector(".wd-two").style.display = held ? "none" : ""; main.closest(".run").hidden = held; // the bar at the foot must not cover the answers
    const away = !!cur?.away && here && !reading; turnB.hidden = none.querySelector(".btn").hidden = away;
    box.hidden = !any && !reading && !!cur; none.hidden = !(cur && !any && !reading && here && !held); none.firstChild.textContent = away ? `${STRANGE} Your picture is as it was.` : NONE; box.placeholder = reading ? "Reading the picture. The words will be here in a moment." : "";
    usable(); main.textContent = "Copy the words";
    back.hidden = !stash.length || reading; if (stash.length) { const s = stash.at(-1); back.textContent = s.text !== s.read ? "Bring back my text" : "Show the other text"; }
    draw(); list();
  }
  function usable() { const no = !box.value.trim(); main.disabled = no; save.hidden = on.hidden = no; if (share) share.hidden = no; }
  const doubts = () => (cur && cur.pic === pic && !halt && !cur.odd ? cur.words.filter(unsure) : []);
  function list() {
    const d = doubts(), n = cur && !halt && !cur.odd ? (cur.text.match(/[^\s]*[\p{L}\p{N}][^\s]*/gu) || []).length : 0, most = list.all ? d.length : 18;
    say.textContent = halt || !n ? "" : [`${plural(n, "word")}.`, "Read it through before you use it. Mistakes can hide anywhere.", ...(cur.pic === pic ? cur.note : [])].filter(Boolean).join(" ");
    check.replaceChildren(...(d.length ? [el("h3", {}, "Check these words"), el("p.small", {}, "The reader was not sure of them. Tap one to see it in the picture and in the text."), el("div.wd-words", {}, d.slice(0, most).map((w) => button(w.s, () => choose(w), ".ghost.small", { "aria-pressed": String(w === sel) })), d.length > most && button(`Show ${d.length - most} more`, () => { list.all = true; list(); check.querySelectorAll("button")[most]?.focus(); }, ".ghost.small"))] : []));
    const fs = halt ? [] : finds(box.value);
    quick.replaceChildren(...(fs.length ? [el("h3", {}, "Copy only this"), el("div.wd-words", {}, fs.map((x) => { const odd = d.some((w) => w.from < x.to && w.to > x.from), b = button(x.s, () => copy(x.from, x.to, b), ".ghost.small", { "aria-label": `Copy ${x.s}${odd ? ", check it first" : ""}` }); return odd ? el("span.wd-odd", {}, b, el("small", {}, "Check it first")) : b; }))] : []));
  }
  /** Selects a doubtful word in the text and brings it close in the picture. */
  function choose(w) {
    sel = w; draw(); list(); box.focus({ preventScroll: true }); box.setSelectionRange(w.from, w.to); reveal(w.from);
    const r = frame.getBoundingClientRect(); if (r.top < 0 || r.bottom > innerHeight * 0.7) two.querySelector(".wd-two").scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  }
  /** The chosen word is fine as it is: tick it off and go to the next one. */
  function agree() { const i = doubts().indexOf(sel); sel.conf = 100; const rest = doubts(); if (rest.length) { choose(rest[Math.min(i, rest.length - 1)]); right1.focus({ preventScroll: true }); } else { sel = null; draw(); list(); told.textContent = "All of them are checked."; main.focus({ preventScroll: true }); } }
  /** Scrolls the text box to a place in the text, measured on a hidden copy of it. */
  function reveal(at) { const s = getComputedStyle(box), mark = el("span", {}, "."), copyOf = el("div", { "aria-hidden": "true", style: { position: "absolute", visibility: "hidden", whiteSpace: "pre-wrap", overflowWrap: "break-word", width: box.clientWidth + "px", padding: s.padding, font: s.font, lineHeight: s.lineHeight, tabSize: s.tabSize } }, box.value.slice(0, at), mark); document.body.append(copyOf); box.scrollTop = mark.offsetTop - box.clientHeight / 2; copyOf.remove(); }
  /** Keeps every word tied to its place while the person types. A word they changed counts as checked. */
  function edited() {
    if (!cur) cur = { text: "", read: "", words: [], pic, note: [] }; const a = cur.text, b = box.value; let p = 0, s = 0; while (p < a.length && p < b.length && a[p] === b[p]) p++; while (s < a.length - p && s < b.length - p && a[a.length - 1 - s] === b[b.length - 1 - s]) s++;
    const by = b.length - a.length; cur.words = cur.words.flatMap((w) => (w.to <= p ? [w] : w.from >= a.length - s ? [Object.assign(w, { from: w.from + by, to: w.to + by })] : [])); cur.text = b; if (sel && !cur.words.includes(sel)) sel = null;
    usable(); draw(); list();
  }
  function bring() { const v = stash.pop(); if (cur) stash.unshift(cur); cur = v; put(); (back.hidden ? box : back).focus({ preventScroll: true }); }
  function turnIt() { if (!pic) return; stop(); turn = (turn + 1) % 4; free = false; sel = null; draw(); m.set(0.02, "Turned. Reading starts in a moment"); wait = setTimeout(go, 700); if (none.contains(document.activeElement)) turnB.focus({ preventScroll: true }); }
  async function copy(from, to, b) {
    const s = box.value.slice(from, to), was = b.dataset.was ||= b.textContent; let ok = false; clearTimeout(b.t);
    try { await navigator.clipboard.writeText(s); ok = true; } catch { box.focus({ preventScroll: true }); box.setSelectionRange(from, to); try { ok = document.execCommand("copy"); } catch { /* not allowed either */ } if (ok) b.focus({ preventScroll: true }); }
    if (!ok) { reveal(from); return m.fail(new UserError("This browser did not allow copying. The words are selected in the box. Press Ctrl and C, or hold on them and tap Copy.")); }
    if (!halt) m.done(); b.textContent = "Copied"; told.textContent = ""; await tick(); told.textContent = "Copied"; b.t = setTimeout(() => { b.textContent = was; told.textContent = ""; }, 2000);
  }

  /* Drawing the picture, with a ring round each doubtful word */
  function paint(c, w, h, r, zoom) {
    const s = pic.src, sw = turn % 2 ? s.height : s.width, sh = turn % 2 ? s.width : s.height; let k = Math.min(w / sw, h / sh), x = sw / 2, y = sh / 2; const at = new DOMMatrix().translate(sw / 2, sh / 2).rotate(turn * 90).translate(-s.width / 2, -s.height / 2), ring = (b) => b.map(([a, d]) => at.transformPoint({ x: a, y: d }));
    if (zoom) { const q = ring(zoom.box), xs = q.map((p) => p.x), ys = q.map((p) => p.y), bw = Math.max(...xs) - Math.min(...xs), bh = Math.max(...ys) - Math.min(...ys), to = clamp(Math.min((w * 0.45) / bw, (h * 0.3) / bh), k, Math.max(k, 3)), lim = (v, n, part) => (n * to <= part ? n / 2 : clamp(v, part / to / 2, n - part / to / 2)); k = to; x = lim((Math.max(...xs) + Math.min(...xs)) / 2, sw, w); y = lim((Math.max(...ys) + Math.min(...ys)) / 2, sh, h); }
    c.width = Math.round(w * r); c.height = Math.round(h * r); const g = c.getContext("2d"), view = new DOMMatrix().scale(r).translate(w / 2, h / 2).scale(k).translate(-x, -y), css = getComputedStyle(root); g.imageSmoothingQuality = "high"; g.setTransform(view.multiply(at)); g.drawImage(s, 0, 0); g.resetTransform();
    // The chosen word gets a ring. The others get a line under them, so they stay readable.
    for (const d of doubts()) {
      const on = d === sel, q = ring(d.box).map((p) => view.transformPoint(p)), cx = (q[0].x + q[2].x) / 2, cy = (q[0].y + q[2].y) / 2, out = (p) => { const l = Math.hypot(p.x - cx, p.y - cy) || 1, e = 1 + ((on ? 9 : 2) * r) / l; return [cx + (p.x - cx) * e, cy + (p.y - cy) * e]; };
      g.beginPath(); g.lineJoin = g.lineCap = "round"; (on ? q : [q[3], q[2]]).forEach((p, i) => (i ? g.lineTo(...out(p)) : g.moveTo(...out(p)))); if (on) g.closePath();
      for (const [col, lw] of [["--navy", on ? 7 : 5], ["--sun", on ? 4 : 2.5]]) { g.strokeStyle = css.getPropertyValue(col); g.lineWidth = lw * r; g.stroke(); }
    }
  }
  function draw() { whole.hidden = right1.hidden = !sel; if (pic && frame.clientWidth) paint(cv, frame.clientWidth, frame.clientHeight, Math.min(3, devicePixelRatio || 1), sel); }
  function enlarge() { if (!pic) return; const c = el("canvas", { role: "img", "aria-label": "The picture, large" }), a = turn % 2, w = a ? pic.src.height : pic.src.width, h = a ? pic.src.width : pic.src.height, k = Math.min(1, 2400 / Math.max(w, h)); paint(c, w * k, h * k, 1, null); c.style.width = `max(100%, ${Math.min(1100, Math.round(w * k))}px)`; dialog("The picture", el("div.wd-big", { tabindex: "0", role: "region", "aria-label": "Scroll to look around" }, c)); }

  /* Camera, for computers. Phones use their own camera app. */
  async function openCam() {
    if (stream) return; if (!navigator.mediaDevices?.getUserMedia) return toast("This browser gives no camera here. Take a photo and choose it instead.");
    let s; try { s = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: "environment" }, width: { ideal: 3840 }, height: { ideal: 2160 } } }); } catch (e) { return toast(e.name === "NotAllowedError" ? "This site may not use the camera yet. Give permission from the address bar and try again." : e.name === "NotFoundError" ? "This device has no camera we can use. Choose a picture instead." : "The camera could not be started. Another app may be using it."); }
    if (stream) return s.getTracks().forEach((t) => t.stop()); stream = s; video.srcObject = stream; cam.hidden = false; await video.play().catch(() => {}); cam.scrollIntoView({ block: "nearest" }); cam.querySelector("button").focus({ preventScroll: true });
  }
  function shoot() { if (!video.videoWidth) return; canvasOf(video, video.videoWidth, video.videoHeight).toBlob((b) => b && dz.take([new File([b], "camera-photo.jpg", { type: "image/jpeg" })]), "image/jpeg", 0.95); }
  function closeCam() { stream?.getTracks().forEach((t) => t.stop()); stream = null; video.srcObject = null; cam.hidden = true; }
  addEventListener("pagehide", closeCam);
  return { take: dz.take };
}
export default { "words-from-picture": { mount } };
