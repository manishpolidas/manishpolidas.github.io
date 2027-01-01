// Upload pack: one line for each paper a form asks for. Every file is turned into the type wanted, made to fit its limit and measured here.
// 1 KB is 1,000 bytes and 1 MB is 1,000,000 everywhere in this file, so a result passes whichever way a form counts.
import { L, TYPES, el, intake, openJs, openLib, savePdf, loadImage, cutOff, cutWords, download, zipAll, plural, stem, uid, UserError } from "./core.js";
import { fields, meter, dialog, toast, askPassword, errorText, busy, wayBack, hear, took, wasSaved, watched, unwatched } from "./ui.js";
import { load } from "../tool.js";
import { numberOf } from "./amount.js";
import { keepButton, onMine, pick as fromMine, pickAll } from "./mine-pick.js";

const KEY = "pb-packs", DRAFT = "pb-pack-draft", KINDS = ["pdf", "jpg", "png"], MAX_LINES = 100;
const OFFICE = { doc: "word-to-pdf", docx: "word-to-pdf", docm: "word-to-pdf", dotx: "word-to-pdf", xls: "excel-to-pdf", xlsx: "excel-to-pdf", xlsm: "excel-to-pdf", ppt: "powerpoint-to-pdf", pptx: "powerpoint-to-pdf", txt: "text-to-pdf" };
const PIC = /\.(jpe?g|jfif|png|webp|gif|bmp|avif|svg|tiff?|hei[cf])$/i;
const ACCEPT = ".pdf,image/*,.heic,.heif,.tif,.tiff," + Object.keys(OFFICE).map((x) => "." + x).join(",");
const UP = (t) => t.toUpperCase();

/* ---------- Sizes ---------- */
const trim = (n, d) => String(+n.toFixed(d));
/** Bytes as people read them, rounded up so it never looks smaller than it is. */
const show = (n) => (n < 1000 ? `${n} bytes` : n < 1e6 ? `${trim(Math.ceil(n / 100) / 10, 1)} KB` : `${trim(Math.ceil(n / 1e4) / 100, 2)} MB`);
const cap = (r) => { const v = figure(r.size); return v ? Math.floor(v * (r.unit === "MB" ? 1e6 : 1e3) + 1e-6) : null; };
const capText = (r) => `${trim(figure(r.size), 3)} ${r.unit}`;
/** "300", "1.5" or "1,000" -> a number; empty -> null; anything else -> NaN */
const figure = (s) => { const n = numberOf(s, { cur: "" }); return n === 0 ? NaN : n; };

/* ---------- Reading a pasted list ---------- */
const UNIT = "(?:k\\.?b\\.?s?|m\\.?b\\.?s?|kilobytes?|megabytes?|bytes?|k|m)(?![\\p{L}\\d])", NUM = "\\d{1,3}(?:,\\d{2,3})*,\\d{3}(?:\\.\\d+)?|\\d+(?:\\.\\d+)?|\\.\\d+";
const SIZE = new RegExp(`(?<![\\d.])(?:(${NUM})\\s*(${UNIT})?\\s*(?:-|–|to|and)\\s*)?((?<![\\d,.])\\d,\\d(?=\\s*m)|${NUM})\\s*(${UNIT})`, "giu"), TYPE = /(?<![\p{L}\d])\.?(pdf|jpe?g|jfif|png)s?(?![\p{L}\d])/giu, OTHER = /(?<![\p{L}\d])\.?(docx?|xlsx?|pptx?|gif|webp|tiff?|bmp|heic|zip)(?![\p{L}\d])/iu;
const EDGE = "[\\s.,;:|()\\[\\]{}\"“”<>≤=*•·–—_-]", FILL = "(?:max(?:imum)?\\.?|up ?to|at most|less than|not more than|no more than|smaller than|under|below|within|between|file|size|limit|format|type|only|in|as|of|or|and|to)";
const tidy = (s) => { let was; do { was = s; s = s.replace(new RegExp(`^${EDGE}+|${EDGE}+$`, "gu"), "").replace(new RegExp(`(?:^|${EDGE}+)${FILL}$`, "iu"), ""); } while (s !== was); return s.replace(/\s+/g, " "); };
const front = (s) => { let was; do { was = s; s = tidy(s).replace(new RegExp(`^${FILL}(?=${EDGE}|$)`, "iu"), ""); } while (s !== was); return s; };
/** One line of text -> {name, type, size, unit, ask: [what was guessed]}, or null for an empty line or a heading. */
export function readLine(text) {
  let s = text.normalize("NFC").replace(/[\u00a0\t]/g, (c) => (c === "\t" ? ", " : " ")).trim().replace(/^(?:\(?\d{1,3}[.)](?=\s|\D)|[-*•·])\s*/, ""); const ask = [];
  if (!s || !/[\p{L}\d]/u.test(s)) return null;
  // "Form 16 - 300 KB" is a name and a size, not a range from 16 to 300
  const sizes = [...s.matchAll(SIZE)].map((m) => { if (m[1] && !m[2] && /\d\s+[-–]\s+\d/.test(m[0]) && /[\p{L}]\s+$/u.test(s.slice(0, m.index)) && !/(pdf|jpe?g|png|size|between|from)\s+$/i.test(s.slice(0, m.index))) { const k = m[0].search(/[-–]/); m.index += k; m[0] = m[0].slice(k); m[1] = undefined; } return m; }), types = [...s.matchAll(TYPE)], row = { name: "", type: "", size: "", unit: "KB" };
  if (!sizes.length && !/\d/.test(s) && /\b(name|document|paper)/i.test(s) && /\b(type|format)\b|\bsize\b|\blimit\b/i.test(s)) return null;
  const marks = [...sizes, ...types].map((m) => [m.index, m.index + m[0].length]);
  if (sizes.length) {
    const all = sizes.map((m) => { const u = m[4].toLowerCase(), k = u[0] === "b" ? 1 : u[0] === "m" ? 1e6 : 1e3; return { n: +(/^\d,\d$/.test(m[3]) ? m[3].replace(",", ".") : m[3].replace(/,/g, "")) * k, mb: k === 1e6, low: m[1] && `${m[1]} ${UP(m[2] || m[4])}`, least: m[1] ? +m[1].replace(/,/g, "") * { b: 1, k: 1e3, m: 1e6 }[(m[2] || m[4])[0].toLowerCase()] : 0 }; }), top = all.reduce((a, b) => (b.n > a.n ? b : a)), low = top.low || (all.length > 1 && show(Math.min(...all.map((x) => x.n))));
    if (top.n > 0) { row.unit = top.mb ? "MB" : "KB"; row.size = trim(top.n / (top.mb ? 1e6 : 1e3), 3); if (low) { row.low = top.least || Math.min(...all.map((x) => x.n)); if (!(row.low > 0 && row.low < top.n)) row.low = 0; } }
  } else {
    const end = /(?:[,;|:]|\bmax(?:imum)?|\bupto|\bunder|(?:pdf|jpe?g|png))\s*(\d+(?:\.\d+)?)\s*$/i.exec(s);
    if (end) { const v = +end[1]; if (v > 0) { row.size = trim(v, 3); row.unit = v < 20 ? "MB" : "KB"; ask.push(`The size had no unit, so ${row.size} was read as ${row.unit}.`); } marks.push([s.length - end[0].length + end[0].search(/\d/), s.length]); }
  }
  if (!row.size) ask.push("No size limit was found. Type one if the form gives it.");
  const names = [...new Set(types.map((m) => { const t = m[1].toLowerCase(); return t === "pdf" || t === "png" ? t : "jpg"; }))], odd = OTHER.exec(s);
  row.type = names[0] || (/photo|picture|signature|thumb|passport size/i.test(s) ? "jpg" : "pdf");
  if (names.length > 1) ask.push(`${names.map(UP).join(" or ")} was given, so ${UP(row.type)} was picked.`);
  else if (!names.length) { ask.push(odd ? `This tool does not make ${UP(odd[1])} files, so ${UP(row.type)} was picked.` : `No type was found, so ${UP(row.type)} was picked.`); if (odd) marks.push([odd.index, odd.index + odd[0].length]); }
  marks.sort((a, b) => a[0] - b[0]);
  const bits = []; let at = 0; for (const [a, b] of marks) { bits.push(s.slice(at, Math.max(at, a))); at = Math.max(at, b); } bits.push(s.slice(at));
  row.name = (marks.length ? tidy(bits[0]) : tidy(s)) || bits.slice(1).map(front).filter((x) => /\p{L}/u.test(x)).sort((a, b) => b.length - a.length)[0] || "";
  if (!row.name) ask.push("No name was found. Type one.");
  row.name = row.name.slice(0, 80); return { ...row, ask };
}

