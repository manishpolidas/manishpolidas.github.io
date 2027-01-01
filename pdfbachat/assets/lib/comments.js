// Comments in one list: the copies of one report that came back from several people, read together. Every comment with its writer, page and marked words, those about one place side by side, each to be ticked off, and the list as an Excel or a Word file. Look: comments.css (cmt-).
// The mark list and the letters of a page come from marks.js. What marks.js puts together for learning (same place, same colour) stays apart here, because here it matters who said it.
// A writer's name is what the file says. Two comments share a place only when their marked words overlap or their icons stand on each other, and only on pages with the same words. In doubt they stay apart.
import { el, openJs, out, plural, render, size, stem, tick, toBytes, uid } from "./core.js";
import { busy, dropzone, errorText, meter, results, toast, trackLate } from "./ui.js";
import { button } from "./kit.js";
import { joined, letters, linesOf, listed, marksOf, pick } from "./marks.js";
import { dayWay } from "./langs.js";

/* ---------- Small helpers ---------- */
const num = (n) => n.toLocaleString("en-IN"), people = (n) => (n === 1 ? "1 person" : num(n) + " people"), list = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0] || ""), flat = (s) => String(s || "").normalize("NFKC").toLowerCase().replace(/[^\p{L}\p{M}\p{N}]/gu, "");
const boxOf = (ps) => { const xs = ps.map((p) => p[0]), ys = ps.map((p) => p[1]); return { x: Math.min(...xs), y: Math.min(...ys), x2: Math.max(...xs), y2: Math.max(...ys) }; }, corners = (b) => [[b.x, b.y], [b.x2, b.y], [b.x2, b.y2], [b.x, b.y2]], mid = (b) => [(b.x + b.x2) / 2, (b.y + b.y2) / 2];
const area = (b) => Math.max(0, b.x2 - b.x) * Math.max(0, b.y2 - b.y), both = (a, b) => area({ x: Math.max(a.x, b.x), y: Math.max(a.y, b.y), x2: Math.min(a.x2, b.x2), y2: Math.min(a.y2, b.y2) }), graphs = (s) => (globalThis.Intl?.Segmenter ? [...new Intl.Segmenter().segment(s)].map((x) => x.segment) : [...s]);
const short = (s, n) => { const g = graphs(s); if (g.length <= n) return s; const t = g.slice(0, n).join(""), i = t.lastIndexOf(" "); return (i > n * 0.4 ? t.slice(0, i) : t) + "…"; };
/** "D:20260304101500Z" -> "4 March 2026", the day as the file has it. */
export function dayOf(s) { const m = /^(?:D:)?(\d{4})(\d\d)(\d\d)/.exec(s || ""); if (!m || +m[2] < 1 || +m[2] > 12 || +m[3] < 1 || +m[3] > 31) return ""; return new Date(Date.UTC(+m[1], m[2] - 1, +m[3])).toLocaleDateString(dayWay, { timeZone: "UTC", day: "numeric", month: "long", year: "numeric" }); }
/** Names that say nothing about the person. */
const WEAK = /^(?:(?:windows |default |local |pdf |the |new |my )?(?:users?|admin(?:istrator)?|guest|unknown|author|owner|anonymous|anonym|nobody|none|null|undefined|test|me|name|reviewer|root|pc|laptop|computer|desktop|tablet|phone|ipad|iphone|mac|benutzer|utilisateur|usuario|gast)|unknown author|user name)[\s_-]*\d*$|^[\s\d._?*-]*$/i, nameKey = (s) => s.normalize("NFKC").replace(/\s+/g, " ").trim().toLowerCase();
const firsts = (s) => { const w = s.replace(/@.*$/, "").split(/[\s._,()-]+/).filter((x) => /[\p{L}\p{N}]/u.test(x)), f = (x) => (graphs(x)[0] || "").toUpperCase(); return !w.length ? "?" : w.length < 2 ? f(w[0]) : f(w[0]) + (/[\u0600-\u08FF]/.test(w[0]) ? "\u200C" : "") + f(w.at(-1)); };
const COLOURS = ["#1F4FD8", "#B3261E", "#0B6E4F", "#8A3FC0", "#955000", "#0F6A80", "#B0307A", "#4B5563", "#5A6400", "#3D3A9E", "#7A4032", "#00607A"]; // on paper and in the round signs, white letters read well on each

