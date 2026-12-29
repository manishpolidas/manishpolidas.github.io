// A strip of small pages with a number, a mark and a word below, and one page large over it. For tools that look through a stack and say what is wrong with it. Look: strip.css.
// Only pages near the screen are drawn, one at a time, and those further away give their memory back.
import { el, openBlob, render, loadImage, canvasOf } from "./core.js";

const dpr = () => Math.min(2, devicePixelRatio || 1), KEEP = 48; // small pictures kept for the next strip
/** The pictures of a PDF or a photo: {n, ready, shape(i) width / height, pic(i, width) canvas, close()}. Asked for one at a time, the newest wish last. */
export function papers(blob) {
  let task = null, doc = null, off = false, last = Promise.resolve(); const kept = new Map(), photo = /^image\//.test(blob.type);
  const copy = (c) => { const d = document.createElement("canvas"); d.width = c.width; d.height = c.height; d.getContext("2d").drawImage(c, 0, 0); return d; };
  const me = { n: 1, ready: null, async page(i) { await me.ready; return doc.getPage(i + 1); },
    pic(i, w, o = {}) {
      const c = kept.get(i); if (c && c.width >= w * 0.9 && w > c.width * 0.4) { kept.delete(i); kept.set(i, c); return Promise.resolve(copy(c)); }
      const r = last.then(async () => {
        if (off || o.stop?.()) return null; await me.ready; if (off || o.stop?.()) return null; let c;
        if (photo) { const im = await loadImage(blob), k = Math.min(1, w / im.naturalWidth); c = canvasOf(im, im.naturalWidth * k, im.naturalHeight * k); URL.revokeObjectURL(im.src); } else { const p = await doc.getPage(i + 1); if (off) return null; c = await render(p, { width: w, max: o.max || 6e6 }); p.cleanup(); }
        if (w < 500) { kept.set(i, copy(c)); if (kept.size > KEEP) { const [k, x] = kept.entries().next().value; x.width = x.height = 0; kept.delete(k); } } return c;
      }); last = r.catch(() => {}); return r;
    },
    close() { off = true; for (const c of kept.values()) c.width = c.height = 0; kept.clear(); task?.destroy().catch(() => {}); } };
  me.ready = photo ? Promise.resolve() : (async () => { task = await openBlob(blob); if (off) return task.destroy(); doc = await task.promise; me.n = doc.numPages; })(); me.ready.catch(() => {}); return me;
}
/**
 * cells: [{src: papers(), i: page from 0, num: words below, sub: a second line, mark: "twice", tone: "bad" | "off" | "", say: for the screen reader, key} or {gap: "14?", say}]
 * o: {open(cell, button), rtl, label, wide: pages as large as there is room}. Gives the list; .stop() lets the pictures go.
 */
export function strip(cells, { open, rtl, label, wide } = {}) {
  const box = el("ol.stp" + (wide ? ".stp-wide" : ""), { dir: rtl ? "rtl" : null, "aria-label": label, style: `--c:${cells.length < 3 ? 3 : Math.min(4, cells.length)}` }), near = new Set();
  const free = (x) => { if (x.c) { x.c.width = x.c.height = 0; x.c.remove(); x.c = null; } };
  async function draw(x) {
    if (x.c || x.busy || x.bad) return; x.busy = true;
    try { const w = Math.round(Math.max(90, x.clientWidth) * dpr()), c = await x.cell.src.pic(x.cell.i, w, { stop: () => !near.has(x) }); if (c && near.has(x)) { x.c = c; x.style.setProperty("--r", (c.width / c.height).toFixed(4)); x.append(c); } else if (c) c.width = c.height = 0; } catch (e) { console.warn(e?.message || e); x.bad = true; x.classList.add("stp-bad"); }
    x.busy = false; if (near.has(x) && !x.c && !x.bad) draw(x);
  }
  const eye = new IntersectionObserver((l) => { for (const e of l) if (e.isIntersecting) { near.add(e.target); draw(e.target); } else { near.delete(e.target); free(e.target); } }, { rootMargin: "300px 100px" });
  box.append(...cells.map((c) => {
    if (c.gap) return el("li.stp-gap", {}, el("span.stp-hole", { "aria-hidden": "true" }, c.gap), el("span.vh", {}, c.say || c.gap));
    const p = el("span.stp-pic"); p.cell = c; eye.observe(p);
    return el("li" + (c.tone ? ".stp-is-" + c.tone : ""), {}, el("button.stp-b", { type: "button", "data-k": c.key, "aria-label": c.say, onclick: (e) => open?.(c, e.currentTarget) }, p, el("b", { dir: "auto" }, c.num || "\u00a0"), c.sub && el("small", {}, c.sub), c.mark && el("em", {}, c.mark)));
  }));
  box.stop = () => { eye.disconnect(); near.clear(); for (const p of box.querySelectorAll(".stp-pic")) free(p); }; return box;
}

