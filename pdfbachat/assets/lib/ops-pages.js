// Tools that move, stamp and describe pages.
import { L, $, el, UserError, idle, pages, rangeName, stem, plural, size, openJs, openLib, paperHere, savePdf, gc, render, toBytes, visual, rawSize, visualSize, drawLine, measure, stdFont, encodable, embedPic, uprightPic, blocks, rgbOf, intake, out, tick, loadImage, canvasOf, content, seen } from "./core.js";
import { runner, dropzone, fields, meter, results, beside, toast, dialog, askPassword, field, errorText, trackLate, asWords } from "./ui.js";
import { bring, hold, drop, isTagged } from "./tags.js";
import { partsOf, lineOf, inkOf, today, pageLine, writePicture } from "./purpose.js";
import { dayWay } from "./langs.js";

export const MM = 72 / 25.4;
export const SIZES = { A4: [595.28, 841.89], Letter: [612, 792], A3: [841.89, 1190.55], A5: [419.53, 595.28], Legal: [612, 1008] };
const sizeOpts = Object.keys(SIZES).map((k) => [k, k]), sheetHere = paperHere() === "letter" ? "Letter" : "A4";
const POS = [["tl", "Top left"], ["tc", "Top centre"], ["tr", "Top right"], ["ml", "Middle left"], ["mc", "Centre"], ["mr", "Middle right"], ["bl", "Bottom left"], ["bc", "Bottom centre"], ["br", "Bottom right"]];
const EDGE = POS.filter(([k]) => k[0] !== "m");
const FONTS = [["sans", "Sans (Helvetica)"], ["serif", "Serif (Times)"], ["mono", "Typewriter (Courier)"]];
const rangeOpt = { id: "pages", label: "Pages", type: "text", placeholder: "All", hint: "For example 1-3, 5, 8-last, odd or even. Empty means every page.", pick: true };
const range = (s, n) => pages(String(s || "").replace(/\s*([-–])\s*/g, "$1"), n);
// What was put where, for the pictures beside the result: doc -> [{page, x, y, w, h, W, H}], y from the top.
const spots = new WeakMap(), spot = (page, o) => { let l = spots.get(page.doc); if (!l) spots.set(page.doc, (l = [])); l.push({ page, ...o }); };
const pdfOut = async (name, doc, extra) => { const l = spots.get(doc), at = l && new Map(doc.getPages().map((p, i) => [p, i])); return out(name, await savePdf(doc), { ...(l && { seen: seen(l.map((o) => ({ ...o, p: at.get(o.page) }))) }), ...extra }); };
const clean = (s) => String(s).replace(/[\\/:*?"<>|\x00-\x1f]+/g, " ").replace(/\s+/g, " ").trim().replace(/^([^]{0,79}[^\ud800-\udbff])[^]*$/, "$1") || "untitled";
const pad = (n, max) => String(n).padStart(String(max).length, "0");
const seq = (a, b) => Array.from({ length: b - a }, (_, i) => a + i);
const textOf = (o) => { try { return o?.decodeText?.() ?? ""; } catch { return ""; } };
const turnOf = (p) => ((p.getRotation().angle % 360) + 360) % 360;

/* ---------- Page plumbing on pdf-lib ---------- */
const memo = (fn) => { const w = new WeakMap(); return (k, ...a) => { if (!w.has(k)) w.set(k, fn(k, ...a)); return w.get(k); }; };
/** Named destinations: name -> destination array. */
const named = memo((doc) => {
  const P = gc.P, N = P.PDFName.of, C = doc.context, map = new Map(), seen = new Set();
  const val = (v) => { v = C.lookup(v); if (v instanceof P.PDFDict) v = C.lookup(v.get(N("D"))); return v instanceof P.PDFArray ? v : null; };
  const walk = (node) => {
    node = C.lookup(node); if (!(node instanceof P.PDFDict) || seen.has(node)) return; seen.add(node);
    const names = C.lookup(node.get(N("Names"))), kids = C.lookup(node.get(N("Kids")));
    if (names instanceof P.PDFArray) for (let i = 0; i + 1 < names.size(); i += 2) { const v = val(names.get(i + 1)); if (v) map.set(textOf(C.lookup(names.get(i))), v); }
    if (kids instanceof P.PDFArray) kids.asArray().forEach(walk);
  };
  const names = C.lookup(doc.catalog.get(N("Names"))), old = C.lookup(doc.catalog.get(N("Dests")));
  if (names instanceof P.PDFDict) walk(names.get(N("Dests")));
  if (old instanceof P.PDFDict) for (const [k, v] of old.entries()) { const a = val(v); if (a) map.set(k.decodeText(), a); }
  return map;
});
/** Any /Dest or /D value -> its array, or null. */
function destOf(doc, d) {
  const P = gc.P; d = doc.context.lookup(d);
  if (d instanceof P.PDFDict) d = doc.context.lookup(d.get(P.PDFName.of("D")));
  if (d instanceof P.PDFArray) return d;
  return d ? named(doc).get(textOf(d)) || null : null;
}
const leaves = memo((doc) => doc.context.enumerateIndirectObjects().filter(([, o]) => o instanceof gc.P.PDFPageLeaf).map(([r]) => r));

/** Keep only form fields that still have a box on some page of doc. */
export function pruneFields(doc) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, af = C.lookup(doc.catalog.get(N("AcroForm")));
  if (!(af instanceof P.PDFDict)) return 0;
  const live = new Set();
  for (const p of doc.getPages()) for (const a of p.node.Annots()?.asArray() || []) if (a instanceof P.PDFRef) live.add(a.tag);
  const seen = new Set();
  const keep = (r) => {
    const d = C.lookup(r); if (!(d instanceof P.PDFDict) || seen.has(d)) return false; seen.add(d);
    const kids = C.lookup(d.get(N("Kids")));
    if (kids instanceof P.PDFArray && kids.size()) { const k = kids.asArray().filter(keep); d.set(N("Kids"), C.obj(k)); return k.length > 0; }
    return r instanceof P.PDFRef && live.has(r.tag);
  };
  const f = C.lookup(af.get(N("Fields"))), left = f instanceof P.PDFArray ? f.asArray().filter(keep) : [];
  if (left.length) { af.set(N("Fields"), C.obj(left)); af.delete(N("XFA")); } else doc.catalog.delete(N("AcroForm"));
  return left.length;
}
/** Copy pages from src to dst (not yet added). Links stay alive when their target comes along, form fields and layers are kept,
 *  and pages that were not asked for never travel inside the new file. */
export async function carry(dst, src, ix) {
  const P = (gc.P = await L.lib()), N = P.PDFName.of, C = dst.context, S = src.context, sp = src.getPages();
  const cp = P.PDFObjectCopier.for(S, C), to = new Map(), res = [], tags = [];
  for (const r of leaves(src)) cp.traversedObjects.set(r, P.PDFNull);
  for (const i of ix) if (!to.has(i)) { const r = C.nextRef(); to.set(i, r); cp.traversedObjects.set(sp[i].ref, r); }
  const at = new Map(sp.map((p, i) => [p.ref.tag, i])), used = new Set();
  for (const i of ix) {
    const node = cp.copy(sp[i].node), again = used.has(i), ref = again ? C.nextRef() : to.get(i); used.add(i);
    const c = C.lookup(node.get(N("Contents"))), an = C.lookup(node.get(N("Annots"))), ann = [];
    if (c instanceof P.PDFArray) node.set(N("Contents"), C.obj([...c.asArray()]));
    for (const k of ["B", "StructParents", "PieceInfo"]) node.delete(N(k));
    if (an instanceof P.PDFArray) {
      const list = an.asArray().map((r) => (r instanceof P.PDFDict ? C.register(r) : r)); node.set(N("Annots"), C.obj(list));
      const from = S.lookup(sp[i].node.get(N("Annots")))?.asArray() || [];
      const dead = new Set(); list.forEach((r, k) => { if (from[k] instanceof P.PDFRef) ann.push([from[k].tag, r]); });
      list.forEach((r, k) => {
        const d = C.lookup(r), o = S.lookup(from[k]); if (!(d instanceof P.PDFDict) || !(o instanceof P.PDFDict)) return;
        if (!again) d.set(N("P"), ref);
        const act = S.lookup(o.get(N("A"))), go = act instanceof P.PDFDict && act.get(N("S")) === N("GoTo");
        if (!go && !o.has(N("Dest"))) return;
        const arr = destOf(src, go ? act.get(N("D")) : o.get(N("Dest"))), t = arr && at.get(arr.get(0)?.tag);
        d.delete(N("A")); d.delete(N("Dest"));
        if (t == null || !to.has(t)) dead.add(r); else d.set(N("Dest"), C.obj([to.get(t), ...arr.asArray().slice(1).map((x) => cp.copy(x))]));
      });
      if (dead.size) node.set(N("Annots"), C.obj(list.filter((r) => !dead.has(r))));
    }
    C.assign(ref, node);
    res.push(P.PDFPage.of(node, ref, dst)); tags.push({ page: res[res.length - 1], i, ann });
  }
  const cat = src.catalog, dc = dst.catalog, af = S.lookup(cat.get(N("AcroForm")));
  if (af instanceof P.PDFDict) {
    const tops = new Map();
    for (const p of res) for (const r of p.node.Annots()?.asArray() || []) {
      let d = C.lookup(r), q = r; if (!(d instanceof P.PDFDict) || d.get(N("Subtype")) !== N("Widget")) continue;
      for (let k = 0; k < 50 && d.get(N("Parent")) instanceof P.PDFRef; k++) { const up = d.get(N("Parent")), u = C.lookup(up); if (!(u instanceof P.PDFDict)) break; q = up; d = u; }
      if (q instanceof P.PDFRef) tops.set(q.tag, q);
    }
    if (tops.size) {
      let form = C.lookup(dc.get(N("AcroForm")));
      if (!(form instanceof P.PDFDict)) { form = C.obj({ Fields: [] }); dc.set(N("AcroForm"), C.register(form)); for (const k of ["DA", "Q", "NeedAppearances", "DR"]) if (af.has(N(k))) form.set(N(k), cp.copy(S.lookup(af.get(N(k))))); }
      else { const a = C.lookup(form.get(N("DR"))), b = S.lookup(af.get(N("DR"))), fa = a instanceof P.PDFDict && C.lookup(a.get(N("Font"))), fb = b instanceof P.PDFDict && S.lookup(b.get(N("Font"))); if (fa instanceof P.PDFDict && fb instanceof P.PDFDict) for (const [k, v] of fb.entries()) if (!fa.has(k)) fa.set(k, cp.copy(v)); }
      const F = C.lookup(form.get(N("Fields"))), names = new Set(F.asArray().map((r) => textOf(C.lookup(C.lookup(r)?.get(N("T"))))));
      for (const r of tops.values()) {
        const d = C.lookup(r), t = textOf(C.lookup(d.get(N("T")))); let n = t, k = 2;
        while (names.has(n)) n = `${t}_${k++}`;
        if (n !== t) d.set(N("T"), P.PDFHexString.fromText(n));
        names.add(n); F.push(r);
      }
    }
  }
  const oc = S.lookup(cat.get(N("OCProperties")));
  if (oc instanceof P.PDFDict) {
    const mine = C.lookup(dc.get(N("OCProperties"))), theirs = cp.copy(oc);
    if (!(mine instanceof P.PDFDict)) dc.set(N("OCProperties"), theirs);
    else {
      const add = (a, b, k) => { a = C.lookup(a); b = C.lookup(b); if (!(a instanceof P.PDFDict) || !(b instanceof P.PDFDict)) return; const y = C.lookup(b.get(N(k))); if (!(y instanceof P.PDFArray)) return; const x = C.lookup(a.get(N(k))); if (x instanceof P.PDFArray) y.asArray().forEach((v) => x.push(v)); else a.set(N(k), C.obj([...y.asArray()])); };
      add(mine, theirs, "OCGs"); for (const k of ["ON", "OFF", "Order", "AS"]) add(mine.get(N("D")), theirs.get(N("D")), k);
    }
  }
  bring(dst, src, cp, tags);
  return res;
}
/** Attached files of a document: [[name, place of the file]]. */
export function attached(doc) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, res = [], seen = new Set();
  const walk = (n, deep) => { n = C.lookup(n); if (!(n instanceof P.PDFDict) || seen.has(n) || deep > 30) return; seen.add(n); const l = C.lookup(n.get(N("Names"))), k = C.lookup(n.get(N("Kids"))); if (l instanceof P.PDFArray) for (let i = 0; i + 1 < l.size(); i += 2) { const t = C.lookup(l.get(i)); res.push([t?.decodeText?.() ?? "file", l.get(i + 1)]); } if (k instanceof P.PDFArray) for (const x of k.asArray()) walk(x, deep + 1); };
  const names = C.lookup(doc.catalog.get(N("Names"))); if (names instanceof P.PDFDict) walk(names.get(N("EmbeddedFiles")), 0); return res;
}
/** The attached files of srcs go along into dst. -> how many */
export function attach(dst, srcs) {
  const P = gc.P, N = P.PDFName.of, C = dst.context, all = [], had = new Set();
  for (const s of srcs) { let l = []; try { l = attached(s); } catch (e) { console.warn(e); } if (!l.length) continue; const cp = P.PDFObjectCopier.for(s.context, C); for (const [name, v] of l) try { let n = name, i = 2; while (had.has(n)) n = name.replace(/(\.[^.]*)?$/, ` (${i++})$1`); had.add(n); all.push([n, cp.copy(v)]); } catch (e) { console.warn(e); } }
  if (!all.length) return 0; all.sort((a, b) => (a[0] < b[0] ? -1 : 1)); const names = C.lookup(dst.catalog.get(N("Names"))) instanceof P.PDFDict ? C.lookup(dst.catalog.get(N("Names"))) : C.obj({});
  names.set(N("EmbeddedFiles"), C.register(C.obj({ Names: all.flatMap(([n, v]) => [P.PDFHexString.fromText(n), v]) }))); dst.catalog.set(N("Names"), names); return all.length;
}
/** What is said when they are left out. */
export const leftFiles = (src) => { const n = attached(src).length; return n ? ` ${n === 1 ? "The attached file is" : `The ${n} attached files are`} not in the new ${n === 1 ? "file" : "files"}.` : ""; };
/** The names of the pages (i, ii, 1, 2, A-1) of a document: one {p: start, s: way of counting, n: number} for each page, or null when it has none. */
export function labelsOf(doc) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, got = new Map(), walk = (n, deep) => { n = C.lookup(n); if (!(n instanceof P.PDFDict) || deep > 30) return; const l = C.lookup(n.get(N("Nums"))), k = C.lookup(n.get(N("Kids"))); if (l instanceof P.PDFArray) for (let i = 0; i + 1 < l.size(); i += 2) { const d = C.lookup(l.get(i + 1)); if (d instanceof P.PDFDict) got.set(C.lookup(l.get(i)).asNumber(), d); } if (k instanceof P.PDFArray) for (const x of k.asArray()) walk(x, deep + 1); };
  try { walk(doc.catalog.get(N("PageLabels")), 0); } catch { return null; } if (!got.size) return null; let d = null, at = 0;
  return doc.getPages().map((_, i) => { if (got.has(i)) { d = got.get(i); at = i; } const S = d && C.lookup(d.get(N("S"))), T = d && C.lookup(d.get(N("P"))), St = d && C.lookup(d.get(N("St"))); return { s: S ? S.asString().slice(1) : d ? "" : "D", p: T?.decodeText?.() || "", n: (St?.asNumber?.() ?? 1) + i - at }; });
}
/** list: for each page of doc the name it keeps, or undefined for a page that had none. */
export function setLabels(doc, list) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, nums = []; let last = null; list.forEach((x, i) => { x ||= { s: "D", p: "", n: i + 1 }; if (!last || x.s !== last.s || x.p !== last.p || (x.s && x.n !== last.n + 1)) nums.push(i, C.obj({ ...(x.s && { S: x.s, St: x.n }), ...(x.p && { P: P.PDFHexString.fromText(x.p) }) })); last = x; });
  doc.catalog.set(N("PageLabels"), C.register(C.obj({ Nums: nums })));
}
/** Bookmarks moved onto new page numbers; those leading nowhere go, their children move up. */
const sift = (list, to) => list.flatMap((b) => { const kids = sift(b.kids, to); return to.has(b.page) ? [{ ...b, page: to.get(b.page), kids }] : kids; });
/** A new document with some pages of src, its title and the bookmarks that still lead somewhere. */
export async function part(src, ix, { marks = true } = {}) {
  const P = (gc.P = await L.lib()), d = await P.PDFDocument.create({ updateMetadata: false });
  for (const p of await carry(d, src, ix)) d.addPage(p);
  pruneFields(d);
  for (const k of ["Title", "Author", "Subject"]) try { const t = src["get" + k](); if (t) d["set" + k](t); } catch {}
  if (src.catalog.getViewerPreferences()?.getDisplayDocTitle()) d.catalog.getOrCreateViewerPreferences().setDisplayDocTitle(true);
  if (marks) { const to = new Map(); ix.forEach((p, i) => to.has(p) || to.set(p, i)); const t = sift(readOutline(src), to); if (t.length) writeOutline(d, t); const n = labelsOf(src); if (n) setLabels(d, ix.map((i) => n[i])); }
  return d;
}
/** Change page order, or drop pages, inside the same document so everything else stays. */
export function keepPages(doc, ix) {
  const names = labelsOf(doc); hold(doc); const P = gc.P, N = P.PDFName.of, C = doc.context, all = doc.getPages(), root = doc.catalog.get(N("Pages")), tree = C.lookup(root), marks = readOutline(doc);
  for (const p of all) for (const k of P.PDFPageLeaf.InheritableEntries) { const v = p.node.getInheritableAttribute(N(k)); if (v && !p.node.has(N(k))) p.node.set(N(k), v); }
  const stay = new Set(ix);
  all.forEach((p, i) => { if (stay.has(i)) p.node.set(N("Parent"), root); else C.delete(p.ref); });
  tree.set(N("Kids"), C.obj(ix.map((i) => all[i].ref))); tree.set(N("Count"), P.PDFNumber.of(ix.length));
  for (const k of ["Resources", "MediaBox", "CropBox", "Rotate"]) tree.delete(N(k));
  doc.pageCache.invalidate(); doc.pageCount = undefined;
  if (stay.size < all.length) { pruneFields(doc); const to = new Map(ix.map((p, i) => [p, i])); if (marks.length) writeOutline(doc, sift(marks, to)); }
  doc.catalog.delete(N("PageLabels")); if (names) setLabels(doc, ix.map((i) => names[i])); doc.catalog.delete(N("OpenAction"));
}

