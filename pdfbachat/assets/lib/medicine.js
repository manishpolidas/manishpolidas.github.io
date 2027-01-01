// Medicine timetable: what a person copies from a prescription, printed as one large chart for the wall.
// This is about health, so nothing is suggested, completed, corrected or left out here: no medicine names, amounts or times are in this code. What is typed is printed. What could be misread is shown to be checked.
// Sheets are lists of plain drawing items, drawn on screen and in the PDF by the code of cert.js. Nothing is kept unless the person asks for it.
import { el, out, download, plural, openJs, render, loadImage, PAPERS, paperHere, paperOf, paperSize, inIndia, UserError } from "./core.js";
import { dropzone, field, meter, results, busy, dialog } from "./ui.js";
import { button, choice, paperPick } from "./kit.js";
import { FONT, TALL, RTL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, shot, paint, makePdf } from "./cert.js";
import { dayWay } from "./langs.js";

const KEY = "pb-meds", MOST = 60, { min, max, round, ceil, abs, PI, sin, cos } = Math, ISO = /^\d{4}-\d\d-\d\d$/;
/** Longest texts that still print large. Longer ones are refused in words, never cut. */
const LONG = { t: [120, "The name"], q: [60, "The amount"], x: [80, "The days"], note: [220, "The note"] };
const TIMES = [["m", "Morning", "सुबह"], ["n", "Noon", "दोपहर"], ["e", "Evening", "शाम"], ["g", "Night", "रात"]], FOOD = { b: ["Before food", "खाने से पहले"], a: ["After food", "खाने के बाद"], w: ["With food", "खाने के साथ"] };
const OFTEN = { day: ["Every day", "हर दिन"], some: ["Not every day", "हर दिन नहीं"], need: ["Only when needed", "सिर्फ़ ज़रूरत पड़ने पर"] };
const ROW = () => ({ t: "", q: "", d: false, qs: { m: "", n: "", e: "", g: "" }, w: { m: false, n: false, e: false, g: false }, o: "", x: "", f: "", u: "", note: "" }), EMPTY = () => ({ rows: [], who: "", by: "", lang: inIndia() ? "both" : "en", days: 0, paper: paperHere(), back: 0 });
const iso = (n) => `${n.getFullYear()}-${String(n.getMonth() + 1).padStart(2, "0")}-${String(n.getDate()).padStart(2, "0")}`, day = () => iso(new Date()), at = (s, by = 0) => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d + by); };
const said = (s, hi) => at(s).toLocaleDateString(hi ? "hi-IN-u-nu-latn" : dayWay, { day: "numeric", month: "long", year: "numeric" });

/* ---------- One line of the chart ---------- */
const used = (r) => !!(clean(r.t) || clean(r.q) || clean(r.x) || clean(r.note) || r.u || r.o || r.f || Object.values(r.w).some(Boolean) || Object.values(r.qs).some(clean));
const when = (r) => TIMES.filter(([k]) => r.w[k]), amount = (r, k) => clean(r.d && k ? r.qs[k] : r.d ? "" : r.q), amounts = (r) => (r.d ? when(r).map(([k]) => clean(r.qs[k])) : [clean(r.q)]);
const NUM = "[\\d०-९]", PART = new RegExp(`${NUM}[/⁄]${NUM}|[½¼¾⅓⅔⅛]|[.]${NUM}`), DOT = new RegExp(`(^|[^\\d०-९])[.]${NUM}`), BARE = /^(?=.*[\d०-९½¼¾⅓⅔⅛])[\d०-९½¼¾⅓⅔⅛\s.,/⁄+–-]+$/, NIL = new RegExp(`${NUM}[.][0०]+(?!${NUM})`);
/** Words that speak against "Every day". They are only pointed out. */
const NOTDAILY = /(?<![\p{L}\p{M}])(weekly|biweekly|monthly|fortnight\w*|(?:a|per|every|each|in a) (?:week|month)|alternate|every other|every (?:2|3|two|three|second|third) days?|s\.?o\.?s\.?|p\.?r\.?n\.?|(?:if|when|as) (?:needed|required)|(?:sun|mon|tues|wednes|thurs|fri|satur)days?|(?:हफ़्ते|हफ्ते|सप्ताह|महीने) में|साप्ताहिक|एक दिन छोड़|ज़रूरत|जरूरत|(?:रवि|सोम|मंगल|बुध|गुरु|शुक्र|शनि)वार)(?![\p{L}\p{M}])/iu;
const against = (r) => (r.o === "day" ? [r.t, ...amounts(r), r.note].map((s) => NOTDAILY.exec(clean(s))?.[0]).find(Boolean) || "" : "");
const same = (r) => clean(r.t).toLowerCase().replace(/[\s.,\-]+/g, "");
/** -> {must: [[text, field]], see: [text]}. must: the chart cannot be printed like this. see: may be right, look again. */
function look(r, rows, now) {
  const must = [], see = [], ask = (t, k) => must.push([t, k]), q = amounts(r);
  if (!clean(r.t)) ask("Type the name of the medicine.", "t"); if (!r.o) ask("Say how often: every day, not every day, or only when needed.", "o"); if (r.o === "day" && !when(r).length) ask("Choose when: morning, noon, evening or night.", "w"); if (r.o === "some" && !clean(r.x)) ask("Type which days, as written. They are printed large.", "x");
  if (r.d && !when(r).length && r.o && r.o !== "day") ask("Choose when, because the amount is different at different times.", "w");
  for (const [k, [n, name]] of Object.entries(LONG)) for (const s of k === "q" ? q : [r[k]]) if (clean(s).length > n) ask(`${name} is too long to print large: ${clean(s).length} letters, and ${n} fit.`, k === "q" && r.d ? "q" + when(r).find(([t]) => clean(r.qs[t]) === clean(s))[0] : k);
  if (r.d) for (const [k, n] of when(r)) { if (!clean(r.qs[k])) see.push(`No amount for ${n.toLowerCase()}. The chart will say so.`); } else if (!clean(r.q)) see.push("No amount. The chart will say so.");
  for (const s of new Set(q.filter((x) => BARE.test(x)))) see.push(`“${s}” has no word after it, such as tablet, ml, drops or units. Add the word if the prescription has it.`);
  if (clean(r.t) && rows.some((x) => x !== r && same(x) === same(r))) see.push(`“${clean(r.t)}” is on the chart more than once.`);
  const words = [...new Set([r.t, ...q, r.note].flatMap((s) => clean(s).split(" ")).filter((w) => PART.test(w) || NIL.test(w)))]; if (words.length) see.push(`Easy to misread: ${words.map((w) => `“${w}”${DOT.test(w) ? " (the dot is easy to miss)" : NIL.test(w) ? " (without the dot it reads ten times as much)" : ""}`).join(", ")}. Printed exactly as you typed ${words.length === 1 ? "it" : "them"}.`);
  if (r.u && r.u < now) see.push(`This course ended on ${said(r.u)} and is still on the chart.`); if (lacks(r.t + r.q + Object.values(r.qs).join("") + r.x + r.note).length) see.push("This device has no letters for some of these words, so empty boxes would be printed. Try another phone or computer.");
  return { must, see };
}
/** The line in words, as it will be printed. */
const line1 = (r) => { const t = when(r), many = r.d && t.length; return [r.o === "some" ? clean(r.x) || "days not written" : r.o === "need" ? ["Only when needed", clean(r.x)].filter(Boolean).join(": ") : r.o ? "Every day" : "", many ? t.map(([k, n]) => `${n}: ${clean(r.qs[k]) || "no amount"}`).join(", ") : (t.length ? t.map((x) => x[1]).join(" and ") + ": " : "") + (clean(r.q) || "no amount"), r.f && FOOD[r.f][0], r.u && `until ${said(r.u)}`, clean(r.note)].filter(Boolean); };

