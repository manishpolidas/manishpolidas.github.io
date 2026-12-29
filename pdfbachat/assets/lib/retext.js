// New text behind a page: reads its picture, takes the wrong text out of reach of copying and puts the words that were read in its place. What is seen does not change. Used by broken.js.
import { L, openLib, openJs, savePdf, gc, render, ocrWords, tick } from "./core.js";
import { ghostFont, ghostText } from "./ops-optimise.js";
import { clean } from "./words.js";
import { letters, odd, like, script } from "./copyable.js";

const over = (a, b) => { const w = Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0), h = Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0); return w > 0 && h > 0 ? (w * h) / ((a.x1 - a.x0) * (a.y1 - a.y0)) : 0; };
/** Reads one page. p: a page of look(), all: replace every font, also the good ones. -> {rot, scale, words, conf} in pixels of a picture at that scale, turned by rot */
export async function read(raw, p, w, all) {
  await w.setParameters({ tessedit_pageseg_mode: "3", user_defined_dpi: "300" });
  const keep = all ? [] : p.its.filter((i) => i.s.trim() && !p.bad?.has(i.f)), go = async (rot, better, k = 1) => {
    const c = await render(raw, { scale: Math.min(300 / 72, 3600 / Math.max(p.w, p.h)) * k, rotation: rot }), scale = c.scale; if (better) clean(c); const { data } = await w.recognize(c, {}, { blocks: true }); c.width = c.height = 0;
    const good = keep.map((i) => ({ x0: i.x * scale, x1: (i.x + i.w) * scale, y0: (i.y - i.size * 0.8) * scale, y1: (i.y + i.size * 0.22) * scale })), all = ocrWords(data).map((x, k) => ({ ...x, k })).filter((x) => x.s.trim() && x.x1 > x.x0 && x.y1 > x.y0), sure = new Map(); for (const x of all) { const q = sure.get(x.line) || [0, 0], l = letters(x.s); q[0] += x.conf * l; q[1] += l; sure.set(x.line, q); }
    // A doubtful word in a line that was read well stays, so that no word goes missing. Accents of large letters are sometimes read as a line of their own.
    const words = all.filter((x) => (x.conf > 10 || (letters(x.s) > 1 && sure.get(x.line)[0] > sure.get(x.line)[1] * 60)) && !all.some((o) => o.line !== x.line && (o.y1 - o.y0) > (x.y1 - x.y0) * 1.8 && over(x, o) > 0.5) && !good.some((g) => over(x, g) > 0.5));
    // A word at the end of a line may be gone: the last one that is left ends it.
    words.forEach((x, i) => { x.last = words[i + 1]?.line !== x.line; }); const n = words.reduce((s, x) => s + letters(x.s), 0); return { rot, scale, words, n, conf: n ? words.reduce((s, x) => s + x.conf * letters(x.s), 0) / n : 0 };
  };
  let r = await go(p.rot); const poor = () => r.n < 8 || r.conf < 70; if (poor()) { const q = await go(p.rot, true); if (q.conf * q.n > r.conf * r.n * 1.1) r = q; }
  // Perhaps the paper lay on its side. Only where no good text says which way is up.
  if (!keep.length && !p.n && (r.n < 8 || r.conf < 62)) for (const by of [90, 270, 180]) { const rot = (p.rot + by) % 360, q = await go(rot, false, 0.7); if (q.conf > Math.max(55, r.conf) && q.conf * q.n > r.conf * r.n * 1.2) { r = await go(rot); break; } }
  // Another script read as English gives words of no language, often without much doubt.
  const t = r.words.map((x) => x.s).join(" "), lost = script(t) === "Latin" && letters(t) > 30 && (odd(t) > 0.3 || like(t) < 0.2); return { ...r, ok: r.n > 2 && r.conf >= 55 && !lost };
}

