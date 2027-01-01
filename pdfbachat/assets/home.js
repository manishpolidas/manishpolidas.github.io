// The desk: papers you open or drop, tools you pick up. A tool and a paper together open the tool with the files in it.
import { $, $$, el, L, openJs, render, size, plural, uid } from "./lib/core.js";
import * as ui from "./lib/ui.js";
import { kind } from "./lib/arrive.js";
const { handTo, handed, toast } = ui, store = ui.desk; // store is missing for a few minutes after an update, when an older ui.js is still cached
const base = document.documentElement.dataset.base, desk = $("#desk"), paper = $("#paper"), pick = $("#pick"), say = $("#hand"), fine = matchMedia("(hover:hover) and (pointer:fine)").matches, calm = matchMedia("(prefers-reduced-motion:reduce)").matches;
/* Files opened from the computer: only where the browser can hand files to an installed site. This listens at once, because the browser says early that the site can be installed. */
let O = null; const opener = "launchQueue" in window ? import("./lib/opened.js").then((m) => (O = m)).catch((e) => console.warn(e?.message || e)) : Promise.resolve(), canAdd = new Promise((r) => { if (fine) addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); r(e); }); });
let K = null, S = null, sorting = false, synced = false; // stack.js: the order of the papers, and the list to change it
let V = null, papers = [], held = null, ghost = null, tasks, steps;

/** The theme Simple says some things in other words, and shows eight rows (#simple) in place of the tools in the tray. */
const W = (a, b) => (document.documentElement.dataset.skin === "simple" ? b : a);
/* What each tool can open, by kind of file. Kinds not named here go to any tool in ANY. */
const NAME = { zip: "ZIPs", pdf: "PDFs", pic: "photos", tiff: "TIFF files", word: "Word files", excel: "Excel files", slides: "PowerPoint files", csv: "CSV files", html: "HTML files", md: "Markdown files", txt: "text files", epub: "e-books", sound: "recordings", other: "that kind of file" };
const FITS = { zip: ["open-zip"], pdf: ["check-before-sending", "edit-pdf", "fill-pdf-form"], pic: ["image-to-pdf", "compress-image", "watermark-pdf", "merge-pdf", "photo-fitter", "crop-picture", "photo-sheet", "signature-cleaner", "words-from-picture", "arrows-on-pictures", "join-screenshots", "hide-in-photo", "photo-date-place", "number-cover", "both-sides", "convert-image", "scan-to-pdf", "handwriting-to-pdf", "thumbmark-generator", "organize-pdf", "gst-filing-prep", "exhibit-covers", "expense-claim", "travel-folder", "poster-pdf", "biodata", "upload-pack"], tiff: ["image-to-pdf", "photo-date-place"], word: ["word-to-pdf", "front-page", "question-paper", "upload-pack"], excel: ["excel-to-pdf", "statement-total", "certificates", "form-letters", "price-labels", "price-list", "address-labels", "upload-pack"], slides: ["powerpoint-to-pdf", "slide-notes", "upload-pack"], csv: ["csv-to-pdf", "statement-total", "certificates", "form-letters", "price-labels", "price-list", "address-labels"], html: ["html-to-pdf"], md: ["markdown-to-pdf"], txt: ["text-to-pdf", "price-list", "address-labels", "question-paper", "upload-pack"], epub: ["epub-to-pdf"], sound: ["transcribe-audio"], other: [] };
const ANY = ["open-zip", "rename-files", "pdf-to-zip", "pdf-fingerprint", "p2p-share"];
/* Tools that start from nothing, or from something other than a PDF. */
const NOPDF = /^(image|word|excel|powerpoint|html|markdown|text|csv|epub)-to-pdf$|^(scan-to-pdf|create-pdf|text-to-handwriting|compress-image|convert-image|crop-picture|photo-fitter|photo-sheet|words-from-picture|arrows-on-pictures|join-screenshots|hide-in-photo|photo-date-place|clear-browser|thumbmark-generator|transcribe-audio|gst-invoice|form-letters|price-labels|price-list|practice-paper|answer-sheet|address-labels|biodata|signature-cleaner|pos-billing|dues-book|receipt-book|household-papers|medicine-chart|emergency-card|upi-card|resume-builder|whiteboard|move-device)$/;
const takes = (id, k) => ANY.includes(id) || (id === "workflow" ? !/^(zip|sound|other)$/.test(k) : k === "pdf" ? !NOPDF.test(id) : FITS[k].includes(id));
/** Compress is for PDFs. Photos alone have a page of their own, and go there. */
const photos = (id, ps) => id === "compress-pdf" && ps.length > 0 && ps.every((p) => p.k === "pic");
const names = () => tools.p ||= fetch(base + "tools.json").then((r) => r.json()); const tools = {};

