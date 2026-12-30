// What a screen reader goes by in a PDF: the language, and tags that say what is a heading, a list, a table or a picture.
// Tags are written only when they are known for every page. Half a set is worse than none, because readers then skip the rest.
import { gc } from "./core.js";

const recs = new WeakMap(), langs = new WeakMap(), STOP = 20000; // recs: page node -> {t: tree, i: page of that tree, ann: tag of an annotation in the tree -> its ref here, own: streams that hold nothing untagged}
/** A tree is {k: [branch or leaf], lang}. A branch is {s: kind, k, d: {Alt, Lang ...}}, a leaf {i: page, m: number on the page} or {i, o: annotation}. */
export const note = (page, r) => recs.set(page.node, r);
export const noteOf = (page) => recs.get(page.node);
const isBranch = (n) => !!n.k;

/* ---------- Reading the tags of a file ---------- */
const PLAIN = new Set("Document DocumentFragment Part Art Sect Div Aside BlockQuote Caption TOC TOCI Index NonStruct Private P H H1 H2 H3 H4 H5 H6 Title L LI Lbl LBody Table TR TH TD THead TBody TFoot Span Sub Quote Note FENote Reference BibEntry Code Link Annot Em Strong Ruby RB RT RP Warichu WT WP Figure Formula Form Artifact".split(" "));
const read = new WeakMap(); let round = 0;
/** The tags of a file as a tree with the values of the file, or null when it has none that can be followed. */
function readTree(src) {
  if (read.has(src)) return read.get(src); const P = gc.P, N = P.PDFName.of, C = src.context, isD = (d) => d instanceof P.PDFDict, root = C.lookup(src.catalog.get(N("StructTreeRoot"))); if (!isD(root)) return null;
  const at = new Map(src.getPages().map((p, i) => [p.ref.tag, i])), roles = C.lookup(root.get(N("RoleMap"))), classes = C.lookup(root.get(N("ClassMap"))), seen = new Set(), list = (v) => { const x = C.lookup(v); return x instanceof P.PDFArray ? x.asArray() : x ? [v] : []; };
  const kind = (s) => { for (let i = 0; i < 9 && !PLAIN.has(s.decodeText()) && isD(roles); i++) { const t = C.lookup(roles.get(s)); if (!(t instanceof P.PDFName)) break; s = t; } return s.decodeText(); };
  const pageAt = (r, up) => (r instanceof P.PDFRef ? at.get(r.tag) ?? -1 : up);
  const walk = (v, up, deep) => {
    const d = C.lookup(v); if (deep > 400) throw new Error("tags too deep");
    if (d instanceof P.PDFNumber) return { i: up, m: d.asNumber() }; if (!isD(d)) return null;
    const type = C.lookup(d.get(N("Type"))), i = pageAt(d.get(N("Pg")), up);
    if (type === N("MCR")) { if (d.has(N("Stm"))) throw new Error("tags inside a drawing"); const m = C.lookup(d.get(N("MCID"))); return m instanceof P.PDFNumber ? { i, m: m.asNumber() } : null; }
    if (type === N("OBJR")) { const o = d.get(N("Obj")); return o instanceof P.PDFRef ? { i, o: o.tag } : null; }
    const s = C.lookup(d.get(N("S"))); if (!(s instanceof P.PDFName) || seen.has(d)) return null; seen.add(d);
    const n = { s: d.has(N("NS")) ? s.decodeText() : kind(s), k: [], d: {} };
    for (const k of ["Alt", "ActualText", "E", "Lang", "T", "ID"]) if (d.has(N(k))) n.d[k] = C.lookup(d.get(N(k))); if (d.has(N("NS"))) n.d.NS = d.get(N("NS"));
    const A = [...list(d.get(N("A"))), ...(isD(classes) ? list(d.get(N("C"))).flatMap((x) => { x = C.lookup(x); return x instanceof P.PDFName ? list(classes.get(x)) : []; }) : [])].map((x) => C.lookup(x)).filter(isD); if (A.length) n.d.A = A;
    for (const x of list(d.get(N("K")))) { const y = walk(x, i, deep + 1); if (y) n.k.push(y); }
    n.empty = n.k.every((x) => isBranch(x) && x.empty); return n;
  };
  let t = null; const m = C.lookup(src.catalog.get(N("MarkInfo")));
  try { t = { k: list(root.get(N("K"))).map((x) => walk(x, -1, 0)).filter((x) => x && isBranch(x)), lang: textAt(src, "Lang"), marked: isD(m) && C.lookup(m.get(N("Marked"))) === P.PDFBool.True }; if (!t.k.length) t = null; } catch (e) { console.warn("Tags left out", e); t = null; }
  read.set(src, t); return t;
}
/** The part of a tree that some pages need. copy: makes a value ready for the new file, C. */
function cut(t, want, copy, C) {
  const P = gc.P, N = P.PDFName.of, mark = [...`${++round}.`].map((c) => c.charCodeAt(0)), hex = (b) => [...b].map((x) => x.toString(16).padStart(2, "0")).join(""), idOf = (x) => P.PDFHexString.of(hex(mark) + hex(x?.asBytes?.() || [])), fixed = new WeakSet();
  const attr = (x) => { const y = copy(x), h = C.lookup(y.get(N("Headers"))); if (h instanceof P.PDFArray && !fixed.has(y)) { fixed.add(y); y.set(N("Headers"), C.obj(h.asArray().map((v) => idOf(C.lookup(v))))); } return y; };
  const one = (b) => {
    const k = []; for (const x of b.k) { if (!isBranch(x)) { if (want.has(x.i)) k.push(x); } else { const y = one(x); if (y) k.push(y); } }
    if (!k.some((x) => !x.empty) && !(b.empty && /^T[RHD]$/.test(b.s))) return null; // an empty cell stays, or the columns of its row would shift
    const d = {}; for (const [key, v] of Object.entries(b.d)) d[key] = key === "A" ? v.map(attr) : key === "ID" ? idOf(v) : copy(v); return { s: b.s, k, d, empty: b.empty };
  };
  const k = t.k.map(one).filter((b) => b && !b.empty); return k.length ? { ...t, k } : null;
}
const textAt = (doc, k) => { try { return doc.context.lookup(doc.catalog.get(gc.P.PDFName.of(k)))?.decodeText?.() || ""; } catch { return ""; } };
/** From now on the tags are written when doc is saved. */
export const lend = (doc) => { if (!doc.beforeSave) doc.beforeSave = () => writeTags(doc); };

