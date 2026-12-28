// QR codes, written from the tables and steps in ISO/IEC 18004. Text is stored as UTF-8 bytes.
const EC = { // error bytes in each block, then number of blocks, for sizes 1 to 40
  L: [[7,10,15,20,26,18,20,24,30,18,20,24,26,30,22,24,28,30,28,28,28,28,30,30,26,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,1,1,1,2,2,2,2,4,4,4,4,4,6,6,6,6,7,8,8,9,9,10,12,12,12,13,14,15,16,17,18,19,19,20,21,22,24,25]],
  M: [[10,16,26,18,24,16,18,22,22,26,30,22,22,24,24,28,28,26,26,26,26,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28,28], [1,1,1,2,2,4,4,4,5,5,5,8,9,9,10,10,11,13,14,16,17,17,18,20,21,23,25,26,28,29,31,33,35,37,38,40,43,45,47,49]],
  Q: [[13,22,18,26,18,24,18,22,20,24,28,26,24,20,30,24,28,28,26,30,28,30,30,30,30,28,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,2,2,4,4,6,6,8,8,8,10,12,16,12,17,16,18,21,20,23,23,25,27,29,34,34,35,38,40,43,45,48,51,53,56,59,62,65,68]],
  H: [[17,28,22,16,22,28,26,26,24,28,24,28,22,24,24,30,28,28,26,28,30,24,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30,30], [1,1,2,4,4,4,5,6,8,8,11,11,16,16,18,16,19,21,25,25,25,34,30,32,35,37,40,42,45,48,51,54,57,60,63,66,70,74,77,81]],
};
// Annex E: distance between the small alignment squares, for sizes 1 to 40, counted back from the far edge.
const GAP = [0,12,16,20,24,28,16,18,20,22,24,26,28,20,22,24,24,26,28,28,22,24,24,26,26,28,28,24,24,26,26,26,28,28,24,26,26,26,28,28];
const LEVEL = { M: "00", L: "01", H: "10", Q: "11" }, bin = (x, n) => x.toString(2).padStart(n, "0"), big = () => new Error("Too much text for one QR code");
/** Remainder of a binary number, as text, after division by a generator: the check bits of the format and size marks. */
function check(bits, gen) { const a = [...bits, ..."0".repeat(gen.length - 1)].map(Number); for (let i = 0; i < bits.length; i++) if (a[i]) for (let k = 0; k < gen.length; k++) a[i + k] ^= +gen[k]; return a.slice(bits.length).join(""); }

/* Reed-Solomon over the 256-value field where 2 is the root and 285 folds overflow back. */
const pow = [1]; while (pow.length < 255) { const d = pow[pow.length - 1] * 2; pow.push(d > 255 ? d ^ 285 : d); }
const log = []; pow.forEach((x, i) => (log[x] = i)); const times = (a, b) => (a && b ? pow[(log[a] + log[b]) % 255] : 0), makers = {};
/** The polynomial (x - 1)(x - 2)(x - 4)... with n factors, highest power first and without its leading 1. */
const maker = (n) => (makers[n] ||= Array.from({ length: n }, (_, i) => pow[i]).reduce((g, root) => [...g, 0].map((c, i) => c ^ times(i ? g[i - 1] : 0, root)), [1]).slice(1));
function spare(block, n) { const g = maker(n), work = new Uint8Array(block.length + n); work.set(block); block.forEach((_, i) => { const lead = work[i]; if (lead) g.forEach((c, k) => (work[i + 1 + k] ^= times(c, lead))); }); return work.slice(block.length); }

