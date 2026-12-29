// "Margin for binding": moves the print away from the bound edge, left and right in turn when both sides are printed. It looks first how much white is there, moves before it makes anything smaller, and leaves text, links and forms as they are.
// All sums are in mm, seen from the bound edge of each page: m white at that edge, f white at the far one. A page becomes x' = s * x + t. The book on screen and the PDF use the same numbers. Look: binding.css.
import { L, el, openLib, openJs, render, drawn, out, stem, UserError } from "./core.js";
import { results, trackLate, field } from "./ui.js";
import { shell, button, choice, job, meter, put } from "./kit.js";
import { marginsOf, saveBare } from "./ops-pages.js";
import { hasRtl } from "./langs.js";

const { min, max, round, abs, floor } = Math, MM = 72 / 25.4, NEAR = 0.3, EDGE = 1.2, SAFE = 5; // NEAR: what the measuring can be off. EDGE: print this close to the edge runs off the page. SAFE: white kept at the far edge, for the printer
const num = (n, d = 0) => n.toLocaleString(undefined, { maximumFractionDigits: d }), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`, mm = (n) => `${num(n, n < 10 ? 1 : 0)} mm`;
const near = (n) => (n < 10 ? round(n * 10) / 10 : round(n));
const nums = (l) => { const a = l.slice(0, l.length > 5 ? 4 : 5).map((i) => num(i + 1)), more = l.length - a.length; return `${l.length === 1 ? "Page" : "Pages"} ${more ? `${a.join(", ")} and ${num(more)} more` : a.length > 1 ? `${a.slice(0, -1).join(", ")} and ${a.at(-1)}` : a[0]}`; };
const KIND = { coil: ["Spiral or comb", 12, "coil"], rings: ["Ring binder", 15, "rings"], staples: ["Staples at the edge", 10, "staples"], glue: ["Glued or sewn", 15, "spine"] };
const OPP = { l: "r", r: "l", t: "b", b: "t" }, NAME = { l: "left", r: "right", t: "top", b: "bottom" };

/* ---------- Looking at the pages ---------- */
/** The part of a page that is seen, in its own units, how it is turned, and the length of a unit in mm. */
function frame(p) {
  const P = L.pdf, c = p.getCropBox(), m = p.getMediaBox(), x = max(c.x, m.x), y = max(c.y, m.y), X = min(c.x + c.width, m.x + m.width), Y = min(c.y + c.height, m.y + m.height), b = X > x && Y > y ? { x, y, w: X - x, h: Y - y } : { x: c.x, y: c.y, w: c.width, h: c.height };
  return { ...b, R: ((p.getRotation().angle % 360) + 360) % 360, u: (p.node.lookup(P.PDFName.of("UserUnit"))?.asNumber?.() || 1) / MM };
}
/** Is a strip along an edge of the picture mostly not white? */
function tinted(g, x, y, w, h) { const d = g.getImageData(x, y, max(1, w), max(1, h)).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] < 236 || d[i + 1] < 236 || d[i + 2] < 236) n++; return n > d.length / 4 * 0.6; }
/** Is most of it as light as paper? A photo over the whole page is not a scan. */
function light(g, w, h) { const d = g.getImageData(0, 0, w, h).data; let n = 0, k = 0; for (let i = 0; i < d.length; i += 44, k++) if (d[i] + d[i + 1] + d[i + 2] > 480) n++; return n > k * 0.55; }
/** One page -> {W, H, m: {l, t, r, b} or null when it is empty, tint: the same as yes or no, scan}. */
async function measure(pg, fr, canvas) {
  const W = (fr.R % 180 ? fr.h : fr.w) * fr.u, H = (fr.R % 180 ? fr.w : fr.h) * fr.u, c = await render(pg, { ...(W > H ? { width: 1150 } : { height: 1150 }), canvas }), q = marginsOf(c), g = c.getContext("2d"), w = c.width, h = c.height, k = 5;
  const m = q && { l: q.l * W, r: q.r * W, t: q.t * H, b: q.b * H }, tint = { l: tinted(g, 1, 0, k, h), r: tinted(g, w - k - 1, 0, k, h), t: tinted(g, 0, 1, w, k), b: tinted(g, 0, h - k - 1, w, k) }; let scan = false;
  if ((m && min(m.l, m.r, m.t, m.b) < EDGE) || Object.values(tint).some(Boolean)) { const v = pg.getViewport({ scale: 1 }), { pics } = await drawn(pg); scan = pics.some((p) => (p.x2 - p.x) * (p.y2 - p.y) > v.width * v.height * 0.8) && light(g, w, h); }
  return { W, H, m, tint, scan };
}

/* ---------- The sums ---------- */
const few = (n) => (n < 4 ? 0 : max(1, floor(n * 0.1)));
/** ps: from measure(). o: {space, both, at: l r t, over: a page bound at the top is turned over the top, cover, leave: Set of pages}. Gives for each page {e: its bound edge as it is read, ang: how it lies in the book, m, f, s, t, back, still, runs: print or colour up to the bound edge}. */
export function plan(ps, o) {
  const body = ps.map((_, i) => i).filter((i) => !(o.cover && i === 0)), wide = (p) => p.W > p.H + 1, w = body.filter((i) => wide(ps[i])).length, land = w * 2 === body.length ? wide(ps[body[0] ?? 0]) : w * 2 > body.length, like = ps[body.find((i) => wide(ps[i]) === land) ?? 0], sets = new Map();
  const r = ps.map((p, i) => {
    const back = o.both && (i - (o.cover ? 1 : 0)) % 2 === 1, b = back && !(o.at === "t" && !o.over) ? OPP[o.at] : o.at;
    // A wide page among upright ones lies turned in the book, with its top at the bound edge of a front side. Not a page that folds out, which is as high as the others.
    const turned = abs(p.W - p.H) > 1 && wide(p) !== land && abs(p.H - like.H) > 3, e = !turned ? b : o.at === "l" ? { l: "t", r: "b" }[b] : o.at === "r" ? { r: "t", l: "b" }[b] : { t: "l", b: "r" }[b];
    const x = { i, e, back, turned, ang: !turned ? 0 : o.at === "l" ? 270 : 90, len: /[lr]/.test(e) ? p.W : p.H, s: 1, t: 0, still: !p.m || (o.cover && i === 0) || o.leave.has(i), ...(p.m && { m: p.m[e], f: p.m[OPP[e]] }) };
    if (p.m) { x.runs = x.m < EDGE || p.tint[e]; x.full = x.m < EDGE && x.f < EDGE; x.c = x.len - x.m - x.f; x.keep = min(x.f, SAFE); x.need = o.space + x.c + x.keep > x.len + NEAR ? (x.len - o.space - x.keep) / x.c : 1; }
    if (!x.still) { const k = [round(p.W), round(p.H), turned].join(); (sets.get(k) || sets.set(k, []).get(k)).push(x); } return x;
  });
  for (const all of sets.values()) {
    const part = (l) => { const a = l.filter((x) => !x.full); return a.length * 2 >= l.length ? a : l; }, pool = part(all), small = pool.map((x) => x.need).filter((s) => s < 1).sort((a, b) => a - b), n = few(pool.length), S = small.length > n ? (small[n] - small[0] < 0.03 ? small[0] : small[n]) : 1; // more than a few must be smaller: then all of them, so that the letters do not jump
    for (const e of new Set(all.map((x) => x.e))) {
      const side = all.filter((x) => x.e === e), v = part(side).map((x) => x.m).sort((a, b) => a - b), k = few(v.length), m0 = v[k] - v[0] < 3 ? v[0] : v[k], t = m0 >= o.space - NEAR && S === 1 ? 0 : max(o.space, m0) - S * m0;
      for (const x of side) { x.s = min(x.full && pool !== all ? 1 : S, x.need); const lo = o.space - x.s * x.m, hi = x.len - x.keep - x.s * (x.len - x.f); x.t = x.s === 1 && !t && lo <= NEAR ? 0 : max(min(max(t, lo), hi), min(lo, hi)); if (x.s === 1 && abs(x.t) < 0.05) x.t = 0; }
    }
  }
  r.land = land; r.like = like; return r;
}
const moved = (x) => x.s < 1 || x.t !== 0, white = (x) => x.s * x.m + x.t, step = (x) => white(x) - x.m;

/* ---------- The file ---------- */
/** Moves and shrinks what page p shows, its links, notes and boxes too. x: one page of the plan. */
function move(doc, p, x, turn) {
  const P = L.pdf, N = P.PDFName.of, C = doc.context, { x: X, y: Y, w, h, R, u } = frame(p), W = R % 180 ? h : w, H = R % 180 ? w : h, s = x.s, t = x.t / u;
  if (moved(x)) {
    const dx = x.e === "l" ? t : x.e === "r" ? W * (1 - s) - t : (W * (1 - s)) / 2, dy = x.e === "b" ? t : x.e === "t" ? H * (1 - s) - t : (H * (1 - s)) / 2;
    const [m, c] = R === 90 ? [[0, 1, -1, 0], [X + w, Y]] : R === 180 ? [[-1, 0, 0, -1], [X + w, Y + h]] : R === 270 ? [[0, -1, 1, 0], [X, Y + h]] : [[1, 0, 0, 1], [X, Y]], tx = c[0] * (1 - s) + m[0] * dx + m[2] * dy, ty = c[1] * (1 - s) + m[1] * dx + m[3] * dy;
    p.node.normalize(); const wrap = (ops) => C.register(P.PDFContentStream.of(C.obj({}), ops));
    p.node.wrapContentStreams(wrap([P.pushGraphicsState(), P.concatTransformationMatrix(s, 0, 0, s, tx, ty), P.rectangle(X, Y, w, h), P.clip(), P.endPath()]), wrap([P.popGraphicsState()])); // what lay outside the page stays unseen
    const list = (a) => a.asArray().map((v, i) => (C.lookup(v)?.asNumber?.() ?? 0) * s + (i % 2 ? ty : tx));
    for (const r of p.node.Annots()?.asArray() || []) {
      const d = C.lookup(r); if (!(d instanceof P.PDFDict)) continue;
      for (const k of ["Rect", "QuadPoints", "L", "Vertices", "CL"]) { const a = d.lookup(N(k)); if (a instanceof P.PDFArray) d.set(N(k), C.obj(list(a))); }
      const il = d.lookup(N("InkList")); if (il instanceof P.PDFArray) d.set(N("InkList"), C.obj(il.asArray().map((l) => C.obj(list(C.lookup(l))))));
    }
    for (const k of ["TrimBox", "BleedBox", "ArtBox", "Thumb"]) p.node.delete(N(k)); p.contentStream = undefined;
  }
  if (turn && x.turned) p.setRotation(P.degrees((R + x.ang) % 360));
}
async function boundPdf(bytes, pl, turn) { await L.lib(); const doc = await openLib(bytes); doc.getPages().forEach((p, i) => move(doc, p, pl[i], turn)); return saveBare(doc); }

/* ---------- The page ---------- */
function mount(root) {
  let f = null, me = 0, js = null, ps = [], frames = [], done = false, both, at = 0, pl = null, signed = false, leave = new Set(), bad = [], wrong = "", rtl = false; const pics = new Map();
  const m = meter({ stop: true }), out1 = el("div.plate.out", { hidden: true }), say1 = el("div", { role: "status" }), notes = el("div");
  const cv = el("canvas", { "aria-hidden": "true" }), hint = el("p.bnd-hint", { hidden: true }, "One side or both sides? Choose it under “Printed on”."), book = el("div.bnd-book", { role: "group", tabindex: "0", "aria-label": "The open book. Left and right arrow keys turn the pages." }, cv, hint), cap = el("div.bnd-cap"), where = el("span.bnd-where", { role: "status" });
  const prev = button("Back", () => turn(-1), ".ghost.small", { "aria-label": "Pages before" }), next = button("Next", () => turn(1), ".ghost.small", { "aria-label": "Next pages" });
  const how = choice("How is it bound?", Object.entries(KIND).map(([k, v]) => [k, v[0]]), "coil", (v) => { sp.value = KIND[v][1]; draw(); }), sides = choice("Printed on", [["one", "One side"], ["both", "Both sides"]], undefined, (v) => { both = v === "both"; warn.hidden = true; at = first(); draw(); }), warn = el("p.bad", { hidden: true, role: "alert" }, "Choose one side or both sides first. It decides which way the pages move.");
  const edge = choice("Bound at", [["l", "Left, like English and Hindi"], ["r", "Right, like Urdu and Arabic"], ["t", "Top"]], "l", () => { rtl = false; draw(); });
  const sp = el("input", { type: "text", inputmode: "decimal", autocomplete: "off", value: "12", oninput: () => draw() }), inch = el("span.small"), bump = (d) => { const v = read(); sp.value = String(min(50, max(3, (v > 0 ? round(v) : 12) + d))); draw(); }, read = () => { const t = sp.value.trim().replace(",", "."); return /^\d+(\.\d*)?$|^\.\d+$/.test(t) ? +t : NaN; };
  const spF = el("div.bnd-num", {}, field("Space at the bound edge, in mm", sp), el("div.tools", {}, button("1 mm less", () => bump(-1)), button("1 mm more", () => bump(1)))), over = choice("The back sides", [["yes", "Upright after turning a page over the top"], ["no", "Same way up as the front sides"]], "yes", () => draw());
  const tick = (id, l, s, on) => { const i = el("input", { type: "checkbox", id, checked: !!on, onchange: () => { if (i === cover) at = first(); draw(); } }); return [i, el("div.fld.ck", {}, el("label", { for: id }, l, el("small", {}, s)), i)]; }, [cover, coverF] = tick("bnd-cover", "First page is the cover, leave it as it is", "It is printed apart, so page 2 becomes a front side."), [spin, spinF] = tick("bnd-spin", "Turn wide pages the way they lie in the book", "Then the printer can not turn them the other way, with the space at the wrong edge.", true);
  const q = (t, ...k) => el("div.bnd-q", {}, el("h3", {}, t), ...k), sideQ = q("Printed on", sides.box, warn), edgeH = q("Bound at", edge.box), overQ = el("div", { hidden: true }, el("p.bnd-lab", {}, "The back sides"), over.box); edgeH.append(overQ);
  const more = el("details.plus", {}, el("summary", {}, "More ways to adjust"), coverF, spinF), set = el("div.bnd-set", {}, q("How is it bound?", how.box, el("p.small", {}, "Each choice sets the space below. These are usual numbers. Ask the shop: its machine decides how much is punched."), spF, inch), sideQ, edgeH, more);
  const see = el("div.bnd-see", {}, book, cap, el("div.tools.bnd-turn", {}, prev, where, next), say1, notes), ans = el("section.step.bnd", { hidden: true, "aria-label": "Your book" }, see, set), go = button("Make the file", () => make(), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), el("p.small.bnd-pc", {}, "In the print window choose 100%, not Fit."), m.box);
  const sh = shell(root, { label: "Choose a PDF", onfile: (x) => open(x) }); sh.plate.append(ans, bar); root.append(out1);
  const sig = () => [f?.id, how.value, sp.value.trim(), both, edge.value, over.value, cover.checked, spin.checked, [...leave].join()].join("~"); trackLate(out1, ans, sig);
  book.addEventListener("keydown", (e) => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (!d || e.altKey || e.ctrlKey || e.metaKey) return; e.preventDefault(); turn(edge.value === "r" ? -d : d); });

  async function open(x) {
    const my = ++me; f = x; js?.loadingTask.destroy(); js = null; ps = []; frames = []; done = false; both = undefined; at = 0; pl = null; signed = rtl = false; leave = new Set(); bad = []; pics.clear(); sides.set(undefined, true); edge.set("l", true); over.set("yes", true); how.set("coil", true); sp.value = "12"; cover.checked = false; spin.checked = true; warn.hidden = true;
    out1.hidden = ans.hidden = true; out1.replaceChildren(); put(notes); put(say1); bar.hidden = false; go.hidden = true;
    const old = () => { if (my !== me) throw Object.assign(new Error("a newer file"), { old: true }); };
    const ok = await job(m, null, async (say) => {
      say(0.02, "Opening the file"); await L.lib(); const doc = await openLib(x.bytes), N = L.pdf.PDFName.of; old(); const fr = doc.getPages().map(frame);
      for (const [, o] of doc.context.enumerateIndirectObjects()) if (o instanceof L.pdf.PDFDict && o.has(N("ByteRange")) && o.has(N("Contents"))) signed = true;
      const d = await openJs(x.bytes); old(); js = d; frames = fr; const n = d.numPages; ps = fr.map((q) => ({ W: (q.R % 180 ? q.h : q.w) * q.u, H: (q.R % 180 ? q.w : q.h) * q.u, m: null, tint: {} })); sideQ.hidden = n < 2; coverF.hidden = n < 2; if (n < 2) both = false;
      try { let t = ""; for (let i = 1; i <= min(3, n); i++) t += (await (await d.getPage(i)).getTextContent()).items.map((s) => s.str || "").join(" "); const l = t.match(/\p{L}/gu) || []; rtl = l.length > 20 && l.filter((c) => hasRtl(c)).length > l.length / 2; if (rtl) edge.set("r", true); } catch (e) { if (e?.name === "Stopped" || e?.name === "AbortError") throw e; console.warn(e); } old();
      ans.hidden = false; draw(); const c = el("canvas");
      for (let i = 0; i < n; i++) {
        say(0.05 + (0.95 * i) / n, `Looking at page ${num(i + 1)} of ${num(n)}`);
        try { const g = await d.getPage(i + 1); ps[i] = await measure(g, fr[i], c); } catch (e) { if (my === me && (e?.name === "Stopped" || e?.name === "AbortError")) throw e; old(); console.warn(e); bad.push(i); } old();
      } c.width = c.height = 0; return true;
    }, { say: "Stopped. The pages were not all looked at.", acts: [button("Look again", () => open(x))] });
    if (my !== me) return; if (!ok) { ans.hidden = true; return; } done = true; draw();
  }

  /* what lies open: [the side before the coil, the side after it], as page numbers. Bound at the right it is drawn the other way round. */
  const body = () => ps.length - (cover.checked ? 1 : 0), spreads = () => (both ? floor(body() / 2) + 1 : body()) + (cover.checked ? 1 : 0), first = () => (both && body() > 1 ? 1 : 0) + (cover.checked ? 1 : 0);
  const pair = (k) => { const c = cover.checked ? 1 : 0; if (c && !k) return [null, 0]; k -= c; if (!both) return [null, k + c]; const a = 2 * k - 1 + c, b = 2 * k + c; return [k ? a : null, b < ps.length ? b : null]; };
  function turn(d) { const v = min(spreads() - 1, max(0, at + d)); if (v === at) return; at = v; view(); }
  const show = (i) => { for (let k = 0; k < spreads(); k++) if (pair(k).includes(i)) at = k; view(); book.scrollIntoView({ block: "nearest" }); };
  function pic(i) {
    const p = pics.get(i); if (p) { pics.delete(i); pics.set(i, p); return p.c; } const my = me, d = js; if (!d) return null; const e = { c: null }; pics.set(i, e); while (pics.size > 12) pics.delete(pics.keys().next().value);
    d.getPage(i + 1).then((g) => render(g, ps[i].W > ps[i].H ? { width: 1100 } : { height: 1100 })).then((c) => { e.c = c; if (my === me) paint(); }).catch((x) => { if (my === me) console.warn(x); }); return null;
  }
  const opts = (b) => ({ space: read(), both: b, at: edge.value, over: over.value === "yes", cover: cover.checked, leave });
  const word = () => KIND[how.value][2];
  /** What the numbers mean, in words. past: for the result. */
  function story(p, past) {
    const on = p.filter(moved), res = [], mid = (l) => { const v = l.map(step).sort((a, b) => a - b); return v[floor(v.length / 2)]; }, F = on.filter((x) => !x.back), B = on.filter((x) => x.back), a = F.length ? mid(F) : 0, b = B.length ? mid(B) : 0, live = p.filter((x) => !x.still), all = on.length === live.length, away = ` away from the ${word()}`, v = past ? "Moved" : "Moves";
    if (both && F.length && B.length) res.push(abs(a - b) < 0.6 ? `${v} ${mm(max(a, b))}${past ? (edge.value === "t" && over.value === "no" ? "" : " in turn") : `${away}, ${edge.value === "t" ? (over.value === "yes" ? "down on front sides and up on back sides" : "down on every page") : `to the ${edge.value === "l" ? "right" : "left"} on front sides and to the ${edge.value === "l" ? "left" : "right"} on back sides`}`}.` : `Front sides ${past ? "moved" : "move"} ${mm(a)}, back sides ${mm(b)}${past ? "" : `, each${away}`}.`);
    else if (both && on.length) res.push(`${F.length ? "Front" : "Back"} sides ${past ? "moved" : "move"} ${mm(a || b)}${past ? "" : away}. ${F.length ? "Back" : "Front"} sides have room and ${past ? "stayed" : "stay"} as they are.`);
    else if (on.length) res.push(`${all ? v : `${nums(on.map((x) => x.i))} ${past ? "moved" : on.length === 1 ? "moves" : "move"}`} ${mm(a)}${past ? "" : away}.`);
    const s = on.filter((x) => x.s < 0.995), pc = (x) => max(1, round((1 - x.s) * 100)); if (s.length) { const l = s.map(pc), lo = min(...l), hi = max(...l), one = s.length === 1; res.push(`${s.length === live.length && live.length > 1 ? "All pages" : nums(s.map((x) => x.i))} ${past ? (one ? "was" : "were") : one ? "is" : "are"} made ${lo === hi ? lo : `${lo} to ${hi}`}% smaller, because the print is too wide to move only.`.replace("too wide", /[tb]/.test(s[0].e) ? "too high" : "too wide")); }
    return res;
  }
  function draw() {
    if (!ps.length) return; const v = read(), low = ps.length ? min(...ps.map((p) => min(p.W, p.H))) : 0; wrong = !(v >= 0) ? "Type the space in mm, in numbers only." : v > 50 ? "That is more than 50 mm. Type a smaller number." : done && v > low / 3 ? `That is too much for a page ${mm(low)} wide. Type a smaller number.` : v < 3 ? "Type 3 mm or more." : ""; sp.setAttribute("aria-invalid", String(!!wrong)); inch.textContent = wrong ? "" : `${mm(v)} is ${num(v / 25.4, 2)} in.`; at = min(at, spreads() - 1); overQ.hidden = !(edge.value === "t" && both); go.hidden = true;
    if (wrong) { put(say1, el("p.bad", {}, wrong)); put(notes); out1.late?.(); return; }
    pl = plan(ps, opts(!!both)); view(); if (!done) { put(say1); put(notes); return; }
    // Not answered yet: it may be that nothing has to move either way.
    const two = both == null ? plan(ps, opts(true)) : pl, lies = [...pl, ...two].filter((x) => !x.still), idle = ![...pl, ...two].some(moved), a = lies.length ? min(...lies.map((x) => x.m)) : 0, turned = pl.filter((x) => x.turned && !(cover.checked && x.i === 0)), full = pl.filter((x) => x.runs && !(cover.checked && x.i === 0) && (moved(x) || leave.has(x.i))), scans = full.filter((x) => ps[x.i].scan), ink = full.filter((x) => !ps[x.i].scan), has = (l, x, y) => (l.length === 1 ? x : y), tiny = pl.filter((x) => x.s < 0.85), ed = both || both == null && ps.length > 1 || turned.length ? "bound edge" : `${NAME[edge.value]} edge`;
    spinF.hidden = !turned.length;
    put(say1, !lies.length ? el("p.note", {}, el("b", {}, leave.size || cover.checked ? "All pages stay as they are." : bad.length ? "The pages could not be looked at." : "No print was found on these pages.")) : idle ? el("p.note", {}, `The print stands ${lies.length > 1 ? "at least " : ""}${mm(near(a))} from the ${ed}. With ${mm(v)} for the ${word()}, ${mm(max(0, near(a) - v))} stay white. `, el("b", {}, "Nothing needs to move."), " Print the file as it is.")
      : el("p", {}, a < EDGE ? `The print goes up to the ${ed}. ` : `The print stands ${lies.length > 1 && abs(a - max(...lies.map((x) => x.m))) > 1 ? "only " : ""}${mm(a)} from the ${ed}${lies.length > 1 ? " where it is nearest" : ""}. `, both == null ? el("b", {}, "Choose one side or both sides to see how the pages move.") : el("b", {}, story(pl).join(" "))));
    const leaver = (l) => { const off = l.every((x) => leave.has(x.i)); return button(off ? `Move ${has(l, `page ${num(l[0].i + 1)}`, "them")} after all` : `Leave ${has(l, `page ${num(l[0].i + 1)}`, `these ${num(l.length)} pages`)} as ${has(l, "it is", "they are")}`, () => { l.forEach((x) => (off ? leave.delete(x.i) : leave.add(x.i))); draw(); notes.querySelector(".bnd-leave")?.focus(); out1.late?.(); }, ".ghost.small.bnd-leave", {}); }, look = (l) => ps.length > 2 && button(`Show page ${num(l[0].i + 1)}`, () => show(l[0].i)), odd = pl.filter((x) => x.s < 1 && !x.runs), some = odd.length > 0 && odd.length <= few(ps.length);
    const kinds = new Set(ps.map((p) => [min(p.W, p.H), max(p.W, p.H)].map((x) => round(x / 2)).join()));
    put(notes, !idle && both != null && [some && el("div.tools", {}, look(odd)),
      ink.length > 0 && el("div.note", {}, el("p", {}, `${nums(ink.map((x) => x.i))} ${has(ink, "has", "have")} colour or print up to the edge. ${ink.every((x) => leave.has(x.i)) ? `${has(ink, "It stays", "They stay")} as ${has(ink, "it is", "they are")}, and the holes go through it.` : `A white strip will show at the ${word()}.`}`), el("div.tools", {}, leaver(ink), look(ink))),
      scans.length > 0 && el("div.note", {}, el("p", {}, `${nums(scans.map((x) => x.i))} ${has(scans, "looks like a scan", "look like scans")}. The space was measured from the edge of the page.`), el("div.tools", {}, leaver(scans))),
      tiny.length > 0 && el("p.note", {}, `The letters on ${nums(tiny.map((x) => x.i)).toLowerCase()} become clearly smaller. Less space at the bound edge keeps them larger.`), signed && el("p.note", {}, "This file is signed with a certificate. Moving the pages ends that signature.")],
      rtl && edge.value === "r" && el("p", {}, "The text is read from the right, so “Right” was chosen. You can change it."), turned.length > 0 && el("p", {}, `${nums(turned.map((x) => x.i))} ${has(turned, "lies", "lie")} turned in the book. Turn the book to read ${has(turned, "it", "them")}.`), kinds.size > 1 && el("p", {}, "The pages have different sizes. Each size is moved by itself."), bad.length > 0 && el("p.note", {}, `${nums(bad)} could not be drawn, so ${bad.length === 1 ? "it stays as it is" : "they stay as they are"}.`));
    go.hidden = idle; bar.querySelector(".bnd-pc").hidden = false; out1.late?.();
  }
  /** Captions and buttons for the pages that lie open, then the picture. */
  function view() {
    if (!pl) return; const [a, b] = pair(at), t = (i) => { const x = pl[i]; return el("div", {}, el("b", {}, `Page ${num(i + 1)}`), el("span", {}, cover.checked && !i ? "The cover, not moved" : !done ? "" : !ps[i].m ? (bad.includes(i) ? "Not measured" : "Empty") : `${mm(floor(white(x) * 10 + 0.5) / 10)} white at the ${word()}${x.s < 0.995 ? `, ${max(1, round((1 - x.s) * 100))}% smaller` : ""}`)); };
    const l = [a == null ? el("div", {}, el("span", {}, both == null || (cover.checked && !at) ? "" : both ? "" : "Empty back side")) : t(a), b == null ? el("div") : t(b)]; if (edge.value === "r") l.reverse(); put(cap, l); cap.classList.toggle("one", edge.value === "t");
    where.textContent = `${[a, b].filter((x) => x != null).map((x) => num(x + 1)).join(" and ")} of ${num(ps.length)}`; prev.disabled = at < 1; next.disabled = at >= spreads() - 1; prev.parentNode.hidden = spreads() < 2; paint();
  }
  function paint() {
    if (!pl || !book.clientWidth) return; const st = getComputedStyle(book), bw = book.clientWidth - 2 * parseFloat(st.paddingLeft), top = edge.value === "t", gap = 5, [a, b] = pair(at), two = edge.value === "r" ? [b, a] : [a, b], size = (i) => { const x = i == null ? null : pl[i], p = x ? ps[i] : pl.like; return x ? (x.turned ? [p.H, p.W] : [p.W, p.H]) : [0, 0]; };
    const blank = size(two[0] ?? two[1]), Z = two.map((i) => (i == null ? blank : size(i))), w = top ? max(Z[0][0], Z[1][0]) : Z[0][0] + Z[1][0] + gap, h = top ? Z[0][1] + Z[1][1] + gap : max(Z[0][1], Z[1][1]), k = min((bw - 2) / w, max(300, min(innerHeight * 0.66, 640)) * (top ? 1.15 : 1) / h), d = min(3, max(2, devicePixelRatio || 1)), CW = w * k + 2, CH = h * k + 2, g = cv.getContext("2d");
    cv.width = round(CW * d); cv.height = round(CH * d); cv.style.width = CW + "px"; cv.style.height = CH + "px"; g.setTransform(d * k, 0, 0, d * k, d, d); const line = 1 / k, spine = top ? Z[0][1] + gap / 2 : Z[0][0] + gap / 2, v = read();
    two.forEach((i, n) => {
      const [zw, zh] = Z[n], x = top ? (w - zw) / 2 : n ? w - zw : 0, y = top ? (n ? h - zh : 0) : (h - zh) / 2; if (i == null && (both || (cover.checked && !at))) return; // nothing lies there
      g.save(); g.translate(x + zw / 2, y + zh / 2); g.fillStyle = "#fff"; if (i == null) g.globalAlpha = 0.55; g.fillRect(-zw / 2, -zh / 2, zw, zh); g.globalAlpha = 1;
      if (i != null) { const p = ps[i], q = pl[i], c = pic(i), { s, t, e } = q; g.save(); g.beginPath(); g.rect(-zw / 2, -zh / 2, zw, zh); g.clip(); g.rotate(((q.ang + (top && q.back && over.value === "no" ? 180 : 0)) * Math.PI) / 180); g.translate(-p.W / 2, -p.H / 2); g.translate(e === "l" ? t : e === "r" ? p.W * (1 - s) - t : (p.W * (1 - s)) / 2, e === "t" ? t : e === "b" ? p.H * (1 - s) - t : (p.H * (1 - s)) / 2); g.scale(s, s); if (c) { g.imageSmoothingQuality = "high"; g.drawImage(c, 0, 0, p.W, p.H); } g.restore(); }
      if (i != null && v < 60 && !(cover.checked && !i)) { g.fillStyle = "rgba(37,70,232,.13)"; g.strokeStyle = "#2546E8"; g.lineWidth = 1.5 * line; g.setLineDash([4 * line, 4 * line]); g.beginPath(); if (top) { const Y = n ? -zh / 2 : zh / 2 - v; g.fillRect(-zw / 2, Y, zw, v); const q = n ? Y + v : Y; g.moveTo(-zw / 2, q); g.lineTo(zw / 2, q); } else { const X = n ? -zw / 2 : zw / 2 - v; g.fillRect(X, -zh / 2, v, zh); const q = n ? X + v : X; g.moveTo(q, -zh / 2); g.lineTo(q, zh / 2); } g.stroke(); g.setLineDash([]); }
      g.strokeStyle = "#8a8f98"; g.lineWidth = line; g.strokeRect(-zw / 2, -zh / 2, zw, zh); g.restore();
    });
    // The binding, over both pages. Only a picture of it: each machine has its own holes.
    const solo = both && two.includes(null), lone = solo || (cover.checked && !at); if (!(cover.checked && !at)) {
      const len = top ? max(...Z.map((z) => z[0])) : max(...Z.map((z) => z[1])), pt = (o, a) => (top ? [a, spine + o] : [spine + o, a]), kind = how.value, bar = (o1, o2, a, wd, c) => { g.strokeStyle = c; g.lineWidth = wd; g.lineCap = "round"; g.beginPath(); g.moveTo(...pt(o1, a)); g.lineTo(...pt(o2, a)); g.stroke(); }, dot = (o, a, r) => { g.fillStyle = "#3c414b"; g.beginPath(); g.arc(...pt(o, a), r, 0, 7); g.fill(); };
      const L1 = lone && two[0] == null ? 0 : 1, R1 = lone && two[1] == null ? 0 : 1, arcs = (l, o, r, wd) => l.forEach((a) => { if (L1) dot(-o, a, r); if (R1) dot(o, a, r); bar(L1 ? -o : 0, R1 ? o : 0, a, wd, "#5d6470"); bar(L1 ? -o : 0, R1 ? o : 0, a - wd * 0.2, wd * 0.35, "#c9ced6"); });
      if (kind === "coil") { const n = round((len - 14) / 9), z = (len - 14) / n; arcs(Array.from({ length: n + 1 }, (_, i) => 7 + i * z), gap / 2 + 4.5, 1.7, 1.7); } else if (kind === "rings") arcs(abs(len - 279) < 4 ? [len / 2 - 108, len / 2, len / 2 + 108] : len > 170 ? [len / 2 - 40, len / 2 + 40] : [len / 2 - 35, len / 2 + 35], gap / 2 + 11, 3, 3);
      else if (kind === "staples") [0.12, 0.5, 0.88].forEach((q) => { for (const o of [L1 && -(gap / 2 + 5), R1 && gap / 2 + 5]) if (o) { g.strokeStyle = "#5d6470"; g.lineWidth = 1.4; g.lineCap = "round"; g.beginPath(); g.moveTo(...pt(o, len * q - 6)); g.lineTo(...pt(o, len * q + 6)); g.stroke(); } });
      else { const r = gap / 2 + 9, s = top ? g.createLinearGradient(0, spine - r, 0, spine + r) : g.createLinearGradient(spine - r, 0, spine + r, 0); s.addColorStop(0, "rgba(40,44,52,0)"); s.addColorStop(0.5, "rgba(40,44,52,.75)"); s.addColorStop(1, "rgba(40,44,52,0)"); g.fillStyle = s; const A = L1 ? r : gap / 2, B = R1 ? r : gap / 2; if (top) g.fillRect(0, spine - A, len, A + B); else g.fillRect(spine - A, 0, A + B, len); }
    }
    hint.hidden = both != null; if (!hint.hidden) { const n = two[0] == null ? 0 : 1, off = cv.offsetLeft, [zw, zh] = Z[n]; Object.assign(hint.style, { left: `${off + (top ? 0 : n ? (w - zw) * k : 0)}px`, top: `${cv.offsetTop + (top && n ? (h - zh) * k : 0)}px`, width: `${(top ? zw : zw - 6) * k}px`, height: `${(top ? zh - 6 : zh) * k}px` }); }
  }
  async function make() {
    if (wrong) { sp.focus(); return; } if (both == null) { warn.hidden = false; sideQ.scrollIntoView({ block: "center" }); sides.box.querySelector("button").focus({ preventScroll: true }); return; }
    const my = me, x = f, p = pl, s = sig(), two = both, cov = cover.checked, n = ps.length, turned = p.filter((q) => q.turned && !(cov && !q.i)), t = spin.checked && turned.length > 0, tint = p.some((q) => moved(q) && ps[q.i].tint[OPP[q.e]]), long = /[lr]/.test(edge.value) !== p.land, flip = edge.value === "t" && over.value === "no" ? !long : long, text = story(p, true); out1.hidden = true;
    const b = await job(m, go, async (say) => { say(0.2, "Moving the pages"); return boundPdf(x.bytes, cov ? p.map((q) => (q.i ? q : { ...q, turned: false })) : p, t); }); if (!b || my !== me) return; out1.used = s;
    const stay = p.filter((q) => leave.has(q.i) && !(cov && !q.i));
    results(out1, [out(`${stem(x.name)}, for binding.pdf`, b)], { did: "Margin for binding", note: [`${many(n, "page")}, ${n > 1 ? `${two ? "both sides" : "one side"}, ` : ""}bound at the ${NAME[edge.value]}.`, ...text, stay.length > 0 && `${nums(stay.map((q) => q.i))} ${stay.length === 1 ? "was" : "were"} left as ${stay.length === 1 ? "it is" : "they are"}.`, !tint && "Nothing was cut off.", t && `${nums(turned.map((q) => q.i))} ${turned.length === 1 ? "was" : "were"} turned to lie as in the book.`, cov && n > 1 && `Print page 1 by itself, then ${n > 2 ? `pages 2 to ${num(n)}` : "page 2"}${two ? " on both sides" : ""}.`, `In the print window choose 100%, not Fit${two ? `, and for both sides “flip on ${flip ? "long" : "short"} edge”` : ""}.`, "Print two sheets first and look."].filter(Boolean).slice(0, n > 3 ? undefined : -1).join(" ") });
  }
  let raf; new ResizeObserver(() => { cancelAnimationFrame(raf); raf = requestAnimationFrame(paint); }).observe(book);
  return sh.dz;
}
export default { "binding-margin": { mount } };
