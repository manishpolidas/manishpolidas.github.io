// Puts a TrueType font into a PDF with only the letters used. Glyph numbers stay the same; unused outlines are dropped.
export function readTtf(buf) {
  const b = new Uint8Array(buf), v = new DataView(b.buffer, b.byteOffset, b.length), T = {}, n = v.getUint16(4); for (let i = 0, p = 12; i < n; i++, p += 16) T[String.fromCharCode(...b.subarray(p, p + 4))] = { at: v.getUint32(p + 8), len: v.getUint32(p + 12) };
  if (!T.glyf || !T.cmap) throw new Error("Not a TrueType font");
  const upm = v.getUint16(T.head.at + 18), long = v.getInt16(T.head.at + 50), box = [36, 38, 40, 42].map((o) => v.getInt16(T.head.at + o)), asc = v.getInt16(T.hhea.at + 4), desc = v.getInt16(T.hhea.at + 6), nh = v.getUint16(T.hhea.at + 34), count = v.getUint16(T.maxp.at + 4), map = new Map(), c = T.cmap.at;
  let sub = 0, rank = 0; for (let i = 0; i < v.getUint16(c + 2); i++) { const p = c + 4 + i * 8, at = c + v.getUint32(p + 4), f = v.getUint16(at), k = f === 12 ? 2 : f === 4 && v.getUint16(p) !== 1 ? 1 : 0; if (k > rank) { rank = k; sub = at; } }
  if (rank === 2) for (let i = 0, g = v.getUint32(sub + 12); i < g; i++) { const p = sub + 16 + i * 12, a = v.getUint32(p), z = v.getUint32(p + 4), s = v.getUint32(p + 8); for (let u = a; u <= z; u++) map.set(u, s + u - a); }
  else if (rank) { const s = v.getUint16(sub + 6), E = sub + 14, S = E + s + 2, D = S + s, R = D + s; for (let i = 0; i < s; i += 2) { const z = v.getUint16(E + i), a = v.getUint16(S + i), d = v.getUint16(D + i), r = v.getUint16(R + i); for (let u = a; u <= z && u < 65535; u++) { let g = r ? v.getUint16(R + i + r + (u - a) * 2) : u; if (g || !r) g = (g + d) & 65535; if (g) map.set(u, g); } } }
  const wide = (g) => (v.getUint16(T.hmtx.at + Math.min(g, nh - 1) * 4) * 1000) / upm, loca = (g) => (long ? v.getUint32(T.loca.at + g * 4) : v.getUint16(T.loca.at + g * 2) * 2);
  /** A smaller font file with the outlines of these glyphs and the parts they are built from. */
  const subset = (used) => {
    const keep = new Set([0, ...used]); for (const g of keep) { const a = T.glyf.at + loca(g); if (loca(g + 1) > loca(g) && v.getInt16(a) < 0) for (let p = a + 10, f = 32; f & 32; ) { f = v.getUint16(p); keep.add(v.getUint16(p + 2)); p += 4 + (f & 1 ? 4 : 2) + (f & 8 ? 2 : f & 64 ? 4 : f & 128 ? 8 : 0); } }
    const L = new Uint8Array((count + 1) * 4), lv = new DataView(L.buffer), G = []; let at = 0; for (let g = 0; g < count; g++) { lv.setUint32(g * 4, at); if (keep.has(g)) { const s = b.subarray(T.glyf.at + loca(g), T.glyf.at + loca(g + 1)); if (s.length) { G.push([at, s]); at += (s.length + 3) & ~3; } } } lv.setUint32(count * 4, at);
    const glyf = new Uint8Array(at); for (const [p, s] of G) glyf.set(s, p); const head = b.slice(T.head.at, T.head.at + T.head.len); new DataView(head.buffer).setInt16(50, 1); head.fill(0, 8, 12);
    const parts = ["cvt ", "fpgm", "glyf", "head", "hhea", "hmtx", "loca", "maxp", "prep"].filter((k) => T[k]).map((k) => [k, k === "glyf" ? glyf : k === "loca" ? L : k === "head" ? head : b.subarray(T[k].at, T[k].at + T[k].len)]), m = parts.length, pow = Math.floor(Math.log2(m)); let end = 12 + m * 16; const pos = parts.map(([, d]) => { const p = end; end += (d.length + 3) & ~3; return p; });
    const o = new Uint8Array(end), w = new DataView(o.buffer), sum = (p, len) => { let s = 0; for (let i = 0; i < len; i += 4) s = (s + w.getUint32(p + i)) >>> 0; return s; }; w.setUint32(0, 0x10000); w.setUint16(4, m); w.setUint16(6, 16 << pow); w.setUint16(8, pow); w.setUint16(10, m * 16 - (16 << pow)); let hp = 0;
    parts.forEach(([k, d], i) => { const p = 12 + i * 16; o.set(d, pos[i]); for (let q = 0; q < 4; q++) o[p + q] = k.charCodeAt(q); w.setUint32(p + 4, sum(pos[i], (d.length + 3) & ~3)); w.setUint32(p + 8, pos[i]); w.setUint32(p + 12, d.length); if (k === "head") hp = pos[i]; }); w.setUint32(hp + 8, (0xb1b0afba - sum(0, end)) >>> 0); return o;
  };
  return { map, wide, subset, upm, asc: (asc * 1000) / upm, desc: (desc * 1000) / upm, box: box.map((x) => (x * 1000) / upm) };
}
const h4 = (n) => n.toString(16).toUpperCase().padStart(4, "0");
/** A font for pdf-lib's drawText. The font file is written when the PDF is saved, once the letters are known. */
export async function embedTtf(P, doc, buf, name = "Hand") {
  const f = readTtf(buf), used = new Map(), gid = (c) => f.map.get(c.codePointAt(0)) || 0, e = Object.create(P.CustomFontEmbedder.prototype), ref = doc.context.nextRef();
  Object.assign(e, {
    fontName: name, scale: 1, encodeText: (t) => P.PDFHexString.of([...t].map((c) => { const g = gid(c); used.set(g, c); return h4(g); }).join("")), widthOfTextAtSize: (t, s) => ([...t].reduce((w, c) => w + f.wide(gid(c)), 0) * s) / 1000, heightOfFontAtSize: (s, { descender = true } = {}) => ((f.asc - (descender ? f.desc : 0)) * s) / 1000, sizeOfFontAtHeight: (h) => (1000 * h) / (f.asc - f.desc), font: { characterSet: [...f.map.keys()] },
    async embedIntoContext(x, r) {
      const gs = [...used].sort((a, b) => a[0] - b[0]), tag = [...gs.reduce((a, [g]) => ((a * 31 + g) >>> 0) % 308915776, 7).toString(26).padStart(6, "0")].map((c) => String.fromCharCode(65 + parseInt(c, 26))).join("") + "+" + name, put = async (bytes, d = {}) => { const zz = new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer()); return x.register(P.PDFRawStream.of(x.obj({ ...d, Filter: "FlateDecode", Length: zz.length }), zz)); };
      const ttf = f.subset(gs.map((g) => g[0])), file = await put(ttf, { Length1: ttf.length }), info = x.register(x.obj({ Type: "FontDescriptor", FontName: tag, Flags: 4, FontBBox: f.box, ItalicAngle: 0, Ascent: f.asc, Descent: f.desc, CapHeight: f.asc * 0.7, StemV: 80, FontFile2: file }));
      const u16 = (c) => Array.from({ length: c.length }, (_, i) => h4(c.charCodeAt(i))).join(""), lines = gs.filter(([g]) => g).map(([g, c]) => `<${h4(g)}> <${u16(c)}>`), sets = []; for (let i = 0; i < lines.length; i += 100) sets.push(`${Math.min(100, lines.length - i)} beginbfchar\n${lines.slice(i, i + 100).join("\n")}\nendbfchar`);
      const uni = await put(new TextEncoder().encode(`/CIDInit /ProcSet findresource begin\n12 dict begin\nbegincmap\n/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def\n/CMapName /Adobe-Identity-UCS def\n/CMapType 2 def\n1 begincodespacerange\n<0000> <FFFF>\nendcodespacerange\n${sets.join("\n")}\nendcmap\nCMapName currentdict /CMap defineresource pop\nend\nend`));
      const cid = x.register(x.obj({ Type: "Font", Subtype: "CIDFontType2", BaseFont: tag, CIDToGIDMap: "Identity", CIDSystemInfo: { Registry: P.PDFString.of("Adobe"), Ordering: P.PDFString.of("Identity"), Supplement: 0 }, FontDescriptor: info, W: gs.flatMap(([g]) => [g, [Math.round(f.wide(g))]]) }));
      x.assign(r, x.obj({ Type: "Font", Subtype: "Type0", BaseFont: tag, Encoding: "Identity-H", DescendantFonts: [cid], ToUnicode: uni })); return r;
    },
  });
  const font = P.PDFFont.of(ref, doc, e); doc.fonts.push(font); return font;
}
