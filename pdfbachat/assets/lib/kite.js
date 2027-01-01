/* move.js: start */
/* Movement of the looks, one engine for all five. join.mjs puts it at the top of lib/<look>.js.
   Only transform, translate, scale, rotate and opacity are ever animated: the graphics chip does those by itself, so a page that is still loading cannot make them stutter.
   1. Every click answers: what was pressed gives way and springs back, and the look leaves a small mark of its own there.
   2. What comes after a click (an open group, a menu, a question, new files, a result) comes in one after the other.
   3. From page to page: L.go of the look moves two ready pictures, the old page and the new one.
   Nothing waits for any of it, nothing of it can be pressed, and it is off for those who asked their device for less movement. */
window.pbMotion ||= (K, KEY, L) => {
  const d = document, h = d.documentElement, on = () => h.dataset.skin === K, calm = matchMedia("(prefers-reduced-motion:reduce)"), off = () => !on() || calm.matches || d.hidden || !Element.prototype.animate;
  const OUT = "cubic-bezier(.22,1,.36,1)", IO = "cubic-bezier(.65,0,.2,1)", wave = (t) => 1 - Math.exp(-6.2 * t) * (Math.cos(8.5 * t) + .73 * Math.sin(8.5 * t)), SPRING = window.CSS?.supports("transition-timing-function", "linear(0,1)") ? `linear(${Array.from({ length: 25 }, (_, i) => (i === 24 ? 1 : wave(i / 24).toFixed(3))).join(",")})` : OUT;
  const mem = (v) => { try { if (v) sessionStorage[KEY] = JSON.stringify(v); else { const m = JSON.parse(sessionStorage[KEY] || "null"); sessionStorage.removeItem(KEY); return m; } } catch {} return null; };
  const box = (e) => { const r = e?.getBoundingClientRect(); return r && r.width > 4 && r.bottom > 0 && r.top < innerHeight ? { x: r.left, y: r.top, w: r.width, h: r.height } : null; }, mid = (r) => ({ x: r.x + r.w / 2, y: r.y + r.h / 2 });

  /* ---- 1. every click ---- */
  let at = { t: -1e4, x: 0, y: 0 }, down = null, link = null; const live = [];
  const mark = (x, y, t) => {
    while (live.length > 2) live.shift().remove();
    const b = d.createElement("i"); b.className = "mv-tap"; b.setAttribute("aria-hidden", "true"); b.style.cssText = `left:${x}px;top:${y}px`; (t?.closest?.("dialog[open]") || d.body).append(b); live.push(b);
    L.tap((css, frames, o) => { const i = d.createElement("i"); i.style.cssText = css; b.append(i); i.animate(frames, { duration: 460, easing: OUT, fill: "both", ...o }); });
    setTimeout(() => { b.remove(); const n = live.indexOf(b); if (n >= 0) live.splice(n, 1); }, 620);
  };
  const PRESS = "a,button,summary,label,select,input:not([type=text],[type=search],[type=email],[type=number],[type=password]),[role=button],[role=tab],[role=option],[draggable=true]";
  addEventListener("pointerdown", (e) => { down = { x: e.clientX, y: e.clientY }; }, { capture: true, passive: true });
  addEventListener("click", (e) => {
    if (!on() || !d.body || !e.isTrusted && !e.detail) return; const t = e.target, p = t.closest?.(PRESS), r = p && p.getBoundingClientRect(), key = !e.detail && !e.clientX && !e.clientY;
    if (!key && e.detail && down && Math.hypot(e.clientX - down.x, e.clientY - down.y) > 8) return; // that was a line being drawn, or a thing being moved
    const x = key ? (r ? r.left + r.width / 2 : innerWidth / 2) : e.clientX, y = key ? (r ? r.top + r.height / 2 : innerHeight / 2) : e.clientY; if (performance.now() - at.t < 60) return; const sm = t.closest?.("summary"); at = { t: performance.now(), x, y, sm, top: sm?.getBoundingClientRect().top };
    const a = t.closest?.("a[href]"); link = a && !e.ctrlKey && !e.metaKey && !e.shiftKey ? { a, href: a.href, t: at.t, x, y } : null;
    if (off()) return; mark(x, y, t);
    if (p && r.width < innerWidth * .98) p.animate({ scale: ["1", r.width > 260 ? ".975" : ".92", "1"], offset: [0, .22, 1], easing: ["ease-out", SPRING] }, { duration: 480 });
    if (a && a.hash && a.pathname === location.pathname) setTimeout(() => { const g = d.getElementById(decodeURIComponent(a.hash.slice(1))); if (g && g !== d.body && !off()) come([...(g.matches("details") ? g.querySelectorAll(".grid>*") : g.children)]); }, 40);
  }, true);

  /* ---- 2. what comes ---- */
  const come = (list, o = {}) => { let i = 0; for (const e of list) { if (i > 30) break; const r = e.getBoundingClientRect(); if (!r.height || r.top > innerHeight * 1.6 || r.bottom < -20) continue; const flat = e.matches("canvas,.ed") || e.querySelector("canvas,.ed"); e.animate(flat ? { opacity: [0, 1] } : { opacity: [0, 1], translate: ["0 " + (o.by || 18) + "px", "0 0"] }, { duration: 380, delay: Math.min(i++, 14) * 24, easing: OUT, fill: "backwards" }); } };
  const pop = (e, from = "50% 50%") => e.animate({ opacity: [0, 1], scale: [".93", "1"], translate: ["0 10px", "0 0"], transformOrigin: [from, from] }, { duration: 420, easing: SPRING });
  d.addEventListener("toggle", (e) => { const t = e.target; if (!t.open || t.tagName !== "DETAILS" || off() || performance.now() - at.t > 900) return; const m = t.querySelector(":scope>.mp"); if (m) { pop(m, h.dir === "rtl" ? "0 0" : "100% 0"); return; } const g = t.querySelectorAll(":scope>.grid>*"); const { sm, top } = at; if (sm?.parentElement === t) requestAnimationFrame(() => { const by = top - sm.getBoundingClientRect().top; if (Math.abs(by) > 6 && Math.abs(by) < innerHeight) t.closest("main")?.animate({ translate: [`0 ${by}px`, "0 0"] }, { duration: 460, easing: OUT }); }); /* the page rolls to the opened group by itself: it glides there */  come(g.length ? g : [...t.children].slice(1)); }, true);
  addEventListener("pb-skin", () => { if (!off() && d.body && performance.now() - at.t < 2500) d.body.animate({ opacity: [0, 1] }, { duration: 360, easing: "ease-out" }); });
  const NEW = ".files>li,.thumbs>li,.legend>li,.outs>li,.fld,.step,.plate,.desk2,.pages,.acts>.btn,.out,.bad,.note,.zd-sheet,.zd-row,dialog", many = new WeakMap(); let due = 0; const fresh = new Set();
  const see = (l) => {
    for (const m of l) { if (m.type === "attributes") { if (!m.target.hidden && m.target.matches(NEW)) fresh.add(m.target); } else { const p = m.target, n = p.children.length, was = many.get(p) ?? 0; if (p.matches?.(".files,.thumbs,.legend,.outs")) { if (n > was) for (const x of [...p.children].slice(was)) fresh.add(x); } else for (const x of m.addedNodes) if (x.nodeType === 1 && x.matches(NEW)) fresh.add(x); many.set(p, n); } } // a list that is only put in another order stays still
    if (fresh.size && !due) due = requestAnimationFrame(() => { due = 0; const s = [...fresh].filter((x) => x.isConnected && !x.hidden && !x.closest(".ed,.mv-tap")); fresh.clear(); if (off()) return; const top = s.filter((x) => !s.some((y) => y !== x && y.contains(x))); for (const x of top) if (x.tagName === "DIALOG") pop(x); come(top.filter((x) => x.tagName !== "DIALOG")); for (const o of top) if (o.matches(".out")) for (const b of o.querySelectorAll(".btn.main")) b.animate({ scale: [".9", "1"] }, { duration: 620, easing: SPRING }); });
  };
  const watch = () => { for (const p of d.querySelectorAll(".files,.thumbs,.legend,.outs")) many.set(p, p.children.length); new MutationObserver((l) => on() && see(l)).observe(d.body, { childList: true, subtree: true, attributes: true, attributeFilter: ["hidden"] }); };
  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", watch, { once: true }); else watch();

  /* ---- 3. from page to page ---- */
  const base = h.dataset.base || "/", idOf = (u) => { const p = new URL(u, location.href).pathname; return p.startsWith(base) ? p.slice(base.length).replace(/(index\.html)?\/?$/, "") : null; };
  const named = [], name = (e, n) => { if (e) { e.style.viewTransitionName = n; named.push(e); } }, clean = () => { for (const e of named.splice(0)) e.style.viewTransitionName = ""; for (const f of d.querySelectorAll(".mv-film")) f.remove(); };
  const figure = (id) => d.querySelector("#main .top>i") || (id && /^[\w-]+$/.test(id) ? d.querySelector(`.tools9 a[data-t="${id}"] .art`) : null);
  /* Someone who goes on before a page change has ended is no error, but the browser reports it as one, sometimes without giving the page a hold on it. */
  addEventListener("unhandledrejection", (e) => { if (/^Transition was (skipped|aborted)/.test(e.reason?.message)) e.preventDefault(); });
  addEventListener("pageswap", (e) => {
    const v = e.viewTransition; mem(); if (!v || !on()) return; const n = e.activation, to = n?.entry?.url; if (calm.matches || !to || n.navigationType === "reload") return v.skipTransition();
    clean(); const a = link && performance.now() - link.t < 8e3 && link.href.split("#")[0] === to.split("#")[0] ? link : null, here = idOf(location.href), there = idOf(to), back = there === "" || (n.navigationType === "traverse" && n.from && n.entry.index < n.from.index), own = a?.a.closest("[data-t],li,details") || a?.a;
    const f = (a && a.a.querySelector(".art")) || figure(there), r = box(f), b = box(own) || r, c = b ? mid(r || b) : { x: innerWidth / 2, y: innerHeight * .6 }; if (r && !L.plainFigure) name(f, "mv-hero");
    mem({ k: d.body.matches(".has,.busy") ? "plain" : back ? "out" : here === "" ? "in" : "side", at: Date.now(), from: here, x: a ? a.x : c.x, y: a ? a.y : c.y, r, b, ...L.take?.(a?.a || null, own || null) });
    v.finished.catch(() => {}).then(clean);
  });
  addEventListener("pagereveal", (e) => {
    let m = mem(); const v = e.viewTransition; if (!v) return; if (!d.body || !on() || calm.matches) return v.skipTransition(); clean(); if (!m || Date.now() - m.at > 15e3) m = { k: "plain", x: innerWidth / 2, y: innerHeight / 2 };
    const W = innerWidth, H = innerHeight, f = !L.plainFigure && m.r ? figure(m.from) : null, r1 = box(f), films = []; if (r1) name(f, "mv-hero"); h.style.setProperty("--mv-bg", getComputedStyle(d.body).backgroundColor.replace(/^rgba\(.*, 0\)$/, getComputedStyle(h).backgroundColor));
    const film = (css, text) => { const i = d.createElement("i"), n = "mv-f" + (films.length + 1); i.className = "mv-film"; i.setAttribute("aria-hidden", "true"); i.style.cssText = css; if (text) i.textContent = text; i.style.viewTransitionName = n; d.body.append(i); films.push(i); return n; };
    const run = (part, frames, o) => h.animate(frames, { duration: 460, easing: "linear", fill: "both", ...o, pseudoElement: `::view-transition-${part}` }), old = (f, o) => run("old(root)", f, o), neu = (f, o) => run("new(root)", f, o);
    const play = m.k === "plain" ? () => { old({ opacity: [1, 0] }, { duration: 200 }); neu({ opacity: [0, 1], transform: ["translateY(22px)", "none"] }, { duration: 380, easing: OUT }); } : L.go(m, { W, H, film, run, old, neu, OUT, IO, SPRING, rtl: h.dir === "rtl" ? -1 : 1 });
    v.ready.then(() => {
      play(); if (!r1) return; if (m.k === "plain") return run("group(mv-hero)", { opacity: [0, 1] }, { duration: 300 });
      const a = mid(m.r), b = mid(r1), s = m.r.h / r1.h, N = 22, bow = Math.min(90, Math.abs(a.y - b.y) * .22 + 24), k = []; // the figure flies in a bow and lands softly
      for (let i = 0; i <= N; i++) { const u = i / N, p = i === N ? 1 : wave(u), g = s + (1 - s) * p; k.push({ transform: `translate(${((a.x - b.x) * (1 - p)).toFixed(1)}px,${((a.y - b.y) * (1 - p) - bow * Math.sin(Math.PI * Math.min(1, u * 1.5))).toFixed(1)}px) scale(${g.toFixed(4)})` }); } run("image-pair(mv-hero)", k, { duration: L.time || 620 });
    }).catch(() => {});
    v.finished.catch(() => {}).then(() => { clean(); h.style.removeProperty("--mv-bg"); });
  });
  addEventListener("pageshow", (e) => { if (e.persisted && !d.querySelector(".mv-film")) { link = null; } });
  /* The next page is fetched as soon as a finger or the pointer is on its link, so that the movement starts at once. Only pages of this site, and never with "save data" on. */
  const ahead = () => { if (!on()) d.getElementById("mv-rules")?.remove(); else if (!navigator.connection?.saveData && window.HTMLScriptElement?.supports?.("speculationrules") && !d.getElementById("mv-rules")) { const s = d.createElement("script"); s.id = "mv-rules"; s.type = "speculationrules"; s.textContent = JSON.stringify({ prefetch: [{ where: { href_matches: base + "*" }, eagerness: "moderate" }] }); d.head.append(s); } }; ahead(); addEventListener("pb-skin", ahead);
};
/* move.js: end */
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
   d.addEventListener("click", (e) => { const a = e.target.fold; if (a && !e.button) { e.preventDefault(); a.dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true, ctrlKey: e.ctrlKey, metaKey: e.metaKey, shiftKey: e.shiftKey, clientX: e.clientX, clientY: e.clientY })); } });
  if (d.readyState === "loading") { const o = new MutationObserver(() => { if (d.getElementById("hand")) { o.disconnect(); last(); } }); o.observe(h, { childList: true, subtree: true }); d.addEventListener("DOMContentLoaded", () => { o.disconnect(); last(); ribbons(); watch(); }, { once: true }); } else { last(); ribbons(); setTimeout(() => watch()); }
  addEventListener("pb-skin", () => { last(); ribbons(); if (!on()) { for (const x of d.querySelectorAll(".fold-won")) x.remove(); } });

  const calm = matchMedia("(prefers-reduced-motion:reduce)");
  /* Two pages are two panels of one folded sheet: the sheet runs past, the fold between them stands up and lies flat again. */
  const TK = ["#D9320F", "#FFB300", "#DB2A68", "#1F7A5A", "#2B59C3"];
  window.pbMotion("kite", "pb-kite", {
    plainFigure: true,
    tap: (bit) => { for (let i = 0; i < 5; i++) { const a = (i * 72 - 90) * Math.PI / 180, c = TK[i], s = 15; bit(`left:${-s / 2}px;top:${-s / 2}px;width:${s}px;height:${s}px;background:${c};clip-path:polygon(0 0,100% 0,${i % 2 ? 0 : 100}% 100%)`, [{ transform: "scale(.2) rotate(0)", opacity: 1 }, { transform: `translate(${Math.cos(a) * 26}px,${Math.sin(a) * 26}px) rotate(${i % 2 ? -100 : 110}deg) scale(1)`, opacity: 1, offset: .5 }, { transform: `translate(${Math.cos(a) * 38}px,${Math.sin(a) * 38 + 8}px) rotate(${i % 2 ? -190 : 200}deg) scale(.3)`, opacity: 0 }], { duration: 520 }); } },
    go: (m, { W, H, film, run, old, neu, rtl }) => {
      const s = (m.k === "out" ? 1 : -1) * rtl, N = 20, a = [], b = [], dk = [], sh = film(`width:${W}px;height:${H}px;background:#1A1220`);
      for (let i = 0; i <= N; i++) { const u = i / N, q = u < .5 ? .5 * Math.pow(2 * u, 2.2) : 1 - .5 * Math.pow(2 - 2 * u, 2.6), g = Math.sin(Math.PI * q) * 52; a.push({ transform: `translateX(${(s * q * W).toFixed(1)}px) perspective(1500px) rotateY(${(s * g).toFixed(2)}deg)` }); b.push({ transform: `translateX(${(-s * (1 - q) * W).toFixed(1)}px) perspective(1500px) rotateY(${(-s * g).toFixed(2)}deg)` }); dk.push({ opacity: +(Math.sin(Math.PI * q) * .2).toFixed(3) }); }
      const o = s < 0 ? ["100% 50%", "0 50%"] : ["0 50%", "100% 50%"], t = { duration: W < 760 ? 480 : 580 };
      return () => { old(a.map((k) => ({ ...k, transformOrigin: o[0] })), t); neu(b.map((k) => ({ ...k, transformOrigin: o[1] })), t); run(`new(${sh})`, dk, t); };
    },
  });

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
