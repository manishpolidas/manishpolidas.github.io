// HTML to PDF: the browser lays the page out in a sealed iframe, then the result is walked and redrawn as real PDF text, lines and pictures.
import { L, FAM, stdFont, savePdf, drawLine, measure, embedPic, loadImage, tick, UserError } from "./core.js";

const PX = 0.75, EPS = 0.6;
const f2 = (v) => String(Math.round(v * 100) / 100), f4 = (v) => String(Math.round(v * 1e4) / 1e4);
const hex16 = (s) => { let h = "FEFF"; for (let i = 0; i < s.length; i++) h += s.charCodeAt(i).toString(16).padStart(4, "0"); return `<${h}>`; };
export const DOC_CSS = `body{font:11pt/1.45 ${FAM.sans[4]};color:#111}h1,h2,h3,h4,h5,h6{line-height:1.2;margin:1.1em 0 .4em}h1{font-size:22pt}h2{font-size:16pt}h3{font-size:13pt}h4,h5,h6{font-size:11pt}
p,ul,ol,dl,blockquote,pre,table,figure{margin:0 0 .75em}ul,ol{padding-left:1.8em}li{margin:.15em 0}li>ul,li>ol{margin:0}a{color:#0b4fa8}img{height:auto}
table{border-collapse:collapse;max-width:100%}td,th{border:1px solid #999;padding:4px 7px;vertical-align:top;overflow-wrap:anywhere;text-align:start}th{background:#f0eee8;font-weight:bold}
td>p:last-child,th>p:last-child,li>p:last-child,blockquote>:last-child{margin-bottom:0}blockquote{border-left:3px solid #bbb;padding-left:12px;margin-left:0;margin-right:0;color:#444}
code,pre,kbd,samp{font-family:${FAM.mono[4]};font-size:.9em}pre{background:#f5f4f0;border:1px solid #ddd;padding:9px 11px;white-space:pre-wrap;overflow-wrap:anywhere}pre code{font-size:1em}code{overflow-wrap:anywhere}:not(pre)>code{background:#f3f1ec;padding:1px 3px}hr{border:0;border-top:1px solid #999;margin:1.2em 0}`;

/** The sealed document: no scripts, no network. Used for the layout and for previews. */
export function sealed(html, css = "", last = "") {
  const d = new DOMParser().parseFromString(String(html), "text/html");
  for (const n of d.querySelectorAll("script,base,link,iframe,frame,frameset,object,embed,applet,portal,meta[http-equiv],audio,video,template")) n.remove();
  for (const n of d.querySelectorAll("img[loading]")) n.removeAttribute("loading");
  for (const n of d.querySelectorAll("img[srcset],source")) n.localName === "source" ? n.remove() : n.removeAttribute("srcset");
  // Remote pictures are dropped here, so nothing is even asked for.
  for (const n of d.querySelectorAll("img[src],input[src],image")) for (const k of ["src", "href", "xlink:href"]) { const v = n.getAttribute(k); if (v && !/^\s*(data|blob):/i.test(v)) { n.removeAttribute(k); n.setAttribute("data-gone", ""); } }
  const m = d.createElement("meta"), a = d.createElement("style"), z = d.createElement("style");
  m.setAttribute("http-equiv", "Content-Security-Policy");
  m.setAttribute("content", "default-src 'none'; img-src data: blob:; style-src 'unsafe-inline'; font-src data:; form-action 'none'");
  a.textContent = "html,body{margin:0;padding:0}img{max-width:100%}" + css; z.textContent = last;
  d.head.prepend(m, a); d.head.append(z);
  return "<!DOCTYPE html>" + d.documentElement.outerHTML;
}
export async function sealedFrame(html, w, h) {
  const f = document.createElement("iframe");
  f.setAttribute("sandbox", "allow-same-origin"); f.setAttribute("aria-hidden", "true"); f.tabIndex = -1;
  f.style.cssText = `position:fixed;left:-30000px;top:0;border:0;visibility:hidden;width:${w}px;height:${h}px;max-width:none`;
  await new Promise((r) => { f.onload = r; f.srcdoc = html; document.body.append(f); });
  return f;
}

/* ---------- Pictures ---------- */
/** EXIF orientation 1 to 8 of a JPEG. */
export function jpegTurn(b) {
  if (b[0] !== 0xff || b[1] !== 0xd8) return 1;
  for (let p = 2; p + 4 < b.length && b[p] === 0xff; ) {
    const k = b[p + 1], len = (b[p + 2] << 8) | b[p + 3];
    if (k === 0xda) break;
    if (k === 0xe1 && b[p + 4] === 0x45 && b[p + 5] === 0x78) {
      const t = p + 10, le = b[t] === 0x49, v = new DataView(b.buffer, b.byteOffset);
      try {
        const o = t + v.getUint32(t + 4, le), n = v.getUint16(o, le);
        for (let i = 0; i < n; i++) if (v.getUint16(o + 2 + i * 12, le) === 0x112) { const r = v.getUint16(o + 10 + i * 12, le); return r >= 1 && r <= 8 ? r : 1; }
      } catch {}
      return 1;
    }
    p += 2 + len;
  }
  return 1;
}
/** Matrix that puts a picture stored with that turn upright in the box x,y,w,h (y up). */
export const turnMatrix = (t, x, y, w, h) => [, [w, 0, 0, h, x, y], [-w, 0, 0, h, x + w, y], [-w, 0, 0, -h, x + w, y + h], [w, 0, 0, -h, x, y + h], [0, -h, -w, 0, x + w, y + h], [0, -h, w, 0, x, y + h], [0, h, w, 0, x, y], [0, h, -w, 0, x + w, y]][t];
/** Canvas -> image XObject, without the PNG round trip. */
export function embedCanvas(doc, P, c, g = c.getContext("2d")) {
  const { width: w, height: h } = c, d = g.getImageData(0, 0, w, h).data, rgb = new Uint8Array(w * h * 3), al = new Uint8Array(w * h);
  let clear = false, mono = true, r0 = -1, g0, b0;
  for (let i = 0, j = 0, k = 0; i < d.length; i += 4, j += 3, k++) {
    const a = (al[k] = d[i + 3]); if (a < 255) clear = true; if (!a) continue;
    rgb[j] = d[i]; rgb[j + 1] = d[i + 1]; rgb[j + 2] = d[i + 2];
    if (a > 200) { if (r0 < 0) { r0 = d[i]; g0 = d[i + 1]; b0 = d[i + 2]; } else if (Math.abs(d[i] - r0) + Math.abs(d[i + 1] - g0) + Math.abs(d[i + 2] - b0) > 12) mono = false; }
  }
  if (mono && r0 >= 0 && clear) for (let j = 0; j < rgb.length; j += 3) { rgb[j] = r0; rgb[j + 1] = g0; rgb[j + 2] = b0; }
  let gray = true, bw = !clear; for (let i = 0; i < rgb.length; i += 3) { const v = rgb[i]; if (v !== rgb[i + 1] || v !== rgb[i + 2]) { gray = false; break; } if (v && v !== 255) bw = false; }
  let data = rgb, bits = 8; if (gray) { if (bw) { const n = (w + 7) >> 3; bits = 1; data = new Uint8Array(n * h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (rgb[(y * w + x) * 3]) data[y * n + (x >> 3)] |= 128 >> (x & 7); } else { data = new Uint8Array(w * h); for (let i = 0; i < data.length; i++) data[i] = rgb[i * 3]; } }
  const o = { Type: "XObject", Subtype: "Image", Width: w, Height: h, BitsPerComponent: 8 }, ctx = doc.context;
  const sm = clear && ctx.register(ctx.flateStream(al, { ...o, ColorSpace: "DeviceGray" }));
  return ctx.register(ctx.flateStream(data, { ...o, BitsPerComponent: bits, ColorSpace: gray ? "DeviceGray" : "DeviceRGB", ...(sm && { SMask: sm }) }));
}
async function urlBytes(u) {
  if (u.startsWith("data:")) {
    const i = u.indexOf(","), body = u.slice(i + 1);
    if (/;base64/i.test(u.slice(0, i))) return Uint8Array.from(atob(decodeURIComponent(body).replace(/\s/g, "")), (c) => c.charCodeAt(0));
    return new TextEncoder().encode(decodeURIComponent(body));
  }
  return new Uint8Array(await (await fetch(u)).arrayBuffer());
}
async function raster(url, w, h) {
  const im = await loadImage(url), k = Math.min(4, 4000 / Math.max(w, h)), c = document.createElement("canvas");
  c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k));
  c.getContext("2d").drawImage(im, 0, 0, c.width, c.height);
  return c;
}