/* ---------- Papers ---------- */
// p: {key, f, k: kind, off: not ticked, st: "" | kept | over | full | gone, pic, tips}
const on = () => papers.filter((p) => !p.off), paperOf = (key, f) => (V?.know(key, f), { key, f, k: kind(f), off: offs().includes(key), st: "", t: f.lastModified });
function put(list, quiet) {
  const fs = [...list].filter((f) => f.size), none = [...list].filter((f) => !f.size); if (none.length) toast(none.length === 1 ? `“${none[0].name}” is empty. Save or download it again, then add it.` : `${none.length} files are empty and were left out. Save or download them again.`); if (!fs.length) return;
  fs.forEach((f, i) => papers.push(paperOf(store?.key(i) || uid(), f))); keep(); if (fs.some((f) => kind(f) === "pdf")) opener.then(() => O?.visit());
  if (held && !quiet) return use(held);
  draw(); if (innerWidth < 760) paper.scrollIntoView({ block: "center", behavior: calm ? "auto" : "smooth" });
}
const keepSay = el("p.small", { role: "status" }), keepBox = el("div.dk-keep", { hidden: true }, keepSay, el("button.lnk.dk-short", { type: "button", "aria-expanded": "false", onclick: (e) => e.currentTarget.setAttribute("aria-expanded", String(keepBox.classList.toggle("dk-open"))) }, "Kept for up to an hour"), el("button.lnk", { type: "button", onclick: clear }, "Clear the desk"), el("a.small", { href: base + "clear-browser/" }, "On a shared computer? Clear everything"));
/* Clearing deletes at once. Undo puts the papers back from this page's memory, so leaving the page leaves nothing behind. */
function clear() { const l = papers; papers = []; draw(); $("#open").focus(); const back = V?.forget(l, true); later(() => store?.clear()); toast(W("The desk is clear.", "Your papers are taken away."), { label: "Undo", run: async () => { (await (await back)?.());  for (const p of l) if (p.st === "kept") p.st = ""; papers = l.concat(papers); draw(); keep(); $("#papers input, #papers button")?.focus(); } }); }
$("#paper .pb").after(keepBox);
const sorter = el("div.ds-open", { hidden: true }, el("button.lnk", { type: "button", onclick: () => { sorting = true; draw(); S.begin(); $("#papers button").focus({ preventScroll: true }); if ($(".ds-end").getBoundingClientRect().bottom > innerHeight - 70) paper.scrollIntoView({ block: "start", behavior: "instant" }); } }, "Put in order")); $("#papers").before(sorter);
/** A new order counts at once, in every tab. */
const inOrder = (l) => { papers = l; if (synced) K?.note(papers); later(() => {}); state(); };
/** Off the desk. Undo puts it back in its place. */
function away(p) {
  const i = papers.indexOf(p); if (i < 0) return; papers.splice(i, 1); draw(); ($$("#papers .ib")[Math.min(i, papers.length - 1)] || $("#open")).focus(); const back = V?.forget([p]); later(() => store?.del(p.key));
  toast(`“${p.f.name}” is ${W("off the desk", "taken away")}.`, { label: "Undo", run: async () => { (await (await back)?.()); if (p.st === "kept") p.st = ""; papers.splice(Math.min(i, papers.length), 0, p); draw(); keep(); ($$("#papers .ib")[i] || $("#papers button"))?.focus(); } });
}
function draw() {
  const n = papers.length; if (n === 1) papers[0].off = false;
  document.body.classList.toggle("has", !!n); paper.classList.toggle("full", !!n);
  if (synced) K?.note(papers); if (n < 2 || !S) sorting = false; $("#papers").classList.toggle("ds-list", sorting); sorter.hidden = n < 2 || sorting || !S; if (S) S.top.hidden = S.end.hidden = !sorting;
  $("#papers").hidden = keepBox.hidden = !n; 
  for (const p of papers) { p.pic ||= el("em", {}, (p.f.name.split(".").pop() || "").slice(0, 4).toUpperCase()); if (!p.asked) { p.asked = 1; peeks = peeks.then(() => papers.includes(p) && Promise.race([peek(p), new Promise((r) => setTimeout(r, 15000))])); } }
  if (sorting) { place(); $("#papers").before(sorter); S.draw(); return state(); }
  $("#papers").replaceChildren(...(n > 2 && !all && innerWidth < 760 ? [...papers].sort((a, b) => !!a.off - !!b.off) : papers).map((p) => { // the ticked ones first, when only two show
    const name = el("span", {}, nameOn(p.f.name), el("small", {}, size(p.f.size))), x = el("button.ib", { type: "button", "aria-label": "Remove " + p.f.name, onclick: () => away(p) }, "×"), old = V?.has(p.f) && el("button.lnk.vr-p", { type: "button", "aria-label": "Earlier versions of " + p.f.name, onclick: () => older(p) }, "Earlier versions");
    if (n < 2) return el("li", {}, picOf(p), name, old, x); const id = "u" + p.key;
    return el("li", {}, el("label.dk-use.pki-tick", {}, el("input", { type: "checkbox", id, checked: !p.off, "aria-label": "Use " + p.f.name, onchange: (e) => { p.off = !e.target.checked; state(); } })), picOf(p), el("label.dk-use.pki-name", { for: id }, name), old, x);
  }));
  // On a phone two papers show, so that the tools stay near.
  $("#papers").classList.toggle("dk-all", all); if (n > 2) $("#papers").append(el("li.dk-more", {}, el("button.lnk", { type: "button", "aria-expanded": String(all), onclick: () => { all = !all; draw(); $("#papers .dk-more button").focus({ preventScroll: true }); } }, all ? "Show less" : `and ${n - 2} more`)));
  place(); if (n > 2 && small.matches) $("#papers .dk-more").append(sorter); else $("#papers").before(sorter); // on a phone it needs no line of its own
  state();
}
/** A name that keeps its end when there is no room: scans often differ only there. The whole name stays in the text. */
const SEG = window.Intl?.Segmenter && new Intl.Segmenter(), nameOn = (s) => {
  const l = SEG ? [...SEG.segment(s)].map((x) => x.segment) : [...s]; if (l.length <= 26) return el("bdi", {}, s);
  let n = 12; for (let i = 14; i > 7; i--) if (/[\s_-]/.test(l[l.length - i - 1])) { n = i; break; } return el("bdi.pki-mid", { title: s }, el("bdi", {}, l.slice(0, -n).join("")), el("bdi", {}, l.slice(-n).join("")));
};
/* The picture in a row opens the paper large. */
let Pk = null; const lookAt = (p) => `Look at ${p.f.name}` + (p.pages ? `, page 1 of ${p.pages}` : "");
const picOf = (p) => (p.look = el("button.pki-pic", { type: "button", "aria-label": lookAt(p), "aria-haspopup": "dialog", onclick: async () => {
  try { Pk ||= await import("./lib/peek.js"); } catch { return toast("This part did not load. Check your connection and try again."); }
  Pk.peek(p, { list: () => papers, from: (q) => q.look, use: (q, on) => { q.off = !on; draw(); }, name: nameOn, remove: away, tool: (id, n, q) => use({ dataset: { t: id, n }, only: [q], href: base + id + "/" }) });
} }, p.pic));
/** The same file: its name, size, start and end. */
async function same(a, b) { if (a.name !== b.name || a.size !== b.size) return false; const n = 65536, part = async (f) => new Uint8Array(await new Blob([f.slice(0, n), f.slice(-n)]).arrayBuffer()); try { const [x, y] = await Promise.all([part(a), part(b)]); return x.every((v, i) => v === y[i]); } catch { return false; } }
/** The paper goes back to an earlier version, in its place. Undo brings the paper it was. */
async function older(p) {
  const got = await V.choose(p.f); if (!got) return;
  // A file that is still on the desk, such as one that was merged, is ticked there. It never comes a second time.
  const there = new Map(), many = got.files.length > 1; if (many) for (const f of got.files) for (const q of papers) if (q !== p && ![...there.values()].includes(q) && (await same(q.f, f))) { there.set(f, q); break; }
  const i = papers.indexOf(p); if (i < 0) return; const ticks = [...there.values()].map((q) => [q, q.off]), l = got.files.filter((f) => !there.has(f)).map((f, j) => ({ ...paperOf(store?.key(j) || uid(), f), off: p.off })); for (const [q] of ticks) q.off = false;
  papers.splice(got.more ? i + 1 : i, got.more ? 0 : 1, ...l); draw(); keep(); if (!got.more) later(() => store?.del(p.key)); ($$("#papers .vr-p")[0] || $("#papers input, #papers button"))?.focus();
  toast(!many ? got.say : `Went back to ${got.files.length === 2 ? got.files.map((f) => f.name).join(" and ") : `the ${got.files.length} files`}.`, { label: "Undo", run: () => { if (p.st === "kept" && !got.more) p.st = ""; const at = l.length ? papers.indexOf(l[0]) : i; papers = papers.filter((x) => !l.includes(x)); for (const [q, off] of ticks) q.off = off; if (!got.more) papers.splice(Math.max(0, at), 0, p); draw(); keep(); later(async () => { for (const x of l) await store?.del(x.key); }); } });
}
/** Four papers and more push what may help off the screen of a computer, so it stands beside them, where the words about the desk were. steps.js puts its own part next to it first. */
let settled = false; const spot = $("#fits").previousElementSibling, lede = $(".desk .lede");
function place() { const out = settled && papers.length > 3 && !small.matches; document.body.classList.toggle("dk-side", out); if (out === ($("#fits").parentNode === lede.parentNode)) return; if (out) lede.after($("#fits")); else ($("#paper .ys") || spot).after($("#fits")); }
let all = false; const small = matchMedia("(max-width:759px)"); small.addEventListener("change", () => papers.length && draw());
/** Everything that follows from which papers are out and ticked. */
function state() {
  const ps = on(); try { sessionStorage["pb-off"] = JSON.stringify(papers.filter((p) => p.off).map((p) => p.key)); } catch {}
  for (const a of $$(".tools9 a,#simple a")) a.classList.toggle("no", !!ps.length && !ps.some((p) => takes(a.dataset.t, p.k)) && !photos(a.dataset.t, ps));
  fits(); hint(); said(); Pk?.fresh(); O?.show(ps, papers, takes, names); tasks?.(ps.map((p) => p.k)); steps?.(ps, papers.length);
}
function offs() { try { return JSON.parse(sessionStorage["pb-off"] || "[]"); } catch { return []; } }

