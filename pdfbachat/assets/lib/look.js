// "Look before you save": page pictures inside a result, and the large view behind them. ui.js keeps the places for them. Look: look.css.
// The file is opened once, three small pictures are drawn, and it is let go. All of it ends when the result goes away or the page is left.
import { el, openBlob, render } from "./core.js";
import { places, inTab, SHUT } from "./ui.js";

const LIMIT = 3e4, dpr = () => Math.min(2, devicePixelRatio || 1);
/** Rings around what was added. They stay for a second once they are on the screen, then fade. */
function rings(on, list, w) {
  const l = (list || []).map(([x, y, a, b]) => el("u.lo-ring", { "aria-hidden": "true", style: { left: x * 100 + "%", top: y * 100 + "%", width: a * 100 + "%", height: b * 100 + "%" }, onanimationend: (e) => e.target.remove() })); if (!l.length) return; on.append(...l);
  const io = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { io.disconnect(); l.forEach((u) => u.classList.add("on")); } }, { threshold: w ? 0 : 0.6 }); io.observe(on);
}
/** lk: the box from ui.js, box: the result it is in, x: {name, blob, seen}. */
export function look(lk, box, x) {
  let task = null, job = 0, done = false, said = false; const say = el("span.vh", { role: "status" }), row = lk.lkParts[1]; lk.append(say);
  const here = () => lk.isConnected && !box.hidden, stop = () => { job++; const t = task; task = null; t?.destroy().catch(() => {}); };
  const instead = (...kids) => { lk.style.minHeight = lk.offsetHeight + "px"; row.replaceChildren(...kids); lk.lkParts[2].hidden = true; };
  async function start() {
    if (done || task || !here() || lk.classList.contains("shut")) return; const me = ++job, off = () => me !== job, end = setTimeout(() => { if (!off()) { done = true; stop(); } }, LIMIT); let t;
    try {
      task = { destroy: async () => {} }; await new Promise((r) => (window.requestIdleCallback ? requestIdleCallback(r, { timeout: 600 }) : setTimeout(r, 200))); if (off()) return;
      t = await openBlob(x.blob); if (off()) return; task = t; const d = await t.promise; if (off()) return;
      if (d.numPages !== +lk.dataset.n) { lk.style.minHeight = lk.offsetHeight + "px"; places(lk, x, d.numPages); } let k = 0;
      for (const b of row.querySelectorAll(".lo-t")) try {
        const p = +b.dataset.p, pg = await d.getPage(p); if (off()) return; const v = pg.getViewport({ scale: 1 }), cell = b.firstChild, W = cell.clientWidth || 100, H = cell.clientHeight || 140, z = Math.min(W / v.width, H / v.height);
        const c = await render(pg, { scale: z * dpr() }); if (off()) return; const pic = el("span.lo-c", { style: { width: Math.min(100, ((v.width * z) / W) * 100) + "%" } }, c); cell.replaceChildren(pic); rings(pic, x.seen?.ring?.[p]); pg.cleanup(); k++;
      } catch (e) { if (off()) return; console.warn(e?.message || e); }
      done = true; if (k && !said) { said = true; say.textContent = "Page pictures are ready."; }
    } catch (e) {
      if (off()) return; done = true; e?.name === "PasswordException" ? instead(el("p.lo-no", {}, SHUT), inTab(x)) : instead(inTab(x));
    } finally { clearTimeout(end); if (t && task === t) task = null; t?.destroy().catch(() => {}); if (!off()) task = null; }
  }
  lk.redo = (y) => { stop(); x = y; done = false; start(); };
  // Hidden by a new run, changed files or another result: the work ends. Shown again: it goes on.
  const seen = new MutationObserver(() => { if (!lk.isConnected) { stop(); seen.disconnect(); removeEventListener("pagehide", stop); removeEventListener("pageshow", start); } else here() ? start() : stop(); });
  seen.observe(box, { attributes: true, attributeFilter: ["hidden"], childList: true }); addEventListener("pagehide", stop); addEventListener("pageshow", start); start();
}

