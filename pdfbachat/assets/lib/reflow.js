// Reading view: a PDF page as one column of text, in the size the reader likes. book() works out the order, reading() is the screen, used by the PDF reader in study.js.
import { el, L, openLib, items, rows, blocks, readPage, upright } from "./core.js";
import { dialog } from "./ui.js";
import { button, ocrOpts, keepLang } from "./kit.js";
import { merged } from "./office-out.js";

/* ---------- From page to reading order ---------- */
const mid = (l) => [...l].sort((p, q) => p - q)[l.length >> 1] || 0, chars = (s) => s.replace(/\s/g, "").length;
const ROM = { i: 1, v: 5, x: 10, l: 50, c: 100 }, roman = (s) => [...s].reduce((n, c, i) => n + (ROM[c] < ROM[s[i + 1]] ? -ROM[c] : ROM[c]), 0);
const digit = (c) => { let n = c.codePointAt(0), k = 0; while (k < 9 && /\p{Nd}/u.test(String.fromCodePoint(n - 1))) { n--; k++; } return c >= "0" && c <= "9" ? +c : k; };
/** A line without its numbers, and those numbers: "Page 4 of 9" and "Page 5 of 9" are the same line. */
function lineKey(t) {
  t = t.trim().replace(/\s+/g, " "); if (/^[ivxlc]{1,7}$/.test(t)) return { k: "@", n: [roman(t)] };
  const n = []; return { k: t.replace(/\p{Nd}+/gu, (m) => { n.push([...m].reduce((a, c) => a * 10 + digit(c), 0)); return "#"; }), n };
}
/* Some makers (browsers and office programs among them) draw joined letters, above all Indian ones, as shapes and note the real text beside them. The PDF engine passes over that note, so letters would go missing: read it here and put it in place. */
const SPACE = /\s/;
function notesIn(code) {
  const out = []; let next = null;
  for (const m of code.matchAll(/\/ActualText\s*(<[0-9A-Fa-f\s]*>|\((?:\\[\s\S]|[^\\)])*\))|(?<![\w\/])(BDC|BMC)(?!\w)|\((?:\\[\s\S]|[^\\()])*\)/g)) {
    if (m[2]) { out.push(next); next = null; } else if (m[1]) {
      let b = m[1][0] === "<" ? (m[1].replace(/[^0-9A-Fa-f]/g, "").match(/../g) || []).map((x) => parseInt(x, 16)) : [...m[1].slice(1, -1).replace(/\\([0-7]{1,3}|[\s\S])/g, (_, c) => (/[0-7]/.test(c) ? String.fromCharCode(parseInt(c, 8)) : { n: "\n", r: "\r", t: "\t", b: "\b", f: "\f" }[c] ?? c))].map((c) => c.charCodeAt(0) & 255);
      if (b[0] === 0xfe && b[1] === 0xff) { let s = ""; for (let i = 2; i + 1 < b.length; i += 2) s += String.fromCharCode(b[i] * 256 + b[i + 1]); next = s; } else next = String.fromCharCode(...b);
    }
  }
  return out;
}
/** The page with those notes written into its text. code() gives the drawing orders of the page. */
async function spelled(pg, code) {
  const { OPS: O } = await L.js(), ol = await pg.getOperatorList(), marks = [], lone = [], real = new Set(); let n = 0, form = 0, open = [], all = "";
  for (let i = 0; i < ol.fnArray.length; i++) {
    const f = ol.fnArray[i], a = ol.argsArray[i];
    if (f === O.paintFormXObjectBegin || f === O.beginAnnotation) form++; else if (f === O.paintFormXObjectEnd || f === O.endAnnotation) form--;
    else if (f === O.beginMarkedContent || f === O.beginMarkedContentProps) { const m = { a: all.length, gap: false }; if (!form) marks[n++] = m; m.own = !form && f === O.beginMarkedContentProps && a[0] === "Span" && a[1] == null; open.push(m); }
    else if (f === O.endMarkedContent) { const m = open.pop(); if (m) m.b = all.length; }
    else if (f === O.showText || f === O.showSpacedText || f === O.nextLineShowText || f === O.nextLineSetSpacingShowText) for (const g of a[a.length - 1] || []) if (g?.unicode != null) { if (/^[ \u00A0\u2000-\u200A\u3000]$/.test(g.unicode)) real.add(all.length); const t = g.unicode.replace(/\s/g, ""); if (/^\p{Cf}$/u.test(t)) { if (g.width > 0 || t !== "\u00AD") lone.push({ a: all.length, b: all.length, t: t === "\u00AD" ? "-" : t }); continue; } all += t; if (!t && open.length) open[open.length - 1].gap = true; }
  }
  // The engine also drops hyphens that the file calls "soft" though they are drawn, and the signs that join or part Indian letters.
  const own = marks.some((m) => m.own); if (!own && !lone.length) return pg;
  let said = own ? await code().then(notesIn, () => []) : []; if (said.length !== marks.length) said = [];
  const t = await pg.getTextContent({ disableNormalization: true }), bare = t.items.map((x) => (x.str || "").replace(/\s/g, "")); if (bare.join("") !== all) return pg;
  const cuts = marks.map((m, i) => ({ ...m, t: said[i] })).filter((m) => m.t != null && m.b != null && all.slice(m.a, m.b) !== m.t.replace(/\s/g, "") && (m.t.trim() || m.a === m.b)); for (const m of lone) if (!cuts.some((q) => q.a < m.a && q.b > m.a)) cuts.push(m); cuts.sort((p, q) => p.a - q.a || p.b - q.b); let k = 0, at = 0;
  // Where the file writes its spaces out, a gap inside an Indian word is only a gap.
  const strict = real.size > all.length * 0.02, IND = /[\u0900-\u0DFF]/, tight = (p) => strict && !real.has(p) && IND.test((all[p - 1] || "") + (all[p] || "")), from = [];
  const list = t.items.map((x, i) => {
    from[i] = at; if (x.str && !bare[i] && tight(at)) return { ...x, str: "" };
    const from0 = at, to = (at += bare[i].length); const soft = () => cuts[k]?.gap && cuts[k].a === cuts[k].b && cuts[k].a === at; if (!bare[i] || !x.str) { if (x.str && soft()) { k++; return { ...x, str: "" }; } return x; } let s = "", p = from0, done = false;
    for (let q = 0; q <= x.str.length; q++) {
      const c = x.str[q];
      while (k < cuts.length && cuts[k].a === p && !(c == null && soft()) && (p < to || cuts[k].a === cuts[k].b) && !cuts[k].put && (c == null || !SPACE.test(c) || cuts[k].a === cuts[k].b)) { const m = cuts[k]; m.put = true; if (m.a === m.b && /^\s?$/.test(m.t)) { k++; continue; } s += m.t; if (m.a === m.b) { k++; if (m.gap && c != null && SPACE.test(c)) { done = true; break; } } else break; }
      if (done) { done = false; continue; } if (c == null) break; if (SPACE.test(c)) { if (!tight(p)) s += c; continue; }
      const m = cuts[k]; if (m?.put && p >= m.a && p < m.b) { if (++p >= m.b) k++; } else { s += c; p++; while (k < cuts.length && cuts[k].b < p) k++; }
    }
    return { ...x, str: s.normalize("NFC") };
  });
  list.forEach((x, i) => { if (!x.str?.trim() || Math.abs(x.transform[1]) > 0.01) return; let j = i + 1; while (list[j] && !list[j].str && !list[j].hasEOL) j++; const y = list[j]; if (!y?.str?.trim() || !tight(from[j]) || Math.abs(y.transform[5] - x.transform[5]) > x.height * 0.1) return; const w = y.transform[4] - x.transform[4]; if (w > 0 && w < x.width + x.height) x.width = w; });
  return new Proxy(pg, { get: (o, key) => { if (key === "getTextContent") return async () => ({ ...t, items: list }); const v = o[key]; return typeof v === "function" ? v.bind(o) : v; } });
}
/** Letters of old Hindi fonts are stored as Latin ones: only the picture of such a page can be read. */
const OLDFONT = /kruti|devlys|chanakya|shusha|walkman|4c ?gandhi|shivaji|akruti/i;
const JOINER = /^(?:and|or|to|und|oder|bis|et|ou)\b/, KEEP = /(?:^|[^\p{L}])(?:self|well|high|low|long|short|half|full|cross|one|two|three|four|five|six)$/iu;
/** Words cut at the end of a line become whole again. Indian words keep their hyphen: there it is part of the word. */
function whole(runs) {
  runs = runs.filter((r, i) => { const p = runs[i - 1]; if (!p || !/^[-\u2010\u00AD]+\s*$/.test(r.s) || !/[\p{L}\p{M}\u00AD]$/u.test(p.s)) return true; p.s += r.s; return false; });
  for (const r of runs) r.s = r.s.replace(/^(\s*)\u00AD+(?=\p{L})/u, "$1");
  for (let i = 0; i < runs.length - 1; i++) {
    const a = runs[i], b = runs[i + 1], m = a.hy ? 1 : a.s.match(/(?<=\p{L}|\p{M})[-\u2010\u00AD]+\s*$/u); if (!m || !/^\p{L}/u.test(b.s)) continue;
    const left = a.hy ? a.s : a.s.slice(0, m.index);
    if (JOINER.test(b.s) && !(m[0] || "").includes("\u00AD")) { a.s = left + "- "; } else if (a.hy || /\p{Ll}$/u.test(left)) { if (/^\p{Ll}/u.test(b.s)) a.s = left + (KEEP.test(left) ? "-" : ""); else if (!a.hy) a.s = left + "-"; } else a.s = left + "-";
    a.hy = false;
  }
  for (const r of runs) r.s = r.s.replace(/\u00AD/g, "").replace(/[qp](?:ffi){3,}/g, "√");
  return runs;
}

