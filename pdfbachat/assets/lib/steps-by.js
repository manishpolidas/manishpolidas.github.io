// The row of buttons that moves and sizes the thing in hand, so that nothing has to be held and dragged. Each tap is one step. Used by editor.js only.
// Positions are points from the top left of the page as seen, so "Up" is up for the eye on a turned page too.
import { el } from "./core.js";
import { dialog, field } from "./ui.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), MM = 72 / 25.4, TWICE = 500, NEAR = 20;
const RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/, words = (s) => (s.match(/\p{L}/gu) || []);
export const fromRight = (s) => { const l = words(s); return l.length > 0 && l.filter((c) => RTL.test(c)).length > l.length / 2; };

/* ---------- Double taps: the second one never answers something that came up under the finger with the first ---------- */
let last = null, before = null;
addEventListener("pointerdown", (e) => { before = last; last = { x: e.clientX, y: e.clientY, t: performance.now() }; }, true);
const twin = () => !!before && last.t - before.t < TWICE && Math.hypot(last.x - before.x, last.y - before.y) < NEAR;
/** what: a note made with touched() when something changed. True when this tap is the second of a double tap that began with that change. */
export const touched = () => ({ at: last }), again = (what) => !!what?.at && what.at === before && twin();
/** Buttons of a question that a double tap can not answer: the first tap opened it. */
export const calm = (l) => { const from = touched(); return l.map((b) => ({ ...b, value: () => (again(from) ? false : b.value ? b.value() : null) })); };

/* ---------- Lengths: millimetres, or inches where the paper is Letter or Legal ---------- */
const inches = (p) => Math.abs(Math.min(p.w, p.h) - 612) < 2;
const STEPS = [[[0.5 * MM, "0.5 mm"], [2 * MM, "2 mm"], [10 * MM, "10 mm"]], [[72 / 16, "1/16 inch"], [9, "1/8 inch"], [36, "1/2 inch"]]], LETTERS = [0.5, 1, 4], DEG = [1, 5, 15];
const show = (v, p, fine) => (inches(p) ? String(Math.round((v / 72) * 100) / 100) : String(Math.round((v / MM) * (fine ? 10 : 1)) / (fine ? 10 : 1))), unit = (p) => (inches(p) ? "inches" : "mm");
/** A number as people type it: comma or point, digits of any script. */
export const number = (s) => { const t = String(s).trim().replace(/\p{Nd}/gu, (c) => { const k = c.codePointAt(0); let n = 0; while (n < 9 && /\p{Nd}/u.test(String.fromCodePoint(k - n - 1))) n++; return n; }).replace(/[,\u066B]/, "."); return /^\d*\.?\d+$/.test(t) ? +t : NaN; };
/** Things that stand on a line and keep their foot there when they grow. */
const standing = (o) => o.t === "img" || o.t === "stamp" || !!o.solid || /^f(text|drop)$/.test(o.k);
/** On a computer the row starts with two buttons. Once opened it stays open. */
const KEEP = "pb-moves", wasOpen = () => { try { return localStorage.getItem(KEEP) === "1"; } catch { return false; } }, keepOpen = (on) => { try { on ? localStorage.setItem(KEEP, "1") : localStorage.removeItem(KEEP); } catch {} };
let size = 1, told = false; // the step, and the hint about the arrow keys, for this visit

