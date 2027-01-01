// Form letters: one letter, a pasted table of people, and a personal letter for each of them.
// The list is read by the same code as Certificates for a class (cert.js), which also draws the pages. A letter is laid out here, word by word, into pages of plain drawing items.
// A detail that is empty is never printed as a gap: it is asked about first, and layout() throws if one ever gets that far.
import { el, out, loadImage, download, zipAll, tick, plural, PAPERS, paperHere, paperOf, paperSize, inIndia, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, toast, dialog } from "./ui.js";
import { button, onlyOwn } from "./kit.js";
import { FONT, TALL, RTL, HINDI, NAMED, FIRST, clean, cut, bare, start, needHindi, plain, wide, lacks, readList, repeats, gridOf, picOf, shot, lift, paint, makePdf, safe } from "./cert.js";
import { dayWay } from "./langs.js";

const KEY = "pb-letters", MOST = 2000, SIDE = 68, TOP = 60, BOTTOM = 62, INK = "#111111", { min, max, round, abs } = Math;
const TOKEN = /\[([^[\]\n]{1,200})\]/g, key = (s) => clean(s).toLowerCase(), tokensIn = (t) => [...String(t || "").matchAll(TOKEN)].map((m) => key(m[1]));
/** Nothing there, a lone dash, or an error from Excel. */
const EMPTY = /^(|[-–—]+|#(n\/a|ref!|value!|div\/0!|name\?|num!|null!|spill!))$/i;
const today = () => new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" }), low = (n) => (/^\p{Lu}[\p{Ll} ]*$/u.test(n) ? n.toLowerCase() : `“${n}”`);
const list = (v) => (v.length < 3 ? v.join(" and ") : v.length === 3 ? `${v[0]}, ${v[1]} and ${v[2]}` : `${v[0]}, ${v[1]} and ${v.length - 2} others`), lines = (v) => (v.length === 1 ? "Line " : "Lines ") + list(v);

/* ---------- The list, made ready for the shared reader ---------- */
const quoted = (c) => (/^\s*"/.test(c) ? `"${c.replace(/"/g, '""')}"` : c); // or the reader takes the mark for its own
const trimmed = (r) => { let n = r.length; while (n && !clean(r[n - 1])) n--; return n; };
const HEAD1 = /^\s*(?:₹|rs\.?|inr)?\s*-?\d{1,3}$/i, MIDDLE = /^\d{2,3}$/, LAST3 = /^\d{3}(?:\.\d+)?\s*(?:\/-)?\s*$/;
/** Ways to put back together amounts such as 2,400 that the commas of a list cut in two, so that r gets n parts. */
function joins(r, n) {
  const res = [], go = (i, done) => { if (res.length > 1) return; if (i === r.length) { if (done.length === n) res.push(done); return; } go(i + 1, [...done, r[i]]); if (HEAD1.test(r[i])) for (let j = i + 1; j < r.length; j++) { if (LAST3.test(r[j])) go(j + 1, [...done, r.slice(i, j + 1).join(",")]); if (!MIDDLE.test(r[j])) break; } };
  if (r.length - n > 0 && r.length < 40) go(0, []); return res;
}
/** -> {text, head, name, odd: lines with more parts than there are headings, example: an amount that may have been cut in every line}. whole: the person said such amounts are one. */
async function ready(raw, whole) {
  const { csvRows } = await import("./office-in.js"); let text = String(raw).replace(/\r\n?/g, "\n").replace(/\u2028|\u2029/g, "\n"), top = text.split("\n").find((l) => l.trim()) || "", sep = text.includes("\t") ? "\t" : [";", "|"].find((c) => top.includes(c) && !top.includes(",")) || (text.includes(",") ? "," : ""); if (!sep) return { text, odd: [] };
  if (sep === ",") text = text.replace(/,[ ]+"/g, ',"'); let rows = csvRows(text, sep); const full = rows.filter((r) => trimmed(r)); if (full.length < 2) return { text, odd: [] };
  const h = full[0], body = full.slice(1), nh = trimmed(h), digit = (s) => /\d|[०-९]/.test(s || ""), named = h.some((x) => NAMED.test(clean(x)) || FIRST.test(clean(x)));
  // A first line without any number, over columns of numbers, is a line of headings even when none of them says "Name".
  const head = named || (nh > 1 && !h.some(digit) && body.some((r) => r.some(digit)) && h.some((_, i) => body.filter((r) => digit(r[i])).length * 5 >= body.length * 4 && body.length)); let want = head ? nh : 0, example = "";
  if (!want) { const n = [...new Set(full.map(trimmed))].sort((a, b) => a - b); let best = -1; for (const k of n) { const s = full.filter((r) => trimmed(r) === k || (sep === "," && joins(r.slice(0, trimmed(r)), k).length === 1)).length; if (s > best) { best = s; want = k; } } if (sep === "," && want > 1 && full.every((r) => trimmed(r) < want || joins(r.slice(0, trimmed(r)), want - 1).length === 1)) { const r = full.find((x) => trimmed(x) === want); if (r && want > 2) { if (whole) want--; else if (whole == null) { const i = r.findIndex((x, i) => HEAD1.test(x) && LAST3.test(r[i + 1] || "")); example = `${r[i].trim()},${r[i + 1].trim()}`; } } } }
  const odd = []; rows = rows.map((r, i) => { const n = trimmed(r); if (n <= want) return r; const w = sep === "," ? joins(r.slice(0, n), want) : []; if (w.length === 1) return w[0]; odd.push(i + 1); return r; });
  if (sep !== "\t") text = rows.map((r) => r.map((c) => quoted(c.replace(/\s+/g, " "))).join("\t")).join("\n") || text;
  // The names are the first column of words. Flat numbers such as A-101 have letters too, so columns full of digits come second.
  let name; if (!named) { const N = max(...rows.map((r) => r.length)), rest = head ? body : full, who = head ? h.findIndex((x) => /\b(owner|member|resident|tenant|customer|parent|party|person|allottee|to)\b|सदस्य|मालिक|निवासी|ग्राहक/i.test(x)) : -1; name = who >= 0 ? who : [...Array(N).keys()].find((i) => rest.filter((r) => /\p{L}{2}/u.test(bare(clean(r[i]))) && !digit(bare(clean(r[i])))).length * 2 > rest.length); }
  return { text, head: head || undefined, name, odd, example };
}

const MONEY = /^(?:₹|rs\.?|inr)?\s*\d[\d,]*(?:\.\d+)?\s*(?:\/-)?$/i, UNIT = /^[A-Z]{1,4}[-\/ ]?\d{1,5}[A-Z]?$/i;
/** Columns without headings: flat numbers and amounts are plain to see, so they get those names instead of "Column 3". */
function label(R) {
  for (const [n, re] of [["Flat", UNIT], ["Amount", MONEY]]) for (const c of R.cols) {
    if (R.cols.some((x) => key(x.n) === key(n))) break; const k = key(c.n), v = R.people.map((p) => p.v[k]).filter((x) => !EMPTY.test(x));
    if (!/^(column \d+|class)( 2)*$/.test(k) || !v.length || !v.every((x) => re.test(x)) || !v.some((x) => x.replace(/\D/g, "").length > 2)) continue;
    for (const p of R.people) p.v = Object.fromEntries(Object.entries(p.v).map(([a, b]) => [a === k ? key(n) : a, b])); c.n = n;
  }
}

/* ---------- Laying out one letter ---------- */
const FACE = { serif: ["times", "timesB"], sans: ["helv", "helvB"] }, NONE = Symbol();
/** Runs of text with the details of p put in. p null: a sample, with the labels shown. show: mark what is missing instead of throwing. */
function runsOf(t, p, d, show, b) {
  if (d.raw) return t ? [{ t, b }] : [];
  const r = []; let at = 0, drop = false; const add = (t, o) => t && r.push({ t, b, ...o });
  for (const m of t.matchAll(TOKEN)) {
    add(t.slice(at, m.index)); at = m.index + m[0].length; const k = key(m[1]), v = p && valueOf(p, k);
    if (!p) add(m[0], { mark: "chip" }); else if (v === undefined) { if (!d.lit.includes(k) && !show) throw new Error("a detail is not in the list"); add(m[0], d.lit.includes(k) ? {} : { mark: "bad" }); }
    else if (!EMPTY.test(v)) add(v, { b: b || d.look.bold }); else if (d.skip.includes(k) && alone(d, k)) drop = true; else if (show) add(d.blank?.[k] || `no ${k}`, { mark: d.blank?.[k] ? "gap:" + k : "bad" }); else throw new Error("a detail is empty");
  }
  add(t.slice(at)); return drop ? NONE : r;
}
const valueOf = (p, k) => (k === "name" || k === p.nameKey ? p.name : p.v[k]);
const PLACES = ["from", "date", "subject", "body", "close", "sname", "spost"];
/** True when every line that holds this detail holds nothing else, such as the second line of an address. */
const alone = (d, k) => { let any = false; for (const f of PLACES) for (const l of String(d.t[f]).split("\n")) if (tokensIn(l).includes(k)) { if (f !== "body" || /[\p{L}\p{N}]/u.test(l.replace(TOKEN, ""))) return false; any = true; } return any; };
/** The first letter is not of a script that runs from the right, so the line starts at the left. */
const LTR = /^[^\p{L}]*(?![\u0590-\u08FF\uFB1D-\uFEFC])\p{L}/u;
/** Words of these runs -> lines no wider than w. Spaces are kept as typed. */
function wrap(runs, w, z, face, tall) {
  const all = runs.map((r) => r.t).join(""), lh = z * (tall ? 1.62 : 1.36), asc = z * (tall ? 1.04 : 0.98), F = (b) => FONT[FACE[face][b ? 1 : 0]], line = (items, width) => ({ h: lh, asc, items, w: width });
  if (RTL.test(all)) { const f = F(runs[0]?.b), l = []; let c = ""; for (const x of all.trim().split(/\s+/)) { const j = c ? c + " " + x : x; if (c && wide(f, j) * z > w) { l.push(c); c = x; } else c = j; } if (c) l.push(c); return l.map((t) => { const q = wide(f, t) * z; return LTR.test(all) ? line([{ t, f, z, ls: 0, x: 0, y: 0, c: INK }], q) : line([{ t, f, z, ls: 0, x: w - q, y: 0, c: INK }], w); }); }
  const words = []; let gap = 0, cur = null; const sp = wide(F(0), " ") * z;
  for (const r of runs) { const f = F(r.b); for (const part of r.t.split(/([ \t]+)/)) { if (!part) continue; if (/^[ \t]/.test(part)) { if (cur) words.push(cur); cur = null; for (const c of part) gap += c === "\t" ? 4 : 1; continue; } if (!cur) { cur = { segs: [], w: 0, gap }; gap = 0; } let s = null; for (const g of cut(part)) { const ok = plain(f, g); if (s && s.ok === ok) s.t += g; else cur.segs.push((s = { t: g, ok, f, mark: r.mark })); } } } if (cur) words.push(cur);
  for (const x of words) { for (const s of x.segs) s.w = wide(s.f, s.t) * z; x.w = x.segs.reduce((a, s) => a + s.w, 0); }
  const res = []; let o = [], x = 0, indent = min(w / 3, (words[0]?.gap || 0) * sp), first = true; x = indent;
  const push = (s) => { const l = o.at(-1); if (l && l.ok && s.ok && l.f === s.f && l.mark === s.mark && abs(l.x + l.w + s.pre * sp - x) < 0.01 && (s.pre === 0 || abs(wide(s.f, " ") * z - sp) < 0.01)) { l.t += " ".repeat(s.pre) + s.t; l.w = x + s.w - l.x; } else o.push({ ...s, x }); x += s.w; }, end = () => { if (o.length) res.push(line(o.map((s) => ({ t: s.t, f: s.f, z, ls: 0, x: s.x, y: 0, c: s.mark === "bad" ? "#A3132A" : INK, mark: s.mark, w: s.w })), x)); o = []; x = indent; };
  for (const q of words) {
    let g = first ? 0 : q.gap; first = false; if (o.length && x + g * sp + q.w > w) { end(); g = 0; } if (!o.length) g = 0; x += g * sp;
    if (x + q.w <= w + 0.01) q.segs.forEach((s, i) => push({ ...s, pre: i ? 0 : g })); else for (const s of q.segs) { let t = ""; for (const c of cut(s.t)) { if (t && x + wide(s.f, t + c) * z > w) { push({ ...s, t, w: wide(s.f, t) * z, pre: 0 }); end(); t = ""; } t += c; } if (t) push({ ...s, t, w: wide(s.f, t) * z, pre: 0 }); }
  }
  end(); return res;
}
/** One person's letter -> {pages: [items, ...], over: pages}. For the cover letter (cover-letter.js) also: t.to, who it goes to; hang: points marked with • keep their own margin; blank: {detail: words}, drawn as a yellow gap while it is empty. For the payment reminder (remind.js): raw, no details in square brackets; table: gives the lines that stand where the body has a \f. */
function layout(d, p, show) {
  const { t, look, pics } = d, [W, H] = paperSize(look.paper), z = +look.size, face = look.face, tw = W - SIDE * 2, v = Object.values(t).join() + (p ? p.name + Object.values(p.v).join() : ""), tall = TALL.test(v), hi = HINDI.test(t.body), L = []; let one = null;
  const text = (s, o = {}) => { const out = []; for (const l of String(s).normalize("NFC").replace(/[\u200b\u2060\ufeff]/g, "").replace(/\u00a0/g, " ").split("\n")) { if (!l.trim()) { if (o.gaps !== false) out.push({ gap: true, h: z * 0.72, items: [] }); continue; } const r = runsOf(l.trimEnd(), p, d, show, o.b); if (r === NONE) continue; const dot = d.hang && /^•\s+/.exec(l), ws = dot ? points(runsOf(l.slice(dot[0].length).trimEnd(), p, d, show, o.b)) : wrap(r, tw, o.z || z, face, tall); if (ws.length > 1) ws[0].stick = ws.at(-2).stick = true; out.push(...ws); } return out; };
  const points = (r) => { const ws = wrap(r, tw - 15, z, face, tall); for (const w of ws) { w.w += 15; for (const i of w.items) i.x += 15; } ws[0]?.items.unshift({ t: "•", f: FONT[FACE[face][0]], z, ls: 0, x: 3, y: 0, c: INK }); return ws; };
  const side = (ls, a) => { for (const l of ls) { const dx = a === "right" ? tw - l.w : a === "center" ? (tw - l.w) / 2 : 0; for (const i of l.items) i.x += dx; } return ls; }, gap = (k, o) => ({ gap: true, h: z * k, items: [], ...o });
  if (pics.logo) { const q = pics.logo, strip = q.w / q.h > 3, a = strip ? min(tw / q.w, 120 / q.h) : min(66 / q.h, 220 / q.w), w = q.w * a, x = look.top === "right" ? tw - w : look.top === "center" ? (tw - w) / 2 : 0; L.push({ h: q.h * a + 8, asc: 0, w: tw, items: [{ pic: q, x, y: 0, w, h: q.h * a }] }); }
  const from = clean(t.from) ? text(t.from.trim().split("\n")[0], { b: true, z: z + 2 }).concat(t.from.trim().includes("\n") ? text(t.from.trim().split("\n").slice(1).join("\n")) : []) : []; if (from.length) L.push(...side(from, look.top)); if (L.length) L.push(gap(1.1));
  if (clean(t.date)) L.push(...side(text(t.date, { gaps: false }), "right"), gap(0.7));
  if (t.to && clean(t.to)) L.push(...text(t.to, { gaps: false }), gap(0.9));
  if (clean(t.subject)) { const s = text((HINDI.test(t.subject) ? "विषय: " : "Subject: ") + t.subject.trim(), { b: true }); s.forEach((l) => (l.stick = true)); L.push(...s, gap(0.9, { stick: true })); }
  const words = t.body.replace(/^\s*\n|\s+$/g, ""), body = d.table ? words.split("\f").flatMap((s, i) => [...(i ? d.table({ tw, z, face }) : []), ...text(s)]) : text(words); L.push(...body);
  // The end of the letter stays together, and never stands alone on a page.
  const foot = [], close = clean(t.close) ? text(t.close, { gaps: false }) : [], sign = [...(clean(t.sname) ? text(t.sname, { b: true, gaps: false }) : []), ...(clean(t.spost) ? text(t.spost.trim(), { gaps: false }) : [])];
  if (close.length) foot.push(gap(1), ...close); if (pics.sign) { const q = pics.sign, a = min(44 / q.h, 170 / q.w); foot.push({ h: q.h * a + 8, asc: 4, w: q.w * a, items: [{ pic: q, x: 0, y: 0, w: q.w * a, h: q.h * a }] }); } else if (sign.length) foot.push(gap(close.length ? 3 : 4)); foot.push(...sign);
  if (foot.length) { if (look.sign === "right") { const w = max(...foot.map((l) => l.w || 0)); for (const l of foot) for (const i of l.items) i.x += tw - w; } let n = 2; for (let i = L.length - 1; i >= 0 && n; i--) { L[i].stick = true; if (!L[i].gap) n--; } foot.forEach((l, i) => (l.stick = i < foot.length - 1)); L.push(...foot); }
  const pages = [[]], bottom = H - BOTTOM; let y = max(TOP, (look.room || 0) * 2.8346), fresh = true;
  const set = (l) => { if (fresh && l.gap) return; if (l.rule) pages.at(-1).push({ d: [["M", SIDE, y + l.h / 2], ["L", W - SIDE, y + l.h / 2]], s: INK, w: l.rule }); for (const i of l.items) { const q = { ...i, x: i.x + SIDE, y: y + l.asc }; if (i.mark) pages.at(-1).push({ d: [["M", q.x - 1.5, y + l.h * 0.06], ["L", q.x + i.w + 1.5, y + l.h * 0.06], ["L", q.x + i.w + 1.5, y + l.h * 0.96], ["L", q.x - 1.5, y + l.h * 0.96], ["Z"]], f: i.mark === "bad" ? "#FFDCE1" : i.mark === "chip" ? "#DFE6FF" : "#FFE58A" }); pages.at(-1).push(q); } y += l.h; fresh = false; }, turn = (l) => { pages.push([]); y = TOP + 6; fresh = true; l.top?.forEach(set); }; // top: the head of a table, once more
  for (let i = 0; i < L.length; ) {
    let j = i; while (j < L.length - 1 && L[j].stick) j++; const part = L.slice(i, j + 1), h = part.reduce((a, l) => a + l.h, 0), room = part.at(-1).gap ? h - part.at(-1).h : h; i = j + 1;
    if (y + room > bottom && !fresh) { if (room < (bottom - TOP) * 0.6) turn(part[0]); } for (const l of part) { if (y + l.h > bottom && !l.gap) turn(l); set(l); }
  }
  while (pages.length > 1 && !pages.at(-1).length) pages.pop();
  if (pages.length > 1) { const f = FONT[FACE[face][0]], s = 9.5; pages.forEach((q, i) => { if (!i) return; const r = wrap([{ t: `${p ? p.name : "Name"} · ${hi ? `पृष्ठ ${i + 1} / ${pages.length}` : `Page ${i + 1} of ${pages.length}`}` }], tw, s, face, tall); for (const k of r[0].items) q.push({ ...k, x: k.x + SIDE, y: 40, c: "#555555", f: k.f || f }); }); }
  return { pages };
}

/* ---------- Words to start from. c finds a column of the list ---------- */
const col = (R, re) => R.cols.find((c) => re.test(c.n))?.n, FLAT = /flat|unit|house|door|plot|apartment|फ्लैट|मकान|घर/i, AMOUNT = /amount|dues?\b|balance|total|rent|fees?\b|maintenance|राशि|रकम|बकाया|रुपये/i;
const STARTS = {
  dues: ["Payment reminder", (R) => { const f = col(R, FLAT), a = col(R, AMOUNT) || "Amount"; return { subject: f ? `Payment due for [${f}]` : "Payment due", close: "Yours faithfully,", body: `Dear [Name],\n\nOur records show that [${a}] ${f ? `is still to be paid for [${f}]` : "is still to be paid"}.\n\nPlease pay it when you can. If you have already paid, please tell us the date and how you paid, so that we can correct our records.\n\nThank you.` }; }],
  meet: ["Meeting notice", () => ({ subject: "Meeting of all members", close: "Yours sincerely,", body: "Dear [Name],\n\nPlease come to a meeting of all members.\n\nDate: \nTime: \nPlace: \n\nIf you cannot come, please send your views to us in writing before the meeting." })],
  thanks: ["Thank you", (R) => { const a = col(R, AMOUNT); return { subject: "Thank you", close: "With thanks,", body: `Dear [Name],\n\nThank you for your help${a ? ` and for your payment of [${a}]` : ""}. It made a real difference to all of us.\n\nWe hope to see you again soon.` }; }],
  hdues: ["हिन्दी: भुगतान की याद", (R) => { const f = col(R, FLAT), a = col(R, AMOUNT) || "Amount"; return { subject: f ? `[${f}] का बकाया भुगतान` : "बकाया भुगतान", close: "सादर,", body: `प्रिय [Name],\n\nहमारे रिकॉर्ड के अनुसार [${a}] का भुगतान अभी बाकी है।\n\nकृपया इसे जल्द जमा कर दें। यदि आप भुगतान कर चुके हैं, तो कृपया हमें तारीख और तरीका बता दें।\n\nधन्यवाद।` }; }],
};
const fresh = () => ({ list: "", keepList: false, t: { from: "", date: today(), subject: "", body: "Dear [Name],\n\n", close: "Yours faithfully,", sname: "", spost: "" }, look: { face: "serif", size: "12", bold: false, top: "center", sign: "left", room: 0, both: false, paper: paperHere() }, pics: {}, lit: [], skip: [], urls: {} });
function kept() {
  const d = fresh(); try { const v = JSON.parse(localStorage.getItem(KEY)); if (!v || typeof v !== "object") return d; for (const k in d.t) if (typeof v.t?.[k] === "string") d.t[k] = v.t[k]; if (v.today) d.t.date = today(); if (typeof v.list === "string") { d.list = v.list; d.keepList = true; }
    const l = v.look || {}; if (FACE[l.face]) d.look.face = l.face; if (["10", "11", "12", "13", "14", "16"].includes(l.size)) d.look.size = l.size; for (const k of ["bold", "both"]) d.look[k] = l[k] === true; if (["left", "center", "right"].includes(l.top)) d.look.top = l.top; if (l.sign === "right") d.look.sign = "right"; d.look.paper = paperOf(l.paper); if (l.room >= 0 && l.room <= 120) d.look.room = +l.room; for (const k of ["lit", "skip"]) if (Array.isArray(v[k])) d[k] = v[k].filter((x) => typeof x === "string"); if (v.pics && typeof v.pics === "object") d.urls = v.pics; } catch { /* nothing kept, or storage is blocked */ } return d;
}

/* ---------- Labels with nothing after them, and amounts like the others ---------- */
const LABEL = /^\s*([^\n:\[\]]{1,30}):\s*$/, ASKED = /^(date|day|time|place|venue|address|amount|last date|due date|phone|mobile|account|upi|ifsc|दिनांक|तारीख|दिन|समय|स्थान|जगह|पता|राशि|फोन)\b|^(दिनांक|तारीख|दिन|समय|स्थान|जगह|पता|राशि|फोन)$/i;
/** Lines such as "Date:" that would print empty. "Please bring:" above a list is left alone. */
function blanks(t) {
  const ls = t.split("\n"), is = (i) => LABEL.test(ls[i] || "") && clean(LABEL.exec(ls[i])[1]).split(" ").length < 4, v = []; let a = 0;
  ls.forEach((l, i) => { if (is(i) && (is(i + 1) || !clean(ls[i + 1])) && (ASKED.test(clean(LABEL.exec(l)[1])) || is(i - 1) || is(i + 1))) v.push({ n: clean(LABEL.exec(l)[1]), end: a + l.length }); a += l.length + 1; }); return v;
}
const PRICE = /^((?:₹|rs\.?|inr|\$|€|£)?\s*)(\d[\d,]*)(\.\d+)?(\s*(?:\/-)?)$/i;
/** How most amounts in a column are written, as a function that writes another one the same way. Nothing when they do not agree. */
function manner(vs) {
  const v = vs.map((x) => PRICE.exec(clean(x))).filter(Boolean); if (v.length < 2 || v.length < vs.length * 0.8) return; const most = (f) => { const c = new Map(); for (const q of v) c.set(f(q), (c.get(f(q)) || 0) + 1); const [k, n] = [...c].sort((a, b) => b[1] - a[1])[0]; return n >= v.length * 0.8 ? k : null; };
  const pre = most((q) => q[1]), end = most((q) => q[4]), dec = most((q) => (q[3] || "").length), long = v.filter((q) => q[2].replace(/,/g, "").length > 3), comma = long.length && long.every((q) => q[2].includes(",")); if (pre === null || end === null || (!pre && !end && !comma)) return;
  const west = v.some((q) => /^\d{3},\d{3}/.test(q[2])); return (t) => { const q = PRICE.exec(clean(t)); if (!q || q[1] || q[4]) return ""; const n = q[2].replace(/,/g, "").replace(/^0+(?=\d)/, ""); if (n.length > 12) return ""; const w = pre + (comma ? (+n).toLocaleString(west ? "en-US" : "en-IN") : n) + (q[3] || (dec === 3 ? ".00" : "")) + end; return w === clean(t) ? "" : w; };
}

/* ---------- The page ---------- */
function mount(root) {
  const d = kept(), m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  let R = { people: [], cols: [], notes: [] }, src = { text: "", odd: [] }, how0 = {}, whole, at = 0, set = false, working = false, raf, okTwice = "", okOdd = "", sheets = null, left = new Set(), open = "", counts = null, okLong = "", okBlank = "";
  const id = (p) => p.row + "|" + p.name + "|" + JSON.stringify(p.v), active = () => R.people.filter((p) => !left.has(id(p))), nameOf = (p) => p.name + (sub(p) ? ` (${sub(p)})` : ""), sub = (p) => { const c = col(R, FLAT) || R.cols[0]?.n; return c && p.v[c.toLowerCase()]; };

  /* 1. The people */
  const box = el("textarea", { id: "fl-list", rows: "8", spellcheck: false, autocomplete: "off", placeholder: "Name\tFlat\tAmount\n" + (inIndia() ? "Asha Verma\tA-101\t2,400\nRavi Kumar\tA-102\t1,850" : "Maria Lopez\tA-101\t240\nJames Okafor\tA-102\t185"), oninput: () => { d.list = box.value; sheets = null; how0 = {}; whole = undefined; soon("read", read, 200); } }); box.value = d.list;
  const count = el("p.ct-count", { role: "status" }), also = el("p.small", { hidden: true }), notes = el("div"), dz = dropzone({ accept: ".csv,.tsv,.txt,.xlsx,.xlsm", label: "Choose a list", small: true, raw: true, onfiles: ([f]) => openList(f) }); dz.box.querySelector("p").textContent = "Excel or CSV. Or drop it here.";
  const how = el("details.plus", { hidden: true }, el("summary", {}, "Change how the list is read")), keepL = fields([{ id: "k", label: "Keep this list in this browser too", hint: "The letter is always kept. The names and amounts are kept only if you tick this.", type: "check", def: d.keepList }], (v) => { d.keepList = v.k; keep(); });
  const s1 = el("section.step", {}, el("h2", {}, "1. The people"), el("label.ct-lab", { for: "fl-list" }, "One person on each line", el("small", {}, "Copy the table from Excel with its headings, such as Name, Flat and Amount.")), box, dz.box, count, also, notes, how, keepL.box);

  /* 2. The letter */
  const logo = picRow("logo", "Letterhead or logo", "A wide picture fills the top of the page. A smaller one is used as a logo."), sign = picRow("sign", "Signature picture", "Sign on white paper and take a photo. The paper is taken away."), inputs = {};
  const F = (k, label, hint, o = {}) => ({ id: k, label, hint, type: "text", def: d.t[k], ...o }), onT = (v, k) => { d.t[k] = v[k]; if (k === "date") autoDate = v.date === today(); changed(); };
  let autoDate = d.t.date === today(); const f1 = fields([F("from", "Your name and address", "Printed at the top. The first line is larger.", { type: "area", rows: 3 }), F("date", "Date"), F("subject", "Subject")], onT), f2 = fields([F("close", "Closing words"), F("sname", "Your name"), F("spost", "Your post")], onT), grab = (b, ks) => b.box.querySelectorAll("input,textarea").forEach((i, n) => (inputs[ks[n]] = i)); grab(f1, ["from", "date", "subject"]); grab(f2, ["close", "sname", "spost"]);
  const body = (inputs.body = el("textarea", { id: "fl-body", rows: "10", oninput: () => { d.t.body = body.value; hush(); ink(); changed(); } })), back = el("div.fl-back", { "aria-hidden": "true" }), chips = el("div.fl-chips"), check = el("div.fl-check"), said0 = el("p.fl-said", { role: "status", hidden: true }), said1 = el("p.fl-said", { role: "status", hidden: true }); body.value = d.t.body; for (const k in inputs) { inputs[k].addEventListener("beforeinput", chipBack); }
  const start0 = el("select", { id: "fl-start", onchange: () => { const x = STARTS[start0.value]; if (!x) return; const was = { ...d.t }, put = (v) => { for (const k in v) if (k !== "date") inputs[k].value = d.t[k] = v[k]; f1.val.subject = d.t.subject; f2.val.close = d.t.close; ink(); changed(); }; put(x[1](R)); start0.value = ""; tell(said0, `${x[0]} is in place.`, () => { put(was); start0.focus(); }); } }, el("option", { value: "" }, "Choose"), Object.entries(STARTS).map(([k, v]) => el("option", { value: k }, v[0])));
  /** Says what was done right where it was done, so nothing is covered. */
  const tell = (n, t, undo) => { hush(); n.replaceChildren(t + " ", el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo")); n.hidden = false; }, hush = () => { said0.hidden = said1.hidden = true; };
  const s2 = el("section.step", {}, el("h2", {}, "2. The letter"), el("div.fld", {}, el("label", { for: "fl-start" }, "Start with", el("small", {}, "Ready words you can change")), start0), said0, logo.box, f1.box, el("label.ct-lab", { for: "fl-body" }, "Your letter"), chips, el("div.fl-ed", {}, back, body), said1, check);

  /* Preview */
  const stage = el("div.ct-paper.fl-paper", { tabindex: "0", role: "group" }), who = el("p.fl-who", { role: "status" }), prev = kb("Previous", () => step(-1)), next = kb("Next", () => step(1)), find = el("input", { type: "search", id: "fl-find", autocomplete: "off", placeholder: "Name, flat or amount", oninput: () => seek(0), onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); seek(e.shiftKey ? -1 : 1); } } }), found = el("p.small", { hidden: true, role: "status" }), long = el("div", {}), oneB = kb("Save only this letter", saveOne);
  const finder = el("div.fl-find", {}, el("label", { for: "fl-find" }, "Find a person"), el("div", {}, find, kb("Find next", () => seek(1)))), sideS = el("section.step.ct-side", {}, el("h2", {}, "Preview"), who, stage, el("p.acts.fl-nav", {}, prev, next, oneB), finder, found, long);

  /* 3. The end of the letter */
  const lookF = [{ id: "paper", label: "Paper", type: "select", options: Object.entries(PAPERS).map(([k, [t]]) => [k, t]) }, { id: "face", label: "Letters", type: "select", options: [["serif", "Formal"], ["sans", "Plain"]] }, { id: "size", label: "Size of the letters", type: "select", options: ["10", "11", "12", "13", "14", "16"].map((x) => [x, x + (x === "12" ? " (normal)" : "")]) }, { id: "bold", label: "Make the details from the list bold", type: "check" }, { id: "top", label: "Your name and logo", type: "select", options: [["center", "In the middle"], ["left", "On the left"], ["right", "On the right"]] }, { id: "sign", label: "Closing words and signature", type: "select", options: [["left", "On the left"], ["right", "On the right"]] }, { id: "room", label: "Empty space at the top, in mm", hint: "For paper that already has a printed letterhead.", type: "number", min: 0, max: 120 }, { id: "both", label: "I print on both sides of the paper", hint: "An empty page is added where needed, so each letter starts on a new sheet.", type: "check" }].map((o) => ({ ...o, def: d.look[o.id] }));
  const lk = fields(lookF, (v) => { Object.assign(d.look, v, { room: v.room || 0 }); changed(); }), wipeB = kb("Clear this letter", wipe), keepNote = el("p.small", {}, "Your letter stays in this browser until you clear it.");
  const s3 = el("section.step.ct-words", {}, el("h2", {}, "3. The end of the letter"), f2.box, sign.box, el("details.plus", {}, el("summary", {}, "More ways to adjust"), lk.box), el("div.ct-keep", {}, keepNote, wipeB));
  const warn = el("p.small.ct-unused", { hidden: true, role: "status" }), go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }), plate = el("div.plate.work.ct-work.fl-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), sideS, s3), el("section.step.run", {}, warn, el("p.acts", {}, go), m.box)); root.append(plate, res);

  /* Keeping the draft */
  const timers = {}; function soon(k, fn, ms) { clearTimeout(timers[k]); timers[k] = setTimeout(() => { timers[k] = 0; fn(); }, ms); }
  const bare = onlyOwn(KEY), asNew = (d) => JSON.stringify([d.t, d.look, d.lit, d.skip, d.pics, d.keepList]);
  let gone = false; function keep() {
    if (gone || bare(asNew(d) === asNew(fresh()))) return; const v = { t: d.t, today: autoDate, look: d.look, lit: d.lit, skip: d.skip, pics: Object.fromEntries(Object.entries(d.pics).filter(([, p]) => p).map(([k, p]) => [k, p.url])), ...(d.keepList && { list: d.list }) }, put = (x) => { try { localStorage.setItem(KEY, JSON.stringify(x)); return true; } catch { return false; } }, all = put(v), some = all || put({ ...v, pics: {} });
    keepNote.textContent = all ? `Your letter${d.keepList ? " and list stay" : " stays"} in this browser until you clear ${d.keepList ? "them" : "it"}.` : some ? "Your letter stays in this browser. The pictures were too large to keep." : "This browser does not keep your work. Finish before you close the page.";
  }
  addEventListener("pagehide", () => { if (timers.keep) keep(); });
  async function wipe() { if (!(await dialog("Clear this letter?", el("p", {}, "The letter, the list and the pictures are removed from this browser. Files you saved stay where they are."), [{ label: "Clear it", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; clearTimeout(timers.keep); timers.keep = 0; try { localStorage.removeItem(KEY); } catch { /* blocked */ } gone = true; busy(false); location.reload(); }

  /* Reading the list */
  async function openList(x) {
    m.set(0.3, "Reading the list…"); try {
      const o = await import("./office-in.js"), b = new Uint8Array(await x.file.arrayBuffer());
      if (b[0] === 0x50 && b[1] === 0x4b) { const w = await o.xlsx(b); try { const all = w.sheets.filter((s) => !s.hidden && !s.empty); if (!all.length) throw new UserError(`“${x.name}” has no names in it.`); const pick = all.find((s) => gridOf(s)[0]?.some((c) => NAMED.test(clean(c)) || FIRST.test(clean(c)))) || all[0], grids = all.map((q) => [q.name, gridOf(q)]); fill(gridOf(pick)); sheets = all.length > 1 ? { now: pick.name, all: grids } : null; } finally { w.free(); } }
      else if (/\.xls[xm]?$/i.test(x.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV, or copy the table and paste it."); else { const t = o.decode(b); if (!t.trim()) throw new UserError(`“${x.name}” is empty.`); sheets = null; if (/\t/.test(t) || !/"/.test(t)) { put(t.replace(/\r\n?/g, "\n").replace(/^\ufeff/, "").replace(/^\n+|\s+$/g, "")); } else fill(o.csvRows(t, "")); } m.done(); await read(); } catch (e) { m.fail(e); }
  }
  const put = (t) => { const was = d.list; d.list = box.value = t; box.scrollTop = 0; how0 = {}; whole = undefined; if (was.trim() && was !== t) toast("The new list took the place of the old one.", { label: "Undo", run: () => { d.list = box.value = was; sheets = null; read(); } }); }, fill = (rows) => put(rows.map((r) => r.map((c) => quoted(clean(c))).join("\t").replace(/\t+$/, "")).join("\n").replace(/^\n+|\n+$/g, ""));
  let seq = 0; async function read() {
    const me = ++seq, was = R.people[at], n0 = R.people.length, q = await ready(d.list, whole), r = await readList(q.text, { head: how0.head ?? q.head, name: how0.name ?? q.name }); if (me !== seq) return; if (r.people.length > MOST) { r.notes.push(`Only the first ${MOST.toLocaleString("en-IN")} people are used. Make the rest in a second go.`); r.people = r.people.slice(0, MOST); }
    if (!r.head) label(r); r.nameHead = r.head && r.all ? r.all.find(([i]) => i === r.ni)?.[1] : ""; const nk = key(r.nameHead || "name"); for (const p of r.people) p.nameKey = r.cols.some((c) => key(c.n) === nk) ? "name" : nk; src = q; R = r; await letters(); if (me !== seq) return;
    const again = was && n0 === R.people.length ? R.people.findIndex((p) => p.name === was.name && p.row === was.row) : -1; at = again >= 0 ? again : hardest(); busy(R.people.length || d.list.trim()); readNotes(); marks(); changed();
  }
  const letters = async () => { if (set && HINDI.test(d.list + Object.values(d.t).join())) await needHindi(false).catch(() => {}); };
  /** Opens on the person with the most missing, then on the longest details: that is where a letter goes wrong. */
  const hardest = () => { let b = 0, s = -1; R.people.forEach((p, i) => { const v = Object.values(p.v), k = v.filter((x) => EMPTY.test(x)).length * 1e4 + (p.name + v.join("")).length; if (k > s) { s = k; b = i; } }); return b; };
  /** The table as rows, and back again. Used to put a value in or take a line out. */
  async function rewrite(fn) { const { csvRows } = await import("./office-in.js"), sep = R.sep || "\t", rows = csvRows(src.text, sep), q = (c) => (c.includes(sep) || /["\n]/.test(c) ? `"${c.replace(/"/g, '""')}"` : c), was = d.list; if (rows.length < 2) return false; d.list = box.value = fn(rows).map((r) => r.map((c) => q(c || "")).join(sep)).join("\n"); await read(); return () => { d.list = box.value = was; read(); }; }
  async function takeOut(rows, what) { const back = await rewrite((v) => v.filter((_, i) => !rows.includes(i + 1))); if (back) toast(what, { label: "Undo", run: back }); box.focus(); }
  const note = (v, t, ...b) => v.push(el("div.note.ct-tip", {}, el("p", {}, t), b.filter(Boolean).length > 0 && el("p.acts", {}, b)));
  /** Shows a line of the pasted list by selecting it. */
  const showLine = (n) => { const l = box.value.split("\n"), a = l.slice(0, n - 1).join("\n").length + (n > 1 ? 1 : 0); box.focus(); box.setSelectionRange(a, a + (l[n - 1] || "").length); box.scrollTop = max(0, (n - 3) * parseFloat(getComputedStyle(box).lineHeight)); };
  const oddKey = () => src.odd.join() + "|" + d.list.length, oddOpen = () => src.odd.filter((r) => R.people.some((p) => p.row === r && !left.has(id(p)))), oddNote = () => `${lines(src.odd)} ${src.odd.length === 1 ? "has" : "have"} more parts than the other lines${R.head ? " and the headings" : ""}, so details may be in the wrong place. A comma inside an address or amount can do this.`;
  function readNotes() {
    const n = R.people.length, v = [], pk = [...dz.box.querySelectorAll(".btn")].find((b) => /^Choose/.test(b.textContent)); if (pk) { pk.classList.toggle("ghost", n > 0); pk.textContent = n ? "Choose another list" : "Choose a list"; }
    say(count, n ? `${n.toLocaleString("en-IN")} ${n === 1 ? "person" : "people"} read` : d.list.trim() ? "No names were found yet" : ""); say(also, n && R.cols.length ? `Also read: ${R.cols.map((c) => c.n).join(", ")}.` : n ? "Only names were read. Add columns such as Flat or Amount to use them in the letter." : "");
    if (sheets) note(v, `This file has ${sheets.all.length} sheets. The people are from “${sheets.now}”.`, ...sheets.all.filter(([k]) => k !== sheets.now).slice(0, 6).map(([k, rows]) => kb(`Use “${k}”`, () => { const s = sheets; fill(rows); sheets = { ...s, now: k }; read(); }))); R.notes.forEach((t) => note(v, t));
    if (src.example) note(v, `Is ${src.example} one amount? The commas in your list cut it in two.`, kb(`Yes, ${src.example} is one amount`, () => { whole = true; read(); }), kb("No, they are two details", () => { whole = false; read(); }));
    if (oddOpen().length && okOdd !== oddKey()) note(v, oddNote(), kb(src.odd.length === 1 ? "Show it" : "Show the first", () => showLine(src.odd[0])), kb("It is right as it is", () => { okOdd = oddKey(); readNotes(); changed(); }));
    const { groups, same } = repeats(R.people), k = groups.map((q) => q.map((p) => p.row)).join("|"); if (groups.length && k !== okTwice) { const other = groups.filter((q) => !q.some((p) => same.includes(p.row))); note(v, `${groups.length === 1 ? "1 name appears" : groups.length + " names appear"} more than once: ${groups.slice(0, 4).map((q) => `${q[0].name} (lines ${list(q.map((p) => p.row))})`).join(", ")}${groups.length > 4 ? " and more" : ""}. ${other.length === groups.length ? "Their other details differ, so each gets a letter." : "Keep both?"}`, kb(groups.length === 1 && groups[0].length === 2 ? "Keep both" : "Keep all", () => { okTwice = k; readNotes(); box.focus(); }), same.length > 0 && kb(same.length === 1 ? "Take out the repeat" : `Take out ${same.length} repeats`, () => takeOut(same, same.length === 1 ? "1 repeat taken out." : `${same.length} repeats taken out.`))); }
    if (set) { const bad = R.people.filter((p) => lacks(p.name + Object.values(p.v).join("")).length); if (bad.length) note(v, `This device has no letters for some details of ${list(bad.map((p) => p.name))}, so they would print as empty boxes. Try another phone or computer.`); }
    notes.replaceChildren(...v); how.hidden = !(n && (R.multi || R.head)); if (!how.hidden) { const h = fields([{ id: "ni", label: "The names are in", type: "select", def: String(R.ni), options: R.all.map(([i, t]) => [String(i), t]) }, { id: "head", label: "The first line is headings, not a person", type: "check", def: !!R.head }], (q, k) => { how0 = k === "head" ? { head: q.head } : { ...how0, head: !!R.head, name: +q.ni }; read(); }), had = how.contains(document.activeElement) ? document.activeElement.type : ""; how.replaceChildren(how.firstChild, h.box); if (had) h.box.querySelector(had === "checkbox" ? "input" : "select")?.focus(); }
  }

  /* The letter box: details show as labelled chips, drawn behind the text */
  const known = (k) => k === "name" || (R.nameHead && k === key(R.nameHead)) || R.cols.some((c) => key(c.n) === k);
  function ink() { back.replaceChildren(...body.value.split(/(\[[^[\]\n]{1,200}\])/).map((t, i) => (i % 2 ? el("mark" + (R.people.length && !known(key(t.slice(1, -1))) && !d.lit.includes(key(t.slice(1, -1))) ? ".bad" : ""), {}, t) : t)), "\n"); body.style.height = "auto"; body.style.height = body.scrollHeight + 4 + "px"; }
  /** Backspace right after a chip takes the whole chip. */
  function chipBack(e) { if (e.inputType !== "deleteContentBackward") return; const i = e.target, a = i.selectionStart; if (a !== i.selectionEnd || i.value[a - 1] !== "]") return; const p = /\[[^[\]\n]{1,200}\]$/.exec(i.value.slice(0, a)); if (!p || !known(key(p[0].slice(1, -1)))) return; e.preventDefault(); i.setSelectionRange(p.index, a); type(i, ""); }
  /** Typed through the browser, so its own Undo still works. */
  const type = (i, t) => { i.focus(); if (!document.execCommand(t ? "insertText" : "delete", false, t)) { i.setRangeText(t, i.selectionStart, i.selectionEnd, "end"); i.dispatchEvent(new Event("input", { bubbles: true })); } };
  function marks() { const v = ["Name", ...R.cols.map((c) => c.n)]; chips.replaceChildren(el("p.small", {}, R.cols.length ? "Press a detail to put it where the cursor is. Each person gets their own." : "Press Name to put it where the cursor is. Paste a table with more columns to get more buttons."), el("p.acts", {}, v.map((n) => kb(n, () => insert(n), { "aria-label": `Put ${n} into the letter`, onmousedown: (e) => e.preventDefault() })))); ink(); }
  let seen = false; body.addEventListener("focus", () => (seen = true)); /** Goes into the field that has the cursor. From the keyboard, where the button has it, that is always the letter. */
  function insert(n) { const i = Object.values(inputs).find((x) => x === document.activeElement) || body; if (i === body && !seen) body.setSelectionRange(body.value.length, body.value.length); const a = i.selectionStart ?? i.value.length, b = i.selectionEnd ?? a, p = i.value.slice(0, a), q = i.value.slice(b); type(i, (p && !/[\s(“"'\/-]$/.test(p) ? " " : "") + `[${n}]` + (q && !/^[\s.,;:!?)”"'\/।-]/.test(q) ? " " : "")); }

  /* What has to be answered before anything is made */
  const uses = () => [...new Set(PLACES.flatMap((k) => tokensIn(d.t[k])))], title = (k) => R.cols.find((c) => key(c.n) === k)?.n || k;
  const swap = (k, n) => { for (const f of PLACES) { const v = d.t[f].replace(TOKEN, (m, x) => (key(x) === k ? `[${n}]` : m)); if (v !== d.t[f]) inputs[f].value = d.t[f] = v; } ink(); changed(); };
  function issues() {
    const v = [], ps = active(); if (!R.people.length) return v; if (src.example) v.push({ k: "cut", say: `Is ${src.example} one amount or two details?` }); const o = oddOpen(); if (o.length && okOdd !== oddKey()) v.push({ k: "odd", say: `${lines(o)} may have details in the wrong place.`, people: ps.filter((p) => o.includes(p.row)) });
    for (const k of uses()) { if (!known(k)) { if (!d.lit.includes(k)) v.push({ k: "no", c: k, say: `Your list has no “${k}”.` }); continue; } const e = ps.filter((p) => EMPTY.test(valueOf(p, k))); if (e.length && !(d.skip.includes(k) && alone(d, k))) v.push({ k: "gap", c: k, people: e, say: `${e.length === 1 ? "1 person has" : `${e.length} people have`} no ${low(title(k))}.` }); }
    const b = blanks(d.t.body), c = b.map((q) => q.n).join(); if (b.length && c !== okBlank) { const t = list(b.map((q, i) => (i && /^\p{Lu}\p{Ll}/u.test(q.n) ? q.n.toLowerCase() : q.n))); v.push({ k: "blank", c, at: b[0].end, one: b.length === 1, say: `${t} ${b.length === 1 ? "is" : "are"} still empty.` }); } return v;
  }
  const leave = (ps) => { for (const p of ps) left.add(id(p)); if (left.has(id(R.people[at] || { v: {} }))) step(1, true); readNotes(); changed(); };
  /** Boxes to type what is missing, straight into the list. */
  function gapBox(x) {
    const some = x.people.slice(0, 30), ci = R.cols.find((c) => key(c.n) === x.c)?.i, rest = active().map((p) => valueOf(p, x.c)).filter((t) => t && !EMPTY.test(t)), like = manner(rest), is = some.map((p) => el("input", { type: "text", autocomplete: "off", id: "fl-g" + p.row, placeholder: like ? "Such as " + rest.find((t) => PRICE.test(clean(t))) : "", oninput: (e) => hint(e.target), onfocus: () => { at = R.people.indexOf(p); touch(); } }));
    const tips = new Map(is.map((i) => [i, el("p.fl-like", { hidden: true })])), hint = (i) => { const w = like?.(i.value), n = tips.get(i); n.hidden = !w; n.replaceChildren(...(w ? [kb(`Use ${w}, like the others?`, () => { i.value = w; hint(i); i.focus(); })] : [])); };
    const use = async () => { const got = is.map((i, n) => [some[n].row, clean(i.value)]).filter((q) => q[1]); if (!got.length) return is[0].focus(); const back = await rewrite((rows) => { for (const [r, t] of got) { while (rows[r - 1].length <= ci) rows[r - 1].push(""); rows[r - 1][ci] = t; } return rows; }); if (back) { const one = got.length === 1 && some.find((p) => p.row === got[0][0]); tell(said1, one ? `${title(x.c)} added for ${one.name}.` : `${got.length} details put into the list.`, back); } (check.querySelector("input,button") || go).focus(); };
    return el("form.fl-gaps", { onsubmit: (e) => { e.preventDefault(); use(); } }, some.map((p, n) => el("div.fld", {}, el("label", { for: is[n].id }, p.name, sub(p) && !EMPTY.test(sub(p)) && el("small", {}, sub(p))), is[n], tips.get(is[n]))), x.people.length > 30 && el("p.small", {}, `The first 30 are shown. ${x.people.length - 30} more follow after these.`), el("p.acts", {}, el("button.btn.small", { type: "submit" }, some.length === 1 ? "Put it into the list" : "Put these into the list")));
  }
  const fillIn = (x) => { if (!/\s/.test(body.value[x.at - 1])) { body.setRangeText(" ", x.at, x.at); d.t.body = body.value; ink(); changed(); x.at++; } body.focus(); body.setSelectionRange(x.at, x.at); body.scrollIntoView({ block: "center" }); };
  let shown = ""; function problems(force) {
    const v = [], all = issues(), n = active().length, sig = JSON.stringify([all.map((x) => [x.k, x.c, x.people?.map(id)]), open, left.size, R.cols, d.skip]); say(warn, !R.people.length ? "" : all.length ? all[0].say + (all.length > 1 ? ` ${plural(all.length - 1, "more question")} after that.` : "") : left.size && n < R.people.length ? `${R.people.length - n} left out.` : ""); if (sig === shown && !force) return; shown = sig;
    for (const x of all) {
      if (x.k === "no") note(v, `Your list has no “${x.c}”, so [${x.c}] cannot be filled in.`, ...R.cols.filter((c) => !uses().includes(key(c.n))).slice(0, 3).map((c) => kb(`Use ${c.n} instead`, () => swap(x.c, c.n))), kb(`Print [${x.c}] as it is`, () => { d.lit.push(x.c); ink(); changed(); }));
      if (x.k === "blank") note(v, x.say, button(x.one ? "Fill it in" : "Fill them in", () => fillIn(x), ".small"), kb(x.one ? "Print it empty" : "Print them empty", () => { okBlank = x.c; changed(); go.focus(); }));
      if (x.k === "gap") { note(v, `${x.say.slice(0, -1)}: ${list(x.people.map((p) => p.name))}.`, kb(open === x.c ? (x.people.length === 1 ? "Hide this" : "Hide them") : x.people.length === 1 ? "Type it in" : "Show them", () => { open = open === x.c ? "" : x.c; at = R.people.indexOf(x.people[0]); touch(); problems(true); if (open) check.querySelector("form input")?.focus(); }, { "aria-expanded": String(open === x.c) }), kb(x.people.length === 1 ? "Leave out this person" : `Leave out these ${x.people.length}`, () => leave(x.people)), alone(d, x.c) && kb("Leave out only that line", () => { d.skip.push(x.c); changed(); })); if (open === x.c && R.cols.some((c) => key(c.n) === x.c)) v.at(-1).append(gapBox(x)); }
    }
    const gone = R.people.filter((p) => left.has(id(p))); if (gone.length) note(v, `${gone.length === 1 ? "1 person gets" : gone.length + " people get"} no letter: ${list(gone.map((p) => p.name))}.`, kb(gone.length === 1 ? "Put this person back" : "Put them back", () => { left.clear(); readNotes(); changed(); }));
    for (const k of d.skip) if (uses().includes(k) && alone(d, k) && active().some((p) => EMPTY.test(valueOf(p, k) ?? "x"))) note(v, `The line with ${low(title(k))} is left out where it is empty.`, kb("Ask me again", () => { d.skip = d.skip.filter((x) => x !== k); changed(); })); check.replaceChildren(...v);
  }

  /* Pictures */
  function picRow(k, label, hint) {
    const inp = el("input.vh", { type: "file", accept: "image/*,.heic,.heif", tabindex: "-1", "aria-hidden": "true" }), b = kb("Choose a picture", () => inp.click(), { "aria-label": label + ": choose a picture" }), x = kb("Take it off", () => { delete d.pics[k]; show(); changed(); b.focus(); }, { "aria-label": label + ": take it off" }), im = el("img", { alt: "" }), err = el("p.bad", { role: "alert", hidden: true }), show = () => { const p = d.pics[k]; x.hidden = im.hidden = !p; if (p) im.src = p.url; b.textContent = p ? "Choose another" : "Choose a picture"; };
    const take = async (q) => { say(err); try { let c = shot(await loadImage(q), k === "logo" ? 1600 : 1000); if (k === "sign") c = shot(lift(c), 600); let url = c.toDataURL("image/png"); if (k === "logo" && url.length > 3e5) { const a = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; let solid = true; for (let i = 3; i < a.length; i += 4) if (a[i] < 255) { solid = false; break; } if (solid) { const j = c.toDataURL("image/jpeg", 0.92); if (j.length < url.length) url = j; } } d.pics[k] = { ...picOf(c), url }; show(); changed(); } catch (e) { say(err, e instanceof UserError ? e.message : `“${q.name}” could not be opened. Choose another picture.`); } };
    inp.onchange = () => { const q = inp.files[0]; inp.value = ""; if (q) take(q); }; return { show, take, box: el("div.fld.ct-pic", {}, el("div", {}, el("b", {}, label), hint && el("small", {}, hint)), el("div.ct-pic-b", {}, im, b, x, inp), err) };
  }

  /* Showing */
  function step(n, quiet) { const c = R.people.length; if (!c) return; for (let i = 0; i < c; i++) { at = (at + n + c) % c; if (!left.has(id(R.people[at]))) break; } if (!quiet) { say(found); stage.scrollTop = 0; } touch(); }
  function seek(dir) { const q = key(find.value), hits = q ? R.people.map((p, i) => [p, i]).filter(([p]) => key([p.name, ...Object.values(p.v)].join(" ")).includes(q)).map(([, i]) => i) : []; if (!q) return say(found); if (!hits.length) return say(found, "Nobody in the list matches that."); const now = hits.indexOf(at), k = now < 0 || !dir ? (dir || now < 0 ? 0 : now) : (now + dir + hits.length) % hits.length; at = hits[k]; stage.scrollTop = 0; touch(); say(found, hits.length === 1 ? "1 match" : `Match ${k + 1} of ${hits.length}`); }
  function changed() { problems(); touch(); if (set) { soon("keep", keep, 500); counts = null; soon("pages", countPages, 350); } }
  function touch() { if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working) m.done(); cancelAnimationFrame(raf); raf = requestAnimationFrame(async () => { await letters(); show(); }); }
  function show() {
    const n = R.people.length, k = active().length, p = R.people[at] || null; go.disabled = working || !set || !k; go.textContent = !n ? "Paste the people first" : !k ? "Everyone is left out" : `Make ${plural(k, "letter")}`; oneB.hidden = !n; prev.disabled = next.disabled = n < 2; finder.hidden = n < 2; if (n < 2) say(found);
    say(who, !n ? "This is a sample. Paste your list to see real letters." : `${at + 1} of ${n.toLocaleString("en-IN")}: ${nameOf(p)}${left.has(id(p)) ? ", left out" : ""}`); if (!set) return;
    const { pages } = layout(d, p, true), [W, H] = paperSize(d.look.paper), w = stage.clientWidth - 24, k0 = w / W; if (!(k0 > 0)) return; const r = min(3, max(1.5, devicePixelRatio || 1)) * k0;
    while (stage.children.length > pages.length) stage.lastChild.remove(); pages.forEach((items, i) => { const c = stage.children[i] || stage.appendChild(el("canvas", { role: "img" })); c.width = round(W * r); c.height = round(H * r); c.style.width = W * k0 + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, d, r); c.setAttribute("aria-label", `Letter for ${p ? p.name : "a sample person"}, page ${i + 1} of ${pages.length}`); }); stage.setAttribute("aria-label", `Preview, ${plural(pages.length, "page")}. Scroll to see all of it.`);
  }
  let wide0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; show(); ink(); } }).observe(stage);
  /** How many pages each letter takes. Done a little at a time, so typing stays quick. */
  let turn = 0; async function countPages() {
    const me = ++turn, ps = active(), v = []; await letters(); let t = Date.now(); for (const p of ps) { v.push(layout(d, p, true).pages.length); if (Date.now() - t > 30) { await tick(); if (me !== turn) return; t = Date.now(); } } if (me !== turn) return; counts = v; const over = ps.filter((_, i) => v[i] > 1), most = max(0, ...v), b = [];
    if (over.length && okLong !== most + "|" + over.length) { const each = over.length === ps.length; let fit = 0; for (const z of [+d.look.size - 1, +d.look.size - 2]) if (z >= 10 && !fit && over.every((p) => layout({ ...d, look: { ...d.look, size: z } }, p, true).pages.length === 1)) fit = z; note(b, each ? `Each letter runs to ${new Set(v).size > 1 ? "2 pages or more" : `${most} pages`}.` : `This runs to ${most > 2 ? "2 pages or more" : "2 pages"} for ${over.length === 1 ? "1 person" : `${over.length} people`}.`, !each && kb(over.length === 1 ? "Show the letter" : "Show the first", () => { at = R.people.indexOf(over[0]); touch(); }), fit > 0 && kb(`Fit on one page with letters of size ${fit}`, () => lk.set("size", String(fit)))); } long.replaceChildren(...b);
  }

  /* Making the files */
  const base = () => safe(clean(d.t.subject.replace(TOKEN, "")).replace(/[\s,:\-–]+(for|of|to|का|के|की)?$/i, "") || "Letters", "letters");
  const names0 = (ps) => ps.map((p, i) => `${String(i + 1).padStart(max(2, String(ps.length).length), "0")} ${safe(p.name, "letter")}.pdf`), heading = (p) => "Letter - " + p.name, PL = (title, [W, H] = paperSize(d.look.paper)) => ({ W, H, fixed: [], each: (q) => q.items, title });
  async function work(fn) { if (working) return; working = true; plate.inert = true; go.disabled = true; let e, r; m.set(0.05, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); try { await letters(); r = await fn(); } catch (err) { e = err; } working = false; plate.inert = false; show(); if (e) { m.fail(e); go.focus(); } else m.done(); return r; }
  /** Asks about the first open question. True once nothing is left to ask. */
  async function settle() {
    for (;;) {
      const x = issues()[0]; if (!x) return true; const k = x.people?.length, goTo = (n) => { n?.scrollIntoView({ block: "center" }); (n?.matches("button,input") ? n : n?.querySelector("button"))?.focus({ preventScroll: true }); };
      const a = await dialog(x.say, el("p", {}, x.k === "gap" ? `${list(x.people.map(nameOf))}. A letter is never printed with an empty place in it.` : x.k === "blank" ? "Fill in the letter first, or print the empty lines and write on them by hand." : x.k === "no" ? `[${x.c}] would be printed just like that in every letter.` : x.k === "odd" ? "Look at the list first, or leave these lines out." : "Your list has commas that can be read in two ways."), [{ label: x.k === "gap" ? (k === 1 ? "Type it in" : "Show them") : x.k === "blank" ? (x.one ? "Fill it in" : "Fill them in") : "Show me", value: () => "show" }, k > 0 && { label: k === 1 ? "Leave out this person" : `Leave out these ${k}`, ghost: true, value: () => "leave" }, x.k === "blank" && { label: x.one ? "Print it empty" : "Print them empty", ghost: true, value: () => "blank" }, { label: "Go back", ghost: true, value: () => null }].filter(Boolean));
      if (a === "blank") { okBlank = x.c; changed(); continue; } if (a === "show" && x.k === "blank") { fillIn(x); return false; }
      if (a === "leave") { leave(x.people); if (!active().length) return false; continue; } if (a === "show") { if (x.k === "gap") { open = x.c; at = R.people.indexOf(x.people[0]); problems(true); touch(); goTo(check.querySelector("form input") || check.querySelector(".note")); } else goTo(x.k === "no" ? check.querySelector(".note") : [...notes.children].find((q) => /one amount|more parts/.test(q.textContent))); } return false;
    }
  }
  async function saveOne() { const p = R.people[at]; if (!p) return; const bad = issues().some((x) => x.k !== "gap" ? x.k !== "odd" || x.people.includes(p) : x.people.includes(p)) || uses().some((k) => known(k) && EMPTY.test(valueOf(p, k)) && !(d.skip.includes(k) && alone(d, k))); if (bad && !(left.has(id(p)) ? (toast("This person has a detail missing. Put them back and fill it in first."), false) : (await settle()) && !left.has(id(p)))) return; const r = await work(() => makePdf(d, PL(heading(p)), layout(d, p).pages.map((items) => ({ name: p.name, items })), new Map())); if (r) { download(new Blob([r], { type: "application/pdf" }), safe(p.name, "letter") + " letter.pdf"); toast(`The letter for ${p.name} is saved.`); oneB.focus(); } }
  async function run() {
    hush(); clearTimeout(timers.read); await read(); if (go.disabled && !active().length) return; if (!(await settle())) return; const ps = active(), n = ps.length; if (!n) return;
    const snap = { ...d, t: { ...d.t }, look: { ...d.look }, pics: { ...d.pics }, lit: [...d.lit], skip: [...d.skip] }, file = base(), per = [], shared = new Map();
    const r = await work(async () => { const all = []; let t = Date.now(); for (const [i, p] of ps.entries()) { const { pages } = layout(snap, p); per.push(pages.length); all.push(...pages.map((items) => ({ name: p.name, items }))); if (snap.look.both && pages.length % 2 && i < n - 1) all.push({ name: p.name, items: [] }); if (Date.now() - t > 60) { m.set((i / n) * 0.3, `Writing letter ${i + 1} of ${n}`); await tick(); t = Date.now(); } } const N = all.length; return { b: await makePdf(snap, PL(n === 1 ? heading(ps[0]) : clean(snap.t.subject.replace(TOKEN, "")) || "Letters"), all, shared, (i) => m.set(0.3 + (0.7 * i) / N, `Page ${i} of ${N}`)), N }; }); if (!r) return;
    const told = el("p.small", { role: "status" }), z = button(n === 1 ? "Save as a ZIP" : `Save ${n} files in a ZIP`, async () => {
      z.disabled = true; try { const outs = [], nm = names0(ps); let t = Date.now(); for (const [i, p] of ps.entries()) { outs.push(out(nm[i], await makePdf(snap, PL(heading(p)), layout(snap, p).pages.map((items) => ({ name: p.name, items })), shared))); if (Date.now() - t > 80) { told.textContent = `Letter ${i + 1} of ${n}`; await tick(); t = Date.now(); } } const q = await zipAll(outs, file + ".zip"); download(q.blob, q.name); told.textContent = `Saved: ${plural(n, "file")}, such as “${nm[0]}”.`; } catch (e) { m.fail(e); told.textContent = "The ZIP could not be made on this device. Use the PDF instead."; } z.disabled = false;
    }, ".ghost"), more = per.filter((x) => x > 1).length, blank = r.N - per.reduce((a, x) => a + x, 0), out0 = R.people.length - n;
    results(res, [out(file + ".pdf", r.b)], { note: `${plural(n, "letter")} on ${plural(r.N, "page")}.${more ? ` ${more === n ? "Each has" : more === 1 ? "1 letter has" : more + " letters have"} more than one page.` : ""}${blank ? ` ${plural(blank, "empty page")} added, so each letter starts on a new sheet.` : ""}${out0 ? ` ${out0 === 1 ? "1 person was" : out0 + " people were"} left out.` : ""}`, html: el("p.note", {}, el("b", {}, `Print on ${PAPERS[snap.look.paper][0]}, at actual size.`), snap.look.both ? " Choose both sides, flip on the long edge." : more ? " Print on one side, or tick “I print on both sides” above and make them again." : " Print one page first to check it.") });
    if (n > 1) res.querySelector(".acts").after(el("div.ct-zip", {}, el("div", {}, el("b", {}, "Sending them one by one?"), el("p.small", {}, "Get a file for each person, with the name in the file name."), told), z)); const head = res.querySelector(".verdict"); head.tabIndex = -1; head.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  marks(); show(); (async () => {
    await start(); for (const k of ["logo", "sign"]) if (/^data:image\/(png|jpeg)/.test(d.urls[k] || "")) try { d.pics[k] = { ...picOf(shot(await loadImage(d.urls[k]), 1600)), url: d.urls[k] }; } catch { /* a damaged picture is dropped */ } logo.show(); sign.show(); set = true; await read(); root.dataset.letters = "1";
  })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  /** From the desk: a list fills the table, a picture becomes the letterhead. */
  return { take(fs) { for (const x of [...fs]) if (/\.(csv|tsv|txt|xls[xm]?)$/i.test(x.name)) dz.take([x]); else if (x.type.startsWith("image/")) logo.take(x); else toast("Only a list or a picture can be opened here."); } };
}
export { layout, wrap, EMPTY, TOKEN, tokensIn };
export default { "form-letters": { mount } };
