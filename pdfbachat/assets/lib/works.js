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
// The paper works: what moves in this theme. The camera between the town and a machine, sheets on the belts, the lorry when a file is ready.
// Loaded only when the theme is chosen. It adds decoration only (aria-hidden, no clicks) and takes it away when another theme is chosen.
(() => {
  const d = document, h = d.documentElement, on = () => h.dataset.skin === "works", calm = matchMedia("(prefers-reduced-motion:reduce)");

  /* The camera: it drives up to the machine that was pressed, and away from it on the way back. Paper flies up where it starts. */
  const leaf = (w) => `width:${w}px;height:${Math.round(w * 1.3)}px;background:#fff;border-radius:4px;box-shadow:inset 0 0 0 2px #26897A,inset 0 ${Math.round(w * .3)}px 0 #BFE9DC`;
  window.pbMotion("works", "pb-works", {
    time: 640,
    tap: (bit) => {
      bit("left:-26px;top:-26px;width:52px;height:52px;border-radius:50%;box-shadow:inset 0 0 0 5px #FBBD2E", [{ transform: "scale(.2)", opacity: 1 }, { transform: "scale(1.15)", opacity: 0 }], { duration: 440 });
      const C = ["#fff", "#F7674F", "#FBBD2E", "#26897A", "#fff"]; for (let i = 0; i < 5; i++) { const x = (i - 2) * 17, y = -34 - (i % 2) * 14; bit(`left:-6px;top:-8px;width:12px;height:16px;border-radius:2px;background:${C[i]};box-shadow:0 0 0 1.5px #0E332D`, [{ transform: "scale(.3)", opacity: 1, easing: "cubic-bezier(.1,.7,.4,1)" }, { transform: `translate(${x}px,${y}px) rotate(${(i - 2) * 50}deg)`, opacity: 1, offset: .42, easing: "cubic-bezier(.5,0,.9,.6)" }, { transform: `translate(${x * 1.5}px,${y + 64}px) rotate(${(i - 2) * 120}deg) scale(.7)`, opacity: 0 }], { duration: 560 }); }
    },
    go: (m, { W, H, film, run, old, neu }) => {
      // The page is a board of the town: it tips over, rides off along its belt, and the next board rides in and lies down flat.
      const s = m.k === "out" ? -1 : 1, t = { duration: 640 }, fl = [0, 1, 2].map((i) => film(leaf(46 - i * 6))), z = W < 760 ? .58 : .62, iso = `perspective(2600px) rotateX(54deg) rotateZ(-40deg) scale(${z})`, flat = "perspective(2600px) rotateX(0deg) rotateZ(0deg) scale(1)", at = (x, y, f) => `translate(${(x * W).toFixed(0)}px,${(y * H).toFixed(0)}px) ${f}`, far = W < 760 ? 1.35 : 1.05;
      const up = [[-.16, -.3, -50], [.05, -.42, 30], [.2, -.24, 80]];
      return () => {
        old([{ transform: at(0, 0, flat), opacity: 1, easing: "cubic-bezier(.5,0,.5,1)" }, { transform: at(-.03 * s, 0, iso), opacity: 1, offset: .34, easing: "cubic-bezier(.5,0,.8,.6)" }, { transform: at(-far * s, -.62 * s, iso), opacity: 1, offset: .68 }, { transform: at(-far * s, -.62 * s, iso), opacity: 0 }], t);
        neu([{ transform: at(far * s, .62 * s, iso), opacity: 1 }, { transform: at(far * s, .62 * s, iso), opacity: 1, offset: .22, easing: "cubic-bezier(.2,.5,.4,1)" }, { transform: at(.03 * s, 0, iso), opacity: 1, offset: .58, easing: "cubic-bezier(.3,0,.15,1)" }, { transform: at(0, 0, flat), opacity: 1 }], t);
        fl.forEach((n, i) => { const [a, b, r] = up[i], k = Math.min(W, 900); run(`new(${n})`, [{ transform: `translate(${m.x - 20}px,${m.y - 20}px) scale(.3)`, opacity: 1, easing: "cubic-bezier(.15,.7,.4,1)" }, { transform: `translate(${m.x - 20 + a * k}px,${m.y - 20 + b * H * .8}px) rotate(${r}deg)`, opacity: 1, offset: .5, easing: "cubic-bezier(.5,0,.9,.7)" }, { transform: `translate(${m.x - 20 + a * k * 1.5}px,${m.y + b * H * .2 + 60}px) rotate(${r * 2.4}deg) scale(.8)`, opacity: 0 }], { duration: 600, delay: i * 30 }); });
      };
    },
  });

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

  const put = () => { live(); watch(); }, take = () => { life && life.remove(); life = null; eye && eye.disconnect(); eye = null; mo && mo.disconnect(); mo = null; ends.forEach((x) => x.remove()); ends = []; };
  const turn = () => (on() ? (d.readyState === "loading" ? d.addEventListener("DOMContentLoaded", () => on() && put(), { once: true }) : put()) : take());
  addEventListener("pb-skin", turn); calm.addEventListener && calm.addEventListener("change", () => { if (calm.matches) take(); else turn(); }); turn();
})();
