// Whiteboard: an endless canvas kept in this browser, with optional direct sharing (rtc.js).
import { L, el, uid, out, esc, openJs, render, pages, loadImage, toBytes, emptyCanvas, drawLine, savePdf, rgbOf, plural, UserError, intake } from "./core.js";
import { saveAs, toast, dialog, askPassword, errorText, pickPages } from "./ui.js";
import { button, put } from "./kit.js";
import { connector, talker } from "./rtc.js";

const FONT = "Arial, 'Liberation Sans', 'Nirmala UI', 'Noto Sans Devanagari', sans-serif", LH = 1.3, PAD = 10;
const INK = ["#17130F", "#D72814", "#A93B00", "#E0A100", "#0B6638", "#005ADC", "#7A2FB5", "#6F675C"], NOTE = ["#FFE08A", "#FFC2B0", "#BFE6C8", "#BBD7FF", "#E3CDF7", "#FFFFFF"];
const TOOLS = [["select", "Select", "V", "M5 3l13 9-6 1L9 19z"], ["hand", "Move the board", "H", "M12 3v18M3 12h18M9 6l3-3 3 3M9 18l3 3 3-3M6 9l-3 3 3 3M18 9l3 3-3 3"], ["pen", "Pen", "P", "M4 20l1-5L16 4l4 4L9 19z"], ["hi", "Highlighter", "M", "M4 20h7M8 16l-2-2L15 4l5 5-10 9z"], ["erase", "Eraser", "E", "M4 15L14 5l6 6-9 9H8zM12 20h8"], ["line", "Line", "L", "M4 20L20 4"], ["arrow", "Arrow", "A", "M4 20L20 4M12 4h8v8"], ["rect", "Box", "R", "M4 6h16v12H4z"], ["oval", "Oval", "O", "M3 12a9 6 0 1 0 18 0a9 6 0 1 0-18 0"], ["text", "Text", "T", "M5 6V4h14v2M12 4v16M9 20h6"], ["note", "Sticky note", "N", "M4 4h16v11l-5 5H4zM20 15h-5v5"]];
const R1 = (n) => Math.round(n * 10) / 10;

/* ---------- Storage ---------- */
const db = () => new Promise((r, j) => { const q = indexedDB.open("pdfbachat-board", 1); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onsuccess = () => r(q.result); q.onerror = () => j(q.error); });
const kv = async (mode, fn) => { const d = await db(); try { return await new Promise((r, j) => { const t = d.transaction("kv", mode), q = fn(t.objectStore("kv")); t.oncomplete = () => r(q.result); t.onerror = t.onabort = () => j(t.error); }); } finally { d.close(); } };

