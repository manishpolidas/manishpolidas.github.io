// "Check before you send": one look at a PDF for what goes wrong most often, and one copy with the fixes that were ticked. Look: sendcheck.css.
// The looking is done by the tools that do each thing on their own page. A check that could not run is named, never counted as fine. Nothing is said to be safe or complete: that nobody can know from the file.
// Pages and words are taken out only when the person ticks it. What is ticked from the start changes no word on any page.
import { L, el, items, render, drawn, openLib, savePdf, gc, out, stem, size, plural, tick, langSelect, keepLang, turned, UserError } from "./core.js";
import { results, handTo, toast, trackLate, stepBack } from "./ui.js";
import { BASE, shell, button, job, meter, put, tool } from "./kit.js";
import { keepPages } from "./ops-pages.js";
import { papers, strip, large } from "./strip.js";

const and = (l) => (l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " and " + l.at(-1));
/** Places from 0 -> "Page 3", "Pages 2, 4 and 6", "12 pages" */
const Pg = (l) => (l.length === 1 ? `Page ${l[0] + 1}` : l.length < 9 ? `Pages ${and(l.map((i) => i + 1))}` : plural(l.length, "page")), pg = (l) => Pg(l).replace("Page", "page"), is = (l, a, b) => (l.length === 1 ? a : b);
const uniq = (l) => [...new Set(l)];
/** Words that belong to a draft or an unfilled template. */
const LEFT = [/\bT(?:BD|BC|ODO)\b|\bX{4,}\b|\bDRAFT\b/g, /lorem ipsum|[[<{](?:(?:your|insert|enter|add|type|company|customer|client|recipient|first|last|full)\s)*(?:name|date|address|amount|title|company|text|here)(?: here)?[\]>}]|(?:click|tap)(?: or tap)? here to enter[a-z ]{0,20}|\binsert [a-z]+(?: [a-z]+)? here\b/gi];
const TINY = 110; // dots per inch below which small print in a scan gets hard to read

/** What does most harm comes first. */
const ORDER = "size black old layer files js exif meta notes must sig gap end order draft twice turn side blurred shaken dark glare coarse blank own unseen near open paper track rest".split(" ");

