// Files opened from the computer with the installed site ("Open with"): what the start page can use, and what the browser is told.
// Plain functions without a page. home.js and opened.js use them, build.mjs writes the manifest from them. Checked by _src/test-opens.mjs.

/* ---------- Kinds of files ---------- */
/** What the start page knows by the ending of a name. */
export const EXT = { zip: "zip", pdf: "pdf", jpg: "pic", jpeg: "pic", jfif: "pic", png: "pic", webp: "pic", gif: "pic", bmp: "pic", svg: "pic", heic: "pic", heif: "pic", avif: "pic", tif: "tiff", tiff: "tiff", docx: "word", xlsx: "excel", pptx: "slides", csv: "csv", tsv: "csv", html: "html", htm: "html", md: "md", txt: "txt", epub: "epub", mp3: "sound", m4a: "sound", wav: "sound", ogg: "sound", webm: "sound" };
const OFFICE = "application/vnd.openxmlformats-officedocument.";
/** Told to the computer for "Open with". Only what a tool here really opens in the browsers that can do this. Not here: HEIC (only Safari can read it, and Safari has no "Open with"), the old doc, xls and ppt (no tool reads them well), and webm (nearly always a film). */
export const OPENS = { "application/pdf": [".pdf"], "image/jpeg": [".jpg", ".jpeg", ".jfif"], "image/png": [".png"], "image/webp": [".webp"], "image/gif": [".gif"], "image/bmp": [".bmp"], "image/avif": [".avif"], "image/svg+xml": [".svg"], "image/tiff": [".tif", ".tiff"], [OFFICE + "wordprocessingml.document"]: [".docx"], [OFFICE + "spreadsheetml.sheet"]: [".xlsx"], [OFFICE + "presentationml.presentation"]: [".pptx"], "application/zip": [".zip"], "application/epub+zip": [".epub"], "text/csv": [".csv"], "text/tab-separated-values": [".tsv"], "text/html": [".html", ".htm"], "text/markdown": [".md"], "text/plain": [".txt"], "audio/mpeg": [".mp3"], "audio/mp4": [".m4a"], "audio/wav": [".wav"], "audio/ogg": [".ogg"] };
/** Other names that phones and computers use for the same kinds. */
const ALSO = { "image/jpg": ".jpg", "image/pjpeg": ".jpg", "image/x-ms-bmp": ".bmp", "application/x-pdf": ".pdf", "application/x-zip-compressed": ".zip", "application/x-zip": ".zip", "text/comma-separated-values": ".csv", "text/x-markdown": ".md", "audio/mp3": ".mp3", "audio/x-m4a": ".m4a", "audio/aac": ".m4a", "audio/x-wav": ".wav", "audio/wave": ".wav", "audio/vnd.wave": ".wav", "image/heic": ".heic", "image/heif": ".heif" };
const endOf = (type) => { const t = String(type || "").split(";")[0].trim().toLowerCase(); return OPENS[t]?.[0] || ALSO[t] || ""; };
/** The kind of a file: by its ending, then by what the browser says about it. */
export function kind(f) {
  const end = f.name.includes(".") ? f.name.split(".").pop().toLowerCase() : "", t = f.type || ""; if (Object.hasOwn(EXT, end)) return EXT[end]; const by = endOf(t).slice(1);
  return by ? EXT[by] : t.startsWith("image/") ? "pic" : t.startsWith("audio/") ? "sound" : "other";
}

/** A name without signs that cannot be seen or that turn the words around, such as one that makes "exe.pdf" out of "fdp.exe". The two joiners stay: Hindi, Persian and many emoji need them. */
export const plain = (name) => (String(name).toWellFormed?.() ?? String(name)).replace(/(?![\u200c\u200d])[\p{Cc}\p{Cf}\u2028\u2029]/gu, "").trim() || "file";
