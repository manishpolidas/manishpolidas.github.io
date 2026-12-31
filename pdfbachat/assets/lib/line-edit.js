// Changing words in a line that is already printed: only what was typed is written anew. The words before it stay as they are in the file, the words after it
// keep their own look, width and gaps, and what stands apart, such as the next column, does not move. Used by editor.js only.
// Positions are points from the top left of the page as seen. A line from right to left is worked out as in a mirror.
import { FAM, hasRtl, isRtl } from "./core.js";
import { spans } from "./editor.js";

const g = document.createElement("canvas").getContext("2d"), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), mid = (l) => [...l].sort((a, b) => a - b)[l.length >> 1];
const wide = (s, t) => { g.font = `${t.italic ? "italic " : ""}${t.bold ? "bold " : ""}100px ${FAM[t.fam || "sans"][4]}`; return (g.measureText(s).width * t.size) / 100; };
const CJK = /[\u2E80-\u30FF\u3400-\u9FFF\uF900-\uFAFF\uFF00-\uFF60]/, keyOf = (t) => [t.fam, t.bold, t.italic, t.size, t.color, t.dy].join();
/** Fonts that look the same as the ones a PDF always has. */
const KNOWN = /arial|helvet|liberation|nimbus|arimo|tinos|cousine|times|courier/i;