/** Everything about a size that does not depend on the text: fixed squares, and the order in which free squares are filled. */
const sheets = {};
function sheet(v) {
  if (sheets[v]) return sheets[v];
  const n = 17 + 4 * v, g = Array.from({ length: n }, () => Array(n).fill(null)), ring = (cy, cx, r, dark) => { for (let y = Math.max(0, cy - r); y <= Math.min(n - 1, cy + r); y++) for (let x = Math.max(0, cx - r); x <= Math.min(n - 1, cx + r); x++) g[y][x] = dark(Math.max(Math.abs(y - cy), Math.abs(x - cx))) ? 1 : 0; };
  const at = [6]; if (GAP[v - 1]) { const back = []; for (let p = n - 7; p > 16; p -= GAP[v - 1]) back.push(p); at.push(...back.reverse()); }
  for (const y of at) for (const x of at) if (!(y < 9 && x < 9) && !(y < 9 && x > n - 10) && !(y > n - 10 && x < 9)) ring(y, x, 2, (d) => d !== 1);
  for (const [y, x] of [[3, 3], [3, n - 4], [n - 4, 3]]) ring(y, x, 4, (d) => d < 2 || d === 3);
  for (let i = 8; i < n - 8; i++) g[6][i] = g[i][6] = 1 - (i % 2);
  // The format mark is written twice; most important bit first.
  const one = [], two = []; for (let i = 0; i < 15; i++) { one.push(i < 6 ? [8, i] : i < 8 ? [8, i + 1] : i < 9 ? [7, 8] : [14 - i, 8]); two.push(i < 7 ? [n - 1 - i, 8] : [8, n - 15 + i]); }
  for (const [y, x] of [...one, ...two]) g[y][x] = 0; g[n - 8][8] = 1;
  if (v > 6) { const s = bin(v, 6), all = s + check(s, "1111100100101"); [...all].forEach((b, i) => { const k = 17 - i, a = Math.floor(k / 3), c = n - 11 + (k % 3); g[a][c] = g[c][a] = +b; }); }
  const free = []; let up = true; for (let right = n - 1; right > 0; right -= right === 8 ? 3 : 2) { for (let i = 0; i < n; i++) { const y = up ? n - 1 - i : i; for (const x of [right, right - 1]) if (g[y][x] === null) free.push([y, x]); } up = !up; }
  return (sheets[v] = { n, g, free, one, two, bytes: free.length >> 3 });
}
const sizes = (v, lv) => { const s = sheet(v), each = EC[lv][0][v - 1], blocks = EC[lv][1][v - 1]; return { ...s, each, blocks, data: s.bytes - each * blocks }; }, lead = (v) => (v < 10 ? 12 : 20);
function stream(text, v, lv) {
  const { bytes, each, blocks, data } = sizes(v, lv); let s = "0100" + bin(text.length, lead(v) - 4) + Array.from(text, (x) => bin(x, 8)).join(""); s += "0".repeat(Math.min(4, data * 8 - s.length)); s += "0".repeat((8 - (s.length % 8)) % 8);
  const all = Uint8Array.from({ length: data }, (_, i) => (i * 8 < s.length ? parseInt(s.substr(i * 8, 8), 2) : (i - s.length / 8) % 2 ? 17 : 236)), less = Math.floor(data / blocks), extra = data % blocks, parts = []; let from = 0;
  for (let i = 0; i < blocks; i++) { const to = from + less + (i >= blocks - extra ? 1 : 0); parts.push(all.subarray(from, to)); from = to; }
  const deal = (rows) => { const out = []; for (let i = 0; i < Math.max(...rows.map((r) => r.length)); i++) for (const r of rows) if (i < r.length) out.push(r[i]); return out; }, out = [...deal(parts), ...deal(parts.map((p) => spare(p, each)))];
  if (out.length !== bytes) throw new Error("QR size mismatch"); return out.map((x) => bin(x, 8)).join("");
}
// Table 10: a square is inverted where the answer is true.
const MASKS = [(i, j) => !((i + j) % 2), (i) => !(i % 2), (i, j) => !(j % 3), (i, j) => !((i + j) % 3), (i, j) => !((Math.floor(i / 2) + Math.floor(j / 3)) % 2), (i, j) => !((i * j) % 6), (i, j) => ((i * j) % 6) < 3, (i, j) => !((((i + j) % 2) + ((i * j) % 3)) % 2)];
/** Table 11: how hard a pattern is to scan. Lower is better. */
function trouble(g) {
  const n = g.length, rows = g.map((r) => r.join("")), cols = rows.map((_, x) => rows.map((r) => r[x]).join("")); let bad = 0, dark = 0;
  for (const line of [...rows, ...cols]) { for (const run of line.match(/0{5,}|1{5,}/g) || []) bad += run.length - 2; const wide = `0000${line}0000`; bad += 40 * ((wide.match(/(?=00001011101)/g) || []).length + (wide.match(/(?=10111010000)/g) || []).length); }
  for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { dark += g[y][x]; if (y < n - 1 && x < n - 1 && g[y][x] + g[y][x + 1] + g[y + 1][x] + g[y + 1][x + 1] in { 0: 1, 4: 1 }) bad += 3; }
  return bad + 10 * Math.floor(Math.abs((100 * dark) / (n * n) - 50) / 5);
}
function paint(text, v, lv) {
  const { g, free, one, two } = sheet(v), s = stream(text, v, lv); let best, low = Infinity;
  MASKS.forEach((mask, k) => { const t = g.map((r) => r.slice()); free.forEach(([y, x], i) => (t[y][x] = +(s[i] || 0) ^ (mask(y, x) ? 1 : 0))); const f = LEVEL[lv] + bin(k, 3), mark = [...(f + check(f, "10100110111"))].map((b, i) => b ^ "101010000010010"[i]); mark.forEach((b, i) => { for (const [y, x] of [one[i], two[i]]) t[y][x] = b; }); const w = trouble(t); if (w < low) { low = w; best = t; } });
  return best;
}
/** QR(0, "M") picks the smallest size that fits. addData(text), make(), then isDark(row, column). */
export default function QR(size, level) {
  const text = []; let g;
  return {
    addData(t) { for (const x of QR.stringToBytes(t)) text.push(x); },
    make() { const fits = (v) => lead(v) + text.length * 8 <= sizes(v, level).data * 8; let v = size || 1; while (!fits(v)) if (size || ++v > 40) throw big(); g = paint(text, v, level); },
    getModuleCount: () => g.length, isDark: (y, x) => g[y][x] === 1,
    createDataURL(cell = 2, edge = cell * 4) { const c = document.createElement("canvas"), side = g.length * cell + edge * 2; c.width = c.height = side; const k = c.getContext("2d"); k.fillStyle = "#fff"; k.fillRect(0, 0, side, side); k.fillStyle = "#000"; g.forEach((r, y) => r.forEach((d, x) => d && k.fillRect(edge + x * cell, edge + y * cell, cell, cell))); return c.toDataURL("image/png"); },
  };
}
QR.stringToBytes = (t) => new TextEncoder().encode(t);
