// Takes the picture by itself: watches the camera, waits until a page lies still for a second, and never takes the same page twice in a row.
// It only decides. The scan tool gives it frames and its page finder, draws the line and presses the shutter. No frame is kept after the next one.
import { el } from "./core.js";

const LONG = 640, SW = 48, SH = 64, T = 8, HOLD = 1000, STEADY = 250, LOST = 10000; // HOLD: the line fills up. STEADY: still for this long before it starts. LOST: when the button gets its ring
export const SAY = { start: "Lay the page flat and hold still. It takes the picture by itself.", look: "Looking for the page", found: "Page found", close: "Move closer", back: "Move back a little. All four corners must show", dark: "Too dark. Try near a window", still: "Hold still", hold: "Holding", none: "Page not found. Use a darker table or tap the button.", next: "Now the next page" };

/** find(canvas) -> four corners from 0 to 1, or null. */
export function watcher(find) {
  const c = el("canvas"), g = c.getContext("2d", { willReadFrequently: true });
  let w = 0, h = 0, Y, tiles, seen, seenAt = 0, quad = null, ref = null, was = null, t0 = 0, moving = 0, badAt = 0, since = 0, gone = 0, small = false, shot = null, left = false;
  const near = el("canvas"), middle = () => { near.width = w; near.height = h; near.getContext("2d", { willReadFrequently: true }).drawImage(c, w * 0.2, h * 0.2, w * 0.6, h * 0.6, 0, 0, w, h); return near; }; // the finder misses small pages: the middle, made larger, shows whether one is there
  const stop = () => { ref = was = null; t0 = 0; };
  function take(src) {
    const sw = src.videoWidth || src.width, sh = src.videoHeight || src.height, k = LONG / Math.max(sw, sh), nw = Math.round(sw * k), nh = Math.round(sh * k); if (nw !== w || nh !== h) { c.width = w = nw; c.height = h = nh; Y = new Uint8Array(w * h); seen = null; }
    g.drawImage(src, 0, 0, w, h); const d = g.getImageData(0, 0, w, h).data; for (let i = 0, j = 0; i < Y.length; i++, j += 4) Y[i] = (d[j] * 77 + d[j + 1] * 151 + d[j + 2] * 28) >> 8;
    tiles = shrink(Y, w, h);
  }
  const reset = (now) => { stop(); quad = seen = null; since = now; moving = badAt = gone = 0; };
  return {
    reset,
    /** Forget the last page, so that it may be taken again. */
    forget() { shot = null; left = false; },
    /** The shutter went, by itself or by hand: from now on this page is done. */
    taken(src, now) { take(src); const q = find(c); shot = { tiles, sig: q && sample(Y, w, h, q) }; left = false; reset(now); },
    /** One look. -> {say: key of SAY or "again", quad, hold: 0 to 1, shoot, lost} */
    look(src, now) {
      since ||= now; take(src); const r = (say, more) => ({ say, quad: null, hold: 0, shoot: false, lost: false, ...more });
      if (shot && !left && alike(tiles, shot.tiles)) { reset(now); return r("next"); } // nothing has moved since the shot: no need to search
      if (!seen || now - seenAt > 1500 || !alike(tiles, seen)) { quad = find(c); small = !quad && !!find(middle()); seen = tiles; seenAt = now; } // a picture that has not changed is not searched again
      if (!quad) {
        badAt = 0; gone ||= now; if (now - gone > 350) { left = true; stop(); moving = 0; }
        if (light(tiles) < 60) return r("dark", { lost: now - since > LOST });
        if (small) return r("close", { lost: now - since > LOST }); return now - since > LOST ? r("none", { lost: true }) : r(shot && !left ? "next" : "look");
      }
      gone = 0; since = now; const xs = quad.map((p) => p[0]), ys = quad.map((p) => p[1]), q = quad, x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys), sig = sample(Y, w, h, q);
      if (shot?.sig && !(left && sig.flat && shot.sig.flat)) { if (samePage(sig, shot.sig, left)) { stop(); moving = 0; return left ? r("again", { quad: q }) : r("next"); } }
      if (sig.paper < 75) { stop(); return r("dark", { quad: q }); }
      const off = (say) => { stop(); badAt ||= now; return r(now - badAt > 600 ? say : shot && !left ? "next" : "found", { quad: q }); }; // a page on its way in or out is no trouble yet
      if (x0 < 0.012 || y0 < 0.012 || x1 > 0.988 || y1 > 0.988) return off("back");
      if (x1 - x0 < 0.62 && y1 - y0 < 0.62) return off("close");
      badAt = 0; const still = ref && far(q, ref.q) < 0.02 && far(q, was.q) < 0.013 && calm(sig, was.sig) && calm(sig, ref.sig); was = { q, sig };
      if (!still) { ref = was; t0 = now; moving ||= now; return r(now - moving > 1200 ? "still" : "found", { quad: q }); }
      const f = Math.max(0, Math.min(1, (now - t0 - STEADY) / HOLD)); if (f) moving = 0;
      return r(f ? "hold" : "found", { quad: q, hold: f, shoot: f >= 1 });
    },
  };
}
const far = (a, b) => Math.max(...a.map((p, i) => Math.hypot(p[0] - b[i][0], p[1] - b[i][1])));
/** The picture as 20 x 20 average squares, with their own average taken off so that a change of exposure does not count. */
function shrink(Y, w, h) { const n = 20, o = new Float32Array(n * n + 1), m = new Uint16Array(n * n); let s = 0; for (let y = 0, i = 0; y < h; y++) { const b = ((y * n) / h | 0) * n; for (let x = 0; x < w; x++, i++) { const k = b + ((x * n) / w | 0); o[k] += Y[i]; m[k]++; } } for (let i = 0; i < m.length; i++) s += o[i] /= m[i]; s /= m.length; for (let i = 0; i < m.length; i++) o[i] -= s; o[n * n] = s; return o; }
function alike(a, b) { let s = 0, top = 0; const n = a.length - 1; for (let i = 0; i < n; i++) { const d = Math.abs(a[i] - b[i]); s += d; if (d > top) top = d; } return s / n < 1.2 && top < 6; }
const light = (t) => { const v = [...t.subarray(0, -1)].sort((a, b) => a - b); return v[Math.floor(v.length * 0.9)] + t[t.length - 1]; };
/** The page alone, pulled straight to 48 x 64 points: the same page gives the same points wherever it lies in the picture. */
function sample(Y, w, h, q) {
  const p = q.map(([x, y]) => [x * (w - 1), y * (h - 1)]), v = new Float32Array(SW * SH), [A, B, C, D] = p, N = 4;
  // square to four corners
  const dx1 = B[0] - C[0], dx2 = D[0] - C[0], dy1 = B[1] - C[1], dy2 = D[1] - C[1], sx = A[0] - B[0] + C[0] - D[0], sy = A[1] - B[1] + C[1] - D[1], den = dx1 * dy2 - dx2 * dy1 || 1e-6, k = (sx * dy2 - dx2 * sy) / den, l = (dx1 * sy - sx * dy1) / den, a = B[0] - A[0] + k * B[0], b = D[0] - A[0] + l * D[0], d = B[1] - A[1] + k * B[1], e = D[1] - A[1] + l * D[1];
  for (let y = 0, i = 0; y < SH; y++) for (let x = 0; x < SW; x++, i++) { let s = 0; for (let n = 0; n < N; n++) for (let m = 0; m < N; m++) { const u = 0.03 + (0.94 * (x + (m + 0.5) / N)) / SW, t = 0.03 + (0.94 * (y + (n + 0.5) / N)) / SH, z = k * u + l * t + 1, X = Math.max(0, Math.min(w - 1, Math.round((a * u + b * t + A[0]) / z))), V = Math.max(0, Math.min(h - 1, Math.round((d * u + e * t + A[1]) / z))); s += Y[V * w + X]; } v[i] = s / (N * N); }
  const low = new Float32Array((SW / T) * (SH / T)); for (let i = 0; i < v.length; i++) low[((i / SW / T) | 0) * (SW / T) + (((i % SW) / T) | 0)] += v[i] / (T * T);
  const paper = [...v].sort((x, y) => x - y)[Math.floor(v.length * 0.85)] || 1; let busy = 0; for (let j = 0; j < SH / T; j++) for (let i = 0; i < SW / T; i++) busy += spread(v, i * T, j * T) > paper * 0.025; return { v, low, paper, flat: busy < 4 };
}
function spread(v, x0, y0) { let s = 0, q = 0; for (let y = 0; y < T; y++) for (let x = 0; x < T; x++) { const a = v[(y0 + y) * SW + x0 + x]; s += a; q += a * a; } s /= T * T; return Math.sqrt(Math.max(0, q / (T * T) - s * s)); }
/** Nothing moves over the page: a hand changes the light of a square, a shaking camera does not. */
function calm(a, b) { for (let i = 0; i < a.low.length; i++) if (Math.abs(a.low[i] / a.paper - b.low[i] / b.paper) > 0.1) return false; return true; }
/** Average of the points around each point, r to every side. */
function soft(v, r) { const o = new Float32Array(v.length); for (let y = 0; y < SH; y++) for (let x = 0; x < SW; x++) { let s = 0, n = 0; for (let b = Math.max(0, y - r); b <= Math.min(SH - 1, y + r); b++) for (let a = Math.max(0, x - r); a <= Math.min(SW - 1, x + r); a++) { s += v[b * SW + a]; n++; } o[y * SW + x] = s / n; } return o; }
/** How well two pages agree inside a window, from -1 to 1, with one of them allowed to lie up to two points off. */
function agree(a, b, w, h, x0 = 0, y0 = 0) {
  let top = -1;
  for (let dy = -2; dy <= 2; dy++) for (let dx = -2; dx <= 2; dx++) {
    let p = 0, q = 0, pp = 0, qq = 0, pq = 0, m = 0;
    for (let y = Math.max(y0, -dy); y < Math.min(y0 + h, SH - dy); y++) for (let x = Math.max(x0, -dx); x < Math.min(x0 + w, SW - dx); x++) { const u = a[y * SW + x], t = b[(y + dy) * SW + x + dx]; p += u; q += t; pp += u * u; qq += t * t; pq += u * t; m++; }
    top = Math.max(top, (m * pq - p * q) / Math.sqrt(Math.max(1e-6, (m * pp - p * p) * (m * qq - q * q))));
  }
  return top;
}
/** The same paper again? The writing is compared, without its light. On drawn test pages the same page gave 0.8 or more, another page 0.55 or less, the same form filled in differently 0.64.
 *  A page that never left may have a hand over a part of it: then one good half is enough. */
function samePage(a, b, left) {
  if (a.flat || b.flat) return a.flat && b.flat; const [u, v] = [a, b].map((s) => (s.ink ||= ((x, y) => x.map((z, i) => z - y[i]))(soft(s.v, 1), soft(s.v, 5))));
  return agree(u, v, SW, SH) > 0.72 || (!left && [[SW, SH / 2], [SW, SH / 2, 0, SH / 2], [SW / 2, SH], [SW / 2, SH, SW / 2]].some((z) => agree(u, v, ...z) > 0.87));
}
