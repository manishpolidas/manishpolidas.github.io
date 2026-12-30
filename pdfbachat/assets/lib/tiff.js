// TIFF reader written for this site from the TIFF 6.0 and ITU-T T.4 / T.6 specifications.
import { UserError, emptyCanvas, loadImage, tick } from "./core.js";

const WHITE = "00110101 000111 0111 1000 1011 1100 1110 1111 10011 10100 00111 01000 001000 000011 110100 110101 101010 101011 0100111 0001100 0001000 0010111 0000011 0000100 0101000 0101011 0010011 0100100 0011000 00000010 00000011 00011010 00011011 00010010 00010011 00010100 00010101 00010110 00010111 00101000 00101001 00101010 00101011 00101100 00101101 00000100 00000101 00001010 00001011 01010010 01010011 01010100 01010101 00100100 00100101 01011000 01011001 01011010 01011011 01001010 01001011 00110010 00110011 00110100 11011 10010 010111 0110111 00110110 00110111 01100100 01100101 01101000 01100111 011001100 011001101 011010010 011010011 011010100 011010101 011010110 011010111 011011000 011011001 011011010 011011011 010011000 010011001 010011010 011000 010011011";
const BLACK = "0000110111 010 11 10 011 0011 0010 00011 000101 000100 0000100 0000101 0000111 00000100 00000111 000011000 0000010111 0000011000 0000001000 00001100111 00001101000 00001101100 00000110111 00000101000 00000010111 00000011000 000011001010 000011001011 000011001100 000011001101 000001101000 000001101001 000001101010 000001101011 000011010010 000011010011 000011010100 000011010101 000011010110 000011010111 000001101100 000001101101 000011011010 000011011011 000001010100 000001010101 000001010110 000001010111 000001100100 000001100101 000001010010 000001010011 000000100100 000000110111 000000111000 000000100111 000000101000 000001011000 000001011001 000000101011 000000101100 000001011010 000001100110 000001100111 0000001111 000011001000 000011001001 000001011011 000000110011 000000110100 000000110101 0000001101100 0000001101101 0000001001010 0000001001011 0000001001100 0000001001101 0000001110010 0000001110011 0000001110100 0000001110101 0000001110110 0000001110111 0000001010010 0000001010011 0000001010100 0000001010101 0000001011010 0000001011011 0000001100100 0000001100101";
const LONG = "00000001000 00000001100 00000001101 000000010010 000000010011 000000010100 000000010101 000000010110 000000010111 000000011100 000000011101 000000011110 000000011111";
// Two-dimensional modes: the number is the shift of the changing point.
const MODES = { "1": 0, "011": 1, "000011": 2, "0000011": 3, "010": -1, "000010": -2, "0000010": -3, "0001": "pass", "001": "runs" };
/** Codes -> table indexed by the next 13 bits, holding [value, length]. */
function lookup(list) { const t = new Array(8192); for (const [c, v] of list) { const n = c.length, a = parseInt(c, 2) << (13 - n); for (let i = 0; i < 1 << (13 - n); i++) t[a + i] = [v, n]; } return t; }
const runs = (s) => lookup([...s.split(" ").map((c, i) => [c, i < 64 ? i : (i - 63) * 64]), ...LONG.split(" ").map((c, i) => [c, 1792 + i * 64])]);
let tables; const codes = () => (tables ||= { run: [runs(WHITE), runs(BLACK)], mode: lookup(Object.entries(MODES)) });