/* ---------- Bookmarks ---------- */
/** [{title, page (-1 when it leads elsewhere), rest, act, open, F, C, kids}] */
export function readOutline(doc) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, at = new Map(doc.getPages().map((p, i) => [p.ref.tag, i])), seen = new Set();
  const level = (first) => {
    const res = [];
    for (let r = first, d; (d = C.lookup(r)) instanceof P.PDFDict && !seen.has(d); r = d.get(N("Next"))) {
      seen.add(d);
      const act = C.lookup(d.get(N("A"))), go = act instanceof P.PDFDict && act.get(N("S")) === N("GoTo");
      const arr = destOf(doc, d.has(N("Dest")) ? d.get(N("Dest")) : go ? act.get(N("D")) : null), f = arr?.get(0), p = f instanceof P.PDFRef ? at.get(f.tag) : f instanceof P.PDFNumber ? f.asNumber() : null;
      const n = C.lookup(d.get(N("Count")));
      res.push({ title: textOf(C.lookup(d.get(N("Title")))).replace(/\s+/g, " ").trim() || "Untitled", page: p ?? -1, rest: p != null ? arr.asArray().slice(1).map((x) => { x = C.lookup(x); return x instanceof P.PDFName ? x.decodeText() : x instanceof P.PDFNumber ? x.asNumber() : null; }) : null, act: p == null && act && !go ? d.get(N("A")) : null, open: !(n instanceof P.PDFNumber && n.asNumber() < 0), F: C.lookup(d.get(N("F")))?.asNumber?.(), C: C.lookup(d.get(N("C")))?.asArray?.().map((x) => C.lookup(x).asNumber()), kids: level(d.get(N("First"))) });
    }
    return res;
  };
  const o = C.lookup(doc.catalog.get(N("Outlines")));
  return o instanceof P.PDFDict ? level(o.get(N("First"))) : [];
}
export function writeOutline(doc, tree) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, ps = doc.getPages();
  if (!tree.length) { doc.catalog.delete(N("Outlines")); if (doc.catalog.get(N("PageMode")) === N("UseOutlines")) doc.catalog.delete(N("PageMode")); return; }
  const root = C.nextRef();
  const level = (list, up) => {
    const refs = list.map(() => C.nextRef()); let seen = 0;
    list.forEach((b, i) => {
      const d = C.obj({}), n = b.kids.length ? level(b.kids, refs[i]) : null;
      d.set(N("Title"), P.PDFHexString.fromText(b.title)); d.set(N("Parent"), up);
      if (i) d.set(N("Prev"), refs[i - 1]); if (i < list.length - 1) d.set(N("Next"), refs[i + 1]);
      if (n) { d.set(N("First"), n.first); d.set(N("Last"), n.last); d.set(N("Count"), P.PDFNumber.of(b.open ? n.seen : -n.seen)); if (b.open) seen += n.seen; }
      if (ps[b.page]) d.set(N("Dest"), C.obj([ps[b.page].ref, ...(b.rest?.length ? b.rest : ["XYZ", null, null, null])])); else if (b.act) d.set(N("A"), b.act);
      if (b.F) d.set(N("F"), P.PDFNumber.of(b.F)); if (b.C) d.set(N("C"), C.obj(b.C));
      C.assign(refs[i], d); seen++;
    });
    return { first: refs[0], last: refs[refs.length - 1], seen };
  };
  const t = level(tree, root);
  C.assign(root, C.obj({ Type: "Outlines", First: t.first, Last: t.last, Count: t.seen }));
  doc.catalog.set(N("Outlines"), root); doc.catalog.set(N("PageMode"), N("UseOutlines"));
}

/* ---------- Turning pages into content ---------- */
const boxOf = (a) => { const v = a.asArray().map((x) => a.context.lookup(x)?.asNumber?.() || 0); return [Math.min(v[0], v[2]), Math.min(v[1], v[3]), Math.max(v[0], v[2]), Math.max(v[1], v[3])]; };
const looks = new WeakMap();
/** Many programs store what was typed in a form box without how it looks. Such boxes get their look here, before they become part of the page. -> {done: written straight on a page, sig: there is a signature} */
export async function fillLooks(doc) {
  if (looks.has(doc)) return looks.get(doc); const P = (gc.P = await L.lib()), N = P.PDFName.of, C = doc.context, af = C.lookup(doc.catalog.get(N("AcroForm"))); let done = 0, sig = false;
  if (af instanceof P.PDFDict) {
    const again = C.lookup(af.get(N("NeedAppearances"))) === P.PDFBool.True, st = await stamper(doc), font = await doc.embedFont(P.StandardFonts.Helvetica), has = new Set(font.getCharacterSet());
    for (const f of doc.getForm().getFields()) {
      if (f instanceof P.PDFSignature) { sig ||= !!C.lookup(f.acroField.dict.get(N("V"))); continue; }
      const miss = f.acroField.getWidgets().filter((w) => again || !w.dict.has(N("AP"))); if (!miss.length) continue;
      const tick = f instanceof P.PDFCheckBox || f instanceof P.PDFRadioGroup; let t = ""; if (!tick) try { t = f.getText?.() || [f.getSelected?.() || []].flat().join(", "); } catch {}
      // pdf-lib prints "?" for letters the font lacks instead of failing, so ask first
      try { if ([...t].some((c) => !/\s/.test(c) && !has.has(c.codePointAt(0)))) throw 0; f.updateAppearances(tick ? undefined : font); } catch {
        if (!t) continue;
        for (const w of miss) { // scripts Helvetica lacks are written straight on the page
          const pg = doc.getPages().find((p) => p.node.Annots()?.asArray().some((r) => C.lookup(r) === w.dict)), r = w.getRectangle(), lines = t.split("\n"), sz = Math.min(12, (r.height / lines.length) * 0.72), y = lines.length > 1 ? r.y + r.height - sz * 1.1 : r.y + (r.height - sz * 0.7) / 2; w.dict.delete(N("AP")); if (!pg) continue;
          pg.contentStream = undefined; for (const [i, l] of lines.entries()) await st.line(pg, l, { size: sz }, r.x + 2, y - i * sz * 1.25); pg.contentStream = undefined; done++;
        }
      }
    }
    await doc.flush();
  }
  const r = { done, sig }; looks.set(doc, r); return r;
}
/** The same, for pages that only want the pages right: a form that is broken never stops them. -> doc */
export async function dressed(doc) { try { await fillLooks(doc); } catch (e) { console.warn(e); looks.set(doc, { done: 0, sig: false }); } return doc; }
/** Paint what comments and form boxes look like into the page, then drop them. Returns {done, left}. */
export function flattenAnnots(doc, page, { links = false, only, keep = false } = {}) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, list = page.node.Annots()?.asArray() || [], stay = [], ops = []; let done = 0, left = 0;
  const nums = (d, k) => C.lookup(d.get(N(k)))?.asArray?.().map((x) => C.lookup(x)?.asNumber?.() ?? 0);
  const col = (d) => { const c = nums(d, "C"); return c?.length === 3 ? c : c?.length === 1 ? [c[0], c[0], c[0]] : null; };
  for (const r of list) {
    const d = C.lookup(r); if (!(d instanceof P.PDFDict)) continue;
    const sub = d.get(N("Subtype"))?.decodeText?.(), F = C.lookup(d.get(N("F")))?.asNumber?.() || 0;
    if (only && !only(sub)) { stay.push(r); continue; }
    if (sub === "Link") { if (links) stay.push(r); continue; }
    if (sub === "Popup" || F & 2 || F & 32) continue;
    const ap = C.lookup(d.get(N("AP"))); let ref = ap instanceof P.PDFDict ? ap.get(N("N")) : null, st = C.lookup(ref);
    if (st instanceof P.PDFDict) { ref = d.has(N("AS")) ? st.get(C.lookup(d.get(N("AS")))) : null; st = C.lookup(ref); }
    const rc = d.has(N("Rect")) ? boxOf(C.lookup(d.get(N("Rect")))) : null;
    if (st instanceof P.PDFStream && ref instanceof P.PDFRef && rc) {
      const bb = st.dict.has(N("BBox")) ? boxOf(C.lookup(st.dict.get(N("BBox")))) : [0, 0, rc[2] - rc[0], rc[3] - rc[1]], m = nums(st.dict, "Matrix") || [1, 0, 0, 1, 0, 0];
      const pt = [[0, 1], [2, 1], [0, 3], [2, 3]].map(([i, j]) => [bb[i] * m[0] + bb[j] * m[2] + m[4], bb[i] * m[1] + bb[j] * m[3] + m[5]]), xs = pt.map((p) => p[0]), ys = pt.map((p) => p[1]);
      const x0 = Math.min(...xs), y0 = Math.min(...ys), w = Math.max(...xs) - x0, h = Math.max(...ys) - y0;
      if (w > 0 && h > 0 && rc[2] > rc[0] && rc[3] > rc[1]) {
        st.dict.set(N("Type"), N("XObject")); st.dict.set(N("Subtype"), N("Form")); if (!st.dict.has(N("BBox"))) st.dict.set(N("BBox"), C.obj(bb));
        const sx = (rc[2] - rc[0]) / w, sy = (rc[3] - rc[1]) / h;
        ops.push(P.pushGraphicsState(), P.concatTransformationMatrix(sx, 0, 0, sy, rc[0] - x0 * sx, rc[1] - y0 * sy), P.drawObject(page.node.newXObject("Ann", ref)), P.popGraphicsState()); done++;
      }
      continue;
    }
    if (sub === "Widget") { if (keep && textOf(C.lookup(d.get(N("V")) ?? C.lookup(d.get(N("Parent")))?.get?.(N("V"))))) { stay.push(r); left++; } continue; }
    const q = nums(d, "QuadPoints"), c = col(d) || [1, 0.9, 0.2];
    if (q?.length >= 8 && /Highlight|Underline|StrikeOut|Squiggly/.test(sub)) {
      const hi = sub === "Highlight", gs = page.node.newExtGState("GSm", C.obj({ Type: "ExtGState", BM: hi ? "Multiply" : "Normal", ca: C.lookup(d.get(N("CA")))?.asNumber?.() ?? 1 }));
      ops.push(P.pushGraphicsState(), P.setGraphicsState(gs), P.setFillingRgbColor(...c));
      for (let i = 0; i + 7 < q.length; i += 8) { const X = [q[i], q[i + 2], q[i + 4], q[i + 6]], Y = [q[i + 1], q[i + 3], q[i + 5], q[i + 7]], x = Math.min(...X), y = Math.min(...Y), w = Math.max(...X) - x, h = Math.max(...Y) - y; ops.push(P.rectangle(x, hi ? y : sub === "StrikeOut" ? y + h * 0.4 : y + h * 0.06, w, hi ? h : Math.max(0.6, h * 0.06)), P.fill()); }
      ops.push(P.popGraphicsState()); done++; continue;
    }
    stay.push(r); left++;
  }
  if (ops.length) { page.contentStream = undefined; page.pushOperators(...ops); page.contentStream = undefined; }
  if (list.length) { page.node.normalize(); page.node.set(N("Annots"), C.obj(stay)); }
  return { done, left };
}
/** Pages as drawable forms, upright and cut to the crop box: [{ref, w, h}]. */
export async function asForms(dst, src, ix) {
  const P = (gc.P = await L.lib()), all = src.getPages(), ps = ix.map((i) => all[i]); await dressed(src);
  for (const p of new Set(ps)) { if (!p.node.Contents()) p.pushOperators(P.pushGraphicsState(), P.popGraphicsState()); flattenAnnots(src, p); p.node.set(P.PDFName.of("Annots"), src.context.obj([])); }
  const bx = ps.map((p) => p.getCropBox()), rot = ps.map(turnOf);
  const forms = await dst.embedPages(ps, bx.map((b) => ({ left: b.x, bottom: b.y, right: b.x + b.width, top: b.y + b.height })), bx.map((b, i) => (rot[i] === 90 ? [0, -1, 1, 0, -b.y, b.x + b.width] : rot[i] === 180 ? [-1, 0, 0, -1, b.x + b.width, b.y + b.height] : rot[i] === 270 ? [0, 1, -1, 0, b.y + b.height, -b.x] : [1, 0, 0, 1, -b.x, -b.y])));
  let late = performance.now(); for (const f of forms) { if (performance.now() - late > 40) { await tick(); late = performance.now(); } await f.embed(); }
  await dst.flush();
  return forms.map((f, i) => ({ ref: f.ref, w: rot[i] % 180 ? bx[i].height : bx[i].width, h: rot[i] % 180 ? bx[i].width : bx[i].height }));
}
/** Paint a form with matrix m on a page. */
export function put(page, f, m, { opacity, clear, name = "Fm" } = {}) {
  const P = gc.P, ops = [P.pushGraphicsState()];
  if (opacity != null && opacity < 1) ops.push(P.setGraphicsState(page.node.newExtGState("GSo", page.doc.context.obj({ Type: "ExtGState", ca: opacity, CA: opacity }))));
  if (clear) ops.push(P.setGraphicsState(page.node.newExtGState("GSc", page.doc.context.obj({ Type: "ExtGState", BM: "Multiply" })))); // its white lets the page show
  if (clear || (opacity != null && opacity < 1)) { const o = page.doc.context.lookup(f.ref); if (o?.dict && !o.dict.has(P.PDFName.of("Group"))) o.dict.set(P.PDFName.of("Group"), page.doc.context.obj({ S: "Transparency", I: true, K: false })); } // as one picture: white words on a bar stay white
  ops.push(P.concatTransformationMatrix(...m), P.drawObject(page.node.newXObject(name, f.ref)), P.popGraphicsState());
  page.pushOperators(...ops);
}
/** Fit form f in a cell, centred. */
function fit(page, f, x, y, w, h) {
  const s = Math.min(w / f.w, h / f.h), dx = x + (w - f.w * s) / 2, dy = y + (h - f.h * s) / 2;
  put(page, f, [s, 0, 0, s, dx, dy]);
  return { x: dx, y: dy, w: f.w * s, h: f.h * s };
}
/** Replace all a page shows with one picture; it becomes upright, w by h points. */
export async function pictureOf(doc, page, bytes, w, h) {
  const P = (gc.P = await L.lib()), N = P.PDFName.of, C = doc.context, im = await embedPic(doc, bytes); drop(doc);
  page.node.normalize();
  page.node.set(N("Contents"), C.obj([])); page.node.set(N("Resources"), C.obj({ Font: {}, XObject: {}, ExtGState: {} })); page.node.set(N("Annots"), C.obj([]));
  for (const k of ["CropBox", "TrimBox", "BleedBox", "ArtBox", "Group", "Thumb", "PieceInfo", "B", "StructParents", "UserUnit"]) page.node.delete(N(k));
  page.node.set(N("CropBox"), C.obj([0, 0, w, h])); page.node.set(N("Rotate"), C.obj(0));
  page.setMediaBox(0, 0, w, h); page.contentStream = undefined;
  page.drawImage(im, { x: 0, y: 0, width: w, height: h });
}
/** core visual() with a stream of its own, so over and under can both be used on a page. plain: decoration, which a screen reader need not read. */
export async function onPage(page, fn, under, plain) { if (plain && isTagged(page.doc)) { const P = gc.P, draw = fn; fn = async (o) => { page.pushOperators(P.PDFOperator.of("BMC", [P.PDFName.of("Artifact")])); await draw(o); page.pushOperators(P.PDFOperator.of("EMC")); }; } page.contentStream = undefined; if (under && !page.node.Contents()) page.node.set(gc.P.PDFName.of("Contents"), page.doc.context.obj([page.doc.context.register(page.doc.context.stream(""))])); await visual(page, fn, { under }); page.contentStream = undefined; }

