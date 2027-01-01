// One visual page editor: a pdf.js viewer with movable objects on top, saved as real PDF content.
// viewer, editor and desk are also used by redact.js and forms.js.
import { $$, el, uid, L, FAM, UserError, openJs, openLib, savePdf, render, items, rows, visual, rgbOf, drawLine, measure, embedPic, loadImage, canvasOf, toBytes, pages as pageList, plural, size as bytesText, stem, out, tick, content, seen, hasRtl, drawn, stdFont, encodable } from "./core.js";
import { pieces, relay } from "./line-edit.js";
import { stepsBy, touched, again, calm, fromRight, lineNear, atTop } from "./steps-by.js";
import { dropzone, dialog, meter, results, toast, field, pickPages, trackLate } from "./ui.js";
import { dayWay } from "./langs.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const r2 = (n) => Math.round(n * 100) / 100;
const SVG = "http://www.w3.org/2000/svg";
const svg = (tag, at = {}, ...kids) => { const n = document.createElementNS(SVG, tag); for (const k in at) if (at[k] != null) n.setAttribute(k, at[k]); n.append(...kids); return n; };
const ICONS = {
  select: "M5 3l14 8-6 1.5L10 19z", edittext: "M4 6h9M4 11h7M4 16h5M13 18l6.5-6.5 2 2L15 20h-2z", text: "M5 6V4h14v2M12 4v16M9 20h6", image: "M3 5h18v14H3zM3 16l5-5 4 4 3-3 6 6M15.5 9.5h.01", sign: "M3 16c3-8 6-12 7.500-10S6 18 9 16s3-5 5-5-1 5 1 5 2-3 6-3M3 20h18",
  initials: "M4 18L8 6l4 12M5.500 14h5M15 18V6h2.500a3 3 0 010 6H15M15 12h3a3 3 0 010 6h-3", date: "M4 5h16v15H4zM4 10h16M8 3v4M16 3v4", tick: "M4 13l5 5L20 6", cross: "M6 6l12 12M18 6L6 18", dot: "M12 8a4 4 0 100 8 4 4 0 000-8z", stamp: "M9 13c1-3-1-4-1-6a4 4 0 018 0c0 2-2 3-1 6h4v4H5v-4zM5 20h14",
  whiteout: "M4 15L14 5l6 6-8 8H8zM9 10l6 6M8 19h12", rect: "M4 6h16v12H4z", ellipse: "M12 5c5 0 9 3 9 7s-4 7-9 7-9-3-9-7 4-7 9-7z", line: "M5 19L19 5", arrow: "M5 19L19 5M10 5h9v9", pen: "M4 20l1-5L16 4l4 4L9 19z", hl: "M8 14l8-10 4 3-7 10zM8 14l5 3-2 2H7zM4 21h16", ul: "M7 4v7a5 5 0 0010 0V4M5 20h14", st: "M17 6c-2-3-10-3-10 1 0 5 10 3 10 8 0 5-9 5-11 1M3 12h18",
  flag: "M3 12l5-6h13v12H8zM12 12h6", details: "M3 5h18v14H3zM8.500 8a2 2 0 100 4 2 2 0 000-4zM5.500 16c.5-3 5.500-3 6 0M15 10h3M15 14h3",
  link: "M10 14a4 4 0 006 0l4-4a4 4 0 00-6-6l-1 1M14 10a4 4 0 00-6 0l-4 4a4 4 0 006 6l1-1", note: "M4 4h16v12h-9l-5 4v-4H4zM8 8h8M8 12h5", undo: "M9 14L4 9l5-5M4 9h10a6 6 0 010 12h-3", redo: "M15 14l5-5-5-5M20 9H10a6 6 0 000 12h3", more: "M5 12h.01M12 12h.01M19 12h.01", left: "M20 12H5M11 6l-6 6 6 6", right: "M4 12h15M13 6l6 6-6 6", up: "M12 20V5M6 11l6-6 6 6", down: "M12 4v15M6 13l6 6 6-6", front: "M12 11l8 4-8 4-8-4zM12 8V2M9 5l3-3 3 3", behind: "M12 5l8 4-8 4-8-4zM12 16v6M9 19l3 3 3-3", minus: "M5 12h14", plus: "M5 12h14M12 5v14", bin: "M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13M10 11v5M14 11v5", box: "M4 7h16v10H4zM7 12h10", check: "M4 4h16v16H4zM8 12l3 3 5-6", drop: "M3 6h18v12H3zM14 11l2.500 2.500L19 11", radio: "M12 4a8 8 0 100 16 8 8 0 000-16zM12 10a2 2 0 100 4 2 2 0 000-4z",
};
export const icon = (id) => { const s = svg("svg", { viewBox: "0 0 24 24", fill: "none", stroke: "currentColor", "stroke-width": id === "more" ? 3 : 1.7, "stroke-linecap": "round", "stroke-linejoin": "round", "aria-hidden": "true" }); s.append(svg("path", { d: ICONS[id] || "" })); return s; };

/* ---------- Text metrics ---------- */
const mctx = document.createElement("canvas").getContext("2d");
const cssFont = (o, s = o.size) => `${o.italic ? "italic " : ""}${o.bold ? "bold " : ""}${s}px ${FAM[o.fam || "sans"][4]}`;
const wide = (s, o) => { mctx.font = cssFont(o, 100); return (mctx.measureText(s).width * o.size) / 100; };
const LH = 1.2, BASE = { sans: 0.947, serif: 0.937, mono: 0.866 };
export function wrap(o) {
  const W = o.fix ? o.w / (o.sx || 1) : Infinity, res = [];
  for (const para of String(o.text).replace(/\t/g, "    ").split("\n")) {
    if (W === Infinity) { res.push(para); continue; }
    let cur = "";
    for (let word of para.split(/(?<=\s)(?=\S)/)) {
      if (cur && wide((cur + word).trimEnd(), o) > W) { res.push(cur.trimEnd()); cur = ""; }
      while (word.length > 1 && wide(word.trimEnd(), o) > W) { let k = word.length - 1; while (k > 1 && wide(word.slice(0, k), o) > W) k--; res.push(word.slice(0, k)); word = word.slice(k); }
      cur += word;
    }
    res.push(cur.trimEnd());
  }
  return res;
}
/** The letters of a text, each with its signs. */
export const letters = (s) => (Intl.Segmenter ? [...new Intl.Segmenter("en", { granularity: "grapheme" }).segment(s)].map((g) => g.segment) : s.match(/\P{M}\p{M}*|\p{M}+/gu) || []);
/** Words in printed letter boxes (o.slots: the middle of each box, from the left of the thing): [[letter, middle]]. Letters typed past the last box go on at the same pace. */
const slotted = (o) => { const at = o.slots, n = at.length, d = n > 1 ? at[n - 1] - at[n - 2] : o.size; return letters(String(o.text).replace(/\n/g, " ")).map((c, i) => [c, i < n ? at[i] : at[n - 1] + d * (i - n + 1)]); };
/** Distance from the start of a text item to each character offset, stretched to the width the PDF gives it. */
export function offsets(i) {
  if (i.gw) {
    const cum = [0]; let known = 0, kn = 0; const ws = [...Array(i.s.length).keys()].map((k) => { const w = i.gw[i.s[k]]; if (w != null) { known += w; kn++; } return w; }), avg = kn ? known / kn : 500;
    let sum = 0; for (const w of ws) cum.push((sum += ((w ?? avg) * i.hs) / 1000)); const rest = (i.w - sum) / i.s.length;
    if (Math.abs(rest) < i.size) return (k) => (k <= 0 ? 0 : k >= i.s.length ? i.w : cum[k] + rest * k);
  }
  const o = { fam: i.fam, bold: i.bold, italic: i.italic, size: i.size }, all = wide(i.s, o) || 1;
  return (k) => (k <= 0 ? 0 : k >= i.s.length ? i.w : (wide(i.s.slice(0, k), o) / all) * i.w);
}
/** Where the letters a to b of an item stand: (a, b) => [from, to], from its left end. A line with Arabic or Hebrew runs from the right and may turn at every number, so there the browser lays it out to tell. */
export function spans(i) {
  const off = offsets(i); if (i.box || !hasRtl(i.s)) return (a, b) => [off(a), off(b)];
  return (a, b) => {
    const box = el("span", { dir: i.back ? "rtl" : "ltr" }, i.s), r = document.createRange(); box.style.cssText = `all:initial;position:fixed;left:0;top:-999px;visibility:hidden;white-space:pre;unicode-bidi:isolate;direction:${i.back ? "rtl" : "ltr"};font:${cssFont(i, 100)}`; document.body.append(box);
    try { r.setStart(box.firstChild, a); r.setEnd(box.firstChild, b); const q = r.getBoundingClientRect(), w = box.getBoundingClientRect(), k = i.w / (w.width || 1); return [(q.left - w.left) * k, (q.right - w.left) * k]; } finally { box.remove(); }
  };
}
/** Give items (from core items()) the real letter widths of their fonts, read from the drawing commands. */
export async function exact(pg, its) {
  try {
    const { OPS } = await L.js(), [t, q] = [await content(pg), await pg.getOperatorList()], by = {}; let f = null; const st = [];
    q.fnArray.forEach((fn, n) => {
      const a = q.argsArray[n];
      if (fn === OPS.setFont) f = by[a[0]] ||= {}; else if (fn === OPS.save) st.push(f); else if (fn === OPS.restore) f = st.pop() ?? f;
      else if (fn === OPS.showText && f) for (const g of a[0]) if (g?.unicode) { const u = g.unicode.normalize("NFKC"); for (const c of u) if (f[c] == null || u.length === 1) f[c] = g.width / u.length; }
    });
    const real = t.items.filter((i) => i.str); if (real.length === its.length) real.forEach((i, k) => { if (i.str === its[k].s) { its[k].gw = by[i.fontName]; its[k].hs = Math.hypot(i.transform[0], i.transform[1]); } });
  } catch (e) { console.warn(e); }
  return its;
}
const wordsOf = (i) => { const at = offsets(i); return [...i.s.matchAll(/\S+/g)].map((m) => ({ s: m[0], x: i.x + at(m.index), x2: i.x + at(m.index + m[0].length) })); };

/* ---------- Viewer ---------- */
/** Pages stacked in a scrolling stage, drawn only when near. Coordinates are points from the top left of the page as seen. */
export async function viewer(bytes, { thumbs = true } = {}) {
  const doc = await openJs(bytes), n = doc.numPages, dpr = clamp(window.devicePixelRatio || 1, 1, 3), v = { doc, n, z: 1, cur: 0, pages: [], on: {} };
  const emit = (k, ...a) => (v.on[k] || []).forEach((f) => f(...a));
  v.listen = (k, f) => (v.on[k] ||= []).push(f);
  const inner = el("div.ed-pages"), stage = el("div.ed-stage", { tabindex: "0", role: "region", "aria-label": "Pages" }, inner), strip = el("ul.ed-th", { "aria-label": "Page thumbnails", hidden: !thumbs || n < 2 });
  for (let i = 0; i < n; i += 40) await Promise.all([...Array(Math.min(40, n - i)).keys()].map(async (k) => { const js = await doc.getPage(i + k + 1), vp = js.getViewport({ scale: 1 }); v.pages[i + k] = { i: i + k, js, w: vp.width, h: vp.height }; }));
  for (const p of v.pages) {
    p.under = el("div.pg-un"); p.ov = el("div.pg-ov"); p.hl = el("div.pg-ov.pg-hl"); p.tmp = el("div.pg-un"); p.top = el("div.pg-top");
    p.el = el("div.pg", { "aria-label": `Page ${p.i + 1}`, role: "group" }, p.under, p.ov, p.hl, p.tmp, p.top); p.el.page = p; inner.append(p.el);
    if (thumbs && n > 1) { p.th = el("button", { type: "button", "aria-label": `Go to page ${p.i + 1}`, onclick: () => v.goto(p.i) }, el("span", { style: { aspectRatio: `${p.w}/${p.h}` } }), el("small", {}, String(p.i + 1))); p.th.page = p; strip.append(el("li", {}, p.th)); }
  }
  let busy = false, dead = false; const need = new Set();
  async function pump() {
    if (busy || dead) return; busy = true;
    while (need.size && !dead) {
      const job = [...need].sort((a, b) => Math.abs(a.p.i - v.cur) - Math.abs(b.p.i - v.cur) + (a.small - b.small) * 3)[0]; need.delete(job);
      const { p, small } = job, z = v.z;
      if (small ? p.thDone : !p.near || p.drawn === z) continue;
      try {
        const c = await render(p.js, small ? { width: 180 } : { scale: z * dpr, max: 12e6 });
        if (dead) break;
        c.setAttribute("aria-hidden", "true");
        if (small) { p.th.firstChild.replaceChildren(c); p.thDone = true; } else { p.cv?.remove(); p.cv = c; p.drawn = z; p.el.prepend(c); emit("draw", p); if (v.z !== z) want(p); }
      } catch (e) { console.warn(e); }
      await tick();
    }
    busy = false;
  }
  let pin = null; // two fingers on the pages: {x, y, d, z, spot}
  const want = (p, small = false) => { if (pin && p.cv && !small) return; for (const j of need) if (j.p === p && j.small === small) return; need.add({ p, small }); pump(); };
  const io = new IntersectionObserver((es) => { for (const e of es) { const p = e.target.page; p.near = e.isIntersecting; if (p.near) { if (p.drawn !== v.z) want(p); emit("near", p); } else if (p.cv) { p.cv.width = p.cv.height = 0; p.cv.remove(); p.cv = null; p.drawn = 0; } } }, { root: stage, rootMargin: "500px 0px" });
  const io2 = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting && !e.target.page.thDone) want(e.target.page, true); }, { root: strip, rootMargin: "300px" });
  v.pages.forEach((p) => { io.observe(p.el); if (p.th) io2.observe(p.th); });
  v.fitZ = () => clamp((stage.clientWidth - 22) / Math.max(...v.pages.slice(0, 400).map((p) => p.w)), 0.1, 1.5);
  v.setZoom = (z, keep = true) => {
    const p = v.pages[v.cur], f = keep ? (stage.scrollTop - p.el.offsetTop) / (p.h * v.z || 1) : 0;
    v.fit = z === "fit"; v.z = Math.round(clamp(v.fit ? v.fitZ() : z, 0.1, 5) * 1000) / 1000 || 0.1; stage.style.setProperty("--edz", v.z);
    for (const q of v.pages) { Object.assign(q.el.style, { width: q.w * v.z + "px", height: q.h * v.z + "px" }); if (pin && !q.near) continue; for (const l of [q.under, q.ov, q.hl, q.tmp]) Object.assign(l.style, { width: q.w + "px", height: q.h + "px", transform: `scale(${v.z})` }); if (q.near) want(q); }
    if (keep) stage.scrollTop = p.el.offsetTop + f * p.h * v.z;
    pct.textContent = Math.round(v.z * 100) + "%"; emit("zoom");
  };
  /** The place of a page that lies under a point of the screen, and the way to put it under a point again after the zoom has changed. */
  const spotAt = (x, y) => { let p = v.pages[v.cur], best = Infinity; for (const q of v.pages) if (q.near || q === p) { const r = q.el.getBoundingClientRect(), d = Math.max(0, r.top - y, y - r.bottom); if (d < best) { best = d; p = q; } } const r = p.el.getBoundingClientRect(); return { p, x: (x - r.left) / v.z, y: (y - r.top) / v.z }; };
  const under = (s, x, y) => { const r = s.p.el.getBoundingClientRect(); stage.scrollLeft += r.left + s.x * v.z - x; stage.scrollTop += r.top + s.y * v.z - y; };
  v.zoomAt = (z, x, y) => { const s = spotAt(x, y); v.setZoom(z, false); under(s, x, y); };
  /* Two fingers spread the page and not the website. When the website is already large, the fingers belong to the browser, so that a person can get back. */
  const two = (t) => ({ x: (t[0].clientX + t[1].clientX) / 2, y: (t[0].clientY + t[1].clientY) / 2, d: Math.max(20, Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY)) }); let next = null, pf = 0;
  const pinch = () => { pf = 0; const q = next; if (!pin || !q) return; const z = clamp((pin.z * q.d) / pin.d, Math.min(v.fitZ(), pin.z), 5); v.setZoom(z, false); under(pin.spot, q.x, q.y); }, unpin = () => { if (!pin) return; cancelAnimationFrame(pf); pinch(); const s = pin.spot, q = next || pin; pin = next = null; v.setZoom(v.z <= v.fitZ() + 0.004 ? "fit" : v.z, false); under(s, q.x, q.y); emit("pinched"); };
  stage.addEventListener("touchstart", (e) => { const t = e.touches; if (t.length !== 2) return unpin(); if ((window.visualViewport?.scale || 1) > 1.02 || ![...t].every((q) => !q.target.isConnected || stage.contains(q.target))) return; e.preventDefault(); const q = two(t); pin = { ...q, z: v.z, spot: spotAt(q.x, q.y) }; next = null; emit("pinch"); }, { passive: false });
  stage.addEventListener("touchmove", (e) => { if (!pin || e.touches.length < 2) return; if (e.cancelable) e.preventDefault(); next = two(e.touches); pf ||= requestAnimationFrame(pinch); }, { passive: false });
  for (const k of ["touchend", "touchcancel"]) stage.addEventListener(k, (e) => { if (e.touches.length < 2) unpin(); });
  const big = () => stage.classList.toggle("vz", (window.visualViewport?.scale || 1) > 1.02); window.visualViewport?.addEventListener("resize", big); big();
  v.goto = (i, y = 0, x) => { const p = v.pages[i]; stage.scrollTo({ top: p.el.offsetTop - 8 + Math.max(0, y * v.z - (y ? stage.clientHeight / 3 : 0)), ...(x != null && { left: Math.max(0, x * v.z - stage.clientWidth / 2) }) }); };
  const nav = (l, t, f) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: f }, t);
  const pgs = el("select", { "aria-label": "Page", onchange: () => v.goto(+pgs.value) }, v.pages.map((p) => el("option", { value: String(p.i) }, `${p.i + 1} / ${n}`))), pct = el("output", { "aria-label": "Zoom" });
  const foot = el("div.ed-nav", {}, nav("Previous page", "‹", () => v.goto(Math.max(0, v.cur - 1))), pgs, nav("Next page", "›", () => v.goto(Math.min(n - 1, v.cur + 1))), el("i"), nav("Zoom out", "−", () => v.setZoom(v.z / 1.2)), pct, nav("Zoom in", "+", () => v.setZoom(v.z * 1.2)), el("button.btn.ghost.small", { type: "button", onclick: () => v.setZoom("fit") }, "Fit"));
  let raf = 0;
  const sync = () => { raf = 0; const mid = stage.scrollTop + stage.clientHeight * 0.4; let k = 0; while (k < n - 1 && v.pages[k + 1].el.offsetTop <= mid) k++; if (stage.scrollTop + stage.clientHeight >= stage.scrollHeight - 2 && stage.scrollTop > 0 && v.pages[n - 1].el.offsetHeight < stage.clientHeight * 0.6) k = n - 1; const old = v.pages[v.cur]; v.cur = k; pgs.value = String(k); old.th?.removeAttribute("aria-current"); const th = v.pages[k].th; if (th) { th.setAttribute("aria-current", "true"); const t = th.offsetTop, H = strip.clientHeight; if (t < strip.scrollTop || t + th.offsetHeight > strip.scrollTop + H) strip.scrollTop = t - H / 3; } };
  stage.addEventListener("scroll", () => (raf ||= requestAnimationFrame(sync)), { passive: true });
  stage.addEventListener("wheel", (e) => { if (e.ctrlKey || e.metaKey) { e.preventDefault(); v.zoomAt(v.z * (e.deltaY < 0 ? 1.1 : 1 / 1.1), e.clientX, e.clientY); } }, { passive: false });
  let lastW = 0; const ro = new ResizeObserver(() => { const w = stage.clientWidth; if (w && Math.abs(w - lastW) > 1) { const first = !lastW; lastW = w; if (v.fit !== false || first) v.setZoom("fit"); if (first) sync(); } }); ro.observe(stage);
  v.text = (p) => (p.txt ||= drawn(p.js, true).then(async (d) => { const t = await items(p.js, { fontsInfo: true, draw: d }); await exact(p.js, t.items); t.rows = rows(t.items); t.d = d; return (p.txt.t = t); }));
  v.at = (e, p) => { const r = p.el.getBoundingClientRect(); return { x: (e.clientX - r.left) / v.z, y: (e.clientY - r.top) / v.z }; };
  v.over = (e) => document.elementsFromPoint(e.clientX, e.clientY).find((x) => x.page && x.classList.contains("pg"))?.page;
  v.destroy = () => { dead = true; io.disconnect(); io2.disconnect(); ro.disconnect(); window.visualViewport?.removeEventListener("resize", big); emit("end"); doc.loadingTask.destroy(); };
  v.stage = stage; v.box = el("div.ed-main", {}, strip, el("div.ed-col", {}, stage, foot));
  return v;
}