/* ---------- Drawing ---------- */
const K = "#000000", poly = (v, open) => [...v.map(([x, y], i) => [i ? "L" : "M", x, y]), ...(open ? [] : [["Z"]])], rect = (x, y, w, h) => poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]]), F = (d, f = K) => ({ d, f }), S = (d, w = 1, s = K) => ({ d, s, w }), seg = (x, y, u, v, w = 1, c) => S(poly([[x, y], [u, v]], true), w, c), H = FONT.helv, B = FONT.helvB, Q = 0.5523;
const arc = (x, y, r) => [["M", x - r, y], ["C", x - r, y - r * Q, x - r * Q, y - r, x, y - r], ["C", x + r * Q, y - r, x + r, y - r * Q, x + r, y]], ring = (x, y, r) => [...arc(x, y, r), ["C", x + r, y + r * Q, x + r * Q, y + r, x, y + r], ["C", x - r * Q, y + r, x - r, y + r * Q, x - r, y], ["Z"]];
const rays = (x, y, a, b, list) => list.map((g) => { const t = (g * PI) / 180; return seg(x + cos(t) * a, y - sin(t) * a, x + cos(t) * b, y - sin(t) * b, 1.5); });
/** Sun coming up, high sun, sun going down, moon. About 26 by 20, x and y in the middle. */
const SKY = { m: (x, y) => [S(arc(x, y + 7, 6.5), 1.6), ...rays(x, y + 7, 9.5, 13.5, [20, 55, 90, 125, 160]), seg(x - 14, y + 7, x + 14, y + 7, 1.6)], n: (x, y) => [F(ring(x, y, 5.5)), ...rays(x, y, 8, 11.5, [0, 45, 90, 135, 180, 225, 270, 315])], e: (x, y) => [F([...arc(x, y + 4, 7), ["Z"]]), seg(x - 14, y + 4, x + 14, y + 4, 1.6), seg(x - 9, y + 8, x + 9, y + 8, 1.4)], g: (x, y) => [F([["M", x + 3, y - 9], ["C", x - 12, y - 8, x - 12, y + 9, x + 3, y + 9], ["C", x + 6, y + 9, x + 8, y + 7, x + 9, y + 5], ["C", x - 3, y + 7, x - 5, y - 5, x + 3, y - 9], ["Z"]])] };
const tick0 = (x, y, k) => S(poly([[x - 9 * k, y], [x - 3 * k, y + 7 * k], [x + 10 * k, y - 8 * k]], true), 3.2 * k);

let memo = new Map();
const runs = (f, t) => { if (RTL.test(t)) return [t]; const v = []; let ok; for (const x of t.split(/( )/)) { if (!x) continue; const p = plain(f, x); if (v.length && (x === " " || p === ok)) v[v.length - 1] += x; else { v.push(x); ok = p; } } return v; };
const long = (f, t) => { const k = f.id + "|" + t; let w = memo.get(k); if (w == null) { if (memo.size > 30000) memo.clear(); w = runs(f, t).reduce((a, x) => a + wide(f, x), 0); memo.set(k, w); } return w; };
const write = (f, t, z, x, y, c) => runs(f, t).map((s) => { const i = { t: s, f, z, ls: 0, x, y, c }; x += wide(f, s) * z; return i; }), tone = (t) => (TALL.test(t) ? { a: 1.02, d: 0.46, lh: 1.5 } : { a: 0.78, d: 0.24, lh: 1.16 });
/** Words that stay on one line: "1 1/2" always, "500 mg" wherever it fits. A long name may go on after a hyphen that was typed. */
const HARD = /(?<=[\d०-९½¼¾/.+x-]) (?=[\d०-९½¼¾/.+x-])/g, SOFT = /(?<=[\d०-९½¼¾]) (?=[\p{L}%])/gu, tie = (t) => t.replace(HARD, "\u0001").replace(SOFT, "\u0002"), untie = (t) => t.replace(/[\u0001\u0002]/g, " ");
/** Lines no wider than w at size 1. .cut: a word had to be broken. */
function wrap(f, t, w) {
  const v = [], fit = (x) => long(f, untie(x)) <= w, todo = tie(t).split(" "); let l = "", broke = false;
  while (todo.length) {
    let x = todo.shift(); const j = l ? l + " " + x : x; if (fit(j)) { l = j; continue; } if (!fit(x) && x.includes("\u0002")) { todo.unshift(...x.split("\u0002")); continue; } const at = fit(x) ? [] : [...x.matchAll(/(?<=\p{L}{3}-)(?=\p{L}{3})/gu)].map((q) => q.index).reverse(), i = at.find((n) => fit((l ? l + " " : "") + x.slice(0, n))); if (i) { v.push((l ? l + " " : "") + x.slice(0, i)); l = ""; todo.unshift(x.slice(i)); continue; } if (l && at.length) { v.push(l); l = ""; todo.unshift(x); continue; }
    if (l) v.push(l); l = "";
    while (!fit(x)) { const c = cut(x); if (c.length < 2) break; let n = c.length - 1; while (n > 1 && !fit(c.slice(0, n).join(""))) n--; broke = true; v.push(c.slice(0, n).join("")); x = c.slice(n).join(""); } l = x;
  } if (l) v.push(l); const o = v.map(untie); o.cut = broke; return o;
}
/** A text in a width: made smaller, down to least, before a word is broken. -> {h, w, put(x, y, side 0 left, 0.5 middle, 1 right, colour)} */
function block(f, t, w, z, least = 11) {
  let ls; for (; ; z = max(least, z * 0.95)) { ls = wrap(f, t, w / z); if (!ls.cut || z <= least) break; } const o = tone(t), W = max(0, ...ls.map((l) => long(f, l))) * z;
  return { h: z * (o.a + o.d + o.lh * (ls.length - 1)), w: W, z, cut: ls.cut, put: (x, y, side = 0, c = K) => ls.flatMap((l, i) => write(f, l, z, x + (w - long(f, l) * z) * side, y + z * (o.a + o.lh * i), c)) };
}
/** Blocks one under another. */
const stack = (v, gap) => { v = v.filter(Boolean); return { h: v.reduce((a, b) => a + b.h, 0) + gap * max(0, v.length - 1), put(x, y, side, c) { const o = []; for (const b of v) { o.push(...b.put(x, y, side, c)); y += b.h + gap; } return o; } }; };

/** Our words in two languages: beside each other when that fits, else one under the other. */
const pair = (f, v, w, z, least) => { const t = v.join(" · "); return v.length < 2 || long(f, t) * z <= w ? block(f, t, w, z, least) : stack(v.map((x) => block(f, x, w, z, least)), 1); };