/* ---------- 1. The comments of one page ---------- */
const INDIC = /[\u0900-\u0DFF\u{F0000}-\u{FFFFD}]/u;
/** Part of a word that is set apart by spaces. Chinese, Japanese, Thai and their like have no spaces, so there each letter stands for itself. */
const INWORD = /^(?![\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Thai}\p{Script=Lao}\p{Script=Khmer}\p{Script=Myanmar}])[\p{L}\p{M}\p{N}\u{F0000}-\u{FFFFD}'’\u2010\-]+$/u;
const beside1 = (a, b) => { const along = (b.x - a.x) * a.d[0] + (b.y - a.y) * a.d[1], off = Math.abs((b.y - a.y) * a.d[0] - (b.x - a.x) * a.d[1]), gap = along >= 0 ? along - a.w : -along - b.w; return off < Math.max(a.size, b.size) * 0.4 && gap < Math.max(a.size, b.size) * 0.16 && gap > -Math.max(a.size, b.size); };
/** Marked letters -> whole words: a word counts when half of it or more is marked. A mark that touches one word only is about that word. Gives {gs, part: the marked letters stand inside one word}. */
export function wholeWords(G, gs) {
  const got = new Set(gs), done = new Set(), keep = [], less = []; let cut = false;
  for (const k of gs) {
    if (done.has(k)) continue; if (!INWORD.test(k.c) || G[k.i] !== k) { keep.push(k); continue; } let a = k.i, b = k.i; while (a > 0 && INWORD.test(G[a - 1].c) && beside1(G[a - 1], G[a])) a--; while (b < G.length - 1 && INWORD.test(G[b + 1].c) && beside1(G[b], G[b + 1])) b++;
    const w = G.slice(a, b + 1), n = w.filter((x) => got.has(x)).length; for (const x of w) done.add(x); if (n < w.length) cut = true; (n * 2 >= w.length ? keep : less).push(...w);
  }
  if (!cut) return { gs, part: false }; const letter = (x) => INWORD.test(x.c), only = !keep.some((x) => /[\p{L}\p{N}\u{F0000}-\u{FFFFD}]/u.test(x.c)), all = [...new Set(only ? [...keep, ...less] : keep)].sort((x, y) => x.i - y.i), ls = all.filter(letter);
  return { gs: all, part: ls.length > 0 && ls.every((x, i) => !i || (x.i === ls[i - 1].i + 1 && beside1(ls[i - 1], x))) };
}
const KIND = { Highlight: "hl", Underline: "ul", Squiggly: "sq", StrikeOut: "st", Text: "note", Caret: "note", FreeText: "text", Square: "area", Circle: "area", Polygon: "area", PolyLine: "area", Line: "area", Ink: "ink", Stamp: "area" }, NONE = new Set(["", "Popup", "Link", "Widget", "TrapNet", "PrinterMark", "Watermark"]);
const THING = { FileAttachment: "A file is attached here. It was not opened.", Sound: "A sound recording is attached here. It was not played.", Movie: "A film is attached here. It was not played.", Screen: "A film or sound is placed here. It was not played.", RichMedia: "A film or sound is placed here. It was not played.", "3D": "A 3D model is placed here. It was not opened.", Redact: "Marked to be blacked out." };
const NAMED = { hl: "Highlight", ul: "Underlined", sq: "Underlined", note: "Note", text: "Typed on the page", ink: "Drawn by hand", area: "Marked area" };
/** The same mark as pdf.js reads it, for files and pages the first reading does not manage. */
function second(a) {
  const q = a.quadPoints || [], quads = []; for (let k = 0; k + 7 < q.length; k += 8) quads.push([0, 2, 4, 6].map((j) => [q[k + j], q[k + j + 1]])); const tag = (id) => { const m = /^(\d+)R(\d*)$/.exec(id || ""); return m ? `${m[1]} ${m[2] || 0} R` : id || ""; }, r = a.rect || [], hex = a.color ? "#" + [...a.color].map((v) => Math.round(v).toString(16).padStart(2, "0")).join("") : "";
  return { key: tag(a.id), type: a.subtype || "", kind: KIND[a.subtype], hidden: !!(a.annotationFlags & 34), rect: [Math.min(r[0], r[2]), Math.min(r[1], r[3]), Math.max(r[0], r[2]), Math.max(r[1], r[3])], quads, col: hex, text: (a.contentsObj?.str || "").replace(/\r\n?/g, "\n").trim(), who: (a.titleObj?.str || "").trim(), to: tag(a.inReplyTo), group: a.replyType === "Group", state: !!a.state, when: a.creationDate || a.modificationDate || "", ink: a.inkLists?.map((l) => [...l]) || [], lw: a.borderStyle?.width || 1, op: a.opacity ?? 1 };
}
/** page: letters() of marks.js. list: marks of listed(). Gives {all: comments and bare marks in reading order, seen: how many entries were used}. */
export async function commentsOf(page, list, H = 842) {
  const real = list.filter((o) => !NONE.has(o.type) || (o.text && !/^(Popup|Link|Widget)$/.test(o.type))), by = new Map(real.map((o) => [o.key, o])), made = new Map(), all = [], letter = (k) => /[\p{L}\p{N}\u{F0000}-\u{FFFFD}]/u.test(k.c), solid = (gs) => gs.filter((k) => k.c.trim());
  const root = (o) => { const met = new Set(); while (o.to && by.has(o.to) && by.get(o.to) !== o && !met.has(o.key)) { met.add(o.key); o = by.get(o.to); } return o; }, lines = linesOf(page.g), whole = lines.map((l) => l.s).join(" ");
  const alone = async (o) => (await marksOf(page, [{ ink: [], ...o, hidden: false, text: "", to: "", state: false }], false)).find((m) => !m.flat && m.gs.length); // marks.js knows about odd letters, thin lines and wide pens
  async function words(o) {
    if (!page.g.length || !(o.quads.length || o.kind === "ink" || o.kind === "area")) return null; let gs = [], text = "";
    if (/^(hl|ul|sq|st)$/.test(o.kind)) { gs = pick(page, o.quads); text = joined(linesOf(gs).map((l) => l.s), whole); if (!gs.some(letter) || INDIC.test(text)) { const m = await alone(o); if (m) ({ gs, text } = m); } }
    else if (o.kind === "ink" ? o.lw >= 5 : /^(Square|Circle|Polygon)$/.test(o.type)) { const m = await alone(o); if (m && (o.kind !== "ink" || m.kind === "hl")) ({ gs, text } = m); }
    if (!gs.some(letter) || !text) return null; const w = wholeWords(page.g, gs); if (w.gs === gs) return { gs: solid(gs), text }; const exact = text, ls = linesOf(w.gs); text = joined(ls.map((l) => l.s), whole);
    if (INDIC.test(text)) { const at = (k, f, h) => [k.x + k.d[0] * k.w * f + k.up[0] * h, k.y + k.d[1] * k.w * f + k.up[1] * h], m = await alone({ ...o, type: "Highlight", kind: "hl", quads: ls.map(({ first: a, last: z }) => [at(a, 0, -0.1), at(z, 1, -0.1), at(z, 1, 0.8), at(a, 0, 0.8)]) }); text = m?.text || exact; }
    return { gs: solid(w.gs), text, part: w.part ? exact : "" };
  }
  /** The line of the page that stands beside a mark without words of its own. */
  async function beside(b) {
    const [x, y] = mid(b); let best = null, d = 34; for (const l of lines) { const f = l.first, z = l.last, len = Math.hypot(z.x - f.x, z.y - f.y) + z.w, u = f.d, a = (x - f.x) * u[0] + (y - f.y) * u[1], v = Math.abs(-(x - f.x) * u[1] + (y - f.y) * u[0] - f.size * 0.3), off = Math.max(0, -a, a - len), q = v + off * 0.12; if (q < d && off < 260) { d = q; best = l; } } if (!best) return "";
    if (!INDIC.test(best.s)) return best.s; const f = best.first, z = best.last, q = [f, z].flatMap((k) => [[k.x, k.y - 1], [k.x + k.w, k.y + k.size]]), m = await alone({ key: "l", type: "Highlight", kind: "hl", rect: [0, 0, 1, 1], quads: [corners(boxOf(q))] }); return m?.text || best.s;
  }
  for (const o of real) {
    if (root(o) !== o) continue; const b = o.rect.every(Number.isFinite) ? { x: o.rect[0], y: o.rect[1], x2: o.rect[2], y2: o.rect[3] } : null, w = await words(o), c = { id: uid(), key: o.key, type: o.type, kind: w && o.kind === "ink" ? "hl" : o.kind, who: o.who, text: o.text, when: o.when, hidden: o.hidden, gs: [], words: "", near: "", replies: [], quads: o.quads.length ? o.quads : b ? [corners(b)] : [], cut: o.kind === "st", put: o.type === "Caret" ? o.text : null, lone: !!o.to, state: "open", answer: "" };
    if (w) { c.gs = w.gs; c.words = w.text; c.part = w.part; } if (o.type === "Caret") c.text = ""; made.set(o.key, c); all.push(c);
  }
  for (const o of real) {
    const c = made.get(root(o).key); if (!c || root(o) === o) continue;
    if (o.group) { // one remark made of several marks, such as "take this out, put that in"
      const w = await words(o); if (o.kind === "st") c.cut = true; if (o.type === "Caret") { c.put = c.put || o.text; } if (w && !c.gs.length) { c.gs = w.gs; c.words = w.text; c.part = w.part; c.quads = o.quads; } else if (w) { c.gs = [...c.gs, ...w.gs]; c.words = joined([c.words, w.text], whole); c.part = ""; c.quads = [...c.quads, ...o.quads]; }
      if (o.type === "Caret" || !o.text || o.text === c.text || o.text === c.put) continue; if (!c.text) { c.text = o.text; continue; }
    }
    if (o.text || o.state || !o.group) c.replies.push({ who: o.who, text: o.text || (o.state ? "Set a mark in a PDF program" : "An empty answer"), when: o.when, set: o.state, more: o.group });
  }
  for (const c of all) {
    if (c.text && c.gs.length && flat(c.text) === flat(c.words)) c.text = ""; // some programs write the marked words into the comment
    c.box = c.quads.length ? boxOf(c.quads.flat()) : { x: 0, y: H, x2: 0, y2: H }; c.thing = THING[c.type] || (!c.kind ? "A mark of a kind this page does not know: " + c.type : ""); if (!c.gs.length) c.near = await beside(c.box);
    c.bare = !c.text && !c.replies.length && !c.cut && !c.put && !c.thing && c.type !== "Ink" && c.type !== "Stamp"; if (c.type === "Ink" && c.gs.length && !c.text && !c.replies.length) c.bare = true; // a wide pen along the words
    c.look = !c.gs.length && (c.type === "Ink" || c.type === "Stamp" || (c.bare && c.kind !== "note") || (c.kind === "area" && c.type !== "Line")) && area(c.box) > 0;
    if (c.gs.length) c.sort = Math.min(...c.gs.map((k) => k.i)); else if (page.g.length) { const [x, y] = [c.box.x, c.box.y2]; let d = 1e9; c.sort = 0; for (const k of page.g) if (letter(k)) { const q = Math.hypot((k.x - x) * 0.15, k.y + k.size * 0.7 - y); if (q < d) { d = q; c.sort = k.i - 0.5; } } } else c.sort = -c.box.y2;
    c.gs = c.gs.map((k) => ({ c: k.c, x: k.x, y: k.y }));
  }
  return { all: all.sort((a, b) => a.sort - b.sort), n: real.length };
}

/* ---------- 2. Which page is which ---------- */
const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619); return h >>> 0; };
/** What a page says, short enough to keep for hundreds of pages: every fourth piece of twelve letters, all of them for a page with few words. */
export function printOf(text) { const t = flat(text), all = t.length < 500, h = new Set(); if (t.length < 4) return null; if (t.length < 12) h.add(hash(t)); for (let i = 0; i + 12 <= t.length; i++) { const v = hash(t.slice(i, i + 12)); if (all || !(v & 3)) h.add(v); } return { all, h }; }
/** 0 to 1, or null when one of them has no words. */
export function likeness(a, b) { if (!a || !b) return null; const few = (p, q) => (p.all && !q.all ? [...p.h].filter((v) => !(v & 3)) : [...p.h]), x = few(a, b), y = few(b, a), B = new Set(y); if (!x.length || !y.length) return null; let n = 0; for (const v of x) if (B.has(v)) n++; return n / Math.max(1, Math.min(x.length, y.length) * 0.5 + Math.max(x.length, y.length) * 0.5); }
/** Pages of a copy -> pages of the other: {map: number or -1 for each page, lost: pages of the other that were not found, unsure, odd: not the same report}. */
export function align(A, B) {
  const n = A.length, m = B.length, band = Math.abs(n - m) + 8, S = Array.from({ length: n + 1 }, () => new Float64Array(m + 1)), sc = Array.from({ length: n }, () => new Float64Array(m));
  for (let i = 1; i <= n; i++) for (let j = 1; j <= m; j++) { let s = 0; if (Math.abs(i - j) <= band) { const v = likeness(A[i - 1], B[j - 1]); s = v == null ? 0 : v < 0.3 ? 0 : v; if (s && i === j) s += 0.001; } sc[i - 1][j - 1] = s; S[i][j] = Math.max(S[i - 1][j], S[i][j - 1], s ? S[i - 1][j - 1] + s : 0); }
  const map = Array(n).fill(-1); for (let i = n, j = m; i && j;) { const s = sc[i - 1][j - 1]; if (s && Math.abs(S[i][j] - S[i - 1][j - 1] - s) < 1e-9) { map[--i] = --j; } else if (S[i - 1][j] >= S[i][j - 1]) i--; else j--; }
  const hits = map.filter((v) => v >= 0).length, read = Math.min(A.filter(Boolean).length, B.filter(Boolean).length); let unsure = false;
  // Pages without a twin, between two that have one: as many here as there means they were changed, not taken out.
  for (let i = 0, was = -1; i <= n;) { if (i < n && map[i] >= 0) { was = map[i++]; continue; } let k = i; while (k < n && map[k] < 0) k++; const to = k < n ? map[k] : m, gap = to - was - 1; if (k - i === gap) for (let q = i; q < k; q++) map[q] = was + 1 + q - i; else if (gap && k > i) unsure = true; i = k; if (k >= n) break; }
  const lost = []; for (let j = 0; j < m; j++) if (!map.includes(j)) lost.push(j); return { map, lost, unsure: unsure && n !== m, odd: read > 0 && hits < read * 0.34 };
}

