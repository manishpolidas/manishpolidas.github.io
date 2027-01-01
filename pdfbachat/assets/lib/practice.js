// Graph and practice paper: graph, dots, four lines, Hindi lines, music and squares, drawn as lines at exact millimetres.
// plan() lists what is on the sheet in mm from the top left corner. The preview and the PDF both draw that list, so they agree.
import { L, el, out, paperHere, savePdf, download, plural, rgbOf, UserError } from "./core.js";
import { fields, field, meter, results, busy } from "./ui.js";
import { button, choice, put } from "./kit.js";

const KEY = "pb-paper", PT = 72 / 25.4, { floor, round, min, max } = Math, EPS = 1e-6, n4 = (v) => +v.toFixed(4), mm = (v) => +v.toFixed(2) + " mm";
const PAPER = { a4: ["A4", 210, 297], a5: ["A5", 148, 210], a3: ["A3", 297, 420], letter: ["Letter", 215.9, 279.4], legal: ["Legal", 215.9, 355.6] };
/** Line colour, and the pale one for words to trace. */
const INK = { grey: ["Grey", "#858585", "#CFCFCF"], blue: ["Blue", "#2F6BC9", "#BCD2F2"], black: ["Black", "#000000", "#C4C4C4"] };
/** Thin, middle and strong line, then the radius of a dot, in mm. */
const WEIGHT = { light: ["Light", 0.08, 0.16, 0.25, 0.22], normal: ["Normal", 0.13, 0.25, 0.42, 0.32], strong: ["Strong", 0.22, 0.4, 0.6, 0.45] };
const line = (d) => `<path d="${d}" fill="none" stroke="#2F6BC9"/>`, steps = (n, by, from = by) => Array.from({ length: n }, (_, i) => from + i * by);
/** Each kind of paper: its name, a small picture, and its sizes: [id, label, least, most, start, sizes to tap]. */
const KIND = {
  graph: ["Graph", `<g stroke-width=".5" opacity=".7">${line(steps(15, 4).map((x) => `M${x} 0V48`).join("") + steps(11, 4).map((y) => `M0 ${y}H64`).join(""))}</g>${line("M12 0V48M32 0V48M52 0V48M0 4H64M0 24H64M0 44H64")}`, [["gap", "Small square", 1, 50, 1, [1, 2, 5, 10]]]],
  dots: ["Dots", steps(7, 8).map((x) => steps(5, 8).map((y) => `<circle cx="${x}" cy="${y}" r="1.3" fill="#2F6BC9"/>`).join("")).join(""), [["gap", "Space between dots", 2, 50, 5, [5, 7, 10]]]],
  four: ["Four lines", line("M4 6H60M4 11H60M4 21H60M4 28H60M4 33H60M4 43H60") + `<g stroke-width="2">${line("M4 16H60M4 38H60")}</g>`, [["gap", "Space between the lines", 2, 30, 6, [4, 5, 6, 8]], ["space", "Space between rows", 0, 50, 12]]],
  hindi: ["Hindi lines", line("M4 5H60M4 20H60M4 25H60M4 30H60M4 45H60") + `<g stroke-width="2.4">${line("M4 10H60M4 35H60")}</g>`, [["gap", "Height of a letter", 3, 40, 10, [6, 8, 10, 12]], ["space", "Space between rows", 0, 50, 8]]],
  music: ["Music", line([6, 28].flatMap((y) => steps(5, 3.5, y).map((v) => `M4 ${v}H60`)).join("")), [["gap", "Space between the lines", 1, 10, 2, [1.5, 2, 3]], ["space", "Space between staves", 0, 60, 12]]],
  squares: ["Squares", line("M8 0V48M20 0V48M32 0V48M44 0V48M56 0V48M0 0H64M0 12H64M0 24H64M0 36H64M0 48H64"), [["gap", "Square", 2, 100, 10, [5, 7, 10, 20]]]],
};
const NEED = [["Class 1 to 2 writing", "four", { gap: 6, space: 12 }], ["Maths graph", "graph", { gap: 2, every: 5 }], ["Science graph", "graph", { gap: 1, every: 10 }]];
const EVERY = [[5, "5 squares"], [10, "10 squares"], [0, "None"]], MARGIN = [5, 40];

