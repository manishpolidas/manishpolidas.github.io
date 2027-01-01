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
// The look "Words that act": draws the word of each main tool so that it does what the tool does, fits headings to their place, and moves between pages.
// The site's own words stay in the page as text. What is drawn here is aria-hidden, never catches a click, and goes away with the look.
(() => {
  const d = document, h = d.documentElement, K = "acting"; if (window.wdOn) return; window.wdOn = 1;
  const calm = matchMedia("(prefers-reduced-motion:reduce)"), forced = matchMedia("(forced-colors:active)"), $ = (s, r = d) => r.querySelector(s), $$ = (s, r = d) => [...r.querySelectorAll(s)];
  const on = () => h.dataset.skin === K && !forced.matches, mem = { get: (k) => { try { return JSON.parse(sessionStorage[k] || "null"); } catch { return null; } }, set: (k, v) => { try { v ? (sessionStorage[k] = JSON.stringify(v)) : sessionStorage.removeItem(k); } catch {} } };
  const me = d.currentScript?.src || $("#acting-js")?.src; if (me && on()) { const l = d.createElement("link"); l.rel = "preload"; l.as = "font"; l.type = "font/woff2"; l.crossOrigin = ""; l.href = new URL("../fonts/acting-anybody.woff2", me); d.head.append(l); }

  /* ---------- Sizes of the letters at weight 900: width, left and right edge at font-stretch 50, 100 and 150, then bottom and top, in thousandths ---------- */
  const M = {}; for (const s of "A380,5,375,787,27,761,1195,50,1148,0,676|B372,6,366,734,38,690,1097,70,1016,0,675|C370,7,365,727,16,696,1084,26,1029,-4,682|D370,6,365,728,38,702,1085,70,1041,0,675|E251,6,246,606,33,567,962,60,889,0,675|F250,7,244,564,28,530,877,49,816,0,675|G372,6,366,753,23,701,1134,40,1036,-4,682|H372,6,365,750,38,698,1128,70,1030,0,675|I187,6,181,350,59,286,513,112,392,0,675|J368,7,362,728,25,680,1087,44,997,-6,675|K383,6,379,704,38,696,1025,70,1013,0,675|L254,6,247,553,38,522,853,70,797,0,675|M604,6,599,1006,38,954,1408,70,1311,0,675|N480,6,474,869,38,817,1258,70,1160,0,675|O368,6,363,749,23,724,1130,40,1087,-6,682|P372,6,367,702,38,678,1033,70,989,0,675|Q368,6,363,749,23,724,1130,40,1087,-152,682|R376,6,376,724,38,700,1074,70,1024,0,675|S375,6,369,737,27,699,1100,48,1030,-4,682|T310,6,304,690,34,654,1069,63,1005,0,675|U372,7,367,754,36,712,1137,66,1058,-4,675|V386,6,381,751,23,726,1116,41,1070,0,675|W609,5,606,1110,16,1088,1610,27,1571,0,675|X404,2,402,753,1,752,1102,0,1102,0,675|Y398,2,398,770,2,771,1143,2,1144,0,675|Z254,7,248,626,28,584,998,50,921,0,675|a382,6,375,728,25,682,1076,44,990,-7,599|b370,6,364,724,37,694,1079,68,1024,-4,785|c376,6,369,682,18,652,990,31,935,-6,598|d370,7,364,732,24,679,1095,41,995,-4,785|e375,6,369,724,23,692,1074,40,1017,-6,600|f289,7,284,544,10,509,799,15,735,0,790|g371,7,365,734,24,681,1098,41,998,-236,598|h370,6,364,718,37,666,1068,68,968,0,785|i190,8,181,332,48,274,474,88,368,0,785|j195,-28,186,348,-66,291,502,-105,396,-230,785|k391,6,390,696,37,674,1002,68,966,0,785|l185,7,179,332,51,277,481,96,376,0,785|m554,6,548,1052,37,999,1550,68,1450,0,598|n370,6,364,714,37,662,1060,68,960,0,598|o370,6,365,726,24,696,1082,41,1027,-4,600|p370,6,364,724,37,694,1079,68,1024,-222,598|q370,7,364,726,24,678,1083,41,992,-222,598|r370,6,364,716,37,662,1062,68,962,0,598|s378,6,373,718,32,686,1060,60,1001,-4,598|t280,6,274,567,10,538,855,13,804,-8,730|u372,7,364,713,32,663,1055,57,962,-4,593|v392,4,389,696,5,681,1000,7,974,0,593|w636,2,635,1049,21,1024,1462,41,1412,0,593|x393,2,391,719,9,704,1046,16,1019,0,593|y407,2,407,696,8,678,985,16,950,-234,593|z252,7,247,596,35,558,940,60,871,0,593|0372,6,368,672,26,634,971,46,901,-8,681|1328,6,321,634,28,608,941,44,896,0,676|2372,6,365,688,34,650,1005,62,937,0,681|3366,6,360,684,30,652,1001,53,944,-8,681|4402,6,395,678,21,653,955,36,911,0,675|5366,6,360,678,26,640,989,45,919,-7,675|6366,6,359,684,24,646,1003,43,933,-7,681|7322,7,317,612,10,602,903,13,888,0,675|8366,6,360,675,32,640,984,59,921,-8,681|9366,6,359,687,34,657,1009,63,955,-7,681| 100,0,100,262,0,262,425,0,425,0,0|.190,0,190,280,0,280,371,0,371,0,0|,206,0,206,350,0,350,494,0,494,0,0|-235,0,235,494,0,494,754,0,754,0,0|'146,0,146,212,0,212,278,0,278,0,0|?390,0,390,700,0,700,1009,0,1009,0,0|:190,0,190,286,0,286,382,0,382,0,0|(238,0,238,412,0,412,587,0,587,0,0|)238,0,238,418,0,418,598,0,598,0,0".split("|")) M[s[0]] = s.slice(1).split(",").map((v) => v / 1000);
  const PLUG = {"P":[["MLLQQQQZ",[180,303,180,548,183,548,192,548,192,526,192,503,192,427,192,349,192,326,193,303,183,303],[266,320,266,521,388,521,422,521,436,501,451,481,451,420,451,360,436,340,422,320,388,320],[353,336,353,494,594,494,651,494,680,476,710,459,710,415,710,371,681,354,652,336,594,336]]],"o":[["MQQQQQQQQZ",[185,123,178,123,178,145,179,168,179,301,179,436,178,458,178,480,185,480,193,480,192,458,192,436,192,301,192,168,192,145,193,123,185,123],[360,147,311,147,280,174,249,200,249,298,249,396,280,422,311,448,360,448,408,448,439,422,470,396,470,298,470,200,439,174,408,147,360,147],[534,172,444,172,382,203,320,234,320,296,320,358,382,388,444,418,534,418,625,418,686,388,748,358,748,296,748,234,686,203,625,172,534,172]]],"e":[]};
  const mix = (m, k, w) => { const a = w < 100 ? 0 : 1, t = (w - 50 - a * 50) / 50; return m[a * 3 + k] + (m[a * 3 + 3 + k] - m[a * 3 + k]) * t; }, BASE = 0.7775;
  const wide = (t, w, gap = 0) => { let s = 0; for (const c of t) s += mix(M[c], 0, w) + gap; return s - gap; }, known = (t) => [...t].every((c) => M[c]);
  /** The width of the letters does the work, a small stretch does the rest. */
  function solve(t, bw, bh, o) {
    const gap = o.gap || 0, f = M[t[0]], l = M[t[t.length - 1]]; let y0 = 0, y1 = 0; for (const c of t) { y0 = Math.min(y0, M[c][9]); y1 = Math.max(y1, M[c][10]); }
    const need = (w) => wide(t, w, gap) - mix(f, 1, w) - mix(l, 0, w) + mix(l, 2, w); let fs = bh / (y1 - y0), lo = 50, hi = 150; const r = bw / fs;
    if (r <= need(50)) hi = 50; else if (r >= need(150)) lo = 150; else for (let i = 0; i < 14; i++) { const m = (lo + hi) / 2; need(m) < r ? (lo = m) : (hi = m); }
    const w = (lo + hi) / 2, mn = o.min || 0.82; let sx = r / need(w); if (sx < mn) { fs *= sx / mn; sx = mn; } sx = Math.min(sx, o.max || 1.45);
    return { fs, w, sx, gap, y1, x: -mix(f, 1, w) * fs * sx, h: (y1 - y0) * fs };
  }
  const el = (c, ...kids) => { const e = d.createElement("span"); e.className = c; e.append(...kids); return e; };
  /** One drawn word. Letters stand alone only where that is right for the script. */
  function W(t) { const e = el("wd-w"); e._t = t; e._k = known(t); if (e._k) [...t].forEach((c, i) => { const l = d.createElement("i"); l.style.setProperty("--i", i); l.textContent = c === " " ? "\u00a0" : c; e.append(l); }); else { const l = d.createElement("i"); l.style.setProperty("--i", 0); l.textContent = t; e.append(l); } return e; }
  function put(e, bw, bh, o = {}) {
    if (bw < 4 || bh < 4) return;
    if (!e._k) { e.style.cssText = "font-size:100px"; const w = e.offsetWidth || 1, fs = Math.min(bh / 1.3, (bw / w) * 100 / 0.6), sx = Math.min(1.5, bw / (w * fs / 100)); e.style.cssText = `font-size:${fs}px;line-height:1.3;transform:translate(${o.dx || 0}px,${(o.dy || 0) + bh - fs * 1.3}px) scaleX(${sx})`; return; }
    const s = solve(e._t, bw, bh, o), y = (o.bot || s.h > bh * 0.8 ? bh - s.h : (bh - s.h) / 2) + (o.dy || 0);
    e.style.cssText = `font-size:${s.fs}px;font-stretch:${s.w}%;transform:translate(${s.x + (o.dx || 0)}px,${y - (BASE - s.y1) * s.fs}px) scaleX(${s.sx})`; e._w = s.w;
    if (s.gap) [...e.children].forEach((l, i) => (l.style.marginLeft = i ? s.gap + "em" : "0"));
  }

  /* ---------- The nine words of the wall ---------- */
  const SIGN = '<svg viewBox="20 10 570 240" stroke-width="27"><path pathLength="1" d="M158 58C140 20 72 20 68 62c-3 40 78 42 76 88-2 46-84 54-108 8"/><path pathLength="1" d="M176 168c20-14 34-40 40-68-8 34-14 84 12 86 22 2 36-28 48-52M350 112c-16-26-66-18-74 24-6 42 44 54 70 8 6-14 9-30 11-44-2 50-6 142-54 138-40-4-26-42 20-54 48-12 72-50 84-86-4 30-8 58-12 86 6-42 42-96 70-88 26 8-4 82 26 88 26 4 54-22 76-46"/><circle cx="226" cy="42" r="8" fill="currentColor"/></svg>';
  const ID = { "merge-pdf": "merge", "split-pdf": "split", "compress-pdf": "compress", "sign-pdf": "sign", "redact-pdf": "redact", "pdf-to-word": "word", "watermark-pdf": "watermark", "protect-pdf": "protect", "ocr-pdf": "ocr" };
  function build(a) {
    const id = ID[a.dataset.t], t = a.dataset.wdt = a.lastElementChild.textContent.trim(); a.querySelector(".wd")?.remove(); const b = el("wd wd-" + id + " notranslate"), p = el("wd-p"); b.setAttribute("aria-hidden", "true"); b.setAttribute("translate", "no"); b._id = id; b.append(p);
    if (id === "split" && known(t)) p.append(el("wd-h wd-h1", W(t)), el("wd-h wd-h2", W(t))); else if (id === "compress") p.append(el("wd-slab"), el("wd-sq", W(t)));
    else if (id === "sign" && t === "Sign") p.innerHTML = SIGN; else if (id === "redact") p.append(W(t), el("wd-bar"));
    else if (id === "watermark") { for (const [o, y] of [[18, -1], [18, 1], [42, -0.5], [42, 0.5]]) { const g = el("wd-gh", W(t)); g.style.cssText = `--o:${o}%;--y:${y * 69}%`; p.append(g); } p.append(W(t)); }
    else if (id === "word" && t === "To Word") p.append(W("To"), el("wd-ser", W("Word")), el("wd-san", W("Word"))); else p.append(W(t));
    a.insertBefore(b, a.lastElementChild); a.classList.add("wd-on"); return b;
  }
  function lay(a) {
    const b = a.querySelector(".wd"); if (!b) return; const id = b._id, w0 = a.clientWidth, h0 = a.clientHeight; if (!w0) return; const ws = $$(".wd-w", b), px = Math.max(10, Math.min(22, w0 * 0.03)), py = Math.max(8, h0 * 0.1), bw = w0 - 2 * px, bh = h0 - 2 * py, o = (x) => ({ dx: px, dy: py, ...x });
    if (!ws.length) return; if (id === "merge") put(ws[0], bw, bh, o({ gap: ws[0]._k ? (bw / bh > 3.2 ? -0.15 : -0.085) : 0 })); else if (id === "split" && ws.length === 2) ws.forEach((w) => put(w, bw, bh * 0.94, o({ dy: py + bh * 0.03 })));
    else if (id === "compress") { const s = h0 * 0.36; put(ws[0], bw, h0 - s - py * 0.6 - 6, o({ dy: s + 6, max: 1.9, bot: 1 })); } else if (id === "redact") put(ws[0], bw, bh, o({ max: 1.9 })); else if (id === "watermark") ws.forEach((w) => put(w, bw, h0 * 0.52, o({ dy: h0 * 0.24, max: 1.7 })));
    else if (id === "word" && ws.length === 3) { const a1 = bw * 0.28, g = bw * 0.035, rest = bw - a1 - g, ch = bh / 0.72; put(ws[0], a1, bh, o()); put(ws[2], rest, bh, o({ dx: px + a1 + g })); ws[1].style.cssText = `font-size:${ch}px;transform:translate(${px + a1 + g}px,${py + bh - ch * 0.857}px) scaleX(${rest / (ch * 2.641)})`; }
    else if (id === "protect") { put(ws[0], bw, bh, o({ gap: 0.012 })); if (ws[0]._t === "Protect") plug(ws[0]); } else if (id === "ocr") { put(ws[0], bw, bh, o()); if (ws[0]._t === "OCR") ["0.05em", "0.022em", "0em"].forEach((v, i) => ws[0].children[i].style.setProperty("--bl", v)); } else put(ws[0], bw, bh, o());
  }
  /** Every opening in the letters of Protect is closed by a piece of its own. */
  function plug(e) { const s = e._w, a = s < 100 ? 1 : 2, t = (s - 50 * a) / 50; [..."Protect"].forEach((c, i) => { const l = e.children[i]; l.querySelector("svg")?.remove(); if (!PLUG[c]) return; const svg = d.createElementNS("http://www.w3.org/2000/svg", "svg"); svg.setAttribute("viewBox", "0 0 1000 1000"); for (const [op, ...n] of PLUG[c]) { const v = n[a - 1].map((x, k) => { const q = x + (n[a][k] - x) * t; return Math.round(k % 2 ? BASE * 1000 - q : q); }); let k = 0, p = ""; for (const o of op) { const m = o === "Q" ? 4 : o === "Z" ? 0 : 2; p += o + v.slice(k, k + m).join(" "); k += m; } const q = d.createElementNS("http://www.w3.org/2000/svg", "path"); q.setAttribute("d", p); svg.append(q); } l.append(svg); }); }

  /* ---------- Headings fitted to their place: the real text, only its size and width are set ---------- */
  const fits = new Map(); // element: [largest size, smallest size, share of the place]
  const bare = (e) => { for (const v of ["--wd-fs", "--wd-ws", "--wfs", "--wst"]) e.style.removeProperty(v); };
  function fitLine(e, bw, big, small, lines) {
    const t = (e.firstChild?.nodeType === 3 && e.childNodes.length === 1 ? e.textContent : "").trim(); if (!t || !known(t)) return bare(e);
    const z = +getComputedStyle(h).getPropertyValue("--z") || 1; if (bw < 60) return;
    let best = null; for (let n = 1; n <= lines; n++) { // break into n lines, the widest counts
      const ws = t.split(/ +/); if (ws.length < n) break; const goal = wide(t, 100) / n, L = [""]; for (const w of ws) { const i = L.length - 1, c = L[i] ? L[i] + " " + w : w; if (L[i] && i < n - 1 && wide(c, 100) > goal * 1.08) L.push(w); else L[i] = c; }
      const at = (w) => Math.max(...L.map((x) => wide(x, w))) + 0.03; let fs = bw / at(50); if (fs < small * z && n < lines) continue; fs = Math.min(fs, (big * z) / (n > 1 ? 1 + 0.35 * (n - 1) : 1)); let lo = 50, hi = 150; for (let i = 0; i < 12; i++) { const m = (lo + hi) / 2; at(m) * fs < bw ? (lo = m) : (hi = m); } best = { fs, w: lo, n }; if (fs >= Math.min(big * z * 0.62, 60)) break; }
    if (best) { const top = !e.closest(".drawers"); e.style.setProperty(top ? "--wfs" : "--wd-fs", Math.max(best.fs, 18).toFixed(1) + "px"); e.style.setProperty(top ? "--wst" : "--wd-ws", best.w.toFixed(1) + "%"); }
  }
  const phone = () => innerWidth <= 760;
  function find() { if (!on()) return; const n = fits.size;
    for (const a of $$(".tools9 a[data-t]")) if (!a.querySelector(".wd") && ID[a.dataset.t] && a.lastElementChild?.tagName === "SPAN") { build(a); lay(a); ro.observe(a); mo.observe(a.lastElementChild, { childList: true, characterData: true, subtree: true }); }
    const p = $("#paper"); if (p && !$(".wd-drop", p)) { const b = el("wd wd-drop notranslate", W("Drop")); b.setAttribute("aria-hidden", "true"); b.setAttribute("translate", "no"); p.prepend(b); ro.observe(b); layDrop(b); }
    for (const b of $$(".drawers summary b")) if (!fits.has(b)) { fits.set(b, 1); ro.observe(b.closest("summary")); }
    const t = $("#tool") && $(".top h1"); if (t && !fits.has(t)) { fits.set(t, 2); ro.observe(t.parentElement); } inside(); if (fits.size > n) refit();
  }
  /** Inside a tool: the word of the drop area, of a result and of the ZIP page fill their line too. */
  const BIG = { ".drop:not(.small)>.btn:first-of-type": 3, ".verdict:not(.cl-no,.ph-no,.mov-no,.pvbad,.old)>b": 4, ".zd-tag": 5 };
  function inside() { if ($("#tool")) for (const s in BIG) for (const e of $$("#tool " + s)) if (!fits.has(e)) { fits.set(e, BIG[s]); ro.observe(e.parentElement); } }
  let inRaf = 0; const inMo = new MutationObserver(() => { if (on()) { inside(); cancelAnimationFrame(inRaf); inRaf = requestAnimationFrame(refit); } });
  const layDrop = (b) => { const w = b.clientWidth, v = b.clientHeight; if (w && v > 20) put(b.firstChild, w, v, { min: 0.9 }); };
  function refit() { for (const [e, k] of fits) if (e.isConnected) { if (k === 1) { const s = e.closest("summary"), w = s.clientWidth - 2 * parseFloat(getComputedStyle(s).paddingInlineStart); if (w > 0) fitLine(e, phone() ? w - 34 : Math.max(280, w * 0.37), phone() ? 46 : 58, 24, 2); } else if (k > 2) { const p = phone(), b = k === 5 ? e : e.parentElement, c = getComputedStyle(b), w = b.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight) - 2, t = k === 4 ? Math.min(innerHeight * 0.34, p ? 170 : 260) : Math.min(innerHeight * 0.22, p ? 96 : 180); if (w > 0) fitLine(e, w, t, p ? 40 : 84, 3); } else fitLine(e, e.parentElement.clientWidth - 2, phone() ? 84 : 132, phone() ? 34 : 54, 3); } }

  /* ---------- Acting: with the pointer or the keyboard on a word, and once in turn when the site is opened ---------- */
  let turns = [], gone = 0; const hush = () => { turns.forEach(clearTimeout); turns = []; $(".wd-open")?.classList.remove("wd-open"); };
  const play = (a) => { const b = a?.querySelector(".wd"); if (!b || calm.matches || d.hidden) return; b.classList.remove("wd-go"); void b.offsetWidth; b.classList.add("wd-go"); clearTimeout(b._c); b._c = setTimeout(() => b.classList.remove("wd-go"), 1900); };
  const tile = (e) => on() && e.target.closest?.(".tools9 a");
  d.addEventListener("pointerover", (e) => { if (e.pointerType === "touch") return; const a = tile(e); if (a && !a.contains(e.relatedTarget) && !a.querySelector(".wd-go")) { hush(); play(a); } });
  d.addEventListener("focusin", (e) => { const a = tile(e); if (a && a.matches(":focus-visible")) play(a); });
  d.addEventListener("visibilitychange", () => d.hidden && hush());
  function opening() { if (!on() || calm.matches || d.hidden || mem.get("pb-acting-seen") || scrollY > 40) return; const u = $(".tools9"); if (!u) return; mem.set("pb-acting-seen", 1); u.classList.add("wd-open"); $$("a", u).forEach((a, i) => { a.style.setProperty("--n", i + 1); turns.push(setTimeout(() => play(a), 1150 + i * 240)); }); turns.push(setTimeout(() => u.classList.remove("wd-open"), 1500)); }

  /* ---------- A click on a word opens its tool at once, while no paper is on the desk. With papers, or when a tool is dragged, home.js does what it always does. ---------- */
  let down = null, dragged = false; addEventListener("pointerdown", (e) => { down = [e.clientX, e.clientY]; dragged = false; }, true); addEventListener("pointermove", (e) => { if (down && e.buttons && Math.hypot(e.clientX - down[0], e.clientY - down[1]) >= 8) dragged = true; }, true);
  addEventListener("click", (e) => {
    if (!on() || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return; const a = e.target.closest?.("a[href]"); if (!a || a.origin !== location.origin || a.target || a.hasAttribute("download")) return;
    const t = a.closest(".tools9"); if (t && dragged && e.detail) return; if (t && !d.body.classList.contains("has") && !d.body.classList.contains("held")) e.stopPropagation(); // the link itself does the rest
    hush();
  }, true);

  /* ---------- Between pages: the plate of the word that was pressed jumps to the whole screen, the name of the next page is stamped on it, and both fly up like a curtain. ---------- */
  const dark = (c) => { const v = d.createElement("canvas").getContext("2d"); v.fillStyle = c; v.fillRect(0, 0, 1, 1); const p = v.getImageData(0, 0, 1, 1).data; return p[0] * .3 + p[1] * .59 + p[2] * .11 < 130; };
  window.pbMotion("acting", "pb-acting-move", {
    plainFigure: true,
    take: (a, own) => { const e = a && a.closest(".tools9 a,.drawers details,.grid li"), v = (x, n) => x && getComputedStyle(x).getPropertyValue(n).trim(); return { c: v(e, "--wb") || v($("#tool") || d.body, "--wslab") || "#FFD60A" }; },
    tap: (bit) => {
      const c = h.dataset.theme === "dark" ? "#FFD60A" : "#161214"; bit(`left:-22px;top:-22px;width:44px;height:44px;box-shadow:inset 0 0 0 5px ${c}`, [{ transform: "scale(.2) rotate(0)", opacity: 1 }, { transform: "scale(1.1) rotate(45deg)", opacity: 1, offset: .55 }, { transform: "scale(1.3) rotate(45deg)", opacity: 0 }], { duration: 420 });
      const C = ["#FF5A1F", "#1A2BD8", "#FF8BA3", "#00A06A"]; for (let i = 0; i < 4; i++) { const r = i * 90; bit(`left:-4px;top:-4px;width:20px;height:8px;background:${C[i]};transform-origin:4px 4px`, [{ transform: `rotate(${r}deg) translateX(8px) scaleX(.2)` }, { transform: `rotate(${r}deg) translateX(30px) scaleX(1.2)`, offset: .45 }, { transform: `rotate(${r}deg) translateX(52px) scaleX(0)` }], { duration: 440 }); }
    },
    go: (m, { W: w, H: hh, film, run, old, neu, OUT }) => {
      const b = m.b || { x: 0, y: hh * .8, w, h: hh * .2 }, c = m.c, t = { duration: 680 }, E = "cubic-bezier(.6,0,.1,1)", s = m.k === "out" ? 1 : -1, P = film(`width:${w}px;height:${hh}px;background:${c}`);
      const txt = (m.k === "out" ? $(".logo") : $("#main h1") || $(".logo"))?.textContent.trim().slice(0, 34) || "", long = Math.max(...txt.split(" ").map((x) => x.length), txt.length / 3, 4), N = txt && film(`display:grid;place-items:center;text-align:center;width:${w}px;height:${hh}px;box-sizing:border-box;padding:0 5vw;color:${dark(c) ? "#fff" : "#161214"};font:900 ${Math.min(w * .98 / long, hh * .26, 210).toFixed(0)}px/.9 var(--word)`, txt), from = `translate(${b.x}px,${b.y}px) scale(${(b.w / w).toFixed(4)},${(b.h / hh).toFixed(4)})`, gone = `translate(0px,${s * 101}%) scale(1,1)`, full = "translate(0px,0px) scale(1,1)";
      return () => {
        run(`new(${P})`, [{ transform: from, transformOrigin: "0 0", easing: E }, { transform: full, transformOrigin: "0 0", offset: .4 }, { transform: full, transformOrigin: "0 0", offset: .52, easing: E }, { transform: gone, transformOrigin: "0 0" }], t);
        if (N) run(`new(${N})`, [{ transform: "scale(1.5)", opacity: 0 }, { transform: "scale(1.5)", opacity: 0, offset: .2, easing: "cubic-bezier(.2,.9,.2,1)" }, { transform: "scale(1)", opacity: 1, offset: .42 }, { transform: "scale(1)", opacity: 1, offset: .48, easing: E }, { transform: `translateY(${s * 130}%) scale(1)`, opacity: 1 }], t);
        old([{ opacity: 1 }, { opacity: 1, offset: .45 }, { opacity: 0, offset: .451 }, { opacity: 0 }], t); neu([{ opacity: 0, transform: `translateY(${-s * 90}px)` }, { opacity: 0, transform: `translateY(${-s * 90}px)`, offset: .45 }, { opacity: 1, transform: `translateY(${-s * 90}px)`, offset: .451 }, { opacity: 1, transform: `translateY(${-s * 90}px)`, offset: .54, easing: OUT }, { opacity: 1, transform: "none" }], t);
      };
    },
  });

  /* ---------- Watching ---------- */
  let raf = 0; const again = new Set(), ro = new ResizeObserver((l) => { for (const x of l) again.add(x.target); cancelAnimationFrame(raf); raf = requestAnimationFrame(() => { let r = false; for (const e of again) e.matches(".tools9 a") ? lay(e) : e.matches(".wd-drop") ? layDrop(e) : (r = true); again.clear(); if (r) refit(); }); });
  const mo = new MutationObserver((l) => { for (const a of new Set(l.map((x) => (x.target.nodeType === 1 ? x.target : x.target.parentElement)?.closest(".tools9 a")))) if (a && a.lastElementChild.textContent.trim() !== a.dataset.wdt) { build(a); lay(a); } });
  const grow = new MutationObserver(() => find()), fly = new MutationObserver((l) => { for (const x of l) for (const n of x.addedNodes) if (n.className === "fly" && on()) { const a = $(".tools9 a[aria-pressed=true]"); if (!a) continue; const w = el("wd-fly", a.lastElementChild.textContent), c = getComputedStyle(a); w.style.cssText = `background:${c.getPropertyValue("--wb")};color:${c.getPropertyValue("--wf")}`; n.append(w); } });
  function start() { if (!on()) return; find(); if (d.readyState === "loading") grow.observe(d, { childList: true, subtree: true }); if (d.body) fly.observe(d.body, { childList: true }); const t = $("#tool"); if (t) inMo.observe(t, { childList: true, characterData: true, subtree: true }); }
  function stop() { inMo.disconnect(); hush(); ro.disconnect(); mo.disconnect(); fly.disconnect(); grow.disconnect(); for (const e of $$(".wd,.wd-fly")) e.remove(); for (const a of $$(".wd-on")) { a.classList.remove("wd-on"); delete a.dataset.wdt; a.style.removeProperty("--n"); } for (const e of fits.keys()) bare(e); fits.clear(); }
  let was = on(); addEventListener("pb-skin", () => { const now = on(); if (now === was) return; was = now; now ? start() : stop(); }); forced.addEventListener("change", () => dispatchEvent(new Event("pb-skin")));
  start(); const ready = () => { grow.disconnect(); if (on()) { start(); opening(); } }; d.readyState === "loading" ? d.addEventListener("DOMContentLoaded", ready) : ready();
})();