/* ---------- 3. One place, several voices ---------- */
/** Are these two about the same place? Their pages have been compared before. */
export function samePlace(a, b) {
  if (a.gs.length && b.gs.length) { const [s, l] = a.gs.length <= b.gs.length ? [a.gs, b.gs] : [b.gs, a.gs]; if (both(a.box, b.box) <= 0) return false; const n = s.filter((k) => l.some((q) => q.c === k.c && Math.abs(q.x - k.x) < 1.5 && Math.abs(q.y - k.y) < 1.5)).length; return n >= Math.max(2, s.length * 0.5) || n === s.length; }
  if (a.gs.length || b.gs.length || a.kind !== b.kind || !a.quads.length || !b.quads.length) return false; const [x, y] = mid(a.box), [X, Y] = mid(b.box);
  if (a.kind === "note") return a.type === b.type && Math.abs(x - X) <= (a.type === "Caret" ? 6 : 30) && Math.abs(y - Y) <= (a.type === "Caret" ? 6 : 10);
  const n = both(a.box, b.box); return n > 0.6 * (area(a.box) + area(b.box) - n);
}

/* ---------- 4. Words for a comment ---------- */
/** What a comment says, in lines. The words are shown as text and never as anything else. */
const linesFor = (c) => [c.thing, c.type === "Stamp" && "Stamp", c.type === "Ink" && !c.bare && (c.gs.length ? "" : "Drawn by hand"), c.cut && `Take out: ${c.part ? `“${c.part}” in “${c.words}”` : c.words ? `“${c.words}”` : "the words under the line"}`, c.put && `Put in: “${c.put}”`, c.text].filter(Boolean);
const sayOf = (c) => linesFor(c).join("\n"), kindOf = (c) => (c.cut && c.put ? "Replace" : c.cut ? "Take out" : c.put != null ? "Put in" : c.type === "Stamp" ? "Stamp" : c.type === "FileAttachment" ? "Attached file" : c.flat ? "Part of the page" : NAMED[c.kind] || c.type), STATE = { open: "Open", done: "Done", no: "Leave as it is" };
const bareOf = (c) => (c.flat ? { hl: "Highlight, part of the page", ul: "Line under words, part of the page", st: "Line through words, part of the page", ink: "Drawing, part of the page", area: "Shape, part of the page" }[c.kind] || "Part of the page" : c.type === "Caret" ? "A sign for “put in”, but no words" : c.kind === "note" ? "An empty note" : c.kind === "text" ? "An empty text box" : NAMED[c.kind] + ", no comment");