/* ---------- The chart ---------- */
const M = 28, CELL = 77; let W, HH, FULL, NAME; // of the paper, set by layout()
/** Our own words in the language of the chart. What the person typed is never translated. */
const words = (d) => ({ list: (en, hi) => (d.lang === "en" ? [en] : d.lang === "hi" ? [hi] : [en, hi]), one(en, hi) { return this.list(en, hi).join(" · "); }, safe: (en, hi) => (d.lang === "en" ? [en] : d.lang === "hi" ? [hi, en] : [en, hi]), date: (s) => said(s, d.lang === "hi") });
/** Name, food, end and note of a medicine: the left side of its row. */
function about(r, L, s, now, w) {
  const z = max(11.5, 13.5 * s), gone = r.u && r.u < now, lack = r.d ? when(r).some(([k]) => !clean(r.qs[k])) : !clean(r.q);
  return stack([block(B, clean(r.t) || " ", w, 20 * s, 12), r.f && pair(B, L.list(...FOOD[r.f]), w, z * 1.08), r.u && pair(gone ? B : H, L.list(`Until ${said(r.u)}`, `${said(r.u, true)} तक`), w, z), gone && pair(B, L.list("This date has passed", "यह तारीख निकल चुकी है"), w, z), clean(r.note) && block(H, clean(r.note), w, z), lack && pair(B, L.list("Amount not written here. See the prescription.", "मात्रा नहीं लिखी है। पर्चा देखें।"), w, z)], 3.5 * s);
}
/** A medicine for every day: its amount stands under each time. */
function daily(r, L, s, now) {
  const pad = 7 * s, left = about(r, L, s, now, NAME - 14), cells = TIMES.map(([k]) => r.w[k] && (amount(r, k) ? block(B, amount(r, k), CELL - 10, 27 * s, 11) : null)), h = max(46 * s, left.h + pad * 2, ...cells.map((c) => (c ? c.h + pad * 2 : 0)));
  return { h, put(y) { const o = [...left.put(M + 7, y + (h - left.h) / 2)]; TIMES.forEach(([k], i) => { const x = M + NAME + CELL * i; if (cells[i]) o.push(...cells[i].put(x + 5, y + (h - cells[i].h) / 2, 0.5)); else if (r.w[k]) o.push(tick0(x + CELL / 2, y + h / 2, 1.1 * s)); }); return [...o, ...grid(y, h)]; } };
}
const grid = (y, h) => [S(rect(M, y, FULL, h), 1.3), ...TIMES.map((_, i) => seg(M + NAME + CELL * i, y, M + NAME + CELL * i, y + h, 1))];
/** A medicine that is not for every day has no columns at all: its days stand beside the name in the largest letters of the sheet, and the times are words. */
function other(r, L, s, now) {
  const pad = 8 * s, left = about(r, L, s, now, NAME - 14), w = CELL * 4 - 16, ts = when(r), z = max(12, 15 * s), big = r.o === "need" ? stack([block(B, OFTEN.need[0], w - 16, 25 * s, 15), L.list(0, 1).includes(1) && block(B, OFTEN.need[1], w - 16, 19 * s, 13), clean(r.x) && block(B, clean(r.x), w - 16, 25 * s, 13)], 2) : stack([block(B, L.one(...OFTEN.some), w - 16, z * 0.9), block(B, clean(r.x) || " ", w - 16, 30 * s, 15)], 2);
  const pairs = r.d ? ts.map(([k, a, b]) => [L.list(a, b), clean(r.qs[k])]) : clean(r.q) || ts.length ? [[ts.length ? L.list(ts.map((t) => t[1]).join(", "), ts.map((t) => t[2]).join(", ")) : null, clean(r.q)]] : [], rows = pairs.map(([a, b]) => { const p = a && pair(B, a, b ? 104 : w - 8, z), q = b && block(B, b, a ? w - 118 : w - 8, 25 * s, 12), h = max(p?.h || 0, q?.h || 0); return { h, put: (x, y) => [...(p ? p.put(x, y + (h - p.h) / 2) : []), ...(q ? q.put(x + (p ? 112 : 0), y + (h - q.h) / 2) : [])] }; }), sub = stack(rows, 4 * s), bh = big.h + 10 * s, rh = bh + (rows.length ? 7 * s + sub.h : 0), h = max(left.h, rh) + pad * 2;
  return { h, put(y) { const x = M + NAME + 8, t = y + (h - rh) / 2; return [...left.put(M + 7, y + (h - left.h) / 2), S(rect(x, t, w, bh), 2.6), ...big.put(x + 8, t + 5 * s, 0.5), ...(rows.length ? sub.put(x + 4, t + bh + 7 * s) : []), S(rect(M, y, FULL, h), 1.3), seg(M + NAME, y, M + NAME, y + h, 1)]; } };
}
/** The head over the daily rows, with the four times. */
function dayHead(L, s) {
  const t = stack(L.list(...OFTEN.day).map((x) => block(B, x, NAME - 14, 18)), 1), cells = TIMES.map(([, a, b]) => stack(L.list(a, b).map((x, i) => block(B, x, CELL - 4, i ? 14 : 15, 9)), 0)), h = max(t.h, 27 + max(...cells.map((c) => c.h))) + 8;
  return { h, put: (y) => [...t.put(M + 7, y + h - t.h - 5), ...TIMES.flatMap(([k], i) => { const x = M + NAME + CELL * i; return [...SKY[k](x + CELL / 2, y + 15), ...cells[i].put(x + 2, y + 27, 0.5)]; }), ...grid(y, h), seg(M, y + h, M + FULL, y + h, 2.6)] };
}
const bar = (t) => { const b = block(B, t, FULL - 16, 15), h = b.h + 7; return { h, put: (y) => [F(rect(M, y, FULL, h)), ...b.put(M + 8, y + 3.5, 0, "#FFFFFF")] }; };

/* Boxes to tick: up to 15 days beside each other. Only medicines for every day have a box for each day. */
const SPAN = 15;
/** Food, end and note once more, because a sheet of boxes may hang on the wall alone. */
const beside = (r, L, now, w) => { const gone = r.u && r.u < now; return [r.f && pair(B, L.list(...FOOD[r.f]), w, 13), r.u && pair(gone ? B : H, L.list(`Until ${said(r.u)}`, `${said(r.u, true)} तक`), w, 12), gone && pair(B, L.list("This date has passed", "यह तारीख निकल चुकी है"), w, 12), clean(r.note) && block(H, clean(r.note), w, 12)]; };
/** A course that is over before the first day of the sheet: no boxes, only what it was and that it is over. */
const ended = (r, L, now) => { const n = stack([block(B, clean(r.t), FULL - 12, 14), ...beside(r, L, now, FULL - 12)], 3), h = n.h + 12; return { h, put: (y) => [S(rect(M, y, FULL, h), 1.3), ...n.put(M + 6, y + 6)] }; };
function tickRow(r, L, now, days, bw) {
  if (r.u && r.u < days[0]) return ended(r, L, now);
  const w = FULL - bw * days.length, n = stack([block(B, clean(r.t), w - 12, 14), ...beside(r, L, now, w - 12)], 3), ts = when(r).map(([k, a, b]) => { const t = block(B, `${d0(L, a, b)}: ${amount(r, k) || L.one("see the prescription", "पर्चा देखें")}`, w - 12, 13); return { t, h: max(t.h + 6, 22) }; }), h = n.h + 7 + ts.reduce((a, t) => a + t.h, 0);
  return { h, put(y) { const o = [S(rect(M, y, FULL, h), 1.3), ...n.put(M + 6, y + 4)]; let t = y + n.h + 6; for (const q of ts) { o.push(...q.t.put(M + 6, t + (q.h - q.t.h) / 2)); days.forEach((d, i) => { const x = M + w + bw * i + bw / 2, c = t + q.h / 2; if (r.u && d > r.u) o.push(seg(x - 3, c, x + 3, c, 0.8)); else o.push(S(rect(x - 7.5, c - 7.5, 15, 15), 1.2)); }); t += q.h; } return o; } };
}
const d0 = (L, a, b) => L.list(a, b).join(" ");
function tickOther(r, L, now, first) {
  if (r.u && r.u < first) return ended(r, L, now);
  const w = FULL * 0.62, b = stack([block(B, clean(r.t), w - 14, 14), ...beside(r, L, now, w - 14), block(B, r.o === "need" ? [L.one(...OFTEN.need), clean(r.x)].filter(Boolean).join(": ") : clean(r.x), w - 14, 21, 13), ...when(r).map(([k, a, c]) => block(B, `${d0(L, a, c)}: ${amount(r, k) || L.one("see the prescription", "पर्चा देखें")}`, w - 14, 13)), !when(r).length && block(B, amount(r) || L.one("see the prescription", "पर्चा देखें"), w - 14, 13)], 3); const g = block(H, L.one("Dates taken", "किस तारीख को ली"), FULL - w - 12, 12), h = max(b.h + 12, 74);
  return { h, put: (y) => [S(rect(M, y, FULL, h), 1.3), seg(M + w, y, M + w, y + h, 1), ...b.put(M + 7, y + (h - b.h) / 2), ...g.put(M + w + 6, y + 4), ...[1, 2, 3].map((i) => seg(M + w + 8, y + 16 + ((h - 22) * i) / 3, M + FULL - 8, y + 16 + ((h - 22) * i) / 3, 0.8))] };
}
function dateHead(L, days, bw) {
  const w = FULL - bw * days.length, t = stack(L.list("Tick a box after taking", "लेने के बाद निशान लगाएँ").map((x) => block(B, x, w - 12, 13)), 1), loc = L.list(0, 1)[0] ? "hi-IN-u-nu-latn" : "en-GB", part = (d, o) => at(d).toLocaleDateString(loc, o), h = max(t.h + 10, 54);
  return { h, put: (y) => [...t.put(M + 6, y + (h - t.h) / 2), ...days.flatMap((d, i) => { const x = M + w + bw * i, one = (f, s, z, yy) => { const k = min(z, (bw - 1) / long(f, s)); return write(f, s, k, x + (bw - long(f, s) * k) / 2, yy, K); }; return [seg(x, y, x, y + h, 0.6), ...(!i || at(d).getDate() === 1 ? one(H, part(d, { month: "short" }), 10, y + 14) : []), ...one(B, String(at(d).getDate()), 15, y + 31), ...one(H, part(d, { weekday: "short" }), 10, y + 45)]; }), S(rect(M, y, FULL, h), 1.3)] };
}

