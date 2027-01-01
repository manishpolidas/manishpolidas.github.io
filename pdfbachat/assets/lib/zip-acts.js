// What can be done with a file inside an open ZIP, the same thing for many files at once, and the small page pictures.
// The work itself is done by run() of the tools on their own pages, with their normal settings. No page parts here.
import { el, L, intake, openBlob, openLib, savePdf, render, stem, plural, size, canvasOf, emptyCanvas, toBlob, UserError, TYPES } from "./core.js";
import { errorText } from "./ui.js";
import { stopper, Stopped } from "./stop.js";
import { work as awake, stop as asleep } from "./awake.js";
import { load } from "../tool.js";

/* ---------- Kinds of files ---------- */
const EXT = { pdf: "pdf", jpg: "pic", jpeg: "pic", jfif: "pic", png: "pic", webp: "pic", gif: "pic", bmp: "pic", svg: "pic", heic: "pic", heif: "pic", avif: "pic", tif: "pic", tiff: "pic", docx: "word", docm: "word", dotx: "word", doc: "word", xlsx: "excel", xlsm: "excel", xltx: "excel", xls: "excel", pptx: "slides", pptm: "slides", ppsx: "slides", potx: "slides", ppt: "slides", csv: "csv", tsv: "csv", tab: "csv", html: "html", htm: "html", xhtml: "html", md: "md", markdown: "md", txt: "txt", text: "txt", log: "txt", epub: "epub", zip: "zip" };
const KIND = { pdf: "pdf", pic: "pic", doc: "word", sheet: "excel", slides: "slides", text: "txt", zip: "zip" };
const extOf = (n) => (/\.([^.\/]+)$/.exec(n || "")?.[1] || "").toLowerCase();
const kindOf = (F) => EXT[extOf(F.name)] || KIND[F.kind] || "other";
const TOPDF = { pic: "image-to-pdf", word: "word-to-pdf", excel: "excel-to-pdf", slides: "powerpoint-to-pdf", csv: "csv-to-pdf", html: "html-to-pdf", md: "markdown-to-pdf", txt: "text-to-pdf", epub: "epub-to-pdf" };
const open = (F) => F.state !== "locked" && F.state !== "bad", isPdf = (F) => kindOf(F) === "pdf" && open(F), isPic = (F) => kindOf(F) === "pic" && open(F);
const still = (F) => isPic(F) && !/^(gif|svg|tiff?)$/.test(extOf(F.name)); // drawing these again would lose the movement or the sharp lines, and no browser but Safari reads TIFF

/* ---------- One file ---------- */
const PW = [{ id: "pw", label: "Password to open", type: "password", hint: "Write it down. Nobody can recover it." }, { id: "pw2", label: "The same again", type: "password" }];
const SAY = [{ id: "text", label: "What should it say?", type: "text", def: "COPY", hint: "Any language works." }, { id: "layout", label: "Where", type: "select", options: [["one", "Once on each page"], ["tile", "Repeated all over"]] }];
const WAY = [{ id: "deg", label: "Which way?", type: "select", options: [["90", "Right"], ["270", "Left"], ["180", "Upside down"]] }];
// id: [name, drawing, tool, room, sticker, more]. can: the files it works on when many are picked. asPdf: the tool wants a PDF, so fileFor() makes one first.
const A = {
  fill: ["Fill in the form", "fill", "fill-pdf-form", 1, "Filled"], sign: ["Sign", "sign-pdf", "sign-pdf", 1, "Signed", { start: "sign", title: "Sign" }], pic: ["Add a picture", "pic", "edit-pdf", 1, "Picture added", { start: "image", title: "Add a picture" }],
  small: ["Make smaller", "compress-pdf", "compress-pdf", 1, "Smaller", { can: (F) => isPdf(F) || still(F), doing: "Shrinking", cannot: "made smaller" }],
  turn: ["Turn", "turn", "rotate-pdf", 1, "Turned"], pages: ["Remove pages", "pages", "delete-pages", 1, "Pages removed"],
  stamp: ["Stamp", "watermark-pdf", "watermark-pdf", 1, "Stamped", { can: isPdf, opts: SAY, doing: "Stamping", cannot: "stamped" }],
  nums: ["Page numbers", "nums", "page-numbers", 1, "Numbered", { can: isPdf, doing: "Numbering", cannot: "numbered" }],
  lock: ["Lock", "protect-pdf", "protect-pdf", 0, "Locked", { can: isPdf, opts: PW, doing: "Locking", cannot: "locked" }],
  read: ["Read words", "ocr-pdf", "ocr-pdf", 1, "Words added"], hide: ["Hide parts", "redact-pdf", "redact-pdf", 1, "Parts hidden"],
  unlock: ["Unlock", "unlock", "unlock-pdf", 1, "Unlocked"], repair: ["Try to repair it", "repair", "repair-pdf", 1, "Repaired"],
  topdf: ["Make a PDF", "topdf", "image-to-pdf", 0, "Now a PDF", { can: (F) => open(F) && !!TOPDF[kindOf(F)], doing: "Making PDFs", cannot: "made into a PDF" }],
  unpack: ["Take its files out", "zip", "", 0, "", { can: (F) => kindOf(F) === "zip" && open(F), doing: "Opening", cannot: "opened" }],
  turnpic: ["Turn", "turn", "", 0, "Turned", { can: still, opts: WAY, doing: "Turning", cannot: "turned" }],
  join: ["Join", "merge-pdf", "merge-pdf", 0, "Joined", { can: (F) => isPdf(F) || isPic(F), doing: "Joining", cannot: "joined", one: true }],
  rename: ["Rename", "tag", "rename-files", 1, "Renamed", { can: () => true, cannot: "renamed" }],
  photos: ["In one PDF", "merge-pdf", "image-to-pdf", 0, "Joined", { can: isPic, doing: "Adding", cannot: "put in it", one: true }],
};
const act = (id, x) => { const [name, icon, tool, room, did, o] = A[id]; return { id, name, icon, tool, room: !!room, did, ...o, ...x }; };
const pictureTool = { small: { tool: "compress-image" }, hide: { tool: "number-cover" }, read: { tool: "words-from-picture", did: "", adds: true }, sign: { asPdf: true } };

