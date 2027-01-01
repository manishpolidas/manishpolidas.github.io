// Writers for the formats PDFs are turned into: Word, Excel, PowerPoint, EPUB and HTML.
import { L, el, esc, hasRtl, isRtl, NUM, MARK, rows, toBytes } from "./core.js";

const XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
const clean = (s) => esc(String(s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\ufffe\uffff]|[\ud800-\udbff](?![\udc00-\udfff])|(?<![\ud800-\udbff])[\udc00-\udfff]/g, ""));

/* ---------- Text runs ---------- */
export const light = (c) => { if (!c || c[0] !== "#") return false; const n = parseInt(c.slice(1), 16); return 0.299 * (n >> 16) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255) > 215; };
const like = (a, b) => ["bold", "italic", "size", "color", "href", "fam", "font", "sup", "sub"].every((k) => (a[k] || "") === (b[k] || ""));
/** Neighbours that look the same become one run. */
export function merged(runs) {
  const o = [];
  for (const r of runs) { const l = o[o.length - 1]; if (!r.s) continue; if (l && (like(l, r) || (!r.s.trim() && r.s !== "\t" && r.s !== "\n"))) l.s += r.s; else o.push({ ...r }); }
  for (const r of o) r.s = r.s.replace(/[\u0000-\u0008\u000b-\u001f\ufffe\uffff]/g, "").replace(/ {2,}/g, " ");
  return o.filter((r) => r.s);
}
/** Runs of a list item without its bullet or number. */
export function unmarked(b) {
  if (!b.bullet) return b.runs;
  const all = b.runs.map((r) => r.s).join(""), lead = all.length - all.trimStart().length, o = [];
  let cut = lead + (all.trimStart().match(MARK)?.[0].length || 0);
  for (const r of b.runs) { if (cut >= r.s.length) { cut -= r.s.length; continue; } o.push(cut ? { ...r, s: r.s.slice(cut) } : r); cut = 0; }
  return o;
}
const ROMAN = Object.fromEntries([...Array(39)].map((_, i) => [["", "x", "xx", "xxx"][Math.floor((i + 1) / 10)] + ["", "i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix"][(i + 1) % 10], i + 1]));
/** Gives every numbered item {kind, no, wrap, list}: a new list starts where the count does not carry on. */
export function numberLists(blocks) {
  let open = [], id = 0;
  for (const b of blocks) {
    if (!b.bullet) { if (b.type !== "p") open = []; continue; }
    open.length = Math.min(open.length, b.level + 1);
    const m = b.mark.match(/^(\(?)(\d{1,3}|[a-zA-Z]{1,5})([.)])$/); b.num = null; if (!m) { open[b.level] = null; continue; }
    const t = m[2], p = open[b.level], wrap = m[1] + "%" + m[3];
    const opts = /^\d/.test(t) ? [["decimal", +t]] : t.length > 1 ? [["lowerRoman", ROMAN[t]]] : [[t < "a" ? "upperLetter" : "lowerLetter", t.toLowerCase().charCodeAt(0) - 96], ...(ROMAN[t] ? [["lowerRoman", ROMAN[t]]] : [])];
    const on = p && p.wrap === wrap && opts.find(([k, n]) => k === p.kind && n === p.no + 1), [kind, no] = on || (t === "i" ? opts[1] : opts[0]);
    if (no != null) b.num = open[b.level] = { kind, no, wrap, list: on ? p.list : ++id, first: on ? p.first : no };
  }
  return blocks;
}

