// My papers: a copy of everything in one file, and what is in such a copy. Two kinds: a plain ZIP that opens anywhere, and one locked with a password. No page and no storage here.
// The locked file: a line "my-papers-copy 1", then a head, then every file by itself, then the same head again and its length in 12 digits, so that damage at one end does not cost everything.
// A head: a line of JSON {lock: {n, salt, iv, test}, iv, size}, a line with its SHA-256, then the list of the papers, locked. Everything locked is AES-GCM, which also tells when a single byte was changed.
import { UserError } from "./core.js";
import { crc32, inflate } from "./own/zip.js";

export const LIST = "my-papers.json", APP = "pdfbachat-mine", END = ".mypapers";
const SIGN = "my-papers-copy ", V = 1, enc = new TextEncoder(), dec = new TextDecoder(), rnd = (n) => crypto.getRandomValues(new Uint8Array(n)), MOST = 1e8;
const b64 = (b) => btoa(String.fromCharCode(...new Uint8Array(b))), un64 = (t) => Uint8Array.from(atob(t), (c) => c.charCodeAt(0));
export const hashOf = async (b) => [...new Uint8Array(await crypto.subtle.digest("SHA-256", b))].map((x) => x.toString(16).padStart(2, "0")).join("");
const NEWER = "This copy was made by a newer version of this page. Load this page again while you are online, then add the copy again. Nothing here was changed.", HURT = "This copy is damaged or cut off, and its list of papers cannot be read. Nothing here was changed. If you have the copy in another place, try that one.";
const row = (x) => !!x && typeof x === "object" && !Array.isArray(x), entries = (v) => (Array.isArray(v?.papers) ? v.papers.slice(0, 5000).filter(row) : null);

/* ---------- Locked ---------- */
/** papers: [{...details, blob(): the file, old: [the same], words, groups: [names], soon: its own period}]. rest: {groups: all names, soon}, which an older page does not read. key and lock: as in My papers. -> Blob. said(0..1) */
export async function lockedCopy(papers, key, lock, said, rest = {}) {
  const parts = [], l = []; let at = 0;
  const put = async (b) => { const iv = rnd(12), x = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, b), r = { at, n: x.byteLength, iv: b64(iv) }; at += r.n; parts.push(new Blob([x])); return r; };
  for (const [i, { blob, old = [], words, ...d }] of papers.entries()) {
    said(i / papers.length); const o = { ...d, old: [], file: await put(await (await blob()).arrayBuffer()) };
    for (const { blob: b, ...e } of old) o.old.push({ ...e, file: await put(await (await b()).arrayBuffer()) }); if (words) o.words = await put(enc.encode(JSON.stringify(words))); l.push(o);
  }
  const iv = rnd(12), list = await crypto.subtle.encrypt({ name: "AES-GCM", iv }, key, enc.encode(JSON.stringify({ app: APP, v: V, made: Date.now(), ...rest, papers: l })));
  const one = JSON.stringify({ lock: { n: lock.n, salt: b64(lock.salt), iv: b64(lock.iv), test: b64(lock.test) }, iv: b64(iv), size: list.byteLength, all: at }), head = new Blob([one, "\n", await hashOf(enc.encode(one)), "\n", list]);
  return new Blob([SIGN + V + "\n", head, ...parts, head, String(head.size).padStart(12, "0")], { type: "application/octet-stream" });
}
/** The head that starts at `from`, or null when a byte of it is wrong. */
async function headAt(f, from) {
  const t = new Uint8Array(await f.slice(from, from + 4096).arrayBuffer()), a = t.indexOf(10), b = t.indexOf(10, a + 1); if (a < 0 || b < 0 || (await hashOf(t.slice(0, a))) !== dec.decode(t.subarray(a + 1, b))) return null;
  try { const h = JSON.parse(dec.decode(t.subarray(0, a))), k = h.lock; if (!(k.n >= 1e5 && k.n <= 5e6)) return null; return { lock: { n: k.n, salt: un64(k.salt), iv: un64(k.iv), test: un64(k.test) }, iv: un64(h.iv), from: from + b + 1, size: h.size, all: h.all }; } catch { return null; }
}
/** null when it is not such a file. Else {open(keyFor, password) -> what copy() gives, or null for a wrong password} */
export async function openLocked(f) {
  const s = dec.decode(await f.slice(0, 40).arrayBuffer()), m = /^my-papers-copy (\d+)\n/.exec(s); if (!m && !f.name?.toLowerCase().endsWith(END)) return null; if (m && +m[1] > V) throw new UserError(NEWER);
  const first = SIGN.length + 2, heads = [await headAt(f, first)], n = f.size > 12 ? dec.decode(await f.slice(f.size - 12).arrayBuffer()) : ""; if (/^\d{12}$/.test(n) && +n < f.size) heads.push(await headAt(f, f.size - 12 - n)); const good = heads.filter(Boolean); if (!good.length) throw new UserError(HURT);
  return { async open(keyFor, pw) {
    const h = good[0], key = await keyFor(pw, h.lock); try { await crypto.subtle.decrypt({ name: "AES-GCM", iv: h.lock.iv }, key, h.lock.test); } catch { return null; }
    let v; for (const x of good) try { v = JSON.parse(dec.decode(await crypto.subtle.decrypt({ name: "AES-GCM", iv: x.iv }, key, await f.slice(x.from, x.from + x.size).arrayBuffer()))); break; } catch { /* the other head may be whole */ }
    const l = entries(v); if (!l) throw new UserError(HURT); if (v.v > V) throw new UserError(NEWER);
    const start = first + (heads[0] ? heads[0].from - first + heads[0].size : +n), part = async (p) => { if (!row(p) || !(p.n >= 16 && p.n <= MOST * 1.2)) throw new Error("damaged"); const b = await f.slice(start + p.at, start + p.at + p.n).arrayBuffer(); return crypto.subtle.decrypt({ name: "AES-GCM", iv: un64(p.iv) }, key, b); };
    return { made: +v.made || 0, groups: v.groups, soon: v.soon, cut: f.size < start + (h.all || 0), papers: l, read: async (p) => new Blob([await part(p.file)]), words: async (p) => (p.words ? JSON.parse(dec.decode(await part(p.words))) : null) };
  } };
}