/* Every tool that takes one file of a kind and gives one back or a new one beside it. 0: not tried inside the ZIP yet. "+": the result is a new file. */
const G = [["organise", "Pages", "stack"], ["edit", "Sign and write", "pen"], ["optimise", "Smaller and clearer", "bolt"], ["to-pdf", "To PDF", "in"], ["from-pdf", "To another kind", "out"], ["security", "Private", "shield"]], ORDER = [1, 0, 2, 4, 3, 5];
const ALL = [
  ["rotate-pdf", "Rotate PDF", 0, "pdf", "Turned", 1], ["delete-pages", "Delete pages", 0, "pdf", "Pages removed", 1], ["organize-pdf", "Organise pages", 0, "pdf", "Pages moved", 1], ["extract-pages", "Extract pages", 0, "pdf", "+", 1], ["split-pdf", "Split PDF", 0, "pdf", "+", 1], ["crop-pdf", "Crop PDF", 0, "pdf", "Cropped", 1], ["resize-pdf", "Change page size", 0, "pdf", "Resized", 1],
  ["n-up-pdf", "Several pages on one sheet", 0, "pdf", "Changed", 0], ["booklet-pdf", "Print as a booklet", 0, "pdf", "+", 0], ["reverse-pdf", "Reverse page order", 0, "pdf", "Pages moved", 0], ["remove-blank-pages", "Remove blank pages", 0, "pdf", "Pages removed", 0], ["split-pdf-in-half", "Split in half", 0, "pdf", "+", 0], ["flip-pdf", "Flip PDF", 0, "pdf", "Changed", 0],
  ["sign-pdf", "Sign PDF", 1, "pdf", "Signed", 1], ["edit-pdf", "Edit PDF", 1, "pdf", "Edited", 1], ["fill-pdf-form", "Fill PDF form", 1, "pdf", "Filled", 1], ["annotate-pdf", "Highlight and annotate", 1, "pdf", "Marked", 1], ["watermark-pdf", "Watermark PDF", 1, "pdf", "Stamped", 1], ["page-numbers", "Add page numbers", 1, "pdf", "Numbered", 1], ["header-footer", "Header and footer", 1, "pdf", "Edited", 1],
  ["qr-on-pdf", "Add a QR code", 1, "pdf", "QR added", 0], ["create-pdf-form", "Create PDF form", 1, "pdf", "Edited", 0], ["pdf-bookmarks", "Edit bookmarks", 1, "pdf", "Edited", 0], ["pdf-metadata", "Edit metadata", 1, "pdf", "Edited", 0],
  ["compress-pdf", "Compress PDF", 2, "pdf", "Smaller", 1], ["ocr-pdf", "OCR PDF", 2, "pdf", "Words added", 1], ["repair-pdf", "Repair PDF", 2, "pdf bad", "Repaired", 1], ["grayscale-pdf", "Grayscale PDF", 2, "pdf", "Now grey", 1], ["flatten-pdf", "Flatten PDF", 1, "pdf", "Fixed", 1], ["dark-mode-pdf", "Dark mode PDF", 2, "pdf", "Changed", 0],
  ["compress-image", "Compress images", 2, "pic", "Smaller", 1], ["photo-fitter", "Resize photo and signature", 2, "pic", "Cropped", 0], ["signature-cleaner", "Signature cleaner for forms", 2, "pic", "+", 0],
  ["image-to-pdf", "Images to PDF", 3, "pic", "Now a PDF", 1], ["word-to-pdf", "Word to PDF", 3, "word", "Now a PDF", 1], ["excel-to-pdf", "Excel to PDF", 3, "excel", "Now a PDF", 1], ["powerpoint-to-pdf", "PowerPoint to PDF", 3, "slides", "Now a PDF", 1], ["csv-to-pdf", "CSV to PDF", 3, "csv", "Now a PDF", 1], ["html-to-pdf", "HTML to PDF", 3, "html", "Now a PDF", 1], ["markdown-to-pdf", "Markdown to PDF", 3, "md", "Now a PDF", 1], ["text-to-pdf", "Text to PDF", 3, "txt", "Now a PDF", 1], ["epub-to-pdf", "EPUB to PDF", 3, "epub", "Now a PDF", 1], ["slide-notes", "Print slides with note lines", 3, "slides", "+", 0],
  ["convert-image", "Convert images", 4, "pic", "Changed", 1], ["words-from-picture", "Image to text", 4, "pic", "+", 0], ["pdf-to-word", "PDF to Word", 4, "pdf", "+", 1], ["pdf-to-excel", "PDF to Excel", 4, "pdf", "+", 1], ["pdf-to-powerpoint", "PDF to PowerPoint", 4, "pdf", "+", 0], ["pdf-to-jpg", "PDF to JPG", 4, "pdf", "+", 1], ["pdf-to-png", "PDF to PNG", 4, "pdf", "+", 0], ["pdf-to-text", "PDF to text", 4, "pdf", "+", 1], ["pdf-to-html", "PDF to HTML", 4, "pdf", "+", 0], ["pdf-to-csv", "PDF to CSV", 4, "pdf", "+", 0], ["extract-images", "Extract images", 4, "pdf", "+", 0],
  ["photo-date-place", "Remove location from photos", 5, "pic", "Cleaned", 1], ["crop-picture", "Crop and straighten a picture", 2, "pic", "Cropped", 1], ["arrows-on-pictures", "Arrows and labels on pictures", 1, "pic", "Marked", 1],
  ["protect-pdf", "Protect PDF", 5, "pdf", "Locked", 1], ["unlock-pdf", "Unlock PDF", 5, "locked", "Unlocked", 1], ["redact-pdf", "Redact PDF", 5, "pdf", "Parts hidden", 1], ["number-cover", "Mask Aadhaar number (India)", 5, "pdf pic", "Parts hidden", 1], ["sanitize-pdf", "Remove hidden data", 5, "pdf", "Cleaned", 1],
];
const ICON = Object.fromEntries(Object.values(A).filter((x) => x[2] && x[1] !== "topdf").map((x) => [x[2], x[1]]).concat(Object.values(TOPDF).map((t) => [t, "topdf"]), [["compress-image", "compress-pdf"], ["number-cover", "redact-pdf"], ["words-from-picture", "ocr-pdf"], ["pdf-to-word", "pdf-to-word"]]));
/** The tools that take this file, by group. any: also those not yet tried inside the ZIP. */
export function toolsFor(F, any = false) {
  const k = F.state === "locked" ? "locked" : F.state === "bad" ? "bad" : kindOf(F); if (F.state === "bad" && !F.size) return []; if (kindOf(F) !== "pdf" && !open(F)) return [];
  return ALL.filter(([id, , , ks, , t]) => ks.split(" ").includes(k) && (id !== "fill-pdf-form" || F.form !== 0)).sort((a, b) => ORDER.indexOf(a[2]) - ORDER.indexOf(b[2])).map(([id, name, g, , did, t]) => ({ id: "tool:" + id, name, tool: id, room: true, icon: ICON[id] || "", line: G[g][2], group: G[g][0], groupName: G[g][1], did: did === "+" ? "" : did, adds: did === "+", tested: true, ...(id === "sign-pdf" && { start: "sign", title: "Sign" }) }));
}
const LIST = { form: "fill sign pic small turn pages stamp lock", pdf: "sign small pic pages turn stamp nums lock", scan: "read sign small pic pages turn stamp lock", pic: "topdf sign small turnpic hide read", locked: "unlock", bad: "repair", zip: "unpack", paper: "topdf sign" };
/** What this very file can do: the best one, up to seven more, and all tools. main is null when only its name can change. */
export function actsFor(F) {
  const k = kindOf(F), pdf = k === "pdf"; if (!open(F) && (!pdf || (F.state === "bad" && !F.size))) return { main: null, more: [], all: [] };
  const way = pdf ? (F.state === "locked" ? "locked" : F.state === "bad" ? "bad" : F.form > 0 ? "form" : F.scan ? "scan" : "pdf") : k === "pic" || k === "zip" ? k : TOPDF[k] ? "paper" : "";
  let ids = (LIST[way] || "").split(" ").filter(Boolean); if (k === "pic" && !still(F)) ids = ids.filter((x) => !/^(small|turnpic)$/.test(x) && !(/^tif/.test(extOf(F.name)) && /^(hide|read)$/.test(x)));
  // What was just done moves behind the next useful step.
  const done = (id) => (F.did || []).includes(A[id][4]); while (ids.length > 1 && done(ids[0]) && ids.some((x) => !done(x))) ids.push(ids.shift());
  const l = ids.map((id) => act(id, k === "pic" ? pictureTool[id] : id === "topdf" ? { tool: TOPDF[k] } : id === "sign" && !pdf ? { asPdf: true } : null)); if (k === "pic") for (const a of l) if (a.id === "topdf") a.tool = TOPDF.pic;
  return { main: l[0] || null, more: l.slice(1, 8), all: toolsFor(F) };
}

