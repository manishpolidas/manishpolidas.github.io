// Words that are still inside a broken PDF. Used by Repair PDF, after a repair or when no page could be put together.
// This file is two things. In a worker it digs: it finds the objects without the lists of the file, unpacks what can be unpacked, reads the drawing of each page up to where it is still right, and writes a small clean PDF that holds only text and fonts.
// On the page it reads that small PDF in the usual way, so letters, order and right to left are the same as everywhere here, and shows what was found.
// Rules: words from a damaged piece are marked, words that cannot be told apart are counted and not shown, and a gap is always written down.

/* ================= The digging ================= */
const HOLE = 0xffff, W = (c) => c === 32 || c === 10 || c === 13 || c === 9 || c === 12 || c === 0, D = (c) => c >= 48 && c < 58, DEL = new Uint8Array(65536); for (const c of "()<>[]{}/%") DEL[c.charCodeAt(0)] = 1;
const str = (a, i = 0, z = a.length) => { let s = ""; for (; i < z; i += 8192) s += String.fromCharCode.apply(null, a.subarray(i, Math.min(z, i + 8192))); return s; };
const codes = (s) => Array.from(s, (c) => c.charCodeAt(0)), find = (b, w, i, z = b.length) => { const c = codes(w); for (i = b.indexOf(c[0], i); i >= 0 && i + c.length <= z; i = b.indexOf(c[0], i + 1)) { let k = 1; while (k < c.length && b[i + k] === c[k]) k++; if (k === c.length) return i; } return -1; };

/* ---------- Objects: /Name, 12, {r: 7}, {s: [bytes]}, [..], Map ---------- */
const BAD = Symbol("bad"), END = Symbol("end"), WORD = /^(true|false|null)$/, NUM = /^[+-]?(\d+\.?\d*|\.\d+)$/;
/** One value at p.i. A letter that does not belong there gives BAD. */
function value(b, p, deep = 0) {
  for (;;) { while (p.i < p.z && W(b[p.i])) p.i++; if (b[p.i] !== 37) break; while (p.i < p.z && b[p.i] !== 10 && b[p.i] !== 13) p.i++; }
  if (p.i >= p.z || deep > 60) return BAD; const c = b[p.i];
  if (c === 47) { const a = p.i++; while (p.i < p.z && !W(b[p.i]) && !DEL[b[p.i]]) { if (b[p.i] === HOLE) p.taint = true; p.i++; } return str(b, a, p.i); }
  if (c === 40) return text(b, p);
  if (c === 60 && b[p.i + 1] !== 60) { const h = []; p.i++; while (p.i < p.z && b[p.i] !== 62) { const x = b[p.i++]; if (W(x)) continue; const v = x === HOLE ? HOLE : D(x) ? x - 48 : x > 64 && x < 71 ? x - 55 : x > 96 && x < 103 ? x - 87 : -1; if (v < 0) return BAD; h.push(v); } if (p.i++ >= p.z) return BAD; const s = []; for (let i = 0; i < h.length; i += 2) s.push(h[i] === HOLE || h[i + 1] === HOLE ? HOLE : h[i] * 16 + (h[i + 1] || 0)); return { s, hex: true }; }
  if (c === 60) {
    const m = new Map(); p.i += 2;
    for (;;) { const k = value(b, p, deep + 1); if (k === END) { p.i += 2; return m; } if (typeof k !== "string" || k[0] !== "/") { m.hurt = true; p.part = m; return deep ? BAD : m; } const v = value(b, p, deep + 1); if (v === BAD || v === END) { m.hurt = true; return deep ? BAD : m; } m.set(k, v); }
  }
  if (c === 62) return b[p.i + 1] === 62 ? END : BAD;
  if (c === 91) { const l = []; p.i++; for (;;) { while (p.i < p.z && W(b[p.i])) p.i++; if (b[p.i] === 93) { p.i++; return l; } const v = value(b, p, deep + 1); if (v === BAD || v === END) return BAD; l.push(v); } }
  if (c === 41 || c === 93 || c === 123 || c === 125) return BAD;
  const a = p.i; while (p.i < p.z && !W(b[p.i]) && !DEL[b[p.i]]) { if (b[p.i] === HOLE) p.taint = true; p.i++; } const s = str(b, a, p.i);
  if (NUM.test(s)) { if (!p.flat && /^\d+$/.test(s)) { const m = /^\s+(\d{1,5})\s+R(?![A-Za-z0-9])/.exec(str(b, p.i, Math.min(p.z, p.i + 14))); if (m) { p.i += m[0].length; return { r: +s }; } } return +s; }
  return WORD.test(s) ? { w: s } : p.flat && s.length < 4 ? { op: s } : p.taint && s.includes("\uffff") ? { op: "\uffff" } : BAD;
}
function text(b, p) {
  const s = []; let n = 1; p.i++;
  for (; p.i < p.z; p.i++) {
    let c = b[p.i];
    if (c === 92) { c = b[++p.i]; const k = "nrtbf".indexOf(String.fromCharCode(c)); if (k >= 0) s.push([10, 13, 9, 8, 12][k]); else if (c >= 48 && c < 56) { let v = c - 48; for (let j = 0; j < 2 && b[p.i + 1] >= 48 && b[p.i + 1] < 56; j++) v = v * 8 + b[++p.i] - 48; s.push(v & 255); } else if (c === 13) { if (b[p.i + 1] === 10) p.i++; } else if (c !== 10 && c !== undefined) s.push(c); continue; }
    if (c === 40) n++; else if (c === 41 && !--n) { p.i++; return { s }; } s.push(c);
  } return BAD;
}
const put = (v) => typeof v === "string" ? v : typeof v === "number" ? (Number.isInteger(v) ? String(v) : v.toFixed(5)) : v instanceof Map ? `<<${[...v].map(([k, x]) => `${k} ${put(x)}`).join(" ")}>>` : Array.isArray(v) ? `[${v.map(put).join(" ")}]` : v?.s ? `<${v.s.map((c) => (c & 255).toString(16).padStart(2, "0")).join("")}>` : v?.r != null ? `${v.r} 0 R` : v?.w || "null";

