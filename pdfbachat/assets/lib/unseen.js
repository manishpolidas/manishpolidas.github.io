// Words that can be found and copied, where letters are drawn as pictures: the same words lie unseen over the picture, each as wide as it is drawn.
// The font draws nothing and its codes are the letters themselves. It is written once for each file.
import { L, el, undirected, asDrawn, hasRtl, startsRtl } from "./core.js";

/** Letters twice as wide as the others, and the space. Signs above and below other letters (THIN) take hardly any room: some readers count them as nothing. units() has to count as these say. */
const WIDE = [0x20, 0x20, 250, 0x3001, 0x30ff, 1000, 0x3400, 0x9fff, 1000, 0xac00, 0xd7a3, 1000, 0xd800, 0xdfff, 1000, 0xff01, 0xff60, 1000], THIN = /\p{Mn}/u, BROAD = /[\u3001-\u30ff\u3400-\u9fff\uac00-\ud7a3\uff01-\uff60]|[\ud800-\udbff][\udc00-\udfff]/g;
const units = (s) => { let n = 0; for (const c of s) n += c === " " ? 0.25 : THIN.test(c) ? 0.02 : c.length > 1 ? 1 : 0.5; return n + (s.match(BROAD)?.filter((c) => c.length < 2).length || 0) / 2; };
const hx = (n) => n.toString(16).padStart(4, "0"), n2 = (v) => +v.toFixed(2), n4 = (v) => +v.toFixed(4);

