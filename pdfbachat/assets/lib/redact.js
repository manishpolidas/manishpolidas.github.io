// Redact: find private details, then rebuild every page as a flat picture with the boxes burned in.
import { el, uid, L, UserError, openJs, items, render, toBytes, rgbOf, plural, stem, out, tick, seen, ocr, ocrWords, langSelect, keepLang, glue, hasRtl, asDrawn } from "./core.js";
import { fields, meter, errorText } from "./ui.js";
import { viewer, editor, desk, spans, exact } from "./editor.js";

/* ---------- Finding private details in text ---------- */
const D = [[0,1,2,3,4,5,6,7,8,9],[1,2,3,4,0,6,7,8,9,5],[2,3,4,0,1,7,8,9,5,6],[3,4,0,1,2,8,9,5,6,7],[4,0,1,2,3,9,5,6,7,8],[5,9,8,7,6,0,4,3,2,1],[6,5,9,8,7,1,0,4,3,2],[7,6,5,9,8,2,1,0,4,3],[8,7,6,5,9,3,2,1,0,4],[9,8,7,6,5,4,3,2,1,0]];
const PM = [[0,1,2,3,4,5,6,7,8,9],[1,5,7,6,2,8,3,0,9,4],[5,8,0,3,7,9,6,1,4,2],[8,9,1,6,0,4,3,5,2,7],[9,4,5,3,1,2,6,8,7,0],[4,2,8,6,5,7,3,9,0,1],[2,7,9,3,8,0,6,4,1,5],[7,0,4,6,9,1,3,2,5,8]];
const digits = (s) => s.replace(/\D/g, "");
const verhoeff = (s) => { let c = 0; [...digits(s)].reverse().forEach((d, i) => (c = D[c][PM[i % 8][+d]])); return c === 0; };
const luhn = (s) => { let t = 0; [...digits(s)].reverse().forEach((d, i) => { let n = +d; if (i % 2 && (n *= 2) > 9) n -= 9; t += n; }); return t % 10 === 0; };
const mod97 = (s) => { const v = s.slice(4) + s.slice(0, 4); let r = 0; for (const ch of v) r = +(String(r) + parseInt(ch, 36)) % 97; return r === 1; };
const DATE = "(?:\\d{1,2}[-/. ]\\d{1,2}[-/. ](?:19|20)?\\d{2}|(?:19|20)\\d{2}[-/.]\\d{1,2}[-/.]\\d{1,2}|\\d{1,2}(?:st|nd|rd|th)?[-/. ,]{1,2}[A-Za-z]{3,9}[-/. ,]{1,2}(?:19|20)\\d{2}|[A-Za-z]{3,9} \\d{1,2},? (?:19|20)\\d{2})";
const A = "(?<![A-Za-z0-9])", Z = "(?![A-Za-z0-9])", N = "(?<!\\d)(?<!\\d[-.])", M = "(?![-.]?\\d)";
/* Order matters: where two overlap, the earlier one is kept. g = capture group holding the value. */
const RULES = [
  { type: "email", label: "Email", re: /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}/g },
  { type: "upi", label: "UPI ID", re: /(?<![A-Za-z0-9._-])[A-Za-z0-9][A-Za-z0-9._-]{1,63}@[A-Za-z][A-Za-z0-9]{1,30}(?![A-Za-z0-9]|\.[A-Za-z])/g },
  { type: "gstin", label: "GSTIN", re: new RegExp(A + "(?:[0-3]\\d|9[79])[A-Z]{5}\\d{4}[A-Z][1-9A-Z]Z[0-9A-Z]" + Z, "gi") },
  { type: "pan", label: "PAN", re: new RegExp(A + "[A-Z]{3}[ABCFGHLJPTK][A-Z]\\d{4}[A-Z]" + Z, "gi") },
  { type: "iban", label: "IBAN", re: new RegExp(A + "[A-Z]{2}\\d{2}(?: ?[A-Z0-9]){11,30}" + Z, "g"), fit(v) { for (let s = v; digits(s).length > 4 && s.replace(/ /g, "").length >= 15; s = s.slice(0, -1)) if (!s.endsWith(" ") && mod97(s.replace(/ /g, ""))) return s; } },
  { type: "ifsc", label: "IFSC", re: new RegExp(A + "[A-Z]{4}0[A-Z0-9]{6}" + Z, "gi"), ok: (v) => /\d/.test(v.slice(5)) || v === v.toUpperCase() },
  { type: "voter", label: "Voter ID", re: new RegExp(A + "[A-Z]{3}\\d{7}" + Z, "g") },
  { type: "passport", label: "Passport", re: new RegExp(A + "[A-PR-WY][1-9]\\d ?\\d{4}[1-9]" + Z, "g") },
  { type: "account", label: "Bank account", g: 1, re: /(?:a\/c|a\.c\.|acct?|account|acc|खाता|खाते)(?![A-Za-z])[^\d\n]{0,40}\n?[^\d\n]{0,25}(?<![A-Za-z0-9])(\d(?:[ -]?\d){8,17})(?![A-Za-z0-9])/gi },
  { type: "card", label: "Card number", re: new RegExp(N + "[2-6]\\d(?:[ -]?\\d){11,17}" + M, "g"), fit(v) { for (let s = v; digits(s).length > 12; s = s.replace(/(^|[ -])\d+$/, "")) if (luhn(s)) return s; }, ok: (v) => luhn(v) && !/^(\d)\1+$/.test(digits(v)) },
  { type: "aadhaar", label: "Aadhaar", re: new RegExp(N + "[2-9]\\d{3}[ -]?\\d{4}[ -]?\\d{4}" + M, "g"), ok: verhoeff },
  { type: "ssn", label: "US SSN", re: new RegExp(N + "(?!000|666|9)\\d{3}-(?!00)\\d{2}-(?!0000)\\d{4}" + M, "g") },
  { type: "mobile", label: "Mobile number", re: /(?<![\dA-Za-z])(?<!\d[-.])(?:(?:\+|00)?91[ -]{0,3}|0)?[6-9](?:\d{4}[ -]?\d{5}|\d{2}[ -]\d{3}[ -]\d{4})(?![-.]?\d)(?![A-Za-z])/g },
  { type: "dob", label: "Date of birth", g: 1, re: new RegExp("(?:d\\.?\\s?o\\.?\\s?b\\.?|date\\s+of\\s+birth|birth\\s*date|born(?:\\s+on)?|जन्म)[^\\d\\n]{0,30}?\\n?[^\\d\\n]{0,15}?(?<![A-Za-z0-9])(" + DATE + ")(?!\\d)", "gi") },
];
export const TYPES_FOUND = RULES.map(({ type, label }) => [type, label]);
const same = (t) => t.replace(/[०-९]/g, (c) => c.charCodeAt(0) - 0x966).replace(/[\u00a0\u2007\u202f\u2009]/g, " ").replace(/[\u2010-\u2014\u2212]/g, "-");
function scan(t, hits) {
  for (const r of RULES) { r.re.lastIndex = 0; for (let m; (m = r.re.exec(t)); ) {
    let v = r.g ? m[r.g] : m[0]; const at = m.index + (r.g ? m[0].lastIndexOf(v) : 0);
    if (r.fit) { v = r.fit(v); if (!v) { r.re.lastIndex = m.index + 1; continue; } }
    if (r.ok && !r.ok(v)) { r.re.lastIndex = m.index + 1; continue; }
    if (!hits.some((h) => at < h.index + h.value.length && h.index < at + v.length)) hits.push({ type: r.type, label: r.label, value: v, index: at });
  } }
  return hits;
}
/** Private details in a text: [{type, label, value, index}], in reading order. */
export function detect(text) {
  const src = String(text || ""), t = same(src), hits = scan(t, []);
  // Forms print one letter per box: "A B C D E 1 2 3 4 F". Close the gaps and look again.
  for (const m of t.matchAll(/(?<!\S)\S(?:[ \t]{1,3}\S){7,40}(?!\S)/g)) {
    const at = [], s = [...m[0].matchAll(/\S/g)].map((x) => (at.push(m.index + x.index), x[0])).join("");
    for (const h of scan(s, [])) { const a = at[h.index], b = at[h.index + h.value.length - 1] + 1; if (!hits.some((x) => a < x.index + x.value.length && x.index < b)) hits.push({ ...h, index: a, value: "x".repeat(b - a) }); }
  }
  return hits.map((h) => ({ ...h, value: src.slice(h.index, h.index + h.value.length) })).sort((a, b) => a.index - b.index);
}

