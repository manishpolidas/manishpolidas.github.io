// "Why it is still big", in the result of Compress PDF: what takes the space, and what each next step would cost. Look: still-big.css.
// Every size shown was measured on a real copy. "About" means it was tried on up to three pages. ops-optimise.js does the counting and the squeezing.
import { el, L, size as kb, openLib, openJs, savePdf, render, pages, plural, uid, UserError } from "./core.js";
import { meter, handTo, toast, pickPages, room } from "./ui.js";
import tools, { dec, spaceOf, smaller, raster, greyCanvas, colourful, LEVEL, FLAT, SOFT } from "./ops-optimise.js";
import split, { part, keepPages } from "./ops-pages.js";
import { sealed } from "./zip-acts.js";
import { Stopped } from "./stop.js";

const HUGE = 5e7, BLUR = SOFT, base = () => document.documentElement.dataset.base, btn = (label, run, cls = ".ghost") => el("button.btn" + cls, { type: "button", onclick: run }, label);
const listed = (l) => (l.length < 2 ? String(l[0]) : `${l.slice(0, -1).join(", ")} and ${l.at(-1)}`), onPages = (ix) => `${ix.length === 1 ? "page" : "pages"} ${listed(ix.map((i) => i + 1))}`, cap = (s) => s[0].toUpperCase() + s.slice(1);
const NAME = { "Page content": "Text and drawing", "Hidden details (metadata)": "Hidden details", Attachments: "Attached files", "Unused leftovers": "Leftovers", "Structure and the rest": "The rest" };
/** Sizes read like the line above them: in the units of the limit when it was missed, else as everywhere on this site. */
const said = (d) => { const { want, got } = d.r.fact; return want && got > want ? dec : (n) => kb(Math.round(n)); };
const run = (id, bytes, name, opts, progress) => tools[id].run({ file: { bytes, name }, opts, progress }), bytesOf = async (x) => new Uint8Array(await x.blob.arrayBuffer());
/** At most three pages that hold half of the file or more, when most pages hold little. */
function heavy(load, total) {
  const l = load.map((n, i) => ({ n, i })).sort((a, b) => b.n - a.n), mid = l[l.length >> 1]?.n || 0; let sum = 0;
  for (let k = 1; k <= 3 && k * 3 <= l.length; k++) { sum += l[k - 1].n; if (l[k - 1].n < mid * 4) return null; if (sum > total * 0.5) return l.slice(0, k).map((x) => x.i).sort((a, b) => a - b); }
  return null;
}
/** The largest cause only, in one sentence. */
function cause({ cat, files, load }, total, whole, fmt) {
  const n = load.length, [k, v] = Object.entries(cat).sort((a, b) => b[1] - a[1])[0], pct = (x) => `${Math.min(99, Math.round((x / total) * 100)).toLocaleString()}%`, hv = heavy(load, total);
  if (k === "Attachments") return files.length === 1 ? ["Something is attached inside: ", el("bdi", {}, files[0].name), `, ${fmt(files[0].n)}.`] : [`${plural(files.length || 2, "file")} are attached inside, ${fmt(v)} together.`];
  if (hv) return [hv.length === 1 ? `One page holds most of it: ${onPages(hv)}.` : `${["", "", "Two", "Three"][hv.length]} pages hold most of it: ${listed(hv.map((i) => `page ${i + 1}`))}.`];
  if (total / n < 8000) return [`There is little left to take out. It is already small for ${plural(n, "page")}.`];
  if (k === "Fonts") return [`Fonts take ${pct(v)} of the ${whole}. This page cannot make them smaller.`];
  return [`${NAME[k] || k} ${k.startsWith("Structure") ? "takes" : "take"} ${pct(v)} of the ${whole}.`];
}