/* ---------- Style helpers ---------- */
const colors = new Map(); let cg;
function color(s) {
  let c = colors.get(s); if (c) return c;
  const m = /^rgba?\(([\d.]+)[, ]+([\d.]+)[, ]+([\d.]+)(?:[,/ ]+([\d.]+)(%?))?\)$/.exec(s);
  if (m) c = [m[1] / 255, m[2] / 255, m[3] / 255, m[4] == null ? 1 : m[5] ? m[4] / 100 : +m[4]];
  else {
    cg ||= Object.assign(document.createElement("canvas"), { width: 1, height: 1 }).getContext("2d", { willReadFrequently: true });
    cg.clearRect(0, 0, 1, 1); cg.fillStyle = "#000"; cg.fillStyle = s; cg.fillRect(0, 0, 1, 1);
    const d = cg.getImageData(0, 0, 1, 1).data; c = [d[0] / 255, d[1] / 255, d[2] / 255, d[3] / 255];
  }
  colors.set(s, c); return c;
}
const rgb = (c, op) => `${f4(c[0])} ${f4(c[1])} ${f4(c[2])} ${op} `;
const ICON = /icon|awesome|symbol|glyph|wingding|webding/i;
export function family(s) {
  for (const n of s.split(",")) {
    if (/mono|courier|consol|menlo|monaco|typewriter|\bcode\b/i.test(n)) return "mono";
    if (/sans|arial|helvet|calibri|verdana|tahoma|segoe|roboto|system-ui|inter\b|barlow|open|lato|aptos|gothic|ui-rounded/i.test(n)) return "sans";
    if (/serif|times|georgia|cambria|garamond|palatino|book|roman|merriweather|playfair|minion|baskerville|didot|century|caslon|charter|constantia/i.test(n)) return "serif";
  }
  return "sans";
}
const roman = (n) => { let s = ""; for (const [v, r] of [[1000, "m"], [900, "cm"], [500, "d"], [400, "cd"], [100, "c"], [90, "xc"], [50, "l"], [40, "xl"], [10, "x"], [9, "ix"], [5, "v"], [4, "iv"], [1, "i"]]) while (n >= v) { s += r; n -= v; } return s; };
const alpha = (n) => { let s = ""; while (n > 0) { n--; s = String.fromCharCode(97 + (n % 26)) + s; n = Math.floor(n / 26); } return s; };
const SUB = { "\u00a0": " ", "\u202f": " ", "\u2009": " ", "\u200a": " ", "\u2002": " ", "\u2003": " ", "\u2007": " ", "\u2010": "-", "\u2011": "-", "\u2212": "-", "\u2015": "\u2014", "\ufb01": "fi", "\ufb02": "fl", "\u02bc": "'", "\u2032": "'", "\u2033": '"' };
const ZW = /[\u00ad\u200b-\u200f\u2060\ufeff\u202a-\u202e]/;

function roundPath(x, y, w, h, r) {
  const k = 0.5523, o = [`${f2(x + r[0])} ${f2(y)} m ${f2(x + w - r[2])} ${f2(y)} l`];
  const c = (...p) => o.push(p.map(f2).join(" ") + " c"), l = (a, b) => o.push(`${f2(a)} ${f2(b)} l`);
  const [tl, tly, tr, tr2, br, bry, bl, bly] = r;
  if (tr) c(x + w - tr + tr * k, y, x + w, y + tr2 - tr2 * k, x + w, y + tr2);
  l(x + w, y + h - bry); if (br) c(x + w, y + h - bry + bry * k, x + w - br + br * k, y + h, x + w - br, y + h);
  l(x + bl, y + h); if (bl) c(x + bl - bl * k, y + h, x, y + h - bly + bly * k, x, y + h - bly);
  l(x, y + tly); if (tl) c(x, y + tly - tly * k, x + tl - tl * k, y, x + tl, y);
  return o.join(" ") + " h ";
}
/** An SVG arc as Bezier curves. */
function arc(x1, y1, rx, ry, deg, large, sweep, x2, y2) {
  if (!rx || !ry) return [[x1, y1, x2, y2, x2, y2]]; rx = Math.abs(rx); ry = Math.abs(ry);
  const t = (deg * Math.PI) / 180, C = Math.cos(t), S = Math.sin(t), dx = (x1 - x2) / 2, dy = (y1 - y2) / 2, px = C * dx + S * dy, py = C * dy - S * dx, big = Math.sqrt((px / rx) ** 2 + (py / ry) ** 2); if (!px && !py) return []; if (big > 1) { rx *= big; ry *= big; }
  const den = (rx * py) ** 2 + (ry * px) ** 2, k = (large === sweep ? -1 : 1) * Math.sqrt(Math.max(0, ((rx * ry) ** 2 - den) / den)), cx = (k * rx * py) / ry, cy = (-k * ry * px) / rx, X = C * cx - S * cy + (x1 + x2) / 2, Y = S * cx + C * cy + (y1 + y2) / 2, a = Math.atan2((py - cy) / ry, (px - cx) / rx); let d = Math.atan2((-py - cy) / ry, (-px - cx) / rx) - a;
  if (sweep && d < 0) d += 2 * Math.PI; if (!sweep && d > 0) d -= 2 * Math.PI;
  const n = Math.max(1, Math.ceil(Math.abs(d) / (Math.PI / 2) - 1e-6)), e = d / n, h = (4 / 3) * Math.tan(e / 4), at = (u, v) => [X + C * rx * u - S * ry * v, Y + S * rx * u + C * ry * v], r = [];
  for (let i = 0; i < n; i++) { const p = a + i * e, q = p + e; r.push([...at(Math.cos(p) - h * Math.sin(p), Math.sin(p) + h * Math.cos(p)), ...at(Math.cos(q) + h * Math.sin(q), Math.sin(q) - h * Math.cos(q)), ...at(Math.cos(q), Math.sin(q))]); }
  return r;
}
function radii(cs, w, h) {
  if (cs.borderTopLeftRadius === "0px" && cs.borderTopRightRadius === "0px" && cs.borderBottomRightRadius === "0px" && cs.borderBottomLeftRadius === "0px") return null;
  const r = [cs.borderTopLeftRadius, cs.borderTopRightRadius, cs.borderBottomRightRadius, cs.borderBottomLeftRadius].flatMap((s) => { const [a, b = a] = s.split(" "); const v = (t, d) => (t.endsWith("%") ? (parseFloat(t) / 100) * d : parseFloat(t) || 0); return [v(a, w), v(b, h)]; });
  const k = Math.min(1, w / (r[0] + r[2] || 1), w / (r[4] + r[6] || 1), h / (r[1] + r[7] || 1), h / (r[3] + r[5] || 1));
  return r.map((v) => v * k);
}
function gradient(s, w, h) {
  const m = /^(repeating-)?(linear|radial)-gradient\((.*)\)$/.exec(s); if (!m) return null;
  const parts = []; let d = 0, cur = "";
  for (const ch of m[3]) { if (ch === "(") d++; if (ch === ")") d--; if (ch === "," && !d) { parts.push(cur.trim()); cur = ""; } else cur += ch; }
  parts.push(cur.trim());
  let ang = 180; const head = parts[0];
  if (/deg$|^to /.test(head) || (m[2] === "radial" && !/^(rgb|#|hsl|color|okl)/.test(head))) {
    parts.shift();
    if (/deg$/.test(head)) ang = parseFloat(head);
    else if (/^to /.test(head)) { const t = /top/.test(head), b = /bottom/.test(head), l = /left/.test(head), r = /right/.test(head), q = (Math.atan2(h, w) * 180) / Math.PI; ang = t && r ? 90 - q : b && r ? 90 + q : b && l ? 270 - q : t && l ? 270 + q : t ? 0 : r ? 90 : l ? 270 : 180; }
  }
  const k = Math.min(1, 512 / Math.max(w, h)), c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w * k)); c.height = Math.max(1, Math.round(h * k));
  const g = c.getContext("2d"), W = c.width, H = c.height, a = (ang * Math.PI) / 180, len = Math.abs(W * Math.sin(a)) + Math.abs(H * Math.cos(a));
  const gr = m[2] === "radial" ? g.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, Math.hypot(W, H) / 2) : g.createLinearGradient(W / 2 - (Math.sin(a) * len) / 2, H / 2 + (Math.cos(a) * len) / 2, W / 2 + (Math.sin(a) * len) / 2, H / 2 - (Math.cos(a) * len) / 2);
  const st = parts.map((p) => { const q = /^(.*?\)|\S+)\s*(-?[\d.]+)?(%|px)?/.exec(p); return { c: q[1], at: q[2] == null ? null : q[3] === "px" ? q[2] / (len / k) : q[2] / 100 }; });
  st.forEach((x, i) => { if (x.at == null) x.at = i / Math.max(1, st.length - 1); });
  try { for (const x of st) gr.addColorStop(Math.min(1, Math.max(0, x.at)), x.c); } catch { return null; }
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  return c;
}

/* ---------- Layout -> drawing operations ---------- */
const DOCS = new WeakMap();
async function kit(doc) {
  let k = DOCS.get(doc); if (k) return k;
  const P = await L.lib(); k = { P, fonts: {}, pics: new Map(), n: 0 };
  for (const fam in FAM) for (let i = 0; i < 4; i++) {
    const w = new Map();
    k.fonts[fam + i] = { name: "F" + fam[0] + (fam === "serif" ? "r" : "") + i, get: () => stdFont(doc, fam, i & 1, i & 2), w };
  }
  k.later = []; k.set = new Set((await stdFont(doc, "sans")).getCharacterSet());
  DOCS.set(doc, k); return k;
}

/**
 * Lay html out and append it to doc as pages. o: {size:[w,h] pt, margin: pt | [top,right,bottom,left], css, width: layout width in CSS px,
 * scale, fit: shrink when wider than the page (default true), progress, stats:{missing}}
 */
