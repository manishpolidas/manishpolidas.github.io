// Hide parts of a photo: the person draws over each face or number plate. Saving draws the photo again with those parts painted over, so neither the pixels under them nor the notes inside the file (place, time, small preview) are carried along.
// Nothing is kept: photos and spots live in this page's memory only. A spot is in pixels of the upright photo: {id, x, y, w, h, oval, blocks, color}.
import { el, out, size, loadImage, canvasOf, toBlob, tick, plural, uid, UserError } from "./core.js";
import { dropzone, fields, meter, busy, toast, dialog, results, handTo } from "./ui.js";

const VIEW = 12e6, FINGER = 26, MOUSE = 14, clamp = (v, a, b) => Math.min(Math.max(a, b), Math.max(a, v)), calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches, num = (n) => n.toLocaleString("en-IN");
const button = (t, fn, cls = ".ghost.small", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, t);

/* ---------- Painting over ---------- */
/** Size of one block: at most six along a spot, and never fine on a large photo. */
const cellOf = (m, W, H) => Math.max(Math.max(m.w, m.h) / 6, Math.max(W, H) / 80, 8);
/** The blocks of a spot, each with the mean colour below it. d: RGBA rows of dw x dh pixels, that begin at ox, oy of the photo drawn at scale k. */
function blocksOf(m, W, H, d, dw, dh, k = 1, ox = 0, oy = 0) {
  const c = cellOf(m, W, H), nx = Math.max(1, Math.floor(m.w / c)), ny = Math.max(1, Math.floor(m.h / c)), bw = m.w / nx, bh = m.h / ny, l = [];
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const x = m.x + i * bw, y = m.y + j * bh, x0 = clamp(Math.floor((x - ox) * k), 0, dw - 1), y0 = clamp(Math.floor((y - oy) * k), 0, dh - 1), x1 = clamp(Math.ceil((x + bw - ox) * k), x0 + 1, dw), y1 = clamp(Math.ceil((y + bh - oy) * k), y0 + 1, dh); let r = 0, g = 0, b = 0, a = 0;
    for (let v = y0; v < y1; v++) for (let u = x0, p = (v * dw + x0) * 4; u < x1; u++, p += 4) { const q = d[p + 3]; r += d[p] * q; g += d[p + 1] * q; b += d[p + 2] * q; a += q; }
    l.push({ x, y, w: bw, h: bh, c: a ? [r / a, g / a, b / a, a / ((x1 - x0) * (y1 - y0))].map(Math.round) : [0, 0, 0, 0] });
  }
  return Object.assign(l, { nx, ny });
}
/** Whole pixels of row y inside a spot. A pixel the rim only touches counts as inside, so no half-covered edge is left. */
function span(m, y) {
  if (!m.oval) return [m.x, m.x + m.w]; const ry = m.h / 2, cy = m.y + ry, dy = y > cy ? y - cy : y + 1 < cy ? cy - y - 1 : 0, t = 1 - (dy / ry) ** 2; if (t <= 0) return null;
  const rx = m.w / 2, half = rx * Math.sqrt(t); return [Math.max(m.x, Math.floor(m.x + rx - half)), Math.min(m.x + m.w, Math.ceil(m.x + rx + half))];
}
/** Paints the spots into the pixels of g (W x H) for good. Solid ones go first and last: blocks are then never mixed from what a solid spot hides. */
export function burn(g, W, H, spots) {
  const whole = spots.map((m) => { const x = clamp(Math.floor(m.x), 0, W - 1), y = clamp(Math.floor(m.y), 0, H - 1); return { ...m, x, y, w: clamp(Math.ceil(m.x + m.w), x + 1, W) - x, h: clamp(Math.ceil(m.y + m.h), y + 1, H) - y }; });
  const solid = () => { for (const m of whole) if (!m.blocks) { g.fillStyle = m.color; if (m.oval) for (let y = m.y; y < m.y + m.h; y++) { const s = span(m, y); if (s) g.fillRect(s[0], y, s[1] - s[0], 1); } else g.fillRect(m.x, m.y, m.w, m.h); } };
  g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; solid(); if (!whole.some((m) => m.blocks)) return;
  for (const m of whole) if (m.blocks) {
    const im = g.getImageData(m.x, m.y, m.w, m.h), d = im.data, l = blocksOf(m, W, H, d, m.w, m.h, 1, m.x, m.y);
    for (let y = 0; y < m.h; y++) { const s = span(m, m.y + y); if (!s) continue; const row = Math.min(l.ny - 1, Math.floor((y * l.ny) / m.h)) * l.nx; for (let x = s[0] - m.x; x < s[1] - m.x; x++) d.set(l[row + Math.min(l.nx - 1, Math.floor((x * l.nx) / m.w))].c, (y * m.w + x) * 4); }
    g.putImageData(im, m.x, m.y);
  }
  solid();
}

