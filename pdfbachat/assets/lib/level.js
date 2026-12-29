// "Straighten scans": measures how far each scanned page leans (lean.js) and turns the content of the page back. The scan inside stays as it is, and words behind it turn with it. Pages with real letters, straight pages and pages that are not clear are left alone.
// All turns are in degrees, more than 0 like the hands of a clock. The picture on the page and the PDF use the same numbers: turn, size, and the colours of the corners. Look: level.css.
import { L, el, openLib, openJs, render, drawn, canvasOf, toBlob, breadth, out, stem } from "./core.js";
import { results, trackLate, handTo, toast, field } from "./ui.js";
import { shell, button, choice, job, meter, put, tool, BASE } from "./kit.js";
import { isBlank, saveBare } from "./ops-pages.js";
import { lean } from "./lean.js";

const { min, max, round, abs, cos, sin, PI } = Math, LEAST = 0.3, MOST = 15, SURE = 0.5, WIDE = "(min-width:900px)";
const num = (n, d = 0) => n.toLocaleString(undefined, { maximumFractionDigits: d }), many = (n, w) => `${num(n)} ${w}${n === 1 ? "" : "s"}`, tenth = (a) => round(abs(a) * 10) / 10, deg = (a) => `${num(tenth(a), 1)} degree${tenth(a) === 1 ? "" : "s"}`, side = (a) => (a > 0 ? "right" : "left");
const names = (l) => l.map((p) => p.i + 1).reduce((r, n) => { const e = r[r.length - 1]; if (e && n === e[1] + 1) e[1] = n; else r.push([n, n]); return r; }, []).flatMap(([a, b]) => (b === a + 1 ? [num(a), num(b)] : [a === b ? num(a) : `${num(a)} to ${num(b)}`])).join(", ");
const Page = (l) => `${l.length === 1 ? "Page" : "Pages"} ${names(l)}`, page = (l) => Page(l).toLowerCase(), it = (l, a, b) => (l.length === 1 ? a : b);