export async function addHtml(doc, html, o = {}) {
  const [PW, PH] = o.size || [595.28, 841.89], mg = Array.isArray(o.margin) ? [...o.margin] : Array(4).fill(o.margin ?? 42), prog = o.progress || (() => {});
  const cw = PW - mg[1] - mg[3];
  if (cw < 30 || PH - mg[0] - mg[2] < 30) throw new UserError("The margins leave no room on the page. Use a smaller margin.");
  const K = await kit(doc), stats = o.stats || {}, bands = {};
  for (const w of ["header", "footer"]) for (const p of ["all", "first"]) if (o[w] && o[w][p] !== undefined) {
    if (!o[w][p]) { bands[w + p] = null; continue; }
    const b = (bands[w + p] = await band(doc, K, o[w][p], cw / PX, o.css)); b.x = mg[3]; b.y = w === "header" ? o.header.at : PH - o.footer.at - b.h * PX;
    if (b.h * PX > PH * 0.4) { delete bands[w + p]; continue; }
    if (w === "header") mg[0] = Math.max(mg[0], o.header.at + b.h * PX + 4); else mg[2] = Math.max(mg[2], o.footer.at + b.h * PX + 4);
  }
  const chh = PH - mg[0] - mg[2];
  let k = PX * (o.scale || 1); if (o.width) k = cw / o.width;
  let W = cw / k, H = chh / k;
  prog(0.02, "Laying out");
  const frame = await sealedFrame(sealed(html, o.css, "*{hyphens:manual!important;animation:none!important;transition:none!important}"), W, H);
  try {
    const win = frame.contentWindow, idoc = frame.contentDocument, body = idoc.body, root = idoc.documentElement;
    const imgs = await settle(idoc, win, stats);
    const fixImg = () => { for (const i of imgs) if (i.offsetHeight > H) { i.style.setProperty("max-height", H - 1 + "px", "important"); i.style.setProperty("object-fit", "contain"); } };
    if (o.fit !== false && root.scrollWidth > W + 1) {
      const want = Math.min(root.scrollWidth, W * 5); k *= W / want; W = want; H = chh / k;
      frame.style.width = W + "px"; frame.style.height = H + "px";
    }
    fixImg();
    const r = await collect(idoc, win, body, root, K, H, prog);
    const pages = paginate(r, H);
    await resolvePics(doc, K, idoc, r.pics, prog);
    await emit(doc, K, r, pages, { k, PW, PH, mg, W, H, prog, bands });
  } finally { frame.remove(); }
  return doc;
}

/** Wait for pictures and fonts, then point the text at fonts whose widths match the PDF ones. */
async function settle(idoc, win, stats) {
  const imgs = [...idoc.images];
  await Promise.all(imgs.map((i) => (i.complete ? 0 : new Promise((r) => { i.onload = i.onerror = r; }))));
  for (const i of imgs) if (!i.naturalWidth) { stats.missing = (stats.missing || 0) + 1; if (!i.alt) i.style.display = "none"; }
  await Promise.race([idoc.fonts?.ready, new Promise((r) => setTimeout(r, 3000))]);
  pseudo(idoc, win);
  // All fonts are read before the first is changed: a change makes the browser work out the whole page again.
  const all = [idoc.documentElement, ...idoc.querySelectorAll("body,body *")], own = []; let t0 = performance.now();
  for (const e of all) { const fam = win.getComputedStyle(e).fontFamily, up = e.parentElement?.famWas; e.famWas = fam; if (fam !== up && !ICON.test(fam) && e.style) own.push([e, fam]); if (performance.now() - t0 > 100) { await tick(); t0 = performance.now(); } }
  for (const [e, fam] of own) e.style.setProperty("font-family", `${FAM[family(fam)][4].replace(/,[^,]*$/, "")}, ${fam}`, "important");
  return imgs;
}
/** A page header or footer: laid out once, drawn on every page by finish(). */
async function band(doc, K, html, W, css) {
  const f = await sealedFrame(sealed(html, css), W, 600);
  try {
    const d = f.contentDocument, win = f.contentWindow; await settle(d, win, {});
    const r = await collect(d, win, d.body, d.documentElement, K, 600, () => {}); await resolvePics(doc, K, d, r.pics, () => {});
    return { r, h: Math.max(d.body.scrollHeight, d.body.getBoundingClientRect().height) };
  } finally { f.remove(); }
}

/** Turn ::before and ::after into real elements so their text is drawn too. */
function pseudo(d, win) {
  let has = false;
  for (const s of d.styleSheets) try { for (const r of s.cssRules) if (/::?(before|after)/.test(r.cssText)) { has = true; break; } } catch {}
  if (!has) return;
  const add = [];
  for (const e of d.querySelectorAll("body,body *")) for (const w of ["before", "after"]) {
    const cs = win.getComputedStyle(e, "::" + w), c = cs.content; if (!c || c === "none" || c === "normal") continue;
    let t = ""; for (const m of c.matchAll(/"((?:[^"\\]|\\.)*)"|attr\("?([\w-]+)"?\)/g)) t += m[2] ? e.getAttribute(m[2]) || "" : m[1].replace(/\\(.)/g, "$1");
    if (!t && (cs.display === "inline" || cs.content !== '""')) continue;
    const s = d.createElement("span"); for (const p of cs) if (!/^(content|counter|-webkit-locale|perspective-origin|transform-origin|inline-size|block-size)/.test(p)) s.style.setProperty(p, cs.getPropertyValue(p));
    s.textContent = t; add.push([e, w, s]);
  }
  const st = d.createElement("style"); st.textContent = "*::before,*::after{content:none!important}"; d.head.append(st);
  for (const [e, w, s] of add) w === "before" ? e.prepend(s) : e.append(s);
}

