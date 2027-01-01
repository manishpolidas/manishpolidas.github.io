// "About 2 minutes left" on the progress line of a long job. ui.js loads this when a job has lasted three seconds. Look: time-left.css.
// The first half only counts: it is told each step and the time, and knows nothing of the page. No number is better than a wrong one.
const FIRST = 5000, LEAST = 10, EVERY = 5000, HOLD = 10000, GAP = 30000, LAST = 8, SHORT = 1500;
/** Seconds in words. */
export function inWords(s) {
  if (s < 5) return "Nearly done"; if (s < 45) return `About ${Math.max(10, Math.round(s / 10) * 10)} seconds left`; if (s <= 60) return "Less than a minute left";
  const m = Math.round(s / 60); return m < 2 ? "About 1 minute left" : m < 10 ? `About ${m} minutes left` : s <= 3720 ? `About ${Math.round(s / 300) * 5} minutes left` : "More than an hour left";
}
/** Milliseconds for the whole share, from the middle of the last steps: one heavy page does not count, half of them do. */
function speed(l) { const a = [...l].sort((x, y) => x.t / x.p - y.t / y.p), c = a.length < 3 ? 0 : Math.round(a.length / 4) || 1, k = a.slice(c, a.length - c); return k.reduce((s, x) => s + x.t, 0) / k.reduce((s, x) => s + x.p, 0); }
/** Very short steps are put together, so that the last eight always cover some seconds. */
function keep(l, t, p) { const e = l.at(-1); if (e && e.t < SHORT) { e.t += t; e.p += p; } else { l.push({ t, p }); if (l.length > LAST) l.shift(); } }
/** step(now, share 0..1, words, was the page hidden, share at the end of this file when known) at each word of progress; look(now, hidden) gives {text, say: speak it}. Times in ms. */
export function guess() {
  let from = null, at = 0, p = 0, words = "", kinds, now = null, files, file, n, backs = 0, mute = false; // kinds: "Reading" -> its last steps; file: the one of several that is being done
  let shown = null, text = "", changed = -1e9, up = null, first = 0, half = false, last = 1e9;
  const forget = () => { kinds = new Map(); now = null; files = []; file = null; n = 0; shown = up = null; }; forget();
  function step(t, share, say, hid, stop) {
    from ??= t; const was = p, gap = t - at; p = Math.min(1, Math.max(0, share || 0)); words = say || words; const seen = at; at = t;
    // Tries end when one is good enough, and the steps of a workflow have speeds of their own and start again for each file: their share says nothing about time.
    if (/^Paused/.test(words)) return forget(); // a pause is no time of work
    if (/(^|: )Try \d|^Step \d+, /.test(words)) mute = true; if (mute) return;
    if (seen && was - p > 0.03) { forget(); if (was - p > 0.25 || ++backs > 1) mute = true; } else if (p - was > 0.255 || (hid && seen && gap > GAP)) forget();
    const f = /\bfile ([\d.,]+) of ([\d.,]+)/i.exec(words), key = words.replace(/^File [\d.,]+ of [\d.,]+: /, "").replace(/ *\([^)]*\)/g, ""), kind = key.split(/[\s:,…]/)[0].replace(/\d+/g, "#");
    let k = kinds.get(kind); const wait = /^(Getting|Working|Opening|Starting|Loading|Downloading)$/.test(kind);
    if (!k) kinds.set(kind, (k = { l: [], n: 0, t, p, key, dp: 0, wait })); else if (p > k.p && (key !== k.key || (!/\d/.test(key) && p - k.p >= 0.04))) { if (!wait) { keep(k.l, t - k.t, p - k.p); k.n++; n++; } Object.assign(k, { dp: p - k.p, t, p, key }); } else if (key !== k.key) k.key = key;
    if (f && f[1] !== file?.no) {
      const of = +f[2].replace(/\D/g, ""), c = +f[1].replace(/\D/g, "") / of; if (file && p > file.p) { files.push({ t: t - file.t, p: p - file.p }); if (files.length > LAST) files.shift(); if (!k.n) n++; }
      file = { no: f[1], t, p, end: stop || (p < c && p > c - 1 / of - 0.03 ? c : Math.min(1, p + 1 / of)) }; kinds = new Map([[kind, (k = { l: [], n: 0, t, p, key, dp: 0, wait })]]); // the pages of another file are another share of the job
    }
    now = k;
  }
  /** Seconds left, or null when that cannot be said. */
  function left(t, hid) {
    if (!now || n < 3) return null; const own = now.n > (files.length ? 1 : 2) ? speed(now.l) : 0, all = files.length ? speed(files) : own; if (!own && !files.length) return null;
    const v = own || all, m = own ? now : file, end = file ? Math.max(m.p, file.end) : 1, typical = (own ? now.dp : end - m.p) * v, idle = t - at; if (idle > GAP && (hid || idle > 4 * typical)) return null; if (!own && t - m.t > typical) return null; // this file is larger than those before
    return Math.max(p < 0.8 ? 5000 : 0, (end - m.p) * v - Math.min(t - m.t, typical) + (1 - end) * all) / 1000; // "Nearly done" is for the end only
  }
  function look(t, hid) {
    let s = mute || from == null || t - from < FIRST ? null : left(t, hid), say = false; if (s != null) last = s; else if (last < 60 && first && !mute && p >= 0.9) s = 0;
    if (s == null || (shown == null && s < LEAST && !(first && s < 5))) { shown = up = null; text = ""; return { text, say }; }
    const put = (w) => { shown = s; up = null; if (w === text) return; text = w; changed = t; if (!first) { first = s; say = true; } else if (!half && s <= first / 2) half = say = true; };
    const w = inWords(s);
    if (shown == null) put(w); else if (s <= shown) { up = null; if (t - changed >= EVERY && w !== inWords(shown)) put(w); } else if (s >= shown * 1.33 && w !== inWords(shown)) { up ??= t; if (t - up >= HOLD && t - changed >= EVERY) put("Slower than expected, " + w[0].toLowerCase() + w.slice(1)); } else up = null;
    return { text, say };
  }
  return { step, look };
}

/* ---------- On the page ---------- */
let turned = -1; // when the page was last hidden or shown again
if (typeof document !== "undefined") document.addEventListener("visibilitychange", () => { turned = performance.now(); });
/** The line for one job, under its words. log: the steps so far. Gives {step, off: gone at once but its room stays, end}. */
export function line(box, txt, log) {
  const g = guess(), row = document.createElement("span"), voice = document.createElement("span"); let at = 0, dead = false; row.className = "tl"; row.setAttribute("aria-live", "off"); voice.className = "vh";
  const hid = () => document.hidden || turned > at, step = (t, p, s, end, h = hid()) => { g.step(t, p, s, h, end); at = t; }; for (const [t, p, s, end] of log) step(t, p, s, end, true);
  const tick = () => {
    if (dead || box.hidden) return; if (!box.isConnected) return off(); const { text, say } = g.look(performance.now(), hid()); voice.textContent = say ? text : "";
    if (text && !row.isConnected) { txt.after(row, voice); box.classList.add("tl-on"); box.setAttribute("aria-atomic", "false"); } // from here on only what changes is spoken, not the whole line
    if (row.textContent !== text) row.textContent = text;
  };
  const clock = setInterval(tick, 1000);
  const off = () => { dead = true; clearInterval(clock); row.textContent = voice.textContent = ""; };
  return { step, off, end() { off(); row.remove(); voice.remove(); box.classList.remove("tl-on"); box.removeAttribute("aria-atomic"); } };
}