/* ---------- Word ---------- */
/** Chinese, Japanese and Korean letters need a font of their own. Arabic is shown in Arial. */
const east = (s, f) => (/[\p{Script=Hiragana}\p{Script=Katakana}]/u.test(s) ? "Yu Gothic" : /\p{Script=Hangul}/u.test(s) ? "Malgun Gothic" : /\p{Script=Han}/u.test(s) ? "Microsoft YaHei" : f), complex = (s) => (hasRtl(s) ? "Arial" : "Nirmala UI");
const FONT = { sans: "Arial", serif: "Times New Roman", mono: "Courier New" };
const REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships", PKG = "http://schemas.openxmlformats.org/package/2006/";
/** In a block from right to left, "left" means where the lines start. Word counts that way too, the others want the real side. */
const side = (b, a) => (!b.rtl ? a : a === "center" || a === "justify" ? a : a === "right" ? "left" : "right");
const tw = (pt) => Math.round(pt * 20), emu = (pt) => Math.round(pt * 12700);
/** Collects the parts of a .docx: pictures and links get their numbers here. */
class Docx {
  constructor() { this.rels = []; this.media = []; this.links = new Map(); }
  rel(type, target, ext) { this.rels.push([type, target, ext]); return "rId" + (this.rels.length + 9); }
  link(url) { if (!this.links.has(url)) this.links.set(url, this.rel("hyperlink", url, true)); return this.links.get(url); }
  /** A picture w x h points; page: true pins it to the corner of the page, behind the text. */
  pic(bytes, ext, w, h, page) {
    const n = this.media.push([bytes, ext]), id = this.rel("image", `media/p${n}.${ext}`), size = `cx="${emu(w)}" cy="${emu(h)}"`;
    const g = `<wp:docPr id="${n}" name="Picture ${n}" descr="Picture from the PDF"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic><pic:nvPicPr><pic:cNvPr id="${n}" name="p${n}.${ext}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="${id}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext ${size}/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>`;
    return `<w:r><w:drawing>${page ? `<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="1" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1"><wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionV><wp:extent ${size}/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>${g}</wp:anchor>` : `<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent ${size}/><wp:effectExtent l="0" t="0" r="0" b="0"/>${g}</wp:inline>`}</w:drawing></w:r>`;
  }
  async save(body, { font = "Arial", lists = [], title = "" } = {}) {
    const Z = await L.zip(), z = new Z(), W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"', M = "application/vnd.openxmlformats-officedocument.wordprocessingml.", f = clean(font);
    const fixed = [["styles", "styles.xml"], ["numbering", "numbering.xml"], ["settings", "settings.xml"]];
    z.file("[Content_Types].xml", `${XML}<Types xmlns="${PKG}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/><Default Extension="jpg" ContentType="image/jpeg"/><Override PartName="/word/document.xml" ContentType="${M}document.main+xml"/>${fixed.map(([t, p]) => `<Override PartName="/word/${p}" ContentType="${M}${t}+xml"/>`).join("")}<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>`);
    z.file("_rels/.rels", `${XML}<Relationships xmlns="${PKG}relationships"><Relationship Id="rId1" Type="${REL}/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="${PKG}relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>`);
    const now = new Date().toISOString().slice(0, 19) + "Z";
    z.file("docProps/core.xml", `${XML}<cp:coreProperties xmlns:cp="${PKG}metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><dc:title>${clean(title)}</dc:title><dc:creator>PDFBachat</dc:creator><dcterms:created xsi:type="dcterms:W3CDTF">${now}</dcterms:created></cp:coreProperties>`);
    z.file("word/document.xml", `${XML}<w:document ${W} xmlns:r="${REL}" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><w:body>${body}</w:body></w:document>`);
    z.file("word/_rels/document.xml.rels", `${XML}<Relationships xmlns="${PKG}relationships">${fixed.map(([t, p], i) => `<Relationship Id="rId${i + 1}" Type="${REL}/${t}" Target="${p}"/>`).join("")}${this.rels.map(([t, to, ext], i) => `<Relationship Id="rId${i + 10}" Type="${REL}/${t}" Target="${clean(to)}"${ext ? ' TargetMode="External"' : ""}/>`).join("")}</Relationships>`);
    const head = (n, sz) => `<w:style w:type="paragraph" w:styleId="Heading${n}"><w:name w:val="heading ${n}"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:outlineLvl w:val="${n - 1}"/></w:pPr><w:rPr><w:b/><w:bCs/><w:sz w:val="${sz}"/><w:szCs w:val="${sz}"/></w:rPr></w:style>`;
    z.file("word/styles.xml", `${XML}<w:styles ${W}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="${f}" w:hAnsi="${f}" w:eastAsia="${f}" w:cs="Nirmala UI"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="en-IN" w:bidi="hi-IN"/></w:rPr></w:rPrDefault><w:pPrDefault/></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>${head(1, 36)}${head(2, 28)}${head(3, 24)}<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:uiPriority w:val="99"/><w:semiHidden/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style></w:styles>`);
    const lvl = (i, fmt, text, start = 1) => `<w:lvl w:ilvl="${i}"><w:start w:val="${start}"/><w:numFmt w:val="${fmt}"/><w:lvlText w:val="${clean(text)}"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="${360 * (i + 1)}" w:hanging="360"/></w:pPr>${fmt === "bullet" ? '<w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/></w:rPr>' : ""}</w:lvl>`;
    const abs = [["•", "◦", "▪", "•"].map((t, i) => lvl(i, "bullet", t)).join(""), ...lists.map((n) => lvl(0, n.kind, n.wrap.replace("%", "%1"), n.first))];
    z.file("word/numbering.xml", `${XML}<w:numbering ${W}>${abs.map((l, i) => `<w:abstractNum w:abstractNumId="${i}"><w:multiLevelType w:val="${i ? "singleLevel" : "hybridMultilevel"}"/>${l}</w:abstractNum>`).join("")}${abs.map((_, i) => `<w:num w:numId="${i + 1}"><w:abstractNumId w:val="${i}"/></w:num>`).join("")}</w:numbering>`);
    z.file("word/settings.xml", `${XML}<w:settings ${W}><w:defaultTabStop w:val="720"/><w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>`);
    this.media.forEach(([b, ext], i) => z.file(`word/media/p${i + 1}.${ext}`, b));
    return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" });
  }
}
const sect = (w, h, [t, r, b, l]) => `<w:sectPr><w:type w:val="nextPage"/><w:pgSz w:w="${tw(w)}" w:h="${tw(h)}"${w > h ? ' w:orient="landscape"' : ""}/><w:pgMar w:top="${tw(t)}" w:right="${tw(r)}" w:bottom="${tw(b)}" w:left="${tw(l)}" w:header="0" w:footer="0" w:gutter="0"/></w:sectPr>`;
/** Paragraph. Word wants these properties in exactly this order. */
const para = (kids, { style, keep, brk, num, tabs, rtl, before = 0, line, exact, left, right, hang, first, align, sectPr } = {}) => `<w:p><w:pPr>${style ? `<w:pStyle w:val="${style}"/>` : ""}${keep ? "<w:keepNext/>" : ""}${brk ? "<w:pageBreakBefore/>" : ""}${num ? `<w:numPr><w:ilvl w:val="${num[1]}"/><w:numId w:val="${num[0]}"/></w:numPr>` : ""}${tabs?.length ? `<w:tabs>${tabs.map((t) => `<w:tab w:val="${t.type}"${t.dots ? ' w:leader="dot"' : ""} w:pos="${t.pos}"/>`).join("")}</w:tabs>` : ""}${rtl ? "<w:bidi/>" : ""}<w:spacing w:before="${tw(before)}" w:after="0"${line ? ` w:line="${Math.max(20, tw(line))}" w:lineRule="${exact ? "exact" : "atLeast"}"` : ""}/>${left || right || hang || first ? `<w:ind w:left="${tw(left || 0)}"${right ? ` w:right="${tw(right)}"` : ""}${hang ? ` w:hanging="${tw(hang)}"` : first ? ` w:firstLine="${tw(first)}"` : ""}/>` : ""}${align && align !== "left" ? `<w:jc w:val="${align === "justify" ? "both" : align}"/>` : ""}${sectPr || ""}</w:pPr>${kids}</w:p>`;
export async function docxOf(pages, { breaks = true, title = "" } = {}) {
  const D = new Docx(), lists = [], listNo = new Map(), blocks = numberLists(pages.flatMap((p) => p.blocks)), said = blocks.map((b) => b.text || b.rows?.flat().join(" ") || "").join(" "), all = /[\p{Script=Hiragana}\p{Script=Katakana}]/u.test(said) ? "あ" : "";
  const run = (r, big) => {
    const f = clean(r.font || FONT[r.fam] || "Arial"), col = /^#[0-9a-f]{6}$/i.test(r.color) && !light(r.color) && r.color !== "#000000" ? r.color.slice(1).toUpperCase() : r.href ? "0563C1" : "", sz = Math.max(2, Math.round(((r.sup || r.sub) && big ? big : r.size) * 2)), b = r.bold ? 1 : 0, i = r.italic ? 1 : 0;
    const t = `<w:r><w:rPr><w:rFonts w:ascii="${f}" w:hAnsi="${f}" w:eastAsia="${east(r.s + all, f)}" w:cs="${complex(r.s)}"/><w:b w:val="${b}"/><w:bCs w:val="${b}"/>${i ? "<w:i/><w:iCs/>" : ""}${col ? `<w:color w:val="${col}"/>` : ""}<w:sz w:val="${sz}"/><w:szCs w:val="${sz}"/>${r.href ? '<w:u w:val="single"/>' : ""}${r.sup || r.sub ? `<w:vertAlign w:val="${r.sup ? "superscript" : "subscript"}"/>` : ""}${hasRtl(r.s) ? "<w:rtl/>" : ""}</w:rPr>${r.s.split(/(\t|\n)/).map((s) => (s === "\t" ? "<w:tab/>" : s === "\n" ? "<w:br/>" : s && `<w:t xml:space="preserve">${clean(s)}</w:t>`)).join("")}</w:r>`;
    return r.href ? `<w:hyperlink r:id="${D.link(r.href)}">${t}</w:hyperlink>` : t;
  };
  const kids = (runs, big) => merged(runs).map((r) => run(r, big)).join(""), secs = [];
  for (const p of pages) { const s = secs[secs.length - 1]; if (s && Math.abs(s.w - p.w) < 3 && Math.abs(s.h - p.h) < 3) s.pages.push(p); else secs.push({ w: p.w, h: p.h, pages: [p] }); }
  const body = secs.map((s, si) => {
    const all = s.pages.flatMap((p) => p.blocks), num = (f, d) => { const v = all.map(f).filter(Number.isFinite); return v.length ? d(...v) : NaN; };
    const ml = Math.min(s.w * 0.25, Math.max(20, num((b) => b.x, Math.min) || 56)), mr = Math.min(s.w * 0.25, Math.max(20, s.w - num((b) => b.x2, Math.max) || 56)), mt = Math.min(120, Math.max(18, num((b) => (b.runs ? b.y - b.size : b.y), Math.min) || 56)), mb = Math.min(50, Math.max(18, (s.h - num((b) => b.y2, Math.max)) * 0.5 || 40)), cw = s.w - ml - mr; let o = "";
    s.pages.forEach((p, pi) => {
      let prev = null, brk = pi > 0 && breaks;
      const pad = (sz = 2) => { o += para("", { brk, line: sz, exact: true }); brk = false; };
      if (!p.blocks.length && brk) pad();
      for (const b of p.blocks) {
        const topY = b.runs ? b.y - b.size : b.y, gap = prev && topY > prev.y2 ? Math.max(0, Math.min(60, topY - prev.y2 - (prev.runs ? prev.size * 0.25 : 0))) : prev ? 6 : 0, L0 = b.col ? b.left : ml;
        if (b.type === "table") {
          if (brk || prev?.type === "table") pad(Math.max(2, Math.min(24, gap || 2)));
          const cols = b.rtl ? b.cols.map((c) => ({ a: s.w - c.b, b: s.w - c.a })) : b.cols, n = cols.length, grid = b.ruled !== undefined, ed = cols.map((c, i) => (grid ? c.a : i ? (cols[i - 1].b + c.a) / 2 : c.a - 4)); ed.push(cols[n - 1].b + (grid ? 0 : 4));
          const k = Math.min(1, (cw + 12) / (ed[n] - ed[0])), wd = b.cols.map((_, i) => Math.max(200, tw((ed[i + 1] - ed[i]) * k))), sum = (a, z) => wd.slice(a, z).reduce((x, y) => x + y, 0), down = Array(n).fill(null);
          const rowsX = b.cells.map((r, ri) => {
            let tr = "";
            for (let i = 0; i < n;) {
              const c = r[i], up = down[i]; let cs = 1, merge = "", inner = "<w:p/>", al = "";
              if (c) { cs = c.cs; if (c.rs > 1) { merge = '<w:vMerge w:val="restart"/>'; down[i] = { cs, left: c.rs - 1 }; } inner = para(kids(c.runs), { align: c.align, rtl: b.rtl }); }
              else if (up?.left) { cs = up.cs; merge = "<w:vMerge/>"; if (!--up.left) down[i] = null; }
              tr += `<w:tc><w:tcPr><w:tcW w:w="${sum(i, i + cs)}" w:type="dxa"/>${cs > 1 ? `<w:gridSpan w:val="${cs}"/>` : ""}${merge}${al}<w:vAlign w:val="center"/></w:tcPr>${inner}</w:tc>`; i += cs;
            }
            return `<w:tr><w:trPr><w:cantSplit/>${ri === 0 && b.head && b.cells.length > 3 ? "<w:tblHeader/>" : ""}</w:trPr>${tr}</w:tr>`;
          }).join("");
          o += `<w:tbl><w:tblPr>${b.rtl ? "<w:bidiVisual/>" : ""}<w:tblW w:w="${sum(0, n)}" w:type="dxa"/><w:tblInd w:w="${Math.max(0, tw(Math.min(ed[0] - (b.rtl ? mr : ml), cw - (ed[n] - ed[0]) * k)))}" w:type="dxa"/>${b.ruled ? `<w:tblBorders>${["top", "left", "bottom", "right", "insideH", "insideV"].map((e) => `<w:${e} w:val="single" w:sz="4" w:space="0" w:color="808080"/>`).join("")}</w:tblBorders>` : ""}<w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="60" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="60" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>${wd.map((x) => `<w:gridCol w:w="${x}"/>`).join("")}</w:tblGrid>${rowsX}</w:tbl>`;
        } else if (b.type === "pic") {
          if (!b.png) continue;
          const pw = b.x2 - b.x, ph = b.y2 - b.y, k = Math.min(1, cw / pw, (s.h - mt - mb - 10) / ph), mid = Math.abs((b.x + b.x2) / 2 - s.w / 2) < 8 && pw < cw * 0.9;
          o += para(D.pic(b.png, "png", pw * k, ph * k), { brk, align: mid ? "center" : "left", left: mid ? 0 : Math.max(0, Math.min(b.x - L0, cw - pw * k)), before: gap }); brk = false;
        } else {
          // Right to left: the start of a line is on the right, so every distance is taken from there.
          const R0 = b.col ? b.right : s.w - mr, from = (v) => (b.rtl ? R0 - v : v - L0);
          const lead = b.n > 1 && b.lead ? b.lead : b.size * 1.18, x = Math.max(0, Math.min(cw * 0.7, from(b.rtl ? b.x2 : b.x))), q = { rtl: b.rtl, brk, style: b.head ? "Heading" + b.head : "", keep: !!b.head, before: Math.max(0, gap - (lead - b.size) * 0.7), line: lead, exact: b.n > 1, align: b.align }; brk = false;
          q.tabs = b.toc ? [{ type: "right", pos: tw(cw), dots: true }] : b.runs.filter((r) => r.s === "\t").map((r) => ({ type: "left", pos: Math.max(1, tw(from(b.rtl ? r.x + r.w : r.x))) }));
          if (b.bullet) {
            if (b.num && !listNo.has(b.num.list)) { lists.push(b.num); listNo.set(b.num.list, lists.length + 1); }
            q.hang = Math.max(10, Math.min(48, b.tx ? Math.abs(b.tx - (b.rtl ? b.x2 : b.x)) : b.size * 1.5)); q.left = x + q.hang; q.num = b.num ? [listNo.get(b.num.list), 0] : [1, Math.min(3, b.level)];
          } else if (b.align === "left" || b.align === "justify") { q.left = x; q.first = b.first > 0 ? b.first : 0; q.right = b.col || b.n < 2 ? 0 : Math.max(0, Math.min(cw * 0.5, (b.rtl ? b.x - ml : s.w - mr - b.x2) - 6)); }
          o += para(kids(unmarked(b), b.size), q);
        }
        prev = b;
      }
      if (prev?.type === "table") pad();
    });
    const sp = sect(s.w, s.h, [mt, mr, mb, ml]); return o + (si < secs.length - 1 ? para("", { line: 1, exact: true, sectPr: sp }) : sp);
  }).join("");
  const fam = {}; for (const r of blocks.flatMap((b) => b.runs || [])) { const k = r.font || FONT[r.fam] || "Arial"; fam[k] = (fam[k] || 0) + r.s.length; }
  return D.save(body, { font: Object.entries(fam).sort((a, b) => b[1] - a[1])[0]?.[0], lists, title });
}
/** Each page as one full-page picture. pics: [{jpg, w, h}] in points. */
export async function docxPics(pics, { title = "" } = {}) {
  const D = new Docx(), last = pics.length - 1;
  return D.save(pics.map((p, i) => { const s = sect(p.w, p.h, [0, 0, 0, 0]); return para(D.pic(p.jpg, "jpg", p.w, p.h, true), { line: 1, exact: true, sectPr: i < last ? s : "" }) + (i < last ? "" : s); }).join(""), { title });
}