/* ---------- Reading and writing the file ---------- */
const typeOf = (b, t) => (b[0] === 0xff && b[1] === 0xd8 ? "image/jpeg" : b[0] === 0x89 && b[1] === 0x50 ? "image/png" : b[0] === 0x52 && b[8] === 0x57 ? "image/webp" : t || "");
async function openPhoto(x) {
  let im; try { im = await loadImage(x.file); } catch { throw new UserError(/hei[cf]/i.test(x.type + x.name) ? `This browser cannot read “${x.name}”, an iPhone photo. Open this page in Safari, or take a screenshot of the photo and use that.` : `“${x.name}” could not be opened. It is damaged, or it is not a photo.`); }
  const W = im.naturalWidth, H = im.naturalHeight; if (!W || !H) throw new UserError(`“${x.name}” has no size of its own, so it cannot be used here. Save it as JPG or PNG first.`);
  return { id: uid(), name: x.name, size: x.size, file: x.file, type: typeOf(new Uint8Array(await x.file.slice(0, 12).arrayBuffer()), x.type), W, H, spots: [], past: [] };
}
/** The photo upright, on a canvas as large as this device can hold. A canvas that is too large stays empty without a word, so a dot is painted and read back. */
function fullCanvas(im, W, H) {
  let last = 0; for (const most of [2e8, 1e8, 64e6, 33e6, 16.7e6, 8e6, 3e6]) {
    const k = Math.min(1, Math.sqrt(most / (W * H)), 16384 / Math.max(W, H)); if (k === last) continue; last = k; const c = el("canvas"); c.width = Math.max(1, Math.round(W * k)); c.height = Math.max(1, Math.round(H * k));
    try { const g = c.getContext("2d", { willReadFrequently: true }), x = c.width - 1, y = c.height - 1; g.fillStyle = "#fff"; g.fillRect(x, y, 1, 1); if (g.getImageData(x, y, 1, 1).data[3] === 255) { g.clearRect(x, y, 1, 1); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); return { c, g }; } } catch { /* try a smaller one */ } c.width = c.height = 0;
  }
  throw new UserError("This device ran out of memory for this photo. Close other pages, or try a smaller photo.");
}
const seeThrough = (g, w, h) => { for (let y = 0; y < h; y += 512) { const n = Math.min(512, h - y), d = g.getImageData(0, y, w, n).data; for (let i = 3; i < d.length; i += 4) if (d[i] < 255) return true; } return false; };
/** The new file of a photo: only what is on the canvas after painting goes in. */
export async function make(p, name) {
  const im = await loadImage(p.file), { c, g } = fullCanvas(im, p.W, p.H), k = c.width / p.W, W = c.width, H = c.height; await tick();
  burn(g, W, H, k === 1 ? p.spots : p.spots.map((m) => ({ ...m, x: m.x * k, y: m.y * k, w: m.w * k, h: m.h * k }))); await tick();
  let type = p.type === "image/jpeg" ? p.type : p.type === "image/png" ? p.type : seeThrough(g, W, H) ? (p.type === "image/webp" ? p.type : "image/png") : p.type === "image/webp" ? p.type : "image/jpeg";
  let b = await toBlob(c, type, 0.92); if (b.type !== type) { type = seeThrough(g, W, H) ? "image/png" : "image/jpeg"; b = await toBlob(c, type, 0.92); } c.width = c.height = 0;
  return out(`${name}.${{ "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" }[type]}`, b, { of: [], note: `${num(W)} × ${num(H)} pixels${k < 1 ? `, made smaller from ${num(p.W)} × ${num(p.H)} because this device cannot hold all of it` : ""}` });
}

