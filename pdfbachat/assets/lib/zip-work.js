// The ZIP that is open: its files, what was changed, undo, and remembering it after a reload. No page parts. Used by zipdesk.js, zip-acts.js and clean.js.
// Untouched files stay inside the ZIP the person gave and are read when needed. Only changed and added files are held, as Blobs.
// Kept for up to an hour after the last use in our own database "pdfbachat-zip", store "keep":
//   <tab>:zip the ZIP, written once. <tab>:b<n> a changed file, written once. <tab>:list what differs from the ZIP, and the steps. <tab>:facts pages and form boxes. <tab>:at last use.
// Each tab has an id (sessionStorage pb-zip-tab) and holds the lock "pb-zip:<id>" while it is open, so two tabs never share a ZIP. pb-zip in localStorage says that something is kept, so other pages need not open the database to know. A password is never written.
import { UserError, trouble, plural, size as inWords } from "./core.js";

const DB = "pdfbachat-zip", STORE = "keep", TAB = "pb-zip-tab", MARK = "pb-zip", LOCK = "pb-zip:", HOUR = 36e5, STEPS = 60, BIG = 4 * 1048576;
export const KEEP_MAX = 5e8; // a larger ZIP is not remembered
const INNER = { size: 1e9, total: 2e9, count: 3000, times: 200, deep: 4 }, TOP = 20000;
const engine = () => import("./own/unzip.js"), rand = () => Array.from(crypto.getRandomValues(new Uint8Array(8)), (b) => b.toString(16).padStart(2, "0")).join("");

/* ---------- Names and kinds ---------- */
const MIME = { pdf: "application/pdf", jpg: "image/jpeg", jpeg: "image/jpeg", jfif: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif", bmp: "image/bmp", svg: "image/svg+xml", heic: "image/heic", heif: "image/heif", avif: "image/avif", tif: "image/tiff", tiff: "image/tiff",
  docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", doc: "application/msword", docm: "application/vnd.ms-word.document.macroEnabled.12", dotx: "application/vnd.openxmlformats-officedocument.wordprocessingml.template", odt: "application/vnd.oasis.opendocument.text", rtf: "application/rtf",
  xlsx: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", xls: "application/vnd.ms-excel", xlsm: "application/vnd.ms-excel.sheet.macroEnabled.12", xltx: "application/vnd.openxmlformats-officedocument.spreadsheetml.template", ods: "application/vnd.oasis.opendocument.spreadsheet", csv: "text/csv", tsv: "text/tab-separated-values",
  pptx: "application/vnd.openxmlformats-officedocument.presentationml.presentation", ppt: "application/vnd.ms-powerpoint", pptm: "application/vnd.ms-powerpoint.presentation.macroEnabled.12", ppsx: "application/vnd.openxmlformats-officedocument.presentationml.slideshow", potx: "application/vnd.openxmlformats-officedocument.presentationml.template", odp: "application/vnd.oasis.opendocument.presentation",
  txt: "text/plain", log: "text/plain", md: "text/markdown", markdown: "text/markdown", html: "text/html", htm: "text/html", zip: "application/zip", mp3: "audio/mpeg", m4a: "audio/mp4", wav: "audio/wav", mp4: "video/mp4", json: "application/json", xml: "application/xml", epub: "application/epub+zip" };