/* ---------- The old text ---------- */
const bare = (n) => String(n || "").replace(/[^A-Za-z0-9+]/g, "");
/** A table that says "space" for every code of a font. The shapes are still drawn, but there is nothing left to copy. */
function blank(C, two) {
  const hx = (n, k) => n.toString(16).padStart(k, "0").toUpperCase(), row = "[" + "<0020>".repeat(256) + "]"; let s = `/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CMapName /Blank def\n/CMapType 2 def\n1 begincodespacerange\n<${two ? "0000" : "00"}> <${two ? "FFFF" : "FF"}>\nendcodespacerange\n`;
  if (two) for (let i = 0; i < 256; i += 64) { s += "64 beginbfrange\n"; for (let j = i; j < i + 64; j++) s += `<${hx(j, 2)}00> <${hx(j, 2)}FF> ${row}\n`; s += "endbfrange\n"; } else s += `1 beginbfrange\n<00> <FF> ${row}\nendbfrange\n`;
  return C.register(C.flateStream(s + "endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend"));
}
/** Makes a function that hushes the fonts named in bad (or all of them) on one page. */
function husher(doc) {
  const P = gc.P, C = doc.context, N = (k) => P.PDFName.of(k), dict = (v) => { const d = C.lookup(v); return d instanceof P.PDFDict ? d : null; }, made = new Map(), blanks = {};
  const names = (f) => { const kid = f.get(N("DescendantFonts")) && C.lookup(f.get(N("DescendantFonts"))), k = kid instanceof P.PDFArray ? dict(kid.get(0)) : null; return [f.get(N("BaseFont")), ...[f, k].map((x) => x && dict(x.get(N("FontDescriptor")))?.get(N("FontName")))].map((x) => bare(x?.decodeText?.())).concat(C.lookup(f.get(N("Subtype"))) === N("Type3") ? "Type3" : []).filter(Boolean); };
  const font = (v, bad) => {
    const f = dict(v); if (!f || (bad && !names(f).some((n) => bad.has(n)))) return v; const key = v instanceof P.PDFRef ? v.tag : f; if (made.has(key)) return made.get(key);
    const two = f.get(N("Subtype")) === N("Type0"), g = f.clone(C); g.set(N("ToUnicode"), (blanks[two] ||= blank(C, two))); const r = C.register(g); made.set(key, r); return r;
  };
  const stream = (s) => { let t = ""; const b = P.decodePDFRawStream(s).decode(); for (let k = 0; k < b.length; k += 8192) t += String.fromCharCode(...b.subarray(k, k + 8192)); return t; };
  /** Real text noted beside joined letters is copied by some readers, so it goes too, where it belongs to a font that is hushed. */
  const notes = (code, hit) => {
    if (!code.includes("/ActualText")) return code; let now = false;
    return code.replace(/\/([^\s/[\]()<>{}%]+)\s+-?[\d.]+\s+Tf\b|\/ActualText\b(?=([\s\S]{0,4000}?)\bEMC\b)/g, (x, f, rest, at) => { if (f != null) { now = hit.has(f); return x; } const own = rest?.match(/\/([^\s/[\]()<>{}%]+)\s+-?[\d.]+\s+Tf\b/); return (own ? hit.has(own[1]) : now) ? "/ActualGone" : x; });
  };
  const bytes = (s) => Uint8Array.from(s, (c) => c.charCodeAt(0));
  /** Resources with hushed fonts. hit: collects the names used for them here. */
  const res = (r, bad, hit, deep) => {
    const o = r.clone(C), fs = dict(r.get(N("Font"))), xs = dict(r.get(N("XObject")));
    if (fs) { const n = fs.clone(C); for (const [k, v] of fs.entries()) { const g = font(v, bad); if (g !== v) { n.set(k, g); hit.add(k.decodeText()); } } o.set(N("Font"), n); }
    if (xs && deep < 6) { const n = xs.clone(C); for (const [k, v] of xs.entries()) { const g = form(v, bad, o, hit, deep + 1); if (g !== v) n.set(k, g); } o.set(N("XObject"), n); }
    return o;
  };
  const form = (v, bad, up, upHit, deep) => {
    const s = C.lookup(v); if (!(s instanceof P.PDFRawStream) || s.dict.get(N("Subtype")) !== N("Form")) return v; const own = dict(s.dict.get(N("Resources"))), key = `${v.tag}|${bad ? [...bad].sort() : "*"}`; if (made.has(key)) return made.get(key);
    made.set(key, v); const d = s.dict.clone(C), hit = own ? new Set() : upHit; if (own) d.set(N("Resources"), res(own, bad, hit, deep)); let body = s.contents;
    try { const was = stream(s), now = notes(was, hit); if (now !== was) { const z = C.flateStream(bytes(now)); body = z.contents; d.set(N("Filter"), z.dict.get(N("Filter"))); d.delete(N("DecodeParms")); } } catch (e) { console.warn(e); }
    const r = C.register(P.PDFRawStream.of(d, body)); made.set(key, r); return r;
  };
  return (page, bad) => {
    const set = bad && new Set([...bad].map(bare)), hit = new Set(), r = page.node.Resources(); if (!r) return; page.node.set(N("Resources"), res(r, set, hit, 0));
    const c = page.node.Contents(), l = !c ? [] : c instanceof P.PDFArray ? c.asArray().map((x) => C.lookup(x)) : [c];
    try { const was = l.map((s) => (s instanceof P.PDFRawStream ? stream(s) : "")).join("\n"), now = notes(was, hit); if (now !== was && l.every((s) => s instanceof P.PDFRawStream)) page.node.set(N("Contents"), C.obj([C.register(C.flateStream(bytes(now)))])); } catch (e) { console.warn(e); }
  };
}

