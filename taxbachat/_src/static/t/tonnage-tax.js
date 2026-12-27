/* Tonnage tax: Income-tax Act, 2025, sections 225 to 235 (as amended by the Finance Act, 2026). Each ship: net
   tonnage (whole tons) rounded to the nearest 100, 50 up (227(5)); daily tonnage income from the 227(3) Table
   (R.slabs: [upper edge, base, ₹ per 100 tons over the lower edge]); times the days run as a qualifying ship
   (227(2)) and the company's share (227(7)). A ship under R.minTons net tonnage is not a qualifying ship (235(i)).
   Incidental income over R.incPct% of core turnover is taxed normally (228(2)). Tax on tonnage income plus other
   income against tax on the actual shipping profit plus other income, at TB.tax.ENTITY company rates, surcharge with
   marginal relief, cess (as company-mat.js). Reserve: R.reservePct% of book profit (232(1)).
   Figures from tools/tonnage_tax.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc, SLUG = "tonnage-tax-calculator";
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var num = function (x) { var n = parseFloat(String(x == null ? "" : x).replace(/,/g, "")); return isFinite(n) && n > 0 ? n : 0; };
  var ul = function (a) { return '<ul class="tt-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function withSur(x, rate, sur) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * rate * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * rate * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  // Section 227(5): kilograms ignored, then to the nearest R.round tons, half up.
  function rounded(t) { var w = Math.floor(t), r = R.round; return Math.floor(w / r) * r + (w % r >= r / 2 ? r : 0); }
  // Section 227(3) Table.
  function daily(t) {
    var lo = 0;
    for (var i = 0; i < R.slabs.length; i++) {
      var s = R.slabs[i];
      if (s[0] == null || t <= s[0]) return s[1] + s[2] * (t - lo) / 100;
      lo = s[0];
    }
    return 0;
  }

  function calc(v) {
    var E = TB.tax.ENTITY, y0 = parseInt(String(TB.tax.YEAR), 10);
    var yearDays = Math.round((Date.UTC(y0 + 1, 3, 1) - Date.UTC(y0, 3, 1)) / 864e5);
    var given = function (id) { return v._given ? !!v._given[id] : (v[id] != null && v[id] !== ""); };
    var ships = T.list(v, "sh").map(function (s) {
      var d = given("days_" + s._i) ? Math.min(yearDays, Math.floor(amt(s.days))) : yearDays;
      var p = given("pct_" + s._i) ? Math.min(100, num(s.pct)) : 100;
      return { nt: num(s.nt), days: d, pct: p };
    }).filter(function (s) { return s.nt > 0; });
    if (!ships.length) return { empty: true, emptySub: "Enter the net tonnage of a ship to see its tonnage income.", n: { ti: 0 } };

    var rows = [], work = [], notes = [], ti = 0, nonQ = false;
    ships.forEach(function (s, i) {
      var lab = "Ship " + (i + 1);
      if (s.nt < R.minTons) {
        nonQ = true;
        rows.push({ cls: "", cells: [lab, Math.floor(s.nt), "Not a qualifying ship", "", 0] });
        return;
      }
      var rt = rounded(s.nt), dti = daily(rt), inc = Math.round(dti * s.days * s.pct / 100);
      ti += inc;
      work.push([lab + ": daily tonnage income", Math.floor(s.nt) + " tons, rounded to " + rt, Math.round(dti * 100) / 100],
        [lab + ": tonnage income", s.days + " days" + (s.pct < 100 ? " × " + s.pct + "% share" : ""), inc]);
      rows.push({ cls: "hi", cells: [lab, rt, Math.round(dti * 100) / 100, s.days, inc] });
    });
    work.push(["Tonnage income", "All qualifying ships", ti]);

    var prof = Math.round(TB.tax.parse(v.prof, {}) || 0), other = amt(v.other);
    var turn = amt(v.turn), incd = amt(v.inc), lim = Math.round(turn * R.incPct / 100), excess = Math.max(0, incd - lim);
    if (incd) work.push(["Incidental income over the limit", R.incPct + "% of core turnover " + M(turn) + " = " + M(lim), excess]);

    var c = v.rt === "c200" ? E.company200 : E.company, rate = v.rt === "c200" ? c.rate : v.rt === "b" ? c.rateBig : c.rate;
    var tTon = withSur(ti + excess + other, rate, c.sur);
    var hasProf = given("prof");
    var tNorm = hasProf ? withSur(Math.max(0, prof) + other, rate, c.sur) : null;
    work.push(["Tax under the tonnage scheme", "On " + M(ti + excess + other) + " at " + Math.round(rate * 100) + "% with surcharge and cess", tTon]);
    if (tNorm != null) work.push(["Tax under the normal rules", "On " + M(Math.max(0, prof) + other), tNorm]);

    var bp = amt(v.bp) || Math.max(0, prof), reserve = Math.round(bp * R.reservePct / 100);

    if (nonQ) notes.push("A ship under " + R.minTons + " net tonnage is not a qualifying ship (section 235(i)); its income is taxed under the normal rules (section 228(8)).");
    if (incd && !turn) notes.push("Enter the core turnover to check the " + R.incPct + "% limit on incidental income; without it all of it is taken as over the limit.");
    if (v.rt === "c200") notes.push("Whether a company under section 200 can use the scheme, and how the two interact, is not spelt out in the Act as we read it: check with a chartered accountant.");
    notes.push("Days: a ship run all year counts " + yearDays + " days here, the days in the tax year. Surcharge is worked out on tonnage income and other income together.");
    if (reserve) notes.push("Credit at least " + M(reserve) + " (" + R.reservePct + "% of book profit of " + M(bp) + ") to the Tonnage Tax Reserve Account (section 232(1)).");
    notes.push("Information, not advice. The option binds for " + R.lockYears + " years (section 231(8)).");

    var diff = tNorm == null ? null : tNorm - tTon;
    var verdict = "Tonnage income: <em>" + M(ti) + "</em>";
    var sub = "Tax on it about " + M(tTon) + (other || excess ? ", with the other income" : "") + ". " +
      (diff == null ? "Enter the shipping profit to compare with normal tax." :
        diff > 0 ? "That is " + M(diff) + " less than under the normal rules." :
        diff < 0 ? "That is " + M(-diff) + " more than under the normal rules." : "The same as under the normal rules.");
    var steps = ["Check each ship's net tonnage on its valid tonnage certificate, and the days it ran as a qualifying ship.",
      "Credit the reserve and meet the training condition each year; the certificate goes with the return."];
    return {
      n: { ti: ti, tax: tTon, normal: tNorm, saving: diff, reserve: reserve, excess: excess },
      verdict: verdict, sub: sub,
      table: { head: ["Ship", "Tonnage", "Daily income", "Days", "Tonnage income"], rows: rows, foot: ["Total", "", "", "", ti] },
      rows: [["Tonnage income", ti], ["Tax under the scheme", tTon], ["Tax under the normal rules", tNorm == null ? "Enter the shipping profit" : tNorm]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Tonnage income: " + T.strip(M(ti)) + ".",
      csv: [["Ship", "Tonnage", "Daily income", "Days", "Tonnage income"]].concat(rows.map(function (r) { return r.cells; }))
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
