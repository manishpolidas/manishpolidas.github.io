// Who gets which set: rows and places in a room, a small plan, and the papers in the order of handing out. No names of pupils are asked for.
import { el } from "./core.js";

/** Which set (0, 1, ...) sits at each place. Beside, in front and behind there is always another one; with four sets also at the corners. */
export const plan = (rows, across, n, pupils = 0) => { const all = pupils > 0 ? Math.min(pupils, rows * across) : rows * across; return Array.from({ length: rows }, (_, r) => Array.from({ length: across }, (_, c) => (r * across + c >= all ? null : n < 2 ? 0 : n === 4 ? (r % 2) * 2 + (c % 2) : (r + c) % n))); };
/** How many papers of each set. */
export const tally = (p, n) => Array.from({ length: n }, (_, k) => p.flat().filter((x) => x === k).length);
/** The papers as they are handed out: row by row from the front. sheets: the pages of each set. both: printed on both sides, so each paper begins on a new sheet. */
export const inOrder = (p, sheets, both) => p.flat().filter((k) => k != null).flatMap((k) => (both && sheets[k].length % 2 ? [...sheets[k], { W: sheets[k][0].W, H: sheets[k][0].H, it: [], areas: [] }] : sheets[k]));
/** The plan as a picture, seen from the teacher's desk. */
export function draw(p, sign) {
  const says = p.map((r, i) => `Row ${i + 1}: ${r.map((k) => (k == null ? "empty" : sign(k))).join(" ")}`).join(". ");
  return el("div.st-room", { role: "img", "aria-label": `Seen from your desk. ${says}.` }, el("p.st-desk", {}, "Your desk"), el("div.st-grid" + (p[0].length > 8 ? ".many" : ""), { style: `--st:${p[0].length}` }, p.flatMap((r) => r.map((k) => el("span" + (k == null ? ".no" : ".k" + k), {}, k == null ? "" : sign(k))))));
}
