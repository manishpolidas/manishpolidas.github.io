// Header, search, favourites, recent tools, offline copy.
(() => {
  const d = document, h = d.documentElement, $ = (s) => d.querySelector(s), base = h.dataset.base;
  const get = (k) => { try { return JSON.parse(localStorage[k] || "[]"); } catch { return []; } }, set = (k, v) => { try { localStorage[k] = JSON.stringify(v); } catch {} };
  const th = $("#theme"), dark = () => (h.dataset.theme || (matchMedia("(prefers-color-scheme:dark)").matches ? "dark" : "light")) === "dark";
  const sun = () => { for (const b of [th, ...d.querySelectorAll("[data-moon]")]) b.setAttribute("aria-pressed", dark()); };
  h.dataset.theme ||= dark() ? "dark" : "light"; sun();
  /* Themes (lib/themes.css): the desk by day and by night, and six more. data-theme stays "light" or "dark" for everything that asks for it, data-skin names the look. */
  const SK = ["lilac", "midnight", "sky", "writer", "stamps", "simple", "kite", "ink", "works", "acting", "table"], MOVES = SK.slice(6), OWN = ["stamps", "simple", ...MOVES], FACE = { kite: "#FCFCFD", "kite-dark": "#1F1A24", ink: "#FFF6F4", "ink-dark": "#1E0A1E", works: "#B9EADB", "works-dark": "#0D322D", acting: "#FFFFFF", "acting-dark": "#141112", table: "#FFFFFF", "table-dark": "#10141C", stamps: "#FFFFFF", "stamps-dark": "#122C3A", simple: "#FFFFFF", "simple-dark": "#121614", desk: "#2546E8", "desk-dark": "#0B1238", lilac: "#FFFFFF", midnight: "#1B2639", sky: "#FFFFFF", writer: "#FFFFFF" }, store = (k, v) => { try { v ? (localStorage[k] = v) : localStorage.removeItem(k); } catch {} }, look0 = (i = 0) => { try { return localStorage["pb-skin"]?.split(" ")[i]; } catch {} }; // "midnight sky": Midnight now, and Sky by day
  const skinAt = () => h.dataset.skin || (dark() ? "desk-dark" : "desk"), told = () => { const k = skinAt(); for (const b of d.querySelectorAll("[data-skin-to]")) b.setAttribute("aria-pressed", b.dataset.skinTo === k); $("meta[name=theme-color]")?.setAttribute("content", FACE[OWN.includes(k) && dark() ? k + "-dark" : k]); sun(); dispatchEvent(new Event("pb-skin")); };
  let day = [look0(1), look0()].find((k) => SK.includes(k) && k !== "midnight") || "", night = look0(1) === "midnight";
  // The looks in OWN have a file of their own (lib/stamps.css and so on), those in MOVES a script too. It is fetched when it is chosen, and the head of every later page asks for it before anything is drawn. If it does not come, the look stays as it was.
  const kept0 = () => { try { return localStorage["pb-theme"] === "dark"; } catch {} }, dress = (k) => { const l = $("#" + k + "-css"), P = (dress.p ||= {}); return l?.sheet ? Promise.resolve() : (P[k] ||= new Promise((ok, no) => { l?.remove(); const n = d.createElement("link"); n.id = k + "-css"; n.rel = "stylesheet"; n.href = src0.replace("app.js", `lib/${k}.css`); n.onload = () => { P[k] = null; if (h.dataset.size) window.pbSize?.(+h.dataset.size); ok(); if (MOVES.includes(k) && !$("#" + k + "-js")) { const s = d.createElement("script"); s.id = k + "-js"; s.src = src0.replace("app.js", `lib/${k}.js`); s.onerror = () => s.remove(); d.head.append(s); } }; n.onerror = () => { P[k] = null; n.remove(); no(); }; d.head.append(n); })); };
  let picked = 0; const src0 = d.currentScript.src; window.pbDress = dress;
  /** k: the look. keep: remember it. night0: Stamp sheet or Simple by night. */
  const skin = (k, keep = true, night0 = false) => {
    const turn = ++picked; if (OWN.includes(k) && !$("#" + k + "-css")?.sheet) return dress(k).then(() => turn === picked && skin(k, keep, night0), () => { if (turn !== picked) return; if (keep) tell("The theme did not load. Check your connection and try again."); else skin(night0 ? "desk-dark" : "desk", false); });
    const own = SK.includes(k), was = h.dataset.skin; if (own) h.dataset.skin = k; else delete h.dataset.skin; h.dataset.theme = k === "midnight" || k === "desk-dark" || (OWN.includes(k) && night0) ? "dark" : "light"; if (was !== h.dataset.skin && (was === "simple" || k === "simple")) load().then(() => pbSize(sizeAt()), () => {}); // Simple has no small words (size.js)
    if (keep) { store("pb-skin", own ? k + (k === "midnight" && day ? " " + day : night ? " midnight" : "") : night && k === "desk" ? "desk midnight" : ""); store("pb-theme", h.dataset.theme); } told(); dispatchEvent(new Event("resize"));
  };
  told(); window.pbTold = told; window.pbSkin = () => { const k = look0(); if (SK.includes(k)) skin(k, false, kept0()); else told(); };
  // The moon: the desk, Stamp sheet and Simple go to their own night. A light theme goes to Midnight, and back to where it came from.
  th.onclick = () => { const k = h.dataset.skin; if (OWN.includes(k)) skin(k, true, !dark()); else if (!k) skin(dark() ? "desk" : night ? "midnight" : "desk-dark"); else if (k === "midnight") { night = !day; skin(day || "desk"); } else { day = k; skin("midnight"); } };
  d.addEventListener("click", (e) => { const b = e.target.closest("[data-skin-to]"), o = !b && e.target.closest("[data-themes]"); if (e.target.closest("[data-moon]")) return th.onclick();
    if (b) { const y = b.getBoundingClientRect().top, k = b.dataset.skinTo; if (h.dataset.look === "more" && k === "simple") return; (strong() ? look(false).then(() => store("pb-look", "normal")) : Promise.resolve()).then(() => { night = false; if (k !== "midnight") day = SK.includes(k) ? k : ""; else if (!h.dataset.skin) day = ""; if (!OWN.includes(k) || h.dataset.skin !== k) skin(k);  const box = b.closest(".mp"); if (box) box.scrollTop += b.getBoundingClientRect().top - y; }); }
    if (o) { e.stopPropagation(); const m = $(".menu"); scrollTo({ top: 0, behavior: "instant" }); m.open = true; if (looksBox) looksBox.open = true; $("#themes").scrollIntoView({ block: "nearest" }); $(`[data-skin-to="${skinAt()}"]`).focus(); } }, true);
  addEventListener("storage", (e) => { if (e.key === "pb-skin" || e.key === "pb-theme") { const k = look0(); let t; try { t = localStorage["pb-theme"]; } catch {} if (!strong()) skin(SK.includes(k) ? k : t === "dark" ? "desk-dark" : "desk", false, t === "dark"); } });
  /* Larger text (size.js, size.css). What was touched, or read, stays where it was on the screen. */
  const SZ = ["Normal", "Large", "Very large"], sizeAt = () => +h.dataset.size || 0, src = d.currentScript.src, kept = () => { try { return localStorage["pb-size"]; } catch {} };
  const names = () => { const i = sizeAt(), n = (i + 1) % 3; for (const b of d.querySelectorAll("[data-aa]")) if (b.dataset.aa) b.setAttribute("aria-pressed", +b.dataset.aa === i); else if (b.classList.contains("sq")) b.setAttribute("aria-label", `Text size: ${SZ[i].toLowerCase()}. Change to ${SZ[n].toLowerCase()}`); else b.textContent = n ? "Larger text" : "Normal text"; };
  const js = (f) => (js[f] ||= new Promise((ok, no) => { const s = d.createElement("script"); s.src = src.replace("app.js", f); s.onload = ok; s.onerror = () => { js[f] = null; s.remove(); no(); }; d.head.append(s); }));
  const load = () => (load.p = window.pbSize ? Promise.resolve() : js("size.js"));
  const tell = (m) => { let t = $("#toast"); if (!t) { t = d.createElement("div"); t.id = "toast"; t.setAttribute("role", "status"); d.body.append(t); } setTimeout(() => { t.textContent = m; t.classList.add("on"); clearTimeout(tell.t); tell.t = setTimeout(() => t.textContent === m && t.classList.remove("on"), 3000); }, 30); };
  const size = (i, by) => load().then(() => {
    const seen = by || d.elementsFromPoint(innerWidth / 2, innerHeight * 0.3).find((n) => !n.closest(".aa-ask")), y = seen?.getBoundingClientRect().top;
    pbSize(i); names(); if (seen?.isConnected) scrollBy({ top: seen.getBoundingClientRect().top - y, behavior: "instant" }); dispatchEvent(new Event("resize"));
  }, () => { load.p = null; tell("The text size did not load. Check your connection and try again."); });
  const pickSize = (i, by) => { try { localStorage["pb-size"] = i; } catch {} return size(i, by).then(() => load.p && tell(SZ[i] + " text. Your PDF stays the same.")); };
  names(); d.addEventListener("click", (e) => { const b = e.target.closest("[data-aa]"); if (b) pickSize(b.dataset.aa ? +b.dataset.aa : (sizeAt() + 1) % 3, b); });
  const same = () => { const i = +kept() || 0; if (i !== sizeAt()) size(i); }; addEventListener("storage", (e) => e.key === "pb-size" && same()); addEventListener("pageshow", (e) => e.persisted && same());
  // Three zooms with two fingers on one visit: ask once, and never again.
  const vv = window.visualViewport; let near = false;
  vv?.addEventListener("resize", () => {
    if (vv.scale < 1.05) near = false; if (near || vv.scale < 1.15 || kept() != null || $(".aa-ask")) return; near = true;
    try { const n = (+sessionStorage["pb-zooms"] || 0) + 1; sessionStorage["pb-zooms"] = n; if (n < 3) return; localStorage["pb-size"] = 0; } catch { return; }
    const box = d.createElement("div"), b = (t, f) => { const x = d.createElement("button"); x.type = "button"; x.className = "btn"; x.textContent = t; x.onclick = () => { vv.removeEventListener("resize", put); vv.removeEventListener("scroll", put); box.remove(); f?.(); }; return x; };
    const put = () => { box.style.maxWidth = vv.width * vv.scale - 24 + "px"; box.style.transform = `translate(${vv.offsetLeft + 12 / vv.scale}px,${vv.offsetTop + vv.height - (box.offsetHeight + 80) / vv.scale}px) scale(${1 / vv.scale})`; };
    box.className = "aa-ask"; box.setAttribute("role", "status"); const say = d.createElement("span"); say.textContent = "Make all text larger?"; box.append(say, b("Yes", () => pickSize(1)), b("No")); d.body.append(box); put(); vv.addEventListener("resize", put); vv.addEventListener("scroll", put);
  });
  /* Stronger colours (strong.js, strong.css). The device may ask for them; what the person picks comes first. */
  const own = matchMedia("(forced-colors:active)"), more = matchMedia("(prefers-contrast:more)"), strong = () => !!h.dataset.look; // "strong", or "more" in the theme Simple
  const looks = () => { for (const b of d.querySelectorAll("[data-look-to]")) if (b.dataset.lookTo) b.setAttribute("aria-pressed", (b.dataset.lookTo === "strong") === strong()); else b.textContent = strong() ? "Normal colours" : "Stronger colours"; };
  const look = (on, by) => (on && !window.pbLook ? js("strong.js") : Promise.resolve()).then(() => { const y = by?.getBoundingClientRect().top; window.pbLook?.(on); looks(); if (by) scrollBy({ top: by.getBoundingClientRect().top - y, behavior: "instant" }); });
  looks(); d.addEventListener("click", (e) => { const b = e.target.closest("[data-look-to]"); if (!b) return; const on = b.dataset.lookTo ? b.dataset.lookTo === "strong" : !strong(); look(on, b).then(() => { try { localStorage["pb-look"] = on ? "strong" : "normal"; } catch {} tell((on ? "Stronger" : "Normal") + " colours. Your PDF stays the same."); }, () => tell("The colours did not load. Check your connection and try again.")); });
  const sameLook = () => { let k; try { k = localStorage["pb-look"]; } catch {} const on = !own.matches && (k ? k === "strong" : more.matches); if (on !== strong()) look(on).catch(() => {}); };
  addEventListener("storage", (e) => (e.key === "pb-look" || e.key === null) && sameLook()); addEventListener("pageshow", (e) => e.persisted && sameLook()); for (const q of [own, more]) q.addEventListener("change", sameLook);
  // The keyboard made the window short: the field someone types in must not end up under the bar at the bottom.
  let tall = innerHeight; addEventListener("resize", () => { const a = d.activeElement, less = innerHeight < tall - 100; tall = innerHeight; if (less && a?.matches("input,textarea") && a.getBoundingClientRect().bottom > tall - 100) a.scrollIntoView({ block: "center" }); });
  const menu = $(".menu"), looksBox = $(".mnu-look"); // how the page looks: folded on a phone, open where there is room
  menu.addEventListener("toggle", () => { if (menu.open && looksBox && matchMedia("(min-width:761px)").matches) looksBox.open = true; });
  d.addEventListener("click", (e) => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  d.addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.open) { menu.open = false; menu.firstElementChild.focus(); } });
  const q = $("#q"), all = () => (all.p ||= fetch(base + "tools.json").then((r) => r.json()).catch((e) => { all.p = null; throw e; }));
  const row = (t, v = "") => { const a = d.createElement("a"), easy = t.id === "view-pdf" && /dyslex|eas(y|ier)|spacing|cream|tint|ruler|adhd|aasan|आसान/i.test(v); a.href = base + t.id + "/" + (t.id === "create-pdf" && v ? "#find=" + encodeURIComponent(v.trim()) : easy ? "#easy" : ""); a.dataset.t = t.of || t.id; a.dataset.n = easy ? "Easier to read" : t.name; const b = d.createElement("b"), s = d.createElement("span"); b.textContent = a.dataset.n; s.textContent = easy ? "Read a PDF with more space, a calm background and one line at a time." : t.desc; a.append(b, s); return a; };
  /** Favourites first, then what was used last: [tool, is it a favourite]. */
  const yours = (not) => all().then((ts) => { const f = get("pb-fav"), r = get("pb-rec").filter((x) => !f.includes(x)); return [...f, ...r].filter((x) => x !== not).slice(0, 8).map((i) => [ts.find((t) => t.id === i), f.includes(i)]).filter((x) => x[0]); });
  /** The search, on the start page and in the small window (quick.js). What fits is worked out in lib/search.js, which comes with the first letter. jobs.json: the pages for one size or one kind of file. idle(): what to show while nothing is typed. */
  const finder = () => (finder.p ||= Promise.all([import(base + "assets/lib/search.js"), all(), fetch(base + "jobs.json").then((r) => (r.ok ? r.json() : [])).catch(() => [])]).catch((e) => { finder.p = null; throw e; }));
  const seek = (q, res, say, idle) => {
    let at = -1, sure = true;
    const find = async () => {
      const raw = q.value.trim(); if (!raw) { at = -1; if (idle) idle(); else res.hidden = true; return; }
      let F; try { F = await finder(); } catch { const li = d.createElement("li"), p = d.createElement("p"); p.textContent = say.textContent = "The list of tools did not load. Check your internet and type again" + (idle ? "." : ", or open a group below."); li.append(p); res.replaceChildren(li); res.hidden = false; return; } if (raw !== q.value.trim()) return;
      const [m, ts, jobs] = F, r = m.search(ts, raw, jobs), line = (n) => { const li = d.createElement("li"); li.append(n); return li; }, head = (t) => { const p = d.createElement("p"); p.className = "small"; p.textContent = t; return line(p); }, rows = r.hits.map((x) => line(row(x.t, q.value))), n = rows.length;
      // It never ends empty: what is close comes first, then the tools used most, and it says so.
      const none = `Nothing fits “${raw.length > 40 ? raw.slice(0, 40) + "…" : raw}”. These are used most:`; sure = r.sure; if (r.sure === null) rows.unshift(head(none)); else if (!r.sure) { if (n > r.near) rows.splice(r.near, 0, head("Used most")); rows.unshift(head("Closest to what you typed")); }
      const here = m.page(raw); if (here) { if (!r.sure) rows.length = 0; const x = row(here); x.href = base + here.id; delete x.dataset.t; rows.unshift(line(x)); }
      res.replaceChildren(...rows); res.scrollTop = 0; res.hidden = false; at = -1; say.textContent = here ? rows.length + (rows.length === 1 ? " answer found" : " answers found") : r.sure === null ? none.replace(":", ".") : r.sure ? n + (n === 1 ? " tool found" : " tools found") : `No tool fits all of it. ${r.near === 1 ? "1 is" : r.near + " are"} close.`;
    };
    q.oninput = find; q.onfocus = () => q.value && find();
    q.form.onsubmit = (e) => { e.preventDefault(); const a = (at >= 0 || (q.value.trim() && sure !== null)) && res.querySelectorAll("a")[Math.max(0, at)]; if (a) a.click(); };
    q.onkeydown = (e) => { const as = [...res.querySelectorAll("a")]; if (e.key === "Escape") res.hidden = true; if (/^Arrow(Up|Down)$/.test(e.key) && as.length) { e.preventDefault(); at = (at + (e.key === "ArrowDown" ? 1 : -1) + as.length) % as.length; as.forEach((a, i) => a.classList.toggle("on", i === at)); as[at].scrollIntoView({ block: "nearest" }); say.textContent = as[at].firstChild.textContent; } };
  };
  if (q) {
    const res = $("#hres"); seek(q, res, $("#hsay")); d.addEventListener("click", (e) => { if (!e.target.closest(".find")) res.hidden = true; });
    const p = new URLSearchParams(location.search).get("q"); if (p) { q.value = p; q.oninput(); }
  }
  /* Ctrl+K, Cmd+K on a Mac, and "/" while nobody types: the search of the start page, on other pages a small window (quick.js). On the window, so that an editor with a use of its own for the key comes first. */
  const mac = /^(Mac|iP)/.test(navigator.platform); if (mac) for (const k of document.querySelectorAll(".find kbd,.links kbd")) k.textContent = "⌘ K";
  window.pbSeek = { seek, yours, row };
  if (window === top) addEventListener("keydown", (e) => {
    if (e.defaultPrevented || e.isComposing || e.altKey) return; const c = e.ctrlKey || e.metaKey, box = $("dialog[open]");
    if (c ? e.shiftKey || (mac ? e.ctrlKey : e.metaKey) || !(e.key.toLowerCase() === "k" || (e.code === "KeyK" && !/^[a-z]$/i.test(e.key))) : e.key !== "/" || e.target.isContentEditable || $("#zd-q") || e.target.closest?.("select,textarea,input:not([type=checkbox],[type=radio],[type=range],[type=file])")) return; // Ctrl+K deletes to the end of the line on a Mac. Open a ZIP has its own "/"
    if (box && !box.matches(".qk")) return; e.preventDefault(); if (e.repeat) return;
    if (!box && q?.getClientRects().length) { q.focus(); q.select(); } else quick();
  });
  /* The Search button on a phone, "Find a tool" in the menu and "All tools" in the header: the field with the cursor in it, here and at once. A phone shows its keyboard only when the field gets the cursor during the tap itself, so the window is fetched beforehand. */
  const quick = () => (window.pbQuick ? pbQuick() : js("quick.js").then(() => pbQuick(), () => tell("The search did not load. Check your connection and try again.")));
  d.addEventListener("click", (e) => { const a = e.target.closest("a[data-find]"); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey || e.button) return; if (h.dataset.skin === "simple" && a.matches(".links>a")) return; e.preventDefault(); menu.open = false; if (q) { $("#find").scrollIntoView(); q.focus({ preventScroll: true }); q.select(); } else quick(); });
  if (!q && window === top) { const early = () => window.pbQuick || js("quick.js").catch(() => {}); if (matchMedia("(pointer:coarse)").matches) addEventListener("load", () => setTimeout(early, 2500), { once: true }); d.addEventListener("pointerdown", (e) => e.target.closest("a[data-find]") && early()); }
  const mine = $("#mine");
  if (mine) yours().then((l) => { if (!l.length) return; mine.hidden = false; mine.querySelector(".hstart").replaceChildren(...l.map(([t, f]) => { const a = d.createElement("a"); a.href = base + t.id + "/"; a.dataset.t = t.id; a.dataset.n = t.name; a.textContent = (f ? "★ " : "") + t.name; return a; })); }).catch(() => {});
  const tool = $("#tool")?.dataset.tool, fav = $("#fav");
  if (tool) {
    set("pb-rec", [tool, ...get("pb-rec").filter((x) => x !== tool)].slice(0, 8));
    const show = () => { const on = get("pb-fav").includes(tool); fav.setAttribute("aria-pressed", on); fav.textContent = on ? "In favourites" : "Add to favourites"; };
    fav.onclick = () => { const f = get("pb-fav"); set("pb-fav", f.includes(tool) ? f.filter((x) => x !== tool) : [...f, tool]); show(); }; show();
  }
  if ("launchQueue" in window && !$("#desk") && matchMedia("(display-mode:standalone),(display-mode:window-controls-overlay),(display-mode:minimal-ui)").matches) import(base + "assets/lib/opened.js").then((m) => m.elsewhere()).catch((e) => console.warn(e?.message || e)); // a file opened from the computer while this page is open
  try { new RegExp("(?<=a)b"); } catch { window.pbUp = 1; $("#late")?.remove(); const o = $("#tool > p") || $("main").insertBefore(d.createElement("p"), $("main").firstChild); o.className = o.closest("#tool") ? "plate work" : "note"; o.setAttribute("role", "alert"); o.textContent = "This browser is too old for these tools. Update it, or use a newer phone or computer. An iPhone or iPad needs iOS 16.4 or later."; } // Safari before 16.4 cannot read the scripts at all, and the page would say "Loading" for ever
  if ("BroadcastChannel" in window) new BroadcastChannel("pdfbachat-clear").onmessage = (e) => import(base + "assets/lib/clean.js").then((m) => m.stop(e.data)); // "Clear this browser" in another tab
  if ($("#desk") && location.pathname.replace(/index\.html$/, "") !== base) { const d = document.createElement("div"), p = document.createElement("p"); d.className = "w"; d.append(p); p.className = "note"; p.style.borderColor = "var(--sun)"; p.setAttribute("role", "alert"); p.textContent = "No internet, and the page you asked for is not saved on this device. This is the start page. Tools you made ready before still open."; $("main").prepend(d); } // sw.js answers with the start page
  if ("serviceWorker" in navigator) {
    const sw = navigator.serviceWorker, v = new URL(src).searchParams.get("v"), tell = () => sw.controller?.postMessage({ v }); // which version this page is, so that it never gets parts of another one
    tell(); sw.addEventListener("controllerchange", tell);
    /* This page may be older than the site: it was open during a release, came from the store of the browser, or the internet was slow. sw.js knows the newest version that is whole. A line says so. Nothing loads by itself, and while there is work on the page the line stays away (.busy in site.css). */
    const no = +$("#ver")?.dataset.no; let seen = Date.now();
    const older = async () => { const w = (await sw.ready).active, c = new MessageChannel(); c.port1.onmessage = (e) => { c.port1.close(); if (e.data?.no > no && !$(".upd")) line(); }; w?.postMessage({ ask: 2 }, [c.port2]); };
    const line = () => { const n = d.createElement("div"), s = d.createElement("span"), b = (t, f) => { const x = d.createElement("button"); x.type = "button"; x.className = "btn"; x.textContent = t; x.onclick = f; return x; }; n.className = "upd"; n.setAttribute("role", "status"); d.body.append(n); s.textContent = "There is a newer version of this page. Save your work first, then load it again."; n.append(s, b("Load again", () => location.reload()), b("Not now", () => { n.hidden = true; })); };
    if (no && window === top) { older(); sw.addEventListener("controllerchange", older); addEventListener("pageshow", (e) => e.persisted && older()); d.addEventListener("visibilitychange", () => { if (!d.hidden && Date.now() - seen > 36e5) { seen = Date.now(); sw.getRegistration(base).then((r) => r?.update()).catch(() => {}); } }); }
    if (location.protocol === "https:") { const reg = () => setTimeout(() => sw.register(base + "sw.js", { scope: base }).catch((e) => console.warn(e?.message || e)), 1500); if (d.readyState === "complete") reg(); else addEventListener("load", reg, { once: true }); } // after the page has what it needs: on a slow line the copy for offline use held up the tool
  }
})();