async function collect(idoc, win, body, root, K, H, prog) {
  const res = { ops: [], atoms: [], forced: [], tables: [], links: [], ids: new Map(), pics: new Map(), bg: null };
  const range = idoc.createRange(), g = idoc.createElement("canvas").getContext("2d"), asc = new Map();
  let t0 = performance.now(), done = 0, keep = null, run = null, zUsed = false;
  const total = idoc.querySelectorAll("body *").length || 1;
  const atom = (a, b) => { const l = res.atoms[res.atoms.length - 1]; if (!l || l[0] !== a || l[1] !== b) res.atoms.push([a, b]); if (keep && a >= keep.b - EPS) { res.atoms.push([keep.a, b]); keep = null; } };
  const push = (c, op) => { op.z = c.z; op.al = (op.al ?? 1) * c.al; if (!op.al) return op; if (c.clip) { const [x0, y0, x1, y1] = c.clip; if (op.b <= y0 || op.a >= y1 || op.x1 <= x0 || op.x0 >= x1) return op; if (op.a < y0 - 1 || op.b > y1 + 1 || op.x0 < x0 - 1 || op.x1 > x1 + 1) op.clip = c.clip; op.a = Math.max(op.a, y0); op.b = Math.min(op.b, y1); } op.th = c.th; c.ops.push(op); return op; };
  const box = (c, x, y, w, h, fill, r) => push(c, { a: y, b: y + h, x0: x, x1: x + w, al: fill[3], d: (oy) => rgb(fill, "rg") + (r ? roundPath(x, y - oy, w, h, r) : `${f2(x)} ${f2(y - oy)} ${f2(w)} ${f2(h)} re `) + "f\n" });
  const line = (c, x1, y1, x2, y2, w, col, style, edge) => {
    const dash = style === "dashed" ? `[${f2(w * 3)} ${f2(w * 2)}] 0 d ` : style === "dotted" ? `[0 ${f2(w * 2)}] 0 d 1 J ` : "", one = (dx, dy, lw) => (oy) => `q ${rgb(col, "RG")}${f2(lw)} w ${dash}${f2(x1 + dx)} ${f2(y1 + dy - oy)} m ${f2(x2 + dx)} ${f2(y2 + dy - oy)} l S Q\n`;
    const o = { a: Math.min(y1, y2) - (y1 === y2 ? w / 2 : 0), b: Math.max(y1, y2) + (y1 === y2 ? w / 2 : 0), x0: Math.min(x1, x2) - w / 2, x1: Math.max(x1, x2) + w / 2, al: col[3], edge };
    if (style === "double" && w >= 3) { const q = w / 3, v = x1 === x2; for (const s of [-q, q]) push(c, { ...o, d: one(v ? s : 0, v ? 0 : s, q) }); } else push(c, { ...o, d: one(0, 0, w) });
  };
  function borders(c, cs, x, y, w, h, collapse, first = true, last = true) {
    const S = ["Top", "Right", "Bottom", "Left"].map((s) => { const st = cs[`border${s}Style`]; return st === "none" || st === "hidden" ? null : { w: parseFloat(cs[`border${s}Width`]), st, c: color(cs[`border${s}Color`]) }; });
    if (!first) S[3] = null; if (!last) S[1] = null;
    if (!S.some((s) => s && s.w > 0 && s.c[3])) return;
    const r = radii(cs, w, h), [t, rr, b, l] = S;
    if (r && S.every((s) => s && s.w === t.w && s.st === t.st && String(s.c) === String(t.c))) {
      const q = t.w / 2, dash = t.st === "dashed" ? `[${f2(q * 6)} ${f2(q * 4)}] 0 d ` : "";
      return push(c, { a: y, b: y + h, x0: x, x1: x + w, al: t.c[3], d: (oy) => `q ${rgb(t.c, "RG")}${f2(t.w)} w ${dash}${roundPath(x + q, y + q - oy, w - t.w, h - t.w, r.map((v) => Math.max(0, v - q)))}S Q\n` });
    }
    const off = (s) => (collapse ? 0 : s.w / 2);
    if (t?.w) line(c, x, y + off(t), x + w, y + off(t), t.w, t.c, t.st, collapse);
    if (b?.w) line(c, x, y + h - off(b), x + w, y + h - off(b), b.w, b.c, b.st, collapse);
    if (l?.w) line(c, x + off(l), y, x + off(l), y + h, l.w, l.c, l.st, collapse);
    if (rr?.w) line(c, x + w - off(rr), y, x + w - off(rr), y + h, rr.w, rr.c, rr.st, collapse);
  }
  const pic = (c, key, src, x, y, w, h, extra = {}) => { if (!res.pics.has(key)) res.pics.set(key, { ...src, w, h }); return push(c, { a: y, b: y + h, x0: x, x1: x + w, pic: key, c: true, d(oy) { const p = K.pics.get(key); if (!p) return ""; const m = turnMatrix(p.turn, 0, 0, 1, 1); return `q ${extra.path ? extra.path(oy) + "W n " : ""}${f2(w)} 0 0 ${f2(-h)} ${f2(x)} ${f2(y + h - oy)} cm ${p.turn > 1 ? m.map(f4).join(" ") + " cm " : ""}/${p.name} Do Q\n`; }, ...extra.op }); };

  function styleOf(cs) {
    const b = +cs.fontWeight >= 600, i = cs.fontStyle !== "normal", size = parseFloat(cs.fontSize), css = `${i ? "italic " : ""}${cs.fontWeight} ${size}px ${cs.fontFamily}`;
    let a = asc.get(css); if (a == null) { g.font = css; const m = g.measureText("x"); asc.set(css, (a = m.fontBoundingBoxAscent / (m.fontBoundingBoxAscent + m.fontBoundingBoxDescent) || 0.8)); }
    return { font: K.fonts[family(cs.fontFamily) + ((b ? 1 : 0) + (i ? 2 : 0))], size, css, asc: a, col: color(cs.color), cs: cs.color, tt: cs.textTransform, ls: parseFloat(cs.letterSpacing) || 0 };
  }
  const deco = (c, o) => { for (const d of c.deco) for (const [k, at] of [["underline", 0.11], ["line-through", -0.28], ["overline", -0.85]]) if (d.l.includes(k)) { const w = Math.max(0.6, o.st.size * 0.055), y = o.y + o.st.size * at; line(c, o.x, y, o.x2, y, w, d.c, "solid"); } };
  function flush() { if (run) { if (run.c.deco.length) deco(run.c, run); run = null; } }
  function word(c, st, s, x, y, w, top, bot) {
    if (run && run.st === st && run.c === c && Math.abs(run.y - y) < 0.4 && x >= run.x2 - 1.5 && x - run.x2 < st.size * 4) { run.words.push({ s, x, w, pg: c.pg }); run.x2 = x + w; run.op.x1 = Math.max(run.op.x1, x + w); if (c.clip && x + w > c.clip[2] + 1) run.op.clip = c.clip; return; }
    flush();
    const words = [{ s, x, w, pg: c.pg }]; run = { st, c, x, x2: x + w, y, words };
    atom(top, bot);
    run.op = push(c, { a: top, b: bot, x0: x, x1: x + w, al: st.col[3], c: true, text: true, font: st.font, d: (oy) => textOp(st, words, x, y - oy) });
  }
  function textOp(st, words, x0, y) {
    const F = st.font, adv = (s) => { let t = 0; for (const ch of s) { let w = F.w.get(ch); if (w == null) F.w.set(ch, (w = F.f.widthOfTextAtSize(ch, 1000) / 1000)); t += w * st.size + st.ls; } return t; };
    const num = (w) => (w.pg === "1" ? K.page : w.pg === "2" ? K.total : K.pageOf?.(w.pg.slice(1)) ?? "") + (w.s.endsWith(" ") ? " " : "");
    let nat = 0, real = 0; for (const w of words) { w.n = adv(w.s.trimEnd()); nat += w.n; real += w.w; }
    const r = nat ? real / nat : 1, th = Math.abs(r - 1) < 0.02 ? 1 : Math.min(2, Math.max(0.5, r));
    let pos = 0, s = "", buf = "";
    for (const w of words) {
      const str = w.pg ? num(w) : w.s, at = w.x - x0 + (w.pg?.[0] === "#" ? w.w - adv(str.trimEnd()) : 0), adj = ((pos - at) * 1000) / (st.size * th);
      if (Math.abs(adj) > 2) { if (buf) s += F.f.encodeText(buf).toString(); buf = ""; s += Math.round(adj); pos = at; }
      buf += str; pos += adv(str) * th;
    }
    if (buf) s += F.f.encodeText(buf).toString();
    return `BT /${F.name} ${f2(st.size)} Tf ${rgb(st.col, "rg")}${th !== 1 ? f2(th * 100) + " Tz " : ""}${st.ls ? f2(st.ls) + " Tc " : ""}1 0 0 -1 ${f2(x0)} ${f2(y)} Tm [${s}] TJ ${th !== 1 ? "100 Tz " : ""}${st.ls ? "0 Tc " : ""}ET\n`;
  }
  function textPic(c, st, s, x, y, w, top, bot) {
    const key = `t|${s}|${st.css}|${st.cs}|${st.ls}`, z = st.size, F = K.fonts.sans0; atom(top, bot); flush();
    if (!res.pics.has(key)) res.pics.set(key, { text: s, st });
    push(c, { a: top, b: bot, x0: x, x1: x + w, pic: key, font: F, c: true, text: true, d(oy) { const p = K.pics.get(key); if (!p) return ""; return `/Span <</ActualText ${hex16(s)}>> BDC q ${f2(p.w)} 0 0 ${f2(-p.h)} ${f2(x - p.dx)} ${f2(y - p.dy + p.h - oy)} cm /${p.name} Do Q BT 3 Tr /${F.name} ${f2(z)} Tf ${f2((w / (z * 0.556)) * 100)} Tz 1 0 0 -1 ${f2(x)} ${f2(y - oy)} Tm (x) Tj 0 Tr 100 Tz ET EMC\n`; } });
    for (const d of c.deco) deco(c, { st, y, x, x2: x + w });
  }
  /** One piece on one line, split where the built-in fonts lack a letter. */
  function piece(c, st, n, i, j, rect, sp) {
    let raw = n.data.slice(i, j), parts = [], q = i;
    for (const ch of raw) { const ok = ZW.test(ch) ? parts.length ? parts[parts.length - 1].ok : true : K.set.has(ch.codePointAt(0)) || ch in SUB; const l = parts[parts.length - 1]; if (l && l.ok === ok) l.j += ch.length; else parts.push({ ok, i: q, j: q + ch.length }); q += ch.length; }
    parts.forEach((p, m) => {
      let r = rect; if (parts.length > 1) { range.setStart(n, p.i); range.setEnd(n, p.j); r = range.getBoundingClientRect(); }
      let s = n.data.slice(p.i, p.j);
      if (st.tt !== "none") s = st.tt === "uppercase" ? s.toUpperCase() : st.tt === "lowercase" ? s.toLowerCase() : st.tt === "capitalize" ? s.replace(/^\P{L}*\p{L}/u, (t) => t.toUpperCase()) : s;
      const y = r.top + r.height * st.asc, tail = m === parts.length - 1 ? sp : "";
      if (p.ok) { s = [...s].map((x) => SUB[x] ?? (ZW.test(x) ? "" : x)).join("").replace(/./gu, (x) => (K.set.has(x.codePointAt(0)) ? x : "?")); if (s) word(c, st, s + tail, r.left, y, r.width, r.top, r.bottom); }
      else textPic(c, st, s, r.left, y, r.width, r.top, r.bottom);
    });
  }
  function text(n, c, st) {
    const s = n.data, re = /[^\s]+/g; let m;
    if (/^\s/.test(s) && run) { const w = run.words[run.words.length - 1]; if (!w.s.endsWith(" ")) w.s += " "; }
    while ((m = re.exec(s))) {
      const i = m.index, j = i + m[0].length, sp = j < s.length ? " " : "";
      range.setStart(n, i); range.setEnd(n, j);
      const rs = range.getClientRects(); if (!rs.length) continue;
      if (rs.length === 1 || Math.abs(rs[0].top - rs[rs.length - 1].top) < 1) { const r = rs.length === 1 ? rs[0] : range.getBoundingClientRect(); if (r.width > 0 && r.height > 0) piece(c, st, n, i, j, r, sp); continue; }
      let a = i, top = null, p = i, box = null;
      const end = (b) => { if (box && b > a) piece(c, st, n, a, b, box, b === j ? sp : ""); };
      for (const ch of m[0]) {
        range.setStart(n, p); range.setEnd(n, p + ch.length); const q = range.getClientRects(), r = q[q.length - 1];
        if (r && r.width) { if (top != null && Math.abs(r.top - top) > 2) { end(p); a = p; box = null; } top = r.top; box = box ? new DOMRect(Math.min(box.left, r.left), r.top, Math.max(box.right, r.right) - Math.min(box.left, r.left), r.height) : r; }
        p += ch.length;
      }
      end(j);
    }
  }
  function marker(li, cs, c, ops0, rect) {
    const type = cs.listStyleType; if (type === "none") return;
    const f = c.ops.slice(ops0).find((o) => o.text), z = parseFloat(cs.fontSize), st = styleOf(win.getComputedStyle(li, "::marker").fontSize ? cs : cs);
    const lh = parseFloat(cs.lineHeight) || z * 1.2, top = rect.top + parseFloat(cs.paddingTop) + (lh - z * 1.15) / 2;
    const y = f && f.a - rect.top < lh * 3 ? f.a + (f.b - f.a) * st.asc : top + z * 0.93, x = rect.left + parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), inside = cs.listStylePosition === "inside", col = st.col;
    if (/^(disc|circle|square|disclosure)/.test(type)) {
      const d = z * 0.34, bx = inside ? x + z * 0.1 : x - z * 0.55 - d, by = y - z * 0.34 - d / 2, r = Array(8).fill(d / 2);
      if (type === "circle") return push(c, { a: by, b: by + d, x0: bx, x1: bx + d, d: (oy) => `q ${rgb(col, "RG")}${f2(z * 0.05)} w ${roundPath(bx, by - oy, d, d, r)}S Q\n` });
      return box(c, bx, by, d, d, col, type === "disc" ? r : null);
    }
    let v = 1; const L = li.parentElement;
    if (L?.localName === "ol") { const all = [...L.children].filter((e) => e.localName === "li"); if (!L.vals) { L.vals = new Map(); const step = L.reversed ? -1 : 1; let q = L.hasAttribute("start") ? L.start : L.reversed ? all.length : 1; for (const e of all) { if (e.hasAttribute("value")) q = e.value; L.vals.set(e, q); q += step; } } v = L.vals.get(li) ?? 1; }
    const s = (type.startsWith('"') ? type.slice(1, -1) : (type === "decimal-leading-zero" ? String(v).padStart(2, "0") : /alpha|latin/.test(type) ? alpha(v) : /roman/.test(type) ? roman(v) : String(v))) + (type.startsWith('"') ? "" : "."), txt = /^upper/.test(type) ? s.toUpperCase() : s;
    g.font = st.css; const w = g.measureText(txt).width, mx = inside ? x : x - w - z * 0.35;
    if ([...txt].every((q) => K.set.has(q.codePointAt(0)))) { flush(); push(c, { a: y - z * 0.8, b: y + z * 0.2, x0: mx, x1: mx + w, al: col[3], text: true, c: true, font: st.font, d: (oy) => textOp(st, [{ s: txt + " ", x: mx, w }], mx, y - oy) }); } else textPic(c, st, txt, mx, y, w, y - z * 0.8, y + z * 0.2);
  }
  function control(e, cs, c, r) {
    const type = e.type, z = parseFloat(cs.fontSize);
    if (type === "hidden") return;
    if (type === "checkbox" || type === "radio") {
      const d = Math.min(r.width, r.height), x = r.left, y = r.top, k = [0.2, 0.2, 0.2, 1], rr = Array(8).fill(type === "radio" ? d / 2 : 1.5);
      push(c, { a: y, b: y + d, x0: x, x1: x + d, d: (oy) => `q ${rgb(k, "RG")}1 w ${roundPath(x + 0.5, y + 0.5 - oy, d - 1, d - 1, rr)}S Q\n` });
      if (e.checked) type === "radio" ? box(c, x + d / 4, y + d / 4, d / 2, d / 2, k, Array(8).fill(d / 4)) : push(c, { a: y, b: y + d, x0: x, x1: x + d, d: (oy) => `q ${rgb(k, "RG")}1.6 w ${f2(x + d * 0.22)} ${f2(y + d * 0.52 - oy)} m ${f2(x + d * 0.42)} ${f2(y + d * 0.72 - oy)} l ${f2(x + d * 0.78)} ${f2(y + d * 0.28 - oy)} l S Q\n` });
      return;
    }
    const v = e.localName === "select" ? e.selectedOptions[0]?.text : e.value || e.placeholder; if (!v || type === "color" || type === "range" || type === "file" || type === "password") return;
    const st = styleOf(cs), mid = /^(submit|button|reset)$/.test(type), lines = e.localName === "textarea" ? v.split("\n") : [v], lh = z * 1.25;
    g.font = st.css; let y = e.localName === "textarea" ? r.top + parseFloat(cs.paddingTop) + z : r.top + r.height / 2 + z * 0.35;
    for (const l of lines) { const w = g.measureText(l).width, x = mid ? r.left + (r.width - w) / 2 : r.left + parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth); if (l.trim()) { if ([...l].every((q) => K.set.has(q.codePointAt(0)))) word({ ...c }, st, l, x, y, w, y - z, y + z * 0.3); else textPic(c, st, l, x, y, w, y - z, y + z * 0.3); } y += lh; }
    flush();
  }
  function svgSource(e) {
    const c = e.cloneNode(true), A = [e, ...e.querySelectorAll("*")], B = [c, ...c.querySelectorAll("*")];
    A.forEach((a, i) => { const cs = win.getComputedStyle(a); for (const p of ["fill", "stroke", "stroke-width", "stroke-dasharray", "stroke-linecap", "stroke-linejoin", "opacity", "fill-opacity", "stroke-opacity", "font-family", "font-size", "font-weight", "font-style", "text-anchor", "color", "display", "visibility", "stop-color", "stop-opacity", "dominant-baseline"]) { const v = cs.getPropertyValue(p); if (v) B[i].style?.setProperty(p, v); } });
    const r = e.getBoundingClientRect(); c.setAttribute("width", r.width); c.setAttribute("height", r.height); c.setAttribute("xmlns", "http://www.w3.org/2000/svg"); c.style.margin = "0"; c.style.transform = "none";
    return new XMLSerializer().serializeToString(c);
  }

  /** Simple drawings (plain paths and lines) stay as lines and curves; anything else becomes a sharp picture. */
  function vector(svg, c) {
    const all = [...svg.querySelectorAll("*")], list = all.filter((q) => q.localName !== "g"); if (!list.length || list.length > 400 || list.some((q) => !/^(path|line)$/.test(q.localName) || (q.localName === "path" && /[^MLCQAZ\d\s.,e+-]/.test(q.getAttribute("d") || "x")))) return false;
    const out = [];
    for (const q of list) {
      const s = win.getComputedStyle(q); if (/url/.test(s.fill + s.stroke + s.markerEnd + s.markerStart) || +s.opacity < 1) return false; const m = q.getScreenCTM(); if (!m) return false;
      const T = (x, y) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f], A = (k) => parseFloat(q.getAttribute(k)) || 0, segs = q.localName === "line" ? [["M", A("x1"), A("y1")], ["L", A("x2"), A("y2")]] : [...q.getAttribute("d").matchAll(/([MLCQAZ])([^MLCQAZ]*)/g)].flatMap((g) => { const v = (g[2].match(/[+-]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?/g) || []).map(Number), n = { M: 2, L: 2, C: 6, Q: 4, A: 7, Z: 0 }[g[1]]; if (!n) return [["Z"]]; const r = []; for (let i = 0; i + n <= v.length; i += n) r.push([i && g[1] === "M" ? "L" : g[1], ...v.slice(i, i + n)]); return r; });
      const o = []; let x = 0, y = 0, sx = 0, sy = 0, lo = Infinity, hi = -Infinity, le = Infinity, ri = -Infinity; const pt = (a, b) => { const p = T(a, b); lo = Math.min(lo, p[1]); hi = Math.max(hi, p[1]); le = Math.min(le, p[0]); ri = Math.max(ri, p[0]); return p; }, curve = (...v) => o.push(["c", ...pt(v[0], v[1]), ...pt(v[2], v[3]), ...pt(v[4], v[5])]);
      for (const [k, ...v] of segs) {
        if (k === "M") { o.push(["m", ...pt(...v)]); [sx, sy] = v; } else if (k === "L") o.push(["l", ...pt(...v)]); else if (k === "C") curve(...v); else if (k === "Q") curve(x + (2 / 3) * (v[0] - x), y + (2 / 3) * (v[1] - y), v[2] + (2 / 3) * (v[0] - v[2]), v[3] + (2 / 3) * (v[1] - v[3]), v[2], v[3]); else if (k === "Z") { o.push(["h"]); x = sx; y = sy; continue; }
        else for (const b of arc(x, y, ...v)) curve(...b);
        [x, y] = v.slice(-2);
      }
      const f = s.fill === "none" ? null : color(s.fill), st = s.stroke === "none" ? null : color(s.stroke), z = Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)), w = parseFloat(s.strokeWidth) * z, dash = s.strokeDasharray === "none" ? "" : `[${s.strokeDasharray.split(/[, ]+/).map((d) => f2(parseFloat(d) * z)).join(" ")}] 0 d `; if ((f && f[3] < 1) || (st && st[3] < 1)) return false; if (!f && !st) continue;
      const how = f && st ? "B" : f ? "f" : "S", star = s.fillRule === "evenodd" && f ? "*" : "", pad = st ? w : 0;
      out.push({ a: lo - pad, b: hi + pad, x0: le - pad, x1: ri + pad, c: true, d: (oy) => `q ${f ? rgb(f, "rg") : ""}${st ? rgb(st, "RG") + f2(w) + " w " + dash : ""}${o.map(([k, ...v]) => v.map((n, i) => f2(i % 2 ? n - oy : n)).join(" ") + " " + k).join(" ")} ${how}${star} Q\n` });
    }
    for (const q of out) push(c, q); return true;
  }

  async function walk(e, up) {
    if (++done % 40 === 0 && performance.now() - t0 > 60) { prog(0.1 + (0.4 * done) / total, "Reading the layout"); await tick(); t0 = performance.now(); }
    const tag = e.localName; if (/^(head|style|title|script|datalist|option|optgroup|noframes|br|wbr|source|track|map|param)$/.test(tag)) return;
    const cs = win.getComputedStyle(e), disp = cs.display; if (disp === "none") return;
    let c = up;
    const pos = cs.position !== "static", zi = pos && cs.zIndex !== "auto" ? +cs.zIndex : 0, op = +cs.opacity;
    const dl = cs.textDecorationLine;
    if (zi || op < 1 || (dl && dl !== "none")) { c = { ...c, z: c.z + zi, al: c.al * op, deco: dl && dl !== "none" ? [...c.deco, { l: dl, c: color(cs.textDecorationColor) }] : c.deco }; if (zi) zUsed = true; }
    if (e.hasAttribute("data-pg")) c = { ...c, pg: e.getAttribute("data-pg") };
    if (c.deco.length && disp === "inline-block") c = { ...c, deco: [] };
    if (cs.transform !== "none" && disp !== "inline" && !e.untransformed) {
      const m = /matrix\(([^)]+)\)/.exec(cs.transform)?.[1].split(",").map(Number), [ox, oy0] = cs.transformOrigin.split(" ").map(parseFloat), out = e.getBoundingClientRect(), was = e.style.transform, pr = e.style.getPropertyPriority("transform");
      if (m && Math.abs(m[0] * m[3] - m[1] * m[2]) > 1e-6) {
        e.style.setProperty("transform", "none", "important"); e.untransformed = true; flush();
        const r = e.getBoundingClientRect(), g2 = { ...c, ops: [], clip: null, grp: true, al: 1, z: 0 }, a0 = res.atoms.length, k0 = keep;
        await walk(e, g2); flush(); res.atoms.length = Math.min(a0, res.atoms.length); keep = k0;
        e.untransformed = false; e.style.removeProperty("transform"); if (was) e.style.setProperty("transform", was, pr);
        if (out.height <= H) atom(out.top, out.bottom);
        const X = r.left + ox, Y = r.top + oy0;
        if (g2.ops.length) push(c, { a: out.top, b: out.bottom, x0: out.left, x1: out.right, c: true, kids: g2.ops, d: (oy) => { const y = Y - oy; return `q ${m.slice(0, 4).map(f4).join(" ")} ${f2(X + m[4] - m[0] * X - m[2] * y)} ${f2(y + m[5] - m[1] * X - m[3] * y)} cm\n${g2.ops.map((q) => wrap(q, oy)).join("")}Q\n`; } });
        return;
      }
    }
    const shown = cs.visibility === "visible", inl = disp === "inline" && tag !== "img" && tag !== "svg", cont = disp === "contents";
    if (e.id && !c.grp) res.ids.set(e.id, e.getBoundingClientRect().top); if (tag === "a" && e.name) res.ids.set(e.name, e.getBoundingClientRect().top);
    let r = null;
    if (!inl && !cont) {
      r = e.getBoundingClientRect();
      if (!inl && e !== body && e !== root) {
        if (!c.grp) {
          if (/^(page|always|left|right|recto|verso|all)$/.test(cs.breakBefore)) res.forced.push(r.top);
          if (/^(page|always|left|right|recto|verso|all)$/.test(cs.breakAfter)) res.forced.push(r.bottom);
          if ((tag === "tr" && r.height < H * 0.5) || (/^avoid/.test(cs.breakInside) && r.height <= H)) atom(r.top, r.bottom);
          if (disp === "table") { const h = e.tHead; if (h) { const q = h.getBoundingClientRect(); if (q.height < H / 3 && q.height) { e.head = { a: r.top, b: r.bottom, ht: q.top, hb: q.bottom, h: q.height }; res.tables.push(e.head); } } }
          if (/^(p|li)$/.test(tag)) { const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2; if (r.height > lh * 2.5 && r.height < H * 3) { res.atoms.push([r.top, r.top + lh * 1.9 + parseFloat(cs.paddingTop)], [r.bottom - lh * 1.9 - parseFloat(cs.paddingBottom), r.bottom]); } }
        }
      }
      if (disp === "table-header-group" && e.parentElement?.head) c = { ...c, th: e.parentElement.head };
    }
    if (shown && !cont) {
      const bg = color(cs.backgroundColor), img = cs.backgroundImage, collapse = disp === "table-cell" && cs.borderCollapse === "collapse", bw = cs.borderTopWidth !== "0px" || cs.borderRightWidth !== "0px" || cs.borderBottomWidth !== "0px" || cs.borderLeftWidth !== "0px", skipTable = disp === "table" && cs.borderCollapse === "collapse";
      if (e === root || e === body) { if (bg[3] && !res.bg) res.bg = bg; }
      else if (bg[3] || img !== "none" || bw) {
        flush();
        const rs = r ? [r] : [...e.getClientRects()];
        rs.forEach((q, i) => {
          if (!q.width || !q.height) return;
          const rd = radii(cs, q.width, q.height);
          if (bg[3]) box(c, q.left, q.top, q.width, q.height, bg, rd);
          if (img !== "none") background(c, cs, img, q, rd);
          if (bw && !skipTable) borders(c, cs, q.left, q.top, q.width, q.height, collapse, i === 0, i === rs.length - 1);
        });
      }
    }
    if (tag === "a" && !c.grp) {
      const h = (e.getAttribute("href") || "").trim();
      if (/^(https?:|mailto:|tel:)/i.test(h) || /^#./.test(h)) { const one = e.querySelector("img,svg"); for (const q of one ? [one.getBoundingClientRect(), ...e.getClientRects()] : e.getClientRects()) if (q.width && q.height) res.links.push({ h, x: q.left, y: q.top, w: q.width, b: q.bottom }); }
    }
    if (tag === "img" || tag === "svg" || (tag === "input" && e.type === "image")) {
      if (!shown || !r.width || !r.height) return; flush();
      const L0 = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth), T0 = parseFloat(cs.paddingTop) + parseFloat(cs.borderTopWidth), x = r.left + L0, y = r.top + T0, w = r.width - L0 - parseFloat(cs.paddingRight) - parseFloat(cs.borderRightWidth), h = r.height - T0 - parseFloat(cs.paddingBottom) - parseFloat(cs.borderBottomWidth);
      if (w <= 0 || h <= 0) return; if (r.height <= H) atom(r.top, r.bottom);
      const rd = radii(cs, w, h), path = rd && ((oy) => roundPath(x, y - oy, w, h, rd));
      if (tag === "svg" && vector(e, c)) return;
      if (tag === "svg") { const s = svgSource(e); pic(c, `s|${f2(w)}|${f2(h)}|${s}`, { svg: s }, x, y, w, h, { path }); return; }
      if (!e.naturalWidth) { if (e.alt) { const st = styleOf(cs); g.font = st.css; const tw = g.measureText(e.alt).width; if ([...e.alt].every((q) => K.set.has(q.codePointAt(0)))) word(c, st, e.alt, x, y + st.size, tw, y, y + st.size * 1.2); flush(); } return; }
      let iw = w, ih = h, ix = x, iy = y; const fit = cs.objectFit;
      if (fit === "contain" || fit === "cover" || fit === "scale-down" || fit === "none") { const q = fit === "none" ? 1 : Math[fit === "cover" ? "max" : "min"](w / e.naturalWidth, h / e.naturalHeight), z = fit === "scale-down" ? Math.min(1, q) : q; iw = e.naturalWidth * z; ih = e.naturalHeight * z; ix = x + (w - iw) / 2; iy = y + (h - ih) / 2; }
      const c2 = fit === "cover" || fit === "none" ? { ...c, clip: meet(c.clip, [x, y, x + w, y + h]) } : c;
      pic(c2, "i|" + e.currentSrc, { url: e.currentSrc }, ix, iy, iw, ih, { path });
      return;
    }
    if (/^(input|select|textarea)$/.test(tag)) { if (shown) { if (r.height <= H) atom(r.top, r.bottom); control(e, cs, c, r); } return; }
    if (tag === "canvas" || tag === "math" && !e.textContent) return;
    if (r && e !== body && e !== root && (cs.overflowX !== "visible" || cs.overflowY !== "visible")) c = { ...c, clip: meet(c.clip, [r.left + parseFloat(cs.borderLeftWidth), r.top + parseFloat(cs.borderTopWidth), r.right - parseFloat(cs.borderRightWidth), r.bottom - parseFloat(cs.borderBottomWidth)]) };
    const n0 = c.ops.length; let st = null;
    if (r) flush();
    for (const n of e.childNodes) {
      if (n.nodeType === 3) { if (!shown) continue; if (/\S/.test(n.data)) text(n, c, (st ||= styleOf(cs))); else if (run) { const w = run.words[run.words.length - 1]; if (!w.s.endsWith(" ")) w.s += " "; } }
      else if (n.nodeType === 1) await walk(n, c);
    }
    if (r) flush();
    if (disp === "list-item" && shown) marker(e, cs, c, n0, r);
    if (!c.grp && r && (/^h[1-6]$/.test(tag) || tag === "thead" || tag === "caption" || tag === "dt" || e.hasAttribute("data-keep")) && r.height < H / 2) keep = keep && keep.b >= r.top - 60 ? { a: keep.a, b: r.bottom } : { a: r.top, b: r.bottom };
  }
  function background(c, cs, img, q, rd) {
    const path = rd && ((oy) => roundPath(q.left, q.top - oy, q.width, q.height, rd));
    if (/gradient\(/.test(img)) { const cv = gradient(img, q.width, q.height); if (cv) pic(c, `g|${img}|${f2(q.width)}|${f2(q.height)}`, { canvas: cv }, q.left, q.top, q.width, q.height, { path, op: { c: false } }); return; }
    const m = /^url\("?(.*?)"?\)$/.exec(img); if (!m || !/^(data|blob):/.test(m[1])) return;
    // The size is known only once the picture is read, so the box is worked out at drawing time.
    const key = "i|" + m[1], sz = cs.backgroundSize, rep = !/no-repeat/.test(cs.backgroundRepeat), at = cs.backgroundPosition.split(" ");
    if (!res.pics.has(key)) res.pics.set(key, { url: m[1], w: q.width, h: q.height });
    push(c, { a: q.top, b: q.bottom, x0: q.left, x1: q.right, pic: key, d(oy) {
      const p = K.pics.get(key); if (!p) return ""; let w = p.nw, h = p.nh;
      if (sz === "cover" || sz === "contain") { const z = Math[sz === "cover" ? "max" : "min"](q.width / w, q.height / h); w *= z; h *= z; }
      else if (sz !== "auto") { const [a, b = "auto"] = sz.split(" "), v = (t, d) => (t.endsWith("%") ? (parseFloat(t) / 100) * d : t === "auto" ? null : parseFloat(t)), A = v(a, q.width), B = v(b, q.height), z = w / h; w = A ?? (B ?? h) * z; h = B ?? w / z; }
      const off = (t, d) => (t?.endsWith("%") ? (parseFloat(t) / 100) * d : parseFloat(t) || 0), x0 = q.left + off(at[0], q.width - w), y0 = q.top + off(at[1], q.height - h); let s = `q ${path ? path(oy) : `${f2(q.left)} ${f2(q.top - oy)} ${f2(q.width)} ${f2(q.height)} re `}W n `;
      const nx = rep ? Math.min(200, Math.ceil(q.width / w) + 1) : 1, ny = rep ? Math.min(200, Math.ceil(q.height / h) + 1) : 1;
      for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) s += `q ${f2(w)} 0 0 ${f2(-h)} ${f2(x0 + i * w)} ${f2(y0 + j * h + h - oy)} cm /${p.name} Do Q `;
      return s + "Q\n";
    } });
  }
  await walk(root, { ops: res.ops, z: 0, al: 1, clip: null, deco: [], th: null });
  flush();
  if (zUsed) res.ops = res.ops.map((o, i) => [o, i]).sort((a, b) => a[0].z - b[0].z || a[1] - b[1]).map((x) => x[0]);
  return res;
}
const meet = (a, b) => (a ? [Math.max(a[0], b[0]), Math.max(a[1], b[1]), Math.min(a[2], b[2]), Math.min(a[3], b[3])] : b);
const wrap = (o, oy, band) => {
  let s = o.d(oy); if (!s) return "";
  if (o.al < 1) s = `/A${Math.round(o.al * 100)} gs ` + s;
  if (o.clip) s = `${f2(o.clip[0])} ${f2(o.clip[1] - oy)} ${f2(o.clip[2] - o.clip[0])} ${f2(o.clip[3] - o.clip[1])} re W n ` + s;
  if (band) s = band + s;
  return o.al < 1 || o.clip || band ? `q ${s}Q\n` : s;
};

