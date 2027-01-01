// Statement months joined: which days each bank statement covers, a row of months that shows the gaps, then one PDF in order or a ZIP of the untouched originals.
// Dates come from the printed period, else from the first and last line. What is not clear is asked, never guessed. Nothing is written into the browser.
import { L, el, out, rows, readPage, openJs, openLib, savePdf, zipAll, plural, tick, UserError } from "./core.js";
import { dropzone, dialog, field, meter, results, busy } from "./ui.js";
import { dateOf, statement } from "./lines.js";
import { dayWay } from "./langs.js";

/* ---------- Days, as whole numbers ---------- */
const NAMES = "January February March April May June July August September October November December".split(" "), SHORT = NAMES.map((n) => n.slice(0, 3));
const day = (y, m, d) => { const t = new Date(Date.UTC(y, m - 1, d)); return m > 0 && m < 13 && d > 0 && t.getUTCMonth() === m - 1 ? t / 864e5 : null; };
const ymd = (n) => { const t = new Date(n * 864e5); return [t.getUTCFullYear(), t.getUTCMonth() + 1, t.getUTCDate()]; };
const iso = (n) => new Date(n * 864e5).toISOString().slice(0, 10), unIso = (s) => (s ? day(...s.split("-").map(Number)) : null);
/** Months are counted through: year * 12 + month from 0. */
const monOf = (n) => { const [y, m] = ymd(n); return y * 12 + m - 1; }, first = (k) => Date.UTC(Math.floor(k / 12), k % 12, 1) / 864e5, last = (k) => first(k + 1) - 1, yearOf = (k) => Math.floor(k / 12);
const span = (a, b) => { const [y, m, d] = ymd(a), [Y, M, D] = ymd(b); const Z = dayWay === "en-US"; return a === b ? (Z ? `${SHORT[m - 1]} ${d}, ${y}` : `${d} ${SHORT[m - 1]} ${y}`) : Z ? `${SHORT[m - 1]} ${d}${y === Y ? "" : ", " + y} to ${SHORT[M - 1]} ${D}, ${Y}` : `${d} ${SHORT[m - 1]}${y === Y ? "" : " " + y} to ${D} ${SHORT[M - 1]} ${Y}`; };
/** "March 2026", "March and April 2026", "November 2025 to October 2026", or the days when it is not whole months. */
function period(a, b) {
  const m = monOf(a), n = monOf(b); if (a !== first(m) || b !== last(n)) return span(a, b);
  return m === n ? `${NAMES[m % 12]} ${yearOf(m)}` : `${NAMES[m % 12]}${yearOf(m) === yearOf(n) ? "" : " " + yearOf(m)} ${n === m + 1 ? "and" : "to"} ${NAMES[n % 12]} ${yearOf(n)}`;
}
const and = (l) => (l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " and " + l.at(-1));

