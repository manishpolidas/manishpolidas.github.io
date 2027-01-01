// "Large print copy": the words of a PDF set again in 16, 20 or 26 points on black and white pages, or each page cut into larger parts. Look: large.css.
// The order of the words comes from book() of the reading view, the paper from html2pdf.js. read() makes the parts, copy() and cuts() the PDFs, check() reads the saved file again and counts.
import { L, el, esc, openJs, openLib, drawn, render, items, rows, embedPic, drawLine, measure, savePdf, out, stem, plural, size, pages, langOptions, choices, cjk, isRtl, UserError } from "./core.js";
import { results, lead, trackLate, field, meter, toast } from "./ui.js";
import { shell, button, choice, job, put, keepLang } from "./kit.js";
import { book } from "./reflow.js";
import { newDoc, addHtml, finish, SIZES, jpegTurn, turnMatrix } from "./html2pdf.js";
import { asForms, put as paint } from "./ops-pages.js";
import { paperHere } from "./office-letters.js";
import { dayWay } from "./langs.js";

const { min, max, round, abs } = Math, MG = 50, FLOOR = 14, MANY = 20, num = (n) => n.toLocaleString("en-IN");
/** Points by the kind of letters: Chinese and Japanese ones are large in their square, those of Arabic, Urdu, Hindi and Thai small. */
const PT = { latin: [16, 20, 26], cjk: [15, 18, 24], arab: [18, 23, 30], urdu: [20, 26, 32], tall: [18, 22, 28] }, HIGH = { latin: 1.5, cjk: 1.7, arab: 1.8, urdu: 2 }, NAMES = ["Large", "Very large", "Huge"], PAPER = [["a4", "A4"], ["letter", "US Letter"]];
const script = (t) => (isRtl(t) ? (/[ٹڈڑںےگچپ]/.test(t) && /[ٹڈڑںے]/.test(t) ? "urdu" : "arab") : cjk(t) && (t.match(/[\p{sc=Han}\p{sc=Hiragana}\p{sc=Katakana}\p{sc=Hangul}]/gu) || []).length > t.length * 0.2 ? "cjk" : /[\u0900-\u0DFF\u0E00-\u0FFF\u1000-\u109F\u1780-\u17FF]/.test(t) ? "tall" : "latin");
const pts = (s) => PT[s] || PT.latin, high = (s) => HIGH[s] || 1.7;