/** Text and pictures kept once in the file however often they are stamped. */
export async function stamper(doc) {
  const P = (gc.P = await L.lib()), C = doc.context, kept = new Map();
  const make = async (key, w, h, draw) => {
    if (kept.has(key)) return kept.get(key);
    const pg = P.PDFPage.create(doc); await draw(pg);
    const f = { ref: C.register(C.formXObject(pg.contentStream?.operators || [], { BBox: [-w * 0.05 - 2, -h * 0.3, w * 1.05 + 2, h * 1.3], Resources: pg.node.Resources(), Group: { Type: "Group", S: "Transparency" } })), w, h };
    kept.set(key, f); return f;
  };
  const text = async (s, st) => { const lines = s.split("\n"), ws = await Promise.all(lines.map((l) => measure(doc, l, st))), w = Math.max(...ws), lh = st.size * 1.25; return make(JSON.stringify([s, st]), w, lh * lines.length, async (pg) => { for (let i = 0; i < lines.length; i++) await drawLine(doc, pg, lines[i], { ...st, x: (w - ws[i]) / 2, y: lh * (lines.length - 1 - i) + st.size * 0.32 }); }); };
  return {
    make, text,
    /** One line, baseline at x,y. Latin is written straight on the page; other scripts are one shared picture. */
    async line(page, s, st, x, y) { if (encodable(await stdFont(doc, st.fam, st.bold, st.italic), s)) return drawLine(doc, page, s, { ...st, x, y }); const f = await text(s, st); put(page, f, [1, 0, 0, 1, x, y - st.size * 0.32], { name: "Tx" }); },
  };
}
const corner = (pos, W, H, w, h, m) => ({ x: pos[1] === "l" ? m : pos[1] === "r" ? W - m - w : (W - w) / 2, y: pos[0] === "b" ? m : pos[0] === "t" ? H - m - h : (H - h) / 2 });

/* ---------- Looking at pages ---------- */
/** Pixels that differ from the paper colour, lone specks removed. */
export function ink(c, thr = 36, specks = true) {
  const w = c.width, h = c.height, d = c.getContext("2d").getImageData(0, 0, w, h).data, hist = [0, 1, 2].map(() => new Uint32Array(256)), m = new Uint8Array(w * h);
  for (let i = 0; i < d.length; i += 4 * 7) for (let k = 0; k < 3; k++) hist[k][d[i + k]]++;
  const bg = hist.map((a) => { const n = a.reduce((x, y) => x + y, 0) / 2; let s = 0, i = 0; while (i < 255 && (s += a[i]) < n) i++; return i; });
  for (let i = 0, j = 0; i < d.length; i += 4, j++) if (Math.abs(d[i] - bg[0]) > thr || Math.abs(d[i + 1] - bg[1]) > thr || Math.abs(d[i + 2] - bg[2]) > thr) m[j] = 1;
  if (!specks) return { m, w, h };
  const r = new Uint8Array(w * h);
  for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const j = y * w + x; if (m[j] && m[j - 1] + m[j + 1] + m[j - w] + m[j + w] + m[j - w - 1] + m[j - w + 1] + m[j + w - 1] + m[j + w + 1] > 1) r[j] = 1; }
  return { m: r, w, h };
}
export function isBlank(c, level) {
  const edge = level === "loose" ? 0.05 : level === "normal" ? 0.01 : 0, { m, w, h } = ink(c, level === "strict" ? 10 : level === "normal" ? 36 : 60, level !== "strict");
  const ex = Math.round(w * edge), ey = Math.round(h * edge); let n = 0;
  for (let y = ey; y < h - ey; y++) for (let x = ex; x < w - ex; x++) n += m[y * w + x];
  return n / (w * h) <= { strict: 0, normal: 4e-5, loose: 1.5e-3 }[level];
}
async function blanks(bytes, level, progress) {
  const d = await openJs(bytes), res = []; let cv;
  try { for (let i = 1; i <= d.numPages; i++) { cv = await render(await d.getPage(i), { width: 500, canvas: cv }); if (isBlank(cv, level)) res.push(i - 1); progress?.((i / d.numPages) * 0.8, `Looking at page ${i} of ${d.numPages}`); } }
  finally { await d.loadingTask.destroy(); } return res;
}
/** Margins around the content, as fractions: {l, t, r, b}; null for an empty page. */
export function marginsOf(c) {
  const { m, w, h } = ink(c, 24); let x0 = w, y0 = h, x1 = -1, y1 = -1;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (m[y * w + x]) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  return x1 < 0 ? null : { l: x0 / w, t: y0 / h, r: 1 - (x1 + 1) / w, b: 1 - (y1 + 1) / h };
}

/* ---------- Live preview on top of the standard page ---------- */
/** def.paint(doc, ctx) stamps a document; ctx: {opts, file, total, index(i), files}.
    Optional: picture(file, opts) -> canvas for a tool that takes pictures too, all(ctx) to run over all files at once, say(opts, files) a line under the preview, dress(root, preview) and onopen(files) to arrange the page. */
function live(def) {
  const run = def.run || (async ({ file, opts, progress }) => {
    const doc = await openLib(file.bytes); progress(0.3, "Writing on the pages");
    const note = await def.paint(doc, { opts, file, total: doc.getPageCount(), index: (i) => i, files: [file] });
    return { outs: [await pdfOut(`${stem(file.name)}-${def.tag}.pdf`, doc)], note: typeof note === "string" ? note : "" };
  });
  return {
    each: true, multi: true, ...def, run,
    mount(root, tool) {
      let files = [], F, k = 0, turn = 0, timer; const opened = new WeakMap();
      const cv = el("canvas", { "aria-label": "Preview of the page", role: "img" }), at = el("span.small"), msg = el("p.small");
      const step = (d) => { k = Math.min(files[0].pages - 1, Math.max(0, k + d)); draw(); };
      const prev = el("button.ib", { type: "button", "aria-label": "Previous page", onclick: () => step(-1) }, "‹"), next = el("button.ib", { type: "button", "aria-label": "Next page", onclick: () => step(1) }, "›");
      const size = el("button.lnk.pv-size", { type: "button", onclick: () => (size.textContent = sec.classList.toggle("big") ? "Smaller picture" : "Larger picture") }, "Larger picture"); // only on a phone
      const sec = el("section.step.pv-at", { hidden: true }, el("h2", {}, "Preview"), el("div.tools", {}, prev, at, next), el("div.pv-pg", {}, cv), size, msg);
      const shows = (x) => !!(x?.pdf || (x && def.picture));
      const api = runner(root, { ...def, each: !def.all && (def.each ?? true), run: def.all || run, onfiles(fs, f) { const ch = fs[0] !== files[0]; files = [...fs]; F = f; if (ch) k = 0; sec.hidden = !shows(fs[0]); if (shows(fs[0])) draw(); def.onopen?.(files); } }, tool);
      beside($(".work", root), sec, $(".flds", root).closest(".step")); def.dress?.(root, sec);
      async function draw() {
        const me = ++turn, file = files[0]; if (!file) return;
        at.textContent = file.pdf ? `Page ${k + 1} of ${file.pages}` : file.name; prev.disabled = !k; next.disabled = k >= file.pages - 1; prev.hidden = next.hidden = !file.pdf;
        const show = (c) => { cv.width = c.width; cv.height = c.height; cv.getContext("2d").drawImage(c, 0, 0); msg.textContent = def.say?.(F.val, files) || ""; };
        try {
          if (!file.pdf) { const c = await def.picture(file, { ...F.val }, true); if (me === turn) show(canvasOf(c, c.width * Math.min(1, 1000 / c.width), c.height * Math.min(1, 1000 / c.width))); return; }
          if (!opened.has(file)) opened.set(file, openLib(file.bytes));
          const one = await part(await opened.get(file), [k], { marks: false });
          let miss = ""; try { await def.paint(one, { opts: { ...F.val }, file, files, total: file.pages, index: () => k, preview: true }); } catch (e) { if (!(e instanceof UserError)) throw e; miss = e.message; } // the page is shown as it is, with what is still missing
          const d = await openJs(await savePdf(one)); if (me !== turn) return d.loadingTask.destroy();
          const c = await render(await d.getPage(1), { width: 560 }); await d.loadingTask.destroy();
          if (me === turn) { show(c); if (miss) msg.textContent = miss; }
        } catch (e) { if (me === turn) msg.textContent = e instanceof UserError ? e.message : "No preview for this page."; if (!(e instanceof UserError)) console.warn(e); }
      }
      const later = (e) => { if (!files.length || e.target.closest(".drop")) return; clearTimeout(timer); timer = setTimeout(draw, 350); };
      root.addEventListener("input", later); root.addEventListener("change", later);
      return api;
    },
  };
}