/** One file in a large view, page by page, from page p. */
export async function see(x, p = 1) {
  let t, d, n = 0, at = 0, want = 0, big = false, on = true, drawing = false;
  const hold = el("div.lo-hold", { tabindex: "0", role: "region", "aria-label": "Page picture" }, el("p.muted", {}, "Opening…")), num = el("input", { type: "number", min: "1", inputmode: "numeric", "aria-label": "Page number", onchange: () => go(+num.value || want) }), of = el("span"), say = el("span.vh", { role: "status" });
  const B = (l, f) => el("button.btn.ghost.small", { type: "button", disabled: true, onclick: f }, l), prev = B("Previous", () => go(want - 1)), next = B("Next", () => go(want + 1)), zoom = B("Larger", () => { big = !big; zoom.textContent = big ? "Fit the page" : "Larger"; draw(true); });
  const dlg = el("dialog.plate.lo-d", { "aria-labelledby": "lo-h", onclick: (e) => { if (e.target === dlg) dlg.close(); }, onclose: () => { on = false; t?.destroy().catch(() => {}); dlg.remove(); removeEventListener("resize", fit); }, onkeydown: (e) => { if (e.target === num || (big && e.target === hold)) return; const s = { ArrowLeft: -1, PageUp: -1, ArrowRight: 1, PageDown: 1 }[e.key]; if (s && d) { e.preventDefault(); go(want + s); } } },
    el("div.lo-top", {}, el("h2", { id: "lo-h" }, x.name), el("button.ib", { type: "button", "aria-label": "Close", onclick: () => dlg.close() }, "×")), hold, el("div.lo-foot", {}, el("div.lo-nav", {}, prev, el("label", {}, "Page ", num, " ", of), next), el("p.acts", {}, zoom, inTab(x)), say));
  const word = (s) => hold.replaceChildren(el("p.muted", {}, s)); let late; const fit = () => { clearTimeout(late); late = setTimeout(() => draw(true), 200); };
  function go(k) { want = Math.min(n, Math.max(1, k)); num.value = want; draw(); }
  /** Draws the page that is wanted last. Quick presses skip the ones in between. */
  async function draw(again) {
    if (!d || drawing) return void (again && drawing && (draw.more = true)); drawing = true;
    while (on && (at !== want || again)) {
      again = false; const k = want;
      try {
        const pg = await d.getPage(k), v = pg.getViewport({ scale: 1 }), W = hold.clientWidth - 16, H = hold.clientHeight - 16, z = big ? (Math.max(W, 340) * 2) / v.width : Math.min(W / v.width, Math.max(H, 200) / v.height, 3), c = await render(pg, { scale: z * dpr() }); if (!on) return;
        const pic = el("span.lo-c", { style: { width: v.width * z + "px" } }, c); c.setAttribute("role", "img"); c.setAttribute("aria-label", "Page " + k); hold.replaceChildren(pic); hold.scrollTo(0, 0); if (at !== k) rings(pic, x.seen?.ring?.[k], true); pg.cleanup();
      } catch (e) { if (!on) return; console.warn(e?.message || e); word("This page could not be drawn."); }
      at = k; const f = document.activeElement; prev.disabled = k < 2; next.disabled = k === n; zoom.disabled = false; if (f?.disabled) (prev.disabled ? (next.disabled ? hold : next) : prev).focus(); say.textContent = `Page ${k} of ${n}`; if (draw.more) { draw.more = false; again = true; }
    } drawing = false;
  }
  document.body.append(dlg); dlg.showModal(); hold.focus(); addEventListener("resize", fit);
  try { t = await openBlob(x.blob); if (!on) return t.destroy(); d = await t.promise; n = d.numPages; num.max = n; of.textContent = `of ${n.toLocaleString("en-IN")}`; go(p); }
  catch (e) { if (on) word(e?.name === "PasswordException" ? "This file has a password. Open it in a new tab, then type the password to look." : "This file could not be shown here. Try it in a new tab."); }
}