/* ---------- The last paper ---------- */
const fresh = () => ({ kind: "graph", paper: paperHere(), side: "up", ink: "blue", weight: "normal", margin: 10, name: false, check: true, ...Object.fromEntries(Object.entries(KIND).map(([k, v]) => [k, Object.fromEntries(v[2].map((o) => [o[0], o[4]]))])), graph: { gap: 1, every: 10 } });
const inside = (v, a, b) => typeof v === "number" && v >= a && v <= b;
/** Reads the last paper. Anything that does not fit is left at its normal value. */
function last() {
  const s = fresh(); let v; try { v = JSON.parse(localStorage.getItem(KEY)); } catch {} if (!v || typeof v !== "object") return s;
  for (const [k, of] of [["kind", KIND], ["paper", PAPER], ["ink", INK], ["weight", WEIGHT], ["side", { up: 1, wide: 1 }]]) if (typeof v[k] === "string" && Object.hasOwn(of, v[k])) s[k] = v[k];
  for (const k of ["name", "check"]) if (typeof v[k] === "boolean") s[k] = v[k]; if (inside(v.margin, ...MARGIN)) s.margin = v.margin;
  for (const k in KIND) for (const [id, , a, b] of KIND[k][2]) if (inside(v[k]?.[id], a, b)) s[k][id] = v[k][id]; if (EVERY.some(([x]) => x === v.graph?.every)) s.graph.every = v.graph.every;
  return s;
}

/* ---------- The sheet ---------- */
/** words: rows of outlines from trace(), how: which rows get them. Returns {W, H, lines: [x1, y1, x2, y2, width], dots, texts, fills, say} or throws a UserError. */
function plan(s, words, how) {
  const [name, a, b] = PAPER[s.paper], [W, H] = s.side === "wide" ? [b, a] : [a, b], m = s.margin, o = s[s.kind], g = o.gap, [, thin, mid, bold, dot] = WEIGHT[s.weight], lines = [], texts = [], fills = []; let dots = null, say;
  const x0 = m, x1 = W - m, y0 = m + (s.name ? 11 : 0), y1 = H - m - (s.check ? 6 : 0), w = x1 - x0, h = y1 - y0, none = () => { throw new UserError("Nothing fits on this paper. Use a smaller size, a bigger paper or a smaller margin."); };
  if (s.kind === "graph" || s.kind === "squares" || s.kind === "dots") {
    // A sheet of whole big squares looks finished. When they are very big, whole small ones have to do.
    const ev = s.kind === "graph" ? o.every : 0, u = ev && ev * g <= 20 ? ev : 1, nx = floor((w + EPS) / (u * g)) * u, ny = floor((h + EPS) / (u * g)) * u; if (nx < 1 || ny < 1) none();
    const X = (W - nx * g) / 2, Y = y0 + (h - ny * g) / 2;
    if (s.kind === "dots") { dots = { x: X, y: Y, nx: nx + 1, ny: ny + 1, g, r: dot }; say = `${nx + 1} by ${ny + 1} dots, ${mm(g)} apart`; } else {
      const wide = (i, n) => (!ev ? (s.kind === "graph" ? thin : mid) : i % ev === 0 || i === n ? bold : ev === 10 && i % 5 === 0 ? mid : thin);
      for (let i = 0; i <= nx; i++) lines.push([X + i * g, Y, X + i * g, Y + ny * g, wide(i, nx)]); for (let i = 0; i <= ny; i++) lines.push([X, Y + i * g, X + nx * g, Y + i * g, wide(i, ny)]);
      lines.sort((p, q) => p[4] - q[4]); say = `${nx} by ${ny} squares of ${mm(g)}` + (ev ? `, a darker line every ${mm(ev * g)}` : "");
    }
  } else {
    // Rows: where each line lies from the top of the row, and where letters stand.
    const at = s.kind === "four" ? [[0, mid], [g, mid], [2 * g, bold], [3 * g, mid]] : s.kind === "hindi" ? [[0, thin], [g / 2, bold], [1.5 * g, mid], [2 * g, thin]] : steps(5, g, 0).map((y) => [y, mid]), tall = at.at(-1)[0], base = s.kind === "four" ? 2 * g : 1.5 * g, n = floor((h - tall + EPS) / (tall + o.space)) + 1; if (h < tall - EPS) none();
    for (let i = 0; i < n; i++) for (const [y, lw] of at) lines.push([x0, y0 + i * (tall + o.space) + y, x1, y0 + i * (tall + o.space) + y, lw]);
    if (words?.length) { const step = how === "all" ? 1 : 2, most = how === "once" ? min(n, words.length * step) : n; for (let i = 0, k = 0; i < most; i += step, k++) for (const r of words[k % words.length]) fills.push(r.map(([x, y]) => [x0 + x, y0 + i * (tall + o.space) + base - y])); if (how === "once" && words.length * step - step + 1 > n) throw new UserError(`The words need ${words.length} rows, with an empty row after each. Only ${n} rows fit. Use fewer words or a smaller size.`); }
    say = s.kind === "music" ? `${plural(n, "stave")}, lines ${mm(g)} apart` : s.kind === "four" ? `${plural(n, "row")} of four lines, ${mm(g)} apart` : `${plural(n, "row")} for letters ${mm(g)} high`;
  }
  if (s.name) { const y = m + 6.5, d = x1 - max(38, w * 0.3); texts.push(["Name", x0, y - 0.5, 4], ["Date", d, y - 0.5, 4]); lines.push([x0 + 12.5, y, d - 5, y, mid], [d + 10, y, x1, y, mid]); }
  const check = s.check && { x: x0, y: H - m - 1.5, to: x0 + 50 }; if (check) texts.push(["5 cm", x0 + 52, check.y + 1, 3]);
  return { W, H, lines, dots, texts, fills, check, mid, ink: INK[s.ink][1], pale: INK[s.ink][2], say: `${name} ${s.side === "wide" ? "sideways" : "upright"}. ${say}.` };
}