/** Pages copied from src to dst bring their tags along. from: for each copied page its number in src and the pairs [annotation there, annotation here]. */
export function bring(dst, src, cp, from) {
  const P = gc.P, N = P.PDFName.of, l = textAt(src, "Lang"), was = langs.get(dst);
  // One language for the whole file only when all its parts agree.
  if (was == null) { langs.set(dst, l); if (l && !dst.catalog.has(N("Lang"))) dst.catalog.set(N("Lang"), P.PDFString.of(l)); } else if (was !== l) { langs.set(dst, " "); dst.catalog.delete(N("Lang")); }
  const all = readTree(src), t = all && cut(all, new Set(from.map((f) => f.i)), (x) => cp.copy(x), dst.context); for (const { page, i, ann } of from) { recs.set(page.node, { t, i, ann: new Map(ann) }); for (const [, r] of ann) dst.context.lookup(r)?.delete?.(N("StructParent")); }
  if (t) lend(dst);
}
/** Before pages of a file are taken out or moved in place. */
export function hold(doc) {
  const P = gc.P, N = P.PDFName.of; if (!doc.catalog.has(N("StructTreeRoot"))) return; const all = readTree(doc), t = all && cut(all, new Set(doc.getPages().keys()), (x) => x, doc.context);
  doc.getPages().forEach((page, i) => recs.set(page.node, { t, i, ann: new Map((page.node.Annots()?.asArray() || []).filter((r) => r instanceof P.PDFRef).map((r) => [r.tag, r])) }));
  drop(doc); if (t) lend(doc);
}
/** The tags no longer fit what the pages show. */
export function drop(doc) { const N = gc.P.PDFName.of; for (const k of ["StructTreeRoot", "MarkInfo"]) doc.catalog.delete(N(k)); }
/** True when what is stamped on the pages has to be marked as decoration. */
export const isTagged = (doc) => doc.catalog.has(gc.P.PDFName.of("StructTreeRoot")) || !!doc.beforeSave;

