// "Who is named in a digital signature?": reads the signatures of a PDF and shows, one card each, what is written in them: the name, who issued it, the times, what was added to the file later.
// It never says that a signature is good or bad. It does not check one either: no hash is compared, no list of issuers is asked, and the page says so in each card. The PDF is only read, never written. Look: seal.css.
import { L, el, openJs, openLib, render, out, download, drawLine, measure, plural, size, stem, uid } from "./core.js";
import { dropzone, dialog, meter, toast, busy } from "./ui.js";
import { button, job, viewRect, put } from "./kit.js";
import { dayWay } from "./langs.js";

/* ---------- ASN.1: the boxes in boxes a certificate is made of ---------- */
/** One box: {c: class 0 to 3, t: number, k: it holds boxes, s: start, b: start of what is inside, e: its end, z: end of the whole}. A length that is not given (80) ends at 00 00. */
function box(B, s, end = B.length, deep = 0) {
  if (deep > 60 || s + 2 > end) throw new Error("cut"); let i = s; const h = B[i++], c = h >> 6, k = !!(h & 32); let t = h & 31; if (t === 31) { t = 0; let x; do { if (i >= end || t > 1e6) throw new Error("cut"); x = B[i++]; t = t * 128 + (x & 127); } while (x & 128); }
  let n = B[i++]; if (n === 128) { if (!k) throw new Error("length"); const kids = []; let p = i; while (!(B[p] === 0 && B[p + 1] === 0)) { const x = box(B, p, end, deep + 1); kids.push(x); p = x.z; if (p + 2 > end) throw new Error("cut"); } return { B, c, t, k, s, b: i, e: p, z: p + 2, kids }; }
  if (n > 128) { let q = n & 127; if (q > 5 || i + q > end) throw new Error("length"); n = 0; while (q--) n = n * 256 + B[i++]; } if (n === undefined || i + n > end) throw new Error("cut"); return { B, c, t, k, s, b: i, e: i + n, z: i + n, deep };
}
const kids = (x) => { if (x.kids) return x.kids; const l = []; for (let p = x.b; p < x.e; ) { const y = box(x.B, p, x.e, (x.deep || 0) + 1); l.push(y); p = y.z; } return (x.kids = l); };
const inner = (x) => x.B.subarray(x.b, x.e), whole = (x) => x.B.subarray(x.s, x.z), same = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]), hex = (b, by = "") => Array.from(b, (v) => v.toString(16).padStart(2, "0")).join(by);
/** What is in an OCTET STRING, also one that comes in pieces. */
const octets = (x) => { if (!x.k) return inner(x); const l = kids(x).map(octets), r = new Uint8Array(l.reduce((n, y) => n + y.length, 0)); let p = 0; for (const y of l) { r.set(y, p); p += y.length; } return r; };
const oid = (x) => { const r = []; let n = 0; for (const v of inner(x)) { n = n * 128 + (v & 127); if (!(v & 128)) { if (!r.length) { const a = Math.min(2, Math.floor(n / 40)); r.push(a, n - a * 40); } else r.push(n); n = 0; } } return r.join("."); };
const ctx = (l, n) => l.find((x) => x.c === 2 && x.t === n);

/* ---------- Letters ---------- */
const dec = (n, b, o) => new TextDecoder(n, o).decode(b), utf = (b) => { try { return dec("utf-8", b, { fatal: true }); } catch { return null; } };
/** A text of a certificate. Old ones use other codes than they say, so UTF-8 is tried first where letters outside of English are found. */
const letters = (x) => { const b = octets(x); if (x.t === 30) return dec("utf-16be", b); if (x.t === 28) { let s = ""; for (let i = 0; i + 3 < b.length; i += 4) { const n = b[i] * 16777216 + (b[i + 1] << 16) + (b[i + 2] << 8) + b[i + 3]; s += n < 1114112 ? String.fromCodePoint(n) : "\ufffd"; } return s; } return utf(b) ?? dec("windows-1252", b); };
/** A text of the PDF itself. */
const words = (b) => (!b ? "" : b[0] === 254 && b[1] === 255 ? dec("utf-16be", b.subarray(2)) : b[0] === 255 && b[1] === 254 ? dec("utf-16le", b.subarray(2)) : (b.some((v) => v > 127) && utf(b)) || (L.pdf?.pdfDocEncodingDecode || ((x) => dec("windows-1252", x)))(b)).replace(/\u001b[^\u001b]{0,12}\u001b/g, "");
const HIDDEN = /[\u0000-\u001f\u007f-\u009f\u200b\u200e\u200f\u202a-\u202e\u2060-\u2069\ufeff]+/g;
/** For the screen: one line, no signs that turn the order of the letters round. */
const tidy = (s) => (s || "").replace(HIDDEN, " ").replace(/\s+/g, " ").trim(), tricky = (s) => /[\u200b\u202a-\u202e\u2066-\u2069]/.test(s || "");
/** The same name in another order, with other capitals or without accents. */
const plainName = (s) => tidy(s).normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(Boolean).sort().join(" ");

