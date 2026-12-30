// Bills to expense claim: photos and PDFs of bills, a date and an amount typed for each, then one PDF (claim sheet, then every bill numbered to match its row) and an Excel table.
// All money is whole paise, or the smallest part of the one currency of the claim. What the reader finds in a bill is only offered as a button; nothing is filled in by itself.
// The unfinished claim, bills included, is kept in IndexedDB "pdfbachat-claim" until it is cleared.
import { L, el, $, uid, out, openJs, openLib, intake, savePdf, readPage, rows, render, visual, drawLine, measure, toBlob, toBytes, canvasOf, download, plural, size, stem, esc, tick, PAPERS, paperHere, paperOf, paperSize, UserError } from "./core.js";
import { dropzone, fields, field, meter, results, busy, toast, dialog, askPassword, errorText } from "./ui.js";
import { button, choice, paperPick, put } from "./kit.js";
import { purse, recount, currencies, usual, known } from "./currency.js";

/* ---------- Money and dates ---------- */
const MOST = 1e11, DAY = 864e5, MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
/** "₹1,23,456.50", "Rs 340/-" -> paise. NaN when it is not a plain amount, null when nothing was typed. No fractions are ever added up. */
export function paise(s) {
  s = String(s ?? "").replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).trim().replace(/^(₹|rs\.?|inr)\s*/i, "").replace(/\s*(\/-|\/=)$/, "").trim(); if (!s) return null;
  const m = s.match(/^(\d+|\d{1,3}(?:,\d{2})*,\d{3}|\d{1,3}(?:,\d{3})+)(?:\.(\d{0,2}))?$/); if (!m) return NaN;
  const v = +m[1].replace(/,/g, "") * 100 + +(m[2] || "").padEnd(2, "0"); return v < MOST ? v : NaN;
}
/** 12345650 -> "1,23,456.50" */
export const rupees = (p) => (p < 0 ? "-" : "") + Math.floor(Math.abs(p) / 100).toLocaleString("en-IN") + "." + String(Math.abs(p) % 100).padStart(2, "0");
const short = (p) => rupees(p).replace(/\.00$/, "");
const RS = { code: "INR", name: "rupees", sign: "₹", tag: "Rs", dec: 2, read: paise, plain: rupees, cell: rupees, typed: short, show: (p) => "₹" + short(p), full: (p) => "₹" + rupees(p), paper: (p) => "Rs " + rupees(p), such: (n) => `${n} or ${n}.50` };
/** The one currency of a claim. A claim that does not name one is in rupees, as all were before there was a choice. way: whose commas its typed amounts have. */
const coinOf = (s) => (s.money ? purse(s.money, s.way) : RS);
/** A line of a bill that is not in rupees, its numbers written as 1,234.50 and its own sign as ₹, so that one reader does for all. A last part of three digits is read the way this person writes. */
function plainer(t, C) {
  const own = ownOf(C), wide = C.plain(1e9).includes("\u00a0") ? "\u00a0\u202f " : "", D = C.typed(1.5 * 10 ** C.dec)[1];
  return t.replace(new RegExp(`(?<![\\w.,/:-])(?:(${own})\\s*)?(\\d+(?:[.,'’${wide}]\\d{3})*(?:[.,]\\d{1,2})?)(?:\\s*(${own}))?(?![\\w%:]|[.,/-]\\d)`, "g"), (_, a, n, b) => { const m = new RegExp(C.dec > 2 ? `^(.*)[.,](\\d{1,2})$|^(.*)[${D}](\\d{3})$` : "^(.*)[.,](\\d{1,2})$").exec(n), w = (m ? m[1] ?? m[3] : n).replace(/\D/g, ""), q = m ? m[2] ?? m[4] : ""; return (a || b ? "₹" : "") + (/\D/.test(m ? m[1] ?? m[3] : n) ? (+w).toLocaleString("en-US") : w) + (q && (C.dec || +q) ? "." + q : ""); });
}
const ownOf = (C) => [C.sign, C.code].map((x) => x.replace(/[$.\/]/g, "\\$&")).join("|");
const today = () => { const d = new Date(); return new Date(d - d.getTimezoneOffset() * 6e4).toISOString().slice(0, 10); };
const longDate = (d) => { const [y, m, q] = d.split("-").map(Number); return `${q} ${MON[m - 1]} ${y}`; }, dmy = (d) => (d ? longDate(d) : "");
const isDate = (d) => /^\d{4}-\d\d-\d\d$/.test(d) && +d.slice(0, 4) > 1999 && +d.slice(0, 4) < 2100;

