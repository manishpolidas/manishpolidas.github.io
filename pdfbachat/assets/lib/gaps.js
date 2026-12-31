// "Is a page missing?": reads the numbers printed on the pages and says which are missing, there twice or in the wrong place. Not every number counts, but the one that stands in the same place and goes up by one. Look: gaps.css.
// Nothing is changed until the person presses a button, and what the page is not sure of is asked, never claimed.
import { L, el, items, rows, drawn, render, ocr, ocrWords, langSelect, startLangs, openLib, savePdf, embedPic, loadImage, canvasOf, toBytes, out, stem, plural, tick, isRtl, intake, UserError } from "./core.js";
import { dropzone, meter, results, busy, toast, field, askPassword, errorText } from "./ui.js";
import { carry, keepPages } from "./ops-pages.js";
import { papers, strip, large } from "./strip.js";
import { shade, pieces } from "./upright.js";

/* ---------- Numbers in a line of text ---------- */
/** Digits of any script as 0 to 9, one for one. */
export const ascii = (s) => s.replace(/(?![0-9])\p{Nd}/gu, (c) => { let z = c.codePointAt(0), n = z > 0x1d7cd && z < 0x1d800 ? (z - 0x1d7ce) % 10 : 0; if (z < 0x1d7ce || z > 0x1d7ff) while (n < 9 && /\p{Nd}/u.test(String.fromCodePoint(z - 1))) { z--; n++; } return String(n).padEnd(c.length, " "); });
const ROMAN = /^m{0,3}(cm|cd|d?c{0,3})(xc|xl|l?x{0,3})(ix|iv|v?i{0,3})$/i, RV = { i: 1, v: 5, x: 10, l: 50, c: 100, d: 500, m: 1000 };
const fromRoman = (s) => [...s.toLowerCase()].reduce((n, c, i, a) => n + (RV[c] < (RV[a[i + 1]] || 0) ? -RV[c] : RV[c]), 0);
const toRoman = (n) => { let s = ""; for (const [v, r] of [[1000, "m"], [900, "cm"], [500, "d"], [400, "cd"], [100, "c"], [90, "xc"], [50, "l"], [40, "xl"], [10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]]) while (n >= v) { s += r; n -= v; } return s; };
const WORD = "pages?|pag\\.?|pgs?\\.?|p\\.|seite|página|pagina|páx\\.?|strona|str\\.|strana|sivu|sayfa|side|sida|blatt|bladzijde|blz\\.?|oldal|halaman|trang|sheet|folio|стр(?:аница|\\.)?|с\\.|σελίδα|صفحة|صفحه|صفحات|ص|דף|עמוד|पृष्ठ|पेज|पान|পৃষ্ঠা|পাতা|પાનું|પૃષ્ઠ|ਪੰਨਾ|பக்கம்|పేజీ|ಪುಟ|പേജ്|หน้า|第|頁|页|ページ|쪽|페이지";
const OF = "\\/|of|von|de|di|do|sur|van|av|af|z|ze|od|из|із|από|of the|dari|من|از|سے|מתוך|में से|का|की|এর|共|out of";
const LOOSE = (t) => t.replace(/[\u0600-\u06FF](?=[\u0600-\u06FF])/g, "$&\\s?"), WORDS = LOOSE(WORD), OFS = LOOSE(OF); // some files draw Arabic letters one by one
const PAGE = new RegExp(`(?:^|[^\\p{L}])(?:${WORDS})(?![\\p{L}])|第|頁|页|ページ|쪽|페이지`, "iu"), PAIR = new RegExp(`(?<![\\p{L}\\p{N}.,:/-])(\\d{1,5})(\\s*(?:页|頁|ページ)?\\s*[,，]?\\s*(?:${OFS})\\s*(?:页|頁)?\\s*)(\\d{1,5})(?![\\p{N}/:-]|[.,]\\d)`, "giu");
const DECO = "\\s\\-–—−_|\\[\\](){}<>«»‹›·•*~.:=⁃‒";
const blank = (t, r) => t.replace(r, (m) => "\u0001".repeat(m.length));
/** The numbers in a line that could be a page number: [{v, r: Roman, pre: "A-", T: the last page when "of 84" is printed, said: 2 with a word for page, 1 alone, 0 among other words, a, b: place in the text, bare: the line without its numbers}] */
export function numbersIn(text) {
  let s = ascii(text.replace(/[\u200E\u200F\u202A-\u202E\u2066-\u2069]/g, " ")), m; const res = [], page = PAGE.test(s), bare = s.replace(/\d+/g, "#").trim(), all = s;
  s = blank(s, /\b\d{1,4}([-/.])\d{1,2}\1\d{1,4}\b/g); s = blank(s, /\b\d{1,2}:\d{2}(?::\d{2})?\b/g); s = blank(s, /\S*(?:@|www\.|https?:)\S*/gi);
  const put = (v, a, b, o = {}) => res.push({ v, a, b, r: false, pre: "", T: null, said: page ? 2 : 0, bare, ...o });
  for (m of s.matchAll(PAIR)) if (+m[1] <= +m[3]) { const day = +m[1] < 13 && +m[3] > 1899 && +m[3] < 2101; put(+m[1], m.index, m.index + m[1].length, day ? {} : { T: +m[3], said: 2 }); /* 3/2026 is a month */ s = s.slice(0, m.index) + "\u0001".repeat(m[0].length) + s.slice(m.index + m[0].length); }
  const tail = s.match(/共\s*(\d{1,5})\s*[页頁]/); if (tail && !res.length) { s = blank(s, /共\s*\d{1,5}\s*[页頁]/); const n = s.match(/\d{1,5}/); if (n && +n[0] <= +tail[1]) { put(+n[0], n.index, n.index + n[0].length, { T: +tail[1], said: 2 }); s = s.slice(0, n.index) + "\u0001".repeat(n[0].length) + s.slice(n.index + n[0].length); } }
  s = blank(s, /[₹$€£¥]\s?\d[\d.,]*|\d[\d.,]*\s?[%₹€£¥]/g);
  for (m of s.matchAll(/(?<![\p{L}\p{N}\-–.])([A-Z]{1,3}|\d{1,2})\s?([-–.])\s?(\d{1,4})(?![\p{L}\p{N}/]|[-–.,:]\d)/gu)) { const alone = !all.replace(m[0], "").replace(new RegExp(WORDS, "giu"), "").replace(new RegExp(`[${DECO}]`, "g"), ""); if (m[2] === "." && !alone) continue; const k = m.index + m[0].length - m[3].length; put(+m[3], k, k + m[3].length, { pre: m[1] + "-", said: page ? 2 : alone ? 1 : 0 }); }
  s = blank(s, /\d[\d.,]*[.,]\d+/g);
  for (m of s.matchAll(/(?<![\p{L}\p{N}#+/])\d{1,7}(?![\p{L}\p{N}/%])/gu)) { const alone = new RegExp(`^[${DECO}]*\\d+[${DECO}]*$`).test(all); put(+m[0], m.index, m.index + m[0].length, { said: page ? 2 : alone ? 1 : 0, w: m[0].length }); }
  const w = all.replace(new RegExp(`^(?:${WORDS})(?![\\p{L}])`, "iu"), "").replace(new RegExp(`^[${DECO}]+|[${DECO}]+$`, "g"), ""); if (/^[ivxlcdm]{1,9}$/i.test(w) && ROMAN.test(w) && (w === w.toLowerCase() || w === w.toUpperCase())) { const a = all.lastIndexOf(w); put(fromRoman(w), a, a + w.length, { r: true, said: page ? 2 : 1 }); }
  return res;
}
/** Candidates of one page: numbers near its edges, and in its first and last lines. its: items as from items(), with W and H of the page. Boxes in parts of the page. */
export function nearEdge(its, W, H, scan) {
  const flat = its.filter((i) => i.s.trim()), list = [], up = rows(flat), n = up.length; const add = (text, runs, ang) => {
    let at = 0; const spans = runs.map((i) => { const k = text.indexOf(i.s.trim(), at), a = k < 0 ? at : k; at = a + i.s.trim().length; return [a, at, i]; });
    for (const c of numbersIn(text)) {
      const [a, b, i] = spans.find(([p, q]) => c.a >= p && c.a < q) || spans[0], L = Math.max(1, b - a), rtl = isRtl(i.s), f = Math.min(1, Math.max(0, (c.a - a) / L)), g = Math.min(1, Math.max(f, (c.b - a) / L)), s = i.size; let x, y, w, h;
      if (!ang) { x = i.x + i.w * (rtl ? 1 - g : f); w = i.w * (g - f); y = i.y - s * 0.8; h = s; } else { const t = (ang * Math.PI) / 180, p = [i.x + Math.cos(t) * i.w * f, i.y + Math.sin(t) * i.w * f], q = [i.x + Math.cos(t) * i.w * g, i.y + Math.sin(t) * i.w * g], up2 = [Math.sin(t) * s * 0.8, -Math.cos(t) * s * 0.8], X = [p[0], q[0], p[0] + up2[0], q[0] + up2[0]], Y = [p[1], q[1], p[1] + up2[1], q[1] + up2[1]]; x = Math.min(...X); w = Math.max(...X) - x; y = Math.min(...Y); h = Math.max(...Y) - y; }
      list.push({ ...c, box: [x / W, y / H, w / W, h / H], cx: (x + w / 2) / W, cy: (y + h / 2) / H, conf: i.conf ?? null, scan: !!scan, raw: scan ? text : null });
    }
  };
  up.forEach((r, k) => { const y = r.y / H, edge = y < 0.14 || y > 0.86 || k < 2 || k > n - 3; for (const g of r.segs) if (edge || g.x2 / W < 0.1 || g.x / W > 0.9) add(g.text, g.runs, 0); });
  for (const i of flat) if (i.ang) { const x = i.x / W, y = i.y / H; if (x < 0.14 || x > 0.86 || y < 0.14 || y > 0.86) add(i.s, [i], i.ang); }
  return list.slice(0, 80);
}

/* ---------- Which of them is the page number ---------- */
const STEPS = [1, 2, -1, -2, 0.5], median = (l) => [...l].sort((a, b) => a - b)[l.length >> 1];
/** cands: for each page its candidates. Gives for each page the number that is printed on it, or null: {v, v2 the second number when two pages share a sheet, r, pre, T, box, scan}. */
export function assign(cands, fixed = []) {
  const n = cands.length, got = cands.map((_, i) => fixed[i] || null), free = new Set([...Array(n).keys()].filter((i) => !got[i])); let k = 0;
  for (const c of cands) for (const x of c) x.id = k++;
  // The same number in the same place on page after page is a year or a part of the form.
  const stays = (c, i) => { let m = 0, all = 0; for (let j = Math.max(0, i - 4); j < Math.min(n, i + 5); j++) if (j !== i) { all++; if (cands[j].some((d) => d.v === c.v && d.pre === c.pre && Math.abs(d.cx - c.cx) < 0.02 && Math.abs(d.cy - c.cy) < 0.012)) m++; } return m >= Math.min(3, Math.max(2, all)); };
  cands = cands.map((l, i) => l.filter((c) => c.T || !stays(c, i)));
  for (let round = 0; round < 8 && free.size > 1; round++) {
    const cell = new Map(), key = (x, y, r) => `${x},${y},${r}`; for (const i of free) for (const c of cands[i]) { c.qx = Math.round(Math.min(c.cx, 1 - c.cx) / 0.06); c.qy = Math.round(c.cy / 0.025); const q = key(c.qx, c.qy, c.r); cell.get(q)?.push([i, c]) || cell.set(q, [[i, c]]); }
    let best = null;
    for (const q of cell.keys()) {
      const [x, y, r] = q.split(","), on = new Map(); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (const [i, c] of cell.get(key(+x + a, +y + b, r)) || []) on.get(i)?.push(c) || on.set(i, [c]);
      if (on.size < 2) continue;
      for (const s of STEPS) {
        const pick = new Map(); let sup = 0, sum = 0, said = 0;
        for (const [i, l] of on) { let top = null; for (const c of l) { let v = 0; for (let j = i - 3; j < i + 4; j++) if (j !== i && on.has(j) && (s !== 0.5 || (j - i) % 2 === 0) && on.get(j).some((d) => d.pre === c.pre && d.v - c.v === s * (j - i))) v++; if (!top || v > top.v || (v === top.v && c.said > top.c.said)) top = { v, c }; } pick.set(i, top); if (top.v) { sup++; sum += Math.min(3, top.v); said += top.c.said; } }
        // Where two numbers fit as well, as years that count up do, the one that fits the whole file is taken.
        const lead = new Map(); for (const [i, p] of pick) if (p.v) lead.set(p.c.v - s * i, (lead.get(p.c.v - s * i) || 0) + 1);
        for (const [i, p] of pick) if (p.v) for (const c of on.get(i)) if (c !== p.c && c.pre === p.c.pre && (lead.get(c.v - s * i) || 0) > 3 * (lead.get(p.c.v - s * i) || 0)) p.c = c;
        const sure = said / (sup || 1), enough = (sup > 2 && sup >= on.size * 0.5) || (sup > 1 && sure >= 1 && sup >= on.size * 0.6); if (!enough || (on.size > 6 && sum < sup * (sure >= 1 ? 1.3 : 2))) continue; if (sup < 3 && round && sure < 2) continue;
        const score = (sup * 0.7 + sum * 0.15) * (1 + sure * 0.1) * (s === 1 ? 1.04 : s === 0.5 ? 0.8 : 1) * (median([...pick.values()].map((p) => p.c.v)) > 9999 ? 0.9 : 1); if (!best || score > best.score) best = { score, pick, on, s, sup };
      }
      // "Page 1 of 1" on every page: said so plainly that no other sign is needed.
      const told = new Map(); for (const [i, l] of on) { const c = l.find((x) => x.T && x.said > 1 && x.v > 0); if (c) told.set(i, { v: 1, c }); } if (told.size > 1 && told.size >= on.size * 0.6 && (!best || told.size > best.score)) best = { score: told.size, pick: told, on, s: 0, sup: told.size };
      // Pages thrown together without any order: the numbers still fill a range.
      const pick = new Map(); for (const [i, l] of on) pick.set(i, { v: 0, c: l.reduce((a, b) => (b.said > a.said ? b : a)) }); const vs = [...pick.values()].map((p) => p.c.v), set = new Set(vs), lo = Math.min(...vs), hi = Math.max(...vs);
      if (set.size > 3 && set.size >= on.size * 0.8 && set.size >= (hi - lo + 1) * 0.75 && [...pick.values()].every((p) => p.c.said)) { const score = set.size * 0.8; if (!best || score > best.score) best = { score, pick, on, s: 0, sup: set.size }; }
    }
    if (!best) break;
    // Pages in the same place whose number does not fit count too, if the line looks like the others: they may be missing, twice or changed.
    const looks = new Set([...best.pick.values()].filter((p) => p.v || !best.s).map((p) => p.c.bare)), clear = [...best.pick.values()].filter((p) => p.v && p.c.said).length >= best.sup * 0.5; let put = 0;
    const cx = median([...best.pick.values()].filter((p) => p.v || !best.s).map((p) => Math.min(p.c.cx, 1 - p.c.cx))), cy = median([...best.pick.values()].filter((p) => p.v || !best.s).map((p) => p.c.cy));
    for (const [i, p] of best.pick) {
      let c = p.c; if (!p.v && best.s) { const l = best.on.get(i).filter((d) => (looks.has(d.bare) || (clear && d.said)) && (d.conf == null || d.conf > 55)); if (!l.length) continue; c = l.sort((a, b) => b.said - a.said || Math.abs(a.cy - cy) + Math.abs(Math.min(a.cx, 1 - a.cx) - cx) - Math.abs(b.cy - cy) - Math.abs(Math.min(b.cx, 1 - b.cx) - cx))[0]; }
      got[i] = { ...c, ok: p.v > 0 || !best.s, round, s: best.s }; free.delete(i); put++;
    }
    // Two pages on one sheet: the other number stands on it as well.
    if (Math.abs(best.s) === 2) { const mate = (i, d) => cands[i].find((c) => c.id !== got[i].id && c.said && c.pre === got[i].pre && c.r === got[i].r && c.v === got[i].v + d), on = [...best.pick.keys()].filter((i) => got[i]?.ok), a = on.filter((i) => mate(i, 1)).length, b = on.filter((i) => mate(i, -1)).length; if (a + b >= on.length * 0.7) for (const i of best.pick.keys()) if (got[i]) { const p = mate(i, 1), q = !p && mate(i, -1); if (p) got[i].v2 = p.v; else if (q) { got[i].v2 = got[i].v; got[i].v = q.v; } } }
    if (!put) break;
  }
  // A page whose number stands elsewhere, such as the first of a chapter: taken when it is just the one that is expected.
  for (const i of free) { const a = near(got, i, -1), b = near(got, i, 1); if (!a || !b) continue; const [p, q] = [got[a.i], got[b.i]]; if (p.pre !== q.pre || p.r !== q.r || q.v - p.v !== b.i - a.i) continue; const c = cands[i].find((c) => c.v === p.v + i - a.i && c.r === p.r && c.pre === p.pre && c.said); if (c) got[i] = { ...c, ok: true }; }
  // "of 84" only counts when the pages agree on it.
  return got;
}
const near = (l, i, d) => { for (let j = i + d; j >= 0 && j < l.length; j += d) if (l[j]) return { i: j }; return null; };
/** Numbers read from a scan that cannot be right by the pages around them: [[place, what was expected]] */
export function doubts(reads) {
  const at = reads.map((r, i) => (r ? i : -1)).filter((i) => i >= 0), res = [];
  for (let a = 0; a < at.length - 2; a++) for (let b = a + 2; b < Math.min(a + 5, at.length); b++) {
    const p = reads[at[a]], q = reads[at[b]]; if (p.v2 || p.pre !== q.pre || p.r !== q.r || q.v - p.v !== at[b] - at[a]) continue; const mid = at.slice(a + 1, b); const set = new Set(mid.map((i) => p.v + i - at[a])); if (!mid.every((i) => reads[i].v !== p.v + i - at[a]) || (mid.length > 1 && mid.every((i) => set.has(reads[i].v)))) continue; // changed places is no doubt
    const on = (i) => i != null && reads[i].v - i === p.v - at[a] && reads[i].r === p.r; if (!on(at[a - 1]) && !on(at[b + 1])) continue; // two pages alone can fit by chance
    for (const i of mid) if (reads[i].scan && !reads[i].typed && !res.some((r) => r[0] === i)) res.push([i, p.v + i - at[a]]); break;
  }
  return res;
}

/* ---------- What is wrong with the order ---------- */
/** The longest run of places whose numbers rise. */
function rising(v) { const end = [], prev = []; v.forEach((x, i) => { let a = 0, b = end.length; while (a < b) { const m = (a + b) >> 1; if (v[end[m]] < x) a = m + 1; else b = m; } prev[i] = a ? end[a - 1] : -1; end[a] = i; }); const r = []; for (let i = end.at(-1) ?? -1; i >= 0; i = prev[i]) r.unshift(i); return r; }
/**
 * reads: for each page in its order the number or null. same(i, j): do these pages have the same words? null when not known.
 * -> {parts: [{a, b: places in the file, lo, hi, r, pre, T}], finds: [{kind, ...}], unread}
 * kinds: missing {after: place, from, to, n: how many, sure}, end, start, twice {at}, swap {at: [a, b]}, moved {at: [], after}, mixed, turned, halves, odd, new {at}, jump {at}
 */
export function judge(reads, same = () => null) {
  const n = reads.length, at = []; reads.forEach((r, i) => r && at.push(i)); const finds = [], parts = [], V = (i) => reads[i].v, end = (i) => reads[i].v2 ?? reads[i].v;
  if (at.length < 2) return { parts, finds, unread: n - at.length, none: true };
  // Pieces that are counted on their own
  let part = [at[0]]; const all = [part], how = [null];
  for (let k = 1; k < at.length; k++) {
    const i = at[k - 1], j = at[k], a = reads[i], b = reads[j], u = j - i - 1; let cut = null;
    if (a.r !== b.r || a.pre !== b.pre) cut = "new"; else {
      let e = k; while (e + 1 < at.length && reads[at[e + 1]].r === b.r && reads[at[e + 1]].pre === b.pre && V(at[e + 1]) > V(at[e]) && V(at[e + 1]) - V(at[e]) <= Math.max(1, at[e + 1] - at[e]) * (b.v2 ? 2 : 1) + 1 && V(at[e + 1]) - V(at[e]) >= (at[e + 1] - at[e] > 1 ? 1 : b.v2 ? 2 : 1) && !(V(at[e + 1]) - V(at[e]) === 2 && at[e + 1] - at[e] === 1 && V(at[e + 2] ?? at[e]) - V(at[e + 1]) !== 1)) e++;
      const run = at.slice(k, e + 1), seen = new Set(part.map(V)), first = b.v - u * (b.v2 ? 2 : 1) <= 1, next = reads[at[k + 1]];
      if (b.v <= a.v) {
        if (first) {
          const lo = Math.min(...seen), whole = !run.some((x) => seen.has(V(x))) && lo - end(run.at(-1)) >= 1 && lo - end(run.at(-1)) < 3 && lo > 1, lone = run.length === 1 && next && next.r === b.r && next.pre === b.pre && next.v > a.v && !seen.has(b.v);
          const fills = run.slice(1).some((x, q) => { for (let v = end(run[q]) + 1; v < V(x); v++) if (seen.has(v)) return true; return false; }) && !run.some((x) => seen.has(V(x)));
          if (fills || (b.v === a.v && !u && a.T !== 1 && same(i, j))) cut = null; else if (!whole && !lone && !(run.length === 1 && next && V(at[k + 1]) - b.v === 2 && part.length > 1 && !seen.has(b.v))) cut = "new";
        } else if (run.length > 2 && run.filter((x) => seen.has(V(x))).length >= Math.max(3, run.length * 0.6)) cut = "new";
      } else {
        const miss = b.v - end(i) - 1 - u, far = !(a.T && a.T === b.T && b.v <= a.T) && miss > Math.max(12, (V(part.at(-1)) - V(part[0]) + 1) * 0.6) && run.length > 1;
        if (first && a.T && b.T && a.T !== b.T) cut = "new"; else if (far && !seen.has(b.v) && !at.slice(k).some((x) => V(x) > a.v && V(x) < b.v && reads[x].pre === b.pre && reads[x].r === b.r)) cut = "jump";
      }
    }
    if (cut) { all.push((part = [])); how.push(cut); } part.push(j);
  }
  // One page alone with a number far from all others: a wrong reading, or a sheet of another paper. It is named and not counted.
  for (const l of all) if (l.length > 3) { const up = new Set(rising(l.map(V)).map((k) => l[k])), top = l.filter((i) => i !== l.at(-1)).map(V), i = l.find((x, k) => { const far = Math.min(...l.filter((y) => y !== x).map((y) => Math.abs(V(y) - V(x)))); return up.has(x) ? (k === l.length - 1 || k === 0) && far > Math.max(12, l.length * 0.6) && !(reads[x].T && V(x) <= reads[x].T) : far > 3 + l.length * 0.05 && far > 3; }); if (i != null && top.length) { const r = judge(reads.map((x, k) => (k === i ? null : x)), same); r.finds.push({ kind: "stray", at: [i], part: r.parts.find((q) => i >= q.a && i <= q.b) || r.parts[0] }); r.unread--; return r; } }
  all.forEach((l, p) => {
    const a = p ? l[0] : 0, b = p + 1 < all.length ? all[p + 1][0] - 1 : n - 1, vs = l.map(V), r = reads[l[0]], two = l.filter((i) => reads[i].v2).length > l.length / 2, w = two ? 2 : 1, Ts = l.map((i) => reads[i].T).filter(Boolean), T0 = Ts.length ? [...new Set(Ts)].sort((x, y) => Ts.filter((q) => q === y).length - Ts.filter((q) => q === x).length)[0] : 0, T = Ts.length >= l.length * 0.5 && Ts.length > 1 && Ts.filter((x) => x === T0).length >= Ts.length * (Ts.length > 7 ? 0.88 : 1) && T0 >= Math.max(...l.map(end)) ? T0 : null;
    const me = { a, b, r: r.r, pre: r.pre, T, two, lo: Math.min(...vs), hi: Math.max(...l.map(end)), at: l, how: how[p] }; parts.push(me);
    const add = (kind, o) => finds.push({ kind, part: me, ...o });
    if (how[p]) add(how[p], { at: [l[0]], v: r.v, was: V(all[p - 1].at(-1)) });
    const step = l.slice(1).map((i, k) => (V(i) - V(l[k])) / (i - l[k])), down = step.filter((s) => s < 0).length;
    // Counted on every second page only
    const gaps = l.slice(1).map((i, k) => [i - l[k], V(i) - V(l[k])]), leaf = l.length > 2 && gaps.filter(([d, v]) => d === 2 && v === 1).length > gaps.length * 0.5; me.leaf = leaf;
    let seq = l, turned = false, halves = null;
    if (l.length > 2 && down >= step.length * 0.8) { turned = true; seq = [...l].reverse(); add("turned", { at: l }); }
    else if (l.length > 3 && !two) { // first 1, 3, 5, then 2, 4, 6 or 6, 4, 2
      for (let c = 2; c < l.length - 1 && !halves; c++) { const s1 = step.slice(0, c - 1), s2 = step.slice(c), by = (s, x) => s.length > 0 && s.filter((y) => y === x).length >= s.length * 0.5 && s.filter((y) => y % 2 === 0 && y * x > 0).length >= s.length * 0.75, d1 = by(s1, 2) ? 1 : by(s1, -2) ? -1 : 0, d2 = by(s2, 2) ? 1 : by(s2, -2) ? -1 : 0; if (!d1 || !d2 || Math.abs(c - (l.length - c)) > 1 + l.length * 0.1 || Math.abs(vs[0] % 2) === Math.abs(vs[c] % 2) || (l.length === 4 && d1 === d2)) continue; const A = vs.slice(0, c), B = vs.slice(c); if (Math.min(Math.max(...A), Math.max(...B)) <= Math.max(Math.min(...A), Math.min(...B))) continue; halves = { c, d1, d2 }; }
      if (halves) { add("halves", { at: l, ...halves }); seq = [...l].sort((x, y) => V(x) - V(y)); }
    }
    // Twice
    const by = new Map(); for (const i of seq) by.get(V(i))?.push(i) || by.set(V(i), [i]); const once = seq.filter((i) => by.get(V(i))[0] === i || by.get(V(i))[0] === undefined); for (const [v, x] of by) if (x.length > 1) add("twice", { at: x, v, same: x.slice(1).map((y) => same(x[0], y)) });
    // Places
    if (!turned && !halves) {
      const v = once.map(V), sorted = [...v].sort((x, y) => x - y), off = v.map((x, i) => (x === sorted[i] ? -1 : i)).filter((i) => i >= 0), pairs = [], done = new Set();
      for (const i of off) if (!done.has(i)) { const j = v.indexOf(sorted[i]); if (j > i && v[i] === sorted[j]) { done.add(i).add(j); pairs.push([i, j]); } }
      if (off.length && done.size === off.length && pairs.length < 4 && pairs.every(([i, j], k) => !k || i !== pairs[k - 1][0] + 1 || j !== pairs[k - 1][1] + 1)) for (const x of pairs) add("swap", { at: x.map((i) => once[i]) });
      else if (off.length) {
        const up = new Set(rising(v)), rows = []; v.forEach((x, i) => { if (up.has(i)) return; const q = rows.at(-1); if (q && q.at(-1) === i - 1 && v[i - 1] < x) q.push(i); else rows.push([i]); });
        if (rows.length < 4 && rows.flat().length <= v.length / 2) for (const q of rows) { const bef = once.filter((_, i) => up.has(i) && v[i] < v[q[0]]).sort((x, y) => V(y) - V(x))[0]; add("moved", { at: q.map((i) => once[i]), after: bef ?? null }); } else add("mixed", { at: off.map((i) => once[i]), n: off.length });
      }
      seq = [...once].sort((x, y) => V(x) - V(y));
    } else seq = seq.filter((i) => once.includes(i));
    // Holes: pages without a number that stand in between fill them up.
    const pos = [...l].sort((x, y) => x - y), after = (i) => { const k = pos.indexOf(i), z = turned ? pos[k - 1] ?? a - 1 : pos[k + 1] ?? b + 1; return Math.max(0, Math.abs(z - i) - 1); }, odd = l.length > 3 && !two && !halves && seq.every((i, k) => !k || (V(i) - V(seq[k - 1])) % 2 === 0) && step.filter((s) => Math.abs(s) === 2).length > step.length * 0.7; me.odd = odd; if (odd) add("odd", { at: l.slice(0, 3), v: V(seq[0]) });
    const need = (x, y, u) => (leaf ? y - x - 1 - Math.max(0, Math.round((u - 1) / 2)) : (y - x - 1) / w - u);
    if (!halves) seq.forEach((i, k) => { if (!k || odd) return; const h = seq[k - 1], u = (by.get(V(h)) || [h]).reduce((s, q) => s + after(q), 0), m = Math.ceil(need(end(h), V(i), u) - 0.01) * w; if (m > 0 && V(i) > end(h) + 1) add("missing", { after: turned ? i : h, before: turned ? h : i, from: end(h) + 1, to: V(i) - 1, n: m, sure: !u || leaf }); });
    else seq.forEach((i, k) => { if (k && V(i) - V(seq[k - 1]) > 1) add("missing", { after: null, from: V(seq[k - 1]) + 1, to: V(i) - 1, n: V(i) - V(seq[k - 1]) - 1, sure: true }); });
    const u0 = halves || turned ? 0 : pos[0] - a, front = me.lo - 1 - u0 * w; me.front = front;
    if (front > 0 && how[p] !== "jump" && !odd && (T || !p)) add(T || (front === 1 && !two) ? "start" : "from", { to: front, before: turned ? pos.at(-1) : pos[0], turned, T, n: front });
    const u9 = halves || turned ? 0 : b - pos.at(-1), left = T ? T - me.hi - u9 * w : 0; if (left > 0) add("end", { after: turned ? pos[0] : pos.at(-1), turned, from: T - left + 1, to: T, n: left, T });
  });
  return { parts, finds, unread: n - at.length };
}

/* ---------- Reading the pages ---------- */
/** Pieces of ink that stand together as a word or a short line: [{x, y, X, Y, l: the pieces}] */
function groups(list) {
  const up = list.map((_, i) => i), root = (i) => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, by = list.map((_, i) => i).sort((a, b) => list[a][0] - list[b][0]);
  by.forEach((i, k) => { const p = list[i]; for (let q = k + 1; q < by.length; q++) { const o = list[by[q]], h = Math.max(p[3], o[3], 10); if (o[0] > p[0] + p[2] + h * 1.6) break; const v = Math.min(p[1] + p[3], o[1] + o[3]) - Math.max(p[1], o[1]); if (v > Math.min(p[3], o[3]) * 0.4) up[root(by[q])] = root(i); } });
  const m = new Map(); list.forEach((p, i) => { const r = root(i), g = m.get(r) || m.set(r, { x: 1e9, y: 1e9, X: 0, Y: 0, l: [], h: 0 }).get(r); g.x = Math.min(g.x, p[0]); g.y = Math.min(g.y, p[1]); g.X = Math.max(g.X, p[0] + p[2]); g.Y = Math.max(g.Y, p[1] + p[3]); g.h = Math.max(g.h, p[3]); g.l.push(p); }); return [...m.values()];
}
/** Reads the strips at the top and foot of a scan, not the whole page: only what stands alone there, cleaned of specks. know: {cx, cy, r, v: [what is expected now]} from the pages before. */
async function readScan(pg, worker, know, set, tight) {
  const c = await render(pg, { scale: 200 / 72, max: 5e6 }), W = c.width, H = c.height, all = []; const cut = (x, y, w, h) => { const d = document.createElement("canvas"); d.width = Math.round(w); d.height = Math.round(h); d.getContext("2d", { willReadFrequently: true }).drawImage(c, -Math.round(x), -Math.round(y)); return d; };
  const look = (x, y, w, h) => { const d = cut(x, y, w, h), P = pieces(shade(d), 0.45); for (const g of groups(P.list)) if (g.h >= H * 0.0045 && g.h < H * 0.03) all.push({ ...g, d, ox: Math.round(x), oy: Math.round(y) }); return d; }, bin = [];
  const place = (g) => [(g.ox + (g.x + g.X) / 2) / W, (g.oy + (g.y + g.Y) / 2) / H], done = new Map();
  /** One group as words. Everything around its letters is made white. */
  const read = async (g, ht, only, mode = "7") => {
    const z = ht / g.h, p = 16, d = document.createElement("canvas"), w = g.X - g.x, h = g.Y - g.y; d.width = Math.ceil(w * z) + 2 * p; d.height = Math.ceil(h * z) + 2 * p; const q = d.getContext("2d", { willReadFrequently: true }); q.fillStyle = "#fff"; q.fillRect(0, 0, d.width, d.height); q.imageSmoothingQuality = "high"; q.save(); q.beginPath(); for (const [x, y, a, b] of g.l) q.rect(p + (x - g.x - 2) * z, p + (y - g.y - 2 - (g.l.length > 2 ? g.h * 0.3 : 0)) * z, (a + 4) * z, (b + 4 + (g.l.length > 2 ? g.h * 0.3 : 0)) * z); q.clip(); q.drawImage(g.d, p - g.x * z, p - g.y * z, g.d.width * z, g.d.height * z); q.restore();
    const im = q.getImageData(0, 0, d.width, d.height), v = im.data; let lo = 255; for (let k = 0; k < v.length; k += 4) lo = Math.min(lo, v[k]); for (let k = 0; k < v.length; k += 4) v[k] = v[k + 1] = v[k + 2] = Math.min(255, Math.max(0, ((v[k] - lo) * 255) / Math.max(20, 215 - lo))); q.putImageData(im, 0, 0);
    await set(mode, only); const { data } = await worker.recognize(d, {}, { blocks: true }); d.width = d.height = 0; const ws = ocrWords(data), s = ws.map((x) => x.s).join(" ").trim(); if (!s) return []; if (/(?![0-9])\p{Nd}/u.test(s)) set.other = (set.other || 0) + 1;
    // Small Roman numbers come out as il, iti or 11.
    const as = s.replace(/[\s.\-–—]/g, ""), ro = /^[ivxlt1|!jy]{1,8}$/i.test(as) ? as.toLowerCase().replace(/[lt1|!j]/g, "i").replace(/y/g, "v") : "", of = s.match(/^(\d{1,3}?)1?\s?[1lI|/]\s?(\d{2,3})$/), x = (t) => nearEdge([{ s: t, x: g.ox + g.x, y: g.oy + g.Y, w, size: g.Y - g.y, ang: 0, conf: Math.min(...ws.map((x) => x.conf)) }], W, H, true); return ro && ro !== s && ROMAN.test(ro) ? x(s).concat(x(ro)) : of && +of[1] <= +of[2] && !numbersIn(s).some((c) => c.T) ? x(s).concat(x(`${of[1]} / ${of[2]}`)) : x(s); // the stroke of 24 / 28 is read as a 1
  };
  const ask = async (g) => { if (!done.has(g)) done.set(g, await read(g, 34, "")); return done.get(g); };
  try {
    bin.push(look(0, H * 0.86, W, H * 0.14), look(0, 0, W, H * 0.14)); if (tight) bin.push(look(0, H * 0.14, W * 0.1, H * 0.72), look(W * 0.9, H * 0.14, W * 0.1, H * 0.72));
    const by = (g) => { const [x, y] = place(g); return Math.abs(y - know.cy) < 0.035 && Math.min(Math.abs(x - know.cx), Math.abs(1 - x - know.cx)) < 0.08; }, short = all.filter((g) => g.X - g.x < W * 0.45 && g.l.length < 40), here = know ? short.filter(by) : [];
    for (const g of here) { const hit = (await ask(g)).find((x) => know.v.includes(x.v) && x.r === know.r); if (hit) return [hit]; }
    // Not what was expected: once more as digits only, larger. Only a second look, it counts where it fits.
    const l = []; for (const g of here) for (const x of [...(await read(g, 46, "0123456789")), ...(g.l.length < 3 ? await read(g, 60, "0123456789", "10") : [])]) { if (know.v.includes(x.v) && !know.r) return [{ ...x, second: true }]; l.push({ ...x, second: true }); }
    const twice = l.length; const edge = (g) => { const y = place(g)[1]; return Math.min(y, 1 - y); }; for (const g of short.sort((a, b) => edge(a) - edge(b)).slice(0, 14)) l.push(...(await ask(g)));
    if (!l.length) for (const top of [true, false]) { const g = all.filter((q) => q.X - q.x >= W * 0.45 && place(q)[1] < 0.5 === top).sort((a, b) => edge(a) - edge(b))[0]; if (g) l.push(...(await ask(g))); }
    if (l.length === twice) for (const x of l) if (x.conf > 70) x.second = false; // the first look saw nothing at all
    return l.filter((x) => !x.second || !l.some((y) => !y.second && y.v === x.v));
  } finally { c.width = c.height = 0; for (const d of bin) d.width = d.height = 0; }
}
/** Reads all pages of src (papers()). -> {reads, info: [{w, h, words}], scans} */
export async function readAll(src, { say = () => {}, langs = "eng", only } = {}) {
  let other = false; // digits of another script in a scan: the reader often takes them wrong
  await src.ready; const n = src.n, cands = [], info = []; let rtl = 0;
  if (only) { cands.push(...only.cands); info.push(...only.info); } else for (let i = 0; i < n; i++) {
    say((i / n) * 0.3, `Looking at page ${i + 1} of ${n}`); const pg = await src.page(i); let l = [], words = "", w = 595, h = 842;
    try { const t = await items(pg); w = t.w; h = t.h; words = t.items.map((x) => x.s).join(" ").replace(/\s+/g, " ").trim(); if (isRtl(words)) rtl++; l = nearEdge(t.items, w, h); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); } cands.push(l); info.push({ w, h, words, scan: words.length < 4 }); pg.cleanup(); if (i % 8 === 7) await tick();
  }
  let reads = assign(cands); const todo = [];
  for (let i = 0; i < n; i++) if (!reads[i] || (only && info[i].scan)) { const o = info[i]; if (!o.scan && o.words.length > 0 && !only) try { const pg = await src.page(i), d = await drawn(pg); pg.cleanup(); if (d.pics.some((p) => (p.x2 - p.x) * (p.y2 - p.y) > o.w * o.h * 0.55)) o.scan = true; } catch { /* left as it is */ } if (o.scan) todo.push(i); }
  if (todo.length) {
    say(0.3, "Loading the text reader"); const worker = await ocr(langs); let mode = ""; const set = async (m, w) => { if (mode !== m + w) await worker.setParameters({ tessedit_pageseg_mode: m, tessedit_char_whitelist: w, user_defined_dpi: "200" }); mode = m + w; };
    try {
      let k = 0, sides = false; const line = [...todo]; for (const i of line) {
        if (!sides && k === Math.min(8, todo.length) - 1 && !line.slice(0, k).some((j) => reads[j])) { sides = true; line.push(...line.slice(0, k)); } // nothing at the top or foot: the outside edges are looked at too
        say(0.32 + (0.66 * k++) / line.length, `Reading the page numbers, ${Math.min(k, todo.length)} of ${todo.length}`);
        // Where the last pages had their number, and what comes next
        const last = todo.filter((j) => j < i && j > i - 9 && reads[j]?.ok), know = last.length > 2 && (() => { const r = reads[last.at(-1)], p = reads[last.at(-2)], s = (r.v - p.v) / (last.at(-1) - last.at(-2)), v = r.v + s * (i - last.at(-1)); return !r.v2 && Number.isInteger(v) && { cx: r.cx, cy: r.cy, r: r.r, v: [v] }; })();
        const pg = await src.page(i); cands[i] = (cands[i] || []).filter((c) => !c.scan).concat(await readScan(pg, worker, know || null, set, sides)); pg.cleanup();
        if (know && cands[i].length === 1 && know.v.includes(cands[i][0].v)) reads[i] = { ...cands[i][0], ok: true }; else { const a = Math.max(0, i - 24), part = assign(cands.slice(a, i + 1)); part.forEach((r, j) => { if (r) reads[a + j] = r; }); }
        await tick();
      }
    } finally { worker.terminate(); other = set.other > todo.length * 0.15; }
    // The stroke of 3/5 is often read as a 1 or a 7. Where other pages say "of 5" clearly, 375 is 3 of 5.
    const Ts = new Set(cands.flat().filter((c) => c.scan && c.T && c.conf > 75).map((c) => c.T)); if (Ts.size < 6) for (const i of todo) if (!cands[i].some((c) => c.T)) for (const c of [...cands[i]]) for (const T of Ts) { const m = c.raw && c.raw.match(new RegExp(`^(\\d{1,3})\\s?[17lI|]\\s?${T}$`)); if (m && +m[1] <= T) { cands[i].push({ ...c, v: +m[1], T, said: 2 }); break; } }
    // What was read a second time only counts where it fits.
    reads = assign(cands); for (const [i, e] of doubts(reads)) { const c = cands[i].find((x) => x.v === e && x.said); if (c) reads[i] = { ...c, ok: true }; } reads.forEach((r, i) => { if (r?.second && !r.ok) reads[i] = null; });
  }
  return { reads, info, cands, other, scans: info.filter((o) => o.scan).length, rtl: rtl > n / 2 };
}

/* ---------- The page ---------- */
const ord = (n) => n + (n % 100 > 10 && n % 100 < 14 ? "th" : { 1: "st", 2: "nd", 3: "rd" }[n % 10] || "th"), and = (l) => (l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " and " + l.at(-1));
function mount(root, tool) {
  let f = null, src = null, info = [], list = [], was = "", rtl = false, back = [], done = [], quiet = 0, full = false, some = false, bands = [], fresh = null, extra = [], left = [], langs = "", all = null, stopAt = 0;
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), box = el("div"), sayBox = el("div", { role: "status" }), finds = el("div"), calm = el("div"), whole = el("div"), tools = el("div.acts"), readBox = el("div"), head = el("h2", { hidden: true }, "What was found");
  const saveB = el("button.btn", { type: "button", onclick: save }, "Save the file"), run = el("section.step.run", { hidden: true }, el("p.acts", {}, saveB)), step = el("section.step.gap-res", { hidden: true }, head, sayBox, finds, calm, tools, whole, readBox);
  const dz = dropzone({ label: "Choose a PDF", onfiles: ([x]) => open(x) }), m2 = meter({ stop: true }), pickIn = el("input.vh", { type: "file", accept: ".pdf,image/*", tabIndex: -1, "aria-label": "The missing page" });
  run.append(m2.box); root.append(el("div.plate.work.gap", {}, el("section.step", {}, el("h2", {}, "Your file"), dz.box, m.box), step, pickIn, run), res);

  /* ---------- State ---------- */
  const key = () => list.map((x) => x.key).join(), changed = () => key() !== was, reads = () => list.map((x) => (x.ask ? null : x.read)), label = (r, v = r?.v) => (r ? r.pre + (r.r ? toRoman(v) : v) : ""), both = (r) => (r ? label(r) + (r.v2 ? "–" + label(r, r.v2) : "") : "");
  const words = (x) => (x.s === src && info[x.i]?.words) || "", bare = (t, r) => { const l = ascii(t).split(" "); return l.filter((w) => !r || !w.includes(String(r.v))).join(" "); }, same = (i, j) => { const a = words(list[i]), b = words(list[j]); return a.length < 20 || b.length < 20 ? null : bare(a, list[i].read) === bare(b, list[j].read); };
  const wipe = () => { for (const b of bands) b.stop(); bands = []; }, close = () => { wipe(); src?.close(); for (const x of extra) x.close(); src = null; extra = []; };
  async function open(x) {
    close(); f = x; list = []; back = []; done = []; left = []; full = some = false; draw.shut = false; res.hidden = true; step.hidden = run.hidden = true; m2.done(); src = papers(new Blob([x.bytes], { type: "application/pdf" })); await go();
  }
  async function go(again) {
    const me = src; langs ||= startLangs().join("+"); try {
      m.set(0.01, "Opening the file"); const r = await readAll(me, { say: (p, t) => m.set(p, t), langs, only: again && all }); if (me !== src) return; all = r; info = r.info; rtl = r.rtl;
      m.done(); const odd = new Map(doubts(r.reads)); list = r.reads.map((read, i) => ({ s: me, i, key: "p" + i, read, ask: odd.get(i) ?? null })); was = key(); back = []; done = []; left = []; draw(); head.tabIndex = -1; head.focus({ preventScroll: true }); step.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
    } catch (e) { if (me !== src) return; await m.fail(e, undefined, { say: "Stopped. The pages were not all read, so there is no answer yet.", acts: [el("button.btn", { type: "button", onclick: () => go() }, "Read the pages again")] }); }
  }
  /** One change of the order. What stood here says what was done, so a second tap finds no new question in its place. */
  function change(id, text, fn) {
    if (performance.now() < quiet) return; quiet = performance.now() + 700; back.push({ list: list.map((x) => ({ ...x })), left: [...left], done: [...done] }); fn(); done.push({ id, text }); res.hidden = true; draw(id);
  }
  function undo() { if (performance.now() < quiet) return; quiet = performance.now() + 700; const b = back.pop(); if (!b) return; ({ list, left, done } = b); res.hidden = true; draw(); head.focus({ preventScroll: true }); }
  const act = (t, fn, ghost) => el("button.btn" + (ghost ? ".ghost" : ""), { type: "button", onclick: () => { if (performance.now() >= quiet) fn(); } }, t);

  /* ---------- What is shown ---------- */
  const cell = (k, mark, tone) => { const x = list[k], r = x.read, n = x.ask != null ? both(r) + "?" : both(r) || "none", place = `${ord(k + 1)} page`; return { src: x.s, i: x.i, key: x.key, k, x, num: n, sub: place, mark: mark || (x.added ? "added" : ""), tone, say: `${place} of the file, ${r ? "number " + both(r) : "no number read"}${mark ? ", " + mark : ""}. See it large` }; };
  const hole = (g) => { const p = g.part, w = (v) => (p.pre || "") + (p.r ? toRoman(v) : v); return g.n > 3 || !g.sure ? [{ gap: g.from === g.to ? w(g.from) + "?" : `${w(g.from)} to ${w(g.to)}?`, say: `${plural(g.n, "page")} missing here` }] : Array.from({ length: g.n }, (_, i) => ({ gap: w(g.from + i) + "?", say: `Page ${w(g.from + i)} seems to be missing here` })); };
  const band = (cells, o = {}) => { const b = strip(cells, { open: look, rtl, label: "Pages of the file", ...o }); bands.push(b); return b; };
  function look(c, b) {
    if (performance.now() < quiet) return; // the second half of a double tap
    const l = full && b.closest(".gap-all") ? list.map((_, k) => cell(k)) : [...b.closest("ol").querySelectorAll(".stp-pic")].map((p) => p.cell); let L;
    L = large(l, l.findIndex((x) => x.key === c.key), { back: b, head: (x) => `${ord(x.k + 1)} page of the file`, frame: (x) => x.x.read?.box, more: (x) => typed(x, () => L.shut()) });
  }
  function typed(c, shut) {
    const x = c.x, i = el("input", { type: "text", autocomplete: "off", maxlength: "9", value: both(x.read).replace(/–.*/, ""), dir: "auto" }), bad = el("p.bad", { role: "alert", hidden: true }), set = (r) => { shut(); quiet = 0; change("t" + x.key, r ? `The ${ord(c.k + 1)} page has number ${both(r)} now.` : `The ${ord(c.k + 1)} page has no number now.`, () => { const y = list.find((q) => q.key === x.key); y.read = r; y.ask = null; }); };
    return el("form.gap-type", { onsubmit: (e) => { e.preventDefault(); const n = numbersIn(i.value.trim()).sort((a, b) => b.said - a.said)[0]; if (!n || !/[\p{N}ivxlcdm]/iu.test(i.value)) { bad.textContent = "Type the number that is printed on the page, such as 14 or xii."; bad.hidden = false; return i.focus(); } const p = x.read; set({ v: n.v, v2: p?.v2 ? n.v + 1 : undefined, r: n.r, pre: n.pre, T: p?.T || n.T || null, typed: true }); } }, el("p.small", {}, x.read ? "Is the number in the frame wrong? Type what is printed on the page." : "No number was read here. If there is one, type it."), el("div", {}, field("Number on this page", i), el("button.btn", { type: "submit" }, "Use this number"), x.read && el("button.btn.ghost", { type: "button", onclick: () => set(null) }, "It has no number")), bad);
  }
  const range = (g) => { const w = (v) => label({ ...g.part, v }), n = g.to - g.from + 1; return g.n < n ? `${plural(g.n, "page")} between ${w(g.from - 1)} and ${w(g.to + 1)} ${g.n === 1 ? "seems" : "seem"}` : n === 1 ? `Page ${w(g.from)} seems` : n === 2 ? `Pages ${w(g.from)} and ${w(g.to)} seem` : `Pages ${w(g.from)} to ${w(g.to)} seem`; };
  const NM = (k) => both(list[k].read), order = (l) => { const x = l.map((k) => list[k]); return (keep) => { const set = new Set(x); list = keep(x, list.filter((y) => !set.has(y))); }; };
  /** Pages without a number elsewhere, when they are few: one of them may be the page that is looked for. */
  const loose = (g) => { if (g.part.leaf) return 0; const a = Math.min(g.after, g.before), b = Math.max(g.after, g.before), n = list.filter((x, k) => (k < a || k > b) && (!x.read || x.ask != null)).length; return n < 9 ? n : 0; };
  /** An unread page right beside the gap is said there too. */
  const beside = (l) => { const no = (k) => k >= 0 && k < list.length && (!list[k].read || list[k].ask != null), b = no(l[0] - 1), a = no(l[1] + 1); return l[1] - l[0] > 1 || (!a && !b) ? "" : a && b ? " Pages near it, before and after, have no number that could be read." : ` A page near it, the ${ord(b ? l[0] : l[1] + 2)}, has no number that could be read.`; };
  /** Sorts one part by its numbers. A page without a number stays behind the page before it. */
  function sortPart(p, turned) { const a = list.slice(p.a, p.b + 1); let l; if (turned) l = a.reverse(); else { let v = -1; const w = a.map((x, i) => { if (x.read && x.ask == null) v = x.read.v; return [v, i, x]; }); l = w.sort((x, y) => x[0] - y[0] || x[1] - y[1]).map((x) => x[2]); } list.splice(p.a, l.length, ...l); }
  /** For first 1, 3, 5, then 6, 4, 2: a page without a number takes the place its neighbours give it. */
  function joinHalves(p, g) { const a = list.slice(p.a, p.b + 1), at = g.at.map((k) => k - p.a), val = a.map((x, i) => { if (x.read && x.ask == null) return x.read.v; const h = at.slice(0, g.c).includes(i) || i < (at[g.c - 1] + at[g.c]) / 2, mine = h ? at.slice(0, g.c) : at.slice(g.c), d = 2 * (h ? g.d1 : g.d2), n = mine.reduce((q, y) => (Math.abs(y - i) < Math.abs(q - i) ? y : q)); return a[n].read.v + d * (i - n); }); list.splice(p.a, a.length, ...a.map((x, i) => [val[i], i, x]).sort((x, y) => x[0] - y[0] || x[1] - y[1]).map((x) => x[2])); }
  /** A finding -> {id, say, more, cells, acts, short: for the printed list, ask: only a question} */
  function tell(g) {
    const n = list.length, pad = (l) => { const s = new Set(); for (const k of l) for (const j of [k - 1, k, k + 1]) if (j >= 0 && j < n) s.add(j); return [...s].sort((a, b) => a - b); }, id = g.kind + (g.at || [g.from, g.to, g.after]).join(), cells = (l, mark, on = l) => pad(l).map((k) => (on.includes(k) ? cell(k, mark, "bad") : cell(k)));
    const w = (v) => label({ ...g.part, v }), add = () => act(g.n === 1 ? "Add the missing page" : "Add the missing pages", () => ask(g, id));
    if (g.kind === "missing") {
      const l = g.after == null ? [] : [g.after, g.before].sort((a, b) => a - b), c = []; if (l.length) for (let k = l[0]; k <= l[1]; k++) { if (l[1] - l[0] > 4 && k > l[0] + 1 && k < l[1] - 1) continue; c.push(cell(k)); if (k === l[1] - 1) c.push(...hole(g)); } else c.push(...hole(g));
      return { id, say: `${range(g)} to be missing.`, more: l.length ? (l[1] - l[0] === 1 ? `Between the ${ord(l[0] + 1)} and ${ord(l[1] + 1)} page of the file.` : `Between the ${ord(l[0] + 1)} and the ${ord(l[1] + 1)} page of the file${l[1] - l[0] < 6 ? `, where ${l[1] - l[0] === 2 ? "one page has" : `${l[1] - l[0] - 1} pages have`} no number` : ""}.${loose(g) ? ` It may also be ${loose(g) === 1 ? "the one page" : `among the ${loose(g)} pages`} whose number could not be read.` : ""}${beside(l)}`) : "", cells: c, acts: l.length ? [add()] : [], short: ["Missing", g.n < g.to - g.from + 1 ? `${g.n} of ${w(g.from)} to ${w(g.to)}` : g.from === g.to ? w(g.from) : `${w(g.from)} to ${w(g.to)}`] };
    }
    if (g.kind === "end") return { id, say: `It ends with ${w(g.part.hi)} of ${g.T}.`, more: g.n === 1 ? "The last page seems to be missing." : `The last ${g.n} pages seem to be missing.`, cells: [cell(g.after), ...hole({ ...g, sure: true })], acts: [add()], short: ["Missing at the end", g.from === g.to ? w(g.from) : `${w(g.from)} to ${w(g.to)}`] };
    if (g.kind === "start") return { id, ask: !g.T, say: g.T ? (g.n === 1 ? "The first page seems to be missing." : `The first ${g.n} pages seem to be missing.`) : `The numbers begin with ${w(g.to + 1)}.`, more: g.T ? `The file begins with ${w(g.to + 1)} of ${g.T}.` : g.n === 1 ? "Is there a page before it?" : `Are there ${g.n} pages before it?`, cells: [...hole({ ...g, from: 1, sure: true }), cell(g.before)], acts: [add()], short: [g.T ? "Missing at the start" : "Look for", g.n === 1 ? w(1) : `${w(1)} to ${w(g.n)}`] };
    if (g.kind === "twice") {
      const k = g.at.length, t = k > 2 ? `${k} times` : "twice", eq = g.same.every((x) => x === true), ne = g.same.some((x) => x === false);
      return { id, say: `Number ${w(g.v)} is there ${t}.`, more: `The ${and(g.at.map((i) => ord(i + 1)))} page of the file. ${eq ? "The words on them are the same." : ne ? "The words on them are not the same, so look at both before you leave one out." : "Look at both before you leave one out."}`, cells: g.at.map((i) => cell(i, t, "bad")), acts: g.at.map((i) => act(`Leave out the ${ord(i + 1)} page`, () => change(id, `Left out: the ${ord(i + 1)} page, number ${NM(i)}.`, () => { const [x] = list.splice(i, 1); left.push({ x, no: i + 1 }); }), true)), short: ["Twice", w(g.v)] };
    }
    if (g.kind === "swap") { const [a, b] = g.at, lo = [NM(a), NM(b)].reverse(); return { id, say: `Pages ${lo[0]} and ${lo[1]} have changed places.`, more: `The ${ord(a + 1)} and ${ord(b + 1)} page of the file.`, cells: cells([a, b], "swapped"), acts: [act("Put these in order", () => change(id, `Pages ${lo[0]} and ${lo[1]} are in order now.`, () => { [list[a], list[b]] = [list[b], list[a]]; }))], short: ["Changed places", `${lo[0]} and ${lo[1]}`] }; }
    if (g.kind === "moved") {
      const a = g.at[0], z = g.at.at(-1), one = a === z, name = one ? `Page ${NM(a)}` : `Pages ${NM(a)} to ${NM(z)}`, to = g.after; const show = pad(g.at).filter((k) => g.at.length < 4 || k < a + 2 || k > z - 1);
      return { id, say: `${name} ${one ? "stands" : "stand"} in the wrong place.`, more: `${to == null ? "They belong".replace("They belong", one ? "It belongs" : "They belong") + " at the start" : `${one ? "It belongs" : "They belong"} after page ${NM(to)}`}. Now it is the ${one ? ord(a + 1) + " page" : `${ord(a + 1)} to ${ord(z + 1)} page`} of the file.`.replace("Now it is", one ? "Now it is" : "Now they are"), cells: show.map((k) => (g.at.includes(k) ? cell(k, "wrong place", "bad") : cell(k))), acts: [act("Put it in order", () => change(id, `${name} ${one ? "is" : "are"} in order now.`, () => { const ref = to == null ? null : list[to]; let u = to; if (u != null) while (u + 1 < list.length && !list[u + 1].read && !g.at.includes(u + 1)) u++; const anchor = ref ? list[u] : null; order(Array.from({ length: z - a + 1 }, (_, i) => a + i))((x, rest) => { const q = anchor ? rest.indexOf(anchor) + 1 : g.part.a; return [...rest.slice(0, q), ...x, ...rest.slice(q)]; }); }))], short: ["Wrong place", one ? NM(a) : `${NM(a)} to ${NM(z)}`] };
    }
    if (g.kind === "mixed") return { id, say: `${plural(g.n, "page")} do not stand in the order of their numbers.`, more: "Look at the pages below before you change the order.", cells: g.at.slice(0, 8).map((k) => cell(k, "", "bad")), acts: [act("Put all in order", () => change(id, "The pages are in the order of their numbers now.", () => sortPart(g.part)))], short: ["Out of order", and(g.at.slice(0, 40).map(NM))] };
    const ends = [0, 1, 2].map((i) => g.part.a + i).concat([1, 0].map((i) => g.part.b - i)).filter((k, i, l) => k >= g.part.a && k <= g.part.b && l.indexOf(k) === i);
    if (g.kind === "turned") return { id, say: "The order is turned round.", more: `The file begins with page ${NM(g.at[0])} and ends with page ${NM(g.at.at(-1))}.`, cells: ends.map((k) => cell(k)), acts: [act("Turn it round", () => change(id, "The order is turned round now.", () => sortPart(g.part, true)))], short: ["Turned round", `${NM(g.at[0])} to ${NM(g.at.at(-1))}`] };
    if (g.kind === "halves") { const v = g.at.map(NM), c = g.c, three = (l) => l.slice(0, 3).join(", "); return { id, say: `First ${three(v)}${c > 3 ? " and so on" : ""}, then ${three(v.slice(c))}${v.length - c > 3 ? " and so on" : ""}.`, more: "That happens when a stack is scanned first on one side, then on the other. Put them together?", cells: [...g.at.slice(0, 2), ...g.at.slice(c - 1, c + 2)].filter((k, i, l) => l.indexOf(k) === i).sort((a, b) => a - b).map((k) => cell(k)), acts: [act("Put them together", () => change(id, "Both sides are put together now.", () => joinHalves(g.part, g)))], short: ["Two halves", "both sides of the paper follow each other"] }; }
    if (g.kind === "odd") return { id, say: `Only every second number is there: ${g.at.map(NM).join(", ")} and so on.`, more: "Was only one side of the paper scanned?", cells: g.at.map((k) => cell(k)), acts: [], short: ["Only every second number", `from ${w(g.v)}`] };
    if (g.kind === "stray") return { id, ask: true, say: `The number on the ${ord(g.at[0] + 1)} page is ${NM(g.at[0])}.`, more: "It does not fit the other pages. Is it a sheet of another paper, or was the number read wrong? Tap the page to look.", cells: pad(g.at).map((k) => (k === g.at[0] ? cell(k, "look", "bad") : cell(k))), acts: [], short: ["Look at", `${ord(g.at[0] + 1)} page, number ${NM(g.at[0])}`] };
    if (g.kind === "jump") return { id, ask: true, say: `After ${label(list[g.at[0] - 1]?.read) || g.was} comes ${NM(g.at[0])}.`, more: "Does another part begin there, or are pages missing?", cells: pad(g.at).map((k) => cell(k)), acts: [], short: ["Look at", `${NM(g.at[0])} after ${g.was}`] };
    return null;
  }
  const first = (g) => (g.at ? Math.min(...g.at) : g.kind === "start" ? -1 : g.after == null ? 1e9 : Math.min(g.after, g.before ?? g.after));
  function draw(to) {
    const stood = to != null ? finds.querySelector(`[data-id="${CSS.escape(to)}"]`)?.getBoundingClientRect().top : null; wipe(); const j = judge(reads(), same), n = list.length, H = [], ask = list.flatMap((x, k) => (x.ask != null ? [k] : []));
    const cards = j.none ? [] : [...j.finds].sort((x, y) => first(x) - first(y)).map(tell).filter(Boolean); for (const k of ask) { const x = list[k], got = both(x.read), id = "d" + x.key, yes = (r, t) => change(id, t, () => { const y = list.find((q) => q.key === x.key); y.ask = null; y.read = r; }); cards.push({ id, ask: true, say: `The number on the ${ord(k + 1)} page was read as ${got}.`, more: `By its place it should be ${label(x.read, x.ask)}. Which one is printed there?`, cells: [k - 1, k, k + 1].filter((q) => q >= 0 && q < n).map((q) => (q === k ? cell(q, "look", "bad") : cell(q))), acts: [act(`It is ${label(x.read, x.ask)}`, () => yes({ ...x.read, v: x.ask, typed: true }, `The ${ord(k + 1)} page has number ${label(x.read, x.ask)}.`), true), act(`It is ${got}`, () => yes({ ...x.read, typed: true }, `The ${ord(k + 1)} page has number ${got}.`), true)], short: ["Look at", `${ord(k + 1)} page, read as ${got}`] }); }
    const real = cards.filter((c) => !c.ask).length, spanOf = (p) => (p.lo === p.hi ? label({ ...p, v: p.lo }) : `${label({ ...p, v: p.lo })} to ${label({ ...p, v: p.hi })}`), single = j.parts.filter((p) => p.lo === p.hi), looked = [...j.parts.filter((p) => single.length < 3 || p.lo !== p.hi).map(spanOf), ...(single.length < 3 ? [] : [`${single.length} papers of one page each`])], lookedAt = () => and(looked.length > 4 ? [...looked.slice(0, 3), `${looked.length - 3} more`] : looked), un = j.unread - ask.length, none = un ? `${plural(un, "page")} ${un === 1 ? "has" : "have"} no number that could be read.` : "";
    step.hidden = false; head.hidden = false; if (j.none && n > 1 && !draw.shut) full = true;
    // One finding is the sentence itself. Several are counted first.
    if (j.none) H.push(el("p.gap-say", {}, n === 1 ? "This file has only one page." : list.some((x) => x.read?.typed) ? "Only one number so far. Type one more, further on." : "No page numbers were found."), n > 1 && !list.some((x) => x.read?.typed) && el("p", {}, "So a missing page cannot be found this way. ", el("a", { href: document.documentElement.dataset.base + "page-numbers/" }, "Add page numbers"), " puts numbers on the pages. If there are numbers that were not read, tap a page below and type them."), all?.scans > 0 && /ara/.test(langs) && el("p", {}, "Arabic digits on scanned pages can mostly not be read here."));
    else if (!cards.length) H.push(el("p.gap-say.gap-ok", {}, looked.length > 1 ? "No gap found in the numbers." : `Numbers ${looked[0]}, no gap found.`), looked.length > 1 && el("p", {}, `Looked at ${lookedAt()}.`)); else if (cards.length > 1) H.push(el("p.gap-say", {}, real ? `${plural(cards.length, "place")} to look at.` : `${plural(cards.length, "question")}.`));
    if (all?.other && !j.none) H.push(el("p", {}, "The digits on these scanned pages are hard to read and may be taken wrong. Look at the pages before you change anything."));
    sayBox.replaceChildren(...H.filter(Boolean));
    const shown = cards.slice(0, 40), last = done.at(-1), told = done.map((d) => el("div.gap-card.gap-done", { "data-id": d.id, tabIndex: -1 }, el("p", {}, d.text), d === last && el("button.btn.ghost", { type: "button", onclick: undo }, "Undo")));
    const nodes = shown.map((c) => el("article.gap-card" + (c.ask ? ".gap-ask" : ""), { "data-id": c.id }, el(cards.length > 1 ? "h3" : "p", { class: "gap-say" }, c.say), c.more && el("p", {}, c.more), c.cells.length > 0 && band(c.cells, { wide: true }), c === shown[0] && c.cells.length > 0 && el("p.small", {}, "Large: the printed number. Small: the place in the file."), c.acts.length > 0 && el("div.gap-acts", {}, c.acts)));
    // What was done stays where its question was.
    const pos = to != null && draw.ids ? draw.ids.indexOf(to) : -1; draw.ids = pos >= 0 ? [...shown.map((c) => c.id)].toSpliced(Math.min(pos, shown.length), 0, to) : shown.map((c) => c.id); const now = told.pop(), l = [...nodes]; if (now) l.splice(pos >= 0 ? Math.min(pos, l.length) : 0, 0, now);
    finds.replaceChildren(...(told.length ? [el("details.plus.gap-old", {}, el("summary", {}, `Done before: ${told.length}`), told)] : []), ...l, ...(cards.length > 40 ? [el("p.small", {}, `And ${cards.length - 40} more places. Put these right first.`)] : []));
    if (to != null && now) { if (stood != null) scrollBy({ top: now.getBoundingClientRect().top - Math.max(20, stood), behavior: "instant" }); now.focus({ preventScroll: true }); }
    // What is normal, said quietly
    const C = [], news = j.none ? [] : j.finds.filter((g) => g.kind === "new"), from = j.finds.find((g) => g.kind === "from");
    if (!j.none && cards.length) C.push(`Numbers looked at: ${lookedAt()}.`); if (!j.none && none) C.push([none, el("button.btn.ghost.gap-un", { type: "button", "aria-expanded": String(some), onclick: () => { some = !some; draw(); calm.querySelector(".gap-un")?.focus({ preventScroll: true }); } }, some ? "Hide them" : un === 1 ? "Show this page" : `Show these ${un} pages`), some && el("div.gap-all", {}, band(list.flatMap((x, k) => (!x.read ? [cell(k)] : [])))), some && el("p.small", {}, "Tap a page to type its number.")].filter(Boolean)); if (from) C.push(`The numbers begin with ${label({ ...from.part, v: from.to + 1 })}. That is normal for a part of a longer paper.`); if (j.parts.some((p) => p.leaf)) C.push("Every second page has a number, so two pages were counted for each number.");
    if (news.length === 1) { const g = news[0], one = g.v === 1 && g.was === 1 && list[g.at[0] - 1]?.read; C.push(one ? `Number 1 stands on two pages in a row, the ${ord(g.at[0])} and ${ord(g.at[0] + 1)} page. Is it the same page, or a new part?` : g.part.r !== j.parts[j.parts.indexOf(g.part) - 1].r || g.part.pre ? `Other numbers begin at the ${ord(g.at[0] + 1)} page: ${NM(g.at[0])}.` : `The numbers begin again at the ${ord(g.at[0] + 1)} page. Is it a new part?`); } else if (news.length) C.push(`The numbers begin again ${news.length} times: at the ${and(news.slice(0, 12).map((g) => ord(g.at[0] + 1)))}${news.length > 12 ? " page and more" : " page"}. That is normal for chapters, or for papers put together.`);
    if (!cards.length && !j.none) C.push("A page can still be missing where no number is printed."); calm.replaceChildren(...C.map((t) => (Array.isArray(t) ? el("div", {}, el("p", {}, t[0]), t.slice(1)) : el("p", {}, t))));
    tools.replaceChildren(el("button.btn.ghost", { type: "button", "aria-expanded": String(full), onclick: () => { full = !full; draw.shut = !full; some = false; draw(); } }, full ? "Hide the pages" : n === 1 ? "Show the page" : `Show all ${plural(n, "page")}`), ...(cards.length ? [el("button.btn.ghost", { type: "button", onclick: () => print(cards) }, "Print this list")] : []));
    if (full) { const cs = [], gaps = new Map(); for (const g of j.finds) if (g.kind === "missing" && g.after != null) { const k = Math.max(g.after, g.before) - 1; gaps.set(k, hole(g)); } else if (g.kind === "end") gaps.set(g.after, hole({ ...g, sure: true })); const bad = new Map(); for (const g of j.finds) if (g.at && /twice|swap|moved|stray/.test(g.kind)) for (const k of g.at) bad.set(k, { twice: "twice", swap: "swapped", moved: "wrong place", stray: "look" }[g.kind]); for (const k of ask) bad.set(k, "look"); list.forEach((x, k) => { cs.push(cell(k, bad.get(k), bad.has(k) ? "bad" : "")); cs.push(...(gaps.get(k) || [])); }); whole.replaceChildren(el("p.small", {}, "Large: the printed number. Small: the place in the file. If a number is wrong, tap the page and type it."), el("div.gap-all", {}, band(cs))); } else whole.replaceChildren();
    // Scans with numbers in another script
    if (all?.scans && (j.none || un > n * 0.2)) { const s = langSelect({}); s.value = [...s.options].some((o) => o.value === langs) ? langs : s.value; readBox.replaceChildren(el("details.plus", {}, el("summary", {}, "Numbers were not read?"), el("p.small", {}, "Choose the language of the pages, then read the scanned pages again. Numbers written by hand are often not read."), field("Language of the pages", s), el("p.acts", {}, el("button.btn.ghost", { type: "button", onclick: () => { langs = s.value; go(true); } }, "Read the numbers again")))); } else readBox.replaceChildren();
    run.hidden = !changed();
  }

  /* ---------- A page that was missing ---------- */
  function ask(g, id) { pickIn.value = ""; pickIn.onchange = async () => { const x = pickIn.files[0]; if (x) await addPage(g, id, x); }; pickIn.click(); }
  async function addPage(g, id, file) {
    try {
      let s, n = 1, bytes; if (/^image\//.test(file.type) || !/\.pdf$/i.test(file.name)) { await loadImage(file).then((im) => URL.revokeObjectURL(im.src)); s = papers(file); } else { const p = await intake(file, askPassword); if (!p.pdf) throw new UserError("Choose a PDF or a picture."); bytes = p.bytes; s = papers(new Blob([bytes], { type: "application/pdf" })); await s.ready; n = s.n; } s.file = file; s.bytes = bytes; extra.push(s);
      const turn = g.turned || (g.kind === "missing" && g.after > g.before), at = g.kind === "start" ? g.before + (turn ? 1 : 0) : g.kind === "end" ? g.after + (turn ? 0 : 1) : Math.max(g.after, g.before), l = Array.from({ length: n }, (_, i) => { const v = n === g.n ? (g.from ?? 1) + i : null; return { s, i, key: "x" + extra.length + "-" + i, added: true, ask: null, read: v ? { v, r: g.part.r, pre: g.part.pre, T: g.part.T, typed: true } : null }; }); if (turn) l.reverse();
      quiet = 0; change(id, `${n === 1 ? "1 page" : n + " pages"} added from “${file.name}”.${n !== g.n ? ` ${g.n === 1 ? "One was" : g.n + " were"} missing, so look if this is right.` : ""}`, () => list.splice(at, 0, ...l));
    } catch (e) { toast(errorText(e)); }
  }
  /* ---------- Print and save ---------- */
  function print(cards) {
    const by = new Map(); for (const c of cards) by.get(c.short[0])?.push(c.short[1]) || by.set(c.short[0], [c.short[1]]); document.querySelector(".gap-print")?.remove();
    const fr = el("iframe.gap-print", { title: "List to print", tabindex: "-1" }); document.body.append(fr); const d = fr.contentDocument; d.title = "Pages to look for"; d.body.style.cssText = "font:16px/1.5 sans-serif;margin:16px;color:#000"; d.body.append(...[el("h1", { style: "font-size:22px" }, "Pages to look for"), el("p", {}, f.name + ", " + plural(list.length, "page")), ...[...by].map(([k, l]) => el("p", {}, el("b", {}, k + ": "), l.join(", "))), el("p", {}, "Found by the numbers printed on the pages.")].map((x) => d.importNode(x, true))); setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { toast("This browser did not open its print window."); } }, 100);
  }
  async function save() {
    saveB.disabled = true; res.hidden = true; try {
      m2.set(0.1, "Putting the pages in order"); const doc = await openLib(f.bytes), P = await L.lib(); let d = doc; const mine = list.filter((x) => x.s === src), plan = [...list];
      if (mine.some((x, k) => x.i !== k) || mine.length < src.n) { await carry(await P.PDFDocument.create(), doc, []); keepPages(doc, mine.map((x) => x.i)); }
      for (const s of new Set(plan.filter((x) => x.added).map((x) => x.s))) {
        const l = plan.map((x, k) => [x, k]).filter(([x]) => x.s === s); if (s.bytes) { const o = await openLib(s.bytes); s.got = await carry(d, o, l.map(([x]) => x.i)); l.forEach(([x], k) => { x.page = s.got[k]; }); } else for (const [x] of l) x.page = "photo";
      }
      for (const [k, x] of plan.entries()) if (x.added) {
        if (x.page !== "photo") d.insertPage(k, x.page); else { const b = d.getPage(Math.max(0, Math.min(d.getPageCount() - 1, k - 1))), z = b.getCropBox(), turn = b.getRotation().angle % 180, W = turn ? z.height : z.width, H = turn ? z.width : z.height, im = await loadImage(x.s.file), pic = await embedPic(d, await toBytes(canvasOf(im, im.naturalWidth * Math.min(1, 3000 / Math.max(im.naturalWidth, im.naturalHeight)), im.naturalHeight * Math.min(1, 3000 / Math.max(im.naturalWidth, im.naturalHeight)), "#fff"), "image/jpeg", 0.9)), q = Math.min(W / pic.width, H / pic.height), g = d.insertPage(k, [W, H]); URL.revokeObjectURL(im.src); g.drawImage(pic, { x: (W - pic.width * q) / 2, y: (H - pic.height * q) / 2, width: pic.width * q, height: pic.height * q }); } delete x.page; }
      m2.set(0.7, "Writing the file"); const bytes = await savePdf(d); m2.done(); const gone = left.filter((x) => x.x.s === src).map((x) => `the ${ord(x.x.i + 1)} page of your file${x.x.read ? `, number ${both(x.x.read)}` : ""}`), plus = plan.filter((x) => x.added).length, moved = mine.some((x, k) => k && x.i < mine[k - 1].i);
      results(res, [out(stem(f.name) + "-in-order.pdf", bytes)], { did: "Put pages in order", note: [moved && "The pages are in the new order.", plus && `${plural(plus, "page")} added.`, gone.length && `Left out: ${and(gone)}.`, `${plural(plan.length, "page")} in the new file. Your own file is not changed.`].filter(Boolean).join(" ") });
    } catch (e) { await m2.fail(e, false, { say: "Stopped. Nothing was saved." }); } finally { saveB.disabled = false; }
  }
  addEventListener("pagehide", (e) => { if (!e.persisted) close(); });
  return { take: dz.take };
}
export default { "missing-pages": { mount } };
