// Two versions as one text: reads both files into words in reading order, finds every change, and shows or saves the text with the changes marked. Used by compare.js. Look: redline.css, names start with rdl-.
import { L, el, esc, readPage, blocks, rows, tick, plural, isRtl, cjk, out, stem } from "./core.js";

/* ---------- Words ---------- */
const NOSPACE = "\\p{Script=Han}\\p{Script=Hiragana}\\p{Script=Katakana}\\u3001-\\u303F\\u30FB\\u30FC\\uFF01-\\uFF65\\p{Script=Thai}\\p{Script=Lao}\\p{Script=Khmer}\\p{Script=Myanmar}", BITS = new RegExp(`[${NOSPACE}]\\p{M}*|[^${NOSPACE}]+`, "gu"), ONE = new RegExp(`^[${NOSPACE}]`, "u");
const UNSEEN = /[\u00AD\u200B-\u200F\u202A-\u202E\u2060-\u2069\uFEFF\u0640]/g, DOTS = /^[•◦▪▫‣●○❖➢➤·∙\uE000-\uF8FF]$/u, FILL = /^(?:[._…-]{4,}|…+)$/, RAISED = "⁰¹²³⁴⁵⁶⁷⁸⁹";
const HEAD = /^[([{"“”‘’«»„¿¡]+(?=.)/u, TAIL = /(?<=.)[.,;:!?)\]}"“”’»…،؛؟।॥]+$/u, WORDY = /[\p{L}\p{N}]/u;
/** Letters and signs that look different but say the same are one here: curly and straight quotes, long and short dashes, joined letters. */
const keyOf = (o) => (s) => {
  s = s.replace(/[⁰¹²³⁴-⁹]/g, (c) => "^" + RAISED.indexOf(c)).normalize("NFKC").replace(UNSEEN, ""); if (FILL.test(s)) return "…";
  s = o.punct ? s.replace(/^[-‐-―−](?=\p{N})/u, "\u0002").replace(/(?<=\p{N}),(?=\p{N})(?!(?:\p{N}{2,3},)*\p{N}{3}(?!\p{N}))/gu, ".").replace(/(?<=\p{N})[.\/:‐-―−-](?=\p{N})/gu, (c) => (c === "." || c === "/" || c === ":" ? c : "-")).replace(/[^\p{L}\p{M}\p{N}%₹$€£^\u0002.\/:-]|[.\/:-](?!\p{N})|(?<!\p{N})[.\/:-]/gu, "") : s.replace(/[‘’‚‛`´]/g, "'").replace(/[“”„«»]/g, '"').replace(/[‐-―−]/g, "-"); return o.cs ? s.toLowerCase() : s;
};
/** A piece without spaces -> words with the signs around them apart, and one letter at a time where a script has no spaces. (1,234) stays whole: brackets round a number mean less than nothing. */
function bits(s) {
  return s.match(BITS).flatMap((w) => {
    if (ONE.test(w) || w.length < 2 || !WORDY.test(w) || /^\([^()]*\p{N}[^()]*\)$/u.test(w) || /^\[\p{L}?\]$/u.test(w)) return [w];
    const a = w.match(HEAD)?.[0] || "", r = w.slice(a.length), z = r.match(TAIL)?.[0] || "";
    return [a, r.slice(0, r.length - z.length), z].filter(Boolean);
  });
}
let ruler;
const wide = (i, s) => { ruler ||= document.createElement("canvas").getContext("2d"); ruler.font = `100px ${i.fam === "serif" ? "Times New Roman, serif" : i.fam === "mono" ? "monospace" : "Arial, sans-serif"}`; return ruler.measureText(s).width; };
/** How a word is written. Words read from a picture have no style. */
const styleOf = (r) => (r.conf != null || r.field || !r.s ? null : (r.st ||= { font: r.font || "", fam: r.fam, size: r.size, bold: !!r.bold, italic: !!r.italic, color: r.color }));
/** The words of some runs, each with its boxes on the page. */
function words(runs, p, turn) {
  // Pieces of one word that touch each other: when a table is made of them, each piece gets a space that the page does not have.
  runs = runs.map((r, n) => { const o = runs[n - 1]; return o && r.own && /^\s/.test(r.s) && !/^\s/.test(r.own) && !/\s$/.test(o.s) && Math.abs(o.y - r.y) < 1 && Math.min(Math.abs(r.x - o.x - o.w), Math.abs(o.x - r.x - r.w)) < r.size * 0.08 && !cjk(r.s) ? { ...r, s: r.s.trimStart() } : r; });
  let all = ""; const from = runs.map((r) => { const a = all.length; all += r.s; return a; }), res = [];
  const rn = (k) => { let n = 0; while (n + 1 < from.length && from[n + 1] <= k) n++; return n; };
  for (const m of all.matchAll(/\S+/g)) {
    let k = m.index, first = true;
    for (const s of bits(m[0])) {
      const e = k + s.length, a = rn(k), b = rn(e - 1), boxes = []; let raw = "";
      for (let n = a; n <= b; n++) {
        const i = runs[n], x = Math.max(0, k - from[n]), y = Math.min(i.s.length, e - from[n]), body = i.s.trim(), lead = i.s.length - i.s.trimStart().length, t = wide(i, body) || 1;
        raw += i.sup ? i.s.slice(x, y).replace(/\d/g, (c) => RAISED[c]) : i.s.slice(x, y); if (i.hy && y === i.s.length && n < b) raw += "\u00AD";
        let u = (wide(i, body.slice(0, Math.max(0, x - lead))) / t) * i.w, v = (wide(i, body.slice(0, Math.max(0, y - lead))) / t) * i.w; if (isRtl(body)) [u, v] = [i.w - v, i.w - u];
        const box = { x: i.x + u, y: i.y - i.size * 0.86, w: v - u, h: i.size * 1.1 };
        if (turn) { const q = (-turn * Math.PI) / 180, c = Math.cos(q), d = Math.sin(q), P = [[box.x, box.y], [box.x + box.w, box.y + box.h]].map(([X, Y]) => [X * c + Y * d, Y * c - X * d]); Object.assign(box, { x: Math.min(P[0][0], P[1][0]), y: Math.min(P[0][1], P[1][1]), w: Math.abs(P[0][0] - P[1][0]), h: Math.abs(P[0][1] - P[1][1]) }); }
        boxes.push(box);
      }
      const last = runs[b], nx = runs[b + 1];
      res.push({ s: raw, sp: first && res.length > 0, boxes, p, st: styleOf(runs[a]), q: runs[a].q ?? 0, eol: e === from[b] + last.s.trimEnd().length && (!nx || Math.abs(nx.y - last.y) > last.size * 0.4) });
      k = e; first = false;
    }
  }
  return res;
}

/* ---------- Lines that stand on every page ---------- */
const PAGEW = "page|pages|pg|p|seite|página|pagina|pág|page no|folha|sida|side|strona|стр|страница|पृष्ठ|पेज|पान|صفحة|صفحه|ص|第", OFW = "of|von|de|sur|di|van|av|z|из|में से|का|من|از|共";
const ONLYPAGE = new RegExp(`^[\\s\\-–—|(\\[.,:]*(?:(?:${PAGEW})\\.?)?[\\s:.\\-–—]*(\\p{Nd}{1,4})(?:[\\s页頁ページ]*(?:${OFW}|/|,)?[\\s/]*(\\p{Nd}{1,4}))?[\\s页頁ページ]*[\\s\\-–—|)\\].]*$`, "iu"), PAGED = new RegExp(`(?:^|[^\\p{L}])(?:${PAGEW})[\\s:.\\-–—]*$`, "iu"), HERE = "\u0001";
const val = (s) => +[...s].map((c) => { if (/\d/.test(c)) return c; let z = c.codePointAt(0); while (/\p{Nd}/u.test(String.fromCodePoint(z - 1)) && c.codePointAt(0) - z < 9) z--; return c.codePointAt(0) - z; }).join("");
const said = (r) => r.segs.map((g) => g.text.trim()).join("  ").trim();
const only = (t) => ONLYPAGE.test(t.replaceAll(HERE, "1"));
/** A line with the number of its page taken out, or null when no number in it can be that. off: how far the count is from the place in the file. */
function template(t, i, off, n) {
  const T = i + 1 + off; let hit = false, done = false;
  const s = t.replace(/\p{Nd}+/gu, (d, at) => { const v = val(d); if (!done && v === T && (off <= 0 && off > -30 || PAGED.test(t.slice(0, at)) || only(t))) { hit = done = true; return HERE; } if (hit && (v === n || v === n + off) && /^[\s/|]*(?:\p{L}{1,3}[\s.]*)?(?:\p{L}{1,3}\s)?$/u.test(t.slice(t.lastIndexOf(String(T)) + String(T).length, at))) return HERE; return d; });
  return hit ? s : null;
}
/** Marks heads, feet and page numbers in the lines of each page. They are compared once, not on each page: they move when the text moves. */
function running(X) {
  const n = X.length, seen = new Map(), add = (t, i, r) => { if (!seen.has(t)) seen.set(t, new Map()); seen.get(t).set(i, r); };
  X.forEach((pg, i) => { for (const r of pg.edge) { r.t = said(r); add(r.t, i, r); } });
  const tried = new Map();
  X.forEach((pg, i) => { for (const r of pg.edge) for (const m of r.t.matchAll(/\p{Nd}{1,4}(?!\p{Nd})/gu)) { const off = val(m[0]) - i - 1; if (Math.abs(off) > 3000) continue; const t = template(r.t, i, off, n); if (t) { const k = t + "\u0002" + off; if (!tried.has(k)) tried.set(k, new Map()); tried.get(k).set(i, r); } } });
  const T = new Map(), take = (t, m) => { for (const [i, r] of m) if (!r.run) { r.run = t; if (!T.has(t)) T.set(t, { t, top: r.top, p: i, at: r.y }); } };
  for (const [k, m] of [...tried].sort((a, b) => b[1].size - a[1].size)) { const t = k.split("\u0002")[0], free = [...m].filter(([, r]) => !r.run); if (free.length > 1 || (free.length && only(t) && free.every(([i, r]) => r.end && +k.split("\u0002")[1] === 0))) take(t, new Map(free)); }
  for (const [t, m] of [...seen].sort((a, b) => b[1].size - a[1].size)) { const free = [...m].filter(([, r]) => !r.run); if (free.length > (n > 5 ? 2 : 1) && WORDY.test(t) && (free.every(([, r]) => r.lone) || ((t.match(/\p{L}/gu)?.length || 0) > 11 && free.every(([, r]) => Math.abs(r.y - free[0][1].y) < 4)))) take(t, new Map(free)); }
  return T;
}
/** The same lines in a file with fewer pages, or further down on a page: heads of tables that go on do that. */
function also(X, mine, other) {
  for (const { t, top } of other.values()) if (!mine.has(t)) {
    const re = new RegExp("^" + t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replaceAll(HERE, "\\p{Nd}+") + "$", "u"), far = !t.includes(HERE) && (t.match(/\p{L}/gu)?.length || 0) > 5;
    X.forEach((pg, i) => { for (const r of far ? pg.rows : pg.edge) { r.t ||= said(r); if (!r.run && re.test(r.t)) { r.run = t; if (!mine.has(t)) mine.set(t, { t, top, p: i, at: r.y }); } } });
  }
}

/* ---------- Reading ---------- */
/** Both files -> their words: [{toks, units, dims, pg, scanned, needs}]. A unit is a paragraph, a heading or a row of a table. */
export async function readBoth(D, o, progress) {
  const total = D[0].numPages + D[1].numPages; let done = 0;
  const X = []; for (const [k, d] of D.entries()) {
    const f = { pages: [], dims: [], pg: [], scanned: [], needs: [], look: [] }; X.push(f); // look: what else is drawn on each page, for differs.js
    for (let i = 1; i <= d.numPages; i++) {
      const p = await d.getPage(i), t = `${k ? "New" : "Old"} file: reading page ${i} of ${d.numPages}`, r = await readPage(p, { ...o, onProgress: (x) => progress(((done + x) / total) * 0.8, t + " with OCR") });
      f.pg.push(r.page); f.dims.push({ w: r.w, h: r.h }); if (r.scanned) f.scanned.push(i); else if (r.needs) f.needs.push(i);
      { const d = r.draw, big = d.pics.some((p) => (p.x2 - p.x) * (p.y2 - p.y) > r.w * r.h * 0.55), un = d.ink.filter((x) => x.hidden).length; f.look.push({ n: d.pics.length + d.shapes.length + d.h.length + d.v.length, pics: d.pics.map(({ x, y, x2, y2 }) => ({ x, y, x2, y2 })), scan: !!(r.scanned || r.needs || (big && un > d.ink.length / 2)) }); }
      const its = r.items.map((x, q) => ({ ...x, q, own: x.s })), all = rows(its, 3).map((x) => ({ ...x, run: null })), n = all.length, d0 = r.draw;
      all.forEach((x, j) => { x.top = j < 3 && x.y < r.h * 0.2; x.edge = x.top || (j >= n - 3 && x.y > r.h * 0.8); x.end = j === 0 || j === n - 1; });
      // Lines at the head or foot with an empty space between them and the text.
      const gap = (j) => all[j + 1] && all[j + 1].y - all[j].y > Math.max(all[j].size, all[j + 1].size) * 2; for (let j = 0; j < 3 && j < n - 1; j++) if (gap(j)) { for (let k = 0; k <= j; k++) all[k].lone = true; break; } for (let j = n - 2; j > n - 5 && j >= 0; j--) if (gap(j)) { for (let k = j + 1; k < n; k++) all[k].lone = true; break; }
      f.pages.push({ its, rows: all, edge: all.filter((x) => x.edge), draw: { h: d0.h, v: d0.v, shapes: d0.shapes, pics: d0.pics, ink: [], w: d0.w, h_: d0.h_ } });
      p.cleanup(); progress((++done / total) * 0.8, t);
    }
  }
  const T = X.map((f) => running(f.pages)); also(X[0].pages, T[0], T[1]); also(X[1].pages, T[1], T[0]);
  done = 0; let t0 = performance.now();
  for (const [k, f] of X.entries()) {
    f.units = []; f.toks = []; const put = (u, ws) => { u.a = f.toks.length; const n = f.units.push(u) - 1; for (const w of ws) { w.u = n; f.toks.push(w); } u.b = f.toks.length; };
    for (const r of [...T[k].values()].sort((a, b) => b.top - a.top || a.p - b.p || a.at - b.at)) {
      const no = only(r.t), ws = words([{ s: r.t.replaceAll(HERE, "1"), x: 0, y: 0, w: 0, size: 0 }], r.p); let at = 0;
      const real = f.pages[r.p].rows.find((x) => x.run === r.t), bs = real ? words(real.segs.flatMap((g, n) => g.runs.map((i, q) => (n && !q ? { ...i, s: " " + i.s } : i))), r.p) : [];
      const marks = bits2(r.t); ws.forEach((w, n) => { w.boxes = bs[n]?.boxes || []; w.st = null; w.q = -1; w.still = no || marks[n]; at++; });
      if (at) put({ p: r.p, type: "run", top: r.top, hide: no, rtl: isRtl(r.t) }, ws);
    }
    for (const [i, pg] of f.pages.entries()) {
      const cut = new Set(pg.rows.filter((r) => r.run).flatMap((r) => r.its.map((x) => x.q))), its = cut.size ? pg.its.filter((x) => !cut.has(x.q)) : pg.its;
      const bs = its.some((x) => x.s.trim()) ? (await blocks(f.pg[i], { its, draw: pg.draw })).blocks : [];
      for (const b of bs) {
        if (b.type === "pic") continue;
        if (b.type !== "table") { put({ p: i, type: b.head ? "h" : "p", head: b.head, bullet: b.bullet, n: b.n, col: b.col, rtl: b.rtl || isRtl(b.text) }, words(b.runs, i, b.turned)); continue; }
        const tab = { head: b.head, rows: b.cells.map((r) => r.map((c) => (c && (c.cs || 1) < 2 && c.text) || "")) }; b.cells.forEach((r, at) => { const ws = r.flatMap((c, n) => (c ? words(c.runs, i).map((w, m) => ((w.c = n), m || (w.sp = true), w)) : [])); if (ws.length) { ws[0].sp = false; put({ p: i, type: "row", rtl: b.rtl, tab, r: at }, ws); } });
      }
      progress(0.8 + (++done / total) * 0.08, "Putting the lines in order…"); if (performance.now() - t0 > 60) { await tick(); t0 = performance.now(); }
    }
    for (const u of f.units) { // signs that a program puts there by itself
      const [a, b] = [f.toks[u.a], f.toks[u.a + 1]]; if (a && DOTS.test(a.s)) a.still = true; if (b && u.b - u.a > 1 && b.s === "." && !b.sp && /^\p{Nd}{1,3}$/u.test(a.s)) { a.is = a.s; a.s += "."; b.drop = true; }
    }
    // A paragraph that goes on in the next column or on the next page.
    f.units.forEach((u, n) => { const w = f.units[n - 1]; u.root = n; if (!w || w.type !== "p" || u.type !== "p" || u.bullet || (w.p === u.p && !(w.col && u.col)) || (w.p === u.p && w.n < 3)) return; const z = f.toks[w.b - 1]?.s || "", a = f.toks[u.a]?.s || ""; if (!/[.!?:;。！？।॥؟]["”’)]*$/u.test(z) && (/^\p{Ll}/u.test(a) || (!/^\p{Lu}/u.test(a) && w.n > 1 && /^\p{Lo}/u.test(a)))) u.root = w.root; });
    delete f.pages;
  }
  return X;
}
/** For each word of a line with page numbers taken out: is it one of them? */
const bits2 = (t) => [...t.matchAll(/\S+/g)].flatMap((m) => bits(m[0].replaceAll(HERE, "1")).map((w, n, l) => m[0].includes(HERE) && (l.length === 1 || /\p{N}/u.test(w))));

/* ---------- Comparing ---------- */
/** A word cut at the end of a line: the way it is written elsewhere in the two files decides if the hyphen belongs to it. Gives new words, or the same list. */
function mend(X, key) {
  const has = new Set(); for (const f of X) for (const t of f.toks) if (!t.s.includes("\u00AD") && !(t.eol && /[-‐]$/.test(t.s))) has.add(key(t.s));
  return X.map((f) => {
    // Where columns were taken for a table, the other half of a word is not next to it in the text, but it is in the file.
    const L0 = f.toks.map((t, i) => [t, i]).filter(([t]) => t.q >= 0 && !t.drop).sort(([a, i], [b, j]) => a.p - b.p || a.q - b.q || i - j).map((x) => x[0]), gone = new Set(), half = new Map();
    L0.forEach((t, i) => { const n = L0[i + 1]; if (!n || gone.has(t) || n.p !== t.p || !/[-‐]$|f[fi]?[il]$/.test(t.s) || t.s.length < 2 || !WORDY.test(n.s)) return; const a = t.boxes.at(-1), b = n.boxes[0], hy = /[-‐]$/.test(t.s), s = (hy ? t.s.slice(0, -1) : t.s) + n.s; if ((hy ? b.y > a.y + a.h * 0.5 || b.y < a.y - a.h : Math.abs(a.y - b.y) < 1 && Math.abs(b.x - a.x - a.w) < a.h * 0.08) && has.has(key(s)) && !(hy && has.has(key(t.s + n.s)))) { half.set(t, { s, n }); gone.add(n); } });
    const o = [], T = f.toks.filter((t) => !t.drop && !gone.has(t)).map((t) => { const h = half.get(t); return h ? { ...t, s: h.s, boxes: [...t.boxes, ...h.n.boxes], eol: h.n.eol } : t; });
    for (let i = 0; i < T.length; i++) {
      const t = T[i], n = T[i + 1];
      if (o.length && !t.sp && !t.still && t.u === o.at(-1).u && !key(t.s)) { const l = o.at(-1); o[o.length - 1] = { ...l, s: l.s + t.s, is: l.is ?? l.s }; continue; } // signs that do not count stay with their word
      if (t.s.includes("\u00AD")) { const a = t.s.replace(/\u00AD/g, ""), b = t.s.replace(/\u00AD/g, "-"); o.push({ ...t, s: has.has(key(b)) && !has.has(key(a)) ? b : a, cut: b }); continue; }
      if (t.eol && n && !n.still && n.c === t.c && (n.u === t.u || f.units[n.u].root === f.units[t.u].root) && WORDY.test(t.s)) {
        const j = t.s + n.s, hy = /[-‐]$/.test(t.s), s = hy && has.has(key(t.s.slice(0, -1) + n.s)) ? t.s.slice(0, -1) + n.s : (/[^\p{L}\p{N}]$/u.test(t.s) || /^[^\p{L}\p{N}]/u.test(n.s) || j.length > 25) && has.has(key(j)) ? j : null;
        if (s && WORDY.test(n.s)) { o.push({ ...t, s, boxes: [...t.boxes, ...n.boxes], eol: n.eol }); i++; continue; }
      }
      o.push(t);
    }
    return o;
  });
}
const GRAM = 6;
/** The same six words in a row, once in each: [[i, j]]. */
function anchors(a, b, real, from = null, to = null) {
  const count = (x, ok) => { const m = new Map(); for (let i = 0; i + GRAM <= x.length; i++) { if (!real(x[i])) continue; if (ok) { let g = true; for (let k = 0; k < GRAM; k++) if (!ok[i + k]) { g = false; break; } if (!g) continue; } const k = x.slice(i, i + GRAM).join(" "); m.set(k, m.has(k) ? -1 : i); } return m; };
  const A = count(a, from), B = count(b, to), r = []; for (const [k, i] of A) if (i >= 0) { const j = B.get(k); if (j >= 0) r.push([i, j]); } return r.sort((x, y) => x[0] - y[0]);
}
/** The longest list of them that keeps its order. */
function inOrder(l) {
  const top = [], prev = new Int32Array(l.length).fill(-1);
  l.forEach(([, j], n) => { let lo = 0, hi = top.length; while (lo < hi) { const m = (lo + hi) >> 1; if (l[top[m]][1] < j) lo = m + 1; else hi = m; } if (lo) prev[n] = top[lo - 1]; top[lo] = n; });
  const r = []; for (let n = top.length ? top[top.length - 1] : -1; n >= 0; n = prev[n]) r.push(n); return new Set(r);
}
/** a, b: words as numbers -> {A: for each old word its new one or -1, moved: [{i, j, n}], rough}. ok: is this stretch long enough to be called moved? */
async function align(a, b, ok, real, ms) {
  const D = await L.diff(), A = new Int32Array(a.length).fill(-1), B = new Int32Array(b.length).fill(-1), all = anchors(a, b, real), keep = inOrder(all), moved = [], gone = new Uint8Array(a.length), come = new Uint8Array(b.length); let rough = false;
  all.forEach(([i, j], n) => { if (keep.has(n)) for (let k = 0; k < GRAM; k++) if (A[i + k] < 0 && B[j + k] < 0) { A[i + k] = j + k; B[j + k] = i + k; } });
  const free = (i, j) => i >= 0 && j >= 0 && i < a.length && j < b.length && a[i] === b[j] && A[i] < 0 && B[j] < 0 && !gone[i] && !come[j];
  const move = (l) => { for (let [i, j] of l) { if (!free(i, j)) continue; let n = 1; while (free(i - 1, j - 1)) { i--; j--; n++; } while (free(i + n, j + n)) n++; const c = ok(i, j, n); if (!c) continue; [i, j, n] = c; for (let k = 0; k < n; k++) gone[i + k] = come[j + k] = 1; moved.push({ i, j, n }); } };
  move(all.filter((_, n) => !keep.has(n)));
  let t0 = performance.now(); const end = t0 + ms;
  for (let i = 0, j = 0; ;) { // what lies between two sure places
    let x = i, y = j; while (x < a.length && A[x] < 0) x++; y = x < a.length ? A[x] : b.length;
    const p = [], q = []; for (let k = i; k < x; k++) if (!gone[k]) p.push(k); for (let k = j; k < y; k++) if (!come[k]) q.push(k);
    if (p.length && q.length) {
      const left = Math.max(300, Math.min(6000, end - performance.now())), r = await D.diffArrays(p.map((k) => a[k]), q.map((k) => b[k]), { timeout: left });
      if (!r) rough = true; else { let u = 0, v = 0; for (const c of r) { if (c.removed) u += c.count; else if (c.added) v += c.count; else for (let k = 0; k < c.count; k++) { A[p[u]] = q[v]; B[q[v]] = p[u]; u++; v++; } } }
      if (performance.now() - t0 > 60) { await tick(); t0 = performance.now(); }
    }
    if (x >= a.length) break; i = x; j = y; while (i < a.length && A[i] === j) { i++; j++; }
  }
  // What moved among words that are not the only ones of their kind.
  const un = (M, g) => Uint8Array.from(M, (v, k) => v < 0 && !g[k]); move(anchors(a, b, real, un(A, gone), un(B, come)));
  return { A, B, moved, rough };
}
/** Clears up: a new sentence starts at its beginning, a changed sign takes its word along, single words between two long changes are part of them. */
function tidy(a, b, X, Y, m, units) {
  const { A, B } = m, link = (i, j) => { A[i] = j; B[j] = i; };
  const slide = (S, O, k, T, U) => { // S: links of the side that has more
    for (let i = 0; i < k.length; i++) {
      if (S[i] >= 0 || T[i].mv) continue; let e = i; while (e < k.length && S[e] < 0 && !T[e].mv) e++;
      const n = e - i, L0 = S[i - 1] ?? -1, R0 = e < k.length ? S[e] : O.length; if ((i && L0 < 0) || (e < k.length && R0 < 0) || R0 - L0 !== 1) { i = e; continue; }
      const val = (x) => (x >= k.length || T[x].u !== T[x - 1]?.u ? 4 : T[x].c !== T[x - 1].c ? 3 : /[.!?。！？।॥؟]$/u.test(T[x - 1].s) ? 2 : /[,;:،、，；]$/u.test(T[x - 1].s) ? 1 : 0) + (x + n >= k.length || T[x + n].u !== T[x + n - 1].u ? 0.5 : 0);
      let best = i, top = val(i), x = i; while (x > 0 && S[x - 1] >= 0 && k[x - 1] === k[x + n - 1] && i - x < 400) { x--; if (val(x) > top) { top = val(x); best = x; } }
      x = i; while (x + n < k.length && S[x + n] >= 0 && k[x] === k[x + n] && x - i < 400) { x++; if (val(x) > top) { top = val(x); best = x; } }
      if (best < i) for (let y = i - 1; y >= best; y--) { const o = S[y]; S[y] = -1; S[y + n] = o; O[o] = y + n; } else for (let y = i; y < best; y++) { const o = S[y + n]; S[y + n] = -1; S[y] = o; O[o] = y; }
      i = Math.max(e, best + n);
    }
  };
  slide(A, B, a, X); slide(B, A, b, Y);
  const cutOf = (i, j) => { const o = A[i]; if (o >= 0) { A[i] = -1; B[o] = -1; } };
  for (let i = 0; i < a.length; i++) if (A[i] < 0 && X[i].cut) for (let j = i ? A[i - 1] + 1 : 0; j >= 0 && j < b.length && B[j] < 0; j++) if (units.key(Y[j].s) === units.key(X[i].cut)) { link(i, j); X[i].s = Y[j].s; break; }
  for (let j = 0; j < b.length; j++) if (B[j] < 0 && Y[j].cut) for (let i = j ? B[j - 1] + 1 : 0; i >= 0 && i < a.length && A[i] < 0; i++) if (units.key(X[i].s) === units.key(Y[j].cut)) { link(i, j); Y[j].s = X[i].s; break; }
  // Runs of the same words between changes.
  const isle = []; for (let i = 0; i < a.length; i++) if (A[i] >= 0) { let e = i; while (e + 1 < a.length && A[e + 1] === A[e] + 1) e++; isle.push([i, e]); i = e; }
  const between = (p, q) => [(q ? q[0] : a.length) - (p ? p[1] + 1 : 0), (q ? A[q[0]] : b.length) - (p ? A[p[1]] + 1 : 0)], drop = [];
  isle.forEach((s, n) => { const w = s[1] - s[0] + 1; if (w > 2) return; const l = between(isle[n - 1], s), r = between(s, isle[n + 1]), u = X[s[0]].u; if (Math.min(l[0], l[1]) > 4 && Math.min(r[0], r[1]) > 4 && X[s[0] - 1].u === u && X[s[1] + 1]?.u === u) drop.push(s); });
  for (const [i, e] of drop) for (let k = i; k <= e; k++) cutOf(k);
  // "dog." and "dog,": the word goes with its sign, or nobody would see the change.
  const lone = (S, T, i) => { if (S[i] >= 0 || WORDY.test(T[i].s) || ONE.test(T[i].s) || T[i].mv) return false; return true; };
  const nudge = (S, T, get) => { for (let i = 0; i < T.length; i++) { if (!lone(S, T, i) || (i && S[i - 1] < 0) || (i + 1 < T.length && S[i + 1] < 0)) continue; const w = !T[i].sp && i && T[i - 1].u === T[i].u ? i - 1 : T[i + 1] && !T[i + 1].sp && T[i + 1].u === T[i].u ? i + 1 : -1; if (w >= 0 && WORDY.test(T[w].s) && !ONE.test(T[w].s)) cutOf(get(w)); } };
  nudge(A, X, (w) => w); nudge(B, Y, (w) => B[w]);
}
const NEG = /^(?:not|no|never|none|nor|neither|cannot|without|unless|except|nicht|kein|keine|keinen|keiner|ohne|ne|pas|sans|jamais|sin|nunca|não|nem|sem|не|нет|без|नहीं|नही|न|मत|बिना|না|নয়|لا|ليس|لن|لم|غير|بدون|不|没|沒|無|无|非|未|勿)$|n['’]t$/iu;
/** A date as people read it, with its year when one follows. */
// Months, and numbers written as words. "One" is left out, because it is often no number: "one month" to "three months" is still seen, by "three".
const MONTH = /^(?:jan|feb|mar|mär|apr|may|mai|jun|jul|aug|sep|oct|okt|nov|dec|dez)[a-zä]*[.,]?$/iu;
const COUNT = /^(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|(?:thir|four|fif|six|seven|eigh|nine)teen|(?:twen|thir|for|fif|six|seven|eigh|nine)ty(?:-\p{L}+)?|hundred|thousand|million|half|double|twice|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|deux|trois|quatre|cinq|sept|huit|neuf|dix|onze|douze|dos|tres|cuatro|cinco|seis|siete|ocho|nueve|diez|doce|दो|तीन|चार|पाँच|पांच|छह|सात|आठ|नौ|दस|बारह)[.,;:)]?$/iu;
const DATE = /\p{Nd}{1,2}\s?[-/.]\s?\p{Nd}{1,2}\s?[-/.]\s?\p{Nd}{2,4}|\b(?:19|20)\d{2}[-/.]\d{1,2}[-/.]\d{1,2}\b|\b(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?\s+\d{1,4}(?:,\s+\d{4})?|\b\d{1,2}(?:st|nd|rd|th|\.)?\s+(?:jan|feb|mar|mär|apr|may|mai|jun|jul|aug|sep|oct|okt|nov|dec|dez)[a-zä]*(?:,?\s+\d{4})?|\p{Nd}+\s?[年月日]/iu;
export const join = (ts) => ts.map((t, i) => (i && (t.sp || t.u !== ts[i - 1].u) && !(cjk(t.s) && cjk(ts[i - 1].s)) ? " " : "") + t.s).join("");
const apart = (x, y) => { if (Math.abs(x.length - y.length) > 2) return 9; let p = Array.from({ length: y.length + 1 }, (_, i) => i); for (let i = 1; i <= x.length; i++) { const q = [i]; for (let j = 1; j <= y.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (x[i - 1] !== y[j - 1])); p = q; } return p[y.length]; };

/** Is this line nothing but the number of its page? A bare number has to be the number of this very page. */
const pageLine = (f, u) => { if (u.type === "row") return false; const s = join(f.toks.slice(u.a, u.b)); return only(s) && (/\p{L}/u.test(s) || val(s.match(/\p{Nd}+/u)?.[0] || "0") === u.p + 1); };
/** A word with signs or figures among its letters, as a reader of pictures makes them: "whict{Z}ll", "2O26". Not "LA-2041", "3rd" or "1.200,00". */
const garbled = (s) => { s = s.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, ""); return /[\p{L}\p{N}\p{M}][^\p{L}\p{N}\p{M}\s.,:;'’/&@+·%()\p{Pd}\p{Sc}\u00AD\u200c\u200d]+[\p{L}\p{N}]/u.test(s) || (/\p{L}/u.test(s) && /\p{N}/u.test(s) && !/^(?:\p{Lu}{1,5}[-/.]?\p{N}+(?:[-/.]\p{N}+)*\p{Lu}?|\p{N}+(?:[.,:/-]\p{N}+)*[-/]?(?:st|nd|rd|th|e|er|ème|º|ª|\p{Lu}|[kmgc]?[mglb]|k[mgb]|MB|KB|GB|EUR|USD|INR|am|pm|h|x)|(?:Rs|EUR|USD|INR)\.?\p{N}+(?:[.,]\p{N}+)*)$/u.test(s)) || /\p{Ll}\p{Lu}\p{Ll}*\p{Lu}/u.test(s); };
const far = (x, y) => { let p = Array.from({ length: y.length + 1 }, (_, i) => i); for (let i = 1; i <= x.length; i++) { const q = [i]; for (let j = 1; j <= y.length; j++) q[j] = Math.min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (x[i - 1] !== y[j - 1])); p = q; } return p[y.length]; };
/** Is a number, a month or a "not" really another one? A cleanly read one counts when the other side has a clean one too, or when the rest fits better without it. In doubt: yes. */
function truly(del, ins) {
  const kinds = [(s) => /\p{N}/u.test(s), (s) => NEG.test(s), (s) => COUNT.test(s), (s) => MONTH.test(s)], text = (l) => l.map((w) => w.key).join("").toLowerCase().slice(0, 400);
  for (const is of kinds) { const [a, b] = [del, ins].map((l) => l.filter((w) => is(w.s) && !garbled(w.s))); for (const [x, y, own, other] of [[a, b, del, ins], [b, a, ins, del]]) for (const w of x) { if (y.some((v) => v.key.toLowerCase() === w.key.toLowerCase())) continue; if (y.length || !other.length || far(text(own.filter((v) => v !== w)), text(other)) < far(text(own), text(other))) return true; } }
  return false;
}
/** -> {changes, ops, pairs, rough, share: how much is the same, 0 to 1}. changes: [{kind, a, b, del, ins, pa, pb, flags}], ops: the whole text, see paras(). */
export async function diffDocs(F, G, o, progress) {
  progress?.(0.9, "Comparing the words…"); await tick(); const key = keyOf(o), [M, N] = mend([F, G], key), ids = new Map(), named = [], num = (t) => { let n = ids.get(t.key); if (n === undefined) { ids.set(t.key, (n = ids.size)); named.push(WORDY.test(t.key)); } return n; };
  for (const t of [...M, ...N]) { t.key = key(t.is ?? t.s); delete t.mv; }
  const loud = (l) => l.filter((t) => t.key && !t.still), long = (l, i, n) => { let s = 0; for (let k = i; k < i + n; k++) if (WORDY.test(l[k].s)) s += ONE.test(l[k].s) ? 0.6 : 1; return s >= 12; };
  const flat = (l, set) => l.map((t, i) => [t, i]).sort((x, y) => x[0].p - y[0].p || (x[0].q < 0 ? -1 : 0) - (y[0].q < 0 ? -1 : 0) || (set.has(x[0].p) && x[0].q >= 0 && y[0].q >= 0 ? x[0].q - y[0].q : 0) || x[1] - y[1]).map((x) => x[0]);
  const run = async (sa, sb, ms = 15000) => {
    const X = loud(sa.size ? flat(M, sa) : M), Y = loud(sb.size ? flat(N, sb) : N), a = X.map(num), b = Y.map(num);
    const ok = (i, j, n) => { // a stretch that only touches the next paragraph ends where its own ends
      for (const l of [Y, X]) { const k = l === X ? i : j; let s = 0, e = n; for (let q = 1; q <= Math.min(5, n - 1); q++) if (l[k + q].u !== l[k + q - 1].u) s = q; for (let q = 1; q <= Math.min(5, n - s - 1); q++) if (l[k + n - q].u !== l[k + n - q - 1].u) e = n - q; i += s; j += s; n = e - s; } return n > 0 && long(X, i, n) && [i, j, n]; };
    const m = await align(a, b, ok, (n) => named[n], ms); let cost = 0; for (const v of m.A) if (v < 0) cost++; for (const v of m.B) if (v < 0) cost++; return { X, Y, a, b, m, cost };
  };
  // The order of the lines on a page can be read in two ways: as the page looks, or as the file has them. The way in which the two files agree is the right one.
  const none = new Set(), every = (f) => new Set(f.dims.map((_, i) => i)); let sa = none, sb = none, R = await run(sa, sb); const size = R.a.length + R.b.length;
  const better = (r, by) => r.cost < R.cost * 0.6 && R.cost - r.cost > by;
  if (R.cost > 1 && !R.m.rough) {
    if (R.cost > 8) for (const [p, q] of [[every(F), every(G)], [none, every(G)], [every(F), none]]) { const r = await run(p, q, 4000); if (better(r, 8)) { R = r; sa = p; sb = q; } }
    for (let tries = 0, off = new Set(); tries < 12 && R.cost > 1; tries++) { // page by page
      const inRow = new Set(); // in tables the lines of tall cells are the first to get mixed up
      const c = new Map(); R.X.forEach((t, i) => { if (R.m.A[i] < 0 && F.units[t.u].type === "row") inRow.add("0:" + t.p); if (R.m.A[i] < 0) c.set(t.p, (c.get(t.p) || 0) + 1); }); const d = new Map(); R.Y.forEach((t, i) => { if (R.m.B[i] < 0 && G.units[t.u].type === "row") inRow.add("1:" + t.p); if (R.m.B[i] < 0) d.set(t.p, (d.get(t.p) || 0) + 1); });
      const w = [...[...c].map(([p, n]) => [0, p, n]), ...[...d].map(([p, n]) => [1, p, n])].filter(([k, p, n]) => (n > 7 || (n > 1 && inRow.size)) && !off.has(k + ":" + p)).sort((x, y) => y[2] - x[2])[0]; if (!w) break; off.add(w[0] + ":" + w[1]);
      const flip = (s, p) => { const r = new Set(s); r.has(p) ? r.delete(p) : r.add(p); return r; }, na = w[0] ? sa : flip(sa, w[1]), nb = w[0] ? flip(sb, w[1]) : sb, r = await run(na, nb, 3000); if (R.cost - r.cost > (inRow.has(w[0] + ":" + w[1]) || w[2] < 8 ? 1 : w[2] * 0.4)) { R = r; sa = na; sb = nb; } await tick();
    }
  }
  const { X, Y, a, b, m } = R; m.moved.sort((x, y) => x.j - y.j).forEach((v, n) => { for (let k = 0; k < v.n; k++) X[v.i + k].mv = Y[v.j + k].mv = n + 1; });
  tidy(a, b, X, Y, m, { key }); const { A, B } = m;
  // Every new word at its place, with the silent ones; every old word that is gone just before the new ones that came for it.
  X.forEach((t, i) => (t.to = A[i])); const full = sb.size ? flat(N, sb) : N, spot = new Map(Y.map((t, j) => [t, j])), unitOf = (t) => G.units[t.u].root, ops = []; let i = 0, hunk = [];
  const same = new Array(X.length), before = new Int32Array(X.length), after = new Int32Array(X.length); { let l = -1; for (let k = 0; k < X.length; k++) { if (k && F.units[X[k].u].root !== F.units[X[k - 1].u].root) l = -1; if (A[k] >= 0) l = A[k]; before[k] = l; } l = -1; for (let k = X.length - 1; k >= 0; k--) { if (k + 1 < X.length && F.units[X[k].u].root !== F.units[X[k + 1].u].root) l = -1; if (A[k] >= 0) l = A[k]; after[k] = l; } }
  let last = null; const flush = (next) => {
    if (!hunk.length) return; const P = last, Q = next ? unitOf(next) : null;
    for (const h of hunk) { if (h.t === "del") { const p = before[h.i], n = after[h.i]; h.pb = h.o.mv ? "m" + h.o.mv + "a" + F.units[h.o.u].root : p >= 0 ? unitOf(Y[p]) : n >= 0 ? unitOf(Y[n]) : "a" + F.units[h.o.u].root; } else h.pb = unitOf(h.n); h.r = h.pb === P ? 0 : h.pb === Q ? 1e9 : h.t === "del" ? 1 : 2 + h.pb; h.c = (h.t === "del" ? F : G).units[(h.o || h.n).u].type === "row" ? (h.o || h.n).c ?? 0 : 0; }
    hunk.map((h, k) => [h, k]).sort(([x, k], [y, l]) => x.r - y.r || (x.pb === y.pb ? x.c - y.c : 0) || (x.t === y.t ? k - l : x.t === "del" ? -1 : 1)).forEach(([h]) => ops.push(h)); hunk = [];
  };
  for (const n of full) {
    const j = spot.get(n); if (j === undefined) { if (hunk.length && hunk.some((h) => h.t === "ins" && h.n.u === n.u)) hunk.push({ t: "ins", n, still: true }); else if (hunk.length) (hunk.held ||= []).push(n); else { ops.push({ t: "same", n, pb: unitOf(n), still: true }); last = unitOf(n); } continue; }
    if (B[j] < 0) { while (i < X.length && A[i] < 0) { hunk.push({ t: "del", o: X[i], i }); i++; } for (const s of hunk.held || []) hunk.push({ t: "ins", n: s, still: true }); hunk.held = null; hunk.push({ t: "ins", n, j }); continue; }
    while (i < B[j]) { hunk.push({ t: "del", o: X[i], i }); i++; } const held = hunk.held || []; flush(held[0] || n); for (const s of held) ops.push({ t: "same", n: s, pb: unitOf(s), still: true });
    ops.push({ t: "same", n, o: X[i], pb: unitOf(n) }); last = unitOf(n); i++;
  }
  while (i < X.length) { hunk.push({ t: "del", o: X[i], i }); i++; } const held = hunk.held || []; flush(null); for (const s of held) ops.push({ t: "same", n: s, pb: unitOf(s), still: true });
  const kept = new Set(ops.filter((h) => h.t === "same" && !h.still).map((h) => h.pb)), changes = [], pair = {}; let cur = null, since = 9, zone = "";
  const start = (h) => changes.push((cur = { ops: [], del: [], ins: [], mv: (h.o || h.n).mv }));
  ops.forEach((h, k) => {
    if (h.t === "same") { if (!h.still) { since++; const x = `${h.o.p},${h.n.p}`; pair[x] = (pair[x] || 0) + 1; } return; }
    if (h.still) { h.t = "same"; return; } const mv = (h.o || h.n).mv, z = mv ? "m" + mv : kept.has(h.pb) ? h.pb + ":" + h.c : "x";
    if (mv) { const c = changes.find((q) => q.mv === mv); if (c) cur = c; else start(h); } else if (!cur || since > 2 || z !== zone) start(h); else for (let q = cur.end + 1; q < k; q++) cur.ops.push(q);
    zone = z; since = 0; cur.end = k; cur.ops.push(k); h.ch = changes.length - 1; if (mv) h.ch = changes.indexOf(cur); if (h.t === "del") cur.del.push(h.o); else if (!h.still) cur.ins.push(h.n);
  });
  const scan = F.scanned.length || G.scanned.length;
  for (const c of changes) {
    const l = c.ops.map((k) => ops[k]), near = (k) => l[0] && ops.slice(Math.max(0, c.ops[0] - 4), c.ops.at(-1) + 5).filter((h) => h.pb === l[0].pb && h[k]).map((h) => h[k]);
    c.a = join(l.filter((h) => h.o).map((h) => h.o)); c.b = join(l.filter((h) => h.n).map((h) => h.n)); const at = l[0], q = ops.slice(0, c.ops[0]);
    let x = c.del[0], y = c.ins[0]; for (let k = c.ops[0]; k >= 0 && !(x && y); k--) if (ops[k].t === "same" && !ops[k].still) { x ||= ops[k].o; y ||= ops[k].n; } c.pa = x?.p ?? 0; c.pb = y?.p ?? 0;
    c.kind = c.mv ? "moved" : !c.del.length ? "added" : !c.ins.length ? "removed" : "changed"; c.flags = []; if (c.mv) continue;
    // The number of a page, alone at its head or foot, says nothing about the text.
    c.pageNo = [[F, c.del], [G, c.ins]].every(([f, l]) => !l.length || (l.every((t) => t.u === l[0].u) && pageLine(f, f.units[l[0].u]) && l.every((t) => { const b = t.boxes[0], h = f.dims[t.p].h; return b && t.p === l[0].p && (b.y < h * 0.09 || b.y > h * 0.9); }))); if (c.pageNo) continue;
    const nums = (ws) => ws.filter((w) => /\p{N}/u.test(w.s)).map((w) => w.key).join(" "), neg = (ws) => ws.filter((w) => NEG.test(w.s)).length;
    const said = (ws) => ws.filter((w) => COUNT.test(w.s)).map((w) => w.key).join(" "), month = [...c.del, ...c.ins].some((w) => MONTH.test(w.s) && [near("o"), near("n")].some((l) => join(l).match(DATE)?.[0].includes(w.s.replace(/[.,]$/, ""))));
    if (nums(c.del) !== nums(c.ins) || month || said(c.del) !== said(c.ins)) { const da = join(near("o")).match(DATE)?.[0], db = join(near("n")).match(DATE)?.[0]; const date = (da || db) && da !== db; if (date || nums(c.del) !== nums(c.ins) || said(c.del) !== said(c.ins)) c.flags.push(date ? "date" : "number"); if (date && da && db) c.dates = [da, db]; }
    const na = neg(c.del), nb = neg(c.ins); if (nb > na) c.flags.push("“not” added"); else if (na > nb) c.flags.push("“not” removed");
    if (scan && c.del.length && c.ins.length && (F.scanned.includes(c.pa + 1) || G.scanned.includes(c.pb + 1)) && apart(join(c.del), join(c.ins)) < 3) c.flags.push("look here");
  }
  // Read from a picture: a number or a "not" that only went under in badly read letters is no change of its own.
  const pic = (f, p) => f.scanned.includes(p + 1) || f.look?.[p]?.scan; for (const c of changes) if (c.flags.some((f) => f !== "look here") && (pic(F, c.pa) || pic(G, c.pb)) && [...c.del, ...c.ins].some((w) => garbled(w.s))) { if (!truly(c.del, c.ins)) { c.misread = true; c.flags = []; delete c.dates; } if (!c.flags.includes("look here")) c.flags.push("look here"); }
  const kin = ops.reduce((s, h) => s + (h.t === "same" && !h.still), 0) + m.moved.reduce((s, v) => s + v.n, 0);
  return { F, changes, ops, pairs: pairUp(F.dims.length, G.dims.length, pair), rough: m.rough, share: size ? (2 * kin) / size : 1 };
}
function pairUp(na, nb, pair) {
  const best = Array(na).fill(null), top = Array(na).fill(0), used = new Set();
  for (const x in pair) { const [a, b] = x.split(",").map(Number); if (pair[x] > top[a]) { top[a] = pair[x]; best[a] = b; } }
  const seen = Object.keys(pair).length; for (let i = 0; i < na; i++) { if (best[i] == null && (!seen || na === nb) && i < nb && !best.includes(i)) best[i] = i; if (best[i] != null) used.add(best[i]); }
  const res = []; let nx = 0;
  for (let i = 0; i < na; i++) { if (best[i] != null) while (nx < best[i]) { if (!used.has(nx)) res.push([null, nx]); nx++; } res.push([i, best[i]]); if (best[i] != null) nx = Math.max(nx, best[i] + 1); }
  for (; nx < nb; nx++) if (!used.has(nx)) res.push([null, nx]);
  return res;
}

/* ---------- Which one is old ---------- */
const OLDW = /(?:^|[^\p{L}])(?:old|before|original|orig|previous|prev|earlier|first|alt|vorher|ancien|ancienne|viejo|anterior|antigo|purana|पुराना|قديم|旧|旧版)(?:[^\p{L}]|$)/iu, NEWW = /(?:^|[^\p{L}])(?:new|after|revised|revision|updated|latest|final|amended|signed|neu|nachher|nouveau|nouvelle|nuevo|novo|naya|नया|جديد|新|新版)(?:[^\p{L}]|$)/iu;
const verOf = (n) => { const m = n.match(/(?:^|[^\p{L}])(?:v|ver|vers|version|versión|versão|draft|rev|entwurf|fassung|fassung|copy)[\s._-]*(\d{1,4}(?:\.\d+)*)/iu); return m && m[1].split(".").map(Number); };
const dayOf = (n) => { const m = n.match(/(?:19|20)\d{2}[-_. ]?(?:0[1-9]|1[0-2])[-_. ]?(?:0[1-9]|[12]\d|3[01])(?!\d)/); return m && +m[0].replace(/\D/g, ""); };
const less = (a, b) => { for (let i = 0; i < Math.max(a.length, b.length); i++) { const d = (a[i] || 0) - (b[i] || 0); if (d) return Math.sign(d); } return 0; };
/** Names and dates of two files -> {old: 0 | 1, why} or null when nothing tells. dates: when each file says it was last changed. */
export function whichOld([a, b], dates = []) {
  const say = [], add = (d, why) => { if (d) say.push([d < 0 ? 0 : 1, why]); }, x = stem(a), y = stem(b);
  if (dayOf(x) && dayOf(y)) add(Math.sign(dayOf(x) - dayOf(y)), "the dates in the names"); if (verOf(x) && verOf(y)) add(less(verOf(x), verOf(y)), "the numbers in the names");
  const w = (n) => +NEWW.test(n) - +OLDW.test(n); add(Math.sign(w(x) - w(y)), "the names");
  if (say.length) return say.every((s) => s[0] === say[0][0]) ? { old: say[0][0], why: say[0][1] } : null;
  const p = x.split(/(\d+)/), q = y.split(/(\d+)/), one = p.length === q.length ? p.map((s, i) => i).filter((i) => p[i] !== q[i]) : []; if (one.length === 1 && one[0] % 2 && +p[one[0]] < 100 && +q[one[0]] < 100) return { old: +p[one[0]] < +q[one[0]] ? 0 : 1, why: "the numbers in the names" };
  const [s, t] = dates; return s && t && Math.abs(s - t) > 6e4 ? { old: s < t ? 0 : 1, why: "the dates kept in the files" } : null;
}
export const stamp = (i) => { const m = /^D:(\d{4})(\d\d)(\d\d)(\d\d)?(\d\d)?(\d\d)?(?:([+-])(\d\d)'?(\d\d)?)?/.exec(i?.ModDate || i?.CreationDate || ""); return m ? Date.UTC(m[1], m[2] - 1, m[3], m[4] || 0, m[5] || 0, m[6] || 0) - (m[7] ? (m[7] + 1) * ((+m[8] || 0) * 60 + (+m[9] || 0)) * 6e4 : 0) : 0; };

/* ---------- The text with its changes ---------- */
const GAP = "\u2003\u2003";
/** -> [{head, rtl, changed, run, parts: [{t: same | del | ins | mov | page | gap, s, ch, sp, to}]}] */
export function paras(d, G) {
  const res = []; let P = null, last = null, page = 0;
  d.ops.forEach((h) => {
    const w = h.t === "del" ? h.o : h.n, u = (h.t === "del" ? d.F : G).units[w.u]; if (!P || P.pb !== h.pb) { res.push((P = { pb: h.pb, head: u.head || 0, run: u.type === "run" ? (u.top ? "top" : "foot") : "", hide: u.hide, row: u.type === "row", rtl: u.rtl, parts: [], changed: false })); last = null; }
    if (h.t !== "del" && w.p !== page && u.type !== "run") { page = w.p; P.parts.push({ t: "page", no: page + 1 }); }
    const c = u.type === "row" ? w.c ?? 0 : 0, t = h.t === "ins" && w.mv ? "mov" : h.t, gap = last && u.type === "row" && c !== last.c; if (h.t !== "same") P.changed = true;
    const sp = last && !gap && !(cjk(w.s) && cjk(last.s)) && (w.sp || w.u !== last.u && h.t === last.t || (h.t !== last.t && WORDY.test(w.s) && WORDY.test(last.s) && last.t === "del")), l = P.parts.at(-1);
    if (gap) P.parts.push({ t: "gap" }); if (l && !gap && l.t === t && l.ch === h.ch) l.s += (sp ? " " : "") + w.s; else P.parts.push({ t, s: w.s, ch: h.ch, sp, out: h.t === "del" && !!w.mv });
    last = { s: w.s, u: w.u, c, t: h.t };
  });
  return res.filter((p) => !p.hide);
}
const moveSay = (c, part) => (part.t === "mov" ? `moved, from page ${c.pa + 1}` : `moved to page ${c.pb + 1}`);
/** The view on the screen. pick(i): a change was chosen; show(i): look at it on its page. */
export function oneText(d, G, { pick, show, step }) {
  const all = paras(d, G), box = el("div.rdl-text", { tabindex: "-1" }), say = el("div.rdl-strip", { hidden: true }), cn = el("b.rdl-cn", { role: "status" }), n = d.changes.length, first = [];
  const RUN = { top: "At the top of the pages", foot: "At the foot of the pages" };
  const draw = (p) => {
    const e = el((p.head ? "h" + Math.min(6, p.head + 3) : "p") + ".rdl-p" + (p.changed ? ".rdl-on" : "") + (p.row ? ".rdl-row" : "") + (p.run ? ".rdl-run" : ""), { dir: p.rtl ? "rtl" : "ltr" }, p.run && el("small", { dir: "ltr" }, RUN[p.run])); let g = null;
    for (const x of p.parts) {
      if (x.t === "page") { e.append(el("small.rdl-pg", { dir: "ltr" }, `page ${x.no}`), " "); continue; } if (x.t === "gap") { (g || e).append(el("span.rdl-gap", {}, " ")); continue; }
      if (x.t === "same") { g = null; e.append((x.sp ? " " : "") + x.s); continue; }
      if (g?.ch !== x.ch) { if (x.sp) e.append(" "); g = el("span.rdl-c", { role: "button", tabindex: first[x.ch] ? "-1" : "0", "data-ch": x.ch, onclick: () => pick(x.ch), onkeydown: (v) => { if (v.key === "Enter" || v.key === " ") { v.preventDefault(); pick(x.ch); } } }); g.ch = x.ch; first[x.ch] ||= g; e.append(g); } else if (x.sp) g.append(" ");
      const c = d.changes[x.ch]; if (c.mv) g.append(el("small", { dir: "ltr" }, moveSay(c, x)), " "); g.append(el(x.t === "del" ? "del" : x.t === "mov" ? "ins.rdl-mv" : "ins", {}, el("span.vh", {}, x.t === "del" ? "removed: " : x.t === "mov" ? "" : "added: "), x.s));
    }
    return e;
  };
  // Long stretches without a change are folded, one paragraph beside each change stays.
  const near = all.map((p, i) => p.changed || all[i - 1]?.changed || all[i + 1]?.changed || p.run), kids = [];
  for (let i = 0; i < all.length; i++) {
    if (near[i]) { kids.push(draw(all[i])); continue; } let e = i; while (e < all.length && !near[e]) e++; const l = all.slice(i, e); i = e - 1; if (l.length < 3) { kids.push(...l.map(draw)); continue; }
    const b = el("button.rdl-fold", { type: "button", onclick: () => { const x = l.map(draw); b.replaceWith(...x); x[0].tabIndex = -1; x[0].focus({ preventScroll: true }); } }, `${plural(l.length, "paragraph")} without a change`); kids.push(b);
  }
  box.append(...kids);
  const bar = el("div.rdl-bar", {}, say, el("div", {}, el("button.btn.ghost.small", { type: "button", onclick: () => pick("back") }, "Previous change"), cn, el("button.btn.ghost.small", { type: "button", onclick: () => pick("next") }, "Next change"))); const total = () => { cn.textContent = step ? step(true) : plural(n, "change"); }; total();
  return { box: el("div.rdl", {}, box, bar), go(i, still) {
    for (const x of box.querySelectorAll(".rdl-now")) x.classList.remove("rdl-now"); if (i < 0 || i >= n) { say.hidden = true; total(); return; } for (const x of box.querySelectorAll(`[data-ch="${i}"]`)) x.classList.add("rdl-now"); const c = d.changes[i];
    cn.textContent = step ? step() : `Change ${i + 1} of ${n}`; say.hidden = false;
    const at = c.kind === "added" ? `New on page ${c.pb + 1} in the new file.` : c.kind === "removed" ? `It was on page ${c.pa + 1} in the old file.` : `Page ${c.pa + 1} in the old file, page ${c.pb + 1} in the new one.`;
    say.replaceChildren(el("span", {}, c.flags.length ? el("b", {}, c.flags.map(FLAG).join(", ") + ". ") : "", at), el("button.lnk", { type: "button", onclick: () => show(i) }, "Show it there"));
    const t = c.mv ? box.querySelector(`[data-ch="${i}"] .rdl-mv`)?.parentNode || first[i] : first[i]; t?.scrollIntoView({ block: "center", behavior: still || matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
  } };
}
export const FLAG = (t) => ({ number: "Changed number", date: "Changed date", "look here": "Look here, it may be a misread letter" })[t] || t;

/* ---------- Saving ---------- */
const INK = { del: "#B42318", ins: "#0A6B49", mov: "#1D4ED8", quiet: "#6B6B6B" };
const noteOf = (d, names) => [["Changes from "], [names[0], 1], [" to "], [names[1], 1], [`. Removed words are struck out, added words are underlined.${d.changes.some((c) => c.mv) ? " Words that moved are struck out at the old place and have a dotted line at the new one." : ""} ${plural(d.changes.length, "change")}.`]];
const paper = (G) => { const { w, h } = G.dims[0] || {}; return w > 300 && h > 300 && w < 1300 && h < 1300 ? [w, h] : [595.28, 841.89]; };
/** The whole text on paper. A line in the margin stands beside each line with a change. */
/* also: what differs besides the words, [[heading, [line, …]]], see differs.js. It stands at the end. */
export async function savePdfOf(d, G, { names, note, also = [], progress }) {
  const { htmlToPdf } = await import("./html2pdf.js"), all = paras(d, G), rtl = isRtl(all.slice(0, 40).flatMap((p) => p.parts.map((x) => x.s || "")).join(" ")), K = '<i class="k"></i>';
  const lined = (s) => s.split(" ").map((w) => (cjk(w) ? w.match(/.{1,6}/gu).map((q) => K + esc(q)).join("") : K + esc(w))).join(" ");
  const html = `<div class="r"${rtl ? ' dir="rtl"' : ""}>${note ? `<p class="n" dir="ltr">${noteOf(d, names).map(([s, b]) => (b ? `<b>${esc(s)}</b>` : esc(s))).join("")}</p>` : ""}${all.map((p) => `<${p.head ? "h" + p.head : "p"} dir="${p.rtl ? "rtl" : "ltr"}">${p.run ? `<small>${p.run === "top" ? "At the top of the pages: " : "At the foot of the pages: "}</small>` : ""}${p.parts.map((x) => (x.t === "page" ? `<small>[page ${x.no}]</small> ` : x.t === "gap" ? GAP : (x.sp ? " " : "") + (x.t === "same" ? esc(x.s) : `${d.changes[x.ch].mv ? `<small>[${moveSay(d.changes[x.ch], x)}]</small> ` : ""}<span class="${x.t}">${lined(x.s)}</span>`))).join("")}</${p.head ? "h" + p.head : "p"}>`).join("")}${also.length ? `<h2 class="a" dir="ltr">Also different</h2>` : ""}${also.map(([h, l]) => `<h3 dir="ltr">${esc(h)}</h3>${l.map((s) => `<p class="s" dir="ltr">${esc(s)}</p>`).join("")}`).join("")}</div>`;
  const css = `body{font:11pt/1.5 Arial,"Liberation Sans",sans-serif;color:#111}.r{position:relative;padding:0 14px}p,h1,h2,h3{margin:0 0 .7em;overflow-wrap:anywhere}h1{font-size:16pt}h2{font-size:14pt}h3{font-size:11.5pt}small{font-size:8pt;font-weight:400;color:${INK.quiet}}.n{font-size:9pt;color:#444;padding-bottom:.7em;border-bottom:1px solid #999}.del{color:${INK.del};text-decoration:line-through}.ins{color:${INK.ins};text-decoration:underline}.mov{color:${INK.mov};border-bottom:1.5px dotted ${INK.mov}}.a{border-top:1px solid #999;padding-top:.7em;margin-top:1.4em}.s{font-size:10pt;margin-bottom:.35em}.k{position:absolute;${rtl ? "right" : "left"}:0;width:2px;height:1.3em;background:#111}`;
  return out(`${stem(G.name)}-redline.pdf`, await htmlToPdf(html, { size: paper(G), margin: 50, css, title: `Changes from ${names[0]} to ${names[1]}`, footer: "{page} / {pages}", progress }));
}
export async function saveWordOf(d, G, { names, note, also = [] }) {
  const [{ docxOf }, Z] = await Promise.all([import("./office-out.js"), L.zip()]), [w, h] = paper(G), bs = []; let y = 60;
  const run = (s, o = {}) => ({ s, fam: "sans", size: 11, color: "#000000", ...o }), small = (s) => run(s, { size: 8, color: INK.quiet }), block = (runs, o = {}) => { bs.push({ type: o.head ? "h" : "p", head: 0, runs, text: runs.map((r) => r.s).join(""), x: 56, x2: w - 56, y, y2: y, size: 11, align: "left", n: 1, ...o }); y += 26; };
  if (note) block(noteOf(d, names).map(([s, b]) => run(s, { size: 9, bold: !!b })));
  for (const p of paras(d, G)) {
    const z = p.head ? { size: [16, 14, 12][p.head - 1] || 12, bold: true } : {}, l = p.run ? [small(p.run === "top" ? "At the top of the pages: " : "At the foot of the pages: ")] : [];
    for (const x of p.parts) if (x.t === "page") l.push(small(`[page ${x.no}] `)); else if (x.t === "gap") l.push(run(GAP, z)); else { if (x.sp) l.push(run(" ", z)); if (x.t !== "same" && d.changes[x.ch].mv) l.push(small(`[${moveSay(d.changes[x.ch], x)}] `)); l.push(run(x.s, { ...z, color: INK[x.t] || "#000000" })); }
    block(l, { head: p.head, rtl: p.rtl });
  }
  if (also.length) block([run("Also different", { size: 14, bold: true })], { head: 2 }); for (const [h, l] of also) { block([run(h, { size: 12, bold: true })], { head: 3 }); for (const s of l) block([run(s, { size: 10 })]); }
  const zip = await Z.loadAsync(await (await docxOf([{ w, h, blocks: bs }], { breaks: false, title: `Changes from ${names[0]} to ${names[1]}` })).arrayBuffer()), P = "word/document.xml", hex = (k) => INK[k].slice(1);
  // The writer knows colours but no struck or underlined words: each colour of ours gets its line, and a paragraph with a change its line in the margin.
  const xml = (await zip.file(P).async("string")).replace(/<w:p>.*?<\/w:p>/gs, (p) => {
    const q = p.replaceAll(`<w:color w:val="${hex("del")}"/>`, `<w:strike/><w:color w:val="${hex("del")}"/>`).replace(new RegExp(`(<w:color w:val="(${hex("ins")}|${hex("mov")})"/><w:sz [^>]*/><w:szCs [^>]*/>)`, "g"), (_, a, c) => `${a}<w:u w:val="${c === hex("ins") ? "single" : "dotted"}"/>`)
      .replace(/(<w:r><w:rPr>(?:(?!<\/w:rPr>).)*<w:(?:strike|u)\b(?:(?!<\/w:rPr>).)*<\/w:rPr><w:t [^>]*>[^<]*?)( +)(<\/w:t><\/w:r>)/g, '$1$3<w:r><w:t xml:space="preserve">$2</w:t></w:r>');
    return q === p ? p : q.replace(/^(<w:p><w:pPr>(?:<w:pStyle [^>]*\/>)?(?:<w:keepNext\/>)?)/, `$1<w:pBdr><w:${/<w:bidi\/>/.test(q) ? "right" : "left"} w:val="single" w:sz="12" w:space="8" w:color="111111"/></w:pBdr>`);
  });
  zip.file(P, xml); return out(`${stem(G.name)}-redline.docx`, await zip.generateAsync({ type: "blob", compression: "DEFLATE", mimeType: "application/vnd.openxmlformats-officedocument.wordprocessingml.document" }));
}