/** The words of a piece of a line with their look: a word ends at a space, where the look changes, and after every Chinese or Japanese letter. */
const lookOf = (r, seg) => ({ fam: r.fam, bold: !!r.bold, italic: !!r.italic, size: Math.round(r.size * 100) / 100, color: /^#[0-9a-f]{6}$/i.test(r.color || "") && r.color !== "#808080" ? r.color : null, dy: Math.abs(r.y - seg.y) < 0.4 ? 0 : r.y - seg.y, font: r.font || "" });
function wordsOf(seg) {
  const text = seg.runs.map((r) => r.s).join(""), of = seg.runs.flatMap((r) => { const t = lookOf(r, seg), k = keyOf(t); return [...Array(r.s.length)].map((_, i) => ({ t, k, r, i })); });
  const l = []; let u = null, sp = false;
  for (let i = 0; i < text.length; i++) {
    if (/\s/.test(text[i])) { u = null; sp = true; continue; }
    if (u && u.k === of[i].k && !CJK.test(text[i]) && !CJK.test(text[i - 1])) { u.s += text[i]; u.b = i + 1; u.r2 = of[i].r; u.i2 = of[i].i; } else l.push((u = { s: text[i], sp: sp && l.length > 0, t: of[i].t, k: of[i].k, a: i, b: i + 1, r: of[i].r, i: of[i].i, r2: of[i].r, i2: of[i].i }));
    sp = false;
  }
  return { text, l };
}
/** unseen: also the words behind a picture of words, which is how this page writes what its fonts have no letters for. */
const onLine = (seg, ink, unseen) => ink.filter((k) => k.at && (unseen || !k.hidden) && Math.abs(k.y - seg.y) < seg.size * 0.55);
const lettersOf = (seg, ink, unseen) => {
  const gl = onLine(seg, ink, unseen).flatMap((k) => k.at).filter((q) => q[0].trim() && !q[3] && q[1] > seg.x - 1.5 && q[1] < seg.x2 + 1).sort((a, b) => a[1] - b[1]);
  return gl.filter((q, i) => !gl.slice(Math.max(0, i - 3), i).some((o) => o[0] === q[0] && q[1] - o[1] < Math.min(1.5, (q[2] - q[1]) / 2))); // drawn twice to look bold
};
/** Letters that stand close together, from left to right. */
const groups = (gl, size) => { const W = []; let w = null; for (const q of gl) { if (w && q[1] - w.x2 < size * 0.12) { w.x2 = Math.max(w.x2, q[2]); w.l.push(q); } else W.push((w = { x: q[1], x2: q[2], l: [q] })); } return W; };
/** A line in Arabic or Hebrew, read from the letters as they are drawn: files often keep those in pieces that make no words. Null when it does not hold the same letters as the line. */
function fromRight(seg, ink, veiled) {
  const all = seg.runs.map((r) => r.s).join(""), bag = (s) => [...s.normalize("NFKC").replace(/\s/g, "")].sort().join(""), W = groups(lettersOf(seg, ink, veiled), seg.size); if (!isRtl(all) || !W.length) return null;
  const l = W.reverse().map((w, i) => {
    const c = [...w.l].sort((a, b) => b[1] - a[1] || b[2] - a[2]).map((q) => q[0].normalize("NFKC")); let s = ""; for (let k = 0; k < c.length; k++) { let e = k; while (e < c.length && /^[0-9A-Za-z\u0660-\u0669\u06F0-\u06F9]/.test(c[e])) { e++; if (e < c.length - 1 && /^[.,:/%@_\-\u066B\u066C]$/.test(c[e]) && /^[0-9A-Za-z\u0660-\u0669\u06F0-\u06F9]/.test(c[e + 1])) e++; } if (e > k) { s += c.slice(k, e).reverse().join(""); k = e - 1; } else s += c[k]; } // numbers and Latin words run the other way
    const m = (w.x + w.x2) / 2, r = seg.runs.reduce((a, b) => (Math.max(b.x - m, m - b.x - b.w) < Math.max(a.x - m, m - a.x - a.w) ? b : a)), t = lookOf(r, seg); return { s, sp: i > 0, t, k: keyOf(t), x: w.x, x2: w.x2 };
  });
  return (veiled || bag(l.map((u) => u.s).join("")) === bag(all)) && !l.some((u, i) => i && /[A-Za-z]/.test(u.s) && /[A-Za-z]/.test(l[i - 1].s)) ? { text: l.map((u) => u.s).join(" "), l } : null;
}
const kin = (r, k) => { const a = bare(r.s), b = bare(k.s); return a.includes(b) || b.includes(a); }, bare = (s) => s.normalize("NFKC").replace(/\s/g, "");
/** The same for scripts whose letters are not drawn in the order they are written (Hindi, Tamil, Thai and so on): word by word, a word goes when most of its letters are painted over. */
const JOINS = /[\u0900-\u0DFF\u0E00-\u109F\u1780-\u17FF]/;
function fromWords(seg, ink) {
  const ks = onLine(seg, ink, true), l = [], bits = [];
  for (const r of seg.runs) {
    const k = ks.filter((k) => kin(r, k)).sort((a, b) => Math.abs(a.x - r.x) - Math.abs(b.x - r.x))[0], t = lookOf(k ? { ...r, color: k.c } : r, seg), at = spans(r);
    for (const m of r.s.matchAll(/\S+/g)) { const [a, b] = at(m.index, m.index + m[0].length).map((n) => n + r.x), x = Math.min(a, b), x2 = Math.max(a, b), in1 = (k?.at || []).filter((q) => (q[1] + q[2]) / 2 > x && (q[1] + q[2]) / 2 < x2); if (in1.filter((q) => q[3]).length * 2 <= in1.length) bits.push({ s: m[0], sp: true, t, k: keyOf(t), x, x2 }); }
  }
  const W = groups(lettersOf(seg, ink, true), seg.size), of = (u) => W.findIndex((w) => (u.x + u.x2) / 2 < w.x2 + seg.size * 0.1); // files keep one word in several pieces
  for (const u of bits.sort((a, b) => a.x - b.x)) { const p = l.at(-1); u.g = of(u); if (p && p.g === u.g) { p.s += u.s; p.x2 = u.x2; } else l.push(u); } if (l.length) l[0].sp = false; if (W.length === l.length) l.forEach((u, i) => { u.x = W[i].x; u.x2 = W[i].x2; });
  return { text: l.map((u) => u.s).join(" "), l };
}
/** A line of which something was painted over, as this page does with words it changed: read from the letters that can still be seen. */
function fromSeen(seg, ink) {
  const by = new Map(onLine(seg, ink, true).flatMap((k) => k.at.map((q) => [q, k]))), l = []; let u = null;
  for (const q of lettersOf(seg, ink, true)) {
    const k = by.get(q), fit = (r) => (r.x < q[1] + 1.5 && r.x + r.w > q[2] - 1.5 ? 0 : 1e4) + (kin(r, k) ? 0 : 1e5) + Math.abs(r.x - k.x), t = lookOf({ ...seg.runs.reduce((a, b) => (fit(b) < fit(a) ? b : a)), color: k.c }, seg), key = keyOf(t), near = u && q[1] - u.x2 < seg.size * 0.12, s = q[0].normalize("NFKC");
    if (near && u.k === key && !CJK.test(s)) { u.s += s; u.x2 = Math.max(u.x2, q[2]); } else l.push((u = { s, sp: !near && l.length > 0, t, k: key, x: q[1], x2: q[2] }));
  }
  return { text: l.map((q) => (q.sp ? " " : "") + q.s).join(""), l };
}
/** Where each word stands, from the letters as they are drawn. False when that can not be told. */
function stand({ text, l }, seg, ink) {
  const gl = lettersOf(seg, ink); if (!gl.length) return false;
  const rtl = hasRtl(text);
  if (!rtl) { // letter by letter
    const have = gl.flatMap(([c, a, b]) => { const n = [...c.normalize("NFKC").replace(/\s/g, "")]; return n.map((s, i) => [s, a + ((b - a) * i) / n.length, a + ((b - a) * (i + 1)) / n.length]); }), want = l.flatMap((u) => [...u.s.normalize("NFKC")].map((s) => [s, u]));
    if (have.length === want.length && have.every((h, i) => h[0] === want[i][0])) { for (const u of l) { u.x = Infinity; u.x2 = -Infinity; } have.forEach(([, a, b], i) => { const u = want[i][1]; u.x = Math.min(u.x, a); u.x2 = Math.max(u.x2, b); }); return true; }
  }
  // word by word: as many groups of letters as there are words
  const W = groups(gl, seg.size), V = []; for (const u of l) u.sp || !V.length ? V.push([u]) : V.at(-1).push(u); if (W.length !== V.length) return false;
  let order = V;
  if (rtl) { // the browser tells the order in which they stand
    const n = document.createElement("span"), r = document.createRange(); n.dir = isRtl(text) ? "rtl" : "ltr"; n.style.cssText = `all:initial;position:fixed;left:0;top:-999px;visibility:hidden;white-space:pre;unicode-bidi:isolate;direction:${n.dir};font:100px ${FAM[l[0].t.fam][4]}`; n.textContent = text; document.body.append(n);
    try { const at = new Map(V.map((q) => { r.setStart(n.firstChild, q[0].a); r.setEnd(n.firstChild, q.at(-1).b); return [q, r.getBoundingClientRect().left]; })); order = [...V].sort((a, b) => at.get(a) - at.get(b)); } finally { n.remove(); }
  }
  order.forEach((q, i) => { const all = q.reduce((s, u) => s + wide(u.s, u.t), 0) || 1, back = isRtl(q[0].s); let k = 0; for (const u of q) { const f = wide(u.s, u.t) / all, d = W[i].x2 - W[i].x; [u.x, u.x2] = back ? [W[i].x2 - (k + f) * d, W[i].x2 - k * d] : [W[i].x + k * d, W[i].x + (k + f) * d]; k += f; } });
  return true;
}

/** A run that goes through the wall of a table, as two. */
function cutAt(r, p, seg, ink) {
  if (r.x > p - 1.5 || r.x + r.w < p + 1.5 || hasRtl(r.s)) return [r]; const gl = lettersOf(seg, ink, true).filter((q) => q[1] > r.x - 1.5 && q[2] < r.x + r.w + 1.5 && r.s.includes(q[0].trim())), l = gl.filter((q) => q[2] < p + 1.5), len = (a) => a.reduce((n, q) => n + q[0].replace(/\s/g, "").length, 0); if (!l.length || l.length === gl.length || len(gl) !== r.s.replace(/\s/g, "").length) return [r];
  let i = 0; for (let n = len(l); i < r.s.length && n > 0; i++) if (/\S/.test(r.s[i])) n--; const x = gl[l.length][1], e = Math.max(...l.map((q) => q[2])); return [{ ...r, s: r.s.slice(0, i), w: e - r.x }, { ...r, s: r.s.slice(i), x, w: r.x + r.w - x }];
}
/** v: upright rules on the page. One piece of a row -> the pieces that can be changed on their own. It is cut where a gap is much wider than the other ones: what follows is a value or a column. */
export function pieces(seg, ink, v = []) {
  const wall = v.find((q) => !q.soft && q.p > seg.x + 1 && q.p < seg.x2 - 1 && q.a < seg.y - seg.size * 0.6 && q.b > seg.y && lettersOf(seg, ink, true).every((l) => l[1] > q.p - 1.5 || l[2] < q.p + 1.5)); // the wall of a table
  if (wall) seg = { ...seg, runs: seg.runs.flatMap((r) => cutAt(r, wall.p, seg, ink)) };
  if (wall) { const part = (l) => { const f = l.filter((r) => r.s.trim()); return f.length ? pieces({ ...seg, runs: l, x: Math.min(...f.map((r) => r.x)), x2: Math.max(...f.map((r) => r.x + r.w)), text: l.map((r) => r.s).join("") }, ink, v.filter((q) => q !== wall)) : []; }, left = (r) => r.x + r.w / 2 < wall.p; return [...part(seg.runs.filter(left)), ...part(seg.runs.filter((r) => !left(r)))]; }
  seg = { ...seg, runs: seg.runs.map((r) => (r.color ? r : { ...r, color: ink.find((k) => !k.hidden && Math.abs(k.y - r.y) < 1.2 && k.x < r.x + r.w / 2 && k.x2 > r.x + r.w / 2)?.c })) };
  const veiled = onLine(seg, ink, true).some((k) => k.at.some((q) => q[3] && q[1] > seg.x - 1.5 && q[1] < seg.x2 + 1)); if (veiled && !lettersOf(seg, ink, true).length) return [];
  const own = fromRight(seg, ink, veiled) || (veiled ? (seg.runs.some((r) => JOINS.test(r.s)) ? fromWords : fromSeen)(seg, ink) : null), w = own || wordsOf(seg), l = w.l; if (!l.length) return [];
  const rtl = isRtl(w.text), sure = !!own || stand(w, seg, ink), at = (u) => (rtl ? [-u.x2, -u.x] : [u.x, u.x2]);
  if (!sure) for (const u of l) { const q = [...spans(u.r)(u.i, u.i + 1).map((n) => n + u.r.x), ...spans(u.r2)(u.i2, u.i2 + 1).map((n) => n + u.r2.x)]; u.x = Math.min(...q); u.x2 = Math.max(...q); }
  const flow = l.every((u, i) => !i || at(u)[0] > at(l[i - 1])[1] - 1), whole = { ...seg, ...make(l, seg, rtl), text: w.text.trim(), loose: !sure || !flow };
  if (!flow || !sure) return [whole];
  const sw = wide(" ", { ...l[0].t }), gap = (i) => at(l[i])[0] - at(l[i - 1])[1], gs = l.map((u, i) => (u.sp ? gap(i) : null)).filter((n) => n != null), usual = gs.length > 3 ? mid(gs) : Math.min(...gs, sw * 1.3), far = Math.max(sw * 2.2, Math.min(usual * 1.7, sw * 3.6));
  const res = []; let from = 0; for (let i = 1; i <= l.length; i++) if (i === l.length || (l[i].sp && gap(i) > far)) { res.push(l.slice(from, i)); from = i; }
  return res.map((q) => ({ ...seg, ...make(q, seg, rtl), loose: false }));
}
function make(l, seg, rtl) {
  const at = (u) => (rtl ? [-u.x2, -u.x] : [u.x, u.x2]), sw = wide(" ", l[0].t), gs = l.map((u, i) => (i && u.sp ? at(u)[0] - at(l[i - 1])[1] : null)).filter((n) => n > 0), gap = gs.length ? (gs.length > 3 ? mid(gs) : Math.min(...gs)) : sw; let text = "", k = {};
  const units = l.map((u, i) => { const n = !i || !u.sp ? 0 : Math.max(1, Math.round((at(u)[0] - at(l[i - 1])[1]) / Math.max(gap, sw * 0.6))), a = text.length + n; text += " ".repeat(n) + u.s; const q = (k[u.k] ||= [0, 0]); q[0] += u.x2 - u.x; q[1] += wide(u.s, u.t); return { s: u.s, n, a, b: text.length, x: u.x, x2: u.x2, t: u.t, k: u.k }; });
  for (const q in k) k[q] = clamp(k[q][0] / (k[q][1] || 1), 0.6, 1.5);
  const main = [...units].sort((a, b) => b.s.length - a.s.length)[0].t;
  return { x: Math.min(...l.map((u) => u.x)), x2: Math.max(...l.map((u) => u.x2)), text, units, k, gap, sw, rtl, main, odd: [...new Set(l.map((u) => u.t.font).filter((f) => f && !KNOWN.test(f)))][0] || "" };
}

/** What the line looks like with the words `now` in it. S: a piece from pieces(). all: every word is written, also those that did not change.
    -> {bits: [{s, x, w, ...look}], from, to: the part of the old line to cover, x, x2: where the line stands now, seq: all words in order with their look} */
export function relay(S, now, all) {
  const U = S.units, was = S.text, at = (u) => (S.rtl ? [-u.x2, -u.x] : [u.x, u.x2]), open = (c) => c === undefined || /\s/.test(c), N = U.length;
  let cp = 0; while (cp < was.length && cp < now.length && was[cp] === now[cp]) cp++;
  let i = 0; while (i < N && (U[i].b < cp || (U[i].b === cp && (open(now[cp]) || (U[i + 1] && !U[i + 1].n))))) i++;
  const end = i ? U[i - 1].b : 0; let cs = 0; while (cs < was.length - end && cs < now.length - end && was[was.length - 1 - cs] === now[now.length - 1 - cs]) cs++;
  let j = N; while (j > i) { const u = U[j - 1], len = was.length - u.a; if (len < cs || (len === cs && (open(now[now.length - len - 1]) || !u.n))) j--; else break; }
  const text = now.slice(end, now.length - (j < N ? was.length - U[j].a : 0)), prev = U[i - 1], next = U[j], old = U.slice(i, j), words = [...text.matchAll(/\S+/g)].map((m) => ({ s: m[0], a: m.index, b: m.index + m[0].length }));
  const gap = (n, u) => { if (!n) return 0; if (!u || !u.n) return S.gap + (n - 1) * S.sw; const q = U.indexOf(u), g0 = at(u)[0] - at(U[q - 1])[1]; return n === u.n ? g0 : Math.max(S.gap * 0.8, g0 + (n - u.n) * S.sw); };
  let x = prev ? at(prev)[1] + gap(words[0] ? words[0].a : text.length, U[i]) : at(U[0])[0]; const fresh = [];
  words.forEach((w, q) => { if (q) x += gap(w.a - words[q - 1].b, old[q]); const m = old[Math.min(q, old.length - 1)] || prev || next, wd = wide(w.s, m.t) * S.k[m.k]; fresh.push({ s: w.s, f: x, w: wd, t: m.t, n: q ? w.a - words[q - 1].b : prev ? w.a : 0 }); x += wd; });
  if (words.length && next) x += gap(text.length - words.at(-1).b, next);
  let d = next ? x - at(next)[0] : 0; if (Math.abs(d) < 0.05) d = 0; const as = (u, dx = 0) => ({ s: u.s, f: at(u)[0] + dx, w: u.x2 - u.x, t: u.t, n: u.n }), kept = U.slice(0, i).map((u) => as(u)), rest = U.slice(j).map((u) => as(u, d));
  if (rest.length) rest[0].n = words.length ? text.length - words.at(-1).b : prev ? text.length : 0;
  const seq = [...kept, ...fresh, ...rest], bits = [...(all ? kept : []), ...fresh, ...(all || d ? rest : [])], last = seq.at(-1), f0 = seq.length ? seq[0].f : at(U[0])[0], f1 = last ? last.f + last.w : f0;
  const c0 = all ? at(U[0])[0] : old.length ? at(old[0])[0] : d ? at(next)[0] : f1, c1 = all || d ? at(U[N - 1])[1] : old.length ? at(old.at(-1))[1] : c0, back = (a, b) => (S.rtl ? [-b, -a] : [a, b]), [from, to] = back(c0, c1), [X, X2] = back(f0, f1);
  return { bits: bits.map((b) => ({ s: b.s, w: b.w, x: back(b.f, b.f + b.w)[0], n: b.n, back: S.rtl, ...b.t })), from, to, x: X, x2: X2, seq, moved: d };
}
