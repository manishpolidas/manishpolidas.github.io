// The ready recipes of the Workflow page, made by PDFBachat. Only data: gallery.js shows them. _src/test-recipes.mjs checks that each step and value exists.
// One recipe: [name, what it is for, steps, more words for the search]. One step: [tool, choices, condition, what it does here in words]. A word written into a step has to be in OURS of recipe.js, or it would be missing in a link.
const MB = (n) => ({ mode: "target", size: n, unit: "MB" });
export const GROUPS = [
  ["Forms and uploads", [
    ["One file under 1 MB", "For a form that takes a single file with a size limit.", [["merge"], ["compress-pdf", MB(1), null, "to 1 MB or less"]], "upload join limit portal application"],
    ["Each file under 200 KB", "For a form with a small limit on every file.", [["compress-pdf", { mode: "target", size: 200, unit: "KB" }, null, "to 200 KB or less, pages become pictures if needed"]], "upload limit portal kilobytes reduce"],
    ["Papers for an online form", "Certificates, letters and photos of papers, together as one A4 file.", [["merge"], ["resize-pdf", { size: "A4" }, null, "every page to A4"], ["compress-pdf", MB(2), null, "to 2 MB or less"]], "upload application job college visa documents join"],
    ["Filled form, ready to hand in", "The answers become part of the page and cannot be changed in the boxes.", [["flatten-pdf", { what: "forms" }, null, "form boxes"], ["compress-pdf"]], "fields fixed flatten submit"],
    ["Only the large files", "For a mixed pile: files over 5 MB get smaller, the rest stays as it is.", [["compress-pdf", {}, { if: "larger", n: 5, unit: "MB" }]], "reduce big folder"],
  ]],
  ["Scans and photos", [
    ["Clean up a scan", "Takes out empty pages and makes the text searchable.", [["remove-blank-pages"], ["ocr-pdf"], ["compress-pdf"]], "searchable small ocr"],
    ["Photos of papers in one PDF", "For pictures taken with a phone: one A4 page for each.", [["merge"], ["resize-pdf", { size: "A4" }, null, "every page to A4"], ["compress-pdf"]], "pictures images jpg camera join"],
    ["Stack of letters, cut apart", "For many letters scanned in one go, with an empty sheet between them.", [["split-pdf", { mode: "blank" }, null, "at the empty sheets"], ["ocr-pdf"], ["name", { start: "date", main: "line", form: "iso" }, null, "date and first line"]], "split separate batch scanner"],
    ["Scan to Word", "Reads the pages, then makes a Word file you can edit.", [["ocr-pdf"], ["pdf-to-word"]], "docx edit ocr"],
  ]],
  ["Bills and office work", [
    ["Invoices named by date", "Each file is named by the date and the first line in it, so a folder sorts itself.", [["ocr-pdf", {}, { if: "scan" }], ["name", { start: "date", main: "line", form: "iso" }, null, "such as 2026-03-31 and the first line"]], "bills receipts rename sort"],
    ["Bills of one month", "All of them in one numbered file, for your records or your accountant.", [["merge"], ["page-numbers", { fmt: "{n} / {N}" }, null, "1 / 9 at the bottom"], ["compress-pdf"]], "invoices receipts expenses tax join"],
    ["Tables to one Excel file", "For statements and lists: a sheet for each page with a table.", [["merge"], ["pdf-to-excel"]], "spreadsheet xlsx bank statement"],
    ["One file for each page", "For payslips or certificates that came as one PDF. Each is named by its first line.", [["split-pdf", { mode: "every" }, null, "every page"], ["name", { start: "none", main: "line" }, null, "first line"]], "split separate payslip salary certificate"],
    ["Report to pass round", "The name of the file and the date at the top, page numbers at the bottom.", [["header-footer", { tc: "", tl: "{file}", tr: "{date}", bl: "", br: "{page} of {pages}", line: true }, null, "with a thin line"], ["compress-pdf"]], "header footer meeting minutes"],
    ["Court bundle", "One file with page numbers, without hidden details.", [["merge"], ["page-numbers"], ["sanitize-pdf"]], "legal case lawyer evidence exhibits join"],
  ]],
  ["Send and protect", [
    ["Ready to email", "Hidden details go out, and the file gets smaller.", [["sanitize-pdf"], ["compress-pdf"]], "mail attachment metadata"],
    ["Draft, marked and locked", "DRAFT across every page, and a password to open it.", [["watermark-pdf", { text: "DRAFT" }, null, "DRAFT"], ["protect-pdf"]], "watermark password review"],
    ["Marked and locked copy", "CONFIDENTIAL across every page, smaller, and a password to open it.", [["watermark-pdf", {}, null, "CONFIDENTIAL"], ["compress-pdf"], ["protect-pdf"]], "watermark password secret"],
    ["Copy for one person", "Says on every page who the copy is for, and why.", [["watermark-pdf", { kind: "who" }, null, "name, reason and date"], ["compress-pdf"]], "id identity passport bank landlord watermark"],
    ["Final copy", "Comments and boxes become part of the page, hidden details go out, then it is locked.", [["flatten-pdf"], ["sanitize-pdf"], ["protect-pdf"]], "password finished contract"],
    ["Pages as pictures", "The text can no longer be selected or changed as text.", [["flatten-pdf", { what: "pictures" }, null, "each page becomes a picture"], ["sanitize-pdf"]], "flatten copy protect image"],
  ]],
  ["Print and study", [
    ["Print for less", "No empty pages, no colour, two pages on each sheet.", [["merge"], ["remove-blank-pages"], ["grayscale-pdf"], ["n-up-pdf"]], "save ink paper black white"],
    ["Booklet to fold", "Print on both sides, fold, staple in the middle.", [["merge"], ["booklet-pdf", { size: "A4" }, null, "A4 paper"]], "brochure magazine program"],
    ["Handout, four on a sheet", "Slides or notes with a thin line around each page.", [["n-up-pdf", { n: "4", border: true }, null, "4 on each sheet"], ["page-numbers"]], "slides presentation lecture class"],
    ["Course papers in one file", "Searchable, in one file, with page numbers.", [["ocr-pdf", {}, { if: "scan" }], ["merge"], ["page-numbers", { fmt: "Page {n} of {N}" }, null, "Page 1 of 9"]], "study notes school university join"],
    ["Evening reading", "Dark pages with light text, without empty pages.", [["remove-blank-pages"], ["dark-mode-pdf"]], "night dark mode screen"],
  ]],
  ["Keep and find again", [
    ["Archive copy", "Searchable, dated in its name, comments fixed to the page, pictures kept sharp.", [["ocr-pdf", {}, { if: "scan" }], ["name", { start: "date", main: "old", form: "iso" }, null, "date, then the old name"], ["flatten-pdf"], ["compress-pdf", { mode: "light" }, null, "light"]], "store records long term"],
    ["Scans with good names", "Reads each scan, then names it by its date and first line.", [["ocr-pdf"], ["name"]], "rename searchable ocr"],
    ["One number run over all files", "Every page in the pile gets its own number, from file to file.", [["bates-numbering", { digits: 5 }, null, "00001, 00002 and so on"]], "bates legal records stamp"],
    ["Text out of many papers", "A plain text file for each, scans included.", [["pdf-to-text", { mark: true }, null, "with a mark where each page starts"]], "txt extract copy words"],
  ]],
];
