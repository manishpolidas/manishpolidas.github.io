// Compare two PDFs: one text with the changes marked (redline.js), both pages side by side, or a pixel overlay. What differs besides the words comes from differs.js, in groups that can be switched off. Saves the redline or a report.
import { L, el, openJs, render, out, download, stem, plural, toBytes, drawLine, measure, savePdf, size } from "./core.js";
import { dropzone, fields, hear, tellDone, toDesk } from "./ui.js";
import { choice, button, job, meter, put, ocrOpts, ocrNote, keepLang } from "./kit.js";
import { readBoth, diffDocs, oneText, whichOld, stamp, savePdfOf, saveWordOf, FLAG } from "./redline.js";
import { GROUPS, nameCells, groupOf, pagesOf, stylesOf, looker, factsOf, factsDiffer, factTable, lineOf } from "./differs.js";

/** Pixels only in the first are red, only in the second blue, shared ones grey. */
export function pixels(ca, cb, thr) {
  const w = Math.max(ca?.width || 0, cb?.width || 0), h = Math.max(ca?.height || 0, cb?.height || 0), get = (c) => { const x = el("canvas"); x.width = w; x.height = h; const g = x.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, w, h); if (c) g.drawImage(c, 0, 0); return g.getImageData(0, 0, w, h).data; };
  const a = get(ca), b = get(cb), o = new ImageData(w, h), r = o.data; let n = 0;
  const far = (p, i, q, j) => Math.max(Math.abs(p[i] - q[j]), Math.abs(p[i + 1] - q[j + 1]), Math.abs(p[i + 2] - q[j + 2])) > thr;
  const alone = (p, q, x, y, i) => { for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const X = x + dx, Y = y + dy; if (X >= 0 && Y >= 0 && X < w && Y < h && !far(p, i, q, (Y * w + X) * 4)) return false; } return true; };
  for (let y = 0, i = 0; y < h; y++) for (let x = 0; x < w; x++, i += 4) {
    const la = a[i] * 0.3 + a[i + 1] * 0.59 + a[i + 2] * 0.11, lb = b[i] * 0.3 + b[i + 1] * 0.59 + b[i + 2] * 0.11; r[i + 3] = 255;
    if (far(a, i, b, i) && (alone(a, b, x, y, i) || alone(b, a, x, y, i))) { n++; const d = Math.min(1, 0.35 + Math.abs(la - lb) / 200); const c = la <= lb ? [215, 40, 20] : [0, 90, 220]; for (let k = 0; k < 3; k++) r[i + k] = 255 - (255 - c[k]) * d; }
    else r[i] = r[i + 1] = r[i + 2] = 255 - (255 - Math.min(la, lb)) * 0.35;
  }
  const c = el("canvas"); c.width = w; c.height = h; c.getContext("2d").putImageData(o, 0, 0); return { canvas: c, share: n / (w * h), n };
}
const compare = { mount(root) {
  let F = [], D = [], W = null, R = null, at = 0, sel = -1, mode = "one", gen = 0, vis = [], why = "", left = "", used = "", fixed = false, view = null, wait, N = [], A = [], FD = null, eye = null, looking = null, near = true; const on = { key: true, words: true, cells: true, misread: true, pages: true, look: true, form: false, facts: true };
  const slots = el("ul.files"), m = meter({ stop: true }), go = button("Compare", () => start(), "", { disabled: true });
  const dz = dropzone({ multi: true, label: "Choose two files", onfiles: (x) => { const p = x.filter((f) => f.pdf); const all = [...F, ...p], out1 = all.slice(0, -2); F = all.slice(-2); left = !p.length || !out1.length ? "" : `Two files are compared at a time, so ${out1.length > 1 ? `${out1.length} files were` : `${out1[0].name} was`} left out.`; why = ""; fixed = false; draw(); order(); } });
  const f = fields([...ocrOpts(), { id: "cs", label: "Ignore capital letters", type: "check" }, { id: "punct", label: "Ignore punctuation", type: "check" }, { id: "thr", label: "Sensitivity to small colour differences", type: "range", min: 1, max: 10, def: 6, hint: "For the picture view." }], (v, id) => changed(id));
  const res = el("div.plate.out.rdl-out", { hidden: true }), told = el("p.small", { role: "status" }), late = el("p.note", { role: "status" });
  const sig = () => JSON.stringify(["ocr", "langs", "cs", "punct"].map((k) => f.val[k]));
  /** After a result: the picture view is drawn again, for the other choices it is said that they are not in it yet. */
  function changed(id) {
    if (res.hidden || !R) return; late.textContent = sig() === used ? "" : "You changed the options. Press Compare to use them. What is below was made before."; late.hidden = !late.textContent;
    if (id === "thr") { vis = []; if (mode === "pic") { clearTimeout(wait); wait = setTimeout(() => { if (mode === "pic" && !res.hidden) { show(); scanAll(); } }, 250); } }
  }
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Two files"), dz.box, slots, told), el("section.step", {}, el("h2", {}, "2. Options"), f.box), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  function draw() {
    slots.replaceChildren(...F.map((x, i) => el("li", {}, el("span", {}, el("b", {}, `${F.length < 2 ? "File" : i ? "New" : "Old"}: ${x.name}`), el("i", {}, `${size(x.size)} · ${plural(x.pages, "page")}`)), F.length === 2 && !i && button("Swap old and new", swap, ".ghost.rdl-swap"), el("button.ib", { type: "button", "aria-label": "Remove " + x.name, onclick: () => { F = F.filter((_, k) => k !== i); why = left = ""; fixed = false; draw(); } }, "×")))); told.textContent = F.length < 2 ? "" : [left, why].filter(Boolean).join(" ");
    go.disabled = F.length < 2; res.hidden = true;
  }
  /** Names and dates tell which is the old one. It is said, and one press turns it round. */
  async function order() {
    if (F.length < 2 || fixed) return; const me = F, one = async (x) => { try { const d = await openJs(x.bytes); try { return stamp((await d.getMetadata()).info); } finally { d.loadingTask.destroy(); } } catch { return 0; } };
    const names = F.map((x) => x.name), g = whichOld(names) || whichOld(names, [await one(F[0]), await one(F[1])]); if (me !== F || fixed) return; if (!g) { why = "Neither the names nor the dates in the files say which one is older. Check that Old and New are right."; told.textContent = [left, why].filter(Boolean).join(" "); return; } why = `${F[g.old].name} is taken as the old file, by ${g.why}. If that is wrong, press Swap.`; if (g.old) F = [F[1], F[0]]; draw();
  }
  function swap() { fixed = true; why = "Old and new were swapped by you."; F = [F[1], F[0]]; const again = !res.hidden && R && W; draw(); if (again) free().then(() => job(m, go, async (p) => { W.reverse(); D.reverse(); await compareNow(p); })).then(() => lookNow()); }
  async function compareNow(p, me = F) { vis = []; gen++; const d = me === F && (await diffDocs(W[0], W[1], f.val, p)); if (me !== F) { if (F.length > 1) told.textContent = `${why} Press Compare again.`.trim(); return false; } R = d; nameCells(R, W[0], W[1]); W.forEach((x, i) => (x.facts ||= null)); for (const i of [0, 1]) W[i].facts ||= await factsOf(D[i], F[i], W[i]); FD = factsDiffer(W[0].facts, W[1].facts); N = [...pagesOf(R, W[0], W[1]), ...stylesOf(R)]; eye = { at: 0, me: d, stop: false, by: null }; at = 0; sel = -1; used = JSON.stringify([...W.o, f.val.cs, f.val.punct]); late.hidden = true; build(W.map((x) => !x.toks.length)); res.hidden = false; await show(); tellDone(res); }
  /** After the words, page by page: what looks different. It can be stopped and taken up again, what was found stays. */
  function lookNow() {
    const e = eye; if (!R || !e || e.me !== R || e.at < 0) return; e.stop = false; heads(); const done = () => { if (e !== eye) return; looking = null; say(); };
    return (looking = job(m, null, async (p) => {
      const old = () => e !== eye || res.hidden; // other files or a new comparison: this one ends quietly
      e.by ||= looker(W, R, 50);
      if (!e.at && W[0].dims.length !== W[1].dims.length && W.every((x) => !x.toks.length)) { const l = await e.by.pair(p); if (old()) return; R.pairs = l; at = 0; vis = []; N = [...pagesOf(R, W[0], W[1]), ...N]; await show(); }
      for (; e.at < R.pairs.length; e.at++) { p(0.02 + (e.at / R.pairs.length) * 0.97, `Looking for changed pictures and marks, page ${e.at + 1} of ${R.pairs.length}`); let l; try { l = await e.by.one(R.pairs[e.at]); } catch (x) { if (x?.name === "Stopped" || x?.name === "AbortError") throw x; console.warn(x); l = []; (e.bad ||= []).push(e.at); } if (old()) return; if (l.length) { N.push(...l); heads(); } }
      const z = e.by.end(); N = N.filter((x) => !z.gone.has(x)).concat(z.form); e.at = -1; e.shaky = e.by.shaky; e.by = null;
    }, { say: "Stopped. What was found so far stays." }).then(() => { if (e === eye && e.at >= 0) e.stop = true; done(); }));
    function say() { if (res.hidden) return; heads(); if (mode !== "one") show(true); else if (sel < 0) view.go(-1); hear(`${vb.textContent}. ${vs.textContent}`); }
  }
  /** A look at the pages that still runs makes room. */
  const free = async () => { eye = null; if (looking) await looking; };
  const start = () => (F.length < 2 ? draw() : free().then(() => job(m, go, async (p) => {
    const me = F;
    for (const d of D) d.loadingTask.destroy(); D = []; W = R = null; gen++; res.hidden = true; vis = [];
    D = [await openJs(me[0].bytes), await openJs(me[1].bytes)];
    const O = { ocr: f.val.ocr, langs: f.val.langs }; keepLang(O.langs);
    W = await readBoth(D, O, p); W.o = [O.ocr, O.langs]; W.forEach((x, i) => (x.name = me[i].name)); if ((await compareNow(p, me)) !== false) res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  })).then(() => lookNow()));
  let md, paneA, paneB, bar, list, stage, pos, cn, pct, vb, vs, verdict, noted, chips, table, ways, key, zoom;
  const isOn = (x) => on[x.g], odd = (i) => A[i].g === "misread", shown = () => { const l = A.map((x, i) => i).filter((i) => isOn(A[i])); return [...l.filter((i) => !odd(i)), ...l.filter(odd)]; }; // what may only be misread comes last
  /** Where the person is: "Change 2 of 10". Places that may only be misread are counted apart, as in the head. */
  const where = (all) => { const l = shown(), o = !all && sel >= 0 && odd(sel), m = l.filter((i) => odd(i) === !!o); return all || sel < 0 ? plural(m.length, "change") : `${o ? "Maybe misread:" : "Change"} ${m.indexOf(sel) + 1} of ${m.length}`; };
  /** All findings in one row: the changed words first, then the rest. A word change keeps its number. */
  function gather() { A = [...R.changes.map((c) => ({ g: groupOf(c), c, kind: c.kind, pa: c.pa, pb: c.pb })), ...N]; }
  const none = () => W.map((x) => !x.toks.length);
  /** What is above the list: how many changes, the groups, how far the look at the pages is. */
  function heads() {
    const was = A[sel]; gather(); if (was && sel >= R.changes.length) sel = A.indexOf(was); const c = R.changes, no = none(), count = (g) => (g === "facts" ? FD.rows.length : A.filter((x) => x.g === g).length), looks = count("look"), pages = N.filter((x) => x.g === "pages").length, bad = count("misread"), all = c.length - bad + looks + pages, busy = eye.at >= 0 && !eye.stop, real = (l) => l.filter((w) => /[\p{L}\p{N}]/u.test(w.s)).length, moves = c.filter((x) => x.mv).length, add = c.reduce((a, x) => a + (x.mv || x.misread ? 0 : real(x.ins)), 0), del = c.reduce((a, x) => a + (x.mv || x.misread ? 0 : real(x.del)), 0);
    verdict.classList.toggle("cmdiff", all > 0); vb.textContent = all ? plural(all, "change") : busy ? (no[0] || no[1] ? "No text to compare" : "The words are the same in both") : bad ? "The pages look the same in both" : no[0] && no[1] ? "No change was seen" : no[0] || no[1] ? "No text to compare" : eye.stop ? "The words are the same in both" : "The words and pictures are the same in both";
    vs.textContent = [[del && `${plural(del, "word")} removed`, add && `${plural(add, "word")} added`, moves && `${plural(moves, "part")} moved`].filter(Boolean).join(", "), looks ? `${plural(looks, "place")} ${looks === 1 ? "looks" : "look"} different` : "", pages ? `${plural(pages, "page")} only in one file` : "", bad ? `${plural(bad, "place")} may only be misread by OCR` : ""].filter(Boolean).join(". ") || (busy ? "Now the pictures, stamps and lines are compared." : FD.rows.length ? `${plural(FD.rows.length, "fact")} about the files ${FD.rows.length === 1 ? "is" : "are"} different.` : "");
    const flagged = c.filter((x) => groupOf(x) === "key"), first = [["number", "changed number"], ["date", "changed date"], ["“not” added", "added “not” or “no”"], ["“not” removed", "removed “not” or “no”"]].map(([k, n]) => [flagged.filter((x) => x.flags.includes(k)).length, n]).filter((x) => x[0]).map(([a, n]) => (n.startsWith("changed") ? plural(a, n) : `${a} ${n}`)).join(", "), kept = document.activeElement?.dataset?.k;
    noted.replaceChildren(...[first && el("div.note.dfr-first", {}, el("b", {}, "Check these first: "), first + ".", flagged.slice(0, 3).map((x) => { const i = c.indexOf(x); return el("button", { type: "button", "data-k": i, onclick: () => pick(i) }, el("span", { dir: "auto" }, x.dates ? [el("del", {}, x.dates[0]), " ", el("ins", {}, x.dates[1])] : [x.a && el("del", {}, cut(x.a, 60)), x.a && x.b && " ", x.b && el("ins", {}, cut(x.b, 60))]), el("small", {}, x.cell || `Page ${(x.kind === "added" ? x.pb : x.pa) + 1}`)); }), flagged.length > 3 && el("small", {}, `${flagged.length - 3} more in the list "Every change".`)), eye.stop && el("p.note", {}, `Pictures and marks were compared up to page ${eye.at} of ${R.pairs.length}. `, button("Compare the rest", () => { if (!looking) lookNow(); })), eye.bad?.length && el("p.note", {}, `${plural(eye.bad.length, "page")} could not be compared by look.`), eye.shaky > 0 && el("p.note", {}, `${plural(eye.shaky, "scanned page")} ${eye.shaky === 1 ? "is" : "are"} not sharp enough to see very small changes.`)].filter(Boolean)); if (kept) noted.querySelector(`[data-k="${kept}"]`)?.focus({ preventScroll: true });
    const had = document.activeElement?.dataset?.g, left = chips.scrollLeft; chips.replaceChildren(...GROUPS.filter(([g]) => count(g)).map(([g, n]) => el("button.btn.ghost.small", { type: "button", "data-g": g, "aria-pressed": String(on[g]), onclick: () => { on[g] = !on[g]; if (sel >= 0 && !isOn(A[sel])) sel = -1; heads(); if (mode === "one") view.go(sel, true); else show(true); } }, `${n}: ${count(g).toLocaleString("en-IN")}${on[g] ? "" : ", hidden"}`))); chips.scrollLeft = left; if (had) chips.querySelector(`[data-g="${had}"]`)?.focus({ preventScroll: true });
    const empty = GROUPS.filter(([g]) => g !== "facts" && g !== "misread" && !count(g) && (g !== "look" || !busy)).map(([, n]) => n.toLowerCase()); ways.textContent = (count("form") && !on.form ? "Font, colour, size and place are hidden, as they rarely matter. Switch them on under Show. " : "") + (empty.length && all ? `No change found in: ${empty.join("; ")}.` : ""); ways.hidden = !ways.textContent; chips.parentNode.hidden = !chips.children.length;
    table.replaceChildren(...(on.facts ? [el("h3", {}, "Facts about the files"), factTable(FD)] : [])); ways2(); items();
  }
  const ways2 = () => { bar.querySelectorAll(".dfr-step").forEach((x) => (x.hidden = !shown().length)); };
  function build(noText) {
    const c = R.changes;
    mode = noText[0] && noText[1] ? "pic" : noText[0] || noText[1] || !c.length ? "text" : "one"; view = mode === "one" && oneText(R, W[1], { pick: (i) => (i === "next" ? jump(1) : i === "back" ? jump(-1) : pick(i)), step: where, show: (i) => { md.set("text", true); mode = "text"; pick(i); } });
    paneA = el("div.cmpane", { tabindex: "0", role: "region", "aria-label": "Old file" }); paneB = el("div.cmpane", { tabindex: "0", role: "region", "aria-label": "New file" }); stage = el("div.cmstage"); pos = el("span.small", { role: "status" }); cn = el("span.small", { role: "status" }); pct = el("p.small", { role: "status" });
    md = choice("View", [view && ["one", "One text"], ["text", "Side by side"], ["pic", "Picture overlay"]].filter(Boolean), mode, (v) => { mode = v; at = sel >= 0 && v !== "one" ? find(A[sel]) : at; show(); if (v === "pic") (looking || Promise.resolve()).then(() => mode === "pic" && scanAll()); });
    bar = el("div.tools.dfr-bar", {}, el("button.ib", { type: "button", "aria-label": "Previous page", onclick: () => turn(-1) }, "‹"), pos, el("button.ib", { type: "button", "aria-label": "Next page", onclick: () => turn(1) }, "›"), el("span.sep.dfr-step"), cn, (zoom = el("button.ib.dfr-zoom", { type: "button", onclick: () => { near = !near; size1(); aim(); } })), button("Previous change", () => jump(-1), ".ghost.small.dfr-step"), button("Next change", () => jump(1), ".ghost.small.dfr-step")); key = el("p.small.cmkey"); link(paneA, paneB); link(paneB, paneA); size1();
    list = el("div.dfr-list", { tabindex: "0", role: "region", "aria-label": "Every change" }); vb = el("b"); vs = el("span"); verdict = el("div.verdict", {}, vb, vs); noted = el("div"); chips = el("div.tools", { role: "group", "aria-label": "What to show" }); table = el("div.dfr-out"); ways = el("p.small");
    put(res, verdict,
      late,
      el("div.rdl-who", {}, el("p", {}, el("b", {}, "Old: "), el("bdi", {}, F[0].name)), el("p", {}, el("b", {}, "New: "), el("bdi", {}, F[1].name)), button("Swap old and new", swap)),
      R.share < 1 / 3 && !noText[0] && !noText[1] && el("p.bad", {}, `Less than a third of the words are the same. Are ${F[0].name} and ${F[1].name} two versions of one paper?`),
      (noText[0] || noText[1]) && el("p.note", {}, noText[0] && noText[1] ? "Neither file has readable text, so the pages are compared by look only. " : `The ${noText[0] ? "old" : "new"} file has no readable text, so the pages are compared by look only. `, f.val.ocr === "off" && button("Read the words with OCR", () => { f.set("ocr", "auto"); start(); })),
      ...W.map((x, i) => { const [t, u] = [x, W[1 - i]].map((x) => ocrNote(x, f.val.langs)), both = t && t === u; return t && !(both && i) && el("p.note", {}, `${both ? "Both files" : i ? "New file" : "Old file"}: ${t[0].toLowerCase()}${t.slice(1)}${x.scanned.length ? " A misread letter can look like a change." : ""}`); }),
      R.rough && el("p.note", {}, "These files are very different, so some long parts show as removed and added as a whole."),
      noted, el("div.dfr-groups", {}, el("b", {}, "Show"), chips), md.box, key, bar, pct, stage, el("h3.dfr-h", {}, "Every change"), list, ways, saver(), table);
    heads();
  }
  /** Saves the redline, when there is one, and the report. */
  function saver() {
    const rep = button("Save report", (e) => save(e.target, report), view ? ".ghost" : ""), kind = choice("Save as", [["pdf", "PDF"], ["word", "Word"]], "pdf", () => {}), leave = el("input", { type: "checkbox" }), sm = meter({ stop: true }), done = el("p.acts", { hidden: true });
    const save = (b, fn) => job(sm, b, async (p) => { done.hidden = true; const o = await fn(p); download(o.blob, o.name); done.replaceChildren(el("span", { role: "status" }, `Saved: ${o.name}, ${size(o.blob.size)}`), toDesk([o]) || ""); done.hidden = false; });
    if (!view) return el("div.rdl-save", {}, el("p.acts", {}, rep), sm.box, done); const mv = R.changes.some((c) => c.mv);
    return el("div.rdl-save", {}, el("p.note", {}, el("b", {}, "This is a reading copy, not the contract. "), `Layout, pictures and tables are not carried over. Changed pictures and marks, and the other groups that are switched on, are listed at the end. Page numbers are left out. ${mv ? "Short text" : "Text"} that moved${mv ? "" : ", if it is short,"} shows as removed and added.`), el("div.rdl-as", {}, el("b", {}, "Save as"), kind.box), el("label.cmck", {}, leave, " Leave out the note at the top"),
      el("p.acts", {}, button("Save the redline", (e) => save(e.target, (p) => (kind.value === "word" ? saveWordOf : savePdfOf)(R, W[1], { names: F.map((x) => x.name), note: !leave.checked, also: also(), progress: p })), ""), rep), sm.box, done);
  }
  function items() {
    const word = (x, i) => el("li", { value: String(i + 1) }, el("button", { type: "button", onclick: () => pick(i) }, el("small", {}, x.kind === "moved" ? x.pa === x.pb ? `Moved on page ${x.pa + 1}` : `Moved, from page ${x.pa + 1} to page ${x.pb + 1}` : x.kind === "added" ? `Added, page ${x.pb + 1}` : x.kind === "removed" ? `Removed, page ${x.pa + 1}` : `Changed, page ${x.pa + 1}${x.pa !== x.pb ? ` to ${x.pb + 1}` : ""}`, x.cell ? `. ${x.cell}` : "", x.dates ? `. ${x.dates.join(", now ")}` : ""), x.flags.map((t) => el("em", {}, " " + (t === "look here" ? FLAG(t) : t))), el("span", { dir: "auto" }, x.kind === "moved" ? el("ins.rdl-mv", {}, cut(x.b)) : x.a && el("del", {}, cut(x.a)), x.a && x.b && x.kind !== "moved" && " ", x.b && x.kind !== "moved" && el("ins", {}, cut(x.b)))));
    const other = (x, i) => el("li", { value: String(i + 1) }, el("button", { type: "button", onclick: () => pick(i) }, el("small", {}, lineOf({ ...x, a: "", b: "" })), (x.b || x.a) && el("span", { dir: "auto" }, x.near ? `Near “${cut(x.b)}”` : cut(x.b || x.a))));
    const parts = GROUPS.filter(([g]) => on[g]).map(([g, n]) => { const l = A.map((x, i) => [x, i]).filter(([x]) => x.g === g); return l.length && el("section", {}, el("h4", {}, n, " ", el("small", {}, plural(l.length, "change"))), el("ol.cmlist", {}, l.slice(0, 1000).map(([x, i]) => (x.c ? word(x.c, i) : other(x, i)))), l.length > 1000 && el("p.small", {}, `${(l.length - 1000).toLocaleString("en-IN")} more changes are not shown here. The report lists the first 1,500 changed words.`)); }).filter(Boolean);
    const y = list.scrollTop; list.replaceChildren(...parts); list.scrollTop = y; list.hidden = list.previousSibling.hidden = !parts.length;
  }
  /** What differs besides the words, for the end of the redline and for the report: only the groups that are switched on. */
  function also() {
    const r = GROUPS.filter(([g]) => on[g]).map(([g, n]) => [n, N.filter((x) => x.g === g).slice(0, 500).map(lineOf)]).filter((x) => x[1].length); if (on.facts && FD.rows.length) r.push(["Facts about the files", FD.rows.map(([n, a, b]) => `${n}. Old: ${a}. New: ${b}`)]);
    if (r.length && eye.at >= 0) r.push(["Not complete", [`Pictures and marks were compared up to page ${eye.at} of ${R.pairs.length} only.`]]); return r;
  }
  const cut = (s, n = 260) => (s.length > n ? s.slice(0, n) + "…" : s);
  const find = (c) => { if (c.pa == null && c.pb == null) return at; const i = R.pairs.findIndex(([a, b]) => (c.kind === "added" || c.pa == null ? b === c.pb : a === c.pa)); return i < 0 ? 0 : i; };
  function pick(i) { sel = i; if (mode === "one" && i < R.changes.length) return view.go(i); if (mode === "one") { mode = "text"; md.set("text", true); } at = find(A[i]); if (mode === "pic") { mode = "text"; md.set("text", true); show(); } else show(); stage.scrollIntoView({ block: "nearest" }); }
  const jump = (d) => { const l = shown(), n = l.length; if (n) pick(l[sel < 0 ? (d > 0 ? 0 : n - 1) : (l.indexOf(sel) + d + n) % n]); };
  const turn = (d) => { at = Math.max(0, Math.min(R.pairs.length - 1, at + d)); sel = -1; show(); };
  async function pageOf(k, n, w) { return n == null ? null : render(W[k].pg[n], { width: w }); }
  function boxes(k, n, scale) { const r = []; N.forEach((x, i) => { if (isOn(x)) for (const b of x.boxes) if (b[0] === k && b[1] === n) r.push({ i: i + R.changes.length, cls: x.g === "look" ? "dfr-look" : "dfr-form", x: b[2] * scale, y: b[3] * scale, w: b[4] * scale, h: b[5] * scale }); }); R.changes.forEach((c, i) => { if (isOn(A[i])) for (const w of k ? c.ins : c.del) if (w.p === n) for (const b of w.boxes) r.push({ i, x: b.x * scale, y: b.y * scale, w: b.w * scale, h: b.h * scale }); }); return r; }
  /** What the marks mean in this view. */
  const legend = () => { const sw = (c, t) => el("span", {}, el("i." + c), " " + t), has = (g) => A.some((x) => x.g === g && isOn(x) && x.boxes?.length), c = R.changes.length; key.replaceChildren(...(mode === "one" ? [el("span", {}, el("del", {}, "Struck out"), " is only in the old file"), el("span", {}, el("ins", {}, "Underlined"), " is only in the new file")] : mode === "pic" ? [sw("del", "Only in the old file"), sw("ins", "Only in the new file"), el("span", {}, "Grey is the same in both")] : [c && sw("dfr-kd", "Only in old"), c && sw("dfr-ki", "Only in new"), has("look") && sw("dfr-kl", "Looks different"), has("form") && sw("dfr-kf", "Font, colour, size or place")].filter(Boolean))); key.hidden = !key.children.length; };
  /** On a phone the pages are drawn larger than the screen, so that they can be read. One press shows the whole width. */
  const size1 = () => { stage.classList.toggle("near", near); zoom.textContent = near ? "−" : "+"; zoom.setAttribute("aria-label", near ? "Show the whole width of the page" : "Show the page larger"); };
  /** Both pages move together, whatever lies between them. */
  function link(a, b) { a.addEventListener("scroll", () => { const [y, x] = a.was || [0, 0]; a.was = [a.scrollTop, a.scrollLeft]; const dy = a.scrollTop - y, dx = a.scrollLeft - x; if (!dy && !dx || !b.isConnected) return; b.scrollTop += dy; b.scrollLeft += dx; b.was = [b.scrollTop, b.scrollLeft]; }, { passive: true }); }
  /** Brings the chosen change into sight on both pages. Where one page has no mark, the same height is shown. */
  function aim() {
    if (mode !== "text") return; const P = [paneA, paneB].map((p) => { const g = p.querySelector(".cmpg"), n = p.querySelector(".now"); return { p, g, at: g && n && [(n.offsetTop + n.offsetHeight / 2) / g.offsetHeight, (n.offsetLeft + n.offsetWidth / 2) / g.offsetWidth] }; });
    for (const [i, { p, g, at }] of P.entries()) { if (!g) continue; const t = at || P[1 - i].at; p.scrollTop = t ? t[0] * g.offsetHeight - p.clientHeight * 0.4 : 0; p.scrollLeft = (t ? t[1] : 0.4) * g.offsetWidth - p.clientWidth / 2; p.was = [p.scrollTop, p.scrollLeft]; }
  }
  const phone = () => matchMedia("(max-width:640px)").matches;
  async function show(still) {
    const g = ++gen, [a, b] = R.pairs[at] || [0, 0]; pos.textContent = a == null ? `Page ${b + 1}, only new` : b == null ? `Page ${a + 1}, only old` : a === b ? `Page ${a + 1}` : `Pages ${a + 1} and ${b + 1}`; cn.textContent = sel >= 0 ? where() : ""; pct.textContent = "";
    bar.hidden = pct.hidden = mode === "one"; legend(); if (mode === "one") { stage.className = "cmstage"; stage.replaceChildren(view.box); view.go(sel, true); return; }
    if (mode === "text") {
      stage.className = "cmstage two"; size1(); if (paneA.parentNode !== stage) stage.replaceChildren(el("div", {}, el("b.small", {}, "Old: " + F[0].name), paneA), el("div", {}, el("b.small", {}, "New: " + F[1].name), paneB));
      for (const [k, n, pane] of [[0, a, paneA], [1, b, paneB]]) {
        const c = await pageOf(k, n, phone() ? 1400 : 1000); if (g !== gen) return;
        if (!c) { pane.replaceChildren(el("p.small", {}, `This page is not in the ${k ? "new" : "old"} file.`)); continue; }
        c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${n + 1}`); const W0 = c.width, H0 = c.height;
        const pg = el("div.cmpg", {}, c, boxes(k, n, c.scale).map((x) => el("i." + (x.cls || (k ? "ins" : "del")) + (x.i === sel ? ".now" : ""), { onclick: () => pick(x.i), style: { left: (x.x / W0) * 100 + "%", top: (x.y / H0) * 100 + "%", width: (x.w / W0) * 100 + "%", height: (x.h / H0) * 100 + "%" } }))); const y = pane.scrollTop, x = pane.scrollLeft; pane.replaceChildren(pg); if (still && (x || y)) { pane.scrollTop = y; pane.scrollLeft = x; pane.was = [pane.scrollTop, pane.scrollLeft]; }
      } if (!still) aim();
    } else {
      stage.className = "cmstage"; size1(); const [x, y] = [await pageOf(0, a, 1100), await pageOf(1, b, 1100)]; if (g !== gen) return;
      const r = pixels(x, y, 110 - f.val.thr * 10); r.canvas.setAttribute("role", "img"); r.canvas.setAttribute("aria-label", "Overlay of both pages");
      stage.replaceChildren(el("div.cmpane", { tabindex: "0", role: "region", "aria-label": "Both pages over each other" }, r.canvas));
      pct.textContent = r.n < 12 ? "These two pages look the same." : `${(r.share * 100).toFixed(r.share < 0.01 ? 2 : 1)}% of the page looks different.` + (vis.length ? ` Pages that look different: ${list2()}.` : "");
    }
  }
  const list2 = () => vis.filter((v) => v.n >= 12).map((v) => { const [a, b] = R.pairs[v.i]; return a == null ? `${b + 1} of the new file` : b == null ? `${a + 1} of the old file` : a + 1; }).join(", ") || "none";
  async function scanAll() {
    if (vis.length) return; const me = R, thr = f.val.thr;
    await job(m, null, async (p) => { const v = []; for (let i = 0; i < R.pairs.length; i++) { if (me !== R || mode !== "pic" || thr !== f.val.thr) return; const [a, b] = R.pairs[i], r = pixels(await pageOf(0, a, 600), await pageOf(1, b, 600), 110 - f.val.thr * 10); v.push({ i, n: a == null || b == null ? 1e6 : r.n }); p((i + 1) / R.pairs.length, `Looking at page ${i + 1} of ${R.pairs.length}`); } vis = v; });
    if (me === R && vis.length && mode === "pic") pct.textContent += ` Pages that look different: ${list2()}.`;
  }
  async function report(p) {
    const P = await L.lib(), doc = await P.PDFDocument.create(), X = 842, Y = 595; let pg = doc.addPage([X, Y]), y = Y - 48;
    const line = async (t, o = {}) => { const s = o.size || 10; const max = X - 80 - (o.x || 0); const ws = t.split(/\s+/); let l = ""; const put = async () => { if (y < 40) { pg = doc.addPage([X, Y]); y = Y - 44; } await drawLine(doc, pg, l, { x: 40 + (o.x || 0), y, size: s, bold: o.bold, color: o.color || "#17130F" }); y -= s * 1.45; }; for (const w of ws) { const n = l ? l + " " + w : w; if (l && (await measure(doc, n, { size: s, bold: o.bold })) > max) { await put(); l = w; } else l = n; } if (l) await put(); y -= o.gap || 0; };
    await line("Comparison report", { size: 22, bold: true, gap: 4 }); await line(`Old: ${F[0].name} (${plural(F[0].pages, "page")})`); await line(`New: ${F[1].name} (${plural(F[1].pages, "page")})`); await line(new Date().toLocaleString("en-IN"), { color: "#5C544A", gap: 8 });
    await line(vb.textContent, { size: 14, bold: true }); if (vs.textContent) await line(vs.textContent, { gap: 4 }); if (eye.at >= 0) await line(`Pictures and marks were compared up to page ${eye.at} of ${R.pairs.length} only.`, { color: "#B42318" });
    const off = GROUPS.filter(([g]) => !on[g] && (g === "facts" ? FD.rows.length : A.some((x) => x.g === g))).map((x) => x[1]); if (off.length) await line(`Switched off, so not in this report: ${off.join(", ")}.`, { gap: 4 });
    const texts = shown().filter((i) => i < R.changes.length).map((i) => [i, R.changes[i], A[i].g]).sort((x, y) => (x[2] === "key" ? 0 : 1) - (y[2] === "key" ? 0 : 1) || x[0] - y[0]);
    for (const [h, l] of also()) { await line(h, { size: 12, bold: true, gap: 2 }); for (const s of l) await line(s, { x: 14 }); y -= 6; } if (texts.length) await line("Changed words", { size: 12, bold: true, gap: 2 });
    for (const [n, [i, c]] of texts.slice(0, 1500).entries()) { p((n / Math.min(1500, texts.length)) * 0.4, "Writing the list…"); await line(`${i + 1}. ${c.kind === "moved" ? (c.pa === c.pb ? `Moved on page ${c.pa + 1}` : `Moved, from page ${c.pa + 1} to page ${c.pb + 1}`) : `${c.kind[0].toUpperCase() + c.kind.slice(1)}, page ${(c.kind === "added" ? c.pb : c.pa) + 1}`}${c.flags.length ? " [" + c.flags.join(", ") + "]" : ""}${c.cell ? `. ${c.cell}` : ""}${c.dates ? `. ${c.dates.join(", now ")}` : ""}`, { bold: true }); if (c.kind === "moved") await line(cut(c.b, 600), { x: 14 }); else { if (c.a) await line("Old: " + cut(c.a, 600), { x: 14, color: "#B42318" }); if (c.b) await line("New: " + cut(c.b, 600), { x: 14, color: "#0A6B49" }); } y -= 3; }
    const todo = R.pairs.filter(([a, b]) => a == null || b == null || (mode === "pic" ? true : boxes(0, a, 1).length || boxes(1, b, 1).length)).slice(0, 100); if (texts.length > 1500) await line(`${(texts.length - 1500).toLocaleString("en-IN")} more changes are not listed here.`, { bold: true }); if (todo.length === 100) await line("At most 100 pages are drawn below.", { bold: true });
    for (const [i, [a, b]] of todo.entries()) {
      p(0.4 + (i / todo.length) * 0.6, `Drawing page ${i + 1} of ${todo.length}`); pg = doc.addPage([X, Y]);
      if (mode === "pic") {
        const r = pixels(await pageOf(0, a, 1100), await pageOf(1, b, 1100), 110 - f.val.thr * 10), c = r.canvas, z = Math.min((X - 48) / c.width, (Y - 60) / c.height); await drawLine(doc, pg, `Overlay: old page ${a == null ? "none" : a + 1}, new page ${b == null ? "none" : b + 1}. Red is only in the old file, blue only in the new one.`, { x: 24, y: Y - 26, size: 10, bold: true });
        pg.drawImage(await doc.embedJpg(await toBytes(c, "image/jpeg", 0.85)), { x: 24, y: Y - 36 - c.height * z, width: c.width * z, height: c.height * z }); continue;
      }
      for (const [k, n] of [[0, a], [1, b]]) {
        const x0 = k ? X / 2 + 6 : 24, bw = X / 2 - 30, bh = Y - 60; await drawLine(doc, pg, `${k ? "New" : "Old"}, ${n == null ? "no such page" : "page " + (n + 1)}`, { x: x0, y: Y - 26, size: 10, bold: true });
        const c = await pageOf(k, n, 1100); if (!c) continue; const g = c.getContext("2d"); g.globalCompositeOperation = "multiply"; g.fillStyle = k ? "#A5E3BE" : "#FFB4A8"; for (const q of boxes(k, n, c.scale)) if (!q.cls) g.fillRect(q.x, q.y, q.w, q.h); g.globalCompositeOperation = "source-over"; g.lineWidth = 3; for (const q of boxes(k, n, c.scale)) if (q.cls) { g.strokeStyle = q.cls === "dfr-look" ? "#1D4ED8" : "#7A3E9D"; if (q.cls === "dfr-look") g.strokeRect(q.x - 3, q.y - 3, q.w + 6, q.h + 6); else g.strokeRect(q.x, q.y + q.h, q.w, 0.1); }
        const s = Math.min(bw / c.width, bh / c.height), im = await doc.embedJpg(await toBytes(c, "image/jpeg", 0.82)); pg.drawImage(im, { x: x0, y: Y - 36 - c.height * s, width: c.width * s, height: c.height * s }); pg.drawRectangle({ x: x0, y: Y - 36 - c.height * s, width: c.width * s, height: c.height * s, borderWidth: 0.5, borderColor: P.grayscale(0.6), opacity: 0 });
      }
    }
    doc.setTitle("Comparison report"); return out(`${stem(F[1].name)}-comparison.pdf`, await savePdf(doc));
  }
  return { take: dz.take };
} };
export default { "compare-pdf": compare };
