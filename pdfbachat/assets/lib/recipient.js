// "Is this file for this person?": looks for a name, number or email address in PDFs before they are sent, and shows the place where it stands.
// Three answers: found, close (one letter or digit off, part of a longer number), not found. What could not be read is never called "not found". Nothing typed is kept. Look: recipient.css.
import { el, langSelect, intake, tryKey, openJs, readPage, render, size, tick, uid } from "./core.js";
import { dropzone, meter, busy, toast, askPassword, errorText } from "./ui.js";
import { button, keepLang, tool, put } from "./kit.js";
import { join, plain, searchable, textOf, isPicture, spots } from "./find.js";
import { ring } from "./doubt.js";
import { unseen } from "./privacy.js";
import { see } from "./look.js";
import { look as letters, toCheck, drop } from "./copyable.js";

const CUT = "\u0001", num = (n) => n.toLocaleString(), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`;

/* ---------- Text as it is compared ---------- */
const SAME = { "ł": "l", "ø": "o", "đ": "d", "ð": "d", "ħ": "h", "ı": "i", "ß": "ss", "æ": "ae", "œ": "oe", "þ": "th", "ς": "σ", "ى": "ي", "ی": "ي", "ک": "ك", "ٱ": "ا" };
/** A digit of any script as 0 to 9. The ten digits of a script always stand together, zero first. */
const digit = (c) => { const n = c.codePointAt(0); let z = n; while (n - z < 9 && /\p{Nd}/u.test(String.fromCodePoint(z - 1))) z--; return String(n - z); };
/** Small letters without accents, digits of every script as 0 to 9. Vowel signs of Indian letters stay: they are letters. */
export const fold = (s) => s.normalize("NFKD").replace(/[\u0300-\u036f\u0591-\u05c7\u0640\u064b-\u065f\u0670\u093c\u09bc\u0a3c\u0abc\u0b3c\u0cbc]/g, "").normalize("NFC").toLowerCase().replace(/[łøđðħıßæœþςىیکٱ]|[^\P{Nd}0-9]/gu, (c) => SAME[c] ?? digit(c)).replace(/[\u0300-\u036f]/g, "");
/** Scripts without spaces between the words, or with endings that hang on to a name. */
const SOLID = /[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}\p{Script=Thai}\p{Script=Lao}\p{Script=Khmer}\p{Script=Myanmar}]/u;
/** Two words that are nearly the same: one letter other, missing or added, or two neighbours changed over. */
export function near(a, b) {
  const x = [...a], y = [...b], d = y.length - x.length; if (a === b || Math.abs(d) > 1) return false;
  let p = 0, e = 0; const n = Math.min(x.length, y.length); while (p < n && x[p] === y[p]) p++; while (e < n - p && x[x.length - 1 - e] === y[y.length - 1 - e]) e++;
  const left = n - p - e; return d ? left === 0 : left === 1 || (left === 2 && x[p] === y[p + 1] && x[p + 1] === y[p]);
}
const count = (s) => (s.match(/[\p{L}\p{N}]/gu) || []).length, clean = (s) => s.replace(/[\u0000-\u0008\u200b-\u200f\u202a-\u202e]/g, "").replace(/\s+(?=\p{M})/gu, "").replace(/\s+/g, " ").trim();
const RTL = /[\u0590-\u05ff\u0600-\u065f\u066e-\u06ef\u06fa-\u08ff\ufb1d-\ufdff\ufe70-\ufeff]/;
/** Many programs write Arabic and Hebrew letter by letter from the left, and in shapes. Such lines are put in the order people read them. */
function readable(its) {
  const res = []; let line = [];
  const end = () => {
    const l = line.filter((x) => RTL.test(x.s)); line.some((x) => x.eol) && (line.at(-1).eol = true); let up = 0; for (let i = 1; i < l.length; i++) up += l[i].x > l[i - 1].x ? 1 : -1;
    if (up > 0) {
      const eol = line.at(-1).eol; line.reverse(); const ltr = (x) => !RTL.test(x.s) && /[\p{L}\p{N}]/u.test(x.s);
      for (let i = 0; i < line.length; i++) if (ltr(line[i])) { let j = i; for (let k = i + 1; k < line.length && !RTL.test(line[k].s); k++) if (ltr(line[k])) j = k; line.splice(i, j - i + 1, ...line.slice(i, j + 1).reverse()); i = j; }
      line = line.map((x, i) => ({ ...x, eol: eol && i === line.length - 1 }));
    }
    for (const x of line) res.push(/[\ufb1d-\ufdff\ufe70-\ufeff]/.test(x.s) ? { ...x, s: x.s.normalize("NFKC") } : x); line = [];
  };
  for (const x of its) { const p = line[0]; if (p && (x.ang !== p.ang || Math.abs(x.y - p.y) > p.size * 0.5)) end(); line.push(x); if (x.eol) end(); } if (line.length) end(); return res;
}
const pageItems = async (pg) => { const its = await textOf(pg); return its.some((x) => RTL.test(x.s)) ? readable(its) : its; };
/** A page as words and as groups of letters and digits. All places are places in k.t. */
export function parse(s) {
  const k = searchable(s, true), t = k.t, words = [];
  for (const m of t.matchAll(/[\p{L}\p{M}\p{N}'\u0001]+/gu)) {
    const a0 = m[0].match(/^['\u0001]*/)[0].length, w = m[0].slice(a0).replace(/['\u0001]+$/, ""), a = m.index + a0; if (!w) continue;
    // A word cut at the end of a line is one word, or two that had a hyphen: Mül-ler, Jean-Pierre. The first is tried first.
    const cut = w.includes(CUT) && w.split(CUT), o = { a, b: a + w.length, f: fold(w.replace(/[\u0001']/g, "")), own: w.includes("'") && fold(w.slice(0, w.lastIndexOf("'")).replace(/[\u0001']/g, "")) };
    if (cut) { o.parts = []; let q = a; for (const c of cut) { if (c) o.parts.push({ a: q, b: q + c.length, f: fold(c) }); q += c.length + 1; } }
    words.push(o);
  }
  const groups = (re) => [...t.matchAll(re)].map((m) => ({ a: m.index, b: m.index + m[0].length, f: fold(m[0]) }));
  return { s, k, t, words, split: words.some((w) => w.parts) && words.flatMap((w) => w.parts || [w]), get digits() { const v = groups(/\p{Nd}+/gu); Object.defineProperty(this, "digits", { value: v }); return v; }, get codes() { const v = groups(/[\p{L}\p{M}\p{N}]+/gu); Object.defineProperty(this, "codes", { value: v }); return v; } };
}
/** What was typed -> how to look for it, or null when it is too short. */
export function wanted(typed) {
  const text = clean(typed.normalize("NFC")), t = plain(text).t, f = fold(t); if (count(f) < 2) return null;
  const q = { text, kind: "name" }; if (/^\S+@\S+$/.test(f)) return { ...q, kind: "email", f };
  const all = f.replace(/[^\p{L}\p{M}\p{N}]/gu, ""); if (!/\p{L}/u.test(f)) return { ...q, kind: "number", f: all };
  if (SOLID.test(f)) return { ...q, solid: true, f: all };
  q.words = [...text.replace(/[‘’‛]/g, "'").matchAll(/[\p{L}\p{M}\p{N}']+/gu)].map((m) => ({ s: m[0], f: fold(m[0].replace(/'/g, "")) })).filter((w) => w.f);
  return /\d/.test(all) ? { ...q, kind: "number", code: true, f: all } : q;
}

/* ---------- Names ---------- */
const SMALL = new Set("de da do dos das del della di du la le van von der den zu bin bint ibn al el y e i".split(" "));
/** May two words that stand at x and y be one name? 0: yes. 2: perhaps, they may be two people. back: the order is turned round. */
function between(P, x, y, back) {
  const { t, k, s } = P, gap = t.slice(x.b, y.a), row = /[\t\n]/; if (/[;:|•!?]|\. |\.$| - /.test(gap) && !/^\s?\p{L}\./u.test(gap) && !(x.f.length === 1 && gap === ". ")) return 2;
  const end = /\n/.test(gap) ? "\n" : row, head = t.slice(0, x.a).split(end).pop(), tail = t.slice(y.b).split(end)[0], some = (z) => /[\p{L}]{2}/u.test(z);
  if (row.test(gap)) return !some(head) || !some(tail) || (/\n/.test(gap) && !back && head.length + x.b - x.a > 40) ? 0 : 2; // broken over a line, or two entries of a list
  if (gap.includes(",")) { const was = /([\p{L}\p{M}'-]+) $/u.exec(head); const before = was && /\p{Lu}/u.test(s[k.from[x.a - was[0].length]] || ""); return before || (!back && (/,\s*$/.test(head) || /^\s*(?:,|&|(?:and|or|und|oder|et|ou|y|e|o|en|of)\s)/.test(tail))) ? 2 : 0; } // "Souza, Maria", but not "Pedro Souza, Maria Costa"
  return 0;
}
function names(P, q, list, res) {
  const want = q.words, n = want.length, fits = (w, x) => (w.f === x.f || (w.own && w.own === x.f) ? 0 : count(x.f) >= 5 && near(w.f, x.f) ? 1 : n > 1 && count(w.f) === 1 && x.f.length > 1 && x.f.startsWith(w.f) ? 2 : 9);
  for (let i = 0; i < list.length; i++) {
    const used = new Set(), got = []; let bad = 0, why = "", small = 0, extra = 0, odd = null;
    const take = (w) => { let best = -1, c = 9; want.forEach((x, k) => { const v = used.has(k) ? 9 : fits(w, x); if (v < c) { c = v; best = k; } }); if (best < 0 || bad + c > 2) return false; used.add(best); got.push({ w, k: best, c }); bad += c; if (c) { why = c === 1 ? "letter" : "first"; odd = [want[best], w]; } return true; };
    if (!take(list[i])) continue;
    for (let j = i + 1; j < list.length && used.size < n; j++) {
      if (take(list[j])) continue; const last = got.at(-1).w, gap = P.t.slice(last.b, list[j].b + 1);
      if (count(list[j].f) === 1 || SMALL.has(list[j].f)) { if (++small > 3) break; } else if (++extra > (/[\t\n:]/.test(gap) || extra > 1 ? 4 : 1)) break; if (list[j].b - last.b > 45) break;
    }
    const left = want.filter((_, k) => !used.has(k)); if (left.length) { if (!left.every((x) => SMALL.has(x.f)) || got.length < 2) continue; bad += 2; why ||= "part"; }
    if (extra) { bad += 2; why ||= "apart"; }
    if (!extra) for (let g = 1; g < got.length; g++) if (between(P, got[g - 1].w, got[g].w, got[g].k < got[g - 1].k)) { bad += 2; why ||= "two"; break; }
    if (bad <= 2) res.push({ a: got[0].w.a, b: got.at(-1).w.b, bad, why, odd, ws: got.map((g) => g.w) });
  }
}
/** Chinese, Japanese, Korean, Thai: letter after letter, spaces and line ends do not count. */
function solid(P, q, res) {
  const at = []; let t = ""; for (let i = 0; i < P.t.length; i++) if (/[\p{L}\p{M}\p{N}\ud800-\udfff]/u.test(P.t[i])) { const f = fold(P.t[i]); for (const _ of f) at.push(i); t += f; }
  for (let i = t.indexOf(q.f); i >= 0; i = t.indexOf(q.f, i + q.f.length)) res.push({ a: at[i], b: at[i + q.f.length - 1] + 1, bad: 0, why: "", solid: true });
  if (res.length || count(q.f) < 5) return; const n = q.f.length;
  for (let i = 0; i + n <= t.length; i++) if (near(t.slice(i, i + n), q.f)) res.push({ a: at[i], b: at[i + n - 1] + 1, bad: 1, why: "letter", odd: [{ s: q.text }, null] });
}

/* ---------- Numbers and codes: 12-345-678, 12 345 678, (011) 98765-4321, KD-12345 ---------- */
const LINK = /^ ?(?:[-./(]|\)[-(]?|\+)? ?$|^ \(|^\) $|^,$/;
function codes(P, q, G, res) {
  const { t } = P, n = q.f.length, sep = (i) => (G[i] && G[i + 1] ? t.slice(G[i].b, G[i + 1].a) : null);
  const on = (i) => { const s = sep(i); return s != null && LINK.test(s) && !(s === "," && G[i + 1].f.length > 2) ? s : null; }, tight = (s) => s && /^[-./,]$/.test(s);
  /** Groups with spaces that are one long number: 1234 5678 9012, 98765 43210. */
  const oneOf = (i, j) => { let a = i, b = j; while (on(a - 1) != null) a--; while (on(b) != null) b++; if (a === i && b === j) return null; const l = G.slice(a, b + 1).map((g) => (/^\d+$/.test(g.f) ? g.f.length : 0)), e = l.at(-1); return e >= 3 && l.slice(1).every((x) => x === e) && l[0] <= e && l[0] ? [a, b] : null; };
  for (let i = 0; i < G.length; i++) {
    let cat = "", space = false;
    for (let j = i; j < G.length; j++) {
      if (j > i) { const s = on(j - 1); if (s == null) break; space ||= /\s/.test(s); } cat += G[j].f; if (cat.length > n + 14) break; if (cat.length < n - 4) continue;
      const L = on(i - 1), R = on(j), cents = R != null && /^[.,]$/.test(R) && G[j + 1].f.length < 3 && !tight(on(j + 1)), whole = !tight(L) && (!tight(R) || cents), put = (bad, why, x = i, y = j, o = {}) => res.push({ a: G[x].a, b: G[y].b, bad, why, odd: [{ s: q.text }, null], ...o });
      if (cat === q.f && whole) {
        // 12345.00, $12345 and 123.45 are amounts, not the number of a person. Typed with its own dot or sign it was meant so.
        const last = j > i && on(j - 1), sum = cents || (/^\p{Nd}+$/u.test(q.text) && last && /^[.,]$/.test(last) && G[j].f.length === 2 && (j - i < 2 || on(j - 2) !== last)), b = G[cents ? j + 1 : j].b, pre = /\p{Sc} ?$/u.exec(t.slice(0, G[i].a)), post = /^ ?\p{Sc}/u.exec(t.slice(b));
        if (sum || ((pre || post) && !/\p{Sc}/u.test(q.text))) { res.push({ a: G[i].a - (pre?.[0].length || 0), b: b + (post?.[0].length || 0), bad: 1, why: "sum", odd: [{ s: q.text }, null] }); continue; }
      }
      if (cat === q.f) { const long = oneOf(i, j); if (whole && !long) put(0, ""); else { let [a, b] = long || [i, j]; while (tight(on(a - 1))) a--; while (tight(on(b))) b++; put(1, "long", a, b); } continue; }
      if (!whole || (space && oneOf(i, j))) continue; if (n >= 6 && near(cat, q.f)) { put(1, "digit"); continue; }
      if (q.code || !/^\d+$/.test(cat)) continue; let e = 0; while (e < Math.min(n, cat.length) && cat[cat.length - 1 - e] === q.f[n - 1 - e]) e++;
      if (e >= 8 && n - e <= 4 && cat.length - e <= 4) put(1, "tail", i, j, { e }); else if (n >= 4 && !space && cat.includes(q.f)) put(1, "long");
    }
  }
}
function emails(P, q, res) {
  for (const m of P.t.matchAll(/[^\s,;:<>()"[\]]+@(?:[^\s,;:<>()"[\]]+(?:\n(?=[\p{L}\d.-]*\.\p{L})|(?<=[.-])\n)?)+/gu)) {
    const s = m[0].replace(/[.'\s]+$/, ""), f = fold(s).replace(/\n/g, ""), is = [f.replaceAll(CUT, ""), f.replaceAll(CUT, "-")], at = { a: m.index, b: m.index + s.length };
    if (is.includes(q.f)) res.push({ ...at, bad: 0, why: "" }); else if (is.some((x) => near(x, q.f))) res.push({ ...at, bad: 1, why: "letter", odd: [{ s: q.text }, null] });
  }
}
/** All places of q on a page: [{a, b: in the page's own text, says, bad: 0 found, 1 and 2 close, why, odd}] */
export function look(P, q) {
  const res = [], { k, s } = P;
  if (q.kind === "email") emails(P, q, res); else if (q.solid) solid(P, q, res); else {
    if (q.kind === "number") codes(P, q, q.code ? P.codes : P.digits, res);
    if (q.words && (!q.code || q.words.length > 1)) { names(P, q, P.words, res); if (P.split) names(P, q, P.split, res); }
  }
  const seen = new Set(), orig = (x) => [k.from[x.a], k.to[x.b - 1]], out = [];
  for (const h of res.sort((x, y) => x.bad - y.bad || x.a - y.a)) {
    if (out.some((o) => h.a < o.kb && h.b > o.ka)) continue; let [a, b] = orig(h); if (q.kind === "number" && a > 0 && /[(+]/.test(s[a - 1])) a--; const key = a + "-" + b; if (seen.has(key)) continue; seen.add(key);
    // A number with letters around it, such as AB12345, is shown with them.
    let x = a, y = b; if (q.kind === "number" && !q.code) { while (x > 0 && /[\p{L}\p{M}]/u.test(s[x - 1])) x--; while (y < s.length && /[\p{L}\p{M}]/u.test(s[y])) y++; }
    out.push({ a, b, ka: h.a, kb: h.b, says: clean(s.slice(x, y)), rows: h.why === "two" && s.slice(a, b).includes("\n") && rows(s, h.ws.map(orig)), bad: h.bad, why: h.why, e: h.e, solid: h.solid, odd: h.odd && [h.odd[0].s, h.odd[1] ? clean(s.slice(...orig(h.odd[1]))) : null] });
  }
  return out.sort((x, y) => x.a - y.a);
}
/** The lines on which the words ws stand, with the words marked: [[text, <b>, text], ...] */
function rows(s, ws) {
  const by = new Map(); for (const w of ws.sort((x, y) => x[0] - y[0])) { const a = s.lastIndexOf("\n", w[0] - 1) + 1; (by.get(a) || by.set(a, []).get(a)).push(w); }
  const flat = (x) => x.replace(/\s+/g, " "); return [...by].map(([a, l]) => { const e = s.indexOf("\n", l.at(-1)[1]), r = []; let i = Math.max(a, l[0][0] - 40); if (i > a) r.push("…"); for (const [x, y] of l) { r.push(flat(s.slice(i, x)), ["b", s.slice(x, y)]); i = y; } const z = Math.min(e < 0 ? s.length : e, i + 40); r.push(flat(s.slice(i, z)), z < (e < 0 ? s.length : e) ? "…" : ""); return r.filter(Boolean); });
}
/** a and b with the letters that differ marked in each. */
function differ(a, b) {
  const cut = (s) => (Intl.Segmenter ? [...new Intl.Segmenter().segment(s)].map((x) => x.segment) : [...s]), x = cut(a), y = cut(b), eq = (p, q) => fold(p) === fold(q); let p = 0, e = 0; const n = Math.min(x.length, y.length);
  while (p < n && eq(x[p], y[p])) p++; while (e < n - p && eq(x[x.length - 1 - e], y[y.length - 1 - e])) e++;
  return [x, y].map((l) => { const m = l.slice(p, l.length - e).join(""); return [l.slice(0, p).join(""), m && el("b.whx-odd", {}, m), l.slice(l.length - e).join("")].filter(Boolean); });
}
/** The whole name with the odd word marked in it. */
const inside = (all, word, marked) => { const i = all.indexOf(word); return i < 0 ? [all] : [all.slice(0, i), ...marked, all.slice(i + word.length)].filter(Boolean); };
/** [0, 1, 3] -> "pages 1, 2 and 4". Long runs become "3 to 40". */
function onPages(l) {
  const r = []; for (let i = 0, j; i < l.length; i = j + 1) { j = i; while (l[j + 1] === l[j] + 1) j++; if (j - i > 1) r.push(`${num(l[i] + 1)} to ${num(l[j] + 1)}`); else for (let k = i; k <= j; k++) r.push(num(l[k] + 1)); }
  if (r.length > 12) return many(l.length, "page"); return `page${l.length === 1 ? "" : "s"} ${r.length > 1 ? r.slice(0, -1).join(", ") + " and " + r.at(-1) : r[0]}`;
}

/* ---------- The page ---------- */
const SIGN = { yes: "✓", near: "≈", no: "!", ask: "?" }, sign = (k) => el("i.whx-s." + k, { "aria-hidden": "true" }, SIGN[k]), bdi = (s) => el("bdi", { dir: "auto" }, s);
const mount = (root) => {
  let docs = [], qs = [], cur = null, picked = false, running = false, stopped = false, job = 0, wait, live = null, shown = 24; const still = matchMedia("(prefers-reduced-motion:reduce)");
  const typed = () => rows.map((r) => r.i.value);

  /* 1. Files */
  const dz = dropzone({ accept: ".pdf,application/pdf", multi: true, raw: true, label: "Choose PDFs", onfiles: (l) => add(l.map((x) => x.file)) }); dz.others = () => docs.map((d) => d.file);
  const files = el("ol.files.whx-files"), said = el("p.small", { hidden: true, role: "status" }), clearB = button("Start again", () => { for (const d of docs) d.gone = true; docs = []; for (const r of rows.splice(1)) r.box.remove(); rows[0].i.value = ""; label(); change(); dz.box.querySelector(".btn").focus(); });
  function add(fs) {
    let twice = 0; for (const f of fs) { const key = [f.name, f.size, f.lastModified].join("|"); if (docs.some((d) => d.key === key)) { twice++; continue; } docs.push({ id: uid(), key, file: f, name: f.name, st: "wait", pages: [] }); }
    said.hidden = !twice; said.textContent = twice ? `${many(twice, "file")} ${twice === 1 ? "is" : "are"} already in the list.` : ""; cur = null; picked = false; stopped = false; change(); return pump();
  }
  function remove(d) { const i = docs.indexOf(d); d.gone = true; docs.splice(i, 1); if (cur === d) { cur = null; picked = false; } change(); ((docs[i] || docs[i - 1])?.li?.querySelector(".ib") || dz.box.querySelector(".btn")).focus(); }

  /* 2. Who */
  const rows = [], fields = el("div.whx-fields"), more = button("Add another", () => { row().focus(); label(); });
  function row() {
    const id = "whx-" + uid(), i = el("input", { type: "text", id, dir: "auto", autocomplete: "off", autocapitalize: "none", autocorrect: "off", spellcheck: "false", enterkeyhint: "search", maxlength: "120", "aria-describedby": "whx-hint", oninput: () => { dim(); clearTimeout(wait); wait = setTimeout(change, 300); }, onkeydown: (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); check(); } }, onfocus: lift, onblur: () => setTimeout(lift, 50) });
    const lab = el("label", { for: id }), x = el("button.ib", { type: "button", onclick: () => { const k = rows.indexOf(r); rows.splice(k, 1); r.box.remove(); label(); change(); (rows[k] || rows[k - 1]).i.focus(); } }, "×"), r = { i, lab, x, box: el("div.whx-f", {}, lab, i, x) }; rows.push(r); fields.append(r.box); return i;
  }
  const label = () => { rows.forEach((r, k) => { r.lab.textContent = "Name or number" + (k ? ` ${k + 1}` : ""); r.x.hidden = rows.length < 2; r.x.setAttribute("aria-label", `Remove name or number ${k + 1}`); }); more.hidden = rows.length > 3; };
  row(); label();

  /* ---------- Reading, one file at a time ---------- */
  const m = meter({ stop: true });
  async function pump() {
    if (running) return; running = true; draw(); let d;
    try {
      while ((d = docs.find((x) => x.st === "wait" || x.todo?.length || x.ask))) {
        const at = docs.length > 1 ? `file ${num(docs.indexOf(d) + 1)} of ${num(docs.length)}` : "the file", ocr = !!d.todo?.length, ask = !ocr && d.ask; m.set((docs.indexOf(d) + 0.02) / docs.length, `${ask ? "Checking" : "Reading"} ${at}`);
        try { await (ocr ? readPictures(d) : ask ? compared(d, at) : read(d, at)); } catch (e) { if (m.stopping) throw e; if (d.gone) continue; d.todo = []; if (ask) { console.warn(e); d.ask = false; d.sure = "no"; } else if (ocr) toast(`“${d.name}” could not be read again. ${errorText(e)}`); else { d.st = "failed"; d.say = errorText(e); } } list();
      }
      m.done();
    } catch (e) { stopped = true; for (const x of docs) { x.todo = []; if (x.ask) { x.ask = false; x.sure = "no"; } } m.fail(e, false, { say: "Stopped. What was not read is marked.", acts: docs.some((x) => x.st === "wait") ? [button("Read the rest", () => { stopped = false; pump(); })] : [] }); }
    running = false; drop(); const shut = docs.filter((x) => x.st === "locked"); await change(); if (shut.length === 1 && !shut[0].asked) { shut[0].asked = true; unlock(shut[0]); }
  }
  async function read(d, at) {
    let f; try { f = await intake(d.file); } catch (e) { if (e.kind !== "locked") throw e; d.st = "locked"; d.lock = e.locked; return; } if (d.gone) return;
    const j = await openJs(f.bytes), pages = []; d.bytes = f.wasLocked ? f.bytes : null; d.wasLocked = f.wasLocked;
    try {
      for (let i = 0; i < j.numPages; i++) {
        m.set((docs.indexOf(d) + (i + 0.5) / j.numPages) / docs.length, `Reading ${docs.length > 1 ? at + ", " : ""}page ${num(i + 1)} of ${num(j.numPages)}`); if (d.gone) return;
        try { const pg = await j.getPage(i + 1), its = await pageItems(pg), s = join(its).s, no = await isPicture(pg, its); pages.push({ s, no: no ? (s.replace(/\s/g, "").length >= 12 && /[\uFFFD\uE000-\uF8FF\u0001-\u0008\u007F-\u009F]|[\u0900-\u0DFF][!"#$%&*+<=>@^~]/.test(s) ? "odd" : "pic") : "" }); pg.cleanup(); } catch (e) { if (m.stopping) throw e; console.warn(e); pages.push({ s: "", no: "bad" }); }
      }
      const i = await j.getMetadata().then((x) => x.info, () => ({})); d.info = Object.entries({ ...i, ...i?.Custom }).filter(([k, v]) => typeof v === "string" && !/^(PDFFormatVersion|Language|EncryptFilterName|CreationDate|ModDate|Producer|Creator)$/.test(k)).map(([k, v]) => [k, v]);
    } finally { j.loadingTask.destroy(); }
    d.pages = pages; d.st = "done";
  }
  /** Before a file is said not to have a name: are its letters the ones that are seen? Pages where they are not have to be read from their picture. Done once a file. */
  async function compared(d, at) {
    await using(d, async (j) => {
      const r = await letters(j, (p, say) => { if (d.gone) throw new Error("gone"); m.set((docs.indexOf(d) + p) / docs.length, docs.length > 1 ? `Checking the letters of ${at}` : say); }); d.ask = false; d.sure = r.blind ? "no" : "yes"; let bad = false;
      for (const p of r.pages) { const q = d.pages[p.i]; if (p.state === "bad" && !q.no && !q.pic && !q.ocr) { q.no = "odd"; bad = true; } }
      if (bad) { const l = [...r.langs].filter((x) => x !== "eng"), o = [...langs.options].find((o) => { const v = o.value.split("+"); return l.length ? v.includes(l[0]) : o.value === "eng"; }); if (o) langs.value = o.value; }
    });
  }
  async function unlock(d) {
    for (let no = false; ; no = true) { const pw = await askPassword(d.name, no); if (pw == null || d.gone) return; try { if (await tryKey(d.lock, pw)) break; } catch (e) { d.st = "failed"; d.say = errorText(e); return change(); } }
    for (const x of docs) if (x.st === "locked") { x.st = "wait"; x.asked = false; } d.asked = true; pump(); // people often use one password for all
  }
  const langs = langSelect({ onchange: () => keepLang(langs.value) });
  async function readPictures(d) {
    const j = await openJs(await bytesOf(d));
    try {
      for (const all = d.todo.length; d.todo.length; ) {
        const i = d.todo[0], n = all - d.todo.length, tell = (p) => { if (!m.stopping) m.set((n + (p || 0)) / all, `Reading page ${num(n + 1)} of ${num(all)} from its picture`); }; tell(0); if (d.gone) return;
        try {
          const pg = await j.getPage(i + 1), r = await readPage(pg, { ocr: d.anew || d.pages[i].no === "odd" ? "always" : "auto", langs: langs.value, onProgress: tell }), p = d.pages[i];
          if (r.scanned) { const its = r.items.map(({ s, x, y, w, size, ang, eol, fam }) => ({ s, x, y, w, size, ang, eol, fam })); const o = { s: join(its, true).s, its, turn: r.page.getViewport({ scale: 1 }).rotation, no: "", pic: true }; if (d.anew || p.no === "odd") { p.ocr = o; p.no = ""; } else d.pages[i] = o; } else if (!d.anew) d.pages[i] = p.no === "odd" || !p.s.trim() ? { ...p, no: "none" } : { ...p, no: "", pic: true };
        } catch (e) { if (m.stopping || /text reader did not load/.test(e?.message)) throw e; console.warn(e); if (!d.anew) d.pages[i] = { ...d.pages[i], no: "none" }; }
        d.todo.shift();
      } d.read ||= d.anew;
    } finally { d.anew = false; j.loadingTask.destroy(); }
  }
  const bytesOf = async (d) => d.bytes || new Uint8Array(await d.file.arrayBuffer());
  /** The file that is on the screen stays open; any other is opened for one look. */
  async function using(d, fn) {
    if (live?.d === d) return fn(await live.j); const j = await openJs(await bytesOf(d)); try { return await fn(j); } finally { j.loadingTask.destroy(); }
  }
  function hold(d) { if (live?.d === d) return; const old = live; live = d && { d, j: bytesOf(d).then((b) => openJs(b)) }; live?.j.catch(() => {}); old?.j.then((j) => j.loadingTask.destroy(), () => {}); }

  /* ---------- Looking ---------- */
  /** Takes the old answer away at once. Its place stays, so that nothing jumps. */
  const dim = () => { two.classList.add("old"); aim(); now.replaceChildren("Looking…"); };
  /** The answers for what is typed now: d.res[i] = {hits, close, name, info}. */
  async function change() {
    clearTimeout(wait); const me = ++job; if (docs.length) dim(); qs = typed().map(wanted).filter(Boolean); qs = qs.filter((q, i) => qs.findIndex((x) => fold(x.text) === fold(q.text)) === i); for (const d of docs) d.res = null; shown = 24; if (running) return draw(); let t = performance.now();
    if (qs.length) for (const d of docs) {
      if (d.st !== "done") continue; const res = qs.map(() => ({ hits: [], close: [] }));
      for (const [n, p] of d.pages.entries()) { p.k ||= parse(p.s); if (p.ocr) p.ocr.k ||= parse(p.ocr.s);
        qs.forEach((q, i) => { let l = look(p.k, q); if (p.ocr && l.every((h) => h.bad)) { const o = look(p.ocr.k, q).map((h) => ({ ...h, from: p.ocr })); if (!l.length || o.some((h) => !h.bad)) l = o; } for (const h of l) res[i][h.bad ? "close" : "hits"].push({ n, ...h }); }); if (performance.now() - t > 24) { await tick(); if (me !== job) return; t = performance.now(); } }
      const fname = parse(d.name.replace(/\.pdf$/i, "").replace(/[_+]/g, " ")); qs.forEach((q, i) => { const r = res[i], ok = (P) => look(P, q).some((h) => !h.bad); r.name = ok(fname); r.info = d.info?.filter(([, v]) => ok(parse(v))).map(([k]) => k); });
      d.res = res; try { await visible(d, me); } catch (e) { console.warn(e); } if (me !== job) return;
      if (!d.sure && d.res.some((r) => !r.hits.length) && d.pages.some((p) => !p.no && !p.pic && !p.ocr && p.s.trim())) d.ask = true;
    }
    if (docs.some((d) => d.ask)) return pump(); draw();
  }
  /** Words under a black box, or that cannot be seen, are not "found". Each page with a hit is looked at once. */
  async function visible(d, me) {
    const ns = [...new Set(d.res.flatMap((r) => r.hits.filter((h) => !h.from).map((h) => h.n)))].filter((n) => !d.pages[n].its); if (!ns.length) return;
    await using(d, async (j) => {
      for (const n of ns) {
        const pg = await j.getPage(n + 1); d.pages[n].cov ||= await unseen(pg).then((u) => ({ box: u.covered.flatMap((w) => w.boxes), hid: u.hidden.flatMap((w) => w.boxes) }), () => ({ box: [], hid: [] })); if (me !== job) return; const { box, hid } = d.pages[n].cov; if (!box.length && !hid.length) continue;
        const its = await pageItems(pg), at = join(its).at, on = (l, r) => { const [x, y, X, Y] = boxOf(r), cx = (x + X) / 2, cy = (y + Y) / 2; return l.some((b) => (cx > b.x && cx < b.x + b.w && cy > b.y && cy < b.y + b.h) || (b.x + b.w / 2 > x && b.x + b.w / 2 < X && b.y + b.h / 2 > y && b.y + b.h / 2 < Y)); };
        for (const r of d.res) for (const h of r.hits) if (h.n === n && !h.from) { const s = spots(its, at, h.a, h.b); h.out = s.some((q) => on(box, q)) ? "box" : s.some((q) => on(hid, q)) ? "hid" : ""; }
      }
    }); if (me !== job) return;
    for (const r of d.res) { r.under = r.hits.filter((h) => h.out); r.hits = r.hits.filter((h) => !h.out); }
  }
  /** What one name or number got in one file. */
  function state(d, r) {
    const un = d.pages.filter((p) => p.no).length, on = [...new Set(r.hits.map((h) => h.n))];
    if (r.hits.length) return { k: "yes", rank: 9, on, say: on.length > 3 ? `Found on ${num(on.length)} of ${num(d.pages.length)} pages` : `Found on ${onPages(on)}` };
    if (r.close.length) return { k: "near", rank: 4, say: un ? "Not found so far, but this is close" : "Not found, but this is close" };
    if (r.under?.length) return { k: "no", rank: 1, say: r.under[0].out === "box" ? "Only under a black box" : "Only in text that cannot be seen" };
    if (un) return { k: "ask", rank: 5, say: un === d.pages.length ? "Not read yet" : "Not on the pages that were read" };
    if (d.sure === "no" && !d.read) return { k: "ask", rank: 5, say: "Not found so far" };
    if (r.name || r.info?.length) return { k: "no", rank: 2, say: r.name ? "Only in the file name" : "Only in the hidden details" };
    return { k: "no", rank: 0, say: "Not found in this file" };
  }
  /** One file, all names: its worst row decides the sign. */
  function sum(d) {
    if (d.st === "locked") return { k: "ask", rank: 5, say: "Locked, not read" }; if (d.st === "failed") return { k: "ask", rank: 5, say: "Could not be read" }; if (d.st === "wait") return { k: "ask", rank: 6, say: running ? "Waiting" : "Not read" };
    if (!d.res) return null; const l = d.res.map((r) => state(d, r)), w = [...l].sort((a, b) => a.rank - b.rank)[0], n = l.filter((x) => x.k === "yes").length; return l.length === 1 ? w : { k: w.k, rank: w.rank, say: `${num(n)} of ${num(l.length)} found` };
  }
  const NOTHING = () => (typed().some((v) => v.trim()) ? "Type at least 2 letters or digits." : "Type a name or number to look for.");
  /** The top line over everything: for one file its own answer, for many how many do not mention it. */
  function headline() {
    if (!docs.length) return null; if (running) return { say: docs.some((d) => d.todo?.length) ? "Reading the pictures" : docs.some((d) => d.ask) && !docs.some((d) => d.st === "wait") ? "Checking the letters" : `Reading ${docs.length > 1 ? "the files" : "the file"}` }; if (docs.length === 1) return sum(docs[0]) || { say: NOTHING() }; if (!qs.length) return { say: NOTHING() };
    const l = docs.map(sum), n = docs.length, full = l.filter((x) => x.k === "yes").length, ask = l.filter((x) => x.k === "ask").length, not = n - full - ask, what = qs.length > 1 ? "everything you typed" : "it", rest = ask ? ` ${many(ask, "file")} could not be checked fully.` : "";
    return not ? { k: "no", say: `${num(not)} of ${num(n)} files ${not === 1 ? "does" : "do"} not mention ${what}.${rest}` } : ask ? { k: "ask", say: `${full ? `${num(full)} of ${num(n)} files ${full === 1 ? "mentions" : "mention"} ${what}.` : ""}${rest}`.trim() } : { k: "yes", say: `All ${num(n)} files mention ${what}.` };
  }

  /* ---------- Showing ---------- */
  const now = el("p.whx-now"), voice = el("span.vh", { role: "status" }), ans = el("section.step.whx-ans", { "aria-label": "Answer" }), top = el("div.whx-big"), listBox = el("div.whx-list", { hidden: true }, top), one = el("div", {}, files);
  function list() {
    if (docs.length > 1 && !running) docs.sort((a, b) => (sum(a)?.rank ?? 0) - (sum(b)?.rank ?? 0) || a.name.localeCompare(b.name, undefined, { numeric: true }));
    const had = files.contains(document.activeElement) && document.activeElement, multi = docs.length > 1;
    files.replaceChildren(...docs.map((d) => {
      const s = multi || d.st !== "done" ? sum(d) : null, about = [size(d.file.size), d.pages.length && many(d.pages.length, "page"), d.wasLocked && "opened with its password"].filter(Boolean).join(" · "), words = [el("b", { dir: "auto" }, d.name), s && el("em", {}, sign(s.k), s.say), el("i", {}, about)];
      d.li ||= el("li"); const b = d.li.querySelector(".whx-pick"); if (multi) { const f = b || el("button.whx-pick", { type: "button", onclick: () => { cur = d; picked = true; shown = 24; for (const x of docs) x.li.firstChild.setAttribute("aria-current", x === d); detail(); if (!wide()) jump(); } }); f.setAttribute("aria-current", d === cur); put(f, words); if (!b) d.li.replaceChildren(f); } else if (b || !d.li.firstChild) d.li.replaceChildren(el("span", {}, words)); else put(d.li.firstChild, words);
      if (d.li.children.length < 2) d.li.append(el("button.ib", { type: "button", "aria-label": "Remove " + d.name, onclick: () => remove(d) }, "×")); return d.li;
    }));
    if (had && had !== document.activeElement && had.isConnected) had.focus({ preventScroll: true });
  }
  const wide = () => matchMedia("(min-width:900px)").matches, jump = () => { title.focus({ preventScroll: true }); ans.scrollIntoView({ block: "start", behavior: still.matches ? "auto" : "smooth" }); };
  const title = el("h2", { tabindex: "-1" }, "3. What was found"), body = el("div");
  function draw() {
    const n = docs.length, multi = n > 1, h = headline(), hand = document.activeElement, at = files.contains(hand) && docs.find((d) => d.li?.contains(hand)); two.classList.remove("old"); busy(n > 0); two.classList.toggle("on", n > 0); two.classList.toggle("many", multi); aim(); clearB.hidden = !n; if (!n) m.done();
    if (!docs.includes(cur) || !picked) { cur = null; } list(); if (!cur) { cur = docs[0] || null; list(); }
    if (multi !== (files.parentNode === listBox)) (multi ? listBox : one).append(files); listBox.hidden = !multi; if (multi) put(top, h.k && sign(h.k), el("p", {}, h.say));
    ans.hidden = !n; put(now, h?.k && sign(h.k), el("span", {}, h?.say || "")); now.hidden = !n || running; if (h && !running && voice.textContent !== h.say) voice.textContent = h.say; hold(!running && cur?.st === "done" ? cur : null); if (n) detail(); lift();
    if (at && !files.contains(document.activeElement)) (hand.isConnected ? hand : at.li.querySelector(".ib")).focus({ preventScroll: true }); // the list was built or moved anew
  }
  /** The file that is picked, with its proof. */
  function detail() {
    const d = cur, me = ++detail.n; hold(!running && d.st === "done" ? d : null); two.classList.remove("old"); const kids = [], fig = [];
    if (docs.length > 1) kids.push(el("p.whx-file", { dir: "auto" }, d.name));
    if (running || d.st === "wait") kids.push(el("p", {}, running ? "The answer comes when everything is read." : "This file was not read."));
    else if (d.st === "locked") kids.push(big("ask", "This file is locked"), el("p", {}, "It was not read. It needs its password first."), el("p.acts", {}, button("Enter the password", () => unlock(d), "")));
    else if (d.st === "failed") kids.push(big("ask", "This file could not be read"), el("p", {}, d.say));
    else if (!d.res) kids.push(el("p", {}, NOTHING()), pictures(d));
    else {
      const l = d.res.map((r) => state(d, r)), all = l.every((s) => s.k === "yes"), s = sum(d); kids.push(big(s.k, s.say));
      d.res.forEach((r, i) => { const x = part(d, qs[i], r, l[i], fig); kids.push(l.length > 1 ? el("section.whx-part", {}, el("h3", {}, bdi(qs[i].text)), el("p.whx-row", {}, sign(l[i].k), el("b", {}, l[i].say)), x) : el("div", {}, x)); });
      kids.push(pictures(d)); const one = docs.length < 2;
      if (all && sendable(d)) kids.push(!one && el("p.acts", {}, button("Send this file", () => send(d), "")), el("p.small", {}, one ? "“Send this file” opens the share window of this device with exactly this file." : "Opens the share window of this device with exactly this file.", d.wasLocked && " It still needs its password."));
      kids.push(el("p.note", {}, "This looks for the words you typed. It cannot know who should get the file. Check the address you send it to.")); kids.push(strip(d, me));
    }
    aim(); put(body, kids); for (const f of fig) f();
  }
  detail.n = 0;
  const asFile = (d) => (d.file.type ? d.file : new File([d.file], d.name, { type: "application/pdf" })), sendable = (d) => !!navigator.canShare?.({ files: [asFile(d)] }), send = (d) => navigator.share({ files: [asFile(d)] }).catch((e) => { if (e?.name !== "AbortError") toast("The share window did not open. Attach the file yourself."); });
  /** The button in the bar: the next step. With the answer there it steps back, or sends the file that was looked for and found. */
  function aim() {
    const d = docs[0], there = !running && !two.classList.contains("old") && d?.res, yes = there && docs.length === 1 && d.res.every((r) => r.hits.length) && sendable(d);
    go.sends = yes ? d : null; go.textContent = yes ? "Send this file" : docs.length > 1 ? "Check these files" : "Check this file"; go.classList.toggle("ghost", !!there && !yes);
  }
  const big = (k, say) => el("div.whx-big", {}, sign(k), el("p", {}, say));
  /** Pages without text that can be read, and the button that reads them. */
  function pictures(d) {
    const l = d.pages.flatMap((p, i) => (p.no === "pic" || p.no === "odd" ? [i] : [])), odd = l.some((i) => d.pages[i].no === "odd"), none = d.pages.flatMap((p, i) => (p.no === "none" || p.no === "bad" ? [i] : [])), pg = (x) => onPages(x).replace(/^p/, "P"), id = "whx-l" + uid(), one = l.length === 1, all = l.length === d.pages.length; langs.id = id;
    if (!l.length && !none.length) {
      if (d.read || !d.res?.some((x) => state(d, x).rank < 3)) return ""; const n = d.pages.length;
      return el("details.plus", {}, el("summary", {}, "I can see it on the page"), el("p", {}, `Then read the ${n === 1 ? "page from its picture" : "pages from their pictures"}.`), el("div.whx-ocr", {}, el("label", { for: id }, "Language on the pages"), langs), el("p.acts", {}, button(`Read ${many(n, "page")}`, () => { d.anew = true; d.todo = d.pages.map((_, i) => i); change(); pump(); go.focus(); }, "")), el("p.small", {}, "This happens on your device and takes some seconds a page."));
    }
    return (l.length > 0 || none.length > 0) && el("div.whx-pics", {}, l.length > 0 && el("p", {}, odd ? `The letters stored in this file are not the ones you see. ${all ? `Read the ${one ? "page from its picture" : "pages from their pictures"} first.` : `Read ${onPages(l)} from ${one ? "its picture" : "their pictures"} too.`}` : all ? (one ? "This page is a picture. Read it first." : "These pages are pictures. Read them first.") : `${pg(l)} ${one ? "is a picture. Read it" : "are pictures. Read them"} too.`), none.length > 0 && el("p", {}, `${pg(none)} could not be read. Look at ${none.length === 1 ? "it" : "them"} yourself.`),
      l.length > 0 && [el("div.whx-ocr", {}, el("label", { for: id }, "Language on the pages"), langs), el("p.acts", {}, button(`Read ${many(l.length, "page")}`, () => { d.todo = l; change(); pump(); go.focus(); }, "")), el("p.small", {}, "This happens on your device and takes some seconds a page."), odd && el("p.small.whx-fix", {}, "To repair the letters for good, use ", toCheck(d.name, () => bytesOf(d), "Fix garbled copied text"))]);
  }
  const WHY = { letter: "", first: "Only the first letter of a name is the same.", part: "One small word is missing.", apart: "Other words stand between them.", two: "These may be two people.", digit: "", sum: "This is an amount.", long: "It is part of a longer number.", tail: "" };
  /** The words and the cut-out for one name or number. */
  function part(d, q, r, s, fig) {
    const k = [];
    if (r.hits.length) {
      const says = [...new Set(r.hits.map((h) => h.says))], flat = (x) => clean(plain(x).t).toLowerCase(), other = says.find((x) => flat(x) !== flat(q.text)), n = r.hits.length;
      if (other && says.every((x) => flat(x) !== flat(q.text))) k.push(el("p", {}, "Written “", bdi(other), "” in the file."));
      if (n > 50 && (q.words?.length || 1) < 2) k.push(el("p", {}, `Found ${num(n)} times. Type the full name or a number for a better check.`)); if (r.hits[0].solid) k.push(el("p.small", {}, "This writing has no spaces between words. Look if more letters belong to the name.")); k.push(cut(d, r.hits, fig));
    } else if (r.close.length) {
      const seen = new Set(), l = [...r.close].sort((a, b) => a.bad - b.bad).filter((h) => !seen.has(fold(h.says)) && seen.add(fold(h.says))).slice(0, 3);
      for (const h of l) { const [w, f] = h.odd || [q.text, null], [x, y] = h.why === "tail" || h.why === "two" || h.why === "apart" || h.why === "part" ? [[q.text], [h.says]] : f ? (([a, b]) => [inside(q.text, w, a), inside(h.says, f, b)])(differ(w, f)) : differ(q.text, h.says); const line = (a, ...l) => el("p", {}, el("span", {}, a), l.map((b) => el("bdi", { dir: "auto" }, b))); k.push(el("div.whx-two", {}, line("You typed", x), line(`Page ${num(h.n + 1)} says`, ...(h.rows ? h.rows.map((l) => l.map((x) => (Array.isArray(x) ? el("b.whx-odd", {}, x[1]) : x))) : [y]))), (WHY[h.why] || h.why === "tail") && el("p.small", {}, h.why === "tail" ? `The last ${num(h.e)} digits are the same.` : h.rows?.length > 1 ? "The names are on different lines and may be two people." : WHY[h.why]), cut(d, r.close.filter((o) => fold(o.says) === fold(h.says)), fig)); }
    } else {
      if (r.under?.length) k.push(el("p", {}, r.under[0].out === "box" ? `It is covered on ${onPages([...new Set(r.under.map((h) => h.n))])}, but it is still in the file and can be copied. ` : `It is in the file on ${onPages([...new Set(r.under.map((h) => h.n))])}, but it does not show on the page. `, tool("redaction-checker", "Redaction checker")));
      else if (s.k === "ask") k.push(el("p", {}, s.say === "Not read yet" ? "" : s.say === "Not found so far" ? "The letters in this file were not compared with what you see, so it may stand there." : "Some pages were not read, so it may stand there."), s.say === "Not found so far" && el("p.acts", {}, button("Check the letters", () => { d.sure = ""; change(); go.focus(); })));
      else { if (r.name || r.info?.length) k.push(el("p", {}, `${d.pages.length === 1 ? "The page does" : "The pages do"} not mention it.${r.name && r.info?.length ? " It is also in the hidden details." : ""}`)); k.push(el("p", {}, "Look again before you send it.")); if (d.pages.some((p) => p.pic || p.ocr)) k.push(el("p.small", {}, d.pages.length === 1 ? "This page was read from a picture. That can go wrong, so look at it yourself." : "Some pages were read from a picture. That can go wrong, so look at them yourself.")); else k.push(el("p.small", {}, "Words in a photo or logo are not read, and in some files the letters inside are not the ones you see.")); }
      if (/[\u0590-\u08FF\u0900-\u0DFF]/.test(q.text) && s.rank < 1) k.push(el("p.small", {}, "Some PDFs store joined letters wrongly, so a word you can see may not be found. Try a shorter part of it."));
    }
    return k;
  }
  /** A cut-out of the page with the words marked, and a button to the next place. */
  function cut(d, hits, fig) {
    let i = 0; const c = el("canvas", { role: "img" }), cap = el("figcaption"), pic = el("p.small", { hidden: true }, "Read from a picture. Look at the cut-out yourself."), next = hits.length > 1 && button("Next place", () => { i = (i + 1) % hits.length; show(); }), me = detail.n;
    const show = async () => {
      const h = hits[i], p = h.from || d.pages[h.n], said = `Page ${num(h.n + 1)}${hits.length > 1 ? `, place ${num(i + 1)} of ${num(hits.length)}` : ""}`; cap.textContent = said; pic.hidden = !p.pic; const mine = (show.n = (show.n || 0) + 1);
      try { const j = await live.j, pg = await j.getPage(h.n + 1); if (me !== detail.n || mine !== show.n) return; await closeCut(c, pg, p, h); c.setAttribute("aria-label", `Cut-out of page ${num(h.n + 1)} with “${h.says}” marked`); } catch (e) { if (me === detail.n) { console.warn(e); cap.textContent = said + ". The cut-out could not be drawn."; } }
    };
    fig.push(show); return el("figure.whx-cut", {}, el("div", {}, c), el("div.whx-cap", {}, cap, next), pic);
  }
  function strip(d, me) {
    const n = d.pages.length; if (n < 2) return ""; const on = new Set(d.res.flatMap((r) => r.hits.map((h) => h.n))), under = new Set(d.res.flatMap((r) => (r.under || []).map((h) => h.n))), close = new Set(d.res.flatMap((r) => (r.hits.length ? [] : r.close.map((h) => h.n)))), no = [], yes = [], un = []; d.pages.forEach((p, i) => (on.has(i) ? yes : p.no ? un : no).push(i));
    const what = qs.length > 1 ? "What you typed" : { name: "The name", number: "The number", email: "The address" }[qs[0].kind], some = yes.length > 1;
    const say = !yes.length ? "" : (!some ? `On page ${num(yes[0] + 1)} of ${num(n)}.${no.length && !close.size ? ` ${qs.length > 1 ? "Nothing you typed" : "It"} is ${qs.length > 1 ? "" : "not "}on the other page${no.length === 1 ? "" : "s"}${un.length ? ` that ${no.length === 1 ? "was" : "were"} read` : ""}.` : ""}` : `${what} is on ${onPages(yes)}.${no.length ? ` It is not on ${onPages(no)}.` : ""}`) + (un.length ? ` ${onPages(un).replace(/^p/, "P")} ${un.length === 1 ? "was" : "were"} not read.` : "");
    const grid = el("ul.whx-pages"), moreB = button("Show more pages", () => { const from = shown; shown += 48; fill(from); }); let blob;
    const word = (i) => (on.has(i) ? ["yes", "Found"] : d.pages[i].no ? ["ask", "Cannot read"] : under.has(i) ? ["no", "Hidden text"] : close.has(i) ? ["near", "Close"] : [some ? "no" : "", "Not here"]);
    async function fill(from) {
      const cells = []; for (let i = from; i < Math.min(n, shown); i++) { const [k, w] = word(i), pic = el("span.whx-pg"), b = el("button", { type: "button", "aria-label": `Page ${num(i + 1)}: ${w}. See it large`, onclick: async () => { blob ||= d.bytes ? new Blob([d.bytes], { type: "application/pdf" }) : d.file; see({ name: d.name, blob }, i + 1); } }, pic, el("b", {}, `Page ${num(i + 1)}`), el("span.whx-w", {}, k && sign(k), w)); grid.append(el("li", {}, b)); cells.push([i, pic]); }
      moreB.hidden = shown >= n; if (from) grid.children[from]?.firstChild.focus();
      for (const [i, pic] of cells) try { const j = await live.j; if (me !== detail.n) return; const pg = await j.getPage(i + 1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { scale: (Math.min(150 / v.width, 190 / v.height)) * Math.min(2, devicePixelRatio || 1) }); if (me !== detail.n) return; pic.append(c); pg.cleanup(); } catch (e) { if (me !== detail.n) return; console.warn(e); }
    }
    fill(0); return el("div.whx-all", {}, el("h3", {}, "Pages"), say && el("p", {}, say), grid, moreB);
  }

  /* ---------- The bar ---------- */
  const go = button("Check this file", () => (go.sends ? send(go.sends) : check()), "");
  function check() {
    clearTimeout(wait); if (!docs.length) { dz.err.hidden = false; dz.err.textContent = "Choose a PDF first."; dz.box.querySelector(".btn").focus(); return; }
    const f = rows.find((r) => !wanted(r.i.value)); if (!typed().some(wanted)) { change(); f.i.focus(); toast(NOTHING()); return; }
    if (stopped && docs.some((d) => d.st === "wait")) { stopped = false; pump(); return; } if (running) return; change().then(jump);
  }
  /** With the keyboard of a phone open, the bar moves up so that the answer stays in sight above it. */
  const vv = window.visualViewport; let up = 0;
  function lift() {
    const typing = rows.some((r) => r.i === document.activeElement), gone = vv && Math.abs(vv.scale - 1) < 0.05 && typing && !wide() ? innerHeight - vv.height : 0; bar.classList.toggle("whx-up", gone > 120); const low = bar.getBoundingClientRect().bottom + up; up = gone > 120 ? Math.max(0, low - vv.offsetTop - vv.height) : 0; bar.style.transform = up ? `translateY(${-up}px)` : "";
    if (up) { const a = document.activeElement.getBoundingClientRect().bottom, b = bar.getBoundingClientRect().top; if (a > b - 8) scrollBy(0, a - b + 12); }
  }
  vv?.addEventListener("resize", lift); vv?.addEventListener("scroll", lift);
  const bar = el("section.step.run", {}, now, el("p.acts", {}, go), m.box, voice);
  ans.append(title, body);
  const two = el("div.whx-main", {}, el("div", {}, el("section.step", {}, el("h2", {}, "1. The file you want to send"), dz.box, said, one),
    el("section.step", {}, el("h2", {}, "2. Who is it for?"), fields, el("p.small", { id: "whx-hint" }, "Such as a full name, a customer number or an email address. It is used here only and is not kept."), el("p.acts", {}, more, clearB), el("p.small.te-first", {}, "To see what else a file gives away, use ", tool("pdf-privacy-scanner", "Find hidden data"), ".")), listBox), ans);
  root.append(el("div.plate.work.whx", {}, two, bar));
  let rz; addEventListener("resize", () => { clearTimeout(rz); rz = setTimeout(() => { const w = ans.clientWidth; if (w !== rz.w && docs.length && !running && !two.classList.contains("old")) detail(); }, 250); }); addEventListener("pagehide", () => { for (const r of rows) r.i.value = ""; });
  draw(); return { take: (fs) => dz.take(fs) };
};

/* ---------- The cut-out ---------- */
/** A stretch of text -> [left, top, right, bottom] on the page. */
function boxOf(r) { const t = (r.ang * Math.PI) / 180, c = Math.cos(t), s = Math.sin(t), xs = [], ys = []; for (const a of [0, r.w]) for (const b of [-r.size * 0.86, r.size * 0.24]) { xs.push(r.x + a * c - b * s); ys.push(r.y + a * s + b * c); } return [Math.min(...xs), Math.min(...ys), Math.max(...xs), Math.max(...ys)]; }
/** Draws the lines around hit h of page p large enough to read, with a ring round its words. */
async function closeCut(c, pg, p, h) {
  const turn = p.its && { rotation: p.turn }, its = p.its || (await pageItems(pg)), bs = spots(its, join(its, !!p.its).at, h.a, h.b).map(boxOf); if (!bs.length) throw new Error("no place");
  const v = pg.getViewport({ scale: 1, ...turn }), z = +getComputedStyle(document.documentElement).getPropertyValue("--z") || 1, W = c.parentNode.clientWidth || 300, dpr = Math.min(2, devicePixelRatio || 1);
  const lh = Math.min(...bs.map((b) => Math.min(b[2] - b[0], b[3] - b[1]))) || 10, all = (l) => [0, 1, 2, 3].map((i) => Math[i < 2 ? "min" : "max"](...l.map((b) => b[i]))), want = Math.max(W / v.width, (19 * z) / lh), fit = (l) => { const [a, b, e, f] = all(l); return Math.min(want, (W * 0.9) / Math.max(1, e - a), 260 / Math.max(1, f - b)); };
  // A name broken over two lines, too wide to be read in one picture: one strip for each line.
  const parts = bs.length > 1 && fit(bs) < want * 0.75 ? bs.slice(0, 4).map((b) => [b]) : [bs], k = Math.min(...parts.map(fit)), strips = parts.map((l) => { const [a, b, e, f] = all(l); return { l, a, b, e, f, H: Math.min(300, Math.max(parts.length > 1 ? 80 : 110, (f - b) * k + (parts.length > 1 ? 44 : 80) * z)) }; }), H = strips.reduce((n, x) => n + x.H, 0) + (parts.length - 1) * 4;
  const mid = (a, b, all, room) => (all * k <= room ? (all - room / k) / 2 : Math.min(all - room / k, Math.max(0, (a + b) / 2 - room / k / 2)));
  const page = await render(pg, { scale: k * dpr, ...turn }), r = page.scale, s = k * dpr; c.width = W * dpr; c.height = H * dpr; c.style.height = H + "px"; const g = c.getContext("2d"); g.fillStyle = "#0D1B5E"; g.fillRect(0, 0, c.width, c.height); g.imageSmoothingQuality = "high"; let top = 0;
  for (const p of strips) {
    const X = mid(p.a, p.e, v.width, W), Y = mid(p.b, p.f, v.height, p.H); g.save(); g.beginPath(); g.rect(0, top * dpr, W * dpr, p.H * dpr); g.clip(); g.translate(0, top * dpr); g.fillStyle = "#fff"; g.fillRect(0, 0, W * dpr, p.H * dpr);
    g.drawImage(page, 0, 0, page.width, page.height, -X * s, -Y * s, (page.width / r) * s, (page.height / r) * s); for (const [a, b, e, f] of p.l) ring(g, (a - X) * s - 4 * dpr, (b - Y) * s - 3 * dpr, (e - a) * s + 8 * dpr, (f - b) * s + 6 * dpr, dpr); g.restore(); top += p.H + 4;
  }
  page.width = page.height = 1;
}
export default { "right-person": { mount } };
