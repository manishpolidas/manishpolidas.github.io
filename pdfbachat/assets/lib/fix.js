// A way out of the common problems: which tool helps with a file that did not open or could not be done. Loaded only when something went wrong.
// Each answer is {say, label, to, files, back} for a button to another tool, {say, label, set} for a setting of this tool, or {say} alone when no button would really help.
import { openJs, loadImage, UserError } from "./core.js";

const CONV = { pic: "image-to-pdf", docx: "word-to-pdf", xlsx: "excel-to-pdf", pptx: "powerpoint-to-pdf", html: "html-to-pdf", md: "markdown-to-pdf", txt: "text-to-pdf", csv: "csv-to-pdf", epub: "epub-to-pdf" };
const WHAT = { pdf: ["a PDF", "PDFs"], pic: ["a picture", "pictures"], docx: ["a Word file", "Word files"], xlsx: ["an Excel file", "Excel files"], pptx: ["a PowerPoint file", "PowerPoint files"], html: ["a web page", "web pages"], md: ["a Markdown file", "Markdown files"], txt: ["a text file", "text files"], csv: ["a table (CSV)", "tables (CSV)"], epub: ["an e-book", "e-books"] };
const ENDS = [[/\.pdf$/, "pdf"], [/\.(jpe?g|jfif|png|webp|gif|bmp|svg|hei[cf]|avif|tiff?)$/, "pic"], [/\.do(cx|cm|tx)$/, "docx"], [/\.xl(sx|sm|tx)$/, "xlsx"], [/\.p(ptx|ptm|psx|otx)$/, "pptx"], [/\.x?html?$/, "html"], [/\.(md|markdown|mdown)$/, "md"], [/\.(txt|text|log)$/, "txt"], [/\.(csv|tsv|tab)$/, "csv"], [/\.epub$/, "epub"], [/\.(doc|xls|ppt)$/, "old"]];
const kindOf = (f) => ENDS.find(([r]) => r.test(f.name.toLowerCase()))?.[1] || (f.type === "application/pdf" ? "pdf" : f.type?.startsWith("image/") ? "pic" : "");
const NEW = { doc: ["Word", ".docx"], xls: ["Excel", ".xlsx"], ppt: ["PowerPoint", ".pptx"] };
const names = (fs) => (fs.length < 3 ? fs.map((f) => `“${f.name}”`).join(" and ") : `“${fs[0].name}” and ${fs.length - 1} more`);

/** Files a tool does not take, in groups with the same way out. takes(file): whether the tool takes such a file; want: "PDFs and pictures". */
export async function wrongKind(files, { id, takes, want }) {
  const pdf = takes({ name: "x.pdf", type: "application/pdf" }), pic = takes({ name: "x.jpg", type: "image/jpeg" }), maker = /-to-pdf$/.test(id) && !/^(scan|handwriting)/.test(id), by = new Map(), res = [];
  for (const f of files) {
    let k = kindOf(f);
    // Offer the picture tool only for a photo this browser can really open.
    if (k === "pic" && /hei[cf]/i.test(f.name + f.type) && (pdf || maker) && !(await loadImage(f).then(() => 1, () => 0))) k = "heic"; else if (k === "old") k = f.name.split(".").pop().toLowerCase();
    by.set(k, (by.get(k) || []).concat(f));
  }
  for (const [k, fs] of by) {
    const one = fs.length === 1, is = `${names(fs)} ${one ? "is" : "are"} ${WHAT[k]?.[one ? 0 : 1]}`, to = pdf || maker ? CONV[k] : pic && k === "pdf" ? "pdf-to-jpg" : "";
    if (k === "pic" && id === "redact-pdf") res.push({ say: `${is}. Photos have their own page.`, label: `Hide parts of the ${one ? "photo" : "photos"}`, to: "hide-in-photo", files: fs, back: false });
    else if (k === "pic" && id === "compress-pdf") { const kb = /-to-(50|100|200)kb\/$/.exec(location.pathname)?.[1]; res.push({ say: `${is}. Photos have their own page.`, label: `Compress the ${one ? "photo" : "photos"}`, to: kb ? `compress-image-to-${kb}kb` : "compress-image", files: fs, back: false, on: true }); } // on: goes there by itself when nothing else was given or is open
    else if (k === "pdf" && maker) res.push({ say: `${names(fs)} ${one ? "is already a PDF" : "are already PDFs"}.` });
    else if (k === "heic") res.push({ say: `${names(fs)} ${one ? "is an iPhone photo" : "are iPhone photos"} (HEIC) this browser cannot open. Open this page in Safari, or save the photo as JPG first.` });
    else if (NEW[k] && (pdf || maker)) res.push({ say: `${names(fs)} ${one ? "is" : "are"} in the old ${NEW[k][0]} format. Open ${one ? "it" : "them"} in ${NEW[k][0]} and save as PDF or ${NEW[k][1]}.` });
    else if (to && to !== id) res.push({ say: `${is}. This tool takes ${want}.`, label: to === "pdf-to-jpg" ? `Turn ${one ? "its" : "the"} pages into pictures` : `Turn ${one ? "it" : "them"} into a PDF`, to, files: fs, back: !maker });
    else res.push({ say: `Left out ${names(fs)}: this tool takes ${want}.` });
  }
  return res;
}