/* ---------- Many files ---------- */
const MANY = { join: (n) => `Join ${n}`, photos: () => "Join in one PDF", small: (n) => `Shrink ${n}`, stamp: (n) => `Stamp ${n}`, lock: (n) => `Lock ${n}`, nums: (n) => `Number ${n}`, topdf: (n, pics) => (pics ? `${n} single PDFs` : `${n} to PDF`), turnpic: (n) => `Turn ${n}`, unpack: (n) => `Open ${n}`, rename: (n) => `Rename ${n}` };
/** What makes sense for most of these files. Each says how many it works on: {n, ids, note: "2 of them cannot be joined."} */
export function actsForMany(Fs) {
  const N = Fs.length, l = [], pics = Fs.filter(isPic).length; if (!N) return l; const order = pics === N ? ["photos", "small", "topdf", "turnpic", "rename"] : ["join", "small", "stamp", "lock", "nums", "topdf", "unpack", "rename"];
  for (const id of order) { const a = act(id), ok = Fs.filter(a.can), n = ok.length, no = N - n; if (n < (a.one || id === "rename" ? 2 : 1)) continue; l.push({ ...a, room: id === "rename", name: MANY[id](n, pics === N), n, ids: ok.map((F) => F.id), note: no ? `${no} of them cannot be ${a.cannot}.` : "" }); }
  const most = l.filter((a) => a.n * 2 >= N); return most.length ? most : l;
}

