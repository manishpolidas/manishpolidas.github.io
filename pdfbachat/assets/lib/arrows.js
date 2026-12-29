// Arrows and labels on pictures: arrows, circles, words and numbers put on one photo or screenshot, then saved as a new picture. The names of the numbers become a list under it.
// The screen and the saved file are drawn by the same code, draw(). A mark is in pixels of the upright picture: {id, t: arrow | circle | words | number, ax, ay, bx, by, text, color}. An arrow goes from a to its tip b, a circle fills the box a to b, words and numbers sit on a.
// Nothing is kept: the picture and its marks live in this page's memory only.
import { el, out, size, loadImage, canvasOf, toBlob, tick, stem, plural, uid, UserError } from "./core.js";
import { dropzone, fields, meter, busy, toast, results, handTo } from "./ui.js";

const KINDS = { arrow: ["Arrow", "A"], circle: ["Circle", "C"], words: ["Words", "W"], number: ["Number", "N"] };
/** Name, line, the edge round it, writing on a badge. Yellow gets a dark edge, as a white one would vanish on paper. */
const COLORS = { red: ["Red", "#E0202B", "#fff", "#fff"], yellow: ["Yellow", "#FFD21F", "#141414", "#141414"], blue: ["Blue", "#1557E6", "#fff", "#fff"], black: ["Black", "#141414", "#fff", "#fff"] };
const SIZES = { small: 0.7, normal: 1, large: 1.45 }, VIEW = 12e6, INK = "#141414", LONG = 160, clamp = (v, a, b) => Math.min(Math.max(a, b), Math.max(a, v)), calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches, num = (n) => n.toLocaleString("en");
const button = (t, fn, cls = ".ghost.small", at = {}) => el("button.btn" + cls, { type: "button", onclick: fn, ...at }, t);

/* ---------- Words: broken into lines in any language, read from the right where the language is ---------- */
const ruler = el("canvas").getContext("2d"), font = (px) => `700 ${px}px Arial, "Liberation Sans", "Noto Sans", system-ui, sans-serif`;
const rtl = (s) => /^[^\p{L}]*[\p{Script=Arabic}\p{Script=Hebrew}\p{Script=Syriac}\p{Script=Thaana}\p{Script=Nko}]/u.test(s), NOSPACE = /[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3040-\u30ff\u3400-\u9fff]/;
const cut = (s, by) => (typeof Intl !== "undefined" && Intl.Segmenter ? [...new Intl.Segmenter(undefined, { granularity: by }).segment(s)].map((x) => x.segment) : [...s]);
/** Places where a word may be broken: Thai, Chinese and Japanese are written without spaces. A comma stays with the word before it. */
const bits = (w) => (NOSPACE.test(w) ? cut(w, "word").reduce((l, s) => (l.length && !/[\p{L}\p{N}]/u.test(s) ? (l[l.length - 1] += s) : l.push(s), l), []) : [w]);
export function wrap(text, px, most) {
  ruler.font = font(px); const wide = (s) => ruler.measureText(s).width, lines = []; let line = "";
  for (const word of text.trim().split(/\s+/)) bits(word).forEach((b, i) => {
    const gap = line && !i ? " " : ""; if (wide(line + gap + b) <= most) return void (line += gap + b); if (line) lines.push(line); line = "";
    if (wide(b) > most) for (const c of cut(b, "grapheme")) { if (line && wide(line + c) > most) { lines.push(line); line = ""; } line += c; } else line = b;
  });
  if (line) lines.push(line); return { lines, w: Math.max(0, ...lines.map(wide)) };
}

/* ---------- Where everything lies ---------- */
/** Height of the letters: a share of the shorter side, so that marks look alike on a small screenshot and on a large photo. */
const letter = (P) => Math.max(11, Math.min(P.W, P.H) * 0.045) * SIZES[P.size];
/** Measures of one mark: ends, plate with its lines, badge, and the box round all of it. */
function place(m, P) {
  const { W, H } = P; let fs = letter(P); const g = { fs, lw: fs * 0.24, edge: fs * 0.1, r: fs * 0.78 }, text = m.t === "number" ? "" : m.text.trim() || (m.t === "words" ? "…" : "");
  const xs = [m.ax], ys = [m.ay]; if (m.bx != null) { xs.push(m.bx); ys.push(m.by); }
  if (m.t === "number") { const r = Math.min(g.r, W / 2, H / 2); g.x = clamp(m.ax, r, W - r); g.y = clamp(m.ay, r, H - r); g.r = r; return { ...g, box: { x: g.x - r, y: g.y - r, w: r * 2, h: r * 2 } }; }
  if (text) {
    let t, w, h, pad; for (;;) { pad = fs * 0.38; t = wrap(text, fs, Math.min(W * 0.94 - pad * 2, Math.max(W * 0.5, fs * 7))); w = t.w + pad * 2; h = t.lines.length * fs * 1.22 + pad * 1.3; if (fs < 6 || (h <= H * 0.9 && w <= W)) break; fs *= 0.88; }
    // Every place that is possible, moved inside the picture. The one that covers least of the mark itself wins.
    const c = [], shun = [], gap = g.lw + g.edge * 2; let [x, y] = [m.ax, m.ay];
    if (m.t === "arrow") {
      const dx = m.bx - x, dy = m.by - y, l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l, d = Math.min(w / 2 / Math.max(1e-6, Math.abs(ux)), h / 2 / Math.max(1e-6, Math.abs(uy)));
      c.push([x - ux * d, y - uy * d], [x, y - h / 2], [x, y + h / 2], [x - w / 2, y], [x + w / 2, y]); for (let i = 1; i <= 12; i++) shun.push([x + (dx * i) / 12, y + (dy * i) / 12, i === 12 ? 60 : 1]);
    } else if (m.t === "circle") {
      const cx = (x + m.bx) / 2, cy = (y + m.by) / 2, rx = Math.abs(m.bx - x) / 2, ry = Math.abs(m.by - y) / 2; c.push([cx, cy + ry + gap + h / 2], [cx, cy - ry - gap - h / 2], [cx + rx + gap + w / 2, cy], [cx - rx - gap - w / 2, cy]);
      for (const [k, v] of [[1, 1], [0.5, 4], [0, 30]]) for (let i = 0; i < (k ? 16 : 1); i++) shun.push([cx + rx * k * Math.cos(i * Math.PI / 8), cy + ry * k * Math.sin(i * Math.PI / 8), v]);
    } else c.push([x, y]);
    let best; for (const [i, [px, py]] of c.entries()) { const rim = fs * 0.25, q = { x: clamp(px - w / 2, Math.min(rim, (W - w) / 2), W - w - Math.min(rim, (W - w) / 2)), y: clamp(py - h / 2, Math.min(rim, (H - h) / 2), H - h - Math.min(rim, (H - h) / 2)) }, bad = i * 0.01 + shun.reduce((a, [sx, sy, v]) => a + (sx > q.x - 1 && sx < q.x + w + 1 && sy > q.y - 1 && sy < q.y + h + 1 ? v : 0), 0); if (!best || bad < best.bad) best = { ...q, bad }; }
    g.plate = { x: best.x, y: best.y, w, h, pad, fs, lines: t.lines, rtl: rtl(text) }; xs.push(best.x, best.x + w); ys.push(best.y, best.y + h);
  }
  if (m.t === "words") xs[0] = g.plate.x, ys[0] = g.plate.y; const x = Math.min(...xs), y = Math.min(...ys); return { ...g, box: { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y } };
}
const numbers = (P) => P.marks.filter((m) => m.t === "number"), named = (P) => numbers(P).map((m, i) => ({ m, n: i + 1 })).filter((x) => x.m.text.trim());
/** The list under the picture: rows with their lines, and how high the strip is. */
function listOf(P) {
  const l = P.list ? named(P) : []; if (!l.length) return null; const fs = Math.min(letter(P), P.W / 14), r = fs * 0.78, pad = fs * 0.8, side = pad + r * 2 + fs * 0.5, right = l.filter((x) => rtl(x.m.text)).length > l.length / 2; let y = pad;
  const rows = l.map((x) => { const t = wrap(x.m.text, fs, P.W - side - pad), h = Math.max(r * 2, t.lines.length * fs * 1.25), o = { ...x, y, h, lines: t.lines }; y += h + fs * 0.45; return o; }); return { rows, fs, r, pad, side, right, h: Math.ceil(y - fs * 0.45 + pad) };
}

