// Practise a paper with a clock: the person's own PDF above, a clock and an answer bar below, then checking against a key, by tapping or by eye. Look: timed.css.
// The clock counts to an end time. Date and the browser's own counter are compared, so a changed device clock is noticed. Answers and times are kept in this browser, the paper is not: it is known again by its size and content.
// A tap moves on by itself, so for half a second after every change of question or screen no tap counts: a double tap must never answer what was not seen.
import { L, el, openJs, render, out, savePdf, drawLine, stem, plural, UserError } from "./core.js";
import { dropzone, fields, meter, dialog, results, busy, toast } from "./ui.js";
import { readKey } from "./bubble.js";
import { work, stop } from "./awake.js";
import { dayWay } from "./langs.js";

const KEY = "pb-timed", MOST = 300, WAIT = 500, MIN = 60000, { min, max, round, ceil, floor, abs } = Math;
const SIGNS = { A: [..."ABCDEF"], 1: [..."123456"], H: ["क", "ख", "ग", "घ", "ङ", "च"] }, FLAG = "⚑", RTL = /[\u0590-\u08ff]/;
const flat = (s) => String(s ?? "").normalize("NFC").replace(/[\u0966-\u096f]/g, (d) => d.charCodeAt(0) - 0x966).replace(/[\u0660-\u0669]/g, (d) => d.charCodeAt(0) - 0x660).replace(/[\u06f0-\u06f9]/g, (d) => d.charCodeAt(0) - 0x6f0).replace(/[\u2212\u2013\u2014]/g, "-").replace(/[\s\u00a0]+/g, " ").trim();
const btn = (label, onclick, cls = ".ghost", at = {}) => el("button.btn" + cls, { type: "button", onclick, ...at }, label), P = (t, cls = "") => el("p" + cls, {}, t);
const span = (ms) => { const m = round(max(0, ms) / MIN), h = floor(m / 60); return m < 1 ? "less than a minute" : h ? `${h} h${m % 60 ? ` ${m % 60} min` : ""}` : plural(m, "minute"); };
const face = (ms) => { const s = max(0, ceil(ms / 1000)), p = (n) => String(n).padStart(2, "0"); return s >= 3600 ? `${floor(s / 3600)}:${p(floor(s / 60) % 60)}:${p(s % 60)}` : `${floor(s / 60)}:${p(s % 60)}`; };
const some = (l, k = 8) => (l.length > k ? `${l.slice(0, k).join(", ")} and ${l.length - k} more` : l.length > 1 ? `${l.slice(0, -1).join(", ")} and ${l.at(-1)}` : String(l[0] ?? ""));
const tidy = (n) => String(round(n * 100) / 100).replace("-", "−");

/* ---------- The questions of a paper, and the key ---------- */
/** The parts, each with the number it begins with, as readKey() wants them. */
const partsOf = (S) => (S.parts?.length ? S.parts.map((n, i) => ({ name: `Part ${i + 1}`, n, first: 1 })) : [{ name: "", n: S.n, first: S.first || 1 }]);
const names = (S) => partsOf(S).flatMap((p) => Array.from({ length: p.n }, (_, i) => ({ no: p.first + i, part: p.name, say: (p.name ? p.name + ", " : "") + (p.first + i) })));
const signs = (S) => (S.kind === "own" ? S.own : (SIGNS[S.kind] || []).slice(0, S.c)), picks = (S) => S.kind !== "num" && S.kind !== "paper";
const ALL = /^(\*|all|bonus|everybody|withdrawn|dropped|cancelled)$/i;

/** Text of a key -> {key: for each question null, "*" (everybody gets it), a list of choices, or the number as text; bad: places not understood; extra: numbers this paper does not have; over: more answers than questions}. */
export function readAnswers(text, S) {
  const ps = partsOf(S), nos = names(S).map((x) => x.no), key = Array(nos.length).fill(null), bad = new Set(), extra = [], list = signs(S), res = { key, bad, extra, over: 0 };
  const lines = String(text || "").split(/\n/).map(flat).map((l) => (S.kind === "own" ? l : l.replace(/\b(?:Q(?:ues(?:tion)?)?|Ans(?:wer)?)\b\.? ?(?:No\.? ?)?(?=\d)|\bQ(?=\d)/gi, ""))).filter(Boolean), t = lines.join("\n"); if (!t) return res;
  if (SIGNS[S.kind] && !t.includes("*")) { const r = readKey(t, ps, S.c, S.kind); if (!r.bad) { r.ans.forEach((v, i) => { if (v >= 0) key[i] = [v]; }); return res; } } // a clean key; the rest is for keys with a slip in them
  let last = -1; const seen = new Set();
  const put = (no, v) => { let at = nos.indexOf(no, last + 1); if (at < 0) at = nos.findIndex((n, k) => n === no && !seen.has(k)); if (at < 0) { at = nos.indexOf(no); if (at < 0) return void extra.push(no); if (v === undefined || JSON.stringify(v) !== JSON.stringify(key[at])) { bad.add(at); key[at] = null; } return; } seen.add(at); last = at; if (v === undefined) bad.add(at); else key[at] = v; }; // twice with two answers: not clear
  const row = (l) => { l.length > nos.length ? (res.over = l.length) : l.forEach((v, i) => (v === undefined ? bad.add(i) : (key[i] = v))); return res; };
  if (S.kind === "num") {
    const ls = lines.flatMap((l) => l.split(";")).map((l) => l.trim()).filter(Boolean), ms = ls.map((l) => l.match(/^\(?(\d{1,3})(?:\)?\s*[):=]\s*|\.\s+|\s+|,\s+)(.*)$/)), val = (s) => (ALL.test(s) ? "*" : !s || s === "-" ? null : s.split(/ or |\|/i).every((k) => numbers(k).length || between(k)) ? s : undefined);
    if (ms.some(Boolean)) { ls.forEach((l, i) => { if (ms[i]) put(+ms[i][1], val(ms[i][2].trim())); else extra.push(`“${l.slice(0, 20)}”`); }); return res; }
    return row(ls.map(val));
  }
  const one = (c) => { const i = list.findIndex((s) => s.toLowerCase() === c.toLowerCase()); return i >= 0 ? i : S.kind === "H" ? SIGNS.A.slice(0, S.c).indexOf(c.toUpperCase()) : -1; }, short = list.every((s) => [...s].length === 1);
  const read = (s) => { s = s.replace(/^[\s.):=(\-,]+|[\s),;|.(]+$/g, ""); if (!s) return null; if (ALL.test(s)) return "*"; const l = []; for (const w of s.split(/[\s,/&+|;()]+|\bor\b|\band\b/).filter(Boolean)) { const i = one(w), many = short && [...w].length <= list.length ? [...w].map(one) : [-1]; if (i >= 0) l.push(i); else if (many.every((x) => x >= 0) && new Set(many).size === many.length) l.push(...many); else return undefined; } return [...new Set(l)].sort(); };
  const got = S.kind === "1" ? (lines.every((l) => /^\(?\d{1,3}\)?[\s.):=,\-]+\S/.test(l)) && lines.length > 1 ? lines.map((l) => l.match(/^\(?(\d{1,3})\)?[\s.):=,\-]+(.*)$/)) : [...t.matchAll(/(\d{1,3})\s*[.):=\-]+\s*\(?([^.):=\-]*?)\)?(?=[\s,;|]*\d{1,3}\s*[.):=\-]|$)/g)]) : [...t.matchAll(/(\d{1,3})([^\d]*)/g)];
  if (got.length) { for (const m of got) put(+m[1], read(m[2])); return res; }
  return row((short ? [...t.replace(/[\s,;|/.]+/g, "")] : t.split(/[\s,;|/]+/)).map((c) => (c === "*" ? "*" : c === "-" || c === "_" ? null : one(c) >= 0 ? [one(c)] : undefined)));
}
/** What a typed number can mean: 1,5 is one and a half, 1,250 may be either, 3/4 is a fraction. */
function numbers(s) {
  s = flat(s).replace(/ /g, ""); const f = s.match(/^([+-]?\d+)\/(\d+)$/); if (f) return +f[2] ? [+f[1] / +f[2]] : []; const l = [];
  if (/^[+-]?(\d+\.?\d*|\.\d+)$/.test(s)) l.push(+s); if (/^[+-]?\d*,\d+$/.test(s)) l.push(+s.replace(",", ".")); if (/^[+-]?\d{1,3}(,\d{2,3})*,\d{3}(\.\d+)?$/.test(s)) l.push(+s.replace(/,/g, "")); return l;
}
const between = (s) => { const m = flat(s).match(/^(.+?) to (.+)$/i), a = m && numbers(m[1])[0], b = m && numbers(m[2])[0]; return a != null && b != null && [min(a, b), max(a, b)]; };
const near = (a, b) => abs(a - b) <= 1e-9 * max(1, abs(a), abs(b));
function sameNumber(mine, key) { const a = numbers(mine); return flat(key).split(/ or |\|/i).some((k) => { const r = between(k); return r ? a.some((x) => x >= r[0] && x <= r[1]) : k.trim() && (flat(k) === flat(mine) || numbers(k).some((x) => a.some((y) => near(x, y)))); }); }
const points = (s) => { const t = flat(s).replace(/ /g, ""), v = t === "" ? 0 : numbers(t)[0]; if (v == null) throw new UserError(`“${s}” is not a number. Points can be such as 4, −1, 0 or 0.25.`); return v; };