/* ---------- Looking at a page ---------- */
/** Real letters, or a picture of them? {kind: text | scan | open (no letters and no picture over the page), hidden: words stand behind the scan, over: letters are printed on the scan}. */
async function kindOf(pg) {
  const n = breadth((await pg.getTextContent()).items.map((i) => i.str || "").join("").replace(/\s/g, "")), d = await drawn(pg), v = pg.getViewport({ scale: 1 }), A = v.width * v.height, part = d.pics.map((p) => ((p.x2 - p.x) * (p.y2 - p.y)) / A), cover = max(0, ...part, min(1, part.reduce((a, b) => a + b, 0)));
  if (cover < 0.55) return { kind: n < 12 ? "open" : "text", hidden: false, over: n > 0 };
  const len = (l) => l.reduce((a, x) => a + breadth(x.s.replace(/\s/g, "")), 0), all = len(d.ink), seen = len(d.ink.filter((x) => !x.hidden)), r = { kind: "scan", hidden: n > 0 && all > seen, over: seen > 0 }; if (seen <= 200) return r;
  // Letters that are not marked as hidden may still lie under the picture. Then the page looks the same without them.
  const [a, b] = [await render(pg, { width: 600 }), await render(pg, { width: 600, noText: true })].map((c) => c.getContext("2d").getImageData(0, 0, c.width, c.height).data); let off = 0; for (let i = 0; i < a.length; i += 4) if (abs(a[i + 1] - b[i + 1]) > 40) off++;
  return off > a.length / 4 / 1500 ? { ...r, kind: "text" } : { ...r, hidden: true, over: false };
}
/** The colour of the paper near each corner, for what comes to light when the page turns: [left top, right top, left bottom, right bottom]. A dark edge of the scanner is not paper. */
function papers(c) {
  const g = c.getContext("2d"), W = c.width, H = c.height, pick = (x, y, w, h) => { const d = g.getImageData(round(x), round(y), max(1, round(w)), max(1, round(h))).data, l = []; for (let i = 0; i < d.length; i += 20) { const k = i - (i % 4); l.push([d[k] * 77 + d[k + 1] * 151 + d[k + 2] * 28, k]); } l.sort((a, b) => a[0] - b[0]); const m = l.slice(l.length * 0.6 | 0, (l.length * 0.8 | 0) + 1), s = [0, 1, 2].map((j) => round(m.reduce((a, [, k]) => a + d[k + j], 0) / m.length)); return { s, l: s[0] * 0.3 + s[1] * 0.59 + s[2] * 0.11 }; };
  const all = pick(0, 0, W, H), w = W * 0.1, h = H * 0.08; return [[0.012, 0.012], [0.888, 0.012], [0.012, 0.908], [0.888, 0.908]].map(([x, y]) => pick(x * W, y * H, w, h)).map((p) => (p.l < all.l - 60 ? all.s : p.s));
}
/** Small tiles over the whole page that go from the colour of one corner to the next without a step: [x, y, w, h, colour], from the left top. Each reaches under the next, so that no gap shows. */
const tiles = (t, W, H, N = 12) => Array.from({ length: N * N }, (_, i) => { const a = i % N, b = (i / N) | 0, u = a / (N - 1), v = b / (N - 1), x = (a * W) / N, y = (b * H) / N; return [x, y, min(W - x, W / N + 1), min(H - y, H / N + 1), [0, 1, 2].map((j) => round((t[0][j] * (1 - u) + t[1][j] * u) * (1 - v) + (t[2][j] * (1 - u) + t[3][j] * u) * v))]; });
/** What is known of a page: {st, a: how far it leans, W, H, box, tint, hidden, down, url: a small picture}. st: lean, straight, unsure, much, parts, text, blank. */
async function look(pg, cv) {
  const v = pg.getViewport({ scale: 1 }), r = { W: v.width, H: v.height, a: 0, box: [], tint: null, ...(await kindOf(pg)) }; if (r.kind === "text") return { ...r, st: "text" };
  const c = await render(pg, { ...(v.height > v.width ? { height: 1400 } : { width: 1400 }), canvas: cv, noText: r.over }), m = lean(c); r.box = m.box; r.a = m.angle; r.down = m.down; r.tint = papers(c);
  r.st = m.sure < SURE ? (!m.box.length || isBlank(c, "normal") ? "blank" : "unsure") : abs(m.angle) < LEAST ? "straight" : abs(m.angle) > MOST ? "much" : "lean";
  if (v.width > v.height * 1.15 && r.st !== "blank") { // Two pages on one scan may lean each in its own way
    const w = c.width >> 1, [a, b] = [0, w].map((x) => { const h = el("canvas", { width: w, height: c.height }); h.getContext("2d").drawImage(c, -x, 0); const q = lean(h); h.width = 0; return q; }); if (min(a.sure, b.sure) >= SURE && abs(a.angle - b.angle) > 0.8) { r.st = "parts"; r.two = [a.angle, b.angle]; }
  }
  if (!/straight|blank/.test(r.st)) { const k = 320 / max(c.width, c.height) * (c.height > c.width ? 1.3 : 1), s = canvasOf(c, c.width * k, c.height * k); r.url = URL.createObjectURL(await toBlob(s, "image/jpeg", 0.72)); s.width = 0; }
  return r;
}
/** How large the content can stay when it turns by t, so that nothing printed runs off the page. 1: as it is. */
function fit({ W, H, box }, t) {
  const c = cos((t * PI) / 180), s = sin((t * PI) / 180); let k = 1; for (const [x, y] of box) { const u = (x - 0.5) * W, v = (y - 0.5) * H, X = abs(u * c - v * s), Y = abs(u * s + v * c); if (X > W / 2) k = min(k, W / 2 / X); if (Y > H / 2) k = min(k, H / 2 / Y); }
  return k > 0.998 ? 1 : max(0.8, k * 0.985);
}
const less = (k) => max(1, round((1 - k) * 100));