/* ---------- Page breaks ---------- */
function paginate(r, H) {
  const ops = r.ops, end = ops.reduce((m, o) => Math.max(m, o.b), 0), atoms = r.atoms.filter((a) => a[1] - a[0] <= H + EPS && a[1] > a[0]).sort((a, b) => a[0] - b[0]);
  const forced = [...new Set(r.forced)].sort((a, b) => a - b), byTop = ops.map((o) => o.a).sort((a, b) => a - b), pages = [];
  const below = (arr, v, f = (x) => x) => { let lo = 0, hi = arr.length; while (lo < hi) { const m = (lo + hi) >> 1; if (f(arr[m]) < v) lo = m + 1; else hi = m; } return lo; };
  const reach = []; { const s = [...ops].sort((a, b) => a.a - b.a); let m = -1e9; for (const o of s) reach.push((m = Math.max(m, o.b))); }
  const content = ops.filter((o) => o.c).map((o) => [o.a, o.b]).sort((a, b) => a[0] - b[0]);
  let y = Math.min(0, byTop[0] ?? 0), head = null, clean = true;
  while (y < end - EPS || !pages.length) {
    const i = below(byTop, y - EPS), crossing = i > 0 && reach[i - 1] > y + EPS, nf = forced.find((f) => f > y + EPS) ?? Infinity;
    if (!crossing && !clean) { const nx = byTop[i] ?? end; if (nx > y) y = Math.min(nx, nf); if (y === nf) { clean = true; continue; } }
    if (clean && nf < Infinity && !crossing && (byTop[i] ?? end) >= nf - EPS) { y = nf; continue; }
    if (y >= end - EPS && pages.length) break;
    if (pages.length && !clean && end - y < H / 2 && nf === Infinity && !content.some((c) => c[1] > y + EPS)) break;
    head = r.tables.find((t) => t.hb <= y + EPS && t.b > y + 4 && t.a < y - EPS) || null;
    const sh = head ? head.h : 0, lim = y + H - sh; let y1 = lim;
    clean = nf <= lim + EPS;
    if (clean) y1 = nf;
    else if (lim < end - EPS) {
      for (let again = true; again; ) { again = false; for (let j = below(atoms, y1 - EPS, (a) => a[0]) - 1; j >= 0 && atoms[j][0] > y + EPS; j--) if (atoms[j][1] > y1 + EPS) { y1 = atoms[j][0]; again = true; } }
    }
    pages.push({ y, y1, sh, head }); y = y1;
  }
  return pages;
}

