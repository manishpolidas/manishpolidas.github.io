// Merge, organise, rotate and delete: one board of page thumbnails.
import { $$, el, L, openJs, openLib, render, savePdf, out, stem, plural, embedPic, UserError, uid } from "./core.js";
import { dropzone, results, meter, toast } from "./ui.js";
import { carry } from "./ops-pages.js";

function mount(root, tool) {
  const merge = tool.id === "merge-pdf", srcs = new Map();
  let list = [], sel = new Set(), last = -1, undo = [], drag = null, before = 0;
  const grid = el("ol.thumbs", { "aria-label": "Pages" }), m = meter(), res = el("div.plate.out", { hidden: true }), info = el("span.small", { role: "status" });
  const dz = dropzone({ accept: ".pdf,image/*", multi: true, label: merge ? "Choose PDFs or pictures" : "Choose a PDF", onfiles: add });
  const B = (label, fn, title) => el("button.btn.ghost.small", { type: "button", onclick: fn, title }, label);
  const pick = () => (sel.size ? list.filter((p) => sel.has(p.id)) : null);
  const need = () => pick() || (toast("Select pages first: click them, or use Select all."), null);
  const files = el("ol.files", { hidden: true });
  const del = () => { const p = need(); if (!p) return; keep(); list = list.filter((x) => !sel.has(x.id)); sel.clear(); draw(); };
  const turn = (d) => { keep(); for (const p of pick() || list) p.rot = (p.rot + d + 360) % 360; draw(); };
  const bar = el("div.tools", {},
    B("Select all", () => { sel = new Set(sel.size === list.length ? [] : list.map((p) => p.id)); draw(); }), B("Odd", () => { sel = new Set(list.filter((_, i) => i % 2 === 0).map((p) => p.id)); draw(); }), B("Even", () => { sel = new Set(list.filter((_, i) => i % 2).map((p) => p.id)); draw(); }), el("i.sep"),
    B("Turn left", () => turn(-90)), B("Turn right", () => turn(90)), B("Delete", del),
    B("Copy", () => { const p = need(); if (!p) return; keep(); for (const x of p) list.splice(list.indexOf(x) + 1, 0, { ...x, id: uid() }); draw(); }),
    B("Add blank", () => { keep(); const at = sel.size ? Math.max(...list.map((p, i) => (sel.has(p.id) ? i : -1))) : list.length - 1, r = list[at]; list.splice(at + 1, 0, { id: uid(), blank: true, w: r?.w || 595.28, h: r?.h || 841.89, rot: 0, name: "Blank" }); draw(); }),
    B("Reverse", () => { keep(); list.reverse(); draw(); }), el("i.sep"), B("Undo", () => { const u = undo.pop(); if (u) { list = u; sel.clear(); draw(); } }));
  const go = el("button.btn", { type: "button", onclick: save }, "Save PDF");
  const s2 = el("section.step", { hidden: true }, el("h2", {}, "2. Your pages"), files, bar, el("p.small", {}, "Drag to move. Click to select, with Shift for a range. Arrow keys move the focused page; Delete removes it."), info, grid);
  root.append(el("div.plate.work", {}, el("section.step", {}, el("h2", {}, merge ? "1. Your files" : "1. Your file"), dz.box), s2, el("section.step", {}, el("p.acts", {}, go), m.box)), res);
  go.disabled = true;
  const keep = () => { undo.push(list.map((p) => ({ ...p }))); if (undo.length > 40) undo.shift(); };
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { io.unobserve(e.target); paint(e.target); } }), { rootMargin: "300px" });

  async function add(fs) {
    keep();
    for (const f of fs) {
      const s = { id: f.id, name: f.name, bytes: f.bytes, pdf: f.pdf, pics: new Map() };
      before += f.size;
      if (f.pdf) {
        s.js = await openJs(f.bytes);
        for (let i = 0; i < f.pages; i++) list.push({ id: uid(), src: s.id, i, rot: 0, name: f.name });
      } else if (f.type.startsWith("image/")) { try { const im = await createImageBitmap(f.file); s.size = [im.width, im.height]; list.push({ id: uid(), src: s.id, img: true, rot: 0, name: f.name }); } catch { toast(`This browser cannot read “${f.name}”.`); continue; } }
      srcs.set(s.id, s);
    }
    draw();
  }
  async function paint(li) {
    const p = list.find((x) => x.id === li.dataset.id); if (!p) return;
    const box = li.firstChild; let c;
    if (p.blank) { c = el("canvas"); c.width = 106; c.height = Math.round((106 * p.h) / p.w); }
    else {
      const s = srcs.get(p.src), k = p.i ?? 0;
      if (!s.pics.has(k)) s.pics.set(k, s.pdf ? s.js.getPage(k + 1).then(async (pg) => { const v = pg.getViewport({ scale: 1 }); const c = await render(pg, { scale: 220 / Math.max(v.width, v.height) }); return c.toDataURL("image/jpeg", 0.8); }) : Promise.resolve(URL.createObjectURL(new Blob([s.bytes], { type: "image/*" }))));
      c = el("img", { src: await s.pics.get(k), alt: "" });
    }
    c.style.transform = `rotate(${p.rot}deg)`; if (p.rot % 180) c.style.maxHeight = "106px";
    box.replaceChildren(c);
  }
  function draw() {
    io.disconnect(); res.hidden = true;
    const foc = document.activeElement?.dataset?.id;
    grid.replaceChildren(...list.map((p, i) => {
      const li = el("li" + (sel.has(p.id) ? ".on" : ""), { "data-id": p.id, draggable: true, tabindex: "0", role: "option", "aria-selected": String(sel.has(p.id)), "aria-label": `Page ${i + 1}, ${p.name}${p.i != null ? " page " + (p.i + 1) : ""}` }, el("div.pg"), el("small", { title: p.name }, `${i + 1}` + (srcs.size > 1 ? " · " + p.name : "")));
      li.onclick = (e) => { if (e.shiftKey && last >= 0) for (let k = Math.min(last, i); k <= Math.max(last, i); k++) sel.add(list[k].id); else sel.has(p.id) ? sel.delete(p.id) : sel.add(p.id); last = i; mark(); };
      li.onkeydown = (e) => {
        const d = { ArrowLeft: -1, ArrowUp: -1, ArrowRight: 1, ArrowDown: 1 }[e.key];
        if (d) { e.preventDefault(); if (i + d < 0 || i + d >= list.length) return; keep(); list.splice(i, 1); list.splice(i + d, 0, p); draw(); grid.querySelector(`[data-id="${p.id}"]`).focus(); }
        else if (e.key === " " || e.key === "Enter") { e.preventDefault(); li.onclick(e); }
        else if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); if (!sel.size) sel.add(p.id); del(); }
      };
      li.ondragstart = (e) => { drag = sel.has(p.id) ? list.filter((x) => sel.has(x.id)) : [p]; e.dataTransfer.effectAllowed = "move"; e.dataTransfer.setData("text/plain", ""); };
      li.ondragover = (e) => { if (drag) { e.preventDefault(); $$(".to", grid).forEach((x) => x.classList.remove("to")); li.classList.add("to"); } };
      li.ondragend = () => { drag = null; $$(".to", grid).forEach((x) => x.classList.remove("to")); };
      li.ondrop = (e) => { if (!drag) return; e.preventDefault(); e.stopPropagation(); if (!drag.includes(p)) { keep(); list = list.filter((x) => !drag.includes(x)); const after = e.offsetX > li.clientWidth / 2 && i === list.length + drag.length - 1; list.splice(list.indexOf(p) + (after ? 1 : 0), 0, ...drag); } drag = null; draw(); };
      touch(li, p);
      io.observe(li); return li;
    }));
    if (foc) grid.querySelector(`[data-id="${foc}"]`)?.focus();
    const order = [...new Set(list.map((p) => p.src).filter(Boolean))];
    files.hidden = order.length < 2;
    files.replaceChildren(...order.map((id, k) => { const mv = (d) => { keep(); const o = [...order]; o.splice(k, 1); o.splice(k + d, 0, id); list = o.flatMap((s) => list.filter((p) => p.src === s)).concat(list.filter((p) => !p.src)); draw(); }; const s = srcs.get(id); return el("li", {}, el("span", {}, el("b", {}, s.name), el("i", {}, plural(list.filter((p) => p.src === id).length, "page"))), el("button.ib", { type: "button", "aria-label": `Move ${s.name} up`, disabled: !k, onclick: () => mv(-1) }, "↑"), el("button.ib", { type: "button", "aria-label": `Move ${s.name} down`, disabled: k === order.length - 1, onclick: () => mv(1) }, "↓"), el("button.ib", { type: "button", "aria-label": `Remove ${s.name}`, onclick: () => { keep(); list = list.filter((p) => p.src !== id); draw(); } }, "×")); }));
    mark();
  }
  const mark = () => { $$("li", grid).forEach((n) => { const on = sel.has(n.dataset.id); n.classList.toggle("on", on); n.setAttribute("aria-selected", on); }); info.textContent = plural(list.length, "page") + (sel.size ? `, ${sel.size} selected` : ""); s2.hidden = !list.length && !undo.length; go.disabled = !list.length; };
  /** Touch: press and hold, then drag. */
  function touch(li, p) {
    let t, on = false;
    li.addEventListener("touchstart", () => { t = setTimeout(() => { on = true; li.style.opacity = 0.5; navigator.vibrate?.(15); }, 350); }, { passive: true });
    li.addEventListener("touchmove", (e) => { if (!on) return clearTimeout(t); e.preventDefault(); const q = e.touches[0], o = document.elementFromPoint(q.clientX, q.clientY)?.closest(".thumbs li"); $$(".to", grid).forEach((x) => x.classList.remove("to")); if (o && o !== li) o.classList.add("to"); if (q.clientY < 90) scrollBy(0, -14); else if (q.clientY > innerHeight - 90) scrollBy(0, 14); }, { passive: false });
    const end = () => { clearTimeout(t); if (!on) return; on = false; li.style.opacity = ""; const o = grid.querySelector(".to"); if (o) { const mv = sel.has(p.id) ? list.filter((x) => sel.has(x.id)) : [p], tgt = list.find((x) => x.id === o.dataset.id); if (!mv.includes(tgt)) { keep(); list = list.filter((x) => !mv.includes(x)); list.splice(list.indexOf(tgt), 0, ...mv); } } draw(); };
    li.addEventListener("touchend", (e) => { if (on) e.preventDefault(); end(); }); li.addEventListener("touchcancel", end);
    li.addEventListener("contextmenu", (e) => { if (matchMedia("(pointer:coarse)").matches) e.preventDefault(); });
  }
  async function save() {
    go.disabled = true; m.set(0.05, "Saving…");
    try {
      const outs = await build();
      m.done(); results(res, [outs], { note: `${plural(list.length, "page")} saved.` });
    } catch (e) { m.fail(e); }
    go.disabled = !list.length;
  }
  async function build() {
    if (!list.length) throw new UserError("There are no pages left to save.");
    const { PDFDocument, degrees } = await L.lib(), used = [...new Set(list.map((p) => p.src).filter(Boolean))], one = used.length === 1 && srcs.get(used[0]).pdf;
    const libs = new Map(); for (const id of used) if (srcs.get(id).pdf) libs.set(id, await openLib(srcs.get(id).bytes));
    const name = stem(srcs.get(used[0])?.name || "document") + (merge ? "-merged" : "-pages") + ".pdf";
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
    let k = 0;
    for (const p of list) {
      m.set(0.1 + (0.8 * k++) / list.length, "Placing pages…");
      let g;
      if (p.blank) g = d.addPage([p.w, p.h]);
      else if (p.img) { const im = await embedPic(d, srcs.get(p.src).bytes), z = Math.min(1, 841.89 / Math.max(im.width, im.height) ); g = d.addPage([im.width * z, im.height * z]); g.drawImage(im, { x: 0, y: 0, width: im.width * z, height: im.height * z }); }
      else g = d.addPage(copies.get(p.id));
      if (p.rot) g.setRotation(degrees((g.getRotation().angle + p.rot + 360) % 360));
    }
    return out(name, await savePdf(d));
  }
  return { take: dz.take };
}
const t = { mount };
export default { "merge-pdf": t, "organize-pdf": t, "rotate-pdf": t, "delete-pages": t };
