// What will it cost? A part of "Ready for the print shop". The person types what the shop asks. Look: print-cost.css.
// Nothing is counted here a second time: the sides and sheets are those of plan() in print-shop.js. Money is counted in whole small coins (BigInt), so the rows always add up.
import { el, uid } from "./core.js";
import { toast } from "./ui.js";
import { button } from "./kit.js";

const KEY = "pb-rates", LOC = new Intl.NumberFormat().formatToParts(-1234567.5), part = (t) => LOC.find((p) => p.type === t)?.value, HERE = part("decimal") || ".", MOST = 4;
const kept = () => { try { const v = JSON.parse(localStorage.getItem(KEY)); return v && typeof v === "object" ? v : {}; } catch { return {}; } };

/* ---------- Reading a price ---------- */
/** Digits of every script become 0 to 9. */
const latin = (s) => s.replace(/\p{Nd}/gu, (c) => { const x = c.codePointAt(0), l = x & 15; return String(x >= 0x900 && x < 0xe00 ? l - 6 : l); });
/** What is wrong with a price, named by its field. */
const WHY = { digits: (n) => `Type a number for ${n}, such as 0.10 or 0,10.`, zero: (n) => `The price for ${n} cannot be below zero.`, small: (n) => `The price for ${n} can have at most ${MOST} digits after the dot or comma.`, long: (n) => `The price for ${n} is too long.` };
/** What was typed -> null (nothing), {bad: "digits", "zero", "small" or "long", see WHY} or {n: digits as a BigInt, d: how many of them stand after the mark, dec, sep, sign, front, gap, unsure: the mark in "1.234"}. way: {".": "part" | "thousand"}, how such a mark is meant. */
export function price(text, way = {}) {
  const s = latin(String(text ?? "")).replace(/[\u200e\u200f\u061c\u2066-\u2069]/g, "").replace(/٫/g, ".").replace(/٬/g, "'").replace(/\/?[-–—]+$/, "").trim(); if (!s) return null;
  if (/[-−]/.test(s)) return { bad: "zero" };
  // "Rs.50" is fifty: the dot belongs to the word. ".50" is half.
  const m = /^(\D*?)((?:(?<![\p{L}])[.,])?\d(?:[\d.,'’\s]*\d)?)[.,]?(\D*)$/u.exec(s), front = m?.[1].trim(), after = m?.[3].trim(), sign = front || after, no = { bad: "digits" };
  if (!m) return { bad: "digits", none: /^[\p{Sc}.,]+$/u.test(s) };
  if ((front && after) || (sign && !/^[\p{L}\p{M}.]{0,6}\s?\p{Sc}?$/u.test(sign))) return no;
  let b = m[2].replace(/\s+/g, " "), dec = "", sep = "", unsure = ""; const marks = [...new Set(b.replace(/\d/g, ""))];
  if (marks.length > 2) return no;
  const last = /[.,]/.exec([...b].reverse().join(""))?.[0], once = last && b.split(last).length === 2;
  if (marks.length === 2) { if (!once || b.lastIndexOf(last) < b.lastIndexOf(marks.find((x) => x !== last))) return no; dec = last; }
  else if (last && once) { const [a, z] = b.split(last); if (z.length === 3 && a.length < 4 && +a > 0) { unsure = last; dec = way[last] === "part" ? last : ""; } else dec = last; }
  const [whole, small = ""] = dec ? b.split(dec) : [b]; sep = whole.replace(/\d/g, "")[0] || "";
  if (sep && !new RegExp(`^\\d{1,3}(\\${sep}\\d{2,3})*\\${sep}\\d{3}$`).test(whole)) return no;
  if (small.length > MOST) return { bad: "small" };
  const w = whole.replace(/\D/g, ""); if (w.length > 12) return { bad: "long" };
  return { n: BigInt(w + small || "0"), d: small.length, dec, sep, sign, front: !!front, gap: sign && (front ? /\s\S*$/.test(s.slice(0, s.search(/\d/) + 1)) : /\d[.,]?\s/.test(s)) ? "\u00a0" : "", unsure };
}
/** Three texts read together. A mark that parts small coins in one price does so in the others too. -> {list, way: how each unsure mark was read, bad: words for all of them} */
export function prices(texts, said = {}) {
  const way = {}, first = texts.map((t) => price(t)); for (const p of first) if (p?.dec) way[p.dec] = "part"; Object.assign(way, said);
  const list = texts.map((t) => price(t, way)), signs = [...new Set(list.map((p) => p?.sign).filter(Boolean).map((s) => s.toLowerCase()))];
  return { list, bad: signs.length > 1 ? "The prices have different money signs. Type all of them in the same money." : "" };
}
/** Writes numbers in the form the person used, or in the form of the browser. */
export function writer(list) {
  const l = list.filter((p) => p && !p.bad), decs = new Set(l.map((p) => p.dec || (p.sep === "." ? "," : p.sep === "," ? "." : "")).filter(Boolean)), dec = decs.size === 1 ? [...decs][0] : HERE, own = dec !== HERE, sep = own ? l.find((p) => p.sep)?.sep || (dec === "," ? "." : ",") : "";
  const small = Math.max(0, ...l.map((p) => (p.d ? Math.max(2, p.d) : 0))), who = l.find((p) => p.sign), plain = new Intl.NumberFormat(undefined, { useGrouping: false });
  const whole = (n) => (own ? String(n).replace(/\B(?=(\d{3})+$)/g, sep) : n.toLocaleString());
  /** n small coins, d digits after the mark, show: how many of these to write */
  const num = (n, d, show = d) => { const t = String(n).padStart(d + 1, "0"), w = whole(BigInt(t.slice(0, t.length - d))), z = t.slice(t.length - d).padEnd(show, "0").slice(0, show); return show ? w + dec + (own ? z : [...z].map((c) => plain.format(+c)).join("")) : w; };
  const money = (s) => (who ? (who.front ? who.sign + who.gap + s : s + who.gap + who.sign) : s);
  return { small, count: (n) => whole(BigInt(n)), each: (p) => money(num(p.n, p.d, p.d ? Math.max(2, p.d) : 0)), sum: (n) => money(num(n, small)), up: (p) => p.n * 10n ** BigInt(small - p.d) };
}

/* ---------- Counting what plan() laid out ---------- */
/** P: what plan() gives. -> {all, black, colour, unknown, little, empty}, sides or sheets of all copies. */
export function tally(P, o, sheets) {
  const t = { all: 0, black: 0, colour: 0, unknown: 0, little: 0, empty: 0 }, step = sheets && o.sides === 2 ? 2 : 1; if (!P.pages) return t;
  for (let i = 0; i < P.sides.length; i += step) {
    const s = P.sides.slice(i, i + step), ps = s.flatMap((x) => x.cells.map((c) => c.p)), col = o.grey ? [] : ps.filter((p) => p.colour), k = col.length ? "colour" : !o.grey && ps.some((p) => !p.seen) ? "unknown" : "black";
    t.all += o.copies; t[k] += o.copies; if (col.length && col.every((p) => p.little)) t.little += o.copies; if (k === "black" && !s.some((x) => x.note) && ps.every((p) => p.empty)) t.empty += o.copies;
  }
  return t;
}
/** -> {n: the sum, miss: the kind that has sides but no price}. A side not looked at yet costs at least the lower price; with one price only, nothing can be said about it. */
function worth(t, r, copies) {
  const { b, c, x } = r, u = b == null || c == null ? null : b < c ? b : c, N = BigInt;
  return { black: N(t.black) * (b ?? 0n), colour: N(t.colour) * (c ?? 0n), unknown: N(t.unknown) * (u ?? 0n), other: N(copies) * (x ?? 0n), get n() { return this.black + this.colour + this.unknown + this.other; }, miss: t.black && b == null ? "black" : t.colour && c == null ? "colour" : "" };
}

/* ---------- The part of the page ---------- */
/** set(id, value): changes a choice above. again(change): the plan with that change. Gives {box, draw(P, o, look)}, look: {done, n} pages looked at. */
export function printCost({ set, again }) {
  const was = kept(), st = { sheets: was.sheets === true, way: was.way && typeof was.way === "object" ? { ...was.way } : {} }; let now = null;
  // A side and a sheet have prices of their own. A price typed for the one is never used for the other.
  const typed = {}; for (const k of ["black", "colour", "sheetBlack", "sheetColour", "other"]) typed[k] = typeof was[k] === "string" ? was[k].slice(0, 24) : "";
  const slot = (k) => (st.sheets && k !== "other" ? "sheet" + k[0].toUpperCase() + k.slice(1) : k);
  const save = () => { const v = {}; for (const k in typed) if (typed[k].trim()) v[k] = typed[k].trim(); try { if (Object.keys(v).length || st.sheets) localStorage.setItem(KEY, JSON.stringify({ ...v, sheets: st.sheets, way: st.way })); else localStorage.removeItem(KEY); } catch { /* not remembered */ } };
  const hintId = "pc-" + uid(), hint = el("p.small.pc-hint", { id: hintId });
  const make = (k, label, more) => {
    const id = "pc-" + uid(), name = el("span", {}, label), bad = el("p.bad", { id: id + "b", hidden: true }), i = el("input", { id, type: "text", inputmode: "decimal", autocomplete: "off", maxlength: "24", dir: "auto", value: typed[slot(k)], "aria-describedby": more ? id + "b" : `${hintId} ${id}b`, oninput: () => { typed[slot(k)] = i.value; save(); show(); }, onblur: () => show() });
    return { i, name, bad, box: el("div.pc-f", {}, el("label", { for: id }, name, more && el("small", {}, more)), i, bad) };
  };
  const F = { black: make("black", "Black, one side"), colour: make("colour", "Colour, one side"), other: make("other", "Other costs for each copy", "Such as binding. This can stay empty.") }, keys = ["black", "colour", "other"];
  const tid = "pc-" + uid(), tickBox = el("input", { type: "checkbox", id: tid, checked: st.sheets, onchange: () => { st.sheets = tickBox.checked; for (const k of keys) F[k].i.value = typed[slot(k)]; save(); show(); } });
  const big = el("b"), sub = el("span"), sum = el("p.pc-sum", { role: "status", tabindex: "-1" }, big, sub), peek = el("span.pc-peek"), read = el("div"), rows = el("tbody"), foot = el("tfoot"), table = el("table.pc-t", { hidden: true }, el("caption.vh", {}, "How the sum is made"), el("thead.vh", {}, el("tr", {}, ["What", "Price of one", "Together"].map((t) => el("th", { scope: "col" }, t)))), rows, foot), says = el("div.pc-says"), tips = el("div.pc-tips");
  const box = el("details.plus.pc", {}, el("summary", {}, el("span", {}, "What will it cost?"), peek), sum, el("div.pc-two", {}, F.black.box, F.colour.box), hint, read, el("div.fld.ck", {}, el("label", { for: tid }, "The shop counts sheets, not sides"), tickBox), F.other.box, table, says, tips, el("p.small", {}, "The shop’s own count is the one that matters. Prices you type stay in this browser."));
  /** New content only when it reads otherwise: a button that is replaced while it is pressed never hears the click. */
  const put = (n, ...k) => { const f = document.createDocumentFragment(); f.append(...k.flat().filter(Boolean)); if (f.textContent !== n.textContent) n.replaceChildren(f); }, text = (n, t) => { if (n.textContent !== t) n.textContent = t; };

  function tip(words, label, id, v, old, said) {
    return el("div", {}, el("p", {}, words), button(label, () => { set(id, v); toast(said, { label: "Undo", run: () => set(id, old) }); sum.focus({ preventScroll: true }); }));
  }
  function show() {
    if (!now) return; const { P, o, look } = now, by = st.sheets, unit = by ? "sheet" : "side", { list, bad } = prices(keys.map((k) => F[k].i.value), st.way), W = writer(list);
    const m = (n, a = "") => `${W.count(n)} ${a && a + " "}${unit}${n === 1 ? "" : "s"}`, one = (n, a, b) => (n === 1 ? a : b), B = (s) => el("bdi", {}, s);
    text(F.black.name, by ? "Black, whole sheet" : "Black, one side"); text(F.colour.name, by ? "Colour, whole sheet" : "Colour, one side"); text(hint, by ? (o.sides === 2 ? "The price of one whole sheet, front and back together, in your money." : "The price of one whole sheet, in your money.") : "The price of one printed side, in your money.");
    const names = by ? ["a black sheet", "a colour sheet", "other costs"] : ["a black page", "a colour page", "other costs"], ill = names.filter((n, i) => list[i]?.bad);
    keys.forEach((k, i) => { const p = list[i], f = F[k], b = p?.bad && !(p.none && document.activeElement === f.i) ? WHY[p.bad](names[i]) : ""; text(f.bad, b); f.bad.hidden = !b; if (b) f.i.setAttribute("aria-invalid", "true"); else f.i.removeAttribute("aria-invalid"); });
    // "1.234" can be read in two ways, so the page says which one it took.
    const marks = new Map(); keys.forEach((k, i) => { const p = list[i]; if (p?.unsure && !marks.has(p.unsure)) marks.set(p.unsure, [F[k].i.value.trim(), p]); });
    const had = read.contains(document.activeElement); put(read, [...marks].map(([s, [t, p]]) => { const whole = !p.dec, d = latin(t).replace(/\D/g, ""); return el("div.pc-read", {}, el("p", {}, B(t), whole ? ` is read as ${d}, without small coins.` : ` is read as ${d.slice(0, -3)} and a part.`), button(whole ? "It has small coins" : `It is ${d}`, () => { st.way = { ...st.way, [s]: whole ? "part" : "thousand" }; save(); show(); })); })); if (had) (read.querySelector("button") || sum).focus({ preventScroll: true });
    const [pb, pc, px] = list, wrong = bad || list.some((p) => p?.bad), t = tally(P, o, by), r = wrong ? {} : { b: pb && W.up(pb), c: pc && W.up(pc), x: px && W.up(px) }, w = worth(t, r, o.copies), looking = look.done < look.n && t.unknown > 0;
    const blank = (s) => { text(big, ""); text(sub, s); sum.classList.remove("pc-on"); peek.replaceChildren(); table.hidden = true; put(says); put(tips); };
    if (!P.pages) return blank("Every page is left out, so there is nothing to print."); if (wrong) return blank(bad || `The sum comes here when ${ill.length > 1 ? "the marked prices" : "the price for " + ill[0]} can be read.`); if (!pb && !pc) return blank(!by ? "Type what the shop asks for one side. The sum comes here." : `Type what the shop asks for a whole sheet. The sum comes here.${typed.black || typed.colour ? " Your prices for one side are kept for when you take the tick away." : ""}`);
    if (w.miss && !(w.miss === "black" ? t.colour : t.black) && !t.unknown) return blank(`${w.miss === "black" ? "No page has colour" : one(t.colour, `The ${unit} has colour`, `All ${m(t.colour)} have colour`)}. Type the price for ${names[w.miss === "black" ? 0 : 1]}.`);
    const lead = looking ? "At least " : "About "; if (big.textContent !== lead + W.sum(w.n)) put(big, lead, B(W.sum(w.n))); text(sub, looking ? `Still looking at page ${W.count(Math.min(look.n, look.done + 1))} of ${W.count(look.n)}.` : w.miss ? `${m(t[w.miss], w.miss)} ${one(t[w.miss], "is", "are")} not in this sum. Type the price for ${names[w.miss === "black" ? 0 : 1]}.` : `For ${m(t.all)}, ${W.count(o.copies)} ${one(o.copies, "copy", "copies")}.`); sum.classList.add("pc-on"); put(peek, lead, B(W.sum(w.n)));
    const row = (a, p, v) => el("tr", {}, el("th", { scope: "row" }, a), el("td", {}, p && [B(W.each(p)), " each"]), el("td", {}, v != null && B(W.sum(v))));
    const rs = [t.black > 0 && pb && row(m(t.black, "black"), pb, w.black), t.colour > 0 && pc && row(m(t.colour, "colour"), pc, w.colour), t.unknown > 0 && (r.b != null && r.c != null ? row(`${m(t.unknown)} not looked at yet, at least`, r.b < r.c ? pb : pc, w.unknown) : row(`${m(t.unknown)} not looked at yet`, null, null)), px && w.other > 0n && row(`Other costs, ${W.count(o.copies)} ${one(o.copies, "copy", "copies")}`, px, w.other)].filter(Boolean);
    put(rows, rs); put(foot, rs.length > 1 && el("tr", {}, el("th", { scope: "row", colspan: "2" }, "Together"), el("td", {}, B(W.sum(w.n))))); table.hidden = !rs.length;
    const gap = r.b != null && r.c != null ? r.c - r.b : 0n, odd = !o.grey && new Set(P.sides.flatMap((s) => s.cells.map((c) => c.p)).filter((p) => p.odd)).size;
    put(says, by && o.sides === 2 && t.colour > 0 && el("p", {}, "A sheet with colour on one side is counted as a colour sheet."),
      t.little > 0 && el("p", {}, `${m(t.little)} ${one(t.little, "has", "have")} very little colour. The shop may count ${one(t.little, "it", "them")} either way.`, gap > 0n && [` As black, the sum is `, B(W.sum(gap * BigInt(t.little))), " less."]),
      t.empty > 0 && r.b !== 0n && pb && el("p", {}, `${m(t.empty)} ${one(t.empty, "is", "are")} empty and counted as black. The shop may not count ${one(t.empty, "it", "them")}.`),
      odd > 0 && el("p", {}, `${W.count(odd)} ${one(odd, "page", "pages")} could not be looked at and ${one(odd, "is", "are")} counted as colour.`));
    // Only what is true for this file, and only when every side has its price.
    const calm = !looking && !w.miss && !t.unknown, less = (ch) => { const p = again(ch), n = { ...o, ...ch }; const v = worth(tally(p, n, by), r, o.copies); return v.miss ? 0n : w.n - v.n; }, g = calm && !o.grey && t.colour > 0 && gap > 0n ? less({ grey: true }) : 0n, h = calm && +o.n === 1 ? less({ n: "2" }) : 0n;
    put(tips, g > 0n && tip(["All in black and white: ", el("b", {}, B(W.sum(g)), " less"), "."], "Print all in black and white", "grey", true, false, "All pages become black and white."), h > 0n && tip(["Two pages on a side: ", el("b", {}, B(W.sum(h)), " less"), ". Letters get smaller."], "Put two pages on a side", "n", "2", o.n, "Two pages stand on each side now."));
  }
  return { box, draw(P, o, look) { now = { P, o, look }; show(); } };
}