/* ---------- Strokes ---------- */
const P2 = (x, y) => r2(x) + " " + r2(y);
/** Points -> a smooth line. */
function strokePath(a) {
  if (a.length < 2) return `M${P2(a[0].x, a[0].y)}L${P2(a[0].x + 0.1, a[0].y)}`;
  let d = `M${P2(a[0].x, a[0].y)}`;
  for (let i = 1; i < a.length - 1; i++) d += `Q${P2(a[i].x, a[i].y)} ${P2((a[i].x + a[i + 1].x) / 2, (a[i].y + a[i + 1].y) / 2)}`;
  return d + `L${P2(a[a.length - 1].x, a[a.length - 1].y)}`;
}
/** Points {x,y,p,t} -> the outline of a pen stroke: thinner when fast or light, tapered at the ends. */
export function penOutline(src, base = 3) {
  const a = [];
  for (const q of src) { const l = a[a.length - 1]; if (!l) { a.push({ ...q }); continue; } const x = l.x + (q.x - l.x) * 0.65, y = l.y + (q.y - l.y) * 0.65; if (Math.hypot(x - l.x, y - l.y) > 1) a.push({ x, y, p: q.p, t: q.t }); }
  const k = 0.5523, c = a[0];
  if (a.length < 3) { const r = base * 0.7, e = a[a.length - 1], x = (c.x + e.x) / 2, y = (c.y + e.y) / 2; return `M${P2(x - r, y)}C${P2(x - r, y - k * r)} ${P2(x - k * r, y - r)} ${P2(x, y - r)}C${P2(x + k * r, y - r)} ${P2(x + r, y - k * r)} ${P2(x + r, y)}C${P2(x + r, y + k * r)} ${P2(x + k * r, y + r)} ${P2(x, y + r)}C${P2(x - k * r, y + r)} ${P2(x - r, y + k * r)} ${P2(x - r, y)}Z`; }
  let r = base * 0.45; const lf = [], rt = [], n = a.length;
  for (let i = 0; i < n; i++) {
    const p = a[Math.max(0, i - 1)], q = a[Math.min(n - 1, i + 1)], dx = q.x - p.x, dy = q.y - p.y, len = Math.hypot(dx, dy) || 1;
    const force = q.p ? 0.35 + q.p * 1.1 : clamp(1.25 - (len / Math.max(1, (q.t - p.t) || 16)) * 0.42, 0.42, 1.15);
    r += (base * 0.62 * force - r) * 0.25;
    const w = r * Math.min(1, 0.45 + i * 0.18, 0.3 + (n - 1 - i) * 0.2), nx = (-dy / len) * w, ny = (dx / len) * w;
    lf.push({ x: a[i].x + nx, y: a[i].y + ny }); rt.push({ x: a[i].x - nx, y: a[i].y - ny });
  }
  const o = [...lf, ...rt.reverse()], m = (i) => { const p = o[i % o.length], q = o[(i + 1) % o.length]; return P2((p.x + q.x) / 2, (p.y + q.y) / 2); };
  let d = "M" + m(o.length - 1);
  for (let i = 0; i < o.length; i++) d += `Q${P2(o[i].x, o[i].y)} ${m(i)}`;
  return d + "Z";
}
const shiftPath = (d, dx, dy) => { let i = 0; return d.replace(/-?\d+(?:\.\d+)?/g, (n) => r2(+n - (i++ % 2 ? dy : dx))); };
const spanOf = (a) => { const x = Math.min(...a.map((p) => p.x)), y = Math.min(...a.map((p) => p.y)); return { x, y, w: Math.max(...a.map((p) => p.x)) - x, h: Math.max(...a.map((p) => p.y)) - y }; };
/** Path text (M L Q C Z) -> PDF operators in the current space. */
function pathOps(P, d) {
  const ops = []; let x = 0, y = 0;
  for (const [, c, s] of d.matchAll(/([MLQCZ])([^MLQCZ]*)/g)) {
    const n = (s.match(/-?\d+(?:\.\d+)?/g) || []).map(Number);
    if (c === "M") ops.push(P.moveTo(n[0], n[1])); else if (c === "L") ops.push(P.lineTo(n[0], n[1])); else if (c === "C") ops.push(P.appendBezierCurve(...n));
    else if (c === "Q") ops.push(P.appendBezierCurve(x + (2 / 3) * (n[0] - x), y + (2 / 3) * (n[1] - y), n[2] + (2 / 3) * (n[0] - n[2]), n[3] + (2 / 3) * (n[1] - n[3]), n[2], n[3]));
    else { ops.push(P.closePath()); continue; }
    [x, y] = n.slice(-2);
  }
  return ops;
}
const oval = (w, h) => { const k = 0.5523, a = w / 2, b = h / 2; return `M0 ${b}C0 ${b - k * b} ${a - k * a} 0 ${a} 0C${a + k * a} 0 ${w} ${b - k * b} ${w} ${b}C${w} ${b + k * b} ${a + k * a} ${h} ${a} ${h}C${a - k * a} ${h} 0 ${b + k * b} 0 ${b}Z`; };
const quad = (x, y, w, h) => `M${r2(x)} ${r2(y)}L${r2(x + w)} ${r2(y)}L${r2(x + w)} ${r2(y + h)}L${r2(x)} ${r2(y + h)}Z`;
const SYM = { tick: "M10 55L38 84L90 16", cross: "M16 16L84 84M84 16L16 84", dot: oval(100, 100) };
/** The parts of a shape in its own box: [{d, fill, stroke, sw, op, blend, box}] */
function parts(o) {
  const { w, h } = o;
  if (o.t === "rect" || o.t === "ellipse") { const s = o.stroke ? Math.min(o.sw, w, h) / 2 : 0, d = o.t === "rect" ? quad(s, s, w - 2 * s, h - 2 * s) : shiftPath(oval(w - 2 * s, h - 2 * s), -s, -s); return [{ d, fill: o.fill, stroke: o.stroke, sw: o.sw, op: o.op }]; }
  if (o.t === "line") {
    const [a, b] = o.pts, sw = o.sw, res = [], len = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, ux = (b[0] - a[0]) / len, uy = (b[1] - a[1]) / len, k = o.arrow ? Math.min(len, 6 + sw * 3) : 0;
    res.push({ d: `M${P2(...a)}L${P2(b[0] - ux * k * 0.8, b[1] - uy * k * 0.8)}`, stroke: o.stroke, sw, op: o.op });
    if (k) res.push({ d: `M${P2(...b)}L${P2(b[0] - ux * k - uy * k * 0.5, b[1] - uy * k + ux * k * 0.5)}L${P2(b[0] - ux * k + uy * k * 0.5, b[1] - uy * k - ux * k * 0.5)}Z`, fill: o.stroke, op: o.op });
    return res;
  }
  if (o.t === "ink") return [{ d: o.d, box: [o.bw, o.bh], ...(o.solid ? { fill: o.stroke } : { stroke: o.stroke, sw: o.sw }), op: o.op }];
  if (o.t === "sym") return [{ d: SYM[o.k], box: [100, 100], ...(o.k === "dot" ? { fill: o.stroke } : { stroke: o.stroke, sw: 13 }), op: o.op }];
  if (o.t === "mark") {
    if (o.k === "hl") return [{ d: o.rects.map((q) => quad(...q)).join(""), box: [o.bw, o.bh], fill: o.stroke, op: o.op, blend: true }];
    return [{ d: o.rects.map(([x, y, rw, rh]) => { const t = Math.max(0.7, rh * 0.06), at = o.k === "ul" ? y + rh * 0.9 : y + rh * 0.58; return quad(x, at - t / 2, rw, t); }).join(""), box: [o.bw, o.bh], fill: o.stroke, op: o.op }];
  }
  return [];
}
const stampSize = (o) => Math.max(4, Math.min(o.h * 0.6, ((o.w - o.h * 0.5) / (wide(o.text, { fam: "sans", bold: true, size: 100 }) || 1)) * 100));

/* ---------- Objects on screen ---------- */
function drawing(o) {
  const s = svg("svg", { width: Math.max(o.w, 1), height: Math.max(o.h, 1), overflow: "visible" });
  for (const p of parts(o)) {
    const n = svg("path", { d: p.d, fill: p.fill || "none", stroke: p.stroke || "none", "stroke-width": p.sw, "stroke-linecap": o.t === "rect" ? "butt" : "round", "stroke-linejoin": o.t === "rect" ? "miter" : "round", opacity: p.op ?? 1 });
    if (p.box) n.setAttribute("transform", `scale(${o.w / (p.box[0] || 1)} ${o.h / (p.box[1] || 1)})`);
    s.append(n);
  }
  return s;
}
/** The name for new notes, kept for this visit only. */
const byName = (v) => { try { if (v == null) return sessionStorage.getItem("pb-note-name") || ""; if (v) sessionStorage.setItem("pb-note-name", v); else sessionStorage.removeItem("pb-note-name"); } catch { /* not remembered */ } return v || ""; };
const NAMES = { text: "Text", img: "Picture", rect: "Rectangle", ellipse: "Ellipse", line: "Line", ink: "Drawing", sym: "Mark", mark: "Text mark", stamp: "Stamp", link: "Link", note: "Note" };
const BIG = 8; // changed words are set large and made small again: a browser puts the baseline on whole pixels, which would lift small letters off the line
const VIEW = {
  text(o) { if (o.bits) return o.bits.map((b) => el("div.tx", { dir: "auto", style: { position: "absolute", left: b.x + "px", top: BASE[o.fam] * o.size + b.dy - BASE[b.fam] * b.size + "px", font: cssFont(b, b.size * BIG), lineHeight: LH, whiteSpace: "pre", color: b.color, opacity: o.op ?? 1, transform: `scale(${b.w / (wide(b.s, b) || 1) / BIG},${1 / BIG})` } }, b.s)); if (o.slots) return [el("div.tx", { style: { font: cssFont(o), lineHeight: LH, color: o.color, opacity: o.op ?? 1, height: LH * o.size + "px" } }, slotted(o).map(([c, x]) => el("span.tx-s", { style: { left: x + "px" } }, c)))]; const a = el("div.tx", { style: { font: cssFont(o), lineHeight: LH, color: o.color, textAlign: o.align || "left", opacity: o.op ?? 1, width: o.w / (o.sx || 1) + "px", transform: o.sx ? `scaleX(${o.sx})` : "" } }, wrap(o).map((l) => el("div", {}, l || "\u200b"))); return o.bg ? [el("i.bgc", { style: { background: o.bg } }), a] : [a]; },
  img: (o, ed) => [el("img", { src: ed.assets[o.key].url, alt: "", draggable: "false", style: { opacity: o.op ?? 1 } })],
  stamp: (o) => [el("div.st", { style: { color: o.stroke, borderColor: o.stroke, borderWidth: o.h * 0.07 + "px", borderRadius: o.h * 0.12 + "px", fontSize: stampSize(o) + "px", opacity: o.op ?? 1, fontFamily: FAM.sans[4] } }, o.text)],
  link: (o) => [el("div.lk", {}, el("span", {}, o.url || (o.page ? "Page " + o.page : "No address yet")))],
  note: (o) => [el("div.nt", { title: o.text, style: { background: o.stroke } }, icon("note"))],
};
const TYPES = ["rect", "ellipse", "line", "ink", "sym", "mark"];