/** r: right, w: wrong, e: empty, n: not counted, because the key has nothing or it was not checked. */
export function mark(S, i) {
  if (S.how === "self") return S.self[i] || "n"; const k = S.key[i], a = S.ans[i]; if (k === "*") return "r"; if (k == null || k.length === 0) return "n"; if (a == null) return "e";
  return (S.kind === "num" ? sameNumber(a, k) : k.includes(a)) ? "r" : "w";
}
export function score(S, ix = S.sub || names(S).map((_, i) => i)) { const [r, w, e] = S.pts.map(points), l = { r: [], w: [], e: [], n: [] }; for (const i of ix) l[mark(S, i)].push(i); return { ...l, all: ix.length, each: [r, w, e], got: l.r.length * r + l.w.length * w + l.e.length * e, most: (ix.length - l.n.length) * r }; }

/* ---------- Looking into the paper, on this device ---------- */
async function lookInto(doc, alive) {
  const lines = [], said = []; let begun = false;
  for (let p = 1; p <= min(doc.numPages, 80); p++) {
    const its = (await (await doc.getPage(p)).getTextContent()).items.filter((i) => i.str?.trim()); if (!alive()) return null; let row = null, end = 0; const text = [];
    for (const i of its) { const x = i.transform[4], y = i.transform[5]; if (row && abs(y - row.y) < 3 && x >= end - 2 && x - end < 25) row.s += (x - end > 1 ? " " : "") + i.str; else text.push((row = { y, s: i.str })); end = x + (i.width || 0); }
    const ls = text.map((r) => flat(r.s)); lines.push(...ls); const all = ls.join(" "), pairs = all.match(/(?:^|\s)\(?\d{1,3}\s*[.):=\-]*\s*\(?[A-Fa-f1-6]\)?(?=[\s,;]|$)/g) || [];
    said.push(p > 1 && (ls.slice(0, 4).some((l) => /^(the )?(answer ?key|answers?|key|solutions?|उत्तर( ?माला| ?कुंजी)?)(?![a-z])[^a-z]{0,12}$/i.test(l) || /answer key/i.test(l)) || (pairs.length >= 10 && pairs.join("").length > all.length * 0.5))); begun ||= !!ls.length;
  }
  const nums = lines.map((l) => +(l.match(/^(?:Q(?:uestion)?\.? ?(?:No\.? ?)?)?\(?(\d{1,3})(?:[.)](?!\d)|:)/i)?.[1] || 0)).filter(Boolean); let n = 0;
  nums.forEach((v, i) => { if (v === n + 1 || (v > n + 1 && v <= n + 3 && n > 2 && nums.indexOf(v + 1, i) > i)) n = v; }); let hide = 0; while (hide < said.length - 1 && said[said.length - 1 - hide]) hide++;
  return { n: n >= 3 && n <= MOST ? n : 0, hide: doc.numPages <= 80 ? hide : 0, text: begun };
}
/** The key on the last pages, as "1 A, 2 C", or "" when it does not read plainly: at least half of the questions have to be there, each with its own number. */
async function keyFrom(doc, S) {
  const got = [], nos = new Set(names(S).map((x) => x.no)), re = S.kind === "1" ? /(?:^|\s)\(?(\d{1,3})\s*[.):=\-]+\s*\(?([1-6])\)?(?=[\s,;]|$)/g : S.kind === "H" ? /(?:^|\s)\(?(\d{1,3})\s*[.):=\-]*\s*\(?([कखगघङचA-Fa-f])\)?(?=[\s,;]|$)/g : /(?:^|\s)\(?(\d{1,3})\s*[.):=\-]*\s*\(?([A-Fa-f])\)?(?=[\s,;]|$)/g;
  for (let p = doc.numPages - S.hide + 1; p <= doc.numPages; p++) for (const m of (await (await doc.getPage(p)).getTextContent()).items.map((i) => (i.str || "") + (i.hasEOL ? "\n" : " ")).join("").matchAll(re)) if (nos.has(+m[1])) got.push([+m[1], m[2].toUpperCase()]);
  return new Set(got.map((g) => g[0])).size * 2 < nos.size ? "" : got.map((g) => g.join(" ")).join(", ");
}
async function sign(file) { const b = new Uint8Array(await file.arrayBuffer()); let h; try { h = [...new Uint8Array(await crypto.subtle.digest("SHA-256", b))].map((x) => x.toString(16).padStart(2, "0")).join(""); } catch { let a = 5381, c = 52711; for (const x of b) { a = (a * 33) ^ x; c = (c * 31) ^ x; } h = `${a >>> 0}-${c >>> 0}`; } return { size: b.length, hash: h, name: file.name }; }

