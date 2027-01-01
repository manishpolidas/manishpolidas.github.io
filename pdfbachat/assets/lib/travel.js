// Travel folder: tickets, bookings and ID copies in the order of the journey, with a day plan in front whose lines lead to the papers.
// A day or a time found in a paper is only asked about, with the piece of the paper beside it, because a ticket also carries the day it was booked. Times stay as written on the ticket and nothing is counted between two places.
// The pages of the tickets are copied as they are. Only what was typed is kept in this browser (pb-travel), never the papers. Look: travel.css.
import { L, el, out, rows, readPage, render, openBlob, openJs, openLib, savePdf, visual, visualSize, drawLine, measure, loadImage, canvasOf, toBytes, plural, tick, uid, inIndia, UserError } from "./core.js";
import { dropzone, field, meter, results, busy, toast, trackLate, handTo } from "./ui.js";
import { hasRtl, dayWay } from "./langs.js";
import { wordsOf } from "./lines.js";
import { datesOf } from "./visits.js";

const { min, max, round } = Math, two = (n) => String(n).padStart(2, "0"), store = "pb-travel";
/* ---------- Days as "2027-03-14", times as "06:40" ---------- */
const isoOf = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return m > 0 && m < 13 && d > 0 && y > 1899 && y < 2100 && t.getUTCMonth() === m - 1 ? `${y}-${two(m)}-${two(d)}` : null; };
const utc = (d) => { const [y, m, a] = d.split("-").map(Number); return new Date(Date.UTC(y, m - 1, a)); }, plus = (d, n) => { const t = utc(d); t.setUTCDate(t.getUTCDate() + n); return t.toISOString().slice(0, 10); }, gap = (a, b) => round((utc(b) - utc(a)) / 864e5);
const today = () => { const t = new Date(); return isoOf(t.getFullYear(), t.getMonth() + 1, t.getDate()); };
const said = (d, o, lang = "en-GB") => new Intl.DateTimeFormat(lang + "-u-ca-gregory-nu-latn", { timeZone: "UTC", ...o }).format(utc(d));
const LONG = { weekday: "long", day: "numeric", month: "long", year: "numeric" }, DAY = { weekday: "short", day: "numeric", month: "short" }, FULL = { day: "numeric", month: "short", year: "numeric" };
// English follows the way of writing days here; the calendar file keeps one way for everyone.
const inEn = (l) => (!l || l === "en-GB" ? dayWay : l), long = (d, l) => said(d, LONG, inEn(l)), short = (d, l) => said(d, DAY, inEn(l)), plain = (d) => said(d, FULL, dayWay), full = (d) => said(d, { day: "numeric", month: "long", year: "numeric" }, dayWay);
const clock = (t, h12) => { if (!t || !h12) return t || ""; const [h, m] = t.split(":"); return `${h % 12 || 12}:${m} ${h < 12 ? "am" : "pm"}`; };
const span = (ds) => { const a = [...ds].sort(), x = a[0], y = a.at(-1); return !x ? "" : x === y ? full(x) : x.slice(0, 7) === y.slice(0, 7) ? dayWay === "en-US" ? full(y).replace(/ \d+,/, ` ${+x.slice(8)} to ${+y.slice(8)},`) : `${+x.slice(8)} to ${full(y)}` : `${plain(x)} to ${plain(y)}`; };

