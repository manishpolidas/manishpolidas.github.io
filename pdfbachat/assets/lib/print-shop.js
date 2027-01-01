// Ready for the print shop: how many sheets, which pages have another size, and one copy in which every page fits the paper. Look: print-shop.css.
// plan() is the only place that counts. The number on the screen, the note for the shop and the saved file all come from it.
import { L, el, openLib, openJs, savePdf, render, visualSize, drawLine, measure, drawn, canvasOf, stem, size, out, uid, tick, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, toast, dialog, trackLate, asWords } from "./ui.js";
import { button, choice, copy, job, tool as link } from "./kit.js";
import { SIZES, MM, asForms, put, isBlank, marginsOf } from "./ops-pages.js";
import { paper as nameOf, pageWords } from "./facts.js";
import { paperHere } from "./office-letters.js";
import opt from "./ops-optimise.js";
import { colourOf } from "./colour-pages.js";
import { stopping } from "./stop.js";
import { printCost } from "./print-cost.js";

const KEY = "pb-print-shop", PAPER = { a4: ["A4", SIZES.A4], letter: ["Letter", SIZES.Letter] }, SOFT = 150, EDGE = 5, GAP = 4 * MM;
const num = (n) => n.toLocaleString(), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`, cap = (s) => s[0].toUpperCase() + s.slice(1), pct = (s) => `${num(Math.round(s * 100))} percent`;
const kept = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };

/* ---------- Counting ---------- */
/** How one page lies on the paper: s scale, wide, W and H of the paper the way round the page is seen. */
function lay(p, o) {
  const [W0, H0] = PAPER[o.paper][1], wide = p.w > p.h * 1.001, [W, H] = wide ? [H0, W0] : [W0, H0], full = Math.min(W / p.w, H / p.h), small = p.w * p.h < W * H * 0.49;
  let s = o.small === "keep" || (o.small === "auto" && small) ? Math.min(1, full) : full; const plain = s, E = (o.edge || 0) * MM;
  // Only what is printed has to stay clear of the edge, so a page with margins of its own keeps its size.
  if (E && p.m) for (const [half, at, room] of [[p.w, p.m.l, W], [p.w, p.m.r, W], [p.h, p.m.t, H], [p.h, p.m.b, H]]) if (at < 0.5) s = Math.min(s, (room / 2 - E) / (half * (0.5 - at)));
  if (s > plain * 0.997) s = plain;
  return { s, wide, W, H, near: s < plain };
}
/** docs, choices -> {sides: [{cells: [{d, p}], blank, note}], own: sheets of each file, one: sheets of one copy, all: sheets of all copies, pads} */
function plan(docs, o) {
  const sides = [], n = +o.n, two = o.sides === 2, own = new Map(); let pads = 0, open = null;
  const blank = () => { sides.push({ cells: [], blank: true }); pads++; };
  if (o.note) { sides.push({ cells: [], note: true }); if (two && docs.some((d) => d.pages.some((p) => !p.out))) blank(); }
  const lead = sides.length;
  for (const d of docs) {
    const l = d.pages.filter((p) => !p.out); if (!l.length) { own.set(d, 0); continue; }
    if (o.fresh) { open = null; if (two && sides.length % 2) blank(); }
    const from = sides.length; for (const p of l) { if (!open || open.cells.length === n) sides.push((open = { cells: [] })); open.cells.push({ d, p }); }
    own.set(d, o.fresh ? Math.ceil((sides.length - from) / (two ? 2 : 1)) : null);
  }
  const one = sides.length > lead ? Math.ceil(sides.length / (two ? 2 : 1)) : 0;
  return { sides, own, one, all: one * o.copies, pads, pages: sides.reduce((a, s) => a + s.cells.length, 0) };
}
/** The way round the sheets are read when more pages share one: {cols, rows, W, H, wide}. */
function grid(P, o) {
  const [w, h] = PAPER[o.paper][1], n = +o.n, l = P.sides.flatMap((s) => s.cells.map((c) => c.p.w / c.p.h)), avg = l.reduce((a, x) => a + x, 0) / (l.length || 1), M = Math.max(o.edge || 0, 3) * MM; let best;
  for (const [W, H] of [[w, h], [h, w]]) for (const [c, r] of n === 4 ? [[2, 2]] : [[1, 2], [2, 1]]) { const cw = (W - 2 * M - (c - 1) * GAP) / c, ch = (H - 2 * M - (r - 1) * GAP) / r, k = Math.min(cw / avg, ch); if (!best || k > best.k + 0.01) best = { k, W, H, c, r, cw, ch, M, wide: W > H }; }
  return best;
}
/** The words for the shop. */
function noteOf(P, o) {
  const at = (f) => P.sides.map((s, i) => (f(s) ? i + 1 : 0)).filter(Boolean), col = o.grey ? [] : at((s) => s.cells.some((c) => c.p.colour)), empty = at((s) => s.blank), full = P.sides.filter((s) => s.cells.length), two = o.sides === 2;
  const wide = +o.n > 1 ? grid(P, o).wide : full.length && full.every((s) => s.cells.every((c) => c.p.w > c.p.h * 1.001));
  return [[many(P.sides.length, "page"), PAPER[o.paper][0], two && P.sides.length > 1 ? "both sides" : "one side", o.copies === 1 ? `${many(P.one, "sheet")}${o.note ? " with this note" : ""}, 1 copy` : `${many(P.one, "sheet")} for each copy${o.note ? " with this note" : ""}, ${num(o.copies)} copies, ${many(P.all, "sheet")} in all`,
    !col.length ? "black and white" : col.length === full.length ? "in colour" : `colour on ${pageWords(col, 12)}, the rest black and white`].join(", ") + ".",
  +o.n > 1 && `${o.n} pages are already on each side.`, empty.length > 0 && `${cap(pageWords(empty, 12))} ${empty.length === 1 ? "is" : "are"} empty on purpose.`, two && P.sides.length > 1 && `Flip on the ${wide ? "short" : "long"} edge.`, "Print at 100 percent."].filter(Boolean).join(" ");
}

/* ---------- Looking at the pages ---------- */
/** Sizes only, so that the number of sheets is there at once. */
async function sizes(f) {
  const doc = await openLib(f.bytes), P = await L.lib(), N = P.PDFName.of; let fixed = 0;
  const pages = doc.getPages().map((p, i) => {
    const v = visualSize(p), u = doc.context.lookup(p.node.get(N("UserUnit")))?.asNumber?.() || 1, an = p.node.Annots()?.asArray() || [];
    for (const r of an) { const a = doc.context.lookup(r); if (a instanceof P.PDFDict && !/Link|Popup/.test(a.get(N("Subtype"))?.decodeText?.() || "Link")) fixed++; }
    return { i, u, w: v.w * u, h: v.h * u, m: null };
  });
  return { id: uid(), f, pages, fixed };
}
/** Name of each picture on a page -> how many pixels it has. */
async function dots(pg) { const { OPS: O } = await L.js(), ol = await pg.getOperatorList(), m = new Map(); ol.fnArray.forEach((f, i) => { const a = ol.argsArray[i]; if (f === O.paintImageXObject && a[1] && a[2]) m.set(a[0], a[1] * a[2]); }); return m; }
async function look(d, p, js, cv) {
  // The same measure as in "Split colour and black pages", so both pages give one number. Notes may be drawn in another way on a screen, so only then the page is drawn twice.
  const pg = await js.getPage(p.i + 1); let c = cv || el("canvas"); const k = await colourOf(pg, c); p.colour = k.kind !== "black"; p.little = k.kind === "little"; if (d.fixed) c = await render(pg, { width: 500, canvas: c }); p.empty = isBlank(c, "normal"); p.m = p.empty ? null : marginsOf(c);
  if (!p.empty) { const v = await drawn(pg), px = await dots(pg); let low = 0; for (const x of v.pics) { const a = (x.x2 - x.x) * (x.y2 - x.y), n = a > v.w * v.h_ * 0.04 ? px.get(x.obj) : 0; if (n) { const dpi = 72 * Math.sqrt(n / a) / p.u; if (!low || dpi < low) low = dpi; } } p.dpi = low; }
  p.pic = canvasOf(c, 110 * Math.min(1, c.width / c.height), 110 * Math.min(1, c.height / c.width)); p.pic.setAttribute("aria-hidden", "true"); p.seen = true; pg.cleanup(); return c;
}
/** A file that was set not to be printed needs the password that lifts this. A second, other password that opens it is that one, or the person has both. */
async function mayPrint(f) {
  if (!f.wasLocked) return true; const raw = new Uint8Array(await f.file.arrayBuffer()), tryIt = async (pw) => { const d = await openJs(raw.slice(), pw); try { return await d.getPermissions(); } finally { await d.loadingTask.destroy(); } };
  const p = await tryIt(f.password); if (!p || [...p].includes(4)) return true;
  const i = el("input", { type: "password", autocomplete: "off", id: "ps-" + uid() }), bad = el("p.bad", { role: "alert", hidden: true });
  const test = async () => { const pw = i.value; let ok = false; if (pw && pw !== f.password) try { await tryIt(pw); ok = true; } catch (e) { if (e?.name !== "PasswordException") throw e; } if (ok) return true; bad.textContent = pw && pw === f.password ? "That one only opens the file." : "That password does not allow printing."; bad.hidden = false; i.focus(); i.select(); return false; };
  return !!(await dialog("This file was set not to be printed", el("div", {}, el("p", {}, "Whoever made ", el("bdi", {}, `“${f.name}”`), " did not allow printing. If you have the password that allows it, type it here. It is used on this device only."), el("label", { for: i.id }, "Password for printing"), i, bad), [{ label: "Allow printing", value: test }, { label: "Leave it out", ghost: true, value: () => null }]));
}

/* ---------- Making the copy ---------- */
async function make(docs, o, progress) {
  const P = plan(docs, o), lib = await L.lib(), d = await lib.PDFDocument.create({ updateMetadata: false }), [W, H] = PAPER[o.paper][1], says = [], forms = new Map();
  if (!P.pages) throw new UserError("Every page is left out. Put at least one page back.");
  for (const [k, x] of docs.entries()) {
    const l = x.pages.filter((p) => !p.out); if (!l.length) continue; progress(0.05 + (k / docs.length) * 0.6, `Laying ${x.f.name} on ${PAPER[o.paper][0]}`); await tick(); let bytes = x.f.bytes;
    if (x.fixed) try { const r = await opt["flatten-pdf"].run({ file: x.f, opts: { what: "all", links: false }, progress() {} }); bytes = new Uint8Array(await r.outs[0].blob.arrayBuffer()); } catch (e) { if (!(e instanceof UserError)) throw e; if (/store no look/.test(e.message)) says.push(`Some notes in “${x.f.name}” hold no picture of themselves, so they are not in the copy.`); }
    const fs = await asForms(d, await openLib(bytes), l.map((p) => p.i)); l.forEach((p, i) => forms.set(p, fs[i]));
  }
  const G = +o.n > 1 && grid(P, o), text = noteOf(P, o);
  /** Forms on a sheet of its own. A wide sheet is turned to the left, so every page of the file has the same size. */
  const paint = (wide, list) => {
    const turn = wide && o.turn, pg = d.addPage(wide && !turn ? [H, W] : [W, H]);
    for (const [f, s, x, y] of list) put(pg, f, turn ? [0, s, -s, 0, W - y, x] : [s, 0, 0, s, x, y]);
  };
  for (const [i, s] of P.sides.entries()) {
    if (s.note) await notePage(d, d.addPage([W, H]), text, docs, W, H); else if (s.blank) d.addPage([W, H]);
    else if (!G) { const p = s.cells[0].p, q = lay(p, o), w = p.w * q.s, h = p.h * q.s; paint(q.wide, [[forms.get(p), q.s * p.u, (q.W - w) / 2, (q.H - h) / 2]]); }
    else paint(G.wide, s.cells.map(({ p }, k) => { const c = k % G.c, r = Math.floor(k / G.c), z = Math.min(G.cw / p.w, G.ch / p.h, o.small === "keep" ? 1 : Infinity); return [forms.get(p), z * p.u, G.M + c * (G.cw + GAP) + (G.cw - p.w * z) / 2, G.H - G.M - (r + 1) * G.ch - r * GAP + (G.ch - p.h * z) / 2]; }));
    if (i % 25 === 0) { progress(0.65 + (i / P.sides.length) * 0.1, `Sheet ${num(i + 1)}`); await tick(); }
  }
  const good = docs.filter((x) => x.pages.some((p) => !p.out)), name = `${stem(good[0].f.name)}${good.length > 1 ? `-and-${good.length - 1}-more` : ""}-print.pdf`; d.setTitle(stem(name)); let bytes = await savePdf(d);
  if (o.grey) { const r = await opt["grayscale-pdf"].run({ file: { name, bytes }, opts: { how: "text" }, progress: (p, t) => progress(0.75 + p * 0.25, t) }); bytes = new Uint8Array(await r.outs[0].blob.arrayBuffer()); }
  if (docs.some((x) => x.fixed)) says.unshift("Filled boxes and notes are part of the pages now, so they print."); return { outs: [out(name, bytes)], says, text };
}
async function notePage(d, pg, text, docs, W, H) {
  const X = 22 * MM, room = W - 2 * X, st = { size: 24, bold: true }; let y = H - 40 * MM; await drawLine(d, pg, "For the print shop", { x: X, y, size: 14 }); y -= 44;
  let line = ""; const put1 = async () => { await drawLine(d, pg, line, { ...st, x: X, y }); y -= 36; line = ""; };
  for (const w of text.split(" ")) { const t = line ? `${line} ${w}` : w; if (line && (await measure(d, t, st)) > room) { await put1(); line = w; } else line = t; } await put1(); y -= 12;
  for (const x of docs.filter((x) => x.pages.some((p) => !p.out)).slice(0, 12)) { let t = x.f.name; const s = { size: 12 }; while (t.length > 8 && (await measure(d, t, s)) > room) t = t.slice(0, -5) + "…"; await drawLine(d, pg, t, { ...s, x: X, y }); y -= 20; }
}

/* ---------- The page ---------- */
const stack = (n) => { const k = Math.min(9, Math.max(1, n)), s = document.createElement("div"); s.innerHTML = `<svg viewBox="0 0 120 92" aria-hidden="true" fill="var(--face)" stroke="currentColor" stroke-width="2.500" stroke-linejoin="round">${Array.from({ length: k }, (_, i) => `<path d="M60 ${58 - i * 5}l52 15-52 17L8 ${73 - i * 5}z"/>`).join("")}</svg>`; const v = s.firstChild; v.setAttribute("class", "ps-stack"); return v; };
function mount(root) {
  let docs = [], run = 0, done = 0, looks = 0, working = false, asWas = null; // asWas: the choices for which "can go as it is" was said
  const was = kept(), o = { paper: PAPER[was.paper] ? was.paper : paperHere(), sides: was.sides === 1 ? 1 : 2, copies: 1 };
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify({ paper: o.paper, sides: o.sides })); } catch { /* not remembered */ } };
  const F = fields([
    { id: "n", label: "Pages on a side", type: "select", options: [["1", "1"], ["2", "2"], ["4", "4"]] },
    { id: "small", label: "Small pages", hint: "Cards and receipts under half a page keep their size, unless all are made larger.", type: "select", options: [["auto", "Larger, except cards"], ["larger", "Make all larger"], ["keep", "Keep the size"]] },
    { id: "edge", label: "White edge (mm)", hint: "Many printers cannot print up to the edge. Pages with enough white of their own keep their size.", type: "number", def: EDGE, min: 0, max: 30 },
    { id: "turn", label: "Turn wide pages", hint: "Then every page of the file stands upright.", type: "check", def: true }, { id: "grey", label: "All in black and white", type: "check" },
    { id: "fresh", label: "Each file starts on a new sheet", type: "check", def: true }, { id: "note", label: "Add the note for the shop as a first page", type: "check" },
  ], () => draw()), all = () => ({ ...F.val, edge: F.val.edge ?? 0, ...o });
  const dz = dropzone({ multi: true, label: "Choose PDFs", onfiles: add }); dz.others = () => docs.map((d) => d.f.file);
  const list = el("ol.files"), big = el("b"), sub = el("span"), hero = el("p.ps-hero", { role: "status" }, big, sub), pile = el("div"), found = el("ul.ps-found"), wait = el("p.small", { hidden: true }), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true });
  const sides = choice("Sides", [[1, "One side"], [2, "Both sides"]], o.sides, (v) => { o.sides = v; save(); draw(); }), paper = choice("Paper", [["a4", "A4"], ["letter", "Letter"]], o.paper, (v) => { o.paper = v; save(); draw(); });
  const cid = "ps-" + uid(), copies = el("input", { type: "number", id: cid, min: "1", max: "999", value: "1", inputmode: "numeric", oninput: () => { o.copies = Math.min(999, Math.max(1, Math.round(+copies.value) || 1)); draw(); }, onchange: () => { copies.value = o.copies; } });
  const less = el("button.ib", { type: "button", "aria-label": "One copy less", onclick: () => count(-1) }, "−"), more = el("button.ib", { type: "button", "aria-label": "One copy more", onclick: () => count(1) }, "+"), count = (d) => { o.copies = Math.min(999, Math.max(1, o.copies + d)); copies.value = o.copies; draw(); };
  const cost = printCost({ set: (id, v) => F.set(id, v), again: (ch) => plan(docs, { ...all(), ...ch }) });
  const row = (t, ...k) => el("div.ps-row", {}, el("b", {}, t), ...k);
  const right = el("section.step", {}, el("h2", {}, "Sheets"), el("div.ps-top", {}, pile, hero), row("Sides", sides.box), row("Paper", paper.box), el("div.ps-row", {}, el("label", { for: cid }, "Copies"), el("div.tools", {}, less, copies, more)), cost.box, el("details.plus", {}, el("summary", {}, "More ways to adjust"), F.box), el("p.small", {}, "For a folded booklet, or 6 pages and more on a sheet: ", link("booklet-pdf", "Print as a booklet"), ", ", link("n-up-pdf", "Several pages on one sheet"), "."));
  const left = el("section.step", {}, el("h2", {}, "What was found"), found, wait), two = el("div.ps-two", { hidden: true }, right, left), go = el("button.btn", { type: "button", disabled: true, onclick: start }, "Make the print copy");
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your files"), dz.box, list), two, el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  trackLate(res, two, () => asWords([all(), docs.map((d) => [d.id, d.pages.map((p) => !!p.out)])]));

  async function add(fs) {
    const no = []; for (const f of fs) { try { if (!(await mayPrint(f))) { no.push(f.name); continue; } docs.push(await sizes(f)); } catch (e) { console.warn(e); no.push(null); toast(`“${f.name}” could not be read.`); } }
    const shut = no.filter(Boolean); if (shut.length) { dz.err.textContent = `${shut.map((n) => `“${n}”`).join(", ")} ${shut.length === 1 ? "was" : "were"} left out, because printing is not allowed. Ask the person who made the file for a copy that may be printed.`; dz.err.hidden = false; }
    changed(); looking();
  }
  function changed() { res.hidden = true; two.hidden = !docs.length; busy(docs.length); draw(); }
  /** A page that could not be looked at counts as colour, so that it is never printed black unseen. */
  const strange = (p) => { p.seen = p.odd = true; p.colour ??= true; };
  /** Colour, empty pages and edges, page by page. A newer list of files stops an older look. */
  const looking = () => { looks++; lookAll(++run).finally(() => looks--); };
  async function lookAll(me) {
    const todo = docs.flatMap((d) => d.pages.filter((p) => !p.seen)), n = docs.reduce((a, d) => a + d.pages.length, 0); done = n - todo.length; let cv, again = false;
    for (const d of [...docs]) {
      if (d.pages.every((p) => p.seen)) continue; let js; try { js = await openJs(d.f.bytes); for (const p of d.pages) { if (me !== run) return; if (p.seen) continue; try { cv = await look(d, p, js, cv); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); strange(p); } done++; wait.hidden = false; wait.textContent = `Still looking: page ${num(done)} of ${num(n)}.`; if (n <= 40 || done % 20 === 0) draw(); } } catch (e) { if (e?.name === "Stopped") { again = true; break; } console.warn(e); for (const p of d.pages) if (!p.seen) strange(p); } finally { await js?.loadingTask.destroy(); }
    }
    if (again) { while (stopping()) await new Promise((r) => setTimeout(r, 100)); return me === run ? lookAll(me) : undefined; } // "Stop" ends the making of the copy, not the looking
    if (me === run) { wait.hidden = true; draw(); }
  }
  const leave = (d, ps, v = true) => { for (const p of ps) p.out = v; draw(); const t = `${cap(pageWords(ps.map((p) => p.i + 1)))} ${ps.length === 1 ? "is" : "are"} ${v ? "left out" : "back"}.`; toast(t, { label: "Undo", run: () => { for (const p of ps) p.out = !v; draw(); } }); found.tabIndex = -1; found.focus({ preventScroll: true }); };
  /** The file needs no copy: every page has the size, and nothing on this page changes it. */
  const asIs = () => { const x = all(), [w, h] = PAPER[x.paper][1], d = docs[0]; if (docs.length !== 1 || d.f.wasLocked || d.fixed || +x.n > 1 || x.grey || x.note || !d.pages.length) return false; const ws = d.pages.map((p) => p.w > p.h * 1.001); return d.pages.every((p) => { const q = lay(p, x); return p.seen && !p.odd && !p.out && !q.near && Math.abs(Math.min(p.w, p.h) - w) < 3 && Math.abs(Math.max(p.w, p.h) - h) < 3; }) && ws.every((v) => v === ws[0]); };

  function draw() {
    if (!docs.length) { go.disabled = true; list.replaceChildren(); return; }
    const x = all(), P = plan(docs, x), pn = PAPER[x.paper][0], some = docs.length > 1; if (asWas && asWas !== res.sig()) { res.hidden = true; asWas = null; } less.disabled = o.copies <= 1; more.disabled = o.copies >= 999;
    list.replaceChildren(...docs.map((d) => el("li", {}, el("span", {}, el("b", { dir: "auto" }, d.f.name), el("i", {}, [size(d.f.size), many(d.pages.length, "page"), some && P.own.get(d) != null && many(P.own.get(d), "sheet"), d.f.wasLocked && "opened with its password"].filter(Boolean).join(" · "))), el("button.ib", { type: "button", "aria-label": "Remove " + d.f.name, onclick: () => { docs = docs.filter((y) => y !== d); changed(); looking(); (list.querySelector(".ib") || dz.box.querySelector(".btn")).focus(); } }, "×"))));
    const text = many(P.all, "sheet"), last = o.sides === 2 && P.sides.length > 1 && P.sides.length % 2 && P.one, line = [`${pn}, printed on ${o.sides === 2 && P.sides.length > 1 ? "both sides" : "one side"}`, o.copies > 1 && `${many(P.one, "sheet")} for each of ${num(o.copies)} copies`, x.note && "with the note", last && "the last side is empty", P.pads > (x.note && o.sides === 2 ? 1 : 0) && "a side stays empty where a new file starts"].filter(Boolean).join(", ") + "."; if (big.textContent !== text) big.textContent = text; if (sub.textContent !== line) sub.textContent = line; pile.replaceChildren(stack(P.all)); cost.draw(P, x, { n: docs.reduce((a, d) => a + d.pages.length, 0), done: docs.reduce((a, d) => a + d.pages.filter((p) => p.seen).length, 0) });
    found.replaceChildren(...docs.flatMap((d) => findings(d, x, pn, some))); const free = docs.every((d) => d.pages.every((p) => p.seen)), same = free && asIs(); if (same) found.prepend(el("li.ps-ok", {}, el("b", {}, `✓ All pages are ${pn} already. Your file can go as it is.`)));
    go.disabled = working || !P.pages; go.textContent = same ? "Get the note for the shop" : "Make the print copy";
  }
  function findings(d, x, pn, some) {
    const l = d.pages.filter((p) => !p.out), [w, h] = PAPER[x.paper][1], of = () => (some ? [" of ", el("bdi", {}, d.f.name)] : []), nums = (ps) => pageWords(ps.map((p) => p.i + 1), 12), is = (ps, a, b) => (ps.length === 1 ? a : b), li = (kids, ...more) => el("li", {}, el("p", {}, kids), ...more), res = [];
    const fits = (p) => Math.abs(Math.min(p.w, p.h) - w) < 6 && Math.abs(Math.max(p.w, p.h) - h) < 6, odd = l.filter((p) => !fits(p)), at = (f) => l.filter(f), one = +x.n === 1;
    const how = (p) => { const s = lay(p, x).s; return Math.abs(s - 1) < 0.01 ? "same size" : `${s > 1 ? "larger" : "smaller"}, ${pct(s)}`; };
    res.push(li([el("b", {}, some ? el("bdi", {}, d.f.name) : many(l.length, "page")), some ? `: ${many(l.length, "page")}. ` : ". ", !odd.length ? (l.length ? `${is(l, "It is", "All are")} ${pn}.` : "All are left out.") : `${odd.length === l.length ? is(l, "It is", "None is") : num(odd.length) + is(odd, " is", " are")} ${odd.length === l.length && l.length > 1 ? "" : "not "}${pn}${l.length > 1 && odd.length < l.length ? `: ${nums(odd)}` : ""}.`],
      odd.length > 0 && el("ul.ps-odd", {}, odd.slice(0, 8).map((p) => el("li", {}, el("i", { style: { width: `${Math.min(112, (96 * p.w) / p.h)}px`, aspectRatio: `${p.w} / ${p.h}` } }, p.pic || ""), el("span", {}, el("b", {}, `Page ${num(p.i + 1)}`), el("small", {}, nameOf(p.w, p.h, o.paper === "letter" ? "in" : "mm")), one && el("small", {}, how(p)))))), odd.length > 8 && el("p.small", {}, `And ${num(odd.length - 8)} more of another size.`)));
    for (const p of odd.filter((p) => lay(p, x).s <= 0.5)) { if (!p.stay) res.push(li([`Page ${num(p.i + 1)}`, ...of(), ` is ${nameOf(p.w, p.h, o.paper === "letter" ? "in" : "mm")}. It gets very small on ${pn}.`], el("div.acts", {}, button("Leave it out", () => leave(d, [p])), button("Keep it in", () => { p.stay = true; draw(); found.tabIndex = -1; found.focus({ preventScroll: true }); })))); }
    const e = at((p) => p.empty); if (e.length) res.push(li([cap(nums(e)), ...of(), is(e, " is empty.", " are empty.")], el("div.acts", {}, button(is(e, "Leave it out", "Leave them out"), () => leave(d, e)))));
    const c = at((p) => p.colour && !p.odd), faint = c.filter((p) => p.little).length; if (c.length) res.push(li([el("b", {}, many(c.length, "page")), ...of(), el("b", {}, is(c, " has", " have"), " colour"), `: ${nums(c).replace(/^pages? /, "")}.`, faint > 0 && (faint === c.length ? is(c, " It is very little.", " In all of them it is very little.") : ` ${num(faint)} of them ${faint === 1 ? "has" : "have"} very little.`), x.grey ? is(c, " It becomes black and white.", " They become black and white.") : " Shops often ask more for this.", ...(!x.grey && c.length < l.length ? [" ", link("split-colour-pages", "Split them from the black pages"), "."] : [])]));
    const near = one ? at((p) => (x.edge ? lay(p, x).near : p.m && Math.min(p.m.l * p.w, p.m.r * p.w, p.m.t * p.h, p.m.b * p.h) * lay(p, x).s < EDGE * MM)) : []; if (near.length) res.push(li([cap(nums(near)), ...of(), ` ${is(near, "has", "have")} print closer than ${num(x.edge || EDGE)} mm to the edge. `, x.edge ? `${is(near, "It is", "They are")} made a little smaller, so that nothing is lost.` : "Some printers leave that part out."]));
    const wide = one && x.turn ? at((p) => p.w > p.h * 1.001) : []; if (wide.length) res.push(li([cap(nums(wide)), ...of(), is(wide, " is wide and is turned for printing.", " are wide and are turned for printing.")]));
    const soft = at((p) => p.dpi && p.dpi / (one ? lay(p, x).s : 1) < SOFT); if (soft.length) res.push(li([cap(nums(soft)), ...of(), is(soft, " has", " have"), " a picture that may print soft."]));
    if (d.fixed) res.push(li(["Filled boxes and notes", ...of(), " become part of the pages, so that they print."]));
    const odd2 = at((p) => p.odd); if (odd2.length) res.push(li([cap(nums(odd2)), ...of(), " could not be looked at closely", !x.grey && is(odd2, " and counts as colour", " and count as colour"), ". Check ", is(odd2, "it", "them"), " in the copy."]));
    const gone = d.pages.filter((p) => p.out); if (gone.length) res.push(li([cap(nums(gone)), ...of(), is(gone, " is left out.", " are left out.")], el("div.acts", {}, button(is(gone, "Put it back", "Put them back"), () => leave(d, gone, false)))));
    return res;
  }
  const shop = (text) => el("div.ps-note", {}, el("h3", {}, "Note for the shop"), el("p", {}, text), el("div.acts", {}, button("Copy the note", async () => toast((await copy(text)) ? "The note is copied." : "Copying did not work. Select the words and copy them."), ".ghost"), button("Show the note", () => large(text), ".ghost")), el("p.small", {}, "Ask the shop whether it needs anything else."));
  /** The note alone, dark on white, to hold up at the counter. */
  function large(text) { const d = el("dialog.ps-large", { "aria-label": "Note for the shop", onclose: () => d.remove() }, el("p", { tabindex: "-1", autofocus: true }, text), el("button.btn", { type: "button", onclick: () => d.close() }, "Close")); document.body.append(d); d.showModal(); }
  async function start() {
    if (working) return; working = true; res.hidden = true; asWas = null;
    await job(m, go, async (p) => {
      const n = docs.reduce((a, d) => a + d.pages.length, 0); while (looks && docs.some((d) => d.pages.some((q) => !q.seen))) { p(0.02 + (done / n) * 0.03, `Looking at page ${num(Math.min(n, done + 1))} of ${num(n)}`); await new Promise((r) => setTimeout(r, 120)); }
      const x = all(), pn = PAPER[x.paper][0], l = [...docs];
      if (asIs()) {
        m.done(); asWas = res.sig(); res.late = null; const h = el("b", { tabindex: "-1" }, "Your file can go as it is");
        res.replaceChildren(el("div.verdict", {}, h, el("span", {}, `All pages are ${pn} already`)), el("p", {}, "No new copy is needed. Give the shop your file ", el("bdi", {}, `“${l[0].f.name}”`), " and this note."), shop(noteOf(plan(l, x), x))); res.hidden = false;
        res.scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); return;
      }
      res.used = res.sig(); const r = await make(l, x, p), sc = +x.n > 1 ? [] : l.flatMap((d) => d.pages.filter((q) => !q.out).map((q) => ({ q, s: lay(q, x).s })).filter((y) => Math.abs(y.s - 1) >= 0.01));
      const say = [sc.length === 1 ? `Page ${num(sc[0].q.i + 1)} was made ${sc[0].s > 1 ? "larger" : "smaller"}, ${pct(sc[0].s)}.` : sc.length > 1 && `${many(sc.length, "page")} were made larger or smaller to fit. Nothing was cut off.`, ...r.says].filter(Boolean).join(" ");
      m.done(); results(res, r.outs, { note: say, html: shop(r.text), did: "Made ready for printing" });
    });
    working = false; draw();
  }
  return { take: dz.take };
}
export default { "print-shop": { mount } };