/* ---------- Times: {ms, y, mo, d, h, mi, off: minutes or null when none is given} ---------- */
const MONTH = "January February March April May June July August September October November December".split(" "), two = (n) => String(n).padStart(2, "0");
function moment(y, mo, d, h, mi, s, off) { const ms = Date.UTC(y, mo - 1, d, h, mi, s) - (off || 0) * 6e4; if (!(y > 0 && mo > 0 && mo < 13 && d > 0 && d < 32 && h < 25 && mi < 60) || new Date(Date.UTC(y, mo - 1, d)).getUTCDate() !== d || Number.isNaN(ms)) return null; return { ms, y, mo, d, h, mi, off }; }
const zone = (s) => { const m = /^([+-])(\d\d)'?(\d\d)?/.exec(s || ""); return m ? (m[1] === "-" ? -1 : 1) * (+m[2] * 60 + +(m[3] || 0)) : /^Z/i.test(s || "") ? 0 : null; };
const certTime = (x) => { const s = String.fromCharCode(...inner(x)), m = x.t === 23 ? /^(\d\d)(\d\d)(\d\d)(\d\d)(\d\d)(\d\d)?(.*)$/.exec(s) : /^(\d{4})(\d\d)(\d\d)(\d\d)(\d\d)?(\d\d)?(?:[.,]\d+)?(.*)$/.exec(s); if (!m) return null; const y = +m[1]; return moment(x.t === 23 ? (y < 50 ? 2000 + y : 1900 + y) : y, +m[2], +m[3], +m[4], +(m[5] || 0), +(m[6] || 0), zone(m[7]) ?? 0); };
const pdfTime = (s) => { const m = /^\s*(?:D:)?(\d{4})(\d\d)?(\d\d)?(\d\d)?(\d\d)?(\d\d)?\s*(.*)$/.exec(s || ""); return m && moment(+m[1], +(m[2] || 1), +(m[3] || 1), +(m[4] || 0), +(m[5] || 0), +(m[6] || 0), zone(m[7])); };
const day = (t) => (t ? dayWay === "en-US" ? `${MONTH[t.mo - 1]} ${t.d}, ${t.y}` : `${t.d} ${MONTH[t.mo - 1]} ${t.y}` : "a date that cannot be read"), utc = (o) => (o == null ? "no time zone given" : o ? `UTC${o < 0 ? "-" : "+"}${Math.floor(Math.abs(o) / 60)}${Math.abs(o) % 60 ? ":" + two(Math.abs(o) % 60) : ""}` : "UTC"), clock = (t) => `${day(t)}, ${two(t.h)}:${two(t.mi)} (${utc(t.off)})`;

/* ---------- A certificate ---------- */
const PART = { "2.5.4.3": "CN", "2.5.4.4": "SN", "2.5.4.5": "serialNumber", "2.5.4.6": "C", "2.5.4.7": "L", "2.5.4.8": "ST", "2.5.4.9": "street", "2.5.4.10": "O", "2.5.4.11": "OU", "2.5.4.12": "title", "2.5.4.17": "postalCode", "2.5.4.20": "phone", "2.5.4.42": "GN", "2.5.4.65": "pseudonym", "2.5.4.97": "organisation number", "1.2.840.113549.1.9.1": "email", "0.9.2342.19200300.100.1.1": "UID", "0.9.2342.19200300.100.1.25": "DC" };
const METHOD = { "1.2.840.113549.1.1.1": "RSA", "1.2.840.113549.1.1.5": "RSA with SHA-1", "1.2.840.113549.1.1.4": "RSA with MD5", "1.2.840.113549.1.1.10": "RSA-PSS", "1.2.840.113549.1.1.11": "RSA with SHA-256", "1.2.840.113549.1.1.12": "RSA with SHA-384", "1.2.840.113549.1.1.13": "RSA with SHA-512", "1.2.840.10045.2.1": "elliptic curve", "1.2.840.10045.4.1": "ECDSA with SHA-1", "1.2.840.10045.4.3.2": "ECDSA with SHA-256", "1.2.840.10045.4.3.3": "ECDSA with SHA-384", "1.2.840.10045.4.3.4": "ECDSA with SHA-512", "1.2.840.10040.4.1": "DSA", "1.2.840.10040.4.3": "DSA with SHA-1", "2.16.840.1.101.3.4.3.2": "DSA with SHA-256", "1.3.101.112": "Ed25519", "1.3.101.113": "Ed448", "1.3.14.3.2.26": "SHA-1", "1.2.840.113549.2.5": "MD5", "2.16.840.1.101.3.4.2.1": "SHA-256", "2.16.840.1.101.3.4.2.2": "SHA-384", "2.16.840.1.101.3.4.2.3": "SHA-512", "1.2.156.10197.1.501": "SM2 with SM3", "1.2.156.10197.1.401": "SM3", "1.2.156.10197.1.301": "SM2" };
const method = (x) => { const o = oid(kids(x)[0]); return METHOD[o] || `a method with the number ${o}`; };
/** A name in a certificate: {raw: bytes, l: [[part, text]], of(part)}. */
const person = (x) => { const l = kids(x).flatMap((set) => kids(set).map((p) => { const [k, v] = kids(p), o = oid(k); let s; try { s = letters(v); } catch { s = "\ufffd"; } return [PART[o] || o, s]; })); return { raw: whole(x), l, of: (k) => tidy(l.filter((p) => p[0] === k).map((p) => p[1]).at(-1)), odd: l.some((p) => tricky(p[1])) }; };
const text = (n) => n.l.map(([k, v]) => `${k}: ${tidy(v)}`).join(", ");
/** The best name in it, and what kind it is. */
function named(n, mail) {
  const cn = n.of("CN"), org = n.of("O"), full = [n.of("GN"), n.of("SN")].filter(Boolean).join(" ");
  if (cn) return { s: cn, kind: !full && org && plainName(cn) === plainName(org) ? "org" : /@/.test(cn) && !/\s/.test(cn) ? "mail" : /^[\d\s./-]+$/.test(cn) ? "number" : "name" };
  for (const [s, kind] of [[full, "name"], [n.of("pseudonym"), "alias"], [org, "org"], [n.of("OU"), "org"], [n.of("email") || mail, "mail"], [n.of("UID") || n.of("serialNumber"), "number"]]) if (s) return { s, kind }; return { s: "", kind: "none" };
}
function certificate(x) {
  const [tbs, alg] = kids(x), l = [...kids(tbs)]; if (l[0].c === 2) l.shift(); const [serial, , issuer, time, subject, key] = l, ex = ctx(l, 3), ext = {}, r = { raw: whole(x).slice(), serial: inner(serial), issuer: person(issuer), subject: person(subject), alg: method(alg), ext };
  [r.from, r.to] = kids(time).map(certTime); try { const [a, bits] = kids(key), b = inner(bits).subarray(1); r.key = method(a); if (/^RSA/.test(r.key)) { const n = inner(kids(box(b, 0))[0]); let k = 0; while (n[k] === 0) k++; r.bits = (n.length - k) * 8; } else if (b[0] === 4) r.bits = ((b.length - 1) / 2) * 8; } catch { /* the size of the key is only an extra */ }
  if (ex) for (const e of kids(kids(ex)[0])) try { const q = kids(e), o = oid(q[0]), v = box(octets(q.at(-1)), 0); if (o === "2.5.29.17") ext.mail = kids(v).filter((n) => n.c === 2 && n.t === 1).map((n) => tidy(dec("windows-1252", inner(n))))[0]; else if (o === "2.5.29.14") ext.id = inner(v).slice(); } catch { /* one more line that cannot be read */ }
  r.self = same(r.issuer.raw, r.subject.raw); r.name = named(r.subject, ext.mail); r.by = named(r.issuer); r.mail = r.subject.of("email") || ext.mail || ""; return r;
}

/* ---------- What is in a signature ---------- */
const SIGNED = "1.2.840.113549.1.7.2", TSTINFO = "1.2.840.113549.1.9.16.1.4";
/** The bytes of a signature -> {cert, certs, sid, at: the time inside, stamp: {at, by, cert}, digest, alg, signers}. Throws when they cannot be read. */
function sealed(B, depth = 0) {
  const top = kids(box(B, 0)); if (oid(top[0]) !== SIGNED) throw new Error("kind"); const sd = kids(kids(ctx(top, 0))[0]), content = kids(sd.find((x) => x.c === 0 && x.t === 16)), certs = [], infos = kids(sd.filter((x) => x.c === 0 && x.t === 17).at(-1)); let broken = 0;
  for (const x of ctx(sd, 0) ? kids(ctx(sd, 0)) : []) if (x.c === 0) try { certs.push(certificate(x)); } catch { broken++; }
  if (!infos.length) throw new Error("empty"); const l = kids(infos[0]), sid = l[1], at0 = ctx(l.slice(3), 0), un = ctx(l.slice(3), 1), r = { certs, broken, signers: infos.length, digest: method(l[2]), kind: oid(content[0]) }; let who = null;
  if (sid.c === 2) { const id = inner(sid); r.cert = certs.find((c) => c.ext.id && same(c.ext.id, id)); } else { const [n, no] = kids(sid); who = person(n); r.issuer = who; r.cert = certs.find((c) => same(c.serial, inner(no)) && same(c.issuer.raw, who.raw)); }
  const rest = l.slice(at0 ? l.indexOf(at0) + 1 : 3); r.alg = method(rest.find((x) => x.c === 0 && x.t === 16));
  for (const a of at0 ? kids(at0) : []) try { const [k, v] = kids(a); if (oid(k) === "1.2.840.113549.1.9.5") r.at = certTime(kids(v)[0]); } catch { /* the same */ }
  for (const a of un ? kids(un) : []) try { const [k, v] = kids(a); if (oid(k) === "1.2.840.113549.1.9.16.2.14" && depth < 2) { const t = sealed(whole(kids(v)[0]), depth + 1); r.stamp = t.stamped || { at: null, by: "" }; } } catch { r.stamp ||= { at: null, by: "" }; }
  if (r.kind === TSTINFO) { const i = kids(box(octets(kids(content[1])[0]), 0)), g = i.find((x) => x.c === 0 && x.t === 24), tsa = ctx(i, 0); let by = ""; try { const n = tsa && kids(tsa)[0]; if (n?.t === 4) by = named(person(kids(n)[0])).s; } catch { /* then the name of its certificate */ } r.stamped = { at: g && certTime(g), by: r.cert?.name.s || by }; } return r;
}

/* ---------- The file: signatures are found in its bytes, so that none is missed in a damaged one ---------- */
const code = (s) => [...s].map((c) => c.charCodeAt(0)), WHITE = (c) => c === 32 || c === 10 || c === 13 || c === 9 || c === 12 || c === 0, ENDS = (c) => c === undefined || WHITE(c) || c === 47 || c === 60 || c === 62 || c === 91 || c === 93 || c === 40 || c === 41 || c === 37;
/** Every place where these letters stand. */
function* spots(B, s, from = 0, end = B.length) { const c = code(s); for (let i = B.indexOf(c[0], from); i >= 0 && i < end; i = B.indexOf(c[0], i + 1)) if (c.every((x, k) => B[i + k] === x)) yield i; }
/** One thing of a PDF from its bytes at p: names as {name}, texts as bytes, [lists], {map} with its place. Returns [thing, end]. */
function thing(B, p, deep = 0) {
  if (deep > 30) throw new Error("deep"); const skip = () => { for (;;) { while (WHITE(B[p])) p++; if (B[p] !== 37) return; while (p < B.length && B[p] !== 10 && B[p] !== 13) p++; } }; skip(); const c = B[p]; if (c === undefined) throw new Error("cut");
  if (c === 60 && B[p + 1] === 60) { const m = {}, s = p; p += 2; for (;;) { skip(); if (B[p] === 62 || p >= B.length) return [{ map: m, s, e: p + 2 }, p + 2]; let k, v; [k, p] = thing(B, p, deep + 1); if (!k?.name) throw new Error("map"); skip(); const a = p; [v, p] = thing(B, p, deep + 1); m[k.name] = v; (m["@"] ||= {})[k.name] = [a, p]; } }
  if (c === 91) { const l = []; p++; for (;;) { skip(); if (B[p] === 93) return [l, p + 1]; let v; [v, p] = thing(B, p, deep + 1); l.push(v); } }
  if (c === 47) { let s = "", q = p + 1; while (!ENDS(B[q])) { if (B[q] === 35) { s += String.fromCharCode(parseInt(String.fromCharCode(B[q + 1], B[q + 2]), 16)); q += 3; } else s += String.fromCharCode(B[q++]); } return [{ name: s }, q]; }
  if (c === 60) { const e = B.indexOf(62, p); if (e < 0) return [unhex(B.subarray(p + 1)), B.length]; return [unhex(B.subarray(p + 1, e)), e + 1]; }
  if (c === 40) { const r = []; let n = 1, q = p + 1; for (; ; q++) { let v = B[q]; if (v === undefined) throw new Error("cut"); if (v === 92) { v = B[++q]; if (v >= 48 && v < 56) { let o = 0, k = 0; while (k++ < 3 && B[q] >= 48 && B[q] < 56) o = o * 8 + B[q++] - 48; q--; r.push(o & 255); } else if (v === 13) { if (B[q + 1] === 10) q++; } else if (v !== 10) r.push({ 110: 10, 114: 13, 116: 9, 98: 8, 102: 12 }[v] ?? v); continue; } if (v === 40) n++; if (v === 41 && !--n) return [Uint8Array.from(r), q + 1]; r.push(v); } }
  let q = p; while (!ENDS(B[q])) q++; if (q === p) throw new Error("sign"); const w = String.fromCharCode(...B.subarray(p, Math.min(q, p + 40))); if (!/^[+-]?[\d.]+$/.test(w)) return [w === "true" ? true : w === "false" ? false : null, q];
  if (/^\d+$/.test(w)) { const m = /^\s+(\d+)\s+R(?![A-Za-z])/.exec(String.fromCharCode(...B.subarray(q, q + 24))); if (m) return [{ ref: +w, gen: +m[1] }, q + m[0].length]; } return [+w, q];
}
function unhex(b) { const r = new Uint8Array((b.length + 1) >> 1); let n = 0, h = -1; for (const c of b) { const v = c < 58 ? c - 48 : (c | 32) - 87; if (v < 0 || v > 15 || (c > 57 && v < 10)) continue; if (h < 0) h = v; else { r[n++] = h * 16 + v; h = -1; } } if (h >= 0) r[n++] = h * 16; return r.subarray(0, n); }
/** All signature entries that stand in the bytes, also those of an older state: [{map, no: object number, at}]. */
function inBytes(B) {
  const l = []; for (const p of spots(B, "/ByteRange")) {
    if (!ENDS(B[p + 10])) continue; let hit = null; const from = Math.max(0, p - 400000); let o = -1; for (let i = p; i > from && o < 0; i--) if (B[i] === 111 && B[i + 1] === 98 && B[i + 2] === 106 && B[i - 1] !== 100) o = i; // back to "obj", over the long row of numbers
    if (o >= 0) try { const [d] = thing(B, o + 3); if (d.map && Array.isArray(d.map.ByteRange)) { const n = /(\d+)\s+\d+\s*$/.exec(String.fromCharCode(...B.subarray(Math.max(0, o - 24), o))); hit = { map: d.map, no: n ? +n[1] : 0, at: p }; } } catch { /* broken: counted, not read */ } l.push(hit || { map: null, no: 0, at: p });
  } return l;
}
/** The same plain form for a thing that pdf-lib has read (and unlocked). */
function plain(P, o, C, deep = 0) {
  if (deep > 6) return null; if (o instanceof P.PDFRef) o = C.lookup(o); if (o instanceof P.PDFName) return { name: o.decodeText() }; if (o instanceof P.PDFString || o instanceof P.PDFHexString) return o.asBytes(); if (o instanceof P.PDFNumber) return o.asNumber(); if (o instanceof P.PDFBool) return o.asBoolean();
  if (o instanceof P.PDFArray) return o.asArray().map((x) => plain(P, x, C, deep + 1)); if (o instanceof P.PDFDict) { const m = {}; for (const [k, v] of o.entries()) if (!/^(Parent|Data)$/.test(k.decodeText()) && !(k.decodeText() === "P" && !(v instanceof P.PDFNumber))) m[k.decodeText()] = plain(P, v, C, deep + 1); return { map: m }; } return null;
}

/* ---------- The state of the file at one moment, as marks to compare ---------- */
/** {pages: [{ref, draw, notes, boxes, seals}], rest, dss}. The marks tell only that something differs, not whether that matters. */
async function state(bytes, password) {
  const P = await L.lib(), doc = await openLib(bytes, { ...(password != null && { password }), throwOnInvalidObject: false }), C = doc.context, N = P.PDFName.of, memo = new Map(), leaf = (d) => d instanceof P.PDFDict && d.get(N("Type")) === N("Page");
  const mix = (h, v) => Math.imul(h ^ v, 16777619) >>> 0, str = (h, s) => { for (let i = 0; i < s.length; i++) h = mix(h, s.charCodeAt(i)); return h; }, SKIP = new Set(["Parent", "P", "Popup", "StructParent", "StructParents", "Metadata", "PieceInfo", "LastModified", "Annots", "Length"]);
  function mark(o, deep = 0, skip = SKIP) {
    if (o instanceof P.PDFRef) { const k = o.tag; if (memo.has(k)) return memo.get(k); memo.set(k, str(7, k)); const v = C.lookup(o); if (!leaf(v)) memo.set(k, mark(v, deep + 1)); return memo.get(k); } if (deep > 80 || o == null) return 1;
    if (o instanceof P.PDFArray) return o.asArray().reduce((h, x) => mix(h, mark(x, deep + 1)), 11); if (o instanceof P.PDFDict) { let h = 13; for (const [k, v] of o.entries()) { const n = k.decodeText(); if (!skip.has(n)) h = (h + mix(str(17, n), mark(v, deep + 1))) >>> 0; } return h; }
    if (o?.dict instanceof P.PDFDict) { let h = mark(o.dict, deep + 1); const b = o.contents || o.getContents?.() || []; h = mix(h, b.length); for (let i = 0; i < b.length; i++) h = Math.imul(h ^ b[i], 16777619); return h >>> 0; } return str(19, String(o));
  }
  const get = (d, k) => { try { return d.lookup(N(k)); } catch { return undefined; } }, up = (d, k) => { for (let i = 0; d instanceof P.PDFDict && i < 30; i++) { const v = get(d, k); if (v !== undefined) return v; d = get(d, "Parent"); } }, sum = (l) => l.reduce((h, x) => (h + mix(5, x)) >>> 0, l.length);
  const pages = doc.getPages().map((pg) => { const d = pg.node, r = { ref: pg.ref.tag, draw: 0, seals: {} }, notes = [], boxes = []; let h = mark(d); for (const k of ["Resources", "MediaBox", "CropBox", "Rotate"]) if (!d.has(N(k))) h = mix(h, mark(up(d, k))); r.draw = h; const an = get(d, "Annots"); for (let i = 0; an instanceof P.PDFArray && i < an.size(); i++) { let a; try { a = an.lookup(i); } catch { continue; } if (!(a instanceof P.PDFDict)) continue; if (get(a, "Subtype") !== N("Widget")) { notes.push(mark(a)); continue; } if (up(a, "FT") === N("Sig")) { const v = up(a, "V"); if (v instanceof P.PDFDict) r.seals[an.get(i).tag || i] = mark(get(a, "AP")) ^ mark(get(a, "Rect")); } else boxes.push(mix(mark(a), mark(up(a, "V")))); } r.notes = sum(notes); r.boxes = sum(boxes); return r; });
  const cat = doc.catalog, rest = mark(cat, 0, new Set([...SKIP, "Pages", "AcroForm", "DSS", "Perms", "Extensions", "Version", "StructTreeRoot", "MarkInfo"])); return { doc, P, pages, rest, dss: cat.has(N("DSS")) ? mark(cat.get(N("DSS"))) : 0 };
}
/** What is different now: [sentence]. a: then, b: now. */
function since(a, b) {
  const l = [], on = (f) => b.pages.flatMap((p, i) => { const o = a.pages.find((x) => x.ref === p.ref); return o && f(o, p) ? [i + 1] : []; }), list = (n) => `page${n.length > 1 ? "s" : ""} ${n.length > 6 ? n.slice(0, 5).join(", ") + ` and ${n.length - 5} more` : n.length > 1 ? n.slice(0, -1).join(", ") + " and " + n.at(-1) : n[0]}`, was = a.pages.length, is = b.pages.length, fresh = b.pages.flatMap((p, i) => (a.pages.some((x) => x.ref === p.ref) ? [] : [i + 1])), lost = a.pages.filter((x) => !b.pages.some((p) => p.ref === x.ref)).length;
  if (was !== is || fresh.length || lost) l.push(`The file had ${plural(was, "page")} then. Now it has ${is}.${fresh.length ? ` New: ${list(fresh)}.` : ""}${lost ? ` ${plural(lost, "page")} of then ${lost === 1 ? "is" : "are"} not there any more.` : ""}`); else if (a.pages.some((p, i) => p.ref !== b.pages[i].ref)) l.push("The pages are in another order now.");
  const d = on((o, p) => o.draw !== p.draw), n = on((o, p) => o.notes !== p.notes), f = on((o, p) => o.boxes !== p.boxes), s = on((o, p) => Object.keys(o.seals).some((k) => o.seals[k] !== p.seals[k]));
  if (d.length) l.push(`What is printed on ${list(d)} is not the same as then.`); if (n.length) l.push(`Notes, links or marks on ${list(n)} are not the same as then.`); if (f.length) l.push(`Form fields on ${list(f)} are not the same as then.`); if (s.length) l.push(`The picture in the place of a signature on ${list(s)} is not the same as then.`); if (a.rest !== b.rest) l.push("Something that is not on the pages is different too, such as settings, bookmarks or attached files."); return l;
}

/* ---------- Everything together ---------- */
const NUMS = (r) => Array.isArray(r) && r.length > 1 && r.length % 2 === 0 && r.every((n) => Number.isInteger(n) && n >= 0);
/** f: from the file box. -> {sigs, empty: [{name, pages}], old: signatures no place leads to, whole: the file could be read to its end, pages} */
export async function read(f, say = () => {}) {
  await L.lib(); const B = f.wasLocked ? new Uint8Array(await f.file.arrayBuffer()) : f.bytes, raw = inBytes(B), pw = f.wasLocked ? f.password : undefined, sigs = [], empty = []; let now = null, trouble = false; say(0.2, "Reading the file");
  try { now = await state(B, pw); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); trouble = true; }
  let tail = B.length; while (tail > 0 && WHITE(B[tail - 1])) tail--; const ended = [...spots(B, "%%EOF", Math.max(0, tail - 1100))].length > 0; const used = new Set(), key = (r) => (Array.isArray(r) ? r.join() : "");
  if (now) {
    const { P, doc } = now, C = doc.context, N = P.PDFName.of, D = (x) => (x instanceof P.PDFDict ? x : null), get = (d, k) => { try { return d?.lookup(N(k)); } catch { return undefined; } }, fields = new Map(), seen = new Set();
    const where = new Map(); doc.getPages().forEach((pg, i) => { const an = get(pg.node, "Annots"); for (let k = 0; an instanceof P.PDFArray && k < an.size(); k++) { let a; try { a = D(an.lookup(k)); } catch { continue; } if (!a) continue; where.set(a, i); if (get(a, "Subtype") === N("Widget")) { let top = a; for (let n = 0; n < 30 && !top.has(N("FT")) && D(get(top, "Parent")); n++) top = get(top, "Parent"); if (get(top, "FT") === N("Sig")) add(top, a); } } });
    function add(d, w) { let x = fields.get(d); if (!x) fields.set(d, (x = { d, w: new Set() })); if (w) x.w.add(w); }
    const walk = (l, ft, deep) => { for (let i = 0; l instanceof P.PDFArray && deep < 30 && i < l.size(); i++) { let d; try { d = D(l.lookup(i)); } catch { continue; } if (!d || seen.has(d)) continue; seen.add(d); const t = get(d, "FT") || ft; if (t === N("Sig") && (d.has(N("FT")) || d.has(N("V")))) { add(d, where.has(d) ? d : null); const k = get(d, "Kids"); for (let j = 0; k instanceof P.PDFArray && j < k.size(); j++) { try { const w = D(k.lookup(j)); if (w && !w.has(N("T"))) { fields.delete(w); add(d, w); } } catch { /* a lost one */ } } } walk(get(d, "Kids"), t, deep + 1); } };
    walk(get(D(get(doc.catalog, "AcroForm")), "Fields"), null, 0); const perms = D(get(doc.catalog, "Perms"));
    const place = (x) => [...x.w].map((w) => { const r = plain(P, get(w, "Rect"), C), fl = get(w, "F")?.asNumber?.() || 0, page = where.has(w) ? where.get(w) : doc.getPages().findIndex((p) => p.node === get(w, "P")); return { page, rect: Array.isArray(r) && r.length === 4 && r.every(Number.isFinite) ? r : null, hid: !!(fl & 34) || !Array.isArray(r) || Math.abs(r[2] - r[0]) < 1 || Math.abs(r[3] - r[1]) < 1 }; }), nameOf = (d) => { const l = []; for (let i = 0; d && i < 30; i++) { const t = get(d, "T"); if (t?.asBytes) l.unshift(tidy(words(t.asBytes()))); d = D(get(d, "Parent")); } return l.join("."); };
    for (const x of fields.values()) { const v = D(get(x.d, "V")); if (!v) { empty.push({ name: nameOf(x.d), places: place(x) }); continue; } take(v, { name: nameOf(x.d), places: place(x) }); }
    const ur = D(get(perms, "UR3")) || D(get(perms, "UR")); if (ur) take(ur, { name: "", places: [], program: true });
    function take(v, more) { const m = plain(P, v, C)?.map || {}, k = key(m.ByteRange), i = raw.findIndex((r, n) => !used.has(n) && r.map && key(r.map.ByteRange) === k); if (i >= 0) used.add(i); if (sigs.some((s) => s.v === v)) return; const mdp = D(get(perms, "DocMDP")) === v; sigs.push({ v, m, r: i >= 0 ? raw[i] : null, mdp, ...more }); }
  } const sound = !!now && !trouble && ended && !f.isDamaged;
  if (!sound) for (const [i, r] of raw.entries()) if (r.map && !used.has(i)) { // in a damaged file nothing leads to them any more
    used.add(i); const free = pw == null; sigs.push({ m: free ? r.map : { ...r.map, M: null, Name: null, Reason: null, Location: null, ContactInfo: null }, r, places: [], name: "", lost: true }); }
  const old = raw.filter((r, i) => !used.has(i)).length; say(0.5, "Reading the signatures");
  for (const s of sigs) { const R = s.m.ByteRange; if (NUMS(R)) { s.end = R.at(-2) + R.at(-1); s.gap = [R[0] + R[1], R[2] ?? R[0] + R[1]]; } else s.end = null; } sigs.sort((a, b) => (a.program ? 0 : 1) - (b.program ? 0 : 1) || (a.end ?? 1e15) - (b.end ?? 1e15));
  for (const [i, s] of sigs.entries()) { inside(s, B); s.id = i; } const states = new Map();
  for (const [i, s] of sigs.entries()) { say(0.5 + (0.45 * i) / sigs.length, `Looking at signature ${i + 1} of ${sigs.length}`); s.later = sigs.filter((x) => x !== s && !x.program && x.end > s.end && s.end != null); s.cover = await cover(s); }
  async function cover(s) {
    const R = s.m.ByteRange, c = { notes: [] }; if (!NUMS(R)) return { unknown: true, notes: [] }; let hole = R[0]; for (let i = 0; i + 3 < R.length; i += 2) hole += Math.max(0, R[i + 2] - R[i] - R[i + 1]); const own = s.r?.map?.["@"]?.Contents; c.hole = own ? hole - (own[1] - own[0]) : 0; if (own && !(own[0] === s.gap[0] && own[1] === s.gap[1]) && c.hole <= 0) c.hole = Math.max(1, Math.abs(c.hole));
    if (s.end > B.length) return { ...c, short: true }; if (s.end >= tail) return { ...c, last: true }; c.added = B.length - s.end; if (!now) return c;
    try { let a = states.get(s.end); if (!a) { a = await state(B.subarray(0, s.end), pw); states.set(s.end, { pages: a.pages, rest: a.rest, dss: a.dss }); } c.notes = since(a, now); c.dss = a.dss !== now.dss; c.looked = true; } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); } return c;
  }
  return { sigs, empty, old, whole: sound, pages: now?.pages.length || 0 };
}
/** What the bytes of one signature say. */
function inside(s, B) {
  const m = s.m, sub = m.SubFilter?.name || "", own = s.r?.map?.Contents, get = own instanceof Uint8Array ? own : m.Contents; s.stampOnly = sub === "ETSI.RFC3161" || m.Type?.name === "DocTimeStamp"; s.sub = sub;
  s.m2 = pdfTime(words(m.M)); s.saidName = tidy(words(m.Name)); s.reason = tidy(words(m.Reason)); s.place = tidy(words(m.Location)); s.contact = tidy(words(m.ContactInfo));
  for (const r of Array.isArray(m.Reference) ? m.Reference : []) { const t = r?.map?.TransformMethod?.name, p = r?.map?.TransformParams?.map || {}; if (t === "DocMDP") s.lock = [1, 2, 3].includes(p.P) ? p.P : 2; else if (t === "FieldMDP") s.fields = { how: p.Action?.name, l: (p.Fields || []).map?.((x) => tidy(words(x))) || [] }; else if (t === "UR3" || t === "UR") s.program = true; }
  try {
    if (sub === "adbe.x509.rsa_sha1" || m.Cert) { const c = Array.isArray(m.Cert) ? m.Cert : [m.Cert], src = s.r?.map?.Cert && !m.Cert ? s.r.map.Cert : c; const l = src.filter((x) => x instanceof Uint8Array).map((x) => certificate(box(x, 0))); if (!l.length) throw new Error("none"); s.in = { cert: l[0], certs: l, signers: 1, broken: 0, alg: "RSA", digest: "SHA-1" }; }
    else { if (!get?.length || !get.some((x) => x)) throw new Error("nothing"); s.in = sealed(get); if (s.in.stamped) s.stampOnly = true; }
  } catch (e) { s.no = e.message === "nothing" ? "Its data is empty." : "Its data is broken or of a kind this page does not know."; if (!["nothing", "cut", "length", "kind", "none", "empty"].includes(e.message)) console.info("Signature not read:", e.message); }
  const c = s.in?.cert; s.time = s.m2 || s.in?.at || null; s.who = c ? c.name : { s: "", kind: "none" };
  if (c && s.time) { if (c.to && s.time.ms > c.to.ms) s.late = `The certificate had ended on ${day(c.to)}, before the time that is written as the time of signing.`; else if (c.from && s.time.ms < c.from.ms) s.late = `The certificate only began on ${day(c.from)}, after the time that is written as the time of signing.`; }
}