/* ---------- Making one file fit ---------- */
const magic = (b) => (b[0] === 0xff && b[1] === 0xd8 ? "jpg" : b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e ? "png" : b[0] === 0x25 && b[1] === 0x50 && b[2] === 0x44 ? "pdf" : "");
const isTiff = (b) => (b[0] === 0x49 && b[1] === 0x49 && b[2] === 42) || (b[0] === 0x4d && b[1] === 0x4d && b[3] === 42);
const extOf = (f) => (/\.([^.]+)$/.exec(f.name)?.[1] || "").toLowerCase();
/** Runs another tool of the site with its own default options plus set. */
async function use(id, files, set, progress) { const d = await load(id); if (!d.run) { const { fileFor } = await import("./zip-acts.js"), b = await fileFor({ file: () => files[0].file }, { asPdf: true }); return { outs: [{ name: b.name, blob: b }], note: "" }; } // text files: their page is a box to type in
  const r = await d.run({ files, file: files[0], opts: { ...fields(d.opts || []).val, ...set }, progress }); return { outs: r.outs || r, note: r.note || "" }; }
const bytesOf = async (b) => new Uint8Array(await b.arrayBuffer());
const fileOf = async (blob, name) => { const bytes = await bytesOf(blob); return { id: uid(), name, type: blob.type, bytes, size: bytes.length, file: new File([blob], name, { type: blob.type }) }; };
/** Any file this tool takes -> {bytes, pages, note} as a PDF. */
async function asPdf(f, progress) {
  if (f.pdf) return { bytes: f.bytes, pages: f.pages, note: "" };
  if (f.asPdf) return f.asPdf;
  const id = OFFICE[extOf(f)] || "image-to-pdf", r = await use(id, [f], {}, progress), bytes = await bytesOf(r.outs[0].blob), d = await openJs(bytes), pages = d.numPages; await d.loadingTask.destroy();
  return (f.asPdf = { bytes, pages, note: [id !== "image-to-pdf" && "Converted to PDF here, so check the layout.", r.note].filter(Boolean).join(" ") });
}
const signed = (b) => { const t = new TextDecoder("latin1").decode(b); return /\/ByteRange\s*\[/.test(t); };
async function makePdf(r, most, progress) {
  const fs = r.files, notes = []; let blob, pages = 0;
  if (fs.length === 1 && fs[0].pdf && !fs[0].password) { blob = fs[0].file; pages = fs[0].pages; if (!most || blob.size <= most) return { blob, same: true, note: "Your file already fits, so it is unchanged." }; if (fs[0].wasLocked) { blob = new Blob([fs[0].bytes], { type: "application/pdf" }); notes.push("Saved without its limits on editing and printing."); } if (signed(fs[0].bytes)) notes.push("This PDF carries a digital signature. Making it smaller breaks that signature."); }
  else {
    const list = []; for (const [i, f] of fs.entries()) { const p = await asPdf(f, (x, t) => progress(0.3 * ((i + (x || 0)) / fs.length), t)); list.push(p); pages += p.pages; if (p.note && !notes.includes(p.note)) notes.push(p.note); }
    let b = list[0].bytes;
    if (list.length > 1) {
      progress(0.3, "Joining the files"); const { PDFDocument } = await L.lib(), d = await PDFDocument.create({ updateMetadata: false });
      for (const p of list) { const s = await openLib(p.bytes); try { if (s.getForm().getFields().length) s.getForm().flatten(); } catch {} for (const q of await d.copyPages(s, s.getPageIndices())) d.addPage(q); }
      b = await savePdf(d); notes.unshift(`${fs.length} files joined, ${plural(pages, "page")}.`);
    }
    if (fs.some((f) => f.password)) notes.push("Saved without its password.");
    blob = new Blob([b], { type: "application/pdf" });
  }
  if (most && blob.size > most) {
    const f = { ...await fileOf(blob, "paper.pdf"), pdf: true, pages }, c = await load("compress-pdf"), x = await use("compress-pdf", [f], c.target(most), (p, t) => progress(0.35 + 0.6 * (p || 0), t)); blob = x.outs[0].blob;
    if (blob.size <= most) notes.push(x.note.replace(/^Under [\d.]+ [KM]B/, `Under ${capText(r)}`));
  }
  const d = await openJs(await bytesOf(blob)), n = d.numPages; await d.loadingTask.destroy(); if (n !== pages) throw new UserError(`The new file has ${plural(n, "page")} where ${pages} were expected, so it was not kept. Try the Repair tool on your file first.`);
  return { blob, note: notes.join(" "), fix: `${pages > 1 ? "Leave out pages this paper does not need, or scan" : "Scan"} it again in grey at a lower setting. Also check that you typed the limit and its unit correctly.` };
}
async function makePic(r, most, progress) {
  if (r.files.length > 1) throw new UserError(`A ${UP(r.type)} is one picture, so this line takes one file. Remove the others, or change the type to PDF to join them.`);
  let f = r.files[0], pages = 0; const notes = [];
  if (magic(f.bytes) === r.type && (!most || f.file.size <= most)) return { blob: f.file, same: true, note: "Your file already fits, so it is unchanged." };
  if (f.pdf || OFFICE[extOf(f)] || isTiff(f.bytes)) {
    const p = await asPdf(f, (x, t) => progress(0.2 * (x || 0), t)), src = { ...f, pdf: true, bytes: p.bytes, pages: p.pages }, all = r.page === "all" && p.pages > 1, no = Math.min(p.pages, +r.page || 1); pages = p.pages; let o;
    if (p.note) notes.push(p.note); if (!f.pdf) f.pages = p.pages;
    if (all) o = await use("pdf-to-long-image", [src], { fmt: "png", w: "1240" }, (x, t) => progress(0.2 + 0.2 * (x || 0), t));
    else for (const dpi of ["200", "72"]) try { o = await use("pdf-to-png", [src], { pages: String(no), dpi }, (x, t) => progress(0.2 + 0.2 * (x || 0), t)); break; } catch (e) { if (dpi === "72") throw e; }
    if (pages > 1) notes.push(all ? `All ${pages} pages are in this one picture, one under another.` : `This is page ${no} of ${pages}. The other pages are not in it.`);
    f = await fileOf(o.outs[0].blob, stem(f.name) + ".png");
    if (r.type === "png" && (!most || f.size <= most)) return { blob: o.outs[0].blob, note: notes.join(" ") };
  }
  const say = (p, t) => progress(0.4 + 0.55 * (p || 0), t); let blob;
  if (r.type === "jpg") {
    const go = most ? await use("compress-image", [{ ...f, size: Infinity }], { mode: "target", kb: most / 1024, format: "jpg", bg: "#ffffff" }, say) : await use("convert-image", [f], { to: "jpg", q: 92 }, say); blob = go.outs[0].blob;
  } else {
    // PNG keeps every dot, so the only way down is fewer dots: look for the largest picture that fits.
    const make = async (max) => (await use("convert-image", [f], { to: "png", max }, () => {})).outs[0].blob; blob = await make(null);
    if (most && blob.size > most) {
      const im = await loadImage(blob); let lo = 0, hi = Math.max(im.naturalWidth, im.naturalHeight), best = null, b = blob;
      for (let k = 0; k < 10 && hi - lo > Math.max(2, hi * 0.02); k++) { const at = k < 3 && !best ? Math.floor(hi * Math.min(0.95, Math.max(0.1, Math.sqrt(most / b.size)))) : Math.floor((lo + hi) / 2); if (at < 16) break; say(k / 10, `Trying ${at} pixels on the longest side`); b = await make(at); if (b.size <= most) { best = b; lo = at; } else { hi = at; blob = b; } }
      if (best) blob = best;
    }
  }
  const a = await loadImage(new Blob([f.bytes], { type: f.type })).catch(() => null), z = await loadImage(blob), was = a ? Math.max(a.naturalWidth, a.naturalHeight) : 0, now = Math.max(z.naturalWidth, z.naturalHeight), dims = `${z.naturalWidth} × ${z.naturalHeight} pixels`;
  const fix = r.type === "png" ? "PNG files are large. If the form also takes JPG, change the type to JPG. Otherwise crop the picture first." : pages > 1 && r.page === "all" ? "Use one page in place of all pages." : "Crop the picture to the part that matters, and check that you typed the limit and its unit correctly.";
  if (most && blob.size <= most && now < 100 && was > 2 * now) throw new UserError(`To fit under ${capText(r)} this picture would shrink to ${dims}, too small to use. ${fix}`);
  notes.push(`${dims}${was > now * 1.02 ? `, was ${a.naturalWidth} × ${a.naturalHeight}` : ""}.${was > now * 2 ? " Check that small print can still be read." : ""}`);
  return { blob, note: notes.join(" "), fix };
}
/** Files of one line -> a file proved to be the type wanted and within the limit, or an error in plain words. */
async function fit(r, progress) {
  const most = cap(r), x = await (r.type === "pdf" ? makePdf : makePic)(r, most, progress), b = await bytesOf(x.blob);
  if (magic(b) !== r.type && !(r.type === "pdf" && x.same)) throw new UserError(`The file made was not a real ${UP(r.type)}, so it was not kept. This browser may not be able to write that type.`);
  if (most && b.length > most) throw new UserError(`Could not get under ${capText(r)}. The smallest that worked was ${show(b.length)}. ${x.fix}`);
  // The kind is what was proved above, not what the file called itself: a file can be a PDF and a drawing with a script in it at once, and "Look at it" would run that.
  return { ok: true, blob: x.blob.slice(0, b.length, TYPES[r.type]), size: b.length, note: x.note, small: r.low * 1.024 > b.length };
}

/* ---------- Saved lists ---------- */
const read = () => { try { const v = JSON.parse(localStorage.getItem(KEY) || "[]"); return Array.isArray(v) ? v.filter((p) => p && typeof p.name === "string" && Array.isArray(p.lines)) : []; } catch { return []; } };
const write = (v) => { try { localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch { toast("This browser did not let the list be saved. Its storage may be full or turned off."); return false; } };
const clean = (s) => s.normalize("NFC").replace(/[^\p{L}\p{M}\p{N}]+/gu, "-").replace(/^-+|-+$/g, "").slice(0, 60).replace(/-+$/, "");

/* ---------- The page ---------- */
function mount(root) {
  let rows = [], due = null, opening = 0, running = false, listName = "", kept = 0; // kept: papers in My papers
  const list = el("ol.pk-list"), chips = el("div.pk-saved", { hidden: true }), said = el("p.note", { role: "status", hidden: true }), m = meter({ stop: true }), sum = el("p.pk-sum", { role: "status" });
  const say = (t, act) => { said.replaceChildren(t, ...(act ? [" ", el("button.lnk", { type: "button", onclick: act.run }, act.label)] : [])); said.hidden = !t; };
  const area = el("textarea", { id: "pk-text", rows: "5", placeholder: "Certificate, PDF, 300 KB\nPhoto, JPG, 50 KB\nResume, PDF, 2 MB" });
  const panel = el("div.pk-paste", { hidden: true, id: "pk-paste" }, el("label", { for: "pk-text" }, "One paper on each line", el("small", {}, "Name, type and largest size, in any order. Copy it from the form if you can.")), area, el("p.acts", {}, el("button.btn.small", { type: "button", onclick: () => { if (!area.value.trim()) { say("There is nothing in the box yet."); area.focus(); } else if (addText(area.value)) { area.value = ""; toggle(false); } } }, "Add these lines"), el("button.btn.ghost.small", { type: "button", onclick: () => toggle(false) }, "Close")));
  const toggle = (on) => { panel.hidden = !on; pasteB.setAttribute("aria-expanded", String(on)); (on ? area : pasteB).focus(); };
  const addB = el("button.btn.ghost.small", { type: "button", onclick: () => { const r = add(); after(); r.nameI.focus(); } }, "Add a line"), pasteB = el("button.btn.ghost.small", { type: "button", "aria-expanded": "false", "aria-controls": "pk-paste", onclick: () => toggle(panel.hidden) }, "Paste a list"), saveB = el("button.btn.ghost.small", { type: "button", onclick: keep }, "Save this list"), emptyB = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: startEmpty }, "Start empty"), keptP = el("p.small", { role: "status", hidden: true });
  const go = el("button.btn", { type: "button", onclick: run }, "Make them fit"), home = el("span", { hidden: true }), zip = el("button.btn", { type: "button", hidden: true, onclick: saveAll }), hold = el("span", { hidden: true, style: { display: "contents" } }, keepButton(() => ready().map((r) => ({ name: fileName(r), blob: r.st.blob })))), fillB = el("button.btn.ghost.small", { type: "button", hidden: true, onclick: fill }, "Fill from My papers"), empty = () => rows.filter((r) => r.name.trim() && !r.files.length);
  const runs = el("section.step.run", {}, sum, el("p.acts", {}, home, go, zip, hold), m.box);
  root.append(el("div.plate.work.upk", {}, el("section.step", {}, el("h2", {}, "Your papers"), el("p.small", {}, "Add a line for each paper, with the type and the largest size the form gives. Then put your file on it. Files stay on this device."), chips, el("p.acts", {}, pasteB, saveB, fillB), panel, said, list, el("p.acts", {}, addB, emptyB), keptP), runs));

  /* The lines on the page stay in this browser while they are worked on, apart from the saved lists. Files never do. Written only when they differ from what the page began with. */
  const lines = () => asked().map((r) => ({ name: r.name.trim(), type: r.type, size: r.size.trim(), unit: r.unit, low: r.low })), sig = () => JSON.stringify([listName, lines()]); let base = '["",[]]', timer = 0, stored = false;
  function store() {
    clearTimeout(timer); timer = 0; let ok = true; const l = lines();
    try { if (l.length && sig() !== base) { localStorage.setItem(DRAFT, JSON.stringify({ v: 1, name: listName, lines: l })); stored = true; } else { if (stored) localStorage.removeItem(DRAFT); stored = false; } } catch { ok = false; stored = false; }
    keptP.textContent = ok ? "These lines are saved in this browser. The files are not." : "This browser did not save these lines, because its storage is full or turned off."; keptP.hidden = ok && !stored;
  }
  const earlier = () => { try { const v = JSON.parse(localStorage.getItem(DRAFT) || "null"), l = v?.v === 1 && Array.isArray(v.lines) ? v.lines.filter((x) => x && typeof x === "object").slice(0, MAX_LINES).map((x) => ({ ...x, name: typeof x.name === "string" ? x.name : "", size: ["string", "number"].includes(typeof x.size) ? x.size : "", ask: [] })) : []; return l.length ? { name: typeof v.name === "string" ? v.name : "", lines: l } : null; } catch { return null; } };
  addEventListener("pagehide", () => timer && store()); document.addEventListener("visibilitychange", () => document.hidden && timer && store());
  /** An empty list. What was there comes back with its files, in front of what was typed since. */
  function startEmpty() {
    if (opening || running) return toast("Wait until the papers are done."); const was = rows.filter((r) => !blank(r)), name = listName;
    rows = []; list.replaceChildren(); listName = ""; add(); m.done(); after(); rows[0].nameI.focus();
    say("The list is empty.", { label: "Put it back", run: () => { if (opening || running) return toast("Wait until the papers are done."); const now = rows.filter((r) => !blank(r)); rows = [...was, ...now]; list.replaceChildren(...rows.map((r) => r.li)); listName ||= name; say("The lines are back."); after(); rows[0].nameI.focus(); } });
  }

  /* Lines */
  const blank = (r) => !r.name.trim() && !r.files.length && !r.size.trim();
  const label = (r) => r.name.trim() || `line ${rows.indexOf(r) + 1}`;
  const fileName = (r) => `${String(rows.indexOf(r) + 1).padStart(2, "0")}-${clean(r.name) || clean(stem(r.files[0]?.name || "")) || "paper"}.${r.type}`;
  function add(v = {}) {
    const r = { id: uid(), k: v.k, name: v.name || "", type: KINDS.includes(v.type) ? v.type : "pdf", size: String(v.size ?? ""), unit: v.unit === "MB" ? "MB" : "KB", low: +v.low || 0, ask: v.ask || [], files: [], page: "1", st: null, msg: "", opening: 0 };
    const lab = (t, i, c = "") => { i.id = `pk-${r.id}-${t[0]}${t.length}`; return el("div.pk-f" + c, {}, el("label", { for: i.id }, t), i); }, changed = () => { r.st = null; paint(r); after(); };
    r.nameI = el("input", { type: "text", maxlength: "80", value: r.name, autocomplete: "off", placeholder: "Certificate", oninput: () => { r.name = r.nameI.value; r.ask = r.ask.filter((x) => !/^No name/.test(x)); paint(r); after(); }, onpaste: (e) => { const t = e.clipboardData.getData("text/plain"); if (/\S[\r\n]+\s*\S/.test(t)) { e.preventDefault(); addText(t); } } });
    r.typeI = el("select", { onchange: () => { r.type = r.typeI.value; r.ask = []; changed(); } }, KINDS.map((k) => el("option", { value: k, selected: k === r.type }, UP(k))));
    r.sizeI = el("input", { type: "text", inputmode: "decimal", value: r.size, autocomplete: "off", placeholder: "No limit", oninput: () => { const u = /^\s*([\d.,]+)\s*([km])b?\s*$/i.exec(r.sizeI.value); if (u) { r.unit = UP(u[2]) + "B"; r.unitI.value = r.unit; } r.size = u ? u[1] : r.sizeI.value; r.low = 0; r.ask = []; changed(); }, onblur: () => { if (!Number.isNaN(figure(r.size))) r.sizeI.value = r.size; } });
    r.unitI = el("select", { onchange: () => { r.unit = r.unitI.value; r.low = 0; r.ask = []; changed(); } }, ["KB", "MB"].map((u) => el("option", { value: u, selected: u === r.unit }, u)));
    r.pick = el("input.vh", { type: "file", accept: ACCEPT, multiple: true, tabindex: "-1", "aria-hidden": "true", onchange: () => { const fs = [...r.pick.files]; r.pick.value = ""; put(r, fs); } });
    r.addF = el("button.btn.small", { type: "button", onclick: () => r.pick.click() }); r.mineB = el("button.btn.ghost.small", { type: "button", onclick: async () => { const fs = await fromMine({ line: r.name.trim(), type: r.type, takes: ACCEPT }); if (fs && rows.includes(r)) await put(r, fs); } }, "From My papers"); r.no = el("b.pk-n", {}); r.fl = el("ul.files"); r.pg = el("div.pk-f.pk-page", { hidden: true }); r.hint = el("p.small.pk-hint", { hidden: true }); r.out = el("div.pk-st", { hidden: true });
    r.del = el("button.ib", { type: "button", onclick: () => { const i = rows.indexOf(r); rows.splice(i, 1); r.li.remove(); if (!rows.length) add(); after(); (rows[Math.min(i, rows.length - 1)]?.nameI || addB).focus(); } }, "×");
    r.li = el("li.pk-row", { role: "group" }, r.no, lab("Name", r.nameI, ".pk-name"), el("div.pk-spec", {}, lab("Type", r.typeI), lab("Largest size", r.sizeI), lab("KB or MB", r.unitI)), r.del, el("div.pk-body", {}, r.hint, r.fl, r.pg, el("p.pk-add", {}, r.addF, r.mineB, el("span.small", {}, "or drop files on this line"), r.pick), r.out));
    for (const e of ["dragenter", "dragover"]) r.li.addEventListener(e, (x) => { if (x.dataTransfer.types.includes("Files")) { x.preventDefault(); r.li.classList.add("over"); } });
    r.li.addEventListener("dragleave", (x) => { if (!r.li.contains(x.relatedTarget)) r.li.classList.remove("over"); });
    r.li.addEventListener("drop", (x) => { r.li.classList.remove("over"); if (x.dataTransfer.files.length) { x.preventDefault(); x.stopPropagation(); put(r, [...x.dataTransfer.files]); } });
    rows.push(r); list.append(r.li); return r;
  }
  /** Redraw what can change on a line. The boxes being typed in are left alone. */
  function paint(r) {
    const i = rows.indexOf(r), n = r.files.length, same = r.name.trim() && rows.some((x) => x !== r && x.name.trim().toLowerCase() === r.name.trim().toLowerCase()), bad = Number.isNaN(figure(r.size));
    r.no.textContent = i + 1; r.li.setAttribute("aria-label", `Line ${i + 1}${r.name.trim() ? ", " + r.name.trim() : ""}`); r.del.setAttribute("aria-label", `Remove line ${i + 1}`);
    r.addF.textContent = r.opening ? "Opening…" : n ? "Add another file" : "Add a file"; r.addF.disabled = !!r.opening; r.addF.classList.toggle("ghost", !!n); r.addF.setAttribute("aria-label", `${r.addF.textContent} to ${label(r)}`);
    r.mineB.hidden = !kept; r.mineB.disabled = !!r.opening; r.mineB.setAttribute("aria-label", `From My papers, to ${label(r)}`); const cut = r.files.filter((f) => f.cut).map((f) => f.name), hints = [...r.ask, cut.length && cutWords(cut), r.low && `The form's smallest size, ${show(r.low)}, is checked too.`, same && "Another line has this name too. The number in front keeps the two files apart."].filter(Boolean); r.hint.textContent = hints.join(" "); r.hint.hidden = !hints.length; r.sizeI.setAttribute("aria-invalid", String(bad));
    r.fl.replaceChildren(...r.files.map((f, k) => el("li", {}, el("span", {}, el("b", {}, f.name), el("i", {}, [show(f.file.size), (f.pdf || f.pages > 1) && plural(f.pages, "page"), f.password && "opened with its password"].filter(Boolean).join(" · "))), n > 1 && el("button.ib", { type: "button", disabled: !k, "aria-label": `Move ${f.name} up`, onclick: () => { r.files.splice(k - 1, 0, r.files.splice(k, 1)[0]); r.st = null; paint(r); after(); (r.fl.children[k - 1].querySelector(".ib:not(:disabled)") || r.addF).focus(); } }, "↑"), el("button.ib", { type: "button", "aria-label": `Remove ${f.name}`, onclick: () => { r.files.splice(k, 1); r.st = null; r.msg = ""; r.page = "1"; paint(r); after(); r.addF.focus(); } }, "×"))));
    const pages = r.type !== "pdf" && n === 1 ? r.files[0].pages || 1 : 1; r.pg.hidden = pages < 2;
    if (pages > 1 && r.pg.dataset.for !== r.files[0].id + r.type) {
      const s = el("select", { id: `pk-${r.id}-page`, onchange: () => { r.page = s.value; r.st = null; paint(r); after(); } }, [...Array(Math.min(pages, 300)).keys()].map((p) => el("option", { value: String(p + 1), selected: r.page === String(p + 1) }, `Page ${p + 1}`)), el("option", { value: "all", selected: r.page === "all" }, "All pages in one tall picture"));
      r.pg.dataset.for = r.files[0].id + r.type; r.pg.replaceChildren(el("label", { for: s.id }, `This file has ${pages} pages. A ${UP(r.type)} is one picture. Which page?`), s);
    }
    const s = r.st, msg = r.msg || (s?.bad ?? ""), kids = []; r.li.classList.toggle("ok", !!s?.ok && !msg); r.li.classList.toggle("no", !!msg || bad);
    if (bad) kids.push(el("p.bad", {}, `“${r.sizeI.value.trim()}” is not a size. Type a number, like 300.`));
    if (msg) kids.push(el("p.bad", {}, msg));
    if (s?.work) kids.push(el("p", {}, "Working…"));
    if (s?.ok) kids.push(el("p", {}, el("b.pk-ready", {}, `Ready, ${show(s.size)}`), cap(r) ? ` (limit ${capText(r)})` : " (no limit was typed)", el("small", {}, `${fileName(r)}. ${s.note}`)), ...[s.small && el("p.note", {}, `This file is smaller than the form's smallest size, ${show(r.low)}. `, r.type === "pdf" ? "Scan the paper again at a higher setting." : el("span", {}, "The ", el("a", { href: "../photo-fitter/" }, "Resize photo and signature"), " can meet both sizes."))].filter(Boolean), el("p.acts", {}, el("button.btn.small", { type: "button", "aria-label": `Download ${fileName(r)}`, onclick: (e) => { download(s.blob, fileName(r)); took.say?.(e.currentTarget); hear(`Downloaded: ${fileName(r)}`); } }, "Download"), el("button.btn.ghost.small", { type: "button", "aria-label": `Look at ${fileName(r)}`, onclick: () => { const u = URL.createObjectURL(s.blob); window.open(u, "_blank"); setTimeout(() => URL.revokeObjectURL(u), 6e5); } }, "Look at it")));
    r.out.replaceChildren(...kids); r.out.hidden = !kids.length;
  }
  const ready = () => rows.filter((r) => r.st?.ok), asked = () => rows.filter((r) => !blank(r));
  function after() {
    for (const r of rows) paint(r);
    const ok = ready(), all = asked(), some = rows.some((r) => r.files.length), wrong = all.find((r) => r.st?.bad || r.msg || Number.isNaN(figure(r.size))), done = all.length && ok.length === all.length;
    busy(some || all.length > 1); go.hidden = !!done && !running; go.disabled = running || !!opening || !some; saveB.disabled = !all.length; fillB.hidden = !kept || empty().length < 2; emptyB.hidden = !all.length; emptyB.disabled = running || !!opening; clearTimeout(timer); timer = setTimeout(store, 400);
    go.classList.toggle("ghost", ok.length > 0 && !running); go.textContent = ok.length && !running ? "Do the rest" : "Make them fit";
    const mine = ok.filter((r) => r.k), to = !running && mine.length > 0 && wayBack(mine.map((r) => ({ name: fileName(r), blob: r.st.blob })), "." + mine.map((r) => r.k).join(".")); home.replaceChildren(...(to ? [to.btn] : [])); home.hidden = !to; hold.hidden = !ok.length || running || !!to; zip.classList.toggle("ghost", !!to);
    zip.hidden = !ok.length || running; if (zip.textContent !== "Downloaded" || zip.n !== ok.length) zip.textContent = ok.length && ok.every((r) => took.has(r.st.blob)) ? "Download again" : ok.length === 1 ? "Download" : `Download ${ok.length} files (ZIP)`; zip.n = ok.length;
    if (ok.length && !running) watched({ box: runs, outs: ok.map((r) => ({ name: fileName(r), blob: r.st.blob })), o: {}, dl: zip }); else unwatched(runs);
    sum.hidden = running || !(ok.length || wrong); sum.replaceChildren(...[done ? [ok.length === 1 ? "Your paper is ready. " : `All ${ok.length} papers are ready. `, el("span", {}, ok.length === 1 ? "Look at it before you upload it." : "Look at each file before you upload it.")] : `${ok.length} of ${all.length} ready. `].flat(), ...(wrong && !done ? [el("button.lnk", { type: "button", onclick: () => { wrong.li.scrollIntoView({ block: "center" }); wrong.addF.focus({ preventScroll: true }); } }, `See line ${rows.indexOf(wrong) + 1}`)] : []));
  }
  function addText(text) {
    const lines = text.split(/\r?\n/).filter((x) => x.trim()), got = lines.slice(0, MAX_LINES).map(readLine).filter(Boolean); if (!got.length) { say("No papers were found in that text. Put one on each line, like: Certificate, PDF, 300 KB"); return false; }
    for (const r of rows.filter(blank)) { rows.splice(rows.indexOf(r), 1); r.li.remove(); }
    const made = got.map(add), odd = made.filter((r) => r.ask.length).map((r) => rows.indexOf(r) + 1), skipped = Math.min(lines.length, MAX_LINES) - got.length;
    say([`${plural(got.length, "line")} read.`, odd.length ? `Something was guessed or missing on ${odd.length === 1 ? "line" : "lines"} ${odd.join(", ")}, so check ${odd.length === 1 ? "it" : "them"} below.` : got.length === 1 ? "Check it against the form." : "Check them against the form.", skipped && `${plural(skipped, "line")} left out as a heading or empty.`, lines.length > MAX_LINES && `Only the first ${MAX_LINES} lines were used.`].filter(Boolean).join(" ")); after(); return true;
  }

  /* Files */
  async function put(r, files) {
    if (running) return toast("Wait until the papers are done, then add this file.");
    if (r.opening) return toast("Wait until the last file has opened."); if (!files.length) return;
    r.opening++; opening++; r.msg = ""; r.st = null; paint(r); after(); const msgs = [];
    for (const f of files) try {
      if (!f.size) throw new UserError(`“${f.name}” is empty. Save or download it again, then add it.`);
      if (!/\.pdf$/i.test(f.name) && !PIC.test(f.name) && !OFFICE[extOf(f)] && !/^image\/|pdf$/.test(f.type)) throw new UserError(`“${f.name}” is not a file this tool can use. Add a PDF, a picture, or a Word, Excel, PowerPoint or text file.`);
      const x = await intake(f, askPassword); x.file = f; x.cut = await cutOff(f); r.files.push(x);
    } catch (e) { const t = errorText(e); msgs.push(t + (/is locked/.test(t) ? " Add it again and type its password." : "")); }
    r.opening--; opening--; r.msg = msgs.join(" "); r.pg.dataset.for = ""; if (r.files.length === 1) r.page = "1"; after(); r.addF.focus({ preventScroll: true });
  }
  /** One window for every line that has a name and no file yet. */
  async function fill() { const got = await pickAll({ lines: empty().map((r) => ({ id: r.id, name: r.name.trim(), type: r.type })), takes: ACCEPT }); for (const [id, f] of got || []) { const r = rows.find((x) => x.id === id); if (r && !r.files.length) await put(r, [f]); } }
  onMine((n) => { kept = n; after(); });
  /** Files that were not aimed at a line: onto an empty line with the same name, or a new line. Never a guess. */
  async function take(files) {
    if (running) return toast("Wait until the papers are done, then add this file.");
    if (due) { const d = due, l = [...files]; due = null; if (d.reduce((a, b) => a + b, 0) === l.length) { for (const [i, k] of d.entries()) if (k) await put(rows[i], l.splice(0, k)); return; } } // each on its own line
    const key = (s) => clean(stem(s)).toLowerCase(), jobs = [];
    for (const f of files) {
      const free = rows.filter((r) => !r.files.length && !r.opening && !jobs.some((j) => j[0] === r)), k = key(f.name); let r = free.find((x) => x.name.trim() && clean(x.name).toLowerCase() === k) || free.find(blank);
      if (!r) r = add(); if (!r.name) { r.name = stem(f.name).slice(0, 80); r.nameI.value = r.name; if (!r.size) r.typeI.value = r.type = /^image\/(jpeg|png)$/.test(f.type) ? (f.type === "image/png" ? "png" : "jpg") : "pdf"; } jobs.push([r, f]);
    }
    for (const [r, f] of jobs) await put(r, [f]);
    toast(`${plural(jobs.length, "file")} added. Set the type and size on ${jobs.length === 1 ? "line " + (rows.indexOf(jobs[0][0]) + 1) : "each line"}.`);
  }
  const stray = (e) => root.isConnected && !e.defaultPrevented && e.dataTransfer?.types.includes("Files");
  document.addEventListener("dragover", (e) => { if (stray(e)) e.preventDefault(); });
  document.addEventListener("drop", (e) => { if (stray(e)) { e.preventDefault(); take([...e.dataTransfer.files]); } });
  document.addEventListener("paste", (e) => { if (!/INPUT|TEXTAREA/.test(e.target.tagName) && e.clipboardData.files.length) take([...e.clipboardData.files]); });

  /* Run and save */
  async function run() {
    const todo = asked().filter((r) => !r.st?.ok); running = true; list.inert = true; for (const b of [addB, pasteB]) b.disabled = true; panel.hidden = true; pasteB.setAttribute("aria-expanded", "false"); chips.inert = true;
    for (const r of todo) { r.st = null; if (r.files.length) { r.warn = r.msg; r.msg = ""; } } after(); saveB.disabled = true;
    for (const [k, r] of todo.entries()) {
      if (m.stopping) break; if (!r.files.length) { r.st = { bad: r.msg || "There is no file on this line. Add one, or remove the line if you do not need it." }; paint(r); continue; }
      if (Number.isNaN(figure(r.size))) { paint(r); continue; }
      r.st = { work: true }; paint(r); const at = (p, t) => m.set((k + Math.min(1, p || 0)) / todo.length, `${k + 1} of ${todo.length}, ${label(r)}${t ? ": " + t : ""}`); at(0.02);
      try { r.st = await fit(r, at); if (r.warn) r.st.note = `Something was left out of this file. ${r.warn} ${r.st.note}`; } catch (e) { if (!m.stopping) r.st = { bad: errorText(e) }; }
      if (m.stopping) r.st = null; paint(r); // the file being made when it was stopped is not one of the finished ones
    }
    running = false; list.inert = chips.inert = false; for (const b of [addB, pasteB]) b.disabled = false; if (m.stopping) { const n = todo.filter((r) => r.st?.ok).length; after(); return m.fail(null, false, n && { say: `Stopped after ${n} of ${todo.length}. The finished files are still here.` }); } m.done(); after();
    (zip.hidden ? go : zip).focus({ preventScroll: true });
  }
  async function saveAll() {
    const ok = ready(), all = ok.map((r) => ({ name: fileName(r), blob: r.st.blob })), said = () => { wasSaved(all); took.say?.(zip); hear(`Downloaded: ${plural(all.length, "file")}`); }; if (ok.length === 1) { download(all[0].blob, all[0].name); return said(); }
    zip.disabled = true; try { const z = await zipAll(all, (clean(listName) || "upload-pack") + ".zip"); download(z.blob, z.name); said(); } catch (e) { m.fail(e); } zip.disabled = false;
  }

  /* Saved lists */
  async function keep() {
    const i = el("input", { type: "text", id: "pk-as", maxlength: "40", value: listName, autocomplete: "off" }), n = await dialog("Save this list", el("div", {}, el("label", { for: "pk-as" }, "Name of the list"), i, el("p.small", {}, "Only names, types and sizes are kept, in this browser. Your files are not saved.")), [{ label: "Save", value: () => i.value.trim() || (i.focus(), false) }, { label: "Cancel", ghost: true, value: () => null }]);
    if (!n) return saveB.focus(); const all = read(), old = all.findIndex((p) => p.name.toLowerCase() === n.toLowerCase()), v = { name: n, lines: asked().map((r) => ({ name: r.name.trim(), type: r.type, size: r.size.trim(), unit: r.unit, low: r.low })) };
    if (old >= 0) all[old] = v; else all.push(v); if (write(all)) { listName = n; toast(old >= 0 ? `“${n}” was updated.` : `“${n}” is saved in this browser.`); saved(); } saveB.focus();
  }
  function saved() {
    const all = read(); chips.hidden = !all.length;
    chips.replaceChildren(el("b", {}, "Saved lists"), ...all.map((p) => el("span", {}, el("button.btn.ghost.small", { type: "button", "aria-label": `Open the list ${p.name}`, onclick: () => open(p) }, p.name), el("button.ib", { type: "button", "aria-label": `Delete the list ${p.name}`, onclick: async () => { if (!(await dialog(`Delete “${p.name}”?`, el("p", {}, "The saved list goes from this browser. The lines on this page stay."), [{ label: "Delete", value: () => true }, { label: "Keep it", ghost: true, value: () => null }]))) return; write(read().filter((x) => x.name !== p.name)); if (listName === p.name) listName = ""; saved(); addB.focus(); } }, "×"))));
  }
  async function open(p) {
    if (opening) return toast("Wait until the last file has opened.");
    if (asked().length && !(await dialog(`Open “${p.name}”?`, el("p", {}, "It replaces the lines on this page. Files you added here are taken off, not deleted from your device."), [{ label: "Open it", value: () => true }, { label: "Go back", ghost: true, value: () => null }]))) return;
    rows = []; list.replaceChildren(); for (const l of p.lines.slice(0, MAX_LINES)) add(l && typeof l === "object" ? l : {}); if (!rows.length) add(); listName = p.name; m.done(); say(`“${p.name}” is open, ${plural(rows.length, "line")}. Check that the limits are still the same on the form.`); after();
  }
  const old = earlier(), bring = () => { for (const r of rows.filter(blank)) { rows.splice(rows.indexOf(r), 1); r.li.remove(); } old.lines.forEach(add); listName ||= old.name; stored = true; }, still = () => `Your list with ${plural(old.lines.length, "paper")} is still here. Files are not kept, so add them again.`;
  add(); saved();
  // "Papers for an application" sends its lines in the address, after the #. That part never leaves the browser.
  const sent = /^#form=(.+)$/.exec(location.hash)?.[1]; if (old && !sent) { bring(); say(still()); } after(); if (sent) { history.replaceState(null, "", location.pathname + location.search); try { const p = JSON.parse(decodeURIComponent(sent)); if (Array.isArray(p?.lines) && p.lines.length) { if (p.lines.some((l) => l?.n)) due = p.lines.map((l) => +l?.n || 0); open({ name: String(p.name || "List").slice(0, 40), lines: p.lines }); base = sig(); if (old) say(`${said.textContent} The list you had here before is kept until you change this one.`, { label: "Add its lines too", run: () => { bring(); say("The lines from before are at the end."); after(); } }); } } catch { say("The list could not be read. Go back and send it again."); } }
  return { take };
}
export default { "upload-pack": { mount } };