/* ---------- Words to trace: letters as outlines, stretched so that they touch the lines ---------- */
const rings = (g) => { const v = []; for (const p of g.ops.split(/ h\n?/)) { const r = [...p.matchAll(/(-?[\d.]+) (-?[\d.]+) [ml]/g)].map((m) => [m[1] * g.k, -m[2] * g.k]); if (r.length) v.push(r); } return v; };
const ends = (rs) => { let a = Infinity, b = -Infinity; for (const r of rs) for (const [, y] of r) { a = min(a, y); b = max(b, y); } return [a, b]; };
/** A height in the letter to a height on the paper, straight between the stops given and on past the ends. */
const stretch = (stops) => (y) => { let i = 1; while (i < stops.length - 1 && y > stops[i][0]) i++; const [a, p] = stops[i - 1], [b, q] = stops[i]; return p + ((y - a) * (q - p)) / (b - a); };
const NEAT = { id: "neat", w: 400, fam: "PracticeNeat" }; let neat;
const loadNeat = () => (neat ||= new FontFace("PracticeNeat", `url(${new URL("../fonts/hand/neat.ttf", import.meta.url).href})`).load().then((f) => document.fonts.add(f)).catch((e) => { neat = null; throw e; }));
async function letters(kind, g) {
  const C = await import("./cert.js");
  if (kind === "four") {
    await loadNeat(); const ink = (c) => rings(C.glyph(NEAT, c, c)), xh = ends(ink("x"))[1], up = ends(ink("l"))[1], dn = ends(ink("p"))[0], k = g / xh, rest = [[dn, -g], [0, 0], [xh, g], [up, 2 * g]];
    return (word) => { let x = 0; const v = []; for (const c of word) {
      const r = ink(c), [a, b] = r.length ? ends(r) : [0, 1], low = a < -0.1 ? [[a, -g], [0, 0]] : [[a, 0]];
      const f = stretch(/[acemnorsuvwxz]/.test(c) ? [[a, 0], [b, g]] : /[bdfhkl]/.test(c) ? [...low, [xh, g], [b, 2 * g]] : /[gpqy]/.test(c) ? [...low, [b, g]] : /[it]/.test(c) ? [[a, 0], [xh, g], [up, 2 * g]] : c === "j" ? [...low, [xh, g], [up, 2 * g]] : /[A-Z0-9]/.test(c) ? [[a, 0], [b, 2 * g]] : rest);
      for (const p of r) v.push(p.map(([px, py]) => [(x + px) * k, f(py)])); x += C.wide(NEAT, c);
    } return { v, w: x * k }; };
  }
  await C.start(); await C.needHindi(false); const f = { id: "prac", w: 400, fam: "serif" }, ink = (t) => rings(C.glyph(f, t, t)), top = ends(ink("क"))[1], head = top - 0.03, k = g / head, up = max(...["कीं", "र्कैं", "कँ"].map((t) => ends(ink(t))[1])), dn = min(...["कू", "कृ", "ट्टू"].map((t) => ends(ink(t))[0]));
  const y = stretch([[dn, -min(g / 2, -dn * k)], [0, 0], [head, g], [up, g + min(g / 2, (up - head) * k)]]);
  return (word) => ({ v: ink(word).map((r) => r.map(([a, b]) => [a * k, y(b)])), w: C.wide(f, word) * k });
}
/** Rows of outlines, in mm from the start of the row and up from the line the letters stand on. */
async function trace(kind, g, text, room) {
  const t = text.normalize("NFC").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-").replace(/\u00a0|\t/g, " "), rows = []; if (!t.trim()) return rows;
  if (kind === "four" && /[^\x20-\x7e\r\n]/.test(t)) throw new UserError(/[\u0900-\u097f]/.test(t) ? "Four lines are for English letters. For Hindi words, choose Hindi lines above." : "Only English letters, numbers and simple signs can go on four lines.");
  if (kind === "hindi" && /[^\u0900-\u097f\u200c\u200d\s0-9.,?!'"()-]/.test(t)) throw new UserError(/[a-z]/i.test(t) ? "Hindi lines are for Hindi letters. For English words, choose Four lines above." : "Only Hindi letters, numbers and simple signs can go on Hindi lines.");
  const make = await letters(kind, g), gap = g * (kind === "four" ? 0.9 : 0.5);
  for (const l of t.split(/\r?\n/)) { let row = [], x = 0; for (const w of l.split(" ").filter(Boolean)) { const m = make(w); if (m.w > room) throw new UserError(`“${w}” is too long for one row at this size. Use a smaller size, or turn the paper sideways.`); if (x && x + m.w > room) { rows.push(row); row = []; x = 0; } row.push(...m.v.map((r) => r.map(([a, b]) => [a + x, b]))); x += m.w + gap; } if (x) rows.push(row); if (rows.length > 300) throw new UserError("That is too many words for one sheet."); }
  return rows;
}

/* ---------- Drawing ---------- */
/** k: canvas pixels in a millimetre. */
function draw(c, p, k) {
  c.width = round(p.W * k); c.height = round(p.H * k); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); g.scale(k, k);
  g.fillStyle = p.pale; g.beginPath(); for (const r of p.fills) { r.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); } g.fill("evenodd");
  g.strokeStyle = g.fillStyle = p.ink; g.lineCap = "square"; for (const [a, b, x, y, w] of p.lines) { g.lineWidth = w; g.beginPath(); g.moveTo(a, b); g.lineTo(x, y); g.stroke(); }
  if (p.dots) { const d = p.dots; g.beginPath(); for (let j = 0; j < d.ny; j++) for (let i = 0; i < d.nx; i++) { const x = d.x + i * d.g, y = d.y + j * d.g; g.moveTo(x + d.r, y); g.arc(x, y, d.r, 0, 7); } g.fill(); }
  for (const [t, x, y, z] of p.texts) { g.font = `${z}px Arial, 'Liberation Sans', Helvetica, sans-serif`; g.fillText(t, x, y); }
  if (p.check) { const { x, y, to } = p.check; g.lineCap = "butt"; g.lineWidth = 0.25; g.beginPath(); g.moveTo(x, y); g.lineTo(to, y); for (const v of [x, to]) { g.moveTo(v, y - 1.3); g.lineTo(v, y + 1.3); } g.stroke(); }
}
/** The PDF works in mm too: one scale at the top, then plain numbers. All sheets share one drawing, so a hundred weigh the same as one. */
async function makePdf(p, title, many) {
  const P = await L.lib(), doc = await P.PDFDocument.create(), x = doc.context, N = P.PDFName.of, Y = (y) => n4(p.H - y), col = (c) => rgbOf(c).map(n4).join(" "), o = [`q ${PT.toFixed(8)} 0 0 ${PT.toFixed(8)} 0 0 cm`], res = {};
  if (p.fills.length) o.push(`${col(p.pale)} rg`, ...p.fills.map((r) => r.map(([a, b], i) => `${+a.toFixed(3)} ${+(p.H - b).toFixed(3)} ${i ? "l" : "m"}`).join(" ") + " h"), "f*");
  o.push(`${col(p.ink)} RG ${col(p.ink)} rg 2 J`); let w; for (const [a, b, c, d, lw] of p.lines) { if (lw !== w) o.push(`${(w = lw)} w`); o.push(`${n4(a)} ${Y(b)} m ${n4(c)} ${Y(d)} l S`); }
  if (p.dots) { // one row of round dots, placed again and again
    const { x: X, y: T, nx, ny, g, r } = p.dots, q = r * 0.5523, one = (a) => [[a + r, 0, "m"], [a + r, q, a + q, r, a, r, "c"], [a - q, r, a - r, q, a - r, 0, "c"], [a - r, -q, a - q, -r, a, -r, "c"], [a + q, -r, a + r, -q, a + r, 0, "c"]].map((v) => v.map((n) => (typeof n === "number" ? n4(n) : n)).join(" ")).join(" ") + " h";
    res.XObject = { Row: x.register(x.flateStream(steps(nx, g, 0).map(one).join("\n") + "\nf", { Type: "XObject", Subtype: "Form", BBox: [-1, -1, n4((nx - 1) * g + 1), 1], Resources: {} })) }; for (let j = 0; j < ny; j++) o.push(`q 1 0 0 1 ${n4(X)} ${Y(T + j * g)} cm /Row Do Q`);
  }
  if (p.texts.length) { const f = await doc.embedFont(P.StandardFonts.Helvetica); res.Font = { F: f.ref }; for (const [t, a, b, z] of p.texts) o.push(`BT /F ${z} Tf ${n4(a)} ${Y(b)} Td ${f.encodeText(t)} Tj ET`); }
  if (p.check) { const { x: a, y, to } = p.check; o.push(`0 J 0.25 w ${n4(a)} ${Y(y)} m ${n4(to)} ${Y(y)} l S`, ...[a, to].map((v) => `${n4(v)} ${Y(y - 1.3)} m ${n4(v)} ${Y(y + 1.3)} l S`)); }
  o.push("Q"); const body = x.register(x.flateStream(o.join("\n"))), kit = x.register(x.obj(res));
  for (let i = 0; i < many; i++) { const pg = doc.addPage([p.W * PT, p.H * PT]); pg.node.set(N("Contents"), body); pg.node.set(N("Resources"), kit); }
  doc.setTitle(title); doc.setCreator("PDFBachat"); doc.catalog.set(N("ViewerPreferences"), x.obj({ PrintScaling: "None", PickTrayByPDFSize: true })); // asks the viewer not to shrink it
  return new Blob([await savePdf(doc)], { type: "application/pdf" });
}

