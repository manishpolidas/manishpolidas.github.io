// What a PDF gives away, and whether its black boxes really hide anything. Findings are masked on screen.
import { L, el, openJs, openLib, out, stem, plural, size, uid } from "./core.js";
import { BASE, shell, button, tool, wordBoxes, job, meter, plainText, showPage, put, viewRect, reader, ocrNote } from "./kit.js";
import { handTo, saveAs, toast } from "./ui.js";

/** What stands before a value, such as "Page 3: ", may be read. */
const LABEL = /^((?:Version \d+, )?[Pp]age [\d, ]+: |By |Created |Changed |[\w ]{2,30}: )([\s\S]+)$/;
export const mask = (s) => String(s).replace(/\S+/g, (s) => ((w) => w.length < 4 ? "•".repeat(w.length) : w[0] + "•".repeat(Math.min(12, w.length - (w.length > 7 ? 2 : 1))) + (w.length > 7 ? w[w.length - 1] : ""))([...s]));
/** Text shown masked, with a button that shows it. */
export function secret(s) {
  const t = el("span.pvsec", {}, mask(s)); let on = false;
  const b = el("button.lnk", { type: "button", "aria-expanded": "false", onclick: () => { on = !on; t.textContent = on ? s : mask(s); b.textContent = on ? "Hide" : "Reveal"; b.setAttribute("aria-expanded", String(on)); } }, "Reveal");
  return el("span", {}, t, " ", b);
}

