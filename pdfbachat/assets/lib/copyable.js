// Can the text of a PDF be copied? Finds letters that come out wrong, by their signs and by reading a few lines of the picture, and repairs known mix-ups in pasted text. The page: broken.js.
import { L, el, openJs, content, upright, drawn, render, canvasOf, ocr, UserError, ISO, langFiles, langOrder, startLangs, undrawn } from "./core.js";
import { clean } from "./words.js";

const count = (s, re) => (s.match(re) || []).length, norm = (n) => String(n || "").replace(/[^A-Za-z0-9]/g, "");
export const letters = (s) => count(s, /[\p{L}\p{N}]/gu);
/** Signs that no text should hold: boxes, private signs, control codes and numbers without a letter. */
export const BAD = /[\uFFFD\uE000-\uF8FF\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F-\u009F\u{F0000}-\u{10FFFF}\p{Cn}]/u;
/** Fonts made of small pictures and formula signs. Their odd signs are meant to be there. */
const PICS = /symbol|dingbat|wingding|webding|awesome|icon|emoji|bullet|^([A-Z]{6}\+)?(cm(sy|ex|mi)|msam|msbm|mtextra|mtsy|math|stix)/i;

/* ---------- Known mix-ups ---------- */
const tables = {}, table = (enc) => (tables[enc] ||= new Map([...new TextDecoder(enc).decode(Uint8Array.from({ length: 128 }, (_, i) => i + 128))].map((c, i) => [c, i + 128]))), utf8 = new TextDecoder("utf-8", { fatal: true });
/** UTF-8 that was read in an older way: "Ã©" for "é". */
function unmix(s, enc) {
  if (enc === "windows-1252") s = s.replace(/à¥(?=à[¤¥]|\s|$)/g, "à¥\u008d"); // a sign that is lost on the way, in nearly every Hindi text
  const t = table(enc), c = [...s], high = c.filter((x) => x > "\x7f").length, b = c.map((x) => t.get(x)); let out = "", n = 0, used = 0, odd = 0;
  for (let i = 0; i < c.length; i++) {
    const a = enc === "windows-1252" && /[ÇÉÊËÍÎÏÑÓÔÖÚÛÜ]/.test(c[i]) && /[A-Z]/.test(c[i - 1] || "") ? 0 : b[i], k = a >= 0xc2 && a < 0xe0 ? 1 : a >= 0xe0 && a < 0xf0 ? 2 : a >= 0xf0 && a < 0xf5 ? 3 : 0, q = k ? b.slice(i + 1, i + 1 + k) : [];
    if (k === 1 && c[i + 1] === " " && enc === "windows-1252" && /[ÃÂÐ]/.test(c[i])) { q[0] = 0xa0; if (c[i] === "Ã" && /[\p{L}\d]/u.test(c[i + 2] || "")) { out += "à "; n++; used++; i++; continue; } } // the hard space inside turned into a plain one
    if (k > 1 && enc === "windows-1252") q.forEach((x, j) => { if (c[i + 1 + j] === " " && (q[j + 1] || a > 0xe0)) q[j] = 0xa0; });
    if (k && q.length === k && q.every((x) => x >= 0x80 && x < 0xc0)) try { out += utf8.decode(Uint8Array.of(a, ...q)); n++; used += k + 1; if (!/[ÃÂâ]/.test(c[i])) odd++; i += k; continue; } catch { /* not a letter */ }
    out += c[i];
  }
  return odd && (used < high * 0.6 || (enc === "ibm866" && !/[\u2500-\u259f]|\p{Ll}\p{Lu}/u.test(s))) ? { text: s, n: 0 } : { text: out.replace(/\u00a0/g, " "), n };
}
// The most used letters of a script, to tell a right guess from a wrong one.
const OLD = [["windows-1251", "оеаинтсрвлкмдпуя"], ["windows-1253", "αοιετσνηυρπκμλςάίό"], ["windows-1256", "اليمنوتربهةدسعف"], ["windows-1255", "יוהלאתרבשמנדחםע"], ["windows-874", "านรอกเงมยลวดทสตะป"]];
const share = (s, set) => { const l = s.toLowerCase().match(/\p{L}/gu) || []; return l.length ? l.filter((c) => set.includes(c)).length / l.length : 0; };
function older(s) {
  const l = s.match(/[^\x00-\x7F]/g) || []; if (l.length < 4 || l.filter((c) => /[\u0080-\u00ff\u0192\u02c6\u02dc\u2013-\u203a\u20ac\u2122\u0152\u0153\u0160\u0161\u0178\u017d\u017e]/.test(c)).length < l.length || l.length < letters(s) * 0.6) return null;
  const t = table("windows-1252"); let best = null;
  for (const [enc, set] of OLD) { const d = new TextDecoder(enc), x = [...s].map((c) => (t.has(c) ? d.decode(Uint8Array.of(t.get(c))) : c)).join(""), v = share(x, set) * (enc === "windows-1253" && !/[ά-ώ]/i.test(x.replace(/[α-ω]/gi, "")) ? 0.7 : 1); if (v > (best?.v || 0.55) && !x.includes("\uFFFD")) best = { v, text: x }; }
  return best;
}
// Pairs of letters that nearly every language in Latin letters is full of. Real text has them in a third of its places or more, a mix-up in a tenth.
const PAIRS = new Set("th he in er an re on at en nd ti es or te of ed is it al ar st to nt ng se ha as ou io le ve co me de hi ri ro ic ne ea ra ce li ch ll be ma si om ur el la no ie di ge un em da nd ne ka ki ni ta va po na wa ja ia sa mi so ui qu lo il ol ei au us ut im".split(" "));
export const like = (s) => { const w = s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().match(/[a-z]+/g) || []; let n = 0, hit = 0; for (const x of w) for (let i = 1; i < x.length; i++) { n++; if (PAIRS.has(x[i - 1] + x[i])) hit++; } return n ? hit / n : 0; };
/** Every letter moved by the same step: "7KH TXLFN" for "The quick". Common when a file forgot to say which letter a shape is. */
function moved(s) {
  if (letters(s) < 14 || count(s, /[^\x00-\x7e\s]/g) > s.length * 0.1) return null; const was = like(s); let best = null; if (was > 0.3) return null;
  const go = (x, cost = 0) => { const v = like(x) - cost - count(x, /[[\]\\^_`{|}~@]|\d(?=\p{L})|\p{L}(?=\d)/gu) / x.length; const w = v * (letters(x) / (count(x, /\S/g) || 1)); if (v > Math.max(0.33, was + 0.2) && w > (best?.v || 0)) best = { v: w, text: x }; };
  for (let k = -31; k < 32; k++) if (k) { const x = s.replace(/[\x01-\x08\x0b\x0c\x0e-\x7e]/g, (c) => { if (c === " ") return c; const n = c.charCodeAt(0) + k; return n > 31 && n < 127 ? String.fromCharCode(n) : "\u0001"; }); if (!x.includes("\u0001")) go(x); }
  for (let k = 1; k < 26; k++) go(s.replace(/[a-z]/gi, (c) => { const a = c < "a" ? 65 : 97; return String.fromCharCode(((c.charCodeAt(0) - a + k) % 26) + a); }), 0.01);
  return best;
}
/** Pasted text -> {text, n: signs changed} when it is a known mix-up, else null. */
export function mend(s, all = true) {
  let t = s, n = 0;
  for (let k = 0; k < 3 && (!k || /[ÃÂâ]/.test(t)); k++) { const r = (k ? ["windows-1252"] : ["windows-1252", "windows-1251", "macintosh", "ibm866"]).map((e) => unmix(t, e)).sort((a, b) => b.n - a.n)[0]; if (!r.n) break; t = r.text; n += r.n; }
  if (!all) return n ? { text: t, n } : null;
  const put = (re, f) => { t = t.replace(re, (x) => { try { const y = f(x); if (y !== x) n++; return y; } catch { return x; } }); };
  put(/[\uFB00-\uFB06]/g, (x) => x.normalize("NFKC")); put(/\uF001/g, () => "fi"); put(/\uF002/g, () => "fl");
  put(/&(#\d{2,7}|#x[\da-f]{2,6}|[a-z]{2,8}\d?);/gi, (x) => { const a = el("textarea"); a.innerHTML = x; return a.value; });
  put(/(%[\da-f]{2}){2,}/gi, decodeURIComponent); put(/(=[\dA-F]{2}){2,}/g, (x) => decodeURIComponent(x.replace(/=/g, "%"))); put(/\\u[\da-f]{4}/gi, (x) => String.fromCharCode(parseInt(x.slice(2), 16)));
  if (!n) { const r = older(t) || moved(t); if (r) return { text: r.text, n: letters(t) }; }
  return n ? { text: t, n } : null;
}

/* ---------- Signs of wrong letters ---------- */
const SCRIPTS = ["Latin", "Greek", "Coptic", "Cyrillic", "Armenian", "Hebrew", "Arabic", "Devanagari", "Bengali", "Gurmukhi", "Gujarati", "Oriya", "Tamil", "Telugu", "Kannada", "Malayalam", "Sinhala", "Georgian", "Ethiopic"].map((n) => [n, new RegExp(`\\p{Script=${n}}`, "u"), new RegExp(`\\p{Script=${n}}`, "gu")]);
/** Languages the reader has, by script. */
export const READS = { Latin: "eng", Cyrillic: "rus", Arabic: "ara", Han: "chi_sim", Japanese: "jpn", Hangul: "kor", Devanagari: "hin", Bengali: "ben", Gujarati: "guj", Tamil: "tam", Telugu: "tel", Kannada: "kan" };
export const script = (s) => {
  const han = count(s, /\p{Script=Han}/gu), kana = count(s, /[\p{Script=Hiragana}\p{Script=Katakana}]/gu); // Japanese mixes its own letters with Chinese ones
  return [...SCRIPTS.map(([n, , g]) => [count(s, g), n]), [han + kana, kana * 8 > han ? "Japanese" : "Han"], [count(s, /\p{Script=Hangul}/gu), "Hangul"]].sort((a, b) => b[0] - a[0]).filter((x) => x[0])[0]?.[1] || "";
};
/** Short words that stand in nearly every sentence of a language in Latin letters. */
const OFTEN = Object.entries({ eng: "the and of to in is that for", spa: "el los las del una por con que en y se", fra: "le les des est une dans pour que et du la au", deu: "der die und das ist nicht ein mit den von zu", por: "os uma não para com do da em que as no ao", ita: "il che della di per non sono gli una del e", nld: "het een van en dat niet de is op te", pol: "i w na się nie jest z do oraz są", tur: "ve bir bu için ile olarak de da olan", ind: "yang dan di untuk dengan ini dari pada adalah", vie: "và của là cho không các có được một trong" }).map(([k, w]) => [k, new Set(w.split(" "))]);
/** The language of a text, as a code of the reader. "" when it cannot be told. */
export function tongue(s) {
  const sc = script(s); if (sc === "Cyrillic") return count(s, /[іїєґ]/gi) > letters(s) * 0.01 ? "ukr" : "rus"; if (sc !== "Latin") return READS[sc] || "";
  const own = (re) => count(s.normalize("NFC"), re) > letters(s) * 0.02; if (own(/[ơưăđ\u1EA0-\u1EF9]/gi)) return "vie"; if (own(/[ğşıİ]/g)) return "tur"; if (own(/[ąęłśżźń]/gi)) return "pol";
  const w = s.toLowerCase().normalize("NFC").match(/[\p{L}\p{M}]+/gu) || [], l = OFTEN.map(([k, set]) => [w.filter((x) => set.has(x)).length, k]).sort((a, b) => b[0] - a[0]); return w.length > 7 && l[0][0] > w.length * 0.08 && l[0][0] > l[1][0] * 1.2 ? l[0][1] : "";
}
/** Latin letters that hardly look like any language. Only a hint: codes and short names look like this too. 0 to 1 */
export function odd(s) {
  const all = (s.match(/\S+/g) || []).filter((w) => !/:\/\/|@|www\./.test(w)), ws = all.flatMap((w) => w.match(/\p{Script=Latin}[\p{Script=Latin}\p{M}]{3,}/gu) || []).filter((w) => w !== w.toUpperCase() || all.length > 12); if (count(s, /\p{Script=Latin}/gu) < 12) return 0;
  const bare = ws.map((w) => w.normalize("NFD").replace(/\p{M}/gu, "")), dumb = bare.filter((w) => !/[aeiouyæœøıə]/i.test(w)).length, jump = ws.filter((w) => /\p{Ll}\p{Lu}+\p{Ll}/u.test(w)).length, signs = all.filter((w) => /[\p{L}][!"#$%*+<=>?[\\\]^`{|}~]+[\p{L}]/u.test(w)).length, acc = count(s, /[À-ÿ]/g) / Math.max(1, letters(s));
  if (!all.length) return 0;
  return Math.min(1, (ws.length > 3 ? (dumb + jump) / ws.length : 0) + (signs / all.length) * 1.5 + (acc > 0.5 ? 1 : 0) + (ws.length < all.length * 0.1 && count(s, /[!-/:-@[-`{-~]/g) > letters(s) ? 1 : 0));
}
const INDIC = /[\u0900-\u0DFF]/, JUNK = /[\u0900-\u0DFF][!"#$%&*+<=>@^~][\u0900-\u0DFF]|([\u093E-\u094D])\1/u;
/** Do the letters of one font come out wrong? Looks only at the text. */
export function signs(name, s) {
  if (PICS.test(name)) return false; const all = s.match(/\S+/g) || []; let box = 0, chars = 0, sum = 0, mix = 0, runs = 0;
  for (const w of all) {
    sum += w.length;
    // A private sign that stands alone is a bullet or a small picture. Inside a word it is a lost letter.
    if (BAD.test(w)) { const q = [...w]; let run = 0, hit = false; for (const [i, c] of q.entries()) { run = BAD.test(c) ? run + 1 : 0; if (run > 2 || (run && (/\p{L}/u.test(q[i - 1] || "") || /\p{L}/u.test(q[i + 1] || "")))) hit = true; } if (hit) { box++; chars += w.length; } }
    for (const r of w.match(/[\p{L}\p{M}]{2,}/gu) || []) { runs++; const k = SCRIPTS.filter(([, re]) => re.test(r)).map((x) => x[0]); if (k.length > 1 && !(k.length === 2 && k[0] === "Latin" && k[1] === "Greek" && r.length < 5)) { mix++; if (!k.includes("Latin")) chars += r.length; } }
    if (INDIC.test(w) && JUNK.test(w)) { mix++; }
  }
  return (box > 2 && box > all.length * 0.01) || (chars > 3 && chars > sum * 0.12) || (mix > 2 && mix > runs * 0.08);
}

/* ---------- Comparing with the picture ---------- */
const flat = (s) => { s = s.toLowerCase().replace(/[łøßđıæœ]/g, (c) => ({ ł: "l", ø: "o", ß: "ss", đ: "d", ı: "i", æ: "ae", œ: "oe" })[c]); if (/\p{Script=Latin}/u.test(s)) s = s.normalize("NFKD").replace(/\p{M}/gu, ""); return s.normalize("NFC").replace(/[^\p{L}\p{M}\p{N}]/gu, ""); };
/** How alike two lines are, 0 to 1, letter by letter. */
export function alike(a, b) {
  a = flat(a).slice(0, 200); b = flat(b).slice(0, 200); if (!a || !b) return 0; let p = Array.from({ length: b.length + 1 }, (_, i) => i);
  for (let i = 1; i <= a.length; i++) { const q = [i]; for (let j = 1; j <= b.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); p = q; } return 1 - p[b.length] / Math.max(a.length, b.length);
}
/** One text reader for the page. It would wait for ever on a language that did not load, so those are fetched first. */
let eng = null;
export const drop = () => { const e = eng; eng = null; e?.w.then((w) => w.terminate(), () => {}); };
export async function reader(langs, tell) {
  langs = langOrder(langs); if (eng) eng.tell = tell; if (eng?.langs === langs) return eng.w; await langFiles(langs);
  const old = eng, e = (eng = { langs, tell }); e.w = old ? old.w.then(async (w) => { await w.reinitialize(langs); w.langs = langs; return w; }) : ocr(langs, (p) => e.tell?.(p)); e.w.catch(() => { if (eng === e) eng = null; }); return e.w;
}

/* ---------- Looking at a file ---------- */
/** The words of a page in lines: [{s, x, x2, y, size, its}], in the view where they read upright. */
function linesOf(its) {
  const ls = []; let l = null;
  for (const i of its) {
    if (l && Math.abs(i.y - l.y) < l.size * 0.35 && i.ang === l.ang && Math.max(i.x - l.x2, l.x - i.x - i.w) < Math.max(l.size, i.size) * 2.5) { l.its.push(i); l.s += i.s; if (i.s.trim()) { l.x = Math.min(l.x, i.x); l.x2 = Math.max(l.x2, i.x + i.w); l.size = Math.max(l.size, i.size); } } else if (i.s.trim()) ls.push((l = { its: [i], s: i.s, x: i.x, x2: i.x + i.w, y: i.y, size: i.size, ang: i.ang }));
    if (i.eol) l = null;
  }
  // Lines from right to left: the pieces in reading order, whichever order they were drawn in. Numbers and Latin words inside keep theirs.
  for (const l of ls) if (count(l.s, RTL) > letters(l.s) / 2) { const q = [...l.its].sort((a, b) => b.x - a.x), o = []; let k = 0; while (k < q.length) { let e = k; if (!q[k].s.match(RTL) && q[k].s.trim()) while (q[e + 1] && !q[e + 1].s.match(RTL)) e++; while (e > k && !q[e].s.trim()) e--; o.push(...q.slice(k, e + 1).reverse()); k = e + 1; } l.its = o; l.s = o.map((x) => x.s).join(""); }
  return ls;
}
const RTL = /[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/g;
/** Loose dots and strokes that belong to a joined letter, whose real text is noted beside it. */
async function noted(pg) {
  const t = await pg.getTextContent({ includeMarkedContent: true }), st = [], on = new Set(), off = new Set();
  for (const x of t.items) if (x.type === "beginMarkedContentProps") st.push(x.tag === "Span" && !x.id); else if (x.type === "beginMarkedContent") st.push(false); else if (x.type === "endMarkedContent") st.pop(); else for (const c of x.str || "") if (BAD.test(c)) (st.includes(true) ? on : off).add(c);
  return off.size ? [] : [...on];
}
async function page(raw, i, fonts) {
  const pg = await upright(raw), vp = pg.getViewport({ scale: 1 }), v = vp.transform, its = []; let t = await content(pg);
  // Joined letters often have their real text noted beside them. Readers that copy use that note, so it counts here too.
  if (t.items.some((x) => /[\u0590-\u08FF\u0E00-\u109F\u1780-\u17FF\uFB1D-\uFEFF]/.test(x.str) || BAD.test(x.str))) t = await content(pg, true);
  for (const x of t.items) {
    if (!x.str) { if (x.hasEOL && its.length) its.at(-1).eol = true; continue; } const m = x.transform, a = v[0] * m[0] + v[2] * m[1], b = v[1] * m[0] + v[3] * m[1], ang = Math.round((Math.atan2(b, a) * 18) / Math.PI);
    its.push({ s: x.str, x: v[0] * m[4] + v[2] * m[5] + v[4], y: v[1] * m[4] + v[3] * m[5] + v[5], w: x.width, size: Math.hypot(v[0] * m[2] + v[2] * m[3], v[1] * m[2] + v[3] * m[3]) || 10, ang, eol: x.hasEOL, id: x.fontName });
  }
  const rtl = its.map((x) => x.s).join(""); if (BAD.test(rtl) && rtl.match(RTL)) for (const c of await noted(pg)) for (const x of its) x.s = x.s.split(c).join("");
  // The names of the fonts come with the drawing orders.
  if (its.some((x) => !fonts.names[x.id])) { await pg.getOperatorList(); for (const x of its) if (!fonts.names[x.id]) { let f; try { f = pg.commonObjs.get(x.id); } catch { /* not there */ } fonts.names[x.id] = f?.isType3Font ? "Type3" : f?.name || x.id; } }
  for (const x of its) {
    x.f = fonts.names[x.id];
    // Arabic and Hebrew kept as drawn shapes come in the order of drawing. Other readers turn them round, so this one does too.
    x.s = undrawn(x.s);
  }
  const p = { i, w: vp.width, h: vp.height, rot: vp.rotation, its, lines: linesOf(its), n: letters(its.map((x) => x.s).join("")), state: "good" };
  for (const l of p.lines) for (const x of l.its) { const f = (fonts.by[x.id] ||= { name: x.f, s: [], at: [] }); f.s.push(x.s, x.eol ? "\n" : ""); }
  for (const l of p.lines) { let k = 0; if (l.ang) continue; while (k < l.its.length) { let e = k; while (l.its[e + 1]?.id === l.its[k].id) e++; const q = l.its.slice(k, e + 1), s = q.map((x) => x.s).join(""), n = letters(s), f = fonts.by[l.its[k].id]; if (n > 5 && s.length < 150) { f.at.push({ i, s, n: Math.min(n, 45), box: { x: Math.min(...q.map((x) => x.x)), x2: Math.max(...q.map((x) => x.x + x.w)), y: l.y, size: l.size } }); if (f.at.length > 60) f.at = f.at.sort((a, b) => b.n - a.n).slice(0, 20); } k = e + 1; } }
  if (p.n < 120) {
    const d = await drawn(pg), A = p.w * p.h, cover = d.pics.reduce((s, q) => s + Math.max(0, q.x2 - q.x) * Math.max(0, q.y2 - q.y), 0) / A;
    if (p.n < 4) p.state = cover > 0.2 || d.shapes.length > 30 || (cover > 0.02 && !p.n) ? "pic" : its.some((x) => x.s.trim()) ? "good" : "empty";
    else if (cover > 0.55 && (await outside(pg, p)) > 0.6) p.state = "pic";
  }
  return p;
}
/** The share of the dark marks of a page that lies outside its text. */
async function outside(pg, p) {
  const c = await render(pg, { width: 500 }), k = c.scale, g = c.getContext("2d"), d = clean(c) && g.getImageData(0, 0, c.width, c.height).data; let all = 0, out = 0;
  const on = new Uint8Array(c.width * c.height); for (const x of p.its) for (let y = Math.max(0, Math.floor((x.y - x.size) * k)); y < Math.min(c.height, (x.y + x.size * 0.35) * k); y++) on.fill(1, y * c.width + Math.max(0, Math.floor(x.x * k)), y * c.width + Math.max(0, Math.min(c.width, Math.ceil((x.x + x.w) * k))));
  for (let i = 0; i < on.length; i++) if (d[i * 4] < 120) { all++; if (!on[i]) out++; } c.width = 0; return all ? out / all : 0;
}
/** A piece of a page as a picture. pg: seen with rotation rot. */
export async function cut(pg, rot, { x, x2, y, size }, scale) {
  const c = await render(pg, { scale, rotation: rot }), k = c.scale, a = Math.max(0, (x - size * 0.35) * k), t = Math.max(0, (y - size * 1.15) * k), w = Math.min(c.width - a, (x2 - x + size * 0.7) * k), h = Math.min(c.height - t, size * 1.42 * k), o = el("canvas"); o.width = Math.max(1, w); o.height = Math.max(1, h);
  const g = o.getContext("2d", { willReadFrequently: true }); g.fillStyle = "#fff"; g.fillRect(0, 0, o.width, o.height); g.drawImage(c, a, t, w, h, 0, 0, w, h); c.width = c.height = 0; return o;
}
/** Reads up to two lines of each font from the picture and compares. Marks f.bad. */
async function compare(doc, fonts, set) {
  const todo = [], twins = new Map();
  for (const f of Object.values(fonts.by)) {
    if (f.bad || PICS.test(f.name)) continue; const key = f.name + "|" + f.text; if (twins.has(key)) { twins.get(key).push(f); continue; } twins.set(key, []); const sc = script(f.text), lang = sc === "Cyrillic" ? tongue(f.text) : READS[sc]; if (!lang || letters(f.text) < 6) continue; const l = f.at.filter((a) => script(a.s) === sc).sort((a, b) => b.n - a.n), one = l[0], two = l.find((a) => a.i !== one.i && a.n > 14) || l[1]; if (one) todo.push({ f, lang, odd: Math.max(odd(f.text), sc !== "Latin" ? 0 : moved(f.text) ? 0.6 : like(f.text) < 0.2 ? 0.35 : 0), at: [one, two].filter(Boolean), key });
  }
  todo.sort((a, b) => b.odd - a.odd || letters(b.f.text) - letters(a.f.text)); const sure = todo.filter((t) => t.odd > 0.3).length, list = [...todo.slice(0, Math.min(40, sure)), ...todo.slice(sure, sure + 20)].sort((a, b) => (a.lang < b.lang ? -1 : a.lang > b.lang ? 1 : 0)); let done = 0;
  for (const t of list) {
    set(done++ / list.length); let wrong = 0, right = false;
    const w = await reader(t.lang); await w.setParameters({ tessedit_pageseg_mode: "7", user_defined_dpi: "200" });
    for (const a of t.at) {
      const pg = await doc.getPage(a.i + 1), rot = (await upright(pg)).getViewport({ scale: 1 }).rotation, c = clean(await cut(pg, rot, a.box, Math.min(6, Math.max(2, 34 / a.box.size)))), { data } = await w.recognize(c, {}, { text: true }), read = data.text || "", n = letters(read), conf = data.confidence || 0; c.width = 0;
      const same = alike(a.s, read), fixed = mend(a.s, false); if (fixed?.n > 1 && alike(fixed.text, read) > same && conf > 50) { wrong = 2; break; }
      if (same >= 0.6) { right = true; t.f.ok = same > 0.85 && !BAD.test(t.f.text); break; }
      if (n >= letters(a.s) * 0.35 && conf > 62) { wrong++; t.f.latin = true; t.f.read = (t.f.read || "") + " " + read; } else if (t.odd > 0.3) wrong++; else right = true;
    }
    if (!right && wrong) t.f.bad = true;
  }
  // A file put together from many has the same font many times. Those that were not read follow the ones that were.
  for (const t of todo) if (!list.includes(t) && t.odd > 0.3 && list.some((x) => x.f.bad && x.f.name === t.f.name)) t.f.bad = true;
  for (const t of todo) if (t.f.bad) for (const f of twins.get(t.key)) f.bad = true;
}
/** Without the picture: so far from any language that it can hardly be right. */
const guessBad = (name, s) => !PICS.test(name) && letters(s) > 60 && script(s) === "Latin" && ((odd(s) > 0.55 && like(s) < 0.25) || !!moved(s));
/** Only the text, a few pages, no reading of the picture. For the line on other pages. */
export async function quick(bytes, most = 6) {
  const d = await openJs(bytes), fonts = { names: {}, by: {} }, n = d.numPages, ix = [...new Set(Array.from({ length: Math.min(most, n) }, (_, i) => Math.floor((i * n) / Math.min(most, n))))];
  try { for (const i of ix) { const pg = await d.getPage(i + 1); await page(pg, i, fonts); pg.cleanup(); } return Object.values(fonts.by).some((f) => { const s = f.s.join(""); return signs(f.name, s) || guessBad(f.name, s); }); } finally { await d.loadingTask.destroy(); }
}
/** Looks at every page of an open file. -> {pages, blind: the picture could not be compared, langs: first guess} */
export async function look(doc, set) {
  const fonts = { names: {}, by: {} }, pages = [], n = doc.numPages; let blind = false;
  for (let i = 0; i < n; i++) { set((i / n) * 0.6, n > 1 ? `Looking at page ${i + 1} of ${n}` : "Looking at the page"); const pg = await doc.getPage(i + 1); pages.push(await page(pg, i, fonts)); pg.cleanup(); }
  for (const f of Object.values(fonts.by)) { f.text = f.s.join(""); f.bad = signs(f.name, f.text); }
  try { await compare(doc, fonts, (p) => set(0.6 + p * 0.4, "Comparing the text with the picture")); } catch (e) { if (!(e instanceof UserError)) throw e; blind = true; for (const f of Object.values(fonts.by)) f.bad ||= guessBad(f.name, f.text); }
  for (const p of pages) if (p.state === "good") { const bad = p.its.filter((x) => fonts.by[x.id].bad), k = letters(bad.map((x) => x.s).join("")) + count(bad.map((x) => x.s).join(""), new RegExp(BAD, "gu")); p.bad = new Set(bad.map((x) => x.f)); if (k > 3) p.state = "bad";
    // Where most of a page is wrong, its few words in other fonts are not trusted either, unless the picture said the same.
    if (k > 3 && k > p.n * 0.6) for (const x of p.its) if (!fonts.by[x.id].ok && !PICS.test(x.f)) p.bad.add(x.f); }
  for (const p of pages) if (p.state === "bad") p.fix = known(p);
  const isBad = Object.values(fonts.by).filter((f) => f.bad), good = Object.values(fonts.by).filter((f) => !f.bad).map((f) => f.text).join(" "), info = (await doc.getMetadata().catch(() => null))?.info?.Language || "";
  for (const p of pages) p.lines.sort((a, b) => worth(b, p) - worth(a, p));
  return { pages, blind, lang: info.split("-")[0].toLowerCase(), langs: guess(isBad, good, info) };
}
/** A page whose wrong text is a mix-up that can be undone in the text itself, without its picture. -> what read() in retext.js gives, or null */
function known(p) {
  const wrong = (x) => p.bad.has(x.f), words = []; let n = 0, gone = 0;
  for (const l of p.lines) {
    const q = l.its.filter(wrong), s = q.map((x) => x.s).join(""); if (!s.trim()) continue; if (l.ang) return null; const r = mend(s, false), t = (r?.text || s).normalize("NFC").replace(/([\u00c2-\u00df]|[\u00e0-\u00ef][\u0080-\u00bf\u0152-\u017e\u02c6\u02dc\u2013-\u2122])\uFFFD/g, () => { gone++; return "\uFFFD"; }); n += r?.n || 0;
    if (BAD.test(t.replace(/\uFFFD/g, "")) || /[ÃÂâÄÅ][\u0080-\u00bf\u0152-\u017e\u02c6\u02dc\u2013-\u2122]/.test(t)) return null; // some of it is lost for good
    const box = [...s], at = []; let k = 0; for (const x of q) { const c = [...x.s]; c.forEach((_, i) => at.push([x.x + (x.w * i) / c.length, x.x + (x.w * (i + 1)) / c.length])); } if (!box.length) continue;
    const line = { x0: l.x, x1: l.x2, y0: l.y - l.size * 0.8, y1: l.y + l.size * 0.22 }, len = [...t].length, own = []; for (const m of t.matchAll(/\S+/g)) { k = [...t.slice(0, m.index)].length; const a = Math.min(at.length - 1, Math.floor((k / len) * at.length)), b = Math.min(at.length - 1, Math.max(a, Math.ceil(((k + [...m[0]].length) / len) * at.length) - 1)); own.push({ s: m[0], x0: at[a][0], x1: Math.max(at[a][0] + 1, at[b][1]), y0: line.y0, y1: line.y1, line, conf: 100 }); }
    if (own.length) own.at(-1).last = true; words.push(...own);
  }
  // A few letters may be lost for good. They stay a \uFFFD, and the person is told. With many of them the picture is the better way.
  return n > 1 && gone < n * 0.15 && words.length ? { rot: p.rot, scale: 1, words, n: letters(words.map((w) => w.s).join("")), conf: 100, ok: true, fix: true, gone } : null;
}
const worth = (l, p) => { const s = l.its.filter((x) => p.bad?.has(x.f) || !p.bad?.size).map((x) => x.s).join(""), n = s.replace(/\s/g, "").length; return l.ang ? -1 : Math.min(n, 40) - (n > 90 ? 20 : 0) + (BAD.test(s) ? 5 : 0); };
function guess(bad, good, info) {
  const s = new Set(), rest = (good + bad.map((f) => f.text).join(" ")).replace(/\p{Script=Latin}/gu, ""), sc = READS[script(rest)] === "rus" ? tongue(rest) : READS[script(rest)], add = (l) => l && s.add(l), short = (x) => ISO[x.split("-")[0].toLowerCase()];
  add(short(info)); if (sc !== "eng" && !(sc === "hin" && s.has("mar"))) add(sc); for (const f of bad) add(/krut|devlys|chanakya|shusha|shivaji|mangal|nirmala|devanagari/i.test(f.name) ? "hin" : /bamini|tamil|latha/i.test(f.name) ? "tam" : null);
  // A known mix-up, such as Russian kept in an old way, tells the language once it is put right.
  for (const f of bad) { const m = mend(f.text.slice(0, 1500)), k = m && tongue(m.text); if (k && k !== "eng" && m.text !== f.text) add(k); }
  // Latin letters: the words say which language it is, else the languages of the browser do.
  const words = tongue(good + " " + bad.map((f) => f.read || "").join(" ")), mine = startLangs().filter((k) => k !== "eng"), latin = (k) => OFTEN.some((x) => x[0] === k);
  if (!s.size) { if (latin(words)) add(words); else if (bad.some((f) => f.latin)) add(mine.find(latin)); else if (bad.length) return s; else mine.forEach(add); } s.add("eng"); return s; // wrong letters of an unknown language: the person has to say which one it is
}

/* ---------- The line on other pages ---------- */
/** A button that passes a file on to that page. bytes: () => its bytes */
export const toCheck = (name, bytes, label) => el("button.lnk", { type: "button", onclick: async (e) => { const b = e.currentTarget; b.disabled = true; const { handTo, toast } = await import("./ui.js"); try { await handTo(document.documentElement.dataset.base + "broken-letters/", [{ name, blob: new Blob([await bytes()], { type: "application/pdf" }) }]); } catch { toast("This browser could not pass the file on. Open “Fix garbled copied text” and add it there."); b.disabled = false; } } }, label);
let turn = 0;
/** Says so before `at` when the text of the first of these PDFs looks broken. Quiet in every other case. */
export async function hint(files, at) {
  const me = ++turn, host = at.parentNode; host?.querySelectorAll(".bl-hint").forEach((n) => n.remove()); const l = files.filter((f) => f.pdf).slice(0, 5);
  for (const f of l) {
    if (f.odd == null) f.odd = await quick(f.bytes).catch(() => false); if (me !== turn) return; if (!f.odd) continue; if (!at.isConnected) return;
    at.before(el("p.note.bl-hint", { role: "status" }, `Some letters of “${f.name}” come out wrong when copied. `, toCheck(f.name, () => f.bytes, "Check the letters"))); return;
  }
}
