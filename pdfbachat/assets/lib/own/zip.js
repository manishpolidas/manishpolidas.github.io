// ZIP reader and writer. Deflate comes from the browser's own CompressionStream.
const T = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
export const crc32 = (b, c = 0) => { c = ~c; for (let i = 0; i < b.length; i++) c = T[(c ^ b[i]) & 255] ^ (c >>> 8); return ~c >>> 0; };
const through = async (b, s) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(s)).arrayBuffer());
export const deflate = (b) => through(b, new CompressionStream("deflate-raw"));
/** Stops as soon as more comes out than was promised, so a small file cannot fill the memory. */
export async function inflate(b, most = MAX) {
  const r = new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate-raw")).getReader(), parts = []; let n = 0;
  for (;;) { const { done, value } = await r.read(); if (done) break; n += value.length; if (n > most) { r.cancel().catch(() => {}); throw new Error("The ZIP file is damaged"); } parts.push(value); }
  const o = new Uint8Array(n); let p = 0; for (const x of parts) { o.set(x, p); p += x.length; } return o;
}
const MAX = 1.5e9, utf = new TextEncoder(), dec = new TextDecoder();
async function bytesOf(d, o) {
  d = await d;
  if (typeof d === "string") return o?.base64 ? Uint8Array.from(atob(d), (c) => c.charCodeAt(0)) : utf.encode(d);
  if (d instanceof Blob) return new Uint8Array(await d.arrayBuffer());
  if (d instanceof ArrayBuffer) return new Uint8Array(d);
  if (ArrayBuffer.isView(d)) return new Uint8Array(d.buffer, d.byteOffset, d.byteLength);
  throw new Error("Unknown data for the ZIP file");
}
class Entry {
  constructor(name, get, opt = {}) { this.name = name; this.dir = name.endsWith("/"); this.get = get; this.opt = opt; this.date = opt.date; }
  async async(type) {
    const b = await this.get();
    if (type === "uint8array") return b;
    if (type === "string" || type === "text") return dec.decode(b);
    if (type === "arraybuffer") return b.slice().buffer;
    if (type === "blob") return new Blob([b]);
    if (type === "base64") { let s = ""; for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode(...b.subarray(i, i + 32768)); return btoa(s); }
    throw new Error("Unknown type " + type);
  }
}
export default class Zip {
  files = Object.create(null);
  file(name, data, opt) {
    if (data === undefined) { const e = this.files[name]; return e && !e.dir ? e : null; }
    let b; this.files[name] = new Entry(name, async () => (b ??= await bytesOf(data, opt)), opt); return this;
  }
  static loadAsync(b) { return new Zip().loadAsync(b); }
  async loadAsync(input) {
    const b = await bytesOf(input), v = new DataView(b.buffer, b.byteOffset, b.length), u16 = (p) => v.getUint16(p, true), u32 = (p) => v.getUint32(p, true), u64 = (p) => u32(p) + u32(p + 4) * 2 ** 32;
    let e = b.length - 22; const low = Math.max(0, e - 65535); while (e >= low && u32(e) !== 0x06054b50) e--;
    if (e < low || e < 0) throw new Error("Not a ZIP file");
    let n = u16(e + 10), p = u32(e + 16); const size = u32(e + 12);
    if ((n === 65535 || p === 0xffffffff) && e >= 20 && u32(e - 20) === 0x07064b50) { const z = u64(e - 12); n = u64(z + 32); p = u64(z + 48); }
    // bytes glued in front of the archive move every offset
    let shift = 0; if (n && u32(p) !== 0x02014b50) { shift = e - size - p; p += shift; }
    for (let i = 0; i < n; i++) {
      if (u32(p) !== 0x02014b50) throw new Error("The ZIP file is damaged");
      const flag = u16(p + 8), way = u16(p + 10), crc = u32(p + 16), nl = u16(p + 28), xl = u16(p + 30), cl = u16(p + 32), name = dec.decode(b.subarray(p + 46, p + 46 + nl)).replace(/\\/g, "/"), t = u16(p + 12), d = u16(p + 14);
      let c = u32(p + 20), u = u32(p + 24), at = u32(p + 42);
      for (let x = p + 46 + nl, end = x + xl; x + 4 <= end; x += 4 + u16(x + 2)) if (u16(x) === 1) { let q = x + 4; if (u === 0xffffffff) { u = u64(q); q += 8; } if (c === 0xffffffff) { c = u64(q); q += 8; } if (at === 0xffffffff) at = u64(q); }
      at += shift; p += 46 + nl + xl + cl;
      this.files[name] = new Entry(name, async () => {
        if (flag & 1) throw new Error("This ZIP file has a password");
        if (u > MAX) throw new Error("A file in this ZIP is too large");
        if (u32(at) !== 0x04034b50) throw new Error("The ZIP file is damaged");
        const s = at + 30 + u16(at + 26) + u16(at + 28), raw = b.subarray(s, s + c);
        if (way !== 0 && way !== 8) throw new Error("This ZIP uses a packing method that is not supported");
        const r = way ? await inflate(raw, u) : raw; if (r.length !== u || crc32(r) !== crc) throw new Error("The ZIP file is damaged"); return r;
      }, { date: new Date(1980 + (d >> 9), ((d >> 5) & 15) - 1, d & 31, t >> 11, (t >> 5) & 63, (t & 31) * 2) });
    }
    return this;
  }
  async generateAsync({ type = "blob", compression = "STORE", mimeType = "application/zip" } = {}, tick) {
    const parts = [], dir = [], list = Object.values(this.files), rec = (n) => { const d = new DataView(new ArrayBuffer(n)); let p = 0; return { b: new Uint8Array(d.buffer), u2: (x) => { d.setUint16(p, x, true); p += 2; }, u4: (x) => { d.setUint32(p, x, true); p += 4; } }; };
    let at = 0, ds = 0, i = 0;
    for (const f of list) {
      const name = utf.encode(f.name), raw = f.dir ? new Uint8Array() : await f.get(), crc = crc32(raw); let way = (f.opt.compression || compression) === "DEFLATE" && raw.length ? 8 : 0, b = raw;
      if (way) { b = await deflate(raw); if (b.length >= raw.length) { b = raw; way = 0; } }
      const D = f.date || new Date(), t = (D.getHours() << 11) | (D.getMinutes() << 5) | (D.getSeconds() >> 1), d = (Math.max(0, D.getFullYear() - 1980) << 9) | ((D.getMonth() + 1) << 5) | D.getDate();
      const same = (r) => { r.u2(0x800); r.u2(way); r.u2(t); r.u2(d); r.u4(crc); r.u4(b.length); r.u4(raw.length); r.u2(name.length); r.u2(0); };
      const h = rec(30), c = rec(46); h.u4(0x04034b50); h.u2(20); same(h);
      c.u4(0x02014b50); c.u2(20); c.u2(20); same(c); c.u2(0); c.u2(0); c.u2(0); c.u4(f.dir ? 16 : 0); c.u4(at);
      parts.push(h.b, name, b); dir.push(c.b, name); at += 30 + name.length + b.length; ds += 46 + name.length;
      if (at > 0xfffffff0) throw new Error("The files are too large for one ZIP");
      tick?.({ percent: (++i / list.length) * 100, currentFile: f.name });
    }
    if (list.length > 65534) throw new Error("Too many files for one ZIP");
    const e = rec(22); e.u4(0x06054b50); e.u2(0); e.u2(0); e.u2(list.length); e.u2(list.length); e.u4(ds); e.u4(at); e.u2(0);
    const blob = new Blob([...parts, ...dir, e.b], { type: mimeType });
    return type === "blob" ? blob : type === "arraybuffer" ? blob.arrayBuffer() : new Uint8Array(await blob.arrayBuffer());
  }
}