/** No text on the first pages, so reading the pictures is worth it. */
async function isScan(f) {
  try { const d = await openJs(f.bytes); try { for (let i = 1; i <= Math.min(6, d.numPages); i++) if ((await (await d.getPage(i)).getTextContent()).items.some((x) => x.str?.trim())) return false; return true; } finally { d.loadingTask.destroy(); } } catch { return false; }
}
const BROKEN = /failed to parse|expected instance of PDF|invalid (pdf )?object|PDF header|catalog|missing root|XRef/i, FULL = /memory|allocation|too large/i;
/** x: {id: this tool, file: what intake() made of the file, or a File, opts, val: the settings of the tool, mended: tools that already worked on this file, takes} */
export async function remedy(e, { id, file, opts = [], val = {}, mended = [], takes } = {}) {
  const raw = e.file || file?.file || (file instanceof Blob ? file : null), msg = String(e?.message || ""), own = e instanceof UserError, name = raw?.name || "This file";
  const go = (to, label, say, files = [raw]) => (raw && to !== id && !mended.includes(to) ? { say, label, to, files, back: true } : null);
  if (e.kind === "damaged") return go("repair-pdf", "Try to repair it", `“${name}” is damaged.`) || (mended.includes("repair-pdf") ? { say: `“${name}” still does not open after the repair. Get the file again if you can.` } : null);
  if (e.kind === "other") {
    const k = e.really in CONV ? e.really : "pic", type = { jpg: "image/jpeg", png: "image/png", gif: "image/gif", webp: "image/webp" }[e.really] || "";
    return takes && !takes({ name: "x.pdf", type: "application/pdf" }) ? null : go(CONV[k], "Turn it into a PDF", msg, [new File([raw], raw.name.replace(/\.pdf$/i, "") + "." + e.really, { type })]);
  }
  if (e.kind) return null;
  // The message names a setting of this very tool that solves it.
  const [, want, to] = own ? msg.match(/(?:Choose|Set|choose) “([^”]+)”(?: to ([A-Z]\w+))?/) || [] : [];
  for (const o of want ? opts : []) if (o.type === "select") { const v = (to ? o.label === want && o.options.find((x) => x[1] === to) : o.options.find((x) => x[1] === want || x[1].startsWith(want + ","))); if (v && val[o.id] !== v[0]) return { say: msg, label: to ? "Read the scan" : `Use “${want}”`, set: [o.id, v[0]] }; }
  if (own && /looks like a scan|scans need OCR/i.test(msg)) return file?.bytes && (await isScan(file)) ? go("ocr-pdf", "Read its words", `“${name}” is a scan, so its words cannot be used yet.`) : null;
  if (own && /has no bookmarks/.test(msg)) return go("pdf-bookmarks", "Add bookmarks", "This PDF has no bookmarks.");
  if (own && /^No pictures were found/.test(msg)) return go("pdf-to-png", "Turn its pages into pictures", msg);
  if (own || !file?.pages) return null;
  if (BROKEN.test(msg) || /InvalidPDF|FormatError|XRef/.test(e?.name)) return go("repair-pdf", "Try to repair it", `“${name}” has damage inside, so this tool could not finish.`);
  if (FULL.test(msg) && file.pages > 1) return go("split-pdf", "Split it into parts", "This device ran out of memory. A part of the file may still work.");
  return null;
}
