// "Put in order": the papers on the desk as a list for sorting, with a handle to drag and arrow buttons. Every change counts at once. home.js keeps the papers and draws the rest of the desk. Look: stack.css.
// p: a paper of home.js: {key, f, k, t: time of the file, pic}
import { el, size } from "./core.js";

const KEY = "pb-order";
/* ---------- The order, remembered beside the papers: [[key, time of the file]] ---------- */
const load = () => { try { const v = JSON.parse(localStorage[KEY] || "[]"); return Array.isArray(v) ? v.filter((x) => Array.isArray(x) && typeof x[0] === "string") : []; } catch { return []; } };
export function note(ps) { try { if (ps.length) localStorage[KEY] = JSON.stringify(ps.map((p) => [p.key, p.t || 0])); else localStorage.removeItem(KEY); } catch { /* not remembered */ } }
/** The papers as last put in order, in this tab or another. New ones go to the end. One that only this tab has stays behind the paper before it. */
export function arrange(ps) {
  const l = load(), at = new Map(l.map(([k], i) => [k, i])), known = [], out = []; for (const p of ps) { const x = l[at.get(p.key)]; if (x && !p.t) p.t = +x[1] || 0; }
  for (const p of ps) if (at.has(p.key)) known.push(p); known.sort((a, b) => at.get(a.key) - at.get(b.key)); out.push(...known);
  ps.forEach((p, i) => { if (at.has(p.key)) return; const j = p.st !== "kept" && i ? out.indexOf(ps[i - 1]) : p.st !== "kept" ? -1 : out.length - 1; out.splice(j + 1, 0, p); }); return out;
}
const names = new Intl.Collator(undefined, { numeric: true, sensitivity: "base" }), byName = (a, b) => names.compare(a.f.name, b.f.name);
export const sorts = { name: (ps) => [...ps].sort(byName), time: (ps) => [...ps].sort((a, b) => (a.t || Infinity) - (b.t || Infinity) || byName(a, b)) };

