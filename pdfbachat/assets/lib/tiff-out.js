// TIFF writer: colour, grey or black and white; LZW, Deflate, PackBits or CCITT G4; many pages; fed strip by strip.
// Run codes of ITU-T T.4: white and black, lengths 0-63 then 64-1728, then the long ones both colours share.
const W_T = "00110101 000111 0111 1000 1011 1100 1110 1111 10011 10100 00111 01000 001000 000011 110100 110101 101010 101011 0100111 0001100 0001000 0010111 0000011 0000100 0101000 0101011 0010011 0100100 0011000 00000010 00000011 00011010 00011011 00010010 00010011 00010100 00010101 00010110 00010111 00101000 00101001 00101010 00101011 00101100 00101101 00000100 00000101 00001010 00001011 01010010 01010011 01010100 01010101 00100100 00100101 01011000 01011001 01011010 01011011 01001010 01001011 00110010 00110011 00110100";
const W_M = "11011 10010 010111 0110111 00110110 00110111 01100100 01100101 01101000 01100111 011001100 011001101 011010010 011010011 011010100 011010101 011010110 011010111 011011000 011011001 011011010 011011011 010011000 010011001 010011010 011000 010011011";
const B_T = "0000110111 010 11 10 011 0011 0010 00011 000101 000100 0000100 0000101 0000111 00000100 00000111 000011000 0000010111 0000011000 0000001000 00001100111 00001101000 00001101100 00000110111 00000101000 00000010111 00000011000 000011001010 000011001011 000011001100 000011001101 000001101000 000001101001 000001101010 000001101011 000011010010 000011010011 000011010100 000011010101 000011010110 000011010111 000001101100 000001101101 000011011010 000011011011 000001010100 000001010101 000001010110 000001010111 000001100100 000001100101 000001010010 000001010011 000000100100 000000110111 000000111000 000000100111 000000101000 000001011000 000001011001 000000101011 000000101100 000001011010 000001100110 000001100111";
const B_M = "0000001111 000011001000 000011001001 000001011011 000000110011 000000110100 000000110101 0000001101100 0000001101101 0000001001010 0000001001011 0000001001100 0000001001101 0000001110010 0000001110011 0000001110100 0000001110101 0000001110110 0000001110111 0000001010010 0000001010011 0000001010100 0000001010101 0000001011010 0000001011011 0000001100100 0000001100101";
const X_M = "00000001000 00000001100 00000001101 000000010010 000000010011 000000010100 000000010101 000000010110 000000010111 000000011100 000000011101 000000011110 000000011111";
const code = (s) => [parseInt(s, 2), s.length], list = (s) => s.split(" ").map(code), TAB = [[list(W_T), list(W_M)], [list(B_T), list(B_M)]], LONG = list(X_M);
const SHIFT = { 0: code("1"), 1: code("011"), 2: code("000011"), 3: code("0000011"), "-1": code("010"), "-2": code("000010"), "-3": code("0000010") };
function bits(cap) {
  let b = new Uint8Array(cap), n = 0, acc = 0, k = 0;
  return { put(v, len) { acc = (acc << len) | v; k += len; while (k >= 8) { k -= 8; if (n === b.length) { const c = new Uint8Array(b.length * 2); c.set(b); b = c; } b[n++] = (acc >> k) & 255; } acc &= (1 << k) - 1; }, end() { if (k) this.put(0, 8 - k); return b.slice(0, n); } };
}
/** Rows of 1 bit pixels (black = 1, padded to bytes) as CCITT Group 4. */
export function g4(px, w, h) {
  const o = bits(Math.max(1024, (px.length >> 3) + 64)), rb = (w + 7) >> 3;
  const run = (n, c) => { while (n >= 2560) { o.put(...LONG[12]); n -= 2560; } if (n >= 1792) { const i = (n - 1792) >> 6; o.put(...LONG[i]); n -= 1792 + i * 64; } if (n >= 64) { o.put(...TAB[c][1][(n >> 6) - 1]); n &= 63; } o.put(...TAB[c][0][n]); };
  // Each line as the places where its colour changes: even entries turn black, odd ones white.
  const edges = (y) => { const e = [], at = y * rb; let c = 0; for (let i = 0; i < rb; i++) { const v = px[at + i]; if (v === (c ? 255 : 0)) continue; for (let b = 7, x = i * 8; b >= 0 && x < w; b--, x++) { const p = (v >> b) & 1; if (p !== c) { e.push(x); c = p; } } } return e; };
  let ref = [];
  for (let y = 0; y < h; y++) {
    const cur = edges(y); let a0 = -1, c = 0, i = 0, j = 0;
    while (a0 < w) {
      while (i < cur.length && (cur[i] <= a0 || (i & 1) !== c)) i++;
      j = Math.max(0, j - 2); while (j < ref.length && (ref[j] <= a0 || (j & 1) !== c)) j++;
      const a1 = cur[i] ?? w, b1 = ref[j] ?? w, b2 = ref[j + 1] ?? w, d = a1 - b1;
      if (b2 < a1) { o.put(1, 4); a0 = b2; }
      else if (d >= -3 && d <= 3) { o.put(...SHIFT[d]); a0 = a1; c ^= 1; }
      else { const a2 = cur[i + 1] ?? w; o.put(1, 3); run(a1 - Math.max(a0, 0), c); run(a2 - a1, c ^ 1); a0 = a2; }
    }
    ref = cur;
  }
  o.put(1, 12); o.put(1, 12); return o.end();
}
export function lzw(src) {
  const o = bits((src.length >> 1) + 64), H = 9001, key = new Int32Array(H).fill(-1), val = new Uint16Array(H);
  let next = 258, len = 9, p = -1; o.put(256, 9);
  for (let i = 0; i < src.length; i++) {
    const c = src[i]; if (p < 0) { p = c; continue; }
    const k = (p << 8) | c; let h = ((c << 5) ^ p) % H; while (key[h] !== -1 && key[h] !== k) h = h ? h - 1 : H - 1;
    if (key[h] === k) { p = val[h]; continue; }
    o.put(p, len); key[h] = k; val[h] = next++; p = c;
    if (next === 4094) { o.put(256, len); key.fill(-1); next = 258; len = 9; } else if (next === 1 << len) len++;
  }
  if (p >= 0) { o.put(p, len); if (++next === 1 << len && len < 12) len++; }
  o.put(257, len); return o.end();
}
export function packbits(src, rb) {
  const o = new Uint8Array(src.length + (Math.ceil(rb / 128) + 1) * Math.ceil(src.length / rb) + 8); let n = 0;
  for (let r = 0; r < src.length; r += rb) for (let i = r, e = Math.min(src.length, r + rb); i < e;) {
    let j = i + 1; while (j < e && j - i < 128 && src[j] === src[i]) j++;
    if (j - i > 1) { o[n++] = 257 - (j - i); o[n++] = src[i]; i = j; continue; }
    while (j < e && j - i < 128 && !(j + 2 < e && src[j] === src[j + 1] && src[j] === src[j + 2])) j++;
    o[n++] = j - i - 1; o.set(src.subarray(i, j), n); n += j - i; i = j;
  }
  return o.slice(0, n);
}
const deflate = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer());
const u32 = (l) => { const d = new DataView(new ArrayBuffer(l.length * 4)); l.forEach((v, i) => d.setUint32(i * 4, v, true)); return new Uint8Array(d.buffer); };
/** page(w, h, dpi), then strip(RGBA rows) until the page is full, then the next page, then end(). mode: rgb | grey | bw; pack: lzw | deflate | packbits | g4 | none. */
export class Tiff {
  constructor({ mode = "rgb", pack = "lzw", level = 128, dither = false }) { Object.assign(this, { mode, pack: pack === "g4" && mode !== "bw" ? "lzw" : pack, level, dither, parts: [new Uint8Array(8)], at: 8, pages: [] }); }
  add(b) { const a = this.at; this.parts.push(b); this.at += b.length; if (b.length & 1) { this.parts.push(new Uint8Array(1)); this.at++; } return a; }
  page(w, h, dpi) { this.cur = { w, h, dpi, off: [], len: [], rows: 0 }; this.pages.push(this.cur); this.err = this.dither ? new Float32Array(w + 2) : null; }
  /** Every strip but the last must have the same height. */
  async strip(data) {
    const p = this.cur, { w } = p, h = data.length / 4 / w, n = this.mode === "rgb" ? 3 : 1; p.rows ||= h; let b, rb = w * n;
    if (n === 3) { b = new Uint8Array(w * h * 3); for (let i = 0, j = 0; i < data.length; i += 4) { b[j++] = data[i]; b[j++] = data[i + 1]; b[j++] = data[i + 2]; } }
    else { b = new Uint8Array(w * h); for (let i = 0, j = 0; i < data.length; i += 4) b[j++] = (data[i] * 77 + data[i + 1] * 150 + data[i + 2] * 29 + 128) >> 8; }
    if (this.mode === "bw") {
      rb = (w + 7) >> 3; const o = new Uint8Array(rb * h), e = this.err;
      for (let y = 0; y < h; y++) {
        let ahead = 0, diag = 0;
        for (let x = 0, i = y * w; x < w; x++, i++) {
          let black = b[i] < this.level;
          if (e) { const v = b[i] + e[x + 1] + ahead; black = v < 128; const d = (v - (black ? 0 : 255)) / 16; ahead = d * 7; e[x] += d * 3; e[x + 1] = diag + d * 5; diag = d; }
          if (black) o[y * rb + (x >> 3)] |= 128 >> (x & 7);
        }
      }
      b = o;
    } else if (this.pack === "lzw" || this.pack === "deflate") for (let y = 0; y < h; y++) for (let s = y * rb + n, i = (y + 1) * rb - 1; i >= s; i--) b[i] = (b[i] - b[i - n]) & 255;
    const z = this.pack === "g4" ? g4(b, w, h) : this.pack === "lzw" ? lzw(b) : this.pack === "deflate" ? await deflate(b) : this.pack === "packbits" ? packbits(b, rb) : b;
    p.len.push(z.length); p.off.push(this.add(z));
  }
  end() {
    const many = this.pages.length, bw = this.mode === "bw", n = this.mode === "rgb" ? 3 : 1, dirs = [];
    this.pages.forEach((p, i) => {
      const S = p.off.length, res = this.add(u32([Math.round(p.dpi * 100), 100])), deep = n === 3 ? this.add(new Uint8Array([8, 0, 8, 0, 8, 0])) : bw ? 1 : 8, off = S > 1 ? this.add(u32(p.off)) : p.off[0], len = S > 1 ? this.add(u32(p.len)) : p.len[0];
      // [tag, type (3 short, 4 long, 5 fraction), count, value or place]
      const tags = [[254, 4, 1, many > 1 ? 2 : 0], [256, 4, 1, p.w], [257, 4, 1, p.h], [258, 3, n, deep], [259, 3, 1, { g4: 4, lzw: 5, deflate: 8, packbits: 32773, none: 1 }[this.pack]], [262, 3, 1, bw ? 0 : n === 3 ? 2 : 1], [273, 4, S, off], [274, 3, 1, 1], [277, 3, 1, n], [278, 4, 1, p.rows], [279, 4, S, len], [282, 5, 1, res], [283, 5, 1, res], [284, 3, 1, 1]];
      if (this.pack === "g4") tags.push([293, 4, 1, 0]); tags.push([296, 3, 1, 2]); if (many > 1) tags.push([297, 3, 2, i | (many << 16)]); if (!bw && (this.pack === "lzw" || this.pack === "deflate")) tags.push([317, 3, 1, 2]);
      const d = new DataView(new ArrayBuffer(tags.length * 12 + 6)); d.setUint16(0, tags.length, true);
      tags.forEach(([t, ty, c, v], k) => { const o = 2 + k * 12; d.setUint16(o, t, true); d.setUint16(o + 2, ty, true); d.setUint32(o + 4, c, true); d.setUint32(o + 8, v >>> 0, true); });
      dirs.push([this.add(new Uint8Array(d.buffer)), d]);
    });
    const head = new DataView(this.parts[0].buffer); head.setUint16(0, 0x4949, true); head.setUint16(2, 42, true); head.setUint32(4, dirs[0][0], true);
    dirs.forEach(([, d], i) => d.setUint32(d.byteLength - 4, dirs[i + 1]?.[0] || 0, true));
    return new Blob(this.parts, { type: "image/tiff" });
  }
}