/* ---------- The same small text before and after ---------- */
/** Where the finest dark-on-light detail is that differs between two pictures of a page: small print, wherever it lies. */
function finest(a, b, w, h) {
  const px = (c) => c.getContext("2d").getImageData(0, 0, a.width, a.height).data, A = px(a), B = px(b), W = a.width, H = a.height, g = (d, i) => (d[i] * 77 + d[i + 1] * 150 + d[i + 2] * 29) >> 8, stepX = Math.max(8, w >> 2), stepY = Math.max(8, h >> 2), cols = Math.ceil(W / stepX), rows = Math.ceil(H / stepY), turn = new Float64Array(cols * rows), off = new Float64Array(cols * rows), light = new Float64Array(cols * rows);
  for (let y = 0; y < H; y++) for (let x = 2; x < W; x++) { const i = (y * W + x) * 4, k = ((y / stepY) | 0) * cols + ((x / stepX) | 0), v = g(A, i); if (Math.abs(v - g(A, i - 8)) > 70) turn[k]++; if (v > 190) light[k]++; off[k] += Math.abs(A[i] - B[i]) + Math.abs(A[i + 1] - B[i + 1]) + Math.abs(A[i + 2] - B[i + 2]); }
  let best = { s: -1, x: 0, y: 0 }; const nx = Math.max(1, Math.round(w / stepX)), ny = Math.max(1, Math.round(h / stepY));
  for (let r = 0; r <= Math.max(0, rows - ny); r++) for (let c = 0; c <= Math.max(0, cols - nx); c++) { let t = 0, o = 0, l = 0; for (let j = r; j < Math.min(rows, r + ny); j++) for (let i = c; i < Math.min(cols, c + nx); i++) { const k = j * cols + i; t += turn[k]; o += off[k]; l += light[k]; } const s = t * (l > w * h * 0.45 ? 1 : 0.2) * (o > w * h * 5 ? 1 : 1e-4); if (s > best.s) best = { s, x: c * stepX, y: r * stepY }; }
  return { s: best.s, x: Math.min(best.x, Math.max(0, W - w)), y: Math.min(best.y, Math.max(0, H - h)) };
}
/** Two cut-outs at the size they have on paper. kept: which old page each new page is. load: weight of the old pages. */
async function cuts(before, after, kept, load) {
  const a = await openJs(before), b = await openJs(after), WPT = 188, HPT = 63;
  try {
    const l = [...Array(b.numPages).keys()].sort((x, y) => (load[kept ? kept[y] : y] || 0) - (load[kept ? kept[x] : x] || 0)).slice(0, 3); let top = null;
    for (const i of l) { const p = await a.getPage((kept ? kept[i] : i) + 1), q = await b.getPage(i + 1), k = 100 / 72, v = p.getViewport({ scale: 1 }), A = await render(p, { scale: k }), B = await render(q, { scale: k }), z = A.width / v.width, same = el("canvas"); same.width = A.width; same.height = A.height; same.getContext("2d").drawImage(B, 0, 0, A.width, A.height); const f = finest(A, same, Math.min(A.width, Math.round(WPT * z)), Math.min(A.height, Math.round(HPT * z))); if (!top || f.s > top.s) top = { ...f, x: f.x / z, y: f.y / z, p, q, i, v }; A.width = B.width = same.width = 0; }
    const { p, q, v } = top, w = Math.min(WPT, v.width), h = Math.min(HPT, v.height), n = (kept ? kept[top.i] : top.i) + 1;
    const one = async (pg, name) => { const c = await render(pg, { scale: (96 / 72) * 2 }), z = c.width / v.width, o = el("canvas", { role: "img", "aria-label": `${name}: a small part of page ${n}` }); o.width = Math.round(w * z); o.height = Math.round(h * z); o.getContext("2d").drawImage(c, -top.x * z, -top.y * z); o.style.width = `${(w * 96) / 72}px`; c.width = 0; return el("figure", {}, el("figcaption", {}, name), o); };
    return el("div.sb-cut", {}, await one(p, "Before"), await one(q, "After"), el("p.small", {}, `A small part of page ${n}, about as large as on paper.`));
  } finally { await a.loadingTask.destroy(); await b.loadingTask.destroy(); }
}

