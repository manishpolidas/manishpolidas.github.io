// How far does a picture of writing lean? One function: a picture in, the angle and how sure it is out. It draws and changes nothing.
// The lines of letters tell it, in any script, across or from top to bottom. First every angle is tried: seen along its lines, a page of writing is dark, light, dark, light. Then single lines are followed, letter by letter, to see if they agree.
const { min, max, abs, round, floor, ceil, sqrt, cos, sin, atan, PI } = Math, RAD = PI / 180, SIZE = 1400, clamp = (v) => min(1, max(0, v));

/** The picture in grey, with SIZE dots at its longer side at most. */
function grey(pic) {
  let W = pic.width, H = pic.height, k = min(1, SIZE / max(W, H)), d = pic.data;
  if (!d) { const w = max(1, round(W * k)), h = max(1, round(H * k)); let c = pic, g; if (k < 1) { c = typeof OffscreenCanvas === "function" ? new OffscreenCanvas(w, h) : Object.assign(document.createElement("canvas"), { width: w, height: h }); g = c.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); g.imageSmoothingQuality = "high"; g.drawImage(pic, 0, 0, w, h); } else g = c.getContext("2d"); d = g.getImageData(0, 0, w, h).data; if (c !== pic) c.width = c.height = 0; W = w; H = h; k = 1; }
  const w = max(1, round(W * k)), h = max(1, round(H * k)), out = new Uint8Array(w * h);
  for (let y = 0, i = 0; y < h; y++) { const a = floor((y * H) / h), b = max(a + 1, floor(((y + 1) * H) / h)); for (let x = 0; x < w; x++, i++) { const l = floor((x * W) / w), r = max(l + 1, floor(((x + 1) * W) / w)); let s = 0; for (let v = a; v < b; v++) for (let u = l, j = (v * W + l) * 4; u < r; u++, j += 4) s += d[j] * 77 + d[j + 1] * 151 + d[j + 2] * 28; out[i] = s / ((b - a) * (r - l)) / 256; } }
  return { g: out, w, h };
}
/** The dark pieces that hang together: letters, or words where letters touch. A dot is dark next to the paper around it, so a shadow is none. */
function pieces({ g, w, h }) {
  const S = w + 1, sum = new Float64Array(S * (h + 1)), dark = new Uint8Array(w * h), hist = new Uint32Array(256), R = max(10, round(max(w, h) / 50));
  for (let y = 0, i = 0; y < h; y++) for (let x = 0, r = 0; x < w; x++, i++) { r += g[i]; sum[(y + 1) * S + x + 1] = sum[y * S + x + 1] + r; }
  for (let y = 0, i = 0; y < h; y++) { const a = max(0, y - R) * S, b = min(h, y + R + 1) * S, n = (b - a) / S; for (let x = 0; x < w; x++, i++) { const l = max(0, x - R), r = min(w, x + R + 1); hist[(dark[i] = max(0, (sum[b + r] - sum[a + r] - sum[b + l] + sum[a + l]) / (n * (r - l)) - g[i]) | 0)]++; } }
  let deep = 255; for (let n = 0; deep > 0 && (n += hist[deep]) < w * h * 0.002; ) deep--;
  const lim = max(16, min(90, deep * 0.4)); let n = 0; for (let y = 0, i = 0; y < h; y++) for (let x = 0, on = false; x < w; x++, i++) { const v = dark[i] > lim; if (v && !on) n++; on = v; }
  // Runs of dark dots, row by row. Runs that touch belong to one piece.
  const up = new Int32Array(n), A = new Int16Array(n), B = new Int16Array(n), Y = new Int16Array(n), size = new Int32Array(n), root = (a) => { while (up[a] !== a) a = up[a] = up[up[a]]; return a; }; let k = 0;
  for (let y = 0, last = 0, here = 0; y < h; y++, last = here, here = k) {
    let p = last; const row = y * w;
    for (let x = 0; x < w; x++) {
      if (dark[row + x] <= lim) continue; const a = x; while (x < w && dark[row + x] > lim) x++; up[k] = k; A[k] = a; B[k] = x; Y[k] = y;
      while (p < here && B[p] < a) p++; for (let q = p; q < here && A[q] <= x; q++) up[root(q)] = root(k); k++;
    }
  }
  for (let i = 0; i < n; i++) size[root(i)] += B[i] - A[i];
  const all = new Map();
  for (let i = 0; i < n; i++) { const r = root(i); if (size[r] < 6) continue; const p = all.get(r), q = { y: Y[i], a: A[i], b: B[i] }; if (p) { if (q.a < p.x) p.x = q.a; if (q.b > p.X) p.X = q.b; p.Y = q.y + 1; p.runs.push(q); } else all.set(r, { x: q.a, X: q.b, y: q.y, Y: q.y + 1, n: size[r], runs: [q] }); }
  return [...all.values()];
}
/** How clearly dots fall into rows when the picture is seen under an angle. down: into columns. parts: strips that are looked at one by one, as the lines of two columns need not stand at one height. */
function rowsAt({ x: X, y: Y, m: M }, deg, down, w, h, parts = 1) {
  const c = cos(deg * RAD), s = sin(deg * RAD), off = ceil((w + h) * 0.6), len = off * 2 + 4, bins = new Float64Array(len * parts), wide = (down ? h : w) / parts; let r = 0;
  for (let i = 0; i < M.length; i++) { const p = (down ? X[i] * c + Y[i] * s : Y[i] * c - X[i] * s) + off, k = parts < 2 ? 0 : max(0, min(parts - 1, floor((down ? Y[i] * c - X[i] * s : X[i] * c + Y[i] * s) / wide + parts / 2))), b = floor(p), f = p - b, j = b + k * len; bins[j] += M[i] * (1 - f); bins[j + 1] += M[i] * f; }
  for (let i = 2; i < bins.length; i++) { const d = bins[i] - bins[i - 2]; r += d * d; } return r;
}
/** Follows single lines, once the picture is seen under the angle: how much of the writing stands in lines, and how much of these lines is level. */
function follow(ps, deg, down, w, h, H) {
  const c = cos(deg * RAD), s = sin(deg * RAD), open = [], done = []; let ink = 0;
  const l = ps.map((p) => {
    // Its lower and upper edge as they are when the page is straight, taken from the dots
    let a = 1e9, A = -1e9, b = 1e9, B = -1e9; for (const r of p.runs) for (const x of [r.a, r.b]) { const u = x - w / 2, v = r.y + 0.5 - h / 2, q = down ? v * c - u * s : u * c + v * s, t = down ? u * c + v * s : v * c - u * s; if (q < a) a = q; if (q > A) A = q; if (t < b) b = t; if (t > B) B = t; }
    ink += A - a; return { a, A, b, B, m: (b + B) / 2 };
  }).sort((p, q) => p.a - q.a);
  for (const p of l) {
    let best = null, d = H * 0.62; for (let i = open.length - 1; i >= 0; i--) { const o = open[i], e = o[o.length - 1]; if (p.a - e.A > H * 3.2) { done.push(...open.splice(i, 1)); continue; } const y = min(abs(p.m - e.m), abs(p.b - e.b), abs(p.B - e.B)) + abs(p.m - e.m) * 0.3; if (p.a > e.a + H * 0.1 && y < d) { d = y; best = o; } }
    if (best) best.push(p); else open.push([p]);
  }
  done.push(...open); let held = 0, level = 0, lines = 0;
  for (const o of done) {
    const len = o[o.length - 1].A - o[0].a; if (o.length < 3 || len < H * 7) continue; let slope = 0, rest = 1e9;
    for (const k of ["B", "b", "m"]) {
      let q = o; for (let t = 0; t < 3; t++) { let n = 0, mx = 0, my = 0; for (const p of q) { n++; mx += p.a + p.A; my += p[k]; } mx /= n * 2; my /= n; let xx = 0, xy = 0; for (const p of q) { const x = (p.a + p.A) / 2 - mx; xx += x * x; xy += x * (p[k] - my); } const m = xx ? xy / xx : 0, r = q.map((p) => abs(p[k] - my - m * ((p.a + p.A) / 2 - mx))), z = [...r].sort((x, y) => x - y)[floor(n * 0.6)]; if (t === 2 || n < 5) { if (z < rest) { rest = z; slope = m; } break; } q = q.filter((_, i) => r[i] <= max(1, z * 1.5)); }
    }
    const e = atan(slope) / RAD, ok = abs(e) < 0.35 + atan((H * 0.22) / len) / RAD; let on = 0; for (const p of o) on += p.A - p.a; held += min(on, len); lines += len; if (ok) level += len;
  }
  return { held: ink ? held / ink : 0, level: lines ? level / lines : 0, long: lines / (down ? h : w) };
}

