// Search many PDFs at once. Files are opened one at a time and only their words are kept, so a big pile stays light.
// A page is opened again when somebody asks to see it, and the match is marked on it.
import { L, langSelect, glue, el, items, readPage, render, plural, tick, uid, UserError } from "./core.js";
import { dropzone, meter, busy, toast, askPassword, errorText } from "./ui.js";
import { button, keepLang } from "./kit.js";
import { share, mend, mends, starts, guess, doubts, loose, varied, whole as syllables, turned, hidden, lettersOf, latin } from "./indic.js";

const matches = (n) => `${n.toLocaleString("en-IN")} ${n === 1 ? "match" : "matches"}`;
const isAre = (n) => (n === 1 ? "is" : "are"), wasWere = (n) => (n === 1 ? "was" : "were");
const PJ = new URL("../vendor/pdfjs/", import.meta.url).href;
const SLOW = 90000; // a file that gives no page for this long is left out

/* ---------- Text of a page, and text as it is compared ---------- */
/** Pieces of text -> one string. A tab is a wide gap, such as between two columns, and a new line is a new line. at[i] is where piece i starts. */
export function join(its, scanned) {
  let s = "", prev = null; const at = [];
  for (const x of its) {
    if (prev && s && !/\s$/.test(s) && !/^\s/.test(x.s) && (scanned || !/[\u0590-\u08FF]/.test(x.s))) {
      const r = (prev.ang * Math.PI) / 180, c = Math.cos(r), n = Math.sin(r), dx = x.x - prev.x, dy = x.y - prev.y, gap = dx * c + dy * n - prev.w, off = Math.abs(dy * c - dx * n), z = Math.max(prev.size, x.size);
      if (scanned) s += gap > z * 1.2 ? "\t" : glue(prev.s, x.s); else if (x.ang !== prev.ang || off > z * 0.6 || gap > z * 0.25 || gap < -z * 0.6) s += "\t";
    }
    at.push(s.length); s += x.s === " " && x.w > x.size * 0.6 ? "\t" : x.s; if (x.eol) s += "\n"; prev = x;
  }
  return { s, at };
}
const FOLD = { "\u2018": "'", "\u2019": "'", "\u201B": "'", "\u201C": '"', "\u201D": '"', "\u201E": '"', "\u2212": "-", "\u00A0": " " };
/** A digit of any script as 0 to 9. The ten digits of a script stand together, zero first. */
const digit = (c) => { const n = c.codePointAt(0); if (n > 0x1d7cd && n < 0x1d800) return String((n - 0x1d7ce) % 10); let z = n; while (n - z < 9 && /\p{Nd}/u.test(String.fromCodePoint(z - 1))) z--; return String(n - z); };
const one = (c) => FOLD[c] ?? (/[\u200B-\u200F\u2028-\u202E\u2060\uFEFF\u0000-\u0008\u000E-\u001F]/.test(c) ? "" : /[\u2010-\u2015]/.test(c) ? "-" : c > "\u007F" && /\p{Nd}/u.test(c) ? digit(c) : /[\t\n]/.test(c) ? c : /\s/.test(c) ? " " : /[\uFB00-\uFB06\uFB1D-\uFDFF\uFE70-\uFEFC\uFF01-\uFF5E]/.test(c) ? c.normalize("NFKC").toLowerCase() : c.toLowerCase());
/** Small letters, plain quotes and digits, letters and their signs in one agreed order (NFC). from and to say where each character came from. */
export function plain(s, map = true) {
  let t = ""; const from = [], to = [];
  // A space drawn between a letter and its vowel sign is dropped.
  for (const m of s.matchAll(/[\t\n -~]*[\n!-~](?![ \t]*\p{M})|[ \t]+(?=\p{M})|\P{M}\p{M}*|\p{M}+/gu)) {
    const g = m[0]; if (g.length > 1 && g[0] < "\u0080" && !/^[ \t]+$/.test(g) && !/[^\t\n -~]/.test(g)) { t += g.toLowerCase(); if (map) for (let k = 0; k < g.length; k++) { from.push(m.index + k); to.push(m.index + k + 1); } continue; }
    if (/^[ \t]+$/.test(g) && /^\p{M}/u.test(s.slice(m.index + g.length, m.index + g.length + 2)) && !starts(s, m.index + g.length)) continue;
    const o = g.length === 1 && g < "\u0300" ? one(g) : [...g.normalize("NFC")].map(one).join("");
    t += o; if (map) for (let k = 0; k < o.length; k++) { from.push(m.index); to.push(m.index + g.length); }
  }
  return { t, from, to };
}
// Commas inside one number (12,500 or 1,25,000), a word cut by a hyphen at the end of a line, and soft hyphens.
const CUTS = /(?<!\d[,.]?)\d{1,3}(?:(?:,\d{2})*,\d{3}|(?:,\d{3})+)(?!\d|,\d)|(?<=[\p{L}\p{M}])[-\u00AD] *\n\s*(?=\p{L})|\u00AD/gu, CUT = "\u0001";
/** The text that is searched. With map it also says where each character came from. */
export function searchable(s, map) {
  const p = plain(s, map); let t = "", last = 0; const from = [], to = [];
  const keep = (a, b) => { t += p.t.slice(a, b); if (map) for (let k = a; k < b; k++) { from.push(p.from[k]); to.push(p.to[k]); } };
  for (const m of p.t.matchAll(CUTS)) {
    const a = m.index, b = a + m[0].length; keep(last, a); last = b;
    if (/\d/.test(m[0])) { for (let k = a; k < b; k++) if (p.t[k] !== ",") keep(k, k + 1); }
    else if (m[0] !== "\u00AD") { t += CUT; if (map) { from.push(p.from[a]); to.push(p.to[b - 1]); } }
  }
  keep(last, p.t.length);
  return map ? { t, from, to } : t;
}
const re1 = (c) => c.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");
/** Ways one number is written with single spaces: 125 000, 1 25 000, 98765 43210, 1234 5678 9012. The spaces have to make a known shape, so two separate numbers are not joined. */
function spaced(d) {
  const cut = (...ns) => { const r = []; let k = d.length; for (let i = 0; k > 0; i++) { const n = ns[Math.min(i, ns.length - 1)]; r.unshift(d.slice(Math.max(0, k - n), k)); k -= n; } return r.join(" "); };
  const all = d.length < 4 ? [] : [cut(3), cut(3, 2)];
  if (d.length === 10) all.push(cut(5)); if (d.length === 12 || d.length === 16) all.push(cut(4)); if (d.length === 12 && d.startsWith("91")) all.push(cut(5), cut(10));
  return [...new Set(all)].filter((x) => x.includes(" "));
}
/** What was typed -> a pattern for searchable text, or null when it is too short. alike: for text in which several spellings are the same. */
export function pattern(typed, whole, alike) {
  let q = plain(typed).t.replace(/\u00AD/g, "").trim().replace(/\s+/g, " ").replace(/(\d)[, ]+$/, "$1").replace(/₹ /g, "₹"); if (alike) q = loose(q);
  if ([...q].length < 2) return null;
  let r = "", last = 0;
  // An Indian word may go on in the next line without a hyphen. It has to be a long one, and two letters stand on each side.
  const next = (cs, i) => alike && /[\u0900-\u0DFF]/.test(cs[i]) && !/\p{M}/u.test(cs[i + 1]) && cs.slice(0, i + 1).join("").split(" ").pop().length > 1 && cs.slice(i + 1).join("").split(" ")[0].length > 1 && cs.length > 5;
  const words = (t) => { const cs = [...t]; cs.forEach((c, i) => { r += c === " " ? "\\s+" : c === "-" ? `[-${CUT}]` : c === "₹" ? "₹\\s*" : re1(c) + (/[\p{L}\p{M}]/u.test(c) && cs[i + 1] && /[\p{L}\p{M}]/u.test(cs[i + 1]) ? (next(cs, i) ? `(?:${CUT}| ?\\n)?` : CUT + "?") : ""); }); };
  for (const m of q.matchAll(/\d+(?:[, ]\d+)*/g)) {
    words(q.slice(last, m.index)); last = m.index + m[0].length;
    const n = m[0], d = n.replace(/[, ]/g, ""), grouped = /^\d{1,3}(,\d{2,3})*,\d{1,3}$/;
    const as = n.split(" ").map((x) => (grouped.test(x) ? x.replace(/,/g, ",?") : x)).join("\\s+"), alt = [as], shape = spaced(d);
    if (n === d || grouped.test(n) || shape.includes(n)) {
      if (n.includes(" ")) alt.push(d);
      if (!/[\p{L}\p{M}]$/u.test(q.slice(0, m.index))) for (const x of shape) alt.push(`(?:(?<!\\d[ ,.]?)|(?<=(?<!\\d)91 ))${x}(?! ?\\d|,\\d)`);
    }
    r += alt.length > 1 ? `(?:${alt.join("|")})` : as;
  }
  words(q.slice(last));
  const edge = `[\\p{L}\\p{M}\\p{N}${CUT}]`;
  return new RegExp(whole ? `(?<!${edge})(?:${r})(?!${edge})` : r, "gu");
}