/* ---------- Split ---------- */
/** How many bytes each object weighs and which objects each page needs. */
export function weigh(doc) {
  const P = gc.P, C = doc.context, skip = new Set(leaves(doc).map((r) => r.tag)), Par = P.PDFName.of("Parent"), kg = new Map();
  const uses = doc.getPages().map((p) => {
    const seen = new Set(), st = [p.node, p.node.Resources()];
    while (st.length) {
      const o = st.pop();
      if (o instanceof P.PDFRef) { if (seen.has(o.tag) || skip.has(o.tag)) continue; seen.add(o.tag); const v = C.lookup(o); if (!v) continue; if (!kg.has(o.tag)) kg.set(o.tag, v instanceof P.PDFStream ? v.sizeInBytes() + 20 : v.sizeInBytes() * 0.35); st.push(v); }
      else if (o instanceof P.PDFDict) { for (const [k, v] of o.entries()) if (k !== Par) st.push(v); }
      else if (o instanceof P.PDFArray) st.push(...o.asArray());
      else if (o?.dict instanceof P.PDFDict) st.push(...o.dict.values());
    }
    return seen;
  });
  return { uses, kg };
}
const blankOpt = { id: "level", label: "How blank is blank", type: "select", def: "normal", options: [["strict", "Completely empty"], ["normal", "Allow small specks"], ["loose", "Allow stains or a page number"]] };
/** Which pages go into which file. n: pages in the PDF, got: what was looked up in it, {top: its bookmarks, blank: its blank pages, texts: the words of each page, small and without spaces}. Not for "size". */
function plan(n, o, got) {
  let sets = [], note = ""; const cut = (starts, names) => { const s = [...new Set([0, ...starts])].sort((a, b) => a - b); return s.map((a, i) => ({ ix: seq(a, s[i + 1] ?? n), name: names?.get(a) })); };
  if (o.mode === "every") sets = seq(0, n).map((i) => ({ ix: [i] }));
  else if (o.mode === "n") { const k = Math.max(1, Math.round(o.n || 1)); sets = cut(seq(0, Math.ceil(n / k)).map((i) => i * k)); }
  else if (o.mode === "ranges") {
    const g = String(o.ranges).split(";").map((x) => x.trim()).filter(Boolean);
    if (!g.length) throw new UserError("Type the ranges first, for example 1-3; 4-6.");
    sets = g.map((x) => ({ ix: range(x, n) }));
    const miss = n - new Set(sets.flatMap((s) => s.ix)).size; if (miss) note = `${plural(miss, "page")} of the original ${miss === 1 ? "is" : "are"} in none of the files.`;
    else if (n > 1 && g.length === 1 && sets[0].ix.length === n && sets[0].ix.every((p, i) => p === i)) note = "This is one file with every page. A comma keeps pages in one file, a semicolon starts a new one: 1-3; 4-6.";
  } else if (o.mode === "marks") {
    const { top } = got; if (!top.length) throw new UserError("This PDF has no bookmarks. The Bookmarks tool can add them, or split by ranges.");
    const names = new Map(); for (const b of top) if (!names.has(b.page)) names.set(b.page, b.title);
    sets = cut([...names.keys()], names); if (!names.has(0)) sets[0].name = "Start";
  } else if (o.mode === "blank") {
    const b = new Set(got.blank); if (!b.size) throw idle("No blank pages were found, so there is nowhere to split.");
    let cur = []; for (let i = 0; i <= n; i++) { if (i === n || b.has(i)) { if (cur.some((x) => !b.has(x))) { sets.push({ ix: cur }); cur = []; } if (o.drop) cur = []; else if (i < n) cur.push(i); } else cur.push(i); }
    if (cur.length && sets.length) sets.at(-1).ix.push(...cur); // blank pages at the very end
    if (!sets.length) throw new UserError("Every page looks blank at this setting. Try a stricter one.");
    note = `Blank: page ${[...b].map((i) => i + 1).join(", ")}.`;
  } else if (o.mode === "text") {
    const q = o.text.toLowerCase().replace(/\s+/g, ""); if (!q) throw new UserError("Type the text to look for."); const hit = got.texts.flatMap((t, i) => (t.includes(q) ? [i] : []));
    if (!hit.length) throw new UserError(got.texts.some(Boolean) ? `“${o.text}” was not found on any page.` : "This PDF has no text to search: it looks like a scan. Run OCR on it first.");
    sets = cut(hit); note = `Found on ${plural(hit.length, "page")}.`;
  }
  if (sets.length > 2000) throw new UserError("That would make more than 2,000 files. Choose larger parts."); return { sets, note };
}
const tops = (src) => readOutline(src).filter((b) => b.page >= 0);
async function textsOf(bytes, progress) {
  const d = await openJs(bytes), res = []; try { for (let i = 1; i <= d.numPages; i++) { res.push((await content(await d.getPage(i))).items.map((x) => x.str).join("").replace(/\s+/g, "").toLowerCase()); progress((0.5 * i) / d.numPages, `Reading page ${i} of ${d.numPages}`); } } finally { await d.loadingTask.destroy(); } return res;
}
const split = {
  multi: false, action: "Split PDF",
  opts: [
    { id: "mode", label: "Split", type: "select", options: [["every", "Every page on its own"], ["n", "Every few pages"], ["ranges", "Page ranges I type"], ["size", "By file size"], ["marks", "At bookmarks"], ["blank", "At blank pages"], ["text", "Where a text appears"]] },
    { id: "n", label: "Pages in each file", type: "number", def: 2, min: 1, step: 1, show: (o) => o.mode === "n" },
    { id: "ranges", label: "Ranges", type: "text", placeholder: "1-3; 4-6; 7, 9", hint: "A semicolon starts a new file. 7, 9 puts both pages in one file.", pick: "groups", show: (o) => o.mode === "ranges" },
    { id: "mb", label: "Largest size (MB)", type: "number", def: 5, min: 0.05, step: 0.05, show: (o) => o.mode === "size" },
    { ...blankOpt, show: (o) => o.mode === "blank" },
    { id: "drop", label: "Leave the blank pages out", type: "check", def: true, show: (o) => o.mode === "blank" },
    { id: "text", label: "Text to look for", type: "text", placeholder: "Invoice no", hint: "A new file starts on every page that has it. Capitals do not matter.", show: (o) => o.mode === "text" },
  ],
  async mount(root, tool) { return (await import("./split-say.js")).mount(root, tool, split, { plan, tops, blanks, textsOf, weigh, open: async (b) => { gc.P = await L.lib(); return openLib(b); } }); },
  async run({ file, opts: o, progress }) {
    gc.P = await L.lib(); const src = await openLib(file.bytes), n = src.getPageCount(), base = stem(file.name), pn = (ix) => (ix.length === 1 ? `page-${pad(ix[0] + 1, n)}` : `pages-${rangeName(ix)}`);
    if (o.mode === "size") {
      const lim = (o.mb || 1) * 1e6, { uses, kg } = weigh(src); let a = 0, over = 0; const outs = [];
      while (a < n) {
        const seen = new Set(); let w = 1200, b = a;
        while (b < n) { let add = 400; for (const t of uses[b]) if (!seen.has(t)) add += kg.get(t) || 0; if (b > a && w + add > lim) break; w += add; uses[b].forEach((t) => seen.add(t)); b++; }
        for (;;) { const ix = seq(a, b), by = await savePdf(await part(src, ix)); if (by.length > lim && b - a > 1) { b = Math.max(a + 1, Math.min(b - 1, a + Math.floor(((b - a) * lim) / by.length))); continue; } if (by.length > lim) over++; outs.push(out(`${base}-${pn(ix)}.pdf`, by, { note: plural(ix.length, "page") })); break; }
        a = b; progress(a / n, `${plural(outs.length, "file")} so far`); await tick();
      }
      return { outs, note: over ? `${plural(over, "page")} ${over === 1 ? "is" : "are"} bigger than ${o.mb} MB alone and could not be made smaller by splitting. Compress the PDF first.` : outs.length === 1 ? `This PDF is not larger than ${o.mb} MB, so it stays one file.` : leftFiles(src).trim() };
    }
    if (o.mode === "text" && !o.text.trim()) throw new UserError("Type the text to look for."); // before the whole file is read
    const { sets, note } = plan(n, o, { top: o.mode === "marks" && tops(src), blank: o.mode === "blank" && (await blanks(file.bytes, o.level, progress)), texts: o.mode === "text" && (await textsOf(file.bytes, progress)) });
    const outs = [];
    for (const [i, s] of sets.entries()) {
      outs.push(await pdfOut(s.name ? `${pad(i + 1, sets.length)} ${clean(s.name)}.pdf` : `${base}-${pn(s.ix)}.pdf`, await part(src, s.ix), { note: s.name ? `${plural(s.ix.length, "page")}, from page ${s.ix[0] + 1}` : plural(s.ix.length, "page") }));
      progress(0.5 + (0.5 * i) / sets.length, `File ${i + 1} of ${sets.length}`); await tick();
    }
    return { outs, note: ((note || "") + leftFiles(src)).trim() };
  },
};
const half = {
  each: true, action: "Split in half",
  opts: [
    { id: "mode", label: "Split", type: "select", options: [["count", "The file, into two halves"], ["v", "Each page down the middle (left and right)"], ["h", "Each page across (top and bottom)"]] },
    { id: "at", label: "Where to cut", hint: "Move it if the fold of the book is not in the centre.", type: "range", def: 50, min: 20, max: 80, step: 0.5, unit: "%", show: (o) => o.mode !== "count" },
    { id: "rtl", label: "Right half first", hint: "For Urdu, Arabic and Hebrew books.", type: "check", show: (o) => o.mode === "v" },
    { id: "wide", label: "Leave upright pages whole", hint: "Useful when the cover was scanned as a single page.", type: "check", show: (o) => o.mode === "v" },
    { ...rangeOpt, show: (o) => o.mode !== "count", hint: "Pages to slice. The others stay whole. Empty means every page." },
  ],
  async run({ file, opts: o }) {
    gc.P = await L.lib(); const src = await openLib(file.bytes), n = src.getPageCount(), base = stem(file.name);
    if (o.mode === "count") { if (n < 2) throw new UserError("This PDF has one page. Choose to split each page instead."); const k = Math.ceil(n / 2), mk = (a, b) => part(src, seq(a, b)), to = (a, b) => (a === b ? `page ${a}` : `pages ${a} to ${b}`); return { outs: [await pdfOut(`${base}-first-half.pdf`, await mk(0, k), { note: to(1, k) }), await pdfOut(`${base}-second-half.pdf`, await mk(k, n), { note: to(k + 1, n) })], note: leftFiles(src).trim() }; }
    const on = new Set(range(o.pages, n)), sp = src.getPages(), ix = [], cuts = []; let s = 0;
    for (let i = 0; i < n; i++) { const { w, h } = rawSize(sp[i]); if (!on.has(i) || (o.mode === "v" && o.wide && h > w)) { ix.push(i); cuts.push(null); continue; } s++; const f = o.at / 100, z = { l: 0, t: 0, r: 0, b: 0 }, two = o.mode === "v" ? [{ ...z, r: w * (1 - f) }, { ...z, l: w * f }] : [{ ...z, b: h * (1 - f) }, { ...z, t: h * f }]; if (o.mode === "v" && o.rtl) two.reverse(); ix.push(i, i); cuts.push(...two); }
    if (!s) throw new UserError("No page was sliced. Untick “Leave upright pages whole” or change the pages.");
    const d = await part(src, ix); attach(d, [src]); d.getPages().forEach((p, i) => cuts[i] && cropTo(p, cuts[i]));
    return { outs: [await pdfOut(`${base}-halves.pdf`, d)], note: `${plural(s, "page")} sliced, ${plural(ix.length, "page")} in the new file. Each half hides the other half rather than deleting it: a PDF editor can bring it back. Use Crop with “Really remove” if that matters.` };
  },
};
const extract = {
  each: true, action: "Extract pages",
  opts: [{ ...rangeOpt, placeholder: "1-3, 5, 8-last", hint: "Pages come out in the order you type them. odd and even also work.", pick: "order" }, { id: "each", label: "Save as", type: "select", options: [["one", "One PDF"], ["many", "One PDF for each page"]] }],
  async run({ file, opts: o, progress }) {
    if (!o.pages.trim()) throw new UserError("Type which pages to take, for example 2-4, 7.");
    const src = await openLib(file.bytes), n = src.getPageCount(), ix = range(o.pages, n);
    if (o.each === "one") return { outs: [await pdfOut(`${stem(file.name)}-pages-${rangeName(ix)}.pdf`, await part(src, ix))], note: `${plural(ix.length, "page")} of ${n}.${leftFiles(src)}` };
    const outs = []; for (const [k, i] of ix.entries()) { outs.push(await pdfOut(`${stem(file.name)}-page-${pad(i + 1, n)}.pdf`, await part(src, [i]))); progress(k / ix.length, `Page ${i + 1}`); }
    return { outs, note: leftFiles(src).trim() };
  },
};
const reverse = {
  each: true, action: "Reverse pages",
  async run({ file }) { gc.P = await L.lib(); const d = await openLib(file.bytes), n = d.getPageCount(); if (n < 2) throw idle("This PDF has one page, so there is nothing to reverse."); keepPages(d, seq(0, n).reverse()); return [await pdfOut(`${stem(file.name)}-reversed.pdf`, d)]; },
};
const mix = {
  min: 2, order: true, action: "Mix PDFs",
  opts: [
    { id: "k", label: "Pages to take from each file in turn", type: "number", def: 1, min: 1, step: 1 },
    { id: "rev", label: "Read every second file backwards", hint: "Tick this for a one-side scanner: fronts in the first file, then the stack turned over for the backs.", type: "check" },
    { id: "rest", label: "When one file runs out", type: "select", options: [["keep", "Go on with the others"], ["stop", "Stop there"]] },
  ],
  async run({ files, opts: o, progress }) {
    const P = (gc.P = await L.lib()), d = await P.PDFDocument.create({ updateMetadata: false }), k = Math.max(1, Math.round(o.k || 1)), decks = [], from = [], marks = [];
    for (const [i, f] of files.entries()) { const s = await openLib(f.bytes), ix = s.getPageIndices(); if (o.rev && i % 2) ix.reverse(); decks.push(await carry(d, s, ix)); from.push(s); marks.push([readOutline(s), ix]); progress((i + 1) / files.length, f.name); }
    const ns = decks.map((x) => x.length), rounds = o.rest === "stop" ? Math.floor(Math.min(...ns) / k) || 1 : Math.ceil(Math.max(...ns) / k);
    for (let r = 0; r < rounds; r++) for (const x of decks) for (const p of x.slice(r * k, r * k + k)) d.addPage(p);
    const at = new Map(d.getPages().map((p, i) => [p.ref.tag, i])), tree = marks.flatMap(([l, ix], i) => sift(l, new Map(ix.flatMap((p, j) => { const n = at.get(decks[i][j].ref.tag); return n == null ? [] : [[p, n]]; })))); if (tree.length) writeOutline(d, tree);
    pruneFields(d); const total = d.getPageCount(), sum = ns.reduce((a, b) => a + b, 0);
    attach(d, from);
    return { outs: [await pdfOut(`${stem(files[0].name)}-mixed.pdf`, d)], note: `${plural(total, "page")} from ${plural(files.length, "file")} (${ns.join(", ")}).${total < sum ? ` ${plural(sum - total, "page")} left out.` : new Set(ns).size > 1 ? " The files differ in length, so the longer ones run on at the end." : ""}` };
  },
};
const zip = {
  accept: "*", raw: true, damaged: true, action: "Make ZIP",
  opts: [
    { id: "name", label: "Name of the ZIP", type: "text", def: "files" },
    { id: "how", label: "Compression", type: "select", options: [["auto", "Compress what gets smaller"], ["max", "Compress everything, slower"], ["none", "None, fastest"]], hint: "PDFs and photos are already compressed, so a ZIP makes them only a little smaller." },
  ],
  async run({ files, opts: o, progress }) {
    const Z = await L.zip(), z = new Z(), used = new Set(); let before = 0;
    for (const f of files) { let n = f.name, i = 2; while (used.has(n.toLowerCase())) n = f.name.replace(/(\.[^.]+)?$/, ` (${i++})$1`); used.add(n.toLowerCase()); const packed = /\.(jpe?g|png|webp|gif|heic|mp[34]|m4[av]|mov|zip|rar|7z|gz|docx|xlsx|pptx|epub)$/i.test(n); before += f.file.size; z.file(n, f.file, { compression: o.how === "none" || (o.how === "auto" && packed) ? "STORE" : "DEFLATE", compressionOptions: { level: o.how === "max" ? 9 : 6 }, date: f.file.lastModified ? new Date(f.file.lastModified) : undefined }); }
    const b = await z.generateAsync({ type: "blob", streamFiles: false }, (m) => progress(m.percent / 100, "Packing"));
    return { outs: [out(`${clean(o.name.replace(/\.zip$/i, "") || "files")}.zip`, b.type === "application/zip" ? b : new Blob([b], { type: "application/zip" }))], note: `${plural(files.length, "file")}, ${size(before)} before.` };
  },
};

