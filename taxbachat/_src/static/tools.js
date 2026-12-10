/* TaxBachat tools: the shared wiring for every calculator page built from _src/tools/.

   A tool's own script calls TB.tool({ calc: function (v) { ... return r; } }).

   v is what the form holds: numbers for amount fields (blank is 0, and v._given[id] says if it was typed),
   strings for text, date, select and segmented fields, true or false for checkboxes.

   r, the result (every key optional):
     empty    true while there is nothing to show yet; emptySub explains what to enter
     verdict  the headline, HTML; put the key figure in <em>
     sub      a line under it, HTML
     cmp      two or three boxes side by side: [{label, value, rows: [[k, v]], win, bar (0 to 1)}]
     rows     [[label, value]], a list of figures; numbers are shown as rupees
     table    {head: [...], rows: [[...]], foot: [...], cls} ; numbers are shown as rupees, pass strings for
              anything else ("7.1%", "2031"); a row can be {cls: "hi", cells: [...]} to stand out
     html     any other block, HTML (T.bars() makes a bar chart)
     hint     a note with an orange rule, HTML
     work     [[step, how, amount]] for "How we worked it out"; amount may be "" or a number
     notes    [HTML] small print
     n        {key: number} the figures tests check
     text     plain text for "Copy result" (made from the verdict and rows if absent)
     share    the WhatsApp message (made from the verdict if absent); the link is added
     csv      [[...]] rows for "Download CSV"
   Escape anything the user typed with TB.esc before putting it in HTML.

   Rows the user can add (UI.rep in Python): fields are named like amt_1, amt_2; T.list(v, "key") gives
   [{amt: ..., _i: 1}, ...] in the order shown. Saved values and shared links bring their rows back.

   Optional hooks: render(r, v, ctx) after the standard output is drawn; init(ctx) once at start;
   prepare(saved) before saved or shared values are filled in (to add rows they need). ctx.update() redraws. */