async function resolvePics(doc, K, idoc, pics, prog) {
  const { P } = K; let i = 0, t0 = performance.now();
  for (const [key, s] of pics) {
    i++; if (performance.now() - t0 > 60) { prog(0.5 + (0.3 * i) / pics.size, "Adding pictures"); await tick(); t0 = performance.now(); }
    if (K.pics.has(key)) continue;
    const p = { name: "I" + K.n++, turn: 1 };
    try {
      if (s.text != null) {
        const { st } = s, z = st.size, k = Math.min(4, 300 / z), cv = K.cv?.ownerDocument === idoc ? K.cv : (K.cv = idoc.createElement("canvas"));
        let g = (K.cg = cv.getContext("2d", { willReadFrequently: true }));
        const set = () => { g.font = st.css.replace(/([\d.]+)px/, (m, v) => v * k + "px"); if (st.ls && "letterSpacing" in g) g.letterSpacing = st.ls * k + "px"; };
        set(); const w = g.measureText(s.text).width; cv.width = Math.min(8000, Math.ceil(w + z * k * 0.4)); cv.height = Math.ceil(z * k * 2); set();
        g.fillStyle = `rgb(${st.col.slice(0, 3).map((v) => Math.round(v * 255))})`; g.fillText(s.text, z * k * 0.2, z * k * 1.35);
        Object.assign(p, { ref: embedCanvas(doc, P, cv, g), w: cv.width / k, h: cv.height / k, dx: z * 0.2, dy: z * 1.35 });
      } else if (s.canvas) p.ref = embedCanvas(doc, P, s.canvas);
      else if (s.svg) p.ref = await fromUrl(doc, P, URL.createObjectURL(new Blob([s.svg], { type: "image/svg+xml" })), s, true);
      else {
        const b = await urlBytes(s.url), svg = b[0] === 0x3c || (b[0] === 0xef && b[3] === 0x3c);
        if (svg) p.ref = await fromUrl(doc, P, URL.createObjectURL(new Blob([b], { type: "image/svg+xml" })), s, true);
        else { const im = await embedPic(doc, b); p.ref = im.ref; p.turn = jpegTurn(b); p.nw = p.turn > 4 ? im.height : im.width; p.nh = p.turn > 4 ? im.width : im.height; }
        if (svg) { p.nw = s.w; p.nh = s.h; }
      }
      K.pics.set(key, p);
    } catch (e) { console.warn("Picture left out", e); }
  }
}
async function fromUrl(doc, P, url, s) { try { return embedCanvas(doc, P, await raster(url, s.w, s.h)); } finally { URL.revokeObjectURL(url); } }

