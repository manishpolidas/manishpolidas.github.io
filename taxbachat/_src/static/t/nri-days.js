/* India days tracker: trips in, days in India for each tax year, running totals against 182, 120 and 60. */
(function () {
  var N = TB.nri;
  var SLUG = "india-days-tracker";

  function calc(v) {
    var rows = N.rows(v, ["arr", "dep"]).filter(function (r) { return N.txt(r.arr) || N.txt(r.dep); });
    if (!rows.length) return { empty: true, emptySub: "Add the dates you arrived in India and left it, one row for each trip." };
    var asof = N.dn(v.asof), noarr = v.count === "noarr";
    var trips = [];
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i], a = N.dn(r.arr), d = N.dn(r.dep), k = "Trip " + (i + 1);
      if (a == null) return { empty: true, emptySub: k + " has no arrival date. Enter the date you landed in India." };
      if (d == null) {
        if (asof == null) return { empty: true, emptySub: k + " has no departure date. If you are still in India, enter today’s date in “Count up to” above." };
        d = asof;
      }
      if (d < a && !N.dn(r.dep)) return { empty: true, emptySub: k + " has no departure date, so it is counted up to the “Count up to” date (" + N.words(d) + "), which is before the arrival date (" + N.words(a) + "). Move the “Count up to” date later, or enter the departure date." };
      if (d < a) return { empty: true, emptySub: k + ": the departure date (" + N.words(d) + ") is before the arrival date (" + N.words(a) + ")." };
      trips.push({ n: i + 1, a: a, d: d, open: !N.dn(r.dep) });
    }
    var sorted = trips.slice().sort(function (x, y) { return x.a - y.a || x.d - y.d; });
    for (var j = 1; j < sorted.length; j++) {
      if (sorted[j].a < sorted[j - 1].d) return { empty: true, emptySub: "Trip " + sorted[j - 1].n + " and trip " + sorted[j].n + " overlap: you can’t arrive on " + N.words(sorted[j].a) + " while still in India from the earlier trip, which ends " + N.words(sorted[j - 1].d) + "." };
    }
    // days counted, per trip, without counting a day twice
    var seen = {}, byYear = {}, perTrip = [];
    sorted.forEach(function (t) {
      var start = noarr && t.d > t.a ? t.a + 1 : t.a, mine = {};
      for (var x = start; x <= t.d; x++) {
        if (seen[x]) continue;
        seen[x] = 1;
        var y = N.ty(x);
        byYear[y] = (byYear[y] || 0) + 1;
        (mine[y] = mine[y] || []).push(x);
      }
      perTrip.push({ t: t, mine: mine });
    });
    var firstY = N.ty(sorted[0].a), focus = N.whole(v.year) || 2026;
    var lastY = Math.max(N.ty(sorted[sorted.length - 1].d), focus);
    firstY = Math.min(firstY, focus);
    if (lastY - firstY > 15) return { empty: true, emptySub: "Your trips span more than 15 tax years. Enter the recent ones: only the last ten years matter for residence." };
    var kind = v.kind, sit = v.sit, inc = N.num(v.inc);
    var table = [], csv = [["Tax year", "Days in India", "Days in the four years before", "182 days", "Shorter test", "Resident by days?"]];
    var yrs = {};
    for (var y = firstY; y <= lastY; y++) {
      var dd = byYear[y] || 0, p4 = 0, p7 = 0;
      for (var q = 1; q <= 7; q++) { var z = byYear[y - q] || 0; if (q <= 4) p4 += z; p7 += z; }
      var c = N.classify({ kind: kind, sit: sit, days: dd, prev4: p4, prev7: p7, nr10: 0, inc: inc, taxElse: v.else === "yes" });
      yrs[y] = { days: dd, p4: p4, c: c };
      var alt = c.tests[1];
      var row = { cls: y === focus ? "hi" : "", cells: [N.tyName(y) + (y === focus ? " (selected)" : ""), dd + "", p4 + "",
        dd >= 182 ? "Met" : "No", alt.na ? "n/a" : (alt.ok ? "Met" : "No"), c.resident ? (c.via === "deemed" ? "Yes, deemed" : "Yes") : "No"] };
      table.push(row);
      csv.push([N.tyName(y), dd, p4, row.cells[3], row.cells[4], row.cells[5]]);
    }
    var f = yrs[focus], fc = f.c, alt2 = fc.tests[1];
    // headroom: most days that keep you non-resident in the selected year
    var limit = 181;
    if (!alt2.na && f.p4 >= 365) limit = Math.min(limit, alt2.thr - 1);
    if (fc.kind === "citizen" && fc.hi && v.else !== "yes") limit = -1;
    var left = limit - f.days;
    // running totals in the selected year
    var run = 0, runRows = [], dayList = [];
    perTrip.forEach(function (pt) {
      var list = pt.mine[focus] || [];
      if (!list.length) return;
      run += list.length;
      list.forEach(function (x) { dayList.push(x); });
      var band = run >= 182 ? "182 or more" : run >= 120 ? "120 to 181" : run >= 60 ? "60 to 119" : "Under 60";
      runRows.push([N.short(pt.t.a) + " to " + N.short(pt.t.d) + (pt.t.open ? " (still here)" : ""), list.length + "", run + "", band]);
    });
    dayList.sort(function (a, b) { return a - b; });
    var cross = function (n) { return dayList.length >= n ? N.words(dayList[n - 1]) : "not reached"; };
    var yname = N.tyName(focus);
    var verdict, sub;
    if (fc.via === "deemed") {
      verdict = "You have spent <em>" + N.d(f.days) + "</em> in India in " + yname;
      sub = "Days do not protect you: as a citizen with Indian income over ₹15 lakh and no other country taxing you, you are deemed resident (as RNOR) whatever your days.";
    } else {
      verdict = "You have spent <em>" + N.d(f.days) + "</em> in India in " + yname;
      if (left < 0) sub = fc.resident ? "That already makes you resident for " + yname + ": you are " + N.d(-left) + " over the limit." : "You are non-resident on days alone.";
      else sub = "You can spend " + N.d(left) + " more in " + yname + " and stay non-resident: the limit is " + limit + " days" +
        (limit === 181 ? "." : ", because you had " + f.p4 + " days in the four years before.");
      if (asofOK(asof, focus) && left >= 0) {
        var cal = N.tyEnd(focus) - asof;
        if (cal < left) sub += " There are only " + N.d(cal) + " left in the tax year, so you cannot cross it.";
      }
    }
    var hint = fc.notes.length ? fc.notes.join(" ") : (noarr ? "Counting: arrival day not counted, departure day counted. Tribunals have held that the arrival day is excluded, but no rule says so; the cautious count includes both." : "");
    var work = [["How days are counted", "", noarr ? "Departure day yes, arrival day no" : "Arrival and departure days both"]];
    perTrip.forEach(function (pt) {
      var parts = Object.keys(pt.mine).sort().map(function (y) { return pt.mine[y].length + " in " + N.tyName(+y); });
      work.push(["Trip " + pt.t.n + ": " + N.short(pt.t.a) + " to " + N.short(pt.t.d), "", parts.join(", ") || "0 days"]);
    });
    work.push([yname + " total", "", f.days + " days"], ["Four years before " + yname, "Years before your first trip count as 0", f.p4 + " days"]);
    return {
      verdict: verdict, sub: sub, hint: hint,
      cmp: [{ label: "182 days reached on", value: cross(182) }, { label: "120 days reached on", value: cross(120) }, { label: "60 days reached on", value: cross(60) }],
      table: { head: ["Tax year", "Days in India", "Four years before", "182 days", "Shorter test", "Resident by days?"], rows: table },
      html: runRows.length ? "<h3 class=\"nri-sub\">Running total in " + yname + "</h3>" + TB.T.table({ head: ["Trip", "Days this year", "Running total", "Band"], rows: runRows }) : "",
      work: work,
      notes: ["Years before your first trip are counted as 0 days. If you were in India earlier, add those trips too.", "This shows residence by days only. It does not decide ordinarily resident or not: use the residential status calculator for that."],
      n: { days: f.days, prev4: f.p4, left: left, limit: limit, resident: fc.resident ? 1 : 0, years: lastY - firstY + 1 },
      csv: csv
    };
  }
  function asofOK(a, y) { return a != null && N.ty(a) === y; }
  N.add(SLUG, { calc: calc });
})();
