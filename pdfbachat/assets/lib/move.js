// Move to another device: what this site keeps in one browser, saved as one file and put into another browser. Look: move.css.
// What is kept, and what it is called, comes from clean.js. Nothing is listed twice: a kind that is new there moves by itself, as one thing that is either kept or replaced. Here stands only what does not move and why, and how two of a kind can be joined.
// The file is plain text, so that phones let it through: a few words, one line of facts, the contents in base64, and a last line with their SHA-256. A file that is cut or changed is refused whole.
// The file names no address and no site, and a key stands in it without its first part. So a file from one address opens at any other, also when the site has a new name.
import { $, el, size, plural, download, uid, UserError } from "./core.js";
import { busy, dropzone, meter, toast } from "./ui.js";
import { BLOCKED, NAMES, PLACE, hush, rows, shelf } from "./clean.js";
import { inKb, ofPaper } from "./stored.js";
import { BESIDE, isNone, join, tidy } from "./mine-more.js";
import { dayWay } from "./langs.js";

const parse = (raw) => { try { return JSON.parse(raw); } catch { return undefined; } }, row = (x) => !!x && typeof x === "object" && !Array.isArray(x), arr = Array.isArray, J = JSON.stringify;
const cap = (t) => t.replace(/^\p{L}/u, (c) => c.toUpperCase()), low = (t) => t.replace(/^[A-Z](?![A-Z])/, (c) => c.toLowerCase()), and = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0] || "");
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), day = (at) => { const d = new Date(at); return !at || isNaN(d) ? "" : dayWay === "en-US" ? `${MON[d.getMonth()]} ${d.getDate()}, ${d.getFullYear()}` : `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`; };
const PLACES = { read: "pb-read-", view: "pb-view-" }, short = (k) => k.replace(/^(pb-|pdfbachat[.-])/, ""); // a new name of the site changes only the first part of a key

const few = (l) => (l.length > 5 ? `${l.slice(0, 4).join(", ")} and ${l.length - 4} more` : and(l));

/* ---------- What does not move, and why ---------- */
const STAY = {
  desk: ["Desk papers and earlier versions", "They are kept for a short time only. Save those papers as files and send them."], zip: ["The ZIP you were working on", "It is kept for a short time only. Open it in Open a ZIP and press Zip it up, then send that file."],
  folder: ["The folder you save to", "It is a place on this device. Choose a folder again on the new one."], ai: ["Downloaded speech files", "The new device loads these itself."], copy: ["Offline copy of this site", "The new device loads this itself."], old: ["Left over from an older version", "No tool uses it any more."],
};
const KEYSTAY = { "pb-gemini-key": ["The key for the AI service", "Type it again on the new device. It opens an account that can cost money, and files get sent around."], "pb-opened": ["Notes about this browser", "How often you came here, and if you want to install the site. Only of use in this browser."] };

/* ---------- One row for each thing that moves ---------- */
const PARTS = [["tools", "Your tools"], ["drafts", "Your drafts"], ["work", "Your business"], ["own", "Private things"]], WHERE = { drafts: "drafts", revise: "drafts", prefs: "tools", details: "own", mine: "own", sign: "own", sos: "own", meds: "own", papers: "own" }; // a kind that is not here is under "Your business"
const TOGETHER = { "pb-fav": "fav", "pb-rec": "fav", "pb-recipes": "recipes", "pb-steps": "recipes", "pb-cv": "cv", "pb-cvs": "cv", "pb-last": "last", "pb-limits": "limits", "pb-rules": "rules", "pb-packs": "packs", "pb-upi": "upi", "pb-rates": "rates" };
const TITLE = { fav: "Favourites and recent tools", recipes: "Workflow recipes", cv: "Resumes", last: "Last settings of tools", limits: "Form limits", rules: "Page rules", packs: "Upload lists", upi: "UPI card", rates: "Printing prices", place: "Your place in files", small: "Small choices", board: "Whiteboard", "office-letters": "Letters to offices", "pack-draft": "Unfinished upload list", "invoice-draft": "Unfinished invoice" }, SHOP = ["upi", "rates"];
/** How two of a kind meet. set: a list of names. list: things with a name, both are kept. names: the same in an object. map: one value for each name. Any other: one or the other. */
const HOW = { "pb-fav": "set", "pb-rec": "set", "pb-limits": "list", "pb-rules": "list", "pb-packs": "list", "pb-revise": "sets", "pb-recipes": "names", "pb-last": "map", "pdfbachat.signature": "map", "pb-hand": "map", "pb-flag-words": "map" };

/** {id, part, title, keys, more: a pattern for further keys, dbs, whole: its parts belong together, g: the kind in clean.js, pages} */
export function units() {
  const v = [], by = new Map(), put = (id, o) => { let u = by.get(id); if (!u) { u = { id, keys: [], dbs: [], pages: [], ...o }; by.set(id, u); v.push(u); } return u; };
  for (const g of shelf().groups) {
    if (STAY[g.id]) continue; const split = g.id === "prefs" || g.id === "drafts", part = WHERE[g.id] || "work";
    if (!split) { put(g.id, { part, title: g.name, whole: true, g, keys: [...g.named.list], dbs: [...(g.dbs || [])], pages: g.pages || [] }); continue; }
    for (const k of g.named.list) if (!KEYSTAY[k]) { const id = TOGETHER[k] || (g.id === "prefs" ? "small" : short(k)); put(id, { part: SHOP.includes(id) ? "work" : part, title: TITLE[id], g }).keys.push(k); }
    for (const d of g.dbs || []) put(short(d), { part, title: TITLE[short(d)] || cap(short(d)), g, dbs: [d], whole: true, pages: g.pages || [] }); if (g.named.more) put("place", { part, title: TITLE.place, g, more: g.named.more });
  }
  for (const u of v) u.pages = [...new Set([...u.pages, ...u.keys.flatMap((k) => NAMES[k]?.[1] || [])])]; const late = (u) => ["small", "place"].includes(u.id) - (u.id === "fav"); return v.sort((a, b) => late(a) - late(b));
}
/** Keys in local storage and in this tab that stay, with the reason. */
export const stays = () => ({ groups: STAY, keys: KEYSTAY, tab: [...new Set(shelf().groups.flatMap((g) => g.named?.tab || []))] });

/* ---------- What is here. {k: Map key -> text, d: Map database -> [[key, value]]} ---------- */
const box = () => { try { const s = window.localStorage; if (s) return s; } catch { /* below */ } throw BLOCKED; }, NONE = () => ({ k: new Map(), d: new Map() }), none = (s) => !s.k.size && !s.d.size;
async function here(u) {
  const s = NONE(), b = box(); const more = []; if (u.more) for (let i = 0; i < b.length; i++) if (u.more.test(b.key(i))) more.push(b.key(i)); for (const k of [...u.keys, ...more]) { const v = b.getItem(k); if (v != null) s.k.set(k, v); }
  for (const d of u.dbs) { const v = await rows([d, "kv"]); if (v.length) s.d.set(d, v); } return s;
}
/** A visit to this page is not something to move. */
function forgetVisit() { try { const b = box(), r = parse(b.getItem("pb-rec")); if (arr(r) && r.includes("move-device")) { const v = r.filter((x) => x !== "move-device"); v.length ? b.setItem("pb-rec", J(v)) : b.removeItem("pb-rec"); } } catch { /* blocked */ } }

/* ---------- Files and dates of a database, as bytes and back ---------- */
/** JSON keeps no files. Each goes to `bits`, and {$: ...} stands in its place. A thing that cannot be written throws. */
async function flat(v, bits) {
  if (v === null || typeof v === "string" || typeof v === "boolean" || (typeof v === "number" && Number.isFinite(v))) return v; const go = (x) => flat(x, bits), add = (b) => { const at = bits.n; bits.push(b); bits.n += b.length; return { at, n: b.length }; };
  if (v instanceof Blob) return { $: v instanceof File ? "file" : "blob", type: v.type, ...(v instanceof File && { name: v.name, when: v.lastModified }), ...add(new Uint8Array(await v.arrayBuffer())) };
  if (v instanceof Date) return { $: "date", v: +v }; if (v instanceof ArrayBuffer) return { $: "bytes", ...add(new Uint8Array(v.slice(0))) }; if (v instanceof Uint8Array) return { $: "u8", ...add(v.slice()) };
  if (v === undefined) return { $: "none" }; if (arr(v)) { const l = []; for (const x of v) l.push(await go(x)); return l; }
  if (typeof v !== "object" || ![Object.prototype, null].includes(Object.getPrototypeOf(v))) throw new Error("cannot be written to a file"); const l = []; for (const [k, x] of Object.entries(v)) l.push([k, await go(x)]); const o = Object.fromEntries(l); return "$" in o ? { $: "obj", v: o } : o;
}
function round(v, b) {
  if (arr(v)) return v.map((x) => round(x, b)); if (!v || typeof v !== "object") return v; const all = (o) => Object.fromEntries(Object.entries(o).map(([k, x]) => [k, round(x, b)])); if (!("$" in v)) return all(v);
  const cut = () => { if (!(Number.isInteger(v.at) && Number.isInteger(v.n) && v.at >= 0 && v.n >= 0 && v.at + v.n <= b.length)) throw new Error("odd length"); return b.slice(v.at, v.at + v.n); }, type = typeof v.type === "string" ? v.type : "";
  if (v.$ === "file") return new File([cut()], String(v.name), { type, lastModified: +v.when || 0 }); if (v.$ === "blob") return new Blob([cut()], { type }); if (v.$ === "date") return new Date(v.v); if (v.$ === "bytes") return cut().buffer; if (v.$ === "u8") return cut(); if (v.$ === "none") return undefined; if (v.$ === "obj" && row(v.v)) return all(v.v); throw new Error("unknown part");
}
const equal = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);
async function same(a, b) {
  if (a.k.size !== b.k.size || a.d.size !== b.d.size || [...a.k].some(([k, v]) => b.k.get(k) !== v)) return false;
  for (const [d, v] of a.d) { if (!b.d.has(d)) return false; const x = Object.assign([], { n: 0 }), y = Object.assign([], { n: 0 }), s = J(await flat(v, x)); if (s !== J(await flat(b.d.get(d), y)) || !x.every((p, i) => equal(p, y[i]))) return false; } return true;
}

