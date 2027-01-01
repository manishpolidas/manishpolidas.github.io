// Household papers index: which paper, whose, where it is kept, the last 4 of its number and when it ends. One page is printed for the inside of the cupboard.
// Kept in localStorage under pb-papers, on this device only. A long number is cut to its last 4 in every box before it reaches the list, so the full one is never stored, backed up or printed.
// Days are counted as calendar days, never as hours, so a time zone cannot move a date. Pages are drawn by the code of Certificates for a class (cert.js).
import { el, out, download, inIndia, plural, PAPERS, paperHere, paperOf, paperSize, UserError } from "./core.js";
import { field, meter, results, busy, dialog } from "./ui.js";
import { button, choice, paperPick } from "./kit.js";
import { FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, paint, makePdf, safe } from "./cert.js";
import { dayWay } from "./langs.js";

const KEY = "pb-papers", MOST = 500, SOON = 90, LONG = { n: 80, w: 60, p: 120, o: 80 }, { min, max, round, floor } = Math, IN = inIndia(), SUG = [...(IN ? ["Aadhaar", "PAN"] : ["National ID", "Birth certificate"]), "Passport", "Car insurance", "House papers"];
/** A paper: id, n name, w whose, p place, l last 4, e end date as 2027-03-14 or "", q an end date that could not be read, o who has taken it, s since when, c what the last calendar file said about it (see calendar.js), which is not typed by anyone. */
const EMPTY = () => ({ papers: [], sug: [...SUG], by: "p", lang: "en", big: false, paper: paperHere(), title: "", back: 0, rem: "30.7.0", days: true }), TEXT = ["n", "w", "p", "l", "e", "q", "o", "s"], fresh = () => ({ id: Date.now().toString(36) + Math.random().toString(36).slice(2, 8), n: "", w: "", p: "", l: "", e: "", q: "", o: "", s: "", c: "" });
/** c is "times changed|end date|reminder days with an entry|what was typed|the whole entry". The last two are only fingerprints. */
const CAL = /^(\d{1,9})\|(\d{4}-\d\d-\d\d)\|([\d.]*)\|(\w+)\|(\w+)$/, seqOf = (c) => +(CAL.exec(c || "")?.[1] ?? -1);

/* ---------- Numbers: only the last 4 ---------- */
const last4 = (s) => [...String(s).normalize("NFKC").replace(/[^\p{L}\p{Nd}]/gu, "")].slice(-4).join("").toUpperCase(), count = (s) => (s.match(/\p{Nd}/gu) || []).length, ascii = (s) => s.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966);
/** Any other box: a run of 9 or more digits, a code with 7 or more, or the shape of a PAN becomes its last 4. Dates and years stay. found gets each last 4. */
function hide(s, found) {
  const to = (m) => { const l = last4(m); found?.push(l); return l; };
  return String(s).replace(/\p{Nd}(?:[\s.,_/\\|:*\-\u2010-\u2015]{0,3}\p{Nd}){8,}/gu, (m) => (count(ascii(m).replace(/(?<!\d)\d{1,2}[-/. ]\d{1,2}[-/. ](?:19|20)\d\d(?!\d)/g, "").replace(/(?<!\d)(?:19|20)\d\d(?:[-–/]\d\d)?(?!\d)/g, "")) < 4 ? m : to(m)))
    .replace(/[\p{L}\p{Nd}]{7,}/gu, (m) => (count(m) > 6 ? to(m) : m)).replace(/(?<![\p{L}\p{Nd}])[a-z]{5}[\s-]?\d{4}[\s-]?[a-z](?![\p{L}\p{Nd}])/giu, to);
}

/* ---------- Dates: day, month, year ---------- */
const MON = "January February March April May June July August September October November December".split(" "), MONH = "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split(" "), p2 = (n) => String(n).padStart(2, "0");
const today = () => { const n = new Date(); return `${n.getFullYear()}-${p2(n.getMonth() + 1)}-${p2(n.getDate())}`; }, dim = (y, m) => new Date(Date.UTC(y, m, 0)).getUTCDate(), split = (s) => s.split("-").map(Number);
const real = (s) => { if (!/^\d{4}-\d\d-\d\d$/.test(s)) return false; const [y, m, d] = split(s); return m > 0 && m < 13 && d > 0 && d <= dim(y, m); };
/** Calendar days from one date to another. */
const days = (a, b) => { const n = (s) => { const [y, m, d] = split(s); return Date.UTC(y, m - 1, d); }; return round((n(b) - n(a)) / 864e5); };
// nice: one way for everyone, for the calendar file. shownDay: for reading, "March 14, 2027" where that is usual.
const nice = (s, hi) => { const [y, m, d] = split(s); return `${d} ${(hi ? MONH : MON)[m - 1]} ${y}`; }, shownDay = (s, hi) => { const [y, m, d] = split(s); return !hi && dayWay === "en-US" ? `${MON[m - 1]} ${d}, ${y}` : nice(s, hi); }, dmy = (s) => s.split("-").reverse().join("-");
const monthOf = (w) => { w = w.toLowerCase(); if (w === "sept") return 9; const i = w.length > 2 ? MON.findIndex((x) => x.toLowerCase().startsWith(w)) : -1, f = (x) => x.normalize("NFD").replace(/़/g, "").replace(/ँ/g, "ं"); return (i < 0 ? MONH.findIndex((x) => f(x) === f(w)) : i) + 1; };
/** What was typed -> {v: "2027-03-14"}, {} when empty, or {bad: why}. Nothing is swapped or guessed. */
function readDate(t) {
  const s = ascii(clean(t)); if (!s) return {}; let m, y, mo, d;
  if ((m = /^(\d{4})[-/.](\d{1,2})[-/.](\d{1,2})$/.exec(s))) [, y, mo, d] = m; else if ((m = /^(\d\d)(\d\d)(\d{4})$/.exec(s) || /^(\d{1,2})[\s\-/.,]+(\d{1,2})[\s\-/.,]+(\d{2,4})$/.exec(s))) [, d, mo, y] = m;
  else if ((m = /^(\d{1,2})(?:st|nd|rd|th)?[\s\-/.,]*([\p{L}\p{M}]+)[\s\-/.,]*(\d{2,4})$/iu.exec(s))) { [, d, mo, y] = m; mo = monthOf(mo); if (!mo) return { bad: `“${m[2]}” is not a month this page knows. Type it as a number.` }; } else return { bad: "Type the day, month and year, such as 14-03-2027." };
  if (y.length !== 4) return { bad: "Type the year with four digits, such as 2027." }; [y, mo, d] = [+y, +mo, +d]; if (mo < 1 || mo > 12) return { bad: `There is no month ${mo}. Type the day first, then the month.` };
  if (y < 1950 || y > 2150) return { bad: "Check the year." }; const n = dim(y, mo); if (d < 1 || d > n) return { bad: `${MON[mo - 1]} ${y} has ${n} days. Check the day.` }; return { v: `${y}-${p2(mo)}-${p2(d)}` };
}
/** -> {n: days left, t: in words, k: "gone", "soon" or ""} */
function left(e, t = today()) { const n = days(t, e); return { n, k: n < 0 ? "gone" : n <= SOON ? "soon" : "", t: n === 0 ? "ends today" : n === 1 ? "ends tomorrow" : n > 0 ? `in ${plural(n, "day")}` : n === -1 ? "ended yesterday" : `ended ${plural(-n, "day")} ago` }; }