/** Top of every sheet: which sheet, whose, and how old. */
function top(d, L, now, i, n) {
  const o = []; let y = M - 4; if (n > 1) { const t = [`Sheet ${i} of ${n}`, ...(d.lang === "en" ? [] : [`पन्ना ${i} / ${n}`])], b = block(B, t.join("   "), FULL, 23), h = b.h + 8; o.push(S(rect(M, y, FULL, h), 2.4), ...b.put(M, y + 4, 0.5)); y += h + 8; }
  const l = stack([block(B, L.one("Medicine chart", "दवा का चार्ट"), 270, 15), clean(d.who) ? block(B, clean(d.who), 270, 25, 14) : { h: 26, put: (x, v) => [...block(H, L.one("For", "मरीज़"), 90, 13).put(x, v + 8), seg(x + 82, v + 23, x + 262, v + 23, 0.9)] }], 3);
  const r = stack([block(B, L.date(now), 262, 24), ...L.safe("Throw away older charts", "पुराने चार्ट फेंक दें").map((x) => block(B, x, 262, 14))], 2); o.push(...l.put(M, y), ...r.put(M + FULL - 262, y, 1)); return { o, y: y + max(l.h, r.h) + 10 };
}
function foot(d, L) {
  const by = clean(d.by), b = stack([block(H, (d.lang === "hi" ? "पर्चे से लिखने वाले का नाम: " : "Copied from the prescription by ") + (by || "____________________") + (d.lang === "both" ? " · पर्चे से लिखने वाले का नाम" : ""), FULL, 13), ...L.safe("Follow the prescription. Ask the doctor or chemist if anything is not clear.", "डॉक्टर के पर्चे के अनुसार ही दवा लें। कुछ साफ़ न हो तो डॉक्टर या केमिस्ट से पूछें।").map((x) => block(B, x, FULL, 13.5))], 2.5), y = HH - M - b.h; return { y: y - 9, o: [seg(M, y - 5, M + FULL, y - 5, 1.3), ...b.put(M, y)] };
}
/** Rows onto sheets. A row is one piece: it goes on a sheet whole or on the next one. The head of its group is printed again there. null when one row is taller than a sheet. */
function pack(groups, room) {
  const v = [[]]; let y = 0; for (const { head, rows, gap } of groups) { let open = false; for (const r of rows) { let need = (open ? 0 : head.h + (y ? gap : 0)) + r.h; if (y + need > room && y) { v.push([]); y = 0; open = false; need = head.h + r.h; } if (need > room) return null; if (!open) { if (y) y += gap; v.at(-1).push([head, y]); y += head.h; open = true; } v.at(-1).push([r, y]); y += r.h; } } return v;
}
/** -> {W, H, pages: [items], n: sheets of the chart itself, scale, cut: names with a word broken over two lines} */
function layout(d, now = day(), from = now) {
  [W, HH] = paperSize(d.paper); FULL = W - M * 2; NAME = FULL - CELL * 4;
  const L = words(d), rows = d.rows.filter(used), of = (o) => rows.filter((r) => (r.o || "some") === o), f = foot(d, L), many = (n) => top(d, L, now, 8, n).y, none = () => { throw new UserError("One medicine is too long for a sheet. Make its note shorter."); };
  const groups = (s) => { const g = []; if (of("day").length) g.push({ head: dayHead(L, s), rows: of("day").map((r) => daily(r, L, s, now)), gap: 0 }); if (of("some").length) g.push({ head: bar(L.one("Not every day. Look at the days", "हर दिन नहीं। दिन देखें")), rows: of("some").map((r) => other(r, L, s, now)), gap: 12 }); if (of("need").length) g.push({ head: bar(L.one(...OFTEN.need)), rows: of("need").map((r) => other(r, L, s, now)), gap: 12 }); return g; };
  if (!rows.length) { const h = dayHead(L, 1), t = many(1), o = [...top(d, L, now, 1, 1).o, ...h.put(t), ...f.o]; for (let i = 0; i < 7; i++) o.push(...grid(t + h.h + i * 62, 62)); return { W, H: HH, pages: [o], n: 1, scale: 1, sample: true }; }
  const ticks = []; if (d.days) for (let i = 0; i < d.days; i += SPAN) { const days = Array.from({ length: min(SPAN, d.days - i) }, (_, k) => iso(at(from, i + k))), bw = min(30, 345 / days.length), g = [], daysOf = of("day"), rest = rows.filter((r) => r.o !== "day"); if (daysOf.length) g.push({ head: dateHead(L, days, bw), rows: daysOf.map((r) => tickRow(r, L, now, days, bw)), gap: 0 }); if (rest.length) g.push({ head: bar(L.one("Not every day. Write the date after taking", "हर दिन नहीं। लेने के बाद तारीख लिखें")), rows: rest.map((r) => tickOther(r, L, now, days[0])), gap: 12 }); const p = pack(g, f.y - many(2)); if (!p) none(); ticks.push(...p); }
  const sizes = [1.25, 1.18, 1.12, 1.06, 1, 0.95, 0.9, 0.85, 0.8, 0.76], fill = (s, n) => pack(groups(s), f.y - many(n)); let best = null, scale;
  for (const s of sizes) { const p = fill(s, ticks.length + 1); if (p?.length === 1) { best = p; scale = s; break; } }
  if (!best) { const few = (fill(0.9, 2) || fill(0.76, 2))?.length; if (!few) none(); for (const s of sizes) { const p = fill(s, 2); if (p && p.length <= few) { best = p; scale = s; break; } } }
  const all = [...best, ...ticks], N = all.length; return { W, H: HH, n: best.length, scale, pages: all.map((p, i) => { const t = top(d, L, now, i + 1, N); return [...t.o, ...p.flatMap(([b, y]) => b.put(t.y + y)), ...f.o]; }), rowsOn: all.map((p) => p.map(([b, y]) => [many(N) + y, b.h])), foot: f.y };
}

