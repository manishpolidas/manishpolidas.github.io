/* My TaxBachat: draws the page from what this browser keeps (localStorage keys that start with tb-) and saves what
   you change. The sums, merges and links are in my-core.js (TB.my); this file reads, writes and draws.
   TB.my.ui.render() redraws everything from storage, for tests. */
(function () {
  var TB = window.TB, my = TB.my, D = document;
  var $ = function (id) { return D.getElementById(id); };
  if (!my || !$("my-app")) return;
  var esc = TB.esc, inr = function (n) { return TB.inr(n, true); };
  var DATA = {};
  try { DATA = JSON.parse($("tb-data").textContent) || {}; } catch (e) {}
  var STATES = DATA.states || {}, BRK = DATA.breaks || {};
  var YEAR = my.taxYear(), view = YEAR, P = my.migrate({}), undo = null, incoming = null;
  var ui = (my.ui = { tools: null, render: function () { render(false); }, loadTools: function () { return loadTools(); } });
  var FULL = "This browser wouldn’t save that: its storage may be full or switched off.";

  // ---------------------------------------------------------------- storage

  function read() {
    var s = {};
    try {
      for (var i = 0; i < localStorage.length; i++) {
        var k = localStorage.key(i);
        if (my.isOurs(k)) s[k] = localStorage.getItem(k);
      }
    } catch (e) {}
    return s;
  }
  // Write put ({key: text}) and remove drop; if the browser refuses part way, put everything back as it was.
  function write(put, drop) {
    put = put || {};
    drop = drop || [];
    var ks = Object.keys(put).concat(drop), before = {};
    try {
      ks.forEach(function (k) { before[k] = localStorage.getItem(k); });
      drop.forEach(function (k) { localStorage.removeItem(k); });
      Object.keys(put).forEach(function (k) { localStorage.setItem(k, put[k]); });
      return true;
    } catch (e) {
      try { ks.forEach(function (k) { if (before[k] == null) localStorage.removeItem(k); else localStorage.setItem(k, before[k]); }); } catch (x) {}
      return false;
    }
  }
  function arr(store, k) {
    var a = my.json(store[k], []);
    return Array.isArray(a) ? a.filter(function (s) { return typeof s === "string" && s; }) : [];
  }
  function obj(store, k) { var o = my.json(store[k], {}); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; }
  function liveProfile() { var p = my.json(read()["tb-profile"], null); return p && typeof p === "object" && !Array.isArray(p) ? p : null; }
  // Bring the profiles up to date with storage (a calculator or another tab may have changed them).
  function sync() {
    P = my.migrate(read());
    if (P.write) write(my.profileStore(P));
  }
  function saveProfiles(msgId) {
    if (write(my.profileStore(P))) return true;
    say(msgId || "my-pmsg", FULL);
    return false;
  }
  // site.js keeps the saved breaks in TB.list for the header's My list count.
  function refreshList() {
    TB.list = arr(read(), "tb-list");
    if (TB.showMine) TB.showMine();
  }

  // ---------------------------------------------------------------- small helpers

  var timers = {};
  function say(id, html, keep) {
    var el = $(id);
    if (!el) return;
    el.innerHTML = html;
    clearTimeout(timers[id]);
    if (!keep) timers[id] = setTimeout(function () { el.innerHTML = ""; }, 9000);
  }
  function plural(n, one, many) { return n + " " + (n === 1 ? one : many || one + "s"); }
  function words(slug) { var s = String(slug).replace(/-/g, " "); return s.charAt(0).toUpperCase() + s.slice(1); }
  function fmt(n) { return n ? Number(n).toLocaleString("en-IN") : ""; }
  function poss(name) { return name + "’s"; }
  function download(text, name, type) {
    var a = D.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: type }));
    a.download = name;
    D.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 5000);
  }
  function today() { return my.stamp(Date.now(), 330).slice(0, 10); }
  function within(id) { var s = $(id); return !!s && s.contains(D.activeElement) && D.activeElement !== D.body; }
  function toolName(slug, store) {
    var t = ui.tools && ui.tools[slug];
    if (t) return t.name;
    var x = my.json((store || {})["tb-t-" + slug], null);
    return x && typeof x.name === "string" && x.name ? x.name : words(slug);
  }
  // A line saying what the browser holds: "2 profiles, 5 saved calculations and the savings tracker".
  function holds(store) {
    var st = my.migrate(store), bits = [];
    if (my.hasProfileData(st)) bits.push(plural(st.list.length, "profile"));
    var n = my.saved(store, null).length;
    if (n) bits.push(plural(n, "saved calculation"));
    n = arr(store, "tb-fav").length;
    if (n) bits.push(plural(n, "favourite calculator"));
    n = arr(store, "tb-list").length;
    if (n) bits.push(plural(n, "saved break"));
    if (trackerUsed(store)) bits.push("your savings tracker");
    return my.and(bits, 5);
  }
  function trackerUsed(store) {
    var t = obj(store, "tb-tracker");
    return Object.keys(t).some(function (y) {
      var ys = t[y] && typeof t[y] === "object" ? t[y] : {};
      return Object.keys(ys).some(function (pid) {
        var e = ys[pid] || {};
        return (e.extra && e.extra.length) || Object.keys(e.v || {}).some(function (k) {
          var r = e.v[k] || {};
          return r.plan != null || +r.done > 0;
        });
      });
    });
  }

  // ---------------------------------------------------------------- profiles

  function renderProfiles() {
    var cur = my.activeProfile(P);
    $("my-chips").innerHTML = P.list.map(function (x) {
      return '<button type="button" data-pid="' + esc(x.id) + '" aria-pressed="' + (x.id === P.active) + '">' + esc(x.name) + "</button>";
    }).join("");
    $("my-p-n").textContent = P.list.length > 1 ? P.list.length + " profiles" : "";
    $("my-pname").textContent = cur.name;
    $("my-pf").setAttribute("data-shown", cur.id);
    $("my-pdel").hidden = P.list.length < 2;
    $("my-pclear").hidden = !Object.keys(cur.p).length;
    my.PKEYS.forEach(function (k) {
      var el = $("my-p-" + k), v = cur.p[k];
      if (!el || el === D.activeElement) return;
      if (el.tagName === "SELECT") {
        var ok = v != null && [].some.call(el.options, function (o) { return o.value === String(v); });
        el.value = ok ? String(v) : "";
      } else if (my.AMOUNTS.indexOf(k) >= 0) el.value = v == null || v === "" ? "" : fmt(TB.tax.parse(v)) || String(v);
      else el.value = v == null ? "" : String(v);
    });
  }
  var panels = { "my-addf": "my-padd", "my-renf": "my-pren", "my-pdelc": "my-pdel", "my-wipec": "my-wipe" };
  function openPanel(id, focus) {
    Object.keys(panels).forEach(function (p) { if (p !== id) closePanel(p); });
    $(id).hidden = false;
    $(panels[id]).setAttribute("aria-expanded", "true");
    var f = focus && $(focus);
    if (f) { f.focus(); if (f.select) f.select(); }
  }
  function closePanel(id, back) {
    if ($(id).hidden) return;
    $(id).hidden = true;
    $(panels[id]).setAttribute("aria-expanded", "false");
    var err = $(id).querySelector(".my-err");
    if (err) err.hidden = true;
    if (back) $(panels[id]).focus();
  }
  function showErr(id, text, input) {
    $(id).textContent = text;
    $(id).hidden = false;
    if (input) { $(input).setAttribute("aria-invalid", "true"); $(input).setAttribute("aria-describedby", id); $(input).focus(); }
  }
  function clearErr(input) { $(input).removeAttribute("aria-invalid"); }

  function switchTo(id, text) {
    sync();
    P = my.switchProfile(P, id, liveProfile());
    if (!saveProfiles()) return;
    renderProfiles();
    renderTracker(read());
    var b = $("my-chips").querySelector('[data-pid="' + id + '"]');
    if (b) b.focus();
    say("my-pmsg", text || "Now using " + esc(poss(my.activeProfile(P).name)) + " profile. Calculators you open fill in these figures.");
  }
  $("my-chips").addEventListener("click", function (e) {
    var b = e.target.closest("button[data-pid]");
    if (b && b.getAttribute("data-pid") !== P.active) switchTo(b.getAttribute("data-pid"));
  });
  $("my-padd").addEventListener("click", function () {
    if (!$("my-addf").hidden) return closePanel("my-addf", true);
    $("my-newname").value = "";
    clearErr("my-newname");
    openPanel("my-addf", "my-newname");
  });
  $("my-addf").addEventListener("submit", function (e) {
    e.preventDefault();
    sync();
    var r = my.addProfile(P, $("my-newname").value);
    if (r.error) return showErr("my-adderr", r.error, "my-newname");
    clearErr("my-newname");
    P = r.state;
    if (!saveProfiles()) return;
    closePanel("my-addf");
    var name = my.activeProfile(my.switchProfile(P, r.id)).name;
    switchTo(r.id, "Added " + esc(name) + " and switched to it. Fill in " + esc(poss(name)) + " figures below.");
  });
  $("my-pren").addEventListener("click", function () {
    if (!$("my-renf").hidden) return closePanel("my-renf", true);
    $("my-rename").value = my.activeProfile(P).name;
    clearErr("my-rename");
    openPanel("my-renf", "my-rename");
  });
  $("my-renf").addEventListener("submit", function (e) {
    e.preventDefault();
    sync();
    var r = my.renameProfile(P, P.active, $("my-rename").value);
    if (r.error) return showErr("my-renerr", r.error, "my-rename");
    clearErr("my-rename");
    P = r.state;
    if (!saveProfiles()) return;
    closePanel("my-renf", true);
    renderProfiles();
    renderTracker(read());
    say("my-pmsg", "Renamed to " + esc(my.activeProfile(P).name) + ".");
  });
  $("my-pdel").addEventListener("click", function () {
    if (!$("my-pdelc").hidden) return closePanel("my-pdelc", true);
    var name = my.activeProfile(P).name;
    $("my-pdelq").textContent = "Delete " + poss(name) + " profile and " + poss(name) + " savings tracker? This can’t be undone.";
    openPanel("my-pdelc");
    $("my-pdelc").querySelector("[data-x]").focus();
  });
  $("my-pdel-ok").addEventListener("click", function () {
    sync();
    var id = P.active, name = my.activeProfile(P).name, r = my.deleteProfile(P, id);
    if (r.error) return say("my-pmsg", esc(r.error));
    var put = my.profileStore(r.state), store = read(), tr = obj(store, "tb-tracker"), touched = false;
    Object.keys(tr).forEach(function (y) { if (tr[y] && tr[y][id]) { delete tr[y][id]; touched = true; } });
    if (touched) put["tb-tracker"] = JSON.stringify(tr);
    if (!write(put)) return say("my-pmsg", FULL);
    P = r.state;
    closePanel("my-pdelc");
    renderProfiles();
    renderTracker(read());
    renderEmpty(read());
    var b = $("my-chips").querySelector('[aria-pressed="true"]');
    if (b) b.focus();
    say("my-pmsg", "Deleted " + esc(poss(name)) + " profile. Now using " + esc(poss(my.activeProfile(P).name)) + ".");
  });
  $("my-pclear").addEventListener("click", function () {
    sync();
    var cur = my.activeProfile(P), was = JSON.stringify(cur.p), id = P.active;
    my.PKEYS.forEach(function (k) { P = my.setField(P, k, ""); });
    if (!saveProfiles()) return;
    renderProfiles();
    renderEmpty(read());
    undo = function () {
      sync();
      if (P.active !== id) return;
      P = my.switchProfile(P, id, JSON.parse(was));
      if (saveProfiles()) { renderProfiles(); renderEmpty(read()); say("my-pmsg", "Put back " + esc(poss(cur.name)) + " figures."); }
    };
    say("my-pmsg", "Cleared " + esc(poss(cur.name)) + " figures. " + undoBtn(), true);
    $("my-pmsg").querySelector("[data-undo]").focus();
  });

  var typing;
  function onField(e) {
    var el = e.target, k = el.id && el.id.indexOf("my-p-") === 0 ? el.id.slice(5) : "";
    if (my.PKEYS.indexOf(k) < 0) return;
    sync();
    // Another tab switched profile while this form was showing the old one: never write these figures into the new one.
    if ($("my-pf").getAttribute("data-shown") !== my.activeProfile(P).id) {
      el.blur();
      renderProfiles();
      return say("my-pmsg", "You switched profile in another tab, so that change was not saved. The figures now shown are " + esc(poss(my.activeProfile(P).name)) + ". Type it again.");
    }
    var v = my.cleanValue(k, el.value, STATES), cur = my.activeProfile(P);
    if (e.type === "change" && my.AMOUNTS.indexOf(k) >= 0) {
      if (v) el.value = fmt(+v);
      else if (el.value.trim()) return say("my-pmsg", "Type an amount, like 15,00,000 or 15 lakh.");
    }
    if (e.type === "change" && k === "age" && el.value.trim() && !v) return say("my-pmsg", "Type your age in years, like 34.");
    if (String(cur.p[k] == null ? "" : cur.p[k]) === v) return;
    if (my.AMOUNTS.indexOf(k) >= 0 && v && TB.tax.parse(cur.p[k]) === +v) return;
    P = my.setField(P, k, v);
    if (!saveProfiles()) return;
    $("my-pclear").hidden = !Object.keys(my.activeProfile(P).p).length;
    say("my-pmsg", "Saved " + esc(poss(cur.name)) + " profile in this browser.");
    renderEmpty(read());
    paintTracker();
  }
  $("my-pf").addEventListener("focusout", function () {
    // a redraw skipped while a field had focus (another tab switched profile): catch up now
    setTimeout(function () { if (!within("my-profile") && $("my-pf").getAttribute("data-shown") !== my.activeProfile(my.migrate(read())).id) { sync(); renderProfiles(); } }, 0);
  });
  $("my-pf").addEventListener("change", onField);
  $("my-pf").addEventListener("input", function (e) {
    if (e.target.tagName === "SELECT") return;
    clearTimeout(typing);
    typing = setTimeout(function () { onField({ type: "input", target: e.target }); }, 500);
  });

  // ---------------------------------------------------------------- saved calculations, favourites, breaks

  function undoBtn() { return '<button type="button" class="lnk" data-undo>Undo</button>'; }
  D.addEventListener("click", function (e) {
    var u = e.target.closest && e.target.closest("[data-undo]");
    if (!u || !undo) return;
    var f = undo;
    undo = null;
    f();
  });
  function renderSaved(store) {
    var list = my.saved(store, ui.tools), el = $("my-saved-l");
    $("my-saved-n").textContent = list.length ? list.length + " saved" : "";
    if (!list.length) {
      el.innerHTML = '<p class="my-none">Nothing saved yet. Open any <a href="' + TB.base + 'calculators/">calculator</a> and type your numbers: they’re saved here as you go.</p>';
      return;
    }
    var now = Date.now();
    el.innerHTML = '<ul class="my-list">' + list.map(function (s) {
      var sum = s.gone ? "This calculator is no longer on TaxBachat." : s.summary ? s.summary :
        my.PINNED[s.key] ? "Your numbers are saved. Open it to see the result." : "No result yet. Open it to finish.";
      return '<li data-key="' + esc(s.key) + '"><div><b>' + esc(s.name) + '</b><p class="my-s1">' + esc(sum) + "</p>" +
        '<p class="my-s2">' + esc(s.at ? "Saved " + my.when(s.at, now) : "Saved in this browser") + "</p></div>" +
        '<div class="my-acts">' + (s.gone ? "" : '<a class="btn ghost small" href="' + esc(s.url + my.query(s.v)) + '" aria-label="Open ' + esc(s.name) + '">Open</a>') +
        (s.gone ? "" : '<button type="button" class="lnk" data-scen="' + esc(s.key) + '" aria-label="Save as scenario: ' + esc(s.name) + '">Save as scenario</button>') +
        '<button type="button" class="lnk" data-del="' + esc(s.key) + '" aria-label="Delete ' + esc(s.name) + '">Delete</button></div>' +
        (naming === s.key ? '<div style="grid-column:1/-1">' + nameForm('data-scenf="' + esc(s.key) + '"', "", "Name this scenario", "Save") + "</div>" : "") + "</li>";
    }).join("") + "</ul>";
  }
  $("my-saved-l").addEventListener("click", function (e) {
    var b = e.target.closest("[data-del]");
    if (!b) return;
    var key = b.getAttribute("data-del"), store = read();
    if (store[key] == null) return render(false);
    var name = (my.saved(store, ui.tools).filter(function (s) { return s.key === key; })[0] || {}).name || key;
    var ch = my.dropSaved(store, key), back = {};
    back[key] = store[key];
    if (store["tb-t-index"] != null) back["tb-t-index"] = store["tb-t-index"];
    if (!write(ch.put, ch.drop)) return say("my-saved-msg", FULL);
    undo = function () {
      if (!write(back)) return say("my-saved-msg", FULL);
      render(false);
      say("my-saved-msg", "Put back " + esc(name) + ".");
      var a = $("my-saved-l").querySelector('[data-key="' + key + '"] a, [data-key="' + key + '"] button');
      if (a) a.focus();
    };
    render(false);
    say("my-saved-msg", "Deleted " + esc(name) + ". " + undoBtn(), true);
    $("my-saved-msg").querySelector("[data-undo]").focus();
  });

  function renderFavs(store) {
    var favs = arr(store, "tb-fav"), el = $("my-fav-l");
    $("my-fav-n").textContent = favs.length ? plural(favs.length, "favourite") : "";
    if (!favs.length) {
      el.innerHTML = '<p class="my-none">No favourites yet. Press <b>Add to favourites</b> on any calculator to keep it here.</p>';
      return;
    }
    el.innerHTML = '<ul class="my-list">' + favs.map(function (slug) {
      var t = ui.tools && ui.tools[slug], gone = !!ui.tools && !t, name = gone ? "A calculator that’s no longer on TaxBachat" : toolName(slug, store);
      return "<li><div>" + (gone ? "<b>" + esc(name) + "</b>" : '<a class="my-t" href="' + esc(t ? t.url : TB.base + slug + "/") + '"><b>' + esc(name) + "</b></a>") +
        (t && t.blurb ? '<p class="my-s2">' + esc(t.blurb) + "</p>" : "") + "</div>" +
        '<div class="my-acts"><button type="button" class="lnk" data-unfav="' + esc(slug) + '" aria-label="Remove ' + esc(name) +
        ' from favourites">Remove</button></div></li>';
    }).join("") + "</ul>";
  }
  $("my-fav-l").addEventListener("click", function (e) {
    var b = e.target.closest("[data-unfav]");
    if (!b) return;
    var slug = b.getAttribute("data-unfav"), store = read(), was = store["tb-fav"], name = toolName(slug, store);
    if (!write({ "tb-fav": JSON.stringify(arr(store, "tb-fav").filter(function (s) { return s !== slug; })) })) return say("my-fav-msg", FULL);
    undo = function () {
      if (!write({ "tb-fav": was })) return say("my-fav-msg", FULL);
      render(false);
      say("my-fav-msg", "Put " + esc(name) + " back in your favourites.");
    };
    render(false);
    say("my-fav-msg", "Removed " + esc(name) + " from your favourites. " + undoBtn(), true);
    $("my-fav-msg").querySelector("[data-undo]").focus();
  });

  function renderBreaks(store) {
    var list = arr(store, "tb-list").filter(function (s) { return BRK[s]; }), el = $("my-brk-l");
    $("my-brk-n").textContent = list.length ? plural(list.length, "break") : "";
    if (!list.length) {
      el.innerHTML = '<p class="my-none">No breaks saved yet. Press <b>Save</b> on any tax break in <a href="' + TB.base + '">the list</a> to keep it here.</p>';
      return;
    }
    el.innerHTML = '<ul class="my-list">' + list.map(function (s) {
      var b = BRK[s], when = b[2] ? (b[3] ? "By " + b[2] : "At " + b[2].replace(/^at /, "")) : "Any time in the year";
      return '<li><div><a class="my-t" href="' + TB.base + esc(s) + '/"><b>' + esc(b[0]) + "</b></a>" +
        '<p class="my-s2">' + esc((b[1] ? "Saves up to " + inr(b[1]) + " a year. " : "") + when + ".") + "</p></div>" +
        '<div class="my-acts"><button type="button" class="lnk" data-unlist="' + esc(s) + '" aria-label="Remove ' + esc(b[0]) +
        ' from your list">Remove</button></div></li>';
    }).join("") + "</ul>";
  }
  $("my-brk-l").addEventListener("click", function (e) {
    var b = e.target.closest("[data-unlist]");
    if (!b) return;
    var slug = b.getAttribute("data-unlist"), store = read(), was = store["tb-list"], name = (BRK[slug] || [slug])[0];
    if (!write({ "tb-list": JSON.stringify(arr(store, "tb-list").filter(function (s) { return s !== slug; })) })) return say("my-brk-msg", FULL);
    refreshList();
    undo = function () {
      if (!write({ "tb-list": was })) return say("my-brk-msg", FULL);
      refreshList();
      render(false);
      say("my-brk-msg", "Put " + esc(name) + " back on your list.");
    };
    render(false);
    say("my-brk-msg", "Removed " + esc(name) + " from your list. " + undoBtn(), true);
    $("my-brk-msg").querySelector("[data-undo]").focus();
  });

  // ---------------------------------------------------------------- savings tracker

  function trackerAll(store) { return obj(store || read(), "tb-tracker"); }
  function entry(all) { var y = all[view]; return (y && typeof y === "object" && y[P.active]) || {}; }
  function saveEntry(e) {
    var all = trackerAll();
    if (!all[view] || typeof all[view] !== "object") all[view] = {};
    e.at = Date.now();
    all[view][P.active] = e;
    if (!write({ "tb-tracker": JSON.stringify(all) })) { say("my-tr-msg", FULL); return false; }
    return true;
  }
  function rowHtml(r, p) {
    var d = r.def.base || {}, id = "my-t-" + r.k, hint = "";
    if (r.k === "c80" && (+p.epf || +p.prin)) {
      var parts = [];
      if (TB.tax.parse(p.epf)) parts.push("EPF of " + inr(TB.tax.parse(p.epf)));
      if (TB.tax.parse(p.prin)) parts.push("home-loan principal of " + inr(TB.tax.parse(p.prin)));
      hint = "<span>Your profile has " + esc(my.and(parts)) + " a year: " + (parts.length > 1 ? "both count" : "it counts") + " here.</span>";
    }
    if (r.k === "home" && TB.tax.parse(p.home)) hint = "<span>Your profile has " + esc(inr(TB.tax.parse(p.home))) + " of interest a year.</span>";
    var flag = d.flag ? '<label><input type="checkbox" data-flag="' + d.flag + '"' + (r.limit === d.senior ? " checked" : "") + "> " + esc(d.flagText) + "</label>" : "";
    var what = d.what ? "<span>" + esc(d.what) + "</span>" : "";
    var rm = r.extra ? '<button type="button" class="lnk" data-rmx="' + esc(r.k) + '" aria-label="Stop tracking ' + esc(r.name) + '">Stop tracking</button>' : "";
    return '<div class="my-tr" data-k="' + esc(r.k) + '"><div class="my-trh"><b id="' + id + '-n">' + esc(r.name) + "</b>" + what +
      '<span class="my-lim"></span>' + hint + flag + rm + "</div>" +
      '<div class="my-trf"><div><label for="' + id + '-plan">Planned</label><input type="text" id="' + id + '-plan" data-f="plan" inputmode="decimal" autocomplete="off" placeholder="' +
      (r.limit ? fmt(r.limit) : "0") + '" value="' + (r.plan == null ? "" : fmt(r.plan) || "0") + '" aria-describedby="' + id + '-n"></div>' +
      '<div><label for="' + id + '-done">Done so far</label><input type="text" id="' + id + '-done" data-f="done" inputmode="decimal" autocomplete="off" placeholder="0" value="' +
      fmt(r.done) + '" aria-describedby="' + id + '-n"></div></div>' +
      '<div class="my-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-labelledby="' + id + '-n"><i></i></div>' +
      '<p class="my-note"></p></div>';
  }
  function renderTracker(store) {
    store = store || read();
    var all = trackerAll(store), years = my.trackerYears(all, YEAR);
    if (years.indexOf(view) < 0) view = YEAR;
    $("my-yr-w").hidden = years.length < 2;
    $("my-yr").innerHTML = years.map(function (y) {
      return '<option value="' + esc(y) + '"' + (y === view ? " selected" : "") + ">" + esc(y) + (y === YEAR ? " (this year)" : "") + "</option>";
    }).join("");
    var cur = my.activeProfile(P), t = my.track(entry(all), cur.p);
    $("my-tr-who").textContent = "For " + cur.name + ", tax year " + view;
    $("my-tr-rows").innerHTML = t.rows.map(function (r) { return rowHtml(r, cur.p); }).join("");
    paintTracker(store);
  }
  // Everything that follows from the numbers: limits, bars, notes, totals, days left. Leaves the inputs alone.
  function paintTracker(store) {
    store = store || read();
    var cur = my.activeProfile(P), t = my.track(entry(trackerAll(store)), cur.p), months = my.monthsLeft(view);
    t.rows.forEach(function (r) {
      var box = null;
      [].forEach.call($("my-tr-rows").children, function (c) { if (c.getAttribute("data-k") === r.k) box = c; });
      if (!box) return;
      var pct = Math.round(r.share * 100), bar = box.querySelector(".my-bar"), note = my.rowNote(r, months);
      box.querySelector(".my-lim").textContent = r.limit ? "Limit " + inr(r.limit) : "No limit";
      bar.className = "my-bar" + (r.over ? " bad" : r.tracked && r.target && !r.left ? " ok" : "");
      bar.setAttribute("aria-valuenow", pct);
      bar.setAttribute("aria-valuetext", r.tracked ? pct + "% of " + (r.plan != null ? "your plan" : "the limit") + " done" : "Not started");
      bar.firstChild.style.width = pct + "%";
      var n = box.querySelector(".my-note");
      n.className = "my-note" + (note.cls ? " " + note.cls : "");
      n.textContent = note.text;
    });
    // Days left
    var days = my.daysLeft(my.yearEnd(view)), endW = my.yearWords(view);
    $("my-days").innerHTML = days > 0 ? "<b>" + days + "</b><span>" + (days === 1 ? "day" : "days") + " left to invest for tax year " + esc(view) +
      ". The last day is " + endW + ".</span>" : days === 0 ? "<b>Today</b><span>is the last day to invest for tax year " + esc(view) + ".</span>" :
      "<span>Tax year " + esc(view) + " ended on " + endW + ". What you did is kept here for your records and your return.</span>";
    if (view === YEAR && /^\d{4}-04-/.test(TB.todayIST())) {
      var prev = (parseInt(YEAR, 10) - 1) + "-" + String(parseInt(YEAR, 10) % 100).padStart(2, "0");
      $("my-days").innerHTML += '<span>Tax year ' + esc(prev) + ' ended on ' + my.yearWords(prev) + '.' + ($("my-yr-w").hidden ? "" : " Pick it in the year list to see what you tracked.") + '</span>';
    }
    // Regime
    var rg = cur.p.regime, hint = $("my-tr-hint"), ovn = '<a href="' + TB.base + 'old-vs-new/">old vs new regime calculator</a>';
    hint.innerHTML = rg === "new" ? "<b>Your profile says you use the new regime.</b> None of these deductions cuts your tax in it. Check the " + ovn +
      " before you put money in only to save tax." : rg === "old" ? "" : "<b>These count only in the old regime.</b> In the new regime, the default, none of them cuts your tax. The " +
      ovn + " shows which regime suits you.";
    hint.hidden = !hint.innerHTML;
    // Totals
    var T = t.tot, cut = my.taxCut(cur.p, t), tot = $("my-tr-tot");
    if (!T.n) {
      tot.innerHTML = '<p class="my-none">Type a plan or what you’ve done in any row above to see your totals.</p>';
      return;
    }
    var pct = Math.round(T.share * 100), line = "";
    var own = t.rows.some(function (r) { return r.extra && r.tracked; }) ? " (not counting the limits you added, whose rules vary)" : "";
    if (cut && rg !== "new") {
      line = "On the " + inr(cut.salary) + " salary in your profile, what you’ve done so far cuts your old-regime tax by <b>" + inr(cut.done) + "</b>" +
        (cut.plan > cut.done ? ", and your whole plan would cut it by <b>" + inr(cut.plan) + "</b>" : "") + own + ".";
    } else if (!cut) line = "Add your salary to your profile to see what this saves in tax.";
    tot.innerHTML = "<dl><div><dt>Planned</dt><dd>" + inr(T.target) + "</dd></div><div><dt>Done so far</dt><dd>" + inr(T.done) + "</dd></div>" +
      "<div><dt>Left to do</dt><dd>" + inr(T.left) + "</dd></div></dl>" +
      '<div class="my-bar' + (T.target && !T.left ? " ok" : "") + '" role="progressbar" aria-label="Your whole plan" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct +
      '" aria-valuetext="' + pct + '% of your plan done" style="margin-top:12px"><i style="width:' + pct + '%"></i></div>' +
      (line ? "<p>" + line + "</p>" : "");
  }
  $("my-yr").addEventListener("change", function () { view = this.value; renderTracker(); });
  $("my-tr-rows").addEventListener("input", function (e) {
    var el = e.target, f = el.getAttribute("data-f"), box = el.closest(".my-tr");
    if (!f || !box) return;
    var k = box.getAttribute("data-k"), e2 = entry(trackerAll());
    e2.v = e2.v && typeof e2.v === "object" ? e2.v : {};
    var r = e2.v[k] && typeof e2.v[k] === "object" ? e2.v[k] : {};
    if (el.value.trim() === "") delete r[f];
    else r[f] = TB.tax.parse(el.value);
    e2.v[k] = r;
    if (saveEntry(e2)) { paintTracker(); renderEmpty(read()); }
  });
  $("my-tr-rows").addEventListener("change", function (e) {
    var el = e.target;
    if (el.getAttribute("data-f")) {
      var n = TB.tax.parse(el.value);
      if (el.value.trim()) el.value = n ? fmt(n) : "0";
      return;
    }
    var flag = el.getAttribute("data-flag");
    if (!flag) return;
    var e2 = entry(trackerAll());
    e2[flag] = !!el.checked;
    if (saveEntry(e2)) paintTracker();
  });
  $("my-tr-rows").addEventListener("click", function (e) {
    var b = e.target.closest("[data-rmx]");
    if (!b) return;
    var id = b.getAttribute("data-rmx"), e2 = entry(trackerAll()), was = JSON.stringify(e2);
    var name = ((e2.extra || []).filter(function (x) { return x.id === id; })[0] || {}).name || "it";
    e2.extra = (e2.extra || []).filter(function (x) { return x.id !== id; });
    if (e2.v) delete e2.v[id];
    if (!saveEntry(e2)) return;
    var pid = P.active, yr = view;
    undo = function () {
      if (P.active !== pid || view !== yr) return;
      if (saveEntry(JSON.parse(was))) { renderTracker(); say("my-tr-msg", "Tracking " + esc(name) + " again."); }
    };
    renderTracker();
    renderEmpty(read());
    say("my-tr-msg", "Stopped tracking " + esc(name) + ". " + undoBtn(), true);
    $("my-tr-msg").querySelector("[data-undo]").focus();
  });
  $("my-taddf").addEventListener("submit", function (e) {
    e.preventDefault();
    var name = $("my-tname").value.replace(/\s+/g, " ").trim().slice(0, 40), lim = TB.tax.parse($("my-tlim").value);
    var e2 = entry(trackerAll());
    e2.extra = Array.isArray(e2.extra) ? e2.extra : [];
    if (!name) return showErr("my-tadderr", "Give it a name, like Donations or Education loan interest.", "my-tname");
    if (e2.extra.length >= my.MAXEXTRA) return showErr("my-tadderr", "You can add up to " + my.MAXEXTRA + " of your own.", "my-tname");
    if (e2.extra.some(function (x) { return String(x.name).toLowerCase() === name.toLowerCase(); }) ||
      my.ROWS.some(function (x) { return x.name.toLowerCase() === name.toLowerCase(); })) return showErr("my-tadderr", "You’re already tracking " + name + ".", "my-tname");
    var id = "x" + Date.now().toString(36);
    e2.extra.push(lim ? { id: id, name: name, limit: lim } : { id: id, name: name });
    if (!saveEntry(e2)) return;
    $("my-tadderr").hidden = true;
    clearErr("my-tname");
    $("my-tname").value = "";
    $("my-tlim").value = "";
    renderTracker();
    renderEmpty(read());
    var f = $("my-t-" + id + "-plan");
    if (f) f.focus();
    say("my-tr-msg", "Added " + esc(name) + (lim ? ", with a limit of " + inr(lim) : ", with no limit") + ".");
  });

  // ---------------------------------------------------------------- backup, restore, delete

  $("my-export").addEventListener("click", function () {
    var store = read(), b = my.backup(store), n = Object.keys(b.keys).length;
    if (!n) return say("my-export-msg", "There’s nothing to back up yet: this browser holds no TaxBachat data.");
    download(JSON.stringify(b, null, 1) + "\n", "taxbachat-backup-" + today() + ".json", "application/json");
    say("my-export-msg", "Downloaded <b>taxbachat-backup-" + today() + ".json</b> with " + esc(holds(store) || plural(n, "setting")) +
      ". It holds your figures, so keep it somewhere private.", true);
  });
  function mode() { var m = D.querySelector('input[name="my-mode"]:checked'); return m ? m.value : "merge"; }
  function showPreview() {
    var cur = read(), next = my.plan(cur, incoming.keys, mode());
    $("my-prev-l").innerHTML = my.describe(cur, next, ui.tools).map(function (l) { return "<li>" + esc(l) + "</li>"; }).join("");
    var when = incoming.saved && !isNaN(Date.parse(incoming.saved)) ? ", from a backup made on " + my.dateWords(Date.parse(incoming.saved)) : "";
    $("my-prev-h").textContent = "What will change" + when;
    $("my-prev").hidden = false;
  }
  // Show what importing a backup's text would change (the file picker calls this; tests can too).
  ui.preview = function (text) {
    var b = my.readBackup(text);
    if (b.error) {
      incoming = null;
      $("my-prev").hidden = true;
      return say("my-imp-msg", esc(b.error), true);
    }
    incoming = b;
    say("my-imp-msg", (b.newer ? "This backup is from a newer version of TaxBachat, so some of it may not load correctly. " : "") + (b.skipped ? plural(b.skipped, "entry that isn’t", "entries that aren’t") + " TaxBachat data will be left out." : ""), true);
    showPreview();
  };
  $("my-file").addEventListener("change", function () {
    var f = this.files && this.files[0];
    if (!f) return;
    if (f.size > 5e6) return say("my-imp-msg", "That file is too big to be a TaxBachat backup.", true);
    var r = new FileReader();
    r.onload = function () { ui.preview(String(r.result)); };
    r.onerror = function () { say("my-imp-msg", "This browser couldn’t read that file.", true); };
    r.readAsText(f);
  });
  D.querySelectorAll('input[name="my-mode"]').forEach(function (r) { r.addEventListener("change", function () { if (incoming) showPreview(); }); });
  $("my-import").addEventListener("click", function () {
    if (!incoming) return;
    var cur = read(), next = my.plan(cur, incoming.keys, mode()), ch = my.changes(cur, next);
    if (!write(ch.put, ch.drop)) return say("my-imp-msg", "Nothing was changed: " + FULL, true);
    incoming = null;
    $("my-prev").hidden = true;
    $("my-file").value = "";
    refreshList();
    view = YEAR;
    render(false);
    var h = holds(read());
    say("my-imp-msg", "Restored from your backup." + (h ? " This browser now holds " + esc(h) + "." : ""), true);
    $("my-file").focus();
  });
  $("my-import-x").addEventListener("click", function () {
    incoming = null;
    $("my-prev").hidden = true;
    $("my-file").value = "";
    say("my-imp-msg", "Nothing was changed.");
    $("my-file").focus();
  });
  $("my-wipe").addEventListener("click", function () {
    if (!$("my-wipec").hidden) return closePanel("my-wipec", true);
    var h = holds(read());
    $("my-wipeq").textContent = "Delete everything TaxBachat keeps in this browser" + (h ? ": " + h : "") +
      "? It can’t be undone, and there’s no copy anywhere else.";
    openPanel("my-wipec");
    $("my-wipec").querySelector("[data-x]").focus();
  });
  $("my-wipe-ok").addEventListener("click", function () {
    var ks = Object.keys(read());
    var probe = true;
    try { localStorage.setItem("tb-probe", "1"); localStorage.removeItem("tb-probe"); } catch (e) { probe = false; }
    if (!probe || !write({}, ks) || Object.keys(read()).length)
      return say("my-wipe-msg", "Couldn’t delete: this browser’s storage is switched off or blocked, so nothing was removed here.");
    try {   // this tab's session-only data
      var sk = []; for (var i = 0; i < sessionStorage.length; i++) { var k = sessionStorage.key(i); if (my.isOurs(k)) sk.push(k); }
      sk.forEach(function (k) { sessionStorage.removeItem(k); });
    } catch (e) {}
    closePanel("my-wipec");
    undo = null;
    refreshList();
    view = YEAR;
    render(false);
    say("my-wipe-msg", "Deleted everything TaxBachat kept in this browser.", true);
    $("my-wipe").focus();
  });
  D.addEventListener("click", function (e) {
    var x = e.target.closest && e.target.closest("[data-x]");
    if (!x) return;
    var p = x.closest("#my-addf,#my-renf,#my-pdelc,#my-wipec");
    if (p) closePanel(p.id, true);
  });
  D.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    Object.keys(panels).forEach(function (p) { if (!$(p).hidden && $(p).contains(D.activeElement)) closePanel(p, true); });
  });

  // ---------------------------------------------------------------- print and Excel

  function reportHtml() {
    var store = read(), cur = my.activeProfile(P), t = my.track(entry(trackerAll(store)), cur.p), saved = my.saved(store, ui.tools);
    var T = TB.T, E = esc, h = '<p class="small">Made on ' + my.dateWords(Date.now()) + " from TaxBachat, " + E(TB.site) + "/my/. Information, " +
      "not advice: check with a chartered accountant before you act.</p>";
    var rows = my.PKEYS.filter(function (k) { return cur.p[k] != null && cur.p[k] !== ""; }).map(function (k) {
      return "<dt>" + E(my.PLABEL[k]) + "</dt><dd>" + E(my.showValue(k, cur.p[k], STATES)) + "</dd>";
    });
    h += "<section><h2>Profile: " + E(cur.name) + "</h2>" + (rows.length ? '<dl class="tdl">' + rows.join("") + "</dl>" : "<p>No figures saved.</p>") + "</section>";
    var used = t.rows.filter(function (r) { return r.tracked; });
    h += "<section><h2>Savings tracker, tax year " + E(view) + "</h2>";
    if (used.length) {
      h += T.table({ head: ["Limit", "Limit", "Planned", "Done so far", "Left to do"],
        rows: used.map(function (r) { return [E(r.name), r.limit || "No limit", r.plan == null ? "" : r.plan, r.done, r.left]; }),
        foot: ["Total", "", t.tot.target, t.tot.done, t.tot.left] });
      var cut = my.taxCut(cur.p, t);
      if (cut && cur.p.regime !== "new") h += "<p>In the old regime, on a salary of " + inr(cut.salary) + ", what’s done cuts tax by " + inr(cut.done) +
        (cut.plan > cut.done ? "; the whole plan, by " + inr(cut.plan) : "") + ".</p>";
    } else h += "<p>Nothing tracked yet.</p>";
    var days = my.daysLeft(my.yearEnd(view));
    h += "<p>" + (days >= 0 ? plural(days, "day") + " left to invest, to " + my.yearWords(view) + "." : "This tax year has ended.") + "</p></section>";
    h += "<section><h2>Saved calculations</h2>" + (saved.length ? T.table({ head: ["Calculator", "Result", "Saved"],
      rows: saved.map(function (s) { return [E(s.name), E(s.gone ? "No longer on TaxBachat" : s.summary || "No result yet"), s.at ? my.dateWords(s.at, -new Date(s.at).getTimezoneOffset()) : ""]; }) }) :
      "<p>None yet.</p>") + "</section>";
    var brks = arr(store, "tb-list").filter(function (s) { return BRK[s]; });
    if (brks.length) h += '<section><h2>Saved tax breaks</h2><ul class="bullets">' + brks.map(function (s) {
      var b = BRK[s];
      return "<li><b>" + E(b[0]) + "</b>" + (b[1] ? ", saves up to " + inr(b[1]) + " a year" : "") + (b[2] ? (b[3] ? ", by " : ", at ") + E(b[2].replace(/^at /, "")) : "") + "</li>";
    }).join("") + "</ul></section>";
    return h;
  }
  function fillReport() { $("my-report").innerHTML = planMode ? planHtml() : reportHtml(); }
  ui.report = reportHtml;
  addEventListener("beforeprint", fillReport);
  $("my-print").addEventListener("click", function () { fillReport(); window.print(); });
  // The rows the CSV holds (for tests), then the file.
  ui.csv = function () {
    var store = read(), cur = my.activeProfile(P);
    return my.csvRows({ now: Date.now(), off: -new Date().getTimezoneOffset(), year: view, name: cur.name,
      track: my.track(entry(trackerAll(store)), cur.p), saved: my.saved(store, ui.tools) });
  };
  TB.T.excelBtn($("my-csv"), function () {
    TB.T.xlsx(ui.csv(), "taxbachat-" + view + "-report.xlsx", "My report " + view);
    say("my-out-msg", "Downloaded <b>taxbachat-" + esc(view) + "-report.xlsx</b>. Open it in Excel, Google Sheets or Numbers.");
  });
  $("my-csv").addEventListener("click", function () {
    download(my.csvText(ui.csv()), "taxbachat-" + view + "-report.csv", "text/csv;charset=utf-8");
    say("my-out-msg", "Downloaded <b>taxbachat-" + esc(view) + "-report.csv</b>. Open it in Excel, Google Sheets or Numbers.");
  });

  // ---------------------------------------------------------------- the whole page

  // ---------------------------------------------------------------- the tax audit
  // Statuses are marked on each break (mylist.js puts the buttons there and on the rows here); this adds them up.
  function auBreaks() {
    return Object.keys(BRK).map(function (s) {
      var b = BRK[s];
      return { slug: s, name: b[0], up: b[1], dlText: b[2], dlIso: b[3], who: b[4] || [], regime: b[5] || "both", rate: b[6] == null ? null : b[6],
        dl: b[7] || "", ended: !!b[8], line: b[9] || "", sec: b[10] || "" };
    });
  }
  // The rate on the next rupee of income at the profile's salary, cess included, in each regime; null without a salary.
  function auMarg(p) {
    var S = TB.tax && TB.tax.parse(p.salary);
    if (!S) return null;
    var base = { salary: S, age: TB.tax.parse(p.age) || 0, resident: p.res !== "nr" };
    return { "new": TB.tax.marginal(Object.assign({ regime: "new" }, base), 10000), old: TB.tax.marginal(Object.assign({ regime: "old" }, base), 10000) };
  }
  // The person's own tax on salary alone, in their regime (new if not set): no break can save more than this.
  function auTax(p) {
    var S = TB.tax && TB.tax.parse(p.salary);
    if (!S || !TB.tax.compute) return null;
    try { return TB.tax.compute({ regime: p.regime === "old" ? "old" : "new", salary: S, age: TB.tax.parse(p.age) || 0, resident: p.res !== "nr" }).total; } catch (e) { return null; }
  }
  function auditNow(store) {
    var cur = my.activeProfile(P);
    var a = my.audit.run({ breaks: auBreaks(), store: store || read(), profile: cur.p, marg: auMarg(cur.p), tax: auTax(cur.p) });
    a.name = cur.name;
    a.hasSalary = !!(TB.tax && TB.tax.parse(cur.p.salary));
    return a;
  }
  ui.audit = function () { return auditNow(); };
  var auAll = false, auFocus = null;
  var AU_SHOW = 15;
  function renderAudit(store) {
    if (!$("my-audit")) return;
    var a = auditNow(store), m = my.audit.read(store || read()), who = DATA.who || {};
    $("my-au-c").textContent = a.counts.a + a.counts.n + a.counts.i ? (a.counts.a + a.counts.n + a.counts.i) + " of " + a.open + " marked" : "";
    $("my-au-n").innerHTML = [["a", "Applied"], ["n", "Not applicable"], ["i", "Interested"], ["u", "Not yet decided"]].map(function (x) {
      return "<div><b>" + a.counts[x[0]] + "</b><span>" + x[1] + "</span></div>";
    }).join("");
    $("my-au-who").innerHTML = '<legend>Breaks that count as yours</legend><div class="au" role="group" aria-label="Who you are">' +
      Object.keys(who).map(function (k) {
        return '<button type="button" data-who="' + esc(k) + '" aria-pressed="' + (a.who.indexOf(k) >= 0) + '">' + esc(who[k]) + "</button>";
      }).join("") + "</div>" + '<p class="small">' + (m.who ? 'You chose these. <button type="button" class="lnk" id="my-au-auto">Use my profile instead</button>' :
        (a.who.length ? "Picked from your profile: " + esc(a.who.map(function (k) { return who[k] || k; }).join(", ")) + ". Press any to change." : "Nothing is picked, so every break counts. Add your salary and rent to your profile, or pick yours.")) + "</p>";
    var rows = a.list, show = auAll ? rows : rows.slice(0, AU_SHOW);
    var sum = '<p class="my-au-tot">Still on the table: up to <b>' + inr(a.total) + "</b> a year" + (a.capped ? " (up to your whole tax of <b>" + inr(a.tax) + "</b>)" : "") + (a.mar31 ? ", of which <b>" + inr(a.mar31) + "</b> by 31 March" : "") + ".</p>" +
      (a.event ? '<p class="small">Breaks that depend on a sale, retirement or other event, worth up to ' + inr(a.event) + " if they happen, are listed last and not counted.</p>" : "");
    sum += '<p class="small">' + plural(a.list.length, "break") + " that fit you, marked Interested or not yet decided" +
      (a.skipped ? "; " + plural(a.skipped, "more is", "more are") + " left out because of your who, or because " + (a.regime ? "it doesn’t work in the " + a.regime + " regime" : "of the regime") : "") + ". " +
      (a.hasSalary ? "Savings are worked at your slab (" + esc(a.name) + ")." : "No salary in your profile yet, so savings are shown at the top rate. Add it above to work them at your slab.") + "</p>";
    $("my-au-sum").innerHTML = sum;
    var by = function (x) { return x.mar31; }, html = "", i = 0;
    function li(r) {
      i++;
      return '<li data-r="' + esc(r.slug) + '"><div class="my-au-h"><a href="' + TB.base + esc(r.slug) + '/">' + esc(r.name) + "</a>" +
        (r.saving ? '<span class="my-au-s">' + inr(r.saving) + "</span>" : '<span class="my-au-s m">Depends</span>') + "</div>" +
        "<p>" + (r.dlText ? '<span class="my-au-d">' + (r.dlIso ? "By " : "At ") + esc(r.dlText.replace(/^at /, "")) + ".</span> " : "") + esc(r.line) + "</p>" +
        '<div class="au" role="group" aria-label="Your status for ' + esc(r.name) + '" data-au="' + esc(r.slug) + '">' +
        ["a", "n", "i"].map(function (k, j) {
          return '<button type="button" data-st="' + k + '" aria-pressed="false" tabindex="' + (j ? -1 : 0) + '">' + my.audit.NAMES[k] + "</button>";
        }).join("") + "</div></li>";
    }
    var m31 = show.filter(by), rest = show.filter(function (x) { return !by(x); });
    if (m31.length) html += '<h3 class="my-au-hd">Before 31 March 2027</h3><ul class="my-au-l">' + m31.map(li).join("") + "</ul>";
    var plain = rest.filter(function (x) { return !x.event; }), evs = rest.filter(function (x) { return x.event; });
    if (plain.length) html += '<h3 class="my-au-hd">' + (m31.length ? "The rest, biggest saving first" : "Biggest saving first") + '</h3><ul class="my-au-l">' + plain.map(li).join("") + "</ul>";
    if (evs.length) html += '<h3 class="my-au-hd">Only if a sale, retirement or other event happens</h3><ul class="my-au-l">' + evs.map(li).join("") + "</ul>";
    if (!rows.length) html = '<p class="my-none">Nothing left on the table for you. Every break that fits you is marked Applied or Not applicable.</p>';
    if (rows.length > AU_SHOW) html += '<p><button type="button" class="lnk" id="my-au-more" aria-expanded="' + auAll + '">' +
      (auAll ? "Show fewer" : "Show all " + rows.length) + "</button></p>";
    $("my-au-l").innerHTML = html;
    if (TB.audit && TB.audit.listeners) [].forEach.call($("my-au-l").querySelectorAll(".au[data-au]"), function (g) {
      var e = m.s[g.getAttribute("data-au")], cur = e ? e.s : "";
      [].forEach.call(g.querySelectorAll("button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-st") === cur ? "true" : "false"); });
    });
    ["my-au-plan", "my-au-copy", "my-au-xlsx"].forEach(function (id) { $(id).disabled = !a.list.length; });
    if (auFocus) {
      var f = auFocus; auFocus = null;
      var t = $("my-au-l").querySelector('[data-r="' + f.slug + '"] button[data-st="' + f.st + '"]') ||
        ($("my-au-l").querySelectorAll("li")[f.i] || { querySelector: function () { return null; } }).querySelector("button");
      if (!t) { t = $("my-h-audit"); t.tabIndex = -1; }
      if (t) t.focus();
    }
  }
  $("my-au-l").addEventListener("click", function (e) {
    var b = e.target.closest(".au button[data-st]"), more = e.target.closest("#my-au-more");
    if (more) { auAll = !auAll; renderAudit(read()); $("my-au-more").focus(); return; }
    if (!b) return;
    var li = b.closest("li"), slug = li.getAttribute("data-r"), all = [].slice.call($("my-au-l").querySelectorAll("li"));
    var was = (my.audit.read(read()).s[slug] || {}).s, st = b.getAttribute("data-st");
    auFocus = { slug: slug, st: st, i: all.indexOf(li) };
    var nm = (BRK[slug] || [slug])[0];
    say("my-au-msg", was === st ? esc(nm) + ": mark cleared." : esc(nm) + ": marked " + my.audit.NAMES[st] + ".");
  }, true);
  $("my-au-who").addEventListener("click", function (e) {
    var b = e.target.closest("[data-who]"), auto = e.target.closest("#my-au-auto");
    var store = read(), ch;
    if (auto) ch = my.audit.setWho(store, null);
    else if (b) {
      var cur = auditNow(store).who.slice(), k = b.getAttribute("data-who"), i = cur.indexOf(k);
      if (i >= 0) cur.splice(i, 1); else cur.push(k);
      ch = my.audit.setWho(store, cur);
    } else return;
    if (!write(ch.put, ch.drop)) return say("my-au-msg", FULL);
    renderAudit(read());
    var again = b && $("my-au-who").querySelector('[data-who="' + b.getAttribute("data-who") + '"]');
    if (again) again.focus();
  });
  if (TB.audit) TB.audit.listeners.push(function () { renderAudit(read()); });
  var planMode = false;
  function planHtml() {
    var a = auditNow(), E = esc, T = TB.T;
    var h = '<p class="small">Made on ' + my.dateWords(Date.now()) + " from TaxBachat, " + E(TB.site) + "/my/. Information, not advice: check with a chartered accountant before you act.</p>";
    h += "<section><h2>My tax plan, tax year " + E(YEAR) + "</h2><p>Profile: " + E(a.name) + (a.regime ? ", " + E(a.regime) + " regime" : "") + ". Applied " + a.counts.a +
      ", not applicable " + a.counts.n + ", interested " + a.counts.i + ", not yet decided " + a.counts.u + ".</p>" +
      "<p><b>Still on the table: up to " + inr(a.total) + " a year" + (a.capped ? " (up to your whole tax of " + inr(a.tax) + ")" : "") + "</b>" + (a.mar31 ? ", of which " + inr(a.mar31) + " by 31 March." : ".") +
      (a.event ? " Breaks that depend on an event (a sale, retirement) come on top: up to " + inr(a.event) + ", not counted." : "") + "</p></section>";
    h += "<section><h2>What to do, 31 March first</h2>" + (a.list.length ? T.table({ head: ["Break", "Your status", "Do it by", "Saves a year"],
      rows: a.list.map(function (r) { return [E(r.name), E(my.audit.NAMES[r.st]), E(r.event ? "If it happens: " + (r.dlText || "an event") : r.dlText ? r.dlText.replace(/^at /, "") : "Any time"), r.saving || "Depends"]; }),
      foot: ["Total", "", "", a.total] }) : "<p>Nothing left on the table.</p>") + "</section>";
    return h;
  }
  ui.plan = planHtml;
  function planOpts() { return { year: YEAR, name: my.activeProfile(P).name, date: my.dateWords(Date.now()) }; }
  ui.planRows = function () { return my.audit.rows(auditNow(), planOpts()); };
  ui.planText = function () { return my.audit.text(auditNow(), planOpts()); };
  $("my-au-plan").addEventListener("click", function () {
    planMode = true; fillReport(); window.print(); planMode = false;
  });
  addEventListener("afterprint", function () { planMode = false; });
  $("my-au-copy").addEventListener("click", function () { TB.copyText(ui.planText(), this); say("my-au-msg", "Copied. Paste it into a message to your CA."); });
  $("my-au-xlsx").addEventListener("click", function () {
    TB.xlsx([{ name: "My tax plan", rows: ui.planRows() }], "taxbachat-my-tax-plan.xlsx");
    say("my-au-msg", "Downloaded <b>taxbachat-my-tax-plan.xlsx</b>. Open it in Excel, Google Sheets or Numbers.");
  });

  // ---------------------------------------------------------------- named scenarios
  // Saved under a name, listed here, compared two at a time. The format and the rules are in my-core.js.
  var scen = D.createElement("section");
  scen.className = "my-sec"; scen.id = "my-scen"; scen.setAttribute("aria-labelledby", "my-h-scen");
  scen.innerHTML = '<div class="my-h"><h2 id="my-h-scen">Scenarios</h2><span id="my-scen-n"></span></div>' +
    '<p class="my-sub">Keep a calculation under a name, like “Base plan”, “With home loan” or “After appraisal”, then tick two from the same calculator to compare them side by side. ' +
    'Press “Save as scenario” under a result in any calculator, or on one of your saved calculations above.</p>' +
    '<div id="my-scen-l"></div><div id="my-cmp" aria-live="polite"></div><p class="small my-msg" id="my-scen-msg" role="status" aria-live="polite"></p>';
  var scenAt = $("my-saved");
  if (scenAt && scenAt.parentNode) scenAt.parentNode.insertBefore(scen, scenAt.nextSibling);
  var picked = [], renaming = null, naming = null;

  function nameForm(attr, value, label, ok) {
    return '<form class="my-inline" ' + attr + ' autocomplete="off" onsubmit="return false"><label for="' + attr.split('"')[1] + '-i">' + label + '</label>' +
      '<input type="text" id="' + attr.split('"')[1] + '-i" maxlength="40" list="my-scen-names" value="' + esc(value || "") + '">' +
      '<button type="submit" class="btn small">' + ok + '</button><button type="button" class="lnk" data-sx>Cancel</button>' +
      '<datalist id="my-scen-names"><option value="Base plan"><option value="With home loan"><option value="After appraisal"></datalist></form>';
  }
  function compareView(list) {
    var el = $("my-cmp");
    var two = picked.map(function (id) { return list.filter(function (s) { return s.id === id; })[0]; }).filter(Boolean);
    if (two.length < 2) {
      el.innerHTML = list.length > 1 ? '<p class="my-none">Tick two scenarios to compare them.</p>' : "";
      return;
    }
    two.sort(function (x, y) { return x.at - y.at; });
    var a = two[0], b = two[1];
    if (a.slug !== b.slug) {
      el.innerHTML = '<p class="my-none">These come from different calculators, so their figures don’t line up. Tick two from the same calculator.</p>';
      return;
    }
    var c = my.compare(a, b), res = c.rows.filter(function (r) { return r.kind === "result"; }),
      diff = c.rows.filter(function (r) { return r.kind === "input" && r.diff; }), same = c.rows.filter(function (r) { return r.kind === "input" && !r.diff; });
    var row = function (r) {
      return '<tr class="' + (r.key ? "eg-key " : "") + (r.diff ? "eg-d" : "") + '"><td>' + esc(r.label) + "</td><td>" + esc(r.a) + "</td><td>" + esc(r.b) + "</td><td>" + esc(r.delta) + "</td></tr>";
    };
    var h = '<h3>' + esc(toolName(a.slug, read())) + ": " + esc(a.name) + " and " + esc(b.name) + "</h3>" +
      '<div class="eg-cmpw"><table class="eg-cmp"><thead><tr><th scope="col">&nbsp;</th><th scope="col">' + esc(a.name) + '</th><th scope="col">' + esc(b.name) +
      '</th><th scope="col">Change</th></tr></thead><tbody>';
    if (res.length) h += '<tr><td colspan="4"><b>Result</b></td></tr>' + res.map(row).join("");
    if (diff.length) h += '<tr><td colspan="4"><b>What you changed</b></td></tr>' + diff.map(row).join("");
    h += "</tbody></table></div>";
    if (!res.length) h += '<p class="small">These were saved from the My TaxBachat page, so they hold your numbers but not the figures of the result. Save from a calculator’s own “Save as scenario” button to compare results.</p>';
    if (!diff.length) h += '<p class="small">The numbers you entered are the same in both.</p>';
    if (same.length) h += '<details class="my-more"><summary>' + plural(same.length, "number is", "numbers are") + " the same in both</summary><table class=\"eg-cmp\"><tbody>" + same.map(row).join("") + "</tbody></table></details>";
    el.innerHTML = h;
  }
  function renderScen(store) {
    var list = my.scenarios(store), el = $("my-scen-l"), now = Date.now();
    $("my-scen-n").textContent = list.length ? list.length + " saved" : "";
    picked = picked.filter(function (id) { return list.some(function (s) { return s.id === id; }); });
    if (!list.length) {
      el.innerHTML = '<p class="my-none">No scenarios yet. Open a <a href="' + TB.base + 'calculators/">calculator</a>, type your numbers and press “Save as scenario”.</p>';
      compareView(list);
      return;
    }
    el.innerHTML = '<ul class="eg-scen-list">' + list.map(function (s) {
      var t = ui.tools && ui.tools[s.slug], url = (t ? t.url : TB.base + s.slug + "/") + my.query(s.v);
      var box = '<input type="checkbox" data-pick="' + esc(s.id) + '"' + (picked.indexOf(s.id) >= 0 ? " checked" : "") + ' aria-label="Compare ' + esc(s.name) + '">';
      return '<li data-sid="' + esc(s.id) + '">' + box + "<div><b>" + esc(s.name) + "</b><p>" + esc(toolName(s.slug, store)) + (s.summary ? ": " + esc(s.summary) : "") +
        (s.at ? " · saved " + esc(my.when(s.at, now)) : "") + "</p></div>" +
        '<div class="my-acts"><a class="btn ghost small" href="' + esc(url) + '" aria-label="Open ' + esc(s.name) + '">Open</a>' +
        '<button type="button" class="lnk" data-sren="' + esc(s.id) + '" aria-label="Rename ' + esc(s.name) + '">Rename</button>' +
        '<button type="button" class="lnk" data-sdel="' + esc(s.id) + '" aria-label="Delete ' + esc(s.name) + '">Delete</button></div>' +
        (renaming === s.id ? '<div style="grid-column:1/-1">' + nameForm('data-renf="' + esc(s.id) + '"', s.name, "New name", "Rename") + "</div>" : "") + "</li>";
    }).join("") + "</ul>";
    compareView(list);
    var rf = el.querySelector("[data-renf] input");
    if (rf && within("my-scen")) rf.select();
  }
  scen.addEventListener("change", function (e) {
    var b = e.target.closest("[data-pick]");
    if (!b) return;
    var id = b.getAttribute("data-pick");
    picked = picked.filter(function (x) { return x !== id; });
    if (b.checked) picked.push(id);
    if (picked.length > 2) picked = picked.slice(-2);
    renderScen(read());
    var again = scen.querySelector('[data-pick="' + id + '"]');
    if (again) again.focus();
  });
  scen.addEventListener("click", function (e) {
    var r = e.target.closest("[data-sren]"), d = e.target.closest("[data-sdel]"), x = e.target.closest("[data-sx]");
    if (x) { renaming = null; renderScen(read()); return; }
    if (r) {
      renaming = r.getAttribute("data-sren");
      renderScen(read());
      var f = scen.querySelector("[data-renf] input");
      if (f) f.focus();
      return;
    }
    if (!d) return;
    var id = d.getAttribute("data-sdel"), store = read(), cur = my.scenarios(store).filter(function (s) { return s.id === id; })[0];
    if (!cur) return render(false);
    var back = store[my.SC_KEY], ch = my.deleteScenario(store, id);
    if (!write(ch.put, ch.drop)) return say("my-scen-msg", FULL);
    undo = function () {
      if (!write(back == null ? {} : (function () { var o = {}; o[my.SC_KEY] = back; return o; })())) return say("my-scen-msg", FULL);
      render(false);
      say("my-scen-msg", "Put back " + esc(cur.name) + ".");
    };
    render(false);
    say("my-scen-msg", "Deleted " + esc(cur.name) + ". " + undoBtn(), true);
    var u = scen.querySelector("[data-undo]"); if (u) u.focus();
  });
  scen.addEventListener("submit", function (e) {
    var f = e.target.closest("[data-renf]");
    if (!f) return;
    e.preventDefault();
    var ch = my.renameScenario(read(), f.getAttribute("data-renf"), f.querySelector("input").value);
    if (ch.error) return say("my-scen-msg", esc(ch.error));
    if (!write(ch.put, ch.drop)) return say("my-scen-msg", FULL);
    renaming = null;
    render(false);
    say("my-scen-msg", "Renamed.");
  });
  // "Save as scenario" on a saved calculation above: a name box opens under it.
  $("my-saved-l").addEventListener("click", function (e) {
    var b = e.target.closest("[data-scen]"), x = e.target.closest("[data-sx]");
    if (x) { naming = null; renderSaved(read()); return; }
    if (!b) return;
    naming = b.getAttribute("data-scen");
    renderSaved(read());
    var f = $("my-saved-l").querySelector("[data-scenf] input");
    if (f) f.focus();
  });
  $("my-saved-l").addEventListener("submit", function (e) {
    var f = e.target.closest("[data-scenf]");
    if (!f) return;
    e.preventDefault();
    var store = read(), key = f.getAttribute("data-scenf"), s = my.saved(store, ui.tools).filter(function (z) { return z.key === key; })[0];
    if (!s) return render(false);
    var ch = my.addScenario(store, my.scenarioFrom(s, f.querySelector("input").value));
    if (ch.error) return say("my-saved-msg", esc(ch.error));
    if (!write(ch.put, ch.drop)) return say("my-saved-msg", FULL);
    naming = null;
    render(false);
    say("my-saved-msg", "Saved as a scenario. <a href=\"#my-scen\">See your scenarios</a>.");
  });

  function renderEmpty(store) {
    var st = my.migrate(store);
    var empty = !my.saved(store, null).length && !arr(store, "tb-fav").length && !arr(store, "tb-list").length &&
      !my.hasProfileData(st) && !trackerUsed(store) && !my.scenarios(store).length && store[my.AUDIT_KEY] == null;
    $("my-start").hidden = !empty;
  }
  // tools.json (names and links for saved calculations) is only needed once something is saved, so it is fetched
  // after the first paint, and not at all while the page shows the empty "nothing saved yet" state. The service
  // worker precaches it, so this still works offline.
  var wanted = null;
  function loadTools() {
    if (ui.tools) return Promise.resolve(ui.tools);
    if (wanted) return wanted;
    try {
      wanted = fetch(TB.base + "tools.json").then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
        wanted = null;
        if (j) { ui.tools = my.toolMap(j); render(true); }
        return ui.tools;
      }, function () { wanted = null; return null; });
    } catch (e) { wanted = null; return Promise.resolve(null); }
    return wanted;
  }
  function maybeTools() { if (!ui.tools && $("my-start").hidden) loadTools(); }
  function idle(f) { if (window.requestIdleCallback) requestIdleCallback(f, { timeout: 1500 }); else setTimeout(f, 200); }
  $("my-file").addEventListener("change", loadTools);
  // soft: leave alone any section that has the keyboard focus (a redraw from another tab mustn't move it).
  function render(soft) {
    sync();
    var store = read(), skip = function (id) { return soft && within(id); };
    if (!skip("my-profile")) renderProfiles();
    if (!skip("my-saved")) renderSaved(store);
    if (!skip("my-scen")) renderScen(store);
    if (!skip("my-favs")) renderFavs(store);
    if (!skip("my-breaks")) renderBreaks(store);
    if (!skip("my-tracker")) renderTracker(store);
    if (!skip("my-audit")) renderAudit(store);
    renderEmpty(store);
    if (!ui.tools) idle(maybeTools);
  }
  var later;
  addEventListener("storage", function (e) {
    if (e.key != null && !my.isOurs(e.key)) return;
    clearTimeout(later);
    later = setTimeout(function () { refreshList(); render(true); }, 150);
  });
  addEventListener("pageshow", function (e) { if (e.persisted) render(true); });
  render(false);
})();
