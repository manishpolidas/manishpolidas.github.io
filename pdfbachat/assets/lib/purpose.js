// The purpose line: who a copy is for, why and on what date, on a slant from edge to edge and repeated. Used by Both sides (into the card picture) and Watermark (into PDF pages and pictures).
// The browser draws the letters, so Hindi and other scripts come out right. In a PDF the letters are a picture painted by the page itself, not a comment laid over it.
import { dayWay } from "./langs.js";
import { el, FAM } from "./core.js";

const INK = { fill: "rgba(20,20,60,.6)", edge: "rgba(255,255,255,.42)" };
export const today = () => { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((n) => String(n).padStart(2, "0")).join("-"); };
/** The line, from what was typed, in up to two parts. o: {who, why, day "2026-12-28"} */
export const partsOf = (o) => { const t = (s) => (s || "").replace(/\s+/g, " ").trim(), who = t(o.who), why = t(o.why), day = o.day && new Date(o.day + "T12:00").toLocaleDateString(dayWay, { day: "numeric", month: "short", year: "numeric" }); return [who ? `Copy for ${who} only` : "Copy", [why && "For: " + why, day].filter(Boolean).join(". ")].filter(Boolean); };
export const lineOf = (o) => partsOf(o).join(". ");
/** Colours of the letters and of the edge that keeps them readable on busy pages: light round dark letters, dark round light ones. */
export function inkOf(hex, strength) { const c = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)), a = strength / 100, e = c[0] * 0.3 + c[1] * 0.59 + c[2] * 0.11 > 165 ? "20,20,40" : "255,255,255"; return { fill: `rgba(${c},${a})`, edge: `rgba(${e},${+(a * 0.7).toFixed(3)})` }; }

/** How the line is broken in rows (z is the letter size), and the middle of every copy of it, counted from the middle of the sheet along the slant. */
function plan(g, { w, h }, parts, fill, k = 8) {
  const a = Math.atan2(h, w) * 0.62, room = Math.min(w / Math.cos(a), h / Math.sin(a)) * 0.88, wide = (t, z) => { g.font = `bold ${z * k}px ${FAM.sans[4]}`; return g.measureText(t).width / k; };
  const fit = (l) => Math.min(4.6, ...l.map((t) => (4 * room) / wide(t, 4))), wrap = (t, n) => { const l = [""], most = t.length / n + 6; for (const v of t.split(" ")) { const j = l.length - 1; if (l[j] && l[j].length + v.length > most) l.push(v); else l[j] = (l[j] + " " + v).trim(); } return l; };
  let rows = [parts.join(". ")]; if (fit(rows) < 3) rows = parts; for (let n = 2; fit(rows) < 2.4 && n < 4; n++) rows = parts.flatMap((t) => (fit([t]) < 2.4 ? wrap(t, n) : [t])); const z = fit(rows);
  const lead = z * 1.25, step = rows.length * lead + Math.max(8, (fill ? Math.min(w, h) : h) / 5), far = Math.ceil(Math.hypot(w, h) / 2 / step), W = Math.max(...rows.map((t) => wide(t, z))), spots = [];
  // A short line leaves the sides of a page bare, so there it is repeated along the slant too.
  const side = fill && W < room * 0.7 ? W + 14 : 0, n1 = side ? Math.ceil(Math.hypot(w, h) / 2 / side) : 0, co = Math.cos(a), si = Math.sin(a), bw = (W * co + step * si) / 2, bh = (W * si + step * co) / 2;
  for (let n = -far; n <= far; n++) for (let m = -n1; m <= n1; m++) { const u = (m + (side && n % 2 ? 0.5 : 0)) * side, v = n * step; if (!fill || (Math.abs(u * co + v * si) < w / 2 + bw && Math.abs(v * co - u * si) < h / 2 + bh)) spots.push([u, v]); }
  return { a, rows, z, lead, W, spots };
}
/** The rows of one copy of the line, around x, y (in pixels). */
function rowsAt(g, { rows, z, lead }, k, x, v, ink) {
  g.font = `bold ${z * k}px ${FAM.sans[4]}`; g.textAlign = "center"; g.textBaseline = "middle"; g.lineJoin = "round"; g.lineWidth = z * k * 0.2; g.strokeStyle = ink.edge; g.fillStyle = ink.fill;
  rows.forEach((t, i) => { const y = (v + (i - (rows.length - 1) / 2) * lead) * k; g.strokeText(t, x, y); g.fillText(t, x, y); });
}
/** Into a picture of w by h units, k pixels a unit. fill: cover the sides too, for whole pages. */
export function write(g, { w, h }, k, parts, { ink = INK, fill = false } = {}) {
  const p = plan(g, { w, h }, parts, fill, k); g.save(); g.translate((w * k) / 2, (h * k) / 2); g.rotate(-p.a); for (const [u, v] of p.spots) rowsAt(g, p, k, u * k, v, ink); g.restore();
}
/** Whole pages and photos: letters grow with the sheet, but on a small one they stay large enough to read. short: the short edge in mm, or in pixels / 2.6 for a photo. */
const units = (w, h, short) => { const s = Math.min(w, h) / Math.min(120, Math.max(40, short)); return { w: w / s, h: h / s, s }; };
export function writePicture(c, parts, ink, real = Math.min(c.width, c.height)) { const u = units(c.width, c.height, real / 2.6); write(c.getContext("2d"), u, u.s, parts, { ink, fill: true }); }
/** For a page of w by h points: one sharp picture of the line, and a matrix for each place it goes (origin bottom left). */
export function pageLine(w, h, parts, ink) {
  const u = units(w, h, Math.min(w, h) / (72 / 25.4)), c = el("canvas"), p = plan(c.getContext("2d"), u, parts, true), k = 64 / p.z, co = Math.cos(p.a), si = Math.sin(p.a);
  c.width = Math.ceil((p.W + p.z * 0.6) * k); c.height = Math.ceil((p.rows.length * p.lead + p.z * 0.5) * k); const g = c.getContext("2d"); g.translate(c.width / 2, c.height / 2); rowsAt(g, p, k, 0, 0, ink);
  const q = u.s / k; return { canvas: c, at: p.spots.map(([x, y]) => { const cx = w / 2 + (x * co + y * si) * u.s, cy = h / 2 + (x * si - y * co) * u.s; return [q * co, q * si, -q * si, q * co, cx - (q * (co * c.width - si * c.height)) / 2, cy - (q * (si * c.width + co * c.height)) / 2]; }) };
}
