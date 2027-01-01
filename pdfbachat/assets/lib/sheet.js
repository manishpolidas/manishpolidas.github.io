// Passport photo print sheet: crop a face photo to a size typed in mm, fill 4 x 6 inch, 5 x 7 inch A4 or US Letter paper with it at true size, with cut lines.
// The size always comes from the person. No official size is built in, and none is suggested.
import { L, el, out, savePdf, toBytes, embedPic, loadImage, drawLine, download, tick, size as inKb, paperHere, UserError, FAM } from "./core.js";
import { dropzone, fields, meter, results, busy, toast } from "./ui.js";
import { button } from "./kit.js";

// All measures are mm. INK is the grey of the cut lines, SOFT the dpi under which we warn. edge: most printers cannot print closer to the edge than this.
const A4 = { name: "A4", w: 210, h: 297, edge: 5 }, US = { name: "US Letter", w: 215.9, h: 279.4, edge: 5 };
const PAPER = { p46: { name: "4 × 6 inch", w: 101.6, h: 152.4, edge: 3 }, p57: { name: "5 × 7 inch", w: 127, h: 177.8, edge: 3 }, ...(paperHere() === "letter" ? { letter: US, a4: A4 } : { a4: A4, letter: US }) };
const GAP = 2, CUT = 0.2, CHECK = 50, STRIP = 3.5, TICK = 1.25, PT = 72 / 25.4, IN = 25.4, DPI = 300, SOFT = 200, FULL = 16e6, VIEW = 1200, ZOOM = 8, INK = 0.5, SAYS = `This line is ${CHECK} mm`;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), num = (n) => n.toLocaleString("en-IN"), many = (n) => `${num(n)} photo${n === 1 ? "" : "s"}`, still = () => matchMedia("(prefers-reduced-motion:reduce)").matches;

/* ---------- Where each photo goes ---------- */
const most = (room, one) => Math.max(0, Math.floor((room + GAP) / (one + GAP) + 1e-6)), span = (n, one) => n * one + (n - 1) * GAP;
function grid(p, w, h, side) { const W = side ? p.h : p.w, H = side ? p.w : p.h, cols = most(W - 2 * p.edge, w), rows = most(H - 2 * p.edge, h); return { W, H, cols, rows, max: cols * rows, edge: p.edge }; }
/** The way round that holds more photos. sideways is true only when turning the paper gains some. */
function best(id, w, h) { const a = grid(PAPER[id], w, h), b = grid(PAPER[id], w, h, true); return b.max > a.max ? { ...b, sideways: true, other: a.max } : a; }
/** n photos from the top left. line: a spare strip for the check line, along the bottom or up the right side. Photos stay in the middle unless they must move to make room for it. */
function place(s, w, h, n) {
  const cols = Math.min(n, s.cols), rows = Math.ceil(n / s.cols), need = CHECK + 24, e = s.edge, uw = span(cols, w), uh = span(rows, h);
  let x = (s.W - span(s.cols, w)) / 2, y = rows < s.rows ? e : (s.H - uh) / 2, line = null;
  if (s.H - 2 * e - uh >= STRIP - 1e-6 && s.W - 2 * e >= need) { if (s.H - e - y - uh < STRIP) y = e; line = { x: Math.min(x, s.W - e - need), y: s.H - e - TICK }; }
  else if (s.W - 2 * e - uw >= STRIP - 1e-6 && s.H - 2 * e >= need) { if (s.W - e - x - uw < STRIP) x = e; line = { x: s.W - e - TICK, y: s.H - e, up: true }; }
  return { ...s, w, h, n, line, at: Array.from({ length: n }, (_, i) => [x + (i % s.cols) * (w + GAP), y + Math.floor(i / s.cols) * (h + GAP)]) };
}
/** Points along the check line and across it, for either direction. */
const on = (l, a, b) => (l.up ? [l.x + b, l.y - a] : [l.x + a, l.y + b]);
const STROKES = [[0, 0, CHECK, 0], [0, -TICK, 0, TICK], [CHECK, -TICK, CHECK, TICK]];