/** Columns, also three and more, and what runs across them: [{its, atoms}] in reading order. its: words, atoms: tables and pictures. */
function zones(its, atoms, a, b, depth = 0) {
  const all = [{ its, atoms }]; if (depth > 4 || b - a < 110) return all;
  const rs = rows(its, 0.75).map((r) => ({ y: r.y, segs: r.segs })).concat(atoms.map((t) => ({ y: t.y, segs: [{ x: t.x, x2: t.x2, text: "", atom: t }] }))).sort((p, q) => p.y - q.y); if (rs.length < 4) return all;
  // Is this strip of paper the gap between two columns? Pieces of one line are taken together first.
  const judge = (k, x, min) => {
    const L = [], R = []; let level = 0;
    for (const r of k.r) {
      const g = r.segs.filter((s) => !s.atom).sort((p, q) => p.x - q.x), l = g.filter((s) => s.x2 <= x + 1), q = g.filter((s) => s.x2 > x + 1), near = (list, n) => { const o = { ...list[0], len: list[0].text.length }; for (const s of list.slice(1)) { if ((n ? s.x - o.x2 : o.x - s.x2) > 1.7 * s.size) break; o.x = Math.min(o.x, s.x); o.x2 = Math.max(o.x2, s.x2); o.len += s.text.length; } return o; };
      if (l.length) L.push(near(l.reverse(), 0)); if (q.length) R.push(near(q, 1)); if (l.length && q.length && Math.abs(l[0].runs[0].y - q[0].runs[0].y) < 0.8) level++;
    }
    if (!L.length || !R.length) return 0;
    const lx = Math.min(...L.map((s) => s.x)), lb = Math.max(...L.map((s) => s.x2)), rx = Math.min(...R.map((s) => s.x)), rb = Math.max(...R.map((s) => s.x2)), few = Math.min(L.length, R.length); if (rx - lb < 4) return 0;
    const ok = (l, w) => mid(l.map((s) => s.len)) > (min > 2 ? 15 : 9) && mid(l.map((s) => (s.x2 - s.x) / w)) > (min > 2 ? 0.55 : 0.3);
    if (few >= min && ok(L, lb - lx) && ok(R, rb - rx)) return L.length + R.length;
    // Straight edges on both sides of the gap, as in newspapers, where wide gaps between words break the lines up.
    const straight = (l, f) => l.filter(f).length >= l.length * 0.5; if (few > 5 && straight(L, (s) => s.x2 > lb - 2.5) && straight(R, (s) => s.x < rx + 2.5) && Math.min(mid(L.map((s) => s.len)), mid(R.map((s) => s.len))) > 7) return L.length + R.length;
    // Notes in the margin: short lines that do not stand level with the lines beside them, as the cells of a table would.
    if (few > 4 && L.length + R.length > 15 && level < few * 0.5 && Math.min(mid(L.map((s) => s.len)), mid(R.map((s) => s.len))) > 6) { const t = (rb - rx) / (lb - lx), note = (m, l) => mid(m.map((s) => s.len)) < 24 && mid(m.map((s) => s.size)) <= mid(l.map((s) => s.size)) + 0.2; k.side = t > 2.2 && note(L, R) ? -1 : 0; return L.length + R.length; }
    // A large heading beside its text.
    const big = (m, l) => min > 2 && l.length > 9 && mid(l.map((s) => s.len)) > 20 && mid(m.map((s) => s.len)) > 4 && Math.min(...m.map((s) => s.size)) > mid(l.map((s) => s.size)) * 1.35; if (few && (big(L, R) || big(R, L))) return L.length + R.length;
    return 0;
  };
  let best = null; const size = mid(rs.flatMap((r) => r.segs.filter((s) => !s.atom).map((s) => s.size)));
  for (let x = a + (b - a) * 0.12; x <= b - (b - a) * 0.12; x += 2) {
    const bands = []; let cur = null, score = 0;
    for (const r of rs) {
      // The last, short line of what runs across goes with the lines before it.
      let cross = r.segs.some((s) => s.x < x - 1 && s.x2 > x + 1); const p = cur?.r[cur.r.length - 1], s = r.segs[0], q = p?.segs[0]; if (!cross && cur?.cross && r.segs.length === 1 && !s.atom && !q.atom && Math.abs(s.size - q.size) < 0.6 && (s.size > size * 1.2 ? r.y - p.y < s.size * 1.6 : p.segs.length === 1 && Math.abs(s.x - q.x) < 2 && r.y - p.y < s.size * 1.4)) cross = true;
 if (cur?.cross !== cross) bands.push((cur = { cross, r: [] })); cur.r.push(r); }
    for (const k of bands) if (!k.cross) { k.two = judge(k, x, 3); score += k.two; }
    if (score > (best?.score || 7)) best = { score, x, x2: x, bands }; else if (best && score === best.score && best.x2 === x - 2) best.x2 = x;
  }
  if (!best) return all;
  const x = (best.x + best.x2) / 2, res = []; let one = null;
  for (const k of best.bands) {
    const part = (f) => ({ its: k.r.flatMap((r) => r.segs.filter((s) => !s.atom && f(s)).flatMap((s) => s.runs)), atoms: k.r.flatMap((r) => r.segs.filter((s) => s.atom && f(s)).map((s) => s.atom)) });
    if (k.two || (!k.cross && judge(k, x, 1))) { one = null; const two = [[(s) => s.x + s.x2 < 2 * x, a, x], [(s) => s.x + s.x2 >= 2 * x, x, b]]; if (k.side < 0) two.reverse(); for (const [f, p, q] of two) { const o = part(f); if (o.its.length + o.atoms.length) res.push(...zones(o.its, o.atoms, p, q, depth + 1)); } }
    else { const o = part(() => true); if (!one) res.push((one = { its: [], atoms: [] })); one.its.push(...o.its); one.atoms.push(...o.atoms); }
  }
  return res;
}

