// "Large print copy": the words of a PDF set again in 16, 20 or 26 points on black and white pages, or each page cut into larger parts. Look: large.css.
// The order of the words comes from book() of the reading view, the paper from html2pdf.js. read() makes the parts, copy() and cuts() the PDFs, check() reads the saved file again and counts.
import { L, el, esc, openJs, openLib, drawn, render, items, rows, embedPic, drawLine, measure, savePdf, out, stem, plural, size, pages, langOptions, choices, cjk, isRtl, UserError } from "./core.js";
import { results, trackLate, field, meter } from "./ui.js";
import { shell, button, choice, job, put, keepLang } from "./kit.js";
import { book } from "./reflow.js";
import { newDoc, addHtml, finish, SIZES, jpegTurn, turnMatrix } from "./html2pdf.js";
import { asForms, put as paint } from "./ops-pages.js";
import { paperHere } from "./office-letters.js";

const { min, max, round, abs } = Math, MG = 50, FLOOR = 14, MANY = 20, num = (n) => n.toLocaleString("en-IN");
/** Points by the kind of letters: Chinese and Japanese ones are large in their square, those of Arabic, Urdu, Hindi and Thai small. */
const PT = { latin: [16, 20, 26], cjk: [15, 18, 24], arab: [18, 23, 30], urdu: [20, 26, 32], tall: [18, 22, 28] }, HIGH = { latin: 1.5, cjk: 1.7, arab: 1.8, urdu: 2 }, NAMES = ["Large", "Very large", "Huge"], PAPER = [["a4", "A4"], ["letter", "US Letter"]];
const script = (t) => (isRtl(t) ? (/[ٹڈڑںےگچپ]/.test(t) && /[ٹڈڑںے]/.test(t) ? "urdu" : "arab") : cjk(t) && (t.match(/[\p{sc=Han}\p{sc=Hiragana}\p{sc=Katakana}\p{sc=Hangul}]/gu) || []).length > t.length * 0.2 ? "cjk" : /[\u0900-\u0DFF\u0E00-\u0FFF\u1000-\u109F\u1780-\u17FF]/.test(t) ? "tall" : "latin");
const pts = (s) => PT[s] || PT.latin, high = (s) => HIGH[s] || 1.7;