/* ---------- The words of a page and where they are ---------- */
/** Lines of text, with every character tied to its place on the page. */
export function lay(its) {
  const groups = {}, chars = []; let text = "";
  for (const i of its) if (i.s.trim()) (groups[i.ang] ||= []).push(i);
  for (const ang of Object.keys(groups).sort((a, b) => Math.abs(a) - Math.abs(b))) {
    const a = (ang * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a), rs = [];
    for (const i of groups[ang]) i.u = i.x * c + i.y * s, i.v = -i.x * s + i.y * c;
    for (const i of groups[ang].sort((p, q) => p.v - q.v || p.u - q.u)) {
      let r = null; for (let k = rs.length - 1; k >= 0 && k > rs.length - 5; k--) if (Math.abs(rs[k].v - i.v) < Math.min(rs[k].size, i.size) * 0.45) { r = rs[k]; break; }
      if (!r) rs.push((r = { v: i.v, size: i.size, its: [] })); r.its.push(i);
    }
    for (const r of rs) {
      let end = null, last = null;
      for (const i of r.its.sort((p, q) => p.u - q.u)) {
        if (last && last.s === i.s && Math.abs(last.u - i.u) < 1.5) continue; // printed twice for a bold look
        if (last) { const g = i.u - end, gap = g > 1.3 * Math.max(6, Math.min(i.size, last.size)) ? "\t" : g > i.size * 0.16 || g < -i.size * 0.4 || i.ocr ? (i.ocr && g < i.size * 0.9 ? glue(text, i.s) : " ") : ""; text += gap; for (const _ of gap) chars.push(null); }
        i.span ||= spans(i); for (let k = 0; k < i.s.length; k++) chars.push([i, k]); text += i.s; end = Math.max(end ?? -1e9, i.u + i.w); last = i;
      }
      text += "\n"; chars.push(null);
    }
  }
  return { text, chars };
}
/** Boxes around characters a..b of a laid out page. */
function around(p, a, b, pad = 0) {
  const res = []; let cur = null;
  for (let n = a; n < b; n++) { const c = p.lay.chars[n]; if (!c) continue; if (cur && cur.i === c[0]) cur.b = c[1] + 1; else res.push((cur = { i: c[0], a: c[1], b: c[1] + 1 })); }
  const rects = res.map(({ i, a, b }) => {
    if (i.box) return { x: i.box.x - pad * 2, y: i.box.y - pad * 2, w: i.box.w + pad * 4, h: i.box.h + pad * 4, i };
    const pd = pad * i.size * (i.ang % 90 ? 0.25 : 0.12), [l0, l1] = i.span(a, b), u0 = l0 - pd, u1 = l1 + pd, t = (i.ang * Math.PI) / 180, c = Math.cos(t), s = Math.sin(t), up = -i.size * 0.92, dn = i.size * 0.28, q = [[u0, up], [u1, up], [u0, dn], [u1, dn]].map(([u, v]) => [i.x + u * c - v * s, i.y + u * s + v * c]);
    const x = Math.min(...q.map((k) => k[0])), y = Math.min(...q.map((k) => k[1])); return { x, y, w: Math.max(...q.map((k) => k[0])) - x, h: Math.max(...q.map((k) => k[1])) - y, i, pd, axis: i.ang % 180 === 0 ? 1 : i.ang % 90 === 0 ? 2 : 0 };
  });
  return rects.reduce((m, r) => { const l = m[m.length - 1]; if (l && r.axis !== 2 && Math.abs(l.y - r.y) < 3 && r.x - (l.x + l.w) < r.i.size * 1.6 && r.x >= l.x) { const y = Math.min(l.y, r.y); l.h = Math.max(l.y + l.h, r.y + r.h) - y; l.y = y; l.w = Math.max(l.x + l.w, r.x + r.w) - l.x; } else m.push(r); return m; }, []);
}
const meets = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;