/* ---------- Finding days, times and booking numbers, each with its place on the page ---------- */
const latin = (s) => s.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).replace(/[০-৯]/g, (c) => c.charCodeAt(0) - 0x9e6).replace(/[๐-๙]/g, (c) => c.charCodeAt(0) - 0xe50).replace(/[٠-٩۰-۹]/g, (c) => c.charCodeAt(0) & 15);
const TONGUES = "en fr de es pt it nl sv da nb fi pl cs sk hu ro tr ru uk el bg id ms hi bn ta te mr gu ur ar fa he th".split(" "), ESC = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
let words = null;
/** The names of the months in many languages, from the browser itself, and the patterns made of them. */
function months() {
  if (words) return words; const of = new Map();
  for (const l of TONGUES) for (const o of [{ month: "long" }, { month: "short" }, { day: "numeric", month: "long" }, { day: "numeric", month: "short" }]) { let f; try { f = new Intl.DateTimeFormat(l + "-u-ca-gregory-nu-latn", { ...o, timeZone: "UTC" }); } catch { continue; } for (let m = 1; m < 13; m++) { const n = f.formatToParts(Date.UTC(2027, m - 1, 14)).find((p) => p.type === "month")?.value.toLowerCase().replace(/\.$/, ""); if (n && /\p{L}/u.test(n) && !/\d/.test(n) && n.length > 1 && !of.has(n)) of.set(n, m); } }
  of.set("sept", 9); const W = `(${[...of.keys()].sort((a, b) => b.length - a.length).map(ESC).join("|")})\\.?(?![\\p{L}\\p{M}])`, Y = "((?:19|20|25)\\d\\d)", re = (s) => new RegExp(s, "giu");
  return (words = { of, dmy: re(`(?<![\\d:.,/-])(\\d{1,2})(?:st|nd|rd|th|er|ème|º|\\.)?[\\s\\-/.,]*(?:de\\s+)?${W}(?:(?:[\\s\\-/.,'’]|de\\s|del\\s)*${Y}(?!\\d)|[\\-/'’]?(\\d\\d)(?![\\d:.h]))?`), mdy: re(`(?<![\\p{L}\\p{M}])${W}\\s*(\\d{1,2})(?:st|nd|rd|th)?(?![\\d:.]\\d|\\d)(?:[\\s,'’]+${Y}(?!\\d))?`), ymd: re(`(?<!\\d)${Y}[\\s\\-/.,]*${W}[\\s\\-/.,]*(\\d{1,2})(?![\\d:])`) });
}
const NUMS = [[/(?<!\d)((?:19|20|25)\d\d)\s?[年년]\s*(\d{1,2})\s?[月월]\s*(\d{1,2})\s?[日일]?/g, 1, 2, 3], [/(?<!\d)(\d{1,2})\s?[月월]\s*(\d{1,2})\s?[日일]/g, 0, 1, 2], [/(?<!\d)(\d{1,2})\s+tháng\s+(\d{1,2})(?:[\s,]*(?:năm\s+)?((?:19|20)\d\d))?/giu, 3, 2, 1], [/(?<![\d.])((?:19|20|25)\d\d)([-/.])\s?(\d{1,2})\2\s?(\d{1,2})(?![\d:])/g, 1, 3, 4]], DMY = /(?<![\d./-])(\d{1,2})\s?([-/.])\s?(\d{1,2})\s?\2\s?((?:19|20|25)\d\d|\d\d)(?![\d:%])(?!\.\d)/g;
const CLOCKS = [/(?<=\bkl\.?\s?)(\d{1,2})[.:]([0-5]\d)(?!\d)/gi, /(?<![\d:.,/+-])(\d{1,2})\s?[:h]\s?([0-5]\d)(?::[0-5]\d)?(?![\d:])\s*([ap]\.?\s?m\b\.?)?/gi, /(?<![\d:.,/+-])(\d{1,2})\.([0-5]\d)(?![\d.])\s*([ap]\.?\s?m\b\.?|(?:uhr|hrs?|h)\b)/gi, /(?<![\d:.,/+-])([0-2]\d)([0-5]\d)\s?(hrs?|h|uhr)\b/gi, /(?<![\d:.,/+-])(\d{1,2})()\s?([ap]\.?\s?m\b\.?)/gi];
const DEP = /depart|\bdep\b|\bleav|journey|travel date|\bstart|abfahrt|abflug|hinfahrt|d[ée]part\b|salida|partenza|partida|vertrek|wyjazd|odjazd|отправл|出発|出发|출발|مغادرة|प्रस्थान|check.?in|anreise|boarding/iu, ARR = /arriv|\barr\b|ankunft|llegada|arrivo|chegada|aankomst|przyjazd|прибыт|到着|到达|도착|وصول|आगमन|check.?out|abreise|\bends?\b/iu, BAD = /book(?:ed|ing)\s*(?:date|on|time|made)|date of booking|issue|printed|birth|\bdob\b|invoice|order(?:ed)?\b|\bpaid|payment|purchas|expir|valid (?:un)?til|gebucht|buchungsdatum|ausgestellt|gekauft|geburt|[ée]mis|date d.achat|naissance|emisi[oó]n|emitid|compra|nacimiento|emess|nascita|cancel|refund|storn|बुकिंग|जन्म/iu, LASTS = /duration|dur[ée]e|dauer|duraci[oó]n|durata|total time/i;
const LABEL = /(?:\bpnr\b|\brecord locator|\bbooking|\breservation|\bconfirmation|\bbuchungs\p{L}*|\br[ée]servation|\breserva\b|\blocalizador|\bprenotazione|\breference\b|\bref\b)[\s.]*(?:no\b\.?|number|id\b|code|reference|ref\b\.?|n[°º]|nummer)?\s*[:#.]?\s*/giu, CODE = /^#?([A-Z0-9][A-Z0-9-]{4,17})(?![A-Za-z0-9])/, isCode = (c) => c && !/^(STATUS|NUMBER|ONLINE|CANCEL|TICKET|TRAVEL|OFFICE|AGENCY|CHARGE|DETAIL)$/.test(c) && (/\d/.test(c) || c.length === 6) && !/^\d{1,4}[-/.]\d{1,2}([-/.]\d+)?$/.test(c);
/** its: the words of one page -> {days: [{d, alt?, bare?, raw, box, t?, tb?, lab, line}], times: [{t, box, lab, line}], codes: [{c, box, line}], ways: [{from, to, box}]} */
export function look(its) {
  const M = months(), rs = rows(its).map((r) => { const ws = wordsOf({ its: r.its }, false); let s = ""; const at = ws.map((w) => { if (s) s += " "; const a = s.length; s += w.s; return [a, s.length, w]; }); return { s: latin(s), raw: s, at, y: r.y, z: r.size, segs: r.segs }; });
  const days = [], times = [], codes = [], boxOf = (r, a, b) => { const l = r.at.filter((w) => w[0] < b && w[1] > a).map((w) => w[2]); return { x: min(...l.map((w) => w.x)), x2: max(...l.map((w) => w.x2)), y: r.y - r.z, y2: r.y + r.z * 0.35 }; }, over = (a, b) => min(a.x2, b.x2) - max(a.x, b.x);
  /** The words that say what a number is: before it in the line, or above it in the same column. */
  const about = (i, a, box) => { const r = rs[i], left = r.s.slice(0, a), seg = left.slice(-34); if (DEP.test(seg) || ARR.test(seg) || BAD.test(seg)) { const l = [["dep", DEP], ["arr", ARR], ["bad", BAD]].map(([k, q]) => { let n = -1; for (const m of seg.matchAll(new RegExp(q.source, "giu"))) n = m.index; return [n, k]; }).sort((x, y) => y[0] - x[0]); return l[0][1]; }
    for (let k = i - 1; k >= 0 && k > i - 4 && r.y - rs[k].y < r.z * 5; k--) { const t = rs[k].segs.filter((g) => over({ x: g.x, x2: g.x2 }, { x: box.x - 6, x2: box.x2 + 6 }) > 0).map((g) => g.text).join(" "); if (BAD.test(t)) return "bad"; if (DEP.test(t)) return "dep"; if (ARR.test(t)) return "arr"; } return ""; };
  for (const [i, r] of rs.entries()) {
    const used = [], free = (a, b) => !used.some(([x, y]) => a < y && b > x), add = (m, q) => { const a = m.index, b = a + m[0].trimEnd().length; if (!free(a, b) || !q) return; used.push([a, b]); const box = boxOf(r, a, b); days.push({ ...q, raw: r.raw.slice(a, b).trim().replace(/[,.]$/, ""), box, i, a, lab: about(i, a, box), line: r.raw }); };
    const yr = (y) => (!y ? null : y.length === 2 ? 2000 + +y : +y > 2400 ? +y - 543 : +y), fix = (y, m, d) => { if (m > 12 || !m || !d || d > 31) return null; if (y == null) return isoOf(2028, m, d) ? { bare: [m, d] } : null; const x = isoOf(y, m, d); return x && { d: x }; };
    for (const m of r.s.matchAll(M.ymd)) add(m, fix(yr(m[1]), M.of.get(m[2].toLowerCase()), +m[3])); for (const m of r.s.matchAll(M.dmy)) add(m, fix(yr(m[3] || m[4]), M.of.get(m[2].toLowerCase()), +m[1])); for (const m of r.s.matchAll(M.mdy)) add(m, fix(yr(m[3]), M.of.get(m[1].toLowerCase()), +m[2]));
    for (const [re, y, mo, d] of NUMS) for (const m of r.s.matchAll(re)) add(m, fix(y ? yr(m[y]) : null, +m[mo], +m[d]));
    for (const m of r.s.matchAll(DMY)) { const y = yr(m[4]), a = isoOf(y, +m[3], +m[1]), b = isoOf(y, +m[1], +m[3]); if (a || b) add(m, a && b && a !== b ? { d: a, alt: b } : { d: a || b, sure: a ? "d" : "m", same: a === b }); }
    if (!LASTS.test(r.s)) for (const re of CLOCKS) for (const m of r.s.matchAll(re)) { let h = +m[1]; const p = /^[ap]/i.exec(m[3] || "")?.[0].toLowerCase(), a = m.index, b = a + m[0].trimEnd().length; if (!free(a, b) || h > 23 || (p && (!h || h > 12)) || /(?:gmt|utc)\s*[+-]?\s*$/i.test(r.s.slice(0, a))) continue; if (p) h = (h % 12) + (p === "p" ? 12 : 0); used.push([a, b]); const box = boxOf(r, a, b); times.push({ t: `${two(h)}:${m[2] || "00"}`, box, i, a, lab: about(i, a, box), line: r.raw }); }
    for (const m of r.raw.matchAll(LABEL)) { const a = m.index + m[0].length, c = CODE.exec(r.raw.slice(a))?.[1]; if (isCode(c) && free(a, a + c.length)) { codes.push({ c, box: boxOf(r, m.index, a + c.length), line: r.raw }); continue; } const n = rs[i + 1], box = boxOf(r, m.index, max(m.index + 1, a - 1)); if (c || !n || n.y - r.y > r.z * 3.5) continue; const w = n.at.find((x) => x[2].x < box.x2 && x[2].x2 > box.x && isCode(CODE.exec(x[2].s)?.[1])); if (w) { const nb = boxOf(n, w[0], w[1]); codes.push({ c: CODE.exec(w[2].s)[1], box: { x: min(box.x, nb.x), x2: max(box.x2, nb.x2), y: box.y, y2: nb.y2 }, line: `${r.raw} ${n.raw}` }); } }
  }
  // Where one numeric date shows which number is the day, that counts for this paper.
  const sure = [...new Set(days.filter((q) => q.sure && !q.same).map((q) => q.sure))]; if (sure.length === 1) for (const q of days) if (q.alt) { if (sure[0] === "m") q.d = q.alt; delete q.alt; }
  // The time that stands with a day: on its line, nearest first, or just above or below it.
  for (const q of days) { const same = times.filter((t) => t.i === q.i && !days.some((o) => o !== q && o.i === q.i && (q.a < o.a ? o.a < t.a : o.a > t.a))).sort((x, y) => (x.a < q.a) - (y.a < q.a) || Math.abs(x.a - q.a) - Math.abs(y.a - q.a))[0], near = same || times.filter((t) => t.i !== q.i && Math.abs(t.box.y - q.box.y) < (q.box.y2 - q.box.y) * 2.6 && over(t.box, { x: q.box.x - 10, x2: q.box.x2 + 10 }) > 0 && !days.some((o) => o.i === t.i)).sort((x, y) => Math.abs(x.box.y - q.box.y) - Math.abs(y.box.y - q.box.y))[0]; if (near) { q.t = near.t; q.tb = near.box; near.of = q; if (!q.lab && near.lab) q.lab = near.lab; } }
  // "From: Delhi" and "To: Agra", when both are written with their words.
  const segs = rs.flatMap((r) => r.segs.map((g, k) => ({ g, next: r.segs[k + 1], r }))), end = (re) => { for (const { g, next, r } of segs) { const m = re.exec(g.text.trim()); if (!m) continue; const v = (m[1] || next?.text || "").trim(); if (v && v.length < 60 && /\p{L}/u.test(v)) return { v: v.replace(/\s+/g, " "), box: { x: g.x, x2: m[1] ? g.x2 : next.x2, y: r.y - r.z, y2: r.y + r.z * 0.35 }, line: r.raw }; } return null; };
  const f = end(/^(?:from|von|origin|desde|partenza da)\s*:\s*(.*)$/i), g = end(/^(?:to|nach|destination|hasta|arrivo a)\s*:\s*(.*)$/i), ways = f && g && Math.abs(f.box.y - g.box.y) < 60 ? [{ from: f.v, to: g.v, box: { x: min(f.box.x, g.box.x), x2: max(f.box.x2, g.box.x2), y: min(f.box.y, g.box.y), y2: max(f.box.y2, g.box.y2) }, line: f.line === g.line ? f.line : `${f.line} ${g.line}` }] : [];
  return { days, times, codes, ways };
}

/* ---------- Opening ---------- */
/** How a camera held the picture (1 to 8), and the JPEG without the camera's notes, which can say where a person lives. The picture itself is not touched. */
function lens(b) {
  let turn = 1, p = 2; const keep = [b.subarray(0, 2)];
  while (p + 4 < b.length && b[p] === 255 && b[p + 1] !== 0xda) {
    const n = 2 + b[p + 2] * 256 + b[p + 3], note = b[p + 1] === 0xe1; if (!note) keep.push(b.subarray(p, p + n));
    else if (b[p + 4] === 69 && b[p + 5] === 120) try { const v = new DataView(b.buffer, b.byteOffset + p + 10, n - 10), le = v.getUint8(0) === 73, o = v.getUint32(4, le); for (let i = 0, c = v.getUint16(o, le); i < c; i++) if (v.getUint16(o + 2 + i * 12, le) === 0x112) turn = v.getUint16(o + 10 + i * 12, le); } catch { /* unreadable notes say nothing */ }
    p += n;
  }
  keep.push(b.subarray(p)); return { turn, blob: new Blob(keep) };
}
/** A picture as a PDF of one page in its own shape. */
async function photo(f) {
  const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), b = f.bytes; let im, pic = null, rot = 0;
  try { im = await loadImage(f.file); } catch { throw new UserError(`This browser cannot read “${f.name}”. Save it as a JPG first, then add it.`); }
  try { if (b[0] === 255 && b[1] === 0xd8) { const c = lens(b); rot = { 1: 0, 3: 180, 6: 90, 8: 270 }[c.turn]; if (rot != null) pic = await d.embedJpg(new Uint8Array(await c.blob.arrayBuffer())); } else if (b[0] === 0x89 && b[1] === 0x50) { pic = await d.embedPng(b); await pic.embed(); } } catch { pic = null; }
  if (!pic) { rot = 0; const w = im.naturalWidth || 800, h = im.naturalHeight || 600, k = min(1, 4000 / max(w, h)); pic = await d.embedPng(await toBytes(canvasOf(im, w * k, h * k, "#fff"))); }
  const wide = pic.width > pic.height, k = min((wide ? 842 : 595) / pic.width, (wide ? 595 : 842) / pic.height), pg = d.addPage([pic.width * k, pic.height * k]); pg.drawImage(pic, { x: 0, y: 0, width: pg.getWidth(), height: pg.getHeight() }); pg.setRotation(P.degrees(rot || 0));
  return new Blob([await savePdf(d)]);
}
const KEY = { paper: "TRPaper", plan: "TRPlan", mark: "TRMark" }, HOLD = ["id", "k", "d", "t", "d2", "t2", "from", "to", "place", "b", "whole", "o"], hold = (p) => Object.fromEntries(HOLD.filter((k) => p[k] != null && p[k] !== "" && p[k] !== false).map((k) => [k, p[k]]));
const told = (n, k) => { try { return JSON.parse(n.lookup(L.pdf.PDFName.of(k)).decodeText()); } catch { return null; } };
/** A folder made here -> its papers with what was entered, without the plan and the marks. For any other PDF only the number of pages. */
async function unpack(bytes) {
  const P = await L.lib(), N = P.PDFName.of; let d; try { d = await openLib(bytes); } catch { throw new UserError("could not be read. Repair it first, then add it."); }
  const ps = d.getPages(), mine = ps.map((p) => told(p.node, KEY.paper)); if (!mine.some((x) => x?.id)) return { n: ps.length, signed: ps.some((p) => signs(p)) }; let plan = null; const list = [], gone = [];
  for (const [i, p] of ps.entries()) {
    const f = told(p.node, KEY.plan); if (f) { plan ||= f; gone.push(i); continue; }
    const at = p.node.get(N(KEY.mark)), c = p.node.Contents(); if (at && c instanceof P.PDFArray) for (let k = c.size() - 1; k >= 0; k--) if (String(c.get(k)) === String(at)) { c.remove(k); break; }
    const an = p.node.Annots(); if (an) for (let k = an.size() - 1; k >= 0; k--) if (an.lookup(k)?.has?.(N(KEY.mark))) an.remove(k); for (const k of Object.values(KEY)) p.node.delete(N(k));
    const q = mine[i], was = list.at(-1), n = i - gone.length; if (was && (q ? q.id === was.id : !was.id)) was.ix.push(n); else list.push({ ...(q || {}), ix: [n], no: i + 1 });
  }
  for (const i of gone.reverse()) d.removePage(i); d.catalog.delete(N("Outlines")); d.catalog.delete(N("PageMode")); return { plan, list, blob: new Blob([await savePdf(d)]) };
}
const annots = (pg) => (pg.node.Annots()?.asArray() || []).map((r) => pg.doc.context.lookup(r)).filter((a) => a instanceof L.pdf.PDFDict);
/** The fields of a page that hold a digital signature. A signature is only good in its own file. */
const signs = (pg) => { const P = L.pdf, N = P.PDFName.of, l = []; for (let o of annots(pg)) for (let k = 0; o instanceof P.PDFDict && k < 4; o = o.lookup(N("Parent")), k++) { const v = o.lookup(N("V")); if (v instanceof P.PDFDict && v.has(N("ByteRange"))) l.push(o); } return l.length ? l : null; };
/** Links from page to page inside a ticket are kept: the number of the page is written down before copying, and the new page put in after it. */
function leads(from) {
  const P = L.pdf, N = P.PDFName.of, at = new Map(from.getPages().map((p, i) => [String(p.ref), i])), ctx = from.context, find = (d) => (d instanceof P.PDFArray ? d : null);
  for (const p of from.getPages()) for (const a of annots(p)) { a.delete(N("P")); const act = a.lookup(N("A")), go = act instanceof P.PDFDict && String(act.get(N("S"))) === "/GoTo", d = find(a.lookup(N("Dest")) || (go && act.lookup(N("D")))), n = d && at.get(String(d.get(0))); if (n == null && !go && !a.has(N("Dest"))) continue; a.delete(N("Dest")); if (go) a.delete(N("A")); if (n != null) a.set(N("TRTo"), ctx.obj(n)); }
}

