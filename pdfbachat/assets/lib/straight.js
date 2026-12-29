// Crop and straighten a picture: a frame with handles, a level from -15 to 15 degrees, quarter turns and fixed shapes. Several pictures can share one shape.
// The picture turns about its middle. The frame never reaches past its edge, so no empty corners are saved.
import { el, out, stem, size, plural, loadImage, toBlob, tick, UserError } from "./core.js";
import { dropzone, meter, busy, results, toast, handTo, trackLate, asWords } from "./ui.js";

const VIEW = 1400, PAD = 25, MOST = 15, SMALL = 600, clamp = (v, a, b) => Math.min(b, Math.max(a, v)), px = (w, h) => `${w} × ${h}`;
const SHAPES = [["free", "Free"], ["square", "Square", 1], ["4:5", "4:5", 0.8], ["16:9", "16:9", 16 / 9], ["photo", "Like the photo"]];

/* ---------- Where the frame is ---------- */
// p: {W, H, turn: 0..3, lev: degrees, u, v: middle of the frame on the turned picture, from its middle, a, b: half its width and height as wished, big: as large as the shape allows, shape, swap}
// On the screen the frame stands straight and the picture is turned by lev. spot() is that frame: {x, y: its middle, a, b}, in pixels of the picture.
const dims = (p) => (p.turn % 2 ? [p.H, p.W] : [p.W, p.H]), rad = (p) => (p.lev * Math.PI) / 180;
export const fresh = (W, H) => ({ W, H, turn: 0, lev: 0, u: 0, v: 0, a: W / 2, b: H / 2, big: true, shape: "free", swap: false });
const keep = (p) => { const { W, H, turn, lev, u, v, a, b, big, shape, swap } = p; return { W, H, turn, lev, u, v, a, b, big, shape, swap }; };
/** Room on each side of the middle. A tilted picture has soft edges, so one pixel is left out there. */
const room = (p) => dims(p).map((n) => Math.max(n / 2 - (p.lev ? 1 : 0), 0.5));
const onPic = (p, x, y) => { const r = rad(p), c = Math.cos(r), s = Math.sin(r); return [x * c + y * s, y * c - x * s]; };
export function spot(p) {
  const [mx, my] = room(p), r = rad(p), c = Math.cos(r), s = Math.sin(r), q = Math.abs(s), k = Math.min(1, mx / (p.a * c + p.b * q), my / (p.a * q + p.b * c)), a = p.a * k, b = p.b * k;
  const ex = Math.max(0, mx - a * c - b * q), ey = Math.max(0, my - a * q - b * c), u = clamp(p.u, -ex, ex), v = clamp(p.v, -ey, ey);
  return { x: u * c - v * s, y: u * s + v * c, a, b };
}
export function inside(p, f) { const [mx, my] = room(p), r = rad(p), c = Math.cos(r), q = Math.abs(Math.sin(r)), [u, v] = onPic(p, f.x, f.y); return Math.abs(u) + f.a * c + f.b * q <= mx + 1e-6 && Math.abs(v) + f.a * q + f.b * c <= my + 1e-6; }
const ratio = (p) => { if (p.shape === "free") return 0; if (p.shape === "photo") { const [w, h] = dims(p); return w / h; } const r = SHAPES.find((s) => s[0] === p.shape)[2]; return p.swap ? 1 / r : r; };
/** Moves the middle of the frame. The size stays. */
export function move(p, f, dx, dy) { [p.u, p.v] = onPic(p, f.x + dx, f.y + dy); const n = spot(p); [p.u, p.v] = onPic(p, n.x, n.y); }
/** Furthest value from a (which is fine) towards b that is still fine. */
const reach = (a, b, ok) => { if (ok(b)) return b; for (let i = 0; i < 30; i++) { const m = (a + b) / 2; if (ok(m)) a = m; else b = m; } return a; };
/** Drags a corner (hx, hy = -1 or 1) or a side (the other one 0) of f by dx, dy. The other side stays where it is. */
export function resize(p, f, hx, hy, dx, dy) {
  const r = ratio(p), least = Math.min(16, p.W, p.H, f.a * 2, f.b * 2), box = (w, h) => ({ a: w / 2, b: h / 2, x: f.x + hx * (w / 2 - f.a), y: f.y + hy * (h / 2 - f.b) }), ok = (w, h) => inside(p, box(w, h)); let w = f.a * 2, h = f.b * 2;
  if (r) { const x = w + hx * dx, y = (h + hy * dy) * r, to = Math.max(Math.abs(x - w) > Math.abs(y - w) ? x : y, least * Math.max(1, r)); w = reach(w, to, (n) => ok(n, n / r)); h = w / r; }
  else { if (hx) w = reach(w, Math.max(least, w + hx * dx), (n) => ok(n, h)); if (hy) h = reach(h, Math.max(least, h + hy * dy), (n) => ok(w, n)); if (!p.lev) { const ow = w, oh = h; w = Math.round(w); h = Math.round(h); if (!ok(w, h)) { w = ow; h = oh; } } }
  const n = box(w, h); [p.u, p.v] = onPic(p, n.x, n.y); p.a = n.a; p.b = n.b; p.big = false;
}
/** A new shape: as large as it can be, or about as large as the frame was if that was set by hand. */
export function reshape(p, shape, swap = false) {
  p.shape = shape; p.swap = swap; const [w, h] = dims(p), r = ratio(p) || (p.big ? w / h : 0); if (!r) return;
  if (p.big) { p.a = Math.min(w, h * r) / 2; p.b = p.a / r; } else { const a = Math.sqrt(p.a * p.b * r), k = Math.min(1, w / 2 / a, h / 2 / (a / r)); p.a = a * k; p.b = (a * k) / r; }
}
export function quarter(p) { [p.u, p.v] = [-p.v, p.u]; [p.a, p.b] = [p.b, p.a]; p.turn = (p.turn + 1) % 4; if (p.shape !== "free") reshape(p, p.shape, p.swap); }
/** The frame in whole pixels. A straight picture is cut exactly on its pixels, so nothing is blurred. */
export function cut(p) {
  const f = spot(p); if (p.lev) return { ...f, w: Math.max(1, Math.floor(f.a * 2 + 1e-6)), h: Math.max(1, Math.floor(f.b * 2 + 1e-6)) };
  const [W, H] = dims(p), w = clamp(Math.round(f.a * 2), 1, W), h = clamp(Math.round(f.b * 2), 1, H); return { ...f, w, h, l: clamp(Math.round(f.x - f.a + W / 2), 0, W - w), t: clamp(Math.round(f.y - f.b + H / 2), 0, H - h) };
}

