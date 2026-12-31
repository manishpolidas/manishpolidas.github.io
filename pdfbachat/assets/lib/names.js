// One copy for each name: a PDF that exists and a list of names, and each copy says whose it is. As one file for each name (ZIP), or as one PDF for the printer.
// The pages are written only once. A copy is that file, bit for bit, with a short end of its own that holds the words with the name. So 300 copies take hardly more memory than one.
// Letters come from cert.js. What the built-in font lacks (Hindi, Arabic, Chinese and others) is shaped by the browser and stored word by word in a small font of its own, so it can be searched and copied too.
import { L, el, gc, openJs, openLib, savePdf, render, visual, visualSize, rgbOf, shape, download, out, stem, size, tick, UserError } from "./core.js";
import { dropzone, fields, meter, results, trackLate, busy, toast, dialog } from "./ui.js";
import { button, viewRect, tool } from "./kit.js";
import { FONT, TALL, RTL, HINDI, NAMED, clean, css, start, needHindi, glyph, plain, wide, lacks, readList, repeats, gridOf } from "./cert.js";
import { TOKEN, EMPTY } from "./letters.js";
import { flattenAnnots, pruneFields } from "./ops-pages.js";
import { crc32 } from "./own/zip.js";
import { fit as fileName } from "./to-folder.js";

const { min, max, round, abs, hypot, atan2, sin, cos, PI } = Math, MOST = 2000, LONG = 200, PARTS = 5e8, STEP = 100;
const num = (n) => n.toLocaleString("en-IN"), many = (n, w, ws = w + "s") => `${num(n)} ${n === 1 ? w : ws}`, key = (s) => clean(s).toLowerCase(), list = (v) => (v.length < 3 ? v.join(" and ") : v.length === 3 ? `${v[0]}, ${v[1]} and ${v[2]}` : `${v[0]}, ${v[1]} and ${num(v.length - 2)} more`);
const weight = (b) => (b < 1048576000 ? size(b) : (b / 1073741824).toFixed(1) + " GB");
const LETTER = /\p{L}/u, SIGN = /[\p{Extended_Pictographic}\u{1F1E6}-\u{1F1FF}\u{1F3FB}-\u{1F3FF}\u{E0020}-\u{E007F}\u20E3\uFE0F]/gu, HONEST = "Somebody who wants to can take the name off again. It helps people to be careful. It does not protect the file.";
/** Only marks that steer the direction or have no look. The ones that join letters stay. */
const tidy = (s) => clean(String(s).replace(/[\u200e\u200f\u202a-\u202e\u2066-\u2069\u00ad\u0000-\u0008\u000b-\u001f\u007f-\u009f]/g, ""));

