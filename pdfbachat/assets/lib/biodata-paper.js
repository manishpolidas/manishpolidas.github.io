// The paper of Biodata: what is printed (view), where it stands (plan), and the PDF. The page itself is biodata.js.
// The screen, the picture and the PDF all draw the same list of items, in points, y down. A thing that is left out never gets into that list, so it can not be in the file either.
import { L, rgbOf, savePdf, toBytes, breadth, isRtl, asDrawn } from "./core.js";
import { FONT, TALL, RTL, clean, css, cut, glyph, plain, wide, paint } from "./cert.js";
import { dayWay } from "./langs.js";

const { min, max, round } = Math, n2 = (v) => +v.toFixed(2), MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
export const SIZE = { a4: [595.28, 841.89], letter: [612, 792] };
/** Parts in their order on paper. The lines: [key, word on the left, hint, many: more than one line of text]. */
export const PARTS = {
  about: ["About", [["ht", "Height", "As you say it, in cm or in feet and inches"], ["la", "Languages"], ["li", "Lives in", "The town is enough"]]],
  edu: ["Education and work", [["ed", "Education", "", 1], ["wo", "Work", "The kind of work"], ["em", "Works at", "Name of the employer. Left out of the version to pass on."]]],
  family: ["Family", [["pa", "Parents", "", 1], ["si", "Brothers and sisters", "", 1], ["fa", "About the family", "", 1]]],
  faith: ["Faith and customs", [["fc", "", "If you wish, in your own words", 1]]],
  wish: ["Wishes", [["wi", "", "If you wish, in your own words", 1]]],
  contact: ["Contact", [["wh", "Whom to ask", "A name, or who it is, such as an aunt"], ["ph", "Phone"], ["ma", "Email"], ["ad", "Address", "", 1]]],
};
/** Lines that are left out of the version to pass on, until the person says otherwise. */
export const PRIV = new Set(["dob", "bt", "bp", "em", "ph", "ma", "ad"]);
/** Other words that stand on the paper. */
export const WORDS = { dob: "Date of birth", age: "Age", on: "Age on", for: "For the family of", sign: "Signature", date: "Date" };
export const COLS = [["Blue", "#1F3F8F"], ["Green", "#1E6048"], ["Red", "#7C2138"], ["Purple", "#54307E"], ["Grey", "#3A3D45"]];
export const allowed = (d, k) => d.use === "marry" || !/^(family|faith|wish)$/.test(k);

/* ---------- Days ---------- */
/** "2000-02-29" -> [2000, 2, 29], or null when there is no such day. */
export function dayOf(s) { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || ""); if (!m) return null; const v = m.slice(1).map(Number), t = new Date(Date.UTC(2000, v[1] - 1, v[2])); t.setUTCFullYear(...[v[0], v[1] - 1, v[2]]); return t.getUTCMonth() === v[1] - 1 && t.getUTCDate() === v[2] ? v : null; }
/** Whole years on that day. Someone born on 29 February is a year older from 1 March when there is no 29th. */
export const ageOn = ([y, m, d], now) => now.getFullYear() - y - (now.getMonth() + 1 < m || (now.getMonth() + 1 === m && now.getDate() < d) ? 1 : 0);
/** Month in letters, always. Other languages come from the browser. */
export function dayText([y, m, d], loc = "en") { if (loc !== "en") try { const t = new Date(Date.UTC(2000, m - 1, d)); t.setUTCFullYear(y, m - 1, d); return new Intl.DateTimeFormat(loc + "-u-ca-gregory-nu-latn", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).format(t); } catch { /* not known here */ } return dayWay === "en-US" ? `${MON[m - 1]} ${d}, ${y}` : `${d} ${MON[m - 1]} ${y}`; }
export const digits = (s) => String(s).replace(/\p{Nd}/gu, (c) => { let z = c.codePointAt(0), n = 0; while (n < 9 && /\p{Nd}/u.test(String.fromCodePoint(z - 1))) { z--; n++; } return n; });
/** Age in years, or null when it was not told. Also from an age that was only typed. */
export function years(d, now) { if (d.born === "date") { const v = dayOf(d.dob); return v && ageOn(v, now); } const m = /\d+/.exec(digits(d.age)); return m ? +m[0] : null; }