/* ---------- Unpacking ---------- */
const LEN = [], DIST = []; for (let i = 0, b = 3; i < 28; i++) { const x = i < 8 ? 0 : (i >> 2) - 1; LEN.push([b, x]); b += 1 << x; } LEN.push([258, 0]); for (let i = 0, b = 1; i < 30; i++) { const x = i < 4 ? 0 : (i >> 1) - 1; DIST.push([b, x]); b += 1 << x; }
function tree(l) {
  const n = new Uint16Array(16), at = new Uint16Array(16), v = new Uint16Array(l.length); let left = 1; for (const x of l) n[x]++; n[0] = 0;
  for (let i = 1; i < 16; i++) { left = left * 2 - n[i]; if (left < 0) return null; at[i] = at[i - 1] + n[i - 1]; } l.forEach((x, i) => { if (x) v[at[x]++] = i; });
  const fast = new Uint16Array(1024); let code = 0, k = 0; for (let len = 1; len < 11; len++) { for (let j = 0; j < n[len]; j++, k++, code++) { let r = 0; for (let q = 0; q < len; q++) if (code & (1 << q)) r |= 1 << (len - 1 - q); for (; r < 1024; r += 1 << len) fast[r] = (v[k] << 4) | len; } code <<= 1; }
  return { n, v, fast, open: left > 0 };
}
let FIX;
/** Unpacks b. state: whole, cut (the end is gone, all before it is right) or bad (somewhere before "at" the bytes are wrong). keep: the steps are kept as well, and wrong ones are passed over, for mending. */
function inflate(b, { max = 6e7, keep = false } = {}) {
  let i = 0, bit = 0, n = 0, end = b.length, o = new Uint8Array(Math.min(max, Math.max(1024, b.length * 4))), p = 0, state = "", err = -1, last = 0; const T = keep ? [] : null;
  const zero = zeros(b); if (zero >= 0) end = zero; // a run of empty bytes: a lost part of the disk
  if (end > 2 && (b[0] & 15) === 8 && ((b[0] << 8) | b[1]) % 31 === 0) i = 2; else return { out: o.subarray(0, 0), state: end < 3 ? "cut" : "bad", err: 0, T };
  const need = (k) => { while (n < k) { if (i >= end) return false; bit |= b[i++] << n; n += 8; } return true; }, bits = (k) => { if (!k) return 0; if (!need(k)) return -1; const v = bit & ((1 << k) - 1); bit >>>= k; n -= k; return v; };
  const sym = (t) => { while (n < 15 && i < end) { bit |= b[i++] << n; n += 8; } const f = t.fast[bit & 1023]; if (f & 15 && (f & 15) <= n) { bit >>>= f & 15; n -= f & 15; return f >> 4; } let c = 0, first = 0, at = 0; for (let k = 1; k < 16; k++) { if (k > n) return -1; c |= (bit >>> (k - 1)) & 1; const m = t.n[k]; if (c - m < first) { bit >>>= k; n -= k; return t.v[at + c - first]; } at += m; first = (first + m) << 1; c <<= 1; } return -2; };
  const room = (k) => { if (p + k > o.length) { const x = new Uint8Array(Math.max(o.length * 2, p + k)); x.set(o); o = x; } };
  run: while (!last) {
    last = bits(1); const kind = bits(2); if (last < 0 || kind < 0) { state = "cut"; break; } let l, d;
    if (kind === 0) { bit = 0; i -= n >> 3; n = 0; if (i + 4 > end) { state = "cut"; break; } const k = b[i] | (b[i + 1] << 8); if ((k ^ 0xffff) !== (b[i + 2] | (b[i + 3] << 8))) { state = "bad"; err = p; break; } i += 4; room(k); const m = Math.min(k, end - i); o.set(b.subarray(i, i + m), p); if (T) for (let q = 0; q < m; q++) T.push(-1 - b[i + q]); p += m; i += m; if (m < k) { state = "cut"; break; } continue; }
    if (kind === 3) { state = "bad"; err = p; break; }
    if (kind === 1) { FIX ||= [tree(Array.from({ length: 288 }, (_, x) => (x < 144 ? 8 : x < 256 ? 9 : x < 280 ? 7 : 8))), tree(Array(30).fill(5))]; [l, d] = FIX; }
    else {
      const a = bits(5), c = bits(5), e = bits(4); if (a < 0 || c < 0 || e < 0) { state = "cut"; break; } const q = new Uint8Array(19); for (let k = 0; k < e + 4; k++) { const v = bits(3); if (v < 0) { state = "cut"; break run; } q[[16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15][k]] = v; }
      const t = tree(q), all = new Uint8Array(a + c + 258); if (!t || a > 29) { state = "bad"; err = p; break; } let k = 0;
      while (k < all.length) { const s = sym(t); if (s === -1) { state = "cut"; break run; } if (s < 0) { state = "bad"; err = p; break run; } if (s < 16) { all[k++] = s; continue; } const v = s === 16 ? all[k - 1] : 0, r = s === 16 ? bits(2) + 3 : s === 17 ? bits(3) + 3 : bits(7) + 11; if (k + r > all.length || (s === 16 && !k)) { state = "bad"; err = p; break run; } all.fill(v, k, k + r); k += r; }
      l = tree(all.subarray(0, a + 257)); d = tree(all.subarray(a + 257)); if (!l || !d || !all[256]) { state = "bad"; err = p; break; }
    }
    for (;;) {
      const s = sym(l); if (s === -1) { state = "cut"; break run; } if (s === 256) break;
      if (s >= 0 && s < 256) { if (p >= o.length) room(1); o[p++] = s; T?.push(-1 - s); }
      else {
        let k = s > 256 && s < 286 ? LEN[s - 257] : null, x = k ? bits(k[1]) : 0; if (x < 0) { state = "cut"; break run; } const f = k ? sym(d) : -2, g = f >= 0 && f < 30 ? DIST[f] : null, y = g ? bits(g[1]) : 0; if ((k && f === -1) || y < 0) { state = "cut"; break run; }
        if (!k || !g || g[0] + y > p) { if (err < 0) err = p; if (!keep || (T.wrong = (T.wrong || 0) + 1) > 400) { state = "bad"; break run; } bit >>>= 1; n = Math.max(0, n - 1); continue; }
        const len = k[0] + x, far = g[0] + y; room(len); for (let q = 0; q < len; q++, p++) o[p] = o[p - far]; T?.push(len, far);
      }
      if (p > max) { state = "cut"; break run; }
    }
  }
  if (!state) { bit = 0; i -= n >> 3; const sum = i + 4 <= b.length ? ((b[i] << 24) | (b[i + 1] << 16) | (b[i + 2] << 8) | b[i + 3]) >>> 0 : -1; if (err >= 0) state = "bad"; else if (sum < 0) state = "whole"; else { let x = 1, y = 0; for (let q = 0; q < p;) { for (const z = Math.min(p, q + 3800); q < z; q++) { x += o[q]; y += x; } x %= 65521; y %= 65521; } state = ((y * 65536 + x) >>> 0) === sum ? "whole" : "bad"; } }
  return { out: o.subarray(0, p), state, err, T, zero: zero >= 0 };
}
/** Where a long run of empty bytes begins. Packed text never has one. */
function zeros(b) { for (let i = b.indexOf(0); i >= 0; i = b.indexOf(0, i + 1)) { let k = i; while (b[k] === 0) k++; if (k - i > 23) return i; i = k; } return -1; }
/** Letters that stand for bytes. A letter that does not belong there says that this place is damaged. */
function plain(b, five, soft) {
  const o = []; let v = 0, n = 0, state = "cut"; const base = five ? 85 : 16, group = five ? 5 : 2;
  for (let i = 0; i < b.length; i++) {
    const c = b[i]; if (c === (five ? 126 : 62)) { state = "whole"; break; } if (W(c) && c) continue; if (five && c === 122 && !n) { o.push(0, 0, 0, 0); continue; }
    let x = five ? c - 33 : D(c) ? c - 48 : (c | 32) > 96 && (c | 32) < 103 ? (c | 32) - 87 : -1; if (!(x >= 0 && x < base)) { state = "bad"; if (!soft) break; x = 0; }
    v = v * base + x; if (++n === group) { if (five) o.push((v / 16777216) & 255, (v >>> 16) & 255, (v >>> 8) & 255); o.push(v & 255); v = n = 0; }
  }
  if (five && n > 1) { for (let i = n; i < 5; i++) v = v * 85 + 84; for (let i = 0; i < n - 1; i++) o.push(Math.floor(v / 256 ** (3 - i)) & 255); } return { out: new Uint8Array(o), state };
}
function lzw(b) {
  const o = []; let t = [], w = 9, v = 0, n = 0, was = null; const wipe = () => { t = Array.from({ length: 258 }, (_, i) => [i]); w = 9; was = null; }; wipe();
  for (const c of b) { v = ((v << 8) | c) & 0xffffff; n += 8; if (n < w) continue; const k = (v >> (n - w)) & ((1 << w) - 1); n -= w; if (k === 256) { wipe(); continue; } if (k === 257) return { out: new Uint8Array(o), state: "whole" };
    const e = k < t.length ? t[k] : was && k === t.length ? [...was, was[0]] : null; if (!e) return { out: new Uint8Array(o), state: "bad" }; for (const x of e) o.push(x); if (was) t.push([...was, e[0]]); was = e; if (t.length + 1 >= 1 << w && w < 12) w++; }
  return { out: new Uint8Array(o), state: "cut" };
}
const worse = (a, b) => (a === "bad" || b === "bad" ? "bad" : a === "cut" || b === "cut" ? "cut" : "whole");