/* ---------- The names, as people paste them ---------- */
const COUNT = /^\s*[([]?(\p{Nd}{1,4})\s*([)\].:．、\-–]+\s*|\s+)(?=\P{Nd})/u, BULLET = /^\s*(?:[>•●▪◦‣*·○–—-]\s*)+(?=[\p{L}\p{N}"“«([])/u, value = (d) => [...d].reduce((a, c) => a * 10 + digit(c), 0), digit = (c) => { const n = c.codePointAt(0); let z = n; while (/\p{Nd}/u.test(String.fromCodePoint(z - 1)) && n - z < 9) z--; return n - z; };
const MAIL = /<[^<>\s@]+@[^<>\s]+>/, WHO = /\s*(?:"((?:[^"\\]|\\.)*)"|([^<>;]*?))\s*<([^<>\s@]+@[^<>\s]+)>\s*[,;]?/g;
/** Text -> {people: [{name, v, row}], cols, notes, empty, comma: every line has one}. o.cut: commas part the details. o.head, o.name: as in cert.js. */
async function readNames(raw, o = {}) {
  let text = String(raw).normalize("NFC").replace(/\r\n?|[\u2028\u2029\u0085]/g, "\n").replace(/[\ufeff\u2060]/g, "").replace(/(\S)[ ]*[,;][ ]*$/gm, "$1"), lines = text.split("\n"), notes = [], comma = false; const last = lines.findLastIndex((l) => l.trim()), first = lines.findIndex((l) => l.trim()), empty = lines.slice(max(0, first), last + 1).filter((l) => !l.trim()).length, full = lines.filter((l) => l.trim());
  if (!full.length) return { people: [], cols: [], notes, empty: 0 };
  const done = (people, more = {}) => {
    const none = people.filter((p) => !LETTER.test(p.name)), long = people.filter((p) => [...p.name].length > LONG); people = people.filter((p) => !none.includes(p) && !long.includes(p));
    if (none.length) notes.push(`${none.length === 1 ? `Line ${none[0].row} has` : `Lines ${list(none.map((p) => p.row))} have`} no name, so ${none.length === 1 ? "it was" : "they were"} left out.`); if (long.length) notes.push(`${long.length === 1 ? `Line ${long[0].row} has` : `Lines ${list(long.map((p) => p.row))} have`} more than ${LONG} letters and ${long.length === 1 ? "does not look like a name, so it was" : "do not look like names, so they were"} left out.`);
    if (people.length > MOST) { notes.push(`Only the first ${num(MOST)} names are used. Make the rest in a second go.`); people = people.slice(0, MOST); } return { people, cols: [], empty, notes, comma, ...more };
  };
  // Names from the "To" line of a mail: Marta Lindqvist <marta@example.com>, "Berg, Hans" <hans@example.com>
  if (MAIL.test(text) && !/\t/.test(text)) {
    const v = []; let all = true; lines.forEach((l, i) => { if (!l.trim()) return; let at = 0; for (const m of l.matchAll(WHO)) { let n = tidy((m[1] ?? m[2]).replace(/\\(.)/g, "$1")).replace(/^[,;'‘’\s]+|[,;'‘’\s]+$/g, ""); for (let q; (q = /^(\S+@\S+?)\s*[,;]\s*/.exec(n)); n = n.slice(q[0].length)) { all = false; v.push({ name: q[1], v: {}, row: i + 1 }); } n = n.replace(/^(to|cc|bcc|from)\s*:\s*/i, "").replace(BULLET, "").replace(COUNT, ""); if (!n) all = false; v.push({ name: n || m[3], v: {}, row: i + 1 }); at = m.index + m[0].length; } for (const n of l.slice(at).split(/[;,]/).map(tidy)) if (n) { if (/@/.test(n)) all = false; v.push({ name: n, v: {}, row: i + 1 }); } });
    notes.push(all ? "Mail addresses were left out. Only the names are used." : "Where an address had no name, the address itself is used."); return done(v);
  }
  if (!/\t/.test(text)) {
    const parts = (c) => full.map((l) => l.split(c).length), same = (c) => { const n = parts(c); return n[0] > 1 && n.every((x) => x === n[0]); }, head = full.length > 1 && full[0].split(/[,;|]/).some((x) => NAMED.test(clean(x))) && /[,;|]/.test(full[0]);
    if (full.length === 1) { const sep = /[;；、，|]/.test(text) ? /[;；、，|]/ : text.split(",").length > 2 ? /,/ : null, v = sep && text.split(sep).map((x) => tidy(x).replace(COUNT, "")).filter(Boolean); if (v?.length > 1 && v.every((x) => LETTER.test(x))) { notes.push("The names were on one line, so each comma or semicolon starts a new name."); return done(v.map((name) => ({ name, v: {}, row: 1 }))); } }
    const by = full.length > 1 && (same(";") || (head && full[0].includes(";")) ? ";" : same("|") || (head && full[0].includes("|")) ? "|" : (head && full[0].includes(",") && o.cut !== false) || o.cut ? "," : ""); if (!by) comma = full.length > 1 && full.every((l) => l.includes(",")) && "whole"; else if (by === ",") comma = "cut";
    if (by) { const { csvRows } = await import("./office-in.js"); text = csvRows(text.replace(/([,;|])[ ]+"/g, '$1"'), by).map((r) => r.map(clean).join("\t")).join("\n") + "\t"; }
  }
  if (/\t/.test(text)) { // a table: the reader of Certificates and Form letters finds the column with the names
    const ls = text.split("\n"), h = ls.findIndex((l) => /\S.*\t.*\S/.test(l)); if (h > 0 && h < 5 && o.head == null && ls[h].split("\t").some((x) => NAMED.test(clean(x)))) { const t = ls.slice(0, h).map(clean).filter(Boolean); if (t.length) { notes.push(`${list(t.map((x) => `“${x}”`))} ${t.length === 1 ? "stands" : "stand"} above the headings, so ${t.length === 1 ? "it is not a name" : "they are not names"}.`); text = ls.slice(h).join("\n"); } }
    const r = await readList(text.split("\n").map((l) => l.replace(/ +(?=\t|$)/g, "")).join("\n"), { head: o.head, name: o.name }); notes.push(...r.notes); for (const p of r.people) { p.name = tidy(p.name); for (const k in p.v) p.v[k] = EMPTY.test(p.v[k]) ? "" : tidy(p.v[k]); }
    for (const p of r.people) { p.raw = p.name; p.full = Object.values(p.v).some(Boolean); } return done(r.people, { cols: r.cols, all: r.all, ni: r.ni, head: r.head, multi: r.multi });
  }
  // Plain lines. A number in front goes when a sign follows it, or when the lines count up. "3 Kings" alone stays as it is.
  const nr = full.map((l) => COUNT.exec(l.replace(BULLET, ""))), up = nr.filter((m, i) => m && i && nr[i - 1] && value(m[1]) === value(nr[i - 1][1]) + 1).length, counted = up > 0 && up * 2 >= full.length - 1; let k = -1;
  const v = lines.flatMap((l, i) => { if (!l.trim()) return []; k++; if (k < 3 && full.length > 1 && NAMED.test(clean(l).replace(/\s*[:：]$/, ""))) { notes.push(`“${clean(l)}” in line ${i + 1} is a heading, so it is not a name.`); return []; } let s = l.replace(BULLET, ""); const m = COUNT.exec(s); let nr = null; if (m && (counted || /[^\s]/.test(m[2]))) { s = s.slice(m[0].length); nr = value(m[1]); } else if (/^\s*[([]?\p{Nd}+[)\].:]*\s*$/u.test(s)) s = ""; s = tidy(s).replace(/^"(.*)"$/, "$1"); return [{ name: s, v: {}, row: i + 1, raw: s, nr, line: tidy(l) }]; });
  return done(v);
}

/* ---------- Lines that may not be names ---------- */
// Words that stand over lists, in the languages we could think of. A line with one of them is only asked about, never left out by itself.
const OVER = new Set(`names list class grade group team participants participant guests students pupils members attendees meeting committee invited invitees present absent section department date total school staff speakers trainees candidates employees regards thanks naam suchi soochi kaksha
lista nombres clase grupo participantes alumnos alumnas miembros invitados asistentes reunión fecha equipo curso estudiantes liste noms classe groupe élèves membres invités réunion équipe étudiants présents nomes turma alunos membros convidados reunião nomi elenco gruppo partecipanti studenti soci invitati riunione
namen namensliste klasse gruppe teilnehmer teilnehmerliste teilnehmende teilnehmerinnen schüler mitglieder gäste gästeliste sitzung datum namn klass grupp deltagare deltagarlista elever medlemmar gäster möte närvarande navne navneliste deltakere deltagere medlemmer gæster lijst klas groep deelnemers leerlingen leden gasten nimet osallistujat luokka
klasa uczestnicy uczestników uczniowie goście seznam třída účastníci sınıf isimler katılımcılar öğrenciler üyeler daftar nama kelas peserta anggota siswa lớp список класс группа участники участников имена ученики гости члены учасники учні клас λίστα ονόματα τάξη ομάδα συμμετέχοντες μαθητές κατάλογος
सूची कक्षा नाम छात्र छात्रों विद्यार्थी विद्यार्थियों सदस्य सदस्यों प्रतिभागी प्रतिभागियों अतिथि समूह दिनांक कुल बैठक विभाग यादी इयत्ता তালিকা শ্রেণি নাম সদস্য பட்டியல் வகுப்பு பெயர்கள் பெயர் జాబితా తరగతి ಪಟ್ಟಿ ತರಗತಿ યાદી ધોરણ ਸੂਚੀ ਜਮਾਤ
قائمة أسماء الأسماء الصف الطلاب المشاركين المشاركون الحضور الأعضاء المجموعة الضيوف فصل فہرست نام جماعت طلباء فهرست اسامی کلاس רשימה רשימת שמות כיתה תלמידים משתתפים אורחים ዝርዝር ክፍል ስም के की का में لیے کے کی کا میں في إلى של volunteers helpers rehearsal year friends voluntarios voluntarias coro bénévoles chorale helfer helferinnen vorstand chor eltern frivilliga styrelse kör vrijwilligers koor волонтёры волонтеры хор родители gönüllüler koro εθελοντές χορωδία स्वयंसेवक शिक्षक समारोह المتطوعون حفل فريق מתנדבים מסיבת ועד தன்னார்வலர்கள் ፈቃደኞች`.split(/\s+/)), OVER2 = /danh sách|名单|名單|名簿|名前|氏名|姓名|参加者|參加者|出席|班级|班級|年级|年級|学生|學生|会员|會員|一覧|クラス|명단|참가자|학생|이름|회원|รายชื่อ|นักเรียน|ผู้เข้าร่วม|ชั้น|的|志愿者|志願者|[第]?[一二三四五六七八九十]+[组組班]|ボランティア|合唱|자원봉사|합창단|อาสาสมัคร|tình nguyện/iu;
const TIE = /^(am|im|beim|für|mit|at|on|in|for|to|au|aux|pour|para|por|per|på|för|til|till|voor|op|на|в|для|из)$/, SMALL = /^(del|della|dela|dos|das|des|les|los|las|von|van|der|den|ter|ten|zum|zur|bin|ibn|bint|binti|ben|bar|abu|abd|san|ste|and|und|och|née|geb|bte|bhai|ould|mac|vom|uit|het|auf|dal|dalla|degli|saint)$/, LAST = /[,،，]\s*(\p{L}{1,4}\.?)+$/u, letters = (t) => t.split(/[^\p{L}\p{M}'’]+/u).filter(Boolean), cased = (w) => w.toLowerCase() !== w.toUpperCase();
/** The lines that look different from the rest, such as "Class 7B, spring" over the names. Only for a question. A trait counts when hardly any other line has it. */
function strangers(all) {
  const ps = all.filter((p) => p.raw != null), n = ps.length, odd = new Set(); if (n < 2) return []; const few = (l) => l.length === 1 || l.length * 5 <= n, say = (test) => { const l = ps.filter(test); if (few(l)) l.forEach((p) => odd.add(p)); }, L = ps.map((p) => ({ p, w: letters(p.raw), len: [...p.raw].length })), of = new Map(L.map((x) => [x.p, x])), first = ps[0], end = ps[n - 1], line = L[0];
  if (n === 2) { const has = (p) => /\p{Nd}|[:：]/u.test(p.raw) || headed(p); if (has(first) && !has(end)) odd.add(first); return [...odd]; }
  function headed(p) { return letters(p.raw).some((w) => OVER.has(w.toLowerCase())) || OVER2.test(p.raw) || NAMED.test(p.raw); }
  say(headed); say((p) => /\p{Nd}/u.test(p.raw)); say((p) => /[:：]/.test(p.raw)); say((p) => p.nr != null);
  // Between numbered lines: the count goes on or begins again as if this line were not there.
  if (ps.filter((p) => p.nr == null).length * 5 <= n || ps.filter((p) => p.nr == null).length === 1) ps.forEach((p, i) => { if (p.nr != null) return; let j = i + 1, b = i - 1; while (ps[j] && ps[j].nr == null) j++; while (ps[b] && ps[b].nr == null) b--; const a = ps[b]?.nr ?? 0, z = ps[j]?.nr; if (z == null || z === 1 || z === a + 1) odd.add(p); });
  if (first.nr != null && first.nr !== 1 && ps[1].nr === 1) odd.add(first);
  const comma = (p) => /[,،，、;；]/.test(p.raw) && !LAST.test(p.raw); say((p) => comma(p) && (p === first || p === end || of.get(p).w.length > 3)); if (ps.filter(comma).length * 5 > n) for (const p of [...odd]) if (n > 9 && comma(p) && !headed(p) && !/[\p{Nd}:：]/u.test(p.raw) && p.nr == null) odd.delete(p);
  // Large and small letters, where the script has them.
  const up = (w) => cased(w) && w !== w.toLowerCase(), low = (w) => cased(w) && w === w.toLowerCase() && [...w].length > 2 && !SMALL.test(w), small = (x) => x.w.some(cased) && !x.w.some(up), loose = (x) => x.w.filter(low).length + 2 * x.w.filter((w) => TIE.test(w)).length;
  if (L.filter(small).length === 1) odd.add(L.find(small).p); say((p) => loose(of.get(p)) > 1 && !small(of.get(p))); if (loose(line) && !L.slice(1).some(loose)) odd.add(first);
  if (/\p{Lu}.*\p{Lu}.*\p{Lu}/u.test(first.raw) && !/\p{Ll}/u.test(first.raw) && L.slice(1).filter((x) => x.w.some(cased)).every((x) => /\p{Ll}/u.test(x.p.raw))) odd.add(first);
  // Much longer than all others. Long names with large letters are names: "Maria Fernanda de la Concepción Hernández".
  const rest = L.slice(1), most = max(...rest.map((x) => x.len)), words = max(...rest.map((x) => x.w.length)); if (!line.w.some(cased) && line.len > most * 1.6 && (line.w.filter((w) => !/^(بن|ابن|بنت|عبد|آل|أبو|אבן|בן|בת)$/.test(w)).length > words + 2 || (line.w.length === 1 && line.len > most + 2))) odd.add(first); const mid = L.map((x) => x.len).sort((a, b) => a - b)[n >> 1]; say((p) => of.get(p).len > max(90, mid * 3));
  return ps.filter((p) => odd.has(p) && !p.full); // with details of its own it is a person
}

/* ---------- The words of one copy ---------- */
const NR = "copy number", ALL = "how many";
/** "Copy [Copy number] of [How many], [Name], [Room]" for one person. An empty detail goes with the comma before it. */
function wordsOf(t, p, i, n, known) {
  let gap = false; const s = String(clean(t) ? t : "[Name]").replace(TOKEN, (m, x) => { const k = key(x), v = k === "name" ? p.name : k in p.v ? p.v[k] : k === NR ? num(i + 1) : k === ALL ? num(n) : known?.(k) ? "" : m; if (!v) gap = true; return v; });
  return tidy((gap ? s.replace(/([,;·|–-])(\s*[,;·|–-])+/g, "$1").replace(/^[\s,;·|–-]+|[\s,;·|–-]+$/g, "") : s).replace(SIGN, ""));
}

/* ---------- Setting the words ---------- */
/** A line in the pieces it is drawn with, from left to right: {t, x, w, ok: the built-in font has it}. Arabic and Hebrew stay whole, so that the browser joins and orders them. Everything for a size of 1. */
const kept = new Map(), LTR = /[A-Za-z\u00aa-\u02af\u0370-\u058f\u0900-\u1fff\u3040-\ud7ff]/;
function pieces(f, t) {
  const id = f.id + "|" + t; let r = kept.get(id); if (r) return r; const runs = []; let at = 0;
  if (RTL.test(t)) { const a = [...t.matchAll(/[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC](?:[^A-Za-z\u00c0-\u02af\u0370-\u058f\u0900-\u1fff\u3040-\ud7ff]*[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC])*[)\]»]*/g)]; for (const m of a) { runs.push([t.slice(at, m.index)], [m[0], true]); at = m.index + m[0].length; } } runs.push([t.slice(at)]);
  const l = runs.filter((x) => x[0]); if (RTL.test(t) && t.search(RTL) < (t.search(LTR) + 1 || Infinity) - 1) l.reverse().forEach((x) => { if (!x[1]) x[0] = x[0].replace(/^(\s*)([^]*?)(\s*)$/, "$3$2$1"); }); // the line begins with Arabic or Hebrew, so it is read from the right
  const p = [], real = plain(f, t); for (const [s, back] of l) for (const w of back ? [s] : s.split(/(\s+)/).flatMap((x) => (x.length > 120 ? x.match(/[^]{1,60}(?!\p{M})/gu) || [x] : [x]))) { if (!w) continue; if (real && p.length) p[0].t += w; else p.push({ t: w, ok: real, back }); } // one font for the whole line, so that readers of the text keep the words together
  let x = 0; for (const q of p) { q.w = wide(f, q.t); q.x = x; x += q.w; } r = { p, w: x }; if (kept.size > 4000) kept.clear(); kept.set(id, r); return r;
}
/** Smaller first, then two lines, then more. Never cut. */
function setIn(f, t, w, S, most = 4, least = 0.72) {
  const ws = t.split(" "), all = pieces(f, t).w; let best = { z: min(S, w / all), l: [t] }; if (best.z >= S * least) return best;
  for (let n = 2; n <= min(most, ws.length); n++) { let a = all / n, b = all, got = null; const lay = (m) => { const l = [""]; for (const x of ws) { const j = l.at(-1) ? l.at(-1) + " " + x : x; if (l.at(-1) && pieces(f, j).w > m) l.push(x); else l[l.length - 1] = j; } return l; }; for (let i = 0; i < 9; i++) { const m = (a + b) / 2, l = lay(m); if (l.length <= n) { got = l; b = m; } else a = m; } got ||= lay(b); if (got.length > n) continue; const z = min(S * 0.85, w / max(...got.map((x) => pieces(f, x).w))); if (z > best.z) best = { z, l: got }; if (best.z >= S * 0.6) break; }
  return best;
}
/** Where the words of a copy stand on a page of w by h points, seen upright, y from the top. d: the choices. -> {lines: [{t, x, y}], z, f, ang, cx, cy, op, c, box} */
function place(d, t, w, h) {
  const M = max(10, min(26, min(w, h) * 0.045)), base = min(3, max(0.55, min(w, h) / 595)), k = d.size / 100, tall = TALL.test(t), up = tall ? 0.98 : 0.76, dn = tall ? 0.42 : 0.24, lead = tall ? 1.45 : 1.2, r = { ang: 0, cx: 0, cy: 0, op: 1, c: d.colour, f: FONT.helv };
  if (d.place === "across") {
    r.f = FONT.helvB; r.op = d.op / 100; r.ang = atan2(h, w); r.cx = w / 2; r.cy = h / 2; const room = hypot(w, h) * 0.76; const co = cos(r.ang), si = sin(r.ang), over = (s) => { const H = s.z * (up + dn + lead * (s.l.length - 1)); return s.l.some((x, i) => { const u = (pieces(r.f, x).w * s.z) / 2, y = -H / 2 + s.z * lead * i; return [y, y + s.z * (up + dn)].some((v) => abs(u * co) + abs(v * si) > w / 2 - 4 || abs(u * si) + abs(v * co) > h / 2 - 4); }); }; let s = setIn(r.f, t, room, min(min(w, h) * 0.17, 200) * k, 3, 0.36); while (s.z > 1 && over(s)) s = { ...s, z: s.z * 0.95 }; // no letter leaves the page
    r.z = s.z; const H = s.z * (up + dn + lead * (s.l.length - 1)); r.lines = s.l.map((x, i) => ({ t: x, x: (-pieces(r.f, x).w * s.z) / 2, y: -H / 2 + s.z * (up + lead * i) })); return r;
  }
  let a = d.place === "top" ? "end" : "mid", x = d.place === "top" ? w - M : w / 2, y, room = d.place === "top" ? w * 0.62 : w - 2 * M, S = 10.5 * base * k;
  if (d.place === "line") { a = d.pos.a; x = min(w - M, max(M, d.pos.x * w)); S = 14 * base * k; room = max(w * 0.12, a === "start" ? w - M / 2 - x : a === "end" ? x - M / 2 : 2 * min(x, w - x) - M); }
  const s = setIn(r.f, t, room, S), ws = s.l.map((q) => pieces(r.f, q).w * s.z), W = max(...ws), H = (s.l.length - 1) * lead * s.z; r.z = s.z;
  y = d.place === "top" ? M + s.z * up : d.place === "foot" ? h - M - s.z * dn - H : min(h - s.z * dn, max(s.z * up + H, d.pos.y * h)) - H;
  r.lines = s.l.map((q, i) => ({ t: q, x: max(2, min(w - 2 - ws[i], a === "start" ? x : a === "end" ? x - ws[i] : x - ws[i] / 2)), y: y + i * lead * s.z })); const L0 = min(...r.lines.map((l) => l.x)); r.box = [L0, y - s.z * up, W, H + s.z * (up + dn)]; return r;
}
/** On the screen. The same pieces at the same places as in the PDF. */
function paint(g, q, k) {
  g.save(); g.setTransform(k, 0, 0, k, 0, 0); g.globalAlpha = q.op; g.fillStyle = q.c; g.textBaseline = "alphabetic"; g.translate(q.cx, q.cy); g.rotate(-q.ang);
  for (const l of q.lines) for (const p of pieces(q.f, l.t).p) { if (!p.t.trim()) continue; g.save(); g.translate(l.x + p.x * q.z, l.y); g.scale(q.z / 100, q.z / 100); g.font = css(q.f, p.t, 100); g.fontKerning = p.ok ? "none" : "auto"; if (p.ok) { const w = g.measureText(p.t).width; if (w) g.scale((p.w * 100) / w, 1); } g.fillText(p.t, 0, 0); g.restore(); } g.restore();
}

/* ---------- Into the PDF ---------- */
const n2 = (v) => +v.toFixed(2), squeeze = async (b) => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new CompressionStream("deflate"))).arrayBuffer()), hex = (s) => [...Array(s.length).keys()].map((i) => s.charCodeAt(i).toString(16).padStart(4, "0")).join("").toUpperCase(), packs = new Map();
/** The letters a piece is stored as: {t: its text, w, draw: what is drawn with it}. A word is one letter. Arabic and Hebrew are stored letter by letter from left to right, as all PDFs do, and the first one draws the whole. */
function codesOf(p) {
  if (!p.back) return [{ t: p.t, w: p.w, draw: p.t.trim() && p.t }]; const c = p.t.match(/\p{Nd}+(?:[.,:\/]\p{Nd}+)*|(\P{M}\p{M}*)\1*/gu) || [p.t], n = Math.ceil(c.length / 90), l = []; for (let i = 0; i < c.length; i += n) l.push(c.slice(i, i + n).join("")); return l.reverse().map((t, i) => ({ t, w: p.w / l.length, draw: !i && p.t }));
}
/** Writes the words of one copy. put(object) stores one more object and gives its number back. -> the drawn forms, one for each size of page. The words drawn by the browser become letters of a font, each with its real text beside it. */
async function writeName(P, C, fonts, lays, put, once = new Map()) {
  const N = P.PDFName.of, code = new Map(), glyphs = [], raw = async (s, dict, zip = s.length > 300) => { const b = zip ? await squeeze(s) : new TextEncoder().encode(s); return P.PDFRawStream.of(C.obj({ ...dict, ...(zip && { Filter: "FlateDecode" }), Length: b.length }), b); }, forms = [];
  for (const q of lays) {
    const o = [`${rgbOf(q.c).map(n2).join(" ")} rg`, ...(q.op < 1 ? ["/Gs gs"] : [])], co = cos(q.ang), si = sin(q.ang), res = { Font: {}, ...(q.op < 1 && { ExtGState: { Gs: { Type: "ExtGState", ca: q.op, CA: q.op } } }) }; o.push("BT");
    for (const l of q.lines) for (const p of pieces(q.f, l.t).p) {
      const X = l.x + p.x * q.z, Y = l.y, tm = [co, si, -si, co, q.cx + X * co + Y * si, q.h - (q.cy - X * si + Y * co)].map((v) => +v.toFixed(4)).join(" ");
      if (p.ok) { res.Font[q.f.id] = fonts[q.f.id].ref; o.push(`/${q.f.id} ${n2(q.z)} Tf ${tm} Tm ${fonts[q.f.id].encodeText(p.t)} Tj`); continue; }
      let x = ""; for (const c of codesOf(p)) { const id = [q.f.id, c.t, c.draw || "", c.w.toFixed(3)].join("|"); if (!code.has(id)) { code.set(id, glyphs.length + 1); glyphs.push({ g: c.draw && glyph(q.f, c.draw, c.draw), w: c.w, t: c.t, id }); } x += code.get(id).toString(16).padStart(2, "0"); } res.Font.Own = true; o.push(`/Own ${n2(q.z)} Tf ${tm} Tm <${x}> Tj`);
    }
    o.push("ET"); forms.push({ q, s: o.join("\n"), res });
  }
  let own; if (glyphs.length) {
    if (glyphs.length > 250) throw new UserError("These words are too long to be put on a page."); const box = [0, 0, 0, 0], procs = {}, ws = [];
    for (const [i, { g, w, id }] of glyphs.entries()) {
      const k = g ? g.k * 1000 : 1, b = !g ? [0, 0, 0, 0] : [g.box[0] * k, -g.box[3] * k, g.box[2] * k, -g.box[1] * k].map(round); [0, 1].forEach((j) => (box[j] = min(box[j], b[j]))); [2, 3].forEach((j) => (box[j] = max(box[j], b[j]))); ws.push(round(w * 1000));
      let ref = once.get(id); if (!ref) { let r = packs.get(id); if (!r) { r = await raw(`${ws[i]} 0 ${b.join(" ")} d1${g?.ops ? `\n${k.toFixed(4)} 0 0 ${(-k).toFixed(4)} 0 0 cm\n${g.ops}` : ""}`, {}); if (packs.size > 3000) packs.clear(); packs.set(id, r); } ref = put(r); once.set(id, ref); } procs["g" + (i + 1)] = ref;
    }
    const map = `/CIDInit /ProcSet findresource begin 12 dict begin begincmap /CIDSystemInfo <</Registry (Adobe) /Ordering (UCS) /Supplement 0>> def /CMapName /Adobe-Identity-UCS def /CMapType 2 def\n1 begincodespacerange <00> <FF> endcodespacerange\n${glyphs.map(({ t }, i) => (i % 100 ? "" : `${min(100, glyphs.length - i)} beginbfchar\n`) + `<${(i + 1).toString(16).padStart(2, "0")}> <${hex(t)}>` + (i % 100 === 99 || i === glyphs.length - 1 ? "\nendbfchar" : "")).join("\n")}\nendcmap CMapName currentdict /CMap defineresource pop end end`;
    own = put(C.obj({ Type: "Font", Subtype: "Type3", FontBBox: box, FontMatrix: [0.001, 0, 0, 0.001, 0, 0], CharProcs: procs, Encoding: { Type: "Encoding", Differences: [1, ...glyphs.map((_, i) => N("g" + (i + 1)))] }, FirstChar: 1, LastChar: glyphs.length, Widths: ws, Resources: {}, ToUnicode: put(await raw(map, {})) }));
  }
  const r = []; for (const { q, s, res } of forms) { if (res.Font.Own) res.Font.Own = own; r.push(await raw(s, { Type: "XObject", Subtype: "Form", BBox: [0, 0, n2(q.w), n2(q.h)], Resources: res })); } return r;
}
/** A signature is no longer true once a name is added, so its value goes. The picture of it stays. */
function unsign(P, doc) { const N = P.PDFName.of; let n = 0; for (const [, o] of doc.context.enumerateIndirectObjects()) if (o instanceof P.PDFDict && o.has(N("V"))) { let v; try { v = o.lookup(N("V")); } catch { continue; } if (v instanceof P.PDFDict && v.has(N("ByteRange"))) { o.delete(N("V")); n++; } } if (n) { doc.catalog.delete(N("Perms")); const f = doc.catalog.lookup(N("AcroForm")); if (f instanceof P.PDFDict) f.delete(N("SigFlags")); } return n; }
/** The PDF opened for writing, with an empty place for the words on each page that gets them. only: a page number, else all. */
async function opened(f, only, flat) {
  const P = await L.lib(); let doc; try { doc = await openLib(f.bytes); } catch (e) { console.warn(e); throw new UserError(`“${f.name}” is damaged and could not be opened. The Repair tool may be able to recover it.`); }
  const C = doc.context, signed = unsign(P, doc), fonts = { helv: await doc.embedFont(P.StandardFonts.Helvetica), helvB: await doc.embedFont(P.StandardFonts.HelveticaBold) }, spots = new Map(), pages = doc.getPages(), at = []; let filled = 0;
  // Boxes and comments lie over the page. On paper that makes no difference, so for printing they become part of it, below the name.
  if (flat) { gc.P = P; for (const p of pages) if (p.node.Annots()?.size()) filled += flattenAnnots(doc, p).done; pruneFields(doc); }
  for (const [i, p] of pages.entries()) {
    if (only != null && only !== i) continue; const { w, h } = visualSize(p), k = `${w.toFixed(1)} ${h.toFixed(1)}`; if (!spots.has(k)) spots.set(k, { w, h, ref: C.register(P.PDFRawStream.of(C.obj({ Type: "XObject", Subtype: "Form", BBox: [0, 0, n2(w), n2(h)], Resources: { Font: { a: fonts.helv.ref, b: fonts.helvB.ref } }, Length: 0 }), new Uint8Array())) });
    if (!p.node.Contents()) p.node.set(P.PDFName.of("Contents"), C.obj([C.register(C.stream(""))])); let name; await visual(p, () => { name = p.node.newXObject("CpnName", spots.get(k).ref); p.pushOperators(P.drawObject(name)); }); at[i] = { name, spot: spots.get(k) };
  }
  return { P, C, doc, fonts, spots: [...spots.values()], pages, at, signed, filled };
}
/** One file that all copies begin with. copy(lays) gives the end that makes it the copy of one person. */
async function makeBase(f, only) {
  const o = await opened(f, only), { P, C, doc } = o, b = await savePdf(doc), tail = new TextDecoder("latin1").decode(b.subarray(-64)), prev = +/startxref\s+(\d+)\s+%%EOF\s*$/.exec(tail)?.[1], head = new TextDecoder("latin1").decode(b.subarray(prev, prev + 700)), dict = head.slice(0, head.indexOf("stream")), Size = +/\/Size\s+(\d+)/.exec(dict)?.[1], get = (k) => new RegExp(`/${k}\\s*(\\d+ \\d+ R|\\[[^\\]]*\\])`).exec(dict)?.[1], root = get("Root"); if (!(prev > 0) || !Size || !root) throw new Error("the end of the file was not found");
  const blob = new Blob([b]), crc = crc32(b), end = b.at(-1) === 10 ? "" : "\n", keep = ["Info", "ID"].map((k) => get(k) && `/${k} ${get(k)}`).filter(Boolean).join(" ");
  return { ...o, blob, len: b.length, crc, n: o.pages.length, async copy(lays) {
    let next = Size; const objs = [], put = (x) => { const r = P.PDFRef.of(next++); objs.push([r.objectNumber, x]); return r; }, forms = await writeName(P, C, o.fonts, lays, put); forms.forEach((x, i) => objs.push([o.spots[i].ref.objectNumber, x])); objs.sort((a, z) => a[0] - z[0]);
    const enc = (s) => new TextEncoder().encode(s), parts = [enc(end)], rows = []; let at = b.length + end.length; const add = (x) => { parts.push(x); at += x.length; };
    for (const [n, x] of objs) { rows.push([n, at]); add(enc(`${n} 0 obj\n`)); const u = new Uint8Array(x.sizeInBytes()); x.copyBytesInto(u, 0); add(u); add(enc("\nendobj\n")); }
    const me = next; rows.push([me, at]); const t = new Uint8Array(rows.length * 6), dv = new DataView(t.buffer), ix = []; rows.forEach(([n, p], i) => { t[i * 6] = 1; dv.setUint32(i * 6 + 1, p); const l = ix.at(-1); if (l && l[0] + l[1] === n) l[1]++; else ix.push([n, 1]); }); const x0 = at;
    add(enc(`${me} 0 obj\n<< /Type /XRef /Size ${me + 1} /W [ 1 4 1 ] /Index [ ${ix.flat().join(" ")} ] /Prev ${prev} /Root ${root} ${keep} /Length ${t.length} >>\nstream\n`)); add(t); add(enc(`\nendstream\nendobj\nstartxref\n${x0}\n%%EOF\n`));
    const z = new Uint8Array(at - b.length); let q = 0; for (const p of parts) { z.set(p, q); q += p.length; } return { blob: new Blob([blob, z], { type: "application/pdf" }), parts: [blob, z], crc: crc32(z, crc), size: at };
  } };
}
/** All copies in one PDF. The pages are kept once, each copy only points to them. */
async function forPrint(f, only, lays, n, both, say) {
  const o = await opened(f, only, true), { P, C, doc } = o, N = P.PDFName.of, known = new Map(), kids = [], total = o.pages.length, blank = both && total % 2 && n > 1; let t = Date.now(), empty = 0;
  for (const k of ["AcroForm", "Outlines", "StructTreeRoot", "MarkInfo", "Names", "Dests", "OpenAction", "PageLabels", "AA", "Threads", "PageMode"]) doc.catalog.delete(N(k));
  const base = o.pages.map((p) => { const m = p.node, c = m.Contents(); for (const k of ["Resources", "MediaBox", "CropBox", "Rotate"]) { const v = m.getInheritableAttribute(N(k)); if (v && !m.has(N(k))) m.set(N(k), v); } for (const k of ["Annots", "StructParents", "Tabs", "B", "AA", "Thumb", "Parent"]) m.delete(N(k)); m.set(N("Contents"), C.register(c)); return m; });
  for (let i = 0; i < n; i++) {
    const forms = await writeName(P, C, o.fonts, lays(i, o.spots), (x) => C.register(x), known), refs = new Map(o.spots.map((s, k) => [s, C.register(forms[k])])), up = C.nextRef(), mine = [];
    base.forEach((m, k) => { const d = m.clone(C), a = o.at[k]; if (a) { const r = d.lookup(N("Resources"), P.PDFDict).clone(C), x = r.lookup(N("XObject"), P.PDFDict).clone(C); x.set(a.name, refs.get(a.spot)); r.set(N("XObject"), x); d.set(N("Resources"), r); } d.set(N("Parent"), up); mine.push(C.register(d)); });
    if (blank && i < n - 1) { const d = C.obj({ Type: "Page", Parent: up, Resources: {} }); for (const k of ["MediaBox", "CropBox", "Rotate"]) { const v = base.at(-1).get(N(k)); if (v) d.set(N(k), v); } mine.push(C.register(d)); empty++; }
    C.assign(up, C.obj({ Type: "Pages", Kids: mine, Count: mine.length })); kids.push(up); if (Date.now() - t > 60) { say(i + 1); await tick(); t = Date.now(); }
  }
  const root = C.nextRef(); for (const k of kids) C.lookup(k).set(N("Parent"), root); C.assign(root, C.obj({ Type: "Pages", Kids: kids, Count: n * total + empty })); const { w, h } = visualSize(o.pages[0]); doc.catalog.set(N("Pages"), root); await tick(); const b = await savePdf(doc); shape.set(b, { n: n * total + empty, r: w / h }); return { b, empty, pages: n * total + empty, signed: o.signed, filled: o.filled };
}
/** A ZIP that points to its files instead of holding them in memory. files: [{name, parts, crc, size}] */
function zipOf(files) {
  const parts = [], dir = [], D = new Date(), t = (D.getHours() << 11) | (D.getMinutes() << 5) | (D.getSeconds() >> 1), day = ((D.getFullYear() - 1980) << 9) | ((D.getMonth() + 1) << 5) | D.getDate(); let at = 0, ds = 0;
  const rec = (...v) => { const d = new DataView(new ArrayBuffer(v.reduce((a, x) => a + x[0], 0))); let p = 0; for (const [n, x] of v) { n === 2 ? d.setUint16(p, x, true) : d.setUint32(p, x, true); p += n; } return d.buffer; };
  for (const f of files) { const name = new TextEncoder().encode(f.name), same = [[2, 0x800], [2, 0], [2, t], [2, day], [4, f.crc], [4, f.size], [4, f.size], [2, name.length], [2, 0]]; if (at + f.size > 4.2e9) throw new UserError("The files are too large for one ZIP. Make the PDF smaller first."); parts.push(rec([4, 0x04034b50], [2, 20], ...same), name, ...f.parts); dir.push(rec([4, 0x02014b50], [2, 20], [2, 20], ...same, [2, 0], [2, 0], [2, 0], [4, 0], [4, at]), name); at += 30 + name.length + f.size; ds += 46 + name.length; }
  return new Blob([...parts, ...dir, rec([4, 0x06054b50], [2, 0], [2, 0], [2, files.length], [2, files.length], [4, ds], [4, at], [2, 0])], { type: "application/zip" });
}
/** "plan, Marta Lindqvist.pdf" for each, all different, also for computers that do not tell large letters from small. The name is never shortened for the sake of the title. */
function fileNames(title, ps) { const used = new Set(), a = fileName(title, 80); return ps.map((p) => { const b = `${a}, ${fileName("x " + p.name, 130).slice(2) || "copy"}`; let n = b; for (let i = 2; used.has(key(n)); i++) n = `${b} (${i})`; used.add(key(n)); return n + ".pdf"; }); }