/* ---------- The list for sorting ---------- */
/** k: {ul, papers(): the list as it is, set(list): a new order that counts at once, done(), undo(text, run), name(text): shortened in the middle} */
export function stack(k) {
  const live = el("p.vh", { role: "status" }), hint = el("p.small", { hidden: true }, "By the time saved in the file. It can differ from when the photo was taken.");
  const quick = (t, how) => el("button.btn.ghost.small", { type: "button", onclick: () => {
    const was = k.papers(), l = sorts[how](was); hint.hidden = how !== "time"; stopDrag?.(); if (l.every((p, i) => p === was[i])) return k.undo(`They are in order ${t.toLowerCase()} already.`);
    k.set(l); draw(); k.undo(`In order ${t.toLowerCase()}.`, () => { const now = k.papers(); k.set([...was.filter((p) => now.includes(p)), ...now.filter((p) => !was.includes(p))]); draw(); });
  } }, t);
  const top = el("div.ds-top", {}, quick("By name", "name"), quick("By time", "time"), hint, live), end = el("div.ds-end", {}, el("button.btn", { type: "button", onclick: () => k.done() }, "Done"));
  const say = (p, l) => { live.textContent = `${p.f.name}, ${l.indexOf(p) + 1} of ${l.length}`; };
  let last = null; // the paper that was moved last: only its row shows "To the top". Any other row shows it while the focus is in it
  /** The focus stays on the part of the row that was used: 0 the handle, 1 up, 2 down. */
  function go(p, to, part) {
    const l = [...k.papers()], i = l.indexOf(p); to = Math.max(0, Math.min(l.length - 1, to)); if (i < 0) return; last = p;
    if (to !== i) { l.splice(i, 1); l.splice(to, 0, p); k.set(l); draw(); hint.hidden = true; } const li = k.ul.children[to]; (part ? li.querySelectorAll(".ds-ud button")[part - 1] : li.querySelector(".ds-grip")).focus({ preventScroll: true }); show(li); say(p, l);
  }
  const bar = () => { const b = document.querySelector(".botbar"), r = b?.getBoundingClientRect(); return r?.height && r.top < innerHeight ? r.height : 0; };
  const show = (li) => { const u = k.ul.getBoundingClientRect(), q = li.getBoundingClientRect(); if (q.top < u.top) k.ul.scrollTop -= u.top - q.top; else if (q.bottom > u.bottom) k.ul.scrollTop += q.bottom - u.bottom; const r = li.getBoundingClientRect(), low = innerHeight - bar() - 8; if (r.top < 8) scrollBy({ top: r.top - 60, behavior: "instant" }); else if (r.bottom > low) scrollBy({ top: r.bottom - low, behavior: "instant" }); };
  function draw() {
    const l = k.papers(), n = l.length, was = k.ul.scrollTop;
    k.ul.replaceChildren(...l.map((p, i) => {
      const nm = p.f.name, off = (b) => (b ? "true" : null), arrow = (t, part, to, stop) => el("button.ib", { type: "button", "aria-label": `${t} ${nm}`, "aria-disabled": off(stop), onclick: () => !stop && go(p, to, part) }, part === 1 ? "↑" : "↓");
      const grip = el("button.ds-grip", { type: "button", "aria-label": `Move ${nm}, ${i + 1} of ${n}. Use the arrow keys`, onpointerdown: (e) => drag(e, p, i), onkeydown: (e) => { const to = { ArrowUp: i - 1, ArrowDown: i + 1, Home: 0, End: n - 1 }[e.key]; if (to == null || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); go(p, to, 0); } }, el("i", { "aria-hidden": "true" }));
      return el("li.ds-li" + (p.off ? ".ds-off" : "") + (p === last ? ".ds-last" : ""), {}, grip, el("b.ds-n", { "aria-hidden": "true" }, String(i + 1)), p.pic, el("div.ds-mid", {}, el("span", {}, k.name(nm), el("small", {}, p.off ? size(p.f.size) + ", not ticked" : size(p.f.size))), n > 5 && i > 1 && el("button.lnk.ds-up", { type: "button", "aria-label": `To the top: ${nm}`, onclick: () => go(p, 0, 0) }, "To the top")), el("div.ds-ud", {}, arrow("Up:", 1, i - 1, !i), arrow("Down:", 2, i + 1, i === n - 1)));
    })); k.ul.scrollTop = was;
  }
  const pos = () => scrollY + k.ul.scrollTop;
  /* Dragging by the handle. The rows make room, and the list changes when the finger is lifted. Near its edge the list moves along, and the page where the list goes on beyond the screen. */
  let stopDrag = null;
  function drag(e, p, i) {
    if (e.button || stopDrag) return; e.preventDefault(); const grip = e.currentTarget; grip.focus({ preventScroll: true }); const id = e.pointerId, lis = [...k.ul.children], li = lis[i], at = lis.map((x) => { const r = x.getBoundingClientRect(); return { y: r.top + pos(), h: r.height }; }), end = at.at(-1), nums = lis.map((x) => x.querySelector(".ds-n"));
    let y = e.clientY, to = i, raf = 0, moved = false; const from = y + pos(); try { grip.setPointerCapture(id); } catch { /* lifted already */ }
    const place = () => {
      const d = Math.max(at[0].y - at[i].y, Math.min(end.y + end.h - at[i].h - at[i].y, y + pos() - from)); if (!moved && Math.abs(d) < 4) return; if (!moved) { moved = true; li.classList.add("ds-on"); k.ul.classList.add("ds-drag"); }
      const mid = at[i].y + at[i].h / 2 + d; to = at.filter((r, j) => j !== i && r.y + r.h / 2 < mid + (j > i ? at[i].h / 2 : -at[i].h / 2)).length;
      lis.forEach((x, j) => { x.style.transform = j === i ? `translateY(${d}px)` : j > i && j <= to ? `translateY(${-at[i].h}px)` : j < i && j >= to ? `translateY(${at[i].h}px)` : ""; nums[j].textContent = 1 + (j === i ? to : j > i && j <= to ? j - 1 : j < i && j >= to ? j + 1 : j); });
    };
    const roll = () => {
      const r = k.ul.getBoundingClientRect(), up = Math.max(r.top, 0), low = Math.min(r.bottom, innerHeight - bar()), v = Math.max(-14, Math.min(14, y < up + 50 ? (y - up - 50) / 3 : y > low - 50 ? (y - low + 50) / 3 : 0)), was = pos();
      if (moved && v) { const t = k.ul.scrollTop; k.ul.scrollTop += v; if (k.ul.scrollTop === t && (v < 0 ? r.top < 0 : r.bottom > innerHeight - bar())) scrollBy({ top: v, behavior: "instant" }); if (pos() !== was) place(); }
      raf = requestAnimationFrame(roll);
    };
    const move = (v) => { if (v.pointerId === id) { y = v.clientY; place(); } }, up = (v) => v.pointerId === id && over(v.type === "pointerup"), esc = (v) => { if (v.key === "Escape") { v.preventDefault(); v.stopPropagation(); over(false); } };
    const over = (ok) => { stopDrag = null; cancelAnimationFrame(raf); for (const [t, f] of ev) removeEventListener(t, f, true); k.ul.classList.remove("ds-drag"); li.classList.remove("ds-on"); lis.forEach((x, j) => { x.style.transform = ""; nums[j].textContent = j + 1; }); if (li.isConnected) go(p, ok && moved ? to : i, 0); };
    const ev = [["pointermove", move], ["pointerup", up], ["pointercancel", up], ["keydown", esc]]; for (const [t, f] of ev) addEventListener(t, f, true);
    stopDrag = () => over(false); raf = requestAnimationFrame(roll);
  }
  return { top, end, draw() { stopDrag?.(); draw(); }, begin() { last = null; k.ul.scrollTop = 0; } };
}