const fresh = () => ({ F: new Map(), X: new Map(), A: new Set() });
const noter = (K, used) => function note(o) { if (o.font) used.F.set(o.font.name, (o.font.f).ref); if (o.pic) { const p = K.pics.get(o.pic); if (p) used.X.set(p.name, p.ref); } if (o.al < 1) used.A.add(Math.round(o.al * 100)); o.kids?.forEach(note); };
function resources(P, ctx, used, into = ctx.obj({})) {
  const put = (k, m) => { let d = into.lookup(P.PDFName.of(k)); if (!d) into.set(P.PDFName.of(k), (d = ctx.obj({}))); for (const [n, v] of m) d.set(P.PDFName.of(n), v); };
  put("Font", used.F); put("XObject", used.X); put("ExtGState", [...used.A].map((a) => ["A" + a, ctx.obj({ ca: a / 100, CA: a / 100 })]));
  return into;
}
/** Draw the headers and footers, now that the number of pages is known. */
export async function finish(doc) {
  const K = await kit(doc), { P } = K, ctx = doc.context; K.total = doc.getPageCount();
  for (const f of Object.values(K.fonts)) f.f ||= await f.get();
  for (const { page, b, n, PH } of K.later.splice(0)) {
    const used = fresh(), note = noter(K, used); K.page = n;
    const s = `q ${PX} 0 0 ${-PX} ${f2(b.x)} ${f2(PH - b.y)} cm\n` + b.r.ops.map((o) => (note(o), wrap(o, 0))).join("") + "Q\n", C = P.PDFName.of("Contents");
    resources(P, ctx, used, page.node.lookup(P.PDFName.of("Resources")));
    const was = page.node.get(C), arr = was instanceof P.PDFArray ? was.asArray() : [was]; page.node.set(C, ctx.obj([...arr, ctx.register(ctx.flateStream(s))]));
  }
  return doc;
}