/* ---------- What is printed ---------- */
const text = (s) => String(s ?? "").split("\n").map(clean).filter(Boolean).join("\n");
export const word = (d, k) => (d.w[k] != null ? clean(d.w[k]) : WORDS[k] ?? PARTS[k][0]);
export const isOut = (d, k) => d.ver !== "full" && (d.hide[k] ?? PRIV.has(k));
/** Every line that was filled in and belongs to this use, with its part: [{k, l, v, part}]. */
export function filled(d, now) {
  const o = []; for (const p in PARTS) {
    if (!d.on[p] || !allowed(d, p)) continue; if (p === "about") { const v = d.born === "date" && dayOf(d.dob); if (v) o.push({ k: "dob", l: word(d, "dob"), v: dayText(v, d.loc), part: p }, { k: "age", l: word(d, "age"), v: String(ageOn(v, now)), part: p }); else if (d.born !== "date" && clean(d.age)) o.push({ k: "age", l: word(d, "age"), v: clean(d.age), part: p }); }
    for (const r of d.rows[p]) if (text(r.v)) o.push({ k: r.k, l: clean(r.l), v: text(r.v), part: p });
  } return o;
}
export function view(d, now, pics = {}) {
  const rows = filled(d, now).filter((r) => !isOut(d, r.k)), today = [now.getFullYear(), now.getMonth() + 1, now.getDate()], fam = d.use === "marry" && clean(d.foot);
  return { name: clean(d.name), title: clean(d.title), top: text(d.top), topPic: pics.top, photo: isOut(d, "photo") ? null : pics.photo, parts: Object.keys(PARTS).map((p) => ({ k: p, head: word(d, p), rows: rows.filter((r) => r.part === p) })).filter((p) => p.rows.length), sign: d.use === "office" ? [word(d, "date"), word(d, "sign")] : null, foot: fam ? `${word(d, "for")} ${fam}`.trim() : "", made: d.born === "date" && rows.some((r) => r.k === "age") ? `${word(d, "on")} ${dayText(today, d.loc)}`.trim() : "" };
}
export const bare = (v) => !v.name && !v.title && !v.top && !v.topPic && !v.photo && !v.parts.length;
/** Everything the paper says, in order. */
export const said = (v) => [v.top, v.title, v.name, ...v.parts.flatMap((p) => [p.head, ...p.rows.map((r) => [r.l, r.v].filter(Boolean).join(": "))]), ...(v.sign || []), v.foot, v.made].filter(Boolean);
export const rtlOf = (d, v) => (d.dir ? d.dir === "rtl" : isRtl([v.name, ...v.parts.flatMap((p) => [p.head, ...p.rows.flatMap((r) => [r.l, r.v])])].join(" ")));

/* ---------- Where it stands ---------- */
const INK = "#16181D", SOFT = "#555962", rect = (x, y, w, h) => [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]], tint = (hex, t) => "#" + rgbOf(hex).map((v) => round((v + (1 - v) * t) * 255).toString(16).padStart(2, "0")).join("");
const tallOf = (t) => TALL.test(t), lead = (t) => (tallOf(t) ? 1.55 : 1.34), up = (t) => (tallOf(t) ? 1.04 : 0.95);
/** Text in lines no wider than w at size 1. A paragraph that starts from the right is marked so, unseen, and the browser then sets its numbers and Latin words in the right order. */
function wrap(f, t, w) {
  const o = []; for (const p of t.split("\n")) {
    const back = RTL.test((p.match(/\p{L}/u) || [""])[0]), mark = (s) => (back ? "\u2067" + s + "\u2069" : s), wd = (s) => wide(f, mark(s)), end = (s) => s && o.push({ t: mark(s), raw: s, back, w: wd(s) }); let l = "";
    for (let x of p.split(" ")) {
      if (l && wd(l + " " + x) <= w) { l += " " + x; continue; } if (!l && wd(x) <= w) { l = x; continue; }
      const free = /[\u0E00-\u0EFF\u1000-\u109F\u1780-\u17FF\u3000-\u9FFF\uAC00-\uD7A3]/.test(x); if (wd(x) <= w && !free) { end(l); l = x; continue; }
      if (l && !free) { end(l); l = ""; } else if (l) l += " "; for (const c of cut(x)) { if (l && wd(l + c) > w) { end(l.trim()); l = c; } else l += c; }
    } end(l.trim());
  } return o;
}
/** A piece of text: {h, w, put(x, y, colour, room, middle) -> items}. */
function piece(f, t, z, w) { const ls = t ? wrap(f, t, w / z) : [], k = lead(t); return { n: ls.length, line: z * k, h: ls.length * z * k, w: max(0, ...ls.map((l) => l.w)) * z, ls, put: (x, y, c, room, mid) => ls.map((l, i) => ({ ...l, f, z, ls: 0, c, w: l.w * z, x: x + (mid ? (room - l.w * z) / 2 : 0), y: y + z * (up(t) + i * k) })) }; }
/** A name is made smaller before one of its words is broken. */
function big(f, t, z, w) { const most = max(0, ...t.split(" ").map((x) => wide(f, x))), q = max(9, min(z, w / (most || 1) - 0.01)); return piece(f, t, q, w); }

