// The paper works: what moves in this theme. The camera between the town and a machine, sheets on the belts, the lorry when a file is ready.
// Loaded only when the theme is chosen. It adds decoration only (aria-hidden, no clicks) and takes it away when another theme is chosen.
(() => {
  const d = document, h = d.documentElement, on = () => h.dataset.skin === "works", calm = matchMedia("(prefers-reduced-motion:reduce)"), KEY = "works-cam";
  const base = h.dataset.base || "/pdfbachat/", page = (u) => { try { const p = new URL(u, location.href); return p.origin === location.origin && p.pathname.startsWith(base) ? p.pathname.slice(base.length).replace(/\/$/, "") : null; } catch { return null; } };
  const px = (s) => parseFloat(s) || 0, mem = (v) => { try { if (v === undefined) return JSON.parse(sessionStorage[KEY] || "null"); if (v) sessionStorage[KEY] = JSON.stringify(v); else delete sessionStorage[KEY]; } catch { return null; } };
  const seen = (p) => p && p.x > -60 && p.x < innerWidth + 60 && p.y > -40 && p.y < innerHeight + 60;

  /* Where a machine stands on the screen, and how large: {x, y, s}, s = screen px for one unit of the drawing */
  function inTown(slug) {
    const a = d.querySelector(`.tools9 a[href$="/${slug}/"]`), b = a && a.getBoundingClientRect(); if (!b || !b.width || d.body.classList.contains("has")) return null;
    const c = getComputedStyle(a, "::before"), s = px(c.width) / 240; return s ? { x: b.left + b.width / 2, y: b.top + px(c.top) + 230 * s, s } : null;
  }
  function atTool() {
    const t = d.querySelector(".w>.top"); if (!t) return null; const c = getComputedStyle(t, "::after"); if (c.content === "none") return null;
    const r = t.getBoundingClientRect(), s = px(c.backgroundSize.split(" ").pop()) / 560, p = c.backgroundPosition.split(" "); if (!s) return null;
    const x = px(c.left) + 180 * s + (p[0].endsWith("px") ? px(p[0]) : 0); return { x: h.dir === "rtl" ? r.left + px(c.left) + px(c.width) - 180 * s : r.left + x, y: r.top + px(c.top) + 265 * s + (p[1] && p[1].endsWith("px") ? px(p[1]) : 0), s };
  }
  const way = (from, to) => (from === null || to === null || from === undefined || from === to ? "" : from === "" && to ? "in" : to === "" ? "out" : "pan");
  const dress = (k) => { h.classList.remove("works-go", "works-pan"); if (k) h.classList.add("works-go"); if (k === "pan") h.classList.add("works-pan"); };

  /* The last thing pressed: a machine far from the nine starts from the row it was chosen in */
  let tap = null; addEventListener("click", (e) => { const a = e.target.closest && e.target.closest("a[href]"); if (!a) return; const b = (a.querySelector("svg") || a).getBoundingClientRect(); tap = { to: page(a.href), x: b.left + b.width / 2, y: b.top + b.height / 2 }; }, true);

  addEventListener("pageswap", (e) => {
    const v = e.viewTransition; if (!v || !on()) return; const act = e.activation, from = page(location.href), to = act && act.entry ? page(act.entry.url) : null, k = way(from, to);
    if (!k || calm.matches || d.body.classList.contains("busy")) { mem(null); v.skipTransition(); return; }
    let a = null; if (k === "in") { a = inTown(to); if (!seen(a)) a = tap && tap.to === to ? { x: tap.x, y: tap.y, s: .3 } : null; } else if (k === "out") { a = atTool(); if (!seen(a)) a = null; }
    mem({ k, a, from, to }); dress(k); v.finished.finally(() => dress()).catch(() => {});
  });
  addEventListener("pagereveal", (e) => {
    const v = e.viewTransition; if (!v) return; const m = mem(); mem(null);
    if (!on() || !m || calm.matches || m.to !== page(location.href)) { v.skipTransition(); return; }
    dress(m.k); const go = () => { if (m.k === "pan") return; let A = m.a, D = m.k === "in" ? atTool() : inTown(m.from);
      if (!seen(D)) D = null; if (!A && !D) { fade(); return; } A = A || { x: innerWidth / 2, y: innerHeight / 2, s: D.s * 2 }; D = D || { x: A.x, y: A.y, s: A.s * .7 }; camera(A, D, m.k === "in" ? 560 : 500); };
    v.ready.then(go).catch(() => {}); v.finished.finally(() => dress()).catch(() => {});
  });
  const film = (k, which, t) => h.animate(k, { duration: t, easing: "linear", fill: "both", pseudoElement: `::view-transition-${which}(root)` });
  const fade = () => { film([{ opacity: 0 }, { opacity: 1 }], "new", 240); };
  /* One camera for both pages: the machine stays one machine, it travels from A to D. Nearer in the middle of the way. */
  function camera(A, D, t) {
    const N = 24, r = D.s / A.s, old = [], neu = [], f = (n) => n.toFixed(3), near = A.s < .4 ? .25 : .75;
    for (let i = 0; i <= N; i++) { const u = i / N, e = u < .5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2, S = Math.pow(r, e) * (1 + near * Math.sin(Math.PI * e)), x = A.x + (D.x - A.x) * e, y = A.y + (D.y - A.y) * e, n = S / r;
      old.push({ transform: `translate(${f(x - A.x * S)}px,${f(y - A.y * S)}px) scale(${f(S)})`, offset: u }); neu.push({ transform: `translate(${f(x - D.x * n)}px,${f(y - D.y * n)}px) scale(${f(n)})`, opacity: f(Math.min(1, Math.max(0, (u - .36) / .22))), offset: u }); }
    film(old, "old", t); film(neu, "new", t);
  }
  /* The page is shown when the machine is there, so that the camera has a place to go. A page without it does not wait longer than for its own text. */
  if (on() && "onpagereveal" in window && d.readyState === "loading" && mem()) { const l = d.createElement("link"); l.rel = "expect"; l.href = location.pathname === base ? "#hand" : "#tool"; l.setAttribute("blocking", "render"); d.head.append(l); }

  /* ---- sheets on the belts ---- */
  const RUNS = [[10.5, 8.5, 6, 0], [25.5, 13, 0, 4.2], [32, 8.5, 6, 0], [42.5, 14, 0, 5], [33, 25.5, -6, 0], [25.5, 29, 0, 5]], iso = (x, y) => [(x - y) * 17.32, (x + y) * 10 - 12];
  let life = null, eye = null, mo = null, ends = [];
  const rest = (v) => life && life.classList.toggle("works-rest", v || d.hidden);
  function live() {
    const main = d.querySelector(".home>main"); if (!main || life || calm.matches) return; life = d.createElement("i"); life.className = "works-life"; life.setAttribute("aria-hidden", "true");
    RUNS.forEach(([x, y, a, b], i) => { const s = d.createElement("b"), p = iso(x, y), q = iso(x + a, y + b); s.style.cssText = `--x:${p[0].toFixed(1)};--y:${p[1].toFixed(1)};--dx:${(q[0] - p[0]).toFixed(1)};--dy:${(q[1] - p[1]).toFixed(1)};--w:${-i * 1.7}s`; life.append(s); });
    main.append(life); const t = main.querySelector(".desk"); if (t && "IntersectionObserver" in window) { eye = new IntersectionObserver((l) => { life && (life.dataset.off = l[0].isIntersecting ? "" : "1"); rest(!l[0].isIntersecting); }); eye.observe(t); }
  }
  d.addEventListener("visibilitychange", () => rest(life && life.dataset.off === "1"));

  /* ---- the finish: a result has just come ---- */
  let had = false, last = 0;
  const shown = () => { const o = d.querySelector("#tool .out:not([hidden],.late)"); return o && o.offsetHeight && o.querySelector(".btn.main,a[download]") ? o : null; };
  function look() { const o = shown(); if (o && !had && !calm.matches && !d.hidden && performance.now() - last > 1500) { last = performance.now(); requestAnimationFrame(() => joy(o)); } had = !!o; }
  function joy(o, n = 0) { // the page may still be rolling down to the result: look again, at most four times
    const r = o.getBoundingClientRect(); if (!o.animate || !on()) return; if (r.bottom < 60 || r.top > innerHeight - 90) { if (n < 4) setTimeout(() => o.isConnected && joy(o, n + 1), 120); return; } const box = d.createElement("div"); box.className = "works-end"; box.setAttribute("aria-hidden", "true"); box.style.cssText = `position:fixed`; d.body.append(box); ends.push(box);
    const rtl = h.dir === "rtl" ? -1 : 1, X = rtl > 0 ? r.right - 130 : r.left + 130, Y = Math.max(70, r.top - 30), van = d.createElement("i"); van.className = "works-van"; van.style.cssText = `left:${X - 75}px;top:${Y - 60}px`; box.append(van);
    van.animate([{ transform: `translate(${-150 * rtl}px,-87px) scaleX(${rtl})`, opacity: 0 }, { transform: `scaleX(${rtl})`, opacity: 1, offset: .35, easing: "ease-in" }, { transform: `translate(${320 * rtl}px,185px) scaleX(${rtl})`, opacity: 1 }], { duration: 680, easing: "ease-out", fill: "both" });
    const C = ["#FFFFFF", "#F7674F", "#FBBD2E", "#26897A"]; for (let i = 0; i < 22; i++) { const b = d.createElement("i"), a = -Math.PI * (.1 + .8 * Math.random()), v = 70 + Math.random() * 130, w = 7 + Math.random() * 6; b.style.cssText = `left:${X}px;top:${Y}px;width:${w}px;height:${w * 1.3}px;background:${C[i % 4]};border-radius:2px`; box.append(b);
      b.animate([{ transform: "none", opacity: 1 }, { transform: `translate(${Math.cos(a) * v}px,${Math.sin(a) * v}px) rotate(200deg)`, opacity: 1, offset: .5, easing: "ease-in" }, { transform: `translate(${Math.cos(a) * v * 1.3}px,${Math.sin(a) * v * .3 + 70}px) rotate(420deg) scale(.5)`, opacity: 0 }], { duration: 560 + Math.random() * 120, easing: "cubic-bezier(.1,.7,.3,1)", fill: "both" }); }
    setTimeout(() => { box.remove(); ends = ends.filter((x) => x !== box); }, 720);
  }
  function watch() { const t = d.getElementById("tool"); if (!t || mo) return; had = !!shown(); let w = 0; mo = new MutationObserver(() => { if (!w) { w = 1; setTimeout(() => { w = 0; look(); }, 30); } }); mo.observe(t, { childList: true, subtree: true, attributes: true, attributeFilter: ["hidden", "class"] }); }

  const put = () => { live(); watch(); }, take = () => { life && life.remove(); life = null; eye && eye.disconnect(); eye = null; mo && mo.disconnect(); mo = null; ends.forEach((x) => x.remove()); ends = []; dress(); };
  const turn = () => (on() ? (d.readyState === "loading" ? d.addEventListener("DOMContentLoaded", () => on() && put(), { once: true }) : put()) : take());
  addEventListener("pb-skin", turn); calm.addEventListener && calm.addEventListener("change", () => { if (calm.matches) take(); else turn(); }); turn();
})();