/* ---------- The new file ---------- */
/** Do two pictures of a page look the same? */
async function same(a, b) {
  const get = async (pg) => { const c = await render(pg, { width: 700 }), d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data; c.width = 0; return d; }, x = await get(a), y = await get(b); if (x.length !== y.length) return false; let n = 0;
  for (let i = 0; i < x.length; i += 4) if (Math.abs(x[i] - y[i]) + Math.abs(x[i + 1] - y[i + 1]) + Math.abs(x[i + 2] - y[i + 2]) > 150) n++; return n < x.length / 4 / 2000;
}
/** pages: [{p, r: from read(), all}] -> {bytes, doc, seen: for doubt.js, left: numbers of pages that would have looked different and were not touched} */
export async function build(file, js, pages, set) {
  gc.P = await L.lib(); const { degrees } = gc.P, left = []; let list = pages;
  for (let go = 0; ; go++) {
    set(0.05, "Putting the new text behind the pages"); const doc = await openLib(file.bytes), ps = doc.getPages(), hush = husher(doc), seen = []; let font;
    for (const [k, { p, r, all }] of list.entries()) {
      const words = r.words.map((x) => ({ ...x })); // the check of doubtful words writes into them
      const pg = ps[p.i], was = pg.getRotation().angle; if (p.n) hush(pg, all ? null : p.bad); pg.setRotation(degrees(r.rot)); const put = await ghostText(doc, pg, (font ||= ghostFont(doc)), words, r.scale); pg.setRotation(degrees(was));
      if (((was % 360) + 360) % 360 === r.rot) seen.push({ i: p.i, words, scale: r.scale, put, at: 0 }); if (k % 5 === 4) { set(0.05 + (k / list.length) * 0.35); await tick(); }
    }
    const bytes = await savePdf(doc); if (go > 1 || !list.length) return { bytes, doc, seen, left };
    const d = await openJs(bytes), odd = []; try { for (const [k, { p }] of list.entries()) { set(0.45 + (k / list.length) * 0.55, "Checking that the pages look the same"); const a = await js.getPage(p.i + 1), b = await d.getPage(p.i + 1); if (!(await same(a, b))) odd.push(p.i); b.cleanup(); } } finally { await d.loadingTask.destroy(); }
    if (!odd.length) return { bytes, doc, seen, left }; left.push(...odd); list = list.filter((x) => !odd.includes(x.p.i));
  }
}