/* ---------- Text on paper ---------- */
const runs = (f, t) => { if (RTL.test(t)) return [t]; const v = []; let ok; for (const x of t.split(/( )/)) { if (!x) continue; const p = plain(f, x); if (v.length && (x === " " || p === ok)) v[v.length - 1] += x; else { v.push(x); ok = p; } } return v; };
const long = (f, t) => runs(f, t).reduce((a, x) => a + wide(f, x), 0), write = (f, t, z, x, y, c) => runs(f, t).map((s) => { const i = { t: s, f, z, ls: 0, x, y, c }; x += wide(f, s) * z; return i; });
/** Lines no wider than w at size 1. A word is broken only when it cannot fit alone: .cut */
function wrap(f, t, w) {
  const v = []; let l = ""; for (let x of t.split(" ").filter(Boolean)) { const j = l ? l + " " + x : x; if (long(f, j) <= w) { l = j; continue; } if (l) v.push(l); while (long(f, x) > w) { const c = cut(x); let n = c.length - 1; if (n < 1) break; while (n > 1 && long(f, c.slice(0, n).join("")) > w) n--; v.push(c.slice(0, n).join("")); x = c.slice(n).join(""); v.cut = true; } l = x; } if (l) v.push(l); return v;
}
const tone = (t) => (TALL.test(t) ? { a: 1.02, d: 0.46, lh: 1.5 } : { a: 0.78, d: 0.24, lh: 1.2 }), rect = (x, y, w, h) => [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]];
/** Lines of one text as a block: {h, put(x, y)} */
const block = (f, t, z, w, c, o = tone(t)) => { const ls = wrap(f, t, w / z); return { cut: ls.cut, n: ls.length, h: ls.length ? z * (o.a + o.d + o.lh * (ls.length - 1)) : 0, put: (x, y) => ls.flatMap((l, i) => write(f, l, z, x, y + z * (o.a + o.lh * i), c)) }; };

