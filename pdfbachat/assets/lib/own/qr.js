// QR code maker (ISO/IEC 18004), byte mode, all 40 sizes and 4 error levels.
const EC = { // error bytes in each block, then number of blocks, for sizes 1 to 40
  L: [[7,10,15,20,26,18,20,24,30,18,20,24,26,30,22,24,28,30,28,28,28,28,30,30,26,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,1,1,1,2,2,2,2,4,4,4,4,4,6,6,6,6,7,8,8,9,9,10,12,12,12,13,14,15,16,17,18,19,19,20,21,22,24,25]],
  M: [[10,16,26,18,24,16,18,22,22,26,30,22,22,24,24,28,28,26,26,26,26,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28], [1,1,1,2,2,4,4,4,5,5,5,8,9,9,10,10,11,13,14,16,17,17,18,20,21,23,25,26,28,29,31,33,35,37,38,40,43,45,47,49]],
  Q: [[13,22,18,26,18,24,18,22,20,24,28,26,24,20,30,24,28,28,26,30,28,30,30,30,30,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,2,2,4,4,6,6,8,8,8,10,12,16,12,17,16,18,21,20,23,23,25,27,29,34,34,35,38,40,43,45,48,51,53,56,59,62,65,68]],
  H: [[17,28,22,16,22,28,26,26,24,28,24,28,22,24,24,30,28,28,26,28,30,24,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,2,4,4,4,5,6,8,8,11,11,16,16,18,16,19,21,25,25,25,34,30,32,35,37,40,42,45,48,51,54,57,60,63,66,70,74,77,81]],
};
const LV = { L: 1, M: 0, Q: 3, H: 2 }, X = new Uint8Array(512), G = new Uint8Array(256);
for (let i = 0, x = 1; i < 255; i++) { X[i] = X[i + 255] = x; G[x] = i; x <<= 1; if (x & 256) x ^= 0x11d; }
const mul = (a, b) => (a && b ? X[G[a] + G[b]] : 0);
const room = (v) => { let n = (16 * v + 128) * v + 64; if (v > 1) { const a = Math.floor(v / 7) + 2; n -= (25 * a - 10) * a - 55; if (v > 6) n -= 36; } return n >> 3; };
const fix = (data, n) => { let g = [1]; for (let i = 0; i < n; i++) { const h = new Array(g.length + 1).fill(0); g.forEach((c, k) => { h[k] ^= c; h[k + 1] ^= mul(c, X[i]); }); g = h; } const r = new Array(n).fill(0); for (const d of data) { const f = d ^ r.shift(); r.push(0); for (let k = 0; k < n; k++) r[k] ^= mul(g[k + 1], f); } return r; };
const MASK = [(y, x) => (x + y) % 2, (y) => y % 2, (y, x) => x % 3, (y, x) => (x + y) % 3, (y, x) => ((y >> 1) + Math.floor(x / 3)) % 2, (y, x) => ((x * y) % 2) + ((x * y) % 3), (y, x) => (((x * y) % 2) + ((x * y) % 3)) % 2, (y, x) => (((x + y) % 2) + ((x * y) % 3)) % 2];
const spots = (v) => { if (v === 1) return []; const n = Math.floor(v / 7) + 2, step = v === 32 ? 26 : Math.ceil((v * 4 + 4) / (n * 2 - 2)) * 2, r = [6]; for (let i = 0, p = v * 4 + 10; i < n - 1; i++, p -= step) r.splice(1, 0, p); return r; };
const code = (v, poly, n) => { let r = v; for (let i = 0; i < n; i++) r = (r << 1) ^ ((r >> (n - 1)) * poly); return (v << n) | r; };
function words(b, v, lv) {
  const [e, k] = [EC[lv][0][v - 1], EC[lv][1][v - 1]], all = room(v), cap = all - e * k, bits = [], put = (x, n) => { for (let i = n - 1; i >= 0; i--) bits.push((x >> i) & 1); };
  put(4, 4); put(b.length, v < 10 ? 8 : 16); for (const x of b) put(x, 8); put(0, Math.min(4, cap * 8 - bits.length)); while (bits.length % 8) bits.push(0);
  const d = []; for (let i = 0; i < bits.length; i += 8) d.push(parseInt(bits.slice(i, i + 8).join(""), 2)); for (let p = 0xec; d.length < cap; p ^= 0xec ^ 0x11) d.push(p);
  const long = all % k, short = Math.floor(all / k) - e, B = [], out = []; let at = 0; for (let i = 0; i < k; i++) { const n = short + (i >= k - long ? 1 : 0), x = d.slice(at, at + n); at += n; B.push([x, fix(x, e)]); }
  for (let i = 0; i <= short; i++) for (const [x] of B) if (i < x.length) out.push(x[i]);
  for (let i = 0; i < e; i++) for (const [, x] of B) out.push(x[i]);
  return out;
}
function draw(w, v, lv) {
  const n = v * 4 + 17, m = Array.from({ length: n }, () => new Uint8Array(n)), lock = Array.from({ length: n }, () => new Uint8Array(n)), set = (y, x, d) => { if (y >= 0 && x >= 0 && y < n && x < n) { m[y][x] = d ? 1 : 0; lock[y][x] = 1; } };
  for (let i = 0; i < n; i++) { set(6, i, i % 2 === 0); set(i, 6, i % 2 === 0); }
  for (const [y, x] of [[3, 3], [3, n - 4], [n - 4, 3]]) for (let dy = -4; dy <= 4; dy++) for (let dx = -4; dx <= 4; dx++) { const r = Math.max(Math.abs(dx), Math.abs(dy)); set(y + dy, x + dx, r !== 2 && r !== 4); }
  const S = spots(v), z = S.length - 1; S.forEach((y, i) => S.forEach((x, j) => { if ((i === 0 && j === 0) || (i === 0 && j === z) || (i === z && j === 0)) return; for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) set(y + dy, x + dx, Math.max(Math.abs(dx), Math.abs(dy)) !== 1); }));
  const form = (k) => { const f = code((LV[lv] << 3) | k, 0x537, 10) ^ 0x5412, b = (i) => (f >> i) & 1; for (let i = 0; i < 6; i++) set(i, 8, b(i)); set(7, 8, b(6)); set(8, 8, b(7)); set(8, 7, b(8)); for (let i = 9; i < 15; i++) set(8, 14 - i, b(i)); for (let i = 0; i < 8; i++) set(8, n - 1 - i, b(i)); for (let i = 8; i < 15; i++) set(n - 15 + i, 8, b(i)); set(n - 8, 8, 1); };
  form(0); if (v > 6) { const f = code(v, 0x1f25, 12); for (let i = 0; i < 18; i++) { const a = n - 11 + (i % 3), b = Math.floor(i / 3); set(b, a, (f >> i) & 1); set(a, b, (f >> i) & 1); } }
  let i = 0; for (let r = n - 1; r > 0; r -= 2) { if (r === 6) r = 5; for (let q = 0; q < n; q++) for (let j = 0; j < 2; j++) { const x = r - j, y = ((r + 1) & 2) === 0 ? n - 1 - q : q; if (!lock[y][x]) { m[y][x] = i < w.length * 8 ? (w[i >> 3] >> (7 - (i & 7))) & 1 : 0; i++; } } }
  const flip = (k) => { for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (!lock[y][x] && MASK[k](y, x) === 0) m[y][x] ^= 1; };
  let best = 0, low = Infinity; for (let k = 0; k < 8; k++) { flip(k); form(k); const s = score(m, n); if (s < low) { low = s; best = k; } flip(k); } flip(best); form(best); return m;
}
function score(m, n) {
  let s = 0, dark = 0;
  for (const get of [(a, b) => m[a][b], (a, b) => m[b][a]]) for (let a = 0; a < n; a++) {
    let run = 0, was = -1, line = "";
    for (let b = 0; b < n; b++) { const d = get(a, b); line += d; if (d === was) { run++; if (run === 5) s += 3; else if (run > 5) s++; } else { run = 1; was = d; } }
    line = "0000" + line + "0000"; for (const p of ["00001011101", "10111010000"]) for (let i = line.indexOf(p); i >= 0; i = line.indexOf(p, i + 1)) s += 40;
  }
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { dark += m[y][x]; if (y && x) { const d = m[y][x]; if (d === m[y - 1][x] && d === m[y][x - 1] && d === m[y - 1][x - 1]) s += 3; } }
  return s + Math.floor(Math.abs(dark * 20 - n * n * 10) / (n * n)) * 10;
}
/** QR(0, "M") picks the smallest size that fits. addData(text), make(), then isDark(row, column). */
export default function QR(size, level) {
  const b = []; let m, n;
  return {
    addData(t) { for (const x of QR.stringToBytes(t)) b.push(x); },
    make() { let v = size || 1; const fits = (v) => 4 + (v < 10 ? 8 : 16) + b.length * 8 <= (room(v) - EC[level][0][v - 1] * EC[level][1][v - 1]) * 8; if (size ? !fits(v) : false) throw new Error("Too much text for this QR code"); while (!fits(v)) if (++v > 40) throw new Error("Too much text for one QR code"); m = draw(words(b, v, level), v, level); n = m.length; },
    getModuleCount: () => n, isDark: (y, x) => m[y][x] === 1,
    createDataURL(cell = 2, edge = cell * 4) { const c = document.createElement("canvas"), g = (c.width = c.height = n * cell + edge * 2, c.getContext("2d")); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.width); g.fillStyle = "#000"; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (m[y][x]) g.fillRect(edge + x * cell, edge + y * cell, cell, cell); return c.toDataURL("image/png"); },
  };
}
QR.stringToBytes = (t) => new TextEncoder().encode(t);