/* ---------- Is it slightly off level? ---------- */
/** Looks for one long straight edge, such as a skyline, a shelf or the side of a box. -> degrees to turn it by, or 0 when there is none that is clear. */
export function tilt(view) {
  const k = Math.min(1, 480 / Math.max(view.width, view.height)), W = Math.round(view.width * k), H = Math.round(view.height * k); if (W < 60 || H < 60) return 0;
  const c = el("canvas"); c.width = W; c.height = H; const g = c.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, W, H); g.imageSmoothingQuality = "high"; g.drawImage(view, 0, 0, W, H);
  const d = g.getImageData(0, 0, W, H).data, l = new Float32Array(W * H), near = 0.27, fam = [[], []]; for (let i = 0; i < l.length; i++) l[i] = d[i * 4] * 0.3 + d[i * 4 + 1] * 0.59 + d[i * 4 + 2] * 0.11;
  for (let y = 2; y < H - 2; y++) for (let x = 2; x < W - 2; x++) {
    const i = y * W + x, gx = l[i - W + 1] + 2 * l[i + 1] + l[i + W + 1] - l[i - W - 1] - 2 * l[i - 1] - l[i + W - 1], gy = l[i + W - 1] + 2 * l[i + W] + l[i + W + 1] - l[i - W - 1] - 2 * l[i - W] - l[i - W + 1];
    if (gx * gx + gy * gy < 3600) continue; if (Math.abs(gx) < near * Math.abs(gy)) fam[0].push([x, y, -gx / gy]); else if (Math.abs(gy) < near * Math.abs(gx)) fam[1].push([-y, x, gy / gx]); // the second kind is laid on its side, so both are nearly flat lines
  }
  const best = fam.map((pts, n) => {
    const long = n ? H : W, off = n ? H : 0, wide = Math.ceil((W + H) * 1.3), top = { len: 0, t: 0, r: 0 }; let flat = 0;
    for (let t = -12; t <= 12; t += 0.25) {
      const a = (t * Math.PI) / 180, s = Math.sin(a), q = Math.cos(a), bins = new Uint16Array(wide); let m = 0, at = 0;
      for (const [x, y, sl] of pts) { if (Math.abs(sl - s) > 0.06) continue; const r = Math.round(y * q - x * s + H * 0.25), v = ++bins[r]; if (v > m) { m = v; at = r; } }
      m /= long; if (Math.abs(t) <= 0.5) flat = Math.max(flat, m); if (m > top.len) Object.assign(top, { len: m, t, r: at - H * 0.25 });
    }
    // A straight line through the points of the best one, for a closer angle. It must run over a good part of the picture, not sit in one spot.
    const a = (top.t * Math.PI) / 180, s = Math.sin(a), q = Math.cos(a), on = pts.filter(([x, y, sl]) => Math.abs(sl - s) <= 0.06 && Math.abs(y * q - x * s - top.r) <= 1.6), cols = new Set(on.map((o) => o[0])).size / long; if (on.length < 20) return null;
    let mx = 0, my = 0, xy = 0, xx = 0; for (const [x, y] of on) { mx += x; my += y; } mx /= on.length; my /= on.length; for (const [x, y] of on) { xy += (x - mx) * (y - my); xx += (x - mx) ** 2; }
    return cols < 0.4 || flat > top.len * 0.75 ? { flat: flat > 0.3, len: 0 } : { len: cols, deg: (Math.atan(xy / xx) * 180) / Math.PI };
  });
  // One long edge that is level already, or two that do not agree, say nothing about the camera.
  if (best.some((b) => b?.flat)) return 0; const [m, o] = best.filter((b) => b?.len).sort((a, b) => b.len - a.len); if (!m || (o && Math.abs(o.deg - m.deg) > 1.5)) return 0;
  const r = -Math.round(m.deg * 10) / 10; return Math.abs(r) >= 0.5 && Math.abs(r) <= 10 ? r : 0;
}

