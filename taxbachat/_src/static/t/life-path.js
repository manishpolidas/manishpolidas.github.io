/* Shared script of every life-path page (tools/life_path.py builds the page; MAINTAINING.md "How to add a path page").
   A path page is a few easy questions and one dated checklist, in order, with only the steps that apply. The steps are
   page data (TB.T.data().steps, from tools/<path>.py). This file picks them, dates and sorts them, keeps the ticks in
   this browser and builds the calendar file. It holds no rule, rate or limit.
   A page that needs a sum or a derived answer adds a hook, loaded before this file:
     TB.path["slug"] = function (v, U, D) -> { empty, emptySub } or { vals, verdict, sub, rows, hint, notes, next, n }
   `vals` joins the answers: a step can test it (when), date by it (at) and carry it in a link (q). */
(function () {
  var T = TB.T, esc = TB.esc, D = T.data() || { steps: [] }, SLUG = D.slug, KEY = "tb-path-" + SLUG;
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var shown = [];   // the steps on the page now, for the ticks and the calendar file

  // ---- dates, as "YYYY-MM-DD"; hooks get these as U
  var U = {
    ok: function (s) {
      var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
      var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
      return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3];
    },
    num: function (s) { return Math.round(Date.parse(s + "T00:00:00Z") / 864e5); },
    add: function (s, n) { return new Date((U.num(s) + n) * 864e5).toISOString().slice(0, 10); },
    addMonths: function (s, n) {   // the same day n months on, or the last day of a shorter month
      var y = +s.slice(0, 4), m = +s.slice(5, 7) - 1 + n, d = +s.slice(8), last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
      return new Date(Date.UTC(y, m, Math.min(d, last))).toISOString().slice(0, 10);
    },
    words: function (s) { return +s.slice(8) + " " + MN[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); },
    month: function (s) { return MN[+s.slice(5, 7) - 1] + " " + s.slice(0, 4); },
    taxYear: function (s) { return +s.slice(0, 4) - (+s.slice(5, 7) < 4 ? 1 : 0); },   // first calendar year of the tax year
    tyWords: function (y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); },
    today: function () { return TB.todayIST(); },
    // The date a tax year's return is still open to: the due date, or the late date once that has passed. null: not in the calendar, or all passed.
    returnBy: function (y, biz, today) {
      var r = (D.returns || {})[y]; if (!r) return null;
      var due = biz ? r.biz : r.sal;
      return due >= today ? { iso: due, late: false } : r.late >= today ? { iso: r.late, late: true } : null;
    }
  };

  // when: {field: want}, all must hold; a list of them, any may hold. want: true, false, a value, a list of values, "given" (above 0 or not blank), "!value".
  function fits(when, v) {
    if (!when) return true;
    if (Array.isArray(when)) return when.some(function (w) { return fits(w, v); });
    return Object.keys(when).every(function (k) {
      var w = when[k], x = v[k];
      if (Array.isArray(w)) return w.indexOf(x) >= 0;
      if (w === true || w === false) return !!x === w;
      if (w === "given") return typeof x === "number" ? x > 0 : !!x;
      if (typeof w === "string" && w.charAt(0) === "!") return x !== w.slice(1);
      return x === w;
    });
  }
  // {name} in a step's words is an answer or a hook value.
  function fill(s, v) { return String(s || "").replace(/\{(\w+)\}/g, function (m, k) { return v[k] == null ? "" : String(v[k]); }); }
  // q: {field on the target page: "$answer" or a fixed value}. Blank answers are left out, so the other page keeps its own default.
  function href(st, v) {
    var q = [], o = st.q || {};
    Object.keys(o).forEach(function (k) {
      var x = String(o[k]).charAt(0) === "$" ? v[String(o[k]).slice(1)] : o[k];
      if (x == null || x === "" || x === false || x === 0) return;
      q.push(encodeURIComponent(k) + "=" + encodeURIComponent(x === true ? "true" : x));
    });
    return TB.base + st.to[0] + "/" + (q.length ? "?" + q.join("&") : "");
  }

  function build(v, today) {
    var base = v[D.base], prev = base, L = [];
    D.steps.forEach(function (st, i) {
      if (!fits(st.when, v)) return;
      var at = st.at || {}, iso = at.iso || (at.val ? v[at.val] : at.days != null ? U.add(at.from ? v[at.from] : base, at.days) : "");
      if (!U.ok(iso)) iso = "";
      var sort = iso || prev; prev = sort;   // a step with no date stays after the one before it
      var s = { id: st.id, i: i, sort: sort, iso: iso, law: !!st.law, t: fill(st.t, v), d: fill(st.d, v), href: st.to ? href(st, v) : "", slug: st.to ? st.to[0] : SLUG, label: st.to ? st.to[1] : "" };
      s.past = !!iso && iso < today;
      s.cal = !!iso && !s.past && !st.say;   // goes in the calendar file
      s.say = st.say || (!iso ? "" : s.law ? (s.past ? "This date has passed: " + U.words(iso) : "By " + U.words(iso) + ", a fixed date") : s.past ? st.gone || D.now : "Around " + U.words(iso));
      L.push(s);
    });
    L.sort(function (a, b) { return a.sort < b.sort ? -1 : a.sort > b.sort ? 1 : a.i - b.i; });
    return L;
  }
  function band(s, base) {
    var n = U.num(s.sort) - U.num(base), B = D.bands;
    for (var i = 0; i < B.length; i++) if (B[i][0] == null || n <= B[i][0]) return B[i][1];
    return B[B.length - 1][1];
  }

  function calc(v) {
    var no = function (s) { shown = []; return { empty: true, emptySub: s, n: { steps: 0, ids: "", dates: "" } }; };
    var base = v[D.base], today = v._today || U.today();
    if (!base) return no(D.ask);
    if (!U.ok(base)) return no("Check the date.");
    var h = TB.path && TB.path[SLUG] ? TB.path[SLUG](v, U, D, today) : {};
    if (h.empty) return no(h.emptySub);
    var V = {}; [v, h.vals || {}].forEach(function (o) { Object.keys(o).forEach(function (k) { V[k] = o[k]; }); });
    var L = shown = build(V, today), last = "", open = false, html = '<p class="lp-p"><span id="lp-n"></span> <button type="button" class="lnk" id="lp-clear" hidden>Clear my ticks</button></p>';
    L.forEach(function (s) {
      var b = band(s, base);
      if (b !== last) { html += (open ? "</ul>" : "") + "<h3>" + esc(b) + '</h3><ul class="lp-l">'; last = b; open = true; }
      html += '<li data-lp="' + esc(s.id) + '"><label><input type="checkbox"><b>' + esc(s.t) + "</b></label>" + (s.say ? '<span class="lp-d">' + esc(s.say) + "</span>" : "") +
        (s.d ? "<p>" + esc(s.d) + "</p>" : "") + (s.href ? '<p><a href="' + esc(s.href) + '">' + esc(s.label) + "</a></p>" : "") + "</li>";
    });
    if (open) html += "</ul>";
    if (L.some(function (s) { return s.cal; })) html += '<p class="lp-b"><button type="button" class="btn ghost" id="lp-ics">Add the dates to my calendar (.ics)</button></p>';
    var fixed = L.some(function (s) { return s.law; });
    var o = {
      verdict: h.verdict || "<em>" + L.length + " steps</em>, one at a time", sub: h.sub || D.sub, rows: h.rows, hint: h.hint, html: html, next: h.next,
      notes: (h.notes || []).concat([(fixed ? "Only a date marked “fixed” is a legal last date. The others are" : "The dates are") + " our suggestion, to spread the work out. Change them to suit you.",
        "Your answers and ticks stay in this browser. The calendar file has no names in it, and leaves out what you have ticked."]),
      n: { steps: L.length, ids: L.map(function (s) { return s.id; }).join(","), dates: L.map(function (s) { return s.id + ":" + (s.cal ? s.iso : ""); }).join(",") },
      csv: [["When", "Step", "What to do", "Page"]].concat(L.map(function (s) { return [s.say, s.t, s.d, s.slug === SLUG ? "" : TB.site + "/" + s.slug + "/"]; })),
      share: D.share
    };
    Object.keys(h.n || {}).forEach(function (k) { o.n[k] = h.n[k]; });
    o.text = [T.strip(o.verdict), T.strip(o.sub || ""), ""].concat(L.map(function (s) { return "[ ] " + s.t + (s.say ? " (" + s.say + ")" : ""); })).join("\n");
    return o;
  }

  // ---- ticks: only step ids, only in this browser
  function ticks() { try { var o = JSON.parse(localStorage.getItem(KEY) || "{}"); return o && typeof o === "object" && !Array.isArray(o) ? o : {}; } catch (e) { return {}; } }
  function keep(o) {
    try { if (Object.keys(o).length) localStorage.setItem(KEY, JSON.stringify(o)); else localStorage.removeItem(KEY); }
    catch (e) { if (TB.fullNotice) TB.fullNotice(e); }
  }
  function paint() {
    var tk = ticks(), n = 0, all = document.querySelectorAll("#tx li[data-lp]");
    all.forEach(function (li) {
      var on = !!tk[li.getAttribute("data-lp")];
      li.classList.toggle("done", on); li.querySelector("input").checked = on; if (on) n++;
    });
    var p = document.getElementById("lp-n"), c = document.getElementById("lp-clear");
    if (p) p.textContent = n ? n + " of " + all.length + " done." : "Tick a step when it is done.";
    if (c) c.hidden = !Object.keys(tk).length;
  }

  // ---- calendar file: TB.icsText calls every event a last day, so a suggested date is reworded, and each event gets its own id
  function icsText(L) {
    var k = -1;
    return TB.icsText(L.map(function (s) { return { iso: s.iso, slug: s.slug, name: s.t, line: s.d + (s.law ? "" : " A suggested date, not a legal one.") }; }))
      .replace(/\r\n /g, "").split("\r\n").map(function (l) {
        if (l === "BEGIN:VEVENT") k++;
        var s = L[k];
        if (l.indexOf("UID:") === 0) l = "UID:" + SLUG + "-" + s.id + "@taxbachat";
        if (s && !s.law) l = l.replace("SUMMARY:Last day: ", "SUMMARY:").replace(/^(DESCRIPTION:.*) is due in a week$/, "$1: in a week").replace(/^(DESCRIPTION:.*) is due tomorrow$/, "$1: tomorrow");
        return TB.icsFold(l);
      }).join("\r\n");
  }
  function ics() { var tk = ticks(); return icsText(shown.filter(function (s) { return s.cal && !tk[s.id]; })); }

  TB.lifePath = { util: U, ics: ics, key: KEY };
  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    render: paint,
    reset: function () { keep({}); },   // "Start again" clears the ticks too
    init: function () {
      document.addEventListener("change", function (e) {
        var li = e.target.closest && e.target.closest("#tx li[data-lp]"); if (!li) return;
        var tk = ticks(), id = li.getAttribute("data-lp");
        if (e.target.checked) tk[id] = 1; else delete tk[id];
        keep(tk); paint();
      });
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("#lp-clear, #lp-ics"); if (!b) return;
        if (b.id === "lp-clear") { keep({}); paint(); return; }
        var a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([ics()], { type: "text/calendar" }));
        a.download = SLUG + ".ics"; document.body.appendChild(a); a.click(); a.remove();
      });
      window.addEventListener("storage", function (e) { if (e.key === null || e.key === KEY) paint(); });
    }
  });
})();