/* ---------- Drawing ---------- */
function badge(g, x, y, r, n, color, edge) {
  const [, line, rim, ink] = COLORS[color]; g.beginPath(); g.arc(x, y, r, 0, 7); g.fillStyle = rim; g.fill(); g.beginPath(); g.arc(x, y, r - edge, 0, 7); g.fillStyle = line; g.fill();
  g.fillStyle = ink; g.font = font(r * (n > 99 ? 0.8 : n > 9 ? 1 : 1.25)); g.textAlign = "center"; g.textBaseline = "alphabetic"; g.direction = "ltr"; g.fillText(String(n), x, y + r * (n > 99 ? 0.29 : n > 9 ? 0.36 : 0.45));
}
/** All marks on g, whose units are pixels of the picture. Lines first, then numbers, then words, so no word is crossed out. */
function draw(g, P) {
  const all = P.marks.map((m) => [m, place(m, P)]); g.lineJoin = g.lineCap = "round";
  for (const [m, o] of all) {
    const [, line, rim] = COLORS[m.color];
    if (m.t === "circle") { for (const [c, w] of [[rim, o.lw + o.edge * 2], [line, o.lw]]) { g.beginPath(); g.ellipse((m.ax + m.bx) / 2, (m.ay + m.by) / 2, Math.abs(m.bx - m.ax) / 2, Math.abs(m.by - m.ay) / 2, 0, 0, 7); g.strokeStyle = c; g.lineWidth = w; g.stroke(); } }
    if (m.t !== "arrow") continue; const dx = m.bx - m.ax, dy = m.by - m.ay, l = Math.hypot(dx, dy) || 1, ux = dx / l, uy = dy / l, hl = Math.min(o.fs * 1.15, l * 0.7), hw = hl * 0.46, nx = m.bx - ux * hl, ny = m.by - uy * hl;
    const shaft = () => { g.beginPath(); g.moveTo(m.ax, m.ay); g.lineTo(nx + ux * hl * 0.2, ny + uy * hl * 0.2); g.stroke(); }, head = () => { g.beginPath(); g.moveTo(m.bx, m.by); g.lineTo(nx - uy * hw, ny + ux * hw); g.lineTo(nx + uy * hw, ny - ux * hw); g.closePath(); };
    g.strokeStyle = rim; g.lineWidth = o.lw + o.edge * 2; shaft(); head(); g.lineWidth = o.edge * 2; g.stroke(); g.strokeStyle = g.fillStyle = line; g.lineWidth = o.lw; shaft(); head(); g.fill();
  }
  let n = 0; for (const [m, o] of all) if (m.t === "number") badge(g, o.x, o.y, o.r, ++n, m.color, o.edge);
  for (const [m, o] of all) if (o.plate) { const p = o.plate, e = o.edge; g.beginPath(); g.roundRect ? g.roundRect(p.x + e / 2, p.y + e / 2, p.w - e, p.h - e, p.fs * 0.25) : g.rect(p.x + e / 2, p.y + e / 2, p.w - e, p.h - e); g.fillStyle = "#fff"; g.fill(); g.strokeStyle = COLORS[m.color][1]; g.lineWidth = e; g.stroke(); g.fillStyle = INK; g.font = font(p.fs); g.textAlign = "center"; g.textBaseline = "alphabetic"; g.direction = p.rtl ? "rtl" : "ltr"; p.lines.forEach((s, i) => g.fillText(s, p.x + p.w / 2, p.y + p.pad * 0.65 + p.fs * (0.96 + i * 1.22))); }
}
function drawList(g, P, L) {
  const { W, H } = P, x = (v) => (L.right ? W - v : v); g.fillStyle = "#fff"; g.fillRect(0, H, W, L.h + 1);
  for (const r of L.rows) { badge(g, x(L.pad + L.r), H + r.y + L.r, L.r, r.n, r.m.color, r.m.color === "yellow" ? L.fs * 0.1 : 0); g.fillStyle = INK; g.font = font(L.fs); g.textAlign = L.right ? "right" : "left"; g.direction = L.right ? "rtl" : "ltr"; const top = r.lines.length > 1 ? 0 : L.r - L.fs * 0.62; r.lines.forEach((s, i) => g.fillText(s, x(L.side), H + r.y + top + L.fs * (0.98 + i * 1.25))); }
}

