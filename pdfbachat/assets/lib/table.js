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
// Light table: what moves and is drawn in this theme. Loaded only when it is chosen.
(() => {
  const d = document, h = d.documentElement, $ = (s) => d.querySelector(s), ours = () => h.dataset.skin === "table", calm = matchMedia("(prefers-reduced-motion:reduce)");
  const F = { c: "var(--table-fc)", y: "var(--table-fy)", p: "var(--table-fp)", o: "var(--table-fo)" };

  /** The number of tools, big on the film of each group. It is an attribute, so the page keeps its own words. */
  const count = () => { for (const s of d.querySelectorAll(".drawers summary>span:not([data-table-n])")) { const n = /\d+/.exec(s.querySelector("small")?.textContent || ""); if (n) s.dataset.tableN = n[0]; } };

  /* ---- From page to page: the old sheet is pushed off the light, the next one slides on, and three films pass over them at their own speed ---- */
  const COL = [F.c, F.p, F.y];
  window.pbMotion("table", "pb-table", {
    time: 600,
    tap: (bit) => { COL.forEach((c, i) => { const a = (i * 120 - 90) * Math.PI / 180; bit(`left:-19px;top:-19px;width:38px;height:38px;border-radius:${["50%", "8px 50% 50% 50%", "50% 50% 8px 50%"][i]};background:${c}`, [{ transform: "scale(.15)", opacity: .95 }, { transform: `translate(${Math.cos(a) * 15}px,${Math.sin(a) * 15}px) rotate(60deg) scale(1)`, opacity: .8, offset: .5 }, { transform: `translate(${Math.cos(a) * 24}px,${Math.sin(a) * 24}px) rotate(110deg) scale(.9)`, opacity: 0 }], { duration: 520 }); }); },
    go: (m, { W, H, film, run, old, neu, OUT, IO, rtl }) => {
      const s = (m.k === "out" ? 1 : -1) * rtl, D = Math.max(W * .55, 260), t = { duration: 540 }, fs = COL.map((c, i) => film(`width:${D}px;height:${D}px;background:${c};border-radius:${["50%", `12px 50% 50% 50%`, "50% 50% 12px 50%"][i]}`)), top = [.02, .5, .24];
      return () => {
        old([{ transform: "none", opacity: 1, easing: IO }, { transform: `translateX(${s * W * .55}px) rotate(${s * 3}deg)`, opacity: 0, offset: .7 }, { transform: `translateX(${s * W * .55}px) rotate(${s * 3}deg)`, opacity: 0 }], t);
        neu([{ transform: `translateX(${-s * W * .8}px) rotate(${-s * 4}deg)`, opacity: 0 }, { transform: `translateX(${-s * W * .7}px) rotate(${-s * 3.6}deg)`, opacity: 1, offset: .12, easing: OUT }, { transform: "none", opacity: 1 }], t);
        fs.forEach((n, i) => { const a = s < 0 ? W + 20 : -D - 20, b = s < 0 ? -D - 20 : W + 20, y = top[i] * H; run(`new(${n})`, [{ transform: `translate(${a}px,${y}px) rotate(0deg)`, opacity: .9 }, { transform: `translate(${b}px,${y}px) rotate(${s * 120}deg)`, opacity: .9 }], { duration: 440 + i * 70, easing: "cubic-bezier(.45,.1,.3,1)", delay: i * 25 }); });
      };
    },
  });

  const on = () => { if (ours()) count(); else { for (const s of d.querySelectorAll("[data-table-n]")) delete s.dataset.tableN; } };
  if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", on); else on();
  addEventListener("pb-skin", on);
})();