(function () {
  var TB = window.TB, D = document;
  var $ = function (id) { return D.getElementById(id); };
  var T = (TB.T = {});
  TB.calc = TB.calc || {};

  T.money = function (n) { return TB.inr(n, true); };
  T.short = function (n) { return TB.inr(n); };
  T.pct = function (x, d) {
    var p = x * 100, k = d == null ? (Math.abs(p - Math.round(p)) < 0.05 ? 0 : 1) : d;
    return p.toFixed(k).replace(/\.0+$/, "") + "%";
  };
  T.lakh = function (n) {
    var a = Math.abs(n), s = n < 0 ? "−" : "";
    if (a >= 1e7) return s + "₹" + +(a / 1e7).toFixed(2) + " crore";
    if (a >= 1e5) return s + "₹" + +(a / 1e5).toFixed(2) + " lakh";
    return s + T.money(a);
  };
  T.val = function (x) { return typeof x === "number" ? (x < 0 ? "−" + T.money(-x) : T.money(x)) : x == null ? "" : String(x); };
  T.dl = function (rows) {
    return rows.filter(Boolean).map(function (r) { return "<dt>" + r[0] + "</dt><dd>" + T.val(r[1]) + "</dd>"; }).join("");
  };
  T.table = function (t) {
    var cell = function (tag) { return function (c) { return "<" + tag + ">" + T.val(c) + "</" + tag + ">"; }; };
    var h = t.head ? "<thead><tr>" + t.head.map(cell("th")).join("") + "</tr></thead>" : "";
    var b = "<tbody>" + t.rows.map(function (r) {
      var c = Array.isArray(r) ? r : r.cells;
      return "<tr" + (r.cls ? ' class="' + r.cls + '"' : "") + ">" + c.map(cell("td")).join("") + "</tr>";
    }).join("") + "</tbody>";
    var f = t.foot ? "<tfoot><tr>" + t.foot.map(cell("td")).join("") + "</tr></tfoot>" : "";
    return '<div class="tscroll"><table class="tt' + (t.cls ? " " + t.cls : "") + '">' + h + b + f + "</table></div>";
  };
  // A bar chart: rows of [label, value, share from 0 to 1, optional class "win" | "acc" | "mu"].
  T.bars = function (rows) {
    return '<div class="bars">' + rows.map(function (r) {
      var w = Math.max(0, Math.min(1, +r[2] || 0)) * 100;
      return '<div class="' + (r[3] || "") + '"><span>' + r[0] + '</span><i><s style="width:' + w.toFixed(1) + '%"></s></i><b>' +
        T.val(r[1]) + "</b></div>";
    }).join("") + "</div>";
  };
  T.strip = function (h) { var d = D.createElement("div"); d.innerHTML = h || ""; return d.textContent.replace(/\s+/g, " ").trim(); };
  T.csv = function (rows, name) {
    var q = function (c) { c = c == null ? "" : String(c); return /[",\n]/.test(c) ? '"' + c.replace(/"/g, '""') + '"' : c; };
    var text = "﻿" + rows.map(function (r) { return r.map(q).join(","); }).join("\r\n");
    var a = D.createElement("a");
    a.href = URL.createObjectURL(new Blob([text], { type: "text/csv" }));
    a.download = name || "taxbachat.csv";
    D.body.appendChild(a); a.click(); a.remove();
  };
  T.data = function () { var el = $("tb-data"); return el ? JSON.parse(el.textContent) : null; };

  // Profile: facts many tools share (salary, age, rent...), kept in this browser. Fields marked data-p use it.
  var PK = "tb-profile";
  TB.profile = {
    get: function () { try { return JSON.parse(localStorage.getItem(PK) || "{}") || {}; } catch (e) { return {}; } },
    set: function (o) {
      var p = TB.profile.get();
      Object.keys(o).forEach(function (k) { if (o[k] === "" || o[k] == null) delete p[k]; else p[k] = o[k]; });
      try { localStorage.setItem(PK, JSON.stringify(p)); } catch (e) {}
      return p;
    }
  };
  T.favs = function () { try { return JSON.parse(localStorage.getItem("tb-fav") || "[]"); } catch (e) { return []; } };
  T.setFavs = function (a) { try { localStorage.setItem("tb-fav", JSON.stringify(a)); } catch (e) {} };

  // Repeatable rows: <fieldset data-rep="key"> with a <template> whose ids end in _{i}.
  function repIds(fs) {
    var t = fs.querySelector("template").innerHTML, out = [];
    t.replace(/(?:id|data-seg)="([A-Za-z0-9-]+)_\{i\}"/g, function (m, a) { out.push(a); return m; });
    return out;
  }
  function addRow(fs, i) {
    var box = fs.querySelector(".reprows"), max = +fs.getAttribute("data-max") || 30;
    if (i == null) {
      i = 0;
      box.querySelectorAll(".reprow").forEach(function (r) { i = Math.max(i, +r.getAttribute("data-i")); });
      i += 1;
    }
    if (box.querySelectorAll(".reprow").length >= max || box.querySelector('.reprow[data-i="' + i + '"]')) return null;
    var d = D.createElement("div");
    d.className = "reprow";
    d.setAttribute("data-i", i);
    d.innerHTML = '<p class="repn"><b>' + (fs.getAttribute("data-label") || "Row") + " " + i + "</b>" +
      '<button type="button" class="lnk repdel">Remove</button></p>' +
      fs.querySelector("template").innerHTML.replace(/\{i\}/g, i);
    box.appendChild(d);
    paintRows(fs);
    return d;
  }
  function paintRows(fs) {
    var rows = fs.querySelectorAll(".reprow"), min = +fs.getAttribute("data-min") || 1;
    rows.forEach(function (r, k) {
      r.querySelector(".repn b").textContent = (fs.getAttribute("data-label") || "Row") + " " + (k + 1);
      r.querySelector(".repdel").hidden = rows.length <= min;
    });
    var add = fs.querySelector(".repadd");
    if (add) add.hidden = rows.length >= (+fs.getAttribute("data-max") || 30);
  }
  function repSetup(form, start) {
    form.querySelectorAll("[data-rep]").forEach(function (fs) {
      fs.querySelector(".reprows").innerHTML = "";
      var ids = repIds(fs), want = {}, min = +fs.getAttribute("data-min") || 1;
      Object.keys(start || {}).forEach(function (k) {
        ids.forEach(function (a) { if (k.indexOf(a + "_") === 0 && /^\d+$/.test(k.slice(a.length + 1))) want[+k.slice(a.length + 1)] = 1; });
      });
      var idx = Object.keys(want).map(Number).sort(function (a, b) { return a - b; });
      for (var i = 1; idx.length < min; i++) if (!want[i]) { want[i] = 1; idx = Object.keys(want).map(Number).sort(function (a, b) { return a - b; }); }
      idx.forEach(function (i) { addRow(fs, i); });
    });
  }
  // For tests: make the rows that a set of values needs (clears what the rows held).
  T.setRows = function (values) { var f = $("tf"); if (f) repSetup(f, values || {}); };
  T.list = function (v, key) {
    var fs = D.querySelector('[data-rep="' + key + '"]');
    if (!fs) return [];
    var ids = repIds(fs), out = [];
    fs.querySelectorAll(".reprow").forEach(function (r) {
      var i = r.getAttribute("data-i"), o = { _i: +i };
      ids.forEach(function (a) { o[a] = v[a + "_" + i]; });
      out.push(o);
    });
    return out;
  };

  function fields(form) {
    var out = [];
    form.querySelectorAll("input[id],select[id],textarea[id]").forEach(function (el) { out.push({ id: el.id, el: el, kind: kindOf(el) }); });
    form.querySelectorAll(".seg[data-seg]").forEach(function (el) { out.push({ id: el.getAttribute("data-seg"), el: el, kind: "seg" }); });
    return out;
  }
  function kindOf(el) {
    if (el.type === "checkbox") return "chk";
    if (el.tagName === "SELECT") return "sel";
    if (el.tagName === "TEXTAREA") return "text";
    if (el.type === "date") return "date";
    return el.getAttribute("data-kind") || "num";
  }
  function segVal(el) {
    var b = el.querySelector('button[aria-pressed="true"]') || el.querySelector("button");
    return b ? b.getAttribute("data-v") : "";
  }
  function setSeg(el, v) {
    var hit = false;
    el.querySelectorAll("button").forEach(function (b) { if (b.getAttribute("data-v") === String(v)) hit = true; });
    if (!hit) return;
    el.querySelectorAll("button").forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === String(v)); });
  }
  // Raw values as strings, for saving and links.
  function raw(f) {
    if (f.kind === "seg") return segVal(f.el);
    if (f.kind === "chk") return f.el.checked ? "1" : "0";
    return f.el.value;
  }
  function def(f) {
    if (f.kind === "seg") { var b = f.el.querySelector("[data-default]") || f.el.querySelector("button"); return b ? b.getAttribute("data-v") : ""; }
    if (f.kind === "chk") return f.el.defaultChecked ? "1" : "0";
    if (f.kind === "sel") { var o = f.el.querySelector("option[selected]") || f.el.options[0]; return o ? o.value : ""; }
    return f.el.defaultValue || "";
  }
  function put(f, v) {
    if (v == null) return;
    if (f.kind === "seg") setSeg(f.el, v);
    else if (f.kind === "chk") f.el.checked = v === true || v === "1" || v === "true";
    else if (f.kind === "num" && v !== "" && !isNaN(+v) && !f.el.hasAttribute("data-dec")) f.el.value = (+v).toLocaleString("en-IN");
    else f.el.value = v;
  }
  T.read = function (form) {
    var v = { _given: {} };
    fields(form).forEach(function (f) {
      var r = raw(f);
      if (f.kind === "num") {
        v[f.id] = TB.tax.parse(r, { dec: f.el.hasAttribute("data-dec"), neg: f.el.hasAttribute("data-neg") });
        v._given[f.id] = String(r).trim() !== "";
      } else if (f.kind === "chk") v[f.id] = f.el.checked;
      else v[f.id] = r;
    });
    return v;
  };

  TB.tool = function (cfg) {
    var form = $("tf");
    if (!form) return;
    var slug = form.getAttribute("data-tool"), key = "tb-t-" + slug;
    var emptyText = ($("tv") || {}).innerHTML || "";
    var ctx = { slug: slug, form: form, last: null, v: null, update: function () { run(); } };
    TB.calc[slug] = cfg.calc;
    document.addEventListener("tb-year", function () { run(); });

    function run() {
      var v = T.read(form), r;
      try { r = cfg.calc(v) || { empty: true }; } catch (e) { console.error(e); r = { empty: true, emptySub: "Something went wrong with these numbers." }; }
      ctx.v = v; ctx.last = r;
      paint(r);
      if (cfg.render) cfg.render(r, v, ctx);
      save(r);
    }

    function paint(r) {
      var vEl = $("tv"), sub = $("tsub"), on = !r.empty;
      if (vEl) vEl.innerHTML = on ? r.verdict || "" : emptyText;
      if (sub) sub.innerHTML = on ? r.sub || "" : r.emptySub || "";
      var slot = function (id, show, html) { var el = $(id); if (!el) return; el.hidden = !show; if (show) el.innerHTML = html; };
      slot("tcmp", on && r.cmp, on && r.cmp ? r.cmp.map(function (b) {
        return '<div class="' + (b.win ? "win" : "") + '"><small>' + b.label + "</small><b>" + T.val(b.value) + "</b>" +
          (b.bar != null ? '<div class="bar2"><i style="width:' + Math.max(0, Math.min(1, b.bar)) * 100 + '%"></i></div>' : "") +
          (b.rows ? "<dl>" + T.dl(b.rows) + "</dl>" : "") + "</div>";
      }).join("") : "");
      var c = $("tcmp"); if (c && r.cmp) c.className = "cmp2" + (r.cmp.length === 3 ? " three" : "");
      slot("trows", on && r.rows && r.rows.length, on && r.rows ? T.dl(r.rows) : "");
      slot("ttable", on && r.table, on && r.table ? T.table(r.table) : "");
      slot("tx", on && r.html, on ? r.html || "" : "");
      slot("thint", on && r.hint, on ? r.hint || "" : "");
      var w = $("tworkw");
      if (w) {
        w.hidden = !(on && r.work && r.work.length);
        if (!w.hidden) $("twork").innerHTML = r.work.map(function (s) {
          return "<li><b>" + s[0] + "</b>" + (s[1] ? "<span>" + s[1] + "</span>" : "") + (s[2] !== "" && s[2] != null ? "<em>" + T.val(s[2]) + "</em>" : "") + "</li>";
        }).join("");
      }
      slot("tnotes", on && r.notes && r.notes.length, on && r.notes ? r.notes.map(function (n) { return "<p>" + n + "</p>"; }).join("") : "");
      ["tcopy", "twa", "tlink", "tprint"].forEach(function (id) { var b = $(id); if (b) b.disabled = !on; });
      var csv = $("tcsv"); if (csv) csv.hidden = !(on && r.csv);
    }

    var timer;
    function save(r) {
      clearTimeout(timer);
      timer = setTimeout(function () {
        try {
          var vals = {}, any = false;
          fields(form).forEach(function (f) {
            if (f.el.hasAttribute("data-nosave")) return;
            var x = raw(f); vals[f.id] = x;
            if (x !== def(f)) any = true;
          });
          if (!any) { localStorage.removeItem(key); return; }
          localStorage.setItem(key, JSON.stringify({ v: vals, at: Date.now(), name: D.querySelector("h1").textContent,
            summary: r.empty ? "" : T.strip(r.verdict) }));
          var ix = JSON.parse(localStorage.getItem("tb-t-index") || "[]").filter(function (s) { return s !== slug; });
          ix.unshift(slug);
          localStorage.setItem("tb-t-index", JSON.stringify(ix.slice(0, 60)));
        } catch (e) {}
      }, 400);
    }

    function link() {
      var p = [];
      fields(form).forEach(function (f) {
        if (f.el.hasAttribute("data-noshare")) return;
        var x = raw(f);
        if (x !== def(f)) p.push(encodeURIComponent(f.id) + "=" + encodeURIComponent(f.kind === "num" ? String(TB.tax.parse(x, { dec: f.el.hasAttribute("data-dec"), neg: f.el.hasAttribute("data-neg") })) : x));
      });
      return TB.site + "/" + slug + "/" + (p.length ? "?" + p.join("&") : "");
    }
    T.link = link;
    function text(r) {
      if (r.text) return r.text + "\n\n" + link();
      var L = [T.strip(r.verdict)];
      if (r.sub) L.push(T.strip(r.sub));
      (r.rows || []).filter(Boolean).forEach(function (x) { L.push(T.strip(x[0]) + ": " + T.strip(T.val(x[1]))); });
      L.push("", "From TaxBachat: " + link());
      return L.join("\n");
    }

    // Values: a shared link first, then what this browser saved, then the profile, then the defaults.
    var P = new URLSearchParams(location.search), F = fields(form), byId = {}, pre = [];
    F.forEach(function (f) { byId[f.id] = f; });
    form.querySelectorAll("[data-rep]").forEach(function (fs) { pre = pre.concat(repIds(fs)); });
    var known = function (k) {
      return byId[k] || pre.some(function (a) { return k.indexOf(a + "_") === 0 && /^\d+$/.test(k.slice(a.length + 1)); });
    };
    var shared = {}, hasShared = false;
    P.forEach(function (x, k) { if (known(k)) { shared[k] = x; hasShared = true; } });
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(key) || "null"); } catch (e) {}
    var start = hasShared ? shared : saved && saved.v;
    repSetup(form, start || {});
    if (cfg.prepare) cfg.prepare(start || {}, ctx);
    F = fields(form); F.forEach(function (f) { byId[f.id] = f; });
    if (start) Object.keys(start).forEach(function (k) { if (byId[k]) put(byId[k], start[k]); });
    else {
      var pr = TB.profile.get();
      F.forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk && pr[pk] != null && pr[pk] !== "") put(f, pr[pk]); });
    }
    if (hasShared) history.replaceState(null, "", location.pathname + location.hash);
    form.querySelectorAll("details").forEach(function (d) {
      if (d.querySelector("input,select,textarea") && fields(d).some(function (f) { var x = raw(f); return x !== def(f); })) d.open = true;
    });

    form.addEventListener("input", run);
    form.addEventListener("change", run);
    form.addEventListener("click", function (e) {
      var add = e.target.closest(".repadd"), del = e.target.closest(".repdel");
      if (add || del) {
        e.preventDefault();
        var fs = (add || del).closest("[data-rep]");
        if (add) { var row = addRow(fs); if (row) { var f1 = row.querySelector("input,select,textarea"); if (f1) f1.focus(); } }
        else { del.closest(".reprow").remove(); paintRows(fs); }
        run();
        return;
      }
      var b = e.target.closest(".seg button");
      if (!b || !form.contains(b)) return;
      e.preventDefault();
      setSeg(b.parentNode, b.getAttribute("data-v"));
      run();
    });
    form.addEventListener("focusout", function (e) {
      var el = e.target;
      if (el.tagName !== "INPUT" || kindOf(el) !== "num" || el.hasAttribute("data-dec") || !el.value.trim()) return;
      var n = TB.tax.parse(el.value, { neg: el.hasAttribute("data-neg") });
      if (n || /^[\s0₹,]*$/.test(el.value)) el.value = (n < 0 ? "-" : "") + Math.abs(n).toLocaleString("en-IN");
    });
    var reset = $("treset");
    if (reset) reset.addEventListener("click", function (e) {
      e.preventDefault();
      repSetup(form, {});
      fields(form).forEach(function (f) { put(f, def(f)); if (f.kind !== "seg" && f.kind !== "chk" && f.kind !== "sel") f.el.value = def(f); });
      try { localStorage.removeItem(key); } catch (x) {}
      if (cfg.reset) cfg.reset(ctx);
      run();
    });
    var keep = $("tkeep");
    if (keep) {
      keep.hidden = !form.querySelector("[data-p]");
      keep.addEventListener("click", function (e) {
        e.preventDefault();
        var o = {};
        fields(form).forEach(function (f) { var pk = f.el.getAttribute("data-p"); if (pk) o[pk] = raw(f); });
        TB.profile.set(o);
        var was = keep.textContent; keep.textContent = "Saved to your profile";
        setTimeout(function () { keep.textContent = was; }, 1600);
      });
    }
    var on = function (id, fn) { var b = $(id); if (b) b.addEventListener("click", function (e) { e.preventDefault(); if (ctx.last && !ctx.last.empty) fn(b); }); };
    on("tcopy", function (b) { TB.copyText(text(ctx.last), b); });
    on("tlink", function (b) { TB.copyText(link(), b); });
    on("twa", function () { var r = ctx.last; TB.whatsapp((r.share || T.strip(r.verdict)) + " " + link()); });
    on("tprint", function () { window.print(); });
    on("tcsv", function () { if (ctx.last.csv) T.csv(ctx.last.csv, slug + ".csv"); });
    var fav = $("tfav");
    if (fav) {
      var paintFav = function () { var x = T.favs().indexOf(slug) >= 0; fav.setAttribute("aria-pressed", x); fav.lastChild.textContent = x ? "In your favourites" : "Add to favourites"; };
      fav.addEventListener("click", function () {
        var a = T.favs(), i = a.indexOf(slug);
        if (i >= 0) a.splice(i, 1); else a.unshift(slug);
        T.setFavs(a); paintFav();
      });
      paintFav();
    }
    window.addEventListener("beforeprint", function () { var w = $("tworkw"); if (w && !w.hidden) w.open = true; });
    if (cfg.init) cfg.init(ctx);
    run();
    return ctx;
  };
})();