/* ---------- Writing them ---------- */
function writeTags(doc) {
  const P = gc.P, N = P.PDFName.of, C = doc.context, pages = doc.getPages(), runs = [], bare = (n) => { const c = C.lookup(n.get(N("Contents"))); return !c || (c instanceof P.PDFArray && !c.size()); };
  if (doc.catalog.has(N("StructTreeRoot"))) { if (!doc.tagsOurs) return; drop(doc); }
  const seen = new Set();
  for (const page of pages) {
    const r = recs.get(page.node); if (!r && bare(page.node)) continue; if (!r?.t || seen.has(page.node)) return; seen.add(page.node);
    if (r.own && C.lookup(page.node.get(N("Contents"))) instanceof P.PDFArray && C.lookup(page.node.get(N("Contents"))).asArray().some((x) => !r.own.has(x.tag))) return; // something else was drawn there later
    const l = runs[runs.length - 1]; if (l && l.t === r.t && r.i > l.hi) { l.at.set(r.i, page); l.hi = r.i; } else runs.push({ t: r.t, hi: r.i, at: new Map([[r.i, page]]) });
  }
  if (!runs.length) return;
  const root = C.nextRef(), nums = [], ids = new Map(), spaces = new Set(), lists = new Map(), links = []; let n = 0;
  const lang = (t) => t.lang || (t.k.length === 1 && t.k[0].d?.Lang?.decodeText?.()) || "", whole = (t) => t.k.length === 1 && t.k[0].s === "Document", one = runs.length === 1 && whole(runs[0].t); let top;
  const build = (run) => {
    const size = new Map(), count = (b) => { let c = 0; for (const x of b.k) c += isBranch(x) ? count(x) : +live(x); size.set(b, c); return c; }, full = new Map(), all = (b) => { if (!full.has(b)) full.set(b, b.k.some((x) => !isBranch(x) || all(x))); return full.get(b); };
    const annot = (x) => { const p = run.at.get(x.i), r = p && recs.get(p.node).ann?.get(x.o); return r && p.node.Annots()?.asArray().some((y) => y === r) ? r : null; };
    const live = (x) => (x.o != null ? !!annot(x) : run.at.has(x.i));
    const first = (b) => { for (const x of b.k) { const p = isBranch(x) ? first(x) : live(x) ? run.at.get(x.i) : null; if (p) return p; } return null; };
    const make = (b, up) => {
      const ref = C.nextRef(), d = C.obj({}), K = [], lead = b.k.find((x) => !isBranch(x) && live(x)), pg = lead && run.at.get(lead.i); n++;
      d.set(N("S"), N(b.s)); d.set(N("P"), up); if (pg) d.set(N("Pg"), pg.ref);
      for (const [k, v] of Object.entries(b.d || {})) { d.set(N(k), k === "A" ? C.obj(v.length > 1 ? v : v[0]) : typeof v === "string" ? P.PDFHexString.fromText(v) : v); if (k === "NS") spaces.add(v); if (k === "ID" && !ids.has(v.asString())) ids.set(v.asString(), [v, ref]); }
      for (const x of b.k) {
        if (isBranch(x)) { if (size.get(x) || (!all(x) && /^T[RHD]$/.test(x.s))) K.push(make(x, ref)); continue; } if (!live(x)) continue; const p = run.at.get(x.i);
        if (x.o != null) { const r = annot(x); links.push([C.lookup(r), ref]); K.push(C.obj({ Type: "OBJR", Pg: p.ref, Obj: r })); continue; }
        let l = lists.get(p); if (!l) lists.set(p, (l = [])); l[x.m] = ref; K.push(p === pg ? P.PDFNumber.of(x.m) : C.obj({ Type: "MCR", Pg: p.ref, MCID: x.m }));
      }
      if (K.length) d.set(N("K"), K.length > 1 ? C.obj(K) : K[0]); C.assign(ref, d); return ref;
    };
    for (const b of run.t.k) count(b);
    return (up) => (one || !whole(run.t) ? run.t.k : run.t.k[0].k.some((b) => !isBranch(b)) ? run.t.k : run.t.k[0].k).filter((b) => size.get(b)).map((b) => make(b, up));
  };
  if (one) top = build(runs[0])(root);
  else {
    const ref = C.nextRef(), all = textAt(doc, "Lang"), K = runs.flatMap((r) => { const put = build(r), l = lang(r.t); if (runs.length === 1 || !l || l === all) return put(ref); const s = C.nextRef(), k = put(s); C.assign(s, C.obj({ Type: "StructElem", S: "Part", P: ref, Lang: P.PDFString.of(l), K: k })); return k.length ? [s] : []; });
    C.assign(ref, C.obj({ Type: "StructElem", S: "Document", P: root, K })); top = [ref];
  }
  if (!top.length || !n) return;
  let key = 0; for (const [p, l] of lists) { nums.push(P.PDFNumber.of(key), C.register(C.obj(Array.from(l, (x) => x || P.PDFNull)))); p.node.set(N("StructParents"), P.PDFNumber.of(key++)); }
  for (const p of pages) if (p.node.Annots()?.size()) p.node.set(N("Tabs"), N("S"));
  for (const [d, ref] of links) { nums.push(P.PDFNumber.of(key), ref); d.set(N("StructParent"), P.PDFNumber.of(key++)); }
  const R = C.obj({ Type: "StructTreeRoot", K: top.length > 1 ? top : top[0], ParentTree: C.register(C.obj({ Nums: nums })), ParentTreeNextKey: key });
  if (ids.size) { const l = [...ids].sort((a, b) => (a[0] < b[0] ? -1 : 1)); R.set(N("IDTree"), C.obj({ Kids: [C.register(C.obj({ Limits: [l[0][1][0], l[l.length - 1][1][0]], Names: l.flatMap((x) => x[1]) }))] })); }
  if (spaces.size) R.set(N("Namespaces"), C.obj([...spaces]));
  C.assign(root, R); doc.catalog.set(N("StructTreeRoot"), root); doc.tagsOurs = true; if (runs.every((r) => r.t.marked)) doc.catalog.set(N("MarkInfo"), C.obj({ Marked: true }));
}