/* ---------- Plain ZIP ---------- */
/** papers as above, each with path. The list comes first in the ZIP, so that a ZIP that is cut off still says what is in it. */
export async function zipCopy(papers, said, rest = {}) {
  const { packZip } = await import("./own/unzip.js"), parts = [], l = []; let room = 3e6;
  for (const [i, { blob, old = [], words, ...d }] of papers.entries()) {
    said((i / papers.length) * 0.5); parts.push({ path: d.path, blob: await blob() }); const o = { ...d }; if (old.length) o.old = []; for (const { blob: b, ...e } of old) { parts.push({ path: e.path, blob: await b() }); o.old.push(e); }
    if (words) { const n = enc.encode(JSON.stringify(words)).length; if ((room -= n) > 0) o.words = words; } l.push(o);
  }
  parts.unshift({ path: LIST, blob: new Blob([JSON.stringify({ app: APP, v: V, made: Date.now(), ...rest, papers: l }, null, 1)], { type: "application/json" }) });
  return packZip(parts, { progress: (p) => said(0.5 + p / 2) });
}
/** A ZIP without its end: goes from file to file from the start. */
async function walk(f) {
  const l = []; let p = 0;
  for (;;) {
    const v = new DataView(await f.slice(p, p + 30).arrayBuffer()); if (v.byteLength < 30 || v.getUint32(0, true) !== 0x04034b50) break; const way = v.getUint16(8, true), crc = v.getUint32(14, true), packed = v.getUint32(18, true), size = v.getUint32(22, true), nl = v.getUint16(26, true), from = p + 30 + nl + v.getUint16(28, true), path = dec.decode(await f.slice(p + 30, p + 30 + nl).arrayBuffer());
    if (v.getUint16(6, true) & 8 || packed === 0xffffffff) break; l.push({ path, size, async get() { const b = new Uint8Array(await f.slice(from, from + packed).arrayBuffer()), r = b.length === packed && size <= MOST ? (way ? await inflate(b, size) : b) : null; if (!r || r.length !== size || crc32(r) !== crc) throw new Error("damaged"); return new Blob([r]); } }); p = from + packed;
  }
  return l;
}
/** null when the ZIP is not such a copy: then it is a file like any other. folders: the names of the kinds, which begin the paths in a copy. */
export async function openZipCopy(f, folders) {
  let l, cut = false; try { const z = await (await import("./own/unzip.js")).openZip(f); l = z.list.map((it) => ({ path: it.path, size: it.size, get: async () => { const r = await z.read(it); return r instanceof Blob ? r : r.blob || new Blob([r.data || r]); } })); } catch { cut = true; l = await walk(f).catch(() => []); }
  const at = l.find((x) => x.path === LIST), ours = cut && l.length > 0 && (at || Object.values(folders).some((n) => l[0].path.startsWith(n + "/"))); if (!at && !ours) return null; if (at?.size > 2e7) return null;
  let v = null; if (at) try { v = JSON.parse(await (await at.get()).text()); } catch { l = l.filter((x) => x.path !== LIST); } if (v && v.app !== APP) return null; if (v?.v > V) throw new UserError(NEWER);
  // Without the list, the folders say the kind and the names are those of the files.
  const by = new Map(l.map((x) => [x.path, x])), papers = entries(v)?.filter((p) => typeof p.path === "string") || (ours || (at && !v) ? l.filter((x) => x.path !== LIST && x.path.includes("/")).map((x) => ({ path: x.path, name: x.path.split("/").pop(), kind: Object.keys(folders).find((k) => x.path.startsWith(folders[k] + "/")) || "other" })) : null); if (!papers) return null;
  return { made: +v?.made || 0, groups: v?.groups, soon: v?.soon, cut, bare: !v, papers, read: async (p) => { const x = by.get(p.path); if (!x || x.size > MOST) throw new Error("damaged"); return x.get(); }, words: async (p) => (row(p.words) ? p.words : null) };
}

/** Reads every file of a copy once and says which are whole. here(hash): is it here already. -> {fine: [paper with blob and hash], twice, same: [{hash, groups}] of those that are here, hurt: [names]}. The files themselves stay where they are until they are needed. */
export async function check(c, here, said) {
  const r = { fine: [], twice: [], same: [], hurt: [], old: 0 }, seen = new Set(), look = async (p) => { const b = await c.read(p), h = await hashOf(await b.arrayBuffer()); if (typeof p.hash === "string" && p.hash.length === 64 && p.hash !== h) throw new Error("damaged"); return h; };
  for (const [i, p] of c.papers.entries()) {
    said(i / c.papers.length); const name = typeof p.name === "string" && p.name ? p.name : "Paper"; let hash; try { hash = await look(p); } catch { r.hurt.push(name); continue; } if (here(hash) || seen.has(hash)) { r.twice.push(name); if (!seen.has(hash)) r.same.push({ hash, groups: p.groups }); continue; } seen.add(hash);
    const old = []; for (const e of (Array.isArray(p.old) ? p.old : []).filter(row)) try { old.push({ ...e, hash: await look(e) }); } catch { r.old++; } r.fine.push({ ...p, hash, old });
  }
  return r;
}
