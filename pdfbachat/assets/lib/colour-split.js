// "Split colour and black pages": one file for the colour printer, one for the black one, and a slip that tells how to put the two stacks of paper together again.
// Printed on both sides, two pages share a sheet, so whole sheets move and never single pages. What counts as colour: colour-pages.js. Look: colour-split.css.
import { L, el, openLib, visualSize, drawLine, measure, out, stem } from "./core.js";
import { results, trackLate } from "./ui.js";
import { shell, button, choice, job, meter, put, tool } from "./kit.js";
import { carry, pruneFields, saveBare, SIZES } from "./ops-pages.js";
import { paperHere } from "./office-letters.js";
import { colourPages, KINDS } from "./colour-pages.js";
import { dayWay } from "./langs.js";

const num = (n) => n.toLocaleString(), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`;
const MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), dateWords = (d = new Date()) => dayWay === "en-US" ? `${MONTHS[d.getMonth()]} ${d.getDate()}, ${d.getFullYear()}` : `${d.getDate()} ${MONTHS[d.getMonth()]} ${d.getFullYear()}`;
const span = (a, b) => (a === b ? `page ${num(a + 1)}` : `pages ${num(a + 1)} ${b === a + 1 ? "and" : "to"} ${num(b + 1)}`);
const LONG = 15; // so many changes of stack make hand work of it

/** colour: for each page, whether it asks for the colour printer. Gives {sheets: [{pages, colour}], runs: [{colour, sheets, from, to}], in: for each page, whether it lies in the colour stack}. */
export function stacks(colour, both) {
  const sheets = [], runs = [], step = both ? 2 : 1;
  for (let i = 0; i < colour.length; i += step) { const pages = [i, i + 1].slice(0, step).filter((p) => p < colour.length); sheets.push({ pages, colour: pages.some((p) => colour[p]) }); }
  for (const s of sheets) { const r = runs.at(-1); if (r?.colour === s.colour) { r.sheets++; r.to = s.pages.at(-1); } else runs.push({ colour: s.colour, sheets: 1, from: s.pages[0], to: s.pages.at(-1) }); }
  return { sheets, runs, in: sheets.flatMap((s) => s.pages.map(() => s.colour)) };
}

/* ---------- The files ---------- */
/** The pages ix of a file, for printing. grey: those of them that are made grey. back: an empty page after the last one, as its back. */
async function stackFile(bytes, ix, grey, back, say) {
  const P = await L.lib(), src = await openLib(bytes), d = await P.PDFDocument.create({ updateMetadata: false }), at = new Map(), keep = ix.filter((i) => !grey.has(i)), g = ix.filter((i) => grey.has(i));
  (await carry(d, src, keep)).forEach((p, k) => at.set(keep[k], p));
  if (g.length) {
    const t = await P.PDFDocument.create({ updateMetadata: false }); for (const p of await carry(t, src, g)) t.addPage(p); pruneFields(t);
    const f = { name: "grey.pdf", bytes: await saveBare(t) }, r = await (await import("./ops-optimise.js")).default["grayscale-pdf"].run({ file: f, files: [f], opts: { how: "text" }, progress: say });
    const s = await openLib(new Uint8Array(await r.outs[0].blob.arrayBuffer())); (await carry(d, s, g.map((_, k) => k))).forEach((p, k) => at.set(g[k], p));
  }
  for (const i of ix) d.addPage(at.get(i)); pruneFields(d);
  if (back) { const l = d.getPage(d.getPageCount() - 1), b = l.getCropBox(), p = d.addPage([b.width, b.height]); p.setRotation(l.getRotation()); }
  return saveBare(d);
}
/** The steps of the slip, one line each: {t: [words, bold words, words ...], box}. The same two steps many times over are said once, and a long list says now and then how high the pile is. */
export function steps(st) {
  const R = st.runs, res = [], same = (a, b) => a && b && a.sheets === b.sheets && a.colour === b.colour, name = (r) => (r.colour ? "colour" : "black"), sheets = (r) => `${many(r.sheets, "sheet")} of `; let pile = 0, no = 0, last = 0;
  for (let i = 0; i < R.length;) {
    let n = 1; while (same(R[i], R[i + 2 * n]) && same(R[i + 1], R[i + 2 * n + 1])) n++;
    if (n > 3) { const e = R[i + 2 * n - 1]; res.push({ box: true, t: [`${num(++no)}. Take ${sheets(R[i])}`, name(R[i]), `, then ${sheets(R[i + 1])}`, name(R[i + 1]), "."] }, { t: ["", `Do this ${num(n)} times`, i + 2 * n === R.length ? ", until both stacks are used up." : `, up to page ${num(e.to + 1)}.`] }); pile += n * (R[i].sheets + R[i + 1].sheets); i += 2 * n; }
    else { const x = R[i++]; res.push({ box: true, t: [`${num(++no)}. Take ${sheets(x)}`, name(x), `, ${span(x.from, x.to)}`] }); pile += x.sheets; }
    if (no - last >= 10 && i < R.length - 2) { last = no; res.push({ t: [`Check: ${many(pile, "sheet")} so far, up to page ${num(R[i - 1].to + 1)}.`] }); }
  }
  return res;
}
/** The slip. st: from stacks(), o: {name, both, paper, files: {colour, black}, back: page number whose back is empty}. Black ink only. */
export async function slip(st, o) {
  const P = await L.lib(), d = await P.PDFDocument.create({ updateMetadata: false }), [W, H] = SIZES[o.paper === "letter" ? "Letter" : "A4"], M = 46, grey = "#444444", wide = (t, s) => measure(d, t, s);
  const fit = async (t, max, s) => { if ((await wide(t, s)) <= max) return t; const c = [...t]; let a = 0, b = c.length; const cut = (n) => c.slice(0, Math.ceil(n * 0.6)).join("") + "…" + c.slice(c.length - Math.floor(n * 0.4)).join(""); while (b - a > 1) { const m = (a + b) >> 1; if ((await wide(cut(m), s)) <= max) a = m; else b = m; } return cut(a); };
  const count = (c) => st.sheets.filter((s) => s.colour === c).length, rows = steps(st);
  // Measured letter by letter, as the PDF draws them: the width of a whole text counts pairs such as "Ta" closer together.
  const step = async (pg, t, max, x, y, size) => { const w = []; for (let k = 0; k < t.length; k++) { const s = { size, bold: k % 2 === 1 }; let sum = 0; for (const c of t[k]) sum += await wide(c, s); w.push(sum); } if (w.reduce((a, b) => a + b, 0) > max) return drawLine(d, pg, await fit(t.join(""), max, { size }), { x, y, size }); for (let k = 0; k < t.length; k++) { if (t[k]) await drawLine(d, pg, t[k], { x, y, size, bold: k % 2 === 1 }); x += w[k]; } };
  const gap = 22, foot = 78, headH = 202 + (o.back ? 15 : 0), lines = (y) => Math.floor((y - foot) / 15), cols = rows.length > lines(H - headH) ? 2 : 1, cw = (W - 2 * M - gap * (cols - 1)) / cols, seat = (y) => lines(y) * cols; let i = 0, n = 0, top = 0, total = 1; { let left = rows.length - seat(H - headH); while (left > 0) { left -= seat(H - 74); total++; } }
  while (i < rows.length) {
    const pg = d.addPage([W, H]); n++; const say = (t, y, s) => drawLine(d, pg, t, { x: M, y, ...s });
    if (n === 1) {
      await say("Put the pages together", H - 62, { size: 23, bold: true }); await say(await fit(o.name, W - 2 * M, { size: 13 }), H - 85, { size: 13 });
      await say(`${dateWords()}. Colour stack: ${many(count(true), "sheet")}. Black stack: ${many(count(false), "sheet")}. ${o.both ? "Both sides." : "One side."}`, H - 104, { size: 11, color: grey });
      await say(`Start with the ${st.runs[0].colour ? "colour" : "black"} stack.`, H - 130, { size: 14, bold: true });
      await say("Lay both stacks face up, first page on top.", H - 149, { size: 13 }); await say("Take from the top and put each part under the last one.", H - 166, { size: 13 });
      await say("Your pages may show other numbers, or none. Then count the sheets.", H - 184, { size: 10.5 }); if (o.back) await say(`The back of page ${num(o.back)} is empty.`, H - 199, { size: 10.5 });
      top = H - headH;
    } else { await say(await fit(`Put the pages together: ${o.name}`, W - 2 * M, { size: 11, bold: true }), H - 50, { size: 11, bold: true }); top = H - 74; }
    const here = Math.min(rows.length - i, seat(top)), per = Math.ceil(here / cols), lh = Math.min(cols === 2 ? 20 : 28, (top - foot) / per), sz = cols === 2 ? 10 : lh > 20 ? 13 : 11.5;
    for (let k = 0; k < here; k++, i++) { const x = M + Math.floor(k / per) * (cw + gap), y = top - ((k % per) + 1) * lh + lh * 0.3, b = Math.min(12, lh * 0.7); if (rows[i].box) pg.drawRectangle({ x, y: y - b * 0.18, width: b, height: b, borderWidth: 1, borderColor: P.rgb(0, 0, 0) }); await step(pg, rows[i].t, cw - b - 8, x + b + 8, y, sz); }
    if (i === rows.length) await say(`When both stacks are used up, the pile has ${many(st.sheets.length, "sheet")}.`, 54, { size: 11, bold: true });
    await say("Page numbers count from the first page of the file. This slip is for one copy.", 38, { size: 9, color: grey }); if (total > 1) { const t = `${n} of ${total}`; await drawLine(d, pg, t, { x: W - M - (await wide(t, { size: 9 })), y: 38, size: 9, color: grey }); }
  }
  return saveBare(d);
}

/* ---------- The page ---------- */
const DOT = { colour: `<circle cx="9" cy="8" r="5.500" fill="#00A3D9"/><circle cx="15" cy="8" r="5.500" fill="#E5267E"/><circle cx="12" cy="14.500" r="5.500" fill="#FFC400"/>`, black: `<circle cx="12" cy="11" r="8" fill="#111"/>` };
const dot = (k) => { const s = el("span.cs-dot", { "aria-hidden": "true" }); s.innerHTML = `<svg viewBox="0 0 24 22" width="24" height="22">${DOT[k]}</svg>`; return s; };
function mount(root) {
  let f = null, ps = [], ask = [], done = false, me = 0, both, urls = [], first = "a4", res;
  const m = meter({ stop: true }), out1 = el("div.plate.out", { hidden: true }), voice = el("span.vh", { role: "status" });
  const nC = el("b"), nB = el("b"), lC = el("span"), lB = el("span"), heads = el("div.cs-two", {}, el("div.cs-stack", {}, dot("colour"), nC, lC), el("div.cs-stack", {}, dot("black"), nB, lB));
  const sum = el("div"), askLittle = el("div.cs-ask", { hidden: true, role: "group" }), list = el("ol.cs-pages", { "aria-label": "Pages" });
  const how = choice("How is it printed?", [["one", "One side"], ["both", "Both sides"]], undefined, (v) => { both = v === "both"; warn.hidden = true; draw(); }), warn = el("p.bad", { hidden: true, role: "alert" }, "Choose one side or both sides first. It decides which pages stay together.");
  const howBox = el("div.cs-ask", {}, el("h3", {}, "How is it printed?"), how.box, warn);
  const paper = choice("Paper for the slip", [["a4", "A4"], ["letter", "Letter"]], paperHere()), all = el("input", { type: "checkbox", id: "cs-all" }), more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), el("p.cs-lab", {}, "Paper for the slip"), paper.box, el("div.fld.ck", {}, el("label", { for: "cs-all" }, "Make the whole black file grey", el("small", {}, "For scans on yellowish paper, or when the machine still counts colour pages in it.")), all));
  const side = el("div.cs-side", {}, heads, sum, askLittle, howBox, more), right = el("div", {}, el("p.cs-tip", {}, "Tap a page to put it in the other stack."), list), ans = el("section.step.cs", { hidden: true, "aria-label": "Stacks" }, voice, side, right);
  const go = button("Make the files", () => make(), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box);
  const sh = shell(root, { label: "Choose a PDF", onfile: (x) => open(x) }); sh.plate.append(ans, bar); root.append(out1);
  trackLate(out1, ans, () => [ask.join(), both, paper.value, all.checked].join("|"));

  async function open(x) {
    const my = ++me; f = x; ps = []; ask = []; done = false; both = undefined; how.set(undefined, true); all.checked = false; warn.hidden = out1.hidden = true; out1.replaceChildren(); urls.forEach((u) => URL.revokeObjectURL(u)); urls = []; put(list); put(sum); put(askLittle); askLittle.hidden = howBox.hidden = more.hidden = right.firstChild.hidden = true; voice.textContent = ""; ans.hidden = bar.hidden = false; go.hidden = true; paper.set(paperHere(), true); draw();
    const old = () => { if (my !== me) throw Object.assign(new Error("a newer file"), { old: true }); };
    const got = await job(m, null, async (say) => {
      say(0.02, "Opening the file"); const r = await colourPages(x.bytes, (i, n, p) => { old(); ps.push(p); ask.push(p.kind !== "black"); tile(i); count(); say((i + 1) / n, `Looking at page ${num(i + 1)} of ${num(n)}`); }, { thumb: 300 }); old();
      const s = visualSize((await openLib(x.bytes)).getPage(0)), near = (a, b) => Math.abs(Math.min(s.w, s.h) - a) < 6 && Math.abs(Math.max(s.w, s.h) - b) < 6; first = near(612, 792) ? "letter" : near(595.28, 841.89) ? "a4" : paperHere(); return r;
    }, { say: "Stopped. The pages were not all looked at.", acts: [button("Look again", () => open(x))] });
    if (my !== me) return; if (!got) { ans.hidden = true; return; } done = true; paper.set(first, true); right.firstChild.hidden = false; draw(true);
  }
  const state = () => stacks(ask, !!both);
  function count(st) { const c = st ? st.in.filter(Boolean).length : ask.filter(Boolean).length; nC.textContent = num(c); nB.textContent = num(ask.length - c); const s = (k) => (st && both ? many(st.sheets.filter((x) => x.colour === k).length, "sheet") : ""); put(lC, "colour", s(true) && el("small", {}, s(true))); put(lB, "black", s(false) && el("small", {}, s(false))); }
  function tile(i) {
    const p = ps[i]; let u; if (p.pic) urls.push((u = URL.createObjectURL(p.pic)));
    list.append(el("li", {}, el("button.cs-p", { type: "button", onclick: () => move(i) }, el("span.cs-pic", {}, u ? el("img", { src: u, alt: "", loading: "lazy", width: String(p.w), height: String(p.h) }) : "No picture"), el("span.cs-n", {}, num(i + 1)), el("span.cs-w", {}, dot(p.kind === "black" ? "black" : "colour"), el("b", {}, KINDS[p.kind])))));
  }
  /** say: read the new numbers out */
  function draw(say) {
    const st = state(), two = st.runs.length > 1; count(done ? st : null); if (!done) return; const n = ps.length;
    [...list.children].forEach((li, i) => {
      const c = st.in[i], mate = both ? st.sheets[i >> 1].pages.find((p) => p !== i) : undefined, word = !c ? "Black" : ask[i] ? (ps[i].kind === "little" ? "Little colour" : "Colour") : `With page ${num(mate + 1)}`, b = li.firstChild; li.className = c ? "cs-c" : "cs-b";
      put(b.lastChild, dot(c ? "colour" : "black"), el("b", {}, word)); b.setAttribute("aria-label", `Page ${num(i + 1)}: ${word}. In the ${c ? "colour" : "black"} stack. Move ${mate == null ? "it" : `it and page ${num(mate + 1)}`} to the ${c ? "black" : "colour"} stack`); b.title = `Move to the ${c ? "black" : "colour"} stack`;
    });
    const little = ps.map((p, i) => i).filter((i) => ps[i].kind === "little"), yes = little.length && little.every((i) => !ask[i]), no = little.length && little.every((i) => ask[i]);
    askLittle.hidden = !little.length; if (little.length) { if (!askLittle.ch) { askLittle.ch = choice("Print them black?", [["yes", "Yes"], ["no", "No, keep the colour"]], undefined, (v) => { askLittle.said = true; ps.forEach((p, i) => { if (p.kind === "little") ask[i] = v === "no"; }); draw(true); }); askLittle.append(el("h3"), askLittle.ch.box); } if (!askLittle.contains(askLittle.ch.box)) { askLittle.said = false; put(askLittle, el("h3"), askLittle.ch.box); } askLittle.firstChild.textContent = `${many(little.length, "page")} ${little.length === 1 ? "has" : "have"} very little colour. Print ${little.length === 1 ? "it" : "them"} black?`; askLittle.ch.set(askLittle.said ? (yes ? "yes" : no ? "no" : undefined) : undefined, true); }
    const none = ps.every((p) => p.kind === "black"), greys = greyOf(st), pair = both ? st.sheets.find((s) => s.colour && s.pages.length === 2 && s.pages.some((p) => !ask[p])) : null, scan = ps.some((p) => p.scan), bad = ps.flatMap((p, i) => (p.failed ? [i] : [])), held = st.in.filter((c, i) => c && !ask[i]).length;
    const why = two ? "" : n === 1 ? "The file has only one page, so there is nothing to split." : none && !ask.some(Boolean) ? "No colour was found. The file can be printed as it is." : st.runs[0]?.colour ? (both && held ? "On both sides, every sheet has colour. The file can be printed as it is." : ask.every(Boolean) && ps.every((p) => p.kind !== "black") ? "Every page has colour. The file can be printed as it is." : "All pages are in the colour stack, so there is nothing to split.") : "All pages are in the black stack, so there is nothing to split.";
    put(sum, why && el("p.note", {}, el("b", {}, why), !st.runs[0]?.colour && greys.size > 0 && [" ", tool("grayscale-pdf", "Make the file grey")]), pair && el("p", {}, (() => { const [a, b] = pair.pages, x = ask[a] ? [b, a] : [a, b]; return `Page ${num(x[0] + 1)} goes with page ${num(x[1] + 1)}, on ${x[0] > x[1] ? "the back" : "the front"}.${held > 1 ? ` In all, ${num(held)} black pages stay with a colour page.` : ""}`; })()),
      two && greys.size > 0 && el("p", {}, `${many(greys.size, "page")} in the black stack ${greys.size === 1 ? "has" : "have"} colour. ${greys.size === 1 ? "It is" : "They are"} made grey in the black file.`),
      two && (both != null || st.runs.length > LONG) && el("p" + (st.runs.length > LONG ? ".note" : ""), {}, st.runs.length > LONG ? el("b", {}, `The stacks change ${num(st.runs.length - 1)} times. Putting them together by hand takes long.`) : `The stacks change ${st.runs.length === 2 ? "once" : num(st.runs.length - 1) + " times"}.`),
      scan && el("p.note", {}, "Scans can be judged wrongly. Look at the pages."), bad.length > 0 && el("p.note", {}, `${bad.length === 1 ? `Page ${num(bad[0] + 1)}` : many(bad.length, "page")} could not be drawn, so ${bad.length === 1 ? "it is" : "they are"} in the colour stack.`), el("p.small", {}, "This looks at the colours on the page. The machine that prints it may count another way."));
    howBox.hidden = n === 1 || (none && !ask.some(Boolean)); more.hidden = go.hidden = !two; bar.hidden = !two; if (say) voice.textContent = why || `${num(st.in.filter(Boolean).length)} colour, ${num(st.in.filter((x) => !x).length)} black.`; out1.late?.();
  }
  const greyOf = (st) => new Set(ps.flatMap((p, i) => (!st.in[i] && p.kind !== "black" ? [i] : [])));
  function move(i) {
    if (!done) return; const st = state(), was = st.in[i], l = both ? st.sheets[i >> 1].pages : [i]; if (was) l.forEach((p) => (ask[p] = false)); else ask[i] = true; draw();
    const s = state(); voice.textContent = `${l.length > 1 ? `Pages ${num(l[0] + 1)} and ${num(l[1] + 1)} are` : `Page ${num(i + 1)} is`} now in the ${was ? "black" : "colour"} stack. ${num(s.in.filter(Boolean).length)} colour, ${num(s.in.filter((x) => !x).length)} black.`;
  }
  async function make() {
    if (both == null) { warn.hidden = false; const b = how.box.querySelector("button"); howBox.scrollIntoView({ block: "center" }); b.focus({ preventScroll: true }); return; }
    const my = me, x = f, st = state(), two = both, o = { all: all.checked, paper: paper.value }, sig = out1.sig(), pick = (c) => st.in.flatMap((v, i) => (v === c ? [i] : [])), n = ps.length, lone = two && n % 2 === 1, base = stem(x.name), C = pick(true), B = pick(false), greys = o.all ? new Set(B) : greyOf(st); out1.hidden = true;
    res = await job(m, go, async (say) => {
      say(0.05, "Making the colour file"); const c = await stackFile(x.bytes, C, new Set(), lone && st.in[n - 1]); say(0.3, "Making the black file"); const b = await stackFile(x.bytes, B, greys, lone && !st.in[n - 1], (p) => say(0.3 + p * 0.5, "Making pages grey"));
      say(0.9, "Writing the slip"); return [c, b, await slip(st, { name: x.name, both: two, paper: o.paper, back: lone && n })];
    }); if (!res || my !== me) return; const [c, b, s] = res, sh = (v) => many(st.sheets.filter((q) => q.colour === v).length, "sheet"); out1.used = sig;
    results(out1, [out(`${base}-colour.pdf`, c, { note: `${many(C.length, "page")}, ${sh(true)}` }), out(`${base}-black.pdf`, b, { note: `${many(B.length, "page")}, ${sh(false)}` }), out(`${base}-put-together.pdf`, s, { note: "the slip" })], { did: "Split colour and black pages", zip: `${base}-parts`,
      note: [`Print the first two on ${two ? "both sides" : "one side"}. The slip tells how to put the stacks together.`, greys.size && `${many(greys.size, "page")} in the black file ${greys.size === 1 ? "was" : "were"} made grey.`, lone && `The ${st.in[n - 1] ? "colour" : "black"} file has an empty page at the end, as the back of page ${num(n)}.`].filter(Boolean).join(" ") });
  }
  addEventListener("pagehide", () => urls.forEach((u) => URL.revokeObjectURL(u)), { once: true });
  return sh.dz;
}
export default { "split-colour-pages": { mount } };