/* ---------- What a bill seems to say ---------- */
const NUMBER = /(?<![\w.,/:-])(₹|rs\.?|inr|r(?=\d))?\s*((?:\d{1,3}(?:,\d{2,3})+|\d{1,7})(?:\.\d{1,2})?)(?![\w%:]|\/(?!-)|[.,-]\d)/gi;
const HEADS = /\b(qty|quantity|rate|price|items?|particulars|description|hsn|sac|mrp|disc|unit|s\.?\s?no|sl|amount|value|tax)\b/g;
const BEST = /grand\s*total|net\s*(payable|amount|amt|total|bill|pay|value)|(amount|amt|total)\s*(payable|paid|due|charged|to\s*(be\s*)?pa(y|id))|payable|to\s*pay\b|you\s*paid|(final|bill|invoice|order|booking|payment)\s*(amount|amt|total|value)|total\s*(amount|amt|fare|bill|value|price|charges?|cost|invoice|rs|inr|₹|paid|incl|after)/;
const SOME = /\b(amount|amt|fare|fees?|charges?|toll|rent|sale|paid|sum of|debited|sent)\b/;
const NEVER = /sub\s*-?\s*total|total\s*(no|qty|quantity|items?|pcs|tax|gst|discount|savings?|km|distance|time|hours?|mrp|weight|points|taxable|units?|lit)|taxable|sav(ed|ings?)|round|[csi]gst|\bvat\b|\bcess\b|discount|\bdisc\b|tender|\bchange\b|balance|opening|closing|previous|wallet|points|deposit|advance|refund|before\s*tax|tax\s*(amount|amt|total)|cash\s*(received|given|recd)|received\s*cash|credit\s*limit|insured|\bmin(imum)?\b/;
const CODES = /\b(gst\s?in|gst\s*no|phone|ph|mob(ile)?|tel|contact|(invoice|bill|receipt|order|txn|transaction|booking|ticket|token|table|room|vehicle|ref(erence)?|serial|memo|kot|challan|pump|nozzle|card|a\/?c|account|customer|train|flight|pnr|upi)\s*(id|no|num|number|#)|utr|rrn|fssai|pan|cin|tin|hsn|sac|pnr|pin\s?code|lic)\b/;
const ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(" "), TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split(" ");
/** "Rupees One Thousand Forty and Paise Fifty Only", or with "Fifty Paise" -> 104050, or null. A single word it does not know makes the whole line void. */
export function wordsToPaise(s) {
  const all = s.toLowerCase().replace(/fourty/g, "forty").match(/[a-z]+/g) || [], part = (ws) => {
    let sum = 0, at = 0, n = 0; for (const w of ws) { const i = ONES.indexOf(w), t = TENS.indexOf(w); if (i >= 0) { if (at % 10 || (i > 9 && at % 100)) return null; at += i; } else if (t >= 0) { if (at % 100) return null; at += 20 + t * 10; } else if (/^hundreds?$/.test(w)) at = (at || 1) * 100; else if (/^thousands?$/.test(w)) { sum += (at || 1) * 1e3; at = 0; } else if (/^(lakhs?|lacs?)$/.test(w)) { sum += (at || 1) * 1e5; at = 0; } else if (/^crores?$/.test(w)) { sum += (at || 1) * 1e7; at = 0; } else return null; n++; } return n ? sum + at : null; };
  const known = (w) => ONES.includes(w) || TENS.includes(w) || /^(hundred|thousand|lakh|lac|crore)s?$/.test(w), a = all.findIndex(known); if (a < 0) return null;
  let b = a; while (b < all.length && (known(all[b]) || /^(and|rupees?|paisa|paise|rs)$/.test(all[b]))) b++;
  if (!all.slice(0, a).concat(all[b]).some((w) => /^(rupees?|rs|inr|only|words?)$/.test(w))) return null;
  let run = all.slice(a, b).filter((w) => w !== "and" && w !== "rs"), p = 0; const k = run.findIndex((w) => /^pais/.test(w)), r = run.findIndex((w) => /^rupee/.test(w));
  if (/^pais/.test(run.at(-1))) { const cut = r >= 0 ? r : null; if (cut == null) { const t = run.slice(0, -1), i = all.slice(a, b).lastIndexOf("and") > 0 ? t.length - (b - a - 2 - all.slice(a, b).lastIndexOf("and")) - 1 : t.findLastIndex((w) => /^(hundred|thousand|lakh|crore)/.test(w)); p = part(t.slice(i + 1)); run = t.slice(0, i + 1); if (p > 99) return null; } else { p = part(run.slice(cut + 1, -1)); run = run.slice(0, cut); } }
  else if (/^pais/.test(all[a - 1] || "")) { p = r < 0 && k < 0 ? part(run) : null; run = ["zero"]; } else if (k > 0) { p = part(run.slice(k + 1)); run = run.slice(0, k).filter((w) => !/^rupee/.test(w)); } else run = run.filter((w) => !/^rupee/.test(w));
  const v = part(run); return v == null || p == null || p > 99 ? null : v * 100 + p;
}
const WORLD = "USD EUR GBP AED SGD THB MYR JPY AUD CAD CHF HKD CNY NPR LKR BDT IDR VND SAR QAR OMR KWD BHD NZD KRW TRY".split(" "), SIGN = { $: "USD", "€": "EUR", "£": "GBP" };
function foreign(ls, C) {
  if (C !== RS) { // the same, for a claim in another currency
    const all = ls.map((l) => l.t).join("\n"), W = [...WORLD, "INR"].filter((x) => x !== C.code).join("|"), code = all.match(new RegExp(`\\b(${W})\\b\\s*:?\\s*\\d|\\d\\s*(${W})\\b`)), signs = Object.entries({ ...SIGN, "₹": "INR" }).filter(([x]) => !C.sign.includes(x)), sign = signs.find(([x]) => new RegExp(`\\${x}\\s?\\d|\\d\\s?\\${x}`).test(all)) || (C.sign !== "Rs" && /\brs\.?\s*\d/i.test(all) && ["", "INR"]), here = new RegExp(`(?<!\\p{L})(?:${ownOf(C)})\\s*\\d|\\d\\s*(?:${ownOf(C)})(?!\\p{L})`, "u").test(all);
    const cur = code ? code[1] || code[2] : sign && !here ? sign[1] : null; return cur ? { cur, here, unsure: !code } : null;
  }
  const all = ls.map((l) => l.t).join("\n"), code = all.match(new RegExp(`\\b(${WORLD.join("|")})\\b\\s*:?\\s*\\d|\\d\\s*(${WORLD.join("|")})\\b`)), sign = all.match(/([$€£])\s?\d|\d\s?([€£])/), here = /₹|\brs\.?\s*\d|\binr\b|gstin|\b[cs]?gst\b|\brupees?\b|\bupi\b/i.test(all); // a photographed ₹ is often read as £
  const cur = code ? code[1] || code[2] : sign && !here ? SIGN[sign[1] || sign[2]] : null; return cur ? { cur, here, unsure: !code } : null;
}
/** Lines [{t, size}] from top to bottom -> {amounts: [{p, from}], dates: [{d, from}], cur}. The likeliest first; a second one only when it is nearly as likely. */
export function findIn(lines, photo = false, now = today(), C = RS) {
  const ls = lines.map((l) => ({ ...l, t: l.t.replace(/(\d) ([.,]\d\d\d?)(?!\d)/g, "$1$2").replace(/(\d,) (\d{3})(?!\d)/g, "$1$2").replace(/(\d\.) (\d\d)$/, "$1$2").replace(/(\d,\d{3}) (\d\d)$/, "$1.$2").replace(/\s+/g, " ").trim() })).filter((l) => l.t), out = foreign(ls, C), unit = 10 ** C.dec, NUM = C.dec > 2 ? new RegExp(NUMBER.source.replace("\\d{1,2})?)(?!", "\\d{1,3})?)(?!"), "gi") : NUMBER, sum = (t) => (C === RS ? paise(t) : Math.round(+t.replace(/,/g, "") * unit));
  if (C !== RS) for (const l of ls) { l.o = l.t; l.t = plainer(l.t, C); }
  for (const l of ls) {
    l.low = l.t.toLowerCase().replace(/(?<=[a-z])0(?=[a-z])/g, "o").replace(/(?<=[a-z])[1|](?=[a-z])/g, "l"); l.nums = [];
    for (const m of l.t.matchAll(NUM)) { const p = sum(m[2]); if (p > 0 && (m[1] || /[.,]/.test(m[2]) || !/(card|ending|a\/?c|x|\*|km|no|id)\W*(\w+\W+)?$/i.test(l.t.slice(0, m.index)))) l.nums.push({ p, at: m.index, cur: !!m[1], dot: /\.\d{2,3}$/.test(m[2]), comma: m[2].includes(","), raw: m[2] }); }
    l.head = new Set(l.low.match(HEADS)).size > 1; l.id = CODES.test(l.low); l.best = BEST.test(l.low); l.never = NEVER.test(l.low) && !/grand|payable|net\s*(amount|amt|total)/.test(l.low); l.letters = l.low.replace(/\b(rs|inr)\b/g, "").replace(/[^a-z]/g, "").length;
  }
  const sizes = ls.map((l) => l.size || 0).sort((a, b) => a - b), mid = sizes[sizes.length >> 1] || 1, money = ls.flatMap((l) => (l.id ? [] : l.nums.filter((n) => n.dot || n.cur || n.comma).map((n) => n.p))), top = Math.max(0, ...money);
  const taxes = ls.filter((l) => /[csi]gst|\btax\b|\bvat\b|round|service\s*charge/.test(l.low) && !BEST.test(l.low)).flatMap((l) => l.nums.slice(-1).map((n) => n.p)), base = ls.filter((l) => /sub\s*-?\s*total|taxable|before\s*tax/.test(l.low)).flatMap((l) => l.nums.slice(-1).map((n) => n.p)), adds = new Set();
  for (const b of base) { const s = b + taxes.reduce((a, x) => a + x, 0); adds.add(s); adds.add(Math.round(s / unit) * unit); }
  const said = C !== RS ? [] : ls.flatMap((l, i) => [wordsToPaise(l.t), i + 1 < ls.length ? wordsToPaise(l.t + " " + ls[i + 1].t) : null]).filter((p) => p >= 1000), got = new Map();
  const offer = (n, score, from) => {
    if (!n.cur && !n.dot && !n.comma) { score -= n.raw.length > 5 ? 60 : n.raw.length > 4 ? 20 : 0; if (/^(19|20)\d\d$/.test(n.raw)) score -= 25; }
    score += (n.cur ? 8 : 0) + (n.dot ? 6 : 0) + (said.includes(n.p) ? 60 : 0) + (adds.has(n.p) ? 25 : 0) + (n.p === top ? 8 : 0) + (money.filter((p) => p === n.p).length > 1 ? 8 : 0) - (C === RS && n.p > 5e7 ? 15 : 0);
    if (!(got.get(n.p)?.score >= score)) got.set(n.p, { p: n.p, score, from, sure: said.includes(n.p) || adds.has(n.p) });
  };
  ls.forEach((l, i) => {
    if (l.head && !/grand|payable|\bnet\b/.test(l.low) && !(l.best && l.nums.length)) return;
    const w = l.never ? 0 : /grand|payable|net\s*(amount|amt|total|bill|value)|you\s*paid/.test(l.low) ? 110 : l.best ? 98 : /\btota[l1i]\b/.test(l.low) ? 76 : /^net\b/.test(l.low) && !/w(eigh)?t/.test(l.low) ? 70 : SOME.test(l.low) && !l.id ? 45 : 0; if (!w) return;
    const at = l.low.search(BEST) >= 0 ? l.low.search(BEST) : l.low.search(/tota[l1i]/) >= 0 ? l.low.search(/tota[l1i]/) : 0; let ns = l.nums.filter((n) => n.at >= at), from = l;
    // "Total" on one line and the figure on the next.
    if (!ns.length && !l.nums.length) for (const k of [i + 1, i + 2]) { const q = ls[k]; if (!q || q.letters > 3) break; if (q.nums.length) { ns = q.nums; from = q; break; } }
    if (!ns.length) ns = l.nums; const good = ns.filter((n) => n.cur || n.dot || n.comma), n = (good.length ? good : ns).at(-1); if (!n) return;
    offer(n, w + (6 * i) / ls.length - (from === l ? 0 : 6), from === l ? l.o || l.t : `${l.o || l.t} ${from.o || from.t}`);
  });
  // No line says "total": a figure printed large, as on a payment screen, or the largest one with a rupee sign.
  for (const l of ls) if (!l.never && !l.id && !/\bcash\b|\breturn\b/.test(l.low)) for (const n of l.nums) if (n.cur || n.dot || n.comma) { const big = (l.size || 0) / mid; if (big > 1.5) offer(n, 44 + Math.min(20, big * 4), l.o || l.t); else if (n.p === top) offer(n, n.cur ? 26 : 18, l.o || l.t); }
  const pick = (m, gap) => { const v = [...m.values()].sort((a, b) => b.score - a.score); return v[0]?.score >= 30 ? v.filter((x, i) => i < 2 && x.score >= v[0].score - gap) : []; };
  const dates = new Map(), t0 = Date.parse(now), add = (y, m, d, l, m0) => {
    y = +y; if (y < 100) y += 2000; const iso = `${y}-${String(m).padStart(2, "0")}-${String(d).padStart(2, "0")}`, t = Date.parse(iso); if (!(t && new Date(t).toISOString().slice(0, 10) === iso)) return; const off = (t - t0) / DAY; if (off < -1200 || off > 370) return;
    const pre = l.low.slice(Math.max(0, m0 - 26), m0), sc = 40 + (/\b(date|dt|dated|on)\b/.test(pre) ? 40 : 0) + (/invoice|bill|journey|receipt|travel|depart|txn|paid/.test(pre) ? 12 : 0) + (/\d{1,2}[:.]\d\d/.test(l.low.slice(m0 + 6)) ? 10 : 0) - (/due|valid|expir|\bexp\b|mfg|pkd|best|print|dob|birth|fssai|w\.?e\.?f|since|estd|return|check\s*-?\s*(in|out)|delivery|expected|event|departure date|next|period|from|upto|\bto\b/.test(pre) ? 45 : 0) - (off > 1 ? 25 : 0) - (off < -400 ? 15 : 0);
    if (!(dates.get(iso)?.score >= sc)) dates.set(iso, { d: iso, score: sc, from: l.t });
  }, mon = (s) => MON.findIndex((x) => x.toLowerCase().startsWith(s.toLowerCase().slice(0, 3))) + 1, M = "(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*";
  for (const l of ls) {
    for (const m of l.low.matchAll(/(?<![\d.,/-])(\d{1,2})\s?([/.-])\s?(\d{1,2})\s?\2\s?(20\d\d|\d\d)(?![\d/-])/g)) { if (+m[3] > 12) add(m[4], m[1], m[3], l, m.index); else { add(m[4], m[3], m[1], l, m.index); if (+m[1] <= 12 && m[1] !== m[3] && m[2] === "/" && paperHere() === "letter") add(m[4], m[1], m[3], l, m.index); } } // day first, unless that cannot be. Where people write the month first, both are offered
    for (const m of l.low.matchAll(/(?<!\d)(20\d\d)[/.-](\d{1,2})[/.-](\d{1,2})(?!\d)/g)) add(m[1], m[2], m[3], l, m.index);
    for (const m of l.low.matchAll(new RegExp(`(?<!\\d)(\\d{1,2})(?:st|nd|rd|th)?[\\s/.-]*${M}[\\s/.,'’-]*(20\\d\\d|\\d\\d)(?!\\d|:)`, "g"))) add(m[3], mon(m[2]), m[1], l, m.index);
    for (const m of l.low.matchAll(new RegExp(`(?<![a-z])${M}[\\s.-]*(\\d{1,2})(?:st|nd|rd|th)?[\\s,-]+(20\\d\\d)(?!\\d)`, "g"))) add(m[3], mon(m[1]), m[2], l, m.index);
  }
  const doubt = photo && !!out?.unsure && !out.here, amounts = out && !out.here && !doubt ? [] : pick(got, 10); return { amounts, dates: pick(dates, 5), cur: out?.cur || null, mixed: !!out?.here, doubt };
}
/** Two readings of the same bill. When they differ, both amounts are offered, because either may be the wrong one. */
export function agree(a, b) {
  const x = a.amounts, y = b.amounts, seen = new Set(), all = (!x.length ? y : !y.length ? x : x[0].p === y[0].p ? [x[0]] : y[0].score > x[0].score + 8 ? [y[0], x[0]] : [x[0], y[0]]).filter((q) => !seen.has(q.p) && seen.add(q.p));
  return { ...a, amounts: all, dates: !a.dates.length || (b.dates[0]?.score > a.dates[0].score) ? b.dates : a.dates, cur: a.cur && b.cur, mixed: a.mixed || b.mixed, doubt: a.doubt || b.doubt };
}
const linesOf = (its) => rows(its).map((r) => ({ t: r.segs.map((s) => s.text.trim()).join("  "), size: r.size }));
const TALL = -1; // the first look: the whole paper about 1300 pixels wide
/** Reads a stored bill. turn is how many quarter turns make a photo upright. */
export async function readBill(b, files, C = RS) {
  const todo = b.parts.length > 5 ? [...b.parts.slice(0, 3), ...b.parts.slice(-2)] : b.parts; let turn = 0, scan = false;
  const pass = async (tall) => {
    let lines = []; for (const part of todo) {
      const f = files.get(part.f), pic = f.kind === "pic", d = await openJs(pic ? await asPage(f, part.turn + (part === b.parts[0] ? turn : 0), tall) : new Uint8Array(await f.blob.arrayBuffer()));
      try { const pg = await d.getPage(pic ? 1 : part.p + 1), was = pg.getViewport({ scale: 1 }).rotation, r = await readPage(pg, { langs: "eng" }); lines = lines.concat(linesOf(r.items)); if (pic) scan = true; if (tall === TALL && part === b.parts[0] && r.scanned && r.items.length > 5) turn = ((r.page.getViewport({ scale: 1 }).rotation - was + 360) % 360) / 90; } finally { d.loadingTask.destroy(); }
    } return lines;
  };
  const one = await pass(TALL), find = (l, photo) => findIn(l, photo, today(), C), r = find(one, scan); if (!scan || (r.amounts[0]?.sure && r.dates.length)) return { ...r, turn };
  if (b.parts.length === 1 && !(r.amounts[0]?.score > 70 && r.amounts[0].from.match(/[a-z]{4}/i))) { const got = await bigSum(files.get(todo[0].f), todo[0].turn + turn, C); if (got.length) return { ...r, amounts: r.cur && !r.mixed && !r.doubt ? [] : got, turn }; }
  // Large print and a ₹ beside a figure are often misread. A second look at a smaller size catches many of those.
  let v = agree(r, find(await pass(24), true)); if (!(v.amounts[0]?.score > 70)) v = agree(v, find(await pass(36), true)); return { ...v, turn };
}
/** Lines of print: rows with ink in the middle part of the picture. */
function bandsOf(c) {
  const W = c.width, H = c.height, x0 = Math.round(W * 0.1), x1 = Math.round(W * 0.9), d = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, W, H).data, ink = (x, y) => d[(y * W + x) * 4] < 120, bands = []; let from = -1, sum = 0;
  for (let y = 0; y <= H; y++) { let n = 0; if (y < H) for (let x = x0; x < x1; x++) if (ink(x, y)) n++; if (n > 1) { if (from < 0) { from = y; sum = 0; } sum += n; } else if (from >= 0) { if (y - from > 5) bands.push({ y: from, h: y - from, fill: sum / ((y - from) * (x1 - x0)) }); from = -1; } }
  const hs = bands.map((b) => b.h).sort((a, b) => a - b); return { bands, mid: hs[hs.length >> 1] || 0, ink };
}
/** Print far larger than the rest, such as the sum on a payment screen, defeats the reader. Each such line is cut out and brought to a normal height, once as it is and once without its first sign, which is mostly ₹. */
function largest(c, { bands, mid, ink }) {
  const tall = bands.filter((b) => b.h > mid * 1.45 && b.h < c.height * 0.3 && b.fill < 0.45).sort((a, b) => b.h - a.h).slice(0, 2); if (!tall.length) return null;
  const T = 46, o = el("canvas"); o.width = 1300; o.height = 40 + tall.length * 2 * 110; const q = o.getContext("2d", { willReadFrequently: true }); q.fillStyle = "#fff"; q.fillRect(0, 0, o.width, o.height); q.imageSmoothingQuality = "high"; let Y = 40;
  for (const b of tall) {
    const cols = [], x0 = Math.round(c.width * 0.02), x1 = c.width - x0; for (let x = x0, s = -1; x <= x1; x++) { let on = false; if (x < x1) for (let y = b.y; y < b.y + b.h && !on; y++) on = ink(x, y); if (on && s < 0) s = x; if (!on && s >= 0) { cols.push([s, x]); s = -1; } } if (cols.length < 2) continue;
    const k = T / b.h, last = cols.at(-1)[1], ws = cols.slice(1).map(([a, z]) => z - a).sort((a, z) => a - z), joined = cols[0][1] - cols[0][0] > ws[ws.length >> 1] * 1.45; // the ₹ touches the first figure, so it cannot be cut off
    for (const s of joined ? [cols[0][0]] : [cols[0][0], cols[1][0]]) { q.drawImage(c, s - 2, b.y - 3, last - s + 4, b.h + 6, 60, Y, (last - s + 4) * k, (b.h + 6) * k); Y += 110; }
  }
  return Y > 40 ? o : null;
}
async function bigSum(f, turn, C) {
  const bytes = await asPage(f, turn, 0); if (!bytes) return []; const d = await openJs(bytes);
  const readSum = (t) => (C === RS ? paise(t) : Math.round(+plainer(t, C).replace(/,/g, "") * 10 ** C.dec));
  try {
    const ns = linesOf((await readPage(await d.getPage(1), { langs: "eng" })).items).filter((l) => l.t.replace(/[^a-z]/gi, "").length < 3).map((l) => ({ t: l.t, p: readSum(l.t.replace(/^[^\d]+|[^\d]+$/g, "").replace(/ (?=\d\d$)/, ".")) })).filter((x) => x.p > 0 && x.p < 1e9).slice(0, 2); if (!ns.length) return [];
    // 380 with its first sign and 80 without it: the 3 was most likely a ₹. Two readings that fit in no such way are not worth offering.
    if (ns[1] && ns[0].p !== ns[1].p && C.cell(ns[0].p).replace(/,/g, "").slice(1) !== C.cell(ns[1].p).replace(/,/g, "")) return [];
    return [...new Set(ns.map((x) => x.p).reverse())].map((p) => ({ p, score: 80, from: `the large figure ${C.typed(p)}` }));
  } finally { d.loadingTask.destroy(); }
}
/** A photo made easy to read, as a one-page PDF for the shared reader: the paper alone, light evened out, lines straight, print brought to about tall pixels. TALL: sized by the paper. 0: only the largest print. */
async function asPage(f, turn, tall) {
  const { clean, lean, placed } = await import("./words.js"), { findSheet, develop } = await import("./scan.js"), bit = await createImageBitmap(f.blob); let c = canvasOf(bit, bit.width, bit.height); bit.close();
  // The table around the paper and a slanted view confuse the reader. The photo that is kept is not touched.
  const quad = findSheet(c); if (quad) c = develop({ src: c, quad, rot: 0, filter: "photo" }, Math.max(c.width, c.height));
  c = placed(c, (turn % 4) * 90, 1).c; clean(c); const a = lean(c); if (a) c = placed(c, -a, 1).c;
  const b = bandsOf(c); if (!tall) { if (!(c = largest(c, b))) return null; } else { const k = Math.min(2.5, Math.max(0.4, tall === TALL ? 1300 / Math.min(c.width, c.height) : b.mid > 8 ? tall / b.mid : 0.6), Math.sqrt(9e6 / (c.width * c.height))); if (k < 0.95 || k > 1.05) c = canvasOf(c, c.width * k, c.height * k, "#fff"); }
  const P = await L.lib(), d = await P.PDFDocument.create(), p = d.addPage([c.width / 2.8, c.height / 2.8]), j = await d.embedJpg(await toBytes(c, "image/jpeg", 0.9)); p.drawImage(j, { x: 0, y: 0, width: p.getWidth(), height: p.getHeight() }); c.width = c.height = 0; return d.save();
}

/* ---------- Keeping the unfinished claim ---------- */
const DB = "pdfbachat-claim", CAP = 150 * 1048576;
const inDb = async (mode, fn) => {
  const d = await new Promise((r, j) => { const q = indexedDB.open(DB, 1), late = setTimeout(() => j(new Error("storage did not answer")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onsuccess = () => { clearTimeout(late); r(q.result); }; q.onerror = () => { clearTimeout(late); j(q.error); }; });
  try { return await new Promise((r, j) => { const t = d.transaction("kv", mode), q = fn(t.objectStore("kv")); t.oncomplete = () => r(q?.result); t.onabort = t.onerror = () => j(t.error || new Error("storage is full or blocked")); }); } finally { d.close(); }
};
const blank = () => ({ bills: [], claim: { name: "", why: "", from: "", to: "", adv: "" }, cur: null, kept: [], paper: paperHere(), ...(usual() !== "INR" && { money: usual(), way: purse(usual()).way }) }); // cur is the bill that is open, money the currency
/** Only one open tab may keep the claim, so that two never write over each other. The browser lets go of the lock when the tab closes. */
const holdLock = async () => { if (!navigator.locks) return true; const ask = () => new Promise((r) => navigator.locks.request(DB, { ifAvailable: true }, (l) => { r(!!l); return l && new Promise(() => {}); }).catch(() => r(true))); return (await ask()) || (await new Promise((r) => setTimeout(r, 500)), ask()); };
const text = (v, n = 300) => (typeof v === "string" ? v.slice(0, n) : "");
/** A draft from storage or from a saved copy, with everything that does not fit left out. files: Map id -> {kind, blob, ...} */
function sound(v, files) {
  const s = blank(); if (!v || !Array.isArray(v.bills) || (v.money && !known(v.money))) return null; delete s.money; delete s.way; if (v.money && v.money !== "INR") { s.money = v.money; s.way = purse(v.money, text(v.way, 20)).way; }
  for (const b of v.bills) { const parts = (Array.isArray(b?.parts) ? b.parts : []).filter((p) => files.has(p?.f)).map((p) => ({ f: p.f, p: p.p | 0, turn: (p.turn | 0) & 3, ...(files.has(p.was) && { was: p.was }) })); if (parts.length) s.bills.push({ id: text(b.id, 20) || uid(), name: text(b.name), parts, date: isDate(b.date) ? b.date : "", amt: text(b.amt, 30), type: KINDS.some(([k]) => k === b.type) ? b.type : "", note: text(b.note), read: b.read && Array.isArray(b.read.amounts) && Array.isArray(b.read.dates) ? b.read : null, ...(b.tidy && { tidy: text(b.tidy, 200) }) }); }
  for (const k in s.claim) s.claim[k] = text(v.claim?.[k]); s.cur = s.bills.some((b) => b.id === v.cur) ? v.cur : s.bills[0]?.id || null; s.kept = (Array.isArray(v.kept) ? v.kept : []).filter((x) => typeof x === "string"); s.paper = paperOf(v.paper); return s;
}

/* ---------- Pictures of bills ---------- */
const KINDS = [["Travel", "Travel"], ["Food", "Food"], ["Stay", "Stay"], ["Other", "Other"]], PIXELS = 2.7e6;
const hash = async (b) => (crypto.subtle ? [...new Uint8Array(await crypto.subtle.digest("SHA-256", b))].map((x) => x.toString(16).padStart(2, "0")).join("") : "");
/** A photo is kept once, at a size where small print still reads, and that same copy goes in the PDF. */
async function keepPic(src, w, h) { const k = Math.min(1, Math.sqrt(PIXELS / (w * h)), 4200 / Math.max(w, h)), c = canvasOf(src, w * k, h * k, "#fff"), blob = await toBlob(c, "image/jpeg", 0.78), r = { kind: "pic", blob, w: c.width, h: c.height }; c.width = c.height = 0; return r; }
async function openPic(f) {
  const u = URL.createObjectURL(f), im = new Image(); im.src = u;
  try { await im.decode(); if (!im.naturalWidth) throw 0; return await keepPic(im, im.naturalWidth, im.naturalHeight); } catch (e) { if (e instanceof UserError) throw e; throw new UserError(/hei[cf]/i.test(f.type + f.name) ? `This browser cannot open “${f.name}”. On an iPhone, look under Settings, Camera, Formats and choose Most Compatible, then take the photo again.` : `“${f.name}” could not be opened. It may be damaged, or it is not a picture or a PDF.`); } finally { URL.revokeObjectURL(u); }
}
/** One page of a bill on a canvas, turned as it should be. */
async function pageOn(part, files, most, doc) {
  const f = files.get(part.f); if (f.kind === "pdf") { const d = doc || (await openJs(new Uint8Array(await f.blob.arrayBuffer()))); try { const pg = await d.getPage(part.p + 1), v = pg.getViewport({ scale: 1 }); return await render(pg, { scale: most / Math.max(v.width, v.height), max: 6e6, rotation: (v.rotation + part.turn * 90) % 360 }); } finally { if (!doc) d.loadingTask.destroy(); } }
  const im = await createImageBitmap(f.blob), k = Math.min(1, most / Math.max(im.width, im.height)), w = Math.max(1, Math.round(im.width * k)), h = Math.max(1, Math.round(im.height * k)), c = el("canvas"), side = part.turn % 2; c.width = side ? h : w; c.height = side ? w : h;
  const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; g.translate(c.width / 2, c.height / 2); g.rotate((part.turn * Math.PI) / 2); g.drawImage(im, -w / 2, -h / 2, w, h); im.close(); return c;
}

/* ---------- The PDF and the Excel table ---------- */
const EDGE = 28, BAND = 34, INKED = "#17130F";
const byKind = (bills, C) => KINDS.map(([k]) => { const v = bills.filter((b) => b.type === k); return { k, n: v.length, p: v.reduce((a, b) => a + C.read(b.amt), 0) }; }).filter((x) => x.n);
const tripOf = (c) => (c.from && c.to ? (c.from === c.to ? dmy(c.from) : `${dmy(c.from)} to ${dmy(c.to)}`) : c.from ? `From ${dmy(c.from)}` : c.to ? `Until ${dmy(c.to)}` : "");
const lastLine = (left, name) => (left < 0 ? ["To give back", -left] : ["To be paid" + (name ? " to " + name : ""), left]);
async function sheetPdf(s, starts, pages) {
  const { htmlToPdf } = await import("./html2pdf.js"), { words } = await import("./business.js"), c = s.claim, C = coinOf(s), total = s.bills.reduce((a, b) => a + C.read(b.amt), 0), adv = C.read(c.adv) || 0, [say, left] = lastLine(total - adv, c.name.trim()), row = (a, b) => `<tr><td class="k">${a}</td><td>${b ? esc(b) : '<span class="ln"></span>'}</td></tr>`;
  return htmlToPdf(`<h1>Expense claim</h1><table class="who">${row("Name", c.name.trim())}${row("Trip or reason", c.why.trim())}${row("Dates", tripOf(c))}${row("Made on", dmy(today()))}</table>
<table class="it"><thead><tr><th>Bill</th><th>Date</th><th>What for</th><th>Note</th><th class="n">Page</th><th class="n">Amount (${C.tag})</th></tr></thead><tbody>${s.bills.map((b, i) => `<tr><td>${i + 1}</td><td class="nw">${dmy(b.date)}</td><td>${b.type}</td><td>${esc(b.note.trim())}</td><td class="n">${starts[i]}</td><td class="n nw">${C.plain(C.read(b.amt))}</td></tr>`).join("")}</tbody></table>
<div data-keep><table class="tot">${byKind(s.bills, C).map((x) => `<tr><td>${x.k}, ${plural(x.n, "bill")}</td><td class="n">${C.plain(x.p)}</td></tr>`).join("")}<tr class="g"><td><b>Total</b></td><td class="n"><b>${C.plain(total)}</b></td></tr>${adv ? `<tr><td>Advance taken</td><td class="n">-${C.plain(adv)}</td></tr><tr class="g"><td><b>${esc(say)}</b></td><td class="n"><b>${C.plain(left)}</b></td></tr>` : ""}</table>
<p><b>${esc(adv ? say : "Total")}:</b> ${C.words ? C.words(left) : words(left / 100)}</p><table class="sg"><tr><td>Signed by${c.name.trim() ? " " + esc(c.name.trim()) : ""}, date</td><td class="gap"></td><td>Approved by, date</td></tr></table></div>`, { size: paperSize(s.paper), margin: [42, 40, 48, 40], title: "Expense claim" + (c.name.trim() ? ", " + c.name.trim() : ""), css: `body{font:12px/1.45 Arial,Helvetica,sans-serif;color:${INKED}}h1{font-size:24px;margin:0 0 10px}table{width:100%;border-collapse:collapse}td,th{vertical-align:top;text-align:left;padding:5px 6px;overflow-wrap:anywhere}.n{text-align:right}.nw{white-space:nowrap;overflow-wrap:normal}.who{margin-bottom:14px}.who td{padding:3px 0}.who .k{width:110px;color:#555}.ln{display:inline-block;width:260px;height:14px;border-bottom:1px solid #888}.it th{border-bottom:2px solid ${INKED}}.it td{border-bottom:1px solid #ccc}.it th:nth-child(1){width:34px}.it th:nth-child(2){width:78px}.it th:nth-child(3){width:62px}.it th:nth-child(5){width:40px}.it th:nth-child(6){width:96px}.tot{width:300px;margin:12px 0 12px auto}.tot td{padding:3px 6px}.g td{border-top:2px solid ${INKED}}.sg{margin-top:64px}.sg td{border-top:1px solid ${INKED};width:44%;padding-top:5px}.sg .gap{border:0;width:12%}` });
}
/** Puts something w x h big in the box, turned clockwise by r degrees. */
function lay(P, page, thing, how, w, h, r, box, most) {
  const side = r % 180, k = Math.min(box.w / (side ? h : w), box.h / (side ? w : h), most), W = (side ? h : w) * k, H = (side ? w : h) * k, X = box.x + (box.w - W) / 2, Y = box.y + box.h - H;
  page[how](thing, { x: X + (r === 180 ? w * k : r === 270 ? h * k : 0), y: Y + (r === 90 ? w * k : r === 180 ? h * k : 0), ...(how === "drawPage" ? { xScale: k, yScale: k } : { width: w * k, height: h * k }), rotate: P.degrees(-r) });
}
async function claimPdf(s, files, progress) {
  const C = coinOf(s), P = await L.lib(), N = P.PDFName.of, sum = s.bills.reduce((a, b) => a + b.parts.length, 0); progress(0.02, "Making the claim sheet");
  // Page numbers in the table depend on how long the table is, so the sheet is laid out twice.
  const at = (n) => { let a = n + 1; return s.bills.map((b) => { const r = a; a += b.parts.length; return r; }); }; let head = await sheetPdf(s, at(1)), doc = await openLib(head), n = doc.getPageCount(); if (n > 1) { head = await sheetPdf(s, at(n)); doc = await openLib(head); }
  const total = doc.getPageCount() + sum; for (const [i, p] of doc.getPages().entries()) await drawLine(doc, p, `Page ${i + 1} of ${total}`, { x: 40, y: 22, size: 9, color: "#555555" });
  const srcs = new Map(), asPic = async (part) => { const c = await pageOn({ ...part, turn: 0 }, files, 2000), im = await doc.embedJpg(await toBytes(c, "image/jpeg", 0.75)); c.width = c.height = 0; return { im, w: im.width, h: im.height, r: part.turn * 90 }; };
  /** Pages of a PDF go in as they are, with their text. A heavy scan, or a page with form answers or stamps on it, goes in as a picture so that all of it shows and the file stays small. */
  const source = async (id) => {
    if (srcs.has(id)) return srcs.get(id); const f = files.get(id), src = await openLib(new Uint8Array(await f.blob.arrayBuffer())), ps = src.getPages(), heavy = f.blob.size / ps.length > 1.5e6, r = ps.map(() => null), need = [...new Set(s.bills.flatMap((b) => b.parts.filter((p) => p.f === id).map((p) => p.p)))];
    const marked = (p) => { try { const a = p.node.Annots(); for (let i = 0; i < (a?.size() || 0); i++) if (!/Link|Popup/.test(String(a.lookup(i, P.PDFDict).lookup(N("Subtype"))))) return true; } catch { return true; } return false; }, ok = heavy ? [] : need.filter((i) => ps[i] && ps[i].node.Contents() && !marked(ps[i]));
    if (ok.length) try { const box = ok.map((i) => { const b = ps[i].getCropBox(); return { left: b.x, bottom: b.y, right: b.x + b.width, top: b.y + b.height }; }), em = await doc.embedPages(ok.map((i) => ps[i]), box); await Promise.all(em.map((e) => e.embed())); ok.forEach((i, j) => (r[i] = { pg: em[j], w: box[j].right - box[j].left, h: box[j].top - box[j].bottom, r: ((ps[i].getRotation().angle % 360) + 360) % 360 })); } catch (e) { console.warn(e); }
    srcs.set(id, r); return r;
  };
  let no = doc.getPageCount(), done = 0;
  for (const [i, b] of s.bills.entries()) for (const [j, part] of b.parts.entries()) {
    progress(0.05 + (0.85 * done++) / sum, `Adding bill ${i + 1} of ${s.bills.length}`); if (done % 4 === 1) await tick();
    const f = files.get(part.f); let t; if (f.kind === "pdf") { const q = (await source(part.f))[part.p]; t = q ? { ...q, r: (q.r + part.turn * 90) % 360 } : await asPic(part); } else { const im = await doc.embedJpg(new Uint8Array(await f.blob.arrayBuffer())); t = { im, w: im.width, h: im.height, r: part.turn * 90 }; }
    const wide = t.r % 180 ? t.h > t.w * 1.15 : t.w > t.h * 1.15, [W, H] = wide ? paperSize(s.paper).reverse() : paperSize(s.paper), page = doc.addPage([W, H]), y = H - 24;
    const name = `Bill ${i + 1}`, o = { size: 14, bold: true, color: INKED }, w = await measure(doc, name, o), rest = `${dmy(b.date)}    ${C.paper(C.read(b.amt))}    ${b.type}${b.parts.length > 1 ? `    Part ${j + 1} of ${b.parts.length}` : ""}`, right = `Page ${++no} of ${total}`;
    await drawLine(doc, page, name, { ...o, x: EDGE, y }); await drawLine(doc, page, rest, { x: EDGE + w + 16, y, size: 11, color: INKED }); await drawLine(doc, page, right, { x: W - EDGE - (await measure(doc, right, { size: 9 })), y, size: 9, color: "#555555" });
    page.drawLine({ start: { x: EDGE, y: y - 8 }, end: { x: W - EDGE, y: y - 8 }, thickness: 0.8, color: P.rgb(0.6, 0.6, 0.6) });
    lay(P, page, t.pg || t.im, t.pg ? "drawPage" : "drawImage", t.w, t.h, t.r, { x: EDGE, y: 20, w: W - 2 * EDGE, h: H - 20 - BAND - 10 }, t.pg ? 1.5 : 72 / 90);
  }
  progress(0.93, "Saving the PDF"); return { bytes: await savePdf(doc), pages: total };
}
/** The writer of PDF to Excel makes the workbook. Then the dates become real dates and the total a sum, so the table can be sorted and changed. */
async function claimXlsx(s) {
  const { xlsxOf } = await import("./office-out.js"), n = s.bills.length, T = (t, x = {}) => ({ t: String(t), table: true, text: true, ...x }), M = (p, x = {}) => ({ t: C.cell(p), table: true, align: "right", ...x }), H = (t, x) => T(t, { bold: true, ...x }), c = s.claim, C = coinOf(s), total = s.bills.reduce((a, b) => a + C.read(b.amt), 0), adv = C.read(c.adv) || 0, [say, left] = lastLine(total - adv, c.name.trim());
  const one = [["Bill", "Date", "What for", "Note", "File", `Amount (${C.tag})`].map((t) => H(t)), ...s.bills.map((b, i) => [{ t: String(i + 1), table: true }, T(b.date), T(b.type), T(b.note.trim()), T(b.name), M(C.read(b.amt))]), [null, null, null, null, H("Total"), M(total, { bold: true })]];
  const two = [[H("Name"), T(c.name.trim())], [H("Trip or reason"), T(c.why.trim())], [H("Dates"), T(tripOf(c))], [H("Made on"), T(dmy(today()))], [], ...byKind(s.bills, C).map((x) => [T(`${x.k}, ${plural(x.n, "bill")}`), M(x.p)]), [H("Total"), M(total, { bold: true })], ...(adv ? [[T("Advance taken"), M(adv)], [H(say), M(left, { bold: true })]] : [])];
  const Z = await L.zip(), z = await Z.loadAsync(await xlsxOf([{ name: "Bills", rows: one }, { name: "Claim", rows: two }])), at = "xl/worksheets/sheet1.xml"; let x = await z.file(at).async("string"), st = await z.file("xl/styles.xml").async("string"); const id = +st.match(/<cellXfs count="(\d+)"/)[1];
  st = st.replace(/<numFmts count="(\d+)">/, (_, k) => `<numFmts count="${+k + 1}"><numFmt numFmtId="300" formatCode="dd\\-mm\\-yyyy"/>`).replace(/<cellXfs count="\d+">/, `<cellXfs count="${id + 1}">`).replace("</cellXfs>", '<xf numFmtId="300" fontId="0" fillId="0" borderId="0" xfId="0" applyNumberFormat="1" applyAlignment="1"><alignment horizontal="center" vertical="top"/></xf></cellXfs>');
  s.bills.forEach((b, i) => (x = x.replace(new RegExp(`<c r="B${i + 2}"[^>]*><v>\\d+</v></c>`), `<c r="B${i + 2}" s="${id}"><v>${Math.round(Date.parse(b.date) / DAY) + 25569}</v></c>`)));
  x = x.replace(new RegExp(`(<c r="F${n + 2}"[^>]*>)<v>`), `$1<f>SUM(F2:F${n + 1})</f><v>`); z.file(at, x); z.file("xl/styles.xml", st);
  return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
}

/* ---------- The page ---------- */
const calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches, WIDE = matchMedia("(min-width:900px)");
async function mount(root) {
  let s = blank(), files = new Map(), keeps = false, stored = new Set(), thumbs = new Map(), working = false, opened, saveT, zoom = 1, pageNo = 0, view = 0, made = false;
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true });
  const now = () => s.bills.find((b) => b.id === s.cur) || null, C = () => coinOf(s), amt = (b) => C().read(b.amt), good = (b) => isDate(b.date) && amt(b) > 0 && !!b.type, todo = () => s.bills.filter((b) => !good(b)), num = (b) => s.bills.indexOf(b) + 1, weight = () => [...used()].reduce((a, f) => a + (files.get(f)?.blob.size || 0), 0), used = () => new Set(s.bills.flatMap((b) => b.parts.flatMap((p) => [p.f, p.was])).filter(Boolean));

  /* 1. Bills */
  const dz = dropzone({ accept: "image/*,.heic,.heif,.pdf", multi: true, raw: true, label: "Choose bills", onfiles: (l) => add(l.map((x) => x.file)) }), pickB = dz.box.querySelector("button"), bad = el("p.bad", { role: "alert", hidden: true });
  const phone = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = phone.files[0]; phone.value = ""; if (f) add([f]); } }), camB = button("Use the camera", () => (matchMedia("(pointer:coarse)").matches ? phone.click() : openCam()), ".ghost"); pickB.after(camB); dz.box.append(phone);
  new MutationObserver(() => { const t = dz.err.textContent.replace(/, \.heic, \.heif| and \.heic|\.heic, |\.heif, /g, ""); if (t !== dz.err.textContent) dz.err.textContent = t; }).observe(dz.err, { childList: true });
  let stream = null; const video = el("video", { playsinline: true, muted: true, autoplay: true, "aria-label": "Camera picture" }), cam = el("div", { hidden: true }, el("div.cm-cam", {}, video), el("p.acts", {}, button("Take photo", shoot, ""), button("Close camera", closeCam, ".ghost")));
  const kept = el("p.small.cm-kept", { role: "status" }), clearB = button("Clear this claim", clear), copyB = button("Save this unfinished claim", saveCopy), openI = el("input.vh", { type: "file", accept: ".zip", tabindex: "-1", "aria-hidden": "true", onchange: () => { const f = openI.files[0]; openI.value = ""; if (f) openCopy(f); } });
  const more1 = el("details.plus", {}, el("summary", {}, "Move this claim to another device"), el("p.small", {}, "Save it as a file, bills included, and open that file on this page on your phone or computer. It is also your backup."), el("p.acts", {}, copyB, button("Open a saved claim", () => openI.click()), openI));

  /* 2. Check */
  const top = el("p.cm-top", { role: "status" }), twins = el("div.cm-twins", { role: "status", hidden: true }), strip = el("ol.cm-strip", { "aria-label": "Your bills" });
  const paper = el("div.cm-paper", { tabindex: "0", role: "region", "aria-label": "Picture of the bill. Use the arrow keys to move around when it is large." }), ib = (t, n, fn) => el("button.ib", { type: "button", "aria-label": n, title: n, onclick: fn }, t);
  const out1 = ib("−", "Smaller", () => zoomTo(zoom / 1.6)), in1 = ib("+", "Larger", () => zoomTo(zoom * 1.6)), turnB = button("Turn", turn), flatB = button("Crop to the paper", straighten), back1 = ib("‹", "Earlier page of this bill", () => leaf(-1)), on1 = ib("›", "Next page of this bill", () => leaf(1)), leafN = el("span.small"), leaves = el("span.cm-leaf", {}, back1, leafN, on1), auto = el("p.small.cm-auto", { role: "status" });
  const head = el("h3.cm-head", { tabindex: "-1" }), fname = el("p.small.cm-file"), read = el("p.small.cm-read", { role: "status" }), lack = el("p.bad.cm-lack", { hidden: true, role: "status" }), asked = new Set(); // bills that "Finish" stopped at
  const lacking = () => { const b = now(), l = b && asked.has(b.id) ? [!isDate(b.date) && "date", !(amt(b) > 0) && "amount", !b.type && "what for"].filter(Boolean) : []; say(lack, l.length ? `Still needed: ${l.join(", ")}.` : ""); };
  const dateI = el("input", { type: "date", min: "2000-01-01", max: "2099-12-31" }), amtI = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", maxlength: "20", enterkeyhint: "next" }), noteI = el("input", { type: "text", autocomplete: "off", maxlength: "200", placeholder: "Not needed" }), dateO = el("div.cm-offer"), amtO = el("div.cm-offer"), dateE = el("p.bad", { hidden: true, role: "alert" }), amtE = el("p.bad", { hidden: true, role: "alert" });
  const kind = choice("What for", KINDS, "", (v) => { now().type = v; changed(); }), kindH = el("b", { id: "cm-kind" }, "What for"); kind.box.removeAttribute("aria-label"); kind.box.setAttribute("aria-labelledby", "cm-kind");
  const prevB = button("Previous", () => go(-1), ".ghost"), nextB = button("Next bill", () => go(1), ".ghost.cm-next");
  const earlier = button("Move earlier", () => shift(-1)), later = button("Move later", () => shift(1)), joinB = button("", join), splitB = button("", split), sortB = button("Put all in date order", sort), more2 = el("details.plus", {}, el("summary", {}, "More for this bill"), el("p.acts", {}, earlier, later, sortB, joinB, splitB));
  const removeB = button("Remove this bill", () => remove(now()));
  const form = el("div.cm-form", {}, head, lack, fname, read, field("Date", dateI), dateO, dateE, field("Amount in rupees", amtI), amtO, amtE, el("div.fld.cm-kind", {}, kindH, kind.box), field("Note", noteI), el("p.acts.cm-go", {}, prevB, nextB), more2, el("p.acts", {}, removeB));
  const coin = el("select", { onchange: recur }, currencies().map(([c, n]) => el("option", { value: c }, n))), named = (i, t) => { const n = i.closest(".fld").querySelector("label").firstChild; if (n.data !== t) n.data = t; };
  const two = el("section.step", { hidden: true }, el("h2", {}, "2. Check each bill"), top, field("Currency of this claim", coin), twins, el("div.cm-desk", {}, strip, el("div.cm-view", {}, paper, el("div.cm-tools", {}, out1, in1, turnB, flatB, leaves), auto), form));

  /* 3. Claim */
  const cf = fields([{ id: "name", label: "Your name", type: "text" }, { id: "why", label: "Trip or reason", type: "text" }, { id: "from", label: "First day", type: "date" }, { id: "to", label: "Last day", type: "date" }, { id: "adv", label: "Advance taken, in rupees", hint: "Leave empty if there was none", type: "text" }], (v) => { Object.assign(s.claim, v); changed(true); });
  const sheet = paperPick(s.paper, (v) => { s.paper = v; changed(true); }), [nameI, , fromI, , advI] = cf.box.querySelectorAll("input"); nameI.maxLength = 80; advI.inputMode = "decimal"; const advE = el("p.bad", { hidden: true, role: "alert" }), tripE = el("p.note", { hidden: true, role: "status" }), three = el("section.step", { hidden: true }, el("h2", { tabindex: "-1" }, "3. The claim"), cf.box, advE, tripE, el("div.fld", {}, el("b", {}, "Paper"), sheet.box));
  const goB = el("button.btn", { type: "button", onclick: run }), runS = el("section.step.run", { hidden: true }, el("p.acts", {}, goB), m.box);
  const still = (on) => { for (const x of plate.children) if (x !== runS) x.inert = on; }; // all but the line with the Stop button
  const plate = el("div.plate.work.cm", {}, el("section.step", {}, el("h2", {}, "1. Your bills"), dz.box, bad, cam, el("div.cm-keep", {}, kept, clearB), more1), two, three, runS); root.append(plate, res);

  /* Showing */
  const say = (p, t) => { p.hidden = !t; if (p.textContent !== (t || "")) p.textContent = t || ""; };
  function changed(quiet) { res.hidden = true; if (!working && !m.box.hidden) m.done(); show(!quiet); save(); }
  function show(all = true) {
    const n = s.bills.length, un = todo().length, total = s.bills.reduce((a, b) => a + (amt(b) > 0 ? amt(b) : 0), 0), adv = C().read(s.claim.adv), badAdv = Number.isNaN(adv);
    coin.value = C().code; named(amtI, `Amount in ${C().name}`); named(advI, `Advance taken, in ${C().name}`);
    two.hidden = three.hidden = runS.hidden = !n; busy(n > 0); clearB.hidden = !n; copyB.disabled = !n; pickB.classList.toggle("ghost", n > 0);
    say(top, n ? `${n - un} of ${n} done. Total ${C().show(total)}` : ""); goB.textContent = un ? `Finish ${plural(un, "bill")}` : "Make the claim"; goB.disabled = working;
    advI.setAttribute("aria-invalid", String(badAdv)); say(advE, badAdv && document.activeElement !== advI ? `Type the advance as a plain amount, such as ${C().such(2000)}.` : "");
    const { from, to } = s.claim, off = s.bills.filter((b) => isDate(b.date) && ((from && b.date < from) || (to && b.date > to))); say(tripE, from && to && from > to ? "The last day is before the first day." : off.length ? `${off.length > 1 ? "Bills" : "Bill"} ${list(off.map(num))} ${off.length > 1 ? "are" : "is"} dated outside these days. That may be right, so nothing was changed.` : "");
    lacking(); twinBox(); if (all) drawStrip();
  }
  const list = (a) => (a.length > 1 ? a.slice(0, -1).join(", ") + " and " + a.at(-1) : String(a[0]));
  function drawStrip() {
    const at = document.activeElement?.closest?.(".cm-strip") && s.cur;
    strip.replaceChildren(...s.bills.map((b, i) => { const on = b.id === s.cur, ok = good(b), t = thumbs.get(b.id); return el("li", {}, el("button" + (on ? ".on" : "") + (ok ? ".ok" : ""), { type: "button", tabindex: on ? "0" : "-1", "aria-current": String(on), "aria-label": `Bill ${i + 1}, ${ok ? `${C().plain(amt(b))} ${C().name}, done` : "not finished"}`, onclick: () => pick(b, true), onkeydown: (e) => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key], q = d && s.bills[i + d]; if (!d) return; e.preventDefault(); if (q) { pick(q); $(".on", strip)?.focus(); } } }, el("span.cm-pic", {}, t || ""), el("b", {}, String(i + 1)), el("small", {}, ok ? C().show(amt(b)) : "To do"))); }));
    const on = $(".on", strip); if (at) on?.focus({ preventScroll: true }); if (on) { const l = on.parentElement; strip.scrollLeft = l.offsetLeft - strip.clientWidth / 2 + l.offsetWidth / 2; if (WIDE.matches) strip.scrollTop = l.offsetTop - strip.clientHeight / 2 + l.offsetHeight / 2; }
  }
  function pick(b, focus) { s.cur = b?.id || null; pageNo = 0; zoom = 1; fill(); show(); save(); draw(); pump(); if (focus) land(); }
  /** After a jump the eye goes to the bill: its picture on a phone, its first empty box on a computer. */
  function land() { const b = now(); if (!b) return; if (WIDE.matches) (!b.date ? dateI : !(amt(b) > 0) ? amtI : dateI).focus({ preventScroll: true }); else { head.focus({ preventScroll: true }); top.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); } }
  function fill() {
    const b = now(); if (!b) return; const i = num(b), n = s.bills.length;
    head.textContent = `Bill ${i} of ${n}`; fname.textContent = b.name + (b.parts.length > 1 ? `, ${plural(b.parts.length, "page")}` : ""); dateI.value = b.date; amtI.value = b.amt; noteI.value = b.note; kind.set(b.type, true); check(true); offers();
    prevB.disabled = i === 1; nextB.textContent = i < n ? "Next bill" : todo().some((x) => x !== b) ? "Next unfinished bill" : "Go to the claim"; earlier.disabled = i === 1; later.disabled = i === n; sortB.disabled = n < 2; joinB.hidden = i === 1; joinB.textContent = `Join to bill ${i - 1}`; splitB.hidden = b.parts.length < 2; splitB.textContent = `Split into ${b.parts.length} bills`;
  }
  function check(now_) {
    const b = now(), p = amt(b), wrong = p !== null && !(p > 0); amtI.setAttribute("aria-invalid", String(wrong)); if (now_ || !wrong) say(amtE, wrong ? (p === 0 ? "The amount has to be more than 0." : `Type a plain amount, such as ${C().such(340)}.`) : "");
    say(dateE, b.date && !isDate(b.date) ? "Check the year of this date." : b.date > today() && isDate(b.date) ? "This date is still to come. Check it." : "");
  }
  dateI.onchange = dateI.oninput = () => { now().date = dateI.value; check(); offers(); changed(); }; amtI.oninput = () => { now().amt = amtI.value.trim(); check(); offers(); changed(); }; amtI.onchange = () => check(true); noteI.oninput = () => { now().note = noteI.value; changed(true); }; advI.addEventListener("change", () => show(false)); advI.addEventListener("blur", () => show(false));
  form.addEventListener("keydown", (e) => { if (e.key === "Enter" && e.target.matches("input[type=text]")) { e.preventDefault(); if (e.target === amtI) check(true); (e.target === amtI && !now().type ? kind.box.querySelector("button") : nextB).focus(); } });
  /** What the reader found, as buttons only. The line it stood on is shown, so that it can be compared with the picture. */
  function offers() {
    const b = now(), r = b?.read; if (!b) return; const btn = (label, fn) => button(label, fn, ".ghost.small.cm-use");
    put(dateO, ...(b.date ? [] : (r?.dates || []).map((x) => btn(`Use ${longDate(x.d)}?`, () => { b.date = x.d; fill(); changed(); amtI.focus({ preventScroll: true }); }))));
    const fits = b.amt ? [] : r?.amounts || []; put(amtO, ...fits.map((x) => btn(`Use ${C().show(x.p)}?`, () => { b.amt = C().typed(x.p); fill(); changed(); (b.type ? nextB : kind.box.querySelector("button")).focus({ preventScroll: true }); })), fits[0] && el("small", {}, `Read from: ${fits[0].from.replace(/\s+/g, " ").slice(0, 60)}`));
    say(read, !r ? "Reading this bill. You can type meanwhile." : r.cur ? (r.doubt ? `Look at the currency: this may be ${r.cur}, or a ${C().sign} that was misread. Nothing is converted here, so type ${C().name}.` : r.mixed ? `This bill also shows ${r.cur}. Type the ${C().name} you are claiming. Nothing is converted here.` : `This bill seems to be in ${r.cur}, not ${C().name}. Nothing is converted here, so type the amount in ${C().name} that you are claiming.`) : (b.date || r.dates.length) && (b.amt || r.amounts.length) ? ((!b.date && r.dates.length) || fits.length ? "Compare what was read with the picture before you use it." : "") : b.date && b.amt ? "" : `The ${!b.amt && !r.amounts.length ? (!b.date && !r.dates.length ? "date and amount" : "amount") : "date"} could not be read. Type from the picture.`);
    read.classList.toggle("cm-warn", !!r?.cur);
  }

  /** Another currency for the whole claim. No amount is ever worked out anew, and the bills are read again for it. */
  async function recur() {
    const to = coin.value, A = C(), D = to === "INR" ? RS : purse(to), v = [...s.bills.map((b) => amt(b)), A.read(s.claim.adv)].filter((p) => p > 0); coin.value = A.code; if (to === A.code) return;
    if (v.some((p) => recount(p, A.code, to) == null)) return toast(`Some amounts here cannot be written in ${D.name}, so the claim stays in ${A.name}.`);
    if (v.length && !(await dialog(`Change this claim to ${D.name}?`, el("div", {}, el("p", {}, `${v.length === 1 ? "1 amount is" : `${v.length} amounts are`} typed in ${A.name}. Nothing is converted. The numbers stay and only the currency changes, so ${A.show(v[0])} becomes ${D.show(recount(v[0], A.code, to))}.`), el("p", {}, `Do this only if the amounts are in ${D.name}.`)), [{ label: `Change to ${D.name}`, value: () => true }, { label: `Keep ${A.name}`, ghost: true }]))) return;
    const was = JSON.stringify([s.bills.map((b) => [b.id, b.amt]), s.claim.adv, s.money, s.way]), next = (t) => { const p = A.read(t); return p > 0 ? D.typed(recount(p, A.code, to)) : t; };
    const set = (amts, adv, money, way) => { for (const b of s.bills) { if (amts.has(b.id)) b.amt = amts.get(b.id); b.read = null; } s.money = money; s.way = way; cf.set("adv", (s.claim.adv = adv)); fill(); changed(); pump(); };
    set(new Map(s.bills.map((b) => [b.id, next(b.amt)])), next(s.claim.adv), D === RS ? undefined : to, D.way); if (v.length) toast(`The claim is now in ${D.name}.`, { label: "Undo", run: () => { const [a, ...x] = JSON.parse(was).map((y) => y ?? undefined); set(new Map(a), ...x); } });
  }

  /* The picture */
  let looks = Promise.resolve(), shut = null;
  function draw() {
    const b = now(), me = ++view; if (!b) return; pageNo = Math.min(pageNo, b.parts.length - 1); const part = b.parts[pageNo], f = files.get(part.f);
    leaves.hidden = b.parts.length < 2; leafN.textContent = `Page ${pageNo + 1} of ${b.parts.length}`; back1.disabled = !pageNo; on1.disabled = pageNo === b.parts.length - 1; flatB.hidden = f.kind !== "pic"; flatB.textContent = part.was ? "Show the whole photo" : "Crop to the paper"; say(auto, b.tidy);
    looks = looks.then(async () => { if (me !== view) return; try { if (shut && shut.id !== part.f) { shut.d.loadingTask.destroy(); shut = null; } if (f.kind === "pdf" && !shut) shut = { id: part.f, d: await openJs(new Uint8Array(await f.blob.arrayBuffer())) }; const c = await pageOn(part, files, 2000, shut?.d); if (me !== view) return; c.setAttribute("role", "img"); c.setAttribute("aria-label", `Bill ${num(b)}`); c.onclick = () => zoomTo(zoom > 1 ? 1 : 2.4); paper.replaceChildren(c); fit(); } catch (e) { if (me === view) paper.replaceChildren(el("p.small", {}, "This bill could not be shown. " + errorText(e))); } });
  }
  function fit() { const c = $("canvas", paper); if (!c || !paper.clientWidth) return; const w = paper.clientWidth - 16, h = paper.clientHeight - 16, k = Math.min(w / c.width, h / c.height); c.style.width = Math.round(c.width * k * zoom) + "px"; out1.disabled = zoom <= 1; in1.disabled = zoom >= 6; paper.classList.toggle("cm-big", zoom > 1); }
  function zoomTo(z) { const cx = (paper.scrollLeft + paper.clientWidth / 2) / paper.scrollWidth, cy = (paper.scrollTop + paper.clientHeight / 2) / paper.scrollHeight; zoom = Math.min(6, Math.max(1, z)); fit(); paper.scrollLeft = cx * paper.scrollWidth - paper.clientWidth / 2; paper.scrollTop = cy * paper.scrollHeight - paper.clientHeight / 2; }
  new ResizeObserver(fit).observe(paper);
  const leaf = (d) => { pageNo += d; zoom = 1; draw(); };
  function turn() { const b = now(), p = b.parts[pageNo]; p.turn = (p.turn + 1) % 4; delete b.tidy; draw(); if (!pageNo) thumb(b); res.hidden = true; save(); if (b.read && !b.read.amounts.length && !b.read.dates.length && !b.read.cur) { b.read = null; offers(); pump(); } }
  /** Finds the edges of the paper and keeps the straightened copy beside the photo, so that it can always be undone. */
  async function straighten() {
    const b = now(), p = b.parts[pageNo]; if (p.was) { p.f = p.was; delete p.was; redo(); return; } flatB.disabled = true;
    try { const { findSheet, develop } = await import("./scan.js"), im = await createImageBitmap(files.get(p.f).blob), src = canvasOf(im, im.width, im.height); im.close(); const quad = findSheet(src); if (!quad) return toast("No clear paper edges were found, so the photo stays as it is."); const c = develop({ src, quad, rot: 0, filter: "photo" }, Math.max(src.width, src.height)), id = uid(); files.set(id, await keepPic(c, c.width, c.height)); p.was = p.f; p.f = id; redo(); toast("Cropped to the paper. Check that nothing is cut off.", { label: "Undo", run: () => { if (p.f === id) { p.f = p.was; delete p.was; redo(); } } }); } catch (e) { toast(errorText(e)); } finally { flatB.disabled = false; }
    function redo() { res.hidden = true; if (now() === b) draw(); if (b.parts[0] === p) thumb(b); save(); }
  }
  async function thumb(b) { try { const c = await pageOn(b.parts[0], files, 160); c.setAttribute("aria-hidden", "true"); thumbs.set(b.id, c); const i = s.bills.indexOf(b); if (i >= 0) strip.children[i]?.querySelector(".cm-pic").replaceChildren(c); } catch { /* the number still shows */ } }

  /* Reading, one bill at a time, the open one first */
  let reading = false;
  async function pump() {
    if (reading) return; reading = true;
    try { for (;;) { const b = [now(), ...s.bills].find((x) => x && !x.read); if (!b || !root.isConnected) break; const sig = () => JSON.stringify([b.parts, s.money]), as = sig(); let r; try { r = await readBill(b, files, C()); } catch (e) { console.warn(e); r = { amounts: [], dates: [], cur: null, turn: 0 }; }
      if (sig() !== as) continue; // turned, joined or in another currency meanwhile, so read it again
      b.read = { amounts: r.amounts, dates: r.dates, cur: r.cur, mixed: r.mixed, doubt: r.doubt }; if (r.turn && files.get(b.parts[0].f).kind === "pic") { b.parts[0].turn = (b.parts[0].turn + r.turn) % 4; if (b.parts.length > 1 && files.get(b.parts[0].f).kind === "pic") b.tidy = "The first page lay on its side, so it was turned. Press Turn if that is wrong."; else b.tidy = "This bill lay on its side, so it was turned. Press Turn if that is wrong."; thumb(b); if (b === now()) draw(); }
      if (b === now()) offers(); save(); await tick(); } } finally { reading = false; }
  }

  /* Adding */
  const ready = new Promise((r) => (opened = r)); // the kept claim comes back first, or it would take the place of these bills
  async function add(fs) {
    await ready; if (working || !fs.length) return; working = true; plate.classList.add("cm-busy"); res.hidden = true; say(bad, ""); runS.hidden = false; const msgs = [], first = s.bills.length, same = [];
    try { for (const [i, f] of fs.entries()) { let b;
      m.set((i + 0.3) / fs.length, fs.length > 1 ? `Adding bill ${i + 1} of ${fs.length}` : "Adding the bill"); await tick();
      try {
        const start = new Uint8Array(await f.slice(0, 1024).arrayBuffer()), pdf = /pdf$/i.test(f.type) || /\.pdf$/i.test(f.name) || new TextDecoder("latin1").decode(start).includes("%PDF-"), h = await hash(await f.arrayBuffer()), id = uid(); let parts;
        if (pdf) { const x = await intake(f, askPassword); files.set(id, { kind: "pdf", blob: new Blob([x.bytes], { type: "application/pdf" }), hash: h }); parts = Array.from({ length: x.pages }, (_, p) => ({ f: id, p, turn: 0 })); } else { files.set(id, { ...(await openPic(f)), hash: h }); parts = [{ f: id, p: 0, turn: 0 }]; }
        b = { id: uid(), name: f.name || "Photo", parts, date: "", amt: "", type: "", note: "", read: null }; const twin = h && s.bills.find((q) => files.get(q.parts[0].was || q.parts[0].f)?.hash === h); s.bills.push(b); if (twin) same.push(num(b)); await thumb(b); if (!s.cur) s.cur = b.id; if (s.bills.length === first + 1) { fill(); show(); draw(); } else drawStrip();
      } catch (e) { if (!m.stopping) msgs.push(errorText(e)); else if (s.bills.at(-1) === b) { s.bills.pop(); files.delete(b.parts[0].f); if (s.cur === b.id) s.cur = s.bills[0]?.id; } }
    } } catch (e) { if (!m.stopping) throw e; } finally { working = false; plate.classList.remove("cm-busy"); const n = s.bills.length - first; if (m.stopping) { drawStrip(); m.fail(null, false, n && { say: `Stopped after ${n} of ${fs.length}. The bills added so far are here.` }); } else m.done(); }
    say(bad, msgs.join(" ")); if (!s.bills.length) { show(); return; } const n = s.bills.length - first; if (n && first) toast(`${plural(n, "bill")} added.${same.length ? " Some look the same as before." : ""}`); if (n && first && good(now())) s.cur = s.bills[first].id; pick(now() || s.bills[0]);
  }
  async function openCam() {
    if (stream) return; if (!navigator.mediaDevices?.getUserMedia) return toast("This browser cannot use a camera here. Take photos with another app, then choose them.");
    try { stream = await navigator.mediaDevices.getUserMedia({ audio: false, video: { facingMode: { ideal: "environment" }, width: { ideal: 3840 }, height: { ideal: 2160 } } }); } catch (e) { return toast(e.name === "NotAllowedError" ? "This site may not use the camera yet. Give permission from the address bar and try again." : e.name === "NotFoundError" ? "No camera was found on this device." : "The camera did not start. Another app may be using it."); }
    video.srcObject = stream; cam.hidden = false; await video.play().catch(() => {}); $("button", cam).focus(); cam.scrollIntoView({ block: "nearest" });
  }
  async function shoot() { if (!video.videoWidth || working) return; const c = canvasOf(video, video.videoWidth, video.videoHeight); await add([new File([await toBlob(c, "image/jpeg", 0.92)], `Photo ${s.bills.length + 1}.jpg`, { type: "image/jpeg" })]); $("button", cam).focus(); }
  function closeCam() { const had = cam.contains(document.activeElement); stream?.getTracks().forEach((t) => t.stop()); stream = null; video.srcObject = null; cam.hidden = true; if (had) camB.focus(); }
  addEventListener("pagehide", closeCam);

  /* Moving about and changing the list. Every change can be undone. */
  function go(d) { const b = now(), i = s.bills.indexOf(b); check(true); if (d < 0) return i && pick(s.bills[i - 1], true); const q = s.bills[i + 1] || todo().find((x) => x !== b); if (q) return pick(q, true); const h = $("h2", three); h.focus({ preventScroll: true }); three.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); }
  function undoable(msg, fn) { const was = JSON.stringify([s.bills, s.cur, s.kept]); fn(); s.cur = now()?.id || s.bills[0]?.id || null; after(); toast(msg, { label: "Undo", run: () => { [s.bills, s.cur, s.kept] = JSON.parse(was); after(); } }); }
  function after() { res.hidden = true; for (const b of s.bills) if (!thumbs.has(b.id)) thumb(b); if (now()) pick(now()); else { paper.replaceChildren(); show(); save(); } }
  const shift = (d) => { const i = s.bills.indexOf(now()), [b] = s.bills.splice(i, 1); s.bills.splice(i + d, 0, b); changed(); fill(); };
  function remove(b) { const n = num(b), i = n - 1; undoable(`Bill ${n} removed.`, () => { s.bills.splice(i, 1); if (s.cur === b.id) s.cur = (s.bills[i] || s.bills[i - 1])?.id || null; }); (now() ? head : pickB).focus({ preventScroll: true }); }
  function join() { const b = now(), n = num(b), a = s.bills[n - 2]; undoable(`Joined. Bill ${n - 1} now has ${plural(a.parts.length + b.parts.length, "page")}.`, () => { a.parts.push(...b.parts); for (const k of ["date", "amt", "type", "note"]) a[k] ||= b[k]; a.read = null; s.bills.splice(n - 1, 1); s.cur = a.id; }); head.focus({ preventScroll: true }); }
  function split() { const b = now(), i = s.bills.indexOf(b), n = b.parts.length; undoable(`Split into ${n} bills. Check the date and amount of each.`, () => { const rest = b.parts.splice(1).map((p, k) => ({ id: uid(), name: `${b.name}, page ${k + 2}`, parts: [p], date: "", amt: "", type: b.type, note: "", read: null })); b.read = null; s.bills.splice(i + 1, 0, ...rest); }); head.focus({ preventScroll: true }); }
  function sort() { undoable("All bills are in date order.", () => { s.bills = s.bills.map((b, i) => [b, i]).sort(([a, i], [b, j]) => (a.date || "9").localeCompare(b.date || "9") || i - j).map(([b]) => b); }); }

  /* The same bill twice */
  function pairs() {
    const v = [], key = (a, b) => [a.id, b.id].sort().join("+"); s.bills.forEach((b, j) => { for (const a of s.bills.slice(0, j)) { const [x, y] = [a, b].map((q) => files.get(q.parts[0].was || q.parts[0].f)), copy = x?.hash && x.hash === y?.hash && a.parts[0].p === b.parts[0].p, like = isDate(a.date) && a.date === b.date && amt(a) > 0 && amt(a) === amt(b); if ((copy || like) && !s.kept.includes(key(a, b))) { v.push({ a, b, copy, like, key: key(a, b) }); } } }); return v;
  }
  function twinBox() {
    const v = pairs(), p = v[0], sig = p ? `${p.key}:${num(p.a)}:${num(p.b)}:${v.length}:${p.copy}` : ""; if (twins.dataset.s === sig) return; twins.dataset.s = sig; twins.hidden = !p; if (!p) return twins.replaceChildren();
    const a = num(p.a), b = num(p.b), pic = (x) => { const n = thumbs.get(x.id), c = n ? canvasOf(n, n.width, n.height) : ""; if (c) c.setAttribute("aria-hidden", "true"); return el("button.cm-twin", { type: "button", "aria-label": `Look at bill ${num(x)}`, onclick: () => pick(x, true) }, c, el("b", {}, `Bill ${num(x)}`)); };
    twins.replaceChildren(el("p", {}, `Bills ${a} and ${b} ${p.copy ? "are the same file" : "have the same date and amount"}. Same bill?` + (v.length > 1 ? ` ${plural(v.length - 1, "more pair")} after this.` : "")), el("div", {}, pic(p.a), pic(p.b)), el("p.acts", {}, button("Keep both", () => { s.kept.push(p.key); changed(); head.focus({ preventScroll: true }); }), button(`Remove bill ${b}`, () => remove(p.b))));
  }

  /* Keeping it */
  const HERE = "This claim, with its bills, is kept in this browser until you clear it.";
  async function flush() {
    clearTimeout(saveT); saveT = null; if (!keeps) return; const ids = used(), v = JSON.stringify({ ...s, files: Object.fromEntries([...ids].map((id) => { const { blob, ...x } = files.get(id); return [id, x]; })) });
    try {
      if (!s.bills.length && !Object.values(s.claim).some(Boolean)) { if (stored.size || flush.any) await inDb("readwrite", (q) => q.clear()); stored = new Set(); flush.any = false; return say(kept, ""); }
      if (weight() > CAP) return say(kept, `These bills are over ${size(CAP)}, which is more than this page keeps. Changes from now on are lost if you close it, so finish now or save the unfinished claim as a file.`);
      const fresh = [...ids].filter((id) => !stored.has(id)), old = [...stored].filter((id) => !ids.has(id)); await inDb("readwrite", (q) => { for (const id of fresh) q.put(files.get(id).blob, "file:" + id); for (const id of old) q.delete("file:" + id); return q.put(v, "claim"); }); stored = ids; flush.any = true; say(kept, HERE);
    } catch (e) { console.warn(e); say(kept, "This browser is not keeping your claim: its storage is full or turned off. Finish before you close this page, or save the unfinished claim as a file."); }
  }
  let line = Promise.resolve(); const save = () => { clearTimeout(saveT); saveT = setTimeout(() => (line = line.then(flush)), 250); };
  document.addEventListener("visibilitychange", () => { if (document.hidden && saveT) line = line.then(flush); }); addEventListener("pagehide", () => { if (saveT) flush(); });
  function open(v, fs) { files = fs; s = v; thumbs = new Map(); made = false; const typed = { ...v.claim }; for (const k in typed) cf.set(k, typed[k]); sheet.set(s.paper, true); view++; res.hidden = true; if (s.bills.length) { pick(now() || s.bills[0]); (async () => { for (const b of [...s.bills]) if (!thumbs.has(b.id)) await thumb(b); twins.dataset.s = ""; twinBox(); })(); } else { paper.replaceChildren(); show(); } }
  async function clear() {
    if (!(await dialog("Clear this claim?", el("p", {}, `${plural(s.bills.length, "bill")} and everything you typed will go from this browser. ${made ? "Files you downloaded stay." : "You have not made the claim yet."} There is no undo.`), [{ label: "Clear this claim", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return;
    closeCam(); clearTimeout(saveT); saveT = null; await line; let ok = true; if (keeps) try { await inDb("readwrite", (q) => q.clear()); stored = new Set(); flush.any = false; await new Promise((r) => { const q = indexedDB.deleteDatabase(DB); q.onsuccess = q.onerror = q.onblocked = r; }); } catch { ok = false; }
    if (shut) { shut.d.loadingTask.destroy(); shut = null; } open(blank(), new Map()); clearTimeout(saveT); saveT = null; say(kept, keeps ? "" : kept.textContent); say(bad, ""); m.done(); pickB.focus(); toast(ok ? "The claim is cleared from this browser." : "The page is empty, but this browser did not let the kept copy be deleted. Clear site data in the browser’s own settings.");
  }
  async function saveCopy() {
    copyB.disabled = true; try { const Z = await L.zip(), z = new Z(), ids = [...used()]; z.file("claim.json", JSON.stringify({ made: "pdfbachat-claim", v: 1, ...s, files: Object.fromEntries(ids.map((id) => { const { blob, ...x } = files.get(id); return [id, x]; })) })); for (const id of ids) z.file(`bills/${id}.${files.get(id).kind === "pdf" ? "pdf" : "jpg"}`, files.get(id).blob); download(await z.generateAsync({ type: "blob" }), `unfinished-claim-${today()}.zip`); toast("Saved. Open that file on this page to go on."); } catch (e) { toast(errorText(e)); } copyB.disabled = !s.bills.length;
  }
  async function openCopy(f) {
    try {
      let v, z; try { z = await (await L.zip()).loadAsync(f); v = JSON.parse(await z.file("claim.json").async("string")); } catch { throw new UserError(`“${f.name}” is not a claim saved from this page.`); } if (v.made !== DB) throw new UserError(`“${f.name}” is not a claim saved from this page.`); if (v.money && !known(v.money)) throw new UserError("That claim is in a currency that this page does not know. Reload the page and try again.");
      const fs = new Map(); for (const [id, x] of Object.entries(v.files || {})) { const e = z.file(`bills/${id}.${x.kind === "pdf" ? "pdf" : "jpg"}`); if (e) fs.set(id, { ...x, kind: x.kind === "pdf" ? "pdf" : "pic", blob: new Blob([await e.async("uint8array")], { type: x.kind === "pdf" ? "application/pdf" : "image/jpeg" }) }); }
      const got = sound(v, fs); if (!got?.bills.length) throw new UserError("There are no bills in that file."); if (s.bills.length && !(await dialog("Replace what is here?", el("p", {}, `The saved claim has ${plural(got.bills.length, "bill")}. It takes the place of the ${plural(s.bills.length, "bill")} open now.`), [{ label: "Replace", value: () => true }, { label: "Cancel", ghost: true, value: () => null }]))) return;
      open(got, fs); save(); toast(`${plural(got.bills.length, "bill")} opened.`);
    } catch (e) { toast(errorText(e)); }
  }

  /* Making it */
  async function run() {
    if (working) return; const un = todo(); if (un.length) { const b = un.includes(now()) ? now() : un[0]; asked.add(b.id); pick(b); check(true); if (WIDE.matches) { two.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); land(); } else { top.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); head.focus({ preventScroll: true }); } return; }
    if (Number.isNaN(C().read(s.claim.adv))) { show(false); advI.focus(); return say(advE, `Type the advance as a plain amount, such as ${C().such(2000)}.`); }
    working = true; goB.disabled = true; still(true); res.hidden = true; closeCam(); let e, r, x; const t = JSON.parse(JSON.stringify(s)); m.set(0.02, "Making the claim sheet");
    try { await tick(); r = await claimPdf(t, files, (p, w) => m.set(p, w)); x = await claimXlsx(t); m.done(); } catch (err) { e = err; }
    working = false; still(false); goB.disabled = false; if (e) { m.fail(e); goB.focus(); return; } made = true;
    const D = coinOf(t), total = t.bills.reduce((a, b) => a + D.read(b.amt), 0), adv = D.read(t.claim.adv) || 0, [word, left] = lastLine(total - adv, t.claim.name.trim()), who = [t.claim.name, t.claim.why].map((q) => q.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu, "-").replace(/^-+|-+$/g, "").slice(0, 30)).filter(Boolean).join("-"), name = `expense-claim-${who || t.bills.map((b) => b.date).sort()[0]}`, two_ = pairs();
    results(res, [out(name + ".pdf", r.bytes, { note: plural(r.pages, "page") }), out(name + ".xlsx", x, { note: `${plural(t.bills.length, "row")} and the total` })], { zip: name, note: `${plural(t.bills.length, "bill")}, total ${D.full(total)}.` + (adv ? ` ${word}: ${D.full(left)}.` : "") + (two_.length ? ` Bills ${num(two_[0].a)} and ${num(two_[0].b)} ${two_[0].copy ? "are the same file" : "have the same date and amount"}. Check that you want both.` : ""), html: el("div", {}, el("p.note", {}, `To print, choose ${PAPERS[t.paper][0]} and Fit to page. Sign on the lines under the table. Whoever pays the claim decides what they accept.`), keeps && el("p.small", {}, "The claim is still kept in this browser. ", el("button.lnk.cm-clr", { type: "button", onclick: clear }, "Clear this claim"), " once your files are saved.")) });
    const h = $(".verdict", res); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  }

  /* Where we left off */
  show(); keeps = await holdLock();
  if (!keeps) say(kept, "A claim is open in another tab. What you add in this one is not kept, so close the other tab first and reload.");
  else try {
    const raw = await inDb("readonly", (q) => q.get("claim")); if (raw) { const v = JSON.parse(raw), fs = new Map(); for (const id in v.files || {}) { const blob = await inDb("readonly", (q) => q.get("file:" + id)); if (blob) fs.set(id, { ...v.files[id], blob }); } const got = sound(v, fs); stored = new Set(fs.keys()); flush.any = true; if (got && (got.bills.length || Object.values(got.claim).some(Boolean))) { const lost = v.bills.length - got.bills.length; open(got, fs); say(kept, `Your unfinished claim is back: ${plural(got.bills.length, "bill")}.${lost ? ` ${plural(lost, "bill")} could not be read back, so add ${lost > 1 ? "them" : "it"} again.` : ""} ${HERE}`); clearTimeout(saveT); saveT = null; } }
  } catch (e) { console.warn(e); say(kept, "This browser does not let this page keep your claim. Finish before you close it, or save the unfinished claim as a file."); }
  opened(); return { take: (fs) => dz.take(fs) };
}
export default { "expense-claim": { mount } };
