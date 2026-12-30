// The engine of "Open a ZIP": reads a large ZIP piece by piece (never as a whole), opens locked ones, and makes a new ZIP in which untouched files stay packed as they were.
// openZip(blob, {signal}) -> Zip { list, count, total, locked, notes, hidden, check(), read() }. packZip(parts, {signal, progress}) -> Blob, with .left = [{path, kind}] for damaged items that could not come along.
import { crc32, deflate } from "./zip.js";
const BIG = 1.5e9, TOO_MUCH = 8e9, MANY = 300000, FF = 0xffffffff, enc = new TextEncoder(), dec = new TextDecoder(), strict = new TextDecoder("utf-8", { fatal: true });
const WORDS = {
  notzip: "This is not a ZIP file.", damaged: "This ZIP is damaged. Often the download stopped half way. Download it again, then try once more.",
  password: "The password does not fit.", huge: "This is too much for a browser.", method: "This file is packed in a way we cannot open.",
  many: "This ZIP has too many files for a browser.", encrypted: "This file is locked in a way we cannot open.",
};
export class ZipError extends Error { constructor(kind, words, more) { super(words || WORDS[kind] || kind); this.name = "ZipError"; this.kind = kind; Object.assign(this, more); } }
const bad = (w) => new ZipError("damaged", w), stop = (s) => { if (s?.aborted) throw s.reason ?? new DOMException("Stopped", "AbortError"); };
const bytes = async (b, p, end) => new Uint8Array(await b.slice(p, end).arrayBuffer()), view = (b) => new DataView(b.buffer, b.byteOffset, b.byteLength);
// A breath for the page every 40 ms, so that Stop and the progress bar work. Not in a hidden tab, where timers are slow.
let breath = 0; const rest = async () => { const t = performance.now(); if (t - breath < 40) return; if (!globalThis.document?.hidden) await new Promise((r) => setTimeout(r)); breath = performance.now(); };
const u64 = (v, p) => v.getUint32(p, true) + v.getUint32(p + 4, true) * 2 ** 32;
// An error of the disk or a Stop is not damage in the ZIP.
const told = (e, signal) => (e instanceof ZipError || signal?.aborted || ["AbortError", "NotReadableError", "NotFoundError", "SecurityError"].includes(e?.name) ? e : bad("This file is damaged."));