/* ---------- Tags for a page made from HTML ---------- */
const TEXT = { p: "P", pre: "P", dt: "P", dd: "P", address: "P", figcaption: "P", h1: "H1", h2: "H2", h3: "H3", h4: "H4", h5: "H5", h6: "H6" };
/** Collects the tree while a page is drawn. of(op) says where a drawing belongs: a branch, or null for decoration. */
export function gather(win, doc) {
  const P = gc.P, C = doc.context, t = { k: [], marked: true, lang: "" }, map = new Map(), css = new Map(), O = (o) => C.obj(o); let n = 0;
  const kid = (up, s, d = {}, first) => { const b = { s, k: [], d }; n++; first ? up.k.unshift(b) : up.k.push(b); return b; }, disp = (e) => { let v = css.get(e); if (v == null) css.set(e, (v = win.getComputedStyle(e).display)); return v; };
  const once = (e, make) => { let b = map.get(e); if (!b) map.set(e, (b = make())); return b; };
  /** A table that holds data. One that only puts things side by side is not called a table. */
  function data(e) {
    const rows = [...e.rows].filter((r) => disp(r) !== "none"), role = e.getAttribute("role"); if (role === "presentation" || role === "none" || e.querySelector("table,h1,h2,h3,h4,h5,h6")) return null;
    const wide = Math.max(0, ...rows.map((r) => r.cells.length)), rim = () => { const c = e.querySelector("td"), s = c && win.getComputedStyle(c); return s && ["Top", "Right", "Bottom", "Left"].some((k) => parseFloat(s[`border${k}Width`]) && !/none|hidden/.test(s[`border${k}Style`])); };
    return rows.length && (e.querySelector("th") || (wide > 1 && rows.length > 1 && (rows.length > 2 || rim()))) ? rows : null;
  }
  function table(e, up, rows) {
    const T = kid(up, "Table"), parts = new Map(), top = rows[0];
    for (const r of rows) {
      const g = r.parentElement, s = { thead: "THead", tbody: "TBody", tfoot: "TFoot" }[g.localName]; let G = T; if (s && (e.tHead || e.tFoot)) { G = parts.get(g); if (!G) parts.set(g, (G = kid(T, s))); }
      const R = kid(G, "TR"); for (const c of r.cells) {
        if (disp(c) === "none") continue; const head = c.localName === "th" || g.localName === "thead", a = { O: "Table" }; if (head) a.Scope = g.localName === "thead" || r === top || [...r.cells].every((x) => x.localName === "th") ? "Column" : "Row";
        if (c.colSpan > 1) a.ColSpan = c.colSpan; if (c.rowSpan > 1) a.RowSpan = c.rowSpan; map.set(c, kid(R, head ? "TH" : "TD", Object.keys(a).length > 1 ? { A: [O(a)] } : {}));
      }
    }
    return T;
  }
  /** The branch the words inside e go to. */
  function home(e, fig, whole) {
    const up = []; for (let a = e; a && a !== win.document.body && a !== win.document.documentElement; a = a.parentElement) up.unshift(a);
    let b = t, text = false, block = win.document.body, link = null, tab = null;
    for (const a of up) {
      const s = a.localName; if (a.getAttribute("aria-hidden") === "true") return null; if (s === "a" && a.hasAttribute("href")) link = a; if (fig && a === e) break;
      if (!/^(inline|contents)/.test(disp(a))) block = a; if (text) continue;
      if (TEXT[s]) { const p = b; b = once(a, () => kid(p, TEXT[s])); text = true; }
      else if (s === "ul" || s === "ol") { const p = b; b = once(a, () => kid(p, "L", { A: [O({ O: "List", ListNumbering: s === "ol" ? "Decimal" : "Disc" })] })); }
      else if (b.s === "L") { const p = b, li = once(a, () => kid(p, "LI")); b = li.body ||= kid(li, "LBody"); }
      else if (s === "blockquote") { const p = b; b = once(a, () => kid(p, "BlockQuote")); }
      else if (s === "table") { const p = b; const T = once(a, () => { const r = data(a); return r ? table(a, p, r) : { none: true }; }); if (!T.none) { b = T; tab = a; } }
      else if (s === "caption" && tab) { const p = b; b = once(a, () => kid(p, "Caption", {}, true)); }
      else if (map.has(a)) b = map.get(a);
    }
    if (b.s === "L") { const p = b, li = kid(p, "LI"); b = li.body = kid(li, "LBody"); } if (/^(Table|TR|THead|TBody|TFoot)$/.test(b.s)) return null;
    if (!text && !fig) { const cell = map.get(block); if (!(cell && (cell === b || cell.body === b))) { const l = b.k[b.k.length - 1]; b = l && l.of === block ? l : Object.assign(kid(b, "P"), { of: block }); } }
    if (link && !whole) { const p = b, l = map.get(link); b = l && p.k[p.k.length - 1] === l ? l : kid(p, "Link"); map.set(link, b); }
    return b;
  }
  const label = (e) => (e.localName === "svg" ? e.getAttribute("aria-label") || e.querySelector("title")?.textContent || null : e.getAttribute("alt") ?? e.getAttribute("aria-label"));
  return {
    tree: t, get n() { return n; }, get over() { return n > STOP; },
    of(op) {
      const w = op.who; if (!w || w.art) return null;
      if (w.li) { if (home(w.li) == null) return null; const li = map.get(w.li); if (li?.s !== "LI") return null; return (li.lbl ||= kid(li, "Lbl", w.say ? { ActualText: w.say } : {}, true)); }
      if (w.fig) { const a = label(w.fig); if (a != null && !a.trim()) return null; if (map.get(w.fig)) return map.get(w.fig); const b = home(w.fig, true); return b && once(w.fig, () => kid(b, "Figure", a ? { Alt: a.trim() } : {})); }
      const b = home(w.el, false, !!op.words); return b && w.say ? once(w, () => kid(b, "Span", { ActualText: w.say })) : b; // a box that is ticked or not
    },
    link(e) { const b = map.get(e); if (b?.s === "Link") return b; const p = home(e, true, true); if (!p) return null; const l = kid(p === t ? kid(p, "P") : p, "Link"); map.set(e, l); return l; },
    box(b, r) { if (b.s === "Figure" && !b.d.A) b.d.A = [O({ O: "Layout", BBox: r.map((v) => Math.round(v * 100) / 100) })]; },
  };
}