/* ---------- A line on the page near the tap, seen in the drawn picture, so it is found in scans too ---------- */
/** -> the height of the line, or null. Looks 10 mm up and down for a thin line at least 36 points long with clear paper above. */
export function lineNear(p, x, y, w) {
  const c = p.cv, k = c?.scale; if (!k) return null;
  const x0 = Math.max(0, x - 14), x1 = Math.min(p.w, x + clamp(w, 60, 220)), y0 = Math.max(0, y - 10 * MM), y1 = Math.min(p.h, y + 10 * MM), X = Math.floor(x0 * k), Y = Math.floor(y0 * k), W = Math.min(c.width - X, Math.ceil((x1 - x0) * k)), H = Math.min(c.height - Y, Math.ceil((y1 - y0) * k)); if (W < 8 || H < 4) return null;
  const d = c.getContext("2d").getImageData(X, Y, W, H).data, tone = new Uint32Array(256), lum = new Uint8Array(W * H); for (let i = 0; i < lum.length; i++) tone[(lum[i] = (d[i * 4] * 3 + d[i * 4 + 1] * 6 + d[i * 4 + 2]) / 10)]++;
  const paper = tone.indexOf(Math.max(...tone)), dark = (i) => Math.abs(lum[i] - paper) > 45, gap = 3.5 * k; let best = null;
  const run = (r) => { let a = -1, e = -1, n = 0, top = [0, 0, 0]; for (let i = 0; i <= W; i++) { if (i < W && dark(r * W + i)) { if (a < 0) (a = i), (n = 0); e = i; n++; } else if (a >= 0 && (i === W || i - e > gap)) { if (e - a > top[1] - top[0]) top = [a, e + 1, n]; a = -1; } } return top; };
  const ink = (r, a, b) => { if (r < 0 || r >= H) return 0; let n = 0; for (let i = a; i < b; i++) n += dark(r * W + i); return n / (b - a); };
  for (let r = 0; r < H; r++) {
    const [a, b, n] = run(r); if (b - a < 36 * k || n < (b - a) * 0.3) continue; if (r && ink(r - 1, a, b) > 0.28) continue; // the first row of it only
    let e = r; while (e + 1 < H && ink(e + 1, a, b) > 0.28) e++; if (e - r + 1 > 3 * k + 1) continue; // a filled area
    if ([2, 3.5, 5].some((q) => ink(Math.round(r - q * k), a, b) > 0.12)) continue; // words stand on it: an underline
    const at = y0 + (r + 0.5) / k; if (best == null || Math.abs(at - y) < Math.abs(best - y)) best = at;
  }
  return best;
}