/* ---------- Text that is in the file but cannot be seen ---------- */
/** Looks at the drawn page behind every word. covered: under a dark box. unseen: nothing visible where the text is. */
export async function unseen(pg) {
  const vp = pg.getViewport({ scale: 1 }), k = Math.min(2, Math.sqrt(12e6 / (vp.width * vp.height))), v = pg.getViewport({ scale: k }), c = el("canvas"); c.width = Math.ceil(v.width); c.height = Math.ceil(v.height);
  const g = c.getContext("2d", { willReadFrequently: true });
  await pg.render({ canvas: c, canvasContext: g, viewport: v, background: "#fff", annotationMode: 1 }).promise;
  const { words } = await wordBoxes(pg), covered = [], hidden = [];
  for (const w of words) {
    if ((w.s.match(/[\p{L}\p{N}]/gu) || []).length < 2) continue;
    if (w.size < 1.2) { hidden.push({ ...w, tiny: true }); continue; }
    let dark = 0, flat = 0, n = 0;
    for (const b of w.boxes) {
      const wide = b.w >= b.h, x0 = (b.x + b.w * (wide ? 0.06 : 0.36)) * k, y0 = (b.y + b.h * (wide ? 0.36 : 0.06)) * k, W = b.w * (wide ? 0.88 : 0.38) * k, H = b.h * (wide ? 0.38 : 0.88) * k;
      if (x0 < 0 || y0 < 0 || x0 + W > c.width || y0 + H > c.height || W < 2 || H < 2) continue;
      const cuts = Math.max(3, Math.min(10, Math.round((wide ? W : H) / 5)));
      for (let i = 0; i < cuts; i++) {
        const d = wide ? g.getImageData(x0 + (W * i) / cuts, y0, Math.max(1, W / cuts), H).data : g.getImageData(x0, y0 + (H * i) / cuts, W, Math.max(1, H / cuts)).data, l = []; for (let j = 0; j < d.length; j += 4) l.push(d[j] * 0.3 + d[j + 1] * 0.59 + d[j + 2] * 0.11);
        const s = [...l].sort((a, b) => a - b), mid = s[s.length >> 1], same = l.filter((q) => Math.abs(q - mid) < 26).length / l.length; n++;
        if (same > 0.96) { flat++; if (mid < 130) dark++; }
      }
    }
    if (n && dark / n >= 0.6) covered.push(w); else if (n && flat / n > 0.95) hidden.push(w);
  }
  c.width = c.height = 1;
  return { covered, hidden, count: words.length };
}
/** Neighbouring words become one line. */
const lines = (ws) => { const r = []; for (const w of ws) { const b = w.boxes[0], p = r[r.length - 1]; if (p && Math.abs(p.y - b.y) < b.h * 0.6 && b.x >= p.x - 1 && b.x - p.x < b.h * 3) { p.s += " " + w.s; p.x = b.x + b.w; } else r.push({ s: w.s, x: b.x + b.w, y: b.y }); } return r.map((x) => x.s); };
/** Bytes -> end of every saved version, oldest first. A "fast web view" file has one extra mark. */
export function versions(bytes) {
  const e = []; for (let i = bytes.indexOf(37); i >= 0; i = bytes.indexOf(37, i + 1)) if (bytes[i + 1] === 37 && bytes[i + 2] === 69 && bytes[i + 3] === 79 && bytes[i + 4] === 70) e.push(i + 5);
  if (e.length > 1 && /\/Linearized/.test(String.fromCharCode(...bytes.subarray(0, 1024)))) e.shift();
  return e;
}
const original = async (f) => new Uint8Array(await f.file.arrayBuffer());
const bag = (t) => { const m = new Map(); for (const w of t.match(/[\p{L}\p{M}\p{N}@._-]{2,}/gu) || []) m.set(w, (m.get(w) || 0) + 1); return m; };
/** Text that an earlier saved version still holds and the last one does not: [{version, page, text}] */
async function olderText(f, now) {
  const raw = await original(f), v = versions(raw), res = []; if (f.wasLocked || v.length < 2) return { count: v.length, res };
  const skip = Math.max(0, v.length - 7); let unread = skip; for (const [i, end] of v.slice(skip, -1).entries()) try {
    const t = await plainText({ bytes: raw.slice(0, end) }); const all = bag(now.join("\n"));
    t.forEach((x, p) => { const gone = []; for (const s of x.split(/\s+/)) { const k = [...bag(s).keys()]; if (k.length && k.some((q) => !all.has(q))) gone.push(s); } if (gone.length) res.push({ version: skip + i + 1, page: p + 1, text: gone.join(" ") }); });
  } catch { unread++; }
  return { count: v.length, res, unread };
}
/** Visible area of a page grown on every side, so text outside it can be read. */
async function offPage(f) {
  const d = await openLib(f.bytes), G = 2000, box = d.getPages().map((p) => { const b = p.getCropBox(); p.setRotation({ type: "degrees", angle: 0 }); p.setMediaBox(b.x - G, b.y - G, b.width + 2 * G, b.height + 2 * G); p.setCropBox(b.x - G, b.y - G, b.width + 2 * G, b.height + 2 * G); return b; });
  const j = await openJs(await d.save()), res = [];
  for (let i = 0; i < j.numPages; i++) { const { words } = await wordBoxes(await j.getPage(i + 1)), b = box[i]; const o = words.filter((w) => { const q = w.boxes[0]; return /[\p{L}\p{N}]{2}/u.test(w.s) && (q.x + q.w < G || q.y + q.h < G || q.x > G + b.width || q.y > G + b.height); }); if (o.length) res.push({ page: i + 1, lines: lines(o) }); }
  await j.loadingTask.destroy(); return res;
}
const str = (v) => { try { return v?.decodeText ? v.decodeText() : v?.asString ? v.asString().replace(/^\//, "") : ""; } catch { return ""; } };
async function annotsOf(doc) {
  const P = await L.lib(), N = P.PDFName.of, res = [];
  doc.getPages().forEach((p, i) => { const a = p.node.lookup(N("Annots")); if (!(a instanceof P.PDFArray)) return; for (let k = 0; k < a.size(); k++) { const d = a.lookup(k); if (!(d instanceof P.PDFDict)) continue; const r = d.lookup(N("Rect")), g = (n) => str(d.lookup(N(n))); res.push({ page: i, kind: g("Subtype"), author: g("T"), text: g("Contents"), field: g("FT"), rect: r instanceof P.PDFArray ? r.asArray().map((x) => x.asNumber?.() ?? 0) : null }); } });
  return res;
}
const under = (w, an, vp) => an.some((a) => { if (!a.rect || !/^(Square|Circle|Polygon|Highlight|Stamp|FreeText|Ink|Redact|Line|PolyLine|Underline|StrikeOut)$/.test(a.kind)) return false; const [l, t, W, H] = viewRect(vp, a.rect), b = w.boxes[0], x = b.x + b.w / 2, y = b.y + b.h / 2; return x > l && x < l + W && y > t && y < t + H; });

/* ---------- Redaction checker ---------- */
export async function checkRedaction(f, progress) {
  const d = await openJs(f.bytes), doc = await openLib(f.bytes), an = await annotsOf(doc), pages = [];
  for (let i = 1; i <= d.numPages; i++) {
    progress?.((i / d.numPages) * 0.8, `Checking page ${i} of ${d.numPages}`);
    const pg = await d.getPage(i), u = await unseen(pg), vp = pg.getViewport({ scale: 1 }), mine = an.filter((a) => a.page === i - 1), fails = [];
    const loose = u.covered.filter((w) => under(w, mine, vp)), burnt = u.covered.filter((w) => !loose.includes(w));
    if (burnt.length) fails.push({ why: "Text is still in the file under a dark box. Anyone can select and copy it.", lines: lines(burnt) });
    if (loose.length) fails.push({ why: "The box is only a comment laid over the text. It can be deleted or moved, and the text can be copied.", lines: lines(loose) });
    const red = mine.filter((a) => a.kind === "Redact"); if (red.length) fails.push({ why: `${plural(red.length, "area")} marked for redaction, but the redaction was never applied.`, lines: [] });
    if (u.hidden.length) fails.push({ why: "Text that cannot be seen: white on white, too small to read, or behind a white patch.", lines: lines(u.hidden) });
    pages.push({ n: i, fails, text: u.count }); pg.cleanup();
  }
  await d.loadingTask.destroy();
  for (const o of await offPage(f).catch((e) => { console.warn(e); return []; })) { const p = pages.find((x) => x.n === o.page); if (p && o.lines.length) p.fails.push({ why: "Text outside the edge of the page. It was only cropped away: it is still in the file, and can be brought back.", lines: o.lines }); }
  progress?.(0.9, "Looking for earlier versions…");
  const now = await plainText(f), old = await olderText(f, now);
  return { pages, old };
}
const verdict = (ok, a, b) => el("div.verdict" + (ok ? "" : ".pvbad"), {}, el("b", {}, a), el("span", {}, b));
const fixes = () => el("p.acts", {}, Object.assign(tool("redact-pdf", "Redact properly"), { className: "btn" }), Object.assign(tool("sanitize-pdf", "Remove hidden data"), { className: "btn ghost" }));
const checker = { mount(root) {
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true });
  const look = async (f) => {
    res.hidden = true; const r = await job(m, null, (p) => checkRedaction(f, p), { acts: [button("Check it again", () => look(f))] }); if (!r) return;
    const bad = r.pages.filter((p) => p.fails.length), oldBad = r.old.res.length, ok = !bad.length && !oldBad, words = r.pages.some((p) => p.text);
    put(res, verdict(ok, ok ? "Pass" : "Fail", ok ? "No text was found under boxes, hidden on the page or outside its edges" : [bad.length && `${plural(bad.length, "page")} with hidden, covered or cropped text`, oldBad && "an earlier version holds removed text"].filter(Boolean).join(", ")),
      !words && ok && el("p.note", {}, "This file has no text at all, so there is nothing to copy from under a box. That is what a properly redacted, flattened file looks like."),
      r.old.count > 1 && !oldBad && el("p.small", {}, f.wasLocked ? `This file holds ${r.old.count} saved versions, but they are encrypted and could not be compared.` : `This file holds ${r.old.count} saved versions. ${r.old.unread ? `${r.old.unread} of them could not be compared. The other earlier` : "The earlier"} ones have no text that the last one lacks.`),
      oldBad && el("div.pvfail", {}, el("h3", {}, "Earlier versions inside the file"), el("p", {}, "The file was changed by adding to its end, so the text that was removed can be brought back."), el("ul", {}, r.old.res.slice(0, 40).map((x) => el("li", {}, `Version ${x.version}, page ${x.page}: `, secret(x.text.slice(0, 1500)))))),
      el("ol.pvpages", {}, r.pages.map((p) => el("li", {}, el("div", {}, el("b", {}, `Page ${p.n}`), el("span." + (p.fails.length ? "bad" : "good"), {}, p.fails.length ? "Fail" : "Pass"), p.fails.length ? button("Show page", () => showPage(f, p.n)) : ""), p.fails.map((x) => el("div", {}, el("p", {}, x.why), x.lines.length ? el("ul", {}, x.lines.slice(0, 60).map((s) => el("li", {}, secret(s)))) : ""))))),
      !ok && fixes(), el("p.small", {}, "This checks text. It cannot tell whether a picture, or writing inside a scanned picture, sits under a box. Dark boxes are found by looking at the drawn page, so unusual designs with text on patterns may be missed."));
    res.hidden = false;
  }, sh = shell(root, { onfile: look });
  sh.plate.append(m.box); root.append(res);
  return sh.dz;
} };

/* ---------- Privacy scanner ---------- */
/** Camera details and place from a JPEG's EXIF block. */
export function exif(b) {
  if (b[0] !== 0xff || b[1] !== 0xd8) return null;
  for (let p = 2; p + 4 < b.length && b[p] === 0xff; ) {
    const t = b[p + 1], n = (b[p + 2] << 8) | b[p + 3]; if (t === 0xda) break;
    if (t === 0xe1 && String.fromCharCode(...b.subarray(p + 4, p + 8)) === "Exif") try {
      const v = new DataView(b.buffer, b.byteOffset + p + 10, n - 8), le = v.getUint16(0) === 0x4949, u2 = (o) => v.getUint16(o, le), u4 = (o) => v.getUint32(o, le), r = {};
      const ifd = (o, fn) => { for (let i = 0, c = u2(o); i < c; i++) { const e = o + 2 + i * 12; fn(u2(e), u2(e + 2), u4(e + 4), e + 8); } };
      const asc = (c, e) => { const o = c > 4 ? u4(e) : e; let s = ""; for (let i = 0; i < c; i++) { const x = v.getUint8(o + i); if (!x) break; s += String.fromCharCode(x); } return s.trim(); }, deg = (e) => { const o = u4(e), q = (i) => u4(o + i * 8) / (u4(o + i * 8 + 4) || 1); return q(0) + q(1) / 60 + q(2) / 3600; };
      ifd(u4(4), (t, ty, c, e) => { if (t === 0x10f) r.make = asc(c, e); else if (t === 0x110) r.model = asc(c, e); else if (t === 0x132) r.date = asc(c, e); else if (t === 0x8825) { const g = {}; ifd(u4(e), (t2, y, c2, e2) => { if (t2 === 1 || t2 === 3) g[t2] = asc(c2, e2); if (t2 === 2 || t2 === 4) g[t2] = deg(e2); }); if (g[2] != null && g[4] != null && (g[2] || g[4])) r.gps = [(g[1] === "S" ? -1 : 1) * g[2], (g[3] === "W" ? -1 : 1) * g[4]]; } });
      return Object.keys(r).length ? r : null;
    } catch { return null; }
    p += 2 + n;
  }
  return null;
}
function a85(b) {
  const r = []; let t = 0, n = 0;
  for (const c of b) { if (c === 126) break; if (c === 122 && !n) { r.push(0, 0, 0, 0); continue; } if (c < 33 || c > 117) continue; t = t * 85 + c - 33; if (++n === 5) { r.push((t / 16777216) & 255, (t >> 16) & 255, (t >> 8) & 255, t & 255); t = n = 0; } }
  if (n > 1) { const k = n; while (n++ < 5) t = t * 85 + 84; r.push(...[(t / 16777216) & 255, (t >> 16) & 255, (t >> 8) & 255].slice(0, k - 1)); }
  return new Uint8Array(r);
}
const TRACK = /[?&](utm_\w+|gclid|fbclid|mc_eid|mc_cid|msclkid|_hsenc|mkt_tok|trk|ref_?id|cid|uid|user(?:id)?|email)=/i, SHORT = /^(bit\.ly|t\.co|tinyurl\.com|goo\.gl|ow\.ly|is\.gd|lnkd\.in|cutt\.ly|rebrand\.ly)$/i;
/** Takes place, time and camera out of the JPEG photos of a PDF. The picture itself is not touched. -> how many had some */
export function barePhotos(doc, P) {
  const N = P.PDFName.of; let n = 0;
  for (const [ref, o] of doc.context.enumerateIndirectObjects()) {
    if (!(o instanceof P.PDFRawStream) || o.dict.lookup(N("Subtype")) !== N("Image")) continue; const f = o.dict.lookup(N("Filter")), fs = f instanceof P.PDFArray ? f.asArray().map((x) => doc.context.lookup(x)) : [f]; if (fs[fs.length - 1] !== N("DCTDecode")) continue;
    // Some programs wrap the photo once more, as letters or packed. That is taken off first, or the place would stay in.
    let b = o.contents, dp = null; if (fs.length > 1) try { const w = doc.context.obj({}), l = o.dict.lookup(N("DecodeParms")); w.set(N("Filter"), doc.context.obj(fs.slice(0, -1))); if (l instanceof P.PDFArray) { dp = l.size() === fs.length ? l.lookup(fs.length - 1) : null; w.set(N("DecodeParms"), doc.context.obj(l.asArray().slice(0, -1))); } b = P.decodePDFRawStream(P.PDFRawStream.of(w, b)).decode(); } catch { continue; }
    const keep = [b.subarray(0, 2)]; if (b[0] !== 0xff || b[1] !== 0xd8) continue; let i = 2, cut = 0; while (i + 4 <= b.length && b[i] === 0xff) { const k = b[i + 1]; if (k === 0xff) { i++; continue; } if (k === 0xda || k === 0xd9) break; const z = i + 2 + (b[i + 2] << 8) + b[i + 3]; if (z > b.length) break; if (k === 0xe1 || k === 0xed || k === 0xfe) cut++; else keep.push(b.subarray(i, z)); i = z; }
    if (!cut) continue; keep.push(b.subarray(i)); const r = new Uint8Array(keep.reduce((a, x) => a + x.length, 0)); let at = 0; for (const x of keep) { r.set(x, at); at += x.length; } const d = o.dict.clone(doc.context); d.set(N("Length"), P.PDFNumber.of(r.length)); if (fs.length > 1) { d.set(N("Filter"), N("DCTDecode")); dp instanceof P.PDFDict ? d.set(N("DecodeParms"), dp) : d.delete(N("DecodeParms")); } doc.context.assign(ref, P.PDFRawStream.of(d, r)); n++;
  } return n;
}
export async function scanPrivacy(f, progress, o = {}) {
  const P = await L.lib(), N = P.PDFName.of, doc = await openLib(f.bytes), ctx = doc.context, found = [];
  const add = (level, title, why, vals = [], fix) => found.push({ level, title, why, vals: vals.filter(Boolean), fix });
  progress?.(0.05, "Reading the file's details…");
  const info = {}, I = ctx.lookup(ctx.trailerInfo.Info); if (I instanceof P.PDFDict) for (const [k, v] of I.entries()) { const s = str(ctx.lookup(v)); if (s) info[k.decodeText?.() || k.asString().slice(1)] = s; }
  let xmp = ""; try { const m = doc.catalog.lookup(N("Metadata")); if (m) xmp = new TextDecoder().decode(P.decodePDFRawStream(m).decode()); } catch {}
  const xs = [...new DOMParser().parseFromString(xmp.slice(xmp.indexOf("<"), xmp.lastIndexOf(">") + 1) || "<a/>", "text/xml").getElementsByTagName("*")], xv = (n) => { const e = xs.find((x) => x.localName === n && x.textContent.trim()); if (e) return e.textContent.trim().replace(/\s+/g, " "); for (const x of xs) for (const a of x.attributes) if (a.localName === n && a.value) return a.value; };
  const author = [...new Set([info.Author, xv("creator"), info.Company, xv("Company"), xv("LastModifiedBy"), info.LastModifiedBy].filter(Boolean))];
  if (author.length) add("medium", "Author's name", "The document properties name a person or a company.", author, "sanitize-pdf");
  const soft = [...new Set([info.Creator, xv("CreatorTool"), info.Producer !== "PDFBachat" && info.Producer].filter(Boolean))]; if (soft.length) add("low", "Software used", "Shows which program and version made the file.", soft, "sanitize-pdf");
  const dt = (s) => String(s).replace(/^D:(\d{4})(\d\d)?(\d\d)?(\d\d)?(\d\d)?.*/, (_, y, m = "01", d = "01", h = "00", i = "00") => `${d}/${m}/${y} ${h}:${i}`), dates = [info.CreationDate && "Created " + dt(info.CreationDate), info.ModDate && info.ModDate !== info.CreationDate && "Changed " + dt(info.ModDate)]; if (dates.some(Boolean)) add("low", "Dates", "Shows when the file was made and last changed.", dates, "sanitize-pdf");
  const words = [info.Title && "Title: " + info.Title, info.Subject && "Subject: " + info.Subject, info.Keywords && "Keywords: " + info.Keywords, ...Object.entries(info).filter(([k]) => !/^(Author|Company|LastModifiedBy|Creator|Producer|CreationDate|ModDate|Title|Subject|Keywords|Trapped|GTS_\w+)$/.test(k)).map(([k, v]) => `${k}: ${v}`)]; if (words.some(Boolean)) add("low", "Title and other properties", "Shown by PDF readers and search engines. Often an old file name.", words, "sanitize-pdf");
  const path = (JSON.stringify(info) + xmp).match(/(?:[A-Z]:\\{1,2}(?:Users|Documents)[^"<\n]{3,120}|\/(?:Users|home)\/[^"<\n\s]{3,120})/); if (path) add("medium", "Folder path", "The path to the file on someone's computer, often with a user name.", [path[0]], "sanitize-pdf");

  progress?.(0.12, "Looking at pictures, links and scripts…");
  const js = [], urls = new Map(), files = [], photos = [], act = [], priv = []; let thumb = 0, hiddenLayers = [];
  const walk = (o, dep = 0) => {
    if (dep > 8) return;
    if (o instanceof P.PDFArray) { for (const x of o.asArray()) if (!(x instanceof P.PDFRef)) walk(x, dep + 1); return; }
    const d = o?.dict instanceof P.PDFDict ? o.dict : o; if (!(d instanceof P.PDFDict)) return;
    const g = (k) => { try { return d.lookup(N(k)); } catch { return undefined; } }, S = str(g("S"));
    if (S === "JavaScript") { const c = g("JS"); let t = str(c); if (!t && c?.dict) try { t = new TextDecoder().decode(P.decodePDFRawStream(c).decode()); } catch {} js.push(t.trim().slice(0, 300) || "(script)"); }
    if (S === "URI") { const u = str(g("URI")); if (u) urls.set(u, (urls.get(u) || 0) + 1); }
    if (S === "Launch") act.push("Starts another program or file"); if (S === "SubmitForm") { const q = g("F"); act.push("Sends the form to " + (str(q) || (q instanceof P.PDFDict && str(q.lookup(N("F")))) || "an address")); } if (S === "ImportData") act.push("Loads data from another file");
    if (str(g("Type")) === "Filespec" && g("EF")) files.push(str(g("UF")) || str(g("F")) || "unnamed");
    if (g("PieceInfo")) priv.push(1); if (g("Thumb")) thumb++;
    if (o !== d && str(g("Subtype")) === "Image") { const flt = g("Filter"), fs = flt instanceof P.PDFArray ? flt.asArray().map(str) : [str(flt)]; if (fs[fs.length - 1] === "DCTDecode" && o.contents) photos.push([o, fs]); }
    for (const v of d.values()) if (!(v instanceof P.PDFRef)) walk(v, dep + 1);
  };
  for (const [, o] of ctx.enumerateIndirectObjects()) walk(o);
  const cams = new Set(), gps = [];
  for (const [o, fs] of photos.slice(0, 2000)) { let b = o.contents; if (fs[0] === "ASCII85Decode") { b = a85(b); fs.shift(); } if (fs.length > 1) try { b = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("deflate"))).arrayBuffer()); } catch { continue; } const x = exif(b); if (!x) continue; if (x.gps) gps.push(x.gps.map((v) => v.toFixed(5)).join(", ")); const c = [x.make, x.model, x.date].filter(Boolean).join(" "); if (c) cams.add(c); }
  if (gps.length) add("high", "Where photos were taken", `GPS position kept in ${plural(gps.length, "photo")}. It can point to a home or workplace.`, [...new Set(gps)], "sanitize-pdf");
  if (cams.size) add("medium", "Camera details in photos", "Phone or camera model and the time of the picture.", [...cams], "sanitize-pdf");
  if (js.length) add("high", "JavaScript", `${plural(js.length, "script")} hidden in the file, able to run on opening or later.`, js, "sanitize-pdf");
  if (act.length) add("high", "Actions that reach outside the file", "Clicking or opening can do this.", [...new Set(act)], "sanitize-pdf");
  if (files.length) add("high", "Attached files", "Other files travel inside this PDF.", [...new Set(files)], "sanitize-pdf");
  const host = (u) => { try { return new URL(u).hostname; } catch { return ""; } }, web = [...urls.keys()], tr = web.filter((u) => TRACK.test(u) || SHORT.test(host(u))), mails = web.filter((u) => /^(mailto|tel):/i.test(u));
  if (tr.length) add("medium", "Links that can track the reader", "These addresses carry a tag or a short link that can tell the sender who clicked.", tr, "sanitize-pdf");
  const hosts = [...new Set(web.map(host).filter(Boolean))]; if (hosts.length) add("low", "Links to websites", `${plural(web.filter(host).length, "address")}`.replace("addresss", "addresses") + " in the file. The sites see the reader's IP address when a link is opened.", hosts);
  if (mails.length) add("low", "Links to people", "Email or phone links.", mails);
  try { const oc = doc.catalog.lookup(N("OCProperties"))?.lookup(N("D"))?.lookup(N("OFF")); if (oc?.size()) for (let i = 0; i < oc.size(); i++) hiddenLayers.push(str(oc.lookup(i)?.lookup(N("Name"))) || "unnamed layer"); } catch {}
  if (hiddenLayers.length) add("high", "Hidden layers", "Layers that are switched off but still in the file.", hiddenLayers, "redact-pdf");
  if (priv.length || thumb) add("low", "Leftovers from the program", [priv.length && "private editing data", thumb && plural(thumb, "page preview")].filter(Boolean).join(" and ") + " that may show an older state of the page.", [], "sanitize-pdf");
  const an = await annotsOf(doc), notes = an.filter((a) => !/^(Link|Widget|Popup)$/.test(a.kind));
  if (notes.length) { const who = [...new Set(notes.map((a) => a.author).filter(Boolean))]; add(who.length || notes.some((a) => a.text) ? "medium" : "low", "Comments and markings", `${plural(notes.length, "comment or marking").replace(/markings$/, "markings").replace("comment or", notes.length > 1 ? "comments or" : "comment or")}${who.length ? ` by ${who.length > 1 ? who.length + " people" : "one person"}` : ""}.`, [...who.map((w) => "By " + w), ...notes.map((a) => a.text).filter(Boolean).map((t) => t.slice(0, 200))], "flatten-pdf"); }
  try { const v = doc.getForm().getFields().map((x) => { let y = ""; try { y = x.getText?.() || (x.isChecked?.() ? "ticked" : "") || (x.getSelected && [x.getSelected()].flat().join(", ")) || ""; } catch {} return y && `${x.getName()}: ${y}`; }).filter(Boolean); if (v.length) add("medium", "Filled in form fields", `${plural(v.length, "field")} with an answer that can be read or changed.`, v, "flatten-pdf"); } catch {}

  const d = await openJs(f.bytes), cov = [], hid = [], fullText = [];
  for (let i = 1; i <= d.numPages; i++) { progress?.(0.15 + (i / d.numPages) * 0.6, `Checking page ${i} of ${d.numPages}`); const pg = await d.getPage(i), u = await unseen(pg); lines(u.covered).forEach((s) => cov.push(`Page ${i}: ${s}`)); lines(u.hidden).forEach((s) => hid.push(`Page ${i}: ${s}`)); pg.cleanup(); }
  await d.loadingTask.destroy();
  if (cov.length) add("high", "Text under black boxes", "Failed redaction: the text is covered, not removed, and can be copied.", cov, "redact-pdf");
  if (hid.length) add("medium", "Text that cannot be seen", "White on white, too small, or behind a patch. It can still be copied and searched.", hid, "redact-pdf");
  progress?.(0.8, "Looking outside the page edges…");
  try { const o = await offPage(f); if (o.length) add("medium", "Text outside the page", "Cropped away, but still in the file.", o.flatMap((x) => x.lines.map((s) => `Page ${x.page}: ${s}`)), "redact-pdf"); } catch (e) { console.warn(e); }
  progress?.(0.9, "Looking for personal data…");
  const text = await plainText(f, (p, t) => progress?.(0.86 + p * 0.12, t), o), old = await olderText(f, text);
  if (old.count > 1) add(old.res.length ? "high" : "medium", "Earlier versions", `The file holds ${old.count} saved versions. ${old.res.length ? "Text that was removed is still there." : "Older content may be recoverable. A signed file can have this for a good reason."}`, old.res.map((x) => `Version ${x.version}, page ${x.page}: ${x.text.slice(0, 200)}`), "sanitize-pdf");
  const { detect, DOUBT } = await import("./private.js"), by = new Map();
  text.forEach((t, i) => { for (const h of detect(t)) { const l = h.type === DOUBT ? "Possible phone numbers" : h.label, g = by.get(l) || by.set(l, new Map()).get(l); if (!g.has(h.value)) g.set(h.value, new Set()); g.get(h.value).add(i + 1); } });
  for (const [label, g] of by) add(/^Possible/.test(label) ? "low" : /email|phone|date/i.test(label) ? "medium" : "high", `${label} in the text`, `${plural(g.size, "value")} found by pattern. Check them: some may be something else, and names and addresses are not looked for.`, [...g].map(([v, p]) => `Page ${[...p].slice(0, 5).join(", ")}: ${v}`), "redact-pdf");
  const W = { high: 26, medium: 11, low: 3 }, O = { high: 0, medium: 1, low: 2 }; found.sort((a, b) => O[a.level] - O[b.level]);
  const score = Math.min(100, found.reduce((a, x) => a + W[x.level], 0));
  return { found, score, level: found.some((x) => x.level === "high") ? "High" : score >= 11 ? "Medium" : "Low", noText: !text.join("").trim(), note: ocrNote(text, o.langs || "eng") };
}
/** Takes the file along to the list of links. */
const linkList = (f) => el("p", {}, button("See every link and where it leads", async (e) => { const b = e.currentTarget; b.disabled = true; try { await handTo(BASE() + "where-links-lead/", [{ name: f.name, blob: f.wasLocked ? new Blob([f.bytes], { type: "application/pdf" }) : f.file }]); } catch { toast("This browser could not pass the file on. Open “Check links in a PDF” and add it there."); b.disabled = false; } }));
const scanner = { mount(root) {
  const res = el("div.plate.out", { hidden: true });
  const FIX = { "redact-pdf": "Open Redact", "sanitize-pdf": "Remove it", "flatten-pdf": "Flatten the file" };
  const val = (v, x) => { if (/^(Dates|Software used|Links to websites)$/.test(x.title)) return el("li", {}, v); const m = v.match(LABEL); return el("li", {}, m ? m[1] : "", secret(m ? m[2] : v)); };
  const rd = reader((x, o, p) => { res.hidden = true; return scanPrivacy(x, p, o); });
  const sh = shell(root, { onfile: (x) => rd.open(x) });
  rd.done = (f, r) => {
    rd.scans = /OCR/.test(r.note);
    const n = (l) => r.found.filter((x) => x.level === l).length;
    put(res, verdict(r.level === "Low", `${r.level} risk`, `Score ${r.score} of 100`), el("div.pvbar", { role: "img", "aria-label": `Risk ${r.score} of 100` }, el("i", { style: { width: Math.max(2, r.score) + "%" } })),
      el("p", {}, r.found.length ? `${plural(r.found.length, "thing")} to know before you share this file: ${n("high")} serious, ${n("medium")} moderate, ${n("low")} minor.` : "Nothing was found."),
      r.note && el("p.note", {}, r.note),
      el("ul.pvlist", {}, r.found.map((x) => el("li." + x.level, {}, el("div", {}, el("em", {}, { high: "Serious", medium: "Moderate", low: "Minor" }[x.level]), el("h3", {}, x.title), x.fix ? tool(x.fix, FIX[x.fix]) : ""), el("p", {}, x.why), x.vals.length ? el("details", { open: x.vals.length < 4 }, el("summary", {}, plural(x.vals.length, "detail")), el("ul", {}, x.vals.slice(0, 100).map((v) => val(v, x)))) : "", x.title === "Links to websites" && linkList(f)))),
      r.found.length ? fixes() : "", el("p.acts", {}, button("Save this list", () => saveAs(out(stem(f.name) + "-privacy.txt", [`Privacy scan of ${f.name}`, `${r.level} risk, score ${r.score} of 100`, "", ...r.found.flatMap((x) => [`[${{ high: "Serious", medium: "Moderate", low: "Minor" }[x.level]}] ${x.title}`, x.why, ...x.vals.slice(0, 100).map((v) => { const m = /^(Dates|Software used|Links to websites)$/.test(x.title) ? [0, v, ""] : v.match(LABEL); return "  - " + (m ? m[1] + mask(m[2]) : mask(v)); }), ""])].join("\n"))))),
      el("p.small", {}, "Values are masked here and in the saved list. The score adds up what was found. It is a guide, not a guarantee that nothing else is in the file."));
    res.hidden = false;
  };
  sh.dz.box.after(el("p.small.te-first", {}, "For a photo, use ", el("a", { href: document.documentElement.dataset.base + "photo-date-place/" }, "Remove location from photos"), " To see if a file is for the right person, use ", el("a", { href: document.documentElement.dataset.base + "right-person/" }, "Check the recipient's name")));
  sh.step("Scanned pages", rd.box, rd.meter); root.append(res);
  return sh.dz;
} };
export default { "pdf-privacy-scanner": scanner, "redaction-checker": checker };
