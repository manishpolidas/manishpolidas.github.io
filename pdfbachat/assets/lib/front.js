// Assignment front page: details typed once, a page drawn for each assignment, and put in front of a PDF or Word file.
// The page is drawn by the same code as Certificates (cert.js). An empty detail shows as a dashed gap on the screen and is left out of the print, label and all.
// The assignment is opened and gets one page more, so its own text, links and bookmarks stay as they are.
import { dayWay } from "./langs.js";
import { L, el, out, paperHere, paperSize, loadImage, openJs, openLib, render, savePdf, gc, rawSize, stem, size, plural, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, dialog } from "./ui.js";
import { button, choice, showPage } from "./kit.js";
import { pruneFields } from "./ops-pages.js";
import { valueOf } from "./details.js";
import { offer, ownLine, school } from "./details-offer.js";
import { A4, FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, picOf, shot, paint, makePdf, safe } from "./cert.js";

const KEY = "pb-front", BLANK = paperSize(paperHere()), BLACK = "#000000", { min, max, round, abs } = Math;
/** Nothing there, or only dashes and dots. */
const has = (s) => /[^\s\-–—_.:]/.test(s || ""), key = (s) => clean(s).toLowerCase(), list = (v) => (v.length < 2 ? v.join("") : v.slice(0, -1).join(", ") + " and " + v.at(-1));
const today = () => new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" });
const NAMES = { college: "College", course: "Course", subject: "Subject", title: "Title", name: "Name", roll: "Roll number", teacher: "Teacher", date: "Date" };
const ROLLS = { roll: ["Roll number", "अनुक्रमांक"], enrol: ["Enrolment number", "नामांकन संख्या"], reg: ["Registration number", "पंजीकरण संख्या"], adm: ["Admission number", "प्रवेश संख्या"] };
const KINDS = { assignment: "सत्रीय कार्य", "practical file": "प्रायोगिक फ़ाइल", "project report": "परियोजना रिपोर्ट", project: "परियोजना", homework: "गृहकार्य" };