/* ---------- Sheets ---------- */
const GRID = { 2: [1, 2], 4: [2, 2], 6: [2, 3], 8: [2, 4], 9: [3, 3], 16: [4, 4] };
const nup = {
  each: true, action: "Put pages on sheets",
  opts: [
    { id: "n", label: "Pages on each sheet", type: "select", options: Object.keys(GRID).map((k) => [k, k]) },
    { id: "size", label: "Sheet size", type: "select", def: sheetHere, options: sizeOpts },
    { id: "turn", label: "Sheet direction", type: "select", options: [["auto", "Whichever fits larger"], ["p", "Upright"], ["l", "Sideways"]] },
    { id: "order", label: "Order", type: "select", options: [["z", "Across, then down"], ["n", "Down, then across"], ["rz", "Across from the right, then down"]] },
    { id: "margin", label: "Sheet margin (mm)", type: "number", def: 8, min: 0, max: 60 }, { id: "gap", label: "Gap between pages (mm)", type: "number", def: 4, min: 0, max: 60 },
    { id: "border", label: "Thin line around each page", type: "check" }, { id: "same", label: "Repeat a single page across the sheet", type: "check" },
  ],
  async run({ file, opts: o, progress }) {
    const P = (gc.P = await L.lib()), src = await openLib(file.bytes), d = await P.PDFDocument.create({ updateMetadata: false }), f = await asForms(d, src, src.getPageIndices()); progress(0.5, "Laying out sheets");
    const n = +o.n, [a, b] = GRID[n], M = (o.margin || 0) * MM, G = (o.gap || 0) * MM, avg = f.reduce((s, x) => s + x.w / x.h, 0) / f.length, S = SIZES[o.size];
    let best; for (const [w, h] of o.turn === "p" ? [S] : o.turn === "l" ? [[S[1], S[0]]] : [S, [S[1], S[0]]]) for (const [c, r] of [[a, b], [b, a]]) { const cw = (w - 2 * M - (c - 1) * G) / c, ch = (h - 2 * M - (r - 1) * G) / r, k = Math.min(cw / avg, ch); if (!best || k > best.k + 0.01) best = { k, w, h, c, r, cw, ch }; }
    if (best.cw < 10 || best.ch < 10) throw new UserError("The margin and gap leave no room for the pages. Make them smaller.");
    const list = o.same ? f.flatMap((x) => Array(n).fill(x)) : f; let pg;
    list.forEach((x, i) => {
      const k = i % n; if (!k) pg = d.addPage([best.w, best.h]);
      let c = o.order === "n" ? Math.floor(k / best.r) : k % best.c; const r = o.order === "n" ? k % best.r : Math.floor(k / best.c); if (o.order === "rz") c = best.c - 1 - c;
      const q = fit(pg, x, M + c * (best.cw + G), best.h - M - (r + 1) * best.ch - r * G, best.cw, best.ch);
      if (o.border) pg.drawRectangle({ x: q.x, y: q.y, width: q.w, height: q.h, borderWidth: 0.5, borderColor: P.grayscale(0.35) });
    });
    return { outs: [await pdfOut(`${stem(file.name)}-${n}-per-sheet.pdf`, d)], note: `${plural(f.length, "page")} on ${plural(d.getPageCount(), "sheet side")}. Links stop working and form boxes become fixed text.` };
  },
};
const booklet = {
  each: true, action: "Make booklet",
  opts: [
    { id: "size", label: "Paper in the printer", type: "select", def: sheetHere, options: sizeOpts, hint: sheetHere === "A4" ? "Each side holds two pages, so A4 paper gives an A5 booklet." : "Each side holds two pages, so Letter paper gives a booklet half as large." },
    { id: "sig", label: "Sheets folded together", type: "select", options: [["0", "All in one (staple once)"], ["2", "2 sheets, 8 pages"], ["4", "4 sheets, 16 pages"], ["8", "8 sheets, 32 pages"]], hint: "Thick books are easier to fold in small bundles that are sewn or glued." },
    { id: "bind", label: "Opens from", type: "select", options: [["l", "Left, like English and Hindi"], ["r", "Right, like Urdu and Arabic"]] },
    { id: "margin", label: "Margin round each page (mm)", type: "number", def: 5, min: 0, max: 40 },
    { id: "sides", label: "Printer", type: "select", options: [["duplex", "Prints both sides"], ["manual", "One side only: two files"]] },
  ],
  async run({ file, opts: o, progress }) {
    const P = (gc.P = await L.lib()), n = (await openLib(file.bytes)).getPageCount(), S = SIZES[o.size], M = (o.margin || 0) * MM, total = Math.ceil(n / 4) * 4, bundle = o.sig === "0" ? total : +o.sig * 4, sides = [];
    for (let s = 0; s < total; s += bundle) { const m = Math.min(bundle, total - s); for (let k = 0; k < m / 2; k++) sides.push(k % 2 ? [s + k, s + m - 1 - k] : [s + m - 1 - k, s + k]); }
    const build = async (list) => {
      const d = await P.PDFDocument.create({ updateMetadata: false }), src = await openLib(file.bytes), f = await asForms(d, src, src.getPageIndices());
      for (const x of list) { const pg = d.addPage([S[1], S[0]]), hw = S[1] / 2; (o.bind === "r" ? [x[1], x[0]] : x).forEach((i, k) => f[i] && fit(pg, f[i], k * hw + M, M, hw - 2 * M, S[0] - 2 * M)); }
      return d;
    };
    const base = stem(file.name), info = `${plural(total / 4, "sheet")} of ${o.size}${total > n ? `, with ${plural(total - n, "blank page")} at the end` : ""}. `; progress(0.4, "Arranging pages");
    if (o.sides === "duplex") return { outs: [await pdfOut(`${base}-booklet.pdf`, await build(sides))], note: info + "Print on both sides and choose “flip on short edge”, then fold down the middle." };
    return { outs: [await pdfOut(`${base}-booklet-fronts.pdf`, await build(sides.filter((_, i) => !(i % 2)))), await pdfOut(`${base}-booklet-backs.pdf`, await build(sides.filter((_, i) => i % 2)))], note: info + "Print the fronts, put the stack back in the tray, then print the backs. Try one sheet first: printers differ in which way up the paper goes." };
  },
};
/** Scale (negative mirrors) and shift all a page holds; comments, links and form boxes move along. */
function transformPage(doc, page, [a, d4, tx, ty], clip) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, f = (v, i) => (i % 2 ? v * d4 + ty : v * a + tx);
  page.node.normalize();
  const wrap = (ops) => C.register(P.PDFContentStream.of(C.obj({}), ops)), pre = [P.pushGraphicsState(), P.concatTransformationMatrix(a, 0, 0, d4, tx, ty)];
  if (clip) pre.push(P.rectangle(clip.x, clip.y, clip.width, clip.height), P.clip(), P.endPath());
  page.node.wrapContentStreams(wrap(pre), wrap([P.popGraphicsState()]));
  for (const r of page.node.Annots()?.asArray() || []) {
    const d = C.lookup(r); if (!(d instanceof P.PDFDict)) continue;
    const pts = (v) => C.lookup(v).asArray().map((x, i) => f(C.lookup(x)?.asNumber?.() ?? 0, i));
    for (const k of ["Rect", "QuadPoints", "L", "Vertices", "CL"]) if (C.lookup(d.get(N(k))) instanceof P.PDFArray) { const v = pts(d.get(N(k))); d.set(N(k), C.obj(k === "Rect" ? [Math.min(v[0], v[2]), Math.min(v[1], v[3]), Math.max(v[0], v[2]), Math.max(v[1], v[3])] : v)); }
    const il = C.lookup(d.get(N("InkList"))); if (il instanceof P.PDFArray) d.set(N("InkList"), C.obj(il.asArray().map((l) => C.obj(pts(l)))));
  }
  page.contentStream = undefined;
}
const resize = {
  each: true, action: "Resize pages",
  opts: [
    { id: "size", label: "Page size", type: "select", def: sheetHere, options: [...sizeOpts, ["custom", "My own size"]] },
    { id: "w", label: "Width (mm)", type: "number", def: 210, min: 10, max: 5000, show: (o) => o.size === "custom" }, { id: "h", label: "Height (mm)", type: "number", def: 297, min: 10, max: 5000, show: (o) => o.size === "custom" },
    { id: "turn", label: "Direction", type: "select", options: [["keep", "Keep each page as it is"], ["p", "All upright"], ["l", "All sideways"]], show: (o) => o.size !== "custom" },
    { id: "fit", label: "Content", type: "select", options: [["fit", "Scale to fit"], ["fill", "Scale to fill, edges may be cut"], ["none", "Do not scale, centre it"]] },
    { id: "margin", label: "Extra margin (mm)", type: "number", def: 0, min: 0, max: 100 }, rangeOpt,
  ],
  async run({ file, opts: o }) {
    gc.P = await L.lib(); const N = gc.P.PDFName.of, d = await openLib(file.bytes), ps = d.getPages(), own = o.size === "custom", S = own ? [(o.w || 210) * MM, (o.h || 297) * MM] : SIZES[o.size], M = (o.margin || 0) * MM;
    for (const i of new Set(range(o.pages, ps.length))) {
      const p = ps[i], v = rawSize(p), b = p.getCropBox(), land = o.turn === "l" || (o.turn === "keep" && v.w > v.h);
      let [w, h] = own ? S : land ? [S[1], S[0]] : S; if (p.getRotation().angle % 180) [w, h] = [h, w];
      const kx = (w - 2 * M) / b.width, ky = (h - 2 * M) / b.height, s = o.fit === "none" ? 1 : o.fit === "fill" ? Math.max(kx, ky) : Math.min(kx, ky); if (!(s > 0)) throw new UserError("The margin is larger than the page.");
      transformPage(d, p, [s, s, (w - b.width * s) / 2 - b.x * s, (h - b.height * s) / 2 - b.y * s], b);
      for (const k of ["TrimBox", "BleedBox", "ArtBox", "UserUnit"]) p.node.delete(N(k));
      p.setMediaBox(0, 0, w, h); p.setCropBox(0, 0, w, h);
    }
    return [await pdfOut(`${stem(file.name)}-${own ? "resized" : o.size}.pdf`, d)];
  },
};
const flip = live({
  action: "Flip PDF", tag: "flipped",
  opts: [{ id: "way", label: "Mirror", type: "select", options: [["h", "Left to right"], ["v", "Top to bottom"], ["b", "Both ways"]], hint: "Left to right is what iron-on transfers and window signs need." }, rangeOpt],
  async paint(doc, { opts: o, total, index }) {
    gc.P = await L.lib(); const on = new Set(range(o.pages, total)); let left = 0;
    for (const [i, p] of doc.getPages().entries()) {
      if (!on.has(index(i))) continue;
      left += flattenAnnots(await dressed(doc), p, { links: true }).left;
      const b = p.getCropBox(), side = p.getRotation().angle % 180 !== 0, H = o.way === "b" || (o.way === "h") !== side, V = o.way === "b" || (o.way === "v") !== side;
      transformPage(doc, p, [H ? -1 : 1, V ? -1 : 1, H ? 2 * b.x + b.width : 0, V ? 2 * b.y + b.height : 0]);
    }
    pruneFields(doc);
    return `The text is mirrored, so searching and copying it may not work in every reader.${left ? ` ${plural(left, "comment")} could not be mirrored.` : ""}`;
  },
});

/* ---------- Crop ---------- */
/** Set the crop box from margins {l,t,r,b} in points, as the reader sees the page. */
function cropTo(p, c) {
  const { w, h } = rawSize(p), b = p.getCropBox(), R = turnOf(p), m = R === 90 ? [0, 1, -1, 0, b.x + b.width, b.y] : R === 180 ? [-1, 0, 0, -1, b.x + b.width, b.y + b.height] : R === 270 ? [0, -1, 1, 0, b.x, b.y + b.height] : [1, 0, 0, 1, b.x, b.y];
  const q = [[c.l, c.b], [w - c.r, h - c.t]].map(([x, y]) => [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]]);
  p.setCropBox(Math.min(q[0][0], q[1][0]), Math.min(q[0][1], q[1][1]), Math.abs(q[1][0] - q[0][0]), Math.abs(q[1][1] - q[0][1]));
  for (const k of ["TrimBox", "BleedBox", "ArtBox"]) p.node.delete(gc.P.PDFName.of(k));
}
/** cuts: Map(page index -> margins). real: redraw as pictures so the cut parts are gone. */
export async function cropPdf(file, cuts, real, progress) {
  gc.P = await L.lib(); const d = await openLib(file.bytes), ps = d.getPages();
  for (const [i, seen] of cuts) { const u = gc.P.PDFName.of("UserUnit"), k = d.context.lookup(ps[i].node.get(u))?.asNumber?.() || 1, c = Object.fromEntries(["l", "t", "r", "b"].map((s) => [s, seen[s] / k])), { w, h } = rawSize(ps[i]); if (w - c.l - c.r < 8 || h - c.t - c.b < 8) throw new UserError(`The cut leaves nothing of page ${i + 1}. Make the margins smaller.`); cropTo(ps[i], c); }
  if (real) {
    const j = await openJs(await savePdf(d)); let k = 0;
    for (const i of cuts.keys()) { const pg = await j.getPage(i + 1), v = pg.getViewport({ scale: 1 }); await pictureOf(d, ps[i], await toBytes(await render(pg, { scale: 200 / 72 }), "image/jpeg", 0.88), v.width, v.height); progress?.(++k / cuts.size, `Redrawing page ${i + 1}`); }
    await j.loadingTask.destroy(); pruneFields(d);
  }
  return savePdf(d);
}
function cropMount(root) {
  let file, js, k = 0, W = 1, H = 1, cut = { l: 0, t: 0, r: 0, b: 0 }, kept = cut, turn = 0; // kept: the frame as it was set. A smaller page shows it cut to its own size, but does not change it.
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), name = el("p.small"), cv = el("canvas"), box = el("div.cr-box", { tabindex: "0", role: "group", "aria-label": "Part to keep. Arrow keys move it, Shift with arrow keys changes its size." });
  for (const h of ["nw", "n", "ne", "e", "se", "s", "sw", "w"]) box.append(el("i", { "data-h": h }));
  const stage = el("div.cr-stage", {}, cv, box), at = el("span.small"), inp = {};
  const mmIn = (id, label) => { inp[id] = el("input", { type: "number", min: "0", step: "0.5", value: "0", oninput: () => { cut[id] = Math.max(0, +inp[id].value || 0) * MM; paint(id); } }); return field(label, inp[id]); };
  const prev = el("button.ib", { type: "button", "aria-label": "Previous page", onclick: () => show(k - 1) }, "‹"), next = el("button.ib", { type: "button", "aria-label": "Next page", onclick: () => show(k + 1) }, "›");
  const o = fields([
    { id: "to", label: "Cut", type: "select", options: [["all", "Every page"], ["odd", "Odd pages"], ["even", "Even pages"], ["this", "Only the page shown"]] },
    { id: "how", label: "Amount", type: "select", options: [["same", "The frame"], ["own", "Each page to its content"]] },
    { id: "pad", label: "White space to leave (mm)", type: "number", def: 3, min: 0, max: 50, show: (v) => v.how === "own" },
    { id: "real", label: "Really remove what is cut off", hint: "Redraws the pages as pictures at 200 dpi. Text on them can no longer be selected.", type: "check" },
  ]);
  const paint = (skip, seen) => {
    if (!seen) kept = { ...cut };
    const f = (v) => `${v * 100}%`; box.style.left = f(cut.l / W); box.style.top = f(cut.t / H); box.style.right = f(cut.r / W); box.style.bottom = f(cut.b / H);
    for (const i in inp) if (i !== skip) inp[i].value = (cut[i] / MM).toFixed(1).replace(/\.0$/, "");
  };
  const MIN = 14, lim = () => { for (const [a, b, S] of [["l", "r", W], ["t", "b", H]]) { cut[a] = Math.min(Math.max(0, cut[a]), S - MIN); cut[b] = Math.min(Math.max(0, cut[b]), S - MIN - cut[a]); } };
  const shift = (from, dx, dy, h) => {
    if (h === "move") { dx = Math.min(Math.max(dx, -from.l), from.r); dy = Math.min(Math.max(dy, -from.t), from.b); cut = { l: from.l + dx, r: from.r - dx, t: from.t + dy, b: from.b - dy }; }
    else {
      cut = { ...from };
      if (h.includes("w")) cut.l = Math.min(Math.max(0, from.l + dx), W - from.r - MIN); if (h.includes("e")) cut.r = Math.min(Math.max(0, from.r - dx), W - from.l - MIN);
      if (h.includes("n")) cut.t = Math.min(Math.max(0, from.t + dy), H - from.b - MIN); if (h.includes("s")) cut.b = Math.min(Math.max(0, from.b - dy), H - from.t - MIN);
    }
    paint();
  };
  stage.addEventListener("pointerdown", (e) => {
    if (!file || e.button) return; e.preventDefault(); box.focus({ preventScroll: true });
    const r = stage.getBoundingClientRect(), z = W / r.width, x0 = e.clientX, y0 = e.clientY; const was = kept; let from = { ...cut }, h = e.target.dataset.h || (e.target === box ? "move" : null);
    if (h === "move" && !(cut.l + cut.t + cut.r + cut.b > 1)) h = null;
    if (!h) { const x = (x0 - r.left) * z, y = (y0 - r.top) * z; cut = { l: x, t: y, r: W - x, b: H - y }; lim(); from = { ...cut }; h = "se"; }
    let moved = false; const old = { ...from }; stage.setPointerCapture(e.pointerId);
    const mv = (v) => { if (!moved && Math.hypot(v.clientX - x0, v.clientY - y0) < 3) return; moved = true; shift(old, (v.clientX - x0) * z, (v.clientY - y0) * z, h); };
    const up = () => { if (!moved) { cut = { ...was }; lim(); paint(null, true); } stage.removeEventListener("pointermove", mv); stage.removeEventListener("pointerup", up); stage.removeEventListener("pointercancel", up); };
    stage.addEventListener("pointermove", mv); stage.addEventListener("pointerup", up); stage.addEventListener("pointercancel", up);
  });
  box.addEventListener("keydown", (e) => { const d = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!d) return; e.preventDefault(); const q = e.altKey ? 0.5 : 4; shift({ ...cut }, d[0] * q, d[1] * q, e.shiftKey ? "se" : "move"); });
  async function show(i) {
    const me = ++turn; k = Math.max(0, Math.min(file.pages - 1, i)); const pg = await js.getPage(k + 1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { width: 900 }); if (me !== turn) return;
    W = v.width; H = v.height; cv.width = c.width; cv.height = c.height; cv.getContext("2d").drawImage(c, 0, 0); stage.style.aspectRatio = `${W} / ${H}`; stage.style.maxWidth = `min(100%, calc(var(--ch, 70vh) * ${(W / H).toFixed(4)}))`;
    at.textContent = `Page ${k + 1} of ${file.pages}, ${Math.round(W / MM)} × ${Math.round(H / MM)} mm`; prev.disabled = !k; next.disabled = k === file.pages - 1; cut = { ...kept }; lim(); paint(null, true);
  }
  const trim = () => { const q = marginsOf(cv), p = 3 * MM; if (!q) return toast("This page is empty."); cut = { l: q.l * W - p, r: q.r * W - p, t: q.t * H - p, b: q.b * H - p }; lim(); paint(); };
  const sig = () => asWords([o.val, o.val.how === "same" && kept, o.val.to === "this" && k]); trackLate(res, root, sig);
  const go = el("button.btn", { type: "button", onclick: async () => {
    go.disabled = true; res.hidden = true; m.set(0.02, "Working…"); res.used = sig(); const now = { ...cut };
    try {
      const v = { ...o.val }, n = file.pages, ix = v.to === "this" ? [k] : seq(0, n).filter((i) => v.to === "all" || i % 2 === (v.to === "odd" ? 0 : 1)), cuts = new Map(); let empty = 0;
      if (!ix.length) throw new UserError("This PDF has no even pages.");
      if (v.how === "same") { const cut = v.to === "this" ? now : kept; if (!Object.values(cut).some((x) => x > 0.2)) throw new UserError("The frame covers the whole page. Drag it, type margins or use the trim button."); ix.forEach((i) => cuts.set(i, cut)); }
      else { let c; for (const i of ix) { const pg = await js.getPage(i + 1), s = pg.getViewport({ scale: 1 }), q = marginsOf((c = await render(pg, { width: 800, canvas: c }))), p = (v.pad || 0) * MM; if (!q) empty++; else cuts.set(i, { l: Math.max(0, q.l * s.width - p), r: Math.max(0, q.r * s.width - p), t: Math.max(0, q.t * s.height - p), b: Math.max(0, q.b * s.height - p) }); m.set((0.6 * i) / n, `Looking at page ${i + 1}`); } if (!cuts.size) throw new UserError("These pages are empty, so there is nothing to trim to."); }
      const by = await cropPdf(file, cuts, v.real, (p, t) => m.set(p, t)); m.done();
      results(res, [out(`${stem(file.name)}-cropped.pdf`, by)], { note: (v.real ? "The parts outside the frame are gone from this file." : "The parts outside the frame are hidden, not deleted: a PDF editor can bring them back. Tick “Really remove” if they are private.") + (empty ? ` ${plural(empty, "empty page")} left as before.` : "") });
    } catch (e) { m.fail(e); }
    go.disabled = false;
  } }, "Crop PDF");
  const work = [el("section.step.pv-at", { hidden: true }, el("h2", {}, "2. Choose what to keep"), el("div.tools", {}, prev, at, next, el("span.sep"), el("button.btn.ghost.small", { type: "button", onclick: trim }, "Trim white margins"), el("button.btn.ghost.small", { type: "button", onclick: () => { cut = { l: 0, t: 0, r: 0, b: 0 }; paint(); } }, "Whole page")), stage), el("section.step", { hidden: true }, el("h3", {}, "Cut from each side (mm)"), el("div.flds.cr-mm", {}, mmIn("t", "Top"), mmIn("b", "Bottom"), mmIn("l", "Left"), mmIn("r", "Right"))),
    el("section.step", { hidden: true }, el("h2", {}, "3. Options"), o.box, el("p.note", {}, "Cropping hides the outer part of a page. It stays inside the file unless you tick “Really remove”.")), el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box)];
  const dz = dropzone({ onfiles: async ([f]) => { file = f; res.hidden = true; m.done(); name.textContent = `${f.name}, ${size(f.size)}, ${plural(f.pages, "page")}`; await js?.loadingTask.destroy(); const j = await openJs(f.bytes); if (file !== f) return j.loadingTask.destroy(); js = j; cut = kept = { l: 0, t: 0, r: 0, b: 0 }; work.forEach((s) => (s.hidden = false)); await show(0); } });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your file"), dz.box, name), ...work), res); beside($(".work", root), work[0], work[1]);
  return { take: dz.take };
}

