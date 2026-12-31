// The line "Next:" under a result: what people do next with the file, by the tool that made it. ui.js loads this with the first result.
// Every tool stands in NEXT or, with its reason, in NONE. _src/test-next.mjs fails when one is forgotten or a step leads nowhere.
import { el, plural, shape } from "./core.js";

/** key: [tool, words, what that tool takes]. pdf and img: one file. pdfs and imgs: one or more. txt: one text file. sheet: one Excel or CSV file. any: whatever it is, also a locked PDF. */
export const STEP = {
  check: ["check-before-sending", "Check before you send", "pdf"], small: ["compress-pdf", "Compress", "pdfs"], sign: ["sign-pdf", "Sign", "pdf"], lock: ["protect-pdf", "Protect", "pdfs"], who: ["watermark-pdf", "Write who the copy is for", "pdfs imgs"], jpg: ["pdf-to-jpg", "To JPG", "pdfs"], word: ["pdf-to-word", "To Word", "pdfs"],
  num: ["page-numbers", "Add page numbers", "pdfs"], read: ["ocr-pdf", "Make it searchable", "pdfs"], find: ["search-pdfs", "Search in it", "pdfs"], look: ["view-pdf", "Open and read", "pdf"], print: ["view-pdf", "Open and print", "pdf"], shop: ["print-shop", "Count sheets and print cost", "pdfs"], nup: ["n-up-pdf", "Several pages on one sheet", "pdfs"], marks: ["pdf-bookmarks", "Bookmarks", "pdf"],
  fill: ["fill-pdf-form", "Fill it in", "pdf"], edit: ["edit-pdf", "Edit", "pdf"], hid: ["redaction-checker", "Test the black boxes", "pdf"], clean: ["sanitize-pdf", "Remove hidden data", "pdfs"], flat: ["flatten-pdf", "Flatten", "pdfs"], join: ["merge-pdf", "Merge", "pdfs imgs"], names: ["rename-files", "Give them better names", "pdfs imgs"], send: ["p2p-share", "Send it directly", "any"],
  pdf: ["image-to-pdf", "Make a PDF", "imgs"], less: ["compress-image", "Make smaller", "imgs"], form: ["photo-fitter", "Fit to a form", "img"], face: ["hide-in-photo", "Hide a face or number", "imgs"], crop: ["crop-picture", "Crop", "imgs"], arrow: ["arrows-on-pictures", "Arrows and labels", "img"], copies: ["photo-sheet", "Print copies of it", "img"], claim: ["expense-claim", "Make an expense claim", "pdfs imgs"],
  write: ["create-pdf", "Correct the words and make a PDF", "txt"], total: ["statement-total", "Find lines and add them up", "sheet"],
};
/** Tools without the line, and why. */
export const NONE = Object.fromEntries([
  ["The page only shows something, or its answer leads on by itself", "my-details view-pdf read-pdf-aloud compare-pdf quick-facts redaction-checker pdf-privacy-scanner right-person signature-details pdf-fingerprint pdf-size-analyzer pdf-word-count summarize-pdf chat-with-pdf flashcards-from-pdf translate-pdf"],
  ["It is finished here: what comes next is outside this site", "rename-files open-zip upload-pack application-papers timed-practice whiteboard clear-browser move-device p2p-share my-papers"],
  ["Made to go on in another program, and turning it back into a PDF helps nobody", "pdf-to-word pdf-to-powerpoint pdf-to-text pdf-to-tiff pdf-to-html pdf-to-markdown pdf-to-json pdf-to-epub"],
  ["It has its own button for the one thing that follows", "large-print upi-card signature-cleaner"],
].flatMap(([why, l]) => l.split(" ").map((id) => [id, why])));

