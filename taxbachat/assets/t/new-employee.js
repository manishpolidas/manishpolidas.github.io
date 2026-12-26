/* New employee deduction calculator: the extra 30% for additional employee cost, section 146 of the Income-tax Act,
   2025 (old 80JJAA). Every figure of section 146 (30%, three years, the monthly pay limit, 240 and 150 days) comes from
   tools/new_employee.py through TB.T.data(). Firm and company rates: TB.tax.ENTITY; individuals: TB.tax.compute;
   the minimum-tax line for individuals: TB.tax.AMT.freeUpto (all in static/tax.js). */
(function () {
  var T = TB.T, D = T.data(), R = D.rule;
  var DAY = 86400000;

  function utc(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : NaN;
  }
  function pos(x) { return Math.max(0, +x || 0); }

  // Months of pay from the joining day to 31 March 2027: whole months, and the joining month in proportion to its days.
  function months(d) {
    var dt = new Date(d), y = dt.getUTCFullYear(), m = dt.getUTCMonth(), day = dt.getUTCDate();
    var dim = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    var out = (dim - day + 1) / dim, end = new Date(utc(R.yTo));
    var left = (end.getUTCFullYear() - y) * 12 + end.getUTCMonth() - m;
    return out + left;
  }

  // Tax on an entity's income: flat rate, surcharge by the highest line passed, marginal relief at each line above 0,
  // then cess (as biz-structure.js). e: { rate, sur: [[line, rate], ...] }.
  function entTax(x, e) {
    if (!(x > 0)) return 0;
    var r = e.rate;
    var surAt = function (y) { var s = 0; e.sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * r * (1 + surAt(x));
    e.sur.forEach(function (l) {
      if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * r * (1 + surAt(l[0])) + (x - l[0]));
    });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  TB.tool({
    render: function (r, v, ctx) {
      ctx.form.querySelectorAll(".ne-k").forEach(function (el) {
        var k = el.getAttribute("data-k");
        el.hidden = k === "old" ? !!v.newbiz : k === "ind" ? (v.ent || "ind") !== "ind" : false;
      });
    },
    calc: function (v) {
      var groups = T.list(v, "hires").filter(function (g) { return pos(g.n) > 0 || pos(g.pay) > 0 || g.join; });
      if (!groups.length) return { empty: true, emptySub: "Add a group of new hires: how many, their monthly pay and the date they joined." };
      var y0 = utc(R.yFrom), y1 = utc(R.yTo), apparel = v.ind === "app", need = apparel ? R.daysApparel : R.days;
      var E = TB.tax.ENTITY, A = TB.tax.AMT;

      var rows = [], qual = [], defer = [], excl = 0, nQual = 0, nDefer = 0, nAll = 0;
      for (var i = 0; i < groups.length; i++) {
        var g = groups[i], n = Math.floor(pos(g.n)), pay = Math.round(pos(g.pay)), d = utc(g.join), label = "Group " + (i + 1);
        if (!n) return { empty: true, emptySub: label + ": enter how many employees joined." };
        if (!pay) return { empty: true, emptySub: label + ": enter the monthly pay of each." };
        if (isNaN(d)) return { empty: true, emptySub: label + ": enter the date they joined." };
        if (d < y0 || d > y1) return { empty: true, emptySub: label + ": this works out tax year 2026-27, so enter a joining date from 1 April 2026 to 31 March 2027." };
        nAll += n;
        var days = Math.round((y1 - d) / DAY) + 1;
        var cost = pos(g.yr) > 0 ? Math.round(pos(g.yr)) : Math.round(pay * months(d) * n);
        var why = "";
        if (pay > R.payCap) why = "Pay above " + T.money(R.payCap) + " a month (section 146(5)(b)(i))";
        else if (g.pf === false) why = "Not in a recognised provident fund (section 146(5)(b)(v))";
        else if (g.eps) why = "The Government pays the whole pension contribution (section 146(5)(b)(ii))";
        var st;
        if (why) { st = "Not counted"; excl += n; }
        else if (days < need) {
          st = "From 2027-28, if they work " + need + " days in it";
          defer.push({ n: n, pay: pay, cost: pay * 12 * n }); nDefer += n;
          why = days + " days in 2026-27, under " + need + " (section 146(5)(b)(" + (apparel ? "iii" : "iv") + "))";
        } else {
          st = "Qualifies"; qual.push({ n: n, pay: pay, per: cost / n, cost: cost }); nQual += n;
          why = days + " days, " + T.money(pay) + " a month, in a provident fund";
        }
        rows.push([label + ": " + n + (n === 1 ? " employee" : " employees") + ", joined " + g.join, why, st]);
      }

      // Headcount test (section 146(5)(a)(A) and (b)): only hires that add to the headcount of 31 March 2026 count.
      var newbiz = !!v.newbiz, open = Math.floor(pos(v.open)), close = Math.floor(pos(v.close));
      var inc = newbiz ? Infinity : close - open, counted = 0, aec = 0, capped = false;
      if (!newbiz && !v.close) return { empty: true, emptySub: "Enter your number of employees on 31 March 2026 and on 31 March 2027." };
      // Lowest pay first where more qualify than the headcount grew by: the Act doesn't say which; this is the smaller figure.
      qual.sort(function (a, b) { return a.per - b.per; });
      qual.forEach(function (q) {
        var take = Math.max(0, Math.min(q.n, inc - counted));
        if (take < q.n) capped = true;
        counted += take; aec += Math.round(q.per * take);
      });

      var stop = "";
      if (v.aud === "no") stop = "Section 146 is only for a business that section 63 (tax audit) applies to";
      else if (v.split) stop = "Not for a business formed by splitting up or reconstruction, or bought from someone else (section 146(3)(a) and (b))";
      else if (v.rep === false) stop = "No deduction without the accountant’s report in Form No. 34 (section 146(3)(c), rule 68)";
      var nilWhy = "";
      if (!stop && v.bank === false) nilWhy = "Pay not by account payee cheque, draft or an electronic mode: the cost is nil (section 146(5)(a)(B))";
      else if (!stop && !newbiz && inc <= 0) nilWhy = "The headcount didn’t go up from 31 March 2026: the cost is nil (section 146(5)(a)(A))";
      if (stop || nilWhy) { aec = 0; counted = 0; }

      var ded = Math.round(aec * R.pct / 100);
      var deferCost = 0;
      if (!stop && v.bank !== false) defer.forEach(function (q) { deferCost += q.cost; });
      var dedDefer = Math.round(deferCost * R.pct / 100);

      // Tax saved each year at 2026-27 rates on the same profit, the deduction kept within gross total income (s.122(2)).
      var ent = v.ent || "ind", profit = Math.round(pos(v.profit)), oth = ent === "ind" ? Math.round(pos(v.oth)) : 0;
      var regime = v.regime === "old" ? "old" : "new", age = v.age || 30, gti = profit + oth;
      var e = ent === "firm" ? E.firm : ent === "cobig" ? { rate: E.company.rateBig, sur: E.company.sur } :
        ent === "co200" ? E.company200 : ent === "co" ? E.company : null;
      var taxOn = e ? function (x) { return entTax(x, e); } : function (x) {
        return TB.tax.compute({ regime: regime, age: age, other: Math.max(0, x) }).total;
      };
      var base = taxOn(gti);
      var years = R.yrs.map(function (y, i) {
        var a = i < R.years ? ded : 0, b = i >= 1 && i <= R.years ? dedDefer : 0;
        var claim = Math.min(gti, a + b);
        return { y: y, a: a, b: b, claim: claim, saved: profit > 0 ? base - taxOn(gti - claim) : 0 };
      });
      var saved1 = years[0].saved, saved3 = 0;
      for (var j = 0; j < R.years; j++) saved3 += profit > 0 ? base - taxOn(gti - Math.min(gti, ded)) : 0;

      var verdict, sub;
      if (stop) { verdict = "No new employee deduction for 2026-27"; sub = stop + "."; }
      else if (nilWhy) { verdict = "No new employee deduction for 2026-27"; sub = nilWhy + "."; }
      else if (!counted) {
        verdict = "None of these hires qualifies for 2026-27";
        sub = nDefer ? nDefer + " may count from 2027-28 once they complete " + need + " days; see the table." : "See why for each group below.";
      } else {
        verdict = "Extra deduction of <em>" + T.money(ded) + "</em> a year for " + R.years + " years";
        sub = counted + (counted === 1 ? " new employee qualifies" : " new employees qualify") + ": " + R.pct + "% of " + T.money(aec) +
          (profit > 0 ? ". It saves about " + T.money(saved1) + " of tax in 2026-27." : ". Enter your business profit to see the tax saved.");
      }

      var head = ["Tax year", "2026-27 hires", "Hires short of the days (estimate)", "Claimed", "Tax saved"];
      var trows = years.map(function (x) { return [x.y, x.a, x.b, x.claim, x.saved]; });
      var foot = ["Total", years.reduce(function (s, x) { return s + x.a; }, 0), years.reduce(function (s, x) { return s + x.b; }, 0),
        years.reduce(function (s, x) { return s + x.claim; }, 0), years.reduce(function (s, x) { return s + x.saved; }, 0)];

      var rateTxt = e ? Math.round(e.rate * 1000) / 10 + "% with surcharge where due and " + Math.round(TB.tax.L.cess * 100) + "% cess"
        : (regime === "old" ? "Old" : "New") + " regime slabs with cess";
      var work = [
        ["New hires in 2026-27", groups.length + (groups.length === 1 ? " group" : " groups"), nAll + " employees"],
        ["Qualify on pay, days and provident fund", "Pay up to " + T.money(R.payCap) + " a month, at least " + need + " days, in a recognised provident fund", nQual + " employees"],
        ["Headcount increase", newbiz ? "First year of a new business: no earlier headcount" : close + " on 31 March 2027 less " + open + " on 31 March 2026", newbiz ? "Not needed" : String(inc)],
        ["Counted", capped ? "Only as many as the headcount went up by, lowest pay first" : "", counted + " employees"],
        ["Additional employee cost", "Their emoluments for 2026-27", aec],
        ["Deduction each year", R.pct + "% of " + T.money(aec) + " (section 146(1)), for 2026-27 to 2028-29", ded],
        ["Gross total income", ent === "ind" ? "Business profit plus other income" : "Business profit", gti],
        ["Tax on it, 2026-27", rateTxt, base],
        ["Tax after the deduction", "On " + T.money(Math.max(0, gti - years[0].claim)), base - saved1]
      ];

      var notes = [];
      if (capped) notes.push("More people qualify than the headcount went up by. The Act doesn’t say which count; this counts the lowest-paid first, the smaller figure.");
      if (nDefer && !stop) notes.push(nDefer + " hired late in the year may count as additional employees of 2027-28 if they work " + need +
        " days in it (section 146(5)(b)(" + (apparel ? "iii" : "iv") + ")). The estimate uses 12 months’ pay and assumes 2027-28’s headcount test is met.");
      if (newbiz) notes.push("New business: section 146(5)(a)(ii) counts the pay of employees employed in the first year. This page still applies the pay, days and provident fund tests; ask your accountant whether they apply to you.");
      if (gti > 0 && years[0].claim < years[0].a + years[0].b) notes.push("The deduction is cut to your gross total income (section 122(2)).");
      if (ded > 0 && (ent === "firm" || (ent === "ind" && regime === "old" && gti > A.freeUpto)))
        notes.push("Alternate minimum tax (section 206(2)) can apply when you claim a Chapter VIII-C deduction such as this one" +
          (ent === "ind" ? ", in the old regime, above " + T.money(A.freeUpto) + " of adjusted total income" : "") + ". Check it with the alternate minimum tax calculator.");
      if (ded > 0 && (ent === "co" || ent === "cobig")) notes.push("A company outside the section 200 option may pay minimum alternate tax on book profit, which this deduction doesn’t reduce.");
      notes.push("Years 2 and 3 use the 2026-27 cost; another reading uses each year’s pay to the same employees. Check with the accountant who signs Form No. 34.");

      return {
        verdict: verdict, sub: sub,
        table: { head: ["Group", "Why", "2026-27"], rows: rows },
        html: T.table({ head: head, rows: trows, foot: foot }),
        work: work, notes: notes,
        csv: [head].concat(trows).concat([foot]),
        n: {
          hires: nAll, qual: nQual, defer: nDefer, excl: excl, inc: newbiz ? -1 : inc, counted: counted, capped: capped ? 1 : 0,
          aec: aec, ded: ded, ded1: years[0].a, ded2: years[1].a, ded3: years[2].a, ded4: years[3].a,
          dedDefer: dedDefer, claim1: years[0].claim, claim2: years[1].claim, claim4: years[3].claim,
          saved1: saved1, saved3: saved3, base: base, stop: stop ? 1 : 0, nil: nilWhy ? 1 : 0
        }
      };
    }
  });
})();