/* ---------- Counting ---------- */
const FILL = /[_.…·‥]{4,}/g, same = (t) => t.normalize("NFKC").replace(/[\u200b-\u200f\u2060\ufeff\u202a-\u202e\u00ad]/g, ""), NUMBER = /\p{Nd}(?:[\p{Nd}.,:/\-'’٫٬]*\p{Nd})?/gu;
const numbers = (t) => same(t).match(NUMBER) || [], letters = (t) => same(t).match(/[\p{L}\p{M}]/gu) || [], bag = (l) => { const m = new Map(); for (const x of l) m.set(x, (m.get(x) || 0) + 1); return m; };
/** What a has and b has not. */
const lacks = (a, b) => { const m = bag(b), o = []; for (const x of a) { const n = m.get(x) || 0; if (n) m.set(x, n - 1); else o.push(x); } return o; };
const lineText = (its) => { const up = rows(its.filter((t) => t.s.trim())).flatMap((r) => r.segs.map((s) => s.text)).join("\n"); return up + "\n" + its.filter((t) => t.ang && t.s.trim()).map((t) => t.s).join("\n"); };

/* ---------- From the file to parts ---------- */
const holds = (b, i) => { const x = i.x + i.w / 2, y = i.y - i.size * 0.3; return x > b.x - 2 && x < b.x2 + 2 && y > b.y - 2 && y < b.y2 + 2; };
/** The size of the small letters in a part: one in ten letters is this small or smaller. */
const smallest = (its) => { const l = its.filter((t) => t.s.trim()).sort((a, b) => a.size - b.size), n = l.reduce((s, t) => s + t.s.trim().length, 0); let k = 0; for (const t of l) if ((k += t.s.trim().length) >= n * 0.1) return t.size; return 0; };
const plain = (runs) => runs.map((r) => r.s).join("").replace(/[\t\n]/g, " ").replace(FILL, "____").replace(/ {2,}/g, " ").trim();
/** rtl: a full stop after a number stands at its left there. In a piece of its own html2pdf.js puts it at its place. */
const html = (runs, rtl) => runs.map((r) => {
  let t = esc(r.s.replace(FILL, "____").replace(/[\uFB50-\uFDFF\uFE70-\uFEFC]+/g, (m) => m.normalize("NFKC"))).replace(/\t/g, " \u2003").replace(/\n/g, "<br>"); if (rtl) t = t.replace(/(?<=[\p{Nd}\p{L}\p{M}%])[.,،؛:!?؟)\]]+(?=\s|$|<|&)/gu, "<span>$&</span>").replace(/(^|\s)([(\[]+)(?=[\p{Nd}A-Za-z])/gu, "$1<span>$2</span>"); if (!r.s.trim()) return t;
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
/**
 * The chosen pages as parts. langs: scans are read in this language. -> {parts, pages: [{i, needs, scanned, form, filled, text, its}], rtl, script}
 * Parts: h and p (runs), pairs, table, pic (with the size of its letters), page (the whole page as it was), mark (a page of the original begins), say (our own words)
 */
export async function read(d, ix, langs, say) {
  const bk = book(d), parts = [], info = [], heads = new Set(), edge = new Map();
  for (const [k, i] of ix.entries()) {
    const about = `Reading page ${i + 1}, ${k + 1} of ${ix.length}`; say(k / ix.length, about); const raw = await d.getPage(i + 1), p = await bk.page(i, langs && { langs, onProgress: (x) => { try { say((k + x) / ix.length, about); } catch { /* stopped: the next step hears it */ } } });
    const D = await drawn(p.pg), an = (await raw.getAnnotations().catch(() => [])).filter((a) => !a.hidden && a.subtype !== "Link" && a.subtype !== "Popup"), W = an.filter((a) => a.subtype === "Widget"), seen = [], mine = [], own = { i, box: await filled(p.pg), needs: p.needs, scanned: p.scanned, old: p.old, its: p.its, w: p.w, h: p.h };
    const pic = (b) => { const its = p.its.filter((t) => holds(b, t)), t = lineText(its); seen.push(t); return { k: "pic", b, pg: p.pg, w: b.x2 - b.x + 4, h: b.y2 - b.y + 4, z: smallest(its), text: t.trim(), what: b.type === "table" ? "table" : b.type === "math" ? "formula" : "picture", cut: b.type === "table" ? cuts1(b, its, D) : [], head: b.type === "table" && b.head, page: i, at: b }; };
    info.push(own); if (d.numPages > 1) mine.push({ k: "mark", i });
    if (p.needs) { mine.push({ k: "page", i, why: "It is a picture. Its words were not read." }); parts.push(...mine); continue; }
    if (p.scanned) mine.push({ k: "say", t: "These words were read from a picture. Check names and numbers with the page that follows." });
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
    own.why = p.scanned ? "This is the page as it was scanned." : an.length ? "Things are filled in or drawn on this page. This is how it was." : under || many ? "There are pictures or drawings behind the words of this page. This is how it was." : own.lost > 8 ? "Not all words of this page could be set again. This is how it was." : "";
    if (own.why) mine.push({ k: "page", i, why: own.why });
    // A sentence that goes on over the page stays whole.
    const last = parts.at(-1), at = mine.findIndex((q) => q.k !== "mark" && !q.head), first = mine[at];
    if (last?.flat && first?.flat && !ENDS.test(last.text) && (/^["'“‘(]?\p{Ll}/u.test(first.text) || (/^\p{Lo}/u.test(first.text) && /[\p{L}\p{M},،、]$/u.test(last.text)))) {
      const r = last.runs.at(-1), cut = /\p{Ll}[-\u2010\u00ad]\s*$/u.test(r.s); r.s = cut ? r.s.replace(/[-\u2010\u00ad]\s*$/, "") : r.s.trimEnd() + (cjk(last.text.slice(-1)) ? "" : " "); last.text = cut ? last.text.replace(/[-\u2010\u00ad]\s*$/, "") + first.text : last.text + " " + first.text; last.runs.push(...first.runs); mine.splice(at, 1); if (mine[0].k === "mark") mine[0].mid = true;
    }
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
const today = () => new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
/** How a picture goes on the paper so that its letters come out large. -> {w: its width, land, z: the size of its small letters then} */
function place(p, z, W, H) {
  const want = p.z ? z / p.z : 1.6, tall = p.cut.length ? 0 : p.h, k = (w, h) => min(max(want, 1), w / p.w, tall ? h / tall : 9), a = k(W, H * 0.96), b = k(H, W * 0.94); // H and W change places on a page that lies on its side
  const land = p.z > 0 && p.z * a < FLOOR && b > a * 1.12; return { land, w: p.w * (land ? b : a), z: p.z * (land ? b : a) };
}
async function picHtml(p, at, H) {
  const k = at.w / p.w, ys = [p.b.y, ...p.cut, p.b.y2], pc = []; let head = null, a = 0;
  if ((p.b.y2 - p.b.y) * k <= H) pc.push([p.b.y, p.b.y2]); else { if (p.head && ys.length > 4 && (ys[1] - ys[0]) * k < H / 4) head = [ys[0], ys[1]]; const room = H / k - 8; while (a < ys.length - 1) { let b = a + 1; const h0 = head && a ? head[1] - head[0] : 0; while (b + 1 < ys.length && ys[b + 1] - ys[a] + h0 < room) b++; pc.push([ys[a], ys[b], a && head]); a = b; } }
  const one = async ([y, y2], flat) => { const c = await cutout(p.pg, { ...p.b, y, y2, flat }, at.w); return `<img alt="" style="width:${(at.w / 0.75).toFixed(1)}px" src="${c.src}">`; }, l = [];
  for (const q of pc) l.push(`<div class="fig">${q[2] ? await one(q[2], true) : ""}${await one(q, pc.length > 1)}</div>`); return l.join("");
}
/** o: {z: points, paper, name, src: the file for whole pages} -> {bytes, n, small: [what stayed small], text: all that was put on the paper} */
export async function copy(R, o, say) {
  const { z } = o, PG = SIZES[o.paper], foot = MG + max(14, z * 0.6), W = PG[0] - 2 * MG, H = PG[1] - MG - foot, px = (v) => (v / 0.75).toFixed(2) + "px", lh = high(R.script), segs = [], small = [], text = [], pics = [];
  const css = `body{color:#000;font:${px(z)}/${lh} Arial,sans-serif;font-kerning:none;overflow-wrap:anywhere}p,h2,h3,h4{max-width:${px(max(26 * z, 400))};margin:0 0 .7em}h2,h3,h4{line-height:${max(1.25, lh * 0.84)};margin:.9em 0 .4em}h2{font-size:1.4em}h3{font-size:1.2em}h4{font-size:1.08em}[dir=rtl] :is(p,h2,h3,h4){margin-inline-end:auto}.li{padding-inline-start:1.4em;text-indent:-1.4em}.note{border-inline-start:3px solid #000;padding-inline-start:.6em}.mark{font-size:${px(max(FLOOR, z * 0.7))};border-top:1.5px solid #000;padding-top:.2em;margin:1.2em 0 .6em}.say{font-style:normal;border:1.5px solid #000;padding:.4em .6em}sup,sub{font-size:.75em;line-height:0}a{color:#000}.pair{border-bottom:1px solid #000;padding:.25em 0 .35em;margin:0 0 .35em;max-width:${px(max(26 * z, 400))};break-inside:avoid}.pair p{margin:0}.pair .v{padding-inline-start:1.2em}table{border-collapse:collapse;margin:0 0 1em;overflow-wrap:normal}td,th{border:1px solid #000;padding:.25em .4em;vertical-align:top;text-align:start;font-weight:inherit;line-height:${max(1.25, lh * 0.88)}}.r{text-align:end}.fig{break-inside:avoid;margin:0 0 .8em}img{display:block;max-width:100%}.end{border-top:3px solid #000;padding-top:.6em;margin-top:1.4em;break-inside:avoid}`;
  let cur = null; const add = (h, t, land) => { if (!cur || cur.land !== !!land) segs.push((cur = { land: !!land, l: [] })); cur.l.push(h); if (t) text.push(t); };
  for (const [k, p] of R.parts.entries()) {
    say?.((k / R.parts.length) * 0.3, "Setting the words"); const D = (t) => dirOf(t || "", R.rtl), dir = `dir="${D(p.text)}"`, say2 = (runs) => html(runs, D(p.text) === "rtl"), cell = (c) => (c?.runs?.length ? html(c.runs, D(c.text) === "rtl") : "");
    if (p.k === "mark") add(`<p class="mark" dir="ltr">${p.mid ? `Page ${p.i + 1} of the original began in the paragraph above.` : `Page ${p.i + 1} of the original`}</p>`);
    else if (p.k === "say") add(`<p class="say" dir="ltr">${esc(p.t)}</p>`);
    else if (p.k === "h") add(`<h${p.n + 1} ${dir}>${say2(p.runs)}</h${p.n + 1}>`, p.text);
    else if (p.k === "p") add(`<p ${dir}${p.li ? ` class="li" style="margin-inline-start:${min(3, p.li - 1) * 1.1}em"` : p.note ? ' class="note"' : ""}>${say2(p.runs)}</p>`, p.text);
    else if (p.k === "cells") for (const r of p.cells) add(`<p dir="${D(r[0].text)}">${cell(r[0])}</p>`, plain(r[0].runs));
    else if (p.k === "pairs") for (const r of p.cells) { const [a, b] = r; if (!a?.text && !b?.text) continue; add(`<div class="pair" ${p.rtl ? 'dir="rtl"' : ""}>${a?.text ? `<p dir="${D(a.text)}"${a.cs > 1 ? "" : ' class="w"'}>${cell(a)}</p>` : ""}${b?.text ? `<p dir="${D(b.text)}" class="v">${cell(b)}</p>` : ""}</div>`, [a, b].filter((c) => c?.text).map((c) => plain(c.runs)).join("\n")); }
    else if (p.k === "table" && fits(p, z, W)) { const row = (r, t) => `<tr>${r.map((c) => `<${t} dir="${D(c.text)}"${c.align === "right" ? ' class="r"' : ""}>${cell(c)}</${t}>`).join("")}</tr>`; add(`<table${p.rtl ? ' dir="rtl"' : ""}>${p.top ? `<thead style="font-weight:bold">${row(p.cells[0], "th")}</thead>` : ""}<tbody>${p.cells.slice(p.top ? 1 : 0).map((r) => row(r, "td")).join("")}</tbody></table>`, p.text); }
    else if (p.k === "page") { segs.push({ page: p.i, why: p.why }); cur = null; if (R.pages.find((q) => q.i === p.i).needs) small.push({ page: p.i, what: "page" }); }
    else { const q = p.k === "table" ? (p.asPic ||= p.pic()) : p, at = place(q, z, W, H), Hh = at.land ? W : H; add(await picHtml(q, at, Hh * 0.97), "", at.land); pics.push(q.text); if (q.text && at.z < FLOOR - 0.05) small.push({ page: q.page, what: q.what, z: at.z }); }
  }
  const end = `This is a copy in large letters. The original counts.`, from = `Made from <bdi>${esc(o.name)}</bdi> on ${today()}.`; add(`<div class="end" dir="ltr"><p><b>${end}</b></p><p>${from}</p></div>`);
  const doc = await newDoc(stem(o.name)), src = segs.some((s) => s.page != null) && (await openLib(o.src)); let done = 0;
  for (const s of segs) { const p = (q, t) => say?.(0.3 + (0.6 * (done + q)) / segs.length, t || "Setting the words"); if (s.page != null) await cuts(doc, src, [s.page], { n: 1, paper: o.paper, why: s.why }); else await addHtml(doc, `<div${R.rtl ? ' dir="rtl"' : ""}>${s.l.join("")}</div>`, { size: s.land ? [PG[1], PG[0]] : PG, margin: [MG, MG, foot, MG], css, progress: p }); done++; }
  await finish(doc); await count(doc, max(16, z * 0.8)); say?.(0.95, "Saving"); return { bytes: await savePdf(doc), n: doc.getPageCount(), small, text: text.join("\n"), pics: pics.join("\n") };
}
const cutPages = new WeakSet(); // these have their number in the line above the page
/** "Page 2 of 5" at the foot of every sheet. */
async function count(doc, s) { const l = doc.getPages(); for (const [i, p] of l.entries()) { const t = `Page ${i + 1} of ${l.length}`; if (cutPages.has(p)) { await drawLine(doc, p, t, { x: p.getWidth() - 26 - (await measure(doc, t, { size: 14 })), y: p.getHeight() - 21, size: 14 }); continue; } await drawLine(doc, p, t, { x: (p.getWidth() - (await measure(doc, t, { size: s }))) / 2, y: 26, size: s }); } }

/* ---------- Only make the page larger ---------- */
/** How a page is cut into n parts that repeat a strip. A cut from top to bottom goes through the lines, so it has a wider strip and has to be worth it. */
export function grid(w, h, n, paper) {
  const [a, b] = SIZES[paper], m = 26, top = 30, low = 26, Y = 30; let best;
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
export async function cuts(doc, src, ix, { n, paper, why, rtl, say, boxes }) {
  const P = await L.lib(), fs = await asForms(doc, src, ix); let k = 0;
  for (const [j, f] of fs.entries()) {
    const z = boxes?.[j] || { x: 0, y: 0, w: f.w, h: f.h }, g = grid(z.w, z.h, n, paper); say?.(0.1 + (0.8 * j) / fs.length, `Page ${j + 1} of ${fs.length}`); k = g.k;
    for (let r = 0; r < g.Q; r++) for (let q = 0; q < g.C; q++) {
      const c = rtl ? g.C - 1 - q : q, pg = doc.addPage([g.W, g.H]), x = (g.W - g.pw) / 2, y = g.H - g.top - g.ph; cutPages.add(pg); pg.pushOperators(P.pushGraphicsState(), P.rectangle(x, y, g.pw, g.ph), P.clip(), P.endPath());
      paint(pg, f, [g.k, 0, 0, g.k, x - c * (g.pw - g.X) - z.x * g.k, y + g.ph + r * (g.ph - g.Y) - (f.h - z.y) * g.k]); pg.pushOperators(P.popGraphicsState()); pg.drawRectangle({ x, y, width: g.pw, height: g.ph, borderWidth: 0.75, borderColor: P.rgb(0, 0, 0) });
      await drawLine(doc, pg, `Page ${ix[j] + 1} of the original${n > 1 ? ", " + WHERE(g, r, c) : ""}${why ? ". " + why : ""}`, { x: g.m, y: g.H - 21, size: why ? 11.5 : 14 });
    }
  }
  return k;
}
export async function larger(src, ix, o, say) { const doc = await newDoc(stem(o.name)), s = await openLib(src), k = await cuts(doc, s, ix, { ...o, say }); await count(doc, 16); return { bytes: await savePdf(doc), n: doc.getPageCount(), k }; }

/* ---------- Reading the saved file again ---------- */
/** -> {lost: [{t, page}] numbers that are not in the copy, words, nums: how many were looked for, marks: [{i, p, y}] where each old page starts} */
export async function check(R, C) {
  const d = await openJs(C.bytes), got = [], marks = []; let tall = 0;
  try { for (let n = 1; n <= d.numPages; n++) { const pg = await d.getPage(n), r = await items(pg, { all: true }), its = r.items.filter((t) => t.y < r.h - 45); tall = max(tall, ...its.map((t) => t.size)); for (const q of rows(its)) { const m = /^Page (\d+) of the original/.exec(q.segs[0].text); if (m) marks.push({ i: +m[1] - 1, p: n - 1, y: q.y / r.h }); } got.push(lineText(its)); pg.cleanup(); } } finally { d.loadingTask.destroy(); }
  // What stands in a picture is seen on the paper, but is no text there.
  const have = bag(numbers(got.join("\n") + "\n" + C.pics)), lost = []; let nums = 0, words = 0;
  for (const p of R.pages) {
    if (p.needs) continue; const more = "\n" + (p.extra || ""), kept = numbers(p.text + more); words += (p.free.match(/[\p{L}\p{M}]+/gu) || []).length; nums += kept.length;
    for (const t of lacks(numbers(p.free), numbers(p.text))) lost.push({ t, page: p.i }); for (const t of kept) { const n = have.get(t) || 0; if (n) have.set(t, n - 1); else lost.push({ t, page: p.i }); }
  }
  const a = letters(C.text), b = letters(got.join("")); return { lost, nums, words, marks, tall, letters: lacks(a, b).length };
}
/** One page with all three sizes, to try. */
export async function trySheet(t, z, paper) {
  const doc = await newDoc("Which letters are large enough?"), px = (v) => (v / 0.75).toFixed(1) + "px";
  await addHtml(doc, `<h2>Which letters are easy to read?</h2>${z.map((s, i) => `<p class="n">${i + 1}. ${NAMES[i]}</p><p dir="auto" style="font-size:${px(s)};line-height:${high(script(t))}">${esc(t)}</p>`).join("")}<p class="n">Say the number of the one you like best.</p>`, { size: SIZES[paper], margin: MG, css: `body{font:${px(16)}/1.5 Arial,sans-serif;color:#000}h2{font-size:${px(24)};margin:0 0 1em}p{margin:0 0 1.2em}.n{font-size:${px(18)};font-weight:bold;margin:1.2em 0 .3em}` });
  await finish(doc); return savePdf(doc);
}
/** A picture as a PDF of one page, the right way up. */
async function picPdf(b, name) {
  try { const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), im = await embedPic(d, b), t = jpegTurn(b), w = t >= 5 ? im.height : im.width, h = t >= 5 ? im.width : im.height, k = 842 / max(w, h), pg = d.addPage([w * k, h * k]); pg.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(t, 0, 0, w * k, h * k)), P.drawObject(pg.node.newXObject("Im", im.ref)), P.popGraphicsState()); return await savePdf(d); } catch { throw new UserError(`This browser cannot read “${name}”. Try a JPG or PNG copy of it.`); }
}

/* ---------- The page ---------- */
const list = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : String(l[0])), onPages = (l) => { const u = [...new Set(l)].sort((a, b) => a - b).map((i) => i + 1); return `${u.length > 1 ? "pages" : "page"} ${u.length > 12 ? u.slice(0, 12).join(", ") + ` and ${num(u.length - 12)} more` : list(u)}`; };
function mount(root) {
  let f = null, src = null, d = null, me = 0, ix = [], R = null, z = 1, way = "words", parts = 2, last = null, told = 0, sample = "", busyJob = null; const made = new Map();
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), small = paperHere();
  // A second tap that was meant for the step before must not answer the next one.
  const turn = () => { told = performance.now(); }, safe = (fn) => (e) => { if (performance.now() - told < 700 || e?.detail > 1) return; fn(e); };
  const ask = el("section.step.lgp-ask", { hidden: true }), ans = el("section.step.lgp", { hidden: true }), why = el("div.lgp-why"), q = el("h2", { id: "lgp-q" }, "How large?"), price = el("p.lgp-price", { role: "status" }), cards = el("div.lgp-cards", { role: "radiogroup", "aria-labelledby": "lgp-q" });
  const paper = choice("Paper", PAPER, small, () => { made.clear(); fresh(); }), other = button("", safe(() => { way = way === "words" ? "page" : "words"; fresh(); (cards.querySelector("input:checked") || other).focus(); }), ".ghost"), tryB = button("Print one page to try", safe(() => tryIt()), ".ghost");
  const rg = el("input", { type: "text", autocomplete: "off", inputmode: "text" }), bad = el("p.bad", { role: "alert", hidden: true }), rgF = field("Pages", rg, "Example: 1-3, 7"), rgB = button("Use these pages", safe(() => choosePages()), ".ghost"), more = el("details.plus", {}, el("summary", {}, "Only some pages"), rgF, bad, el("p.acts", {}, rgB)), hint = el("p.small"), see = el("div.lgp-see", { hidden: true });
  put(ans, why, q, cards, price, hint, el("p.acts", {}, tryB, other), el("div.lgp-paper", {}, el("h3", {}, "Paper in the printer"), paper.box), more, see);
  const go = button("Make the large copy", safe(() => finishIt()), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box);
  const sh = shell(root, { accept: ".pdf,image/*,.heic,.heif", label: "Choose a PDF or a photo", onfile: (x) => open(x) }); sh.plate.append(ask, ans, bar); root.append(res);
  const key = () => [way, way === "words" ? z : parts, paper.value, ix.join()].join("|"); trackLate(res, ans, () => f?.id + key());
  const clear = () => { made.clear(); R = null; last = null; res.hidden = true; res.replaceChildren(); ask.hidden = ans.hidden = true; see.replaceChildren(); see.hidden = true; watch?.disconnect(); };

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
    put(ask, el("h2", { tabindex: "-1" }, all && one ? "This is a picture. Read the words first?" : `${onPages(l.map((p) => p.i)).replace(/^p/, "P")} ${one ? "is a picture" : "are pictures"}. Read the words first?`), el("p", {}, l.some((p) => p.old) ? "The letters of this file use an old kind of font, so the words must be read from the picture of the page." : "The words in a picture can not be made larger one by one until they are read. This happens on your device."),
      field("Language of the words", lang), el("p.small", {}, "Reading makes mistakes. Compare names and numbers with the page, which is put in the copy too."), el("p.acts", {}, button("Read the words", safe(() => { ask.hidden = true; keepLang(lang.value); start(lang.value); }), ""), button(all ? "Only make the page larger" : "Leave it as a picture", safe(() => { ask.hidden = true; ready(r, all ? "page" : "words"); }), ".ghost"))); show(ask);
  }
  /** Everything is read: which way fits this file, and how many pages it makes. */
  function ready(r, keep) {
    R = r; const form = r.pages.filter((p) => p.form), few = r.words < 120 && r.words < 80 * r.pages.length, scans = r.pages.filter((p) => p.scanned), none = r.pages.filter((p) => p.needs), empty = !r.words; way = keep || (form.length || few ? "page" : "words"); if (empty) way = "page";
    put(why, form.length > 0 && el("p.lgp-note", {}, r.pages.length === 1 ? "This looks like a form. Making the page larger keeps its lines and boxes." : `${onPages(form.map((p) => p.i)).replace(/^p/, "P")} ${form.length > 1 ? "look" : "looks"} like a form. Making the pages larger keeps the lines and boxes.`), !form.length && few && el("p.lgp-note", {}, empty ? "No words were found to set again. The page can still be made larger as it is." : "There are few words here. Making the page larger keeps what is drawn."),
      scans.length > 0 && el("p.lgp-note", {}, `${r.pages.length > scans.length ? `The words on ${onPages(scans.map((p) => p.i))}` : "The words"} were read from a picture. There can be mistakes. Compare names and numbers with the old page.`), none.length > 0 && way === "words" && el("p.lgp-note", {}, `${onPages(none.map((p) => p.i)).replace(/^p/, "P")} ${none.length > 1 ? "go" : "goes"} in as a picture, and the words there stay small.`));
    const t = r.parts.filter((p) => p.k === "p" && p.text.length > 14 && !p.head), s = (t.find((p) => p.text.length > 40) || t[0] || r.parts.find((p) => p.text))?.text || "Please keep this letter."; sample = s; other.hidden = empty; fresh(true);
  }
  /** The cards for the way that is chosen, and the count for them. */
  function fresh(first) {
    if (!R) return; const w = way === "words"; other.textContent = w ? "Only make the page larger" : "Set the words large instead"; tryB.hidden = !w; hint.textContent = w ? "A screen is not true to size. Hold a sheet of paper beside it, or print one page to try." : "White edges are left out, and each part shows a strip of the next one again. Nothing is lost at the cut.";
    const opts = w ? pts(R.script).map((p, i) => [i, `${NAMES[i]}, ${p} pt`]) : [2, 4].map((n) => [n, `On ${n} sheets for each page`]), on = w ? z : parts, short = [...sample].length > 56 ? [...sample].slice(0, 56).join("").replace(cjk(sample) ? /$^/ : /\s+\S*$/, "") + "…" : sample;
    put(cards, opts.map(([v, t]) => { const i = el("input", { type: "radio", name: "lgp", value: String(v), checked: v === on, onchange: () => { if (w) z = v; else parts = v; turnTo(); } }), n = el("span.lgp-n"), c = el("label.lgp-card", {}, i, el("span.lgp-name", {}, el("b", {}, t), n), w ? el("span.lgp-say", { dir: "auto", "aria-hidden": "true", style: { fontSize: pts(R.script)[v] + "pt", lineHeight: String(high(R.script) * 0.9) } }, short) : el("span.lgp-more", {}, bigger(v))); c.v = v; c.n = n; return c; }));
    ans.hidden = false; go.hidden = bar.hidden = false; go.textContent = w ? "Make the large copy" : "Make the larger pages"; if (first === true) { turn(); if (matchMedia("(max-width:760px)").matches) ans.scrollIntoView({ block: "start" }); } turnTo();
  }
  function bigger(n) { const p = R.pages[0], g = grid(p.box.w, p.box.h, n, paper.value), s = smallest(p.its); return `${g.k.toFixed(1)} times as large.${s ? ` Letters of ${round(s)} pt become ${round(s * g.k)} pt.` : ""}`; }
  const name = (n) => { const a = ix.length; return n === a ? `Your ${a === 1 ? "page stays one page" : `${num(a)} pages stay ${num(a)}`}.` : a === 1 ? `Your page becomes ${plural(n, "page")}.` : `Your ${num(a)} pages become ${num(n)}.`; };
  const keyOf = (v) => [way, v, paper.value, ix.join()].join("|");
  function counts() { for (const c of cards.children) { const x = made.get(keyOf(c.v)); c.n.textContent = x ? plural(x.n, "page") : way === "page" ? plural(ix.length * c.v, "page") : ""; } const x = made.get(key()); price.textContent = x ? name(x.n) : way === "page" ? name(ix.length * parts) : "Counting the pages…"; }
  async function build(v, say) {
    const k = keyOf(v), had = made.get(k); if (had) return had; const w = way, now = R, o = { paper: paper.value, name: f.name, src };
    const x = w === "words" ? await copy(now, { ...o, z: pts(now.script)[v] }, say) : await larger(src, ix, { ...o, n: v, rtl: now.rtl, boxes: ix.map((i) => now.pages.find((q) => q.i === i).box) }, say); if (now !== R) return null; if (w === "words") { say?.(0.97, "Counting the words and numbers"); x.check = await check(now, x); } made.set(k, x); return x;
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
    const pane = (t, doc, l, label) => { const box = el("div.lgp-pane", { tabindex: "0", role: "group", "aria-label": label }), ps = l.map((i, j) => { const c = el("div.lgp-pg", { role: "img", "aria-label": `${t === "Old" ? "Old page" : "New page"} ${(t === "Old" ? i : j) + 1}` }); c.i = i; c.doc = doc; return c; }); box.append(...ps); return { box, ps, n: el("div.lgp-side", {}, el("h3", {}, label), box) }; };
    const all = Array.from({ length: nd.numPages }, (_, i) => i), N = pane("New", nd, two ? all : [0], two ? "The large copy" : "First page of the large copy"), O = two && pane("Old", d, ix, "Your page"); see.classList.toggle("lgp-two", two); put(see, O && O.n, N.n); see.hidden = false;
    watch = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting && !e.target.done) { e.target.done = true; draw(e.target); } }, { rootMargin: "400px" });
    for (const p of [N, O]) if (p) for (const c of p.ps) { const g = await p.box && (await c.doc.getPage(c.i + 1).catch(() => null)); if (last !== x || !g) return; const v = g.getViewport({ scale: 1 }); c.style.aspectRatio = `${v.width}/${v.height}`; watch.observe(c); }
    if (!two) return; const top = (P, j, y = 0) => { const c = P.ps[min(j, P.ps.length - 1)]; return c.offsetTop + y * c.offsetHeight; };
    // Both sides move together, from the start of one old page to the start of the next.
    const at = way === "page" ? ix.map((_, j) => [top(O, j), top(N, j * parts)]) : ix.map((i, j) => { const k = x.check.marks.find((q) => q.i === i); return j ? k && [top(O, j), top(N, k.p, max(0, k.y - 0.05))] : [0, 0]; }).filter(Boolean), ends = () => [O.box.scrollHeight - O.box.clientHeight, N.box.scrollHeight - N.box.clientHeight];
    const move = (from, to, a, b) => { from.addEventListener("scroll", () => { if (performance.now() < sync && move.by !== from) return; move.by = from; sync = performance.now() + 120; const e = ends(), l = [...at.filter((p) => p[0] < e[0] && p[1] < e[1]), e], y = from.scrollTop; let k = 1; while (k < l.length - 1 && l[k][a] < y) k++; const p = l[k - 1], q = l[k], r = q[a] > p[a] ? min(1, max(0, (y - p[a]) / (q[a] - p[a]))) : 0; to.scrollTop = p[b] + r * (q[b] - p[b]); }, { passive: true }); }; move(O.box, N.box, 0, 1); move(N.box, O.box, 1, 0);
  }
  async function draw(c) { try { const g = await c.doc.getPage(c.i + 1), v = g.getViewport({ scale: 1 }), s = (max(200, c.clientWidth) * min(2, devicePixelRatio || 1)) / v.width, cv = el("canvas"); cv.width = round(v.width * s); cv.height = round(v.height * s); await g.render({ canvas: cv, canvasContext: cv.getContext("2d"), viewport: g.getViewport({ scale: s }), background: "#fff" }).promise; c.replaceChildren(cv); } catch (e) { c.done = false; if (c.isConnected) console.warn(e); } }

  async function tryIt() { const r = await job(m, tryB, async (say) => { say(0.4, "Making the page to try"); return trySheet([...sample].slice(0, 110).join("").replace(cjk(sample) || sample.length < 110 ? /$^/ : /\s+\S*$/, ""), pts(R.script), paper.value); }); if (!r) return; res.used = res.sig(); results(res, [out("letters-to-try.pdf", r)], { name: "one page to try", note: "Print it at 100%, not Fit. Ask which letters are easy to read, then choose that size above." }); }
  async function finishIt() {
    const w = way, v = w === "words" ? z : parts; if (!R) return; const mine = (busyJob = {}); go.disabled = true; const x = await job(m, go, (say) => build(v, say)); if (busyJob !== mine && !x) return; if (!x) return; counts(); look(x); res.used = res.sig();
    const o = [out(`${stem(f.name)}-${w === "words" ? "large-print" : "larger-pages"}.pdf`, x.bytes)]; if (w === "page") return results(res, o, { did: "Made the pages larger", note: `${name(x.n)} Print at 100%, not Fit. Nothing was set again, so every line and box is there.` });
    const c = x.check, lost = [...new Map(c.lost.map((l) => [l.t + l.page, l])).values()], warn = lost.length ? "Look at this first" : c.letters > 8 ? "Look at this first" : undefined, pg = (k) => R.pages.filter(k).map((p) => p.i), tiny = x.small.filter((s) => s.what !== "page"), left = pg((p) => p.needs), forms = pg((p) => p.lines && !p.scanned), scans = pg((p) => p.scanned), whole = pg((p) => p.why && !p.scanned);
    const says = [lost.length > 0 && el("p.bad", {}, `${lost.length === 1 ? "This number is" : "These numbers are"} not in the copy: ${lost.slice(0, 20).map((l) => l.t).join("; ")}${lost.length > 20 ? ` and ${num(lost.length - 20)} more` : ""}. See ${onPages(lost.map((l) => l.page))} of the old file.`), !lost.length && c.letters > 8 && el("p.bad", {}, "Some words may be missing in the copy. Compare it with the old file before you print."),
      !lost.length && c.nums > 0 && el("p", {}, `${plural(c.nums, "number")} counted in the old file. All of them are in the copy.`), ...[...new Set(tiny.map((s) => s.what))].map((t) => { const l = tiny.filter((s) => s.what === t); return el("p.lgp-note", {}, `The ${t} on ${onPages(l.map((s) => s.page))} is still small. Its small letters are ${Math.floor(min(...l.map((s) => s.z)))} pt.`); }), left.length > 0 && el("p.lgp-note", {}, `The words on ${onPages(left)} were not read. ${left.length > 1 ? "These pages are" : "This page is"} in the copy as ${left.length > 1 ? "pictures" : "a picture"}, and still small.`),
      forms.length > 0 && el("p.lgp-note", {}, `Lines to write on and boxes to tick on ${onPages(forms)} are not in the large words. Use “Only make the page larger” for a form.`), scans.length > 0 && el("p.lgp-note", {}, `The words on ${onPages(scans)} were read from a picture. Compare names and numbers with the old page, which follows them.`), whole.length > 0 && el("p", {}, `Drawings, marks or things filled in on ${onPages(whole)} can not be set again. The old page follows its words.`)];
    results(res, o, { did: "Made a large print copy", warn, html: el("div.lgp-told", {}, el("p", {}, `${name(x.n)} The words are the same. The look is not. Print at 100%, not Fit.`), says.filter(Boolean)) });
  }
  return sh.dz;
}
export default { "large-print": { mount } };
