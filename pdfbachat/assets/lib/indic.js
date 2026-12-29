// Letters of scripts in which one word can be written, or stored, in more than one way. Only for comparing: what is shown is never changed.
// Two kinds are kept apart. mend: the same word, stored in the order in which it is drawn. loose: a word that is spelled a little differently.
// Each script has its own lines in the tables, so another one can be added beside them.

/* ---------- Text that remembers where it came from ---------- */
/** Applies rules [[pattern, what to put]] one after the other. With map the answer also says from where to where each character came. */
function rewrite(s, rules, map) {
  if (!map) return rules.reduce((t, [re, put]) => t.replace(re, put), s);
  let t = s, from = [], to; for (let i = 0; i < s.length; i++) from.push(i); to = from.map((i) => i + 1);
  for (const [re, put] of rules) {
    let o = "", last = 0; const f = [], e = [], keep = (a, b) => { o += t.slice(a, b); for (let k = a; k < b; k++) { f.push(from[k]); e.push(to[k]); } };
    for (const m of t.matchAll(re)) {
      const n = typeof put === "string" ? put : put(...m), b = m.index + m[0].length; keep(last, m.index); last = b; o += n;
      for (let k = 0; k < n.length; k++) { f.push(from[m.index]); e.push(to[b - 1]); }
    }
    if (last) { keep(last, t.length); t = o; from = f; to = e; }
  }
  return { t, from, to };
}

/* ---------- Order of signs ---------- */
// Vowel signs that are drawn before their letter, for Hindi and its sisters, Bengali, Punjabi, Gujarati and Tamil.
const PRE = "\u093F\u09BF\u09C7\u09C8\u0A3F\u0ABF\u0BC6-\u0BC8", LET = "\u0915-\u0939\u0958-\u095F\u0978-\u097F\u0995-\u09B9\u09DC-\u09DF\u0A15-\u0A39\u0A59-\u0A5E\u0A95-\u0AB9\u0B95-\u0BB9", DOT = "\u093C\u09BC\u0A3C\u0ABC", VIR = "\u094D\u09CD\u0A4D\u0ACD\u0BCD";
const JOINED = `(?:[${LET}][${DOT}]?[${VIR}][\u200C\u200D]?)*[${LET}][${DOT}]?`;
const VOW = "\u093A\u093B\u093E-\u094C\u0955-\u0957\u09BE-\u09CC\u0A3E-\u0A4C\u0ABE-\u0ACC\u0BBE-\u0BCC", IN = "\u0900-\u0963\u0970-\u097F\u0980-\u09E3\u0A00-\u0A65\u0A70-\u0A75\u0A80-\u0AE3\u0B80-\u0BD7\u200C\u200D";
// A letter can hold one such sign. Where the next letter has a sign of its own, the first one is in its place already. In Bengali and Tamil two signs can make one vowel.
const early = new RegExp(`([${PRE}])(${JOINED})(?![${VIR}${DOT}\u093A-\u094C\u0A3E-\u0A4C\u0ABE-\u0ACC])`, "g");
/** Words that begin with a sign which has no letter before it. Nothing else can stand there, so this is certain. */
const lone = new RegExp(`(?<![${IN}])[${PRE}](?=[${LET}])[${IN}]*`, "g"), some = new RegExp(`(?<![${IN}])[${PRE}](?=[${LET}])`);
const begin = new RegExp(`^[${PRE}]${JOINED}(?![${VIR}${DOT}\u093A-\u094C\u0A3E-\u0A4C\u0ABE-\u0ACC])`);
// Signs that make one letter together: the paper shows the same thing.
const SAME = { "\u093E\u0945": "\u0949", "\u093E\u0947": "\u094B", "\u093E\u0948": "\u094C", "\u0905\u093E": "\u0906", "\u0905\u0945": "\u0972", "\u0906\u0945": "\u0911", "\u0905\u0949": "\u0911", "\u0906\u0947": "\u0913", "\u0905\u094B": "\u0913", "\u0906\u0948": "\u0914", "\u0905\u094C": "\u0914", "\u090F\u0945": "\u090D" }, same = new RegExp(Object.keys(SAME).join("|"), "g");
const SURE = [[lone, (w) => w.replace(early, "$2$1")], [same, (x) => SAME[x]]];
/** The same words with every sign in its place. */
export const mend = (s, map) => rewrite(s, SURE, map);
/** Does a new word begin at i with such a sign? Then the space before it is a real one. */
export const starts = (s, i) => begin.test(s.slice(i, i + 12));
export const mends = (s) => /[\u0900-\u0DFF]/.test(s) && (some.test(s) || s.search(same) >= 0);

