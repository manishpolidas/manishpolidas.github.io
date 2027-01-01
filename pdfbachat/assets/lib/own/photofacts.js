// What a photo file says beside the picture, and the same file without it. JPG, PNG, WebP and GIF are cut apart and put together again: the picture part is copied byte for byte, never pressed again. HEIC, AVIF and TIFF are only read.
// facts: {kind, place: [{text, lat, lon, near, more}], dates: [{is: "taken" | "changed" | "gps", at: [y, m, d, h, min, s], zone}], device, names, words, other: [text], thumbs: [{bytes} or {size}], video: {size}, hdr, turn: 1..8}
// clean: the parts of the new file. damaged: why it cannot be cut apart. odd: bytes that are left out.
const abc = (b, a = 0, n = b.length - a) => { let s = ""; for (let i = a, e = Math.min(b.length, a + n); i < e; i++) s += String.fromCharCode(b[i]); return s; };
const utf = (b) => { try { return new TextDecoder("utf-8", { fatal: true }).decode(b); } catch { return new TextDecoder("windows-1252").decode(b); } };
const tidy = (s) => String(s ?? "").replace(/[\u0000-\u0008\u000b-\u001f\u007f\ufffd]+/g, " ").replace(/\s+/g, " ").trim();
const B4 = (n) => [(n >>> 24) & 255, (n >>> 16) & 255, (n >>> 8) & 255, n & 255], L4 = (n) => B4(n).reverse(), of = (s) => Uint8Array.from(s, (c) => c.charCodeAt(0));
function find(b, s, from = 0, to = b.length) { const c = of(s); for (let i = b.indexOf(c[0], from); i >= 0 && i + c.length <= to; i = b.indexOf(c[0], i + 1)) { let k = 1; while (k < c.length && b[i + k] === c[k]) k++; if (k === c.length) return i; } return -1; }
const TOP = 8e6; // no more than this of one unpacked text is read
const zip = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer());
async function unzip(b, max = TOP) {
  const r = new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate")).getReader(), l = []; let n = 0;
  try { for (;;) { const { done, value } = await r.read(); if (done) break; l.push(value); if ((n += value.length) > max) { r.cancel().catch(() => {}); return null; } } } catch { if (!n) return null; }
  const o = new Uint8Array(n); n = 0; for (const x of l) { o.set(x, n); n += x.length; } return o;
}
const T = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1; T[n] = c >>> 0; }
const crc = (b) => { let c = ~0; for (const x of b) c = T[(c ^ x) & 255] ^ (c >>> 8); return ~c >>> 0; };

/* ---------- Dates and places in words ---------- */
const MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" "), two = (n) => String(n).padStart(2, "0");
/** "2026:12:12 18:40:00", "2026-12-12T18:40+05:30", "20261212 184000" -> [y, m, d, h, min, s] or null. The clock of the camera, not turned into another time zone. */
export function when(s) {
  const m = /^\s*(\d{4})[:\-/. ]?(\d\d)[:\-/. ]?(\d\d)(?:[T ]*(\d\d):?(\d\d)(?::?(\d\d))?)?/.exec(String(s)); if (!m) return null; const [y, mo, d, h, mi, se] = m.slice(1).map((x) => (x == null ? null : +x));
  if (y < 1800 || mo < 1 || mo > 12 || d < 1 || d > 31 || h > 23 || mi > 59) return null; return h == null ? [y, mo, d] : [y, mo, d, h, mi, se || 0];
}
const zone = (s) => (/\d(?::\d\d|\d)\s*([+-]\d\d:?\d\d|Z)$/.exec(String(s)) || [])[1];
export const dayText = ([y, m, d, h, mi]) => `${d} ${MON[m - 1]} ${y}` + (h == null ? "" : `, ${h % 12 || 12}:${two(mi)} ${h < 12 ? "am" : "pm"}`);
// A day without a time gets blanks, as EXIF asks for, and not an invented midnight.
const exifDay = ([y, m, d, h, mi = 0, s = 0]) => `${y}:${two(m)}:${two(d)} ` + (h == null ? "  :  :  " : `${two(h)}:${two(mi)}:${two(s)}`);
/** A day hidden in a file name, as phones write it: IMG_20261212_184000, or a long count of milliseconds. */
export function nameDay(name) {
  const s = name.replace(/\.[^.]+$/, ""), m = /(?:^|\D)((?:19|20)\d\d)[-_. ]?(0[1-9]|1[0-2])[-_. ]?(0[1-9]|[12]\d|3[01])(?=\D|$|\d{6}(?:\D|$)|\d{9}(?:\D|$))/.exec(s); if (m) return [+m[1], +m[2], +m[3]];
  const r = /(?:^|\D)(1[0-9]{12})(?=\D|$)/.exec(s), d = r && new Date(+r[1]); return d && d.getFullYear() > 2003 ? [d.getFullYear(), d.getMonth() + 1, d.getDate()] : null;
}

const fresh = (kind) => ({ kind, place: [], dates: [], device: [], names: [], words: [], other: [], thumbs: [], video: null, hdr: false, turn: 1 });
const add = (l, s, before = "") => { s = tidy(s).slice(0, 600); if (s && !l.some((x) => x.toLowerCase().endsWith(s.toLowerCase()))) l.push(before + s); };
const addDay = (f, is, s, z) => { const at = when(s); if (at && !f.dates.some((d) => d.is === is && String(d.at) === String(at))) f.dates.push({ is, at, zone: z || zone(s) }); };
function addPlace(f, lat, lon, err, more = []) {
  if (![lat, lon].every(Number.isFinite) || Math.abs(lat) > 90 || Math.abs(lon) > 180) return; if (!lat && !lon) return add(f.other, "An empty note for the place"); const old = f.place.find((p) => p.lat != null && Math.abs(p.lat - lat) < 2e-4 && Math.abs(p.lon - lon) < 2e-4); if (old) return;
  const coarse = [lat, lon].every((v) => Math.abs(v * 100 - Math.round(v * 100)) < 1e-6), near = err > 15 ? `The place, to about ${err < 1000 ? Math.round(err) + " m" : Math.round(err / 1000) + " km"}` : coarse ? "A rough place" : "The exact place, to a few metres";
  f.place.push({ lat, lon, text: `${lat.toFixed(5)}, ${lon.toFixed(5)}`, near, more: more.filter(Boolean) });
}
const addTown = (f, l) => { const s = [...new Set(l.map(tidy).filter(Boolean))].join(", "); if (s && !f.place.some((p) => p.text === s)) f.place.push({ text: s, near: "Written in words" }); };

