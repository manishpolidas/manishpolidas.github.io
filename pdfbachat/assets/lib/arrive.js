// Files that come from outside the page: opened from the computer ("Open with") or shared from another app. What the start page can use, what the browser is told, and how a share is taken in.
// Plain functions without a page. home.js and opened.js use them, build.mjs writes the manifest from them, and copies this file into sw.js. So: no import here, and "export" only at the start of a line. Checked by _src/test-share.mjs.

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

/* ---------- The share menu ---------- */
export const SHARE = "share/", TEN = 6e5, MOST = 1e8, WAITING = 5;
/** The part of the manifest for the share menu. sw.js adds it when it hands out the manifest, so a browser learns of it only from a worker that takes the files itself. Text files are not in it: this site would then be offered for every link and message too. */
export const shareTarget = (B) => ({ action: B + SHARE, method: "POST", enctype: "multipart/form-data", params: { files: [{ name: "files", accept: [...Object.entries(OPENS).filter(([t]) => t !== "text/plain").flatMap(([t, l]) => [t, ...l]), "application/x-zip-compressed", "text/comma-separated-values"] }] } });
/** A name as it is shown and saved: no folders, no signs that turn or hide the words, not endless. A name without an ending gets one from the kind of file. */
export function nameOf(name, type) {
  let n = String(name || "").split(/[\\/]/).pop().replace(/[\u0000-\u001f\u007f-\u009f\u200e\u200f\u202a-\u202e\u2066-\u2069]/g, "").trim(); if (/^\.*$/.test(n)) n = "shared file"; const end = endOf(type), has = /\.([^.]{1,10})$/.exec(n);
  if (end && !(has && (Object.hasOwn(EXT, has[1].toLowerCase()) || /^[a-z]{2,5}$/i.test(has[1])))) n += end; const l = [...n]; return l.length > 150 ? l.slice(0, 110).join("") + "…" + l.slice(-38).join("") : n;
}
/** May this request put files here? "" is yes. A share of the phone or computer comes from no page at all. A form on another site shows its address, unless it hides it: then nothing in here can tell, and the start page asks (see fromApp in opened.js). Browsers keep Sec-Fetch-Site from a worker today. Should one show it, it counts. */
export function stranger(r) {
  const h = (k) => r.headers?.get?.(k) || "", from = r.referrer || ""; if (r.mode && r.mode !== "navigate") return "mode"; if (r.destination && r.destination !== "document") return "frame"; // hidden in a page
  if (/^https?:/i.test(from)) return "page"; if (/^(cross-site|same-site|same-origin)$/.test(h("sec-fetch-site"))) return "page"; if (/^https?:/i.test(h("origin"))) return "page"; return "";
}
/** The body as one piece. It stops as soon as there is more than fits, so a huge share does not fill the memory. */
async function whole(r, most) {
  const n = +(r.headers?.get?.("content-length") || 0); if (n > most) throw "big"; if (!r.body) { const b = await r.blob(); if (b.size > most) throw "big"; return b; }
  const l = [], rd = r.body.getReader(); let sum = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; sum += value.byteLength; if (sum > most) { rd.cancel().catch(() => {}); throw "big"; } l.push(value); } return new Blob(l);
}
/** Takes one share in. store: {room(bytes) -> is there space, put(key, record), old(key) -> deletes what waited too long}. -> what stands behind the address of the start page. It never fails, and never sends anything. */
export async function take(r, store, now = Date.now(), id = Math.random().toString(36).slice(2, 12)) {
  const to = (x) => "?shared=" + x;
  try {
    if (stranger(r)) return to("site"); const type = r.headers.get("content-type") || ""; if (!/^multipart\/form-data/i.test(type)) return to("none");
    const body = await whole(r, MOST + 1e6), form = await new Response(body, { headers: { "content-type": type } }).formData(), files = [], odd = [], empty = []; let sum = 0;
    for (const [, f] of form) { if (typeof f === "string" || (!f.name && !f.size)) continue; const name = nameOf(f.name, f.type); if (!f.size) empty.push(name); else if (kind({ name, type: f.type }) === "other") odd.push(name); else { sum += f.size; files.push({ name, blob: f }); } }
    if (!files.length && !odd.length && !empty.length) return to("none"); if (sum > MOST) return to("big");
    await store.old(now).catch(() => {}); if (files.length && !(await store.room(sum * 3))) return to("full"); // once here, once on the desk, once on the way to a tool
    await store.put(`share:${now}:${id}`, { at: now, files, odd: odd.slice(0, 20), empty: empty.slice(0, 20) }); return to(`${now}-${id}`);
  } catch (e) { return to(e === "big" ? "big" : e?.name === "QuotaExceededError" ? "full" : "fail"); }
}
/** Which of the waiting shares go: those over ten minutes old, and the oldest when there are too many. more: how many are about to come. */
export const over = (keys, now, more = 1) => { const l = keys.filter((k) => /^share:\d+:/.test(k)).sort((a, b) => a.split(":")[1] - b.split(":")[1]), at = (k) => +k.split(":")[1], old = l.filter((k) => now - at(k) >= TEN || at(k) > now + 6e4), rest = l.filter((k) => !old.includes(k)); return [...old, ...rest.slice(0, Math.max(0, rest.length - WAITING + more))]; };
/** "?shared=…" read back: {key} or {say}, what to tell. null when there is nothing. */
export function came(search) {
  const v = new URLSearchParams(search).get("shared"); if (v == null) return null; const m = /^(\d{13})-([a-z0-9]{1,12})$/.exec(v); if (m) return { key: `share:${m[1]}:${m[2]}` };
  return { say: Object.hasOwn(SAY, v) ? SAY[v] : SAY.fail };
}
export const SAY = {
  none: "No file came with that. If it was a link or a text, save the file on this device first, then press Open.",
  big: "That is too much for the share menu: it takes up to 100 MB at once. Nothing was kept. Share fewer files, or press Open and choose them here.",
  full: "This browser has no room left for the shared files. Nothing was kept. Press Open and choose them here instead.",
  fail: "The shared files could not be read or kept. Press Open and choose them here instead.",
  site: "Another web page tried to put files here. They were not taken, and nothing was kept.",
  gone: "The shared files are no longer here. They wait for ten minutes at most. Share them once more.",
};