/* ---------- My papers: files, so they are compared by their marks, written one by one, and saved as several files when they are many ---------- */
const PART = 1e8, HUGE = 2.8e8, isMine = (u) => u.id === "mine", KINDS = "id study work money cover health travel home other".split(" "), u8 = (x, a, b) => x instanceof Uint8Array && x.length >= a && x.length <= b, dateOk = (t) => typeof t === "string" && /^\d{4}-\d\d-\d\d$/.test(t) && !isNaN(Date.parse(t));
/** The kind of a file decides what a browser does with it, so one that can run a script loses its kind. */
const kindOf = (t) => (typeof t === "string" && /^[\w.+-]+\/[\w.+-]+$/.test(t) && !/html|\+xml$|\/xml|xsl|script|^(multipart|message)\//i.test(t) ? t : "application/octet-stream");
/** Reads the records, and trusts none of them. -> {lock, meta, by: Map id -> [details, file], odd: how many papers cannot be used}, or null when the first record is not sound */
function papers(l) {
  const all = new Map(l), m = all.get("meta"), by = new Map(), more = [], ids = new Set(l.map(([k]) => /^[df]:([\w-]{1,64})$/.exec(k)?.[1] || (k === "meta" || /^(t:|e:.*:\d+$)/.test(k) ? "" : k)).filter(Boolean)); let odd = 0; if (!l.length) return { lock: null, meta: null, by, odd, more };
  if (!row(m) || m.v !== 1) return null; const c = m.lock ?? null; if (c && !(row(c) && Number.isInteger(c.n) && c.n >= 1e5 && c.n <= 3e6 && u8(c.salt, 8, 64) && u8(c.iv, 12, 16) && c.test instanceof ArrayBuffer && c.test.byteLength >= 16 && c.test.byteLength < 4096)) return null;
  const meta = { v: 1, lock: c && { n: c.n, salt: c.salt, iv: c.iv, test: c.test }, at: Number.isFinite(m.at) ? m.at : 0 }, shutOk = (x, b) => row(x) && u8(x.iv, 12, 16) && b;
  // What belongs to a paper beside its two records: the words for the search, and earlier versions. One that is not sound is left out.
  const beside = (id) => [...all].filter(([k]) => ofPaper(k, id) && /^[te]:/.test(k)).map(([k, x]) => [k, k[0] === "t" ? (c ? shutOk(x, x?.b instanceof ArrayBuffer) && { iv: x.iv, b: x.b } : row(x) && x.v === 1 && typeof x.h === "string" && arr(x.p) && x.p.every((s) => typeof s === "string") && arr(x.sc) && x.sc.every(Number.isInteger) && { v: 1, h: x.h, n: +x.n || 0, p: x.p, sc: x.sc, ...(typeof x.oc === "string" && { oc: x.oc }), ...(x.cut === true && { cut: true }) })
    : row(x) && (c ? shutOk(x.d, x.d?.b instanceof ArrayBuffer) && shutOk(x.f, x.f?.b instanceof Blob) && { d: { iv: x.d.iv, b: x.d.b }, f: { iv: x.f.iv, b: x.f.b } } : row(x.d) && typeof x.d.name === "string" && x.f instanceof Blob && { d: Object.fromEntries(Object.entries(x.d).filter(([, y]) => ["string", "number"].includes(typeof y))), f: x.f.slice(0, x.f.size, kindOf(x.f.type)) })]).filter(([, x]) => x);
  // Groups and periods stand beside all papers. With a password they are locked, so they are carried as they are.
  for (const [k, x] of all) if (BESIDE.test(k)) { const t = row(x) && !c && tidy(x.d); if (c ? row(x) && shutOk(x.d, x.d?.b instanceof ArrayBuffer) && shutOk(x.f, x.f?.b instanceof Blob) : t && !isNone(t)) more.push([k, c ? { d: { iv: x.d.iv, b: x.d.b }, f: { iv: x.f.iv, b: x.f.b } } : { d: t, f: new Blob([]) }]); }
  for (const id of ids) {
    const d = all.get("d:" + id), f = all.get("f:" + id);
    if (c) { if (shutOk(d, d?.b instanceof ArrayBuffer) && shutOk(f, f?.b instanceof Blob)) by.set(id, [{ iv: d.iv, b: d.b }, { iv: f.iv, b: f.b }, beside(id)]); else odd++; continue; }
    if (!row(d) || typeof d.name !== "string" || !(f instanceof Blob)) { odd++; continue; } const type = kindOf(f.type || d.type), t = (x) => (typeof x === "string" ? x : ""), more = Object.entries(d).filter(([k, x]) => /^[a-z]\w*$/i.test(k) && ["string", "number", "boolean"].includes(typeof x));
    by.set(id, [{ ...Object.fromEntries(more), id, name: d.name, kind: KINDS.includes(d.kind) ? d.kind : "other", end: dateOk(d.end) ? d.end : "", note: t(d.note), size: f.size, type, hash: t(d.hash), text: t(d.text), at: Number.isFinite(d.at) ? d.at : 0, ...(row(d.sug) && dateOk(d.sug.v) && { sug: { v: d.sug.v, say: t(d.sug.say).slice(0, 60) } }) }, f.type === type ? f : f.slice(0, f.size, type), beside(id)]);
  } return { lock: meta.lock, meta, by, odd, more };
}
const minesOf = (s) => papers([...s.d.values()][0] || []), locked = (s) => !!minesOf(s)?.lock, mark = (b) => hex(b instanceof ArrayBuffer ? b : b.slice().buffer), markLock = (c) => (c ? J([c.n, mark(c.salt), mark(c.iv), mark(c.test)]) : "");
/** One line for each record. Two files with the same line are the same: for this the bytes are not read. */
const markD = (d) => (d.b ? mark(d.iv) + d.b.byteLength : J(Object.entries(d).sort())), markF = (f, d) => (f.b instanceof Blob ? mark(f.iv) + f.b.size : `${f.size} ${d?.hash || ""}`);
const marks = (s) => { const p = minesOf(s); return !p ? "odd" : J([markLock(p.lock), p.odd, [...p.by].map(([id, [d, f]]) => [id, markD(d), markF(f, d)]).sort(), p.more.map(([k, x]) => [k, markD(x.d)])]); };
const pageSame = (u, a, b) => (isMine(u) ? marks(a) === marks(b) : same(a, b)), rowsOf = (p, ids) => [["meta", p.meta], ...ids.flatMap((id) => p.by.has(id) ? [["d:" + id, p.by.get(id)[0]], ["f:" + id, p.by.get(id)[1]], ...p.by.get(id)[2]] : []), ...p.more];
/** Papers that are not here are added, each with its own two records. r.put: the records to write. r.stop: why nothing can be done. */
function meetMine(r, u, a, f, take) {
  const x = minesOf(a), y = minesOf(f); if (!x) return { ...r, stop: "What is here cannot be read, so it is left alone." }; if (!y || !y.by.size) return r; const same = markLock(x.lock) === markLock(y.lock);
  if (!same && x.by.size) return { ...r, stop: x.lock && y.lock ? "Both have a password, but not the same one, so they cannot be put together. Nothing here is changed. Take the password off in My papers on both devices, save the file again, then set a new password." : `${x.lock ? "The ones here have" : "The ones in the file have"} a password and the others do not, so they cannot be put together. Nothing here is changed. Take the password off in My papers on ${x.lock ? "this device, then choose the file again" : "the old device, and save the file again"}.` };
  if (!same && x.lock && !y.lock) return { ...r, stop: "My papers has a password here, and the ones in the file have none. Nothing here is changed. Set a password on the old device first, or take it off here." };
  const l = same && x.meta ? [] : [["meta", y.meta]], bare = ({ id, at, ...d }) => J(Object.entries(d).sort()), has = new Map(y.lock ? [] : [...x.by].filter(([, [d]]) => d.hash).map(([i, [d]]) => [bare(d), i])), here = new Map(); r.old = [];
  for (const [id, [d, b, more]] of y.by) {
    const was = x.by.get(id); if (!was) { if (d.hash && has.has(bare(d))) { here.set(id, has.get(bare(d))); continue; } l.push(["d:" + id, d], ["f:" + id, b], ...more); r.added++; continue; }
    const newD = markD(was[0]) !== markD(d), newF = markF(was[1], was[0]) !== markF(b, d); if (!newD && !newF) continue; r.clash.push(d.b ? "" : d.name); r.old.push(id); if (take) { l.push(["d:" + id, d]); if (newF) l.push(["f:" + id, b]); l.push(...more); }
  }
  // Groups come beside those that are here, and My papers makes one of them. Under another lock, those here belong to no paper and could not be read any more.
  if (!same) for (const [k] of x.more) { l.push([k, undefined]); r.away = true; } let at = 0; const mine = same ? x.more : [], all = y.lock ? null : join(mine.map(([, v]) => v.d)), sum = (v) => J([v.soon, Object.entries(v.own).sort(), v.groups.map((g) => [g.name, [...g.papers].sort()])]);
  for (const [, v] of y.more) {
    const d = y.lock ? v.d : { ...v.d, own: Object.fromEntries(Object.entries(v.d.own).map(([i, n]) => [here.get(i) || i, n])), groups: v.d.groups.map((g) => ({ ...g, papers: g.papers.map((i) => here.get(i) || i) })) };
    if (y.lock ? mine.some(([, w]) => markD(w.d) === markD(d)) : sum(join([all, d])) === sum(all)) continue; while (mine.some(([k]) => k === "e:more:" + at)) at++; for (let i = l.length - 1; i >= 0; i--) if (l[i][0] === "e:more:" + at) l.splice(i, 1); l.push(["e:more:" + at++, { ...v, d }]); r.beside = true;
  }
  if (r.added || r.beside || (take && r.old.length)) r.d.set(u.dbs[0], { put: l }); return r;
}
/** Which papers go into which file. first: bytes of the other things, which go into the first. -> {files: [[ids]], over: how many are too large for any file} */
function share(s, first) {
  const p = minesOf(s), files = [[]]; let n = first, over = 0; for (const [id, r] of p?.by || []) { const k = size1(r); if (k > HUGE) { over++; continue; } if (n && n + k > PART) { files.push([]); n = 0; } files.at(-1).push(id); n += k; } return { files, over };
}
const size1 = ([d, f, more]) => (f.b || f).size + bulk({ k: new Map(), d: new Map([["", [d, ...more]]]) });

/* ---------- The file ---------- */
const TOP = "Settings and drafts from a site of PDF tools, saved with its page “Move to another device”.\nTo use it, open that page on the other device and choose this file. Please do not change this file.\n".replace(/[“”]/g, '"');
const MOST = 3e8, ROUNDS = 6e5, HEAD = /^\{"moved":.*\}$/m, enc = new TextEncoder(), dec = new TextDecoder("utf-8", { fatal: true }), hex = (b) => [...new Uint8Array(b)].map((x) => x.toString(16).padStart(2, "0")).join(""), pause = () => new Promise((r) => setTimeout(r));
const b64 = (b) => btoa(String.fromCharCode(...b)), un64 = (t) => Uint8Array.from(atob(t), (c) => c.charCodeAt(0)), lines = (b) => b64(b).replace(/.{1,76}/g, "$&\n");
async function keyFor(pw, salt, n) { return crypto.subtle.deriveKey({ name: "PBKDF2", hash: "SHA-256", salt, iterations: n }, await crypto.subtle.importKey("raw", enc.encode(pw.normalize("NFC")), "PBKDF2", false, ["deriveKey"]), { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]); }
/** l: [[unit, what is here]]. -> {blob, left: the units that could not be written} */
export async function pack(l, pw = "", said = () => {}, part) {
  const bits = Object.assign([], { n: 0 }), o = { made: Date.now(), ...(part && { part }), names: {}, keys: {}, dbs: {} }, left = [];
  for (const [u, s] of l) {
    const at = [bits.length, bits.n], dbs = []; try { for (const [d, v] of s.d) dbs.push([short(d), await flat(v, bits)]); } catch (e) { console.warn(e?.message || e); bits.length = at[0]; bits.n = at[1]; left.push(u); continue; }
    for (const [d, v] of dbs) { o.dbs[d] = v; o.names[d] = u.title; } for (const [k, v] of s.k) { o.keys[short(k)] = v; o.names[short(k)] = u.title || cap(labelOf(k, v)); }
  }
  const js = enc.encode(J(o)); if (js.length + bits.n > MOST) throw new UserError(`That is ${size(js.length + bits.n)}, too much for one file. Untick the largest one and send it on its own.`);
  let b = new Uint8Array(4 + js.length + bits.n), at = 4 + js.length; new DataView(b.buffer).setUint32(0, js.length, true); b.set(js, 4); for (const [i, x] of bits.entries()) { b.set(x, at); at += x.length; bits[i] = null; } const h = { moved: 1 }; // nothing is held twice for longer than needed
  if (pw) { said(0.3, "Locking the file…"); const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12)); h.lock = { n: ROUNDS, salt: b64(salt), iv: b64(iv) }; b = new Uint8Array(await crypto.subtle.encrypt({ name: "AES-GCM", iv }, await keyFor(pw, salt, ROUNDS), b)); }
  h.size = b.length; let out = [TOP, J(h), "\n"]; const STEP = 57 * 400; for (let i = 0; i < b.length; i += STEP) { out.push(lines(b.subarray(i, i + STEP))); if (i % (STEP * 200) === 0) { out = [new Blob(out)]; said(0.4 + (0.5 * i) / b.length, "Writing the file…"); await pause(); } }
  out.push("end ", hex(await crypto.subtle.digest("SHA-256", b)), "\n"); return { blob: new Blob(out, { type: "text/plain" }), left };
}
const VAL = new Int16Array(256).fill(-1); [..."ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"].forEach((c, i) => (VAL[c.charCodeAt(0)] = i));
const CUT = "This file is cut short, so nothing was changed. Send it again from the old device, and wait until all of it has arrived.", HURT = "This file is damaged, or it was changed after it was saved. Nothing was put in. Save a new one on the old device.", NEWER = "This file was saved by a newer version of this site. Reload this page while you have internet, then choose the file again.";
const OTHER = (n) => `“\u2068${n}\u2069” is not a file saved with this page. On the old device, open this page, choose “The old one” and press “Save one file”.`;
/** Looks at the first and the last lines before the rest is read, so a film that was chosen by mistake costs nothing. -> {head, body} or {old: a backup of a single tool} */
export async function open(f, said = () => {}) {
  if (!f.size) throw new UserError("This file is empty. It may not have arrived completely."); const top = (await f.slice(0, 4096).text()).replace(/^\ufeff/, "").replace(/\r/g, ""), m = HEAD.exec(top);
  if (!m) {
    if (/^PK\x03\x04/.test(top)) throw new UserError(`“\u2068${f.name}\u2069” is a ZIP. An unfinished claim saved as a ZIP is opened in Bills to expense claim.`); if (top.startsWith(TOP.slice(0, 40))) throw new UserError(CUT);
    if (/^\s*\{/.test(top) && f.size < 3e7) { const v = parse((await f.text()).replace(/^\ufeff/, "")), g = shelf().groups.find((g) => g.keep && g.fits(v)); if (g) return { old: [g, J(v)] }; if (v?.kind === "question paper") throw new UserError("This is the draft of a question paper. Open it on the page Question paper."); if (!v) throw new UserError(`“\u2068${f.name}\u2069” cannot be read. It is damaged, cut short, or not from this page. Nothing was put in.`); } throw new UserError(OTHER(f.name));
  }
  const head = parse(m[0]); if (!row(head) || !Number.isInteger(head.size) || head.size < 5 || head.size > MOST + 1e3) throw new UserError(HURT); if (head.moved !== 1) throw new UserError(NEWER);
  const tail = /\bend ([0-9a-f]{64})\s*$/.exec(await f.slice(Math.max(0, f.size - 200)).text()); if (!tail) throw new UserError(CUT); if (f.size > head.size * 1.6 + 1e4) throw new UserError(HURT);
  const b = new Uint8Array(head.size), PIECE = 4 * 1048576; let at = 0, acc = 0, n = 0, go = false, line = "", done = false;
  for (let p = 0; p < f.size && !done; p += PIECE) {
    const s = new Uint8Array(await f.slice(p, p + PIECE).arrayBuffer()); let i = 0; said(p / f.size, "Reading the file…");
    if (!go) for (; i < s.length && !go; i++) { if (s[i] === 10) { go = HEAD.test(line.replace(/^\u00ef\u00bb\u00bf/, "").replace(/\r$/, "")); line = ""; } else line += String.fromCharCode(s[i]); }
    for (; i < s.length; i++) { const c = VAL[s[i]]; if (c < 0) { if (s[i] === 61 || s[i] === 10 || s[i] === 13) continue; done = true; break; } if (at === b.length) { done = true; break; } acc = ((acc << 6) | c) & 0xffffff; n += 6; if (n >= 8) { n -= 8; b[at++] = (acc >> n) & 255; } }
  }
  if (at < b.length) throw new UserError(CUT); if (hex(await crypto.subtle.digest("SHA-256", b)) !== tail[1]) throw new UserError(HURT); return { head, body: b };
}
/** -> what was saved, or null when the password is not the right one */
export async function unlock({ head, body }, pw) {
  const l = head.lock; if (!row(l) || !Number.isInteger(l.n) || l.n < 1e5 || l.n > 3e6 || typeof l.salt !== "string" || typeof l.iv !== "string") throw new UserError(HURT); let salt, iv; try { salt = un64(l.salt); iv = un64(l.iv); } catch { throw new UserError(HURT); }
  const k = await keyFor(pw, salt, l.n); try { return new Uint8Array(await crypto.subtle.decrypt({ name: "AES-GCM", iv }, k, body)); } catch { return null; }
}
/** The things in the file, for the rows of this page. -> {made, has: Map unit id -> what is in the file, odd: names this page does not know, bad: names that cannot be read} */
export function sort(b, us) {
  let o, rest; try { const n = new DataView(b.buffer, b.byteOffset).getUint32(0, true); if (n > b.length - 4) throw 0; o = JSON.parse(dec.decode(b.subarray(4, 4 + n))); rest = b.subarray(4 + n); if (!row(o) || !row(o.keys) || !row(o.dbs)) throw 0; } catch { throw new UserError(HURT); }
  const has = new Map(), odd = new Set(), bad = new Set(), name = (k) => String((row(o.names) && typeof o.names[k] === "string" && o.names[k]) || k).slice(0, 80), at = (u) => { if (!has.has(u.id)) has.set(u.id, NONE()); return has.get(u.id); };
  for (const [s, raw] of Object.entries(o.keys)) { const p = /^(read|view)-([0-9a-f]{16})$/.exec(s), k = p && PLACES[p[1]] + p[2], u = us.find((u) => (k ? u.more?.test(k) : u.keys.some((x) => short(x) === s))); if (!u) odd.add(name(s)); else { const key = k || u.keys.find((x) => short(x) === s); if (sound(u, key, raw)) at(u).k.set(key, raw); else bad.add(u.title || name(s)); } }
  for (const [s, v] of Object.entries(o.dbs)) { const u = us.find((u) => u.dbs.some((d) => short(d) === s)); if (!u) { odd.add(name(s)); continue; } try { const l = round(v, rest); if (!arr(l) || !l.every((x) => arr(x) && x.length === 2 && typeof x[0] === "string")) throw 0; if (isMine(u)) { const p = papers(l); if (!p) throw 0; if (p.odd) bad.add(`${p.odd.toLocaleString()} of ${u.title}`); if (p.by.size) at(u).d.set(u.dbs[0], rowsOf(p, [...p.by.keys()])); continue; } at(u).d.set(u.dbs.find((d) => short(d) === s), l); } catch { bad.add(u.title); } }
  for (const u of us) { const s = has.get(u.id); if (!s) continue; if (u.whole && bad.has(u.title)) has.delete(u.id); else if (u.keys.length > 1) s.k = new Map(u.keys.filter((k) => s.k.has(k)).map((k) => [k, s.k.get(k)])); } return { made: o.made, part: arr(o.part) && o.part.length === 2 && o.part.every((n) => Number.isInteger(n) && n > 0 && n < 1e4) && o.part[0] <= o.part[1] && o.part, has, odd: [...odd], bad: [...bad] };
}
/** Is this text of the kind that belongs under this key? */
function sound(u, k, raw) {
  if (typeof raw !== "string") return false; const v = parse(raw), h = HOW[k]; if (u.g.keep) return !!u.g.fits(v); if (h === "set" || h === "list") return arr(v); if (k === "pb-details") return row(v) && arr(v.list) && v.list.every(row); if (h || u.part === "drafts") return row(v);
  if (v === undefined && !/^[^{}[\]"<>]{0,80}$/.test(raw)) return false; /* a plain word, such as the name of a theme, is carried as it is */ try { labelOf(k, raw); return true; } catch { return false; }
}

/* ---------- In words ---------- */
const labelOf = (k, raw) => (NAMES[k] && k !== "pb-cv" && k !== "pb-cvs" && NAMES[k][0](parse(raw))) || "";
/** When it was changed last, as far as it says so itself. */
function newest(s) { let t = 0; for (const [, raw] of s.k) { const v = parse(raw); if (!row(v)) continue; for (const x of [v.at, v.back]) if (Number.isFinite(x) && x > 1e12) t = Math.max(t, x); for (const l of [v.bills, v.reg, v.log, v.rec]) if (arr(l)) for (const x of l) if (/^\d{4}-\d\d-\d\d/.test(x?.date)) t = Math.max(t, Date.parse(x.date.slice(0, 10) + "T12:00")); } return day(t); }
function tell(u, s, R) {
  if (none(s)) return "nothing"; if (u.g.keep) return u.g.about([...s.k.values()][0]).parts.join(", ") || "only your details"; if (u.more) return "your place in " + plural(s.k.size, "file");
  if (isMine(u)) { const p = minesOf(s); return !p ? "something that cannot be read" : `${p.by.size ? plural(p.by.size, "paper") : "no papers yet"}, ${p.lock ? "locked with a password" : "no password"}${!p.lock && p.more.length && join(p.more.map(([, x]) => x.d)).groups.length ? `, ${plural(join(p.more.map(([, x]) => x.d)).groups.length, "group")}` : ""}`; }
  if (u.id === "cv") { const n = cvs(s, R).list.length; return n ? plural(n, "resume") : "the example resume"; }
  const l = [...s.k].map(([k, v]) => { try { return labelOf(k, v); } catch { return "something that cannot be read"; } }), v = [...s.d.values()].flat();
  if (u.id === "board") l.push(...v.map(([k, x]) => `${k === "shared" ? "shared whiteboard" : "whiteboard"} with ${plural((x?.o || []).filter((o) => o && !o.del).length, "drawn thing")}`)); else if (u.id === "claim") l.push(`${plural(parse(v.find(([k]) => k === "claim")?.[1])?.bills?.length || 0, "bill")} with ${plural(v.filter(([k]) => k !== "claim").length, "file")}`); else if (u.id === "letterhead" && v.length) l.splice(0, 1, ...v.flatMap(([, x]) => (arr(x) ? x : [])).map((x) => `“\u2068${String(x?.name || "letterhead")}\u2069”`)); else if (v.length) l.push(plural(v.length, "record"));
  return [...new Set(l.filter(Boolean))].join(", ");
}
const bulk = (s) => { let n = 0; for (const [k, v] of s.k) n += enc.encode(k + v).length; const go = (v) => (v instanceof Blob ? v.size : ArrayBuffer.isView(v) || v instanceof ArrayBuffer ? v.byteLength : v && typeof v === "object" ? Object.entries(v).reduce((a, [k, x]) => a + (arr(v) ? 0 : k.length) + go(x), 0) : String(v ?? "").length); for (const [, v] of s.d) n += go(v); return n; };

/* ---------- Two of a kind ---------- */
const lc = (s) => String(s).trim().toLowerCase(), freeName = (l, n) => { let x = n, i = 2; while (l.some((y) => lc(y) === lc(x))) x = `${n} ${i++}`; return x; }, named = (x, n) => lc(x) === lc(n) || (lc(x).startsWith(lc(n) + " ") && /^\d+$/.test(lc(x).slice(lc(n).length + 1)));
/** The resumes in the two places where they are kept, as resumes.js reads them. */
function cvs(s, R) {
  const raw = s.k.get("pb-cvs"), v = parse(raw), ok = row(v) && v.v === 1 && arr(v.list) && v.list.length > 0 && v.list.every((x) => row(x) && typeof x.id === "string" && typeof x.name === "string" && row(x.d)), list = ok ? v.list.map((x) => ({ ...x })) : [], cv = parse(s.k.get("pb-cv")); let open = ok ? v.open : R.FIRST;
  if (row(cv)) { const { id, at, ...d } = cv, it = list.find((x) => x.id === id); if (it) { Object.assign(it, { d, at }); open = id; } else if (!R.example(cv) && !list.some((x) => R.body(x.d) === R.body(cv))) { const n = { id: typeof id === "string" && id ? id : list.some((x) => x.id === R.FIRST) ? uid() : R.FIRST, name: R.free(list, R.MINE), at, d }; list.push(n); open = n.id; } }
  if (!list.some((x) => x.id === open)) open = list[0]?.id || R.FIRST; return { list, open, bad: raw != null && !ok };
}
/** What would come of it. way: "here" or "file", for what differs in both. -> {k: Map key -> new text or null, d: Map database -> rows or null, added, twice: added beside one of the same name, clash: names of what differs} */
export function meet(u, a, f, way, R, toolName = (x) => x) {
  const r = { k: new Map(), d: new Map(), added: 0, twice: 0, clash: [] }, take = way === "file", whole = () => { r.clash.push(""); if (take) { for (const k of new Set([...a.k.keys(), ...f.k.keys()])) r.k.set(k, f.k.get(k) ?? null); for (const d of new Set([...a.d.keys(), ...f.d.keys()])) r.d.set(d, f.d.get(d) ?? null); } return r; }, name = (n) => { const m = freeName(names, n); if (m !== n) r.twice++; names.push(m); r.added++; return m; }; let names = [];
  if (isMine(u)) return meetMine(r, u, a, f, take);
  if (none(a)) { r.k = new Map(f.k); r.d = new Map(f.d); r.added = 1; return r; }
  if (u.id === "cv") {
    const x = cvs(a, R), y = cvs(f, R); if (x.bad || y.bad) return whole(); if (!y.list.length) return r; if (!x.list.length) { r.k = new Map(f.k); r.added = y.list.length; return r; } names = x.list.map((c) => c.name); const l = [...x.list];
    for (const c of y.list) if (!x.list.some((z) => named(z.name, c.name) && R.body(z.d) === R.body(c.d))) l.push({ id: l.some((z) => z.id === c.id) ? uid() : c.id, name: name(c.name), at: c.at, d: c.d }); if (!r.added) return r;
    const it = l.find((z) => z.id === x.open); r.k.set("pb-cvs", J({ v: 1, open: x.open, list: l.map(({ id, name, at, d }) => ({ id, name, at, d })) })); r.k.set("pb-cv", J({ ...it.d, at: it.at, id: it.id })); return r;
  }
  if (u.id === "details") { // people: the same one is skipped, one that differs comes beside the other with a number
    const [x, y] = [a, f].map((s) => parse(s.k.get("pb-details"))), body = (p) => J([Object.entries(p.f || {}).sort(), !!p.same, (arr(p.own) ? p.own : []).map((z) => [z?.t, z?.v])]), call = (p) => String(p.who || "Me"); if (!row(x) || !arr(x.list) || !x.list.every(row)) return whole(); names = x.list.map(call); const l = [...x.list];
    for (const p of y.list) if (!x.list.some((z) => named(call(z), call(p)) && body(z) === body(p))) l.push({ ...p, id: l.some((z) => z.id === p.id) ? uid() : p.id, who: name(call(p)) }); if (r.added) r.k.set("pb-details", J({ ...x, list: l })); return r;
  }
  if (u.id === "recipes") {
    const [x, y] = [a, f].map((s) => parse(s.k.get("pb-recipes")) ?? {}), [p, q] = [a, f].map((s) => { const m = parse(s.k.get("pb-steps")); return { m: row(m) ? m : {}, hide: arr(m?.hide) ? m.hide : [], last: row(m?.last) ? m.last : {}, pin: arr(m?.pin) ? m.pin : [] }; }); if (!row(x) || !row(y)) return whole(); if (!Object.keys(x).length) { r.k = new Map(f.k); r.added = Object.keys(y).length; return r; }
    names = Object.keys(x); const was = [...names], l = Object.entries(x), hide = [...p.hide], pin = [...p.pin], last = Object.entries(p.last); for (const [n, s] of Object.entries(y)) if (!was.some((z) => named(z, n) && J(x[z]) === J(s))) { const m = name(n); l.push([m, s]); if (q.hide.includes(n)) hide.push(m); if (q.pin.includes(n)) pin.push(m); if (Number.isFinite(q.last[n])) last.push([m, q.last[n]]); }
    if (r.added) { r.k.set("pb-recipes", J(Object.fromEntries(l))); if (f.k.has("pb-steps")) r.k.set("pb-steps", J({ ...p.m, hide, last: Object.fromEntries(last), ...(pin.length && { pin }) })); } return r;
  }
  for (const [k, raw] of u.whole && !HOW[u.keys[0]] ? [] : f.k) {
    const was = a.k.get(k); if (was === raw) continue; if (was == null) { r.k.set(k, raw); r.added++; continue; } let h = HOW[k], x = parse(was), y = parse(raw); if (h === "sets") { if (!u.g.fits(x) || !u.g.fits(y)) return whole(); } else if (h === "set" || h === "list" ? !arr(x) || !arr(y) : h && (!row(x) || !row(y))) h = "";
    if (h === "set") { const l = y.filter((v) => typeof v === "string" && !x.includes(v)); if (l.length) { r.k.set(k, J([...x, ...l].slice(0, k === "pb-rec" ? Math.max(8, x.length) : undefined))); if (k !== "pb-rec" || x.length < 8) r.added += k === "pb-rec" ? Math.min(l.length, 8 - x.length) : l.length; else r.k.delete(k); } }
    else if (h === "list" || h === "sets") { const X = h === "sets" ? x.sets : x, Y = h === "sets" ? y.sets : y, bare = ({ id, name, at, ...v }) => J(v), l = [...X]; names = X.map((v) => v?.name ?? ""); for (const v of Y) if (row(v) && !X.some((z) => row(z) && named(z.name, v.name) && bare(z) === bare(v))) l.push({ ...v, ...(v.id != null && l.some((z) => z?.id === v.id) && { id: uid() }), name: name(String(v.name ?? "")) }); if (l.length > X.length) r.k.set(k, J(h === "sets" ? { ...x, sets: l } : l)); }
    else if (h === "map") { const m = new Map(Object.entries(x)); let n = 0; for (const [i, v] of Object.entries(y)) if (!m.has(i)) { m.set(i, v); n++; r.added++; } else if (J(m.get(i)) !== J(v)) { r.clash.push(k === "pb-last" ? toolName(i) : k === "pdfbachat.signature" ? (i === "sign" ? "signature" : "initials") : i); if (take) { m.set(i, v); n++; } } if (n) r.k.set(k, J(Object.fromEntries(m))); }
    else { r.clash.push(u.more ? "" : labelOf(k, raw)); if (take) r.k.set(k, raw); }
  }
  return u.whole && !HOW[u.keys[0]] ? whole() : r;
}

/* ---------- Writing, all of it or nothing ---------- */
const FULL = "full", openDb = (name) => new Promise((ok, no) => { const q = indexedDB.open(name, 1), t = setTimeout(() => no(new Error("held")), 5000); q.onupgradeneeded = () => q.result.createObjectStore("kv"); q.onerror = () => { clearTimeout(t); no(q.error); }; q.onsuccess = () => { clearTimeout(t); ok(q.result); }; });
/** The records of one database in one go: either all of them change or none. */
async function setDb(name, l) {
  if (!l) return new Promise((ok, no) => { const q = indexedDB.deleteDatabase(name), t = setTimeout(() => no(new Error("held")), 5000); q.onsuccess = () => { clearTimeout(t); ok(); }; q.onerror = () => { clearTimeout(t); no(q.error); }; });
  const d = await openDb(name); try { await new Promise((ok, no) => { const t = d.transaction("kv", "readwrite"), s = t.objectStore("kv"); s.clear(); for (const [k, v] of l) s.put(v, k); t.oncomplete = ok; t.onabort = t.onerror = () => no(t.error || FULL); }); } finally { d.close(); }
}
/** Single records of a database, all or none. undefined takes one away. */
async function patch(name, l) { const d = await openDb(name); try { await new Promise((ok, no) => { const t = d.transaction("kv", "readwrite"), s = t.objectStore("kv"); for (const [k, v] of l) v === undefined ? s.delete(k) : s.put(v, k); t.oncomplete = ok; t.onabort = t.onerror = () => no(t.error || FULL); }); } finally { d.close(); } }
/** Adds papers beside those that are here, which are not read. Undo takes away only what was put, and only if nobody changed it since. */
async function putMine(name, l) {
  const get = async () => new Map(await rows([name, "kv"])), was = await get(), fresh = !was.size, old = await held(l.filter(([k]) => was.has(k)).map(([k]) => [k, was.get(k)])), line = (m, k) => { const v = m.get(k); return v === undefined ? "" : k === "meta" ? markLock(v.lock) : k[0] === "d" ? markD(v) : v.d ? markD(v.d) : markF(v); }, sent = new Map(l), lock = markLock((sent.get("meta") || was.get("meta"))?.lock); await patch(name, l);
  return async () => {
    const now = await get(), at = [...now.keys()]; if (l.some(([k]) => line(now, k) !== line(sent, k)) || markLock(now.get("meta")?.lock) !== lock || (sent.has("meta") && at.some((k) => k[0] !== "t" && !sent.has(k) && !was.has(k)))) return false;
    if (fresh) await setDb(name, null); else { const back = new Map(old()); await patch(name, l.map(([k]) => [k, back.get(k)])); } return true;
  };
}
function setKeys(l) { const b = box(); for (const [k, v] of l) if (v == null) b.removeItem(k); for (const [k, v] of l) if (v != null) b.setItem(k, v); for (const [k, v] of l) if ((b.getItem(k) ?? null) !== (v ?? null)) throw new Error("not kept"); }
/** Files of a database can go with their record, so their bytes are held here. */
async function held(l) { const bits = Object.assign([], { n: 0 }), v = await flat(l, bits), b = new Uint8Array(bits.n); let at = 0; for (const x of bits) { b.set(x, at); at += x.length; } return () => round(v, b); }
const roomFor = (n) => { if (n <= 0) return true; const b = box(); try { b.setItem("pb-probe", "x".repeat(n)); return true; } catch { return false; } finally { b.removeItem("pb-probe"); } };
/** k, d: what to write. Gives back undo(), which leaves alone what was changed since and names it. Throws FULL or BLOCKED, and then everything is as before. */
export async function write(k, d) {
  const b = box(), old = [...k].map(([x]) => [x, b.getItem(x)]), oldD = [], put = new Map(), len = (l) => l.reduce((a, [x, v]) => a + (v == null ? 0 : x.length + v.length), 0); if (!roomFor(len([...k]) - len(old))) throw FULL;
  const mine = [...d].find(([, v]) => v?.put); if (mine) (d = new Map(d)).delete(mine[0]);
  for (const [n, v] of d) { const l = await rows([n, "kv"]); oldD.push([n, l.length ? await held(l) : null]); put.set(n, v && (await held(v))); }
  const e = (d.size || mine) && (await navigator.storage?.estimate?.().catch(() => null)); if (e?.quota && bulk({ k: new Map(), d: mine ? new Map([...d, mine]) : d }) > e.quota - e.usage) throw FULL;
  const done = []; let mineBack; try { if (mine) mineBack = await putMine(mine[0], mine[1].put); for (const [n] of d) { done.push(n); await setDb(n, put.get(n)?.()); } setKeys([...k]); } catch (x) {
    console.warn(x?.message || x); try { for (const [i] of k) b.removeItem(i); setKeys(old); } catch (y) { console.error(y); } await mineBack?.().catch((y) => console.error(y)); for (const [n, v] of oldD) if (done.includes(n)) await setDb(n, v?.()).catch((y) => console.error(y)); throw x === FULL || /quota|full/i.test(`${x?.name} ${x?.message}`) ? FULL : BLOCKED;
  }
  return async () => {
    const left = [], back = []; for (const [i, v] of old) if ((b.getItem(i) ?? null) === (k.get(i) ?? null)) back.push([i, v]); else left.push(i); setKeys(back);
    for (const [n, v] of oldD) { const now = await rows([n, "kv"]), s = (l) => ({ k: new Map(), d: new Map(l?.length ? [[n, l]] : []) }); if (await same(s(now), s(put.get(n)?.()))) await setDb(n, v?.()); else left.push(n); } if (mineBack && !(await mineBack())) left.push(mine[0]); return left;
  };
}

/* ---------- The page ---------- */
async function mount(root, tool, all = []) {
  const R = await import("./resumes.js"), us = units(), base = document.documentElement.dataset.base, toolName = (id) => all.find((t) => t.id === id)?.name || cap(String(id).replace(/-/g, " ")), T = (u, s) => u.title || cap([...(s?.k || [])].map(([k, v]) => { try { return labelOf(k, v); } catch { return ""; } })[0] || u.id);
  forgetVisit(); let now = new Map(), shut = [], side = "", working = false, file = null, turn = 0, undo = null; const off = new Set(us.filter((u) => u.part === "own").map((u) => u.id)), pick = {}, wait = (ms) => new Promise((r) => setTimeout(r, ms));
  const big = (id, a, b) => el("button", { type: "button", "aria-pressed": "false", "data-s": id, onclick: () => go(id) }, el("b", {}, a), b), oldSay = el("span", {}, "Save a file"), oldB = big("old", "The old one", oldSay), newB = big("new", "The new one", el("span", {}, "Open the file")), two = el("div.mov-two", { role: "group", "aria-labelledby": "mov-q" }, oldB, newB);
  const bad = el("p.bad", { role: "alert", hidden: true }), body = el("div"), m = meter(), sum = el("p", { role: "status" }), act = el("button.btn", { type: "button", onclick: () => (side === "old" ? save() : putIn()) }), runBox = el("section.step.run", { hidden: true }, sum, el("p.acts", {}, act), m.box), res = el("div.plate.out.mov-out", { hidden: true });
  root.append(el("div.plate.work.mov", {}, el("section.step", {}, el("h2", { id: "mov-q" }, "Is this the old device or the new one?"), two, bad), el("section.step", { hidden: true }, body), runBox), res); const part = body.parentNode;
  const bar = (on) => { runBox.hidden = !on; busy(on); }; // busy keeps the bar with the button on the screen
  const has = (u) => now.has(u.id) && !none(now.get(u.id)) && !(isMine(u) && minesOf(now.get(u.id))?.by.size === 0), calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches;
  async function look() { const v = new Map(), no = []; await Promise.all(us.map(async (u) => { try { v.set(u.id, await here(u)); } catch (e) { if (typeof e !== "string") console.error(e); no.push(u); } })); return [v, no]; }

  /* The old one */
  const lockT = el("input", { type: "checkbox", id: "mov-lock", onchange: () => { lockT.mine = true; face(); } }), pwI = el("input", { type: "password", id: "mov-pw", autocomplete: "new-password", spellcheck: "false", "aria-describedby": "mov-lost", oninput: () => { pwBad.hidden = true; } }), pwBad = el("p.bad", { role: "alert", hidden: true }), openSay = el("p", { role: "status" });
  const eye = (i) => { const b = el("button.btn.ghost", { type: "button", "aria-pressed": "false", onclick: () => { const on = i.type === "password"; i.type = on ? "text" : "password"; b.textContent = on ? "Hide" : "Show"; b.setAttribute("aria-pressed", String(on)); } }, "Show"); return b; };
  const pwBox = el("div", {}, el("div.mov-pw", {}, el("div.fld", {}, el("label", { for: "mov-pw" }, "Password for the file"), pwI), eye(pwI)), el("p.small", { id: "mov-lost" }, "Use at least 8 characters. You type it on the new device. If it is lost, this file cannot be opened by anyone, and you save a new one here."), pwBad), lock = el("div.mov-lock", {}, el("label", { for: "mov-lock" }, lockT, "Lock the file with a password"), openSay, pwBox);
  const chosen = () => us.filter((u) => has(u) && !off.has(u.id));
  const safe = (u) => isMine(u) && locked(now.get(u.id)), partsOf = (l) => { const u = l.find(isMine); return u ? share(now.get(u.id), l.reduce((a, x) => a + (x === u ? 0 : bulk(now.get(x.id))), 0)) : { files: [[]], over: 0 }; };
  function face() {
    const l = chosen(), own = l.filter((u) => u.part === "own" && !safe(u)), all = l.length > 0 && l.every(safe), parts = partsOf(l).files.length; if (!lockT.mine) lockT.checked = own.length > 0; pwBox.hidden = !lockT.checked; openSay.hidden = lockT.checked; openSay.className = own.length ? "bad" : "small"; openSay.textContent = own.length ? `Without a password, anyone who gets the file can read: ${own.map((u) => low(T(u, now.get(u.id)))).join(", ")}.` : all ? "Your papers are locked already, with the password of My papers." : "Without a password, anyone who gets the file can read what is ticked.";
    act.textContent = parts > 1 ? `Save file 1 of ${parts}` : "Save one file"; act.disabled = working || !l.length; sum.textContent = l.length ? `${plural(l.length, "thing")}, ${inKb(l.reduce((a, u) => a + bulk(now.get(u.id)), 0))}${parts > 1 ? `. That is a lot, so it is saved as ${parts} files, one after the other` : ""}` : "Nothing is ticked.";
  }
  const line = (u) => { const s = now.get(u.id), t = tell(u, s, R), n = T(u, s), i = el("input", { type: "checkbox", "data-u": u.id, checked: !off.has(u.id), onchange: () => { i.checked ? off.delete(u.id) : off.add(u.id); res.hidden = true; face(); } }); return el("li", {}, el("label", {}, i, el("b", { dir: "auto" }, n), el("em", {}, inKb(bulk(s))), lc(t) !== lc(n) && el("i", {}, cap(t) + (safe(u) ? ". They stay locked, and the new device asks for the same password" : "")))); };
  async function left() {
    const l = []; for (const g of shelf().groups) if (STAY[g.id]) try { const p = await g.read(); if (p.length) l.push([...STAY[g.id], p.join(", ")]); } catch { /* blocked: said above */ }
    for (const k in KEYSTAY) for (const s of ["localStorage", "sessionStorage"]) try { if (window[s].getItem(k) != null && !l.some((x) => x[0] === KEYSTAY[k][0])) l.push(KEYSTAY[k]); } catch { /* blocked */ } return l;
  }
  async function drawOld(me) {
    const l = us.filter(has), no = await left(); if (me !== turn) return; const f = document.activeElement?.dataset?.u;
    if (!l.length) body.replaceChildren(el("p", {}, "Nothing is kept here yet, so there is nothing to save. What you make with the tools here is kept in this browser, and can be moved later."));
    else body.replaceChildren(el("p", {}, "Tick what goes into the file. It is saved on this device. Nothing is sent anywhere."), ...PARTS.flatMap(([id, name]) => { const v = l.filter((u) => u.part === id); return v.length ? [el("h3", {}, name), id === "own" && el("p.small", {}, "Tick these only if you keep the file to yourself."), el("ul.mov-list.mov-pick", {}, v.map(line))].filter(Boolean) : []; }), lock);
    if (no.length) body.append(el("h3", {}, "Not in the file"), el("ul.mov-list.mov-stay", {}, no.map(([n, why]) => el("li", {}, el("b", {}, n), el("i", {}, why))))); bar(l.length > 0); if (f) body.querySelector(`[data-u="${CSS.escape(f)}"]`)?.focus(); face();
  }
  const fileName = (t) => `${t}, ${day(Date.now())}.txt`;
  /** more: {i, files, pw, lock} when My papers are too many for one file, and the next one is wanted. */
  async function save(more) {
    if (working) return; const pw = more ? more.pw : lockT.checked ? pwI.value : ""; if (!more && lockT.checked && !pw) { pwBad.textContent = "Type a password, or untick the lock."; pwBad.hidden = false; return pwI.focus(); }
    if (pw && [...pw].length < 8) { pwBad.textContent = "Use at least 8 characters."; pwBad.hidden = false; return pwI.focus(); } // only for a new file: one that was locked with less still opens
    working = true; face(); res.hidden = true; try {
      m.set(0.1, "Reading what is kept here…"); const l = []; for (const u of more ? us.filter(isMine) : chosen()) { const s = await here(u); if (!none(s)) l.push([u, s]); } if (!l.length) throw new UserError("What was ticked is no longer here. Look at the list again."); const at = l.findIndex(([u]) => isMine(u)); let run = more, over = 0, odd = 0;
      if (at >= 0) {
        const [u, s] = l[at], p = minesOf(s); if (!p) throw new UserError("My papers could not be read. Untick them, or close other tabs of this site and try again."); if (!run) { const f = share(s, l.reduce((a, y) => a + (y[0] === u ? 0 : bulk(y[1])), 0)); over = f.over; odd = p.odd; run = { i: 0, files: f.files, pw, lock: markLock(p.lock) }; }
        const ids = run.files[run.i]; if (more && (markLock(p.lock) !== run.lock || !ids.every((id) => p.by.has(id)))) throw new UserError("My papers changed since the first file. Save all the files again from the start."); if (ids.length) l[at] = [u, { k: new Map(), d: new Map([[u.dbs[0], rowsOf(p, ids)]]) }]; else l.splice(at, 1);
      }
      if (!l.length) throw new UserError(over ? "What is ticked is too large for a file. Open My papers, save it from there and send it on its own." : "What was ticked could not be read."); const all = run?.files.length || 1, no = (run?.i || 0) + 1, x = await pack(l, pw, (p, t) => m.set(p, t), all > 1 && [no, all]), n = l.length - x.left.length; if (!n) throw new UserError("This browser did not let these be read. Close other tabs of this site and try again.");
      const name = fileName(all > 1 ? `my settings ${no} of ${all}` : "my settings"), next = no < all && (() => save({ ...run, i: no })), f = new File([x.blob], name, { type: "text/plain" }), own = l.some(([u, s]) => u.part === "own" && !(isMine(u) && locked(s))); m.done(); download(x.blob, name); const can = navigator.canShare?.({ files: [f] }), hd = el("b", { tabindex: "-1", role: "heading", "aria-level": "2" }, "Saved");
      res.replaceChildren(...[el("div.verdict", {}, hd, el("span", {}, `${all > 1 ? `File ${no} of ${all}` : `${plural(n, "thing")} in one file`}, ${size(x.blob.size)}${pw ? ", locked" : ""}`)), x.left.length && el("p.bad", {}, `Not in the file, because it could not be read: ${x.left.map((u) => u.title).join(", ")}.`), odd > 0 && el("p.bad", {}, `${plural(odd, "paper")} in My papers could not be read, so not in the file.`), over > 0 && el("p.bad", {}, `${plural(over, "paper")} in My papers ${over === 1 ? "is" : "are"} larger than ${size(HUGE)} and not in the file. Open My papers, save ${over === 1 ? "it" : "them"} from there and send ${over === 1 ? "it" : "them"} one by one.`), el("p", {}, el("b", {}, name)), all > 1 && el("p", {}, next ? `Your papers need ${all} files. Now save the next one.` : `That was the last of the ${all} files.`), next && el("p.acts", {}, el("button.btn", { type: "button", onclick: next }, `Save file ${no + 1} of ${all}`)),
        el("p.acts", {}, can && el("button.btn" + (next ? ".ghost" : ""), { type: "button", onclick: () => navigator.share({ files: [f] }).catch((e) => { if (e?.name !== "AbortError") toast("Sharing did not work here. The file is in your Downloads."); }) }, "Share"), el("button.btn" + (can || next ? ".ghost" : ""), { type: "button", onclick: () => download(x.blob, name) }, "Save again")),
        el("p", {}, el("b", {}, "Everything is still here, too."), " Open this file on the other device, on this same page."), el("ol", {}, el("li", {}, "Send the file to the other device the way you send any file."), el("li", {}, "There, open this site and its page “Move to another device”."), el("li", {}, `Choose “The new one”, ${all > 1 ? `then the ${all} files, one after the other` : "then this file"}.${pw ? " Type the password." : ""}`)),
        el("p.note", {}, `This is a copy of today. The two devices do not stay the same afterwards.${own || !pw ? " When you are done, delete the file from Downloads and from the messages you sent it with." : ""}`)].filter(Boolean)); res.hidden = false; hd.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
    } catch (e) { if (typeof e !== "string" && !(e instanceof UserError)) console.error(e); m.fail(e === BLOCKED ? new UserError("This browser did not let these be read. Close other tabs of this site and try again.") : e, false); } working = false; face();
  }

  /* The new one */
  const dz = dropzone({ accept: ".txt,.json,text/plain,application/json", raw: true, label: "Choose the file", onfiles: ([x]) => take(x.file) }), key = el("div.mov-lock", { hidden: true }), list = el("div");
  const drawNew = () => { body.replaceChildren(...[!file && el("p", {}, "On the old device, open this page, choose “The old one” and save the file. Send it here, then choose it. Nothing changes until you have seen the list."), dz.box, el("p.small", {}, "In a private window, everything is forgotten again when the window is closed."), key, list].filter(Boolean)); bar(!!file); };
  async function take(f) {
    if (working) return; file = null; undo = null; key.hidden = true; list.replaceChildren(); res.hidden = true; bar(false); for (const k in pick) delete pick[k]; if (side !== "new") await go("new"); working = true; let x;
    list.replaceChildren(el("p", { role: "status" }, "Reading the file…")); try { x = await open(f); if (x.old) { const [g, raw] = x.old; file = { name: f.name, has: new Map([[g.id, { k: new Map([[g.key, raw]]), d: new Map() }]]), odd: [], bad: [], old: true }; } else if (!x.head.lock) file = { name: f.name, ...sort(x.body, us) }; } catch (e) { working = false; return no(e); }
    working = false; if (file) return compare(true); list.replaceChildren(); ask(x, f.name);
  }
  const no = (e) => { setTimeout(() => bar(false)); if (!(e instanceof UserError)) console.error(e); list.replaceChildren(el("p.bad", { role: "alert", dir: "auto" }, e instanceof UserError ? e.message : "This file could not be read. Nothing was put in.")); };
  function ask(x, name) {
    const i = el("input", { type: "password", id: "mov-key", autocomplete: "off", spellcheck: "false" }), err = el("p.bad", { role: "alert", hidden: true }), b = el("button.btn", { type: "submit" }, "Open");
    key.replaceChildren(el("form", { onsubmit: async (e) => { e.preventDefault(); if (working) return; err.hidden = true; const say = (t) => { err.textContent = t; err.hidden = false; i.focus(); i.select(); }; if (!i.value) return say("Type the password first."); working = true; b.disabled = true; b.textContent = "Opening…"; let r, bad; try { r = await unlock(x, i.value); if (r) file = { name, ...sort(r, us) }; } catch (z) { bad = z; } working = false; b.disabled = false; b.textContent = "Open"; if (bad) { key.hidden = true; return no(bad); } if (!r) return say("That password does not open this file. Look at capital letters and the language of the keyboard."); key.hidden = true; key.replaceChildren(); compare(true); } },
      el("p", {}, el("b", {}, "This file is locked."), " Type the password that was chosen on the old device."), el("div.mov-pw", {}, el("div.fld", {}, el("label", { for: "mov-key" }, "Password"), i), eye(i), b), err)); key.hidden = false; busy(true); i.focus();
  }
  /** What each thing in the file can do here. pick: what was chosen, by row. "none", "add" (what differs stays as it is here) or "file". */
  async function plan(v) {
    const l = []; for (const u of us) { const f = file.has.get(u.id); if (!f) continue; const a = v.get(u.id); if (!a) { l.push({ u, f, shut: true }); continue; } const eq = !none(a) && !isMine(u) && (await same(a, f)), r = eq ? null : meet(u, a, f, "here", R, toolName), n = r?.clash.length || 0; if (r?.stop) { l.push({ u, f, a, shut: r.stop }); continue; } const kind = eq || (!n && !r.added && !r.beside) ? "same" : none(a) ? "new" : n ? "differ" : "add"; l.push({ u, f, a, r, kind }); if (kind !== "same" && !(pick[u.id] && (pick[u.id] !== "add" || r.added || r.beside))) pick[u.id] = r.added || r.beside ? "add" : "none"; } return l;
  }
  const does = (x) => !x.shut && x.kind !== "same" && pick[x.u.id] !== "none";
  async function compare(first) {
    const me = ++turn; [now, shut] = await look(); if (me !== turn) return; const l = await plan(now); if (me !== turn) return; file.plan = l; drawNew(); const todo = l.filter((x) => !x.shut && x.kind !== "same"), twin = l.filter((x) => x.kind === "same"), fresh = todo.filter((x) => x.kind === "new"), two = l.filter((x) => x.shut || x.kind === "differ" || x.kind === "add").sort((a, b) => (b.kind === "differ") - (a.kind === "differ")), hd = el("h3", { tabindex: "-1" }, !l.length ? "Nothing in this file can be used here" : !todo.length && twin.length ? (file.put ? "The file you put in" : "Everything in this file is already here") : "What is in the file"), f0 = document.activeElement?.dataset?.f, made = day(file.made);
    list.replaceChildren(...[hd, el("p.small", { dir: "auto" }, `“\u2068${file.name}\u2069”${made ? `, saved on ${made}` : ""}${file.part && file.part[1] > 1 ? `, file ${file.part[0]} of ${file.part[1]}` : ""}${file.old ? ". It is a backup from one tool." : ""}`), todo.length > 0 && el("p", {}, "Nothing is written until you press the button."),
      file.odd.length > 0 && el("p.note", {}, "This page does not know these, so they are left out: ", ...bdi(file.odd), ". The file may come from a newer version of this site. Reload this page while you have internet, then choose the file again."), file.bad.length > 0 && el("p.bad", {}, "These could not be read, so they are left out: ", ...bdi(file.bad), "."),
      two.length > 0 && el("h3", {}, "In both places"), two.length > 0 && el("ul.mov-list.mov-cmp", {}, two.map(both)), fresh.length > 0 && (two.length > 0 || twin.length > 0) && el("h3", {}, "Not here yet"), fresh.length > 0 && el("ul.mov-list.mov-pick", {}, fresh.map(lone)),
      todo.length > 0 && twin.length > 0 && el("p.small", {}, "Already here, exactly the same: ", ...bdi(twin.map((x) => T(x.u, x.f))), ".")].filter(Boolean)); if (f0) list.querySelector(`[data-f="${CSS.escape(f0)}"]`)?.focus(); else if (first) { hd.focus({ preventScroll: true }); hd.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" }); } bar(todo.length > 0); count();
  }
  const bdi = (l) => l.flatMap((n, i) => [i ? ", " : "", el("bdi", {}, n)]);
  const theirs = (u, f) => (isMine(u) && locked(f) ? "They open with the password of the old device" : "");
  /** A thing that only the file has. */
  function lone({ u, f }) { const n = T(u, f), t = tell(u, f, R), d = newest(f), i = el("input", { type: "checkbox", "data-f": u.id, checked: pick[u.id] === "add", onchange: () => { pick[u.id] = i.checked ? "add" : "none"; count(); } }); return el("li", {}, el("label", {}, i, el("b", { dir: "auto" }, n), el("em", {}, inKb(bulk(f))), (lc(t) !== lc(n) || d) && el("i", {}, [lc(t) !== lc(n) && cap(t), d && `Last date: ${d}`, theirs(u, f)].filter(Boolean).join(". ")))); }
  function both(x) {
    const { u, f, a, r, kind } = x, name = T(u, f), id = "mov-r-" + u.id, one = (s) => { const d = newest(s), t = `${cap(tell(u, s, R))}, ${inKb(bulk(s))}`; return d ? `${t}. Last date: ${d}` : t; }, box = (v, t) => { const c = el("input", { type: "checkbox", "data-f": u.id, checked: pick[u.id] === v, onchange: () => { pick[u.id] = c.checked ? v : "none"; count(); } }); return el("label", {}, c, el("span", {}, t)); };
    const radio = (v, t) => { const c = el("input", { type: "radio", name: id, value: v, "data-f": u.id + v, checked: pick[u.id] === v, onchange: () => { pick[u.id] = v; count(); } }); return el("label", {}, c, el("span", {}, t)); }, many = r?.clash.filter(Boolean) || [], single = r?.clash.length === 1; let act;
    if (x.shut) act = [typeof x.shut === "string" ? el("p", {}, x.shut) : el("p.bad", {}, "This browser does not let this be read here, so it is left alone.")];
    else if (kind === "add") act = [box("add", !r.added ? "Add the groups and the times before the end" : `Add ${r.added === 1 ? "the one that is" : `the ${r.added.toLocaleString()} that are`} missing here`), r.twice > 0 && el("p.small", {}, `${plural(r.twice, "name")} ${r.twice === 1 ? "is" : "are"} taken here by something else. Both are kept, and the added one gets a number.`)];
    else act = [many.length > 0 && (isMine(u) || u.keys.length > 1 || HOW[u.keys[0]]) && el("p.small", {}, "Different in both: ", ...bdi(many.slice(0, 12)), many.length > 12 ? ` and ${many.length - 12} more` : "", "."), ...(r.added || r.beside ? [radio("add", `Add what is missing, keep ${single ? "the other one" : "the others"} as here`), radio("file", `Add what is missing, take ${single ? "the other one" : "the others"} from the file`), radio("none", "Change nothing")] : [radio("none", single ? "Keep the one here" : "Keep the ones here"), radio("file", single ? "Take the one from the file" : "Take the ones from the file")]), u.g.keep && el("p.small", {}, ["bills", "invoices", "dues"].includes(u.id) ? "The two are not mixed, because the totals would be wrong." : "The two are not mixed.")];
    return el("li", { role: "group", "aria-labelledby": id }, el("h4", { id, dir: "auto" }, name), el("div.mov-side", {}, el("span", {}, "In the file"), el("i", {}, [one(f), theirs(u, f)].filter(Boolean).join(". "))), el("div.mov-side", {}, el("span", {}, "Here"), el("i", {}, a ? one(a) : "Not known")), el("div.mov-do", {}, act.filter(Boolean)));
  }
  const lost = (l) => l.filter((x) => x.kind === "differ" && pick[x.u.id] === "file");
  function count() { const l = (file?.plan || []).filter(does), gone = lost(l); act.textContent = l.length ? "Put in what is ticked" : "Nothing is ticked"; act.disabled = working || !l.length; sum.replaceChildren(...(gone.length ? [el("b", {}, `This replaces what is here: ${few(gone.map((x) => (isMine(x.u) ? `${plural(x.r.old.length, "paper")} of My papers` : low(T(x.u, x.a)))))}. `), "You can undo it until you close this page. ", el("button.lnk", { type: "button", onclick: keepFirst }, "Save what is here first")] : [l.length ? `${plural(l.length, "thing")} to put in. ${l.some((x) => x.r?.away) ? "The groups in My papers here have no papers and are replaced. You can undo it until you close this page." : "Nothing here is lost."}` : "What is here stays as it is."])); }
  async function keepFirst() { if (working) return; try { const x = await pack(lost(file.plan.filter(does)).map((y) => [y.u, isMine(y.u) ? { k: new Map(), d: new Map([[y.u.dbs[0], rowsOf(minesOf(y.a), y.r.old)]]) } : y.a])); download(x.blob, fileName("before the change")); toast("Saved. This file opens on this page too. It has no password."); } catch (e) { toast(e instanceof UserError ? e.message : "It could not be saved."); } }
  const hushed = (l) => hush(l.map(({ u }) => ({ id: u.id, keep: u.g.keep, named: { list: u.keys, tab: [], more: u.more }, dbs: u.dbs, pages: u.pages })), true);
  async function putIn() {
    const l = (file?.plan || []).filter(does); if (working || !l.length) return; working = true; count(); body.inert = true; res.hidden = true; let err; const k = new Map(), d = new Map(), hold = () => { working = false; body.inert = false; };
    try {
      m.set(0.1, "Asking other tabs to stop saving…"); await hushed(l); m.set(0.4, "Looking again at what is here…");
      for (const x of l) { const a = await here(x.u); if (!(await pageSame(x.u, a, x.a))) throw new UserError("Something here changed in another tab just now, so nothing was put in. Look at the list again."); const r = meet(x.u, a, x.f, pick[x.u.id] === "file" ? "file" : "here", R, toolName); for (const [i, v] of r.k) k.set(i, v); for (const [i, v] of r.d) d.set(i, v); }
      m.set(0.6, "Putting it in…"); undo = await write(k, d); m.done(); live(k);
    } catch (e) { err = e; if (typeof e !== "string" && !(e instanceof UserError)) console.error(e); }
    hold(); if (err) { await compare(); return m.fail(err instanceof UserError ? err : new UserError(err === FULL ? "There is not enough room in this browser, so nothing was put in and all is as before. Untick the largest thing, or remove something under “Clear what this site saved”." : "This browser did not let it be saved, so nothing was put in. Close other tabs of this site and try again."), false); }
    const mine = l.map((x) => [x.u, T(x.u, x.f), pick[x.u.id]]), hd = el("b", { tabindex: "-1", role: "heading", "aria-level": "2" }, "Done"), back = el("button.btn.ghost", { type: "button", onclick: takeBack }, "Undo"); for (const i in pick) delete pick[i];
    res.replaceChildren(el("div.verdict", {}, hd, el("span", {}, `${plural(l.length, "thing")} from the file ${l.length === 1 ? "is" : "are"} here now`)), el("p.acts", {}, back), el("p.small", {}, "Undo works until you close or leave this page."), ...(file.part && file.part[1] > 1 ? [el("p", {}, el("b", {}, `This was file ${file.part[0]} of ${file.part[1]}.`), " Put in the others the same way. Choose the next one above.")] : []), el("ul.mov-links", {}, mine.map(([u, n]) => el("li", {}, el("b", { dir: "auto" }, n), u.pages.length ? u.pages.slice(0, 4).map((p) => el("a", { href: base + p + "/" }, toolName(p))) : u.id === "fav" ? el("a", { href: base }, "See them on the home page") : "Used by the tools by themselves"))),
      el("p.note", {}, "This is a copy from the day the file was saved. The two devices do not stay the same afterwards. When all is well here, delete the file.")); file.put = true; await compare(); file.put = false; res.hidden = false; hd.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
    async function takeBack() {
      if (working || !undo) return; working = true; back.disabled = true; let left, bad; try { await hushed(l); left = await undo(); live(k); } catch (e) { bad = true; console.error(e); } working = false; if (bad) { back.disabled = false; return toast("It could not be undone. Close other tabs of this site and try again."); } undo = null; const names = left.map((i) => us.find((u) => u.keys.includes(i) || u.dbs.includes(i) || u.more?.test(i))).filter((u, i, a) => u && a.indexOf(u) === i).map((u) => u.title || cap(short(u.keys[0] || u.id)));
      const h2 = el("b", { tabindex: "-1", role: "heading", "aria-level": "2" }, names.length ? "Undone, but for some" : "Undone"); res.replaceChildren(el("div.verdict" + (names.length ? ".mov-no" : ""), {}, h2, el("span", {}, names.length ? "" : "Everything here is as it was before")), ...(names.length ? [el("p", {}, `Changed since then, so left as it is now: ${names.join(", ")}.`)] : [])); await compare(); h2.focus({ preventScroll: true });
    }
  }
  /** Colours and letter size of this page follow at once. */
  function live(k) { const h = document.documentElement; if (k.has("pb-theme")) h.dataset.theme = box().getItem("pb-theme") || (matchMedia("(prefers-color-scheme:dark)").matches ? "dark" : "light"); for (const i of ["pb-size", "pb-look"]) if (k.has(i)) dispatchEvent(new StorageEvent("storage", { key: i })); }

  async function go(id) { if (working) return; side = id; res.hidden = true; m.done(); part.hidden = false; for (const b of [oldB, newB]) b.setAttribute("aria-pressed", String(b.dataset.s === id)); if (id === "old") return refresh(); if (file) return compare(); drawNew(); }
  async function refresh() {
    const me = ++turn, [v, no] = await look(); if (me !== turn) return; now = v; shut = no; const any = us.some(has); oldSay.textContent = any || no.length ? "Save a file" : "Nothing is kept here yet"; any || no.length ? oldB.after(newB) : newB.after(oldB);
    bad.hidden = !no.length; bad.textContent = no.length === us.length ? "This browser does not let this page keep or read anything. A private window or a setting that blocks site data can cause this. Nothing can be moved from or to here." : `This browser did not let this page read: ${no.map((u) => low(u.title || u.id)).join(", ")}. Close other tabs of this site and reload.`;
    if (side === "old") await drawOld(me); else if (side === "new" && file) await compare();
  }
  let soon; const again = () => { clearTimeout(soon); soon = setTimeout(() => (working ? again() : refresh()), 400); }; addEventListener("storage", (e) => { if (e.isTrusted && e.key !== "pb-probe") again(); }); // another tab changed something
  await refresh(); return { take: (fs) => { const f = fs[0]?.file || fs[0]; if (f) return take(f instanceof Blob ? f : new File([fs[0].blob], fs[0].name)); } };
}
export default { "move-device": { mount } };