/* ---------- The words of a paper. Two names written from the right stand after "From" and "To", because "A to B" could be read from either side ---------- */
const KINDS = ["Train", "Flight", "Bus", "Boat", "Hotel", "Ticket for a place", "ID", "Other"], RIDE = new Set(["Train", "Flight", "Bus", "Boat"]), ride = (p) => RIDE.has(p.k), overDay = (p) => ride(p) && p.t && p.t2 && !p.d2 && p.t2 <= p.t && !p.sameDay;
/** It lands or arrives earlier than it leaves, and nobody has said on which day. */
const overSay = (l) => { const n = l.filter(overDay); return n.length > 0 && `${n.length === 1 ? `“${n[0].place || [n[0].from, n[0].to].filter(Boolean).join(" to ") || n[0].f}” arrives` : `${n.length} papers arrive`} at an earlier time than ${n.length === 1 ? "it leaves" : "they leave"}, perhaps on the next day. Enter the day it arrives.`; };
const kindOf = (p) => (p.k === "ID" ? "ID copy" : p.k === "Other" || !p.k ? p.place || "Paper" : p.k === "Ticket for a place" ? "Ticket" : p.k), way = (p) => (ride(p) ? (p.from && p.to ? (hasRtl(p.from + p.to) ? `From ${p.from} to ${p.to}` : `${p.from} to ${p.to}`) : p.from ? `From ${p.from}` : p.to ? `To ${p.to}` : "") : p.k === "Other" || !p.k ? "" : p.place || "");
/** What stands below the name of a paper in the plan. say: how a day is written. */
function more(p, h12, say) {
  const l = []; if (ride(p) && p.from && p.to && hasRtl(p.from + p.to)) l.push(`From ${p.from}`, `To ${p.to}`); else if (way(p)) l.push(way(p));
  if (ride(p) && (p.t2 || (p.d2 && p.d2 !== p.d))) l.push(`Arrives ${[clock(p.t2, h12), p.d2 && p.d2 !== p.d && say(p.d2)].filter(Boolean).join(", ")}`);
  if (p.k === "Hotel" && p.d2) { const n = p.d ? gap(p.d, p.d2) : 0; l.push(`Until ${say(p.d2)}${n > 0 ? `, ${plural(n, "night")}` : ""}`); }
  if (p.b) l.push(`Booking ${p.b}`); return l;
}
const name = (p) => [kindOf(p), way(p)].filter(Boolean).join(", ");

/* ---------- The file ---------- */
const SHAPE = { phone: { S: [360, 740], M: 16, head: 24, day: 18, big: 17, text: 15.5, row: 52, col: 84, low: 30 }, a4: { S: [595.28, 841.89], M: 48, head: 25, day: 15, big: 13, text: 12, row: 34, col: 92, low: 44 }, letter: { S: [612, 792], M: 48, head: 25, day: 15, big: 13, text: 12, row: 34, col: 92, low: 44 } };
async function wrap(doc, text, w, o) {
  const res = []; let line = ""; for (let word of text.split(/\s+/)) { const t = line ? line + " " + word : word; if ((await measure(doc, t, o)) <= w) { line = t; continue; } if (line) res.push(line); while ((await measure(doc, word, o)) > w) { const g = Intl.Segmenter ? [...new Intl.Segmenter().segment(word)].map((x) => x.segment) : [...word]; if (g.length < 2) break; let n = g.length - 1; while (n > 1 && (await measure(doc, g.slice(0, n).join(""), o)) > w) n--; res.push(g.slice(0, n).join("")); word = g.slice(n).join(""); } line = word; } res.push(line); return res;
}
/** The day plan. groups: [[title, papers]], a paper with at (its first page, from 0) and ref (that page) once these are known. Drawn once to count the pages, then for good. */
async function plan(doc, groups, o, add) {
  const P = L.pdf, Z = SHAPE[o.page], [W, H] = Z.S, M = Z.M, IN = W - 2 * M, INK = "#111111", SOFT = "#444444", pages = []; let pg, y;
  const next = () => { pg = add(pages.length); pages.push(pg); y = H - M; }, need = (h) => { if (y - h < Z.low && y < H - M) { next(); return true; } return false; }, put = (t, x, q) => drawLine(doc, pg, t, { ...q, x, y });
  const para = async (t, q, k = 1.32) => { for (const l of await wrap(doc, t, IN, q)) { need(q.size * k); y -= q.size * k; await put(l, M, q); } }, all = groups.flatMap((g) => g[1]);
  next(); await para(o.name || "Day plan", { size: Z.head, bold: true, color: INK }, 1.25); const ds = all.flatMap((p) => [p.d, p.d && p.d2].filter(Boolean)); y -= 3; if (ds.length) await para(span(ds), { size: Z.text, color: INK }); await para("The times are as on the tickets, each in the time of its own place. If this plan and a ticket differ, the ticket counts.", { size: Z.text === 12 ? 10 : 14, color: SOFT }); y -= 8;
  for (const [title, list] of groups) {
    const T = { size: Z.day, bold: true, color: INK }, head = async (t) => { const l = await wrap(doc, t, IN - 16, T), h = l.length * Z.day * 1.3 + 9; need(h + Z.row); y -= h; pg.drawRectangle({ x: M - 6, y, width: IN + 12, height: h, color: P.rgb(0.91, 0.93, 0.98) }); const base = y; y += h - 3; for (const q of l) { y -= Z.day * 1.3; y += 1; await put(q, M + 2, T); y -= 1; } y = base; }; y -= 10; await head(title);
    for (const p of list) {
      const B = { size: Z.big, bold: true, color: INK }, S = { size: Z.text, color: INK }, no = p.at == null ? "" : `page ${p.at + 1}`, nw = no ? await measure(doc, no, { ...S, bold: true }) : 0, x = M + Z.col, w = IN - Z.col, first = await wrap(doc, kindOf(p), w - nw - 10, B), rest = []; for (const t of more(p, o.h12, (d) => short(d, o.lang))) rest.push(...(await wrap(doc, t, w, S)));
      const lh = Z.text * 1.36, h = max(Z.row, first.length * Z.big * 1.3 + rest.length * lh + 13); if (need(h)) await head(`${title}, more`); const top = y; y = top - 6; for (const [i, l] of first.entries()) { y -= Z.big * 1.3; if (!i && p.t) await put(clock(p.t, o.h12), M, B); if (!i && no) await drawLine(doc, pg, no, { ...S, bold: true, color: "#1B3FAE", x: W - M - nw, y }); await put(l, x, B); }
      for (const l of rest) { y -= lh; await put(l, x, S); } y = top - h; pg.drawLine({ start: { x: M - 6, y }, end: { x: W - M + 6, y }, thickness: 0.7, color: P.rgb(0.72, 0.74, 0.8) });
      if (p.ref) link(doc, pg, [M - 6, y, W - M + 6, top], p.ref, `Go to ${no}: ${[clock(p.t, o.h12), name(p)].filter(Boolean).join(" ")}`);
    }
  }
  return pages;
}
function link(doc, pg, rect, ref, words, own) { const P = L.pdf, N = P.PDFName.of, a = doc.context.obj({ Type: "Annot", Subtype: "Link", Rect: rect, Border: [0, 0, 0], Dest: [ref, "XYZ", null, null, null] }); a.set(N("Contents"), P.PDFHexString.fromText(words)); if (own) a.set(N(KEY.mark), doc.context.obj(1)); pg.node.addAnnot(doc.context.register(a)); }
/** The small mark goes only where the page is empty, with room around it, so that it never comes near a code. c: the page as drawn. False when there is no such place. */
async function mark(doc, pg, text, c, ref) {
  const P = L.pdf, z = visualSize(pg), s = min(4, max(0.6, min(z.w, z.h) / 595)), size = 9 * s, w = await measure(doc, text, { size }), k = c.width / z.w, pad = 9 * s, bw = w + 2 * pad, bh = size + 2 * pad, g = c.getContext("2d");
  const edge = 1 * s, spots = [edge, z.h - bh - edge].reverse().flatMap((y) => [(z.w - bw) / 2, z.w - bw - edge, edge].map((x) => [x, y])); // y from above
  for (const [x, y] of spots) {
    if (x < 0 || y < 0) continue; const d = g.getImageData(Math.floor(x * k), Math.floor(y * k), Math.ceil(bw * k), Math.ceil(bh * k)).data; let ok = true; for (let i = 0; i < d.length && ok; i += 4) ok = d[i] > 246 && d[i + 1] > 246 && d[i + 2] > 246; if (!ok) continue;
    let r; await visual(pg, async ({ m }) => { const X = x + pad, Y = z.h - y - bh + pad + size * 0.2; await drawLine(doc, pg, text, { x: X, y: Y, size, color: "#333333" }); const at = (a, b) => [m[0] * a + m[2] * b + m[4], m[1] * a + m[3] * b + m[5]], [a, b] = [at(x, z.h - y - bh), at(x + bw, z.h - y)]; r = [min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])]; });
    const a = pg.node.Contents(); if (a instanceof P.PDFArray) pg.node.set(P.PDFName.of(KEY.mark), a.get(a.size() - 1)); link(doc, pg, r, ref, "Back to the day plan", true); return true;
  }
  return false;
}
/** Bookmarks: the plan, then each day with its papers below it. tree: [[title, ref, [[title, ref]]]] */
function outline(d, tree) {
  const P = L.pdf, N = P.PDFName.of, C = d.context, root = C.nextRef(); d.catalog.set(N("Outlines"), root); d.catalog.set(N("PageMode"), N("UseOutlines"));
  const lay = (list, up) => { const refs = list.map(() => C.nextRef()); list.forEach(([t, ref, kids], i) => { const o = C.obj({ Dest: [ref, "XYZ", null, null, null] }); o.set(N("Title"), P.PDFHexString.fromText(t)); o.set(N("Parent"), up); if (i) o.set(N("Prev"), refs[i - 1]); if (refs[i + 1]) o.set(N("Next"), refs[i + 1]); if (kids?.length) { const k = lay(kids, refs[i]); o.set(N("First"), k[0]); o.set(N("Last"), k.at(-1)); o.set(N("Count"), C.obj(kids.length)); } C.assign(refs[i], o); }); return refs; };
  const l = lay(tree, root); C.assign(root, C.obj({ Type: "Outlines", First: l[0], Last: l.at(-1), Count: tree.reduce((a, t) => a + 1 + (t[2]?.length || 0), 0) }));
}

/* ---------- What is kept in this browser: what was typed, by a fingerprint of the file ---------- */
const typed = (x) => !!(x.k || x.d || x.whole || x.b || x.place || x.from || x.to), shelf = { get() { try { const v = JSON.parse(localStorage.getItem(store)); return v?.v === 1 && Array.isArray(v.list) ? v : null; } catch { return null; } }, set(v) { try { v ? localStorage.setItem(store, JSON.stringify(v)) : localStorage.removeItem(store); return true; } catch { return false; } } };
async function printOf(f) { try { return [...new Uint8Array(await crypto.subtle.digest("SHA-256", f.bytes))].slice(0, 10).map((x) => x.toString(16).padStart(2, "0")).join(""); } catch { return `${f.name}|${f.size}`; } }

