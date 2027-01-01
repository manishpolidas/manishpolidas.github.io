// Readers that turn office files and e-books into HTML for html2pdf.js.
import { L, FAM, esc, UserError } from "./core.js";

const parse = (s, type = "application/xml") => new DOMParser().parseFromString(s, type);
const kid = (n, t) => { if (n) for (const c of n.children) if (c.localName === t) return c; return null; };
const kids = (n, t) => (n ? [...n.children].filter((c) => !t || c.localName === t) : []);
const dig = (n, ...p) => p.reduce((a, t) => kid(a, t), n);
const all = (n, t) => (n ? [...n.getElementsByTagNameNS("*", t)] : []);
const isRel = (a) => /relationships/.test(a.namespaceURI || "");
const at = (n, t) => { if (n) for (const a of n.attributes) if (a.localName === t && !isRel(a)) return a.value; return null; };
const rel = (n, t = "id") => { if (n) for (const a of n.attributes) if (a.localName === t && isRel(a)) return a.value; return null; };
const r1 = (v) => Math.round(v * 100) / 100;
const css = (o) => Object.entries(o).filter(([, v]) => v != null && v !== "").map(([k, v]) => `${k}:${String(v).replace(/"/g, "'")}`).join(";");
const EMU = 12700; // per point

/** Text of any encoding people really have: UTF-8, UTF-16 with a mark, else Windows-1252. */
export function decode(b) {
  if (b[0] === 0xff && b[1] === 0xfe) return new TextDecoder("utf-16le").decode(b);
  if (b[0] === 0xfe && b[1] === 0xff) return new TextDecoder("utf-16be").decode(b);
  try { return new TextDecoder("utf-8", { fatal: true }).decode(b).replace(/^\ufeff/, ""); } catch { return new TextDecoder("windows-1252").decode(b); }
}