async function readPage(v, p) {
  const { items: its } = await items(p.js, { fontsInfo: v.n <= 30 }), vp = p.js.getViewport({ scale: 1 }), T = vp.transform, at = (x, y) => [T[0] * x + T[2] * y + T[4], T[1] * x + T[3] * y + T[5]];
  if (its.length) await exact(p.js, its);
  for (const a of await p.js.getAnnotations().catch(() => [])) {
    const s = a.subtype === "Widget" && !a.password && !a.checkBox && !a.radioButton ? [].concat(a.fieldValue ?? "").join(" ") : a.subtype === "FreeText" ? a.contentsObj?.str : ""; if (!s || typeof s !== "string") continue;
    const [x0, y0] = at(a.rect[0], a.rect[1]), [x1, y1] = at(a.rect[2], a.rect[3]), box = { x: Math.min(x0, x1), y: Math.min(y0, y1), w: Math.abs(x1 - x0), h: Math.abs(y1 - y0) };
    s.split(/\r\n?|\n/).forEach((l) => l.trim() && its.push({ s: l, ...box, y: box.y + box.h * 0.75, size: Math.min(box.h * 0.7, 12), ang: 0, fam: "sans", box }));
  }
  p.its = its; p.lay = lay(its); p.scan = false;
  if (p.lay.text.replace(/\s/g, "").length < 12) { const { OPS } = await L.js(), q = await p.js.getOperatorList(); p.scan = q.fnArray.length > 80 || q.fnArray.some((f) => f === OPS.paintImageXObject || f === OPS.paintInlineImageXObject || f === OPS.paintImageMaskXObject); }
}

