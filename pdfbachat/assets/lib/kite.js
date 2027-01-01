// Fold: what moves and is drawn in this look. Loaded only when it is chosen. It adds one panel to the accordion of the desk, and the folding between pages (the other half is _src/looks/kite/2-move.css). Nothing waits for it.
(() => {
  const d = document, h = d.documentElement, on = () => h.dataset.skin === "kite", base = h.dataset.base || "/";
  /* The last panel of the accordion: all tools. Its words are those of the header, so they are right in every language. */
  const last = () => {
    const ul = d.querySelector(".tools9"), a = d.querySelector(".links>a[data-find]"), was = d.querySelector(".fold-all");
    if (!on()) { was?.remove(); return; }
    if (was || !ul || !a) return;
    const li = d.createElement("li"), b = d.createElement("a"), s = d.createElementNS("http://www.w3.org/2000/svg", "svg"), t = d.createElement("span");
    li.className = "fold-all"; b.href = a.href; b.dataset.find = ""; b.draggable = false; s.setAttribute("class", "art"); s.setAttribute("aria-hidden", "true"); t.textContent = (a.querySelector(".sm-x") || a).textContent; b.append(s, t); li.append(b); ul.append(li);
  };
  /* The ribbons of the groups: how many tools, and the first of them by name. A click on a name opens that tool, all else opens the group as ever. */
  const ribbons = () => {
    if (!on()) { for (const x of d.querySelectorAll(".fold-n,.fold-names")) x.remove(); return; }
    for (const g of d.querySelectorAll(".drawers>details")) {
      const b = g.querySelector("summary b"), small = g.querySelector("summary small"), n = small?.textContent.match(/\d+/)?.[0]; if (!b || !n || g.querySelector(".fold-n")) continue;
      const i = d.createElement("i"), l = d.createElement("i"); i.className = "fold-n"; l.className = "fold-names"; i.textContent = n; i.setAttribute("aria-hidden", "true"); l.setAttribute("aria-hidden", "true");
      for (const a of [...g.querySelectorAll(".grid a")].slice(0, 6)) { const s = d.createElement("span"); s.textContent = a.querySelector("b")?.textContent || ""; s.fold = a; l.append(s); }
      b.after(i); small.after(l);
    }
  };
  let from = null; // the name on a ribbon that stands for a link
  d.addEventListener("click", (e) => { const a = e.target.fold; if (a && !e.button) { e.preventDefault(); from = e.target; a.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true, ctrlKey: e.ctrlKey, metaKey: e.metaKey, shiftKey: e.shiftKey, clientX: e.clientX, clientY: e.clientY })); } });
  if (d.readyState === "loading") { const o = new MutationObserver(() => { if (d.getElementById("hand")) { o.disconnect(); last(); } }); o.observe(h, { childList: true, subtree: true }); d.addEventListener("DOMContentLoaded", () => { o.disconnect(); last(); ribbons(); watch(); }, { once: true }); } else { last(); ribbons(); setTimeout(() => watch()); }
  addEventListener("pb-skin", () => { last(); ribbons(); if (!on()) { clean(); for (const x of d.querySelectorAll(".fold-won")) x.remove(); } });

  /* ---------- From page to page ---------- */
  const calm = matchMedia("(prefers-reduced-motion:reduce)"), KEY = "fold-move", KINDS = ["fold-list", "fold-tool", "fold-back"], idOf = (u) => { const p = new URL(u, location.href).pathname; return p.startsWith(base) ? p.slice(base.length).replace(/\/$/, "") : "/"; }, tool = () => d.getElementById("tool")?.dataset.tool;
  let hit = null; // the link that was pressed last
  d.addEventListener("click", (e) => { const a = e.target.closest?.("a[href]"); if (a && !e.ctrlKey && !e.metaKey && !e.shiftKey) hit = { a, x: from || a, at: performance.now(), href: a.href }; from = null; }, true);
  const sheet = (k) => { const i = d.createElement("i"); i.className = "fold-sheet " + k; i.setAttribute("aria-hidden", "true"); d.body?.append(i); return i; };
  const gone = () => { clean(); for (const x of ["l", "t", "r", "b", "tk"]) h.style.removeProperty("--fold-" + x); };
  const clean = () => { h.classList.remove(...KINDS); for (const x of d.querySelectorAll(".fold-sheet")) x.remove(); for (const x of d.querySelectorAll(".fold-named")) { x.style.viewTransitionName = ""; x.classList.remove("fold-named"); } };
  const named = (x) => { if (x) { x.style.viewTransitionName = "fold-fig"; x.classList.add("fold-named"); } };
  const edges = (r) => { const s = h.style; s.setProperty("--fold-l", r.l + "px"); s.setProperty("--fold-t", r.t + "px"); s.setProperty("--fold-r", r.r + "px"); s.setProperty("--fold-b", r.b + "px"); if (r.k) s.setProperty("--fold-tk", r.k); };
  const box = (x) => { const r = x.getBoundingClientRect(); return r.width && r.bottom > 0 && r.top < innerHeight ? { l: r.left, t: r.top, r: r.right, b: r.bottom, k: getComputedStyle(x.querySelector("[data-t]") || x).getPropertyValue("--k").trim() } : null; };
  /** The page that goes away: what kind of move it is, and where the pressed tile stood. */
  addEventListener("pageswap", (e) => {
    const v = e.viewTransition; if (!v) return; try { sessionStorage.removeItem(KEY); } catch {}
    const to = e.activation?.entry?.url; if (!on() || calm.matches || !to) return v.skipTransition();
    const u = new URL(to), own = hit && performance.now() - hit.at < 1500 && hit.href === u.href ? hit.a : null, back = e.activation.navigationType === "traverse"; let m = null;
    const pass = (!own && !back) || (own?.dataset.t && d.body.classList.contains("has")); // the site itself goes on, with files in hand: no show
    if (!pass && own && idOf(to) === "" && /^#[a-z]+$/.test(u.hash)) { m = { kind: "fold-list" }; sheet("fold-pa"); }
    else if (!pass && idOf(to) === "" && tool()) { m = { kind: "fold-back", id: tool() }; named(d.querySelector("#main .top>i")); }
    else if (!pass && own?.closest("main") && idOf(to) && idOf(to) !== "/") { const tile = d.querySelector(`.tools9 [data-t="${CSS.escape(idOf(to))}"]`), r = (own.closest(".paper") && tile && box(tile.closest("li"))) || box(hit.x.closest(".tools9 li") || hit.x); if (r) { m = { kind: "fold-tool", id: idOf(to), r }; named(own.querySelector(".art") || tile?.querySelector(".art")); } }
    if (!m) return v.skipTransition();
    try { sessionStorage.setItem(KEY, JSON.stringify(m)); } catch {}
    v.finished.then(clean, clean);
  });
  /** The page that comes: the same move from its side. */
  addEventListener("pagereveal", (e) => {
    const v = e.viewTransition; let m = null; try { m = JSON.parse(sessionStorage.getItem(KEY)); sessionStorage.removeItem(KEY); } catch {}
    clean(); if (!v) return; if (!m || !on() || calm.matches) return v.skipTransition();
    if (m.kind === "fold-list") sheet("fold-pb");
    else {
      if (m.kind === "fold-back") { const a = d.querySelector(`.tools9 [data-t="${CSS.escape(m.id)}"]`), r = a && box(a); m.r = r || { l: innerWidth * .2, r: innerWidth * .8, t: 0, b: 70 }; m.r.k ||= "#D9320F"; if (r) named(a.querySelector(".art")); }
      else named(d.querySelector("#main .top>i"));
      edges(m.r); sheet("fold-fl");
    }
    h.classList.add(m.kind); v.finished.then(gone, gone); v.ready.catch(() => {});
  });
  /* On the desk itself the list is further down the same page. The same accordion, for the tile and the links of the header with a mouse; a phone that wants to type gets there at once. */
  let again = false;
  addEventListener("click", (e) => {
    const a = e.target.closest?.("a[data-find]"); if (!a || again || !on() || calm.matches || !d.startViewTransition || !d.getElementById("find") || e.ctrlKey || e.metaKey || e.shiftKey || e.button || a.closest(".menu,.botbar") || !(a.closest(".fold-all") || matchMedia("(hover:hover)").matches)) return;
    e.preventDefault(); e.stopImmediatePropagation(); const pa = sheet("fold-pa"); h.classList.add("fold-list");
    const go = () => { again = true; try { a.click(); } finally { again = false; } };
    try { const v = d.startViewTransition(() => { pa.remove(); go(); sheet("fold-pb"); }); v.finished.then(clean, clean); v.ready.catch(() => {}); } catch { clean(); go(); }
  }, true);

  /* ---------- A file is ready ---------- */
  const watch = () => {
    const t = d.getElementById("tool"); if (!t) return; let was = new WeakSet();
    const look = () => { for (const o of t.querySelectorAll(".out")) { const yes = !o.hidden && o.offsetHeight > 0; if (yes && !was.has(o)) { was.add(o); if (on()) won(o); } else if (!yes) was.delete(o); } };
    new MutationObserver(look).observe(t, { attributes: true, attributeFilter: ["hidden"], childList: true, subtree: true });
  };
  // Each facet: its grey, then the corners of a triangle. The first list is the flat square, the second the crane.
  const INK = ["#fff", "#E9EEF4", "#C3CEDA", "#9AABBB", "#DB2A68"], FLAT = [[8, 8, 50, 8, 50, 50], [50, 8, 92, 8, 50, 50], [92, 8, 92, 50, 50, 50], [92, 50, 92, 92, 50, 50], [92, 92, 50, 92, 50, 50], [50, 92, 8, 92, 50, 50], [8, 92, 8, 50, 50, 50], [8, 50, 8, 8, 50, 50]];
  const CRANE = [[3, 38, 58, 54, 57, 31, 7], [2, 39, 60, 49, 76, 13, 29], [1, 39, 60, 32, 57, 13, 29], [2, 13, 29, 21, 37, 1, 43], [2, 61, 60, 53, 76, 92, 27], [0, 61, 60, 68, 57, 92, 27], [0, 36, 61, 51, 63, 63, 3], [1, 51, 63, 67, 59, 63, 3], [1, 36, 61, 51, 63, 50, 82], [3, 51, 63, 67, 59, 50, 82], [4, 51, 63, 44, 62, 57, 34]];
  /** A square of paper folds into a crane in the free corner of the green band. If words need the corner, nothing is shown. */
  const won = (o) => {
    const v = o.querySelector(".verdict:not(.old,.cl-no,.ph-no,.mov-no,.pvbad,.sb-no,.cmdiff)"); if (!v || calm.matches || d.hidden || v.querySelector(".fold-won")) return;
    const NS = "http://www.w3.org/2000/svg", s = d.createElementNS(NS, "svg"); s.setAttribute("viewBox", "0 0 100 100"); s.setAttribute("aria-hidden", "true"); s.setAttribute("class", "fold-won"); v.append(s);
    const r = s.getBoundingClientRect(), g = d.createRange(); let free = r.width > 0;
    for (const x of v.children) if (x !== s && !x.classList.contains("vh")) { g.selectNodeContents(x); for (const q of g.getClientRects()) if (q.right > r.left - 6 && q.left < r.right + 6 && q.bottom > r.top - 2 && q.top < r.bottom) free = false; }
    if (!free) return s.remove();
    const f = CRANE.map(([c]) => { const x = d.createElementNS(NS, "polygon"); x.setAttribute("fill", INK[c]); x.setAttribute("stroke", INK[c]); x.setAttribute("stroke-width", ".4"); s.append(x); return x; });
    let t0 = 0; const draw = (now) => {
      t0 ||= now; const t = Math.min(1, (now - t0) / 620);
      f.forEach((x, i) => { const u = Math.min(1, Math.max(0, t * 1.35 - i * .032)), e = u === 1 ? 1 : 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2, a = FLAT[i % 8], b = CRANE[i]; x.setAttribute("points", a.map((n, j) => (n + (b[j + 1] - n) * e).toFixed(1)).join(" ")); });
      if (t < 1 && s.isConnected) requestAnimationFrame(draw);
    }; draw(performance.now());
  };
})();