/* ---------- Opening and saving ---------- */
async function kindOf(file) {
  const b = new Uint8Array(await file.slice(0, 16).arrayBuffer()), s = String.fromCharCode(...b);
  return b[0] === 0xff && b[1] === 0xd8 ? "jpg" : s.startsWith("\x89PNG") ? "png" : s.startsWith("RIFF") && s.slice(8, 12) === "WEBP" ? "webp" : s.startsWith("GIF8") ? "gif" : /svg|bmp/i.test(file.type + file.name) ? "png2" : "other";
}
/** Turned upright by its own rotation tag, as every browser does now. */
async function read(f) {
  try { const im = await loadImage(f.file); return { im, W: im.naturalWidth || 1000, H: im.naturalHeight || 1000 }; } catch {
    throw new UserError(/hei[cf]/i.test(f.type + f.name) ? `This browser cannot read “${f.name}”. HEIC photos open in Safari. iPhones can save photos as JPG instead: look under Settings, Camera, Formats.` : `“${f.name}” could not be opened. It is damaged or is not a picture this browser can read.`);
  }
}
function viewOf({ im, W, H }) { const k = Math.min(1, VIEW / Math.max(W, H)), c = el("canvas"); c.width = Math.max(1, Math.round(W * k)); c.height = Math.max(1, Math.round(H * k)); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, c.width, c.height); return c; }
/** An empty canvas that really works. Phones refuse large ones without saying so. */
function sheet(w, h) {
  for (const most of [1e8, 5e7, 1.6e7]) { const k = Math.min(1, Math.sqrt(most / (w * h))), c = el("canvas"); c.width = Math.max(1, Math.floor(w * k)); c.height = Math.max(1, Math.floor(h * k)); if (k === 1) { c.width = w; c.height = h; } const g = c.getContext("2d"); if (!g) continue; g.fillStyle = "#000"; g.fillRect(c.width - 1, c.height - 1, 1, 1); let ok = false; try { ok = g.getImageData(c.width - 1, c.height - 1, 1, 1).data[3] === 255; } catch { /* too large */ } if (!ok) { c.width = c.height = 0; continue; } g.clearRect(0, 0, c.width, c.height); return { c, g, k: c.width / w }; }
  throw new UserError("This device does not have enough memory for a picture of this size. Close other tabs, or choose a smaller part.");
}
async function make(p) {
  const { im } = await read(p.f), o = cut(p), t = p.kind, moving = (t === "gif" || t === "webp") && (await moves(p.f.file)), notes = [], { c, g, k } = sheet(o.w, o.h), white = () => { g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "destination-over"; g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.restore(); };
  g.scale(k, k); g.imageSmoothingQuality = "high";
  if (p.lev) { g.translate(o.w / 2 - o.x, o.h / 2 - o.y); g.rotate(rad(p) + (p.turn * Math.PI) / 2); g.drawImage(im, -p.W / 2, -p.H / 2, p.W, p.H); }
  else { g.imageSmoothingEnabled = k < 1; g.translate(-o.l, -o.t); g.transform(...[[1, 0, 0, 1, 0, 0], [0, 1, -1, 0, p.H, 0], [-1, 0, 0, -1, p.W, p.H], [0, -1, 1, 0, 0, p.W]][p.turn]); g.drawImage(im, 0, 0, p.W, p.H); }
  await tick(); let ext = { jpg: "jpg", webp: "webp", other: "jpg" }[t] || "png", b;
  if (ext === "webp") { b = await toBlob(c, "image/webp", 0.95); if (b.type !== "image/webp") { ext = "png"; notes.push("This browser cannot write WebP, so it was saved as PNG."); } }
  if (ext === "jpg") { white(); b = await toBlob(c, "image/jpeg", 0.95); } else if (ext === "png" && b?.type !== "image/png") b = await toBlob(c, "image/png");
  const w = c.width, h = c.height; c.width = c.height = 0;
  if (k < 1) notes.push(`This browser cannot save ${px(o.w, o.h)} in one piece, so it was made smaller: ${px(w, h)}.`); if (moving) notes.push("It was a moving picture. Only one still picture was saved."); if (t === "other") notes.push("It was saved as JPG, which opens almost everywhere.");
  return { ...out(`${stem(p.f.name)}-cropped.${ext}`, b, { note: px(w, h) }), of: [p.f.file], w, h, notes };
}
/** More than one frame in a GIF or a WebP. */
async function moves(file) { const b = new Uint8Array(await file.arrayBuffer()); let n = 0; if (b[0] === 0x52) return String.fromCharCode(...b.subarray(12, 16)) === "VP8X" && !!(b[20] & 2); for (let i = 0; i < b.length - 3 && n < 2; i++) if (b[i] === 0x21 && b[i + 1] === 0xf9 && b[i + 2] === 4) n++; return n > 1; }