/* ---------- What can be done ---------- */
/** The ways that help this file, the smallest loss first: [{title, cost, size, under, label, go(progress), pages}]. say(text) also ends the work when the result is gone. */
async function ways(d, now, say) {
  now = await plainer(now); const { file, r, opts } = d, fmt = said(d), { want, how } = r.fact, src = await plainer(file.bytes), n = file.pages || (await openLib(src)).getPageCount(), rows = [], S = await spaceOf(await openLib(src), src.length), R = await spaceOf(await openLib(now), now.length), under = (x) => !!want && x <= want, p = (t) => (x, u) => say(x, u ? `${t}: ${u}` : t);
  /** The new file, squeezed again with the choices of this page. */
  const again = async (bytes, progress, o = opts) => { const x = await run("compress-pdf", bytes, file.name, o, progress); return { bytes, r: x, same: !x.fact.how }; };
  /** change(bytes) takes something out and leaves the pages alone. First on the file as it came, so that nothing is lost if that is enough, else on the small copy. */
  const lighter = async (change) => {
    const from = await change(src), whole = want ? (await smaller(from)).bytes : null; if (whole && under(whole.length)) return { size: whole.length, make: async () => ({ bytes: from, r: made(whole, null), same: true }) };
    const low = await change(now); if (under(low.length)) return { size: 0, make: async (pr) => again(from, pr) };
    return { size: low.length, make: async () => ({ bytes: from, r: made(low, how), same: true }) };
  };
  const made = (b, h) => ({ outs: [{ ...r.outs[0], blob: new Blob([b], { type: "application/pdf" }), note: "", said: want && b.length > want ? dec(b.length, true) : null }], note: "", fact: { ...r.fact, got: b.length, how: h } });
  const gives = (x) => (x ? `Gives ${fmt(x, true)}.` : ""), helps = (x) => !x || x < now.length * 0.97;

  const names = S.files.length ? S.files : R.files; if (names.length || S.cat.Attachments > 500) {
    say(0.05, "Trying it without the attached file"); const x = await lighter(async (b) => bytesOf((await run("sanitize-pdf", b, file.name, { files: true })).outs[0])), k = names.length || 1;
    if (helps(x.size)) rows.push({ title: k === 1 ? "Take out the attached file" : `Take out ${plural(k, "attached file")}`, cost: `The attached ${k === 1 ? "file is" : "files are"} gone from the copy. The pages stay the same.`, size: gives(x.size), under: !x.size || under(x.size), label: k === 1 ? "Take it out" : "Take them out", done: `${k === 1 ? "The attached file is" : `${plural(k, "attached file")} are`} not in this copy.`, go: x.make });
  }
  if (want && n > 1) {
    const cut = async (b, pr) => { const o = (await split["split-pdf"].run({ file: { bytes: b, name: file.name }, opts: { mode: "size", mb: want / 1048576 }, progress: pr })).outs; return o.length > 1 && o.every((x) => x.blob.size <= want) && o; }, lost = names.length ? ` The attached ${names.length === 1 ? "file is" : "files are"} not in them.` : "", row = (o, cost) => ({ title: o ? `Cut it in ${plural(o.length, "file")}` : "Cut it in parts", cost: o ? `${cost} You send ${plural(o.length, "file")}.` : cost, size: o ? `Each is ${r.fact.label} or less.` : "", under: !!o, label: "Split it", parts: true });
    if (src.length > 2e7 || n > 400) rows.push({ ...row(null, "The pages stay the same. You send several files."), go: async (pr) => { const o = await cut(src, pr); if (!o) throw new UserError("One page alone is over the limit, so cutting does not help."); return o; } });
    else for (const [get, cost] of [[async () => (await smaller(src)).bytes, lost ? `The pages stay the same.${lost}` : "Nothing is lost."], [async () => (await smaller(src, LEVEL.balanced, p("Trying parts"))).bytes, `Text stays sharp, pictures get ${LEVEL.balanced.dpi} dpi.${lost}`], [async () => now, `The pages look like this copy.${lost}`]]) {
      say(0.2, "Trying parts"); const o = await cut(await get(), p("Trying parts")); if (o && o.length <= 12) { rows.push({ ...row(o, cost), many: o.length > 5, go: async () => o }); break; }
    }
  }
  const hv = heavy(S.load, src.length) || heavy(R.load, now.length); if (hv) {
    say(0.4, "Trying it without the heavy pages"); const without = (drop) => lighter(async (b) => { const x = await openLib(b), gone = new Set(drop); keepPages(x, [...Array(n).keys()].filter((i) => !gone.has(i))); return savePdf(x); }), x = await without(hv);
    if (helps(x.size)) rows.push({ title: hv.length === 1 ? "Leave out the heavy page" : "Leave out the heavy pages", cost: `${cap(onPages(hv))} ${hv.length === 1 ? "is" : "are"} not in the copy.`, size: gives(x.size), under: !x.size || under(x.size), label: "Choose pages", heavy: hv, n, go: async (pr, drop) => { const l = drop.join() === hv.join() ? x : await without(drop), v = await l.make(pr), gone = new Set(drop); return { ...v, kept: [...Array(n).keys()].filter((i) => !gone.has(i)), done: `${cap(onPages(drop))} ${drop.length === 1 ? "is" : "are"} not in this copy.` }; } });
  }
  // Two ways that change the look are tried on up to three pages, with the step this file went through.
  const ix = [...new Set([0, n >> 1, n - 1])], some = n > 3 ? await savePdf(await part(await openLib(src), ix)) : src, at = async (b, h = how) => (h?.flat ? await savePdf(await raster(b, h)) : (await smaller(b, h)).bytes).length, tried = `Tried on ${onPages(ix)}. The other pages may differ, so the whole file can come out larger or smaller.`;
  const guess = async (get) => { const a = await at(some), b = await get(); return { size: n > 3 ? (b / a) * now.length : b, exact: n <= 3 }; }, tell = (g) => (g.exact ? gives(g.size) : `About ${fmt(g.size)}.`);
  say(0.6, "Trying black and white"); const js = await openJs(some); let col = false; try { for (let i = 1; i <= js.numPages && !col; i++) { const c = await render(await js.getPage(i), { width: 400 }); col = colourful(c); c.width = 0; } } finally { await js.loadingTask.destroy(); }
  const grey = async (b, pr) => bytesOf((await run("grayscale-pdf", b, file.name, { how: "text" }, pr)).outs[0]);
  if (col) { const g = await guess(async () => (how?.flat ? (await savePdf(await raster(some, how, null, greyCanvas))).length : at(await grey(some, () => {})))); if (g.size < now.length * 0.95) rows.push({ title: "Make it black and white", cost: "Colours are gone.", size: tell(g), near: under(g.size), under: g.exact && under(g.size), label: "Try it", done: "The pages are black and white now.", how: !g.exact && tried, go: async (pr) => ({ ...(await again(await grey(src, (x, t) => pr(x * 0.3, t)), (x, t) => pr(0.3 + x * 0.7, t))), same: false }) }); }
  if (!how?.flat && !(want && opts.raster)) {
    say(0.8, "Trying pages as pictures"); const st = want ? FLAT[6] : { dpi: 120, q: 0.5 }, g = await guess(() => at(some, { ...st, flat: true })); // 72 dpi, or the normal sharpness
    if (g.size < now.length * 0.95) rows.push({ title: "Turn pages into pictures", cost: "Text can no longer be copied, searched or read out.", size: tell(g), near: under(g.size), under: g.exact && under(g.size), label: "Try it", done: "Every page is a picture now.", how: !g.exact && tried, go: async (pr) => ({ ...(await again(src, pr, want ? { ...opts, raster: true } : { ...opts, mode: "pictures", dpi: "120", q: 50 })), same: false }) });
  }
  const many = rows.findIndex((x) => x.many); if (many >= 0) rows.push(...rows.splice(many, 1)); // a long row of files is the last thing to try
  return { rows: rows.length > 4 && many >= 0 ? [...rows.slice(0, 3), rows.at(-1)] : rows.slice(0, 4), n, load: S.load };
}