/* ---------- What is kept ---------- */
const row = (x) => !!x && typeof x === "object" && !Array.isArray(x), str = (...v) => v.every((s) => typeof s === "string");
/** True for a chart or a backup of this page that can be shown whole. Anything else is left alone and said to be unreadable: half a chart would be worse than none. */
const fits = (v) => row(v) && v.app === KEY && Array.isArray(v.rows) && v.rows.length <= MOST && str(v.who, v.by) && ["en", "hi", "both"].includes(v.lang) && [0, 7, 15, 30].includes(v.days) && v.rows.every((r) => row(r) && str(r.t, r.q, r.x, r.note, r.u, r.o, r.f) && typeof r.d === "boolean" && row(r.qs) && row(r.w) && TIMES.every(([k]) => str(r.qs[k]) && typeof r.w[k] === "boolean") && ["", "day", "some", "need"].includes(r.o) && ["", "b", "a", "w"].includes(r.f) && (r.u === "" || (ISO.test(r.u) && iso(at(r.u)) === r.u)));
const sound = (v) => ({ who: v.who, by: v.by, lang: v.lang, days: v.days, paper: paperOf(v.paper), back: Number.isFinite(v.back) ? v.back : 0, rows: v.rows.map(({ t, q, d, qs, w, o, x, f, u, note }) => ({ t, q, d, qs: { ...qs }, w: { ...w }, o, x, f, u, note })) });