/* ---------- The page ---------- */
const HANDLES = [[-1, -1, "Top left corner"], [1, -1, "Top right corner"], [1, 1, "Bottom right corner"], [-1, 1, "Bottom left corner"], [0, -1, "Top side"], [1, 0, "Right side"], [0, 1, "Bottom side"], [-1, 0, "Left side"]];
function mount(root) {
  let all = [], cur = null, working = false, k = 1, ox = 0, oy = 0, grid = false, lens = null, raf, gridT, lensT, sayT, wheel = false;
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), bt = (t, f, at = {}) => el("button.btn.ghost.small", { type: "button", onclick: f, ...at }, t), ib = (t, n, f) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: f }, t);
  const dz = dropzone({ accept: "image/*,.heic,.heif", multi: true, label: "Choose pictures", raw: true, onfiles: add }); dz.others = () => all.map((p) => p.f.file);
  /* The picture and its frame */
  const cv = el("canvas", { "aria-hidden": "true" }), say = el("span.vh", { role: "status" }), body = el("div.cs-body", { tabindex: "0", role: "group", "aria-roledescription": "frame", "aria-label": "Frame. Arrow keys move it by 1, with Shift by 10." });
  const knobs = HANDLES.map(([hx, hy, name]) => { const b = el("button.cs-h", { type: "button", "aria-label": `${name}. Arrow keys move it by 1, with Shift by 10.` }); b.style.cursor = !hx ? "ns-resize" : !hy ? "ew-resize" : hx === hy ? "nwse-resize" : "nesw-resize"; b.h = [hx, hy]; return b; });
  const stage = el("div.cs-stage", { dir: "ltr" }, cv, body, knobs);
  for (const n of [body, ...knobs]) {
    let from = null; const act = (f, dx, dy) => (n.h ? resize(cur, f, n.h[0], n.h[1], dx, dy) : move(cur, f, dx, dy));
    n.onpointerdown = (e) => { if (e.button || !cur || working || !e.isPrimary) return; n.setPointerCapture(e.pointerId); from = { x: e.clientX, y: e.clientY, f: spot(cur), k, touch: e.pointerType !== "mouse" }; if (n.h && from.touch) { lens = { h: n.h, at: [e.clientX, e.clientY] }; clearTimeout(lensT); draw(); } };
    n.onpointermove = (e) => { if (!from) return; if (lens && n.h) lens.at = [e.clientX, e.clientY]; act(from.f, (e.clientX - from.x) / from.k, (e.clientY - from.y) / from.k); touch(); };
    n.onpointerup = n.onpointercancel = n.onlostpointercapture = () => { if (!from) return; from = null; lens = null; draw(); };
    // One pixel is hard to see on a large photo, so the keys bring the round glass too.
    n.onkeydown = (e) => { const s = e.shiftKey ? 10 : 1, d = { ArrowLeft: [-s, 0], ArrowRight: [s, 0], ArrowUp: [0, -s], ArrowDown: [0, s] }[e.key]; if (!d || !cur || working || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); act(spot(cur), ...d); if (n.h) { lens = { h: n.h, keys: true }; clearTimeout(lensT); lensT = setTimeout(() => { lens = null; draw(); }, 1500); } touch(); };
    n.onblur = () => { if (lens?.keys) { lens = null; draw(); } };
  }
  /* The tools */
  const deg = el("output"), lev = el("input", { type: "range", min: String(-MOST), max: String(MOST), step: "0.1", id: "cs-level", list: null });
  const showGrid = () => { grid = true; clearTimeout(gridT); gridT = setTimeout(() => { if (wheel) return showGrid(); grid = false; draw(); }, 700); }, level = (v) => { cur.lev = clamp(Math.round(v * 10) / 10, -MOST, MOST); showGrid(); touch(); };
  lev.oninput = () => { if (!cur) return; const v = +lev.value; level(wheel && Math.abs(v) < 0.6 ? 0 : v); };
  lev.onpointerdown = () => { wheel = true; }; lev.onpointerup = lev.onpointercancel = lev.onchange = () => { wheel = false; };
  const tip = bt("", () => { level(cur.tip); lev.focus({ preventScroll: true }); toast(`Levelled by ${Math.abs(cur.lev)} degrees.`, { label: "Undo", run: () => level(0) }); });
  const shapes = SHAPES.map(([id, name]) => bt(name, () => { reshape(cur, id); touch(); })), swap = bt("Swap sides", () => { reshape(cur, cur.shape, !cur.swap); touch(); }, { title: "Swap width and height" });
  const forAll = bt("", () => { const was = all.map(keep), { shape, swap: s } = cur; for (const p of all) if (p !== cur) reshape(p, shape, s); touch(); toast(`All ${all.length} have this shape now. Each keeps its own place.`, { label: "Undo", run: () => { all.forEach((p, i) => was[i] && Object.assign(p, was[i])); touch(); } }); });
  const whole = bt("Whole picture", () => { const p = cur, was = keep(p); Object.assign(p, fresh(p.W, p.H)); touch(); toast("The whole picture is back.", { label: "Undo", run: () => { Object.assign(p, was); touch(); } }); });
  /* Going through several */
  const prev = bt("Previous", () => go(-1)), next = bt("Next", () => go(1)), count = el("b"), name = el("span.small.cs-name"), drop = ib("×", "Remove this picture", () => { const i = all.indexOf(cur); all.splice(i, 1); res.hidden = true; show(all[Math.min(i, all.length - 1)] || null); });
  const nav = el("div.cs-nav", {}, prev, count, next, name, drop), work = el("section.step", { hidden: true }, el("h2", {}, "2. Crop and level"), nav, stage, say,
    el("div.cs-tools", {}, el("div.cs-lev", {}, el("label", { for: "cs-level" }, "Level ", deg), el("div.cs-row", { dir: "ltr" }, ib("−", "Tilt left by half a degree", () => level(cur.lev - 0.5)), lev, ib("+", "Tilt right by half a degree", () => level(cur.lev + 0.5)), bt("Turn", () => { quarter(cur); touch(); }, { "aria-label": "Turn a quarter to the right" })), tip),
      el("div.cs-shape", { role: "group", "aria-label": "Shape" }, el("span.cs-l", {}, "Shape"), el("div.cs-row.cs-wrap", {}, shapes, swap)), el("div.cs-row.cs-wrap", {}, whole, forAll)));
  const save = el("button.btn", { type: "button", onclick: run }), dim = el("p.cs-size"), end = el("section.step.run", { hidden: true }, el("p.acts", {}, save), dim, m.box);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your pictures"), dz.box), work, end), res);
  trackLate(res, work, () => asWords(all.map((p) => [p.f.name, keep(p)])));
  new ResizeObserver(() => draw()).observe(stage);

  for (const t of ["pointerdown", "keydown"]) root.addEventListener(t, () => toast.off?.()); // the message about the last change goes at the next one
  function touch() { draw(); text(); }
  function text() {
    const p = cur; if (!p) return; const o = cut(p), few = Math.max(o.w, o.h) < SMALL, n = all.length, i = all.indexOf(p);
    deg.textContent = `${p.lev > 0 ? "+" : p.lev < 0 ? "−" : ""}${Math.abs(p.lev)}°`; if (+lev.value !== p.lev) lev.value = p.lev; lev.setAttribute("aria-valuetext", p.lev ? `${Math.abs(p.lev)} degrees to the ${p.lev > 0 ? "right" : "left"}` : "Not tilted");
    tip.hidden = !p.tip || p.lev !== 0; tip.textContent = `Level it, ${Math.abs(p.tip)} ${Math.abs(p.tip) === 1 ? "degree" : "degrees"}`;
    shapes.forEach((b, j) => b.setAttribute("aria-pressed", p.shape === SHAPES[j][0])); swap.hidden = !/:/.test(p.shape); swap.setAttribute("aria-pressed", p.swap); for (const [j, t] of [[2, "4:5"], [3, "16:9"]]) shapes[j].textContent = p.swap && p.shape === t ? t.split(":").reverse().join(":") : t;
    forAll.hidden = n < 2; forAll.textContent = n === 2 ? "Use this shape for both" : `Use this shape for all ${n}`; nav.classList.toggle("one", n < 2); count.textContent = `${i + 1} of ${n}`; prev.disabled = !i; next.disabled = i === n - 1; name.textContent = `${p.f.name} · ${size(p.f.size)} · ${px(p.W, p.H)}`;
    whole.disabled = p.big && !p.lev && !p.turn && p.shape === "free"; save.textContent = n > 1 ? `Save ${n} pictures` : "Save picture"; dim.textContent = (few ? `This part is small, ${px(o.w, o.h)}. It will look unclear when printed.` : (n > 1 ? "This one: " : "") + px(o.w, o.h));
    clearTimeout(sayT); sayT = setTimeout(() => { say.textContent = dim.textContent; }, 700);
  }
  function draw() { cancelAnimationFrame(raf); raf = requestAnimationFrame(paint); }
  /** The picture with the frame on it, when (0, 0) of the picture's middle is at x, y and one pixel is s wide. */
  function picture(g, x, y, s, f, w, h, back) {
    const p = cur; g.save(); g.translate(x, y); g.rotate(rad(p) + (p.turn * Math.PI) / 2); const W = p.W * s, H = p.H * s;
    if (p.kind !== "jpg") { g.fillStyle = back; g.fillRect(-W / 2, -H / 2, W, H); } g.imageSmoothingQuality = "high"; g.drawImage(p.view, -W / 2, -H / 2, W, H); g.restore();
    const l = x + (f.x - f.a) * s, t = y + (f.y - f.b) * s, fw = f.a * 2 * s, fh = f.b * 2 * s; g.globalAlpha = 0.66; g.fillStyle = "#0B1238"; g.beginPath(); g.rect(0, 0, w, h); g.rect(l, t, fw, fh); g.fill("evenodd"); g.globalAlpha = 1;
    g.lineWidth = 3.5; g.strokeStyle = "rgba(11,18,56,.6)"; g.strokeRect(l, t, fw, fh); g.lineWidth = 1.5; g.strokeStyle = "#fff"; g.strokeRect(l, t, fw, fh); return [l, t, fw, fh];
  }
  function paint() {
    const p = cur, w = stage.clientWidth, h = stage.clientHeight, r = Math.min(3, devicePixelRatio || 1); if (!p?.view || !w) return;
    const [W, H] = dims(p), a = Math.abs(rad(p)), bw = W * Math.cos(a) + H * Math.sin(a), bh = W * Math.sin(a) + H * Math.cos(a), f = spot(p); k = Math.min((w - PAD * 2) / bw, (h - PAD * 2) / bh); ox = w / 2; oy = h / 2;
    if (cv.width !== Math.round(w * r) || cv.height !== Math.round(h * r)) { cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    const g = cv.getContext("2d"); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h);
    if (!paint.back) { const c = el("canvas"); c.width = c.height = 16; const q = c.getContext("2d"); q.fillStyle = "#fff"; q.fillRect(0, 0, 16, 16); q.fillStyle = "#D5D9E6"; q.fillRect(0, 0, 8, 8); q.fillRect(8, 8, 8, 8); paint.back = g.createPattern(c, "repeat"); }
    const [l, t, fw, fh] = picture(g, ox, oy, k, f, w, h, paint.back);
    if (grid) { g.lineWidth = 1; for (const [c, n] of [["rgba(11,18,56,.55)", 1], ["rgba(255,255,255,.85)", 0]]) { g.strokeStyle = c; g.beginPath(); for (let i = 1; i < 6; i++) { const x = Math.round(l + (fw * i) / 6) + 0.5 + n, y = Math.round(t + (fh * i) / 6) + 0.5 + n; g.moveTo(x, t); g.lineTo(x, t + fh); g.moveTo(l, y); g.lineTo(l + fw, y); } g.stroke(); } }
    // Corners and sides to take hold of. In a small frame their touch areas move outwards, so the middle stays free.
    const arm = Math.min(24, fw / 3, fh / 3), sides = p.shape === "free", push = (n) => clamp((104 - n) / 2, 0, 22), px2 = push(fw), py2 = push(fh); g.lineCap = "round"; g.lineJoin = "round";
    for (const [c, n] of [["#0B1238", 9], ["#fff", 5]]) { g.strokeStyle = c; g.lineWidth = n; g.beginPath(); for (const [hx, hy] of HANDLES) { const x = l + (fw * (hx + 1)) / 2, y = t + (fh * (hy + 1)) / 2; if (hx && hy) { g.moveTo(x - hx * arm, y); g.lineTo(x, y); g.lineTo(x, y - hy * arm); } else if (sides && (hx ? fh : fw) > 100) { g.moveTo(x - (hy ? 9 : 0), y - (hx ? 9 : 0)); g.lineTo(x + (hy ? 9 : 0), y + (hx ? 9 : 0)); } } g.stroke(); }
    for (const b of knobs) { const [hx, hy] = b.h, corner = hx && hy; b.hidden = !corner && (!sides || (hx ? fh : fw) <= 100); b.style.left = clamp(l + (fw * (hx + 1)) / 2 + hx * px2, 22, w - 22) + "px"; b.style.top = clamp(t + (fh * (hy + 1)) / 2 + hy * py2, 22, h - 22) + "px"; }
    Object.assign(body.style, { left: l + "px", top: t + "px", width: fw + "px", height: fh + "px" }); const full = p.big && !p.lev && /free|photo/.test(p.shape); body.classList.toggle("full", full);
    if (lens) glass(g, f, w, h, l, t, fw, fh);
  }
  /** The part under the finger, larger and beside it. */
  function glass(g, f, w, h, l, t, fw, fh) {
    const R = 48, [hx, hy] = lens.h, x = l + (fw * (hx + 1)) / 2, y = t + (fh * (hy + 1)) / 2, s = lens.keys ? k * clamp(4 / k, 3, 12) : k * 3; let gx = x, gy = y - 96;
    if (lens.at) { const b = stage.getBoundingClientRect(); gx = lens.at[0] - b.left; gy = lens.at[1] - b.top - 96; } if (gy < R + 4) { gy = clamp(gy, R + 4, h); gx += gx > w / 2 ? -100 : 100; } gx = clamp(gx, R + 4, w - R - 4); gy = clamp(gy, R + 4, h - R - 4);
    g.save(); g.beginPath(); g.arc(gx, gy, R, 0, 7); g.fillStyle = "#0B1238"; g.fill(); g.clip(); picture(g, gx - (f.x + hx * f.a) * s, gy - (f.y + hy * f.b) * s, s, f, w, h, paint.back); g.restore(); g.beginPath(); g.arc(gx, gy, R, 0, 7); g.lineWidth = 6; g.strokeStyle = "#0B1238"; g.stroke(); g.lineWidth = 3; g.strokeStyle = "#fff"; g.stroke();
  }

  const lock = (on) => { working = on; work.inert = dz.box.inert = on; save.disabled = on; };
  async function show(p) {
    cur = p; lens = null; grid = false; work.hidden = end.hidden = !p; busy(!!p); if (!p) return; text(); if (p.view) return draw();
    cv.getContext("2d").clearRect(0, 0, cv.width, cv.height);
    try { const v = viewOf(await read(p.f)); p.view = v; if (p.tip == null) p.tip = tilt(v); } catch (e) { m.fail(e); }
    // Only a few are kept large, so many photos do not fill the memory.
    const l = all.filter((x) => x.view && x !== cur); for (const x of l.slice(0, Math.max(0, l.length - 4))) x.view = null; if (p === cur) touch();
  }
  function go(d) { const n = all[all.indexOf(cur) + d]; if (!n) return; show(n); const b = d > 0 ? next : prev; if (b.disabled) (d > 0 ? prev : next).focus({ preventScroll: true }); }
  async function add(fs) {
    if (working) return; res.hidden = true; res.replaceChildren(); const bad = [], had = all.length, start = !cur; let first; end.hidden = false; lock(true); if (!cur) { save.textContent = "Save picture"; dim.textContent = ""; }
    try {
      for (const [i, f] of fs.entries()) { m.set(i / fs.length, fs.length > 1 ? `Opening ${i + 1} of ${fs.length}…` : "Opening the picture…"); await tick(); try { const r = await read(f), p = { ...fresh(r.W, r.H), f, kind: await kindOf(f.file), tip: null, view: null }; if (!first) { first = p; p.view = viewOf(r); p.tip = tilt(p.view); } all.push(p); } catch (e) { bad.push(e); } }
      m.done();
    } catch (e) { m.fail(e, false, { say: `Stopped. ${plural(all.length - had, "picture")} opened.` }); }
    lock(false); await show(first || cur); if (start && cur) work.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); if (bad.length) { end.hidden = false; save.disabled = !cur; m.fail(bad.length === 1 ? bad[0] : new UserError(bad.map((e) => e.message).slice(0, 3).join(" ") + (bad.length > 3 ? ` ${bad.length - 3} more could not be opened.` : "")), false); }
  }
  async function run() {
    if (working || !cur) return; lock(true); res.hidden = true; res.used = res.sig(); const todo = [...all], outs = [], left = [];
    try {
      for (const [i, p] of todo.entries()) { m.set((i + 0.3) / todo.length, todo.length > 1 ? `Saving ${i + 1} of ${todo.length}…` : "Saving…"); await tick(); try { outs.push(await make(p)); } catch (e) { if (m.stopping || todo.length === 1) throw e; left.push({ name: p.f.name, text: e instanceof UserError ? e.message : "It could not be saved on this device." }); } }
      m.done(); if (!outs.length) throw new UserError("None of these pictures could be saved. Try fewer at a time.");
      const one = outs.length === 1, small = outs.filter((o) => Math.max(o.w, o.h) < SMALL), notes = outs.flatMap((o) => (one ? o.notes : o.notes.map((n) => `${o.name}: ${n}`)));
      if (small.length && !one) notes.push(`${small.length === 1 ? `“${small[0].name}” is` : `${small.length} pictures are`} small and will look unclear when printed.`); notes.push(`Your own ${one ? "file is" : "files are"} not changed. The date, place and camera details in ${one ? "it" : "them"} are not copied to the new ${one ? "one" : "ones"}.`);
      const on = [["compress-image", "Make smaller"], ["photo-fitter", "Fit to a form"], ["image-to-pdf", "Make a PDF"]].filter(([id]) => one || id !== "photo-fitter"), html = el("p.next", {}, el("b", {}, "Next: "), on.map(([id, t]) => el("button.lnk", { type: "button", onclick: async (e) => { const b = e.currentTarget; b.disabled = true; try { await handTo(document.documentElement.dataset.base + id + "/", outs); } catch { toast("This browser could not pass the picture on. Download it, then open it there."); } b.disabled = false; } }, t)));
      results(res, outs, { note: notes.join(" "), left, html, zip: "cropped-pictures" });
    } catch (e) { m.fail(e, false); }
    lock(false);
  }
  return { take: dz.take };
}
export default { "crop-picture": { mount } };