/* ---------- The file without its lists ---------- */
class File1 {
  constructor(b, tell) { this.b = b; this.o = new Map(); this.loose = []; this.lock = false; this.tell = tell; this.scan(); }
  get(v) { for (let k = 0; v?.r != null && k < 9; k++) v = this.o.get(v.r)?.v; return v?.r != null ? undefined : v; }
  scan() {
    const b = this.b, z = b.length; let i = 0, said = 0, open = 0; const gaps = [];
    for (;;) {
      const k = b.indexOf(111, i); if (k < 0) break; if (k - said > 4e6) { said = k; this.tell((k / z) * 0.5); }
      if (b[k + 1] !== 98 || b[k + 2] !== 106 || !(W(b[k - 1]) || D(b[k - 1]))) { i = k + 1; continue; }
      let j = k - 1; while (j > 0 && W(b[j])) j--; let e = j; while (D(b[j])) j--; if (e === j || !W(b[j])) { i = k + 3; continue; } while (j > 0 && W(b[j])) j--; e = j; while (j >= 0 && D(b[j])) j--; if (e === j || e - j > 8) { i = k + 3; continue; }
      const n = +str(b, j + 1, e + 1); if (j + 1 > open) gaps.push([open, j + 1]); i = open = this.object(n, k + 3);
    }
    if (open < z) gaps.push([open, z]); for (const [a, e] of gaps) this.lost(a, e);
    const t = str(b, Math.max(0, z - 4096)); if (/\/Encrypt\s+\d/.test(t) || /\/Encrypt\s+\d/.test(str(b, 0, Math.min(z, 4096)))) this.lock = true;
    for (const { v } of this.o.values()) if (v instanceof Map && ((v.get("/Type") === "/XRef" && v.has("/Encrypt")) || (v.has("/O") && v.has("/U") && v.has("/P") && v.has("/V")))) this.lock = true;
    if (this.lock) return; const packs = [...this.o.values()].filter((x) => x.v instanceof Map && x.v.get("/Type") === "/ObjStm" && x.st); for (const x of packs) this.pack(x);
  }
  object(n, i) {
    const b = this.b, far = Math.min(b.length, i + 4e6); let q = find(b, "endobj", i, Math.min(far, i + 65536)); if (q < 0) q = find(b, "endobj", i, far); const p = { i, z: q < 0 ? far : q }, v = value(b, p); if (v === BAD) return i; const x = { v, at: i, hurt: !!v?.hurt || zeros(b.subarray(i, p.i)) >= 0 }; let e = p.i; // a run of zeros reads like space, so what it wiped out would go unseen
    if (v instanceof Map) { while (W(b[e])) e++; if (v.hurt) { const s = find(b, "stream", e, Math.min(b.length, e + 4000)), o = find(b, "endobj", e, Math.min(b.length, e + 4000)); if (s >= 0 && (o < 0 || s < o) && str(b, s - 3, s) !== "end" && !/\d obj|endobj|endstream/.test(str(b, e, s)) && zeros(b.subarray(i, s)) < 0) e = s; } if (str(b, e, e + 6) === "stream") e = this.stream(x, e + 6); }
    const was = this.o.get(n); if (!was || !x.hurt || was.hurt) this.o.set(n, x); x.n = n; return e;
  }
  stream(x, a) {
    const b = this.b; if (b[a] === 13) a++; if (b[a] === 10) a++; let L = x.v.get("/Length"), z = -1; if (L?.r != null) L = this.o.get(L.r)?.v;
    if (typeof L === "number" && L >= 0) { let e = a + L; while (W(b[e]) && e < a + L + 4) e++; if (str(b, e, e + 9) === "endstream") z = a + L; }
    if (z < 0) { z = find(b, "endstream", a); const m = this.next(a, z < 0 ? b.length : z); if (m >= 0) z = m; x.open = z < 0; if (z < 0) z = b.length; else if (m < 0) { if (b[z - 1] === 10) z--; if (b[z - 1] === 13) z--; } }
    x.st = [a, z]; return z;
  }
  /** The next object, when the end of this one is gone. */
  next(a, z) { for (let i = find(this.b, " obj", a, z); i >= 0; i = find(this.b, " obj", i + 4, z)) { const m = /[\r\n](\d{1,8}) \d{1,5}$/.exec(str(this.b, Math.max(a, i - 18), i)); if (m && (this.b[i + 4] === 10 || this.b[i + 4] === 13 || this.b[i + 4] === 60 || this.b[i + 4] === 32)) return i - m[0].length; } return -1; }
  /** Packed pieces whose object lost its beginning. */
  lost(a, z) { const b = this.b; for (let i = find(b, "stream", a, z); i >= 0; i = find(b, "stream", i + 6, z)) { if (str(b, i - 3, i) === "end") continue; const x = { v: new Map(), at: i, anon: true, hurt: true }, back = str(b, Math.max(a, i - 400), i), f = [...back.matchAll(/\/(FlateDecode|ASCII85Decode|ASCIIHexDecode|LZWDecode|DCTDecode)/g)].map((m) => m[0]); if (/\/Subtype\s*\/Image|\/Length1|\/FontFile/.test(back)) continue; if (f.length) x.v.set("/Filter", f); const e = this.stream(x, i + 6); if (!f.length && (b[x.st[0]] & 15) === 8) x.v.set("/Filter", "/FlateDecode"); this.loose.push(x); i = Math.max(i, e - 6); } }
  /** All of a piece, unpacked. */
  data(x, o = {}) {
    if (!x?.st) return null; if (x.d && !o.max && !o.keep) return x.d; let b = this.b.subarray(...x.st), state = x.open ? "cut" : "whole", f = this.get(x.v.get("/Filter")), r = null; const l = f == null ? [] : (Array.isArray(f) ? f : [f]).map((y) => this.get(y));
    for (const y of l) {
      let q; if (y === "/FlateDecode" || y === "/Fl") { q = r = inflate(b, o); if (q.state === "cut" && !q.zero && !o.max && !x.open) q.state = "bad"; // the file goes on, so the end was not just cut off: foreign bytes may have been read
        if (q.state === "whole") state = "whole"; } else if (y === "/ASCII85Decode" || y === "/A85") q = plain(b, true, o.keep); else if (y === "/ASCIIHexDecode" || y === "/AHx") q = plain(b, false, o.keep); else if (y === "/LZWDecode" || y === "/LZW") q = lzw(b); else return null;
      b = q.out; state = q.state === "whole" && y[1] === "F" ? "whole" : worse(state, q.state);
    }
    const d = { b, state, packed: l.length > 0, T: r?.T, err: r?.err ?? -1 }; if (!l.length && zeros(b) >= 0) { d.b = b.subarray(0, zeros(b)); d.state = "cut"; } if (!o.max && !o.keep && b.length < 4e6) x.d = d; return d;
  }
  /** Objects that are packed together. */
  pack(x) {
    const d = this.data(x), n = this.get(x.v.get("/N")), first = this.get(x.v.get("/First")); if (!d || !(first > 0) || this.get(x.v.get("/DecodeParms"))) return;
    const head = str(d.b, 0, Math.min(first, d.b.length)).trim().split(/\s+/).map(Number); for (let k = 0; k < Math.min(n || 1e6, head.length >> 1); k++) {
      const p = { i: first + head[2 * k + 1], z: d.b.length }; if (!(p.i < p.z)) continue; const v = value(d.b, p); if (v === BAD || (v?.hurt && d.state !== "whole")) continue; const was = this.o.get(head[2 * k]); if (was && (was.at > x.at || (d.state === "bad" && !was.doubt))) continue; this.o.set(head[2 * k], { v, at: x.at + k / 1e5, n: head[2 * k], doubt: d.state === "bad" });
    }
  }
}

/* ---------- The drawing of a page ---------- */
const A6 = "nnnnnn", OPS = { Tj: "s", TJ: "a", "'": "s", '"': "nns", Tf: "/n", Td: "nn", TD: "nn", Tm: A6, "T*": "", Tc: "n", Tw: "n", Tz: "n", TL: "n", Ts: "n", Tr: "n", BT: "", ET: "", q: "", Q: "", cm: A6, gs: "/", re: "nnnn", m: "nn", l: "nn", c: A6, v: "nnnn", y: "nnnn", h: "", W: "", "W*": "", n: "", f: "", F: "", "f*": "", B: "", "B*": "", b: "", "b*": "", S: "", s: "", w: "n", J: "n", j: "n", M: "n", i: "n", d: "an", ri: "/", g: "n", G: "n", rg: "nnn", RG: "nnn", k: "nnnn", K: "nnnn", cs: "/", CS: "/", sc: null, scn: null, SC: null, SCN: null, sh: "/", Do: "/", BMC: "/", BDC: "/?", MP: "/", DP: "/?", EMC: "", BX: "", EX: "", d0: "nn", d1: A6 };
const kindOf = (v) => (typeof v === "number" ? "n" : typeof v === "string" ? "/" : Array.isArray(v) ? "a" : v?.s ? "s" : "?");
/** Goes through the commands of a drawing. each(op, args, from, tainted) for a good one, odd(place) for a bad one: true ends it. */
function walk(a, i, z, each, odd) {
  const p = { i, z, flat: true }; let args = [], from = i; const no = (at) => { args = []; p.taint = false; if (odd(at)) return true; while (p.i < z && !W(a[p.i])) p.i++; if (p.i <= at) p.i = at + 1; return false; };
  for (;;) {
    while (p.i < z && W(a[p.i])) p.i++; if (p.i >= z) return; if (!args.length) from = p.i; const at = p.i, v = value(a, p);
    if (v === BAD || v === END) { if (p.i >= z && at < z && v === BAD) { if (each(null, null, at)) return; if (odd(at, true)) return; } if (no(at)) return; continue; }
    if (v?.op == null) { args.push(v); if (args.length > 40) { if (no(at)) return; } continue; }
    if (v.op === "\uffff") { args = []; p.taint = false; continue; }
    if (v.op === "BI") { let e = p.i; do e = find2(a, e + 1, z); while (e >= 0 && !(W(a[e - 1]) && (e + 2 >= z || W(a[e + 2])))); if (e < 0) { if (no(at)) return; continue; } p.i = e + 2; args = []; continue; }
    const want = OPS[v.op]; if (want === undefined || (want !== null && (args.length !== want.length || !args.every((x, k) => want[k] === "?" || want[k] === kindOf(x))))) { if (p.taint) { args = []; p.taint = false; continue; } if (no(at)) return; continue; }
    if (each(v.op, args, from, p.taint)) return; args = []; p.taint = false;
  }
}
const find2 = (a, i, z) => { for (; i < z - 1; i++) if (a[i] === 69 && a[i + 1] === 73) return i; return -1; };
const troubleAt = (a, i, z) => { let t = -1; walk(a, i, z, () => false, (at, end) => { if (!end || z === a.length) t = at; return true; }); return t; };
const LINE = /(?:T[jJdDm*]|ET|BT|Q)[\s\uffff]/g;
/** The first command after i that surely begins there. */
const sync = (a, i) => { const s = str(a, i, Math.min(a.length, i + 3000)); LINE.lastIndex = 0; const m = LINE.exec(s); return m ? i + m.index + m[0].length - 1 : -1; };

/**
 * A packed drawing with wrong bytes inside. The packing goes on behind the damage, but it copies words from further up, and it counts from a wrong place then.
 * The right step is the only one with which everything behind the damage is a drawing again without one fault. When more than one fits, none is taken, and copied parts from before stay open.
 */
