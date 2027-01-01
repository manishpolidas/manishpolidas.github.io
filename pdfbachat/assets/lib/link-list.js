// "Where do the links lead?": lists every link of a PDF by the site it goes to, with the words on it and a cut-out of the page. Nothing is opened or looked up, and no address on this page can be tapped.
// Reading the addresses: web-address.js. It never says that a site is safe or not, only where a link leads and what is odd about the address. Look: link-list.css.
import { L, el, openJs, openLib, savePdf, render, out, download, stem, uid } from "./core.js";
import { results, toast } from "./ui.js";
import { shell, button, job, meter, wordBoxes, viewRect, copy, put } from "./kit.js";
import { isPicture } from "./find.js";
import { closeUp } from "./doubt.js";
import { see } from "./look.js";
import { readAddress, written, mismatch, numbers, tame, visible } from "./web-address.js";
import { dayWay } from "./langs.js";

const num = (n) => n.toLocaleString(), many = (n, w, s = w + "s") => `${num(n)} ${n === 1 ? w : s}`, and = (l) => (l.length > 1 ? l.slice(0, -1).join(", ") + " and " + l.at(-1) : l[0] || "");
/** [1, 2, 5] -> "pages 1, 2 and 5", a long list -> "pages 1, 2, 3 and 60 more" */
const onPages = (l) => { l = [...new Set(l)].sort((a, b) => a - b); return `page${l.length === 1 ? "" : "s"} ${and(l.length > 6 ? [...l.slice(0, 4).map(num), num(l.length - 4) + " more"] : l.map(num))}`; };