const MIME = { png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", gif: "image/gif", bmp: "image/bmp", webp: "image/webp", svg: "image/svg+xml", avif: "image/avif" };
class Pack {
  static async open(bytes, what, ext) {
    if (bytes[0] === 0xd0 && bytes[1] === 0xcf) throw new UserError(`This is an old ${what} file (before 2007) or it has a password. Open it in ${what}, save it as ${ext} without a password, and try again.`);
    const p = new Pack(); p.urls = []; p.seen = new Map(); p.missing = 0; p.xmls = new Map();
    try { p.z = await (await L.zip()).loadAsync(bytes); } catch { throw new UserError(`This file could not be opened: it is damaged or is not a ${ext} file.`); }
    p.low = new Map(Object.keys(p.z.files).map((n) => [n.toLowerCase(), n]));
    return p;
  }
  file(n) { return n == null ? null : this.z.file(n) || this.z.file(this.low.get(n.toLowerCase()) || "\0"); }
  async text(n) { const f = this.file(n); return f ? decode(await f.async("uint8array")) : null; }
  async xml(n) { if (this.xmls.has(n)) return this.xmls.get(n); const s = await this.text(n), d = s == null ? null : parse(s).documentElement; this.xmls.set(n, d); return d; }
  async rels(n) {
    const i = n.lastIndexOf("/") + 1, d = await this.xml(n.slice(0, i) + "_rels/" + n.slice(i) + ".rels"), m = {};
    for (const r of kids(d, "Relationship")) m[at(r, "Id")] = { type: (at(r, "Type") || "").split("/").pop(), ext: at(r, "TargetMode") === "External", to: at(r, "TargetMode") === "External" ? at(r, "Target") : join(n.slice(0, i), at(r, "Target") || "") };
    return m;
  }
  /** Address of a picture inside the file, or null when browsers cannot show its kind. */
  async pic(n) {
    if (this.seen.has(n)) return this.seen.get(n);
    const f = this.file(n), ty = MIME[(n || "").split(".").pop().toLowerCase()]; let u = null;
    if (f && ty) { u = URL.createObjectURL(new Blob([await f.async("uint8array")], { type: ty })); this.urls.push(u); } else this.missing++;
    this.seen.set(n, u); return u;
  }
  free() { this.urls.forEach((u) => URL.revokeObjectURL(u)); }
}
function join(dir, to) {
  if (to.startsWith("/")) return to.slice(1);
  const p = (dir + to).split("/"), o = [];
  for (const s of p) if (s === "..") o.pop(); else if (s !== "." && s) o.push(s);
  return o.join("/");
}

/* ---------- Colours and fonts shared by Office files ---------- */
const toRgb = (h) => [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
const toHex = (c) => "#" + c.map((v) => Math.round(Math.min(255, Math.max(0, v))).toString(16).padStart(2, "0")).join("");
function hsl([r, g, b]) { r /= 255; g /= 255; b /= 255; const M = Math.max(r, g, b), m = Math.min(r, g, b), l = (M + m) / 2, d = M - m; if (!d) return [0, 0, l]; const s = d / (1 - Math.abs(2 * l - 1)), h = M === r ? ((g - b) / d + 6) % 6 : M === g ? (b - r) / d + 2 : (r - g) / d + 4; return [h * 60, s, l]; }
function unHsl([h, s, l]) { l = Math.min(1, Math.max(0, l)); s = Math.min(1, Math.max(0, s)); const f = (n) => { const k = (n + h / 30) % 12; return (l - s * Math.min(l, 1 - l) * Math.max(-1, Math.min(k - 3, 9 - k, 1))) * 255; }; return [f(0), f(8), f(4)]; }
const lin = (v) => ((v /= 255) <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4), gam = (v) => 255 * (v <= 0.0031308 ? v * 12.92 : 1.055 * v ** (1 / 2.4) - 0.055);
class Theme {
  constructor(d) {
    this.c = {}; const e = kid(d, "themeElements");
    for (const c of kids(kid(e, "clrScheme"))) { const v = c.firstElementChild; this.c[c.localName] = at(v, "lastClr") || at(v, "val") || "000000"; }
    const f = kid(e, "fontScheme"); this.major = at(dig(f, "majorFont", "latin"), "typeface"); this.minor = at(dig(f, "minorFont", "latin"), "typeface");
    this.fmt = kid(e, "fmtScheme");
  }
  font(n) { return !n ? null : /^\+mj/.test(n) ? this.major : /^\+mn/.test(n) ? this.minor : n; }
  /** A DrawingML colour element -> css. */
  color(n, map = {}, ph) {
    if (!n) return null; let c, a = 1; const v = at(n, "val"), t = n.localName;
    if (t === "srgbClr") c = toRgb(v); else if (t === "sysClr") c = toRgb(at(n, "lastClr") || "000000");
    else if (t === "schemeClr") { if (v === "phClr") { if (!ph) return null; c = toRgb(ph.slice(1, 7)); } else { const k = map[v] || { bg1: "lt1", tx1: "dk1", bg2: "lt2", tx2: "dk2" }[v] || v; c = toRgb(this.c[k] || "000000"); } }
    else if (t === "scrgbClr") c = ["r", "g", "b"].map((k) => (parseFloat(at(n, k)) / 1e5) * 255);
    else if (t === "hslClr") c = unHsl([at(n, "hue") / 6e4, at(n, "sat") / 1e5, at(n, "lum") / 1e5]);
    else if (t === "prstClr") { const g = document.createElement("canvas").getContext("2d"); g.fillStyle = v.replace(/^dk/, "dark").replace(/^lt/, "light").replace(/^med/, "medium"); c = toRgb(g.fillStyle.slice(1)); } else return null;
    for (const m of n.children) {
      const x = at(m, "val") / 1e5, k = m.localName;
      if (k === "alpha") a = x; else if (k === "tint") c = c.map((q) => gam(lin(q) * x + 1 - x)); else if (k === "shade") c = c.map((q) => gam(lin(q) * x));
      else if (/^(lum|sat)(Mod|Off)$/.test(k)) { const h = hsl(c), i = k[0] === "l" ? 2 : 1; h[i] = k.endsWith("Mod") ? h[i] * x : h[i] + x; c = unHsl(h); }
    }
    return a < 1 ? `rgba(${c.map(Math.round)},${r1(a)})` : toHex(c);
  }
}
/** Family stack, and how much smaller our stand-in must be set so lines break as in the original. */
const narrow = (f) => (/calibri|carlito|candara|corbel/i.test(f || "") ? 0.92 : 1);
const natural = (f) => (/calibri|carlito|candara|corbel/i.test(f || "") ? 1.32 : 1.15);
const stack = (f) => `'${f.replace(/['"\\;<>]/g, "")}', ${/courier|consol|mono|menlo/i.test(f) ? "monospace" : /times|cambria|georgia|garamond|book|palatino|serif|roman|century|constantia|baskerville|minion|mangal|kokila/i.test(f) && !/sans/i.test(f) ? "serif" : "sans-serif"}`;
const SYMBOL = { "\uf0b7": "•", "\uf0a7": "▪", "\uf0d8": "➢", "\uf0fc": "✓", "\uf076": "❖", "\uf0a8": "◻", "\uf06f": "◦", "\uf0e0": "→", "\uf06e": "■", "\uf02d": "–", "\uf0be": "–" };
const symbols = (s) => s.replace(/[\uf000-\uf0ff]/g, (c) => SYMBOL[c] || "•");
const ROMAN = [[1000, "m"], [900, "cm"], [500, "d"], [400, "cd"], [100, "c"], [90, "xc"], [50, "l"], [40, "xl"], [10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]];
function count(n, f) {
  if (/roman/i.test(f)) { let s = ""; for (const [v, r] of ROMAN) while (n >= v) { s += r; n -= v; } return /^(upper|romanUc)/.test(f) ? s.toUpperCase() : s; }
  if (/letter|alpha/i.test(f)) { const s = String.fromCharCode(97 + ((n - 1) % 26)).repeat(Math.ceil(n / 26)); return /^(upper|alphaUc)/.test(f) ? s.toUpperCase() : s; }
  if (/hindiNumbers/i.test(f)) return String(n).replace(/\d/g, (d) => String.fromCharCode(0x966 + +d));
  return f === "decimalZero" ? String(n).padStart(2, "0") : String(n);
}

/* ---------- Word ---------- */
const off = (n) => /^(0|false|none|off)$/.test(at(n, "val") || "");
const HL = { yellow: "#ff0", green: "#0f0", cyan: "#0ff", magenta: "#f0f", blue: "#00f", red: "#f00", darkBlue: "#000080", darkCyan: "#008080", darkGreen: "#008000", darkMagenta: "#800080", darkRed: "#800000", darkYellow: "#808000", darkGray: "#808080", lightGray: "#c0c0c0", black: "#000", white: "#fff" };
/** -> {sections:[{html, size, margin, header, footer, first}], missing, free()}. cols: a section with columns comes in a div that says so in data-cols, for html2pdf.js */
export async function docx(bytes, { cols } = {}) {
  const z = await Pack.open(bytes, "Word", ".docx");
  let main = "word/document.xml"; const top = await z.rels(""); for (const r of Object.values(top)) if (r.type === "officeDocument") main = r.to;
  const doc = await z.xml(main), body = kid(doc, "body");
  if (!body) throw new UserError("This does not look like a Word document. Save it as .docx and try again.");
  try { const w = new Word(z, main); w.asCols = cols; return await w.read(body); } catch (e) {
    console.warn("Falling back to the plain reader", e);
    const text = all(body, "p").map((p) => `<p>${esc(all(p, "t").map((t) => t.textContent).join(""))}</p>`).join("");
    return { sections: [{ html: text }], missing: z.missing, plain: true, free: () => z.free() };
  }
}
class Word {
  constructor(z, main) { this.z = z; this.main = main; this.dir = main.slice(0, main.lastIndexOf("/") + 1); this.styles = {}; this.nums = {}; this.cnt = {}; this.notes = []; }
  async read(body) {
    const R = (this.rels = await this.z.rels(this.main)), by = (t) => Object.values(R).find((r) => r.type === t)?.to;
    this.theme = new Theme(await this.z.xml(by("theme")));
    const st = await this.z.xml(by("styles") || this.dir + "styles.xml"), dd = kid(st, "docDefaults");
    this.base = { p: this.para(dig(dd, "pPrDefault", "pPr")), r: { "font-size": "10pt", ...this.run(dig(dd, "rPrDefault", "rPr")) } };
    for (const s of kids(st, "style")) { this.styles[at(s, "styleId")] = { n: s, name: at(kid(s, "name"), "val") || "", up: at(kid(s, "basedOn"), "val"), type: at(s, "type") }; if (at(s, "default") === "1" && at(s, "type") === "paragraph") this.normal = at(s, "styleId"); }
    const nm = await this.z.xml(by("numbering")), abs = {};
    const lv = (a) => Object.fromEntries(kids(a, "lvl").map((l) => [at(l, "ilvl"), { fmt: at(kid(l, "numFmt"), "val") || "decimal", text: at(kid(l, "lvlText"), "val") ?? "", start: +(at(kid(l, "start"), "val") ?? 1), p: this.para(kid(l, "pPr")), r: this.run(kid(l, "rPr")), suff: at(kid(l, "suff"), "val") }]));
    for (const a of kids(nm, "abstractNum")) abs[at(a, "abstractNumId")] = { id: at(a, "abstractNumId"), l: lv(a), link: at(kid(a, "numStyleLink"), "val"), style: at(kid(a, "styleLink"), "val") };
    for (const n of kids(nm, "num")) {
      let a = abs[at(kid(n, "abstractNumId"), "val")]; if (a?.link) a = Object.values(abs).find((x) => x.style === a.link) || a; if (!a) continue;
      const l = { ...a.l }; let key = "a" + a.id; for (const o of kids(n, "lvlOverride")) { const i = at(o, "ilvl"), s = at(kid(o, "startOverride"), "val"); Object.assign(l, lv(o)); if (s != null && l[i]) { l[i] = { ...l[i], start: +s }; key = "n" + at(n, "numId"); } }
      this.nums[at(n, "numId")] = { l, key };
    }
    this.foot = { footnote: await this.z.xml(by("footnotes")), endnote: await this.z.xml(by("endnotes")) };
    const sects = all(body, "sectPr").filter((s) => s.parentElement === body || s.parentElement.localName === "pPr"), out = []; let html = "", done = "", lead = null, i = 0; this.enter(sects[0]);
    const head = async (s) => { const was = [this.cs, this.colw, this.wide]; this.cs = null; this.colw = 0; this.wide = this.room(s); const pg = await this.page(s); [this.cs, this.colw, this.wide] = was; return pg; };
    const close = async (s) => {
      const nx = sects[++i], type = at(kid(nx, "type"), "val"), here = JSON.stringify(this.cs), same = nx && this.room(nx) === this.room(s), next = same && this.cs && type === "nextColumn" && here === JSON.stringify(this.columns(nx));
      if (next) { html += COLUMN; await head(s); return; }
      done += this.cs ? `<div data-cols="${esc(JSON.stringify({ ...this.cs, bal: type === "continuous" }))}">${html}</div>` : html; html = ""; const pg = await head(s); this.enter(nx || s);
      if (type === "continuous" && same) { lead ||= pg; return; }
      if (lead) { pg.header.first = lead.header.first; pg.footer.first = lead.footer.first; } out.push({ html: done, ...pg }); done = ""; lead = null; // the first page has the heading of the section it starts with
    };
    for (const n of this.flat(body)) { if (n.localName === "sectPr") continue; const s = dig(n, "pPr", "sectPr"), bare = s && this.asCols && (this.cs || this.columns(sects[i + 1])) && at(kid(sects[i + 1], "type"), "val") === "continuous" && ![...n.children].some((c) => !/^(pPr|bookmark|proofErr)/.test(c.localName)); if (!bare) html += await this.block(n, {}); // the mark of a section alone on its line takes no room there
      if (n.localName === "p" && s) await close(s); }
    if (this.notes.length) html += `<div style="border-top:1px solid #888;width:140pt;margin:14pt 0 4pt"></div>` + this.notes.join("");
    if (html || done || !out.length) await close(sects[i] || null);
    return { sections: out, missing: this.z.missing, free: () => this.z.free() };
  }
  tw(v) { return r1(parseFloat(v) / 20); }
  /** The columns of a section in points, or null for one. */
  columns(s) {
    const c = kid(s, "cols"), l = kids(c, "col"), own = l.length > 1 && /^(0|false|off)$/.test(at(c, "equalWidth") || ""), n = own ? l.length : +at(c, "num") || 1, b = kid(s, "bidi"); if (!this.asCols || n < 2) return null; const sp = this.tw(at(c, "space") ?? 720);
    return { n, space: sp, ...(own && { w: l.map((x) => this.tw(at(x, "w") || 0)), s: l.slice(0, -1).map((x) => this.tw(at(x, "space") || 0)) }), sep: /^(1|true|on)$/.test(at(c, "sep") || ""), rtl: !!b && !off(b) };
  }
  enter(s) { const c = (this.cs = this.columns(s)), W = this.room(s); this.wide = c ? r1(c.w ? Math.max(...c.w) : (W - c.space * (c.n - 1)) / c.n) : W; this.colw = c ? this.wide : 0; }
  room(s) { const g = kid(s, "pgSz"), m = kid(s, "pgMar"), w = g ? +at(g, "w") : 11906; return this.tw(w - (+at(m, "left") || 1440) - (+at(m, "right") || 1440)) || 451; }
  async page(s) {
    const g = kid(s, "pgSz"), m = kid(s, "pgMar"), v = (k, d) => Math.max(0, this.tw(at(m, k) ?? d)), o = { size: g ? [this.tw(at(g, "w")), this.tw(at(g, "h"))] : null, margin: [v("top", 1440), v("right", 1440), v("bottom", 1440), v("left", 1440)].map(Math.abs) };
    const hf = async (k, t) => {
      let f = kids(s, k + "Reference").find((r) => (at(r, "type") || "default") === t), to = f && this.rels[rel(f)]?.to;
      if (!f) return this.lastHF?.[k + t]; const x = to && (await this.z.xml(to)); if (!x) return null;
      const keep = this.rels; this.rels = await this.z.rels(to); let h = ""; for (const n of this.flat(x)) h += await this.block(n, {}); this.rels = keep;
      return ((this.lastHF ||= {})[k + t] = /<img|data-pg|[^\s<>](?=[^<>]*<)/.test(h) ? h : null);
    };
    const first = kid(s, "titlePg") && !off(kid(s, "titlePg"));
    o.header = { all: await hf("header", "default"), first: first ? await hf("header", "first") : undefined, at: v("header", 720) };
    o.footer = { all: await hf("footer", "default"), first: first ? await hf("footer", "first") : undefined, at: v("footer", 720) };
    return o;
  }
  flat(n) { return kids(n).flatMap((c) => (/^(sdt|customXml|smartTag)$/.test(c.localName) ? this.flat(kid(c, "sdtContent") || c) : /^(ins|moveTo)$/.test(c.localName) && c.querySelector("*|p,*|tbl") ? this.flat(c) : [c])); }
  chain(id) { const c = []; for (let s = this.styles[id], k = 0; s && k < 20; s = this.styles[s.up], k++) c.unshift(s); return c; }

  run(p) {
    const o = {}; if (!p) return o;
    for (const n of p.children) {
      const v = at(n, "val"), no = off(n);
      switch (n.localName) {
        case "b": o["font-weight"] = no ? "normal" : "bold"; break;
        case "i": o["font-style"] = no ? "normal" : "italic"; break;
        case "u": o.u = no ? "" : "underline"; break;
        case "strike": case "dstrike": o.s = no ? "" : "line-through"; break;
        case "color": o.color = v && v !== "auto" ? "#" + v : "#000"; break;
        case "sz": o["font-size"] = v / 2 + "pt"; break;
        case "highlight": o["background-color"] = HL[v] || null; break;
        case "shd": { const f = at(n, "fill"); if (f && f !== "auto") o["background-color"] = "#" + f; break; }
        case "vertAlign": o.va = v; break;
        case "caps": o["text-transform"] = no ? "none" : "uppercase"; break;
        case "smallCaps": if (!no) o["text-transform"] = "uppercase"; break;
        case "vanish": o.display = no ? null : "none"; break;
        case "spacing": o["letter-spacing"] = this.tw(v) + "pt"; break;
        case "rFonts": { const t = at(n, "asciiTheme") || at(n, "hAnsiTheme"), f = t ? (/^major/.test(t) ? this.theme.major : this.theme.minor) : at(n, "ascii") || at(n, "hAnsi") || at(n, "cs"); if (f) o.font = f; break; }
      }
    }
    return o;
  }
  runCss(o, up = {}) {
    const f = { ...o }, font = o.font ?? up.font, dec = [o.u ?? up.u, o.s ?? up.s].filter(Boolean).join(" "); delete f.u; delete f.s; delete f.va; delete f.font;
    if (o.font) f["font-family"] = stack(o.font);
    let z = parseFloat(o["font-size"] ?? up["font-size"] ?? 11) * narrow(font); const va = o.va && o.va !== "baseline"; if (va) { z *= 0.65; f["vertical-align"] = o.va === "superscript" ? "super" : "sub"; f["line-height"] = "0"; }
    if (o["font-size"] || o.font || va) f["font-size"] = r1(z) + "pt";
    if (dec && (o.u != null || o.s != null)) f["text-decoration"] = dec;
    for (const k in f) if (!va && f[k] === up[k] && k !== "font-size") delete f[k];
    return css(f);
  }
  bord(n) { if (!n) return null; const v = at(n, "val"); if (/^(nil|none)$/.test(v)) return "0"; const w = Math.max(0.5, (+at(n, "sz") || 4) / 8), c = at(n, "color"); return `${r1(/double/i.test(v) ? Math.max(2.25, w * 3) : w)}pt ${/double/i.test(v) ? "double" : /dot/i.test(v) ? "dotted" : /dash/i.test(v) ? "dashed" : "solid"} ${c && c !== "auto" ? "#" + c : "#000"}`; }
  para(p) {
    const o = {}; if (!p) return o;
    for (const n of p.children) {
      const v = at(n, "val");
      switch (n.localName) {
        case "jc": o["text-align"] = { both: "justify", distribute: "justify", center: "center", right: "right", end: "right", left: "left", start: "left" }[v] || "left"; break;
        case "spacing": { const b = at(n, "before"), a = at(n, "after"), l = at(n, "line"), r = at(n, "lineRule"); if (b != null) o["margin-top"] = this.tw(b) + "pt"; if (a != null) o["margin-bottom"] = this.tw(a) + "pt"; if (/^(1|true)$/.test(at(n, "beforeAutospacing") || "")) o["margin-top"] = "14pt"; if (/^(1|true)$/.test(at(n, "afterAutospacing") || "")) o["margin-bottom"] = "14pt"; if (l != null) o.line = !r || r === "auto" ? l / 240 : r === "exact" ? this.tw(l) + "pt" : { min: this.tw(l) }; break; }
        case "ind": { const l = at(n, "left") ?? at(n, "start"), r = at(n, "right") ?? at(n, "end"), f = at(n, "firstLine"), h = at(n, "hanging"); if (l != null) o["margin-left"] = this.tw(l) + "pt"; if (r != null) o["margin-right"] = this.tw(r) + "pt"; if (h != null) o["text-indent"] = -this.tw(h) + "pt"; else if (f != null) o["text-indent"] = this.tw(f) + "pt"; break; }
        case "shd": { const f = at(n, "fill"); if (f && f !== "auto") o["background-color"] = "#" + f; break; }
        case "pBdr": for (const s of n.children) if (/^(top|bottom|left|right)$/.test(s.localName)) { o["border-" + s.localName] = this.bord(s); o["padding-" + s.localName] = (at(s, "space") || 1) + "pt"; } break;
        case "keepNext": o.keep = !off(n); break;
        case "keepLines": if (!off(n)) o["break-inside"] = "avoid"; break;
        case "pageBreakBefore": if (!off(n)) o["break-before"] = "page"; break;
        case "contextualSpacing": o.tight = !off(n); break;
        case "bidi": if (!off(n)) o.direction = "rtl"; break;
        case "outlineLvl": o.level = +v; break;
        case "numPr": { const i = at(kid(n, "ilvl"), "val"), d = at(kid(n, "numId"), "val"); if (i != null) o.il = +i; if (d != null) o.num = d; break; }
        case "tabs": o.tabs = [...(o.tabs || []), ...kids(n, "tab").map((t) => ({ v: at(t, "val"), at: this.tw(at(t, "pos")), lead: at(t, "leader") }))]; break;
      }
    }
    return o;
  }
  async block(n, cx) {
    if (n.localName === "p") return this.p(n, cx);
    if (n.localName === "tbl") return this.table(n, cx);
    if (n.localName === "AlternateContent") { let h = ""; for (const c of this.flat(kid(n, "Choice") || kid(n, "Fallback"))) h += await this.block(c, cx); return h; }
    return "";
  }
  async p(n, cx) {
    const pr = kid(n, "pPr"), id = at(kid(pr, "pStyle"), "val") || this.normal, ch = this.chain(id), own = this.para(pr);
    let P = { ...this.base.p, ...cx.p }, R = { ...this.base.r, ...cx.r };
    for (const s of ch) { P = { ...P, ...this.para(kid(s.n, "pPr")) }; R = { ...R, ...this.run(kid(s.n, "rPr")) }; }
    let num = "", lvl = null; const nid = own.num ?? P.num, il = own.il ?? P.il ?? 0, set = nid && nid !== "0" && this.nums[nid];
    if (set && set.l[il]) {
      lvl = set.l[il]; const c = (this.cnt[set.key] ||= []); c.length = Math.max(c.length, il + 1);
      for (let k = 0; k <= il; k++) if (c[k] == null) c[k] = (set.l[k]?.start ?? 1) - (k === il ? 1 : 0);
      c[il]++; c.length = il + 1;
      const t = lvl.fmt === "bullet" ? symbols(lvl.text) : lvl.fmt === "none" ? "" : lvl.text.replace(/%(\d)/g, (m, d) => count(c[d - 1] ?? 1, set.l[d - 1]?.fmt || "decimal"));
      P = { ...P, ...lvl.p }; const hang = -parseFloat({ ...P, ...own }["text-indent"] || 0);
      const lr = { ...R, ...this.run(kid(pr, "rPr")), ...lvl.r }; if (lvl.fmt === "bullet") delete lr.font;
      if (t) num = `<span style="display:inline-block;text-indent:0;white-space:pre;${hang > 0 ? `min-width:${hang}pt;` : ""}${this.runCss({ ...lr, u: "" }, {})}">${esc(t)}${hang > 0 && lvl.suff !== "nothing" ? "" : " "}</span>`;
    }
    P = { ...P, ...own };
    const C = { R, P, fld: [] }; let h = await this.inline(n, C);
    const line = P.line ?? 1, sz = parseFloat(R["font-size"]), lh = typeof line === "number" ? r1(line * natural(R.font)) : line.min ? r1(Math.max(natural(R.font), line.min / (sz * narrow(R.font)))) : line;
    const o = { margin: "0", ...P, "line-height": lh, position: "relative", "white-space": "pre-wrap", "tab-size": "36pt" }; for (const k of ["keep", "tight", "level", "il", "num", "tabs", "line"]) delete o[k];
    if (P.tight) { const nb = (d) => { const s = n[d]; return s?.localName === "p" && (at(dig(s, "pPr", "pStyle"), "val") || this.normal) === id; }; if (nb("previousElementSibling")) o["margin-top"] = "0"; if (nb("nextElementSibling")) o["margin-bottom"] = "0"; }
    const rt = P.tabs?.filter((t) => /^(right|end)$/.test(t.v)).pop(), ct = P.tabs?.some((t) => t.v === "center"), cut = h.split(TAB);
    if (rt && cut.length === 2 && !/<div/.test(h)) h = `<span style="display:flex;justify-content:space-between;text-indent:0;gap:6pt"><span>${cut[0]}</span>${rt.lead && rt.lead !== "none" ? `<span style="flex:1;border-bottom:1px dotted #555;margin-bottom:.3em"></span>` : ""}<span style="white-space:nowrap">${cut[1]}</span></span>`;
    else if (rt && ct && cut.length === 3) h = `<span style="display:flex;text-indent:0">${cut.map((c, i) => `<span style="flex:1;text-align:${["left", "center", "right"][i]}">${c}</span>`).join("")}</span>`;
    else h = cut.join("\t");
    if (!h && !num) h = "<br>";
    const m = /^heading (\d)/i.exec(ch[ch.length - 1]?.name || ""), tag = m && +m[1] <= 6 ? "h" + m[1] : "p", blockish = /<(div|table)/.test(h);
    return `<${blockish ? "div" : tag}${P.keep ? " data-keep" : ""} style="font-weight:normal;${css(o)};${this.runCss(R, {})}">${num}${h}</${blockish ? "div" : tag}>`;
  }
  async inline(n, C) {
    let h = "";
    for (const c of n.children) switch (c.localName) {
      case "r": h += await this.r(c, C); break;
      case "ins": case "moveTo": case "smartTag": case "customXml": case "dir": case "bdo": h += await this.inline(c, C); break;
      case "sdt": h += await this.inline(kid(c, "sdtContent") || c, C); break;
      case "fldSimple": h += this.field(at(c, "instr") || "") ?? (await this.inline(c, C)); break;
      case "hyperlink": { const r = this.rels[rel(c)], a = at(c, "anchor"), t = await this.inline(c, C), u = r?.ext ? r.to + (a ? "#" + a : "") : a ? "#" + a : null; h += u && t && !/<(div|p)\b/.test(t) && !t.includes(TAB) ? `<a href="${esc(u)}" style="color:inherit;text-decoration:none">${t}</a>` : t; break; }
      case "bookmarkStart": { const b = at(c, "name"); if (b && b !== "_GoBack") h += `<a id="${esc(b)}"></a>`; break; }
      case "oMath": case "oMathPara": h += `<i>${esc(all(c, "t").map((t) => t.textContent).join(""))}</i>`; break;
    }
    return h;
  }
  field(s) { return /^\s*PAGE\b/i.test(s) ? `<span data-pg="1">0</span>` : /^\s*(NUMPAGES|SECTIONPAGES)\b/i.test(s) ? `<span data-pg="2">0</span>` : null; }
  async r(n, C) {
    const pr = kid(n, "rPr"); let R = {}; const sid = at(kid(pr, "rStyle"), "val"); for (const s of this.chain(sid)) R = { ...R, ...this.run(kid(s.n, "rPr")) };
    R = { ...R, ...this.run(pr) }; let h = "", plain = "";
    const hidden = () => C.fld.some((f) => !f.sep || f.val != null);
    for (const c of n.children) switch (c.localName) {
      case "fldChar": { const t = at(c, "fldCharType"), f = C.fld[C.fld.length - 1]; if (t === "begin") C.fld.push({ s: "" }); else if (t === "separate" && f) { f.sep = true; f.val = this.field(f.s); if (f.val) h += f.val; } else if (t === "end") { const x = C.fld.pop(); if (x && !x.sep) h += this.field(x.s) || ""; } break; }
      case "instrText": if (C.fld.length) C.fld[C.fld.length - 1].s += c.textContent; break;
      case "t": if (!hidden()) h += esc(symbols(c.textContent)); break;
      case "tab": if (!hidden()) h += TAB; break;
      case "br": case "cr": { const t = at(c, "type"); h += t === "page" ? `<span style="display:block;break-after:page;height:0"></span>` : t === "column" ? (!this.asCols ? "" : this.cs ? COLUMN : `<span style="display:block;break-after:page;height:0"></span>`) : "<br>"; break; }
      case "noBreakHyphen": h += "\u2011"; break;
      case "softHyphen": h += "\u00ad"; break;
      case "sym": h += symbols(String.fromCharCode(parseInt(at(c, "char"), 16) | (parseInt(at(c, "char"), 16) < 256 ? 0xf000 : 0))); break;
      case "drawing": h += await this.drawing(c, C); break;
      case "AlternateContent": h += (await this.r2(kid(c, "Choice"), C)) || (await this.r2(kid(c, "Fallback"), C)); break;
      case "pict": case "object": h += await this.pict(c, C); break;
      case "footnoteReference": case "endnoteReference": h += await this.note(c, c.localName.slice(0, -9)); break;
    }
    if (!h) return "";
    const s = this.runCss(R, C.R); return s && h.replace(/<[^>]*>/g, "").length + (h.includes("data-pg") ? 1 : 0) ? `<span style="${s}">${h}</span>` : h;
  }
  async r2(n, C) { let h = ""; for (const c of kids(n)) h += c.localName === "drawing" ? await this.drawing(c, C) : c.localName === "pict" ? await this.pict(c, C) : ""; return h; }
  async note(c, kind) {
    const id = at(c, "id"), f = kids(this.foot[kind], kind).find((x) => at(x, "id") === id); if (!f) return "";
    const i = this.notes.length + 1; this.notes.push(""); let h = ""; for (const b of this.flat(f)) h += await this.block(b, {});
    this.notes[i - 1] = `<div style="display:flex;gap:4pt;font-size:9pt"><span id="fn${i}">${i}.</span><div>${h}</div></div>`;
    return `<a href="#fn${i}" style="color:inherit;text-decoration:none;vertical-align:super;font-size:.65em;line-height:0">${i}</a>`;
  }
  place(d, w, h, inner) {
    const a = kid(d, "anchor"); if (!a) return inner(`width:${r1(w)}pt;height:${r1(h)}pt;vertical-align:bottom;`);
    const wrapN = [...a.children].find((c) => /^wrap/.test(c.localName))?.localName || "wrapNone", H = kid(a, "positionH"), V = kid(a, "positionV"), al = kid(H, "align")?.textContent, x = (+kid(H, "posOffset")?.textContent || 0) / EMU, y = (+kid(V, "posOffset")?.textContent || 0) / EMU, fromPage = at(H, "relativeFrom") === "page", X = fromPage ? x - 72 : x, W = this.wide;
    const S = `width:${r1(w)}pt;height:${r1(h)}pt;max-width:none;`;
    if (/Square|Tight|Through/.test(wrapN) && w < W * 0.85) { const right = al ? al === "right" || al === "outside" : X + w / 2 > W / 2; return inner(S + `float:${right ? "right" : "left"};margin:0 ${right ? "0" : "9pt"} 6pt ${right ? "9pt" : r1(Math.max(0, X)) + "pt"};`); }
    let left = al === "center" ? (W - w) / 2 : al === "right" ? W - w : al === "left" ? 0 : X; if (this.colw) left = Math.max(0, Math.min(left, W - w));
    if (/TopAndBottom|Square|Tight|Through/.test(wrapN)) return inner(S + `display:block;margin:4pt 0 4pt ${r1(Math.max(0, left))}pt;`);
    const near = /^(paragraph|line)$/.test(at(V, "relativeFrom"));
    return inner(S + `position:absolute;left:${r1(left)}pt;top:${r1(near ? y : 0)}pt;${/^(1|true)$/.test(at(a, "behindDoc")) ? "z-index:-1;" : ""}`);
  }
  async drawing(d, C) {
    const box = d.firstElementChild, ex = kid(box, "extent"); let w = at(ex, "cx") / EMU, h = at(ex, "cy") / EMU; if (!w && !h) return ""; if (this.colw && w > this.colw) { h *= this.colw / w; w = this.colw; } // held to the column
    const blip = all(d, "blip")[0], tx = all(d, "txbxContent");
    if (blip && !tx.length) {
      const u = await this.z.pic(this.rels[rel(blip, "embed")]?.to), sr = all(d, "srcRect")[0]; if (!u) return "";
      const c = ["l", "t", "r", "b"].map((k) => (+at(sr, k) || 0) / 1e5);
      if (c.some(Boolean) && c[0] + c[2] < 1 && c[1] + c[3] < 1) return this.place(d, w, h, (s) => `<span style="display:inline-block;overflow:hidden;${/position:abs/.test(s) ? "" : "position:relative;"}${s}"><img src="${u}" style="position:absolute;max-width:none;width:${r1(w / (1 - c[0] - c[2]))}pt;height:${r1(h / (1 - c[1] - c[3]))}pt;left:${r1((-c[0] * w) / (1 - c[0] - c[2]))}pt;top:${r1((-c[1] * h) / (1 - c[1] - c[3]))}pt"></span>`);
      return this.place(d, w, h, (s) => `<img src="${u}" style="${s}">`);
    }
    const sps = all(d, "wsp"); if (!sps.length) { this.z.missing++; return ""; }
    let H = ""; const one = async (sp, st) => {
      const pr = kid(sp, "spPr"), f = kid(pr, "solidFill"), ln = kid(pr, "ln"), lf = dig(ln, "solidFill"), t = all(sp, "txbxContent")[0]; let q = ""; for (const b of this.flat(t)) q += await this.block(b, {});
      const g = at(kid(pr, "prstGeom"), "prst"), ins = kid(sp, "bodyPr"), I = (k, v) => r1((at(ins, k) ?? v) / EMU);
      return `<div style="box-sizing:border-box;display:inline-block;text-align:left;text-indent:0;white-space:normal;padding:${I("tIns", 45720)}pt ${I("rIns", 91440)}pt ${I("bIns", 45720)}pt ${I("lIns", 91440)}pt;${f ? `background:${this.theme.color(f.firstElementChild)};` : ""}${lf ? `border:${r1(Math.max(0.5, (at(ln, "w") || 9525) / EMU))}pt solid ${this.theme.color(lf.firstElementChild)};` : ""}${g === "ellipse" ? "border-radius:50%;" : g === "roundRect" ? "border-radius:8pt;" : ""}${st}">${q}</div>`;
    };
    if (sps.length === 1) return this.placeAsync(d, w, h, (s) => one(sps[0], s.replace(/;height:/, t0(sps[0]) ? ";min-height:" : ";height:")));
    const g = dig(all(d, "wgp")[0], "grpSpPr", "xfrm"), o = kid(g, "chOff"), e = kid(g, "chExt"), kx = w / (at(e, "cx") || 1), ky = h / (at(e, "cy") || 1);
    for (const sp of sps) { const x = dig(sp, "spPr", "xfrm"); H += await one(sp, `position:absolute;left:${r1((at(kid(x, "off"), "x") - at(o, "x")) * kx)}pt;top:${r1((at(kid(x, "off"), "y") - at(o, "y")) * ky)}pt;width:${r1(at(kid(x, "ext"), "cx") * kx)}pt;height:${r1(at(kid(x, "ext"), "cy") * ky)}pt;`); }
    return this.place(d, w, h, (s) => `<div style="display:inline-block;${/position:abs/.test(s) ? "" : "position:relative;"}${s}">${H}</div>`);
  }
  async placeAsync(d, w, h, f) { let s; this.place(d, w, h, (x) => ((s = x), "")); return f(s); }
  async pict(c, C) {
    const im = all(c, "imagedata")[0], tx = all(c, "txbxContent")[0], sh = all(c, "shape")[0] || c.firstElementChild, st = at(sh, "style") || "", num = (k) => { const m = new RegExp(`(?:^|;)\\s*${k}:\\s*([\\d.]+)(pt|in|px)?`).exec(st); return m ? m[1] * (m[2] === "in" ? 72 : m[2] === "px" ? 0.75 : 1) : null; };
    if (im) { const u = await this.z.pic(this.rels[rel(im)]?.to), w = num("width"), h = num("height"); return u ? `<img src="${u}" style="${w ? `width:${w}pt;` : ""}${h ? `height:${h}pt` : ""}">` : ""; }
    if (tx) { let q = ""; for (const b of this.flat(tx)) q += await this.block(b, {}); return `<div style="display:inline-block;text-indent:0;border:.5pt solid #000;padding:3pt 6pt;${num("width") ? `width:${num("width")}pt` : ""}">${q}</div>`; }
    return "";
  }
  async table(n, cx) {
    const tp = kid(n, "tblPr"), ch = this.chain(at(kid(tp, "tblStyle"), "val")), look = kid(tp, "tblLook"), hex = parseInt(at(look, "val") || "04A0", 16), flag = (k, b) => (at(look, k) != null ? /^(1|true)$/.test(at(look, k)) : !!(hex & b));
    const prs = [...ch.map((s) => kid(s.n, "tblPr")), tp].filter(Boolean), B = {}, M = { top: 0, left: 5.4, bottom: 0, right: 5.4 }, cond = {}; let base = { p: { ...cx.p }, r: { ...cx.r } }, cellShd = null;
    for (const p of prs) { for (const b of kids(kid(p, "tblBorders"))) B[{ start: "left", end: "right" }[b.localName] || b.localName] = this.bord(b); for (const m of kids(kid(p, "tblCellMar"))) M[{ start: "left", end: "right" }[m.localName] || m.localName] = this.tw(at(m, "w")); }
    for (const s of ch) { base.p = { ...base.p, ...this.para(kid(s.n, "pPr")) }; base.r = { ...base.r, ...this.run(kid(s.n, "rPr")) }; const f = at(dig(s.n, "tcPr", "shd"), "fill"); if (f && f !== "auto") cellShd = "#" + f; for (const c of kids(s.n, "tblStylePr")) (cond[at(c, "type")] ||= []).push(c); }
    const rows = this.flat(n).filter((r) => r.localName === "tr"), grid = kids(kid(n, "tblGrid"), "gridCol").map((g) => this.tw(at(g, "w")) || 0), bandH = Math.max(1, +at(prs.map((p) => kid(p, "tblStyleRowBandSize")).filter(Boolean).pop(), "val") || 1);
    const cells = rows.map((r) => { let x = +(at(dig(r, "trPr", "gridBefore"), "val") || 0); const row = []; if (x) row.push({ gap: true, x: 0, span: x }); for (const t of this.flat(r).filter((c) => c.localName === "tc")) { const p = kid(t, "tcPr"), span = +(at(kid(p, "gridSpan"), "val") || 1), vm = kid(p, "vMerge"); row.push({ t, p, x, span, cont: vm && at(vm, "val") !== "restart", rows: 1 }); x += span; } return row; });
    cells.forEach((row, i) => row.forEach((c) => { if (c.cont) for (let k = i - 1; k >= 0; k--) { const u = cells[k].find((q) => q.x === c.x); if (!u) break; if (!u.cont) { u.rows++; c.skip = true; break; } } }));
    const cols = Math.max(1, ...cells.map((r) => r.reduce((a, c) => Math.max(a, c.x + c.span), 0)));
    if (grid.length < cols || !grid.some(Boolean)) { const w = this.wide / cols; for (let i = 0; i < cols; i++) grid[i] = grid[i] || w; }
    const total = grid.reduce((a, b) => a + b, 0), wn = kid(tp, "tblW"), pct = at(wn, "type") === "pct", W = pct ? `${Math.min(100, (parseFloat(at(wn, "w")) || 5000) / (/%/.test(at(wn, "w")) ? 1 : 50))}%` : r1(total) + "pt", jc = at(kid(tp, "jc"), "val"), ind = this.tw(at(kid(tp, "tblInd"), "w") || 0);
    const hn = rows.findIndex((r) => { const q = dig(r, "trPr", "tblHeader"); return !q || off(q); }); let head = "", body = "", inHead = hn < 0 || !cells.slice(0, hn).some((row, i) => row.some((c) => !c.gap && i + c.rows > hn)); // a joined cell cannot run from the repeated rows into the rest
    for (let i = 0; i < rows.length; i++) {
      const tr = kid(rows[i], "trPr"), hh = kid(tr, "trHeight"), isHead = kid(tr, "tblHeader") && !off(kid(tr, "tblHeader")), fr = flag("firstRow", 0x20), row = []; let tds = "";
      for (const c of cells[i]) {
        if (c.gap) { tds += `<td colspan="${c.span}" style="border:0"></td>`; continue; } if (c.skip) continue;
        const types = ["wholeTable"]; const bi = i - (fr ? 1 : 0); if (!flag("noHBand", 0x200) && bi >= 0) types.push(Math.floor(bi / bandH) % 2 ? "band2Horz" : "band1Horz"); if (flag("lastColumn", 0x100) && c.x + c.span === cols) types.push("lastCol"); if (flag("firstColumn", 0x80) && c.x === 0) types.push("firstCol"); if (flag("lastRow", 0x40) && i === rows.length - 1) types.push("lastRow"); if (fr && i === 0) types.push("firstRow");
        const S = {}, s = { top: i ? B.insideH : B.top, bottom: i + c.rows >= rows.length ? B.bottom : B.insideH, left: c.x ? B.insideV : B.left, right: c.x + c.span >= cols ? B.right : B.insideV }; let bg = cellShd, P = { ...base.p }, R = { ...base.r }, va = null; const mar = { ...M };
        const add = (p, whole) => { for (const b of kids(kid(p, "tcBorders"))) { const k = { start: "left", end: "right" }[b.localName] || b.localName; if (/^(top|left|bottom|right)$/.test(k)) s[k] = this.bord(b); else if (whole && k === "insideH") { if (i) s.top = this.bord(b); } else if (whole && k === "insideV" && c.x) s.left = this.bord(b); } const f = at(kid(p, "shd"), "fill"); if (f) bg = f === "auto" ? (whole ? bg : null) : "#" + f; for (const m of kids(kid(p, "tcMar"))) mar[{ start: "left", end: "right" }[m.localName] || m.localName] = this.tw(at(m, "w")); va = at(kid(p, "vAlign"), "val") || va; };
        for (const t of types) for (const q of cond[t] || []) { add(kid(q, "tcPr"), true); P = { ...P, ...this.para(kid(q, "pPr")) }; R = { ...R, ...this.run(kid(q, "rPr")) }; }
        add(c.p, false); for (const k in s) S["border-" + k] = s[k] || "0";
        const keep = this.wide; this.wide = grid.slice(c.x, c.x + c.span).reduce((a, b) => a + b, 0) - mar.left - mar.right; let h = ""; const bl = this.flat(c.t).filter((q) => q.localName !== "tcPr"); for (const b of bl) h += await this.block(b, { p: P, r: R }); this.wide = keep;
        const dir = at(kid(c.p, "textDirection"), "val");
        tds += `<td${c.span > 1 ? ` colspan="${c.span}"` : ""}${c.rows > 1 ? ` rowspan="${c.rows}"` : ""} style="${css({ ...S, background: bg, padding: `${mar.top}pt ${mar.right}pt ${mar.bottom}pt ${mar.left}pt`, "vertical-align": { center: "middle", bottom: "bottom" }[va] || "top" })}">${dir && /^(btLr|tbRl)/.test(dir) ? h : h}</td>`;
      }
      const t = `<tr style="${hh ? `height:${this.tw(at(hh, "val"))}pt` : ""}">${tds}</tr>`; if (!isHead) inHead = false; if (inHead) head += t; else body += t;
    }
    if (!body) { body = head; head = ""; }
    return `<table style="border-collapse:collapse;table-layout:fixed;width:${W};max-width:100%;margin:0 ${jc === "center" ? "auto" : "0"} 0 ${jc === "center" || jc === "right" ? "auto" : r1(ind - (ind ? 0 : Math.min(5.4, M.left))) + "pt"}"><colgroup>${grid.slice(0, cols).map((g) => `<col style="width:${r1((g / total) * 100)}%">`).join("")}</colgroup>${head && `<thead>${head}</thead>`}<tbody>${body}</tbody></table>`;
  }
}
const COLUMN = `<span data-cb style="display:block;height:0"></span>`, TAB = "\u0001", t0 = (sp) => all(sp, "txbxContent").length > 0;

/* ---------- Excel ---------- */
const BUILTIN = { 1: "0", 2: "0.00", 3: "#,##0", 4: "#,##0.00", 9: "0%", 10: "0.00%", 11: "0.00E+00", 12: "# ?/?", 13: "# ??/??", 14: "\u0002", 15: "d-mmm-yy", 16: "d-mmm", 17: "mmm-yy", 18: "h:mm AM/PM", 19: "h:mm:ss AM/PM", 20: "h:mm", 21: "h:mm:ss", 22: "\u0002 h:mm", 37: "#,##0;(#,##0)", 38: "#,##0;[Red](#,##0)", 39: "#,##0.00;(#,##0.00)", 40: "#,##0.00;[Red](#,##0.00)", 41: '#,##0;-#,##0;"-"', 42: '#,##0;-#,##0;"-"', 43: '#,##0.00;-#,##0.00;"-"', 44: '#,##0.00;-#,##0.00;"-"', 45: "mm:ss", 46: "[h]:mm:ss", 47: "mm:ss.0", 48: "##0.0E+0", 49: "@" };
const MON = "January February March April May June July August September October November December".split(" "), DAY = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split(" ");
const general = (v) => { const a = Math.abs(v); if (v && (a >= 1e11 || a < 1e-9)) return v.toExponential(5).replace(/\.?0+e/, "e").replace(/e([+-])(\d)$/, "E$10$2").replace("e", "E"); return String(+v.toPrecision(11)); };
/** A cell number in its Excel format -> {t, color}. */
export function formatNumber(v, code, d1904 = false) {
  if (!code || /^general$/i.test(code)) return { t: general(v) };
  const secs = code.match(/(?:"[^"]*"|\\.|\[[^\]]*\]|[^;"\\[])+|(?<=;)(?=;|$)/g) || [code], cond = secs.map((s) => /\[(<=|>=|<>|<|>|=)(-?[\d.]+)\]/.exec(s));
  let i, sign = "";
  if (cond.some(Boolean)) { i = secs.findIndex((s, k) => { const c = cond[k]; if (!c) return true; const n = +c[2]; return { "<": v < n, ">": v > n, "<=": v <= n, ">=": v >= n, "=": v === n, "<>": v !== n }[c[1]]; }); if (i < 0) i = secs.length - 1; if (v < 0) sign = "-"; }
  else if (v < 0 && secs.length > 1) i = 1; else { i = v === 0 && secs.length > 2 ? 2 : 0; if (v < 0) sign = "-"; }
  const s = secs[i] ?? "", color = /\[(red|blue|green|black|magenta|cyan|yellow|white)\]/i.exec(s)?.[1].toLowerCase();
  const tk = []; for (const m of s.matchAll(/"([^"]*)"|\\(.)|_.|\*.|\[\$([^\]-]*)[^\]]*\]|\[(h+|m+|s+)\]|\[[^\]]*\]|(\u0002)|general|(am\/pm|a\/p)|(y+|m+|d+|h+|s+(?:\.0+)?)|(E[+-])|([#0?])|(\.)|(,)|(%)|(\/)|(@)|([\s\S])/gi)) {
    if (m[1] != null) tk.push({ l: m[1] }); else if (m[2] != null) tk.push({ l: m[2] }); else if (m[0][0] === "_") tk.push({ l: " " }); else if (m[0][0] === "*") continue; else if (m[3] != null) tk.push({ l: m[3] });
    else if (m[4]) tk.push({ el: m[4].toLowerCase() }); else if (m[0][0] === "[") continue; else if (m[5]) tk.push({ loc: 1 }); else if (/^general$/i.test(m[0])) tk.push({ l: general(Math.abs(v)) }); else if (m[6]) tk.push({ ap: 1 }); else if (m[7]) tk.push({ d: m[7].toLowerCase() }); else if (m[8]) tk.push({ e: m[8] }); else if (m[9]) tk.push({ p: m[9] }); else if (m[10]) tk.push({ dot: 1 }); else if (m[11]) tk.push({ comma: 1 }); else if (m[12]) tk.push({ pc: 1 }); else if (m[13]) tk.push({ sl: 1 }); else if (m[14]) tk.push({ l: general(v) }); else tk.push({ l: m[15] });
  }
  if (tk.some((t) => t.d || t.loc || t.el || t.ap)) {
    const frac = tk.some((t) => /\./.test(t.d || "")), ms = Math.round((v + (d1904 ? 1462 : v < 60 ? 1 : 0)) * 86400 * (frac ? 1000 : 1)) * (frac ? 1 : 1000), D = new Date(Date.UTC(1899, 11, 30) + ms), h = D.getUTCHours(), ap = tk.some((t) => t.ap), p = (n, w) => String(n).padStart(w, "0");
    if (v < 0) return { t: "#######", color };
    return { color, t: tk.map((t, k) => {
      if (t.l != null) return t.l; if (t.ap) return h < 12 ? "AM" : "PM"; if (t.loc) return D.toLocaleDateString(undefined, { timeZone: "UTC", day: "2-digit", month: "2-digit", year: "numeric" }); if (t.sl) return "/"; if (t.comma) return ","; if (t.dot) return "."; if (t.p) return t.p === "?" ? "" : t.p; if (t.pc) return "%";
      if (t.el) return p(Math.floor((v * { h: 24, m: 1440, s: 86400 }[t.el[0]]) + 1e-7), t.el.length);
      const f = t.d || "", n = f.length;
      switch (f[0]) {
        case "y": return n > 2 ? D.getUTCFullYear() : p(D.getUTCFullYear() % 100, 2);
        case "d": return n === 1 ? D.getUTCDate() : n === 2 ? p(D.getUTCDate(), 2) : n === 3 ? DAY[D.getUTCDay()].slice(0, 3) : DAY[D.getUTCDay()];
        case "h": return p(ap ? h % 12 || 12 : h, n); case "s": { const [, b] = f.split("."); return p(D.getUTCSeconds(), Math.min(2, f.split(".")[0].length)) + (b ? "." + p(D.getUTCMilliseconds(), 3).slice(0, b.length) : ""); }
        case "m": { const near = (q) => { for (let j = k + q; tk[j]; j += q) if (tk[j].d || tk[j].el) return (tk[j].d || tk[j].el)[0]; }; if (n < 3 && (near(-1) === "h" || near(1) === "s")) return p(D.getUTCMinutes(), n); const m = D.getUTCMonth(); return n === 1 ? m + 1 : n === 2 ? p(m + 1, 2) : n === 3 ? MON[m].slice(0, 3) : n === 5 ? MON[m][0] : MON[m]; }
      } return "";
    }).join("") };
  }
  if (!tk.some((t) => t.p)) return { t: sign + tk.map((t) => t.l ?? (t.pc ? "%" : t.dot ? "." : t.comma ? "," : t.sl ? "/" : "")).join(""), color };
  let x = Math.abs(v); const sl = tk.findIndex((t) => t.sl);
  if (sl > 0 && tk[sl - 1].p) { // fraction
    const w = Math.floor(x), f = x - w, max = 10 ** Math.max(1, tk.slice(sl).filter((t) => t.p).length) - 1; let bn = 0, bd = 1, be = f; for (let d = 1; d <= max; d++) { const n = Math.round(f * d), e = Math.abs(f - n / d); if (e < be - 1e-12) { be = e; bn = n; bd = d; } }
    const up = bn === bd && bn > 0; return { t: sign + (up ? w + 1 : (w || !bn ? w : "") + (bn ? `${w ? " " : ""}${bn}/${bd}` : "")), color };
  }
  x *= 100 ** tk.filter((t) => t.pc).length;
  const dot = tk.findIndex((t) => t.dot), ei = tk.findIndex((t) => t.e), intEnd = dot >= 0 ? dot : ei >= 0 ? ei : tk.length, lastP = tk.findLastIndex((t, k) => t.p && k < intEnd), firstP = tk.findIndex((t) => t.p);
  let group = false; tk.forEach((t, k) => { if (t.comma && k < intEnd) { if (k > lastP) x /= 1000; else if (k > firstP && firstP >= 0) group = true; } if (t.comma && dot >= 0 && k > dot) x /= 1000; });
  const dec = dot >= 0 ? tk.slice(dot, ei >= 0 ? ei : undefined).filter((t) => t.p) : []; let exp = 0;
  if (ei >= 0 && x) { const ip = Math.max(1, tk.slice(0, intEnd).filter((t) => t.p).length); exp = Math.floor(Math.log10(x)); exp = ip > 1 ? Math.floor(exp / ip) * ip : exp; x /= 10 ** exp; }
  const [I, F = ""] = (x < 1e21 ? (x >= 1e-6 && x * 10 ** dec.length < 1e15 ? +(Math.round(+(+(+x).toPrecision(15) + "e" + dec.length)) + "e-" + dec.length) : +(+x).toPrecision(15)).toFixed(dec.length) : String(x)).split("."); let digits = I === "0" ? [] : [...I], fd = [...F]; if (!digits.length && !fd.some((c) => c !== "0")) sign = sign && v && dec.length + 1 ? "" : sign;
  for (let k = dec.length - 1; k >= 0 && dec[k].p !== "0" && fd[k] === "0"; k--) fd[k] = dec[k].p === "?" ? " " : "";
  const slots = tk.filter((t, k) => t.p && k < intEnd).length, o = []; let left = slots, n = 0;
  for (let k = intEnd - 1; k >= 0; k--) {
    const t = tk[k]; if (t.p) { left--; const put = (c) => { if (group && n && n % 3 === 0 && /\d/.test(c)) o.unshift(","); o.unshift(c); n++; }; const c = digits.pop(); if (c != null) put(c); else if (t.p === "0") put("0"); if (!left) while (digits.length) put(digits.pop()); }
    else if (t.comma) continue; else if (t.l != null) { if (k > firstP && !digits.length && !tk.slice(0, k).some((q) => q.p === "0")) continue; o.unshift(t.l); } else if (t.pc) o.unshift("%"); else if (t.sl) o.unshift("/");
  }
  let j = 0; for (let k = intEnd; k < tk.length; k++) { const t = tk[k]; if (ei >= 0 && k > ei && t.p) { if (!tk.slice(ei + 1, k).some((q) => q.p)) o.push(String(Math.abs(exp)).padStart(tk.slice(ei).filter((q) => q.p).length, "0")); } else if (t.dot) o.push("."); else if (t.p) o.push(fd[j++] ?? ""); else if (t.e) o.push("E" + (exp < 0 ? "-" : t.e[1] === "+" ? "+" : "")); else if (t.pc) o.push("%"); else if (t.l != null) o.push(t.l); }
  return { t: sign + o.join("").replace(/\.(?=\s*$)/, dec.length ? "" : "."), color };
}
const cellAt = (r) => { const m = /^\$?([A-Z]+)\$?(\d+)$/i.exec(r || ""); if (!m) return [0, 0]; let c = 0; for (const x of m[1].toUpperCase()) c = c * 26 + x.charCodeAt(0) - 64; return [+m[2] - 1, c - 1]; };
const XORDER = ["lt1", "dk1", "lt2", "dk2", "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "hlink", "folHlink"];
const INDEXED = "000000 FFFFFF FF0000 00FF00 0000FF FFFF00 FF00FF 00FFFF 000000 FFFFFF FF0000 00FF00 0000FF FFFF00 FF00FF 00FFFF 800000 008000 000080 808000 800080 008080 C0C0C0 808080 9999FF 993366 FFFFCC CCFFFF 660066 FF8080 0066CC CCCCFF 000080 FF00FF FFFF00 00FFFF 800080 800000 008080 0000FF 00CCFF CCFFFF CCFFCC FFFF99 99CCFF FF99CC CC99FF FFCC99 3366FF 33CCCC 99CC00 FFCC00 FF9900 FF6600 666699 969696 003366 339966 003300 333300 993300 993366 333399 333333".split(" ");
/** -> {sheets:[{name, hidden, cols, width, landscape, html(o)}], missing, free()} */
export async function xlsx(bytes) {
  const z = await Pack.open(bytes, "Excel", ".xlsx"), top = Object.values(await z.rels("")).find((r) => r.type === "officeDocument")?.to || "xl/workbook.xml", wb = await z.xml(top);
  if (!kid(wb, "sheets")) throw new UserError(/\.bin$/.test(top) ? "This is a binary .xlsb workbook. Save it as .xlsx and try again." : "This does not look like an Excel workbook. Save it as .xlsx and try again.");
  const R = await z.rels(top), by = (t) => Object.values(R).find((r) => r.type === t)?.to, th = new Theme(await z.xml(by("theme"))), d1904 = /^(1|true)$/.test(at(kid(wb, "workbookPr"), "date1904") || "");
  const col = (n) => { if (!n) return null; let h = at(n, "rgb"), t = at(n, "theme"), i = at(n, "indexed"); h = h ? h.slice(-6) : t != null ? th.c[XORDER[t]] : i != null ? INDEXED[i] : null; if (!h) return null; const k = +at(n, "tint") || 0; if (k) { const q = hsl(toRgb(h)); q[2] = k < 0 ? q[2] * (1 + k) : q[2] * (1 - k) + k; return toHex(unHsl(q)); } return "#" + h; };
  const st = await z.xml(by("styles")), fmts = { ...BUILTIN }; for (const f of kids(kid(st, "numFmts"))) fmts[at(f, "numFmtId")] = at(f, "formatCode");
  const on = (n) => n && !/^(0|false|none)$/.test(at(n, "val") ?? "1");
  const font = (f) => { const o = {}; if (on(kid(f, "b"))) o["font-weight"] = "bold"; if (on(kid(f, "i"))) o["font-style"] = "italic"; const d = [on(kid(f, "u")) && "underline", on(kid(f, "strike")) && "line-through"].filter(Boolean).join(" "); if (d) o["text-decoration"] = d; const c = col(kid(f, "color")); if (c && c !== "#000000") o.color = c; const n = at(kid(f, "name") || kid(f, "rFont"), "val"), s = at(kid(f, "sz"), "val"); if (n) o["font-family"] = stack(n); if (s) o["font-size"] = r1(s * narrow(n)) + "pt"; const v = at(kid(f, "vertAlign"), "val"); if (v === "superscript" || v === "subscript") o["vertical-align"] = v === "superscript" ? "super" : "sub"; return o; };
  const fonts = kids(kid(st, "fonts"), "font").map(font), fills = kids(kid(st, "fills"), "fill").map((f) => { const p = kid(f, "patternFill"), t = at(p, "patternType"), g = kid(f, "gradientFill"); return g ? col(dig(g, "stop", "color")) : !t || t === "none" ? null : t === "solid" ? col(kid(p, "fgColor")) || "#fff" : t === "gray125" ? null : "#ddd"; });
  const borders = kids(kid(st, "borders"), "border").map((b) => { const o = {}; for (const s of ["left", "right", "top", "bottom"]) { const n = kid(b, s) || kid(b, { left: "start", right: "end" }[s]), t = at(n, "style"); if (t && t !== "none") o["border-" + s] = `${/thick/.test(t) ? 2.5 : /medium/.test(t) ? 1.8 : t === "double" ? 3 : 1}px ${t === "double" ? "double" : /dash/i.test(t) ? "dashed" : /dot/i.test(t) ? "dotted" : "solid"} ${col(kid(n, "color")) || "#000"}`; } return o; });
  const xfs = kids(kid(st, "cellXfs"), "xf").map((x) => {
    const a = kid(x, "alignment"), o = { ...fonts[at(x, "fontId") || 0], ...borders[at(x, "borderId") || 0] }, f = fills[at(x, "fillId") || 0]; if (f) o.background = f;
    const h = at(a, "horizontal"), v = at(a, "vertical"), rot = +at(a, "textRotation") || 0; if (h && h !== "general") o["text-align"] = { centerContinuous: "center", fill: "left", distributed: "justify" }[h] || h; o["vertical-align"] = v === "center" ? "middle" : v === "top" ? "top" : v === "justify" || v === "distributed" ? "middle" : "bottom";
    const wrap = /^(1|true)$/.test(at(a, "wrapText") || ""); if (wrap) { o["white-space"] = "pre-wrap"; o["overflow-wrap"] = "anywhere"; } if (at(a, "indent")) o["padding-" + (h === "right" ? "right" : "left")] = 3 + at(a, "indent") * 9 + "px";
    return { css: o, fmt: fmts[at(x, "numFmtId") || 0], wrap, look: !!(f || Object.keys(borders[at(x, "borderId") || 0] || {}).length), center: h === "centerContinuous", rot, align: h };
  });
  const rich = (n) => { const rs = kids(n, "r"); return rs.length ? rs.map((r) => { const s = css(font(kid(r, "rPr"))), t = esc(kid(r, "t")?.textContent || ""); return s ? `<span style="${s}">${t}</span>` : t; }).join("") : esc(kid(n, "t")?.textContent || ""); };
  const ss = kids(await z.xml(by("sharedStrings")), "si").map(rich), sheets = [];
  for (const sn of kids(kid(wb, "sheets"), "sheet")) { const r = R[rel(sn)]; if (r?.type === "worksheet") sheets.push({ name: at(sn, "name"), hidden: /hidden/i.test(at(sn, "state") || ""), path: r.to }); else if (r) z.missing++; }
  if (!sheets.length) throw new UserError("This workbook has no sheets with cells.");
  const base = { font: fonts[0] || {} };
  let dry = 0; for (const s of sheets) await sheet(s);
  return { sheets, dry, missing: z.missing, free: () => z.free() };

  async function sheet(S) {
    const d = await z.xml(S.path), turned = /^(1|true)$/.test(at(kid(kid(d, "sheetViews"), "sheetView"), "rightToLeft") || ""), fp = kid(d, "sheetFormatPr"), defW = +at(fp, "defaultColWidth") || (+at(fp, "baseColWidth") || 8) + 0.71 + 0.43, defH = +at(fp, "defaultRowHeight") || 15, W = [], hid = new Set(), rows = [], sr = await z.rels(S.path), links = {}; let mr = -1, mc = -1, lr = -1, lc = -1;
    for (const c of kids(kid(d, "cols"), "col")) for (let i = at(c, "min") - 1; i < Math.min(+at(c, "max"), 2000); i++) { if (at(c, "width")) W[i] = +at(c, "width"); if (/^(1|true)$/.test(at(c, "hidden") || "") || at(c, "width") === "0") hid.add(i); }
    for (const h of kids(kid(d, "hyperlinks"), "hyperlink")) { const u = sr[rel(h)]?.to; if (u) links[at(h, "ref")] = u; }
    const merges = kids(kid(d, "mergeCells"), "mergeCell").map((m) => { const [a, b = a] = at(m, "ref").split(":"); return [...cellAt(a), ...cellAt(b)]; });
    const merged = new Set(merges.map((q) => q[0] + "," + q[1]));
    let ri = -1;
    for (const r of kids(kid(d, "sheetData"), "row")) {
      ri = at(r, "r") ? at(r, "r") - 1 : ri + 1; const row = { i: ri, h: +at(r, "ht") || null, custom: at(r, "customHeight"), hide: /^(1|true)$/.test(at(r, "hidden") || ""), c: [] }; let ci = -1;
      for (const c of r.children) {
        ci = at(c, "r") ? cellAt(at(c, "r"))[1] : ci + 1; const t = at(c, "t"), v = kid(c, "v")?.textContent, x = xfs[at(c, "s") || 0] || { css: {} }, o = { s: +at(c, "s") || 0, x };
        if (t === "s") { o.h = ss[v] ?? ""; o.txt = true; } else if (t === "inlineStr") { o.h = rich(kid(c, "is")); o.txt = true; } else if (t === "b") { o.h = v === "1" ? "TRUE" : "FALSE"; o.mid = true; } else if (t === "e") { o.h = esc(v || ""); o.mid = true; } else if (t === "str") { o.h = esc(v || ""); o.txt = true; } else if (t === "d") { o.h = esc((v || "").replace("T", " ")); o.txt = true; }
        else if (v != null && v !== "") { const f = formatNumber(+v, x.fmt, d1904); o.h = esc(f.t); o.num = true; o.color = f.color; if (!merged.has(ri + "," + ci)) { const need = (f.t.length * 0.54 * (parseFloat(x.css["font-size"]) || 11)) / 0.75 / 7 + 1; if (need > (W[ci] ?? defW)) W[ci] = need; } }
        if (o.h && links[at(c, "r")]) o.h = `<a href="${esc(links[at(c, "r")])}" style="color:inherit;text-decoration:inherit">${o.h}</a>`;
        if (o.h) { mr = Math.max(mr, ri); mc = Math.max(mc, ci); } else if (x.look) { lr = Math.max(lr, ri); lc = Math.max(lc, ci); }
        if (o.h || x.look) row.c[ci] = o; if ((v == null || v === "") && t !== "str" && kid(c, "f") && !S.hidden) dry++;
      }
      rows[ri] = row;
    }
    const pics = []; for (const r of Object.values(sr)) if (r.type === "drawing") {
      const dr = await z.xml(r.to), rr = await z.rels(r.to);
      for (const a of kids(dr)) { const b = all(a, "blip")[0], f = kid(a, "from"), t = kid(a, "to"), e = kid(a, "ext"); if (!b) { if (all(a, "graphicFrame").length) z.missing++; continue; } const u = await z.pic(rr[rel(b, "embed")]?.to), g = (n) => n && ["col", "colOff", "row", "rowOff"].map((k) => +kid(n, k)?.textContent || 0); if (u && f) { pics.push({ u, f: g(f), t: g(t), w: at(e, "cx") / 9525, h: at(e, "cy") / 9525 }); mr = Math.max(mr, t ? g(t)[2] : g(f)[2] + Math.ceil(at(e, "cy") / 9525 / 20)); mc = Math.max(mc, t ? g(t)[0] : g(f)[0]); } }
    }
    if (mr >= 0) { mr = Math.max(mr, Math.min(lr, mr + 60)); mc = Math.max(mc, Math.min(lc, mc + 10)); }
    for (const m of merges) if (m[0] <= mr && m[1] <= mc) { mr = Math.max(mr, Math.min(m[2], mr + 50)); mc = Math.max(mc, Math.min(m[3], mc + 20)); }
    if (mc > 16383 || mr > 199999 || (mr + 1) * (mc + 1) > 2e6) throw new UserError("This sheet has something very far down or far to the right, so it is too large for a browser. Delete the empty-looking rows and columns in Excel, save, and try again.");
    const cols = []; for (let i = 0; i <= mc; i++) if (!hid.has(i)) cols.push(i);
    const px = (i) => Math.max(4, Math.round((W[i] ?? defW) * 7)); S.empty = mr < 0; S.cols = cols; S.width = cols.reduce((a, i) => a + px(i), 0); const ps = kid(d, "pageSetup"); S.landscape = at(ps, "orientation") === "landscape";
    /** o: {grid, repeat, wrap, max: widest a block of columns may be, in px}. Returns one html per block. */
    S.html = (o = {}) => {
      const parts = []; let cur = [], w = 0; for (const c of cols) { if (o.max && cur.length && w + px(c) > o.max) { parts.push(cur); cur = []; w = 0; } cur.push(c); w += px(c); } if (cur.length) parts.push(cur);
      return parts.map((cs) => {
        const used = new Set([0]), at0 = new Map(cs.map((c, i) => [c, i])), cover = new Set(), start = new Map(), hr = (r) => rows[r]?.hide;
        for (const [r1a, c1, r2, c2] of merges) { const v = cs.filter((c) => c >= c1 && c <= c2); if (!v.length || r1a > mr) continue; let r = r1a; while (hr(r) && r < r2) r++; let n = 0; for (let q = r; q <= Math.min(r2, mr); q++) if (!hr(q)) n++; start.set(r + "," + v[0], { cs: v.length, rs: n, from: [r1a, c1], to: [r2, c2] }); for (let q = r1a; q <= r2 && q <= mr; q++) for (const c of v) if (q !== r || c !== v[0]) cover.add(q + "," + c); }
        const line = (i) => {
          const row = rows[i]; let h = "";
          cs.forEach((c, k) => {
            const key = i + "," + c; if (cover.has(key)) return; const m = start.get(key), x = m ? rows[m.from[0]]?.c[m.from[1]] : row?.c[c]; if (!x) { h += m ? `<td colspan="${m.cs}" rowspan="${m.rs}"></td>` : "<td></td>"; return; } used.add(x.s);
            const s = []; if (m && m.to) { const e = rows[m.to[0]]?.c[m.to[1]]?.x.css; for (const b of ["right", "bottom"]) if (e?.["border-" + b]) s.push(`border-${b}:${e["border-" + b]}`); }
            if (!x.x.align || x.x.align === "general") { if (x.num) s.push("text-align:right"); else if (x.mid) s.push("text-align:center"); } if (x.color) s.push("color:" + x.color);
            if (x.txt && !x.x.wrap) { if (o.wrap) s.push("white-space:pre-wrap;overflow-wrap:anywhere"); else if (m || (k + 1 < cs.length && row?.c[cs[k + 1]]?.h)) s.push("overflow:hidden"); }
            const rot = x.x.rot === 90 || x.x.rot === 180 || x.x.rot === 255; h += `<td class="x${x.s}"${m ? ` colspan="${m.cs}" rowspan="${m.rs}"` : ""}${s.length ? ` style="${s.join(";")}"` : ""}>${rot && x.h ? `<div style="writing-mode:vertical-rl;margin:auto">${x.h}</div>` : x.h || ""}</td>`;
          });
          return `<tr style="height:${r1(row?.h || defH)}pt">${h}</tr>`;
        };
        let head = "", body = ""; const vis = []; for (let i = 0; i <= mr; i++) if (!hr(i)) vis.push(i); let first = vis.find((i) => rows[i]?.c.some((q) => q?.h)); for (let k = 0; k < merges.length; k++) { const m = merges[k]; if (m[0] <= first && m[2] > first) { first = m[2] - first > 8 || m[2] >= mr ? -1 : m[2]; k = -1; } } /* a joined cell cannot run from the repeated rows into the rest */
        for (const i of vis) { const t = line(i); if (o.repeat && i <= first) head += t; else body += t; }
        const X = (c, f) => cs.filter((q) => q < c).reduce((a, q) => a + px(q), 0) + f / 9525, Y = (r, f) => vis.filter((q) => q < r).reduce((a, q) => a + (rows[q]?.h || defH) / 0.75, 0) + f / 9525;
        const im = pics.filter((p) => at0.has(p.f[0])).map((p) => { const x = X(p.f[0], p.f[1]), y = Y(p.f[2], p.f[3]), w = p.t ? X(p.t[0], p.t[1]) - x : p.w, h = p.t ? Y(p.t[2], p.t[3]) - y : p.h; return `<img src="${p.u}" style="position:absolute;max-width:none;${turned ? "right" : "left"}:${r1(x)}px;top:${r1(y)}px;width:${r1(w)}px;height:${r1(h)}px">`; }).join("");
        const width = cs.reduce((a, c) => a + px(c), 0), sheetCss = `table{border-collapse:collapse;table-layout:fixed;width:${width}px}td{${css({ ...base.font, "white-space": "pre", padding: "0 3px", "line-height": 1.15 })};${turned ? "unicode-bidi:plaintext;" : ""}${o.grid ? "border:1px solid #c4c4c4" : ""}}` + [...used].map((s) => `td.x${s}{${css(xfs[s]?.css || {})}}`).join("");
        return { width, html: `<style>${sheetCss}</style><div${turned ? ' dir="rtl"' : ""} style="position:relative;width:${width}px${turned ? ";margin-left:auto" : ""}"><table><colgroup>${cs.map((c) => `<col style="width:${px(c)}px">`).join("")}</colgroup>${head && `<thead>${head}</thead>`}<tbody>${body}</tbody></table>${im}</div>` };
      });
    };
  }
}

/* ---------- CSV ---------- */
export function csvRows(text, delim) {
  if (!delim) {
    const m = /^sep=(.)\r?\n/i.exec(text); if (m) { delim = m[1]; text = text.slice(m[0].length); }
    else { const lines = text.slice(0, 20000).replace(/"(?:[^"]|"")*"/g, "q").split(/\r?\n/).filter(Boolean).slice(0, 30); let best = -1; for (const d of [",", ";", "\t", "|"]) { const n = lines.map((l) => l.split(d).length - 1), lo = Math.min(...n), hi = Math.max(...n), sc = lo > 0 ? lo * 10 + (lo === hi ? 100 : 0) : hi > 0 ? 0.5 + n.filter(Boolean).length / lines.length : 0; if (sc > best) { best = sc; delim = d; } } }
  }
  const rows = []; let row = [], i = 0, n = text.length;
  while (i < n) {
    let v = "";
    if (text[i] === '"') { i++; for (;;) { const j = text.indexOf('"', i); if (j < 0) { v += text.slice(i); i = n; break; } v += text.slice(i, j); i = j + 1; if (text[i] === '"') { v += '"'; i++; } else break; } }
    let j = i; while (j < n && text[j] !== delim && text[j] !== "\n" && text[j] !== "\r") j++; v += text.slice(i, j); i = j; row.push(v);
    if (text[i] === delim) { i++; if (i >= n) row.push(""); else continue; }
    if (text[i] === "\r") i++; if (text[i] === "\n") i++;
    rows.push(row); row = [];
  }
  if (row.length) rows.push(row);
  while (rows.length && rows[rows.length - 1].every((c) => !c.trim())) rows.pop();
  return rows;
}
export const isNumber = (s) => /^\s*[-+(]?\s*(?:₹|Rs\.?|INR|[$€£¥])?\s*[-+]?\d[\d,]*(?:\.\d+)?\s*(?:%|[$€£¥])?\)?\s*$|^\s*[-+(]?\s*[€£$]?\s*[-+]?\d{1,3}(?:[.\u00a0\u202f ]\d{3})*,\d+\s*(?:%|[€£$])?\)?\s*$/.test(s);

/* ---------- PowerPoint ---------- */
/** Where text may go inside shapes that are not boxes: top right bottom left. */
const SAFE = { triangle: "50% 25% 0 25%", rtTriangle: "50% 40% 8% 8%", ellipse: "14.6%", diamond: "25%", flowChartDecision: "25%", star5: "38% 30% 23% 30%", chevron: "0 25%", hexagon: "10%", donut: "14.6%", downArrow: "0 25%", upArrow: "0 25%" };
/** -> {size:[w,h], slides:[html], missing, free()} */
export async function pptx(bytes, { hidden = false } = {}) {
  const z = await Pack.open(bytes, "PowerPoint", ".pptx"), main = Object.values(await z.rels("")).find((r) => r.type === "officeDocument")?.to || "ppt/presentation.xml", pr = await z.xml(main), sz = kid(pr, "sldSz");
  if (!sz) throw new UserError("This does not look like a PowerPoint file. Save it as .pptx and try again.");
  const R = await z.rels(main), W = at(sz, "cx") / EMU, H = at(sz, "cy") / EMU, slides = [], defs = kid(pr, "defaultTextStyle");
  const pt = (v) => r1(v / EMU) + "pt", themes = new Map();
  for (const s of kids(kid(pr, "sldIdLst"), "sldId")) {
    const p = R[rel(s)]?.to, sl = await z.xml(p); if (!sl || (at(sl, "show") === "0" && !hidden)) continue;
    const sR = await z.rels(p), lp = Object.values(sR).find((r) => r.type === "slideLayout")?.to, lay = await z.xml(lp), lR = lp ? await z.rels(lp) : {}, mp = Object.values(lR).find((r) => r.type === "slideMaster")?.to, mas = await z.xml(mp), mR = mp ? await z.rels(mp) : {}, tp = Object.values(mR).find((r) => r.type === "theme")?.to;
    if (!themes.has(tp)) themes.set(tp, new Theme(await z.xml(tp)));
    const T = themes.get(tp), map = {}; for (const m of [kid(mas, "clrMap"), dig(sl, "clrMapOvr", "overrideClrMapping")]) if (m) for (const a of m.attributes) map[a.localName] = a.value;
    const C = { T, map, lay, mas, n: +(at(pr, "firstSlideNum") ?? 1) + kids(kid(pr, "sldIdLst"), "sldId").indexOf(s) }; let bg = "background:#fff;";
    for (const [d, rr] of [[sl, sR], [lay, lR], [mas, mR]]) { const b = dig(d, "cSld", "bg"); if (!b) continue; const q = kid(b, "bgPr"), f = kid(b, "bgRef"); if (q) bg = (await fill(q, C, rr)) || bg; else if (f) { const ph = T.color(f.firstElementChild, map), i = at(f, "idx") - 1001, fs = kids(kid(T.fmt, "bgFillStyleLst"))[i]; bg = (fs && (await fillOf(fs, { ...C, ph }, await z.rels(tp)))) || (ph ? `background:${ph};` : bg); } break; }
    let h = "", show = at(sl, "showMasterSp") !== "0";
    if (show && at(lay, "showMasterSp") !== "0" && mas) h += await tree(dig(mas, "cSld", "spTree"), { ...C, rels: mR, deco: true });
    if (show && lay) h += await tree(dig(lay, "cSld", "spTree"), { ...C, rels: lR, deco: true });
    h += await tree(dig(sl, "cSld", "spTree"), { ...C, rels: sR });
    slides.push(`<div class="slide" style="${bg}">${h}</div>`);
  }
  if (!slides.length) throw new UserError("There are no slides to show in this file.");
  const page = `.slide{position:relative;width:${W}pt;height:${H}pt;overflow:hidden;break-before:page;break-inside:avoid;font-size:18pt}.slide div{box-sizing:border-box}.slide p{margin:0}.slide table{border-collapse:collapse;table-layout:fixed}`;
  return { size: [W, H], css: page, slides, missing: z.missing, free: () => z.free() };

  async function fillOf(f, C, rels) {
    const t = f?.localName; if (t === "noFill") return ""; if (t === "solidFill") { const c = C.T.color(f.firstElementChild, C.map, C.ph); return c ? `background:${c};` : ""; }
    if (t === "gradFill") { const g = kids(kid(f, "gsLst"), "gs").map((s) => [at(s, "pos") / 1000, C.T.color(s.firstElementChild, C.map, C.ph)]).filter((s) => s[1]).sort((a, b) => a[0] - b[0]); if (!g.length) return ""; const st = g.map(([p, c]) => `${c} ${r1(p)}%`).join(","); return kid(f, "path") ? `background:radial-gradient(${st});` : `background:linear-gradient(${r1((at(kid(f, "lin"), "ang") || 0) / 6e4 + 90)}deg,${st});`; }
    if (t === "blipFill") { const u = await z.pic(rels[rel(kid(f, "blip"), "embed")]?.to); return u ? `background:url("${u}") center/${kid(f, "tile") ? "auto" : "100% 100%"};`.replace(/"/g, "'") : ""; }
    if (t === "pattFill") { const c = C.T.color(kid(f, "bgClr")?.firstElementChild, C.map); return c ? `background:${c};` : ""; }
    return null;
  }
  async function fill(pr, C, rels) { const f = kids(pr).find((c) => /Fill$/.test(c.localName)); return f ? fillOf(f, C, rels) : null; }
  function phOf(sp) { return dig(kids(sp).find((c) => /^nv/.test(c.localName)), "nvPr", "ph"); }
  function inherit(sp, C) {
    const ph = phOf(sp); if (!ph) return []; const ty = at(ph, "type") || "body", ix = at(ph, "idx"), same = (a, b) => a === b || (/^(ctrT|t)itle$/.test(a) && /^(ctrT|t)itle$/.test(b)) || (/^(body|subTitle|obj)$/.test(a) && b === "body"), find = (d, byIdx) => { const a = all(dig(d, "cSld", "spTree"), "ph"); const h = (byIdx && ix != null && a.find((q) => at(q, "idx") === ix)) || a.find((q) => same(ty, at(q, "type") || "body")); return h?.parentElement.parentElement.parentElement; };
    return [find(C.lay, true), find(C.mas, false)].filter((x) => x && x !== sp);
  }
  async function tree(t, C, grp) {
    let h = ""; for (let n of kids(t)) {
      if (n.localName === "AlternateContent") { const c = kid(n, "Choice"), f = kid(n, "Fallback"); for (const q of [c, f]) { const inner = await tree(q, C, grp); if (inner) { h += inner; break; } } continue; }
      if (C.deco && phOf(n)) continue; if (at(dig(kids(n).find((c) => /^nv/.test(c.localName)), "cNvPr"), "hidden") === "1") continue;
      if (n.localName === "grpSp") { const x = dig(n, "grpSpPr", "xfrm"), o = kid(x, "off"), e = kid(x, "ext"), co = kid(x, "chOff"), ce = kid(x, "chExt"); if (!x) { h += await tree(n, C); continue; } const w = +at(e, "cx"), hh = +at(e, "cy"), kx = +at(ce, "cx") ? w / at(ce, "cx") : 1, ky = +at(ce, "cy") ? hh / at(ce, "cy") : 1, m = box({ x: +at(o, "x"), y: +at(o, "y"), w, h: hh, rot: +at(x, "rot") || 0, fh: at(x, "flipH") === "1", fv: at(x, "flipV") === "1" }, grp); h += `<div style="${m}">${await tree(n, { ...C, grpFill: kid(n, "grpSpPr") }, { ox: +at(co, "x"), oy: +at(co, "y"), kx, ky })}</div>`; continue; }
      if (/^(sp|pic|cxnSp|graphicFrame)$/.test(n.localName)) h += await shape(n, C, grp);
    } return h;
  }
  function box(b, g) { let { x, y, w, h } = b; if (g) { x = (x - g.ox) * g.kx; y = (y - g.oy) * g.ky; w *= g.kx; h *= g.ky; } b.W = w; b.H = h; const t = [b.rot && `rotate(${r1(b.rot / 6e4)}deg)`, b.fh && "scaleX(-1)", b.fv && "scaleY(-1)"].filter(Boolean).join(" "); return `position:absolute;left:${pt(x)};top:${pt(y)};width:${pt(w)};height:${pt(h)};${t ? `transform:${t};` : ""}`; }
  async function shape(n, C, g) {
    const up = inherit(n, C), pr = kid(n, "spPr"), chain = [n, ...up], x = n.localName === "graphicFrame" ? kid(n, "xfrm") : chain.map((s) => dig(s, "spPr", "xfrm")).find(Boolean); if (!x) return "";
    const o = kid(x, "off"), e = kid(x, "ext"), b = { x: +at(o, "x"), y: +at(o, "y"), w: +at(e, "cx"), h: +at(e, "cy"), rot: +at(x, "rot") || 0, fh: at(x, "flipH") === "1", fv: at(x, "flipV") === "1" }, pos = box(b, g);
    if (n.localName === "graphicFrame") { const t = all(n, "tbl")[0]; if (t) return table(t, C, pos); C.miss = true; z.missing++; return ""; }
    const st = kid(n, "style"), geo = kids(pr).find((c) => /Geom$/.test(c.localName)) || up.map((s) => kids(kid(s, "spPr")).find((c) => /Geom$/.test(c.localName))).find(Boolean), kind = at(geo, "prst") || (geo?.localName === "custGeom" ? "custom" : "rect");
    let line = null; { const ln = chain.map((s) => dig(s, "spPr", "ln")).find(Boolean), ref = kid(st, "lnRef"), c0 = +at(ref, "idx") ? C.T.color(ref.firstElementChild, C.map) : null, f = kid(ln, "solidFill"), c = kid(ln, "noFill") ? null : f ? C.T.color(f.firstElementChild, C.map) : c0, d = at(kid(ln, "prstDash"), "val"); if (c) line = { c, w: Math.max(0.5, (at(ln, "w") || 9525) / EMU), d: d && d !== "solid" ? (/dot/i.test(d) && !/dash/i.test(d) ? "dotted" : "dashed") : "solid", head: at(kid(ln, "headEnd"), "type"), tail: at(kid(ln, "tailEnd"), "type") }; }
    if (n.localName === "cxnSp" || /^(line|straightConnector1)$/.test(kind)) return line ? svg(b, pos, `<line x1="0" y1="0" x2="${pt(b.W).slice(0, -2)}" y2="${pt(b.H).slice(0, -2)}"/>`, "none", line, true) : "";
    if (n.localName === "pic") {
      const bf = kid(n, "blipFill"), u = await z.pic(C.rels[rel(kid(bf, "blip"), "embed")]?.to), c = ["l", "t", "r", "b"].map((k) => (+at(kid(bf, "srcRect"), k) || 0) / 1e5); if (!u) return "";
      const fw = b.W / (1 - c[0] - c[2]), fh = b.H / (1 - c[1] - c[3]), rd = kind === "ellipse" ? "border-radius:50%;" : /^round/.test(kind) ? `border-radius:${pt(Math.min(b.W, b.H) * 0.1667)};` : "", bd = line ? `outline:0;border:${r1(line.w)}pt ${line.d} ${line.c};` : "";
      return c.some(Boolean) ? `<div style="${pos}overflow:hidden;${bd}"><img src="${u}" style="position:absolute;max-width:none;left:${pt(-c[0] * fw)};top:${pt(-c[1] * fh)};width:${pt(fw)};height:${pt(fh)}"></div>` : `<img src="${u}" style="box-sizing:border-box;max-width:none;${pos}${rd}${bd}">`;
    }
    let bg = null; for (const s of chain) { bg = kids(kid(s, "spPr")).some((c) => c.localName === "grpFill") ? await fill(C.grpFill, C, C.rels) : await fill(kid(s, "spPr"), C, C.rels); if (bg != null) break; }
    if (bg == null) { const f = kid(st, "fillRef"); bg = +at(f, "idx") ? `background:${C.T.color(f.firstElementChild, C.map)};` : ""; }
    const av = +(/val (-?\d+)/.exec(at(dig(geo, "avLst", "gd"), "fmla") || "")?.[1] ?? NaN), m = Math.min(b.W, b.H); let round = "", art = "";
    if (kind === "ellipse") round = "border-radius:50%;"; else if (/^(roundRect|flowChartAlternateProcess|wedgeRoundRectCallout)$/.test(kind)) round = `border-radius:${pt((m * (kind === "roundRect" && av === av ? av : 16667)) / 1e5)};`; else if (/^(flowChartTerminator)$/.test(kind)) round = `border-radius:${pt(m / 2)};`; else if (/^(round2SameRect)$/.test(kind)) round = `border-radius:${pt(m * 0.1667)} ${pt(m * 0.1667)} 0 0;`;
    else if (!/^(rect|flowChartProcess|textBox|bracketPair|foldedCorner|plaque|bevel|frame)$/.test(kind)) { const d = path(kind, geo, b, av); if (d) { const c = /background:([^;]*)/.exec(bg)?.[1]; art = svg(b, "position:absolute;left:0;top:0;width:100%;height:100%;", `<path d="${d}"/>`, c && !/gradient|url/.test(c) ? c : c ? /(#[0-9a-f]{6}|rgba?\([^)]*\))/i.exec(c)?.[1] || "none" : "none", line); bg = ""; line = null; } }
    b.kind = kind; const tx = kid(n, "txBody"), text = tx ? await body(tx, n, up, C, b) : ""; if (!text && !bg && !line && !art) return "";
    const bd = line ? `border:${r1(line.w)}pt ${line.d} ${line.c};` : "";
    return `<div style="${pos}${bg}${round}${bd}">${art}${text}</div>`;
  }
  function svg(b, pos, inner, f, line, ln) {
    const w = r1(b.W / EMU), h = r1(b.H / EMU), p = line ? line.w * (line.tail || line.head ? 5 : 1) + 1 : 0, id = "m" + Math.random().toString(36).slice(2, 7), mk = (e) => e && e !== "none";
    const defs = line && (mk(line.head) || mk(line.tail)) ? `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="${line.c}" stroke="none"/></marker></defs>` : "";
    const s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${-p} ${-p} ${r1(w + 2 * p)} ${r1(h + 2 * p)}" style="position:absolute;left:${-p}pt;top:${-p}pt;width:${r1(w + 2 * p)}pt;height:${r1(h + 2 * p)}pt;max-width:none">${defs}<g fill="${f}" ${line ? `stroke="${line.c}" stroke-width="${r1(line.w)}"${line.d !== "solid" ? ` stroke-dasharray="${line.d === "dotted" ? `${line.w} ${line.w * 2}` : `${line.w * 4} ${line.w * 3}`}"` : ""}${defs && mk(line.head) ? ` marker-start="url(#${id})"` : ""}${defs && mk(line.tail) ? ` marker-end="url(#${id})"` : ""}` : ""}>${inner}</g></svg>`;
    return `<div style="${pos}">${s}</div>`;
  }
  function path(k, geo, b, av) {
    const w = b.W / EMU, h = b.H / EMU, m = Math.min(w, h), poly = (...p) => p.map(([x, y], i) => `${i ? "L" : "M"}${r1(x * w)} ${r1(y * h)}`).join("") + "Z", a = (d) => (av === av ? av : d) / 1e5, ax = (d) => (a(d) * m) / w;
    if (k === "custom") {
      let d = ""; for (const p of kids(kid(geo, "pathLst"), "path")) { const kx = w / (+at(p, "w") || b.w), ky = h / (+at(p, "h") || b.h), P = (c) => [...all(c, "pt")].map((q) => `${r1(at(q, "x") * kx)} ${r1(at(q, "y") * ky)}`).join(" "); let last = [0, 0];
        for (const c of p.children) { const t = c.localName, s = P(c); if (/NaN/.test(s)) return null; if (t === "close") d += "Z"; else if (t === "arcTo") { const R = ["wR", "hR", "stAng", "swAng"].map((q) => +at(c, q)); if (R.some((q) => q !== q)) return null; const rx = R[0] * kx, ry = R[1] * ky, s0 = (R[2] / 6e4) * (Math.PI / 180), sw = (R[3] / 6e4) * (Math.PI / 180), ex = last[0] - rx * Math.cos(s0) + rx * Math.cos(s0 + sw), ey = last[1] - ry * Math.sin(s0) + ry * Math.sin(s0 + sw); d += `A${r1(rx)} ${r1(ry)} 0 ${Math.abs(sw) > Math.PI ? 1 : 0} ${sw > 0 ? 1 : 0} ${r1(ex)} ${r1(ey)}`; last = [ex, ey]; continue; } else d += { moveTo: "M", lnTo: "L", cubicBezTo: "C", quadBezTo: "Q" }[t] + s; const q = s.split(" ").map(Number); if (q.length > 1) last = q.slice(-2); } }
      return d;
    }
    switch (k) {
      case "triangle": case "flowChartExtract": { const t = av === av ? av / 1e5 : 0.5; return poly([t, 0], [1, 1], [0, 1]); } case "rtTriangle": return poly([0, 0], [1, 1], [0, 1]); case "diamond": case "flowChartDecision": return poly([0.5, 0], [1, 0.5], [0.5, 1], [0, 0.5]);
      case "parallelogram": case "flowChartInputOutput": { const t = Math.min(1, ax(25000)); return poly([t, 0], [1, 0], [1 - t, 1], [0, 1]); } case "trapezoid": { const t = Math.min(0.5, ax(25000)); return poly([t, 0], [1 - t, 0], [1, 1], [0, 1]); }
      case "hexagon": case "flowChartPreparation": { const t = Math.min(0.5, ax(25000)); return poly([t, 0], [1 - t, 0], [1, 0.5], [1 - t, 1], [t, 1], [0, 0.5]); } case "octagon": { const t = 0.2929 * m; return poly([t / w, 0], [1 - t / w, 0], [1, t / h], [1, 1 - t / h], [1 - t / w, 1], [t / w, 1], [0, 1 - t / h], [0, t / h]); }
      case "pentagon": return poly([0.5, 0], [1, 0.382], [0.809, 1], [0.191, 1], [0, 0.382]); case "homePlate": { const t = ax(50000); return poly([0, 0], [1 - t, 0], [1, 0.5], [1 - t, 1], [0, 1]); } case "chevron": { const t = ax(50000); return poly([0, 0], [1 - t, 0], [1, 0.5], [1 - t, 1], [0, 1], [t, 0.5]); }
      case "rightArrow": { const t = (0.5 * m) / w; return poly([0, 0.25], [1 - t, 0.25], [1 - t, 0], [1, 0.5], [1 - t, 1], [1 - t, 0.75], [0, 0.75]); } case "leftArrow": { const t = (0.5 * m) / w; return poly([1, 0.25], [t, 0.25], [t, 0], [0, 0.5], [t, 1], [t, 0.75], [1, 0.75]); }
      case "downArrow": { const t = (0.5 * m) / h; return poly([0.25, 0], [0.75, 0], [0.75, 1 - t], [1, 1 - t], [0.5, 1], [0, 1 - t], [0.25, 1 - t]); } case "upArrow": { const t = (0.5 * m) / h; return poly([0.25, 1], [0.75, 1], [0.75, t], [1, t], [0.5, 0], [0, t], [0.25, t]); } case "leftRightArrow": { const t = (0.5 * m) / w; return poly([0, 0.5], [t, 0], [t, 0.25], [1 - t, 0.25], [1 - t, 0], [1, 0.5], [1 - t, 1], [1 - t, 0.75], [t, 0.75], [t, 1]); }
      case "plus": case "mathPlus": { const t = ax(25000), u = (a(25000) * m) / h; return poly([t, 0], [1 - t, 0], [1 - t, u], [1, u], [1, 1 - u], [1 - t, 1 - u], [1 - t, 1], [t, 1], [t, 1 - u], [0, 1 - u], [0, u], [t, u]); }
      case "donut": { const t = a(25000) * m, el = (x, y, s) => `M${r1(w / 2 - x)} ${r1(h / 2)}A${r1(x)} ${r1(y)} 0 1 ${s} ${r1(w / 2 + x)} ${r1(h / 2)}A${r1(x)} ${r1(y)} 0 1 ${s} ${r1(w / 2 - x)} ${r1(h / 2)}Z`; return el(w / 2, h / 2, 1) + el(w / 2 - t, h / 2 - t, 0); }
      case "wedgeRectCallout": return poly([0, 0], [1, 0], [1, 1], [0.42, 1], [0.29, 1.12], [0.17, 1], [0, 1]);
    }
    const s = /^star(\d+)$/.exec(k); if (s) { const n = +s[1], q = n === 5 ? 0.382 : 0.7, p = []; for (let i = 0; i < n * 2; i++) { const t = (i * Math.PI) / n - Math.PI / 2, d = i % 2 ? q / 2 : 0.5; p.push([0.5 + d * Math.cos(t), 0.5 + d * Math.sin(t)]); } return poly(...p); }
    return null;
  }
  function LV(n, l) { return kid(n, `lvl${l + 1}pPr`); }
  async function body(tx, sp, up, C, b, extra) {
    const ty = at(phOf(sp), "type"), isPh = !!phOf(sp), ms = kid(C.mas, "txStyles"), list = [defs, isPh ? kid(ms, /^(ctrT|t)itle$/.test(ty || "") ? "titleStyle" : /^(dt|ftr|sldNum)$/.test(ty) ? "otherStyle" : "bodyStyle") : null, ...[...up].reverse().map((s) => dig(s, "txBody", "lstStyle")), kid(tx, "lstStyle")].filter(Boolean);
    const bps = [tx, ...up.map((s) => kid(s, "txBody"))].map((t) => kid(t, "bodyPr")), B = (k, d) => { for (const p of bps) { const v = at(p, k); if (v != null) return v; } return d; }, anchor = B("anchor", "t"), fit = kid(bps[0], "normAutofit"), fs = (at(fit, "fontScale") || 1e5) / 1e5, ls = 1 - (+at(fit, "lnSpcReduction") || 0) / 1e5, vert = B("vert", "horz"), wrap = B("wrap", "square") !== "none";
    const fr = kid(kid(sp, "style"), "fontRef"), fc = fr && C.T.color(fr.firstElementChild, C.map), cnt = []; let h = "", some = false;
    for (const p of kids(tx, "p")) {
      const pp = kid(p, "pPr"), lv = +at(pp, "lvl") || 0, L = [...list.map((l) => LV(l, lv)), pp].filter(Boolean), G = (k) => { for (let i = L.length - 1; i >= 0; i--) { const v = at(L[i], k); if (v != null) return v; } return null; }, K = (k) => { for (let i = L.length - 1; i >= 0; i--) { const v = kid(L[i], k); if (v) return v; } return null; };
      const base = {}; for (const [i, l] of L.entries()) { Object.assign(base, rp(kid(l, "defRPr"), C)); if (!i) { if (fc) base.color = fc; if (extra?.r) Object.assign(base, extra.r); } } let t = "", big = 0;
      for (const r of kids(p)) {
        if (/^(r|fld)$/.test(r.localName)) { const o = { ...base, ...rp(kid(r, "rPr"), C) }; let s = kid(r, "t")?.textContent || ""; if (at(r, "type") === "slidenum") s = String(C.n); if (!s) continue; some = true; big = Math.max(big, o.sz || 18); const lk = C.rels[rel(dig(r, "rPr", "hlinkClick"))], a = lk?.ext && /^(https?|mailto|tel):/i.test(lk.to); if (a && !dig(r, "rPr", "solidFill")) o.color = C.T.color(parse('<a><schemeClr val="hlink"/></a>').documentElement.firstElementChild, C.map); if (a) o.u = "underline"; const e = `<span style="${rc(o, fs)}">${esc(symbols(s)).replace(/\u000b/g, "<br>")}</span>`; t += a ? `<a href="${esc(lk.to)}" style="color:inherit;text-decoration:none">${e}</a>` : e; }
        else if (r.localName === "br") t += "<br>"; else if (r.localName === "AlternateContent" || r.localName === "m") t += esc(all(r, "t").map((q) => q.textContent).join(""));
      }
      const end = rp(kid(p, "endParaRPr"), C), pz = big || end.sz || base.sz || 18, mL = (G("marL") || 0) / EMU, ind = (G("indent") || 0) / EMU, sp1 = (n) => { const q = K(n), pc = at(kid(q, "spcPct"), "val"), ps = at(kid(q, "spcPts"), "val"); return pc != null ? { pc: parseFloat(pc) / (/%/.test(pc) ? 100 : 1e5) } : ps != null ? { pt: ps / 100 } : null; }, ln = sp1("lnSpc"), sb = sp1("spcBef"), sa = sp1("spcAft"), gap = (q) => (q ? r1((q.pt ?? q.pc * pz * 1.2) * fs) : 0);
      let bu = ""; { let k = null; for (let i = L.length - 1; i >= 0 && !k; i--) k = kids(L[i]).find((c) => /^bu(None|Char|AutoNum|Blip)$/.test(c.localName)); const bt = k?.localName; cnt.length = lv + 1; if (bt !== "buAutoNum") cnt[lv] = 0; if (t && bt && bt !== "buNone") { let s = "•"; if (bt === "buChar") { s = at(k, "char"); const f = at(K("buFont"), "typeface") || ""; if (/wingdings|symbol/i.test(f) && s.length === 1 && s.charCodeAt(0) < 256) s = SYMBOL[String.fromCharCode(0xf000 + s.charCodeAt(0))] || "•"; s = symbols(s); } else if (bt === "buAutoNum") { cnt[lv] = (cnt[lv] || (at(k, "startAt") || 1) - 1) + 1; const f = at(k, "type") || "arabicPeriod"; s = count(cnt[lv], f) + (/Period$/.test(f) ? "." : /Paren/.test(f) ? ")" : ""); if (/ParenBoth/.test(f)) s = "(" + s; } const bc = C.T.color(K("buClr")?.firstElementChild, C.map), bz = at(K("buSzPct"), "val"); bu = `<span style="display:inline-block;text-indent:0;min-width:${r1(Math.max(0, -ind))}pt;${rc({ ...base, u: null, sz: pz * (bz ? parseFloat(bz) / (/%/.test(bz) ? 100 : 1e5) : 1), ...(bc && { color: bc }) }, fs)}">${esc(s)}${ind < 0 ? "" : " "}</span>`; } }
      const al = { ctr: "center", r: "right", just: "justify" }[G("algn")] || "left", lh = ln?.pt ? r1(ln.pt * fs) + "pt" : r1((ln?.pc ?? 1) * natural(base.font) * 1.02 * ls);
      h += `<p style="text-align:${al};margin:${h ? gap(sb) : 0}pt 0 ${gap(sa)}pt ${r1(mL)}pt;text-indent:${r1(ind)}pt;line-height:${lh};font-size:${r1(pz * fs * narrow(base.font))}pt">${bu}${t || "<br>"}</p>`;
    }
    if (!some) return ""; if (extra) return h;
    const I = (k, d) => pt(B(k, d)), v = /^(vert|vert270|eaVert)$/.test(vert), jc = { ctr: "center", b: "flex-end" }[anchor] || "flex-start", flip = b.fv ? "transform:rotate(180deg);" : b.fh ? "transform:scaleX(-1);" : "";
    const size = v ? `left:${pt((b.W - b.H) / 2)};top:${pt((b.H - b.W) / 2)};width:${pt(b.H)};height:${pt(b.W)};transform:rotate(${vert === "vert270" ? -90 : 90}deg);` : `inset:${SAFE[b.kind] || "0"};${flip}`;
    return `<div style="position:absolute;${size}display:flex;flex-direction:column;justify-content:${jc};padding:${I("tIns", 45720)} ${I("rIns", 91440)} ${I("bIns", 45720)} ${I("lIns", 91440)};white-space:${wrap ? "pre-wrap" : "pre"};${wrap ? "overflow-wrap:break-word;" : at(kid(tx, "p")?.firstElementChild, "algn") === "ctr" || B("anchorCtr", "0") === "1" ? "align-items:center;" : ""}"><div${wrap ? "" : ' style="width:max-content"'}>${h}</div></div>`;
  }
  function rp(r, C) { const o = {}; if (!r) return o; const s = at(r, "sz"), b = at(r, "b"), i = at(r, "i"), u = at(r, "u"), k = at(r, "strike"), f = kid(r, "solidFill"), g = kid(r, "gradFill"), l = at(kid(r, "latin"), "typeface"), bl = at(r, "baseline"), cap = at(r, "cap"), sp = at(r, "spc"), hl = kid(r, "highlight"); if (s) o.sz = s / 100; if (b != null) o.b = /^(1|true)$/.test(b); if (i != null) o.i = /^(1|true)$/.test(i); if (u) o.u = u === "none" ? null : "underline"; if (k) o.k = k === "noStrike" ? null : "line-through"; if (f) o.color = C.T.color(f.firstElementChild, C.map); else if (g) o.color = C.T.color(dig(g, "gsLst", "gs")?.firstElementChild, C.map); if (l) o.font = C.T.font(l); if (bl) o.bl = +bl; if (cap) o.cap = cap !== "none"; if (sp) o.sp = sp / 100; if (hl) o.hl = C.T.color(hl.firstElementChild, C.map); return o; }
  function rc(o, fs) { const z0 = (o.sz || 18) * fs * narrow(o.font); return css({ "font-size": r1(z0 * (o.bl ? 0.66 : 1)) + "pt", "font-family": o.font ? stack(o.font) : FAM.sans[4], "font-weight": o.b ? "bold" : "normal", "font-style": o.i ? "italic" : null, color: o.color || "#000", "text-decoration": [o.u, o.k].filter(Boolean).join(" "), "vertical-align": o.bl ? (o.bl > 0 ? "super" : "sub") : null, "line-height": o.bl ? 0 : null, "text-transform": o.cap ? "uppercase" : null, "letter-spacing": o.sp ? o.sp + "pt" : null, background: o.hl }); }
  async function table(t, C, pos) {
    const tp = kid(t, "tblPr"), g = kids(kid(t, "tblGrid"), "gridCol").map((c) => at(c, "w") / EMU), w = g.reduce((a, b) => a + b, 0), first = at(tp, "firstRow") === "1", band = at(tp, "bandRow") === "1", plain = !kid(tp, "tableStyleId") || /2D5ABB26|5940675A/.test(kid(tp, "tableStyleId").textContent), grid = /5940675A/.test(kid(tp, "tableStyleId")?.textContent || ""), sc = (v) => C.T.color(parse(`<a><schemeClr val="${v}"/></a>`).documentElement.firstElementChild, C.map), ac = sc("accent1"), mix = (k) => toHex(toRgb(ac.slice(1)).map((c) => c * k + 255 * (1 - k))); let h = "";
    for (const [i, r] of kids(t, "tr").entries()) {
      h += `<tr style="height:${pt(at(r, "h"))}">`;
      for (const c of kids(r, "tc")) {
        if (at(c, "hMerge") === "1" || at(c, "vMerge") === "1") continue; const p = kid(c, "tcPr"), hd = first && i === 0; let bg = await fill(p, C, C.rels); if (bg == null) bg = plain ? "" : `background:${hd ? ac : band && (i - (first ? 1 : 0)) % 2 === 0 ? mix(0.4) : mix(0.2)};`;
        const bd = ["L", "R", "T", "B"].map((s, k) => { const l = kid(p, "ln" + s), f = kid(l, "solidFill"), S = ["left", "right", "top", "bottom"][k]; return kid(l, "noFill") ? "" : f ? `border-${S}:${r1((at(l, "w") || 12700) / EMU)}pt solid ${C.T.color(f.firstElementChild, C.map)};` : plain && !grid ? "" : `border-${S}:1pt solid ${grid ? sc("tx1") : sc("bg1")};`; }).join("");
        const tx = kid(c, "txBody"), q = tx ? await body(tx, c, [], C, { W: 0, H: 0 }, { r: { color: hd && !plain ? sc("bg1") : sc("tx1"), b: hd && !plain } }) : "", I = (k, d) => pt(at(p, k) ?? d);
        h += `<td${at(c, "gridSpan") ? ` colspan="${at(c, "gridSpan")}"` : ""}${at(c, "rowSpan") ? ` rowspan="${at(c, "rowSpan")}"` : ""} style="${bg}${bd}padding:${I("marT", 45720)} ${I("marR", 91440)} ${I("marB", 45720)} ${I("marL", 91440)};vertical-align:${{ ctr: "middle", b: "bottom" }[at(p, "anchor")] || "top"}">${q}</td>`;
      } h += "</tr>";
    }
    return `<div style="${pos}"><table style="width:${r1(w)}pt"><colgroup>${g.map((x) => `<col style="width:${r1(x)}pt">`).join("")}</colgroup>${h}</table></div>`;
  }
}

/* ---------- EPUB ---------- */
/** -> {title, html, chapters, missing, free()} */
export async function epub(bytes) {
  const z = await Pack.open(bytes, "EPUB", ".epub"), opfAt = at(all(await z.xml("META-INF/container.xml"), "rootfile")[0], "full-path"), opf = await z.xml(opfAt);
  if (!opf) throw new UserError("This does not look like an EPUB book.");
  const enc = await z.xml("META-INF/encryption.xml"); if (z.file("META-INF/rights.xml") || all(enc, "EncryptionMethod").some((m) => !/obfuscation|RC$/i.test(at(m, "Algorithm") || ""))) throw new UserError("This book is locked by its shop (DRM), so it cannot be converted.");
  const dir = opfAt.slice(0, opfAt.lastIndexOf("/") + 1), un = (s) => { try { return decodeURIComponent(s); } catch { return s; } }, man = {}; for (const i of kids(kid(opf, "manifest"), "item")) man[at(i, "id")] = join(dir, un(at(i, "href") || ""));
  const spine = kids(kid(opf, "spine"), "itemref").map((i) => man[at(i, "idref")]).filter((p) => z.file(p)), no = new Map(spine.map((p, i) => [p, i])), out = [], list = [], names = new Map();
  await contents(); const cv = await cover();
  if (!spine.length) throw new UserError("This book has no chapters that could be read.");
  for (const [i, p] of spine.entries()) {
    const src = await z.text(p); let d = parse(src, "application/xhtml+xml"); if (d.getElementsByTagName("parsererror").length || !d.body) d = parse(src, "text/html");
    const b = d.body, here = p.slice(0, p.lastIndexOf("/") + 1); if (!b) continue;
    for (const n of b.querySelectorAll("script,style,link,iframe,object,audio,video,form")) n.remove();
    for (const n of all(b, "svg")) { const im = all(n, "image"); if (im.length === 1 && !all(n, "text").length) { const g = d.createElement("img"); g.setAttribute("src", im[0].getAttribute("href") || im[0].getAttributeNS("http://www.w3.org/1999/xlink", "href") || ""); n.replaceWith(g); } }
    for (const n of b.querySelectorAll("*")) { n.removeAttribute("style"); n.removeAttribute("class"); if (n.id) n.id = `c${i}-${n.id}`; }
    for (const n of b.querySelectorAll("img")) { const s = n.getAttribute("src") || "", u = /^(data|https?):/i.test(s) ? null : await z.pic(join(here, un(s.split("#")[0]))); if (u) n.setAttribute("src", u); else if (!/^data:/i.test(s)) n.remove(); n.removeAttribute("width"); n.removeAttribute("height"); }
    for (const n of b.querySelectorAll("a[href]")) { const h = n.getAttribute("href"); if (/^[a-z]+:/i.test(h)) continue; const [f, id] = h.split("#"), k = f ? no.get(join(here, un(f))) : i; k == null ? n.removeAttribute("href") : n.setAttribute("href", id ? `#c${k}-${id}` : `#c${k}`); }
    if (!b.textContent.trim() && !b.querySelector("img,svg")) continue;
    const t = names.get(p) || b.querySelector("h1,h2,h3")?.textContent.replace(/\s+/g, " ").trim() || ""; if (t) list.push({ id: "c" + i, t: t.slice(0, 160) });
    const h = [...b.childNodes].map((n) => (n.nodeType === 3 ? esc(n.data) : n.nodeType === 1 ? n.outerHTML.replace(/ xmlns="http:\/\/www\.w3\.org\/1999\/xhtml"/g, "").replace(/<(?!(?:br|hr|img|col|wbr|input)\b)([a-z][\w-]*)([^<>]*)\/>/gi, "<$1$2></$1>") : "")).join("");
    out.push(`<section id="c${i}" style="break-before:page">${h}</section>`);
  }
  const meta = kid(opf, "metadata"); return { title: all(meta, "title")[0]?.textContent.trim() || "", author: all(meta, "creator")[0]?.textContent.trim() || "", html: out.join(""), chapters: list, cover: cv, missing: z.missing, free: () => z.free() };

  /** Chapter names from the book's own contents (EPUB 3 nav or EPUB 2 ncx). */
  async function contents() {
    const items = kids(kid(opf, "manifest"), "item"), nav = items.find((i) => /\bnav\b/.test(at(i, "properties") || "")), ncx = items.find((i) => /ncx/.test(at(i, "media-type") || ""));
    const put = (f, s, t) => { const k = join(f.slice(0, f.lastIndexOf("/") + 1), un((s || "").split("#")[0])); if (!names.has(k) && t) names.set(k, t.replace(/\s+/g, " ").trim()); };
    if (nav) { const f = man[at(nav, "id")]; for (const a of all(await z.xml(f), "a")) put(f, a.getAttribute("href"), a.textContent); }
    if (!names.size && ncx) { const f = man[at(ncx, "id")]; for (const q of all(await z.xml(f), "navPoint")) put(f, at(kid(q, "content"), "src"), kid(q, "navLabel")?.textContent); }
  }
  /** The cover picture, unless the first chapter already is one. */
  async function cover() {
    const items = kids(kid(opf, "manifest"), "item"), m = kids(kid(opf, "metadata"), "meta").find((q) => at(q, "name") === "cover"), it = items.find((i) => /cover-image/.test(at(i, "properties") || "")) || (m && items.find((i) => at(i, "id") === at(m, "content") && /^image/.test(at(i, "media-type") || "")));
    const s = await z.text(spine[0]); if (!it || (/<(img|image)\b/i.test(s) && parse(s, "text/html").body.textContent.trim().length < 40)) return null;
    return z.pic(man[at(it, "id")]);
  }
}