const removeBlank = {
  each: true, action: "Remove blank pages",
  opts: [{ ...blankOpt, hint: "Use the last one for scans. Check the list of removed pages afterwards." }],
  async run({ file, opts: o, progress }) {
    gc.P = await L.lib(); const b = await blanks(file.bytes, o.level, progress), d = await openLib(file.bytes), n = d.getPageCount(), s = new Set(b);
    if (!b.length) throw idle(`No blank pages were found in “${file.name}”.${o.level === "loose" ? "" : " If it is a scan, try a looser setting."}`);
    if (b.length === n) throw new UserError("Every page looks blank at this setting. Try a stricter one.");
    keepPages(d, seq(0, n).filter((i) => !s.has(i)));
    return { outs: [await pdfOut(`${stem(file.name)}-no-blanks.pdf`, d)], note: `Removed ${plural(b.length, "blank page")}: ${b.map((i) => i + 1).join(", ")}. ${plural(n - b.length, "page")} left.` };
  },
};

/* ---------- Stamps ---------- */
const who = (o) => o.kind === "who", WHO = "Type who the copy is for.", HONEST = "This makes the copy awkward to use elsewhere. It cannot prevent misuse. Your original is unchanged.";
/** The purpose line painted into the pages. Comments and filled boxes become part of the page first, so that nothing lies over the line. */
async function purposeLine(doc, { opts: o, total, index, preview }) {
  if (!o.who?.trim()) { if (preview) return ""; throw new UserError(WHO); }
  const st = await stamper(doc), ps = doc.getPages(), on = new Set(range(o.wpages, total)), parts = partsOf({ ...o, day: o.day || today() }), ink = inkOf(o.wcol || "#14143C", o.wop ?? 60), made = new Map(); let flat = 0, over = 0;
  for (const [i, p] of ps.entries()) {
    if (!on.has(index(i))) continue;
    const a = flattenAnnots(doc, p, { links: true, keep: true }); flat += a.done; over += a.left; const { w, h } = visualSize(p), key = `who ${w.toFixed(1)} ${h.toFixed(1)}`;
    if (!made.has(key)) { const l = pageLine(w, h, parts, ink), im = await doc.embedPng(await toBytes(l.canvas)); made.set(key, { at: l.at, f: await st.make(key, im.width, im.height, (pg) => pg.drawImage(im, { x: 0, y: 0, width: im.width, height: im.height })) }); }
    const l = made.get(key); spot(p); await onPage(p, () => { for (const m of l.at) put(p, l.f, m, { name: "Wm" }); }, false, true);
  }
  if (flat) pruneFields(doc);
  return [on.size < total && `Written on ${on.size} of ${plural(total, "page")}. The other pages have no line.`, flat && "Filled boxes and comments are now part of the page.", over && `${plural(over, "comment")} could not be made part of the page and may lie over the line. Check the copy.`].filter(Boolean).join(" ");
}
/** A picture with the watermark in its pixels. Very large ones come down to what every browser can draw. */
async function markPicture(x, o, preview) {
  const im = await loadImage(x.file || new Blob([x.bytes], { type: x.type })), W = im.naturalWidth, H = im.naturalHeight; if (!W || !H) throw new UserError(`“${x.name}” has no size, so it cannot be used here.`);
  const k = Math.min(1, Math.sqrt(16e6 / (W * H))), c = canvasOf(im, W * k, H * k, x.bytes[0] === 0x89 ? null : "#fff"); URL.revokeObjectURL(im.src); c.cut = k < 1 && `Made smaller, from ${W} × ${H} to ${c.width} × ${c.height} pixels.`;
  if (who(o)) { if (o.who?.trim()) writePicture(c, partsOf({ ...o, day: o.day || today() }), inkOf(o.wcol || "#14143C", o.wop ?? 60), Math.min(W, H)); else if (!preview) throw new UserError(WHO); return c; }
  // The other two kinds are drawn on an empty page of the same shape, which then goes over the picture.
  const P = await L.lib(), doc = await P.PDFDocument.create(), z = 595 / Math.min(W, H); doc.addPage([W * z, H * z]); await stampAll(doc, { opts: { ...o, layer: "over", pages: "" }, total: 1, index: (i) => i });
  const js = await openJs(await savePdf(doc)), r = await render(await js.getPage(1), { width: c.width, bg: "rgba(0,0,0,0)" }); await js.loadingTask.destroy(); c.getContext("2d").drawImage(r, 0, 0, c.width, c.height); return c;
}
/** One file in, one out: a PDF stays a PDF, a picture stays a picture. */
async function markFile({ file: x, opts: o, progress }) {
  progress?.(0.3, x.pdf ? "Writing on the pages" : "Writing on the picture"); const tag = who(o) ? "copy" : "watermark";
  if (x.pdf) { const doc = await openLib(x.bytes), n = doc.getPageCount(), note = await (who(o) ? purposeLine : stampAll)(doc, { opts: o, total: n, index: (i) => i }); return { outs: [await pdfOut(`${stem(x.name)}-${tag}.pdf`, doc)], note: note || "" }; }
  const c = await markPicture(x, o), png = x.bytes[0] === 0x89; return { outs: [out(`${stem(x.name)}-${tag}.${png ? "png" : "jpg"}`, await toBytes(c, png ? "image/png" : "image/jpeg", 0.92))], note: c.cut || "" };
}
/** kind: what is chosen at the start. day: the date shown at the start; empty (in a saved workflow) means the day it runs. */
const watermarkTool = (kind = "text", day = "") => { let running = false, sync; return live({
  action: "Add watermark", tag: "watermark", accept: ".pdf,image/*,.heic,.heif",
  opts: [
    { id: "kind", label: "Watermark", type: "select", def: kind, options: [["text", "Text"], ["image", "Picture"], ["who", "Who the copy is for"]] },
    { id: "who", label: "Who is the copy for?", type: "text", placeholder: "Name of the bank, office or person", show: who }, { id: "why", label: "What is it for?", type: "text", placeholder: "Opening an account", show: who }, { id: "day", label: "Date", type: "date", def: day, hint: "Empty means today.", show: who },
    { id: "text", label: "Text", type: "text", def: "CONFIDENTIAL", hint: "Any language works.", show: (o) => o.kind === "text" },
    { id: "img", label: "Picture", type: "file", accept: "image/*", hint: "A PNG with a clear background looks best.", show: (o) => o.kind === "image" },
    { id: "layout", label: "Layout", type: "select", options: [["one", "Once on each page"], ["tile", "Repeated all over"]], show: (o) => !who(o) },
    { id: "pos", label: "Place", type: "select", def: "mc", options: POS, show: (o) => !who(o) && o.layout === "one" },
    { id: "ang", label: "Angle", type: "range", def: 45, min: -90, max: 90, step: 5, unit: "°", show: (o) => !who(o) },
    { id: "size", label: "Size", hint: "Share of the page width.", type: "range", def: 60, min: 5, max: 100, step: 1, unit: "%", show: (o) => !who(o) },
    { id: "op", label: "Strength", type: "range", def: 20, min: 3, max: 100, step: 1, unit: "%", show: (o) => !who(o) },
    { id: "color", label: "Colour", type: "color", def: "#C62828", show: (o) => o.kind === "text" },
    { id: "fam", label: "Font", type: "select", options: FONTS, show: (o) => o.kind === "text" }, { id: "bold", label: "Bold", type: "check", def: true, show: (o) => o.kind === "text" },
    { id: "layer", label: "Layer", type: "select", options: [["over", "Over the page"], ["under", "Under the page"]], hint: "Under does not show on scans or pages with a filled background.", show: (o) => !who(o) }, { ...rangeOpt, show: (o) => !who(o) },
    { id: "wcol", label: "Colour", type: "color", def: "#14143C", show: who }, { id: "wop", label: "Strength", type: "range", def: 60, min: 30, max: 100, step: 5, unit: "%", show: who }, { ...rangeOpt, id: "wpages", show: who },
  ],
  paint: (doc, x) => (who(x.opts) ? purposeLine : stampAll)(doc, x), picture: markPicture,
  async run(x) { const r = await markFile(x); return { ...r, note: [r.note, who(x.opts) && HONEST].filter(Boolean).join(" ") }; },
  /** Every file by itself: one that fails is named and the rest go on. */
  async all({ files, opts, progress }) {
    const o = { ...opts }, outs = [], notes = [], bad = [], many = files.length > 1; running = true;
    try {
      for (const [i, x] of files.entries()) try { const r = await markFile({ file: x, opts: o, progress: (p, t) => progress((i + p) / files.length, many ? `${x.name}: ${t}` : t) }); outs.push(...r.outs); if (r.note) notes.push(many ? `${x.name}: ${r.note}` : r.note); } catch (e) { bad.push([x, e, errorText(e)]); }
      if (!outs.length) throw many && new Set(bad.map((b) => b[2])).size > 1 ? new UserError(bad.map(([x, , t]) => (t.includes(x.name) ? t : `“${x.name}”: ${t}`)).join(" ")) : bad[0][1];
      return { outs, note: [...bad.map(([x, , t]) => `“${x.name}” was left out. ${t}`), ...notes, who(o) && HONEST].filter(Boolean).join(" ") };
    } finally { running = false; setTimeout(() => sync?.()); }
  },
  say: (o, files) => (!who(o) ? "" : !o.who.trim() ? "Nothing is written yet. Type who the copy is for." : `It reads: ${lineOf({ ...o, day: o.day || today() })}.${files.length > 1 ? ` The same line goes on all ${files.length} files.` : ""}`),
  onopen: (files) => sync?.(files),
  /** With "Who the copy is for" the preview stands right after the fields on a phone. */
  dress(root, sec) {
    const q = (id) => $(`[id^=o-${id}-]`, root), row = (id) => q(id).closest(".fld"), go = $(".run .btn", root), res = $(".out", root), more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), row("wcol"), row("wop"), row("wpages")), top = el("div", {}, row("who"), row("why"), row("day")), box = el("div.pl-in", {}, top, more), narrow = matchMedia("(max-width:899px)"), s2 = sec.nextSibling; let n = 0;
    row("kind").after(box); q("who").maxLength = q("why").maxLength = 80;
    sync = (files) => {
      if (files) n = files.length; const on = q("kind").value === "who", none = on && !q("who").value.trim(); box.hidden = !on; row("kind").classList.toggle("wide", on); if (q("wpages").value) more.open = true;
      const under = on && narrow.matches; if (under !== box.contains(sec)) under ? top.after(sec) : s2.before(sec);
      if (!running) { go.disabled = !n || none; go.textContent = !on ? "Add watermark" : n && none ? "Type who it is for" : "Write it on the copy"; }
    };
    const turn = (e) => { if (e.target.closest(".flds")) { sync(); if (q("kind").value === "who" || e.target === q("kind")) res.hidden = true; } }; root.addEventListener("input", turn); root.addEventListener("change", turn); narrow.addEventListener("change", () => sync()); sync();
  },
}); };
/** Text or a picture, once or all over. */
async function stampAll(doc, { opts: o, total, index }) {
  const st = await stamper(doc), ps = doc.getPages(), on = new Set(range(o.pages, total)); let f;
  if (o.kind === "image") { if (!o.img) throw new UserError("Choose a picture for the watermark."); const im = await uprightPic(doc, new Uint8Array(await o.img.arrayBuffer())); f = await st.make("img", im.width, im.height, (pg) => pg.drawImage(im, { x: 0, y: 0, width: im.width, height: im.height })); }
  else { if (!o.text.trim()) throw new UserError("Type the watermark text."); f = await st.text(o.text.trim(), { size: Math.min(48, 1500 / o.text.trim().length), fam: o.fam, bold: o.bold, color: o.color }); }
  const a = (o.ang * Math.PI) / 180, co = Math.cos(a), si = Math.sin(a), ow = f.w * Math.abs(co) + f.h * Math.abs(si), oh = f.w * Math.abs(si) + f.h * Math.abs(co);
  for (const [i, p] of ps.entries()) if (on.has(index(i))) await onPage(p, ({ w, h }) => {
    const one = o.layout === "one", s = Math.min(((o.size / 100) * w) / (one ? ow : f.w * 1.6), one ? (h * 0.96) / oh : Infinity), bw = ow * s, bh = oh * s, M = Math.min(w, h) * 0.03;
    const at = (cx, cy) => put(p, f, [s * co, s * si, -s * si, s * co, cx - (s * (co * f.w - si * f.h)) / 2, cy - (s * (si * f.w + co * f.h)) / 2], { opacity: o.op / 100, name: "Wm" });
    if (one) { const q = corner(o.pos, w, h, bw, bh, o.pos === "mc" ? 0 : M); spot(p, { x: q.x, y: h - q.y - bh, w: bw, h: bh, W: w, H: h }); return at(q.x + bw / 2, q.y + bh / 2); }
    spot(p); const sx = f.w * s * 1.35 + 12, sy = f.h * s * 2.6 + 26, D = Math.hypot(w, h) / 2, nx = Math.min(40, Math.ceil(D / sx) + 1), ny = Math.min(60, Math.ceil(D / sy) + 1);
    for (let y = -ny; y <= ny; y++) for (let x = -nx; x <= nx; x++) { const u = (x + (y % 2 ? 0.5 : 0)) * sx, v = y * sy, cx = w / 2 + u * co - v * si, cy = h / 2 + u * si + v * co; if (cx > -bw / 2 && cx < w + bw / 2 && cy > -bh / 2 && cy < h + bh / 2) at(cx, cy); }
  }, o.layer === "under", true);
}
const watermark = { ...watermarkTool(), mount: (root, tool) => watermarkTool($("#tool")?.dataset.preset === "who" ? "who" : "text", today()).mount(root, tool) };
const roman = (n) => { if (n < 1 || n > 3999) return String(n); let s = ""; for (const [v, r] of [[1000, "m"], [900, "cm"], [500, "d"], [400, "cd"], [100, "c"], [90, "xc"], [50, "l"], [40, "xl"], [10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]]) while (n >= v) { s += r; n -= v; } return s; };
const textLook = [{ id: "size", label: "Font size", type: "number", def: 11, min: 4, max: 72 }, { id: "fam", label: "Font", type: "select", options: FONTS }, { id: "bold", label: "Bold", type: "check" }, { id: "color", label: "Colour", type: "color", def: "#222222" }, { id: "margin", label: "Distance from the edge (mm)", type: "number", def: 10, min: 0, max: 100 }];
const look = (o) => ({ size: o.size || 11, fam: o.fam, bold: o.bold, color: o.color });
/** One line of text at a corner or edge. */
async function edgeText(doc, st, p, pos, s, o) { const t = look(o), tw = await measure(doc, s, t); await onPage(p, async ({ w, h }) => { const q = corner(pos, w, h, tw, t.size * 0.75, (o.margin ?? 10) * MM); spot(p, { x: q.x, y: h - q.y - t.size, w: tw, h: t.size * 1.2, W: w, H: h }); await st.line(p, s, t, q.x, q.y); }, false, true); }
const numbers = live({
  action: "Add page numbers", tag: "numbered",
  opts: [
    { id: "fmt", label: "Style", type: "select", options: [["{n}", "1"], ["{n} / {N}", "1 / 9"], ["Page {n}", "Page 1"], ["Page {n} of {N}", "Page 1 of 9"], ["- {n} -", "- 1 -"], ["{r}", "i, ii, iii"], ["{R}", "I, II, III"], ["own", "My own"]] },
    { id: "own", label: "Your style", type: "text", def: "पृष्ठ {n} / {N}", hint: "{n} is the number, {N} the last number, {r} a roman number.", show: (o) => o.fmt === "own" },
    { id: "pos", label: "Place", type: "select", def: "bc", options: EDGE },
    { id: "start", label: "First number", type: "number", def: 1, min: 0, step: 1 },
    { id: "skip", label: "Pages to skip at the start", hint: "Use 1 for a cover. Counting begins after them.", type: "number", def: 0, min: 0, step: 1 },
    { id: "flip", label: "Swap sides on every second page", hint: "For books printed on both sides.", type: "check", show: (o) => o.pos[1] !== "c" }, ...textLook, rangeOpt,
  ],
  async paint(doc, { opts: o, total, index }) {
    const st = await stamper(doc), skip = Math.round(o.skip || 0), start = Math.round(o.start ?? 1), on = new Set(range(o.pages, total)), last = start + total - skip - 1;
    if (skip >= total) throw new UserError(`This PDF has ${plural(total, "page")}, so none would get a number.`);
    for (const [i, p] of doc.getPages().entries()) {
      const k = index(i); if (k < skip || !on.has(k)) continue;
      const n = start + k - skip, s = (o.fmt === "own" ? o.own : o.fmt).replace(/\{n\}/g, n).replace(/\{N\}/g, last).replace(/\{r\}/g, roman(n)).replace(/\{R\}/g, roman(n).toUpperCase());
      await edgeText(doc, st, p, o.flip && k % 2 ? o.pos[0] + { l: "r", r: "l", c: "c" }[o.pos[1]] : o.pos, s, o);
    }
  },
});
const SPOTS = ["tl", "tc", "tr", "bl", "bc", "br"];
const headFoot = live({
  action: "Add header and footer", tag: "header-footer",
  opts: [
    { type: "head", id: "h1", label: "Header" }, { id: "tl", label: "Left", type: "text" }, { id: "tc", label: "Centre", type: "text", def: "{title}" }, { id: "tr", label: "Right", type: "text", def: "{date}" },
    { type: "head", id: "h2", label: "Footer" }, { id: "bl", label: "Left", type: "text", def: "{file}" }, { id: "bc", label: "Centre", type: "text" }, { id: "br", label: "Right", type: "text", def: "{page} of {pages}", hint: "{page}, {pages}, {date}, {file} and {title} are filled in for you. The date is written with the month in letters." },
    { type: "head", id: "h3", label: "Look" }, ...textLook.map((x) => (x.id === "size" ? { ...x, def: 9 } : x)), { id: "line", label: "Thin line between it and the page", type: "check" }, { id: "skip", label: "Leave out the first page", type: "check" }, rangeOpt,
  ],
  async paint(doc, { opts: o, total, index, file }) {
    if (!SPOTS.some((k) => o[k].trim())) throw new UserError("Type something in at least one box.");
    const P = (gc.P = await L.lib()), st = await stamper(doc), on = new Set(range(o.pages, total)), M = (o.margin ?? 10) * MM; let title = ""; try { title = doc.getTitle() || ""; } catch {}
    const now = new Date(), mon = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ")[now.getMonth()], date = dayWay === "en-US" ? `${mon} ${now.getDate()}, ${now.getFullYear()}` : `${now.getDate()} ${mon} ${now.getFullYear()}`;
    // How many letters of a long file name or title fit, so that it does not run into the text beside it or off the page.
    const fits = new Map(), room = async (row, say, W, digits) => {
      const key = `${row[0]} ${W.toFixed(1)} ${digits}`; if (fits.has(key)) return fits.get(key); let n = Math.max(8, [...stem(file.name)].length, [...title].length);
      if (row.some((q) => /\{(file|title)\}/.test(o[q]))) for (; n > 8; n = Math.max(8, Math.floor(n * 0.93))) { const [l, c, r] = await Promise.all(row.map(async (q) => { const s = say(q, n); return s ? (await measure(doc, s, look(o))) + 8 : 0; })), side = Math.max(l, r); if (c ? c + 2 * side + 2 * M <= W + 8 : l + r + 2 * M <= W + 8) break; }
      fits.set(key, n); return n;
    };
    for (const [i, p] of doc.getPages().entries()) {
      const k = index(i); if (!on.has(k) || (o.skip && !k)) continue;
      const say = (pos, n) => { const cut = (t) => { const l = [...t]; return l.length > n ? l.slice(0, n - 1).join("").trim() + "…" : t; }; return o[pos].replace(/\{(page|pages|date|file|title)\}/g, (_, t) => ({ page: k + 1, pages: total, date, file: cut(stem(file.name)), title: cut(title || stem(file.name)) })[t]).trim(); };
      for (const row of [SPOTS.slice(0, 3), SPOTS.slice(3)]) { const n = await room(row, say, visualSize(p).w, String(k + 1).length); for (const pos of row) { const s = say(pos, n); if (s) await edgeText(doc, st, p, pos, s, o); } }
      if (o.line) await onPage(p, ({ w, h }) => { for (const [keys, y] of [[SPOTS.slice(0, 3), h - M - (o.size || 9) * 1.2], [SPOTS.slice(3), M + (o.size || 9) * 1.2]]) if (keys.some((q) => o[q].trim())) p.pushOperators(P.setLineWidth(0.5), P.setStrokingRgbColor(...rgbOf(o.color)), P.moveTo(M, y), P.lineTo(w - M, y), P.stroke()); }, false, true);
    }
  },
});
const batesText = (o, n) => `${o.prefix || ""}${String(n).padStart(Math.round(o.digits || 6), "0")}${o.suffix || ""}`;
const bates = live({
  action: "Stamp numbers", tag: "bates", each: false, order: true, dress: (root) => root.querySelector(".step").append(el("p.small", {}, el("a", { href: document.documentElement.dataset.base + "exhibit-covers/" }, "Make a cover sheet for each exhibit"))),
  opts: [
    { id: "prefix", label: "Before the number", type: "text", placeholder: "ABC-" }, { id: "suffix", label: "After the number", type: "text" },
    { id: "digits", label: "Digits", type: "number", def: 6, min: 1, max: 12, step: 1 }, { id: "start", label: "First number", type: "number", def: 1, min: 0, step: 1 },
    { id: "pos", label: "Place", type: "select", def: "br", options: EDGE }, ...textLook, { id: "white", label: "White box behind the number", hint: "Keeps it readable on dark scans.", type: "check" },
  ],
  async paint(doc, { opts: o, index, from = Math.round(o.start ?? 1) }) {
    const P = (gc.P = await L.lib()), st = await stamper(doc), t = look(o);
    for (const [i, p] of doc.getPages().entries()) {
      const s = batesText(o, from + index(i));
      if (o.white) { const tw = await measure(doc, s, t); await onPage(p, ({ w, h }) => { const q = corner(o.pos, w, h, tw, t.size * 0.75, (o.margin ?? 10) * MM); p.pushOperators(P.setFillingGrayscaleColor(1), P.rectangle(q.x - 4, q.y - 4, tw + 8, t.size * 0.75 + 8), P.fill()); }, false, true); }
      await edgeText(doc, st, p, o.pos, s, o);
    }
  },
  async run({ files, opts: o, progress }) {
    let n = Math.round(o.start ?? 1); const outs = [], first = n;
    for (const [i, f] of files.entries()) { const d = await openLib(f.bytes), c = d.getPageCount(); await bates.paint(d, { opts: o, index: (k) => k, from: n }); outs.push(await pdfOut(`${stem(f.name)}-bates.pdf`, d, { note: `${batesText(o, n)} to ${batesText(o, n + c - 1)}` })); n += c; progress((i + 1) / files.length, f.name); }
    return { outs, note: `Numbers ${batesText(o, first)} to ${batesText(o, n - 1)}. The next free number is ${batesText(o, n)}.` };
  },
});
/** The letterhead, opened once: {pages, bytes, pic: true when it came as a picture}. A picture becomes a page of its own shape. */
export function openLay(file) {
  if (overlay.kept?.file !== file) { const k = (overlay.kept = { file, lay: intake(file, askPassword).then(async (l) => {
    if (l.pdf) return l; const { outs, 0: one } = await (await import("./ops-to.js")).default["image-to-pdf"].run({ files: [l], file: l, opts: { size: "fit", per: "1", margin: 0, quality: "keep" }, progress() {} }), b = (outs?.[0] || one).blob;
    return { ...l, bytes: new Uint8Array(await b.arrayBuffer()), pages: 1, pic: true };
  }) }); k.lay.catch(() => { if (overlay.kept === k) overlay.kept = null; }); }
  return overlay.kept.lay;
}
/** Which page of an n page letterhead goes on the k-th chosen page, or -1. */
export const layPage = (o, n, k) => (o.rest === "first" ? 0 : k < n ? k : o.rest === "last" ? n - 1 : o.rest === "loop" ? k % n : -1);
/** Where it lies on a page of w by h: {s, x, y}. A wide picture goes along the top edge, a small mark to the top, all else in the middle. */
export function layAt(o, x, w, h, pic) {
  const r = x.w / x.h; if (pic && r >= 2) return { s: w / x.w, x: 0, y: h - (x.h * w) / x.w };
  if (pic && r >= 0.9) { const s = (w * 0.3) / x.w; return { s, x: (w - x.w * s) / 2, y: h - 10 * MM - x.h * s }; }
  const s = o.fit === "fit" ? Math.min(w / x.w, h / x.h) : 1; return { s, x: (w - x.w * s) / 2, y: (h - x.h * s) / 2 };
}
/** Scale and move what a page shows, in the space the reader sees: s about the middle, then up by dy points. */
function shift(doc, p, { s, dy }) {
  const b = p.getCropBox(), R = turnOf(p), { w } = rawSize(p), t = [(w * (1 - s)) / 2, dy];
  const [m, c] = R === 90 ? [[0, 1, -1, 0], [b.x + b.width, b.y]] : R === 180 ? [[-1, 0, 0, -1], [b.x + b.width, b.y + b.height]] : R === 270 ? [[0, -1, 1, 0], [b.x, b.y + b.height]] : [[1, 0, 0, 1], [b.x, b.y]];
  transformPage(doc, p, [s, s, c[0] * (1 - s) + m[0] * t[0] + m[2] * t[1], c[1] * (1 - s) + m[1] * t[0] + m[3] * t[1]], b);
}
const overlay = live({
  action: "Add the letterhead", tag: "overlay",
  opts: [
    { id: "pdf", label: "Letterhead or background: a PDF or a picture", type: "file", accept: ".pdf,application/pdf,image/*" },
    { id: "layer", label: "Put it", type: "select", options: [["under", "Under the pages"], ["over", "Over the pages"], ["clear", "Over, white see-through"]], hint: "Scans cover what is under them, so put it over them." },
    { id: "rest", label: "When it has fewer pages", type: "select", options: [["last", "Repeat its last page"], ["loop", "Start again from its first page"], ["stop", "Leave the other pages as they are"], ["first", "Its first page on every page"]] },
    { id: "fit", label: "If the page sizes differ", type: "select", options: [["fit", "Scale it to fit"], ["none", "Keep its size, centred"]] },
    { id: "op", label: "Strength", type: "range", def: 100, min: 5, max: 100, unit: "%" }, { id: "room", label: "Move text that runs into it", type: "check" }, rangeOpt,
  ],
  dress(root) { overlay.head = null; import("./letterhead.js").then((m) => { overlay.head = m.letterhead(root); overlay.head.open(overlay.now || []); }).catch((e) => console.warn(e)); },
  onopen(files) { overlay.now = files; overlay.head?.open(files); },
  ask: () => overlay.head?.ask(),
  /** Text that still runs into the letterhead is named in the result of each file, with a way to move it. */
  after(done, again) {
    const l = done.map((d) => ({ d, ...overlay.hits.get(d.file) })).filter((x) => x.pages); if (!l.length || !overlay.into) return {};
    return { html: overlay.into(l, done.length === 1, async (d) => { d.opts = { ...d.opts, room: true }; d.r = await overlay.run({ file: d.file, opts: d.opts, progress() {} }); again(); }) };
  },
  async paint(doc, { opts: o, total, index, file, preview }) {
    if (!o.pdf) throw new UserError("Choose the letterhead or background first.");
    const lay = await openLay(o.pdf), src = await openLib(lay.bytes), n = src.getPageCount(), list = [...new Set(range(o.pages, total))], pick = new Map(list.map((p, k) => [p, layPage(o, n, k)])), ps = doc.getPages();
    const lh = o.room || (!preview && file) ? await import("./letterhead.js") : null, moved = o.room ? await lh.room(file, lay, o, ps.map((_, i) => index(i))) : new Map();
    if (!preview && file) { overlay.hits.delete(file); overlay.into = lh.ranInto; if (!o.room) { const x = await lh.room(file, lay, o, seq(0, Math.min(ps.length, 40))); if (x.size) overlay.hits.set(file, { pages: [...x.keys()], down: [...x.values()].some((y) => y.head) }); } }
    for (const [i, p] of ps.entries()) { const m = moved.get(index(i)); if (m) shift(doc, p, m); }
    const need = [...new Set(ps.map((_, i) => pick.get(index(i)) ?? -1))].filter((x) => x >= 0), fs = need.length ? await asForms(doc, src, need) : [], f = new Map(fs.map((x, i) => [need[i], x]));
    for (const [i, p] of ps.entries()) { const x = f.get(pick.get(index(i))); if (x) await onPage(p, ({ w, h }) => { const q = layAt(o, x, w, h, lay.pic); put(p, x, [q.s, 0, 0, q.s, q.x, q.y], { opacity: o.op / 100, clear: o.layer === "clear", name: "Ov" }); }, o.layer === "under"); }
    if (moved.size) return `The text on ${moved.size === 1 ? `page ${[...moved.keys()][0] + 1}` : plural(moved.size, "page")} was moved, or made smaller where there was no room, to keep clear of the letterhead.`;
  },
});
overlay.hits = new WeakMap(); // file -> where its text still runs into the letterhead
const qr = live({
  action: "Add QR code", tag: "qr",
  opts: [
    { id: "text", label: "Link or text", type: "area", rows: 2, placeholder: "https://example.com" },
    { id: "pos", label: "Place", type: "select", def: "br", options: POS }, { id: "mm", label: "Size (mm)", type: "number", def: 28, min: 8, max: 200 }, { id: "margin", label: "Distance from the edge (mm)", type: "number", def: 10, min: 0, max: 100 },
    { id: "ec", label: "Damage it can survive", type: "select", def: "M", options: [["L", "Little, simplest code"], ["M", "Normal"], ["Q", "More"], ["H", "Most"]] }, { id: "color", label: "Colour", type: "color", def: "#000000" },
    { id: "label", label: "Text under the code", type: "text" }, { ...rangeOpt, def: "1", hint: "For example 1, 3-5 or last. Empty means every page." },
  ],
  async paint(doc, { opts: o, total, index }) {
    const s = o.text.trim(); if (!s) throw new UserError("Type the link or text for the code.");
    const P = (gc.P = await L.lib()), Q = await L.qr(), st = await stamper(doc), on = new Set(range(o.pages, total)), L8 = Q.stringToBytes; let c;
    Q.stringToBytes = (t) => [...new TextEncoder().encode(t)];
    try { c = Q(0, o.ec); c.addData(s, "Byte"); c.make(); } catch { throw new UserError("That is too much text for one QR code. Use a link or a shorter text."); } finally { Q.stringToBytes = L8; }
    const n = c.getModuleCount(), W = (o.mm || 28) * MM, u = W / (n + 8), lab = o.label.trim(); let ls = 9; const lw = lab ? await measure(doc, lab, { size: 9 }) : 0; if (lw > W) ls = Math.max(4, (9 * W) / lw);
    const f = await st.make("qr", W, W, (pg) => {
      const op = [P.setFillingGrayscaleColor(1), P.rectangle(0, 0, W, W), P.fill(), P.setFillingRgbColor(...rgbOf(o.color))];
      for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (c.isDark(y, x)) { let e = x; while (e < n && c.isDark(y, e)) e++; op.push(P.rectangle((x + 4) * u, W - (y + 5) * u, (e - x) * u, u * 1.01)); x = e; }
      pg.pushOperators(...op, P.fill());
    });
    for (const [i, p] of doc.getPages().entries()) if (on.has(index(i))) await onPage(p, async ({ w, h }) => { const th = lab ? ls * 1.5 : 0; if (W > w || W + th > h) throw new UserError(`The code is larger than page ${index(i) + 1}. Choose a smaller size, so that it can be scanned.`); const q = corner(o.pos, w, h, W, W + th, (o.margin ?? 10) * MM); put(p, f, [1, 0, 0, 1, q.x, q.y + th], { name: "Qr" }); if (lab) { const t = { size: ls, color: o.color }; await st.line(p, lab, t, q.x + (W - (await measure(doc, lab, t))) / 2, q.y + ls * 0.4); } });
  },
});

