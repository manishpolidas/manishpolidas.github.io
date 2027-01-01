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
/* Living ink. Three things, and none of them is needed for the site to work:
   1. Home: real moving ink (WebGL) over the still picture of the pool. It moves for a moment, when a pointer stirs it or a file is dropped, then rests and nothing runs.
   2. Between pages: the drop that was pressed opens over the whole screen and thins out over the next page (Motion, from _src/looks/move.js).
   3. In a tool: when a result appears, a drop falls beside it and splits.
   Everything it adds is aria-hidden and goes away when another look is chosen. */
(() => {
  "use strict";
  const d = document, H = d.documentElement, W = window, on = () => H.dataset.skin === "ink", q = (s, r = d) => r.querySelector(s), calm = matchMedia("(prefers-reduced-motion:reduce)");
  const src = d.currentScript ? d.currentScript.src : "", SEEN = "pb-ink-seen";
  const mem = (k, v) => { try { if (v === undefined) return sessionStorage[k]; if (v === null) sessionStorage.removeItem(k); else sessionStorage[k] = v; } catch {} };
  const cs = (e, k) => getComputedStyle(e).getPropertyValue(k).trim(), deco = (c) => { const e = d.createElement("i"); e.className = c; e.setAttribute("aria-hidden", "true"); return e; };
  const isHome = () => !!d.body && d.body.classList.contains("home");

  /* ---------- 1. the pool ---------- */
  const FS = `precision highp float;uniform vec2 uRes,uOff;uniform float uPx,uT,uBoxR,uWob,uChurn,uHoleR,uRim,uFine,uMin;uniform vec4 uBox,uHole,uRip,uMap;uniform vec3 uP;float rbox(vec2 p,vec2 h,float r){r=min(r,min(h.x,h.y));vec2 q=abs(p)-h+r;return min(max(q.x,q.y),0.)+length(max(q,0.))-r;}vec2 folds(vec2 p){if(uChurn>.001){vec2 v=p-uRip.xy;float l=length(v),an=uChurn*4.6*exp(-l*l/52000.);float s=sin(an),c=cos(an);p=uRip.xy+mat2(c,-s,s,c)*v;}vec2 q=(p-uMap.xy)*uMap.zw/235.;float t=uT*.16;q+=.62*sin(q.yx*1.05+vec2(t+.4,-t*.8+2.1));q+=.42*sin(q.yx*1.9+vec2(-t*1.1+1.7,t*.9+4.));q+=.17*sin(q.yx*3.7+vec2(t*1.3,1.-t));float s=sin(q.x*1.75+q.y*1.05);float h=s*.62+.38*sin(q.y*2.1-q.x*.6+s*1.2);return vec2(h,q.x*.34+q.y*.30+s*.16);}float rest(vec2 p){vec2 m=(p-uMap.xy)*uMap.zw;float lob=sin(m.x/118.+uT*.21)*sin(m.y/96.-uT*.17)+.5*sin(m.x/53.-m.y/71.+uT*.3);vec2 pv=p-uP.xy;float pg=exp(-dot(pv,pv)/8100.);float d=rbox(p-uBox.xy,uBox.zw,uBoxR)+uWob*lob-pg*uP.z*20.;float hs=rbox(p-uHole.xy,uHole.zw,uHoleR)+uWob*.16*lob-pg*uP.z*7.;float g=hs-uMin+uWob*.3*lob,k=max(60.*uFine-abs(d-g),0.)/(60.*uFine);d=min(d,g)-k*k*15.*uFine;float h=max(uRim-abs(d+hs),0.)/uRim;return max(d,-hs)+h*h*uRim*.25;}float high(vec2 p){float d=rest(p),t=clamp(-d/(58.*uFine),0.,1.),dm=sqrt(max(0.,1.-(1.-t)*(1.-t)));vec2 v=p-uP.xy;float x=uP.z*30.*exp(-dot(v,v)/11000.);if(uRip.w>.01){float r=length(p-uRip.xy),a=uRip.z;x+=uRip.w*15.*sin(r*.075-a*13.)*exp(-a*2.3)*exp(-r*.004)*smoothstep(a*420.+40.,a*420.-60.,r);}return dm*36.*uFine+folds(p).x*84.*uFine*smoothstep(0.,110.*uFine,-d)+x*smoothstep(0.,40.,-d);}vec3 pig(float c){c=fract(c)*6.;float f=smoothstep(.40,.60,fract(c));int i=int(floor(c));vec3 a=vec3(.90,.17,.09),b=vec3(1.,.47,.08),y=vec3(1.,.79,.26),r=vec3(.80,.055,.27),k=vec3(1.,.55,.62),g=vec3(.93,.25,.20);if(i==0)return mix(a,b,f);if(i==1)return mix(b,y,f);if(i==2)return mix(y,k,f);if(i==3)return mix(k,r,f);if(i==4)return mix(r,g,f);return mix(g,a,f);}float win(vec2 r,vec2 c,vec2 h,float s){vec2 q=abs(r-c)-h;return smoothstep(s,-s,q.x)*smoothstep(s,-s,q.y);}vec3 light(vec3 alb,vec3 n){float df=dot(n,normalize(vec3(-.42,-.62,.66)));vec3 c=mix(alb*alb*.62+alb*.06,alb*1.07,smoothstep(-.15,.86,df));c+=alb*.16*smoothstep(.75,1.,df);vec3 R=2.*n.z*n-vec3(0.,0.,1.);float w=win(R.xy,vec2(-.52,-.66),vec2(.20,.14),.05)*(.62+.38*smoothstep(-.35,-.8,R.y));w+=.5*win(R.xy,vec2(-.10,-.88),vec2(.12,.05),.05);c=mix(c,vec3(1.,.975,.96),clamp(w*.86,0.,1.));c+=vec3(1.,.82,.80)*win(R.xy,vec2(.52,.74),vec2(.34,.07),.12)*.20;return mix(c,mix(alb,vec3(1.,.86,.84),.55),pow(1.-clamp(n.z,0.,1.),2.6)*.42);}void main(){vec2 p=vec2(gl_FragCoord.x,uRes.y-gl_FragCoord.y)*uPx;float aa=uPx*.75,d=rest(p),a=smoothstep(aa,-aa,d),sh=0.;vec3 col=vec3(0.);if(a>.001){const float e=1.4;float y=folds(p).y,h0=high(p),hx=high(p+vec2(e,0.)),hy=high(p+vec2(0.,e));col=clamp(light(pig(y),normalize(vec3(-(hx-h0)/e,-(hy-h0)/e,1.))),0.,1.)*a;}if(a<.999){float s=rest(p-vec2(7.,17.)*(.4+.6*uFine));sh=(.30*smoothstep(22.,-16.,s)+.10*smoothstep(64.,-10.,s))*(1.-a)*smoothstep(0.,34.,min(p.y,uRes.y*uPx-p.y));}gl_FragColor=vec4(col+vec3(.36,.03,.13)*sh,a+sh);}`;
  let P = null, wanted = 0;
  function pool() {
    const desk = q("#desk"), pile = desk && q(".pile", desk), paper = q("#paper"); if (!pile || !paper || P) return;
    if (navigator.connection?.saveData || navigator.deviceMemory <= 1) return;
    const cv = d.createElement("canvas"); cv.className = "ink-cv"; cv.setAttribute("aria-hidden", "true");
    let gl; try { gl = cv.getContext("webgl", { alpha: true, premultipliedAlpha: true, antialias: false, depth: false, failIfMajorPerformanceCaveat: !navigator.webdriver }); } catch {} if (!gl) return;
    const U = {}, pr = gl.createProgram(), me = P = {}; let raf = 0, until = 0, last = 0, T = 3, seen = true, live = false, dead = false, res = Math.min(devicePixelRatio || 1, 1.5), n = 0, sum = 0, box = null, hole = 1, churn = 0, churnTo = 0;
    const ptr = { x: -999, y: -999, tx: -999, ty: -999, v: 0 }, rip = { x: 0, y: 0, t: -9e3, a: 0 };
    for (const [t, s] of [[gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}"], [gl.FRAGMENT_SHADER, FS]]) { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); gl.attachShader(pr, o); }
    gl.linkProgram(pr); const par = gl.getExtension("KHR_parallel_shader_compile"), t0 = performance.now();
    const wait = () => { if (dead) return; if (par && !gl.getProgramParameter(pr, par.COMPLETION_STATUS_KHR) && performance.now() - t0 < 6000) return setTimeout(wait, 60); ready(); };
    const size = () => { // where the pool lies: the same place and shape as the still picture
      const a = desk.getBoundingClientRect(), b = pile.getBoundingClientRect(), s = getComputedStyle(pile, ":before"), w = parseFloat(s.width), h = parseFloat(s.height); if (!(w > 0)) return false;
      const vw = H.clientWidth, x = b.left + parseFloat(s.left), y = b.top + parseFloat(s.top), top = Math.max(-a.top - scrollY, y - a.top), l = Math.max(0, x), r = Math.min(vw, x + w);
      box = { l, t: a.top + top, w: r - l, h: y + h - a.top - top, x: x - l, y: y - a.top - top, pw: w, ph: h };
      cv.style.cssText = `left:${l - a.left}px;top:${top}px;width:${box.w}px;height:${box.h}px`;
      const most = vw < 820 ? 42e4 : 95e4, k = Math.min(res, Math.sqrt(most / (box.w * box.h))); box.k = k; const cw = Math.round(box.w * k), ch = Math.round(box.h * k); if (cv.width !== cw || cv.height !== ch) { cv.width = cw; cv.height = ch; } return true;
    };
    const draw = (now) => {
      if (!box && !size()) return; const c = cv.getBoundingClientRect(), p = paper.getBoundingClientRect(), x = box.x, y = box.y, w = box.pw, h = box.ph, fine = Math.min(1, w / 760), u = (k, ...v) => gl["uniform" + v.length + "f"](U[k] ||= gl.getUniformLocation(pr, k), ...v);
      gl.viewport(0, 0, cv.width, cv.height); u("uRes", cv.width, cv.height); u("uPx", box.w / cv.width); u("uT", T); u("uMap", x, y, 960 / w, 800 / h); u("uFine", fine);
      u("uBox", x + w * .484, y + h * .481, w * .39, h * .375); u("uBoxR", Math.min(w, h) * .25); u("uWob", 17 * Math.min(1, h / 560)); u("uRim", fine > .8 ? 40 : 18); u("uMin", fine > .8 ? 46 : 24);
      const over = hole - 1; u("uHole", p.left + p.width / 2 - c.left, p.top + p.height / 2 - c.top, p.width / 2 * hole + 2, p.height / 2 * (1 + over * 1.6) + 2); u("uHoleR", parseFloat(getComputedStyle(paper).borderTopLeftRadius) || 80);
      u("uChurn", churn); u("uP", ptr.x - c.left, ptr.y - c.top, ptr.v); u("uRip", rip.x - c.left, rip.y - c.top, (now - rip.t) / 1000, now - rip.t < 2600 ? rip.a : 0);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    };
    const frame = (now) => {
      raf = 0; if (dead || !seen || d.hidden) return; const dt = Math.min(.05, Math.max(0, (now - last) / 1000)), e = (k) => 1 - Math.exp(-dt * k); last = now;
      const over = paper.matches(".over,.held .paper:hover"); hole += ((over ? 1.055 : 1) - hole) * e(9); churn += (churnTo - churn) * e(5);
      T += dt * (Math.min(1, Math.max(0, (until - now) / 900)) + churn); ptr.x += (ptr.tx - ptr.x) * e(9); ptr.y += (ptr.ty - ptr.y) * e(9); ptr.v *= Math.exp(-dt * 1.9); draw(now);
      if (dt > 0 && dt < .05) { sum += dt; if (++n === 14) { const m = sum / n; n = sum = 0; if (m > .03) { if (res <= .5) return still(); res *= .75; box = null; } } } else if (dt >= .05 && ++n > 24 && !navigator.webdriver) return still();
      if (now < until || over) raf = requestAnimationFrame(frame); else { churnTo = 0; if (churn > .01 || ptr.v > .02) raf = requestAnimationFrame(frame); }
    };
    const stir = (ms) => { if (dead || !live) return; const now = performance.now(); until = Math.max(until, now + ms); if (!raf && !calm.matches && seen && !d.hidden) { last = now; raf = requestAnimationFrame(frame); } };
    const once = () => { if (live && !dead && seen) { box = null; draw(performance.now()); } };
    const ready = () => {
      if (dead) return; if (!gl.getProgramParameter(pr, gl.LINK_STATUS) || gl.isContextLost()) return still(); gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); const l = gl.getAttribLocation(pr, "a"); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      desk.append(cv); if (!size()) return still(); draw(performance.now()); live = true; H.classList.add("ink-live"); stir(2600);
    };
    const near = (e) => { if (!box) return false; const c = cv.getBoundingClientRect(); return e.clientX > c.left - 30 && e.clientY > c.top - 30 && e.clientX < c.right + 30 && e.clientY < c.bottom + 30; };
    const ring = (x, y, a) => { rip.x = x; rip.y = y; rip.a = a; rip.t = performance.now(); stir(1700); };
    const ac = new AbortController(), o = { passive: true, signal: ac.signal };
    W.addEventListener("pointermove", (e) => { if (e.pointerType === "touch" || !near(e)) return; const m = Math.hypot(e.clientX - ptr.tx, e.clientY - ptr.ty); if (ptr.tx < -900 || m > 400) { ptr.x = e.clientX; ptr.y = e.clientY; } ptr.tx = e.clientX; ptr.ty = e.clientY; ptr.v = Math.min(1, ptr.v + Math.min(m, 60) * .012); stir(1100); }, o);
    W.addEventListener("pointerdown", (e) => { if (near(e)) ring(e.clientX, e.clientY, .9); }, o);
    W.addEventListener("dragover", (e) => { if (near(e)) { ptr.tx = e.clientX; ptr.ty = e.clientY; } stir(900); }, o);
    W.addEventListener("drop", (e) => { ring(e.clientX, e.clientY, 1.5); churnTo = .8; stir(1500); setTimeout(() => (churnTo = 0), 420); }, { ...o, capture: true });
    W.addEventListener("resize", once, o); d.addEventListener("visibilitychange", () => d.hidden || once(), o); cv.addEventListener("webglcontextlost", (e) => { e.preventDefault(); still(); }, { signal: ac.signal });
    const ro = new ResizeObserver(once), io = new IntersectionObserver((l) => { seen = l[l.length - 1].isIntersecting; if (seen) once(); }); ro.observe(paper); ro.observe(desk); io.observe(pile);
    const still = me.off = () => { if (dead) return; dead = true; cancelAnimationFrame(raf); ac.abort(); ro.disconnect(); io.disconnect(); H.classList.remove("ink-live"); cv.remove(); gl.getExtension("WEBGL_lose_context")?.loseContext(); };
    wait();
  }

  /* ---------- 2. from page to page, and every click ---------- */
  const tone = (e) => (e && cs(e, "--ink-c")) || "";
  window.pbMotion("ink", "pb-ink", {
    time: 680, take: (a) => ({ c: tone(a) || tone(d.body) || "#E23A1E" }),
    tap: (bit) => {
      const c = tone(d.body) || "#E23A1E", C = [c, "#FF8A1E", "#C9124F", "#FFC93C", c, "#FF8FA8"]; bit(`left:-24px;top:-24px;width:48px;height:48px;border-radius:50%;box-shadow:inset 0 0 0 4px ${c}`, [{ transform: "scale(.15)", opacity: .9 }, { transform: "scale(1.25)", opacity: 0 }], { duration: 480 });
      for (let i = 0; i < 6; i++) { const a = (i * 60 - 80) * Math.PI / 180, v = 24 + (i * 7 % 3) * 7, s = 8 + (i * 5 % 3) * 4; bit(`left:${-s / 2}px;top:${-s / 2}px;width:${s}px;height:${s}px;border-radius:50% 50% 50% 46%;background:${C[i]}`, [{ transform: "scale(.3)" }, { transform: `translate(${Math.cos(a) * v}px,${Math.sin(a) * v}px) scale(1.1)`, offset: .45, easing: "ease-in" }, { transform: `translate(${Math.cos(a) * v * 1.3}px,${Math.sin(a) * v * 1.1 + 16}px) scale(0)` }], { duration: 520 }); }
    },
    go: (m, { W: w, H: hh, film, run, old, neu, OUT }) => { // the drop opens until it is the whole screen, and then it thins out over the new page
      const R = 400, far = Math.hypot(Math.max(m.x, w - m.x), Math.max(m.y, hh - m.y)), S1 = far / R * 1.16, s0 = Math.max(.03, (m.r ? m.r.h / 2 : 20) / R), t = { duration: 620 }, shape = "47% 53% 51% 49%/52% 47% 53% 48%", at1 = `translate(${(m.x - R).toFixed(1)}px,${(m.y - R).toFixed(1)}px) `;
      const A = film(`width:${2 * R}px;height:${2 * R}px;border-radius:${shape};background:color-mix(in srgb,${m.c} 55%,#fff)`), B = film(`width:${2 * R}px;height:${2 * R}px;border-radius:${shape};background:${m.c}`), E = "cubic-bezier(.5,.05,.25,1)";
      return () => {
        run(`new(${A})`, [{ transform: at1 + `rotate(0deg) scale(${s0})`, opacity: 1, easing: E }, { transform: at1 + `rotate(30deg) scale(${S1})`, opacity: 1, offset: .36 }, { transform: at1 + `rotate(34deg) scale(${S1})`, opacity: 0, offset: .4 }, { transform: at1 + `rotate(34deg) scale(${S1})`, opacity: 0 }], t);
        run(`new(${B})`, [{ transform: at1 + `rotate(0deg) scale(${s0})`, opacity: 1, offset: 0 }, { transform: at1 + `rotate(0deg) scale(${s0})`, opacity: 1, offset: .07, easing: E }, { transform: at1 + `rotate(-26deg) scale(${S1})`, opacity: 1, offset: .42, easing: "cubic-bezier(.2,.3,.5,1)" }, { transform: at1 + `rotate(-34deg) scale(${S1 * 1.08})`, opacity: 0 }], t);
        old([{ opacity: 1 }, { opacity: 1, offset: .42 }, { opacity: 0, offset: .421 }, { opacity: 0 }], t); neu([{ opacity: 0, transform: "translateY(34px)" }, { opacity: 0, transform: "translateY(34px)", offset: .419 }, { opacity: 1, transform: "translateY(34px)", offset: .42, easing: OUT }, { opacity: 1, transform: "none" }], t);
      };
    },
  });

  /* ---------- 3. a result ---------- */
  let mo = null, shown = null, due = 0;
  const splash = (out) => {
    const r = (q(".verdict", out) || out).getBoundingClientRect(); if (r.top > innerHeight * 2 || r.bottom < 0 || !W.Element.prototype.animate) return; const rtl = getComputedStyle(out).direction === "rtl", small = innerWidth < 760, inn = small ? 62 : 104, D = small ? .7 : 1, lay = deco("ink-spl"), x = rtl ? r.left + inn : r.right - inn, y = 220; // beside the big drop of the result; it stays there when the page scrolls to it
    lay.style.top = r.top + scrollY + (small ? 20 : 70) - y + "px";
    d.body.append(lay); const one = (s, px, py) => { const b = deco("ink-dr"); b.style.cssText = `width:${s}px;height:${s}px;left:${px - s / 2}px;top:${py - s / 2}px`; lay.append(b); return b; };
    one(46 * D, x, y - 20).animate([{ transform: "translateY(-150px) scale(.7,1.25)", opacity: 1 }, { transform: "none", opacity: 1, offset: .55, easing: "ease-in" }, { transform: "translateY(12px) scale(1.5,.35)", opacity: 1, offset: .8 }, { transform: "translateY(14px) scale(1.7,0)", opacity: 1 }], { duration: 330, easing: "cubic-bezier(.5,0,.9,.6)", fill: "both" });
    for (let i = 0; i < 7; i++) { const a = -Math.PI * (.14 + .72 * i / 6), v = (54 + (i * 37 % 5) * 15) * D, s = (10 + (i * 53 % 4) * 5) * D, mx = Math.cos(a) * v, my = Math.sin(a) * v; one(s, x, y).animate([{ transform: "scale(0)", opacity: 1 }, { transform: `translate(${mx}px,${my}px) scale(1)`, opacity: 1, offset: .5, easing: "cubic-bezier(.5,0,.9,.6)" }, { transform: `translate(${mx * 1.6}px,${my * .2 + 26}px) scale(0)`, opacity: 1 }], { duration: 400, delay: 230, easing: "cubic-bezier(.1,.7,.5,1)", fill: "both" }); }
    setTimeout(() => lay.remove(), 700);
  };
  const look = () => { due = 0; const t = q("#tool"); if (!t) return; let o = null; for (const e of t.querySelectorAll(".out:not([hidden],.late)")) if (e.offsetHeight > 20 && q(".btn.main,a[download],.verdict", e)) { o = e; break; } if (o && o !== shown && !calm.matches && !d.hidden) splash(o); shown = o; };
  const watch = () => { const t = q("#tool"); if (!t || mo) return; mo = new MutationObserver(() => { due ||= requestAnimationFrame(look); }); mo.observe(t, { subtree: true, childList: true, attributes: true, attributeFilter: ["hidden", "class"] }); };

  /* ---------- on and off ---------- */
  const start = () => { if (!on()) return; watch(); if (isHome() && !P && !wanted) wanted = setTimeout(() => { wanted = 0; if (on()) (W.requestIdleCallback || setTimeout)(() => on() && pool(), { timeout: 900 }); }, H.classList.contains("ink-first") ? 1350 : 500); };
  const stop = () => { clearTimeout(wanted); wanted = 0; P?.off(); P = null; mo?.disconnect(); mo = null; H.classList.remove("ink-first"); for (const e of d.querySelectorAll(".ink-spl")) e.remove(); };
  W.addEventListener("pb-skin", () => (on() ? start() : stop()));
  W.addEventListener("pageshow", (e) => { if (e.persisted && on()) start(); });
  if (on() && d.readyState === "loading" && !calm.matches && !mem(SEEN)) { H.classList.add("ink-first"); setTimeout(() => H.classList.remove("ink-first"), 2000); } // the pool pours in once in a visit
  mem(SEEN, "1"); if (d.readyState === "loading") d.addEventListener("DOMContentLoaded", start); else start();
})();
