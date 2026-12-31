// Can the text be copied? Shows one line of each page beside what comes out when it is copied, reads wrong pages again from their picture, and repairs pasted text. The looking is in copyable.js, the new file in retext.js.
import { el, openJs, render, out, stem, size, plural, tick, UserError, LANGS, CODE, langName, sorted, keepLang, glue } from "./core.js";
import { dropzone, meter, busy, results, toast, field } from "./ui.js";
import { look, cut, reader, drop, mend, letters, BAD, script } from "./copyable.js";

const MARK = { good: ["✓", "Good"], bad: ["!", "Wrong"], pic: ["▢", "Picture"], empty: ["–", "Empty"], fresh: ["✓", "New text"], hard: ["?", "Not readable"] };
const calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches, many = (n) => (n === 1 ? "1 page" : `${n} pages`);
/** Text with every sign that has no letter drawn as a box. */
const shown = (s) => { const r = []; for (const c of [...s.slice(0, 220)]) if (BAD.test(c)) r.push(el("i.bl-no", { "aria-label": "box" }, "")); else if (typeof r.at(-1) === "string") r[r.length - 1] += c; else r.push(c); return r; };
const ago = (ms) => { const s = Math.round(ms / 1000); return s < 8 ? "a few seconds left" : s < 55 ? `about ${Math.ceil(s / 10) * 10} seconds left` : `about ${plural(Math.max(1, Math.round(s / 60)), "minute")} left`; };

/** Cuts the picture of a long line into pieces that can be read on a narrow screen, at gaps between the words. */
function wrap(c, wide, high, rtl) {
  const k = high / c.height, n = Math.min(4, Math.ceil((c.width * k) / wide)), box = []; if (n < 2) return [c]; const d = c.getContext("2d").getImageData(0, 0, c.width, c.height).data, ink = new Float32Array(c.width), ground = d[0] + d[1] + d[2];
  for (let y = 0; y < c.height; y += 2) for (let x = 0; x < c.width; x++) { const i = (y * c.width + x) * 4; if (Math.abs(d[i] + d[i + 1] + d[i + 2] - ground) > 120) ink[x]++; }
  let from = 0; for (let j = 1; j <= n; j++) {
    let to = c.width; if (j < n) { const aim = (c.width * j) / n, near = c.height * 2.5; let best = -1e9; for (let x = Math.max(from + 1, Math.round(aim - near)); x < Math.min(c.width, aim + near); x++) { let free = 0; while (free < c.height && x + free < c.width && !ink[x + free]) free++; const v = Math.min(free, c.height * 0.4) * 6 - Math.abs(x - aim) * 0.3; if (v > best) { best = v; to = x + Math.floor(free / 2); } x += free; } }
    const p = el("canvas"); p.width = Math.max(1, to - from); p.height = c.height; p.getContext("2d").drawImage(c, -from, 0); box.push(p); from = to;
  } return rtl ? box.reverse() : box;
}