/* ---------- names ---------- */
const OLD = "ÇüéâäàåçêëèïîìÄÅÉæÆôöòûùÿÖÜ¢£¥₧ƒáíóúñÑªº¿⌐¬½¼¡«»░▒▓│┤╡╢╖╕╣║╗╝╜╛┐└┴┬├─┼╞╟╚╔╩╦╠═╬╧╨╤╥╙╘╒╓╫╪┘┌█▄▌▐▀αßΓπΣσµτΦΘΩδ∞φε∩≡±≥≤⌠⌡÷≈°∙·√ⁿ²■\u00a0";
function nameOf(b, utf8) {
  if (utf8) return dec.decode(b);
  try { return strict.decode(b); } catch { let s = ""; for (const c of b) s += c < 128 ? String.fromCharCode(c) : OLD[c - 128]; return s; }
}
// Only plain parts between slashes: no way up, no drive, no start slash, no hidden control or direction marks.
export const cleanPath = (s) => String(s).replace(/[\u0000-\u001f\u007f-\u009f\u200e\u200f\u202a-\u202e\u2066-\u2069\ufeff]/g, "").replace(/\\/g, "/").replace(/^\/*([a-z]:)+/i, "").split("/").filter((p) => p.trim() && !/^\s*\.{1,2}\s*$/.test(p)).join("/");
const extOf = (p) => /\.[^./\s]{1,8}$/.exec(p)?.[0] || "";
function namer() {
  const used = new Map();
  return (p, dir) => {
    if (dir) { const k = p + "/"; if (used.has(k)) return ""; used.set(k, 1); return p; }
    if (!used.has(p)) { used.set(p, 2); return p; }
    const x = extOf(p), stem = p.slice(0, p.length - x.length); let n = used.get(p), q; do q = `${stem} (${n++})${x}`; while (used.has(q));
    used.set(p, n); used.set(q, 2); return q;
  };
}
const HIDE = /(^|\/)(__MACOSX(\/|$)|\.DS_Store$|Thumbs\.db$)/i;

/* ---------- locks: the old ZIP cipher, and AES as WinZip uses it ---------- */
const T = new Uint32Array(256).map((_, n) => { for (let k = 0; k < 8; k++) n = n & 1 ? 0xedb88320 ^ (n >>> 1) : n >>> 1; return n; });
function oldLock(pw) {
  let a = 0x12345678, b = 0x23456789, c = 0x34567890;
  const feed = (x) => { a = T[(a ^ x) & 255] ^ (a >>> 8); b = (Math.imul((b + (a & 255)) | 0, 134775813) + 1) | 0; c = T[(c ^ (b >>> 24)) & 255] ^ (c >>> 8); };
  for (const x of enc.encode(pw)) feed(x);
  return (d) => { for (let i = 0; i < d.length; i++) { const t = (c & 0xffff) | 2, x = d[i] ^ ((Math.imul(t, t ^ 1) >>> 8) & 255); d[i] = x; feed(x); } return d; };
}
const S = new Uint8Array(256), E = [0, 1, 2, 3].map(() => new Uint32Array(256));
{ // the AES tables, worked out from the field itself
  const twice = (x) => (x << 1) ^ (x & 128 ? 0x11b : 0); let p = 1, q = 1;
  do { p = (p ^ twice(p)) & 255; q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 255; if (q & 128) q ^= 9; const r = (n) => (q << n) | (q >> (8 - n)); S[p] = (q ^ r(1) ^ r(2) ^ r(3) ^ r(4) ^ 0x63) & 255; } while (p !== 1); S[0] = 0x63;
  for (let i = 0; i < 256; i++) { const s = S[i], d = twice(s); let w = ((d << 24) | (s << 16) | (s << 8) | (d ^ s)) >>> 0; for (let k = 0; k < 4; k++) { E[k][i] = w; w = ((w << 24) | (w >>> 8)) >>> 0; } }
}
function aesStream(key) { // counter mode, the counter grows from its first byte
  const n = key.length / 4, rounds = n + 6, W = new Uint32Array(4 * (rounds + 1)), kv = view(key), sub = (w) => (S[w >>> 24] << 24) | (S[(w >>> 16) & 255] << 16) | (S[(w >>> 8) & 255] << 8) | S[w & 255];
  for (let i = 0, rc = 1; i < W.length; i++) {
    if (i < n) { W[i] = kv.getUint32(i * 4); continue; }
    let t = W[i - 1]; if (i % n === 0) { t = sub((t << 8) | (t >>> 24)) ^ (rc << 24); rc = (rc << 1) ^ (rc & 128 ? 0x11b : 0); } else if (n > 6 && i % n === 4) t = sub(t); W[i] = W[i - n] ^ t;
  }
  const [A, B, C, D] = E, pad = new Uint8Array(16), pv = view(pad); let count = 0, at = 16;
  const next = () => {
    count++; let a = (((count & 255) << 24) | ((count & 0xff00) << 8) | ((count >>> 8) & 0xff00) | (count >>> 24)) ^ W[0], b = W[1], c = W[2], d = W[3], k = 4;
    for (let r = 1; r < rounds; r++, k += 4) {
      const e = A[a >>> 24] ^ B[(b >>> 16) & 255] ^ C[(c >>> 8) & 255] ^ D[d & 255] ^ W[k], f = A[b >>> 24] ^ B[(c >>> 16) & 255] ^ C[(d >>> 8) & 255] ^ D[a & 255] ^ W[k + 1], g = A[c >>> 24] ^ B[(d >>> 16) & 255] ^ C[(a >>> 8) & 255] ^ D[b & 255] ^ W[k + 2];
      d = A[d >>> 24] ^ B[(a >>> 16) & 255] ^ C[(b >>> 8) & 255] ^ D[c & 255] ^ W[k + 3]; a = e; b = f; c = g;
    }
    const last = (w, x, y, z, i) => pv.setUint32(i * 4, ((S[w >>> 24] << 24) | (S[(x >>> 16) & 255] << 16) | (S[(y >>> 8) & 255] << 8) | S[z & 255]) ^ W[k + i]);
    last(a, b, c, d, 0); last(b, c, d, a, 1); last(c, d, a, b, 2); last(d, a, b, c, 3); at = 0;
  };
  return (d) => { for (let i = 0; i < d.length; i++) { if (at === 16) next(); d[i] ^= pad[at++]; } return d; };
}
function sha1() { // piece by piece, because the browser's own needs the whole file at once
  const H = new Int32Array([0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476, 0xc3d2e1f0]), W = new Int32Array(80), hold = new Uint8Array(64); let n = 0, len = 0;
  const block = (b, p) => {
    for (let i = 0; i < 16; i++, p += 4) W[i] = (b[p] << 24) | (b[p + 1] << 16) | (b[p + 2] << 8) | b[p + 3];
    for (let i = 16; i < 80; i++) { const x = W[i - 3] ^ W[i - 8] ^ W[i - 14] ^ W[i - 16]; W[i] = (x << 1) | (x >>> 31); }
    let a = H[0], c = H[1], d = H[2], e = H[3], f = H[4];
    for (let i = 0; i < 80; i++) {
      const m = i < 20 ? ((c & d) | (~c & e)) + 0x5a827999 : i < 40 ? (c ^ d ^ e) + 0x6ed9eba1 : i < 60 ? ((c & d) | (c & e) | (d & e)) - 0x70e44324 : (c ^ d ^ e) - 0x359d3e2a, t = (((a << 5) | (a >>> 27)) + m + f + W[i]) | 0;
      f = e; e = d; d = (c << 30) | (c >>> 2); c = a; a = t;
    }
    H[0] += a; H[1] += c; H[2] += d; H[3] += e; H[4] += f;
  };
  const add = (b) => { let p = 0; len += b.length; if (n) { while (n < 64 && p < b.length) hold[n++] = b[p++]; if (n < 64) return; block(hold, 0); n = 0; } for (; p + 64 <= b.length; p += 64) block(b, p); while (p < b.length) hold[n++] = b[p++]; };
  return { add, end() { const z = new Uint8Array((n < 56 ? 64 : 128) - n), v = view(z), L = len; z[0] = 128; v.setUint32(z.length - 8, Math.floor(L / 2 ** 29)); v.setUint32(z.length - 4, (L * 8) >>> 0); add(z); const r = new Uint8Array(20); H.forEach((x, i) => view(r).setInt32(i * 4, x)); return r; } };
}
function hmac(key) { const a = sha1(), b = sha1(), k = new Uint8Array(64); k.set(key); a.add(k.map((x) => x ^ 0x36)); b.add(k.map((x) => x ^ 0x5c)); return { add: a.add, end() { b.add(a.end()); return b.end(); } }; }
async function aesKeys(pw, salt, size) {
  const k = await crypto.subtle.importKey("raw", enc.encode(pw), "PBKDF2", false, ["deriveBits"]), b = new Uint8Array(await crypto.subtle.deriveBits({ name: "PBKDF2", hash: "SHA-1", salt, iterations: 1000 }, k, size * 16 + 16));
  return { key: b.slice(0, size), mac: b.slice(size, size * 2), test: b.slice(size * 2) };
}

/* ---------- reading ---------- */
// Small reads close to each other come from one piece of the file.
function near(blob) {
  let from = 0, buf = new Uint8Array();
  return async (p, n) => { let f = from, b = buf; if (p < f || p + n > f + b.length) { b = await bytes(blob, p, p + Math.max(n, 65536)); from = f = p; buf = b; } return b.subarray(p - f, p - f + n); };
}
// Pieces of a file being made. Folded into a Blob now and then, so that the browser can keep them on the disk.
class Pile {
  parts = []; now = []; n = 0; at = 0;
  add(b) { this.now.push(b); this.n += b.length; this.at += b.length; if (this.n > 4e6) this.fold(); }
  put(b) { this.fold(); this.parts.push(b); this.at += b.size; }
  fold() { if (this.n) this.parts.push(new Blob(this.now)); this.now = []; this.n = 0; }
  blob(type) { this.fold(); return new Blob(this.parts, { type }); }
}
const KNOWN = [["Rar!", "RAR file"], ["7z\xbc\xaf", "7Z file"], ["\x1f\x8b", "GZ file"], ["%PDF", "PDF"], ["\xff\xd8\xff", "photo"], ["\x89PNG", "picture"]];
async function notZip(blob) {
  const h = String.fromCharCode(...(await bytes(blob, 0, 8))); if (/^PK(\x03\x04|\x07\x08|\x01\x02)/.test(h)) return bad();
  const what = KNOWN.find(([k]) => h.startsWith(k))?.[1]; return new ZipError("notzip", what ? `This is a ${what}. We open only ZIP.` : "", { what });
}
async function findList(blob) {
  const base = Math.max(0, blob.size - 65557 - 80), b = await bytes(blob, base, blob.size), v = view(b), sig = (p, s) => p >= 0 && p + 4 <= b.length && v.getUint32(p, true) === s;
  let e = -1, loose = -1; for (let i = b.length - 22; i >= 0; i--) if (b[i] === 80 && sig(i, 0x06054b50)) { const end = i + 22 + v.getUint16(i + 20, true); if (end === b.length) { e = i; break; } if (loose < 0) loose = i; }
  if (e < 0) e = loose; if (e < 0) throw await notZip(blob);
  let n = v.getUint16(e + 10, true), size = v.getUint32(e + 12, true), start = v.getUint32(e + 16, true), end = base + e; const disk = v.getUint16(e + 4, true);
  if (disk && disk !== 65535) throw bad("This is one part of a ZIP that was cut in pieces. Join the pieces first.");
  if (sig(e - 20, 0x07064b50)) { // ZIP64: its record is where the pointer says, or right before the pointer when bytes were put in front
    const at = u64(v, e - 12), close = base + e - 76;
    for (const p of [close, at]) { if (p < 0 || p + 56 > blob.size) continue; const z = view(await bytes(blob, p, p + 56)); if (z.getUint32(0, true) === 0x06064b50) { n = u64(z, 32); size = u64(z, 40); start = u64(z, 48); end = p; break; } }
  }
  if (!n && !size) return { n, start: 0, end: 0, shift: 0 };
  const is = async (p) => p >= 0 && p + 46 <= end && view(await bytes(blob, p, p + 4)).getUint32(0, true) === 0x02014b50, near = end - size;
  if (await is(near)) return { n, start: near, end, shift: near - start };
  if (await is(start)) return { n, start, end, shift: 0 };
  throw bad();
}
const dosDate = (d, t) => new Date(1980 + (d >> 9), Math.max(0, ((d >> 5) & 15) - 1), Math.max(1, d & 31), t >> 11, (t >> 5) & 63, (t & 31) * 2);

export async function openZip(blob, { signal } = {}) {
  stop(signal); if (!blob.size) throw new ZipError("notzip", "This file is empty."); if (blob.size < 22) throw await notZip(blob);
  const { n, start, end, shift } = await findList(blob); stop(signal);
  if (end - start > 4e8 || n > MANY) throw new ZipError("many");
  const b = await bytes(blob, start, end), v = view(b), list = [], hidden = [], notes = [], name = namer(); let p = 0, seen = 0, unread = 0, count = 0, total = 0, packedAll = 0, locked = false; stop(signal);
  while (p + 46 <= b.length && v.getUint32(p, true) === 0x02014b50) {
    const nl = v.getUint16(p + 28, true), xl = v.getUint16(p + 30, true), x0 = p + 46 + nl, x1 = x0 + xl; if (x1 > b.length) break;
    if (++seen > MANY) throw new ZipError("many");
    const made = v.getUint16(p + 4, true), need = v.getUint16(p + 6, true), flag = v.getUint16(p + 8, true), t = v.getUint16(p + 12, true), attr = v.getUint32(p + 38, true), crc = v.getUint32(p + 16, true), raw = b.subarray(p + 46, x0);
    let way = v.getUint16(p + 10, true), packed = v.getUint32(p + 20, true), size = v.getUint32(p + 24, true), at = v.getUint32(p + 42, true), date = dosDate(v.getUint16(p + 14, true), t), text = "", aes = null;
    for (let x = x0; x + 4 <= x1;) {
      const id = v.getUint16(x, true), q = x + 4, z = q + v.getUint16(x + 2, true); if (z > x1) break;
      if (id === 1) { let r = q; if (size === FF && r + 8 <= z) { size = u64(v, r); r += 8; } if (packed === FF && r + 8 <= z) { packed = u64(v, r); r += 8; } if (at === FF && r + 8 <= z) at = u64(v, r); }
      else if (id === 0x5455 && z - q >= 5 && b[q] & 1) date = new Date(v.getInt32(q + 1, true) * 1000);
      else if (id === 0x7075 && z - q > 5 && v.getUint32(q + 1, true) === crc32(raw)) text = dec.decode(b.subarray(q + 5, z));
      else if (id === 0x9901 && z - q >= 7) aes = { ae: v.getUint16(q, true), bits: b[q + 4], way: v.getUint16(q + 5, true) };
      x = z;
    }
    p = x1 + v.getUint16(p + 32, true); at += shift;
    text ||= nameOf(raw, flag & 0x800);
    const lock = !!(flag & 1), dir = /[\\/]$/.test(text) || (!size && !!(attr & 16) && !(made >> 8)), link = made >> 8 === 3 && (attr >>> 28) === 10;
    let path = cleanPath(text), lost = false; if (dir && !path) continue;
    if (!dir) { const last = path.split("/").pop(), stem = last.slice(0, last.length - extOf(last).length); lost = !path || last.includes("\ufffd") || /^\?[?\s_-]*$/.test(stem); if (lost) { path = path.slice(0, path.length - last.length) + `File ${seen}` + (extOf(last).includes("\ufffd") ? "" : extOf(last)); } path = path.replace(/\ufffd/g, "_"); }
    let why = "", head = 0; if (lock) { head = aes ? [0, 10, 14, 18][aes.bits] + 10 : 12; if (aes) way = aes.way; }
    const inner = packed - head;
    if (flag & 0x2040 || (lock && (way === 99 || (aes && !(aes.bits >= 1 && aes.bits <= 3))))) why = "encrypted";
    else if (at < 0 || at + 30 + packed > start || inner < 0) why = "damaged";
    else if ((way !== 0 && way !== 8) || link) why = "method";
    else if (way ? size > inner * 1040 + 1000 : size !== inner) why = "damaged"; // more than deflate can ever hold
    else if (size > BIG) why = "huge";
    const it = { i: 0, path, dir, size, packed, date, locked: lock, ok: !why, why: why || undefined, _: { at, way, crc, flag, aes, t, made, need, attr } }; if (lost) { it.unread = true; unread++; }
    if (HIDE.test(path)) { if (!dir) hidden.push(it); continue; }
    if (!(it.path = name(path, dir))) continue; if (it.path !== path && !dir) it.was = path;
    it.i = list.length; list.push(it); if (dir) continue;
    count++; locked ||= lock; if (why !== "damaged") { total += size; packedAll += packed; }
  }
  if (!seen && n) throw bad();
  if (total > TOO_MUCH || (total > 4e9 && total > blob.size * 100) || (total > 1e9 && (total > blob.size * 500 || packedAll > blob.size))) throw new ZipError("huge", `This ZIP opens to ${Math.round(total / 1e9)} GB. That is too much for a browser, and it can be a trick.`, { total });
  if (hidden.length) notes.push(hidden.length === 1 ? "1 hidden system file is left out." : `${hidden.length} hidden system files are left out.`);
  if (unread) notes.push(unread === 1 ? "The name of 1 file could not be read." : `The names of ${unread} files could not be read.`);
  if (p < b.length && v.getUint32(Math.min(p, b.length - 4), true) !== 0x05054b50 && seen !== n) notes.push("The list in this ZIP is damaged. Some files may be missing.");
  return new Zip(blob, { list, count, total, locked, notes, hidden });
}

class Zip {
  #blob; #at; #good = new Set();
  constructor(blob, o) { this.#blob = blob; this.#at = near(blob); Object.assign(this, o); }
  // The packed bytes of an item: where they start, after its own small header.
  async place(it) {
    const { at } = it._; if (it.why === "damaged" && !(at >= 0 && at + 30 + it.packed <= this.#blob.size)) throw bad("This file is damaged.");
    const h = view(await this.#at(at, 30)); if (h.byteLength < 30 || h.getUint32(0, true) !== 0x04034b50) throw bad("This file is damaged.");
    const p = at + 30 + h.getUint16(26, true) + h.getUint16(28, true); if (p + it.packed > this.#blob.size) throw bad("This file is damaged."); return p;
  }
  // For packZip: the bytes as they are. Small ones come as an array, large ones as a slice.
  async packedOf(it) { const p = await this.place(it); return it.packed < 32768 ? this.#at(p, it.packed) : this.#blob.slice(p, p + it.packed); }
  // True when the password opens a file. Tries the smallest first, and goes on to a few others in case that one is damaged.
  async check(password, { signal } = {}) {
    const all = this.list.filter((f) => f.locked && !f.dir && (f.ok || f.why === "huge")).sort((a, b) => !a.size - !b.size || a.packed - b.packed).slice(0, 5); if (!this.locked) return true;
    for (const it of all) try { await this.#run(it, { password, signal, peek: it.size > 3e7 }); this.#good.add(password); return true; } catch (e) { if (!((e = told(e, signal)) instanceof ZipError)) throw e; if (it._.aes && this.#good.has(password)) return true; }
    return false;
  }
  async read(it, { password, signal, progress, big } = {}) {
    if (it.dir) return new Blob(); if (!it.ok && !(big && it.why === "huge")) throw new ZipError(it.why, it.why === "damaged" ? "This file is damaged." : "");
    try { const b = await this.#run(it, { password, signal, progress }); if (it.locked) this.#good.add(password); return b; } catch (e) {
      e = told(e, signal); if (e.kind === "damaged" && it.locked && !this.#good.has(password) && !(await this.check(password, { signal }))) throw new ZipError("password"); throw e;
    }
  }
  async #run(it, { password, signal, progress, peek }) {
    stop(signal); const { way, crc, flag, aes, t } = it._; let p = await this.place(it), end = p + it.packed, open = null, mac = null, sum = null;
    if (it.locked) {
      if (password == null || password === "") throw new ZipError("password", "This file has a password.");
      if (aes) {
        const s = [0, 8, 12, 16][aes.bits], h = await bytes(this.#blob, p, p + s + 2), k = await aesKeys(password, h.slice(0, s), s * 2); if (h[s] !== k.test[0] || h[s + 1] !== k.test[1]) throw new ZipError("password"); this.#good.add(password); // two bytes fit: trouble after this is damage
        p += s + 2; end -= 10; sum = await bytes(this.#blob, end, end + 10); mac = hmac(k.mac); const f = aesStream(k.key); open = (d) => { mac.add(d); return f(d); };
      } else { open = oldLock(password); const h = open(await bytes(this.#blob, p, p + 12)); p += 12; if (h[11] !== crc >>> 24 && !(flag & 8 && h[11] === t >>> 8)) throw new ZipError("password"); }
    }
    let s = this.#blob.slice(p, end).stream(); if (open) s = s.pipeThrough(new TransformStream({ transform(d, k) { k.enqueue(open(d)); } })); if (way) s = s.pipeThrough(new DecompressionStream("deflate-raw"));
    const r = s.getReader(), pile = new Pile(), halt = () => { r.cancel().catch(() => {}); }; let c = 0; signal?.addEventListener("abort", halt, { once: true });
    try {
      for (;;) {
        const { done, value } = await r.read(); await rest(); stop(signal); if (done) break;
        if (pile.at + value.length > it.size) throw bad("This file is damaged."); // more came out than was promised
        c = crc32(value, c); pile.add(value); progress?.(pile.at / it.size); if (peek && pile.at > 1e6) { halt(); return null; }
      }
    } catch (e) { halt(); stop(signal); throw e; } finally { signal?.removeEventListener("abort", halt); }
    if (pile.at !== it.size || (mac && mac.end().subarray(0, 10).some((x, i) => x !== sum[i])) || (!(aes && aes.ae === 2) && c !== crc)) throw bad("This file is damaged.");
    return pile.blob();
  }
}

/* ---------- a new ZIP ---------- */
const TIGHT = /\.(jpe?g|png|gif|webp|heic|avif|mp[34]|m4[av]|mov|mkv|webm|aac|ogg|zip|rar|7z|gz|docx|xlsx|pptx|odt|ods|odp|epub|apk|jar|pdf)$/i;
const rec = (n) => { const b = new Uint8Array(n), d = view(b); let p = 0; const o = { b, u2(x) { d.setUint16(p, x, true); p += 2; return o; }, u4(x) { d.setUint32(p, x, true); p += 4; return o; }, u8(x) { return o.u4(x >>> 0).u4(Math.floor(x / 2 ** 32)); } }; return o; };
async function press(path, blob, signal, tick) { // one new or changed file: pressed when that helps
  let way = blob.size ? 8 : 0, crc = 0;
  if (way && TIGHT.test(path)) { const s = await bytes(blob, 0, 262144); if ((await deflate(s)).length > s.length * 0.98) way = 0; }
  const count = new TransformStream({ transform(d, k) { crc = crc32(d, crc); tick(d.length); k.enqueue(d); } }), pile = new Pile(); let s = blob.stream().pipeThrough(count); if (way) s = s.pipeThrough(new CompressionStream("deflate-raw"));
  const r = s.getReader(); try { for (;;) { const { done, value } = await r.read(); await rest(); stop(signal); if (done) break; if (way) pile.add(value); } } catch (e) { r.cancel().catch(() => {}); throw e; }
  return way && pile.at < blob.size ? { way, crc, data: pile.blob() } : { way: 0, crc, data: blob };
}
export async function packZip(parts, { signal, progress } = {}) {
  const out = new Pile(), dir = new Pile(), left = [], name = namer(), cost = (p) => 200 + (p.blob ? p.blob.size : p.item?.locked ? p.item.size : 0), all = parts.reduce((n, p) => n + cost(p), 0); let done = 0, n = 0, last = 0, path = "";
  const tick = (x) => { done += x; const t = Date.now(); if (progress && t - last > 60) { last = t; progress(Math.min(0.999, done / all), path); } };
  for (const q of parts) {
    await rest(); stop(signal); const it = q.zip ? q.item : null, folder = it ? it.dir : !q.blob, goal = done + cost(q); path = cleanPath(q.path); if (enc.encode(path).length > 60000) path = path.slice(0, 15000) + extOf(path); path = name(path || "File", folder); if (!path) continue;
    let r, size = 0; const was = it?._, keep = it && !it.locked;
    try {
      if (folder) r = { way: 0, crc: 0, data: new Uint8Array() };
      else if (keep) { r = { way: was.way, crc: was.crc, data: await q.zip.packedOf(it) }; size = it.size; if ((r.data.size ?? r.data.length) !== it.packed) throw bad("This file is damaged."); }
      else { const b = it ? await q.zip.read(it, { password: q.password, signal, big: true }) : q.blob; size = b.size; r = await press(path, b, signal, tick); }
    } catch (e) {
      stop(signal); e = told(e, signal); e.path = path; if (!it || !(e instanceof ZipError) || e.kind === "password") throw e; // a missing password is asked for, damage is left behind
      left.push({ path, kind: e.kind }); done = goal; continue;
    }
    const nm = enc.encode(folder ? path + "/" : path), packed = r.data.size ?? r.data.length, at = out.at, D = q.date ?? it?.date, w = D && !isNaN(D) ? new Date(D) : new Date(), y = w.getFullYear();
    const time = y < 1980 ? 0 : (w.getHours() << 11) | (w.getMinutes() << 5) | (w.getSeconds() >> 1), day = y < 1980 ? 33 : (Math.min(127, y - 1980) << 9) | ((w.getMonth() + 1) << 5) | w.getDate(), flag = 0x800 | (keep ? was.flag & 6 : 0);
    const large = size >= FF || packed >= FF, far = at >= FF, need = Math.max(large || far ? 45 : 20, keep ? was.need & 255 : 0), same = (o, x) => o.u2(need).u2(flag).u2(r.way).u2(time).u2(day).u4(r.crc).u4(large ? FF : packed).u4(large ? FF : size).u2(nm.length).u2(x);
    const h = rec(large ? 50 : 30); same(h.u4(0x04034b50), large ? 20 : 0); let extra = null; if (large) { extra = h.b.subarray(30); view(extra).setUint32(0, 0x100001, true); view(extra).setUint32(4, size >>> 0, true); view(extra).setUint32(8, Math.floor(size / 2 ** 32), true); view(extra).setUint32(12, packed >>> 0, true); view(extra).setUint32(16, Math.floor(packed / 2 ** 32), true); }
    out.add(h.b.subarray(0, 30)); out.add(nm); if (extra) out.add(extra); if (r.data instanceof Blob) out.put(r.data); else out.add(r.data);
    const xl = large || far ? 4 + (large ? 16 : 0) + (far ? 8 : 0) : 0, c = rec(46), x = rec(xl); same(c.u4(0x02014b50).u2(keep ? (was.made & 0xff00) | Math.max(need, was.made & 255) : need), xl).u2(0).u2(0).u2(0).u4(keep ? was.attr : folder ? 16 : 0).u4(far ? FF : at);
    if (xl) { x.u2(1).u2(xl - 4); if (large) x.u8(size).u8(packed); if (far) x.u8(at); }
    dir.add(c.b); dir.add(nm); if (xl) dir.add(x.b); n++; done = Math.min(done, goal); tick(goal - done);
  }
  const from = out.at, len = dir.at; out.put(dir.blob());
  if (n >= 65535 || from >= FF || len >= FF) { const z = rec(76), at = out.at; z.u4(0x06064b50).u8(44).u2(45).u2(45).u4(0).u4(0).u8(n).u8(n).u8(len).u8(from).u4(0x07064b50).u4(0).u8(at).u4(1); out.add(z.b); }
  const e = rec(22), k = Math.min(n, 65535); e.u4(0x06054b50).u2(0).u2(0).u2(k).u2(k).u4(Math.min(len, FF)).u4(Math.min(from, FF)).u2(0); out.add(e.b);
  const z = out.blob("application/zip"); z.left = left; progress?.(1, ""); return z;
}