/** pic: a canvas or ImageData. Gives {angle, sure, down, box}.
    angle: in degrees, more than 0 when the picture leans to the right, as if turned like the hands of a clock. Turn it by -angle and it is straight. From -most to most.
    sure: 0 to 1. Under 0.5 do nothing: a drawing, a photo, a few words or writing by hand.
    Good to 0.1 of a degree with a few lines of print. Lines that are bent give their middle direction only.
    down: the lines surely run from top to bottom. box: the outermost points of what is printed, [x, y] from 0 to 1, without a dark edge of the scanner; to see what a turn would cut off. */
export function lean(pic, { most = 30 } = {}) {
  const im = grey(pic), { w, h } = im, all = pieces(im), none = { angle: 0, sure: 0, down: false, box: [] };
  const inner = all.filter((p) => p.x > 1 && p.y > 1 && p.X < w - 1 && p.Y < h - 1), hs = inner.filter((p) => p.n > 9 && min(p.X - p.x, p.Y - p.y) > 3 && max(p.X - p.x, p.Y - p.y) < max(w, h) / 9).map((p) => min(p.X - p.x, p.Y - p.y)).sort((a, b) => a - b);
  const H = hs[floor(hs.length * 0.6)] || 0, box = [], ends = inner.filter((p) => p.n > 13 && max(p.X - p.x, p.Y - p.y) > H * 0.6).flatMap((p) => (max(p.X - p.x, p.Y - p.y) < 40 ? [[p.x, p.y], [p.X, p.y], [p.x, p.Y], [p.X, p.Y]] : p.runs.flatMap((r) => [[r.a, r.y], [r.b, r.y + 1]])));
  for (let k = 0; k < 48 && ends.length; k++) { const c = cos((k * PI) / 24), s = sin((k * PI) / 24); let far = -1e9, at = null; for (const e of ends) { const d = e[0] * c + e[1] * s; if (d > far) { far = d; at = e; } } box.push([at[0] / w, at[1] / h]); }
  if (hs.length < 8) return { ...none, box }; const ps = inner.filter((p) => { const a = p.X - p.x, b = p.Y - p.y, lo = min(a, b), hi = max(a, b); return hi > H * 0.45 && lo < H * 4.5 && hi < H * 26 && !(hi > H * 9 && p.n < hi * H * 0.16); }); // no specks, no pictures, no rules of a table
  if (ps.length < 8) return { ...none, box };
  // The dots, each moved by less than its own size: else the rows of the picture itself would count as level lines
  const x = [], y = [], m = []; let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647 - 0.5;
  for (const p of ps) for (const r of p.runs) for (let a = r.a; a < r.b; a += 4) { const n = min(4, r.b - a); x.push(a + n / 2 - w / 2 + rnd()); y.push(r.y + 0.5 - h / 2 + rnd()); m.push(n); }
  const dots = { x: Float32Array.from(x), y: Float32Array.from(y), m: Float32Array.from(m) }, STEP = 0.25, tries = [];
  for (const down of [false, true]) { const v = []; for (let a = -most; a <= most; a += STEP) v.push(rowsAt(dots, a, down, w, h, 2)); const mid = [...v].sort((p, q) => p - q)[v.length >> 1], top = v.indexOf(max(...v)), at = top * STEP - most; let other = 0; v.forEach((s, i) => { if (abs(i - top) * STEP > 3) other = max(other, s); }); tries.push({ down, at, clear: v[top] / (mid || 1), alone: (v[top] - mid) / (max(1e-9, other - mid)) }); }
  for (const t of tries) { for (const d of [-0.15, 0.15, -0.1, 0.1]) if (rowsAt(dots, t.at + d, t.down, w, h, 2) > rowsAt(dots, t.at, t.down, w, h, 2)) t.at += d;
    const l = []; for (let a = t.at - 0.6; a <= t.at + 0.601; a += 0.05) l.push([a, rowsAt(dots, a, t.down, w, h, 2)]); const top = max(...l.map((x) => x[1])), low = min(...l.map((x) => x[1])), cut = low + (top - low) * 0.55; let n = 0, s = 0; for (const [a, v] of l) if (v > cut) { n += v - cut; s += a * (v - cut); } if (n) t.at = s / n; // the middle of the peak
    Object.assign(t, follow(ps, t.at, t.down, w, h, H)); t.sure = clamp((t.clear - 1.25) / 0.6) * clamp((t.alone - 1) / 0.5) * clamp((t.held - 0.3) / 0.3) * clamp((t.level - 0.5) / 0.25) * clamp((t.long - 0.3) / 0.6); }
  // A table or a form has short lines, but rows and columns that say the same
  const [a, b] = tries, same = abs(a.at - b.at) < 0.3 ? clamp((min(a.clear, b.clear) - 2) / 2) * clamp((min(a.alone, b.alone) - 1.3) / 0.5) * clamp((ps.length - 20) / 20) * clamp((max(a.held, b.held) - 0.3) / 0.15) : 0, sure = max(a.sure, b.sure, same), t = b.sure > a.sure || (b.sure === a.sure && b.clear > a.clear) ? b : a;
  return { angle: round(t.at * 100) / 100 || 0, sure: round(sure * 100) / 100, down: t.down && same < 0.5, box };
}
