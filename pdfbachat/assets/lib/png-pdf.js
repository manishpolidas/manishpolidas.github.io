// A PNG goes into a PDF as it is: its packed rows are taken over, so the file keeps its size and every pixel. See-through parts go into a mask of their own.
const pipe = async (parts, how) => new Uint8Array(await new Response(new Blob(parts).stream().pipeThrough(how)).arrayBuffer());
/** -> the reference of the picture, or null for a kind of PNG that has to be drawn first (interlaced, 16 bit, one colour see-through, odd colours). */
export async function embedPng(doc, P, b) {
  const v = new DataView(b.buffer, b.byteOffset, b.length), has = {}, data = [], W = v.getUint32(16), H = v.getUint32(20), bits = b[24], kind = b[25], ctx = doc.context;
  if (b[28] || bits > 8 || typeof DecompressionStream === "undefined") return null;
  for (let i = 8; i + 12 <= b.length; ) { const n = v.getUint32(i), k = String.fromCharCode(...b.subarray(i + 4, i + 8)), d = b.subarray(i + 8, i + 8 + n); if (d.length < n) return null; if (k === "IDAT") data.push(d); else has[k] = d; if (k === "IEND") break; i += n + 12; }
  if (!data.length || has.tRNS || has.acTL || (has.gAMA && !has.sRGB && !has.iCCP && Math.abs(new DataView(has.gAMA.buffer, has.gAMA.byteOffset).getUint32(0) - 45455) > 500) || (has.cHRM && !has.sRGB && !has.iCCP && Math.abs(new DataView(has.cHRM.buffer, has.cHRM.byteOffset).getUint32(8) - 64000) > 300) || has.cICP) return null;
  const parts = { 0: 1, 2: 3, 3: 1, 4: 1, 6: 3 }[kind], clear = kind > 3; if (!parts) return null;
  let space = parts === 3 ? "DeviceRGB" : "DeviceGray";
  if (has.iCCP) { const z = has.iCCP.indexOf(0), icc = await pipe([has.iCCP.subarray(z + 2)], new DecompressionStream("deflate")), is = String.fromCharCode(...icc.subarray(16, 20)), n = is === "RGB " ? 3 : is === "GRAY" ? 1 : 0; if (n !== (kind === 3 ? 3 : parts)) return null; space = [P.PDFName.of("ICCBased"), ctx.register(ctx.flateStream(icc, { N: n }))]; }
  if (kind === 3) { if (!has.PLTE) return null; space = [P.PDFName.of("Indexed"), has.iCCP ? space : P.PDFName.of("DeviceRGB"), has.PLTE.length / 3 - 1, P.PDFHexString.of([...has.PLTE].map((x) => x.toString(16).padStart(2, "0")).join(""))]; }
  const row = Math.ceil((W * bits * (clear ? parts + 1 : parts)) / 8) + 1, raw = await pipe(data, new DecompressionStream("deflate")).catch(() => null); if (!raw || raw.length !== row * H) return null;
  const put = (bytes, colors, cs, more) => ctx.register(ctx.stream(bytes, { Type: "XObject", Subtype: "Image", Width: W, Height: H, BitsPerComponent: bits, ColorSpace: cs, Filter: "FlateDecode", DecodeParms: { Predictor: 15, Colors: colors, BitsPerComponent: bits, Columns: W }, ...more }));
  if (!clear) { const all = new Uint8Array(data.reduce((a, d) => a + d.length, 0)); let at = 0; for (const d of data) { all.set(d, at); at += d.length; } return { ref: put(all, parts, space) }; }
  // A row is packed colour by colour, so the see-through part can be lifted out without unpacking it. "Paeth" and the others look only at the same colour of the pixel next door.
  const step = parts + 1, main = new Uint8Array((W * parts + 1) * H), mask = new Uint8Array((W + 1) * H); let i = 0, j = 0, k = 0;
  for (let y = 0; y < H; y++) { main[j++] = mask[k++] = raw[i++]; for (let x = 0; x < W; x++) { for (let c = 0; c < parts; c++) main[j++] = raw[i++]; mask[k++] = raw[i++]; } }
  const pack = (x) => pipe([x], new CompressionStream("deflate")), solid = opaque(raw, W, H, step);
  return { ref: put(await pack(main), parts, space, solid ? {} : { SMask: put(await pack(mask), 1, "DeviceGray") }) };
}
/** Is nothing see-through? Only the last part of each pixel is unpacked. */
function opaque(raw, W, H, step) {
  let up = new Uint8Array(W + 1), at = 0;
  for (let y = 0; y < H; y++) {
    const f = raw[at++], now = new Uint8Array(W + 1); at += step - 1;
    for (let x = 1; x <= W; x++, at += step) {
      const a = now[x - 1], b = up[x], c = up[x - 1]; let p = 0; if (f === 1) p = a; else if (f === 2) p = b; else if (f === 3) p = (a + b) >> 1; else if (f === 4) { const q = a + b - c, da = Math.abs(q - a), db = Math.abs(q - b), dc = Math.abs(q - c); p = da <= db && da <= dc ? a : db <= dc ? b : c; }
      now[x] = raw[at] + p; if (now[x] !== 255) return false;
    }
    at -= step - 1; up = now;
  }
  return true;
}
