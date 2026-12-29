// Header, search, favourites, recent tools, offline copy.
(() => {
  const d = document, h = d.documentElement, $ = (s) => d.querySelector(s), base = h.dataset.base;
  const get = (k) => { try { return JSON.parse(localStorage[k] || "[]"); } catch { return []; } }, set = (k, v) => { try { localStorage[k] = JSON.stringify(v); } catch {} };
  const th = $("#theme"), dark = () => (h.dataset.theme || (matchMedia("(prefers-color-scheme:dark)").matches ? "dark" : "light")) === "dark";
  const sun = () => { th.setAttribute("aria-pressed", dark()); };
  h.dataset.theme ||= dark() ? "dark" : "light"; sun();
  th.onclick = () => { h.dataset.theme = dark() ? "light" : "dark"; try { localStorage["pb-theme"] = h.dataset.theme; } catch {} sun(); };
  const menu = $(".menu");
  d.addEventListener("click", (e) => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  d.addEventListener("keydown", (e) => { if (e.key === "Escape" && menu.open) { menu.open = false; menu.firstElementChild.focus(); } if (e.key === "/" && !/INPUT|TEXTAREA|SELECT/.test(d.activeElement.tagName) && !d.activeElement.isContentEditable && q) { e.preventDefault(); q.focus(); } });
  const q = $("#q"), all = () => (all.p ||= fetch(base + "tools.json").then((r) => r.json()));
  const row = (t) => { const a = d.createElement("a"); a.href = base + t.id + "/" + (t.id === "create-pdf" && q?.value ? "#find=" + encodeURIComponent(q.value.trim()) : t.id === "view-pdf" && /dyslex|eas(y|ier)|spacing|cream|tint|ruler|adhd|aasan|आसान/i.test(q?.value) ? "#easy" : ""); const b = d.createElement("b"), s = d.createElement("span"); b.textContent = t.name; s.textContent = t.desc; a.append(b, s); return a; };
  if (q) {
    const res = $("#hres"), say = $("#hsay"); let at = -1;
    const find = async () => {
      const w = q.value.toLowerCase().replace(/(\d)([a-z])/g, "$1 $2").trim().split(/\s+/).filter((x) => x && !/^(a|an|the|to|my|i|want|how|pdf|pdfs|from|in|of|do|me|please|under|below|upto|less|than|hai|h|ko|ka|ki|ke|se|mein|main|mujhe|mera|meri|karo|karna|karne|kare|karein|kaise|chahiye|को|का|की|के|से|में|है|करें|करो|करना|कैसे|मुझे|पीडीएफ)$/.test(x)), raw = q.value.trim();
      if (!raw) { res.hidden = true; return; }
      const ts = await all(), all_ = w.length ? w : [raw.toLowerCase()];
      // A word nobody uses may be a slip of the finger: then words one letter away count too.
      const near = (a, b) => { if (Math.abs(a.length - b.length) > 1) return 0; let i = 0; while (i < a.length && a[i] === b[i]) i++; let j = 0; while (j < Math.min(a.length, b.length) - i && a.at(-1 - j) === b.at(-1 - j)) j++; const p = a.length - i - j, q = b.length - i - j; return p + q === 1 ? 2 : p < 2 && q < 2 ? 1 : p === 2 && q === 2 && a[i] === b[i + 1] && a[i + 1] === b[i] ? 2 : 0; }; // a letter missing or swapped is likelier than a wrong one
      const look = (loose, use = all_) => ts.map((t, i) => { const n = t.name.toLowerCase(), k = (t.kw + " " + t.desc).toLowerCase(); let s = 0; for (const x of use) { const c = (" " + n).includes(" " + x) ? 5 : n.includes(x) ? 3 : (" " + k).includes(" " + x) ? 2 : k.includes(x) ? 1 : loose && x.length > 3 ? Math.max(...(n + " " + k).split(/[\s,.]+/).map((y) => near(x, y))) / 2 : 0; if (!c) return null; s += c; } if (n.startsWith(raw.toLowerCase())) s += 4; return { t, s: s - i / 1000 }; }).filter(Boolean).sort((a, b) => b.s - a.s).slice(0, 8);
      let hits = look(); if (!hits.length) hits = look(true); const bare = all_.filter((x) => !/^\d|^(kb|mb|cm|mm|px)$/.test(x)); if (!hits.length && bare.length && bare.length < all_.length) hits = look(false, bare);
      res.replaceChildren(...hits.map((x) => { const li = d.createElement("li"); li.append(row(x.t)); return li; }));
      if (!hits.length) { const p = d.createElement("p"); p.textContent = "No tool matches that. Try a shorter word, such as merge or Word."; const li = d.createElement("li"); li.append(p); res.append(li); }
      res.hidden = false; at = -1; say.textContent = hits.length + " tools found";
    };
    q.oninput = find; q.onfocus = () => q.value && find();
    q.form.onsubmit = (e) => { e.preventDefault(); const a = res.querySelectorAll("a")[Math.max(0, at)]; if (a) location.href = a.href; };
    q.onkeydown = (e) => { const as = [...res.querySelectorAll("a")]; if (e.key === "Escape") res.hidden = true; if (/^Arrow(Up|Down)$/.test(e.key) && as.length) { e.preventDefault(); at = (at + (e.key === "ArrowDown" ? 1 : -1) + as.length) % as.length; as.forEach((a, i) => a.classList.toggle("on", i === at)); as[at].scrollIntoView({ block: "nearest" }); say.textContent = as[at].firstChild.textContent; } };
    d.addEventListener("click", (e) => { if (!e.target.closest(".find")) res.hidden = true; });
    const p = new URLSearchParams(location.search).get("q"); if (p) { q.value = p; find(); }
  }
  const mine = $("#mine");
  if (mine) all().then((ts) => { const f = get("pb-fav"), r = get("pb-rec").filter((x) => !f.includes(x)), ids = [...f, ...r].slice(0, 8), hit = ids.map((i) => ts.find((t) => t.id === i)).filter(Boolean); if (!hit.length) return; mine.hidden = false; mine.querySelector(".hstart").replaceChildren(...hit.map((t) => { const a = d.createElement("a"); a.href = base + t.id + "/"; a.textContent = (f.includes(t.id) ? "★ " : "") + t.name; return a; })); });
  const tool = $("#tool")?.dataset.tool, fav = $("#fav");
  if (tool) {
    set("pb-rec", [tool, ...get("pb-rec").filter((x) => x !== tool)].slice(0, 8));
    const show = () => { const on = get("pb-fav").includes(tool); fav.setAttribute("aria-pressed", on); fav.textContent = on ? "In favourites" : "Add to favourites"; };
    fav.onclick = () => { const f = get("pb-fav"); set("pb-fav", f.includes(tool) ? f.filter((x) => x !== tool) : [...f, tool]); show(); }; show();
  }
  if ("BroadcastChannel" in window) new BroadcastChannel("pdfbachat-clear").onmessage = (e) => import(base + "assets/lib/clean.js").then((m) => m.stop(e.data)); // "Clear this browser" in another tab
  if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register(base + "sw.js", { scope: base });
})();