/* ---------- Counting ---------- */
const BOX = /\[([x ])\]/g, FILL = /[_.…·‥]{4,}/g, same = (t) => t.normalize("NFKC").replace(/[\u200b-\u200f\u2060\ufeff\u202a-\u202e\u00ad]/g, ""), NUMBER = /\p{Nd}(?:[\p{Nd}.,:/\-'’٫٬]*\p{Nd})?/gu;
const numbers = (t) => same(t).match(NUMBER) || [], letters = (t) => same(t).replace(BOX, "").match(/[\p{L}\p{M}]/gu) || [], bag = (l) => { const m = new Map(); for (const x of l) m.set(x, (m.get(x) || 0) + 1); return m; };
/** What a has and b has not. */
const lacks = (a, b) => { const m = bag(b), o = []; for (const x of a) { const n = m.get(x) || 0; if (n) m.set(x, n - 1); else o.push(x); } return o; };
const lineText = (its) => { const up = rows(its.filter((t) => t.s.trim())).flatMap((r) => r.segs.map((s) => s.text)).join("\n"); return up + "\n" + its.filter((t) => t.ang && t.s.trim()).map((t) => t.s).join("\n"); };

/* ---------- From the file to parts ---------- */
const holds = (b, i) => { const x = i.x + i.w / 2, y = i.y - i.size * 0.3; return x > b.x - 2 && x < b.x2 + 2 && y > b.y - 2 && y < b.y2 + 2; };
/** The size of the small letters in a part: one in ten letters is this small or smaller. */
const smallest = (its) => { const l = its.filter((t) => t.s.trim()).sort((a, b) => a.size - b.size), n = l.reduce((s, t) => s + t.s.trim().length, 0); let k = 0; for (const t of l) if ((k += t.s.trim().length) >= n * 0.1) return t.size; return 0; };
const plain = (runs) => runs.map((r) => r.s).join("").replace(/[\t\n]/g, " ").replace(FILL, "____").replace(/ {2,}/g, " ").trim();
/** What stays on one line: amounts with their sign, numbers with a hyphen or a space in them, dates. */
const KEEP = new RegExp([String.raw`\p{Nd}{1,2}(?:\.|st|nd|rd|th)? (?:(?:de|of) )?\p{L}{3,}[.,]? (?:de )?\p{Nd}{4}(?!\p{Nd})`, String.raw`\p{Nd}{1,2} \p{Lu}\p{L}{2,}`, String.raw`\p{Lu}\p{L}{2,8}\.? \p{Nd}{1,2}, \p{Nd}{4}`, String.raw`\p{Nd}+年(?:\p{Nd}+月(?:\p{Nd}+日)?)?`,
  String.raw`(?:(?:\p{Sc}|Rs\.?|[\x41-Z]{3}|kr|zł|Kč) ?)?[+\-−]?(?<!A)(?=\S{0,25}\p{Nd})A+(?:[-/.,:‑–]A+)*(?: \p{Nd}{2,4}(?:,\p{Nd}+)?(?!A))*(?:[ \u00a0]?(?:%|\p{Sc}|EUR|USD|GBP|CHF|kr|zł|Kč)(?![\p{L}\p{Nd}]))?`.replaceAll("A", String.raw`[\p{sc=Latn}\p{sc=Cyrl}\p{sc=Grek}\p{Nd}]`)].join("|"), "gu");
const held = (t) => t.replace(KEEP, (m) => ([...m].length > 26 || [...m].length < 2 || !/\p{Nd}/u.test(m) || !/[^\p{L}\p{Nd}]|年/u.test(m) ? m : `\uFDD0${m}\uFDD1`));
/** A box that is ticked, or one that is not. */
const box = (on) => `<img class="bx" alt="" src="data:image/svg+xml;base64,${btoa(`<svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 20 20" fill="none" stroke="#000" stroke-width="2"><path d="M2 2h16v16H2z"/>${on ? '<path stroke-width="3" d="M5 10.500l3.500 4L15.500 5.500"/>' : ""}</svg>`)}">`;
/** rtl: a full stop after a number stands at its left there. In a piece of its own html2pdf.js puts it at its place. */
const html = (runs, rtl) => runs.map((r) => {
  let t = esc(held(r.s.replace(FILL, "____").replace(/ (?=[\u064B-\u0655\u0670])/g, "")).replace(/[\uFB50-\uFDFF\uFE70-\uFEFC]+/g, (m) => m.normalize("NFKC"))).replace(/\t/g, " \u2003").replace(/\n/g, "<br>"); if (rtl) t = t.replace(/(?<=^|[\p{Nd}\p{L}\p{M}%\uFDD1])[.,،؛:!?؟)\]]+(?=\s|$|<|&)/gu, "<span>$&</span>").replace(/(^|\s)([(\[]+)(?=[\p{Nd}A-Za-z\uFDD0])/gu, "$1<span>$2</span>"); t = t.replace(/\uFDD0/g, '<span class="k">').replace(/\uFDD1/g, "</span>").replace(BOX, (m, x) => box(x === "x")); if (!r.s.trim()) return t;
  if (r.italic) t = `<em>${t}</em>`; if (r.bold) t = `<b>${t}</b>`; if (r.sup) t = `<sup>${t}</sup>`; if (r.sub) t = `<sub>${t}</sub>`; if (/^(https?|mailto|tel):/i.test(r.href || "")) t = `<a href="${esc(r.href)}">${t}</a>`; return t;
}).join("");
/** Part of a page as a picture, for paper: 230 dots an inch at the width it will have. */
async function cutout(pg, b, wide) {
  const vp = pg.getViewport({ scale: 1 }), pad = b.type === "table" ? 3 : 2, x = max(0, b.x - pad), y = max(0, b.y - (b.flat ? 0 : pad)), w = max(4, min(vp.width, b.x2 + pad) - x), h = max(4, min(vp.height, b.y2 + (b.flat ? 0 : pad)) - y), s = min((wide / w) * 3.2, 12, Math.sqrt(12e6 / (w * h))), c = document.createElement("canvas");
  c.width = max(1, round(w * s)); c.height = max(1, round(h * s)); await pg.render({ canvas: c, canvasContext: c.getContext("2d"), viewport: pg.getViewport({ scale: s, offsetX: -x * s, offsetY: -y * s }), background: "#fff", annotationMode: 1 }).promise;
  const src = c.toDataURL("image/jpeg", 0.9); c.width = c.height = 0; return { src, w, h };
}
/** Where a table may be cut in two: at its lines, or between its rows. */
function cuts1(b, its, d) {
  const l = rows(its), gaps = l.slice(1).map((r, i) => ({ a: l[i].y + l[i].size * 0.3, b: r.y - r.size * 0.8 })).filter((g) => g.b > g.a - 1), rule = d.h.filter((h) => h.p > b.y + 4 && h.p < b.y2 - 4 && min(h.b, b.x2) - max(h.a, b.x) > (b.x2 - b.x) * 0.6).map((h) => h.p);
  const ok = rule.filter((p) => gaps.some((g) => p > g.a - 3 && p < g.b + 3)); return [...new Set((ok.length > l.length * 0.4 ? ok : gaps.map((g) => (g.a + g.b) / 2)).map((v) => round(v * 10) / 10))].sort((p, q) => p - q);
}
/** Rows and columns that hold nothing are taken out. -> cells, or null when cells are joined over several rows */
function tidy(b) {
  const joined = b.cells.some((r) => r.some((c) => !c || c.cs > 1 || c.rs > 1)); if (joined) return b.cells[0].length === 2 && !b.cells.some((r) => r.some((c) => c && c.rs > 1)) ? b.cells : null;
  const keep = b.cells[0].map((_, k) => b.cells.some((r) => r[k]?.text)); return b.cells.filter((r) => r.some((c) => c?.text)).map((r) => r.filter((_, k) => keep[k]));
}
/** Lines drawn by hand and other loose drawings, such as a signature: boxes round what is really inked, a few at most. */
async function inked(pg, l, vp) {
  if (!l.length) return []; const k = 1.5, c = await render(pg, { scale: k, noText: true }), W = c.width, H = c.height, px = c.getContext("2d").getImageData(0, 0, W, H).data, dark = (x, y) => { const i = (y * W + x) * 4; return px[i] + px[i + 1] + px[i + 2] < 660; }, o = []; c.width = c.height = 0;
  for (const s of l) {
    let [a, b, e, f] = [s.x * k - 2, s.y * k - 2, s.x2 * k + 2, s.y2 * k + 2].map(round); const far = 60 * k, lim = [max(0, a - far), max(0, b - far), min(W - 1, e + far), min(H - 1, f + far)]; a = max(0, a); b = max(0, b); e = min(W - 1, e); f = min(H - 1, f);
    for (let on = true; on; ) { on = false; const col = (x) => { for (let y = b; y <= f; y++) if (dark(x, y)) return true; }, row = (y) => { for (let x = a; x <= e; x++) if (dark(x, y)) return true; }; if (a > lim[0] && col(a)) { a--; on = true; } if (e < lim[2] && col(e)) { e++; on = true; } if (b > lim[1] && row(b)) { b--; on = true; } if (f < lim[3] && row(f)) { f++; on = true; } }
    let n = { x: a / k - 3, y: b / k - 3, x2: e / k + 3, y2: f / k + 3 }; for (let i = o.length - 1; i >= 0; i--) { const q = o[i]; if (q.x < n.x2 + 4 && q.x2 > n.x - 4 && q.y < n.y2 + 4 && q.y2 > n.y - 4) { o.splice(i, 1); n = { x: min(q.x, n.x), y: min(q.y, n.y), x2: max(q.x2, n.x2), y2: max(q.y2, n.y2) }; i = o.length; } } o.push(n);
  }
  return o.map((q) => ({ type: "pic", x: max(0, q.x), y: max(0, q.y), x2: min(vp.w, q.x2), y2: min(vp.h, q.y2) }));
}
const NOTE = /^\s*(\(?[\p{Nd}¹²³⁴-⁹]{1,3}[.)]?|[*†‡§¶]+)/u, bare = (s) => s.normalize("NFKC").replace(/[\s().]/g, ""), ENDS = /[.?!:;।॥۔؟。！？…]["'”’»)\]]*\s*$/, FOLIO = /^[\s\p{P}]*(?:\p{L}{1,8}[\s.]*)?(?:#|@)(?:[\s\p{P}]*(?:\p{L}{1,5}\s*)?#)?[\s\p{P}]*$/u;
/** A piece of a form to show how large it gets: the first field that is filled in, with the word before it, or else a usual line. -> {x, x2, y, size, text} */
function spotOf(its) {
  const l = its.filter((t) => t.s.trim() && !t.ang), z = l.map((t) => t.size).sort((a, b) => a - b)[l.length >> 1], v = l.find((t) => t.field && !/^\[.\]$/.test(t.s)), say = v && l.filter((t) => !t.field && abs(t.y - v.y) < v.size).sort((a, b) => abs(a.x - v.x) - abs(b.x - v.x))[0], t = say || v || l.find((q) => abs(q.size - z) < z * 0.1 && q.s.trim().length > 3) || l[0];
  return t && { x: min(t.x, v && say ? v.x : t.x), x2: max(t.x + t.w, v && say ? v.x + v.w : 0), y: t.y, size: t.size, text: v ? (say ? say.s.trim().replace(/\s*:$/, "") + ": " : "") + v.s.trim() : "" };
}
/**
 * The chosen pages as parts. langs: scans are read in this language. -> {parts, pages: [{i, needs, scanned, form, filled, text, its}], rtl, script}
 * Parts: h and p (runs), pairs, table, pic (with the size of its letters), page (the whole page as it was), mark (a page of the original begins), say (our own words)
 */
export async function read(d, ix, langs, say) {
  const bk = book(d), parts = [], info = [], heads = new Set(), edge = new Map();
  for (const [k, i] of ix.entries()) {
    const about = `Reading page ${i + 1}, ${k + 1} of ${ix.length}`; say(k / ix.length, about); const raw = await d.getPage(i + 1), p = await bk.page(i, langs && { langs, onProgress: (x) => { try { say((k + x) / ix.length, about); } catch { /* stopped: the next step hears it */ } } });
    const D = await drawn(p.pg), an = (await raw.getAnnotations().catch(() => [])).filter((a) => !a.hidden && a.subtype !== "Link" && a.subtype !== "Popup"), W = an.filter((a) => a.subtype === "Widget"), seen = [], mine = [], own = { i, pg: p.pg, read: p.scanned || (D.ink.length > 5 && D.ink.filter((q) => q.hidden).length > D.ink.length * 0.6), spot: spotOf(p.its), box: await filled(raw), needs: p.needs, scanned: p.scanned, old: p.old, its: p.its, w: p.w, h: p.h };
    const pic = (b) => { const its = p.its.filter((t) => holds(b, t)), t = lineText(its); seen.push(t); return { k: "pic", b, pg: p.pg, w: b.x2 - b.x + 4, h: b.y2 - b.y + 4, z: smallest(its), text: t.trim(), what: b.type === "table" ? "table" : b.type === "math" ? "formula" : "picture", cut: b.type === "table" ? cuts1(b, its, D) : [], head: b.type === "table" && b.head, page: i, at: b }; };
    info.push(own); if (d.numPages > 1) mine.push({ k: "mark", i });
    if (p.needs) { mine.push({ k: "page", i, why: "It is a picture. Its words were not read." }); parts.push(...mine); continue; }
    if (own.read) mine.push({ k: "say", t: "These words were read from a picture. Check names and numbers with the page that follows." });
    // A line that stands on every page is said once: above or below the words of the first page that has it.
    const once = [[], []]; for (const r of rows(p.gone)) for (const s of r.segs) { const key = s.text.replace(/\p{Nd}+/gu, "#").replace(/\s+/g, " ").trim().replace(/^[ivxlc]{1,7}$/, "@"); if (heads.has(key)) continue; heads.add(key); if (FOLIO.test(key)) continue; once[r.y > p.h / 2 ? 1 : 0].push({ k: "p", runs: s.runs.map((q) => ({ ...q, bold: false })), text: s.text, head: true }); seen.push(s.text); }
    mine.push(...once[0]); const tables = [];
    // book() compares three pages or more. In a file of two, the same words in the same place at the edge are a running head too.
    const again = p.list.filter((b) => { if (b.type === "table" || !b.runs || b.n > 2 || (b.y > p.h * 0.1 && b.y < p.h * 0.9)) return false; const t = plain(b.runs), y = edge.get(t); edge.set(t, b.y); return y != null && abs(y - b.y) < 4; }), twice = p.its.filter((t) => again.some((b) => holds({ x: b.x, x2: b.x2, y: b.y - b.size, y2: b.y2 + b.size * 0.3 }, t)));
    for (const b of p.list) {
      if (again.includes(b)) continue;
      if (b.runs) { const t = plain(b.runs); if (!t) continue; if (b.type === "h" && b.text.length > 24 && /\.\s*$/.test(b.text) && !b.runs.some((q) => q.bold)) b.type = "p"; seen.push(plain([{ s: b.runs.map((r) => r.s).join("") }])); mine.push({ k: b.type === "h" ? "h" : "p", n: b.head, runs: b.runs, text: t, li: b.bullet && (b.level || 0) + 1, note: b.note, flat: b.type === "p" && !b.bullet && !b.toc && !b.turned && !b.note && b.align !== "center", at: b }); continue; }
      if (b.type !== "table") { mine.push(pic(b)); continue; } tables.push(b);
      const art = D.pics.some((q) => q.x2 - q.x > 8 && q.x > b.x - 2 && q.x2 < b.x2 + 2 && q.y > b.y - 2 && q.y2 < b.y2 + 2), cells = !art && tidy(b), cols = cells ? cells[0]?.length : 9;
      if (cells && cells.length && cols <= 5) { const t = cells.map((r) => r.map((c) => (c ? plain(c.runs) : "")).join("\n")).join("\n"); seen.push(t); mine.push({ k: cols === 1 ? "cells" : cols === 2 ? "pairs" : "table", cells, text: t, rtl: isRtl(t), top: b.head, at: b, pic: () => { const q = pic(b); seen.pop(); return q; } }); } else mine.push(pic(b));
    }
    mine.push(...once[1]);
    // Foot notes stand after the paragraph that names them.
    for (const n of mine.filter((q) => q.note)) { const s = bare(NOTE.exec(n.text)?.[1] || ""); if (!s) continue; const at = mine.findIndex((q) => q !== n && !q.note && (q.runs?.some((r) => r.sup && bare(r.s).split(",").includes(s)) || (/^[*†‡§¶]/.test(s) && q.text?.includes(s)) || (q.cells && q.cells.flat().some((c) => c?.runs.some((r) => r.sup && bare(r.s) === s))))); if (at < 0) continue; mine.splice(mine.indexOf(n), 1); let to = mine.findIndex((q, j) => j >= at) + 1; while (mine[to]?.note) to++; mine.splice(to, 0, n); }
    const inside = (s) => p.list.some((b) => !b.runs && s.x > b.x - 4 && s.x2 < b.x2 + 4 && s.y > b.y - 4 && s.y2 < b.y2 + 4), loose = p.scanned ? [] : D.shapes.filter((s) => s.odd && (s.x2 - s.x > 14 || s.y2 - s.y > 14) && !inside(s) && s.x2 - s.x < p.w * 0.8);
    const signs = loose.length && loose.length < 40 ? await inked(p.pg, loose, p) : [], many = loose.length > 39 || signs.length > 6;
    if (!many) for (const b of signs) { let to = -1; mine.forEach((q, j) => { if (q.at && q.at.y2 <= b.y + 6 && q.at.x < b.x2 && q.at.x2 > b.x && (to < 0 || q.at.y2 >= mine[to].at.y2)) to = j; }); if (to < 0) mine.forEach((q, j) => { if (q.at && q.at.y2 <= b.y + 6) to = j; }); mine.splice(to < 0 ? mine.findIndex((q) => q.at) >>> 0 : to + 1, 0, { ...pic(b), text: "", z: 0 }); }
    const under = !p.scanned && D.pics.some((q) => (q.x2 - q.x) * (q.y2 - q.y) > p.w * p.h * 0.6);
    // Lines to write on: a word, then a line on the same height. Or many boxes to tick.
    const lines = D.h.filter((h) => h.b - h.a > 45 && h.b - h.a < p.w * 0.8 && !tables.some((b) => h.p > b.y - 3 && h.p < b.y2 + 3) && !p.its.some((t) => t.s.trim() && t.x + t.w > h.a + 4 && t.x < h.b - 4 && h.p - t.y > -1 && h.p - t.y < t.size * 0.5)).length, dots = p.its.filter((t) => /_{5,}|\.{9,}(?!.*\d)|…{4,}/.test(t.s)).length, ticks = D.shapes.filter((s) => !s.fill && !s.odd && s.x2 - s.x > 5 && s.x2 - s.x < 16 && abs(s.x2 - s.x - s.y2 + s.y) < 2).length;
    const empty = tables.reduce((n, b) => n + b.cells.flat().filter((c) => c && !c.text).length, 0); own.form = W.length > 0 || lines + dots > 4 || ticks > 5 || empty > 14; own.lines = lines + dots + ticks > 2 || W.length > 0;
    // What the reader of the words did not see in the fields and notes of the page.
    const known = same(seen.join("")).replace(/\s/g, ""), fresh = (r) => !known.includes(same(r[1]).replace(/\s/g, "")), said = W.filter((a) => !a.password && (Array.isArray(a.fieldValue) ? a.fieldValue.length : typeof a.fieldValue === "string" && a.fieldValue.trim()) && !a.checkBox && !a.radioButton && !a.pushButton).map((a) => [a.alternativeText || a.fieldName || "", [].concat(a.fieldValue).join(", ")]).filter(fresh), typed = an.filter((a) => a.subtype === "FreeText" && a.contentsObj?.str?.trim()).map((a) => ["", a.contentsObj.str]).filter(fresh);
    if (said.length + typed.length) { const cells = [...said, ...typed].map((r) => r.map((s) => ({ text: s, runs: [{ s }] }))); mine.push({ k: "say", t: "Filled in on this page:" }, { k: "pairs", cells, text: cells.flat().map((c) => c.text).join("\n") }); own.extra = cells.flat().map((c) => c.text).join("\n"); }
    own.free = lineText(p.its.filter((t) => !p.gone.includes(t) && !twice.includes(t))); own.lost = lacks(letters(own.free.replace(FILL, "")), letters(seen.join("\n"))).length; own.text = seen.join("\n");
    own.why = own.read ? "This is the page as it was scanned." : an.length ? "Things are filled in or drawn on this page. This is how it was." : under || many ? "There are pictures or drawings behind the words of this page. This is how it was." : own.lost > 8 ? "Not all words of this page could be set again. This is how it was." : "";
    if (own.why) mine.push({ k: "page", i, why: own.why });
    // A sentence that goes on over the page stays whole.
    const last = parts.at(-1), at = mine.findIndex((q) => q.k !== "mark" && !q.head), first = mine[at];
    if (last?.flat && first?.flat && !ENDS.test(last.text) && (/^["'“‘(]?\p{Ll}/u.test(first.text) || (/^\p{Lo}/u.test(first.text) && /[\p{L}\p{M},،、]$/u.test(last.text)))) {
      const r = last.runs.at(-1), cut = /\p{Ll}[-\u2010\u00ad]\s*$/u.test(r.s); r.s = cut ? r.s.replace(/[-\u2010\u00ad]\s*$/, "") : r.s.trimEnd() + (cjk(last.text.slice(-1)) ? "" : " "); last.text = cut ? last.text.replace(/[-\u2010\u00ad]\s*$/, "") + first.text : last.text + " " + first.text; last.runs.push(...first.runs); mine.splice(at, 1); if (mine[0].k === "mark") mine[0].mid = true;
    }
    // Lines that were close together, as those of an address or a list, are close in the copy.
    for (let j = 1; j < mine.length; j++) { const a = mine[j - 1], b = mine[j], p1 = a.at, q = b.at; if (a.k === "p" && b.k === "p" && p1 && q && !a.note && !b.note && !a.li === !b.li && (a.li || (p1.n === 1 && q.n === 1 && !(a.text.length > 60 && b.text.length > 60))) && q.y > p1.y2 && q.y - p1.y2 < max(p1.size, q.size) * 1.75) a.close = true; }
    parts.push(...mine);
  }
  const all = info.map((p) => p.text || "").join(" "); return { parts, pages: info, rtl: isRtl(all), script: script(all), words: letters(all).reduce((n, c) => n + (cjk(c) ? 3 : 1), 0) };
}

/* ---------- The copy with large words ---------- */
let ruler; const wideOf = (t, s, bold) => { ruler ||= document.createElement("canvas").getContext("2d"); ruler.font = `${bold ? "bold " : ""}100px Arial, 'Liberation Sans', Helvetica, sans-serif`; return (ruler.measureText(t).width * s) / 100; };
/** Can this table be set in this size without breaking a word? */
const fits = (t, z, W) => { const n = t.cells[0].length, w = Array.from({ length: n }, (_, k) => max(...t.cells.map((r) => max(0, ...(plain(r[k].runs).match(cjk(r[k].text) ? /./gu : /\S+/g) || []).map((x) => wideOf(x, z, r[k].runs.some((q) => q.bold) || (t.top && r === t.cells[0]))))))), all = w.reduce((a, b) => a + b + z * 0.8 + 2, 0); return all <= W; };
/** The direction of a piece: its letters say it. Numbers alone follow the page. */
const dirOf = (t, rtl) => (isRtl(t) ? "rtl" : /\p{L}/u.test(t) ? "ltr" : rtl ? "rtl" : "ltr");
/** A part that goes in as a picture in this size, or nothing. */
const asPic = (p, z, W) => (p.k === "pic" ? p : p.k === "table" && !fits(p, z, W) ? (p.asPic ||= p.pic()) : null);
const room = (paper, z) => { const PG = SIZES[paper], foot = MG + max(14, z * 0.6); return { PG, foot, W: PG[0] - 2 * MG, H: PG[1] - MG - foot }; };
/** The pictures and tables whose letters stay small in this size: [{page, what, z}] */
export const stays = (R, z, paper) => { const { W, H } = room(paper, z); return R.parts.flatMap((p) => { const q = asPic(p, z, W), at = q?.text && place(q, z, W, H); return at && at.z < FLOOR - 0.05 ? [{ page: q.page, what: q.what, z: at.z }] : []; }); };
const today = () => new Date().toLocaleDateString(dayWay, { day: "numeric", month: "long", year: "numeric" });
/** How a picture goes on the paper so that its letters come out large. -> {w: its width, land, z: the size of its small letters then} */
function place(p, z, W, H) {
  const want = p.z ? z / p.z : 1.6, tall = p.cut.length ? 0 : p.h, k = (w, h) => min(max(want, 1), w / p.w, tall ? h / tall : 9), a = k(W, H * 0.96), b = k(H, W * 0.94); // H and W change places on a page that lies on its side
  const land = p.z > 0 && p.z * a < FLOOR && b > a * 1.12; return { land, w: p.w * (land ? b : a), z: p.z * (land ? b : a) };
}
/** used: what stands above it on its first sheet, in points. */
async function picHtml(p, at, H, used = 0) {
  const k = at.w / p.w, ys = [p.b.y, ...p.cut, p.b.y2], pc = []; let head = null, a = 0;
  if ((p.b.y2 - p.b.y) * k <= H - used) pc.push([p.b.y, p.b.y2]); else { if (p.head && ys.length > 4 && (ys[1] - ys[0]) * k < H / 4) head = [ys[0], ys[1]]; const all = H / k - 8; while (a < ys.length - 1) { const room = a ? all : all - used / k; let b = a + 1; const h0 = head && a ? head[1] - head[0] : 0; while (b + 1 < ys.length && ys[b + 1] - ys[a] + h0 < room) b++; pc.push([ys[a], ys[b], a && head]); a = b; } }
  const one = async ([y, y2], flat) => { const c = await cutout(p.pg, { ...p.b, y, y2, flat }, at.w); return `<img alt="" style="width:${(at.w / 0.75).toFixed(1)}px" src="${c.src}">`; }, l = [];
  for (const q of pc) l.push(`<div class="fig">${q[2] ? await one(q[2], true) : ""}${await one(q, pc.length > 1)}</div>`); return l.join("");
}
/** What goes along with a table that gets a sheet lying on its side: a few words that would else stand alone on a sheet, or the headings right above it. It is taken out of l. -> [the pieces, their height] */
function above(l, z, lh, W, most) {
  const bare = (s) => s.replace(/<[^>]*>/g, "").length, head = /^<h(\d)|^<p class="mark"/; let k = 0; if (!l.every((s) => /^<(p|h\d)/.test(s)) || l.reduce((a, s) => a + bare(s), 0) > 220) { k = l.length; while (k && head.test(l[k - 1])) k--; }
  const h = l.slice(k).reduce((a, s) => { const m = head.exec(s), f = z * (m?.[1] ? { 2: 1.4, 3: 1.2 }[m[1]] || 1.08 : 1); return a + Math.ceil((bare(s) * f * 0.56) / (m ? W : min(W, max(26 * z, 400)))) * f * lh + f * (m ? 1.9 : 0.8); }, 0); return h && h <= most ? [l.splice(k), h] : [[], 0];
}
/** o: {z: points, paper, name, src: the file for whole pages} -> {bytes, n, small: [what stayed small], text: all that was put on the paper} */
export async function copy(R, o, say) {
  const { z, tight = 0 } = o, { PG, foot, W, H } = room(o.paper, z), px = (v) => (v / 0.75).toFixed(2) + "px", lh = high(R.script) * (tight > 1 ? 0.94 : 1), segs = [], small = stays(R, z, o.paper), text = [], pics = [];
  const css = `body{color:#000;font:${px(z)}/${lh} Arial,sans-serif;font-kerning:none;overflow-wrap:anywhere}p,h2,h3,h4{max-width:${px(max(26 * z, 400))};margin:0 0 ${tight > 1 ? 0.5 : 0.7}em}p.c{margin-bottom:.1em}p.li.c{margin-bottom:.25em}.k{white-space:nowrap}h2,h3,h4{line-height:${max(1.25, lh * 0.84)};margin:.9em 0 .4em}h2{font-size:1.4em}h3{font-size:1.2em}h4{font-size:1.08em}[dir=rtl] :is(p,h2,h3,h4){margin-inline-end:auto}.li{padding-inline-start:1.4em;text-indent:-1.4em}.note{border-inline-start:3px solid #000;padding-inline-start:.6em}.mark{font-size:${px(max(FLOOR, z * 0.7))};border-top:1.5px solid #000;padding-top:.2em;margin:1.2em 0 .6em}.say{font-style:normal;border:1.5px solid #000;padding:.4em .6em}sup,sub{font-size:.75em;line-height:0}a{color:#000}.pair{border-bottom:1px solid #000;padding:.25em 0 .35em;margin:0 0 .35em;max-width:${px(max(26 * z, 400))};break-inside:avoid}.pair p{margin:0}.pair .v{padding-inline-start:1.2em}table{border-collapse:collapse;margin:0 0 1em;overflow-wrap:normal}td,th{border:1px solid #000;padding:.25em .4em;vertical-align:top;text-align:start;font-weight:inherit;line-height:${max(1.25, lh * 0.88)}}.r{text-align:end}.fig{break-inside:avoid;margin:0 0 .8em}img{display:block;max-width:100%}img.bx{display:inline-block;width:.95em;height:.95em;vertical-align:-.12em}.end{border-top:3px solid #000;padding-top:.6em;margin-top:1.4em;break-inside:avoid}${tight ? `.end{font-size:${px(16)};line-height:1.3;padding-top:.3em;margin-top:.6em}.end p{margin:0}` : ""}`;
  let cur = null; const add = (h, t, land) => { if (!cur || cur.land !== !!land) { const up = []; while (cur?.l.at(-1)?.startsWith('<p class="mark"')) up.unshift(cur.l.pop()); if (cur && !cur.l.length) segs.pop(); segs.push((cur = { land: !!land, l: up })); } cur.l.push(h); // the line "Page 1 of the original" goes along with what it stands over
  if (t) text.push(t); };
  for (const [k, p] of R.parts.entries()) {
    say?.((k / R.parts.length) * 0.3, "Setting the words"); const D = (t) => dirOf(t || "", R.rtl), dir = `dir="${D(p.text)}"`, say2 = (runs) => html(runs, D(p.text) === "rtl"), cell = (c) => (c?.runs?.length ? html(c.runs, D(c.text) === "rtl") : "");
    if (p.k === "mark") add(`<p class="mark" dir="ltr">${p.mid ? `Page ${p.i + 1} of the original began in the paragraph above.` : `Page ${p.i + 1} of the original`}</p>`);
    else if (p.k === "say") add(`<p class="say" dir="ltr">${esc(p.t)}</p>`);
    else if (p.k === "h") add(`<h${p.n + 1} ${dir}>${say2(p.runs)}</h${p.n + 1}>`, p.text);
    else if (p.k === "p") add(`<p ${dir} class="${[p.li && "li", p.note && "note", p.close && "c"].filter(Boolean).join(" ")}"${p.li ? ` style="margin-inline-start:${min(3, p.li - 1) * 1.1}em"` : ""}>${say2(p.runs)}</p>`, p.text);
    else if (p.k === "cells") for (const r of p.cells) add(`<p dir="${D(r[0].text)}">${cell(r[0])}</p>`, plain(r[0].runs));
    else if (p.k === "pairs") for (const r of p.cells) { const [a, b] = r; if (!a?.text && !b?.text) continue; add(`<div class="pair" ${p.rtl ? 'dir="rtl"' : ""}>${a?.text ? `<p dir="${D(a.text)}"${a.cs > 1 ? "" : ' class="w"'}>${cell(a)}</p>` : ""}${b?.text ? `<p dir="${D(b.text)}" class="v">${cell(b)}</p>` : ""}</div>`, [a, b].filter((c) => c?.text).map((c) => plain(c.runs)).join("\n")); }
    else if (p.k === "table" && fits(p, z, W)) { const row = (r, t) => `<tr>${r.map((c) => `<${t} dir="${D(c.text)}"${c.align === "right" ? ' class="r"' : ""}>${cell(c)}</${t}>`).join("")}</tr>`; add(`<table${p.rtl ? ' dir="rtl"' : ""}>${p.top ? `<thead style="font-weight:bold">${row(p.cells[0], "th")}</thead>` : ""}<tbody>${p.cells.slice(p.top ? 1 : 0).map((r) => row(r, "td")).join("")}</tbody></table>`, p.text); }
    else if (p.k === "page") { segs.push({ page: p.i, why: p.why }); cur = null; if (R.pages.find((q) => q.i === p.i).needs) small.push({ page: p.i, what: "page" }); }
    else { const q = asPic(p, z, W), at = place(q, z, W, H), Hh = at.land ? W : H, [lead, used] = at.land && cur && !cur.land ? above(cur.l, z, lh, H, q.cut.length ? Hh * 0.55 : Hh * 0.97 - (q.h * at.w) / q.w) : [[], 0]; add(await picHtml(q, at, Hh * 0.97, used), "", at.land); cur.l.unshift(...lead); pics.push(q.text); }
  }
  const end = `This is a copy in large letters. The original counts.`, from = (t) => `Made from ${t} on ${today()}.`, tail = segs.at(-1)?.page != null; if (!tail) add(`<div class="end" dir="ltr"><p><b>${end}</b></p><p>${from(`<bdi>${esc(o.name)}</bdi>`)}</p></div>`); // after a whole page they stand below it, not alone on a sheet
  if (tight && !tail && segs.length > 1 && segs.at(-2).land && !segs.at(-1).land) segs.at(-2).l.push(...segs.pop().l); // a line or two after a table that lies on its side
  const doc = await newDoc(stem(o.name)), src = segs.some((s) => s.page != null) && (await openLib(o.src)); let done = 0;
  for (const s of segs) { const p = (q, t) => say?.(0.3 + (0.6 * (done + q)) / segs.length, t || "Setting the words"); if (s.page != null) await cuts(doc, src, [s.page], { n: 1, paper: o.paper, why: s.why, tail: tail && s === segs.at(-1) && [end, from([...o.name].length > 34 ? [...o.name].slice(0, 24).join("") + "…" + [...o.name].slice(-8).join("") : o.name)] }); else await addHtml(doc, `<div${R.rtl ? ' dir="rtl"' : ""}>${s.l.join("")}</div>`, { size: s.land ? [PG[1], PG[0]] : PG, margin: [MG, MG, foot, MG], css, progress: p }); done++; }
  await finish(doc); await count(doc, max(16, z * 0.8)); say?.(0.95, "Saving"); return { bytes: await savePdf(doc), n: doc.getPageCount(), small, text: text.join("\n"), pics: pics.join("\n") };
}
const cutPages = new WeakSet(); // these have their number in the line above the page
/** "Page 2 of 5" at the foot of every sheet. */
async function count(doc, s) { const l = doc.getPages(); for (const [i, p] of l.entries()) { const t = `Page ${i + 1} of ${l.length}`; if (cutPages.has(p)) { await drawLine(doc, p, t, { x: p.getWidth() - 26 - (await measure(doc, t, { size: 14 })), y: p.getHeight() - 21, size: 14 }); continue; } await drawLine(doc, p, t, { x: (p.getWidth() - (await measure(doc, t, { size: s }))) / 2, y: 26, size: s }); } }

/* ---------- Only make the page larger ---------- */
/** How a page is cut into n parts that repeat a strip. A cut from top to bottom goes through the lines, so it has a wider strip and has to be worth it. */
export function grid(w, h, n, paper, low = 26) {
  const [a, b] = SIZES[paper], m = 26, top = 30, Y = 30; let best;
  for (const [W, H] of [[a, b], [b, a]]) for (let C = 1; C <= n; C++) { if (n % C) continue; const Q = n / C, iw = W - 2 * m, ih = H - top - low, X = min(90, iw * 0.2), k = min((C * (iw - X) + X) / w, (Q * (ih - Y) + Y) / h), good = k * (C > 1 ? 0.8 : 1); if (!best || good > best.good * 1.01) best = { good, W, H, C, Q, k, m, top, low, X, Y, pw: min(iw, (w * k + (C - 1) * X) / C), ph: min(ih, (h * k + (Q - 1) * Y) / Q) }; }
  return best;
}
const WHERE = (g, r, c) => [g.Q > 1 && (r ? (r === g.Q - 1 ? "bottom" : "middle") : "top"), g.C > 1 && (c ? (c === g.C - 1 ? "right" : "middle") : "left")].filter(Boolean).join(" ") + (g.C * g.Q === 4 && (g.C === 1 || g.Q === 1) ? `, part ${r + c + 1} of 4` : "");
/** The part of a page that is not white at its edges, a little air left round it: {x, y, w, h} from the top left corner. */
async function filled(pg) {
  const c = await render(pg, { scale: 1 }), W = c.width, H = c.height, d = c.getContext("2d").getImageData(0, 0, W, H).data, v = pg.getViewport({ scale: 1 }); c.width = c.height = 0; let a = W, b = H, e = -1, f = -1;
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i += 4) if (d[i] + d[i + 1] + d[i + 2] < 750) { if (x < a) a = x; if (x > e) e = x; if (y < b) b = y; if (y > f) f = y; }
  if (e < 0) return { x: 0, y: 0, w: v.width, h: v.height }; const k = v.width / W, x = max(0, a * k - 9), y = max(0, b * k - 9); return { x, y, w: max(120, min(v.width, e * k + 10) - x), h: max(120, min(v.height, f * k + 10) - y) };
}
/** Adds the pages ix of src to doc, each on n sheets. The page is kept as it was made, so letters stay sharp. */
export async function cuts(doc, src, ix, { n, paper, why, rtl, say, boxes, tail }) {
  const P = await L.lib(), fs = await asForms(doc, src, ix); let k = 0;
  for (const [j, f] of fs.entries()) {
    const z = boxes?.[j] || { x: 0, y: 0, w: f.w, h: f.h }, g = grid(z.w, z.h, n, paper, tail ? 68 : 26); say?.(0.1 + (0.8 * j) / fs.length, `Page ${j + 1} of ${fs.length}`); k = g.k;
    for (let r = 0; r < g.Q; r++) for (let q = 0; q < g.C; q++) {
      const c = rtl ? g.C - 1 - q : q, pg = doc.addPage([g.W, g.H]), x = (g.W - g.pw) / 2, y = g.H - g.top - g.ph; cutPages.add(pg); pg.pushOperators(P.pushGraphicsState(), P.rectangle(x, y, g.pw, g.ph), P.clip(), P.endPath());
      paint(pg, f, [g.k, 0, 0, g.k, x - c * (g.pw - g.X) - z.x * g.k, y + g.ph + r * (g.ph - g.Y) - (f.h - z.y) * g.k]); pg.pushOperators(P.popGraphicsState()); pg.drawRectangle({ x, y, width: g.pw, height: g.ph, borderWidth: 0.75, borderColor: P.rgb(0, 0, 0) });
      await drawLine(doc, pg, `Page ${ix[j] + 1} of the original${n > 1 ? ", " + WHERE(g, r, c) : ""}${why ? ". " + why : ""}`, { x: g.m, y: g.H - 21, size: why ? 11.5 : 14 });
      if (tail) for (const [i, t] of tail.entries()) await drawLine(doc, pg, t, { x: g.m, y: 44 - i * 21, size: 16, bold: !i });
    }
  }
  return k;
}
export async function larger(src, ix, o, say) { const doc = await newDoc(stem(o.name)), s = await openLib(src), k = await cuts(doc, s, ix, { ...o, say }); await count(doc, 16); return { bytes: await savePdf(doc), n: doc.getPageCount(), k }; }

/* ---------- Reading the saved file again ---------- */
/** -> {lost: [{t, page}] numbers that are not in the copy, words, nums: how many were looked for, marks: [{i, p, y}] where each old page starts} */
export async function check(R, C) {
  const d = await openJs(C.bytes), got = [], marks = [], big = []; let tall = 0, lastRows = 0;
  try { for (let n = 1; n <= d.numPages; n++) { const pg = await d.getPage(n), r = await items(pg, { all: true }), its = r.items.filter((t) => t.y < r.h - 45); tall = max(tall, ...its.map((t) => t.size)); const rw = rows(its); if (C.small.some((s) => s.what !== "page") && (await drawn(pg)).pics.some((q) => q.x2 - q.x > r.w * 0.5 && q.y2 - q.y > 60)) big.push(n - 1); lastRows = big.at(-1) === n - 1 ? 99 : rw.length; for (const q of rw) { const m = /^Page (\d+) of the original/.exec(q.segs[0].text); if (m) marks.push({ i: +m[1] - 1, p: n - 1, y: q.y / r.h }); } got.push(lineText(its)); pg.cleanup(); } } finally { d.loadingTask.destroy(); }
  // What stands in a picture is seen on the paper, but is no text there.
  const have = bag(numbers(got.join("\n") + "\n" + C.pics)), lost = []; let nums = 0, words = 0;
  for (const p of R.pages) {
    if (p.needs) continue; const more = "\n" + (p.extra || ""), kept = numbers(p.text + more); words += (p.free.match(/[\p{L}\p{M}]+/gu) || []).length; if (!p.read) nums += kept.length; // what was read from a picture proves nothing
    for (const t of lacks(numbers(p.free), numbers(p.text))) lost.push({ t, page: p.i }); for (const t of kept) { const n = have.get(t) || 0; if (n) have.set(t, n - 1); else lost.push({ t, page: p.i }); }
  }
  const a = letters(C.text), b = letters(got.join("")); const from = (i) => marks.find((m) => m.i === i)?.p ?? 0, tiny = [...new Set(C.small.filter((s) => s.what !== "page").flatMap((s) => { const next = marks.find((m) => m.i > s.page)?.p ?? 1e9; return big.filter((n) => n >= from(s.page) && n <= next); }))];
  return { lost, nums, words, marks, tall, lastRows, tiny, letters: lacks(a, b).length };
}
/** One page with all three sizes, to try. */
export async function trySheet(t, z, paper) {
  const doc = await newDoc("Which letters are large enough?"), px = (v) => (v / 0.75).toFixed(1) + "px";
  await addHtml(doc, `<h2>Which letters are easy to read?</h2>${z.map((s, i) => `<p class="n">${i + 1}. ${NAMES[i]}</p><p dir="auto" style="font-size:${px(s)};line-height:${high(script(t))}">${html([{ s: t }], isRtl(t))}</p>`).join("")}<p class="n">Say the number of the one you like best.</p>`, { size: SIZES[paper], margin: MG, css: `body{font:${px(16)}/1.5 Arial,sans-serif;color:#000}h2{font-size:${px(24)};margin:0 0 1em}p{margin:0 0 1.2em}.k{white-space:nowrap}.n{font-size:${px(18)};font-weight:bold;margin:1.2em 0 .3em}` });
  await finish(doc); return savePdf(doc);
}
/** A picture as a PDF of one page, the right way up. */
async function picPdf(b, name) {
  try { const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), im = await embedPic(d, b), t = jpegTurn(b), w = t >= 5 ? im.height : im.width, h = t >= 5 ? im.width : im.height, k = 842 / max(w, h), pg = d.addPage([w * k, h * k]); pg.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(t, 0, 0, w * k, h * k)), P.drawObject(pg.node.newXObject("Im", im.ref)), P.popGraphicsState()); return await savePdf(d); } catch { throw new UserError(`This browser cannot read “${name}”. Try a JPG or PNG copy of it.`); }
}

/* ---------- The page ---------- */
const list = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : String(l[0])), onPages = (l) => { const u = [...new Set(l)].sort((a, b) => a - b).map((i) => i + 1); return `${u.length > 1 ? "pages" : "page"} ${u.length > 12 ? u.slice(0, 12).join(", ") + ` and ${num(u.length - 12)} more` : list(u)}`; };
function mount(root) {
  let f = null, src = null, d = null, me = 0, ix = [], R = null, z = 1, way = "words", parts = 2, last = null, told = 0, sample = "", only = null, form = false, busyJob = null; const made = new Map();
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), small = paperHere();
  // A second tap that was meant for the step before must not answer the next one.
  const turn = () => { told = performance.now(); }, safe = (fn) => (e) => { if (performance.now() - told < 700 || e?.detail > 1) return; fn(e); };
  const ask = el("section.step.lgp-ask", { hidden: true }), ans = el("section.step.lgp", { hidden: true }), why = el("div.lgp-why"), q = el("h2", { id: "lgp-q" }, "How large?"), stay = el("div"), price = el("p.lgp-price", { role: "status" }), cards = el("div.lgp-cards", { role: "radiogroup", "aria-labelledby": "lgp-q" });
  const paper = choice("Paper", PAPER, small, () => { made.clear(); fresh(); }), other = button("", safe(() => { way = way === "words" ? "page" : "words"; only = null; fresh(); (cards.querySelector("input:checked") || other).focus(); }), ".ghost"), tryB = button("Print one page to try", safe(() => tryIt()), ".ghost");
  const rg = el("input", { type: "text", autocomplete: "off", inputmode: "text" }), bad = el("p.bad", { role: "alert", hidden: true }), rgF = field("Pages", rg, "Example: 1-3, 7"), rgB = button("Use these pages", safe(() => choosePages()), ".ghost"), more = el("details.plus", {}, el("summary", {}, "Only some pages"), rgF, bad, el("p.acts", {}, rgB)), hint = el("p.small"), see = el("div.lgp-see", { hidden: true });
  put(ans, why, q, cards, stay, price, hint, el("p.acts", {}, tryB, other), el("div.lgp-paper", {}, el("h3", {}, "Paper in the printer"), paper.box), more, see);
  const go = button("Make the large copy", safe(() => finishIt()), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box);
  const sh = shell(root, { accept: ".pdf,image/*,.heic,.heif", label: "Choose a PDF or a photo", onfile: (x) => open(x) }); sh.plate.append(ask, ans, bar); root.append(res);
  /** The pages the chosen way is about: all, or only the one with the small table. */
  const mineIx = () => (way === "page" && only) || ix, key = () => keyOf(way === "words" ? z : parts); trackLate(res, ans, () => f?.id + key());
  const clear = () => { made.clear(); R = null; only = null; last = null; res.hidden = true; res.replaceChildren(); ask.hidden = ans.hidden = true; see.replaceChildren(); see.hidden = true; watch?.disconnect(); };

  async function open(x) {
    const my = ++me; clear(); f = x; src = null; way = "words"; z = 1; parts = 2; sample = ""; rg.value = ""; bad.hidden = true; more.open = false; d?.loadingTask.destroy(); d = null; go.hidden = true; bar.hidden = false;
    const ok = await job(m, null, async (say) => { say(0.05, "Opening the file"); const b = x.pdf ? x.bytes : await picPdf(x.bytes, x.name), y = await openJs(b); if (my !== me) { y.loadingTask.destroy(); return; } src = b; d = y; return true; }); if (!ok || my !== me) return;
    ix = Array.from({ length: d.numPages }, (_, i) => i); more.hidden = d.numPages < 2; rgF.querySelector("small").textContent = `The file has ${num(d.numPages)} pages. Example: 1-3, 7`;
    if (d.numPages > MANY) return askPages(); await start();
  }
  /** A long file: which pages first, because every one of them becomes two or three. */
  function askPages() {
    const i = el("input", { type: "text", autocomplete: "off", placeholder: `All ${num(d.numPages)}` }), no = el("p.bad", { role: "alert", hidden: true });
    const use = safe(() => { try { const l = [...new Set(pages(i.value, d.numPages))]; if (!l.length) throw new UserError("Choose at least one page."); ix = l; rg.value = i.value; ask.hidden = true; start(); } catch (e) { no.textContent = e.message; no.hidden = false; i.focus(); } });
    put(ask, el("h2", { tabindex: "-1" }, "Which pages?"), el("p", {}, `This file has ${num(d.numPages)} pages. In large letters they can become ${num(round(d.numPages * 2.5))} or more.`), field("Pages", i, "Example: 1-5, 8. Leave it empty for all."), no, el("p.acts", {}, button("Go on", use, ""))); i.addEventListener("keydown", (e) => { if (e.key === "Enter") { e.preventDefault(); use(); } }); show(ask);
  }
  const show = (n) => { n.hidden = false; bar.hidden = true; turn(); const h = n.querySelector("h2"); h.tabIndex = -1; h.focus({ preventScroll: true }); if (h.getBoundingClientRect().top > innerHeight * 0.7 || h.getBoundingClientRect().top < 0) h.scrollIntoView({ block: "start" }); };
  function choosePages() { try { const l = [...new Set(pages(rg.value, d.numPages))]; if (!l.length) throw new UserError("Choose at least one page."); bad.hidden = true; if (l.join() === ix.join()) return; ix = l; const w = way; clear(); start(null, w); } catch (e) { bad.textContent = e.message; bad.hidden = false; rg.focus(); } }

  async function start(langs, keep) {
    const my = me; go.hidden = true; ans.hidden = true; bar.hidden = false; const r = await job(m, null, (say) => read(d, ix, langs, (p, t) => say(max(0.03, p), t)), { acts: [button("Read the file again", () => start(langs, keep))] }); if (!r || my !== me) return;
    const open = r.pages.filter((p) => p.needs); if (open.length && !langs) return askScan(r, open); ready(r, keep);
  }
  /** Pages that are only a picture. */
  function askScan(r, l) {
    const all = l.length === r.pages.length, one = l.length === 1, lang = el("select", { onchange: () => keepLang(lang.value) }, choices(langOptions(), l.some((p) => p.old) && !/hin/.test(langOptions()[0]?.[0] || "") ? "hin+eng" : undefined));
    put(ask, el("h2", { tabindex: "-1" }, all && one ? "This is a picture. Read the words first?" : `${onPages(l.map((p) => p.i)).replace(/^p/, "P")} ${one ? "is a picture" : "are pictures"}. Read the words first?`), el("p", {}, l.some((p) => p.old) ? "The letters of this file use an old kind of font, so the words must be read from the picture of the page." : "The words in a picture cannot be made larger one by one until they are read. This happens on your device."),
      field("Language of the words", lang), el("p.small", {}, "Reading makes mistakes. Compare names and numbers with the page, which is put in the copy too."), el("p.acts", {}, button("Read the words", safe(() => { ask.hidden = true; keepLang(lang.value); start(lang.value); }), ""), button(all ? "Only make the page larger" : "Leave it as a picture", safe(() => { ask.hidden = true; ready(r, all ? "page" : "words"); }), ".ghost"))); show(ask);
  }
  /** Everything is read: which way fits this file, and how many pages it makes. */
  function ready(r, keep) {
    R = r; const forms = r.pages.filter((p) => p.form), few = r.words < 120 && r.words < 80 * r.pages.length, empty = !r.words; form = forms.length > 0; way = keep || (form || few ? "page" : "words"); if (empty) way = "page";
    const t = r.parts.filter((p) => p.k === "p" && p.text.length > 14 && !p.head), s = (t.find((p) => p.text.length > 40) || t[0] || r.parts.find((p) => p.text))?.text || "Please keep this letter."; sample = (form && r.pages.find((p) => p.spot?.text)?.spot.text) || s.replace(BOX, (m, x) => (x === "x" ? "Yes," : "")).trim(); R.few = few; R.none = empty; other.hidden = empty; fresh(true);
  }
  const Cap = (l) => onPages(l.map((p) => p.i)).replace(/^p/, "P");
  /** What the person should know about this file before choosing. */
  function tell() {
    const w = way === "words", forms = R.pages.filter((p) => p.form), scans = R.pages.filter((p) => p.read), none = R.pages.filter((p) => p.needs), one = R.pages.length === 1, note = (t) => el("p.lgp-note", {}, t);
    put(why, w && scans.length > 0 && note(`${one ? "The words" : `The words on ${onPages(scans.map((p) => p.i))}`} were read from a picture. There can be mistakes. Compare names and numbers with the old page.`),
      only ? note(`Only ${onPages(only)} of the file ${only.length > 1 ? "are" : "is"} made larger here.`) : form ? note(w ? `${one ? "This looks" : `${Cap(forms)} ${forms.length > 1 ? "look" : "looks"}`} like a form. What is filled in comes along, but lines to write on do not.` : one ? "This looks like a form. Making the page larger keeps its lines and boxes." : `${Cap(forms)} ${forms.length > 1 ? "look" : "looks"} like a form. Making the pages larger keeps the lines and boxes.`) : !w && R.few && note(R.none ? "No words were found to set again. The page can still be made larger as it is." : "There are few words here. Making the page larger keeps what is drawn."),
      w && none.length > 0 && note(`${Cap(none)} ${none.length > 1 ? "go" : "goes"} in as a picture, and the words there stay small.`));
  }
  /** The button that makes only the pages with a small table larger, where that helps. */
  function instead(l) { const on = [...new Set(l.map((s) => s.page))], p = (i) => R.pages.find((q) => q.i === i), got = [], helps = on.every((i) => { const b = p(i).box, m = min(...l.filter((s) => s.page === i).map((s) => s.z)), was = min(...R.parts.flatMap((q) => { const c = q.k === "pic" ? q : q.asPic; return c && c.page === i && c.z ? [c.z] : []; })); const n = grid(b.w, b.h, 4, paper.value).k * was; got.push(n); return n > m * 1.1; });
    return helps && el("p.acts", {}, button(`${on.length > 1 ? "Make those pages" : "Make that page"} larger instead, about ${Math.round(min(...got))} pt`, safe(() => { only = on.length < ix.length ? on : null; way = "page"; parts = 4; fresh(); ans.scrollIntoView({ block: "start" }); cards.querySelector("input:checked")?.focus({ preventScroll: true }); }), ".ghost")); }
  function warnSmall() {
    if (way !== "words") return put(stay); const l = pts(R.script).map((p) => stays(R, p, paper.value)), now = l[z]; if (!now.length) return put(stay);
    put(stay, [...new Set(now.map((s) => s.what))].map((t) => { const m = now.filter((s) => s.what === t), pp = [...new Set(m.map((s) => s.page))], every = l.every((q) => pp.every((i) => q.some((s) => s.page === i && s.what === t))); return el("p.lgp-note", {}, `The ${m.length > 1 ? t + "s" : t} on ${onPages(pp)} ${m.length > 1 ? "stay" : "stays"} small, about ${max(1, Math.floor(min(...m.map((s) => s.z))))} pt, in ${every ? "all three sizes" : "this size"}.`); }), instead(now));
  }
  /** A piece of the page as large as it will be on the paper. */
  async function bit(v, at) {
    const p = R.pages.find((q) => q.i === mineIx()[0]), t = p.spot; if (!t) return at.remove(); const k = (grid(p.box.w, p.box.h, v, paper.value).k * 4) / 3, dp = min(3, devicePixelRatio || 1), W = at.clientWidth - 24, H = t.size * 2.1 * k, s = k * dp, x = max(0, R.rtl ? t.x2 + 4 - W / k : t.x - 4), y = max(0, t.y - t.size * 1.4), c = el("canvas"); if (W < 40) return;
    c.width = round(W * dp); c.height = round(H * dp); c.style.cssText = `display:block;width:${W}px;height:${H}px`; try { await p.pg.render({ canvas: c, canvasContext: c.getContext("2d"), viewport: p.pg.getViewport({ scale: s, offsetX: -x * s, offsetY: -y * s }), background: "#fff" }).promise; at.replaceChildren(c); } catch { at.remove(); }
  }
  /** The cards for the way that is chosen, and the count for them. */
  function fresh(first) {
    if (!R) return; const w = way === "words"; tell(); warnSmall(); other.hidden = R.none; other.textContent = w ? "Only make the page larger" : "Set the words large instead"; tryB.hidden = !w; hint.textContent = w ? "A screen is not true to size. Hold a sheet of paper beside it, or print one page to try." : "White edges are left out, and each part shows a strip of the next one again. Nothing is lost at the cut.";
    const opts = w ? pts(R.script).map((p, i) => [i, `${NAMES[i]}, ${p} pt`]) : [2, 4].map((n) => [n, `${times(n)} times as large, ${n} sheets${mineIx().length > 1 ? " for each page" : ""}`]), on = w ? z : parts, short = [...sample].length > 56 ? [...sample].slice(0, 56).join("").replace(cjk(sample) ? /$^/ : /\s+\S*$/, "") + "…" : sample;
    put(cards, opts.map(([v, t]) => { const i = el("input", { type: "radio", name: "lgp", value: String(v), checked: v === on, onchange: () => { if (w) z = v; else parts = v; turnTo(); } }), n = el("span.lgp-n"), c = el("label.lgp-card", {}, i, el("span.lgp-name", {}, el("b", {}, t), n), w ? el("span.lgp-say", { dir: "auto", "aria-hidden": "true", style: { fontSize: pts(R.script)[v] + "pt", lineHeight: String(high(R.script) * 0.9) } }) : [el("span.lgp-more", {}, bigger(v)), el("span.lgp-say", { "aria-hidden": "true" })]); if (w) c.lastChild.innerHTML = html([{ s: short }], isRtl(short)); c.v = v; c.n = n; return c; }));
    ans.hidden = false; go.hidden = bar.hidden = false; if (!w) for (const c of cards.children) bit(c.v, c.lastChild); if (first === true) { turn(); if (matchMedia("(max-width:760px)").matches) ans.scrollIntoView({ block: "start" }); } turnTo();
  }
  const grows = (n) => { const p = R.pages.find((q) => q.i === mineIx()[0]); return grid(p.box.w, p.box.h, n, paper.value).k; }, times = (n) => grows(n).toFixed(1);
  function bigger(n) { const p = R.pages.find((q) => q.i === mineIx()[0]), z = smallest(p.its); return z ? `Letters of ${round(z)} pt become ${round(z * grows(n))} pt.` : ""; }
  const name = (n) => { const a = mineIx().length, who = only ? onPages(only).replace(/^p/, "P") : `Your ${a === 1 ? "page" : `${num(a)} pages`}`; return n === a ? `${who} ${a === 1 ? "stays one page" : `stay ${num(a)}`}.` : `${who} ${a === 1 ? "becomes" : "become"} ${a === 1 ? plural(n, "page") : num(n)}.`; };
  const keyOf = (v) => [way, v, paper.value, mineIx().join()].join("|");
  function counts() { for (const c of cards.children) { const x = made.get(keyOf(c.v)); c.n.textContent = x ? plural(x.n, "page") : way === "page" && mineIx().length > 1 ? plural(mineIx().length * c.v, "page") : ""; if (way === "page" && mineIx().length === 1) c.n.textContent = ""; } const x = made.get(key()), n = x ? x.n : way === "page" ? mineIx().length * parts : 0; price.textContent = n ? name(n) : "Counting the pages…"; go.textContent = "Make the large copy" + (n ? `, ${plural(n, "page")}` : ""); }
  async function build(v, say) {
    const k = keyOf(v), had = made.get(k); if (had) return had; const w = way, now = R, l = mineIx(), o = { paper: paper.value, name: f.name, src };
    const at = pts(now.script)[v]; let x = w === "words" ? await copy(now, { ...o, z: at }, say) : await larger(src, l, { ...o, n: v, rtl: now.rtl, boxes: l.map((i) => now.pages.find((q) => q.i === i).box) }, say); if (now !== R) return null; if (w === "words") { say?.(0.97, "Counting the words and numbers"); x.check = await check(now, x); // A last sheet with a line or two is saved by setting the end closer.
      for (let t = 1; t < 3 && x.n > 1 && x.check.lastRows < 6; t++) { const y = await copy(now, { ...o, z: at, tight: t }, say); if (now !== R) return null; if (y.n < x.n) { y.check = await check(now, y); x = y; break; } } } if (now !== R) return null; made.set(k, x); return x;
  }
  /** Makes the chosen copy at once: only so is the number of pages true. The other sizes follow for short files. */
  async function turnTo() {
    counts(); const my = me, k = key(), mine = (busyJob = {}); if (!made.has(k)) { const r = await job(m, null, (say) => build(way === "words" ? z : parts, (p, t) => { if (busyJob !== mine) throw Object.assign(new DOMException("", "AbortError"), { old: true }); say(p, t); }), { acts: [button("Count again", () => turnTo())] }).catch(() => null); if (busyJob !== mine) return; if (!r || my !== me) { if (my === me) price.textContent = ""; return; } }
    if (busyJob !== mine || my !== me) return; counts(); look(made.get(k)); if (way !== "words" || ix.length > 8) return;
    for (const v of [0, 1, 2]) { if (made.has(keyOf(v))) continue; await new Promise((r) => setTimeout(r, 60)); if (busyJob !== mine || my !== me) return; try { await build(v, () => { if (busyJob !== mine) throw new DOMException("", "AbortError"); }); } catch { return; } if (busyJob !== mine) return; counts(); }
  }

  /* ---------- The old page and the new one ---------- */
  let watch = null, sync = 0; const docs = new Set();
  async function look(x) {
    if (last === x) return; last = x; watch?.disconnect(); for (const y of docs) y.loadingTask.destroy(); docs.clear(); const two = matchMedia("(min-width:900px)").matches, nd = await openJs(x.bytes); docs.add(nd); if (last !== x) return;
    const pane = (t, doc, l, label) => { const box = el("div.lgp-pane", { tabindex: "0", role: "group", "aria-label": label }), ps = l.map((i, j) => { const c = el("div.lgp-pg", { role: "img", "aria-label": `${t === "Old" ? "Old page" : "New page"} ${(t === "Old" ? i : j) + 1}` }); c.i = i; c.doc = doc; if (t === "New" && x.check?.tiny.includes(i)) c.append(el("span.lgp-tag", {}, "Small letters here")); return c; }); box.append(...ps); return { box, ps, n: el("div.lgp-side", {}, el("h3", {}, label), box) }; };
    const all = Array.from({ length: nd.numPages }, (_, i) => i), N = pane("New", nd, two ? all : [...new Set([0, ...(x.check?.tiny || []).slice(0, 1)])], two ? "The large copy" : "First page of the large copy"), L1 = mineIx(), O = two && pane("Old", d, L1, "Your page"); see.classList.toggle("lgp-two", two); put(see, O && O.n, N.n); see.hidden = false;
    watch = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting && !e.target.done) { e.target.done = true; draw(e.target); } }, { rootMargin: "400px" });
    for (const p of [N, O]) if (p) for (const c of p.ps) { const g = await p.box && (await c.doc.getPage(c.i + 1).catch(() => null)); if (last !== x || !g) return; const v = g.getViewport({ scale: 1 }); c.style.aspectRatio = `${v.width}/${v.height}`; watch.observe(c); }
    if (!two) return; const top = (P, j, y = 0) => { const c = P.ps[min(j, P.ps.length - 1)]; return c.offsetTop + y * c.offsetHeight; };
    // Both sides move together, from the start of one old page to the start of the next.
    const at = way === "page" ? L1.map((_, j) => [top(O, j), top(N, j * parts)]) : ix.map((i, j) => { const k = x.check.marks.find((q) => q.i === i); return j ? k && [top(O, j), top(N, k.p, max(0, k.y - 0.05))] : [0, 0]; }).filter(Boolean), ends = () => [O.box.scrollHeight - O.box.clientHeight, N.box.scrollHeight - N.box.clientHeight];
    const move = (from, to, a, b) => { from.addEventListener("scroll", () => { if (performance.now() < sync && move.by !== from) return; move.by = from; sync = performance.now() + 120; const e = ends(), l = [...at.filter((p) => p[0] < e[0] && p[1] < e[1]), e], y = from.scrollTop; let k = 1; while (k < l.length - 1 && l[k][a] < y) k++; const p = l[k - 1], q = l[k], r = q[a] > p[a] ? min(1, max(0, (y - p[a]) / (q[a] - p[a]))) : 0; to.scrollTop = p[b] + r * (q[b] - p[b]); }, { passive: true }); }; move(O.box, N.box, 0, 1); move(N.box, O.box, 1, 0);
  }
  async function draw(c) { try { const g = await c.doc.getPage(c.i + 1), v = g.getViewport({ scale: 1 }), s = (max(200, c.clientWidth) * min(2, devicePixelRatio || 1)) / v.width, cv = el("canvas"); cv.width = round(v.width * s); cv.height = round(v.height * s); await g.render({ canvas: cv, canvasContext: cv.getContext("2d"), viewport: g.getViewport({ scale: s }), background: "#fff" }).promise; c.querySelector("canvas")?.remove(); c.prepend(cv); } catch (e) { c.done = false; if (c.isConnected) console.warn(e); } }

  async function tryIt() { const r = await job(m, tryB, async (say) => { say(0.4, "Making the page to try"); return trySheet([...sample].slice(0, 110).join("").replace(cjk(sample) || sample.length < 110 ? /$^/ : /\s+\S*$/, ""), pts(R.script), paper.value); }); if (!r) return; res.used = res.sig(); results(res, [out("letters-to-try.pdf", r)], { name: "one page to try", note: "Print it at 100%, not Fit. Ask which letters are easy to read, then choose that size above." }); }
  async function finishIt() {
    const w = way, v = w === "words" ? z : parts; if (!R) return; const mine = (busyJob = {}); go.disabled = true; const x = await job(m, go, (say) => build(v, say)); if (busyJob !== mine && !x) return; if (!x) return; counts(); look(x); res.used = res.sig();
    const o = [out(`${stem(f.name)}-${w === "words" ? "large-print" : "larger-pages"}.pdf`, x.bytes)]; if (w === "page") { results(res, o, { did: "Made the pages larger", note: `${name(x.n)} Print at 100%, not Fit. Nothing was set again, so every line and box is there.` }); return paperFirst(o[0]); }
    const c = x.check, lost = [...new Map(c.lost.map((l) => [l.t + l.page, l])).values()], warn = lost.length ? "Look at this first" : c.letters > 8 ? "Look at this first" : undefined, pg = (k) => R.pages.filter(k).map((p) => p.i), tiny = x.small.filter((s) => s.what !== "page"), left = pg((p) => p.needs), forms = pg((p) => p.lines && !p.read), scans = pg((p) => p.read), whole = pg((p) => p.why && !p.read), clear = pg((p) => !p.read && !p.needs), all = clear.length === R.pages.length;
    const says = [lost.length > 0 && el("p.bad", {}, `${lost.length === 1 ? "This number is" : "These numbers are"} not in the copy: ${lost.slice(0, 20).map((l) => l.t).join("; ")}${lost.length > 20 ? ` and ${num(lost.length - 20)} more` : ""}. See ${onPages(lost.map((l) => l.page))} of the old file.`), !lost.length && c.letters > 8 && el("p.bad", {}, "Some words may be missing in the copy. Compare it with the old file before you print."),
      scans.length > 0 && el("p.lgp-note", {}, `The words on ${onPages(scans)} were read from a picture. Compare the names and numbers with the old page, which follows them.`), el("p", {}, `${name(x.n)}${all && !warn ? " The words are the same. The look is not." : ""} Print at 100%, not Fit.`),
      !lost.length && c.nums > 0 && el("p", {}, `${plural(c.nums, "number")} ${all ? "counted in the old file" : `on ${onPages(clear)} ${c.nums === 1 ? "was" : "were"} counted`}. ${c.nums === 1 ? "It is" : "All of them are"} in the copy.`), ...[...new Set(tiny.map((s) => s.what))].map((t) => { const l = tiny.filter((s) => s.what === t); return el("p.lgp-note", {}, `The ${t} on ${onPages(l.map((s) => s.page))} is still small. Its small letters are ${Math.floor(min(...l.map((s) => s.z)))} pt.`); }), tiny.length > 0 && instead(tiny), left.length > 0 && el("p.lgp-note", {}, `The words on ${onPages(left)} were not read. ${left.length > 1 ? "These pages are" : "This page is"} in the copy as ${left.length > 1 ? "pictures" : "a picture"}, and still small.`),
      forms.length > 0 && el("p.lgp-note", {}, `Lines to write on and boxes to tick on ${onPages(forms)} are not in the large words. Use “Only make the page larger” for a form.`), whole.length > 0 && el("p", {}, `Drawings, marks or things filled in on ${onPages(whole)} cannot be set again. The old page follows its words.`)];
    results(res, o, { did: "Made a large print copy", warn, html: el("div.lgp-told", {}, says.filter(Boolean)) }); paperFirst(o[0]);
  }
  /** This ends on paper: Print stands beside Download, and the links to other tools are left out. */
  function paperFirst(o) {
    res.querySelector(".next")?.remove(); const dl = [...res.querySelectorAll(".acts .btn")].find((b) => b.textContent === "Download"), hand = navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent)), no = () => toast("No print window opened. Download the file and print it from there.");
    const pr = button("Print", () => {
      const u = (o.url ||= URL.createObjectURL(o.blob)); if (hand) { if (!window.open(u, "_blank")) no(); return; } document.querySelector(".lgp-print")?.remove(); const fr = el("iframe.lgp-print", { src: u, title: "Large copy to print", tabindex: "-1" });
      fr.onload = () => setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { no(); } }, 300); document.body.append(fr);
    }, ""); dl?.after(pr); if (dl) lead(res, pr);
  }
  return sh.dz;
}
export default { "large-print": { mount } };