/* ---------- Looking ---------- */
/** -> {finds, fine: names of checks that found nothing, not: names of those that could not run, signed, scans, src}. o: {limit in bytes, ocr, langs} */
async function check(f, o, say) {
  const src = papers(new Blob([f.bytes], { type: "application/pdf" })), finds = [], fine = [], not = []; await src.ready; const n = src.n;
  const add = (x) => finds.push({ level: 1, pages: [], vals: [], ...x });
  /** One group of checks. What it finds is counted by name, so that the list of quiet checks is true. */
  const part = async (names, fn) => { const hit = new Set(), was = finds.length; try { await fn((name, x) => { hit.add(name); add(x); }); fine.push(...names.filter((x) => !hit.has(x))); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); finds.length = was; not.push(...names); } };
  const at = (a, b) => (p, t) => say(a + (b - a) * Math.min(1, p || 0), t);

  let pages = null, signed = 0; const scans = [];
  await part(["Empty pages", "Pages that are there twice"], async (hit) => {
    const T = await import("./twins.js"); pages = await T.facts({ bytes: f.bytes }, src, at(0.02, 0.3)); for (const p of pages) p.src = src; const odd = pages.filter((p) => p.odd).length; if (odd === n) throw new Error("no page could be read");
    signed = pages.reduce((a, p) => a + p.signed, 0) || (/\/ByteRange\s*\[/.test(new TextDecoder("latin1").decode(f.bytes)) ? 1 : 0); pages.forEach((p, i) => p.big && p.text.length < 40 && scans.push(i));
    const blank = pages.flatMap((p, i) => (p.blank ? [i] : [])); if (blank.length) hit("Empty pages", { id: "blank", title: `${Pg(blank)} ${is(blank, "is", "are")} empty`, why: "This can be meant, for example for printing on both sides.", pages: blank, fix: { key: "out", say: `Leave out ${pg(blank)}` } });
    const r = await T.compare(pages, at(0.3, 0.4)), rows = T.sort(pages, r, new Set([0])).flatMap((g) => g.list.filter((x) => !pages[x.go].blank).map((x) => ({ ...x, kind: g.kind })));
    if (rows.length) { const go = rows.map((x) => x.go).sort((a, b) => a - b), near = rows.some((x) => x.kind > 1); hit("Pages that are there twice", { id: "twice", title: `${Pg(go)} ${is(go, near ? "looks the same as an earlier page" : "is the same as an earlier page", near ? "look the same as earlier pages" : "are the same as earlier pages")}`, why: near ? "Two scans of one paper can look the same. Compare them before one goes." : "", pages: go, pair: new Map(rows.map((x) => [x.go, x.keep])), fix: { key: "out", say: `Leave out ${pg(go)}` }, to: near && ["repeated-pages", "Compare them"] }); }
    const near = r.near.filter((x) => !pages[x.i].blank && !pages[x.j].blank); if (near.length) hit("Pages that are there twice", { level: 2, id: "near", title: near.length < 4 ? `Pages ${near.map((x) => `${x.i + 1} and ${x.j + 1}`).join(", also ")}${near.length > 1 ? "," : ""} are nearly the same` : `${near.length} pairs of pages are nearly the same`, why: "A number, a word or a signature is different. Perhaps an older version is still in the file.", pages: uniq(near.flatMap((x) => [x.i, x.j])).sort((a, b) => a - b), to: ["repeated-pages", "Compare them"] });
  });

  // Boxes with a signature in them. The page itself does not say so when the signature draws nothing.
  const done = new Set(); try { const P = await L.lib(), N = P.PDFName.of; for (const x of (await openLib(f.bytes)).getForm().getFields()) { const V = x.acroField.dict.lookup(N("V")); if (V && x.acroField.dict.lookup(N("FT")) === N("Sig")) done.add(x.getName()); } signed ||= done.size; } catch (e) { console.warn(e); }
  const cands = [], turn = new Map(), side = [], coarse = [], poor = new Map(), boxes = new Map(), sigs = [], sizes = []; let looked = false;
  await part(["Sideways pages", "Blurred or low quality scans"], async (hit) => {
    const [{ wayOf, readers }, { checkPhoto, LOOKS }, { nearEdge }] = await Promise.all([import("./upright.js"), import("./sharp.js"), import("./gaps.js")]), { OPS: O } = await L.js(), rd = o.ocr && readers(); const bad = [];
    for (let i = 0; i < n; i++) {
      say(0.4 + (i / n) * 0.2, `Looking at page ${i + 1} of ${n} more closely`); const p = await src.page(i), v = p.getViewport({ scale: 1 }); sizes[i] = [v.width, v.height];
      try {
        if (!pages?.[i].blank) { const w = await wayOf({ pg: p }, rd ? rd.get : undefined); if (w.by) turn.set(i, w.by); else if (w.by == null && w.side) side.push(i); }
        const t = await items(turned(p, turn.get(i) || 0)); cands[i] = nearEdge(t.items, t.w, t.h);
        const d = await drawn(p), A = v.width * v.height, big = d.pics.map((x) => ({ w: x.x2 - x.x, h: x.y2 - x.y })).filter((x) => x.w * x.h > A * 0.55)[0];
        if (big && !pages?.[i].blank) {
          const ol = await p.getOperatorList(); let px = 0; ol.fnArray.forEach((k, j) => { if (k === O.paintImageXObject || k === O.paintInlineImageXObject || k === O.paintImageMaskXObject) { const a = ol.argsArray[j]; px = Math.max(px, (a[1] || a[0]?.width || 0) * (a[2] || a[0]?.height || 0)); } });
          const dpi = px ? Math.sqrt(px / (big.w * big.h)) * 72 : 0; if (dpi && dpi < TINY) coarse.push(i); else { const c = await render(p, { scale: 1500 / Math.max(v.width, v.height) }), q = checkPhoto(c); c.width = c.height = 0; if (q.why && LOOKS[q.why]) (poor.get(q.why) || poor.set(q.why, []).get(q.why)).push(i); }
        }
        for (const a of await p.getAnnotations()) if (a.subtype === "Widget" && !a.readOnly && !a.pushButton && !a.hidden) { if (a.fieldType === "Sig") { if (!done.has(a.fieldName) && !a.hasAppearance) sigs.push(i); continue; } const b = boxes.get(a.fieldName) || boxes.set(a.fieldName, { i, full: false, must: false, tick: a.checkBox || a.radioButton }).get(a.fieldName), x = a.fieldValue; b.must ||= !!a.required; b.full ||= Array.isArray(x) ? x.some((s) => String(s).trim()) : x != null && String(x).trim() !== "" && x !== "Off"; }
      } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); bad.push(i); cands[i] ||= []; } p.cleanup(); await tick();
    }
    rd && rd.end(); if (bad.length === n) throw new Error("no page could be looked at"); if (bad.length) not.push(`all of ${pg(bad)}`); looked = true;
    const t = [...turn.keys()]; if (t.length) hit("Sideways pages", { id: "turn", title: `${Pg(t)} ${is(t, "is", "are")} turned the wrong way`, pages: t, turn, fix: { key: "turn", say: is(t, "Turn it upright", "Turn them upright"), on: true } });
    if (side.length) hit("Sideways pages", { id: "side", title: `${Pg(side)} ${is(side, "lies", "lie")} sideways`, why: "Which way is up could not be told.", pages: side, to: ["rotate-pdf", "Turn by hand"] });
    if (coarse.length) hit("Blurred or low quality scans", { id: "coarse", title: `${Pg(coarse)} ${is(coarse, "is a scan", "are scans")} of low quality`, why: "Small print can be hard to read. If you still have the paper, scan it again at 200 dpi or more.", pages: coarse });
    for (const [k, l] of poor) hit("Blurred or low quality scans", { id: k, title: `${Pg(l)} ${is(l, LOOKS[k][1], LOOKS[k][1].replace(/^looks/, "look"))}`, why: "If you still have the paper, take the picture again.", pages: l });
  });

  await part(["Page numbers"], async (hit) => {
    if (!looked) throw new Error("not looked at"); const { assign, judge } = await import("./gaps.js"), reads = assign(cands), read = reads.filter(Boolean).length; if (read < 2 || read < n * 0.4) { if (scans.length) not.push("Page numbers in the scans"); return; }
    const { finds: g } = judge(reads, (i, j) => (pages ? pages[i].text === pages[j].text : null)), gone = g.filter((x) => x.kind === "missing" && x.sure && x.n < 40), end = g.filter((x) => x.kind === "end" || x.kind === "start"), mix = g.filter((x) => /^(swap|moved|mixed|turned|halves)$/.test(x.kind)), span = (x) => (x.from === x.to ? `${x.from}` : `${x.from} to ${x.to}`);
    if (gone.length) { const one = gone.length === 1 && gone[0].n === 1; hit("Page numbers", { id: "gap", title: `The printed ${one ? "number" : "numbers"} ${and(gone.slice(0, 6).map(span))} ${one ? "is" : "are"} missing`, why: "The numbers on the pages jump here. A page may be missing.", pages: uniq(gone.flatMap((x) => [x.after, x.before])).filter((i) => i != null).sort((a, b) => a - b), to: ["missing-pages", "Look closer"] }); }
    if (end.length && !gone.length) hit("Page numbers", { id: "end", title: end[0].kind === "end" ? `The pages say there are ${end[0].T}, but the last ${end[0].n === 1 ? "one is" : end[0].n + " are"} not there` : `The first page printed here is not page 1`, why: "A page may be missing.", pages: [end[0].after ?? end[0].before].filter((i) => i != null), to: ["missing-pages", "Look closer"] });
    if (mix.length) hit("Page numbers", { id: "order", title: "The pages seem to be in the wrong order", why: "The numbers printed on them do not count up.", pages: uniq(mix.flatMap((x) => x.at)).slice(0, 12), to: ["missing-pages", "Put them in order"] });
  });

  await part(["Boxes in a form"], async (hit) => {
    if (!looked) throw new Error("not looked at"); const all = [...boxes.values()], must = all.filter((b) => b.must && !b.full), open = all.filter((b) => !b.must && !b.full && !b.tick), some = all.some((b) => b.full), pl = (l) => uniq(l.map((b) => b.i)).sort((a, b) => a - b);
    if (must.length) hit("Boxes in a form", { id: "must", title: `${plural(must.length, "box")} that must be filled in ${must.length === 1 ? "is" : "are"} empty`.replace("boxs", "boxes"), pages: pl(must), to: ["fill-pdf-form", "Fill in"] });
    if (open.length) hit("Boxes in a form", { level: 2, id: "open", title: `${plural(open.length, "box")} in the form ${open.length === 1 ? "is" : "are"} empty`.replace("boxs", "boxes"), why: some ? "Others are filled in." : "Nothing is filled in yet.", pages: pl(open), to: ["fill-pdf-form", "Fill in"] });
    if (sigs.length) { const l = uniq(sigs); hit("Boxes in a form", { id: "sig", title: `${sigs.length === 1 ? "A box for a signature is" : `${sigs.length} boxes for signatures are`} empty`, why: "It may be meant for the other side.", pages: l, to: ["sign-pdf", "Sign"] }); }
  });

  await part(["Words of a draft"], async (hit) => {
    if (!pages) throw new Error("not read"); const got = [];
    for (let i = 0; i < n; i++) { if (!pages[i].text) continue; const p = await src.page(i), t = (await p.getTextContent()).items.map((x) => x.str + (x.hasEOL ? " " : "")).join("").replace(/\s+/g, " "); p.cleanup(); for (const w of uniq(LEFT.flatMap((r) => t.match(r) || []))) got.push([i, w]); }
    if (got.length) hit("Words of a draft", { id: "draft", title: "Words that look like a draft", why: "Something may still have to be filled in or taken out.", pages: uniq(got.map((x) => x[0])), plain: got.map(([i, w]) => `Page ${i + 1}: ${w}`), to: ["edit-pdf", "Edit"] });
  });

  await part(["Paper size"], async (hit) => {
    if (!looked) throw new Error("not looked at"); const { paper } = await import("./facts.js"), by = new Map(); sizes.forEach(([w, h], i) => { const k = [w, h].map((x) => Math.round(x / 12)).sort((a, b) => a - b).join(); (by.get(k) || by.set(k, []).get(k)).push(i); }); if (by.size < 2) return;
    const l = [...by.values()].sort((a, b) => b.length - a.length), rest = l.slice(1).flat().sort((a, b) => a - b), nm = (i) => paper(...[...sizes[i]].sort((a, b) => a - b)); if (scans.length > n / 2) return;
    hit("Paper size", { level: 2, id: "paper", title: `${Pg(rest)} ${is(rest, "has", "have")} another size`, why: `Most pages are ${nm(l[0][0])}. ${l.length === 2 ? `${is(rest, "This one is", "These are")} ${nm(rest[0])}. ` : ""}It only matters for printing.`, pages: rest, to: ["resize-pdf", "Make them the same size"] });
  });

  if (o.limit) await part(["File size"], async (hit) => { if (o.limit && f.size > o.limit) hit("File size", { id: "size", title: `The file has ${size(f.size)}, the limit is ${size(o.limit)}`, to: ["compress-pdf", "Make it smaller"] }); });

  let note = "";
  await part(["Words under black boxes", "Hidden words and layers", "Comments", "Files and scripts inside", "Earlier versions", "Details about you", "Personal numbers"], async (hit) => {
    const { scanPrivacy } = await import("./privacy.js"), r = await scanPrivacy(f, at(0.62, 0.99), { ocr: o.ocr ? "auto" : "off", langs: o.langs }), by = (re) => r.found.filter((x) => re.test(x.title)), one = (re) => by(re)[0], places = (l) => uniq(l.flatMap((s) => (s.match(/^(?:Version \d+, )?[Pp]age ([\d, ]+):/)?.[1] || "").split(",").map(Number).filter(Boolean).map((x) => x - 1))).sort((a, b) => a - b), form = boxes.size > 0; let x; note = o.ocr ? r.note : "";
    if ((x = one(/^Text under black/))) hit("Words under black boxes", { id: "black", title: "Words can still be read under a black box", why: "They are covered, not taken out. Anyone can copy them.", pages: places(x.vals), vals: x.vals, to: ["redact-pdf", "Take them out for good"] });
    if ((x = one(/^Hidden layers/))) hit("Hidden words and layers", { id: "layer", title: "There are layers that are switched off", why: "Whoever gets the file can switch them on.", vals: x.vals, to: ["redact-pdf", "Look at it in Redact"] });
    if ((x = by(/^Text (that cannot|outside)/)).length) { const v = x.flatMap((q) => q.vals).filter((s) => s.replace(/^Page \d+: /, "").replace(/[^\p{L}\p{N}]/gu, "").length > 4); if (v.length) hit("Hidden words and layers", { level: 2, id: "unseen", title: "Some words are in the file but cannot be seen", why: "They are white on white, very small, or outside the page. They can be found and copied.", pages: places(v), vals: v, to: ["redact-pdf", "Take them out for good"] }); }
    if ((x = one(/^Comments and/))) hit("Comments", { id: "notes", title: x.why.replace(/\.$/, " in the file.").replace(/\.$/, ""), why: "The other side sees them too.", pages: (pages || []).flatMap((p, i) => (p.notes ? [i] : [])), vals: x.vals, fix: { key: "notes", say: "Take out all comments and markings" }, to: ["flatten-pdf", "Keep them as part of the page"] });
    if ((x = one(/^Attached files/))) hit("Files and scripts inside", { id: "files", title: `${plural(x.vals.length, "other file")} ${x.vals.length === 1 ? "travels" : "travel"} inside this PDF`, why: "Some invoices need this. If you did not put it there, take it out.", plain: x.vals, fix: { key: "files", say: x.vals.length === 1 ? "Take it out" : "Take them out" } });
    if ((x = by(/^(JavaScript|Actions that)/)).length) hit("Files and scripts inside", { level: form ? 2 : 1, id: "js", title: "There is a script or an action in the file", why: form ? "Forms use this to add up or to check what is typed." : "It can start something when the file is opened or clicked.", plain: x.flatMap((q) => q.vals).map((s) => s.slice(0, 160)), fix: { key: "js", say: "Take scripts and actions out", on: !form } });
    if ((x = one(/^Earlier versions/)) && !signed) hit("Earlier versions", { level: x.vals.length ? 1 : 2, id: "old", title: x.vals.length ? "Words you took out are still in the file" : "The file still holds earlier versions of itself", why: x.vals.length ? "An older version of the file is stored inside, and it can be brought back." : "", vals: x.vals, fix: { key: "old", say: "Keep only what is there now", on: true } });
    if ((x = by(/^(Where photos|Camera)/)).length) hit("Details about you", { level: x.some((q) => q.level === "high") ? 1 : 2, id: "exif", title: x.some((q) => q.level === "high") ? "Photos in the file say where they were taken" : "Photos in the file name the camera or the time", vals: x.flatMap((q) => q.vals), fix: { key: "exif", say: "Take this out of the photos", on: true } });
    if ((x = by(/^(Author|Software|Dates|Title and|Folder path)/)).length) hit("Details about you", { level: by(/^(Author|Folder)/).length ? 1 : 2, id: "meta", title: by(/^Author/).length ? "The file carries a name" : by(/^Folder/).length ? "The file says where it was stored on a computer" : "The file says when and with what it was made", why: "It is not on the pages, but anyone can look it up in the properties of the file.", plain: x.flatMap((q) => q.vals.map((s) => (/^(Author)/.test(q.title) ? "Name: " + s : /^Software/.test(q.title) ? "Program: " + s : s))), fix: { key: "meta", say: "Take these details out", on: true } });
    if ((x = one(/^Leftovers/))) hit("Details about you", { level: 2, id: "rest", title: "The program left working data in the file", why: "It may show an older state of a page.", fix: { key: "hidden", say: "Take it out", on: true } });
    if ((x = by(/ in the text$/)).length) { const v = x.flatMap((q) => q.vals.map((s) => s.replace(/^(Page [\d, ]+): /, `$1: ${q.title.replace(" in the text", "")} `))); hit("Personal numbers", { level: 2, id: "own", title: `${and(x.map((q) => q.title.replace(" in the text", "").replace(/^[A-Z](?=mail|oter|assport|ank|ard|hone|ate|ossible)/, (c) => c.toLowerCase())))} found on the pages`.replace(/^./, (c) => c.toUpperCase()), why: "This is fine if the other side needs it. Names and street addresses are not looked for.", pages: places(x.flatMap((q) => q.vals)), vals: v, to: ["redact-pdf", "Black something out"] }); }
    if (x = one(/^Links that can track/)) hit("Details about you", { level: 2, id: "track", title: "Some links can tell who clicked", plain: x.vals.slice(0, 40), to: ["where-links-lead", "See every link"] });
  });
  finds.sort((a, b) => a.level - b.level || ORDER.indexOf(a.id) - ORDER.indexOf(b.id));
  return { finds, fine, not, signed, scans, src, note, n };
}