/* ---------- The file ---------- */
/** Turns what page p shows by t degrees around its middle, k times as large, its notes and links too. tint: from papers(). */
function turnPage(doc, p, t, k, tint) {
  const P = L.pdf, N = P.PDFName.of, C = doc.context, q = p.getCropBox(), m = p.getMediaBox(), X = max(q.x, m.x), Y = max(q.y, m.y), w = min(q.x + q.width, m.x + m.width) - X, h = min(q.y + q.height, m.y + m.height) - Y, R = ((p.getRotation().angle % 360) + 360) % 360, W = R % 180 ? h : w, H = R % 180 ? w : h;
  const c = k * cos((-t * PI) / 180), s = k * sin((-t * PI) / 180), mx = X + w / 2, my = Y + h / 2, M = [c, s, -s, c, mx - c * mx + s * my, my - s * mx - c * my], at = (x, y) => [M[0] * x + M[2] * y + M[4], M[1] * x + M[3] * y + M[5]];
  const view = R === 90 ? [0, 1, -1, 0, X + w, Y] : R === 180 ? [-1, 0, 0, -1, X + w, Y + h] : R === 270 ? [0, -1, 1, 0, X, Y + h] : [1, 0, 0, 1, X, Y], fill = tiles(tint, W, H).flatMap(([x, y, a, b, v]) => [P.setFillingRgbColor(...v.map((x) => x / 255)), P.rectangle(x, H - y - b, a, b), P.fill()]);
  p.node.normalize(); const wrap = (ops) => C.register(P.PDFContentStream.of(C.obj({}), ops));
  p.node.wrapContentStreams(wrap([P.pushGraphicsState(), P.concatTransformationMatrix(...view), ...fill, P.popGraphicsState(), P.pushGraphicsState(), P.concatTransformationMatrix(...M), P.rectangle(X, Y, w, h), P.clip(), P.endPath()]), wrap([P.popGraphicsState()])); // what lay outside the page stays unseen
  const vals = (a) => a.asArray().map((v) => C.lookup(v)?.asNumber?.() ?? 0), pts = (a) => { const v = vals(a), r = []; for (let i = 0; i + 1 < v.length; i += 2) r.push(...at(v[i], v[i + 1])); return r; };
  for (const r of p.node.Annots()?.asArray() || []) {
    const d = C.lookup(r), rect = d instanceof P.PDFDict && d.lookup(N("Rect")); if (!(rect instanceof P.PDFArray)) continue; const [a, b, e, f] = vals(rect), kind = String(d.lookup(N("Subtype"))), level = /^\/(Link|Text|Widget|FileAttachment|Sound|Popup)$/.test(kind); // these have no angle: only their place moves
    if (level) { const [x, y] = at((a + e) / 2, (b + f) / 2), u = (abs(e - a) * k) / 2, v = (abs(f - b) * k) / 2; d.set(N("Rect"), C.obj([x - u, y - v, x + u, y + v])); }
    else { const l = [at(a, b), at(e, b), at(a, f), at(e, f)], xs = l.map((x) => x[0]), ys = l.map((x) => x[1]); d.set(N("Rect"), C.obj([min(...xs), min(...ys), max(...xs), max(...ys)])); spin(d); }
    for (const n of ["QuadPoints", "L", "Vertices", "CL"]) { const v = d.lookup(N(n)); if (v instanceof P.PDFArray) d.set(N(n), C.obj(pts(v))); }
    const il = d.lookup(N("InkList")); if (il instanceof P.PDFArray) d.set(N("InkList"), C.obj(il.asArray().map((l) => C.obj(pts(C.lookup(l))))));
  }
  /** The look of a note is a small drawing of its own. A copy of it is turned, as other notes may share it. */
  function spin(d) {
    const ap = d.lookup(N("AP")); if (!(ap instanceof P.PDFDict)) return; const c1 = c / k, s1 = s / k;
    const one = (o) => { const f = C.lookup(o); if (!f?.dict) return o; const g = f.dict.clone(C), o0 = g.lookup(N("Matrix")), [a, b, c2, d2, e, h] = o0 instanceof P.PDFArray ? vals(o0) : [1, 0, 0, 1, 0, 0], v = (x, y) => [x * c1 - y * s1, x * s1 + y * c1]; g.set(N("Matrix"), C.obj([...v(a, b), ...v(c2, d2), ...v(e, h)])); return C.register(P.PDFRawStream.of(g, f.contents ?? f.getContents())); };
    const nap = C.obj({}); for (const [n, o] of ap.entries()) { const v = C.lookup(o); if (v instanceof P.PDFDict) { const st = C.obj({}); for (const [x, y] of v.entries()) st.set(x, one(y)); nap.set(n, st); } else nap.set(n, one(o)); } d.set(N("AP"), nap);
  }
  p.node.delete(N("Thumb")); p.contentStream = undefined;
}