/* ---------- EXIF: small tables of numbered notes ---------- */
const PLAIN = new Set([0xfe, 0x100, 0x101, 0x102, 0x103, 0x106, 0x111, 0x112, 0x115, 0x116, 0x117, 0x118, 0x119, 0x11a, 0x11b, 0x11c, 0x128, 0x12d, 0x13e, 0x13f, 0x140, 0x142, 0x143, 0x144, 0x145, 0x152, 0x153, 0x201, 0x202, 0x211, 0x212, 0x213, 0x214, 0x8769, 0x8825, 0x8773, 0x9000, 0x9101, 0xa000, 0xa001, 0xa002, 0xa003, 0xa005]); // about the picture itself
const SET = new Set([0x829a, 0x829d, 0x8822, 0x8827, 0x8830, 0x8831, 0x8832, 0x8833, 0x9102, 0x9201, 0x9202, 0x9203, 0x9204, 0x9205, 0x9206, 0x9207, 0x9208, 0x9209, 0x920a, 0x9214, 0xa20b, 0xa20e, 0xa20f, 0xa210, 0xa214, 0xa215, 0xa217, 0xa300, 0xa301, 0xa302, 0xa401, 0xa402, 0xa403, 0xa404, 0xa405, 0xa406, 0xa407, 0xa408, 0xa409, 0xa40a, 0xa40b, 0xa40c, 0xa432, 0xa460]);
const XP = { 0x9c9b: "Title: ", 0x9c9c: "Comment: ", 0x9c9e: "Tags: ", 0x9c9f: "Subject: " }, BYTES = [0, 1, 1, 2, 4, 8, 1, 1, 2, 4, 8, 4, 8];
/** b: from "II*" or "MM*" on. Broken tables are read as far as they go. */
export async function exif(b, f) {
  const le = b[0] === 0x49; if (b.length < 8 || b[0] !== b[1] || (!le && b[0] !== 0x4d)) return add(f.other, "A damaged note that cannot be read"); const v = new DataView(b.buffer, b.byteOffset, b.length), seenAt = new Set(); let settings = 0, more = 0, zones = {}, days = {}, make = "", model = "", lens = [];
  const ifd = (o) => { const r = new Map(); if (!o || seenAt.has(o) || o + 2 > b.length) return r; seenAt.add(o); const n = v.getUint16(o, le); for (let i = 0, e = o + 2; i < n && e + 12 <= b.length; i++, e += 12) { const ty = v.getUint16(e + 2, le), c = v.getUint32(e + 4, le), len = (BYTES[ty] || 1) * c, at = len > 4 ? v.getUint32(e + 8, le) : e + 8; if (at + len <= b.length) r.set(v.getUint16(e, le), { ty, c, at, len }); else more++; } r.next = o + 2 + n * 12 + 4 <= b.length ? v.getUint32(o + 2 + n * 12, le) : 0; return r; };
  const raw = (x) => b.subarray(x.at, x.at + x.len), txt = (x) => x && tidy(utf(raw(x)).split("\0")[0]), num = (x, i = 0) => { if (!x || i >= x.c) return NaN; const a = x.at + i * (BYTES[x.ty] || 1); switch (x.ty) { case 3: return v.getUint16(a, le); case 4: case 9: return v.getUint32(a, le); case 5: { const d = v.getUint32(a + 4, le); return d ? v.getUint32(a, le) / d : NaN; } case 10: { const d = v.getInt32(a + 4, le); return d ? v.getInt32(a, le) / d : NaN; } default: return b[a]; } };
  const small = (t) => { const o = num(t.get(0x201)), n = num(t.get(0x202)); if (n > 0 && o + n <= b.length && b[o] === 0xff && b[o + 1] === 0xd8) f.thumbs.push({ bytes: b.slice(o, o + n) }); else if (n > 0 || (f.kind !== "tif" && t.get(0x111))) f.thumbs.push({ size: n > 0 ? n : num(t.get(0x117)) || 0 }); };
  const main = ifd(v.getUint32(4, le)); if (!main.size) return add(f.other, "A damaged note that cannot be read"); const queue = [[main, 0]]; let tables = 0;
  while (queue.length && tables++ < 40) {
    const [t, deep] = queue.shift();
    for (const [id, x] of t) try {
      if (id === 0x8769 || id === 0xa005) queue.unshift([ifd(num(x)), deep]); // the camera's own table
      else if (id === 0x8825) gps(ifd(num(x)));
      else if (id === 0x14a) for (let i = 0; i < Math.min(x.c, 8); i++) queue.push([ifd(num(x, i)), 1]);
      else if (deep && id !== 0x132 && id !== 0x9003) continue;
      else if (id === 0x112) { const n = num(x); if (n > 0 && n < 9 && t === main) f.turn = n; }
      else if (id === 0x10f) make = txt(x); else if (id === 0x110) model = txt(x); else if (id === 0x13c) add(f.device, txt(x), "Made on: ");
      else if (id === 0x132) days.changed = txt(x); else if (id === 0x9003) days.taken = txt(x); else if (id === 0x9004) days.taken2 = txt(x); else if (id >= 0x9010 && id <= 0x9012) zones[id] = txt(x);
      else if (id === 0x9290 || id === 0x9291 || id === 0x9292) continue;
      else if (id === 0x13b || id === 0xa430) add(f.names, txt(x)); else if (id === 0x8298) add(f.names, tidy(utf(raw(x)).replace(/\0/g, " ")), "Copyright: "); else if (id === 0x9c9d) add(f.names, new TextDecoder("utf-16le").decode(raw(x)));
      else if (id === 0xa431) add(f.device, txt(x), "Serial number: "); else if (id === 0xa433) lens[0] = txt(x); else if (id === 0xa434) lens[1] = txt(x); else if (id === 0xa435) add(f.device, txt(x), "Lens number: ");
      else if (id === 0x10e) add(f.words, txt(x)); else if (XP[id]) add(f.words, new TextDecoder("utf-16le").decode(raw(x)), XP[id]);
      else if (id === 0x9286) { const r = raw(x), how = abc(r, 0, 7), body = r.subarray(8); add(f.words, how === "UNICODE" ? new TextDecoder(le ? "utf-16le" : "utf-16be").decode(body) : /^(ASCII|JIS)/.test(how) || !r[0] ? utf(body) : utf(r)); }
      else if (id === 0x131) add(f.other, txt(x), "Program: "); else if (id === 0x927c) { if (x.len) f.other.push(`Notes of the camera maker (${kb(x.len)})`); } else if (id === 0xa420) add(f.other, txt(x), "Number of this photo: ");
      else if (id === 0x2bc) xmp(utf(raw(x)), f); else if (id === 0x83bb) iptc(raw(x), f); else if (id === 0x8649) await photoshop(raw(x), f);
      else if (SET.has(id)) settings++; else if (!PLAIN.has(id)) more++;
    } catch { more++; }
    if ((t === main || deep === 2) && t.next) { const n = ifd(t.next); if (n.size) { small(n); queue.push([n, 2]); } }
  }
  addDay(f, "taken", days.taken, zones[0x9011] || zones[0x9010]); addDay(f, "taken", days.taken2, zones[0x9012] || zones[0x9010]); addDay(f, "changed", days.changed, zones[0x9010]);
  if (make || model) f.device.unshift(...[model.toLowerCase().startsWith(make.split(" ")[0].toLowerCase()) && model ? model : tidy(`${make} ${model}`)].filter((s) => !f.device.includes(s))); if (lens.some(Boolean)) add(f.device, lens[1] || lens[0], "Lens: ");
  if (settings) add(f.other, `Camera settings (${settings})`); if (more) add(f.other, `Other notes (${more})`);
  function gps(g) {
    const deg = (x) => { const p = [0, 1, 2].map((i) => num(x, i)); return Number.isFinite(p[0]) ? p[0] + (p[1] || 0) / 60 + (p[2] || 0) / 3600 : NaN; }, up = num(g.get(6)), dir = num(g.get(17)), fast = num(g.get(13));
    addPlace(f, deg(g.get(2)) * (/^S/i.test(txt(g.get(1))) ? -1 : 1), deg(g.get(4)) * (/^W/i.test(txt(g.get(3))) ? -1 : 1), num(g.get(31)), [Number.isFinite(up) && `Height: ${num(g.get(5)) === 1 ? "−" : ""}${Math.round(up)} m`, Number.isFinite(dir) && `The camera looked ${["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"][Math.round(dir / 45) % 8]}`]);
    const d = when(txt(g.get(29))), t = [0, 1, 2].map((i) => num(g.get(7), i)); if (d) f.dates.push({ is: "gps", at: t.every(Number.isFinite) ? [...d, t[0], t[1], Math.floor(t[2])] : d, zone: "Z" });
    if (g.get(28)) add(f.place.length ? f.place[0].more : f.other, utf(raw(g.get(28)).subarray(8)), "Area: "); if (!f.place.length && g.size > 1) add(f.other, "A note for the place, without a place"); if (fast > 0) add(f.other, "The speed while taking it");
  }
}
const kb = (n) => (n < 1024 ? n + " bytes" : n < 1048576 ? Math.round(n / 1024) + " KB" : (n / 1048576).toFixed(1) + " MB");