/* ---------- The page as plain drawing items, in points, y down ---------- */
const line = (x, y, x2, y2, w) => ({ d: [["M", x, y], ["L", x2, y2]], s: BLACK, w }), frame = (x, y, w, h, t) => ({ d: [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]], s: BLACK, w: t });
/** Breaks a text into lines of about the same length. A word too long for a line is cut. */
function wrap(f, t, w) {
  const fit = (w) => { const r = []; let l = ""; for (let x of t.split(" ")) { while (wide(f, x) > w && x.length > 1) { const c = cut(x); let n = c.length - 1; while (n > 1 && wide(f, c.slice(0, n).join("")) > w) n--; if (n < 1) break; if (l) r.push(l); l = ""; r.push(c.slice(0, n).join("")); x = c.slice(n).join(""); } const j = l ? l + " " + x : x; if (l && wide(f, j) > w) { r.push(l); l = x; } else l = j; } if (l) r.push(l); return r; };
  const r = fit(w); if (r.length < 2) return r; let a = w * 0.5, b = w; for (let i = 0; i < 7; i++) { const m = (a + b) / 2; if (fit(m).length > r.length) a = m; else b = m; } return fit(b);
}
/** A line cut where the letters change, so the words the PDF fonts have stay real text beside Hindi. */
function runs(f, t) {
  if (RTL.test(t)) return [[t, wide(f, t)]]; const r = []; for (const w of t.split(/(?<= )/)) { const p = plain(f, w), l = r.at(-1); if (l && l.p === p) l[0] += w; else r.push(Object.assign([w], { p })); } for (const x of r) x[1] = wide(f, x[0]); return r;
}
/** Everything a design needs at one size. Blocks are {h, put(x, y)}, or null when there is nothing to print. */
function kit(d, k, W, sample) {
  const items = [], zones = [], sans = d.face === "sans", R = sans ? FONT.helv : FONT.times, B = sans ? FONT.helvB : FONT.timesB, v = (n) => (has(d.t[n]) ? clean(d.t[n]) : "");
  const text = (t, s, w, { f = R, al = "c", zone } = {}) => {
    const z = s * k; if (!t) { if (!sample || !zone) return null; const gw = min(w, max(150 * k, z * 9)), h = max(z * 1.5, 30 * k); return { h, put: (x, y) => zones.push({ k: zone, gap: true, x: al === "c" ? x + (w - gw) / 2 : x, y, w: gw, h }) }; }
    const ls = wrap(f, t, w / z), tall = TALL.test(t), asc = tall ? 1.02 : 0.76, desc = tall ? 0.45 : 0.25, lh = tall ? 1.5 : 1.22, h = z * (asc + desc + lh * (ls.length - 1));
    return { h, put(x, y) { let most = 0; ls.forEach((l, i) => { const w0 = wide(f, l) * z; most = max(most, w0); let at = al === "c" ? x + (w - w0) / 2 : RTL.test(l) ? x + w - w0 : x; for (const [s0, sw] of runs(f, l)) { items.push({ t: s0, x: at, y: y + z * (asc + lh * i), z, c: BLACK, f, ls: 0 }); at += sw * z; } }); if (zone) zones.push({ k: zone, x: al === "c" ? x + (w - most) / 2 : x, y, w: most, h }); } };
  };
  const logo = (al) => { const p = d.logo; if (!p) return null; const q = min((230 * k) / p.w, (88 * k) / p.h), w = p.w * q, h = p.h * q; return { h, put(x, y, cw) { items.push({ pic: p, x: al === "c" ? x + (cw - w) / 2 : x, y, w, h }); } }; };
  /** Blocks under each other. list: [gap before, block] */
  const stack = (l, w) => { const v = l.filter((x) => x[1]); if (!v.length) return null; return { h: v.reduce((a, [g, b], i) => a + b.h + (i ? g * k : 0), 0), put(x, y) { v.forEach(([g, b], i) => { if (i) y += g * k; b.put(x, y, w); y += b.h; }); } }; };
  const roll = ROLLS[d.rollIs] || ROLLS.roll, subject = v("subject") && has(d.t.code) ? `${v("subject")} (${clean(d.t.code)})` : v("subject") || (has(d.t.code) ? clean(d.t.code) : "");
  /** A label and its value on one line of text, or nothing at all. */
  const said = (label, n, t, s, w, o) => text(t ? `${label}: ${t}` : "", s, w, { ...o, zone: n });
  /** Rows of label and value. ruled: "" | lines | cells */
  const table = (rows, w, { ruled = "lines", s = 14, hindi } = {}) => {
    const lw = w * (hindi ? 0.36 : 0.34), px = ruled === "cells" ? 11 * k : 0, py = (ruled === "cells" ? 8 : 7) * k;
    const v = rows.map(([n, l, h, t]) => { const b = text(t, s, w - lw - px * 2 - 8 * k, { al: "l", zone: n, f: B }); return b && { b, l: hindi ? stack([[0, text(h, s, lw - px, { al: "l" })], [0, text(l, s * 0.78, lw - px, { al: "l" })]]) : text(l, s, lw - px * 2, { al: "l" }) }; }).filter(Boolean); if (!v.length) return null; const hs = v.map((r) => max(r.b.h, r.l.h) + py * 2);
    return { h: hs.reduce((a, b) => a + b, 0), put(x, y) { const y0 = y, t = 0.8 * k; v.forEach((r, i) => { if (ruled === "cells" ? i : true) items.push(line(x, y, x + w, y, t)); const mid = (b) => y + (hs[i] - b.h) / 2; r.l.put(x + px, mid(r.l)); r.b.put(x + lw + px, mid(r.b)); y += hs[i]; }); if (ruled === "cells") items.push(frame(x, y0, w, y - y0, 1.1 * k), line(x + lw, y0, x + lw, y, t)); else items.push(line(x, y, x + w, y, t)); } };
  };
  return { items, zones, B, R, v, text, logo, stack, said, table, roll, subject, kind: clean(d.kind) };
}
const people = (K) => [["name", "Submitted by", "नाम", K.v("name")], ["roll", K.roll[0], K.roll[1], K.v("roll")]];
/** Each gives {m: margin, top, mid, low, deco(places)}. */
const DESIGNS = {
  centred: ["Centred", (K, k, W) => {
    const m = 64 * k, w = W - m * 2, two = K.v("teacher") && K.v("name"), cw = (w - 24 * k) / 2, col = (l, x, cw) => { const b = K.stack(l, cw); return b && { ...b, x }; };
    const to = [[0, K.v("teacher") && K.text("Submitted to", 13, two ? cw : w)], [7, K.text(K.v("teacher"), 16, two ? cw : w, { f: K.B, zone: "teacher" })]], by = [[0, K.v("name") && K.text("Submitted by", 13, two ? cw : w)], [7, K.text(K.v("name"), 16, two ? cw : w, { f: K.B, zone: "name" })], [7, K.said(K.roll[0], "roll", K.v("roll"), 14, two ? cw : w)]];
    const a = two && col(by, 0, cw), b = two && col(to, cw + 24 * k, cw), pair = two ? { h: max(a.h, b.h), put(x, y) { a.put(x, y); b.put(x + b.x, y); } } : K.stack([...by, ...to.map(([g, x], i) => [i ? g : 20, x])], w);
    return { m, top: K.stack([[0, K.logo("c")], [14, K.text(K.v("college"), 25, w, { f: K.B, zone: "college" })], [9, K.text(K.v("course"), 15, w, { zone: "course" })]], w), mid: K.stack([[0, K.text(K.kind, 18, w)], [18, K.text(K.v("title"), 31, w, { f: K.B, zone: "title" })], [20, K.said("Subject", "subject", K.subject, 16, w)]], w), low: K.stack([[0, pair], [30, K.said("Date", "date", K.v("date"), 14, w)]], w),
      deco: ({ top }) => top && [line(W / 2 - 60 * k, top + 20 * k, W / 2 + 60 * k, top + 20 * k, 1.2 * k)] };
  }],
  left: ["Left", (K, k, W) => {
    const m = 70 * k, w = W - m * 2, l = { al: "l" };
    return { m, top: K.stack([[0, K.logo("l")], [14, K.text(K.v("college"), 20, w, { ...l, f: K.B, zone: "college" })], [7, K.text(K.v("course"), 14, w, { ...l, zone: "course" })]], w), mid: K.stack([[0, K.text(K.kind, 17, w, l)], [14, K.text(K.v("title"), 36, w, { ...l, f: K.B, zone: "title" })], [18, K.text(K.subject, 18, w, { ...l, zone: "subject" })]], w), low: K.table([...people(K), ["teacher", "Submitted to", "", K.v("teacher")], ["date", "Date", "", K.v("date")]], w),
      deco: ({ top }) => top && [line(m, top + 18 * k, m + w, top + 18 * k, 3 * k)] };
  }],
  boxed: ["Boxed", (K, k, W, H) => {
    const m = 62 * k, w = W - m * 2, p = 24 * k, iw = w - p * 2, inner = K.stack([[0, K.text(K.kind, 17, iw)], [14, K.text(K.v("title"), 28, iw, { f: K.B, zone: "title" })]], iw);
    return { m, top: K.stack([[0, K.logo("c")], [14, K.text(K.v("college"), 24, w, { f: K.B, zone: "college" })], [9, K.text(K.v("course"), 15, w, { zone: "course" })]], w), mid: inner && { h: inner.h + p * 2, put(x, y) { K.items.push(frame(x, y, w, inner.h + p * 2, 1.6 * k)); inner.put(x + p, y + p); } }, low: K.table([["subject", "Subject", "", K.subject], ...people(K), ["teacher", "Submitted to", "", K.v("teacher")], ["date", "Date", "", K.v("date")]], w, { ruled: "cells" }),
      deco: () => [frame(28 * k, 28 * k, W - 56 * k, H - 56 * k, 1.8 * k), frame(33 * k, 33 * k, W - 66 * k, H - 66 * k, 0.6 * k)] };
  }],
  both: ["Hindi and English", (K, k, W) => {
    const m = 64 * k, w = W - m * 2, h = KINDS[K.kind.toLowerCase()];
    return { m, top: K.stack([[0, K.logo("c")], [14, K.text(K.v("college"), 24, w, { f: K.B, zone: "college" })]], w), mid: K.stack([[0, h && K.text(h, 21, w, { f: K.B })], [2, K.text(K.kind, h ? 15 : 18, w)], [18, K.text(K.v("title"), 29, w, { f: K.B, zone: "title" })]], w), low: K.table([["course", "Course", "पाठ्यक्रम", K.v("course")], ["subject", "Subject", "विषय", K.subject], ["name", "Name", "नाम", K.v("name")], ["roll", K.roll[0], K.roll[1], K.v("roll")], ["teacher", "Teacher", "शिक्षक", K.v("teacher")], ["date", "Date", "दिनांक", K.v("date")]], w, { hindi: true }),
      deco: ({ top }) => top && [line(m, top + 16 * k, m + w, top + 16 * k, 1.2 * k)] };
  }],
};
/** The whole page on W by H points. Everything gets smaller together until it fits. sample: empty details come back as gaps. */
export function layout(d, W, H, sample) {
  const tallest = min(H, W * 1.6), k0 = min(W, tallest) / A4[0]; for (let k = k0; ; k *= 0.95) {
    const K = kit(d, k, W, sample), { m, top, mid, low, deco } = (DESIGNS[d.design] || DESIGNS.centred)[1](K, k, W, tallest), flat = W > H, v = flat ? m * 0.6 : m, g = (flat ? 24 : 38) * k, h = (b) => (b ? b.h : 0), room = tallest - v * 2 - h(top) - h(mid) - h(low) - g * 2; if (room < 0 && k > k0 * 0.12) continue;
    const y1 = v + h(top), y2 = tallest - v - h(low); top?.put(m, v); mid?.put(m, y1 + (y2 - y1 - h(mid)) * (top ? 0.46 : 0.4)); low?.put(m, y2); K.items.unshift(...(deco({ top: top && y1 }) || [])); return { items: K.items, zones: K.zones };
  }
}

