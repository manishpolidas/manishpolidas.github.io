// A paper of the desk, large: the picture in its row opens it. Pages by scrolling, the paper before and after, its tick, Remove and Close. It is a look, nothing in the paper is changed. Look: peek.css.
// p: a paper of home.js: {key, f, k, t, off, pic, pages, pw: a password that worked, kept in memory only}
import { $, el, openBlob, plural, render, size } from "./core.js";

const KIND = { zip: "ZIP", word: "Word file", excel: "Excel file", slides: "PowerPoint file", csv: "CSV file", html: "HTML file", md: "Markdown file", txt: "Text file", epub: "E-book", sound: "Recording", pic: "Picture", tiff: "TIFF picture", pdf: "PDF", other: "File" };
const calm = () => matchMedia("(prefers-reduced-motion:reduce)").matches, rtl = () => getComputedStyle(document.documentElement).direction === "rtl", MOST = 5; // times larger
let now = null; // the open window
/** k: {list(): papers in their order, from(p): the button of its row, use(p, on): its tick, name(text): a name that keeps its end, remove(p), tool(id, name, p)} */
export function peek(first, k) {
  if (now) return; const back = k.from(first), B = document.body;
  const name = el("span"), which = el("span.pki-which"), at = el("span.pki-page"), said = el("p.vh", { role: "status" }), view = el("div.pki-view", { tabIndex: 0, role: "document" }), more = el("button.lnk.pki-more", { type: "button", onclick: () => away("view-pdf", "PDF reader") }, "Open in the PDF reader");
  const side = (d) => el("button.pki-to" + (d < 0 ? ".pki-prev" : ".pki-next"), { type: "button", onclick: () => step(d) }, el("i", { "aria-hidden": "true" }), el("span")), prev = side(-1), next = side(1);
  const tick = el("input", { type: "checkbox", onchange: () => { k.use(p, tick.checked); used(); } }), word = el("span"), tickB = el("label.pki-on", {}, tick, word), foot = el("div.pki-foot", {}, el("button.lnk.pki-out", { type: "button", onclick: remove }, "Remove"), tickB, el("button.btn", { type: "button", onclick: () => shut() }, "Close"));
  const d = el("dialog.pki", { oncancel: (e) => { e.preventDefault(); shut(); }, onclose: () => now && shut() }, el("div.pki-head", {}, el("h2", {}, name), el("p", {}, el("span.pki-at", {}, which, at), more)), prev, view, next, foot, said);
  let p = null, job = 0, page = 1, z = 1, end = () => {};
  B.append(d); const toast = $("#toast"); if (toast) d.append(toast); B.classList.add("pki-open"); d.showModal(); history.pushState({ ...history.state, pki: 1 }, ""); addEventListener("popstate", popped);
  now = { fresh() { if (!k.list().includes(p)) return; sides(); used(); } };

  const used = () => { tick.checked = !p.off; tick.setAttribute("aria-label", "Use " + p.f.name); word.textContent = p.off ? "Not ticked" : "Ticked"; };
  function sides() {
    const l = k.list(), i = l.indexOf(p), one = l.length < 2; d.classList.toggle("pki-one", one); tickB.hidden = one; which.textContent = one ? "" : `Paper ${i + 1} of ${l.length}`;
    for (const [b, q, t] of [[prev, l[i - 1], "Paper before: "], [next, l[i + 1], "Next paper: "]]) { b.classList.toggle("pki-no", !q); b.disabled = !q; b.querySelector("span").replaceChildren(q ? k.name(q.f.name) : ""); b.title = q?.f.name || ""; b.setAttribute("aria-label", q ? t + q.f.name : t + "none"); }
  }
  const where = (q) => q.f.name + (which.textContent ? ", " + which.textContent.toLowerCase() : "");
  const step = (n) => { const l = k.list(), q = l[l.indexOf(p) + n]; if (!q) return; const b = document.activeElement; show(q, page); if (b.disabled || b === document.body) view.focus({ preventScroll: true }); };
  function remove() {
    const l = k.list(), i = l.indexOf(p), q = l[i + 1] || l[i - 1], gone = p; k.remove(gone); const t = $("#toast"); if (t && q) d.append(t); if (!q) return shut(); show(q, page); view.focus({ preventScroll: true });
  }
  async function away(id, n) { const q = p; await shut(true); k.tool(id, n, q); }

  /* ---------- One paper ---------- */
  function show(q, to = 1) {
    end(); const me = ++job; let bin = []; end = () => { for (const f of bin) try { f(); } catch { /* gone already */ } bin = []; view.replaceChildren(); }; const live = () => me === job, keep = (f) => (live() ? bin.push(f) : f());
    p = q; z = 1; zoom(); page = to; name.replaceChildren(k.name(q.f.name)); name.parentNode.classList.toggle("pki-long", q.f.name.length > 60); name.title = q.f.name; d.setAttribute("aria-label", q.f.name); at.textContent = size(q.f.size); more.hidden = q.k !== "pdf"; used(); sides(); view.scrollTop = 0; d.style.removeProperty("--pw"); said.textContent = "";
    const note = (t, ...x) => { if (live()) { view.replaceChildren(el("div.pki-note", {}, ...[].concat(t).map((s) => el("p", {}, s)), ...x)); said.textContent = `${q.f.name}. ${[].concat(t).join(" ")}`; } };
    if (q.k === "pdf") return pdf(q, to, { live, keep, note }).catch((e) => { console.warn(e); if (!live()) return; end(); note(/NotReadable|NotFound/.test(e?.name) ? "This file could not be read. If it was moved or changed, add it again." : "This file could not be opened. It may be damaged.", q.k === "pdf" && !/NotReadable|NotFound/.test(e?.name) && el("p", {}, el("button.btn", { type: "button", onclick: () => away("repair-pdf", "Repair PDF") }, "Repair PDF"))); });
    if (q.k === "pic") return picture(q, { live, keep, note });
    other(q, { live, note });
  }
  const wide = (ratio) => { const r = Math.max(320, view.clientHeight) * ratio * 1.3; d.style.setProperty("--pw", Math.round(Math.max(520, Math.min(r, 1000))) + "px"); };
  async function picture(q, { live, keep, note }) {
    const src = URL.createObjectURL(q.f), im = el("img", { alt: "", src, draggable: false }); keep(() => { im.src = ""; URL.revokeObjectURL(src); });
    try { await im.decode(); } catch { return note([`${KIND.pic}, ${size(q.f.size)}`, "This kind cannot be shown here. Tools can still use it."]); } if (!live()) return;
    wide(im.naturalWidth / im.naturalHeight || 1); at.textContent = `${im.naturalWidth} × ${im.naturalHeight} pixels`; view.replaceChildren(el("div.pki-col", {}, el("div.pki-p", { style: { aspectRatio: `${im.naturalWidth || 1} / ${im.naturalHeight || 1}` } }, im))); said.textContent = `${where(q)}, picture`;
  }
  async function other(q, { live, note }) {
    const day = q.t ? new Date(q.t).toLocaleDateString(undefined, { dateStyle: "long" }) : "", say = [[KIND[q.k] || KIND.other, size(q.f.size), day].filter(Boolean).join(", "), "This kind cannot be shown here. Tools can still use it."]; note(say); if (q.k !== "zip") return;
    try { const { openZip } = await import("./own/unzip.js"), l = (await openZip(q.f)).list.filter((x) => !x.dir), n = l.length; if (live()) note([say[0], `${plural(n, "file")} in this ZIP:`], el("ul.pki-zip", {}, l.slice(0, 300).map((x) => el("li", {}, el("bdi", {}, x.path || x.name))), n > 300 && el("li", {}, `and ${n - 300} more`))); } catch (e) { console.warn(e?.message || e); }
  }
  async function pdf(q, to, { live, keep, note }) {
    let asked = false; if (q.pic?.tagName === "IMG") view.replaceChildren(el("div.pki-col", {}, el("div.pki-p", { style: { aspectRatio: `${q.pic.naturalWidth} / ${q.pic.naturalHeight}` } }, el("img.pki-blur", { alt: "", src: q.pic.src })))); // until the page itself is drawn
    const task = await openBlob(q.f); keep(() => task.destroy());
    task.onPassword = (give, why) => { // 1: it needs one, 2: that one was wrong
      if (!live()) return; if (q.pw && !asked) { asked = true; return give(q.pw); } const bad = why === 2 && asked; asked = true; q.pw = null;
      const i = el("input", { type: "password", autocomplete: "off", id: "pki-pw" }), f = el("form", { onsubmit: (e) => { e.preventDefault(); if (!i.value) return i.focus(); q.pw = i.value; view.focus({ preventScroll: true }); give(i.value); } }, bad && el("p.bad", { role: "alert" }, "That password did not work."), el("label", { for: "pki-pw" }, "Password"), i, el("button.btn", { type: "submit" }, "Open"), el("p.small", {}, "Used here only. Tools ask for it again."));
      note("This PDF is locked.", f); i.focus();
    };
    const doc = await task.promise; if (!live()) return; const n = (q.pages = doc.numPages), p1 = await doc.getPage(1), v1 = p1.getViewport({ scale: 1 }); if (!live()) return;
    wide(v1.width / v1.height); to = Math.min(to, n);
    const col = el("div.pki-col"), ps = Array.from({ length: n }, (_, i) => { const x = el("div.pki-p", { style: { aspectRatio: `${v1.width} / ${v1.height}` } }, el("s", {}, String(i + 1))); x.n = i + 1; return x; }); if (n > 1) col.classList.add("pki-many"); col.append(...ps); view.replaceChildren(col);
    if (to > 1) view.scrollTop = ps[to - 1].offsetTop - col.offsetTop; page = to; tell(); said.textContent = `${where(q)}, page ${to} of ${n}`;
    /* Only pages near the screen are drawn, one at a time, the nearest first. Those further away give their memory back. */
    const near = new Set(); let busy = false, off = false, t = 0;
    const sharp = (x) => { const w = x.clientWidth * Math.min(devicePixelRatio || 1, 2.5); return x.c && x.c.w >= w * 0.9; }, letGo = (x) => { if (x.c) { x.c.width = x.c.height = 0; x.c.remove(); x.c = null; } };
    async function draw() {
      if (busy || off) return; busy = true;
      while (!off) {
        const mid = view.scrollTop + view.clientHeight / 2, x = [...near].filter((y) => !y.no && !sharp(y)).sort((a, b) => Math.abs(a.offsetTop + a.offsetHeight / 2 - mid) - Math.abs(b.offsetTop + b.offsetHeight / 2 - mid))[0]; if (!x) break;
        try {
          const pg = await doc.getPage(x.n); if (off) break; const v = pg.getViewport({ scale: 1 }), w = Math.ceil(x.clientWidth * Math.min(devicePixelRatio || 1, 2.5)); x.style.aspectRatio = `${v.width} / ${v.height}`;
          const c = await render(pg, { width: w, max: innerWidth < 760 ? 6e6 : 12e6 }); pg.cleanup(); if (off || !near.has(x)) { c.width = c.height = 0; continue; }
          letGo(x); c.w = w; x.c = c; x.prepend(c);
        } catch (e) { if (off) break; console.warn(e?.message || e); x.no = true; x.classList.add("pki-bad"); x.querySelector("s").textContent = `Page ${x.n} could not be shown.`; }
      }
      busy = false;
    }
    const eye = new IntersectionObserver((l) => { for (const e of l) if (e.isIntersecting) near.add(e.target); else { near.delete(e.target); letGo(e.target); } draw(); }, { root: view, rootMargin: "80% 0px" }); for (const x of ps) eye.observe(x);
    function tell() { at.textContent = `Page ${page} of ${n}`; }
    const roll = () => { const y = view.scrollTop + view.clientHeight * 0.4; let a = 0, b = n - 1; while (a < b) { const m = (a + b + 1) >> 1; if (ps[m].offsetTop - view.offsetTop <= y) a = m; else b = m - 1; } if (view.scrollTop + view.clientHeight >= view.scrollHeight - 2 && view.scrollTop > 0) a = n - 1; if (a + 1 !== page) { page = a + 1; tell(); } };
    view.addEventListener("scroll", roll, { passive: true }); const again = () => { clearTimeout(t); t = setTimeout(draw, 200); }, r = new ResizeObserver(again); r.observe(ps[0]);
    keep(() => { off = true; clearTimeout(t); eye.disconnect(); r.disconnect(); view.removeEventListener("scroll", roll); ps.forEach(letGo); near.clear(); });
  }

  /* ---------- Larger: two fingers, a double tap, Ctrl and the wheel, + and - ---------- */
  function zoom(to = z, x, y) {
    to = Math.max(1, Math.min(MOST, to)); if (to < 1.05) to = 1; const r = view.getBoundingClientRect(), dx = (x ?? r.left + r.width / 2) - r.left, dy = (y ?? r.top + r.height / 2) - r.top, f = to / z, X = view.scrollLeft, Y = view.scrollTop; z = to;
    view.style.setProperty("--z", z); view.classList.toggle("pki-big", z > 1); if (f !== 1) { view.scrollTop = (Y + dy) * f - dy; view.scrollLeft = (X + dx) * f - dx; }
  }
  let two = null, one = null, tap = null; const gap = (e) => { const [a, b] = e.touches; return { d: Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), x: (a.clientX + b.clientX) / 2, y: (a.clientY + b.clientY) / 2 }; };
  view.addEventListener("touchstart", (e) => {
    if (e.touches.length === 2) { e.preventDefault(); const g = gap(e); two = { ...g, z }; one = tap = null; } else if (e.touches.length === 1 && !e.target.closest("input,button")) { const { clientX: x, clientY: y } = e.touches[0]; one = { x, y, t: Date.now() }; } else one = null;
  }, { passive: false });
  view.addEventListener("touchmove", (e) => { if (!two || e.touches.length < 2) return; e.preventDefault(); const g = gap(e); view.scrollLeft -= g.x - two.x; view.scrollTop -= g.y - two.y; zoom((two.z * g.d) / two.d, g.x, g.y); two.x = g.x; two.y = g.y; }, { passive: false });
  view.addEventListener("touchend", (e) => {
    if (two) { if (e.touches.length < 2) two = null; one = null; return; } if (!one || e.touches.length) return; const { clientX: x, clientY: y } = e.changedTouches[0], dx = x - one.x, dy = y - one.y, quick = Date.now() - one.t < 700; one = null;
    if (z === 1 && quick && Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) { tap = null; return step(dx < 0 !== rtl() ? 1 : -1); }
    if (Math.hypot(dx, dy) > 12 || !quick) return void (tap = null); if (tap && Date.now() - tap.t < 320 && Math.hypot(x - tap.x, y - tap.y) < 40) { e.preventDefault(); tap = null; zoom(z > 1 ? 1 : 2.5, x, y); } else tap = { t: Date.now(), x, y };
  });
  view.addEventListener("touchcancel", () => { one = two = tap = null; });
  view.addEventListener("dblclick", (e) => { if (!e.target.closest(".pki-note")) zoom(z > 1 ? 1 : 2.5, e.clientX, e.clientY); });
  view.addEventListener("wheel", (e) => { if (e.ctrlKey) { e.preventDefault(); zoom(z * Math.exp(-e.deltaY / 200), e.clientX, e.clientY); } }, { passive: false });
  d.addEventListener("keydown", (e) => {
    if (e.target.matches("input:not([type=checkbox])") || e.ctrlKey || e.metaKey || e.altKey) return; const s = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
    if (s) { if (z > 1 && e.target === view) return; e.preventDefault(); step(rtl() ? -s : s); } else if (e.key === "+" || e.key === "=") zoom(z * 1.4); else if (e.key === "-") zoom(z / 1.4);
  });
  d.addEventListener("click", (e) => { if (e.target !== d) return; const r = d.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) shut(); });

  /* ---------- Closing. The back button does the same, and stays on the site. ---------- */
  let gone = null; function popped() { if (now) shut(false, true); }
  function shut(quiet, popped_) {
    if (gone) return gone; job++; end(); now = null; removeEventListener("popstate", popped); B.classList.remove("pki-open"); const t = d.querySelector("#toast"); if (t) B.append(t); if (d.open) d.close(); d.remove();
    if (!quiet) { const l = k.list(), b = (l.includes(first) && k.from(first)) || k.from(p) || back; (b?.isConnected ? b : $("#papers button") || $("#open"))?.focus({ preventScroll: true }); document.activeElement?.scrollIntoView({ block: "nearest" }); }
    return (gone = popped_ || !history.state?.pki ? Promise.resolve() : new Promise((r) => { const ok = () => { removeEventListener("popstate", ok); r(); }; addEventListener("popstate", ok); setTimeout(ok, 1000); history.back(); }));
  }
  show(first); view.focus({ preventScroll: true });
  if (!calm() && back) { const a = back.getBoundingClientRect(), b = d.getBoundingClientRect(); if (a.width && b.width) d.animate([{ transformOrigin: "0 0", transform: `translate(${a.left - b.left}px,${a.top - b.top}px) scale(${a.width / b.width},${a.height / b.height})`, opacity: 0.4 }, { transformOrigin: "0 0", transform: "none", opacity: 1 }], { duration: 200, easing: "cubic-bezier(.2,.7,.3,1)" }); }
}
export const fresh = () => now?.fresh();