/* ---------- Making the copy ---------- */
/** do: {out: Set of places, turn: Map, meta, exif, js, files, hidden, notes, old} */
async function mend(f, todo, say) {
  gc.P = await L.lib(); const P = gc.P, d = await openLib(f.bytes), all = d.getPages(); say(0.2, "Making the copy");
  for (const [i, by] of todo.turn) all[i].setRotation(P.degrees((((all[i].getRotation().angle + by) % 360) + 360) % 360));
  if (todo.out.size) { if (todo.out.size >= all.length) throw new UserError("Every page would be left out. Keep at least one."); keepPages(d, all.map((_, i) => i).filter((i) => !todo.out.has(i))); }
  if (todo.exif) (await import("./privacy.js")).barePhotos(d, P);
  let bytes = await savePdf(d); say(0.6, "Making the copy");
  if (todo.meta || todo.js || todo.files || todo.hidden || todo.notes) { const S = (await import("./ops-optimise.js")).default["sanitize-pdf"], r = await S.run({ file: { ...f, bytes }, opts: { meta: !!todo.meta, exif: false, js: !!todo.js, files: !!todo.files, hidden: !!todo.hidden, notes: !!todo.notes, links: false } }); bytes = new Uint8Array(await r.outs[0].blob.arrayBuffer()); }
  return bytes;
}