let spent = 0; // looking for the right step takes time, so a file with very many damaged pages gets a limit
function mendDrawing(d) {
  const T = d.T, bad = troubleAt(d.b, 0, d.b.length), t0 = Math.min(...[bad, d.err].filter((x) => x >= 0), d.b.length); if (!T?.length || t0 >= d.b.length - 300 || spent > 25000) return { a: d.b, stop: t0, more: null };
  const n = d.b.length, g0 = Math.max(0, t0 - 60), at = [], step = []; for (let k = 0, p = 0; k < T.length;) { at.push(p); step.push(k); if (T[k] < 0) { p++; k++; } else { p += T[k]; k += 2; } }
  const from = (p) => { let a = 0, b = at.length; while (a < b) { const m = (a + b) >> 1; at[m] < p ? (a = m + 1) : (b = m); } return a; };
  // Only what stands behind g1 is built: place 0 of the answer is g1.
  const build = (g1, z, shift) => { const o = new Uint16Array(z - g1).fill(HOLE), k0 = from(g1), s0 = at[k0] ?? z; for (let k = k0; k < at.length && at[k] < z; k++) { const s = step[k], p = at[k]; if (T[s] < 0) { o[p - g1] = -1 - T[s]; continue; } const far = T[s + 1], m = Math.min(T[s], z - p); for (let q = 0; q < m; q++) { const x = p + q - far; o[p + q - g1] = x >= s0 ? o[x - g1] : shift != null && x + shift >= 0 && x + shift < g0 ? d.b[x + shift] : HOLE; } } return o; };
  // Good commands count for a step, faults against it.
  const rate = (o, i, z) => { let bad = 0, good = 0; walk(o, i, z, (op, v, at, taint) => { if (op && !taint) good += /^T[jJdDm]$/.test(op) ? 2 : 1; return false; }, (x, end) => { if (!end) bad++; return bad > 40; }); return { bad, good, sum: good - bad * 4 }; };
  let best = null; const t9 = Date.now();
  for (const wide of [80, 140, 200, 280, 400, 600, 900]) {
    const g1 = t0 + wide, z = Math.min(n, g1 + 1400), all = Math.min(n, g1 + 9000); if (z - g1 < 250) break; let ok = [];
    for (let s = -1500; s <= 1500; s++) { const o = build(g1, z, s), a = sync(o, 0); if (a >= 0) ok.push([s, rate(o, a, o.length)]); }
    ok = ok.sort((a, b) => b[1].sum - a[1].sum).slice(0, 12).map(([s]) => { const o = build(g1, all, s); return [s, rate(o, sync(o, 0), o.length), o]; }).sort((a, b) => b[1].sum - a[1].sum); if (!ok.length) continue;
    const [one, two] = ok, clear = one[1].good > 12 && one[1].bad <= one[1].good / 40 && (!two || two[1].sum < one[1].sum * 0.75 || str(two[2]) === str(one[2]));
    if (clear) { best = { g1, shift: one[0] }; break; }
  }
  spent += Date.now() - t9; if (!best) return { a: d.b, stop: t0, more: null }; // no sure step: nothing behind the damage is used
  let g1 = best.g1; for (let g = t0 + 40; g < best.g1; g += 40) { const z = Math.min(n, best.g1 + 300), o = build(g, z, best.shift), a = sync(o, 0); if (a >= 0 && !rate(o, a, o.length).bad) { g1 = g; break; } }
  const o = build(g1, n, best.shift), a = sync(o, 0); return { a: d.b, stop: t0, more: a < 0 ? null : { a: o, from: a } };
}

