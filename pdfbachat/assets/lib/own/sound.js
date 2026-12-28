// Sound files: WAV, M4A (AAC) and Ogg (Opus). The browser's own encoder does the squeezing; the file wrappers are ours.
const cat = (...a) => { const r = new Uint8Array(a.reduce((n, x) => n + x.length, 0)); let p = 0; for (const x of a) { r.set(x, p); p += x.length; } return r; };
const txt = (s) => Uint8Array.from(s, (c) => c.charCodeAt(0)), num = (n) => (v) => { const r = new Uint8Array(n); for (let i = n - 1; i >= 0; i--) { r[i] = v % 256; v = Math.floor(v / 256); } return r; }, u8 = num(1), u16 = num(2), u32 = num(4), z = (n) => new Uint8Array(n);
export function wav(pcm, rate) { const b = new ArrayBuffer(44 + pcm.length * 2), v = new DataView(b), s = (o, t) => [...t].forEach((c, i) => v.setUint8(o + i, c.charCodeAt(0))); s(0, "RIFF"); v.setUint32(4, 36 + pcm.length * 2, true); s(8, "WAVEfmt "); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true); v.setUint32(24, rate, true); v.setUint32(28, rate * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, "data"); v.setUint32(40, pcm.length * 2, true); new Int16Array(b, 44).set(pcm); return new Blob([b], { type: "audio/wav" }); }
async function encode(pcm, rate, cfg) {
  const out = []; let desc, bad; const e = new AudioEncoder({ output: (c, m) => { const b = new Uint8Array(c.byteLength); c.copyTo(b); out.push({ b, us: c.duration }); const d = m?.decoderConfig?.description; if (d) desc = new Uint8Array(d.buffer ? d.buffer.slice(d.byteOffset, d.byteOffset + d.byteLength) : d.slice(0)); }, error: (x) => (bad = x) });
  e.configure(cfg);
  for (let i = 0; i < pcm.length; i += rate) { if (bad) throw bad; const d = pcm.slice(i, i + rate), a = new AudioData({ format: "s16", sampleRate: rate, numberOfFrames: d.length, numberOfChannels: 1, timestamp: (i / rate) * 1e6, data: d }); e.encode(a); a.close(); while (e.encodeQueueSize > 8) await new Promise((r) => setTimeout(r, 5)); }
  await e.flush(); if (bad) throw bad; e.close(); return { out, desc };
}
/** MP4 wrapper for AAC, index first so it plays while loading. */
export function m4a(frames, rate, samples, desc) {
  const box = (t, ...a) => { const d = cat(...a); return cat(u32(d.length + 8), txt(t), d); }, full = (t, f, ...a) => box(t, u32(f), ...a), unity = cat(u32(65536), z(12), u32(65536), z(12), u32(0x40000000)), tag = (n, ...a) => { const d = cat(...a); return cat(u8(n), u8(128), u8(128), u8(128), u8(d.length), d); };
  const total = frames.length * 1024, size = frames.reduce((n, f) => n + f.length, 0), lead = Math.max(0, Math.min(2112, total - samples)), long = Math.min(samples, total - lead);
  const esds = full("esds", 0, tag(3, u16(1), u8(0), tag(4, u8(0x40), u8(0x15), z(3), u32(96000), u32(64000), tag(5, desc)), tag(6, u8(2)))), mp4a = box("mp4a", z(6), u16(1), z(8), u16(1), u16(16), z(4), u32(rate * 65536), esds);
  const make = (at) => box("moov", full("mvhd", 0, z(8), u32(rate), u32(long), u32(65536), u16(256), z(10), unity, z(24), u32(2)),
    box("trak", full("tkhd", 3, z(8), u32(1), z(4), u32(long), z(8), z(4), u16(256), z(2), unity, z(8)), box("edts", full("elst", 0, u32(1), u32(long), u32(lead), u32(65536))),
      box("mdia", full("mdhd", 0, z(8), u32(rate), u32(total), u16(0x55c4), z(2)), full("hdlr", 0, z(4), txt("soun"), z(12), txt("Sound\0")),
        box("minf", full("smhd", 0, z(4)), box("dinf", full("dref", 0, u32(1), full("url ", 1))),
          box("stbl", full("stsd", 0, u32(1), mp4a), full("stts", 0, u32(1), u32(frames.length), u32(1024)), full("stsc", 0, u32(1), u32(1), u32(frames.length), u32(1)), full("stsz", 0, u32(0), u32(frames.length), ...frames.map((f) => u32(f.length))), full("stco", 0, u32(1), u32(at)))))));
  const head = box("ftyp", txt("M4A "), u32(0), txt("M4A mp42isom")), moov = make(0);
  return new Blob([head, make(head.length + moov.length + 8), u32(size + 8), txt("mdat"), ...frames], { type: "audio/mp4" });
}
const OT = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n << 24; for (let k = 0; k < 8; k++) c = c & 0x80000000 ? (c << 1) ^ 0x04c11db7 : c << 1; OT[n] = c >>> 0; }
/** Ogg wrapper for Opus. Packets are given with their length in 48 kHz steps. */
export function ogg(packets, samples48, rate, desc) {
  const id = (crypto.getRandomValues(new Uint32Array(1))[0]), pages = []; let seq = 0;
  const page = (list, grain, flag) => {
    const lace = []; for (const p of list) { let n = p.length; for (; n >= 255; n -= 255) lace.push(255); lace.push(n); }
    const h = z(27), v = new DataView(h.buffer); h.set(txt("OggS")); h[5] = flag; v.setBigUint64(6, BigInt(Math.round(grain)), true); v.setUint32(14, id, true); v.setUint32(18, seq++, true); h[26] = lace.length;
    const b = cat(h, Uint8Array.from(lace), ...list); let c = 0; for (const x of b) c = ((c << 8) ^ OT[((c >>> 24) ^ x) & 255]) >>> 0; new DataView(b.buffer).setUint32(22, c, true); pages.push(b);
  };
  let head = desc; if (!head || head.length < 19) { head = z(19); const v = new DataView(head.buffer); head.set(txt("OpusHead")); head[8] = 1; head[9] = 1; v.setUint16(10, 312, true); v.setUint32(12, rate, true); }
  const skip = new DataView(head.buffer, head.byteOffset).getUint16(10, true), name = txt("PDFBachat"); page([head], 0, 2); page([cat(txt("OpusTags"), Uint8Array.of(name.length, 0, 0, 0), name, z(4))], 0, 0);
  let list = [], seg = 0, g = 0; packets.forEach(({ b, n }, i) => { const s = Math.floor(b.length / 255) + 1; if (list.length && (seg + s > 255 || list.length >= 50)) { page(list, g, 0); list = []; seg = 0; } list.push(b); seg += s; g += n; if (i === packets.length - 1) page(list, Math.min(g, samples48 + skip), 4); });
  return new Blob(pages, { type: "audio/ogg" });
}
/** Smallest file this browser can make: {blob, ext}. */
export async function small(pcm, rate) {
  const can = async (c) => { try { return (await AudioEncoder.isConfigSupported(c)).supported; } catch { return false; } };
  const aac = { codec: "mp4a.40.2", sampleRate: rate, numberOfChannels: 1, bitrate: 64000 }, opus = { codec: "opus", sampleRate: rate, numberOfChannels: 1, bitrate: 40000 };
  if (await can(aac)) try { const { out, desc } = await encode(pcm, rate, aac); if (out.length && desc) return { blob: m4a(out.map((x) => x.b), rate, pcm.length, desc), ext: "m4a" }; } catch (e) { console.warn(e); }
  if (await can(opus)) { const { out, desc } = await encode(pcm, rate, opus); return { blob: ogg(out.map((x) => ({ b: x.b, n: Math.round(((x.us || 20000) * 48) / 1000) })), Math.round((pcm.length * 48000) / rate), rate, desc), ext: "ogg" }; }
  return { blob: wav(pcm, rate), ext: "wav" };
}