/* ---------- A page in every form in which it is searched ---------- */
/**
 * its: pieces of a page; s, at: from join(). -> [{t: text to search, like: finds only what is similar, own: text to show (when it is not s), map(): where the letters of t stand, back: from own to s}]
 * The first is the page as it always was. The others are there only when the page needs them: right-to-left lines in the order they are read, signs put in their place, several spellings as one.
 */
export function forms(s, its, at) {
  const res = [], of = (own, back) => {
    const add = (t, like, map) => res.push({ t, like, map, own, back }), first = searchable(own); add(first, false, () => searchable(own, true));
    const via = (fix, more) => () => { const a = fix ? fix(own, true) : null, b = searchable(a ? a.t : own, true), c = more ? loose(b.t, true) : null, on = (x, y) => (y ? { from: y.from.map((k) => x.from[k]), to: y.to.map((k) => x.to[k - 1]) } : x); let m = c ? on(b, c) : b; if (a) m = { from: m.from.map((k) => a.from[k]), to: m.to.map((k) => a.to[k - 1]) }; return m; };
    const fixed = mends(own) ? searchable(mend(own)) : first; if (fixed !== first) add(fixed, false, via(mend));
    if (varied(own)) add(loose(fixed), true, via(fixed !== first ? mend : null, true));
    if (doubts(own)) { const g = loose(searchable(guess(own))); if (!res.some((f) => f.t === g)) add(g, true, via(guess, true)); }
  };
  of(s); const l = turned(its || []);
  if (l) { const r = join(l.map((q) => q.x)), back = new Int32Array(r.s.length).fill(-1); l.forEach((q, k) => { for (let j = 0; j < q.x.s.length; j++) back[r.at[k] + j] = at[q.i] + j; }); of(r.s, back); }
  return res;
}
/** What was typed -> what seek() needs, or null when it is too short. */
export function wantedIn(typed, whole) {
  const re = pattern(typed, whole); if (!re) return null; const m = mend(typed);
  return { re, res: m === typed ? [re] : [re, pattern(m, whole)].filter(Boolean), like: varied(typed) ? pattern(m, whole, true) : null };
}
const maps = new Map();
function mapOf(f) { let m = maps.get(f); if (!m) { m = f.map(); if (maps.size > 300) maps.delete(maps.keys().next().value); maps.set(f, m); } return m; }
/** The stretches [[a, b]] of the page's own text that a match covers. */
export function parts(h) {
  if (h.p) return h.p; const m = mapOf(h.f), a = m.from[h.a], b = m.to[h.b - 1], back = h.f.back; if (!back) return (h.p = [[a, b]]);
  const r = []; for (let k = a; k < b; k++) { const i = back[k]; if (i < 0) continue; const l = r.at(-1); if (l && l[1] === i) l[1]++; else if (l && l[0] === i + 1) l[0]--; else r.push([i, i + 1]); }
  return (h.p = r);
}
export const meet = (x, y) => parts(x).some(([a, b]) => parts(y).some(([c, d]) => a < d && c < b));
/** All matches on a page, in the order of the page: [{f, a, b, like}]. One that is only similar is given only where nothing exact stands. */
export function seek(fs, q) {
  const res = [];
  for (const f of fs) for (const re of f.like ? (q.like ? [q.like] : []) : q.res) {
    const had = res.length; for (const x of f.t.matchAll(re)) { const h = { f, a: x.index, b: x.index + x[0].length, like: f.like }; if (!had || !res.slice(0, had).some((y) => meet(y, h))) res.push(h); }
  }
  if (new Set(res.map((h) => h.f)).size > 1) res.sort((x, y) => (parts(x)[0]?.[0] ?? 0) - (parts(y)[0]?.[0] ?? 0));
  return res;
}
/** "3 matches, and 2 written a little differently" */
export function counted(n, like, word = matches) { return !like ? word(n) : n ? `${word(n)}, and ${like.toLocaleString("en-IN")} written a little differently` : `No exact match, ${like.toLocaleString("en-IN")} written a little differently`; }

