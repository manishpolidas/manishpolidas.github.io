// Shelf price labels: goods from Shop billing (only read) or from a pasted list, many on one sheet, in the size of the person's own label paper.
// Certificates for a class (cert.js) draws the letters, on screen and in the PDF. Here are the reader for lists of goods, the layout of one label and the places on the sheet.
// A price is printed the way it is written. A label without a price is never made: those goods are asked about first.
import { L, el, out, savePdf, openLib, download, inIndia, paperHere, tick, plural, uid, UserError } from "./core.js";
import { dropzone, fields, meter, results, busy, dialog } from "./ui.js";
import { button, choice } from "./kit.js";
import { dot } from "./repeat.js";
import { FONT, TALL, HINDI, clean, cut, start, needHindi, plain, wide, lacks, gridOf, paint, makePdf } from "./cert.js";

const KEY = "pb-labels", SHOP = "pb-pos", ROWS = 3000, MOST = 10000, MM = 72 / 25.4, INK = "#111111", { min, max, ceil, floor, round } = Math, clamp = (v, a, b) => min(b, max(a, v));
const many = (n, w) => `${n.toLocaleString("en-IN")} ${w}${n === 1 ? "" : "s"}`, listed = (v) => (v.length < 3 ? v.join(" and ") : v.length === 3 ? `${v[0]}, ${v[1]} and ${v[2]}` : `${v[0]}, ${v[1]} and ${v.length - 2} more`), lines = (v) => (v.length === 1 ? "Line " : "Lines ") + listed(v);

