/* TaxBachat: My list, and "where am I with this break?". Kept in this browser; a link carries the list to another device.

   TB.audit is the status layer: Applied, Not applicable or Interested for any break, kept in localStorage under
   "tb-audit" as {"v":1,"s":{"slug":{"s":"a"|"n"|"i","at":ms}},"who":["salaried",...]} and shared across tabs. The
   my-list page uses the list code below; any page that loads this file also gets the three buttons on each break
   row and break page, and the filters on the list of all breaks. my-core.js and my-page.js (the My TaxBachat page)
   do the audit sums on top of TB.audit. Nothing here touches the saved list ("tb-list") except the list page. */
(function () {
  var TB = window.TB;
  if (!TB) return;
  var D = document;

  // ---------------------------------------------------------------- the status layer (no page needed)

  var KEY = "tb-audit", NAMES = { a: "Applied", n: "Not applicable", i: "Interested" }, ORD = ["a", "n", "i"];
  var A = (TB.audit = TB.audit || {});
  A.KEY = KEY; A.NAMES = NAMES; A.ORDER = ORD;
  function isObj(x) { return !!x && typeof x === "object" && !Array.isArray(x); }
  // The text localStorage holds to {s: {slug: {s, at}}, who: [keys] or null}. Anything odd is dropped, nothing throws.
  A.parse = function (raw) {
    var o = null, out = { s: {}, who: null };
    try { o = typeof raw === "string" ? JSON.parse(raw) : raw; } catch (e) {}
    if (!isObj(o)) return out;
    if (isObj(o.s)) Object.keys(o.s).forEach(function (k) {
      var e = o.s[k];
      if (/^[\w-]{1,80}$/.test(k) && isObj(e) && NAMES[e.s]) out.s[k] = { s: e.s, at: +e.at > 0 ? +e.at : 0 };
    });
    if (Array.isArray(o.who)) out.who = o.who.filter(function (w) { return typeof w === "string" && /^\w{1,20}$/.test(w); }).slice(0, 30);
    return out;
  };
  A.text = function (m) {
    var has = Object.keys(m.s).length || (m.who && m.who.length);
    if (!has) return "";
    var o = { v: 1, s: {} };
    Object.keys(m.s).sort().forEach(function (k) { o.s[k] = m.s[k]; });
    if (m.who) o.who = m.who;
    return JSON.stringify(o);
  };
  // The model after marking slug as st ("a", "n" or "i"); marking the status it already has clears it.
  A.mark = function (m, slug, st, now) {
    var out = { s: {}, who: m.who };
    Object.keys(m.s).forEach(function (k) { out.s[k] = m.s[k]; });
    if (!st || (out.s[slug] && out.s[slug].s === st)) delete out.s[slug];
    else if (NAMES[st]) out.s[slug] = { s: st, at: now == null ? Date.now() : now };
    return out;
  };
  // Of two models, one: for each break the newer mark wins; the "who" list here stays unless there's none.
  A.merge = function (a, b) {
    var out = { s: {}, who: a.who || b.who };
    Object.keys(b.s).forEach(function (k) { out.s[k] = b.s[k]; });
    Object.keys(a.s).forEach(function (k) { if (!out.s[k] || a.s[k].at >= out.s[k].at) out.s[k] = a.s[k]; });
    return out;
  };
  var mem = null;   // if this browser won't store, marks last until the page is closed
  A.load = function () {
    try { return A.parse(localStorage.getItem(KEY)); } catch (e) { return mem || A.parse(null); }
  };
  A.save = function (m) {
    mem = m;
    try {
      var t = A.text(m);
      if (t) localStorage.setItem(KEY, t); else localStorage.removeItem(KEY);
      return true;
    } catch (e) { return false; }
  };
  A.get = function (slug) { var e = A.load().s[slug]; return e ? e.s : ""; };
  A.set = function (slug, st) { A.save(A.mark(A.load(), slug, st)); A.changed(); };
  A.listeners = [];
  A.changed = function () { A.listeners.forEach(function (f) { try { f(); } catch (e) {} }); };
  addEventListener("storage", function (e) { if (e.key === KEY || e.key === null) A.changed(); });

  // ---------------------------------------------------------------- the buttons and filters on break rows

  var CSS = ".au{display:flex;flex-wrap:wrap;gap:6px;align-items:center}" +
    ".au button{font:500 13px var(--f);line-height:1;color:var(--muted);background:none;border:1px solid var(--rule);border-radius:var(--r);" +
    "padding:0 11px;min-height:30px;cursor:pointer;display:inline-flex;align-items:center;gap:5px}" +
    ".au button:hover{color:var(--ink);border-color:var(--ink)}" +
    ".au button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}" +
    ".au button[aria-pressed=true]{background:var(--ink);color:var(--onInk);border-color:var(--ink);font-weight:600}" +
    ".au button[aria-pressed=true]:before{content:\"\\2713\";font-size:12px}" +
    ".au button[data-st=n][aria-pressed=true]:before{content:\"\\2013\"}" +
    ".au button[data-st=i][aria-pressed=true]:before{content:\"\\2605\"}" +
    ".au-t{font-size:13px;color:var(--muted);margin-right:2px}" +
    ".ir.au-r .it{padding-bottom:50px}" +
    ".ir.au-r .au{position:absolute;left:116px;bottom:9px}" +
    ".ir[data-au-hide]{display:none}" +
    ".au-f{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:0 0 14px;padding:10px 0;border-top:1px solid var(--hair)}" +
    ".au-f .au-t{font-weight:600;color:var(--ink)}" +
    ".au-f .au-n{font-size:13px;color:var(--muted)}" +
    ".au-f .au-n a{color:inherit}" +
    ".au-p{margin:14px 0 0}.au-p .au-t{display:block;margin:0 0 6px}" +
    "@media (max-width:960px){.ir.au-r{border-bottom:1px solid var(--hair)}.ir.au-r .it{padding-bottom:10px;border-bottom:0}" +
    ".ir.au-r .au{position:static;padding:0 72px 10px 0}.ir.au-r .sv{bottom:10px}}" +
    "@media (max-width:700px){" +
    ".au button{min-height:40px;padding:0 12px;font-size:13.5px}}" +
    "@media print{.au,.au-f,.au-p{display:none!important}.ir[data-au-hide]{display:block}.ir.au-r .it{padding-bottom:16px}}";
  var style = D.createElement("style");
  style.textContent = CSS;
  D.head.appendChild(style);

  function group(slug, name, cls) {
    var g = D.createElement("div");
    g.className = "au" + (cls ? " " + cls : "");
    g.setAttribute("role", "group");
    g.setAttribute("aria-label", "Your status for " + name);
    g.setAttribute("data-au", slug);
    ORD.forEach(function (k, i) {
      var b = D.createElement("button");
      b.type = "button";
      b.setAttribute("data-st", k);
      b.setAttribute("aria-pressed", "false");
      b.textContent = NAMES[k];
      b.tabIndex = i === 0 ? 0 : -1;
      g.appendChild(b);
    });
    return g;
  }
  function paintGroup(g, m) {
    var e = m.s[g.getAttribute("data-au")], cur = e ? e.s : "", btns = g.querySelectorAll("button"), pick = null;
    [].forEach.call(btns, function (b) {
      var on = b.getAttribute("data-st") === cur;
      b.setAttribute("aria-pressed", on ? "true" : "false");
      b.tabIndex = -1;
      if (on) pick = b;
    });
    (pick || btns[0]).tabIndex = 0;
  }
  // One tab stop per row, arrow keys between the three: there are over a hundred rows.
  D.addEventListener("keydown", function (e) {
    var b = e.target.closest && e.target.closest(".au button");
    if (!b || (e.key !== "ArrowRight" && e.key !== "ArrowLeft" && e.key !== "ArrowDown" && e.key !== "ArrowUp")) return;
    var all = [].slice.call(b.parentNode.querySelectorAll("button")), i = all.indexOf(b);
    i = (i + (e.key === "ArrowRight" || e.key === "ArrowDown" ? 1 : all.length - 1)) % all.length;
    e.preventDefault();
    all.forEach(function (x) { x.tabIndex = -1; });
    all[i].tabIndex = 0;
    all[i].focus();
  });
  D.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".au button[data-st]");
    if (!b) return;
    A.set(b.parentNode.getAttribute("data-au"), b.getAttribute("data-st"));
  });

  var fed = D.getElementById("fed"), filterBar = null, view = "all", hideN = false;
  try { view = sessionStorage.getItem("tb-au-view") || "all"; hideN = sessionStorage.getItem("tb-au-hide") === "1"; } catch (e) {}
  function mount() {
    var m = A.load();
    // Rows on the home page and every other list of breaks.
    [].forEach.call(D.querySelectorAll(".ir"), function (r) {
      if (r.querySelector(".au")) return;
      var sv = r.querySelector(".sv[data-s]");
      if (!sv || r.querySelector(".it.ended, [data-s=ended]")) return;   // an ended break is not tracked
      var slug = sv.getAttribute("data-s"), nm = r.querySelector(".nm");
      r.classList.add("au-r");
      r.appendChild(group(slug, nm ? nm.textContent : slug));
    });
    // A break's own page: under the Save button.
    var sv = D.getElementById("save");
    if (sv && !sv.hasAttribute("data-ended") && !D.querySelector(".au-p")) {
      var h1 = D.querySelector("h1"), p = D.createElement("div");
      p.className = "au-p";
      p.innerHTML = '<span class="au-t" id="au-t">Where are you with this break?</span>';
      p.appendChild(group(sv.getAttribute("data-slug"), h1 ? h1.textContent : sv.getAttribute("data-slug")));
      p.querySelector(".au").setAttribute("aria-labelledby", "au-t");
      p.querySelector(".au").removeAttribute("aria-label");
      var at = sv.parentNode;
      at.parentNode.insertBefore(p, at.nextSibling);
    }
    if (fed && !filterBar) {
      var anchor = D.getElementById("rows");
      if (anchor && anchor.parentNode) {
        filterBar = D.createElement("div");
        filterBar.className = "au-f";
        filterBar.setAttribute("role", "group");
        filterBar.setAttribute("aria-label", "Filter by your own status");
        filterBar.innerHTML = '<span class="au-t">My audit</span>' +
          '<span class="au" role="group" aria-label="Show">' +
          '<button type="button" data-v="all">All breaks</button><button type="button" data-v="i">Only Interested</button>' +
          '<button type="button" data-v="u">Not yet decided</button></span>' +
          '<span class="au"><button type="button" data-h="1">Hide Not applicable</button></span><span class="au-n" id="au-n" role="status"></span>';
        anchor.parentNode.insertBefore(filterBar, anchor);
        filterBar.addEventListener("click", function (e) {
          var b = e.target.closest("button");
          if (!b) return;
          if (b.hasAttribute("data-v")) view = b.getAttribute("data-v");
          else hideN = !hideN;
          try { sessionStorage.setItem("tb-au-view", view); sessionStorage.setItem("tb-au-hide", hideN ? "1" : "0"); } catch (x) {}
          paint();
        });
      }
    }
    paint(m);
  }
  function paint(m) {
    m = m || A.load();
    [].forEach.call(D.querySelectorAll(".au[data-au]"), function (g) { paintGroup(g, m); });
    if (!filterBar) return;
    var hidden = 0;
    [].forEach.call(fed.querySelectorAll(".ir"), function (r) {
      var sv = r.querySelector(".sv[data-s]"), e = sv ? m.s[sv.getAttribute("data-s")] : null, st = e ? e.s : "", hide = false;
      if (view === "i") hide = st !== "i";
      else if (view === "u") hide = st !== "";
      if (hideN && st === "n") hide = true;
      if (hide) { r.setAttribute("data-au-hide", ""); hidden++; } else r.removeAttribute("data-au-hide");
    });
    [].forEach.call(filterBar.querySelectorAll("button[data-v]"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === view ? "true" : "false"); });
    filterBar.querySelector("button[data-h]").setAttribute("aria-pressed", hideN ? "true" : "false");
    var n = Object.keys(m.s).length;
    D.getElementById("au-n").innerHTML = hidden ? hidden + " hidden by your status filter." :
      (n ? n + " marked so far." : 'Mark breaks Applied, Not applicable or Interested; <a href="' + TB.base + 'my/#my-audit">your audit</a> adds up what is left.');
  }
  A.listeners.push(function () { paint(); });
  if (fed || D.querySelector(".ir") || D.getElementById("save")) mount();
  A.mount = mount;

  // ---------------------------------------------------------------- the my-list page

  var box = D.getElementById("mylist");
  var keep = D.getElementById("keep");
  var dataEl = D.getElementById("tb-list");
  if (!box || !keep || !dataEl) return;
  var L = JSON.parse(dataEl.textContent);
  var B = L.breaks, DL = L.deadlines;
  var ORDER = { dec15: 1, dec31: 2, mar15: 3, mar31: 4, itr: 5, itrbiz: 5.5, event: 6, "": 9 };
  var msg = "";

  // A shared link: #l=slug,slug adds those breaks to this browser's list.
  var m = /#l=([\w,-]+)/.exec(location.hash);
  if (m) {
    var added = 0, unknown = 0;
    m[1].split(",").forEach(function (s) {
      if (!Object.prototype.hasOwnProperty.call(B, s)) unknown++;
      if (Object.prototype.hasOwnProperty.call(B, s) && TB.list.indexOf(s) < 0 && TB.list.length < 500) { TB.list.push(s); added++; }
    });
    TB.saveList();
    history.replaceState(null, "", location.pathname);
    msg = added ? "Added " + added + (added === 1 ? " break" : " breaks") + " from the link you opened." : unknown ? "That link had " + (unknown === 1 ? "a break" : unknown + " breaks") + " this site does not know, so nothing was added." : "Everything in that link was already on your list.";
  }

  function items() {
    return TB.list.filter(function (s) { return Object.prototype.hasOwnProperty.call(B, s); }).slice(0, 200).map(function (s) {
      var b = B[s];
      return { s: s, name: b[0], line: b[1], d: b[2], up: b[3], st: b[4], rg: b[5], law: b[6] || "" };
    }).sort(function (a, b) { return (a.d in ORDER ? ORDER[a.d] : 8) - (b.d in ORDER ? ORDER[b.d] : 8) || b.up - a.up; });
  }
  function shareUrl(list) {
    return TB.site + "/my-list/#l=" + list.map(function (x) { return x.s; }).join(",");
  }
  // The printed list: a plain table with the section and the deadline, shown only on paper.
  function plain(n) {
    return '<div class="mlp"><p>My tax-saving list for tax year 2026-27, from ' + TB.esc(TB.site) + '/. Information, not advice.</p>' +
      '<table><thead><tr><th scope="col">Break</th><th scope="col">Section</th><th scope="col">Deadline</th><th scope="col">Saves up to</th></tr></thead><tbody>' +
      n.map(function (x) {
        var dl = x.st === "ended" ? "Ended" : DL[x.d] ? (DL[x.d].iso ? "By " : "") + DL[x.d].label : "Any time";
        return "<tr><td><b>" + TB.esc(x.name) + "</b><br>" + TB.esc(x.line) + "</td><td>" + TB.esc(x.law || "None of its own") +
          "</td><td>" + TB.esc(dl) + "</td><td>" + (x.up ? TB.inr(x.up) : "Depends") + "</td></tr>";
      }).join("") + "</tbody></table></div>";
  }
  function render() {
    var n = items();
    if (!n.length) {
      box.innerHTML = '<p class="none">Nothing saved yet. Press Save on any break.' + (msg ? " " + TB.esc(msg) : "") + "</p>";
      keep.innerHTML = "";
      keep.hidden = true;
      return;
    }
    var dated = n.filter(function (x) { return DL[x.d] && DL[x.d].iso && x.st === "open" && TB.daysLeft(DL[x.d].iso) >= 0; });
    box.innerHTML = (msg ? '<p class="small" role="status">' + TB.esc(msg) + "</p>" : "") +
      '<div class="acts2">' +
      (dated.length ? '<button class="btn" id="ics">Add ' + dated.length + (dated.length === 1 ? " deadline" : " deadlines") + " to my calendar</button>" : "") +
      '<button class="btn ghost" id="cp">Copy for my agent</button>' +
      '<button class="btn ghost" id="wa">Share on WhatsApp</button>' +
      '<button class="btn ghost" id="pr">Print this list</button>' +
      '<button class="btn ghost" id="clr">Clear my list</button></div>' +
      (dated.length ? '<p class="small">The calendar file reminds you a week before each deadline and the day before. Breaks without a date stay off it.</p>' : "") +
      '<div class="hl" style="margin-top:18px">' + n.map(function (x) {
        var right = x.up ? TB.inr(x.up) : DL[x.d] ? (DL[x.d].iso ? "By " : "") + DL[x.d].label : "Any time";
        return '<div class="hr"><a href="' + TB.base + x.s + '/"' + (x.st === "ended" ? ' class="ended"' : "") + "><b>" + TB.esc(x.name) +
          "</b><i>" + TB.esc(x.line) + "</i><span" + (x.up ? "" : ' class="m"') + ">" + right + "</span></a>" +
          '<button class="x" data-rm="' + x.s + '">Remove</button></div>';
      }).join("") + "</div>" + plain(n);
    keep.hidden = false;
    keep.innerHTML = "<h2>Keep this list</h2><p>Nothing is stored on a server: your list lives in this browser. To open it on your phone or send it to family or your CA, use this link.</p>" +
      '<div class="acts2"><button class="btn" id="cl">Copy the link</button></div><p class="small" style="overflow-wrap:anywhere">' + TB.esc(shareUrl(n)) + "</p>";

    var ics = D.getElementById("ics");
    if (ics) ics.onclick = function () {
      TB.ics(dated.map(function (x) { return { slug: x.s, name: x.name, line: x.line, iso: DL[x.d].iso }; }), "my-tax-breaks.ics");
    };
    D.getElementById("cp").onclick = function () {
      TB.copyText("I'm attaching last year's ITR, my Form 16 (now Form 130) and my AIS. These are tax breaks I'm considering for tax year 2026-27 in India. " +
        "For each, tell me whether it fits me, what it's worth on my numbers, whether it works in the regime that suits me, and exactly what to do; read its page for the rules.\n\n" +
        n.map(function (x) { return "- " + x.name + ": " + x.line + " " + TB.site + "/" + x.s + "/"; }).join("\n"), this);
    };
    D.getElementById("wa").onclick = function () {
      TB.whatsapp("My tax-saving list for 2026-27:\n" + n.map(function (x) { return "• " + x.name; }).join("\n") + "\n\nOpen it: " + shareUrl(n));
    };
    D.getElementById("cl").onclick = function () { TB.copyText(shareUrl(n), this); };
    D.getElementById("pr").onclick = function () { window.print(); };
    D.getElementById("clr").onclick = function () {
      if (!window.confirm("Remove all " + n.length + (n.length === 1 ? " break" : " breaks") + " from your list? This cannot be undone.")) return;
      TB.list.length = 0;
      TB.saveList();
      msg = "Your list is cleared.";
      render();
      var h = D.querySelector("h1");
      if (h) { h.tabIndex = -1; h.focus(); }
    };
  }
  box.addEventListener("click", function (e) {
    var b = e.target.closest("[data-rm]");
    if (!b) return;
    TB.toggle(b.getAttribute("data-rm"));
    msg = "";
    render();
  });
  TB.onFresh.push(render);
  render();
})();
