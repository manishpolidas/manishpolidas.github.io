// Quick facts on many files: pages, size, page size, lock and words of a whole pile of PDFs in one list.
// Files are opened one at a time in one shared engine, and only the facts are kept, so 300 files stay light.
import { L, el, drawn, download, out, size, sniff, stem, tick, UserError } from "./core.js";
import { dropzone, meter, busy, toast, dialog, askPassword, handTo } from "./ui.js";
import { button } from "./kit.js";

const PJ = new URL("../vendor/pdfjs/", import.meta.url).href, SLOW = 60000; // a file that gives nothing for this long is left
const num = (n) => n.toLocaleString("en"), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`, name = (a, b) => a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });

/* ---------- Paper ---------- */
const PAPER = [["A4", 595.3, 841.9], ["Letter", 612, 792], ["Legal", 612, 1008], ["A3", 841.9, 1190.6], ["A5", 419.5, 595.3], ["Tabloid", 792, 1224], ["Half letter", 396, 612], ["Executive", 522, 756], ["A6", 297.6, 419.5], ["A2", 1190.6, 1683.8], ["A1", 1683.8, 2383.9], ["A0", 2383.9, 3370.4], ["B5", 498.9, 708.7], ["B4", 708.7, 1000.6], ["B5 (Japan)", 515.9, 728.5], ["B4 (Japan)", 728.5, 1031.8]];
const inches = /-(US|CA)$/i.test(navigator.language || "");
/** Width and height in points, as the page is seen -> "A4", "Letter sideways", "21 × 10 cm". unit: in, cm or mm, else by the language of the browser. */
export function paper(w, h, unit = inches ? "in" : "cm") {
  const a = Math.min(w, h), b = Math.max(w, h), p = PAPER.find(([, x, y]) => Math.abs(a - x) < 6 && Math.abs(b - y) < 6); if (p) return p[0] + (w > h ? " sideways" : "");
  const n = (v) => String(unit === "mm" ? Math.round(v / 2.83465) : +(unit === "in" ? v / 72 : v / 28.3465).toFixed(1)); return `${n(w)} × ${n(h)} ${unit}`;
}
/** [3, 4, 5, 9] -> "pages 3 to 5 and 9". most: how many parts to name. */
export function pageWords(l, most = Infinity) {
  const r = []; for (let i = 0; i < l.length; i++) { let j = i; while (l[j + 1] === l[j] + 1) j++; r.push([i, j]); i = j; }
  const s = r.slice(0, most).flatMap(([i, j]) => (i === j ? num(l[i]) : j === i + 1 ? [num(l[i]), num(l[j])] : `${num(l[i])} to ${num(l[j])}`)), rest = r.slice(most).reduce((n, [i, j]) => n + j - i + 1, 0); return `page${l.length === 1 ? "" : "s"} ${rest || s.length < 2 ? s.join(", ") : `${s.slice(0, -1).join(", ")} and ${s.at(-1)}`}${rest ? ` and ${num(rest)} more` : ""}`;
}
/** Which value most files share, or null when fewer than 60 in 100 do. */
function usual(l) { const c = new Map(); for (const x of l) c.set(x, (c.get(x) || 0) + 1); const [v, n] = [...c].sort((a, b) => b[1] - a[1])[0] || []; return n >= 2 && n >= l.length * 0.6 ? v : null; }

/* ---------- Reading one file ---------- */
/** "text", "scan" for a page that is a picture, or "blank". Only pages with few words are looked at closely. */
async function kindOf(pg) {
  const s = (await pg.getTextContent()).items.map((x) => x.str || "").join("").replace(/\s/g, ""); if (s.length >= 120) return "text";
  const d = await drawn(pg), A = d.w * d.h_, cover = d.pics.reduce((n, p) => n + (p.x2 - p.x) * (p.y2 - p.y), 0) / A;
  if (cover > 0.55 || (s.length < 4 && (cover > 0.2 || d.shapes.length > 30))) return "scan";
  return s.length || d.pics.length || d.shapes.length ? "text" : "blank";
}
/** Looks through the raw file a part at a time. sig: it holds a finished signature. end: it has the mark that closes a PDF. */
async function raw(f) {
  const N = 4194304, de = new TextDecoder("latin1"); let sig = false, was = "", last = "";
  for (let i = 0; i < f.size; i += N) { const s = de.decode(await f.slice(i, i + N).arrayBuffer()); if (!sig) sig = /\/ByteRange\s*\[\s*\d+\s+\d+\s+\d*[1-9]/.test(was + s); was = s.slice(-80); last = (last + s).slice(-8192); }
  return { sig, end: last.replace(/[\0\s]+$/, "").slice(-2048).includes("%%EOF") };
}
async function sameBytes(a, b) {
  const N = 1048576; for (let i = 0; i < a.size; i += N) { const [x, y] = (await Promise.all([a, b].map((f) => f.slice(i, i + N).arrayBuffer()))).map((q) => new Uint8Array(q)); for (let k = 0; k < x.length; k++) if (x[k] !== y[k]) return false; } return true;
}
/** Files in a dropped folder, with the folder they were in. */
async function walk(e, path, res) {
  if (e.isFile) return new Promise((r) => e.file((f) => { res.push([f, path]); r(); }, r));
  const rd = e.createReader(); for (;;) { const l = await new Promise((r) => rd.readEntries(r, () => r([]))); if (!l.length) return; for (const x of l) await walk(x, path + e.name + "/", res); }
}

const NEXT = [["merge-pdf", "Join"], ["compress-pdf", "Make smaller"], ["ocr-pdf", "Read words"]];
const COLS = [["name", "File"], ["pages", "Pages"], ["size", "Size"], ["paper", "Page size"], ["lock", "Locked"], ["words", "Words"]];
const SORTS = [["", "As added"], ["name", "Name"], ["pages-", "Most pages first"], ["pages", "Fewest pages first"], ["size-", "Largest first"], ["size", "Smallest first"], ["paper", "Page size"], ["lock-", "Locked first"], ["words-", "Scans first"]];

function mount(root) {
  // d: {file, name, path, st: wait | reading | locked | failed | done, pages, papers: Map, kinds, lock: "" | pass | limits, form, sig, cut, bad, same: the group of equal files, on: ticked}
  let docs = [], running = false, halt = null, worker = null, by = "", only = "all", mode = null, odd = new Set(), usualPaper = null, seq = 0, last = 0, timer; const known = new Set();

  /* ---------- 1. The files ---------- */
  const dz = dropzone({ multi: true, raw: true, accept: ".pdf,application/pdf", label: "Choose PDFs", onfiles: (l) => add(l.map((x) => [x.file, ""])) });
  const pick = dz.box.querySelector(".btn"), dir = el("input.vh", { type: "file", multiple: true, tabindex: "-1", "aria-label": "Choose a folder", onchange: () => { const l = [...dir.files].map((f) => [f, (f.webkitRelativePath || "").replace(/[^/]*$/, "")]); dir.value = ""; if (l.length) add(l, true); } }), can = "webkitdirectory" in dir;
  if (can) { dir.webkitdirectory = true; pick.after(button("Choose a folder", () => dir.click(), ".ghost"), dir); dz.box.append(el("p.qf-ask", {}, "For a folder, your browser may ask to “upload” it. Nothing is sent: it is only opened here.")); }
  dz.box.querySelector("p").textContent = "or drop files or a folder here."; const added = el("p.small", { hidden: true, role: "status" });
  // The browser hands over a dropped folder in its own way, so every drop is taken here first.
  document.addEventListener("drop", async (e) => {
    if (!root.isConnected || !e.dataTransfer?.types.includes("Files")) return; e.preventDefault(); e.stopImmediatePropagation(); dz.box.classList.remove("over");
    const es = [...e.dataTransfer.items].map((i) => i.webkitGetAsEntry?.()).filter(Boolean), loose = [...e.dataTransfer.files], res = []; if (es.length) for (const x of es) await walk(x, "", res); else res.push(...loose.map((f) => [f, ""])); add(res, es.some((x) => x.isDirectory));
  }, true);
  function add(list, folder) {
    const l = list.filter(([f]) => (/\.pdf$/i.test(f.name) || f.type === "application/pdf") && !f.name.startsWith("._")), other = list.length - l.length, have = new Set(docs.map((d) => d.key)), say = []; let twice = 0; if (folder) l.sort((a, b) => name(a[1] + a[0].name, b[1] + b[0].name));
    const fresh = []; for (const [f, path] of l) { const key = [path, f.name, f.size, f.lastModified].join("|"); if (have.has(key)) { twice++; continue; } fresh.push(row({ key, file: f, name: f.name, path: path.replace(/\/$/, ""), size: f.size, st: "wait", n: seq++ })); }
    docs.push(...fresh); body.append(...fresh.map((d) => d.tr));
    if (!l.length) say.push(folder ? "No PDFs were found in that folder." : "That is not a PDF. This list is for PDFs only."); else if (other) say.push(`${many(other, "other file")} left out, because this list is for PDFs only.`); if (twice) say.push(`${many(twice, "file")} already in the list.`);
    dz.err.hidden = l.length > 0; dz.err.textContent = l.length ? "" : say.join(" "); added.hidden = !l.length || !say.length; added.textContent = say.join(" ");
    if (fresh.length) { busy(true); pump(); draw(); }
  }

  /* ---------- Reading ---------- */
  function brake() { let go; const p = new Promise((_, j) => (go = j)); p.catch(() => {}); const h = { on: false, stop() { h.on = true; go(new DOMException("", "AbortError")); }, skip: () => go(new DOMException("", "AbortError")) }; h.until = (x) => { let t; x = Promise.resolve(x); x.catch(() => {}); return Promise.race([x, p, new Promise((_, j) => (t = setTimeout(() => j(new UserError("It took too long to read.")), SLOW)))]).finally(() => clearTimeout(t)); }; return h; }
  /** Opens with the password that is given, or with one that worked before on this page. */
  async function open(d, until, tries) {
    const m = await L.js(); worker ||= new m.PDFWorker(); const left = [...tries], o = { worker, password: left.shift(), cMapUrl: PJ + "cmaps/", cMapPacked: true, standardFontDataUrl: PJ + "standard_fonts/", wasmUrl: PJ + "wasm/", iccUrl: PJ + "iccs/", isEvalSupported: false, enableXfa: false, isImageDecoderSupported: false, verbosity: 0 }; let task;
    if (d.size < 3.2e7) o.data = new Uint8Array(await until(d.file.arrayBuffer()));
    else { const r = (o.range = new m.PDFDataRangeTransport(d.size, null)); r.requestDataRange = (a, z) => d.file.slice(a, z).arrayBuffer().then((b) => r.onDataRange(a, new Uint8Array(b))).catch(() => task.destroy()); Object.assign(o, { rangeChunkSize: 262144, disableAutoFetch: true, disableStream: true }); }
    task = m.getDocument(o); let no; const shut = new Promise((_, j) => (no = j)); shut.catch(() => {}); let used = o.password; task.onPassword = (again) => { if (left.length) again((used = left.shift())); else no(new DOMException("", "PasswordException")); };
    try { const j = await until(Promise.race([task.promise, shut])); return { j, used }; } catch (e) { task.destroy().catch(() => {}); throw e; }
  }
  /** Why a file did not open, in words for the person who has to ask for it again. */
  async function why(d, e) {
    if (e instanceof UserError) return e.message; if (/NotReadable|NotFound/.test(e?.name)) return "It could not be read. If it was moved or changed, add it again."; if (/memory|allocation/i.test(e?.message)) return "This device ran out of memory. Open this file by itself."; if (!d.size) return "This file is empty. Ask for it again.";
    const b = new Uint8Array(await d.file.slice(0, 2e6).arrayBuffer().catch(() => new ArrayBuffer(0))), is = new TextDecoder("latin1").decode(b.subarray(0, 1024)).includes("%PDF-") ? "" : sniff(b), what = { docx: "a Word file", xlsx: "an Excel file", pptx: "a PowerPoint file", epub: "an e-book", zip: "a ZIP or Office file", html: "a web page", jpg: "a picture", png: "a picture", gif: "a picture", webp: "a picture" }[is];
    return what ? `This is ${what} with the wrong ending, not a PDF. Ask for it again.` : "Could not be opened. Ask for it again.";
  }
  async function read(d, h) {
    let j; d.st = "reading"; fill(d); const n = docs.length - docs.filter((x) => x.st === "wait").length, tell = (p) => m.set((n - 1 + p) / docs.length, `Reading file ${num(n)} of ${num(docs.length)}`); tell(0);
    try {
      if (!d.size) throw 0; const o = await open(d, h.until, [d.pw, ...known].filter((x) => x != null)); j = o.j; const lim = await h.until(j.getPermissions()), r = await h.until(raw(d.file)), info = (await h.until(j.getMetadata()).catch(() => null))?.info || {};
      const f = info.IsAcroFormPresent && (await h.until(j.getFieldObjects()).catch(() => null)), form = f && [...(f instanceof Map ? f.values() : Object.values(f))].flat().filter((x) => x.type && !/^(signature|button)$/.test(x.type)).length, papers = new Map(), kinds = [], bad = [];
      for (let i = 1; i <= j.numPages; i++) {
        let pg; try { pg = await h.until(j.getPage(i)); const u = pg.userUnit || 1, [x, y, X, Y] = pg.view, w = (X - x) * u, t = (Y - y) * u, p = pg.rotate % 180 ? paper(t, w) : paper(w, t); papers.set(p, (papers.get(p) || 0) + 1); kinds[i] = await h.until(kindOf(pg)); } catch (e) { if (e?.name === "AbortError" || e instanceof UserError) throw e; console.warn(e); bad.push(i); } pg?.cleanup(); if (i % 5 === 0) tell(i / j.numPages);
      }
      if (bad.length === j.numPages) throw 0; const of = (k) => kinds.flatMap((x, i) => (x === k ? [i] : []));
      Object.assign(d, { st: "done", pages: j.numPages, papers: [...papers].sort((a, b) => b[1] - a[1]), scans: of("scan"), texts: of("text").length, bad, form: form > 0, xfa: info.IsXFAPresent && !(form > 0), sig: r.sig, cut: !r.end, lock: o.used ? "pass" : lim ? "limits" : "", pw: o.used });
      if (o.used) known.add(o.used);
    } catch (e) {
      if (d.gone) return; if (e?.name === "AbortError") d.st = "wait"; else if (e?.name === "PasswordException") d.st = "locked"; else { const t = await why(d, e); d.st = "failed"; d.why = t; if (e instanceof UserError) { worker?.destroy(); worker = null; } } // an engine that hangs is ended with its file
    } finally { j?.loadingTask.destroy().catch(() => {}); }
    // Equal files: only those of one size are compared, byte by byte.
    if (d.st !== "wait" && d.size && !d.same) for (const x of docs) if (x !== d && x.size === d.size && x.same !== undefined && (await sameBytes(x.file, d.file).catch(() => false))) { d.same = x.same; break; } d.same ??= d.n; fill(d);
  }
  const m = meter(), live = el("span.vh", { role: "status" });
  async function pump() {
    if (running) return; running = true; let d; await tick();
    try { while ((d = docs.find((x) => x.st === "wait"))) { halt = brake(); await read(d, halt); if (halt.on) break; soon(); } } finally { running = false; halt = null; m.done(); worker?.destroy(); worker = null; draw(); live.textContent = docs.length ? `${sumB.textContent}. ${[...pills.children].map((x) => x.textContent).join(". ")}` : ""; }
  }
  const soon = () => { if (performance.now() - last > 300) draw(); else { clearTimeout(timer); timer = setTimeout(draw, 300); } };
  async function unlock(d) {
    for (let no = false; ; no = true) {
      const pw = await askPassword(d.name, no); if (pw == null || d.gone) return; let t;
      try { t = await open(d, (x) => x, [pw]); } catch (e) { if (e?.name === "PasswordException") continue; d.st = "failed"; d.why = await why(d, e); fill(d); return draw(); }
      t.j.loadingTask.destroy(); known.add(pw); break;
    }
    for (const x of docs) if (x.st === "locked") x.st = "wait"; pump(); draw(); // one password is often used for all of them
  }

  /* ---------- What is said about a file ---------- */
  const ready = (d) => d.st === "done", scan = (d) => ready(d) && d.scans.length > 0 && !d.texts, part = (d) => ready(d) && d.scans.length > 0 && d.texts > 0, twin = (d) => d.same !== undefined && docs.some((x) => x !== d && x.same === d.same), first = (d) => docs.find((x) => x.same === d.same);
  const T = {
    pages: (d) => (ready(d) ? num(d.pages) : ""), size: (d) => size(d.size),
    paper: (d, all) => (!ready(d) ? "" : d.papers.length < 2 ? d.papers[0]?.[0] || "" : `Mixed: ${d.papers.slice(0, all ? 999 : 3).map(([p, n]) => `${p} (${num(n)})`).join(", ")}${!all && d.papers.length > 3 ? ` and ${many(d.papers.length - 3, "more size")}` : ""}`),
    lock: (d) => (d.st === "locked" ? "Needs a password" : !ready(d) ? "" : { pass: "Opened with password", limits: "Opens, with limits" }[d.lock] || "No"),
    words: (d, all) => (!ready(d) ? "" : scan(d) ? "Scan" : part(d) ? `Part scan, ${pageWords(d.scans, all ? undefined : 3)}` : d.texts ? "Text" : "Blank"),
  };
  /** Everything else that is worth knowing. */
  const notes = (d) => [d.st === "failed" && [d.why, "bad"], d.st === "wait" && [running ? "Waiting" : "Not read yet"], d.st === "reading" && ["Reading"], twin(d) && first(d) !== d && [`Same as ${first(d).path !== d.path && first(d).path ? first(d).path + "/" : ""}${first(d).name}`, "warn"], ...(ready(d) ? [d.cut && ["The end of the file is missing. Check the last page.", "warn"], d.bad.length && [`Could not read ${pageWords(d.bad, 3)}`, "warn"], d.sig && ["Signed"], d.form && ["Form to fill in"], d.xfa && ["Special form. Many readers cannot show it.", "warn"]] : [])].filter(Boolean);
  const HOLD = { size: (d) => d.size, pages: (d) => d.pages, name: (d) => d.name, paper: (d) => d.papers && T.paper(d), lock: (d) => (d.st === "locked" ? 3 : ready(d) ? { pass: 2, limits: 1 }[d.lock] || 0 : undefined), words: (d) => (!ready(d) ? undefined : scan(d) ? 3 : part(d) ? 2 : d.texts ? 0 : 1) };
  function sorted() {
    if (!by) return [...docs].sort((a, b) => a.n - b.n); const k = by.replace("-", ""), s = by.endsWith("-") ? -1 : 1, v = HOLD[k];
    return [...docs].sort((a, b) => { const x = v(a), y = v(b); if (x === undefined || y === undefined) return (x === undefined) - (y === undefined) || a.n - b.n; return s * (typeof x === "string" ? name(x, y) : x - y) || a.n - b.n; }); // what is not known comes last
  }
  /** A long name may break after a mark or between letters and digits, so a roll number stays whole. */
  const breaks = (s) => s.split(/(?<=[_\-.,()+&])(?=[^_\-.,()+&])|(?<=\p{L})(?=\d)|(?<=\d)(?=\p{L})/u).flatMap((x, i) => (i ? [el("wbr"), x] : [x]));

  /* ---------- 2. The list ---------- */
  function row(d) {
    d.ck = el("input", { type: "checkbox", "aria-label": "Tick " + d.name, onchange: () => { d.on = d.ck.checked; ticks(); } }); d.main = el("div.qf-more"); d.td = Object.fromEntries(COLS.slice(1).map(([k]) => [k, el(`td.qf-c.qf-${k}`)]));
    d.tr = el("tr", {}, el("td.qf-t", {}, el("label", {}, d.ck)), el("td.qf-n", {}, el("b", {}, el("bdi", {}, breaks(d.name))), d.path && el("span.qf-path", {}, el("bdi", {}, d.path)), d.main), Object.values(d.td)); fill(d); return d;
  }
  function fill(d) {
    const ns = notes(d), only1 = [T.words(d) !== "Text" && T.words(d), d.st === "locked" ? "Locked" : ready(d) && d.lock && T.lock(d), ready(d) && (d.papers.length > 1 || T.paper(d) !== usualPaper) && T.paper(d)].filter(Boolean), key = JSON.stringify([ns, only1, d.st]); if (d.was === key) return; d.was = key;
    for (const k in d.td) d.td[k].textContent = T[k](d);
    d.main.replaceChildren(...[el("span.qf-ph", {}, [ready(d) && many(d.pages, "page"), size(d.size)].filter(Boolean).join(", ")), ...only1.map((t) => el("span.qf-ph.qf-tag", {}, t)), ...ns.map(([t, c]) => el("span.qf-tag" + (c ? "." + c : ""), {}, t)), d.st === "locked" && button("Enter password", () => unlock(d), ".ghost.small", { "aria-label": "Enter password for " + d.name })].filter(Boolean));
    d.ck.disabled = d.st === "failed"; if (d.ck.disabled) d.ck.checked = d.on = false;
  }
  const PICK = { all: () => true, lock: (d) => d.st === "locked", fail: (d) => d.st === "failed", scan, part, odd: (d) => odd.has(d), twin, wait: (d) => d.st === "wait" };
  const shown = () => sorted().filter(PICK[only]);
  const sumB = el("button.qf-sum", { type: "button", "aria-pressed": "true", onclick: () => show("all") }), pills = el("div.qf-pills", { role: "group", "aria-label": "Show only" });
  function show(k) { only = only === k ? "all" : k; draw(); }
  const sortB = Object.fromEntries(COLS.map(([k, t]) => [k, el("button.qf-h", { type: "button", onclick: () => { const l = /lock|words/.test(k) ? [k + "-", k] : [k, k + "-"]; by = l[l.indexOf(by) + 1] || ""; draw(); } }, t, el("i", { "aria-hidden": "true" }))])), th = Object.fromEntries(COLS.map(([k]) => [k, el(`th.qf-${k}`, { scope: "col" }, sortB[k])]));
  const sel = el("select", { id: "qf-sort", onchange: () => { by = sel.value; draw(); } }, SORTS.map(([v, t]) => el("option", { value: v }, t))), all = el("input", { type: "checkbox", id: "qf-all", onchange: () => { for (const d of shown()) if (!d.ck.disabled) d.on = d.ck.checked = all.checked; ticks(); } });
  const body = el("tbody"), table = el("table.qf-list", { "aria-label": "Facts about your files" }, el("thead", {}, el("tr", {}, el("td.qf-t"), Object.values(th))), body);
  function draw() {
    clearTimeout(timer); last = performance.now(); const n = docs.length, ok = docs.filter(ready), pages = ok.reduce((a, d) => a + d.pages, 0), done = !running && ok.length > 0;
    usualPaper = ok.length > 1 ? usual(ok.map((d) => T.paper(d))) : null; mode = done && ok.length > 4 ? usual(ok.map((d) => d.pages)) : null; odd = new Set(mode === null ? [] : ok.filter((d) => d.pages !== mode));
    const c = Object.fromEntries(Object.entries(PICK).map(([k, f]) => [k, docs.filter(f).length])); if (!c[only]) only = "all"; const odds = new Set([...odd].map((d) => d.pages)), is = (k, one, more) => (c[k] === 1 ? "1 " + one : `${num(c[k])} ${more}`);
    sumB.textContent = `${many(n, "file")}, ${many(pages, "page")}${!running && ok.length && ok.length < n ? ` in the ${num(ok.length)} that opened` : ""}, ${size(docs.reduce((a, d) => a + d.size, 0))}`; sumB.setAttribute("aria-pressed", String(only === "all"));
    const has = document.activeElement?.dataset.k, l = [["lock", () => is("lock", "needs a password", "need a password")], ["fail", () => is("fail", "could not be opened", "could not be opened")], ["scan", () => is("scan", "is a scan", "are scans")], ["part", () => is("part", "is part scan", "are part scans")], ["twin", () => `${num(c.twin)} are the same as another`], ["odd", () => `Most have ${many(mode, "page")}. ${odds.size > 1 ? `${num(c.odd)} do not` : `${c.odd === 1 ? "This one has" : `These ${num(c.odd)} have`} ${num([...odds][0])}`}`], !running && ["wait", () => is("wait", "is not read yet", "are not read yet")]].filter((x) => x && c[x[0]]);
    pills.replaceChildren(...l.map(([k, t]) => el("button.qf-pill", { type: "button", "data-k": k, "aria-pressed": String(only === k), onclick: () => show(k) }, t()))); if (has) (pills.querySelector(`[data-k=${has}]`) || sumB).focus();
    const s = sorted(); for (const d of s) { fill(d); d.tr.hidden = !PICK[only](d); } if (s.some((d, i) => body.children[i] !== d.tr)) { const f = document.activeElement; body.replaceChildren(...s.map((d) => d.tr)); if (body.contains(f)) f.focus({ preventScroll: true }); }
    for (const [k] of COLS) th[k].setAttribute("aria-sort", by === k ? "ascending" : by === k + "-" ? "descending" : "none"); sel.value = SORTS.some(([v]) => v === by) ? by : ""; step.hidden = !n; note.hidden = only === "all"; note.firstChild.textContent = `Showing ${num(c[only])} of ${many(n, "file")}. `;
    save.textContent = only === "all" ? "Save the list as Excel" : c[only] === 1 ? "Save this one as Excel" : `Save these ${num(c[only])} as Excel`; save.disabled = copy.disabled = running || !n; stopB.hidden = !running; rest.hidden = running || !c.wait; ticks();
  }
  /* ---------- Ticked files go on to another tool ---------- */
  const count = el("b", { role: "status" }), steps = el("div.qf-next", { hidden: true }, el("p", {}, count, el("button.lnk", { type: "button", onclick: remove }, "Take off the list")), NEXT.map(([id, t]) => button(t, () => pass(id), ".ghost.small")));
  function ticks() { const l = docs.filter((d) => d.on), v = docs.filter((d) => !d.tr.hidden && !d.ck.disabled), away = l.filter((d) => d.tr.hidden).length, on = v.filter((d) => d.on).length; steps.hidden = !l.length; count.textContent = l.length ? `${num(l.length)} ticked${away ? `, ${num(away)} not shown` : ""}` : ""; all.checked = v.length > 0 && on === v.length; all.indeterminate = on > 0 && on < v.length; all.disabled = !v.length; }
  async function pass(id) {
    const l = sorted().filter((d) => d.on), signed = l.filter((d) => d.sig).length, go = NEXT.find((x) => x[0] === id)[1];
    if (!(await dialog(`${go}: ${many(l.length, "file")}`, el("div", {}, el("p", {}, "This opens another page, and the files go along. This list is not kept, so save it first if you need it."), signed > 0 && el("p", {}, `${signed === 1 ? "1 file is" : `${num(signed)} files are`} signed. The new copy will not carry a valid signature. Your own file stays as it is.`)), [{ label: "Go on", value: () => true }, { label: "Stay here", ghost: true }]))) return;
    try { await handTo(document.documentElement.dataset.base + id + "/", l.map((d) => ({ name: d.name, blob: d.file }))); } catch { toast("This browser has no room to pass these files on. Tick fewer, or open the other page and add them there."); }
  }
  function drop(l) { for (const d of l) { d.gone = true; if (d.st === "reading") halt?.skip(); d.tr.remove(); } docs = docs.filter((d) => !l.includes(d)); if (!docs.length) { busy(false); added.hidden = true; only = "all"; by = ""; } draw(); }
  function remove() {
    const l = docs.filter((d) => d.on), k = [by, only]; drop(l); (docs.length ? all : pick).focus();
    toast(`${many(l.length, "file")} taken off the list.`, { label: "Undo", run: () => { for (const d of l) { d.gone = false; if (d.st === "reading") d.st = "wait"; } docs.push(...l); docs.sort((a, b) => a.n - b.n); [by, only] = k; busy(true); if (docs.some((d) => d.st === "wait")) pump(); draw(); } });
  }

  /* ---------- Saving ---------- */
  const today = () => { const d = new Date(), p = (n) => String(n).padStart(2, "0"); return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`; };
  /** Rows as text. The size is a plain number, so that it can be sorted and added up. */
  function rows() { const l = shown(), dirs = l.some((d) => d.path), bare = (d) => (d.pages === undefined || !ready(d) ? "" : String(d.pages)), no = (d, t) => t || (d.st === "failed" ? "" : "Not known"); return [["File", dirs && "Folder", "Pages", "Size in KB", "Page size", "Locked", "Words", "Notes"], ...l.map((d) => [d.name, dirs && d.path, bare(d), (d.size / 1024).toFixed(1), no(d, T.paper(d, true)), no(d, T.lock(d)), no(d, T.words(d, true)), notes(d).map((x) => x[0]).join(". ").replace(/\.\. /g, ". ")])].map((r) => r.filter((x) => x !== false)); }
  const save = button("Save the list as Excel", async () => {
    save.disabled = true; try { const { xlsxOf } = await import("./office-out.js"), r = rows(), n = new Set([r[0].indexOf("Pages"), r[0].indexOf("Size in KB")]), f = `file-list-${today()}.xlsx`; download(out(f, await xlsxOf([{ name: "Files", rows: r.map((x, i) => x.map((t, k) => ({ t, bold: !i, text: !i || !n.has(k), align: n.has(k) ? "right" : null, table: true }))) }])).blob, f); toast(`${f} is saved, with ${many(r.length - 1, "file")}.`); } catch (e) { m.fail(e, false); } save.disabled = running; if (document.activeElement === document.body) save.focus({ preventScroll: true });
  }, "");
  const copy = button("Copy the list", async () => {
    const t = rows().map((r) => r.map((x) => String(x).replace(/[\t\r\n]+/g, " ").replace(/^(?=\s*[=+@-])/, "'")).join("\t")).join("\n");
    try { await navigator.clipboard.writeText(t); } catch { const a = el("textarea.vh", {}, t); document.body.append(a); a.select(); const ok = document.execCommand("copy"); a.remove(); copy.focus(); if (!ok) return toast("This browser did not allow copying. Save the list as Excel instead."); } toast("Copied. Paste it into a sheet or a message.");
  }, ".ghost");
  const stopB = button("Stop reading", () => halt?.stop(), ".ghost"), rest = button("Read the rest", () => { pump(); draw(); }, ".ghost"), note = el("p.small.qf-note", { hidden: true }, "", button("Show all", () => { show("all"); sumB.focus(); }, ".ghost.small"));

  const step = el("section.step", { hidden: true }, el("h2", {}, "2. The facts"), sumB, pills, note, el("div.qf-tools", {}, el("label.qf-all", { for: "qf-all" }, all, "Tick all"), el("div.qf-sort", {}, el("label", { for: "qf-sort" }, "Sort by"), sel), button("Clear the list", () => { for (const d of docs) d.on = true; remove(); })), table);
  root.append(el("div.plate.work.qf", {}, el("section.step", {}, el("h2", {}, "1. Your PDFs"), dz.box, added, el("p.small", {}, "Files are read here and not sent anywhere.")), step, el("section.step.run", {}, steps, el("p.acts", {}, save, copy, stopB, rest), m.box, live)));
  draw(); return { take: (fs) => add([...fs].map((f) => [f, ""])) };
}
export default { "quick-facts": { mount } };