/**
 * One page large, over the whole screen on a phone. list: cells as above without the gaps, at: which one.
 * o: {head(cell) its title, frame(cell) [x, y, w, h] in parts of the page or null, more(cell, close) a node below the picture, back: the button to return to}
 */
export function large(list, at, { head, frame, more, back } = {}) {
  const B = document.body, h2 = el("h2"), said = el("p.vh", { role: "status" }), view = el("div.stp-view", { tabIndex: 0, role: "region", "aria-label": "Page picture" }), extra = el("div.stp-more");
  const btn = (t, f) => el("button.btn.ghost", { type: "button", onclick: f }, t), prev = btn("Previous", () => go(at - 1)), next = btn("Next", () => go(at + 1)), zoom = btn("Larger", () => { z = z > 1 ? 1 : 2.4; zoom.textContent = z > 1 ? "Whole page" : "Larger"; draw(true); }), one = list.length < 2; prev.hidden = next.hidden = one;
  let z = 1, job = 0, c = null, gone = false, late = 0;
  const d = el("dialog.stp-d", { oncancel: (e) => { e.preventDefault(); shut(); }, onclose: () => shut() }, el("div.stp-top", {}, h2, el("button.btn", { type: "button", onclick: () => shut() }, "Close")), view, el("div.stp-nav", {}, prev, zoom, next), extra, said);
  const free = () => { if (c) { c.width = c.height = 0; c = null; } };
  async function draw(center) {
    const me = ++job, x = list[at]; if (!c) view.replaceChildren(el("p.stp-wait", {}, "Opening…"));
    try {
      await x.src.ready; const W = view.clientWidth - 12, H = view.clientHeight - 12, p = await x.src.pic(x.i, 420); if (gone || me !== job) return; const r = p.width / p.height; p.width = p.height = 0;
      const w = Math.max(z > 1 ? 300 : 80, Math.min(W, H * r)) * z, n = await x.src.pic(x.i, Math.round(w * dpr()), { max: innerWidth < 760 ? 6e6 : 12e6 }); if (gone || me !== job) { if (n) n.width = n.height = 0; return; }
      free(); c = n; const f = frame?.(x), ring = f && el("u.stp-ring", { "aria-hidden": "true", style: { left: f[0] * 100 + "%", top: f[1] * 100 + "%", width: f[2] * 100 + "%", height: f[3] * 100 + "%" } }), hold = el("div.stp-page", { style: { width: w + "px" } }, c, ring); view.replaceChildren(hold);
      if (z > 1 && f && center) { view.scrollLeft = f[0] * w - W / 2; view.scrollTop = (f[1] * w) / r - H / 2; } else if (center) view.scrollTo(0, 0);
    } catch (e) { if (gone || me !== job) return; console.warn(e?.message || e); free(); view.replaceChildren(el("p.stp-wait", {}, "This page could not be shown.")); }
  }
  function go(k, first) {
    if (k < 0 || k >= list.length) return; at = k; const x = list[at], a = document.activeElement; z = 1; zoom.textContent = "Larger"; prev.disabled = !k; next.disabled = k === list.length - 1; h2.textContent = head(x); d.setAttribute("aria-label", head(x)); extra.replaceChildren(...[more?.(x, shut)].filter(Boolean)); if (!first) said.textContent = x.say || head(x); if (a?.disabled) view.focus({ preventScroll: true }); draw(true);
  }
  const popped = () => shut(true), size = () => { clearTimeout(late); late = setTimeout(() => draw(), 200); };
  function shut(by) {
    if (gone) return; gone = true; clearTimeout(late); removeEventListener("popstate", popped); removeEventListener("resize", size); B.classList.remove("stp-open"); free(); if (d.open) d.close(); d.remove(); if (by !== true && history.state?.stp) history.back();
    const b = back?.isConnected ? back : document.querySelector(`[data-k="${CSS.escape(back?.dataset?.k || "-")}"]`); b?.focus({ preventScroll: true });
  }
  d.addEventListener("click", (e) => { if (e.target === d) { const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) shut(); } });
  d.addEventListener("keydown", (e) => { if (e.target.matches("input,select") || e.ctrlKey || e.metaKey || e.altKey) return; const s = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (s && !(z > 1 && e.target === view)) { e.preventDefault(); go(at + (getComputedStyle(d).direction === "rtl" ? -s : s)); } });
  B.append(d); B.classList.add("stp-open"); d.showModal(); history.pushState({ ...history.state, stp: 1 }, ""); addEventListener("popstate", popped); addEventListener("resize", size); go(at, true); view.focus({ preventScroll: true });
  return { shut, again: () => go(at) };
}