/* ---------- Bookmarks ---------- */
/** Headings of the whole document as a flat list with levels. */
export async function findHeadings(bytes, progress) {
  const d = await openJs(bytes), hs = [], chars = {};
  for (let i = 1; i <= d.numPages; i++) {
    const pg = await d.getPage(i), b = await blocks(pg), v = pg.getViewport({ scale: 1 }), y1 = pg.view[3];
    for (const x of b.blocks) if (x.text) { const s = Math.round(x.size); if (x.type === "h") hs.push({ title: x.text.replace(/\s+/g, " ").slice(0, 120), size: s, page: i - 1, rest: v.rotation ? ["Fit"] : ["XYZ", null, Math.min(y1, y1 - x.y + x.size * 1.3), null] }); else chars[s] = (chars[s] || 0) + x.text.length; }
    progress?.(i / d.numPages, `Reading page ${i} of ${d.numPages}`);
  }
  await d.loadingTask.destroy();
  const body = +Object.entries(chars).sort((a, b) => b[1] - a[1])[0]?.[0] || 0, times = {}, key = (h) => h.title.replace(/\d+/g, "#");
  for (const h of hs) (times[key(h)] ||= new Set()).add(h.page);
  let list = hs.filter((h) => /\p{L}/u.test(h.title) && (times[key(h)].size < 3 || times[key(h)].size < d.numPages * 0.6 || (h.size > body * 1.12 && !/^\W*(?:page|pg|seite|página|pagina|strana|strona|sivu|sida|side|стр)(?!\p{L})/iu.test(h.title) && new Set(hs.filter((x) => key(x) === key(h)).map((x) => x.title)).size === times[key(h)].size) || /\d/.test(h.title) && new Set(hs.filter((x) => key(x) === key(h)).map((x) => x.rest[2])).size > 1));
  const big = list.filter((h) => h.size > body * 1.12); if (big.length) list = big;
  const sizes = [...new Set(list.map((h) => h.size))].sort((a, b) => b - a).slice(0, 4); let lv = -1;
  return list.filter((h) => sizes.includes(h.size)).map((h) => { lv = Math.min(sizes.indexOf(h.size), lv + 1); return { title: h.title, page: h.page, rest: h.rest, level: lv, open: true }; });
}
const flat = (t, level = 0) => t.flatMap((b) => [{ ...b, level }, ...flat(b.kids, level + 1)]);
export const nest = (list) => { const root = [], st = [{ level: -1, kids: root }]; for (const b of list) { const n = { ...b, kids: [] }; while (st[st.length - 1].level >= b.level) st.pop(); st[st.length - 1].kids.push(n); st.push(n); } return root; };
function marksMount(root) {
  let file, list = []; const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), name = el("p.small"), ol = el("ol.bm"), none = el("p.small", {}, "No bookmarks yet. Add one, or make them from the headings.");
  const b = (label, t, on, dis) => el("button.ib", { type: "button", "aria-label": label, disabled: !!dis, onclick: on }, t);
  const end = (i) => { let j = i + 1; while (j < list.length && list[j].level > list[i].level) j++; return j; };
  const shift = (i, d) => { for (let j = i, e = end(i); j < e; j++) list[j].level += d; draw(i); };
  const before = (i) => { for (let p = i - 1; p >= 0; p--) { if (list[p].level < list[i].level) return -1; if (list[p].level === list[i].level) return p; } return -1; };
  const up = (i) => { const p = before(i), x = list.splice(i, end(i) - i); list.splice(p, 0, ...x); draw(p); };
  function draw(focus) {
    none.hidden = !!list.length;
    ol.replaceChildren(...list.map((x, i) => el("li", { style: `--lv:${Math.min(x.level, 6)}` },
      el("input", { type: "text", value: x.title, "aria-label": `Title of bookmark ${i + 1}`, oninput: (e) => (x.title = e.target.value) }),
      el("label.bm-p", {}, "Page", el("input", { type: "number", min: "1", max: String(file.pages), value: x.page < 0 ? "" : String(x.page + 1), placeholder: x.act ? "link" : "", "aria-label": `Page of bookmark ${i + 1}`, oninput: (e) => { const p = Math.round(+e.target.value); if (p >= 1 && p <= file.pages) { if (p - 1 !== x.page) x.rest = null; x.page = p - 1; x.act = null; e.target.removeAttribute("aria-invalid"); } else e.target.setAttribute("aria-invalid", "true"); } })),
      el("span.bm-b", {}, b("Move out a level", "←", () => shift(i, -1), !x.level), b("Move in a level", "→", () => shift(i, 1), !i || list[i - 1].level < x.level), b("Move up", "↑", () => up(i), before(i) < 0), b("Move down", "↓", () => { const e = end(i), n = end(e) - e; up(e); draw(i + n); }, list[end(i)]?.level !== x.level), b("Delete", "×", () => { const e = end(i); for (let j = i + 1; j < e; j++) list[j].level--; list.splice(i, 1); draw(Math.min(i, list.length - 1)); })))));
    if (focus != null) $("input", ol.children[focus] || ol)?.focus();
  }
  const auto = el("button.btn.ghost.small", { type: "button", onclick: async () => {
    auto.disabled = true;
    try {
      const h = await findHeadings(file.bytes, (p, t) => m.set(p, t)); m.done();
      if (!h.length) throw new UserError("No headings were found. Scans need OCR first. Other files may have headings in the same size as the text.");
      if (list.length && !(await dialog("Replace the list?", el("p", {}, `${plural(list.length, "bookmark")} will be replaced by ${h.length} made from headings.`), [{ label: "Replace", value: () => true }, { label: "Keep mine", ghost: true }]))) return;
      list = h; draw(); toast(`${plural(h.length, "heading")} found. Check the list before you save.`);
    } catch (e) { m.fail(e); } finally { auto.disabled = false; }
  } }, "Make from headings");
  const add = el("button.btn.ghost.small", { type: "button", onclick: () => { const l = list[list.length - 1]; list.push({ title: "New bookmark", page: Math.max(0, l?.page ?? 0), level: l?.level ?? 0, open: true }); draw(list.length - 1); $("input", ol.lastChild)?.select(); } }, "Add bookmark");
  const wipe = el("button.btn.ghost.small", { type: "button", onclick: () => { list = []; draw(); } }, "Delete all");
  const go = el("button.btn", { type: "button", onclick: async () => {
    res.hidden = true;
    try {
      if ($("[aria-invalid]", ol)) throw new UserError(`Some page numbers are not between 1 and ${file.pages}.`);
      m.set(0.3, "Saving"); gc.P = await L.lib(); const d = await openLib(file.bytes), had = readOutline(d).length > 0;
      writeOutline(d, nest(list.map((x) => ({ ...x, title: x.title.trim() || "Untitled" })))); const by = await savePdf(d); m.done();
      results(res, [out(`${stem(file.name)}-bookmarks.pdf`, by)], { note: list.length ? `${plural(list.length, "bookmark")} in the new file. They show in the side panel of a PDF reader.` : had ? "All bookmarks were removed." : "There are no bookmarks in this file, and none were added." });
    } catch (e) { m.fail(e); }
  } }, "Make PDF with bookmarks");
  const s2 = el("section.step", { hidden: true }, el("h2", {}, "2. Bookmarks"), el("div.tools", {}, add, auto, wipe), none, ol), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box);
  const dz = dropzone({ onfiles: async ([f]) => { file = f; res.hidden = true; m.done(); name.textContent = `${f.name}, ${size(f.size)}, ${plural(f.pages, "page")}`; try { gc.P = await L.lib(); const l = flat(readOutline(await openLib(f.bytes))); if (file !== f) return; list = l; go.hidden = s2.hidden = bar.hidden = false; draw(); } catch (e) { go.hidden = s2.hidden; bar.hidden = false; m.fail(e); } } });
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, "1. Your file"), dz.box, name), s2, bar), res);
  return { take: dz.take };
}