/* ---------- The page ---------- */
const OTHER = { p7m: "This is a paper wrapped in a digital signature (.p7m), not a PDF. This page cannot open it.", p7s: "This is only a signature (.p7s). The paper it belongs to is another file. This page cannot open it.", asice: "This is a package with papers and their signatures in it (.asice), not a PDF. This page cannot open it.", asics: "This is a package with a paper and its signature in it (.asics), not a PDF. This page cannot open it." };
const ORD = ["", "first", "second", "third", "fourth", "fifth", "sixth"], bdi = (s) => el("bdi", { dir: "auto" }, s), pen = () => { const s = el("span.sgv-pen", { "aria-hidden": "true" }); s.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l1-4L16.500 4.500l3 3L8 19zM14 7l3 3"/></svg>'; return s; };
const country = (c) => { if (!/^[A-Z]{2}$/i.test(c)) return c; try { const n = new Intl.DisplayNames("en", { type: "region" }).of(c.toUpperCase()); return n && n !== c.toUpperCase() ? `${n} (${c.toUpperCase()})` : c; } catch { return c; } };
const CANNOT = "This page cannot tell if the signature is genuine.", WHYNOT = "Anybody can make a certificate with any name in it. To find out, open the file in a program that checks certificates, or ask the person.";
const LEVEL = { 1: "The author locked the file with it. Nothing may be changed after it.", 2: "The author locked the file with it. After it, forms may be filled in and signed, nothing else.", 3: "The author locked the file with it. After it, forms may be filled in and signed, and notes may be added, nothing else." };
/** The lines of a card, for the screen and for the saved paper: [[title, [sentence or {b: strong} ]]]. A name is {n: name, before, after}. */
function linesOf(s, all) {
  const l = [], c = s.in?.cert, k = s.cover, sig = (x) => (x.stampOnly ? "time stamp" : "signature"), n = (before, name, after = "") => ({ before, n: name, after }), put = (t, ...x) => { x = x.flat().filter(Boolean); if (x.length) l.push([t, x]); };
  if (c && !s.program) put(s.stampOnly ? "Who issued the certificate of the time service" : "Who issued it", c.self ? { b: s.stampOnly ? "The time service made this certificate itself. Nobody else vouched for it." : "The name was given by the signer themselves. Nobody else vouched for it." } : [n("The certificate says it was issued by: ", c.by.s || "a name that is empty"), "This name, too, can be written by anybody."]);
  const t = []; if (s.stampOnly) { const at = s.in?.stamped?.at; t.push(at ? { b: clock(at) } : "The time in it cannot be read.", "This time was written by a time service, not by the computer of a signer."); } else {
    if (s.m2) t.push(`${clock(s.m2)}, as written by the signing computer. Its clock can be set to any time.`); if (s.in?.at && (!s.m2 || Math.abs(s.in.at.ms - (s.m2.off == null ? s.in.at.ms : s.m2.ms)) > 6e4)) t.push(`${s.m2 ? "Inside the signature another time is written: " : ""}${clock(s.in.at)}${s.m2 ? "." : ", as written by the signing computer. Its clock can be set to any time."}`); if (s.m2 && s.in?.at && Math.abs(s.in.at.ms - s.m2.ms) > 864e5) t.push({ b: "The two times do not agree. Ask the person which one is right." }); if (!s.m2 && !s.in?.at) t.push("No time of signing is written in it.");
    if (s.in?.stamp) t.push(s.in.stamp.at ? n("It also has a time stamp from ", s.in.stamp.by || "a service without a name", `: ${clock(s.in.stamp.at)}.`) : "It also has a time stamp, but this page cannot read it."); }
  if (c) t.push(`The certificate runs from ${day(c.from)} to ${day(c.to)}.`); if (s.late) t.push({ b: s.late }); put("When", t);
  const a = [], th = `this ${sig(s)}`; if (k.unknown) a.push(`It does not say which part of the file it is about.`); if (k.hole > 0) a.push({ b: `It leaves out a part of the file (${size(k.hole)}). It says nothing about what stands there.` });
  if (k.short) a.push({ b: "The file is shorter now than when it was signed. A part is missing." }); if (k.last) a.push(`The file ends with ${th}. Nothing was put behind it. This page did not look for changes in what stands before.`);
  if (k.added) {
    a.push({ b: `Something was added to the file after ${th}.` }); const f = s.later.filter((x) => !x.stampOnly), st = s.later.length - f.length, normal = k.looked && !k.notes.length ? " That is normal." : "";
    if (f.length === 1) { const i = all.filter((x) => !x.stampOnly && !x.program).indexOf(f[0]) + 1; a.push(`The ${ORD[i] || `number ${i}`} signature was added after it.${normal}`); } else if (f.length) a.push(`${f.length} more signatures were added after it.${normal}`); if (st) a.push(`${st === 1 ? "A time stamp was" : `${st} time stamps were`} added after it.${f.length ? "" : normal}`);
    a.push(...k.notes.map((b) => ({ b }))); if (k.dss) a.push("Data about certificates was added. Some programs do that by themselves."); if (!k.looked) a.push("What was added could not be compared."); else if (!k.notes.length && !s.later.length && !k.dss) a.push("Where it is could not be found. It is not on the pages.");
  } put("After it", a);
  if (!s.program && !s.stampOnly) put("What it is for", s.lock ? LEVEL[s.lock] : "It is a signature on the paper as it was at that moment. It does not lock the file.", s.fields && (s.fields.how === "All" ? "No form field may be changed after it." : s.fields.how === "Exclude" ? "After it no form field may be changed, but for some that are named." : `After it ${plural(s.fields.l.length, "form field")} may not be changed.`));
  const vis = s.places.filter((p) => p.page >= 0 && !p.hid); if (s.lost) put("Where it stands", "Its place cannot be found, because the file is damaged."); else put("Where it stands", vis.length ? `On page ${vis.map((p) => p.page + 1).join(", ")}.` : "It cannot be seen on any page."); return l;
}
/** What was put behind a signature and is not explained by another signature alone: said near the name already. */
const early = (s) => { const k = s.cover; return k.added && (k.notes.length || !k.looked) ? `${k.notes.some((t) => /New: pages/.test(t)) ? "Pages were" : k.notes.some((t) => /New: page/.test(t)) ? "A page was" : "Something was"} added after this ${s.stampOnly ? "time stamp" : "signature"}.` : ""; };
/** The first words of a card: {k: small line, name, under: [lines]} */
function headOf(s) {
  const c = s.in?.cert, K = { org: "The signature names an office or a company, not a person", mail: "The signature gives only an e-mail address", number: "The signature gives only a number, no name", alias: "The signature gives a made-up name", name: "The signature names" };
  if (s.program) return { k: "This is not the signature of a person", name: "", under: ["A program put it in to switch on functions of a PDF reader."] };
  if (s.stampOnly) return s.no ? { k: "There is a time stamp, but this page cannot read it", name: "", under: [s.no] } : { k: "A time stamp for the whole file. It names the service", name: s.in.stamped?.by || "no name", under: [s.in.stamped?.at && clock(s.in.stamped.at)] };
  if (s.no || !c) { const u = [s.no || "There is no certificate in it that belongs to the signer."]; if (s.saidName) return { k: s.no ? "There is a signature, but this page cannot read it. The field in the file says" : "The signature has no certificate with a name. The field in the file says", name: s.saidName, under: [...u, s.time && `${clock(s.time)}, as written by the signing computer`, s.reason && ["Reason: ", s.reason]] }; return { k: "There is a signature, but this page cannot read it", name: "", under: [...u, s.time && `${clock(s.time)}, as written by the signing computer`] }; }
  const q = c.subject, un = [[s.who.kind !== "org" && q.of("O"), country(q.of("C"))].filter(Boolean).join(", "), s.who.kind !== "org" && q.of("title"), s.who.kind !== "mail" && c.mail].filter(Boolean);
  return { k: K[s.who.kind] || "The certificate has no name in it", name: s.who.s, under: [...un, s.time && `${clock(s.time)}, as written by the signing computer`, s.reason && ["Reason: ", s.reason], s.place && ["Place: ", s.place]], two: s.saidName && plainName(s.saidName) !== plainName(s.who.s) && s.saidName, odd: q.odd };
}
/** The folded part, all of it as text. */
function deepOf(s) {
  const c = s.in?.cert, l = []; if (s.name) l.push(["Field in the form", s.name]); if (s.contact) l.push(["Contact", s.contact]); if (s.sub) l.push(["Kind", s.sub]); if (s.in) l.push(["Methods", `${s.in.alg}, ${s.in.digest}`]); if (s.in?.signers > 1) l.push(["Signers inside", `${s.in.signers}. Only the first is shown.`]);
  if (c) { l.push(["Serial number", hex(c.serial, ":")], ["Name in the certificate", text(c.subject)], ["Issuer in the certificate", text(c.issuer)], ["Runs from", clock(c.from || {}) && c.from ? clock(c.from) : "cannot be read"], ["Runs to", c.to ? clock(c.to) : "cannot be read"], ["Key", `${c.key || "unknown"}${c.bits ? `, ${c.bits} bits` : ""}`], ["Certificate signed with", c.alg]); const o = s.in.certs.filter((x) => x !== c).map((x) => x.name.s || "no name"); if (o.length) l.push(["Other certificates inside", o.join("; ")]); } else if (s.in?.issuer) l.push(["Issuer that is named", text(s.in.issuer)]);
  if (s.in?.broken) l.push(["Certificates that cannot be read", String(s.in.broken)]); if (Array.isArray(s.m.ByteRange)) l.push(["Part of the file it is about", s.m.ByteRange.join(" ")]); return l;
}

const mount = (root) => {
  const wide = matchMedia("(min-width:1000px)"), files = []; let cur = null, me = 0; // files: {f, r, no, box, live}
  const dz = dropzone({ accept: ".pdf,.p7m,.p7s,.asice,.asics", multi: true, label: "Choose a PDF", onfiles: (l) => add(l) }); dz.takeDamaged = true; dz.others = () => files.map((x) => x.f.file);
  const m = meter({ stop: true }), list = el("div.sgv-list"), pane = el("div.sgv-page", { hidden: true }), voice = el("span.vh", { role: "status" }), ans = el("section.step", { hidden: true, "aria-label": "Answer" }, voice, el("div.sgv-two", {}, list, pane)), clear = button("Clear the list", () => { for (const x of files.splice(0)) shut(x); me++; put(list); ans.hidden = true; cur = null; auto(); busy(false); dz.box.querySelector("button").focus(); });
  root.append(el("div.plate.work.sgv", {}, el("section.step", {}, el("h2", {}, "Your file"), dz.box, el("p.small", {}, "The file is only read. Nothing in it is changed.")), m.box, ans)); ans.append(el("p.acts", {}, clear));
  const shut = (x) => x.live?.then((j) => j.loadingTask.destroy(), () => {}); addEventListener("pagehide", () => files.forEach(shut));
  async function add(l) {
    const mine = me, news = l.map((f) => ({ f, box: el("section.sgv-file") })); files.push(...news); busy(true);
    for (const [i, x] of news.entries()) { const end = x.f.name.split(".").pop().toLowerCase(); if (!x.f.pdf) { x.no = OTHER[end] || "This is not a PDF."; } else { x.f.isDamaged = !x.f.pages; const r = await job(m, null, (say) => read(x.f, (p, t) => say((i + p) / news.length, news.length > 1 ? `${x.f.name}: ${t}` : t)), { say: "Stopped. The file was not read to its end." }); if (mine !== me) return; if (!r) { files.splice(files.indexOf(x), 1); if (m.stopping || !m.box.hidden) break; continue; } x.r = r; if (x.f.pages) { x.live = openJs(x.f.bytes); x.live.catch(() => {}); } } show(x); list.append(x.box); ans.hidden = false; }
    if (!files.length) { busy(false); return; } auto(); const x = news.find((y) => y.box.isConnected); if (x) { voice.textContent = news.map((y) => y.box.querySelector(".sgv-sum")?.textContent).filter(Boolean).join(" "); x.box.scrollIntoView({ block: "start" }); }
  }
  /** One file: how many signatures, then a card for each. */
  function show(x) {
    const { f, r } = x, h = el("p.sgv-fn", {}, bdi(f.name), el("small", {}, [size(f.size), f.pages && plural(f.pages, "page"), f.password && "opened with its password"].filter(Boolean).join(" · "))); if (x.no) return put(x.box, h, el("h3.sgv-sum", {}, x.no));
    const real = r.sigs.filter((s) => !s.program && !s.stampOnly), st = r.sigs.filter((s) => s.stampOnly).length, open = r.empty.map((e) => { const p = e.places.filter((q) => q.page >= 0 && !q.hid).map((q) => q.page + 1); return p.length ? `There is a place for a signature on page ${p.join(", ")}. Nobody has signed there.` : "There is a place for a signature that cannot be seen on a page. Nobody has signed there."; });
    const sum = real.length ? `${plural(real.length, "digital signature")} in this file.` : st ? `There is no signature of a person in this file, only ${st === 1 ? "a time stamp" : `${st} time stamps`}.` : r.sigs.length ? "There is no signature of a person in this file." : r.old ? "Part of a digital signature is in this file, but no place in it shows it." : r.whole ? "There is no digital signature in this file." : "No digital signature was found, but this file is damaged. One may be missing.";
    const none = !real.length && !st && !r.old && el("div.sgv-none", {}, el("p", {}, el("b", {}, "Is there a signature on the page?"), " Then it is a picture or drawn. It has no details inside, so nothing more can be read about it."), el("p", {}, "A file loses its digital signature when it is printed to a new PDF, or changed and saved by many programs. If you expected one, ask for the first file."));
    x.cards = r.sigs.map((s, i) => card(x, s, i, r.sigs)); put(x.box, h, el("h3.sgv-sum", {}, sum), !r.whole && (r.sigs.length > 0 || r.old > 0) && el("p.note", {}, "This file is damaged. There may be more in it than is shown here."), none, open.length > 6 ? el("p.note", {}, `${open.length} places for a signature are empty.`) : open.map((t) => el("p.note", {}, t)), x.cards, r.old > 0 && el("p.note", {}, `${plural(r.old, r.sigs.length ? "more digital signature" : "digital signature")} ${r.old === 1 ? "stands" : "stand"} in the data of this file, but the file does not show ${r.old === 1 ? "it" : "them"}. ${r.old === 1 ? "It" : "They"} can be from an older state of the file, or from a file inside it.`), r.sigs.length > 0 && el("p.acts", {}, button("Save these details", () => job(m, null, () => paper(x)), ".ghost")));
  }
  function card(x, s, i, all) {
    const h = headOf(s), id = "sgv" + uid(), sp = s.places.findIndex((p) => p.page >= 0 && p.rect && !p.hid), say = (t) => (t.b ? el("p", {}, el("b", {}, t.b)) : t.n ? el("p", {}, t.before, el("b", {}, bdi(t.n)), t.after) : el("p", {}, t)), c = s.in?.cert;
    const see = sp >= 0 && x.live !== null && x.f.pages > 0 && button(`Show it on page ${s.places[sp].page + 1}`, () => pick(n), ".ghost.small.sgv-see", { "aria-pressed": wide.matches ? "false" : null });
    const n = el("article.sgv-card", { "aria-labelledby": id }, el("div.sgv-top", {}, pen(), all.length > 1 && el("span.sgv-no", {}, `${i + 1} of ${all.length}`)), el("p.sgv-k", { id }, h.k + (h.name ? ":" : "."), h.name && el("strong.sgv-name", {}, bdi(h.name))), h.under.filter(Boolean).map((t) => el("p.sgv-u", {}, Array.isArray(t) ? [t[0], "“", bdi(t[1]), "”"] : bdi(t))),
      h.two && el("p.sgv-dif", {}, el("b", {}, "Two names. "), "The field says “", bdi(h.two), "”, the certificate says “", bdi(h.name), "”. The certificate counts."), h.odd && el("p.sgv-dif", {}, "There are hidden signs in this name. They were left out here."),
      early(s) && el("p.sgv-dif", {}, el("b", {}, early(s)), " See below."),
      !s.program && el("div.sgv-warn", {}, el("p", {}, el("b", {}, s.stampOnly ? "This page cannot tell if the time stamp is genuine." : CANNOT)), el("p", {}, WHYNOT)), el("dl.sgv-dl", {}, linesOf(s, all).flatMap(([t, l]) => [el("dt", {}, t), el("dd", {}, l.map(say), t === "Where it stands" && see)])),
      el("details.plus.sgv-deep", {}, el("summary", {}, "All details"), el("dl", {}, deepOf(s).flatMap(([t, v]) => [el("dt", {}, t), el("dd", {}, bdi(v))])), c && el("p.acts", {}, button("Save the certificate", () => { const o = new Blob([c.raw], { type: "application/pkix-cert" }), nm = `${(c.name.s || "certificate").replace(/[\\/:*?"<>|.]+/g, " ").trim().slice(0, 60) || "certificate"}.cer`; download(o, nm); toast(`Saved ${nm}. It holds the name and the public key, nothing secret.`); })))); n.x = { x, s, p: s.places[sp], see }; return n;
  }

  /* ---------- The page with the frame: beside the cards on a wide screen, else in a window ---------- */
  const auto = () => { const l = [...list.querySelectorAll(".sgv-card")].filter((n) => n.x.see); list.parentNode.classList.toggle("on", wide.matches && l.length > 0); if (wide.matches && l.length) pick(cur?.isConnected && cur.x.see ? cur : l[0]); else pane.hidden = true; for (const n of l) wide.matches ? n.x.see.setAttribute("aria-pressed", String(n === cur)) : n.x.see.removeAttribute("aria-pressed"); }; wide.addEventListener?.("change", auto);
  async function draw({ x, p, s }) {
    const j = await x.live, pg = await j.getPage(p.page + 1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { width: Math.min(1600, Math.max(900, v.width * 1.6)) }), [a, b, w, h] = viewRect(v, p.rect), pc = (n, of) => (n / of) * 100 + "%"; pg.cleanup(); c.setAttribute("role", "img"); c.setAttribute("aria-label", `Page ${p.page + 1} of ${x.f.name}, with a frame around the place of the signature`);
    const at = Math.max(0, b / v.height); return { box: el("div.sgv-pic", {}, c, el("u.sgv-ring", { "aria-hidden": "true", style: { left: pc(a, v.width), top: pc(b, v.height), width: pc(w, v.width), height: pc(h, v.height) } })), at, s };
  }
  async function pick(n) {
    cur = n; const mine = (pick.n = (pick.n || 0) + 1), { x, p } = n.x; if (!wide.matches) { const hold = el("div.sgv-hold", {}, el("p.small", {}, "Drawing the page…")); dialog(`Page ${p.page + 1}`, hold); try { const d = await draw(n.x); hold.replaceChildren(d.box); hold.scrollTop = d.at * d.box.offsetHeight - hold.clientHeight / 2; } catch (e) { console.warn(e); hold.textContent = "This page could not be drawn."; } return; }
    for (const o of list.querySelectorAll(".sgv-card")) { o.classList.toggle("on", o === n); o.x.see && o.x.see.setAttribute("aria-pressed", String(o === n)); } pane.hidden = false; try { const d = await draw(n.x); if (mine !== pick.n) return; const hold = el("div.sgv-hold", { tabindex: "0", role: "group", "aria-label": "The page" }, d.box); put(pane, el("p.sgv-cap", {}, el("b", {}, `Page ${p.page + 1}`), files.length > 1 && [" of ", bdi(x.f.name)]), hold); hold.scrollTop = d.at * d.box.offsetHeight - hold.clientHeight / 2; } catch (e) { console.warn(e); if (mine === pick.n) put(pane, el("p.small", {}, "This page could not be drawn.")); }
  }

  /* ---------- A separate paper with what is on the cards. The PDF itself is never written. ---------- */
  async function paper(x) {
    const { PDFDocument } = await L.lib(), doc = await PDFDocument.create(), W = 595, H = 842, M = 50; let pg = doc.addPage([W, H]), y = H - M; const t = moment(...((d) => [d.getFullYear(), d.getMonth() + 1, d.getDate(), d.getHours(), d.getMinutes(), 0, -d.getTimezoneOffset()])(new Date()));
    const line = async (s, o = {}) => { const sz = o.size || 11, st = { size: sz, bold: o.bold }, rows = []; let r = ""; for (const w of tidy(s).split(" ")) { let a = r ? r + " " + w : w; if ((await measure(doc, a, st)) > W - 2 * M - (o.in || 0)) { if (r) rows.push(r); a = w; while ((await measure(doc, a, st)) > W - 2 * M - (o.in || 0) && a.length > 4) { let k = a.length; while (k > 4 && (await measure(doc, a.slice(0, k), st)) > W - 2 * M - (o.in || 0)) k -= Math.max(1, k >> 3); rows.push(a.slice(0, k)); a = a.slice(k); } } r = a; } if (r) rows.push(r); y -= o.gap || 0; for (const q of rows) { if (y < M + 20) { pg = doc.addPage([W, H]); y = H - M; } y -= sz * 1.35; await drawLine(doc, pg, q, { x: M + (o.in || 0), y, ...st, color: "#111111" }); } };
    const flat = (l) => (l.b ? l.b : l.n ? l.before + l.n + l.after : l); await line("What the signatures in a file say", { size: 17, bold: true }); await line(x.f.name, { gap: 4 }); await line(`Read on ${clock(t)}`); await line("This paper cannot tell if a signature is genuine.", { size: 14, bold: true, gap: 12 }); await line(WHYNOT, { gap: 2 }); await line("Everything below is what is written in the file, not what was found to be true.");
    for (const [i, s] of x.r.sigs.entries()) { const h = headOf(s); await line(`${i + 1} of ${x.r.sigs.length}`, { gap: 18 }); await line(h.k + (h.name ? ":" : "."), {}); if (h.name) await line(h.name, { size: 15, bold: true }); for (const u of h.under.filter(Boolean)) await line(Array.isArray(u) ? `${u[0]}"${u[1]}"` : u); if (h.two) await line(`Two names. The field says "${h.two}", the certificate says "${h.name}". The certificate counts.`, { bold: true }); if (!s.program) await line(s.stampOnly ? "This paper cannot tell if the time stamp is genuine." : CANNOT.replace("page", "paper"), { bold: true, gap: 4 }); for (const [k, l] of linesOf(s, x.r.sigs)) { await line(k, { bold: true, gap: 6 }); for (const q of l) await line(flat(q), { in: 12 }); } for (const [k, v] of deepOf(s)) await line(`${k}: ${v}`, { size: 9, in: 12, gap: k === "Field in the form" ? 6 : 0 }); }
    const o = out(`${stem(x.f.name)}-signature-details.pdf`, await doc.save()); download(o.blob, o.name); toast(`Saved ${o.name}. Your file was not changed.`);
  }
  return dz;
};
export default { "signature-details": { mount } };