/* ---------- 5. The page ---------- */
function mount(root) {
  let docs = [], ref = null, all = [], bare = [], places = [], who = new Map(), job = false, stopped = false, first = true, cur = null, limit = 60, dirty = false, still = -999, making = false, filt = { state: "", who: "", page: "" }; const split = new Set(), joinedAs = new Set(), wide = matchMedia("(min-width:1000px)");
  const settle = () => { still = performance.now(); };
  // When something new comes under the finger, a second tap or a held key does not count for it.
  const guard = (e) => { if (performance.now() - still < 500 && e.isTrusted && !e.target.closest?.("input,textarea")) { e.preventDefault(); e.stopPropagation(); } };

  /* ---------- Files ---------- */
  const files = el("ol.files"), stack = el("details.plus.cmt-stack", { hidden: true }, el("summary"), files), twins = el("p.small.cmt-twins", { hidden: true }), dz = dropzone({ accept: ".pdf,application/pdf", multi: true, label: "Choose the copies", onfiles: add }), m = meter(), stop = button("Stop", () => { stopped = true; stop.disabled = true; }, ".ghost"), twice = [];
  const equal = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
  async function add(fs) {
    for (const f of fs) { if (!f.pdf) continue; const o = docs.find((d) => d.size === f.size && equal(d.bytes, f.bytes)); if (o) { twice.push([f.name, o.name]); continue; } docs.push({ ...f, id: uid(), next: 0, items: [], prints: [], who: "", alone: 0, lost: [], blind: [] }); }
    twins.replaceChildren(...twice.map(([a, b]) => el("span", {}, a === b ? el("span", {}, "“", el("bdi", {}, a), "” was added twice. It was taken once. ") : el("span", {}, "“", el("bdi", {}, a), "” is the same file as “", el("bdi", {}, b), "”. It was taken once. ")))); twins.hidden = !twice.length;
    if (!docs.length) return busy(false); await pump();
  }
  // Copies that could not be opened are named by the box for the files. The words are kept, because the next copy clears them there and the saved list needs them too.
  const failed = new Set(); new MutationObserver(() => { for (const n of dz.box.querySelectorAll(".fx .bad,.bad:not([hidden])")) if (n.textContent.trim() && !(dz.shut || []).some((f) => n.textContent.includes(`“${f.name}”`))) failed.add(n.textContent.trim()); if (docs.length) look(); }).observe(dz.box, { childList: true, subtree: true });
  const unopened = () => [...failed].filter((t) => !docs.some((d) => t.includes(`“${d.name}”`)));
  dz.others = () => docs.map((d) => d.file);
  function remove(d) {
    const i = docs.indexOf(d); docs.splice(i, 1); if (!docs.length) busy(false); if (cur?.d === d) unview(); shut(d); settle(); group(); toast(`“${d.name}” was taken out of the list.`, { label: "Undo", run: () => { docs.splice(Math.min(i, docs.length), 0, d); busy(true); settle(); group(); } }); (files.offsetParent && files.querySelector(".ib") || dz.box.querySelector(".btn")).focus();
  }

  /* ---------- Reading ---------- */
  async function pump() {
    if (job) return; job = true; stopped = false; stop.disabled = false; look(); let d;
    while (!stopped && (d = docs.find((x) => x.next < x.pages && !x.bad))) { try { await read(d); } catch (e) { console.warn(e); d.bad = errorText(e); } }
    // The answer comes into view once. When copies are added later, what the person is reading stays where it is.
    const lead = first && docs.length > 0, eye = lead ? null : [...rows.querySelectorAll(".cmt-c")].find((n) => n.getBoundingClientRect().bottom > innerHeight * 0.4 && n.getBoundingClientRect().top < innerHeight), top = eye?.getBoundingClientRect().top; if (lead) { stack.open = false; first = false; }
    job = false; m.done(); settle(); group(); if (lead) { s2.scrollIntoView({ block: "start", behavior: "instant" }); head.focus({ preventScroll: true }); } else if (eye) { const n = rows.querySelector(`[data-id="${eye.dataset.id}"]`); if (n) scrollBy({ top: n.getBoundingClientRect().top - top, behavior: "instant" }); } live.textContent = all.length ? say.textContent : docs.length ? "No comments were found." : "";
    if (wide.matches && !cur) { const c = shown()[0]?.show[0]; if (c) view(c); }
  }
  async function read(d) {
    const total = docs.reduce((n, x) => n + x.pages, 0), done = () => docs.reduce((n, x) => n + x.next, 0), found = () => docs.reduce((n, x) => n + x.items.filter((c) => !c.bare).length, 0), tell = () => m.set(done() / total, `Reading “${d.name}”, page ${num(Math.min(d.next + 1, d.pages))} of ${num(d.pages)}. ${plural(found(), "comment")} so far.`); tell(); await tick();
    let l = null; try { l = await listed(d.bytes); } catch (e) { console.warn(e); } const js = await openJs(d.bytes); let t = performance.now();
    try {
      for (; d.next < d.pages && !stopped && docs.includes(d); d.next++) {
        const n = d.next; if (performance.now() - t > 100) { tell(); await tick(); t = performance.now(); } let pg = null, page = { g: [], paths: [], pics: [], keep: [] }, marks = l?.pages[n] || [], js2 = null;
        try { pg = await js.getPage(n + 1); js2 = await pg.getAnnotations({ intent: "any" }).catch(() => null); } catch (e) { console.warn(e); }
        if (js2) { const have = new Set(marks.map((o) => o.key)), more = js2.map(second).filter((o) => !NONE.has(o.type) && !have.has(o.key) && (/ R$/.test(o.key) || !marks.length)); marks = [...marks, ...more]; for (const a of js2) if (a.file?.filename) { const o = marks.find((x) => x.key === second(a).key); if (o) o.file = a.file.filename; } } else if (!l) { d.lost.push(n); continue; } // neither reading worked
        try { if (pg) page = await letters(pg, l?.src(n)); } catch (e) { console.warn(e); d.blind.push(n); }
        const H = pg ? pg.view[3] : 842, got = (await commentsOf(page, marks, H)).all; let part = []; try { part = (await marksOf(page, marks, l?.ours)).filter((x) => x.flat && !x.soft); } catch (e) { console.warn(e); }
        for (const x of part) got.push({ id: uid(), key: "", type: "", flat: true, kind: x.kind, who: "", text: x.kind === "text" ? x.text : "", when: "", gs: x.gs.filter((k) => k.c.trim()).map((k) => ({ c: k.c, x: k.x, y: k.y })), words: x.kind === "text" ? "" : x.text, near: "", replies: [], quads: x.quads, box: boxOf(x.quads.flat()), bare: x.kind !== "text", look: x.kind !== "text" && !x.gs.length, sort: x.sort ?? 0, state: "open", answer: "" });
        const pics = got.filter((c) => c.look && !c.hidden); if (pg && pics.length) try { await snap(pg, pics); } catch (e) { console.warn(e); }
        for (const c of got) { Object.assign(c, { d, n }); const f = marks.find((o) => o.key === c.key)?.file; if (f) c.thing = `The file “${f}” is attached here. It was not opened.`; if (pg && !c.gs.length && !c.near) { const v = pg.getViewport({ scale: 1 }), y = v.convertToViewportPoint(...mid(c.box))[1] / v.height; c.spot = y < 0.34 ? "Near the top of the page" : y < 0.67 ? "Near the middle of the page" : "Near the bottom of the page"; } }
        d.items.push(...got); d.prints[n] = printOf(page.g.map((k) => k.c).join("")); d.alone += page.g.length < 20 ? 1 : 0; pg?.cleanup();
      }
    } finally { await js.loadingTask.destroy(); }
  }
  async function snap(pg, cs) {
    const c = await render(pg, { scale: 2, max: 12e6 }), vp = pg.getViewport({ scale: c.scale }), k = c.scale;
    for (const x of cs) { const b = boxOf(x.quads.flat().map((p) => vp.convertToViewportPoint(...p))), X = Math.max(0, Math.floor(b.x - 6 * k)), Y = Math.max(0, Math.floor(b.y - 6 * k)), w = Math.min(c.width, Math.ceil(b.x2 + 6 * k)) - X, h = Math.min(c.height, Math.ceil(b.y2 + 6 * k)) - Y; if (w < 4 || h < 4) continue; const s = el("canvas"); s.width = w; s.height = h; s.getContext("2d").drawImage(c, X, Y, w, h, 0, 0, w, h); const png = await toBytes(s); x.pic = { png, w: w / k, h: h / k, url: URL.createObjectURL(new Blob([png], { type: "image/png" })) }; s.width = s.height = 0; }
    c.width = c.height = 0;
  }

  /* ---------- Putting the copies together ---------- */
  /** The copy whose page numbers count: as many pages as most of them have, the longer one when it is a draw. */
  function fit() {
    const good = docs.filter((d) => !d.bad && d.prints.length), n = {}; for (const d of good) n[d.pages] = (n[d.pages] || 0) + 1; const best = good.slice().sort((a, b) => n[b.pages] - n[a.pages] || b.pages - a.pages)[0] || null; if (best !== ref) { ref = best; for (const d of docs) { d.al = null; d.move = undefined; } }
    for (const d of good) if (!d.al || d.al.of !== d.prints.length + ref.prints.length * 1e4) { const was = d.al; d.al = { ...(d === ref ? { map: d.prints.map((_, i) => i), lost: [] } : align(d.prints, ref.prints)), from: was?.from, by: was?.by, of: d.prints.length + ref.prints.length * 1e4 }; if (was && JSON.stringify(was.map) !== JSON.stringify(d.al.map)) d.move = undefined; }
    for (const d of good) { const a = d.al; a.off = !a.odd && d !== ref ? a.map.reduce((l, v, i) => (v !== i ? [...l, i] : l), []) : []; a.hit = d.items.filter((c) => a.off.includes(c.n)); d.blank = d.alone > d.pages * 0.6; a.hand = !a.odd && d !== ref && d.pages !== ref.pages && (a.unsure || (d.blank && !a.map.some((v, i) => likeness(d.prints[i], ref.prints[v]) > 0.3))); if (a.hand) { a.off = []; a.hit = d.items.slice(); } }
  }
  const whereOf = (c) => {
    const d = c.d, a = d.al; if (!a) return { key: "p" + c.n, order: c.n, no: c.n }; if (a.odd) return { key: `o${d.id}-${c.n}`, order: 1e5 * (docs.indexOf(d) + 1) + c.n, no: c.n, own: "another" };
    const v = d.move === "own" && a.hand ? c.n + (c.n >= a.from ? a.by : 0) : d.move === "ref" ? a.map[c.n] : c.n; if (v < 0 || v == null) { let p = c.n; while (p >= 0 && a.map[p] < 0) p--; return { key: `x${d.id}-${c.n}`, order: (p < 0 ? -1 : a.map[p]) + 0.5, no: c.n, own: "extra" }; } return { key: "p" + v, order: v, no: v };
  };
  const twinPages = (a, b) => a.d === b.d ? a.n === b.n : likeness(a.d.prints[a.n], b.d.prints[b.n]) >= 0.5;
  function group() {
    if (job) return; // comes at the end of the reading, so that nothing moves under the finger meanwhile
    fit(); const seen = [], made = docs.flatMap((d) => d.items); all = []; bare = [];
    // A copy that went from one person to the next brings the comments of the first along. They are listed once.
    for (const c of made) { c.at = whereOf(c); c.also = []; c.extra = []; }
    const near = (a, b) => ["x", "y", "x2", "y2"].every((k) => Math.abs(a.box[k] - b.box[k]) < 1), keyed = new Map(); for (const c of made) { const k = [c.type, c.kind, c.flat ? "" : nameKey(c.who), flat(c.text) || c.text, c.put || "", c.when].join("\u0001"), l = keyed.get(k) || keyed.set(k, []).get(k), o = l.find((x) => x.d !== c.d && !x.also.includes(c.d) && near(x, c) && (x.at.key === c.at.key || twinPages(x, c)) && (x.gs.length ? twinPages(x, c) : true)); if (o) { o.also.push(c.d); for (const r of c.replies) if (![...o.replies, ...o.extra].some((q) => q.text === r.text && q.who === r.who && q.when === r.when)) o.extra.push({ ...r, d: c.d }); if (o.state === "open" && c.state !== "open") o.state = c.state; if (!o.answer) o.answer = c.answer; } else { l.push(c); seen.push(c); } }
    for (const c of seen) if (c.flat && c.also.length) c.was = true; // the same drawing in several copies: it was there before
    for (const c of seen) if (!c.was) (c.bare && !c.extra.length ? bare : all).push(c); names();
    const pages = new Map(); for (const c of all) (pages.get(c.at.key) || pages.set(c.at.key, []).get(c.at.key)).push(c); places = [];
    for (const cs of [...pages.values()].sort((a, b) => a[0].at.order - b[0].at.order || a[0].n - b[0].n)) {
      const ps = []; for (const c of cs.sort((a, b) => a.sort - b.sort || docs.indexOf(a.d) - docs.indexOf(b.d))) { const p = ps.find((q) => q.cs.every((x) => (x.d === c.d || twinPages(x, c)) && samePlace(x, c))); if (p) p.cs.push(c); else ps.push({ id: uid(), at: c.at, cs: [c] }); } places.push(...ps);
    }
    for (const p of places) { const w = p.cs.slice().sort((a, b) => b.gs.length - a.gs.length)[0]; p.words = w.words; p.near = p.words ? "" : p.cs.find((c) => c.near)?.near || ""; p.spot = p.words || p.near ? "" : p.cs[0].spot || ""; }
    bare.sort((a, b) => a.at.order - b.at.order || a.sort - b.sort); if (filt.who && !who.has(filt.who)) filt.who = ""; if (filt.page && !places.some((p) => p.at.key === filt.page)) filt.page = ""; if (cur && !docs.includes(cur.d)) unview(); asks(); draw(); look();
  }

  /* ---------- People ---------- */
  const personOf = (name, c) => {
    const d = c.d; if (name && !WEAK.test(name.trim())) { const k = nameKey(name); return split.has(k) ? { key: `n:${k}:${d.id}`, name: `${name.replace(/\s+/g, " ").trim()} (${d.name})`, base: name } : { key: "n:" + k, name: name.replace(/\s+/g, " ").trim() }; }
    if (c.also.length) return { key: "?", name: "No name in the files", weak: true }; if (d.who.trim()) return { key: "n:" + nameKey(d.who), name: d.who.trim() }; return { key: "f:" + d.id, name: d.name, weak: true, said: (name || "").trim() };
  };
  function names() {
    who = new Map(); const add = (name, c) => { const p = personOf(name, c); let q = who.get(p.key); if (!q) { q = { ...p, ini: p.weak ? "?" : firsts(p.base || p.name), n: 0 }; who.set(p.key, q); } return q; };
    for (const c of [...all, ...bare]) { c.p = c.flat ? add("", c) : add(c.who, c); c.said = [...c.replies, ...c.extra]; for (const r of c.said) r.p = add(r.who, r.d ? { d: r.d, also: [] } : c); } for (const c of all) for (const p of new Set([c.p, ...c.said.map((r) => r.p)])) p.n++;
    let i = 0; const used = {}; for (const p of who.values()) { p.col = COLOURS[i++ % COLOURS.length]; const k = p.ini, n = (used[k] = (used[k] || 0) + 1); if (n > 1) p.ini += n; }
  }
  const face = (p) => el("i.cmt-face", { style: { background: p.col }, "aria-hidden": "true" }, p.ini), nameless = (d) => all.concat(bare).filter((c) => !c.also.length && (c.d === d && c.p.key === "f:" + d.id || c.said.some((r) => r.p.key === "f:" + d.id)));

  /* ---------- What has to be asked ---------- */
  const askBox = el("div.cmt-asks"); let asked = "";
  function asks() {
    const q = [], byName = new Map(); for (const c of all.concat(bare)) if (!c.flat && c.who && !WEAK.test(c.who.trim())) { const k = nameKey(c.who), v = byName.get(k) || byName.set(k, { name: c.who.trim(), ds: new Set(), shared: false }).get(k); v.ds.add(c.d); if (c.also.length) v.shared = true; }
    for (const d of docs) { const a = d.al; if (!a || d === ref) continue; if (a.odd && d.items.length) q.push({ id: "o" + d.id, no: true, draw: () => [el("p", {}, el("b", {}, el("bdi", {}, d.name)), " does not look like the same report as ", el("bdi", {}, ref.name), ". Its comments stand at the end of the list, with its own page numbers.")] }); if (d.move === undefined && a.hit.length && (a.off.length || a.hand)) q.push({ id: "p" + d.id + a.of, draw: () => pagesAsk(d) }); }
    for (const [k, v] of byName) if (v.ds.size > 1 && !v.shared && !split.has(k) && !joinedAs.has(k)) q.push({ id: "n" + k + v.ds.size, draw: () => [el("p", {}, el("b", {}, `${v.ds.size === 2 ? "Two" : num(v.ds.size)} copies say `, el("bdi", {}, v.name), "."), " Is it the same person?"), el("p.small", {}, [...v.ds].flatMap((d, i) => [i ? ", " : "", el("bdi", {}, d.name)])), el("p.acts", {}, button("Same person", () => { joinedAs.add(k); answered(); }, ""), button("Different people", () => { split.add(k); answered(); }, ".ghost"))] });
    for (const d of docs) if (d.items.some((c) => !c.bare && !c.also?.length && !c.was && (WEAK.test((c.who || "").trim()) || c.replies.some((r) => WEAK.test((r.who || "").trim()))))) q.push({ id: "w" + d.id, draw: () => whoAsk(d) });
    const key = q.map((x) => x.id).join("|"); if (key === asked) return; asked = key; askBox.replaceChildren(...q.map((x) => el("div.cmt-ask", { "data-ask": x.id }, x.draw())));
  }
  function answered() { dirty = true; settle(); group(); live.textContent = "Saved. " + (askBox.querySelector("button,input") ? "There is one more question." : ""); (askBox.querySelector("button,input") || head).focus({ preventScroll: true }); }
  function whoAsk(d) {
    const said = [...new Set(d.items.filter((c) => !c.flat).map((c) => c.who.trim()).filter((s) => s && WEAK.test(s)))], n = d.items.filter((c) => !c.bare && WEAK.test((c.who || "").trim())).length, id = "cmt-w" + d.id; let t;
    return [el("label", { for: id }, el("b", {}, "Who is this? "), el("bdi", {}, d.name)), el("p.small", {}, said.length ? `The file only says “${said[0]}”.` : `${n === 1 ? "1 comment has" : num(n) + " comments have"} no name in this file.`, " Leave it empty to use the name of the file."), el("input", { type: "text", id, value: d.who, maxlength: "80", autocomplete: "off", dir: "auto", placeholder: "Name", oninput: (e) => { d.who = e.target.value; dirty = true; clearTimeout(t); t = setTimeout(group, 350); } })];
  }
  function pagesAsk(d) {
    const a = d.al, A = el("bdi", {}, d.name), R = () => el("bdi", {}, ref.name), n = plural(a.hit.length, "comment"), pages = (l) => (l.length === 1 ? "page " : "pages ") + list(runs(l).map(([x, y]) => (x === y ? num(x + 1) : `${num(x + 1)} to ${num(y + 1)}`))), first = d.pages === ref.pages ? [el("b", {}, A), " has the same number of pages as ", R(), ", but not in the same order. "] : [el("b", {}, A, ` has ${plural(d.pages, "page")}, `), R(), ` has ${num(ref.pages)}. `];
    if (a.hand) {
      const diff = ref.pages - d.pages, no = el("input", { type: "number", id: "cmt-f" + d.id, min: "1", max: String(d.pages), inputmode: "numeric" }), bad = el("p.bad", { hidden: true, role: "alert" });
      return [el("p", {}, first, "Which page makes the difference cannot be seen here. If you know it, its comments get the right page."), el("div.cmt-from", {}, el("label", { for: no.id }, `From which page of this copy on does the page number have to be ${plural(Math.abs(diff), "page")} ${diff > 0 ? "higher" : "lower"}?`), no), bad, el("p.acts", {}, button("Move them", () => { const v = +no.value; if (!(v >= 1 && v <= d.pages) || v - 1 + diff < 0) { bad.textContent = `Type a page from ${num(Math.max(1, 1 - diff))} to ${num(d.pages)}.`; bad.hidden = false; return no.focus(); } a.from = v - 1; a.by = diff; d.move = "own"; answered(); }, ""), button("Leave its page numbers", () => { d.move = "keep"; answered(); }, ".ghost"))];
    }
    const segs = []; for (const i of a.off) { const v = a.map[i], s = segs.at(-1); if (v < 0) continue; if (s && s.b === i - 1 && s.v - s.a === v - i) s.b = i; else segs.push({ a: i, b: i, v }); } const c = a.hit.find((x) => a.map[x.n] >= 0), pair = el("div.cmt-pair"); if (c) thumbs(pair, d, c.n, a.map[c.n]); const span = (x, y) => (x === y ? "page " + num(x + 1) : `pages ${num(x + 1)} to ${num(y + 1)}`), extra = a.map.reduce((l, v, i) => (v < 0 ? [...l, i] : l), []);
    return [el("p", {}, first, a.lost.length > 0 && [`${pages(a.lost).replace(/^p/, "P")} of the longer one ${a.lost.length === 1 ? "was" : "were"} not found in it. `.replace("the longer one", ref.name)], extra.length > 0 && `Its ${pages(extra)} ${extra.length === 1 ? "is" : "are"} not in the other. `, segs.length > 0 && `Its ${list(segs.slice(0, 4).map((s) => `${span(s.a, s.b)} ${s.a === s.b ? "looks" : "look"} like ${span(s.v, s.v + s.b - s.a)}`))}${segs.length > 4 ? ", and so on" : ""}. `, `${n} of this copy ${a.hit.length === 1 ? "stands" : "stand"} there.`), pair, el("p.acts", {}, button("Move them to the matching page", () => { d.move = "ref"; answered(); }, ""), button("Leave its page numbers", () => { d.move = "keep"; answered(); }, ".ghost"))];
  }
  const runs = (l) => l.reduce((r, v) => { const s = r.at(-1); if (s && s[1] === v - 1) s[1] = v; else r.push([v, v]); return r; }, []);
  async function thumbs(box, d, n, v) {
    for (const [x, i] of [[d, n], [ref, v]]) { const f = el("figure", {}, el("div"), el("figcaption", {}, `Page ${num(i + 1)}, `, el("bdi", {}, x.name))); box.append(f); try { const js = await openJs(x.bytes); try { const c = await render(await js.getPage(i + 1), { width: 300 }); c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${i + 1} of ${x.name}`); f.firstChild.append(c); } finally { js.loadingTask.destroy(); } } catch (e) { console.warn(e); } }
  }

  /* ---------- The list ---------- */
  const head = el("h2", { tabindex: "-1" }, "2. The comments"), say = el("p.cmt-say"), warn = el("div.cmt-warn"), left = el("p.cmt-left", { role: "status" }), states = el("div.tools.cmt-chips.cmt-row", { role: "group", "aria-label": "Show by state" }), folk = el("div.tools.cmt-chips", { role: "group", "aria-label": "Show one person" }), pageSel = el("select", { id: "cmt-page", onchange: () => { filt.page = pageSel.value; limit = 60; draw(); } }), pageRow = el("div.cmt-pages", {}, el("label", { for: "cmt-page" }, "Page"), pageSel), sift = el("div.cmt-sift", { id: "cmt-sift" }, folk, pageRow), siftB = el("button.btn.ghost.small.cmt-sb", { type: "button", "aria-expanded": "false", "aria-controls": "cmt-sift", onclick: () => { const on = !sift.classList.contains("cmt-up"); sift.classList.toggle("cmt-up", on); siftB.setAttribute("aria-expanded", String(on)); settle(); } }, "Filter"), only = el("div.cmt-only"), bar = el("div.cmt-bar", {}, states, siftB), rows = el("div.cmt-list"), more = button("Show more", () => { const n = limit; limit += 60; settle(); draw(); rows.querySelectorAll(".cmt-place")[n]?.querySelector("button")?.focus({ preventScroll: true }); }), fold = el("details.plus.cmt-bare"), live = el("span.vh", { role: "status" });
  const pageName = (at, d) => (at.own ? `Page ${num(at.no + 1)} of ${d.name}` : "Page " + num(at.no + 1)), fits = (c) => (!filt.state || c.state === filt.state || c.held) && (!filt.who || c.p.key === filt.who || c.said.some((r) => r.p.key === filt.who));
  const shown = () => places.filter((p) => !filt.page || p.at.key === filt.page).map((p) => ({ p, show: p.cs.filter(fits) })).filter((x) => x.show.length), order = () => shown().flatMap((x) => x.show);
  const chip = (on, kids, go, box) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(on), onclick: () => { for (const c of all) c.held = false; go(); limit = 60; draw(); box.querySelector("[aria-pressed=true]")?.focus({ preventScroll: true }); } }, kids);
  function chips() {
    const n = (s) => all.filter((c) => c.state === s).length; states.replaceChildren(...[["", "All", all.length], ...Object.keys(STATE).map((s) => [s, STATE[s], n(s)]).filter(([s, , k]) => k || filt.state === s)].map(([s, t, k]) => chip(filt.state === s, `${t} ${num(k)}`, () => { filt.state = s; }, states))); const ps = [...who.values()].filter((p) => p.n);
    folk.hidden = ps.length < 2; folk.replaceChildren(chip(!filt.who, "Everybody", () => { filt.who = ""; }, folk), ...ps.map((p) => chip(filt.who === p.key, [face(p), el("bdi", {}, p.name)], () => { filt.who = p.key; }, folk)));
    siftB.hidden = ps.length < 2 && new Set(places.map((p) => p.at.key)).size < 2; const drop = (t, face1, go) => el("button.btn.small", { type: "button", "aria-label": `Only ${t}. Show all again`, onclick: () => { go(); limit = 60; settle(); draw(); (only.querySelector("button") || siftB).focus({ preventScroll: true }); } }, face1, el("span", {}, "Only ", el("bdi", {}, t)), el("span", { "aria-hidden": "true" }, "×")), pw = filt.who && who.get(filt.who), pp = filt.page && places.find((p) => p.at.key === filt.page);
    only.replaceChildren(...[pw && drop(pw.name, face(pw), () => { filt.who = ""; }), pp && drop(pageName(pp.at, pp.cs[0].d).replace(/^P/, "p"), null, () => { filt.page = ""; })].filter(Boolean)); const done = n("done") + n("no"); left.textContent = !all.length ? "" : `${num(n("done"))} of ${num(all.length)} done${n("no") ? `, ${num(n("no"))} left as ${n("no") === 1 ? "it is" : "they are"}` : ""}.${done === all.length ? " Nothing is open." : ""}`;
  }
  function draw() {
    chips(); const pg = new Map(places.map((p) => [p.at.key, pageName(p.at, p.cs[0].d)])); pageRow.hidden = pg.size < 2; pageSel.replaceChildren(el("option", { value: "" }, "All pages"), ...[...pg].map(([k, t]) => el("option", { value: k, selected: k === filt.page }, t)));
    const s = shown(), kids = []; let last = ""; for (const x of s.slice(0, limit)) { if (x.p.at.key !== last) { last = x.p.at.key; kids.push(el("h3", { dir: "auto" }, pageName(x.p.at, x.p.cs[0].d), x.p.at.own === "extra" && el("small", {}, "This page is not in the others."))); } kids.push(place(x)); }
    if (!s.length && all.length) kids.push(el("p.cmt-none", {}, "Nothing here with this choice.")); rows.replaceChildren(...kids); more.hidden = s.length <= limit; if (cur) mark(); bareList();
  }
  const quote = (t, n = 220) => el("span", { dir: "auto" }, `“${short(t, n)}”`);
  function place({ p, show }) {
    const rest = p.cs.length - show.length, voices = new Set(p.cs.map((c) => c.p.key)).size;
    return el("article.cmt-place", {}, el("button.cmt-words", { type: "button", onclick: () => view(show[0], true) }, p.words ? quote(p.words) : p.near ? el("span", {}, "Beside ", quote(p.near, 40)) : el("span", {}, p.spot || "On the page"), el("u", {}, "Show the page")), show.map((c) => card(c, p)), (rest > 0 || voices > 1) && el("p.small.cmt-rest", {}, rest > 0 ? `${plural(rest, "more comment")} at this place, not shown with this choice.` : `${people(voices)} at this place.`));
  }
  function long(t) { const g = t.length > 900 ? graphs(t) : null, s = el("p.cmt-t", { dir: "auto" }, g && g.length > 800 ? short(t, 500) : t); return g && g.length > 800 ? [s, el("button.lnk", { type: "button", onclick: (e) => { s.textContent = t; e.target.remove(); s.tabIndex = -1; s.focus({ preventScroll: true }); } }, `Show all ${num(g.length)} letters`)] : [s]; }
  const meta = (c) => [dayOf(c.when), c.hidden && "hidden in the file", c.flat && "typed onto the page, so the file gives no name", c.p.weak && c.p.said && `the file says “${c.p.said}”`, c.at.no !== c.n && `page ${num(c.n + 1)} in ${c.d.name}`, c.d.al?.off?.includes(c.n) && c.d.move !== "ref" && "page number of its own copy", c.lone && "an answer to a comment that is not in this file", c.also.length && `also in ${list(c.also.map((d) => d.name))}`].filter(Boolean).join(" · ");
  function card(c, p) {
    const own = c.gs.length > 0 && !c.cut && flat(c.words) !== flat(p.words), id = "cmt-a" + c.id, bs = Object.entries(STATE).map(([s, t]) => el("button", { type: "button", "aria-pressed": String(c.state === s), "aria-label": `${t}: ${c.p.name}, ${short(sayOf(c), 60)}`, onclick: () => set(s) }, t)), n = el("div.cmt-c", { "data-id": c.id, "data-state": c.state });
    const set = (s) => { if (c.state === s) return; c.held = !!filt.state; c.state = s; dirty = true; n.dataset.state = s; bs.forEach((b, i) => b.setAttribute("aria-pressed", String(Object.keys(STATE)[i] === s))); chips(); }, box = el("div.cmt-answer", { hidden: !c.answer }, el("label", { for: id }, "Your answer, for the list only"), el("input", { type: "text", id, value: c.answer, maxlength: "500", autocomplete: "off", dir: "auto", oninput: (e) => { c.answer = e.target.value; dirty = true; } })), open = el("button.lnk", { type: "button", hidden: !!c.answer, "aria-label": "Write an answer: " + short(sayOf(c), 60), onclick: () => { box.hidden = false; open.hidden = true; box.querySelector("input").focus(); } }, "Write an answer");
    const line = meta(c); n.append(el("div.cmt-who", {}, face(c.p), el("p", {}, el("b", {}, el("bdi", {}, c.p.name)), line && el("small", { dir: "auto" }, line))), el("div.cmt-body", {}, own && el("p.cmt-own", {}, "About ", quote(c.words, 160)), c.pic && el("img", { src: c.pic.url, alt: linesFor(c)[0] || "The marked place", loading: "lazy" }), linesFor(c).flatMap(long), c.said.map((r) => el("div.cmt-re", {}, el("div.cmt-who", {}, face(r.p), el("p", {}, el("b", {}, el("bdi", {}, r.p.name)), el("small", {}, [r.set ? "mark set in a PDF program" : r.more ? "belongs to the comment" : "answer", dayOf(r.when)].filter(Boolean).join(" · ")))), long(r.text))), el("div.cmt-do", {}, el("div.cmt-state", { role: "group", "aria-label": "State" }, bs), open), box)); return n;
  }
  function bareList() {
    const l = bare.filter((c) => !filt.who || c.p.key === filt.who), was = fold.open; fold.hidden = !l.length; if (!l.length) return; let n = 200; const ul = el("ul"), put = () => { ul.replaceChildren(...l.slice(0, n).map((c) => el("li", {}, face(c.p), el("div", {}, el("p", {}, el("b", {}, pageName(c.at, c.d)), " · ", el("bdi", {}, c.p.name), " · ", bareOf(c)), c.words ? el("p.cmt-t", {}, quote(c.words)) : c.pic ? el("img", { src: c.pic.url, alt: "The marked place", loading: "lazy" }) : c.near && el("p", {}, "Beside ", quote(c.near, 40)), el("button.lnk", { type: "button", "aria-label": `Show page ${c.n + 1} of ${c.d.name}`, onclick: () => view(c, true) }, "Show the page")))), l.length > n && el("li", {}, button("Show more", () => { n += 200; settle(); put(); }))); }; put();
    fold.replaceChildren(el("summary", {}, `${plural(l.length, "mark")} without a comment`), ul); fold.open = was;
  }

  /* ---------- The page large, with the marks of everybody ---------- */
  let vs = 0, vd = null, on = null, zoom = 1, layer = null; const vname = el("b", { dir: "auto" }), vpos = el("span", { role: "status" }), scr = el("div.cmt-scr", { tabindex: "0", role: "region", "aria-label": "Page" }), vsay = el("div.cmt-vsay"), ib = (t, l, f) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: f }, t), bigger = (k) => { zoom = Math.min(4, Math.max(1, zoom * k)); if (cur) view(cur); }, less = ib("−", "Smaller", () => bigger(1 / 1.4)), plus = ib("+", "Bigger", () => bigger(1.4)), prev = button("Previous", () => go(-1), ".ghost"), next = button("Next", () => go(1), ".ghost");
  const pane = el("div.cmt-view", { hidden: true }, el("div.cmt-vh", {}, el("p", {}, vname, vpos), less, plus), scr, vsay, el("div.cmt-vf", {}, prev, next, button("Back to the list", () => full.close(), ""))), dock = el("div.cmt-dock", {}, pane);
  const full = el("dialog.cmt-full", { "aria-label": "The page with its comments", onclose: () => { if (!full.contains(pane)) return; const c = cur; dock.append(pane); unview(); settle(); const r = c && cardOf(c); if (r) { r.scrollIntoView({ block: "center" }); r.closest(".cmt-place").querySelector("button").focus({ preventScroll: true }); } } });
  const cardOf = (c) => rows.querySelector(`[data-id="${c.id}"]`), mark = () => { rows.querySelectorAll(".cmt-now").forEach((n) => n.classList.remove("cmt-now")); if (cur) cardOf(cur)?.classList.add("cmt-now"); };
  function shut(d) { if (d && vd?.d !== d) return; vs++; vd?.js.loadingTask.destroy(); vd = null; on = null; scr.replaceChildren(); }
  function unview() { vs++; cur = null; if (full.open) full.close(); pane.hidden = true; mark(); }
  function go(n) { const l = order(), c = l[l.indexOf(cur) + n]; if (!c) return; const i = shown().findIndex((x) => x.show.includes(c)); if (i >= limit) { limit = i + 30; draw(); } view(c, true); }
  async function view(c, asked) {
    const me = ++vs, l = order(), i = l.indexOf(c); cur = c; mark(); if (asked && wide.matches) cardOf(c)?.scrollIntoView({ block: "nearest" });
    vname.textContent = c.d.name; vpos.textContent = `Page ${num(c.n + 1)}${i >= 0 ? `. Comment ${num(i + 1)} of ${num(l.length)}` : ""}`; prev.disabled = i <= 0; next.disabled = i < 0 || i >= l.length - 1; pane.hidden = false; less.disabled = zoom <= 1; plus.disabled = zoom >= 4;
    vsay.replaceChildren(el("div.cmt-who", {}, face(c.p), el("p", {}, el("b", {}, el("bdi", {}, c.p.name)))), el("p.cmt-t", { dir: "auto" }, short(sayOf(c) || bareOf(c), 400)), ...c.said.map((r) => el("p.cmt-t", { dir: "auto" }, `${r.p.name}: ${short(r.text, 200)}`)));
    if (!wide.matches && !full.open) { full.append(pane); full.showModal(); settle(); scr.focus(); }
    try {
      const W = scr.clientWidth, key = [c.d.id, c.n, zoom, W].join();
      if (on?.key !== key) {
        if (on?.at !== c.d.id + c.n) { on = null; scr.replaceChildren(el("p.cmt-wait", {}, "Drawing the page…")); } if (vd?.d !== c.d) { const o = vd; vd = null; o?.js.loadingTask.destroy(); const js = await openJs(c.d.bytes); if (me !== vs) return void js.loadingTask.destroy(); vd = { d: c.d, js }; }
        const pg = await vd.js.getPage(c.n + 1), base = pg.getViewport({ scale: 1 }), k = (Math.max(200, W - 2) / base.width) * zoom, cv = await render(pg, { scale: k * Math.min(2.5, devicePixelRatio || 1), max: 12e6 }); if (me !== vs) return;
        cv.setAttribute("role", "img"); cv.setAttribute("aria-label", `Page ${c.n + 1} of ${c.d.name}`); layer = el("div.cmt-marks"); scr.replaceChildren(el("div.cmt-pg", { style: { width: base.width * k + "px", height: base.height * k + "px" } }, cv, layer)); on = { key, at: c.d.id + c.n, vp: pg.getViewport({ scale: k }) };
      }
      const here = [...all, ...bare].filter((x) => x !== c && x.at.key === c.at.key && (x.d === c.d ? x.n === c.n : twinPages(x, c))); let first = null;
      layer.replaceChildren(...[...here, c].flatMap((x) => { const bs = x.quads.slice(0, 100).map((q) => boxOf(q.map((p) => on.vp.convertToViewportPoint(...p)))), t = bs[0]; if (!t) return []; const l = bs.map((b) => el("i" + (x === c ? ".cmt-cur" : ""), { style: { left: b.x - 2 + "px", top: b.y - 2 + "px", width: b.x2 - b.x + 4 + "px", height: b.y2 - b.y + 4 + "px", borderColor: x.p.col } })); if (x === c) first = l[0]; const e = Math.max(...bs.map((b) => b.x2)); return [...l, !x.bare && el("s", { style: { left: Math.min(e - 10 + (first ? 0 : here.filter((y) => !y.bare && samePlace(y, c)).indexOf(x) + 1) * 22, on.vp.width - 24) + "px", top: Math.max(0, t.y - 19) + "px", background: x.p.col }, title: x.p.name }, x.p.ini)]; }).filter(Boolean));
      const a = first?.getBoundingClientRect(), b = scr.getBoundingClientRect(); if (a) { scr.scrollTop += a.top - b.top - b.height / 3; if (a.left < b.left + 8 || a.right > b.right - 8) scr.scrollLeft += a.left - b.left - 20; }
    } catch (e) { if (me !== vs) return; console.warn(e); on = null; scr.replaceChildren(el("p.bad", {}, "This page could not be shown.")); }
  }
  let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { if (cur && !pane.hidden && on && !on.key.endsWith("," + scr.clientWidth)) view(cur); }, 200); });
  wide.addEventListener("change", () => { if (!cur) return; if (wide.matches && full.open) { const c = cur; dock.append(pane); full.close(); view(c); } else if (!wide.matches) unview(); });
  addEventListener("keydown", (e) => { const s = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (!s || !cur || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || e.target.closest?.("input,textarea,select,summary") || (document.querySelector("dialog[open]") || full) !== full || (zoom > 1 && e.target === scr) || !(root.contains(e.target) || full.contains(e.target) || e.target === document.body)) return; e.preventDefault(); go(s); });

  /* ---------- Saving ---------- */
  const res = el("div.plate.out", { hidden: true }), xlsB = button("Make Excel file", () => make("xlsx"), ""), docB = button("Make Word file", () => make("docx"), ".ghost"), read1 = () => docs.filter((d) => !d.bad), title = () => (read1().length > 1 ? `Comments from ${num(read1().length)} copies` : "Comments: " + stem((read1()[0] || docs[0]).name)), named = () => (read1().length > 1 ? `comments from ${read1().length} copies` : stem((read1()[0] || docs[0]).name) + "-comments");
  const about = () => {
    const l = [`${plural(all.length, "comment")} from ${people([...who.values()].filter((p) => p.n).length)}.`, "The names are the ones in the files, or those typed on this page. Whoever set up a program may have typed any name.", "States and answers were added in this list. They are not in the copies."]; for (const d of docs) l.push(`${d.name}: ${d.bad ? "not read. " + d.bad : `${plural(d.pages, "page")}, ${plural(d.items.filter((c) => !c.bare && !c.was).length, "comment")}${d.items.some((c) => c.bare && !c.was) ? `, ${plural(d.items.filter((c) => c.bare && !c.was).length, "mark")} without a comment` : ""}.`}`);
    for (const [a, b] of twice) l.push(`${a}: the same file as ${b}, taken once.`); return [...l, ...notes().map((n) => n.t)];
  };
  /** What was not read, or not surely, in words. */
  function notes() {
    const l = [], q = (d) => `“${d.name}”`; for (const d of docs) {
      if (d.bad) { l.push({ t: `Not read: ${q(d)}. ${d.bad}` }); continue; } if (!job && !d.bad && d.next < d.pages) l.push({ t: `You stopped at page ${num(d.next)} of ${num(d.pages)} of ${q(d)}. Later pages were not read.`, go: true }); if (d.lost.length) l.push({ t: `Not read in ${q(d)}: ${list(d.lost.map((n) => "page " + num(n + 1)))}.` }); if (d.blind.length) l.push({ t: `The words of ${list(d.blind.map((n) => "page " + num(n + 1)))} in ${q(d)} could not be read. Its comments are here, but without the marked words.` });
      const drawn = d.items.filter((c) => c.flat && !c.was), typed = drawn.filter((c) => !c.bare).length; if (drawn.length) l.push({ t: `Lines, highlights and words that were drawn onto the page have no name. ${num(drawn.length)} of them ${drawn.length === 1 ? "was" : "were"} found in ${q(d)}.${typed ? ` ${num(typed)} with typed words ${typed === 1 ? "is" : "are"} in the list.` : ""}` });
      if (!d.bad && d.next >= d.pages && !d.items.some((c) => !c.was) && !job) l.push({ t: `${q(d)} has no comments inside.${d.blank ? " It is a scan, so they may be written on the paper. Look through its pages yourself." : " If you expected some, the program may keep them apart. Ask for the file saved with its comments."}` });
    } const was = docs.flatMap((d) => d.items).filter((c) => c.was).length; if (was) l.push({ t: `${plural(was, "mark")} drawn onto the page ${was === 1 ? "is" : "are"} the same in several copies, so ${was === 1 ? "it was" : "they were"} there before. ${was === 1 ? "It is" : "They are"} not in the list.` });
    for (const f of dz.shut || []) if (!docs.some((d) => d.name === f.name)) l.push({ t: `“${f.name}” is locked and was not read.` }); for (const t of unopened()) l.push({ t: "Not read: " + t }); return l;
  }
  const sig = () => JSON.stringify([all.map((c) => [c.id, c.state, c.answer, c.p.name, c.at.key]), docs.map((d) => d.id)]);
  async function make(kind) {
    if (making || !docs.length) return; making = true; res.used = sig(); look(); m.set(0.3, "Making the list…"); await tick();
    try { const data = kind === "xlsx" ? await excel() : await word(), name = `${named()}.${kind}`; m.done(); dirty = false; results(res, [out(name, data)], { note: `${plural(all.length, "comment")}${bare.length ? ` and ${plural(bare.length, "mark")} without a comment` : ""}, with names, pages, states and answers. The copies stay as they are, and separate.` }); } catch (e) { m.fail(e); } making = false; look();
  }
  const file = (c) => list([c.d, ...c.also].map((d) => d.name)), pageCell = (at) => (at.own ? { t: String(at.no + 1) + " (own page of this file)", text: true } : { t: String(at.no + 1) });
  /** Marks without a comment, one pack for each page and person. */
  const packs = () => { const m = new Map(); for (const c of bare) { const k = [c.at.key, c.p.key, c.n, file(c)].join("|"); (m.get(k) || m.set(k, []).get(k)).push(c); } return [...m.values()]; };
  async function excel() {
    const { xlsxOf } = await import("./office-out.js"), T = (t, o) => ({ t: String(t ?? ""), text: true, table: true, ...o }), H = (l) => l.map((t) => T(t, { bold: true })), rowsX = [H(["No.", "Page", "Words", "Person", "Comment", "Kind", "State", "Answer", "Date", "File", "Page in the file"])]; let n = 0;
    const cut = (s) => { const r = []; for (let i = 0; i < s.length;) { let e = Math.min(s.length, i + 31000); if (e < s.length && /[\uDC00-\uDFFF\u0300-\u036F\u200D]/.test(s[e])) e--; r.push(s.slice(i, e)); i = e; } return r.length ? r : [""]; }; // one cell holds 32,767 letters
    const put = (a, text, b) => cut(text).forEach((t, i) => rowsX.push([...a, T(t), ...(i ? [T("goes on")] : b)]));
    for (const p of places) { n++; for (const c of p.cs) { const w = c.words || (c.near ? "Beside: " + c.near : c.spot || ""), a = (q) => [{ t: String(n), table: true }, { ...pageCell(p.at), table: true }, T(w.slice(0, 31000)), T(q.name)]; put(a(c.p), sayOf(c), [T(kindOf(c)), T(STATE[c.state]), T(c.answer), T(dayOf(c.when)), T(file(c)), { t: String(c.n + 1), table: true }]); for (const r of c.said) put(a(r.p), r.text, [T(r.set ? "Mark of a PDF program" : r.more ? "Belongs to the comment" : "Answer to " + c.p.name), T(""), T(""), T(dayOf(r.when)), T(r.d ? r.d.name : file(c)), { t: String(c.n + 1), table: true }]); } }
    const sheets = [{ name: "Comments", rows: rowsX }]; if (bare.length) sheets.push({ name: "Marks without a comment", rows: [H(["Page", "Words", "Person", "Marks", "Kind", "Date", "File", "Page in the file"]), ...packs().flatMap((l) => { const c = l[0], one = (f) => [...new Set(l.map(f).filter(Boolean))].join(", "); return cut(l.map((x) => x.words || (x.near ? "Beside: " + x.near : x.spot || "")).filter(Boolean).join(" | ")).map((t, i) => [{ ...pageCell(c.at), table: true }, T(t), T(c.p.name), T(i ? "goes on" : l.length === 1 ? "1 mark, no comment" : `${num(l.length)} marks, no comment`), T(one(bareOf)), T(one((x) => dayOf(x.when))), T(file(c)), { t: String(c.n + 1), table: true }]); })] });
    return xlsxOf([...sheets, { name: "About this list", rows: about().map((t) => [T(t)]) }]);
  }
  async function word() {
    const { docxOf } = await import("./office-out.js"), W = 841.89, H = 595.28, X = 42, R = { fam: "sans", size: 9.5 }, bs = []; let y = 40; /* The mark at both ends keeps the full stop of a line from right to left on its side. */ const rtl = (s) => (s || "\u00A0").split("\n").map((l) => (/^[^\p{L}]*[\u0590-\u08FF]/u.test(l) ? "\u200F" + l + "\u200F" : l)).join("\n"), run = (s, o) => ({ ...R, s: rtl(s), ...o }), put = (s, sz, gap, o = {}) => { y += gap + sz; bs.push({ type: o.head ? "h" : "p", head: o.head || 0, runs: [run(s, { size: sz, bold: !!o.head, color: o.color || "#000000" })], size: sz, x: X, x2: W - X, y, y2: y, left: X, n: 1, align: "left" }); }, cell = (rs, o) => ({ cs: 1, rs: 1, runs: rs, ...o });
    const table = (wd, headRow, cells) => { let x = X; const k = (W - 2 * X) / wd.reduce((a, b) => a + b), cols = wd.map((v) => ({ a: x, b: (x += v * k) })); y += 6; bs.push({ type: "table", ruled: true, head: true, cols, cells: [headRow.map((t) => cell([run(t, { bold: true })])), ...cells], x: X, x2: W - X, y, y2: (y += 20) }); };
    put(title(), 18, 0, { head: 1 }); for (const t of about()) put(t, 9.5, 3, { color: "#444444" }); const cells = [], pics = []; for (const p of places) {
      const lines = p.cs.flatMap((c) => [{ c, p: c.p, t: sayOf(c) }, ...c.said.map((r) => ({ c, r, p: r.p, t: r.text }))]); lines.forEach(({ c, r, p: q, t }, i) => { if (!r && c.pic) pics.push(c); const own = !r && c.gs.length && !c.cut && flat(c.words) !== flat(p.words);
        cells.push([i ? null : cell([run((p.at.own ? `${p.at.no + 1}, own page of ${p.cs[0].d.name}` : String(p.at.no + 1)), { bold: true })], { rs: lines.length }), i ? null : cell([run(p.words || (p.near ? "Beside: " + p.near : p.spot), { color: "#444444" })], { rs: lines.length }), cell([run(q.name, { bold: true }), run("\n" + [r ? (r.set ? "mark of a PDF program" : "answer") : "", dayOf((r || c).when), q.weak ? "" : file(c), c.at.no !== c.n ? `page ${c.n + 1} there` : ""].filter(Boolean).join(", "), { size: 8, color: "#444444" })]), cell([...(own ? [run(`About: ${c.words}\n`, { color: "#444444" })] : []), run(t), ...(!r && c.pic ? [run(`\nPicture ${pics.length} below`, { color: "#444444" })] : [])]), cell(r ? [run("")] : [run(STATE[c.state], { bold: true }), ...(c.answer ? [run("\n" + c.answer)] : [])])]); }); }
    if (cells.length) table([48, 190, 140, 300, 110], ["Page", "Words", "Person", "Comment", "State and answer"], cells);
    if (pics.length) { put("Pictures", 14, 14, { head: 2 }); pics.forEach((c, i) => { put(`Picture ${i + 1}. ${pageName(c.at, c.d)}, ${c.p.name}`, 9.5, 8); const k = Math.min(1, 420 / c.pic.w, 260 / c.pic.h); bs.push({ type: "pic", png: c.pic.png, x: X, x2: X + c.pic.w * k, y, y2: (y += c.pic.h * k) }); }); }
    if (bare.length) { put("Marks without a comment", 14, 14, { head: 2 }); table([48, 330, 150, 170], ["Page", "Words", "Person", "Kind"], bare.map((c) => [cell([run(pageCell(c.at).t, { bold: true })]), cell([run(c.words || (c.near ? "Beside: " + c.near : c.spot || ""))]), cell([run(c.p.name)]), cell([run(bareOf(c))])])); }
    return docxOf([{ w: W, h: H, blocks: bs }], { breaks: false, title: title() });
  }

  /* ---------- Bringing the page up to date ---------- */
  function look() {
    const n = all.length, open = docs.length > 0, ps = new Set(places.map((p) => p.at.key)).size, many = places.filter((p) => p.cs.length > 1).length, said = all.reduce((k, c) => k + c.said.length, 0);
    files.replaceChildren(...docs.map((d) => { const k = d.items.filter((c) => !c.bare && !c.was).length, b = d.items.filter((c) => c.bare && !c.was).length, moved = d.move && d.al?.hit.length; return el("li", {}, el("span", {}, el("b", {}, el("bdi", {}, d.name)), el("i" + (d.bad ? ".bad" : ""), {}, d.bad || [size(d.size), plural(d.pages, "page"), d.wasLocked && "opened with its password", d.next >= d.pages && (k ? plural(k, "comment") : b ? `no comments, ${plural(b, "mark")}` : "no comments"), moved && (d.move === "keep" ? "keeps its own page numbers" : "comments moved to the matching page")].filter(Boolean).join(" · ")), moved ? el("button.lnk", { type: "button", "aria-label": "Ask again about the pages of " + d.name, onclick: () => { d.move = undefined; asked = ""; settle(); group(); askBox.querySelector(`[data-ask^="p${d.id}"] button`)?.focus(); } }, "Change") : ""), el("button.ib", { type: "button", disabled: job, "aria-label": "Remove " + d.name, onclick: () => remove(d) }, "×")); }));
    stack.hidden = !open; stack.firstChild.textContent = docs.length === 1 ? "1 copy" : num(docs.length) + " copies"; if (!docs.length) first = true; if (first) stack.open = docs.length < 4;
    s2.hidden = !open || (job && first); askBox.inert = job; say.textContent = !n ? "No comments were found." : `${plural(n, "comment")} from ${people([...who.values()].filter((p) => p.n).length)}. ${ps === 1 ? "1 page has one" : num(ps) + " pages have one"}${many ? `, ${many === 1 ? "1 place has" : num(many) + " places have"} several` : ""}.${said ? ` ${plural(said, "answer")} below them.` : ""}`;
    const w = open && !job ? notes() : []; warn.hidden = !w.length; warn.replaceChildren(...w.map((x) => el("p", {}, x.t, " ", x.go && button("Read the rest", pump, ".ghost.small"))));
    honest.hidden = bar.hidden = only.hidden = sift.hidden = !n; stop.hidden = !job; two.hidden = !n && !bare.length; dock.hidden = !n && !bare.length;  xlsB.hidden = docB.hidden = job || !(n || bare.length); xlsB.disabled = docB.disabled = making; run.hidden = !open || (xlsB.hidden && stop.hidden && m.box.hidden);
  }
  const honest = el("p.small", {}, "The names are the ones in the files. Whoever set up the program may have typed any name."), two = el("div.cmt-two", {}, el("div", {}, rows, more, fold), dock), s2 = el("section.step", { hidden: true }, head, say, honest, warn, askBox, left, bar, only, sift, two), run = el("section.step.run", { hidden: true }, el("p.acts", {}, xlsB, docB, stop), m.box, live);
  const plate = el("div.plate.work.cmt", {}, el("section.step", {}, el("h2", {}, "1. Add the copies that came back"), dz.box, el("p.small", {}, "This reads PDF. Save a Word file as PDF with its comments first."), stack, twins), s2, run); for (const n of [plate, full]) n.addEventListener("click", guard, true); plate.addEventListener("keydown", (e) => { if (e.repeat && (e.key === "Enter" || e.key === " ") && e.target.closest("button")) e.preventDefault(); }, true);
  root.append(plate, res, full); trackLate(res, root, sig); addEventListener("beforeunload", (e) => { if (dirty && docs.length) e.preventDefault(); }); look();
  return { take: dz.take };
}
export default { "collect-comments": { mount } };