/* ---------- Editor ---------- */
/** The words for the hand in use: a finger taps. */
const finger = () => matchMedia("(pointer:coarse)").matches, said = (t) => (finger() && t ? t.replace(/\bClick\b/g, "Tap").replace(/\bclicking\b/g, "tapping").replace(/\bclick\b/g, "tap") : t);
const today = (f) => { const d = new Date(), p = (n) => String(n).padStart(2, "0"), M = d.toLocaleString("en-GB", { month: "long" }); return { dmy: `${p(d.getDate())}/${p(d.getMonth() + 1)}/${d.getFullYear()}`, dash: `${p(d.getDate())}-${p(d.getMonth() + 1)}-${d.getFullYear()}`, mon: dayWay === "en-US" ? `${d.toLocaleString("en-US", { month: "short" })} ${d.getDate()}, ${d.getFullYear()}` : `${d.getDate()} ${d.toLocaleString("en-US", { month: "short" })} ${d.getFullYear()}`, long: dayWay === "en-US" ? `${M} ${d.getDate()}, ${d.getFullYear()}` : `${d.getDate()} ${M} ${d.getFullYear()}`, iso: `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`, mdy: `${p(d.getMonth() + 1)}/${p(d.getDate())}/${d.getFullYear()}` }[f]; };
const TOOLS = {
  select: { name: "Select", hint: "Click something you added to move, resize or change it. Drag an empty part to scroll." },
  edittext: { name: "Edit text", stay: true, hint: "Click a line of the page to replace it. The old words are covered, but stay underneath in the file. To remove them for good, use Redact PDF." },
  text: { name: "Add text", how: "click", hint: "Click where the text should start." },
  image: { name: "Picture", how: "now" }, sign: { name: "Signature", how: "now" }, initials: { name: "Initials", how: "now" },
  date: { name: "Date", how: "click", hint: "Click where the date goes." },
  tick: { name: "Tick", how: "click", stay: true, hint: "Click each box to tick." }, cross: { name: "Cross", how: "click", stay: true, hint: "Click each box to cross." }, dot: { name: "Dot", how: "click", stay: true, hint: "Click each circle to fill." },
  stamp: { name: "Stamp", how: "click", hint: "Choose the words, then click the page." },
  whiteout: { name: "Whiteout", how: "drag", stay: true, hint: "Drag over what should be covered. It is hidden, not removed: anyone can still copy it from the file. To remove it, use Redact PDF." },
  rect: { name: "Rectangle", how: "drag", hint: "Drag on the page, or tap for a small one. Hold Shift for a square." }, ellipse: { name: "Ellipse", how: "drag", hint: "Drag on the page, or tap for a small one. Hold Shift for a circle." },
  line: { name: "Line", how: "line", hint: "Drag from one end to the other, or tap for a short one. Hold Shift to keep it straight." }, arrow: { name: "Arrow", how: "line", hint: "Drag towards what the arrow points at, or tap for a short one." },
  pen: { name: "Pen", how: "pen", stay: true, hint: "Draw on the page." },
  hl: { name: "Highlight", how: "mark", stay: true, hint: "Drag across the words, or tap one word. Where there is no text, a box is highlighted." }, ul: { name: "Underline", how: "mark", stay: true, hint: "Drag across the words to underline, or tap one word." }, st: { name: "Strike out", how: "mark", stay: true, hint: "Drag across the words to strike out, or tap one word." },
  link: { name: "Link", how: "drag", hint: "Drag over the area that should open a web page or another page." }, note: { name: "Note", how: "click", hint: "Click where the note goes. Readers open it by clicking the icon." },
};
const DEF = {
  text: { fam: "sans", size: 12, color: "#000000", align: "left", bold: false, italic: false, op: 1 }, date: { fam: "sans", size: 12, color: "#000000", fmt: dayWay === "en-US" ? "mdy" : "dmy" },
  tick: { stroke: "#0b6638", big: 14 }, cross: { stroke: "#b42318", big: 13 }, dot: { stroke: "#000000", big: 9 }, stamp: { stroke: "#b42318", text: "APPROVED", op: 0.9 }, whiteout: { fill: "#ffffff" },
  rect: { stroke: "#b42318", sw: 2, fill: "", op: 1 }, ellipse: { stroke: "#b42318", sw: 2, fill: "", op: 1 }, line: { stroke: "#b42318", sw: 2, op: 1 }, arrow: { stroke: "#b42318", sw: 2, op: 1 }, pen: { stroke: "#1a3fb0", sw: 2, op: 1 },
  hl: { stroke: "#ffe14d", op: 1 }, ul: { stroke: "#0b6638", op: 1 }, st: { stroke: "#b42318", op: 1 }, note: { stroke: "#ffd84d", text: "" }, link: { url: "", page: null },
};
const STAMPS = ["APPROVED", "DRAFT", "PAID", "CONFIDENTIAL", "RECEIVED", "REJECTED", "COPY", "ORIGINAL"];
/** cfg: {objs: what is there already, tools: [ids], more: [ids], own: {tools, types: {t: {name, view, props, fit, min, handles}}, defs}} */
export function editor(v, cfg) {
  const own = cfg.own || {}, tools = { ...TOOLS, ...own.tools }, types = own.types || {}, def = structuredClone({ ...DEF, ...own.defs });
  const ed = { v, objs: cfg.objs || [], assets: {}, tool: "select", sel: null, def, tools };
  let hist = [ed.objs], hi = 0, saved = ed.objs, clip = null, editing = null, drag = null, loose = null, run = null, made = null; // loose: what a tool that stays in hand has just put down
  const get = (id = ed.sel) => ed.objs.find((o) => o.id === id), fires = [];
  const held = () => get() || (loose && get(loose)) || null, free = () => { loose = null; if (ed.sel) ed.pick(null); else frame(), panel(); };
  ed.get = get; ed.onchange = (f) => fires.push(f);
  Object.defineProperty(ed, "dirty", { get: () => ed.objs !== saved }); ed.clean = () => (saved = ed.objs);
  const fit = (o) => { const T = types[o.t]; if (T?.fit) return T.fit(o); if (o.t !== "text") return o; if (o.src && !o.plain) return lined(o); if (o.slots) return { ...o, fix: false, w: Math.max(...slotted(o).map((q) => q[1]), ...o.slots) + o.size * 0.5, h: LH * o.size }; const ls = wrap(o); const w = o.fix ? o.w : Math.max(4, ...ls.map((l) => wide(l, o))) * (o.sx || 1) + 1; return { ...o, w, h: ls.length * LH * o.size }; };
  ed.put = (id, patch) => { ed.objs = ed.objs.map((o) => (o.id === id ? (o.src && !o.plain ? bend(o, patch || {}) : fit({ ...o, ...patch })) : o)); draw(); };
  /* A changed line of the page (o.src: the old line, from line-edit.js). Only the new words are things of their own, until the line is moved, resized or coloured (o.whole).
     With another font it is a text like any other (o.plain). */
  const mixed = (S) => new Set(S.units.map((u) => [u.t.fam, u.t.bold, u.t.italic].join())).size > 1, ONE = "All words of this line now have the same style.";
  const cover = (S, from, to, c) => {
    const up = S.up ?? 0.95 * S.size, y = S.y - up, h = up + (S.down ?? 0.28 * S.size), a = Math.min(1, S.gap * 0.4), l0 = Math.max(a, from < S.x + 0.1 ? S.lean?.[0] || 0 : 0), r0 = Math.max(a, to > S.x2 - 0.1 ? S.lean?.[1] || 0 : 0), any = to - from > 0.01, x = from - (any ? l0 : a), w = any ? to - from + l0 + r0 : 0;
    return { x, y, w, h, c, ...(S.under?.length && w && { l: S.under.map((l) => ({ ...l, x: Math.max(l.x, x), w: Math.min(l.x + l.w, x + w) - Math.max(l.x, x) })).filter((l) => l.w > 0) }) };
  };
  function lined(o) {
    const S = o.src, k = o.size / S.main.size, q = relay(S, o.text, o.whole), w = Math.max(o.text ? 4 : S.x2 - S.x, q.x2 - q.x) * k, far = S.rtl ? S.lo - q.x : q.x2 - S.hi;
    return { ...o, w, h: LH * o.size, x: !o.whole ? q.x : S.rtl ? o.x + o.w - w : o.x, y: o.whole ? o.y : S.y - BASE[S.main.fam] * S.main.size, bits: q.bits.map((b) => ({ ...b, x: (b.x - q.x) * k, w: b.w * k, size: b.size * k, dy: b.dy * k, color: o.color === o.ink ? b.color || o.ink : o.color })), cov: cover(S, q.from, q.to, o.cov.c), over: !o.whole && far > -1, moved: q.moved };
  }
  function bend(o, q) {
    const n = { ...o, ...q }, not = (l) => l.some((k) => k in q && q[k] !== o[k]); if (q.fix || q.plain || not(["fam", "bold", "italic", "align"])) { const { bits, ...m } = n, f = (!editing && mixed(o.src) && setTimeout(() => by.hint(ONE, 6000, true)), fit({ ...m, plain: true, whole: true, cov: cover(o.src, o.src.x, o.src.x2, o.cov.c) })); return o.src.rtl && !q.fix ? { ...f, x: o.x + o.w - f.w } : f; }
    return fit(not(["x", "y", "p", "r", "size", "color", "op"]) ? { ...n, whole: true } : n);
  }
  ed.commit = () => { if (ed.objs === hist[hi]) return; hist = hist.slice(0, hi + 1); hist.push(ed.objs); if (hist.length > 200) hist.shift(); hi = hist.length - 1; bar(); fires.forEach((f) => f()); };
  /** Like commit, but steps of one kind within two seconds are one undo. */
  const group = (k) => { if (ed.objs === hist[hi]) return; const t = performance.now(); if (run && run.k === k && t - run.t < 2000 && hist[hi] === run.objs && hi === hist.length - 1 && saved !== run.objs) { hist[hi] = ed.objs; bar(); fires.forEach((f) => f()); } else ed.commit(); run = { k, t, objs: ed.objs }; };
  ed.add = (o, { pick = true, commit = true } = {}) => { o = fit({ id: uid(), r: 0, ...o }); ed.objs = [...ed.objs, o]; made = touched(); if (pick) ed.sel = o.id; else { ed.sel = null; loose = o.t === "ink" ? null : o.id; } draw(); if (commit) ed.commit(); panel(); return o; };
  ed.del = (id = held()?.id) => { if (!id) return; ed.objs = ed.objs.filter((o) => o.id !== id); if (ed.sel === id) ed.sel = null; draw(); ed.commit(); panel(); };
  ed.pick = (id) => { if (ed.sel === id && !loose) return; loose = null; ed.sel = id; frame(); panel(); };
  const travel = (d) => { stopEdit(); if (!hist[hi + d]) return; hi += d; ed.objs = hist[hi]; if (!get()) ed.sel = null; draw(); bar(); panel(); fires.forEach((f) => f()); };
  /** Takes back what was only just put down, as if it had never been there. */
  ed.never = (id) => { if (hi > 0 && !hist[hi - 1].some((o) => o.id === id) && hist[hi].some((o) => o.id === id)) {
    hist.length = hi; hi--; const l = ed.objs.filter((o) => o.id !== id), h = hist[hi];
    if (l.length === h.length && l.every((o, i) => o === h[i])) { ed.objs = h; if (ed.sel === id) ed.sel = null; draw(); bar(); panel(); fires.forEach((f) => f()); return; } // nothing else changed, so Undo has no empty step
  } ed.del(id); };
  ed.undo = () => travel(-1); ed.redo = () => travel(1);
  const nameOf = (o) => o.nm || types[o.t]?.name || NAMES[o.t] || "Object";
  const spot = (o, dx = 0, dy = 0, p = v.pages[o.p]) => ({ x: clamp(o.x + dx, -o.w * 0.6, p.w - o.w * 0.4), y: clamp(o.y + dy, -o.h * 0.6, p.h - o.h * 0.4) });
  ed.copyOf = (o, p, shift = 10) => { const { cov, ...c } = o.src && !o.plain ? { ...fit({ ...o, whole: true }), src: null } : o; return { ...c, id: uid(), p, ...spot(o, shift, shift, v.pages[p]) }; };
  ed.dup = () => { const o = get(); if (o) { stopEdit(); ed.add(ed.copyOf(o, o.p)); } };
  const order = (d) => { const o = get(), i = ed.objs.indexOf(o); if (!o) return; const a = ed.objs.filter((x) => x !== o); a.splice(d === Infinity ? a.length : d === -Infinity ? 0 : clamp(i + d, 0, a.length), 0, o); if (a.some((x, k) => x !== ed.objs[k])) { ed.objs = a; draw(); ed.commit(); } };
  ed.spread = async () => {
    const o = held(); if (!o) return; stopEdit();
    const inp = el("input", { type: "text", placeholder: "all", "aria-label": "Pages", autocomplete: "off" }), bad = el("p.bad", { hidden: true, role: "alert" });
    const row = field("Pages", inp, "Such as 2-5, 8, last. Leave empty for every page."), pk = pickPages(inp, true); row.append(pk.box); pk.files([{ pdf: true, name: "this file", pages: v.n, js: v.doc }]);
    const ix = await dialog("Copy to other pages", el("div", {}, row, bad), [{ label: "Copy", value: () => { try { return pageList(inp.value, v.n); } catch (e) { bad.textContent = e.message; bad.hidden = false; return false; } } }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!ix) return; const like = (q, i) => q.p === i && q.t === o.t && q.k === o.k && q.text === o.text && q.key === o.key && q.d === o.d && Math.hypot(q.x - o.x, q.y - o.y) + Math.abs(q.w - o.w) + Math.abs(q.h - o.h) < 1, to = [...new Set(ix)].filter((i) => i !== o.p && !ed.objs.some((q) => like(q, i))); if (!to.length) return by.hint("It is there already.", 2500);
    ed.objs = [...ed.objs, ...to.map((p) => ed.copyOf(o, p, 0))]; draw(); ed.commit(); by.hint(`Copied to ${plural(to.length, "page")}.${to.some((i) => Math.abs(v.pages[i].w - v.pages[o.p].w) + Math.abs(v.pages[i].h - v.pages[o.p].h) > 2) ? " Some have another size, so look at those." : ""}`, 6000, true);
  };

  /* drawing */
  const els = new Map();
  function draw() {
    const live = new Set();
    ed.objs.forEach((o, z) => {
      live.add(o.id); let n = els.get(o.id);
      if (!n) { n = el("div.ob", { tabindex: "0", role: "button", onfocus: () => ed.tool === "select" && !by.aiming && ed.pick(o.id) }); n.oid = o.id; els.set(o.id, n); }
      if (n.o !== o && editing !== o.id) {
        n.o = o; n.className = "ob ob-" + o.t; n.setAttribute("aria-label", `${nameOf(o)}${o.text ? ": " + o.text.slice(0, 40) : ""}, page ${o.p + 1}`);
        Object.assign(n.style, { left: o.x + "px", top: o.y + "px", width: o.w + "px", height: o.h + "px", transform: o.r ? `rotate(${o.r}deg)` : "" });
        n.replaceChildren(...(types[o.t]?.view || VIEW[o.t] || ((x) => [drawing(x)]))(o, ed));
        if (o.cov) { n.cov ||= el("i.cov"); Object.assign(n.cov.style, { left: o.cov.x + "px", top: o.cov.y + "px", width: o.cov.w + "px", height: o.cov.h + "px", background: o.cov.c }); n.cov.replaceChildren(...(o.cov.l || []).map((l) => el("i", { style: { position: "absolute", left: l.x - o.cov.x + "px", top: l.y - o.cov.y + "px", width: l.w + "px", height: l.h + "px", background: l.c } }))); }
      }
      const par = v.pages[o.p][o.t === "mark" && o.k === "hl" ? "hl" : "ov"]; // the blend works between layers, so highlights sit on top, here and in the file
      if (n.parentNode !== par) { const f = n === document.activeElement; par.append(n); if (f) n.focus({ preventScroll: true }); }
      if (n.cov && n.cov.parentNode !== par) par.append(n.cov);
      n.style.zIndex = z * 2 + 2; if (n.cov) n.cov.style.zIndex = z * 2 + 1;
    });
    for (const [id, n] of els) if (!live.has(id)) { n.cov?.remove(); n.remove(); els.delete(id); }
    frame();
  }
  const fr = el("div.fr"), guides = [el("i.gx"), el("i.gy")], cache = {};
  const handlesOf = (o) => types[o.t]?.handles || (o.t === "line" ? ["p0", "p1"] : o.t === "note" ? [] : o.t === "text" ? (o.slots ? ["rot"] : ["nw", "ne", "se", "sw", "e", "w", "rot"]) : o.t === "sym" || o.t === "img" || o.t === "ink" ? ["nw", "ne", "se", "sw", "rot"] : o.t === "mark" || o.t === "link" ? ["nw", "n", "ne", "e", "se", "s", "sw", "w"] : ["nw", "n", "ne", "e", "se", "s", "sw", "w", "rot"]);
  const HN = { nw: [-1, -1], n: [0, -1], ne: [1, -1], e: [1, 0], se: [1, 1], s: [0, 1], sw: [-1, 1], w: [-1, 0] };
  function frame() {
    const o = held(); for (const [id, n] of els) n.classList.toggle("on", id === ed.sel); by.sync();
    if (!o) return fr.remove();
    const z = v.z, p = v.pages[o.p]; if (fr.parentNode !== p.top) p.top.append(fr);
    Object.assign(fr.style, { left: o.x * z + "px", top: o.y * z + "px", width: o.w * z + "px", height: o.h * z + "px", transform: o.r ? `rotate(${o.r}deg)` : "" });
    const hs = handlesOf(o), small = Math.min(o.w, o.h) * z < 34, key = o.t + small + !!o.slots;
    if (cache.key !== key) { cache.key = key; fr.replaceChildren(...hs.filter((h) => !small || /^(se|rot|p.)$/.test(h) || (h === "e" && o.t === "text")).map((h) => { const n = el("i.h.h-" + h); n.dataset.h = h; if (HN[h]) Object.assign(n.style, { left: (HN[h][0] + 1) * 50 + "%", top: (HN[h][1] + 1) * 50 + "%" }); return n; })); }
    fr.classList.toggle("ndg-l", !get()); // only just put down: a frame, but no handles in the way of the next tap
    if (o.t === "line") [...fr.children].forEach((n, i) => Object.assign(n.style, { left: o.pts[i][0] * z + "px", top: o.pts[i][1] * z + "px" }));
    fr.classList.toggle("seg", o.t === "line"); fr.classList.toggle("sm", small && o.t !== "line");
  }
  const by = stepsBy(ed, v, { held, free, fit, group, commit: ed.commit, refresh: () => panel(), icon, handles: handlesOf, min: (o) => types[o.t]?.min || (o.t === "text" ? 6 : 3), base: (o) => BASE[o.fam || "sans"], lineBox: (a, b) => lineBox(a, b), nodeOf: () => els.get(held()?.id), frameOf: () => (held() && fr.isConnected ? fr : null) });
  v.listen("zoom", frame);

  /* typing in place */
  const small = () => by.mode === "foot" || by.mode === "low" || finger();
  /** Fills the box to type in: every word with its own look. A phone zooms the website in on letters under 16 pixels, so there they are set large and made small again. */
  function fill(o, t, text) {
    const f = finger() ? Math.max(1, 16.5 / o.size) : 1, big = (q) => cssFont(q, q.size * f), sx = o.sx || 1; t.typeF = f;
    Object.assign(t.style, { font: big(o), lineHeight: LH, color: o.color, opacity: o.op ?? 1, textAlign: o.align || "left", transform: f > 1 || o.sx ? `scale(${sx / f},${1 / f})` : "", whiteSpace: o.fix ? "pre-wrap" : "pre", width: o.fix ? (o.w / sx) * f + "px" : "auto", minWidth: "4px", wordSpacing: "" });
    if (!o.src || o.plain) return void (t.textContent = text);
    const S = o.src, k = o.size / S.main.size; t.dir = S.rtl ? "rtl" : "ltr"; if (S.rtl) t.style.transformOrigin = "100% 0"; if (!S.rtl || S.gap > S.sw * 1.3) t.style.wordSpacing = ((S.gap / sx) - S.sw) * k * f + "px";
    const l = []; for (const q of relay(S, text).seq) { const s = " ".repeat(q.n) + q.s, b = l.at(-1); if (b && b.t === q.t) b.s += s; else l.push({ s, t: q.t }); } // words after each other with one look share a piece
    t.replaceChildren(...l.map((q) => el("span", { style: { font: big({ ...q.t, size: q.t.size * k }), color: o.color === o.ink ? q.t.color || o.ink : o.color } }, q.s)));
  }
  const caret = (t) => { const s = getSelection(); if (!s.rangeCount || !t.contains(s.getRangeAt(0).endContainer)) return null; const r = s.getRangeAt(0).cloneRange(), a = r.cloneRange(); r.selectNodeContents(t); r.setEnd(a.endContainer, a.endOffset); return r.toString().length; };
  const setCaret = (t, n) => { const s = getSelection(), r = document.createRange(), w = document.createTreeWalker(t, 4); let q; r.selectNodeContents(t); r.collapse(false); while (n != null && (q = w.nextNode())) { if (n <= q.length) { r.setStart(q, n); r.collapse(true); break; } n -= q.length; } s.removeAllRanges(); s.addRange(r); };
  const boxed = (t) => { const r = t.getBoundingClientRect(), p = v.pages[get(editing).p].el.getBoundingClientRect(); Object.assign(fr.style, { left: r.left - p.left + "px", width: r.width + "px", height: r.height + "px" }); };
  function edit(id, all, a) {
    const o = get(id); if (!o || o.t !== "text") return; stopEdit(); ed.pick(id); typed.come(o, a);
    const n = els.get(id); let t = n.querySelector(".tx"); if (!t || o.bits) { t = el("div.tx"); n.replaceChildren(t); } editing = id; fr.classList.add("typing"); n.classList.add("on-t");
    if (o.src && n.cov && !o.plain) { const c = cover(o.src, o.src.x, o.src.x2, o.cov.c); Object.assign(n.cov.style, { left: c.x + "px", width: c.w + "px" }); if (o.src.rtl) Object.assign(n.style, { left: "auto", right: v.pages[o.p].w - o.x - o.w + "px" }); }
    fill(o, t, o.text); if (!o.fix) n.style.width = "auto"; n.style.height = "auto";
    t.contentEditable = "true"; try { t.contentEditable = "plaintext-only"; } catch {}
    t.setAttribute("role", "textbox"); t.setAttribute("aria-label", "Text"); t.setAttribute("aria-multiline", "true"); t.spellcheck = false;
    t.focus({ preventScroll: true }); const s = getSelection(), r = document.createRange(); r.selectNodeContents(t); if (!all) r.collapse(false); s.removeAllRanges(); s.addRange(r);
    if (a && small()) { const q = v.pages[o.p].el.getBoundingClientRect(), c = document.caretRangeFromPoint?.(q.left + a.x * v.z, q.top + (o.y + o.h / 2) * v.z); if (c && t.contains(c.startContainer)) { s.removeAllRanges(); s.addRange(c); } } // the finger said where
    t.oninput = () => { boxed(t); typed.follow(); }; if (t.typeF > 1 || o.src) boxed(t); typed.follow(true);
    t.onpaste = (e) => { if (e.clipboardData.files.length && !e.clipboardData.types.includes("text/plain")) return; e.preventDefault(); e.stopPropagation(); document.execCommand("insertText", false, e.clipboardData.getData("text/plain")); };
    t.onblur = () => stopEdit();
  }
  function stopEdit() {
    if (!editing) return; const id = editing, n = els.get(id), t = n?.querySelector(".tx"); editing = null; fr.classList.remove("typing"); n?.classList.remove("on-t"); if (n) n.style.right = ""; typed.leave();
    if (!t) return; const o = get(id), styled = ed.objs !== hist[hi]; let s = t.innerText.replace(/\r/g, "").replace(/\n$/, ""); t.onblur = null; n.o = null;
    if (!o) return; const line = o.src && !o.plain; if (line) s = s.replace(/\u00a0/g, " ").trimEnd();
    if ((!s.trim() && !line) || (o.was != null && s === o.was && o.fresh && !styled)) { ed.objs = ed.objs.filter((x) => x.id !== id); if (ed.sel === id) ed.sel = null; draw(); if (hist[hi].some((x) => x.id === id)) { if (o.fresh) { hist.length = hi; hi--; ed.objs = hist[hi]; draw(); bar(); } else ed.commit(); } panel(); return; }
    const { fresh, ...rest } = o; ed.objs = ed.objs.map((x) => (x.id === id ? (line && s.includes("\n") ? bend({ ...rest, text: s }, { plain: true }) : fit({ ...rest, text: s })) : x)); draw();
    if (fresh) { hist[hi] = ed.objs; fires.forEach((f) => f()); } else if (s !== o.text || styled) ed.commit(); else ed.objs = hist[hi], draw();
    panel(); if (o.src && (s !== o.text || (styled && o.plain))) tellLine(get(id));
  }
  /** What could not be kept is said, and nothing is changed without a word. */
  const fonts = new Set();
  function tellLine(o) {
    const S = o?.src; if (!S) return; const l = [];
    if (S.loose) l.push("This line could not be taken apart word by word, so all of it was written again. Compare it with the page.");
    else if (o.plain) { if (/\n/.test(o.text)) l.push("With more than one line, all of it was written again."); if (mixed(S)) l.push(ONE); }
    else if (o.over) l.push(S.hi < v.pages[o.p].w - 0.5 && !S.rtl ? "It now runs into the words beside it. Make it shorter, or smaller." : S.rtl && S.lo > 0.5 ? "It now runs into the words beside it. Make it shorter, or smaller." : "It now runs over the edge of the page. Make it shorter, or smaller.");
    if (!l.length && !S.loose && !o.plain && S.units.length > 4 && S.gap > S.sw * 1.25 && Math.abs(o.moved) > 1) l.push(`The gaps between the words were kept, so this line now ends a little ${o.moved > 0 ? "later" : "earlier"} than the lines around it.`);
    if (S.odd && !fonts.has(S.odd) && o.text) { fonts.add(S.odd); l.push(`The font of this line (${S.odd}) can not be used for new words. ${o.moved ? "What you typed and the words after it are" : "What you typed is"} in a similar one.`); }
    if (!o.text && !o.plain) l.push("The words are covered.");
    if (l.length) by.hint(l.join(" "), 9000, true);
  }
  /* On a phone: the page comes near while typing, one row of buttons takes the place of all others, and after it the page goes back to where it was. */
  const typed = (() => {
    let was = null, wait = 0; const down = new Set(), vv = window.visualViewport, hold = (e) => e.preventDefault(); // the buttons leave the keyboard open
    const tap = (l, t, f) => el("button.tb", { type: "button", "aria-label": l, title: l, onpointerdown: hold, onmousedown: hold, onclick: f }, t);
    const style = (patch) => { const o = get(editing); if (!o) return; const t = els.get(o.id).querySelector(".tx"), at = caret(t), s = t.innerText.replace(/\n$/, ""); ed.put(o.id, patch(o)); fill(get(o.id), t, s); setCaret(t, at); boxed(t); look(); follow(); };
    const num = el("output", { "aria-label": "Size" }), bold = tap("Bold", el("b", {}, "B"), () => style((o) => ({ bold: !o.bold }))), colour = el("input", { type: "color", "aria-label": "Colour", onpointerdown: hold, onmousedown: hold, oninput: () => { const id = editing || ed.sel; if (editing) style(() => ({ color: colour.value })); else if (id) ed.put(id, { color: colour.value }); }, onchange: () => !editing && ed.commit() });
    const step = (d) => () => style((o) => ({ size: clamp(Math.round((o.size + d) * 2) / 2, 3, 400) })), row = el("div.ed-ty", { role: "group", "aria-label": "While typing" }, tap("Smaller", "−", step(-1)), num, tap("Larger", "+", step(1)), bold, colour, el("button.tb.ed-ok", { type: "button", onpointerdown: hold, onmousedown: hold, onclick: () => { stopEdit(); const o = get(); if (o?.cov && ed.box.classList.contains("sm-ed")) setTimeout(() => !editing && ed.sel === o.id && free(), 160); S.focus({ preventScroll: true }); } }, "Done"));
    const look = () => { const o = get(editing); if (!o) return; num.textContent = String(Math.round(o.size * 10) / 10); bold.setAttribute("aria-pressed", String(!!o.bold)); colour.value = o.color; };
    /** The part of the screen that the keyboard leaves free. */
    const room = () => { if (!was) return; const h = Math.min(innerHeight, vv && vv.scale < 1.02 ? vv.height : innerHeight); ed.box.style.setProperty("--vis", Math.max(150, h - 4) + "px"); if (Math.abs(ed.box.getBoundingClientRect().top - (vv?.offsetTop || 0)) > 8) atTop(ed.box); follow(true); };
    function follow(first) {
      if (!was || !editing) return; const t = els.get(editing)?.querySelector(".tx"); if (!t) return; const s = S.getBoundingClientRect(), q = getSelection(); let r = q.rangeCount ? q.getRangeAt(0).getBoundingClientRect() : null; if (!r || (!r.height && !r.left)) { const b = t.getBoundingClientRect(); r = { left: b.right, right: b.right, top: b.bottom - 18, bottom: b.bottom }; }
      if (first) { const b = t.getBoundingClientRect(), fits = b.width < s.width - 24; S.scrollTop += r.top - s.top - Math.max(12, (s.height - (r.bottom - r.top)) * 0.3); S.scrollLeft += fits ? (b.left < s.left + 12 ? b.left - s.left - 12 : b.right > s.right - 12 ? b.right - s.right + 12 : 0) : r.left - s.left - s.width / 2; return; }
      if (r.top < s.top + 6) S.scrollTop += r.top - s.top - 6; else if (r.bottom > s.bottom - 10) S.scrollTop += r.bottom - s.bottom + 10; if (r.left < s.left + 16) S.scrollLeft += r.left - s.left - 40; else if (r.right > s.right - 16) S.scrollLeft += r.right - s.right + 40;
    }
    function come(o, a) {
      clearTimeout(wait); if (!small()) return; was ||= { z: v.z, fit: v.fit, l: S.scrollLeft, t: S.scrollTop, y: scrollY }; ed.box.classList.add("ed-typing"); if (o.size * v.z < 16) v.setZoom(16.5 / o.size, false);
      const p = v.pages[o.p].el; S.scrollLeft = p.offsetLeft + (a ? a.x : o.x) * v.z - S.clientWidth / 2; S.scrollTop = p.offsetTop + o.y * v.z - S.clientHeight * 0.3; editing = o.id; look(); editing = null; room();
    }
    const back = () => { clearTimeout(wait); wait = setTimeout(() => { if (!was || editing) return; if (down.size) return; const q = was; was = null; ed.box.classList.remove("ed-typing"); if (!q.own) v.setZoom(q.fit === false ? q.z : "fit", false); scrollTo(scrollX, q.y); if (!q.own) { S.scrollLeft = q.l; S.scrollTop = q.t; } frame(); by.see(); }, 60); };
    const press = (e) => { if (e.type === "pointerdown") { if (e.pointerType !== "mouse") down.add(e.pointerId); } else { down.delete(e.pointerId); if (was && !editing) back(); } }, kinds = ["pointerdown", "pointerup", "pointercancel"]; for (const k of kinds) addEventListener(k, press, true);
    v.listen("pinched", () => { if (was) was.own = true; }); // a size chosen with two fingers stays
    const seen = () => editing && follow(); document.addEventListener("selectionchange", seen); vv?.addEventListener("resize", room); addEventListener("resize", room);
    return { row, come, follow, leave: back, get on() { return !!was; }, end() { clearTimeout(wait); for (const k of kinds) removeEventListener(k, press, true); document.removeEventListener("selectionchange", seen); vv?.removeEventListener("resize", room); removeEventListener("resize", room); } };
  })();
  ed.edit = edit; ed.stopEdit = stopEdit; Object.defineProperty(ed, "typing", { get: () => typed.on });

  /* replacing a line of the page */
  function lines(p) {
    p.under.querySelectorAll(".ln").forEach((n) => n.remove());
    if (ed.tool !== "edittext" || !p.near) return;
    v.text(p).then((t) => {
      if (ed.tool !== "edittext" || p.under.querySelector(".ln")) return;
      for (const r of t.rows) { r.cut ||= r.segs.flatMap((s) => pieces(s, t.d.ink, t.d.v)).sort((a, b) => a.x - b.x).map((s, i, l) => Object.assign(s, { lo: l[i - 1]?.x2 ?? 0, hi: l[i + 1]?.x ?? p.w }));
        for (const s of r.cut) if (s.text && !ed.objs.some((o) => o.src === s)) { const n = el("div.ln", { tabindex: "0", role: "button", "aria-label": "Edit: " + s.text, style: { left: s.x - 1 + "px", top: s.y - s.size * 0.92 + "px", width: s.x2 - s.x + 2 + "px", height: s.size * 1.2 + "px" }, onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); swap(p, s); } } }); n.seg = s; p.under.append(n); } }
    });
  }
  const refreshLines = () => v.pages.forEach((p) => (p.near || p.under.firstChild) && lines(p));
  v.listen("near", lines); ed.onchange(refreshLines);
  function swap(p, s, a) {
    const m = s.main, q = colours(p, s), ink = m.color || q.ink, o = { fam: m.fam, bold: m.bold, italic: m.italic, size: m.size };
    const k = clamp((s.x2 - s.x) / (wide(s.text, o) || 1), 0.7, 1.25), sx = Math.abs(k - 1) > 0.015 ? Math.round(k * 1000) / 1000 : undefined; s.up ??= reach(p, s, -1, q.bg); s.down ??= reach(p, s, 1, q.bg); s.under ||= ruled(p, s); s.lean ??= [-1, 1].map((w) => lean(p, s, w, q.bg));
    const n = ed.add({ t: "text", nm: "Replaced text", p: p.i, x: s.x, y: s.y - BASE[m.fam] * m.size, w: s.x2 - s.x, h: 10, text: s.text, was: s.text, fresh: true, align: "left", color: ink, ink, ...o, ...(sx && { sx }), src: s, ...(s.loose && { plain: true, whole: true }), cov: { c: q.bg, ...(s.loose && cover(s, s.x, s.x2, q.bg)) } });
    edit(n.id, false, a);
  }
  /** Lines that run under the words, or close above them, read from the drawn page: they are drawn again where the old words are covered. */
  function ruled(p, s) {
    try {
      const k = p.cv.scale, g = p.cv.getContext("2d"), res = [];
      for (const l of p.txt.t?.d.h || []) {
        if ((l.p < s.y && (l.p > s.y - s.size * 0.7 || l.p < s.y - s.up - 1)) || l.p > s.y + Math.max(s.size * 0.32, s.down + 1) || l.b < s.x || l.a > s.x2) continue; let best = null;
        for (let i = 1; i < 10; i++) { const x = l.a + ((l.b - l.a) * i) / 10, y0 = Math.max(0, Math.round((l.p - 2.5) * k)), h = Math.ceil(5 * k), d = g.getImageData(clamp(Math.round(x * k), 0, p.cv.width - 1), y0, 1, h).data, at = clamp(Math.round(l.p * k) - y0, 0, h - 1), px = (j) => [d[j * 4], d[j * 4 + 1], d[j * 4 + 2]], bg = px(0), off = (j) => px(j).reduce((n, c, i) => n + Math.abs(c - bg[i]), 0); let dark = at; for (const j of [at - 1, at + 1]) if (j >= 0 && j < h && off(j) > off(dark)) dark = j; const own = /^#[0-9a-f]{6}$/i.test(l.c || "") ? rgbOf(l.c).map((n) => n * 255) : px(dark), top = own.reduce((n, c, i) => n + Math.abs(c - bg[i]), 0); if (top < 40 || off(dark) < 20) continue; let sum = 0; for (let j = 0; j < h; j++) sum += off(j) / top; if (!best || sum < best.n) best = { n: sum, c: own.map(Math.round) }; }
        if (best && best.n / k < 3 + 1 / k) { const h = l.w ? Math.max(0.25, l.w) : best.n / k; res.push({ x: l.a, w: l.b - l.a, y: l.p - h / 2, h, c: "#" + best.c.map((c) => c.toString(16).padStart(2, "0")).join("") }); }
      }
      return res;
    } catch { return []; }
  }
  /** How far to cover above a line (-1) or below it (1). Tall fonts have marks higher than usual, so it goes on to clear paper or a drawn rule. With another line close by, it ends in the clearest place between the two. */
  function reach(p, s, way, bg) {
    const base = s.size * (way < 0 ? 0.95 : 0.28);
    try {
      const k = p.cv.scale, by = (p.txt.t?.rows || []).filter((r) => (way < 0 ? r.y < s.y - s.size * 0.5 : r.y > s.y + s.size * 0.5) && r.segs.some((q) => q.x < s.x2 && q.x2 > s.x)).map((r) => ({ d: Math.abs(r.y - s.y), size: r.size })).sort((a, b) => a.d - b.d)[0];
      const a = s.size * (way < 0 ? 0.76 : 0.04), end = by ? by.d - by.size * (way < 0 ? 0.04 : 0.76) : Infinity, tight = end < s.size * (way < 0 ? 1.7 : 0.8), far = tight ? Math.max(end, a + 1 / k) : s.size * (way < 0 ? 1.7 : 0.75), from = tight ? a : base;
      const x = Math.max(0, Math.floor((s.x - 1) * k)), w = Math.min(p.cv.width - x, Math.ceil((s.x2 - s.x + 2) * k)), y0 = Math.round((s.y + way * from) * k), n = Math.max(1, Math.floor((far - from) * k)), top = way < 0 ? Math.max(0, y0 - n) : y0, h = Math.min(n, p.cv.height - top, way < 0 ? y0 - top : n); if (h < 1 || w < 1) return base;
      const d = p.cv.getContext("2d").getImageData(x, top, w, h).data, B = rgbOf(bg).map((c) => c * 255), ink = [...Array(h).keys()].map((i) => { const r = way < 0 ? h - 1 - i : i; let c = 0; for (let j = 0; j < w; j++) { const q = (r * w + j) * 4; if (Math.abs(d[q] - B[0]) + Math.abs(d[q + 1] - B[1]) + Math.abs(d[q + 2] - B[2]) > 40) c++; } return c; });
      if (tight) { // the widest clear strip between the two lines, else the row with the least on it
        let best = null; for (let i = 0; i < h; i++) if (!ink[i]) { let e = i; while (e + 1 < h && !ink[e + 1]) e++; if (!best || e - i > best[1] - best[0]) best = [i, e]; i = e; } if (!best) { const i = ink.indexOf(Math.min(...ink)); best = [i, i]; }
        return Math.min(from + (best[0] + best[1] + 1) / 2 / k, Math.max(base, from + (best[0] + 1.5) / k));
      }
      let last = -1; for (let i = 0; i < h; i++) { if (ink[i] > w * 0.6) break; if (ink[i]) last = i; else if (i - last > Math.max(1, s.size * 0.12 * k)) break; }
      return last < 0 ? base : Math.min(far, base + (last + 1.5) / k);
    } catch { return base; }
  }
  /** The same to the left (-1) and right (1) of the line, where slanted letters hang over their end. */
  function lean(p, s, way, bg) {
    try {
      const k = p.cv.scale, at = way < 0 ? s.x : s.x2, far = Math.min(s.size * 0.45, (way < 0 ? s.x - s.lo : s.hi - s.x2) - 0.5), n = Math.floor(far * k), y = Math.max(0, Math.floor((s.y - s.up) * k)), h = Math.ceil((s.y - s.size * 0.1) * k) - y, x0 = Math.round(at * k), x = way < 0 ? Math.max(0, x0 - n) : x0, w = Math.min(n, p.cv.width - x); if (n < 1 || h < 1 || w < 1) return 0;
      const d = p.cv.getContext("2d").getImageData(x, y, w, h).data, B = rgbOf(bg).map((c) => c * 255); let last = -1;
      for (let i = 0; i < w; i++) { const j = way < 0 ? w - 1 - i : i; let c = 0; for (let r = 0; r < h; r++) { const q = (r * w + j) * 4; if (Math.abs(d[q] - B[0]) + Math.abs(d[q + 1] - B[1]) + Math.abs(d[q + 2] - B[2]) > 40) c++; } if (c > h * 0.7) break; if (c) last = i; else if (i - last > Math.max(1, s.size * 0.12 * k)) break; }
      return last < 0 ? 0 : Math.min(far, (last + 1.5) / k);
    } catch { return 0; }
  }
  /** Paper and ink colours of a line, read from the drawn page. */
  function colours(p, s) {
    try {
      const k = p.cv.scale, x = Math.max(0, Math.floor((s.x - 2) * k)), y = Math.max(0, Math.floor((s.y - s.size * 0.98) * k)), w = Math.min(p.cv.width - x, Math.ceil((s.x2 - s.x + 4) * k)), h = Math.min(p.cv.height - y, Math.ceil(s.size * 1.28 * k)), d = p.cv.getContext("2d").getImageData(x, y, w, h).data, seen = new Map();
      for (let i = 0; i < d.length; i += 4) { const c = (d[i] << 16) | (d[i + 1] << 8) | d[i + 2]; seen.set(c, (seen.get(c) || 0) + 1); }
      const bg = [...seen].sort((a, b) => b[1] - a[1])[0][0], ch = (c) => [c >> 16, (c >> 8) & 255, c & 255], B = ch(bg), far = (c) => { const q = ch(c); return Math.hypot(q[0] - B[0], q[1] - B[1], q[2] - B[2]); };
      let ink = 0, best = -1; for (const [c, n] of seen) { const f = far(c) * Math.log2(1 + n); if (c !== bg && f > best) { best = f; ink = c; } }
      const hex = (c) => "#" + c.toString(16).padStart(6, "0"); return { bg: hex(bg), ink: best < 0 ? "#000000" : hex(ink) };
    } catch { return { bg: "#ffffff", ink: "#000000" }; }
  }

  /* marks over text */
  const band = (s) => [s.y - s.size * 0.86, s.y + s.size * 0.26];
  function marked(t, a, b) {
    const segs = t.rows.flatMap((r) => r.segs.map((s) => ({ ...s, its: r.its.filter((i) => i.x >= s.x - 0.5 && i.x <= s.x2 + 0.5) }))), on = (q) => segs.find((s) => { const [p0, p1] = band(s); return q.y >= p0 - 3 && q.y <= p1 + 3 && q.x >= s.x - 12 && q.x <= s.x2 + 12; });
    let A = on(a), B = on(b); if (!A && !B) return null;
    if (a.y > b.y && A !== B && !(A && B && Math.abs(A.y - B.y) < 2)) { [a, b] = [b, a]; [A, B] = [B, A]; }
    const one = A && B && Math.abs(A.y - B.y) < 2, L0 = Math.min(...[A, B].filter(Boolean).map((s) => s.x)), R0 = Math.max(...[A, B].filter(Boolean).map((s) => s.x2)), res = [];
    const y0 = A ? A.y : a.y, y1 = B ? B.y : b.y;
    for (const s of segs) {
      if (s.y < y0 - 1 || s.y > y1 + 1 || s.x2 < L0 || s.x > R0) continue;
      const f = one ? Math.min(a.x, b.x) : A && Math.abs(s.y - A.y) < 2 ? a.x : -1e9, g = one ? Math.max(a.x, b.x) : B && Math.abs(s.y - B.y) < 2 ? b.x : 1e9;
      const ws = s.its.flatMap(wordsOf).filter((w) => w.x2 > f && w.x < g); if (!ws.length) continue;
      const [t0, t1] = band(s); res.push([Math.min(...ws.map((w) => w.x)), t0, 0, t1 - t0]); const q = res[res.length - 1]; q[2] = Math.max(...ws.map((w) => w.x2)) - q[0];
    }
    return res.length ? res : null;
  }

  /* pointers */
  const turn = (x, y, r) => { const a = (r * Math.PI) / 180; return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]; };
  function snap(o, p) {
    const th = 5 / v.z, xs = [p.w / 2], ys = [p.h / 2], best = { x: null, y: null };
    for (const q of ed.objs) if (q.p === o.p && q.id !== o.id) { xs.push(q.x, q.x + q.w / 2, q.x + q.w); ys.push(q.y, q.y + q.h / 2, q.y + q.h); }
    for (const [k, list, len] of [["x", xs, o.w], ["y", ys, o.h]]) { let d0 = th; for (const c of list) for (const f of [0, 0.5, 1]) { const d = c - (o[k] + len * f); if (Math.abs(d) < d0) { d0 = Math.abs(d); best[k] = { d, c }; } } }
    guide(p, best.x?.c, best.y?.c);
    return { x: o.x + (best.x?.d || 0), y: o.y + (best.y?.d || 0) };
  }
  function guide(p, x, y) { if (!p) return guides.forEach((g) => g.remove()); if (x != null) { p.top.append(guides[0]); guides[0].style.left = x * v.z + "px"; } else guides[0].remove(); if (y != null) { p.top.append(guides[1]); guides[1].style.top = y * v.z + "px"; } else guides[1].remove(); }
  const S = v.stage, SLIP = 8; // a hand that shakes: less than this is a tap, not a drag
  let lastTap = 0, lastId = null;
  /** Two fingers: what the first one had begun is taken back. */
  v.listen("pinch", () => { const g = drag; if (!g) return; drag = null; guide(); clearInterval(g.roll); g.p.tmp.replaceChildren(); if ((g.kind === "move" || g.kind === "size") && ed.objs !== hist[hi]) { ed.objs = hist[hi]; draw(); } }); v.listen("pinched", () => { lastId = null; });
  S.addEventListener("pointerdown", (e) => {
    if (e.button || drag) return; const p = e.target.closest(".pg")?.page; if (!p) { if (e.target === S || e.target.classList.contains("ed-pages")) { stopEdit(); ed.pick(null); } return; }
    if (editing && els.get(editing)?.contains(e.target)) return;
    if (again(made) && ed.tool !== "pen") return e.preventDefault(); // the second tap of a double tap puts nothing down, and lets go of nothing
    const T = tools[ed.tool], a = v.at(e, p), h = e.target.dataset?.h, oid = e.target.closest(".ob")?.oid;
    if (editing && e.pointerType === "touch" && !h && !oid && (!T.how || T.how === "now" || T.how === "click")) return void (drag = { id: e.pointerId, p, a, kind: "off", seg: ed.tool === "edittext" && e.target.seg, cx: e.clientX, cy: e.clientY }); // the first of two fingers does not end the typing, a tap does
    stopEdit(); const base = { id: e.pointerId, p, a };
    if (h) { const o = get(); drag = { ...base, kind: "size", h, o, cx: e.clientX, cy: e.clientY }; }
    else if (ed.tool === "edittext" && e.target.seg) { if (e.pointerType === "touch") return void (drag = { ...base, kind: "seg", seg: e.target.seg, cx: e.clientX, cy: e.clientY }); e.preventDefault(); return swap(p, e.target.seg); }
    else if (oid && (ed.tool === "select" || ed.tool === "edittext" || (T.how === "click" && !T.stay))) {
      const o = get(oid); if (ed.tool !== "select" && ed.tool !== "edittext") ed.setTool("select"); ed.pick(oid);
      if (lastId === oid && e.timeStamp - lastTap < 380 && o.t === "text") { e.preventDefault(); lastId = null; return edit(oid); }
      lastTap = e.timeStamp; lastId = oid; els.get(oid).focus({ preventScroll: true }); const b = v.at(e, p); drag = { ...base, a: b, kind: "move", o, off: { x: b.x - o.x, y: b.y - o.y }, cy: e.clientY }; // read again: the settings that came up may have moved the page
    } else if (!T.how || T.how === "now") {
      if (ed.tool === "select") { drag = { ...base, kind: e.pointerType === "mouse" ? "pan" : "tap", sx: S.scrollLeft, sy: S.scrollTop, cx: e.clientX, cy: e.clientY, on: !e.target.closest(".hit,.ln") }; if (drag.kind === "tap") return; e.preventDefault(); S.focus({ preventScroll: true }); return S.setPointerCapture(e.pointerId); }
      ed.pick(null); bare(p); return;
    } else if (T.how === "click") { drag = { ...base, kind: "click", cx: e.clientX, cy: e.clientY }; if (e.pointerType === "touch") return; }
    else { drag = { ...base, kind: T.how, on: !e.target.closest(".hit"), cx: e.clientX, cy: e.clientY, pts: [{ ...a, p: e.pointerType === "pen" ? e.pressure : 0, t: e.timeStamp }] }; if (T.how === "mark") v.text(p).then((t) => drag && (drag.t = t)); }
    e.preventDefault(); if (drag.kind !== "size" && drag.kind !== "move") S.focus({ preventScroll: true }); S.setPointerCapture(e.pointerId);
  });
  /** Edit text on a page without a line to change: says why. */
  function bare(p) { if (ed.tool === "edittext") v.text(p).then((t) => { if (t.rows.length) return; const side = t.items.some((i) => i.ang && i.s.trim()); toast(side ? "The words on this page do not run straight across, so they can not be changed here. Turn the page first, or use Whiteout and Add text." : t.items.some((i) => i.s.trim()) ? "No line on this page can be changed here. Use Whiteout and Add text instead." : "This page has no text that can be changed: it is a picture or empty. Use Whiteout and Add text instead."); }); }
  const box2 = (a, b, sq) => { let w = b.x - a.x, h = b.y - a.y; if (sq) { const m = Math.max(Math.abs(w), Math.abs(h)); w = Math.sign(w || 1) * m; h = Math.sign(h || 1) * m; } return { x: Math.min(a.x, a.x + w), y: Math.min(a.y, a.y + h), w: Math.abs(w), h: Math.abs(h) }; };
  const inside = (q, p) => ({ x: clamp(q.x, 0, p.w), y: clamp(q.y, 0, p.h) });
  /** Near the upper or lower edge the pages go on under the thing that is dragged. */
  function roll(g, e) {
    const r = S.getBoundingClientRect(), hi0 = Math.max(r.top, 0), lo0 = Math.min(r.bottom, innerHeight), edge = Math.min(36, (lo0 - hi0) / 6); g.last = e; g.dir = e.clientY < hi0 + edge && e.clientY < g.cy ? -1 : e.clientY > lo0 - edge && e.clientY > g.cy ? 1 : 0;
    if (g.dir) g.roll ||= setInterval(() => { if (drag !== g || !g.dir) { clearInterval(g.roll); g.roll = 0; return; } const at = S.scrollTop; S.scrollTop += g.dir * 9; if (S.scrollTop !== at) moving(g.last); }, 16);
  }
  const moving = (e) => {
    if (!drag || e.pointerId !== drag.id) return; const g = drag, p = g.p;
    if (g.kind === "pan") { S.scrollLeft = g.sx - (e.clientX - g.cx); S.scrollTop = g.sy - (e.clientY - g.cy); return; }
    if (g.kind === "click" || g.kind === "tap" || g.kind === "seg" || g.kind === "off") return;
    if (g.kind === "move") {
      const q = v.over(e) || v.pages[get().p], b = v.at(e, q); if (!g.moved && Math.hypot(b.x - g.a.x, b.y - g.a.y) * v.z < SLIP && q === p) return; g.moved = true; roll(g, e);
      let n = { ...get(), p: q.i, x: b.x - g.off.x, y: b.y - g.off.y }; if (q.i !== g.o.p && g.o.cov) n.p = g.o.p, Object.assign(n, { x: v.at(e, p).x - g.off.x, y: v.at(e, p).y - g.off.y });
      Object.assign(n, spot(n)); if (!e.altKey) Object.assign(n, snap(n, v.pages[n.p])); ed.put(n.id, { p: n.p, x: n.x, y: n.y }); return;
    }
    const b = v.at(e, p);
    if (g.kind === "size") { if (!g.moved && Math.hypot(e.clientX - g.cx, e.clientY - g.cy) < SLIP) return; g.moved = true; return resize(g, b, e); }
    const i = inside(b, p), T = tools[ed.tool], d = def[ed.tool] || {};
    if (g.kind === "pen") { for (const c of e.getCoalescedEvents?.() || [e]) { const q = inside(v.at(c, p), p); g.pts.push({ ...q, p: 0, t: c.timeStamp }); } ghost(p, [{ d: strokePath(g.pts), stroke: d.stroke, sw: d.sw, op: d.op }]); }
    else if (g.kind === "line") { let q = b; if (e.shiftKey) { const an = Math.round(Math.atan2(b.y - g.a.y, b.x - g.a.x) / (Math.PI / 4)) * (Math.PI / 4), l = Math.hypot(b.x - g.a.x, b.y - g.a.y); q = { x: g.a.x + Math.cos(an) * l, y: g.a.y + Math.sin(an) * l }; } g.b = q; ghost(p, parts({ t: "line", arrow: ed.tool === "arrow", pts: [[g.a.x, g.a.y], [q.x, q.y]], ...d })); }
    else if (g.kind === "drag") { g.r = box2(g.a, i, e.shiftKey); p.tmp.replaceChildren(el("div.rub", { style: { left: g.r.x + "px", top: g.r.y + "px", width: g.r.w + "px", height: g.r.h + "px" } })); }
    else if (g.kind === "mark") { const m = g.t && marked(g.t, g.a, i); g.rects = m; g.r = box2(g.a, i); ghost(p, [{ d: (m || [[g.r.x, g.r.y, g.r.w, g.r.h]]).map((q) => quad(...q)).join(""), fill: d.stroke, op: 0.45 }]); }
  }; S.addEventListener("pointermove", moving);
  const ghost = (p, ps) => { const s = svg("svg", { width: p.w, height: p.h }); for (const q of ps) s.append(svg("path", { d: q.d, fill: q.fill || "none", stroke: q.stroke || "none", "stroke-width": q.sw, "stroke-linecap": "round", "stroke-linejoin": "round", opacity: q.op ?? 1 })); p.tmp.replaceChildren(s); };
  function resize(g, b, e) {
    const o = g.o, h = g.h, cx = o.x + o.w / 2, cy = o.y + o.h / 2;
    if (h === "rot") { let r = Math.round((Math.atan2(b.y - cy, b.x - cx) * 180) / Math.PI + 90); const near = Math.round(r / 45) * 45; if (e.shiftKey) r = Math.round(r / 15) * 15; else if (Math.abs(r - near) < 4) r = near; return ed.put(o.id, { r: ((r % 360) + 360) % 360 }); }
    if (h[0] === "p") { const i = +h[1], q = o.pts.map((c) => ({ x: o.x + c[0], y: o.y + c[1] })); q[i] = b; if (e.shiftKey) { const f = q[1 - i]; if (Math.abs(b.x - f.x) > Math.abs(b.y - f.y)) q[i] = { x: b.x, y: f.y }; else q[i] = { x: f.x, y: b.y }; } return ed.put(o.id, lineBox(q[0], q[1])); }
    const [hx, hy] = HN[h], [ax, ay] = turn((-hx * o.w) / 2, (-hy * o.h) / 2, o.r || 0), A = { x: cx + ax, y: cy + ay }; let [dx, dy] = turn(b.x - A.x, b.y - A.y, -(o.r || 0));
    if (!g.grab) { const q = turn(g.a.x - A.x, g.a.y - A.y, -(o.r || 0)); g.grab = [hx ? q[0] - hx * o.w : 0, hy ? q[1] - hy * o.h : 0]; } dx -= g.grab[0]; dy -= g.grab[1]; // where the finger sits on the handle
    const min = types[o.t]?.min || (o.t === "text" ? 6 : 3); let w = hx ? Math.max(min, dx * hx) : o.w, H = hy ? Math.max(min, dy * hy) : o.h; const lock = ["text", "img", "ink", "sym"].includes(o.t) !== e.shiftKey;
    const patch = {};
    if (hx && hy && (lock || o.t === "text")) { let k = Math.max(w / (o.w || 1), H / (o.h || 1)); if (o.t === "text") { k = clamp(k, 3 / o.size, 400 / o.size); patch.size = r2(o.size * k); } w = o.w * k; H = o.h * k; }
    if (o.t === "text" && !hy) patch.fix = true;
    const [mx, my] = turn((hx * w) / 2, (hy * H) / 2, o.r || 0);
    ed.put(o.id, { ...patch, w, h: H, x: A.x + mx - w / 2, y: A.y + my - H / 2 });
    if (o.t === "text") { const n = get(); if (hx < 0 || hy < 0) ed.put(o.id, { x: hx < 0 && !o.r ? o.x + o.w - n.w : n.x, y: hy < 0 && !o.r ? o.y + o.h - n.h : n.y }); }
  }
  const lineBox = (a, b) => { const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y); return { x, y, w: Math.abs(a.x - b.x), h: Math.abs(a.y - b.y), pts: [[a.x - x, a.y - y], [b.x - x, b.y - y]] }; };
  const up = (e) => {
    if (!drag || e.pointerId !== drag.id) return; const g = drag, p = g.p, T = tools[ed.tool]; drag = null; guide(); clearInterval(g.roll); p.tmp.replaceChildren();
    if (e.type === "pointercancel") { if (g.kind === "move" || g.kind === "size") ed.commit(); return; }
    const far = Math.hypot(e.clientX - g.cx, e.clientY - g.cy);
    if (g.kind === "off") { if (far >= 12) return; stopEdit(); if (g.seg) { swap(p, g.seg, g.a); return quiet(); } if (T.how === "click") { place(p, g.a); return editing ? quiet() : by.see(); } if (!T.how) bare(p); return ed.pick(null); }
    if (g.kind === "seg") { if (far >= 12) return; swap(p, g.seg, g.a); return quiet(); }
    if (g.kind === "pan" || g.kind === "tap") { if (far < 12) ed.pick(g.on ? beside(p, g.a) : null); return by.see(); }
    if (g.kind === "move" || g.kind === "size") { const slip = ed.objs !== hist[hi], on = slip && g.kind === "move" && !e.altKey && settle(); ed.commit(); panel(); if (slip) return by.hint(on ? "On the line." : g.kind === "move" ? "Moved." : g.h === "rot" ? "Turned." : "Size changed.", 6000, true); return by.see(); }
    if (g.kind === "click") {
      if (far < 16) place(p, g.a);
      if (editing && e.pointerType === "touch") return quiet(); return by.see();
    }
    const d = { ...(def[ed.tool] || {}) };
    if (g.kind === "pen") { const s = spanOf(g.pts); ed.add({ t: "ink", nm: "Pen", p: p.i, x: s.x, y: s.y, w: Math.max(s.w, 1), h: Math.max(s.h, 1), bw: Math.max(s.w, 1), bh: Math.max(s.h, 1), d: shiftPath(strokePath(g.pts), s.x, s.y), ...d }, { pick: false }); }
    else if (g.kind === "line") { const b = g.b && far >= SLIP ? g.b : { x: Math.min(p.w, g.a.x + 90), y: g.a.y }; ed.add({ t: "line", nm: T.name, arrow: ed.tool === "arrow", p: p.i, ...lineBox(g.a, b), ...d }); }
    else if (g.kind === "drag") { let r = g.r && g.r.w > 4 && g.r.h > 4 && (T.noclick || far >= SLIP) ? g.r : null; if (!r && T.noclick && !g.mid) return g.on && by.hint("Drag over what should go.", 6000, { label: "Put a box here", run: () => { drag = { ...g, mid: true }; up({ type: "pointerup", pointerId: g.id, clientX: g.cx, clientY: g.cy }); by.see(); } }); const c = T.click || [120, 60]; r ||= { x: clamp(g.a.x - (T.click ? 0 : c[0] / 2), 0, Math.max(0, p.w - c[0])), y: clamp(g.a.y - c[1] / 2, 0, Math.max(0, p.h - c[1])), w: c[0], h: c[1] }; const o = ed.add(T.make ? T.make({ p: p.i, ...r, ...d }, ed) : { t: ed.tool === "whiteout" ? "rect" : ed.tool, nm: T.name, p: p.i, ...r, ...d }, { pick: !T.stay || T.keep }); if (o.t === "link") return ed.setTool("select"), askLink(o.id); }
    else if (g.kind === "mark") { if (far < SLIP) return void word(p, g.a, d); const rs = g.rects || (g.r && g.r.w > 4 ? [[g.r.x, ed.tool === "hl" ? g.r.y : g.a.y - 12, g.r.w, ed.tool === "hl" ? Math.max(g.r.h, 8) : 13]] : null); if (rs) mark(p, rs, d); }
    if (!T.stay) ed.setTool("select", true); by.see();
  };
  /** The mouse event that follows a tap lands beside the new text and would end the typing. */
  function quiet() { const keep = (x) => x.preventDefault(); S.addEventListener("mousedown", keep, { once: true, capture: true }); setTimeout(() => S.removeEventListener("mousedown", keep, true), 500); }
  /** A signature let go just above, on or below a line stands on it. */
  function settle() {
    const o = get(); if (!o || !/^(Signature|Initials)$/.test(o.nm) || o.r) return false; const p = v.pages[o.p], foot = o.y + o.h, l = lineNear(p, o.x, foot, o.w); const near = clamp(14 / v.z, 7, 22); if (l == null || l - foot > near || foot - l > Math.max(near, o.h * 0.6)) return false; ed.put(o.id, { y: l - 0.5 - o.h }); return true;
  }
  function mark(p, rs, d, more) { const x = Math.min(...rs.map((q) => q[0])), y = Math.min(...rs.map((q) => q[1])), w = Math.max(...rs.map((q) => q[0] + q[2])) - x, h = Math.max(...rs.map((q) => q[1] + q[3])) - y; ed.add({ t: "mark", k: ed.tool, nm: tools[ed.tool].name, p: p.i, x, y, w, h, bw: w, bh: h, rects: rs.map((q) => [q[0] - x, q[1] - y, q[2], q[3]]), ...more, ...d }, { pick: false }); }
  /** A tap with a text marker: the word there, or on a page without text a short piece. */
  async function word(p, a, d) {
    const id = ed.tool, t = await v.text(p); if (ed.tool !== id) return; const m = marked(t, a, a);
    if (m) mark(p, m, d, { rtl: fromRight(t.rows.flatMap((r) => r.segs).filter((s) => { const [y0, y1] = band(s); return a.y >= y0 - 3 && a.y <= y1 + 3 && a.x >= s.x - 12 && a.x <= s.x2 + 12; }).map((s) => s.text).join(" ")) });
    else if (!t.rows.length) mark(p, [[clamp(a.x - 40, 0, Math.max(0, p.w - 80)), id === "hl" ? a.y - 8 : a.y - 12, 80, id === "hl" ? 16 : 13]], d); else return; by.see();
  }
  /** The thing nearest to a tap that just missed it: within 24 pixels, and only small things are easy to miss. */
  function beside(p, a) {
    let best = null, d0 = 24 / v.z; for (const o of ed.objs) { if (o.p !== p.i || Math.min(o.w, o.h) * v.z > 60) continue; const c = turn(a.x - o.x - o.w / 2, a.y - o.y - o.h / 2, -(o.r || 0)), d = Math.hypot(Math.max(0, Math.abs(c[0]) - o.w / 2), Math.max(0, Math.abs(c[1]) - o.h / 2)); if (d <= d0) { d0 = d; best = o.id; } }
    return best;
  }
  /** "Put one in the middle": the same as a tap in the middle of what is on screen. */
  function middle() {
    if (again(made)) return; const T = tools[ed.tool], { p, x, y } = centre(), a = { x, y }; while (ed.objs.some((o) => o.p === p.i && Math.hypot(o.x + o.w / 2 - a.x, o.y + o.h / 2 - a.y) < 6)) { a.x += 12; a.y += 12; }
    if (T.how === "click") place(p, a, true); else { drag = { id: -1, p, a, kind: T.how, cx: 0, cy: 0, pts: [], mid: true }; up({ type: "pointerup", pointerId: -1, clientX: 0, clientY: 0 }); } by.see();
  }
  S.addEventListener("pointerup", up); S.addEventListener("pointercancel", up);
  function place(p, a, mid) {
    const id = ed.tool, T = tools[id], d = { ...(def[id] || {}) };
    if (T.place) return void T.place(p, a, mid);
    if (T.make) ed.add(T.make({ p: p.i, ...a, ...d }, ed));
    else if (id === "text") { const o = ed.add({ t: "text", p: p.i, x: a.x, y: a.y - d.size * 0.6, w: 4, h: 10, text: "", fresh: true, ...d }); ed.setTool("select", true); return edit(o.id); }
    else if (id === "date") ed.add({ t: "text", nm: "Date", p: p.i, x: a.x, y: a.y - d.size * 0.6, w: 4, h: 10, align: "left", text: today(d.fmt), ...d });
    else if (id === "stamp") { const h = 34, w = Math.min(p.w * 0.6, (wide(d.text, { fam: "sans", bold: true, size: h * 0.6 }) || 40) + h * 0.7); ed.add({ t: "stamp", p: p.i, x: a.x - w / 2, y: a.y - h / 2, w, h, ...d }); }
    else if (id === "note") { const o = ed.add({ t: "note", p: p.i, x: a.x - 10, y: a.y - 10, w: 20, h: 20, ...d }); ed.setTool("select", true); return askNote(o.id); }
    else { const { big, ...r } = d; ed.add({ t: "sym", k: id, nm: T.name, p: p.i, x: a.x - big / 2, y: a.y - big / 2, w: big, h: big, op: 1, ...r }, { pick: false }); }
    if (!T.stay) ed.setTool("select", true);
  }
  S.addEventListener("dblclick", (e) => { const id = e.target.closest(".ob")?.oid, o = id && get(id); if (o?.t === "note") askNote(id); else if (o?.t === "link") askLink(id); });
  async function askNote(id) {
    const o = get(id), t = el("textarea", { rows: "5", "aria-label": "Note" }), by = el("input", { type: "text", maxlength: "80", autocomplete: "off", dir: "auto" }); t.value = o.text; by.value = o.text ? o.by || "" : byName(); setTimeout(() => t.focus());
    const s = await dialog("Note", el("div.nt-w", {}, t, field("Your name (goes into the file)", by, "Leave it empty if you like. It is remembered until you close this tab.")), calm([{ label: "Save", value: () => t.value.trim() }, { label: "Cancel", ghost: true, value: () => null }]));
    if (s == null ? !o.text : !s) return o.text ? ed.del(id) : ed.never(id); if (s != null) { const n = by.value.trim(); byName(n); ed.put(id, { text: s, by: n || null }); ed.commit(); panel(); }
  }
  async function askLink(id) {
    const o = get(id), u = el("input", { type: "text", inputmode: "url", placeholder: "https://", value: o.url || "", autocomplete: "off" }), g = el("input", { type: "number", min: "1", max: String(v.n), value: o.page ? String(o.page) : "" }), bad = el("p.bad", { hidden: true, role: "alert" });
    const r = await dialog("Where should this link go?", el("div", {}, field("Web address, email or phone", u), v.n > 1 && field("Or a page in this file", g), bad), calm([{ label: "Save", value: () => {
      const s = u.value.trim(), n = +g.value; if (g.value && !s) { if (n >= 1 && n <= v.n) return { url: "", page: n }; bad.textContent = `This file has ${plural(v.n, "page")}.`; bad.hidden = false; return false; }
      const x = /^(https?:\/\/|mailto:|tel:)\S+$/i.test(s) ? s : /^\S+@\S+\.\S+$/.test(s) ? "mailto:" + s : /^\+?[\d ()-]{7,}$/.test(s) ? "tel:" + s.replace(/[^\d+]/g, "") : /^[\w-]+(\.[\w-]+)+(\/\S*)?$/.test(s) ? "https://" + s : ""; if (x) return { url: x, page: null }; bad.textContent = "Type a web address such as example.com."; bad.hidden = false; return false; } }, { label: "Cancel", ghost: true, value: () => null }]));
    if (!r) { if (!o.url && !o.page) ed.never(id); return; } ed.put(id, r); ed.commit(); panel();
  }

  /* pictures and signatures */
  async function addPic(blob, nm = "Picture", max = 260) {
    const im = await loadImage(blob); let bytes = new Uint8Array(await blob.arrayBuffer()); const w = im.naturalWidth || 300, h = im.naturalHeight || 150;
    // JPEG orientation and other formats: redraw so the PDF gets exactly what is on screen.
    if (bytes[0] !== 0x89 || w * h > 12e6) { const k = Math.min(1, Math.sqrt(8e6 / (w * h))), c = canvasOf(im, w * k, h * k); bytes = await toBytes(c, bytes[0] === 0xff ? "image/jpeg" : "image/png", 0.92); }
    const key = uid(); ed.assets[key] = { bytes, url: URL.createObjectURL(new Blob([bytes])), w, h };
    const p = v.pages[v.cur], k = Math.min(1, max / w, (p.w * 0.8) / w, (p.h * 0.6) / h); return put1({ t: "img", nm, key, op: 1, w: w * k, h: h * k });
  }
  /** Drop a new object in the middle of what is on screen. */
  function put1(o) {
    const { p, x, y } = centre();
    ed.setTool("select"); const at = ed.aim?.(o), n = ed.add({ p: p.i, x: clamp(x - o.w / 2, 0, Math.max(0, p.w - o.w)), y: clamp(y - o.h / 2, 0, Math.max(0, p.h - o.h)), ...o, ...at }); els.get(n.id)?.focus({ preventScroll: true }); by.see(); return !!at;
  }
  function centre() {
    const p = v.pages[v.cur], r = p.el.getBoundingClientRect(), s = S.getBoundingClientRect(), y0 = Math.max(0, (s.top - r.top) / v.z), y1 = Math.min(p.h, (s.bottom - r.top) / v.z), x0 = Math.max(0, (s.left - r.left) / v.z), x1 = Math.min(p.w, (s.right - r.left) / v.z);
    return { p, x: (x0 + x1) / 2, y: (y0 + y1) / 2 };
  }
  const file = el("input.vh", { type: "file", accept: "image/*", "aria-label": "Choose a picture", tabindex: "-1", onchange: async () => { const f = file.files[0]; file.value = ""; if (f) try { await addPic(f); } catch (e) { toast(e.message); } } });
  async function now(id, again) {
    if (id === "image") return file.click();
    const s = (again && ed.last?.[id]) || await signDialog(id, ed.last?.[id], () => ed.last && delete ed.last[id]); if (!s) return; (ed.last ||= {})[id] = s;
    const nm = id === "sign" ? "Signature" : "Initials", p = v.pages[v.cur], W = Math.min(p.w * 0.35, id === "sign" ? 170 : 60), H = id === "sign" ? 70 : 40;
    let there; if (s.d) { const k = Math.min(W / s.w, H / s.h); there = put1({ t: "ink", solid: true, nm, d: s.d, bw: s.w, bh: s.h, w: s.w * k, h: s.h * k, stroke: s.color, op: 1 }); }
    else { const b = await (await fetch(s.png)).blob(), im = await loadImage(b); there = await addPic(b, nm, Math.min(W, (H * im.naturalWidth) / im.naturalHeight)); }
    if (!there && small()) by.aim(); // on a phone the next thing is always where it goes
  }
  Object.assign(ed, { steps: by, fit, foot: (o) => BASE[o.fam || "sans"] * o.size, look: (o) => VIEW[o.t](o, ed), middle, put1, place: (p, a) => place(p, a), now });
  v.box.addEventListener("dragover", (e) => e.preventDefault());
  v.box.addEventListener("drop", async (e) => { const f = [...e.dataTransfer.files].find((x) => x.type.startsWith("image/")); if (f && tools.image && !cfg.noPics) { e.preventDefault(); e.stopPropagation(); v.box.closest(".drop")?.classList.remove("over"); try { await addPic(f); } catch (x) { toast(x.message); } } });

  /* toolbar */
  const top = el("div.ed-bar", { role: "toolbar", "aria-label": "Tools" }), ph = el("p.ph"), pr = el("div.pr"), prop = el("div.ed-prop", {}, (by.head.append(ph), by.head), pr, by.voice), tb = {}, all = cfg.tools.concat(cfg.more || []);
  const mk = (id) => (tb[id] = el("button.tb", { type: "button", "aria-pressed": "false", "data-t": id, title: tools[id].name, onclick: () => (tools[id].open ? tools[id].open() : tools[id].how === "now" ? now(id) : ed.setTool(id)) }, icon(tools[id].icon || id), el("span", {}, tools[id].name)));
  const extra = el("div.ed-more", { hidden: true }, (cfg.more || []).map(mk));
  const moreB = cfg.more?.length && el("button.tb.mo", { type: "button", "aria-expanded": "false", onclick: () => { extra.hidden = !extra.hidden; moreB.setAttribute("aria-expanded", String(!extra.hidden)); moreB.lastChild.textContent = extra.hidden ? "More" : "Less"; } }, icon("more"), el("span", {}, "More"));
  const ub = el("button.tb", { type: "button", title: "Undo (Ctrl+Z)", onclick: () => ed.undo() }, icon("undo"), el("span", {}, "Undo")), rb = el("button.tb", { type: "button", title: "Redo (Ctrl+Y)", onclick: () => ed.redo() }, icon("redo"), el("span", {}, "Redo"));
  ub.setAttribute("aria-label", "Undo"); rb.setAttribute("aria-label", "Redo");
  top.append(el("div.ed-ts", { onfocusin: (e) => e.target.matches(":focus-visible") && e.target.scrollIntoView({ block: "nearest", inline: "nearest" }) }, cfg.tools.map(mk), moreB || ""), typed.row, el("i.sp"), el("div.ed-ur", {}, ub, rb));
  const bar = () => { ub.disabled = hi === 0; rb.disabled = hi === hist.length - 1; for (const id of all) tb[id]?.setAttribute("aria-pressed", String(ed.tool === id)); S.dataset.tool = tools[ed.tool].how || ed.tool; };
  ed.setTool = (id, keep) => { stopEdit(); const was = ed.tool; ed.tool = id; loose = null; if (!keep) ed.sel = null; if (cfg.more?.includes(id) && extra.hidden && !extra.classList.contains("sm-pop")) moreB.click(); bar(); frame(); panel(); if (was !== id) refreshLines(); };

  /* the settings of the picked object, or of the tool in hand */
  function panel() {
    const o = get(), id = ed.tool, d = o || def[id];
    const set = (k, val, done = true) => { if (o) { ed.put(o.id, typeof k === "object" ? k : { [k]: val }); if (done) ed.commit(); } const key = o ? toolOf(o) : id; if (def[key] && typeof k === "string" && k in def[key]) def[key][k] = val; };
    const lab = (t, n) => el("label.pf", {}, el("span", {}, t), n);
    const C = {
      colour: (k, t) => lab(t, el("input", { type: "color", value: d[k] || "#000000", oninput: (e) => set(k, e.target.value, false), onchange: () => o && ed.commit() })),
      fill: () => [lab("Fill", el("input", { type: "checkbox", checked: !!d.fill, onchange: (e) => { set("fill", e.target.checked ? "#fff3b0" : ""); panel(); } })), d.fill && C.colour("fill", "Fill colour")],
      num: (k, t, min, max, step = 1) => lab(t, el("input.n", { type: "number", min: String(min), max: String(max), step: String(step), value: String(Math.round(d[k] * 10) / 10), onchange: (e) => { const n = clamp(+e.target.value || min, min, max); e.target.value = n; set(k, n); } })),
      op: () => lab("Opacity", el("input", { type: "range", min: "10", max: "100", value: String(Math.round((d.op ?? 1) * 100)), oninput: (e) => set("op", e.target.value / 100, false), onchange: () => o && ed.commit() })),
      pickOne: (k, t, list, f) => lab(t, el("select", { onchange: (e) => (f || ((x) => set(k, x)))(e.target.value) }, list.map(([a, b]) => el("option", { value: a, selected: String(d[k]) === a }, b)))),
      flip: (k, t, name) => el("button.ib", { type: "button", "aria-label": name, title: name, "aria-pressed": String(!!d[k]), onclick: () => { set(k, !d[k]); panel(); refocus(k); }, "data-k": k }, t),
      font: () => [C.pickOne("fam", "Font", [["sans", "Sans"], ["serif", "Serif"], ["mono", "Typewriter"]]), C.num("size", "Size", 3, 400, 0.5), el("div.pg3", {}, C.flip("bold", el("b", {}, "B"), "Bold"), C.flip("italic", el("em", {}, "I"), "Italic"), ["left", "center", "right"].map((a) => el("button.ib", { type: "button", "data-k": a, "aria-label": "Align " + a, title: "Align " + a, "aria-pressed": String((d.align || "left") === a), onclick: () => { set("align", a); panel(); refocus(a); } }, el("i.al.al-" + a)))), C.colour("color", "Colour")],
      set,
    };
    const refocus = (k) => prop.querySelector(`[data-k="${k}"]`)?.focus();
    const k = o ? o.t : { date: "text", whiteout: "white", arrow: "line", pen: "ink", tick: "sym", cross: "sym", dot: "sym", hl: "mark", ul: "mark", st: "mark" }[id] || id, res = [];
    if (o || (d && id !== "edittext")) {
      if (types[k]?.props || tools[id]?.props) res.push(...(types[k]?.props || tools[id].props)(d, C, o, ed));
      else if (k === "text") { res.push(...C.font()); if (d.fmt) res.push(C.pickOne("fmt", "Date", ["mon", "dmy", "dash", "long", "iso", "mdy"].map((f) => [f, today(f)]), (f) => { def.date.fmt = f; if (o) { ed.put(o.id, { fmt: f, text: today(f) }); ed.commit(); } })); if (o) res.push(C.op()); }
      else if (k === "rect" && (id === "whiteout" || o?.nm === "Whiteout")) res.push(C.colour("fill", "Cover colour")); else if (k === "white") res.push(C.colour("fill", "Cover colour"));
      else if (k === "rect" || k === "ellipse") res.push(C.colour("stroke", "Line"), C.num("sw", "Width", 0.5, 40, 0.5), ...C.fill(), C.op());
      else if (k === "line" || (k === "ink" && !d.solid)) res.push(C.colour("stroke", "Colour"), C.num("sw", "Width", 0.5, 40, 0.5), C.op());
      else if (k === "ink" || k === "mark" || k === "sym") { res.push(C.colour("stroke", "Colour")); if (!o && d.big) res.push(C.num("big", "Size", 4, 100)); if (k !== "sym") res.push(C.op()); }
      else if (k === "img") res.push(C.op());
      else if (k === "stamp") { const cus = el("input", { type: "text", value: d.text, maxlength: "40", "aria-label": "Stamp words", oninput: (e) => set("text", e.target.value.trim() || "STAMP", false), onchange: () => o && ed.commit() }); res.push(lab("Stamp", el("select", { onchange: (e) => { if (e.target.value) { cus.value = e.target.value; set("text", e.target.value); } else { cus.focus(); cus.select(); } } }, STAMPS.map((s) => el("option", { value: s, selected: s === d.text }, s[0] + s.slice(1).toLowerCase())), el("option", { value: "", selected: !STAMPS.includes(d.text) }, "My own words"))), lab("Words", cus), C.colour("stroke", "Colour"), C.op()); }
      else if (k === "link" && o) res.push(el("button.btn.ghost.small", { type: "button", onclick: () => askLink(o.id) }, "Change address"), el("span.small", {}, o.url || (o.page ? "Page " + o.page : "")));
      else if (k === "note") { if (o) res.push(el("button.btn.ghost.small", { type: "button", onclick: () => askNote(o.id) }, "Edit note")); res.push(C.colour("stroke", "Colour")); }
    }
    if (!o && /^(click|drag|line)$/.test(tools[id].how) && id !== "flag") res.push(el("button.btn.ghost.small", { type: "button", onclick: middle }, "Put one in the middle"));
    if (o) {
      const b = (l, t, f) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: f }, t);
      res.push(el("i.sp"), o.t === "text" && el("button.btn.ghost.small", { type: "button", onclick: () => edit(o.id) }, "Type"), !o.cov && b("Duplicate", "⧉", ed.dup), v.n > 1 && !o.cov && el("button.btn.ghost.small.ndg-cp", { type: "button", onclick: ed.spread }, "Copy to pages"), !cfg.flat && b("Bring forward", icon("front"), () => order(1)), !cfg.flat && b("Send back", icon("behind"), () => order(-1)), el("button.ib.ed-x", { type: "button", "aria-label": "Delete", title: "Delete", onclick: () => ed.del() }, "✕"));
    }
    const sub = o ? o.id : id; if (sub !== panel.sub) { panel.sub = sub; panel.at = touched(); }
    const first = !o && id === "select" && !ed.objs.length && cfg.first, bars = ed.box?.firstChild, h0 = bars?.offsetHeight || 0; if (cfg.lead) tb[cfg.lead]?.classList.toggle("tb-go", !!first);
    ph.replaceChildren(...(first ? [said(first)] : [el("b", {}, o ? nameOf(o) : tools[id].name), " ", o ? "" : said(tools[id].hint || "")])); pr.replaceChildren(...res.flat(2).filter(Boolean)); by.show(); ed.onpanel?.();
    const h1 = bars?.offsetHeight || 0; if (h0 && h1 !== h0 && !editing && S.style.getPropertyValue("--edz")) S.scrollTop += h1 - h0; // the settings take room from the pages: what is seen stays where it is. Before the first zoom the pages have no size yet
    if (!o && by.mode === "low" && panel.tip !== id && id !== "select" && tools[id].hint) (by.hint(said(tools[id].hint), 5000), panel.said = true); else if (o && panel.said) { panel.said = false; by.hush(); } panel.tip = id;
  }
  const toolOf = (o) => (o.nm === "Date" ? "date" : o.t === "line" ? (o.arrow ? "arrow" : "line") : o.t === "sym" || o.t === "mark" ? o.k : o.t === "ink" ? (o.solid ? "" : "pen") : o.nm === "Whiteout" ? "whiteout" : o.nm === "Replaced text" ? "" : o.t);

  /* keyboard */
  function key(e) {
    if (!v.box.isConnected || /INPUT|TEXTAREA|SELECT/.test(e.target.tagName) || document.querySelector("dialog[open]")) return;
    const m = e.ctrlKey || e.metaKey, k = e.key.toLowerCase(), o = get();
    if (e.target.isContentEditable) { if (k === "escape") { e.preventDefault(); stopEdit(); S.focus({ preventScroll: true }); } return; }
    const inEd = e.target === document.body || ed.box.contains(e.target); if (!inEd) return;
    const go = (f) => { e.preventDefault(); f(); };
    if (m && k === "z") return go(e.shiftKey ? ed.redo : ed.undo); if (m && k === "y") return go(ed.redo);
    if (m && k === "c" && o) { clip = o; return; } if (m && k === "x" && o) { clip = o; return go(() => ed.del()); } if (m && k === "d" && o) return go(ed.dup);
    if (k === "escape" && by.aiming) return go(by.cancel); if (k === "escape") return o ? go(() => ed.pick(null)) : ed.tool !== "select" && go(() => ed.setTool("select"));
    const h = held(); if (!h || m || e.target.closest(".ed-bar,.ed-prop,.ed-nav,.ed-th")) return;
    if (k === "delete" || k === "backspace") return go(() => { ed.del(); S.focus({ preventScroll: true }); });
    if (k === "enter" && h.t === "text") return go(() => edit(h.id)); if (k === "enter" && h.t === "note") return go(() => askNote(h.id)); if (k === "enter" && h.t === "link") return go(() => askLink(h.id));
    const s = e.shiftKey ? 10 : 1, d = { arrowleft: [-s, 0], arrowright: [s, 0], arrowup: [0, -s], arrowdown: [0, s] }[k];
    if (d) go(() => { ed.put(h.id, spot(h, ...d)); clearTimeout(key.t); key.t = setTimeout(ed.commit, 350); });
  }
  function paste(e) {
    if (!v.box.isConnected || /INPUT|TEXTAREA/.test(e.target.tagName) || e.target.isContentEditable || document.querySelector("dialog[open]")) return;
    const f = [...e.clipboardData.files].find((x) => x.type.startsWith("image/"));
    if (f && !cfg.noPics) { e.preventDefault(); return addPic(f).catch((x) => toast(x.message)); }
    if (clip) { e.preventDefault(); ed.add(ed.copyOf(clip, v.cur, clip.p === v.cur ? 10 : 0)); clip = get(); }
  }
  document.addEventListener("keydown", key); document.addEventListener("paste", paste);
  v.listen("end", () => { document.removeEventListener("keydown", key); document.removeEventListener("paste", paste); for (const a of Object.values(ed.assets)) URL.revokeObjectURL(a.url); });
  ed.box = el("div.ed.ed-full", {}, el("div.ed-tools", {}, top, extra, prop, file), v.box);
  prop.addEventListener("click", (e) => { if (e.detail && again(panel.at)) { e.preventDefault(); e.stopPropagation(); } else by.guard(e); }, true);
  for (const n of [top, extra]) n.addEventListener("click", by.guard, true);
  v.listen("end", typed.end); bar(); draw(); panel(); by.start();
  return ed;
}

