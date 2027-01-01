// The languages the text reader knows, in the order people see them, and small rules for writing without spaces (Chinese, Japanese) and from right to left (Arabic).
const ALL = [
  ["eng", "en", "English", "English"], ["spa", "es", "Spanish", "Español"], ["fra", "fr", "French", "Français"], ["deu", "de", "German", "Deutsch"], ["por", "pt", "Portuguese", "Português"], ["ita", "it", "Italian", "Italiano"], ["nld", "nl", "Dutch", "Nederlands"], ["pol", "pl", "Polish", "Polski"], ["tur", "tr", "Turkish", "Türkçe"],
  ["ind", "id", "Indonesian", "Bahasa Indonesia"], ["vie", "vi", "Vietnamese", "Tiếng Việt"], ["rus", "ru", "Russian", "Русский"], ["ukr", "uk", "Ukrainian", "Українська"], ["ara", "ar", "Arabic", "العربية"], ["chi_sim", "zh", "Chinese, simplified", "简体中文"], ["jpn", "ja", "Japanese", "日本語"], ["kor", "ko", "Korean", "한국어"],
  ["hin", "hi", "Hindi", "हिन्दी"], ["mar", "mr", "Marathi", "मराठी"], ["ben", "bn", "Bengali", "বাংলা"], ["guj", "gu", "Gujarati", "ગુજરાતી"], ["tam", "ta", "Tamil", "தமிழ்"], ["tel", "te", "Telugu", "తెలుగు"], ["kan", "kn", "Kannada", "ಕನ್ನಡ"],
];
const pick = (k) => Object.fromEntries(ALL.map((x) => [x[0], x[k]]));
export const LANGS = pick(2), CODE = pick(1), ISO = Object.fromEntries(ALL.map((x) => [x[1], x[0]]));
const OWN = pick(3), INDIA = /^(hin|mar|ben|guj|tam|tel|kan)$/;
/** "Español (Spanish)" */
export const langName = (k) => (OWN[k] === LANGS[k] ? OWN[k] : `${OWN[k]} (${LANGS[k]})`);
/** The name in its own writing. */
export const langOwn = (k) => OWN[k];
/** What the reading file of a language weighs, for people who pay for data. */
const MB = { ara: 1.7, ben: 1.4, chi_sim: 1.7, deu: 1.3, eng: 3.0, fra: 0.7, guj: 1.2, hin: 1.4, ind: 1.2, ita: 1.7, jpn: 2.0, kan: 1.9, kor: 1.6, mar: 2.0, nld: 3.0, pol: 2.6, por: 1.4, rus: 2.7, spa: 2.1, tam: 1.4, tel: 1.7, tur: 2.1, ukr: 2.1, vie: 1.4 };
export const langSize = (k) => `${MB[k]} MB`;
/** Where English is read as well, it is often taken for these letters. So these can also be chosen alone. */
const ALONE = ["ara", "kor"];

/* ---------- Which come first ---------- */
const LK = "pb-ocr-lang", known = (v) => String(v || "").split("+").filter((k) => LANGS[k]);
const last = () => { try { return known(localStorage.getItem(LK)); } catch { return []; } };
export const keepLang = (v) => { try { localStorage.setItem(LK, v); } catch { /* blocked */ } };
/** The language of a browser setting such as "es-MX". Traditional Chinese is not among those that can be read. */
export const fromTag = (t) => { const [a, ...b] = String(t || "").toLowerCase().split("-"); return a === "zh" && b.some((x) => /^(hant|tw|hk|mo)$/.test(x)) ? undefined : ISO[a === "in" ? "id" : a]; };
const own = () => [...new Set((navigator.languages || [navigator.language]).map(fromTag).filter(Boolean))];
/** Codes to start with: what was used last, or else the first language of the browser, always with English. */
export const startLangs = () => { const l = last(); return l.length ? l : [...new Set([own()[0], "eng"])].filter(Boolean); };
/** All codes: the last one used, those of the browser and English, then the rest by name. -> [first ones, rest] */
export function sorted() {
  const first = [...new Set([...last().filter((k) => k !== "eng"), ...own(), "eng"])], by = new Intl.Collator("en");
  return [first, Object.keys(LANGS).filter((k) => !first.includes(k)).sort((a, b) => by.compare(OWN[a], OWN[b]))];
}
/** One list to choose from, each with English: [[value, label, group]]. before: values as "eng+hin", else "hin+eng". only: codes to offer. */
export function langOptions({ before, only } = {}) {
  const mix = (k) => (k === "eng" ? k : before ? "eng+" + k : k + "+eng"), [a, b] = sorted().map((l) => l.filter((k) => !only || only.includes(k)));
  const row = (g) => (k) => [[mix(k), langName(k) + (k === "eng" ? "" : " + English"), g], ...(ALONE.includes(k) ? [[k, langName(k), g]] : [])]; return [...a.flatMap(row("First choices")), ...b.flatMap(row("More languages"))];
}
/** The value of that list to start with. */
export function langStart(o) { const s = startLangs(), k = s.find((x) => x !== "eng") || "eng", l = langOptions(o); return (l.find(([v]) => known(v).sort().join() === [...new Set(s)].sort().join()) || l.find(([v]) => known(v).includes(k)) || ["eng"])[0]; }
/** The order the reader wants. The Indian files alone misread digits, above all 1, so English leads them. The others know digits, and read their own letters best when they lead. */
export function langOrder(v) { const l = [...new Set(String(v).split("+"))], lead = l.filter((k) => k !== "eng" && !INDIA.test(k)); return [...lead, ...(l.includes("eng") ? ["eng"] : []), ...l.filter((k) => INDIA.test(k))].join("+"); }