/* ---------- Objects ---------- */
/** Only well formed objects are taken from storage or from another person. */
const NUM = (v, m = 1e7) => typeof v === "number" && isFinite(v) && Math.abs(v) <= m, COL = (c) => typeof c === "string" && /^#[0-9a-f]{6}$/i.test(c), ID = (s) => typeof s === "string" && /^\w{1,40}$/.test(s);
export function valid(o) {
  if (!o || !ID(o.id) || !NUM(o.v, 1e14) || (o.u != null && !ID(o.u))) return false;
  if (o.del) return true;
  if (o.o != null && !NUM(o.o, 1e14)) return false;
  if (o.t === "pen" || o.t === "hi") return Array.isArray(o.p) && o.p.length >= 2 && o.p.length <= 40000 && o.p.length % 2 === 0 && o.p.every((x) => NUM(x)) && COL(o.c) && NUM(o.s, 200);
  if (o.t === "line" || o.t === "arrow") return [o.x, o.y, o.x2, o.y2].every((x) => NUM(x)) && COL(o.c) && NUM(o.s, 200);
  if (o.t === "text") return NUM(o.x) && NUM(o.y) && COL(o.c) && NUM(o.z, 2000) && o.z > 0 && typeof o.text === "string" && o.text.length < 20000;
  if (!(NUM(o.x) && NUM(o.y) && NUM(o.W) && NUM(o.H) && o.W > 0 && o.H > 0)) return false;
  if (o.t === "rect" || o.t === "oval") return COL(o.c) && NUM(o.s, 200);
  if (o.t === "note") return COL(o.c) && typeof o.text === "string" && o.text.length < 20000;
  return o.t === "img" && typeof o.src === "string" && o.src.length < 2e7 && /^data:image\/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$/.test(o.src);
}
const mc = document.createElement("canvas").getContext("2d"), width = (s, z) => { mc.font = `${z}px ${FONT}`; return mc.measureText(s).width; };
function wrap(text, w, z) {
  const r = [];
  for (const l of text.split("\n")) {
    let s = "";
    for (let t of l.split(/(?<=\s)/)) {
      while (width(t, z) > w && t.length > 1) { let k = t.length - 1; while (k > 1 && (width(s + t.slice(0, k), z) > w || /^[\uDC00-\uDFFF\u200D\p{M}]/u.test(t.slice(k)) || /[\u200D\u094D]$/.test(t.slice(0, k)))) k--; r.push(s + t.slice(0, k)); s = ""; t = t.slice(k); }
      if (s && width((s + t).trimEnd(), z) > w) { r.push(s); s = t; } else s += t;
    }
    r.push(s);
  }
  return r;
}
const noteText = (o) => { let z = 20, l; for (; z > 9; z--) { l = wrap(o.text, o.W - 2 * PAD, z); if (l.length * z * LH <= o.H - 2 * PAD) break; } return { z, l }; };
export function bounds(o) {
  if (o.p) { let a = Infinity, b = Infinity, c = -Infinity, d = -Infinity; for (let i = 0; i < o.p.length; i += 2) { a = Math.min(a, o.p[i]); c = Math.max(c, o.p[i]); b = Math.min(b, o.p[i + 1]); d = Math.max(d, o.p[i + 1]); } const m = o.s / 2; return [a - m, b - m, c + m, d + m]; }
  if (o.x2 != null) { const m = o.t === "arrow" ? 6 + o.s * 2 : o.s / 2; return [Math.min(o.x, o.x2) - m, Math.min(o.y, o.y2) - m, Math.max(o.x, o.x2) + m, Math.max(o.y, o.y2) + m]; }
  if (o.t === "text") { const l = o.text.split("\n"); return [o.x, o.y, o.x + Math.max(8, ...l.map((s) => width(s, o.z))), o.y + l.length * o.z * LH]; }
  const m = o.t === "rect" || o.t === "oval" ? o.s / 2 : 0; return [o.x - m, o.y - m, o.x + o.W + m, o.y + o.H + m];
}
const union = (os) => os.map(bounds).reduce((a, b) => [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])], [Infinity, Infinity, -Infinity, -Infinity]);
const segD = (x, y, a, b, c, d) => { const l = (c - a) ** 2 + (d - b) ** 2, t = l ? Math.max(0, Math.min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / l)) : 0; return Math.hypot(x - a - t * (c - a), y - b - t * (d - b)); };
function hit(o, x, y, tol) {
  const b = bounds(o); if (x < b[0] - tol || y < b[1] - tol || x > b[2] + tol || y > b[3] + tol) return false;
  if (o.p) { const m = tol + o.s / 2; if (o.p.length === 2) return true; for (let i = 0; i + 3 < o.p.length; i += 2) if (segD(x, y, o.p[i], o.p[i + 1], o.p[i + 2], o.p[i + 3]) <= m) return true; return false; }
  if (o.x2 != null) return segD(x, y, o.x, o.y, o.x2, o.y2) <= tol + o.s / 2;
  if ((o.t === "rect" || o.t === "oval") && !o.f) { const m = tol + o.s; if (o.t === "rect") return x < o.x + m || y < o.y + m || x > o.x + o.W - m || y > o.y + o.H - m; const rx = o.W / 2, ry = o.H / 2, q = Math.hypot((x - o.x - rx) / rx, (y - o.y - ry) / ry); return Math.abs(q - 1) * Math.min(rx, ry) < m; }
  return true;
}
const move = (o, dx, dy) => (o.p ? { ...o, p: o.p.map((v, i) => R1(v + (i % 2 ? dy : dx))) } : { ...o, x: R1(o.x + dx), y: R1(o.y + dy), ...(o.x2 != null && { x2: R1(o.x2 + dx), y2: R1(o.y2 + dy) }) });
function scaled(o, x, y, k) {
  const X = (v) => R1(x + (v - x) * k), Y = (v) => R1(y + (v - y) * k);
  if (o.p) return { ...o, p: o.p.map((v, i) => (i % 2 ? Y(v) : X(v))), s: Math.max(0.5, R1(o.s * k)) };
  return { ...o, x: X(o.x), y: Y(o.y), ...(o.x2 != null && { x2: X(o.x2), y2: Y(o.y2) }), ...(o.W && { W: Math.max(4, R1(o.W * k)), H: Math.max(4, R1(o.H * k)) }), ...(o.z && { z: Math.max(4, R1(o.z * k)) }) };
}
const curve = (p) => { let d = `M${p[0]} ${p[1]}`; if (p.length === 2) return d + `L${p[0] + 0.1} ${p[1]}`; for (let i = 2; i + 3 < p.length; i += 2) d += `Q${p[i]} ${p[i + 1]} ${R1((p[i] + p[i + 2]) / 2)} ${R1((p[i + 1] + p[i + 3]) / 2)}`; return d + `L${p[p.length - 2]} ${p[p.length - 1]}`; };
const tip = (o) => { const a = Math.atan2(o.y2 - o.y, o.x2 - o.x), l = 8 + o.s * 2.5, q = (t) => `${R1(o.x2 - l * Math.cos(a + t))} ${R1(o.y2 - l * Math.sin(a + t))}`; return `M${q(0.45)}L${o.x2} ${o.y2}L${q(-0.45)}`; };
export const pathOf = (o) => (o.p ? curve(o.p) : o.x2 != null ? `M${o.x} ${o.y}L${o.x2} ${o.y2}` + (o.t === "arrow" ? tip(o) : "") : o.t === "rect" ? `M${o.x} ${o.y}h${o.W}v${o.H}h${-o.W}z` : `M${o.x} ${o.y + o.H / 2}a${o.W / 2} ${o.H / 2} 0 1 0 ${o.W} 0a${o.W / 2} ${o.H / 2} 0 1 0 ${-o.W} 0z`);
const pics = new Map();
const picOf = (o, done) => { let i = pics.get(o.src); if (!i) { i = new Image(); i.onload = () => done?.(); i.src = o.src; pics.set(o.src, i); } return i; };
function paint(g, o, done) {
  if (o.t === "img") { const i = picOf(o, done); if (i.complete && i.naturalWidth) g.drawImage(i, o.x, o.y, o.W, o.H); else { g.fillStyle = "#eee"; g.fillRect(o.x, o.y, o.W, o.H); } return; }
  if (o.t === "text" || o.t === "note") {
    const n = o.t === "note"; let z = o.z, l, x = o.x, y = o.y; g.save();
    if (n) { g.fillStyle = o.c; g.shadowColor = "rgba(0,0,0,.25)"; g.shadowBlur = 5; g.fillRect(o.x, o.y, o.W, o.H); g.shadowColor = "transparent"; ({ z, l } = noteText(o)); x += PAD; y += PAD; g.beginPath(); g.rect(o.x, o.y, o.W, o.H); g.clip(); } else l = o.text.split("\n");
    g.font = `${z}px ${FONT}`; g.fillStyle = n ? "#17130F" : o.c; g.textBaseline = "alphabetic"; l.forEach((s, i) => g.fillText(s, x, y + z * (1.02 + i * LH))); g.restore(); return;
  }
  const p = new Path2D(pathOf(o)); g.save(); g.lineWidth = o.s; g.lineCap = g.lineJoin = "round"; g.strokeStyle = o.c;
  if (o.t === "hi") { g.globalAlpha = 0.38; g.globalCompositeOperation = "multiply"; } else if (o.f) { g.fillStyle = o.c + "22"; g.fill(p); }
  g.stroke(p); g.restore();
}
/* ---------- Export ---------- */
const sorted = (m) => [...m.values()].filter((o) => !o.del).sort((a, b) => (a.o || 0) - (b.o || 0) || (a.id < b.id ? -1 : 1));
const M = 24, frameOf = (os) => { const b = union(os); return { x: b[0] - M, y: b[1] - M, w: b[2] - b[0] + 2 * M, h: b[3] - b[1] + 2 * M }; };
export function toSvg(os) {
  const { x, y, w, h } = frameOf(os), box = `x="${R1(x)}" y="${R1(y)}" width="${R1(w)}" height="${R1(h)}"`, tx = (l, x, y, z, c) => l.map((s, i) => `<text x="${R1(x)}" y="${R1(y + z * (1.02 + i * LH))}" font-size="${z}" fill="${c}" xml:space="preserve">${esc(s)}</text>`).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${[x, y, w, h].map(R1).join(" ")}" width="${R1(w)}" height="${R1(h)}" font-family="${esc(FONT)}"><rect ${box} fill="#fff"/>` + os.map((o) => {
    if (o.t === "img") return `<image x="${o.x}" y="${o.y}" width="${o.W}" height="${o.H}" preserveAspectRatio="none" href="${o.src}"/>`;
    if (o.t === "text") return tx(o.text.split("\n"), o.x, o.y, o.z, o.c);
    if (o.t === "note") { const { z, l } = noteText(o); return `<rect x="${o.x}" y="${o.y}" width="${o.W}" height="${o.H}" fill="${o.c}"/>` + tx(l, o.x + PAD, o.y + PAD, z, "#17130F"); }
    return `<path d="${pathOf(o)}" fill="${o.f ? o.c : "none"}"${o.f ? ' fill-opacity=".13"' : ""} stroke="${o.c}" stroke-width="${o.s}" stroke-linecap="round" stroke-linejoin="round"${o.t === "hi" ? ' opacity=".38" style="mix-blend-mode:multiply"' : ""}/>`;
  }).join("") + "</svg>";
}
export async function toPng(os) {
  await Promise.all(os.filter((o) => o.t === "img").map((o) => picOf(o).decode().catch(() => {})));
  const f = frameOf(os), k = Math.min(2, 12000 / Math.max(f.w, f.h), Math.sqrt(5e7 / (f.w * f.h))), c = emptyCanvas(Math.ceil(f.w * k), Math.ceil(f.h * k)), z = Math.min(k, c.width / f.w);
  const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.setTransform(z, 0, 0, z, -f.x * z, -f.y * z); for (const o of os) paint(g, o); return toBytes(c);
}
export async function toPdf(os) {
  const P = await L.lib(), f = frameOf(os), k = Math.min(0.75, 14000 / Math.max(f.w, f.h)), doc = await P.PDFDocument.create(), pg = doc.addPage([f.w * k, f.h * k]), X = (x) => (x - f.x) * k, Y = (y) => (f.h - (y - f.y)) * k, col = (c) => P.rgb(...rgbOf(c)), ims = new Map();
  for (const o of os) {
    if (o.t === "img") {
      let im = ims.get(o.src);
      if (!im) { const i = picOf(o); await i.decode(); const c = el("canvas"); c.width = i.naturalWidth; c.height = i.naturalHeight; c.getContext("2d").drawImage(i, 0, 0); im = o.src.startsWith("data:image/jpeg") ? await doc.embedJpg(Uint8Array.from(atob(o.src.split(",")[1]), (x) => x.charCodeAt(0))) : await doc.embedPng(await toBytes(c)); ims.set(o.src, im); }
      pg.drawImage(im, { x: X(o.x), y: Y(o.y + o.H), width: o.W * k, height: o.H * k }); continue;
    }
    if (o.t === "text" || o.t === "note") {
      const n = o.t === "note", { z, l } = n ? noteText(o) : { z: o.z, l: o.text.split("\n") }, d = n ? PAD : 0;
      if (n) pg.drawRectangle({ x: X(o.x), y: Y(o.y + o.H), width: o.W * k, height: o.H * k, color: col(o.c) });
      for (const [i, s] of l.entries()) if (s.trim()) await drawLine(doc, pg, s.trimEnd(), { x: X(o.x + d), y: Y(o.y + d + z * (1.02 + i * LH)), size: z * k, color: n ? "#17130F" : o.c }); continue;
    }
    const hi = o.t === "hi"; pg.drawSvgPath(pathOf(o), { x: X(0), y: Y(0), scale: k, borderColor: col(o.c), borderWidth: o.s, borderLineCap: P.LineCapStyle.Round, borderOpacity: hi ? 0.38 : 1, ...(hi && { blendMode: P.BlendMode.Multiply }), ...(o.f && { color: col(o.c), opacity: 0.13 }) });
  }
  doc.setTitle("Whiteboard"); return savePdf(doc);
}