/* ---------- The language of a text ---------- */
const SIGNS = { bn: /[\u0980-\u09ff]/g, gu: /[\u0a80-\u0aff]/g, pa: /[\u0a00-\u0a7f]/g, or: /[\u0b00-\u0b7f]/g, ta: /[\u0b80-\u0bff]/g, te: /[\u0c00-\u0c7f]/g, kn: /[\u0c80-\u0cff]/g, ml: /[\u0d00-\u0d7f]/g, si: /[\u0d80-\u0dff]/g, th: /[\u0e00-\u0e7f]/g, el: /[\u0370-\u03ff]/g, he: /[\u0590-\u05ff]/g, ko: /[\uac00-\ud7af]/g, dev: /[\u0900-\u097f]/g, ara: /[\u0600-\u06ff]/g, cyr: /[\u0400-\u04ff]/g, han: /[\u3040-\u30ff\u4e00-\u9fff]/g, lat: /[a-z\u00c0-\u024f\u1e00-\u1eff]/gi };
const WORDS = {
  lat: { en: "the and of to is for with this that are from your you by on at be was have not", fr: "le les des est une et dans pour que qui sur avec pas vous au du sont cette", de: "der die das und ist nicht ein eine mit für auf von den dem zu im sich werden", es: "el los las del una por que con para es se su como más este está y", pt: "não uma dos das para com que os em por mais ao está são é do da", it: "il che della sono gli di per una con del è non nel alla questo si", nl: "het een van en de niet dat zijn voor met op aan ook wordt deze", pl: "nie się jest na do że z w i oraz dla przez od jak", tr: "ve bir bu için ile olarak da de olan daha çok ne", id: "yang dan di dengan untuk dari ini itu adalah pada tidak ke dalam", vi: "và của là có không cho các một được với trong những" },
  dev: { hi: "है और के की का में से को हैं यह पर नहीं था", mr: "आहे आणि च्या ही हे या व आहेत नाही तर करण्यात झाली", ne: "छ र को छन् हरू हो गर्न भएको पनि लागि यो" },
  ara: { ar: "في من على إلى أن هذا التي عن مع هذه", ur: "ہے اور کے کی کا میں سے کو ہیں یہ", fa: "است و در به از که این را با برای" },
  cyr: { ru: "и в не на что с по это как для из от был", uk: "і в не на що з до це та для від як у є", bg: "и на да се за от е са че с по" },
};
/** "en", "hi" ..., or "" when it is not clear. A wrong language makes every word sound wrong, none leaves it to the reader. */
export function langOf(text) {
  const s = text.slice(0, 30000), n = (s.match(/\p{L}|\p{M}/gu) || []).length; if (n < 20) return ""; let best = "", most = 0;
  for (const [k, r] of Object.entries(SIGNS)) { const c = (s.match(r) || []).length; if (c > most) { best = k; most = c; } } if (most < n * 0.7) return "";
  if (best === "han") return /[\u3040-\u30ff]/.test(s) ? "ja" : "zh"; if (!WORDS[best]) return best;
  const all = s.toLowerCase().match(/[\p{L}\p{M}]+/gu) || [], have = new Map(); for (const w of all) have.set(w, (have.get(w) || 0) + 1);
  const r = Object.entries(WORDS[best]).map(([l, w]) => [l, w.split(" ").reduce((a, x) => a + (have.get(x) || 0), 0)]).sort((a, b) => b[1] - a[1]);
  return r[0][1] >= 4 && r[0][1] >= all.length * 0.06 && r[0][1] > r[1][1] * 1.6 ? r[0][0] : "";
}
/** Says the language of a file we wrote ourselves. known: what the caller knows for sure. ours: the language of the form it stands in. */
export function speak(doc, text, known, ours) { const P = gc.P, N = P.PDFName.of, l = /^[a-z]{2,3}(-[\w-]+)?$/i.test(known || "") ? known : langOf(text) || ours; if (l && !doc.catalog.has(N("Lang"))) doc.catalog.set(N("Lang"), P.PDFString.of(l)); }