/* The desk remembers its papers for an hour, in this browser. One step at a time, so that two quick changes cannot cross. */
let line = Promise.resolve(), peeks = Promise.resolve();
const later = (fn) => (line = line.then(fn).then(() => { try { localStorage["pb-desk"] = Date.now() + uid(); } catch {} }, (e) => console.warn(e?.message || e))); // the other tabs hear about it through localStorage
function keep() {
  if (!store) return;
  later(async () => {
    for (const p of [...papers]) if (papers.includes(p) && !/kept|gone/.test(p.st)) {
      if (papers.reduce((a, x) => a + (x.st === "kept" ? x.f.size : 0), p.f.size) > store.cap) { p.st = "over"; continue; }
      try { await store.put(p.key, p.f); p.st = "kept"; } catch { p.st = "full"; }
    }
    said();
  });
}
function said() {
  const by = (s) => papers.filter((p) => p.st === s), who = (l) => (l.length === 1 ? `“${l[0].f.name}”` : plural(l.length, "paper")), t = [], over = by("over"), full = by("full"), gone = by("gone");
  if (over.length) t.push(`${who(over)} will not be remembered: the desk remembers up to 100 MB.`);
  if (full.length) t.push(`${who(full)} will not be remembered: this browser has no room for it or does not allow it.`.replace("for it", full.length > 1 ? "for them" : "for it"));
  if (gone.length) t.push(`${who(gone)} ${gone.length > 1 ? "are" : "is"} no longer remembered: the hour is over.`);
  if (by("kept").length) t.push(`${t.length ? "The rest are kept" : "Kept"} in this browser for up to an hour, then deleted the next time this site is open.`);
  keepBox.classList.toggle("dk-plain", !over.length && !full.length && !gone.length); // on a phone the plain line folds (desk.css). A warning never does
  if (keepSay.textContent !== t.join(" ")) keepSay.textContent = t.join(" ");
}
/** Make the desk match what is remembered: another tab may have added, removed or cleared papers. fresh: also let go of papers past their hour. */
async function sync(fresh) {
  if (!store) return;
  if (fresh && papers.some((p) => store.expired(p.key))) { papers = papers.filter((p) => !store.expired(p.key)); draw(); }
  const got = await store.all().catch(() => null); if (!got) return;
  const have = new Set(got.map((x) => x[0])), n = papers.length; let ch = false;
  papers = papers.filter((p) => { if (p.st !== "kept" || have.has(p.key)) return true; if (store.expired(p.key)) { p.st = "gone"; return true; } return false; }); ch = papers.length !== n;
  for (const [key, f] of got) if (!papers.some((p) => p.key === key)) { const p = { ...paperOf(key, f), st: "kept", t: 0 }; if (O?.busy()) p.off = true; papers.push(p); ch = true; }
  if (K) { const l = K.arrange(papers); if (l.some((p, i) => p !== papers[i])) { papers = l; ch = true; } } synced = true;
  if (ch) draw(); else said();
}
const quiet = (fn) => (line = line.then(fn).catch((e) => console.warn(e)));