/* ---------- On the page ---------- */
/** The reasons for one file. */
async function panel(box, d, { again, over }) {
  const { file, r } = d, fmt = said(d), { want, label, how, got } = r.fact, gone = () => !box.isConnected || !!box.closest("[hidden]"), now = await bytesOf(r.outs[0]), left = el("div"), right = el("div"), m = meter({ stop: true }), miss = over(d);
  const say = (p, t) => { if (gone()) throw new Stopped(); m.set(p, t); };
  if (Math.max(file.bytes.length, now.length) > HUGE) await new Promise((ok) => { const b = btn("Look for the reason", () => { b.remove(); ok(); }); box.append(b); });
  box.append(el("div.sb-two", {}, left, right)); right.append(m.box);
  let S; try {
    say(0.02, "Looking for the reason"); S = await spaceOf(await openLib(now), now.length); if (gone()) return;
    const l = Object.entries(S.cat).filter(([, n]) => n >= 1).sort((a, b) => b[1] - a[1]), top = l.length > 4 ? [...l.slice(0, 3), ["The rest", l.slice(3).reduce((a, x) => a + x[1], 0)]] : l;
    left.append(el("p.sb-why", {}, cause(S, now.length, now.length < file.bytes.length ? "new file" : "file", fmt)), el("ul.sb-bars", {}, top.map(([k, n]) => el("li", {}, el("span", {}, NAME[k] || k), el("b", {}, fmt(n)), el("div.pvbar", {}, el("i", { style: { width: `${Math.max(1, (n / now.length) * 100)}%` } }))))));
    if (miss) left.append(el("p.small", {}, "1 KB is counted as 1,000 bytes here."));
    if (!room) left.append(el("p", {}, el("button.lnk", { type: "button", onclick: () => handTo(base() + "pdf-size-analyzer/", [r.outs[0]]).catch(() => toast("This browser could not pass the file on. Download it, then open it in “Why is my PDF so large?”.")) }, "The full report")));
    const notes = [file.wasLocked && "The sizes are those after opening the lock.", file.file && (await sealed(file.file)) && got !== file.bytes.length && "The digital signature of the original is broken in this copy.", (await plainer(file.bytes)) !== file.bytes && "This is an archive PDF (PDF/A). Any change below takes that mark away."].filter(Boolean); if (notes.length) left.append(el("p.note", {}, notes.join(" ")));
    if (miss && how && how.dpi < BLUR) { const c = await cuts(file.bytes, now, null, S.load); if (gone()) return; left.append(el("p.note", {}, `Small letters may not be readable. Pictures are down to ${how.dpi} dpi.`), c); }
  } catch (e) { if (gone()) return; return m.fail(e, false, { say: "Stopped. Your copy is still here.", acts: [btn("Look again", () => { box.replaceChildren(); panel(box, d, { again, over }); }, ".ghost.small")] }); }
  if (r.fact.parts) return m.done();
  let W; const look = async () => { try { W = await ways(d, now, say); if (gone()) return; m.done(); draw(); } catch (e) { if (!gone()) m.fail(e, false, { say: "Stopped. Your copy is still here.", acts: [btn("Look again", look, ".ghost.small")] }); } };

  function use(row, v, note) {
    if (!v.same && v.r.fact.how) v.r.fact.seen = true; const was = { file: d.file, r: d.r }, card = box.closest(".out"), head = () => { const h = card.querySelector(".verdict"); if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); h.scrollIntoView({ block: "nearest" }); } }; d.r = v.r; d.r.note = note; d.file = v.bytes ? { ...file, bytes: v.bytes, pages: v.kept ? v.kept.length : file.pages, size: v.bytes.length } : file;
    again(); head(); toast(row.parts ? "The parts are ready." : "Your copy is changed.", { label: "Undo", run: () => { if (!card.isConnected || card.hidden) return; Object.assign(d, was); again(); head(); } });
  }
  async function work(row, extra) {
    right.querySelectorAll("button,input").forEach((b) => !m.box.contains(b) && (b.disabled = true)); const free = () => right.querySelectorAll("button,input").forEach((b) => !m.box.contains(b) && (b.disabled = false));
    try {
      say(0.02, "Working…"); const v = await row.go((p, t) => say(p, t), extra);
      if (row.parts) { m.done(); return use(row, { r: { outs: v, note: "", fact: { ...r.fact, got: Math.max(...v.map((x) => x.blob.size)), how: null, parts: true } } }, `Each part is ${label} or less. The pages are in their old order.`); }
      const { got: size, want: w } = v.r.fact, ok = w && size <= w, note = [v.done || row.done, ok && v.r.note].filter(Boolean).join(" ");
      if (size >= now.length) { m.done(); row.no = true; draw(); return tell(`${row.title}: this did not make it smaller, so your copy stays as it is.`); }
      if (v.same) { m.done(); return use(row, v, note); }
      const c = await cuts(d.file.bytes, await bytesOf(v.r.outs[0]), v.kept, W.load); m.done(); if (gone()) return;
      const h = el("h3", { tabindex: "-1" }, `${row.title}: ${fmt(size, true)}`), st = v.r.fact.how;
      right.replaceChildren(h, el("p", {}, want ? (ok ? `✓ Gets under ${label}.` : `Still over ${label}.`) : `Now it is ${fmt(now.length)}.`, st && st.dpi < BLUR ? " Small letters may not be readable." : ""), c, el("div.acts", {}, btn("Use this one", () => use(row, v, note), ""), btn("Go back", () => { draw(); right.querySelector(`[data-w="${W.rows.indexOf(row)}"]`)?.focus(); })), m.box); h.focus();
    } catch (e) { free(); if (gone()) return; m.fail(e, false, { say: "Stopped. Your copy is still here." }); }
  }
  const status = el("p.vh", { role: "status" }), tell = (t) => { status.textContent = t; status.className = "small"; };
  function draw() {
    const l = W.rows.filter((x) => !x.no), low = want && miss && file.pages && !l.some((x) => x.under || x.near) && want / W.n < 3000; status.className = "vh"; status.textContent = "";
    right.replaceChildren(...[low && el("p.sb-low", {}, `${plural(W.n, "page")} ${W.n === 1 ? "does" : "do"} not fit into ${label} here.${W.n > 1 ? ` That is ${want / W.n < 1000 ? "less than 1 KB" : `about ${dec(want / W.n)}`} for a page.` : ""}`),
      l.length ? el("h3", {}, "What you can do") : miss && el("p", {}, "Nothing else here makes it clearly smaller. Ask if a larger file is allowed, or make a new PDF from the original papers."), ...l.map(card), m.box, status].filter(Boolean));
  }
  function card(x) {
    const act = btn(x.label, () => (x.heavy ? choose() : work(x))), li = el("div.sb-row", {}, el("div", {}, el("b", {}, x.title), el("p", {}, x.cost), (x.size || x.under) && el("p.sb-size", {}, x.under && el("strong", {}, `✓ Gets under ${label}`), x.size && el("span", {}, x.size)), x.how && el("details.plus", {}, el("summary", {}, "How we know"), el("p.small", {}, x.how))), act); act.dataset.w = W.rows.indexOf(x);
    function choose() {
      const i = el("input", { type: "text", id: "sb-" + uid(), inputmode: "text", autocomplete: "off", value: x.heavy.map((p) => p + 1).join(", ") }), p = pickPages(i, true), bad = el("p.bad", { role: "alert", hidden: true }); p.files([{ ...file, pdf: true, pages: x.n }]);
      const go = () => { let ix; try { ix = [...new Set(pages(i.value, x.n))].sort((a, b) => a - b); if (!ix.length) throw new UserError("Type the pages to leave out."); if (ix.length === x.n) throw new UserError("At least one page has to stay."); } catch (e) { bad.textContent = e.message; bad.hidden = false; return i.focus(); } bad.hidden = true; work(x, ix); };
      i.onkeydown = (e) => { if (e.key === "Enter") { e.preventDefault(); go(); } }; act.replaceWith(el("div.sb-pick", {}, el("label", { for: i.id }, "Pages to leave out"), p.box, bad, el("div.acts", {}, btn("Leave these out", go, ""), btn("Go back", () => { draw(); right.querySelector(`[data-w="${W.rows.indexOf(x)}"]`)?.focus(); })))); i.focus();
    }
    return li;
  }
  await look();
}
/** The same file without the mark of an archive PDF, since a changed copy may not keep the promise. Without a mark: the same bytes. */
async function plainer(bytes) {
  const d = await openLib(bytes), P = await L.lib(), N = P.PDFName.of("Metadata"), x = d.context.lookup(d.catalog.get(N)); let t = ""; if (x instanceof P.PDFStream) try { t = new TextDecoder().decode(x instanceof P.PDFRawStream ? P.decodePDFRawStream(x).decode() : x.getContents()); } catch { /* not readable: no mark */ }
  if (!/pdfaid/.test(t)) return bytes; d.catalog.delete(N); return savePdf(d);
}
/** A size that was reached, but only with very coarse pictures: the same small part before and after, above the download. list: such files, one: the only file of the result. */
export async function look(box, list, one) {
  box.className = "sb"; const larger = () => { const i = document.querySelector('#tool [id^="o-size-"]'); if (i) { i.focus({ preventScroll: true }); i.select?.(); i.scrollIntoView({ block: "center" }); } }, spots = list.slice(0, 3).map(() => el("div"));
  box.append(el("p.note", {}, `Small letters may not be readable. ${one ? `Pictures are down to ${list[0].r.fact.how.dpi} dpi.` : `Look at ${list.length > 3 ? plural(list.length, "file") : "these files"} before you send them.`}`), ...spots, ...(list.length > 3 ? [el("p.small", {}, "Also: ", list.slice(3).flatMap((d, i) => [i ? ", " : "", el("bdi", {}, d.file.name)]))] : []), el("div.acts", {}, btn("Ask for a larger size", larger)));
  for (const [i, spot] of spots.entries()) {
    const d = list[i]; if (!box.isConnected && i) return; if (!one) spot.append(el("p.sb-low", {}, el("bdi", {}, d.file.name), `, ${d.r.fact.how.dpi} dpi`)); if (d.file.bytes.length > HUGE) continue;
    const wait = el("p.small", { role: "status" }, "Looking for the small letters"); spot.append(wait);
    try { const now = await bytesOf(d.r.outs[0]), S = await spaceOf(await openLib(now), now.length); wait.replaceWith(await cuts(d.file.bytes, now, null, S.load)); } catch (e) { console.warn("look", e); wait.remove(); }
  }
}
/** box: the place in the result. list: the files to explain. o: {again, one: a single file, over(d), open: say it at once}. */
export function why(box, list, o) {
  if (o.one && o.open) return panel(box, list[0], o);
  box.append(...list.map((d) => { const at = el("div"), s = o.one ? ["What takes the space?"] : ["Why ", el("bdi", {}, d.file.name), ` is still ${said(d)(d.r.fact.got, true)}`]; return el("details.plus.sb-one", { ontoggle: (e) => { if (e.target.open && !at.firstChild) panel(at, d, o); } }, el("summary", {}, el("span", {}, s)), at); }));
}