/* ---------- Excel ---------- */
export const colName = (i) => { let s = ""; for (i++; i; i = Math.floor((i - 1) / 26)) s = String.fromCharCode(65 + ((i - 1) % 26)) + s; return s; };
/** "1,23,456.78", "(500)", "12.5%", "₹ 40", "900.00 Cr" -> {v, fmt}. What only looks like a number (codes, phone numbers, dates) -> null. */
export function numberOf(s) {
  s = s.trim(); if (!NUM.test(s)) return null;
  const [a, dec = ""] = s.match(/\d[\d,]*(?:\.\d+)?/)[0].split(".");
  if (!/^(\d+|\d{1,3}(,\d{2,3})*,\d{3})$/.test(a)) return null;
  const bare = a.replace(/,/g, ""); if ((bare.length > 1 && bare[0] === "0") || bare.length + dec.length > 15 || (bare.length > 9 && !a.includes(",") && !dec)) return null;
  const paren = /\(/.test(s) && /\)/.test(s); if (/[()]/.test(s) && !paren) return null;
  const neg = paren || /[-−]/.test(s), pct = s.includes("%"), cur = s.match(/₹|Rs\.?|INR|\$|€|£/i)?.[0], tail = s.match(/(Cr|Dr)\.?$/i)?.[0];
  let v = +(bare + (dec ? "." + dec : "")); if (pct) v = +(v / 100).toPrecision(15); if (neg) v = -v;
  const z = dec ? "." + "0".repeat(dec.length) : "", pre = cur ? `"${cur}${/[a-z.]/i.test(cur) ? " " : ""}"` : "", post = tail ? `" ${tail}"` : "";
  const lakh = /^\d{1,2}(,\d\d)+,\d{3}$/.test(a), std = a.includes(",") ? "#,##0" : "0";
  const fmt = pct ? "0" + z + "%" : lakh && !neg ? `[>=10000000]${pre}##\\,##\\,##\\,##0${z}${post};[>=100000]${pre}##\\,##\\,##0${z}${post};${pre}#,##0${z}${post}` : paren ? `${pre}${std}${z}${post};(${pre}${std}${z}${post})` : pre + std + z + post;
  return { v, fmt: fmt === "0" ? "" : fmt };
}
/** sheets: [{name, rtl: columns from right to left, rows: [[{t, bold, align, cs, rs, table, text, val, mark} | null]]}]. val: {v, fmt}, for a number numberOf() does not read, such as 1.234,50. mark: a yellow cell. */
export async function xlsxOf(sheets, { numbers = true } = {}) {
  const Z = await L.zip(), z = new Z(), fmts = [], xfs = ['<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'], names = new Set();
  let yellow = false; const style = (fmt, bold, al, wrap, mark) => {
    let id = 0; if (fmt) { let i = fmts.indexOf(fmt); if (i < 0) i = fmts.push(fmt) - 1; id = 164 + i; }
    const x = `<xf numFmtId="${id}" fontId="${bold ? 1 : 0}" fillId="${mark ? 2 : 0}" borderId="0" xfId="0"${id ? ' applyNumberFormat="1"' : ""}${bold ? ' applyFont="1"' : ""}${mark ? ' applyFill="1"' : ""} applyAlignment="1"><alignment${al && al !== "left" && al !== "justify" ? ` horizontal="${al}"` : ""} vertical="top"${wrap ? ' wrapText="1"' : ""}/></xf>`;
    let i = xfs.indexOf(x); if (i < 0) i = xfs.push(x) - 1; return i;
  };
  const strs = new Map(), si = (s) => { if (!strs.has(s)) strs.set(s, strs.size); return strs.get(s); }; let uses = 0;
  sheets.forEach((s, n) => {
    const b0 = (s.name || "Sheet").replace(/[\\/?*[\]:]/g, " ").replace(/^'+|'+$/g, "").trim().slice(0, 28) || "Sheet"; let nm = b0, k = 2; while (names.has(nm.toLowerCase())) nm = b0 + " " + k++; names.add(nm.toLowerCase()); s.nm = nm;
    const w = [], merges = [];
    const body = s.rows.map((r, ri) => {
      const cs = r.map((c, i) => {
        if (c && (c.cs > 1 || c.rs > 1)) merges.push([i, ri, c]);
        if (!c?.t) return "";
        const ref = colName(i) + (ri + 1), num = numbers && !c.text ? c.val || numberOf(c.t) : null, t = c.t.slice(0, 32000), wrap = c.table && t.length > 44; yellow ||= !!c.mark;
        if (c.table && !(c.cs > 1)) w[i] = Math.max(w[i] || 0, wrap ? 46 : t.length + 3);
        if (num) return `<c r="${ref}" s="${style(num.fmt, c.bold, null, false, c.mark)}"><v>${num.v}</v></c>`;
        uses++; return `<c r="${ref}" s="${style("", c.bold, c.align, wrap, c.mark)}" t="s"><v>${si(t)}</v></c>`;
      }).join("");
      return cs && `<row r="${ri + 1}">${cs}</row>`;
    }).join("");
    const wide = w.length ? `<cols>${Array.from(w, (x, i) => `<col min="${i + 1}" max="${i + 1}" width="${Math.max(6, x || 9)}" customWidth="1"/>`).join("")}</cols>` : "";
    z.file(`xl/worksheets/sheet${n + 1}.xml`, `${XML}<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">${s.rtl ? '<sheetViews><sheetView rightToLeft="1" workbookViewId="0"/></sheetViews>' : ""}${wide}<sheetData>${body}</sheetData>${merges.length ? `<mergeCells count="${merges.length}">${merges.map(([i, r, c]) => `<mergeCell ref="${colName(i)}${r + 1}:${colName(i + c.cs - 1)}${r + c.rs}"/>`).join("")}</mergeCells>` : ""}<pageMargins left="0.5" right="0.5" top="0.5" bottom="0.5" header="0.3" footer="0.3"/></worksheet>`);
  });
  const M = "application/vnd.openxmlformats-officedocument.spreadsheetml.", R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships", P = "http://schemas.openxmlformats.org/package/2006/";
  z.file("[Content_Types].xml", `${XML}<Types xmlns="${P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${M}sheet.main+xml"/>${sheets.map((_, i) => `<Override PartName="/xl/worksheets/sheet${i + 1}.xml" ContentType="${M}worksheet+xml"/>`).join("")}<Override PartName="/xl/styles.xml" ContentType="${M}styles+xml"/><Override PartName="/xl/sharedStrings.xml" ContentType="${M}sharedStrings+xml"/></Types>`);
  z.file("_rels/.rels", `${XML}<Relationships xmlns="${P}relationships"><Relationship Id="rId1" Type="${R}/officeDocument" Target="xl/workbook.xml"/></Relationships>`);
  z.file("xl/workbook.xml", `${XML}<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="${R}"><sheets>${sheets.map((s, i) => `<sheet name="${clean(s.nm)}" sheetId="${i + 1}" r:id="rId${i + 1}"/>`).join("")}</sheets></workbook>`);
  z.file("xl/_rels/workbook.xml.rels", `${XML}<Relationships xmlns="${P}relationships">${sheets.map((_, i) => `<Relationship Id="rId${i + 1}" Type="${R}/worksheet" Target="worksheets/sheet${i + 1}.xml"/>`).join("")}<Relationship Id="rId${sheets.length + 1}" Type="${R}/styles" Target="styles.xml"/><Relationship Id="rId${sheets.length + 2}" Type="${R}/sharedStrings" Target="sharedStrings.xml"/></Relationships>`);
  z.file("xl/sharedStrings.xml", `${XML}<sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="${uses}" uniqueCount="${strs.size}">${[...strs.keys()].map((s) => `<si><t xml:space="preserve">${clean(s)}</t></si>`).join("")}</sst>`);
  z.file("xl/styles.xml", `${XML}<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">${fmts.length ? `<numFmts count="${fmts.length}">${fmts.map((f, i) => `<numFmt numFmtId="${164 + i}" formatCode="${clean(f)}"/>`).join("")}</numFmts>` : ""}<fonts count="2"><font><sz val="11"/><name val="Calibri"/><family val="2"/></font><font><b/><sz val="11"/><name val="Calibri"/><family val="2"/></font></fonts><fills count="${yellow ? 3 : 2}"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>${yellow ? '<fill><patternFill patternType="solid"><fgColor rgb="FFFFE58A"/><bgColor indexed="64"/></patternFill></fill>' : ""}</fills><borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="${xfs.length}">${xfs.join("")}</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>`);
  return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" });
}