function lay(v, d, s, rtl) {
  const [W, H] = SIZE[d.paper], own = (p) => /^(about|contact)$/.test(p.k), D = d.design === "two" && !(v.parts.some((p) => !own(p)) && (v.photo || v.parts.some(own))) ? "quiet" : d.design, col = COLS[d.col]?.[1] || COLS[0][1], serif = D === "frame", R = serif ? FONT.times : FONT.helv, B = serif ? FONT.timesB : FONT.helvB, Z = (serif ? 12 : 11) * s, M = D === "frame" ? 58 : D === "two" ? 40 : 52, pages = [[]], on = (p) => { while (pages.length <= p) pages.push([]); return pages[p]; };
  const side = D === "two", X = side ? 224 : M, cw = W - X - M, extra = v.foot || v.made ? 20 : 0, bottom = H - (D === "frame" ? 50 : 44) - extra, gap = (D === "quiet" ? 1.5 : 1.15) * Z;
  const flow = (x, w, y) => ({ x, w, y, p: 0, notch: 0, get now() { return this.p === 0 && this.y < this.notch ? this.w - 124 : this.w; }, need(h) { if (this.y + h > bottom && this.y > M + 1) { this.p++; this.y = M; } on(this.p); } });
  const add = (f, b, c, mid, room = f.now, dx = 0) => { b.put(0, 0).forEach((_, i) => { f.need(b.line); const it = b.put(f.x + dx, f.y - i * b.line, c, room, mid)[i]; on(f.p).push(it); f.y += b.line; }); };
  // One width for the words on the left on the whole page, so that all values stand under each other.
  const LW = max(0, ...v.parts.filter((p) => !side || !own(p)).flatMap((p) => p.rows.filter((r) => r.l).map((r) => wide(R, r.l) * Z)));
  function section(f, p, stack) {
    const h = piece(B, p.head, Z * 1.12, f.now), one = p.rows[0]; if (p.head) { f.need(h.h + Z * 2.6); add(f, h, D === "quiet" ? SOFT : col); if (D !== "quiet") { on(f.p).push({ d: rect(f.x, f.y + 1, f.now, 0.7), f: tint(col, 0.55) }); f.y += 4; } f.y += Z * 0.35; } if (!one) return;
    const words = p.rows.filter((r) => r.l), lw = stack ? 0 : min(LW + Z * 1.4, f.w * 0.36);
    for (const r of p.rows) {
      const w = f.now, l = r.l && piece(R, r.l, stack ? Z * 0.88 : Z, stack ? w : lw - Z * 0.8), b = piece(R, r.v, Z, stack || !words.length ? w : w - lw);
      if (stack || !l) { if (l) { f.need(l.h + b.line); add(f, l, SOFT); } add(f, b, INK, 0, w, stack || !words.length ? 0 : lw); }
      else { const hi = max(l.h, b.h); if (hi < Z * 9) f.need(hi); else f.need(b.line * 2); const p0 = f.p, y0 = f.y; on(p0).push(...l.put(f.x, y0, SOFT)); add(f, b, INK, 0, w, lw); if (f.p === p0) f.y = max(f.y, y0 + l.h); }
      f.y += Z * (stack ? 0.5 : 0.32);
    } f.y += gap;
  }
  const f = flow(X, cw, M), white = D === "band", ph = 130, pw = 104, colr = white ? "#FFFFFF" : INK, mid = D === "frame", tw = white && v.photo ? cw - pw - 20 : cw;
  // The head: words on top, a title, the name, the photo.
  if (white) f.y = 30; const y0 = f.y; if (v.topPic) { const k = min(64 / v.topPic.h, tw / 2 / v.topPic.w), w = v.topPic.w * k; on(0).push({ pic: v.topPic, x: f.x + (tw - w) / 2, y: f.y, w, h: v.topPic.h * k }); f.y += v.topPic.h * k + 8; } const late = [];
  if (v.top) { const b = piece(R, v.top, Z * 1.05, tw); add(f, b, white ? colr : SOFT, 1, tw); f.y += Z * 0.8; } const phY = white ? y0 : f.y; if (v.photo && (D === "quiet")) f.notch = phY + ph + 10;
  const nw = white ? tw : f.now; if (v.title) { add(f, piece(R, v.title, Z * 1.1, nw), white ? colr : SOFT, mid, nw); f.y += 2; } if (v.name) { add(f, big(B, v.name, 25 * min(1.1, max(0.9, s)), nw), white || D === "quiet" ? colr : col, mid, nw); f.y += Z * 0.5; }
  if (mid) { if (v.name || v.title) { on(0).push({ d: rect(f.x + cw / 2 - 50, f.y, 100, 0.8), f: col }); f.y += Z * 1.2; } if (v.photo) { late.push({ pic: v.photo, x: X + cw - pw, y: f.y, w: pw, h: ph }); f.notch = f.y + ph + 10; } }
  else if (D === "quiet") { if (v.photo) late.push({ pic: v.photo, x: X + cw - pw, y: phY, w: pw, h: ph }); f.y += Z * 0.8; }
  else if (white) { const low = y0 + ph - f.y; if (v.photo && f.p === 0 && low > 0) for (const i of pages[0]) i.y += low / 2; const h = max(f.y + 16, v.photo ? y0 + ph + 26 : 56); if (f.p === 0) { on(0).unshift({ d: rect(0, 0, W, h), f: col }); if (v.photo) late.push({ d: rect(X + cw - pw - 3, y0 - 3, pw + 6, ph + 6), f: "#FFFFFF" }, { pic: v.photo, x: X + cw - pw, y: y0, w: pw, h: ph }); f.y = h + 24; } }
  else f.y += Z * 0.8;
  on(0).push(...late); let last = f;
  if (side) { const q = flow(28, 156, M); if (v.photo) { const k = 156 / v.photo.w; on(0).push({ pic: v.photo, x: 28, y: M, w: 156, h: v.photo.h * k }); q.y += v.photo.h * k + 18; } for (const p of v.parts) own(p) ? section(q, p, true) : section(f, p); if (q.p > f.p) last = Object.assign(f, { p: q.p, y: M }); }
  else for (const p of v.parts) section(f, p);
  if (v.sign) { last.need(Z * 3 + 34); const y = bottom - Z * 1.6, w = min(190, cw * 0.42), pg = on(last.p); [[X, v.sign[0]], [X + cw - w, v.sign[1]]].forEach(([x, t], i) => { const a = i ? w : w * 0.7; pg.push({ d: rect(x, y, a, 0.8), f: SOFT }, ...piece(R, t, Z * 0.9, a).put(x, y + 3, SOFT)); }); last.y = bottom; }
  // The foot and what stands behind, on every page.
  const fz = 8.5, n = pages.length; pages.forEach((pg, i) => {
    if (D === "frame") pg.unshift({ d: rect(26, 26, W - 52, H - 52), s: col, w: 1.1 }, { d: rect(30, 30, W - 60, H - 60), s: col, w: 0.5 }); if (white && i) pg.unshift({ d: rect(0, 0, W, 14), f: col }); if (side) pg.unshift({ d: rect(0, 0, 204, H), f: tint(col, 0.9) });
    let y = bottom + 6 + fz * 0.4; const a = piece(R, v.foot, fz, cw), b = piece(R, v.made, fz, cw); if (a.w + b.w + 20 > cw && b.n) { pg.push(...b.put(X, y - fz * 0.7, SOFT)); y += fz * 0.7; } else pg.push(...b.put(X + cw - b.w, y, SOFT)); pg.push(...a.put(X, y, SOFT));
    if (n > 1) { const t = `${i + 1} / ${n}`, w = wide(R, t) * 8; pg.push({ t, raw: t, f: R, z: 8, ls: 0, c: SOFT, w, x: (W - w) / 2, y: H - 14 }); }
  });
  if (rtl) for (const pg of pages) for (const i of pg) if (i.d) i.d = i.d.map(([c, ...p]) => [c, ...p.map((q, j) => (j % 2 ? q : W - q))]); else i.x = W - i.x - i.w;
  return { W, H, pages, n, s };
}
/** Letters as large as keep it on one page. When that does not work the person is asked: smaller letters, or more pages. */
export function plan(d, now, pics) {
  const v = view(d, now, pics), rtl = rtlOf(d, v), at = (s) => lay(v, d, s, rtl); let r; for (const s of [1.25, 1.18, 1.1, 1.05, 1, 0.95, 0.9]) if ((r = at(s)).n === 1) return { ...r, v, rtl };
  const one = at(1); if (d.fit === "small") { let best = one; for (const s of [0.86, 0.82, 0.79, 0.76]) { r = at(s); if (r.n < best.n) best = r; if (r.n === 1) break; } return { ...best, v, rtl, more: best.n > 1, tried: true, small: best.s < 0.9 }; }
  return { ...one, v, rtl, more: true, less: at(0.76).n };
}