/* ---------- Reading and writing the file ---------- */
const typeOf = (b, t) => (b[0] === 0xff && b[1] === 0xd8 ? "image/jpeg" : b[0] === 0x89 && b[1] === 0x50 ? "image/png" : b[0] === 0x52 && b[8] === 0x57 ? "image/webp" : t || "");
async function openPicture(x) {
  let im; try { im = await loadImage(x.file); } catch { throw new UserError(/hei[cf]/i.test(x.type + x.name) ? `This browser cannot read “${x.name}”, an iPhone photo. Open this page in Safari, or take a screenshot of the photo and use that.` : `“${x.name}” could not be opened. It is damaged, or it is not a picture.`); }
  const W = im.naturalWidth, H = im.naturalHeight; if (!W || !H) throw new UserError(`“${x.name}” has no size of its own, so it cannot be used here. Save it as JPG or PNG first.`);
  const k = Math.min(1, Math.sqrt(VIEW / (W * H)), 8192 / Math.max(W, H)); return { name: x.name, bytes: x.size, file: x.file, type: typeOf(new Uint8Array(await x.file.slice(0, 12).arrayBuffer()), x.type), W, H, view: canvasOf(im, W * k, H * k), marks: [], size: "normal", list: true, past: [], ahead: [] };
}
/** A canvas for w x h, as large as this device can hold. One that is too large stays empty without a word, so a dot is painted and read back. */
function sheet(w, h) {
  let last = 0; for (const most of [2e8, 1e8, 64e6, 33e6, 16.7e6, 8e6, 3e6]) {
    const k = Math.min(1, Math.sqrt(most / (w * h)), 16384 / Math.max(w, h)); if (k === last) continue; last = k; const c = el("canvas"); c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k));
    try { const g = c.getContext("2d", { willReadFrequently: true }), x = c.width - 1, y = c.height - 1; g.fillStyle = "#fff"; g.fillRect(x, y, 1, 1); if (g.getImageData(x, y, 1, 1).data[3] === 255) { g.clearRect(x, y, 1, 1); return { c, g, k }; } } catch { /* try a smaller one */ } c.width = c.height = 0;
  }
  throw new UserError("This device ran out of memory for this picture. Close other pages, or try a smaller picture.");
}
const seeThrough = (g, w, h) => { for (let y = 0; y < h; y += 512) { const n = Math.min(512, h - y), d = g.getImageData(0, y, w, n).data; for (let i = 3; i < d.length; i += 4) if (d[i] < 255) return true; } return false; };
/** The new file. A PNG stays a PNG and a JPG a JPG. Notes inside the old file, such as the place, are not carried along. */
export async function make(P) {
  const L = listOf(P), im = await loadImage(P.file), { c, g, k } = sheet(P.W, P.H + (L?.h || 0)); await tick();
  g.scale(k, k); g.imageSmoothingQuality = "high"; g.drawImage(im, 0, 0, P.W, P.H); draw(g, P); if (L) drawList(g, P, L); g.resetTransform(); await tick();
  let type = /^image\/(jpeg|png|webp)$/.test(P.type) ? P.type : seeThrough(g, c.width, c.height) ? "image/png" : "image/jpeg", b = await toBlob(c, type, 0.92); if (b.type !== type) { type = seeThrough(g, c.width, c.height) ? "image/png" : "image/jpeg"; b = await toBlob(c, type, 0.92); }
  const o = out(`${stem(P.name)}-marked.${{ "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp" }[type]}`, b, { note: `${num(c.width)} × ${num(c.height)} pixels${k < 1 ? ", made smaller because this device cannot hold the full size" : ""}` }); c.width = c.height = 0; return o;
}

