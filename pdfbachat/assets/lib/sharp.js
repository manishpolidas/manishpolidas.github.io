// Is a photo of a paper good enough to read? Looks for blur, shake, too little light and glare inside the page only.
// Blur is judged against the height of the writing: a soft edge that is fine on a headline is too much on small print.
// Without enough writing to judge by, it stays quiet. A guess, never a verdict: say "looks".
import { el } from "./core.js";

/** The words for each reason: [label on a small picture, end of "Page 3 ..."]. */
export const LOOKS = { blurred: ["Blurred", "looks blurred"], shaken: ["Shaken", "looks shaken"], dark: ["Dark", "looks too dark"], glare: ["Glare", "looks to have glare on it"] };
const TIPS = { blurred: "Hold a little further away and give the camera a moment to focus.", shaken: "Rest your elbows on the table, or use more light.", dark: "Move nearer to a window or a lamp.", glare: "Tilt the page or move away from the lamp." };
export const tipFor = (why) => TIPS[why] || "";
// SIDE: longest side looked at. SOFT: edge over letter height that is too much. FINE: an edge this narrow, in pixels, is as sharp as the picture allows.
const SIDE = 1500, SOFT = 0.205, FINE = 1.7, G = 24;

/** src: canvas or picture. quad: the page's corners from 0 to 1, or null for all of it. -> {why: "" or a key of LOOKS, soft, light, words} */
export function checkPhoto(src, quad) {
  const sw = src.naturalWidth || src.width, sh = src.naturalHeight || src.height, q = quad || [[0, 0], [1, 0], [1, 1], [0, 1]], xs = q.map((p) => p[0] * sw), ys = q.map((p) => p[1] * sh);
  const x0 = Math.max(0, Math.min(...xs)), y0 = Math.max(0, Math.min(...ys)), bw = Math.min(sw, Math.max(...xs)) - x0, bh = Math.min(sh, Math.max(...ys)) - y0, k = Math.min(1, SIDE / Math.max(bw, bh)), w = Math.round(bw * k), h = Math.round(bh * k), none = { why: "", soft: 0, light: 255, words: 0 };
  if (w < 60 || h < 60) return none;
  const c = el("canvas"); c.width = w; c.height = h; const g = c.getContext("2d", { willReadFrequently: true }); g.imageSmoothingQuality = "high"; g.drawImage(src, x0, y0, bw, bh, 0, 0, w, h);
  const px = new Uint32Array(g.getImageData(0, 0, w, h).data.buffer), n = w * h, Y = new Uint8Array(n);
  for (let i = 0; i < n; i++) { const v = px[i]; Y[i] = ((v & 255) * 77 + ((v >> 8) & 255) * 151 + ((v >> 16) & 255) * 28) >> 8; }
  // Each row's stretch inside the page, a little in from its edges.
  const lo = new Int32Array(h).fill(w), hi = new Int32Array(h), cx = xs.reduce((a, b) => a + b) / 4, cy = ys.reduce((a, b) => a + b) / 4, P = xs.map((x, i) => [(x + (cx - x) * 0.04 - x0) * k, (ys[i] + (cy - ys[i]) * 0.04 - y0) * k]);
  for (let e = 0; e < 4; e++) { const [ax, ay] = P[e], [bx, by] = P[(e + 1) % 4], t = Math.max(1, Math.ceil(Math.min(ay, by))), b = Math.min(h - 2, Math.floor(Math.max(ay, by))); for (let y = t; y <= b; y++) { const x = ay === by ? ax : ax + ((bx - ax) * (y - ay)) / (by - ay); lo[y] = Math.max(1, Math.min(lo[y], Math.ceil(x))); hi[y] = Math.min(w - 2, Math.max(hi[y], Math.floor(x))); } }

  // Light in a grid: the paper (bright end) and the ink (dark end) of each square.
  const gw = Math.ceil(w / G), gh = Math.ceil(h / G), gn = gw * gh, bright = new Float32Array(gn).fill(-1), dim = new Float32Array(gn).fill(-1), H = new Int32Array(256), all = new Int32Array(256); let seen = 0;
  for (let b = 0; b < gh; b++) for (let a = 0; a < gw; a++) {
    H.fill(0); let m = 0; for (let y = b * G; y < Math.min(h, b * G + G); y += 2) for (let x = Math.max(lo[y], a * G), e = Math.min(hi[y], a * G + G - 1); x <= e; x += 2) { H[Y[y * w + x]]++; m++; }
    if (m < 40) continue; seen += m; for (let v = 0; v < 256; v++) all[v] += H[v];
    let s = 0, v = 0; while ((s += H[v]) < m * 0.04) v++; dim[b * gw + a] = v; s = 0; v = 255; while ((s += H[v]) < m * 0.15) v--; bright[b * gw + a] = v;
  }
  if (!seen) return none;
  const pct = (p) => { let s = 0, v = 0; while (v < 255 && (s += all[v]) < seen * p) v++; return v; }, mid = pct(0.5), top = pct(0.97);
  const S = smooth(Y, w, h), noise = grain(Y, S, w, lo, hi, h), light = top;
  // Dark writing first. A page that is mostly dark with light writing is looked at as its negative.
  // With the page outlined, a third of the writing being soft is enough. Without, much of the picture may be table, so most of it must be.
  const share = quad && Math.max(...quad.map((p, i) => Math.abs(p[0] - (i % 3 ? 1 : 0)) + Math.abs(p[1] - (i > 1 ? 1 : 0)))) > 0.001 ? 0.7 : 0.35; let t = writing(S, w, h, lo, hi, bright, dim, gw, gh, noise, false, share);
  if (t.words < 12 || mid < 90) { const u = writing(S, w, h, lo, hi, dim, bright, gw, gh, noise, true, share); if (u.words > t.words * 1.5) t = u; }
  const o = { why: "", light, ...t };
  if (top < 75 && (!t.words || t.ink < 34 || t.ink < noise * 6)) o.why = "dark";
  else if (t.words >= 10 && t.ink >= Math.max(12, noise * 3) && (t.soft > SOFT || (t.edge > FINE * 1.3 && ((t.lean > 1.8 && t.worst > 0.26) || (t.lean > 2.2 && t.worst > 0.17))))) o.why = t.lean > 1.8 ? "shaken" : "blurred";
  else if (shine(bright, dim, gw, gh)) o.why = "glare";
  return o;
}
/** 3 x 3 average, which steadies the slopes in a grainy picture. */
function smooth(Y, w, h) {
  const o = new Float32Array(w * h), r = new Uint16Array(w * h);
  for (let y = 0; y < h; y++) for (let x = 1, i = y * w + 1; x < w - 1; x++, i++) r[i] = Y[i - 1] + Y[i] + Y[i + 1];
  for (let i = w; i < w * (h - 1); i++) o[i] = (r[i - w] + r[i] + r[i + w]) / 9;
  return o;
}
/** Grain of the picture: the usual gap between a pixel and its surroundings, from its calmer half. */
function grain(Y, S, w, lo, hi, h) { const H = new Int32Array(64); let m = 0; for (let y = 2; y < h - 2; y += 5) for (let x = lo[y]; x < hi[y]; x += 3) { const i = y * w + x; H[Math.min(63, Math.abs(Y[i] - S[i]) * 4) | 0]++; m++; } let s = 0, v = 0; while (v < 63 && (s += H[v]) < m * 0.4) v++; return (v + 0.5) / 4 / 0.49; }