/** Fax data -> packed rows with 1 for black. kind: 2 plain runs, 3 group 3, 4 group 4. */
function fax(src, w, h, kind, opts) {
  const T = codes(), stride = (w + 7) >> 3, res = new Uint8Array(stride * h), end = src.length * 8; let p = 0, ref = [w, w], y = 0;
  const peek = (n) => { let v = 0; const b = p >> 3; v = ((src[b] || 0) << 16) | ((src[b + 1] || 0) << 8) | (src[b + 2] || 0); return (v >> (24 - (p & 7) - n)) & ((1 << n) - 1); };
  const run = (c) => { let t = 0; for (;;) { const e = T.run[c][peek(13)]; if (!e) return -1; p += e[1]; t += e[0]; if (e[0] < 64) return t; } };
  const eol = () => { const at = p; while (p < end && peek(12) === 0) p++; if (peek(12) === 1) { p += 12; return true; } p = at; return false; };
  for (; y < h && p < end; y++) {
    let flat = kind !== 4; if (kind === 2) p = (p + 7) & ~7;
    if (kind === 3) { const got = eol(); if (got && opts & 1) { flat = !!peek(1); p++; } else if (opts & 1 && !got) flat = false; }
    const cur = []; let a0 = 0, c = 0, bad = false, i = 0, start = true;
    if (flat) while (a0 < w) { const r = run(c); if (r < 0) { bad = true; break; } a0 = Math.min(w, a0 + r); cur.push(a0); c ^= 1; }
    else while (a0 < w) {
      const m = T.mode[peek(13)]; if (!m) { bad = true; break; } p += m[1];
      // b1: first change on the line above, right of a0, that turns into the other colour.
      i = c; while (i < ref.length && (start ? ref[i] < 0 : ref[i] <= a0)) i += 2; const b1 = ref[i] ?? w, b2 = ref[i + 1] ?? w;
      if (m[0] === "pass") { a0 = b2; start = false; }
      else if (m[0] === "runs") { const r1 = run(c), r2 = r1 < 0 ? -1 : run(c ^ 1); if (r2 < 0) { bad = true; break; } a0 = Math.min(w, a0 + r1); cur.push(a0); a0 = Math.min(w, a0 + r2); cur.push(a0); start = false; }
      else { a0 = Math.max(0, Math.min(w, b1 + m[0])); cur.push(a0); c ^= 1; start = false; }
    }
    if (bad && kind === 4) break;
    for (let k = 0; k < cur.length; k += 2) for (let x = cur[k], z = cur[k + 1] ?? w; x < z; x++) res[y * stride + (x >> 3)] |= 128 >> (x & 7);
    if (bad) { while (p < end && peek(12) !== 1) p++; }
    ref = cur; ref.push(w, w);
  }
  return res;
}
function lzw(src) {
  let out = new Uint8Array(src.length * 4 + 1024), n = 0, p = 0, bits = 9, next = 258, prev = -1; const pre = new Uint16Array(4097), ch = new Uint8Array(4097), len = new Uint16Array(4097), end = src.length * 8;
  for (let i = 0; i < 256; i++) { ch[i] = i; len[i] = 1; }
  const room = (k) => { if (n + k > out.length) { const b = new Uint8Array(Math.max(out.length * 2, n + k)); b.set(out); out = b; } };
  while (p + bits <= end) {
    const b = p >> 3, c = ((((src[b] << 16) | ((src[b + 1] || 0) << 8) | (src[b + 2] || 0)) >>> 0) >> (24 - (p & 7) - bits)) & ((1 << bits) - 1); p += bits;
    if (c === 257) break; if (c === 256) { bits = 9; next = 258; prev = -1; continue; }
    if (c > next || (prev < 0 && c > 255)) break;
    const fresh = c === next, base = fresh ? prev : c, L = len[base]; room(L + 1); let q = base; for (let k = L - 1; k >= 0; k--) { out[n + k] = ch[q]; q = pre[q]; }
    const first = out[n]; n += L; if (fresh) out[n++] = first;
    if (prev >= 0 && next < 4096) { pre[next] = prev; ch[next] = first; len[next] = len[prev] + 1; next++; }
    if (next + 1 >= 1 << bits && bits < 12) bits++; prev = c;
  }
  return out.subarray(0, n);
}
function packBits(src, size) { const o = new Uint8Array(size); let n = 0, i = 0; while (i < src.length && n < size) { const c = (src[i++] << 24) >> 24; if (c >= 0) { o.set(src.subarray(i, i + Math.min(c + 1, size - n)), n); n += c + 1; i += c + 1; } else if (c !== -128) { o.fill(src[i++], n, n + 1 - c); n += 1 - c; } } return o; }
async function inflate(src) {
  const rd = new Blob([src]).stream().pipeThrough(new DecompressionStream("deflate")).getReader(), parts = []; let n = 0;
  try { for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); n += value.length; } } catch (e) { if (!n) throw e; }
  const o = new Uint8Array(n); n = 0; for (const x of parts) { o.set(x, n); n += x.length; } return o;
}
/** Strip or tile stored as JPEG: put the shared tables in, and tell the browser when the colours are plain RGB. */
async function jpeg(src, shared, rgb) {
  const parts = [new Uint8Array([0xff, 0xd8])]; if (rgb) parts.push(new Uint8Array([0xff, 0xee, 0, 14, 65, 100, 111, 98, 101, 0, 100, 0, 0, 0, 0, 0]));
  if (shared) parts.push(shared.subarray(2, shared.length - 2)); parts.push(src.subarray(2)); return loadImage(new Blob(parts, { type: "image/jpeg" }));
}
const SIZE = [0, 1, 1, 2, 4, 8, 1, 1, 2, 4, 8, 4, 8];
/** bytes -> [{canvas, width, height, turn, dpi, plain}], one for each page. .lost: numbers of the pages that could not be read, .cut: the list of pages ends in damage, so more may be missing. */
export async function decodeTiff(bytes, name = "This picture") {
  const le = bytes[0] === 0x49, v = new DataView(bytes.buffer, bytes.byteOffset, bytes.length), res = [], seen = new Set(); let at = v.getUint32(4, le), why = "", no = 0; res.lost = [];
  while (at && at + 2 < bytes.length && !seen.has(at)) {
    seen.add(at); const n = v.getUint16(at, le), t = {};
    try {
      for (let i = 0; i < n; i++) { const e = at + 2 + i * 12, tag = v.getUint16(e, le), ty = v.getUint16(e + 2, le), c = v.getUint32(e + 4, le), z = SIZE[ty] || 1, o = c * z > 4 ? v.getUint32(e + 8, le) : e + 8; if (ty === 1 || ty === 7 || ty === 6) { t[tag] = bytes.subarray(o, o + c); continue; } if (ty === 2) continue; const a = (t[tag] = []); for (let k = 0; k < c; k++) { const q = o + k * z; a.push(ty === 3 ? v.getUint16(q, le) : ty === 4 ? v.getUint32(q, le) : ty === 5 ? v.getUint32(q, le) / (v.getUint32(q + 4, le) || 1) : ty === 8 ? v.getInt16(q, le) : ty === 9 ? v.getInt32(q, le) : 0); } }
      at = v.getUint32(at + 2 + n * 12, le);
    } catch { res.cut = true; break; }
    if ((t[254]?.[0] || 0) & 1 && (res.length || at)) continue; no++;
    try { const p = await page(t); if (p) res.push(p); else res.lost.push(no); } catch (e) { console.warn(e); why = e.message; res.lost.push(no); }
    await tick();
  }
  if (at && at + 2 >= bytes.length) res.cut = true;
  if (!res.length) throw new UserError(`“${name}” ${why === "kind" ? "is stored in a way this tool cannot read" : "is a damaged TIFF"}. Save it as PNG or JPG and try again.`);
  return res;

  async function page(t) {
    const g = (k, d) => t[k]?.[0] ?? d, w = g(256), h = g(257), comp = g(259, 1), ph = g(262, 1), spp = g(277, 1), bps = g(258, 1), planar = g(284, 1) === 2 && spp > 1, pred = g(317, 1), tile = t[322]; if (!w || !h) return null;
    if (![1, 2, 3, 4, 5, 7, 8, 32946, 32773].includes(comp) || ![1, 2, 4, 8, 16].includes(bps) || ![0, 1, 2, 3, 5, 6].includes(ph) || g(339, 1) > 2 || (ph === 6 && comp !== 7)) throw new Error("kind");
    if (w * h > 268e6) throw new Error("kind"); const c = emptyCanvas(w, h), x2 = c.getContext("2d"), k = c.width / w, R = Math.round, lay = (im, x, y, W, H) => x2.drawImage(im, R(x * k), R(y * k), R((x + W) * k) - R(x * k), R((y + H) * k) - R(y * k)); // whole dots, so that no seam shows
    const bw = tile ? tile[0] : w, bh = tile ? g(323) : Math.min(h, g(278, h)), offs = t[324] || t[273], lens = t[325] || t[279] || [bytes.length - offs[0]], across = Math.ceil(w / bw), per = across * Math.ceil(h / bh), ch = planar ? 1 : spp, stride = Math.ceil((bw * bps * ch) / 8);
    for (let b = 0; b < per; b++) {
      const X = (b % across) * bw, Y = Math.floor(b / across) * bh, rows = tile ? bh : Math.min(bh, h - Y), planes = [];
      for (let s = 0; s < (planar ? spp : 1); s++) {
        const i = b + s * per; if (offs[i] == null) break; let d = bytes.subarray(offs[i], offs[i] + lens[i]);
        if (comp === 7) { const im = await jpeg(d, t[347], ph === 2 && spp === 3); lay(im, X, Y, im.naturalWidth, im.naturalHeight); URL.revokeObjectURL(im.src); continue; }
        if (g(266, 1) === 2) d = d.map((q) => { q = ((q & 0xf0) >> 4) | ((q & 15) << 4); q = ((q & 0xcc) >> 2) | ((q & 0x33) << 2); return ((q & 0xaa) >> 1) | ((q & 0x55) << 1); });
        d = comp === 5 ? lzw(d) : comp === 8 || comp === 32946 ? await inflate(d) : comp === 32773 ? packBits(d, stride * rows) : comp >= 2 && comp <= 4 ? fax(d, bw, rows, comp, g(292, 0)) : d;
        if (pred === 2 && bps === 8) for (let y = 0; y < rows; y++) for (let k = y * stride + ch, z = Math.min(d.length, (y + 1) * stride); k < z; k++) d[k] += d[k - ch];
        else if (pred === 2 && bps === 16) { const V = new DataView(d.buffer, d.byteOffset, d.length); for (let y = 0; y < rows; y++) for (let k = y * stride + ch * 2; k + 1 < Math.min(d.length, (y + 1) * stride); k += 2) V.setUint16(k, V.getUint16(k, le) + V.getUint16(k - ch * 2, le), le); }
        else if (pred > 1) throw new Error("kind");
        planes.push(d);
      }
      if (comp === 7) continue;
      const im = new ImageData(bw, rows), o = im.data, max = (1 << Math.min(8, bps)) - 1, map = t[320], q = map && map.length / 3, wide = map && map.some((m) => m > 255) ? 257 : 1, alpha = (t[338]?.[0] === 1 || t[338]?.[0] === 2) && spp > (ph === 2 ? 3 : ph === 5 ? 4 : 1) ? (ph === 2 ? 3 : ph === 5 ? 4 : 1) : 0;
      const get = (x, y, s) => { const d = planes[planar ? s : 0], k = planar ? x : x * spp + s; if (!d) return 0; if (bps === 8) return d[y * stride + k]; if (bps === 16) return d[y * stride + k * 2 + (le ? 1 : 0)]; const bit = k * bps; return (d[y * stride + (bit >> 3)] >> (8 - bps - (bit & 7))) & max; };
      for (let y = 0, j = 0; y < rows; y++) for (let x = 0; x < bw; x++, j += 4) {
        let r, G, B, a = 255; const s0 = get(x, y, 0);
        if (ph === 3) { r = map[s0] / wide; G = map[s0 + q] / wide; B = map[s0 + 2 * q] / wide; } else if (ph < 2) { r = G = B = ((ph ? s0 : max - s0) * 255) / max; } else if (ph === 2) { r = (s0 * 255) / max; G = (get(x, y, 1) * 255) / max; B = (get(x, y, 2) * 255) / max; } else { const K = 255 - get(x, y, 3); r = ((255 - s0) * K) / 255; G = ((255 - get(x, y, 1)) * K) / 255; B = ((255 - get(x, y, 2)) * K) / 255; }
        if (alpha) { a = (get(x, y, alpha) * 255) / max; if (t[338][0] === 1 && a) { r = (r * 255) / a; G = (G * 255) / a; B = (B * 255) / a; } }
        o[j] = r; o[j + 1] = G; o[j + 2] = B; o[j + 3] = a;
      }
      if (k < 1) { const p = await createImageBitmap(im); lay(p, X, Y, bw, rows); p.close(); } else x2.putImageData(im, X, Y); if (b % 16 === 15) await tick();
    }
    const r = g(282), dpi = r && (g(296, 2) === 3 ? r * 2.54 : r), turn = g(274, 1); return { canvas: c, width: w, height: h, turn: turn >= 1 && turn <= 8 ? turn : 1, dpi: dpi >= 60 ? dpi : null, plain: bps === 1 };
  }
}