/* ---------- The page ---------- */
function mount(root) {
  let f = null, me = 0, js = null, ps = [], done = false, signed = false, cur = null, more = false, was = false, shot = null; const wide = matchMedia(WIDE);
  const m = meter({ stop: true }), out1 = el("div.plate.out", { hidden: true }), say1 = el("div.lv-say", { role: "status" }), notes = el("div.lv-notes"), list = el("ul.lv-list"), pane = el("section.lv-one", { hidden: true, "aria-label": "The chosen page" }), hold = el("div.lv-hold");
  const go = button("Straighten", () => make(), ""), ans = el("section.step.lv", { hidden: true, "aria-label": "Your pages" }, say1, el("div.lv-two", {}, el("div.lv-left", {}, list), hold), notes), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, go), m.box);
  const sh = shell(root, { label: "Choose a PDF", onfile: (x) => open(x) }); sh.plate.append(ans, bar); root.append(out1);
  const turn = (p) => (p.left ? 0 : p.hand ?? (p.st === "lean" ? -p.a : 0)), size = (p) => (turn(p) ? fit(p, turn(p)) : 1), turning = () => ps.filter((p) => p && turn(p)), of = (st) => ps.filter((p) => p?.st === st), listed = () => ps.filter((p) => p && (p.st === "lean" || p.hand || (more && /unsure|much|parts/.test(p.st))));
  trackLate(out1, ans, () => [f?.id, ...turning().map((p) => `${p.i}:${turn(p)}`)].join());

  /* one page */
  const cv = el("canvas", { role: "img" }), grid = el("i.lv-grid", { "aria-hidden": "true" }), pic = el("div.lv-pic", {}, cv, grid), title = el("h3"), what = el("p", { role: "status" }), amount = el("input", { type: "range", min: -MOST, max: MOST, step: 0.1, oninput: () => byHand(+amount.value) }), amountF = field("Turn it by hand", amount, "The arrow keys move it by 0.1 degrees.");
  const view = choice("What the picture shows", [["now", "After"], ["was", "Before"]], "now", (v) => { was = v === "was"; paint(); }), nudge = (d) => byHand(round((turn(cur) + d) * 10) / 10), leave = button("", () => { cur.left = !cur.left; changed(); }), prev = button("Page before", () => step(-1)), next = button("Next page", () => step(1)), shut = button("Close", () => { const p = cur; choose(null); p.card?.querySelector("button").focus(); });
  pane.append(el("div.lv-head", {}, title, shut), what, el("div.lv-view", {}, view.box, el("span.small", {}, "Or hold the picture to see how it was.")), pic, amountF, el("div.tools", {}, button("Turn left 0.1", () => nudge(-0.1), ".ghost.small", { "aria-label": "Turn left by 0.1 degrees" }), button("Turn right 0.1", () => nudge(0.1), ".ghost.small", { "aria-label": "Turn right by 0.1 degrees" }), leave), el("div.tools.lv-step", {}, prev, next));
  const press = (on) => { was = on || view.value === "was"; paint(); }; pic.addEventListener("pointerdown", (e) => { if (!e.button) press(true); }); for (const e of ["pointerup", "pointercancel", "pointerleave"]) pic.addEventListener(e, () => press(false)); pic.addEventListener("contextmenu", (e) => e.preventDefault());
  pane.addEventListener("keydown", (e) => { if (e.key === "Escape" && !wide.matches) { e.stopPropagation(); shut.click(); } });
  const byHand = (v) => { cur.hand = max(-MOST, min(MOST, v)); cur.left = false; changed(); }, step = (d) => { const l = listed(), p = l[l.indexOf(cur) + d]; if (p) { choose(p); p.card?.scrollIntoView({ block: "nearest" }); if (!wide.matches) pane.scrollIntoView({ block: "nearest" }); } };
  function changed() { tell(cur); card(cur); draw(); paint(); }
  function tell(p) {
    const t = turn(p), k = size(p), l = listed(), i = l.indexOf(p); title.textContent = `Page ${num(p.i + 1)}`; what.replaceChildren(...[p.st === "lean" ? `It leans ${deg(p.a)} to the ${side(p.a)}. ` : p.st === "much" ? `It seems to lean ${deg(p.a)} to the ${side(p.a)}. ` : p.st === "parts" ? `Its left half leans ${deg(p.two[0])} to the ${side(p.two[0])}, its right half ${deg(p.two[1])} to the ${side(p.two[1])}. ` : "How far it leans is not clear. ", el("b", {}, t ? `${p.hand != null ? "Set by hand: turned" : "Turned"} ${deg(t)} to the ${side(t)}.` : "Left as it is."), k < 1 ? ` Made ${less(k)}% smaller, so that nothing is cut off.` : ""]);
    amount.value = t; amount.setAttribute("aria-valuetext", t ? `${deg(t)} to the ${side(t)}` : "not turned"); leave.textContent = p.left ? "Straighten this page after all" : "Leave this page as it is"; leave.hidden = !p.left && !t; prev.disabled = i <= 0; next.disabled = i < 0 || i >= l.length - 1; prev.parentNode.hidden = l.length < 2; cv.setAttribute("aria-label", `Page ${num(p.i + 1)}, ${view.value === "was" || !t ? "as it was" : "turned"}`);
  }
  function choose(p) {
    if (cur?.card) cur.card.firstChild.setAttribute("aria-expanded", "false"); cur = p; pane.hidden = !p; place(); if (!p) return; p.card?.firstChild.setAttribute("aria-expanded", "true"); was = false; view.set("now", true); tell(p); paint();
    if (shot?.i !== p.i) { const my = me, s = (shot = { i: p.i, c: null }); js?.getPage(p.i + 1).then((g) => render(g, p.W > p.H ? { width: 1200 } : { height: 1300 })).then((c) => { s.c = c; if (my === me && shot === s) paint(); }).catch((e) => { if (my === me) console.warn(e); }); }
  }
  /** Beside the pages where there is room, else below the row of the page that was tapped. */
  function place() {
    list.querySelector(".lv-in")?.remove(); if (!cur || wide.matches || !cur.card?.isConnected) { hold.append(pane); hold.hidden = !cur; return; }
    const l = [...list.children], top = cur.card.offsetTop; let e = cur.card; for (const x of l.slice(l.indexOf(e))) if (x.offsetTop === top) e = x; else break; e.after(el("li.lv-in", {}, pane)); hold.hidden = true;
  }
  wide.addEventListener("change", () => { if (cur) { place(); paint(); } else if (wide.matches && done) first(); });
  function paint() {
    const p = cur, c = shot?.i === p?.i ? shot?.c : null; if (!p || pane.hidden) return; const wd = pic.clientWidth; if (!wd) return; const h = min((wd * p.H) / p.W, max(360, innerHeight * 0.72)), w = (h * p.W) / p.H, d = min(3, max(1.5, devicePixelRatio || 1)), g = cv.getContext("2d"), t = was ? 0 : turn(p), k = t ? fit(p, t) : 1;
    cv.width = round(w * d); cv.height = round(h * d); cv.style.width = grid.style.width = w + "px"; cv.style.height = grid.style.height = h + "px"; g.scale(cv.width / p.W, cv.height / p.H); g.fillStyle = "#fff"; g.fillRect(0, 0, p.W, p.H); if (!c) return;
    if (t) for (const [x, y, a, b, v] of tiles(p.tint, p.W, p.H)) { g.fillStyle = `rgb(${v})`; g.fillRect(x, y, a, b); } g.translate(p.W / 2, p.H / 2); g.rotate((t * PI) / 180); g.scale(k, k); g.imageSmoothingQuality = "high"; g.drawImage(c, -p.W / 2, -p.H / 2, p.W, p.H);
  }

  /* all pages */
  function card(p) {
    const t = turn(p), b = p.card?.firstChild || el("button.lv-card", { type: "button", "aria-expanded": "false", onclick: () => { if (cur === p && !wide.matches) return choose(null); choose(p); if (!wide.matches) pane.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); } }); p.card ||= el("li", {}, b);
    b.classList.toggle("off", !t); put(b, el("span.lv-pg", {}, el("img", { src: p.url, alt: "", width: round(p.W), height: round(p.H) }), el("i", { "aria-hidden": "true" })), el("b", {}, `Page ${num(p.i + 1)}`), el("span", {}, p.hand && !p.left ? `By hand: ${deg(t)} to the ${side(t)}` : p.st === "lean" ? `${deg(p.a)} to the ${side(p.a)}${t ? "" : ". Left as it is"}` : p.st === "parts" ? "Two parts lean differently" : p.st === "much" ? "Leans too far" : "Not sure"));
  }
  const first = () => { const l = listed(); if (l.length && !l.includes(cur)) choose(l[0]); };
  function draw() {
    const l = listed(), seen = ps.filter(Boolean), n = f?.pages || ps.length, T = turning(), L0 = of("lean"), S = of("straight"), X = of("text"), B = of("blank"), U = of("unsure"), M = of("much"), D = of("parts"), Z = of("bad"), rest = n - seen.length, odd = [...U, ...M, ...D].sort((a, b) => a.i - b.i);
    const now = [...list.children].filter((x) => !x.matches(".lv-in")); if (now.length !== l.length || now.some((x, i) => x !== l[i].card)) { l.forEach((p) => p.card || card(p)); list.replaceChildren(...l.map((p) => p.card)); place(); } list.hidden = !l.length;
    go.hidden = !done || !T.length; go.textContent = `Straighten ${many(T.length, "page")}`; if (!done) { put(say1, l.length > 0 && el("p", {}, el("b", {}, `${many(L0.length, "page")} ${it(L0, "leans", "lean")} so far.`))); put(notes); return; }
    const still = S.length + B.length, calm = `${still ? `${num(still)} ${still === 1 ? "is" : "are"} straight and ${still === 1 ? "stays as it is" : "stay as they are"}. ` : ""}${X.length ? `${num(X.length)} ${it(X, "has", "have")} real text and ${it(X, "is", "are")} left alone. ` : ""}${odd.length ? `${num(odd.length)} ${it(odd, "is", "are")} not clear.` : ""}`;
    put(say1, el("p", {}, el("b", {}, L0.length && n === 1 ? "This page leans. " : L0.length ? `${rest ? num(L0.length) : `${num(L0.length)} of ${many(n, "page")}`} ${it(L0, "leans", "lean")}. ` : X.length === seen.length && seen.length ? `${it(X, "This page has", "These pages have")} real text and ${it(X, "is", "are")} no scan. Nothing to straighten.` : odd.length || Z.length ? "No page was found that surely leans. " : seen.length === 1 ? "This page is straight. Nothing to do." : "All these pages are straight. Nothing to do."), L0.length > 0 || odd.length > 0 || (X.length > 0 && X.length < seen.length) ? calm : ""));
    const shr = T.filter((p) => size(p) < 1), low = shr.length ? min(...shr.map(size)) : 1, turned = T.filter((p) => p.R), down = T.filter((p) => p.down), para = (...k) => el("p.note", {}, ...k);
    const lookAt = odd.length > 0 && button(more ? "Hide them" : it(odd, "Look at it", "Look at them"), () => { more = !more; if (!more && cur && !listed().includes(cur)) choose(null); draw(); if (more) { choose(odd[0]); odd[0].card.scrollIntoView({ block: "nearest" }); } else if (wide.matches) first(); notes.querySelector(".lv-more")?.focus({ preventScroll: true }); }, ".ghost.small.lv-more", { "aria-expanded": String(more) });
    put(notes,
      rest > 0 && el("div.note", {}, el("p", {}, `Stopped. ${rest === 1 ? "1 page was" : `${num(rest)} pages were`} not looked at and ${rest === 1 ? "stays as it is" : "stay as they are"}.`), button("Look at the rest", () => scan())),
      U.length > 0 && el("div.note", {}, el("p", {}, el("b", {}, `Not sure, left as ${it(U, "it is", "they are")}: ${page(U)}.`), " A drawing, a photo, few words or writing by hand does not show clearly how far it leans."), lookAt),
      D.length > 0 && el("div.note", {}, el("p", {}, `${Page(D)} ${it(D, "has", "have")} two parts that lean differently, so ${it(D, "it was", "they were")} left as ${it(D, "it is", "they are")}. Is it an open book? `, tool("scan-to-pdf", "Scan to PDF"), " takes photos of a book."), !U.length && lookAt),
      M.length > 0 && el("div.note", {}, el("p", {}, `${Page(M)} ${it(M, "leans", "lean")} by more than ${MOST} degrees, so ${it(M, "it was", "they were")} left as ${it(M, "it is", "they are")}. Does ${it(M, "it", "one")} lie on its side? Turn it first in `, tool("rotate-pdf", "Rotate PDF"), "."), !U.length && !D.length && lookAt),
      shr.length > 0 && para(`Something stands close to the edge of ${page(shr)}. ${it(shr, "It is", "They are")} made ${it(shr, "", "up to ")}${less(low)}% smaller, so that nothing is cut off.`),
      down.length > 0 && para(`On ${page(down)} the lines run from top to bottom. If ${it(down, "the page lies", "these pages lie")} on ${it(down, "its side", "their side")}, turn ${it(down, "it", "them")} in `, tool("rotate-pdf", "Rotate PDF"), " as well."),
      turned.length > 0 && para(`${Page(turned)} ${it(turned, "has", "have")} a quarter or half turn in the file. That stays, and the lean was measured after it.`),
      Z.length > 0 && para(`${Page(Z)} could not be drawn, so ${it(Z, "it stays as it is", "they stay as they are")}.`), signed && T.length > 0 && para("This file is signed with a certificate. Straightening pages ends that signature."),
      T.length > 0 && el("p.small", {}, "This turns the page. It does not make bent lines straight, and it does not sharpen."));
    out1.late?.();
  }

  async function open(x) {
    me++; f = x; js?.loadingTask.destroy(); js = null; for (const p of ps) if (p?.url) URL.revokeObjectURL(p.url); ps = []; done = signed = more = false; cur = shot = null; pane.hidden = true; list.replaceChildren(); place();
    out1.hidden = ans.hidden = true; out1.replaceChildren(); put(notes); put(say1); bar.hidden = false; go.hidden = true; await scan();
  }
  /** Looks at all pages that were not looked at yet. Stopped, it keeps what it knows. */
  async function scan() {
    const my = me, x = f, old = () => { if (my !== me) throw Object.assign(new Error("a newer file"), { old: true }); }, c = el("canvas"); done = false; if (js) draw();
    const ok = await job(m, null, async (say) => {
      say(0.02, "Opening the file");
      if (!js) { await L.lib(); const doc = await openLib(x.bytes), N = L.pdf.PDFName.of; old(); for (const [, o] of doc.context.enumerateIndirectObjects()) if (o instanceof L.pdf.PDFDict && o.has(N("ByteRange")) && o.has(N("Contents"))) signed = true; const d = await openJs(x.bytes); old(); js = d; ps = Array(d.numPages).fill(null); }
      const n = js.numPages; ans.hidden = false;
      for (let i = 0; i < n; i++) {
        if (ps[i]) continue; say(0.05 + (0.95 * i) / n, `Page ${num(i + 1)} of ${num(n)}`); let r;
        try { const g = await js.getPage(i + 1); r = await look(g, c); r.R = ((g.rotate % 360) + 360) % 360; g.cleanup(); } catch (e) { old(); if (e?.name === "Stopped" || e?.name === "AbortError") throw e; console.warn(e); r = { st: "bad", a: 0, W: 1, H: 1, box: [] }; }
        if (my !== me) { if (r.url) URL.revokeObjectURL(r.url); old(); } ps[i] = { i, ...r }; if (r.st === "lean") draw();
      } return true;
    }, { say: "Stopped. What was measured so far is kept." });
    c.width = c.height = 0; if (my !== me) return;
    if (!ok && js) { js = shot = null; const d = await openJs(x.bytes).catch(() => null); if (my !== me) return d?.loadingTask.destroy(); js = d; } /* a stop shuts the file */ if (!ok && !ps.some(Boolean)) { ans.hidden = true; return; } done = true; draw(); if (wide.matches) first();
  }
  async function make() {
    const T = turning().map((p) => ({ ...p, t: turn(p), k: size(p) })), my = me, x = f, s = out1.sig(); if (!T.length) return; out1.hidden = true;
    const b = await job(m, go, async (say) => { say(0.1, "Opening the file"); await L.lib(); const doc = await openLib(x.bytes), all = doc.getPages(); T.forEach((p) => turnPage(doc, all[p.i], p.t, p.k, p.tint)); say(0.7, "Writing the file"); return saveBare(doc); }); if (!b || my !== me) return;
    const o = out(`${stem(x.name)}, straight.pdf`, b, { seen: { pages: T.map((p) => p.i + 1), word: "Straightened" } }), left = ps.filter((p) => p && !turn(p)), un = left.filter((p) => /unsure|much|parts/.test(p.st)), st = left.filter((p) => /straight|blank/.test(p.st)), tx = left.filter((p) => p.st === "text"), own = left.filter((p) => p.st === "lean"), rest = ps.length - T.length - left.length, words = T.some((p) => p.hidden);
    const note = [`${many(T.length, "page")} straightened${un.length ? `, ${num(un.length)} not clear` : ""}${st.length ? `, ${num(st.length)} ${it(st, "was", "were")} straight` : ""}${tx.length ? `, ${num(tx.length)} with real text left alone` : ""}${own.length ? `, ${num(own.length)} left as you chose` : ""}${rest ? `, ${num(rest)} not looked at` : ""}.`, words && "The words behind the scan were turned too.", "The scans inside are the same as before, only turned."].filter(Boolean).join(" ");
    const WHY = { unsure: "not sure, left as it was", much: `leans by more than ${MOST} degrees, left as it was`, parts: "two parts lean differently, left as it was", text: "real text, left as it was", blank: "empty, left as it was", straight: "straight, left as it was", bad: "could not be drawn, left as it was", lean: "left as it was, as you chose" }, how = new Map(T.map((p) => [p.i, `turned by ${deg(p.t)} to the ${side(p.t)}${p.hand != null ? ", set by hand" : ""}${p.k < 1 ? `, and made ${less(p.k)}% smaller` : ""}`]));
    const next = !words && el("div.lv-next", {}, el("p", {}, "OCR reads straight lines better. Next, you can make the words in the scan searchable."), button("Make searchable", async (e) => { const t = e.currentTarget; t.disabled = true; try { await handTo(BASE() + "ocr-pdf/", [o]); } catch { toast("This browser could not pass the file on. Download it, then open it from there."); } t.disabled = false; }));
    out1.used = s; results(out1, [o], { did: "Straighten scans", note, foot: el("div", {}, next, el("details.plus", {}, el("summary", {}, "What was done to each page"), el("ul.lv-did", {}, ps.map((p, i) => el("li", {}, `Page ${num(i + 1)}: ${how.get(i) || (p ? WHY[p.st] : "not looked at")}.`))))) });
  }
  let raf, w0 = 0; new ResizeObserver(() => { if (pic.clientWidth === w0) return; w0 = pic.clientWidth; cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { if (cur && !wide.matches) { const top = cur.card?.offsetTop, n = pane.parentNode?.nextElementSibling; if (n && n.offsetTop === top) place(); } paint(); }); }).observe(pic);
  return sh.dz;
}
export default { "straighten-pdf": { mount } };