/* ---------- The page for the cupboard ---------- */
const SAY = {
  en: { head: "Where our papers are", on: (d) => `Printed on ${d}`, n: "Paper", w: "Whose", p: "Kept in", l: "Number ends in", e: "Ends on", none: { p: "Place not written", w: "Person not written" }, ended: (d) => `Ended ${d}`, out: (o, s) => `Not here now: ${o || "taken out"}${s ? `, since ${s}` : ""}`, keep: "Keep this inside the cupboard. It tells people where your papers are.", more: "continued" },
  hi: { head: "हमारे काग़ज़ कहाँ रखे हैं", on: (d) => `छपने की तारीख: ${d}`, n: "काग़ज़", w: "किसका", p: "कहाँ रखा है", l: "आख़िरी 4 अंक", e: "कब तक", none: { p: "जगह नहीं लिखी", w: "नाम नहीं लिखा" }, ended: (d) => `${d} को ख़त्म`, out: (o, s) => `अभी यहाँ नहीं है: ${o || "किसी ने लिया है"}${s ? `, ${s} से` : ""}`, keep: "इसे अलमारी के अंदर रखें। इसमें लिखा है कि आपके काग़ज़ कहाँ हैं।", more: "जारी" },
};
const flat = (s) => clean(s).toLocaleLowerCase("en"), shown = (d) => d.papers.filter((r) => clean(r.n));
/** [{name, list}] in the order in which places or people first came up. Those without one are last. */
function groups(list, by) { const m = new Map(), k = by === "w" ? "w" : "p"; for (const r of list) { const f = flat(r[k]); if (!m.has(f)) m.set(f, { name: clean(r[k]), list: [] }); m.get(f).list.push(r); } const v = [...m.values()]; return [...v.filter((g) => g.name), ...v.filter((g) => !g.name)]; }
const INK = "#1B1B1B", SUB = "#4A4F63", BAND = "#E3E8FA", LINE = "#B4BBD3", LEAST = 11.5, BIG = 20, M = 40;
/** -> {pages: [items], z}. The largest letters that need no more sheets than the smallest readable ones do. */
function layout(d, t = today()) {
  const S = SAY[d.lang] || SAY.en, hi = d.lang === "hi", [W, H] = paperSize(d.paper), w = W - 2 * M, R = FONT.helv, B = FONT.helvB, by = d.by === "w" ? "w" : "p", other = by === "w" ? "p" : "w", list = shown(d), gs = groups(list, by), title = clean(d.title) || S.head;
  const val = (r, k) => (k === "e" ? (r.e ? (r.e < t ? S.ended(shownDay(r.e, hi)) : shownDay(r.e, hi)) : "") : k === "l" ? r.l : clean(r[k])), cols = ["n", ...[other, "l", "e"].filter((k) => list.some((r) => val(r, k)))], fontOf = (k) => (k === "n" || k === "l" ? B : R), nat = Object.fromEntries(cols.map((k) => [k, max(...list.map((r) => long(fontOf(k), val(r, k))), k === "l" || k === "e" ? 4 : 0)]));
  let head; for (let z = 30; ; z -= 1.5) { head = block(B, title, z, w, INK); if ((head.n < 3 && !head.cut) || z < 15) break; } const on = block(R, S.on(shownDay(t, hi)), 11, w, SUB), foot = block(R, S.keep, 10.5, w - 50, SUB);
  const at = (z) => {
    const gap = z * 1.1, inner = w - z * 0.8 - gap * (cols.length - 1), wd = {}; let rest = inner, broke = false; for (const k of ["l", "e"]) if (cols.includes(k)) rest -= wd[k] = min(nat[k] * z + 0.5, inner * (k === "l" ? 0.17 : 0.42)); if (cols.includes(other)) { const a = nat.n + nat[other], q = min(0.66, max(0.4, nat.n / (a || 1))); wd.n = rest * q; wd[other] = rest - wd.n; } else wd.n = rest;
    let x = M + z * 0.4; const xs = {}; for (const k of cols) { xs[k] = x; x += wd[k] + gap; } const line = (y) => ({ d: [["M", M, y], ["L", W - M, y]], s: LINE, w: 0.6 }), labels = cols.map((k) => [k, block(R, S[k], max(9, z * 0.72), wd[k], SUB)]), labH = max(...labels.map(([, b]) => b.h)) + 5;
    const row = (r) => { const all = cols.map((k) => val(r, k)).join(""), o = tone(all), v = cols.map((k) => [k, block(fontOf(k), val(r, k), z, wd[k], INK, o)]), gone = r.o || r.s ? block(R, S.out(clean(r.o), r.s && shownDay(r.s, hi)), z * 0.92, w - z * 0.8, INK) : null, h = max(...v.map(([, b]) => b.h)); broke ||= v.some(([k, b]) => b.cut || (k === "e" && b.n > 1)) || !!gone?.cut; return { h: h + z * 0.7 + (gone ? gone.h + z * 0.2 : 0), put: (y) => [...v.flatMap(([k, b]) => b.put(xs[k], y + z * 0.35)), ...(gone ? gone.put(xs.n, y + z * 0.55 + h) : [])] }; };
    const band = (g, more) => { const b = block(B, (g.name || S.none[by]) + (more ? ` (${S.more})` : ""), z * 1.12, w - z * 0.8, INK); broke ||= b.cut; return { h: b.h + z * 0.7, put: (y) => [{ d: rect(M, y, w, b.h + z * 0.7), f: BAND }, ...b.put(M + z * 0.4, y + z * 0.35)] }; };
    const pages = [], end = H - 30 - foot.h - 10; let o, y; const open = () => { o = []; pages.push(o); y = M; if (pages.length === 1) { o.push(...head.put(M, y)); y += head.h + 5; o.push(...on.put(M, y)); y += on.h + 14; } for (const [k, b] of labels) o.push(...b.put(xs[k], y)); y += labH; }; open();
    for (const g of gs) { let b = band(g); g.list.forEach((r, i) => { const q = row(r), need = q.h + (i ? 0 : b.h + z * 0.7); if (y + need > end) { open(); b = band(g, i > 0); o.push(...b.put(y)); y += b.h; } else if (!i) { o.push(...b.put(y)); y += b.h; } else o.push(line(y)); o.push(...q.put(y)); y += q.h; }); y += z * 0.7; }
    pages.forEach((v, i) => { v.push(...foot.put(M, H - 30 - foot.h)); if (pages.length > 1) { const s = `${i + 1} / ${pages.length}`; v.push(...write(B, s, 11, W - M - long(B, s) * 11, H - 30 - foot.h + 11, INK)); } }); return { pages, z, broke };
  };
  const least = d.big ? 15 : LEAST; let best = at(least); const n = best.pages.length, ok = (r) => r.pages.length <= n && (!r.broke || best.broke), top = at(BIG); if (ok(top)) return top; let lo = least, hi2 = BIG; for (let i = 0; i < 8; i++) { const m = (lo + hi2) / 2, r = at(m); if (ok(r)) { best = r; lo = m; } else hi2 = m; } return best;
}
const SAMPLE = [[SUG[0], IN ? "Asha" : "Maria", "Steel cupboard, blue file", "4821", ""], ["Passport", IN ? "Asha" : "Maria", "Steel cupboard, blue file", "7306", "2031-08-19"], ["Car insurance", "", "Drawer near the door", "5510", "2031-03-02"], ["House papers", "", "Bank locker", "", ""]].map(([n, w, p, l, e]) => ({ ...fresh(), n, w, p, l, e }));

