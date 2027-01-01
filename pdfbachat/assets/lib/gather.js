// "Collect these pages" of Search many PDFs: the pages with a match, ticked, go into one PDF, with a front page that says where each came from and what was not searched.
// find.js searches and shows, this file keeps the ticks and makes the PDF. A page with three matches counts once. Look: gather.css.
import { L, el, esc, intake, measure, openLib, out, plural, savePdf, stem, tick, UserError } from "./core.js";
import { fields, meter, results } from "./ui.js";
import { button, job } from "./kit.js";

const num = (n) => n.toLocaleString("en-IN"), quote = (s) => `“${s}”`, LOT = 500;
/** [3, 7, 12, 13, 14] -> "3, 7, 12 to 14" */
export function runs(l) { const r = []; for (let i = 0, j; i < l.length; i = j + 1) { j = i; while (l[j + 1] === l[j] + 1) j++; r.push(j > i + 1 ? `${l[i]} to ${l[j]}` : l.slice(i, j + 1).join(", ")); } return r.join(", "); }
const pagesOf = (l) => `page${l.length === 1 ? "" : "s"} ${runs(l)}`, listed = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0] || "");
const safe = (s) => s.replace(/[\\/:*?"<>|\u0000-\u001F]+/g, " ").replace(/\s+/g, " ").trim().slice(0, 60);

/**
 * k: {docs(): the pile, words(): what was asked for, every(): all words on one page, busy(), missed(): [{d, name, pages or null for all of it, why}], guessed(): [{name, pages}] read with OCR,
 *     searched(): pages that were searched, name(d), key(d): its password, spots(d, pages): Map page -> corners of the words, gaps(): goes to what was not searched}
 * Of each file in the pile: hits [{n: page from 0, w: which word, like}], by: [Set of pages for each word], off: Set of pages without their tick.
 */
export function gather(k) {
  const m = meter({ stop: true }), res = el("div.result", { hidden: true }), say = el("b", { role: "status" }), more = el("span"), warn = el("button.gth-warn", { type: "button", hidden: true, onclick: () => k.gaps() }); let news = "";
  const goT = el("span", {}, "these pages"), go = button("Collect", () => job(m, go, make).then(() => look()), ""), bar = el("div.gth-bar", { hidden: true }, el("p.gth-say", {}, say, more), go, warn, m.box); go.append(goT);
  // Above the list, where one decides: how many pages each word gives, and those with another spelling.
  const byWord = el("p", { hidden: true }), likeI = el("input", { type: "checkbox", onchange: () => { for (const [d, n] of likes()) likeI.checked ? d.off.delete(n) : d.off.add(n); changed(); } }), likeT = el("span"), likeW = el("span"), likeBox = el("div", { hidden: true }, likeT, el("label.gth-all", {}, likeI, likeW)), top = el("div.gth-top", { hidden: true }, byWord, likeBox);
  const f = fields([
    { id: "one", label: "What you get", type: "select", options: [["one", "One PDF"], ["each", "One PDF for each file"]] },
    { id: "note", label: "Where it came from, at the foot of each page", hint: "Such as: contract.pdf, page 7", type: "check" },
    { id: "marks", label: "Mark the words in yellow", hint: "The front page says that the marks were added.", type: "check" },
    { id: "round", label: "With the page before and after", hint: "For a sentence that goes on over the page.", type: "check" },
  ], () => changed());
  const opts = el("details.plus.gth-opts", { hidden: true }, el("summary", {}, "How the pages come out"), f.box, el("p.small", {}, "A front page is always added. It lists the pages of each file and what was not searched.")), box = el("section.step.gth-res", { hidden: true }, el("h2", { tabindex: "-1" }, "3. Your PDF"), res);

  /* ---------- Ticks ---------- */
  const found = (d) => [...new Set(d.hits.map((h) => h.n))].sort((a, b) => a - b), kept = (d) => found(d).filter((n) => !d.off.has(n)), only = (d) => { const sure = new Set(d.hits.filter((h) => !h.like).map((h) => h.n)); return found(d).filter((n) => !sure.has(n)); };
  const likes = () => k.docs().flatMap((d) => only(d).map((n) => [d, n]));
  const clear = () => { if (!box.hidden) { box.hidden = true; res.hidden = true; res.replaceChildren(); } };
  const changed = () => { news = ""; clear(); look(); };
  /** After more was read: how many pages came to it. */
  const tell = (n) => { news = n > 0 ? `${plural(n, "more page")} found` : "No more pages found"; look(); return news; };
  /** The tick of a page. */
  function one(d, n) { const i = el("input", { type: "checkbox", "data-n": String(n), "aria-label": `Take page ${n + 1} of ${d.name}`, onchange: () => { i.checked ? d.off.delete(n) : d.off.add(n); changed(); } }); i.checked = !d.off.has(n); return el("label.gth-t", {}, i); }
  function all(d) { const i = el("input", { type: "checkbox", "data-n": "all", onchange: () => { for (const n of found(d)) i.checked ? d.off.delete(n) : d.off.add(n); changed(); } }), w = el("span"); i.word = w; const r = el("label.gth-all", {}, i, w); sync(d, r); return r; }
  function sync(d, root = d.node) {
    for (const i of root?.querySelectorAll(".gth-t input,.gth-all input") || []) if (i.dataset.n !== "all") i.checked = !d.off.has(+i.dataset.n); else { const a = found(d).length, b = kept(d).length; i.checked = b > 0; i.indeterminate = b > 0 && b < a; i.word.textContent = b === a ? (a === 1 ? "This page goes in" : `All ${num(a)} pages go in`) : b ? `${num(b)} of ${num(a)} pages go in` : "No page goes in"; i.setAttribute("aria-label", `${i.word.textContent}: ${d.name}`); }
  }
  /** What may be missing: pages nobody could search, unless they are taken anyway. */
  const gaps = () => k.missed().map((x) => (x.pages && x.d.hits.length ? { ...x, pages: x.pages.filter((p) => !kept(x.d).includes(p - 1)) } : x)).filter((x) => !x.pages || x.pages.length);
  const gapSay = (l) => { const p = l.reduce((n, x) => n + (x.pages?.length || 0), 0), w = l.filter((x) => !x.pages).length; return listed([p && plural(p, "page"), w && plural(w, "whole file")].filter(Boolean)) + (p + w === 1 ? " was" : " were") + " not searched"; };
  function look() {
    const ds = k.docs().filter((d) => d.hits.length), n = ds.reduce((a, d) => a + kept(d).length, 0), inn = ds.filter((d) => kept(d).length).length, all = ds.reduce((a, d) => a + found(d).length, 0), ws = k.words(), busy = k.busy(), l = likes(), left = gaps();
    for (const d of ds) sync(d); opts.hidden = top.hidden = !all; if (!all) clear();
    bar.hidden = !all || !box.hidden; if (!all) return; // with the PDF ready, only the search field stays
    say.textContent = n ? `${plural(n, "page")} in ${plural(inn, "file")}` : "No page is ticked"; goT.textContent = n === 1 ? "this page" : "these pages"; go.setAttribute("aria-label", "Collect " + goT.textContent); if (m.box.hidden) go.disabled = !n || busy;
    const soft = l.filter(([d, p]) => !d.off.has(p)).length;
    byWord.hidden = !(ws.length > 1 && !k.every() && n); byWord.textContent = byWord.hidden ? "" : "Pages: " + ws.map((w, i) => `${num(ds.reduce((a, d) => a + kept(d).filter((p) => d.by[i]?.has(p)).length, 0))} by ${quote(w)}`).join(", ") + ".";
    more.textContent = [news, soft > 0 && `${num(soft)} with another spelling`, n >= LOT && "That is a lot. Is the word too short?"].filter(Boolean).join(". ");
    warn.hidden = busy || !left.length; if (left.length) { const c = new Set(left.map((x) => x.d)).size; warn.replaceChildren(el("b", {}, `${plural(c, "file")} not fully searched`), el("span", {}, ". This may not be every page")); }
    likeBox.hidden = !l.length; if (l.length) { const sure = all - l.length, w = ws.length === 1 ? quote(ws[0]) : "the words as typed"; likeT.textContent = `${sure ? plural(sure, "page") : "No page"} with ${w}, ${num(l.length)} with another spelling.`; likeW.textContent = l.length === 1 ? "Take the other spelling too" : "Take the other spellings too"; likeI.checked = soft > 0; likeI.indeterminate = soft > 0 && soft < l.length; }
  }

  /* ---------- Making the PDF ---------- */
  async function make(progress) {
    clear(); const v = { ...f.val }, ws = k.words(), title = ws.map(quote).join(k.every() ? " and " : " or "), files = k.docs().filter((d) => kept(d).length), left = gaps(), guessed = k.guessed(), done = [], failed = [], outs = []; let signed = 0, doc = null, tree = [], bytes = 0;
    if (!files.length) throw new UserError("Tick at least one page first."); progress(0.02, "Getting ready");
    const T = await import("./ops-pages.js"), P = await L.lib(), N = P.PDFName.of, base = safe(ws.join(" ")) || "a word", fresh = async () => { doc = await P.PDFDocument.create({ updateMetadata: false }); tree = []; }; let S = null;
    const seal = async (rows, name) => {
      progress(0.93, "Writing the front page"); const b = await front({ v, ws, title, rows, left, guessed, failed, many: v.one === "each" }), src = await openLib(b), ps = await T.carry(doc, src, src.getPageIndices()), at = ps.length; ps.forEach((p, i) => doc.insertPage(i, p));
      T.writeOutline(doc, [{ title: "Where the pages came from", page: 0, kids: [] }, ...tree.map((b) => ({ ...b, page: b.page + at, kids: b.kids.map((c) => ({ ...c, page: c.page + at })) }))]);
      T.pruneFields(doc); doc.setTitle(`Pages with ${title}`); doc.setCreator("PDFBachat"); outs.push(out(name, await savePdf(doc), { note: plural(doc.getPageCount(), "page") }));
    };
    // A page is looked for in the words of the others, since two files may hold the same one.
    const words = new Map(); let twice = 0; for (const d of files) for (const n of kept(d)) { const t = d.pages[n].s.replace(/\s+/g, " ").trim(); if (t.length > 60) { const w = words.get(t); if (w && w !== d) twice++; else words.set(t, d); } }
    await fresh(); let k0 = 0; const total = files.length;
    for (const d of files) {
      const name = k.name(d); progress(0.04 + (0.86 * k0) / total, `Taking pages from file ${k0 + 1} of ${total}`); await tick();
      try {
        let asked = false; const x = await intake(d.file, async () => (asked ? null : ((asked = true), k.key(d) ?? null))), src = await openLib(x.bytes), size = src.getPageCount(), own = kept(d), near = v.round ? [...new Set(own.flatMap((n) => [n - 1, n + 1]))].filter((n) => n >= 0 && n < size && !own.includes(n)).sort((a, b) => a - b) : [], ix = [...own, ...near].sort((a, b) => a - b);
        if (own.at(-1) >= size) throw new UserError("Its pages could not be counted the same way twice."); bytes += d.file.size;
        const where = v.marks ? await k.spots(d, own) : null, at = doc.getPageCount(), ps = await T.carry(doc, src, ix); S = v.note ? await T.stamper(doc) : null;
        for (let i = 0; i < ps.length; i++) {
          const p = ps[i]; for (const r of p.node.Annots()?.asArray() || []) for (let o = doc.context.lookup(r), z = 0; o instanceof P.PDFDict && z < 4; o = o.lookup(N("Parent")), z++) { const s = o.lookup(N("V")); if (s instanceof P.PDFDict && s.has(N("ByteRange"))) { o.delete(N("V")); signed++; } }
          doc.addPage(p); const q = where?.get(ix[i]); if (q?.length) await mark(T, P, p, q);
          if (S) await T.onPage(p, async ({ w }) => { const st = { size: 8, color: "#333333" }, end = `, page ${ix[i] + 1}`; await S.line(p, (await fit(doc, d.name, end, w - 48, st)) + end, st, 24, 12); });
          if (i % 25 === 24) { progress(0.04 + (0.86 * (k0 + i / ps.length)) / total); await tick(); }
        }
        const row = { d, name, own: own.map((n) => n + 1), near: near.map((n) => n + 1), at, n: ps.length, like: only(d).filter((n) => own.includes(n)).map((n) => n + 1), out: found(d).filter((n) => d.off.has(n) && !near.includes(n)).map((n) => n + 1) }; done.push(row);
        tree.push({ title: name, page: at, kids: ix.map((n, i) => ({ title: `Page ${n + 1}`, page: at + i, kids: [] })), open: files.length < 12 && ix.length < 12 });
        if (v.one === "each") { await seal([row], `${safe(stem(d.name))}, pages with ${base}.pdf`); await fresh(); }
      } catch (e) { if (e?.name === "Stopped" || m.stopping) throw e; console.warn(e); failed.push({ name, pages: kept(d).map((n) => n + 1) }); if (doc.getPageCount() !== (done.length && v.one !== "each" ? done.reduce((a, r) => a + r.n, 0) : 0)) throw new UserError(`The pages of “${name}” could not be taken. Take its ticks away and try again.`); }
      k0++;
    }
    if (!done.length) throw new UserError("The pages could not be taken out of these files. They may be damaged. The Repair tool may be able to help.");
    const skipped = k.docs().filter((d) => d.hits.length && !kept(d).length).map((d) => ({ name: k.name(d), own: [], near: [], like: [], out: found(d).map((n) => n + 1) }));
    if (v.one === "one") await seal([...done, ...skipped], `Pages with ${base}.pdf`);
    const n = done.reduce((a, r) => a + r.own.length, 0), near = done.reduce((a, r) => a + r.near.length, 0), like = done.reduce((a, r) => a + r.like.length, 0), twins = twice && document.querySelector('a[href$="/repeated-pages/"]')?.getAttribute("href");
    const html = el("div.gth-done", {}, left.length > 0 && el("div.gth-miss", {}, el("p", {}, el("b", {}, `${gapSay(left)}, so this may not be every page.`)), gapList(left)), failed.length > 0 && el("div.gth-miss", {}, el("p", {}, el("b", {}, "These pages were found but could not be taken out:")), el("ul", {}, failed.map((x) => el("li", {}, el("bdi", {}, x.name), `: ${pagesOf(x.pages)}`))))), also = el("div.gth-done", {},
      el("ul.gth-from", {}, done.slice(0, 200).map((r) => el("li", {}, "From ", el("bdi", {}, r.name), `: ${pagesOf(r.own)}`, r.near.length > 0 && `, with ${pagesOf(r.near)} beside`, r.like.length > 0 && `. Written a little differently: ${pagesOf(r.like)}`))),
      twice > 0 && el("p.small", {}, `${plural(twice, "page")} ${twice === 1 ? "has" : "have"} the same words as a page of another file. Both were taken. `, twins && el("a", { href: twins }, "Look for pages that are there twice")), el("p.small", {}, [guessed.length > 0 && `${plural(guessed.reduce((a, g) => a + g.pages.length, 0), "picture page")} in the pile ${guessed.length === 1 && guessed[0].pages.length === 1 ? "was" : "were"} read with OCR, which can miss words.`, v.marks && "The yellow marks were added.", signed && "A signature in a file does not come along with single pages.", "Pages with “he” or “she” in place of a name are not found."].filter(Boolean).join(" ")));
    box.hidden = false; const notes = [`${plural(n, "page")} where the word was found${near ? `, and ${num(near)} before or after them` : ""}, from ${plural(done.length, "file")}.`, like && `On ${num(like)} of them it is only written a little differently.`, !left.length && `All ${plural(k.searched(), "page")} in the pile were searched.`];
    results(res, outs, { note: notes.filter(Boolean).join(" "), html, more: also, saveFirst: true, zip: `Pages with ${base}`, ...(left.length || failed.length ? { warn: "Ready, but some pages were not searched" } : {}) });
    if (failed.length && !left.length) res.querySelector(".verdict b").textContent = "Ready, but some pages could not be taken";
  }
  const gapList = (l) => { const u = el("ul", {}, l.map((x) => el("li", {}, el("bdi", {}, x.name), x.pages ? `: ${pagesOf(x.pages)}, ` : ": all of it, ", x.why))); return l.length > 12 ? el("details", {}, el("summary", {}, "Show them"), u) : u; };
  /** The name of a file made short in the middle when the line is too narrow. */
  async function fit(doc, name, end, w, st) { const c = [...name]; let cut = name; for (let n = c.length; n > 8 && (await measure(doc, cut + end, st)) > w; n -= Math.ceil(n / 12)) cut = c.slice(0, Math.ceil(n * 0.6)).join("") + "…" + c.slice(c.length - Math.floor(n * 0.4)).join(""); return cut; }
  /** Yellow over the words. quads: corners as the file counts them, so turned pages are right as well. */
  async function mark(T, P, page, quads) {
    await T.onPage(page, ({ m: [a, b, c, d, e, f] }) => {
      const D = a * d - b * c, back = ([x, y]) => [(d * (x - e) - c * (y - f)) / D, (a * (y - f) - b * (x - e)) / D], gs = page.node.newExtGState("GSy", page.doc.context.obj({ Type: "ExtGState", BM: "Multiply" }));
      page.pushOperators(P.pushGraphicsState(), P.setGraphicsState(gs), P.setFillingRgbColor(1, 0.9, 0.25)); for (const q of quads) { const l = q.map(back); page.pushOperators(P.moveTo(...l[0]), ...l.slice(1).map((x) => P.lineTo(...x)), P.closePath(), P.fill()); } page.pushOperators(P.popGraphicsState());
    });
  }
  /** The front page: which pages, from where, and what nobody looked at. */
  async function front({ v, ws, title, rows, left, guessed, failed, many }) {
    const { htmlToPdf } = await import("./html2pdf.js"), took = rows.filter((r) => r.own.length), n = took.reduce((a, r) => a + r.own.length, 0), b = (s) => `<bdi>${esc(s)}</bdi>`, cut = rows.filter((r) => r.out.length), like = took.filter((r) => r.like.length), read = guessed.filter((g) => !many || g.name === rows[0].name);
    const li = (l) => `<ul>${l.map((x) => `<li>${x}</li>`).join("")}</ul>`, one = k.docs().find((d) => kept(d).length), us = /-(us|ca|mx|ph)$/i.test(navigator.language || "") && one;
    const html = `<h1>Pages where ${esc(title)} was found</h1><p>${plural(n, "page")} from ${plural(took.length, "file")}. Made on ${esc(new Date().toLocaleDateString(undefined, { dateStyle: "long" }))}.</p>` +
      (left.length ? `<div class="miss"><p><b>${gapSay(left)}. The word may be there too.</b></p>${li(left.map((x) => `${b(x.name)}: ${x.pages ? pagesOf(x.pages) : "all of it"}, ${esc(x.why)}`))}</div>` : `<p>All ${plural(k.searched(), "page")} ${many ? "in the pile " : ""}were searched.</p>`) +
      (failed.length ? `<div class="miss"><p><b>Found, but could not be taken out:</b></p>${li(failed.map((x) => `${b(x.name)}: ${pagesOf(x.pages)}`))}</div>` : "") +
      `<h2>Where the pages came from</h2>${li(took.map((r) => `From ${b(r.name)}: ${pagesOf(r.own)}${r.near.length ? `. Before and after: ${pagesOf(r.near)}` : ""}`))}` +
      (ws.length > 1 && !k.every() ? `<h2>By word</h2>${li(ws.map((w, i) => `${esc(quote(w))}: ${took.map((r) => [r, r.own.filter((p) => r.d.by[i]?.has(p - 1))]).filter((x) => x[1].length).map(([r, l]) => `${b(r.name)} ${pagesOf(l)}`).join("; ") || "no page"}`))}` : "") +
      (like.length ? `<h2>Written a little differently</h2><p>On these pages only another spelling was found, not the word as it was typed.</p>${li(like.map((r) => `${b(r.name)}: ${pagesOf(r.like)}`))}` : "") +
      (cut.length ? `<h2>Found and left out by hand</h2>${li(cut.map((r) => `${b(r.name)}: ${pagesOf(r.out)}`))}` : "") +
      (read.length ? `<h2>Read from a picture</h2><p>These pages were read with OCR, which makes mistakes. The word may have been missed there.</p>${li(read.map((g) => `${b(g.name)}: ${pagesOf(g.pages)}`))}` : "") +
      `<p class="end">${v.marks ? "The yellow marks were added. " : ""}${v.note ? "The small line at the foot of each page was added. " : ""}Only pages with the word itself were looked for. A page that says “he” or “she” is not found.</p>`;
    return htmlToPdf(html, { size: us ? [612, 792] : [595.28, 841.89], margin: 54, labels: "en", title: "Where the pages came from", css: "body{font-size:11pt;line-height:1.5}h1{font-size:19pt;margin:0 0 6pt;overflow-wrap:anywhere}h2{font-size:13pt;margin:16pt 0 4pt}ul{margin:4pt 0;padding-left:16pt}li{overflow-wrap:anywhere}.miss{border:1.5pt solid #111;padding:4pt 10pt;margin:10pt 0}.miss p{margin:4pt 0}.end{margin-top:18pt;color:#444;font-size:9.5pt}" });
  }
  return { bar, top, opts, box, one, all, look, tell, clear: () => { news = ""; clear(); } };
}