/** What people typed in form fields and text boxes is not part of the page's own text, so it is added here. */
async function typedIn(pg) {
  const vp = pg.getViewport({ scale: 1 }), res = [];
  for (const n of await pg.getAnnotations().catch(() => [])) {
    if (n.hidden || n.password) continue;
    const v = n.subtype === "Widget" && (n.fieldType === "Tx" || n.fieldType === "Ch") ? [].concat(n.fieldValue ?? "").join(", ") : n.subtype === "FreeText" ? n.contentsObj?.str || "" : ""; if (!v.trim()) continue;
    const [x1, y1] = vp.convertToViewportPoint(n.rect[0], n.rect[1]), [x2, y2] = vp.convertToViewportPoint(n.rect[2], n.rect[3]), x = Math.min(x1, x2), y = Math.min(y1, y2), w = Math.abs(x2 - x1), h = Math.abs(y2 - y1), ls = v.split(/\r\n?|\n/), many = n.multiLine || ls.length > 1 || n.subtype === "FreeText", size = Math.min(many ? 12 : h * 0.8, Math.max(6, n.defaultAppearanceData?.fontSize || h * 0.65));
    ls.forEach((s, k) => { if (s.trim()) res.push({ s, x: x + 2, y: many ? y + size * (1.1 + k * 1.2) : y + h / 2 + size * 0.35, w: Math.min(w - 4, s.length * size * 0.5), size, ang: 0, eol: true, fam: "sans" }); });
  }
  return res;
}
/** The same page always gives the same text, so a place found while reading is right again when the page is shown. */
export async function textOf(pg) { const a = (await items(pg)).items, b = await typedIn(pg); if (b.length && a.length) a[a.length - 1].eol = true; return a.concat(b); }
/** Is this page a picture, or text that cannot be read? Only pages with little or odd text are looked at closely. */
export async function isPicture(pg, its) {
  const s = its.map((x) => x.s).join("").replace(/\s/g, ""), odd = /[\uFFFD\uE000-\uF8FF\u0000-\u001F\u007F-\u009F]|[\u0900-\u0DFF][!"#$%&*+<=>@^~]/.test(s); if (s.length >= 120 && !odd) return false;
  const r = await readPage(pg, { ocr: "off" }); if (r.needs) return true;
  return s.length < 120 && r.draw.pics.reduce((n, p) => n + (p.x2 - p.x) * (p.y2 - p.y), 0) > r.w * r.h * 0.55;
}

const FF = { sans: "Arial, sans-serif", serif: "'Times New Roman', serif", mono: "'Courier New', monospace" }; let ruler;
/** Where the characters a to b of a page stand: [{x, y: base line, w, size, ang}]. its and at as from textOf() and join(). Pieces that touch on one line are one. */
export function spots(its, at, a, b) {
  ruler ||= document.createElement("canvas").getContext("2d"); const res = []; let was = null;
  its.forEach((t, q) => {
    const s = Math.max(0, a - at[q]), e = Math.min(b - at[q], t.s.length); if (e <= s || !t.s.slice(s, e).trim()) return;
    ruler.font = `100px ${FF[t.fam] || FF.sans}`; const [l, z] = share(t.s, s, e, (x) => ruler.measureText(x).width), x0 = l * t.w, c = Math.cos((t.ang * Math.PI) / 180), v = Math.sin((t.ang * Math.PI) / 180), r = { x: t.x + x0 * c, y: t.y + x0 * v, w: (z - l) * t.w, size: t.size, ang: t.ang };
    const dx = was && r.x - was.x, dy = was && r.y - was.y; if (was && was.ang === r.ang && Math.abs(dy * c - dx * v) < r.size * 0.3 && Math.abs(dx * c + dy * v - was.w) < r.size) { was.w = Math.max(was.w, dx * c + dy * v + r.w); was.size = Math.max(was.size, r.size); return; }
    res.push((was = r));
  });
  return res;
}

/* ---------- Files from a dropped folder ---------- */
async function walk(entry, path, res) {
  if (entry.isFile) { await new Promise((r) => entry.file((f) => { res.push([f, path]); r(); }, r)); return; }
  const rd = entry.createReader();
  for (;;) { const part = await new Promise((r) => rd.readEntries(r, () => r([]))); if (!part.length) return; for (const e of part) await walk(e, path + entry.name + "/", res); }
}

const mount = (root) => {
  let docs = [], running = false, halt = null, seq = 0, re = null, query = "", asks = '[[],"any"]', used = [], every = false, G = null, cur = null, limit = 60, auto, wait, skipped = 0;
  const known = new Set(), wide = matchMedia("(min-width:900px)"), still = matchMedia("(prefers-reduced-motion:reduce)");

  /* ---------- 1. The pile ---------- */
  const dz = dropzone({ accept: ".pdf,application/pdf", multi: true, raw: true, label: "Choose PDFs", onfiles: (fs) => add(fs.map((x) => [x.file, ""])) });
  const pick = dz.box.querySelector(".btn"), dir = el("input.vh", { type: "file", multiple: true, tabindex: "-1", "aria-label": "Choose a folder", onchange: () => { const l = [...dir.files].map((f) => [f, (f.webkitRelativePath || "").replace(/[^/]*$/, "")]); dir.value = ""; if (l.length) add(l, true); } });
  const canFolder = "webkitdirectory" in dir; if (canFolder) dir.webkitdirectory = true;
  const folder = canFolder && button("Choose a folder", () => dir.click(), ".ghost");
  pick.after(...[folder, folder && dir].filter(Boolean));
  dz.box.querySelector("p").textContent = "or drop files or a folder here. Files stay on this device.";
  const ask = folder && el("p.sm-ask", {}, "For a folder, your browser may ask to “upload” it. Nothing is sent: it is only opened here."); if (ask) dz.box.append(ask);
  const added = el("p.small.sm-added", { hidden: true, role: "status" }), files = el("ol.files.sm-files"), sumry = el("summary"), pile = el("details.sm-pile", { hidden: true }, sumry, files, el("p.acts", {}, button("Remove all", () => { clear(); pick.focus(); })));
  // Every drop is taken here first: the browser hands over a folder in its own way.
  document.addEventListener("drop", async (e) => {
    if (!root.isConnected || !e.dataTransfer?.types.includes("Files")) return; e.preventDefault(); e.stopImmediatePropagation(); dz.box.classList.remove("over");
    const es = [...e.dataTransfer.items].map((i) => i.webkitGetAsEntry?.()).filter(Boolean), loose = [...e.dataTransfer.files], res = [];
    if (es.length) for (const x of es) await walk(x, "", res); else res.push(...loose.map((f) => [f, ""]));
    add(res, es.some((x) => x.isDirectory));
  }, true);

  function add(list, fromFolder) {
    const pdfs = list.filter(([f]) => (/\.pdf$/i.test(f.name) || f.type === "application/pdf") && !f.name.startsWith("._")), other = list.length - pdfs.length, msg = []; let twice = 0;
    pdfs.sort((a, b) => (a[1] + a[0].name).localeCompare(b[1] + b[0].name, undefined, { numeric: true }));
    const have = new Map(); for (const d of docs) have.set(d.key, (have.get(d.key) || new Set()).add(d.from));
    for (const [f, path] of pdfs) {
      const key = [f.name, f.size, f.lastModified].join("|"), at = have.get(key); if (at && (!path || at.has("") || at.has(path))) { twice++; continue; } have.set(key, (at || new Set()).add(path));
      const d = { id: uid(), key, from: path, file: f, name: f.name, path: path.replace(/\/$/, ""), st: "wait", tries: 0, pages: [], scans: [], todo: [], read: [], bad: [], odd: new Map(), off: new Set(), by: [], hits: [], shown: 3 };
      d.say = el("i"); d.act = el("span.sm-act"); d.li = el("li", {}, el("span", {}, el("b", { dir: "auto" }, d.name), d.path && el("i", {}, d.path + " · "), d.say), d.act, el("button.ib", { type: "button", "aria-label": "Remove " + d.name, onclick: () => remove(d) }, "×"));
      docs.push(d); files.append(d.li); state(d, "wait");
    }
    if (!pdfs.length) msg.push(fromFolder ? "No PDFs were found in that folder." : "That is not a PDF. This tool searches PDFs only."); else if (other) msg.push(`${plural(other, "other file")} ${wasWere(other)} left out, because only PDFs can be searched.`);
    if (twice) msg.push(`${plural(twice, "file")} ${wasWere(twice)} already in the pile.`);
    const say = msg.join(" "); dz.err.hidden = !say || pdfs.length > 0; dz.err.textContent = say; added.hidden = !say || !pdfs.length; added.textContent = say;
    if (docs.length) { busy(true); pump(); } look();
  }
  function remove(d) {
    const i = docs.indexOf(d), next = docs[i + 1] || docs[i - 1]; docs.splice(i, 1); d.gone = true; d.todo = []; d.li.remove(); d.node?.remove(); if (cur?.d === d) unview(); if (vd?.d === d) shut();
    if (d.st === "reading") halt?.skip(); if (!docs.length) clear(); else next.li.querySelector(".ib").focus(); look();
  }
  function clear() { for (const d of docs) d.gone = true; halt?.stop(); docs = []; known.clear(); files.replaceChildren(); list.replaceChildren(); unview(); shut(); busy(false); dz.err.hidden = added.hidden = true; look(); }
  function state(d, st, why) {
    d.st = st; d.why = why; const n = d.pages.length;
    d.say.textContent = { wait: "Waiting", reading: "Reading", locked: "Locked, not searched", failed: "Not searched. " + (why || ""), done: plural(n, "page") + (d.scans.length ? `, ${d.scans.length === n && !d.odd.size ? (n === 1 ? "a picture" : "all pictures") : [d.scans.length > d.odd.size && plural(d.scans.length - d.odd.size, "picture page"), d.odd.size && `${plural(d.odd.size, "page")} that cannot be searched`].filter(Boolean).join(", ")}` : "") }[st];
    d.say.className = st === "failed" ? "bad" : ""; d.act.replaceChildren(...(st === "locked" ? [passButton(d)] : []));
  }
  const passButton = (d) => button("Enter the password", () => unlock(d), ".ghost.small", { "aria-label": "Enter the password for " + d.name });
  async function unlock(d) {
    for (let bad = false; ; bad = true) {
      const pw = await askPassword(d.name, bad); if (pw == null || d.gone) return;
      let t; try { t = await open(d, undefined, [pw]); } catch (e) { if (e?.name === "PasswordException") continue; state(d, "failed", reason(e)); return look(); }
      t.loadingTask.destroy(); known.add(pw); break;
    }
    // The other locked files get a try with the same password, because people often use one for all.
    for (const x of docs) if (x.st === "locked") state(x, "wait"); const n = grown(); pump().then(n); look(); if (!document.activeElement || document.activeElement === document.body) why.focus({ preventScroll: true });
  }
  const reason = (e) => (e?.name === "UserError" || e instanceof UserError ? e.message : /NotReadable|NotFound/.test(e?.name) ? "It could not be read. If it was moved or changed, add it again." : /InvalidPDF|MissingPDF|FormatError/.test(e?.name) ? "It is damaged or is not a PDF." : errorText(e));

  /* ---------- Reading, one file at a time ---------- */
  function brake() {
    let go; const p = new Promise((_, j) => (go = j)); p.catch(() => {}); const h = { on: false, stop() { h.on = true; go(new DOMException("", "AbortError")); }, skip: () => go(new DOMException("skip", "AbortError")) };
    h.until = (x, late) => { let t; x = Promise.resolve(x); x.catch(() => {}); return Promise.race([x, p, new Promise((_, j) => (t = setTimeout(() => j(new UserError("It took too long to read.")), late || SLOW)))]).finally(() => clearTimeout(t)); };
    return h;
  }
  /** Opens a file with its password, or with one that worked before. A file that does not open is let go of at once. */
  async function open(d, until = (x) => x, tries = [d.pw, ...known]) {
    const [bytes, pdf] = await Promise.all([until(d.file.arrayBuffer()).then((b) => new Uint8Array(b)), L.js()]); if (!bytes.length) throw new UserError("It is empty.");
    const left = [...new Set(tries.filter((x) => x != null))], own = left.shift();
    const task = pdf.getDocument({ data: bytes, fontExtraProperties: true, password: own, cMapUrl: PJ + "cmaps/", cMapPacked: true, standardFontDataUrl: PJ + "standard_fonts/", wasmUrl: PJ + "wasm/", iccUrl: PJ + "iccs/", isEvalSupported: false, enableXfa: false, verbosity: 0 });
    let used = own, no; const wrong = new Promise((_, j) => (no = j)); wrong.catch(() => {});
    task.onPassword = (again) => { if (left.length) again((used = left.shift())); else no(new DOMException("locked", "PasswordException")); };
    try { const r = await until(Promise.race([task.promise, wrong])); d.pw = used; return r; } catch (e) { task.destroy().catch(() => {}); throw e; }
  }
  const m = meter(), stopB = button("Stop reading", () => { for (const d of docs) d.todo = []; halt?.stop(); }, ".ghost.small"), restB = button("Read the rest", () => { pump(); look(); }, "");
  const live = el("span.vh", { role: "status" });
  async function pump() {
    if (running) return; running = true; await tick();
    let d;
    try {
      while ((d = docs.filter((x) => x.st === "wait").sort((a, b) => a.tries - b.tries)[0] || docs.find((x) => x.todo.length))) {
        halt = brake(); if (d.st === "wait") await read(d, halt); else await readPictures(d, halt);
        if (halt.on) break; look();
      }
    } finally { running = false; halt = null; m.done(); look(); }
    live.textContent = headline();
  }
  const soFar = () => (re ? `${matches(total())} so far. ` : "");
  async function read(d, h) {
    state(d, "reading"); d.tries++; let j, n = docs.filter((x) => x.st !== "wait").length; const pages = [], scans = [], bad = [], odd = new Map();
    const show = (p) => m.set((n - 1 + p) / docs.length, `${soFar()}Reading file ${n} of ${docs.length}`); show(0); look();
    try {
      j = await open(d, h.until);
      for (let i = 0; i < j.numPages; i++) {
        let pg, s = "", fs; try { pg = await h.until(j.getPage(i + 1)); const its = await h.until(textOf(pg)); const jo = join(its); s = jo.s; fs = forms(s, its, jo.at); const no = await h.until(hidden(pg, its)); if (no) odd.set(i, no); if (no || await h.until(isPicture(pg, its))) scans.push(i); } catch (e) { if (e?.name === "AbortError") throw e; if (/took too long/.test(e?.message)) throw e; console.warn(e); bad.push(i); }
        pages.push({ s, fs: fs || forms(s) }); pg?.cleanup(); show((i + 1) / j.numPages);
      }
      if (bad.length && bad.length === pages.length) throw new UserError("Its pages could not be read.");
      Object.assign(d, { pages, scans, bad, odd, read: [], hits: [], seq: 0, lang: lettersOf(pages.slice(0, 40).map((p) => p.s).join("\n")) }); state(d, "done"); match(d); place(d);
    } catch (e) {
      if (d.gone) return; if (e?.name === "AbortError") state(d, "wait"); else if (e?.name === "PasswordException") state(d, "locked"); else state(d, "failed", reason(e));
    } finally { j?.loadingTask.destroy(); }
  }

  /* ---------- Pages that are pictures ---------- */
  /** Call it before more is read, and what it gives back afterwards: it says how many pages came to it. */
  const grown = () => { const all = () => docs.reduce((n, d) => n + new Set(d.hits.map((h) => h.n)).size, 0), was = all(), id = seq; return () => { if (re && id === seq && docs.length && G) live.textContent = `${headline()} ${G.tell(all() - was)}`; }; };
  const lang = langSelect({ "aria-label": "Language of the pictures", onchange: () => { lang.used = true; keepLang(lang.value); } });
  const readB = button("Read them", () => { const again = !docs.some((d) => d.scans.length); for (const d of docs) d.todo = (again ? d.read.map((x) => x.i) : [...d.scans]); const n = grown(); pump().then(n); look(); why.focus({ preventScroll: true }); }, ".ghost.small");
  async function readPictures(d, h) {
    let j; const langs = lang.value;
    try {
      j = await open(d, h.until);
      while (d.todo.length) {
        const left = docs.reduce((n, x) => n + x.todo.length, 0), i = d.todo[0], tell = (p) => { if (!h.on && !d.gone) m.set((readPictures.done + p) / (readPictures.done + left), `${soFar()}Reading picture page ${readPictures.done + 1} of ${readPictures.done + left}`); }; tell(0);
        let got = "none";
        try {
          const pg = await h.until(j.getPage(i + 1)), r = await h.until(readPage(pg, { ocr: d.odd.has(i) || d.read.some((x) => x.i === i && x.odd) ? "always" : "auto", langs, onProgress: tell }), SLOW * 3);
          if (r.scanned) { const its = r.items.map(({ s, x, y, w, size, ang, eol, fam }) => ({ s, x, y, w, size, ang, eol, fam })), jo = join(its, true), s = jo.s; d.pages[i] = { s, fs: forms(s, its, jo.at), its, turn: r.page.getViewport({ scale: 1 }).rotation }; got = "words"; }
        } catch (e) { if (e?.name === "AbortError") throw e; console.warn(e); if (/text reader did not load/.test(e?.message) || /network|fetch|import/i.test(e?.message)) { for (const x of docs) x.todo = []; toast("The text reader did not load. Check your connection and try again."); return; } got = "failed"; }
        d.todo.shift(); readPictures.done++; d.scans = d.scans.filter((x) => x !== i); const odd = d.odd.has(i) || d.read.some((x) => x.i === i && x.odd); d.odd.delete(i); d.read = d.read.filter((x) => x.i !== i).concat({ i, got, odd }); state(d, "done"); const was = cur?.d === d && d.hits[cur.i]; d.seq = 0; match(d); if (was) { const k = d.hits.findIndex((x) => x.n === was.n && x.f === was.f && x.a === was.a); if (k < 0) unview(); else cur.i = k; } place(d); look();
      }
    } catch (e) { if (e?.name !== "AbortError") { d.todo = []; toast(`“${d.name}” could not be opened again. ${reason(e)}`); } } finally { j?.loadingTask.destroy(); if (!docs.some((x) => x.todo.length)) readPictures.done = 0; }
  }
  readPictures.done = 0;

  /* ---------- Searching ---------- */
  const box = el("input", { type: "search", id: "sm-q", autocomplete: "off", spellcheck: false, enterkeyhint: "search", maxlength: "200", placeholder: "Find a word or number", oninput: () => { clearTimeout(wait); wait = setTimeout(search, 140); }, onkeydown: (e) => { if (e.key !== "Enter") return; e.preventDefault(); clearTimeout(wait); search(); if (docs.length && re) results.focus(), results.scrollIntoView({ block: "start", behavior: still.matches ? "auto" : "smooth" }); } });
  const whole = el("input", { type: "checkbox", id: "sm-w", onchange: () => search(true) });
  /* More words: a second spelling, a file number. Any of them, or all on one page. */
  const extras = [], more1 = el("div.gth-ws"), tooShort = el("p.small", { hidden: true }), asked = () => [...new Set([box, ...extras].map((i) => i.value.trim().normalize("NFC")).filter(Boolean))], MOST = 5;
  const how = el("select", { "aria-label": "Which pages", onchange: () => search() }, el("option", { value: "any" }, "Any of these words"), el("option", { value: "every" }, "All of these on one page")), howBox = el("span", { hidden: true }, how);
  const addB = button("+ Another word", () => {
    const i = el("input", { type: "search", maxlength: "200", autocomplete: "off", spellcheck: false, enterkeyhint: "search", "aria-label": `Word ${extras.length + 2}`, placeholder: "Another word or spelling", oninput: () => { clearTimeout(wait); wait = setTimeout(search, 140); }, onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); clearTimeout(wait); search(); } } });
    const li = el("div.gth-w", {}, i, el("button.ib", { type: "button", "aria-label": "Remove this word", onclick: () => { extras.splice(extras.indexOf(i), 1); li.remove(); extras.forEach((x, k) => x.setAttribute("aria-label", `Word ${k + 2}`)); addB.hidden = false; howBox.hidden = !extras.length; search(); (extras.at(-1) || addB).focus(); } }, "×")); extras.push(i); more1.append(li); addB.hidden = extras.length + 1 >= MOST; howBox.hidden = false; i.focus();
  });
  const total = () => docs.reduce((n, d) => n + d.hits.length, 0), alike = (d) => d.hits.filter((h) => h.like).length, allAlike = () => docs.reduce((n, d) => n + alike(d), 0);
  /** Matches of one file for the words asked for now. A file is never matched against older words. */
  function match(d) {
    if (d.seq === seq) return; d.seq = seq; d.hits = []; if (!re || d.st !== "done") return;
    const like = []; d.by = re.map(() => new Set()); let sure, soft; const put = () => { (sure.length ? d.hits : like).push(...sure, ...soft); };
    d.pages.forEach((p, n) => {
      sure = []; soft = []; const got = re.map((q) => seek(p.fs, q)); if (every && got.some((l) => !l.length)) return; got.forEach((l, w) => l.length && d.by[w].add(n));
      if (got.length === 1) { for (const h of got[0]) (h.like ? soft : sure).push({ n, w: 0, ...h }); return put(); }
      // Several words may stand at one place, such as two spellings of a name: it is listed once, and as exact if it is so for one of them.
      const l = []; for (const kind of [false, true]) got.forEach((hs, w) => { for (const h of hs) if (!!h.like === kind && !l.some((x) => meet(x, h))) l.push({ n, w, ...h }); });
      l.sort((x, y) => (parts(x)[0]?.[0] ?? 0) - (parts(y)[0]?.[0] ?? 0)); for (const h of l) (h.like ? soft : sure).push(h); put();
    }); d.hits.push(...like); // pages where all is only similar come last, so a page stands in the list once
  }
  async function search(force) {
    const ws = asked(), q = ws.join(" "), id = JSON.stringify([ws, how.value]); if (force !== true && id === asks) return; asks = id;
    query = q; const me = ++seq, qs = ws.map((w) => [w, wantedIn(w, whole.checked)]), short = qs.filter((x) => !x[1]); used = qs.filter((x) => x[1]).map((x) => x[0]); re = used.length ? qs.map((x) => x[1]).filter(Boolean) : null; every = how.value === "every" && used.length > 1; G?.clear();
    tooShort.hidden = !(re && short.length); tooShort.textContent = short.map((x) => `“${x[0]}”`).join(", ") + (short.length === 1 ? " is" : " are") + " too short to look for. Type at least two letters or digits."; howBox.hidden = extras.length < 1; limit = 60; clearTimeout(auto); unview(); let t = performance.now();
    for (const d of docs) { d.hits = []; d.shown = 3; d.off.clear(); }
    let drawn = false; const wipe = () => { if (!drawn) { drawn = true; list.replaceChildren(); for (const d of docs) d.node = null; } };
    for (const d of [...docs]) {
      match(d); if (d.hits.length) { wipe(); place(d); }
      if (performance.now() - t > 24) { look(); await tick(); if (me !== seq) return; t = performance.now(); }
    }
    wipe(); for (const d of docs) if (d.hits.length && !d.node) place(d);
    look(); if (docs.length) live.textContent = headline(); preview();
    if (total() && document.activeElement === box) { const a = list.getBoundingClientRect().top, b = box.getBoundingClientRect().top; if (a > b - 120 || a < 0) results.scrollIntoView({ block: "start", behavior: still.matches ? "auto" : "smooth" }); }
  }
  /** On a wide screen the first match opens by itself beside the list. */
  const preview = () => { clearTimeout(auto); if (wide.matches && !cur) auto = setTimeout(() => { const d = docs.find((x) => x.hits.length && !x.hits[0].like) || docs.find((x) => x.hits.length); if (d && !cur && wide.matches) view(d, 0); }, 450); };

  /* ---------- 2. Matches ---------- */
  const results = el("h2", { tabindex: "-1" }, "2. Matches"), sum = el("p.sm-sum"), why = el("summary"), gapIn = el("div"), gaps = el("details.sm-gaps", { open: true }, why, gapIn), hint = el("p.small.sm-hint"), list = el("div.sm-list"), more = button("Show more files", () => { const from = limit; limit += 60; const ds = docs.filter((d) => d.hits.length); ds.slice(from, limit).forEach(place); look(); ds[from]?.node?.querySelector("button")?.focus(); });
  function snippet(p, h) {
    const k = mapOf(h.f), S = h.f.own, [a, b] = syllables(S, k.from[h.a], k.to[h.b - 1]);
    let i = Math.max(0, a - 44), j = Math.min(S.length, b + 110);
    if (i > 0) { const c = S.slice(i, a).search(/\s/); if (c >= 0) i += c + 1; } if (j < S.length) { const c = S.slice(b, j).search(/\s\S*$/); if (c > 0) j = b + c; }
    const say = (x) => x.replace(/[\u0000-\u0008]/g, "").replace(/ *\t\s*/g, "\u2003").replace(/[ \n]+/g, " ");
    return [(i > 0 ? "… " : "") + say(S.slice(i, a)).replace(/^\s/, ""), el("mark", {}, say(S.slice(a, b))), say(S.slice(b, j)).replace(/\s$/, "") + (j < S.length ? " …" : "")];
  }
  /** The matches in a list, page by page, each with its place in the file's list and how many its page has. */
  function byPage(d, hits) {
    const r = [], n = new Map(); for (const h of d.hits) n.set(h.n, (n.get(h.n) || 0) + 1);
    hits.forEach((h, at) => { if (r.at(-1)?.[0].n !== h.n) r.push([]); r.at(-1).push({ ...h, at, all: n.get(h.n) }); }); return r;
  }
  function place(d) {
    const ds = docs.filter((x) => x.hits.length), rank = ds.indexOf(d); if (d.gone || rank < 0 || rank >= limit) { if (rank < 0) { d.node?.remove(); d.node = null; } return; }
    const had = d.node?.contains(document.activeElement) ? [...d.node.querySelectorAll("button,input")].indexOf(document.activeElement) : -1;
    if (!d.node) { d.node = el("section.sm-file", { "aria-label": d.name }); const nx = ds.slice(rank + 1).find((x) => x.node?.isConnected); list.insertBefore(d.node, nx?.node || null); }
    const on = new Set(d.hits.map((h) => h.n)).size, like = alike(d), left = d.hits.length - d.shown, next = Math.min(left, 50);
    d.node.replaceChildren(el("h3", { dir: "auto" }, d.name), el("p.small", {}, `${d.path ? d.path + " · " : ""}${counted(d.hits.length - like, like)}${like ? "," : ""} on ${plural(on, "page")}`), G?.all(d) || "",
      el("ol", {}, byPage(d, d.hits.slice(0, d.shown)).map((l) => el(G ? "li.gth-li" : "li", {}, G?.one(d, l[0].n), el("div", {}, l.map((h, x) => el("button.sm-row", { type: "button", "aria-current": cur?.d === d && cur.i === h.at ? "true" : "false", onclick: () => view(d, h.at, true) }, el("b", {}, el(x ? "span.vh" : "span", {}, `Page ${h.n + 1}`), !x && h.all > 1 && el("small", {}, matches(h.all)), !x && d.pages[h.n].its && el("small", {}, "from a picture"), h.like && el("small", {}, "a little different")), el("span", { dir: "auto" }, snippet(d.pages[h.n], h)))))))),
      left > 0 ? button(next < left ? `Show ${next} more of ${left.toLocaleString("en-IN")}` : `Show ${next} more`, () => { const from = d.shown; d.shown += next; place(d); d.node.querySelectorAll(".sm-row")[from]?.focus(); }, ".ghost.small") : "");
    if (had >= 0) d.node.querySelectorAll("button,input")[had]?.focus();
    if (running && !cur) preview();
  }
  const row = (d, i) => d.node?.querySelectorAll(".sm-row")[i];
  function headline() {
    const done = docs.filter((d) => d.st === "done" && d.scans.length < d.pages.length).length, n = total(), like = allAlike(), part = docs.some((d) => d.st === "done" && d.scans.length), inn = docs.filter((d) => d.hits.length).length;
    if (!re) return query ? "Type at least two letters or digits." : docs.length ? (running ? "You can start typing now. Matches show as files are read." : done ? `${plural(done, "file")} ready to search.` : "Nothing to search yet.") : "";
    return n ? (running ? `${counted(n - like, like)} so far` : `${counted(n - like, like)}${like ? "," : ""} in ${inn} of ${plural(done, "file")}`) : running ? "No match so far" : done ? `No match in ${part ? "the pages that can be read" : plural(done, "file")}` : "Nothing to search yet.";
  }
  /** Brings every label on the page up to date. */
  function look() {
    const n = docs.length, open = !!n; step2.hidden = !open; pile.hidden = !open;
    pick.textContent = open ? "Add more PDFs" : "Choose PDFs"; pick.classList.toggle("ghost", open); if (folder) folder.textContent = open ? "Add a folder" : "Choose a folder"; if (ask) ask.hidden = open;
    const pg = docs.reduce((a, d) => a + d.pages.length, 0); sumry.textContent = `${plural(n, "file")} in the pile${pg ? `, ${plural(pg, "page")} read` : ""}`;
    sum.textContent = headline(); list.hidden = !re; more.hidden = !re || docs.filter((d) => d.hits.length).length <= limit; two.classList.toggle("on", !!re && total() > 0);
    first.hidden = open; const waiting = docs.filter((d) => d.st === "wait").length; stopB.hidden = !running; stopB.textContent = docs.some((d) => d.todo.length) && !waiting && !docs.some((d) => d.st === "reading") ? "Stop" : "Stop reading"; restB.hidden = running || !waiting;
    first.textContent = query ? "Add your PDFs first. Matches then show here." : "";
    // One line while there are matches to look at, all of it when there are none.
    const calm = !!re && total() > 0; if (calm !== look.calm) { look.calm = calm; gaps.open = !calm; }
    const far = !calm && latin(query) ? docs.filter((d) => d.lang) : [], tongues = [...new Set(far.map((d) => d.lang))];
    hint.hidden = running || calm || !re || !(far.length || /[\u0900-\u0DFF]/.test(query)); hint.textContent = far.length ? `${docs.length === 1 ? "This file is" : `${plural(far.length, "file")} ${isAre(far.length)}`} in ${tongues.join(" or ")}. Try the word in ${tongues.join(" or ")} letters.` : "Some PDFs store joined letters wrongly, so a word you can see may not be found. Try a shorter part of the word.";
    drawGaps(waiting); G?.look();
  }
  /** What was not searched, and why. Nothing is left out silently. */
  let gapKey = "";
  function drawGaps(waiting) {
    const lock = docs.filter((d) => d.st === "locked"), fail = docs.filter((d) => d.st === "failed"), some = docs.filter((d) => d.scans.length), drawn = (d) => d.scans.length - d.odd.size, pics = some.filter(drawn), all = pics.filter((d) => drawn(d) === d.pages.length), part = pics.filter((d) => drawn(d) < d.pages.length), np = part.reduce((n, d) => n + drawn(d), 0), odd = some.filter((d) => d.odd.size), no = odd.reduce((n, d) => n + d.odd.size, 0), read = docs.flatMap((d) => d.read), none = read.filter((x) => x.got !== "words").length, bad = docs.filter((d) => d.bad.length), ocr = docs.some((d) => d.todo.length);
    const key = JSON.stringify([lock.map((d) => d.id), fail.map((d) => d.id), all.length, part.length, np, no, odd.length, read.length, none, bad.map((d) => d.id), ocr, running ? 0 : waiting]); if (key === gapKey) return; gapKey = key;
    const k = [];
    if (some.length || read.length) {
      const t = [all.length && `${all.length === 1 ? `“${all[0].name}”` : plural(all.length, "file")} ${all.length === 1 ? "is a picture, so it was" : "are pictures, so they were"} not searched.`, np && `${plural(np, "page")} in ${part.length === 1 ? `“${part[0].name}”` : plural(part.length, all.length ? "other file" : "file")} ${np === 1 ? "is a picture and was" : "are pictures and were"} not searched.`, no && `${odd.length === 1 && no === odd[0].pages.length ? "The words in one file are" : `The words on ${plural(no, "page")} in ${plural(odd.length, "file")} are`} stored in a way that cannot be searched. They can be read from the picture of the page.`, read.length && `${plural(read.length, "picture page")} ${wasWere(read.length)} read with OCR, which makes mistakes, so check names and numbers.${none ? ` No words were found on ${none} of them.` : ""}`].filter(Boolean);
      if (!lang.used && odd.some((d) => d.lang === "Hindi" || [...d.odd.values()].includes("old"))) { const o = [...lang.options].find((x) => /\bhin\b/.test(x.value)); if (o && !/\bhin\b/.test(lang.value)) lang.value = o.value; }
      readB.textContent = some.length ? (no ? (np + all.length + no === 1 ? "Read it" : "Read them") : np + all.reduce((n, d) => n + d.pages.length, 0) === 1 ? "Read the scan" : "Read the scans") : read.length === 1 ? "Read it again" : "Read them again";
      k.push(el("div", {}, el("p", {}, t.join(" ")), !ocr && el("div.sm-ocr", {}, lang, readB), !ocr && some.length > 0 && el("p.small", {}, "This happens on your device and takes some seconds a page.")));
    }
    const rows = (ds, max, fn) => { const u = el("ul", {}, ds.map(fn)); return ds.length > max ? el("details", {}, el("summary", {}, "Show them"), u) : u; };
    if (lock.length) k.push(el("div", {}, el("p", {}, `${plural(lock.length, "file")} ${isAre(lock.length)} locked and ${wasWere(lock.length)} not searched.`), rows(lock, 2, (d) => el("li", {}, el("span", { dir: "auto" }, d.name), passButton(d)))));
    if (fail.length) k.push(el("div", {}, el("p", {}, `${plural(fail.length, "file")} could not be opened and ${wasWere(fail.length)} not searched.`), rows(fail, 1, (d) => el("li", {}, el("span", { dir: "auto" }, el("b", {}, d.name), " " + d.why)))));
    if (bad.length) k.push(el("div", {}, el("p", {}, `Some pages could not be read: ${bad.map((d) => `page ${d.bad.map((x) => x + 1).join(", ")} of “${d.name}”`).join("; ")}.`)));
    if (!running && waiting) k.push(el("div", {}, el("p", {}, `You stopped the reading. ${plural(waiting, "file")} ${wasWere(waiting)} not searched yet.`)));
    gapIn.replaceChildren(...k); gaps.hidden = !k.length;
    const n = new Set([...lock, ...fail, ...some, ...bad, ...(running ? [] : docs.filter((d) => d.st === "wait"))]).size; why.textContent = n ? `${n} of ${plural(docs.length, "file")} ${wasWere(n)} not fully searched` : "Picture pages were read with OCR";
  }

  /* ---------- The page with its match ---------- */
  let vd = null, vs = 0, zoom = 1, on = null;
  const vname = el("b", { dir: "auto" }), vpos = el("span", { role: "status" }), vscr = el("div.sm-scr", { tabindex: "0", role: "region", "aria-label": "Page" });
  const ib = (t, l, f) => el("button.ib", { type: "button", "aria-label": l, title: l, onclick: f }, t), resize = (x) => { zoom = Math.min(4, Math.max(1, zoom * x)); if (cur) view(cur.d, cur.i); }, less = ib("−", "Smaller", () => resize(1 / 1.4)), plus = ib("+", "Bigger", () => resize(1.4));
  const prev = button("Previous", () => go(-1), ".ghost"), nextB = button("Next", () => go(1), ".ghost"), back = button("Back to results", () => full.close(), "");
  const pane = el("div.sm-view", { hidden: true }, el("div.sm-vh", {}, el("p", {}, vname, vpos), less, plus), vscr, el("div.sm-vf", {}, prev, nextB, back));
  const full = el("dialog.sm-full", { "aria-label": "Page with the match", onclose: () => { if (!full.contains(pane)) return; const c = cur; dock.append(pane); shut(); if (!c) return; pane.hidden = true; const r = row(c.d, c.i); r?.focus({ preventScroll: true }); r?.scrollIntoView({ block: "center" }); } });
  const dock = el("div.sm-dock", {}, pane), two = el("div.sm-two", {}, el("div", {}, list, more), dock);
  wide.addEventListener("change", () => { if (!cur) return; if (wide.matches && full.open) { dock.append(pane); full.close(); } else if (!wide.matches) return unview(); view(cur.d, cur.i); });
  function shut() { vs++; vd?.j.loadingTask.destroy(); vd = null; on = null; vscr.replaceChildren(); }
  function unview() { vs++; cur = null; on = null; if (full.open) full.close(); pane.hidden = true; list.querySelector("[aria-current=true]")?.setAttribute("aria-current", "false"); }
  function go(n) {
    if (!cur) return; let { d, i } = cur; const ds = docs.filter((x) => x.hits.length); i += n;
    if (i < 0 || i >= d.hits.length) { d = ds[ds.indexOf(d) + n]; if (!d) return; i = n > 0 ? 0 : d.hits.length - 1; }
    view(d, i, true);
  }
  async function view(d, i, asked) {
    const me = ++vs, h = d.hits[i]; if (!h) return; if (asked) clearTimeout(auto); cur = { d, i };
    if (i >= d.shown) { d.shown = i + 1; place(d); } if (!d.node) { limit = docs.filter((x) => x.hits.length).indexOf(d) + 1; docs.filter((x) => x.hits.length).slice(0, limit).forEach((x) => x.node || place(x)); }
    list.querySelectorAll("[aria-current=true]").forEach((x) => x.setAttribute("aria-current", "false")); const r = row(d, i); r?.setAttribute("aria-current", "true");
    if (asked && wide.matches && r && r !== document.activeElement) r.scrollIntoView({ block: "nearest" });
    const ds = docs.filter((x) => x.hits.length), before = ds.slice(0, ds.indexOf(d)).reduce((n, x) => n + x.hits.length, 0) + i;
    vname.textContent = d.name; vpos.textContent = `Page ${h.n + 1} of ${d.pages.length}. Match ${(before + 1).toLocaleString("en-IN")} of ${total().toLocaleString("en-IN")}${h.like ? ". Written a little differently" : ""}`; prev.disabled = !before; nextB.disabled = before + 1 >= total();
    pane.hidden = false; if (!wide.matches && !full.open) { full.append(pane); full.showModal(); vscr.focus(); }
    less.disabled = zoom <= 1; plus.disabled = zoom >= 4;
    try {
      const W = vscr.clientWidth, key = [d.id, h.n, zoom, W, d.pages[h.n].its ? 1 : 0].join();
      if (on?.key !== key) {
        if (on?.page !== d.id + h.n) vscr.replaceChildren(el("p.sm-wait", {}, "Drawing the page…"));
        if (vd?.d !== d) { const old = vd; vd = null; old?.j.loadingTask.destroy(); const j = await open(d); if (me !== vs) return void j.loadingTask.destroy(); vd = { d, j }; }
        const pg = await vd.j.getPage(h.n + 1); if (me !== vs) return;
        const p = d.pages[h.n], its = p.its || (await textOf(pg)), base = pg.getViewport({ scale: 1, ...(p.its && { rotation: p.turn }) }), k = (Math.max(200, W - 2) / base.width) * zoom; if (me !== vs) return;
        const c = await render(pg, { scale: k * Math.min(2.5, devicePixelRatio || 1), max: 12e6, ...(p.its && { rotation: p.turn }) }); if (me !== vs) return;
        const hl = el("div.sm-hl"); c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${h.n + 1} of ${d.name}`);
        vscr.replaceChildren(el("div.sm-pg", { style: { width: base.width * k + "px", height: base.height * k + "px" } }, c, hl)); on = { key, page: d.id + h.n, its, at: join(its, !!p.its).at, k, hl };
      }
      mark(d, i);
    } catch (e) { if (me !== vs) return; on = null; console.warn(e); vscr.replaceChildren(el("p.bad", {}, "This page could not be shown. " + reason(e))); }
  }
  function mark(d, i) {
    const n = d.hits[i].n, l = []; let now;
    // Pieces that touch on one line get one outline.
    const paint = (r, cur) => { const k = on.k, n = el("i" + (cur ? ".now" : ""), { style: { width: r.w * k + "px", height: r.size * 1.2 * k + "px", transform: `translate(${r.x * k}px,${r.y * k}px) rotate(${r.ang}deg) translate(0,${-r.size * 0.93 * k}px)` } }); l.push(n); if (cur) now ||= n; };
    d.hits.forEach((h, x) => {
      if (h.n !== n) return; for (const [a, b] of parts(h)) for (const r of spots(on.its, on.at, ...syllables(d.pages[n].s, a, b))) paint(r, x === i);
    });
    on.hl.replaceChildren(...l); if (!now) return;
    const a = now.getBoundingClientRect(), b = vscr.getBoundingClientRect(); vscr.scrollTop += a.top - b.top - b.height / 3; if (a.left < b.left + 10 || a.right > b.right - 10) vscr.scrollLeft += a.left - b.left - b.width / 4;
  }
  /* ---------- Collecting the pages: gather.js ---------- */
  const full1 = (d) => (d.path ? d.path + "/" : "") + d.name, plus1 = (l) => [...l].sort((a, b) => a - b).map((n) => n + 1);
  /** Everything that was not searched, file by file. */
  const missed = () => docs.flatMap((d) => {
    const x = (pages, why) => ({ d, name: full1(d), pages, why }); if (d.st !== "done") return [x(null, { locked: "it is locked", failed: "it could not be opened" }[d.st] || "it was not read yet")];
    const pic = d.scans.filter((n) => !d.odd.has(n)), none = d.read.filter((r) => r.got !== "words").map((r) => r.i);
    return [pic.length && x(plus1(pic), pic.length === 1 ? "a picture that was not read" : "pictures that were not read"), d.odd.size && x(plus1(d.odd.keys()), "stored in a way that cannot be searched"), d.bad.length && x(plus1(d.bad), "could not be opened"), none.length && x(plus1(none), "no words were found in the picture")].filter(Boolean);
  });
  /** The corners of the matches on pages ns of a file, as the file itself counts them. */
  async function corners(d, ns) {
    const res = new Map(), j = await open(d);
    try {
      for (const n of ns) {
        const p = d.pages[n], pg = await j.getPage(n + 1), vp = pg.getViewport({ scale: 1, ...(p.its && { rotation: p.turn }) }), its = p.its || (await textOf(pg)), at = join(its, !!p.its).at, l = [];
        for (const h of d.hits) if (h.n === n) for (const [a, b] of parts(h)) for (const r of spots(its, at, ...syllables(p.s, a, b))) { const t = (r.ang * Math.PI) / 180, c = Math.cos(t), v = Math.sin(t), to = (x, y) => vp.convertToPdfPoint(r.x + x * c - y * v, r.y + x * v + y * c), up = -r.size * 0.93, low = r.size * 0.27; l.push([to(0, up), to(r.w, up), to(r.w, low), to(0, low)]); }
        res.set(n, l); pg.cleanup();
      }
    } finally { j.loadingTask.destroy(); } return res;
  }
  const spot0 = el("div"), spot1 = el("div"), spot2 = el("div"), spot3 = el("div", { style: { display: "contents" } });
  import("./gather.js").then((m) => {
    G = m.gather({ docs: () => docs, words: () => used, every: () => every, busy: () => running, missed, guessed: () => docs.filter((d) => d.read.some((r) => r.got === "words")).map((d) => ({ name: full1(d), pages: plus1(d.read.filter((r) => r.got === "words").map((r) => r.i)) })), searched: () => docs.reduce((n, d) => n + d.pages.length, 0), name: full1, key: (d) => d.pw, spots: corners, gaps: () => { gaps.open = true; gaps.scrollIntoView({ block: "start", behavior: still.matches ? "auto" : "smooth" }); why.focus({ preventScroll: true }); } });
    spot0.replaceWith(G.top); spot1.replaceWith(G.opts); spot2.replaceWith(G.box); spot3.replaceWith(G.bar); docs.forEach((d) => d.hits.length && place(d)); look();
  }).catch((e) => console.warn(e)); // the search works without it

  let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { if (cur && !pane.hidden && on && !on.key.includes(`,${vscr.clientWidth},`)) view(cur.d, cur.i); }, 200); });

  /* ---------- The page ---------- */
  const step2 = el("section.step", { hidden: true }, results, sum, el("div.fld.ck.sm-whole", {}, el("label", { for: "sm-w" }, "Whole words and numbers only", el("small", {}, "Off: 500 also finds 1,500, and tax also finds taxes.")), whole), more1, el("div.gth-how", {}, addB, howBox), tooShort, hint, gaps, spot0, two, spot1), first = el("p.sm-first", { role: "status" });
  root.append(el("div.plate.work.sm", {}, el("section.step", {}, el("h2", {}, "1. Your PDFs"), dz.box, added, pile), step2, spot2,
    el("section.step.run", {}, el("div.sm-bar", {}, el("label", { for: "sm-q" }, "Find a word or number"), box, el("div.sm-now", {}, m.box, stopB, restB), first, live, spot3))), full);
  look();
  return { take: (fs) => add([...fs].map((f) => [f, ""])) };
};
export default { "search-pdfs": { mount } };