/* ---------- Properties ---------- */
const xml = (s) => String(s).replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" })[c]).replace(/[\x00-\x08\x0b\x0c\x0e-\x1f]/g, "");
const xmp = (v) => { const alt = (t, x) => (x ? `<dc:${t}><rdf:Alt><rdf:li xml:lang="x-default">${xml(x)}</rdf:li></rdf:Alt></dc:${t}>` : ""), iso = (d) => d.toISOString().replace(/\.\d+Z/, "Z"); return `<?xpacket begin="\uFEFF" id="W5M0MpCehiHzreSzNTczkc9d"?>\n<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"><rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:pdf="http://ns.adobe.com/pdf/1.3/">${alt("title", v.Title)}${v.Author ? `<dc:creator><rdf:Seq><rdf:li>${xml(v.Author)}</rdf:li></rdf:Seq></dc:creator>` : ""}${alt("description", v.Subject)}${v.Keywords ? `<pdf:Keywords>${xml(v.Keywords)}</pdf:Keywords>` : ""}${v.Creator ? `<xmp:CreatorTool>${xml(v.Creator)}</xmp:CreatorTool>` : ""}${v.CreationDate ? `<xmp:CreateDate>${iso(v.CreationDate)}</xmp:CreateDate>` : ""}${v.ModDate ? `<xmp:ModifyDate>${iso(v.ModDate)}</xmp:ModifyDate>` : ""}</rdf:Description></rdf:RDF></x:xmpmeta>\n<?xpacket end="w"?>`; };
const local = (d) => (d && !isNaN(d) ? new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 16) : "");
export function readInfo(doc) { const g = (k, v = "") => { try { return doc[k]() || v; } catch { return v; } }; return { Title: g("getTitle"), Author: g("getAuthor"), Subject: g("getSubject"), Keywords: g("getKeywords"), Creator: g("getCreator"), Producer: g("getProducer"), CreationDate: g("getCreationDate", null), ModDate: g("getModificationDate", null) }; }
/** Save without adding our own name. */
export async function saveBare(doc) { gc.P = await L.lib(); await doc.flush(); doc.beforeSave?.(); gc(doc); return doc.save({ useObjectStreams: true, updateFieldAppearances: false, addDefaultPage: false }); }
let seenFile;
const metadata = {
  multi: false, action: "Make PDF with these details",
  opts: [
    { id: "clear", label: "Clear everything", hint: "Removes all of these details, including hidden XMP data.", type: "check" },
    ...[["Title", "Title"], ["Author", "Author"], ["Subject", "Subject"], ["Keywords", "Keywords", "Separate them with commas."], ["Creator", "Made with"]].map(([id, label, hint]) => ({ id, label, hint, type: "text", show: (o) => !o.clear })),
    { id: "CreationDate", label: "Created", type: "datetime-local", wide: true, show: (o) => !o.clear }, { id: "ModDate", label: "Changed", type: "datetime-local", wide: true, show: (o) => !o.clear },
    { id: "xmp", label: "Hidden XMP copy of these details", type: "select", options: [["sync", "Write it again to match"], ["drop", "Remove it"]], show: (o) => !o.clear },
  ],
  async onfiles(files, f) { const x = files[0]; if (!x || seenFile === x) return; seenFile = x; try { const v = readInfo(await openLib(x.bytes)); if (seenFile !== x) return; for (const k in v) if (k !== "Producer") f.set(k, v[k] instanceof Date || v[k] === null ? local(v[k]) : v[k]); f.set("clear", false); } catch (e) { console.warn(e); } },
  async run({ file, opts: o }) {
    const P = (gc.P = await L.lib()), N = P.PDFName.of, d = await openLib(file.bytes), C = d.context, was = readInfo(d), info = C.obj({}), v = {}; C.trailerInfo.Info = C.register(info);
    const hadX = d.catalog.has(N("Metadata")); d.catalog.delete(N("Metadata"));
    if (!o.clear) {
      for (const k of ["Title", "Author", "Subject", "Keywords", "Creator"]) if (o[k]?.trim()) { v[k] = o[k].trim(); info.set(N(k), P.PDFHexString.fromText(v[k])); }
      for (const k of ["CreationDate", "ModDate"]) if (o[k]) { v[k] = new Date(o[k]); if (isNaN(v[k])) throw new UserError("One of the dates is not complete."); info.set(N(k), P.PDFString.fromDate(v[k])); }
      if (v.Title) { const vp = C.lookup(d.catalog.get(N("ViewerPreferences"))); if (vp instanceof P.PDFDict) vp.set(N("DisplayDocTitle"), P.PDFBool.True); else d.catalog.set(N("ViewerPreferences"), C.obj({ DisplayDocTitle: true })); }
      if (o.xmp === "sync" && Object.keys(v).length) d.catalog.set(N("Metadata"), C.register(C.stream(new TextEncoder().encode(xmp(v)), { Type: "Metadata", Subtype: "XML" })));
    }
    const show = (x) => (x instanceof Date ? x.toLocaleString("en-IN") : x || "empty"), names = { Title: "Title", Author: "Author", Subject: "Subject", Keywords: "Keywords", Creator: "Made with", Producer: "PDF software", CreationDate: "Created", ModDate: "Changed" };
    return { outs: [out(`${stem(file.name)}${o.clear ? "-clean" : "-details"}.pdf`, await saveBare(d))], note: o.clear ? `Details removed${hadX ? ", with the hidden XMP copy" : ""}. Text on the pages is not changed.` : "", html: el("table.t.was-t", {}, el("thead", {}, el("tr", {}, ["Detail", "Before", "Now"].map((t) => el("th", { scope: "col" }, t)))), el("tbody", {}, Object.keys(names).map((k) => el("tr", {}, el("td", {}, names[k]), el("td", {}, show(was[k])), el("td", {}, show(v[k])))))) };
  },
};

export default {
  "split-pdf": split, "split-pdf-in-half": half, "extract-pages": extract, "reverse-pdf": reverse, "mix-pdf": mix, "pdf-to-zip": zip, "n-up-pdf": nup, "booklet-pdf": booklet, "resize-pdf": resize, "flip-pdf": flip, "crop-pdf": { mount: cropMount }, "remove-blank-pages": removeBlank,
  "watermark-pdf": watermark, "page-numbers": numbers, "header-footer": headFoot, "bates-numbering": bates, "overlay-pdf": overlay, "qr-on-pdf": qr, "pdf-bookmarks": { mount: marksMount }, "pdf-metadata": metadata,
};