/** Finds letters and words as blobs, and how soft their edges are next to their height. */
function writing(S, w, h, lo, hi, paper, ink, gw, gh, noise, flip, share) {
  const gn = gw * gh, bg = new Float32Array(gn), cut = new Float32Array(gn), sg = flip ? -1 : 1;
  for (let b = 0; b < gh; b++) for (let a = 0; a < gw; a++) { // the paper and the ink around each square
    let p = -1e9, d = 1e9; for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const X = a + i, Z = b + j; if (X < 0 || Z < 0 || X >= gw || Z >= gh || paper[Z * gw + X] < 0) continue; p = Math.max(p, sg * paper[Z * gw + X]); d = Math.min(d, sg * ink[Z * gw + X]); }
    const C = p - d, i = b * gw + a; bg[i] = p; cut[i] = C < Math.max(9, noise * 2.5, flip ? 0 : p * 0.1) ? -1e9 : p - C * 0.5;
  }
  const n = w * h, lab = new Int32Array(n), on = new Uint8Array(n);
  for (let y = 1; y < h - 1; y++) { const r = ((y / G) | 0) * gw; for (let x = lo[y], i = y * w + x; x <= hi[y]; x++, i++) if (sg * S[i] < cut[r + ((x / G) | 0)]) on[i] = 1; }
  const st = new Int32Array(n), rim = new Int32Array(n), bit = [], blobs = []; let id = 0;
  for (let y = 1; y < h - 1; y++) for (let x = lo[y], s = y * w + x; x <= hi[y]; x++, s++) {
    if (!on[s] || lab[s]) continue; id++; let p = 0, m = 0, rn = 0, sx = 0, sy = 0, xx = 0, yy = 0, xy = 0, dk = 1e9; const from = bit.length; st[p++] = s; lab[s] = id;
    while (p) {
      const i = st[--p], X = i % w, Z = (i - X) / w, v = sg * S[i]; if (!(m++ & 3)) bit.push(i); sx += X; sy += Z; xx += X * X; yy += Z * Z; xy += X * Z; if (v < dk) dk = v;
      let edge = 0; for (const j of [i - 1, i + 1, i - w, i + w]) { if (!on[j]) edge = 1; else if (!lab[j]) { lab[j] = id; st[p++] = j; } } if (edge) rim[rn++] = i; for (const j of [i - w - 1, i - w + 1, i + w - 1, i + w + 1]) if (on[j] && !lab[j]) { lab[j] = id; st[p++] = j; }
    }
    if (m < 6) { bit.length = from; continue; } const mx = sx / m, my = sy / m, A = xx / m - mx * mx + 1 / 12, B = yy / m - my * my + 1 / 12, D = xy / m - mx * my, R = Math.hypot(A - B, 2 * D), tall = Math.sqrt(6 * (A + B - R)), long = Math.sqrt(6 * (A + B + R));
    if (tall < 2 || tall > Math.max(w, h) / 7 || long > Math.max(tall * 28, 40) || m < tall * long * 0.12) { bit.length = from; continue; } // dust, pictures, rules and frames
    // At every edge pixel: the slope, along a direction taken from a wider look so that grain cancels out, and the ink just inside.
    const e = [0, 0, 0, 0], ec = [0, 0, 0, 0], ed = [0, 0, 0, 0], step = Math.max(1, Math.min(5, Math.sqrt(tall * long) / 13)), far = Math.ceil(step * 4) + 1, p0 = bg[((my / G) | 0) * gw + ((mx / G) | 0)];
    for (let q = 0; q < rn; q++) {
      const i = rim[q], X = i % w, Z = (i - X) / w; if (X <= far || Z <= far || X >= w - far - 1 || Z >= h - far - 1) continue;
      const gx = S[i + 1] - S[i - 1], gy = S[i + w] - S[i - w], wx = gx + S[i + 2] - S[i - 2] + S[i + w + 1] - S[i + w - 1] + S[i - w + 1] - S[i - w - 1], wy = gy + S[i + 2 * w] - S[i - 2 * w] + S[i + w + 1] - S[i - w + 1] + S[i + w - 1] - S[i - w - 1], l = Math.hypot(wx, wy); if (!l) continue;
      const z = Math.floor((Math.atan2(wy, wx) / Math.PI) * 4 + 8.5) & 3, ux = (sg * wx * step) / l, uy = (sg * wy * step) / l; let low = sg * S[i]; for (let r = 1; r < 5; r++) { const V = sg * S[Math.round(Z - uy * r) * w + Math.round(X - ux * r)]; if (V > low + 3) break; if (V < low) low = V; }
      e[z] += (gx * wx + gy * wy) / l / 2; ec[z]++; ed[z] += p0 - low;
    }
    blobs.push({ x: mx, y: my, A, B, D, tall, long, c: p0 - dk, e, ec, ed, m, thick: (2 * m) / rn, from, to: bit.length });
  }
  // Writing comes in rows: a blob counts when another of like height and darkness is close by.
  const near = new Map(), Q = 48, key = (x, y) => ((y / Q) | 0) * 4096 + ((x / Q) | 0); for (const b of blobs) { const z = key(b.x, b.y); near.get(z)?.push(b) || near.set(z, [b]); }
  const kin = (a, b) => a !== b && Math.max(a.tall, b.tall) < 1.7 * Math.min(a.tall, b.tall) && Math.max(a.c, b.c) < 1.7 * Math.min(a.c, b.c) && Math.hypot(a.x - b.x, a.y - b.y) < (a.long + b.long) / 2 + 1.6 * Math.max(a.tall, b.tall);
  const text = blobs.filter((a) => { const r = Math.min(8, Math.ceil((a.long + 2 * a.tall) / Q)); for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const l = near.get(key(a.x, a.y) + j * 4096 + i); if (l) for (const b of l) if (kin(a, b)) return true; } return false; });
  if (!text.length) return { words: 0, soft: 0, lean: 1, ink: 0, tall: 0 };
  // Softness: the width of the edge (as the spread of a blur) over the height of the letters around it. Taken place by place, so that one half out of focus is noticed.
  const wide = (c, s) => Math.sqrt(Math.max(0, (c / (2.507 * Math.max(0.05, s))) ** 2 - 0.67)), sum = (l, f) => l.reduce((a, b) => a + f(b), 0);
  const med = (l, f, wt, p = 0.5) => { l = l.map((b) => [f(b), wt(b)]).sort((a, b) => a[0] - b[0]); let t = sum(l, (x) => x[1]) * p; for (const x of l) if ((t -= x[1]) <= 0) return x[0]; return l.length ? l[l.length - 1][0] : 0; };
  const cells = new Map(), Z = Math.max(w, h) / 12; for (const b of text) { const t = Math.atan2(2 * b.D, b.A - b.B) / 2, N = Math.max(1, Math.round(b.long / Z)); for (let q = 0; q < N; q++) { const o = ((q + 0.5) / N - 0.5) * b.long, z = (((b.y + Math.sin(t) * o) / Z) | 0) * 64 + (((b.x + Math.cos(t) * o) / Z) | 0); cells.get(z)?.push(b) || cells.set(z, [b]); } } // a line run together counts in every place it crosses
  // Which way the rows run: seen along them, ink piles up in stripes. Then letters and words can be measured across the row.
  let turn = 0, top = 0; const pile = new Float32Array(512); for (let a = 0; a < 36; a++) { const ca = Math.cos((a * Math.PI) / 36), sa = Math.sin((a * Math.PI) / 36); let v = 0; for (const l of cells.values()) { pile.fill(0); let n = 0; for (const b of l) for (let q = b.from; q < b.to; q++) { const X = bit[q] % w; pile[((X * sa - ((bit[q] - X) / w) * ca) / 2) & 511]++; n++; } let t = 0; for (let q = 0; q < 512; q++) t += pile[q] * pile[q]; v += t / (n || 1); } if (v > top) { top = v; turn = a; } }
  const across = (b, c, s) => Math.sqrt(12 * Math.max(1 / 12, b.A * s * s + b.B * c * c - 2 * b.D * s * c));
  // Upright strokes make stripes too, so check against the side-on direction: letters stand far closer to each other than rows do.
  const gap = (t) => { const c = Math.cos((t * Math.PI) / 36), s = Math.sin((t * Math.PI) / 36), l = []; for (let i = 0; i < text.length; i += Math.ceil(text.length / 300)) { const b = text[i], hb = across(b, c, s), wb = across(b, -s, c); let g = 60; for (let j = -2; j <= 2; j++) for (let q = -2; q <= 2; q++) for (const o of near.get(key(b.x, b.y) + j * 4096 + q) || []) { if (o === b || !o.row) continue; const X = o.x - b.x, Z = o.y - b.y; if (Math.abs(Z * c - X * s) < Math.max(hb, across(o, c, s)) / 2) g = Math.min(g, Math.max(0, Math.abs(X * c + Z * s) - (wb + across(o, -s, c)) / 2)); } l.push(g); } return l.sort((a, b) => a - b)[l.length >> 1]; };
  for (const b of text) b.row = 1; const side = gap((turn + 18) % 36); if (side * 6 < gap(turn)) turn = (turn + 18) % 36;
  const ca = Math.cos((turn * Math.PI) / 36), sa = Math.sin((turn * Math.PI) / 36); for (const b of text) b.high = across(b, ca, sa);
  const one = () => 1, count = (b) => Math.min(20, Math.max(1, b.long / b.high)), parts = [...cells.values()].map((l) => {
    const at = (z) => { const n = sum(l, (b) => (z == null ? sum(b.ec, (x) => x) : b.ec[z])); return n < 12 ? null : wide(sum(l, (b) => (z == null ? sum(b.ed, (x) => x) : b.ed[z])) / n, sum(l, (b) => (z == null ? sum(b.e, (x) => Math.abs(x)) : Math.abs(b.e[z]))) / n); }, sig = at() || 0;
    // Rows that have run together in a heavy blur: the height that counts is how thick the ink is.
    const thick = 1.5 * med(l, (b) => b.thick, count), t0 = med(l, (b) => b.high, count), tall = sig > 3.5 && t0 > thick && thick < sig * 4.8 ? thick : t0, dir = [0, 1, 2, 3].map(at);
    return { tall, dir: dir.map((d) => d == null ? null : d / tall), soft: sig > FINE ? sig / tall : Math.min(0.15, sig / tall), size: Math.min(3, sum(l, count)), n: l.length, ink: med(l, (b) => b.c, one) };
  }).filter((c) => c.soft < 0.8 || (c.soft < 1.2 && c.ink > 20)), T = [0, 1, 2, 3].map((z) => { const l = parts.filter((c) => c.dir[z] != null); return l.length ? med(l, (c) => c.dir[z], (c) => c.size, share) : 0; }), lean = Math.max(...[0, 1, 2, 3].map((z) => (T[z] && T[(z + 2) & 3] ? T[z] / Math.max(0.02, T[(z + 2) & 3]) : 1))); // shake softens one direction and spares the one across it
  return { words: sum(parts, (c) => c.n), soft: med(parts, (c) => c.soft, (c) => c.size, share), worst: Math.max(...T), edge: med(parts, (c) => Math.max(...c.dir.map((d) => (d || 0) * c.tall)), (c) => c.size), lean, ink: med(text, (b) => b.c, one), tall: med(parts, (c) => c.tall, one), sig: med(parts, (c) => c.soft * c.tall, one) };
}