/** Normal settings of a tool, as its page starts with. */
const normal = (opts = []) => Object.fromEntries(opts.filter((o) => o.type !== "head").map((o) => [o.id, o.def ?? (o.type === "check" ? false : o.type === "select" ? o.options[0][0] : "")]));
/* HTML, Markdown and text have no run() of their own: their page is a box to type in. The same page is made here with the same normal settings. */
async function paper(k, file, progress) {
  const [{ htmlToPdf, byScripts, pageOf, pageOpts, DOC_CSS }, { decode }, { esc, FAM }] = await Promise.all([import("./html2pdf.js"), import("./office-in.js"), import("./core.js")]), t = decode(file.bytes), sans = FAM.sans[4], stats = {};
  let html = t, css = "body{line-height:1.4}", title = "", v = normal(pageOpts(k === "html" ? { margin: "narrow" } : {}));
  if (k === "html" && byScripts(t)) throw new UserError("This page has no words or pictures until its scripts run, and scripts are not run here. Open it in your browser and print it to PDF there.");
  if (k === "html") title = new DOMParser().parseFromString(t, "text/html").title.trim();
  else if (k === "md") { html = await (await L.marked()).parse(t.replace(/^\ufeff?---\r?\n[\s\S]*?\r?\n---\r?\n/, "")); css = DOC_CSS + `body{font-family:${sans};font-size:11pt}h1{font-size:2em}h2{font-size:1.5em}h3{font-size:1.2em}li:has(>input){list-style:none;margin-left:-1.4em}`; }
  else { html = t.replace(/\r\n?/g, "\n").replace(/\f/g, "\n").replace(/\n+$/, "").split("\n").map((l) => `<div>${esc(l) || "<br>"}</div>`).join(""); css = `body{font:11pt/1.45 ${sans};color:#111}div{white-space:pre-wrap;overflow-wrap:anywhere;tab-size:4;min-height:1.35em}`; }
  const b = await htmlToPdf(html, { ...pageOf(v), css, title: title || stem(file.name), stats, progress });
  return { outs: [{ name: stem(file.name) + ".pdf", blob: new Blob([b], { type: TYPES.pdf }) }], note: stats.missing ? `${plural(stats.missing, "picture")} left out: only pictures stored inside the file can be used.` : "" };
}
async function toPdf(k, file, progress) {
  if (/^(html|md|txt)$/.test(k)) return paper(k, file, progress);
  const def = await load(TOPDF[k]); return def.run({ files: [file], file, of: 1, opts: normal(def.opts), progress });
}
async function turnPic(file, deg) {
  const src = await decodePic(file.file, 0), q = +deg === 180, png = /^(png|webp)$/.test(extOf(file.name)), t = extOf(file.name) === "webp" ? "image/webp" : png ? "image/png" : "image/jpeg";
  if (src.w * src.h > 5e7) throw new UserError("This picture is too large to turn here."); const w = q ? src.w : src.h, c = emptyCanvas(w, q ? src.h : src.w), k = c.width / w, g = c.getContext("2d"); g.translate(c.width / 2, c.height / 2); g.scale(k, k); g.rotate((+deg * Math.PI) / 180); g.drawImage(src.im, -src.w / 2, -src.h / 2, src.w, src.h); src.free();
  const b = await toBlob(c, t, 0.92); c.width = c.height = 0; const end = b.type === "image/png" ? "png" : b.type === "image/webp" ? "webp" : "jpg"; return { outs: [{ name: `${stem(file.name)}.${end}`, blob: b }] };
}