const NAMED = /^\/(WinAnsi|MacRoman|Standard|MacExpert|PDFDoc)Encoding$/, NICK = /^\/(?:g|G|c|C|cid|CID|glyph|index|uni?0*|a|A|H|R|S)?\d+$/, BASE = /^\/(?:[A-Z]{6}\+)?(Helvetica|Times|Courier|Arial)/, MARK = "\u00a4\u00a6\u00a4";
/** What is left of the lists, the pages and the pieces, and the small clean PDF made of them. */
function dig(bytes, tell) {
  const F = new File1(bytes, tell), G = (v) => F.get(v), out = [null, null, null], Z = bytes.length, tail = str(bytes, Math.max(0, Z - 3000)).replace(/[\0\s]+$/, ""), facts = { lock: F.lock, size: Z, short: !/%%EOF/.test(tail.slice(-1200)), should: 0, pics: [], notes: [], outline: [], title: "", dead: 0 };
  for (const { v } of F.o.values()) if (v instanceof Map && v.has("/Linearized")) facts.should = +G(v.get("/L")) || 0; if (facts.should && facts.should <= Z) facts.should = 0;
  if (F.lock) return { facts, plan: [] };
  const isMap = (v) => v instanceof Map, objs = [...F.o.values()].sort((a, b) => a.at - b.at), used = new Set(), streamOf = (r) => { for (let k = 0; r?.r != null && k < 5; k++) { const x = F.o.get(r.r); if (x?.st) return x; r = x?.v; } return null; };

  /* Pages, in the order of the list of pages when that is left. */
  const pageLike = (x) => isMap(x.v) && !x.st && (x.v.get("/Type") === "/Page" || (x.v.has("/Contents") && !x.v.has("/Subtype") && (x.v.has("/MediaBox") || x.v.has("/Parent") || x.v.has("/Resources")))), kids = (v) => (isMap(v) && v.has("/Kids") && v.get("/Type") !== "/Outlines" && !v.has("/T") && !v.has("/FT") && !v.has("/Limits") && !v.has("/Names") ? G(v.get("/Kids")) : null);
  const child = new Set(), nodes = objs.filter((x) => Array.isArray(kids(x.v)) && (x.v.get("/Type") === "/Pages" || x.v.has("/Count"))); for (const x of nodes) for (const k of kids(x.v)) if (k?.r != null) child.add(k.r);
  const tops = nodes.filter((x) => !child.has(x.n)), pages = [], seen = new Set(); let sure = tops.length === 1;
  const down = (x, up) => { if (seen.has(x)) return; seen.add(x); if (x.hurt) sure = false; const l = kids(x.v), res = x.v.get("/Resources") || up.res, box = x.v.get("/MediaBox") || up.box; for (const k of l) { const y = F.o.get(k?.r); if (y && Array.isArray(kids(y.v)) && !pageLike(y)) down(y, { res, box }); else if (y && isMap(y.v) && pageLike(y)) { if (!seen.has(y)) { seen.add(y); pages.push({ x: y, res: y.v.get("/Resources") || res, box: y.v.get("/MediaBox") || box }); } } else { const c = G(x.v.get("/Count")); if (c !== l.length) sure = false; pages.push({ gone: true }); } } };
  if (sure) down(tops[0], {}); else for (const x of tops) down(x, {}); if (sure) pages.forEach((p, i) => (p.no = i + 1));
  for (const x of objs) if (pageLike(x) && !seen.has(x)) { let u = G(x.v.get("/Parent")), res = x.v.get("/Resources"), box = x.v.get("/MediaBox"); for (let k = 0; isMap(u) && k < 20; k++, u = G(u.get("/Parent"))) { res ||= u.get("/Resources"); box ||= u.get("/MediaBox"); } pages.push({ x, res, box }); }
  const shared = pages.map((p) => G(p.res)).filter(isMap), everyFont = new Map(); for (const r of [...shared, ...objs.filter((x) => x.st && isMap(x.v) && x.v.has("/Resources")).map((x) => G(x.v.get("/Resources"))).filter(isMap)]) { const f = G(r.get("/Font")); if (isMap(f)) for (const [k, v] of f) { if (!everyFont.has(k)) everyFont.set(k, new Map()); everyFont.get(k).set(v?.r ?? put(v), v); } }
  for (const x of objs) if (isMap(x.v) && x.v.get("/Type") === "/Font" && typeof x.v.get("/Name") === "string") { const k = x.v.get("/Name"); if (!everyFont.has(k)) everyFont.set(k, new Map([[x.n, { r: x.n }]])); }

  /* Fonts: ok, doubt or lost. A font whose list of letters is gone gives other letters than the page shows, so its text is not used. */
  const fonts = new Map(), nice = (v) => { const e = G(v); if (typeof e === "string") return NAMED.test(e); if (!isMap(e)) return false; const l = G(e.get("/Differences")), names = Array.isArray(l) ? l.filter((x) => typeof x === "string") : []; return names.length ? names.filter((n) => NICK.test(n)).length < names.length * 0.2 : NAMED.test(e.get("/BaseEncoding") || ""); };
  const fontOf = (v) => {
    const f = G(v), key = v?.r ?? f; if (fonts.has(key)) return fonts.get(key); const src = F.o.get(v?.r), r = { state: "lost", wide: false, v }; fonts.set(key, r); if (!isMap(f)) return r; const two = f.get("/Subtype") === "/Type0"; r.wide = two;
    const enc = G(f.get("/Encoding")), tu = f.has("/ToUnicode") ? streamOf(f.get("/ToUnicode")) : null, td = tu && F.data(tu); let ok = false; if (two && typeof enc !== "string") { r.wide = true; if (streamOf(f.get("/Encoding"))) return r; }
    if (td && td.state === "whole" && td.b.length) { ok = true; r.map = true; } else if (two) { const k = G(G(f.get("/DescendantFonts"))?.[0]), info = isMap(k) && G(k.get("/CIDSystemInfo")), ord = isMap(info) && G(info.get("/Ordering")); ok = ord?.s && /^(Japan1|GB1|CNS1|Korea1|KR)$/.test(str(Uint8Array.from(ord.s))); }
    else if (nice(f.get("/Encoding"))) ok = true; else if (f.get("/Subtype") !== "/Type3") { const ds = G(f.get("/FontDescriptor")), file = isMap(ds) && ["/FontFile", "/FontFile2", "/FontFile3"].map((k) => ds.get(k)).find(Boolean); if (!file && BASE.test(G(f.get("/BaseFont")) || "")) ok = true; else if (file && !f.has("/ToUnicode")) { const x = streamOf(file), d = x && F.data(x); if (d?.state === "whole") { ok = true; r.file = true; r.guess = true; } } }
    // Without its widths the letters stand in wrong places, and words run together.
    const low = two ? F.o.get((G(f.get("/DescendantFonts")) || [])[0]?.r) : src, wide = two ? isMap(low?.v) && !low.hurt && Array.isArray(G(low.v.get("/W")) || []) : f.get("/Subtype") === "/Type3" || BASE.test(G(f.get("/BaseFont")) || "") || Array.isArray(G(f.get("/Widths")));
    if (ok) r.state = src?.doubt || src?.hurt || low?.doubt || !wide || r.guess || (f.has("/ToUnicode") && !r.map) ? "doubt" : "ok"; return r;
  };

  /* A small PDF is written: only text, fonts and the pieces a drawing calls. */
  const add = (s) => (out.push(s), out.length - 1), done = new Map(), bin = (head, b) => ({ head, b });
  const copy = (v, font, deep = 0) => { if (v?.r != null) { const k = v.r + (font ? "f" : ""); if (done.has(k)) return { r: done.get(k) }; const x = F.o.get(v.r); if (!x || deep > 40) return { w: "null" }; const id = add(null); done.set(k, id); out[id] = x.st ? (() => { const d = F.data(x); if (!d) return bin(copyMap(new Map([...x.v].filter(([a]) => a !== "/Length")), font, deep), bytes.subarray(...x.st)); const m = new Map([...x.v].filter(([a]) => !["/Length", "/Filter", "/DecodeParms"].includes(a))); return bin(copyMap(m, font, deep), d.b); })() : put(copy(x.v, font, deep + 1)); return { r: id }; } return Array.isArray(v) ? v.map((x) => copy(x, font, deep + 1)) : isMap(v) ? copyMap(v, font, deep) : v; };
  const copyMap = (m, font, deep) => new Map([...m].filter(([k]) => k !== "/Parent" && k !== "/StructParents" && k !== "/Metadata" && !(font && !font.file && /^\/FontFile/.test(k))).map(([k, v]) => [k, copy(v, font, deep + 1)]));
  const helper = add("<</Type/Font/Subtype/Type1/BaseFont/Helvetica/Encoding/WinAnsiEncoding>>");
  const hexed = (l) => `<${l.map((c) => c.toString(16).padStart(2, "0")).join("")}>`, hole = hexed(codes(MARK));
  /** Turns a drawing into one with text only. st: what it does to the piece: {doubt, dead: lines that cannot be told apart, said: texts} */
  function clean(a, i, z, res, st, depth, stopAt) {
    const o = [], F1 = new Map(), forms = new Map(), have = G(G(res)?.get?.("/Font")), xo = G(G(res)?.get?.("/XObject")); let cur = st.cur || null, size = st.size || 12, inBT = false, started = false, tm = "1 0 0 1 0 0", open = 0, noted = null; const pick = (name) => {
      if (F1.has(name)) return F1.get(name); let v = isMap(have) ? have.get(name) : null, guess = false; if (!v) { const l = everyFont.get(name); guess = true; if (l?.size === 1) v = [...l.values()][0]; else if (l) { const f = [...l.values()].map(fontOf); if (f.every((x) => x.state !== "lost" && !x.wide && !x.map && nice(G(x.v)?.get("/Encoding")))) v = f[0].v; } }
      let f = v ? { ...fontOf(v) } : { state: everyFont.has(name) ? "lost" : "raw", wide: false }; if (guess && f.state === "ok") f.state = "doubt"; f.name = name; f.id = "/R" + (F1.size + 1); f.out = f.state === "raw" ? { r: helper } : f.state === "lost" ? { r: helper } : copy(f.v, fontOf(f.v)); F1.set(name, f); return f;
    };
    if (cur) { cur = pick(cur.name); o.push(`${cur.id} ${put(size)} Tf`); } // the font that was set before this piece began
    const show = (l) => {
      const f = cur; if (noted && (f?.state === "ok" || f?.state === "doubt")) o[noted.i] = noted.s; noted = null; // the noted text counts only with a font that is whole: the font is often named after the note
      if ((f?.state === "lost" || f?.state === "raw") && (f.wide || l.every((x) => !x?.s || (x.s.length % 2 === 0 && x.s[0] === 0)))) { const t = l.filter((x) => x?.s).flatMap((x) => { const r = []; for (let k = 0; k + 1 < x.s.length; k += 2) { const c = x.s[k] * 256 + x.s[k + 1]; r.push(c > 2 && c < 98 ? c + 29 : 0xb7); } return r; }); if (t.length) { st.doubt = st.raw = true; st.said++; return `/RH ${put(size)} Tf ${hexed(t)} Tj ${f.id} ${put(size)} Tf`; } }
      if (!f || f.state === "lost") { st.dead++; return `/RH ${put(size)} Tf ${hole} Tj ${f ? `${f.id} ${put(size)} Tf` : ""}`; } if (f.state === "doubt") st.doubt = true; if (f.state === "raw") { st.doubt = st.raw = true; } st.said++;
      const parts = []; let run = null, gap = false; for (const x of l) { if (typeof x === "number") { (run ||= []).push(put(x)); continue; } if (!x?.s) continue; const s = x.s, w = f.wide ? 2 : 1; let h = []; for (let k = 0; k < s.length; k += w) { const no = s[k] === HOLE || (w > 1 && s[k + 1] === HOLE); if (no) { if (h.length) { (run ||= []).push(hexed(h)); h = []; } if (run) { parts.push(run); run = null; } if (!gap) parts.push(null); gap = true; } else { gap = false; h.push(s[k]); if (w > 1) h.push(s[k + 1] ?? 0); } } if (h.length) (run ||= []).push(hexed(h)); }
      if (run) parts.push(run); if (parts.includes(null)) st.holes = true; return parts.map((p) => (p ? `[${p.join(" ")}]TJ` : `/RH ${put(size)} Tf ${hole} Tj ${f.id} ${put(size)} Tf`)).join("\n");
    };
    // A mark inside a noted text would not be seen.
    const shut = () => { const s = "EMC ".repeat(open); open = 0; return s; };
    walk(a, i, z, (op, v, at, taint) => {
      if (!op || at >= stopAt) return true; if (!started && op !== "BT" && /^(T|'|"|ET)/.test(op)) { o.push(`BT 1 0 0 1 ${st.top || "72 700"} Tm`); inBT = true; } started = true;
      if (taint && !/^(Tj|TJ|'|")$/.test(op)) { if (/^T[dDm]$/.test(op)) o.push("T*"); st.holes = true; return false; }
      switch (op) {
        case "BT": if (inBT) o.push("ET"); inBT = true; o.push("BT"); break; case "ET": if (inBT) o.push("ET"); inBT = false; break;
        case "Tf": cur = pick(v[0]); size = v[1] || 1; o.push(`${cur.id} ${put(size)} Tf`); break; case "Tj": o.push(show(v)); break; case "TJ": o.push(show(v[0])); break; case "'": o.push("T*", show(v)); break; case '"': o.push(`${put(v[0])} Tw ${put(v[1])} Tc T*`, show([v[2]])); break;
        case "EMC": noted = null; if (open) { open--; o.push(op); } break; case "q": case "Q": case "T*": o.push(op); break; case "Tm": tm = v.map(put).join(" "); // falls through
        case "Td": case "TD": case "Tc": case "Tw": case "Tz": case "TL": case "Ts": case "Tr": case "cm": o.push(v.map(put).join(" ") + " " + op); break;
        case "BMC": open++; o.push("/Span BMC"); break; case "BDC": open++; if (isMap(v[1]) && G(v[1].get("/ActualText"))?.s) noted = { i: o.length, s: `/Span <</ActualText ${put(v[1].get("/ActualText"))}>> BDC` }; o.push("/Span BMC"); break;
        case "Do": { const x = isMap(xo) && streamOf(xo.get(v[0])); if (!x || x.v.get("/Subtype") !== "/Form" || depth > 5) break; used.add(x); const d = F.data(x); if (!d) break; if (d.state !== "whole") { st.gap = true; if (d.state === "bad") st.doubt = true; } const m = d.state === "bad" ? troubleAt(d.b, 0, d.b.length) : -1, s2 = { doubt: false, dead: 0, said: 0 }, k = clean(d.b, 0, d.b.length, x.v.get("/Resources") || res, s2, depth + 1, m < 0 ? Infinity : m); st.doubt ||= s2.doubt; st.raw ||= s2.raw; st.dead += s2.dead; st.said += s2.said; const id = add(bin(new Map([["/Type", "/XObject"], ["/Subtype", "/Form"], ["/BBox", [-20000, -20000, 20000, 20000]], ["/Matrix", G(x.v.get("/Matrix")) || [1, 0, 0, 1, 0, 0]], ["/Resources", k.res]]), k.b)); forms.set("/X" + forms.size, { r: id }); o.push(`/X${forms.size - 1} Do`); }
      } return false;
    }, (at, end) => { if (st.plain && !end) { st.doubt = st.holes = true; if (inBT) o.push(shut() + `/RH ${put(size)} Tf ${hole} Tj ${cur ? `${cur.id} ${put(size)} Tf` : ""}`); } return false; });
    // The last line of a piece that breaks off may end inside a word.
    if ((st.cut || stopAt < Infinity) && st.said && (cur?.state === "ok" || cur?.state === "doubt")) o.push(`${shut()}${inBT ? "" : `BT ${tm} Tm `}/RH ${put(size)} Tf ${hole} Tj`, ...(inBT ? [] : ["ET"]));
    if (inBT) o.push("ET"); st.cur = cur; st.size = size; return { b: Uint8Array.from(codes(o.join("\n"))), res: new Map([["/Font", new Map([["/RH", { r: helper }], ...[...F1.values()].map((f) => [f.id, f.out])])], ["/XObject", forms]]) };
  }

  /* The pieces, one after the other. */
  const plan = [], kidsOut = [], root = 1, emit = (a, i, z, p, st, stopAt = Infinity) => { const box = G(p.box), ok = Array.isArray(box) && box.length === 4 && box.map(G).every((x) => typeof x === "number") ? box.map(G) : [0, 0, 612, 1008]; st.top = `${put(Math.min(ok[0], ok[2]) + 40)} ${put(Math.max(ok[1], ok[3]) - 20)}`; const k = clean(a, i, z, p.res, st, 0, stopAt); if (!st.said && !st.dead) return false; const c = add(bin(new Map(), k.b)), turn = G(p.x?.v.get("/Rotate")); kidsOut.push(add(put(new Map([["/Type", "/Page"], ["/Parent", { r: 2 }], ["/MediaBox", ok], ["/Rotate", typeof turn === "number" && turn % 90 === 0 ? turn : 0], ["/Resources", k.res], ["/Contents", { r: c }]])))); return true; };
  const piece = (x, p, carry) => {
    let d = F.data(x); if (!d) return { left: false, gap: true }; const st = () => ({ doubt: p.x?.doubt || p.x?.hurt || false, dead: 0, said: 0, plain: !d.packed, cut: d.state === "cut", cur: carry.cur, size: carry.size }), row = (s, o) => { carry.cur = s.cur && null; plan.push({ no: p.no, x: p.id, at: x.at, sheet: kidsOut.length, doubt: s.doubt, raw: !!s.raw, dead: s.dead, all: s.dead + s.said, holes: !!s.holes, gap: !!s.gap, ...o }); };
    if (d.state !== "bad") { const s = st(), ok = emit(d.b, 0, d.b.length, p, s), gap = d.state === "cut"; if (ok) row(s, { gap: gap || !!s.gap }); carry.cur = gap ? null : s.cur; carry.size = s.size; return { left: ok, gap, clean: !gap, len: d.b.length }; }
    d = F.data(x, { keep: true }); const m = mendDrawing(d), s = st(); s.doubt = true; const ok = emit(d.b, 0, d.b.length, p, s, m.stop); if (ok) row(s, { gap: true }); let two = false; if (m.more) { const q = st(); q.doubt = true; q.cur = s.cur; q.size = s.size; two = emit(m.more.a, m.more.from, m.more.a.length, p, q); if (two) row(q, { before: true, gap: false }); } return { left: ok || two, gap: !two };
  };
  let nth = 0; for (const [i, p] of pages.entries()) {
    p.id = i; tell(0.5 + (0.4 * i) / pages.length); if (p.gone) { plan.push({ no: p.no, x: i, none: true }); continue; } const c = p.x.v.get("/Contents"), l = Array.isArray(G(c)) ? G(c) : [c], carry = {}; let left = false, gap = false, fine = true;
    for (const r of l) { const x = streamOf(r); if (!x) { if (r != null) { fine = false; if (plan.at(-1)?.x === i) plan.at(-1).gap = true; else gap = true; } continue; } used.add(x); const q = piece(x, p, carry); if (gap && q.left) { plan.at(-1).before = true; gap = false; } left ||= q.left; if (!q.clean) fine = false; }
    if (!left) plan.push({ no: p.no, x: i, none: !fine, empty: fine });
  }
  /* Pieces no page speaks of. */
  const skip = new Set(); for (const x of objs) if (isMap(x.v)) for (const k of ["/ToUnicode", "/FontFile", "/FontFile2", "/FontFile3", "/SMask", "/Metadata", "/N", "/D", "/R", "/CIDToGIDMap", "/Encoding", "/ICCBased", "/JS", "/EF"]) { const y = x.v.has(k) && streamOf(x.v.get(k)); if (y) skip.add(y); if (x.v.has(k) && isMap(x.v.get(k))) for (const v of x.v.get(k).values()) { const w = streamOf(v); if (w) skip.add(w); } }
  let tried = 0, packed = 0; for (const x of [...objs, ...F.loose].sort((a, b) => a.at - b.at)) {
    if (!x.st || used.has(x) || skip.has(x) || ["/ObjStm", "/XRef", "/Metadata", "/EmbeddedFile"].includes(x.v.get("/Type")) || x.v.get("/Subtype") === "/Image" || x.v.has("/Length1") || x.v.has("/Alternate") || x.v.has("/FunctionType") || x.v.has("/PatternType") || x.v.has("/ShadingType") || /^\/(Type1C|CIDFontType0C|OpenType|XML)$/.test(x.v.get("/Subtype") || "")) continue;
    const t = F.data(x, { max: 3000 }); if (!t || t.b.length < 8) continue; const s = str(t.b, 0, Math.min(4000, t.b.length)); if (!/\bBT\b|\bT[fdDmjJ*]\s|\bDo\b/.test(s) || /begincmap|%!PS|<\?xpacket/.test(s)) continue; let good = 0; walk(t.b, 0, Math.min(4000, t.b.length), (op) => { if (op) good++; return good > 20; }, () => false); if (good < 3) continue;
    piece(x, { res: x.v.get("/Resources"), box: null, id: "p" + nth++ }, {});
  }
  // Locked, but the note about the lock is gone: no packed stream of the file opens at all.
  tried = packed = 0; for (const x of [...objs, ...F.loose]) if (x.st && tried < 60 && x.v.get("/Subtype") !== "/Image") { const t = F.data(x, { max: 200 }); if (t?.packed) { tried++; if (t.b.length < 8) packed++; } }
  facts.shut = tried > 2 && packed > tried * 0.9;
  /* What stands beside the pages. */
  const words = (v) => { v = G(v); if (!v?.s) return ""; const b = Uint8Array.from(v.s); return (b[0] === 254 && b[1] === 255 ? new TextDecoder("utf-16be").decode(b) : b[0] === 239 && b[1] === 187 ? new TextDecoder().decode(b) : new TextDecoder("windows-1252").decode(b)).replace(/[\0-\x1f\ufeff]+/g, " ").trim().slice(0, 2000); };
  for (const x of objs) if (isMap(x.v) && !x.doubt) { const v = x.v; if (v.has("/Title") && (v.has("/Producer") || v.has("/CreationDate") || v.has("/Author"))) facts.title = words(v.get("/Title")); else if (v.has("/Title") && v.has("/Parent") && (v.has("/Dest") || v.has("/A") || v.has("/Next") || v.has("/Prev"))) facts.outline.push(words(v.get("/Title"))); else if (v.has("/Contents") && v.has("/Rect") && /^\/(Text|FreeText|Highlight|Underline|StrikeOut|Squiggly|Square|Circle|Ink|Caret)$/.test(v.get("/Subtype") || "")) facts.notes.push(words(v.get("/Contents"))); }
  facts.outline = facts.outline.filter(Boolean).slice(0, 500); facts.notes = facts.notes.filter(Boolean).slice(0, 500); if (/^(untitled|\(anonymous\)|)$/i.test(facts.title)) facts.title = "";
  for (const x of objs) if (x.st && x.v.get("/Subtype") === "/Image") { const f = G(x.v.get("/Filter")), w = G(x.v.get("/Width")), h = G(x.v.get("/Height")), one = Array.isArray(f) ? f.length === 1 && G(f[0]) : f; if (one === "/DCTDecode" && Math.min(w, h) >= 600 && Math.max(w, h) / Math.min(w, h) < 2 && bytes[x.st[0]] === 255 && bytes[x.st[0] + 1] === 216) facts.pics.push({ a: x.st[0], z: x.st[1], w, h, cut: !!x.open || zeros(bytes.subarray(...x.st)) >= 0 }); }
  if (!kidsOut.length) return { facts, plan };
  out[root] = "<</Type/Catalog/Pages 2 0 R>>"; out[2] = `<</Type/Pages/Count ${kidsOut.length}/Kids[${kidsOut.map((k) => k + " 0 R").join(" ")}]>>`; const L = [], at = []; let n = 0; const w = (s) => { const b = typeof s === "string" ? Uint8Array.from(codes(s)) : s; L.push(b); n += b.length; }; w("%PDF-1.7\n");
  for (let i = 1; i < out.length; i++) { at[i] = n; const o = out[i]; w(`${i} 0 obj\n`); if (o?.b) { w(`${put(new Map([...o.head, ["/Length", o.b.length]]))}\nstream\n`); w(o.b); w("\nendstream"); } else w(o || "null"); w("\nendobj\n"); }
  const x = n; w(`xref\n0 ${out.length}\n0000000000 65535 f \n${at.slice(1).map((k) => String(k).padStart(10, "0") + " 00000 n \n").join("")}trailer\n<</Size ${out.length}/Root 1 0 R>>\nstartxref\n${x}\n%%EOF`); const pdf = new Uint8Array(n); n = 0; for (const b of L) { pdf.set(b, n); n += b.length; } return { facts, plan, pdf };
}

/* ================= On the page ================= */
const core = () => import("./core.js"), GAP = "[Something is missing here]", num = (n) => n.toLocaleString("en-IN"), mark = new RegExp(`\\S*${MARK}\\S*`, "g"), ODD1 = /\S*[\uFFFD\uE000-\uF8FF\u0000-\u0008\u000E-\u001F]\S*/g, tidy = (s) => s.replace(mark, "[...]").replace(ODD1, "[...]").replace(/\[\.\.\.\](?:\s*\[\.\.\.\])+/g, "[...]"), bits = (s) => s.replace(/(?:-?\d[\d.]*\s+)+T[mdfjJ](?=\s|$)(?:\s+\S{1,3}(?=\s|$))*/g, "[...]").replace(/\[\.\.\.\](?:\s*\[\.\.\.\])+/g, "[...]"), said = (s) => /[\p{L}\p{N}]/u.test(s.replaceAll("[...]", "")), RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/, ODD = /[\uFFFD\uE000-\uF8FF\u0000-\u0008\u000E-\u001F]/g;
/** Lines that run from right to left: the blocks know better where a word ends, so their spaces are taken. */
function right(ls, bs) {
  if (!ls.some((l) => RTL.test(l))) return ls; const all = tidy(bs.map((b) => b.text || "").join("\n")), at = []; let flat = ""; for (let i = 0; i < all.length; i++) if (!/\s/.test(all[i])) { flat += all[i]; at.push(i); }
  return ls.map((l) => { if (!RTL.test(l)) return l; const s = l.replace(/\s+/g, ""), i = flat.indexOf(s); return i < 0 ? l : all.slice(at[i], at[i + s.length - 1] + 1).replace(/\s+/g, " "); });
}
/** Looks for words in the bytes of a broken PDF. -> {facts, groups: [{no, name, parts: [{s, doubt} or {gap}]}], lines, first: [..], dead, doubt} */
export async function rescue(bytes, progress = () => {}) {
  const { until } = await import("./stop.js"), w = new Worker(new URL("./words-left.js", import.meta.url), { type: "module" }); let r;
  try { r = await until(new Promise((ok, no) => { w.onmessage = ({ data: d }) => (d.r ? ok(d.r) : d.e ? no(new Error(d.e)) : progress(d.p * 0.6, "Looking for words that are left")); w.onerror = (e) => no(new Error(e.message || "The search stopped")); w.postMessage(bytes); })); } finally { w.terminate(); }
  const { openJs, items, rows, blocks } = await core(), { facts, plan, pdf } = r, groups = [], all = []; let dead = 0, doubt = 0, last = null, d = null;
  const wrong = (s) => (s.match(ODD) || []).length > s.replace(/\s/g, "").length * 0.1, group = (x) => { if (!last || last.x !== x.x) groups.push((last = { x: x.x, no: x.no, parts: [] })); return last; }, gap = (g) => { if (g.parts.length ? !g.parts.at(-1).gap : true) g.parts.push({ gap: true }); };
  if (pdf) d = await openJs(pdf);
  try {
    for (const [i, x] of plan.entries()) {
      const g = group(x); if (x.none) { g.none = true; continue; } if (x.empty) { g.empty = true; continue; } if (x.before) gap(g);
      const pg = await d.getPage(x.sheet), its = (await items(pg, { fontsInfo: true })).items, bs = (await blocks(pg, { its })).blocks; const raw = rows(its, 0.9).map((l) => l.segs.map((s) => s.text.trim()).join("  ")), ls = right(raw.map((l) => (wrong(l) ? "[...]" : tidy(l))), bs), text = ls.join(" "); let no = x.dead > 0 && !said(text);
      if (x.raw && !no) { const { like } = await import("./copyable.js"); if (text.length < 30 || like(text) < 0.32 || (text.replaceAll("[...]", "").match(/[^\sA-Za-z0-9.,;:'"()\-\/]/g) || []).length > text.length * 0.06) no = true; }
      if (x.dead > x.all * 0.3) x.doubt = true; if (no) { dead += ls.filter((l) => l.trim()).length || x.all; gap(g); pg.cleanup(); continue; }
      if (x.dead) dead += ls.filter((l) => l.includes("[...]")).length; const good = ls.filter(said); dead += raw.filter((l) => said(l) && wrong(l)).length; for (const s of good) { const q = x.doubt || s.includes("[...]"); all.push({ s: q ? bits(s) : s, doubt: q, x: x.x }); if (q) doubt++; }
      for (const b of bs) { const t = b.type === "table" ? b.rows.map((c) => c.join("\t")).join("\n") : b.text || "", s = tidy(t).trim(); if (!s) continue; if (wrong(t)) { gap(g); continue; } if (/^(\[\.\.\.\]\s*)+$/.test(s)) gap(g); else g.parts.push({ s: x.doubt || s.includes("[...]") ? bits(s) : s, doubt: x.doubt || s.includes("[...]"), head: b.head, size: b.size, rtl: b.rtl, bold: b.runs?.length > 0 && b.runs.every((q) => q.bold || !q.s.trim()) }); }
      g.lines = (g.lines || []).concat(good); if (x.gap) gap(g); pg.cleanup(); progress(0.6 + (0.38 * i) / plan.length, "Reading the words");
    }
  } finally { await d?.loadingTask.destroy(); }
  let n = 0; for (const g of groups) g.name = g.no ? `Page ${num(g.no)}` : `Piece ${num(++n)}`; return { facts, groups, lines: all.length, first: all.slice(0, 10), all, dead, doubt };
}

/* ---------- Writing them down ---------- */
const NONE = "[Nothing is left of this page]", EMPTY = "[No words on this page. It may be a picture]", FROM = "[Check every word from here: it comes from a damaged place]", TO = "[The damaged place ends here]";
/** The words as a list of rows: {t: head, gap or p, s, doubt}. Pages with nothing left are named together. */
function rowsOf(groups) {
  const o = []; let run = [], bad = false; const end = () => { if (bad) o.push({ t: "gap", s: TO }); bad = false; }, flush = () => { if (!run.length) return; end(); o.push({ t: "head", s: run.length > 1 ? `Pages ${run[0]} to ${run.at(-1)}` : `Page ${run[0]}` }, { t: "gap", s: run.length > 1 ? "[Nothing is left of these pages]" : NONE }); run = []; };
  for (const g of groups) {
    if (g.none && !g.parts.some((p) => p.s) && g.no) { if (run.length && g.no !== run.at(-1) + 1) flush(); run.push(g.no); continue; } flush(); end(); o.push({ t: "head", s: g.name }); if (g.empty && !g.parts.length) o.push({ t: "gap", s: EMPTY });
    for (const p of g.parts) { if (p.gap) { o.push({ t: "gap", s: GAP }); continue; } if (p.doubt && !bad) { o.push({ t: "gap", s: FROM }); bad = true; } else if (!p.doubt) end(); o.push({ t: "p", ...p }); }
  } flush(); end(); return o;
}
const NOTE = "Words were saved, not the layout. Pictures and formulas are missing, and tables may have fallen apart. Read all of it before you use it.";
const asText = (rs) => "\ufeff" + rs.map((r) => (r.t === "head" ? `\n==== ${r.s} ====\n` : r.s)).join("\n\n").trim() + "\n\n" + NOTE + "\n";
async function asWord(rs, title) {
  const { docxOf } = await import("./office-out.js"); let y = 0; const w = 595, h = 842;
  const blocks = [...rs, { t: "gap", s: NOTE }].map((r) => { const size = r.t === "head" ? 14 : 11, rtl = r.t === "p" && !!r.rtl; y += size * 2; return { type: "p", text: r.s, runs: [{ s: r.s, size, fam: "sans", bold: r.t === "head" || r.bold, italic: r.t === "gap", color: r.t === "gap" ? "#555555" : r.doubt ? "#8A3B00" : "#000000", x: 56, w: 400 }], x: 56, x2: w - 56, y, y2: y + 4, size, n: 1, first: 0, align: rtl ? "right" : "left", rtl, head: r.t === "head" ? 2 : 0 }; });
  return docxOf([{ w, h, blocks }], { breaks: false, title });
}
/** A file that ends in the middle can often be had again, and that is better than any repair. */
export const cutOff = (b) => { let z = b.length; while (z && b[z - 1] <= 32) z--; return find(b, "%%EOF", Math.max(0, z - 1200), z) < 0; };
export async function shortNote(facts) { const { el, size } = await core(); return el("p.rsw-short", {}, "This file ends in the middle. If it came by mail or from a stick, copy it again first.", facts?.should > 0 && ` It should have ${size(facts.should)}, there are ${size(facts.size)}.`); }
const linesOf = (el, l, cls = "") => el("ul.rsw-l" + cls, {}, l.map((x) => el("li" + (x.doubt ? ".rsw-q" : ""), {}, x.page && el("b", {}, x.page + " "), el("bdi", {}, x.s))));
async function pictures(file, pics) {
  const { L, savePdf, out, stem } = await core(), P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }); for (const x of pics) try { const im = await d.embedJpg(file.bytes.slice(x.a, x.z)), k = Math.min(1, 842 / Math.max(im.width, im.height)), w = im.width * k, h = im.height * k; d.addPage([w, h]).drawImage(im, { x: 0, y: 0, width: w, height: h }); } catch (e) { console.warn(e); }
  return d.getPageCount() ? out(`${stem(file.name)}-pictures.pdf`, await savePdf(d)) : null;
}
/** What was found, for the result. -> {outs, head, note, html, foot} or null when nothing is left. */
export async function found(file, progress, { all = false } = {}) {
  const { el, out, stem, plural, download, UserError } = await core(), r = await rescue(file.bytes, progress), { facts, lines, dead } = r, base = stem(file.name);
  if (facts.lock || (facts.shut && !lines && !facts.pics.length)) throw Object.assign(new UserError(facts.lock ? `“${file.name}” is locked and its lock is damaged. Nothing can be read.` : `“${file.name}” has parts left, but none of them opens. It may be locked, and its lock is damaged. Nothing can be read.`), { lock: true });
  const far = dead > 0 ? `${lines ? "A further " : ""}${plural(dead, "line")} ${dead === 1 ? "is" : "are"} there, but the letters cannot be told apart.` : "", pics = facts.pics.length, whole = !lines || (!all && lines < pics * 3); if (!lines && !pics) return { none: true, far, short: facts.short ? await shortNote(facts) : null };
  const picB = pics > 0 && !whole && el("button.btn.ghost.small", { type: "button", onclick: async () => { picB.disabled = true; try { const x = await pictures(file, facts.pics); if (x) download(x.blob, x.name); } finally { picB.disabled = false; } } }, `Save ${plural(pics, "picture")} from the file as a PDF`);
  const rs = rowsOf(r.groups), txt = () => download(out(`${base}-words.txt`, asText(rs)).blob, `${base}-words.txt`), side = [["Title", facts.title && [facts.title]], ["Outline", facts.outline], ["Comments", facts.notes]].filter(([, l]) => l?.length), MOST = 400;
  const html = el("div.rsw", {}, facts.short && (await shortNote(facts)), lines > 0 && [el("h3", {}, r.first.length < lines ? "The first lines" : "The words"), linesOf(el, r.first, ".rsw-f")], r.first.some((x) => x.doubt) && el("p.small", {}, "A line with dots under it comes from a damaged place or has letters that were worked out. Check every word."), picB && el("p", {}, picB));
  const foot = el("div.rsw", {}, lines > 0 && el("details.plus", {}, el("summary", {}, "See all the words"), el("div.rsw-all", { tabindex: "0", role: "region", "aria-label": "All the words" }, rs.slice(0, MOST).map((x) => el(x.t === "head" ? "h4" : x.t === "gap" ? "p.rsw-gap" : "p" + (x.doubt ? ".rsw-q" : ""), { dir: "auto" }, x.s)), rs.length > MOST && el("p.rsw-gap", {}, "The rest is in the saved file."))), side.length > 0 && el("details.plus", {}, el("summary", {}, side.map((x) => x[0]).join(", ").replace(/, ([^,]*)$/, " and $1").replace(/ (Outline|Comments)/g, (m) => m.toLowerCase())), side.flatMap(([n, l]) => [el("h4", {}, n), el("ul", {}, l.slice(0, 200).map((s) => el("li", { dir: "auto" }, s)))])));
  progress(0.99, "Writing the file"); const outs = [whole ? await pictures(file, facts.pics) : out(`${base}-words.docx`, await asWord(rs, base))].filter(Boolean); if (!outs.length) return { none: true, far };
  const say = whole ? `${plural(pics, "picture")} of ${pics === 1 ? "a page" : "pages"} ${pics === 1 ? "is" : "are"} still in the file.` : `${plural(lines, "line")} of text ${lines === 1 ? "is" : "are"} still in the file.`;
  // "as text" stands beside the first button.
  const beside = (n = 0) => { const b = html.isConnected && html.parentNode.querySelector(":scope>.acts .btn"); if (!b) return void (n < 200 && setTimeout(beside, 25, n + 1)); if (!all) b.classList.replace("ghost", "main"); if (!whole) b.after(el("button.btn.ghost", { type: "button", onclick: txt }, "Save as text")); }; setTimeout(beside);
  return { outs, say, save: whole ? "Save them as a PDF" : "Save the words as a Word file", note: whole ? "Read text in it with OCR afterwards." : [far, r.doubt ? `${plural(r.doubt, "line")} ${r.doubt === 1 ? "needs" : "need"} a check, and ${r.doubt === 1 ? "is" : "are"} marked.` : "", NOTE].filter(Boolean).join(" "), html, foot, lines };
}
/** After a repair with damaged pages: a question, and then the words that the saved pages do not show. fixed: the saved PDF, bad: numbers of its damaged pages, n: how many it has. */
export async function askMore({ file, fixed, bad, n, loose }) {
  const { el, plural, out, stem, download, openJs, content } = await core(), { meter } = await import("./ui.js"), { job } = await import("./kit.js"), m = meter({ stop: true }), told = el("div", { role: "status" });
  const b = el("button.btn.ghost", { type: "button", onclick: () => job(m, b, async (progress) => {
    told.replaceChildren(); const r = await rescue(file.bytes, (p, t) => progress(p * 0.7, t)), d = await openJs(fixed), flat = (s) => s.normalize("NFKC").replace(/\s+|\[\.\.\.\]/g, ""), pages = []; let same = r.groups.filter((g) => g.no).length === n;
    try { for (let i = 1; i <= d.numPages; i++) { try { const p = await d.getPage(i); pages.push(flat((await p.getTextContent()).items.map((x) => x.str || "").join(" "))); p.cleanup(); } catch (e) { if (e.name === "Stopped") throw e; pages.push(""); } progress(0.7 + (0.28 * i) / d.numPages, "Comparing with the saved pages"); } } finally { await d.loadingTask.destroy(); }
    const every = same ? "" : pages.join("\n"), groups = []; let count = 0; for (const g of r.groups) { const has = same && g.no ? pages[g.no - 1] : every || pages.join("\n"), l = r.all.filter((x) => x.x === g.x && !has.includes(flat(x.s))); if (!l.length) continue; count += l.length; groups.push({ name: g.name, no: g.no, parts: l.map((x) => ({ s: x.s, doubt: x.doubt })) }); }
    if (!count) return void told.replaceChildren(el("p", {}, r.dead ? `No more words were found that can be read. ${plural(r.dead, "line")} ${r.dead === 1 ? "is" : "are"} there, but the letters cannot be told apart.` : "No more words were found. What is missing is not in the file any more.")); const rs = rowsOf(groups), base = `${stem(file.name)}-more-words`, on = groups.every((g) => g.no) ? groups.map((g) => g.no) : [], none = on.length ? bad.filter((x) => !on.includes(x)) : [], pg = (l) => `${l.length === 1 ? "page" : "pages"} ${l.join(", ").replace(/, (\d+)$/, " and $1")}`, where = on.length && on.length < 9 ? `, on ${pg(on)}` : "";
    told.replaceChildren(...[el("h3", {}, `${plural(count, "more line")} found${where}`), linesOf(el, groups.flatMap((g) => g.parts.map((p, i) => ({ ...p, page: i ? "" : g.name + ":" }))).slice(0, 40)), count > 40 && el("p.small", {}, "The rest is in the saved file."), none.length > 0 && none.length < 21 && el("p.small", {}, `Nothing more on ${pg(none)}.`), el("p.small", {}, "The saved PDF does not show these lines. A line with dots under it comes from a damaged place, so check every word."), el("p.acts", {}, el("button.btn", { type: "button", onclick: async () => { const x = out(base + ".docx", await asWord(rs, base)); download(x.blob, x.name); } }, "Save them as a Word file"), el("button.btn.ghost", { type: "button", onclick: () => download(out(base + ".txt", asText(rs)).blob, base + ".txt") }, "Save as text"))].filter(Boolean)); b.hidden = true;
  }) }, "Look for more words");
  return el("div.rsw", {}, cutOff(file.bytes) && (await shortNote()), el("div.rsw-ask", {}, el("p", {}, bad.length ? `Words may be missing on ${plural(bad.length, "page")}. Some may still be in the file.` : loose ? "The list of pages was lost. There may be words in the file that no page shows." : "There may be more words in the file."), b, m.box), told);
}
export { dig, inflate, MARK };
/* ================= In the worker ================= */
if (typeof WorkerGlobalScope !== "undefined" && self instanceof WorkerGlobalScope) self.onmessage = ({ data }) => { try { const r = dig(data, (p) => self.postMessage({ p })); self.postMessage({ r }, r.pdf ? [r.pdf.buffer] : []); } catch (e) { self.postMessage({ e: String(e?.stack || e) }); } };