/* ---------- What a paper looks like, and what might help ---------- */
/** Tools that fit the ticked papers: for PDFs only what was seen in the file, for the rest the tools made for them. */
let fitKey = ""; const SAY = { "unlock-pdf": "Take the lock off", "repair-pdf": "Try to repair it", "rotate-pdf": "Turn it the right way up" };
async function fits() { // of: the papers this tool would get
  const ps = on(), box = $("#fits"), pdf = ps.filter((p) => p.k === "pdf"), tip = [], add = (id, why, of) => of.length && tip.push({ id, why, of });
  const saw = (t) => ps.filter((p) => p.tips?.includes(t)), pages = (l) => l.some((p) => p.pages > 1);
  add("unlock-pdf", W("Locked", "This paper is locked"), saw("locked")); add("repair-pdf", W("Did not open", "This paper did not open"), saw("broken"));
  const sc = saw("scan"), sw = saw("side"), up = saw("over"), big = pdf.filter((p) => p.f.size >= 5e6), join = ps.filter((p) => /pdf|pic/.test(p.k));
  add("ocr-pdf", pages(sc) ? "Page 1 looks like a scan" : "Looks like a scan", sc);
  add("rotate-pdf", sw.length ? "Sideways page" : "Upside-down page", sw.length ? sw.concat(up) : up);
  if (pdf.length && join.length > 1) add("merge-pdf", plural(join.length, "paper") + " in this order", join);
  add("compress-pdf", big.length > 1 ? `${big.length} large files` : `Large file, ${Math.round((big[0]?.f.size || 0) / 1048576) + " MB"}`, big);
  if (pdf.length > 3) add("quick-facts", `Look at all ${pdf.length}`, pdf);
  if (pdf.length > 2) add("search-pdfs", `Find a word in ${pdf.length} PDFs`, pdf);
  if (ps.length > 3) add("rename-files", `New names for ${ps.length} files`, ps);
  const pics = ps.filter((p) => p.k === "pic"); if (pics.length === 2) add("both-sides", "Front and back of a card", pics);
  add("watermark-pdf", "Say who this copy is for", pdf.filter((p) => /^card-copy/.test(p.f.name)));
  for (const p of ps) for (const id of FITS[p.k] || []) if (!tip.some((x) => x.id === id)) { const of = ps.filter((q) => takes(id, q.k)); tip.push({ id, of, why: id === "image-to-pdf" && of.length > 1 ? plural(of.length, "picture") + " in this order" : undefined }); }
  const show = tip.slice(0, 4), key = W("", "simple") + JSON.stringify(show.map((x) => [x.id, x.why, x.of?.map((p) => p.key)])) + ps.length;
  if (key === fitKey) return; fitKey = key;
  if (!show.length) { box.hidden = true; return box.replaceChildren(); }
  const ts = await names().catch(() => []); if (key !== fitKey) return;
  box.hidden = false; box.replaceChildren(el("b", {}, show[0].why ? "These may help" : "Made for these"), ...show.map((x) => {
    const n = ts.find((t) => t.id === x.id)?.name || x.id, a = el("a", { href: base + x.id + "/", "data-t": x.id, "data-n": n }, el("span", {}, x.why && el("i.dk-why", {}, x.why + W(": ", ". ")), W(n, SAY[x.id] || n), x.of.length < ps.length && el("small.dk-of", {}, x.of.length > 1 ? plural(x.of.length, x.of.every((p) => p.k === "pic") ? "picture" : "paper") : x.of[0].f.name)));
    a.only = x.of; return a;
  }));
}
/** A small picture of the first page, and what can be said about it. Files of 40 MB and more are not opened. */
async function peek(p) {
  try {
    let src;
    if (p.k === "pic") src = URL.createObjectURL(p.f);
    else if (p.k === "pdf" && p.f.size < 4e7) {
      const b = new Uint8Array(await p.f.arrayBuffer()); let d;
      try { d = await openJs(b); } catch (e) { p.tips = e?.name === "PasswordException" ? ["locked"] : e?.name === "InvalidPDFException" && new TextDecoder("latin1").decode(b.subarray(0, 1024)).includes("%PDF-") ? ["broken"] : []; if (p.tips[0] === "locked") p.pic.classList.add("pki-lock"); fits(); return; }
      try {
        const pg = await d.getPage(1), v = pg.getViewport({ scale: 1 }); p.pages = d.numPages; p.look?.setAttribute("aria-label", lookAt(p));
        src = (await render(pg, { scale: 104 / Math.max(v.width, v.height) })).toDataURL("image/jpeg", 0.8);
        p.tips = await look(pg, v).catch(() => []); fits();
      } finally { d.loadingTask.destroy(); }
    }
    if (!src) return;
    const im = el("img", { alt: "", src, draggable: false }); await im.decode(); p.pic.replaceWith(im); p.pic = im;
  } catch { /* the letters stay */ }
}
/** Sideways: nearly all words on the page run up, down or upside down as shown. Scan: no words at all, and pictures of a scan's sharpness fill the page. */
async function look(pg, v) {
  const t = await pg.getTextContent(), M = v.transform, way = [0, 0, 0, 0]; let all = 0;
  for (const i of t.items) {
    const n = (i.str || "").replace(/\s/g, "").length; if (!n) continue; all += n; if (t.styles[i.fontName]?.vertical) continue;
    const [a, b] = i.transform, q = Math.atan2(a * M[1] + b * M[3], a * M[0] + b * M[2]) / (Math.PI / 2), r = Math.round(q); if (Math.abs(q - r) < 0.12) way[(r + 4) % 4] += n;
  }
  if (all) return all < 30 ? [] : way[1] + way[3] > all * 0.9 ? ["side"] : way[2] > all * 0.9 ? ["over"] : [];
  const { OPS: O } = await L.js(), ops = await pg.getOperatorList(), mul = (m, n) => [m[0] * n[0] + m[2] * n[1], m[1] * n[0] + m[3] * n[1], m[0] * n[2] + m[2] * n[3], m[1] * n[2] + m[3] * n[3]];
  let m = [1, 0, 0, 1], area = 0, lines = 0; const st = [], pics = new Set([O.paintImageXObject, O.paintInlineImageXObject, O.paintImageMaskXObject]);
  ops.fnArray.forEach((f, i) => {
    const a = ops.argsArray[i];
    if (f === O.save) st.push(m); else if (f === O.restore) m = st.pop() || [1, 0, 0, 1]; else if (f === O.transform) m = mul(m, a);
    else if (f === O.paintFormXObjectBegin) { st.push(m); if (a?.[0]) m = mul(m, a[0]); } else if (f === O.paintFormXObjectEnd) m = st.pop() || m;
    else if (f === O.constructPath) lines++;
    else if (pics.has(f) && Math.max(a[1] || a[0]?.width || 0, a[2] || a[0]?.height || 0) >= 800) area += Math.abs(m[0] * m[3] - m[1] * m[2]);
  });
  const [x, y, X, Y] = pg.view; return area > 0.7 * (X - x) * (Y - y) && lines < 20 ? ["scan"] : [];
}