/** Does this PDF hold a certificate signature? Any change breaks it, so ask first. Reads the file in parts. */
export async function sealed(blob) {
  const n = 2097152, dec = new TextDecoder("latin1"); for (let i = 0; i < blob.size; i += n) if (/\/ByteRange\s*\[/.test(dec.decode(await blob.slice(i, i + n + 32).arrayBuffer()))) return true;
  return false;
}
const SEAL = "It is signed with a certificate, and any change breaks that signature.", GONE = { locked: "It has a password. Unlock it first.", bad: "It is damaged and will not open.", gone: "It is empty or damaged.", other: "Its name says PDF, but it is another kind of file." };
const why = (e) => (e?.kind && !/^(huge|method)$/.test(e.kind) && GONE[e.kind === "damaged" ? "bad" : e.kind]) || errorText(e);
const same = (a, b) => a === b || (/^jpe?g|jfif$/.test(a) && b === "jpg");
/** A name nobody else in that folder has. */
function free(work, folder, name, but, taken = new Set()) { const at = (n) => `${folder || ""}/${n}`.toLowerCase(), used = new Set(work.items.filter((F) => F.id !== but).map((F) => `${F.folder || ""}/${F.name}`.toLowerCase())); let n = name; for (let i = 2; used.has(at(n)) || taken.has(at(n)); i++) n = name.replace(/(\.[^.]+)?$/, ` (${i})$1`); taken.add(at(n)); return n; }
const asFile = (blob, name, was) => new File([blob], name, { type: blob.type || TYPES[extOf(name)] || "", lastModified: was || Date.now() });
/** The file a room should get. For Sign on a photo or a Word file that is a PDF made of it. */
export async function fileFor(work, a, id) { const f = await work.file(id); if (!a.asPdf) return f; const r = await toPdf(kindOf(f), await intake(f), () => {}), o = (r.outs || r)[0]; return asFile(o.blob, stem(f.name) + ".pdf"); }

let busy = 0;
/** Does act to each of ids, one at a time, and puts the results back as one step to undo. A file that fails stays as it was.
 *  {done, added, left: [{id, name, why}], notes: [{id, name, note}], saved: bytes less, stopped, rest: ids not reached}. anyway: also change files with a certificate signature.
 *  progress(0..1, name, "Shrinking 3 of 6") */
export async function runMany(work, a, ids, { opts = {}, progress, signal, anyway = false } = {}) {
  if (!A[a.id]) throw new Error("not an action: " + a.id);
  const T = { ...act(a.id), ...a }, n = ids.length, F = (id) => work.items.find((x) => x.id === id), res = { done: [], added: [], left: [], notes: [], saved: 0, stopped: false, rest: [] }, put = [], taken = new Set(), out = (id, why) => res.left.push({ id, name: F(id)?.name || "", why });
  if (a.id === "lock") { if (!opts.pw) throw new UserError("Type a password first."); if (opts.pw !== opts.pw2) throw new UserError("The two passwords are not the same."); }
  if (a.id === "stamp" && opts.text !== undefined && !String(opts.text).trim()) throw new UserError("Type what the stamp should say.");
  // The same stop as on the tool pages: whatever is being read or drawn ends at once.
  const box = el("div"), job = stopper(box, el("span")); let halt; const stopped = new Promise((_, j) => (halt = j)); stopped.catch(() => {});
  const off = () => { box.querySelector("button")?.onclick?.(); setTimeout(() => halt(new Stopped()), 1500); }, live = () => { if (signal?.aborted) throw new Stopped(); };
  busy++; pause(); job.start(); awake(box); signal?.addEventListener("abort", off, { once: true });
  let join = null, i = 0;
  const step = async (id, tell) => {
    const f = F(id); if (!f) return; if (T.can && !T.can(f)) return out(id, f.state === "locked" ? GONE.locked : f.state === "bad" ? GONE.bad : `This kind of file cannot be ${T.cannot}.`);
    if (a.id === "unpack") { put.push(async () => res.added.push(...(await work.unpackInner(id)))); res.done.push(id); return; }
    const file = await work.file(id); if (!T.one && !anyway && kindOf(f) === "pdf" && (await sealed(file))) return out(id, SEAL);
    const x = await intake(file); live(); const k = kindOf(f);
    if (k === "pdf" && !x.pdf) return out(id, GONE.other);
    if (T.one) return void (await joined(x, k, id, tell));
    let r;
    if (a.id === "topdf") r = await toPdf(k, x, tell);
    else if (a.id === "turnpic") r = await turnPic(x, opts.deg || 90);
    else { const def = await load(a.id === "small" ? (k === "pic" ? "compress-image" : "compress-pdf") : T.tool); r = await def.run({ files: [x], file: x, of: n, opts: { ...normal(def.opts), ...opts }, progress: tell }); }
    live(); const o = (r.outs || r)[0]; if (!o) return out(id, "Nothing came out of it.");
    if (a.id === "small") { if (o.blob.size >= file.size) return out(id, "It is already as small as this can make it."); res.saved += file.size - o.blob.size; }
    const end = extOf(o.name), name = same(extOf(f.name), end) ? f.name : free(work, f.folder, `${stem(f.name)}.${end}`, id, taken); if (r.note && ((a.id !== "small" && a.id !== "lock") || /first frame/.test(r.note))) res.notes.push({ id, name: f.name, note: r.note });
    const g = asFile(o.blob, name); put.push(async () => { await work.replace(id, g, T.did); }); res.done.push(id);
  };
  // Joined with carry(), as on the Merge page, so links and form boxes stay alive. Pictures become a page first, turned the way they are seen.
  async function joined(x, k, id, tell) {
    const P = await L.lib(), { carry } = await import("./ops-pages.js"); let b = x.bytes;
    if (k === "pic") { const r = await toPdf("pic", x, tell); b = new Uint8Array(await (r.outs || r)[0].blob.arrayBuffer()); }
    const src = await openLib(b); join ||= { d: await P.PDFDocument.create({ updateMetadata: false }), ids: [] }; const ps = await carry(join.d, src, src.getPageIndices()); live(); for (const p of ps) join.d.addPage(p); join.ids.push(id);
  }
  try {
    for (; i < n; i++) {
      const id = ids[i], name = F(id)?.name || "", word = `${T.doing} ${i + 1} of ${n}`, tell = (p) => { live(); progress?.((i + Math.min(1, Math.max(0, p || 0))) / n, name, word); }; awake(box);
      try { tell(0); const go = step(id, tell); go.catch(() => {}); await Promise.race([go, stopped]); live(); } catch (e) { if (signal?.aborted) break; if (e?.name === "Stopped") throw e; out(id, why(e)); }
      await new Promise((r) => setTimeout(r));
    }
    if (join && !signal?.aborted) {
      if (join.ids.length < 2) { for (const id of join.ids) out(id, "There was no other file left to join it with."); }
      else {
        const f0 = F(join.ids[0]), b = await savePdf(join.d), pics = join.ids.every((id) => kindOf(F(id)) === "pic"), name = free(work, f0.folder, `${stem(f0.name)}${pics ? ` and ${join.ids.length - 1} more` : "-merged"}.pdf`), g = asFile(new Blob([b], { type: TYPES.pdf }), name), last = join.ids[join.ids.length - 1];
        res.done.push(...join.ids); put.push(async () => res.added.push(...(await work.add([g], { folder: f0.folder, what: T.did, after: last }))));
      }
    }
  } catch (e) { if (!signal?.aborted) throw e; } finally { signal?.removeEventListener("abort", off); job.end(); asleep(box); busy--; join = null; }
  if (signal?.aborted) { res.stopped = true; res.rest = ids.slice(i); if (T.one) res.done = []; }
  // Kept by a stop too: what is finished goes back.
  try { if (put.length) { const all = async () => { for (const p of put) await p(); }; if (work.step) await work.step(all, T.did); else await all(); } } finally { pump(); }
  if (put.length || !signal?.aborted) progress?.(1, "", "");
  return res;
}

/* ---------- Small page pictures ---------- */
const BOX = [300, 400], KEEP = 600, LATE = 15000, done = new Map(), jobs = new Map(), running = new Set(); let gen = 0; // done: small JPG files, so 600 of them stay under about 10 MB
const keyOf = (work, F) => [work.id, F.id, F.kind, F.size, +F.date || 0, (F.did || []).join(), F.rev || 0].join("|");
/** A picture of the first page: {thumb: a canvas of your own, pages, form, scan, sealed, w, h}. thumb is null for kinds that have none, {bad: true, locked, why} for a file that will not open, null when it was given up.
 *  order: a number or a function that gives one when its turn comes, lowest first, so papers on the screen can go first. signal: no longer wanted.
 *  Pictures are made two at a time and kept packed. Drop the canvas (letGo) when its paper is far away and ask again later: that costs a few milliseconds. */
export async function look(work, id, { order = 0, signal } = {}) {
  const F = work.items.find((x) => x.id === id); if (!F || signal?.aborted) return null; if (!/^(pdf|pic)$/.test(kindOf(F))) return { thumb: null }; const key = keyOf(work, F); let r = done.get(key);
  if (r) { done.delete(key); done.set(key, r); }
  else {
    let j = jobs.get(key); if (!j) jobs.set(key, (j = { key, work, id, F, who: new Set(), gen })), (j.p = new Promise((ok) => (j.end = ok)));
    const me = { order }; j.who.add(me); const leave = () => { j.who.delete(me); if (!j.who.size && !j.on) { jobs.delete(j.key); j.end(null); } }; signal?.addEventListener("abort", leave, { once: true }); pump(); r = await j.p; signal?.removeEventListener("abort", leave);
  }
  if (!r || signal?.aborted) return null; const { pic, ...o } = r; if (r.bad) return { ...o };
  let thumb = null; if (pic) { const b = await createImageBitmap(pic); thumb = canvasOf(b, b.width, b.height); b.close(); } return { thumb, ...o };
}
export const letGo = (c) => { if (c) c.width = c.height = 0; };
/** Gives up all pictures that were asked for. all: also forgets those that were made. */
export function stopLooks(all) { gen++; for (const j of jobs.values()) { if (j.on) j.kill?.(); j.end(null); } jobs.clear(); if (all) done.clear(); }
function pause() { for (const j of running) { j.again = true; j.kill?.(); } } // a job for many files gets the memory to itself
const turnOf = (j) => { let m = Infinity; for (const w of j.who) m = Math.min(m, typeof w.order === "function" ? w.order() : w.order); return m; };
function pump() {
  if (busy) return;
  while (running.size < 2) {
    let best = null, at = Infinity; for (const j of jobs.values()) if (!j.on) { const t = turnOf(j); if (!best || t < at) { best = j; at = t; } } if (!best) return;
    const j = best; j.on = true; j.again = false; running.add(j); let t;
    Promise.race([draw(j), new Promise((ok) => (t = setTimeout(() => { j.kill?.(); ok({ thumb: null, slow: true }); }, LATE)))]).catch((e) => { if (e?.name !== "Stopped" && !j.again) console.warn(e); return { thumb: null }; }).then((r) => {
      clearTimeout(t); running.delete(j); j.on = false; j.kill = null;
      if (j.again && j.gen === gen && j.who.size) return; // asked again when the big job is over
      if (jobs.get(j.key) === j) jobs.delete(j.key); if (j.gen === gen && !j.again) { delete r.thumb; if (!r.slow) { done.set(j.key, r); while (done.size > KEEP) done.delete(done.keys().next().value); } tellWork(j, r); } j.end(j.gen === gen && !j.again ? r : null);
    }).finally(pump);
  }
}
/** What was read goes into the list too, so that the right first action shows. */
function tellWork({ work, id }, r) {
  const F = work.items.find((x) => x.id === id); if (!F || !work.set) return; const v = { ...(r.bad ? { state: r.locked ? "locked" : "bad" } : r.pages ? { pages: r.pages, form: r.form, scan: r.scan, state: "ok" } : null) };
  if (Object.keys(v).some((k) => (F[k] ?? (k === "state" ? "ok" : undefined)) !== v[k])) work.set(id, v);
}
const small = async (c) => { const b = await toBlob(c, "image/jpeg", 0.8); c.width = c.height = 0; return b; };
/** The picture as the browser shows it, turned right. side: longest side wanted, 0 for full size. */
async function decodePic(f, side) {
  const url = URL.createObjectURL(f), im = new Image(), free = () => { im.src = ""; URL.revokeObjectURL(url); };
  try { await new Promise((ok, no) => { im.onload = ok; im.onerror = no; im.src = url; }); } catch { free(); throw new UserError("This browser cannot read this picture."); }
  const w = im.naturalWidth || 800, h = im.naturalHeight || 600, k = side && Math.min(1, side / Math.max(w, h));
  if (k && k < 1 && !/svg/i.test(f.type + f.name)) try { const b = await createImageBitmap(f, { resizeWidth: Math.max(1, Math.round(w * k)), resizeHeight: Math.max(1, Math.round(h * k)), resizeQuality: "medium" }); free(); return { im: b, w, h, free: () => b.close() }; } catch { /* the slower way, then */ }
  return { im, w, h, free };
}
async function draw(j) {
  const f = await j.work.file(j.id), k = kindOf(j.F); if (j.again || j.gen !== gen) return { thumb: null };
  if (k === "pic") {
    let p; try { p = await decodePic(f, BOX[1]); } catch { return /^(hei[cf]|tiff?|avif|bmp)$/.test(extOf(f.name)) ? { thumb: null } : { bad: true, why: "This picture is damaged or has the wrong name." }; }
    const s = Math.min(1, BOX[0] / p.w, BOX[1] / p.h), c = canvasOf(p.im, p.w * s, p.h * s, "#fff"); p.free(); return { pic: await small(c), w: p.w, h: p.h };
  }
  if (k !== "pdf") return { thumb: null };
  let t, d; const shut = () => t?.destroy().catch(() => {});
  try {
    t = await openBlob(f); j.kill = shut; if (j.again) return { thumb: null };
    try { d = await t.promise; } catch (e) { if (j.again) return { thumb: null }; return e?.name === "PasswordException" ? { bad: true, locked: true, why: "It has a password." } : { bad: true, why: f.size ? "This file is damaged and will not open." : "This file is empty." }; }
    const pg = await d.getPage(1), v = pg.getViewport({ scale: 1 }), r = { pages: d.numPages, form: 0, scan: false, sealed: false, w: Math.round(v.width), h: Math.round(v.height) };
    const fs = await d.getFieldObjects().catch(() => null); let seal = false; for (const l of fs instanceof Map ? fs.values() : Object.values(fs || {})) { if (l.some((o) => o.type === "signature")) seal = true; if (l.some((o) => /^(text|checkbox|radiobutton|combobox|listbox)$/.test(o.type) && o.editable !== false && !o.hidden)) r.form++; }
    if (seal) r.sealed = await sealed(f);
    const c = await render(pg, { scale: Math.min(BOX[0] / v.width, BOX[1] / v.height) });
    if (!r.form) { const { OPS: O } = await L.js(), tx = await pg.getTextContent(); if (!tx.items.some((i) => i.str?.trim())) { const ol = await pg.getOperatorList(); r.scan = ol.fnArray.some((x) => x === O.paintImageXObject || x === O.paintInlineImageXObject || x === O.paintImageMaskXObject); } }
    return { ...r, pic: await small(c) };
  } finally { await shut(); }
}
/** "Shrunk from 6.3 MB to 2.1 MB" and the like for one line after runMany. */
export const lessSay = (r) => (r.saved > 0 ? `${size(r.saved)} less` : "");