/** Hindi alone loses most numbers with a 1 in them: "14" comes out as "4" or as nothing. So the Indian languages are always read together with English. */
export const withDigits = (v) => { const l = String(v).split("+"); return langOrder(l.some((k) => INDIA.test(k)) ? v + "+eng" : v); };

/* ---------- Writing without spaces ---------- */
const FULL = "\\p{Script=Han}\\p{Script=Hiragana}\\p{Script=Katakana}\\u3001-\\u303F\\u30FB\\u30FC\\uFF01-\\uFF65", CJK = new RegExp(`[${FULL}]`, "u"), NEAR = /[\p{Nd}\p{P}\p{S}]/u;
export const cjk = (s) => CJK.test(s);
/** What stands between two pieces of a line, or between two lines: nothing in Chinese and Japanese, else a space. */
export function glue(a, b) { const x = a.match(/\S(?=\s*$)/u)?.[0] || "", y = b.match(/\S/u)?.[0] || "", p = CJK.test(x), q = CJK.test(y); return (p && q) || (p && NEAR.test(y)) || (q && NEAR.test(x)) ? "" : " "; }
/** Takes out the spaces the reader puts between Chinese and Japanese letters. Other text comes back as it was. */
export const unspace = (s) => (CJK.test(s) ? s.replace(/(\S) +(?=(\S))/gu, (m, a, b) => (glue(a, b) ? m : a)) : s);
/** Length of a text in narrow letters: a Chinese, Japanese or Korean one is as wide as two and says as much. */
export const breadth = (s) => s.length + (s.match(/[\u3001-\u30FF\p{Script=Han}\p{Script=Hangul}\uFF01-\uFF60]/gu)?.length || 0);