/* ---------- On the screen, and as files ---------- */
export function draw(c, items, W, H, k) { c.width = round(W * k); c.height = round(H * k); const g = c.getContext("2d"); g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height); paint(g, items, {}, k); return c; }
const hex = (s) => [...Array(s.length).keys()].map((i) => s.charCodeAt(i).toString(16).padStart(4, "0")).join("");
/** Letters the built-in fonts have are plain text. Others are the browser's own shapes, with the same words over them unseen, so that they can be found and copied. */
export async function makePdf(p, title) {
  const P = await L.lib(), doc = await P.PDFDocument.create({ updateMetadata: false }), x = doc.context, N = (s) => P.PDFName.of(s), fonts = {}, made = new Map(), once = async (k, f) => { if (!made.has(k)) made.set(k, await f()); return made.get(k); }, col = (c) => rgbOf(c).map(n2).join(" "); let ghost; const ruler = document.createElement("canvas").getContext("2d");
  for (const items of p.pages) {
    const res = { Font: {}, XObject: {} }, o = [`q 1 0 0 -1 0 ${n2(p.H)} cm`], use = (kind, n, ref) => { res[kind][n] = ref; return "/" + n; };
    for (const i of items) {
      if (i.d) o.push(i.f ? col(i.f) + " rg" : `${col(i.s)} RG ${n2(i.w)} w`, i.d.map(([c, ...v]) => [...v.map(n2), { M: "m", L: "l", Z: "h" }[c]].join(" ")).join("\n"), i.f ? "f" : "S");
      else if (i.pic) { const ref = await once(i.pic, async () => { const im = i.pic.clear ? await doc.embedPng(await toBytes(i.pic.c)) : await doc.embedJpg(await toBytes(i.pic.c, "image/jpeg", 0.9)); await im.embed(); return im.ref; }); o.push(`q ${n2(i.w)} 0 0 ${n2(-i.h)} ${n2(i.x)} ${n2(i.y + i.h)} cm ${use("XObject", "P" + ref.objectNumber, ref)} Do Q`); }
      else if (plain(i.f, i.t)) { const f = (fonts[i.f.id] ||= await doc.embedFont(P.StandardFonts[i.f.std])); o.push(`BT ${col(i.c)} rg ${use("Font", "F_" + i.f.id, f.ref)} ${n2(i.z)} Tf 1 0 0 -1 ${n2(i.x)} ${n2(i.y)} Tm ${f.encodeText(i.t)} Tj ET`); }
      else {
        let at = 0; ruler.fontKerning = "auto"; ruler.font = css(i.f, i.t, 100); for (const t of RTL.test(i.t) ? [i.t] : i.t.split(/( )/).filter(Boolean)) {
          const g = t.trim() && glyph(i.f, t, i.t); if (g) { const k = g.k * i.z, X = i.x + at * i.z; if (g.pic) { const ref = await once(g, async () => { const im = await doc.embedPng(await toBytes(g.pic.c)); await im.embed(); return im.ref; }); o.push(`q ${n2(g.pic.w * k)} 0 0 ${n2(-g.pic.h * k)} ${n2(X + g.x * k)} ${n2(i.y + (g.y + g.pic.h) * k)} cm ${use("XObject", "P" + ref.objectNumber, ref)} Do Q`); } else if (g.ops) { const ref = await once(g, () => x.register(x.flateStream(g.ops, { Type: "XObject", Subtype: "Form", BBox: g.box, Resources: {} }))); o.push(`q ${col(i.c)} rg ${k.toFixed(5)} 0 0 ${k.toFixed(5)} ${n2(X)} ${n2(i.y)} cm ${use("XObject", "G" + g.id, ref)} Do Q`); } }
          at += ruler.measureText(t).width / 100;
        }
        ghost ||= (await import("./scan.js")).ghostFont(doc, P); const s = i.back ? asDrawn(i.raw) : i.raw; o.push(`q BT 3 Tr ${use("Font", "Ghost", ghost)} ${n2(i.z)} Tf ${n2((i.w / (breadth(s) * 0.5 * i.z)) * 100)} Tz 1 0 0 -1 ${n2(i.x)} ${n2(i.y)} Tm <${hex(s)}> Tj ET Q`);
      }
    }
    o.push("Q"); const page = doc.addPage([p.W, p.H].map(n2)); page.node.set(N("Contents"), x.register(x.flateStream(o.join("\n")))); page.node.set(N("Resources"), x.obj(res));
  }
  doc.setTitle(title); return savePdf(doc);
}