/* ---------- Prices. The words stay as they are; these only look at them ---------- */
const ZERO = /[0०০੦૦୦௦౦೦൦]/gu, SCI = /\dE\+?\d/i;
/** False for an empty cell, a dash, an error, zero, or a number below zero. */
const priced = (t) => { t = clean(t); return /\p{Nd}/u.test(t.replace(ZERO, "")) && !/^[^\p{Nd}]*[-–−(]\s*(₹|rs\.?)?\s*\p{Nd}/iu.test(t) && !SCI.test(t) && !/^#/.test(t); };
const BARE = /^\p{Nd}[\p{Nd},]*(?:\.\p{Nd}+)?\s*(?:\/-?)?(?:\s*(?:\/|per )\s*[\p{L}\p{Nd}][^₹$€£]*)?$/iu, money = (t) => /^(?:₹|rs\.?|inr|[$€£¥₩₱₺₫฿]|r\$|chf|kr|zł|aed|sar|usd|eur|gbp)?\s*\p{Nd}[\p{Nd},]*(?:\.\p{Nd}+)*(?:,\p{Nd}{1,2})?\s*(?:\/-?|[$€£¥₩₱₺₫฿]|chf|kr|zł|aed|sar|usd|eur|gbp)?$/iu.test(clean(t));
/** With the rupee sign in front, unless the price says its own currency or is more than one number. */
const rupee = (t, on) => (on && BARE.test(t) ? "₹" + t : t);
/** The same price written in two ways is one price. */
const same = (t) => { t = clean(t).toLowerCase(); return money(t) ? t.replace(/[^\p{Nd}.]/gu, "").replace(/^\.+/, "").replace(/(\.\p{Nd}*?)0+$/u, "$1").replace(/\.$/, "") : t; };
const value = (t) => { const m = /\p{Nd}[\p{Nd},]*(?:\.\p{Nd}+)?/u.exec(clean(t)); return m && money(t) ? +dot(/\p{Nd}[\p{Nd}.,]*/u.exec(clean(t))[0]) : NaN; };
/** A price that Shop billing keeps as a number. It shows 12.5 as 12.50, and so do we. */
const saved = (n) => { const s = String(n ?? ""); return /^\d+\.\d$/.test(s) ? s + "0" : s; };

/* ---------- Reading a list of goods ---------- */
const HEAD = {
  mrp: [/\bm\.?\s?r\.?\s?p\b|maximum retail|एम ?आर ?पी|अधिकतम/i], n: [/^(no\.? of |number of )?(labels?|copies|stickers?|how many)( (count|qty|needed))?$/i], code: [/bar ?code|\bcode\b|\bsku\b|\bean\b|\bupc\b|कोड/i, /hsn|sac/i],
  price: [/price|rate|amount|\bs\.?p\b|मूल्य|दाम|क़?ीमत|भाव|रेट|रुपये|\b(daam|dam|bhav|keemat|kimat)\b|^(rs\.?|₹|inr)$/i, /(gst|tax|vat) ?(rate|%|amount)|rate of (gst|tax)|cost|purchase|buy|landing|wholesale|dealer|trade|\bold\b|previous|last|%|discount|खरीद|थोक/i],
  size: [/size|\bunits?\b|pack|weight|\bwt\b|uom|volume|वजन|वज़न|साइज़?|इकाई/i, /price|cost|rate/i], name: [/^(items?|products?|goods|articles?|particulars?|description|materials?|names?)( ?(name|description|details?))?$|name of (the )?(item|product|goods|article)|^(वस्तु|सामान|नाम|माल|उत्पाद)( का नाम)?$|^(naam|saman|samaan)$/i],
}, ROLE = { name: "The name", price: "The price", mrp: "The MRP", size: "The size or pack", code: "The code", n: "How many labels" };
const QTY = /^(qty\.?|quantity|stock|pieces|pcs\.?|nos\.?|मात्रा)$/i, SNO = /^(s\.? ?no\.?|sr\.? ?(no\.?)?|sl\.? ?(no\.?)?|serial( no\.?)?|#|no\.|क्र\.?( ?सं\.?)?|क्रमांक)$/i, TOTAL = /^((grand|sub) ?)?total:?$|^(कुल|योग)( योग)?$/i;
const UNIT = /^[\p{Nd}.x×* ]*\s*(kgs?|kilo|g|gms?|grams?|mg|ml|l|lt|ltrs?|lit(er|re)s?|pcs?|pieces?|nos?|pack|packets?|pkt|box|dozen|doz|m|cm|mm|inch|किलो|किग्रा|ग्राम|लीटर|मिली|पीस)\.?$/iu, HEAD1 = /^(?:₹|rs\.?|inr)?\s*\d{1,3}$/i, MIDDLE = /^\d{2,3}$/, LAST3 = /^\d{3}(?:\.\d+)?\s*(?:\/-)?$/;
const TAIL = /^(.*?\S)(?:\s+[-–—:=@]?\s*|\s*[:=@]\s*)((?:₹|rs\.?|inr|[$€£¥₩₱₺₫฿]|r\$|chf|kr|zł|aed|sar|usd|eur|gbp)?\s*\p{Nd}[\p{Nd},]*(?:\.\p{Nd}+)*(?:,\p{Nd}{1,2})?\s*(?:\/-|[$€£¥₩₱₺₫฿]|chf|kr|zł|aed|sar|usd|eur|gbp)?)$/iu, long = (r) => { let n = r.length; while (n && !r[n - 1]) n--; return n; };
/** Ways to put amounts such as 1,250 together again after the commas of a list cut them, so that r gets n parts. */
function joins(r, n) {
  const res = [], go = (i, done) => { if (res.length > 1) return; if (i === r.length) { if (done.length === n) res.push(done); return; } go(i + 1, [...done, r[i]]); if (HEAD1.test(r[i])) for (let j = i + 1; j < r.length; j++) { if (LAST3.test(r[j])) go(j + 1, [...done, r.slice(i, j + 1).join(",")]); if (!MIDDLE.test(r[j])) break; } };
  if (r.length > n && r.length < 30) go(0, []); return res;
}
/** A number with a unit, such as 1 l or 12 pcs: how much is in the pack, not what it costs. */
const sizey = (t) => UNIT.test(clean(t)) && /\p{Nd}/u.test(t) && /\p{L}/u.test(t), has = (x) => priced(x.price) && (x.sure || !sizey(x.price));
/** Text as people paste it -> {items: [{name, price, mrp, size, code, n, row}], cols: [[i, label]], role: {name: i, ...}, head, notes}.
    how: {role, head, whole} is what the person said about it. example: an amount that every line may have been cut in. */
async function readGoods(raw, how = {}) {
  const { csvRows } = await import("./office-in.js"), notes = [], R = { items: [], cols: [], role: {}, notes, odd: [] }; let text = String(raw).replace(/\r\n?/g, "\n").replace(/[\u2028\u2029]/g, "\n"); const full = text.split("\n").filter((l) => l.trim()); if (!full.length) return R;
  const sep = text.includes("\t") ? "\t" : [";", "|", ","].find((c) => full.filter((l) => l.replace(/\d,(?=\d)/g, "").includes(c)).length * 2 >= full.length); if (sep === ",") text = text.replace(/,[ ]+"/g, ',"');
  // Without a separator the price is the number at the end of the line.
  let rows = sep ? csvRows(text, sep).map((r, i) => ({ row: i + 1, c: r.map(clean) })) : text.split("\n").map((l, i) => { const m = TAIL.exec(clean(l)); return { row: i + 1, c: m ? [m[1], clean(m[2])] : [clean(l)] }; }); rows = rows.filter((r) => r.c.some(Boolean)); if (!rows.length) return R;
  if (!sep && rows.some((r) => r.c[1])) notes.push({ say: "The number at the end of each line was read as its price." });
  const h = rows[0].c, digit = (s) => /\p{Nd}/u.test(s || ""), fits = (k, s) => s && HEAD[k][0].test(s) && !HEAD[k][1]?.test(s), body0 = rows.slice(1);
  R.head = how.head ?? (!!sep && !h.some(money) && (Object.keys(HEAD).some((k) => h.some((s) => fits(k, s))) || (long(h) > 1 && !h.some(digit) && body0.length > 0 && h.some((_, i) => body0.filter((r) => digit(r.c[i])).length * 5 >= body0.length * 4))));
  if (sep === ",") {
    const ns = rows.map((r) => long(r.c)), kinds = [...new Set(ns)].sort((a, b) => a - b); let want = R.head ? long(h) : 0, best = -1;
    if (!want) for (const k of kinds) { const s = rows.filter((r, i) => ns[i] === k || joins(r.c.slice(0, ns[i]), k).length === 1).length; if (s > best) { best = s; want = k; } }
    // Every line could be read in two ways: Pen, 10, 120 is a price and an MRP, Rice, 1, 250 is one price.
    if (!R.head && want > 2 && rows.every((r, i) => ns[i] < want || joins(r.c.slice(0, ns[i]), want - 1).length === 1)) { if (how.whole) want--; else if (how.whole == null) { const r = rows.find((_, i) => ns[i] === want), i = r ? r.c.findIndex((x, i) => HEAD1.test(x) && LAST3.test(r.c[i + 1] || "")) : -1; if (i >= 0) R.example = [r.c[i], r.c[i + 1]]; } }
    const put = []; for (const [i, r] of rows.entries()) { if (ns[i] <= want) continue; const w = joins(r.c.slice(0, ns[i]), want); if (w.length === 1) { r.c = w[0]; put.push([r.row, w[0].find((x) => /\d,\d/.test(x))]); } else R.odd.push(r.row); }
    if (put.length) notes.push({ say: `${put[0][1]} in line ${put[0][0]} was read as one amount${put.length > 1 ? `, and ${many(put.length - 1, "other line")} the same way` : ""}.` });
    if (R.odd.length) notes.push({ say: `${lines(R.odd)} ${R.odd.length === 1 ? "has" : "have"} more parts than the others, so details may be in the wrong place. A comma inside a name can do this.`, line: R.odd[0] });
  }
  const body = R.head ? rows.slice(1) : rows, N = max(...rows.map((r) => r.c.length)), idx = [...Array(N).keys()].filter((i) => (R.head && h[i]) || body.some((r) => r.c[i])), col = (i) => body.map((r) => r.c[i] || "").filter(Boolean), role = {}, taken = () => Object.values(role), free = () => idx.filter((i) => !taken().includes(i) && !(R.head && SNO.test(h[i] || "")));
  const most = (i, f) => { const v = col(i); return v.length > 0 && v.filter(f).length * 2 > v.length; }, counted = (i) => { const v = col(i); return v.length > 1 && v.every((x, k) => /^\d+[.)]?$/.test(x) && parseInt(x, 10) === k + 1); }, plainNo = (x) => /^\d{8,14}$/.test(x);
  if (R.head) {
    for (const k of ["mrp", "n", "code"]) { const i = free().find((i) => fits(k, h[i])); if (i != null) role[k] = i; }
    const rank = [/sell|sale|our|selling|\bs\.?p\b|बिक्री/i, /retail/i, /price|मूल्य|दाम|कीमत/i, /./], ps = free().filter((i) => fits("price", h[i])); for (const q of rank) { const i = ps.find((i) => q.test(h[i])); if (i != null) { role.price = i; break; } }
    for (const k of ["size", "name"]) { const i = free().find((i) => fits(k, h[i])); if (i != null) role[k] = i; }
    const q = free().find((i) => QTY.test(h[i])); if (q != null) { if (role.size == null && most(q, (x) => UNIT.test(x) && /\p{L}/u.test(x))) role.size = q; else if (role.n == null && most(q, (x) => /^\d+$/.test(x)) && !how.role) notes.push({ say: `“${h[q]}” is not used. Do you want as many labels as it says?`, set: ["n", q], label: `Yes, use “${h[q]}”` }); }
  }
  if (role.name == null) role.name = free().find((i) => most(i, (x) => /\p{L}/u.test(x) && !UNIT.test(x) && !money(x))) ?? free().find((i) => most(i, (x) => /\p{L}/u.test(x))) ?? free()[0] ?? idx[0];
  if (!R.head) {
    const cost = (x) => money(x) || BARE.test(x.replace(/^(₹|rs\.?|inr)\s*/i, "")); let nums = free().filter((i) => most(i, cost) && !most(i, plainNo) && !(i < role.name && counted(i))); // A price that many lines lack is still the price, when what stands there instead is a size.
    if (!nums.length) nums = free().filter((i) => { const v = col(i).filter((x) => !sizey(x)); return v.length && v.every(cost) && !most(i, plainNo) && !(i < role.name && counted(i)); }); const after = nums.filter((i) => i > role.name), p = after[0] ?? nums[0]; if (p != null) role.price = p; const c = free().find((i) => most(i, plainNo)); if (c != null) role.code = c; const s = free().find((i) => most(i, (x) => UNIT.test(x))); if (s != null) role.size = s;
    const x = after[1]; if (x != null && free().includes(x) && !how.role && !R.example) notes.push({ say: `There is a second number, such as ${col(x)[0]}. It is not printed yet. Is it the MRP?`, set: ["mrp", x], label: "Yes, it is the MRP" });
  }
  for (const k in how.role) { if (how.role[k] < 0) delete role[k]; else { for (const j in role) if (role[j] === how.role[k]) delete role[j]; role[k] = how.role[k]; } }
  if (R.head && role.price == null) notes.push({ say: "No heading was clearly the selling price. If it is there, choose it under “Change how the list is read”." });
  R.role = role; R.cols = idx.map((i) => [i, (R.head && h[i]) || `Column ${i + 1}: ${(col(i)[0] || "").slice(0, 24)}`]);
  const none = [], sums = []; let sci = 0; for (const r of body) {
    const g = (k) => (role[k] == null ? "" : r.c[role[k]] || ""), name = g("name"); if (!name || /^#(n\/a|ref!|name\?|value!)/i.test(name)) { none.push(r.row); continue; } if (TOTAL.test(name)) { sums.push(r.row); continue; }
    let code = g("code"); if (SCI.test(code) && /^[\d.]+E\+?\d+$/i.test(code)) { sci++; code = ""; } const n = g("n"); let price = g("price"), size = g("size");
    // Without headings each line speaks for itself: a size where the price should be is a size, and a plain number beside it is the price.
    if (!R.head && !how.role && sizey(price)) { const j = r.c.findIndex((x, i) => i !== role.name && i !== role.price && i !== role.code && money(x)); size = size && !money(size) ? size : price; price = j < 0 ? "" : r.c[j]; }
    R.items.push({ name, price, mrp: g("mrp"), size, code, n: role.n == null || !n ? 1 : /^\d{1,5}(\.0+)?$/.test(n) ? parseInt(n, 10) : NaN, row: r.row });
  }
  if (none.length) notes.push({ say: `${lines(none)} ${none.length === 1 ? "has no name, so it was" : "have no name, so they were"} left out.` }); if (sums.length) notes.push({ say: `${lines(sums)} ${sums.length === 1 ? "is a total, so it was" : "are totals, so they were"} left out.` });
  if (sci) notes.push({ say: `${sci === 1 ? "1 code came" : sci + " codes came"} shortened from Excel, such as 8.9E+12, so ${sci === 1 ? "it is" : "they are"} not printed. In Excel, set that column to Number, then try again.` });
  if (R.items.length > ROWS) { notes.push({ say: `Only the first ${ROWS.toLocaleString("en-IN")} items are used. Do the rest in a second go.` }); R.items = R.items.slice(0, ROWS); } return R;
}

/* ---------- One label ---------- */
const PRICE = { s: ["Small", 0.27], m: ["Medium", 0.38], l: ["Large", 0.5] };
/** How far letters reach above and below their line, when their size is 1. */
const reach = (t) => (TALL.test(t) ? [1.04, 0.46] : /[^\x20-\x7e₹]/.test(t) ? [0.98, 0.28] : [0.75, 0.22]);
/** Whole letters. The careful way is slow, so it is used only where signs join. */
const marks = (t) => (/^[\x20-\u02ff₹]*$/.test(t) ? [...t] : cut(t));
/** Letters the PDF can hold as real letters stay so. The rest of the line, such as the rupee sign, is drawn. */
const runs = (f, t) => { if (TALL.test(t) || plain(f, t)) return [t]; const r = []; let was; for (const c of marks(t)) { const ok = plain(f, c); if (ok === was) r[r.length - 1] += c; else r.push(c); was = ok; } return r; };
const span = (f, t) => runs(f, t).reduce((a, x) => a + wide(f, x), 0), ink = (f, t, z, x, y) => runs(f, t).map((s) => { const q = { t: s, f, z, ls: 0, x, y, c: INK }; x += wide(f, s) * z; return q; });
/** Words -> lines no wider than w. null when a word is too wide, unless it may be broken. */
function wrap(f, t, z, w, hard) {
  const res = []; let l = ""; for (const x of t.split(" ")) { const j = l ? l + " " + x : x; if (span(f, j) * z <= w) { l = j; continue; } if (l) res.push(l); l = x; if (span(f, x) * z > w) { if (!hard) return null; l = ""; for (const c of marks(x)) { if (l && span(f, l + c) * z > w) { res.push(l); l = ""; } l += c; } } } if (l) res.push(l); return res;
}
const facts = (o, look) => ({ name: clean(o.name), price: rupee(clean(o.price), look.sign), mrp: look.mrp && priced(o.mrp) ? (/^m\.?\s?r\.?\s?p/i.test(clean(o.mrp)) ? clean(o.mrp) : "MRP " + rupee(clean(o.mrp), look.sign)) : "", size: look.unit ? clean(o.size) : "", code: look.code ? clean(o.code) : "" });
const done = new Map();
/** -> {items: in points from the corner of the label, tiny: letters so small that they are hard to read}. Name on top, price large, the rest below. Everything gets smaller until it fits: nothing is cut. */
function lay(o, look, w, h) {
  const t = facts(o, look), id = JSON.stringify([t, look.price, w, h]); if (done.has(id)) return done.get(id); if (done.size > 8000) done.clear();
  const pad = clamp(min(w, h) * 0.07, 2.5, 9), W = w - pad * 2, H = h - pad * 2, B = FONT.helvB, F = FONT.helv, [pa, pd] = reach(t.price); let r;
  for (let k = 1; k > 0.004 && !r; k *= 0.94) {
    const zp = min(H * PRICE[look.price][1] * k, (W / (span(B, t.price) || 1)) * 0.995), zf = clamp(H * 0.13, 5.5, 12) * k, gap = H * 0.055 * k, hard = k < 0.5;
    // The small line: MRP and size from the left, the code at the right. What does not fit goes to a new line.
    const foot = []; let x = 0, line; for (const p of [t.mrp, t.size, t.code].filter(Boolean)) for (const [i, s] of (wrap(F, p, zf, W, hard) || [p]).entries()) { const sw = span(F, s) * zf; if (!line || i || x + sw > W) { foot.push((line = { up: 0, dn: 0, v: [] })); x = 0; } const [a, d] = reach(s); line.up = max(line.up, a * zf); line.dn = max(line.dn, d * zf); line.v.push([s, p === t.code && x ? W - sw : x]); x += sw + zf * 0.9; if (sw > W + 0.01) line.bad = true; }
    if (foot.some((l) => l.bad)) continue; const hf = foot.reduce((a, l) => a + l.up + l.dn, 0), hp = zp * (pa + pd), room = H - hp - hf - gap * (foot.length ? 2 : 1); if (room <= 0) continue; const big = clamp(min(H * 0.22, W * 0.12), 6.5, 20) * k, [na, nd] = reach(t.name), step = na + nd + 0.06;
    for (let z = big; z > big * 0.6; z *= 0.94) {
      const ls = wrap(B, t.name, z, W, hard); if (!ls || ls.length > (k > 0.55 ? 2 : k > 0.4 ? 3 : 999) || ls.length * step * z > room) continue; const items = ls.flatMap((s, i) => ink(B, s, z, pad, pad + (na + step * i) * z)), loose = room - ls.length * step * z; let y = pad + H - hf; for (const l of foot) { for (const [s, sx] of l.v) items.push(...ink(F, s, zf, pad + sx, y + l.up)); y += l.up + l.dn; }
      items.push(...ink(B, t.price, zp, pad, pad + H - hf - (foot.length ? gap : 0) - min(loose * 0.3, H * 0.12) - pd * zp)); r = { items, tiny: z < 5 || zp < 8 || (foot.length > 0 && zf < 4.5) }; break;
    }
  }
  if (!r) throw new UserError(`The name “${t.name.slice(0, 40)}…” is too long for this label. Make it shorter.`); done.set(id, r); return r;
}

/* ---------- The sheet, in millimetres ---------- */
const A4 = [210, 297], PLAIN = paperHere() === "letter" ? [215.9, 279.4, "Letter"] : [...A4, "A4"], nameOf = (w, h) => (w === 215.9 && h === 279.4 ? "Letter" : w === 210 && h === 297 ? "A4" : ""), EDGE = 8, SPOT = { w: "Label width", h: "Label height", nx: "Labels across", ny: "Labels down", top: "Top margin", left: "Left margin", gx: "Gap between labels, across", gy: "Gap between labels, down", pw: "Paper width", ph: "Paper height" }, WHOLE = ["nx", "ny"], MUST = ["w", "h", "nx", "ny", "top", "left"];
const num = (s) => (/^\s*\d{1,4}([.,]\d{1,3})?\s*(mm)?\s*$/i.test(s) ? parseFloat(String(s).replace(",", ".")) : NaN), mm = (n) => String(round(n * 100) / 100);
/** Typed sizes -> {g: the sheet, bad: what is wrong with it, field, wait: sizes still to be typed}. */
function sheetOf(own, plainOn) {
  const v = {}, req = plainOn ? ["w", "h"] : [...MUST, "gx", "gy", "pw", "ph"], fail = (bad, field, g) => ({ bad, field, g });
  const wait = req.filter((k) => !clean(own[k]) && !["gx", "gy"].includes(k)); for (const k of req) { if (!clean(own[k])) { v[k] = NaN; continue; } v[k] = num(own[k]); if (Number.isNaN(v[k]) || (WHOLE.includes(k) && !Number.isInteger(v[k]))) return fail(`${SPOT[k]}: type ${WHOLE.includes(k) ? "a whole number, such as 3" : "a number of millimetres, such as 38 or 38.1"}.`, k); }
  if (wait.length) return { wait }; if (!plainOn) for (const k of ["gx", "gy"]) if (Number.isNaN(v[k])) v[k] = 0; if (v.w < 12) return fail("Label width: a label needs at least 12 mm for a price.", "w"); if (v.h < 8) return fail("Label height: a label needs at least 8 mm for a price.", "h");
  if (plainOn) { const [pw, ph, its] = PLAIN, nx = floor((pw - EDGE * 2 + 1e-6) / v.w), ny = floor((ph - EDGE * 2 + 1e-6) / v.h); if (!nx) return fail(`Label width: at most ${mm(pw - EDGE * 2)} mm fits on ${its} with a margin.`, "w"); if (!ny) return fail(`Label height: at most ${mm(ph - EDGE * 2)} mm fits on ${its} with a margin.`, "h"); return { g: { pw, ph, w: v.w, h: v.h, nx, ny, gx: 0, gy: 0, left: (pw - nx * v.w) / 2, top: (ph - ny * v.h) / 2, cut: true } }; }
  for (const k of ["pw", "ph"]) if (v[k] < 12 || v[k] > 1000) return fail(`${SPOT[k]}: use a size from 12 to 1,000 mm.`, k); for (const k of WHOLE) if (v[k] < 1 || v[k] > 60) return fail(`${SPOT[k]}: use a number from 1 to 60.`, k);
  const W = v.left + v.nx * v.w + (v.nx - 1) * v.gx, H = v.top + v.ny * v.h + (v.ny - 1) * v.gy; if (W > v.pw + 0.02) return fail(`${many(v.nx, "label")} across ${v.nx === 1 ? "needs" : "need"} ${mm(W)} mm with the left margin. The paper is ${mm(v.pw)} mm wide.`, "nx", v); if (H > v.ph + 0.02) return fail(`${many(v.ny, "label")} down ${v.ny === 1 ? "needs" : "need"} ${mm(H)} mm with the top margin. The paper is ${mm(v.ph)} mm high.`, "ny", v); return { g: v };
}
const spot = (g, i) => [g.left + (i % g.nx) * (g.w + g.gx), g.top + floor(i / g.nx) * (g.h + g.gy)], box = (x, y, w, h) => [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]].map(([c, ...v]) => [c, ...v.map((n) => n * MM)]);
/** Lines to cut along. They run on into the margin, so a ruler finds them. */
const cuts = (g) => { const X = g.nx * g.w, Y = g.ny * g.h, l = (a, b, c, d) => ({ d: [["M", a * MM, b * MM], ["L", c * MM, d * MM]], s: "#999999", w: 0.4 }); return [...[...Array(g.nx + 1).keys()].map((i) => l(g.left + i * g.w, g.top - 3, g.left + i * g.w, g.top + Y + 3)), ...[...Array(g.ny + 1).keys()].map((i) => l(g.left - 3, g.top + i * g.h, g.left + X + 3, g.top + i * g.h))]; };
/** The labels of one sheet, moved to their places. */
const fill = (g, look, flat, from, page) => { const per = g.nx * g.ny, res = []; for (let i = 0; i < per; i++) { const o = flat[page * per + i - from]; if (!o) continue; const [x, y] = spot(g, i); for (const q of lay(o, look, g.w * MM, g.h * MM).items) res.push({ ...q, x: q.x + x * MM, y: q.y + y * MM }); } return res; };
/** The finished file. It also asks the printer not to shrink the page. */
async function pdfOf(g, title, pages, each, fixed, on) {
  const b = await makePdf({}, { W: g.pw * MM, H: g.ph * MM, fixed, each, title }, pages, new Map(), on), P = await L.lib(), doc = await openLib(b); doc.catalog.getOrCreateViewerPreferences().setPrintScaling(P.PrintScaling.None); return savePdf(doc);
}

/* ---------- What is kept: papers under a name, the last sizes and choices, and the prices last printed ---------- */
const obj = (v) => (v && typeof v === "object" && !Array.isArray(v) ? v : {}), stored = () => { try { return obj(JSON.parse(localStorage.getItem(KEY))); } catch { return {}; } };
/** Read again right before writing, so another open tab keeps what it saved. */
const keep = (fn) => { if (keep.off) return false; try { const v = stored(); fn(v); localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch { return false; } };
const typed = (v, ks) => Object.fromEntries(ks.map((k) => [k, typeof v?.[k] === "string" ? v[k].slice(0, 12) : ""])), KS = Object.keys(SPOT);
const papersIn = (v) => (Array.isArray(v.papers) ? v.papers : []).filter((p) => typeof p?.id === "string" && typeof p.name === "string").map((p) => ({ id: p.id, name: p.name, ...typed(p, KS) }));
const shopItems = () => { try { const v = JSON.parse(localStorage.getItem(SHOP)); return (Array.isArray(v?.items) ? v.items : []).filter((x) => typeof x?.name === "string" && clean(x.name)); } catch { return []; } };

/* ---------- The page ---------- */
function mount(root) {
  const v0 = stored(), kb = (t, fn, at) => button(t, fn, ".ghost.small", at), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), say = (n, t) => { n.hidden = !t; if (n.textContent !== (t || "")) n.textContent = t || ""; };
  const look = { price: PRICE[v0.look?.price] ? v0.look.price : "m", ...Object.fromEntries(["mrp", "unit", "code"].map((k) => [k, v0.look?.[k] !== false])), sign: v0.look?.sign ?? inIndia() };
  let papers = papersIn(v0), now = v0.now === "own" || papers.some((p) => p.id === v0.now) ? v0.now : "plain", flat0 = { w: "64", h: "34", ...Object.fromEntries(Object.entries(typed(v0.plain, ["w", "h"])).filter(([, x]) => x)) }, own = { gx: "0", gy: "0", pw: "210", ph: "297", ...Object.fromEntries(Object.entries(typed(papers.find((p) => p.id === now) || v0.own, KS)).filter(([, x]) => x)) };
  let from = shopItems().length ? "shop" : "list", ready = false, working = false, R = { items: [], cols: [], role: {}, notes: [] }, how = {}, sheets = null, only = null, more = 60, open = "", cur = null, page = 0, startAt = 1, okOdd = "", raf, S = sheetOf(flat0, true);
  /** What was typed about an item stays with it, also when the list is read again. */
  const sets = { shop: [], list: [] }, edits = { shop: new Map(), list: new Map() }, ticks = { shop: new Map(), list: new Map() }, all = () => sets[from], on = () => all().filter((x) => x.on), noPrice = () => on().filter((x) => !has(x)), badN = () => on().filter((x) => !Number.isInteger(x.n)), use = () => on().filter((x) => has(x) && x.n > 0), gridNow = () => (S.bad ? null : S.g);

  /* 1. The goods */
  const tabs = choice("Where the goods come from", [["shop", "From your billing items"], ["list", "Paste or open a list"]], from, (v) => { from = v; only = null; q.value = ""; open = ""; more = 60; cur = null; page = 0; hush(); face(); });
  const ta = el("textarea", { id: "lb-list", rows: "6", spellcheck: false, autocomplete: "off", placeholder: "Toor dal, 145, 1 kg\nBath soap, 42, 100 g", oninput: () => { how = {}; sheets = null; clearTimeout(ta.t); ta.t = setTimeout(read, 200); } }), dz = dropzone({ accept: ".xlsx,.xlsm,.csv,.tsv,.txt", label: "Choose a list", small: true, raw: true, onfiles: ([f]) => openList(f) }); dz.box.querySelector("p").textContent = "Excel or CSV. Or drop it here.";
  const notes = el("div"), howBox = el("details.plus", { hidden: true }, el("summary", {}, "Change how the list is read")), pasteBox = el("div", {}, el("label.ct-lab", { for: "lb-list" }, "One item on each line", el("small", {}, "Name, price, size. Or copy the table from Excel with its headings.")), ta, dz.box, notes, howBox), empty = el("p.note", { hidden: true }, "There are no items in Shop billing in this browser. ", el("a", { href: document.documentElement.dataset.base + "pos-billing/" }, "Add them there"), ", or paste a list.");
  const q = el("input", { type: "search", id: "lb-find", autocomplete: "off", placeholder: "Name or code", oninput: () => { more = 60; rowsNow(); } }), count = el("p.ct-count", { role: "status" }), bar = el("p.acts.lb-bar"), eachN = el("input", { type: "text", inputmode: "numeric", id: "lb-each", value: "1", autocomplete: "off", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); setAll(); } } }), each = el("div.lb-each", {}, el("label", { for: "lb-each" }, "How many of each"), eachN, kb("Set for all ticked", setAll)), said = el("p.lb-said", { role: "status", hidden: true }), ask = el("div"), ul = el("ul.lb-rows"), moreB = kb("Show more", () => { const n = ul.children.length; more += 200; rowsNow(); ul.children[n]?.querySelector("input").focus(); });
  const goods = el("div", {}, count, el("div.lb-find", {}, el("label", { for: "lb-find" }, "Find an item"), q), bar, each, said, ask, ul, moreB), s1 = el("section.step", {}, el("h2", {}, "1. What to label"), tabs.box, empty, pasteBox, goods);
  /** Said right where it was done, so nothing on a phone is covered. */
  const tell = (n, t, undo) => { hush(); n.replaceChildren(t + " ", ...(undo ? [el("button.lnk", { type: "button", onclick: () => { hush(); undo(); } }, "Undo")] : [])); n.hidden = false; }, hush = () => { said.hidden = said3.hidden = true; };

  /* 2. The label */
  const big = el("canvas", { role: "img" }), who = el("p.lb-who", { role: "status" }), prevB = kb("Previous", () => step(-1)), nextB = kb("Next", () => step(1)), tip2 = el("div"), sizeP = choice("Size of the price", Object.entries(PRICE).map(([k, v]) => [k, v[0]]), look.price, (v) => { look.price = v; keep((s) => { s.look = look; }); touch(); });
  const lk = fields([["mrp", "Print the MRP"], ["unit", "Print the size or pack"], ["code", "Print the code", "As letters and numbers, not as a barcode."], ["sign", "Put ₹ in front of the price", "Only where the price is a plain number."]].map(([id, label, hint]) => ({ id, label, hint, type: "check", def: look[id] })), (v) => { Object.assign(look, v); keep((s) => { s.look = look; }); touch(); });
  const s2 = el("section.step", {}, el("h2", {}, "2. The label"), who, el("div.ct-paper.lb-big", {}, big), el("p.acts", {}, prevB, nextB), tip2, el("p.lb-lab", {}, "Size of the price"), sizeP.box, lk.box);

  /* 3. The paper */
  const pick = el("select", { id: "lb-paper", onchange: () => choose(pick.value) }), inp = {}, cell = (k, src, hint) => { const i = (inp[(src === flat0 ? "a4-" : "") + k] = el("input", { type: "text", inputmode: WHOLE.includes(k) ? "numeric" : "decimal", autocomplete: "off", id: `lb-${src === flat0 ? "a4-" : ""}${k}`, value: src[k] || "", oninput: () => { src[k] = i.value; page = 0; hush(); sizes(true); } })); return el("div", {}, el("label", { for: i.id }, SPOT[k], hint && el("small", {}, hint)), i); };
  const flatBox = el("div", {}, el("p.small", {}, "Choose how large each label is. As many as fit go on the sheet, with lines to cut along."), el("div.lb-grid", {}, cell("w", flat0, "in mm"), cell("h", flat0, "in mm")));
  const ownBox = el("div", {}, el("p.small", {}, "Measure your label sheet with a ruler, in millimetres. The drawing changes as you type."), el("div.lb-grid", {}, cell("w", own, "in mm"), cell("h", own, "in mm"), cell("nx", own), cell("ny", own), cell("top", own, "mm, paper edge to first label"), cell("left", own, "mm, paper edge to first label"), cell("gx", own, "in mm, 0 if they touch"), cell("gy", own, "in mm, 0 if they touch")), el("details.plus", {}, el("summary", {}, "The paper is not A4"), el("div.lb-grid", {}, cell("pw", own, "in mm"), cell("ph", own, "in mm"))));
  const err = el("p.bad", { role: "alert", hidden: true }), nm = el("input", { type: "text", id: "lb-name", autocomplete: "off", maxlength: "40", placeholder: "Such as Small shelf labels", onkeydown: (e) => { if (e.key === "Enter") { e.preventDefault(); savePaper(); } } }), nameRow = el("div.lb-save", {}, el("label", { for: "lb-name" }, "Name of this paper"), nm, kb("Save this paper", savePaper)), delB = kb("Delete this paper", delPaper), said3 = el("p.lb-said", { role: "status", hidden: true });
  const at = el("input", { type: "text", inputmode: "numeric", id: "lb-at", autocomplete: "off", value: "1", oninput: () => { const g = gridNow(), n = /^\s*\d+\s*$/.test(at.value) ? +at.value : NaN; const ok = g && n >= 1 && n <= g.nx * g.ny; at.setAttribute("aria-invalid", String(!ok)); say(atBad, ok || !g ? "" : `Use a number from 1 to ${g.nx * g.ny}.`); if (ok) { startAt = n; page = 0; touch(); } } }), atBad = el("p.bad", { role: "alert", hidden: true }), lastB = el("div"), atBox = el("div", {}, el("div.fld", {}, el("label", { for: "lb-at" }, "Start at label", el("small", {}, "For a sheet that is partly used. Or tap the first free label on the drawing.")), at), atBad, lastB);
  const testB = kb("Save a test sheet", testSheet), testBox = el("div.lb-test", {}, el("p.small", {}, "Print a test on plain paper and hold it against your labels. If it is a little off, change the margins."), el("p.acts", {}, testB)), clearB = kb("Clear these details", wipe), keepNote = el("p.small", {}, "Papers, choices and the prices you last printed stay in this browser. A pasted list does not.");
  const s3 = el("section.step.lb-s3", {}, el("h2", {}, "3. Your label paper"), el("div.fld", {}, el("label", { for: "lb-paper" }, "Paper"), pick), flatBox, ownBox, err, nameRow, el("p.acts", {}, delB), said3, atBox, testBox, el("div.ct-keep", {}, keepNote, clearB));

  /* The sheet */
  const sheet = el("canvas", { role: "img", onclick: tap }), cap = el("p.small", { role: "status" }), pg = el("p.acts.lb-pg", {}, kb("Previous sheet", () => { page--; touch(); }), kb("Next sheet", () => { page++; touch(); })), tips = el("div"), side = el("section.step.ct-side.lb-side", {}, el("h2", {}, "The sheet"), cap, el("div.ct-paper.lb-sheet", {}, sheet), pg, tips);
  const warn = el("p.small.ct-unused", { hidden: true, role: "status" }), go = el("button.btn", { type: "button", disabled: true, onclick: run }), plate = el("div.plate.work.ct-work.lb-work", {}, el("div.ct-two", {}, el("div.ct-a", {}, s1, s2, s3), side), el("section.step.run", {}, warn, el("p.acts", {}, go), m.box)); root.append(plate, res);

  /* Reading */
  const letters = async () => { if (ready && HINDI.test(all().map((x) => x.name + x.size + x.price).join())) await needHindi(false).catch(() => {}); };
  /** Fresh rows, with what the person typed and ticked put back on them. */
  function build(k, base, tick0) { const seen = new Map(), last = obj(stored().last); sets[k] = base.map((b) => { const id0 = k === "shop" ? "b" + b.id : "n" + [b.name, b.size, b.code].map((x) => clean(x).toLowerCase()).join("|"), c = (seen.get(id0) || 0) + 1; seen.set(id0, c); const key = c > 1 ? id0 + "#" + c : id0, raw = key + "|" + b.price, t = ticks[k].get(key); return { ...b, key, raw, last: Array.isArray(last[key]) ? last[key] : null, on: tick0, ...t, ...edits[k].get(raw) }; }); if (cur) cur = sets[k].find((x) => x.key === cur.key) || null; }
  function readShop() { const more0 = obj(stored().more); build("shop", shopItems().map((x) => { const o = obj(more0[x.id]); return { id: String(x.id ?? x.name), name: clean(x.name), price: saved(x.price), mrp: String(o.mrp || ""), size: String(o.size || ""), code: clean(x.code), n: 1 }; }), false); }
  let seq = 0; async function read() { const me = ++seq, r = await readGoods(ta.value, how); if (me !== seq) return; R = r; only = null; build("list", r.items, true); await letters(); if (me === seq) face(); }
  const put = (t) => { const was = [ta.value, how, sheets]; ta.value = t; ta.scrollTop = 0; how = {}; ticks.list.clear(); edits.list.clear(); return was; }, line = (c) => (/^"|[\t\n]/.test(c) ? `"${c.replace(/"/g, '""')}"` : c), table = (rows) => rows.map((r) => r.map((c) => line(clean(c))).join("\t").replace(/\t+$/, "")).join("\n").replace(/^\n+|\n+$/g, "");
  async function openList(x) {
    m.set(0.3, "Reading the list…"); try {
      const o = await import("./office-in.js"), b = new Uint8Array(await x.file.arrayBuffer()); let t, s = null;
      if (b[0] === 0x50 && b[1] === 0x4b) { const w = await o.xlsx(b); try { const v = w.sheets.filter((q) => !q.hidden && !q.empty); if (!v.length) throw new UserError(`“${x.name}” has no items in it.`); const g = v.map((q) => [q.name, gridOf(q)]), k = g.find(([, r]) => r.slice(0, 3).some((h) => h.some((c) => HEAD.price[0].test(c)) && h.some((c) => HEAD.name[0].test(clean(c))))) || g[0]; t = table(k[1]); s = g.length > 1 ? { now: k[0], all: g } : null; } finally { w.free(); } }
      else if (/\.xls[xm]?$/i.test(x.name)) throw new UserError("This Excel file could not be read. Save it as .xlsx or CSV, or copy the table and paste it."); else { t = o.decode(b).replace(/^\ufeff/, ""); if (!t.trim()) throw new UserError(`“${x.name}” is empty.`); t = t.replace(/\r\n?/g, "\n").replace(/^\n+|\s+$/g, ""); if (/"/.test(t)) t = table(o.csvRows(t, "")); }
      const was = put(t); sheets = s; tabs.set("list", true); from = "list"; m.done(); await read(); if (was[0].trim() && was[0] !== t) tell(said, "The new list took the place of the old one.", () => { put(was[0]); how = was[1]; sheets = was[2]; read(); });
    } catch (e) { m.fail(e); }
  }
  const showLine = (n) => { const l = ta.value.split("\n"), a = l.slice(0, n - 1).join("\n").length + (n > 1 ? 1 : 0); ta.focus(); ta.setSelectionRange(a, a + (l[n - 1] || "").length); }, note = (v, t, ...b) => v.push(el("div.note.ct-tip", {}, el("p", {}, t), b.filter(Boolean).length > 0 && el("p.acts", {}, b)));
  function readNotes() {
    const v = []; if (from !== "list") return notes.replaceChildren();
    if (sheets) note(v, `This file has ${sheets.all.length} sheets. The goods are from “${sheets.now}”.`, ...sheets.all.filter(([k]) => k !== sheets.now).slice(0, 6).map(([k, r]) => kb(`Use “${k}”`, () => { const s = sheets; put(table(r)); sheets = { ...s, now: k }; read(); })));
    if (R.example) note(v, `Is ${R.example.join(",")} one price, or are ${R.example[0]} and ${R.example[1]} two?`, kb(`${R.example.join(",")} is one price`, () => { how = { ...how, whole: true }; read(); }), kb("They are two", () => { how = { ...how, whole: false }; read(); }));
    for (const x of R.notes) if (!(x.line && okOdd === ta.value)) note(v, x.say, x.set && kb(x.label, () => { how = { ...how, role: { ...how.role, [x.set[0]]: x.set[1] } }; read(); }), x.line && kb("Show it", () => showLine(x.line)), x.line && kb("It is right as it is", () => { okOdd = ta.value; readNotes(); }));
    const n = R.role, nameOf = (i) => R.cols.find((c) => c[0] === i)?.[1], got = Object.keys(ROLE).filter((k) => n[k] != null); if (R.items.length && R.head) note(v, `Read from your headings: ${got.map((k) => `${k === "n" ? "how many" : k === "mrp" ? "MRP" : k} from “${nameOf(n[k])}”`).join(", ")}.`); notes.replaceChildren(...v);
    howBox.hidden = !R.items.length || R.cols.length < 2; if (howBox.hidden) return; const id = document.activeElement?.dataset?.role, f = [...Object.keys(ROLE).map((k) => { const s = el("select", { id: "lb-r" + k, "data-role": k, onchange: () => { how = { ...how, role: { ...how.role, [k]: +s.value } }; read(); } }, k !== "name" && el("option", { value: "-1" }, "Not in the list"), R.cols.map(([i, t]) => el("option", { value: String(i), selected: n[k] === i }, t))); return el("div.fld", {}, el("label", { for: s.id }, ROLE[k] + (k === "n" ? "" : " is in")), s); }), (() => { const c = el("input", { type: "checkbox", id: "lb-rh", checked: !!R.head, "data-role": "head", onchange: () => { how = { head: c.checked }; read(); } }); return el("div.fld.ck", {}, el("label", { for: "lb-rh" }, "The first line is headings, not an item"), c); })()]; howBox.replaceChildren(howBox.firstChild, ...f); if (id) howBox.querySelector(`[data-role="${id}"]`)?.focus();
  }

  /* The rows */
  const remember = (x, o) => { Object.assign(x, o); const t = {}, e = {}; for (const k in o) (k === "on" || k === "n" ? t : e)[k] = o[k]; if (Object.keys(t).length) ticks[from].set(x.key, { ...ticks[from].get(x.key), ...t }); if (Object.keys(e).length) edits[from].set(x.raw, { ...edits[from].get(x.raw), ...e }); if (from === "shop" && ("mrp" in o || "size" in o)) keep((s) => { (s.more = obj(s.more))[x.id] = { mrp: x.mrp, size: x.size }; }); };
  const shown = () => { const t = clean(q.value).toLowerCase(); return all().filter((x) => (!only || only.has(x)) && (!t || (x.name + " " + x.code).toLowerCase().includes(t))); };
  /** Ticks many at once, with a way back. */
  const tickAll = (f, t) => { const was = all().map((x) => [x, x.on]); for (const x of all()) { const v = f(x); if (v !== x.on) remember(x, { on: v }); } rowsNow(); changed(); tell(said, t, () => { for (const [x, v] of was) remember(x, { on: v }); rowsNow(); changed(); }); };
  function setAll() { const n = /^\s*\d{1,5}\s*$/.test(eachN.value) ? +eachN.value : 0, v = on(); if (!n) { tell(said, "Type a whole number, such as 4."); return eachN.focus(); } if (!v.length) return tell(said, "Tick the items first."); const was = v.map((x) => [x, x.n]); for (const x of v) remember(x, { n }); rowsNow(); changed(); tell(said, `${many(n, "label")} for ${v.length === 1 ? "1 item" : `each of ${v.length} items`}.`, () => { for (const [x, k] of was) remember(x, { n: k }); rowsNow(); changed(); }); }
  const moved = (x) => x.last && has(x) && (same(x.last[0]) !== same(x.price) || same(x.last[1] || "") !== same(x.mrp)), sub = (x) => [has(x) ? rupee(clean(x.price), look.sign) : "No price", clean(x.size), priced(x.mrp) && "MRP " + clean(x.mrp), moved(x) && `was ${x.last[0]}${same(x.last[0]) === same(x.price) ? ", MRP changed" : ""}`].filter(Boolean).join(" · ");
  function row(x) {
    const i = "lb-i" + uid(), tk = el("input", { type: "checkbox", id: i, checked: x.on, onchange: () => { remember(x, { on: tk.checked }); if (x.on) cur = x; changed(); } }), info = el("i", {}, sub(x)), name = el("b", {}, x.name), fresh = () => { info.textContent = sub(x); name.textContent = x.name; info.classList.toggle("bad", !has(x)); }, pick0 = () => { cur = x; touch(); };
    const n = el("input", { type: "text", inputmode: "numeric", value: Number.isInteger(x.n) ? String(x.n) : "", autocomplete: "off", "aria-label": `How many labels for ${x.name}`, onfocus: () => { n.select(); }, oninput: () => { const v = /^\s*\d{1,5}\s*$/.test(n.value) ? +n.value : NaN; n.setAttribute("aria-invalid", String(!Number.isInteger(v))); remember(x, { n: v, ...(v > 0 && !x.on && { on: true }) }); tk.checked = x.on; cur = x; changed(); } });
    const F = (k, label, hint) => { const id = "lb-e" + uid(), t = el("input", { type: "text", id, value: k === "price" && !has(x) ? "" : x[k], placeholder: k === "price" && !has(x) && clean(x[k]) ? "Now: " + clean(x[k]) : null, autocomplete: "off", onfocus: pick0, oninput: () => { remember(x, { [k]: clean(t.value), ...(k === "price" && priced(t.value) && !x.on && { on: true }) }); tk.checked = x.on; fresh(); cur = x; changed(); } }); t.dataset.f = k; return el("div", {}, el("label", { for: id }, label, hint && el("small", {}, hint)), t); };
    const ed = open === x.key, ch = kb(ed ? "Close" : "Change", () => { open = ed ? "" : x.key; cur = x; rowsNow(); touch(); const l = [...ul.children].find((q) => q.dataset.k === x.key); (ed ? l?.querySelector(".btn") : l?.querySelector("[data-f]"))?.focus(); }, { "aria-label": `${ed ? "Close" : "Change"} ${x.name}`, "aria-expanded": String(ed) }); fresh();
    return el("li", { "data-k": x.key }, el("div.lb-row", {}, el("label.lb-t", { for: i }, tk, el("span", {}, name, info)), n, ch), ed ? el("div.lb-ed", {}, F("name", "Name"), F("price", "Price"), F("mrp", "MRP", "if you print one"), F("size", "Size or pack"), F("code", "Code"), from === "shop" && el("p.small", {}, "Changed for the labels only. Shop billing keeps its own name and price.")) : !has(x) && el("div.lb-ed", {}, sizey(x.price) && el("p.lb-odd", {}, `“${clean(x.price)}” looks like a size, not a price.`), F("price", "Type the price of " + x.name), sizey(x.price) && kb("It is the price", () => { remember(x, { sure: true }); rowsNow(); changed(); })));
  }
  function rowsNow() { const v = shown(); ul.replaceChildren(...v.slice(0, more).map(row)); moreB.hidden = v.length <= more; moreB.textContent = `Show more (${(v.length - more).toLocaleString("en-IN")} left)`; if (!v.length && all().length) ul.append(el("li", {}, el("p.small", {}, "No item matches that."))); }
  const showOnly = (v) => { only = new Set(v); q.value = ""; more = 60; open = ""; rowsNow(); changed(); (ul.querySelector("[data-f]") || ul.querySelector(".lb-row>input"))?.focus(); };
  /** Buttons over the rows, and what has to be answered. */
  function heads() {
    const a = all(), n = on().length, no = noPrice(), bn = badN(), ch = a.filter(moved), nw = a.some((x) => x.last) ? a.filter((x) => !x.last) : [], v = [], b = []; goods.hidden = !a.length; if (!a.length) return;
    say(count, `${many(n, "item")} ticked${n < a.length ? ` of ${a.length.toLocaleString("en-IN")}` : ""}`); if (only) b.push(["all", "Show all items", () => { only = null; rowsNow(); heads(); }]); b.push(["tick", "Tick all", () => { const s = new Set(shown()); tickAll((x) => x.on || s.has(x), `${many(s.size, "item")} ticked.`); }], ["none", "Untick all", () => tickAll(() => false, "Nothing is ticked now.")]);
    if (ch.length) b.unshift(["ch", `Only prices changed since last time: ${many(ch.length, "item")}`, () => tickAll((x) => ch.includes(x), `Only the ${many(ch.length, "item")} with a new price ${ch.length === 1 ? "is" : "are"} ticked.`)]); if (nw.length && nw.length < a.length) b.splice(ch.length ? 1 : 0, 0, ["nw", `Only items not printed before: ${nw.length}`, () => tickAll((x) => nw.includes(x), `Only the ${many(nw.length, "new item")} ${nw.length === 1 ? "is" : "are"} ticked.`)]);
    const sig = b.map((x) => x[1]).join(); if (bar.sig !== sig) { const f = document.activeElement?.dataset?.b; bar.sig = sig; bar.replaceChildren(...b.map(([k, t, fn]) => kb(t, fn, { "data-b": k }))); if (f) bar.querySelector(`[data-b="${f}"]`)?.focus(); }
    if (no.length) note(v, `${no.length === 1 ? "1 item has" : no.length + " items have"} no price${no.some((x) => /\p{Nd}/u.test(x.price)) ? ", or a price that cannot be printed" : ""}.`, kb(no.length === 1 ? "Show it" : "Show them", () => showOnly(noPrice())), kb(no.length === 1 ? "Leave it out" : "Leave them out", () => { const s = new Set(noPrice()); only = null; tickAll((x) => x.on && !s.has(x), `${many(s.size, "item")} left out.`); }));
    if (bn.length) note(v, `How many labels? ${listed(bn.map((x) => x.name))} ${bn.length === 1 ? "needs" : "need"} a whole number.`, kb("Show", () => showOnly(badN())));
    const over = use().filter((x) => value(x.mrp) < value(x.price)); if (over.length) note(v, `The price is higher than the MRP for ${listed(over.map((x) => x.name))}. Check ${over.length === 1 ? "it" : "them"}.`, kb("Show", () => showOnly(over)));
    const by = new Map(); for (const x of on()) { const k = [x.name, x.size].map((t) => clean(t).toLowerCase()).join("|"); by.set(k, [...(by.get(k) || []), x]); } const two = [...by.values()].filter((g) => new Set(g.map((x) => same(x.price))).size > 1); if (two.length) note(v, `${listed(two.map((g) => g[0].name))} ${two.length === 1 ? "is" : "are"} there more than once with different prices.`, kb("Show", () => showOnly(two.flat())));
    const lost = ready ? on().filter((x) => lacks(x.name + x.size + x.price).length) : []; if (lost.length) note(v, `This device has no letters for ${listed(lost.map((x) => x.name))}, so they would print as empty boxes. Try another phone or computer.`);
    const s2 = v.map((x) => x.textContent).join("|"); if (ask.sig !== s2) { ask.sig = s2; ask.replaceChildren(...v); }
  }

  /* The paper */
  function pickNow() { pick.replaceChildren(el("option", { value: "plain", selected: now === "plain" }, `Plain ${PLAIN[2]}, cut by hand`), ...papers.map((p) => el("option", { value: p.id, selected: p.id === now }, p.name)), el("option", { value: "own", selected: now === "own" }, papers.length ? "Another label paper" : "My own label paper")); }
  const saw = (id) => obj(stored().used)[id];
  function choose(id) { now = id; const p = papers.find((x) => x.id === id); if (id !== "plain") { const v = p || { ...typed({}, KS), gx: "0", gy: "0", pw: "210", ph: "297", ...Object.fromEntries(Object.entries(typed(stored().own, KS)).filter(([, x]) => x)) }; for (const k of KS) inp[k].value = own[k] = v[k] || ""; } nm.value = p?.name || ""; startAt = 1; page = 0; hush(); pickNow(); sizes(); keep((s) => { s.now = now; }); }
  function sizes(write) {
    const p = now === "plain"; S = sheetOf(p ? flat0 : own, p); flatBox.hidden = !p; ownBox.hidden = nameRow.hidden = atBox.hidden = p; delB.parentNode.hidden = !papers.some((x) => x.id === now); testBox.hidden = p; testB.disabled = !gridNow(); say(err, S.bad); for (const k in inp) inp[k].setAttribute("aria-invalid", String(!!S.bad && k === (p ? "a4-" : "") + S.field));
    if (startAt > (gridNow() ? gridNow().nx * gridNow().ny : Infinity)) startAt = 1; if (document.activeElement !== at || !S.g) { at.value = String(startAt); say(atBad); at.removeAttribute("aria-invalid"); } const u = !p && saw(now); lastB.replaceChildren(...(gridNow() && u > 1 && u <= S.g.nx * S.g.ny && startAt === 1 ? [el("div.note.ct-tip", {}, el("p", {}, `Last time the sheet was used up to label ${u - 1}.`), el("p.acts", {}, kb(`Start at label ${u}`, () => { startAt = u; at.value = String(u); page = 0; sizes(); at.focus(); })))] : []));
    if (write) { clearTimeout(sizes.t); sizes.t = setTimeout(() => keep((s) => { s.plain = { ...flat0 }; if (now === "own") s.own = { ...own }; }), 300); } touch();
  }
  function savePaper() {
    const name = clean(nm.value); if (S.wait || S.bad) return tell(said3, S.bad ? "Put the sizes right first." : `Type the sizes first: ${listed(S.wait.map((k) => SPOT[k].toLowerCase()))}.`); if (!name) { tell(said3, "Give this paper a name first."); return nm.focus(); }
    const was = papers.map((p) => ({ ...p })), was0 = now, old = papers.find((p) => p.name.toLowerCase() === name.toLowerCase()), id = old?.id || "p" + uid(), p = { id, name, ...typed(own, KS) }, ok = keep((s) => { const l = papersIn(s); s.papers = l.some((x) => x.id === id) ? l.map((x) => (x.id === id ? p : x)) : [...l, p]; s.now = id; delete s.own; }); if (!ok) return tell(said3, "This browser did not keep the paper. It can still be used now.");
    papers = papersIn(stored()); now = id; pickNow(); sizes(); tell(said3, old ? `“${name}” now has these sizes.` : `“${name}” is saved.`, () => { keep((s) => { s.papers = was; s.now = was0; if (was0 === "own") s.own = { ...own }; }); papers = was; now = was0; pickNow(); sizes(); });
  }
  function delPaper() { const p = papers.find((x) => x.id === now), u = saw(now); if (!p) return; keep((s) => { s.papers = papersIn(s).filter((x) => x.id !== p.id); if (s.used) delete s.used[p.id]; }); papers = papersIn(stored()); choose("plain"); tell(said3, `“${p.name}” is deleted.`, () => { keep((s) => { s.papers = [...papersIn(s), p]; if (u) (s.used = obj(s.used))[p.id] = u; }); papers = papersIn(stored()); choose(p.id); }); pick.focus(); }
  async function wipe() { if (!(await dialog("Clear these details?", el("p", {}, "Your saved papers, the choices on this page and the list of prices last printed are removed from this browser. Shop billing is not touched."), [{ label: "Clear them", value: () => true }, { label: "Keep them", ghost: true, value: () => null }]))) return; clearTimeout(sizes.t); keep.off = true; try { localStorage.removeItem(KEY); } catch { /* blocked */ } busy(false); location.reload(); }
  addEventListener("storage", (e) => { if (e.key === SHOP) { readShop(); if (from === "shop") face(); } if (e.key === KEY && !e.newValue) keep.off = true; });

  /* Drawing */
  const flat = () => { const r = []; for (const x of use()) { for (let i = 0; i < x.n && r.length <= MOST; i++) r.push(x); if (r.length > MOST) break; } return r; }, sizeOf = () => { const N = use().reduce((a, x) => a + x.n, 0), g = gridNow(); return { N, per: g ? g.nx * g.ny : 0, from: now === "plain" ? 0 : startAt - 1, get sheets() { return g && N ? ceil((this.from + N) / this.per) : 0; } }; };
  const SAMPLE = { name: "Toor dal", price: "145", mrp: "160", size: "1 kg", code: "TD1" };
  function step(d) { const v = on(); if (v.length < 2) return; const i = v.indexOf(cur); cur = v[(max(0, i) + d + v.length) % v.length]; touch(); }
  function tap(e) { const g = gridNow(); if (!g || now === "plain") return; const r = sheet.getBoundingClientRect(), x = ((e.clientX - r.left) / r.width) * g.pw, y = ((e.clientY - r.top) / r.height) * g.ph; let b = -1, d = Infinity; for (let i = 0; i < g.nx * g.ny; i++) { const [a, c] = spot(g, i), u = Math.hypot(max(a - x, 0, x - a - g.w), max(c - y, 0, y - c - g.h)); if (u < d) { d = u; b = i; } } if (d > 6) return; startAt = b + 1; at.value = String(startAt); at.removeAttribute("aria-invalid"); say(atBad); page = 0; sizes(); }
  function face() { empty.hidden = from !== "shop" || all().length > 0; pasteBox.hidden = from !== "list"; busy(all().length > 0 || (from === "list" && ta.value.trim())); const b = [...dz.box.querySelectorAll(".btn")][0]; if (b) { b.classList.toggle("ghost", all().length > 0); b.textContent = all().length ? "Choose another list" : "Choose a list"; } readNotes(); rowsNow(); changed(); letters().then(touch); }
  function changed() { heads(); touch(); }
  function touch() { if (!res.hidden) res.hidden = true; if (!working && !m.box.hidden && !dz.box.classList.contains("busy")) m.done(); cancelAnimationFrame(raf); raf = requestAnimationFrame(show); }
  function show() {
    const z = sizeOf(), g = gridNow(), a = all(), no = noPrice(), n = on().length, asks = [from === "list" && R.example && "One question about the list is open.", no.length && `${no.length === 1 ? "1 item has" : no.length + " items have"} no price.`, badN().length && `${badN().length} without a number of labels.`].filter(Boolean); say(warn, a.length ? asks.join(" ") : "");
    go.textContent = !a.length ? (from === "shop" ? "Add items first" : "Paste a list first") : !n ? "Tick the items first" : !g ? (S.wait ? "Type the label sizes first" : "Put the label sizes right first") : z.N > MOST ? `At most ${MOST.toLocaleString("en-IN")} labels at a time` : !z.N ? (no.length ? "Type the prices first" : "Say how many labels") : `Make ${many(z.N, "label")}, ${many(z.sheets, "sheet")}`; go.disabled = working || !ready || !n || !g || z.N > MOST || (!z.N && !asks.length); if (!ready) return;
    // One label, large.
    const v = on(), x = cur && a.includes(cur) ? cur : v[0] || a[0], it = x || SAMPLE, w = g?.w || 64, h = g?.h || 34, r = min(3, max(2, devicePixelRatio || 1)), boxW = min(340, big.parentNode.clientWidth - 24), k = min(boxW / w, 220 / h); prevB.disabled = nextB.disabled = v.length < 2; say(who, !x ? "This is a sample. Your goods show here." : `${x.name}: ${has(x) ? rupee(clean(x.price), look.sign) : "no price yet"}`);
    if (k > 0) { big.width = round(w * k * r); big.height = round(h * k * r); big.style.width = w * k + "px"; const c = big.getContext("2d"); c.fillStyle = "#fff"; c.fillRect(0, 0, big.width, big.height); const o = has(it) ? it : { ...it, price: "no price" }, look1 = look; try { paint(c, lay(o, look1, w * MM, h * MM).items, {}, (k * r) / MM); } catch (e) { say(who, e.message); } } big.setAttribute("aria-label", x ? `Label for ${x.name}, ${mm(w)} by ${mm(h)} mm` : "A sample label");
    const small = g ? use().filter((q) => { try { return lay(q, look, g.w * MM, g.h * MM).tiny; } catch { return true; } }) : [], t2 = []; if (small.length) note(t2, `The letters are very small on the label for ${listed(small.map((q) => q.name))}. Make the name shorter, print less on it, or use a larger label.`, kb(small.length === 1 ? "Show it" : "Show the first", () => { cur = small[0]; touch(); })); if (tip2.sig !== t2.map((q) => q.textContent).join()) { tip2.sig = t2.map((q) => q.textContent).join(); tip2.replaceChildren(...t2); }
    drawSheet(z, g);
  }
  function drawSheet(z, g) {
    const s = S.g, t3 = []; page = clamp(page, 0, max(0, z.sheets - 1)); pg.hidden = z.sheets < 2; pg.children[0].disabled = !page; pg.children[1].disabled = page >= z.sheets - 1; sheet.style.cursor = g && now !== "plain" ? "pointer" : "";
    const pw = s?.pw || num(own.pw) || 210, ph = s?.ph || num(own.ph) || 297, W = min(sheet.parentNode.clientWidth - 24, 560), k = min(W / pw, 620 / ph), r = min(3, max(2, devicePixelRatio || 1)); if (!(k > 0)) return; sheet.width = round(pw * k * r); sheet.height = round(ph * k * r); sheet.style.width = pw * k + "px"; const c = sheet.getContext("2d"), K = (k * r) / MM; c.fillStyle = "#fff"; c.fillRect(0, 0, sheet.width, sheet.height);
    if (s && !S.bad) {
      const per = z.per, f = z.from; if (!g.cut) for (let i = 0; i < per; i++) { const [x, y] = spot(g, i), gone = !page && i < f; paint(c, [gone && { d: box(x, y, g.w, g.h), f: "#D5D8E4" }, { d: box(x, y, g.w, g.h), s: "#9AA3C7", w: 0.5 }].filter(Boolean), {}, K); } else paint(c, cuts(g), {}, K);
      try { paint(c, z.N && z.N <= MOST ? fill(g, look, flat(), f, page) : [], {}, K); } catch { /* the name that is too long is told of beside its label */ }
      const nEdge = g.cut ? 9 : min(g.left, g.top, g.pw - g.left - g.nx * g.w - (g.nx - 1) * g.gx, g.ph - g.top - g.ny * g.h - (g.ny - 1) * g.gy); if (nEdge < 3) note(t3, `Some labels lie ${mm(max(0, nEdge))} mm from the edge of the paper. Many printers leave the edge empty, so print a test sheet first.`);
      say(cap, z.N ? `Sheet ${page + 1} of ${z.sheets}. ${g.nx} across, ${g.ny} down, ${per} on a sheet.${f && !page ? ` Starts at label ${startAt}.` : ""}` : `${g.nx} across, ${g.ny} down, ${per} on a sheet.`); sheet.setAttribute("aria-label", cap.textContent);
    } else { if (s) for (let i = 0; i < min(400, s.nx * s.ny); i++) { const [x, y] = spot(s, i), bad = x + s.w > pw + 0.02 || y + s.h > ph + 0.02; paint(c, [{ d: box(x, y, s.w, s.h), s: bad ? "#C01F33" : "#9AA3C7", w: bad ? 1.6 : 0.6 }], {}, K); } else { const n = Object.fromEntries(KS.map((q) => [q, num(own[q])])), x = n.left || 0, y = n.top || 0; if (n.w > 0 && n.h > 0) for (let i = 0; i < min(60, n.nx || 1); i++) for (let j = 0; j < min(60, n.ny || 1); j++) paint(c, [{ d: box(x + i * (n.w + (n.gx || 0)), y + j * (n.h + (n.gy || 0)), n.w, n.h), s: "#9AA3C7", w: 0.8 }], {}, K); } say(cap, S.wait ? `Still to type: ${listed(S.wait.map((q) => SPOT[q].toLowerCase()))}.` : S.bad); sheet.setAttribute("aria-label", cap.textContent); }
    const sg = t3.map((q) => q.textContent).join(); if (tips.sig !== sg) { tips.sig = sg; tips.replaceChildren(...t3); }
  }
  let wide0 = 0; new ResizeObserver(() => { const w = plate.clientWidth; if (Math.abs(w - wide0) > 2) { wide0 = w; show(); } }).observe(plate);

  /* Making */
  async function work(fn) { if (working) return; working = true; plate.querySelector(".ct-two").inert = true; go.disabled = true; let e, r; try { m.set(0.03, "Getting ready…"); await new Promise((q) => setTimeout(q, 30)); await letters(); r = await fn(); m.done(); } catch (err) { e = err; } working = false; plate.querySelector(".ct-two").inert = false; if (e) m.fail(e); show(); return e ? null : r; }
  const paperSays = (g) => (nameOf(g.pw, g.ph) || `paper of ${mm(g.pw)} × ${mm(g.ph)} mm`);
  async function testSheet() { const g = gridNow(); if (!g) return; const r = await work(() => pdfOf(g, "Test sheet for labels", [{ name: "Test" }], () => [], [...Array(g.nx * g.ny).keys()].flatMap((i) => { const [x, y] = spot(g, i), z = min(g.h * MM * 0.3, 14); return [{ d: box(x, y, g.w, g.h), s: "#555555", w: 0.5 }, ...ink(FONT.helv, String(i + 1), z, (x + 2) * MM, (y + 2) * MM + z * 0.75)]; }))); if (r) { download(new Blob([r], { type: "application/pdf" }), "label test sheet.pdf"); tell(said3, `The test sheet is saved. Print it on ${paperSays(g)} at 100%.`); } testB.focus(); }
  async function settle() {
    if (from === "list" && R.example) { await dialog("How should the list be read?", el("p", {}, `${R.example.join(",")} can be one price or two. Say which it is, above the items.`), [{ label: "Show me" }]); [...notes.children].find((n) => /one price/.test(n.textContent))?.querySelector("button").focus(); return false; }
    const no = noPrice(), k = no.length; if (k) { const a = await dialog(`${k === 1 ? "1 item has" : k + " items have"} no price`, el("p", {}, `${listed(no.map((x) => x.name))}. A label is never printed with an empty price.`), [{ label: k === 1 ? "Show it" : "Show them", value: () => "show" }, { label: k === 1 ? "Leave it out" : `Leave out these ${k}`, ghost: true, value: () => "leave" }, { label: "Go back", ghost: true, value: () => null }]); if (a === "show") showOnly(no); if (a !== "leave") return false; only = null; const s = new Set(no); tickAll((x) => x.on && !s.has(x), `${many(k, "item")} left out.`); }
    const b = badN(); if (b.length) { showOnly(b); return false; } return use().length > 0;
  }
  let busyRun = false; async function run() { if (busyRun || working) return; busyRun = true; try { await make(); } finally { busyRun = false; } } // a second press while a question opens would ask it twice
  async function make() {
    clearTimeout(ta.t); if (from === "list") await read(); if (!(await settle())) return; const g = gridNow(), z = sizeOf(); if (!g || !z.N || z.N > MOST) return; const L0 = { ...look }, v = flat(), items = use().map((x) => ({ ...x })), day = new Date().toLocaleDateString("en-CA"), paper = now, f = z.from, N = z.N, sheetsN = z.sheets;
    const r = await work(async () => { let t = Date.now(); for (const [i, x] of items.entries()) { lay(x, L0, g.w * MM, g.h * MM); if (Date.now() - t > 50) { m.set((0.2 * i) / items.length, `Label ${i + 1} of ${items.length}`); await tick(); t = Date.now(); } } return pdfOf(g, "Price labels", [...Array(sheetsN).keys()].map((p) => ({ name: "Labels", p })), (p) => fill(g, L0, v, f, p.p), g.cut ? cuts(g) : [], (i) => m.set(0.2 + (0.75 * i) / sheetsN, `Sheet ${i} of ${sheetsN}`)); }); if (!r) return;
    const end = (f + N) % z.per, left = end ? z.per - end : 0, kept = keep((s) => { const l = obj(s.last), t = Date.now(); for (const x of items) { delete l[x.key]; l[x.key] = [clean(x.price), priced(x.mrp) ? clean(x.mrp) : "", t]; } const e = Object.entries(l); s.last = Object.fromEntries(e.slice(-6000)); if (paper !== "plain") (s.used = obj(s.used))[paper] = left ? end + 1 : 1; });
    for (const k of ["shop", "list"]) for (const x of sets[k]) { const q = items.find((y) => y.key === x.key); if (q && kept) x.last = [clean(q.price), priced(q.mrp) ? clean(q.mrp) : "", 0]; } if (paper !== "plain") { startAt = 1; at.value = "1"; } sizes(); heads(); rowsNow(); cancelAnimationFrame(raf); show();
    results(res, [out(`price labels ${day}.pdf`, r)], { note: `${many(N, "label")} on ${many(sheetsN, "sheet")}.${left && paper !== "plain" ? ` ${left === 1 ? "1 label is" : left + " labels are"} still free on the last sheet. Next time, start at label ${end + 1}.` : ""}${kept ? "" : " This browser did not remember these prices."}`, html: el("p.note", {}, el("b", {}, `Print on ${paperSays(g)} at 100%.`), g.cut ? " Choose “Actual size”, not “Fit”. Then cut along the grey lines." : " Choose “Actual size”, not “Fit”. Print a test on plain paper and hold it against your labels.") }); const h = res.querySelector(".verdict"); h.tabIndex = -1; h.focus({ preventScroll: true }); res.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  }
  nm.value = papers.find((p) => p.id === now)?.name || ""; readShop(); pickNow(); sizes(); face(); (async () => { await start(); ready = true; await letters(); done.clear(); face(); root.dataset.labels = "1"; })().catch((e) => { console.error(e); m.fail(new UserError("The letter shapes did not load. Check your connection and reload the page.")); });
  /** From the desk: a list opens as the goods. */
  return { take: dz.take };
}
/** The label papers and the places on a sheet, for address labels (addresses.js): one store, so a paper saved on one page is there on the other. */
export { KEY, MM, SPOT, KS, WHOLE, num, mm, sheetOf, spot, box, cuts, obj, stored, keep, typed, papersIn };
export default { "price-labels": { mount } };