function mount(root) {
  let F = null, doc = null, L = null, cur = null, at = 0, working = false, run = 0, langs = new Set(), shut = false;
  const m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), bt = (t, f, cls = ".ghost.small", a = {}) => el("button.btn" + cls, { type: "button", onclick: f, ...a }, t);
  const dz = dropzone({ label: "Choose a PDF", onfiles: ([f]) => open(f) }), file = el("p.small.bl-file", { hidden: true });

  /* Pasted text */
  const paste = el("textarea", { rows: "3", spellcheck: false, dir: "auto", oninput: fix }), fixed = el("p.bl-text", { dir: "auto" }), said = el("p.small", { role: "status" }), copyB = bt("Copy the text", async () => { try { await navigator.clipboard.writeText(fixed.textContent); toast("Copied."); } catch { toast("This browser did not allow copying. Select the text and copy it by hand."); } }), mended = el("div.bl-fixed", { hidden: true }, el("h3", {}, "Repaired"), fixed, el("p.acts", {}, copyB));
  const pasted = el("section.step.bl-paste", {}, el("h2", {}, "Or only a piece of text"), el("div.bl-area", {}, field("Paste the odd text here", paste, "For example “cafÃ©”. No file is needed.")), mended, said);
  function fix() {
    const s = paste.value, r = s.trim() ? mend(s) : null, lost = /\uFFFD/.test(s); mended.hidden = !r; fixed.textContent = r?.text || "";
    said.textContent = !s.trim() ? "" : r ? `This is a known mix-up. ${lost ? "A sign like \uFFFD is a letter that is lost for good. " : ""}Read it through before you use it.` : lost ? "A sign like \uFFFD means that the letter itself is lost. It cannot be brought back from the text. Open the PDF above and read the page again." : "No known mix-up was found in this text. If it looks wrong, open the PDF above and read the page again.";
  }

  /* The answer, the pages, the two boxes */
  const answer = el("h2", { tabindex: "-1" }), sub = el("p.bl-sub"), lock = el("p.note", { hidden: true }, "The maker of this PDF switched copying off. That is why some programs copy nothing. It is not a fault of the letters."), strip = el("ul.bl-pages", { "aria-label": "Pages", onkeydown: keys }), side = el("div.bl-side", {}, strip);
  const title = el("h3"), see = el("div.bl-see", { role: "img" }), get = el("p.bl-text", { dir: "auto" }), getT = el("h4"), again = bt("Show another line", () => { at++; draw(); }, ".ghost.small"), tick1 = el("input", { type: "checkbox", id: "bl-this", onchange: () => { cur.on = tick1.checked; show(); if (cur.r) draw(); } }), tickL = el("label", { for: "bl-this" }, "Read this page again"), pick = el("div.fld.ck", {}, tickL, tick1), other = bt("Read the picture instead", () => { cur.r = null; show(); draw(); go.focus(); }), old = bt("Keep the old text", () => { cur.on = false; show(); draw(); tick1.focus(); }), keep = el("p.acts", { hidden: true }, other, old), why = el("p.small.bl-why");
  const boxes = el("div.bl-boxes", { "aria-live": "polite" }, title, el("div.bl-box", {}, el("h4", {}, "What you see"), see), el("div.bl-box", {}, getT, get), why, again, pick, keep);
  const work = el("section.step", { hidden: true }, answer, sub, lock, el("div.bl-two", {}, side, boxes), el("p.note", {}, "We compare the text with the picture of the page. A few wrong letters can stay unseen."));
  const near = el("div"), far = el("div"), box1 = (k) => el("label", {}, el("input", { type: "checkbox", value: k, onchange: (e) => { e.target.checked ? langs.add(k) : langs.delete(k); show(); } }), el("span", { lang: CODE[k] }, langName(k)));
  /** The languages of the file and of the browser stand first, the others wait in a fold. */
  const deal = () => { const [a, b] = sorted(), first = [...new Set([...langs, ...a])]; near.replaceChildren(...first.map(box1)); far.replaceChildren(...b.filter((k) => !first.includes(k)).map(box1)); };
  const lang = el("fieldset.bl-langs", {}, el("legend", {}, "Which language is on the page?"), el("p.small", {}, "Choose only what is there. Each one makes reading slower."), near, el("details.plus", {}, el("summary", {}, "More languages"), far)), no = el("p.small"), ask = el("section.step", { hidden: true }, el("h2", {}, "Read it again"), lang, no);
  const go = bt("", () => act(), ""), half = bt("", save, ".ghost"), end = el("section.step.run", { hidden: true }, el("p.acts", {}, go, half), m.box);
  root.append(el("div.plate.work.bl", {}, el("section.step", {}, el("h2", {}, "1. Your file"), dz.box, file), pasted, work, ask, end), res);

  const key = () => [...langs].sort().join("+"), read = (p) => !!p.r && (p.r.fix || p.r.key === key()), state = (p) => (p.on && read(p) ? (p.r.ok ? "fresh" : "hard") : p.state), todo = () => L.pages.filter((p) => p.on && !read(p)), fresh = () => L.pages.filter((p) => p.on && read(p) && p.r.ok), sig = () => (L ? key() + "|" + fresh().map((p) => p.i + (p.r.fix ? "t" : "")) : "");
  res.sig = sig; const late = () => { if (!res.hidden) res.late?.(); };

  /* Pages in a row */
  let want = [], drawing = false; const io = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting) { io.unobserve(e.target); want.push(e.target.p); } pump(); }, { rootMargin: "200px" });
  async function pump() {
    if (drawing || working) return; drawing = true; const me = run;
    while (want.length && me === run && !working) { const p = want.shift(); try { const pg = await doc.getPage(p.i + 1), c = await render(pg, { width: 150 }); if (me === run) p.pic.replaceChildren(c); } catch (e) { if (me === run && working) { want.unshift(p); break; } } await tick().catch(() => {}); }
    drawing = false; if (want.length && !working && me !== run) pump();
  }
  function rowOf() {
    io.disconnect(); want = []; strip.replaceChildren(...L.pages.map((p) => { p.pic = el("span.bl-pic", { style: { aspectRatio: `${p.w} / ${p.h}` } }); p.mark = el("span.bl-mark"); p.b = el("button", { type: "button", tabindex: "-1", onclick: () => choose(p) }, p.pic, el("b", {}, String(p.i + 1)), p.mark); p.b.p = p; io.observe(p.b); return el("li", {}, p.b); })); side.hidden = L.pages.length < 2; work.classList.toggle("one", L.pages.length < 2);
  }
  function keys(e) { const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key], n = L?.pages.length; if (!n || (!d && e.key !== "Home" && e.key !== "End")) return; e.preventDefault(); const p = L.pages[e.key === "Home" ? 0 : e.key === "End" ? n - 1 : Math.min(n - 1, Math.max(0, cur.i + (getComputedStyle(strip).direction === "rtl" && /Left|Right/.test(e.key) ? -d : d)))]; choose(p); p.b.focus({ preventScroll: true }); }
  function choose(p) {
    cur = p; at = 0; for (const q of L.pages) { q.b.setAttribute("aria-current", String(q === p)); q.b.tabIndex = q === p ? 0 : -1; }
    const a = p.b.getBoundingClientRect(), s = strip.getBoundingClientRect(); if (a.left < s.left || a.right > s.right) strip.scrollLeft += a.left - s.left - s.width / 2 + a.width / 2; if (a.top < s.top || a.bottom > s.bottom) strip.scrollTop += a.top - s.top - s.height / 2 + a.height / 2; show(); draw();
  }

  /* The two boxes */
  /** Lines of a page to look at: {box, text, rot}. After reading again, the same places with the new text. */
  function linesOf(p) {
    const st = state(p); if (st === "fresh") {
      const r = p.r, k = r.scale, by = new Map(); for (const w of r.words) (by.get(w.line) || by.set(w.line, []).get(w.line)).push(w);
      const ls = [...by.values()].map((ws) => ({ text: ws.map((w, i) => w.s + (ws[i + 1] ? glue(w.s, ws[i + 1].s) : "")).join(""), n: letters(ws.map((w) => w.s).join("")), rot: r.rot, box: { x: Math.min(...ws.map((w) => w.x0)) / k, x2: Math.max(...ws.map((w) => w.x1)) / k, y: Math.max(...ws.map((w) => w.y1)) / k - ((ws[0].line.y1 - ws[0].line.y0) / k) * 0.22, size: Math.max(6, (ws[0].line.y1 - ws[0].line.y0) / k) } }));
      const old = p.lines.filter((l) => letters(l.s) || BAD.test(l.s)), place = (l) => { const i = old.findIndex((o) => Math.abs(o.y - l.box.y) < o.size && o.x < l.box.x2 && o.x2 > l.box.x); return i < 0 ? 999 - Math.min(l.n, 45) : i; }; return ls.sort((a, b) => place(a) - place(b));
    }
    return p.lines.filter((l) => !l.ang).map((l) => ({ text: l.s.trim(), rot: p.rot, box: l }));
  }
  let turn = 0;
  async function draw() {
    const p = cur, me = ++turn, st = state(p), ls = linesOf(p), l = ls[at % Math.max(1, ls.length)], pic = st === "pic" || (st === "hard" && !l); title.textContent = L.pages.length > 1 ? `Page ${p.i + 1}` : "One line of the page"; getT.textContent = st === "fresh" ? "What you get now" : "What you get when you copy";
    again.hidden = ls.length < 2 || pic; get.classList.toggle("none", pic || !l); get.replaceChildren(...(pic || !l ? [st === "empty" ? "Nothing. There is no text on this page." : "Nothing. This page is a picture."] : shown(l.text)));
    see.setAttribute("aria-label", pic || !l ? `Page ${p.i + 1} as it looks` : st === "good" || st === "fresh" ? "The line in the picture of the page" : "The line as it looks on the page");
    try {
      const pg = await doc.getPage(p.i + 1), w = Math.max(200, see.clientWidth - 24), z = Math.min(2, devicePixelRatio || 1); let l2;
      if (l && !pic) { const big = 30, c = await cut(pg, l.rot, l.box, Math.min(6, Math.max(1.2, (big * z) / (l.box.size * 1.42), (w * z) / Math.max(40, l.box.x2 - l.box.x + l.box.size) / 1.6))); l2 = wrap(c, w, Math.min(c.height, big * z * 1.1) / z, /Arabic|Hebrew/.test(script(l.text))); }
      else { const c = await render(pg, { width: Math.min(w, 420) * z }), h = Math.min(c.height, Math.round(c.width * 0.62)), o = el("canvas"); o.width = c.width; o.height = h; o.getContext("2d").drawImage(c, 0, 0); l2 = [o]; }
      if (me === turn) { const tall = Math.min(46, ...l2.map((c) => (w * c.height) / c.width)); for (const c of l2) c.style.width = (l && !pic ? (c.width / c.height) * tall : Math.min(w, 420)) + "px"; see.replaceChildren(...l2); }
    } catch (e) { if (me === turn && !working) { console.warn(e); see.replaceChildren(el("p.small", {}, "This part of the page could not be shown.")); } }
  }

  /* Words of the page, for the state it is in */
  function show() {
    if (!L) return; const ps = L.pages, by = (s) => ps.filter((p) => state(p) === s).length, n = ps.length, bad = by("bad"), pic = by("pic"), good = by("good"), fr = by("fresh"), hard = by("hard"), empty = by("empty"), p = cur, left = todo(), done = fresh();
    answer.textContent = !left.length && done.length ? (hard ? "Some pages have new text" : "The new text is ready") : bad ? (bad === n - empty ? "The text comes out wrong" : "Some of it comes out wrong") : pic ? (pic === n - empty ? (pic === 1 ? "This page is a picture" : "These pages are pictures") : "Some pages are pictures") : hard ? "This cannot be read well" : good ? "The text can be copied" : "There is no text in this file";
    const list = [fr && `New text on ${many(fr)}. ${done.length && done.every((q) => q.r.fix) ? `It is a known mix-up, so the text itself was repaired. ${lostOf(done)}` : ""}Compare the two boxes, then make the PDF. Check names and numbers.`, bad && n > 1 && `Wrong on ${many(bad)}.`, bad && n < 2 && "What you see and what you copy are not the same.", pic && (n > 1 ? `${many(pic)} ${pic === 1 ? "is a picture" : "are pictures"} with no text in ${pic === 1 ? "it" : "them"}.` : "There is no text in it that could be copied."), good && (n > 1 ? `Nothing wrong was found on ${many(good)}.` : !bad && !pic && !fr && "Nothing wrong was found."), empty && n > 1 && `${many(empty)} ${empty === 1 ? "is" : "are"} empty.`, hard && `${many(hard)} cannot be read well and ${hard === 1 ? "stays" : "stay"} as ${hard === 1 ? "it is" : "they are"}. It may be another language than the ones chosen below, handwriting or a blurred page. Choose the right language and read again.`, L.blind && "The picture could not be compared this time, because the text reader did not load. Only the signs in the text were checked."];
    sub.textContent = list.filter(Boolean).join(" "); lock.hidden = !shut;
    for (const q of ps) { const s = state(q), [a, b] = MARK[s]; q.b.dataset.s = s; q.mark.replaceChildren(el("i", { "aria-hidden": "true" }, a), b); q.b.setAttribute("aria-label", `Page ${q.i + 1}, ${b}${q.on && s !== "fresh" && s !== "hard" ? ", will be read again" : ""}`); q.b.classList.toggle("on", q.on); }
    const st = state(p); tick1.checked = p.on; pick.hidden = st === "empty" || st === "fresh"; keep.hidden = st !== "fresh"; other.hidden = !p.r?.fix; old.hidden = p.state === "pic"; tickL.textContent = read(p) && p.r.ok ? "Use the new text" : p.state === "pic" ? "Read this page" : "Read this page again"; why.hidden = !(st === "hard" || (st === "fresh" && !p.r.fix) || (st === "good" && p.on) || (st === "bad" && p.bad.size && p.its.some((x) => letters(x.s) && !p.bad.has(x.f)))); why.textContent = st === "hard" ? "This cannot be read well." : st === "fresh" ? "If letters or accents are wrong, choose the right language below and read again." : st === "good" ? "The text of this page will be replaced by what is read from the picture." : "Only part of this page is wrong. The good text on it stays.";
    ask.hidden = !ps.some((q) => q.on && !q.r?.fix); for (const i of lang.querySelectorAll("input")) i.checked = langs.has(i.value); const name = L.lang && !Object.values(CODE).includes(L.lang) && own(L.lang);
    no.textContent = [name && `The file says that its language is ${name}. This page cannot read ${name} yet.`, "Not in the list? Then it cannot be read here yet. Other languages in Latin letters can be read as English, but accents may be lost."].filter(Boolean).join(" ");
    const all = left.length, none = all > 0 && !langs.size, wrong = left.every((q) => q.state === "bad") && all === ps.filter((q) => q.state === "bad").length;
    go.textContent = halted ? "Check again" : none ? "First choose the language" : all ? (left.every((q) => q.state === "pic") ? (all === 1 ? "Read the picture" : `Read the ${all} pictures`) : ps.length < 2 ? "Read the page again" : wrong ? (all === 1 ? "Read the wrong page again" : "Read the wrong pages again") : `Read ${many(all)} again`) : "Make the PDF"; go.disabled = working || none || (!all && !done.length);
    half.hidden = !(all && done.length); half.disabled = working; half.textContent = `Make it with ${many(done.length)}`; end.hidden = !(all || done.length || working); late();
  }
  const lostOf = (l) => { const n = l.reduce((s, q) => s + (q.r.gone || 0), 0); return n ? `${plural(n, "letter")} ${n === 1 ? "is" : "are"} lost for good and ${n === 1 ? "stays" : "stay"} as \uFFFD. ` : ""; };
  const own = (c) => { try { const n = new Intl.DisplayNames([c], { type: "language" }).of(c); return n && n !== c ? n : ""; } catch { return ""; } };
  let next = null, halted = false; // the look was stopped
  const lockUp = (on) => { working = on; lang.disabled = on; for (const n of [dz.box, pick]) n.inert = on; go.disabled = half.disabled = on; if (on) return; if (next) { const f = next; next = null; setTimeout(() => open(f)); } else pump(); };

  async function open(f) {
    if (working) { next = f; return; } // chosen in the moment a job was started
    // Nothing of the file before may stay.
    run++; turn++; drop(); doc?.loadingTask.destroy().catch(() => {}); doc = null; L = null; F = f; cur = null; res.hidden = true; res.replaceChildren(); work.hidden = ask.hidden = true; pasted.hidden = true; strip.replaceChildren(); see.replaceChildren(); get.replaceChildren();
    file.hidden = false; file.textContent = `${f.name} · ${size(f.size)} · ${plural(f.pages, "page")}${f.wasLocked && f.password ? " · opened with its password, a saved copy has none" : ""}`; shut = false; await check();
  }
  async function check() {
    const f = F, me = ++run; halted = false; end.hidden = false; half.hidden = true; go.textContent = "Read again"; lockUp(true);
    try {
      m.set(0.02, "Opening"); if (f.wasLocked) { const o = await openJs(new Uint8Array(await f.file.arrayBuffer()), f.password); try { const p = await o.getPermissions(); shut = !!p && ![...p].includes(16); } finally { await o.loadingTask.destroy(); } }
      doc = await openJs(f.bytes); const r = await look(doc, (p, t) => m.set(p, t)); m.done(); if (me !== run) return; L = r; langs = new Set([...r.langs].filter((k) => LANGS[k])); deal(); for (const p of L.pages) { p.on = p.state === "bad" || p.state === "pic"; p.lines = p.lines.filter((l) => l.s.trim()); if (p.fix) p.r = p.fix; }
      lockUp(false); work.hidden = false; rowOf(); choose(L.pages.find((p) => p.state === "bad") || L.pages.find((p) => p.state === "pic") || L.pages.find((p) => p.state === "good") || L.pages[0]); answer.focus({ preventScroll: true }); work.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
    } catch (e) { if (me !== run) return; if (m.stopping) { drop(); halted = true; } lockUp(false); doc = null; m.fail(e, f); go.textContent = "Check again"; halted = true; go.disabled = false; }
  }
  async function act() { if (working) return; if (halted) return check(); if (todo().length) return readAll(); return save(); }
  async function readAll() {
    const list = todo(), k = key(), codes = Object.keys(LANGS).filter((x) => langs.has(x)), t0 = []; let i = 0; keepLang(codes.join("+")); res.hidden = true; lockUp(true); const line = () => (list.length > 1 ? `Reading page ${list[i].i + 1}, ${i + 1} of ${list.length}` : "Reading the page") + (i > 1 ? `. ${ago((t0.reduce((a, b) => a + b, 0) / t0.length) * (list.length - i))[0].toUpperCase()}${ago((t0.reduce((a, b) => a + b, 0) / t0.length) * (list.length - i)).slice(1)}` : "");
    try {
      m.set(0.02, "Getting the text reader ready"); const { read } = await import("./retext.js"), w = await reader(codes.join("+"), (p) => { if (working && !m.stopping && i < list.length) m.set((i + p) / list.length, line()); });
      for (; i < list.length; i++) { const p = list[i], t = Date.now(); m.set(Math.max(0.02, i / list.length), line()); const r = await read(await doc.getPage(p.i + 1), p, w, p.state === "good"); p.r = { ...r, key: k }; t0.push(Date.now() - t); show(); lockUp(true); }
      m.done();
    } catch (e) { const off = m.stopping; if (off || !(e instanceof UserError)) drop(); m.fail(e, false, off && i ? { say: `Stopped. ${many(i)} of ${list.length} ${i === 1 ? "was" : "were"} read.` } : {}); lockUp(false); if (off) await back(); show(); draw(); return; }
    lockUp(false); const first = list.find((p) => p.r.ok) || list[0]; choose(first); answer.focus({ preventScroll: true }); work.scrollIntoView({ block: "start", behavior: calm() ? "auto" : "smooth" });
  }
  /** A stop also ends what was being drawn from the open file. */
  async function back() { try { await doc.getPage(1); } catch { doc = await openJs(F.bytes); } }
  async function save() {
    if (working) return; const list = fresh().map((p) => ({ p, r: p.r, all: p.state === "good" })), f = F; res.hidden = true; res.used = sig(); lockUp(true);
    try {
      m.set(0.02, "Saving"); const [{ build }, D] = await Promise.all([import("./retext.js"), import("./doubt.js").catch(() => null)]), b = await build(f, doc, list, (p, t) => m.set(p, t)); m.done(); if (b.left.length === list.length) throw new UserError("The pages would have looked different with the new text, so nothing was changed.");
      const outs = [out(`${stem(f.name)}-copyable.pdf`, b.bytes, { seen: { pages: list.filter((x) => !b.left.includes(x.p.i)).map((x) => x.p.i + 1), word: "New text" } })], n = list.length - b.left.length;
      results(res, outs, { html: b.seen.length ? D?.check({ file: f, doc: b.doc, pages: b.seen, texts: [], outs }) : null, note: [`${many(n)} ${n === 1 ? "has" : "have"} new text. ${n === 1 ? "It looks" : "They look"} the same as before.`, b.left.length && `Page ${b.left.map((i) => i + 1).join(", ")} would have looked different, so it was left as it was.`, n + b.left.length < L.pages.length && "The other pages were not touched.", "Check names and numbers.", shut && "The new file has no lock and allows copying. Make sure that you may use it that way."].filter(Boolean).join(" "), did: `New text on ${many(n)}` });
    } catch (e) { const off = m.stopping; m.fail(e, false); if (off) await back(); }
    lockUp(false); show();
  }
  return { take: dz.take };
}
export default { "broken-letters": { mount } };