const PLAIN = { pdf: "check small sign lock", pdfs: "join small lock names", img: "pdf less form", imgs: "pdf less", other: "" };
/** Tool: {pdf, pdfs, img, imgs, other: steps for one PDF, several, one picture, several, or files of another kind; only: which of the results go along}. A kind that is not named gets PLAIN. */
export const NEXT = {}; const add = (ids, x) => { for (const id of ids.split(" ")) NEXT[id] = { ...Object.fromEntries(Object.entries(PLAIN).map(([k, l]) => [k, l.split(" ").filter((s) => STEP[s]?.[0] !== id).join(" ")])), ...(typeof x === "string" ? { pdf: x } : x) }; };
/* Pages */
add("merge-pdf mix-pdf", "check num marks small"); add("organize-pdf delete-pages repeated-pages missing-pages remove-blank-pages reverse-pdf", "check num small sign"); add("rotate-pdf crop-pdf pdf-metadata", "check small sign lock");
add("split-pdf extract-pages", { pdf: "check small sign lock", pdfs: "names small lock" }); add("split-pdf-in-half", "num check small"); add("page-numbers header-footer", "check small sign print"); add("flip-pdf", "print small"); add("pdf-bookmarks", "check num small"); add("search-pdfs", "check num small lock");
/* Writing */
add("fill-pdf-form", "sign check flat small"); add("edit-pdf annotate-pdf", "check sign flat small"); add("sign-pdf", "check lock small jpg"); add("create-pdf", "check sign small lock"); add("create-pdf-form", "fill check small"); add("watermark-pdf", "check small jpg lock"); add("qr-on-pdf", "print check small"); add("flatten-pdf", "check small lock");
/* Smaller, better, readable */
add("compress-pdf", "check sign lock send"); add("ocr-pdf", { pdf: "find word small check", pdfs: "find join small" }); add("straighten-pdf", "check small word"); add("repair-pdf", "check edit small word"); add("unlock-pdf", { pdf: "edit word print small", pdfs: "join small" }); add("broken-letters", "find word check small"); add("dark-mode-pdf", "look small");
/* Into PDF */
add("image-to-pdf", "check read small sign"); add("scan-to-pdf", { pdf: "check read small sign", img: "claim pdf less", imgs: "claim pdf less" }); add("word-to-pdf", "check sign small lock"); add("excel-to-pdf html-to-pdf markdown-to-pdf text-to-pdf csv-to-pdf", "check num small print"); add("powerpoint-to-pdf", "check nup small print"); add("epub-to-pdf", "look nup small"); add("handwriting-to-pdf", "check edit small"); add("both-sides", "print who small lock");
/* Out of PDF */
add("pdf-to-jpg pdf-to-png pdf-to-webp", { img: "less arrow face crop", imgs: "less face" }); add("pdf-to-long-image", { img: "less crop face" }); add("extract-images", { img: "less crop face pdf", imgs: "less crop face pdf" }); add("pdf-to-excel pdf-to-csv", { other: "total" });
/* Pictures */
add("photo-fitter", { img: "copies pdf" }); NEXT["photo-fitter signature"] = { ...PLAIN, img: "pdf" }; add("compress-image", { img: "form pdf" }); add("convert-image crop-picture thumbmark-generator", { img: "less form pdf", imgs: "less pdf" }); add("arrows-on-pictures", { img: "less face pdf" }); add("join-screenshots", { img: "face less pdf", imgs: "face less pdf" }); add("hide-in-photo", { img: "less crop pdf" }); add("photo-date-place", { img: "face less crop", imgs: "face less crop" }); add("words-from-picture", { other: "write" });
/* Private */
add("check-before-sending", "send small lock sign"); add("protect-pdf", { pdf: "send", pdfs: "send" }); add("redact-pdf", "hid check clean small"); add("sanitize-pdf", "check small lock"); add("where-links-lead", "check small"); add("number-cover", { pdf: "who print small", img: "who less pdf form" });
/* Print */
add("print-shop", "print send small"); add("n-up-pdf booklet-pdf binding-margin grayscale-pdf resize-pdf poster-pdf visiting-cards price-list certificates slide-notes photo-sheet", { pdf: "print shop small", pdfs: "shop small" }); add("split-colour-pages", { pdf: "print shop", pdfs: "shop" }); add("address-labels price-labels practice-paper medicine-chart emergency-card household-papers", { pdf: "print shop" });
/* Office */
add("pdf-to-zip", { other: "send" }); add("collect-comments", { pdf: "print small" }); add("workflow", {}); add("form-letters", { pdf: "print small lock" }); add("copy-per-name", { pdf: "print shop small", pdfs: "small lock", other: "send" }); add("overlay-pdf", "check sign small lock"); add("bates-numbering exhibit-covers", { pdf: "check small marks print", pdfs: "small join lock" }); add("transcribe-audio", { other: "write", only: /\.txt$/i });
/* Shop */
add("receipt-book pos-billing dues-book gst-invoice", { pdf: "print small lock", pdfs: "small lock" }); add("expense-claim", { pdf: "check small print", only: /\.pdf$/i }); add("statement-total", { pdf: "print" }); add("join-statements", { pdf: "check small lock", pdfs: "small lock" }); add("gst-filing-prep", { pdf: "check sign small", pdfs: "small" });
/* Study and home */
add("highlights-to-notes", "print small"); add("front-page", "print check small"); add("question-paper answer-sheet", { pdf: "print shop small", pdfs: "shop" }); add("text-to-handwriting pdf-to-handwriting", "print small"); add("resume-builder", { pdf: "check small print", only: /\.pdf$/i }); add("biodata", { pdf: "check print lock", only: /\.pdf$/i }); add("medical-file travel-folder", { pdf: "print small lock", pdfs: "small lock" });