/* ---------- Right to left ---------- */
const R = /[\u0590-\u065F\u066A-\u06EF\u06FA-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]/, RG = new RegExp(R, "g");
export const hasRtl = (s) => R.test(s);
/** Does the line start from the right? Its first letter says so, as in every browser with dir="auto". */
export const startsRtl = (s) => R.test(/\p{L}/u.exec(s)?.[0] || "");
/** The paper people have: Letter in the United States, Canada, Mexico, the Philippines and the other countries that use it, A4 everywhere else. The language alone is not enough, as many browsers elsewhere say en-US. */
/** The way of writing a day with its month in letters: "January 1, 2027" in the United States, Canada and the Philippines, "1 January 2027" elsewhere. */
export const dayWay = (() => { try { return /^(US|CA|PH)$/.test(new Intl.Locale(navigator.language).region || "") ? "en-US" : "en-GB"; } catch { return "en-GB"; } })();
export const paperHere = () => { try { return /^(US|CA|MX|PH|CO|CL|VE|CR|GT|PA|SV|DO|NI|PR)$/.test(new Intl.Locale(navigator.language).region || "") && /^(America|US|Canada)\/|^Pacific\/Honolulu|^Asia\/Manila/.test(Intl.DateTimeFormat().resolvedOptions().timeZone) ? "letter" : "a4"; } catch { return "a4"; } };
/** The two papers people print on, in points. paperOf: a kept choice, or else the usual paper here. */
export const PAPERS = { a4: ["A4", 595.28, 841.89], letter: ["US Letter", 612, 792] }, paperOf = (v) => (Object.hasOwn(PAPERS, v) ? v : paperHere()), paperSize = (v) => (PAPERS[v] || PAPERS.a4).slice(1);
/** Is this browser in India? By its clock or its language. */
export const inIndia = () => { try { return /^Asia\/(Kolkata|Calcutta)$/.test(Intl.DateTimeFormat().resolvedOptions().timeZone) || /-IN\b/i.test(navigator.language); } catch { return true; } };
export const isRtl = (s) => { const n = s.match(RG)?.length || 0; return n > 0 && n > (s.match(/\p{L}/gu)?.length || 0) * 0.5; };
/** Unseen signs that only steer the direction. */
export const undirected = (s) => s.replace(/[\u200E\u200F\u202A-\u202E\u2066-\u2069]/g, "");
/** A word of a right-to-left line as it is drawn, from left to right. Numbers and Latin words inside keep their order. PDF readers expect it so and turn it round again. */
export const asDrawn = (s) => [...s].reverse().join("").replace(/[\p{L}\p{N}](?:[\p{L}\p{N}\p{M}.,:/@_+'’-]*[\p{L}\p{N}])?/gu, (x) => (R.test(x) ? x.replace(/\p{N}(?:[\p{N}.,:/]*\p{N})?/gu, (n) => [...n].reverse().join("")) : [...x].reverse().join("")));
/** Arabic and Hebrew kept as drawn shapes come out of a PDF in the order of drawing. This gives the plain letters in the order they are read. */
export function undrawn(s) {
  const shapes = s.match(/[\uFB1D-\uFDFF\uFE70-\uFEFC]/g)?.length || 0; if (!shapes || (s.match(/[\u0590-\u06FF]/g)?.length || 0) > shapes * 0.4) return s;
  return [...s].reverse().join("").normalize("NFKC").replace(/[\p{L}\p{N}](?:[\p{L}\p{N}\p{M}.,:/@_+'’-]*[\p{L}\p{N}])?/gu, (x) => (R.test(x) ? x.replace(/\p{N}(?:[\p{N}.,:/]*\p{N})?/gu, (n) => [...n].reverse().join("")) : [...x].reverse().join("")));
}
/** Words of the reader made ready for the hidden text of a PDF. Chinese and Japanese words that stand together become one, or PDF readers put spaces between them. A line with right-to-left words goes from left to right on the paper, letter by letter, and is laid level when it leans only a little, or readers take each word for a line of its own. Each word gets its height for the letters, tall. */
export function laidOut(words) {
  // Many readers do not look at the space sign, only at how wide the gap is next to the size of the letters. So the size is without the lean, and a gap that is too small gets wider.
  const spaced = (l, k) => {
    for (const w of l) w.tall = Math.max(w.y1 - w.y0, w.line ? w.line.y1 - w.line.y0 - Math.abs(k) * (w.line.x1 - w.line.x0) : 0);
    l.forEach((w, i) => { const n = l[i + 1]; if (n && n.x0 > w.x0) w.x1 = Math.max(w.x0 + (w.x1 - w.x0) * 0.6, Math.min(w.x1, n.x0 - Math.max(w.tall, n.tall) * 0.22)); }); return l;
  }, lean = (b) => (b && b.x1 !== b.x0 ? (b.y1 - b.y0) / (b.x1 - b.x0) : 0);
  const by = new Map(); for (const w of words) { const k = w.line || w; (by.get(k) || by.set(k, []).get(k)).push({ ...w, s: undirected(w.s).normalize("NFC").trim() }); }
  return [...by.values()].flatMap((l) => {
    if (l.some((w) => R.test(w.s))) {
      // On a slant some readers mix up the letters of a word. So the words are level: on one height when the line hardly climbs, else each on its own.
      const b = l[0].base, k = b && b.x1 !== b.x0 ? (b.y1 - b.y0) / (b.x1 - b.x0) : 1, x0 = Math.min(...l.map((w) => w.x0)), x1 = Math.max(...l.map((w) => w.x1)), high = l.map((w) => w.y1 - w.y0).sort((p, q) => p - q)[l.length >> 1], one = Math.abs(k) < 0.02 || Math.abs(k) * (x1 - x0) < high * 0.6;
      const flat = (w) => { if (!b || Math.abs(k) > 0.1) return b; const y = b.y0 + ((one ? x0 + x1 : w.x0 + w.x1) / 2 - b.x0) * k; return { ...b, y0: y, y1: y }; };
      return spaced(l.sort((a, b) => a.x0 - b.x0).map((w) => ({ ...w, base: flat(w), s: asDrawn(w.s), last: false })), lean(b));
    }
    // A line that leans only a little, less than half its height from end to end, is laid level for the same reason.
    const b = l[0].base; if (b && l[0].line && b.x1 > b.x0 && b.y1 !== b.y0) { const k = (b.y1 - b.y0) / (b.x1 - b.x0), x0 = Math.min(...l.map((w) => w.x0)), x1 = Math.max(...l.map((w) => w.x1)), high = l.map((w) => w.y1 - w.y0).sort((p, q) => p - q)[l.length >> 1], y = b.y0 + ((x0 + x1) / 2 - b.x0) * k; if (Math.abs(k) * (x1 - x0) < high * 0.6) l = l.map((w) => ({ ...w, base: { ...b, y0: y, y1: y } })); }
    const o = []; for (const w of l) { const p = o.at(-1); if (p && w.s && p.s && cjk(p.s + w.s) && !glue(p.s, w.s)) Object.assign(p, { s: p.s + w.s, x1: Math.max(p.x1, w.x1), y0: Math.min(p.y0, w.y0), y1: Math.max(p.y1, w.y1), last: w.last }); else o.push(w); } return spaced(o, lean(b));
  });
}
/** Pieces of a right-to-left line, given from right to left, in the order they are read: Latin words side by side run the other way. */
export function readOrder(l, str = (x) => x.s) {
  const o = []; let i = 0;
  while (i < l.length) { let e = i, last = -1; while (e < l.length && !R.test(str(l[e]))) { if (/\p{L}/u.test(str(l[e]))) last = e; e++; } if (last < 0) { o.push(...l.slice(i, Math.max(e, i + 1))); i = Math.max(e, i + 1); } else { while (last + 1 < e && /\p{N}/u.test(str(l[last + 1]))) last++; o.push(...l.slice(i, last + 1).reverse()); i = last + 1; } }
  return o;
}