/* ---------- The page ---------- */
function mount(root) {
  let raw = null, unread = false, shut = false, gone = false, v0; try { raw = localStorage.getItem(KEY); } catch { shut = true; } if (raw != null) { try { v0 = JSON.parse(raw); } catch { /* said below */ } unread = !fits(v0); }
  const d = raw != null && !unread ? sound(v0) : EMPTY(), done = new WeakSet(), sure = new WeakMap(), half = new WeakSet(), lis = new Map(), m = meter(), res = el("div.plate.out", { hidden: true }), kb = (t, fn, o) => button(t, fn, ".ghost.small", o), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  let keeping = raw != null, last = raw, dirty = false, open = null, ready = false, working = false, from = day(), raf, seq = 0; const filled = () => d.rows.some(used), rows = () => d.rows.filter(used), some = () => filled() || !!clean(d.who) || !!clean(d.by), name = (r) => clean(r.t) || "this medicine", calm = () => (matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth");
  const state = (r) => { const s = look(r, d.rows, day()), w = against(r); if (half.has(r)) s.must.push(["The end date is not finished.", "u"]); if (w && sure.get(r) !== w) s.must.push([`You chose every day, but also typed “${w}”.`, "o", w]); return s; };

  /* A message stands where the work was done, with a way back. Undo goes away once something else is changed by hand. */
  const said0 = el("p.md-said", { role: "status" }), topBox = el("div"), hush = () => said0.remove();
  function tell(t, undo, after) { said0.replaceChildren(el("span", {}, t), ...(undo ? [el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo")] : [])); const li = after && lis.get(after); if (li) li.append(said0); else topBox.append(said0); said0.scrollIntoView({ block: "nearest" }); }

  /* 1. The medicines */
  const ol = el("ol.md-list"), rule = el("p.md-rule", {}, "Read each line of the finished chart against the prescription, then mark it as checked."), addB = kb("Add a medicine", () => add()), full = el("p.small", { hidden: true, role: "status" });
  const look0 = el("div.md-look", { tabindex: "0", role: "region", "aria-label": "Photo of the prescription" }), seen = el("div.md-photo", { hidden: true }, look0, el("div.tools", {}, kb("Larger", () => zoom(1.35)), kb("Smaller", () => zoom(1 / 1.35)), kb("Turn", turn), kb("Remove", () => { shots = []; size0 = 1; drawPhoto(); photoD.hidden = false; }))), dz = dropzone({ accept: "image/*,.heic,.pdf", label: "Choose a photo", small: true, onfiles: ([f]) => photo(f) }), photoD = el("details.plus", {}, el("summary", {}, "Look at a photo of the prescription while you type"), el("p.small", {}, "Only shown here. It is not read, not kept and not printed."), dz.box);
  const s1 = el("section.step", {}, el("h2", {}, "1. Medicines"), el("p.small.md-own", {}, "Copy each medicine from the prescription. The chart prints what you type. It does not check, correct or suggest anything."), photoD, seen, topBox, rule, ol, el("p.acts", {}, addB), full);
  let shots = [], size0 = 1;
  async function photo(f) { shots = []; drawPhoto(); try { const v = []; if (f.pdf) { const j = await openJs(f.bytes); try { for (let i = 1; i <= min(6, j.numPages); i++) v.push(await render(await j.getPage(i), { width: 1500, max: 5e6 })); } finally { j.loadingTask.destroy(); } } else v.push(shot(await loadImage(f.file), 2400)); shots = v; size0 = 1; m.done(); photoD.open = false; photoD.hidden = true; drawPhoto(); } catch (e) { m.fail(e, false); } }
  function drawPhoto() { seen.hidden = !shots.length; s1.classList.toggle("md-has", !!shots.length); look0.replaceChildren(...shots); size(); } function size() { for (const c of shots) c.style.width = size0 * 100 + "%"; } function zoom(k) { size0 = min(5, max(1, size0 * k)); size(); }
  function turn() { shots = shots.map((c) => { const n = el("canvas", { width: c.height, height: c.width }), g = n.getContext("2d"); g.translate(n.width, 0); g.rotate(PI / 2); g.drawImage(c, 0, 0); return n; }); drawPhoto(); }

  const focus = (r, k) => { const n = lis.get(r)?.querySelector(`[data-k="${k}"]`) || lis.get(r)?.querySelector("input,button"); n?.focus(); return n; };
  function add() { const e = d.rows.find((r) => !used(r)); if (!e && d.rows.length >= MOST) return say(full, `A chart can hold ${MOST} medicines.`); const r = e || ROW(); if (!e) d.rows.push(r); show1(r, "t"); }
  /** Opens one medicine, closes the others. Empty lines that were left behind go away. */
  function show1(r, k) { open = r; d.rows = d.rows.filter((x) => x === r || used(x)); draw(); (r && focus(r, k === "o" ? "o-day" : k === "w" ? "w-m" : k))?.scrollIntoView({ block: "nearest" }); label(); }
  function draw() { lis.clear(); for (const r of d.rows) { const li = el("li"); lis.set(r, li); one(r); } ol.replaceChildren(...lis.values()); rule.hidden = !filled(); }
  function one(r) { const li = lis.get(r); if (!li) return; li.className = open === r ? "md-open" : done.has(r) ? "md-ok" : ""; li.replaceChildren(...(open === r ? editor(r) : card(r))); if (open !== r) notes(r); }
  function card(r) {
    const s = state(r), t = line1(r), ok = done.has(r), n = d.rows.indexOf(r) + 1; return [el("div.md-line", {}, el("b", {}, clean(r.t) || "No name yet"), el("span" + (r.o && r.o !== "day" ? ".md-days" : ""), {}, t[0] || ""), ...t.slice(1).map((x) => el("span", {}, x))), el("div.md-notes"),
      el("div.md-acts", {}, s.must.length ? kb("Finish this line", () => show1(r, s.must[0][1]), { "data-k": "ok", "aria-label": `Finish line ${n}, ${name(r)}` }) : kb(ok ? "Checked ✓" : "Mark as checked", () => { if (done.has(r)) done.delete(r); else done.add(r); one(r); focus(r, "ok"); label(); }, { "data-k": "ok", "aria-pressed": String(ok), "aria-label": `Checked against the prescription, line ${n}, ${name(r)}` }), kb("Change", () => show1(r, "t"), { "data-k": "c", "aria-label": `Change ${name(r)}` }))];
  }
  function notes(r) {
    const li = lis.get(r), box = li?.querySelector(".md-notes"); if (!box) return; const s = state(r), fresh = open === r && !used(r), v = fresh ? [] : [...(open === r ? s.must.filter((x) => x[2] || x[1] === "u" || /too long/.test(x[0])) : s.must).map((x) => el("div.note", {}, el("p", {}, x[0]), x[2] && el("p.acts", {}, kb("It is not every day", () => { r.o = "some"; changed(r, true); focus(r, "x"); }), kb("Every day is right", () => { sure.set(r, x[2]); changed(r, true); focus(r, "o-day"); })), x[1] === "u" && half.has(r) && el("p.acts", {}, kb("No end date", () => { r.u = ""; half.delete(r); changed(r, true); focus(r, "u"); })))), ...(s.see.length ? [el("div.note.md-see", {}, el("b", {}, "Look again"), s.see.map((t) => el("p", {}, t)))] : [])], sig = v.map((x) => x.textContent).join("|"); if (box.dataset.s !== sig) { box.dataset.s = sig; box.replaceChildren(...v); }
  }
  function editor(r) {
    // Keyboards on phones correct words by themselves. In a medicine name that must not happen.
    const type = (o, k, at) => { const i = el("input", { type: "text", autocomplete: "off", autocorrect: "off", autocapitalize: "none", spellcheck: "false", enterkeyhint: "next", "data-k": at || k, oninput: () => { o[k] = i.value; sure.delete(r); changed(r); }, onkeydown: next }); i.value = o[k]; return i; }, next = (e) => { if (e.key !== "Enter" || e.isComposing) return; e.preventDefault(); const v = [...lis.get(r).querySelectorAll("input,[data-k=done]")]; v[v.indexOf(e.currentTarget) + 1]?.focus(); }, f = (l, i, h) => { const b = field(l, i, h); b.classList.add("wide"); return b; };
    const press = (label, list, on, fn, k) => el("div.md-ask", {}, el("b", {}, label), el("div.tools", { role: "group", "aria-label": label }, list.map(([v, t]) => kb(t, () => { fn(v); changed(r, true); focus(r, k + v); }, { "aria-pressed": String(on(v)), "data-k": k + v }))));
    const i = d.rows.indexOf(r), u = el("input", { type: "date", max: "9999-12-31", "data-k": "u", onkeydown: next, oninput: () => { r.u = ISO.test(u.value) ? u.value : ""; if (u.validity.badInput) half.add(r); else half.delete(r); changed(r); } }); u.value = r.u; const ts = when(r), move = (by) => { d.rows.splice(i, 1); d.rows.splice(i + by, 0, r); draw(); edited(); const b = focus(r, by < 0 ? "up" : "down"); if (b.disabled) focus(r, by < 0 ? "down" : "up"); };
    const go = el("button.btn.small", { type: "button", "data-k": "done", onclick: () => { const x = r; if (!used(x)) return focus(x, "t"); show1(null); focus(x, "ok"); lis.get(x)?.scrollIntoView({ block: "nearest" }); } }, "Done with this medicine");
    return [f("Medicine", type(r, "t"), "Letter for letter, with its strength"), ...(r.d ? (ts.length ? ts.map(([k, n]) => f(`How much, ${n.toLowerCase()}`, type(r.qs, k, "q" + k), "As written")) : [el("p.small.md-gap", {}, "Choose when, then type the amount for each time.")]) : [f("How much, as written", type(r, "q"))]), el("button.lnk.md-more", { type: "button", "data-k": "d", onclick: () => { r.d = !r.d; changed(r, true); focus(r, "d"); } }, r.d ? "The same amount each time" : "The amount is different at different times"),
      press("How often", Object.entries(OFTEN).map(([k, v]) => [k, v[0]]), (v) => r.o === v, (v) => { r.o = v; }, "o-"), ...(r.o === "some" ? [f("Which days, as written", type(r, "x"), "Printed in the largest letters")] : r.o === "need" ? [f("When it is needed, as written", type(r, "x"), "If the prescription says so")] : []), press("When", TIMES.map(([k, n]) => [k, n]), (k) => r.w[k], (k) => { r.w[k] = !r.w[k]; }, "w-"), press("Food, if written", Object.entries(FOOD).map(([k, v]) => [k, v[0]]), (k) => r.f === k, (k) => { r.f = r.f === k ? "" : k; }, "f-"), f("Until", u, "Only if there is an end date"), f("Note", type(r, "note"), "Anything else as written, such as an exact time"), el("div.md-notes"), el("div.md-acts", {}, go, kb("Move up", () => move(-1), { "data-k": "up", disabled: i === 0 }), kb("Move down", () => move(1), { "data-k": "down", disabled: i === d.rows.length - 1 }), kb("Take it out", () => take(r)))];
  }
  /** A changed line has to be read again. again: the boxes of the line change too. */
  function changed(r, again) { done.delete(r); if (again) one(r); rule.hidden = !filled(); edited(!again); for (const x of d.rows) if (x !== r && open !== x) { const li = lis.get(x); if (li) notes(x); } notes(r); }
  function take(r) { const i = d.rows.indexOf(r), had = used(r), near = d.rows[i - 1]; d.rows.splice(i, 1); open = null; draw(); edited(); if (!had) return addB.focus(); tell(`“${name(r)}” was taken out.`, () => { d.rows.splice(near && d.rows.includes(near) ? d.rows.indexOf(near) + 1 : 0, 0, r); draw(); edited(); focus(r, "c"); }, near); said0.querySelector("button").focus({ preventScroll: true }); }

  /* 2. The rest of the paper */
  const text = (k, l, h) => { const i = el("input", { type: "text", autocomplete: "off", autocorrect: "off", spellcheck: "false", oninput: () => { d[k] = i.value; edited(true); } }); i.value = d[k]; const b = field(l, i, h); b.classList.add("wide"); return { i, b }; }, who = text("who", "Who the medicines are for", "Printed on every sheet"), by = text("by", "Who wrote this chart out", "Printed at the bottom"), nameless = el("p.note", { hidden: true, role: "status" }, "No name of the person yet. If two people at home take medicines, two charts can be mixed up. A line to fill in by hand is printed.");
  const lang = choice("Words on the chart", [["both", "English and हिन्दी"], ["en", "English"], ["hi", "हिन्दी"]], d.lang, (v) => { d.lang = v; edited(); }), days = choice("Boxes to tick", [[0, "None"], [7, "7 days"], [15, "15 days"], [30, "30 days"]], d.days, (v) => { d.days = v; face(); edited(); }), first = el("input", { type: "date", value: from, max: "9999-12-31", oninput: () => { if (ISO.test(first.value)) { from = first.value; edited(true); } } }), firstB = field("First day", first), face = () => { firstB.hidden = !d.days; tickNote.hidden = !d.days; }, tickNote = el("p.small", {}, "Printed on separate sheets. Medicines that are not for every day get lines for the dates instead of boxes.");
  const paper = paperPick(d.paper, (v) => { d.paper = v; edited(); }), pn = () => PAPERS[d.paper][0];
  const s2 = el("section.step", {}, el("h2", {}, "2. On the chart"), who.b, by.b, nameless, el("b.md-lab", {}, "Words on the chart"), lang.box, el("p.small", {}, "Morning, Night and the other fixed words. What you type is printed as typed, not translated."), el("b.md-lab", {}, "Boxes to tick for each day"), days.box, firstB, tickNote, el("b.md-lab", {}, "Paper"), paper.box);

  /* 3. Keeping it: only when asked, because it says something about a person's health */
  const keepI = el("input", { type: "checkbox", onchange: () => setKeep(keepI.checked) }), keepF = field("Keep this chart in this browser", keepI, "This is health information. Anyone who uses this browser could open it."), keepNote = el("p.small", { role: "status" }), file = el("input.vh", { type: "file", accept: ".json", tabindex: "-1", "aria-hidden": "true", onchange: () => { const x = file.files[0]; file.value = ""; if (x) restore(x); } }), backB = kb("Back up", backup), wipeB = kb("Clear the chart", wipe), odd = el("p.bad", { role: "alert", hidden: true }), said1 = el("p.md-said", { role: "status", hidden: true }); keepF.classList.add("ck");
  const s3 = el("section.step", {}, el("h2", {}, "3. Keep it for next time"), keepF, keepNote, el("p.acts", {}, backB, kb("Restore a backup", () => file.click()), wipeB, file), said1, odd);

  /* The paper */
  const stage = el("div.ct-paper.md-paper", { tabindex: "0", role: "group", "aria-label": "Preview" }), info = el("p.small", { role: "status" }), side = el("section.step.ct-side", {}, el("h2", { tabindex: "-1" }, "The chart"), info, stage), alert = el("div.md-alert", { role: "alert", hidden: true }), told = el("p.md-told", { role: "status", hidden: true });
  const seeB = button("See it", () => { side.scrollIntoView({ block: "start", behavior: calm() }); side.firstChild.focus({ preventScroll: true }); }, ".ghost.md-see"), go = el("button.btn", { type: "button", onclick: () => { const s = step(); s.go ? s.go() : run(print); } }), saveB = button("Make PDF", () => run(save), ".ghost.md-save"), plate = el("div.plate.work.ct-work.md-work", {}, alert, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2, s3), side), el("section.step.run", {}, told, el("p.acts", {}, go, seeB, saveB), m.box)); root.append(plate, res);
  /** What stands between now and the printed chart. No go: nothing. */
  function step() {
    const v = rows(), bad = v.filter((r) => state(r).must.length), left = v.filter((r) => !done.has(r)); if (!v.length) return { t: "Write the first medicine", go: () => show1(d.rows[0] || (add(), d.rows[0]), "t") }; if (bad.length) return { t: bad.length === 1 ? "Finish 1 line" : `Finish ${bad.length} lines`, go: () => show1(bad[0], state(bad[0]).must[0][1]) }; const long1 = [[who, "who"], [by, "by"]].find(([, k]) => clean(d[k]).length > 80);
    if (long1) return { t: "Make the name shorter", go: () => long1[0].i.focus() }; if (!clean(d.by)) return { t: "Say who wrote it out", go: () => { by.i.focus(); by.i.scrollIntoView({ block: "center", behavior: calm() }); } }; if (left.length) return { t: `Check ${left.length} ${left.length === v.length ? "" : "more "}${left.length === 1 ? "line" : "lines"}`, go: () => { if (open) show1(null); focus(left[0], "ok"); lis.get(left[0]).scrollIntoView({ block: "center", behavior: calm() }); } }; return { t: "Print the chart" };
  }
  function label() { const s = step(); go.textContent = s.t; go.disabled = working || !ready; saveB.hidden = !!s.go; saveB.disabled = working || !ready; seeB.disabled = !filled(); plate.classList.toggle("md-ready", !s.go); nameless.hidden = !filled() || !!clean(d.who); }

  /* Storage. A chart kept in another tab, or one that could not be read, is never written over unasked. */
  const timers = {}; function soon(k, fn, ms) { clearTimeout(timers[k]); timers[k] = setTimeout(() => { timers[k] = 0; fn(); }, ms); } const packed = () => JSON.stringify({ app: KEY, v: 1, ...d, rows: rows() }), stored = () => { try { return localStorage.getItem(KEY); } catch { return null; } };
  function keep() {
    clearTimeout(timers.keep); timers.keep = 0; if (!keeping || unread || gone) return keepSay(); if (stored() !== last) return changedElsewhere();
    try { if (some()) { const s = packed(); localStorage.setItem(KEY, s); last = s; } else { localStorage.removeItem(KEY); last = null; } shut = false; } catch { shut = true; } keepSay();
  }
  async function setKeep(on) {
    if (!on) { keeping = false; clearTimeout(timers.keep); timers.keep = 0; try { localStorage.removeItem(KEY); last = null; tell1("The chart is no longer kept in this browser. It is still on this page."); } catch { say(odd, "This browser did not let the kept chart be removed."); } return keepSay(); }
    const now = stored(); if (now != null && now !== last && !(await dialog("Another chart is kept in this browser", el("p", {}, "It was kept from another tab. Only one chart can be kept here."), [{ label: "Replace it with this one", value: () => true }, { label: "Leave it", ghost: true, value: () => null }]))) { keepI.checked = false; return; } said1.hidden = true; last = stored(); keeping = true; keep();
  }
  function keepSay() {
    keepI.checked = keeping; keepI.disabled = unread || gone; backB.hidden = wipeB.hidden = !some(); say(keepNote, unread || gone ? "" : keeping && shut ? "This browser does not keep the chart. Make a backup before you close the page." : keeping ? `Kept on this device only. ${d.back ? `Last backup: ${said(iso(new Date(d.back)))}.` : "No backup yet."}` : "Not kept. It goes away when you close this page. A backup is a file you keep yourself.");
    alert.hidden = !(unread || gone); if (unread) alert.replaceChildren(el("p", {}, "The medicine chart kept in this browser could not be read. It has not been changed, and nothing new is kept until you choose."), el("p.acts", {}, kb("Save what is there as a file", () => download(new Blob([raw], { type: "application/json" }), "medicine-chart-unread.json")), kb("Start a new chart", () => { unread = false; last = stored(); keep(); }), kb("Restore a backup", () => file.click())));
    if (gone) alert.replaceChildren(el("p", {}, "The medicine chart was removed from this browser in another tab. What you see is now only on this page."), el("p.acts", {}, kb("Save a backup", backup), kb("Keep this chart", () => { gone = false; last = stored(); keep(); if (shut) say(odd, "This page has stopped saving. Save a backup, then reload the page."); })));
  }
  function changedElsewhere() {
    const now = stored(); if (now === last) return; clearTimeout(timers.keep); timers.keep = 0; if (now == null) { last = null; if (keeping && some()) gone = true; else keeping = false; return keepSay(); } let v; try { v = JSON.parse(now); } catch { /* below */ } if (!fits(v)) return; if (!keeping && filled()) return; // this tab keeps nothing, so it goes its own way
    const was = JSON.stringify({ ...d, rows: rows() }), had = filled(), mine = packed(); last = now; gone = unread = false; keeping = true; if (now === mine) return keepSay(); all(sound(v)); tell("The chart was changed in another tab, so this page shows the new one. Read every line again.", had && (() => { all(JSON.parse(was)); edited(); }));
  }
  addEventListener("pagehide", () => { if (timers.keep) keep(); }); addEventListener("storage", (e) => { if (e.key === KEY || e.key === null) changedElsewhere(); });
  addEventListener("beforeunload", (e) => { if (dirty && filled() && (!keeping || shut || gone || unread)) e.preventDefault(); });
  /** Takes over a whole chart. Every line has to be checked again. */
  function all(v) { Object.assign(d, v); who.i.value = d.who; by.i.value = d.by; lang.set(d.lang, true); days.set(d.days, true); paper.set(d.paper, true); open = null; hush(); if (!d.rows.length) d.rows.push((open = ROW())); face(); draw(); keepSay(); edited(false, true); }
  const tell1 = (t, undo) => { say(odd); said1.replaceChildren(el("span", {}, t), ...(undo ? [el("button.lnk", { type: "button", onclick: () => { said1.hidden = true; undo(); } }, "Undo")] : [])); said1.hidden = false; };
  function backup() { d.back = Date.now(); const n = `medicine-chart-backup-${day()}.json`; download(new Blob([packed()], { type: "application/json" }), n); dirty = false; keep(); tell1(`Backup made: ${n}. Check that it is in your Downloads. It is not locked, so keep it where only you can open it.`); }
  async function restore(x) {
    said1.hidden = true; say(odd); let v; try { v = JSON.parse((await x.text()).replace(/^\ufeff/, "")); } catch { /* said below */ } if (!fits(v)) return say(odd, `“${x.name}” is not a backup of a medicine chart. Nothing was changed.`); const n = (l) => plural(l.length, "medicine");
    if ((filled() || unread) && !(await dialog("Replace the chart on this page?", el("p", {}, `Here: ${unread ? "a chart that could not be read" : n(rows())}. In the backup: ${n(v.rows)}. The backup takes the place of what is here.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return;
    const was = sound({ ...d, rows: rows() }), lost = unread; if (unread || gone) last = stored(); unread = gone = false; all(sound(v)); keep(); tell1(`Backup restored: ${n(rows())}. ${keeping ? "" : "It is not kept in this browser unless you tick the box above. "}Read every line against the prescription.`, !lost && was.rows.length ? () => { all(was); keep(); } : null);
  }
  function wipe() { const was = sound({ ...d, rows: rows() }); all(EMPTY()); dirty = false; keep(); tell1("The chart was cleared. Backups and saved PDFs stay where they are.", () => { all(was); dirty = true; keep(); }); }

  /* Showing */
  const letters = async () => { if (ready && (d.lang !== "en" || HINDI.test(JSON.stringify(d)))) await needHindi().catch(() => {}); memo.clear(); };
  function edited(typed, quiet) { if (typed && said0.isConnected) hush(); if (typed) said1.hidden = true; if (!quiet) { dirty = true; if (keeping) soon("keep", keep, 400); else keepSay(); } if (!res.hidden) res.hidden = true; told.hidden = true; if (!m.box.hidden && !working) m.done(); busy(filled()); label(); cancelAnimationFrame(raf); if (typed) soon("show", show, 180); else raf = requestAnimationFrame(show); }
  async function show() {
    if (!ready) return; const me = ++seq; await letters(); if (me !== seq) return; let p; try { p = layout(d, day(), from); } catch (e) { stage.replaceChildren(); if (!(e instanceof UserError)) console.error(e); return say(info, e instanceof UserError ? e.message : "This chart could not be laid out."); }
    const w = stage.clientWidth - 24, tall = matchMedia("(min-width:900px)").matches ? max(320, innerHeight * 0.68) : 1e4, k = min(w / p.W, tall / p.H); if (!(k > 0)) return; const q = min(3, max(1.5, devicePixelRatio || 1)) * k, N = p.pages.length;
    stage.replaceChildren(...p.pages.map((items, i) => { const c = el("canvas", { role: "img", "aria-label": `Sheet ${i + 1} of ${N}` }); c.width = round(p.W * q); c.height = round(p.H * q); c.style.width = p.W * k + "px"; const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, {}, q); return c; }));
    say(info, p.sample ? "An empty chart. Your medicines appear here as you type." : `${plural(N, `${pn()} sheet`)}.${N > 1 ? ` Each one says which sheet it is, such as Sheet 1 of ${N}.` : ""}${p.n > 1 ? ` The chart needs ${p.n} sheets to stay large.` : ""}`);
  }
  let wide0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - wide0) > 2) { wide0 = stage.clientWidth; show(); } }).observe(stage);

  /* Making the paper */
  async function run(what) {
    if (working || step().go) return; working = true; plate.inert = true; label(); told.hidden = true; m.set(0.05, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); let o, n, err; const now = day();
    try { await letters(); const p = layout(d, now, from); n = p.pages.length; o = out(`Medicine chart ${said(now)}.pdf`, await makePdf({}, { W: p.W, H: p.H, fixed: [], each: (q) => q.items, title: `Medicine chart ${said(now)}` }, p.pages.map((items) => ({ name: "", items })), new Map(), (i) => m.set(i / n, `Sheet ${i} of ${n}`)), { of: [] }); m.done(); } catch (e) { err = e; } // of: no photo of a prescription goes along to "Earlier versions"
    working = false; plate.inert = false; label(); if (err) { m.fail(err, false); return go.focus(); } await what(o, n, now);
  }
  function save(o, n, now) { results(res, [o], { note: `${plural(rows().length, "medicine")} on ${plural(n, `${pn()} sheet`)}, dated ${said(now)}. Print it on ${pn()}. Throw away older charts.` }); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() }); }
  /** A computer prints from here. A phone gets its own list, where Print often is, or the file. */
  let url = ""; async function print(o, n, now) {
    const phone = navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent)), f = new File([o.blob], o.name, { type: "application/pdf" }), sheets = n > 1 ? ` All ${n} sheets belong together.` : "";
    if (phone && navigator.canShare?.({ files: [f] })) { say(told, `Choose Print in the list. If it is not there, press Make PDF, then print that file on ${pn()}.${sheets}`); try { await navigator.share({ files: [f] }); return; } catch (e) { if (e.name === "AbortError") return; } } if (phone) { save(o, n, now); return say(told, `This browser cannot print from here. Press Download below and print that file on ${pn()}.`); }
    document.querySelector(".md-print")?.remove(); URL.revokeObjectURL(url); url = URL.createObjectURL(o.blob); const fr = el("iframe.md-print", { src: url, title: "Chart to print", tabindex: "-1" }), no = "press Make PDF, then print that file."; say(told, `Print on ${pn()}. If no print window opens, ${no}${sheets}`); fr.onload = () => setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { say(told, `This browser did not open its print window. Please ${no}`); } }, 300); document.body.append(fr);
  }

  if (!d.rows.length) d.rows.push((open = ROW())); draw(); face(); busy(filled()); keepSay(); label(); (async () => { await start(); ready = true; draw(); await show(); label(); root.dataset.meds = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page."), false); });
  /** From the desk: a photo or PDF of the prescription to look at, or a backup. */
  return { take(fs) { const x = [...fs], j = x.find((q) => /\.json$/i.test(q.name)); if (j) restore(j); else { photoD.open = true; dz.take(x); } } };
}
/** For checks. */
export { layout, look, against, fits, wrap, ROW, EMPTY };
export default { "medicine-chart": { mount } };