/* ---------- Signature dialog ---------- */
const KEEP = "pdfbachat.signature";
const keep = { get: (k) => { try { const v = JSON.parse(localStorage.getItem(KEEP) || "{}")[k]; return v && (v.png == null || /^data:image\//.test(v.png)) ? v : null; } catch { return null; } }, set: (k, v) => { try { const a = JSON.parse(localStorage.getItem(KEEP) || "{}"); if (v) a[k] = v; else delete a[k]; if (Object.keys(a).length) localStorage.setItem(KEEP, JSON.stringify(a)); else localStorage.removeItem(KEEP); return true; } catch { return false; } } };
const SCRIPTS = ["'Segoe Script'", "'Snell Roundhand'", "'Brush Script MT'", "'Dancing Script'", "'Bradley Hand'", "'Lucida Handwriting'", "'Ink Free'", "'Apple Chancery'", "'Comic Sans MS'", "cursive"];
function scripts() {
  const c = document.createElement("canvas").getContext("2d"), seen = new Set(), res = [], w = (f) => { c.font = `60px ${f}`; return c.measureText("Signature Mg").width; }, plain = [w("serif"), w("sans-serif")];
  for (const f of SCRIPTS) { const n = w(f + ",serif"); if (!plain.includes(n) && !seen.has(n)) { seen.add(n); res.push(["", f + ",serif"]); } }
  return [...res.slice(0, 4), ["italic ", "'Times New Roman','Liberation Serif',serif"]];
}
/** Trim to the ink; optionally make white paper see-through. */
function cutInk(c, paper) {
  const g = c.getContext("2d", { willReadFrequently: true }), im = g.getImageData(0, 0, c.width, c.height), d = im.data; let x0 = c.width, y0 = c.height, x1 = 0, y1 = 0;
  if (paper) {
    const lum = new Uint32Array(256); for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 128) lum[(d[i] * 3 + d[i + 1] * 6 + d[i + 2]) / 10 | 0]++;
    let sum = 0, white = 255; const all = lum.reduce((a, b) => a + b, 0); while (white > 0 && sum < all * 0.3) sum += lum[white--]; // paper level
    const hi = white * (1 - paper * 0.35), lo = hi * 0.55;
    for (let i = 0; i < d.length; i += 4) { const l = (d[i] * 3 + d[i + 1] * 6 + d[i + 2]) / 10; d[i + 3] *= clamp((hi - l) / (hi - lo), 0, 1); }
    g.putImageData(im, 0, 0);
  }
  for (let y = 0, i = 3; y < c.height; y++) for (let x = 0; x < c.width; x++, i += 4) if (d[i] > 40) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  if (x1 < x0) return null;
  const o = el("canvas", { width: x1 - x0 + 5, height: y1 - y0 + 5 }); o.getContext("2d").drawImage(c, x0 - 2, y0 - 2, o.width, o.height, 0, 0, o.width, o.height); return o;
}
/** The arrow keys, Home and End in a row of tabs or choices: the place to go to, or -1. */
const arrowTo = (e, i, n) => { const to = { ArrowLeft: i - 1, ArrowUp: i - 1, ArrowRight: i + 1, ArrowDown: i + 1, Home: 0, End: n - 1 }[e.key]; if (to === undefined || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return -1; e.preventDefault(); return (to + n) % n; };
async function signDialog(kind, last, onforget) {
  const what = kind === "sign" ? "signature" : "initials", old = keep.get(kind) || last, stored = !!keep.get(kind); let mode = "draw", strokes = [], cur = null, pic = null, picked = 0;
  const col = el("select", { "aria-label": "Ink colour" }, [["#111111", "Black ink"], ["#1a3fb0", "Blue ink"], ["#b42318", "Red ink"]].map(([a, b]) => el("option", { value: a }, b)));
  const cv = el("canvas.sg", { "aria-label": `Draw your ${what} here`, role: "img" }), bad = el("p.bad", { hidden: true, role: "alert" }), W = () => cv.clientWidth || 480;
  const redraw = () => { const k = Math.min(3, devicePixelRatio || 1), w = W(), h = cv.clientHeight || 180; if (cv.width !== Math.round(w * k)) { cv.width = Math.round(w * k); cv.height = Math.round(h * k); } const g = cv.getContext("2d"); g.setTransform(k, 0, 0, k, 0, 0); g.clearRect(0, 0, w, h); g.fillStyle = "#b9b1a4"; g.fillRect(20, h * 0.76, w - 40, 1); g.fillStyle = col.value; for (const s of strokes) g.fill(new Path2D(penOutline(s, 3.6))); };
  const pt = (e) => { const r = cv.getBoundingClientRect(); return { x: e.clientX - r.left, y: e.clientY - r.top, p: e.pointerType === "pen" ? e.pressure : 0, t: e.timeStamp }; };
  cv.onpointerdown = (e) => { e.preventDefault(); cv.setPointerCapture(e.pointerId); bad.hidden = true; cur = [pt(e)]; strokes.push(cur); redraw(); }; cv.onpointermove = (e) => { if (!cur) return; for (const c of e.getCoalescedEvents?.() || [e]) cur.push(pt(c)); redraw(); }; cv.onpointerup = cv.onpointercancel = () => (cur = null);
  const name = el("input", { type: "text", placeholder: kind === "sign" ? "Your name" : "Your initials", "aria-label": kind === "sign" ? "Your name" : "Your initials", maxlength: "60", autocomplete: "off" }), looks = el("div.lks", { role: "radiogroup", "aria-label": "Style", onkeydown: (e) => { const i = arrowTo(e, picked, fonts.length); if (i >= 0) looks.children[i].click(); } }), fonts = scripts();
  const paint = () => looks.replaceChildren(...fonts.map(([i, f], n) => el("button", { type: "button", role: "radio", "aria-checked": String(n === picked), tabindex: n === picked ? "0" : "-1", style: { font: `${i}30px ${f}`, color: col.value }, onclick: () => { picked = n; paint(); looks.children[n].focus(); } }, name.value || (kind === "sign" ? "Your name" : "AB")))); name.oninput = () => { bad.hidden = true; paint(); };
  const up = el("input", { type: "file", accept: "image/*", "aria-label": "Picture of your signature" }), clean = el("input", { type: "range", min: "0", max: "100", value: "35", "aria-label": "Background removal" }), prev = el("div.pv", {}, el("span.small", {}, "Sign on white paper and take a picture of it.")); let src = null;
  const work = async () => { if (!src) return; const k = Math.min(1, 1400 / Math.max(src.naturalWidth, src.naturalHeight)), c = canvasOf(src, src.naturalWidth * k, src.naturalHeight * k); pic = +clean.value ? cutInk(c, clean.value / 100) : c; prev.replaceChildren(pic || el("span.bad", {}, "No ink was found in that picture.")); };
  up.onchange = async () => { bad.hidden = true; try { if (up.files[0]) { src = await loadImage(up.files[0]); await work(); } } catch (e) { bad.textContent = e.message; bad.hidden = false; } }; clean.oninput = work;
  const panes = { draw: el("div", {}, cv, el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: () => { strokes.pop(); redraw(); } }, "Undo stroke"), el("button.btn.ghost.small", { type: "button", onclick: () => { strokes = []; redraw(); } }, "Clear"))), type: el("div", {}, name, looks, el("p.small", {}, "Styles come from the fonts on this device.")), upload: el("div", {}, up, prev, field("Background removal", clean)) };
  for (const k in panes) { panes[k].setAttribute("role", "tabpanel"); panes[k].id = "sg-" + k; }
  const tabs = el("div.sgt", { role: "tablist", "aria-label": `How to make your ${what}`, onkeydown: (e) => { const l = [...tabs.children], i = arrowTo(e, l.findIndex((b) => b.dataset.m === mode), l.length); if (i >= 0) { show(l[i].dataset.m, true); l[i].focus(); } } }, [["draw", "Draw"], ["type", "Type"], ["upload", "Upload"]].map(([m, t]) => el("button.btn.ghost.small", { type: "button", role: "tab", "data-m": m, "aria-controls": "sg-" + m, onclick: () => show(m) }, t)));
  const show = (m, stay) => { mode = m; bad.hidden = true; for (const k in panes) panes[k].hidden = k !== m; for (const b of tabs.children) { b.setAttribute("aria-selected", String(b.dataset.m === m)); b.setAttribute("aria-pressed", String(b.dataset.m === m)); b.tabIndex = b.dataset.m === m ? 0 : -1; } col.parentNode && (col.hidden = m === "upload"); if (m === "draw") requestAnimationFrame(redraw); if (m === "type" && !stay) name.focus(); };
  const rem = el("input", { type: "checkbox" }), say = (t) => { bad.textContent = t; bad.hidden = false; return false; };
  const oldRow = old && el("div.olds", {}, el("span.oldp"), el("span", {}, stored ? "Remembered in this browser" : "Used a moment ago"), stored && el("button.lnk", { type: "button", onclick: () => { keep.set(kind, null); oldRow.remove(); $$("dialog button").find((b) => b.textContent === "Use the remembered one")?.remove(); onforget?.(); toast("Forgotten. Nothing is stored now."); } }, "Forget it"));
  if (old) oldRow.firstChild.append(old.d ? svgOf(old) : el("img", { src: old.png, alt: "" }));
  col.onchange = () => { redraw(); paint(); };
  const make = () => {
    if (mode === "draw") { const pts = strokes.flat(); if (!pts.length) return say(`Draw your ${what} in the box first.`); const s = spanOf(pts), m = 4; return { d: strokes.map((q) => shiftPath(penOutline(q, 3.6), s.x - m, s.y - m)).join(""), w: s.w + 2 * m, h: s.h + 2 * m, color: col.value }; }
    if (mode === "type") { const t = name.value.trim(); if (!t) return say(`Type your ${kind === "sign" ? "name" : "initials"} first.`); const [i, f] = fonts[picked], c = el("canvas"), font = `${i}160px ${f}`; let g = c.getContext("2d"); g.font = font; c.width = Math.min(6000, g.measureText(t).width + 160); c.height = 380; g = c.getContext("2d"); g.font = font; g.fillStyle = col.value; g.fillText(t, 80, 230); return { png: cutInk(c, 0).toDataURL() }; }
    return pic ? { png: pic.toDataURL() } : say("Choose a picture first.");
  };
  setTimeout(() => show("draw"));
  const r = await dialog(kind === "sign" ? "Your signature" : "Your initials", el("div.sgd", {}, oldRow, tabs, col, panes.draw, panes.type, panes.upload, el("label.ckl", {}, rem, el("span", {}, `Remember this ${what} in this browser`)), bad, el("p.small", {}, "This puts a drawn e-signature on the page. It is not a certificate-based digital signature (such as a DSC in India or a qualified signature in the EU).")), calm([{ label: "Use it", value: () => { const s = make(); if (s && rem.checked && !keep.set(kind, s)) toast("It could not be stored in this browser."); return s; } }, ...(old ? [{ label: stored ? "Use the remembered one" : "Use the last one", ghost: true, value: () => old }] : []), { label: "Cancel", ghost: true, value: () => null }]));
  return r;
}
const svgOf = (s) => { const n = svg("svg", { viewBox: `0 0 ${s.w} ${s.h}` }); n.append(svg("path", { d: s.d, fill: s.color })); return n; };

/* ---------- Saving ---------- */
/** Write the objects into the PDF as real content. */
export async function burn(bytes, objs, assets, progress) {
  const P = await L.lib(), doc = await openLib(bytes), notes = [], pgs = doc.getPages(), pics = {}, ctx = doc.context;
  const root = doc.catalog.lookup(P.PDFName.of("AcroForm")), flags = objs.some((o) => o.t === "flag") && (await import("./sign-flags.js")), solid = objs.filter((o) => o.t !== "link" && o.t !== "note" && o.t !== "flag");
  if (root instanceof P.PDFDict && (solid.length || flags)) {
    const form = doc.getForm(), flds = form.getFields(), signed = flds.some((f) => f.acroField.dict.lookup(P.PDFName.of("V")) && f instanceof P.PDFSignature);
    if (signed) notes.push("This file carried a certificate signature. It stops being valid once the file is changed.");
    const js = solid.some((o) => { const a = pgs[o.p].node.Annots(); if (!a) return false; for (let i = 0; i < a.size(); i++) { const d = a.lookup(i); if (d instanceof P.PDFDict && d.lookup(P.PDFName.of("Subtype")) === P.PDFName.of("Widget")) return true; } return false; });
    if (js) try { form.flatten({ updateFieldAppearances: false }); notes.push("The form boxes in this file were made part of the page, so that your additions sit on top of them."); } catch (e) { console.warn(e); notes.push("This file has form boxes that could not be flattened. They may cover something you added."); }
  }
  const byPage = Map.groupBy ? Map.groupBy(objs, (o) => o.p) : objs.reduce((m, o) => m.set(o.p, [...(m.get(o.p) || []), o]), new Map());
  let done = 0;
  for (const [pi, list] of byPage) {
    const page = pgs[pi], annots = [];
    await visual(page, async ({ h: H, m }) => {
      const gs = (op, blend) => { if ((op ?? 1) >= 1 && !blend) return []; return [P.setGraphicsState(page.node.newExtGState("GS", ctx.obj({ Type: "ExtGState", ca: op ?? 1, CA: op ?? 1, ...(blend && { BM: "Multiply" }) })))]; };
      const onPage = (x, y) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]], rect = (o) => { const [a, b] = onPage(o.x, H - o.y - o.h), [c, d] = onPage(o.x + o.w, H - o.y); return [Math.min(a, c), Math.min(b, d), Math.max(a, c), Math.max(b, d)]; };
      for (const o of [...list].sort((a, b) => (a.k === "hl") - (b.k === "hl"))) {
        if (o.t === "link") { if (o.url || pgs[o.page - 1]) annots.push(o.url ? { Type: "Annot", Subtype: "Link", Rect: rect(o), Border: [0, 0, 0], F: 4, A: { Type: "Action", S: "URI", URI: P.PDFString.of(encodeURI(decodeURISafe(o.url)).replace(/[()\\]/g, (c) => "%" + c.charCodeAt(0).toString(16))) } } : { Type: "Annot", Subtype: "Link", Rect: rect(o), Border: [0, 0, 0], F: 4, Dest: [pgs[o.page - 1].ref, "Fit"] }); continue; }
        if (o.t === "note") { if (o.text) annots.push({ Type: "Annot", Subtype: "Text", Rect: rect(o), Contents: P.PDFHexString.fromText(o.text), ...(o.by && { T: P.PDFHexString.fromText(o.by) }), Name: "Comment", C: rgbOf(o.stroke), F: 28, Open: false, M: P.PDFString.fromDate(new Date()), NM: P.PDFString.of("pb-" + o.id) }); continue; }
        if (o.t === "flag") { annots.push(await flags.flagAnnot(doc, o, rect(o), m)); continue; }
        if (o.cov) page.pushOperators(P.pushGraphicsState(), P.setFillingRgbColor(...rgbOf(o.cov.c)), P.rectangle(o.cov.x, H - o.cov.y - o.cov.h, o.cov.w, o.cov.h), P.fill(), ...(o.cov.l || []).flatMap((l) => [P.setFillingRgbColor(...rgbOf(l.c)), P.rectangle(l.x, H - l.y - l.h, l.w, l.h), P.fill()]), P.popGraphicsState());
        const a = (-(o.r || 0) * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a), X = o.x + o.w / 2, Y = H - o.y - o.h / 2;
        page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(c, s, -s, c, X - (c * o.w) / 2 - (s * o.h) / 2, Y - (s * o.w) / 2 + (c * o.h) / 2)); // now (0,0) is the top left of the object, y up
        if (o.bits) for (const b of o.bits) {
          const font = await stdFont(doc, b.fam, b.bold, b.italic), real = encodable(font, b.s), n = (await measure(doc, b.s, b)) - (real ? 0 : b.size * 0.1); // a picture of words has some room at its end
          if (b.n && b !== o.bits[0] && !real) page.drawText(" ", { x: b.back ? b.x + b.w : b.x - b.size * 0.25, y: -(BASE[o.fam] * o.size + b.dy), size: b.size, font }); // so that copied words do not run together
          page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(b.w / (n || 1), 0, 0, 1, b.x, 0)); await drawLine(doc, page, b.s, { ...b, x: 0, y: -(BASE[o.fam] * o.size + b.dy), opacity: o.op ?? 1, rotate: 0 }); page.pushOperators(P.popGraphicsState());
        } else if (o.t === "text") {
          if (o.bg) page.pushOperators(P.setFillingRgbColor(...rgbOf(o.bg)), P.rectangle(0, -o.h, o.w, o.h), P.fill());
          if (o.sx) page.pushOperators(P.concatTransformationMatrix(o.sx, 0, 0, 1, 0, 0));
          if (o.slots) { for (const [c, x] of slotted(o)) if (c.trim()) await drawLine(doc, page, c, { ...o, x: x - (await measure(doc, c, o)) / 2, y: -BASE[o.fam] * o.size, opacity: o.op ?? 1, rotate: 0 }); page.pushOperators(P.popGraphicsState()); continue; }
          const ls = wrap(o), W = o.w / (o.sx || 1); let i = 0;
          for (const l of ls) { const y = -(i++ * LH + BASE[o.fam]) * o.size, f = o.align === "center" ? 0.5 : o.align === "right" ? 1 : 0; await drawLine(doc, page, l, { ...o, x: f ? (W - (await measure(doc, l, o))) * f : 0, y, opacity: o.op ?? 1, rotate: 0 }); }
        } else if (o.t === "img") { const im = (pics[o.key] ||= await embedPic(doc, assets[o.key].bytes)); page.drawImage(im, { x: 0, y: -o.h, width: o.w, height: o.h, opacity: o.op ?? 1 }); }
        else if (o.t === "stamp") {
          const b = o.h * 0.07, sz = stampSize(o), op = { size: sz, fam: "sans", bold: true }, tw = await measure(doc, o.text, op), col = P.rgb(...rgbOf(o.stroke)), r = o.h * 0.12, k = r * 0.4477, x0 = b / 2, x1 = o.w - b / 2, y0 = b / 2, y1 = o.h - b / 2;
          page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(1, 0, 0, -1, 0, 0), ...gs(o.op), P.setStrokingRgbColor(...rgbOf(o.stroke)), P.setLineWidth(b), ...pathOps(P, `M${x0 + r} ${y0}L${x1 - r} ${y0}C${x1 - k} ${y0} ${x1} ${y0 + k} ${x1} ${y0 + r}L${x1} ${y1 - r}C${x1} ${y1 - k} ${x1 - k} ${y1} ${x1 - r} ${y1}L${x0 + r} ${y1}C${x0 + k} ${y1} ${x0} ${y1 - k} ${x0} ${y1 - r}L${x0} ${y0 + r}C${x0} ${y0 + k} ${x0 + k} ${y0} ${x0 + r} ${y0}Z`), P.stroke(), P.popGraphicsState());
          await drawLine(doc, page, o.text, { ...op, x: (o.w - tw) / 2, y: -o.h / 2 - sz * 0.355, color: o.stroke, opacity: o.op ?? 1 });
        } else for (const q of parts(o)) {
          page.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(q.box ? o.w / (q.box[0] || 1) : 1, 0, 0, -(q.box ? o.h / (q.box[1] || 1) : 1), 0, 0), ...gs(q.op, q.blend), ...(q.fill ? [P.setFillingRgbColor(...rgbOf(q.fill))] : []), ...(q.stroke ? [P.setStrokingRgbColor(...rgbOf(q.stroke)), P.setLineWidth(q.sw), P.setLineCap(o.t === "rect" ? 0 : 1), P.setLineJoin(o.t === "rect" ? 0 : 1)] : []), ...pathOps(P, q.d), q.fill && q.stroke ? P.fillAndStroke() : q.fill ? P.fill() : P.stroke(), P.popGraphicsState());
        }
        page.pushOperators(P.popGraphicsState());
      }
    });
    for (const a of annots) page.node.addAnnot(ctx.register(ctx.obj({ ...a, P: page.ref })));
    progress?.(++done / byPage.size * 0.9, `Saving page ${pi + 1}`); await tick();
  }
  return { bytes: await savePdf(doc), notes };
}
const decodeURISafe = (u) => { try { return decodeURI(u); } catch { return u; } };