/* ---------- Putting it on a PDF ---------- */
/** front goes before page 1, or takes the place of page 1 under the same number, so links that lead there still work. */
export async function join(bytes, front, swap) {
  const P = (gc.P = await L.lib()), N = P.PDFName.of, doc = await openLib(bytes), C = doc.context, old = doc.getPages(), first = old[0], { w, h } = rawSize(first), unit = first.node.get(N("UserUnit")), [c] = await doc.copyPages(await openLib(front), [0]), isDict = (x) => x instanceof P.PDFDict; let page = c;
  if (swap) { page = first; for (const k of [...first.node.keys()]) if (k !== N("Type") && k !== N("Parent")) first.node.delete(k); for (const k of ["Contents", "Resources"]) first.node.set(N(k), c.node.get(N(k))); }
  else {
    // Links that name a page by its count, not by the page itself, would now lead one page too early.
    const seen = new Set(), walk = (v) => {
      if (!v || seen.has(v)) return; if (v instanceof P.PDFArray) { seen.add(v); const a = v.asArray(), n = a[0], s = a[1]; if (n instanceof P.PDFNumber && s instanceof P.PDFName && /^\/(XYZ|Fit(B|H|V|R|BH|BV)?)$/.test(s.asString())) { const p = old[n.asNumber()]; if (p) v.set(0, p.ref); } else a.forEach(walk); }
      else { const x = isDict(v) ? v : v.dict; if (!isDict(x) || seen.has(x)) return; seen.add(x); if (/^\/GoTo[RE]$/.test(String(x.get(N("S"))))) return; x.values().forEach(walk); }
    }; for (const [, v] of C.enumerateIndirectObjects()) walk(v); doc.insertPage(0, c);
    const pl = C.lookup(doc.catalog.get(N("PageLabels"))); if (isDict(pl)) { const nums = [], read = (t, deep = 0) => { t = C.lookup(t); if (!isDict(t) || deep > 20) return; const n = C.lookup(t.get(N("Nums"))), kids = C.lookup(t.get(N("Kids"))); if (n instanceof P.PDFArray) for (let i = 0; i + 1 < n.size(); i += 2) nums.push([C.lookup(n.get(i)).asNumber(), n.get(i + 1)]); if (kids instanceof P.PDFArray) kids.asArray().forEach((x) => read(x, deep + 1)); }; read(pl); if (nums.length) doc.catalog.set(N("PageLabels"), C.obj({ Nums: C.obj([0, C.obj({ P: P.PDFHexString.fromText("Front") }), ...nums.flatMap(([n, x]) => [n + 1, x])]) })); }
  }
  // Said on the page itself, so nothing comes down from the page tree.
  for (const k of ["MediaBox", "CropBox"]) page.node.set(N(k), C.obj([0, 0, w, h])); page.node.set(N("Rotate"), C.obj(0)); if (unit) page.node.set(N("UserUnit"), unit); page.node.set(N("PBFront"), C.obj(true));
  if (swap) pruneFields(doc); const oa = C.lookup(doc.catalog.get(N("OpenAction"))); if (oa && (!isDict(oa) || oa.get(N("S")) === N("GoTo"))) doc.catalog.delete(N("OpenAction")); return savePdf(doc);
}
const SIGNS = [/submitted\s+(by|to)|प्रस्तुत/i, /\b(roll|enrol+ment|registration|reg\.?|admission)\s*(no\b|number|#)|अनुक्रमांक|नामांकन/i, /\bassignment\b|practical file|project report|lab (file|record)|सत्रीय|परियोजना/i, /\b(college|university|institute|school|(maha)?vidyalaya)\b|महाविद्यालय|विश्वविद्यालय/i, /\b(subject|course|paper)( code| name)?\s*[:\-–]|विषय/i, /\b(name|session|semester|class|section|date)\s*[:\-–]/i];
/** True only when page 1 can hardly be anything else: few words, spread over the page, several of the usual labels, and no questions or paragraphs. */
export function looksFront(lines, span) {
  const t = lines.join("\n"), words = t.split(/\s+/).filter(Boolean).length, n = SIGNS.filter((r) => r.test(t)).length; if (words < 4 || words > 90 || span < 0.4 || n < 3 || !(SIGNS[0].test(t) || n > 3)) return false;
  return !/\?|\b(attempt|answer|instructions?|time allowed|maximum marks|max\.? marks|abstract|contents)\b/i.test(t) && lines.filter((l) => /^\s*(q(uestion|\.)?\s*)?\d{1,2}\s*[.):]\s*\p{L}/iu.test(l)).length < 2 && !lines.some((l) => /^\s*(explain|define|describe|write|discuss|solve|find|list|state)\b/i.test(l) || l.split(/\s+/).length > 18);
}
/** Opens the assignment once: its first page as a picture, its size, and whether it already has a front page. */
async function inspect(bytes) {
  const js = await openJs(bytes); try {
    const pg = await js.getPage(1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { width: 520, max: 3e6 }), tc = await pg.getTextContent(), lines = [""]; let a = 1e9, b = -1e9;
    for (const i of tc.items) { if (i.str?.trim()) { const y = v.convertToViewportPoint(i.transform[4], i.transform[5])[1]; a = min(a, y); b = max(b, y); } lines[lines.length - 1] += i.str || ""; if (i.hasEOL) lines.push(""); }
    const P = await L.lib(), doc = await openLib(bytes), p = doc.getPage(0), { w, h } = rawSize(p), mine = !!p.node.get(P.PDFName.of("PBFront")), unit = p.node.get(P.PDFName.of("UserUnit"))?.asNumber?.() || 1; let signed = false; for (const [, x] of doc.context.enumerateIndirectObjects()) if (x instanceof P.PDFDict && x.has(P.PDFName.of("ByteRange"))) { signed = true; break; }
    return { c, W: w, H: h, unit, pages: js.numPages, signed, sure: js.numPages > 1 && (mine || looksFront(lines.filter((l) => l.trim()), (b - a) / v.height)) };
  } finally { js.loadingTask.destroy(); }
}
const SIZES = [["A4", 595.28, 841.89], ["A3", 841.89, 1190.55], ["A5", 419.53, 595.28], ["Letter", 612, 792], ["Legal", 612, 1008]];
const paperOf = (W, H) => { const s = SIZES.find(([, a, b]) => (abs(W - a) < 4 && abs(H - b) < 4) || (abs(H - a) < 4 && abs(W - b) < 4)), mm = (v) => round((v / 72) * 25.4); return { std: !!s, t: s ? s[0] + (W > H ? " sideways" : "") : `${mm(W)} × ${mm(H)} mm` }; };

/* ---------- What is kept ---------- */
const fresh = () => ({ design: "centred", face: "serif", kind: "Assignment", rollIs: "roll", logo: null, subjects: [], at: -1, t: { college: "", course: "", subject: "", code: "", title: "", name: "", roll: "", teacher: "", date: today() } });
const MINE = ["college", "course", "name", "roll"], WORK = ["subject", "code", "teacher"];
function kept() {
  const d = fresh(); try {
    const v = JSON.parse(localStorage.getItem(KEY)); if (!v || typeof v !== "object") return d; const s = (x) => (typeof x === "string" ? x.slice(0, 300) : "");
    for (const k of MINE) d.t[k] = s(v[k]); if (DESIGNS[v.design]) d.design = v.design; if (v.face === "sans") d.face = "sans"; if (typeof v.kind === "string") d.kind = s(v.kind); if (ROLLS[v.rollIs]) d.rollIs = v.rollIs;
    if (Array.isArray(v.subjects)) d.subjects = v.subjects.filter((x) => x && has(s(x.subject))).slice(0, 40).map((x) => Object.fromEntries(WORK.map((k) => [k, s(x[k])]))); if (d.subjects[v.at]) { d.at = v.at; Object.assign(d.t, d.subjects[v.at]); }
    if (/^data:image\/(png|jpeg)/.test(v.logo || "")) d.url = v.logo; d.was = !!(MINE.some((k) => has(d.t[k])) || d.subjects.length || d.url);
  } catch { /* nothing kept, or storage is blocked */ } return d;
}

/* ---------- The page ---------- */
function mount(root) {
  const d = kept(), m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), inputs = {}; let work = null, ready = false, early = false, working = false, opening = false, raf, okEmpty = "", seq = 0, zones = [], view = 1;
  /** Says what was done where it was done, with a way back, so nothing is covered. */
  const spots = [], spot = () => { const n = el("p.fp-said", { role: "status", hidden: true }); spots.push(n); return n; }, hush = () => { for (const n of spots) if (!n.hidden) { n.hidden = true; n.replaceChildren(); } };
  const tell = (n, t, ...acts) => { hush(); n.replaceChildren(t + " ", ...acts.flatMap(([l, run]) => [el("button.lnk", { type: "button", onclick: () => { hush(); run(); } }, l), " "])); n.hidden = false; };
  const form = (defs) => { const f = fields(defs.map(([k, label, hint, placeholder]) => ({ id: k, label, hint, placeholder, type: "text", def: d.t[k] })), (v, k) => { d.t[k] = v[k]; typed(k); }); [...f.box.querySelectorAll("input")].forEach((i, n) => { i.maxLength = 300; i.dir = "auto"; inputs[defs[n][0]] = i; }); return f; }, put = (k, t) => { inputs[k].value = d.t[k] = t; };

  /* 1. This assignment */
  const chips = el("div.fp-subs", { hidden: true }), said0 = spot(), said1 = spot(), f0 = form([["title", "Title", "The topic of this assignment"]]), f1 = form([["subject", "Subject"], ["code", "Subject code", "If there is one"], ["teacher", "Teacher"], ["date", "Date"]]), off = kb("", dropSubject, { hidden: true }), what1 = el("span"), fold1 = el("details.plus.fp-fold", { open: d.at < 0 }, el("summary", {}, what1), f1.box, el("p.acts.fp-off", {}, off));
  f0.box.classList.add("fp-title"); const s1 = el("section.step", {}, el("h2", {}, "1. This assignment"), chips, said1, f0.box, said0, el("p.fp-see", {}, el("button.lnk", { type: "button", onclick: () => { stage.scrollIntoView({ block: "center" }); stage.focus({ preventScroll: true }); } }, "See the page")), fold1);

  /* 2. Your details */
  const f2 = form([["college", "College or school"], ["course", "Course or class", "Such as B.Sc. Botany, semester 3"], ["name", "Your name"], ["roll", "Roll number"]]), logo = logoRow(), who = el("span"), fold = el("details.plus.fp-fold", { open: !d.was }, el("summary", {}, who), f2.box, logo.box);
  /* My details know the name and the school. A course or a roll number comes from a line the person named so. */
  const rollName = () => ROLLS[d.rollIs][0], mo = offer({ lines: () => [["college", "College or school", school], ["course", "Course or class", (p) => ownLine(p, "Course")], ["name", "Your name", (p) => valueOf(p, "name")], ["roll", rollName(), (p) => ownLine(p, rollName())]].map(([id, t, of]) => ({ id, t, of, get: () => d.t[id], max: 300 })), put(o) { for (const k in o) put(k, o[k]); hush(); changed(); }, at: (k) => inputs[k],
    typed: () => [{ k: "name", v: d.t.name }, { k: "company", t: "School or college", v: d.t.college }, { own: "Course", v: d.t.course }, { own: rollName(), v: d.t.roll }] });
  const keepNote = el("p.small", {}, "Typed once, kept in this browser for next time. The title is not kept."), wipeB = kb("Clear these details", wipe), said2 = spot(), s2 = el("section.step", {}, el("h2", {}, "2. Your details"), said2, mo.box, fold, mo.after, el("div.ct-keep", {}, keepNote, wipeB));

  /* Preview */
  const c = el("canvas", { role: "img", onclick: (e) => { const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / view, y = (e.clientY - r.top) / view, far = (z) => Math.hypot(max(z.x - x, 0, x - z.x - z.w), max(z.y - y, 0, y - z.y - z.h)), z = [...zones].sort((a, b) => far(a) - far(b))[0]; if (z && far(z) < 26 / view) go2(z.k); } }), stage = el("div.ct-paper.fp-paper", {}, c), gaps = el("p.small", { role: "status" }), odd = el("div.note", { hidden: true }, el("p", {}));
  const look = choice("Design of the page", Object.entries(DESIGNS).map(([k, v]) => [k, v[0]]), d.design, (v) => { d.design = v; changed(); }), more = fields([{ id: "kind", label: "Kind of work", hint: "Such as Practical file or Project report. Leave it empty to print nothing.", type: "text", def: d.kind }, { id: "rollIs", label: "Your number is called", type: "select", def: d.rollIs, options: Object.entries(ROLLS).map(([k, v]) => [k, v[0]]) }, { id: "face", label: "Letters", type: "select", def: d.face, options: [["serif", "Formal"], ["sans", "Plain"]] }], (v) => { Object.assign(d, { kind: v.kind.slice(0, 80), rollIs: v.rollIs, face: v.face }); changed(); });
  const side = el("section.step.ct-side", {}, el("h2", {}, "3. The front page"), look.box, stage, gaps, odd, el("details.plus", {}, el("summary", {}, "More ways to adjust"), more.box));

  /* 4. The assignment itself */
  const dz = dropzone({ accept: ".pdf,.docx,.docm,.dotx,.doc", label: "Choose a PDF or Word file", small: true, onfiles: ([f]) => openWork(f) }), card = el("div.fp-card", { hidden: true }), said3 = spot(), s3 = el("section.step.ct-words.fp-add", {}, el("h2", {}, "4. Put it on an assignment"), el("p.small", {}, "Leave this out if you only need the front page."), dz.box, card, said3);
  const go = el("button.btn", { type: "button", disabled: true, onclick: run }, "Make the front page"), plate = el("div.plate.work.ct-work.fp-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), side, s3), el("section.step.run", {}, el("p.acts", {}, go), m.box)); root.append(plate, res);
  const go2 = (k) => { if (MINE.includes(k)) fold.open = true; else if (k !== "title") fold1.open = true; const i = inputs[k]; i.focus({ preventScroll: true }); i.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); };

  /* Keeping the details */
  let timer = 0; const soon = () => { clearTimeout(timer); timer = setTimeout(keep, 400); };
  function keep() {
    clearTimeout(timer); timer = 0; const v = { ...Object.fromEntries(MINE.map((k) => [k, clean(d.t[k])])), design: d.design, face: d.face, kind: d.kind, rollIs: d.rollIs, subjects: d.subjects, at: d.at, logo: d.logo?.url }, any = MINE.some((k) => has(v[k])) || v.subjects.length || v.logo, set = (x) => { try { localStorage.setItem(KEY, JSON.stringify(x)); return true; } catch { return false; } };
    if (!any) { try { localStorage.removeItem(KEY); } catch { /* blocked */ } return; } const all = set(v), some = all || set({ ...v, logo: undefined }); keepNote.textContent = all ? "Typed once, kept in this browser for next time. The title is not kept." : some ? "Kept in this browser for next time. The logo was too large to keep." : "This browser does not keep details, so you will have to type them again next time.";
  }
  addEventListener("pagehide", () => { if (timer) keep(); });
  function wipe() {
    const was = { t: { ...d.t }, subjects: d.subjects, at: d.at, logo: d.logo }, set = (x) => { for (const k of [...MINE, ...WORK]) put(k, x.t[k]); Object.assign(d, { subjects: x.subjects, at: x.at, logo: x.logo }); logo.show(); subjects(); changed(); };
    set({ t: fresh().t, subjects: [], at: -1, logo: null }); keep(); fold.open = fold1.open = true; tell(said2, "Your details and subjects are removed from this browser.", ["Undo", () => { set(was); keep(); wipeB.focus(); }]); said2.scrollIntoView({ block: "center" }); said2.querySelector("button").focus({ preventScroll: true });
  }

  /* Subjects: the fields hold the one in use, the buttons bring back the others */
  function subjects() {
    const v = d.subjects; chips.hidden = !v.length; const had = chips.contains(document.activeElement); chips.replaceChildren(el("p.ct-lab", { id: "fp-subs" }, "Your subjects"), el("div.fp-row", { role: "group", "aria-labelledby": "fp-subs" }, v.map((s, i) => kb(s.subject, () => use(i), { "aria-pressed": String(i === d.at) })), kb("Add a subject", add))); if (had) (chips.querySelector("[aria-pressed=true]") || chips.querySelector("button"))?.focus(); off.hidden = !v[d.at]; off.textContent = v[d.at] ? `Take ${v[d.at].subject.length > 24 ? "this subject" : v[d.at].subject} off the list` : "";
  }
  function use(i, quiet) { settle(); d.at = i; for (const k of WORK) put(k, d.subjects[i][k]); if (!quiet) hush(); subjects(); changed(); }
  function add() { settle(); d.at = -1; for (const k of WORK) put(k, ""); hush(); fold1.open = true; subjects(); changed(); inputs.subject.focus(); }
  function dropSubject() { const was = d.subjects, at = d.at, s = was[at]; if (!s) return; d.subjects = was.filter((_, i) => i !== at); d.at = -1; for (const k of WORK) put(k, ""); fold1.open = true; subjects(); changed(); tell(said1, `${s.subject} is off your list.`, ["Undo", () => { d.subjects = was; d.at = at; for (const k of WORK) put(k, s[k]); subjects(); changed(); }]); said1.scrollIntoView({ block: "center" }); said1.querySelector("button").focus({ preventScroll: true }); }
  /** A subject that was typed joins the list. A changed name joins it too, and the old one stays, so nothing typed is lost. */
  function settle() {
    const t = Object.fromEntries(WORK.map((k) => [k, clean(d.t[k])])), cur = d.subjects[d.at]; if (!has(t.subject)) return; const same = d.subjects.findIndex((s, i) => i !== d.at && key(s.subject) === key(t.subject));
    if (same >= 0) { const s = d.subjects[same]; if (cur && key(cur.subject) === key(t.subject)) return; const mix = cur ? { ...s } : { subject: s.subject, code: t.code || s.code, teacher: t.teacher || s.teacher }; d.subjects = d.subjects.map((x, i) => (i === same ? mix : x)); d.at = same; for (const k of WORK) put(k, mix[k]); subjects(); changed(); return; }
    if (!cur) { d.subjects = [...d.subjects, t]; d.at = d.subjects.length - 1; subjects(); changed(); return; }
    if (WORK.every((k) => cur[k] === t[k])) return; const at = d.at;
    const a = key(cur.subject), b = key(t.subject); if (a.startsWith(b) || b.startsWith(a)) { d.subjects = d.subjects.map((x, i) => (i === at ? t : x)); subjects(); changed(); return; }
    d.subjects = [...d.subjects, t]; d.at = d.subjects.length - 1; subjects(); changed();
    tell(said1, `“${t.subject}” is added, and “${cur.subject}” is still on your list. Check the code and teacher.`, [`Take “${cur.subject}” off`, () => { d.subjects = d.subjects.filter((x) => x !== cur); d.at = d.subjects.length - 1; subjects(); changed(); inputs.subject.focus({ preventScroll: true }); }]);
  }
  for (const k of WORK) inputs[k].addEventListener("change", settle);

  /* The logo */
  function logoRow() {
    const inp = el("input.vh", { type: "file", accept: "image/*,.heic,.heif", tabindex: "-1", "aria-hidden": "true" }), b = kb("Choose a picture", () => inp.click(), { "aria-label": "Logo: choose a picture" }), x = kb("Take it off", () => { d.logo = null; show(); changed(); b.focus(); }, { "aria-label": "Logo: take it off" }), im = el("img", { alt: "" }), err = el("p.bad", { role: "alert", hidden: true }), show = () => { x.hidden = im.hidden = !d.logo; if (d.logo) im.src = d.logo.url; b.textContent = d.logo ? "Choose another" : "Choose a picture"; };
    inp.onchange = async () => { const q = inp.files[0]; inp.value = ""; if (!q) return; err.hidden = true; try { const c = shot(await loadImage(q), 900); let url = c.toDataURL("image/png"); if (url.length > 2e5) { const a = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let solid = true; for (let i = 3; i < a.length; i += 4) if (a[i] < 255) { solid = false; break; } if (solid) { const j = c.toDataURL("image/jpeg", 0.92); if (j.length < url.length) url = j; } } d.logo = { ...picOf(c), url }; show(); changed(); } catch (e) { err.textContent = e instanceof UserError ? e.message : `“${q.name}” could not be opened. Choose another picture.`; err.hidden = false; } };
    return { show, box: el("div.fld.ct-pic", {}, el("div", {}, el("b", {}, "Logo"), el("small", {}, "A picture you choose. It prints in its own colours.")), el("div.ct-pic-b", {}, im, b, x, inp), err) };
  }

  /* The assignment */
  async function openWork(f) {
    const me = ++seq; work = null; hush(); draw(); opening = true; m.set(0.1, `Opening ${f.name}`); changed();
    try {
      let bytes = f.bytes, note = ""; const word = !f.pdf;
      if (word) { const t = (await import("./ops-to.js")).default["word-to-pdf"], o = {}; for (const x of t.opts) if (x.id) o[x.id] = x.def ?? (x.type === "check" ? false : x.options?.[0][0]); const r = await t.run({ file: f, files: [f], opts: o, progress: (p, s) => me === seq && m.set(0.1 + (p || 0) * 0.7, s || "Turning the Word file into a PDF") }); bytes = new Uint8Array(await r.outs[0].blob.arrayBuffer()); note = r.note || ""; }
      if (me === seq) m.set(0.85, "Looking at page 1"); const x = await inspect(bytes); if (me !== seq) return; work = { ...x, f, bytes, word, note, name: f.name, swap: x.sure ? null : false }; m.done();
    } catch (e) { if (me !== seq) return; m.fail(e); } opening = false; draw(); changed();
  }
  function draw() {
    const w = work; card.hidden = !w; if (!w) return card.replaceChildren(); const { t, std } = paperOf(w.W * w.unit, w.H * w.unit), ask = w.sure;
    const pick = w.pages > 1 && choice("Where the front page goes", ask ? [[true, "Replace it"], [false, "Keep both, new one first"]] : [[false, "Before page 1"], [true, "In place of page 1"]], w.swap, (v) => { w.swap = v; changed(); });
    w.c.setAttribute("role", "img"); w.c.setAttribute("aria-label", `Page 1 of ${w.name}`);
    card.replaceChildren(el("div.fp-file", {}, el("div.fp-pic", {}, w.c, el("small", {}, "Page 1 now")), el("div", {}, el("p.fp-name", {}, w.name), el("p.small", {}, `${size(w.f.file?.size || w.f.size)} · ${plural(w.pages, "page")}${w.word ? " as a PDF" : ""}`), pick && el("p.fp-ask", {}, ask ? "Page 1 looks like a front page. Replace it?" : "Where should the front page go?"), pick && pick.box, el("p.acts", {}, kb("See page 1 larger", () => showPage({ bytes: w.bytes, name: w.name }, 1)), kb("Take the file off", () => { const was = work; seq++; work = null; draw(); changed(); tell(said3, `“${was.name}” is taken off.`, ["Undo", () => { work = was; draw(); changed(); }]); dz.box.querySelector("button").focus(); })))),
      ...[w.word && el("p.note", {}, el("b", {}, "The layout can change."), ` This Word file is turned into a PDF here. Fonts, text boxes and page breaks may differ from Word, so look through every page before you hand it in. For an exact copy, save it as PDF in Word and choose that file.${w.note ? " " + w.note : ""}`), w.f.wasLocked && el("p.note", {}, "This file was locked. The new file opens without a password."), w.signed && el("p.note", {}, "This file has a digital signature. Adding a page changes the file, so the signature will no longer be valid."), el("p.small", {}, `The front page is made in the size of page 1: ${t}.${std ? "" : " That is not a standard paper size."}`)].filter(Boolean));
  }

  /* Showing */
  function typed(k) { hush(); if (WORK.includes(k) && d.subjects[d.at] && k !== "subject") { d.subjects = d.subjects.map((x, i) => (i === d.at ? { ...x, [k]: clean(d.t[k]) } : x)); } changed(); }
  function changed() { if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working && !opening) m.done(); if (ready) soon(); else early = true; mo.draw(); cancelAnimationFrame(raf); raf = requestAnimationFrame(async () => { if (ready && HINDI.test(JSON.stringify([d.t, d.kind, d.design === "both" ? "क" : ""]))) await needHindi(false).catch(() => {}); show(); }); }
  const short = (n) => { const c = cut(n); return c.length > 30 ? c.slice(0, 16).join("") + "…" + c.slice(-11).join("") : n; };
  function show() {
    const [W, H] = work ? [work.W, work.H] : BLANK, t = d.t; go.disabled = !ready || working || opening; go.textContent = opening ? "Opening the file…" : work ? (work.swap ? "Replace page 1 of " : "Put it on ") + short(work.name) : "Make the front page"; busy(d.was || work || opening || Object.keys(NAMES).some((k) => k !== "date" && has(t[k])));
    const mine = [t.name, t.roll, t.college].filter(has).map(clean); who.textContent = mine.length ? mine.join(", ") : "College, course, name and number"; what1.textContent = (WORK.some((k) => has(t[k])) ? [...WORK, "date"].map((k) => t[k]).filter(has).map(clean).join(", ") : "") || "Subject, code, teacher and date"; if (!ready) return; const r = layout(d, W, H, true), tall = innerWidth >= 900 ? max(360, innerHeight - 330) : 900, w = min(stage.clientWidth - 24, (tall * W) / H, 560); if (!(w > 0)) return;
    view = w / W; zones = r.zones; const q = min(3, max(1.5, devicePixelRatio || 1)) * view; c.width = round(W * q); c.height = round(H * q); c.style.width = w + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, r.items, d, q);
    g.setTransform(q, 0, 0, q, 0, 0); g.textAlign = "center"; g.textBaseline = "middle"; for (const z of zones) if (z.gap) { g.strokeStyle = "#7883B5"; g.lineWidth = 1.2 / view; g.setLineDash([5 / view, 4 / view]); g.strokeRect(z.x, z.y, z.w, z.h); g.setLineDash([]); g.fillStyle = "#4A568C"; g.font = `600 ${min(z.h * 0.62, 15 / view)}px Gabarito,sans-serif`; g.fillText(z.k === "roll" ? ROLLS[d.rollIs][0] : NAMES[z.k], z.x + z.w / 2, z.y + z.h / 2, z.w - 8); }
    const left = empties(Object.keys(NAMES)), bad = lacks(Object.values(t).join("") + d.kind); c.setAttribute("aria-label", `Front page, ${DESIGNS[d.design][0]}: ${[t.college, d.kind, t.title, t.subject, t.name].filter(has).map(clean).join(", ") || "nothing filled in yet"}`); const say = left.length ? `Dashed places are empty and are left out of the print: ${list(left.map(nameOf))}.` : ""; gaps.hidden = !say; if (gaps.textContent !== say) gaps.textContent = say;
    odd.hidden = !bad.length; odd.firstChild.textContent = bad.length ? "This device has no letters for some of your words, so they would print as empty boxes. Try another phone or computer." : "";
  }
  const nameOf = (k, i) => { const n = k === "roll" ? ROLLS[d.rollIs][0] : NAMES[k]; return i ? n.toLowerCase() : n; }, empties = (ks) => ks.filter((k) => !has(k === "subject" ? d.t.subject + d.t.code : d.t[k]));
  let w0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making it */
  async function run() {
    if (working || opening) return; settle(); hush(); const none = empties(["title", "subject", "name", "roll"]);
    if (none.length > 3) { tell(said0, "Type the title or your name first. The page is still empty."); inputs.title.addEventListener("input", hush, { once: true }); return go2("title"); }
    if (none.length && okEmpty !== none.join()) { const one = none.length === 1, a = await dialog(`${list(none.map(nameOf))} ${one ? "is" : "are"} empty`, el("p", {}, `An empty label is never printed. Fill ${one ? "it" : "them"} in, or make the page without ${one ? "it" : "them"}.`), [{ label: one ? "Fill it in" : "Fill them in", value: () => "fill" }, { label: one ? "Leave it out" : "Leave them out", ghost: true, value: () => "out" }]); if (a !== "out") { if (a) go2(none[0]); return; } okEmpty = none.join(); }
    const w = work; if (w && w.swap === null) { const p = el("canvas", { width: w.c.width, height: w.c.height, role: "img", "aria-label": `Page 1 of ${w.name}` }); p.getContext("2d").drawImage(w.c, 0, 0); const a = await dialog("Page 1 looks like a front page. Replace it?", el("div.fp-q", {}, p), [{ label: "Replace it", value: () => "yes" }, { label: "Keep both, new one first", ghost: true, value: () => "no" }]); if (!a) return; w.swap = a === "yes"; draw(); }
    working = true; plate.inert = true; go.disabled = true; m.set(0.2, "Drawing the front page"); let r, bad; const [W, H] = w ? [w.W, w.H] : BLANK, what = has(d.t.title) ? clean(d.t.title) : has(d.t.subject) ? clean(d.t.subject) : clean(d.t.name);
    try { if (d.design === "both" || HINDI.test(JSON.stringify([d.t, d.kind]))) await needHindi(false).catch(() => {}); r = await makePdf(d, { W, H, fixed: [], each: () => layout(d, W, H).items, title: what }, [{ name: what }], new Map()); if (w) { m.set(0.6, "Putting it on the assignment"); r = await join(w.bytes, r, w.swap); } } catch (e) { bad = e; }
    working = false; plate.inert = false; show(); if (bad) { m.fail(bad); return go.focus(); } m.done(); if (timer) keep();
    const { t, std } = paperOf(W * (w?.unit || 1), H * (w?.unit || 1)), rest = w && w.pages - (w.swap ? 1 : 0), file = w ? `${stem(w.name)}-with-front-page.pdf` : `${safe(what, "front page")} front page.pdf`;
    results(res, [out(file, r)], { note: w ? `${plural(rest + 1, "page")}: the front page, then ${rest === 1 ? "1 page" : `the ${rest} pages`} of “${w.name}”.${w.swap ? " The old page 1 is taken out of this copy." : ""}${w.word ? " It was a Word file, so look through every page before you hand it in." : ""} Your own file is not changed.` : "1 page.", html: el("p.note", {}, el("b", {}, std ? `Paper size: ${t}. Print at 100%.` : `Page size: ${t}.`), std ? "" : " This is not a standard paper size, so choose “Fit to paper” when you print.") });
    const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }

  subjects(); logo.show(); show(); mo.draw(); (async () => {
    await start(); if (d.url) try { d.logo = { ...picOf(shot(await loadImage(d.url), 900)), url: d.url }; logo.show(); } catch { /* a damaged picture is dropped */ } if (d.design === "both" || HINDI.test(JSON.stringify(d.t))) await needHindi(false).catch(() => {}); ready = true; if (early) soon(); show(); root.dataset.front = "1";
  })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page."), false); });
  if (d.was) setTimeout(() => { if (document.activeElement === document.body || !document.activeElement) inputs.title.focus({ preventScroll: true }); });
  return { take: dz.take };
}
export default { "front-page": { mount } };