/* ---------- The page ---------- */
const LANG = "en-GB ar bn de el es fa fr gu he hi id it ja ko mr ms nl pl pt ru sv ta te th tr uk ur vi zh".split(" "), langName = (l) => { if (l === "en-GB") return "English"; try { return new Intl.DisplayNames([l], { type: "language" }).of(l); } catch { return l; } };
const LETTER = /-(US|CA|MX|PH|CL|CO|VE|GT|CR|PA|DO|PR|SV|HN|NI)\b/i, handy = () => matchMedia("(pointer:coarse)").matches || innerWidth < 760;
const SAMPLE = [["Friday 12 March 2027", [["06:40", "Train", inIndia() ? "Delhi to Agra" : "Paris to Lyon", 2], ["", "Hotel", "Until Sun 14 March, 2 nights", 3]]], ["Sunday 14 March 2027", [["22:10", "Flight", "Arrives 05:30, Mon 15 March", 5]]], ["For the whole trip", [["", "ID copy", "", 7]]]];
function mount(root) {
  let all = [], cur = null, seat = null, added = 0, reading = false, queue = [], order = null, dmy = null, swap = null, sorting = null, keep = true, kept = null, year = null; const apart = new Set();
  const was0 = shelf.get(), opt = { page: handy() ? "phone" : LETTER.test(navigator.language || "") ? "letter" : "a4", h12: !!new Intl.DateTimeFormat(undefined, { hour: "numeric" }).resolvedOptions().hour12, lang: "en-GB", ...(was0?.opt || {}) };
  const btn = (label, onclick, k, cls = ".ghost.small", x) => el("button.btn" + cls, { type: "button", onclick, ...(k && { "data-k": k }), ...x }, label), fmt = (d) => long(d), tm = (t) => clock(t, opt.h12);
  const dz = dropzone({ multi: true, accept: ".pdf,image/*,.heic,.heif", label: "Add tickets, bookings and ID copies", onfiles: (l) => { if (swap && l.length) return replace(swap, l[0]); queue.push(...l); return take(); } }), rm = meter({ stop: true }), m = meter({ stop: true });
  const cam = el("input.vh", { type: "file", accept: "image/*", capture: "environment", tabindex: "-1", "aria-hidden": "true", onchange: () => { swap = null; const l = [...cam.files]; cam.value = ""; if (l.length) dz.take(l); } }), camB = btn("Take a photo", () => cam.click(), "cam", ".ghost", { hidden: !matchMedia("(pointer:coarse)").matches });
  for (const n of ["click", "drop"]) dz.box.addEventListener(n, (e) => { if (e.target !== dz.inp) swap = null; }, true); document.addEventListener("paste", () => { swap = null; }, true); dz.inp.addEventListener("cancel", () => { swap = null; });
  const ex = el("figure.trp-ex", {}, el("div", { "aria-hidden": "true" }, el("b.trp-ext", {}, "Agra and Goa"), SAMPLE.map(([d, l]) => [el("b.trp-exd", {}, d), l.map(([t, k, s, p]) => el("p", {}, el("b", {}, t), el("span", {}, el("b", {}, k), s && el("i", {}, s)), el("u", {}, "page " + p)))]).flat(2)), el("figcaption.small", {}, "A finished day plan. A tap on a line opens the ticket."));
  const list0 = el("div"), odd = el("p.bad", { role: "alert", hidden: true }), live = el("p.vh", { role: "status" }), sum = el("p.trp-sum"), seek = el("div"), quiet = el("ul.trp-quiet", { "aria-label": "To look at" }), days = el("div.trp-days"), look2 = el("div.trp-look", { role: "group", "aria-label": "How the day plan will look" });
  const s2 = el("section.step", { hidden: true }, el("h2", {}, "2. The papers, day by day"), rm.box, sum, seek, live, el("div.trp-desk", {}, el("div", {}, days, quiet), el("div.trp-side", {}, el("h3", {}, "The day plan as it will look"), look2)));
  const trip = el("input", { type: "text", maxlength: "80", autocomplete: "off", dir: "auto", oninput: () => changed() }), wide = (n) => (n.classList.add("wide"), n), pick = (label, list, k, hint) => field(label, el("select", { onchange: (e) => { opt[k] = k === "h12" ? e.target.value === "1" : e.target.value; paint(); show(); changed(); } }, list.map(([v, t]) => el("option", { value: v, selected: String(k === "h12" ? +opt.h12 : opt[k]) === v }, t))), hint);
  const s3 = el("section.step", { hidden: true }, el("h2", {}, "3. The day plan"), wide(field("Name of the trip", trip, "It stands on top and in the file name. May stay empty.")), wide(pick("Make the plan for", [["phone", "The phone: narrow and large"], ["a4", "Paper: A4"], ["letter", "Paper: Letter"]], "page", "The tickets keep their own size.")), wide(pick("Times", [["0", "24 hours, such as 18:05"], ["1", "am and pm, such as 6:05 pm"]], "h12")), wide(pick("Days and months in", LANG.map((l) => [l, langName(l)]), "lang", "For the names of days and months in the file. The other words stay English.")));
  const risk = el("div"), go = el("button.btn", { type: "button", onclick: () => make(false) }, "Make the folder"), say = el("p.small.trp-say"), few = el("p.small.trp-few"), run = el("section.step.run", { hidden: true }, el("h2", {}, "Save"), el("p.acts", {}, go), few, m.box), out1 = el("section.plate.out", { hidden: true, "aria-label": "Result" }), out2 = el("section.plate.out", { hidden: true, "aria-label": "Second file without ID copies" });
  const plate = el("div.plate.work.trp", {}, el("section.step", {}, el("h2", {}, "1. The papers"), dz.box, el("p.acts", {}, camB, cam), odd, list0, ex, el("p.small.trp-how", {}, "PDFs, photos and screenshots, all at once. To add a ticket later, open the finished folder here again together with the new ticket.")), s2, s3, run); s3.append(say); root.append(plate, out1, out2);
  const sig = () => JSON.stringify([order1(true).flatMap((g) => g[1]).map((p) => [hold(p), p.pages.map((q) => q.t)]), trip.value, opt]); trackLate(out1, plate, sig);
  // What was entered is lost to the person until it is in a file, so leaving asks first. Papers that were only added can be added again.
  const given = () => all.length > 0 && kept !== sig(); addEventListener("beforeunload", (e) => { if (given()) { e.preventDefault(); e.returnValue = ""; } });
  const wipe = () => { for (const o of [out1, out2]) { o.hidden = true; o.replaceChildren(); } };

  /* The order: by day, in a day by time, then as added. A paper moved by hand keeps its place in its day. The open paper stays where it is until it is closed. */
  const kindDay = (p, real) => { const q = !real && p === cur && seat ? seat : p; return q.whole ? "whole" : q.d || "none"; };
  function order1(real) {
    const by = new Map(); for (const p of all) { const k = kindDay(p, real); by.has(k) ? by.get(k).push(p) : by.set(k, [p]); }
    const time = (p) => (!real && p === cur && seat ? seat.t : p.t) || "~", ks = [...by.keys()].filter((k) => k[1] === "0" || k[1] === "9").sort(), res = (real ? [...ks, "whole", "none"] : ["none", ...ks, "whole"]).filter((k) => by.has(k));
    return res.map((k) => { const l = by.get(k).sort((a, b) => (time(a) < time(b) ? -1 : time(a) > time(b) ? 1 : a.no - b.no)), put = l.filter((p) => p.o != null).sort((a, b) => a.o - b.o); if (put.length) for (const p of l.filter((p) => p.o == null)) { const i = put.findIndex((q) => time(q) > time(p)); put.splice(i < 0 ? put.length : i, 0, p); } return [k, put.length ? put : l]; });
  }
  const flat = () => order1().flatMap((g) => g[1]), groupName = (k) => (k === "none" ? "No day yet" : k === "whole" ? "For the whole trip" : fmt(k)), bare = () => all.filter((p) => !p.d && !p.whole);
  const title = (p) => [p.d ? short(p.d) : p.whole ? "Whole trip" : "No day yet", tm(p.t), p.k || p.place ? name(p) : p.f].filter(Boolean).join(", ");

  /* One thing after the other is drawn, and only a few files are open at once. */
  const open = new Map(); let line = Promise.resolve(); const inLine = (fn) => { const r = line.then(fn); line = r.catch(() => {}); return r; };
  async function jsOf(s) { let t = open.get(s); if (!t) { t = await openBlob(s.blob); while (open.size > 3) { const [k, o] = open.entries().next().value; open.delete(k); o.destroy().catch(() => {}); } } open.delete(s); open.set(s, t); return t.promise; }
  const draw1 = (q, o, rot) => inLine(async () => { const p = await (await jsOf(q.s)).getPage(q.i + 1); return render(p, { ...o, rotation: rot ?? (p.rotate + q.t) % 360 }); });
  /* The page behind the questions, kept while its questions are asked. */
  let sheet = null; const sheetOf = async (q, rot) => { if (sheet?.q !== q || sheet.rot !== rot) sheet = { q, rot, c: draw1(q, { width: 1300 }, rot) }; return sheet.c; };

  function changed() { clearTimeout(changed.t); changed.t = setTimeout(() => { note(); preview(); }, 350); out1.late?.(); }
  function note() {
    if (!keep) return; const mine = all.filter((p) => p.h && typed(p)); if (!mine.length) return; const old = shelf.get(), hs = new Set(all.map((p) => p.h).filter(Boolean)), rest = (old?.list || []).filter((x) => !hs.has(x.h));
    shelf.set({ v: 1, name: trip.value.trim(), opt, list: [...rest, ...all.filter((p) => p.h).map((p) => ({ h: p.h, ix: p.pages.map((q) => q.i), r: p.pages.map((q) => q.t), ...hold(p) }))].slice(-200) });
  }
  function shelfNote() {
    if (!keep) return; const v = shelf.get(); const said1 = v?.list.filter(typed).length; if (!said1 && !all.length) return list0.replaceChildren(); const ds = (v?.list || []).flatMap((x) => [x.d, x.d2].filter(Boolean)), here = all.length > 0;
    list0.replaceChildren(el("div.trp-note", {}, el("p", {}, here ? "What you enter is kept in this browser. The papers are not." : `This browser still has what you entered for ${plural(said1, "paper")}${v.name ? `, “${v.name}”` : ""}${ds.length ? `, ${span(ds)}` : ""}. It has no papers. Add the same files again and it comes back.`), btn("Forget the list", () => { shelf.set(null); keep = !all.length; list0.replaceChildren(el("p.small", { tabindex: "-1" }, keep ? "The list is gone from this browser." : "The list is gone from this browser, and this page keeps nothing more. Your papers are still open here.")); list0.firstChild.focus(); }, "forget")));
  }
  shelfNote();

  async function take() {
    if (reading) return; reading = true; const mine = given(); wipe(); odd.hidden = true; s2.hidden = false; ex.hidden = true; close(); const bad = [], fresh = [], extra = []; let k = 0, back = 0, folder = false; show(); const v = shelf.get();
    try {
      while (queue.length) {
        const f = queue[0]; rm.set(k / (k + queue.length), `Opening paper ${k + 1} of ${k + queue.length}`); await tick();
        try {
          const u = f.pdf ? await unpack(f.bytes).catch((e) => { throw e instanceof UserError ? new UserError(`“${f.name}” ${e.message}`) : e; }) : null;
          if (u?.list) {
            const s = { blob: u.blob }; let twice = 0; for (const q of u.list) if (q.id && [...all, ...fresh].some((p) => p.id === q.id)) twice++; else fresh.push({ ...q, ix: null, no: null, own: !!q.id, f: `Page ${q.no} of ${f.name}`, file: f.file, pages: q.ix.map((i) => ({ s, i, t: 0 })) });
            if (twice) extra.push(`${plural(twice, "paper")} of “${f.name}” ${twice === 1 ? "is" : "are"} already here and ${twice === 1 ? "was" : "were"} not added again.`); folder = true; if (u.plan?.name && !trip.value.trim()) trip.value = u.plan.name;
          } else {
            const h = await printOf(f), s = { blob: f.pdf ? new Blob([f.bytes]) : await photo(f) }, n = u?.n || 1, at = { f: f.name, file: f.file, h, ...(u?.signed && { signed: true }), ...(f.wasLocked && { locked: true }), ...(!f.pdf && { photo: true }) }, old = (v?.list || []).filter((x) => x.h === h && x.ix?.every((i) => i < n)), ixs = old.flatMap((x) => x.ix), full = ixs.length > 0 && new Set(ixs).size === ixs.length && ![...all, ...fresh].some((p) => p.h === h);
            if (full) { for (const x of old) { const { ix, r, ...rest } = x; fresh.push({ ...at, ...Object.fromEntries(HOLD.filter((k) => rest[k] != null).map((k) => [k, rest[k]])), pages: ix.map((i, j) => ({ s, i, t: r?.[j] || 0 })) }); if (typed(x)) back++; } const miss = Array.from({ length: n }, (_, i) => i).filter((i) => !ixs.includes(i)); if (miss.length) fresh.push({ ...at, pages: miss.map((i) => ({ s, i, t: 0 })) }); if (v.name && !trip.value.trim()) trip.value = v.name; }
            else fresh.push({ ...at, pages: Array.from({ length: n }, (_, i) => ({ s, i, t: 0 })) });
          }
        } catch (e) { if (e?.name === "Stopped") throw e; if (!(e instanceof UserError)) console.warn(e); bad.push(e instanceof UserError ? e.message : `“${f.name}” could not be opened, so it was left out.`); }
        queue.shift(); k++;
      }
      for (const [i, p] of fresh.entries()) { rm.set(i / fresh.length, `Looking for days and times in paper ${i + 1} of ${fresh.length}`); await search(p, false); }
      rm.done();
    } catch (e) { queue = []; rm.fail(e, false, { say: "Stopped. The papers opened so far are here." }); }
    for (const p of fresh) ready(p); all.push(...fresh); reading = false; odd.textContent = [...bad, ...extra].join(" "); odd.hidden = !odd.textContent;
    if (!all.length) { s2.hidden = s3.hidden = run.hidden = true; ex.hidden = false; return; } if (!mine) kept = sig(); busy(true); shelfNote(); note(); if (all.includes(cur)) show(); else { const n = bare().find((p) => fresh.includes(p)) || bare()[0]; if (n) go2(n, false); else show(); } preview();
    if (folder) toast("Your folder is open. New papers go to their place."); else if (back) toast(`What you entered for ${plural(back, "paper")} came back.`);
  }
  function ready(p) { p.id ||= uid(); p.no = added++; for (const k of ["k", "from", "to", "place", "b", "t", "t2"]) p[k] ||= ""; p.d ||= null; p.d2 ||= null; p.whole = !!p.whole; p.o ??= null; p.finds ||= { days: [], times: [], codes: [], ways: [] }; p.not ||= new Set(); p.sameDay = !!p.d2 || !!p.sameDay; return p; }
  /** Looks for days, times and booking numbers on the first pages. ocr: pictures are read too. */
  async function search(p, ocr) {
    const src = new Map(), got = { days: [], times: [], codes: [], ways: [] }; let text = "";
    try { for (const q of p.pages.slice(0, 4)) { let d = src.get(q.s); if (!d) src.set(q.s, (d = await openJs(new Uint8Array(await q.s.blob.arrayBuffer())))); const r = await readPage(await d.getPage(q.i + 1), { ocr: ocr ? "auto" : "off" }); if (r.needs) p.scan = true; const x = look(r.items), rot = r.page.getViewport({ scale: 1 }).rotation; text += r.items.map((i) => i.s).join(" "); for (const k of Object.keys(got)) got[k].push(...x[k].map((o) => ({ ...o, q, rot, w: r.w, h: r.h, key: `${k}${q.i}:${round(o.box.x)}:${round(o.box.y)}` }))); } if (ocr) p.read = true; }
    catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); if (ocr) throw e; } finally { for (const d of src.values()) d.loadingTask.destroy().catch(() => {}); }
    // A second look by the finder of the medical file: when a paper has dates only that one knows, the page says that there may be more.
    const l = [...new Set(got.days.map((q) => q.d).filter(Boolean))]; p.missed = !l.length && datesOf(text).length > 0; p.finds = got; p.not = new Set();
  }
  const unread = () => all.filter((p) => p.scan && !p.read && !p.d && !p.whole);
  async function readAll() {
    const l = unread(); reading = true; close(); show(); let got = 0; try { for (const [i, p] of l.entries()) { rm.set(i / l.length, `Reading ${i + 1} of ${l.length}. The first one takes longest.`); await search(p, true); if (p.finds.days.length) got++; } rm.done(); toast(got ? `Days found in ${got} of ${plural(l.length, "paper")}. You say which one is right.` : "No days were found. Type them from the papers."); } catch (e) { await rm.fail(e, false, { say: "Stopped. What was read so far is kept." }); }
    reading = false; const n = l.find((p) => p.finds.days.length) || l[0]; go2(n, true);
  }

  /* The days and their cards */
  function thumb(p) { const q = p.pages[0], key = q.t; if (p.pic?.key === key && p.pic.q === q) return p.pic.c; const c = el("canvas", { "aria-hidden": "true" }); p.pic = { key, q, c }; draw1(q, { width: 120 }).then((x) => { c.width = x.width; c.height = x.height; c.getContext("2d").drawImage(x, 0, 0); }).catch((e) => console.warn(e)); return c; }
  function card(p, k, l) {
    const i = l.indexOf(p), on = p === cur, sort = sorting === k, lines = more(p, opt.h12, (d) => short(d)); // the name of the file helps only while nothing else says what it is
    const face = [thumb(p), el("span", {}, el("b", {}, [tm(p.t), p.k || p.place ? kindOf(p) : "What is it?"].filter(Boolean).join("  ")), lines.length ? lines.map((t) => el("i", { dir: "auto" }, t)) : el("i.trp-f", {}, p.f), p.pages.length > 1 && el("i", {}, plural(p.pages.length, "page")), !reading && twinOf(p) && el("em", {}, "Here twice?"))];
    if (!sort) return el("li", { "data-id": p.id }, el("button.trp-one", { type: "button", "data-k": "p" + p.id, "aria-expanded": String(on), onclick: () => (on ? close(true) : go2(p, true)) }, face, el("s", { "aria-hidden": "true" })), on && ed);
    const h = el("button.trp-grip", { type: "button", "data-k": "g" + p.id, "aria-label": `Move ${name(p)}, ${i + 1} of ${l.length}. Arrow keys up and down, or drag.`, onkeydown: (e) => { const d = { ArrowUp: -1, ArrowDown: 1 }[e.key]; if (d) { e.preventDefault(); move(k, p, d, "g"); } }, onpointerdown: (e) => drag(e, k, p) }, el("span", { "aria-hidden": "true" }, "≡"));
    return el("li.trp-mv", { "data-id": p.id }, h, el("span.trp-one", {}, face), el("span.trp-ar", {}, btn("↑", () => move(k, p, -1, "u"), "u" + p.id, ".ghost.small", { disabled: !i, "aria-label": `${name(p)} up` }), btn("↓", () => move(k, p, 1, "n"), "n" + p.id, ".ghost.small", { disabled: i === l.length - 1, "aria-label": `${name(p)} down` })));
  }
  const seatAll = (l) => l.forEach((q, i) => (q.o = i));
  function move(k, p, d, by) { const l = order1().find((g) => g[0] === k)[1], i = l.indexOf(p), j = i + d; if (j < 0 || j >= l.length) return; l.splice(i, 1); l.splice(j, 0, p); seatAll(l); show(by + p.id); if (document.activeElement?.disabled || document.activeElement === document.body) plate.querySelector(`[data-k="g${p.id}"]`)?.focus(); live.textContent = `${name(p)}, ${j + 1} of ${l.length}`; changed(); }
  function drag(e, k, p) {
    if (e.button) return; const g = e.currentTarget, li = g.closest("li"), ul = li.parentNode; g.setPointerCapture(e.pointerId); li.classList.add("trp-drag"); let y = e.clientY, tick1 = 0;
    const step = () => { const o = [...ul.children].filter((x) => x !== li).find((x) => { const r = x.getBoundingClientRect(); return y < r.top + r.height / 2; }); if ((o || null) !== li.nextElementSibling) { ul.insertBefore(li, o || null); g.setPointerCapture?.(e.pointerId); } const edge = y < 70 ? -9 : y > innerHeight - 110 ? 9 : 0; if (edge) scrollBy(0, edge); tick1 = edge ? requestAnimationFrame(step) : 0; };
    const mv = (x) => { y = x.clientY; if (!tick1) step(); }, up = () => { cancelAnimationFrame(tick1); g.removeEventListener("pointermove", mv); for (const n of ["pointerup", "pointercancel"]) g.removeEventListener(n, up); const l = [...ul.children].map((x) => all.find((q) => q.id === x.dataset.id)); seatAll(l); show("g" + p.id); live.textContent = `${name(p)}, ${l.indexOf(p) + 1} of ${l.length}`; changed(); };
    g.addEventListener("pointermove", mv); for (const n of ["pointerup", "pointercancel"]) g.addEventListener(n, up);
  }
  function show(focus) {
    const at = focus || document.activeElement?.dataset?.k, gs = order1(), sel = document.activeElement; s3.hidden = run.hidden = !all.length;
    // The open form is moved, not made again, so that a field being typed in keeps its place.
    const live1 = cur && ed.contains(sel) ? [sel, sel.selectionStart, sel.selectionEnd] : null;
    days.replaceChildren(...gs.map(([k, l]) => el("section.trp-day" + (k === "none" ? ".trp-no" : ""), { "aria-label": groupName(k) }, el("div.trp-h", {}, el("h3", {}, groupName(k)), l.length > 1 && k !== "none" && !reading && btn(sorting === k ? "Done" : "Change the order", () => { sorting = sorting === k ? null : k; close(); show("s" + k); }, "s" + k)), el("ul", {}, l.map((p) => card(p, k, l))))));
    if (live1 && ed.contains(live1[0])) { live1[0].focus({ preventScroll: true }); try { live1[0].setSelectionRange(live1[1], live1[2]); } catch { /* not a text field */ } } else if (at && !s2.hidden) plate.querySelector(`[data-k="${CSS.escape(at)}"]`)?.focus({ preventScroll: true });
    const n = bare().length, ds = all.flatMap((p) => [p.d, p.d && p.d2].filter(Boolean)); sum.textContent = !all.length ? "" : `${plural(all.length, "paper")}${ds.length ? `, ${span(ds)}` : ""}. ${n ? `${n} ${n === 1 ? "has" : "have"} no day yet.` : "All have a place."}`;
    const r = unread(); seek.hidden = !r.length || reading; if (!seek.hidden) seek.replaceChildren(el("div.trp-note", {}, el("p", {}, `${r.length === 1 ? "1 paper is a photo or scan" : `${r.length} papers are photos or scans`}, so no day was looked for. You can type it, or let this page read the pictures. That happens on this device and takes a while.`), btn("Look for days in the pictures", readAll, "ocr")));
    quiet.replaceChildren(...(reading ? [] : gaps()).map((t) => el("li", {}, t))); quiet.hidden = !quiet.children.length; go.disabled = reading || !all.length;
    const bare2 = all.filter((p) => (!p.k || p.k === "Other") && !p.place).length; say.textContent = [overSay(all), n && `${plural(n, "paper")} without a day ${n === 1 ? "goes" : "go"} to the end.`, bare2 > 0 && `${plural(bare2, "paper")} ${bare2 === 1 ? "does" : "do"} not say what ${bare2 === 1 ? "it is" : "they are"}, so the plan only says “Paper” there.`, all.some((p) => p.locked) && "A locked paper opens without its password in the folder."].filter(Boolean).join(" "); say.hidden = !say.textContent; few.textContent = n ? `${n} still without a day` : ""; few.hidden = !n;
  }
  /** Things worth a look, only on this page: a night without a bed, two papers at the same time, a day that runs backwards. */
  function gaps() {
    const l = [], on = all.filter((p) => p.d && !p.whole), beds = on.filter((p) => p.k === "Hotel"), rides = on.filter(ride);
    if (beds.length) { const ds = [...beds, ...rides].flatMap((p) => [p.d, p.d2].filter(Boolean)).sort(), none = []; for (let d = ds[0], n = 0; d < ds.at(-1) && n < 400; d = plus(d, 1), n++) if (!beds.some((p) => p.d <= d && (p.d2 ? d < p.d2 : d === p.d)) && !rides.some((p) => p.d <= d && p.d2 && d < p.d2)) none.push(d); if (none.length && none.length < 11) l.push(`No bed for the night of ${none.slice(0, 3).map((d) => short(d)).join(", ")}${none.length > 3 ? ` and ${none.length - 3} more` : ""}, going by these papers.`); }
    for (const p of beds) if (!p.d2) l.push(`${name(p)} does not say until when.`);
    const seen = new Map(); for (const p of rides.filter((p) => p.t)) { const k = `${p.d} ${p.t}`, q = seen.get(k); if (!q) seen.set(k, p); else if (name(q) !== name(p)) l.push(`Two papers for the same time: ${name(q)} and ${name(p)}, ${short(p.d)}, ${tm(p.t)}.`); }
    for (const p of on) if (p.d2 && (p.k === "Hotel" ? p.d2 <= p.d : ride(p) && gap(p.d, p.d2) < -1)) l.push(`${name(p)}: the last day is not after the first one.`); return l;
  }
  function go2(p, move) { if (p !== cur) { cur = p; seat = { d: p.d, t: p.t, whole: p.whole }; sorting = null; see.open = false; page = 0; large = false; } paint(); show(move ? "p" + p.id : null); if (move) { live.textContent = `${title(p)}. ${ask.textContent ? "There is a question." : ""}`; days.querySelector(`[data-id="${p.id}"]`)?.scrollIntoView({ block: "start" }); } }
  /** Closes the open paper, which then goes to its place. */
  function close(focus) { if (!cur) return; const p = cur; cur = seat = null; sheet = null; if (focus === true) { show("p" + p.id); days.querySelector(`[data-id="${p.id}"]`)?.scrollIntoView({ block: "nearest" }); live.textContent = title(p); } }

  /* The open paper: what it is, one question at a time, the fields, and the paper itself */
  const kinds = el("div.trp-kinds", { role: "group", "aria-label": "What is it?" }), ask = el("div.trp-ask", { role: "group", tabindex: "-1" }), form = el("div.trp-form"), cv = el("canvas", { role: "img" }), turn = el("div.trp-row"), see = el("details.plus.trp-see", { ontoggle: () => see.open && view() }, el("summary", {}, "Look at the whole paper"), turn, el("div.trp-page", {}, cv)), acts = el("div.trp-row.trp-acts"), ed = el("div.trp-ed", {}, kinds, ask, form, see, acts); let page = 0, large = false, drawn = 0;
  const DATE = (v, fn) => { const i = el("input", { type: "date", min: "2000-01-01", max: "2099-12-31", value: v || "", oninput: () => { const [y, a, b] = i.value.split("-").map(Number), d = i.value ? isoOf(y, a, b) : null; if (d ? y >= 2000 : !i.validity.badInput) fn(d); } }); return i; }, TIME = (v, fn) => { const i = el("input", { type: "time", value: v || "", oninput: () => { if (i.value || !i.validity.badInput) fn(i.value.slice(0, 5)); } }); return i; }, TEXT = (v, fn, x) => { const i = el("input", { type: "text", maxlength: "70", autocomplete: "off", dir: "auto", value: v, oninput: () => fn(i.value.trim().replace(/\s+/g, " ")), ...x }); return i; };
  /** After a change: the card and the plan follow. The form is drawn again only when its fields change. */
  const set = (x, again) => { const p = cur; if (!p) return; if (("d" in x && x.d !== p.d) || ("t" in x && x.t !== p.t) || ("whole" in x && x.whole !== p.whole)) p.o = null; Object.assign(p, x); if (x.d) year = +x.d.slice(0, 4); if (again) paint(true); else question(); show(); changed(); };
  function paint(stay) {
    if (!cur) return; const p = cur, at = document.activeElement?.dataset?.k;
    kinds.replaceChildren(el("b.trp-q", {}, "What is it?"), ...KINDS.map((k) => btn(k, () => { const id = k === "ID"; set({ k: p.k === k ? "" : k, ...(id && p.k !== k && !p.d ? { whole: true } : p.k === "ID" ? { whole: false } : {}) }, true); if (!ask.hidden) ask.scrollIntoView({ block: "nearest" }); }, "k" + k, ".ghost.small.trp-chip", { "aria-pressed": String(p.k === k) })));
    const f = [], day = ride(p) ? "Day it leaves" : p.k === "Hotel" ? "Day you arrive" : "Day"; if (!p.whole) f.push(field(day, DATE(p.d, (d) => set({ d })))); f.push(btn(p.whole ? "Give it a day" : "For the whole trip, no day", () => set(p.whole ? { whole: false } : { whole: true, d: null, t: "" }, true), "wh", ".ghost.small", { "aria-pressed": String(p.whole) }));
    if (!p.whole) f.push(field(ride(p) ? "Time it leaves" : "Time", TIME(p.t, (t) => set({ t })), "As written on the paper."));
    if (ride(p)) f.push(wide(field("From", TEXT(p.from, (from) => set({ from })))), wide(field("To", TEXT(p.to, (to) => set({ to })))), field("Time it arrives", TIME(p.t2, (t2) => set({ t2, sameDay: !!p.d2 })), "As written, in the time of that place."), field("Day it arrives", DATE(p.d2, (d2) => set({ d2, sameDay: true })), "Only if it is another day."));
    else if (p.k === "Hotel") f.push(wide(field("Name or place", TEXT(p.place, (place) => set({ place })))), field("Day you leave", DATE(p.d2, (d2) => set({ d2 }))));
    else f.push(wide(field(p.k === "ID" ? "Whose, or what" : p.k === "Ticket for a place" ? "Place" : "Name in the plan", TEXT(p.place, (place) => set({ place })), p.k === "Other" || !p.k ? "Such as insurance." : p.k === "ID" ? "Such as passport, Anna. It stands in the plan." : "")));
    if (p.k !== "ID") f.push(wide(field("Booking number", TEXT(p.b, (b) => set({ b }), { dir: "ltr", autocapitalize: "characters", spellcheck: "false" }))));
    form.replaceChildren(...f); const l = flat(), i = l.indexOf(p), pr = l[i - 1], q = twinOf(p), rest = bare().filter((x) => x !== p), nx = rest.find((x) => x.no > p.no) || rest[0];
    acts.replaceChildren(...[q && el("div.trp-note", {}, el("p", {}, el("b", {}, "This seems to be here twice. "), `The other one is “${q.f}”, ${title(q)}.`), el("div.trp-row", {}, btn("Leave this one out", () => drop(p), "tw"), btn("Keep both", () => { apart.add([p.id, q.id].sort().join()); paint(); show(); }, "kb"))), nx && btn(`Next without a day (${rest.length})`, () => go2(nx, true), "nx", ".small"), btn("Done", () => close(true), "ok", nx ? ".ghost.small" : ".small"), btn("Replace the file", () => { swap = p; dz.inp.click(); }, "rp"), p.pages.length > 1 && btn("Cut into single pages", () => split(p), "ct"), pr && btn("Belongs to the one before", () => join(pr, p), "jn", ".ghost.small", { title: title(pr) }), btn("Leave out", () => drop(p), "dr")].filter(Boolean));
    question(); if (!stay) see.open = innerWidth >= 900 || (!ask.children.length && !p.d && !p.whole); if (see.open) view(); if (at && at !== document.activeElement?.dataset?.k) ed.querySelector(`[data-k="${CSS.escape(at)}"]`)?.focus({ preventScroll: true });
  }
  async function view() {
    if (!cur) return; const p = cur, n = ++drawn; page = min(page, p.pages.length - 1); const q = p.pages[page]; cv.setAttribute("aria-label", `Page ${page + 1} of ${p.pages.length} of ${p.f}`); cv.parentNode.classList.toggle("large", large);
    const again = (k) => view().then(() => turn.querySelector(`[data-k=${k}]:enabled`)?.focus({ preventScroll: true }));
    turn.replaceChildren(...[p.pages.length > 1 && btn("Page before", () => { page--; again("v0"); }, "v0", ".ghost.small", { disabled: !page }), p.pages.length > 1 && el("span", {}, `Page ${page + 1} of ${p.pages.length}`), p.pages.length > 1 && btn("Page after", () => { page++; again("v1"); }, "v1", ".ghost.small", { disabled: page > p.pages.length - 2 }), btn(large ? "Smaller" : "Larger", () => { large = !large; again("lg"); }, "lg"), btn("Turn", () => { q.t = (q.t + 90) % 360; again("tn"); show(); changed(); }, "tn", ".ghost.small", { "aria-label": "Turn this page to the right" })].filter(Boolean));
    try { const x = await draw1(q, { width: large ? 1600 : 900 }); if (n !== drawn) return; cv.width = x.width; cv.height = x.height; cv.getContext("2d").drawImage(x, 0, 0); } catch (e) { console.warn(e); }
  }

  /* Questions. Each shows the piece of the paper it means, and can be answered only when that piece is on the screen. */
  const near = (p, m1, d) => { if (p.d) { const y = +p.d.slice(0, 4), l = [y, y + 1, y + 2, y + 3, y + 4].map((k) => isoOf(k, m1, d)).filter(Boolean); return l.find((x) => gap(p.d, x) >= -1) || l[0]; } const from = year || +today().slice(0, 4), c = [from, from + 1].map((y) => isoOf(y, m1, d)).filter(Boolean); return (year ? c[0] : c.find((x) => x >= today()) || c.at(-1)) || isoOf(from + 2, m1, d) || isoOf(from + 3, m1, d); }, RANK = { dep: 0, "": 1, arr: 2, bad: 3 };
  function asks(p) {
    if (p.k === "ID" || p.whole) return null; const F = p.finds, fresh = (l) => l.filter((q) => !p.not.has(q.key)), ends = ride(p) || p.k === "Hotel";
    if (!p.d) { const l = fresh(F.days).filter((q, i, a) => a.findIndex((x) => x.raw === q.raw && x.t === q.t && x.lab === q.lab) === i).sort((a, b) => RANK[a.lab] - RANK[b.lab]); if (l.length) return { kind: "day", q: l[0], left: l.length - 1 }; return p.not.size && F.days.length ? { kind: "none" } : null; }
    if (!p.t && p.k !== "Hotel") { const l = fresh(F.times).filter((q) => q.lab !== "bad" && q.lab !== "arr" && (!q.of || q.of.d === p.d || q.of.alt === p.d)).sort((a, b) => RANK[a.lab] - RANK[b.lab]); if (l.length) return { kind: "time", q: l[0], left: l.length - 1 }; }
    if (ends && !p.d2) { const l = fresh(F.days).filter((q) => q.lab !== "bad" && q.key !== p.dayKey).map((q) => ({ q, d: q.bare ? near(p, ...q.bare) : q.alt && gap(p.d, q.d) !== gap(p.d, q.alt) && Math.abs(gap(p.d, q.alt)) < Math.abs(gap(p.d, q.d)) ? q.alt : q.d })).filter(({ q, d }) => { const n = gap(p.d, d); return p.k === "Hotel" ? n > 0 && n < 90 : n >= -1 && n < 4 && (n !== 0 || (q.t && q.t !== p.t && !p.t2)) && !(p.t2 && !q.t); }).sort((a, b) => (a.q.lab === "arr" ? 0 : 1) - (b.q.lab === "arr" ? 0 : 1)); if (l.length) return { kind: "end", q: l[0].q, d: l[0].d, left: l.length - 1 }; }
    if (ride(p) && !p.t2) { const l = fresh(F.times).filter((q) => q.lab === "arr" && !q.of); if (l.length) return { kind: "land", q: l[0], left: l.length - 1 }; }
    if (overDay(p)) return { kind: "over" };
    if (ride(p) && !p.from && !p.to) { const l = fresh(F.ways); if (l.length) return { kind: "way", q: l[0], left: 0 }; } if (!p.b) { const l = fresh(F.codes).filter((q, i, a) => a.findIndex((x) => x.c === q.c) === i); if (l.length) return { kind: "code", q: l[0], left: l.length - 1 }; } return null;
  }
  let asked = "";
  function question() {
    const p = cur, a = asks(p), key = a ? `${p.id} ${a.kind} ${a.q?.key || ""} ${p.k} ${dmy} ${opt.h12} ${a.d || ""} ${year}` : ""; if (key === asked && ask.dataset.of === p.id && a) return; asked = key; ask.dataset.of = p.id; ask.hidden = !a; if (!a) { ask.replaceChildren(); if (!p.d && !p.whole && p.missed) { ask.hidden = false; ask.replaceChildren(el("p.small", {}, "This paper seems to have a date, but its place was not found. Look at the paper and type the day.")); } return; }
    const { kind, q } = a, had = ask.contains(document.activeElement); let ready1 = 0, words1, kids = [], note1 = "";
    // A tap counts only when the piece has been on the screen for a moment, and the second tap of two never does.
    const ans = (label, fn, k, cls) => btn(label, (e) => { const r = (pic || ask).getBoundingClientRect(); if (e.detail > 1 || !ready1 || performance.now() - ready1 < 600) return; if (r.bottom < 40 || r.top > innerHeight - 40) return ask.scrollIntoView({ block: "center" }); fn(); after(); }, k, cls, { "aria-disabled": "true" }), after = () => { if (cur === p) { ask.querySelector("button") ? ask.focus({ preventScroll: true }) : (form.querySelector("input,button"))?.focus({ preventScroll: true }); live.textContent = ask.getAttribute("aria-label") && !ask.hidden ? "" : title(p); } }, no = () => { p.not.add(q.key); for (const x of p.finds.days) if (kind === "day" && x.raw === q.raw && x.t === q.t && x.lab === q.lab) p.not.add(x.key); question(); show(); }, other = a.left ? (kind === "code" || kind === "way" ? "No" : "Another") : "No";
    const when = (d, t) => [plain(d), tm(t)].filter(Boolean).join(", ");
    if (kind === "none") { words1 = "None of the days in this paper was right."; kids = [el("p.small", {}, "Type the day below, as it stands on the paper."), el("div.trp-row", {}, btn("Ask again", () => { p.not = new Set(); question(); ask.focus({ preventScroll: true }); }, "a0"))]; }
    else if (kind === "over") { words1 = `It leaves at ${tm(p.t)} and arrives at ${tm(p.t2)}. On which day does it arrive?`; note1 = "Both times are as on the ticket, so only the ticket can say."; kids = [el("div.trp-row", {}, ans(`The next day, ${short(plus(p.d, 1))}`, () => set({ d2: plus(p.d, 1), sameDay: true }, true), "a1", ".small"), ans("The same day", () => set({ sameDay: true }, true), "a2", ".small"), ans("Another day", () => { p.sameDay = true; question(); [...form.querySelectorAll("input[type=date]")].at(-1)?.focus(); }, "a3"))]; }
    else if (kind === "code") { words1 = `Is this the booking number? ${q.c}`; kids = [ans("Yes", () => set({ b: q.c }, true), "a1", ".small"), ans(other, no, "a2")]; }
    else if (kind === "way") { words1 = `Is this the way? ${q.from} to ${q.to}`; kids = [ans("Yes", () => set({ from: q.from, to: q.to }, true), "a1", ".small"), ans("No", no, "a2")]; }
    else if (kind === "time" || kind === "land") { words1 = `${kind === "land" ? "Is this the time it arrives?" : ride(p) ? "Is this the time it leaves?" : "Is this the time?"} ${tm(q.t)}`; kids = [ans("Yes", () => set(kind === "land" ? { t2: q.t } : { t: q.t }, true), "a1", ".small"), ans(other, no, "a2")]; }
    else {
      const what = kind === "end" ? (ride(p) ? "Is this when it arrives?" : "Is this the day you leave?") : ride(p) ? "Is this the day it leaves?" : p.k === "Hotel" ? "Is this the day you arrive?" : p.k === "Ticket for a place" ? "Is this the day of the visit?" : "Is this the day for this paper?";
      const yes = (d) => () => { if (kind === "end") return set(ride(p) ? { d2: d === p.d ? null : d, sameDay: true, ...(q.t && { t2: q.t }) } : { d2: d }, true); p.dayKey = q.key; set({ d, ...(q.t && !p.t && p.k !== "Hotel" ? { t: q.t } : {}) }, true); };
      if (q.alt && !dmy && kind === "day") { words1 = `${what} The paper says ${q.raw}, and that can be two days.`; note1 = "The other papers here are then read the same way, and you are still asked each time."; kids = [ans(when(q.d, q.t), () => { dmy = "d"; yes(q.d)(); }, "a1", ".small"), ans(when(q.alt, q.t), () => { dmy = "m"; yes(q.alt)(); }, "a2", ".small"), ans(a.left ? "Another" : "Neither", no, "a3")]; }
      else { const d = a.d || (q.bare ? near(p, ...q.bare) : q.alt && dmy === "m" ? q.alt : q.d), o = q.alt && kind === "day" ? (d === q.d ? q.alt : q.d) : null; words1 = `${what} ${when(d, p.k === "Hotel" ? "" : q.t)}`; if (q.bare) note1 = `The paper says ${q.raw}, without a year. Check that ${d.slice(0, 4)} is right.`; else if (o) note1 = `The paper says ${q.raw}.`; kids = [ans("Yes", yes(d), "a1", ".small"), o && ans(`No, ${plain(o)}`, yes(o), "a2"), ans(o && !a.left ? "Neither" : other, no, "a3")].filter(Boolean); }
      if (q.lab === "bad") note1 = `${note1} This line may be about the booking or the person, not the journey.`.trim();
    }
    let pic = null; const wake = () => { ready1 = performance.now(); setTimeout(() => { if (asked === key) for (const b of ask.querySelectorAll("[aria-disabled]")) b.removeAttribute("aria-disabled"); }, 600); };
    if (q) { pic = el("canvas", { role: "img", "aria-label": `This piece of the paper: ${q.line.slice(0, 160)}` }); kids = [el("div.trp-piece", {}, pic), note1 && el("p.small", {}, note1), el("div.trp-row", {}, kids)]; piece(pic, q).catch((e) => { console.warn(e); const t = el("p", {}, `The line says: ${q.line.slice(0, 160)}`); pic.replaceWith(t); pic = t; }).then(wake); } else { if (note1) kids.unshift(el("p.small", {}, note1)); wake(); }
    ask.setAttribute("aria-label", `${words1} ${note1}`.trim()); ask.replaceChildren(...[el("b.trp-q", {}, words1), ...kids].filter(Boolean)); if (had) ask.focus({ preventScroll: true });
  }
  /** The part of the page around what was found, with a frame on it. */
  async function piece(c, q) {
    const sh = await sheetOf(q.q, q.rot), k = sh.width / q.w, b = q.tb && Math.abs(q.tb.y - q.box.y) < 60 ? { x: min(q.box.x, q.tb.x), x2: max(q.box.x2, q.tb.x2), y: min(q.box.y, q.tb.y), y2: max(q.box.y2, q.tb.y2) } : q.box, lh = q.box.y2 - q.box.y, w = min(q.w, max(300, lh * 22, b.x2 - b.x + 60)), h = min(q.h, max(b.y2 - b.y + lh * 3.4, 60)), x = min(max(0, b.x - w * 0.35, b.x2 + 30 - w), q.w - w), y = min(max(0, b.y - (h - (b.y2 - b.y)) / 2), q.h - h);
    c.width = round(w * k); c.height = round(h * k); const g = c.getContext("2d"); g.drawImage(sh, x * k, y * k, w * k, h * k, 0, 0, c.width, c.height); g.strokeStyle = "#1B3FAE"; g.lineWidth = 2.5 * k * 0.6; const one = q.tb && Math.abs(q.tb.y - q.box.y) < 2 && max(q.tb.x - q.box.x2, q.box.x - q.tb.x2) < lh * 1.2; for (const r of one ? [b] : [q.box, q.tb].filter(Boolean)) g.strokeRect((r.x - x - 3) * k, (r.y - y - 2) * k, (r.x2 - r.x + 6) * k, (r.y2 - r.y + 4) * k);
  }

  /* Papers in and out */
  const twinOf = (p) => (p.h ? all.find((x) => x !== p && x.h === p.h && !apart.has([p.id, x.id].sort().join()) && x.pages.map((q) => q.i).join() === p.pages.map((q) => q.i).join()) : null);
  function drop(p) { const l = flat(), i = l.indexOf(p), n = l[i + 1] || l[i - 1]; close(); all = all.filter((x) => x !== p); show(n && "p" + n.id); if (!all.length) sum.textContent = "No papers are left. Add some above."; changed(); toast("Left out. Your own file is not touched.", { label: "Put it back", run: () => { all.push(p); show("p" + p.id); changed(); } }); }
  const findsOf = (p, l) => Object.fromEntries(Object.entries(p.finds).map(([k, v]) => [k, v.filter((x) => l.includes(x.q))]));
  function split(p) {
    close(); const kids = p.pages.map((q, i) => ready({ ...p, id: i ? null : p.id, pages: [q], finds: findsOf(p, [q]), pic: null, not: new Set(), dayKey: null, b: i ? "" : p.b, o: p.o })); all = all.filter((x) => x !== p).concat(kids); go2(kids[0], true); changed();
    toast(`Cut into ${plural(kids.length, "paper")}. The day and the way are copied to each.`, { label: "Undo", run: () => { if (!kids.every((x) => all.includes(x))) return; close(); all = all.filter((x) => !kids.includes(x)).concat(p); go2(p, true); changed(); } });
  }
  function join(a, b) {
    close(); const one = a.h === b.h ? a.h : null, j = { ...b, ...Object.fromEntries(HOLD.filter((k) => a[k]).map((k) => [k, a[k]])), whole: !a.d && !!(a.whole || b.whole), id: uid(), h: one, f: a.f, file: a.file, also: [a.file, b.file, ...(a.also || []), ...(b.also || [])], pages: [...a.pages, ...b.pages], finds: Object.fromEntries(Object.keys(a.finds).map((k) => [k, [...a.finds[k], ...b.finds[k]]])), not: new Set([...a.not, ...b.not]), no: a.no, o: a.o, pic: null, scan: a.scan || b.scan, read: a.read && b.read, signed: a.signed || b.signed, locked: a.locked || b.locked }; all = all.filter((x) => x !== a && x !== b).concat(j); go2(j, true); changed();
    toast("The two are one paper now.", { label: "Undo", run: () => { if (!all.includes(j)) return; close(); all = all.filter((x) => x !== j).concat(a, b); go2(b, true); changed(); } });
  }
  /** A changed ticket in the place of the old one. What was entered stays, and is asked about again where the new ticket has something to say. */
  async function replace(p, f) {
    swap = null; if (!all.includes(p) || reading) return; reading = true; const old = { ...p }; try {
      rm.set(0.3, `Opening ${f.name}`); const u = f.pdf ? await unpack(f.bytes) : null; if (u?.list) throw new UserError("That is a whole folder. Add it with the button at the top."); const s = { blob: f.pdf ? new Blob([f.bytes]) : await photo(f) }, n = u?.n || 1, q = { pages: Array.from({ length: n }, (_, i) => ({ s, i, t: 0 })), finds: null, not: new Set() }; rm.set(0.7, "Looking for days and times"); await search(q, false);
      Object.assign(p, { ...q, f: f.name, file: f.file, also: null, h: await printOf(f), signed: u?.signed, locked: f.wasLocked, photo: !f.pdf, scan: q.scan, read: false, pic: null, dayKey: null }); rm.done(); wipe();
    } catch (e) { reading = false; await rm.fail(e, false, { say: "Stopped. The old file is still here." }); show(); return; }
    reading = false; sheet = null; asked = ""; const found = p.finds.days.filter((x) => x.d).some((x) => x.d === p.d || x.alt === p.d); go2(p, true); see.open = true; changed(); const undo = { label: "Undo", run: () => { if (!all.includes(p)) return; Object.assign(p, old); sheet = null; asked = ""; go2(p, true); changed(); } };
    toast(p.d ? (found ? `Replaced. ${plain(p.d)} is on the new ticket too. Check the time.` : `Replaced. The day and time are still from the old ticket. Check them.`) : "Replaced.", undo);
  }

  /* The plan as it will look: made with the same lines as the file */
  let pv = 0, showing = Promise.resolve();
  const groups1 = (l) => { const inn = new Set(l); return order1(true).map(([k, ps]) => [k === "none" ? "Without a day" : k === "whole" ? "For the whole trip" : long(k, opt.lang), ps.filter((p) => inn.has(p)), k]).filter((g) => g[1].length); };
  const planOf = async (gs, o) => { const P = await L.lib(), d = await P.PDFDocument.create(); const ps = await plan(d, gs, o, () => d.addPage(SHAPE[o.page].S)); return [d, ps.length]; }, opts = () => ({ ...opt, name: trip.value.trim().replace(/\s+/g, " ") });
  function preview() {
    const n = ++pv; showing = showing.then(async () => {
      if (n !== pv || !all.length || reading) return; try {
        const gs = groups1(all), o = opts(); const lay = (c) => { let at = c; return planOf(gs.map(([t, l]) => [t, l.map((p) => { const q = { ...p, at: c == null ? 998 : at }; at += p.pages.length; return q; })]), o); }, [, c] = await lay(); if (n !== pv) return; let r = await lay(c); if (r[1] !== c) r = await lay(r[1]); const [d] = r, t = await openBlob(new Blob([await savePdf(d)])), js = await t.promise, l = [];
        for (let i = 1; i <= min(4, js.numPages); i++) { if (n !== pv) break; const x = await render(await js.getPage(i), { width: o.page === "phone" ? 720 : 1000 }); x.setAttribute("role", "img"); x.setAttribute("aria-label", `Day plan, page ${i} of ${js.numPages}. ${i === 1 ? gs.map(([t, l]) => `${t}: ${l.map((p) => [tm(p.t), name(p)].filter(Boolean).join(" ")).join("; ")}`).join(". ").slice(0, 1500) : ""}`); l.push(x); } t.destroy().catch(() => {});
        if (n === pv) { look2.className = "trp-look" + (o.page === "phone" ? " trp-tall" : ""); look2.replaceChildren(...l, ...(js.numPages > 4 ? [el("p.small", {}, `And ${plural(js.numPages - 4, "more page")}.`)] : [])); }
      } catch (e) { console.warn(e); }
    });
  }

  /* Saving */
  async function make(second) {
    if (cur) close(); show(); const gs = groups1(second ? all.filter((p) => p.k !== "ID") : all), l = gs.flatMap((g) => g[1]), n = l.reduce((a, p) => a + p.pages.length, 0), o = opts(), used = sig(), box = second ? out2 : out1, M1 = second ? m2 : m; if (!second) { wipe(); out1.used = used; } go.disabled = true; clearTimeout(changed.t); note();
    try {
      M1.set(0.02, "Putting the papers in order"); const P = await L.lib(), N = P.PDFName.of, d = await P.PDFDocument.create({ updateMetadata: false }), srcs = new Map(), copy = new Map(); let k = 0, signed = false;
      for (const p of l) { signed ||= p.signed; for (const q of p.pages) { if (!srcs.has(q.s)) srcs.set(q.s, []); srcs.get(q.s).push(q); } }
      for (const [s, qs] of srcs) {
        M1.set(0.02 + 0.3 * (k / n), "Putting the papers in order"); try { const from = await openLib(new Uint8Array(await s.blob.arrayBuffer())), ps = from.getPages(); leads(from); for (const i of new Set(qs.map((q) => q.i))) for (const f of signs(ps[i]) || []) f.delete(N("V")); (await d.copyPages(from, qs.map((q) => q.i))).forEach((c, i) => copy.set(qs[i], c)); }
        catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); throw new UserError(`“${l.find((x) => x.pages.includes(qs[0])).f}” could not be added. Leave it out, or repair it first.`); } k += qs.length; await tick();
      }
      const at = new Map(), done = []; for (const p of l) { at.set(p, done.length); for (const [i, q] of p.pages.entries()) { const c = d.addPage(copy.get(q)); if (q.t) c.setRotation(P.degrees((c.getRotation().angle + q.t) % 360)); c.node.set(N(KEY.paper), P.PDFHexString.fromText(JSON.stringify(i ? { id: p.id } : hold(p)))); done.push([c, q, p, i]); } }
      const count = async (n) => (await planOf(gs.map(([t, ps]) => [t, ps.map((p) => ({ ...p, at: n == null ? 998 : at.get(p) + n }))]), o))[1], c = await count(await count()), fronts = await plan(d, gs.map(([t, ps]) => [t, ps.map((p) => ({ ...p, at: at.get(p) + c, ref: done[at.get(p)][0].ref }))]), o, (i) => d.insertPage(i, SHAPE[o.page].S)); for (const f of fronts) f.node.set(N(KEY.plan), P.PDFHexString.fromText(JSON.stringify({ name: o.name })));
      for (const [pg, q, p] of done) for (const a of annots(pg)) { const to = a.lookup(N("TRTo")); if (!to) continue; a.delete(N("TRTo")); const t = done.find((x) => x[2] === p && x[1].i === to.asNumber() && x[1].s === q.s); if (t) a.set(N("Dest"), d.context.obj([t[0].ref, "XYZ", null, null, null])); }
      // The mark: which day, and which page of this paper. Nothing when the page has no empty edge.
      let bare1 = 0; for (const [i, [pg, q, p, j]] of done.entries()) { M1.set(0.34 + 0.58 * (i / n), `Page ${i + 1} of ${n}`); const day = p.whole ? "Whole trip" : p.d ? short(p.d, o.lang) : "No day", pic = await draw1(q, { width: 1000 }); if (!(await mark(d, pg, p.pages.length > 1 ? `${day}, ${j + 1} of ${p.pages.length}` : day, pic, fronts[0].ref))) bare1++; pic.width = pic.height = 0; await tick(); }
      outline(d, [["Day plan", fronts[0].ref], ...gs.map(([t, ps]) => [t, done[at.get(ps[0])][0].ref, ps.map((p) => [[clock(p.t, o.h12), name(p)].filter(Boolean).join(" "), done[at.get(p)][0].ref])])]); d.setTitle(o.name || "Day plan"); M1.set(0.95, "Writing the file"); const bytes = await savePdf(d); M1.done();
      const safe = o.name.replace(/[\\/:*?"<>|\u0000-\u001f\u200b-\u200f\u202a-\u202e\u2066-\u2069]+/g, " ").trim(), ds = l.flatMap((p) => [p.d, p.d && p.d2].filter(Boolean)), file = [safe || "Travel folder", ds.length && span(ds), second && "without ID copies"].filter(Boolean).join(", ") + ".pdf", r = out(file, bytes, { of: [...new Set(l.flatMap((p) => p.also || [p.file]).filter(Boolean))], note: `${plural(l.length, "paper")}, ${plural(n + c, "page")}` }), ids = l.filter((p) => p.k === "ID").length;
      results(box, [r], { did: "Put travel papers in order", ...(second && { name: "without ID copies" }), note: [second && "This file has no ID copies, and its plan does not name them.", overSay(l), "The plan has what you entered. The tickets count. Some places want paper or their own app, so keep the first files too.", signed && "Joining takes away a digital signature, so keep the original of a signed paper.", l.some((p) => p.locked) && "A paper that was locked opens without its password in this file.", bare1 > 0 && `${plural(bare1, "page")} ${bare1 === 1 ? "has" : "have"} no empty edge, so ${bare1 === 1 ? "it has" : "they have"} no day mark.`, bytes.length > 2e7 && "It is large to send. Compress makes it smaller, but check that the codes can still be read."].filter(Boolean).join(" "), saveFirst: true, ...(!second && extras(l, ids, r)) }); if (!second) kept = used;
    } catch (e) { await M1.fail(e, false, { say: "Stopped. Nothing was saved. Your papers are still here." }); } finally { go.disabled = false; }
  }
  const m2 = meter({ stop: true });
  function extras(l, ids, r) {
    const base = document.documentElement.dataset.base, k = [], k2 = [], dated = l.filter((p) => p.d);
    if (ids) k.push(el("div.trp-note", {}, el("p", {}, el("b", {}, `The folder has ${plural(ids, "ID cop").replace(/cop$/, "copy").replace(/cops$/, "copies")}. `), "Whoever gets the file can read them."), el("div.trp-row", {}, l.length > ids && btn("Make a second file without them", () => make(true), "x2"), btn("Lock with a password", async (e) => { const b = e.currentTarget; b.disabled = true; try { await handTo(base + "protect-pdf/", [r]); } catch { toast("This browser could not pass the file on. Download it, then open it in Protect PDF."); } b.disabled = false; }, "lk")), m2.box, el("p.small", {}, "You can also write on a copy what it is for: ", el("a", { href: base + "purpose-line/" }, "a line across the ID copy"), ".")));
    if (dated.length) k2.push(el("details.plus", {}, el("summary", {}, "Put the days in a calendar"), el("p.small", {}, "One entry for each paper, as a whole day with the time in its name, so that no time zone can move it. Booking numbers are left out, because calendars are often shared."), btn("Save the calendar file", async () => { try { const b = await ics(dated); toast.off?.(); const a = el("a", { href: URL.createObjectURL(b), download: r.name.replace(/\.pdf$/, ".ics") }); document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 60000); } catch (e) { console.warn(e); toast("The calendar file could not be made. Check your connection and try again."); } }, "cal")));
    const part = (x) => (x.length ? el("div.trp", {}, x) : null); return { html: part(k), more: part(k2) };
  }
  async function ics(l) {
    const { fold, value } = await import("./calendar.js"), n = (d) => d.replace(/-/g, ""), stamp = new Date().toISOString().replace(/[-:]|\.\d+/g, ""), v = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Travel folder//EN", "CALSCALE:GREGORIAN"];
    for (const p of l) v.push("BEGIN:VEVENT", `UID:trip-${p.id}@travel-folder`, `DTSTAMP:${stamp}`, `DTSTART;VALUE=DATE:${n(p.d)}`, `DTEND;VALUE=DATE:${n(plus(p.k === "Hotel" && p.d2 > p.d ? p.d2 : p.d, 1))}`, `SUMMARY:${value([tm(p.t), name(p)].filter(Boolean).join(" "))}`, `DESCRIPTION:${value(more({ ...p, b: "" }, opt.h12, (d) => said(d, LONG)).join("\n"))}`, "TRANSP:TRANSPARENT", "END:VEVENT"); v.push("END:VCALENDAR", ""); return new Blob([v.map(fold).join("\r\n")], { type: "text/calendar" });
  }
  return dz;
}
export default { "travel-folder": { mount } };