/* ---------- Writing the new file ---------- */
/** Set the two ends of a box in the clear paper next to the words, so that no sliver of a letter is left. pd: guessed margin, em: letter size. */
function clear(g, b, W, H, pd, em, tall) {
  const [p0, p1, q0, q1, P, Q] = tall ? ["y0", "y1", "x0", "x1", H, W] : ["x0", "x1", "y0", "y1", W, H], lim = Math.ceil(em * 0.6), from = Math.max(0, Math.floor(b[p0] - lim)), to = Math.min(P, Math.ceil(b[p1] + lim)), c0 = Math.max(0, Math.floor(b[q0])), c1 = Math.min(Q, Math.ceil(b[q1])), n = to - from, m = c1 - c0; if (n < 1 || m < 1) return b;
  const d = (tall ? g.getImageData(c0, from, m, n) : g.getImageData(from, c0, n, m)).data, ink = new Uint8Array(n);
  for (let i = 0; i < n; i++) { let lo = 255, hi = 0; for (let j = 0; j < m; j++) { const k = (tall ? i * m + j : j * n + i) * 4, l = (d[k] * 3 + d[k + 1] * 6 + d[k + 2]) / 10; if (l < lo) lo = l; if (l > hi) hi = l; } ink[i] = hi - lo > 40 ? 1 : 0; }
  const end = (raw, dir) => { // raw: where the first or last letter should stop
    const at = Math.round(raw) - from, blank = (i) => i < 0 || i >= n || !ink[i], gap = Math.max(2, em * 0.13), keep = Math.round(em * 0.1); let run = 0;
    for (let k = -Math.round(em * 0.15); k <= lim; k++) { run = blank(at + dir * k) ? run + 1 : 0; if (run >= gap) return from + at + dir * (k - Math.round(Math.min(gap, run) / 2) + (k > 0 || run > gap ? 0 : keep)); }
    for (let k = 0; k <= em * 0.35; k++) if (blank(at + dir * k)) return from + at + dir * k;
    return from + at + dir * Math.ceil(pd);
  };
  return { ...b, [p0]: end(b[p0] + pd, -1), [p1]: end(b[p1] - pd, 1) + 1 };
}
/** pages: viewer pages carrying lay; boxes(p) -> [{x,y,w,h,hit?,i?,edge?}]; gone(p) -> character ranges to leave out. */
export async function flatten(v, { boxes, gone, dpi, text, color, label, progress }) {
  const P = await L.lib(), doc = await P.PDFDocument.create({ updateMetadata: false }), ctx = doc.context; let font = null;
  const face = () => (font ||= (() => {
    // An empty font whose codes are the characters themselves: the words can be selected, but draw nothing.
    let map = "/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CMapName /T def /CMapType 2 def 1 begincodespacerange <0000> <FFFF> endcodespacerange\n"; const x4 = (n) => n.toString(16).padStart(4, "0").toUpperCase();
    for (let k = 0; k < 256; k += 64) { map += "64 beginbfrange\n"; for (let i = k; i < k + 64; i++) map += `<${x4(i * 256)}> <${x4(i * 256 + 255)}> <${x4(i * 256)}>\n`; map += "endbfrange\n"; }
    const uni = ctx.register(ctx.flateStream(map + "endcmap end end")), fd = ctx.register(ctx.obj({ Type: "FontDescriptor", FontName: "Blank", Flags: 4, FontBBox: [0, -250, 500, 900], ItalicAngle: 0, Ascent: 900, Descent: -250, CapHeight: 700, StemV: 80 }));
    const cid = ctx.register(ctx.obj({ Type: "Font", Subtype: "CIDFontType2", BaseFont: "Blank", CIDSystemInfo: { Registry: P.PDFString.of("Adobe"), Ordering: P.PDFString.of("Identity"), Supplement: 0 }, FontDescriptor: fd, DW: 500, CIDToGIDMap: "Identity" }));
    return ctx.register(ctx.obj({ Type: "Font", Subtype: "Type0", BaseFont: "Blank", Encoding: "Identity-H", DescendantFonts: [cid], ToUnicode: uni }));
  })());
  for (const p of v.pages) {
    progress?.(p.i / v.n, `Redrawing page ${p.i + 1} of ${v.n}`);
    const c = await render(p.js, { scale: dpi / 72 }), g = c.getContext("2d"), k = c.scale, bs = boxes(p), burnt = [], iw = c.width, ih = c.height, px = text && p.lay ? g.getImageData(0, 0, iw, ih).data : null;
    // Is there ink in this part of the page? Words that cannot be seen (under an old box, white on white, on a layer that is off, outside the page) must not come along as text.
    const ink = (q) => { const X = q.map((t) => t[0] * k), Y = q.map((t) => t[1] * k), x1 = Math.min(iw - 1, Math.floor(Math.max(...X))), y1 = Math.min(ih - 1, Math.floor(Math.max(...Y))); let lo = 255, hi = 0; for (let y = Math.max(0, Math.ceil(Math.min(...Y))); y <= y1; y++) for (let x = Math.max(0, Math.ceil(Math.min(...X))); x <= x1; x++) { const j = (y * iw + x) * 4, l = (px[j] * 3 + px[j + 1] * 6 + px[j + 2]) / 10; if (l < lo) lo = l; if (l > hi) hi = l; } return hi - lo > 24; };
    const visible = (a, b) => { for (let n = a; n < b; n++) { const [i, j] = p.lay.chars[n] || []; if (!i || i.ocr || !/[\p{L}\p{N}]/u.test(i.s[j])) continue; if (i.box) { const { x, y, w, h } = i.box; if (!ink([[x + w * 0.02 + 2, y + h * 0.15 + 1], [x + w * 0.98 - 2, y + h * 0.85 - 1]])) return false; continue; } const [l0, l1] = i.span(j, j + 1), e = i.size * 0.1, t = (i.ang * Math.PI) / 180, C = Math.cos(t), S = Math.sin(t); if (!ink([[l0 - e, -0.48], [l1 + e, -0.48], [l0 - e, -0.06], [l1 + e, -0.06]].map(([u, v]) => [i.x + u * C - v * i.size * S, i.y + u * S + v * i.size * C]))) return false; } return true; };
    for (const b of bs) {
      let q = { x0: b.x * k, y0: b.y * k, x1: (b.x + b.w) * k, y1: (b.y + b.h) * k }; if (b.axis) q = clear(g, q, c.width, c.height, b.pd * k, b.i.size * k, b.axis === 2);
      q = { x0: Math.max(0, Math.floor(q.x0)), y0: Math.max(0, Math.floor(q.y0)), x1: Math.min(c.width, Math.ceil(q.x1)), y1: Math.min(c.height, Math.ceil(q.y1)), hit: !!b.i }; if (q.x1 > q.x0 && q.y1 > q.y0) burnt.push(q);
    }
    for (const q of burnt) { g.fillStyle = color; g.fillRect(q.x0, q.y0, q.x1 - q.x0, q.y1 - q.y0); }
    if (label) for (const q of burnt) { const h = q.y1 - q.y0, w = q.x1 - q.x0; let s = Math.min(h * 0.62, 12 * k); g.font = `bold ${s}px Arial, sans-serif`; const tw = g.measureText(label).width; if (tw > w * 0.92) s *= (w * 0.92) / tw; if (s < 3.5 * k) continue; g.font = `bold ${s}px Arial, sans-serif`; const [r, gg, b] = rgbOf(color); g.fillStyle = r * 0.3 + gg * 0.6 + b * 0.1 > 0.55 ? "#000" : "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(label, q.x0 + w / 2, q.y0 + h / 2); }
    const im = await doc.embedJpg(await toBytes(c, "image/jpeg", 0.9)), page = doc.addPage([p.w, p.h]); c.width = c.height = 0;
    page.drawImage(im, { x: 0, y: 0, width: p.w, height: p.h });
    if (text && p.lay) {
      const out = gone(p), no = burnt.map((q) => ({ x: q.x0 / k, y: q.y0 / k, w: (q.x1 - q.x0) / k, h: (q.y1 - q.y0) / k, hit: q.hit })).concat(bs), f2 = (n) => +n.toFixed(2); let s = "";
      for (const m of p.lay.text.matchAll(/\S+/g)) {
        const a = m.index, b = a + m[0].length; if (out.some(([x, y]) => a < y && x < b)) continue; if (around(p, a, b).some((r) => { const e = r.i.size * 0.12, s = { x: r.x + e, y: r.y + e, w: r.w - 2 * e, h: r.h - 2 * e }; return no.some((q) => meets(q.i || q.hit ? s : r, q)); })) continue; if (/[\ud800-\udfff]/.test(m[0]) || !visible(a, b)) continue;
        const [i, k0] = p.lay.chars[a], [j, k1] = p.lay.chars[b - 1], [l0, l1] = i.span(k0, i === j ? k1 + 1 : i.s.length), x0 = i.box && !i.ocr ? 2 : l0, t = (i.ang * Math.PI) / 180, cs = Math.cos(t), sn = Math.sin(t), end = i === j ? l1 : (j.x - i.x) * cs + (j.y - i.y) * sn + j.span(0, k1 + 1)[1], wd = Math.max(0.5, end - x0);
        s += `/T ${f2(i.size)} Tf ${f2((wd / (m[0].length * 0.5 * i.size)) * 100)} Tz ${f2(cs)} ${f2(-sn)} ${f2(sn)} ${f2(cs)} ${f2(i.x + x0 * cs)} ${f2(p.h - i.y - x0 * sn)} Tm <${[...(hasRtl(m[0]) ? asDrawn(m[0]) : m[0])].map((h) => h.charCodeAt(0).toString(16).padStart(4, "0")).join("")}> Tj\n`;
      }
      if (s) { page.node.setFontDictionary(P.PDFName.of("T"), face()); page.node.addContentStream(ctx.register(ctx.flateStream(`BT 3 Tr\n${s}ET`))); }
    }
    await tick();
  }
  doc.setProducer("PDFBachat"); return doc.save({ addDefaultPage: false });
}

/* ---------- Tool ---------- */
const BOX = { t: "box" }, CALL = { email: "email address/email addresses", upi: "UPI ID/UPI IDs", gstin: "GSTIN/GSTINs", pan: "PAN/PANs", iban: "IBAN/IBANs", ifsc: "IFSC/IFSCs", voter: "voter ID/voter IDs", passport: "passport number/passport numbers", account: "bank account number/bank account numbers", card: "card number/card numbers", aadhaar: "Aadhaar number/Aadhaar numbers", ssn: "US SSN/US SSNs", mobile: "mobile number/mobile numbers", dob: "date of birth/dates of birth" };
const andList = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " : "") + l.at(-1);
export default {
  "redact-pdf": { mount(root, tool) {
    const opts = fields([{ id: "text", label: "Keep the rest of the text selectable", hint: "Words under a box are always left out. Turn off to save pictures only.", type: "check", def: true }, { id: "dpi", label: "Picture quality", type: "select", def: "200", options: [["150", "Small file (150 dpi)"], ["200", "Good (200 dpi)"], ["300", "Print (300 dpi)"]] }, { id: "color", label: "Box colour", type: "color", def: "#000000" }, { id: "label", label: "Words on the box", type: "text", placeholder: "None. Such as REDACTED" }]);
    const take = desk(root, tool, { title: "Mark what must go", action: "Remove for good and save", note: "The new file is built from scratch. Every page becomes a picture with the boxes painted in, so what was under them is not in the file any more. Hidden data, comments, links and form boxes are left behind too. Look through every page before you share it: names in photos, logos and handwriting are only covered if you draw a box.",
      async build(f, host, { s3 }) {
        const v = await viewer(f.bytes), hits = new Map(); let runs = 0, dead = false, busy = false;
        const ed = editor(v, { tools: ["select", "box"], noPics: true, flat: true, own: {
          tools: { select: { name: "Move", hint: "Move or resize the boxes you drew. Click a found item to mark or unmark it." }, box: { name: "Draw box", how: "drag", stay: true, keep: true, noclick: true, hint: "Drag over anything to hide it. Click a found item to mark or unmark it.", make: (o) => ({ ...o, ...BOX }) } },
          types: { box: { name: "Box", min: 3, handles: ["nw", "n", "ne", "e", "se", "s", "sw", "w"], props: () => [], view: () => [el("i.rb")] } } } });
        const wordsIn = el("textarea", { rows: "3", placeholder: "One per line, such as a name", "aria-label": "Words to find" }), whole = el("input", { type: "checkbox" }), rx = el("input", { type: "checkbox" }), bad = el("p.bad", { hidden: true, role: "alert" }), found = el("div.rd-list"), st = el("p.small", { role: "status" }), m = meter({ stop: true });
        const langs = langSelect({ "aria-label": "Language on the page", onchange: () => keepLang(langs.value) }, { before: true }), scanB = el("button.btn.ghost.small", { type: "button", onclick: readScans }, "Read the scanned pages"), scanT = el("p.small"), scan = el("div.rd-scan", { hidden: true }, scanT, el("p.acts", {}, langs, scanB), m.box);
        const all = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: () => { const on = [...hits.values()].some((h) => !h.on); hits.forEach((h) => (h.on = on)); show(); } });
        const side = el("aside.rd-side", {}, el("h3", {}, "Find words"), wordsIn, el("label.ckl", {}, whole, el("span", {}, "Whole words only")), el("label.ckl", {}, rx, el("span", {}, "Each line is a pattern (regular expression)")), bad, el("p.acts", {}, el("button.btn.small", { type: "button", onclick: find }, "Find and mark")), el("div.rd-h", {}, el("h3", {}, "Found on the pages"), all), st, scan, found);
        host.append(el("div.rd", {}, side, ed.box)); ed.setTool(matchMedia("(pointer:coarse)").matches ? "select" : "box"); s3.querySelector(".note").after(opts.box);
        const paint = () => { v.box.style.setProperty("--rb", opts.val.color); }; paint(); opts.box.addEventListener("input", paint);

        const queries = [];
        function add(p, type, label, value, a, b, on) { const k = `${p.i}:${a}:${b}`, old = hits.get(k); if (old) { old.on ||= on; return; } hits.set(k, { k, p: p.i, type, label, value, a, b, on, rects: around(p, a, b, 1) }); }
        function scanPage(p) { for (const h of detect(p.lay.text)) add(p, h.type, h.label, h.value, h.index, h.index + h.value.length, marked.has(h.type)); for (const q of queries) seek(p, q); }
        const marked = new Set();
        function seek(p, q) { let n = 0; for (const x of p.lay.text.matchAll(q.re)) if (x[0].trim()) { n++; const cut = x[0].length - x[0].trimStart().length; add(p, "find:" + q.src, "“" + q.src + "”", x[0].trim(), x.index + cut, x.index + cut + x[0].trim().length, true); } return n; }
        function find() {
          bad.hidden = true; const ls = wordsIn.value.split("\n").map((s) => s.trim()).filter(Boolean), miss = []; let n = 0;
          if (!ls.length) { bad.textContent = "Type a word or a name first."; bad.hidden = false; return; }
          for (const src of ls) {
            let re; try { re = rx.checked ? new RegExp(src, "giu") : new RegExp((whole.checked ? "(?<![\\p{L}\\p{M}\\p{N}])" : "") + src.replace(/[.*+?^${}()|[\]\\\/-]/g, "\\$&").replace(/\\-/g, "-").replace(/\s+/g, "\\s+") + (whole.checked ? "(?![\\p{L}\\p{M}\\p{N}])" : ""), "giu"); } catch { bad.textContent = `“${src}” is not a valid pattern.`; bad.hidden = false; continue; }
            const q = { src, re }; if (!queries.some((x) => String(x.re) === String(re))) queries.push(q); let k = 0; for (const p of v.pages) if (p.lay) k += seek(p, q); n += k; if (!k) miss.push("“" + src + "”");
          }
          if (miss.length) { bad.textContent = `Not found: ${miss.join(", ")}.${v.pages.some((p) => p.scan) ? " Some pages are scans: read them first." : " Check the spelling, or draw a box."}`; bad.hidden = false; }
          if (n) { const h = [...hits.values()].find((x) => x.type === "find:" + ls[0]); if (h) v.goto(h.p, h.rects[0]?.y); } show();
        }
        const boxOf = (h, z) => h.rects.map((r) => { const n = el("i.hit" + (h.on ? ".on" : ""), { title: `${h.label}: ${h.value}`, style: { left: r.x + "px", top: r.y + "px", width: r.w + "px", height: r.h + "px" } }); n.hit = h; return n; });
        const drawPage = (p) => { p.under.replaceChildren(...[...hits.values()].filter((h) => h.p === p.i).flatMap(boxOf)); };
        v.listen("near", drawPage); v.stage.addEventListener("click", (e) => { if (e.detail > 1) return; const n = document.elementsFromPoint(e.clientX, e.clientY).find((x) => x.hit); if (n && !moved) { n.hit.on = !n.hit.on; show(); } });
        let moved = false, sx = 0, sy = 0; v.stage.addEventListener("pointerdown", (e) => { moved = false; sx = e.clientX; sy = e.clientY; }, true); v.stage.addEventListener("pointermove", (e) => { if (Math.hypot(e.clientX - sx, e.clientY - sy) > 5) moved = true; }, true);
        const open = new Set();
        function show() {
          const by = new Map(); for (const h of hits.values()) by.set(h.type, [...(by.get(h.type) || []), h]); const list = [...by.values()].sort((a, b) => a[0].type.startsWith("find") - b[0].type.startsWith("find") || b.length - a.length).reverse();
          const hot = document.activeElement?.dataset?.k;
          found.replaceChildren(...list.map((hs) => {
            const on = hs.filter((h) => h.on).length, t = hs[0].type, box = el("input", { type: "checkbox", "data-k": t, "aria-label": `Mark all: ${hs[0].label}`, checked: on === hs.length, onchange: () => { const x = box.checked; hs.forEach((h) => (h.on = x)); x ? marked.add(t) : marked.delete(t); show(); } }); box.indeterminate = on > 0 && on < hs.length;
            return el("details", { open: open.has(t), ontoggle: (e) => (e.target.open ? open.add(t) : open.delete(t)) }, el("summary", {}, box, el("b", {}, hs[0].label), el("span", {}, on ? `${on} of ${hs.length} marked` : String(hs.length))), el("ul", {}, hs.slice().sort((a, b) => a.p - b.p || a.a - b.a).slice(0, 300).map((h) => el("li", {}, el("label", {}, el("input", { type: "checkbox", checked: h.on, "data-k": h.k, onchange: (e) => { h.on = e.target.checked; show(); } }), el("span", {}, h.value)), el("button.lnk", { type: "button", "aria-label": `Show on page ${h.p + 1}`, onclick: () => v.goto(h.p, h.rects[0]?.y, h.rects[0]?.x) }, "Page " + (h.p + 1))))));
          }));
          if (hot) found.querySelector(`[data-k="${CSS.escape(hot)}"]`)?.focus();
          v.pages.forEach((p) => (p.near || p.under.firstChild) && drawPage(p)); all.hidden = !hits.size; all.textContent = [...hits.values()].some((h) => !h.on) ? `Mark all ${hits.size}` : "Unmark all";
          if (!busy) st.textContent = hits.size ? "Tick what should go. Boxes are see-through here so that you can check them. They are solid in the saved file." : v.pages.every((p) => p.scan) ? "These pages are pictures, so their words cannot be searched yet." : "No PAN, Aadhaar, phone numbers or similar details were found. Look for names and addresses yourself.";
          const sc = v.pages.filter((p) => p.scan && !p.read).length; scan.hidden = !sc && m.box.hidden; scanT.hidden = !sc; scanT.textContent = `${plural(sc, "page")} ${sc === 1 ? "has" : "have"} no text of ${sc === 1 ? "its" : "their"} own. Reading ${sc === 1 ? "it" : "them"} takes a few seconds a page, on this device. Reading scans can miss things, so check by eye.`;
        }
        async function readScans() {
          scanB.disabled = true; busy = true; let w;
          try {
            m.set(0.02, "Starting the text reader…"); w = await ocr(langs.value); const todo = v.pages.filter((p) => p.scan && !p.read); let n = 0;
            for (const p of todo) {
              m.set(n / todo.length, `Reading page ${p.i + 1}`); const c = await render(p.js, { scale: 200 / 72 }), k = c.scale, { data } = await w.recognize(c, {}, { blocks: true, text: false }); if (dead) return;
              p.its = p.its.concat(ocrWords(data).map((x) => { const h = (x.line.y1 - x.line.y0) / k, y = x.base ? x.base.y0 + ((x.base.y1 - x.base.y0) * ((x.x0 + x.x1) / 2 - x.base.x0)) / (x.base.x1 - x.base.x0 || 1) : x.y1; return { s: x.s, x: x.x0 / k, y: y / k, w: (x.x1 - x.x0) / k, size: Math.max(4, h * 0.85), ang: 0, fam: "sans", ocr: true, box: { x: x.x0 / k, y: x.y0 / k, w: (x.x1 - x.x0) / k, h: (x.y1 - x.y0) / k } }; }));
              p.lay = lay(p.its); p.read = true; for (const [key, h] of hits) if (h.p === p.i) hits.delete(key); scanPage(p); n++; c.width = 0; show();
            }
            m.done();
          } catch (e) { m.fail(e); } finally { w?.terminate(); scanB.disabled = false; busy = false; show(); }
        }
        (async () => { busy = true; for (const p of v.pages) { if (dead) return; try { await readPage(v, p); scanPage(p); } catch (e) { console.warn(e); p.lay = { text: "", chars: [] }; p.its = []; p.scan = true; } st.textContent = `Reading page ${p.i + 1} of ${v.n}`; if (p.i % 25 === 24) show(), (st.textContent = `Reading page ${p.i + 1} of ${v.n}`); } busy = false; show(); ready(); })(); let ready; const done = new Promise((r) => (ready = r));
        const rest = () => [...hits.values()].filter((h) => !h.on && !h.rects.every((r) => [...ed.objs.filter((x) => x.p === h.p), ...[...hits.values()].filter((x) => x.on && x.p === h.p).flatMap((x) => x.rects)].some((b) => r.x > b.x - 2 && r.y > b.y - 2 && r.x + r.w < b.x + b.w + 2 && r.y + r.h < b.y + b.h + 2)));
        const markRest = () => { rest().forEach((h) => (h.on = true)); show(); st.textContent = "They are marked now. Look through the list, then press “Remove for good and save” again."; const h = side.querySelector(".rd-h h3"); h.tabIndex = -1; h.focus({ preventScroll: true }); h.scrollIntoView({ block: "center" }); };
        return { v, ed, hits, done, opts, rest, markRest, sig: () => [...hits.values()].filter((h) => h.on).map((h) => h.k).sort().join() + JSON.stringify(opts.val), destroy() { dead = true; opts.box.remove(); v.destroy(); }, get dirty() { return ed.dirty || [...hits.values()].some((h) => h.on && !h.saved); }, clean() { ed.clean(); hits.forEach((h) => (h.saved = true)); } };
      },
      async save({ v, ed, hits, done, opts, rest, markRest }, f, progress) {
        await done; const on = [...hits.values()].filter((h) => h.on); if (!on.length && !ed.objs.length) throw new UserError("Nothing is marked yet. Draw a box, or tick something that was found.");
        const o = opts.val, bytes = await flatten(v, { dpi: +o.dpi, text: o.text, color: o.color, label: o.label.trim(), progress: (p, t) => progress(p * 0.94, t), boxes: (p) => [...on.filter((h) => h.p === p.i).flatMap((h) => h.rects), ...ed.objs.filter((x) => x.p === p.i)], gone: (p) => on.filter((h) => h.p === p.i).map((h) => [h.a, h.b]) });
        progress(0.95, "Checking the new file"); const sq = (s) => s.replace(/\s+/g, "").toLowerCase(), d = await openJs(bytes), left = new Map();
        const vals = [...new Set(on.map((h) => sq(h.value)))];
        for (let i = 1; i <= d.numPages; i++) { const s = sq((await (await d.getPage(i)).getTextContent()).items.map((x) => x.str).join("")); for (const x of vals) if (s.includes(x)) left.set(x, [...(left.get(x) || []), i]); }
        await d.loadingTask.destroy();
        const base = stem(f.name), leak = detect(base.replace(/[_-]+/g, " ")).length || vals.some((x) => x.length > 3 && sq(base.replace(/[_-]+/g, "")).includes(x));
        const byType = new Map(); for (const h of rest()) byType.set(h.type, [...(byType.get(h.type) || []), h]);
        const known = [...byType].map(([t, l]) => (CALL[t] ? `${l.length} ${CALL[t].split("/")[+(l.length > 1)]}` : `${l.length} ${l.length > 1 ? "places" : "place"} with ${l[0].label}`)), n = [...byType.values()].flat().length, unread = v.pages.filter((p) => p.scan && !p.read).length;
        const warn = [known.length ? `Still readable: ${andList(known)} that you did not mark.` : "", left.size ? `Still readable elsewhere in the file, because it was not marked there: ${[...left].map(([x, p]) => `“${on.find((h) => sq(h.value) === x).value}” (page ${p.join(", ")})`).join(", ")}.` : ""].filter(Boolean);
        const say = [left.size || !on.length || !o.text ? (o.text ? "" : "The new file holds pictures only, with no text.") : vals.length === 1 ? "The value you marked cannot be found in the text of the new file." : `None of the ${vals.length} values you marked can be found in the text of the new file.`, "Only what you marked was removed. Look at every page for anything you missed.", unread ? `${unread === 1 ? "1 page is a picture that was" : `${unread} pages are pictures that were`} not read here, so nothing on ${unread === 1 ? "it was" : "them was"} searched.` : "", leak ? "The old file name held private details, so the new one has a plain name." : "", "Keep the original somewhere safe: this cannot be undone in the new file."].filter(Boolean).join(" ");
        return { outs: [out(leak ? "redacted.pdf" : base + "-redacted.pdf", bytes, { seen: seen([...on.flatMap((h) => h.rects.map((r) => ({ ...r, p: h.p }))), ...ed.objs].map((x) => ({ p: x.p, x: x.x, y: x.y, w: x.w, h: x.h, W: v.pages[x.p].w, H: v.pages[x.p].h })), "Hidden") })], html: el("div", {}, warn.map((t, i) => el("div.rd-warn", {}, el("p", {}, t), i === 0 && n > 0 && el("p.acts", {}, el("button.btn.ghost.small", { type: "button", onclick: markRest }, n === 1 ? "Mark it" : "Mark them")))), el("p.small", {}, say)) };
      } });
    return { take };
  } },
};