/* ---------- The page ---------- */
function mount(root) {
  let S = null, doc = null, file = null, keeps = true, frozen = false, fresh = 0, shown = 0, timer = 0, ear = null, last = null; const TAB = Math.random().toString(36).slice(2);
  const save = () => { if (!S || frozen) return; S.tab = TAB; try { localStorage.setItem(KEY, JSON.stringify(S)); keeps = true; } catch { keeps = false; } };
  const forget = () => { S = null; try { localStorage.removeItem(KEY); } catch { /* blocked */ } };
  const load = () => { try { const v = JSON.parse(localStorage.getItem(KEY)); return v?.v === 1 && v.file?.hash && Number.isInteger(v.n) && v.n > 0 && v.n <= MOST && v.ans && v.phase ? v : null; } catch { return null; } };
  // Half a second in which a tap that was meant for the screen before does nothing. detail > 1: the device itself calls it a double tap.
  const turned = () => { shown = performance.now(); }, early = (e) => { if (performance.now() - shown < WAIT && e.target.closest("button,summary,input[type=checkbox]") && !e.target.closest(".ofl")) { e.preventDefault(); e.stopPropagation(); } };
  root.addEventListener("click", early, true);
  /** A dialog whose buttons do not take the second half of a double tap. */
  const ask = (...a) => { const v = dialog(...a), d = [...document.querySelectorAll("dialog.dlg")].at(-1), at = performance.now(); d.addEventListener("click", (e) => { if (performance.now() - at < WAIT && e.target.closest("button")) { e.preventDefault(); e.stopPropagation(); } }, true); return v.then((x) => { turned(); return x; }); };
  const top = () => root.scrollIntoView({ block: "start" });

  /* The clock. now() is the device's time, put right by S.skew when that clock was changed while the page ran. */
  const now = () => Date.now() + (S.skew || 0), clocked = () => S.end && !S.free, left = () => (S.paused ? S.end - S.paused : S.end - now());
  function beat() {
    const d = Date.now(), p = performance.now(), run = S?.phase === "run"; if (!S || !clocked() || !run) { last = { d, p }; return; }
    const off = last ? d - last.d - (p - last.p) : 0; last = { d, p };
    if (off < -2000) { S.skew = (S.skew || 0) - off; S.back = true; save(); } // the clock was set back: the browser's counter goes on
    else if (off > 20000 && !S.paused) { S.jump = { ms: off, asked: true }; save(); }
    if (d - (S.seen || 0) > 5000) { S.seen = d; save(); }
  }
  /** After a reload only the time that was written down last can be compared. */
  function woke() { const d = Date.now(), gap = d - S.seen; last = null; if (S.phase !== "run" || !clocked()) return; if (gap < -2000) { S.skew = (S.skew || 0) - gap; S.back = true; } else if (gap > MIN && !S.paused) S.jump = { ms: gap, asked: true, away: true }; S.seen = d; save(); }
  function beep(n) { if (!S.sound || !ear) return; try { for (let i = 0; i < n; i++) { const o = ear.createOscillator(), g = ear.createGain(), at = ear.currentTime + i * 0.35; o.frequency.value = 660; g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(0.15, at + 0.03); g.gain.linearRampToValueAtTime(0, at + 0.25); o.connect(g).connect(ear.destination); o.start(at); o.stop(at + 0.3); } } catch { /* no sound here */ } }
  const listen = () => { try { ear ||= new AudioContext(); ear.resume(); } catch { /* no sound here */ } };

  /* 1. Choose the paper, or go on with the one that was open */
  function first(note) {
    S = load(); turned(); root.replaceChildren(); doc = null; file = null; busy(false);
    const old = S, m = meter(), card = el("div"), go = btn("Start the clock", start, ""), run = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box), info = P("", ".small"), found = P("", ".tp-found"), about = el("section.step", { hidden: true }, el("h2", {}, "2. About the test"), found);
    let f = null, id = null, own = false, no = 0;
    const F = fields([
      { id: "n", label: "How many questions?", type: "number", step: 1, def: "", show: (o) => !o.parts?.trim() },
      { id: "t", label: "How long?", type: "select", def: "60", options: [["30", "30 minutes"], ["60", "60 minutes"], ["90", "90 minutes"], ["180", "180 minutes"], ["own", "Another time"]] },
      { id: "own", label: "Minutes", type: "number", step: 1, def: "", show: (o) => o.t === "own" },
      { id: "kind", label: "Answers", type: "select", options: [["A", "Letters: A B C D"], ["1", "Numbers to choose from: 1 2 3 4"], ["H", "क ख ग घ"], ["mine", "My own choices"], ["num", "A number I work out"], ["paper", "I write on paper and check it myself"]] },
      { id: "c", label: "How many choices?", type: "select", def: "4", options: ["2", "3", "4", "5", "6"].map((x) => [x, x]), show: (o) => ["A", "1", "H"].includes(o.kind) },
      { id: "signs", label: "Your choices", hint: "With a space between them, such as T F. Up to 6.", type: "text", show: (o) => o.kind === "mine" },
      { id: "hide", label: "Pages to hide at the end", hint: "If the key is in the same file. They come back when you check.", type: "number", step: 1, def: 0 },
      { id: "more", type: "more", label: "More ways to adjust" },
      { id: "first", label: "Number of the first question", type: "number", min: 1, max: 900, step: 1, def: 1, show: (o) => !o.parts?.trim() },
      { id: "parts", label: "Parts that each begin at 1 again", hint: "How many questions in each, such as 30, 30, 40.", type: "text", placeholder: "Leave empty if there are none" },
      { id: "sound", label: "A soft sound at 10 minutes, 1 minute and the end", type: "check" },
      { id: "rtl", label: "The paper reads from the right", hint: "Such as Arabic or Urdu.", type: "check" },
    ], (_, k) => { if (k === "n" && !own && !no) own = true; m.done(); }); about.append(F.box);
    const dz = dropzone({ label: old ? "Choose the same paper again" : "Choose the paper", onfiles: async ([x]) => {
      const me = (f = x); id = null; own = false; m.done(); info.textContent = "Opening…"; go.disabled = true; found.textContent = "";
      try {
        if (!x.pdf) throw new UserError(`“${x.name}” is not a PDF. Choose the paper as a PDF.`); const k = await sign(x.file), d = await openJs(x.bytes); if (f !== me) return; id = k; doc = d; file = x; info.textContent = `${x.name} · ${plural(d.numPages, "page")}`;
        if (S) { if (S.file.hash === k.hash && S.file.size === k.size) return resume(); return other(); }
        about.hidden = run.hidden = false; busy(true); go.disabled = false; no = 1; F.set("n", ""); F.set("hide", 0); no = 0; found.textContent = "Looking for the questions…";
        const g = await lookInto(d, () => f === me).catch((e) => (console.warn(e), { n: 0, hide: 0, text: true })); if (!g || f !== me || S) return;
        if (g.n && !own) { no = 1; F.set("n", g.n); no = 0; } found.textContent = [g.n ? `Found ${g.n} questions. Is that right? If not, change it.` : g.text ? "The number of questions could not be found. Type it." : "This looks like a scan, so type the number of questions. All the rest works.", g.hide ? `The last ${g.hide === 1 ? "page" : `${g.hide} pages`} may be the key, so ${g.hide === 1 ? "it is" : "they are"} hidden until you check. Type 0 to see ${g.hide === 1 ? "it" : "them"}.` : ""].join(" "); if (g.hide) F.set("hide", g.hide);
      } catch (e) { if (f !== me) return; info.textContent = ""; run.hidden = false; m.fail(e); }
    } });
    function other() { info.textContent = ""; toast(`“${file.name}” is not the same paper.`); card.replaceChildren(oldCard(), el("p.bad", { role: "alert" }, `“${file.name}” is not the paper you began with. That was “${S.file.name}”. Choose that one, or remove it and begin with the new one.`)); }
    const lefts = P(""), oldCard = () => { const n = S.sub?.length || names(S).length, a = count(); return el("div.tp-old", {}, el("h2", {}, S.phase === "run" ? "You were in the middle of a paper" : "Your last paper is still here"), el("p", {}, el("b", {}, el("bdi", {}, S.file.name)), S.kind === "paper" ? "" : `. ${a} of ${n} answered.`), S.phase === "run" && lefts, S.phase === "run" ? P("The paper itself was not kept. Choose the same one again to go on.") : P("The paper itself was not kept. You can go on without it, or choose it again to look at it."), el("p.acts", {}, S.phase !== "run" && btn(S.phase === "done" ? "See the result" : "Go on checking", () => resume(), ""), btn("Remove it", async () => { if (await sure("Remove this paper?", "Its answers and times are removed from this browser. The file on your device stays.", "Remove it")) { forget(); first(); } }))); };
    if (old) { woke(); card.append(oldCard()); const t = () => { if (!lefts.isConnected || !S) return clearInterval(k); lefts.textContent = !clocked() ? "This round has no clock." : S.paused ? `The clock is paused with ${face(left())} left.` : left() > 0 ? `The clock goes on: ${face(left())} left.` : "The time has run out. Your answers are here."; }, k = setInterval(t, 1000); setTimeout(t); }
    function resume() { woke(); if (S.phase === "run") paper(); else if (S.phase === "check") check(); else result(); }
    function start() {
      try {
        const o = F.val, parts = o.parts.trim() ? flat(o.parts).split(/[\s,;+]+/).filter(Boolean).map(Number) : null; if (parts?.some((x) => !Number.isInteger(x) || x < 1)) throw new UserError("Type the parts as numbers, such as 30, 30, 40."); const n = parts ? parts.reduce((a, x) => a + x, 0) : +o.n, mins = +(o.t === "own" ? o.own : o.t);
        if (!Number.isInteger(n) || n < 1) throw new UserError("Type how many questions the paper has."); if (n > MOST) throw new UserError(`This page can hold up to ${MOST} questions.`); if (!(mins >= 1 && mins <= 720)) throw new UserError("Type how many minutes you have, from 1 to 720.");
        const l = o.kind === "mine" ? flat(o.signs).split(/[\s,;/]+/).filter(Boolean) : null; if (l && (l.length < 2 || l.length > 6 || new Set(l.map((x) => x.toLowerCase())).size < l.length || l.some((x) => [...x].length > 6 || /\d|\*/.test(x)))) throw new UserError("Type 2 to 6 different choices with a space between them, such as T F. For numbers, pick “Numbers to choose from”.");
        const hide = max(0, floor(+o.hide || 0)); if (hide >= doc.numPages) throw new UserError(`The paper has ${plural(doc.numPages, "page")}. At least one has to stay in sight.`);
        if (o.sound) listen(); const t = Date.now(); S = { v: 1, file: id, n, parts, first: +o.first || 1, kind: l ? "own" : o.kind, c: +o.c, own: l, hide, rtl: o.rtl || !!l?.some((x) => RTL.test(x)), sound: o.sound, mins, from: t, end: t + mins * MIN, seen: t, skew: 0, pauses: 0, rest: 0, ans: {}, late: {}, flag: {}, spot: {}, at: 0, phase: "run", key: [], fix: {}, keyText: "", self: {}, how: "", pts: ["1", "0", "0"], told: mins <= 10 ? { 10: 1 } : {} }; if (mins <= 1) S.told[1] = 1;
        last = null; save(); paper();
      } catch (e) { m.fail(e, false); }
    }
    root.append(el("div.plate.work", {}, card, el("section.step", {}, el("h2", {}, old ? "The paper" : "1. Your paper"), dz.box, info), about, run), !old && el("p.small.tp-on-mat", {}, "Any paper you have as a PDF, also a scan. Marks and the key are asked for afterwards. This is practice. It does not stop anybody from looking things up."));
    if (note) toast(note); first.take = (fs) => dz.take(fs);
  }
  const sure = (t, say, yes) => ask(t, P(say), [{ label: yes, value: () => true }, { label: "Go back", ghost: true, value: () => null }]).then(Boolean);
  const count = () => { const l = S.sub || null; return Object.keys(S.ans).filter((i) => !l || l.includes(+i)).length; };

  /* 2. The paper with its bar. look: only looking, after the check, at the questions in look */
  function paper(look = null, atQ = null) {
    turned(); const N = names(S), ix = look || S.sub || N.map((_, i) => i), list = signs(S), lone = S.kind === "paper", hide = look ? 0 : S.hide, pages = doc.numPages - hide, small = el("span.tp-hold", { hidden: true }); let at = atQ ?? (ix.includes(S.at) ? S.at : ix[0]), zoom = 1, gone = false, ends = [];
    const say = el("div.tp-say", { role: "status" }), live = el("p.vh", { role: "status" }), scr = el("div.tp-scr", { tabIndex: 0, role: "region", "aria-label": "The paper" }), sheets = Array.from({ length: pages }, (_, i) => el("div.tp-pg", { role: "img", "aria-label": `Page ${i + 1} of ${pages}` })), cover = el("div.tp-cover", { hidden: true });
    const zo = btn("−", () => size(zoom / 1.3), ".ghost.tp-z", { "aria-label": "Smaller paper" }), zi = btn("+", () => size(zoom * 1.3), ".ghost.tp-z", { "aria-label": "Larger paper" }), view = el("div.tp-view", {}, scr, el("div.tp-zs", {}, zo, zi), say, cover); scr.append(...sheets);
    const time = el("button.tp-time", { type: "button", onclick: clockBox }), done = el("span.tp-count"), fin = btn(look ? "Close" : "Done", look ? () => { bye(); result(); } : finish, ".tp-done"), num = el("b.tp-no", { "aria-live": "off" }), note = el("span.tp-note");
    const prev = el("button.tp-ar", { type: "button", "aria-label": "Question before", onclick: () => step(-1) }, el("i", { "aria-hidden": "true" }, "‹")), next = el("button.tp-ar", { type: "button", "aria-label": "Next question", onclick: () => step(1) }, el("i", { "aria-hidden": "true" }, "›"));
    const flag = el("button.tp-fl", { type: "button", onclick: () => { if (S.flag[at]) delete S.flag[at]; else S.flag[at] = 1; save(); paint(); } }, el("i", { "aria-hidden": "true" }, FLAG), el("span", {}, "Come back later")), all = el("button.tp-fl.tp-all", { type: "button", onclick: allBox }, "All questions");
    const letters = picks(S) ? list.map((c, i) => el("button.tp-l", { type: "button", onclick: (e) => pick(i, e) }, c)) : [], inp = S.kind === "num" && el("input.tp-in", { type: "text", inputmode: "text", autocomplete: "off", enterkeyhint: "next", maxLength: 24, oninput: () => { const v = inp.value.trim(); give(v || null, true); }, onkeydown: (e) => { if (e.key === "Enter" && !e.repeat) { e.preventDefault(); step(1); } } });
    const row = el("div.tp-ls", { role: "group", dir: S.rtl ? "rtl" : null, "aria-label": "Your answer" }, letters.length ? letters : inp ? [inp, btn("Next", () => step(1), ".tp-nx")] : []), grid = el("div.tp-side"), keys = P(keyWords(), ".small.tp-keys");
    const bar = el("div.tp-bar", {}, el("div.tp-r1", {}, look ? note : [clocked() && time, done], fin), (!lone || look) && ix.length > 0 && el("div.tp-r2", { dir: S.rtl ? "rtl" : null }, prev, num, !look && flag, !look && all, next), !look && !lone && row, !look && !lone && grid, !look && !lone && keys, live, small);
    const box = el("div.tp-on" + (lone || look ? ".tp-lone" : ""), { role: "dialog", "aria-modal": "true", "aria-label": look ? "Looking at the paper" : "The paper and your answers" }, view, bar); box.addEventListener("click", early, true);
    const still = [...document.body.children].filter((n) => n.id !== "toast" && !n.inert); still.forEach((n) => (n.inert = true)); document.body.append(box); document.documentElement.classList.add("tp-lock"); busy(true); root.replaceChildren(el("p.plate.work", {}, "The paper is open."));

    function keyWords() { const l = picks(S) ? list : []; return look || lone ? "" : `Keys: ${l.length ? `${S.kind === "own" || S.kind === "H" ? `1 to ${l.length}` : `${l[0]} to ${l.at(-1)}`} to answer, ` : ""}arrows left and right for the question, up and down for the paper${l.length ? `, ${flagKey()} to come back later` : ""}.`; }
    function flagKey() { return list.some((c) => c.toUpperCase() === "F") ? "L" : "F"; }
    /* Answering */
    function give(v, stay) { const was = S.ans[at]; if (v == null) { delete S.ans[at]; delete S.late[at]; } else { S.ans[at] = v; if (S.over && !S.free) S.late[at] = 1; } spot(); if (v !== was) save(); paint(); if (!stay) step(1, true); }
    function pick(i, e) { if (performance.now() - fresh < WAIT || e?.detail > 1 || e?.repeat || S.paused || waits()) return; const q = N[at].say; if (S.ans[at] === i) { give(null, true); fresh = performance.now(); live.textContent = `Question ${q}: ${list[i]} taken away.`; } else { const lastOne = ix.at(-1) === at; give(i); live.textContent = `Question ${q}: ${list[i]}. ${lastOne ? "That was the last question." : `Now question ${N[at].say}.`}`; if (lastOne) fresh = performance.now(); } }
    function step(d) { const k = ix.indexOf(at) + d; if (k < 0 || k >= ix.length) return; spot(); goTo(ix[k]); }
    function goTo(i) { if (i !== at) { at = i; fresh = performance.now(); if (letters.length) { row.classList.remove("tp-new"); void row.offsetWidth; row.classList.add("tp-new"); } } if (!look) { S.at = at; save(); } paint(); if (look && S.spot[at]) jump(S.spot[at]); grid.querySelector("[aria-current]")?.scrollIntoView({ block: "nearest" }); }
    const waits = () => S.over === "ask"; // the time is up and nothing was chosen yet
    function paint() {
      const a = S.ans[at], k = ix.indexOf(at), shut = !!S.paused || waits(); num.textContent = N[at]?.say ?? ""; prev.disabled = k <= 0; next.disabled = k >= ix.length - 1; done.textContent = lone ? "" : `${count()} of ${ix.length} answered`;
      if (look) { note.textContent = !ix.length ? "Your paper" : S.how === "self" ? (picks(S) || S.kind === "num" ? `Your answer: ${mine(at)}` : `Question ${N[at].say}`) : `You: ${mine(at)}. Key: ${keyOf(at)}.`; return; }
      letters.forEach((b, i) => { b.setAttribute("aria-pressed", String(a === i)); b.setAttribute("aria-label", `${list[i]}, question ${N[at].say}`); b.setAttribute("aria-disabled", String(shut)); }); if (inp) { if (inp.value.trim() !== (a ?? "")) inp.value = a ?? ""; inp.disabled = shut; inp.setAttribute("aria-label", `Your number for question ${N[at].say}`); }
      flag.setAttribute("aria-pressed", String(!!S.flag[at])); if (!lone && getComputedStyle(grid).display !== "none") grid.replaceChildren(cells());
    }
    function cells(then) { const g = el("div.tp-grid", { role: "group", "aria-label": "All questions", dir: S.rtl ? "rtl" : null }); let part = ""; for (const i of ix) { const a = S.ans[i], f = S.flag[i], x = N[i]; if (x.part !== part) g.append(el("b.tp-part", {}, (part = x.part))); g.append(el("button.tp-c" + (a != null ? ".tp-a" : ""), { type: "button", "aria-current": i === at ? "true" : null, "aria-label": `Question ${x.say}, ${a != null ? "answered " + mine(i) : "empty"}${f ? ", come back later" : ""}`, onclick: () => { if (then) then(); spot(); goTo(i); if (then) turned(); } }, el("span", {}, x.no), el("b", { dir: "auto" }, a == null ? "" : S.kind === "num" ? "✓" : mine(i)), f && el("i", {}, FLAG))); } return g; }
    function allBox() { const g = el("div", {}); ask("All questions", g, [{ label: "Close" }]); g.append(el("p.small", {}, `A letter or a tick is an answer. ${FLAG} means come back later. The rest are empty.`), cells(() => g.closest("dialog").close())); g.closest("dialog").classList.add("tp-dlg"); g.querySelector("[aria-current]")?.scrollIntoView({ block: "center" }); }
    /* The clock and what it says */
    function tell() {
      beat(); if (gone || look) return; const c = clocked(), ms = c ? left() : 0;
      if (c && !S.paused) { if (ms > 0 || S.over) work(small); else stop(small); if (!S.over) for (const [m, n] of [[10, 1], [1, 2]]) if (ms <= m * MIN && ms > 0 && !S.told[m]) { S.told[m] = 1; if (m === 1) S.told[10] = 1; if (ms > (m - 0.5) * MIN) { ends = [`${plural(m, "minute")} left`, performance.now() + 15000]; beep(n); } } if (ms <= 0 && !S.over) { S.over = "ask"; ends = []; save(); beep(3); paint(); } else if (ms > 0 && S.over) { delete S.over; save(); paint(); } }
      else stop(small);
      if (ends[1] < performance.now()) ends = []; time.textContent = S.over === "go" ? "Time is up" : S.noclock ? "Clock" : (S.paused ? "Paused " : "") + face(ms); time.setAttribute("aria-label", S.over ? "The time is up. Clock" : S.noclock ? "Clock, hidden" : `${face(ms)} left. Clock`); says();
    }
    let told = "", saidAt = 0; view.addEventListener("click", (e) => { if (performance.now() - saidAt < WAIT && e.target.closest(".tp-say button,.tp-cover button")) { e.preventDefault(); e.stopPropagation(); } }, true);
    function says() {
      const sig = JSON.stringify([S.over, S.paused, S.jump, S.back, ends[0], keeps, frozen]); if (sig === told) return; told = sig; saidAt = performance.now(); const l = [];
      if (frozen) l.push(strip("This paper was opened in another tab. Go on there, or reload this page.", btn("Reload", () => { gone = true; location.reload(); }, ".small")));
      if (S.back) l.push(strip("The clock of this device was set back. The time left goes by the browser's own counter.", btn("All right", () => { delete S.back; save(); tell(); }, ".small")));
      if (S.jump?.asked) { const j = S.jump; l.push(strip(j.away ? `The page was closed for ${span(j.ms)}. That time is counted.` : `The clock went on by ${span(j.ms)} at once. The device slept, or its clock was changed. That time is counted.`, btn("Count it", () => { j.asked = false; save(); tell(); }, ".small"), btn("Do not count it", () => skip(true), ".ghost.small"))); }
      if (S.over === "ask") l.push(strip(el("b", {}, "Time is up."), " Go on without the clock, or check now. Your answers stay.", btn("Go on", () => { S.over = "go"; save(); tell(); paint(); }, ".ghost.small"), btn("Check now", () => over(), ".small")));
      if (ends[0]) l.push(strip(ends[0])); if (!keeps) l.push(strip("This browser keeps nothing. Do not close or reload this page before you are done."));
      say.replaceChildren(...l); cover.hidden = !S.paused; scr.inert = !!S.paused; if (S.paused) cover.replaceChildren(el("h2", {}, "Paused"), P(`${face(left())} left. The paper is covered until you go on.`), btn("Go on", pause, "")); paint();
    }
    const strip = (...k) => { const bs = k.filter((x) => x.tagName === "BUTTON"); return el("div", {}, el("p", {}, k.filter((x) => !bs.includes(x))), bs.length > 0 && el("span", {}, bs)); };
    function skip(yes) { const j = S.jump; if (!j || !!j.off === yes) return; S.skew = (S.skew || 0) + (yes ? -j.ms : j.ms); j.off = yes; j.asked = false; save(); told = ""; tell(); }
    function pause() { if (S.paused) { const d = now() - S.paused; S.end += d; S.rest += d; delete S.paused; } else { if (S.over) return; S.paused = now(); S.pauses++; } save(); told = ""; tell(); (S.paused ? cover.querySelector("button") : scr).focus(); }
    function clockBox() {
      const h = el("input", { type: "checkbox", checked: !!S.noclock, onchange: () => { S.noclock = h.checked; save(); tell(); } }), s = el("input", { type: "checkbox", checked: !!S.sound, onchange: () => { S.sound = s.checked; if (s.checked) { listen(); setTimeout(() => beep(1), 60); } save(); } }), j = S.jump, line = (i, t) => el("label.tp-ck", {}, i, t);
      const b = el("div", {}, P(S.over ? "The time is up." : S.noclock ? "The clock is hidden." : `${face(left())} left of ${span(S.mins * MIN)}.`), S.pauses > 0 && P(paused()), line(h, "Hide the clock. The words at 10 minutes and 1 minute still come."), line(s, "A soft sound at 10 minutes, 1 minute and the end"), j && P(`${span(j.ms)} ${j.away ? "while the page was closed" : "when the clock went on at once"}: ${j.off ? "not counted" : "counted"}.`));
      ask("The clock", b, [{ label: "Close" }, ...(S.over || S.paused ? [] : [{ label: "Pause", ghost: true, value: () => "p" }]), ...(j ? [{ label: j.off ? "Count that time" : "Do not count that time", ghost: true, value: () => "j" }] : [])]).then((v) => { if (v === "p") pause(); if (v === "j") skip(!j.off); });
    }
    async function finish() {
      const n = ix.length - count(), f = ix.filter((i) => S.flag[i]).length, ok = await sure(lone ? "Done with the paper?" : `${count()} of ${ix.length} answered`, [!lone && (n ? `${n} ${n === 1 ? "is" : "are"} empty.` : "None is empty."), f && `${f} ${f === 1 ? "is" : "are"} marked to come back to.`, clocked() ? "The clock stops when you check." : "", "You can still go back to the paper until you see the result."].filter(Boolean).join(" "), "Check now"); if (ok && !gone) over();
    }
    function over() { spot(); if (S.paused) pause(); if (clocked()) { S.left = max(0, left()); if (S.over === "ask") S.over = "go"; } S.phase = "check"; save(); bye(); if (S.sub && S.how === "key") { S.phase = "done"; save(); result(); } else check(); }
    /* The paper itself: only the pages near the window are drawn */
    let W = 0, wait = 0; const near = new Set(), busyPg = new Map();
    const eye = new IntersectionObserver((l) => { for (const e of l) { const i = sheets.indexOf(e.target); if (e.isIntersecting) { near.add(i); draw(i); } else { near.delete(i); e.target.replaceChildren(); e.target.w = 0; } } }, { root: scr, rootMargin: "80% 0px" });
    async function draw(i) { const s = sheets[i], w = s.clientWidth; if (gone || !w || abs((s.w || 0) - w) < 2 || busyPg.get(i) === w) return; busyPg.set(i, w); try { const c = await render(await doc.getPage(i + 1), { width: w * min(devicePixelRatio || 1, 2.5), max: 9e6 }); if (gone || !near.has(i)) return; if (abs(s.clientWidth - w) < 2) { s.w = w; s.replaceChildren(c); } } catch (e) { console.warn(e); s.w = w; s.replaceChildren(P("This page could not be drawn.")); } finally { busyPg.delete(i); if (!gone && near.has(i) && abs((s.w || 0) - s.clientWidth) >= 2) draw(i); } }
    const redraw = () => { clearTimeout(wait); wait = setTimeout(() => near.forEach(draw), 180); };
    const spotNow = () => { const y = scr.scrollTop + 8, i = max(0, sheets.findLastIndex((s) => s.offsetTop <= y)), s = sheets[i]; return s ? [i, round(((y - s.offsetTop) / (s.offsetHeight || 1)) * 1000) / 1000] : [0, 0]; };
    function spot() { if (!look && ready) S.spot[at] = S.pos = spotNow(); }
    const jump = ([i, y]) => { const s = sheets[min(i, sheets.length - 1)]; if (s) scr.scrollTop = s.offsetTop + y * s.offsetHeight - 8; };
    function size(z, cx = scr.clientWidth / 2, cy = scr.clientHeight / 2) { z = min(4, max(1, z)); if (z < 1.05) z = 1; const k = z / zoom, x = (scr.scrollLeft + cx) * k - cx, y = (scr.scrollTop + cy) * k - cy; zoom = z; scr.style.setProperty("--tpz", z); scr.scrollLeft = x; scr.scrollTop = y; zo.disabled = z <= 1; zi.disabled = z >= 4; redraw(); }
    let two = null; const mid = (t) => { const r = scr.getBoundingClientRect(); return [Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY), (t[0].clientX + t[1].clientX) / 2 - r.left, (t[0].clientY + t[1].clientY) / 2 - r.top]; };
    scr.addEventListener("touchstart", (e) => { if (e.touches.length === 2) two = { d: mid(e.touches)[0], z: zoom }; }, { passive: true }); scr.addEventListener("touchmove", (e) => { if (e.touches.length !== 2 || !two) return; e.preventDefault(); const [d, x, y] = mid(e.touches); size((two.z * d) / (two.d || 1), x, y); }, { passive: false }); scr.addEventListener("touchend", (e) => { if (e.touches.length < 2) two = null; });
    scr.addEventListener("wheel", (e) => { if (!e.ctrlKey) return; e.preventDefault(); const r = scr.getBoundingClientRect(); size(zoom * (e.deltaY < 0 ? 1.12 : 1 / 1.12), e.clientX - r.left, e.clientY - r.top); }, { passive: false });
    let ready = false; const from = look && (S.spot[at] || S.pos); (async () => { for (let i = 0; i < pages; i++) { try { const v = (await doc.getPage(i + 1)).getViewport({ scale: 1 }); sheets[i].style.aspectRatio = `${v.width} / ${v.height}`; } catch (e) { console.warn(e); } if (gone) return; } sheets.forEach((s) => eye.observe(s)); const p = look ? from : S.pos; if (p) jump(p); ready = true; })();
    const ro = new ResizeObserver(() => { if (W && abs(W - scr.clientWidth) > 1 && ready) { const p = S.pos; if (p) jump(p); } W = scr.clientWidth; redraw(); if (!look) paint(); }); ro.observe(scr); scr.addEventListener("scroll", () => { if (ready && !look && W === scr.clientWidth) S.pos = spotNow(); }, { passive: true });
    /* Keys */
    function onkey(e) {
      if (e.ctrlKey || e.metaKey || e.altKey || document.querySelector("dialog[open]")) return; const t = e.target, typing = /INPUT|TEXTAREA|SELECT/.test(t.tagName), k = e.key; if (look && k === "Escape") { e.preventDefault(); bye(); return result(); } if (typing) return;
      const rtl = S.rtl ? -1 : 1; if ((k === "ArrowLeft" || k === "ArrowRight") && ix.length) { e.preventDefault(); return step((k === "ArrowRight" ? 1 : -1) * rtl); } if (k === "ArrowUp" || k === "ArrowDown") { e.preventDefault(); return scr.scrollBy({ top: (k === "ArrowDown" ? 1 : -1) * 90 }); } if (k === "+" || k === "=") return size(zoom * 1.3); if (k === "-") return size(zoom / 1.3);
      if (look || lone || k.length !== 1 || S.paused || waits() || e.repeat) return; let i = list.findIndex((c) => c.toLowerCase() === k.toLowerCase()); if (i < 0 && /^[1-6]$/.test(k) && S.kind !== "num") i = +k - 1; if (i >= 0 && i < letters.length) { e.preventDefault(); return pick(i, e); } if (letters.length && k.toUpperCase() === flagKey()) { e.preventDefault(); flag.click(); }
    }
    const hold = (e) => { if (!look && !gone) { S.seen = Date.now(); save(); if (S.phase === "run" && !frozen) e.preventDefault(); } }, off = () => { if (!gone && !look) { S.seen = document.hidden ? S.seen : Date.now(); save(); } }, eyeOn = () => { if (!document.hidden) tell(); };
    const other = (e) => { if (e.key === KEY && !look && !gone) { let v; try { v = JSON.parse(e.newValue); } catch { v = null; } if (v?.tab !== TAB) { frozen = true; tell(); } } };
    addEventListener("keydown", onkey); addEventListener("beforeunload", hold); addEventListener("pagehide", off); document.addEventListener("visibilitychange", eyeOn); addEventListener("storage", other); timer = setInterval(tell, 500);
    function bye() { gone = true; clearInterval(timer); stop(small); eye.disconnect(); ro.disconnect(); removeEventListener("keydown", onkey); removeEventListener("beforeunload", hold); removeEventListener("pagehide", off); document.removeEventListener("visibilitychange", eyeOn); removeEventListener("storage", other); still.forEach((n) => (n.inert = false)); document.documentElement.classList.remove("tp-lock"); box.remove(); }
    size(1); paint(); tell(); scr.focus({ preventScroll: true });
  }
  const paused = () => (S.pauses ? `Paused ${S.pauses === 1 ? "once" : S.pauses === 2 ? "twice" : S.pauses + " times"}, ${span(S.rest)}.` : "");
  const mine = (i) => { const a = S.ans[i]; return a == null ? "empty" : S.kind === "num" ? a : signs(S)[a]; }, keyOf = (i) => { const k = S.key[i]; return k === "*" ? "everybody gets it" : k == null || !k.length ? "nothing" : S.kind === "num" ? k : k.map((x) => signs(S)[x]).join(" or "); };

  /* 3. Checking: a key pasted or tapped in, or by eye */
  function check() {
    turned(); busy(true); const N = names(S), ix = S.sub || N.map((_, i) => i), list = signs(S), lone = S.kind === "paper"; if (lone) S.how = "self"; const m = meter(), said = el("p.tp-read", { role: "status" }), rows = el("div.tp-rows"), body = el("div"), go = btn("Show the result", show, "");
    const used = S.sub ? "" : [`Time used: ${span(S.mins * MIN - S.left)} of ${span(S.mins * MIN)}.`, S.over ? "The time was up." : "", paused()].filter(Boolean).join(" ");
    const how = [["key", "I have the key"], ["self", "I check it myself"]].map(([v, t]) => btn(t, () => { S.how = v; save(); show2(); }, ".ghost", { "aria-pressed": "false" }));
    const area = el("textarea", { id: "tp-key", rows: "5", spellcheck: false, autocapitalize: "off", oninput: () => { S.keyText = area.value; reread(); } }); area.value = S.keyText || ""; let bad = new Set();
    function reread() { const r = readAnswers(S.keyText, S); bad = new Set([...r.bad].filter((i) => !(i in S.fix))); S.key = r.key.map((v, i) => (i in S.fix ? S.fix[i] : v)); save(); words(r); draw(); const x = rows.querySelector(".tp-bad"); rows.scrollTop = x ? x.offsetTop - rows.offsetTop - 8 : 0; }
    function words(r) { const typed = S.keyText.trim(), have = S.key.filter((k) => k != null && k.length !== 0).length, none = N.map((_, i) => i).filter((i) => (S.key[i] == null || !S.key[i].length) && !bad.has(i)); said.replaceChildren(!typed && !have ? "" : [r.over ? `The text has ${r.over} answers, but the paper has ${plural(N.length, "question")}. So it is not used. Give the answers with their numbers, such as 1 A.` : `Read ${plural(have, "answer")}.`, bad.size ? ` ${some([...bad].map((i) => N[i].say))} ${bad.size === 1 ? "is" : "are"} not clear. Tap the right answer below.` : "", have && none.length && !r.over ? ` No answer for ${some(none.map((i) => N[i].say))}. ${none.length === 1 ? "It is" : "They are"} not counted.` : "", r.extra.length ? ` Not in this paper, so left out: ${some(r.extra)}.` : ""].join("")); said.classList.toggle("bad", !!(bad.size || r.over)); }
    const first = doc && S.hide > 0 ? doc.numPages - S.hide + 1 : 0, where = first && (S.hide > 1 ? `pages ${first} to ${doc.numPages}` : `page ${first}`), fetch1 = first && (SIGNS[S.kind] ? btn(`Read the key from ${where}`, async (e) => {
      const b = e.currentTarget; b.disabled = true; const t = await keyFrom(doc, S).catch((x) => (console.warn(x), "")); b.disabled = false; if (!body.contains(b)) return;
      if (!t) return void toast(`The key on ${where} could not be read. Look at it with “See the hidden pages” and type it.`); const old = area.value; area.value = S.keyText = t; reread();
      toast(`Compare it with ${where} before you trust it.`, old.trim() && { label: "Undo", run: () => { area.value = S.keyText = old; reread(); } });
    }, ".ghost.small") : null);
    const fix = (i, v) => { S.fix[i] = v; S.key[i] = v; bad.delete(i); save(); words(readAnswers(S.keyText, S)); };
    /** A row for each question. A double tap counts once here too. */
    function draw() {
      const self = S.how === "self"; rows.replaceChildren(...(self ? ix : N.map((_, i) => i)).map((i) => { const r = el("div.tp-row", { role: "group", "aria-label": `Question ${N[i].say}` }), bs = []; const set = () => bs.forEach((b) => b.setAttribute("aria-pressed", String(b.is()))), add = (t, is, on, name) => { const b = btn(t, (e) => { if (e.detail > 1) return; on(); set(); r.classList.toggle("tp-bad", bad.has(i)); }, ".ghost.small", { "aria-label": name || null }); b.is = is; bs.push(b); };
        if (self) for (const [v, t] of [["r", "Right"], ["w", "Wrong"], ["e", "Empty"]]) add(t, () => S.self[i] === v, () => { if (S.self[i] === v) delete S.self[i]; else S.self[i] = v; save(); tally(); });
        else if (S.kind === "num") { const x = el("input", { type: "text", autocomplete: "off", "aria-label": `Right number for question ${N[i].say}`, value: S.key[i] && S.key[i] !== "*" ? S.key[i] : "", oninput: () => { fix(i, x.value.trim() || null); set(); r.classList.remove("tp-bad"); } }); r.inp = x; }
        else list.forEach((c, k) => add(c, () => Array.isArray(S.key[i]) && S.key[i].includes(k), () => { const l = Array.isArray(S.key[i]) ? S.key[i] : []; fix(i, l.includes(k) ? l.filter((x) => x !== k) : [...l, k].sort()); }));
        if (!self) add("All", () => S.key[i] === "*", () => { fix(i, S.key[i] === "*" ? null : "*"); if (r.inp) r.inp.value = ""; }, "Everybody gets it"); set(); r.classList.toggle("tp-bad", !self && bad.has(i));
        r.append(el("b", {}, N[i].say), self && !lone ? el("span.small", { dir: "auto" }, `You: ${mine(i)}`) : "", el("div", {}, r.inp || "", bs)); return r; }));
    }
    const tally = () => { const n = ix.filter((i) => S.self[i]).length; said.classList.remove("bad"); said.textContent = `${n} of ${ix.length} checked.`; };
    const pt = [["Right", 0], ["Wrong", 1], ["Empty", 2]].map(([t, k]) => { const i = el("input", { type: "text", id: "tp-p" + k, autocomplete: "off", value: S.pts[k], oninput: () => { S.pts[k] = i.value; save(); m.done(); hint(); } }); return el("div", {}, el("label", { for: "tp-p" + k }, t), i); }), warn = P("", ".small"), hint = () => { let v = 0; try { v = points(S.pts[1]); } catch { /* said when the result is asked for */ } warn.textContent = v > 0 ? "A wrong answer gives points now. To take them away, type a minus, such as −1." : "Such as 4, −1 and 0."; };
    function show2() {
      how.forEach((b, i) => b.setAttribute("aria-pressed", String(S.how === ["key", "self"][i]))); body.replaceChildren(); go.disabled = !S.how; if (!S.how) return;
      if (S.how === "key") { body.append(fetch1 ? el("p.acts", {}, fetch1) : "", el("div.fld.ar", {}, el("label", { for: "tp-key" }, "Paste or type the key", el("small", {}, S.kind === "num" ? "One on each line, such as 1: 12.5. Also 3 or 3.5, and 3.4 to 3.6. A star means everybody gets it." : `Such as 1 ${list[0]}, 2 ${list[1]}, or only the answers one after another. “7 ${list[0]},${list[1]}” if either is right. A star, “7 *”, means everybody gets it.`)), area), said, el("h3", {}, "Or tap it in"), P("Tap a letter again to take it away. All means everybody gets it.", ".small"), rows); if (S.kind === "num") body.querySelector("h3+p").textContent = "All means everybody gets it."; reread(); }
      else { if (!lone) for (const i of ix) if (S.ans[i] == null) S.self[i] ||= "e"; save(); body.append(P("Say for each question how it went, with the key beside you."), said, el("p.acts", {}, btn("The rest are right", () => { const l = ix.filter((i) => !S.self[i]); if (!l.length) return; l.forEach((i) => (S.self[i] = "r")); save(); draw(); tally(); toast(`${plural(l.length, "question")} marked as right.`, { label: "Undo", run: () => { l.forEach((i) => delete S.self[i]); save(); draw(); tally(); } }); })), rows); draw(); tally(); }
    }
    function show() { try { const r = score(S); if (r.n.length === r.all) throw new UserError(S.how === "self" ? "Say for at least one question if it was right." : "There is no answer in the key yet. Paste it, or tap it in."); S.phase = "done"; save(); result(true); } catch (e) { m.fail(e, false); } }
    root.replaceChildren(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "Check your answers"), !lone && P(`${count()} of ${ix.length} answered.`), used && P(used), !doc && again(), el("p.acts", {}, doc && btn("Go back to the paper", () => { if (clocked()) { const t = now(); S.end = t + S.left; if (S.over !== "go") delete S.over; } S.phase = "run"; last = null; S.seen = Date.now(); save(); paper(); }), doc && S.hide > 0 && btn("See the hidden pages", () => { const w = S.phase; looks([], null, [doc.numPages - S.hide, 0], () => { S.phase = w; check(); }); }))), el("section.step", {}, !lone && el("p.acts.tp-how", {}, how), body), !S.sub && el("section.step", {}, el("h2", {}, "Points for each question"), el("div.tp-pts", {}, pt), warn), el("section.step.run", {}, el("p.acts", {}, go), m.box))); hint(); show2(); top();
  }
  /** Looking at the paper after the check. back: the screen it came from, the result if none is named. */
  let backTo = null; function looks(l, at, pos, back) { backTo = back || null; const keep = S.pos; if (pos) S.pos = pos; paper(l, at); if (pos) S.pos = keep; }
  /** After a reload the paper is not here. It can be chosen again, and is compared. */
  function again() { const say = P("", ".small"), dz = dropzone({ small: true, label: "Choose the same paper again", onfiles: async ([x]) => { try { const k = await sign(x.file); if (k.hash !== S.file.hash || k.size !== S.file.size) return void (say.textContent = `“${x.name}” is not the same paper. That was “${S.file.name}”.`); doc = await openJs(x.bytes); file = x; S.phase === "done" ? result() : check(); } catch (e) { console.warn(e); say.textContent = "This file could not be opened. Choose the paper again."; } } }); return el("details.plus", {}, el("summary", {}, "Open the paper again to look at it"), dz.box, say); }

  /* 4. The result */
  function result(first) {
    if (backTo && !first) { const b = backTo; backTo = null; return b(); }
    turned(); busy(false); const N = names(S), r = score(S), [a, b, c] = r.each, self = S.how === "self", hasA = S.kind !== "paper", box = el("div.plate.out", { hidden: true }), lateR = r.r.filter((i) => S.late[i]).length, lates = Object.keys(S.late).length, miss = [...r.w, ...r.e].sort((x, y) => x - y);
    const head = el("div.verdict", { tabIndex: -1, role: "status" }, el("b", {}, `${r.r.length} of ${r.all - r.n.length} right`), el("span", {}, `${r.w.length} wrong, ${r.e.length} empty${r.n.length ? `, ${r.n.length} not counted` : ""}.${S.sub ? "" : ` ${tidy(r.got)} of ${tidy(r.most)} points.`}`));
    const line = (i) => el("li", {}, el("b", {}, N[i].say), el("span", { dir: "auto" }, hasA ? `You: ${mine(i)}${self ? "" : `. Key: ${keyOf(i)}`}` : ""), doc && btn("In the paper", () => looks(miss, i), ".ghost.small", { "aria-label": `See question ${N[i].say} in the paper` }));
    const sum = [[r.r, a, "right"], [r.w, b, "wrong"], [r.e, c, "empty"]].map(([l, p, t]) => `${l.length} ${t} × ${tidy(p)} = ${tidy(l.length * p)}`).join(", ");
    const one = S.old && (() => { const x = score({ ...S, ...S.old, sub: null }); return `${x.r.length} of ${x.all - x.n.length} right`; })();
    root.replaceChildren(el("div.plate.out", {}, head, S.sub ? P(`This was the round with the ones you did not get. The first time it was ${one}.`) : P(`Points: ${sum}. Together ${tidy(r.got)}.`), !S.sub && P([`Time used: ${span(S.mins * MIN - S.left)} of ${span(S.mins * MIN)}.`, paused(), lates ? `${plural(lates, "answer")} came after the time was up, ${lateR} right.` : ""].filter(Boolean).join(" ")), r.n.length > 0 && P(self ? `Not checked, so not counted: ${some(r.n.map((i) => N[i].say))}.` : `The key has no answer for ${some(r.n.map((i) => N[i].say))}, so ${r.n.length === 1 ? "it is" : "they are"} not counted.`), P(self ? "Checked by you." : "Checked against the key you gave. If the key is wrong, this is wrong too.", ".note"),
      !doc && again(), r.w.length > 0 && el("h3", {}, "Wrong"), el("ul.tp-miss", {}, r.w.map(line)), r.e.length > 0 && el("details.plus", {}, el("summary", {}, `Empty: ${r.e.length}`), el("ul.tp-miss", {}, r.e.map(line))), doc && miss.length > 0 && hasA && P("“In the paper” opens it where you were when you came to that question.", ".small"),
      el("p.acts", {}, miss.length > 0 && btn(r.e.length ? "Practise the wrong and empty ones again" : "Practise the wrong ones again", () => { if (!doc) return toast("Choose the same paper again first."); S.old ||= { ans: S.ans, self: S.self, late: S.late, flag: S.flag }; S.ans = {}; S.self = {}; S.late = {}; S.flag = {}; S.sub = miss; S.free = true; S.at = miss[0]; S.phase = "run"; S.pos = S.spot[miss[0]] || [0, 0]; save(); paper(); }, ""), S.old && btn("Back to the first result", () => { Object.assign(S, S.old, { sub: null }); delete S.old; delete S.free; save(); result(); }), !S.sub && btn("Make PDF", pdf), btn(self ? "Change what I checked" : "Change the key or the points", () => { S.phase = "check"; save(); check(); }), btn("Another paper", async () => { if (await sure("Begin with another paper?", "The answers and the result of this one are removed from this browser. Save it as PDF first if you want to keep it.", "Another paper")) { forget(); first1(); } }))), box);
    const first1 = () => start0(); head.focus({ preventScroll: true }); top();
    async function pdf(e) { const go = e.currentTarget; go.disabled = true; try { results(box, [out(`${stem(S.file.name)}-result.pdf`, await sheet(r))]); box.scrollIntoView({ block: "nearest" }); } catch (x) { console.error(x); toast("The PDF could not be made on this device. The result is still here."); } go.disabled = false; }
  }
  async function sheet(r) {
    const { PDFDocument, rgb } = await L.lib(), d = await PDFDocument.create(), N = names(S), W = 595.28, H = 841.89, M = 42, self = S.how === "self", cols = S.kind === "num" ? 2 : 3, cw = (W - 2 * M) / cols, WORD = { r: "right", w: "wrong", e: "empty", n: "not counted" }; let pg, y; d.setTitle(stem(S.file.name) + " - result");
    const text = (s, x, yy, o = {}) => drawLine(d, pg, s, { x, y: yy, size: 10, ...o }), page = () => { pg = d.addPage([W, H]); y = H - M - 12; }; page(); let nm = stem(S.file.name); if (nm.length > 48) nm = nm.slice(0, 47) + "…";
    await text(nm, M, y, { size: 16, bold: true }); y -= 24; await text(`${r.r.length} of ${r.all - r.n.length} right, ${r.w.length} wrong, ${r.e.length} empty${r.n.length ? `, ${r.n.length} not counted` : ""}. ${tidy(r.got).replace("−", "-")} of ${tidy(r.most)} points.`, M, y, { size: 12, bold: true }); y -= 18;
    for (const l of [`Points: right ${tidy(r.each[0])}, wrong ${tidy(r.each[1])}, empty ${tidy(r.each[2])}.`.replaceAll("−", "-"), `${new Date(S.from).toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" })}. Time used: ${span(S.mins * MIN - S.left)} of ${span(S.mins * MIN)}. ${paused()}`, Object.keys(S.late).length ? `${plural(Object.keys(S.late).length, "answer")} came after the time was up.` : "", self ? "Checked by hand." : "Checked against the key that was given. If the key is wrong, this is wrong too."].filter(Boolean)) { await text(l, M, y); y -= 15; } y -= 10;
    let i = 0; while (i < N.length) { const per = floor((y - M) / 16), top = y; for (let c = 0; c < cols && i < N.length; c++) for (let k = 0; k < per && i < N.length; k++, i++) { const v = mark(S, i), x = M + c * cw, yy = top - k * 16; await text(N[i].part ? N[i].say.replace("Part ", "").replace(", ", " / ") : N[i].say, x, yy, { bold: true, size: 9.5 }); await text(S.kind === "paper" ? WORD[v] : [`${mine(i)}`, !self && v !== "r" && v !== "n" && `key ${keyOf(i)}`, WORD[v] !== mine(i) && WORD[v]].filter(Boolean).join(", "), x + 38, yy, { size: 9.5, bold: v === "w" }); pg.drawLine({ start: { x, y: yy - 4.5 }, end: { x: x + cw - 10, y: yy - 4.5 }, thickness: 0.4, color: rgb(0.8, 0.8, 0.8) }); } if (i < N.length) page(); }
    return savePdf(d);
  }
  const start0 = () => first(); first();
  return { take: (fs) => first.take(fs) };
}
export default { "timed-practice": { mount } };
