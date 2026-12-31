// "Go to the signing line" in Sign PDF: looks for the words people put at such a place ("Signature", "Unterschrift", "Firma" and so on) and for the line that belongs to them.
// It only shows the way. Nothing is signed by itself, and a place found this way is a guess, so it is called one. Used by editor.js only.
import { el, isRtl } from "./core.js";
import { pieces } from "./line-edit.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const WORDS = new RegExp("(?<![\\p{L}\\p{M}])(?:signatures?|signed(?: by)?|sign(?= ?(?:here|below|[:._\u2026]|$))|signatory|signataire|sign\u00e9|assinaturas?|handtekening|unterschrift(?:en)?|unterzeichner(?:in)?|signatur|podpisy?|underskrift|namnteckning|allekirjoitus|allkiri|paraksts|para\u0161as|al\u00e1\u00edr\u00e1s|semn[a\u0103]tura|potpis|imza|\u043f\u043e\u0434\u043f\u0438\u0441\u044c|\u043f\u0456\u0434\u043f\u0438\u0441|\u043f\u043e\u0434\u043f\u0438\u0441|\u043f\u043e\u0442\u043f\u0438\u0441|\u03c5\u03c0\u03bf\u03b3\u03c1\u03b1\u03c6\u03ae|ch\u1eef k\u00fd|tanda ?tangan|lagda|sahihi)(?![\\p{L}\\p{M}])|\u7b7e\u540d|\u7b7e\u5b57|\u7c3d\u540d|\u7c3d\u5b57|\u7c3d\u7f72|\u7b7e\u7f72|\u7f72\u540d|\u30b5\u30a4\u30f3|\uc11c\uba85|\u062a\u0648\u0642\u064a\u0639|\u0627\u0645\u0636\u0627|\u062f\u0633\u062a\u062e\u0637|\u05d7\u05ea\u05d9\u05de\u05d4|\u0939\u0938\u094d\u0924\u093e\u0915\u094d\u0937\u0930|\u0926\u0938\u094d\u0924\u0916\u0924|\u09b8\u09cd\u09ac\u09be\u0995\u09cd\u09b7\u09b0|\u0b95\u0bc8\u0baf\u0bca\u0baa\u0bcd\u0baa\u0bae\u0bcd|\u0c38\u0c02\u0c24\u0c15\u0c02|\u0cb8\u0cb9\u0cbf|\u0d12\u0d2a\u0d4d\u0d2a\u0d4d|\u0ab8\u0ab9\u0ac0|\u0a26\u0a38\u0a24\u0a16\u0a24|\u0e25\u0e32\u0e22\u0e40\u0e0b\u0e47\u0e19|\u0e25\u0e32\u0e22\u0e21\u0e37\u0e2d\u0e0a\u0e37\u0e48\u0e2d|\u0e25\u0e07\u0e0a\u0e37\u0e48\u0e2d", "iu");
const FIRMA = /(?<!\p{L})firm(?:a|e|as)(?!\p{L})/iu, SOUTH = /(?<!\p{L})(?:fecha|lugar|nombre|apellidos?|luogo|nome|cognome|della?|degli|il|el|los|las|por|sottoscritt[oa])(?!\p{L})/giu; // "Firma" is a company in German, Polish and more, a signature in Spanish and Italian
const NOT = /date of (?:the )?signature|signature date|signed (?:on|at|in)|not verified|digital(?:ly)?|electronic|designed|assigned/i, OTHER = /(?<!\p{L})(?:date|datum|fecha|data|place|ort|lugar|luogo|name|nom|nombre|nome|phone|tel|e-?mail|address|total|amount|page|seite)(?!\p{L})/iu;
const FILL = /[_\u2017\uFF3F]{4,}|(?:[.\u00B7\u2024] ?){8,}|\u2026{3,}/g;

/** Files made by a browser keep Arabic and Hebrew as single letters, often from the last to the first. */
const BACK = /\u062a\u0648\u0642\u064a\u0639|\u0627\u0645\u0636\u0627|\u062f\u0633\u062a\u062e\u0637|\u05d7\u05ea\u05d9\u05de\u05d4/u, letters1 = (s) => s.replace(/[^\u05D0-\u05EA\u0620-\u06D3]/g, ""), back = (s) => { const q = letters1(s); return BACK.test(q) || BACK.test([...q].reverse().join("")); };
/** A sentence speaks about signing, it is not a place for it. */
const sentence = (s) => { const n = s.split(/\s+/).length; return n > 3 && (/[.!?\u061F\u0964]\s+\S/.test(s) || (n > 4 && /[.!?\u061F\u0964]$/.test(s) && !/[._\u2026]{2}$/.test(s))); };
/** Words that can stand alone at the place to sign, without a line: short, with the signing word first or last. */
const label = (s) => { const q = s.replace(/[\s:.\u2026_]+$/, ""), m = q.match(WORDS) || q.match(FIRMA); return !sentence(s) && !!m && q.split(/\s+/).length < 6 && (m.index < 2 || m.index + m[0].length > q.length - 2); };
/** Rules that touch become one. */
function joined(l) { const res = []; for (const q of [...l].sort((a, b) => a.p - b.p || a.a - b.a)) { const m = res.find((o) => Math.abs(o.p - q.p) < 1 && q.a - o.b < 2 && o.a - q.b < 2); if (m) { m.a = Math.min(m.a, q.a); m.b = Math.max(m.b, q.b); } else res.push({ ...q }); } return res; }