/* ---------- PowerPoint ---------- */
/** Text of a page as boxes: lines that belong together share one. */
export function textBoxes(its) {
  const boxes = [];
  its = its.filter((i) => !(i.field && /^\[[x ]\]$/.test(i.s))); // tick boxes are already in the picture
  for (const r of rows(its, 0.9)) for (const s of r.segs) {
    let b = null;
    for (let i = boxes.length - 1; i >= 0 && !b; i--) { const q = boxes[i], l = q.lines[q.lines.length - 1], g = r.y - l.y; if (g > 0 && g < 1.45 * r.size && Math.abs(l.size - r.size) < 0.6 && (q.lead == null || Math.abs(g - q.lead) < 1) && l.text.length > 18 && (Math.abs(l.x - s.x) < 2 || (isRtl(s.text) && Math.abs(l.x2 - s.x2) < 2) || Math.abs(l.x + l.x2 - s.x - s.x2) < 3)) b = q; }
    const ln = { x: s.x, x2: s.x2, y: r.y, size: r.size, text: s.text, runs: s.runs };
    if (b) { b.lead ??= r.y - b.lines[b.lines.length - 1].y; b.lines.push(ln); if (Math.abs(ln.x - b.lines[0].x) > 2 && !(isRtl(ln.text) && Math.abs(ln.x2 - b.lines[0].x2) < 2)) b.center = true; } else boxes.push({ lines: [ln], lead: null });
  }
  for (const i of its) if (i.ang && i.s.trim()) boxes.push({ turn: i.ang, lines: [{ x: i.x, x2: i.x + i.w, y: i.y, size: i.size, text: i.s, runs: [i] }] });
  return boxes;
}
/** slides: [{w, h, pic: {bytes, ext} | null, boxes, cover}] in points. */
export async function pptxOf(slides, { title = "" } = {}) {
  const Z = await L.zip(), z = new Z(), E = (pt) => Math.round(pt * 12700), W = slides[0].w, H = slides[0].h;
  const T = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/", PK = "http://schemas.openxmlformats.org/package/2006/", CT = "application/vnd.openxmlformats-officedocument.presentationml.";
  const A = `xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="${T.slice(0, -1)}" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"`;
  const rels = (l) => `${XML}<Relationships xmlns="${PK}relationships">${l.map(([id, t, to, ext]) => `<Relationship Id="${id}" Type="${T}${t}" Target="${clean(to)}"${ext ? ' TargetMode="External"' : ""}/>`).join("")}</Relationships>`;
  const root = '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>';
  slides.forEach((s, n) => {
    const k = Math.min(W / s.w, H / s.h), dx = (W - s.w * k) / 2, dy = (H - s.h * k) / 2, rl = [["rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"]]; let id = 2, sp = "";
    if (s.pic) { z.file(`ppt/media/p${n + 1}.${s.pic.ext}`, s.pic.bytes); rl.push(["rId2", "image", `../media/p${n + 1}.${s.pic.ext}`]); sp += `<p:pic><p:nvPicPr><p:cNvPr id="${id++}" name="Page ${n + 1}" descr="Page ${n + 1}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr><p:blipFill><a:blip r:embed="rId2"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="${E(dx)}" y="${E(dy)}"/><a:ext cx="${E(s.w * k)}" cy="${E(s.h * k)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>`; }
    for (const b of s.boxes || []) {
      const l = b.lines, sz = l[0].size, lead = b.lead || sz * 1.2, x = Math.min(...l.map((q) => q.x)), w = Math.max(...l.map((q) => q.x2)) - x + 1, h = lead * l.length; let ox = x, oy = l[0].y - sz * 0.72 - lead * 0.2, rot = "";
      if (b.turn) { const t = (b.turn * Math.PI) / 180, c = [l[0].x + (w / 2) * Math.cos(t) + sz * 0.3 * Math.sin(t), l[0].y + (w / 2) * Math.sin(t) - sz * 0.3 * Math.cos(t)]; ox = c[0] - w / 2; oy = c[1] - h / 2; rot = ` rot="${((b.turn + 360) % 360) * 60000}"`; }
      const paras = l.map((q) => `<a:p><a:pPr algn="${b.center ? "ctr" : isRtl(q.text) ? "r" : "l"}"${isRtl(q.text) ? ' rtl="1"' : ""}><a:lnSpc><a:spcPts val="${Math.max(100, Math.round(lead * k * 100))}"/></a:lnSpc><a:spcBef><a:spcPts val="0"/></a:spcBef></a:pPr>${merged(q.runs).map((r) => {
        const f = clean(r.font || FONT[r.fam] || "Arial"); let href = ""; if (r.href) { let e = rl.find((q) => q[2] === r.href); if (!e) rl.push((e = ["rId" + (rl.length + 2), "hyperlink", r.href, true])); href = `<a:hlinkClick r:id="${e[0]}"/>`; }
        return `<a:r><a:rPr lang="en-IN" sz="${Math.max(100, Math.round((r.sup || r.sub ? sz : r.size) * k * 100))}"${r.bold ? ' b="1"' : ""}${r.italic ? ' i="1"' : ""}${r.sup ? ' baseline="30000"' : r.sub ? ' baseline="-25000"' : ""} dirty="0"><a:solidFill><a:srgbClr val="${(/^#[0-9a-f]{6}$/i.test(r.color) ? r.color : "#000000").slice(1).toUpperCase()}"/></a:solidFill><a:latin typeface="${f}"/>${east(r.s, "") && `<a:ea typeface="${east(r.s, "")}"/>`}<a:cs typeface="${complex(r.s)}"/>${href}</a:rPr><a:t>${clean(r.s.replace(/[\t\n]/g, " "))}</a:t></a:r>`; }).join("")}</a:p>`).join("");
      sp += `<p:sp><p:nvSpPr><p:cNvPr id="${id}" name="Text ${id++}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm${rot}><a:off x="${E(dx + ox * k)}" y="${E(dy + oy * k)}"/><a:ext cx="${E(w * k)}" cy="${E(h * k)}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>${s.cover ? '<a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill>' : "<a:noFill/>"}</p:spPr><p:txBody><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"><a:noAutofit/></a:bodyPr><a:lstStyle/>${paras}</p:txBody></p:sp>`;
    }
    z.file(`ppt/slides/slide${n + 1}.xml`, `${XML}<p:sld ${A}><p:cSld><p:spTree>${root}${sp}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>`);
    z.file(`ppt/slides/_rels/slide${n + 1}.xml.rels`, rels(rl));
  });
  const N = slides.length, map = '<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>', white = '<p:bg><p:bgPr><a:solidFill><a:srgbClr val="FFFFFF"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>';
  z.file("[Content_Types].xml", `${XML}<Types xmlns="${PK}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Default Extension="jpg" ContentType="image/jpeg"/><Default Extension="png" ContentType="image/png"/><Override PartName="/ppt/presentation.xml" ContentType="${CT}presentation.main+xml"/><Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="${CT}slideMaster+xml"/><Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="${CT}slideLayout+xml"/><Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>${slides.map((_, i) => `<Override PartName="/ppt/slides/slide${i + 1}.xml" ContentType="${CT}slide+xml"/>`).join("")}</Types>`);
  z.file("_rels/.rels", `${XML}<Relationships xmlns="${PK}relationships"><Relationship Id="rId1" Type="${T}officeDocument" Target="ppt/presentation.xml"/><Relationship Id="rId2" Type="${PK}relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>`);
  z.file("docProps/core.xml", `${XML}<cp:coreProperties xmlns:cp="${PK}metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>${clean(title)}</dc:title><dc:creator>PDFBachat</dc:creator></cp:coreProperties>`);
  z.file("ppt/presentation.xml", `${XML}<p:presentation ${A}><p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst><p:sldIdLst>${slides.map((_, i) => `<p:sldId id="${256 + i}" r:id="rId${i + 2}"/>`).join("")}</p:sldIdLst><p:sldSz cx="${Math.min(51206400, Math.max(914400, E(W)))}" cy="${Math.min(51206400, Math.max(914400, E(H)))}"/><p:notesSz cx="6858000" cy="9144000"/></p:presentation>`);
  z.file("ppt/_rels/presentation.xml.rels", rels([["rId1", "slideMaster", "slideMasters/slideMaster1.xml"], ...slides.map((_, i) => ["rId" + (i + 2), "slide", `slides/slide${i + 1}.xml`]), ["rId" + (N + 2), "theme", "theme/theme1.xml"]]));
  z.file("ppt/slideMasters/slideMaster1.xml", `${XML}<p:sldMaster ${A}><p:cSld>${white}<p:spTree>${root}</p:spTree></p:cSld>${map}<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst><p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles></p:sldMaster>`);
  z.file("ppt/slideMasters/_rels/slideMaster1.xml.rels", rels([["rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"], ["rId2", "theme", "../theme/theme1.xml"]]));
  z.file("ppt/slideLayouts/slideLayout1.xml", `${XML}<p:sldLayout ${A} type="blank" preserve="1"><p:cSld name="Blank"><p:spTree>${root}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>`);
  z.file("ppt/slideLayouts/_rels/slideLayout1.xml.rels", rels([["rId1", "slideMaster", "../slideMasters/slideMaster1.xml"]]));
  const c = (n, v) => `<a:${n}><a:srgbClr val="${v}"/></a:${n}>`, f = (n) => `<a:${n}Font><a:latin typeface="Arial"/><a:ea typeface=""/><a:cs typeface=""/></a:${n}Font>`, sf = '<a:solidFill><a:schemeClr val="phClr"/></a:solidFill>', ln = `<a:ln w="9525">${sf}</a:ln>`, ef = "<a:effectStyle><a:effectLst/></a:effectStyle>";
  z.file("ppt/theme/theme1.xml", `${XML}<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Plain"><a:themeElements><a:clrScheme name="Plain">${c("dk1", "000000")}${c("lt1", "FFFFFF")}${c("dk2", "44546A")}${c("lt2", "E7E6E6")}${c("accent1", "4472C4")}${c("accent2", "ED7D31")}${c("accent3", "A5A5A5")}${c("accent4", "FFC000")}${c("accent5", "5B9BD5")}${c("accent6", "70AD47")}${c("hlink", "0563C1")}${c("folHlink", "954F72")}</a:clrScheme><a:fontScheme name="Plain">${f("major")}${f("minor")}</a:fontScheme><a:fmtScheme name="Plain"><a:fillStyleLst>${sf.repeat(3)}</a:fillStyleLst><a:lnStyleLst>${ln.repeat(3)}</a:lnStyleLst><a:effectStyleLst>${ef.repeat(3)}</a:effectStyleLst><a:bgFillStyleLst>${sf.repeat(3)}</a:bgFillStyleLst></a:fmtScheme></a:themeElements></a:theme>`);
  return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.presentationml.presentation" });
}

/* ---------- HTML ---------- */
export function inline(runs, { bold = true } = {}) {
  return merged(runs).map((r) => {
    let s = clean(r.s).replace(/\n/g, "<br/>").replace(/\t/g, " &#160; "); if (!s.trim()) return s; const [, lead, mid, end] = s.match(/^(\s*)([\s\S]*?)(\s*)$/); s = mid;
    if (r.fam === "mono") s = `<code>${s}</code>`; if (r.italic) s = `<em>${s}</em>`; if (r.bold && bold) s = `<strong>${s}</strong>`; if (r.sup) s = `<sup>${s}</sup>`; if (r.sub) s = `<sub>${s}</sub>`;
    return lead + (r.href ? `<a href="${clean(r.href)}">${s}</a>` : s) + end;
  }).join("").trim();
}
const dir = (b) => (b.rtl ? ' dir="rtl"' : "");
/** Blocks as clean XHTML. src(b) gives the address of a picture. */
export function htmlOf(blocks, src) {
  numberLists(blocks); let o = "", st = [];
  const close = (to) => { while (st.length > to) o += `</li></${st.pop().tag}>\n`; };
  for (const b of blocks) {
    if (b.bullet) {
      const tag = b.num ? "ol" : "ul", key = tag + (b.num?.list || ""), lv = Math.min(b.level, st.length);
      close(lv + 1); if (st[lv] && st[lv].key !== key) close(lv);
      if (st[lv]) o += "</li>\n"; else { const ty = { lowerLetter: "a", upperLetter: "A", lowerRoman: "i" }[b.num?.kind]; o += `\n<${tag}${ty ? ` type="${ty}"` : ""}${b.num && b.num.no !== 1 ? ` start="${b.num.no}"` : ""}${dir(b)}>\n`; st.push({ tag, key }); }
      o += `<li>${inline(unmarked(b))}`; continue;
    }
    close(0);
    if (b.type === "table") {
      const row = (r, t) => `<tr>${r.map((c) => c && `<${t}${c.cs > 1 ? ` colspan="${c.cs}"` : ""}${c.rs > 1 ? ` rowspan="${c.rs}"` : ""}${c.align && c.align !== "left" ? ` style="text-align:${side(b, c.align)}"` : ""}>${inline(c.runs, { bold: t === "td" })}</${t}>`).filter(Boolean).join("")}</tr>\n`;
      const hd = b.head && !b.cells[0].some((c) => !c || c.rs > 1);
      o += `<div class="tbl"><table${b.ruled ? ' class="ruled"' : ""}${dir(b)}>\n${hd ? `<thead>${row(b.cells[0], "th")}</thead>\n` : ""}<tbody>${b.cells.slice(hd ? 1 : 0).map((r) => row(r, "td")).join("")}</tbody></table></div>\n`;
    } else if (b.type === "pic") { const u = src?.(b); if (u) o += `<p class="pic"><img src="${clean(u)}" alt="" style="width:${Math.round((b.x2 - b.x) * 1.33)}px"/></p>\n`; }
    else { const t = b.head ? "h" + b.head : "p"; o += `<${t}${b.align === "center" || b.align === "right" ? ` style="text-align:${side(b, b.align)}"` : ""}${dir(b)}>${inline(b.runs, { bold: !b.head })}</${t}>\n`; }
  }
  close(0); return o;
}
export const PROSE = "h1,h2,h3{line-height:1.25;margin:1.4em 0 .5em}p{margin:0 0 .9em}img{max-width:100%;height:auto}.tbl{overflow-x:auto;margin:1em 0}table{border-collapse:collapse}th,td{padding:.35em .7em;text-align:start;vertical-align:top;border-bottom:1px solid #bbb}.ruled th,.ruled td{border:1px solid #999}li{margin:.25em 0}";

/* ---------- EPUB ---------- */
/** chapters: [{title, html}]; pics: [{name, bytes}] */
export async function epubOf({ title, author, lang = "en", chapters, pics, cover }) {
  const Z = await L.zip(), z = new Z(), id = "urn:uuid:" + "10000000-1000-4000-8000-100000000000".replace(/[018]/g, (c) => (+c ^ (crypto.getRandomValues(new Uint8Array(1))[0] & (15 >> (+c / 4)))).toString(16));
  z.file("mimetype", "application/epub+zip", { compression: "STORE" });
  z.file("META-INF/container.xml", `${XML}<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>`);
  const page = (t, b) => `<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="${lang}" xml:lang="${lang}"><head><meta charset="UTF-8"/><title>${clean(t)}</title><link rel="stylesheet" type="text/css" href="book.css"/></head><body>${b}</body></html>`;
  z.file("OEBPS/book.css", PROSE + "body{margin:0 4%;line-height:1.5}.cover{text-align:center;margin:0}.cover img{max-height:95vh}");
  if (cover) { z.file("OEBPS/cover.jpg", cover); z.file("OEBPS/cover.xhtml", page(title, '<p class="cover"><img src="cover.jpg" alt="Cover"/></p>')); }
  chapters.forEach((c, i) => z.file(`OEBPS/c${i + 1}.xhtml`, page(c.title, c.html)));
  for (const p of pics) z.file("OEBPS/" + p.name, p.bytes);
  z.file("OEBPS/nav.xhtml", page("Contents", `<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>${chapters.map((c, i) => `<li><a href="c${i + 1}.xhtml">${clean(c.title)}</a></li>`).join("")}</ol></nav>`));
  z.file("OEBPS/toc.ncx", `${XML}<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head><meta name="dtb:uid" content="${id}"/></head><docTitle><text>${clean(title)}</text></docTitle><navMap>${chapters.map((c, i) => `<navPoint id="n${i + 1}" playOrder="${i + 1}"><navLabel><text>${clean(c.title)}</text></navLabel><content src="c${i + 1}.xhtml"/></navPoint>`).join("")}</navMap></ncx>`);
  z.file("OEBPS/book.opf", `${XML}<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="${lang}"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">${id}</dc:identifier><dc:title>${clean(title)}</dc:title><dc:language>${lang}</dc:language>${author ? `<dc:creator>${clean(author)}</dc:creator>` : ""}<meta property="dcterms:modified">${new Date().toISOString().slice(0, 19)}Z</meta>${cover ? '<meta name="cover" content="cover-img"/>' : ""}</metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/><item id="css" href="book.css" media-type="text/css"/>${cover ? '<item id="cover-img" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/><item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>' : ""}${chapters.map((_, i) => `<item id="c${i + 1}" href="c${i + 1}.xhtml" media-type="application/xhtml+xml"/>`).join("")}${pics.map((p, i) => `<item id="i${i + 1}" href="${p.name}" media-type="image/png"/>`).join("")}</manifest><spine toc="ncx">${cover ? '<itemref idref="cover"/>' : ""}${chapters.map((_, i) => `<itemref idref="c${i + 1}"/>`).join("")}</spine></package>`);
  return z.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/epub+zip" });
}

/* ---------- Pieces of a page as pictures ---------- */
export function cut(c, b) {
  const k = c.scale, x = Math.floor(b.x * k), y = Math.floor(b.y * k), w = Math.max(1, Math.min(c.width - x, Math.ceil((b.x2 - b.x) * k))), h = Math.max(1, Math.min(c.height - y, Math.ceil((b.y2 - b.y) * k)));
  const n = el("canvas"); n.width = w; n.height = h; n.getContext("2d").drawImage(c, x, y, w, h, 0, 0, w, h); return toBytes(n, "image/png");
}

/* ---------- Word from Markdown ---------- */
/** Takes the tree made by own/md.js. */
export async function docxOfMarkdown(tree, title = "") {
  const D = new Docx(), lists = [], W = 451, box = "<w:tblBorders>" + ["top", "left", "bottom", "right", "insideH", "insideV"].map((e) => `<w:${e} w:val="single" w:sz="4" w:space="0" w:color="A0A0A0"/>`).join("") + "</w:tblBorders>";
  const plain = (s) => s.replace(/&(amp|lt|gt|quot|#39|nbsp);/g, (_, x) => ({ amp: "&", lt: "<", gt: ">", quot: '"', "#39": "'", nbsp: " " })[x]);
  const run = (s, o) => `<w:r><w:rPr>${o.mono ? '<w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:cs="Courier New"/>' : ""}${o.b ? "<w:b/><w:bCs/>" : ""}${o.i ? "<w:i/><w:iCs/>" : ""}${o.del ? "<w:strike/>" : ""}${o.link ? '<w:color w:val="0563C1"/><w:u w:val="single"/>' : ""}</w:rPr>${s.split("\n").map((x) => `<w:t xml:space="preserve">${clean(x)}</w:t>`).join(o.mono ? "<w:br/>" : '<w:t xml:space="preserve"> </w:t>')}</w:r>`;
  const runs = (ts = [], o = {}) => ts.map((t) => {
    if (t.type === "br") return "<w:r><w:br/></w:r>"; if (t.type === "html") return /^<br/i.test(t.text) ? "<w:r><w:br/></w:r>" : "";
    if (t.type === "link" && /^(https?|mailto):/i.test(t.href)) return `<w:hyperlink r:id="${D.link(t.href)}">${runs(t.tokens, { ...o, link: 1 })}</w:hyperlink>`;
    const p = { ...o, ...({ strong: { b: 1 }, em: { i: 1 }, del: { del: 1 }, codespan: { mono: 1 } })[t.type] }; return t.tokens ? runs(t.tokens, p) : run(t.type === "codespan" ? t.text : plain(t.text || ""), p);
  }).join("");
  const add = (ts, lv = 0, left = 0) => ts.map((t) => {
    if (t.type === "heading") return para(runs(t.tokens), { style: "Heading" + Math.min(3, t.depth), keep: true, before: 12 });
    if (t.type === "paragraph" || t.type === "text") return para(runs(t.tokens || [t]), { before: 6, left });
    if (t.type === "code") return para(run(t.text, { mono: 1 }), { before: 6, left: left + 10 });
    if (t.type === "blockquote") return add(t.tokens, lv, left + 24);
    if (t.type === "hr") return para("", { before: 8 });
    if (t.type === "table") { const n = t.header.length, w = Math.floor((W * 20) / n); return `<w:tbl><w:tblPr><w:tblW w:w="${w * n}" w:type="dxa"/>${box}<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>${`<w:gridCol w:w="${w}"/>`.repeat(n)}</w:tblGrid>${[t.header, ...t.rows].map((r, y) => `<w:tr>${r.map((c) => `<w:tc><w:tcPr><w:tcW w:w="${w}" w:type="dxa"/></w:tcPr>${para(runs(c.tokens, y ? {} : { b: 1 }), { align: c.align || "left" })}</w:tc>`).join("")}</w:tr>`).join("")}</w:tbl>` + para("", {}); }
    if (t.type !== "list") return "";
    let id = 1; if (t.ordered) { lists.push({ kind: "decimal", wrap: "%.", first: t.start || 1 }); id = lists.length + 1; }
    return t.items.map((it) => it.tokens.map((x, i) => (i || !/paragraph|text/.test(x.type) ? add([x], lv + 1, left + 18 * (lv + 1)) : para((it.task ? run(it.checked ? "☑ " : "☐ ", {}) : "") + runs(x.tokens), { num: [id, t.ordered ? 0 : Math.min(3, lv)], left: left + 18 * (lv + 1), hang: 18, before: 2 }))).join("")).join("");
  }).join("");
  return D.save(add(tree) + sect(595.3, 841.9, [72, 72, 72, 72]), { font: "Calibri", lists, title });
}