/* ---------- Making the files ---------- */
const canvas = (w, h) => { const c = el("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); const g = c.getContext("2d", { alpha: false }); g.imageSmoothingQuality = "high"; g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); return [c, g]; };
/** The sheet on a canvas, k pixels a mm. pic must be a crop of the right shape. */
function sheetOn(g, k, s, pic, cut) {
  g.fillStyle = "#fff"; g.fillRect(0, 0, g.canvas.width, g.canvas.height); g.imageSmoothingQuality = "high";
  const w = Math.round(s.w * k), h = Math.round(s.h * k), c = Math.max(1, Math.round(CUT * k)), grey = "#808080";
  for (const [x, y] of s.at) { const X = Math.round(x * k), Y = Math.round(y * k); if (cut) { g.fillStyle = grey; g.fillRect(X - c, Y - c, w + 2 * c, h + 2 * c); } g.drawImage(pic, X, Y, w, h); }
  if (!s.line) return;
  g.strokeStyle = g.fillStyle = "#000"; g.lineWidth = Math.max(1, CUT * k); g.beginPath(); for (const [a, b, c, d] of STROKES) { g.moveTo(...on(s.line, a, b).map((v) => v * k)); g.lineTo(...on(s.line, c, d).map((v) => v * k)); } g.stroke();
  g.save(); g.translate(...on(s.line, CHECK + 2, 0.9).map((v) => v * k)); if (s.line.up) g.rotate(-Math.PI / 2); g.font = `${(7 / PT) * k}px ${FAM.sans[4]}`; g.fillText(SAYS, 0, 0); g.restore();
}
async function makePdf(s, pic, cut) {
  const P = await L.lib(), doc = await P.PDFDocument.create(), page = doc.addPage([s.W, s.H].map((v) => Math.round(v * PT * 1e4) / 1e4)), im = await embedPic(doc, await toBytes(pic, "image/jpeg", 0.95)), y = (v) => (s.H - v) * PT;
  // The cut line sits just outside the photo, so the photo itself keeps its full size.
  for (const [a, b] of s.at) { if (cut) page.drawRectangle({ x: (a - CUT) * PT, y: y(b + s.h + CUT), width: (s.w + 2 * CUT) * PT, height: (s.h + 2 * CUT) * PT, color: P.rgb(INK, INK, INK) }); page.drawImage(im, { x: a * PT, y: y(b + s.h), width: s.w * PT, height: s.h * PT }); }
  if (s.line) {
    const to = (a, b) => { const [p, q] = on(s.line, a, b); return { x: p * PT, y: y(q) }; };
    for (const [a, b, c, d] of STROKES) page.drawLine({ start: to(a, b), end: to(c, d), thickness: CUT * PT, color: P.rgb(0, 0, 0) });
    await drawLine(doc, page, SAYS, { ...to(CHECK + 2, 0.9), size: 7, rotate: s.line.up ? 90 : 0 });
  }
  doc.setTitle("Photo print sheet"); doc.setCreator("PDFBachat");
  // Asks the print window to start at full size. Some programs ignore it, so the page says it too.
  doc.catalog.getOrCreateViewerPreferences().setPrintScaling(P.PrintScaling.None);
  return savePdf(doc);
}
/** Writes the dpi into a JPG's first header, or adds that header, so a print shop's program knows the real size. */
function tagDpi(b, dpi) {
  if (!(b[2] === 0xff && b[3] === 0xe0 && b[6] === 0x4a && b[7] === 0x46)) { const r = new Uint8Array(b.length + 18); r.set(b.subarray(0, 2)); r.set([0xff, 0xe0, 0, 16, 0x4a, 0x46, 0x49, 0x46, 0, 1, 1, 0, 0, 1, 0, 1, 0, 0], 2); r.set(b.subarray(2), 20); b = r; }
  b.set([1, dpi >> 8, dpi & 255, dpi >> 8, dpi & 255], 13); return b;
}

/* ---------- The photo and its crop ---------- */
/** Phone photos come upright from the browser. One copy is kept to print from and a small one to show. */
async function open(f) {
  let im; try { im = f.canvas || (await loadImage(f.file)); } catch { throw new UserError(/hei[cf]/i.test(f.type + f.name) ? `This browser cannot open “${f.name}”. It opens in Safari. On an iPhone, look under Settings, Camera, Formats and choose Most Compatible, then take the photo again.` : `“${f.name}” could not be opened. It may be damaged. Choose another picture.`); }
  const W = im.naturalWidth || im.width || 1000, H = im.naturalHeight || im.height || 1000, k = Math.min(1, Math.sqrt(FULL / (W * H))), [full, g] = canvas(W * k, H * k);
  g.drawImage(im, 0, 0, full.width, full.height); await tick();
  const v = Math.min(1, VIEW / Math.max(full.width, full.height)), [view, q] = canvas(full.width * v, full.height * v); q.drawImage(full, 0, 0, view.width, view.height);
  return { name: f.name, bytes: f.size, W, H, full, view, w: full.width, h: full.height };
}
/** at: x, y is the middle of the crop in pixels of the turned photo, k the zoom (1 just fills the frame), turn 0 to 3. Keeps the crop inside the photo and returns its width and height. */
function crop(p, at, ar) {
  const [w, h] = at.turn % 2 ? [p.h, p.w] : [p.w, p.h]; at.k = clamp(at.k, 1, ZOOM); const cw = Math.min(w, h * ar) / at.k, ch = cw / ar;
  at.x = clamp(at.x, cw / 2, w - cw / 2); at.y = clamp(at.y, ch / 2, h - ch / 2); return { cw, ch, w, h };
}
/** Draws the photo so that its crop lands on x, y with width w. */
function draw(g, im, p, at, ar, x, y, w) { const c = crop(p, at, ar), s = w / c.cw; g.save(); g.translate(x + w / 2, y + w / ar / 2); g.scale(s, s); g.translate(c.w / 2 - at.x, c.h / 2 - at.y); g.rotate((at.turn * Math.PI) / 2); g.drawImage(im, -p.w / 2, -p.h / 2, p.w, p.h); g.restore(); }
/** The crop on its own, w pixels wide. Large photos come down in halves so that fine detail stays clean. */
function cut(p, at, w, h, im = p.full) { const ar = w / h; let n = 1; while (im === p.full && crop(p, at, ar).cw / (w * n) >= 2 && w * h * n * n * 4 < FULL) n *= 2; let [c, g] = canvas(w * n, h * n); draw(g, im, p, at, ar, 0, 0, c.width); while (n > 1) { n /= 2; const [d, q] = canvas(w * n, h * n); q.drawImage(c, 0, 0, d.width, d.height); c = d; } return c; }

/* ---------- The page ---------- */
function mount(root) {
  const at = { x: 0, y: 0, k: 1, turn: 0 }, m = meter(), res = el("div.plate.out", { hidden: true }); let pic = null, working = false, scale = 1, raf, late, stream = null;
  /* 1. Photo */
  const dz = dropzone({ accept: "image/*,.heic,.heif", label: "Choose a photo", raw: true, onfiles: ([f]) => add(f) }), pickB = dz.box.querySelector("button"), file = el("p.small.ps-file", { role: "status" });
  const phone = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = phone.files[0]; phone.value = ""; if (f) dz.take([f]); } }), camB = button("Use the camera", () => (matchMedia("(pointer:coarse)").matches ? phone.click() : openCam()), ".ghost");
  pickB.after(camB); dz.box.append(phone);
  const names = () => { if (pic && pickB.textContent === "Choose a photo") pickB.textContent = "Choose another"; const t = dz.err.textContent.replace(", .heic, .heif", ""); if (t !== dz.err.textContent) dz.err.textContent = t; };
  new MutationObserver(names).observe(dz.box, { childList: true, subtree: true });
  const video = el("video", { playsinline: true, muted: true, autoplay: true, "aria-label": "Camera picture" }), cam = el("div", { hidden: true }, el("div.ps-cam", {}, video), el("p.acts", {}, button("Take photo", shoot, ""), button("Close camera", closeCam, ".ghost")));
  /* 2 to 4. Size, frame, sheet */
  const f = fields([{ id: "w", label: "Width in mm", type: "number", step: "any", hint: "From your form" }, { id: "h", label: "Height in mm", type: "number", step: "any", hint: "From your form" }, { id: "paper", label: "Paper", type: "select", options: [["p46", "4 × 6 inch photo paper"], ["p57", "5 × 7 inch photo paper"], ...Object.keys(PAPER).slice(2).map((k) => [k, PAPER[k].name])] }], touch);
  const o = fields([{ id: "many", label: "How many photos", type: "select", options: [["all", "As many as fit"], ["own", "Fewer"]] }, { id: "n", label: "Number of photos", type: "number", step: "1", show: (v) => v.many === "own" }, { id: "cut", label: "Cut lines", type: "check", def: true, hint: "A thin grey line around each photo." }], touch);
  f.box.classList.add("ps-size"); f.box.querySelectorAll("input").forEach((i) => (i.inputMode = "decimal")); o.box.querySelector("input[type=number]").inputMode = "numeric";
  const bad = el("p.bad", { role: "alert", hidden: true }), badN = el("p.bad", { role: "alert", hidden: true }), hint = el("p.small", {}), soft = el("p.note", { role: "status", hidden: true });
  const cv = el("canvas"), stage = el("div.ps-stage", { tabindex: "0", role: "application", "aria-label": "Your photo behind the frame. Arrow keys move it, plus and minus zoom.", onkeydown: key }, cv);
  const zoom = el("input", { type: "range", min: "0", max: "1000", step: "10", "aria-label": "Zoom", oninput: () => { at.k = ZOOM ** (zoom.value / 1000); touch(); } }), ib = (t, n, fn) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: fn }, t);
  const paper = el("canvas", { role: "img" }), count = el("p.ps-count", { role: "status" }), why = el("p.small", {}), wrap = el("div.ps-paper", {}, paper);
  const two = el("div.ps-two", { hidden: true }, el("div", {}, el("section.step", {}, el("h2", {}, "2. Size and paper"), f.box, bad),
    el("section.step", {}, el("h2", {}, "3. Place the face"), stage, hint, soft, el("div.ps-zoom", {}, ib("−", "Zoom out", () => by(1 / 1.1)), zoom, ib("+", "Zoom in", () => by(1.1))), el("div.ps-move", { role: "group", "aria-label": "Move the photo" }, ib("←", "Move photo left", () => move(-0.02, 0)), ib("↑", "Move photo up", () => move(0, -0.02)), ib("↓", "Move photo down", () => move(0, 0.02)), ib("→", "Move photo right", () => move(0.02, 0))),
      el("details.ps-more.plus", {}, el("summary", {}, "More ways to adjust"), el("p.acts", {}, button("Quarter turn", turn), button("Start again", reset))))), el("section.step.ps-side", {}, el("h2", {}, "4. Your sheet"), wrap, count, why, o.box, badN));
  const go = el("button.btn", { type: "button", onclick: run }), plate = el("div.plate.work.ps-work", {}, el("section.step", {}, el("h2", {}, "1. Your photo"), dz.box, file, cam), two, el("section.step.run", {}, el("p.acts", {}, go), m.box));
  root.append(plate, res);

  /* What was typed */
  /** The sheet, or why there is none yet. ask: what the main button says meanwhile. */
  function plan() {
    const { paper } = f.val, [w, h] = [f.val.w, f.val.h].map((v) => (v === "" ? null : v)); if (w == null && h == null) return { ask: "Type the width and height" }; if (w == null || h == null) return { ask: w == null ? "Type the width" : "Type the height" };
    if (!(w >= 10 && h >= 10)) { const v = w < 10 ? w : h; return { ask: "Check the size", bad: `The ${w < 10 ? "width" : "height"} is only ${v} mm.` + (v >= 1 ? ` If your form says ${v} cm, type ${+(v * 10).toFixed(2)}.` : "") + ` If it uses inches, 1 inch is ${IN} mm.` }; }
    const s = best(paper, w, h); if (!s.max) { const fits = Object.keys(PAPER).find((k) => best(k, w, h).max); return { ask: "Check the size", bad: `This size does not fit on ${PAPER[paper].name} paper. ` + (fits ? `Choose ${PAPER[fits].edge > 3 ? PAPER[fits].name : PAPER[fits].name + " paper"}.` : "It is too large for A4 and US Letter as well. Check that the width and height are in mm, not pixels.") }; }
    let n = s.max; if (o.val.many === "own") { n = o.val.n; if (n == null || n === "") return { s, ask: "Type how many photos" }; if (!(n >= 1) || n % 1) return { s, ask: "Check the number", badN: "Number of photos should be a whole number, 1 or more." }; if (n > s.max) return { s, ask: "Check the number", badN: `Only ${many(s.max)} fit${s.max === 1 ? "s" : ""} on this paper. Type ${s.max}${s.max > 1 ? " or less" : ""}${PAPER[paper].edge > 3 ? "" : ", or choose larger paper"}.` }; }
    return { s: place(s, w, h, n), ok: true };
  }
  const ar = () => { const { w, h } = f.val, [a, b] = at.turn % 2 ? [pic.h, pic.w] : [pic.w, pic.h]; return clamp(w > 0 && h > 0 ? w / h : a / b, 0.1, 10); };
  function touch() { res.hidden = true; if (!m.box.hidden && !working) m.done(); cancelAnimationFrame(raf); raf = requestAnimationFrame(show); }
  const say = (p, t) => { p.hidden = !t; if (p.textContent !== (t || "")) p.textContent = t || ""; };
  function show() {
    const q = pic ? plan() : {}; two.hidden = !pic; go.disabled = working || !q.ok; go.textContent = q.ask || "Make the print sheet"; pickB.classList.toggle("ghost", !!pic); names(); if (!pic) return;
    
    // An error waits until the typing stops, so the 3 of 35 is not called too small. It goes away at once.
    clearTimeout(late); if (!q.bad) say(bad); if (!q.badN) say(badN); if (q.bad || q.badN) late = setTimeout(() => { say(bad, q.bad); say(badN, q.badN); }, 700);
    const { w, h } = f.val, real = w > 0 && h > 0 && !q.bad ? Math.floor(crop(pic, at, ar()).cw / (w / IN)) : 0;
    hint.textContent = w > 0 && h > 0 ? "Drag the photo, or use the buttons or arrow keys." : "Type the width and height, and the frame takes that shape."; say(soft, real && real < SOFT ? `This photo may print blurry. At this size it has only ${num(real)} dpi, and 300 dpi looks sharp. ${at.k > 1.02 ? "Zoom out, or use" : "Use"} a larger photo.` : "");
    frame(); sheet(q);
  }
  function frame() {
    const w = stage.clientWidth, h = stage.clientHeight, r = Math.min(2, devicePixelRatio || 1), a = ar(), pad = 18; if (!w) return; if (cv.width !== Math.round(w * r) || cv.height !== Math.round(h * r)) { cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    const fw = Math.min(w - pad * 2, (h - pad * 2) * a), fh = fw / a, x = (w - fw) / 2, y = (h - fh) / 2, g = cv.getContext("2d"); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h); g.imageSmoothingQuality = "high"; draw(g, pic.view, pic, at, a, x, y, fw);
    g.globalAlpha = 0.6; g.fillStyle = getComputedStyle(stage).getPropertyValue("--tray"); g.beginPath(); g.rect(0, 0, w, h); g.rect(x, y, fw, fh); g.fill("evenodd"); g.globalAlpha = 1; g.lineWidth = 2; g.strokeStyle = "#fff"; g.strokeRect(x - 1, y - 1, fw + 2, fh + 2);
    scale = crop(pic, at, a).cw / fw; zoom.value = Math.round((1000 * Math.log(at.k)) / Math.log(ZOOM)); zoom.setAttribute("aria-valuetext", Math.round(at.k * 100) + "%");
  }
  function sheet({ s, ok, ask }) {
    wrap.hidden = !s; why.hidden = !ok; if (!s) return say(count, `${ask}, and your sheet shows here.`);
    const name = PAPER[f.val.paper].name; say(count, !ok ? `${many(s.max)} fit` : s.n < s.max ? `${many(s.n)}. ${s.max} would fit.` : `${many(s.max)} fit${s.max === 1 ? "s" : ""}`);
    why.textContent = `On ${name} paper` + (s.sideways ? `, turned sideways because ${s.other ? `only ${s.other} would fit upright` : "nothing fits upright"}.` : ".") + (s.line ? ` The ${CHECK} mm line lets you check the print with a ruler.` : "");
    const p = ok ? s : place(s, f.val.w, f.val.h, s.max), k = Math.min((wrap.clientWidth - 32) / p.W, 440 / p.H), r = Math.min(3, (devicePixelRatio || 1) * 1.5) * k; if (!(k > 0)) return; paper.style.width = p.W * k + "px"; paper.width = Math.round(p.W * r); paper.height = Math.round(p.H * r);
    sheetOn(paper.getContext("2d"), r, p, cut(pic, at, Math.max(8, Math.round(p.w * r)), Math.max(8, Math.round(p.h * r)), pic.view), o.val.cut); paper.setAttribute("aria-label", `The ${name} sheet with ${many(p.n)}, ${p.w} by ${p.h} mm each`);
  }

  /* Moving the photo */
  function key(e) { const s = e.shiftKey ? 0.1 : 0.01, a = { ArrowLeft: [-s, 0], ArrowRight: [s, 0], ArrowUp: [0, -s], ArrowDown: [0, s] }[e.key]; if (e.ctrlKey || e.metaKey || e.altKey) return; if (a) move(...a); else if (e.key === "+" || e.key === "=") by(1.05); else if (e.key === "-") by(1 / 1.05); else return; e.preventDefault(); }
  function move(x, y) { const c = crop(pic, at, ar()); at.x -= x * c.cw; at.y -= y * c.ch; touch(); }
  function by(k) { at.k *= k; touch(); }
  function turn() { const h = at.turn % 2 ? pic.w : pic.h; [at.x, at.y] = [h - at.y, at.x]; at.turn = (at.turn + 1) % 4; touch(); }
  function reset() { Object.assign(at, { x: pic.w / 2, y: pic.h / 2, k: 1, turn: 0 }); touch(); }
  // One finger or the mouse moves, two fingers zoom.
  const down = new Map();
  stage.onpointerdown = (e) => { if (e.button) return; stage.setPointerCapture(e.pointerId); down.set(e.pointerId, [e.clientX, e.clientY]); };
  stage.onpointermove = (e) => { const was = down.get(e.pointerId); if (!was) return; const o = [...down].find(([i]) => i !== e.pointerId)?.[1], n = down.size > 1 ? 2 : 1; at.x -= ((e.clientX - was[0]) * scale) / n; at.y -= ((e.clientY - was[1]) * scale) / n; if (o) at.k *= Math.hypot(e.clientX - o[0], e.clientY - o[1]) / Math.max(10, Math.hypot(was[0] - o[0], was[1] - o[1])); down.set(e.pointerId, [e.clientX, e.clientY]); touch(); };
  stage.onpointerup = stage.onpointercancel = (e) => down.delete(e.pointerId);
  const seen = new ResizeObserver(() => { if (pic) { cancelAnimationFrame(raf); raf = requestAnimationFrame(show); } }); seen.observe(stage); seen.observe(wrap);

  /* Camera of a computer. A phone opens its own camera app, which takes better photos. */
  async function openCam() {
    if (stream || openCam.on) return; if (!navigator.mediaDevices?.getUserMedia) return toast("This browser cannot use a camera here. Take a photo with another app, then choose it.");
    openCam.on = true; try { stream = await navigator.mediaDevices.getUserMedia({ audio: false, video: { width: { ideal: 3840 }, height: { ideal: 2160 } } }).finally(() => (openCam.on = false)); } catch (e) { return toast(e.name === "NotAllowedError" ? "This site may not use the camera yet. Give permission from the address bar and try again." : e.name === "NotFoundError" ? "No camera was found on this device." : "The camera did not start. Another app may be using it."); }
    video.srcObject = stream; cam.hidden = false; await video.play().catch(() => {}); cam.querySelector("button").focus(); cam.scrollIntoView({ block: "nearest" });
  }
  function shoot() { if (!video.videoWidth) return; const [c, g] = canvas(video.videoWidth, video.videoHeight); g.drawImage(video, 0, 0); closeCam(); add({ name: "Camera photo", type: "", canvas: c }); }
  function closeCam() { const had = cam.contains(document.activeElement); stream?.getTracks().forEach((t) => t.stop()); stream = null; video.srcObject = null; cam.hidden = true; if (had) camB.focus(); }
  addEventListener("pagehide", closeCam);

  async function add(x) {
    if (working) return; working = true; res.hidden = true; m.set(0.4, "Opening the photo…"); await new Promise((r) => setTimeout(r, 30)); let e;
    try { pic = await open(x); reset(); file.textContent = `${pic.name} · ${inKb(pic.bytes)} · ${num(pic.W)} × ${num(pic.H)} pixels`; } catch (err) { e = err; }
    working = false; busy(!!pic); show(); if (e) m.fail(e); else m.done();
  }
  /** Same crop for both files. The PDF keeps the photo's own detail, from 300 up to 600 dpi. */
  async function run() {
    const q = plan(); if (working || !q.ok) return; const s = q.s, lines = o.val.cut, spot = { ...at }, p = pic, name = `photo-sheet-${s.w}x${s.h}mm-${{ p46: "4x6", p57: "5x7" }[f.val.paper] || f.val.paper}`; let e, bytes; working = true; plate.inert = true; go.disabled = true; m.set(0.2, "Making the sheet…"); await new Promise((r) => setTimeout(r, 30));
    try { const own = crop(p, spot, s.w / s.h).cw / s.w, k = clamp(own, DPI / IN, 600 / IN); bytes = await makePdf(s, cut(p, spot, Math.round(s.w * k), Math.round(s.h * k)), lines); } catch (err) { e = err; }
    working = false; plate.inert = false; show(); if (e) { m.fail(e); go.focus(); return; } m.done();
    const wide = Math.round((s.W * DPI) / IN), tall = Math.round((s.H * DPI) / IN), note = PAPER[f.val.paper].name;
    const save = button("Save as picture", async () => {
      if (save.textContent !== "Save as picture") return; save.textContent = "Making the picture…"; await new Promise((r) => setTimeout(r, 30));
      try { const k = DPI / IN, [c, g] = canvas(wide, tall); sheetOn(g, k, s, cut(p, spot, Math.round(s.w * k), Math.round(s.h * k)), lines); const r = out(name + ".jpg", tagDpi(await toBytes(c, "image/jpeg", 0.95), DPI)); download(r.blob, r.name); told.textContent = `Picture saved: ${num(wide)} × ${num(tall)} pixels at ${DPI} dpi.`; } catch (err) { m.fail(err); told.textContent = "The picture could not be made on this device. Use the PDF instead."; }
      save.textContent = "Save as picture";
    }, ".ghost"), told = el("p.small", { role: "status" });
    results(res, [out(name + ".pdf", bytes)], { note: `${many(s.n)}, ${s.w} × ${s.h} mm each, on ${note} paper.`, html: el("div", {}, el("p.note", {}, el("b", {}, "Print at Actual size or 100%."), " Turn off Fit to page and borderless. Measure one photo before you cut.")) });
    res.querySelector(".acts").after(el("div.ps-shop", {}, el("div", {}, el("b", {}, "Using a photo shop?"), el("p.small", {}, `Give them a picture. Ask for ${/^A/.test(note) ? "an" : "a"} ${note} print with no cropping and no resizing.`), told), save));
    const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: still() ? "auto" : "smooth" });
  }
  show(); return { take: dz.take };
}
export default { "photo-sheet": { mount } };