const boxOf = (b) => (b.type === "p" || b.type === "h" ? { x: b.x, x2: b.x2, y: b.y - b.size, y2: b.y2 + b.size * 0.35 } : { x: b.x, x2: b.x2, y: b.y, y2: b.y2 });
const holds = (b, i) => { const x = i.x + i.w / 2, y = i.y - i.size * 0.3; return x > b.x - 1 && x < b.x2 + 1 && y > b.y - 1 && y < b.y2 + 1; };
/** A line that is a formula: signs, and hardly any words. Old maths fonts give their signs as odd letters. */
const FN = /\b(?:sin|cos|tan|log|exp|max|min|lim|det|arg|sup|inf|var|mod)\b|(?:q|p)?(?:ffi){3,}/gi, SIGN = /[=≤≥≈≡∈∑∏∫√∂∇∞⊂∪∩∀∃⇒→~þÞð\u0001-\u0008\u000E-\u001F\u{1D400}-\u{1D7FF}]/u, wordy = (t) => (t.replace(FN, "").match(/\p{L}[\p{L}\p{M}]{2,}/gu) || []).filter((w) => /[aeiouy]|[^\u0000-\u024F]/.test(w) && !/[þÞð]/.test(w)).join("").length;
const plain = (b) => b.runs && !b.turned && !b.runs.every((r) => r.fam === "mono" || !r.s.trim()) && !b.runs.some((r) => r.href), isMath = (b) => plain(b) && b.text.length < 200 && SIGN.test(b.text) && wordy(b.text) < chars(b.text) * 0.3 && chars(b.text) > 2;
const isBit = (b) => plain(b) && chars(b.text) < 24 && !wordy(b.text) && !/^[\p{Nd}.,\s]+$/u.test(b.text) || (plain(b) && /^\s*\S{1,3}(?:\s+\S{1,3}){0,5}\s*$/.test(b.text) && !/\p{L}{2,}/u.test(b.text) && !/^\p{Nd}{1,2}[.)]/u.test(b.text));
const isPic = (b) => b.type === "pic" || b.type === "table" || b.type === "math", span = (p, q) => Math.min(p.y2, q.y2) - Math.max(p.y, q.y);
function maths(list) {
  const o = [], near = (p, q, t) => p.z === q.z && span(boxOf(p), boxOf(q)) > t * Math.max(p.size, q.size), tiny = (b) => plain(b) && b.n < 5;
  for (let i = 0; i < list.length; i++) {
    // Bits of a fraction that lie inside a short paragraph: the lines of both only make sense as a picture.
    const knot = (p, q) => q && ((isBit(p) && tiny(q)) || (isBit(q) && tiny(p))) && near(p, q, 0.12) && (SIGN.test(p.text) || SIGN.test(q.text));
    if (!isMath(list[i]) && !knot(list[i], list[i + 1])) { o.push(list[i]); continue; }
    const g = [list[i]]; while (o.length && ((isBit(o[o.length - 1]) && near(o[o.length - 1], g[0], -0.5)) || knot(o[o.length - 1], g[0]))) g.unshift(o.pop());
    while (i + 1 < list.length && (((isMath(list[i + 1]) || isBit(list[i + 1])) && near(g[g.length - 1], list[i + 1], -0.5)) || knot(g[g.length - 1], list[i + 1]))) g.push(list[++i]);
    const bs = g.map(boxOf); o.push({ type: "math", z: g[0].z, size: Math.max(...g.map((b) => b.size)), text: g.map((b) => b.text).join(" "), x: Math.min(...bs.map((b) => b.x)), x2: Math.max(...bs.map((b) => b.x2)), y: Math.min(...bs.map((b) => b.y)) - 1, y2: Math.max(...bs.map((b) => b.y2)) + 1 });
  }
  return o;
}
/** Small raised and lowered signs take their place on the line they belong to. */
function attach(its) {
  const by = new Map(), key = (y) => Math.round(y / 12); for (const t of its) if (!t.ang && t.s.trim()) (by.get(key(t.y)) || by.set(key(t.y), []).get(key(t.y))).push(t);
  return its.map((t) => {
    if (t.ang || !t.s.trim() || t.s.trim().length > 14) return t; let host = null, far = Infinity;
    for (const k of [-1, 0, 1]) for (const o of by.get(key(t.y) + k) || []) { if (o.size < t.size * 1.2 || o.size > t.size * 2.3) continue; const up = (o.y - t.y) / o.size, g = Math.min(Math.abs(t.x - o.x - o.w), Math.abs(o.x - t.x - t.w)); if (up > -0.36 && up < 0.62 && Math.abs(up) > 0.05 && g < o.size * (/^[\p{Nd}*†‡§]{1,3}$/u.test(t.s.trim()) && t.x < o.x ? 1.6 : 0.4) && g < far) { far = g; host = o; } }
    return host ? { ...t, y: host.y + host.size * (t.y < host.y ? -0.17 : 0.1) } : t;
  });
}
/** A large first letter that stands beside two or three lines belongs to the first of them. */
function dropCap(its, body) {
  for (const c of its.filter((t) => !t.ang && t.size > body * 1.8 && /^["“‘]?\p{Lu}$/u.test(t.s.trim()))) {
    const t = its.filter((t) => t !== c && !t.ang && t.s.trim() && t.size < c.size * 0.6 && t.x > c.x + c.w - 3 && t.x < c.x + c.w + body * 1.5 && t.y > c.y - c.size * 0.85 && t.y < c.y + 2).sort((p, q) => p.y - q.y || p.x - q.x)[0];
    if (t && c.y - t.y > body * 0.6 && /^\p{L}/u.test(t.s)) its = its.filter((q) => q !== c).map((q) => (q === t ? { ...q, s: c.s.trim() + q.s } : q));
  }
  return its;
}
/** In narrow columns with straight edges the gaps between words grow. Such a line is still one line and not a row of a table. */
function closeGaps(its) {
  const rs = rows(its); if (rs.length < 4) return 0; const L0 = mid(rs.map((r) => r.segs[0].x)), ends = rs.map((r) => Math.round(r.segs[r.segs.length - 1].x2)), R0 = Math.max(...ends.filter((e) => ends.filter((f) => Math.abs(f - e) < 2).length > 2), -1); if (R0 < 0) return 0;
  const edge = (r) => Math.abs(r.segs[r.segs.length - 1].x2 - R0) < 2.5 && r.segs[0].x > L0 - r.size && r.segs[0].x < L0 + r.size * 2.5, prose = (r) => r && r.segs.length === 1 && r.segs[0].x2 - r.segs[0].x > (R0 - L0) * 0.5;
  let more = true; const ok = new Set(); while (more) { more = false; rs.forEach((r, k) => { if (ok.has(r) || r.segs.length < 2 || !edge(r)) return; const g = r.segs.slice(1).map((s, n) => s.x - r.segs[n].x2); if (Math.max(...g) - Math.min(...g) > r.size * 0.35) return; if ([rs[k - 1], rs[k + 1]].some((q) => q && (prose(q) || ok.has(q)) && Math.abs(q.y - r.y) < r.size * 1.8 && Math.abs(q.size - r.size) < 0.6)) { ok.add(r); more = true; } }); }
  for (const r of ok) r.segs.forEach((s, n) => { const q = r.segs[n + 1]; if (!q) return; const last = s.runs[s.runs.length - 1], t = its.find((i) => i.y === last.y && i.x === last.x && i.w === last.w); if (t) t.w = q.x - t.x - r.size * 0.4; });
  return ok.size;
}
const NUMBERED = /^(?:[IVX]+\.|[A-Z]\.|\p{Nd}+(?:\.\p{Nd}+)*\.?)\s+\p{Lu}/u, styled = (r) => r.bold || r.italic || !r.s.trim();
/** Numbered headings that are only slanted or in capitals, and headings or notes that ran into the next line. */
function headings(list) {
  return list.flatMap((b) => {
    if (b.type !== "p" || b.turned || b.toc) return [b]; const y = b.runs[0]?.y, k = b.runs.findIndex((r) => r.s.trim() && Math.abs(r.y - y) > b.size * 0.8), all = b.runs, text = (l) => l.map((r) => r.s).join("").trim(), like = (l) => { const t = text(l); return NUMBERED.test(t) && t.length < 90 && !/[.,;:]$/.test(t) && (l.every(styled) || !/\p{Ll}/u.test(t.replace(/^\S+/, ""))); };
    if (k < 0) return like(all) ? [{ ...b, type: "h", head: 3, bullet: false }] : [b];
    if (like(all.slice(0, k)) && !all.slice(k).every(styled) && all[k].s.trim() && !(styled(all[k]) && all[k].s.trim())) return [{ ...b, type: "h", head: 3, bullet: false, runs: all.slice(0, k), text: text(all.slice(0, k)), y2: y, n: 1 }, { ...b, bullet: false, mark: null, runs: all.slice(k), text: text(all.slice(k)), y: all[k].y, n: Math.max(1, b.n - 1) }];
    return [b];
  });
}
/** A bold line in the middle of a sentence is no heading. */
const soften = (list, body) => { list.forEach((b, i) => { if (b.type !== "h" || b.head !== 3 || b.size > body * 1.12 || NUMBERED.test(b.text)) return; const p = list[i - 1], q = list[i + 1], by = (a, c) => a?.runs && c?.runs && a.z === c.z && c.y > a.y2 && c.y - a.y2 < body * 1.5 && !ENDS.test(a.text) && /^["'“‘(]?\p{Ll}/u.test(c.text); if (by(b, q) || by(p, b)) { b.type = "p"; b.head = 0; b.soft = true; } }); return list; };
const NOTE = /^(?:[*†‡§¶]|\(?[\p{Nd}¹²³⁴-⁹]{1,3}[.)]?(?=\D)|\(?[a-z][.)]\s)/u, ENDS = /[.?!:;।॥۔…]["'”’)\]]*\s*$/;
/** Two notes that ran together, cut where a raised number starts a line. */
const parted = (b) => { const o = []; b.runs.forEach((r, i) => { const p = b.runs[i - 1]; if (!p || (r.sup && r.x < b.x + b.size * 1.5 && p.x > r.x && /^\s*[\p{Nd}*†‡§¶]/u.test(r.s))) o.push([]); o[o.length - 1].push(r); }); return o.length < 2 ? [b] : o.map((l) => ({ ...b, runs: l, text: l.map((r) => r.s).join("").trim() })); };
/** Notes at the foot of a column go to the end of the page, and a paragraph cut by a column goes on. */
function mend(list, body, hs) {
  const cols = []; let p = null; for (const b of list) { if (!p || b.z !== p.z || b.turned || b.y < p.y2 - body) cols.push([]); cols[cols.length - 1].push(b); p = b; }
  const main = [], notes = [];
  for (const c of cols) {
    let k = c.length; while (k > 0 && c[k - 1].runs && !c[k - 1].turned && c[k - 1].size < body * 0.94 && !c[k - 1].head) k--;
    while (k < c.length && !(NOTE.test(c[k].text) && c[k].y > c[0].y + body * 3) && !hs.some((l) => l.p < c[k].y - c[k].size * 0.5 && l.p > c[k].y - c[k].size * 3 && l.a < c[k].x + 12 && l.a > c[k].x - 12 && l.b - l.a > 25)) k++;
    if (k && k < c.length && !isPic(c[k - 1]) && c[c.length - 1].y2 - c[k].y < (c[c.length - 1].y2 - c[0].y) * 0.45) { main.push(...c.slice(0, k)); notes.push(...c.slice(k).flatMap(parted).map((b) => ({ ...b, note: true }))); } else main.push(...c);
  }
  const flat = (b) => b?.type === "p" && !b.toc && !b.turned && !b.note, o = [];
  for (let i = 0; i < main.length; i++) {
    const a = main[i], up = o[o.length - 1];
    if (a.type === "h" && up?.type === "h" && a.head === up.head && a.z === up.z && a.align === "center" && up.align === "center" && Math.abs(a.size - up.size) < 0.6 && a.y - up.y2 > 0 && a.y - up.y2 < a.size * 1.6) { up.runs[up.runs.length - 1].s += " "; up.runs.push(...a.runs); up.text += " " + a.text; up.y2 = a.y2; continue; }
    o.push(a); if (!flat(a) || ENDS.test(a.text) || a.align === "center") continue;
    let j = i + 1; while (j < main.length && (isPic(main[j]) || (main[j].runs && !main[j].head && main[j].size < a.size - 0.4))) j++;
    const b = main[j]; if (!flat(b) || b.bullet || b.align === "center" || Math.abs(b.size - a.size) > 0.6 || !(b.y < a.y2 || b.z !== a.z || (j > i + 1 && main.slice(i + 1, j).every(isPic)) || (b.y - a.y2 < a.size * 1.5 && (a.soft || b.soft || a.align === "right" || /[\p{L}\p{M}][-\u2010\u00AD]+\s*$/u.test(a.text))))) continue;
    if (!(/^["'“‘(\u00AD]?\p{Ll}/u.test(b.text) || (/^\p{Lo}/u.test(b.text) && /[\p{L}\p{M},]$/u.test(a.text) && a.n > 1))) continue;
    const l = a.runs[a.runs.length - 1]; if (!/\s$/.test(l.s)) l.s += " "; b.runs[0].s = b.runs[0].s.trimStart(); a.runs.push(...b.runs); a.text += " " + b.text; a.y2 = b.y2; a.z = b.z; a.n += b.n; a.soft = b.soft; main.splice(j, 1); i--; o.pop();
  }
  return o.concat(notes);
}
const flip = (its, d, w) => [its.map((i) => (i.ang ? i : { ...i, x: w - i.x - i.w })), { ...d, h: d.h.map((l) => ({ ...l, a: w - l.b, b: w - l.a })), v: d.v.map((l) => ({ ...l, p: w - l.p })), shapes: d.shapes.map((s) => ({ ...s, x: w - s.x2, x2: w - s.x })), pics: d.pics.map((s) => ({ ...s, x: w - s.x2, x2: w - s.x })) }];

/** Pages of an open file in reading order. page(i, ocr) -> {list: blocks, gone: words of running heads left out, its: all words, pg, h, needs: a scan} */
export function book(d, bytes) {
  let lib; const code = async (i) => {
    lib ||= openLib(bytes || (await d.getData())); const P = await L.lib(), doc = await lib, c = doc.getPage(i).node.Contents(), l = c instanceof P.PDFArray ? c.asArray().map((r) => doc.context.lookup(r)) : [c];
    return l.map((q) => { const b = P.decodePDFRawStream(q).decode(); let s = ""; for (let k = 0; k < b.length; k += 8192) s += String.fromCharCode(...b.subarray(k, k + 8192)); return s; }).join("\n");
  };
  const ends = [], banners = {};
  /** Lines at the top and the foot of a page, for finding those that repeat. */
  const edges = (i) => (ends[i] ||= (async () => {
    const pg = await upright(await d.getPage(i + 1)), { items: its, h } = await items(pg), rs = rows(its), o = [];
    rs.forEach((r, k) => {
      const top = k < 4 && r.y < h * 0.15, foot = k > rs.length - 5 && r.y > h * 0.85; if ((!top && !foot) || r.segs.length > 3) return;
      const far = top ? !rs[k + 1] || rs.slice(k, 5).some((q, n, l) => l[n + 1] && l[n + 1].y - q.y > 1.6 * q.size) : !rs[k - 1] || rs.slice(Math.max(0, rs.length - 5), k + 1).some((q, n, l) => n && q.y - l[n - 1].y > 1.6 * q.size);
      for (const s of r.segs) o.push({ x: s.x, x2: s.x2, y: r.y, far, ...lineKey(s.text) });
    });
    for (const t of its) if (t.ang && t.s.trim()) o.push({ x: t.x, x2: t.x, y: t.y, ang: t.ang, far: true, k: t.s, n: [] });
    return o;
  })().catch(() => []));
  /** Only what stands in the same place on at least three pages close by, with the same words and page numbers that count on. */
  async function running(i) {
    const mine = await edges(i), by = []; if (d.numPages < 3 || !mine.length) return [];
    for (let j = Math.max(0, i - 4); j <= Math.min(d.numPages - 1, i + 4); j++) if (j !== i) by.push([j - i, await edges(j)]);
    return mine.filter((m) => { let step = false; const n = by.filter(([k, l]) => l.some((o) => { if (o.k !== m.k || o.ang !== m.ang || Math.abs(o.y - m.y) > 4 || !(Math.abs(o.x - m.x) < 4 || Math.abs(o.x2 - m.x2) < 4 || Math.abs(o.x + o.x2 - m.x - m.x2) < 8)) return false; const up = o.n.some((v, q) => v !== m.n[q] && v - m.n[q] === k); if (!o.n.every((v, q) => v === m.n[q] || v - m.n[q] === k)) return false; step ||= up; return true; })).length; return n >= 2 && (m.far || step) && (step || !/^[#@]$/.test(m.k)); });
  }
  async function page(i, ocr) {
    let raw = await d.getPage(i + 1); try { raw = await spelled(raw, () => code(i)); } catch (e) { console.warn(e); } let r = await readPage(raw, ocr ? { ocr: "auto", ...ocr } : { ocr: "off" }), old = false;
    if (!r.scanned) { const has = Object.keys((await raw.getTextContent()).styles); try { old = has.some((n) => raw.commonObjs.has(n) && OLDFONT.test(raw.commonObjs.get(n).name || "")); } catch {} if (old && ocr) r = await readPage(raw, { ...ocr, ocr: "always" }); }
    const { page: pg, w, h } = r, out = { pg, w, h, its: r.items, gone: [], list: [], scanned: r.scanned, needs: false };
    if (r.needs || (old && !r.scanned)) { out.needs = true; out.old = old; out.list = [{ type: "pic", x: 0, y: 0, x2: w, y2: h, page: true }]; raw.cleanup(); return out; }
    let its = r.items, draw = r.draw; const run = r.scanned ? [] : await running(i);
    if (run.length) { const gone = (t) => run.some((m) => (m.ang ? t.ang === m.ang && t.s === m.k && Math.abs(t.y - m.y) < 3 && Math.abs(t.x - m.x) < 3 : !t.ang && Math.abs(t.y - m.y) < 3 && t.x > m.x - 2 && t.x + t.w < m.x2 + 2)); out.gone = its.filter(gone); its = its.filter((t) => !gone(t)); }
    // Arabic and Urdu run from right to left: read the page as in a mirror, and turn the places back at the end.
    const text = its.map((t) => t.s).join(""), rtl = (text.match(/[\u0590-\u08FF\uFB1D-\uFEFC]/g) || []).length > chars(text) * 0.4; if (rtl) [its, draw] = flip(its, draw, w);
    its = attach(its);
    const sizes = {}; for (const t of its) if (t.s.trim()) sizes[t.size.toFixed(1)] = (sizes[t.size.toFixed(1)] || 0) + t.s.length;
    const body = +(Object.entries(sizes).sort((p, q) => q[1] - p[1])[0]?.[0] || 11);
    its = dropCap(its, body);
    // Words that lie unseen under a scan come in uneven sizes: those near the usual size take it.
    const under = draw.ink.length && draw.ink.filter((k) => k.hidden).length > draw.ink.length * 0.6 || draw.pics.reduce((n, p) => n + (p.x2 - p.x) * (p.y2 - p.y), 0) > w * h * 0.7; if (under) its = its.map((t) => (t.size > body * 0.62 && t.size < body * 1.45 ? { ...t, size: body, bold: false } : { ...t, bold: false }));
    let list = (await blocks(pg, { its, draw, pics: true })).blocks;
    const atoms = list.filter((b) => b.type === "pic" || b.ruled != null), rest = its.filter((t) => !t.ang && t.s.trim() && !atoms.some((q) => holds(q, t))), zs = zones(rest, atoms, 0, w);
    if (zs.length > 1) {
      // Each column on its own. One far word in the usual size tells blocks() what is a heading here.
      const mark = { s: "x".repeat(9999), x: -1e6, y: -1e6, w: 1, size: body, ang: 1 }, side = list.filter((b) => b.turned), l = [];
      const rect = zs.map((z) => { const b = [...z.its.map((t) => ({ x: t.x, x2: t.x + t.w, y: t.y - t.size, y2: t.y + t.size * 0.3 })), ...z.atoms]; return { x: Math.min(...b.map((q) => q.x)), x2: Math.max(...b.map((q) => q.x2)), y: Math.min(...b.map((q) => q.y)), y2: Math.max(...b.map((q) => q.y2)) }; });
      const home = (x, y) => { const k = atoms.findIndex((q) => x > q.x - 2 && x < q.x2 + 2 && y > q.y - 2 && y < q.y2 + 2); if (k >= 0) return zs.findIndex((z) => z.atoms.includes(atoms[k])); let best = 0, far = Infinity; rect.forEach((q, n) => { const f = Math.max(q.x - x, x - q.x2, 0) * 3 + Math.max(q.y - y, y - q.y2, 0); if (f < far) { far = f; best = n; } }); return best; };
      const at = { h: draw.h.map((s) => home((s.a + s.b) / 2, s.p)), v: draw.v.map((s) => home(s.p, (s.a + s.b) / 2)), shapes: draw.shapes.map((s) => home((s.x + s.x2) / 2, (s.y + s.y2) / 2)), pics: draw.pics.map((s) => home((s.x + s.x2) / 2, (s.y + s.y2) / 2)) };
      for (let n = 0; n < zs.length; n++) {
        const z = zs[n], dz = { ...draw }; z.its = z.its.map((t) => ({ ...t })); closeGaps(z.its); for (const k in at) dz[k] = draw[k].filter((_, m) => at[k][m] === n);
        l.push(...(await blocks(pg, { its: [...z.its, ...its.filter((t) => !t.ang && z.atoms.some((q) => holds(q, t))), mark], draw: dz, pics: true })).blocks.filter((b) => !b.turned).map((b) => ({ ...b, z: n })));
      }
      list = l.concat(side);
    }
    else { const l = its.map((t) => ({ ...t })); if (closeGaps(l)) list = (await blocks(pg, { its: l, draw, pics: true })).blocks; }
    // The same banner on page after page is shown the first two times only.
    const far = (b) => b.type === "pic" && !b.words && (b.y2 < h * 0.16 || b.y > h * 0.84), box = (b) => [b.x, b.y, b.x2, b.y2].map((v) => Math.round(v / 3)).join(); const seen = [...new Set(list.filter(far).map(box))].filter((k) => { const l = (banners[k] ||= new Set()); l.add(i); return l.size > 2; });
    list = list.filter((b) => b.type !== "pic" || !list.some((q) => q !== b && isPic(q) && b.x > q.x - 2 && b.x2 < q.x2 + 2 && b.y > q.y - 2 && b.y2 < q.y2 + 2 && (q.type === "table" || (q.x2 - q.x) * (q.y2 - q.y) > (b.x2 - b.x) * (b.y2 - b.y))));
    if (seen.length) list = list.filter((b) => !(far(b) && seen.includes(box(b))));
    // The picture of a table without lines takes in the whole of each row.
    for (const b of list) if (b.type === "table" && b.ruled == null && !b.col) for (const t of b.z == null ? rest : zs[b.z].its) if (t.y > b.y && t.y < b.y2) { b.x = Math.min(b.x, t.x); b.x2 = Math.max(b.x2, t.x + t.w); }
    // A table that only holds columns of prose, or one box of words, is read cell by cell.
    list = list.flatMap((b) => { if (b.type !== "table") return [b]; const c = b.cells.flat().filter((q) => q?.text); if (c.length > 2 && c.reduce((n, q) => n + q.text.length, 0) < c.length * 150) return [b]; return c.map((q) => ({ type: "p", runs: q.runs, text: q.text, size: q.runs[0].size, x: q.x, x2: q.x2, y: q.runs[0].y, y2: q.runs[q.runs.length - 1].y, n: 2, z: b.z, cell: true })); });
    // Nothing may go missing: words that ended up in no paragraph and no picture come last.
    const key = (t) => Math.round(t.x) + "|" + Math.round(t.y), held = new Set(list.flatMap((b) => (b.runs || []).map(key))), left = its.filter((t) => !t.ang && t.s.trim() && !held.has(key(t)) && !list.some((b) => isPic(b) && holds(b, t)));
    for (const q of rows(left)) list.push({ type: "p", runs: q.segs.flatMap((s, k) => (k ? [{ ...s.runs[0], s: "\t" }] : []).concat(s.runs)), text: q.segs.map((s) => s.text).join(" "), size: q.size, x: q.segs[0].x, x2: q.segs[q.segs.length - 1].x2, y: q.y, y2: q.y, n: 1, z: -1, align: "left", toc: true, left: true });
    list = mend(soften(maths(headings(list)), body), body, draw.h);
    if (rtl) for (const b of list) [b.x, b.x2] = [w - b.x2, w - b.x];
    for (const b of list) if (b.runs) b.runs = merged(whole(b.runs));
    out.body = body; out.list = list; raw.cleanup(); return out;
  }
  return { page };
}

/* ---------- The screen ---------- */
const FIRST = 18, STEPS = [14, 16, 18, 20, 22, 25, 28, 32, 36, 42], store = { get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch {} } };
/** One part of a page, drawn for a width in pixels. */
async function cutout(pg, b, width) {
  const pad = b.page ? 0 : 3, vp0 = pg.getViewport({ scale: 1 }), x = Math.max(0, b.x - pad), y = Math.max(0, b.y - pad), w = Math.max(4, Math.min(vp0.width, b.x2 + pad) - x), h = Math.max(4, Math.min(vp0.height, b.y2 + pad) - y), s = Math.min(width / w, Math.sqrt(9e6 / (w * h)));
  const c = document.createElement("canvas"); c.width = Math.max(1, Math.round(w * s)); c.height = Math.max(1, Math.round(h * s));
  await pg.render({ canvas: c, canvasContext: c.getContext("2d"), viewport: pg.getViewport({ scale: s, offsetX: -x * s, offsetY: -y * s }), background: "#fff", annotationMode: 1 }).promise; return c;
}
/** Words as text, never as code. */
const words = (runs) => runs.map((r) => {
  const t = r.s.replace(/\t/g, "\u2003"); let n = document.createTextNode(t); if (!t.trim()) return n; const wrap = (tag, at) => (n = el(tag, at, n));
  if (r.fam === "mono") wrap("code"); if (r.italic) wrap("em"); if (r.bold) wrap("strong"); if (r.sup) wrap("sup"); if (r.sub) wrap("sub"); if (/^(https?|mailto|tel):/i.test(r.href || "")) wrap("a", { href: r.href, target: "_blank", rel: "noopener noreferrer" }); return n;
});
const NAME = { table: "Table", math: "Formula", pic: "Picture" };
/**
 * The reading view inside the PDF reader. box: the reader; at(): [page, how far down it, 0 to 1]; go(page, part): show that place in page view; night: switches night colours; langs: the list of scan languages.
 * -> {button, more, open(document, file), on}
 */
export function reading({ box, at, go, night, langs }) {
  let d, bk, f, key = "", run = 0, size = FIRST, secs = [], place = null, last = 0, wait, busy = false, scans = null, quiet = 0, jumping = false, inert = [];
  const sc = el("div.rfscr", { tabindex: "0", role: "region", "aria-label": "Text of the file" }), said = el("span.vh", { role: "status" });
  const less = button("A−", () => grow(-1), ".ghost.small", { "aria-label": "Smaller text", title: "Smaller text" }), more = button("A+", () => grow(1), ".ghost.small", { "aria-label": "Larger text", title: "Larger text" }), nb = button("Night", () => { night(); press(); }, ".ghost.small", { "aria-pressed": "false" });
  const bar = el("div.rfbar", { role: "group", "aria-label": "Reading view" }, less, more, nb, button("Page view", () => leave(), ".ghost.small")), wrap = el("div.rf", { hidden: true }, sc, bar, said); box.append(wrap);
  const press = () => nb.setAttribute("aria-pressed", String(box.classList.contains("night")));
  const start = button("Reading view", () => enter(...at()), ".ghost.small"), carry = button("", () => { const v = store.get(key); if (v) enter(v.p, null, v.b); }, ".ghost.small", { hidden: true });
  const near = new IntersectionObserver((es) => { for (const e of es) { const s = secs[e.target.i]; if (s) s.near = e.isIntersecting; } pump(); }, { root: sc, rootMargin: "150% 0px" });
  const seen = new IntersectionObserver((es) => { for (const e of es) { e.target.near = e.isIntersecting; e.isIntersecting ? draw(e.target) : e.target.firstChild?.replaceChildren(); if (!e.isIntersecting) e.target.done = 0; } }, { root: sc, rootMargin: "100% 0px" });
  async function open(doc, file) {
    const me = ++run; leave(true); d = doc; f = file; bk = book(doc, file.bytes); key = ""; size = FIRST; secs = []; place = null; scans = null; carry.hidden = true; near.disconnect(); seen.disconnect(); sc.replaceChildren();
    try { const h = new Uint8Array(await crypto.subtle.digest("SHA-256", file.bytes)); if (me !== run) return; key = "pb-view-" + [...h.slice(0, 8)].map((b) => b.toString(16).padStart(2, "0")).join(""); } catch { return; }
    const v = store.get(key); if (v?.p > 0 && v.p <= doc.numPages) { size = STEPS.includes(v.s) ? v.s : FIRST; offer(v); }
  }
  const offer = (v) => { carry.hidden = !(v && (v.p > 1 || v.b > 0)); if (v) carry.textContent = `Carry on from page ${v.p}`; };
  const save = () => { if (!key || !place) return; const v = { p: place.i + 1, b: place.b, s: size }; store.set(key, v.p === 1 && !v.b && size === FIRST ? null : v); };
  function build() {
    if (secs.length) return;
    secs = Array.from({ length: d.numPages }, (_, i) => { const mark = el("button.rfmark", { type: "button", "aria-label": `Page ${i + 1}, open in page view`, onclick: () => leave(false, i + 1, 0) }, `Page ${i + 1}`), body = el("div.rfbody"), n = el("section.rfpage.rfwait", { "aria-label": `Page ${i + 1}` }, mark, body); n.i = i; return { i, el: n, body, near: false }; });
    sc.append(el("div", {}, el("p.small.rfnote", {}, "Order can go wrong on busy pages. Check page view.")), ...secs.map((s) => s.el)); secs.forEach((s) => near.observe(s.el));
  }
  async function enter(p, part, b) {
    if (!d) return; const me = run; build(); wrap.hidden = false; box.classList.add("rfon"); press(); font(); jumping = true;
    // On a phone the text fills the screen: what lies behind it must not take the focus.
    if (getComputedStyle(box).position === "fixed") for (let n = box; n.parentElement; n = n.parentElement) for (const q of n.parentElement.children) if (q !== n && !q.inert && !/^(SCRIPT|STYLE|DIALOG)$/.test(q.tagName) && q.id !== "toast") { q.inert = true; inert.push(q); }
    sc.focus({ preventScroll: true }); show(true); const s = secs[Math.max(0, Math.min(secs.length, p) - 1)]; sc.scrollTop = s.i ? s.el.offsetTop : 0;
    await make(s); if (me !== run || wrap.hidden) return; const l = [...s.body.children], n = b != null ? l[b] : part > 0.12 ? l.find((x) => x.y2 >= part) : null; if (n) sc.scrollTop = n.offsetTop - 12; else sc.scrollTop = s.i ? s.el.offsetTop : 0;
    jumping = false; note(); pump();
  }
  function leave(silent, p, part) {
    if (wrap.hidden) return; note(); clearTimeout(wait); save(); const s = place, n = s && secs[s.i].body.children[s.b]; wrap.hidden = true; box.classList.remove("rfon"); inert.forEach((q) => (q.inert = false)); inert = [];
    if (silent) return; offer(store.get(key)); go(p || (s ? s.i + 1 : 1), p ? part : s?.b ? n?.y || 0 : 0); start.focus({ preventScroll: true });
  }
  const font = () => { sc.style.fontSize = size + "px"; less.disabled = size <= STEPS[0]; more.disabled = size >= STEPS[STEPS.length - 1]; };
  function grow(k) { const n = STEPS[STEPS.indexOf(size) + k]; if (!n) return; note(); size = n; font(); hold(); save(); said.textContent = `Text size ${size}`; }
  /** Where the reader is: the first paragraph still in sight. */
  function note() {
    if (wrap.hidden || !secs.length) return; const y = sc.scrollTop + 14; let a = 0, z = secs.length - 1; while (a < z) { const m = (a + z + 1) >> 1; if (secs[m].el.offsetTop <= y) a = m; else z = m - 1; }
    const s = secs[a], l = s.body.children; let b = 0; while (b < l.length - 1 && l[b].offsetTop + l[b].offsetHeight <= y) b++; const n = l[b] || s.el; place = { i: a, b: s.el.offsetTop + 30 > y ? 0 : b, dy: n.offsetTop - sc.scrollTop, n };
  }
  const hold = () => { if (place?.n?.isConnected) { quiet = Date.now(); sc.scrollTop = place.n.offsetTop - place.dy; } };
  async function pump() {
    if (busy) return; busy = true; const me = run;
    try { while (me === run && !wrap.hidden) { const y = sc.scrollTop, s = secs.filter((q) => q.near && !q.job).sort((p, q) => Math.abs(p.el.offsetTop - y) - Math.abs(q.el.offsetTop - y))[0]; if (!s) break; await make(s); await new Promise((r) => setTimeout(r)); } } finally { busy = false; if (me !== run) pump(); }
  }
  const make = (s, ocr) => (s.job = (!ocr && s.job) || (async () => {
    const me = run; let kids; try { const r = await bk.page(s.i, ocr || (scans && { langs: scans })); if (me !== run) return; s.pg = r.pg; kids = r.needs ? scan(s, r, ocr) : [...(r.scanned ? [el("p.small.rfnote", {}, "Read from a picture. Check names and numbers.")] : []), ...r.list.map((b) => part(s, r, b)).filter(Boolean)]; if (!kids.length) kids = [el("p.small.rfnote", {}, "No text found on this page. Check page view.")]; } catch (e) { if (me !== run) return; console.warn(e); kids = [el("p.small.rfnote", {}, "This page could not be read. Open it in page view.")]; }
    // Pages above the reader may grow or shrink: keep the line in sight where it is.
    const above = s.el.offsetTop + s.el.offsetHeight <= sc.scrollTop + 1, h = s.el.offsetHeight; s.body.replaceChildren(...kids); s.el.classList.remove("rfwait"); if (above && !wrap.hidden) { quiet = Date.now(); sc.scrollTop += s.el.offsetHeight - h; }
    s.body.querySelectorAll(".rffig").forEach((n) => seen.observe(n));
  })());
  function part(s, r, b) {
    let n; if (b.runs) {
      const w = words(b.runs); if (!w.some((x) => x.textContent.trim())) return null;
      n = b.type === "h" ? el("h" + (b.head + 1), { dir: "auto" }, w) : el("p" + (b.note || b.turned || b.size < r.body * 0.85 ? ".rfsmall" : "") + (b.bullet ? ".rfli" : ""), { dir: "auto" }, w); if (b.bullet && b.level) n.style.marginInlineStart = Math.min(3, b.level) * 1.2 + "em"; if (b.align === "center" && b.type === "h") n.style.textAlign = "center";
    } else n = figure(s, r, b);
    n.y = Math.max(0, (b.y - (b.size || 0)) / r.h); n.y2 = b.y2 / r.h; return n;
  }
  function figure(s, r, b) {
    const w = b.x2 - b.x + 6, h = b.y2 - b.y + 6, name = NAME[b.type], text = b.type === "table" ? b.rows.map((q) => q.filter(Boolean).join(", ")).join(". ").slice(0, 600) : "", tap = b.type !== "pic" || w > 90;
    const pic = el("span.rfpic", { role: "img", "aria-label": name + (text ? ": " + text : "") + ` from page ${s.i + 1}`, style: { aspectRatio: `${w}/${h}` } }), n = tap ? el("button.rffig", { type: "button", onclick: () => enlarge(s, b, name) }, pic, el("small", {}, `${name}, tap to enlarge`)) : el("div.rffig", {}, pic);
    pic.style.width = b.type === "pic" && w > 90 ? "100%" : `min(100%, ${Math.round(w * (b.type === "math" ? 1.7 : b.type === "table" ? 2.4 : 1.6))}px)`; n.b = b; n.s = s; if (b.type === "pic") n.classList.add("rfphoto"); return n;
  }
  async function draw(n) {
    const w = n.firstChild.clientWidth * Math.min(2.5, devicePixelRatio || 1); if (!w || (n.done && n.done >= w * 0.8)) return; n.done = w; const me = run;
    try { const c = await cutout(n.s.pg, n.b, w); if (me === run && n.near) n.firstChild.replaceChildren(c); } catch (e) { console.warn(e); n.done = 0; }
  }
  async function enlarge(s, b, name) {
    const w = b.x2 - b.x, wide = Math.max(Math.min(innerWidth, 900) - 60, w * (b.type === "pic" ? 1.6 : 2.4)), hold = el("div.rfbig" + (b.type === "pic" ? "" : ".rfink"), { tabindex: "0", role: "region", "aria-label": name }); dialog(`${name} on page ${s.i + 1}`, hold);
    try { const c = await cutout(s.pg, b, wide * Math.min(2, devicePixelRatio || 1)); c.style.width = wide + "px"; c.setAttribute("role", "img"); c.setAttribute("aria-label", name); hold.replaceChildren(c); } catch { hold.textContent = "This part could not be drawn. Look at it in page view."; }
  }
  /** A page that is only a picture. */
  function scan(s, r, tried) {
    const pic = figure(s, r, r.list[0]), lang = el("select", { "aria-label": "Language of the scan", onchange: () => keepLang(lang.value) }, [...langs.options].map((o) => el("option", { value: o.value, selected: o.value === (r.old && langs.value === "eng" ? "hin+eng" : langs.value) }, o.textContent))), m = el("span.small", { role: "status" });
    const b = button("Read the words", async () => { b.disabled = lang.disabled = true; const me = run, l = lang.value; m.textContent = "Reading…"; await make(s, { langs: l, onProgress: (x) => (m.textContent = `Reading, ${Math.round(x * 100)}%`) }); if (me === run && !s.body.querySelector(".rfask")) { scans = l; for (const q of secs) if (q !== s && q.body.querySelector(".rfask")) { q.job = null; q.el.classList.add("rfwait"); } sc.focus({ preventScroll: true }); pump(); } }, "");
    return [el("div.rfask", {}, el("p", {}, tried ? "No words could be read on this page." : r.old ? "This page uses an old font whose letters cannot be read. Read its words from the picture." : "This page is a picture. Read its words first."), el("div.acts", {}, lang, b), m), pic];
  }
  const show = (v) => bar.classList.toggle("off", !v);
  sc.addEventListener("scroll", () => {
    const y = sc.scrollTop, dy = y - last; if (Date.now() - quiet > 120 && !jumping && Math.abs(dy) > 6) { if (dy < 0 || y < 40 || y + sc.clientHeight > sc.scrollHeight - 30) show(true); else if (!bar.contains(document.activeElement)) show(false); } if (Math.abs(dy) > 6) last = y;
    if (jumping) return; note(); clearTimeout(wait); wait = setTimeout(save, 400);
  }, { passive: true });
  bar.addEventListener("focusin", () => show(true));
  wrap.addEventListener("keydown", (e) => { if (e.key === "Escape") { e.preventDefault(); leave(); } else if (!e.ctrlKey && !e.metaKey && !e.altKey && e.target.tagName !== "SELECT") { if (e.key === "+" || e.key === "=") { e.preventDefault(); grow(1); } else if (e.key === "-") { e.preventDefault(); grow(-1); } } });
  let wide = 0; new ResizeObserver(() => { const w = sc.clientWidth; if (!w || w === wide) return; const was = wide; wide = w; if (was) { hold(); secs.forEach((s) => s.body.querySelectorAll(".rffig").forEach((n) => n.near && draw(n))); } }).observe(sc);
  addEventListener("pagehide", () => { if (!wrap.hidden) { note(); save(); } });
  return { button: start, more: carry, open, get on() { return !wrap.hidden; } };
}