const board = { mount(root) {
  const S = new Map(), me = "u" + uid(), peers = new Map(), curs = new Map();
  let clock = 1, undo = [], redo = [], sel = new Set(), tool = "pen", col = INK[0], ncol = NOTE[0], wid = 3, V = { x: 0, y: 0, k: 1 }, live = null, box = null, ed = null, raf = 0, asGuest = false;
  const cv = el("canvas", { "aria-hidden": "true" }), stage = el("div.bdstage", { tabindex: "0", role: "application", "aria-label": "Whiteboard. Drawing needs a mouse, pen or finger. With objects selected, use the arrow keys to move and Delete to remove." }, cv), g = cv.getContext("2d"), info = el("span.small", { role: "status" });
  /* changes: every object carries a version, the newest wins, so boards merge without a server */
  const next = () => (clock = Math.max(clock + 1, Date.now()));
  function store(o) { const c = S.get(o.id); if (c && (c.v > o.v || (c.v === o.v && (c.u || "") >= (o.u || "")))) return false; clock = Math.max(clock, o.v); S.set(o.id, o); if (o.del) sel.delete(o.id); return true; }
  function commit(list, hist = true) {
    if (!list.length) return;
    const before = list.map((o) => S.get(o.id) || { id: o.id, del: 1 }), v = next(), now = list.map((o) => (o.del ? { id: o.id, del: 1, v, u: me } : { ...o, v, u: me }));
    now.forEach(store); if (hist) { undo.push([before, now]); if (undo.length > 200) undo.shift(); redo = []; }
    cast({ t: "ops", o: now }); touch();
  }
  const back = (from, to, side) => { const h = from.pop(); if (!h) return; commit(h[side], false); to.push(h); sel.clear(); ui(); };
  let saveT = 0, warm = null, opening = false; // opened before it is needed: a page that is being left has no time to wait for it
  const later = () => { clearTimeout(saveT); saveT = setTimeout(save, 500); if (warm || opening) return; opening = true; db().then((d) => { d.onversionchange = () => { d.close(); if (warm === d) warm = null; }; if (saveT && !warm) warm = d; else d.close(); }, () => {}).then(() => { opening = false; }); }, keptS = el("span.small.bdk", { role: "status" });
  function touch() { redraw(); ui(); later(); }
  /** The board as it is kept. Text that is still being typed goes in too, but only here: the others get it when it is finished, so nothing of theirs is overwritten at each pause. */
  function asKept() { const l = sorted(S), o = ed && typedNow(); return o ? l.filter((x) => x.id !== o.id).concat(o) : l; }
  const put1 = (s) => s.put({ o: asKept(), V }, asGuest ? "shared" : "mine"), keepIn = (d) => new Promise((r, j) => { const t = d.transaction("kv", "readwrite"); put1(t.objectStore("kv")); t.oncomplete = r; t.onerror = t.onabort = () => j(t.error); t.commit?.(); }).finally(() => d.close());
  async function save() { clearTimeout(saveT); saveT = 0; const d = warm; warm = null; try { await (d ? keepIn(d).catch(() => kv("readwrite", put1)) : kv("readwrite", put1)); keptS.textContent = "Saved in this browser"; } catch { keptS.textContent = ""; info.textContent = "This browser could not save the board. Export it before you close the page."; } }
  /* view */
  const redraw = () => { raf ||= requestAnimationFrame(() => { raf = 0; draw(); }); };
  const scr = (b) => [(b[0] - V.x) * V.k, (b[1] - V.y) * V.k, (b[2] - V.x) * V.k, (b[3] - V.y) * V.k], at = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }, wld = ([x, y]) => [R1(x / V.k + V.x), R1(y / V.k + V.y)];
  const picked = () => [...sel].map((i) => live?.map?.get(i) || S.get(i)).filter((o) => o && !o.del), mid = () => wld([stage.clientWidth / 2, stage.clientHeight / 2]);
  function draw() {
    const r = devicePixelRatio || 1, w = stage.clientWidth, h = stage.clientHeight; if (cv.width !== Math.round(w * r) || cv.height !== Math.round(h * r)) { cv.width = Math.round(w * r); cv.height = Math.round(h * r); }
    g.setTransform(r, 0, 0, r, 0, 0); g.fillStyle = "#fff"; g.fillRect(0, 0, w, h);
    let s = 24 * V.k; while (s < 16) s *= 4; g.fillStyle = "#D9D0C0"; for (let x = ((-V.x * V.k) % s + s) % s; x < w; x += s) for (let y = ((-V.y * V.k) % s + s) % s; y < h; y += s) g.fillRect(x, y, 1.2, 1.2);
    g.setTransform(r * V.k, 0, 0, r * V.k, -V.x * V.k * r, -V.y * V.k * r); const a = [V.x, V.y, V.x + w / V.k, V.y + h / V.k];
    for (const q of sorted(S)) { if (q.id === ed?.id) continue; const o = live?.map?.get(q.id) || q, b = bounds(o); if (b[2] >= a[0] && b[3] >= a[1] && b[0] <= a[2] && b[1] <= a[3]) paint(g, o, redraw); }
    if (live?.o) paint(g, live.o);
    g.setTransform(r, 0, 0, r, 0, 0); g.strokeStyle = "#E0480F"; g.lineWidth = 1.5; const os = picked();
    if (os.length) { const b = scr(union(os)); g.setLineDash([5, 4]); g.strokeRect(b[0] - 4, b[1] - 4, b[2] - b[0] + 8, b[3] - b[1] + 8); g.setLineDash([]); g.fillStyle = "#fff"; g.fillRect(b[2] - 3, b[3] - 3, 13, 13); g.strokeRect(b[2] - 3, b[3] - 3, 13, 13); }
    if (box) { g.fillStyle = "rgba(169,59,0,.08)"; g.fillRect(box[0], box[1], box[2] - box[0], box[3] - box[1]); g.strokeRect(box[0], box[1], box[2] - box[0], box[3] - box[1]); }
    for (const [id, c] of curs) {
      const [x, y] = scr([c.x, c.y, 0, 0]), n = c.n || "Guest"; g.fillStyle = INK[1 + ([...id].reduce((a, z) => a + z.charCodeAt(0), 0) % 6)];
      g.beginPath(); g.moveTo(x, y); g.lineTo(x + 5, y + 15); g.lineTo(x + 8, y + 9); g.lineTo(x + 14, y + 8); g.fill(); g.font = "12px " + FONT; g.fillRect(x + 10, y + 14, g.measureText(n).width + 10, 18); g.fillStyle = "#fff"; g.fillText(n, x + 15, y + 27);
    }
  }
  const lim = (k) => Math.max(0.05, Math.min(8, k));
  function zoom(k, p = [stage.clientWidth / 2, stage.clientHeight / 2]) { const [x, y] = [p[0] / V.k + V.x, p[1] / V.k + V.y]; k = lim(k); V = { k, x: x - p[0] / k, y: y - p[1] / k }; place(); redraw(); ui(); }
  function fit() { const os = sorted(S), w = stage.clientWidth, h = stage.clientHeight; if (!os.length) V = { x: 0, y: 0, k: 1 }; else { const b = union(os), k = Math.min(2, lim(Math.min((w - 40) / (b[2] - b[0] || 1), (h - 40) / (b[3] - b[1] || 1)))); V = { k, x: (b[0] + b[2]) / 2 - w / k / 2, y: (b[1] + b[3]) / 2 - h / k / 2 }; } redraw(); ui(); }
  /* pointers: one draws, two pan and zoom */
  const ptr = new Map(); let pinch = null, act = null;
  const top = (x, y) => sorted(S).reverse().find((o) => hit(o, x, y, 7 / V.k)), two = () => { const [a, b] = [...ptr.values()]; return { d: Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, m: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2] }; };
  const wipe = (x, y) => { for (const o of sorted(S)) if (hit(o, x, y, 9 / V.k)) { act.gone.set(o.id, o); S.delete(o.id); } redraw(); }, unwipe = (a) => { for (const [i, o] of a.gone) S.set(i, o); commit([...a.gone.keys()].map((id) => ({ id, del: 1 }))); };
  stage.addEventListener("pointerdown", (e) => {
    if (e.target.tagName === "TEXTAREA") return;
    if (ed) { finish(); if (tool === "text" || tool === "note") return; }
    e.preventDefault(); stage.focus({ preventScroll: true }); try { stage.setPointerCapture(e.pointerId); } catch {}
    ptr.set(e.pointerId, at(e));
    if (ptr.size === 2) { if (act?.gone) unwipe(act); act = live = box = null; pinch = { ...two(), V: { ...V } }; return redraw(); }
    if (ptr.size > 2) return;
    const s = at(e), [x, y] = wld(s), t = e.button === 1 || e.button === 2 ? "hand" : tool; act = { t, s, x, y, V: { ...V } };
    if (t === "pen" || t === "hi") live = { o: { id: uid() + uid(), t, p: [x, y], c: t === "hi" && col === INK[0] ? "#FFD400" : col, s: t === "hi" ? wid * 5 + 6 : wid, o: next() } };
    else if (t === "erase") { act.gone = new Map(); wipe(x, y); }
    else if (t === "select") {
      const os = picked(); if (os.length) { const b = scr(union(os)); if (Math.abs(s[0] - b[2] - 3) < 16 && Math.abs(s[1] - b[3] - 3) < 16) { act.size = union(os); act.os = os; return; } }
      const o = top(x, y); if (!o) { if (!e.shiftKey) sel.clear(); act.box = true; } else { if (e.shiftKey) { if (!sel.delete(o.id)) sel.add(o.id); } else if (!sel.has(o.id)) sel = new Set([o.id]); act.os = picked(); }
      ui(); redraw();
    }
  });
  stage.addEventListener("pointermove", (e) => {
    const s = at(e), [x, y] = wld(s); if (peers.size) cursor(x, y); if (!ptr.has(e.pointerId)) return; ptr.set(e.pointerId, s);
    if (pinch) { if (ptr.size < 2) return; const t = two(), k = lim((pinch.V.k * t.d) / pinch.d); V = { k, x: pinch.m[0] / pinch.V.k + pinch.V.x - t.m[0] / k, y: pinch.m[1] / pinch.V.k + pinch.V.y - t.m[1] / k }; ui(); return redraw(); }
    if (!act) return; const dx = x - act.x, dy = y - act.y, far = live || Math.hypot(dx, dy) * V.k > 3;
    if (act.t === "hand") { V.x = act.V.x - (s[0] - act.s[0]) / V.k; V.y = act.V.y - (s[1] - act.s[1]) / V.k; }
    else if (live?.o?.p) { const c = e.getCoalescedEvents?.() || []; for (const q of c.length ? c : [e]) { const [a, b] = wld(at(q)), p = live.o.p; if (Math.hypot(a - p[p.length - 2], b - p[p.length - 1]) * V.k > 1.5 && p.length < 39998) p.push(a, b); } }
    else if (/^(line|arrow|rect|oval)$/.test(act.t) && far) {
      let a = dx, b = dy; const ln = /line|arrow/.test(act.t);
      if (e.shiftKey && ln) { const w = (Math.round(Math.atan2(b, a) / (Math.PI / 12)) * Math.PI) / 12, l = Math.hypot(a, b); a = l * Math.cos(w); b = l * Math.sin(w); } else if (e.shiftKey) { const m = Math.max(Math.abs(a), Math.abs(b)); a = m * Math.sign(a || 1); b = m * Math.sign(b || 1); }
      const o = { id: live?.o.id || uid() + uid(), t: act.t, c: col, s: wid, o: live?.o.o || next() };
      live = { o: ln ? { ...o, x: act.x, y: act.y, x2: R1(act.x + a), y2: R1(act.y + b) } : { ...o, x: Math.min(act.x, R1(act.x + a)), y: Math.min(act.y, R1(act.y + b)), W: Math.max(1, R1(Math.abs(a))), H: Math.max(1, R1(Math.abs(b))), f: fill.checked ? 1 : 0 } };
    }
    else if (act.gone) wipe(x, y);
    else if (act.size) { const b = act.size, k = Math.max(0.05, (x - b[0]) / (b[2] - b[0] || 1), (y - b[1]) / (b[3] - b[1] || 1)); live = { map: new Map(act.os.map((o) => [o.id, scaled(o, b[0], b[1], k)])) }; }
    else if (act.os && far) live = { map: new Map(act.os.map((o) => [o.id, move(o, dx, dy)])) };
    else if (act.box) box = [Math.min(s[0], act.s[0]), Math.min(s[1], act.s[1]), Math.max(s[0], act.s[0]), Math.max(s[1], act.s[1])];
    redraw();
  });
  const up = (e) => {
    if (!ptr.delete(e.pointerId)) return; const a = act; act = null; if (pinch) { if (!ptr.size) pinch = null; return; } if (!a) return;
    if (a.gone) unwipe(a);
    else if (live) { const l = live.o ? [live.o] : [...live.map.values()]; live = null; commit(l); }
    else if (box) { const [x1, y1] = wld(box), [x2, y2] = wld([box[2], box[3]]); for (const o of sorted(S)) { const b = bounds(o); if (b[0] >= x1 && b[1] >= y1 && b[2] <= x2 && b[3] <= y2) sel.add(o.id); } box = null; ui(); }
    else if ((a.t === "text" || a.t === "note") && e.type === "pointerup") edit({ id: uid() + uid(), t: a.t, x: a.x, y: a.y, text: "", o: next(), ...(a.t === "text" ? { c: col, z: 12 + wid * 4 } : { c: ncol, W: 180, H: 140 }) }, true);
    redraw();
  };
  stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up); stage.addEventListener("contextmenu", (e) => e.preventDefault());
  stage.addEventListener("dblclick", (e) => { if (e.target.tagName === "TEXTAREA" || tool !== "select") return; const o = top(...wld(at(e))); if (o && /text|note/.test(o.t)) edit(o); });
  stage.addEventListener("wheel", (e) => { if (e.target.tagName === "TEXTAREA") return; e.preventDefault(); if (e.ctrlKey || e.metaKey) return zoom(V.k * Math.exp(-e.deltaY * (e.deltaMode ? 0.05 : 0.0025)), at(e)); const m = e.deltaMode ? 24 : 1; V.x += ((e.shiftKey ? e.deltaY : e.deltaX) * m) / V.k; V.y += ((e.shiftKey ? 0 : e.deltaY) * m) / V.k; place(); redraw(); }, { passive: false });
  /* text */
  function place() {
    if (!ed) return; const o = ed, n = o.t === "note", z = n ? 16 : o.z, [x, y] = scr([o.x, o.y, 0, 0]);
    Object.assign(o.ta.style, { left: x + "px", top: y + "px", fontSize: Math.max(4, z * V.k) + "px", lineHeight: LH, whiteSpace: n ? "pre-wrap" : "pre", ...(n ? { width: o.W * V.k + "px", height: o.H * V.k + "px", background: o.c, padding: PAD * V.k + "px", color: "#17130F" } : { width: Math.max(140, stage.clientWidth - x - 8) + "px", height: (o.ta.value.split("\n").length + 0.4) * z * LH * V.k + 4 + "px", color: o.c, padding: 0 }) });
  }
  function edit(o, fresh) {
    finish(); ed = { ...o, fresh };
    const ta = (ed.ta = el("textarea.bded", { "aria-label": o.t === "note" ? "Note text" : "Text", oninput: () => { place(); later(); }, onblur: () => finish(), onkeydown: (e) => { e.stopPropagation(); if (e.key === "Escape" || (e.key === "Enter" && (e.ctrlKey || e.metaKey))) { e.preventDefault(); finish(); stage.focus(); } } }));
    ta.value = o.text; stage.append(ta); place(); redraw(); setTimeout(() => ta.focus({ preventScroll: true }));
  }
  const said = (ta) => ta.value.replace(/\s+$/, "").slice(0, 19000);
  /** The object with the text as it stands now. Its place, size and colour are those of the board, where someone else may have moved it. null: nothing new yet. */
  function typedNow() { const { ta, fresh, ...o } = ed, t = said(ta), c = S.get(o.id); return !t || (!fresh && t === o.text) ? null : { ...(c && !c.del ? c : o), text: t, v: Math.max((c?.v || 0) + 1, Date.now()), u: me }; }
  function finish() {
    if (!ed) return; const { ta, fresh, ...was } = ed, now = S.get(was.id), o = now && !now.del ? now : was, t = said(ta), old = was.text; ed = null; ta.remove();
    if (o.t === "text" && !t) { if (!fresh) commit([{ id: o.id, del: 1 }]); } else if (fresh || t !== old) { commit([{ ...o, text: t }]); if (fresh) { setTool("select"); sel = new Set([o.id]); ui(); } }
    redraw();
  }
  /* pictures and PDF pages */
  function picture(im, x, y) {
    const w = im.naturalWidth || im.width, h = im.naturalHeight || im.height, k = Math.min(1, 1600 / Math.max(w, h)), c = el("canvas"); c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k)); const q = c.getContext("2d"); q.drawImage(im, 0, 0, c.width, c.height);
    const d = q.getImageData(0, 0, c.width, c.height).data; let clear = false; for (let i = 3; i < d.length && !clear; i += 4 * 97) clear = d[i] < 250;
    const s = Math.min(1, 520 / Math.max(c.width, c.height)); return { id: uid() + uid(), t: "img", x: R1(x), y: R1(y), W: R1(c.width * s), H: R1(c.height * s), src: clear ? c.toDataURL("image/png") : c.toDataURL("image/jpeg", 0.87), o: next() };
  }
  async function which(p) {
    if (p.pages === 1) return [0];
    const i = el("input", { type: "text", value: `1-${Math.min(10, p.pages)}`, "aria-label": "Pages" }), bad = el("p.bad", { hidden: true }), pk = pickPages(i, true); pk.files([p]);
    return dialog("Which pages?", el("div", {}, el("p", {}, `“${p.name}” has ${plural(p.pages, "page")}. They are placed as pictures, up to 40 at a time.`), pk.box, bad), [{ label: "Add pages", value: () => { try { const r = [...new Set(pages(i.value, p.pages))]; if (r.length > 40) throw new UserError("Choose up to 40 pages."); return r; } catch (e) { bad.hidden = false; bad.textContent = errorText(e); return false; } } }, { label: "Cancel", ghost: true, value: () => null }]);
  }
  async function take(list) {
    const add = []; let [x, y] = mid(); x -= 260; y -= 200; info.textContent = "Adding…";
    const lay = (o) => { add.push(o); x += o.W + 24; };
    for (const f of [...list]) try {
      if (/^image\//.test(f.type) && !/svg/.test(f.type)) lay(picture(await loadImage(f), x, y));
      else if (/\.pdf$/i.test(f.name) || f.type === "application/pdf") {
        const p = await intake(f, askPassword), ix = await which(p); if (!ix) continue;
        const d = await openJs(p.bytes); for (const n of ix) { info.textContent = `Adding page ${n + 1}…`; lay(picture(await render(await d.getPage(n + 1), { width: 1200 }), x, y)); } await d.loadingTask.destroy();
      } else toast(`“${f.name}” is not a picture or a PDF.`);
    } catch (e) { toast(errorText(e)); }
    info.textContent = ""; if (add.length) { commit(add); setTool("select"); sel = new Set(add.map((o) => o.id)); ui(); if (add.length > 1) fit(); }
  }
  /* buttons */
  const icon = (d) => { const NS = "http://www.w3.org/2000/svg", s = document.createElementNS(NS, "svg"), p = document.createElementNS(NS, "path"); s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true"); p.setAttribute("d", d); s.append(p); return s; };
  const tb = TOOLS.map(([id, n, k, d]) => el("button.ib.bdt", { type: "button", "aria-label": n, title: `${n} (${k})`, onclick: () => setTool(id) }, icon(d))), sw = el("div.bdsw", { role: "group", "aria-label": "Colour" }), any = el("input", { type: "color", value: col, "aria-label": "Another colour", onchange: () => setCol(any.value) }), fill = el("input", { type: "checkbox", "aria-label": "Fill shapes" });
  const wr = el("input", { type: "range", min: "1", max: "24", value: "3", "aria-label": "Thickness or text size", oninput: () => { wid = +wr.value; }, onchange: () => commit(picked().filter((o) => o.s || o.t === "text").map((o) => (o.t === "text" ? { ...o, z: 12 + wid * 4 } : { ...o, s: o.t === "hi" ? wid * 5 + 6 : wid }))) });
  const notes = () => tool === "note" || (picked().length > 0 && picked().every((o) => o.t === "note"));
  function setCol(c) { const n = notes(); if (n) ncol = c; else col = c; commit(picked().filter((o) => o.c && (o.t === "note") === n && o.c !== c).map((o) => ({ ...o, c }))); ui(); }
  function setTool(t) { finish(); tool = t; if (t !== "select") sel.clear(); stage.dataset.tool = t; ui(); redraw(); }
  const ib = (t, n, on) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: on }, t), bU = ib("↶", "Undo", () => back(undo, redo, 0)), bR = ib("↷", "Redo", () => back(redo, undo, 1)), pct = button("100%", () => zoom(1), ".ghost.small", { "aria-label": "Back to 100%" });
  const wipeSel = () => { commit([...sel].map((id) => ({ id, del: 1 }))); sel.clear(); ui(); }, dup = () => { const l = picked().map((o) => ({ ...move(o, 24, 24), id: uid() + uid(), o: next() })); commit(l); sel = new Set(l.map((o) => o.id)); ui(); redraw(); };
  const forSel = el("span.bdsel", {}, button("Edit", () => edit(picked()[0])), button("Copy", dup), button("To front", () => commit(picked().map((o) => ({ ...o, o: next() })))), button("Delete", wipeSel));
  const inp = el("input.vh", { type: "file", accept: "image/*,.pdf", multiple: true, tabindex: "-1", "aria-label": "Add pictures or PDF pages", onchange: () => { const l = [...inp.files]; inp.value = ""; take(l); } });
  const ex = (n, f, type) => button(n, async (e) => { finish(); const os = sorted(S), b = e.currentTarget; if (!os.length) return toast("The board is empty."); b.disabled = true; try { saveAs({ name: `whiteboard-${new Date().toLocaleDateString("en-CA")}.${n.toLowerCase()}`, blob: new Blob([await f(os)], { type }) }); } catch (x) { toast(errorText(x)); } b.disabled = false; });
  const full = button("Full screen", async () => { try { document.fullscreenElement ? await document.exitFullscreen() : await wrapB.requestFullscreen(); } catch { wrapB.classList.toggle("fill"); } });
  const clear = button("Clear board", async () => { const ok = await dialog("Clear the board?", el("p", {}, peers.size ? "Everything is removed for everybody on this board." : "Everything on it is removed from this browser. You can still undo until you close the page."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]); if (ok) { commit(sorted(S).map((o) => ({ id: o.id, del: 1 }))); sel.clear(); ui(); } });
  const wrapB = el("div.brd", {}, el("div.tools", { role: "toolbar", "aria-label": "Tools" }, tb, el("span.sep"), button("Add picture or PDF", () => inp.click()), inp, el("span.sep"), bU, bR, keptS), el("div.tools", {}, sw, any, wr, el("label.bdf", {}, fill, "Fill"), forSel), stage, el("div.tools", {}, ib("−", "Zoom out", () => zoom(V.k / 1.25)), pct, ib("+", "Zoom in", () => zoom(V.k * 1.25)), button("Show all", fit), full, el("span.sep"), el("span.small", {}, "Save as"), ex("PNG", toPng, "image/png"), ex("SVG", toSvg, "image/svg+xml"), ex("PDF", toPdf, "application/pdf"), el("span.sep"), clear, info));
  function ui() {
    const n = notes(), cur = n ? ncol : col, p = picked(); tb.forEach((b, i) => b.setAttribute("aria-pressed", String(TOOLS[i][0] === tool)));
    put(sw, (n ? NOTE : INK).map((c) => el("button.bdc", { type: "button", "aria-label": "Colour " + c, "aria-pressed": String(c === cur), style: { background: c }, onclick: () => setCol(c) })));
    bU.disabled = !undo.length; bR.disabled = !redo.length; pct.textContent = Math.round(V.k * 100) + "%"; forSel.hidden = !p.length; forSel.firstChild.hidden = !(p.length === 1 && /text|note/.test(p[0].t));
  }
  wrapB.addEventListener("keydown", (e) => {
    if (e.target.tagName === "TEXTAREA") return; const k = e.key.toLowerCase(), c = e.ctrlKey || e.metaKey;
    if (c && (k === "z" || k === "y")) { e.preventDefault(); return k === "y" || e.shiftKey ? back(redo, undo, 1) : back(undo, redo, 0); }
    if (e.target !== stage) return; const p = picked();
    if (c && k === "a") { e.preventDefault(); setTool("select"); sel = new Set(sorted(S).map((o) => o.id)); ui(); redraw(); } else if (c && k === "d") { e.preventDefault(); dup(); } else if (c) return;
    else if ((k === "delete" || k === "backspace") && sel.size) { e.preventDefault(); wipeSel(); } else if (k === "escape") { sel.clear(); ui(); redraw(); } else if (k === "enter" && p.length === 1 && /text|note/.test(p[0].t)) { e.preventDefault(); edit(p[0]); }
    else if (k.startsWith("arrow")) { e.preventDefault(); const s = e.shiftKey ? 40 : 8, d = { arrowleft: [-s, 0], arrowright: [s, 0], arrowup: [0, -s], arrowdown: [0, s] }[k]; if (p.length) commit(p.map((o) => move(o, ...d))); else { V.x += (d[0] * 5) / V.k; V.y += (d[1] * 5) / V.k; redraw(); } }
    else if (k === "+" || k === "=") zoom(V.k * 1.25); else if (k === "-") zoom(V.k / 1.25); else { const t = TOOLS.find((t) => t[2].toLowerCase() === k); if (t) setTool(t[0]); }
  });
  stage.addEventListener("dragover", (e) => e.preventDefault()); stage.addEventListener("drop", (e) => { e.preventDefault(); e.stopPropagation(); take([...e.dataTransfer.files]); });
  document.addEventListener("paste", (e) => { if (stage.isConnected && e.clipboardData.files.length && !/TEXTAREA|INPUT/.test(e.target.tagName)) { e.preventDefault(); take([...e.clipboardData.files]); } });
  document.addEventListener("fullscreenchange", () => { full.textContent = document.fullscreenElement === wrapB ? "Leave full screen" : "Full screen"; });
  /* people: the one who invites passes changes on to the others */
  const nm = el("input", { type: "text", maxlength: "30", placeholder: "Your name", autocomplete: "nickname", id: "n" + uid() }), who = el("p", { role: "status" }), hangUp = () => { for (const p of [...peers.values()]) p.close(); };
  const bring = button("Bring back my own board", async () => { hangUp(); await load("mine"); asGuest = false; kv("readwrite", (s) => s.delete("shared")).catch(() => {}); people(); }), leave = button("Disconnect", hangUp);
  const cast = (m, but) => { for (const [ch, p] of peers) if (ch !== but) p.say(m); }, label = (n) => String(n || "").trim().slice(0, 30);
  let ct = 0; const cursor = (x, y) => { const n = Date.now(); if (n - ct < 60) return; ct = n; for (const [ch, p] of peers) if (ch.bufferedAmount < 100000) p.say({ t: "cur", id: me, x, y, n: label(nm.value) }); };
  const con = connector({ what: "the board", onopen: async (ch, { host, close }) => {
    const p = { close, ids: new Set() }, wait = []; let ready = host; const hear = (m) => { if (!ready) return wait.push(m); try { read(m, ch, p); } catch (e) { console.warn(e); } };
    p.say = talker(ch, hear); peers.set(ch, p); con.idle();
    if (host) p.say({ t: "all", o: [...S.values()] });
    else { finish(); await save(); asGuest = true; S.clear(); undo = []; redo = []; sel.clear(); touch(); ready = true; wait.forEach(hear); }
    people();
  }, onclose: (ch) => { const p = peers.get(ch); if (!p) return; peers.delete(ch); for (const id of p.ids) { curs.delete(id); cast({ t: "bye", id }); } people(); redraw(); } });
  function read(m, ch, p) {
    if (!m || typeof m !== "object") return;
    if ((m.t === "all" || m.t === "ops") && Array.isArray(m.o)) { const max = Date.now() + 864e5, l = m.o.slice(0, 50000).filter((o) => valid(o) && o.v < max).filter(store); if (l.length) { cast({ t: "ops", o: l }, ch); touch(); } if (m.t === "all") { fit(); toast("The shared board is here."); } }
    else if (m.t === "cur" && ID(m.id) && NUM(m.x) && NUM(m.y) && (curs.has(m.id) || curs.size < 60)) { p.ids.add(m.id); const c = { x: m.x, y: m.y, n: label(m.n) }; curs.set(m.id, c); cast({ t: "cur", id: m.id, ...c }, ch); redraw(); }
    else if (m.t === "bye" && ID(m.id)) { curs.delete(m.id); p.ids.delete(m.id); cast(m, ch); redraw(); }
  }
  function people() { const n = peers.size; who.textContent = n ? (asGuest ? "You are on a shared board." : `${n === 1 ? "1 person is" : n + " people are"} connected to your board. To add someone else, make a new invite. Stay on this page: changes pass through you.`) : asGuest ? "Disconnected. This is your copy of the shared board." : ""; leave.hidden = !n; bring.hidden = !asGuest; con.box.hidden = asGuest && n > 0; }
  async function load(k) { let d; try { d = await kv("readonly", (s) => s.get(k)); } catch {} S.clear(); undo = []; redo = []; sel.clear(); for (const o of d?.o || []) if (valid(o)) store(o); keptS.textContent = S.size ? "Saved in this browser" : ""; V = d?.V && NUM(d.V.x) && NUM(d.V.y) && NUM(d.V.k) && d.V.k > 0 ? d.V : { x: 0, y: 0, k: 1 }; ui(); redraw(); }
  root.append(el("div.plate.work.bdplate", {}, wrapB, el("p.small", {}, "The board is saved on this device. Clearing the browser's site data removes it, so export anything important.")), el("details.plate.work.bdlive", { open: con.invited }, el("summary", {}, el("h2", {}, "Draw together")), el("div.fld", {}, el("label", { for: nm.id }, "Your name", el("small", {}, "Shown next to your pointer.")), nm), who, el("p.acts", {}, leave, bring), con.box));
  people(); setTool("pen"); load("mine").then(() => kv("readonly", (s) => s.get("shared"))).then((d) => { if (!d?.o?.length || asGuest || peers.size || con.invited) return; toast("Your copy of a shared board is still here.", { label: "Open it", run: async () => { if (asGuest || peers.size) return; finish(); await save(); asGuest = true; await load("shared"); people(); root.querySelector(".bdlive").open = true; } }); }).catch(() => {}); new ResizeObserver(() => { place(); redraw(); }).observe(stage);
  addEventListener("pagehide", () => { finish(); if (saveT) save(); }); document.addEventListener("visibilitychange", () => { if (document.hidden && saveT) save(); }); // text that is being typed is kept as it is, and the typing can go on
  return { take };
} };
export default { whiteboard: board };