/* ---------- The page ---------- */
function mount(root) {
  let P = null, tool = "arrow", color = "red", sel = null, act = null, V = { k: 1, x: 0, y: 0 }, fit = 1, hand = false, frame, saving = false, turn = 0, edit = null; const ptrs = new Map(), phone = () => innerWidth < 760;

  /* 1. The picture */
  const dz = dropzone({ accept: "*", raw: true, label: "Choose photo", onfiles: ([x]) => add(x) }); dz.inp.accept = "image/*"; dz.others = () => (P ? [P.file] : []);
  const snap = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { dz.take(snap.files); snap.value = ""; } }), odd = el("div", { role: "alert" });
  if (matchMedia("(pointer:coarse)").matches) dz.box.querySelector("button").after(button("Take photo", () => snap.click(), ".ghost.ar-snap"), snap); // a computer has no camera app to open

  /* 2. The marks */
  const cv = el("canvas"), loupe = el("canvas.ar-loupe", { hidden: true, "aria-hidden": "true" }), stage = el("div.ar-stage", { role: "group", "aria-label": "Your picture. Tab goes to each mark." }, cv, loupe), h2 = el("h2", { tabindex: "-1" }), info = el("p.small.ar-info");
  const word = el("input", { type: "text", id: "ar-" + uid(), maxlength: String(LONG), autocomplete: "off", enterkeyhint: "done", dir: "auto", oninput: () => write(edit, word.value), onkeydown: (e) => { if (e.isComposing) return; if (e.key === "Enter" || e.key === "Escape") { e.preventDefault(); e.stopPropagation(); shut(true); } } }), ask = el("label", { for: word.id }), ed = el("div.ar-ed", { hidden: true }, ask, el("div", {}, word, button("Done", () => shut(true), ".small")));
  word.addEventListener("blur", () => setTimeout(() => { if (edit && document.activeElement !== word && !ed.contains(document.activeElement)) shut(); }, 150));
  const minus = button("−", () => zoom(1 / 1.5), ".ghost.small.ar-sq", { "aria-label": "Zoom out" }), plus = button("+", () => zoom(1.5), ".ghost.small.ar-sq", { "aria-label": "Zoom in" }), all = button("Show all", () => { home(); show(); }), pan = button("Move view", () => { hand = !hand; show(); }, ".ghost.small", { "aria-pressed": "false" });
  const legend = el("legend"), dots = Object.entries(COLORS).map(([k, [n, c]]) => button([el("i", { "aria-hidden": "true", style: { background: c } }), n], () => paintIt(k), ".ghost.ar-dot", { "data-c": k })), colors = el("fieldset.ar-colors", {}, legend, el("div", {}, dots));
  const say = button("", () => write1(sel), ".ghost"), del = button("Remove", () => sel && remove(sel), ".ghost"), mine = el("p.acts.ar-mine", {}, say, del), plain = button("", addOne, ".ghost.ar-plain");
  const rows = el("ol.ar-list"), list = el("div.ar-names", { hidden: true }, el("h3", {}, "List under the picture"), rows);
  const more = fields([{ id: "size", label: "Size of lines and words", type: "select", options: [["small", "Small"], ["normal", "Normal"], ["large", "Large"]], def: "normal" }, { id: "list", label: "Put the list under the saved picture", type: "check", def: true }], (v) => { if (!P || quiet) return; note(); P.size = v.size; P.list = v.list; show(); }); let quiet = false;
  const side = el("div.ar-side", {}, colors, mine, plain, list, el("details.plus", {}, el("summary", {}, "More ways to adjust"), more.box), el("p.small.ar-keys", {}, "Keys: A, C, W and N choose a tool. Hold Shift to keep a line straight. Tab goes to a mark, arrow keys move it, Shift and arrows move its tip or change its size, Enter opens its words, Delete removes it."));
  const work = el("section.step.ar-work", { hidden: true }, h2, el("div.ar-two", {}, el("div", {}, el("div.ar-wrap", {}, stage, ed), el("div.tools.ar-zoom", {}, minus, plus, all, pan)), side), el("p.note", {}, "To hide a face or a number, use ", el("button.lnk", { type: "button", onclick: (e) => passOn("hide-in-photo", e.currentTarget) }, "Hide parts of a photo"), ". A circle or a black arrow does not hide anything."), info);

  /* 3. Tools and saving, in one bar that stays on screen */
  const tools = Object.entries(KINDS).map(([k, [n]]) => button(n, () => choose(k), ".ghost.ar-t", { "data-t": k })), back = button("Undo", () => step(P.past, P.ahead), ".ghost"), fwd = button("Redo", () => step(P.ahead, P.past), ".ghost"), main = button("Save picture", save, "", { disabled: true }), m = meter(), res = el("div.plate.out", { hidden: true });
  const bar = el("section.step.run.ar-bar", {}, el("div.ar-tools", { role: "group", "aria-label": "What to put on the picture", hidden: true }, tools), el("p.acts", {}, back, fwd, main), m.box);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your picture"), dz.box, odd), work, bar), res); state();
  addEventListener("beforeunload", (e) => { if (P?.dirty) e.preventDefault(); });

  async function add(x) {
    const me = ++turn; odd.replaceChildren(); m.done(); shut();
    if (/pdf$/i.test(x.type) || /\.pdf$/i.test(x.name)) { odd.append(el("div.fx", {}, el("span.bad", {}, `“${x.name}” is a PDF. This page takes pictures.`), button("Open it in Highlight and annotate", (e) => { e.currentTarget.disabled = true; handTo(document.documentElement.dataset.base + "annotate-pdf/", [{ name: x.name, blob: x.file }]).catch(() => toast("This browser could not pass the file on. Open Highlight and annotate and add it there.")); }))); return busy(!!P); }
    let n; try { n = await openPicture(x); } catch (e) { if (me === turn) { odd.append(el("p.bad", {}, e instanceof UserError ? e.message : `“${x.name}” could not be opened.`)); busy(!!P); } return; }
    if (me !== turn) return; const was = P; set(n); if (was?.marks.length) toast("The new picture is open. It has no marks yet.", { label: "Back to the last one", run: () => set(was) });
  }
  function set(p) {
    P = p; sel = act = null; hand = false; ptrs.clear(); stale(); m.done(); work.hidden = false; busy(true); info.textContent = `${P.name} · ${size(P.bytes)} · ${num(P.W)} × ${num(P.H)} pixels`; tune(); nodes(); lay(); show();
    const a = document.activeElement; if (!a || a === document.body || dz.box.contains(a)) h2.focus({ preventScroll: true }); work.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  }
  const tune = () => { quiet = true; more.set("size", P.size); more.set("list", P.list); quiet = false; };

  /* Changes. Each one can be undone and done again. */
  const stale = () => { if (!res.hidden) { res.hidden = true; res.replaceChildren(); } }, snapOf = () => JSON.stringify([P.marks, P.size, P.list]);
  function note(why, was = snapOf()) { const now = Date.now(); if (!why || P.why !== why || now - P.when > 1200) { P.past.push(was); if (P.past.length > 200) P.past.shift(); } P.ahead = []; P.why = why; P.when = now; P.dirty = true; stale(); }
  function step(from, to) {
    if (!P || !from.length) return; shut(); if (!from.length) return; const id = sel?.id, inside = stage.contains(document.activeElement); to.push(snapOf()); [P.marks, P.size, P.list] = JSON.parse(from.pop()); P.why = null; P.dirty = true; stale(); sel = P.marks.find((x) => x.id === id) || null; tune(); nodes(); show();
    if (sel && inside) focus(sel); else if (document.activeElement?.disabled || !document.activeElement || document.activeElement === document.body) (back.disabled ? fwd.disabled ? main : fwd : back).focus({ preventScroll: true });
  }
  function remove(x) {
    if (edit === x) { edit = null; ed.hidden = true; } const i = P.marks.indexOf(x); if (i < 0) return; const inside = stage.contains(document.activeElement) || mine.contains(document.activeElement); note(); P.marks.splice(i, 1); sel = null; nodes(); show(); if (inside) { const n = P.marks[Math.min(i, P.marks.length - 1)]; if (n) focus(n); else plain.focus({ preventScroll: true }); }
    toast("Removed.", { label: "Undo", run: () => step(P.past, P.ahead) });
  }
  function put(o) { const x = { id: uid(), t: tool, text: "", color, ...o }; note(); P.marks.push(x); sel = x; toast.off?.(); nodes(); show(); write1(x, true); }
  /** The same without drawing: a mark in the middle of what is in sight, which the arrow keys then move. */
  function addOne() {
    if (!P) return; const w = stage.clientWidth, h = stage.clientHeight, [x, y] = [(w / 2 - V.x) / V.k, (h / 2 - V.y) / V.k], q = Math.min(w, h, P.W * V.k, P.H * V.k) * 0.16 / V.k, o = ((P.marks.length % 5) * 16) / V.k, X = (v) => clamp(v + o, 0, P.W), Y = (v) => clamp(v + o, 0, P.H);
    put(tool === "arrow" ? { ax: X(x - q), ay: Y(y + q), bx: X(x + q), by: Y(y - q) } : tool === "circle" ? { ax: X(x - q), ay: Y(y - q), bx: X(x + q), by: Y(y + q) } : { ax: X(x), ay: Y(y) });
  }
  function choose(k) { shut(); toast.off?.(); tool = k; hand = false; sel = null; show(); }
  function paintIt(k) { color = k; if (sel && sel.color !== k) { note("color" + sel.id); sel.color = k; } show(); }

  /* The field for the words of a mark. On a phone it stands just above the keyboard, on a computer beside the mark. */
  function write1(x, fresh) { if (!x) return; if (edit) shut(); sel = x; edit = x; edit.fresh = fresh; ed.hidden = false; const n = x.t === "number" ? numbers(P).indexOf(x) + 1 : 0; ask.textContent = n ? `What is number ${n}?` : x.t === "words" ? "Your words" : "What is this?"; word.value = x.text; word.placeholder = x.t === "words" ? "" : "You can leave it empty"; show(); stand(); word.focus({ preventScroll: true }); word.select(); reveal(); }
  function write(x, s) { if (!x || x.text === s) return; note("text" + x.id); x.text = s; show(); }
  function shut(go) {
    if (!edit) return; const x = edit; edit = null; ed.hidden = true; const was = x.fresh; delete x.fresh; if (P && x.t === "words" && !x.text.trim()) { const i = P.marks.indexOf(x); if (i >= 0) { if (was) { P.past.pop(); P.why = null; } else note(); P.marks.splice(i, 1); if (sel === x) sel = null; nodes(); } }
    show(); if (go) sel ? focus(sel) : plain.focus({ preventScroll: true });
  }
  function stand() {
    if (!edit) return; if (phone()) { const v = visualViewport; ed.style.left = ed.style.top = ""; ed.style.bottom = (v ? Math.max(0, innerHeight - v.height - v.offsetTop) : 0) + "px"; return; }
    const b = boxOn(place(edit, P).plate || (edit.t === "arrow" || edit.t === "words" ? { x: edit.ax, y: edit.ay, w: 0, h: 0 } : place(edit, P).box)), w = ed.offsetWidth, h = ed.offsetHeight, W = stage.clientWidth, H = stage.clientHeight, gap = 12, tip = edit.t === "arrow" ? edit.by * V.k + V.y : 0, below = b.y + b.h + gap, above = b.y - gap - h;
    ed.style.bottom = ""; ed.style.left = clamp(b.x + b.w / 2 - w / 2, 4, W - w - 4) + "px"; ed.style.top = ((edit.t === "arrow" && tip > b.y + b.h && above >= 0) || below + h > H ? Math.max(4, above) : below) + "px";
  }
  /** Scrolls so that the mark being named is not under the field or the keyboard. */
  function reveal() { if (!edit || !phone()) return; const v = visualViewport, top = v?.offsetTop || 0, low = top + (v?.height || innerHeight) - ed.offsetHeight - 12, r = stage.getBoundingClientRect(), b = boxOn(place(edit, P).box), a = r.top + b.y, z = a + b.h; if (z > low || a < top + 8) scrollBy({ top: b.h > low - top ? a - top - 8 : z > low ? z - low : a - top - 8 }); }
  for (const t of ["resize", "scroll"]) visualViewport?.addEventListener(t, () => { if (edit) { stand(); if (t === "resize") reveal(); } });

  /* The marks as buttons over the canvas, for the keyboard and for screen readers. Fingers and mouse go to the stage itself. */
  const els = new Map(), focus = (x) => els.get(x.id)?.focus({ preventScroll: true });
  function nodes() {
    for (const n of els.values()) n.remove(); els.clear(); for (const x of P?.marks || []) { const n = el("button.ar-m", { type: "button", onfocus: () => { const y = P.marks.find((q) => q.id === x.id); if (y && sel !== y && !act) { sel = y; near(y); show(); } }, onclick: () => write1(P.marks.find((q) => q.id === x.id)), onkeydown: (e) => keys(e, x.id) }); els.set(x.id, n); loupe.before(n); }
    const ns = P ? numbers(P) : []; if (rows.ids === ns.map((x) => x.id).join()) return; rows.ids = ns.map((x) => x.id).join();
    rows.replaceChildren(...ns.map((x, i) => el("li", {}, el("i", { "aria-hidden": "true" }, String(i + 1)), el("input", { type: "text", maxlength: String(LONG), autocomplete: "off", dir: "auto", "aria-label": `Name of number ${i + 1}`, placeholder: "What is this?", oninput: (e) => { const y = P.marks.find((q) => q.id === x.id); if (y) write(y, e.target.value); } }))));
  }
  /** Moves a mark, or only one end of it, and keeps it on the picture. */
  function shift(x, dx, dy, from, end) {
    if (end) { x[end + "x"] = clamp(from[end + "x"] + dx, 0, P.W); x[end + "y"] = clamp(from[end + "y"] + dy, 0, P.H); return; } const xs = [from.ax, from.bx ?? from.ax], ys = [from.ay, from.by ?? from.ay]; dx = clamp(dx, -Math.min(...xs), P.W - Math.max(...xs)); dy = clamp(dy, -Math.min(...ys), P.H - Math.max(...ys)); x.ax = from.ax + dx; x.ay = from.ay + dy; if (from.bx != null) { x.bx = from.bx + dx; x.by = from.by + dy; }
  }
  function keys(e, id) {
    const x = P.marks.find((q) => q.id === id), d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!x) return; sel = x;
    if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); return remove(x); } if (e.key === "Escape") { sel = null; show(); return plain.focus({ preventScroll: true }); }
    if (!d || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); const by = 6 / V.k, end = e.shiftKey && x.bx != null ? "b" : ""; note((end || "move") + id); shift(x, d[0] * by, d[1] * by, { ...x }, end); near(x); show();
  }
  document.addEventListener("keydown", (e) => {
    if (!P || !work.isConnected || e.defaultPrevented || e.isComposing || e.altKey || $dlg() || /^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName) || !(e.target === document.body || root.contains(e.target))) return; const k = e.key.toLowerCase();
    if (e.ctrlKey || e.metaKey) { if (k === "z" && !e.shiftKey) step(P.past, P.ahead); else if (k === "y" || k === "z") step(P.ahead, P.past); else return; return e.preventDefault(); }
    const t = Object.keys(KINDS).find((q) => KINDS[q][1].toLowerCase() === k); if (t && !e.shiftKey) choose(t); else if (k === "+" || k === "=") zoom(1.5); else if (k === "-") zoom(1 / 1.5); else if (k === "0") { home(); show(); } else return; e.preventDefault();
  });
  const $dlg = () => document.querySelector("dialog[open]");

  /* Where the picture lies on the stage: a point p of the picture is at p * V.k + V.x */
  function lay() { if (!P || !stage.clientWidth) return; const w = stage.clientWidth, most = Math.max(230, innerHeight - (phone() ? 345 : 330)); stage.style.height = Math.round(clamp((w * P.H) / P.W, phone() ? 180 : 240, most)) + "px"; home(); }
  function home() { const w = stage.clientWidth, h = stage.clientHeight; fit = Math.min(w / P.W, h / P.H); V = { k: fit, x: 0, y: 0 }; keep(); hand = false; }
  function keep() { const w = stage.clientWidth, h = stage.clientHeight, lim = (v, n, room) => (n <= room ? (room - n) / 2 : clamp(v, room - n, 0)); V.x = lim(V.x, P.W * V.k, w); V.y = lim(V.y, P.H * V.k, h); }
  const far = () => Math.max(fit * 8, 3);
  function zoom(by, x, y) { if (!P) return; if (x == null) { const b = sel && boxOn(place(sel, P).box); [x, y] = b ? [b.x + b.w / 2, b.y + b.h / 2] : [stage.clientWidth / 2, stage.clientHeight / 2]; } const k = clamp(V.k * by, fit, far()); V = { k, x: x - ((x - V.x) / V.k) * k, y: y - ((y - V.y) / V.k) * k }; if (k <= fit * 1.001) hand = false; keep(); show(); }
  function near(x) { const w = stage.clientWidth, h = stage.clientHeight, b = boxOn(place(x, P).box); if (b.x < 0 || b.x + b.w > w) V.x += w / 2 - b.x - b.w / 2; if (b.y < 0 || b.y + b.h > h) V.y += h / 2 - b.y - b.h / 2; keep(); }

  /* Finger, pen and mouse */
  const point = (e) => { const r = stage.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top }; }, onPic = (p) => ({ x: clamp((p.x - V.x) / V.k, 0, P.W), y: clamp((p.y - V.y) / V.k, 0, P.H) }), boxOn = (b) => ({ x: b.x * V.k + V.x, y: b.y * V.k + V.y, w: b.w * V.k, h: b.h * V.k });
  /** Ends of the chosen mark that can be pulled: [name of x, name of y] */
  const grips = (x) => (x.t === "arrow" ? [["ax", "ay"], ["bx", "by"]] : x.t === "circle" ? [["ax", "ay"], ["bx", "ay"], ["ax", "by"], ["bx", "by"]] : []);
  function hit(p, touch) {
    const reach = touch ? 24 : 13, q = (x, y) => Math.hypot(p.x - x * V.k - V.x, p.y - y * V.k - V.y); if (sel) { let best, d = reach; for (const g of grips(sel)) { const n = q(sel[g[0]], sel[g[1]]); if (n < d) { d = n; best = g; } } if (best) return { x: sel, grip: best }; }
    const slack = touch ? 12 : 6, inside = (b) => { const o = boxOn(b); return p.x >= o.x - slack && p.y >= o.y - slack && p.x <= o.x + o.w + slack && p.y <= o.y + o.h + slack; };
    for (const x of [...P.marks].reverse()) {
      const o = place(x, P); if (o.plate && inside(o.plate)) return { x, grip: x.t === "arrow" ? ["ax", "ay"] : null }; if (x.t === "number" && inside(o.box)) return { x }; const thick = (o.lw / 2) * V.k + slack;
      if (x.t === "arrow") { const dx = (x.bx - x.ax) * V.k, dy = (x.by - x.ay) * V.k, t = clamp(((p.x - x.ax * V.k - V.x) * dx + (p.y - x.ay * V.k - V.y) * dy) / (dx * dx + dy * dy || 1), 0, 1); if (q(x.ax + (x.bx - x.ax) * t, x.ay + (x.by - x.ay) * t) < thick) return { x }; }
      if (x.t === "circle") { const cx = (x.ax + x.bx) / 2, cy = (x.ay + x.by) / 2, a = Math.atan2((p.y - cy * V.k - V.y) * Math.abs(x.bx - x.ax), (p.x - cx * V.k - V.x) * Math.abs(x.by - x.ay)); if (q(cx + Math.abs(x.bx - x.ax) / 2 * Math.cos(a), cy + Math.abs(x.by - x.ay) / 2 * Math.sin(a)) < thick) return { x }; }
    }
    return null;
  }
  /** Shift: an arrow snaps to the next of eight directions, a circle becomes round. */
  function straight(t, a, q) { const dx = q.x - a.x, dy = q.y - a.y; if (t === "circle") { const r = Math.min(Math.max(Math.abs(dx), Math.abs(dy)), dx < 0 ? a.x : P.W - a.x, dy < 0 ? a.y : P.H - a.y); return { x: a.x + (dx < 0 ? -r : r), y: a.y + (dy < 0 ? -r : r) }; } const n = Math.round(Math.atan2(dy, dx) / (Math.PI / 4)) * (Math.PI / 4), c = Math.cos(n), s = Math.sin(n); let l = dx * c + dy * s; for (const [v, d, max] of [[a.x, c, P.W], [a.y, s, P.H]]) if (Math.abs(d) > 1e-6) l = Math.min(l, (d < 0 ? v : max - v) / Math.abs(d)); return { x: a.x + c * l, y: a.y + s * l }; }
  const pinch = () => { const [a, b] = [...ptrs.values()]; return { d: Math.max(10, Math.hypot(a.x - b.x, a.y - b.y)), x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }; }, cancel = () => { if (act?.was) Object.assign(act.x, act.was); act = null; };
  stage.addEventListener("pointerdown", (e) => {
    if (!P || (e.pointerType === "mouse" && e.button > 1) || ptrs.size > 1) return; if (e.button === 1) e.preventDefault(); const typed = !!edit; shut(); const p = point(e); ptrs.set(e.pointerId, p); try { stage.setPointerCapture(e.pointerId); } catch { /* already lifted */ }
    if (ptrs.size === 2) { cancel(); act = { t: "pinch", from: pinch(), V: { ...V } }; return show(); } const touch = e.pointerType !== "mouse"; if (hand || e.button === 1) { act = { t: "pan", p, V: { ...V } }; return show(); }
    const h = hit(p, touch); if (h) { const again = sel === h.x && !typed; sel = h.x; act = { t: "move", ...h, was: { ...h.x }, p, touch, again, before: snapOf() }; } else act = { t: "new", p, a: onPic(p), touch, had: sel }; if (!h) { sel = null; if (/words|number/.test(tool)) { act.on = true; act.at = p; act.x = { t: tool, text: "", color, ax: act.a.x, ay: act.a.y }; } } show();
  });
  stage.addEventListener("mousedown", (e) => e.preventDefault()); // keeps the keyboard where it is; the field takes it when a mark is ready
  stage.addEventListener("pointermove", (e) => {
    if (!P) return; if (!ptrs.has(e.pointerId)) { if (e.pointerType === "mouse") { const h = !hand && hit(point(e)); stage.style.cursor = hand ? "grab" : h ? (h.grip && sel === h.x ? "pointer" : "move") : "crosshair"; } return; }
    const p = point(e), a = act; ptrs.set(e.pointerId, p); if (!a) return; const q = onPic(p);
    if (a.t === "pinch") { if (ptrs.size < 2) return; const n = pinch(), k = clamp((a.V.k * n.d) / a.from.d, fit, far()); V = { k, x: n.x - ((a.from.x - a.V.x) / a.V.k) * k, y: n.y - ((a.from.y - a.V.y) / a.V.k) * k }; keep(); }
    else if (a.t === "pan") { V.x = a.V.x + p.x - a.p.x; V.y = a.V.y + p.y - a.p.y; keep(); }
    else if (!a.on && Math.hypot(p.x - a.p.x, p.y - a.p.y) < (a.touch ? 7 : 4)) return;
    else {
      a.on = true; a.at = p; const dx = (p.x - a.p.x) / V.k, dy = (p.y - a.p.y) / V.k;
      if (a.t === "new") { if (/words|number/.test(tool)) Object.assign(a.x, { ax: q.x, ay: q.y }); else { const b = e.shiftKey ? straight(tool, a.a, q) : q; a.x = { t: tool, text: "", color, ax: a.a.x, ay: a.a.y, bx: b.x, by: b.y }; } }
      else if (a.grip) { const [gx, gy] = a.grip, w = a.was; let n = { x: clamp(w[gx] + dx, 0, P.W), y: clamp(w[gy] + dy, 0, P.H) }; if (e.shiftKey) n = straight(a.x.t, { x: w[gx === "ax" ? "bx" : "ax"], y: w[gy === "ay" ? "by" : "ay"] }, n); a.x[gx] = n.x; a.x[gy] = n.y; }
      else shift(a.x, dx, dy, a.was);
    }
    show();
  });
  const up = (e) => {
    if (!ptrs.delete(e.pointerId)) return; const a = act; if (a?.t === "pinch") { if (!ptrs.size) act = null; return show(); } act = null;
    if (e.type === "pointercancel") { if (a?.was) Object.assign(a.x, a.was); }
    else if (a?.t === "new") {
      const x = a.x, w = x ? Math.abs(x.bx - x.ax) * V.k : 0, h = x ? Math.abs(x.by - x.ay) * V.k : 0; if (x && (x.bx == null || (tool === "arrow" ? Math.hypot(w, h) >= 14 : w >= 12 && h >= 12))) return put(x);
      if (!a.had && a.t === "new") toast(tool === "arrow" ? "Hold and drag: from where the words will be to the thing you mean." : "Hold and drag over the thing to put a circle round it.");
    } else if (a?.x) { if (a.on) { if (a.x.t === "circle" && Math.min(Math.abs(a.x.bx - a.x.ax), Math.abs(a.x.by - a.x.ay)) * V.k < 12) Object.assign(a.x, a.was); else note(null, a.before); } else if (a.again) return write1(a.x); focus(a.x); }
    show();
  };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  // Ctrl and wheel, or two fingers on a touchpad, zoom. Once zoomed in, the wheel alone moves the picture. Else it scrolls the page.
  stage.addEventListener("wheel", (e) => { if (!P) return; if (e.ctrlKey || e.metaKey) { e.preventDefault(); const p = point(e); zoom(Math.exp(clamp(-e.deltaY, -60, 60) / 120), p.x, p.y); } else if (V.k > fit * 1.001) { const { x, y } = V; V.x -= e.shiftKey ? e.deltaY : e.deltaX; V.y -= e.shiftKey ? 0 : e.deltaY; keep(); if (V.x !== x || V.y !== y) { e.preventDefault(); show(); } } }, { passive: false });
  let wide = 0; new ResizeObserver(() => { if (P && stage.clientWidth !== wide) { wide = stage.clientWidth; lay(); show(); } }).observe(stage);

  /* Showing it */
  function scene(g, T, r) { g.setTransform(r * T.k, 0, 0, r * T.k, r * T.x, r * T.y); g.fillStyle = "#e4e7f2"; g.fillRect(0, 0, P.W, P.H); g.imageSmoothingQuality = "high"; g.drawImage(P.view, 0, 0, P.W, P.H); g.save(); g.beginPath(); g.rect(0, 0, P.W, P.H); g.clip(); draw(g, act?.t === "new" && act.x ? { ...P, marks: [...P.marks, act.x] } : P); g.restore(); }
  function show() { cancelAnimationFrame(frame); frame = requestAnimationFrame(paint); state(); }
  function paint() {
    if (!P || !stage.clientWidth) return; const w = stage.clientWidth, h = stage.clientHeight, r = Math.min(3, devicePixelRatio || 1), W = Math.round(w * r), H = Math.round(h * r); if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; } const g = cv.getContext("2d"); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); scene(g, V, r);
    if (sel && act?.t !== "new") { // navy and yellow, so it shows on any picture
      const b = boxOn(place(sel, P).box), pad = 6; g.setTransform(r, 0, 0, r, 0, 0); if (!act) for (const [c, n, dash] of [["#0D1B5E", 4, []], ["#FFD23F", 2, []]]) { g.setLineDash(dash); g.strokeStyle = c; g.lineWidth = n; g.strokeRect(b.x - pad, b.y - pad, b.w + pad * 2, b.h + pad * 2); }
      for (const [gx, gy] of grips(sel)) { g.beginPath(); g.arc(sel[gx] * V.k + V.x, sel[gy] * V.k + V.y, 8, 0, 7); g.fillStyle = "#FFD23F"; g.fill(); g.lineWidth = 2.5; g.strokeStyle = "#0D1B5E"; g.stroke(); }
    }
    for (const x of P.marks) { const n = els.get(x.id), b = boxOn(place(x, P).box); if (n) Object.assign(n.style, { left: b.x + "px", top: b.y + "px", width: Math.max(b.w, 8) + "px", height: Math.max(b.h, 8) + "px" }); }
    if (edit) stand(); glass(w, r);
  }
  /** The loupe: what lies under the finger, twice as large, above it. Near the top edge it steps to the side. */
  function glass(w, r) {
    loupe.hidden = !(act?.touch && act.at && act.on && (act.t === "new" || act.grip)); if (loupe.hidden) return; const D = 112, p = act.at, y = p.y - D - 34, x = y >= -30 ? p.x - D / 2 : p.x > w / 2 ? p.x - D - 44 : p.x + 44, k = Math.max(V.k * 2, Math.min(1, V.k * 4)), q = onPic(p); loupe.width = loupe.height = Math.round(D * r); loupe.style.left = clamp(x, 4, w - D - 4) + "px"; loupe.style.top = Math.max(4, y) + "px"; const g = loupe.getContext("2d"); g.fillStyle = "#0D1B5E"; g.fillRect(0, 0, loupe.width, loupe.height); scene(g, { k, x: D / 2 - q.x * k, y: D / 2 - q.y * k }, r);
  }
  function state() {
    const tell = (n, t) => { if (n.textContent !== t) n.textContent = t; }, one = KINDS[tool][0].toLowerCase(), low = P && V.k <= fit * 1.001; tell(h2, `2. ${{ arrow: "Drag from the words to the thing", circle: "Drag over the thing", words: "Tap where the words go", number: "Tap each thing to number it" }[tool]}`);
    for (const b of tools) b.setAttribute("aria-pressed", String(b.dataset.t === tool)); bar.firstChild.hidden = back.hidden = fwd.hidden = !P; back.disabled = !P?.past.length; fwd.disabled = !P?.ahead.length; main.disabled = !P || saving; minus.disabled = all.disabled = pan.disabled = !!low; pan.setAttribute("aria-pressed", String(hand)); stage.classList.toggle("hand", hand);
    tell(legend, sel ? "Colour of this mark" : "Colour of the next marks"); for (const b of dots) b.setAttribute("aria-pressed", String(b.dataset.c === (sel?.color || color))); tell(say, sel?.text.trim() ? "Change the words" : "Add words"); say.disabled = del.disabled = !sel; tell(plain, tool === "words" ? "Add words in the middle" : `Add ${tool === "arrow" ? "an" : "a"} ${one} in the middle`);
    if (!P) return; const ns = numbers(P); list.hidden = !ns.length; rows.classList.toggle("off", !P.list); ns.forEach((x, i) => { const li = rows.children[i]; if (!li) return; const [b, inp] = li.children; if (inp.value !== x.text) inp.value = x.text; b.style.background = COLORS[x.color][1]; b.style.color = COLORS[x.color][3]; });
    let c = {}; for (const x of P.marks) { c[x.t] = (c[x.t] || 0) + 1; els.get(x.id)?.setAttribute("aria-label", `${KINDS[x.t][0]} ${c[x.t]}, ${COLORS[x.color][0].toLowerCase()}${x.text.trim() ? `: ${x.text.trim()}` : ", no words"}`); }
  }

  /* Saving, and passing it on without saving first */
  async function build(fn) { if (saving || !P) return; shut(); saving = true; state(); work.inert = true; try { m.set(0.4, "Making the picture"); await tick(); const o = await make(P); m.done(); await fn(o); } catch (e) { m.fail(e, false); } finally { saving = false; work.inert = false; state(); } }
  const link = (id, name, o) => el("button.lnk", { type: "button", onclick: (e) => send(id, o, e.currentTarget) }, name);
  async function send(id, o, b) { b.disabled = true; const was = P?.dirty; if (P) P.dirty = false; try { await handTo(document.documentElement.dataset.base + id + "/", [o]); } catch { if (P) P.dirty = was; toast("This browser could not pass the picture on. Save it, then open the other tool and add it there."); } b.disabled = false; }
  const passOn = (id, b) => (P?.marks.length ? build((o) => send(id, o, b)) : P && send(id, { name: P.name, blob: P.file }, b));
  function save() {
    if (P && !P.marks.length) return m.fail(new UserError("There is nothing on the picture yet. Put an arrow, a circle, words or a number on it first."), false);
    build((o) => {
      const n = P.marks.length, left = P.list ? numbers(P).length - named(P).length : 0, lost = !P.list && named(P).length; P.dirty = false;
      results(res, [o], { did: `Put ${plural(n, "mark")} on it`, note: `Your marks are part of the new picture and cannot be moved in it. The old picture is not changed. The place and time stored inside a photo are not carried over.${left ? ` ${left === 1 ? "One number has" : left + " numbers have"} no name, so ${left === 1 ? "it is" : "they are"} not in the list.` : ""}${lost ? " The names of the numbers were left out, as you chose." : ""}`, html: el("p.next", {}, el("b", {}, "Next: "), link("image-to-pdf", "Make it a PDF", o), link("compress-image", "Make it smaller", o), link("hide-in-photo", "Hide a face or a number", o)) });
      [...res.querySelectorAll(".acts .btn")].find((b) => /^Download/.test(b.textContent))?.click();
    });
  }
  return { take: dz.take };
}
export default { "arrows-on-pictures": { mount } };