const KIND = Object.fromEntries(Object.entries({ pdf: "pdf", pic: "jpg jpeg jfif png webp gif bmp svg heic heif avif tif tiff", doc: "doc docx docm dotx odt rtf", sheet: "xls xlsx xlsm xltx ods csv tsv", slides: "ppt pptx pptm ppsx potx odp", text: "txt log md markdown html htm", zip: "zip" }).flatMap(([k, l]) => l.split(" ").map((e) => [e, k])));
const split = (n) => { const m = /^(.+)(\.[^.\s/]{1,12})$/.exec(n); return m ? [m[1], m[2]] : [n, ""]; }, endOf = (n) => split(n)[1].slice(1).toLowerCase();
export const kindOf = (name) => KIND[endOf(name)] || "other";
const typeOf = (name) => MIME[endOf(name)] || "application/octet-stream", low = (s) => s.normalize("NFC").toLowerCase(), join = (folder, name) => (folder ? folder + "/" : "") + name;
const CTRL = /[\x00-\x1f\x7f\u202a-\u202e\u2066-\u2069]/g, clean = (n) => n.replace(CTRL, "").replace(/[\\/:*?"<>|]/g, "-").trim().replace(/[. ]+$/, "");
const cleanDir = (d = "") => d.split(/[\\/]+/).map(clean).filter((x) => x && !/^\.+$/.test(x)).join("/"), ups = (dir) => { const a = low(dir).split("/"); return a.map((_, i) => a.slice(0, i + 1).join("/")); };
/** The ending a file should have now. Endings that mean the same are left alone, so "scan.JPEG" stays. */
function ending(was, file) {
  const old = split(was)[1], t = file.type?.split(";")[0], byName = split(file.name || "")[1], byType = Object.keys(MIME).find((e) => MIME[e] === t), pick = byType && kindOf(file.name || "") !== (KIND[byType] || "other") ? "." + byType : byName || (byType ? "." + byType : "");
  return !pick || (typeOf("a" + pick) === typeOf("a" + old) && MIME[pick.slice(1).toLowerCase()]) ? old : pick;
}
const JUNK = /(^|\/)(__MACOSX(\/|$)|\.DS_Store$|\._[^/]*$|Thumbs\.db$|desktop\.ini$)/i;
const words = (n) => " " + split(n)[0].normalize("NFC").replace(/(\p{Ll})(\p{Lu})/gu, "$1 $2").replace(/[^\p{L}\p{M}]+/gu, " ").toLowerCase() + " ";
const FORM = / (forms?|applications?|kyc|enrol?lment|registration|declaration|nomination|noc|फॉर्म|आवेदन) /, BILL = / (bills?|invoices?|receipts?|challans?|estimates?|quotations?|payslips?|बिल|रसीद) /, LETTER = / (letters?|notices?|circulars?|memos?|invitation|patra|पत्र|सूचना) /;

/* ---------- The store ---------- */
const db = () => new Promise((ok, no) => {
  const q = indexedDB.open(DB, 1); let late = false; const t = setTimeout(() => { late = true; no(new Error("storage did not answer")); }, 5000);
  q.onupgradeneeded = () => q.result.createObjectStore(STORE); q.onerror = () => { clearTimeout(t); no(q.error); };
  q.onsuccess = () => { clearTimeout(t); if (late) return q.result.close(); q.result.onversionchange = () => q.result.close(); ok(q.result); };
});
async function tx(mode, fn) { const d = await db(); try { return await new Promise((ok, no) => { const t = d.transaction(STORE, mode), q = fn(t.objectStore(STORE), t); t.oncomplete = () => ok(q?.result); t.onabort = t.onerror = () => no(t.error || new Error("storage is full or blocked")); }); } finally { d.close(); } }
const span = (id) => IDBKeyRange.bound(id + ":", id + ";"), get = (k) => tx("readonly", (s) => s.get(k)), drop = (id) => tx("readwrite", (s) => s.delete(span(id)));
/** Writes only while the list of that tab is still there, so a store that was cleared stays cleared. */
const putIf = (id, k, v) => tx("readwrite", (s) => { s.getKey(id + ":list").onsuccess = (e) => { if (e.target.result) s.put(v, `${id}:${k}`); }; }).catch(() => {});
const note = (where) => (k, v) => { try { const s = globalThis[where]; if (v === undefined) return s[k]; if (v === null) s.removeItem(k); else s[k] = v; return true; } catch { return v === undefined ? undefined : false; } }, ls = note("localStorage"), ss = note("sessionStorage");
/** [[tab id, last use]] of every kept ZIP, newest first. 0 for what has no time. */
async function kept() {
  const at = new Map(); await tx("readonly", (s) => { const q = s.getAllKeys(); q.onsuccess = () => { for (const k of q.result) { const id = String(k).split(":")[0]; if (!at.has(id)) { at.set(id, 0); s.get(id + ":at").onsuccess = (e) => at.set(id, +e.target.result || 0); } } }; return q; });
  return [...at].sort((a, b) => b[1] - a[1]);
}
const fresh = (at) => Date.now() - at < HOUR && at - Date.now() < 6e4, alive = async () => new Set((await navigator.locks.query()).held.map((x) => x.name));

/* ---------- One tab, one owner ---------- */
const me = rand(); let held = null, cur = null;
const free = () => { held?.free(); held = null; };
/** Takes the lock of a tab id. wait: a page that is just being left may hold it for a moment. */
async function own(id, wait = 0) {
  if (held?.id === id) return true; free(); if (!navigator.locks) return false;
  const c = new AbortController(), t = wait && setTimeout(() => c.abort(), wait);
  return new Promise((ok) => navigator.locks.request(LOCK + id, wait ? { signal: c.signal } : { ifAvailable: true }, (l) => { clearTimeout(t); if (!l) return ok(false); return new Promise((r) => { held = { id, free: r }; ok(true); }); }).catch(() => { clearTimeout(t); ok(false); }));
}
/** The id of this tab. A copied tab starts with the id of the first one, which holds the lock, and so gets a new one. */
async function mine(again) { const id = !again && (held?.id || ss(TAB)); if (id && (await own(id, 2500))) return id; const n = rand(); return ss(TAB, n) && (await own(n)) ? n : ""; }
/** Deletes ZIPs that were last used over an hour ago, and with all those of every closed tab. Safe to call from any page. */
export async function tidyZip(all) {
  clearTimeout(tidyZip.t); if (!ls(MARK) || !navigator.locks) return;
  try {
    const l = await kept(), on = await alive(); let left = 0, next = Infinity;
    for (const [id, at] of l) if (on.has(LOCK + id)) left++; else if (all === true || !fresh(at)) await drop(id); else { left++; next = Math.min(next, at + HOUR - Date.now()); }
    if (!left && !cur?.kept) ls(MARK, null); if (next < Infinity) tidyZip.t = setTimeout(tidyZip, next + 500);
  } catch (e) { console.warn(e?.message || e); }
}
/** What "Clear this browser" shows: ZIPs kept, changed files in them, bytes, and the names of the ZIPs. */
export async function countZip() {
  const r = { zips: 0, files: 0, size: 0, names: [] }; if (!ls(MARK) && !(await indexedDB.databases?.())?.some((d) => d.name === DB)) return r;
  await tx("readonly", (s) => { const q = s.openCursor(); q.onsuccess = () => { const c = q.result; if (!c) return; const k = String(c.key).split(":")[1], v = c.value; if (k === "zip") { r.zips++; r.size += v.blob.size; r.names.push(v.name); } else if (v instanceof Blob) { r.files++; r.size += v.size; } c.continue(); }; return q; });
  return r;
}
/** Deletes every kept ZIP, also of other open tabs. Those go on working, but are no longer remembered. */
export async function wipeZip() {
  cur?.forget(); ls(MARK, null); ss(TAB, null); if ((await indexedDB.databases?.())?.every((d) => d.name !== DB)) return;
  await tx("readwrite", (s) => s.clear()); await new Promise((ok) => { const q = indexedDB.deleteDatabase(DB), t = setTimeout(ok, 3000); q.onsuccess = q.onerror = () => { clearTimeout(t); ok(); }; });
}

/* ---------- The work ---------- */
const stuck = (l) => trouble(l.length === 1 ? `${l[0].name} cannot come along: ${l[0].why.toLowerCase()}.` : `${l.length} files cannot come along, because they are locked or damaged.`, "left", { left: l });
// A record never changes, a change makes a new one: {id, rev, folder, name, src, size, date, did, pos, added, gone, lock, bad, after, from, o}. o: how an added file came in.
// src: "z4" the item 4 of the ZIP, "b2" a held Blob, "z4/7" the item 7 of the ZIP that is "z4". Pages and boxes belong to a src, so undo brings the right ones back.
class Work {
  #file; #zips = new Map(); #pw = new Map(); #base = new Map(); #now = new Map(); #steps = []; #blobs = new Map(); #stored = new Set(); #facts = new Map(); #cache = new Map(); #packed = {}; #subs = new Set();
  #n = 0; #rev = 0; #nb = 0; #group = null; #list = null; #told = false; #dirty = false; #running = null; #tab = ""; #open = true; #ft = 0; #beat = 0; #used = false; #junk = [];
  constructor(file, zip, { password, name, id } = {}) {
    this.id = id || rand(); this.name = name || file.name || "Files.zip"; this.zipSize = file.size; this.kept = false; this.at = Date.now(); this.hiddenKept = false;
    this.#file = file; this.#zips.set("", zip); if (password) this.#pw.set("", password);
    for (const r of this.#records(zip.list, "z", "", this.#junk)) { this.#base.set(r.id, r); this.#now.set(r.id, r); } this.#junk.push(...(zip.hidden || []));
  }
  #records(list, src, folder, junk = []) {
    const used = new Set(), out = [];
    list.forEach((it, k) => {
      if (it.dir) return; if (JUNK.test(it.path)) return junk.push(it);
      const p = it.path.split("/"), last = p.pop(), dir = join(folder, p.join("/")).replace(/\/$/, ""), name = this.#unique(dir, last || "File " + (k + 1), null, used); used.add(low(join(dir, name)));
      const id = ++this.#n; out.push({ id, rev: 0, folder: dir, name, src: src + (it.i ?? k), size: it.size, date: it.date, did: [], pos: id, ...(name !== last && last && !it.unread && { was: last, is: name }), ...(it.was && !it.unread && { was: it.was.split("/").pop(), is: name }), ...(it.locked && { lock: 1 }), ...(it.unread && { unread: 1 }), ...(it.ok === false && it.why !== "password" && { bad: it.why || "damaged" }) });
    });
    return out;
  }
  #used4(id) { const s = new Set(); for (const r of this.#now.values()) if (!r.gone && r.id !== id) s.add(low(join(r.folder, r.name))); return s; }
  /** A name that no other file in the folder has: "Bill (2).pdf". Capital letters make no difference, as on Windows and Mac. */
  #unique(folder, name, id, used = this.#used4(id)) { const [b, e] = split(name); let n = name; for (let i = 2; used.has(low(join(folder, n))); i++) n = `${b} (${i})${e}`; return n; }
  #zipKey(r) { const a = r.src.split("/"); return a.length > 1 ? a.slice(0, -1).join("/") : r.src[0] === "z" ? "" : null; }
  #sealed(r) { return !!r.lock && ((!!r.bad && r.bad !== "huge") || !this.#pw.has(this.#zipKey(r))); }
  #show(r) {
    const f = this.#facts.get(r.src) || {}, sealed = this.#sealed(r);
    return { id: r.id, path: join(r.folder, r.name), name: r.name, folder: r.folder, kind: kindOf(r.name), size: r.size, date: r.date, did: [...r.did], added: !!r.added, state: sealed ? "locked" : r.bad || f.torn ? "bad" : f.state || "ok", sealed, pages: f.pages, form: f.form, scan: f.scan, rev: r.rev, unread: !!r.unread, changed: this.#differs(r), v: r.src };
  }
  #differs(r) { const b = this.#base.get(r.id); return b ? b !== r && (!!r.gone || b.src !== r.src || b.name !== r.name || b.folder !== r.folder) : !r.gone; }
  /** The files that are in the ZIP now, in its order. */
  get items() { return (this.#list ||= [...this.#now.values()].filter((r) => !r.gone).sort((a, b) => a.pos - b.pos || a.id - b.id).map((r) => this.#show(r))); }
  get size() { return this.items.reduce((a, f) => a + (f.size || 0), 0); }
  get canUndo() { return !this.#group && this.#steps.length > 0; }
  /** How many files need the password of the ZIP. After a reload it has to be asked again. */
  get locked() { return this.items.filter((f) => f.sealed && !this.#now.get(f.id).bad).length; }
  /** How many files differ from the last ZIP that was made here, or from the one that was opened. false when none. */
  get unsaved() { let n = 0; for (const r of this.#now.values()) if (this.#mark(r) !== (this.#packed[r.id] || 0)) n++; for (const id in this.#packed) if (!this.#now.has(+id)) n++; return n || false; }
  #mark(r) { return this.#differs(r) ? r.rev : 0; }
  /** Saved now: what is there counts as done. */
  set unsaved(v) { if (!v) { this.#packed = this.#marks(); this.#after(); } }
  #marks() { return Object.fromEntries([...this.#now.values()].map((r) => [r.id, this.#mark(r)]).filter((x) => x[1])); }
  /** Paths of system files such as __MACOSX and Thumbs.db that are left out. keepHidden() takes them along. */
  get hidden() { return this.hiddenKept ? [] : this.#junk.filter((x) => !x.locked).map((x) => x.path); }
  /** Files that got a new name when the ZIP was opened, because another one in the folder had theirs: [{was, name}]. */
  get renamed() { return [...this.#now.values()].filter((r) => r.is && !r.gone && r.name === r.is).map((r) => ({ was: r.was, name: r.name })); }
  keepHidden(on = true) { this.hiddenKept = !!on; this.#after(); }
  item(id) { const r = this.#now.get(+id); return r && !r.gone ? this.#show(r) : null; }
  #rec(id) { const r = this.#now.get(+id); if (!r || r.gone) throw new UserError("This file is no longer in the ZIP."); return r; }

  /* reading */
  async #zip(key, signal) {
    if (this.#zips.has(key)) return this.#zips.get(key); const p = this.#read(key, null, signal).then(async (b) => (await engine()).openZip(b, { signal })); this.#zips.set(key, p);
    try { const z = await p; this.#zips.set(key, z); return z; } catch (e) { this.#zips.delete(key); throw e; }
  }
  /** The ZIP on the device may have been moved or deleted since. Then the copy that is kept here is used. */
  async #firm() {
    try { await this.#file.slice(0, 1).arrayBuffer(); } catch {
      const v = this.kept && (await get(this.#tab + ":zip").then(async (v) => (await v.blob.slice(0, 1).arrayBuffer(), v)).catch(() => null)); if (!v) throw new UserError("The ZIP on your device was moved, changed or deleted, so it cannot be read any more. Open it again.");
      this.#zips.set("", await (await engine()).openZip(v.blob)); this.#file = v.blob;
    }
  }
  async #part(src, signal) { const a = src.split("/"), i = +a.pop().replace(/^\D/, ""), key = a.join("/"), zip = await this.#zip(key, signal); return { zip, item: zip.list.find((x, k) => (x.i ?? k) === i), password: this.#pw.get(key) }; }
  async #read(src, progress, signal) {
    if (this.#blobs.has(src)) return this.#blobs.get(src); const c = this.#cache.get(src)?.deref(); if (c) return c; if (!src.includes("/")) await this.#firm();
    const { zip, item, password } = await this.#part(src, signal); let b; try { b = await zip.read(item, { password, signal, progress }); } catch (e) { if (e?.kind === "damaged") { this.#facts.set(src, { ...this.#facts.get(src), torn: true }); this.#tell(); } throw e; }
    if (globalThis.WeakRef) this.#cache.set(src, new WeakRef(b)); return b;
  }
  /** The file as it is now, with its name and the right type. */
  async file(id, { signal, progress } = {}) {
    const r = this.#rec(id); this.#touch(); if (this.#sealed(r)) throw trouble("This file is locked in the ZIP. It needs the password of the ZIP.", "locked");
    const b = await this.#read(r.src, progress, signal); return new File([b], r.name, { type: typeOf(r.name), lastModified: +r.date || Date.now() });
  }
  /** Tries a password on the locked files. It stays in memory only. */
  async unlock(password) { let ok = false; for (const [k, z] of [...this.#zips]) { const zip = await z; if (zip.list.some((x) => x.locked) && (await zip.check(password))) { this.#pw.set(k, password); ok = true; } } if (ok) this.#tell(); return ok; }

  /* changing */
  #commit(what, edits) {
    if (!this.#open) throw new UserError("This ZIP was closed."); if (!edits.length) return; const g = this.#group || { what, was: [], has: new Set() }; g.label ||= what; g.n = (g.n || 0) + 1;
    for (const [id, r] of edits) { if (!g.has.has(id)) { g.has.add(id); g.was.push([id, this.#now.get(id)]); } this.#now.set(id, { ...r, id, rev: ++this.#rev }); }
    if (!this.#group) this.#push(g); this.#after();
  }
  #push({ what, label, was, n, many }) { if (!was.length) return; this.#steps.push({ what: !many || n < 2 ? label || what : `${what || "Changed"}: ${plural(was.length, "file")}`, was }); if (this.#steps.length > STEPS) this.#steps.shift(); }
  #after() { this.#touch(); this.#dirty = true; this.#tell(); this.#flush(); }
  #tell() { this.#list = null; if (this.#told) return; this.#told = true; queueMicrotask(() => { this.#told = false; for (const f of this.#subs) try { f(this); } catch (e) { console.error(e); } }); }
  #hold(blob) { const k = "b" + ++this.#nb; this.#blobs.set(k, blob); return k; }
  /** Everything changed while fn runs is one step to undo. what: its name, such as "Made 4 files smaller". What was changed before an error stays, also as one step. */
  async step(fn, what) { if (this.#group) return fn(this); const g = (this.#group = { what, many: true, was: [], has: new Set() }); try { return await fn(this); } finally { this.#group = null; this.#push(g); if (g.was.length && this.#open) this.#after(); } }
  replace(id, file, what) {
    const r = this.#rec(id), end = ending(r.name, file), name = end === split(r.name)[1] ? r.name : this.#unique(r.folder, split(r.name)[0] + end, r.id), { lock, bad, unread, ...x } = r;
    this.#commit(`${what || "Changed"}: ${r.name}`, [[r.id, { ...x, name, src: this.#hold(file), size: file.size, date: new Date(), did: what ? [...r.did.filter((d) => d !== what), what] : r.did }]]); return r.id;
  }
  /** after: the id of the file it is placed behind. Without a folder it goes to the folder of that file, or to the top. */
  add(files, { folder, what, after } = {}) {
    files = [...files]; const a = this.#now.get(+after), dir = folder === undefined ? (a ? a.folder : this.#root()) : cleanDir(folder), edits = [], used = this.#used4(), all = [...this.#now.values()].map((r) => r.pos), from = a ? a.pos : Math.max(0, ...all), to = a ? Math.min(from + 1, ...all.filter((p) => p > from)) : from + files.length + 1;
    files.forEach((f, i) => { const name = this.#unique(dir, clean(f.name || "") || "File" + ending("", f), null, used), id = ++this.#n; used.add(low(join(dir, name))); const r = { folder: dir, name, src: this.#hold(f), size: f.size, date: new Date(f.lastModified || Date.now()), did: what ? [what] : [], pos: from + ((to - from) * (i + 1)) / (files.length + 1), added: 1, ...(a && { after: a.id }) }; edits.push([id, { ...r, o: r }]); });
    this.#commit(files.length === 1 ? `Added ${edits[0][1].name}` : `Added ${files.length} files`, edits); return edits.map((e) => e[0]);
  }
  remove(ids) { const l = [...new Set([ids].flat().map(Number))].map((i) => this.#now.get(i)).filter((r) => r && !r.gone); this.#commit(l.length === 1 ? `Removed ${l[0].name}` : `Removed ${l.length} files`, l.map((r) => [r.id, { ...r, gone: 1 }])); }
  /** Gives "" when it is done, or the reason why not. The ending stays, typed or not. */
  rename(id, name) {
    const r = this.#rec(id), end = split(r.name)[1]; let b = String(name ?? "").replace(CTRL, "").trim(); if (end && low(b).endsWith(low(end))) b = b.slice(0, -end.length).trim();
    if (!b) return "Type a name."; if (/[\\/]/.test(b)) return `A name cannot have ${b.includes("/") ? "/" : "\\"} in it.`; b = clean(b); if (!b) return "Type a name with letters or numbers.";
    if (new TextEncoder().encode(b + end).length > 240) return "This name is too long."; if (/^(con|prn|aux|nul|com\d|lpt\d)$/i.test(b)) return "Windows does not allow this name.";
    const n = b + end; if (n === r.name) return ""; if (this.#unique(r.folder, n, r.id) !== n) return "There is already a file with this name here.";
    this.#commit(`Renamed ${r.name}`, [[r.id, { ...r, name: n }]]); return "";
  }
  /** New names for many at once, one step to undo. list: [[id, name with its ending]]. A name that another file has gets a number. */
  renameAll(list) {
    const mine = new Set(list.map(([id]) => +id)), used = new Set([...this.#now.values()].filter((r) => !r.gone && !mine.has(r.id)).map((r) => low(join(r.folder, r.name)))), edits = [];
    for (const [id, name] of list) { const r = this.#rec(id), [b, end] = split(clean(name)); let n = b + end; for (let k = 2; used.has(low(join(r.folder, n))); k++) n = `${b} (${k})${end}`; used.add(low(join(r.folder, n))); if (n !== r.name) edits.push([r.id, { ...r, name: n }]); }
    this.#commit(`Renamed ${plural(edits.length, "file")}`, edits);
  }
  /** Back to how the file was in the ZIP, or how it came in when it was added. Also puts back a removed file. */
  original(id) { const r = this.#now.get(+id), b = this.#base.get(+id) || r?.o; if (!r || !(r.gone || r.src !== b.src || r.name !== b.name || r.did.length)) return; this.#commit(`Back to the original: ${b.name}`, [[r.id, { ...b, ...(r.o && { o: r.o }), name: this.#unique(b.folder, b.name, r.id) }]]); }
  /** Puts a removed file back as it was when it was removed. */
  putBack(id) { const r = this.#now.get(+id); if (!r?.gone) return; const { gone, ...x } = r; this.#commit(`Put back ${r.name}`, [[r.id, { ...x, name: this.#unique(r.folder, r.name, r.id) }]]); }
  /** Takes back the last step and says what it was. */
  undo() { if (!this.canUndo) return ""; const s = this.#steps.pop(); for (const [id, r] of s.was) r ? this.#now.set(id, r) : this.#now.delete(id); this.#after(); return s.what; }
  changes() {
    return [...this.#now.values()].filter((r) => this.#differs(r)).sort((a, b) => a.pos - b.pos || a.id - b.id).map((r) => { const b = this.#base.get(r.id) || r.o; return { id: r.id, name: r.name, folder: r.folder, was: b.name !== r.name ? b.name : "", what: [...r.did], added: !!r.added, removed: !!r.gone, ...(r.from && { from: r.from }) }; });
  }
  /** What was found out by opening the file. v: item.v from when the look began. A late answer about an older version is not mixed up with the new one. */
  set(id, { v, ...f }) {
    const r = this.#now.get(+id); if (!r) return; const src = v || r.src, was = this.#facts.get(src) || {}, now = { ...was }; for (const k of ["pages", "form", "scan", "state"]) if (f[k] !== undefined) now[k] = f[k];
    if (["pages", "form", "scan", "state"].every((k) => was[k] === now[k])) return; this.#facts.set(src, now); if (r.src === src) this.#tell(); if (this.kept) { clearTimeout(this.#ft); this.#ft = setTimeout(() => this.#saveFacts(), 1500); }
  }

  /* what the page shows */
  #root() { const l = [...this.#base.values()]; if (!l.length) return ""; let a = l[0].folder.split("/"); for (const r of l) { const b = r.folder.split("/"); let i = 0; while (i < a.length && a[i] === b[i]) i++; a = a.slice(0, i); } return a.join("/"); }
  /** The folders of the ZIP. A folder that holds everything is not shown as one. Without folders: by what the files are, as far as their names, kinds and form boxes say. */
  groups() {
    const root = this.#root(), cut = (f) => (root && (f === root || f.startsWith(root + "/")) ? f.slice(root.length + 1) : f), m = new Map(), put = (k, f) => (m.has(k) ? m.get(k).push(f) : m.set(k, [f])), l = this.items, ids = (a) => a.map((f) => f.id);
    if (l.some((f) => cut(f.folder))) { for (const f of l) put(cut(f.folder), f); return [...m].map(([k, a]) => ({ name: k ? k.split("/").join(" / ") : "Loose files", ids: ids(a), folder: a[0].folder })); }
    for (const f of l) { const w = words(f.name), can = !/^(zip|other)$/.test(f.kind); put(f.form > 0 || (can && f.kind !== "pic" && FORM.test(w)) ? "Forms" : can && BILL.test(w) ? "Bills" : f.kind === "pic" ? "Photos" : can && LETTER.test(w) ? "Letters" : "Other", f); }
    const g = ["Forms", "Bills", "Photos", "Letters", "Other"].filter((k) => m.has(k)).map((name) => ({ name, ids: ids(m.get(name)), folder: root })); if (g.length === 1 && g[0].name === "Other") g[0].name = "All files"; return g;
  }
  /** At most three good next steps, only from what is known. A step that was done is not shown again. */
  ideas() {
    const l = this.items.filter((f) => f.state === "ok"), out = [], did = (f, w) => f.did.includes(w), stem = (f) => split(f.name)[0], ids = (a) => a.map((f) => f.id), forms = l.filter((f) => f.kind === "pdf" && f.form > 0 && !did(f, "Filled")), big = l.filter((f) => /^(pdf|pic)$/.test(f.kind) && !/\.(gif|svg|tiff?)$/i.test(f.name) && f.size > BIG && !did(f, "Smaller"));
    if (forms.length) out.push({ title: forms.length > 1 ? `Fill in ${forms.length} forms` : "Fill in the form", sub: (forms.length > 1 ? "Starts with " : "") + stem(forms[0]), icon: "fill", act: "fill", ids: ids(forms) });
    if (big.length) out.push({ title: big.length > 1 ? `Make ${big.length} big files smaller` : "Make it smaller", sub: big.length > 1 ? `${inWords(big.reduce((a, f) => a + f.size, 0))} together` : `${stem(big[0])} is ${inWords(big[0].size)}`, icon: "compress-pdf", act: "small", ids: ids(big) });
    const by = new Map(); for (const f of l) if (f.kind === "pic" && !/\.svg$/i.test(f.name)) by.has(f.folder) ? by.get(f.folder).push(f) : by.set(f.folder, [f]);
    const done = new Set(l.filter((f) => f.kind === "pdf" && f.added).map((f) => this.#now.get(f.id).after)), pics = [...by.values()].filter((a) => a.length > 1 && !a.some((f) => done.has(f.id))).sort((a, b) => b.length - a.length)[0];
    if (pics) out.push({ title: `${pics.length} photos, one PDF`, sub: "The photos stay too", icon: "merge-pdf", act: "photos", ids: ids(pics) });
    const sign = l.filter((f) => f.kind === "pdf" && did(f, "Filled") && !did(f, "Signed")); if (sign.length) out.push({ title: sign.length > 1 ? `Sign ${sign.length} forms` : "Sign the form", sub: sign.length > 1 ? "They are filled in" : `${stem(sign[0])} is filled in`, icon: "sign-pdf", act: "sign", ids: ids(sign) });
    return out.slice(0, 3);
  }

  /** Takes the files out of a ZIP inside this one, into a folder with its name. ZIPs inside that one stay shut. */
  async unpackInner(id, { signal } = {}) {
    const r = this.#rec(id), src = r.src, no = (m) => { this.#zips.delete(src); throw new UserError(m); }; if (this.#sealed(r)) throw trouble("This ZIP is locked in your ZIP. It needs the password.", "locked");
    if (r.size > INNER.size) no("The ZIP inside is too large to open here. Save it and open it on its own."); if (src.split("/").length > INNER.deep) no("This is a ZIP in a ZIP, too many levels deep to open here. Save it and open it on its own.");
    let zip; try { zip = await this.#zip(src, signal); } catch (e) { if (e?.name === "AbortError" || e instanceof UserError) throw e; throw trouble(e?.kind === "huge" ? "The ZIP inside opens to far too much. It can be a trick, so nothing was opened." : e?.kind === "many" ? "The ZIP inside has too many files to open here." : "The ZIP inside cannot be opened. It is damaged, or not really a ZIP. It stays as it is.", e?.kind || "damaged"); }
    const l = zip.list.filter((x) => !x.dir && !JUNK.test(x.path)), total = l.reduce((a, x) => a + (x.size || 0), 0);
    if (!l.length) no("The ZIP inside is empty."); if (l.length > INNER.count || l.length + this.items.length > TOP) no(`The ZIP inside has ${plural(l.length, "file")}. That is too many to take out here. Save it and open it on its own.`); if (total > INNER.total || (total > 2e8 && total > r.size * INNER.times)) no("The ZIP inside opens to far too much. It can be a trick, so nothing was taken out.");
    if (this.#now.get(r.id)?.src !== src || this.#now.get(r.id).gone) throw new UserError("This file was changed in the meantime. Try again.");
    const stem = clean(split(r.name)[0]) || "ZIP", dirs = new Set([...this.#now.values()].filter((x) => !x.gone).flatMap((x) => ups(x.folder))); let dir = join(r.folder, stem); for (let i = 2; dirs.has(low(dir)); i++) dir = join(r.folder, `${stem} (${i})`);
    const wrap = low(stem) + "/", bare = l.every((x) => low(x.path).startsWith(wrap)), first = this.#n, recs = this.#records(zip.list.map((x, k) => ({ i: x.i ?? k, path: bare ? x.path.slice(wrap.length) : x.path, dir: x.dir, size: x.size, date: x.date, locked: x.locked, unread: x.unread, was: x.was, ok: x.ok, why: x.why })), src + "/", dir);
    const to = Math.min(r.pos + 1, ...[...this.#now.values()].map((x) => x.pos).filter((p) => p > r.pos)), edits = recs.map((x) => { const o = { ...x, pos: r.pos + ((to - r.pos) * (x.id - first)) / (recs.length + 1), added: 1, from: r.name }; return [x.id, { ...o, o }]; });
    this.#commit(`Took ${plural(recs.length, "file")} out of ${r.name}`, [[r.id, { ...r, gone: 1 }], ...edits]); return recs.map((x) => x.id);
  }

  /** Files that cannot go into a new ZIP. Ask before leaving them out. */
  blocked() { return this.items.filter((f) => f.sealed || this.#now.get(f.id).bad === "damaged" || this.#facts.get(f.v)?.torn).map((f) => ({ id: f.id, name: f.name, why: f.sealed ? "Locked in the ZIP" : "Damaged" })); }
  get newName() { return split(this.name)[0].replace(/ new( \d+)?$/, "") + " new.zip"; }
  /** Makes the new ZIP. leave: true leaves out what blocked() gives, otherwise that is an error with .left. The File has .left too: [{id, name, why}]. */
  async pack({ name, progress, signal, leave } = {}) {
    const no = this.blocked(); if (no.length && !leave) throw stuck(no);
    this.#touch(); const out = new Set(no.map((f) => f.id)), recs = this.items.map((f) => this.#now.get(f.id)).filter((r) => !out.has(r.id)), marks = this.#marks(), blobs = new Map(this.#blobs), parts = [];
    if (recs.some((r) => r.src[0] === "z") || this.hiddenKept) await this.#firm();
    // Folders that were empty stay. A folder whose files were all removed goes.
    const full = (m) => new Set([...m.values()].filter((r) => !r.gone).flatMap((r) => ups(r.folder))), had = full(this.#base), has = full(this.#now), zip = this.#zips.get("");
    if (this.hiddenKept) for (const item of zip.list.filter((x) => !x.dir && JUNK.test(x.path)).concat(zip.hidden || [])) if (!item.locked) parts.push({ path: item.path, zip, item, date: item.date });
    for (const item of zip.list) { const p = low(item.path.replace(/\/$/, "")); if (item.dir && !JUNK.test(item.path) && (has.has(p) || !had.has(p))) parts.push({ path: item.path, zip, item, date: item.date }); }
    for (const r of recs) { const path = join(r.folder, r.name); parts.push(blobs.has(r.src) ? { path, blob: blobs.get(r.src), date: r.date } : { path, ...(await this.#part(r.src, signal)), date: r.date }); }
    const blob = await (await engine()).packZip(parts, { signal, progress }), lost = (blob.left || []).map((x) => recs.find((r) => join(r.folder, r.name) === x.path)).filter(Boolean);
    for (const r of lost) this.#facts.set(r.src, { ...this.#facts.get(r.src), torn: true }); if (lost.length) { this.#tell(); if (!leave) throw stuck(this.blocked()); }
    const n = clean(String(name || this.newName).replace(/\.zip$/i, "")) || "Files"; if (this.#open) { this.#packed = marks; this.#after(); } return Object.assign(new File([blob], n + ".zip", { type: "application/zip" }), { left: [...no, ...lost.map((r) => ({ id: r.id, name: r.name, why: "Damaged" }))] });
  }
  onchange(fn) { this.#subs.add(fn); return () => this.#subs.delete(fn); }
  /** Closes the ZIP and deletes what was kept of it. */
  async close() { if (!this.#open) return; this.#open = false; this.#stop(); this.#subs.clear(); if (cur === this) cur = null; await this.#running; if (this.kept) { this.kept = false; await drop(this.#tab).catch(() => {}); } for (const m of [this.#blobs, this.#zips, this.#cache, this.#pw]) m.clear(); this.#steps = []; await tidyZip(); }

  /* remembering */
  #stop() { clearTimeout(this.#ft); this.#ft = 0; clearInterval(this.#beat); }
  #refs() { const s = new Set(), see = (r) => { for (const x of [r, r?.o]) if (x?.src[0] === "b") s.add(x.src.split("/")[0]); }; for (const r of this.#now.values()) see(r); for (const st of [...this.#steps, ...(this.#group ? [this.#group] : [])]) for (const [, r] of st.was) see(r); return s; }
  #state() { const g = this.#group; return { by: me, id: this.id, count: this.#base.size, n: this.#n, rev: this.#rev, nb: this.#nb, recs: [...this.#now.values()].filter((r) => this.#base.get(r.id) !== r), steps: g?.was.length ? [...this.#steps, { what: g.what || g.label, was: [...g.was] }] : this.#steps, packed: this.#packed, hiddenKept: this.hiddenKept }; }
  #touch() { this.#used = true; this.at = Date.now(); }
  /** One write at a time. Changes that come during a write go together into the next one. */
  #flush() { this.#running ||= Promise.resolve().then(async () => { while (this.#dirty) { this.#dirty = false; await this.#write(); } }).finally(() => { this.#running = null; if (this.#dirty && this.#open) this.#flush(); }); return this.#running; }
  async #write(again) {
    const refs = this.#refs(); for (const k of [...this.#blobs.keys()]) if (!refs.has(k)) { this.#blobs.delete(k); for (const z of [...this.#zips.keys()]) if (z.split("/")[0] === k) this.#zips.delete(z); }
    if (!this.kept || !this.#open) return; const t = this.#tab, put = [...refs].filter((k) => !this.#stored.has(k)), old = [...this.#stored].filter((k) => !refs.has(k)), st = this.#state(); let was = "ok";
    try {
      await tx("readwrite", (s) => { s.get(t + ":list").onsuccess = (e) => { const l = e.target.result; if (!l) was = "wiped"; else if (l.by !== me) was = "taken"; else { for (const k of old) s.delete(`${t}:${k}`); for (const k of put) s.put(this.#blobs.get(k), `${t}:${k}`); s.put(st, t + ":list"); s.put(this.at, t + ":at"); if (this.#ft) s.put([...this.#facts], t + ":facts"); } }; }); if (was === "ok") { clearTimeout(this.#ft); this.#ft = 0; }
      if (was === "wiped") this.forget(); else if (was === "taken") await this.keep(true); else { for (const k of old) this.#stored.delete(k); for (const k of put) this.#stored.add(k); ls(MARK, this.at); }
    } catch (e) { if (!again) { await tidyZip(true); return this.#write(true); } console.warn(e?.message || e); await drop(t).catch(() => {}); this.forget(); tidyZip(); }
  }
  async #saveFacts() { this.#ft = 0; if (this.kept) await putIf(this.#tab, "facts", [...this.#facts]); }
  /** Stops remembering. The ZIP stays open and everything else works. */
  forget() { this.#stop(); if (this.kept) { this.kept = false; this.#tell(); } }
  #watch() { clearInterval(this.#beat); this.#beat = setInterval(() => { if (!document.hidden) this.beat(); }, 3e5); }
  /** Notes that it is still in use. */
  beat() { if (!this.kept || !this.#used) return; this.at = Date.now(); putIf(this.#tab, "at", this.at); if (this.#ft) { clearTimeout(this.#ft); this.#saveFacts(); } }
  /** Writes everything once: the ZIP itself, what is held, and the list. */
  async keep(other) {
    this.kept = false; this.#stored.clear(); if (this.#file.size > KEEP_MAX || !navigator.locks) return this.#tell(); let t = "";
    try {
      t = await mine(other); if (!t || !ls(MARK, Date.now())) return this.#tell(); await drop(t);
      const room = async () => { const e = await navigator.storage?.estimate?.().catch(() => null); return !e?.quota || e.quota - e.usage > this.#file.size * 1.05; }; if (!(await room())) { await tidyZip(true); if (!(await room())) throw new Error("no room to keep this ZIP"); }
      const write = async () => { const refs = [...this.#refs()], st = this.#state(); await tx("readwrite", (s) => { s.put({ blob: this.#file, name: this.name }, t + ":zip"); for (const k of refs) s.put(this.#blobs.get(k), `${t}:${k}`); s.put([...this.#facts], t + ":facts"); s.put(st, t + ":list"); s.put(this.at, t + ":at"); }); this.#stored = new Set(refs); };
      try { await write(); } catch { await tidyZip(true); await write(); }
      if (!this.#open) return void (await drop(t)); this.#tab = t; this.kept = ls(MARK, Date.now()); this.#watch();
    } catch (e) { console.warn(e?.message || e); if (t) await drop(t).catch(() => {}); tidyZip(); }
    this.#tell();
  }
  /** Done when all that was changed so far is written, or cannot be. Gives kept. */
  async settled() { while (this.#running) await this.#running; return this.kept; }
  start() { this.#running = this.keep().finally(() => { this.#running = null; if (this.#dirty && this.#open) this.#flush(); }); }
  async resume(t, st, facts, at) {
    if (st.count !== this.#base.size) return false; for (const r of st.recs) this.#now.set(r.id, r); this.#steps = st.steps; this.#n = st.n; this.#rev = st.rev; this.#nb = st.nb; this.#packed = st.packed; this.hiddenKept = st.hiddenKept; this.#facts = new Map(facts || []); this.at = at; this.#tab = t;
    for (const k of this.#refs()) { const b = await get(`${t}:${k}`); if (!b) return false; this.#blobs.set(k, b); this.#stored.add(k); }
    await tx("readwrite", (s) => s.put(this.#state(), t + ":list")); this.kept = true; this.#watch(); return true;
  }
  /** The page came back from the browser's memory. Another tab may have taken over in the meantime. */
  async back() { if (!this.kept) return; if (!(await own(this.#tab, 2500))) await this.keep(true); else { this.#dirty = true; await this.#flush(); } }
}

/** Opens a ZIP to work on. The one that was open in this tab is let go. kept turns true once it is stored, a moment later: await work.settled() or listen to onchange. */
export async function startWork(file, zip, { password } = {}) {
  zip ||= await (await engine()).openZip(file); const w = new Work(file, zip, { password }); await cur?.close(); cur = w; w.start(); return w;
}
/** The ZIP this tab had open up to an hour ago, or else the newest one of a tab that was closed. Null when there is none. work.at says when it was last used. */
export async function restoreWork() {
  if (cur) return cur; if (!ls(MARK) || !navigator.locks) return null;
  try {
    const { openZip } = await engine(), id = ss(TAB), l = await kept(), at = l.find((x) => x[0] === id)?.[1], load = async (t, at) => {
      let w; try { const [z, st, facts] = await Promise.all([get(t + ":zip"), get(t + ":list"), get(t + ":facts")]); w = z?.blob && st && new Work(z.blob, await openZip(z.blob), { name: z.name, id: st.id }); if (w && !(await w.resume(t, st, facts, at))) w = null; } catch (e) { console.warn(e?.message || e); w = null; }
      if (!w) await drop(t).catch(() => {}); return w;
    };
    if (id && at && fresh(at) && (await own(id, 2500))) { const w = await load(id, at); if (w) return (cur = w); }
    for (const [t, at] of l) if (t !== id && fresh(at) && (await own(t))) { const w = await load(t, at); if (w) { ss(TAB, t); return (cur = w); } }
  } catch (e) { console.warn(e?.message || e); } free(); tidyZip(); return null;
}

if (typeof document !== "undefined") {
  tidyZip(); document.addEventListener("visibilitychange", () => { if (document.hidden) cur?.beat(); else tidyZip(); });
  addEventListener("pagehide", () => { cur?.beat(); free(); }); addEventListener("pageshow", (e) => { if (e.persisted) cur?.back(); });
}