/* ---------- The page ---------- */
function mount(root) {
  let f = null, R = null, turns = 0, stack = [];
  const m = meter({ stop: true }), m2 = meter({ stop: true }), m3 = meter({ stop: true }), found = el("div.plate.work.sck", { hidden: true }), res = el("div.plate.out", { hidden: true });
  const lim = el("input", { type: "number", min: "0", step: "any", inputmode: "decimal", id: "sck-lim", "aria-describedby": "sck-why" }), unit = el("select", { "aria-label": "Unit" }, el("option", { value: "1048576" }, "MB"), el("option", { value: "1024" }, "KB"));
  const limit = () => (+lim.value > 0 ? +lim.value * +unit.value : 0), late = () => { clearTimeout(late.t); late.t = setTimeout(() => R && f && sizeNow(), 400); }; lim.addEventListener("input", late); unit.addEventListener("change", late);
  const sh = shell(root, { label: "Choose a PDF", onfile: (x) => { f = x; run(); } });
  sh.dz.box.after(el("div.fld.sck-lim", {}, el("label", { for: "sck-lim" }, "Largest size allowed", el("small", { id: "sck-why" }, "Only if the form or the office names one.")), el("span", {}, lim, unit)));
  sh.plate.append(m.box); root.append(found, res);
  const key = () => JSON.stringify(R ? [...R.finds].map((x) => [x.id, x.fix?.on, [...(x.sel || [])]]) : []); trackLate(res, found, key);

  function clear() { turns++; for (const s of stack) s.stop(); stack = []; R?.src.close(); R = null; found.hidden = res.hidden = true; res.replaceChildren(); }
  /** o.keep: the list stays while the scans are read, and the line for that stands beside its button. */
  async function run(o = {}) {
    if (!o.keep) clear(); const me = o.keep ? ++turns : turns, g = f, was = R, line = o.keep ? m3 : m, keep = new Map(was && o.keep ? was.finds.filter((x) => x.fix).map((x) => [x.id, x]) : []);
    await job(line, o.btn, async (say) => { const r = await check(g, { limit: limit(), ...o }, say); if (me !== turns) return r.src.close(); R = r; R.o = o; for (const x of R.finds) if (x.fix) { if (R.signed || (x.id === "meta" && !R.finds.some((y) => y.level === 1))) x.fix.on = false; x.sel = new Set(x.fix.on ? x.pages : []); const k = keep.get(x.id); if (k && k.pages.join() === x.pages.join()) { x.fix.on = k.fix.on; x.sel = k.sel; } } draw(); was?.src.close(); }, { acts: button("Check again", () => run(o)) });
    if (R && R !== was && me === turns) { const h = found.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); found.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); }
  }
  /** The limit was typed after the check: only this line changes. */
  function sizeNow() { const l = limit(), over = l && f.size > l; R.finds = R.finds.filter((x) => x.id !== "size"); R.fine = R.fine.filter((x) => x !== "File size"); if (over) R.finds.unshift({ level: 1, pages: [], vals: [], id: "size", title: `The file has ${size(f.size)}, the limit is ${size(l)}`, to: ["compress-pdf", "Make it smaller"] }); else if (l) R.fine.push("File size"); draw(); }

  const go = (id, label) => button(label, async (e) => { const b = e.currentTarget; b.disabled = true; try { await handTo(BASE() + id + "/", [{ name: f.name, blob: f.wasLocked ? new Blob([f.bytes], { type: "application/pdf" }) : f.file }]); } catch { toast("This browser could not pass the file on. Download it, then open it there."); } b.disabled = false; });
  const todo = () => { const t = { out: new Set(), turn: new Map() }; for (const x of R.finds) { if (!x.fix?.on) continue; if (x.fix.key === "out") for (const i of x.sel) t.out.add(i); else if (x.fix.key === "turn") for (const i of x.sel) t.turn.set(i, x.turn.get(i)); else t[x.fix.key] = true; } for (const i of t.out) t.turn.delete(i); return t; };
  const many = () => R.finds.filter((x) => x.fix?.on && (!x.pages.length || !/^(out|turn)$/.test(x.fix.key) || x.sel.size)).length;
  let foot = null, secret = null;

  function card(x, open) {
    const per = x.fix && /^(out|turn)$/.test(x.fix.key), word = x.fix?.key === "turn" ? ["Will turn", "Turn this page", "Leave this page as it is"] : ["Goes", "Leave this page out", "Keep this page"], box = el("div"), tick = x.fix && el("input", { type: "checkbox", checked: x.fix.on, onchange: () => { x.fix.on = tick.checked; x.sel = new Set(tick.checked ? x.pages : []); cells(); foot(); } }), tag = el("em"); let row = null; if (x.fix) x.tell = () => { tag.textContent = x.fix.on && (!per || x.sel.size) ? "Will be fixed" : ""; };
    function cells() {
      if (!x.pages.length) return; row?.stop(); stack = stack.filter((s) => s !== row); const show = x.pages.slice(0, 12), list = show.flatMap((i) => { const on = per && x.sel.has(i), a = x.pair?.get(i), c = { src: R.src, i, key: x.id + i, num: `Page ${i + 1}`, mark: on && word[0], tone: on ? (word[0] === "Goes" ? "off" : "") : "", say: `Page ${i + 1}${on ? ", " + word[0].toLowerCase() : ""}. Show it large` }; return a != null && show.length < 7 ? [{ src: R.src, i: a, key: x.id + "k" + i, num: `Page ${a + 1}`, sub: "Stays", say: `Page ${a + 1}, stays. Show it large` }, c] : [c]; });
      row = strip(list, { label: x.title, open: (c, b) => large(list, list.indexOf(c), { head: (q) => q.num, back: b, more: per && ((q, shut) => q.key.startsWith(x.id + "k") ? null : button(x.sel.has(q.i) ? word[2] : word[1], () => { x.sel.has(q.i) ? x.sel.delete(q.i) : x.sel.add(q.i); tick.checked = x.fix.on = x.sel.size > 0; shut(); cells(); foot(); box.querySelector(`[data-k="${q.key}"]`)?.focus({ preventScroll: true }); }, ".ghost")) }) });
      stack.push(row); put(box, row, x.pages.length > show.length && el("p.small", {}, `And ${plural(x.pages.length - show.length, "more page")}.`));
    }
    cells(); const v = x.vals.length ? x.vals : x.plain || [];
    // Pictures of a card that is shut are drawn when it opens.
    return el("li" + (x.level === 1 ? ".sck-1" : ""), { "data-id": x.id }, el("details", { open: x.open ?? open, ontoggle: (e) => { x.open = e.currentTarget.open; } }, el("summary", {}, el("h3", {}, x.title), x.fix && tag), el("div.sck-in", {}, el("div", {}, x.why && el("p", {}, x.why),
      v.length > 0 && el("details.sck-see", {}, el("summary", {}, v.length === 1 ? "See what it is" : `See all ${v.length > 100 ? "(the first 100)" : v.length}`), el("ul.sck-v", {}, v.slice(0, 100).map((s) => { if (x.plain) return el("li", { dir: "auto" }, s); const q = s.match(/^((?:Version \d+, )?[Pp]age [\d, ]+: (?:[A-Z][A-Za-z ]+ )?|By )([\s\S]+)$/); return el("li", { dir: "auto" }, q ? q[1] : "", secret(q ? q[2] : s)); }))),
      (x.fix || x.to) && el("div.sck-do", {}, x.fix && el("label.sck-t", {}, tick, el("span", {}, x.fix.say)), x.to && go(...x.to))), x.pages.length > 0 && box)));
  }
  function draw() {
    for (const s of stack) s.stop(); stack = []; res.hidden = true; const A = R.finds.filter((x) => x.level === 1), B = R.finds.filter((x) => x.level > 1), can = R.finds.some((x) => x.fix), read = R.scans.length && !R.o.ocr;
    const langs = read && langSelect({ "aria-label": "Language of the scan" }), b = el("button.btn", { type: "button", onclick: make });
    foot = () => { const k = many(); for (const x of R.finds) x.tell?.(); b.disabled = !k; b.textContent = k ? `Make a fixed copy (${plural(k, "change")})` : "Tick what you want to change"; };
    put(found, el("div.verdict" + (A.length ? ".ph-no.sck-no" : ""), {}, el("b", {}, A.length ? `${plural(A.length, "thing")} to look at first` : R.finds.length ? "Nothing urgent was found" : "Nothing was found"), el("span", {}, `${f.name}, ${plural(R.n, "page")}, ${size(f.size)}`)),
      R.signed > 0 && el("p.note", {}, "This file has a digital signature. Any change breaks it, so nothing is ticked. Send the file as it is, or ask for a new signature on the fixed copy."),
      f.wasLocked && can && el("p.note", {}, (f.password ? "You opened this file with its password. " : "This file has limits on printing or changing. ") + "The fixed copy has none. ", tool("protect-pdf", "Protect it again"), " before you send it."),
      A.length > 0 && el("ul.sck-l", {}, A.map((x) => card(x, A.length < 4))), B.length > 0 && el("h2.sck-h", {}, A.length ? "Also good to know" : "Good to know"), B.length > 0 && el("ul.sck-l", {}, B.map((x) => card(x, false))),
      stepBack(),
      R.fine.length > 0 && el("details.plus.sck-ok", { open: !R.finds.length }, el("summary", {}, `${plural(R.fine.length, "check")} found nothing`), el("ul", {}, R.fine.map((x) => el("li", {}, x)))),
      read > 0 && el("div.sck-read", {}, el("p", {}, el("b", {}, `The words on ${plural(R.scans.length, "scanned page")} were not read.`), " Personal numbers there are not in this list."), el("p.acts", {}, langs, button("Read them too", (e) => { keepLang(langs.value); run({ ocr: true, langs: langs.value, keep: true, btn: e.currentTarget }); }, ".ghost")), m3.box),
      R.not.length > 0 && el("p.note", {}, `Could not be checked in this file: ${and(R.not.map((x) => x.replace(/^[A-Z]/, (c) => c.toLowerCase())))}.`), R.note && el("p.note", {}, R.note),
      el("p.small", {}, "This cannot tell if what is written is right, or if it goes to the right person. ", tool("right-person", "Check the name"), "."),
      can && el("section.step.run", {}, el("p.acts", {}, b), m2.box));
    if (can) foot(); found.hidden = false;
    async function make() {
      const t = todo(), g = f, me = turns; await job(m2, b, async (say) => {
        const bytes = await mend(g, t, say); if (me !== turns) return; const o = out(`${stem(g.name)}-checked.pdf`, bytes), did = [t.turn.size && `${plural(t.turn.size, "page")} turned`, t.out.size && `${plural(t.out.size, "page")} left out`, t.meta && "details about the file taken out", t.exif && "photo details taken out", t.notes && "comments taken out", t.files && "attached files taken out", t.js && "scripts taken out", t.hidden && "working data taken out", t.old && "earlier versions taken out"].filter(Boolean), l = limit(), open = R.finds.filter((x) => x.level === 1 && x.id !== "size" && !(x.fix?.on && (!/^(out|turn)$/.test(x.fix.key) || x.sel.size === x.pages.length))).length;
        res.used = key(); results(res, [o], { note: `${and(did).replace(/^./, (c) => c.toUpperCase())}. The rest of the file is as it was.${open ? ` ${plural(open, "thing")} from the list above ${open === 1 ? "is" : "are"} still in it.` : ""}`, ...(l && bytes.length > l ? { warn: `Ready, but still over ${size(l)}` } : {}), foot: el("p.acts", {}, button("Check the new file", () => sh.dz.take([new File([o.blob], o.name, { type: "application/pdf" })]), ".ghost")) });
      }); if (R) foot();
    }
  }
  import("./privacy.js").then((x) => (secret = x.secret));
  addEventListener("pagehide", (e) => { if (!e.persisted) clear(); });
  return sh.dz;
}
export default { "check-before-sending": { mount } };
