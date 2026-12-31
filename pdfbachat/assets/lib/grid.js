// A grid of papers that are picked up and put in another place, by mouse, finger or key. Used by Merge and its sisters (organizer.js) and by Images to PDF (photo-grid.js).
// Keys: one Tab stop, arrows walk, Space picks up, arrows then move, Space puts down, Escape brings it back. Enter marks more than one. Left and right follow the direction of the page.
import { $, $$, el, plural } from "./core.js";
import { hear } from "./ui.js";

const PIC = { left: "M20 12H5M11 5l-7 7 7 7", right: "M4 12h15M13 5l7 7-7 7", turn: "M19 12a7 7 0 1 1-2-5M19 3v5h-5", copy: "M4 4h11v11H4zM9 9h11v11H9z", bin: "M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14", all: "M4 12l5 5L20 6", plus: "M12 4v16M4 12h16", more: "M5 12h.01M12 12h.01M19 12h.01", blank: "M6 3h12v18H6z", swap: "M7 4v16M3 8l4-4 4 4M17 20V4M13 16l4 4 4-4" };
export const svg = (k) => { const b = el("i"); b.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${PIC[k]}"/></svg>`; return b.firstChild; };
/** One of the buttons in the bar below the grid. */
export const act = (label, pic, fn, off) => el("button", { type: "button", onclick: fn, disabled: !!off }, svg(pic), label);
export const KEYS = "Arrow keys walk. Space picks up, then arrow keys move it, Space puts it down and Escape cancels. Enter marks more than one, Delete takes it out";

/** o: {grid, scope: the element with every place to drop on, tile: such a place for the end, all(): what is shown, in order, [{id, auto: only follows the others}], put(list): shows this order, sel: ids in the hand, mark(): shows what is in the hand,
    snap() -> the state now, back(state), keep(state = snap()): for Undo, del(), say(p): its name, word: "page", foot(): where the bar at the bottom begins} */
export function shelf({ grid, scope, tile, all, put, sel, mark, snap, back, keep, del, say, word, foot }) {
  let last = -1, drag = null, at = "", ix = 0, lift = null;
  const real = () => all().filter((p) => !p.auto), held = () => real().filter((p) => sel.has(p.id)), node = (id) => [...grid.children].find((n) => n.dataset.id === id), order = (l) => l.filter((p) => !p.auto).map((p) => p.id).join();
  const where = (id) => { const l = all(); return `place ${l.findIndex((p) => p.id === id) + 1} of ${l.length}`; };
  const aim = (n) => { $$(".to", scope).forEach((x) => x.classList.remove("to")); if (n) n.classList.add("to"); };
  /** Before another paper, or to the end. */
  const place = (mv, tgt) => { drag = null; const l = all(); if (tgt && mv.includes(tgt)) return put(l); keep(); const r = l.filter((x) => !mv.includes(x)); r.splice(tgt ? r.indexOf(tgt) : r.length, 0, ...mv); put(r); };
  /** What is in the hand goes one place on or back, gaps between the papers stay. */
  const step = (d) => { keep(); const l = real(), n = l.map((_, i) => i); if (d > 0) n.reverse(); for (const i of n) { const j = i + d; if (sel.has(l[i].id) && l[j] && !sel.has(l[j].id)) [l[i], l[j]] = [l[j], l[i]]; } put(l); $(".on", grid)?.scrollIntoView({ block: "nearest" }); };
  /** The papers can be reached with one Tab. Called after each new drawing. */
  const stop = () => { const n = node(at) || grid.children[Math.min(ix, grid.children.length - 1)]; if (n) tab(n); };
  const tab = (n) => { for (const x of grid.children) if (x.tabIndex === 0 && x !== n) x.tabIndex = -1; n.tabIndex = 0; at = n.dataset.id; ix = [...grid.children].indexOf(n); };
  grid.addEventListener("focusin", (e) => { if (e.target.parentNode === grid) tab(e.target); });

  function tap(p, through) {
    if (lift) end(); const l = all(), i = l.indexOf(p);
    if (through && last >= 0) { for (let k = Math.min(last, i); k <= Math.max(last, i); k++) if (l[k] && (k === i || !l[k].auto)) sel.add(l[k].id); } else sel.has(p.id) ? sel.delete(p.id) : sel.add(p.id); last = i; mark();
  }
  /* Keys. lift: what was there before the paper was picked up. Moves in between are one step for Undo. */
  const moved = () => order(lift.was.list) !== order(all());
  const pick = (p) => { sel.add(p.id); lift = { was: snap() }; mark(); const n = held().length; hear(`${n > 1 ? `${plural(n, word)} picked up` : `Picked up, ${where(p.id)}`}. Arrow keys move ${n > 1 ? "them" : "it"}, Space puts ${n > 1 ? "them" : "it"} down, Escape cancels.`); };
  /** The hand lets go of the keys. The papers stay picked, for the buttons in the bar. */
  const end = () => { const m = moved(); if (m) keep(lift.was); lift = null; return m; };
  const drop = (p) => { const m = end(); sel.clear(); mark(); hear(m ? `Put down at ${where(p.id)}.` : "Put down where it was."); };
  const cancel = (p) => { const { was } = lift; lift = null; sel.clear(); back(was); node(p.id)?.focus(); hear(`Cancelled. ${say(p)} is at ${where(p.id)}.`); };
  grid.addEventListener("focusout", () => setTimeout(() => { if (lift && !grid.contains(document.activeElement)) { end(); mark(); } }));
  /** From place i of n, d places on. A row further than the last one is no place, but a short last row is. */
  const from = (i, d, n, w) => { const to = i + d; if (Math.abs(d) === 1 || Math.abs(d) >= n) return Math.max(0, Math.min(n - 1, to)); return to < 0 ? i : to < n ? to : Math.floor(i / w) < Math.floor((n - 1) / w) ? n - 1 : i; };
  function shift(p, d, w) {
    const l = real(), h = held(), rest = l.filter((x) => !h.includes(x)), a = l.indexOf(h[0]), to = from(a, d, rest.length + 1, w), r = [...rest.slice(0, to), ...h, ...rest.slice(to)];
    if (order(r) === order(l)) return hear(d < 0 ? "Already at the start." : "Already at the end."); put(r); node(p.id)?.focus(); hear(`${h.length > 1 ? plural(h.length, word) : say(p)} moved to ${where(h[0].id)}.`);
  }
  grid.addEventListener("keydown", (e) => {
    const l = all(), p = e.target.parentNode === grid && l.find((x) => x.id === e.target.dataset.id); if (!p || e.ctrlKey || e.metaKey || e.altKey) return;
    const k = grid.children, y = k[0].offsetTop, f = [...k].findIndex((n) => n.offsetTop > y + 4), w = f < 0 ? l.length : f, r = getComputedStyle(grid).direction === "rtl" ? -1 : 1, d = { ArrowLeft: -r, ArrowRight: r, ArrowUp: -w, ArrowDown: w, Home: -l.length, End: l.length }[e.key];
    if (d) { e.preventDefault(); if (lift) shift(p, d, w); else k[from(l.indexOf(p), d, l.length, w)].focus(); }
    else if (e.key === " " || e.key === "Enter") { e.preventDefault(); if (e.repeat) return; if (lift) drop(p); else if (e.key === "Enter" || e.shiftKey || p.auto) tap(p, e.shiftKey); else pick(p); }
    else if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); if (lift) end(); if (!sel.size) sel.add(p.id); del(); }
    else if (e.key === "Escape" && (lift || sel.size)) { e.preventDefault(); if (lift) cancel(p); else { sel.clear(); mark(); } }
  });

  if (tile) { tile.ondragover = (e) => { if (drag) { e.preventDefault(); aim(tile); } }; tile.ondrop = (e) => { if (drag) { e.preventDefault(); e.stopPropagation(); place(drag); } }; }
  /** Makes one paper answer to mouse and finger. */
  function bind(li, p) {
    li.tabIndex = -1; li.onclick = (e) => tap(p, e.shiftKey);
    li.ondragover = (e) => { if (drag) { e.preventDefault(); aim(li); } }; li.ondrop = (e) => { if (!drag) return; e.preventDefault(); e.stopPropagation(); place(drag, p); }; if (p.auto) return;
    li.ondragstart = (e) => { if (lift) end(); drag = sel.has(p.id) ? held() : [p]; e.dataTransfer.effectAllowed = "move"; e.dataTransfer.setData("text/plain", ""); }; li.ondragend = () => { drag = null; aim(); };
    touch(li, p);
  }
  /** Touch: press and hold, then drag. */
  function touch(li, p) {
    let t, on = false;
    li.addEventListener("touchstart", () => { t = setTimeout(() => { on = true; li.style.opacity = 0.5; navigator.vibrate?.(15); }, 350); }, { passive: true });
    li.addEventListener("touchmove", (e) => { if (!on) return clearTimeout(t); e.preventDefault(); const q = e.touches[0], o = document.elementFromPoint(q.clientX, q.clientY)?.closest(".thumbs li, .addp"); aim(o !== li && scope.contains(o) && o); if (q.clientY < 90) scrollBy(0, -14); else if (q.clientY > foot() - 40) scrollBy(0, 14); }, { passive: false });
    const end = () => { clearTimeout(t); if (!on) return; on = false; li.style.opacity = ""; const o = $(".to", scope); aim(); if (o) place(sel.has(p.id) ? held() : [p], all().find((x) => x.id === o.dataset.id)); };
    li.addEventListener("touchend", (e) => { if (on) e.preventDefault(); end(); }); li.addEventListener("touchcancel", end);
    li.addEventListener("contextmenu", (e) => { if (matchMedia("(pointer:coarse)").matches) e.preventDefault(); });
  }
  return { bind, stop, step, held, real };
}