async function emit(doc, K, r, pages, { k, PW, PH, mg, prog, bands }) {
  const { P } = K, base = doc.getPageCount(), ctx = doc.context, buckets = pages.map(() => []), at = (y) => { let lo = 0, hi = pages.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (pages[m].y <= y + EPS) lo = m; else hi = m - 1; } return lo; };
  const heads = new Map();
  for (const o of r.ops) {
    if (o.th) { if (!heads.has(o.th)) heads.set(o.th, []); heads.get(o.th).push(o); }
    if (o.text) buckets[at((o.a + o.b) / 2)].push(o); else for (let i = at(o.edge ? o.a - EPS : o.a), j = Math.max(i, at(o.b - EPS * 2)); i <= j; i++) buckets[i].push(o);
  }
  for (const f of Object.values(K.fonts)) f.f ||= await f.get();
  const refs = []; let t0 = performance.now();
  K.pageOf = (id) => { const y = r.ids.get(id); return y == null ? "" : base + at(y) + 1; };
  for (let i = 0; i < pages.length; i++) {
    const pg = pages[i], used = fresh(), oy = pg.y - pg.sh;
    const note = noter(K, used); K.page = base + i + 1;
    const L0 = -mg[3] / k, band = `${f2(L0)} ${f2(pg.sh - 0.5)} ${f2(PW / k)} ${f2(pg.y1 - pg.y + 1)} re W n `, parts = [];
    if (r.bg && r.bg.slice(0, 3).some((v) => v < 1)) parts.push(`${rgb(r.bg, "rg")}0 0 ${f2(PW)} ${f2(PH)} re f\n`);
    parts.push(`q ${f4(k)} 0 0 ${f4(-k)} ${f2(mg[3])} ${f2(PH - mg[0])} cm\n`);
    if (pg.head) for (const o of heads.get(pg.head) || []) { note(o); parts.push(wrap(o, pg.head.ht)); }
    for (const o of buckets[i]) { note(o); parts.push(wrap(o, oy, !o.text && (o.a < pg.y - EPS || o.b > pg.y1 + EPS) ? band : "")); }
    parts.push("Q\n");
    const page = doc.addPage([PW, PH]), first = !i;
    page.node.set(P.PDFName.of("Resources"), resources(P, ctx, used));
    page.node.set(P.PDFName.of("Contents"), ctx.register(ctx.flateStream(parts.join(""))));
    for (const w of ["header", "footer"]) { const b = first && bands[w + "first"] !== undefined ? bands[w + "first"] : bands[w + "all"]; if (b) K.later.push({ page, b, n: base + i + 1, PH }); }
    refs.push(page);
    if (performance.now() - t0 > 60) { prog(0.8 + (0.2 * i) / pages.length, `Writing page ${i + 1} of ${pages.length}`); await tick(); t0 = performance.now(); }
  }
  for (const l of r.links) {
    const i = at((l.y + l.b) / 2), pg = pages[i], Y = (y) => PH - mg[0] - (y - pg.y + pg.sh) * k, a = { Type: "Annot", Subtype: "Link", Rect: [mg[3] + l.x * k, Y(l.b), mg[3] + (l.x + l.w) * k, Y(l.y)].map((v) => Math.round(v * 100) / 100), Border: [0, 0, 0] };
    if (l.h[0] === "#") { let id = l.h.slice(1); try { id = decodeURIComponent(id); } catch {} const y = r.ids.get(id); if (y == null) continue; const j = at(y); a.Dest = [refs[j].ref, "XYZ", null, PH - mg[0] - (y - pages[j].y + pages[j].sh) * k + 4, null]; }
    else a.A = { Type: "Action", S: "URI", URI: P.PDFString.of(encodeURI(l.h).replace(/%25/g, "%").replace(/([()\\])/g, "\\$1")) };
    refs[i].node.addAnnot(ctx.register(ctx.obj(a)));
  }
}

/** footer: text with {page} and {pages}, centred in the bottom margin. */
export async function addFooter(doc, text, { size = 9, bottom = 42 } = {}) {
  const ps = doc.getPages();
  for (let i = 0; i < ps.length; i++) {
    const t = text.replace(/\{page\}/g, i + 1).replace(/\{pages\}/g, ps.length), o = { size, color: "#555555" };
    await drawLine(doc, ps[i], t, { ...o, x: (ps[i].getWidth() - (await measure(doc, t, o))) / 2, y: Math.max(8, bottom / 2 - size / 3) });
  }
}
export async function newDoc(title) { const { PDFDocument } = await L.lib(), d = await PDFDocument.create(); if (title) d.setTitle(title); d.setCreator("PDFBachat"); return d; }
export async function htmlToPdf(html, o = {}) {
  const doc = await newDoc(o.title);
  await addHtml(doc, html, { ...o, footer: o.footer?.at != null ? o.footer : null });
  await finish(doc);
  if (typeof o.footer === "string") await addFooter(doc, o.footer, { bottom: Array.isArray(o.margin) ? o.margin[2] : o.margin });
  return savePdf(doc);
}

/* ---------- Page options shared by the tools that make PDFs ---------- */
export const SIZES = { a4: [595.28, 841.89], letter: [612, 792], legal: [612, 1008], a3: [841.89, 1190.55], a5: [419.53, 595.28] };
const SIZE_NAMES = [["a4", "A4"], ["letter", "Letter"], ["legal", "Legal"], ["a3", "A3"], ["a5", "A5"]], MARGINS = { none: 0, narrow: 28.35, normal: 56.7, wide: 85 };
/** o: {size, orient: false | "auto" | "portrait", margin, doc: true offers what the file says, numbers} */
export const pageOpts = ({ size = "a4", orient = "portrait", margin = "normal", doc = false, numbers = false } = {}) => [
  { id: "size", label: "Page size", type: "select", def: doc ? "doc" : size, options: [...(doc ? [["doc", "As in the file"]] : []), ...SIZE_NAMES] },
  ...(orient ? [{ id: "orient", label: "Page direction", type: "select", def: orient, options: [...(orient === "auto" ? [["auto", "Automatic"]] : []), ["portrait", "Portrait"], ["landscape", "Landscape"]], show: (v) => v.size !== "doc" }] : []),
  { id: "margin", label: "Margins", type: "select", def: doc ? "doc" : margin, options: [...(doc ? [["doc", "As in the file"]] : []), ["none", "None"], ["narrow", "Narrow, 1 cm"], ["normal", "Normal, 2 cm"], ["wide", "Wide, 3 cm"]] },
  { id: "numbers", label: "Page numbers", type: "check", def: numbers },
];
/** Those options -> {size, margin, footer} for htmlToPdf. */
export function pageOf(v, o = {}) {
  let size = SIZES[v.size] || o.size || SIZES.a4; const land = v.size === "doc" ? null : v.orient === "landscape" || (v.orient === "auto" && o.landscape);
  if (land) size = [size[1], size[0]];
  const m = MARGINS[v.margin], margin = m == null ? [...(o.margin || Array(4).fill(MARGINS.normal))] : Array(4).fill(m);
  if (v.numbers) margin[2] = Math.max(margin[2], 34);
  return { size, margin, footer: v.numbers ? "{page} / {pages}" : null };
}
