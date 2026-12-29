// Compare two PDFs: word differences side by side, or a pixel overlay. Saves a report.
import { L, el, openJs, render, out, download, stem, plural, toBytes, drawLine, measure, savePdf, size, UserError } from "./core.js";
import { dropzone, fields } from "./ui.js";
import { choice, button, wordBoxes, job, meter, put, ocrOpts, ocrNote, keepLang } from "./kit.js";

const NEG = /^(?:not|no|never|none|nor|neither|cannot|without|unless|except|नहीं|नही|न|मत|बिना)$|n['’]t$/i, clean = (s) => s.replace(/^[^\p{L}\p{M}\p{N}₹$€£%]+|[^\p{L}\p{M}\p{N}%]+$/gu, "");
const DATE = /\b\d{1,2}[-/.]\d{1,2}[-/.]\d{2,4}\b|\b(?:19|20)\d{2}[-/.]\d{1,2}[-/.]\d{1,2}\b|\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+\d{1,4}|\b\d{1,2}(?:st|nd|rd|th)?\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*/i;
const text = (ws) => ws.map((w) => w.s).join(" ");
async function readWords(d, o, progress) {
  const ws = [], dims = [], pg = [], scanned = [], needs = [];
  for (let i = 1; i <= d.numPages; i++) { const p = await d.getPage(i), t = `Reading page ${i} of ${d.numPages}`, r = await wordBoxes(p, { ...o, onProgress: (x) => progress((i - 1 + x) / d.numPages, t + " with OCR") }); pg.push(r.page); if (r.scanned) scanned.push(i); else if (r.needs) needs.push(i); dims.push({ w: r.w, h: r.h }); for (const w of r.words) ws.push({ s: w.s, boxes: w.boxes, p: i - 1 }); p.cleanup(); progress(i / d.numPages, t); }
  return { ws, dims, pg, scanned, needs };
}
const norm = (o) => (s) => { s = s.normalize("NFKC"); if (o.punct) s = s.replace(/[^\p{L}\p{M}\p{N}%₹$€£]/gu, "") || s; else s = s.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-"); return o.cs ? s.toLowerCase() : s; };
const run = (D, a, b, ms) => new Promise((r) => D.diffArrays(a, b, { timeout: ms, callback: (x) => r(x?.value || x) }));
/** -> {changes, map: how pages line up} */
export async function diffDocs(A, B, o, progress) {
  const D = await L.diff(), k = norm(o), a = A.ws.map((w) => k(w.s)), b = B.ws.map((w) => k(w.s));
  progress?.(0.9, "Comparing the words…");
  let parts = await run(D, a, b, 12000), rough = false;
  if (!parts) { // very different files: go page by page
    rough = true; parts = []; const n = Math.max(A.dims.length, B.dims.length), of = (X, x, i) => x.filter((_, j) => X.ws[j].p === i);
    for (let i = 0; i < n; i++) { const x = of(A, a, i), y = of(B, b, i); parts.push(...((await run(D, x, y, 1500)) || [{ removed: true, count: x.length }, { added: true, count: y.length }])); }
  }
  let i = 0, j = 0, cur = null; const ch = [], pair = {}, gap = 2; let since = 99;
  for (const p of parts) {
    const n = p.count ?? p.value.length;
    if (!p.added && !p.removed) { for (let q = 0; q < n; q++) { const x = `${A.ws[i + q].p},${B.ws[j + q].p}`; pair[x] = (pair[x] || 0) + 1; } i += n; j += n; since += n; if (cur && since > gap) cur = null; continue; }
    if (!n) continue;
    if (!cur) ch.push((cur = { del: [], ins: [], pa: A.ws[Math.min(i, A.ws.length - 1)]?.p ?? 0, pb: B.ws[Math.min(j, B.ws.length - 1)]?.p ?? 0, i, j }));
    else if (since) { /* a word or two between edits: one change to read */ }
    since = 0;
    if (p.removed) { cur.del.push(...A.ws.slice(i, i + n)); i += n; } else { cur.ins.push(...B.ws.slice(j, j + n)); j += n; }
    cur.i2 = i; cur.j2 = j;
  }
  for (const c of ch) {
    if (c.del.length) c.pa = c.del[0].p; if (c.ins.length) c.pb = c.ins[0].p;
    c.kind = !c.del.length ? "added" : !c.ins.length ? "removed" : "changed";
    c.a = text(A.ws.slice(c.i, c.i2)); c.b = text(B.ws.slice(c.j, c.j2));
    const nums = (ws) => ws.filter((w) => /\p{N}/u.test(w.s)).map((w) => clean(w.s)).join(" "), neg = (ws) => ws.map((w) => clean(w.s)).filter((w) => NEG.test(w)).length, near = (X, x, y) => text(X.ws.slice(Math.max(0, x - 2), y + 2));
    c.flags = [];
    if (nums(c.del) !== nums(c.ins)) { const da = near(A, c.i, c.i2).match(DATE)?.[0], db = near(B, c.j, c.j2).match(DATE)?.[0]; c.flags.push((da || db) && da !== db ? "date" : "number"); }
    const na = neg(c.del), nb = neg(c.ins); if (nb > na) c.flags.push("“not” added"); else if (na > nb) c.flags.push("“not” removed");
  }
  return { changes: ch, pairs: pairUp(A.dims.length, B.dims.length, pair), rough };
}
function pairUp(na, nb, pair) {
  const best = Array(na).fill(null), top = Array(na).fill(0), used = new Set();
  for (const x in pair) { const [a, b] = x.split(",").map(Number); if (pair[x] > top[a]) { top[a] = pair[x]; best[a] = b; } }
  const seen = Object.keys(pair).length; for (let i = 0; i < na; i++) { if (best[i] == null && (!seen || na === nb) && i < nb && !best.includes(i)) best[i] = i; if (best[i] != null) used.add(best[i]); }
  const res = []; let nx = 0;
  for (let i = 0; i < na; i++) { if (best[i] != null) while (nx < best[i]) { if (!used.has(nx)) res.push([null, nx]); nx++; } res.push([i, best[i]]); if (best[i] != null) nx = Math.max(nx, best[i] + 1); }
  for (; nx < nb; nx++) if (!used.has(nx)) res.push([null, nx]);
  return res;
}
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
  let F = [], D = [], W = null, R = null, at = 0, sel = -1, mode = "text", gen = 0, vis = [], only = false;
  const slots = el("ul.files"), m = meter({ stop: true }), go = button("Compare", () => start(), "", { disabled: true });
  const dz = dropzone({ multi: true, label: "Choose two files", onfiles: (x) => { const p = x.filter((f) => f.pdf); F = [...F, ...p].slice(-2); draw(); } });
  const f = fields([...ocrOpts(), { id: "cs", label: "Ignore capital letters", type: "check" }, { id: "punct", label: "Ignore punctuation", type: "check" }, { id: "thr", label: "Sensitivity to small colour differences", type: "range", min: 1, max: 10, def: 6, hint: "For the picture view." }]);
  const res = el("div.plate.out", { hidden: true });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Two files"), dz.box, slots), el("section.step", {}, el("h2", {}, "2. Options"), f.box), el("section.step.run", {}, el("p.acts", {}, go), m.box)), res);
  function draw() {
    slots.replaceChildren(...F.map((x, i) => el("li", {}, el("span", {}, el("b", {}, `${F.length < 2 ? "File" : i ? "New" : "Old"}: ${x.name}`), el("i", {}, `${size(x.size)} · ${plural(x.pages, "page")}`)), F.length === 2 && !i && button("Swap", () => { F.reverse(); draw(); }), el("button.ib", { type: "button", "aria-label": "Remove " + x.name, onclick: () => { F.splice(i, 1); draw(); } }, "×"))));
    go.disabled = F.length < 2; res.hidden = true;
  }
  const start = () => job(m, go, async (p) => {
    for (const d of D) d.loadingTask.destroy(); D = []; gen++; res.hidden = true; vis = [];
    D = [await openJs(F[0].bytes), await openJs(F[1].bytes)];
    const O = { ocr: f.val.ocr, langs: f.val.langs }; keepLang(O.langs);
    W = [await readWords(D[0], O, (x, t) => p(x * 0.4, "Old file: " + t)), await readWords(D[1], O, (x, t) => p(0.4 + x * 0.4, "New file: " + t))];
    R = await diffDocs(W[0], W[1], f.val, p); at = 0; sel = -1;
    const noText = W.map((x) => !x.ws.length);
    build(noText); res.hidden = false; await show();
  });
  let paneA, paneB, bar, list, stage, pos, cn, pct;
  function build(noText) {
    const c = R.changes, add = c.reduce((a, x) => a + x.ins.length, 0), del = c.reduce((a, x) => a + x.del.length, 0), flagged = c.filter((x) => x.flags.length);
    mode = noText[0] && noText[1] ? "pic" : "text";
    paneA = el("div.cmpane", { tabindex: "0", role: "region", "aria-label": "Old file" }); paneB = el("div.cmpane", { tabindex: "0", role: "region", "aria-label": "New file" }); stage = el("div.cmstage"); pos = el("span.small", { role: "status" }); cn = el("span.small", { role: "status" }); pct = el("p.small", { role: "status" });
    const md = choice("View", [["text", "Text, side by side"], ["pic", "Picture overlay"]], mode, (v) => { mode = v; show(); if (v === "pic") scanAll(); });
    bar = el("div.tools", {}, el("button.ib", { type: "button", "aria-label": "Previous page", onclick: () => turn(-1) }, "‹"), pos, el("button.ib", { type: "button", "aria-label": "Next page", onclick: () => turn(1) }, "›"), el("span.sep"), button("Previous change", () => jump(-1)), button("Next change", () => jump(1)), cn);
    list = el("ol.cmlist"); const filter = el("label.cmck", {}, el("input", { type: "checkbox", onchange: (e) => { only = e.target.checked; items(); } }), ` Only numbers, dates and “not” (${flagged.length})`); only = false;
    put(res, el("div.verdict" + (c.length ? ".cmdiff" : ""), {}, el("b", {}, c.length ? plural(c.length, "change") : noText[0] || noText[1] ? "No text to compare" : "No text changes"), el("span", {}, c.length ? `${plural(del, "word")} removed, ${add.toLocaleString("en-IN")} added` : "")),
      (noText[0] || noText[1]) && el("p.bad", {}, noText[0] && noText[1] ? "Neither file has readable text, so only the picture view works. Turn on OCR to compare the words of a scan." : `The ${noText[0] ? "old" : "new"} file has no readable text. Turn on OCR, or use the picture view.`),
      ...W.map((x, i) => { const t = ocrNote(x, f.val.langs); return t && el("p.note", {}, `${i ? "New" : "Old"} file: ${t[0].toLowerCase()}${t.slice(1)}`); }),
      R.rough && el("p.note", {}, "These files are very different, so they were compared page by page. Moved text shows as removed and added."),
      flagged.length && el("p.note", {}, el("b", {}, "Check these first: "), [["number", "changed number"], ["date", "changed date"], ["“not” added", "added “not” or “no”"], ["“not” removed", "removed “not” or “no”"]].map(([k, n]) => [flagged.filter((x) => x.flags.includes(k)).length, n]).filter((x) => x[0]).map(([a, n]) => (n.startsWith("changed") ? plural(a, n) : `${a} ${n}`)).join(", ") + "."),
      md.box, bar, pct, stage, el("p.acts", {}, button("Save report (PDF)", (e) => job(m, e.target, report), "")), c.length ? el("h3", {}, "Every change") : "", flagged.length ? filter : "", list);
    items();
  }
  function items() {
    const c = R.changes.map((x, i) => [x, i]).filter(([x]) => !only || x.flags.length);
    list.replaceChildren(...c.slice(0, 1000).map(([x, i]) => el("li", { value: String(i + 1) }, el("button", { type: "button", onclick: () => pick(i) }, el("small", {}, x.kind === "added" ? `Added, page ${x.pb + 1}` : x.kind === "removed" ? `Removed, page ${x.pa + 1}` : `Changed, page ${x.pa + 1}${x.pa !== x.pb ? ` to ${x.pb + 1}` : ""}`), x.flags.map((t) => el("em", {}, " " + t)), el("span", {}, x.a && el("del", {}, cut(x.a)), x.a && x.b && " ", x.b && el("ins", {}, cut(x.b)))))), ...(c.length > 1000 ? [el("li", {}, `${c.length - 1000} more changes are in the report.`)] : []));
  }
  const cut = (s, n = 260) => (s.length > n ? s.slice(0, n) + "…" : s);
  const find = (c) => { const i = R.pairs.findIndex(([a, b]) => (c.kind === "added" ? b === c.pb : a === c.pa)); return i < 0 ? 0 : i; };
  function pick(i) { sel = i; at = find(R.changes[i]); if (mode === "pic") { mode = "text"; bar.previousSibling.firstChild.click(); } else show(); stage.scrollIntoView({ block: "nearest" }); }
  const jump = (d) => { if (!R.changes.length) return; pick((sel + d + R.changes.length) % R.changes.length || 0); };
  const turn = (d) => { at = Math.max(0, Math.min(R.pairs.length - 1, at + d)); sel = -1; show(); };
  async function pageOf(k, n, w) { return n == null ? null : render(W[k].pg[n], { width: w }); }
  function boxes(k, n, scale) { const r = []; R.changes.forEach((c, i) => { for (const w of k ? c.ins : c.del) if (w.p === n) for (const b of w.boxes) r.push({ i, x: b.x * scale, y: b.y * scale, w: b.w * scale, h: b.h * scale }); }); return r; }
  async function show() {
    const g = ++gen, [a, b] = R.pairs[at] || [0, 0]; pos.textContent = `Pages ${a == null ? "–" : a + 1} and ${b == null ? "–" : b + 1}`; cn.textContent = sel >= 0 ? `Change ${sel + 1} of ${R.changes.length}` : ""; pct.textContent = "";
    if (mode === "text") {
      stage.className = "cmstage two"; if (paneA.parentNode !== stage) stage.replaceChildren(el("div", {}, el("b.small", {}, "Old: " + F[0].name), paneA), el("div", {}, el("b.small", {}, "New: " + F[1].name), paneB));
      for (const [k, n, pane] of [[0, a, paneA], [1, b, paneB]]) {
        const c = await pageOf(k, n, 1000); if (g !== gen) return;
        if (!c) { pane.replaceChildren(el("p.small", {}, `This page is not in the ${k ? "new" : "old"} file.`)); continue; }
        c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${n + 1}`); const W0 = c.width, H0 = c.height;
        const pg = el("div.cmpg", {}, c, boxes(k, n, c.scale).map((x) => el("i." + (k ? "ins" : "del") + (x.i === sel ? ".now" : ""), { onclick: () => pick(x.i), style: { left: (x.x / W0) * 100 + "%", top: (x.y / H0) * 100 + "%", width: (x.w / W0) * 100 + "%", height: (x.h / H0) * 100 + "%" } }))); pane.replaceChildren(pg);
        const now = pg.querySelector(".now"); pane.scrollTop = now ? now.offsetTop - pane.clientHeight / 3 : 0;
      }
    } else {
      stage.className = "cmstage"; const [x, y] = [await pageOf(0, a, 1100), await pageOf(1, b, 1100)]; if (g !== gen) return;
      const r = pixels(x, y, 110 - f.val.thr * 10); r.canvas.setAttribute("role", "img"); r.canvas.setAttribute("aria-label", "Overlay of both pages");
      stage.replaceChildren(el("p.small.cmkey", {}, el("i.del"), " only in the old file ", el("i.ins"), " only in the new file, grey is the same in both"), el("div.cmpane", {}, r.canvas));
      pct.textContent = r.n < 12 ? "These two pages look the same." : `${(r.share * 100).toFixed(r.share < 0.01 ? 2 : 1)}% of the page looks different.` + (vis.length ? ` Pages that look different: ${list2()}.` : "");
    }
  }
  const list2 = () => vis.filter((v) => v.n >= 12).map((v) => (R.pairs[v.i][0] ?? R.pairs[v.i][1]) + 1).join(", ") || "none";
  async function scanAll() {
    if (vis.length) return; const me = R;
    await job(m, null, async (p) => { const v = []; for (let i = 0; i < R.pairs.length; i++) { if (me !== R || mode !== "pic") return; const [a, b] = R.pairs[i], r = pixels(await pageOf(0, a, 600), await pageOf(1, b, 600), 110 - f.val.thr * 10); v.push({ i, n: a == null || b == null ? 1e6 : r.n }); p((i + 1) / R.pairs.length, `Looking at page ${i + 1} of ${R.pairs.length}`); } vis = v; });
    if (me === R && vis.length && mode === "pic") pct.textContent += ` Pages that look different: ${list2()}.`;
  }
  async function report(p) {
    const P = await L.lib(), doc = await P.PDFDocument.create(), X = 842, Y = 595; let pg = doc.addPage([X, Y]), y = Y - 48;
    const line = async (t, o = {}) => { const s = o.size || 10; const max = X - 80 - (o.x || 0); const ws = t.split(/\s+/); let l = ""; const put = async () => { if (y < 40) { pg = doc.addPage([X, Y]); y = Y - 44; } await drawLine(doc, pg, l, { x: 40 + (o.x || 0), y, size: s, bold: o.bold, color: o.color || "#17130F" }); y -= s * 1.45; }; for (const w of ws) { const n = l ? l + " " + w : w; if (l && (await measure(doc, n, { size: s, bold: o.bold })) > max) { await put(); l = w; } else l = n; } if (l) await put(); y -= o.gap || 0; };
    await line("Comparison report", { size: 22, bold: true, gap: 4 }); await line(`Old: ${F[0].name} (${plural(F[0].pages, "page")})`); await line(`New: ${F[1].name} (${plural(F[1].pages, "page")})`); await line(new Date().toLocaleString("en-IN"), { color: "#5C544A", gap: 8 });
    await line(R.changes.length ? `${plural(R.changes.length, "text change")}` : "No text changes", { size: 14, bold: true, gap: 4 });
    for (const [i, c] of R.changes.slice(0, 1500).entries()) { p((i / Math.min(1500, R.changes.length)) * 0.4, "Writing the list…"); await line(`${i + 1}. ${c.kind[0].toUpperCase() + c.kind.slice(1)}, page ${(c.kind === "added" ? c.pb : c.pa) + 1}${c.flags.length ? " [" + c.flags.join(", ") + "]" : ""}`, { bold: true }); if (c.a) await line("Old: " + cut(c.a, 600), { x: 14, color: "#B42318" }); if (c.b) await line("New: " + cut(c.b, 600), { x: 14, color: "#0B4FB3" }); y -= 3; }
    const todo = R.pairs.filter(([a, b]) => a == null || b == null || (mode === "pic" ? true : R.changes.some((c) => c.del.some((w) => w.p === a) || c.ins.some((w) => w.p === b)))).slice(0, 100);
    for (const [i, [a, b]] of todo.entries()) {
      p(0.4 + (i / todo.length) * 0.6, `Drawing page ${i + 1} of ${todo.length}`); pg = doc.addPage([X, Y]);
      if (mode === "pic") {
        const r = pixels(await pageOf(0, a, 1100), await pageOf(1, b, 1100), 110 - f.val.thr * 10), c = r.canvas, z = Math.min((X - 48) / c.width, (Y - 60) / c.height); await drawLine(doc, pg, `Overlay: old page ${a == null ? "none" : a + 1}, new page ${b == null ? "none" : b + 1}. Red is only in the old file, blue only in the new one.`, { x: 24, y: Y - 26, size: 10, bold: true });
        pg.drawImage(await doc.embedJpg(await toBytes(c, "image/jpeg", 0.85)), { x: 24, y: Y - 36 - c.height * z, width: c.width * z, height: c.height * z }); continue;
      }
      for (const [k, n] of [[0, a], [1, b]]) {
        const x0 = k ? X / 2 + 6 : 24, bw = X / 2 - 30, bh = Y - 60; await drawLine(doc, pg, `${k ? "New" : "Old"}, ${n == null ? "no such page" : "page " + (n + 1)}`, { x: x0, y: Y - 26, size: 10, bold: true });
        const c = await pageOf(k, n, 1100); if (!c) continue; const g = c.getContext("2d"); g.globalCompositeOperation = "multiply"; g.fillStyle = k ? "#A9CBFF" : "#FFB4A8"; for (const q of boxes(k, n, c.scale)) g.fillRect(q.x, q.y, q.w, q.h);
        const s = Math.min(bw / c.width, bh / c.height), im = await doc.embedJpg(await toBytes(c, "image/jpeg", 0.82)); pg.drawImage(im, { x: x0, y: Y - 36 - c.height * s, width: c.width * s, height: c.height * s }); pg.drawRectangle({ x: x0, y: Y - 36 - c.height * s, width: c.width * s, height: c.height * s, borderWidth: 0.5, borderColor: P.grayscale(0.6), opacity: 0 });
      }
    }
    doc.setTitle("Comparison report"); const o = out(`${stem(F[1].name)}-comparison.pdf`, await savePdf(doc)); download(o.blob, o.name);
  }
  return { take: dz.take };
} };
export default { "compare-pdf": compare };