const made = new WeakMap(), keys = new WeakMap();
/** The shapes: a line without thickness from corner to corner of the place of a letter. Nothing can be drawn from it, but readers learn how high and wide a letter is. Without it the browser finds a word and marks nothing. */
const SIZES = [500, 500, 1000, 20, 250];
function shapes() {
  const u16 = (...a) => a.flatMap((x) => [(x >> 8) & 255, x & 255]), u32 = (...a) => a.flatMap((x) => [(x >>> 24) & 255, (x >>> 16) & 255, (x >>> 8) & 255, x & 255]), n = SIZES.length, name = u16(...[..."Unseen"].map((c) => c.charCodeAt(0)));
  const T = {
    cmap: [...u16(0, 1, 3, 1), ...u32(12), ...u16(4, 24, 0, 2, 2, 0, 0, 0xffff, 0, 0xffff, 1, 0)], glyf: SIZES.flatMap((w) => [...u16(1, 0, -200, w, 800, 2, 0), 1, 1, 1, ...u16(0, w, -w / 2, -200, 1000, -500), 0, 0, 0]),
    head: [...u32(0x10000, 0x10000, 0, 0x5f0f3cf5), ...u16(3, 1000), ...Array(16).fill(0), ...u16(0, -200, 1000, 800, 0, 8, 2, 0, 0)], hhea: [...u32(0x10000), ...u16(800, -200, 0, 1000, 0, 0, 1000, 1, 0, 0, 0, 0, 0, 0, 0, n)],
    hmtx: SIZES.flatMap((w) => u16(w, 0)), loca: u16(...Array.from({ length: n + 1 }, (_, i) => i * 16)), maxp: [...u32(0x10000), ...u16(n, 3, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)],
    name: [...u16(0, 1, 18, 3, 1, 0x409, 6, name.length, 0), ...name], post: [...u32(0x30000, 0), ...u16(0, 0), ...u32(1, 0, 0, 0, 0)],
  };
  const tags = Object.keys(T), start = 12 + 16 * tags.length, sum = (b) => { let v = 0; for (let i = 0; i < b.length; i++) v = (v + (b[i] << (24 - (i % 4) * 8))) >>> 0; return v; }, head = [...u32(0x10000), ...u16(tags.length, 128, 3, tags.length * 16 - 128)], body = []; let at = 0;
  for (const t of tags) { if (t === "head") at = start + body.length; head.push(...[...t].map((c) => c.charCodeAt(0)), ...u32(sum(T[t]), start + body.length, T[t].length)); body.push(...T[t]); while (body.length % 4) body.push(0); }
  const all = [...head, ...body]; all.splice(at + 8, 4, ...u32((0xb1b0afba - sum(all)) >>> 0)); return new Uint8Array(all);
}
/** What the codes mean. rare: the letters that need two codes (emoji, some Chinese), each has got one from the range that is never a letter by itself. */
function table(rare) {
  const l = []; for (let b = 0; b < 256; b++) if (b < 0xd8 || b > 0xdf) l.push(`<${hx(b << 8)}> <${hx((b << 8) | 255)}> <${hx(b << 8)}>`);
  const many = (a, what) => { let s = ""; for (let i = 0; i < a.length; i += 100) { const q = a.slice(i, i + 100); s += `${q.length} begin${what}\n${q.join("\n")}\nend${what}\n`; } return s; };
  return `/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n/CMapName /Unseen def\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n${many(l, "bfrange")}${many([...rare].map(([c, n]) => `<${hx(n)}> <${hx(c.charCodeAt(0))}${hx(c.charCodeAt(1))}>`), "bfchar")}endcmap\nCMapName currentdict /CMap defineresource pop\nend\nend`;
}
/** The font of this file: {ref, on(page) gives it to a page, codes(text)}. */
export async function unseenFont(doc) {
  if (made.has(doc)) return made.get(doc);
  const P = await L.lib(); if (made.has(doc)) return made.get(doc); const C = doc.context, S = P.PDFString.of, rare = new Map(), thin = new Set(), map = C.register(C.flateStream(table(rare)));
  const file = shapes(), glyph = new Uint8Array(131072); for (let i = 1; i < glyph.length; i += 2) glyph[i] = 1; for (let c = 0x300; c < 0xfe30; c++) if (THIN.test(String.fromCharCode(c))) glyph[c * 2 + 1] = 3; for (let i = 0; i < WIDE.length; i += 3) for (let c = WIDE[i]; c <= WIDE[i + 1]; c++) glyph[c * 2 + 1] = SIZES.indexOf(WIDE[i + 2]);
  const about = C.register(C.obj({ Type: "FontDescriptor", FontName: "Unseen", Flags: 4, FontBBox: [0, -200, 1000, 800], ItalicAngle: 0, Ascent: 800, Descent: -200, CapHeight: 700, StemV: 80, FontFile2: C.register(C.flateStream(file, { Length1: file.length })) }));
  const kid = C.obj({ Type: "Font", Subtype: "CIDFontType2", BaseFont: "Unseen", CIDSystemInfo: { Registry: S("Adobe"), Ordering: S("Identity"), Supplement: 0 }, FontDescriptor: about, DW: 500, W: WIDE, CIDToGIDMap: C.register(C.flateStream(glyph)) });
  const font = { on: (page) => page.node.setFontDictionary(P.PDFName.of("Unseen"), font.ref), ref: C.register(C.obj({ Type: "Font", Subtype: "Type0", BaseFont: "Unseen", Encoding: "Identity-H", DescendantFonts: [C.register(kid)], ToUnicode: map })),
    /** One code for each letter, in hex. */
    codes(s) {
      const n = rare.size, m = thin.size, l = [...s].map((c) => { if (THIN.test(c) && c.length < 2) thin.add(c.charCodeAt(0)); if (c.length < 2) { const u = c.charCodeAt(0); return hx(u >= 0xd800 && u < 0xe000 ? 0xfffd : u); } if (!rare.has(c)) { if (rare.size > 2047) return hx(0xfffd); rare.set(c, 0xd800 + rare.size); } return hx(rare.get(c)); });
      if (thin.size > m) kid.set(P.PDFName.of("W"), C.obj([...WIDE, ...[...thin].flatMap((c) => [c, c, 20])])); if (rare.size > n) C.assign(map, C.flateStream(table(rare))); return l;
    } };
  made.set(doc, font); return font;
}

