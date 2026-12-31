// Images to PDF: the pictures as a grid that can be put in order, with the hands and keys of Merge (grid.js). Look: grid.css.
// Only a small copy of each picture is kept, about 10 KB. They are made one after another, those in view first, so that never more than one photo is open at full size.
import { $$, el, bitmapOf, canvasOf, plural, size, toBlob } from "./core.js";
import { toast } from "./ui.js";
import { act, KEYS, shelf, svg } from "./grid.js";

const SIDE = 280, isTiff = (f) => /\.tiff?$/i.test(f.name) || f.type === "image/tiff";
/** A small copy as an address, "" when this browser cannot show it. */
async function small(f) {
  let im = null, c;
  try {
    if (isTiff(f)) { if (f.size > 2e7) return ""; const [t] = await (await import("./tiff.js")).decodeTiff(new Uint8Array(await f.file.arrayBuffer()), f.name); im = t.canvas; }
    else im = await createImageBitmap(f.file, { resizeWidth: SIDE * 2, resizeQuality: "medium" }).catch(() => bitmapOf(f.file));
    const k = Math.min(1, SIDE / Math.max(im.width, im.height)); c = canvasOf(im, Math.max(1, im.width * k), Math.max(1, im.height * k), "#fff"); return URL.createObjectURL(await toBlob(c, "image/jpeg", 0.8));
  } catch { return ""; } finally { im?.close?.(); if (im?.getContext) im.width = 0; if (c) c.width = 0; }
}
/** p: from runner() in ui.js: {get() the files, set(list), dz, bar() the bar with the main button} -> {box, draw()} */
export function photos({ get, set, dz, bar }) {
  const sel = new Set(), pics = new Map(), want = new Set(), grid = el("ol.thumbs.pics", { role: "listbox", "aria-multiselectable": "true", "aria-label": `Pictures. ${KEYS}` }), tip = el("p.small", {}, matchMedia("(pointer:coarse)").matches ? "Hold a picture and drag it to its place. Or tap it and use the buttons at the bottom." : "Drag a picture to its place. Or click it and use the buttons at the bottom.");
  const more = el("button.pics-add", { type: "button", onclick: () => dz.inp.click() }, svg("plus"), "Add more"), info = el("span", { role: "status" }), down = el("button.lnk", { type: "button", onclick: () => { sel.clear(); mark(); } }, "Put down"), hb = el("div.hb", { role: "group", "aria-label": "What to do with the pictures" }), hand = el("div.pics-hand", { hidden: true }, el("div.line", {}, info, down), hb);
  const box = el("div.pics-box", { hidden: true }, tip, el("div.pics-lay", {}, grid, more)), snap = () => ({ list: [...get()] });
  const S = shelf({ grid, scope: box, tile: more, all: get, put: set, sel, mark: () => mark(), snap, back: (u) => set(u.list), keep() {}, del: () => del(), say: (f) => f.name, word: "picture", foot: () => bar().getBoundingClientRect().top });
  function del() { const was = [...get()], l = was.filter((f) => !sel.has(f.id)), n = was.length - l.length; sel.clear(); set(l); (grid.querySelector("[tabindex='0']") || dz.box.querySelector("button")).focus({ preventScroll: true }); toast(`${plural(n, "picture")} removed.`, { label: "Undo", run: () => set([...was, ...get().filter((f) => !was.includes(f))]) }); }

  const eye = new IntersectionObserver((es) => { for (const e of es) e.isIntersecting ? want.add(e.target.dataset.id) : want.delete(e.target.dataset.id); pump(); }, { rootMargin: "300px" }); let busy = false;
  async function pump() {
    if (busy) return; busy = true;
    for (let id; ([id] = want); ) { if (id === undefined) break; want.delete(id); const f = get().find((x) => x.id === id); if (!f) continue; if (!pics.has(id)) pics.set(id, await small(f)); show(id); }
    busy = false;
  }
  function show(id) { const n = [...grid.children].find((x) => x.dataset.id === id), u = pics.get(id); if (!n) return; n.firstChild.replaceChildren(u ? el("img", { src: u, alt: "" }) : el("em", {}, n.title.split(".").pop().slice(0, 4).toUpperCase(), el("i", {}, "No preview"))); }
  function draw() {
    const l = get(), a = document.activeElement, foc = a?.parentNode === grid && a.dataset.id; eye.disconnect(); want.clear(); if (!box.parentNode) return; if (!hand.parentNode) bar().prepend(hand);
    grid.replaceChildren(...l.map((f, i) => {
      const li = el("li", { "data-id": f.id, role: "option", draggable: l.length > 1, title: f.name, "aria-label": `${f.name}, place ${i + 1} of ${l.length}, ${size(f.size)}` }, el("div.pg"), el("small", {}, el("b", {}, String(i + 1)), " ", f.name), el("i", {}, size(f.size)));
      S.bind(li, f); return li;
    })); for (const f of l) if (pics.has(f.id)) show(f.id); for (const n of grid.children) if (!pics.has(n.dataset.id)) eye.observe(n);
    S.stop(); if (foc) (grid.querySelector(`[data-id="${foc}"]`) || grid.querySelector("[tabindex='0']"))?.focus({ preventScroll: true }); box.hidden = !l.length; tip.hidden = l.length < 2; mark();
  }
  function mark() {
    const l = get(); for (const id of sel) if (!l.some((f) => f.id === id)) sel.delete(id); $$("li", grid).forEach((n) => { const on = sel.has(n.dataset.id); n.classList.toggle("on", on); n.setAttribute("aria-selected", on); });
    const h = S.held(), n = h.length; hand.hidden = !n; const was = [...hb.children].indexOf(document.activeElement); info.textContent = !n ? "" : n > 1 ? `${n} pictures are in your hand` : `${h[0].name} is in your hand`; if (!n) return hb.replaceChildren();
    hb.replaceChildren(act("Earlier", "left", () => S.step(-1), l.slice(0, n).every((f) => sel.has(f.id))), act("Later", "right", () => S.step(1), l.slice(-n).every((f) => sel.has(f.id))), act("Remove", "bin", del)); if (was >= 0) (hb.children[was].disabled ? hb.querySelector("button:not(:disabled)") : hb.children[was]).focus();
  }
  return { box, draw };
}