/* ---------- What is kept ---------- */
/** True for a list or a backup of this page. “Clear this browser” asks the same. */
const fits = (v) => !!v && typeof v === "object" && v.app === KEY && v.v === 1 && Array.isArray(v.papers) && v.papers.length <= MOST && v.papers.every((r) => r && typeof r === "object" && TEXT.every((k) => r[k] == null || typeof r[k] === "string"));
/** Takes in saved data. Numbers are cut here too, in case a file was changed by hand. */
function sound(v) {
  const d = EMPTY(), ids = new Set(); d.papers = v.papers.map((r) => { const q = fresh(); if (typeof r.id === "string" && r.id && !ids.has(r.id)) q.id = r.id.slice(0, 40); ids.add(q.id); for (const k of ["n", "w", "p", "o"]) q[k] = hide(r[k] || "").slice(0, LONG[k]); q.l = last4(r.l || ""); for (const k of ["e", "s"]) if (real(r[k] || "")) q[k] = r[k]; if (!q.e) q.q = hide(r.q || (r.e ?? "")).slice(0, 30); if (typeof r.c === "string" && CAL.test(r.c)) q.c = r.c; return q; });
  if (Array.isArray(v.sug)) d.sug = SUG.filter((s) => v.sug.includes(s)); if (v.by === "w") d.by = "w"; if (v.lang === "hi") d.lang = "hi"; d.big = v.big === true; d.paper = paperOf(v.paper); if (typeof v.title === "string") d.title = hide(v.title).slice(0, 80); if (Number.isFinite(v.back)) d.back = v.back; if (typeof v.rem === "string") d.rem = ["30", "7", "0"].filter((x) => v.rem.split(".").includes(x)).join("."); d.days = v.days !== false; return d;
}
const blank = (r) => TEXT.every((k) => !clean(r[k])), pack = (d) => JSON.stringify({ app: KEY, v: 1, ...d, papers: d.papers.filter((r) => !blank(r)).map((r) => Object.fromEntries(["id", ...TEXT, "c"].filter((k) => r[k]).map((k) => [k, r[k]]))) });
/** Two open tabs: what the other one changed is taken in, what was changed here since the last save stays. mine is changed in place. -> papers that were replaced or taken away */
function merge(base, theirs, mine) {
  const by = (v) => new Map(v.papers.map((r) => [r.id, r])), B = by(base), M = by(mine), T = by(theirs), same = (a, b) => !!a && !!b && TEXT.every((k) => a[k] === b[k]), hit = new Set(), list = [];
  for (const t of theirs.papers) { const m = M.get(t.id), b = B.get(t.id); if (m) { const c = m.c; if (same(m, b) && !same(m, t)) { Object.assign(m, t); hit.add(m); } m.c = t.c && (c === (b?.c || "") || seqOf(t.c) > seqOf(c)) ? t.c : c; list.push(m); } else if (!b || !same(b, t)) list.push(t); }
  mine.papers.forEach((m, i) => { if (T.has(m.id)) return; if (B.has(m.id) && same(m, B.get(m.id))) hit.add(m); else list.splice(min(i, list.length), 0, m); }); mine.papers = list;
  for (const k of ["by", "lang", "big", "paper", "title", "back", "sug", "rem", "days"]) if (String(mine[k]) === String(base[k])) mine[k] = theirs[k]; return hit;
}