/** Words of a line, [{s, x, w, last}], last: a space may follow. -> groups that are written in one go, [{ws, after: a space follows, before: one leads}], from left to right as on the paper, which is the order readers want for Arabic and Hebrew too. */
export function grouped(ws) {
  const l = ws.filter((w) => w.w > 0).sort((a, b) => a.x - b.x).map((w) => ({ ...w, rtl: hasRtl(w.s) })), res = [];
  for (let i = 0; i < l.length; ) {
    let e = i; if (!l[i].rtl) while (!l[e].last && l[e + 1] && !l[e + 1].rtl) e++;
    const g = l.slice(i, e + 1), n = l[e + 1]; res.push({ ws: g.map((w) => ({ ...w, s: w.rtl ? asDrawn(w.s) : w.s })), after: !!n && n.x - l[e].x - l[e].w > 0.1 }); i = e + 1;
  }
  return res;
}
const known = new Map();
/** Where the words of a line stand when a browser draws it, for letters of size 1. style and fam: the CSS font. */
export function wordsAt(text, { style = "", fam }) {
  const key = [style, fam, text].join("|"); if (known.has(key)) return known.get(key);
  const t = undirected(text).replace(/\s/g, " "), box = el("span"), node = document.createTextNode(t), range = document.createRange(), l = [];
  box.style.cssText = `all:initial;position:fixed;left:0;top:-999px;visibility:hidden;white-space:pre;direction:${startsRtl(t) ? "rtl" : "ltr"};font:${style} 100px ${fam}`; box.append(node); document.body.append(box);
  try {
    const x0 = box.getBoundingClientRect().left;
    for (const m of t.matchAll(/\S+/g)) { range.setStart(node, m.index); range.setEnd(node, m.index + m[0].length); const r = range.getBoundingClientRect(); l.push({ s: m[0], x: (r.left - x0) / 100, w: r.width / 100, last: true }); }
  } finally { box.remove(); }
  const res = grouped(l); if (known.size > 3000) known.clear(); known.set(key, res); return res;
}
/** PDF code for what wordsAt() gives. name: of the font on this page, z: size of the letters, m: where the line lies, [a, b, c, d, x, y], room: nothing starts after this width. */
export function unseenCode(font, name, groups, z, m, room = Infinity) {
  let s = ""; const back = groups.some((g) => g.ws.some((w) => hasRtl(w.s))); groups.forEach((g, i) => {
    if (g.ws[0].x * z >= room) return; const t = g.ws.map((w) => w.s).join(""), T = g.ws.reduce((n, w) => n + w.w, 0) / (units(t) || 1), X = (g.ws[0].x - (g.before ? T / 4 : 0)) * z;
    // A word in a size of its own, by a hair, is kept apart by the reader in browsers, which then knows where it stands. Arabic and Hebrew have to stay together to be put in order.
    s += `${back ? "" : `/${name} ${n2(z + (i % 2) / 100)} Tf `}${n2(T * 100)} Tz ${m.slice(0, 4).map(n4).join(" ")} ${n2(m[4] + m[0] * X)} ${n2(m[5] + m[1] * X)} Tm <${font.codes((g.before ? " " : "") + t + (g.after ? " " : "")).join("")}> Tj\n`;
  });
  return s && `q BT 3 Tr ${back ? `/${name} ${n2(z)} Tf\n` : ""}${s}ET Q\n`;
}
/** PDF code for the words of a line, for a page that knows the font as "Unseen" (see allow). A page is saved without them rather than not at all, so this never fails. o: size, x, y of the line, m: its direction, room, style and fam of the font. */
export async function wordsOver(doc, text, { size, x, y, m = [1, 0, 0, 1], room, name = "Unseen", ...font }) { try { return unseenCode(await unseenFont(doc), name, wordsAt(text, font), size, [...m, x, y], room); } catch (e) { console.warn(e); return ""; } }
/** Gives the font to a page, if this file has it. */
export const allow = (doc, page) => made.get(doc)?.on(page);
/** The same on a page of pdf-lib that is drawn step by step. rotate: in degrees. */
export async function layWords(doc, page, text, { rotate = 0, ...o }) {
  const P = await L.lib(), a = (rotate * Math.PI) / 180, c = Math.cos(a), s = Math.sin(a), font = await unseenFont(doc); let k = keys.get(page.node); if (!k) keys.set(page.node, (k = page.node.newFontDictionary("Unseen", font.ref)));
  const code = await wordsOver(doc, text, { ...o, m: [c, s, -s, c], name: k.asString().slice(1) }); if (code) page.pushOperators(P.PDFOperator.of(code));
}