/** The places on one page. any: also a lone long line without a word. */
async function onPage(v, p, any) {
  const t = await v.text(p), segs = t.rows.flatMap((r) => r.segs.flatMap((s) => (isRtl(s.text) ? pieces(s, t.d.ink) : [s])).map((s) => ({ x: s.x, x2: s.x2, y: s.y, size: s.size, s: s.text.normalize("NFKC") }))), all = segs.map((s) => s.s).join(" "), south = !WORDS.test(all) && (all.match(SOUTH) || []).length > 1, says = (s) => (WORDS.test(s) || (south && FIRMA.test(s))) && !NOT.test(s);
  const rules = joined(t.d.h.filter((l) => !l.soft)).filter((l) => l.b - l.a > 50), up = t.d.v, words = [];
  for (const s of segs) { // rows of _ or dots are lines too, and what stands before and after them are words of their own
    let k = 0; const n = s.s.length || 1, at = (i) => (isRtl(s.s) ? s.x2 - ((s.x2 - s.x) * i) / n : s.x + ((s.x2 - s.x) * i) / n), put = (a, b) => { const q = s.s.slice(a, b).trim(); if (q) words.push({ ...s, s: q, x: Math.min(at(a), at(b)), x2: Math.max(at(a), at(b)) }); };
    for (const m of s.s.matchAll(FILL)) { put(k, m.index); const a = at(m.index), b = at(m.index + m[0].length); if (Math.abs(b - a) > 40) rules.push({ p: s.y + s.size * (/[_\u2017\uFF3F]/.test(m[0]) ? 0.1 : -0.05), a: Math.min(a, b), b: Math.max(a, b), fill: true }); k = m.index + m[0].length; } put(k, s.s.length);
  }
  const busy = (x, y, x2, y2, but) => words.some((w) => w !== but && w.x < x2 - 1 && w.x2 > x + 1 && w.y - w.size * 0.7 < y2 - 0.5 && w.y > y + 0.5), roomUp = (x, x2, y, but) => { let h = 40; while (h > 12 && busy(x, y - h, x2, y, but)) h -= 4; return h; };
  const res = [], taken = (x, y, w, h) => t.d.pics.some((q) => (q.x2 - q.x) * (q.y2 - q.y) < p.w * p.h * 0.4 && Math.min(q.x2, x + w) - Math.max(q.x, x) > w * 0.3 && Math.min(q.y2, y + h) - Math.max(q.y, y) > h * 0.4);
  const place = (l, but, text, weak) => { const w = Math.min(l.b - l.a, 210), x = but && isRtl(but.s) ? l.b - w : l.a, h = roomUp(x, x + w, l.p, but); if (h < 14 || taken(x, l.p - h, w, h) || res.some((r) => Math.abs(r.line - l.p) < 4 && r.x < x + w && r.x + r.w > x)) return; res.push({ p: p.i, x, y: l.p - h, w, h, line: l.p, k: "sign", text, guess: true, weak }); };
  const name = (s) => s.replace(/[\s:.\u2026_]+$/, "").slice(0, 44);
  for (const w of words) {
    if (w.s.length > 64 || w.s.split(/\s+/).length > 9 || !says(w.s)) continue; const rtl = isRtl(w.s), c = (w.x + w.x2) / 2, off = (l) => (rtl ? w.x - l.b : l.a - w.x2);
    const beside = rules.filter((l) => l.p > w.y - 5 && l.p < w.y + 9 && off(l) > -8 && off(l) < 90 && !words.some((o) => o !== w && Math.abs(o.y - w.y) < 5 && (rtl ? o.x2 <= w.x && o.x >= l.b - 4 : o.x >= w.x2 && o.x2 <= l.a + 4))).sort((a, b) => off(a) - off(b))[0]; // "Signature ______"
    const above = rules.filter((l) => w.y - w.size * 0.7 - l.p > -1 && w.y - w.size * 0.7 - l.p < 24 && c > l.a - 12 && c < l.b + 12 && !busy(l.a, l.p + 1, l.b, w.y - w.size * 0.8, w)).sort((a, b) => b.p - a.p)[0]; // the word stands under its line
    const below = rules.filter((l) => l.p - w.y > 12 && l.p - w.y < 75 && c > l.a - 12 && c < l.b + 12 && !busy(l.a, w.y + 2, l.b, l.p, w)).sort((a, b) => a.p - b.p)[0];
    const l = beside || (!sentence(w.s) && (above || below)); if (l) { place(l, w, name(w.s)); continue; }
    if (!label(w.s)) continue; const W = 150, h = 34, right = rtl ? { x: w.x - 8 - W, y: w.y - h + 6 } : { x: w.x2 + 8, y: w.y - h + 6 }, top = { x: clamp(rtl ? w.x2 - W : w.x, 0, p.w - W), y: w.y - w.size - h - 2 }, free = (q) => q.x > 4 && q.x + W < p.w - 4 && q.y > 4 && !busy(q.x, q.y, q.x + W, q.y + h, w) && !rules.some((r) => r.p > q.y + 2 && r.p < q.y + h - 2 && r.a < q.x + W && r.b > q.x);
    const q = [/[:.]$/.test(w.s) ? right : top, /[:.]$/.test(w.s) ? top : right].find(free); if (q && !taken(q.x, q.y, W, h) && !res.some((r) => Math.abs(r.y - q.y) < 20 && Math.abs(r.x - q.x) < 80)) res.push({ p: p.i, ...q, w: W, h, line: q.y + h, k: "sign", text: name(w.s), guess: true, weak: true });
  }
  if (any && !res.length) {
    const lone = rules.filter((l) => l.b - l.a > 90 && l.b - l.a < 330 && l.p > p.h * 0.3 && !up.some((q) => q.a < l.p + 2 && q.b > l.p - 2 && (Math.abs(q.p - l.a) < 3 || Math.abs(q.p - l.b) < 3)) && !words.some((w) => Math.abs(w.y - l.p) < 8 && w.x2 <= l.a + 4 && l.a - w.x2 < 60) && !words.some((w) => w.y > l.p && w.y - w.size < l.p + 14 && w.x < l.b && w.x2 > l.a && (w.s.length > 44 || OTHER.test(w.s))));
    if (lone.length < 5) for (const l of lone) { const u = words.find((w) => w.y > l.p && w.y - w.size < l.p + 14 && w.x < l.b && w.x2 > l.a); place(l, null, u ? name(u.s) : "A line to write on", true); }
  }
  return res;
}
/** All pages. -> {places: in reading order, scan: true when the pages are pictures without words} */
export async function findLines(v, gone, step) {
  let places = [], letters = 0;
  for (const p of v.pages) {
    if (gone()) return null; if (p.i % 20 === 19) step(p.i + 1);
    try { const s = (await p.js.getTextContent()).items.map((i) => i.str || "").join(" ").normalize("NFKC"); letters += s.trim().length; if (WORDS.test(s) || FIRMA.test(s) || back(s)) places.push(...(await onPage(v, p))); } catch (e) { console.warn(e); }
  }
  if (places.some((q) => !q.weak)) places = places.filter((q) => !q.weak); // with a real line there, words alone are no longer offered
  if (!places.length && letters) for (const p of new Set([v.pages[v.n - 1], v.pages[0]])) { if (gone()) return null; try { places = await onPage(v, p, true); } catch (e) { console.warn(e); } if (places.length) break; }
  return { places: places.sort((a, b) => a.p - b.p || a.y - b.y || a.x - b.x), scan: letters < 12 * v.n && letters < 200 };
}
/** The bar while it looks and when it found nothing. When something is there, flagGuide of sign-flags.js takes over. */
export function lineGuide(ed, v, F, s3) {
  let dead = false, guide = null; const line = el("p", { role: "status" }, el("span", {}, "Looking for the signing line…")), bar = el("div.sf-bar", { role: "group", "aria-label": "Places to sign" }, line);
  findLines(v, () => dead, (n) => { line.firstChild.textContent = `Looking for the signing line… page ${n} of ${v.n}`; }).then((r) => {
    if (dead || !r) return; if (r.places.length) { guide = F.flagGuide(ed, v, { flags: [], boxes: r.places }, s3); return bar.replaceWith(guide.bar); }
    const t = r.scan ? "These pages are pictures, so a signing line can not be looked for." : "No signing line was found."; line.replaceChildren(el("b", {}, t), " ", el("span", {}, "Scroll to where you sign, then choose Signature.")); bar.classList.add("sf-no"); ed.onnone?.(t);
  }).catch((e) => { console.warn(e); bar.remove(); });
  return { bar, destroy() { dead = true; guide?.destroy(); } };
}
