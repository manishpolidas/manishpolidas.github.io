// "Poster on many sheets": one page or picture made large, cut over several sheets of the printer's own paper, with cutting lines, corner marks and a plan to join them.
// A sheet and the plan are lists of items in points, from the top left corner. The page on screen and the PDF both draw these lists. Look: poster.css.
import { L, el, openLib, openJs, render, embedPic, drawLine, out, stem, UserError } from "./core.js";
import { results, trackLate, dialog, field } from "./ui.js";
import { shell, button, choice, job, meter, put } from "./kit.js";
import { asForms, put as paint, saveBare, SIZES } from "./ops-pages.js";
import { paperHere } from "./office-letters.js";
import { jpegTurn, turnMatrix } from "./html2pdf.js";

const MM = 72 / 25.4, IN = 72, { min, max, ceil, round, abs } = Math, num = (n, d = 0) => n.toLocaleString(undefined, { maximumFractionDigits: d }), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`;
const PAPER = { a4: ["A4", "A4"], letter: ["Letter", "Letter"], a3: ["A3", "A3"], legal: ["Legal", "Legal"] }, ASK = 50, MOST = 500;
export const WORDS = { row: "Row", sheet: "sheet", of: "of", cut: "cut here", s1: "Cut along the dashed lines.", s2: "Lay the sheets out as shown.", s3: "Glue from the top left. Each new sheet goes under the ones before it, up to the corner marks.", cm: "This line is 5 cm long. If not, the printer changed the size.", inch: "This line is 2 in long." };
const nameOf = (p, r, c, w = WORDS) => `${w.row} ${num(r + 1)}, ${w.sheet} ${num(c + 1)} ${w.of} ${num(p.C)}`;

/* ---------- The sums ---------- */
/** Cuts a w x h poster over sheets. o: {paper, wide, C, R, margin, overlap} in points -> the plan p. The poster stands in the middle of the sheets. */
function lay(o, w, h) {
  const [a, b] = SIZES[PAPER[o.paper][1]], W = o.wide ? b : a, H = o.wide ? a : b, sx = W - 2 * o.margin - o.overlap, sy = H - 2 * o.margin - o.overlap, S = o.C * sx + o.overlap, T = o.R * sy + o.overlap;
  return { ...o, W, H, sx, sy, S, T, w, h, x: (S - w) / 2, y: (T - h) / 2, n: o.C * o.R };
}
const room = (o, wide) => { const [a, b] = SIZES[PAPER[o.paper][1]], W = wide ? b : a, H = wide ? a : b; return [W - 2 * o.margin - o.overlap, H - 2 * o.margin - o.overlap]; };
/** The largest poster on no more than n sheets, of a page with width / height = q. fill: no white is left, and the edges are lost instead. */
export function bySheets(n, q, o) {
  let best; const V = o.overlap;
  for (const wide of [false, true]) { const [sx, sy] = room(o, wide); for (let C = 1; C <= n; C++) for (let R = 1; R * C <= n; R++) {
    if (o.fill && R * C !== n) continue; const S = C * sx + V, T = R * sy + V, w = (o.fill ? max : min)(S, T * q), loss = o.fill ? 1 - (S * T) / (w * (w / q)) : 0, good = o.fill ? -loss : w;
    if (!best || good > best.good * (o.fill ? 1 : 1.002) + (o.fill ? 1e-3 : 0) || (!o.fill && good > best.good * 0.998 && C * R < best.n)) best = { good, w, wide, C, R, n: C * R };
  } }
  return lay({ ...o, wide: best.wide, C: best.C, R: best.R }, best.w, best.w / q);
}
/** A poster w points wide. Upright or sideways sheets, whichever needs fewer. */
export function bySize(w, q, o) {
  const h = w / q, t = [false, true].map((wide) => { const [sx, sy] = room(o, wide), f = (a, s) => max(1, ceil((a - o.overlap) / s - 1e-6)); return { wide, C: f(w, sx), R: f(h, sy) }; }), n = t.map((x) => x.C * x.R), k = n[1] < n[0] || (n[1] === n[0] && w > h) ? 1 : 0;
  return { ...lay({ ...o, ...t[k] }, w, h), fewer: n[1 - k] - n[k] };
}

/* ---------- What stands on the paper ---------- */
let ruler; const wide = (t, s, bold) => { ruler ||= document.createElement("canvas").getContext("2d"); ruler.font = `${bold ? "bold " : ""}100px Arial, 'Liberation Sans', Helvetica, sans-serif`; return (ruler.measureText(t).width * s) / 100; };
const shorten = (t, w, s, bold) => { if (wide(t, s, bold) <= w) return t; const c = [...t]; while (c.length > 1 && wide(c.join("") + "…", s, bold) > w) c.pop(); return c.join("") + "…"; };
const wrap = (t, w, s) => { const l = [""]; for (const x of t.split(" ")) { const y = l.at(-1) ? l.at(-1) + " " + x : x; if (l.at(-1) && wide(y, s) > w) l.push(x); else l[l.length - 1] = y; } return l; };
/** Words on a white plate. x, y: the top left corner of the plate; up: they run from the bottom to the top, and y is the lower end. */
const plate = (t, x, y, room, up, high) => { const s = min(8.5, high * 0.68); t = shorten(t, room - 6, s); const w = wide(t, s) + 6, b = high / 2 + s * 0.34; return up ? [{ k: "box", x, y: y - w, w: high, h: w, fill: "#ffffff" }, { k: "text", t, x: x + b, y: y - 3, s, up }] : [{ k: "box", x, y, w, h: high, fill: "#ffffff" }, { k: "text", t, x: x + 3, y: y + b, s }]; };
/** One sheet. All marks lie in the half of the overlap that is cut away or glued under, so nothing of them stays in the picture. */
export function sheetItems(p, r, c, w = WORDS) {
  const { W, H, margin: M, C, R } = p, V = p.overlap / 2, I = [{ k: "pic", x: M + p.x - c * p.sx, y: M + p.y - r * p.sy, w: p.w, h: p.h, clip: [M, M, W - 2 * M, H - 2 * M] }]; if (p.n === 1) return I;
  const L0 = c ? M + V : M, T0 = r ? M + V : M, R0 = c < C - 1 ? W - M - V : W - M, B0 = r < R - 1 ? H - M - V : H - M, bar = (...q) => ({ k: "line", q });
  // where the edge of the sheet before goes: two short lines on each edge, just outside the part that stays in view
  const marks = [], len = 17, off = 0.45; if (c) for (const y of [T0, B0 - len]) marks.push(bar(L0 - off, y, L0 - off, y + len)); if (r) for (const x of [L0, R0 - len]) marks.push(bar(x, T0 - off, x + len, T0 - off));
  for (const m of marks) I.push({ ...m, w: 0.9, c: "#000000", halo: V > 4 });
  const cuts = []; if (c < C - 1) cuts.push(bar(R0 + off, 0, R0 + off, H)); if (r < R - 1) cuts.push(bar(0, B0 + off, W, B0 + off)); for (const m of cuts) I.push({ ...m, w: 0.7, c: "#000000", dash: [6, 4], halo: true });
  const high = V - 2.2, say = nameOf(p, r, c, w), first = !r && !c;
  if (r) I.push(...plate(say, L0 + 24, M, (R0 - L0) / 2 - 24, false, high)); else if (c) I.push(...plate(say, M, B0 - 24, (B0 - T0) / 2, true, high)); else if (R > 1) I.push(...plate(say, L0 + 24, H - M - high, (R0 - L0) / 2 - 24, false, high)); else I.push(...plate(say, W - M - high, B0 - 24, (B0 - T0) / 2, true, high));
  if (w.cut) { if (c < C - 1) I.push(...plate(w.cut, W - M - high, T0 + (B0 - T0) * (first && R === 1 ? 0.3 : 0.45), (B0 - T0) * 0.25, true, high)); else if (r < R - 1) I.push(...plate(w.cut, L0 + (R0 - L0) * 0.6, H - M - high, (R0 - L0) / 3, false, high)); }
  return I;
}
/** The wall: the poster with the edges of the sheets over it, in a box x, y, w, h. lost: also the part that is cut off, pale. Gives {items, cells: [{r, c, x, y, w, h}]}. */
export function wallItems(p, x, y, w, h, { lost, words = WORDS } = {}) {
  const M = p.margin, side = p.n > 1 ? min(16, w * 0.05) : 0, over = lost ? [max(0, -p.x - M), max(0, -p.y - M)] : [0, 0], fw = p.S + 2 * M + 2 * over[0], fh = p.T + 2 * M + 2 * over[1], k = min((w - side) / fw, h / fh), X = x + side + (w - side - fw * k) / 2 + (M + over[0]) * k, Y = y + (h - fh * k) / 2 + (M + over[1]) * k, px = (v) => X + v * k, py = (v) => Y + v * k, I = [], cells = [], V = p.overlap / 2;
  const pic = { k: "pic", x: px(p.x), y: py(p.y), w: p.w * k, h: p.h * k }, l = px(-M), t = py(-M), r = px(p.S + M), b = py(p.T + M);
  if (lost && (over[0] || over[1])) I.push({ ...pic, pale: true }); I.push({ k: "box", x: l, y: t, w: r - l, h: b - t, fill: "#ffffff", line: "#5b6478" }, { ...pic, clip: [px(0), py(0), p.S * k, p.T * k] });
  const ex = (c) => (c <= 0 ? l : c >= p.C ? r : px(c * p.sx + V)), ey = (q) => (q <= 0 ? t : q >= p.R ? b : py(q * p.sy + V));
  for (let c = 1; c < p.C; c++) I.push({ k: "line", q: [ex(c), t, ex(c), b], w: 1, c: "#000000", dash: [4, 3], halo: true }); for (let q = 1; q < p.R; q++) I.push({ k: "line", q: [l, ey(q), r, ey(q)], w: 1, c: "#000000", dash: [4, 3], halo: true });
  for (let q = 0; q < p.R; q++) {
    const y0 = ey(q), ch = ey(q + 1) - y0; if (side) { const t0 = `${words.row} ${num(q + 1)}`, s = min(10, ch / wide(t0, 1.1)); I.push({ k: "text", t: t0, x: l - 5, y: y0 + (ch + wide(t0, s)) / 2, s, up: true, ink: true }); }
    for (let c = 0; c < p.C; c++) { const x0 = ex(c), cw = ex(c + 1) - x0, d = min(24, cw * 0.62, ch * 0.62), n = num(c + 1), s = d * 0.62; cells.push({ r: q, c, x: x0, y: y0, w: cw, h: ch }); if (p.n > 1) I.push({ k: "box", x: x0 + cw / 2 - d / 2, y: y0 + ch / 2 - d / 2, w: d, h: d, fill: "#ffffff", line: "#000000" }, { k: "text", t: n, x: x0 + (cw - wide(n, s, true)) / 2, y: y0 + ch / 2 + s * 0.36, s, bold: true }); }
  }
  return { items: I, cells };
}
/** The last sheet: how the others lie, what to do, and a line to measure. */
export function planItems(p, name, w = WORDS) {
  const { W, H } = p, m = 40, I = [], line = (t, y, s, bold) => I.push({ k: "text", t: shorten(t, W - 2 * m, s, bold), x: m, y, s, bold }), mark = (y, l, t) => { const a = m, z = m + l; I.push({ k: "line", q: [a, y, z, y], w: 1, c: "#000000" }, { k: "line", q: [a, y - 5, a, y + 5], w: 1, c: "#000000" }, { k: "line", q: [z, y - 5, z, y + 5], w: 1, c: "#000000" }); wrap(t, W - m - z - 12, 11).forEach((s, i, all) => I.push({ k: "text", t: s, x: z + 12, y: y + 4 + (i - (all.length - 1) / 2) * 14, s: 11 })); };
  line(name, 54, 17, true); line(`${sizeText(p, 1)}. ${PAPER[p.paper][0]}, ${num(p.C)} × ${num(p.R)}`, 72, 11);
  let y = H - 46; if (p.paper === "letter" || p.paper === "legal") { mark(y, 2 * IN, w.inch); y -= 36; } mark(y, 50 * MM, w.cm); y -= 32;
  const steps = [w.s1, w.s2, w.s3].filter(Boolean).flatMap((t, i) => wrap(`${num(i + 1)}. ${t}`, W - 2 * m, 13)); steps.forEach((t, i) => line(t, y - (steps.length - 1 - i) * 18, 13)); y -= steps.length * 18 + 6;
  I.push(...wallItems(p, m, 88, W - 2 * m, y - 88, { words: w }).items); return I;
}
export const sizeText = (p, d = 0) => { const f = (v) => num(v, v >= 20 ? d : 1), w = min(p.w, p.S), h = min(p.h, p.T); return `${f(w / MM / 10)} × ${f(h / MM / 10)} cm, ${f(w / IN)} × ${f(h / IN)} in`; };

/* ---------- The two pens ---------- */
/** On a canvas, k pixels for each point. pic: the page, drawn large. ink: the colour of words that stand beside the paper. */
export function draw(cv, w, h, k, items, pic, { bg = "#ffffff", ink = "#000000" } = {}) {
  cv.width = max(1, round(w * k)); cv.height = max(1, round(h * k)); const g = cv.getContext("2d"); g.setTransform(k, 0, 0, k, 0, 0); g.imageSmoothingQuality = "high"; if (bg) { g.fillStyle = bg; g.fillRect(0, 0, w, h); }
  for (const i of items) { g.save();
    if (i.k === "pic") { if (i.clip) { g.beginPath(); g.rect(...i.clip); g.clip(); } if (i.pale) g.globalAlpha = 0.35; g.drawImage(pic, i.x, i.y, i.w, i.h); }
    else if (i.k === "box") { g.fillStyle = i.fill; g.fillRect(i.x, i.y, i.w, i.h); if (i.line) { g.lineWidth = 0.8; g.strokeStyle = i.line; g.strokeRect(i.x, i.y, i.w, i.h); } }
    else if (i.k === "line") { const go = (c, lw, d) => { g.beginPath(); g.setLineDash(d || []); g.strokeStyle = c; g.lineWidth = lw; g.moveTo(i.q[0], i.q[1]); g.lineTo(i.q[2], i.q[3]); g.stroke(); }; if (i.halo) go("#ffffff", i.w); go(i.c, i.w, i.dash); }
    else { g.fillStyle = i.ink ? ink : "#000000"; g.font = `${i.bold ? "bold " : ""}${i.s}px Arial, 'Liberation Sans', Helvetica, sans-serif`; g.translate(i.x, i.y); if (i.up) g.rotate(-Math.PI / 2); g.fillText(i.t, 0, 0); }
    g.restore(); }
}
async function page(P, d, W, H, items, f) {
  const pg = d.addPage([W, H]), hex = (c) => P.rgb(...[1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16) / 255));
  for (const i of items) {
    if (i.k === "pic") { pg.pushOperators(P.pushGraphicsState()); if (i.clip) pg.pushOperators(P.rectangle(i.clip[0], H - i.clip[1] - i.clip[3], i.clip[2], i.clip[3]), P.clip(), P.endPath()); paint(pg, f, [i.w / f.w, 0, 0, i.h / f.h, i.x, H - i.y - i.h]); pg.pushOperators(P.popGraphicsState()); }
    else if (i.k === "box") pg.drawRectangle({ x: i.x, y: H - i.y - i.h, width: i.w, height: i.h, color: hex(i.fill), ...(i.line && { borderWidth: 0.8, borderColor: hex(i.line) }) });
    else if (i.k === "line") { const go = (c, dashArray) => pg.drawLine({ start: { x: i.q[0], y: H - i.q[1] }, end: { x: i.q[2], y: H - i.q[3] }, thickness: i.w, color: hex(c), dashArray }); if (i.halo) go("#ffffff"); go(i.c, i.dash); }
    else await drawLine(d, pg, i.t, { x: i.x, y: H - i.y, size: i.s, bold: i.bold, rotate: i.up ? 90 : 0 });
  }
}
/** A cut that reaches over the paper ends at the paper, as in every reader. */
function seenPart(g) { const c = g.getCropBox(), b = g.getMediaBox(), x = max(c.x, b.x), y = max(c.y, b.y), X = min(c.x + c.width, b.x + b.width), Y = min(c.y + c.height, b.y + b.height); if (X > x && Y > y) g.setCropBox(x, y, X - x, Y - y); else g.setCropBox(b.x, b.y, b.width, b.height); }
/** The PDF. The page is kept once in it as it was made, so letters stay sharp and can be marked. */
export async function posterPdf(p, bytes, n, name, { plan = true, words = WORDS } = {}, say) {
  const P = await L.lib(), src = await openLib(bytes), d = await P.PDFDocument.create({ updateMetadata: false }); seenPart(src.getPage(n)); const [f] = await asForms(d, src, [n]); d.setTitle(name);
  if (plan && p.n > 1) await page(P, d, p.W, p.H, planItems(p, name, words), f); // first, because its line is measured before the rest is printed
  for (let r = 0, i = 0; r < p.R; r++) for (let c = 0; c < p.C; c++) { say?.(0.1 + (0.8 * i++) / p.n, `Sheet ${num(i)} of ${num(p.n)}`); await page(P, d, p.W, p.H, sheetItems(p, r, c, words), f); }
  return saveBare(d);
}
/** A picture as a PDF of one page, the right way up. */
async function picPdf(b) {
  const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), im = await embedPic(d, b), t = jpegTurn(b), w = t >= 5 ? im.height : im.width, h = t >= 5 ? im.width : im.height, z = min(1, 2000 / max(w, h)), pg = d.addPage([w * z, h * z]);
  pg.pushOperators(P.pushGraphicsState(), P.concatTransformationMatrix(...turnMatrix(t, 0, 0, w * z, h * z)), P.drawObject(pg.node.newXObject("Im", im.ref)), P.popGraphicsState()); await d.flush(); return { bytes: await saveBare(d), px: w };
}

/* ---------- The page ---------- */
function mount(root) {
  let f = null, me = 0, js = null, src, px = 0, pages = 1, at = 0, pic = null, size = [1, 1], n = 4, last = "w", p = null, wrong = "", words = { ...WORDS };
  const small = paperHere(), first = small === "letter" ? "in" : "cm", m = meter({ stop: true }), out1 = el("div.plate.out", { hidden: true });
  const big = el("b"), dims = el("span"), head = el("p.ps-head", { role: "status" }, big, dims), cv = el("canvas", { "aria-hidden": "true" }), taps = el("div.ps-taps"), wall = el("div.ps-wall", { role: "group", "aria-label": "The poster on its sheets. Left and right arrow keys change the number of sheets.", tabindex: "0" }, cv, taps), notes = el("div");
  const less = button("Fewer sheets", () => step(-1)), more1 = button("More sheets", () => step(1));
  const how = choice("How large?", [[4, "4 sheets"], [6, "6 sheets"], [9, "9 sheets"], [16, "16 sheets"], ["own", "My own size"]], 4, (v) => { if (v === "own") { if (p) fields(p); } else n = v; draw1(); });
  const box = (label) => { const i = el("input", { type: "text", inputmode: "decimal", autocomplete: "off" }); return [i, field(label, i)]; }, [wIn, wF] = box("Width"), [hIn, hF] = box("Height"), unit = choice("Unit", [["cm", "cm"], ["in", "inches"]], first, () => { const t = lastSize; if (t) fields({ w: t, h: t / q() }); draw1(); }), own = el("div.ps-own", { hidden: true }, unit.box, el("div.ps-pair", {}, wF, hF), el("p.small", {}, "Type one of them. The other one follows."));
  let lastSize = 0; const q = () => size[0] / size[1], one = () => (unit.value === "cm" ? 10 * MM : IN), read = (i) => { const t = i.value.trim().replace(",", "."); return /^\d+(\.\d*)?$|^\.\d+$/.test(t) ? +t * one() : NaN; }, plain = (v) => String(round((v / one()) * 10) / 10);
  const fields = (x) => { wIn.value = plain(x.w); hIn.value = plain(x.h); lastSize = x.w; last = "w"; };
  wIn.oninput = () => { last = "w"; const v = read(wIn); hIn.value = v > 0 ? plain(v / q()) : ""; draw1(); }; hIn.oninput = () => { last = "h"; const v = read(hIn); wIn.value = v > 0 ? plain(v * q()) : ""; draw1(); };
  const paper = choice("Paper in the printer", Object.entries(PAPER).map(([k, v]) => [k, v[0]]), small, () => draw1()), fill = choice("When the shape does not fit", [["white", "Leave white"], ["fill", "Fill the sheets, cut the edges"]], "white", () => draw1()), fillBox = el("div.ps-q", { hidden: true }, el("h3", {}, "The shape does not fill the sheets"), fill.box);
  const pg = el("input", { type: "number", min: 1, step: 1, value: 1, inputmode: "numeric" }), pgF = field("Which page?", pg, " "), pgBox = el("div", { hidden: true }, pgF); pg.onchange = () => { const v = min(pages, max(1, round(+pg.value) || 1)); pg.value = v; if (v - 1 !== at) look(v - 1); };
  const over = choice("Overlap", [[10, "10 mm"], [15, "15 mm"], [20, "20 mm"]], 10, () => draw1()), edge = choice("Empty edge", [[5, "5 mm"], [8, "8 mm"], [12, "12 mm"]], 8, () => draw1()), plan = el("input", { type: "checkbox", id: "ps-plan", checked: true });
  const word = (k, l) => { const i = el("input", { type: "text", value: WORDS[k], dir: "auto", maxlength: 140, oninput: () => { words[k] = i.value.trim(); draw1(); } }); return field(l, i); };
  const more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), el("h3", {}, "Overlap"), over.box, el("p.small", {}, "So much of the picture is on both sheets where they meet."), el("h3", {}, "Empty edge"), edge.box, el("p.small", {}, "Many printers cannot print right up to the edge of the paper. If something is missing at the edge, choose more."), el("div.fld.ck", {}, el("label", { for: "ps-plan" }, "Add a plan sheet", el("small", {}, "A small picture of all sheets, what to do, and a line to measure.")), plan),
    el("details.plus", {}, el("summary", {}, "Words on the paper"), el("p.small", {}, "Write them in your language if you like."), word("row", "Row"), word("sheet", "Sheet"), word("of", "Of"), word("cut", "On the cutting line"), word("s1", "Step 1"), word("s2", "Step 2"), word("s3", "Step 3"), word("cm", "Beside the 5 cm line"), word("inch", "Beside the 2 in line")));
  const see = el("div.ps-see", {}, head, wall, el("div.tools.ps-step", {}, less, more1), el("p.small", {}, "Tap a sheet to see it as it will print."), notes), set = el("div.ps-set", {}, pgBox, el("div.ps-q", {}, el("h3", {}, "How large?"), how.box, own), el("div.ps-q", {}, el("h3", {}, "Paper in the printer"), paper.box), fillBox, more);
  const ans = el("section.step.ps", { hidden: true, "aria-label": "Your poster" }, see, set), go = button("Make the poster", () => make(), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), el("p.small.ps-hint", {}, "In the print window choose 100%, not Fit."), m.box);
  how.box.classList.add("ps-sizes"); const sh = shell(root, { accept: ".pdf,image/*,.heic,.heif", label: "Choose a PDF or a picture", onfile: (x) => open(x) }); sh.plate.append(ans, bar); root.append(out1);
  const sig = () => [f?.id, at, how.value === "own" ? `${plain(lastSize)}${unit.value}` : n, paper.value, fillBox.hidden || fill.value, over.value, edge.value, plan.checked, Object.values(words).join("|")].join("~"); trackLate(out1, ans, sig);
  wall.addEventListener("keydown", (e) => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!d || e.altKey || e.ctrlKey || e.metaKey) return; e.preventDefault(); step(d); if (!wall.contains(document.activeElement)) wall.focus(); });

  async function open(x) {
    const my = ++me; f = x; p = null; pic = null; at = 0; n = 4; wrong = ""; js?.loadingTask.destroy(); js = null; how.set(4, true); fill.set("white", true); own.hidden = true; ans.hidden = bar.hidden = out1.hidden = true; out1.replaceChildren(); put(notes); bar.hidden = false; go.hidden = true;
    const ok = await job(m, null, async (say) => {
      say(0.1, "Opening the file"); if (x.pdf) { src = x.bytes; px = 0; } else { try { const t = await picPdf(x.bytes); src = t.bytes; px = t.px; } catch (e) { if (e instanceof UserError) throw new UserError(`This browser cannot read “${x.name}”. Try a JPG or PNG copy of it.`); throw e; } }
      if (my !== me) return; const d = await openJs(src); if (my !== me) { d.loadingTask.destroy(); return; } js = d; pages = d.numPages; return true;
    }); if (!ok || my !== me) return; pgBox.hidden = pages < 2; pg.max = pages; pg.value = 1; pgF.querySelector("small").textContent = `The file has ${num(pages)} pages.`; await look(0);
  }
  let turn = 0;
  async function look(i) {
    const my = me, t = ++turn, was = at; at = i; const r = await job(m, go, async (say) => { say(0.5, "Drawing the page"); const g = await js.getPage(i + 1), v = g.getViewport({ scale: 1 }), c = await render(g, v.width > v.height ? { width: 2200 } : { height: 2200 }); return { c, v }; });
    if (!r || my !== me || t !== turn) { if (!r && pic && my === me && t === turn) { at = was; pg.value = was + 1; } return; } pic = r.c; size = [r.v.width, r.v.height]; if (how.value === "own" && lastSize) fields({ w: lastSize, h: lastSize / q() }); const firstLook = ans.hidden; ans.hidden = go.hidden = false; draw1(); if (firstLook && matchMedia("(max-width:760px)").matches) big.scrollIntoView();
  }
  const opts = () => ({ paper: paper.value, margin: edge.value * MM, overlap: over.value * MM });
  function step(d) { if (!p) return; const was = p.n, o = opts(); let v = how.value === "own" ? was : n; const N = (k) => bySheets(k, q(), { ...o, fill: fillOn() }).n; if (how.value === "own") v += d; else do v += d; while (v > 0 && v <= ASK && N(v) === was); if (v < 1 || v > ASK) return; n = d < 0 && !fillOn() ? N(v) : v; how.set([4, 6, 9, 16].includes(n) ? n : undefined, true); draw1(); }
  const fillOn = () => fill.value === "fill" && how.value !== "own";
  function draw1() {
    if (!pic) return; const o = opts(), mine = how.value === "own"; own.hidden = !mine; wrong = "";
    for (const [i, b] of [...how.box.children].slice(0, 4).entries()) { const k = [4, 6, 9, 16][i], z = bySheets(k, q(), { ...o, fill: fillOn() }); put(b, el("b", {}, `${num(k)} sheets`), el("small", {}, sizeText(z).split(", ")[first === "in" ? 1 : 0])); }
    if (mine) { const v = last === "w" ? read(wIn) : read(hIn) * q(); if (!(v > 0)) wrong = "Type a width or a height, in numbers only."; else if (v < 20 * MM || v / q() < 20 * MM) wrong = "That is too small. Each side must be 2 cm or more."; else { const z = bySize(v, q(), o); if (z.n > MOST) wrong = `That needs ${many(z.n, "sheet")}. This page makes ${num(MOST)} at most. Type a smaller size.`; else { p = z; lastSize = v; } } }
    else p = bySheets(n, q(), { ...o, fill: fillOn() });
    if (wrong) { put(notes, el("p.bad", { role: "alert" }, wrong)); return; }
    big.textContent = p.n === 1 ? "1 sheet." : `${num(p.C)} across, ${num(p.R)} down. ${many(p.n, "sheet")}.`; dims.textContent = `${sizeText(p, mine ? 1 : 0)}. ${PAPER[p.paper][0]}, ${p.wide ? "sideways" : "upright"}.`; paintWall(); less.disabled = p.n < 2 && !mine; more1.disabled = p.n >= ASK;
    const white = bySheets(n, q(), o), gap = 1 - (white.w * white.h) / (white.S * white.T); fillBox.hidden = mine || (gap < 0.02 && !fillOn());
    const [a, b] = SIZES[PAPER[p.paper][1]], same = p.n === 1 && f.pdf && abs(min(...size) - a) < 6 && abs(max(...size) - b) < 6, empty = !mine && !fillOn() ? n - p.n : 0, dpi = px ? px / (p.w / IN) : 0, cutOff = 1 - (min(p.w, p.S) * min(p.h, p.T)) / (p.w * p.h);
    put(notes, p.n === 1 && el("p.note", {}, same || !f.pdf || max(...size) < b ? "This fits on one sheet already." : "This fits on one sheet."), empty > 0 && el("p", {}, `${num(empty)} of ${many(n, "sheet")} would be empty. ${empty === 1 ? "It is" : "They are"} left out.`), mine && p.n > 1 && p.fewer > 0 && el("p", {}, `The sheets lie ${p.wide ? "sideways" : "upright"}, because that needs ${num(p.fewer)} fewer.`), fillOn() && cutOff > 0.002 && el("p", {}, `${num(cutOff * 100, cutOff < 0.1 ? 1 : 0)}% of the picture is cut off. It is the pale part.`),
      dpi > 0 && dpi < 100 && el("p.note", {}, `This picture has ${num(max(1, dpi))} dots per inch at this size. It will look rough from near, ${dpi < 25 ? "and coarse from across a room" : "fine from across a room"}.`), el("p.small", {}, "The size is right only at 100%.")); out1.late?.();
  }
  function paintWall() {
    if (!p || !pic || !wall.clientWidth) return; const st = getComputedStyle(wall), W = wall.clientWidth - 2 * parseFloat(st.paddingLeft), cap = max(260, min(innerHeight * 0.62, 620)), lost = fillOn(), fr = (() => { const M = p.margin, a = max(p.S + 2 * M, lost ? p.w : 0), b = max(p.T + 2 * M, lost ? p.h : 0); return b / a; })(), H = max(60, min(cap, (W - 16) * fr + 4)), t = wallItems(p, 1, 1, W - 2, H - 2, { lost, words });
    draw(cv, W, H, min(3, max(2, devicePixelRatio || 1)), t.items, pic, { bg: "", ink: getComputedStyle(wall).color }); cv.style.width = W + "px"; cv.style.height = H + "px"; taps.style.width = W + "px"; const held = [...taps.children].indexOf(document.activeElement);
    put(taps, t.cells.map((c) => el("button.ps-tap", { type: "button", "aria-label": `${nameOf(p, c.r, c.c)}. Show it`, style: { left: c.x + "px", top: c.y + "px", width: c.w + "px", height: c.h + "px" }, onclick: () => peek(c.r, c.c) }))); if (held >= 0) taps.children[min(held, taps.children.length - 1)]?.focus();
  }
  /** One sheet as it will print. The page is drawn again for it, as sharp as this browser can. */
  async function peek(r, c) {
    const z = p, my = me, c2 = el("canvas.ps-one", { role: "img", "aria-label": `${nameOf(z, r, c)}, as it will print` }), k = 1.6, items = sheetItems(z, r, c, words), show1 = (x) => draw(c2, z.W, z.H, k, items, x); show1(pic); dialog(z.n === 1 ? "The sheet" : nameOf(z, r, c), el("div", {}, c2, z.n > 1 && el("p.small", {}, `${r < z.R - 1 || c < z.C - 1 ? "Cut along the dashed line. " : ""}${r || c ? "The sheet before goes on top, up to the corner marks." : ""}`)));
    try { const g = await js.getPage(at + 1), x = await render(g, { width: min(z.w * k, 6000) }); if (my === me && c2.isConnected) show1(x); x.width = x.height = 0; } catch (e) { console.warn(e); }
  }
  async function make() {
    if (wrong) { m.fail(new UserError(wrong), false); (last === "w" ? wIn : hIn).focus(); return; }
    const my = me, z = p, x = f, s = sig(), i = at, pl = plan.checked && z.n > 1, w = { ...words }; if (z.n > ASK && !(await dialog(`Print ${many(z.n, "sheet")}?`, el("p", {}, "That is a lot of paper. You can also choose a smaller size."), [{ label: `Make ${many(z.n, "sheet")}`, value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return;
    out1.hidden = true; const name = stem(x.name) + (pages > 1 ? `, ${num(i + 1)}` : ""), b = await job(m, go, (say) => posterPdf(z, src, i, name, { plan: pl, words: w }, say)); if (!b || my !== me) return; out1.used = s;
    const d = (v) => String(round(v / (first === "in" ? IN : 10 * MM))), file = `${stem(x.name)}${pages > 1 ? `-page-${i + 1}` : ""}-poster-${d(min(z.w, z.S))}x${d(min(z.h, z.T))}${first}-${PAPER[z.paper][0]}.pdf`;
    results(out1, [out(file, b)], { did: "Poster on several sheets", note: `${many(z.n, "sheet")}${pl ? " and a plan" : ""}, ${PAPER[z.paper][0]}. Print on one side of the paper only. In the print window choose 100%, not Fit.${pl ? " Print page 1 first, it is the plan, and measure its line." : ""}` });
  }
  let raf; new ResizeObserver(() => { cancelAnimationFrame(raf); raf = requestAnimationFrame(paintWall); }).observe(wall); new MutationObserver(paintWall).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme", "data-look", "data-size"] });
  return sh.dz;
}
export default { "poster-pdf": { mount } };