// The half r over a letter, stored after it. At the end of a word it is rare in real spelling, so a page that has it there is taken to do so everywhere.
const REPH = /\u0930\u094D(?![\u0900-\u0963\u200C\u200D])/, reph = new RegExp(`((?:[\u0915-\u0939]\u093C?\u094D)*[\u0915-\u0939]\u093C?)([\u093E-\u094C]*[\u0900-\u0902]?)\u0930\u094D`, "g");
/** Do more words begin with a sign that stands too early than with one that stands well? Then the page was stored as it is drawn. */
const lones = new RegExp(some, "g"), good = new RegExp(`(?<![${IN}])${JOINED}[${PRE}]`, "g"), most = (s) => { const n = s.match(lones)?.length || 0; return n > 0 && n > (s.match(good)?.length || 0); };
/** A page with signs out of place may have more of them where they can not be told from good ones. This guesses, so what it finds is only "alike". */
export const doubts = (s) => /[\u0900-\u0DFF]/.test(s) && (most(s) || REPH.test(s));
export const guess = (s, map) => rewrite(s, [...(most(s) ? [[early, (_, a, b) => b + a]] : []), ...(REPH.test(s) ? [[reph, (_, a, b) => "\u0930\u094D" + a + b]] : []), SURE[1]], map);