/* ---------- Words that say a date or a period, in some languages ---------- */
const MONTHS = new Map(), bare = (s) => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").normalize("NFC");
for (const l of ["january february march april may june july august september october november december", "jan feb mar apr may jun jul aug sep oct nov dec", "janvier fevrier mars avril mai juin juillet aout septembre octobre novembre decembre", "januar februar marz april mai juni juli august september oktober november dezember", "janv fevr maerz avr mei juin juil aou sept okt nov dez", "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre", "ene febr mrt abr maj giu lug ago set out nov dic", "janeiro fevereiro marco abril maio junho julho agosto setembro outubro novembro dezembro", "gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre", "gen fev maart apr mag jun jul agu sett ott nov des", "januari februari maret april mei juni juli agustus september oktober november desember", "ocak subat mart nisan mayis haziran temmuz agustos eylul ekim kasim aralik", "जनवरी फरवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर", "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितम्बर अक्तूबर नवम्बर दिसम्बर", "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر"]) l.split(" ").forEach((w, i) => MONTHS.set(bare(w), i));
const digit = (c) => { const n = c.charCodeAt(0); return String(n - (n >= 0x966 ? 0x966 : n >= 0x6f0 ? 0x6f0 : 0x660)); }, monthIn = (w) => MONTHS.get(bare(w));
/** One line of the page with plain digits and English short months, so that dateOf can read its dates. */
const plain = (s) => s.replace(/[٠-٩۰-۹०-९]/g, digit).replace(/(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日/g, "$1-$2-$3").replace(/\s+/g, " ")
  .replace(/(\d{1,2})(?:er|st|nd|rd|th|º|ª|\.)?(?:[./-]|\s+)?(?:de\s+)?(\p{L}[\p{L}\p{M}]{2,})(?:\.?(?:[\s,]+|[./-])(?:del?\s+)?(\d{4}|\d{2})(?![\d./:,-]))?/gu, (all, d, w, y, at, str) => { const m = monthIn(w), was = /(\p{L}[\p{L}\p{M}]*)\.? $/u.exec(str.slice(0, at)); if (m == null || (was && monthIn(was[1]) != null)) return all; const more = y?.length === 2 && /^[\s-]*(\p{L}[\p{L}\p{M}]*)/u.exec(str.slice(at + all.length)); return more && monthIn(more[1]) != null ? all : `${d} ${SHORT[m]}${y ? " " + y : /\s$/.test(all) ? " " : ""}`; });
const MON = "(?:jan|feb|mar|apr|may|june?|july?|aug|sept?|oct|nov|dec)[a-z]*", DATES = new RegExp(`(?<![\\d./])(?:\\d{4}[-/.]\\d{1,2}[-/.]\\d{1,2}|\\d{1,2}[-/.]\\d{1,2}[-/.](?:\\d{4}|\\d{2})|\\d{1,2} \\d{1,2} \\d{4}|\\d{1,2} ${MON}(?:[ ,]+\\d{4}| \\d{2})?|${MON}\\.? \\d{1,2}(?:[ ,]+\\d{4})?)(?!\\d)`, "gi");
const LINK = "(?:to|until|till|upto|through|thru|bis|au|al|a|ate|hasta|tot|sampai|hingga|se|से|إلى|الى)", FROM = /(?:from|between|start(?:ing)?|begin(?:ning)?|period|von|vom|du|del?|desde|dal|van|dari|من)(?: date| on)?\W*$/i, TO = new RegExp(`(?:\\b|^|\\s)(?:${LINK}|end(?:ing)?|and)(?: date| on)?\\W*$`, "i"), JUST = new RegExp(`^\\s*(?:[-–—~]|\\W{0,3}${LINK}(?: date)?\\W{0,3})\\s*$`, "i");
const ABOUT = /period|statement|from|between|zeitraum|auszug|periode|periodo|releve|extracto|extrato|estratto|अवधि|विवरण|الفترة|كشف/i;

/** The dates of one line: [{d: from dateOf, i: where, n: how long}] */
const datesIn = (t) => [...t.matchAll(DATES)].map((m) => ({ d: dateOf(m[0]), i: m.index, n: m[0].length })).filter((x) => x.d);
/** A period in the lines above the first payment: {a, b} as dateOf gives them, or {m} for "Statement for March 2026". */
function printed(ls) {
  const found = [];
  ls.forEach((l, i) => {
    for (const [t, two] of [[l.t, 0], ...(ls[i + 1]?.page === l.page ? [[l.t + " " + ls[i + 1].t, 1]] : [])]) {
      const ds = datesIn(t); for (let k = 1; k < ds.length; k++) {
        const p = ds[k - 1], q = ds[k], pre = bare(t.slice(0, p.i)), mid = bare(t.slice(p.i + p.n, q.i)); if (!q.d.y || (k > 1 && JUST.test(mid) && !FROM.test(pre))) continue;
        if (JUST.test(mid) || (FROM.test(pre) && TO.test(mid))) found.push({ a: p.d, b: q.d, w: (ABOUT.test(pre) ? 0 : 2) + two });
      }
      if (found.length) break;
    }
  });
  if (found.length) return found.sort((x, y) => x.w - y.w)[0];
  for (const l of ls) { const m = new RegExp(`(?:statement|period|month|auszug|releve|extracto|extrato)[^\\d]{0,30}?\\b(${MON}|\\p{L}{3,})[ ,./-]+((?:19|20)\\d\\d)(?!\\d)`, "iu").exec(bare(l.t)), k = m && monthIn(m[1]); if (k != null) return { m: +m[2] * 12 + k }; }
  return null;
}
/** The last digits of the account number, from the lines above the first payment. */
const LABEL = /(?:\b(?:account|acct|acc|a\/c|iban|card|konto(?:nummer|nr)?|compte|cuenta|conta|conto|rekening|hesap)\b|खाता|الحساب)(?:[\s.]*(?:number|no|num|nr|nummer|n°|nº|#|numero|ending|ends|in|with|संख्या|رقم)\b\.?|[\s.]*n?[°º#])*/i, NUMBER = /^[\s.:#\-]*((?:[a-z]{2}\d{2}\s?(?:[a-z]{4}\s?)?)?[\dx*•·][\dx*•·\s-]*)/i;
function account(ls) {
  const take = (t, ends) => { const m = NUMBER.exec(t.replace(DATES, "|")), s = m?.[1].replace(/[^\dx*•·]/gi, "") || "", d = /\d+$/.exec(s)?.[0] || ""; return d.length > 2 && (s.length > 4 || ends) ? d.slice(-4) : null; };
  for (const [i, l] of ls.entries()) for (const [k, s] of l.segs.entries()) {
    const t = plain(s.text), m = LABEL.exec(bare(t)); if (!m) continue; const rest = bare(t).slice(m.index + m[0].length), ends = /end/.test(m[0]); let got = take(rest, ends); if (got) return got;
    if (/\p{L}/u.test(rest)) continue; if (l.segs[k + 1] && (got = take(plain(l.segs[k + 1].text), ends))) return got;
    const under = ls[i + 1]?.page === l.page && ls[i + 1].segs.find((q) => Math.abs(q.x - s.x) < 24); if (under && (got = take(plain(under.text), false))) return got;
  }
  return null;
}
/** First and last balance, only when every line adds up from one to the other. */
function balances(st) {
  const seq = st?.seq || [], step = (e) => (e.amt != null && e.dir ? (e.dir === "in" ? e.amt : -e.amt) : null);
  for (const l of [seq, [...seq].reverse()]) for (const marked of [true, false]) for (const k of [1, -1]) {
    const val = (e) => (marked && e.neg ? -e.bal : e.bal), e0 = l[0]; if (!e0) return null; const s0 = e0.am ? step(e0) : 0; if (e0.bal == null || s0 == null) continue;
    let at = val(e0) - k * s0, n = 0, ok = true; const start = at; for (const e of l) { if (e.am) { const s = step(e); if (s == null) { ok = false; break; } at += k * s; n++; } if (e.bal != null && val(e) !== at) { ok = false; break; } }
    if (ok && (n || l.length > 1)) return { start, end: at };
  }
  return null;
}
const RAW = (p, indian) => (p < 0 ? "-" : "") + Math.floor(Math.abs(p) / 100).toLocaleString(indian ? "en-IN" : "en-US") + "." + String(Math.abs(p) % 100).padStart(2, "0");
async function signed(file) { const n = 2097152, de = new TextDecoder("latin1"); for (let i = 0; i < file.size; i += n) if (/\/ByteRange\s*\[\s*\d+\s+\d+\s+\d*[1-9]/.test(de.decode(await file.slice(i, i + n + 80).arrayBuffer()))) return true; return false; }

/** Everything one file says, before it is settled how its dates are to be read. */
async function read(f, ocr, say) {
  const d = await openJs(f.bytes), pgs = [], x = { f, scan: false, ocr, per: null, tx: [], evid: [], full: [], acc: null, bal: null, txt: "" };
  try { for (let i = 1; i <= d.numPages; i++) { say((i - 1) / d.numPages, i, d.numPages); const pg = await d.getPage(i), r = await readPage(pg, { ocr: ocr ? "auto" : "off" }); if (r.needs) x.scan = true; pgs.push({ no: i, items: r.items, h: r.draw.h, scanned: r.scanned }); pg.cleanup(); if (!(i % 5)) await tick(); } } finally { d.loadingTask.destroy().catch(() => {}); }
  let st = null; try { st = statement(pgs); } catch (e) { console.warn(e); }
  const tx = st?.tx || [], ls = pgs.flatMap((p) => rows(p.items).map((r) => ({ page: p.no, y: r.y, segs: r.segs, t: plain(r.segs.map((s) => s.text).join("   ")) }))), top = tx[0] && Math.min(...tx.filter((t) => t.page === tx[0].page).flatMap((t) => t.boxes.map((b) => b.y)));
  const pay = ls.map((l) => { const ds = datesIn(l.t); for (const q of ds) { x.evid.push(q.d); if (q.d.y) x.full.push(q.d); } return ds[0] && !/[\p{L}\d]/u.test(l.t.slice(0, ds[0].i)) && /\d[.,]\d{2}(?!\d)/.test(l.t.slice(ds[0].i + ds[0].n)) ? { page: l.page, date: ds[0].d } : null; });
  const cut = tx.length ? ls.findIndex((l) => l.page > tx[0].page || (l.page === tx[0].page && l.y >= top - 1)) : pay.findIndex(Boolean), head = ls.slice(0, cut < 0 ? 60 : cut);
  x.tx = tx.filter((t) => t.date).map((t) => ({ page: t.page, date: t.date })); if (!x.tx.length && pay.filter(Boolean).length > 1) x.tx = pay.filter(Boolean);
  x.per = printed(head); x.acc = account(head); x.bal = balances(st); x.txt = ls.map((l) => l.t).join("\n"); x.sig = await signed(f.file); x.indian = /\d,\d{2},\d{3}/.test(x.txt); return x;
}

/* ---------- From what was read to days ---------- */
const open2 = (d) => !d.named && d.a !== d.b, on = (d, o, y = d.y) => (y ? (o === "m" && !d.named ? day(y, d.a, d.b) : day(y, d.b, d.a)) : null);
/** "d" or "m" when a day over 12 in the file settles which number is the day. */
const own = (x) => { const l = x.evid.filter((d) => !d.named), a = l.some((d) => d.a > 12), b = l.some((d) => d.b > 12); return a === b ? null : a ? "d" : "m"; };
function lineDays(x, o) {
  const end = x.per?.m != null ? last(x.per.m) : x.per?.b?.y ? on(x.per.b, o) : null, run = (hi) => x.tx.map((t) => { let n = on(t.date, o); if (!t.date.y && hi > 0) { const y = ymd(hi)[0]; n = [y, y - 1].map((q) => on(t.date, o, q)).find((q) => q != null && q <= hi) ?? null; } return { n, page: t.page }; }).filter((t) => t.n != null);
  // A short printed period settles the year of lines without one, so that a later date elsewhere in the file does not.
  if (end != null) { let a = x.per.m != null ? first(x.per.m) : on(x.per.a, o, x.per.a.y || x.per.b.y); if (a > end) a -= 366; const r = run(end + 31); if (a != null && end - a < 100 && r.length && r.every((t) => t.n >= a - 31)) return r; }
  return run(Math.max(...x.full.map((d) => on(d, o)).filter((n) => n != null)));
}
/** {a, b: the days said, c, d: the days it stands for, soft: the ends may be a little off, how} */
function covers(x, o) {
  const ds = lineDays(x, o), lo = Math.min(...ds.map((t) => t.n)), hi = Math.max(...ds.map((t) => t.n)); let a = null, b = null;
  if (x.per?.m != null) { a = first(x.per.m); b = last(x.per.m); } else if (x.per) { b = on(x.per.b, o); const y = x.per.b.y; a = x.per.a.y ? on(x.per.a, o) : [y, y - 1].map((q) => on(x.per.a, o, q)).find((q) => q != null && q <= b) ?? null; }
  if (a != null && b != null && a <= b && b - a < 1100 && !(ds.length && (hi < a || lo > b))) return { a, b, c: a, d: b, how: "Dates from the printed period." };
  if (!ds.length) return null; const one = monOf(lo) === monOf(hi);
  return { a: lo, b: hi, c: one ? first(monOf(lo)) : lo, d: one ? last(monOf(lo)) : hi, soft: !one, how: "Dates from the first and last line." };
}

/* ---------- The page ---------- */
function mount(root) {
  let all = [], told = null, apart = true, newest = false, queue = [], reading = false, next = 0; const quiet = new Set();
  const btn = (label, onclick, k, cls = ".ghost.small") => el("button.btn" + cls, { type: "button", onclick, ...(k && { "data-k": k }) }, label);
  const dz = dropzone({ multi: true, label: "Choose all statements at once", onfiles: (l) => { queue.push(...l.map((f) => ({ f }))); return pump(); } }), rm = meter({ stop: "This page is still being read." }), m = meter({ stop: true });
  const seen = el("section.step", { hidden: true }, el("h2", {}, "2. Which months are there")), body = el("div"), live = el("p.vh", { role: "status" }); seen.append(live, body);
  const how = el("section.step", { hidden: true }, el("h2", {}, "3. How to save them")), hbody = el("div"); how.append(hbody);
  const signed = el("p.jm-signed", { hidden: true }), go = el("button.btn", { type: "button", onclick: () => join() }), zip = el("button.btn.ghost", { type: "button", onclick: () => pack() }, "Make a ZIP, in order"), run = el("section.step.run", { hidden: true }, el("h2", {}, "Save"), signed, el("p.acts", {}, go, zip), m.box);
  const out1 = el("section.plate.out", { hidden: true, "aria-label": "Result" }), plate = el("div.plate.work.jm", {}, el("section.step", {}, el("h2", {}, "1. Your statements"), dz.box, rm.box), seen, how, run); root.append(plate, out1);

  async function pump() {
    if (reading) return; reading = true; wipe(); draw(); let k = 0, n = queue.length;
    try {
      while (queue.length) {
        const { f, at } = queue[0]; n = k + queue.length; let x;
        try { x = await read(f, at != null, (p, i, c) => rm.set((k + p) / n, `Reading statement ${k + 1} of ${n}, page ${i} of ${c}`)); } catch (e) { if (e?.name === "Stopped" || rm.stopping) throw e; console.warn(e); x = { f, per: null, tx: [], evid: [], full: [], acc: null, bal: null, txt: "", sig: false, failed: true }; }
        queue.shift(); k++; const old = all.findIndex((y) => y.id === at); if (old >= 0) all[old] = { ...x, id: at, typed: all[old].typed, said: all[old].said }; else all.push({ ...x, id: next++ });
      }
      rm.done();
    } catch (e) { const left = queue; queue = []; rm.fail(e, false, { say: `Stopped. ${plural(all.length, "statement")} of ${all.length + left.length} were read.`, acts: [btn("Read the rest", () => { queue.push(...left); pump(); })] }); }
    reading = false; draw();
  }
  const wipe = () => { out1.hidden = true; out1.replaceChildren(); };
  const change = (k) => { wipe(); draw(k); };

  /** Settles the dates, then sorts the files into accounts. */
  function settle() {
    const known = new Set(all.map(own).filter(Boolean)), any = known.size === 1 ? [...known][0] : null; let ask = null, asked = false;
    for (const x of all) {
      const o = own(x) || any || told, d = x.per?.m != null || x.per === null ? null : [x.per.a, x.per.b].find(open2), q = d || (!x.per && x.tx.map((t) => t.date).find(open2)); x.ord = o || "d"; x.wait = !x.typed && !o && !!q;
      if (q && !own(x) && !any && !x.typed) { asked = true; if (!o) ask ||= q; } x.at = x.typed || (x.wait ? null : covers(x, x.ord));
    }
    const same = (a, b) => a.endsWith(b) || b.endsWith(a), gs = [], use = all.filter((x) => !x.off);
    for (const x of use) { const a = x.said || x.acc; if (!a) continue; const g = gs.find((g) => same(g.acc, a)); if (g) { g.l.push(x); if (a.length > g.acc.length) g.acc = a; } else gs.push({ acc: a, l: [x] }); }
    const none = use.filter((x) => !(x.said || x.acc)); if (none.length) if (gs.length === 1) gs[0].l.push(...none); else gs.push({ acc: null, l: none });
    for (const g of gs) { g.l.sort((x, y) => (x.at ? 0 : 1) - (y.at ? 0 : 1) || (x.at ? x.at.a - y.at.a || x.at.b - y.at.b : 0) || x.id - y.id); look(g); }
    return { gs: gs.sort((a, b) => (a.acc ? 0 : 1) - (b.acc ? 0 : 1)), ask, asked, two: gs.filter((g) => g.acc).length > 1 };
  }
  /** Gaps, files that hold the same days, and the balances of one account. */
  function look(g) {
    const l = g.l.filter((x) => x.at); g.gaps = []; g.same = []; g.over = []; g.money = null; if (!l.length) return; g.c = Math.min(...l.map((x) => x.at.c)); g.d = Math.max(...l.map((x) => x.at.d));
    l.forEach((x, i) => { for (const y of l.slice(i + 1)) { const a = Math.max(x.at.a, y.at.a), b = Math.min(x.at.b, y.at.b), twin = alike(x, y); if (twin || (x.at.a === y.at.a && x.at.b === y.at.b)) { g.same.push({ x, y, twin }); break; } else if (b > a) g.over.push({ x, y, a, b }); } });
    let end = l[0].at.d, soft = l[0].at.soft, was = l[0], pairs = 0; const steps = [], odd = (x) => g.same.some((q) => !q.twin && (q.x === x || q.y === x));
    for (const x of l.slice(1)) {
      const { c, d } = x.at, n = c - end - 1; let gap = null; if (n > 0 && !((soft || x.at.soft) && n < 25)) g.gaps.push((gap = { a: end + 1, b: c - 1 }));
      if (x.at.a > was.at.b && !gap) pairs++; if (x.at.a > was.at.b && was.bal && x.bal && !odd(was) && !odd(x)) { const fit = was.bal.end === x.bal.start; if (gap) gap.still = fit; else steps.push({ was, x, fit }); }
      if (d > end || (d === end && !x.at.soft)) { end = Math.max(end, d); soft = x.at.soft; was = x; }
    }
    g.pairs = pairs; g.steps = steps;
    const u = g.l.filter((x) => !x.at); u.forEach((x, i) => { const y = u.slice(i + 1).find((y) => alike(x, y)); if (y) g.same.push({ x, y, twin: true }); });
  }
  const alike = (x, y) => (x.f.file.size === y.f.file.size && x.f.bytes.length === y.f.bytes.length && x.f.bytes.every((b, i) => b === y.f.bytes[i])) || (x.txt.length > 80 && x.txt === y.txt);
  const nameOf = (g) => (g.acc ? `Account ending ${g.acc}` : "Account number not read"), q = (x) => `“${x.f.name}”`;

  function draw(key) {
    const s = settle(), n = all.filter((x) => !x.off).length, k = key || document.activeElement?.dataset?.k; seen.hidden = !all.length; how.hidden = !all.length || reading || !!s.ask; run.hidden = !all.length || reading; if (!all.length) return; busy(true);
    const kids = [];
    if (s.asked) { const d = s.ask || asking, a = s.ask ? null : told, say = (o) => { const [i, j] = o === "m" ? [d.b, d.a] : [d.a, d.b]; return dayWay === "en-US" ? `${NAMES[j - 1]} ${i}` : `${i} ${NAMES[j - 1]}`; }; asking = d; kids.push(el("div.jm-ask", { role: "group", "aria-label": "How dates are written" }, el("p", {}, el("b", {}, `Is ${d.raw} the ${say("d")} or the ${say("m")}?`)), el("p.small", {}, "No date in these files makes it clear. Your answer is used for all of them."), el("div.jm-two", {}, ["d", "m"].map((o) => pick(`The ${say(o)}`, a === o, () => { told = o; change("o" + o); }, "o" + o))))); }
    if (s.two) kids.push(el("div.jm-ask", { role: "group", "aria-label": "More than one account" }, el("p", {}, el("b", {}, `${{ 2: "Two", 3: "Three", 4: "Four" }[s.gs.filter((g) => g.acc).length] || s.gs.filter((g) => g.acc).length} accounts: ending ${and(s.gs.filter((g) => g.acc).map((g) => g.acc))}.`), " Join them apart?"), el("div.jm-two", {}, pick("Yes, one file for each", apart, () => { apart = true; change("a1"); }, "a1"), pick("No, all in one file", !apart, () => { apart = false; change("a0"); }, "a0"))));
    for (const g of s.gs) kids.push(...group(g, s.gs.length > 1));
    const off = all.filter((x) => x.off); if (off.length) kids.push(el("h3", {}, "Left out"), el("ul.jm-files", {}, off.map((x) => el("li", {}, el("div", {}, el("b", {}, x.f.name), el("span", {}, plural(x.f.pages, "page"))), el("div.jm-do", {}, btn("Put back", () => { x.off = false; change("c" + x.id); }, "b" + x.id))))));
    body.replaceChildren(...kids); live.textContent = s.ask ? "One question before the months can be shown." : s.gs.map((g) => (s.gs.length > 1 ? nameOf(g) + ". " : "") + headline(g).join(" ")).join(" ");
    const sig = all.filter((x) => !x.off && x.sig).length, files = outs(s), able = files.some((g) => g.l.length > 1);
    hbody.replaceChildren(el("div.jm-sig" + (sig ? ".on" : ""), {}, el("p", {}, el("b", {}, sig ? `Joining takes away the bank's digital signature. ${n === 1 ? "This file has one." : sig === n ? `All ${n} files have one.` : `${sig} of ${n} ${sig === 1 ? "has" : "have"} one.`}` : "Joining takes away the bank's digital signature, if there is one."), sig ? "" : " None was seen in these files."), el("p", {}, "Some offices want the original files. Keep them, and ask. The ZIP holds the originals untouched, only named by month.", all.some((x) => !x.off && x.f.wasLocked) ? " Files with a password still need it there." : "")),
      ...(able ? [el("p.jm-lab", {}, "Order in the joined file"), el("div.jm-two", { role: "group", "aria-label": "Order in the joined file" }, pick("Oldest first", !newest, () => { newest = false; change("n0"); }, "n0"), pick("Newest first", newest, () => { newest = true; change("n1"); }, "n1"))] : []), el("p.small", {}, "This page looks at dates and balances. It does not check if a statement is real. Files are read here and not kept."));
    signed.hidden = !sig || !able; signed.textContent = `${n === sig ? `All ${n} have` : `${sig} of ${n} ${sig === 1 ? "has" : "have"}`} a digital signature. Joining takes it away, the ZIP keeps it.`;
    go.disabled = !!s.ask || !able; go.textContent = s.ask ? "Answer the question first" : !n ? "No statement is left" : !able ? "Nothing has to be joined" : files.length > 1 ? `Join into ${files.length} files` : `Join ${n} statements`; zip.disabled = !!s.ask || !n;
    if (k) (plate.querySelector(`[data-k="${k}"]`) || (key && body.querySelector("button")))?.focus({ preventScroll: !key });
  }
  let asking = null;
  const pick = (label, yes, onclick, k) => el("button.btn.ghost.small", { type: "button", "aria-pressed": String(yes), onclick, "data-k": k }, label);
  /** The one sentence above the months, in two parts. */
  function headline(g) {
    const l = g.l.filter((x) => x.at), un = g.l.filter((x) => !x.at && !x.wait).length, more = un ? ` ${un === 1 ? "1 file has no dates and is" : un + " files have no dates and are"} not counted.` : ""; if (!l.length) return [g.l.some((x) => x.wait) ? "" : g.l.length === 1 ? "No dates found in this file." : "No dates found in these files.", ""];
    const bad = misfit(g).length, at = bad === 1 ? "in one place" : `in ${bad} places`; // "no gap found" is said only when every balance that was read fits
    if (!g.gaps.length) return [`${cap(period(g.c, g.d))}. ${bad ? `No month is missing, but the balances do not fit ${at}.` : `${plural(l.length, "statement")}, no gap found.`}`, more];
    const t = g.gaps.length > 6 ? [...g.gaps.slice(0, 6).map((x) => period(x.a, x.b)), `${plural(g.gaps.length - 6, "more gap")}`] : g.gaps.map((x) => period(x.a, x.b)), many = t.length > 1 || (g.gaps[0].b - g.gaps[0].a > 31 && / (and|to) /.test(t[0])); return [`${cap(and(t))} ${many ? "seem" : "seems"} to be missing.`, `Add ${many ? "them" : "it"}, or join without ${many ? "them" : "it"}.${bad ? ` The balances do not fit ${at} either.` : ""}` + more];
  }
  const cap = (s) => s[0].toUpperCase() + s.slice(1);
  const misfit = (g) => (g.steps || []).filter((s) => !s.fit);
  function group(g, title) {
    const [a, b] = headline(g), o = [], note = (...kids) => { const n = el("div.jm-note", {}, ...kids); o.push(n); return n; }; let spot; if (title) o.push(el("h3", {}, nameOf(g)));
    if (a) o.push(el("p.jm-say" + (g.gaps.length || misfit(g).length ? ".gap" : ""), {}, el("b", {}, a), " ", b)); if (misfit(g).length) o.push(btn("See where", () => { const n = spot; n.focus({ preventScroll: true }); n.scrollIntoView({ block: "center" }); }, "w" + (g.acc || ""))); if (g.c != null) o.push(...months(g));
    if (g.gaps.some((x) => monOf(x.b) > monOf(x.a) || (x.a === first(monOf(x.a)) && x.b === last(monOf(x.a))))) { const still = g.gaps.length === 1 ? g.gaps[0].still : undefined; note(el("p", {}, still === false ? "The balance after it is not the balance before it, so something seems to have happened in that time." : "If nothing happened in that time, the bank may not have made a statement.", still === true && " The balance before it and after it is the same.")); }
    for (const { x, y, twin } of g.same) { const id = `${x.id}-${y.id}`; if (quiet.has(id)) continue; note(el("p", {}, el("b", {}, twin ? "The same file twice" : `Two files cover ${period(x.at.a, x.at.b)}`), `: ${q(x)} and ${q(y)}. `, twin ? "Leave one out?" : "What is written in them differs, so look at both."), el("div.jm-two", {}, btn(twin ? "Leave one out" : `Leave out ${q(y)}`, () => { y.off = true; change("c" + x.id); }, "s" + id), btn("Keep both", () => { quiet.add(id); change("c" + x.id); }))); }
    if (g.over.length) note(el("p", {}, g.over.slice(0, 4).map(({ x, y, a, b }) => `${q(x)} and ${q(y)} both hold ${span(a, b)}. `).join(""), g.over.length > 4 && `So do ${g.over.length - 4} more pairs. `, "Nothing is cut."));
    if (g.steps?.length) { const bad = misfit(g), nm = (x) => (monOf(x.at.a) === monOf(x.at.b) ? NAMES[monOf(x.at.a) % 12] : span(x.at.a, x.at.b)); for (const { was, x } of bad.slice(0, 4)) { const n = note(el("p", {}, `${nm(was)} ends with ${RAW(was.bal.end, was.indian)}, ${nm(x)} begins with ${RAW(x.bal.start, x.indian)}. Something may be missing between them.`)); if (!spot) (spot = n).tabIndex = -1; } if (bad.length > 4) note(el("p", {}, `And ${bad.length - 4} more.`)); if (!bad.length) o.push(el("p.jm-fit", {}, g.steps.length === g.pairs ? (g.gaps.length ? "Where one statement follows the other, the balances fit." : "The balances fit from file to file.") : `The balances fit where they could be read, ${g.steps.length} of ${g.pairs} times from one file to the next.`)); }
    o.push(el("ul.jm-files", {}, g.l.map(line))); return o;
  }
  function line(x) {
    const t = x.at, facts = [(x.said || x.acc) && `account ending ${x.said || x.acc}`, plural(x.f.pages, "page")].filter(Boolean).join(", "); let why = t ? t.how : x.wait ? "The dates wait for your answer above." : x.failed ? "This file could not be read. Type the dates, or leave it out." : x.scan && !x.ocr ? "This is a picture of a page, so no dates were read. Type the month, or read the words first." : "No dates found. It goes at the end, or leave it out.";
    return el("li", { id: "jm-" + x.id, tabindex: -1 }, el("div", {}, el("b", {}, t ? span(t.a, t.b) : "No dates"), el("span", {}, facts), el("span.jm-nm", {}, x.f.name), el("span" + (t ? "" : ".jm-no"), {}, why)), el("div.jm-do", {}, x.scan && !x.ocr && !t && btn("Read the words", () => { queue.push({ f: x.f, at: x.id }); pump(); }, "r" + x.id), btn("Change", () => edit(x), "c" + x.id, ".ghost.small"), btn("Leave out", () => { x.off = true; change("b" + x.id); }, "l" + x.id)));
  }
  /** Boxes: one row of twelve, from January when all lies in one year, else one row for each year. */
  function months(g) {
    const l = g.l.filter((x) => x.at), a = monOf(g.c), z = monOf(g.d), starts = [], hit = (p, r) => p <= r; if (yearOf(a) !== yearOf(z) && z - a < 12) starts.push(a); else for (let y = yearOf(a); y <= yearOf(z); y++) if (yearOf(z) - yearOf(a) < 12 || l.some((x) => yearOf(monOf(x.at.c)) <= y && yearOf(monOf(x.at.d)) >= y)) starts.push(y * 12);
    return starts.map((s) => el("ol.jm-m", { "aria-label": `Months from ${period(first(s), last(s + 11))}` }, [...Array(12)].map((_, i) => {
      const k = s + i, f = first(k), e = last(k), fs = l.filter((x) => hit(x.at.c, e) && hit(f, x.at.d)), t = el("b", {}, SHORT[k % 12]), y = i === 0 || k % 12 === 0 ? el("small", {}, String(yearOf(k))) : null, full = `${NAMES[k % 12]} ${yearOf(k)}`;
      if (!fs.length) return k < a || k > z ? el("li.none", {}, el("span", {}, t, y, el("i", {}, el("span.vh", {}, "not in these files")))) : el("li.gap", {}, el("button", { type: "button", "aria-label": `${full}, missing. Add a file`, onclick: () => dz.inp.click() }, t, y, el("i", {}, "missing")));
      // Days of this month that no file holds
      const holes = [...g.gaps, { a: -1e9, b: g.c - 1 }, { a: g.d + 1, b: 1e9 }].filter((x) => x.a <= e && x.b >= f).sort((x, y) => x.a - y.a), parts = []; let at = f; for (const h of holes) { if (h.a > at) parts.push([at, h.a - 1]); at = Math.max(at, h.b + 1); } if (at <= e) parts.push([at, e]);
      const words = holes.length ? parts.map(([p, r]) => (p === r ? ymd(p)[2] : `${ymd(p)[2]} to ${ymd(r)[2]}`)).join(", ") : "", twice = g.same.some((d) => d.x.at && !d.x.off && fs.includes(d.x) && fs.includes(d.y));
      return el("li" + (words ? ".part" : ".full"), {}, el("button", { type: "button", "aria-label": `${full}, ${words ? "days " + words : "covered"}${twice ? ", twice" : ""}. Go to the file`, onclick: () => { const n = document.getElementById("jm-" + fs[0].id); n.focus({ preventScroll: true }); n.scrollIntoView({ block: "center" }); } }, t, y, el("i", {}, words || (twice ? "twice" : "✓"))));
    })));
  }
  async function edit(x) {
    const t = x.at, k = t && t.c === first(monOf(t.c)) && t.d === last(monOf(t.c)) ? monOf(t.c) : null, near = all.find((y) => y.at)?.at, mo = el("select", {}, el("option", { value: "" }, "Choose a month"), NAMES.map((n, i) => el("option", { value: String(i), selected: k != null && k % 12 === i }, n))), yr = el("input", { type: "number", min: "1950", max: "2099", inputmode: "numeric", value: String(k != null ? yearOf(k) : t || near ? ymd((t || near).a)[0] : new Date().getFullYear()) });
    const a = el("input", { type: "date", value: t ? iso(t.a) : "" }), b = el("input", { type: "date", value: t ? iso(t.b) : "" }), ac = el("input", { type: "text", inputmode: "numeric", maxlength: "4", autocomplete: "off", value: x.said || x.acc || "" }), bad = el("p.bad", { role: "alert", hidden: true }), a0 = a.value, b0 = b.value;
    const fill = () => { const y = +yr.value; if (mo.value === "" || y < 1950 || y > 2099) return; const n = y * 12 + +mo.value; a.value = iso(first(n)); b.value = iso(last(n)); }; mo.onchange = fill; yr.oninput = fill; const no = (s) => { bad.textContent = s; bad.hidden = false; return false; };
    const r = await dialog("Dates of this statement", el("div.jm-ed", {}, el("p.small", {}, x.f.name), el("div.jm-pair", {}, field("Whole month", mo), field("Year", yr)), el("p.small", {}, "Or the exact days:"), el("div.jm-pair", {}, field("First day", a), field("Last day", b)), field("Last digits of the account", ac, "Leave it empty if you do not need it."), bad), [{ label: "Save", value: () => { const p = unIso(a.value), q = unIso(b.value), d = ac.value.replace(/\D/g, ""); if ((p == null) !== (q == null) || a.validity.badInput || b.validity.badInput) return no("Give the first day and the last day."); if (p != null && (p > q || ymd(p)[0] < 1950 || ymd(q)[0] > 2099)) return no("The first day has to come before the last day."); if (d && d.length < 3) return no("Give at least three digits of the account, or none."); return { p, q, d }; } }, { label: "Cancel", ghost: true }]);
    if (r) { if (r.p != null && (a.value !== a0 || b.value !== b0)) x.typed = { a: r.p, b: r.q, c: r.p, d: r.q, how: "Dates typed by you." }; if (r.d !== (x.said || x.acc || "")) { x.said = r.d; if (!r.d) x.acc = null; } } r ? change("c" + x.id) : plate.querySelector(`[data-k="c${x.id}"]`)?.focus();
  }

  /* ---------- Saving ---------- */
  const outs = (s) => (s.gs.length > 1 && apart && s.two ? s.gs : [{ l: s.gs.flatMap((g) => g.l), all: s.gs }]);
  const ym = (n) => iso(n).slice(0, 7), stemOf = (l) => { const d = l.filter((x) => x.at); if (!d.length) return "statements"; const a = ym(Math.min(...d.map((x) => x.at.a))), b = ym(Math.max(...d.map((x) => x.at.b))); return "statements-" + a + (a === b ? "" : "-to-" + b); };
  const tail = (g, i, gs) => (gs.length < 2 ? "" : g.acc ? `-account-${i + 1}` : "-no-account");
  /** [title, page of the file from 0]: one for each month, and one for the file when it cannot be cut that way. */
  function marks(x) {
    const t = x.at; if (!t) return [[x.f.name.replace(/\.pdf$/i, ""), 0]]; const a = monOf(t.c), z = monOf(t.d); if (a === z) return [[period(first(a), last(a)), 0]]; if (t.d - t.c < 32) return [[span(t.a, t.b), 0]];
    const ds = x.typed ? [] : lineDays(x, x.ord), l = []; for (let k = a; k <= z; k++) { const p = Math.min(...ds.filter((d) => monOf(d.n) === k).map((d) => d.page)); if (p < 1e6) l.push([period(first(k), last(k)), p - 1]); } return l.length > 1 ? l.sort((p, q) => p[1] - q[1]) : [[period(t.c, t.d), 0]];
  }
  function outline(d, list) {
    const P = L.pdf, N = P.PDFName.of, C = d.context, ps = d.getPages(), root = C.nextRef(), refs = list.map(() => C.nextRef());
    list.forEach(([t, p], i) => { const o = C.obj({ Dest: [ps[p].ref, "XYZ", null, null, null] }); o.set(N("Title"), P.PDFHexString.fromText(t)); o.set(N("Parent"), root); if (i) o.set(N("Prev"), refs[i - 1]); if (refs[i + 1]) o.set(N("Next"), refs[i + 1]); C.assign(refs[i], o); });
    C.assign(root, C.obj({ Type: "Outlines", First: refs[0], Last: refs.at(-1), Count: refs.length })); d.catalog.set(N("Outlines"), root); d.catalog.set(N("PageMode"), N("UseOutlines"));
  }
  /** The value of a signature is only good in its own file. Its picture stays on the page. */
  function unsign(p) { const P = L.pdf, N = P.PDFName.of, an = p.node.Annots(); for (let i = 0; i < (an?.size() || 0); i++) { let o = an.lookup(i); for (let k = 0; o instanceof P.PDFDict && k < 4; k++) { const v = o.lookup(N("V")); if (v instanceof P.PDFDict && v.has(N("ByteRange"))) o.delete(N("V")); o = o.lookup(N("Parent")); } } }
  async function job(fn, say) { go.disabled = zip.disabled = true; try { await fn(); m.done(); } catch (e) { await m.fail(e, false, { say }); } finally { const s = settle(); zip.disabled = false; go.disabled = !outs(s).some((g) => g.l.length > 1); } }
  const join = () => job(async () => {
    const s = settle(), gs = outs(s), n = gs.reduce((a, g) => a + g.l.length, 0), done = []; wipe(); let k = 0; const { PDFDocument } = await L.lib();
    for (const [i, g] of gs.entries()) {
      const d = await PDFDocument.create({ updateMetadata: false }), list = [], inOrder = (g.all || [g]).flatMap((h) => { const a = h.l.filter((x) => x.at), l = [...(newest ? a.reverse() : a), ...h.l.filter((x) => !x.at)]; return l.map((x) => [x, g.all?.length > 1 && h.acc ? `Ending ${h.acc}: ` : ""]); });
      for (const [x, pre] of inOrder) {
        m.set(k++ / n, `Joining statement ${k} of ${n}`); let src; try { src = await openLib(x.f.bytes); } catch (e) { console.warn(e); throw new UserError(`${q(x)} could not be joined. Leave it out, or repair it first.`); }
        const at = d.getPageCount(); for (const p of await d.copyPages(src, src.getPageIndices())) { unsign(p); d.addPage(p); } for (const [t, p] of marks(x)) list.push([pre + t, at + p]); await tick();
      }
      outline(d, list); const dated = g.l.filter((x) => x.at); if (dated.length) d.setTitle("Statements, " + period(Math.min(...dated.map((x) => x.at.c)), Math.max(...dated.map((x) => x.at.d)))); m.set(0.97, "Writing the file");
      done.push(out(stemOf(g.l) + tail(g, i, gs) + ".pdf", await savePdf(d), { of: g.l.map((x) => x.f.file), note: `${gs.length > 1 ? nameOf(g) + ", " : ""}${plural(g.l.length, "statement")}, ${plural(d.getPageCount(), "page")}` }));
    }
    results(out1, done, { did: "Joined statements by month", zip: stemOf(gs.flatMap((g) => g.l)), note: `${plural(n, "statement")}, ${newest ? "newest" : "oldest"} first, with a bookmark for each month. The pages are as they were. ${all.some((x) => !x.off && x.sig) ? "The bank's signature is not in the joined file. " : ""}Keep the original files.` });
  }, "Stopped. Nothing was saved. Your files are still here.");
  const pack = () => job(async () => {
    const s = settle(), gs = outs(s); wipe(); m.set(0.3, "Putting the originals in order"); const l = gs.flatMap((g, i) => g.l.map((x) => { const t = x.at, a = t && ym(t.a), b = t && ym(t.b); return { name: (gs.length < 2 ? "" : tail(g, i, gs).slice(1) + "/") + (t ? (a === b || t.b - t.a < 32 ? a : `${a} to ${b}`) : "no date") + " " + x.f.name, blob: x.f.file }; }));
    const z = await zipAll(l, stemOf(gs.flatMap((g) => g.l)) + ".zip"); results(out1, [{ ...z, of: l.map((x) => x.blob) }], { did: "Put statements in a ZIP", note: `${plural(l.length, "original file")}, not changed. Only the names have the month in front, so they stay in order.` });
  }, "Stopped. Nothing was saved. Your files are still here.");
  return dz;
}
export default { "join-statements": { mount } };
