/* Year-end planner, 31 March (tools/year_end_planner.py): the dated actions left for you before the tax year ends.
   Every date and line comes from the tax calendar rows the page carries (TB.T.data().rows); this only picks the rows
   that apply to the regime, income and "done" boxes, sorts them, marks the ones already behind today's date in India,
   and builds the printable list and the .ics file (TB.ics). No date, rate or limit is typed here. */
(function () {
  var T = TB.T, esc = TB.esc, D = T.data() || { rows: {} }, R = D.rows, SLUG = "year-end-31-march-planner";
  var MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function words(iso) { var p = String(iso).split("-"); return +p[2] + " " + MN[+p[1] - 1] + " " + p[0]; }
  var last = [];

  function calc(v) {
    var inc = v.sal || v.biz || v.pres || v.cg || v.oth;
    if (!inc && !v.lastnot && !v.lastfix && !v.leftout)
      return { empty: true, emptySub: "Choose your regime and tick your income to see your dated actions." };
    var today = v._today || TB.todayIST(), oldOk = v.regime !== "new", unsure = v.regime === "unsure";
    var cut = /^\d{4}-\d{2}-\d{2}$/.test(String(v.cutoff || "")) ? v.cutoff : "";
    var A = [];
    function add(id, note, iso) {
      var r = R[id];
      if (!r) return;
      A.push({ id: id, iso: iso || r.iso, approx: iso ? false : r.approx, title: r.title, what: r.what, status: r.status,
        href: r.href, label: r.label, note: note || "" });
    }
    if (v.lastnot) add("belated-ay2627", "If this date has passed, the late return is closed: an updated return may still be open.");
    if (v.sal && oldOk && !v.proofdone)
      add("proofs-2027", (cut ? "Your employer’s date." : "Add your employer’s date for the exact day.") + (unsure ? " Only if you pick the old regime." : ""), cut);
    if ((v.biz || v.pres || v.cg || v.oth) && !v.advdone)
      add("adv4-2027", v.pres ? "On the presumptive scheme, all of the year’s advance tax is due by this one date." : "");
    if (oldOk && !v.invdone && inc) add("mar31-80c", unsure ? "Only if you pick the old regime: deductions don’t count in the new one." : "");
    if (v.cg && !v.gaindone) add("mar31-harvest", "");
    if (v.biz) add("mar31-msme", "");
    if (v.lastfix) add("revised-ay2627", "");
    if (v.sal) add("apr1-forms", "Just after the year ends.");
    A.sort(function (a, b) { return a.iso < b.iso ? -1 : a.iso > b.iso ? 1 : 0; });

    var open = A.filter(function (a) { return a.iso >= today; }), gone = A.filter(function (a) { return a.iso < today; });
    function li(a, past) {
      var dl = Math.round((Date.parse(a.iso + "T00:00:00Z") - Date.parse(today + "T00:00:00Z")) / 864e5);
      var when = past ? "passed" : dl === 0 ? "today" : dl + " day" + (dl === 1 ? "" : "s") + " left";
      return "<li><span class=\"yp-d\">" + esc(words(a.iso)) + (a.approx ? " (usual date)" : "") + "</span>: " + esc(a.title) +
        " <small>" + esc(a.what) + (a.note ? " " + esc(a.note) : "") + " " + esc(a.status) + "; " + when + ". " +
        "<a href=\"" + TB.base + a.href + "\">" + esc(a.label) + "</a></small></li>";
    }
    var who = String(v.who || "").trim();
    var o = { n: { open: open.length, passed: gone.length, ids: open.map(function (a) { return a.id; }).join(",") } };
    if (open.length) {
      o.verdict = "<em>" + open.length + "</em> dated action" + (open.length === 1 ? "" : "s") + " left for you";
      o.sub = "Next: " + esc(open[0].title) + ", " + esc(words(open[0].iso)) + (open[0].approx ? " (usual date: confirm it)" : "") + ".";
    } else if (gone.length) {
      o.verdict = "The dates on your list have passed";
      o.sub = "See the routes still open below each one.";
    } else {
      o.verdict = "No dated action left on these answers";
      o.sub = oldOk ? "What you ticked is done. Keep the proofs for your return." : "In the new regime, tax-saving investments and proofs don’t count; nothing else dated applies to what you ticked.";
    }
    var h = "";
    if (open.length) h += "<p><b>Your list" + (who ? " for " + esc(who) : "") + "</b></p><ol class=\"yp-l\">" + open.map(function (a) { return li(a, false); }).join("") + "</ol>";
    if (gone.length) h += "<p class=\"yp-p\"><b>Already passed</b></p><ul class=\"yp-l yp-p\">" + gone.map(function (a) { return li(a, true); }).join("") + "</ul>";
    if (open.length) h += "<p class=\"yp-b\"><button type=\"button\" class=\"btn\" id=\"yp-ics\">Add these dates to your calendar (.ics)</button>" +
      " <button type=\"button\" class=\"btn ghost\" id=\"yp-print\">Print the list</button></p>";
    o.html = h;
    last = open.filter(function (a) { return !a.approx; }).map(function (a) {
      return { iso: a.iso, slug: SLUG, name: a.title, line: a.what };
    });
    var nx = [];
    if (v.leftout || v.lastnot) nx.push("Income left out, or a late return no longer possible: an <a href=\"" + TB.base + "updated-return-calculator/\">updated return</a> may still be open, with extra tax. The calculator gives the window.");
    if (oldOk && !v.invdone && inc) nx.push("Work out the room left in each deduction on the <a href=\"" + TB.base + "march-tax-saver/\">March tax saver</a>; buy only what suits you anyway.");
    nx.push("Every other deadline is on the <a href=\"" + TB.base + "calendar/\">tax calendar</a>.");
    o.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    o.notes = ["Information, not advice. Dates from the site’s tax calendar, each with its source; a “usual” date or your employer’s date can change.",
      "Days left are counted from today’s date in India."];
    o.csv = [["Date", "Action", "What to do", "Status"]].concat(A.map(function (a) { return [a.iso, a.title, a.what + (a.note ? " " + a.note : ""), a.iso < today ? "passed" : a.status]; }));
    o.share = open.length ? "I have " + open.length + " tax action" + (open.length === 1 ? "" : "s") + " left before the year ends." : "I checked my year-end tax actions.";
    return o;
  }

  TB.calc[SLUG] = calc;
  TB.tool({
    calc: calc,
    init: function () {
      document.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest("#yp-ics, #yp-print") : null;
        if (!b) return;
        if (b.id === "yp-ics") { if (last.length) TB.ics(last, "year-end-tax-actions-" + (D.year || "") + ".ics"); }
        else window.print();
      });
    }
  });
})();
