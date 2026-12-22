/* RNOR calculator: how many years RNOR after you return, and when you become ordinarily resident. */
(function () {
  var N = TB.nri;
  var SLUG = "rnor-calculator";

  function calc(v) {
    var arr = N.dn(v.arr);
    if (arr == null) return { empty: true, emptySub: "Enter the date you plan to arrive in India to settle." };
    var yrs = N.whole(v.yrs), vis = N.whole(v.vis);
    if (v._given && !v._given.yrs) return { empty: true, emptySub: "Enter how many tax years you have lived abroad as a non-resident just before returning (0 if none)." };
    if (yrs > 40) return { empty: true, emptySub: "Enter the tax years abroad, up to 40. Only the last ten matter." };
    if (vis > 365) return { empty: true, emptySub: "Days in India while abroad can’t be more than 365 a year." };
    var after = (v._given ? v._given.after : v.after != null && v.after !== "") ? N.whole(v.after) : 365;
    if (after > 366) return { empty: true, emptySub: "Days a year in India after you return can’t be more than 366 (365, or 366 in a tax year with 29 February)." };
    var RY = N.ty(arr), kind = v.kind === "pio" ? "pio" : "citizen";
    var inc = v.hi ? 2000000 : 0, taxElse = !v.notax;
    // history: years RY-10 .. RY-1. Last `yrs` of them were abroad with `vis` days; earlier ones resident, full year.
    var hist = {};
    var abroadN = Math.min(10, yrs);
    for (var k = 1; k <= 10; k++) hist[RY - k] = { days: k <= abroadN ? vis : 365, abroad: k <= abroadN };
    // classify each year in order: abroad years need their own history, so older years get 365 days of history
    var out = [], y;
    function prevSum(y, n) { var s = 0; for (var q = 1; q <= n; q++) { var h = hist[y - q]; s += h ? h.days : 365; } return s; }
    function resCount(y) { var c = 0; for (var q = 1; q <= 10; q++) { var h = hist[y - q]; if (!h || h.res !== false) c++; } return c; }
    // abroad years
    for (y = RY - 10; y < RY; y++) {
      var h = hist[y];
      if (h.abroad) {
        var c0 = N.classify({ kind: kind, sit: "visit", days: h.days, prev4: prevSum(y, 4), prev7: prevSum(y, 7), nr10: 10 - resCount(y), inc: inc, taxElse: taxElse });
        h.res = c0.resident;
      } else h.res = true;
    }
    var ror1 = null, firstRes = null, rows = [], csv = [["Tax year", "Days in India", "Status", "Why"]], rnorYears = [], tail = 0;
    var warn = "";
    for (y = RY; y <= RY + 12; y++) {
      var days = y === RY ? N.tyEnd(RY) - arr + 1 : after;
      var c = N.classify({ kind: kind, sit: "home", days: days, prev4: prevSum(y, 4), prev7: prevSum(y, 7), nr10: 10 - resCount(y), inc: inc, taxElse: taxElse });
      hist[y] = { days: days, res: c.resident };
      var why = c.status === "nr" ? "Not resident: " + N.d(days) + ", " + prevSum(y, 4) + " in the four years before" :
        c.status === "ror" ? "Resident in at least 2 of the last 10 years and " + prevSum(y, 7) + " days in the last 7" :
        c.why.indexOf("nine") >= 0 && c.why.indexOf("729") >= 0 ? "Non-resident in " + (10 - c.ror.resYears) + " of the last 10 years, and only " + c.ror.prev7 + " days in the last 7" :
        c.why.indexOf("nine") >= 0 ? "Non-resident in " + (10 - c.ror.resYears) + " of the last 10 years" :
        c.why.indexOf("729") >= 0 ? "Only " + c.ror.prev7 + " days in the last 7 years (729 or fewer)" :
        c.why.indexOf("deemed") >= 0 ? "Deemed resident" : "120 to 181 days with Indian income over ₹15 lakh";
      if (c.resident && firstRes == null) firstRes = y;
      if (c.status === "rnor") rnorYears.push(y);
      if (c.status === "ror" && ror1 == null) ror1 = y;
      if (ror1 == null || y <= ror1 + 1) {
        var lab = c.status === "ror" ? "Ordinarily resident" : c.status === "rnor" ? "RNOR" : "Non-resident";
        rows.push({ cls: c.status === "rnor" ? "hi" : "", cells: [N.tyName(y), days + "", lab, why] });
        csv.push([N.tyName(y), days, lab, why]);
      }
      out.push({ y: y, c: c, days: days });
      if (ror1 != null && y > ror1 + 1) break;
    }
    var abroadRes = false;
    for (y = RY - abroadN; y < RY; y++) if (hist[y] && hist[y].res) abroadRes = true;
    var verdict, sub;
    if (ror1 == null) {
      verdict = "On these facts you stay <em>RNOR or non-resident</em> for the next twelve years";
      sub = "Check your inputs: you would rarely stay below the ordinarily resident tests that long.";
    } else {
      var firstRnor = rnorYears.length ? rnorYears[0] : null;
      var nRnor = rnorYears.filter(function (q) { return q < ror1; }).length;
      var nonRes = out.filter(function (o) { return o.y < ror1 && o.c.status === "nr"; });
      if (nRnor === 0) {
        verdict = "You are <em>ordinarily resident from " + N.tyName(ror1) + "</em>, with no RNOR years";
        sub = "On these facts you are resident and ordinarily resident from your first resident year, so foreign income is taxed from then.";
      } else {
        verdict = "You will be <em>RNOR for " + N.plural(nRnor, "year") + "</em>, then ordinarily resident from " + N.tyName(ror1);
        sub = "Your first resident year is " + N.tyName(firstRes) + ". " + (nonRes.length ? "Before that you stay non-resident in " + nonRes.map(function (o) { return N.tyName(o.y); }).join(", ") + ". " : "") +
          "Foreign income that is not from a business controlled in India stays outside Indian tax in the RNOR years.";
      }
    }
    var hint = "";
    if (abroadRes) hint = "On your inputs you would already count as resident in some years abroad (visits of " + vis + " days" + (v.hi ? ", with Indian income over ₹15 lakh" : "") + (v.notax && v.hi ? ", or deemed resident because no country taxes you" : "") + "). That changes the ten-year count below.";
    // value of the RNOR years
    var fin = N.num(v.fin), base = N.num(v.inc), saved = 0, rn = rnorYears.filter(function (q) { return ror1 == null || q < ror1; });
    var rows2 = [];
    if (fin > 0 && rn.length) {
      var t1 = TB.tax.compute({ regime: "new", year: "2026-27", resident: true, other: base }).total;
      var t2 = TB.tax.compute({ regime: "new", year: "2026-27", resident: true, other: base + fin }).total;
      saved = (t2 - t1) * rn.length;
      rows2.push(["Tax on your foreign income if it were taxed, each year", t2 - t1], ["Years RNOR", rn.length + " years"], ["Tax you may avoid over those years", saved]);
    }
    var work = [["Year you return", "Tax year of " + N.words(arr), N.tyName(RY)],
      ["Days in India in the year you return", N.words(arr) + " to " + N.words(N.tyEnd(RY)) + ", both days counted", N.d(N.tyEnd(RY) - arr + 1)],
      ["Years abroad as non-resident, last ten years", "Each with " + N.d(vis) + " in India", N.plural(abroadN, "year")]];
    if (ror1 != null) work.push(["First ordinarily resident year", "Resident in 2 or more of the last 10 years and 730 days or more in the last 7", N.tyName(ror1)]);
    return {
      verdict: verdict, sub: sub, hint: hint,
      table: { head: ["Tax year", "Days in India", "Status", "Why"], rows: rows },
      rows: rows2.length ? rows2 : null,
      work: work,
      notes: ["Assumes each year abroad had the same number of days in India, and that the years before you left were full years as a resident.",
        "Status is decided afresh every year, on your actual days. Treat this as a plan, and see a chartered accountant before a big sale or transfer."],
      n: { rnor: rnorYears.filter(function (q) { return ror1 == null || q < ror1; }).length, ror: ror1 || 0, firstRes: firstRes || 0, retYear: RY, saved: Math.round(saved) },
      csv: csv
    };
  }
  N.add(SLUG, { calc: calc });
})();