/** Papers whose first step is the purpose itself. A reason, such as a large file, comes after it. */
const FIRST = /^(print|shop|fill|hid|find|sign|look|who|edit)$/;
/** Tools that hand on the pages of a PDF or a scan, so its words may still have to be read. Not after signing, hiding or printing, and not for photos made into a PDF, which often have no words. */
const READS = /^((merge|mix|organize|crop|reverse|compress|straighten|unlock|repair|sanitize|scan-to|watermark|edit|annotate|overlay|qr-on)-pdf|(extract|delete)-pages|rotate-pdf|remove-blank-pages|split-pdf(-in-half)?|page-numbers|header-footer|bates-numbering|pdf-(metadata|bookmarks))$/;
/** "over your 2 MB limit", when a file is over every limit that was saved for its kind: lib/limits.js, and the lists of Upload pack. Limits there are mostly for photos, so a PDF is held only to those from 1 MB without a picture size. */
function overLimit(outs, pdf) {
  const get = (k) => { try { const v = JSON.parse(localStorage.getItem(k) || "[]"); return Array.isArray(v) ? v.filter(Boolean) : []; } catch { return []; } };
  const kb = [...get("pb-limits").filter((x) => !pdf || (!x.w && !x.h && x.max >= 1000)).map((x) => +x.max), ...get("pb-packs").flatMap((p) => (Array.isArray(p.lines) ? p.lines : [])).filter((r) => r && (r.type === "pdf") === pdf).map((r) => String(r.size ?? "").replace(/,(?=\d{3}(\D|$)|\d\d,)/g, "") * (r.unit === "MB" ? 1000 : 1))].filter((v) => v > 0), top = Math.max(...kb);
  const n = kb.length && outs.filter((x) => x.blob.size > (top < 1000 ? top * 1024 : top * 1048.576)).length, say = (v) => v.toLocaleString("en-IN", { maximumFractionDigits: 2 }); // over it whichever way a form counts
  return n ? `${n < outs.length ? n + " " : ""}over your ${top < 1000 ? say(top) + " KB" : say(top / 1000) + " MB"} limit` : "";
}
const isPdf = (x) => x.blob.type === "application/pdf", isPic = (x) => /^image\/(jpeg|png|webp)$/.test(x.blob.type);
/** Does a step take these files? */
function fits(key, kind, outs) {
  const t = STEP[key][2].split(" "), one = outs.length === 1; if (t.includes("any")) return true; if (kind === "other") return one && ((t.includes("txt") && /\.txt$/i.test(outs[0].name)) || (t.includes("sheet") && /\.(xlsx|csv)$/i.test(outs[0].name)));
  const k = kind.slice(0, 3); return t.includes(k + "s") || (one && t.includes(k)); // pdf, pdfs, img, imgs
}
/** What stands on the line: {outs: the files that go along, steps: [[tool, words, why]]}. What a PDF holds is known from core.js since it was saved; when it is not, nothing is said about it. */
export function nextFor(id, all) {
  const row = NEXT[id], outs = row?.only ? all.filter((x) => row.only.test(x.name)) : all, none = { outs, steps: [] }; if (!row || !outs.length) return none;
  const one = outs.length === 1, k = outs.every(isPdf) ? "pdf" : outs.every(isPic) ? "img" : "", kind = k ? k + (one ? "" : "s") : "other"; if (k === "img" && outs.length > 60) return none;
  const shut = k === "pdf" && outs.some((x) => shape.get(x.blob)?.locked), why = {}; let l = row[kind].split(" ").filter(Boolean);
  if (k === "img") { const o = overLimit(outs, false); if (o) why.less = o; }
  if (k === "pdf" && !shut) {
    const total = outs.reduce((a, x) => a + x.blob.size, 0), { n, gain, scans, plain } = (one && shape.get(outs[0].blob)) || {}, pics = /^(watermark|edit|annotate|qr-on|overlay)-pdf$|^(page-numbers|header-footer|bates-numbering)$/.test(id) ? plain : scans, big = one && total > 1e7, over = overLimit(outs, true);
    if (READS.test(id) && pics * 2 >= n) why.read = n === 1 ? "the page is a picture" : pics === n ? "the pages are pictures" : `${plural(pics, "page")} ${pics === 1 ? "is a picture" : "are pictures"}`;
    if (over || (big && gain > total / 4)) why.small = over || "large for an email"; else if (big && l.includes("small")) l = [...l.filter((x) => x !== "small").slice(0, 3), "small"]; // mostly text and fonts: Compress comes last
  }
  l = FIRST.test(l[0]) ? [l[0], ...Object.keys(why), ...l.slice(1)] : [...Object.keys(why), ...l];
  return { outs, steps: [...new Set(l)].filter((x) => (!shut || STEP[x][2] === "any") && STEP[x][0] !== id && fits(x, kind, outs)).slice(0, 4).map((x) => [...STEP[x].slice(0, 2), why[x]]) };
}
/** Fills p.next, or takes it away when nothing follows. go(tool, files, button) hands them over. get: the files as they are when the button is pressed. */
export function line(p, id, all, go, get) {
  const { outs, steps } = nextFor(id, all); if (!steps.length) return p.remove();
  p.replaceChildren(el("b", {}, "Next: "), ...steps.map(([t, n, why]) => el("button.lnk" + (why ? ".nx-why" : ""), { type: "button", onclick: (e) => go(t, get ? get() : outs, e.currentTarget) }, ...(why ? [el("u", {}, n), el("span", {}, ` (${why})`)] : [n])))); p.hidden = false;
}
