// Keeps the screen on while a job runs or the camera is open, then lets the device sleep again. Asked for by meter() in ui.js and by any camera on the page.
const jobs = new Map(); let lock = null, asking = null, clock = 0;
const LONG = 10000, SLOW = 30000, STALE = 3e5; // the line shows on jobs over ten seconds; a job that has said nothing for five minutes no longer holds the screen
const filming = () => [...document.querySelectorAll("video")].some((v) => v.srcObject?.active && !v.paused);
const wanted = () => jobs.size > 0 || filming();
async function ask() {
  if (lock || asking || document.hidden || !navigator.wakeLock) return;
  try { asking = navigator.wakeLock.request("screen"); const l = await asking; if (!wanted()) return void l.release(); lock = l; l.addEventListener("release", () => { if (lock === l) lock = null; }); } catch { /* low battery or not allowed: the line says to keep the screen on */ } finally { asking = null; }
}
function rest() { if (wanted()) return; clearInterval(clock); clock = 0; const l = lock; lock = null; l?.release().catch(() => {}); }
function tick() {
  const now = Date.now();
  for (const [box, j] of jobs) { if (now - j.seen > STALE || !box.isConnected) { stop(box); continue; } if (now - j.from > LONG) { j.line ||= box.appendChild(Object.assign(document.createElement("small"), { className: "awake" })); const t = now - j.seen > SLOW ? "This step is taking long. The page may be large, or the internet slow or gone." : lock ? "Your screen stays on until this is done." : "Keep this page open and the screen on."; if (j.line.textContent !== t) j.line.textContent = t; } }
  if (wanted()) ask(); else rest();
}
const run = () => { clock ||= setInterval(tick, 1000); };
/** A job said how far it is. */
export function work(box) { const j = jobs.get(box); if (j) j.seen = Date.now(); else { jobs.set(box, { from: Date.now(), seen: Date.now(), line: null }); ask(); run(); } }
/** A job ended, well or badly. */
export function stop(box) { const j = jobs.get(box); if (!j) return; jobs.delete(box); j.line?.remove(); rest(); }
if (typeof document !== "undefined") {
  document.addEventListener("visibilitychange", () => { if (!document.hidden && wanted()) ask(); }); // the browser lets go of the screen when the person looks at another app
  // A refresh, Back or a link would throw away a job that already took a while, so the browser asks first. A tool inside a ZIP is watched by the page around it.
  if (window === top) addEventListener("beforeunload", (e) => { const now = Date.now(); if ([...jobs].some(([box, j]) => box.isConnected && now - j.from > LONG && now - j.seen < STALE)) { e.preventDefault(); e.returnValue = ""; } });
  document.addEventListener("playing", (e) => { if (e.target.srcObject) { ask(); run(); } }, true);
}