/* ---------- Reading the file ---------- */
/** Every action of the file, as it is written there: [{S, uri, file, code, page, rects, where, hid}], page from 0. Links to a place inside the file are only counted. */
async function actionsOf(doc) {
  const P = await L.lib(), N = P.PDFName.of, C = doc.context, isD = (x) => x instanceof P.PDFDict, all = [], seen = new Set(); let inside = 0, boxes = 0, signed = false; const boxCode = [];
  const get = (d, k) => { try { return d.lookup(N(k)); } catch { return undefined; } }, name = (x) => (x instanceof P.PDFName ? x.decodeText() : "");
  /** An address can be in any bytes. Most are plain, some are UTF-8 without saying so. */
  const text = (x) => { if (x?.dict) try { return new TextDecoder().decode(P.decodePDFRawStream(x).decode()); } catch { return ""; } if (!x?.asBytes) return ""; const b = x.asBytes(); if (b[0] < 254) try { return new TextDecoder("utf-8", { fatal: true }).decode(b); } catch { /* an older kind of text */ } try { return x.decodeText(); } catch { return String.fromCharCode(...b); } };
  const fileName = (f) => (isD(f) ? text(get(f, "UF")) || text(get(f, "F")) || text(get(f, "Unix")) || text(get(f, "DOS")) : text(f));
  function run(a, at, depth = 0) {
    if (a instanceof P.PDFArray) { for (let i = 0; i < Math.min(a.size(), 50); i++) run(a.lookup(i), at, depth + 1); return; } if (!isD(a) || depth > 30) return;
    const S = name(get(a, "S")), F = get(a, "F"), x = { S, ...at };
    if (S === "URI") all.push({ ...x, uri: text(get(a, "URI")) });
    else if (S === "SubmitForm") all.push({ ...x, uri: fileName(F) });
    else if (/^(Launch|GoToR|ImportData|GoToE)$/.test(S)) { const w = get(a, "Win"), n = fileName(F) || (isD(w) && [text(get(w, "F")), text(get(w, "P"))].filter(Boolean).join(" ")) || ""; if (S === "GoToR" && isD(F) && name(get(F, "FS")) === "URL") all.push({ ...x, S: "URI", uri: n }); else all.push({ ...x, file: n }); }
    else if (S === "JavaScript") all.push({ ...x, code: text(get(a, "JS")).trim() });
    else if (S === "GoTo" || S === "Named" || S === "GoToDp") { if (at.rects) inside++; }
    const next = get(a, "Next"); if (next) run(next, at, depth + 1);
  }
  const extra = (d, at) => { const aa = get(d, "AA"); if (!isD(aa) || seen.has(aa)) return; seen.add(aa); for (const [k] of aa.entries()) { const w = k.decodeText(), a = get(aa, w); if (/^[KFVC]$/.test(w) && isD(a) && name(get(a, "S")) === "JavaScript") { boxes++; boxCode.push(text(get(a, "JS"))); } else run(a, { ...at, where: { O: at.rects ? "" : at.where, E: "Runs when the pointer moves over it.", X: "Runs when the pointer leaves it.", PO: "Runs when the page opens.", PV: "Runs when the page is seen.", WC: "Runs when the file is closed.", DC: "Runs when the file is closed.", WP: "Runs when the file is printed.", DP: "Runs when the file is printed.", WS: "Runs when the file is saved.", DS: "Runs when the file is saved." }[w] ?? at.where }); } };
  const nums = (d, k) => { const a = get(d, k); return a instanceof P.PDFArray ? Array.from({ length: a.size() }, (_, i) => a.lookup(i)?.asNumber?.() ?? NaN) : []; };
  doc.getPages().forEach((pg, page) => {
    extra(pg.node, { page, where: "Runs when the page opens." }); const l = get(pg.node, "Annots"); if (!(l instanceof P.PDFArray)) return;
    for (let i = 0; i < l.size(); i++) {
      let d; try { d = l.lookup(i); } catch { continue; } if (!isD(d)) continue; const kind = name(get(d, "Subtype")), r = nums(d, "Rect"), q = nums(d, "QuadPoints"), F = get(d, "F")?.asNumber?.() || 0; if (kind === "Popup") continue;
      let rects = r.length === 4 && r.every(isFinite) ? [r] : [];
      if (kind === "Link" && q.length >= 8 && q.every(isFinite) && rects[0]) { const [a, b, c, e] = [Math.min(r[0], r[2]), Math.min(r[1], r[3]), Math.max(r[0], r[2]), Math.max(r[1], r[3])], l = []; for (let k = 0; k + 7 < q.length; k += 8) { const x = [0, 2, 4, 6].map((m) => q[k + m]), y = [1, 3, 5, 7].map((m) => q[k + m]); l.push([Math.min(...x), Math.min(...y), Math.max(...x), Math.max(...y)]); } if (l.every((o) => o[0] >= a - 2 && o[1] >= b - 2 && o[2] <= c + 2 && o[3] <= e + 2 && o[2] - o[0] > 1 && o[3] - o[1] > 1)) rects = l; }
      const at = { page, rects, hid: !!(F & 34), kind }; if (kind === "FileAttachment") all.push({ S: "Attached", file: fileName(get(d, "FS")), ...at });
      const A = get(d, "A") || (kind === "Widget" && isD(get(d, "Parent")) && get(get(d, "Parent"), "A")); if (A) run(A, at); else if (kind === "Link" && d.has(N("Dest"))) inside++; extra(d, at); if (kind === "Widget" && isD(get(d, "Parent"))) extra(get(d, "Parent"), at);
    }
  });
  const cat = doc.catalog, opens = { where: "Runs when the file opens." }; run(get(cat, "OpenAction"), opens); extra(cat, opens);
  const tree = (d, n = 0) => { if (!isD(d) || seen.has(d) || n > 30) return; seen.add(d); const l = get(d, "Names"), k = get(d, "Kids"); if (l instanceof P.PDFArray) for (let i = 1; i < l.size(); i += 2) run(l.lookup(i), opens); if (k instanceof P.PDFArray) for (let i = 0; i < k.size(); i++) tree(k.lookup(i), n + 1); }; { const n = get(cat, "Names"); if (isD(n)) tree(get(n, "JavaScript")); }
  // Bookmarks can be links too
  { const o = get(cat, "Outlines"), todo = isD(o) ? [get(o, "First")] : []; let n = 0; while (todo.length && n++ < 20000) { const d = todo.pop(); if (!isD(d) || seen.has(d)) continue; seen.add(d); run(get(d, "A"), { where: "In the bookmarks: " + text(get(d, "Title")).trim() }); todo.push(get(d, "Next"), get(d, "First")); } }
  for (const [, o] of C.enumerateIndirectObjects()) if (isD(o) && o.has(N("ByteRange")) && o.has(N("Contents"))) signed = true;
  const u = get(cat, "URI"), base = isD(u) ? text(get(u, "Base")) : ""; return { all, inside, boxes, boxCode, signed, base };
}
/** Links as they stand in the picture of the page, one for an address that goes on in the next line. rot: the lines stand upright. */
function joined(l, rot) {
  const res = []; for (const x of l) {
    const p = res.at(-1), a = p?.boxes.at(-1), b = x.boxes[0];
    if (a && b && x.uri && p.uri === x.uri && p.S === x.S) { const [ax, ay, aw, ah, bx, by, bw, bh] = rot ? [a[1], a[0], a[3], a[2], b[1], b[0], b[3], b[2]] : [...a, ...b], line = Math.abs(ay - by) < ah * 0.5 && bx - ax - aw < ah && bx >= ax, wrap = Math.abs(by - ay) < 2.2 * Math.max(ah, bh) && Math.abs(by - ay) > ah * 0.5 && ah < 60 && Math.abs(aw - bw) > 2 && (ax > bx + 2 || (Math.abs(ax - bx) < 3 && aw > bw)); if (line || wrap) { p.boxes.push(...x.boxes); continue; } }
    res.push(x);
  } return res;
}
/** The words that stand under the boxes of a link. Of a very long piece only the part that is under it. */
function wordsIn(words, boxes) {
  const res = []; for (const w of words) for (const b of w.boxes) {
    const cx = b.x + b.w / 2, cy = b.y + b.h / 2, up = b.h > b.w * 1.2, hit = boxes.find(([x, y, W, H]) => (up ? cx > x - 1 && cx < x + W + 1 && b.y < y + H && b.y + b.h > y : cy > y - 1 && cy < y + H + 1 && b.x < x + W && b.x + b.w > x)); if (!hit) continue;
    const [f, t, F, T] = up ? [b.y, b.y + b.h, hit[1], hit[1] + hit[3]] : [b.x, b.x + b.w, hit[0], hit[0] + hit[2]], part = (Math.min(t, T) - Math.max(f, F)) / Math.max(0.1, t - f);
    if (part >= 0.5 && (w.s.length < 26 || part > 0.9 || !/[^\x00-\u02ff]/.test(w.s))) { res.push(w.s); break; } if (up || w.boxes.length > 1 || w.s.length < 8) continue;
    const c = [...w.s], s = c.slice(Math.round((Math.max(0, F - f) / (t - f)) * c.length), Math.round((Math.min(t, T) - f) / (t - f) * c.length)).join(""); if (s.length > 1) res.push(s); break;
  }
  return res.join(" ").replace(/[\u0000-\u0008\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, "").slice(0, 600);
}
const RANK = { words: 20, odd: 8, user: 7, num: 6, short: 4, plain: 2 };
/** What is odd about one address: [{k, more}]. words: what stands on the link. */
function flagsOf(a, words) {
  const l = [], no = mismatch(words, a); if (no) l.push({ k: "words", said: no });
  if (a.kind === "mail") { const w = written(words, true).filter((x) => x.mail).map((x) => x.mail), to = a.to.toLowerCase(); if (w.length && !w.some((x) => to.includes(x))) l.push({ k: "words", said: { text: w[0] } }); }
  if (a.kind === "tel") { const w = numbers(words), to = a.to.replace(/\D/g, ""); if (w.length && to.length > 6 && !w.some((x) => x.endsWith(to.slice(-7)) || to.endsWith(x.slice(-7)))) l.push({ k: "words", said: { text: words.length < 60 ? words : w[0] } }); }
  if (a.kind === "web") { if (a.odd.length) l.push({ k: "odd" }); if (a.user) l.push({ k: "user" }); if (a.num) l.push({ k: "num" }); if (a.short) l.push({ k: "short" }); if (a.plain && !a.bare) l.push({ k: "plain" }); }
  return l;
}
/** File -> all that is shown. say(share, words) tells how far it is. */
export async function readLinks(f, say) {
  const doc = await openLib(f.bytes), raw = await actionsOf(doc), items = new Map(), text = new Map(), pics = [], failed = []; let links = 0;
  const add = (map, key, make, place) => { let x = map.get(key); if (!x) map.set(key, (x = { id: uid(), ...make(), places: [] })); x.places.push(place); return x; };
  const take = (x) => {
    const a = x.uri != null ? readAddress(x.uri, raw.base) : null, words = x.words || "", place = { page: x.page, boxes: x.boxes || [], at: x.at, words, pic: x.pic, where: x.where, kind: x.kind };
    if (x.S === "URI" && !/^(file|app|script)$/.test(a.kind)) { links++; const fl = flagsOf(a, words), no = fl.find((q) => q.k === "words")?.said.text || ""; add(items, ["a", a.href || a.raw, no].join("|"), () => ({ a, flags: fl }), place); return; }
    const how = x.S === "SubmitForm" ? "form" : x.S === "JavaScript" || a?.kind === "script" ? "script" : a?.kind === "app" ? "app" : { GoToE: "within", Attached: "within", GoToR: "file", ImportData: "import" }[x.S] || "file", what = x.code ?? x.file ?? x.uri ?? "";
    add(items, [how, what].join("|"), () => ({ how, what, a, flags: a?.kind === "web" ? flagsOf(a, words) : [], names: how === "script" ? written(what) : [] }), place);
  };
  for (const x of raw.all) if (x.page == null || !x.rects) take(x);
  const j = await openJs(f.bytes), n = j.numPages, by = Map.groupBy ? Map.groupBy(raw.all.filter((x) => x.rects), (x) => x.page) : raw.all.filter((x) => x.rects).reduce((m, x) => m.set(x.page, [...(m.get(x.page) || []), x]), new Map());
  try {
    for (let i = 0; i < n; i++) {
      say?.((i + 0.5) / n, `Looking at page ${num(i + 1)} of ${num(n)}`); const mine = by.get(i) || []; let pg, words = [], pic = false, vp;
      try { pg = await j.getPage(i + 1); vp = pg.getViewport({ scale: 1 }); } catch (e) { if (e?.name === "Stopped") throw e; failed.push(i + 1); }
      if (pg) try { const r = await wordBoxes(pg); words = r.words; pic = await isPicture(pg, r.items); if (pic) pics.push(i + 1); } catch (e) { if (e?.name === "Stopped") throw e; console.warn(e); failed.push(i + 1); }
      if (vp) for (const x of mine) x.boxes = x.rects.map((r) => viewRect(vp, r)); const W = vp?.width || 1, H = vp?.height || 1, l = joined(mine, vp?.rotation % 180);
      for (const x of l) {
        const bs = x.boxes || [], seen = bs.map(([a, b, c, d]) => Math.max(0, Math.min(W, a + c) - Math.max(0, a)) * Math.max(0, Math.min(H, b + d) - Math.max(0, b))).reduce((a, b) => a + b, 0), big = seen > W * H * 0.8 ? "Covers the whole page." : seen > W * H * 0.5 ? "Covers more than half of the page." : "", none = !bs.length || bs.every((b) => b[2] < 1 || b[3] < 1);
        x.at = x.hid ? "Switched off, so it does not show on the page." : none ? "It has no size, so it cannot be seen." : seen < 1 ? "It lies outside the page that is shown." : big; x.pic = pic; x.words = none || big ? "" : wordsIn(words, bs); if (x.hid || none || seen < 1) x.boxes = []; take(x);
      }
      const webs = l.filter((x) => x.uri && !x.hid).flatMap((x) => x.boxes || []);
      for (const w of words) for (const t of written(w.s)) { const b = w.boxes[0], x = b.x + b.w / 2, y = b.y + b.h / 2; if (webs.some(([p, q, a, c]) => x > p - 1 && x < p + a + 1 && y > q - 2 && y < q + c + 2)) continue; add(text, t.a.href, () => ({ a: t.a, text: t.text, flags: flagsOf(t.a, "").filter((q) => q.k !== "plain") }), { page: i, boxes: w.boxes.map((b) => [b.x, b.y, b.w, b.h]), words: "" }); }
      pg?.cleanup();
    }
  } finally { j.loadingTask.destroy(); }
  const list = [...items.values()], site = (l) => { const m = new Map(); for (const x of l) { const k = x.a.site; m.has(k) ? m.get(k).push(x) : m.set(k, [x]); } return [...m.values()].map((l) => ({ l: l.sort((a, b) => weight(b) - weight(a) || first(a) - first(b)), w: Math.max(...l.map(weight)), p: Math.min(...l.map(first)) })).sort((a, b) => b.w - a.w || a.p - b.p).map((x) => x.l); };
  const linked = new Set(list.map((x) => x.a?.href).filter(Boolean)), rank = { script: 1, file: 0, import: 0, form: 0, app: 1, within: 2 };
  return { pages: n, links, web: site(list.filter((x) => !x.how && x.a.kind === "web")), special: list.filter((x) => x.how).sort((a, b) => rank[a.how] - rank[b.how] || first(a) - first(b)), people: list.filter((x) => /^(mail|tel)$/.test(!x.how && x.a.kind)).sort((a, b) => weight(b) - weight(a) || first(a) - first(b)), part: list.filter((x) => !x.how && x.a.kind === "part"),
    text: site([...text.values()].filter((x) => !linked.has(x.a.href))), inside: raw.inside, boxes: raw.boxes, boxNames: raw.boxCode.flatMap((c) => written(c)), signed: raw.signed, pics, failed };
}
const weight = (x) => x.flags.reduce((n, q) => n + RANK[q.k], 0), first = (x) => Math.min(...x.places.map((p) => p.page ?? -1)), sum = (l) => l.flat().reduce((n, x) => n + x.places.length, 0);

/* ---------- A copy without links ---------- */
/** Removes links with the tool "Clean hidden data", so there is one way to do it. What that leaves, buttons with an address and second steps of a link, is taken out first. */
async function without(f, r) {
  const P = await L.lib(), N = P.PDFName.of, doc = await openLib(f.bytes), OUT = /^(URI|SubmitForm|Launch|GoToR|GoToE|ImportData|JavaScript)$/, D = (x) => (x instanceof P.PDFDict ? x : null), get = (d, k) => { try { return d?.lookup(N(k)); } catch { return null; } };
  const leads = (a, n = 0) => (a instanceof P.PDFArray ? a.asArray().some((_, i) => leads(a.lookup(i), n + 1)) : !!D(a) && n < 30 && (OUT.test(get(a, "S")?.decodeText?.()) || leads(get(a, "Next"), n + 1)));
  for (const p of doc.getPages()) { const l = get(p.node, "Annots"); if (l instanceof P.PDFArray) for (let i = 0; i < l.size(); i++) { const d = D(l.lookup(i)), a = D(get(d, "A")); if (!a) continue; if (leads(get(a, "Next"))) a.delete(N("Next")); if (get(d, "Subtype")?.decodeText?.() !== "Link" && leads(a)) d.delete(N("A")); const up = D(get(d, "Parent")); if (up?.has(N("A")) && leads(get(up, "A"))) up.delete(N("A")); } }
  // What runs by itself: when the file or a page opens, or when the pointer moves over a link. And bookmarks that open another file.
  const quiet = (d) => { const aa = D(get(d, "AA")); if (aa) for (const [k] of aa.entries()) if (leads(aa.lookup(k))) aa.delete(k); };
  if (leads(get(doc.catalog, "OpenAction"))) doc.catalog.delete(N("OpenAction")); quiet(doc.catalog);
  for (const p of doc.getPages()) { quiet(p.node); const l = get(p.node, "Annots"); if (l instanceof P.PDFArray) for (let i = 0; i < l.size(); i++) { const d = D(l.lookup(i)); quiet(d); quiet(D(get(d, "Parent"))); } }
  { const o = D(get(doc.catalog, "Outlines")), todo = [get(o, "First")], had = new Set(); while (todo.length) { const d = D(todo.pop()); if (!d || had.has(d)) continue; had.add(d); if (leads(get(d, "A"))) d.delete(N("A")); todo.push(get(d, "Next"), get(d, "First")); } }
  const tool = (await import("./ops-optimise.js")).default["sanitize-pdf"], x = await tool.run({ file: { ...f, bytes: await savePdf(doc) }, opts: { links: true, js: r.special.length > 0 || r.boxes > 0 } }); return new Uint8Array(await x.outs[0].blob.arrayBuffer());
}

/* ---------- The page ---------- */
const FLAG = { words: "The words say one site, the link goes to another", odd: "Letters from another alphabet that look alike", user: "A name before the @ hides the site", num: "Goes to a number, not a name", short: "Short link, the real place is not shown", plain: "Not secured (http)" };
const HOW = { form: "Sends the form to", script: "Runs a script", file: "Opens a program or a file", import: "Loads data from a file", within: "Opens a file that is inside this PDF", app: "Opens another app" };
const bdi = (s, tag = "bdi") => el(tag, { dir: "auto" }, visible(s)), sign = () => el("i.whx-s.near", { "aria-hidden": "true" }, "!");
/** A host in large letters where it counts. It breaks at its dots, and every part keeps its own direction. */
function hostName(a, tag = "span") {
  const part = (l, end) => l.flatMap((x, i) => [bdi(x), i < l.length - 1 || end ? "." : "", el("wbr")]);
  return el(tag + ".lkl-host", { dir: "ltr" }, a.at > 0 && el("span.lkl-pre", {}, part(a.labels.slice(0, a.at), true)), el("b", {}, part(a.labels.slice(a.at))), a.port && el("span.lkl-pre", {}, ":" + a.port));
}
const kindOf = (a) => (a.kind === "mail" ? "address" : a.kind === "tel" ? "number" : "site");
const mount = (root) => {
  document.head.append(el("meta", { name: "format-detection", content: "telephone=no, email=no, address=no, date=no" })); // or a phone makes links of the numbers and addresses it sees here
  let f = null, r = null, live = null, me = 0, cur = null, blob, drawn = null; const wide = matchMedia("(min-width:900px)");
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), head = el("div"), list = el("div.lkl-list"), ans = el("section.step", { hidden: true, "aria-label": "Answer" }), voice = el("span.vh", { role: "status" });
  const pane = el("div.lkl-page", { hidden: true }), two = el("div.lkl-two", {}, list, pane), save = button("Make a copy without links", () => clean(), ""), bar = el("section.step.run", { hidden: true }, el("p.acts", {}, save), m.box);
  ans.append(voice, head, two);

  const sh = shell(root, { label: "Choose a PDF", onfile: (x) => open(x) }); sh.dz.box.after(el("p.small.te-first", {}, "Nothing is opened. The file stays on this device.")); sh.plate.classList.add("lkl", "whx"); sh.plate.append(ans, bar); root.append(res);
  async function open(x) {
    const my = ++me; f = x; r = null; cur = null; blob = null; drawn = null; eye?.disconnect(); live?.then((j) => j.loadingTask.destroy(), () => {}); live = null; ans.hidden = res.hidden = pane.hidden = true; save.hidden = true; bar.hidden = false; put(head); put(list); put(pane);
    const got = await job(m, null, (say) => readLinks(x, (p, t) => { if (my !== me) throw Object.assign(new Error("a newer file"), { old: true }); say(p, t); }), { say: "Stopped. The links were not read to the end.", acts: [button("Read it again", () => open(x))] });
    if (my !== me || !got) return; r = got; live = openJs(x.bytes); live.catch(() => {}); show();
  }

  /* ---------- One link ---------- */
  function flag(q, x) {
    const a = x.a, t = q.k === "words" ? `The words say one ${kindOf(a)}, the link goes to another` : FLAG[q.k], more = {
      words: () => el("div.whx-two", {}, el("p", {}, el("span", {}, "The words say"), bdi(q.said.text)), el("p", {}, el("span", {}, "The link goes to"), a.kind === "web" ? hostName(a) : bdi(a.to))),
      odd: () => el("p.lkl-why", {}, "Not from the same alphabet: ", a.odd.slice(0, 8).flatMap((o, i) => [i ? ", " : "", el("bdi.lkl-odd", {}, o.c), ` (${o.of})`]), ". Plain form: ", el("span.lkl-code", { dir: "ltr" }, a.host), "."),
      user: () => el("p.lkl-why", {}, "Before the @ stands “", bdi(a.user), "”. That is not the site. The link goes to ", hostName(a), "."),
      num: () => el("p.lkl-why", {}, "Most sites have a name. This one shows only the number of a computer."),
      short: () => el("p.lkl-why", {}, "This site sends people on to another one. Which one is not written in the file."),
      plain: () => el("p.lkl-why", {}, "What is typed there can be read or changed on the way."),
    }[q.k]();
    return el("div.lkl-flag", {}, el("p.lkl-f", {}, sign(), el("b", {}, t)), more);
  }
  const placeOf = (p) => (p.page == null ? p.where || "Inside the file." : `Page ${num(p.page + 1)}.`);
  /** Where it stands and what is written on it. */
  function said(p, x, text) {
    if (text) return [`Written on page ${num(p.page + 1)}, not a link.`]; const k = [placeOf(p)]; if (p.page == null) return k; if (p.where) k.push(" " + p.where); if (p.at) k.push(" " + p.at); if (/^(Covers|It lies|It has|Switched)/.test(p.at || "") && !p.words) return k;
    if (p.words) k.push(" The words on the page: ", el("q", { dir: "auto" }, p.words.length > 160 ? p.words.slice(0, 160) + "…" : p.words)); else if (p.boxes.length) k.push(p.kind === "Widget" ? " It is a button of a form." : p.pic ? " The page is a picture, so its words were not read." : " There are no words on it. It may lie on a picture or an empty place."); return k;
  }
  let eye; const cuts = new Map(), pages = [];
  /** The page as a picture, the last two kept, so that ten links on one page draw it once. */
  async function page(n) {
    const my = me; let c = pages.find((x) => x.n === n && x.of === my); if (!c) { c = { n, of: my, p: live.then(async (j) => { const pg = await j.getPage(n + 1), v = pg.getViewport({ scale: 1 }), c = await render(pg, { width: Math.min(1500, Math.max(900, v.width * 1.6)) }); c.k = c.width / v.width; pg.cleanup(); return c; }) }; pages.push(c); if (pages.length > 2) pages.shift(); } return c.p;
  }
  let turn = Promise.resolve();
  const cutOut = (n) => { const d = cuts.get(n), my = me; if (!d) return; turn = turn.then(async () => { if (my !== me || !n.isConnected) return; const p = d.x.places[d.at]; try { const c = await page(p.page); if (my !== me || p !== d.x.places[d.at]) return; const e = p.boxes, x0 = Math.min(...e.map((b) => b[0])), y0 = Math.min(...e.map((b) => b[1])), x1 = Math.max(...e.map((b) => b[0] + b[2])), y1 = Math.max(...e.map((b) => b[1] + b[3])); closeUp(n, c, [x0, y0, x1, y1].map((v) => v * c.k), Math.min(2, devicePixelRatio || 1)); } catch (e) { if (my === me) { console.warn(e); n.closest(".lkl-cut").hidden = true; } } }); };
  function large(p) {
    blob ||= f.wasLocked ? new Blob([f.bytes], { type: "application/pdf" }) : f.file; live.then(async (j) => { const v = (await j.getPage(p.page + 1)).getViewport({ scale: 1 }); see({ name: f.name, blob, seen: { ring: { [p.page + 1]: p.boxes.map(([x, y, w, h]) => [x / v.width, y / v.height, w / v.width, h / v.height]) } } }, p.page + 1); }).catch(() => toast("The page could not be drawn."));
  }
  function item(x, { host, text, skip = [], id } = {}) {
    let at = Math.max(0, x.places.findIndex((p) => p.boxes.length)); const n = x.places.length, line = el("p.lkl-at"), pic = el("canvas", { "aria-hidden": "true" }), cut = el("button.lkl-cut", { type: "button", onclick: () => large(x.places[at]) }, pic), full = !x.how && x.a.raw != null && (x.a.kind === "web" || x.a.also?.length) && !text, li = el("li.lkl-i", {});
    const showB = button("Show on the page", () => pick(li), ".ghost.small.lkl-show", { "aria-pressed": "false" }), next = n > 1 && x.places.filter((p) => p.boxes.length).length > 1 && button("Next place", () => { do at = (at + 1) % n; while (!x.places[at].boxes.length); draw(true); });
    const others = () => { const o = [...new Set(x.places.map((p) => p.page).filter((p) => p != null && p !== x.places[at].page))].map((p) => p + 1); return o.length ? ` The same one is also on ${onPages(o)}.` : n > 1 ? ` The same one is there ${num(n)} times.` : ""; };
    const draw = (moved) => { const p = x.places[at], has = p.boxes.length > 0; put(line, said(p, x, text), p.words && others() ? "." : "", others(), (next && moved) ? el("span.vh", { role: "status" }, `Place ${num(at + 1)} of ${num(n)}`) : ""); cut.hidden = showB.hidden = !has; cut.setAttribute("aria-label", `See page ${num((p.page ?? 0) + 1)} large, with the place marked`); if (cuts.has(pic)) cuts.get(pic).at = at; if (moved) { if (cuts.get(pic)?.on) cutOut(pic); if (cur === li) pane1(li); } };
    li.x = () => x.places[at]; li.showB = showB; cuts.set(pic, { x, at }); draw();
    li.append(...[host && el("p.lkl-sub", {}, hostName(x.a)), ...x.flags.filter((q) => !skip.includes(q.k)).map((q) => flag(q, x)), line, x.a?.bare && !text && el("p.small", {}, "The file does not say https:// or http://. This is the site most readers would go to."), x.a?.base && el("p.small", {}, "The link itself gives only a part: ", bdi(x.a.raw), ". The file names the rest."), x.a?.kind === "mail" && x.a.also.length > 0 && el("p.small", {}, "It also fills in: ", and(x.a.also.map((k) => ({ cc: "a second receiver", bcc: "a hidden receiver", subject: "the subject", body: "the text", attach: "a file", attachment: "a file" })[k])), "."), cut,
      el("p.acts" + (next ? "" : ".lkl-one"), {}, showB, next), full && el("details.plus.lkl-full", {}, el("summary", {}, "Full address"), el("p.lkl-code", { dir: "ltr" }, visible(x.a.raw)), el("p.acts", {}, button("Copy the address", async () => toast((await copy(x.a.raw)) ? "The address is copied. It was not opened." : "This browser did not copy it. Mark the address and copy it by hand."))))].filter(Boolean)); if (id) li.id = id; return li;
  }
  /** Items, the first few at once. */
  function some(l, n, make, what, tag = "ul.lkl-items") {
    const box = el(tag), more = button("", () => { const from = at; at += Math.max(n, 20); fill(from); }, ".ghost.small"); let at = n;
    const fill = (from) => { if (l.length - at === 1) at++; const k = l.slice(from, at).map(make); box.append(...k); watch(box); const rest = l.length - at; more.hidden = rest < 1; more.textContent = `Show ${num(Math.min(rest, Math.max(n, 20)))} more ${what}`; if (from) { k[0].tabIndex = -1; k[0].focus(); } }; fill(0); return [box, l.length > n && el("p.acts", {}, more)];
  }
  const watch = (n) => { if (!eye) return; for (const c of n.querySelectorAll("canvas")) if (cuts.has(c) && !cuts.get(c).seen) { cuts.get(c).seen = true; eye.observe(c.parentNode); } };

  /* ---------- Cards ---------- */
  const card = (title, ...kids) => el("section.lkl-card", {}, title, kids.flat(2));
  function siteCard(l, text) {
    const one = l.every((x) => x.a.host === l[0].a.host && x.a.port === l[0].a.port), a = one ? l[0].a : { ...l[0].a, at: 0, labels: l[0].a.labels.slice(l[0].a.at), port: "" }, all = l[0].flags.filter((q) => q.k !== "words" && q.k !== "user" && l.length > 1 && (one || q.k === "plain") && l.every((x) => x.flags.some((y) => y.k === q.k)));
    const h = el("h3.lkl-site", {}, hostName(a)); return card(h, all.map((q) => flag(q, l[0])), !l.some((x) => x.a.odd.length) && l[0].a.foreign && one && el("p.small", {}, "Plain form: ", el("span.lkl-code", { dir: "ltr" }, l[0].a.host)), !l[0].a.sure && el("p.small", {}, "It is not certain which part is the site, so the whole name is shown."), some(l, 3, (x) => item(x, { host: !one, text, skip: all.map((q) => q.k) }), "addresses"));
  }
  function specialCard(x) {
    const to = x.how === "form" && x.a?.kind === "web", names = x.names?.filter((n, i, l) => l.findIndex((y) => y.a.site === n.a.site) === i).slice(0, 5) || [], t = x.how === "app" ? `${HOW.app} (${x.a.scheme})` : to ? HOW.form : x.how === "form" ? (x.a?.kind === "mail" ? "Sends the form by email to" : x.what ? HOW.form : "Sends the form") : HOW[x.how];
    return card(el("h3.lkl-f", {}, sign(), t), to && el("p.lkl-site", {}, hostName(x.a)), x.what && !to && x.how !== "script" && el("p.lkl-code.lkl-what", { dir: "ltr" }, visible(x.a?.kind === "mail" && x.how === "form" ? x.a.to : x.what)), x.how === "script" && el("p.lkl-why", {}, names.length ? "A small program inside the file. This address stands in it: " : "A small program inside the file. What it does is not checked here.", names.flatMap((n, i) => [i ? ", " : "", hostName(n.a)])), x.how === "within" && el("p.lkl-why", {}, "It is not opened here."),
      el("ul.lkl-items", {}, item(x)), x.how === "script" && x.what && el("details.plus.lkl-full", {}, el("summary", {}, "See the script"), el("p.lkl-code", { dir: "ltr" }, visible(x.what.slice(0, 2000).replace(/[\r\n\t]+/g, " ")) + (x.what.length > 2000 ? " …" : ""))), to && el("details.plus.lkl-full", {}, el("summary", {}, "Full address"), el("p.lkl-code", { dir: "ltr" }, visible(x.what))));
  }
  const group = (t, id, ...kids) => el("section.lkl-group", {}, el("h3.lkl-g", { id }, t), kids.flat(2));

  function show() {
    const webs = sum(r.web), n = r.web.length, texts = sum(r.text), other = [r.special.length + (r.boxes ? 1 : 0) && `${many(r.special.length + (r.boxes ? 1 : 0), "thing that is not a normal link", "things that are not normal links")}`, r.people.length && `${many(sum(r.people), "link")} for email or telephone`, r.part.length && many(sum(r.part), "address that is not complete", "addresses that are not complete"), texts && `${many(texts, "address", "addresses")} written as text`].filter(Boolean);
    const title = webs ? `${many(webs, "link")} to ${many(n, "site")}` : r.links || r.special.length || r.boxes ? "No links to websites" : "No links in this file", shown = r.web.flat().concat(r.text.flat(), r.people), odds = r.web.filter((l) => l.some((x) => x.flags.length)).length + r.people.filter((x) => x.flags.length).length + r.text.filter((l) => l.some((x) => x.flags.length)).length, quiet = shown.length && !odds;
    cuts.clear(); pages.length = 0; eye = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting) { eye.unobserve(e.target); const c = e.target.querySelector("canvas"); if (cuts.has(c)) { cuts.get(c).on = true; cutOut(c); } } }, { rootMargin: "300px" });
    put(head, el("h2.lkl-h", {}, title), other.length > 0 && el("p.lkl-also", {}, `Also in the file: ${and(other)}.`), r.inside > 0 && el("p", {}, `${many(r.inside, "link")} only ${r.inside === 1 ? "goes" : "go"} to another place in this file.`),
      odds > 0 && el("p.lkl-f", {}, sign(), el("b", {}, `${many(odds, "address has", "addresses have")} something to look at. ${odds === 1 ? "It comes" : "They come"} first.`)), quiet && el("p.note", {}, "Nothing unusual was seen in these addresses. That does not mean that the sites can be trusted."),
      (shown.length > 0 || r.special.length > 0) && el("p.note", {}, el("b", {}, "Not sure? "), "Do not use the link. Type the address of the site yourself, or ring the number you already have."),
      r.pics.length > 0 && el("p.note", {}, r.pics.length === r.pages ? (r.pages === 1 ? "The page is a picture. Links are looked for, words are not." : "The pages are pictures. Links are looked for, words are not.") : `P${onPages(r.pics).slice(1)} ${r.pics.length === 1 ? "is a picture" : "are pictures"}. Links are looked for there, words are not.`), r.failed.length > 0 && el("p.note", {}, `The words on ${onPages(r.failed)} could not be read. The links there are in the list.`));
    const id = uid(); put(list,
      (r.special.length > 0 || r.boxes > 0) && group("Not a normal link", "s" + id, some(r.special, 12, specialCard, "", "div"), r.boxes > 0 && card(el("h3.lkl-f", {}, sign(), "Scripts in the boxes of the form"), el("p.lkl-why", {}, `${many(r.boxes, "script")} can run while boxes are filled in. Forms often use them to add up or to check a date. What they do is not checked here.`, r.boxNames.length > 0 && [" This address stands in them: ", hostName(r.boxNames[0].a)]))),
      n > 0 && group(n > 1 ? "Sites, the ones to look at first on top" : "The site", "w" + id, some(r.web, 30, (l) => siteCard(l), "sites", "div")),
      r.people.length > 0 && group("Email and telephone", "p" + id, some(r.people, 20, (x) => card(el("h4.lkl-who", {}, el("span.small", {}, x.a.kind === "mail" ? "Writes an email to" : x.a.scheme?.startsWith("sms") ? "Writes a message to" : "Calls"), " ", el("b", { dir: "ltr" }, visible(x.a.to) || "Nobody is named")), el("ul.lkl-items", {}, item(x))), "of these", "div")),
      r.part.length > 0 && group("Not a full address", "c" + id, some(r.part, 10, (x) => card(el("p.lkl-code.lkl-what", { dir: "ltr" }, visible(x.a.raw) || "Empty"), el("p.lkl-why", {}, "No site can be read from it. It may be cut off."), el("ul.lkl-items", {}, item(x))), "of these", "div")),
      r.text.length > 0 && group("Written as text, not links", "t" + id, el("p", {}, "Many readers turn these into links by themselves."), some(r.text, 20, (l) => siteCard(l, true), "sites", "div")),
      el("p.acts", {}, shown.length + r.special.length + r.part.length > 0 && button("Save this list", saveList, ".ghost")), el("p.small", {}, "This tells where a link leads, not what is there. Codes in pictures, such as QR codes, are not read."));
    watch(list); save.hidden = !(r.links || r.special.length || r.boxes); bar.hidden = save.hidden; ans.hidden = false; voice.textContent = [title, other.length && `Also in the file: ${and(other)}`, odds && many(odds, "address has", "addresses have") + " something to look at"].filter(Boolean).join(". ") + "."; auto();
  }

  /* ---------- The page beside the list, on a wide screen ---------- */
  const auto = () => { if (!r) return; const li = cur?.isConnected ? cur : [...list.querySelectorAll(".lkl-i")].find((x) => x.x().boxes.length); two.classList.toggle("on", wide.matches && !!li); if (wide.matches && li) pick(li); else pane.hidden = true; }; wide.addEventListener?.("change", auto);
  function pick(li) { cur?.showB.setAttribute("aria-pressed", "false"); cur?.classList.remove("on"); cur = li; if (!wide.matches) return large(li.x()); li.showB.setAttribute("aria-pressed", "true"); li.classList.add("on"); pane1(li); }
  async function pane1(li) {
    const p = li.x(), my = me; pane.hidden = false; const mine = (pane1.n = (pane1.n || 0) + 1), rings = (v) => p.boxes.map(([x, y, w, h]) => el("u.lkl-ring", { "aria-hidden": "true", style: { left: (x / v.width) * 100 + "%", top: (y / v.height) * 100 + "%", width: (w / v.width) * 100 + "%", height: (h / v.height) * 100 + "%" } }));
    try {
      if (drawn?.page !== p.page || drawn.of !== my) { const src = await page(p.page); if (mine !== pane1.n || my !== me) return; const c = el("canvas", { role: "img" }); c.width = src.width; c.height = src.height; c.getContext("2d").drawImage(src, 0, 0); drawn = { page: p.page, of: my, c, v: { width: src.width / src.k, height: src.height / src.k } }; }
      drawn.c.setAttribute("aria-label", `Page ${num(p.page + 1)} with the place marked`); const box = el("div.lkl-pic", {}, drawn.c, rings(drawn.v)), hold = el("div.lkl-hold", {}, box); put(pane, el("p.lkl-cap", {}, el("b", {}, `Page ${num(p.page + 1)}`), button("See it large", () => large(p))), hold); hold.scrollTop = Math.max(0, (p.boxes[0][1] / drawn.v.height) * box.offsetHeight - hold.clientHeight / 2);
    } catch (e) { if (mine === pane1.n && my === me) { console.warn(e); put(pane, el("p.muted", {}, "This page could not be drawn.")); } }
  }

  /* ---------- Saving ---------- */
  function saveList() {
    const T = [`Links in ${f.name}`, `Read on ${new Date().toLocaleDateString(dayWay, { day: "numeric", month: "short", year: "numeric" })}`, "Signs such as [.] were put into the addresses so that they cannot be tapped.", ""], t = (s) => tame(visible(s)), at = (x) => x.places.slice(0, 200).map((p) => "    " + (p.page == null ? placeOf(p) : `Page ${num(p.page + 1)}`) + (p.at ? ` (${p.at.replace(/\.$/, "")})` : "") + (p.words ? `: "${t(p.words)}"` : "")), fl = (x) => x.flags.map((q) => `    ! ${q.k === "words" ? `The words say one ${kindOf(x.a)}, the link goes to another: ${t(q.said.text)}` : FLAG[q.k]}`), H = (s) => T.push(s, "");
    if (r.special.length || r.boxes) { H("NOT A NORMAL LINK"); for (const x of r.special) T.push(`${HOW[x.how]}${x.how === "script" ? "" : ": " + t(x.what)}`, ...(x.names || []).map((n) => "    " + t(n.text)), ...fl(x), ...at(x), ""); if (r.boxes) T.push(`Scripts in the boxes of the form: ${num(r.boxes)}`, ""); }
    for (const [title, ls] of [["LINKS TO WEBSITES", r.web], ["WRITTEN AS TEXT, NOT LINKS", r.text]]) if (ls.length) { H(title); for (const l of ls) { T.push(t(l[0].a.labels.slice(l[0].a.at).join(".")) + (l[0].a.foreign ? ` (${t(l[0].a.site)})` : "")); for (const x of l) T.push("  " + t(x.text || x.a.raw), ...fl(x), ...at(x)); T.push(""); } }
    if (r.people.length) { H("EMAIL AND TELEPHONE"); for (const x of r.people) T.push("  " + t(x.a.to), ...fl(x), ...at(x)); T.push(""); } if (r.part.length) { H("NOT A FULL ADDRESS"); for (const x of r.part) T.push("  " + (t(x.a.raw) || "(empty)"), ...at(x)); T.push(""); }
    T.push("This list tells where a link leads, not what is there. Codes in pictures are not read."); const o = out(stem(f.name) + "-links.txt", "\ufeff" + T.join("\r\n")); download(o.blob, o.name); toast(`Saved ${o.name}`);
  }
  async function clean() {
    const my = me, x = f, was = r; res.hidden = true; const got = await job(m, save, async (say) => { say(0.1, "Taking the links out"); const b = await without(x, was); say(0.6, "Reading the copy again"); return { b, now: await readLinks({ ...x, bytes: b }, (p) => say(0.6 + p * 0.4, "Reading the copy again")) }; }); if (!got || my !== me) return;
    const now = got.now, left = now.links + now.special.length, gone = was.links + sum(was.special) - now.links - sum(now.special), t = sum(now.text) || 0;
    results(res, [out(stem(x.name) + "-no-links.pdf", got.b)], { did: "Took out the links", note: [`${was.special.length ? many(gone, "link or action", "links and actions") : many(gone, "link")} ${gone === 1 ? "was" : "were"} taken out. The words stay on the page.`, left ? `The copy was read again and still has ${many(left, "link or action", "links or actions")}.` : "The copy was read again and has no links that lead out of it.", now.boxes && "The scripts in the boxes of the form are still there.", t && `${many(t, "address is", "addresses are")} written as text. Many readers turn those into links again.`, was.signed && "The digital signature does not count in this copy. Keep the first file too."].filter(Boolean).join(" ") });
  }
  addEventListener("pagehide", () => live?.then((j) => j.loadingTask.destroy(), () => {}), { once: true });
  return sh.dz;
};
export default { "where-links-lead": { mount } };
