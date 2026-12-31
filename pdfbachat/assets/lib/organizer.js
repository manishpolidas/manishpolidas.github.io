// Merge, organise, rotate and delete: the pages lie on the desk as papers, the ones you tap are "in your hand".
// Merge can start each file (or each chapter of one file) on a front side: the empty pages are put in by settle() each time the desk is drawn, so they follow every move. Look: organizer.css.
import { bitmapOf, $, $$, el, L, openJs, openLib, render, savePdf, out, stem, plural, uprightPic, UserError, uid, rangeName, canvasOf } from "./core.js";
import { dropzone, results, meter, toast, busy } from "./ui.js";
import { carry, readOutline, writeOutline } from "./ops-pages.js";

const HUE = ["#FFD23F", "#7BE0B8", "#FF9EC4", "#FFB08A", "#BFD0FF", "#D9F06B"], letter = (k) => (k > 25 ? letter(Math.floor(k / 26) - 1) : "") + String.fromCharCode(65 + (k % 26));
// Shadow offset inside a turned picture, so that it always falls to the lower right.
const SHADE = { 0: ["3px", "4px"], 90: ["4px", "-3px"], 180: ["-3px", "-4px"], 270: ["-4px", "3px"] };
const PIC = { left: "M20 12H5M11 5l-7 7 7 7", right: "M4 12h15M13 5l7 7-7 7", turn: "M19 12a7 7 0 1 1-2-5M19 3v5h-5", copy: "M4 4h11v11H4zM9 9h11v11H9z", bin: "M4 7h16M9 7V4h6v3M6 7l1 14h10l1-14", all: "M4 12l5 5L20 6", plus: "M12 4v16M4 12h16", more: "M5 12h.01M12 12h.01M19 12h.01", blank: "M6 3h12v18H6z", swap: "M7 4v16M3 8l4-4 4 4M17 20V4M13 16l4 4 4-4" };
const svg = (d) => { const b = el("i"); b.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${d}"/></svg>`; return b.firstChild; };
const CLIP = "M88 44v42a27 27 0 0 1-54 0V30a19 19 0 0 1 38 0v52a10 10 0 0 1-20 0V44";

function mount(root, tool) {
  const merge = tool.id === "merge-pdf", srcs = new Map();
  let list = [], sel = new Set(), last = -1, undo = [], drag = null, before = 0, order = [], more = false, up;
  let front = false, off = new Set(), lay = {}; // front sides: is it on, the parts whose empty page was taken away by hand, what settle() found
  const grid = el("ol.thumbs", { "aria-label": "Pages. Arrow keys move a page, Space picks it up, Delete takes it out", role: "listbox", "aria-multiselectable": "true" }), m = meter({ stop: true }), res = el("div.plate.out", { hidden: true }), info = el("span", { role: "status" });
  const dz = dropzone({ accept: ".pdf,image/*", multi: true, label: merge ? "Choose PDFs or photos" : "Choose a PDF", onfiles: add });
  const B = (label, pic, fn, off) => el("button", { type: "button", onclick: fn, disabled: !!off }, svg(PIC[pic]), label);
  const real = () => list.filter((p) => !p.auto), held = () => real().filter((p) => sel.has(p.id));
  const files = el("ol.legend", { "aria-label": "Files, in order" });
  const del = () => { keep(); for (const p of list) if (p.auto && sel.has(p.id)) off.add(p.part); list = list.filter((x) => !sel.has(x.id)); sel.clear(); draw(); };
  const turn = (d) => { keep(); for (const p of sel.size ? held() : list) p.rot = (p.rot + d + 360) % 360; draw(); };
  const copy = () => { keep(); for (const x of held()) list.splice(list.indexOf(x) + 1, 0, { ...x, id: uid() }); draw(); };
  const step = (d) => { keep(); list = real(); const ix = list.map((_, i) => i); if (d > 0) ix.reverse(); for (const i of ix) { const j = i + d; if (sel.has(list[i].id) && list[j] && !sel.has(list[j].id)) [list[i], list[j]] = [list[j], list[i]]; } draw(); grid.querySelector(".on")?.scrollIntoView({ block: "nearest" }); };
  const blank = () => { keep(); const at = sel.size ? Math.max(...list.map((p, i) => (sel.has(p.id) ? i : -1))) : list.length - 1, r = list[at]; list.splice(at + 1, 0, { id: uid(), blank: true, w: r?.w || 595.28, h: r?.h || 841.89, rot: 0, name: "Blank" }); draw(); };
  const pickBy = (f) => { sel = new Set(list.filter((p, i) => !p.auto && f(p, i)).map((p) => p.id)); mark(); };
  const back = el("button.lnk", { type: "button", onclick: () => { const u = undo.pop(); if (u) { ({ list, front, off } = u); sel.clear(); draw(); } } }, "Undo"), down = el("button.lnk", { type: "button", onclick: () => { sel.clear(); mark(); } }, "Put down");
  const hb = el("div.hb", { role: "group", "aria-label": "What to do with the pages" }), go = el("button.go", { type: "button", onclick: save }), goText = el("span");
  go.append(goText); go.insertAdjacentHTML("beforeend", `<svg class="art" viewBox="0 0 120 120" aria-hidden="true" fill="none" stroke-width="11" stroke-linecap="round" style="overflow:visible"><path d="${CLIP}" stroke="#B93A0C" transform="translate(3 3)"/><path d="${CLIP}" stroke="#FF6B35"/></svg>`);
  const tile = el("button.addp", { type: "button", onclick: () => dz.inp.click() }, svg(PIC.plus), "Add paper");
  const first = el("div.plate.start", {}, dz.box), line = el("div.line", {}, info, down, back), lines = el("div", {}, line), dockin = el("div.dockin", {}, lines, hb, go, m.box), dock = el("div.dock", {}, dockin);
  const fck = el("input", { type: "checkbox", id: "fs-ck", "aria-describedby": "fs-say", onchange: () => { keep(); front = fck.checked; off = new Set(); draw(); if (front) grid.querySelector(".fs-e")?.scrollIntoView({ block: "center" }); } });
  const fname = el("b"), fsay = el("span", { id: "fs-say", role: "status" }), again = el("button.lnk", { type: "button", onclick: () => { keep(); off = new Set(); draw(); fck.focus(); } }, "Add them again");
  const fs = el("div.fs", { hidden: true }, el("label", { for: "fs-ck" }, fck, fname), el("div", {}, fsay, again)), tray = el("div.fs-tray", { hidden: true });
  /** Merge on a small screen: only the yellow button and Undo stay in sight, the rest scrolls with the page above them, and the tick stands before the first page, where a long file does not hide it. With a page in the hand its buttons are in the bar, as on a large screen. */
  const settleBar = () => {
    const small = matchMedia("(max-width:760px)").matches, now = small ? (sel.size ? "hand" : "slim") : "wide"; if (!merge || dock.dataset.bar === now) return;
    const a = document.activeElement, slim = now === "slim"; dock.dataset.bar = now; tray.hidden = !small;
    small ? files.after(fs) : dock.prepend(fs); fs.classList.toggle("fs-top", small); if (slim) { tray.append(lines, hb); go.after(back); } else { dockin.prepend(lines, hb); line.append(back); }
    if (a !== document.activeElement && s2.contains(a)) a.focus({ preventScroll: true });
  };
  const s2 = el("div.desk2", { hidden: true }, files, el("div.pages", {}, grid, tile), merge && tray, dock);
  if (merge) new ResizeObserver(settleBar).observe(dock);
  root.append(first, s2, res);
  tile.ondragover = (e) => { if (drag) { e.preventDefault(); aim(tile); } };
  tile.ondrop = (e) => { if (drag) { e.preventDefault(); e.stopPropagation(); place(drag); } };
  const aim = (n) => { $$(".to", s2).forEach((x) => x.classList.remove("to")); n?.classList.add("to"); };
  /** Move pages before another page, or to the end. */
  const place = (mv, tgt) => { drag = null; if (tgt && mv.includes(tgt)) return draw(); keep(); list = list.filter((x) => !mv.includes(x)); list.splice(tgt ? list.indexOf(tgt) : list.length, 0, ...mv); draw(); };
  const keep = () => { undo.push({ list: list.map((p) => ({ ...p })), front, off: new Set(off) }); if (undo.length > 40) undo.shift(); };
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { io.unobserve(e.target); paint(e.target); } }), { rootMargin: "300px" });

  /** Where the top bookmarks of a file lead, as page numbers from 0. A single one at the top, such as the title of a book, gives way to those below it. */
  async function chapters(js) {
    let l = (await js.getOutline()) || []; while (l.length === 1 && l[0].items?.length) l = l[0].items; const at = new Set();
    for (const b of l) try { const d = typeof b.dest === "string" ? await js.getDestination(b.dest) : b.dest, p = d?.[0]; if (p != null) at.add(typeof p === "number" ? p : await js.getPageIndex(p)); } catch {}
    return [...at].sort((a, b) => a - b);
  }
  /** What can start on a front side: "file", "chapter" (one file with bookmarks) or nothing. */
  const kind = () => { if (!merge) return ""; const c = order.length === 1 && srcs.get(order[0]).chap; return order.length > 1 ? (order.some((id) => srcs.get(id).pdf) ? "file" : "") : c && c.length + (c[0] > 0) > 1 ? "chapter" : ""; };
  /** Take the empty pages out and put them in again where a part would start on a back side. A part whose pages lie in several places has no start, so it is left alone. */
  function settle() {
    list = real(); order = [...new Set(list.map((p) => p.src).filter(Boolean))]; const what = kind(); lay = { what, n: 0, gone: 0, mixed: false }; if (!front || !what) return;
    const part = (p) => (what === "file" ? p.src : p.src + ":" + srcs.get(p.src).chap.filter((c) => c <= p.i).length), runs = new Map(), res = []; let was;
    for (const p of list) if (p.src && part(p) !== was) runs.set((was = part(p)), (runs.get(was) || 0) + 1);
    lay.mixed = [...runs.values()].some((n) => n > 1); was = null;
    for (const p of list) {
      const k = p.src && part(p);
      if (k && k !== was) { was = k; if (res.length % 2 && runs.get(k) < 2) { if (off.has(k)) lay.gone++; else { lay.n++; res.push({ id: "empty-" + k, auto: true, part: k, blank: true, rot: 0, name: "Empty page" }); } } }
      res.push(p);
    }
    list = res;
  }
  /** The tick for front sides, and what it did. */
  function tell() {
    const w = lay.what, n = list.length, some = front && lay.gone > 0; fs.hidden = !w || !list.length; fck.checked = front; fck.indeterminate = some; again.hidden = !some; if (fs.hidden) return;
    fname.textContent = w === "file" ? "Each file starts on a front side" : "Each chapter starts on a front side";
    fsay.textContent = !front ? `For printing on both sides. Adds an empty page where one is needed.${w === "chapter" ? " Chapters come from the bookmarks." : ""}` : `${some ? `Partly: ${plural(lay.gone, "empty page")} taken away by hand. ` : ""}${lay.n ? `${plural(lay.n, "empty page")} added. ` : some ? "" : "No empty page is needed. "}${plural(n, "page")}, ${plural(Math.ceil(n / 2), "sheet")}. ${lay.mixed ? `Pages of these ${w}s are mixed: an empty page is added only where a whole ${w} starts. ` : ""}Leave it off if you print on one side.`;
  }

  async function add(fs) {
    keep();
    for (const f of fs) {
      const s = { id: f.id, name: f.name, bytes: f.bytes, pdf: f.pdf, pics: new Map() };
      before += f.size;
      if (f.pdf) {
        s.js = await openJs(f.bytes);
        if (merge) chapters(s.js).then((c) => { s.chap = c; const was = lay.what; if (order.length !== 1 || order[0] !== s.id || kind() === was) return; if (front) draw(); else { lay.what = kind(); tell(); } }, () => {});
        for (let i = 0; i < f.pages; i++) list.push({ id: uid(), src: s.id, i, rot: 0, name: f.name });
      } else if (f.type.startsWith("image/")) { try { const im = await bitmapOf(f.file), k = Math.min(1, 300 / Math.max(im.width, im.height)); s.size = [im.width, im.height]; const c = canvasOf(im, im.width * k, im.height * k, "#fff"); im.close(); s.pics.set(0, c.toDataURL("image/jpeg", 0.8)); c.width = 0; /* the full photo is let go at once: 48 MB each for 12 megapixels */ list.push({ id: uid(), src: s.id, img: true, rot: 0, name: f.name }); } catch { toast(`This browser cannot read “${f.name}”.${/hei[cf]/i.test(f.type + f.name) ? " Save it as a JPG first, or open this page in Safari." : ""}`); continue; } }
      srcs.set(s.id, s);
    }
    draw();
  }
  async function paint(li) {
    const p = list.find((x) => x.id === li.dataset.id); if (!p) return;
    const box = li.firstChild; let c;
    if (p.auto) {
      const q = list[list.indexOf(p) - 1], s = q?.src && srcs.get(q.src), v = s?.pdf ? (await s.js.getPage(q.i + 1)).getViewport({ scale: 1 }) : null; let [w, h] = v ? [v.width, v.height] : s?.size || [q?.w || 595, q?.h || 842]; if (q?.rot % 180) [w, h] = [h, w];
      c = el("canvas"); c.width = Math.max(1, Math.round((300 * w) / Math.max(w, h))); c.height = Math.max(1, Math.round((300 * h) / Math.max(w, h))); c = el("img", { src: c.toDataURL(), alt: "" });
    } else if (p.blank) { c = el("canvas"); c.width = 106; c.height = Math.round((106 * p.h) / p.w); }
    else {
      const s = srcs.get(p.src), k = p.i ?? 0;
      if (!s.pics.has(k)) s.pics.set(k, s.pdf ? s.js.getPage(k + 1).then(async (pg) => { const v = pg.getViewport({ scale: 1 }); const c = await render(pg, { scale: 300 / Math.max(v.width, v.height) }); const u = c.toDataURL("image/jpeg", 0.8); c.width = 0; pg.cleanup(); return u; }) : "");
      c = el("img", { src: await s.pics.get(k), alt: "" });
    }
    if (p.rot % 180) c.style.maxHeight = matchMedia("(max-width:760px)").matches ? "100px" : "140px";
    box.replaceChildren(c); if (p.rot) { await c.decode?.().catch(() => {}); c.style.transform = `translateY(${p.rot % 180 ? (c.offsetWidth - c.offsetHeight) / 2 : 0}px) rotate(${p.rot}deg)`; }
  }
  function draw() {
    io.disconnect(); res.hidden = true;
    const foc = document.activeElement?.dataset?.id, at = [...grid.children].indexOf(document.activeElement);
    settle();
    grid.replaceChildren(...list.map((p, i) => {
      const k = order.indexOf(p.src), [sx, sy] = SHADE[p.rot];
      p.tag = p.auto ? "Empty page" : p.blank ? "Blank" : p.img ? letter(k) : order.length > 1 ? letter(k) + (p.i + 1) : String(p.i + 1);
      const li = el(p.auto ? "li.fs-e" : "li", { "data-id": p.id, draggable: !p.auto, tabindex: "0", role: "option", "aria-label": `${p.tag}, place ${i + 1}: ${p.auto ? `added so that the next ${lay.what} starts on a front side` : p.name}${p.i != null ? " page " + (p.i + 1) : ""}`, style: `--sx:${sx};--sy:${sy};--tc:${p.blank ? "#fff" : HUE[k % HUE.length]}` }, el("div.pg"), el("small", {}, p.tag));
      li.onclick = (e) => { if (e.shiftKey && last >= 0) for (let k = Math.min(last, i); k <= Math.max(last, i); k++) (k === i || !list[k]?.auto) && list[k] && sel.add(list[k].id); else sel.has(p.id) ? sel.delete(p.id) : sel.add(p.id); last = i; mark(); };
      li.onkeydown = (e) => {
        const d = { ArrowLeft: -1, ArrowUp: -1, ArrowRight: 1, ArrowDown: 1 }[e.key];
        if (d) { e.preventDefault(); const l = real(), at = l.indexOf(p); if (at < 0 || at + d < 0 || at + d >= l.length) return; keep(); list = l; list.splice(at, 1); list.splice(at + d, 0, p); draw(); grid.querySelector(`[data-id="${p.id}"]`).focus(); }
        else if (e.key === " " || e.key === "Enter") { e.preventDefault(); li.onclick(e); }
        else if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); if (!sel.size) sel.add(p.id); del(); }
        else if (e.key === "Escape") { sel.clear(); mark(); }
      };
      li.ondragstart = (e) => { drag = sel.has(p.id) ? held() : [p]; e.dataTransfer.effectAllowed = "move"; e.dataTransfer.setData("text/plain", ""); };
      li.ondragover = (e) => { if (drag) { e.preventDefault(); aim(li); } };
      li.ondragend = () => { drag = null; aim(); };
      li.ondrop = (e) => { if (!drag) return; e.preventDefault(); e.stopPropagation(); place(drag, p); };
      if (!p.auto) touch(li, p);
      io.observe(li); return li;
    }));
    if (foc) (grid.querySelector(`[data-id="${foc}"]`) || grid.children[Math.min(at, grid.children.length - 1)] || tile)?.focus();
    files.hidden = order.length < 2;
    files.replaceChildren(...order.map((id, k) => { const mv = (d) => { keep(); const o = [...order]; o.splice(k, 1); o.splice(k + d, 0, id); list = o.flatMap((s) => list.filter((p) => p.src === s)).concat(list.filter((p) => !p.src)); draw(); }; const s = srcs.get(id), n = el("li", { style: `--tc:${HUE[k % HUE.length]}` }, el("em", {}, letter(k)), el("span", {}, el("b", { title: s.name }, s.name), el("i", {}, plural(list.filter((p) => p.src === id).length, "page"))), el("button.ib", { type: "button", "aria-label": `Move ${s.name} earlier`, disabled: !k, onclick: () => mv(-1) }, "↑"), el("button.ib", { type: "button", "aria-label": `Move ${s.name} later`, disabled: k === order.length - 1, onclick: () => mv(1) }, "↓"), el("button.ib", { type: "button", "aria-label": `Remove ${s.name}`, onclick: () => { keep(); list = list.filter((p) => p.src !== id); draw(); } }, "×")); return n; }));
    mark();
  }
  const mark = () => {
    for (const id of sel) if (!list.some((p) => p.id === id)) sel.delete(id);
    $$("li", grid).forEach((n) => { const on = sel.has(n.dataset.id); n.classList.toggle("on", on); n.setAttribute("aria-selected", on); });
    const n = sel.size, h = held(), l = real(), k = h.length; // k: without the empty pages, which can only be taken away
    info.textContent = n === 1 ? (!k ? "An empty page is in your hand" : h[0].blank ? "A blank page is in your hand" : `Page ${h[0].tag} is in your hand`) : n ? `${n} pages are in your hand` : list.length ? "Tap a page to pick it up" : "The desk is empty";
    down.hidden = !n; back.disabled = !undo.length;
    const was = [...hb.children].indexOf(document.activeElement);
    hb.replaceChildren(...(n
      ? [B("Earlier", "left", () => step(-1), l.slice(0, k).every((p) => sel.has(p.id))), B("Later", "right", () => step(1), !k || l.slice(-k).every((p) => sel.has(p.id))), B("Turn", "turn", () => turn(90), !k), B("Copy", "copy", copy, !k), B("Remove", "bin", del)]
      : more ? [B("Odd", "all", () => pickBy((_, i) => i % 2 === 0)), B("Even", "all", () => pickBy((_, i) => i % 2)), B("Blank", "blank", blank), B("Reverse", "swap", () => { keep(); list.reverse(); draw(); }), B("Back", "left", () => { more = false; mark(); })]
        : [B("Pick all", "all", () => pickBy(() => true)), B("Turn all", "turn", () => turn(90)), B("More", "more", () => { more = true; mark(); })]).map((b) => (list.length ? b : ((b.disabled = true), b))));
    if (was >= 0) (hb.children[was]?.disabled ? hb.querySelector("button:not(:disabled)") : hb.children[was] || hb.lastChild)?.focus();
    goText.textContent = !list.length ? "Add paper to start" : merge ? `Clip ${plural(list.length, "page")} into one PDF` : `Make a PDF of ${plural(list.length, "page")}`;
    const open = list.length || undo.length; first.classList.toggle("gone", !!open); s2.hidden = !open; go.disabled = !list.length; busy(open); tell(); settleBar(); up?.();
  };
  /** Touch: press and hold, then drag. */
  function touch(li, p) {
    let t, on = false;
    li.addEventListener("touchstart", () => { t = setTimeout(() => { on = true; li.style.opacity = 0.5; navigator.vibrate?.(15); }, 350); }, { passive: true });
    li.addEventListener("touchmove", (e) => { if (!on) return clearTimeout(t); e.preventDefault(); const q = e.touches[0], o = document.elementFromPoint(q.clientX, q.clientY)?.closest(".thumbs li, .addp"); aim(o !== li && o); if (q.clientY < 90) scrollBy(0, -14); else if (q.clientY > dock.getBoundingClientRect().top - 40) scrollBy(0, 14); }, { passive: false });
    const end = () => { clearTimeout(t); if (!on) return; on = false; li.style.opacity = ""; const o = $(".to", s2); o ? place(sel.has(p.id) ? held() : [p], list.find((x) => x.id === o.dataset.id)) : draw(); };
    li.addEventListener("touchend", (e) => { if (on) e.preventDefault(); end(); }); li.addEventListener("touchcancel", end);
    li.addEventListener("contextmenu", (e) => { if (matchMedia("(pointer:coarse)").matches) e.preventDefault(); });
  }
  async function save() {
    go.disabled = true; m.set(0.05, "Saving…");
    try {
      const outs = await build(), what = did(); outs.seen = around(what);
      m.done(); results(res, [outs], { note: `${plural(list.length, "page")} in one file.${lay.n ? ` ${lay.n} of them ${lay.n > 1 ? "are" : "is"} empty, for printing on both sides.` : ""}`, did: what });
    } catch (e) { m.fail(e); }
    go.disabled = !list.length;
  }
  /** What was done, for the list of earlier versions: only when it was one plain thing, such as pages taken out. */
  function did() {
    const s = order.length === 1 && !list.some((p) => p.blank || p.img) && srcs.get(order[0]), ix = list.map((p) => p.i); if (!s || ix.some((x, k) => k && x <= ix[k - 1])) return;
    const say = (l) => { const t = rangeName(l); return !t.endsWith("etc") && `${l.length > 1 ? "pages" : "page"} ${t.replaceAll("-", " to ").replaceAll("_", ", ")}`; }, out = Array.from({ length: s.js.numPages }, (_, i) => i).filter((i) => !ix.includes(i)), rot = list.filter((p) => p.rot).map((p) => p.i), t = !!out.length !== !!rot.length && say(out.length ? out : rot);
    return t ? (out.length ? "Deleted " : rot.length === s.js.numPages ? "Turned all pages" : "Turned ") + (rot.length === s.js.numPages ? "" : t) : undefined;
  }
  /** What to show beside the result: the turned pages, or the pages that now follow a gap. */
  function around(what) {
    if (!what) return; if (what.startsWith("Turned")) return { pages: list.flatMap((p, k) => (p.rot ? k + 1 : [])) };
    const l = list.map((p, k) => [k + 1, p.i + 1]).filter(([, was], k) => was !== (k ? list[k - 1].i + 2 : 1)); return { pages: l.map((x) => x[0]), say: what + (l.length ? ". See what comes after" : ""), tag: Object.fromEntries(l.map(([k, was]) => [k, "Was page " + was])) };
  }
  async function build() {
    if (!list.length) throw new UserError("There are no pages left to save.");
    const { PDFDocument, PDFName, degrees } = await L.lib(), used = [...new Set(list.map((p) => p.src).filter(Boolean))], one = used.length === 1 && srcs.get(used[0]).pdf;
    const libs = new Map(); for (const id of used) if (srcs.get(id).pdf) libs.set(id, await openLib(srcs.get(id).bytes));
    const name = stem(srcs.get(used[0])?.name || "document") + (merge ? "-merged" : { "rotate-pdf": "-rotated", "organize-pdf": "-organised" }[tool.id] || "-pages") + ".pdf";
    // Same pages, same order: only turn them, so bookmarks, forms and links all stay.
    const straight = one && libs.get(used[0]).getPageCount() === list.length && list.every((p, i) => p.i === i);
    if (straight) {
      const d = libs.get(used[0]), has = new Map(list.map((p) => [p.i, p]));
      for (let i = d.getPageCount() - 1; i >= 0; i--) { const p = has.get(i); if (!p) d.removePage(i); else if (p.rot) { const g = d.getPage(i); g.setRotation(degrees((g.getRotation().angle + p.rot + 360) % 360)); } }
      return out(name, await savePdf(d));
    }
    const d = await PDFDocument.create({ updateMetadata: false }), copies = new Map();
    for (const [id, l] of libs) {
      // carry() keeps links and forms, and leaves out pages that were removed. Copy each run of pages in one go so shared fonts and pictures are stored once. A page used twice is copied twice.
      const want = list.filter((p) => p.src === id), seen = new Map();
      const rounds = []; for (const p of want) { const n = seen.get(p.i) || 0; (rounds[n] ||= []).push(p); seen.set(p.i, n + 1); }
      for (const r of rounds) (await carry(d, l, r.map((p) => p.i))).forEach((pg, k) => copies.set(r[k].id, pg));
    }
    let k = 0, prev;
    for (const p of list) {
      m.set(0.1 + (0.8 * k++) / list.length, "Placing pages…");
      let g;
      if (p.auto) { const b = prev.getCropBox(), U = PDFName.of("UserUnit"), u = prev.node.get(U); g = d.addPage([b.width, b.height]); g.setRotation(prev.getRotation()); if (u) g.node.set(U, u); }
      else if (p.blank) g = d.addPage([p.w, p.h]);
      else if (p.img) { const im = await uprightPic(d, srcs.get(p.src).bytes), z = Math.min(1, 841.89 / Math.max(im.width, im.height) ); g = d.addPage([im.width * z, im.height * z]); g.drawImage(im, { x: 0, y: 0, width: im.width * z, height: im.height * z }); }
      else g = d.addPage(copies.get(p.id));
      if (p.rot) g.setRotation(degrees((g.getRotation().angle + p.rot + 360) % 360));
      prev = g;
    }
    // The bookmarks of each file come along and lead to where their pages are now.
    {
      const sift = (l, to) => l.flatMap((b) => { const kids = sift(b.kids, to); return to.has(b.page) ? [{ ...b, page: to.get(b.page), kids }] : kids; });
      const tree = order.filter((id) => libs.has(id)).flatMap((id) => { const to = new Map(); list.forEach((p, n) => p.src === id && !to.has(p.i) && to.set(p.i, n)); return sift(readOutline(libs.get(id)), to); });
      if (tree.length) writeOutline(d, tree);
    }
    if (one) { const l = libs.get(used[0]); for (const k of ["Title", "Author", "Subject"]) try { const t = l["get" + k](); if (t) d["set" + k](t); } catch {} if (l.catalog.getViewerPreferences()?.getDisplayDocTitle()) d.catalog.getOrCreateViewerPreferences().setDisplayDocTitle(true); }
    return out(name, await savePdf(d));
  }
  if (tool.id === "rotate-pdf") import("./upright.js").then((u) => { up = u.default({ get list() { return list; }, get sel() { return sel; }, srcs, grid, s2, m, info, hb, go, B, keep, draw, mark }); mark(); }, () => {});
  return { take: dz.take };
}
const t = { mount };
export default { "merge-pdf": t, "organize-pdf": t, "rotate-pdf": t, "delete-pages": t };