/* ---------- One word, several spellings ---------- */
const DEVA = [
  [/\u093C/g, ""], [/[\u0929\u0931\u0934]/g, (c) => ({ "\u0929": "\u0928", "\u0931": "\u0930", "\u0934": "\u0933" })[c]], // the dot under a letter
  [/\u0901/g, "\u0902"], // moon dot and dot
  [/(?<=[\u0904-\u0939\u093E-\u094C])(?:\u0919\u094D(?=[\u0915-\u0918])|\u091E\u094D(?=[\u091A-\u091D])|\u0923\u094D(?=[\u091F-\u0922])|\u0928\u094D(?=[\u0915-\u0918\u091A-\u091D\u091F-\u0922\u0924-\u0927\u0936-\u0938])|\u092E\u094D(?=[\u092A-\u092D]))/g, "\u0902"], // हिन्दी, हिंदी
  [/(?<=[\u0904-\u0939\u093E-\u094C\u0902]):/g, "\u0903"], [/\u0903(?=[\u0915-\u0939])/g, ""], // अत: अतः, दुःख दुख
  [/(?<=[\u0904-\u0939\u093E-\u094C\u0902])\u092F([\u0947\u0940])/g, (_, v) => (v === "\u0947" ? "\u090F" : "\u0908")], // गये गए, नयी नई
];
// Vowel marks, long strokes and the forms of alef, yeh, kaf and heh.
const ALIKE = { "\u0622": "\u0627", "\u0623": "\u0627", "\u0625": "\u0627", "\u0671": "\u0627", "\u0649": "\u064A", "\u06CC": "\u064A", "\u06A9": "\u0643", "\u06C1": "\u0647", "\u06C0": "\u0647", "\u06C2": "\u0647", "\u0629": "\u0647", "\u06C3": "\u0647" };
const ARAB = [[/[\u0640\u064B-\u065F\u0670\u06D6-\u06DC\u06DF-\u06E8\u06EA-\u06ED]/g, ""], [/[\u0622\u0623\u0625\u0671\u0649\u06CC\u06A9\u06C0-\u06C3\u0629]/g, (c) => ALIKE[c]]];
const HEBR = [[/[\u0591-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g, ""]];
const LOOSE = [[/[\u0900-\u097F]/, DEVA], [/[\u0600-\u06FF]/, ARAB], [/[\u0590-\u05FF]/, HEBR]];
/** Can words in this text have several spellings that are known here? */
export const varied = (s) => /[\u0590-\u06FF\u0900-\u097F]/.test(s);
/** Text (already brought into one form) in which such spellings are the same. */
export const loose = (t, map) => rewrite(t, LOOSE.flatMap(([has, rules]) => (has.test(t) ? rules : [])), map);

/** a to b made longer, so that no joined letter is cut in the middle. */
export function whole(s, a, b) {
  const sign = (i) => /[\p{M}\u200C\u200D]/u.test(s[i] || ""), tie = (i) => /[\u094D\u09CD\u0A4D\u0ACD\u0B4D\u0C4D\u0CCD\u0D4D]/.test(s[i] || "") || (/[\u200C\u200D]/.test(s[i] || "") && /[\u094D\u09CD]/.test(s[i - 1] || "")), letter = (i) => /[\u0900-\u0DFF]/.test(s[i] || "");
  if (!/[\u0900-\u0DFF]/.test(s.slice(a, b))) return [a, b];
  while (a > 0 && letter(a) && (sign(a) || tie(a - 1))) a--; while (b < s.length && (sign(b) || (letter(b) && tie(b - 1)))) b++;
  return [a, b];
}

/* ---------- Right to left ---------- */
const RTL = /[\u0590-\u065F\u066E-\u06EF\u06FA-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]/;
/** Letters a to b of a piece, as a share of its width from the left: [from, to]. wide(text) measures. A piece in Arabic or Hebrew letters starts at its right end. */
export function share(s, a, b, wide) { const all = wide(s) || 1, x = wide(s.slice(0, a)) / all, y = wide(s.slice(0, b)) / all; return RTL.test(s) && !/[A-Za-z]/.test(s) && [...s].length > 1 ? [1 - y, 1 - x] : [x, y]; }
/** Many programs write Arabic, Urdu and Hebrew from the left, piece by piece. -> the pieces in the order they are read, as [{x: piece, i: its place in the list}], or null when all is well. */
export function turned(its) {
  if (!its.some((x) => RTL.test(x.s))) return null; const res = []; let line = [], any = false;
  const end = () => {
    const l = line.filter((q) => RTL.test(q.x.s)), c = Math.cos(((line[0]?.x.ang || 0) * Math.PI) / 180) < 0 ? -1 : 1; let up = 0; for (let i = 1; i < l.length; i++) up += (l[i].x.x - l[i - 1].x.x) * c > 0 ? 1 : -1;
    if (up > 0 && !(line[0].x.ang % 180)) {
      any = true; const eol = line.some((q) => q.x.eol), ltr = (q) => !RTL.test(q.x.s) && /[\p{L}\p{N}]/u.test(q.x.s); line = line.reverse().map((q, k) => [q, k]).sort((a, b) => (b[0].x.x - a[0].x.x) * c || a[1] - b[1]).map(([q]) => q);
      for (let i = 0; i < line.length; i++) if (ltr(line[i])) { let j = i; for (let k = i + 1; k < line.length && !RTL.test(line[k].x.s); k++) if (ltr(line[k])) j = k; line.splice(i, j - i + 1, ...line.slice(i, j + 1).reverse()); i = j; }
      line = line.map((q, i) => ({ i: q.i, x: { ...q.x, eol: eol && i === line.length - 1 } }));
    }
    res.push(...line); line = [];
  };
  its.forEach((x, i) => { const p = line[0]?.x; if (p && (x.ang !== p.ang || Math.abs(x.y - p.y) > p.size * 0.5)) end(); line.push({ x, i }); if (x.eol) end(); }); if (line.length) end();
  return any ? res : null;
}

/* ---------- What letters is it in, and can it be read at all? ---------- */
const NAMES = [[/[\u0900-\u097F]/g, (s) => { const n = (r) => (s.match(r) || []).length, mr = n(/(?<![\u0900-\u097F])(?:आहे|आहेत|आणि|येथे|यांनी|यांच्या)(?![\u0900-\u097F])/g), hi = n(/(?<![\u0900-\u097F])(?:है|हैं|का|के|की|में|से|और|ने|पर)(?![\u0900-\u097F])/g); return mr > hi ? "Marathi" : "Hindi"; }], [/[\u0980-\u09FF]/g, "Bengali"], [/[\u0A00-\u0A7F]/g, "Punjabi"], [/[\u0A80-\u0AFF]/g, "Gujarati"], [/[\u0B00-\u0B7F]/g, "Odia"], [/[\u0B80-\u0BFF]/g, "Tamil"], [/[\u0C00-\u0C7F]/g, "Telugu"], [/[\u0C80-\u0CFF]/g, "Kannada"], [/[\u0D00-\u0D7F]/g, "Malayalam"], [/[\u0600-\u06FF]/g, (s) => (/[ٹڈڑںے]/.test(s) ? "Urdu" : /[پچژگ]/.test(s) ? "Persian" : "Arabic")]];
/** The language of a text that is mostly in letters of India or in Arabic ones, else "". */
export function lettersOf(s) { s = s.slice(0, 20000); const all = (s.match(/[\p{L}\p{M}]/gu) || []).length; if (all < 40) return ""; for (const [r, name] of NAMES) if ((s.match(r) || []).length > all * 0.6) return typeof name === "string" ? name : name(s); return ""; }
export const latin = (q) => /[a-z]/i.test(q) && !/[^\P{L}a-zA-Z\u00C0-\u024F]/u.test(q);

// Old Hindi fonts hold Latin letters and draw Hindi ones. The name of the font tells it.
const OLD = /kruti ?-?_?dev|dev ?lys|chanakya|shusha|susha|shivaji|akruti|kundli|walkman|shree-?_?dev|dv-?_?tt|aps-?_?dv|bhasha ?bharti|krishna ?wide|agra ?thin/i;
/** Does the page show other letters than the file holds? "old": an old Hindi font. "odd": signs without a meaning. Else "". */
export async function hidden(pg, its) {
  const s = its.map((x) => x.s + (x.eol ? " " : "")).join(""), bare = s.replace(/\s/g, ""), n = bare.length; if (n < 12) return "";
  if ((bare.match(/[\uFFFD\uE000-\uF8FF\u0000-\u001F\u007F-\u009F]/g) || []).length > n * 0.3) return "odd";
  const ind = (bare.match(/[\u0900-\u0DFF]/g) || []).length; if (ind > 20 && (bare.match(/[\u0900-\u0DFF][!"#$%&*+<=>@^~]/g) || []).length > ind * 0.03) return "odd";
  // Joined letters that came out empty: "में" is then "म" and nothing.
  // Or they came out as digits and Latin letters in the middle of a word.
  if (ind) { const gone = (s.match(/[\u0900-\u0DFF]\u0000|\u0000(?=[\u0900-\u0DFF])|[\u0900-\u0DFF][0-9A-Za-z](?=[\u0900-\u0DFF])/g) || []).length; if (gone > 2 && gone > (s.match(/[\u0900-\u0DFF]+/g) || []).length * 0.03) return "odd"; }
  // Words as only such a font makes them: "U;k;ky;", "O;fDr", "dk;kZy;".
  const ws = s.match(/[^\s]*[a-z][^\s]*/g)?.filter((w) => w.length > 2 && !/[\/@.]\w+[\/.]|:\/\//.test(w)) || []; if (ws.length < 5) return "";
  const strange = ws.filter((w) => /[a-z][;[\]{}|~+=^¡-¿][a-zA-Z;]|[a-z][A-Z]|^['[;]\w|\w[[{|]/.test(w)).length / ws.length; if (strange < 0.15) return "";
  if (pg) try { await pg.getOperatorList(); const f = new Set((await pg.getTextContent()).items.map((x) => x.fontName)); for (const k of f) if (pg.commonObjs.has(k) && OLD.test(pg.commonObjs.get(k).name || "")) return "old"; } catch (e) { console.warn(e); }
  const mute = ws.filter((w) => !/[aeiouy]/i.test(w.normalize("NFD"))).length / ws.length; return strange > 0.25 && mute > 0.4 ? "odd" : "";
}