/* ---------- Tools ---------- */
const nameOf = (a) => a.dataset.n || a.querySelector("b")?.textContent || a.textContent;
async function use(a) {
  const id = a.dataset.t, n = nameOf(a), got = a.only || on(), ps = got.every((p) => papers.includes(p)) ? papers.filter((p) => got.includes(p)) : got; // always in the order of the desk
  if (!ps.length) { drop(); draw(); return toast("Tick at least one paper first."); }
  if (photos(id, ps)) return use({ dataset: { t: "compress-image", n: "Compress images" }, only: ps, href: a.href.replace(/compress-pdf(?=\/|-to-(50|100|200)kb)/, "compress-image").replace(/compress-pdf-to-[^/]*/, "compress-image") });
  if (!ps.some((p) => takes(id, p.k))) {
    drop(); draw(); const k = kinds(ps);
    return toast(NOPDF.test(id) ? `${n} does not start from ${k}.` : `${n} works on PDFs, not on ${k}. Turn them into a PDF first.`);
  }
  if (ps.some((p) => p.k === "pdf")) O?.used(id);
  await line; // let the desk finish remembering
  try { await handTo(a.href, ps.map((p) => ({ name: p.f.name, blob: p.f }))); } catch { drop(); draw(); toast(`This browser could not pass the papers on. Choose them again in ${n}.`); setTimeout(() => (location.href = a.href), 1800); }
}
function hold(a, e) {
  drop(); held = a; a.setAttribute("aria-pressed", "true"); document.body.classList.add("held");
  if (fine && !calm && e?.clientX) { ghost = el("div.fly"); const s = a.querySelector(".art").cloneNode(true); s.style.setProperty("--t", a.style.getPropertyValue("--t")); ghost.append(s); document.body.append(ghost); document.body.classList.add("float"); follow(e); }
  hint();
}
function drop() { held?.removeAttribute("aria-pressed"); held = null; ghost?.remove(); ghost = null; document.body.classList.remove("held", "float"); paper.classList.remove("over"); hint(); }
const follow = (e) => { if (ghost) ghost.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; };
/** Until files are there the paper asks for them, and says what happens next. */
const ASK = { "merge-pdf": "files to merge", "split-pdf": "a PDF to split", "compress-pdf": "files to compress", "sign-pdf": "a PDF to sign", "redact-pdf": "a PDF to redact", "pdf-to-word": "a PDF to turn into Word", "watermark-pdf": "files for the watermark", "protect-pdf": "a PDF to protect", "ocr-pdf": "a scan to make searchable" }, bare = el("p.dk-bare", { hidden: true }); $("#paper .pb").after(bare);
function hint() {
  const n = papers.length, full = held && (held.dataset.t === "pdf-to-word" ? "PDF to Word" : nameOf(held)), ask = held && "Choose " + (ASK[held.dataset.t] || "files"); $("#open span").textContent = held ? "Choose files" : n ? "Add more" : "Open"; bare.hidden = !held;
  if (held) bare.replaceChildren(el("a", { href: held.href }, `Open ${full} without files`));
  $("#pt").textContent = held ? ask : n ? `${plural(n, "paper")} on the desk` : "Put your papers here";
  $("#ps").textContent = held ? `Then ${full} opens with what you chose.` : n && !on().length ? "Tick the ones to use." : sorting ? "Put them in order. Drag by the lines, or use the arrows." : n && on().length < n ? `${on().length} ticked. Now pick a tool below.` : n ? "Now pick a tool below." : "PDFs, photos, Word, Excel. They stay on this device.";
  $(".dk-short~.lnk", keepBox).textContent = W("Clear the desk", n > 1 ? "Take all papers away" : "Take the paper away");
  if (W(0, 1)) { $("#open span").textContent = n ? "Open another paper" : "Open a paper"; $("#pt").textContent = n > 1 ? `Your ${n} papers` : n ? "Your paper" : "Not sure? Open your paper first."; if (!sorting) $("#ps").textContent = n > 1 ? (on().length ? "Tick the ones to use." : "Tick at least one paper.") : n ? "" : "You then see what you can do with it."; }
  $("#sm-q").textContent = !n ? "What would you like to do?" : `What would you like to do with ${on().length > 1 ? "them" : "it"}?`;
  if (held) say.textContent = `${ask}. Then ${full} opens.`;
  else say.textContent = papers.length ? "Pick a tool to use it on your papers." : "";
}
// Links work as plain links with Ctrl, middle click or no script. A plain click picks the tool up, or uses it when papers are out.
document.addEventListener("click", (e) => {
  const a = e.target.closest("a[data-t]"); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
  if (swallow) { swallow = false; e.preventDefault(); return; }
  if (papers.length && !(a.closest("#hres,#mine,header") && !on().some((p) => takes(a.dataset.t, p.k)) && !photos(a.dataset.t, on()))) { e.preventDefault(); use(a); } // a tool that was searched for by name opens even when it cannot use the papers, and so does a link of the header or the menu
  else if (a.closest(".tools9") && a !== held) { e.preventDefault(); hold(a, e); if (!fine) paper.scrollIntoView({ block: "center", behavior: calm ? "auto" : "smooth" }); }
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape" && held) { const a = held; drop(); a.focus(); } });
document.addEventListener("pointermove", (e) => { follow(e); if (drag) move(e); });
paper.addEventListener("click", (e) => { if (held && !e.target.closest("a,button,input")) pick.click(); });
$("#open").onclick = () => pick.click(); addEventListener("pb-skin", hint);
pick.onchange = () => { put(pick.files); pick.value = ""; };

/* Dragging a tool with the mouse. On touch screens a drag scrolls the page, so there it is tap and tap. */
let drag = null, swallow = false;
for (const a of $$(".tools9 a")) {
  a.draggable = false;
  a.addEventListener("pointerdown", (e) => { swallow = false; if (e.pointerType === "mouse" && !e.button) drag = { a, x: e.clientX, y: e.clientY, on: false }; });
}
const onPaper = (e) => { const r = paper.getBoundingClientRect(); return e.clientX > r.left - 20 && e.clientX < r.right + 20 && e.clientY > r.top - 20 && e.clientY < r.bottom + 20; };
function move(e) { if (!drag.on) { if (Math.hypot(e.clientX - drag.x, e.clientY - drag.y) < 8) return; drag.on = true; hold(drag.a, e); } paper.classList.toggle("over", onPaper(e)); }
document.addEventListener("pointerup", (e) => {
  const d = drag; drag = null; if (!d?.on) return;
  swallow = true; setTimeout(() => (swallow = false), 50); paper.classList.remove("over");
  if (!onPaper(e)) return drop();
  papers.length ? use(d.a) : pick.click();
});
document.addEventListener("pointercancel", () => { if (drag?.on) drop(); drag = null; });

/* ---------- Files opened from the computer ---------- */
/** The opened papers are ticked, the others are not. A file that is on the desk already does not come twice. again: the page was loaded again, and what was taken away since stays away. Windows may hand over several files one by one. */
let last = { at: 0, ps: [] };
async function opened(o, again) {
  const mine = Date.now() - last.at < 3000 ? last.ps.filter((p) => papers.includes(p)) : [], add = [], twin = async (f) => { for (const p of papers) if (!mine.includes(p) && (await same(p.f, f)) && (await O.equal(p.f, f))) return p; };
  for (const [i, f] of o.files.entries()) { const q = await twin(f); if (q) mine.push(q); else if (!again) { const p = paperOf(store?.key(i) || uid(), f); add.push(p); mine.push(p); } }
  last = { at: Date.now(), ps: mine }; stand(mine, again ? "" : O.wrong(o));
  papers.push(...add); drop(); sorting = false; draw(); if (add.length) { keep(); if (add.some((p) => p.k === "pdf")) O.visit(); }
}
const stand = (mine, note = "") => { if (!mine.length && !note) return; if (mine.length) for (const p of [...papers, ...mine]) p.off = !mine.includes(p); O.set({ ps: mine, note }); paper.scrollIntoView({ block: "nearest" }); };
opener.then(() => {
  if (!O) return; paper.prepend(O.box); O.start(canAdd, keepBox);
  const q = new URLSearchParams(location.search).get("opened"); // another page has put them on the desk
  if (q) { history.replaceState(history.state, "", location.pathname + location.hash); quiet(() => { const ks = q.split(","); stand(papers.filter((p) => ks.includes(p.key))); draw(); }); }
  O.listen((o, again) => quiet(() => opened(o, again)), (to) => quiet(() => O.onward(to, papers.every((p) => p.st === "kept"))));
});

/* Dropping and pasting papers anywhere */
document.addEventListener("dragover", (e) => { if ([...e.dataTransfer.types].includes("Files")) { e.preventDefault(); paper.classList.add("over"); } });
document.addEventListener("dragleave", (e) => { if (!e.relatedTarget) paper.classList.remove("over"); });
document.addEventListener("drop", (e) => { paper.classList.remove("over"); if (e.dataTransfer.files.length) { e.preventDefault(); put(e.dataTransfer.files); } });
document.addEventListener("paste", (e) => { if (e.clipboardData.files.length) put(e.clipboardData.files); });

/* A made-up bill, so that anyone can try a tool without a file of their own */
$("#sample").onclick = async (e) => {
  e.target.disabled = true;
  try {
    const { PDFDocument, StandardFonts, rgb } = await L.lib(), d = await PDFDocument.create(), pg = d.addPage([595.28, 841.89]), f = await d.embedFont(StandardFonts.Helvetica), b = await d.embedFont(StandardFonts.HelveticaBold), ink = rgb(0.05, 0.1, 0.37), t = (s, x, y, z = 12, w = f) => pg.drawText(s, { x, y, size: z, font: w, color: ink });
    pg.drawRectangle({ x: 0, y: 730, width: 595.28, height: 112, color: rgb(1, 0.42, 0.21) }); pg.drawText("Sample bill", { x: 48, y: 770, size: 34, font: b, color: rgb(1, 1, 1) });
    t("This is a made-up bill for trying the tools.", 48, 690); t("Bill to: Asha Example, 12 Sample Road, Pune", 48, 670); t("Phone: 90000 00000    PAN: ABCDE1234F", 48, 652);
    t("Item", 48, 610, 12, b); t("Amount (Rs)", 450, 610, 12, b); pg.drawLine({ start: { x: 48, y: 600 }, end: { x: 547, y: 600 }, thickness: 1.5, color: ink });
    [["Notebook, 5 pieces", "250.00"], ["Blue pens, pack of 10", "120.00"], ["Desk lamp", "899.00"], ["Stapler", "175.00"]].forEach(([a, c], i) => { t(a, 48, 575 - i * 28); t(c, 450, 575 - i * 28); });
    pg.drawLine({ start: { x: 48, y: 470 }, end: { x: 547, y: 470 }, thickness: 1.5, color: ink }); t("Total", 48, 446, 15, b); t("1,444.00", 450, 446, 15, b);
    put([new File([await d.save()], "sample-bill.pdf", { type: "application/pdf" })]);
  } catch (x) { console.error(x); toast("The sample did not open. Check your connection and try again."); }
  e.target.disabled = false;
};

/* "What do you need to do?" shows only what suits the papers. Without it the rows still work as plain links. */
import("./tasks.js").then((m) => { tasks = m.start(takes); tasks(on().map((p) => p.k)); }).catch((e) => console.warn(e?.message || e));

/* "Your steps": saved recipes of the Workflow page. The ticked papers go there with the name of the recipe, and it starts by itself. */
let sent = 0; // two quick taps are one
const runSteps = (name, ps) => { if (Date.now() - sent < 3000) return; sent = Date.now(); return use({ dataset: { t: "workflow", n: "“" + name + "”" }, only: ps, href: base + "workflow/#run=" + encodeURIComponent(name) }); }, kinds = (ps) => [...new Set(ps.map((p) => NAME[p.k]))].join(" or ");
import("./lib/steps.js").then((m) => {
  const fits = (p) => takes("workflow", p.k);
  steps = m.desk({ base, names, fits, kinds, go: runSteps, drop(name, fs) { const n = papers.length; put(fs, true); const ps = papers.slice(n), ok = ps.filter(fits); if (ok.length) runSteps(name, ok); else if (ps.length) toast(`These steps cannot use ${kinds(ps)}.`); } });
  steps(on(), papers.length);
}).catch((e) => console.warn(e?.message || e)).then(() => { settled = true; place(); });

/* Drawers open from links such as #pages. The groups had other names once: those links open the group that holds most of the same tools. */
const drawers = [...document.querySelectorAll(".drawers details")];
// Wider than a phone, the heads stay where they are and the open list lies over the full width below their row. The row has to know how high it is.
if ("ResizeObserver" in window && drawers[0]) { const r = new ResizeObserver((l) => { for (const x of l) if (x.target.offsetHeight) x.target.closest("details").style.setProperty("--h", x.target.offsetHeight + "px"); }); for (const d of drawers) r.observe(d.querySelector("ul")); drawers[0].parentNode.classList.add("lie"); }
const open = () => { const h = location.hash.slice(1), d = h && drawers.find((x) => x.id === h || x.dataset.was === h); if (d) { d.open = true; d.scrollIntoView(); } };
// The head of an opened drawer goes to the top on a phone. Elsewhere only if it slipped out of view, because the one above it closed.
for (const d of drawers) d.querySelector("summary").addEventListener("click", () => { if (!d.open) requestAnimationFrame(() => requestAnimationFrame(() => { if (d.open && (matchMedia("(max-width:640px)").matches || d.getBoundingClientRect().top < 0)) d.scrollIntoView(); })); });
addEventListener("hashchange", open); open();

quiet(async () => { V = await ui.vers?.(); });
/* The order comes before the papers. Without it the desk works as ever. */
quiet(async () => { K = await import("./lib/stack.js"); S = K.stack({ name: nameOn, ul: $("#papers"), papers: () => papers, set: inOrder, undo: (t, run) => toast(t, run && { label: "Undo", run }), done: () => { sorting = false; draw(); paper.scrollIntoView({ block: "nearest", behavior: "instant" }); sorter.firstChild.focus(); } }); S.top.hidden = S.end.hidden = true; $("#papers").before(S.top); $("#papers").after(S.end); if (papers.length) draw(); });
if (history.state?.pki) history.back(); // the page was loaded again while a paper was open
/* Papers from last time, then anything a tool put on the desk. Its results are ticked, the papers from before are not. */
quiet(() => sync(true)); quiet(async () => { const fs = await handed(); if (!fs.length) return; for (const p of papers) p.off = true; put(fs, true); });
// Back to a page the browser had set aside: the tool in the hand goes back, the papers stay unless their hour is over.
addEventListener("pageshow", (e) => { if (e.persisted) { drop(); quiet(async () => { V ||= await ui.vers?.(); }); quiet(() => sync(true)); } });
addEventListener("pb-tidy", () => quiet(() => sync()));
addEventListener("storage", (e) => { if (e.key === "pb-desk") quiet(() => sync()); });
document.addEventListener("visibilitychange", () => { if (!document.hidden) quiet(() => sync()); });

window.pbUp = 1; document.getElementById("late")?.remove(); // ends the watch of build.mjs over a page that does not load