/* ---------- The page ---------- */
function mount(root) {
  let raw = null, unread = false, shut = false, gone = false; const parse = (s) => { try { const v = JSON.parse(s); return fits(v) ? sound(v) : null; } catch { return null; } }; try { raw = localStorage.getItem(KEY); } catch { shut = true; } let d = raw == null ? EMPTY() : parse(raw); if (!d) { unread = true; d = EMPTY(); }
  const m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; }, filled = () => d.papers.some((r) => !blank(r)), title = (r) => clean(r.n) || "a paper with no name";
  let ready = false, working = false, raf, now = today(), sheets = 0, open = null; // open: {r, box, key: its group while it is open, isNew, sug}
  let cal = null; // the calendar of end dates, while it is open
  const lis = new Map(), calm = () => (matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth");

  /* A message stands where the work was done */
  const said = el("p.mn-said", { role: "status" }), hush = () => said.remove();
  function tell(t, undo, near) { said.replaceChildren(...[el("span", {}, t), undo && el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo")].filter(Boolean)); const li = near && lis.get(near); if (li) li.append(said); else top.replaceChildren(said); requestAnimationFrame(() => said.scrollIntoView({ block: "nearest" })); }

  /* 1. The papers */
  const soonBox = el("div.pp-soon", { hidden: true }), top = el("div"), box = el("div.pp-list"), notes = el("div"), by = choice("Group by", [["p", "By place"], ["w", "By person"]], d.by, (v) => { d.by = v; if (open) open.key = null; draw(); edited(); });
  const s1 = el("section.step", {}, el("h2", {}, "1. Your papers"), soonBox, by.box, top, box, notes);
  /** One line in the list. A tap opens it. */
  function line(r) {
    const e = r.e && left(r.e, now), o = d.by === "w" ? "p" : "w", sub = [clean(r[o]), r.l && `last 4: ${r.l}`].filter(Boolean).join(", ");
    return el("button.pp-row", { type: "button", "aria-expanded": "false", onclick: () => show1(r) }, el("span.pp-a", {}, el("b", {}, clean(r.n) || "No name yet"), sub && el("small", {}, sub), (r.o || r.s) && el("small.pp-out", {}, `With ${clean(r.o) || "someone"}${r.s ? ` since ${shownDay(r.s)}` : ""}`)), el("span.pp-b", {}, r.e ? [el("span", {}, shownDay(r.e)), el("small", { class: e.k && "pp-is" + e.k }, e.t)] : r.q && el("small.pp-isgone", {}, "Check the date")));
  }
  function draw() {
    const act = document.activeElement, had = open?.box.contains(act) && act, at = had && had.type === "text" && [had.selectionStart, had.selectionEnd]; lis.clear(); hush(); const k = d.by === "w" ? "w" : "p", v = [], item = (r) => { const li = el("li", {}, open?.r === r ? open.box : line(r)); lis.set(r, li); return li; }, seen = d.papers.filter((r) => !blank(r) || open?.r === r), old = seen.filter((r) => !(open?.isNew && open.r === r));
    if (open && !open.isNew) open.key ??= open.r[k]; for (const g of groups(old.map((r) => ({ r, [k]: open?.r === r ? open.key : r[k] })), k)) v.push(el("h3", {}, g.name || SAY.en.none[k]), el("ul", {}, g.list.map((x) => item(x.r))));
    if (open?.isNew) v.push(el("h3", {}, "New paper"), el("ul", {}, item(open.r))); const sug = d.sug.filter((s) => open?.sug !== s && !d.papers.some((p) => flat(p.n) === flat(s)));
    if (sug.length) v.push(el("h3.pp-more", {}, old.length || open ? "Do you have these too?" : "Tap one to fill it in"), el("ul.pp-sug", {}, sug.map((s) => el("li", {}, el("button.pp-row", { type: "button", onclick: () => add(s) }, el("b", {}, s), el("span.pp-fill", {}, "Fill in")), el("button.ib", { type: "button", "aria-label": `Take ${s} off this list`, onclick: () => { const was = d.sug; d.sug = d.sug.filter((x) => x !== s); draw(); edited(); tell(`${s} was taken off the suggestions.`, () => { d.sug = was; draw(); edited(); }); said.querySelector("button").focus({ preventScroll: true }); } }, "×")))), el("p.small", {}, "These are only suggestions. An empty one is not printed."));
    box.replaceChildren(...v); by.box.hidden = !old.length; if (had) { had.focus({ preventScroll: true }); if (at) had.setSelectionRange(...at); } soon(); cal?.draw();
  }
  /** What ends soon and what has ended, each name opening its paper. */
  function soon() {
    const v = d.papers.filter((r) => clean(r.n) && r.e).map((r) => [r, left(r.e, now)]).sort((a, b) => a[1].n - b[1].n), row = (l, one, many, cls) => l.length > 0 && el("p", { class: cls }, el("b", {}, l.length === 1 ? one : `${l.length} papers ${many}`), " ", l.slice(0, 6).map(([r, e]) => el("button.lnk", { type: "button", onclick: () => show1(r) }, `${clean(r.n)}${clean(r.w) ? ` (${clean(r.w)})` : ""}, ${e.t.replace(/^end(s|ed) /, "")}`)), l.length > 6 && el("span.small", {}, `and ${l.length - 6} more`));
    const p = [row(v.filter((x) => x[1].k === "soon"), `1 paper ends in the next ${SOON} days`, `end in the next ${SOON} days`, "pp-s"), row(v.filter((x) => x[1].k === "gone"), "1 paper has ended", "have ended", "pp-g")].filter(Boolean); soonBox.hidden = !p.length; soonBox.replaceChildren(...p); const n = d.papers.filter((r) => { const c = CAL.exec(r.c || ""); return c && r.e >= now && c[2] !== r.e; }).length; say(calNote, n ? `${plural(n, "end date")} changed since your last calendar file.` : "Your phone or computer can tell you before a paper ends.");
  }

  /* One paper, open. What is typed goes to the list at once. */
  function editor(r) {
    const note = () => el("p.pp-msg", { role: "status", hidden: true }), touch = () => { if (open?.r === r && !d.papers.includes(r)) { d.papers.push(r); if (open.sug) d.sug = d.sug.filter((s) => s !== open.sug); } edited(true); }, wrapF = (label, i, hint, ...more) => { const f = field(label, i, hint); f.classList.add("wide"); f.append(...more.filter(Boolean)); return f; }, next = (e) => { if (e.key !== "Enter" || e.isComposing) return; e.preventDefault(); const v = [...bx.querySelectorAll("input[type=text]")].filter((x) => x.offsetParent), n = v[v.indexOf(e.target) + 1]; (n || done).focus(); };
    const words = (k, label, hint, chips) => {
      const msg = note(), tidy = () => { const f = [], t = hide(i.value, f); if (!f.length) return; r[k] = t.slice(0, LONG[k]); if (k === "n" && !r.l) { r.l = f.at(-1); lf.value = r.l; r.n = clean(t.replace(r.l, "")); } i.value = r[k]; say(msg, k === "n" && r.l === f.at(-1) ? "Only the last 4 of the number are kept, in their own box below." : "This page does not keep long numbers. Only the last 4 are left."); touch(); };
      const i = el("input", { type: "text", autocomplete: "off", enterkeyhint: "next", maxlength: String(LONG[k]), "data-k": k, onkeydown: next, onchange: tidy, oninput: (e) => { r[k] = hide(i.value).slice(0, LONG[k]); say(msg); if (/Paste|Drop|Replacement/.test(e.inputType || "")) tidy(); touch(); press(); } }); i.value = r[k];
      const m2 = new Map(); if (chips) for (const x of [...d.papers].reverse()) if (x !== r && clean(x[k]) && m2.size < 8 && !m2.has(flat(x[k]))) m2.set(flat(x[k]), clean(x[k])); const bs = [...m2.values()].map((t) => kb(t, () => { r[k] = i.value = t; say(msg); press(); touch(); }, { "data-v": flat(t) })), press = () => bs.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.v === flat(r[k])))); press();
      return wrapF(label, i, hint, bs.length > 0 && el("div.pp-chips", { role: "group", "aria-label": `${label}: used before` }, bs), msg);
    };
    const lm = note(), lf = el("input.pp-four", { type: "text", autocomplete: "off", autocapitalize: "characters", spellcheck: "false", enterkeyhint: "next", "data-k": "l", onkeydown: next, oninput: () => { const all = clean(lf.value).replace(/[^\p{L}\p{Nd}]/gu, ""), v = last4(all); if (lf.value !== v) lf.value = v; r.l = v; if ([...all].length > 4) say(lm, "Only the last 4 are kept."); touch(); } }); lf.value = r.l;
    /** Day, month, year in one box, and the calendar of the device beside it. */
    const date = (k, label, hint) => {
      const msg = note(), look = (end) => { const v = readDate(i.value), late = k === "s" && v.v > today(); r[k] = v.v && !late ? v.v : ""; if (k === "e") r.q = v.bad ? hide(i.value).slice(0, 30) : ""; const why = v.bad || (late && "That date is after today."); msg.classList.toggle("bad", !!(end && why)); if (why) say(msg, end ? why : ""); else say(msg, v.v ? (k === "e" ? `${shownDay(v.v)}, ${left(v.v).t}` : shownDay(v.v)) : ""); if (end) { i.setAttribute("aria-invalid", String(!!why)); if (v.v) i.value = dmy(v.v); } };
      const i = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", enterkeyhint: "next", maxlength: "30", placeholder: "Day-month-year", "data-k": k, onkeydown: next, onchange: () => { look(true); touch(); }, oninput: () => { look(); touch(); } }), pick = el("input.pp-pick", { type: "date", tabindex: "-1", "aria-hidden": "true", onchange: () => { if (!pick.value) return; i.value = dmy(pick.value); look(true); touch(); i.focus(); } });
      i.value = r[k] ? dmy(r[k]) : k === "e" ? r.q : ""; if (i.value) look(true); const cal = pick.showPicker && kb("Calendar", () => { pick.value = r[k] || ""; try { pick.showPicker(); } catch { i.focus(); } }, { "aria-label": `${label}: choose in a calendar` }), f = wrapF(label, i, hint, msg); const g = el("div.pp-date"); i.replaceWith(g); g.append(...[i, cal, cal && pick].filter(Boolean)); return f;
    };
    const lent = el("div.pp-lent"), lend = (on) => { lent.replaceChildren(...(on ? [words("o", "Who has it now"), date("s", "Since", "Day, month, year"), el("p.acts", {}, kb("It is back", () => { r.o = r.s = ""; lend(false); touch(); lent.querySelector("button").focus(); }))] : [el("p.acts", {}, kb("Someone has taken it out", () => { lend(true); lent.querySelector("input").focus(); }))])); };
    const done = button("Done", () => { shut1(); lis.get(r)?.querySelector("button")?.focus(); }, ".small"), lwrap = wrapF("Last 4 of its number", lf, "Never the full number. A longer one is cut to its last 4.", lm);
    const bx = el("div.pp-ed", { role: "group", "aria-label": "One paper", onkeydown: (e) => { if (e.key === "Escape") { e.preventDefault(); done.click(); } } }, words("n", "Paper", "Only this is needed"), words("w", "Whose it is", "", true), words("p", "Where it is kept", "Such as steel cupboard, blue file", true), lwrap, date("e", "Ends on", "Day, month, year, such as 14-03-2027. Leave empty if it does not end."), lent, el("p.acts", {}, done, kb("Remove from the list", () => remove(r)))); lend(!!(r.o || r.s)); return bx;
  }
  /** Closes the open paper. One with nothing in it goes away. */
  function shut1(quiet) { if (!open) return; const { r, sug } = open; open = null; if (blank(r)) d.papers = d.papers.filter((x) => x !== r); draw(); label(); noticed(); if (sug && !d.papers.includes(r) && !quiet) tell(`${sug} was left empty, so it is not printed.`); }
  function show1(r, k) { if (open?.r !== r) { shut1(true); open = { r, box: null }; open.box = editor(r); draw(); } to(r, k || "n"); }
  function add(sug) {
    if (d.papers.length >= MOST) return tell(`A list can hold ${MOST} papers.`); if (open?.isNew && blank(open.r) && !sug) return to(open.r, "n"); shut1(true); const r = fresh(); if (sug) r.n = sug; open = { r, isNew: true, sug }; open.box = editor(r); draw(); to(r, sug ? "w" : "n");
  }
  const to = (r, k) => { const li = lis.get(r); if (!li) return; li.querySelector(`[data-k="${k}"]`)?.focus({ preventScroll: true }); li.scrollIntoView({ block: li.offsetHeight > innerHeight * 0.7 ? "start" : "nearest", behavior: calm() }); };
  function remove(r) { const i = d.papers.indexOf(r); open = null; if (i < 0) { draw(); return top.scrollIntoView({ block: "nearest" }); } d.papers.splice(i, 1); draw(); const near = d.papers[i - 1]; edited(); tell(`“${title(r)}” was removed.`, () => { d.papers.splice(near && d.papers.includes(near) ? d.papers.indexOf(near) + 1 : 0, 0, r); draw(); edited(); lis.get(r)?.querySelector("button")?.focus(); }, near); said.querySelector("button").focus({ preventScroll: true }); }
  function noticed() {
    const v = [], at = open?.r, note = (t, r, k, b) => v.push(el("div.note", {}, el("p", {}, t), b && el("p.acts", {}, kb(b, () => show1(r, k))))), bare = d.papers.filter((r) => !blank(r) && !clean(r.n) && r !== at), odd = d.papers.filter((r) => r.q && clean(r.n) && r !== at), box0 = ready ? shown(d).filter((r) => lacks(r.n + r.w + r.p + r.o).length) : [];
    if (bare.length) note(`${bare.length === 1 ? "1 paper has" : `${bare.length} papers have`} no name, so ${bare.length === 1 ? "it is" : "they are"} not printed.`, bare[0], "n", "Type the name"); if (odd.length) note(`The end date of “${title(odd[0])}” is not clear, so no date is printed for it.${odd.length > 1 ? ` The same for ${odd.length - 1} more.` : ""}`, odd[0], "e", "Correct the date"); if (box0.length) note(`This device has no letters for some words in “${title(box0[0])}”, so empty boxes would be printed. Try another phone or computer.`);
    const sig = v.map((x) => x.textContent).join("|") + (bare[0]?.id || "") + (odd[0]?.id || ""); if (notes.dataset.s !== sig) { notes.dataset.s = sig; notes.replaceChildren(...v); }
  }

  /* 2. The calendar: calendar.js, loaded when it is asked for */
  const calNote = el("p.small", { role: "status" }), calBad = el("p.bad", { role: "alert", hidden: true }), calB = button("Remind me before they end", toCal), sC = el("section.step", {}, el("h2", {}, "2. Reminders"), calNote, el("p.acts", {}, calB), calBad);
  async function toCal() {
    say(calBad); calB.disabled = true; let C; try { C = await import("./calendar.js"); } catch { say(calBad, "The reminders did not load. Check your connection and press again."); } calB.disabled = false; if (!C || cal) return; shut1(true); res.hidden = true; plate.hidden = true;
    cal = C.open(root, { get d() { return d; }, get now() { return now; }, changed: () => edited(), save: keep, close() { cal = null; plate.hidden = false; draw(); show(); calB.focus({ preventScroll: true }); sC.scrollIntoView({ block: "center" }); } }); cal.start();
  }

  /* 3. On paper */
  const lang = choice("Words on the page", [["en", "English"], ["hi", "हिन्दी"]], d.lang, (v) => { d.lang = v; head.placeholder = SAY[v].head; edited(); }), big = choice("Size of the letters", [[false, "Fewest sheets"], [true, "Large letters"]], d.big, (v) => { d.big = v; edited(); }), paper = paperPick(d.paper, (v) => { d.paper = v; edited(); }), head = el("input", { type: "text", maxlength: "80", autocomplete: "off", placeholder: SAY[d.lang].head, oninput: () => { d.title = hide(head.value).slice(0, 80); edited(true); }, onchange: () => { if (hide(head.value) !== head.value) head.value = d.title; } }), headF = field("Heading", head, "Printed at the top"); head.value = d.title; headF.classList.add("wide");
  const see = kb("See the printed page", () => { side.scrollIntoView({ block: "start", behavior: calm() }); side.firstChild.focus({ preventScroll: true }); }, { class: "btn ghost small pp-see" }), s2 = el("section.step", {}, el("h2", {}, "3. On paper"), el("b.ct-lab", {}, "Words on the page"), lang.box, el("b.ct-lab", {}, "Letters"), big.box, el("b.ct-lab", {}, "Paper"), paper.box, headF, el("p.acts.pp-seeb", {}, see));

  /* 4. Keeping it */
  const keepNote = el("p.small", { role: "status" }), file = el("input.vh", { type: "file", accept: ".json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const x = file.files[0]; file.value = ""; if (x) restore(x); } }), backB = kb("Back up", backup), wipeB = kb("Remove all papers", wipe), odd = el("p.bad", { role: "alert", hidden: true }), said1 = el("p.mn-said", { role: "status", hidden: true }), alert = el("div.mn-alert", { role: "alert", hidden: true });
  const s3 = el("section.step", {}, el("h2", {}, "4. Keep the list"), el("div.mn-keep", {}, keepNote, el("p.small", {}, "The printed page tells people where your papers are, so keep it inside the cupboard."), el("p.acts", {}, backB, kb("Restore a backup", () => file.click()), wipeB, file), said1, odd)), tell1 = (t, undo) => { say(odd); said1.replaceChildren(...[el("span", {}, t), undo && el("button.lnk", { type: "button", onclick: () => { said1.hidden = true; undo(); } }, "Undo")].filter(Boolean)); said1.hidden = false; };
  let timer = 0; const later = () => { clearTimeout(timer); timer = setTimeout(keep, 400); };
  /** Takes in what another tab saved. false: nothing may be written now. */
  function sync() {
    let s; try { s = localStorage.getItem(KEY); } catch { shut = true; return false; } if (s === raw) return true; if (s == null) { if (filled()) { gone = true; keepSay(); return false; } raw = null; return true; }
    const v = parse(s); if (!v) { unread = true; raw = s; keepSay(); return false; } const hit = merge((raw != null && parse(raw)) || EMPTY(), v, d); raw = s; gone = unread = false; if (open && hit.has(open.r)) { if (d.papers.includes(open.r)) open.box = editor(open.r); else open = null; } face(); draw(); edited(false, true); return true;
  }
  function keep() {
    clearTimeout(timer); timer = 0; if (unread || gone || !sync()) return keepSay();
    try { if (!filled() && !clean(d.title) && d.sug.length === SUG.length) { localStorage.removeItem(KEY); raw = null; } else { const s = pack(d); localStorage.setItem(KEY, s); raw = s; } shut = false; } catch { shut = true; } keepSay();
  }
  /** Puts the list there in place of whatever is stored. */
  const force = () => { try { raw = localStorage.getItem(KEY); } catch { /* keep says it */ } unread = gone = false; keep(); };
  function keepSay() {
    const n = filled(); backB.hidden = wipeB.hidden = !n; say(keepNote, unread || gone ? "" : shut ? "This browser does not keep your list. Back it up before you close the page." : "Kept only in this browser. " + (!n ? "" : d.back ? `Last backup: ${new Date(d.back).toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" })}.` : "No backup yet.")); alert.hidden = !(unread || gone); if (!alert.hidden) cal?.close();
    if (unread) alert.replaceChildren(el("p", {}, "The papers list kept in this browser could not be read. It has not been changed, and nothing new is kept until you choose."), el("p.acts", {}, kb("Save what is there as a file", () => download(new Blob([raw], { type: "application/json" }), "papers-list-unread.json")), kb("Start a new list", force), kb("Restore a backup", () => file.click())));
    else if (gone) alert.replaceChildren(el("p", {}, "The papers list was removed from this browser in another tab. What you see is now only on this page."), el("p.acts", {}, kb("Save a backup", backup), kb("Keep this list", () => { force(); if (shut) say(odd, "This page has stopped saving. Save a backup, then reload the page."); })));
  }
  addEventListener("pagehide", () => { if (timer) keep(); }); addEventListener("storage", (e) => { if (e.key !== KEY && e.key !== null) return; const wait = !!timer; if (sync()) keepSay(); if (wait) later(); });
  /** A new day while the page is open: the counts are worked out again. */
  const turn = () => { if (now === today()) return; now = today(); draw(); show(); }; document.addEventListener("visibilitychange", () => { if (!document.hidden) turn(); }); setInterval(turn, 30000);
  const face = () => { by.set(d.by, true); lang.set(d.lang, true); big.set(d.big, true); paper.set(d.paper, true); head.placeholder = SAY[d.lang].head; if (document.activeElement !== head) head.value = d.title; }, all = (v) => { d = v; open = null; face(); draw(); edited(false, true); };
  function backup() { const was = d.back; d.back = Date.now(); const n = `papers-list-backup-${today()}.json`; try { download(new Blob([pack(d)], { type: "application/json" }), n); } catch (e) { d.back = was; throw e; } keep(); tell1(`Backup made: ${n}. Check that it is in your Downloads, and keep a copy on another device. Anyone who opens it can read the list.`); }
  async function restore(x) {
    said1.hidden = true; say(odd); let v; try { v = JSON.parse((await x.text()).replace(/^\ufeff/, "")); } catch { /* said below */ } if (!fits(v)) { say(odd, `“${x.name}” is not a backup of a papers list. Nothing was changed.`); return odd.scrollIntoView({ block: "nearest" }); } const n = (l) => plural(l.filter((r) => !blank({ ...fresh(), ...r })).length, "paper");
    if ((filled() || unread) && !(await dialog("Replace the list in this browser?", el("p", {}, `In this browser: ${unread ? "a list that could not be read" : n(d.papers)}. In the backup: ${n(v.papers)}. The backup takes the place of what is here.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return; const was = d, lost = unread, nv = sound(v); for (const q of nv.papers) { const o = d.papers.find((y) => y.id === q.id); if (o && seqOf(o.c) > seqOf(q.c)) q.c = o.c; } all(nv); force(); tell1(`Backup restored: ${n(d.papers)}.`, !lost && was.papers.length ? () => { all(was); force(); } : null);
  }
  function wipe() { const was = d; all(EMPTY()); force(); tell1("All papers were removed from this browser. Backups and saved PDFs stay where they are.", () => { all(was); force(); }); }

  /* The printed page */
  const stage = el("div.ct-paper.mn-paper", { tabindex: "0", role: "group", "aria-label": "Preview" }), info = el("p.small", { role: "status" }), side = el("section.step.ct-side", {}, el("h2", { tabindex: "-1" }, "Printed page"), stage, info), tally = el("p.pp-count", { role: "status", hidden: true });
  const addB = button("Add a paper", () => add(), ".ghost"), go = el("button.btn", { type: "button", disabled: true, onclick: () => run() }), plate = el("div.plate.work.ct-work.pp-work", {}, alert, el("div.ct-two", {}, el("div.ct-a", {}, s1, sC, s2, s3), side), el("section.step.run", {}, tally, el("p.acts", {}, addB, go), m.box)); root.append(plate, res);
  const letters = async () => { if (ready && (d.lang === "hi" || HINDI.test(d.papers.map((r) => r.n + r.w + r.p + r.o).join() + d.title))) await needHindi().catch(() => {}); }, label = () => { const n = shown(d).length; go.disabled = working || !ready || !n; go.replaceChildren(...(n || filled() ? ["Print the list", el("span.pp-wide", {}, " for the cupboard")] : ["Fill in one first"])); say(tally, n && sheets ? `${plural(n, "paper")} on ${sheets === 1 ? `one ${PAPERS[d.paper][0]} sheet` : `${sheets} sheets of ${PAPERS[d.paper][0]}`}` : ""); };
  function edited(typed, quiet) { if (typed) hush(); if (!quiet) said1.hidden = true; if (!res.hidden) res.hidden = true; if (!m.box.hidden && !working) m.done(); busy(filled()); if (typed) soon(); noticed(); if (!quiet) later(); label(); clearTimeout(raf); raf = setTimeout(show, typed ? 180 : 0); }
  let seq = 0; async function show() {
    if (!ready) return; const me = ++seq; await letters(); if (me !== seq) return; const smp = !shown(d).length, p = layout(smp ? { ...d, papers: SAMPLE } : d, now), A = paperSize(d.paper), pn = PAPERS[d.paper][0], W = stage.clientWidth - 24, tall = matchMedia("(min-width:900px)").matches ? max(300, innerHeight * 0.68) : 1e4, k = min(W / A[0], tall / A[1]); sheets = smp ? 0 : p.pages.length; label(); if (!(k > 0)) return; const q = min(3, max(1.5, devicePixelRatio || 1)) * k;
    stage.replaceChildren(...p.pages.map((v, i) => { const c = el("canvas", { role: "img", "aria-label": `Sheet ${i + 1} of ${p.pages.length}` }); c.width = round(A[0] * q); c.height = round(A[1] * q); c.style.width = A[0] * k + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, v, {}, q); return el("figure", {}, c, p.pages.length > 1 && el("figcaption", {}, `Sheet ${i + 1} of ${p.pages.length}`)); }));
    say(info, smp ? "This is a sample. Fill in your papers to see them here." : p.pages.length === 1 ? `Fits on one ${pn} sheet.` : `This needs ${p.pages.length} sheets of ${pn}.${d.big ? " Fewest sheets makes the letters smaller." : ""}`);
  }
  let wide0 = 0; new ResizeObserver(() => { if (Math.abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; show(); } }).observe(stage);
  async function run() {
    if (working) return; if (open) shut1(true); working = true; plate.inert = true; label(); m.set(0.05, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); let b, p, err; const t = today(), n = shown(d).length;
    try { await letters(); p = layout(d, t); b = await makePdf({}, { W: paperSize(d.paper)[0], H: paperSize(d.paper)[1], fixed: [], each: (q) => q.items, title: clean(d.title) || SAY[d.lang].head }, p.pages.map((items) => ({ name: "", items })), new Map(), (i) => m.set(i / p.pages.length, `Page ${i} of ${p.pages.length}`)); m.done(); } catch (e) { err = e; } working = false; plate.inert = false; label(); if (err) { m.fail(err); return go.focus(); }
    const no = d.papers.filter((r) => !blank(r) && !clean(r.n)).length; results(res, [out(`${safe(clean(d.title) || "Papers list", "list")}.pdf`, b)], { note: `${plural(n, "paper")} on ${plural(p.pages.length, "sheet")}.${no ? ` ${plural(no, "paper")} without a name ${no === 1 ? "is" : "are"} not on it.` : ""}`, html: el("p.note", {}, el("b", {}, `Print it on ${PAPERS[d.paper][0]}.`), " Put it inside the cupboard, where visitors do not see it. When something changes, print it again.") }); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() });
  }
  draw(); busy(filled()); label(); keepSay(); (async () => { await start(); ready = true; await letters(); noticed(); await show(); label(); root.dataset.papers = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  /** From the desk: a backup. */
  return { take(fs) { const j = [...fs].find((q) => /\.json$/i.test(q.name)); if (j) restore(j); else say(odd, "This page opens only its own backup file."); } };
}
/** For checks, and for the calendar of end dates, which uses the same list. */
export { layout, readDate, hide, last4, days, left, nice, shownDay, merge, sound, fits, pack, fresh, flat, ascii, dmy, split, p2, MON, MONH, CAL, LONG, MOST };
export default { "household-papers": { mount } };