/* ---------- The page ---------- */
const PLACES = [["top", "Top right, small"], ["across", "Across the page, light"], ["foot", "At the foot of each page"], ["line", "Put it on a line"]];
function mount(root) {
  const d = { place: "top", words: "Copy for [Name]", own: "[Name]", size: 100, colour: "#1A1A1A", op: 22, pos: { x: 0.5, y: 0.5, a: "start", p: 0, set: false, every: false }, out: "zip", sides: "" }, m = meter({ stop: "Stopping after this copy." }), res = el("div.plate.out", { hidden: true }), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  let gone = new Set(), sure = new Set(), given = [], odd = [], calm = 0, f = null, js = null, R = { people: [], cols: [], notes: [], empty: 0 }, how = {}, sheets = null, twice = "", twiceWay = "", at = 0, pg = 0, ready = false, working = false, signed = false, over = [], base = null, seq = 0, turn = 0;

  /* 1. The PDF */
  const dz = dropzone({ label: "Choose the PDF", onfiles: ([x]) => openPdf(x) }), info = el("p.small", { hidden: true }), about = el("div"), s1 = el("section.step", {}, el("h2", {}, "1. The PDF"), dz.box, info, about);
  async function openPdf(x) {
    const me = ++seq; res.hidden = true; m.done(); js?.loadingTask.destroy(); js = null; f = x; base = null; pg = 0; pics.clear(); greys.clear(); snapped = false; over = []; signed = false; d.pos.set = false; say(info, [x.name, size(x.size), many(x.pages, "page")].join(" · ")); about.replaceChildren(); busy(true); draw();
    try { const j = await openJs(x.bytes); if (me !== seq) return j.loadingTask.destroy(); js = j; signed = await sealed(x.file || new Blob([x.bytes])); } catch (e) { if (me === seq) m.fail(e); return; } if (me !== seq) return;
    about.replaceChildren(...[signed && el("p.note", {}, "This PDF is signed. The signature ends when a name is added. Your own file stays as it is."), x.wasLocked && el("p.note", {}, "This PDF had a password. The copies open without one.")].filter(Boolean)); draw();
    for (let i = 1; i <= min(300, x.pages); i++) { try { const p = await js.getPage(i), vp = p.getViewport({ scale: 1 }); for (const a of await p.getAnnotations()) if (!/^(Link|Popup)$/.test(a.subtype) && !a.hidden && a.rect) over.push([i - 1, viewRect(vp, a.rect)]); } catch { /* a damaged page: nothing is known about its boxes */ } if (me !== seq) return; } if (over.length) draw();
  }
  async function sealed(b) { const n = 2097152, de = new TextDecoder("latin1"); for (let i = 0; i < b.size; i += n) if (/\/ByteRange\s*\[\s*\d/.test(de.decode(await b.slice(i, i + n + 40).arrayBuffer()))) return true; return false; }

  /* 2. The names */
  let timer; const box = el("textarea", { id: "cpn-names", rows: "8", spellcheck: false, autocomplete: "off", autocapitalize: "words", placeholder: "Marta Lindqvist\nRavi Kumar\nLi Wei", oninput: () => { how = {}; sheets = null; if (!box.value.trim()) forget(); clearTimeout(timer); timer = setTimeout(read, 200); } });
  const count = el("p.ct-count", { role: "status" }), also = el("p.small", { hidden: true }), notes = el("div"), who = el("ul.cpn-list", { "aria-label": "The names that were read" }), every = el("button.lnk.cpn-every", { type: "button", hidden: true, onclick: () => { open = !open; fold(); } }), oddBox = el("div"), read0 = el("details.plus", { hidden: true }, el("summary", {}, "Change how the list is read")), sheet = dropzone({ accept: ".csv,.tsv,.txt,.xlsx,.xlsm", label: "Choose a sheet", small: true, raw: true, onfiles: ([x]) => openList(x) }); sheet.box.querySelector("p").textContent = "Excel or CSV. Or drop it here.";
  const s2 = el("section.step", {}, el("h2", {}, "2. The names"), el("label.ct-lab", { for: "cpn-names" }, "One name on each line", el("small", {}, "Paste or type. Numbers in front are taken away. More columns can follow, as copied from a sheet. The names are not kept.")), box, sheet.box, count, also, who, every, oddBox, notes, read0);
  async function openList(x) {
    try { const o = await import("./office-in.js"), b = new Uint8Array(await x.file.arrayBuffer()), rows = (r) => r.map((c) => c.map(clean).join("\t").replace(/\t+$/, "")).join("\n").replace(/^\n+|\n+$/g, "");
      if (b[0] === 0x50 && b[1] === 0x4b) { const w = await o.xlsx(b); try { const all = w.sheets.filter((s) => !s.hidden && !s.empty).map((s) => [s.name, rows(gridOf(s))]); if (!all.length) throw new UserError(`“${x.name}” has no names in it.`); put(all[0][1]); sheets = all.length > 1 ? { now: all[0][0], all } : null; } finally { w.free(); } }
      else if (/\.xls[xm]?$/i.test(x.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV, or copy the names and paste them.");
      else { const t = o.decode(b); if (!t.trim()) throw new UserError(`“${x.name}” is empty.`); put(/\.txt$/i.test(x.name) || (!/[,;]/.test(t) && !/"/.test(t)) ? t.replace(/\r\n?/g, "\n").replace(/^[\ufeff\n]+|\s+$/g, "") : rows(o.csvRows(t, ""))); } await read(); m.done(); } catch (e) { m.fail(e, false); }
  }
  function put(t) { const was = box.value; box.value = t; box.scrollTop = 0; how = {}; sheets = null; forget(); if (was.trim() && was !== t) toast("The new list took the place of the old one.", { label: "Undo", run: () => { box.value = was; sheets = null; read(); } }); }
  let lot = 0; async function read() { clearTimeout(timer); const me = ++lot, was = people()[at]?.name, r = await readNames(box.value, how); if (me !== lot) return; R = r; sift(); if (ready && HINDI.test(box.value + d.words + d.own)) await needHindi(false).catch(() => {}); if (me !== lot) return; for (const p of R.people) p.v ||= {}; const k = people().findIndex((p) => p.name === was); at = max(0, k); busy(!!f || !!box.value.trim()); words.chips(); draw(true); res.late?.(); }
  /** The people who get a copy. A repeat goes only when that was the answer. */
  const same = () => repeats(given), people = () => { if (twiceWay !== "one" || twice !== sigTwice()) return given; const s = new Set(same().same); const rows = new Map(); return given.filter((p) => { const k = key(p.name) + JSON.stringify(p.v).toLowerCase(), had = rows.has(k); rows.set(k, 1); return !had || !(s.has(p.row) || given.filter((q) => q.row === p.row).length > 1); }); }, sigTwice = () => same().groups.map((g) => g[0].name + g.length).join("|");
  // Which lines get no copy is remembered by what stands in them, so it survives more typing.
  const mark = (p) => p.id, forget = () => { gone.clear(); sure.clear(); };
  function sift() { const c = new Map(); for (const p of R.people) { const k = p.name + JSON.stringify(p.v || {}), i = c.get(k) || 0; c.set(k, i + 1); p.id = k + i; } given = R.people.filter((p) => !gone.has(mark(p))); odd = strangers(R.people).filter((p) => !gone.has(mark(p)) && !sure.has(mark(p))); }
  /** The second tap of a double tap would land on what has moved under the finger. */
  const once = (fn) => () => { if (performance.now() - calm < 600) return; calm = performance.now(); fn(); };
  function leave(l, off = true) { const cur = people()[at]; for (const p of l) off ? gone.add(mark(p)) : (gone.delete(mark(p)), sure.add(mark(p))); sift(); at = max(0, people().indexOf(cur)); draw(true); }
  const agree = (l) => { for (const p of l) sure.add(mark(p)); sift(); draw(true); };
  /** What a line says, as it was typed. Letters the device lacks are shown as boxes. */
  const quote = (p) => `“${[...(p.line && odd.includes(p) ? p.line : p.name)].map((c) => (missing(c) ? "□" : c)).join("")}”`;
  let open = false; const fold = () => { who.classList.toggle("cpn-few", !open); every.textContent = open ? "Show only the first 5" : `Show all ${num(who.children.length)}`; every.setAttribute("aria-expanded", String(open)); every.hidden = who.children.length <= 5; };
  /** A button in a note counts only once the note was there for a moment: the second tap of a double tap is no answer. */
  const born = new Map(), note = (t, ...b) => { if (!born.has(t)) born.set(t, performance.now()); return el("div.note.ct-tip", {}, el("p", {}, t), b.filter(Boolean).length > 0 && el("p.acts", {}, b.filter(Boolean).map(([n, fn, a]) => kb(n, () => { if (performance.now() - born.get(t) > 600 && performance.now() - calm > 600) { calm = performance.now(); fn(); } }, a)))); };
  const show = (p) => { at = max(0, people().indexOf(p)); draw(); stage.scrollIntoView({ block: "nearest" }); };
  const known = (k) => k === "name" || k === NR || k === ALL || R.cols.some((c) => key(c.n) === k), text = (p, i, n) => wordsOf(d.place === "line" ? d.own : d.words, p, i, n, known);
  /** Letters this device cannot draw, and picture signs, which are no letters. */
  // A second look for missing letters: some devices draw several kinds of empty box, so a letter is compared with more than one.
  const seen = new Map(), drawn = (c) => { const k = el("canvas", { width: 64, height: 64 }), g = k.getContext("2d", { willReadFrequently: true }); g.font = "40px serif"; g.fillText(c, 4, 46); return g.getImageData(0, 0, 64, 64).data.join(); };
  const missing = (c) => { if (c < "\u0370" || !/[\p{L}\p{N}]/u.test(c) || HINDI.test(c)) return false; if (!seen.has(c)) { const boxes = (missing.b ||= ["\u0378", "\u{10FFFD}", "\u{2FFFD}"].map(drawn)); seen.set(c, lacks(c).length > 0 || boxes.includes(drawn(c))); } return seen.get(c); }, absent = (t) => [...t].some(missing);
  const troubled = () => { const ps = people(), n = ps.length, no = [], sign = []; if (ready) ps.forEach((p, i) => { if (absent(text(p, i, n))) no.push(p); if (p.name.match(SIGN)) sign.push(p); }); return { no, sign }; };
  const ownWords = () => absent((d.place === "line" ? d.own : d.words).replace(TOKEN, "")), noLetters = (no) => `${ownWords() ? "This device has no letters for some of the words to write." : `This device has no letters for ${list(no.map((p) => `line ${p.row}, ${quote(p)}`))}.`} On the page there would be empty boxes. Try another phone or computer${ownWords() ? ", or change the words" : ""}.`;
  const askOdd = () => [odd.length === 1 ? `Is ${quote(odd[0])} a name?` : `Are these names: ${list(odd.map(quote))}?`, odd.length === 1 ? "Leave it out" : "Leave them out", odd.length === 1 ? "It is a name" : "They are names"];
  function tell() {
    const n = given.length, off = R.people.length - n, v = [], { groups, same: rep } = same(), mine = people().length, { no, sign } = troubled(), named = (l) => list([...new Set(l.map((p) => `“${p.name}”`))]);
    say(count, n || off ? `${many(n, "name")} read` : box.value.trim() ? "No names were found yet" : ""); say(also, [off > 0 && `${many(off, "line")} left out by you.`, R.empty > 0 && `${many(R.empty, "empty line")} left out.`, R.cols.length > 0 && `Also read: ${R.cols.map((c) => c.n).join(", ")}.`].filter(Boolean).join(" ")); const cb = [...sheet.box.querySelectorAll(".btn")][0]; if (cb && /^(Choose|Add)/.test(cb.textContent)) { cb.classList.add("ghost"); cb.textContent = n ? "Choose another sheet" : "Choose a sheet"; }
    if (sheets) v.push(note(`This file has ${sheets.all.length} sheets. The names are from “${sheets.now}”.`, ...sheets.all.filter(([k]) => k !== sheets.now).slice(0, 6).map(([k, t]) => [`Use “${k}”`, () => { const s = sheets; box.value = t; how = {}; sheets = { ...s, now: k }; read(); }]))); for (const t of R.notes) v.push(note(t));
    if (R.comma === "whole") v.push(note("Each line has a comma. The whole line is used as the name.", ["Cut the lines at the commas", () => { how = { cut: true }; read(); }])); if (R.comma === "cut") v.push(note("The lines were cut at the commas.", ["Use the whole line as the name", () => { how = { cut: false }; read(); }]));
    if (groups.length) { const g = groups[0], sig = sigTwice(), done = twice === sig, one = groups.length === 1, t = one ? `${g[0].name} stands ${g.length === 2 ? "twice" : many(g.length, "time")}.` : `${many(groups.length, "name")} stand more than once: ${list(groups.map((q) => q[0].name))}.`, set = (w) => () => { twice = sig; twiceWay = w; at = 0; draw(true); }, all = [one ? `Make ${g.length} copies` : "Make a copy each time", set("all")], once = rep.length > 0 && ["Only one copy each", set("one")];
      v.push(done ? note(`${t} ${twiceWay === "one" ? `Repeats get no second copy, so there are ${many(mine, "copy", "copies")}.` : "Each time gets its own copy."}`, twiceWay === "one" ? all : once) : note(`${t} ${one ? `Make ${g.length} copies?` : "Make a copy each time?"}${rep.length ? "" : " Their other details differ."}`, all, once)); }
    if (sign.length) v.push(note(`The picture signs in ${named(sign)} are not letters. They are left out on the page. The file name keeps them.`, ["Show it", () => show(sign[0])])); if (no.length) v.push(note(noLetters(no), !ownWords() && [`Leave ${no.length === 1 ? "this name" : `these ${num(no.length)} names`} out`, () => leave(no)], ["Show it", () => show(no[0])]));
    notes.replaceChildren(...v); read0.hidden = !(n && R.multi); if (!read0.hidden) { const h = fields([{ id: "ni", label: "The names are in", type: "select", def: String(R.ni), options: R.all.map(([i, t]) => [String(i), t]) }, { id: "head", label: "The first line is headings, not a name", type: "check", def: !!R.head }], (q, k) => { how = k === "head" ? { ...how, name: undefined, head: q.head } : { ...how, head: !!R.head, name: +q.ni }; read(); }), had = read0.contains(document.activeElement) && document.activeElement.type; read0.replaceChildren(read0.firstChild, h.box); if (had) h.box.querySelector(had === "checkbox" ? "input" : "select")?.focus(); }
    if (odd.length) { const l = odd, [q, a, b] = askOdd(); oddBox.replaceChildren(note(`${q} Line ${list(l.map((p) => p.row))} ${l.length === 1 ? "looks" : "look"} different from the rest.`.replace(/Line (?=\d+(, | and ))/, "Lines "), [a, () => leave(l)], [b, () => agree(l)])); } else oddBox.replaceChildren();
    const ps = people(), on = new Set(ps), rows = R.people.filter((p) => on.has(p) || gone.has(mark(p))), a = document.activeElement, held = who.contains(a) && [a.closest("li").p.id, a.className]; who.hidden = !rows.length; who.at = new Map();
    who.replaceChildren(...rows.map((p) => { const out = gone.has(mark(p)), i = out ? -1 : ps.indexOf(p), li = el("li" + (out ? ".off" : ""), {}, el("button.cpn-one", { type: "button", disabled: out, onclick: () => { at = people().indexOf(p); draw(); } }, el("bdi", {}, p.name), out ? el("small", {}, "left out") : odd.includes(p) ? el("small", {}, "A name?") : ps.some((q) => q !== p && key(q.name) === key(p.name)) && el("small", {}, "line " + p.row)), kb(out ? "Put back" : "Leave out", once(() => leave([p], !out)), { "aria-label": `${out ? "Put back" : "Leave out"} ${p.name}` })); li.p = p; if (!out) who.at.set(i, li); return li; })); fold();
    if (held) { const li = [...who.children].find((x) => x.p.id === held[0]); li?.querySelector(held[1].includes("cpn-one") ? ".cpn-one:not(:disabled)" : ".btn")?.focus({ preventScroll: true }); }
  }

  /* 3. What is written, and where */
  const line = el("input", { type: "text", id: "cpn-words", autocomplete: "off", oninput: () => { d[d.place === "line" ? "own" : "words"] = line.value; draw(true); } }), chips = el("p.acts.cpn-chips"), wordNote = el("p.small", { role: "status", hidden: true });
  const words = { chips() { chips.replaceChildren(...["Name", "Copy number", "How many", ...R.cols.map((c) => c.n)].map((n) => kb(n, () => { const a = line.selectionStart ?? line.value.length, b = line.selectionEnd ?? a, p = line.value.slice(0, a), q = line.value.slice(b); line.focus(); line.setRangeText((p && !/[\s(“"'\/-]$/.test(p) ? " " : "") + `[${n}]` + (q && !/^[\s.,;:)”"'\/-]/.test(q) ? " " : ""), a, b, "end"); line.dispatchEvent(new Event("input", { bubbles: true })); }, { "aria-label": `Put ${n} into the words`, onmousedown: (e) => e.preventDefault() }))); } };
  const picks = el("div.cpn-picks", { role: "group", "aria-label": "Where it stands" }, PLACES.map(([id, t]) => el("button.cpn-pick", { type: "button", "data-p": id, onclick: () => { d.place = id; line.value = id === "line" ? d.own : d.words; draw(true); if (id === "line") toPage(); } }, el("span." + "cpn-" + id, { "aria-hidden": "true" }, el("i")), el("b", {}, t))));
  const more = fields([{ id: "size", label: "Size", type: "range", min: 50, max: 250, step: 10, unit: "%", def: 100 }, { id: "colour", label: "Colour", type: "color", def: d.colour }, { id: "op", label: "Strength across the page", hint: "Light enough to read the page below.", type: "range", min: 5, max: 100, step: 1, unit: "%", def: d.op, show: () => d.place === "across" }], (v) => { Object.assign(d, v); draw(); });
  const where = el("div.cpn-where", {}, el("h3", {}, "Where"), picks), whereA = el("div"), whereB = el("div"), roomy = matchMedia("(min-width:900px)"), settle = () => (roomy.matches ? whereA : whereB).append(where); settle(); roomy.addEventListener("change", settle);
  const s3 = el("section.step.ct-words", {}, el("h2", {}, "3. What is written"), el("label.ct-lab", { for: "cpn-words" }, "The words", el("small", {}, "Each [Name] becomes the name. Change the other words as you like, in any language, or take them out.")), line, el("p.small.cpn-tip", {}, "Press one to put it where the cursor is."), chips, wordNote, whereA, el("details.plus", {}, el("summary", {}, "More: size and colour"), more.box));

  /* The page */
  const pics = new Map(), paper = el("canvas"), ink = el("canvas"), grip = el("div.cpn-grip", { hidden: true }), sheetBox = el("div.cpn-page", {}, paper, ink, grip), wait = el("p.small.cpn-wait"), stage = el("div.cpn-stage", { tabindex: "0", role: "group", "aria-label": "The page" }, sheetBox, wait), whose = el("p.cpn-who", { role: "status" }), nav = (l, go, a) => { const b = kb(l, go, { "aria-label": a }); return b; };
  const prev = nav("‹", () => step(-1), "Copy before"), next = nav("›", () => step(1), "Next copy"), pAt = el("span"), pPrev = nav("‹", () => turnTo(pg - 1), "Page before"), pNext = nav("›", () => turnTo(pg + 1), "Next page"), pRow = el("p.cpn-nav.cpn-pages", {}, pPrev, pAt, pNext), hint = el("p.note", { hidden: true, role: "status" }), hit = el("p.note", { hidden: true, role: "status" });
  const move = (x, y) => () => { const g = shown(); d.pos.x = min(1, max(0, d.pos.x + (x * 2.835) / g.w)); d.pos.y = min(1, max(0, d.pos.y + (y * 2.835) / g.h)); snapped = false; set(); }, set = () => { if (!d.pos.set) d.pos.p = pg; d.pos.set = true; draw(); };
  const lineF = fields([{ id: "a", label: "The name", type: "select", options: [["start", "starts here"], ["mid", "is centred here"], ["end", "ends here"]] }, { id: "every", label: "On every page, not only on this one", type: "check" }], (v) => { d.pos.a = v.a; d.pos.every = v.every; draw(); });
  const steps = el("p.acts", { role: "group", "aria-label": "Move the name" }, kb("Left", move(-1, 0)), kb("Right", move(1, 0)), kb("Up", move(0, -1)), kb("Down", move(0, 1)), kb("Smaller", () => more.set("size", max(50, d.size - 10))), kb("Larger", () => more.set("size", min(250, d.size + 10)))), mover = el("div.cpn-move", { hidden: true }, steps, lineF.box), look = kb("Larger view", () => enlarge()), home = el("div", {}, hint, stage, pRow, el("p.acts.cpn-look", {}, look), hit, mover);
  const side = el("section.step.ct-side.cpn-side", {}, el("h2", {}, "Look at a copy"), el("p.cpn-nav", {}, prev, whose, next), whereB, home);
  const toPage = () => { if (f) (roomy.matches ? side : home).scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" }); };
  const step = (n) => { const c = people().length; if (c) { at = (at + n + c) % c; draw(); } }, turnTo = (n) => { if (f) { pg = min(f.pages - 1, max(0, n)); draw(); } };
  let size0 = null; const shown = () => size0 || { w: 595, h: 842 };
  // One tap says where. A drag that begins on the name moves it, anywhere else it scrolls the page.
  /** The page in grey at two dots a point, to see lines and words that are printed on it. Works for scans too. */
  const greys = new Map(); async function grey(i) {
    if (greys.has(i)) return greys.get(i); const j = js, q = (async () => { const c = await render(await j.getPage(i + 1), { scale: 2, max: 6e6 }), w = c.width, h = c.height, a = c.getContext("2d", { willReadFrequently: true }).getImageData(0, 0, w, h).data, g = new Uint8Array(w * h); for (let k = 0; k < g.length; k++) g[k] = (a[k * 4] * 77 + a[k * 4 + 1] * 150 + a[k * 4 + 2] * 29) >> 8; return { g, w, h, k: w / shown().w }; })().catch(() => null); if (greys.size > 3) greys.delete(greys.keys().next().value); greys.set(i, q); return q;
  }
  /** The colour below most of a box, x y w h in dots. */
  const ground = (G, x, y, w, h) => { const n = new Uint32Array(32); for (let b = max(0, y | 0); b < min(G.h, y + h); b++) for (let a = max(0, x | 0); a < min(G.w, x + w); a += 2) n[G.g[b * G.w + a] >> 3]++; return n.indexOf(max(...n)) * 8 + 4; };
  /** A drawn line near a point, in points: solid, dashed or dotted, at least 40 points long, with nothing right above it. -> {x, x2, y} */
  function ruled(G, px, py, far) {
    const { g, w, h, k } = G, X = px * k, Y = py * k, F = far * k, gap = 6 * k, bg = ground(G, X - 60 * k, Y - 20 * k, 120 * k, 40 * k), ink = (x, y) => y >= 0 && y < h && x >= 0 && x < w && abs(g[y * w + x] - bg) > 45; let best = null;
    for (let y = max(0, round(Y - F)); y <= min(h - 1, Y + F); y++) {
      let s = -1; for (let e = 0; e < 14 * k && s < 0; e++) { if (ink(round(X + e), y)) s = round(X + e); else if (ink(round(X - e), y)) s = round(X - e); } if (s < 0) continue; let a = s, b = s, dots = 1; for (let x = s - 1, o = 0; x >= 0 && o <= gap; x--) if (ink(x, y)) { a = x; o = 0; dots++; } else o++; for (let x = s + 1, o = 0; x < w && o <= gap; x++) if (ink(x, y)) { b = x; o = 0; dots++; } else o++;
      if (b - a < 40 * k || dots < (b - a) * 0.12) continue; const cover = (yy) => { let n = 0; for (let x = a; x <= b; x++) if (ink(x, yy)) n++; return n / (b - a + 1); }; if (cover(round(y - 3 * k)) > 0.12 || cover(round(y - 5 * k)) > 0.12 || cover(round(y + 3 * k)) > 0.12) continue; const v = abs(y - Y); if (!best || v < best.v) best = { v, x: a / k, x2: b / k, y: y / k };
    }
    return best;
  }
  /** Does a box of the page have something printed in it? The line it stands on does not count. */
  function printed(G, [x, y, w, h], low) { const k = G.k, a = max(0, round(x * k)), b = min(G.w, round((x + w) * k)), t = max(0, round(y * k)), e = min(G.h, round(min(y + h, low) * k)), bg = ground(G, a, t, b - a, e - t); let n = 0; for (let q = t; q < e; q++) for (let p = a; p < b; p++) if (abs(G.g[q * G.w + p] - bg) > 45) n++; return n > max(8, (b - a) * (e - t) * 0.008); }
  let snapped = false; async function catchLine(css) { const at0 = { ...d.pos }, i = pg, G = await grey(i), { w, h } = shown(), b = paper.getBoundingClientRect(), far = min(26, max(5, (css * w) / b.width)); if (!G || i !== pg || d.pos.x !== at0.x || d.pos.y !== at0.y) return; const l = ruled(G, d.pos.x * w, d.pos.y * h, far); snapped = !!l; if (l) { d.pos.y = (l.y - 2.5) / h; if (d.pos.a === "start") d.pos.x = max(d.pos.x, (l.x + 2) / w); } draw(); }
  let down = null; const spot = (e, o = { x: 0, y: 0 }) => { const b = paper.getBoundingClientRect(); d.pos.x = min(1, max(0, (e.clientX - o.x - b.left) / b.width)); d.pos.y = min(1, max(0, (e.clientY - o.y - b.top) / b.height)); };
  sheetBox.addEventListener("pointerdown", (e) => { if (d.place !== "line" || !size0 || !e.isPrimary || e.button) return; const b = paper.getBoundingClientRect(); down = { x: e.clientX, y: e.clientY, on: e.target === grip, o: { x: e.clientX - b.left - d.pos.x * b.width, y: e.clientY - b.top - d.pos.y * b.height } }; if (down.on) { grip.setPointerCapture(e.pointerId); e.preventDefault(); stage.focus({ preventScroll: true }); } });
  sheetBox.addEventListener("pointermove", (e) => { if (!down || hypot(e.clientX - down.x, e.clientY - down.y) < 5) return; if (down.on) { down.moved = true; snapped = false; spot(e, down.o); draw(); } else if (e.pointerType !== "mouse") down = null; }); sheetBox.addEventListener("pointercancel", () => (down = null));
  sheetBox.addEventListener("pointerup", (e) => { const q = down; down = null; if (q?.on && q.moved) return catchLine(5); if (!q || q.on || hypot(e.clientX - q.x, e.clientY - q.y) > 8) return; spot(e); if (!d.pos.every) d.pos.p = pg; d.pos.set = true; snapped = false; draw(); catchLine(e.pointerType === "mouse" ? 9 : 14); });
  const arrows = (e) => { const k = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1] }[e.key]; if (!k || d.place !== "line" || e.target !== e.currentTarget || e.altKey || e.ctrlKey || e.metaKey) return; e.preventDefault(); const n = e.shiftKey ? 10 : 1; move(k[0] * n, k[1] * n)(); }; stage.addEventListener("keydown", arrows);
  /** The same page, large. A tap, a drag and the arrows work there too. */
  let big0 = null; function enlarge() {
    if (!f || big0) return; let z = 2; const view = el("div.cpn-view", { tabindex: "0", role: "group", "aria-label": "The page", onkeydown: arrows }), lab = kb("Whole width", () => { z = z > 1 ? 1 : 2; lab.textContent = z > 1 ? "Whole width" : "Zoom in"; draw(); if (z > 1) setTimeout(centre, 250); }), foot = el("div.cpn-foot2"), g = el("dialog.cpn-large", { "aria-label": "Larger view of the page", onclose: () => { big0 = null; stage.append(sheetBox, wait); stage.before(hint); pRow.nextSibling.after(hit); mover.prepend(steps); g.remove(); document.body.classList.remove("cpn-open"); draw(); look.focus({ preventScroll: true }); } }, el("div.cpn-bar", {}, el("p", {}, `Page ${num(pg + 1)}`), lab, button("Close", () => g.close(), ".small")), view, foot);
    const line = d.place === "line", centre = () => { const b = grip.hidden ? null : grip.getBoundingClientRect(), v = view.getBoundingClientRect(); if (d.place === "line" && b) view.scrollBy(b.left + b.width / 2 - v.left - v.width / 2, b.top + b.height / 2 - v.top - v.height / 2); else if (d.place === "top") view.scrollLeft = 1e5; else if (d.place === "foot") view.scrollTo((view.scrollWidth - view.clientWidth) / 2, 1e5); };
    view.append(sheetBox, wait); foot.append(hint, hit, ...(line ? [steps] : [])); document.body.append(g); document.body.classList.add("cpn-open"); g.showModal(); view.focus({ preventScroll: true }); big0 = { view, width: () => round(min(1600, (view.clientWidth - 20) * z)) }; draw(); setTimeout(centre, 350);
  }
  const here = () => d.place !== "line" || d.pos.every || d.pos.p === pg;

  /* 4. What comes out */
  const kind = [["zip", "A file for each name", "In one ZIP. Good for sending."], ["print", "One PDF for printing", "In the order of the list."]].map(([v, t, s]) => el("label.cpn-kind", {}, el("input", { type: "radio", name: "cpn-out", value: v, checked: v === d.out, onchange: () => { d.out = v; draw(); } }), el("span", {}, el("b", {}, t), el("small", {}, s)))), sides = el("select", { id: "cpn-sides", onchange: () => { d.sides = sides.value; say(sideBad); draw(); } }, [["", "Choose"], ["1", "On one side"], ["2", "On both sides"]].map(([v, t]) => el("option", { value: v }, t))), sideBad = el("p.bad", { hidden: true, role: "alert" }), sideF = el("div.fld", { hidden: true }, el("label", { for: "cpn-sides" }, "How do you print?", el("small", {}, "With both sides, each copy begins on a new sheet.")), sides);
  const big = el("p.note", { hidden: true }, "That is a lot. ", el("a", { href: tool("compress-pdf", "").href, target: "_blank", rel: "noopener" }, "Make the file smaller first"), ". It opens in a new tab, so your names stay here."), s4 = el("section.step.ct-words", {}, el("h2", {}, "4. What you get"), el("div.cpn-kinds", { role: "radiogroup", "aria-label": "What you get" }, kind), sideF, sideBad, big, el("p.small", {}, HONEST));
  const sum = el("p.small.ct-unused", { hidden: true, role: "status" }), go = el("button.btn", { type: "button", disabled: true, onclick: run }), plate = el("div.plate.work.ct-work.cpn-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2), side, el("div.ct-words.cpn-rest", {}, s3, s4)), el("section.step.run", {}, sum, el("p.acts", {}, go), m.box)); root.append(plate, res);
  trackLate(res, plate, () => JSON.stringify([f?.id, people().map((p) => [p.name, p.v]), d, line.value]));

  /* Showing */
  const asks = () => d.out === "print" && f?.pages % 2 && people().length > 1, est = (n) => { const one = base?.len || f.size, l = box.value.split("\n"), own = 700 + (l.filter((x) => /[^\x00-\xff’“”–]/.test(x)).length / l.length) * (d.out === "zip" ? 9500 : 3000); return d.out === "zip" ? n * (one + own) : one + n * (own + f.pages * 230); };
  let raf; function draw(all) { cancelAnimationFrame(raf); draw.all ||= all; raf = requestAnimationFrame(() => { const x = draw.all; draw.all = false; if (x) tell(); show2(); }); }
  async function show2() {
    const me = ++turn, ps = people(), n = ps.length; if (at >= n) at = 0; const p = ps[at] || null; go.disabled = working || !ready || !f || !js || !n; go.textContent = !f ? "Choose the PDF first" : !n ? "Add the names first" : `Make ${many(n, "copy", "copies")}`;
    for (const [i, b] of who.at || []) b.firstChild.setAttribute("aria-pressed", String(i === at)); const cur = who.at?.get(at); if (cur && who.clientHeight && who.scrollHeight > who.clientHeight + 4 && (cur.offsetTop < who.scrollTop || cur.offsetTop + cur.offsetHeight > who.scrollTop + who.clientHeight)) who.scrollTop = cur.offsetTop - who.clientHeight / 2;
    for (const b of picks.children) b.setAttribute("aria-pressed", String(b.dataset.p === d.place)); more.box.querySelectorAll(".fld")[2].hidden = d.place !== "across"; sideF.hidden = !asks(); if (sideF.hidden) say(sideBad);
    const t = d.place === "line" ? d.own : d.words, un = [...new Set([...t.matchAll(TOKEN)].map((x) => key(x[1])))], odd = un.filter((k) => !known(k)), gaps = R.cols.filter((c) => un.includes(key(c.n))).map((c) => [c.n, ps.filter((q) => !q.v[key(c.n)]).length]).filter((x) => x[1]); say(wordNote, [!clean(t) && "Only the name is written.", clean(t) && !un.includes("name") && "The name is not in these words. Press Name to put it in.", ...(n ? odd.map((k) => `Your list has no “${k}”, so [${k}] is printed as it is.`) : []), ...gaps.map(([c, k]) => `${many(k, "name")} ${k === 1 ? "has" : "have"} no ${c}. It is left out there.`)].filter(Boolean).join(" "));
    const total = f && n ? est(n) : 0; say(sum, !total ? "" : d.out === "zip" ? `${many(n, "copy", "copies")}, about ${weight(total)}` : `One PDF, ${many(n * f.pages + (asks() && d.sides === "2" ? n - 1 : 0), "page")}, about ${weight(total)}`); big.hidden = !(total > 1e8);
    side.classList.toggle("cpn-none", !f); whose.replaceChildren(p ? el("span", {}, `${num(at + 1)} of ${num(n)}: `) : "", p ? el("bdi", {}, p.name) : f ? "This is a sample. Add your names." : "Add a PDF and names to see a copy."); prev.disabled = next.disabled = n < 2; pRow.hidden = !f || f.pages < 2; pPrev.disabled = !pg; pNext.disabled = !f || pg >= f.pages - 1; pAt.textContent = f ? `Page ${num(pg + 1)} of ${num(f.pages)}` : "";
    const onLine = d.place === "line"; mover.hidden = !onLine || !f; say(hint, !onLine || !f ? "" : !d.pos.set ? "Tap the page where the name should start. The buttons below move it." : !here() ? `The name stands on page ${d.pos.p + 1}. Tap here to put it on this page.` : snapped ? "The name stands on the printed line." : ""); sheetBox.classList.toggle("tap", onLine); if (!f || !ready) return;
    const W = big0 ? big0.width() : stage.clientWidth - 2 * parseFloat(getComputedStyle(stage).paddingLeft); if (!(W > 0)) return; let c; try { c = await picture(pg, W); } catch (e) { if (me === turn) { wait.hidden = false; wait.textContent = "This page cannot be shown here."; } return; } if (me !== turn || !c) return; wait.hidden = true; size0 = c.size; const { w, h } = c.size, k = c.width / w; if (paper.pic !== c || paper.css !== c.css) { paper.css = c.css; paper.pic = c; paper.width = c.width; paper.height = c.height; paper.getContext("2d").drawImage(c, 0, 0); sheetBox.style.width = c.css + "px"; sheetBox.style.aspectRatio = `${c.width} / ${c.height}`; }
    ink.width = c.width; ink.height = c.height; const q = here() && place(d, text(p || { name: "Marta Lindqvist", v: {} }, p ? at : 0, n || 30) || " ", w, h); if (q) paint(ink.getContext("2d"), q, k); const said = q ? q.lines.map((l) => l.t).join(" ") : "nothing"; (big0?.view || stage).setAttribute("aria-label", `Page ${pg + 1} of ${f.pages}. Written on it: ${said}.${onLine ? " Arrow keys move it." : ""}`);
    grip.hidden = !(q && onLine); if (q?.box && onLine) { const r = c.css / w, [x, y, bw, bh] = q.box, hh = max(44, bh * r), ww = max(44, bw * r + 12); Object.assign(grip.style, { left: x * r - (ww - bw * r) / 2 + "px", top: y * r - (hh - bh * r) / 2 + "px", width: ww + "px", height: hh + "px" }); }
    let words = false; if (q?.box) { const G = await grey(pg); if (me !== turn) return; words = !!G && printed(G, q.box, onLine ? d.pos.y * h + 0.8 : 1e9); }
    const on = q?.box && d.out === "zip" ? [...new Set(over.filter(([i, r]) => (onLine && !d.pos.every ? i === d.pos.p : true) && (i === pg || !onLine || d.pos.every) && r[0] < q.box[0] + q.box[2] && r[0] + r[2] > q.box[0] && r[1] < q.box[1] + q.box[3] && r[1] + r[3] > q.box[1]).map((x) => x[0] + 1))] : []; say(hit, [words && (onLine ? "The name lies on other words here. Move it a little." : "The name lies on other words on this page. Choose another place or a smaller size."), on.length > 0 && `On page ${list(on)} a box to fill in or a comment lies at this place. It may cover the name. Choose another place, or look at the first copy before you send them.`].filter(Boolean).join(" "));
  }
  /** One page as a picture, as wide as the place for it. */
  async function picture(i, W) {
    const wide0 = window.innerWidth >= 900, k0 = `${i}|${W}`; if (pics.has(k0)) return pics.get(k0); const j = js; if (!j) return null; wait.hidden = false; wait.textContent = "Drawing the page"; const p = await j.getPage(i + 1), v = p.getViewport({ scale: 1 }), most = wide0 ? max(360, innerHeight - 330) : innerHeight * 0.8, cs = big0 ? W : min(W, (most * v.width) / v.height), c = await render(p, { width: cs * min(3, max(1.5, devicePixelRatio || 1)), max: 5e6 }); if (j !== js) return null; c.css = cs; c.size = { w: v.width, h: v.height }; if (pics.size > 6) pics.delete(pics.keys().next().value); pics.set(k0, c); return c;
  }
  let w0 = 0; new ResizeObserver(() => { if (abs(stage.clientWidth - w0) > 2) { w0 = stage.clientWidth; draw(); } }).observe(stage);

  /* Making the copies */
  /** A question over the page. For a moment it takes no answer, so the second tap of a double tap is not one. */
  function ask(title, body, bs) { const r = dialog(title, el("p", {}, body), bs), g = [...document.querySelectorAll("dialog.dlg")].at(-1), t = performance.now(), stop = (e) => { if (performance.now() - t < 700) { e.preventDefault(); e.stopImmediatePropagation(); } }; for (const e of ["click", "submit", "keydown"]) g.addEventListener(e, stop, true); return r; }
  const goTo = (n) => { n.scrollIntoView({ block: "center" }); (n.matches("button,input,select,textarea,[tabindex]") ? n : n.querySelector("button,input,select,textarea") || n).focus({ preventScroll: true }); };
  /** What is not clear is asked before anything is made. */
  async function settled() {
    const BACK = { label: "Go back", ghost: true, value: () => null };
    if (odd.length) { const l = odd, [q, a, b] = askOdd(), w = await ask(l.length === 1 ? "Is this a name?" : "Are these names?", `${l.map((p) => `Line ${p.row}: ${quote(p)}`).slice(0, 6).join(", ")}${l.length > 6 ? ` and ${l.length - 6} more` : ""}. ${l.length === 1 ? "It looks" : "They look"} different from the rest of the list.`, [{ label: a, value: () => "out" }, { label: b, ghost: true, value: () => "in" }, BACK]); if (!w) { goTo(oddBox); return false; } w === "out" ? leave(l) : agree(l); if (!people().length) return false; }
    const { groups, same: rep } = same();
    if (groups.length && twice !== sigTwice()) { const g = groups[0], one = groups.length === 1, a = await ask(one ? `${g[0].name} stands ${g.length === 2 ? "twice" : many(g.length, "time")}` : `${many(groups.length, "name")} stand more than once`, one ? "It can be two people with the same name, or one by mistake." : `${list(groups.map((q) => q[0].name))}. It can be people with the same name, or a mistake.`, [{ label: one ? `Make ${g.length} copies` : "Make a copy each time", value: () => "all" }, rep.length > 0 && { label: "Only one copy each", ghost: true, value: () => "one" }, BACK].filter(Boolean)); if (!a) { goTo(box); return false; } twice = sigTwice(); twiceWay = a; draw(true); }
    const { no } = troubled(); if (no.length) { const rest = people().length - no.length, can = !ownWords() && rest > 0; if (!(await ask("Some letters are missing on this device", noLetters(no), [can && { label: `Leave ${no.length === 1 ? "this name" : `these ${num(no.length)} names`} out and make ${many(rest, "copy", "copies")}`, value: () => true }, { label: "Go back", ghost: can, value: () => null }].filter(Boolean)))) { goTo(ownWords() ? line : box); return false; } leave(no); }
    const t = d.place === "line" ? d.own : d.words; if (clean(t) && !/\[\s*name\s*\]/i.test(t) && !(await ask("The name is not on the page", "The words have no [Name] in them. The copies would differ only in the name of the file.", [{ label: "Go back", value: () => null }, { label: "Make them without the name", ghost: true, value: () => true }]))) { goTo(line); return false; }
    if (d.place === "line" && !d.pos.set) { toPage(); stage.focus({ preventScroll: true }); toast("Tap the page where the name should start, or press an arrow key."); return false; } if (asks() && !d.sides) { say(sideBad, "Choose first if you print on one side or on both."); goTo(sides); return false; } return true;
  }
  async function run() {
    if (working || asked) return; asked = true; let ok; try { clearTimeout(timer); await read(); ok = f && people().length && (await settled()); } finally { asked = false; } if (!ok) return; working = true; const t0 = performance.now(), ps = people(), n = ps.length, x = f, o = { ...d, pos: { ...d.pos } }, only = o.place === "line" && !o.pos.every ? o.pos.p : null, say0 = ps.map((p, i) => text(p, i, n) || p.name), lays = (i, spots) => spots.map((s) => ({ ...place(o, say0[i], s.w, s.h), w: s.w, h: s.h })), nm = fileNames(stem(x.name), ps); res.hidden = true; res.used = res.sig(); go.disabled = true; const files = []; let e, r, bs = null;
    try {
      m.set(0.03, "Reading the PDF"); await tick(); if (n && HINDI.test(say0.join())) await needHindi(false).catch(() => {});
      if (o.out === "print") r = await forPrint(x, only, lays, n, o.sides === "2", (i) => m.set(0.1 + (0.75 * i) / n, `Copy ${num(i)} of ${num(n)}`));
      else { const k = x.id + "|" + only; if (base?.k !== k) base = { ...(await makeBase(x, only)), k }; bs = base; let t = 0; for (let i = 0; i < n; i++) { if (Date.now() - t > 60) { m.set(0.1 + (0.88 * i) / n, `Copy ${num(i + 1)} of ${num(n)}`); await tick(); t = Date.now(); } files.push({ name: nm[i], who: ps[i].name, ...(await bs.copy(lays(i, bs.spots))) }); } }
      m.done();
    } catch (q) { e = q; }
    working = false; draw(); const show = (l, cutShort) => { const each = `${only != null ? `page ${only + 1}` : bs.n === 1 ? "the page" : bs.n === 2 ? "both pages" : `all ${num(bs.n)} pages`}`; zips(l, `${many(l.length, "copy", "copies")}. Each has its own words on ${each}.${cutShort ? ` Stopped before the other ${num(n - l.length)}.` : ""}${bs.signed ? " The signature is no longer valid in them." : ""}${x.wasLocked ? " They open without a password." : ""}`, x); };
    if (e) { const got = files.slice(); m.fail(e, false, got.length ? { say: `Stopped after ${num(got.length)} of ${num(n)}. Your PDF and names are still here.`, acts: [kb(got.length === 1 ? "Keep this copy" : `Keep these ${num(got.length)}`, () => { m.done(); show(got, true); })] } : { say: "Stopped. Your PDF and names are still here." }); return; }
    const rest = 650 - (performance.now() - t0); if (rest > 0) await new Promise((q) => setTimeout(q, rest)); // the second tap of a double tap must not land on the result
    if (o.out === "zip") return show(files); const sheetsN = o.sides === "2" ? n * Math.ceil(x.pages / 2) : r.pages;
    results(res, [out(`${fileName(stem(x.name), 120)}, ${many(n, "copy", "copies")}.pdf`, r.b)], { did: "Put a name on each copy", note: `${many(n, "copy", "copies")} on ${many(r.pages, "page")}, in the order of your list.${r.empty ? ` ${many(r.empty, "empty page")} added, so each copy begins on a new sheet.` : ""}${r.signed ? " The signature is no longer valid in it." : ""}${r.filled ? " Filled boxes and comments are now part of the page." : ""}`, html: el("div", {}, el("p.note", {}, `Print at actual size. ${asks() || n * x.pages > 1 ? `You need ${many(sheetsN, "sheet")} of paper${o.sides === "2" ? " with both sides, flipped on the long edge" : o.sides === "1" || x.pages % 2 ? " on one side" : " on one side, or half as many on both"}.` : ""}`), el("p.small", {}, HONEST)) });
  }
  let asked = false;
  /** The copies as a ZIP. A very large lot comes in parts of a hundred. */
  function zips(l, note, x) {
    const all = l.reduce((a, q) => a + q.size, 0), title = fileName(stem(x.name), 100), parts = []; if (all > PARTS && l.length > 1) { let p = [], s = 0; for (const q of l) { if (p.length === STEP || (p.length && s + q.size > 1e9)) { parts.push(p); p = []; s = 0; } p.push(q); s += q.size; } parts.push(p); } else parts.push(l);
    let outs; try { let at0 = 1; outs = parts.map((p, i) => { const a = at0; at0 += p.length; return out(parts.length > 1 ? `${title}, part ${i + 1}, ${a} to ${at0 - 1}.zip` : `${title}, ${many(l.length, "copy", "copies")}.zip`, zipOf(p), { note: many(p.length, "file") }); }); } catch (e) { return m.fail(e, false); }
    const rows = el("ul.cpn-files"), one = el("details.plus", { ontoggle: () => { if (!rows.children.length) rows.append(...l.map((q) => el("li", {}, el("span", {}, el("bdi", {}, q.name), el("small", {}, size(q.size))), kb("Download", () => download(q.blob, q.name), { "aria-label": "Download " + q.name })))); } }, el("summary", {}, `Save one copy alone, or read the ${num(l.length)} file names`), rows);
    results(res, outs, { did: "Put a name on each copy", note: note + (parts.length > 1 ? ` They come in ${parts.length} ZIP files. Save each one with its own button.` : ""), html: el("div", {}, one, el("p.small", {}, HONEST)) });
    if (parts.length > 1) { const b = [...res.querySelectorAll(".acts .btn")].find((q) => /^Download all/.test(q.textContent)); if (b) b.hidden = true; } // a ZIP of ZIPs would have to fit into the memory
  }

  line.value = d.words; words.chips(); tell(); draw(); start().then(async () => { ready = true; await read(); root.dataset.names = "1"; }).catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page."), false); });
  /** From the desk: a PDF, and a list if there is one. */
  return { take(fs) { const l = [...fs], p = l.filter((x) => /\.pdf$/i.test(x.name) || x.type === "application/pdf"), t = l.find((x) => /\.(csv|tsv|txt|xls[xm]?)$/i.test(x.name)); if (t) sheet.take([t]); return p.length || !t ? dz.take(p.length ? p : l) : null; } };
}
export { readNames, strangers, fileNames, wordsOf };
export default { "copy-per-name": { mount } };