/* ---------- The page around it ---------- */
/** o: {title, action, build(file, host) -> state {destroy, dirty, clean}, save(state, file, progress) -> {outs, note, html}, or null when the person went back, blank, note} */
export function desk(root, tool, o) {
  let state = null, file = null;
  const name = el("span"), s1 = el("div.ed-file", { hidden: true }, name, el("button.btn.ghost.small", { type: "button", onclick: () => { dz.box.hidden = !dz.box.hidden; } }, "Open another file"));
  const host = el("div"), s2 = el("section.step", { hidden: true }, el("h2", {}, "2. " + o.title), host), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true });
  const go = el("button.btn", { type: "button", onclick: run }, o.action), s3 = el("section.sv", { hidden: true }, o.note && el("p.note", {}, o.note), el("div.run", {}, el("p.acts", {}, go), m.box));
  const dz = dropzone({ onfiles: async ([f]) => {
    if (state?.dirty && !(await dialog("Open another file?", el("p", {}, "What you added to this one has not been saved."), [{ label: "Open it", value: () => true }, { label: "Stay here", ghost: true, value: () => null }]))) { dz.box.hidden = true; return; }
    open(f);
  } });
  const blank = o.blank && el("p.acts", { style: { justifyContent: "center" } }, el("button.lnk", { type: "button", onclick: async () => { const { PDFDocument } = await L.lib(), d = await PDFDocument.create(); d.addPage([595.28, 841.89]); dz.take([new File([await d.save()], "blank.pdf", { type: "application/pdf" })]); } }, "Or start with a blank A4 page"));
  const sig = () => state?.sig?.() ?? ""; trackLate(res, document, () => (state?.dirty ? "x" : "") + sig());
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your file"), s1, dz.box, blank), s2, s3), res);
  async function open(f) {
    state?.destroy(); state = null; file = f; res.hidden = true; m.done(); host.replaceChildren(el("p.muted", {}, "Opening…")); s2.hidden = false; s3.hidden = true;
    name.replaceChildren(el("b", {}, f.name), ` ${bytesText(f.size)} · ${plural(f.pages, "page")}${f.password ? " · opened with its password, the new copy has none" : ""}`); s1.hidden = false; dz.box.hidden = true; if (blank) blank.hidden = true; if (o.blank) import("./copyable.js").then((m) => m.hint([f], host)).catch(() => {});
    try { host.replaceChildren(); state = await o.build(f, host, { go, res, s3, m }); s3.hidden = !!state.nosave; } catch (e) { s2.hidden = true; s3.hidden = false; go.hidden = true; m.fail(e); return; }
    go.hidden = false; const top = host.firstElementChild; if (top?.matches(".ed-full")) atTop(top); else { s2.scrollIntoView({ block: "start" }); room(); }
    // the keyboard goes on from the tools of the opened file, not from "1. Your file", which is above the screen now
    const a = document.activeElement; if (!a || a === document.body || s2.previousElementSibling.contains(a)) { const t = top?.matches(".ed-full") ? top : s2.querySelector("h2"); if (t === top) { t.setAttribute("role", "group"); t.setAttribute("aria-label", o.title); } t.tabIndex = -1; t.focus({ preventScroll: true }); }
  }
  /** With something above the editor, it gets lower by what would be behind the yellow bar, so that the page and zoom buttons are in view. */
  function room() { host.style.removeProperty("--lead"); if (innerWidth < 641 || innerHeight < 481) return; const nav = host.querySelector(".ed-nav"), bar = s3.querySelector(".run"); if (!nav || s3.hidden) return; const over = nav.getBoundingClientRect().bottom - bar.getBoundingClientRect().top + 6; if (over > 0 && over < 160) host.style.setProperty("--lead", Math.ceil(over) + "px"); }
  async function run() {
    go.disabled = true; res.hidden = true; m.set(0.02, "Working…"); res.used = sig();
    try { const r = await o.save(state, file, (p, t) => m.set(p, t)); m.done(); if (r) state.clean?.(), results(res, r.outs, { note: r.note, html: r.html }); } catch (e) { m.fail(e); }
    go.disabled = false;
  }
  const leave = (e) => { if (!root.isConnected) return removeEventListener("beforeunload", leave); if (state?.dirty) e.preventDefault(); }; addEventListener("beforeunload", leave);
  return dz.take;
}
const by0 = (ed, t) => ed.steps.mode === "low" && ed.steps.hint(t + " Scroll to where you sign, then choose Signature.", 8000);
const ALL = ["edittext", "text", "image", "sign", "initials", "date", "tick", "cross", "dot", "stamp", "whiteout", "hl", "ul", "st", "pen", "rect", "ellipse", "line", "arrow", "link", "note", "flag"];
const tool = (first, title, action, tail, note, extra = {}) => ({ mount(root, t) {
  const take = desk(root, t, { title, action, note, ...extra, async build(f, host, { s3 }) {
    const F = await import("./sign-flags.js"), sign = extra.places, mine = extra.details && (await import("./details-place.js")).detailsTool(); let v = await viewer(f.bytes); const had = await F.findFlags(v.doc, f.bytes);
    if (had.flags.length) { v.destroy(); v = await viewer(had.bytes); } // the marks lie on top as things of their own
    const ed = editor(v, { tools: ["select", ...first], more: ALL.filter((x) => !first.includes(x) && !(sign && x === "flag")), ...(sign ? { own: { defs: { date: { ...DEF.date, fmt: "mon" } } } } : { own: mine ? mine.into(F.flagTool(v)) : F.flagTool(v), objs: had.flags }), first: extra.first, lead: extra.lead }), start = ed.objs; host.append(ed.box); mine?.start(ed, v);
    const guide = sign && (had.flags.length + had.boxes.length > 0 ? F.flagGuide(ed, v, had, s3) : (await import("./sign-lines.js")).lineGuide(ed, v, F, s3)); if (guide) ed.onnone = (t) => by0(ed, t); if (guide) ed.box.firstChild.prepend(guide.bar); else if (!sign) host.append(F.flagList(ed, v));
    if (extra.start) ed.setTool(extra.start);
    return { ed, v, F, had, guide, start, destroy: () => { guide && guide.destroy(); v.destroy(); }, get dirty() { return ed.dirty; }, clean: ed.clean };
  }, async save({ ed, v, F, had, guide, start }, f, progress) {
    ed.stopEdit(); if (ed.objs === start || (!ed.objs.length && !start.length)) throw new UserError("Nothing has been added yet. Choose a tool above the page first.");
    const ask = guide?.ask && (await guide.ask()); if (guide?.ask && !ask) return null;
    if (had.certified && ed.objs.some((o) => o.t === "flag") && !(await F.askCertified())) return null;
    const r = await burn(had.bytes, ask ? [...ed.objs, ...ask.add] : ed.objs, ed.assets, progress), notes = ask ? [ask.note, ...r.notes] : r.notes; return { outs: [out(`${stem(f.name)}-${tail}.pdf`, r.bytes, { seen: seen(ed.objs.map((x) => ({ ...x, W: v.pages[x.p].w, H: v.pages[x.p].h }))) })], note: notes.filter(Boolean).join(" ") };
  } });
  return { take };
} });
export default {
  "edit-pdf": tool(["edittext", "text", "details", "image", "sign", "whiteout", "hl", "pen"], "Edit the pages", "Make edited PDF", "edited", "Edited lines and whiteout cover the old words. They do not remove them from the file. If something must be gone for good, use Redact PDF.", { blank: true, details: true, first: "Choose Edit text to change words that are printed, or Add text to write new ones." }),
  "sign-pdf": tool(["sign", "initials", "date", "text", "tick", "stamp"], "Place your signature", "Make signed PDF", "signed", "This is a drawn e-signature, the kind used on everyday forms and letters. It is not a certificate-based digital signature (such as a DSC in India or a qualified signature in the EU), and it does not lock the file.", { places: true, lead: "sign", first: "Click Signature to draw, type or add yours. Then show where it goes." }),
  "annotate-pdf": tool(["hl", "flag", "ul", "st", "note", "pen", "text", "arrow", "rect", "ellipse"], "Mark up the pages", "Make annotated PDF", "annotated", "Notes and “Sign here” marks are saved as real PDF comments. Everything else becomes part of the page.", { start: "hl" }),
};