function mount(root) {
  let photos = [], at = 0, P = null, V = { k: 1, x: 0, y: 0 }, fit = 1, sel = null, act = null, hand = false, turn = 0, view = null, mini = null, frame, saving = false; const ptrs = new Map(), next = { oval: false, blocks: false, color: "#000000" };

  /* 1. The photos */
  const dz = dropzone({ accept: "*", multi: true, raw: true, label: "Choose photo", onfiles: add }); dz.inp.accept = "image/*"; dz.others = () => photos.map((p) => p.file);
  const odd = el("div", { role: "alert" });

  /* 2. The photo to draw on */
  const cv = el("canvas"), loupe = el("canvas.hp-loupe", { hidden: true, "aria-hidden": "true" }), drop = button("Remove", () => sel && remove(sel), ".small.hp-x", { hidden: true }), wait = el("p.hp-wait", { hidden: true }, "Opening the photo…"), stage = el("div.hp-stage", { role: "group", "aria-label": "Your photo. Tab goes to each hidden spot." }, cv, wait, drop, loupe);
  const h2 = el("h2", { tabindex: "-1" }, "2. Draw over each face or plate"), where = el("b", { role: "status" }), prev = button("Previous", () => show(at - 1)), nxt = button("Next", () => show(at + 1)), nav = el("div.hp-nav", { hidden: true }, prev, where, nxt), info = el("p.small.hp-info");
  const minus = button("−", () => zoom(1 / 1.5), ".ghost.small.hp-sq", { "aria-label": "Zoom out" }), plus = button("+", () => zoom(1.5), ".ghost.small.hp-sq", { "aria-label": "Zoom in" }), all = button("Whole photo", () => { home(); draw(); }), pan = button("Move the photo", () => { hand = !hand; draw(); }, ".ghost.small", { "aria-pressed": "false" }), back = button("Undo", undo), plain = button("Add a spot", addSpot);
  const pair = (name, k, a, b) => { const bs = [a, b].map((t, i) => button(t, () => { next[k] = !!i; if (sel && !!sel[k] !== !!i) change(() => (sel[k] = !!i)); draw(); }, ".ghost")); const leg = el("legend"); return { box: el("fieldset.hp-pair", {}, leg, el("div", {}, bs)), set: (v) => (leg.textContent = `${name} ${sel ? "this spot" : "the next spots"}`) && bs.forEach((x, i) => x.setAttribute("aria-pressed", String(i === +!!v))) }; };
  const way = pair("How to hide", "blocks", "Solid colour", "Large blocks"), form = pair("Shape of", "oval", "Box", "Oval");
  let quiet = false; const more = fields([{ id: "color", label: "The solid colour", type: "color", def: next.color }], (v) => { if (quiet) return; next.color = v.color; if (sel && sel.color !== v.color) change(() => (sel.color = v.color), "color"); draw(); });
  const same = button("Same spots on the next photo", copyOn, ".ghost", { hidden: true }), away = el("button.lnk.hp-away", { type: "button", onclick: takeOut }, "Take this photo out");
  const side = el("div.hp-side", {}, way.box, el("p.small", {}, "For number plates and papers use solid colour. Blocks can sometimes be guessed."), form.box, same, el("details.plus", {}, el("summary", {}, "More ways to adjust"), more.box), el("p.small.hp-keys", {}, "Drag a spot to move it, or a corner to change its size. With the keyboard: Tab to a spot, arrow keys move it, Shift and arrows change its size, Delete removes it."), away);
  const work = el("section.step.hp-work", { hidden: true }, h2, nav, el("div.hp-two", {}, el("div", {}, stage, el("div.tools.hp-tools", {}, minus, plus, all, pan, back, plain), info), side), el("p.note", {}, "We do not find faces for you. You choose each one. The place and time inside the photo file are removed too."));

  /* 3. Saving */
  const said = el("p.hp-said", { role: "status" }), m = meter({ stop: true }), main = button("Save photo", save, "", { disabled: true }), res = el("div.plate.out", { hidden: true });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your photos"), dz.box, odd), work, el("section.step.run", {}, said, el("p.acts", {}, main), m.box)), res);
  addEventListener("beforeunload", (e) => { if (photos.some((p) => p.dirty)) e.preventDefault(); });

  async function add(list) {
    const had = photos.length, bad = [], pdfs = []; odd.replaceChildren(); m.done();
    for (const x of list) { if (/pdf$/i.test(x.type) || /\.pdf$/i.test(x.name)) { pdfs.push(x); continue; } try { photos.push(await openPhoto(x)); } catch (e) { bad.push(e instanceof UserError ? e.message : `“${x.name}” could not be opened.`); } }
    if (bad.length) odd.append(el("p.bad", {}, bad.join(" ")));
    if (pdfs.length) odd.append(el("div.fx", {}, el("span.bad", {}, pdfs.length === 1 ? `“${pdfs[0].name}” is a PDF. This page takes photos.` : `${pdfs.length} files are PDFs. This page takes photos.`), button("Open it in Redact PDF", (e) => { e.currentTarget.disabled = true; handTo(document.documentElement.dataset.base + "redact-pdf/", [{ name: pdfs[0].name, blob: pdfs[0].file }]).catch(() => toast("This browser could not pass the file on. Open Redact PDF and add it there.")); })));
    if (!photos.length) return busy(false); if (photos.length === had) return; stale(); await show(had ? had : 0); if (!had) { const a = document.activeElement; if (!a || a === document.body || dz.box.contains(a)) h2.focus({ preventScroll: true }); }
    work.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  }
  /** Opens photo i for drawing. Only this one is held as pixels. */
  async function show(i) {
    const me = ++turn; at = clamp(i, 0, photos.length - 1); P = photos[at]; sel = act = null; hand = false; ptrs.clear(); if (view) view.width = view.height = 0; view = mini = null; work.hidden = false; wait.textContent = "Opening the photo…"; wait.hidden = false; info.textContent = `${P.name} · ${size(P.size)} · ${num(P.W)} × ${num(P.H)} pixels`; nodes(); lay(); draw();
    try { const im = await loadImage(P.file); if (me !== turn) return; const k = Math.min(1, Math.sqrt(VIEW / (P.W * P.H)), 8192 / Math.max(P.W, P.H)); view = canvasOf(im, P.W * k, P.H * k); const s = canvasOf(view, ...((q) => [P.W * q, P.H * q])(Math.min(1, 480 / Math.max(P.W, P.H)))); mini = s.getContext("2d").getImageData(0, 0, s.width, s.height); wait.hidden = true; draw(); }
    catch (e) { if (me === turn) wait.textContent = "This photo can no longer be opened. If it was moved or changed, add it again."; }
  }
  function takeOut() {
    const i = at, [p] = photos.splice(i, 1), redo = () => { photos.splice(i, 0, p); busy(true); show(i); }; stale();
    if (photos.length) { show(Math.min(i, photos.length - 1)); h2.focus({ preventScroll: true }); } else { turn++; P = sel = null; work.hidden = true; busy(false); draw(); dz.box.querySelector("button").focus(); }
    toast("The photo is taken out.", { label: "Undo", run: redo });
  }

  /* Changing spots. Each change can be undone, photo by photo. */
  const stale = () => { if (!res.hidden) { res.hidden = true; res.replaceChildren(); } };
  function note(why) { const now = Date.now(); if (!why || P.why !== why || now - P.when > 1200) { P.past.push(JSON.stringify(P.spots)); if (P.past.length > 200) P.past.shift(); } P.why = why; P.when = now; P.dirty = true; stale(); }
  function change(fn, why) { note(why && why + sel?.id); fn(); }
  function undo() { if (!P?.past.length) return; const id = sel?.id, inside = stage.contains(document.activeElement); P.spots = JSON.parse(P.past.pop()); P.why = null; P.dirty = true; stale(); sel = P.spots.find((s) => s.id === id) || null; nodes(); draw(); if (sel && inside) focus(sel); else if (back.disabled) plain.focus({ preventScroll: true }); }
  function remove(s) {
    const p = P, i = p.spots.indexOf(s), inside = stage.contains(document.activeElement); change(() => p.spots.splice(i, 1)); sel = null; nodes(); if (inside) { const n = p.spots[Math.min(i, p.spots.length - 1)]; if (n) focus(n); else plain.focus({ preventScroll: true }); } draw();
    toast("That spot is shown again.", { label: "Undo", run: () => { if (!photos.includes(p) || p.spots.some((x) => x.id === s.id)) return; if (p === P) { note(); p.spots.splice(i, 0, s); sel = s; nodes(); draw(); focus(s); } else { p.past.push(JSON.stringify(p.spots)); p.spots.splice(i, 0, s); p.dirty = true; stale(); draw(); } } });
  }
  function put(o) { const s = { id: uid(), ...next, ...o }; P.spots.push(s); sel = s; nodes(); return s; }
  function addSpot() { if (!view) return; const w = stage.clientWidth, h = stage.clientHeight, side = Math.min(w, h, P.W * V.k, P.H * V.k) * 0.3 / V.k, x = (w / 2 - V.x) / V.k - side / 2, y = (h / 2 - V.y) / V.k - side / 2, off = ((P.spots.length % 5) * 14) / V.k; note(); const s = put({ x: clamp(x + off, 0, P.W - side), y: clamp(y + off, 0, P.H - side), w: side, h: side }); draw(); focus(s); }
  function copyOn() {
    const from = P, to = photos[at + 1]; if (!to || !from.spots.length) return; const kx = to.W / from.W, ky = to.H / from.H, was = JSON.stringify(to.spots), lie = Math.abs(kx / ky - 1) > 0.02; to.past.push(was); to.why = null;
    to.spots.push(...from.spots.map((s) => ({ ...s, id: uid(), x: s.x * kx, y: s.y * ky, w: s.w * kx, h: s.h * ky }))); to.dirty = true; stale(); show(at + 1); h2.focus({ preventScroll: true }); work.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
    toast(lie ? "Copied, but this photo has another shape. Check each spot." : "Copied. Check that each spot is still in the right place.", { label: "Undo", run: () => { if (!photos.includes(to)) return; to.spots = JSON.parse(was); to.past.pop(); stale(); if (to === P) { sel = null; nodes(); } draw(); } });
  }

  /* The spots as buttons over the canvas, for the keyboard and for screen readers. Fingers and mouse go to the stage itself. */
  const els = new Map(), focus = (s) => els.get(s.id)?.focus({ preventScroll: true });
  function nodes() {
    for (const n of els.values()) n.remove(); els.clear();
    for (const s of P?.spots || []) { const n = el("button.hp-spot", { type: "button", onfocus: () => { if (sel !== s && !act) { sel = P.spots.find((x) => x.id === s.id); near(sel); draw(); } }, onkeydown: (e) => keys(e, s.id) }); els.set(s.id, n); drop.before(n); }
  }
  function keys(e, id) {
    const s = P.spots.find((x) => x.id === id), d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!s) return; sel = s;
    if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); return remove(s); }
    if (!d || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); const by = 5 / V.k, least = Math.min(12 / V.k, P.W, P.H);
    change(() => { if (e.shiftKey) { s.w = clamp(s.w + d[0] * by, least, P.W - s.x); s.h = clamp(s.h + d[1] * by, least, P.H - s.y); } else { s.x = clamp(s.x + d[0] * by, 0, P.W - s.w); s.y = clamp(s.y + d[1] * by, 0, P.H - s.h); } }, e.shiftKey ? "size" : "move"); near(s); draw();
  }
  work.addEventListener("keydown", (e) => {
    if (/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName)) return; const c = e.ctrlKey || e.metaKey;
    if (c && !e.shiftKey && e.key.toLowerCase() === "z") { e.preventDefault(); undo(); } else if (!c && !e.altKey && stage.contains(e.target)) { if (e.key === "+" || e.key === "=") zoom(1.5); else if (e.key === "-") zoom(1 / 1.5); else if (e.key === "0") { home(); draw(); } else return; e.preventDefault(); }
  });

  /* Where the photo lies on the stage: a point p of the photo is at p * V.k + V.x */
  function lay() { if (!P || !stage.clientWidth) return; const w = stage.clientWidth, most = Math.max(260, innerHeight - (innerWidth < 760 ? 330 : 310)); stage.style.height = Math.round(clamp((w * P.H) / P.W, 240, most)) + "px"; home(); }
  function home() { const w = stage.clientWidth, h = stage.clientHeight; fit = Math.min(w / P.W, h / P.H); V = { k: fit, x: 0, y: 0 }; keep(); hand = false; }
  function keep() { const w = stage.clientWidth, h = stage.clientHeight, lim = (v, n, room) => (n <= room ? (room - n) / 2 : clamp(v, room - n, 0)); V.x = lim(V.x, P.W * V.k, w); V.y = lim(V.y, P.H * V.k, h); }
  function zoom(by, x, y) { if (!P) return; if (x == null) { const c = sel && [(sel.x + sel.w / 2) * V.k + V.x, (sel.y + sel.h / 2) * V.k + V.y]; [x, y] = c || [stage.clientWidth / 2, stage.clientHeight / 2]; } const k = clamp(V.k * by, fit, Math.max(fit * 8, 4)); V = { k, x: x - ((x - V.x) / V.k) * k, y: y - ((y - V.y) / V.k) * k }; if (k <= fit * 1.001) hand = false; keep(); draw(); }
  /** Brings a spot into sight when zoomed in. */
  function near(s) { const w = stage.clientWidth, h = stage.clientHeight, a = s.x * V.k + V.x, b = s.y * V.k + V.y, sw = s.w * V.k, sh = s.h * V.k; if (a < 0 || a + sw > w) V.x += w / 2 - a - sw / 2; if (b < 0 || b + sh > h) V.y += h / 2 - b - sh / 2; keep(); }

  /* Finger, pen and mouse */
  const point = (e) => { const r = stage.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }, inPhoto = (p) => ({ x: clamp((p.x - V.x) / V.k, 0, P.W), y: clamp((p.y - V.y) / V.k, 0, P.H) });
  const boxOn = (s) => ({ x: s.x * V.k + V.x, y: s.y * V.k + V.y, w: s.w * V.k, h: s.h * V.k });
  function corner(p, reach = FINGER) { // which corner of the chosen spot lies under p; the middle of a small spot still moves it
    if (!sel) return null; const b = boxOn(sel), inX = Math.abs(p.x - b.x - b.w / 2) < b.w / 4, inY = Math.abs(p.y - b.y - b.h / 2) < b.h / 4; if (inX && inY) return null; let best = null, d = reach;
    for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const q = Math.hypot(p.x - b.x - i * b.w, p.y - b.y - j * b.h); if (q < d) { d = q; best = [i, j]; } } return best;
  }
  const under = (p) => { const q = { x: (p.x - V.x) / V.k, y: (p.y - V.y) / V.k }, on = (s) => q.x >= s.x && q.y >= s.y && q.x <= s.x + s.w && q.y <= s.y + s.h; return (sel && on(sel) && sel) || [...P.spots].reverse().find(on); };
  const pinch = () => { const [a, b] = [...ptrs.values()]; return { d: Math.max(10, Math.hypot(a.x - b.x, a.y - b.y)), x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }; };
  /** Gives up what one finger was doing, as a second one came down. */
  function cancel() { if (act?.was) Object.assign(act.s, act.was); act = null; }
  stage.addEventListener("pointerdown", (e) => {
    if (!view || e.target === drop || (e.pointerType === "mouse" && e.button > 1) || ptrs.size > 1) return; if (e.button === 1) e.preventDefault(); const p = point(e); ptrs.set(e.pointerId, p); try { stage.setPointerCapture(e.pointerId); } catch { /* already lifted */ }
    if (ptrs.size === 2) { cancel(); act = { t: "pinch", from: pinch(), V: { ...V } }; return draw(); }
    const touch = e.pointerType !== "mouse"; if (hand || e.button === 1) act = { t: "pan", p, V: { ...V } };
    else { const c = corner(p, touch ? FINGER : MOUSE), s = c ? sel : under(p); if (s) { sel = s; act = { t: c ? "size" : "move", s, was: { x: s.x, y: s.y, w: s.w, h: s.h }, p, c, touch, before: JSON.stringify(P.spots) }; } else act = { t: "new", p, a: inPhoto(p), touch }; }
    draw();
  });
  stage.addEventListener("mousedown", (e) => { if (e.target !== drop) e.preventDefault(); }); // the chosen spot keeps the keyboard
  stage.addEventListener("pointermove", (e) => {
    if (!ptrs.has(e.pointerId)) { if (e.pointerType === "mouse" && view) { const p = point(e), c = corner(p, MOUSE); stage.style.cursor = hand ? "grab" : c ? (c[0] === c[1] ? "nwse-resize" : "nesw-resize") : under(p) ? "move" : "crosshair"; } return; }
    const p = point(e); ptrs.set(e.pointerId, p); if (!act) return; const q = inPhoto(p), a = act;
    if (a.t === "pinch") { if (ptrs.size < 2) return; const n = pinch(), k = clamp((a.V.k * n.d) / a.from.d, fit, Math.max(fit * 8, 4)); V = { k, x: n.x - ((a.from.x - a.V.x) / a.V.k) * k, y: n.y - ((a.from.y - a.V.y) / a.V.k) * k }; keep(); }
    else if (a.t === "pan") { V.x = a.V.x + p.x - a.p.x; V.y = a.V.y + p.y - a.p.y; keep(); }
    else if (!a.on && Math.hypot(p.x - a.p.x, p.y - a.p.y) < (a.touch ? 6 : 3)) return;
    else {
      a.on = true; a.at = p;
      if (a.t === "move") { a.s.x = clamp(a.was.x + (p.x - a.p.x) / V.k, 0, P.W - a.was.w); a.s.y = clamp(a.was.y + (p.y - a.p.y) / V.k, 0, P.H - a.was.h); }
      else { const [ax, ay] = a.t === "new" ? [a.a.x, a.a.y] : [a.was.x + (a.c[0] ? 0 : a.was.w), a.was.y + (a.c[1] ? 0 : a.was.h)]; const r = { x: Math.min(ax, q.x), y: Math.min(ay, q.y), w: Math.abs(q.x - ax), h: Math.abs(q.y - ay) }; if (a.t === "new") a.s = { ...next, ...r }; else { const least = Math.min(8 / V.k, P.W, P.H); if (r.w >= least && r.h >= least) Object.assign(a.s, r); } }
    }
    draw();
  });
  const up = (e) => {
    if (!ptrs.delete(e.pointerId)) return; const a = act; if (a?.t === "pinch") { if (!ptrs.size) act = null; return draw(); } act = null;
    if (e.type === "pointercancel") { if (a?.was) Object.assign(a.s, a.was); }
    else if (a?.t === "new") { if (a.s && a.s.w * V.k >= 8 && a.s.h * V.k >= 8) { note(); const { x, y, w, h } = a.s; put({ x, y, w, h }); focus(sel); } else sel = null; }
    else if (a?.s) { if (a.on) { P.past.push(a.before); P.why = null; P.dirty = true; stale(); } focus(a.s); }
    draw();
  };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  // Ctrl and wheel, or two fingers on a touchpad, zoom. Once zoomed in, the wheel alone moves the photo. Else it scrolls the page.
  stage.addEventListener("wheel", (e) => { if (!view) return; if (e.ctrlKey || e.metaKey) { e.preventDefault(); const p = point(e); zoom(Math.exp(clamp(-e.deltaY, -60, 60) / 120), p.x, p.y); } else if (V.k > fit * 1.001) { const x = V.x, y = V.y; V.x -= e.shiftKey ? e.deltaY : e.deltaX; V.y -= e.shiftKey ? 0 : e.deltaY; keep(); if (V.x !== x || V.y !== y) { e.preventDefault(); draw(); } } }, { passive: false });
  let wide = 0; new ResizeObserver(() => { if (P && stage.clientWidth !== wide) { wide = stage.clientWidth; lay(); draw(); } }).observe(stage);

  /* Drawing. The saved picture is made apart, by burn(). */
  function scene(g, T, r) {
    g.setTransform(r * T.k, 0, 0, r * T.k, r * T.x, r * T.y); g.fillStyle = "#e4e7f2"; g.fillRect(0, 0, P.W, P.H); g.imageSmoothingQuality = "high"; g.drawImage(view, 0, 0, P.W, P.H);
    const l = act?.t === "new" && act.s ? [...P.spots, act.s] : P.spots;
    for (const s of [...l.filter((x) => x.blocks), ...l.filter((x) => !x.blocks)]) {
      const path = () => { g.beginPath(); if (s.oval) g.ellipse(s.x + s.w / 2, s.y + s.h / 2, s.w / 2, s.h / 2, 0, 0, 7); else g.rect(s.x, s.y, s.w, s.h); };
      if (!s.blocks) { path(); g.fillStyle = s.color; g.fill(); continue; }
      g.save(); path(); g.clip(); g.fillStyle = "#e4e7f2"; g.fillRect(s.x, s.y, s.w, s.h); const e = 0.6 / T.k; for (const b of blocksOf(s, P.W, P.H, mini.data, mini.width, mini.height, mini.width / P.W)) { g.fillStyle = `rgba(${b.c[0]},${b.c[1]},${b.c[2]},${b.c[3] / 255})`; g.fillRect(b.x, b.y, b.w + e, b.h + e); } g.restore();
    }
  }
  function rim(g, s, r) { // navy and yellow, so it shows on any photo
    const b = boxOn(s), css = getComputedStyle(root), navy = css.getPropertyValue("--navy"), sun = css.getPropertyValue("--sun"); g.setTransform(r, 0, 0, r, 0, 0);
    for (const [c, w] of [[navy, 5], [sun, 2.5]]) { g.strokeStyle = c; g.lineWidth = w; g.strokeRect(b.x, b.y, b.w, b.h); }
    if (!act || act.t === "size") for (const i of [0, 1]) for (const j of [0, 1]) { g.beginPath(); g.arc(b.x + i * b.w, b.y + j * b.h, 8, 0, 7); g.fillStyle = sun; g.fill(); g.lineWidth = 2.5; g.strokeStyle = navy; g.stroke(); }
  }
  function draw() { cancelAnimationFrame(frame); frame = requestAnimationFrame(paint); state(); }
  function paint() {
    if (!P || !stage.clientWidth) return; const w = stage.clientWidth, h = stage.clientHeight, r = Math.min(3, devicePixelRatio || 1), W = Math.round(w * r), H = Math.round(h * r); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; } const g = cv.getContext("2d"); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H);
    if (view) { scene(g, V, r); const s = act?.t === "new" ? act.s : sel; if (s) rim(g, s, r); }
    for (const s of P.spots) { const n = els.get(s.id), b = boxOn(s); if (n) Object.assign(n.style, { left: b.x + "px", top: b.y + "px", width: b.w + "px", height: b.h + "px" }); }
    drop.hidden = !view || !sel || !!act; if (!drop.hidden) { const b = boxOn(sel), dw = drop.offsetWidth, dh = drop.offsetHeight, gap = 14, below = b.y + b.h + gap + dh <= h, above = b.y - gap - dh >= 0, y = below ? b.y + b.h + gap : above ? b.y - gap - dh : clamp(b.y + b.h / 2 - dh / 2, 4, h - dh - 4); drop.style.left = clamp(below || above ? b.x + b.w / 2 - dw / 2 : b.x + b.w + gap + dw <= w ? b.x + b.w + gap : b.x - gap - dw >= 0 ? b.x - gap - dw : b.x + b.w / 2 - dw / 2, 4, w - dw - 4) + "px"; drop.style.top = y + "px"; }
    glass(w, h, r);
  }
  /** The loupe: what lies under the finger, twice as large, above it. Near the top edge it steps to the side. */
  function glass(w, h, r) {
    loupe.hidden = !(view && act?.touch && act.at && (act.t === "new" || act.t === "size")); if (loupe.hidden) return; const D = 112, p = act.at, y = p.y - D - 34, top = y >= 4 ? y : 4, x = y >= -30 ? p.x - D / 2 : p.x > w / 2 ? p.x - D - 44 : p.x + 44, k = Math.max(V.k * 2, Math.min(1, V.k * 4));
    loupe.width = loupe.height = Math.round(D * r); loupe.style.left = clamp(x, 4, w - D - 4) + "px"; loupe.style.top = top + "px"; const g = loupe.getContext("2d"), q = inPhoto(p); g.fillStyle = "#0D1B5E"; g.fillRect(0, 0, loupe.width, loupe.height); scene(g, { k, x: D / 2 - q.x * k, y: D / 2 - q.y * k }, r);
    g.setTransform(r, 0, 0, r, 0, 0); for (const [c, n] of [["#0D1B5E", 4], ["#FFD23F", 2]]) { g.strokeStyle = c; g.lineWidth = n; g.beginPath(); g.moveTo(D / 2 - 10, D / 2); g.lineTo(D / 2 + 10, D / 2); g.moveTo(D / 2, D / 2 - 10); g.lineTo(D / 2, D / 2 + 10); g.stroke(); }
  }
  function state() {
    const n = P?.spots.length || 0, sum = photos.reduce((a, p) => a + p.spots.length, 0), many = photos.length > 1, tell = (x, t) => { if (x.textContent !== t) x.textContent = t; };
    tell(said, !P ? "" : many ? `${n} hidden here, ${sum} in all ${photos.length} photos` : `${n} hidden`); tell(where, `Photo ${at + 1} of ${photos.length}, ${n}\u00a0hidden`); tell(main, many ? `Save ${photos.length} photos` : "Save photo"); main.disabled = !P || saving;
    nav.hidden = !many; prev.disabled = at < 1; nxt.disabled = at >= photos.length - 1; same.hidden = !(many && at < photos.length - 1 && n); back.disabled = !P?.past.length; const near = V.k <= fit * 1.001; minus.disabled = all.disabled = pan.disabled = near; pan.setAttribute("aria-pressed", String(hand)); stage.classList.toggle("hand", hand);
    const s = sel || next; way.set(s.blocks); form.set(s.oval); if (more.val.color !== s.color) { quiet = true; more.set("color", s.color); quiet = false; }
    P?.spots.forEach((x, i) => els.get(x.id)?.setAttribute("aria-label", `Hidden spot ${i + 1} of ${n}, ${x.oval ? "oval" : "box"}, ${x.blocks ? "large blocks" : "solid colour"}`));
  }

  const blurry = (l) => l.reduce((a, p) => a + p.spots.filter((s) => s.blocks).length, 0);
  /** Solid colour is gone for good. Of blocks we never say that: a face can still be made out in them. */
  function how(l, sum) {
    const b = blurry(l), a = sum - b, to = `in the new ${l.length > 1 ? "files" : "file"}`, tip = "can sometimes be guessed", plates = "For number plates and papers use solid colour.";
    return !b ? `${sum === 1 ? "The spot you marked is" : `The ${sum} spots you marked are`} painted over for good ${to}.` : !a ? `${sum === 1 ? "The spot you marked is" : `The ${sum} spots you marked are`} covered with large blocks ${to}. Blocks ${tip}. ${plates}` : `${plural(a, "spot")} ${a === 1 ? "is" : "are"} painted over for good ${to}. ${b} ${b === 1 ? "is" : "are"} covered with large blocks, which ${tip}. ${plates}`;
  }
  /** Every spot of blocks becomes solid. One Undo for each photo takes it back. */
  function solid(l) { for (const p of l) if (p.spots.some((s) => s.blocks)) { p.past.push(JSON.stringify(p.spots)); for (const s of p.spots) s.blocks = false; p.why = null; p.dirty = true; } next.blocks = false; draw(); }

  /** Makes the new files first, then shows exactly those for a last look. Nothing is saved before that. */
  async function save() {
    if (saving) return; const l = [...photos], sum = l.reduce((a, p) => a + p.spots.length, 0); if (!sum) { m.fail(new UserError("Nothing is hidden yet. Draw over a face or a plate first."), false); return; } saving = true; state(); stale(); work.inert = true;
    try {
      const outs = []; for (const [i, p] of l.entries()) { m.set((i + 0.4) / l.length, l.length > 1 ? `Hiding, photo ${i + 1} of ${l.length}` : "Hiding"); await tick(); try { outs.push(await make(p, l.length > 1 ? `photo-${i + 1}-hidden` : "photo-hidden")); } catch (e) { throw e instanceof UserError && l.length > 1 ? new UserError(`Photo ${i + 1}: ${e.message}`) : e; } }
      m.done(); work.inert = false; const go = await look(l, outs); if (go === "solid") { solid(l); saving = false; return await save(); } if (go !== true) { if (typeof go === "number") await show(go); return; }
      for (const p of l) p.dirty = false; const small = outs.some((o) => /made smaller/.test(o.note));
      results(res, outs, { did: `Hid ${plural(sum, "spot")}`, zip: "photos-hidden", note: `${how(l, sum)} Place, time and camera details were not carried over, and the new name is plain because names often hold a date. Your old ${l.length > 1 ? "photos on this device are" : "photo on this device is"} not changed, so share the new ${l.length > 1 ? "ones" : "one"}.${small ? " Some detail was lost because this device could not hold the full size." : ""}` });
      if (blurry(l)) res.querySelector(".acts")?.after(el("p.acts", {}, button("Make all solid", () => { solid(l); save(); })));
      [...res.querySelectorAll(".acts .btn")].find((b) => /^Download/.test(b.textContent))?.click();
    } catch (e) { m.fail(e, false); } finally { saving = false; work.inert = false; state(); }
  }
  /** "Look once more": the new files themselves, at full size. Gives true to save, a number to go back to that photo. */
  async function look(l, outs) {
    let i = 0, whole = false, jump = null, all = false; const urls = outs.map((o) => URL.createObjectURL(o.blob)), im = el("img", { alt: "The new photo, with your spots hidden" }), pane = el("div.hp-big", { tabindex: "0", role: "region", "aria-label": "The new photo. Scroll to look around." }, im), many = l.length > 1, bare = l.map((p, n) => (p.spots.length ? 0 : n + 1)).filter(Boolean);
    const name = el("b", { role: "status" }), a = button("Previous", () => put(i - 1)), b = button("Next", () => put(i + 1)), full = button("", () => { whole = !whole; place(); });
    const place = () => { full.textContent = whole ? "Full size" : "Whole photo"; pane.classList.toggle("whole", whole); im.style.width = whole ? "" : im.naturalWidth / (devicePixelRatio || 1) + "px"; if (!whole) { pane.scrollLeft = (pane.scrollWidth - pane.clientWidth) / 2; pane.scrollTop = (pane.scrollHeight - pane.clientHeight) / 2; } };
    const put = (n) => { i = clamp(n, 0, l.length - 1); name.textContent = `Photo ${i + 1} of ${l.length}, ${l[i].spots.length}\u00a0hidden`; a.disabled = !i; b.disabled = i === l.length - 1; im.onload = place; im.src = urls[i]; };
    const body = el("div.hp-look", {}, el("p", {}, "Faces and numbers also hide in mirrors, windows, name boards and screens. Look at all of it before you share."), bare.length > 0 && el("p.bad", {}, `Nothing is hidden on ${bare.length === 1 ? "photo" : "photos"} ${bare.slice(0, 12).join(", ")}${bare.length > 12 ? " and more" : ""}.`), blurry(l) > 0 && el("p", {}, "Blocks can sometimes be guessed. ", button("Make all solid", (e) => { all = true; e.currentTarget.closest("form").querySelector(".acts .btn").click(); }, ".ghost.small")), many && el("div.hp-nav", {}, a, name, b), el("div.hp-full", {}, full), pane); put(bare.length && many ? bare[0] - 1 : 0);
    const go = await dialog("Look once more", body, [{ label: many ? `Save ${l.length} photos` : "Save photo", value: () => true }, { label: "Hide more", ghost: true, value: () => ((jump = i), "back") }]); im.onload = null; for (const u of urls) URL.revokeObjectURL(u); return all ? "solid" : go === true ? true : jump;
  }
  return { take: dz.take };
}
export default { "hide-in-photo": { mount } };