/** The editor at the top of the window: --top is the room its style leaves above it. */
export const atTop = (n) => scrollBy({ top: n.getBoundingClientRect().top - (parseFloat(getComputedStyle(n).getPropertyValue("--top")) || 4), behavior: "instant" });
/** api: {held, free, fit, group, handles, min, turn, lineBox, base, icon, isAim} from the editor. -> {head: for the settings bar, say, show, sync, moved, ...} */
export function stepsBy(ed, v, api) {
  const { held, icon } = api, S = v.stage, col = S.parentNode, nav = col.lastChild;
  let end = null, face = "main", id = null, foot = null, mode = "", wide = wasOpen(), via = false, skip = false, from = null, moves = 0, busyT, noteT, lineT, quiet = 0;
  const pageOf = (o) => v.pages[o.p], step = (o) => STEPS[+inches(pageOf(o))][size];
  const voice = el("p.vh", { role: "status" }), tell = (t) => { clearTimeout(busyT); busyT = setTimeout(() => { voice.textContent = ""; voice.textContent = t; }, 150); };

  /* the box around a thing as it lies, also when it is turned */
  const around = (o) => { const a = ((o.r || 0) * Math.PI) / 180, c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a)), w = o.w * c + o.h * s, h = o.w * s + o.h * c; return { x: o.x + o.w / 2 - w / 2, y: o.y + o.h / 2 - h / 2, w, h }; };
  /** Keep it on the page. What already hangs over the edge is not pulled back, only never pushed further. */
  const onPage = (n, was = n) => { const p = pageOf(n), b = around(n), a = around(was), x = clamp(b.x, Math.min(0, a.x, p.w - b.w), Math.max(p.w - b.w, a.x, 0)), y = clamp(b.y, Math.min(0, a.y, p.h - b.h), Math.max(p.h - b.h, a.y, 0)); return { x: n.x + x - b.x, y: n.y + y - b.y }; };
  const inPage = (n) => { const p = pageOf(n), b = around(n); return { x: n.x + clamp(b.x, 0, Math.max(0, p.w - b.w)) - b.x, y: n.y + clamp(b.y, 0, Math.max(0, p.h - b.h)) - b.y }; };
  const ends = (o) => o.pts.map((c) => ({ x: o.x + c[0], y: o.y + c[1] }));

  /* what one step would do: the change, or null at the edge */
  function moving(o, dx, dy) {
    const s = step(o)[0], p = pageOf(o);
    if (end != null && o.t === "line") { const q = ends(o), e = q[end], x = clamp(e.x + dx * s, Math.min(0, e.x), Math.max(p.w, e.x)), y = clamp(e.y + dy * s, Math.min(0, e.y), Math.max(p.h, e.y)); if (Math.hypot(x - e.x, y - e.y) < 0.02) return null; q[end] = { x, y }; return api.lineBox(...q); }
    const b = around(o), x = dx < 0 ? Math.max(Math.min(0, b.x), b.x - s) : dx > 0 ? Math.min(Math.max(p.w - b.w, b.x), b.x + s) : b.x, y = dy < 0 ? Math.max(Math.min(0, b.y), b.y - s) : dy > 0 ? Math.min(Math.max(p.h - b.h, b.y), b.y + s) : b.y;
    return Math.hypot(x - b.x, y - b.y) < 0.02 ? null : { x: o.x + x - b.x, y: o.y + y - b.y };
  }
  function sizing(o, d) {
    const p = pageOf(o); if (!api.handles(o).length) return null;
    if (o.t === "text") {
      const s = clamp(Math.round((o.size + d * LETTERS[size]) * 100) / 100, 3, 400); if (Math.abs(s - o.size) < 0.01) return null;
      const n = api.fit({ ...o, size: s }), b = around(n); if (d > 0 && (b.w > p.w || b.h > p.h)) return null;
      const one = n.h < s * 1.5 && o.h < o.size * 1.5, right = o.align === "right" || (o.align !== "center" && fromRight(o.text)), at = o.r ? { x: o.x + (o.w - n.w) / 2, y: o.y + (o.h - n.h) / 2 } : { x: o.align === "center" ? o.x + (o.w - n.w) / 2 : right ? o.x + o.w - n.w : o.x, y: one ? o.y + api.base(o) * (o.size - s) : o.y }; // the letters stay on their line
      return { size: s, ...onPage({ ...n, ...at }, o) };
    }
    const g = step(o)[0] * d, min = api.min(o);
    if (o.t === "mark") { const w = clamp(o.w + g, min, p.w); if (Math.abs(w - o.w) < 0.02) return null; return { w, ...onPage({ ...o, w, x: o.rtl ? o.x + o.w - w : o.x }, o) }; } // over words it gets longer, not higher
    const long = Math.max(o.w, o.h), low = o.t === "line" ? 6 / long : Math.min(1, min / Math.max(0.01, Math.min(o.w, o.h))), b = around(o), top = Math.max(1, Math.min(p.w / b.w, p.h / b.h)), k = clamp((long + g) / long, low, top); if (Math.abs(k - 1) < 0.001) return null;
    const w = o.w * k, h = o.h * k, stands = !o.r && standing(o), x = stands ? o.x : o.x + (o.w - w) / 2, y = stands ? o.y + o.h - h : o.y + (o.h - h) / 2; // a signature stays on its line
    const n = { w, h, x, y, ...(o.pts && { pts: o.pts.map((c) => c.map((u) => u * k)) }) }; return { ...n, ...onPage({ ...o, ...n }, o) };
  }
  const where = (o) => { const p = pageOf(o), q = end != null && o.t === "line" ? ends(o)[end] : around(o), t = size === 0; return `${show(q.x, p, t)} ${unit(p)} from the left, ${show(q.y, p, t)} ${unit(p)} from the top`; };
  const big = (o) => (o.t === "text" ? `Letters ${o.size} points` : `${show(o.w, pageOf(o), true)} by ${show(o.h, pageOf(o), true)} ${unit(pageOf(o))}`);

  /** One tap. Taps of the same kind within two seconds are one undo. */
  function act(kind, f, after) {
    ed.stopEdit(); const o = held(); if (!o) return; const c = f(o);
    if (!c) { const none = !api.handles(o).length; return hint(none && /size/.test(kind) ? "The size of this one is fixed." : kind === "size-1" ? "It cannot get smaller." : "At the edge.", 1600); }
    ed.put(o.id, c); api.group(kind + o.id + end); const n = held(); if (!n) return; see(); lines(n); tell(after(n)); if (o.t === "text" && /size/.test(kind)) api.refresh();
  }

  /* thin lines to the edges of the page, for a second after each step */
  const gx = el("i.ndg-gx"), gy = el("i.ndg-gy");
  function lines(o) {
    const p = pageOf(o), z = v.z, q = end != null && o.t === "line" ? { ...ends(o)[end], w: 0, h: 0 } : around(o); clearTimeout(lineT); p.top.append(gx, gy);
    Object.assign(gx.style, { width: Math.max(0, q.x * z) + "px", top: (q.y + q.h / 2) * z + "px" }); Object.assign(gy.style, { height: Math.max(0, q.y * z) + "px", left: (q.x + q.w / 2) * z + "px" });
    lineT = setTimeout(() => { gx.remove(); gy.remove(); }, 1000);
  }

  /** The thing stays in view: over the row on a phone, and inside the part of the pages that is on screen. */
  function see(twice) {
    if (ed.typing) return; const o = held(), f = api.frameOf(); if (!o || !f) return;
    const s = S.getBoundingClientRect(), r = f.getBoundingClientRect(), bar = document.querySelector("#tool .run")?.getBoundingClientRect(), low = Math.min(s.bottom, foot && !row.hidden ? row.getBoundingClientRect().top : innerHeight, bar?.height && bar.top > 0 ? bar.top : innerHeight) - 8, bars = ed.box.firstChild.getBoundingClientRect(), high = Math.max(s.top, bars.bottom, 0) + 8, up = mode === "low" && ed.box.getBoundingClientRect().top > 8;
    if ((low - high < 120 || up) && !twice) { atTop(ed.box); return see(true); } // the pages were out of the window
    if (low - high < 40) return; const dy = r.height > low - high ? (r.bottom < high + 20 || r.top > low - 20 ? r.top - high : 0) : r.bottom > low ? r.bottom - low : r.top < high ? r.top - high : 0, l = s.left + 8, w = S.clientWidth - 16, dx = r.width > w ? 0 : r.right > l + w ? r.right - l - w : r.left < l ? r.left - l : 0;
    if (dy) S.scrollTop += dy; if (dx) S.scrollLeft += dx;
  }

  /* a word over the pages, for a few seconds */
  const note = el("div.ndg-note", { hidden: true }); col.append(note);
  function hint(t, ms = 6000, undo) {
    clearTimeout(noteT); const f = api.frameOf()?.getBoundingClientRect(), s = S.getBoundingClientRect(), high = f && f.top + f.height / 2 > (s.top + Math.min(s.bottom, innerHeight)) / 2, c = col.getBoundingClientRect();
    note.replaceChildren(...[el("span", {}, t), undo && el("button.lnk", { type: "button", onclick: () => { if (undo.run) { note.hidden = true; return undo.run(); } ed.undo(); hint("Put back.", 1600); } }, undo.label || "Undo")].filter(Boolean)); note.hidden = false;
    Object.assign(note.style, high ? { top: Math.max(0, -c.top) + 8 + "px", bottom: "auto" } : { top: "auto", bottom: Math.max(c.bottom - s.bottom, c.bottom - innerHeight + 100, foot && !row.hidden ? c.bottom - row.getBoundingClientRect().top : 0) + 8 + "px" });
    tell(t); noteT = setTimeout(() => (note.hidden = true), ms);
  }

  /* ---------- The row ---------- */
  const off = (b, x) => (x ? b.setAttribute("aria-disabled", "true") : b.removeAttribute("aria-disabled"));
  const pic = (i, t, name, f) => el("button.ndg-b", { type: "button", "aria-label": name, title: name, onclick: f }, icon(i), el("span", {}, t)), btn = (t, f, at = {}) => el("button.ndg-t", { type: "button", ...at, onclick: f }, t);
  const move = (dx, dy) => () => act(`move${dx},${dy}`, (o) => moving(o, dx, dy), where), grow = (d) => () => act("size" + d, (o) => sizing(o, d), big);
  const B = { l: pic("left", "Left", "Move left", move(-1, 0)), u: pic("up", "Up", "Move up", move(0, -1)), d: pic("down", "Down", "Move down", move(0, 1)), r: pic("right", "Right", "Move right", move(1, 0)), s: pic("minus", "Smaller", "Smaller", grow(-1)), g: pic("plus", "Larger", "Larger", grow(1)), x: pic("bin", "Delete", "Delete", () => { ed.stopEdit(); ed.del(); S.focus({ preventScroll: true }); }), ok: pic("tick", "Done", "Done", done) };
  const to = btn("Move to", () => aim()), st = btn("", () => { size = (size + 1) % 3; sync(); tell(st.textContent); }), more = btn("More moves", () => turn("more"), { "aria-expanded": "false" });
  const unfold = btn("Move with buttons", () => { wide = true; keepOpen(true); from = touched(); sync(); B.l.focus({ preventScroll: true }); });
  B.ok.classList.add("ndg-ok"); B.x.classList.add("ndg-x"); const seven = el("div.ndg-7", {}, B.l, B.u, B.d, B.r, B.s, B.g), three = el("div.ndg-3", {}, to, unfold, st, more, B.x, B.ok), main = el("div.ndg-f", {}, seven, three);
  const spin = (d) => () => act("turn" + d, (o) => ({ r: ((((o.r || 0) + d * DEG[size]) % 360) + 360) % 360 }), (o) => `Turned ${Math.round(o.r)} degrees`);
  const M = {
    tl: btn("Turn left", spin(-1)), tr: btn("Turn right", spin(1)), lv: btn("Level", () => { act("level", () => ({ r: 0 }), () => "Level"); }),
    mid: btn("To the middle", () => act("middle", (o) => { const b = around(o), x = o.x + (pageOf(o).w - b.w) / 2 - b.x; return { x }; }, (o) => `In the middle, ${where(o)}`)),
    end: btn("", () => { end = end == null ? 0 : end === 0 ? 1 : null; sync(); tell(M.end.textContent); const o = held(); if (end != null) lines(o); }),
    all: btn("Copy to pages", () => ed.spread()), ex: btn("Exact size", exact), few: btn("Fewer buttons", () => { wide = false; keepOpen(false); turn("main", unfold); }), back: btn("Back", () => turn("main", more)),
  };
  const extra = el("div.ndg-f.ndg-w", { hidden: true }, Object.values(M));
  const said = el("p.ndg-say"), un = btn("Undo", () => { if (moves > 0) { moves--; ed.undo(); said.textContent = "Tap where it should go."; tell("Put back."); sync(); see(); } }), keep = btn("Cancel", () => turn("main", to));
  const page = (d) => () => S.scrollBy({ top: d * (innerHeight < 480 ? 140 : S.clientHeight * 0.6) });
  const line = btn("", () => { if (ed.line?.()?.run()) landed("On the line."); }, { class: "ndg-t ndg-go1" }); // the way to a signing line that was found
  const goes = el("div.ndg-f.ndg-w", { hidden: true }, said, line, un, btn("Show higher", page(-1)), btn("Show lower", page(1)), keep);
  const row = el("div.ndg", { role: "group", "aria-label": "Move and size without dragging", hidden: true }, main, extra, goes);
  const FACE = { main, more: extra, aim: goes };
  /** Taps on something that has only just come up under the finger do not count. */
  const guard = (e) => { if (e.detail && again(from)) { e.preventDefault(); e.stopPropagation(); } };

  function turn(f, focus) { if (f === face) return; face = f; from = touched(); for (const k in FACE) FACE[k].hidden = k !== f; more.setAttribute("aria-expanded", String(f === "more")); S.classList.toggle("ndg-aim", f === "aim"); ed.box.classList.toggle("ndg-m", f === "more"); ed.box.classList.toggle("ndg-go", f === "aim"); sync(); requestAnimationFrame(() => see()); if (focus) focus.focus({ preventScroll: true }); else (f === "more" ? extra.querySelector("button:not([hidden])") : f === "aim" ? keep : null)?.focus({ preventScroll: true }); }
  function done() { turn("main"); end = null; api.free(); S.focus({ preventScroll: true }); }
  function sync() {
    const o = held(); if (!o || row.hidden) return; const some = [[B.l, moving(o, -1, 0)], [B.u, moving(o, 0, -1)], [B.d, moving(o, 0, 1)], [B.r, moving(o, 1, 0)], [B.s, sizing(o, -1)], [B.g, sizing(o, 1)]]; for (const [b, c] of some) off(b, !c);
    const t = "Step: " + step(o)[1]; if (st.textContent !== t) st.textContent = t; const hs = api.handles(o), rot = hs.includes("rot");
    M.tl.hidden = M.tr.hidden = !rot; M.lv.hidden = !rot; off(M.lv, !o.r); M.end.hidden = o.t !== "line"; M.end.textContent = end == null ? "Moves: whole line" : end === 0 ? "Moves: first end" : "Moves: other end"; M.all.hidden = mode !== "foot" || v.n < 2 || !!o.cov; M.few.hidden = mode !== "top"; const folded = mode === "top" && !wide; seven.hidden = st.hidden = more.hidden = B.ok.hidden = folded; B.x.hidden = mode === "top"; const go = face === "aim" && end == null ? ed.line?.() : null; line.hidden = !go; if (go) line.textContent = go.label; unfold.hidden = !folded; M.ex.hidden = !hs.length || o.t === "line"; off(un, moves < 1);
    api.frameOf()?.querySelectorAll(".h-p0,.h-p1").forEach((h) => h.classList.toggle("ndg-e", h.dataset.h === "p" + end));
  }
  /** Where the row stands: on a phone in place of the page buttons ("foot"), on a phone held sideways in place of the settings ("low"), else in the bar of settings ("top"). */
  function place() {
    const z = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--z")) || 1, m = innerHeight < 480 ? "low" : matchMedia("(max-width:640px)").matches || (ed.box?.clientWidth || 999) < 800 * z ? "foot" : "top"; if (m === mode) return; mode = m; foot = m === "foot"; const hot = row.contains(document.activeElement) ? document.activeElement : null;
    foot ? nav.before(row) : head.append(row); for (const k of ["top", "foot", "low"]) ed.box.classList.toggle("ndg-" + k, k === m); nav.classList.toggle("ndg-off", foot && !row.hidden); sync(); hot?.focus({ preventScroll: true }); if (!row.hidden) requestAnimationFrame(() => see());
  }
  /** Called whenever another thing, or none, is in hand. */
  function show1() {
    const o = held(), now = o ? o.id : null; if (now === id) return sync(); const was = id; id = now; end = null; from = touched(); moves = 0; if (face !== "main") { face = "main"; for (const k in FACE) FACE[k].hidden = k !== "main"; S.classList.remove("ndg-aim"); ed.box.classList.remove("ndg-m", "ndg-go"); more.setAttribute("aria-expanded", "false"); }
    if (!o && row.contains(document.activeElement)) S.focus({ preventScroll: true });
    place(); row.hidden = !o; ed.box.classList.toggle("ndg-on", !!o); nav.classList.toggle("ndg-off", !!foot && !!o); if (foot && o) { const b = document.querySelector("#tool .run"); row.style.bottom = b ? b.offsetHeight + "px" : 0; } if (!o) { gx.remove(); gy.remove(); return; } sync();
    if (!was && !told && matchMedia("(hover:hover) and (pointer:fine)").matches) { told = true; hint("The arrow keys move it, with Shift further."); }
  }

  /* ---------- Move to: tap where it should go ---------- */
  function aim() { ed.stopEdit(); if (!held()) return; moves = 0; said.textContent = end != null ? "Tap where this end should go." : "Tap where it should go."; keep.textContent = "Cancel"; turn("aim"); tell(said.textContent); }
  /** p, a: the page and the point of the tap. The left foot of the thing goes there, for words from right to left the right foot, for ticks the middle. */
  async function land(p, a) {
    const o = held(); if (!o || face !== "aim") return; const say = (t) => { said.textContent = t; tell(t); };
    if (o.cov && p.i !== o.p) return say("This text has to stay on its page. Tap there.");
    if (end != null && o.t === "line") { if (p.i !== o.p) return say("Both ends stay on one page. Tap there."); const q = ends(o); q[end] = { x: clamp(a.x, 0, p.w), y: clamp(a.y, 0, p.h) }; ed.put(o.id, api.lineBox(...q)); return landed("There. Tap again to change it."); }
    if (o.t === "flag") { const m = ed.tools.flag.make({ p: p.i, x: a.x, y: a.y, k: o.k, text: o.text }); ed.put(o.id, { p: p.i, x: m.x, y: m.y, side: m.side }); return landed("There. Tap again to change it."); }
    const middle = /^(sym|note|line)$/.test(o.t) || /^f(check|radio)$/.test(o.k); let right = o.t === "text" && fromRight(o.text);
    if (o.t !== "text" && !middle && (o.solid || o.t === "img")) try { const t = await Promise.race([v.text(p), new Promise((r) => setTimeout(r, 400))]); right = !!t && fromRight(t.rows.flatMap((r) => r.segs.map((s) => s.text)).join(" ")); } catch {} // a form that reads from the right: the signature ends at the tap
    if (held()?.id !== o.id || face !== "aim") return;
    const b = around(o), foot0 = o.t === "text" && !o.r ? o.h - api.base(o) * o.size - (Math.round(o.h / (1.2 * o.size)) - 1) * 1.2 * o.size : 0; let y = a.y, on = false;
    if (!middle && o.t !== "rect" && o.t !== "ellipse" && o.t !== "mark" && o.t !== "box") { const l = lineNear(p, right ? a.x - b.w : a.x, a.y, b.w); if (l != null) { y = l - 0.5; on = true; } }
    const n = { ...o, p: p.i, x: o.x - b.x + (middle ? a.x - b.w / 2 : right ? a.x - b.w : a.x), y: o.y - b.y + (middle ? a.y - b.h / 2 : y - b.h + foot0) }, c = inPage(n), cut = Math.hypot(c.x - n.x, c.y - n.y) > 1;
    ed.put(o.id, { p: p.i, ...c }); landed(cut ? "At the edge of the page. Tap again to change it." : `${on ? "On the line." : "There."} Tap again to change it.`);
  }
  function landed(t) { api.commit(); moves++; said.textContent = t; keep.textContent = "Keep it here"; from = touched(); lines(held()); sync(); tell(`${t} ${where(held())}`); requestAnimationFrame(() => see()); }
  /* Taps for "Move to" are taken before anything else on the pages sees them. */
  let tap = null, spent = 0;
  S.addEventListener("pointerdown", (e) => {
    if (face !== "aim" || e.button) return; const p = e.target.closest(".pg")?.page; e.stopPropagation(); if (e.pointerType !== "touch") e.preventDefault(); tap = null; if (p && !again(from) && e.isPrimary) tap = { id: e.pointerId, p, a: v.at(e, p), x: e.clientX, y: e.clientY }; spent = performance.now();
  }, true);
  S.addEventListener("mousedown", (e) => { if (face === "aim" && e.target.closest(".pg")) e.preventDefault(); }, true); // else the thing under the pointer would be picked up
  S.addEventListener("pointerup", (e) => { const t = tap; if (!t || t.id !== e.pointerId) return; tap = null; spent = performance.now(); e.stopPropagation(); if (Math.hypot(e.clientX - t.x, e.clientY - t.y) < 16) land(t.p, t.a); }, true);
  S.addEventListener("pointercancel", () => (tap = null), true); v.listen("pinch", () => (tap = null));
  for (const k of ["click", "dblclick"]) S.addEventListener(k, (e) => { if (performance.now() - spent < 700 && face === "aim") { e.stopPropagation(); e.preventDefault(); } }, true);

  /* ---------- More ---------- */
  async function exact() {
    ed.stopEdit(); const o = held(); if (!o) return; const p = pageOf(o), u = inches(p) ? 72 : MM, text = o.t === "text", lock = /^(img|ink|sym)$/.test(o.t), show2 = (x) => String(Math.round((x / u) * 100) / 100);
    const inp = (val) => el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: val }), w = inp(show2(o.w)), h = inp(text ? String(o.size) : show2(o.h)), bad = el("p.bad", { hidden: true, role: "alert" });
    if (lock) { w.oninput = () => { const n = number(w.value); if (n > 0) h.value = show2((n * u * o.h) / o.w); }; h.oninput = () => { const n = number(h.value); if (n > 0) w.value = show2((n * u * o.w) / o.h); }; }
    const fail = (t) => { bad.textContent = t; bad.hidden = false; return false; }, un1 = unit(p), w0 = w.value, h0 = h.value;
    const c = await dialog("Exact size", el("div", {}, field(`Width in ${un1}`, w), field(text ? "Letters in points" : `Height in ${un1}`, h), lock && el("p.small", {}, "The shape is kept, so one changes with the other."), bad), calm([{ label: "Use this size", value: () => {
      const W = number(w.value) * u, H = number(h.value) * (text ? 1 : u), same = Math.max(api.min(o), 1); if (!(W > 0) || !(H > 0)) return fail("Type a number, such as 40 or 12.5.");
      if (W > p.w + 0.5 || (!text && H > p.h + 0.5)) return fail(`That is larger than the page. It is ${show2(p.w)} by ${show2(p.h)} ${un1}.`); if (text ? H < 3 || H > 400 : Math.min(W, H) < same) return fail(text ? "Letters can be 3 to 400 points." : "That is too small to see."); if (w.value === w0 && h.value === h0) return null;
      if (text) return { size: Math.round(H * 100) / 100, ...(w.value !== w0 && { fix: true, w: W }) }; const k = W / o.w; return lock ? { w: W, h: o.h * k } : { w: W, h: H };
    } }, { label: "Cancel", ghost: true, value: () => null }]));
    if (!c || held()?.id !== o.id) return M.ex.focus({ preventScroll: true }); const n = api.fit({ ...o, ...c }), stands = !text && !o.r && standing(o); ed.put(o.id, { ...c, ...inPage({ ...n, x: o.x, y: stands ? o.y + o.h - n.h : o.y }) }); api.commit(); api.refresh(); see(); lines(held()); tell(big(held())); M.ex.focus({ preventScroll: true });
  }

  ed.onchange(() => { if (note.querySelector("button")) note.hidden = true; }); // its "Undo" would take back something else now
  /* Tab goes from the thing to its row, and from the end of the row on to what comes after the thing. */
  const keys = () => [...row.querySelectorAll("button")].filter((b) => b.offsetWidth);
  S.addEventListener("keydown", (e) => { const o = held(), n = e.target; if (e.key !== "Tab" || e.shiftKey || !o || n.oid !== o.id || skip || row.hidden) return; e.preventDefault(); e.stopPropagation(); via = true; keys()[0].focus({ preventScroll: true }); });
  row.addEventListener("keydown", (e) => { if (e.key !== "Tab" || !via) return; const l = keys(), n = api.nodeOf(); if (!n || document.activeElement !== (e.shiftKey ? l[0] : l.at(-1))) return; if (e.shiftKey) { e.preventDefault(); via = false; return n.focus({ preventScroll: true }); } via = false; skip = true; n.focus({ preventScroll: true }); setTimeout(() => (skip = false)); }); // the browser itself then goes on from the thing
  const head = el("div.ndg-head"); for (const n of [nav, row]) n.addEventListener("click", guard, true);
  let run = null, known = null; const ro = new ResizeObserver(() => { run ||= ed.box.closest(".plate")?.querySelector(".run"); if (run && !known) ro.observe((known = run)); if (run?.offsetHeight) ed.box.style.setProperty("--run", run.offsetHeight + "px"); place(); }), turned = () => place(); addEventListener("resize", turned); v.listen("end", () => { removeEventListener("resize", turned); ro.disconnect(); clearTimeout(noteT); clearTimeout(lineT); clearTimeout(busyT); });
  return { head, voice, guard, show: show1, sync, see, hint, hush: () => (note.hidden = true), start: () => ro.observe(ed.box), get aiming() { return face === "aim"; }, get mode() { return mode; }, aim, cancel: () => turn("main", to), changed: () => (from = touched()) };
}