/* ---------- The page ---------- */
async function mount(root) {
  const s = last(), wrong = new Map(); let sheet = null, trouble = "", near = false, text = "", how = "alt", many = 1, turn = 0, raf, url;
  const cv = el("canvas", { role: "img" }), tray = el("div.pp-tray", {}, cv), cap = el("p", { role: "status" }), weak = el("p.note.pp-weak", { hidden: true }, "Some printers miss lines this light. Print one sheet first, or choose Normal lines."), zoom = button("Look closer", () => { near = !near; zoom.textContent = near ? "See the whole sheet" : "Look closer"; tray.classList.toggle("near", near); for (const [k, v] of [["tabindex", "0"], ["role", "region"], ["aria-label", "The sheet, larger. Scroll to see all of it."]]) near ? tray.setAttribute(k, v) : tray.removeAttribute(k); show(); if (near) tray.scrollLeft = tray.scrollTop = 0; });
  const keep = () => { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch { /* not remembered */ } }, touch = () => { keep(); stale(); later(); }, stale = () => { res.hidden = true; m.done(); };

  /* Numbers: typed, or tapped */
  function number(id, label, a, b, tap, get, set, { unit = "mm", whole } = {}) {
    const inp = el("input", { type: "number", min: String(a), max: String(b), step: whole ? "1" : "0.5", inputmode: whole ? "numeric" : "decimal", value: String(get()), autocomplete: "off" }), bad = el("p.bad", { hidden: true, id: "pp-bad-" + id }), good = () => { wrong.delete(id); bad.hidden = true; inp.removeAttribute("aria-invalid"); inp.removeAttribute("aria-describedby"); };
    const row = field(label, inp, unit && `${a} to ${b} ${unit}`), taps = tap && choice(label + ", sizes to tap", tap.map((v) => [v, mm(v)]), get(), (v) => { inp.value = v; good(); set(v); touch(); });
    if (unit) { const i = el("div.pp-in"); inp.replaceWith(i); i.append(inp, el("span", {}, unit)); }
    inp.oninput = () => { const v = inp.value === "" ? NaN : +inp.value; if (!(v >= a && v <= b) || (whole && v % 1)) { bad.textContent = `${label}: type a ${whole ? "whole " : ""}number from ${a} to ${b}.`; wrong.set(id, bad.textContent); bad.hidden = false; inp.setAttribute("aria-invalid", "true"); inp.setAttribute("aria-describedby", bad.id); taps?.set(null, true); stale(); return later(); } good(); set(v); taps?.set(v, true); touch(); };
    return el("div.pp-num", {}, row, taps?.box, bad);
  }

  /* 1. The kind of paper */
  const kinds = Object.entries(KIND).map(([k, [name, pic]]) => { const b = el("button", { type: "button", onclick: () => pick(k) }), i = el("span", { "aria-hidden": "true", style: { lineHeight: 0 } }); i.innerHTML = `<svg viewBox="0 0 64 48">${pic}</svg>`; b.append(i, el("span", {}, name)); b.k = k; return b; });
  const row = el("div.pp-kinds", { role: "group", "aria-label": "Kind of paper" }, kinds), own = el("div");
  function pick(k) { s.kind = k; face(); touch(); }
  function face() {
    for (const b of kinds) b.setAttribute("aria-pressed", String(b.k === s.kind)); const on = kinds.find((b) => b.k === s.kind); if (row.scrollWidth > row.clientWidth) row.scrollLeft = on.offsetLeft - row.offsetLeft - (row.clientWidth - on.offsetWidth) / 2;
    for (const id of ["gap", "space"]) wrong.delete(id); const v = s[s.kind], dark = s.kind === "graph" && choice("A darker line every", EVERY, v.every, (n) => { v.every = n; touch(); });
    const four = s.kind === "four", twice = () => min(50, 2 * v.gap), flat = el("p.small", { role: "status" }), same = () => { flat.textContent = four && v.space === v.gap ? "The rows will look like one evenly ruled page." : ""; };
    // On four lines the space between rows stays twice the line space, until the person sets it otherwise.
    const change = (id) => (n) => { const follow = four && id === "gap" && v.space === twice(); v[id] = n; if (follow) { v.space = twice(); wrong.delete("space"); nums[1].querySelector("input").value = v.space; } same(); };
    const nums = KIND[s.kind][2].map(([id, label, a, b, , tap]) => number(id, label, a, b, tap, () => v[id], change(id))); same();
    put(own, (four || s.kind === "hindi") && words, ...nums, four && flat, dark && el("div.pp-num", {}, el("b", {}, "A darker line every"), dark.box));
    area.placeholder = s.kind === "hindi" ? "कमल\nनमक" : "cat\nThe sun is hot"; area.lang = s.kind === "hindi" ? "hi" : "en";
  }

  /* 2. Choices */
  const area = el("textarea", { rows: 3, spellcheck: false, oninput: () => { text = area.value; stale(); later(); } }), wordsBad = el("p.bad", { hidden: true, role: "alert" });
  const rowsOf = fields([{ id: "how", label: "Words on", type: "select", def: how, options: [["alt", "Every second row"], ["all", "Every row"], ["once", "Once, then empty rows"]] }], (v) => { how = v.how; stale(); later(); });
  const words = el("details.plus", { open: true }, el("summary", {}, "Words to trace"), field("Words", area, "Drawn pale, to write over. Each line starts a new row. They are not remembered."), wordsBad, rowsOf.box); words.querySelector(".fld").classList.add("ar");
  const opts = (o) => Object.entries(o).map(([k, v]) => [k, v[0]]), set = (v, id) => { s[id] = v[id]; touch(); };
  const main = fields([{ id: "ink", label: "Line colour", type: "select", def: s.ink, options: opts(INK) }, { id: "paper", label: "Paper size", type: "select", def: s.paper, options: opts(PAPER) }, { id: "side", label: "Direction", type: "select", def: s.side, options: [["up", "Upright"], ["wide", "Sideways"]] }, { id: "name", label: "Name and date line", type: "check", def: s.name }], set);
  const rest = fields([{ id: "weight", label: "Line strength", type: "select", def: s.weight, options: opts(WEIGHT) }, { id: "check", label: "5 cm line to check with a ruler", type: "check", def: s.check }], set);
  const need = el("div.pp-need", {}, el("h3", {}, "Start from a need"), el("div.tools", {}, NEED.map(([t, k, v]) => button(t, () => { Object.assign(s[k], v); pick(k); }))), el("p.small", {}, "These only set the choices below. Check the size your teacher asked for."));
  const left = el("div.pp-set", {}, need, own, main.box, number("many", "How many sheets", 1, 100, null, () => many, (v) => (many = v), { unit: "", whole: true }), el("details.plus", {}, el("summary", {}, "More ways to adjust"), rest.box, number("margin", "Empty edge", ...MARGIN, null, () => s.margin, (v) => (s.margin = v)), el("p.small", {}, "Many printers cannot print right up to the edge of the paper.")));
  const see = el("div.pp-see", {}, tray, el("div.pp-cap", {}, cap, zoom), weak);

  /* 3. Print or save */
  const m = meter(), res = el("div.plate.out", { hidden: true }), hint = "In the print window choose 100%, not Fit.", say = el("p.small", { role: "status" }, hint);
  const go = [button("Print the sheet", () => run(print), ""), button("Save as PDF", () => run(save), ".ghost")];
  root.append(el("div.plate.work.pp", {}, el("section.step", {}, el("h2", {}, "1. Kind of paper"), row), el("section.step", {}, el("h2", {}, "2. Your sheet"), el("div.pp-two", {}, see, left)), el("section.step.run", {}, el("p.acts", {}, go), say, m.box)), res);

  function later() { cancelAnimationFrame(raf); raf = requestAnimationFrame(() => fresher()); }
  /** Works the sheet out again. The last good one stays in view while something is wrong. */
  let ready = Promise.resolve();
  function fresher() { cancelAnimationFrame(raf); raf = 0; return (ready = work(++turn)); }
  async function work(me) {
    let p, bad = [...wrong.values()][0] || "", about = ""; const room = PAPER[s.paper][s.side === "wide" ? 2 : 1] - 2 * s.margin, wordy = (s.kind === "four" || s.kind === "hindi") && text.trim();
    try { let ws; if (wordy) try { ws = await trace(s.kind, s[s.kind].gap, text, room); } catch (e) { about = e instanceof UserError ? e.message : (console.error(e), "The letters did not load. Check your connection and try again."); } if (me !== turn) return; try { p = plan(s, ws, how); } catch (e) { if (!ws || !(e instanceof UserError)) throw e; about = e.message; p = plan(s); } } catch (e) { if (!(e instanceof UserError)) throw e; bad ||= e.message; }
    wordsBad.textContent = about; wordsBad.hidden = !about; trouble = bad || about; weak.hidden = s.weight !== "light"; cap.classList.toggle("bad", !!bad && !wrong.size);
    if (p) { sheet = p; cap.textContent = p.say; show(); } else if (!wrong.size) cap.textContent = bad;
  }
  function show() {
    if (!sheet || !tray.clientWidth) return; const st = getComputedStyle(tray), w = tray.clientWidth - 2 * parseFloat(st.paddingLeft), h = tray.clientHeight - 2 * parseFloat(st.paddingTop), k = near ? 96 / 25.4 : min(w / sheet.W, h / sheet.H); if (!(k > 0)) return;
    draw(cv, sheet, min(k * max(2, devicePixelRatio || 1), Math.sqrt(14e6 / (sheet.W * sheet.H)))); cv.style.width = sheet.W * k + "px"; cv.style.height = sheet.H * k + "px"; cv.setAttribute("aria-label", "Picture of the sheet. " + sheet.say);
  }
  async function run(what) {
    go.forEach((b) => (b.disabled = true)); m.done(); res.hidden = true; say.textContent = hint;
    try { await (raf ? fresher() : ready); if (trouble) throw new UserError(trouble); keep(); const g = s[s.kind].gap, name = KIND[s.kind][0]; await what(out(`${name.toLowerCase().replace(/ /g, "-")}-${/s$/.test(name) && s.kind !== "squares" ? "" : "paper-"}${g}mm-${s.paper}.pdf`, await makePdf(sheet, `${name}, ${mm(g)}`, many))); } catch (e) { say.textContent = ""; m.fail(e, false); }
    go.forEach((b) => (b.disabled = false));
  }
  function save(o) { download(o.blob, o.name); results(res, [o], { note: `${plural(many, "sheet")}. The download has started. When you print it, choose 100% or Actual size, not Fit.` }); }
  /** A computer can print the PDF from here. A phone cannot, so it gets the phone's own list, where Print often is, or the saved file. */
  async function print(o) {
    const phone = navigator.pdfViewerEnabled === false || /Android|iPhone|iPad/i.test(navigator.userAgent) || (navigator.maxTouchPoints > 1 && /Macintosh/.test(navigator.userAgent)), f = new File([o.blob], o.name, { type: "application/pdf" });
    if (phone && navigator.canShare?.({ files: [f] })) { say.textContent = "Choose Print in the list. If it is not there, press Save as PDF and print that file at 100%."; try { await navigator.share({ files: [f] }); return; } catch (e) { if (e.name === "AbortError") return; } }
    if (phone) { save(o); say.textContent = "This browser cannot print from here, so the PDF was saved. Open it and print at 100%."; return; }
    document.querySelector(".pp-print")?.remove(); URL.revokeObjectURL(url); url = URL.createObjectURL(o.blob); const fr = el("iframe.pp-print", { src: url, title: "Sheet to print", tabindex: "-1", style: { position: "fixed", right: 0, bottom: 0, width: "1px", height: "1px", border: 0, opacity: 0 } });
    say.textContent = "Choose 100%, not Fit. If no print window opens, press Save as PDF and print that file."; const no = () => { say.textContent = "This browser did not open its print window. Press Save as PDF and print that file at 100%."; };
    fr.onload = () => setTimeout(() => { try { fr.contentWindow.focus(); fr.contentWindow.print(); } catch { no(); } }, 300); document.body.append(fr);
  }

  busy(true); face(); await fresher(); let seen; new ResizeObserver(() => { cancelAnimationFrame(seen); seen = requestAnimationFrame(show); }).observe(tray);
}
export default { "practice-paper": { mount } };