/* ---------- XMP and IPTC: notes of editing programs ---------- */
const ent = (s) => s.replace(/&(?:#(\d+)|#x([\da-f]+)|(\w+));/gi, (m, d, x, n) => (d || x ? String.fromCodePoint(Math.min(0x10ffff, d ? +d : parseInt(x, 16))) : { amp: "&", lt: "<", gt: ">", quot: '"', apos: "'" }[n] ?? m));
export function xmp(s, f) {
  if (s.length > TOP) s = s.slice(0, TOP);
  /** All values of a name, as an attribute or as an element with or without a list. */
  const all = (n) => { const r = []; for (const m of s.matchAll(new RegExp(`[\\s<][\\w-]+:${n}\\s*=\\s*(?:"([^"]*)"|'([^']*)')`, "g"))) r.push(m[1] ?? m[2]); for (const m of s.matchAll(new RegExp(`<([\\w-]+:${n})(?:\\s[^>]*)?>`, "g"))) { if (m[0].endsWith("/>")) continue; const a = m.index + m[0].length, e = s.indexOf(`</${m[1]}>`, a); if (e < 0) continue; const t = s.slice(a, Math.min(e, a + 2e5)), li = [...t.matchAll(/<rdf:li(?:\s[^>]*)?>([^<]*)</g)].map((x) => x[1]); r.push(...(li.length ? li : t.includes("<") ? [] : [t])); } return r.map((x) => tidy(ent(x))).filter(Boolean); };
  const deg = (t) => { const m = /^(\d+(?:\.\d+)?)(?:,(\d+(?:\.\d+)?))?(?:,(\d+(?:\.\d+)?))?\s*([NSEW])?$/i.exec(t || ""); return m ? (+m[1] + (+m[2] || 0) / 60 + (+m[3] || 0) / 3600) * (/[SW]/i.test(m[4]) ? -1 : 1) : /^-?\d+(\.\d+)?$/.test(t || "") ? +t : NaN; }, la = all("GPSLatitude"), lo = all("GPSLongitude");
  la.forEach((x, i) => addPlace(f, deg(x), deg(lo[i]))); for (const g of [["Sublocation", "Location", "City", "State", "ProvinceState", "Country", "CountryName"]]) addTown(f, g.flatMap(all));
  for (const n of ["DateTimeOriginal", "DateCreated", "DateTimeDigitized", "CreateDate"]) for (const x of all(n)) addDay(f, "taken", x); for (const n of ["ModifyDate", "MetadataDate", "when"]) for (const x of all(n)) addDay(f, "changed", x);
  const mk = all("Make")[0] || "", mo = all("Model")[0] || ""; if (mk || mo) add(f.device, mo.toLowerCase().startsWith(mk.split(" ")[0].toLowerCase()) && mo ? mo : `${mk} ${mo}`); for (const [n, w] of [["SerialNumber", "Serial number: "], ["BodySerialNumber", "Serial number: "], ["LensSerialNumber", "Lens number: "], ["LensModel", "Lens: "], ["Lens", "Lens: "]]) for (const x of all(n)) add(f.device, x, w);
  for (const [n, w] of [["creator", ""], ["Artist", ""], ["OwnerName", ""], ["CameraOwnerName", ""], ["PersonInImage", "In the picture: "], ["rights", "Copyright: "], ["Credit", "Credit: "], ["CaptionWriter", "Words by: "], ["CiEmailWork", "Email: "], ["CiTelWork", "Phone: "], ["PersonDisplayName", "In the picture: "]]) for (const x of all(n)) add(f.names, x, w);
  if (/mwg-rs:|MPRI:|MPReg:/.test(s)) for (const x of [...s.matchAll(/mwg-rs:Name\s*=\s*"([^"]*)"|<mwg-rs:Name>([^<]*)</g)]) add(f.names, ent(x[1] ?? x[2]), "In the picture: ");
  for (const [n, w] of [["title", "Title: "], ["Headline", "Title: "], ["description", ""], ["UserComment", ""], ["subject", "Tag: "], ["Instructions", ""], ["AltTextAccessibility", ""]]) for (const x of all(n)) add(f.words, x, w);
  for (const x of all("CreatorTool")) add(f.other, x, "Program: "); if (/xmpMM:(DocumentID|InstanceID|OriginalDocumentID|History)/.test(s)) add(f.other, "Numbers and steps of the editing program"); if (/crs:|<crs/.test(s)) add(f.other, "Editing settings"); if (/GDepth:|GImage:|Container:|GCamera:|GPano:/.test(s)) add(f.other, "Notes of the phone about the picture");
  for (const x of s.matchAll(/xmpGImg:image(?:>|=")([A-Za-z0-9+/=\s&#;xXaAdD]{100,})/g)) try { const b = of(atob(ent(x[1]).replace(/[^A-Za-z0-9+/=]/g, ""))); f.thumbs.push(b[0] === 0xff ? { bytes: b } : { size: b.length }); } catch { f.thumbs.push({ size: x[1].length }); }
  if (/hdrgm:|HDRGainMap/.test(s)) f.hdr = true;
  return /[\w-]+:[\w-]+\s*=\s*["'][^"']|>[^<\s]/.test(s.replace(/<\?xpacket[\s\S]*?\?>|xmlns:[\w-]+\s*=\s*("[^"]*"|'[^']*')|x:xmptk\s*=\s*"[^"]*"|rdf:about\s*=\s*""/g, ""));
}
export function iptc(b, f) {
  const r = {}; for (let p = 0; p + 5 <= b.length; ) { if (b[p] !== 0x1c) { p++; continue; } let n = (b[p + 3] << 8) | b[p + 4], h = 5; if (n & 0x8000) { const k = n & 0x7fff; if (k > 4) break; n = 0; for (let i = 0; i < k; i++) n = n * 256 + b[p + 5 + i]; h = 5 + k; } if (b[p + 1] === 2) (r[b[p + 2]] ||= []).push(tidy(utf(b.subarray(p + h, p + h + n)))); p += h + n; }
  const g = (n) => r[n] || []; addTown(f, [26, 27, 92, 90, 95, 101].flatMap(g)); g(55).forEach((d, i) => addDay(f, "taken", `${d} ${g(60)[i] || ""}`)); g(62).forEach((d, i) => addDay(f, "taken", `${d} ${g(63)[i] || ""}`));
  for (const [n, w] of [[80, ""], [116, "Copyright: "], [110, "Credit: "], [115, "Source: "], [122, "Words by: "], [118, "Contact: "]]) for (const x of g(n)) add(f.names, x, w); for (const [n, w] of [[5, "Title: "], [105, "Title: "], [120, ""], [25, "Tag: "], [40, ""]]) for (const x of g(n)) add(f.words, x, w); for (const x of g(65)) add(f.other, x, "Program: ");
}
async function photoshop(b, f) {
  let n = 0; for (let p = 0; p + 12 <= b.length && /^(8BIM|MeSa|PHUT|AgHg|DCSR)/.test(abc(b, p, 4)); ) { const id = (b[p + 4] << 8) | b[p + 5], l = b[p + 6], a = p + 6 + ((l + 2) & ~1), s = ((b[a] << 24) | (b[a + 1] << 16) | (b[a + 2] << 8) | b[a + 3]) >>> 0, d = b.subarray(a + 4, a + 4 + s); p = a + 4 + s + (s & 1);
    if (id === 0x404) iptc(d, f); else if ((id === 0x40c || id === 0x409) && d.length > 30) f.thumbs.push(d[28] === 0xff ? { bytes: d.slice(28) } : { size: d.length }); else if (id === 0x422) await exif(d, f); else if (id === 0x424) xmp(utf(d), f); else if (id !== 0x3ed && id !== 0x425) n++; } // 3ed: dots to the inch, 425: a check sum
  if (n) add(f.other, `Notes of an editing program (${n})`);
}
/** What was read from a piece that could not be made sense of still counts. */
const sum = (f) => JSON.stringify([f.place, f.dates, f.device, f.names, f.words, f.other, f.thumbs.length]);

/* ---------- The few notes a clean copy may keep ---------- */
/** An EXIF table with nothing but the turn and, when wished, the day: no phone, no place, no program. "" when there is nothing to keep. */
export function bare(turn, day) {
  if (!(turn > 1) && !day) return null; const e = [], two4 = (id, ty, n, v) => [id >> 8, id & 255, 0, ty, ...B4(n), ...v], k = (turn > 1 ? 1 : 0) + (day ? 1 : 0), end = 8 + 2 + k * 12 + 4;
  if (turn > 1) e.push(...two4(0x112, 3, 1, [0, turn, 0, 0])); if (day) e.push(...two4(0x8769, 4, 1, B4(end)));
  const sub = day ? [0, 1, ...two4(0x9003, 2, 20, B4(end + 18)), 0, 0, 0, 0, ...of(exifDay(day)), 0] : []; return Uint8Array.from([0x4d, 0x4d, 0, 42, 0, 0, 0, 8, 0, k, ...e, 0, 0, 0, 0, ...sub]);
}
/** The colour profile alone, without anything that was put behind it. null when it is not one. */
const profile = (b) => { if (b.length < 132 || abc(b, 36, 4) !== "acsp") return null; const n = ((b[0] << 24) | (b[1] << 16) | (b[2] << 8) | b[3]) >>> 0; return n >= 132 && n <= b.length ? b.subarray(0, n) : null; };

/* ---------- JPG ---------- */
async function jpg(b) {
  const f = fresh("jpg"), parts = [], icc = []; let p = 2, end = 0, odd = 0, damaged = "", adobe = false, long = [], frame = false; const seg = (m, d) => Uint8Array.from([255, m, (d.length + 2) >> 8, (d.length + 2) & 255, ...d]);
  parts.push(b.subarray(0, 2), { exif: true });
  for (let n = 0; !end && !damaged; n++) {
    let q = p; while (q < b.length && b[q] !== 255) q++; while (q < b.length && b[q + 1] === 255) q++; odd += q - p; p = q; const m = b[p + 1]; if (p + 2 > b.length || m == null) { damaged = "It ends too early"; break; }
    if (m === 0xd9) { end = p + 2; break; } if (m === 0 || m === 1 || (m >= 0xd0 && m <= 0xd8)) { odd += 2; p += 2; continue; }
    const len = (b[p + 2] << 8) | b[p + 3], d = b.subarray(p + 4, p + 2 + len), at = p; if (len < 2 || p + 2 + len > b.length) { damaged = "A part of it is cut off"; break; } p += 2 + len; const id = abc(d, 0, 30);
    if (m === 0xe0) { if (id.startsWith("JFIF\0") && d.length >= 14) { if (!f.jfif) parts.splice(1, 0, seg(0xe0, [...d.subarray(0, 12), 0, 0])); f.jfif = true; if (d[12] * d[13]) f.thumbs.push({ size: d[12] * d[13] * 3 }); } else if (id.startsWith("JFXX")) f.thumbs.push(d[5] === 0x10 ? { bytes: d.slice(6) } : { size: d.length }); else add(f.other, "Notes of the camera"); }
    else if (m === 0xe1) { if (id.startsWith("Exif\0")) await exif(d.subarray(6), f); else if (id.startsWith("http://ns.adobe.com/xap/1.0/\0")) { const was = sum(f); if (xmp(utf(d.subarray(29)), f) && was === sum(f)) add(f.other, "Notes of a program"); } else if (abc(d, 0, 35) === "http://ns.adobe.com/xmp/extension/\0") long.push([d[71] * 16777216 + (d[72] << 16) + (d[73] << 8) + d[74], d.subarray(75)]); else add(f.other, "Notes of a program"); }
    else if (m === 0xe2 && id.startsWith("ICC_PROFILE\0")) { icc.push([d[12], d.subarray(14)]); if (icc.length === 1) parts.push({ icc: true }); }
    else if (m === 0xe2 && id.startsWith("MPF\0")) { /* the list of the pictures behind this one, see below */ } else if (m === 0xed) { if (id.startsWith("Photoshop 3.0\0")) await photoshop(d.subarray(14), f); else add(f.other, "Notes of an editing program"); }
    else if (m === 0xee && id.startsWith("Adobe") && d.length >= 12) { if (!adobe) parts.push(seg(0xee, [...d.subarray(0, 12)])); adobe = true; } // says how the colours are mixed, nothing else
    else if (m === 0xeb && id.includes("JP")) add(f.other, "A record of how the picture was made"); else if (m === 0xfe) { const s = tidy(utf(d)); /[^\s\w.,:;!?'"()/-]{4}/.test(s) && !/[\p{L}]{3}/u.test(s) ? add(f.other, "A note that cannot be read") : add(f.words, s); } else if (m >= 0xe0 && m <= 0xef) add(f.other, "Notes of the camera");
    else if (m < 0xc0 || m === 0xc8 || m > 0xde) damaged = "A part of it cannot be read";
    else {
      if (m >= 0xc0 && m <= 0xcf && m !== 0xc4 && m !== 0xcc) { frame = true; f.H = (d[1] << 8) | d[2]; f.W = (d[3] << 8) | d[4]; } if (m !== 0xda) { parts.push(b.subarray(at, p)); continue; } if (!frame) { damaged = "The picture part is missing"; break; }
      q = p; while ((q = b.indexOf(255, q)) >= 0) { const x = b[q + 1]; if (x === 0 || (x >= 0xd0 && x <= 0xd7)) q += 2; else if (x === 255) q++; else break; } if (q < 0 || q + 1 >= b.length) { damaged = "The end of the picture is missing"; break; } parts.push(b.subarray(at, q)); p = q; f.scan = true;
    }
  }
  if (!damaged && !f.scan) damaged = "The picture part is missing"; if (end) parts.push(b.subarray(end - 2, end));
  if (long.length) { long.sort((x, y) => x[0] - y[0]); const s = long.map((x) => utf(x[1])).join(""), was = sum(f); xmp(s, f); if (was === sum(f)) add(f.other, `Notes of the phone about the picture (${kb(s.length)})`); }
  icc.sort((x, y) => x[0] - y[0]); const all = new Uint8Array(icc.reduce((a, x) => a + x[1].length, 0)); let o = 0; for (const x of icc) { all.set(x[1], o); o += x[1].length; } const pr = profile(all), cp = []; if (pr) for (let i = 0, n = Math.ceil(pr.length / 65519); i < n; i++) cp.push(seg(0xe2, [...of("ICC_PROFILE\0"), i + 1, n, ...pr.subarray(i * 65519, (i + 1) * 65519)])); if (icc.length && (!pr || pr.length < all.length)) add(f.other, pr ? "Something behind the colour profile" : "A colour profile that does not work"); f.icc = !!pr;
  // Behind the picture: the film of a moving photo, a second picture, or other notes.
  if (end && end < b.length) { const t = b.subarray(end), v = find(t, "ftyp"), film = v >= 4 ? v - 4 : -1; let j = find(t, "\xff\xd8\xff"); if (film >= 0) { f.video = { size: t.length - film }; const g = find(t, "\xa9xyz", film), m = g > 0 && /([+-]\d+\.\d+)([+-]\d+\.\d+)/.exec(abc(t, g + 4, 40)); if (m) addPlace(f, +m[1], +m[2]); } if (j >= 0 && (film < 0 || j < film)) { if (f.hdr) f.gain = true; else { const e = film > j ? film : t.length; f.thumbs.push({ bytes: t.slice(j, e), second: true }); } } else if (film < 0 && t.some((x) => x)) add(f.other, `Something behind the picture (${kb(t.length)})`); odd += t.length; }
  if (odd && !end) odd = 0; f.odd = odd;
  return { f, damaged, make: (day) => { const e = bare(f.turn, day); return parts.flatMap((x) => (x.exif ? (e ? [seg(0xe1, [...of("Exif\0\0"), ...e])] : []) : x.icc ? cp : [x])); } };
}

/* ---------- PNG ---------- */
const PIC = new Set("IHDR PLTE IDAT IEND tRNS cHRM gAMA sRGB sBIT cICP mDCV mDCv cLLI cLLi bKGD hIST pHYs acTL fcTL fdAT".split(" "));
async function png(b) {
  const f = fresh("png"), parts = [b.subarray(0, 8)], v = new DataView(b.buffer, b.byteOffset, b.length); let p = 8, damaged = "", end = 0, slot = false, dat = false;
  const chunk = (t, d) => { const x = new Uint8Array(12 + d.length); x.set(B4(d.length)); x.set(of(t), 4); x.set(d, 8); x.set(B4(crc(x.subarray(4, 8 + d.length))), 8 + d.length); return x; }, text = async (k, s, raw) => {
    if (/^XML:com\.adobe\.xmp$/i.test(k)) { const was = sum(f); if (xmp(s, f) && was === sum(f)) add(f.other, "Notes of a program"); return; }
    const m = /^Raw profile type (\w+)/i.exec(k); if (m) { const h = s.replace(/^\s*\w+\s+\d+\s/, "").replace(/[^\da-f]/gi, ""), d = Uint8Array.from(h.match(/../g) || [], (x) => parseInt(x, 16)), at = find(d, "Exif\0\0"); return /exif|app1/i.test(m[1]) && (at >= 0 || d[0] === d[1]) ? exif(d.subarray(at >= 0 ? at + 6 : 0), f) : /xmp/i.test(m[1]) ? xmp(utf(d), f) : /iptc|8bim/i.test(m[1]) ? (d[0] === 0x1c ? iptc(d, f) : photoshop(d, f)) : add(f.other, "Notes of a program"); }
    if (/^(author|artist|creator)$/i.test(k)) add(f.names, s); else if (/^copyright$/i.test(k)) add(f.names, s, "Copyright: "); else if (/^(creation time|date:create|create-date|exif:DateTimeOriginal)$/i.test(k)) { const g = when(s) || (Number.isFinite(Date.parse(s)) && ((d) => [d.getFullYear(), d.getMonth() + 1, d.getDate(), d.getHours(), d.getMinutes(), d.getSeconds()])(new Date(s))); g ? addDay(f, "taken", exifDay(g)) : add(f.words, `${k}: ${s}`); } else if (/^(date:modify|modify-date|date:timestamp)$/i.test(k)) addDay(f, "changed", s); else if (/^software$/i.test(k)) add(f.other, s, "Program: "); else add(f.words, s, /^(comment|description)$/i.test(k) ? "" : tidy(k) + ": ");
  };
  while (!end) {
    if (p + 12 > b.length) { damaged = "It ends too early"; break; } const n = v.getUint32(p), t = abc(b, p + 4, 4); if (p + 12 + n > b.length || !/^[A-Za-z]{4}$/.test(t)) { damaged = "A part of it is cut off"; break; } const d = b.subarray(p + 8, p + 8 + n), at = p; p += 12 + n;
    if (t === "IHDR") { f.W = v.getUint32(at + 8); f.H = v.getUint32(at + 12); } if (t === "IDAT" && !dat) { dat = true; if (!slot) parts.push({ exif: true, first: true }); }
    if (PIC.has(t)) { parts.push(b.subarray(at, p)); if (t === "IEND") end = p; continue; }
    try {
      if (t === "iCCP") { const z = d.indexOf(0), un = z > 0 && (await unzip(d.subarray(z + 2))), pr = un && profile(un); if (pr) { f.icc = true; parts.push(chunk("iCCP", [...of("icc\0\0"), ...(await zip(pr))])); if (pr.length < un.length) add(f.other, "Something behind the colour profile"); } else add(f.other, "A colour profile that does not work"); }
      else if (t === "eXIf") { await exif(d, f); if (!slot) { slot = true; parts.push({ exif: true }); } } else if (t === "tIME") addDay(f, "changed", exifDay([(d[0] << 8) | d[1], d[2], d[3], d[4], d[5], d[6]]), "Z");
      else if (t === "tEXt" || t === "zTXt") { const z = d.indexOf(0), r = t === "tEXt" ? d.subarray(z + 1) : await unzip(d.subarray(z + 2)); r ? await text(utf(d.subarray(0, z)), utf(r)) : add(f.other, "A note that cannot be read"); }
      else if (t === "iTXt") { const z = d.indexOf(0), a = d.indexOf(0, z + 3), c = d.indexOf(0, a + 1), r = d[z + 1] ? await unzip(d.subarray(c + 1)) : d.subarray(c + 1); r ? await text(utf(d.subarray(0, z)), utf(r)) : add(f.other, "A note that cannot be read"); }
      else if (t === "caBX") add(f.other, "A record of how the picture was made"); else if (t !== "iDOT" && t !== "sPLT") add(f.other, `Notes of a program (${t}, ${kb(n)})`);
    } catch { add(f.other, "A note that cannot be read"); }
  }
  if (!damaged && !dat) damaged = "The picture part is missing"; if (end && end < b.length) { f.odd = b.length - end; add(f.other, `Something behind the picture (${kb(f.odd)}). It can be a part of an older picture`); }
  return { f, damaged, make: (day) => { const e = bare(f.turn, day); return parts.flatMap((x) => (x.exif ? (e && !(x.first && slot) ? [chunk("eXIf", e)] : []) : [x])); } }; // a mark behind the picture stays behind it: browsers take no notice of it there
}

/* ---------- WebP and GIF ---------- */
async function webp(b) {
  const f = fresh("webp"), v = new DataView(b.buffer, b.byteOffset, b.length), end = Math.min(b.length, 8 + v.getUint32(4, true)), parts = []; let damaged = v.getUint32(4, true) + 8 > b.length ? "A part of it is cut off" : "", x8 = null, pic = false;
  const chunk = (t, d) => { const x = new Uint8Array(8 + d.length + (d.length & 1)); x.set(of(t)); x.set(L4(d.length), 4); x.set(d, 8); return x; }, walk = (a, e) => { const r = []; while (a + 8 <= e) { const n = v.getUint32(a + 4, true); if (a + 8 + n > e) { damaged ||= "A part of it is cut off"; break; } r.push([abc(b, a, 4), b.subarray(a + 8, a + 8 + n), a, a + 8 + n]); a += 8 + n + (n & 1); } return r; }, KEEP = /^(ALPH|VP8 |VP8L)$/;
  for (const [t, d, a, e] of walk(12, end)) {
    if (t === "VP8X" && d.length >= 10) { x8 = d.slice(0, 10); f.W = 1 + d[4] + (d[5] << 8) + (d[6] << 16); f.H = 1 + d[7] + (d[8] << 8) + (d[9] << 16); parts.push({ x8: true }); } else if (KEEP.test(t)) { pic = true; parts.push(chunk(t, d)); if (t === "VP8 " && !x8) { f.W = (d[6] | (d[7] << 8)) & 0x3fff; f.H = (d[8] | (d[9] << 8)) & 0x3fff; } if (t === "VP8L" && !x8) { const k = d[1] | (d[2] << 8) | (d[3] << 16) | (d[4] << 24); f.W = 1 + (k & 0x3fff); f.H = 1 + ((k >> 14) & 0x3fff); f.alpha = (k >>> 28) & 1; } } else if (t === "ANIM") parts.push(chunk(t, d));
    else if (t === "ANMF") { pic = true; const sub = walk(a + 24, e); if (sub.some((s) => !KEEP.test(s[0]))) add(f.other, "Notes inside the moving picture"); const l = sub.filter((s) => KEEP.test(s[0])).map((s) => chunk(s[0], s[1])); let n = 16; for (const s of l) n += s.length; const g = new Uint8Array(n); g.set(d.subarray(0, 16)); n = 16; for (const s of l) { g.set(s, n); n += s.length; } parts.push(chunk("ANMF", g)); }
    else if (t === "ICCP") { const pr = profile(d); if (pr) { f.icc = true; parts.push(chunk("ICCP", pr)); } else add(f.other, "A colour profile that does not work"); if (pr && pr.length < d.length) add(f.other, "Something behind the colour profile"); } else if (t === "EXIF") { await exif(d.subarray(abc(d, 0, 4) === "Exif" ? 6 : 0), f); } else if (t === "XMP ") { const was = sum(f); if (xmp(utf(d), f) && was === sum(f)) add(f.other, "Notes of a program"); } else add(f.other, `Notes of a program (${kb(d.length)})`);
  }
  if (!pic) damaged ||= "The picture part is missing"; if (end < b.length && !damaged) { f.odd = b.length - end; add(f.other, `Something behind the picture (${kb(f.odd)})`); }
  return { f, damaged, make: (day) => { const e = bare(f.turn, day), l = [], need = e && !x8, h = need ? Uint8Array.from([0, 0, 0, 0, ...L4(f.W - 1).slice(0, 3), ...L4(f.H - 1).slice(0, 3)]) : x8?.slice(); if (h) { h[0] = (h[0] & ~0x2c) | (e ? 8 : 0) | (f.icc ? 0x20 : 0); if (need && f.alpha) h[0] |= 16; } if (need) l.push(chunk("VP8X", h)); for (const x of parts) l.push(x.x8 ? chunk("VP8X", h) : x); if (e) l.push(chunk("EXIF", e)); const n = l.reduce((a, x) => a + x.length, 4); return [Uint8Array.from([...of("RIFF"), ...L4(n), ...of("WEBP")]), ...l]; } };
}
async function gif(b) {
  const f = fresh("gif"), parts = []; let p = 13 + (b[10] & 128 ? 3 * 2 ** ((b[10] & 7) + 1) : 0), damaged = "", pic = false; parts.push(b.subarray(0, p)); f.W = b[6] | (b[7] << 8); f.H = b[8] | (b[9] << 8); const subs = (q) => { while (q < b.length && b[q]) q += b[q] + 1; return q + 1; }, join = (q) => { const r = []; while (q < b.length && b[q]) { r.push(b.subarray(q + 1, q + 1 + b[q])); q += b[q] + 1; } return utf(new Uint8Array(r.flatMap((x) => [...x]))); };
  for (;;) {
    const a = p, t = b[p]; if (p >= b.length) { damaged = "It ends too early"; break; } if (t === 0x3b) { parts.push(b.subarray(p, ++p)); break; } if (t === 0) { p++; continue; }
    if (t === 0x2c) { const c = b[p + 9]; p = subs(p + 10 + (c & 128 ? 3 * 2 ** ((c & 7) + 1) : 0) + 1); if (p > b.length) { damaged = "A part of it is cut off"; break; } parts.push(b.subarray(a, p)); pic = true; }
    else if (t === 0x21) { const k = b[p + 1]; p = subs(p + 2); if (p > b.length) { damaged = "A part of it is cut off"; break; } const id = abc(b, a + 3, 11); if (k === 0xf9 || k === 1 || (k === 0xff && /^(NETSCAPE2\.0|ANIMEXTS1\.0)$/.test(id))) parts.push(b.subarray(a, p)); else if (k === 0xfe) add(f.words, join(a + 2)); else if (id === "XMP DataXMP") xmp(utf(b.subarray(a + 14, p)), f); else add(f.other, "Notes of a program"); }
    else { damaged = "A part of it cannot be read"; break; }
  }
  if (!pic) damaged ||= "The picture part is missing"; if (!damaged && p < b.length) { f.odd = b.length - p; add(f.other, `Something behind the picture (${kb(f.odd)})`); } return { f, damaged, make: () => parts };
}

/* ---------- HEIC and AVIF: only read ---------- */
async function heic(b, kind) {
  const f = fresh(kind), v = new DataView(b.buffer, b.byteOffset, b.length), box = (a, e) => { const r = {}; while (a + 8 <= e) { let n = v.getUint32(a), h = 8; if (n === 1 && a + 16 <= e) { n = v.getUint32(a + 8) * 2 ** 32 + v.getUint32(a + 12); h = 16; } if (!n) n = e - a; if (n < h || a + n > e) break; (r[abc(b, a + 4, 4)] ||= []).push([a + h, a + n]); a += n; } return r; };
  const top = box(0, b.length), meta = top.meta?.[0]; if (!meta) return { f, only: true }; const m = box(meta[0] + 4, meta[1]), kinds = new Map();
  if (m.iinf) { const [a, e] = m.iinf[0]; for (const [q, z] of box(a + (b[a] ? 8 : 6), e).infe || []) { const ver = b[q], w = ver === 3 ? 4 : 2, id = w === 4 ? v.getUint32(q + 4) : v.getUint16(q + 4); kinds.set(id, [abc(b, q + 4 + w + 2, 4), abc(b, q + 10 + w, z - q - 10 - w)]); } }
  if (m.iloc) {
    let [a, e] = m.iloc[0]; const ver = b[a], S = b[a + 4] >> 4, N = b[a + 4] & 15, B = b[a + 5] >> 4, X = ver ? b[a + 5] & 15 : 0, get = (n) => { let r = 0; for (let i = 0; i < n; i++) r = r * 256 + b[a++]; return r; }; a += 6; const n = get(ver < 2 ? 2 : 4);
    for (let i = 0; i < n && a < e; i++) { const id = get(ver < 2 ? 2 : 4), how = ver ? get(2) & 15 : 0; get(2); const base = get(B), l = []; for (let k = get(2); k > 0 && a < e; k--) { get(X); const o = get(S), z = get(N); l.push([base + o + (how === 1 ? m.idat?.[0][0] || 0 : 0), z]); } const k = kinds.get(id); if (!k || how > 1 || !(k[0] === "Exif" || k[0] === "mime")) continue; const d = new Uint8Array(await new Blob(l.map(([o, z]) => b.subarray(o, o + z))).arrayBuffer()); if (d.length < 8) continue; if (k[0] === "Exif") { const o = 4 + (((d[0] << 24) | (d[1] << 16) | (d[2] << 8) | d[3]) >>> 0); await exif(d.subarray(o < d.length ? o : 4), f); } else if (/rdf\+xml/.test(k[1])) xmp(utf(d), f); }
  }
  f.turn = 1; if (top.moov || top.mpvd) f.video = { size: (top.mpvd || top.moov)[0][1] - (top.mpvd || top.moov)[0][0] }; return { f, only: true };
}

export const NAMES = { jpg: "JPG", png: "PNG", webp: "WebP", gif: "GIF", heic: "HEIC", avif: "AVIF", tif: "TIFF", bmp: "BMP", svg: "SVG", other: "" }, MIME = { jpg: "image/jpeg", png: "image/png", webp: "image/webp", gif: "image/gif" };
/** b: the bytes of a file -> {f: facts, make(day) -> parts of the clean file, damaged, only: it can be read but not cut apart} */
export async function open(b, name = "") {
  const s = abc(b, 0, 16); let r;
  if (b[0] === 255 && b[1] === 0xd8) r = await jpg(b); else if (s.startsWith("\x89PNG\r\n\x1a\n")) r = await png(b); else if (s.startsWith("RIFF") && s.slice(8, 12) === "WEBP") r = await webp(b); else if (/^GIF8[79]a/.test(s)) r = await gif(b);
  else if (s.slice(4, 8) === "ftyp" && /hei|hev|mif1|msf1|avi[fs]/.test(abc(b, 8, 40))) r = await heic(b, /avi[fs]/.test(abc(b, 8, 40)) ? "avif" : "heic");
  else if (/^(II\*\0|MM\0\*)/.test(s)) { r = { f: fresh("tif"), only: true }; await exif(b, r.f); }
  else { const k = s.startsWith("BM") ? "bmp" : /<svg[\s>]/i.test(abc(b, 0, 4000)) ? "svg" : "other"; r = { f: fresh(k), only: true, blind: k !== "bmp" }; }
  if (r.damaged) r.only = true; r.f.name = nameDay(name); return r;
}
const N = (l) => l.length > 0;
/** Which rows have something: ["place", "dates", "device", "names", "words", "thumbs", "video", "other"]. Without the day when that was kept on purpose. */
export const has = (f, kept) => ["place", "dates", "device", "names", "words", "thumbs", "video", "other"].filter((k) => (k === "video" ? f.video : k === "dates" && kept ? f.dates.some((d) => d.is !== "taken" || String(d.at) !== String(kept)) : N(f[k])));
/** The day to keep: when it was taken, else when it was last changed. */
export const dayOf = (f) => (f.dates.find((d) => d.is === "taken") || f.dates.find((d) => d.is === "changed"))?.at || null;