/** A burnt-out patch with a soft rim, while the rest of the page is not burnt out. */
function shine(bright, dim, gw, gh) {
  const n = gw * gh, on = new Uint8Array(n), L = []; for (let i = 0; i < n; i++) if (bright[i] >= 0) { L.push(bright[i]); on[i] = bright[i] >= 252 && dim[i] >= 238 ? 1 : 0; }
  L.sort((a, b) => a - b); if (!L.length || L[L.length >> 1] > 236) return false;
  const lab = new Uint8Array(n); for (let s = 0; s < n; s++) { if (!on[s] || lab[s]) continue; const st = [s], l = []; lab[s] = 1; while (st.length) { const i = st.pop(); l.push(i); const x = i % gw; for (const j of [x && i - 1, x < gw - 1 && i + 1, i - gw, i + gw]) if (j > 0 && j < n && on[j] && !lab[j]) { lab[j] = 1; st.push(j); } }
    if (l.length < L.length * 0.012 || l.length > L.length * 0.6) continue;
    // Going out from the patch, the light must fall away over several squares on most sides: a white box on a card stops at once.
    const mx = l.reduce((a, i) => a + (i % gw), 0) / l.length, my = l.reduce((a, i) => a + ((i / gw) | 0), 0) / l.length, set = new Set(l); let soft = 0, sides = 0;
    for (let a = 0; a < 16; a++) { const dx = Math.cos((a * Math.PI) / 8), dy = Math.sin((a * Math.PI) / 8), v = []; let out = 0; for (let r = 0; r < gw + gh && v.length < 8; r++) { const X = Math.round(mx + dx * r), Z = Math.round(my + dy * r); if (X < 0 || Z < 0 || X >= gw || Z >= gh || bright[Z * gw + X] < 0) break; if (out || (!set.has(Z * gw + X) && bright[Z * gw + X] < 250)) { out = 1; v.push(bright[Z * gw + X]); } } if (v.length < 3) continue; sides++; if (v[v.length - 1] < 235 && v[0] > v[v.length - 1] + 10 && v[0] > 215) soft++; }
    if (sides >= 8 && soft >= sides * 0.6) return true;
  }
  return false;
}

/* ---------- Saying so ---------- */
const mark = () => { const s = document.createElementNS("http://www.w3.org/2000/svg", "svg"); s.setAttribute("viewBox", "0 0 20 20"); s.setAttribute("aria-hidden", "true"); s.setAttribute("class", "shp-i"); s.innerHTML = '<path d="M10 2.6 18.6 17H1.4Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M10 7.6v4.6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="10" cy="14.6" r="1.2" fill="currentColor"/>'; return s; };
/** A small label for a picture in a row. */
export const photoLabel = (why) => el("em.shp-l", {}, mark(), LOOKS[why][0]);
/** One line with buttons: photoNote("Page 3 looks blurred.", tip, button ...). */
export const photoNote = (text, tip, ...btns) => el("div.shp-n", {}, mark(), el("p", {}, el("b", {}, text), tip && " " + tip), btns.length > 0 && el("div.shp-a", {}, ...btns));
