// The stop button of a long job, and what it takes to end the work. ui.js starts and ends a job around its progress line. Look: stop.css.
// A job ends in three ways at once: its next word of progress throws, whatever it waits for in core.js (page drawing, text reader) is cut off, and the files it opened are closed.
import { L } from "./core.js";

export class Stopped extends Error { constructor() { super("Stopped"); this.name = "Stopped"; } }
const WAIT = 2000, SLOW = 900; // the button shows on jobs over two seconds; a page that needs longer than this to end is named
let job = null; // the newest job that can be stopped
export const inJob = () => !!job;
/** Is a job here being stopped right now? */
export const stopping = () => !!job?.off;
/** Throws when the job is being stopped. For loops that say nothing about their progress. */
export const check = () => { if (job?.off) throw new Stopped(); };
/** Runs fn when the job is stopped. Without a job it does nothing. Gives a function that takes it back. */
export function onStop(fn) { const j = job; if (!j) return () => {}; if (j.off) fn(); else j.fns.add(fn); return () => j.fns.delete(fn); }
/** Waits for p, but not beyond a stop: then kill(value of p, once there is one) and Stopped. */
export function until(p, kill, late) {
  if (!job) return p;
  return new Promise((r, no) => { let gone = false; const back = onStop(() => { gone = true; try { kill?.(); } catch (e) { console.warn(e); } no(new Stopped()); }); p.then((v) => { back(); if (gone) late?.(v); else r(v); }, (e) => { back(); no(e); }); });
}
/* pdf-lib reads and writes in small turns but cannot be told to end. While a job stops, the few calls each turn needs refuse to go on, so the turn that comes next is the last. */
const CALLS = { PDFContext: ["assign", "lookup", "nextRef", "register", "enumerateIndirectObjects"], PDFRef: ["sizeInBytes"], PDFDict: ["copyBytesInto"], PDFParser: ["tryToParseInvalidIndirectObject"] }; let held = null;
function hold() { if (!L.pdf || held) return; held = Object.entries(CALLS).flatMap(([c, ks]) => ks.map((k) => [L.pdf[c].prototype, k, L.pdf[c].prototype[k]])); for (const [o, k] of held) o[k] = () => { throw new Stopped(); }; }
function release() { if (!held) return; for (const [o, k, f] of held) o[k] = f; held = null; }

let hit = null, hitAt = 0; // the button pressed last: it starts the job, and is often switched off before the job says its first word
document.addEventListener("click", (e) => { hit = e.target.closest?.("button"); hitAt = Date.now(); }, true);
const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };
/** Stop button for a progress line. Gives {on, off, start, end, focus} and calls pressed(), when set, at the press; box: the line, txt: its words, slow: said when a step cannot be cut short. */
export function stopper(box, txt, slow = "Stopping after this page.") {
  const b = el("button", "btn ghost st-b", "Stop"), side = el("span", "st-at"); b.type = "button"; b.disabled = true; side.setAttribute("aria-live", "off"); side.append(b);
  let me = null, t = 0, from = null;
  const press = () => {
    if (!me || me.off) return; me.off = true; b.disabled = true; api.pressed?.(); txt.textContent = "Stopping…"; clearTimeout(t); t = setTimeout(() => { if (me?.off) txt.textContent = slow; }, SLOW);
    const fns = [...me.fns]; me.fns.clear(); for (const f of fns) try { f(); } catch (e) { console.warn(e); } hold();
  };
  const key = (e) => { if (e.key !== "Escape" || e.defaultPrevented || e.isComposing || !box.classList.contains("st-on") || document.querySelector("dialog[open]")) return; e.preventDefault(); press(); };
  b.onclick = press;
  const api = {
    get on() { return !!me; }, get off() { return !!me?.off; },
    start() {
      if (me) return; me = job = { off: false, fns: new Set() }; from = Date.now() - hitAt < 1000 && hit !== b ? hit : null; b.disabled = true; box.append(side); box.classList.add("st-run");
      t = setTimeout(() => { if (!me || !box.isConnected) return; b.disabled = false; box.classList.add("st-on"); }, WAIT); document.addEventListener("keydown", key);
    },
    /** The job is over. True when it was stopped. */
    end() {
      if (!me) return false; const off = me.off; clearTimeout(t); document.removeEventListener("keydown", key); if (job === me) job = null; if (off || !job) release(); me.fns.clear(); me = null; b.disabled = true; side.remove(); box.classList.remove("st-run", "st-on");
      return off;
    },
    /** Back to the button that started the job, as soon as it can be pressed again. */
    focus() {
      const a = document.activeElement; if (a && a !== b && a.matches("input,select,textarea,[contenteditable]")) return;
      const main = ".btn:not(.ghost):not(.st-b)", to = from?.isConnected ? from : (!from && box.querySelector(".st-more .btn")) || box.closest(".run,.dock")?.querySelector(main) || box.closest(".step,.plate")?.querySelector(main); let n = 0;
      const go = () => { if (!to) return; if (to.disabled || to.closest("[inert]")) { if (n++ < 60) requestAnimationFrame(go); } else if (!document.activeElement || document.activeElement === document.body || document.activeElement === a) to.focus({ preventScroll: true }); }; requestAnimationFrame(go);
    },
  }; return api;
}
