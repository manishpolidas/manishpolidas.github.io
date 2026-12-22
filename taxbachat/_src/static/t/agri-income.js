/* Agricultural income and partial integration, tax year 2026-27 (Finance Act, 2026, section 3(2)).
   Z = tax on (total income + net agricultural income) - tax on (net agricultural income + column C amount), when net
   agricultural income is over ₹5,000 and total income is over the column C amount. Column C is the top of the nil slab
   for the person (₹2.5L / ₹3L / ₹5L old regime, ₹4L under section 202), so it is read from TB.tax.slabsFor.
   Then the rebate (section 156), surcharge on total income with marginal relief (Paragraph F, Table 2) and 4% cess.
   Slabs, rebate limits, surcharge rates and cess come from TB.tax; only the integration step is done here. */
(function () {
  var T = TB.T, M = T.money, X = TB.tax;
  var YEAR = "2026-27", AGRI_MIN = 5000;
  // Surcharge lines for individuals (Finance Act, 2026, First Schedule Part I-B, Paragraph F, Table 2); the new regime
  // stops at 25%, so its last line is ₹2 crore.
  var LINES = { "new": [5e6, 1e7, 2e7], old: [5e6, 1e7, 2e7, 5e7] };
  var r0 = function (x) { return Math.round(x); };

  function slab(inc, slabs) {
    var t = 0;
    slabs.forEach(function (s) { if (inc > s.from) t += (Math.min(inc, s.to) - s.from) * s.rate; });
    return t;
  }

  // Tax for one regime on total income ti, with net agricultural income agri (0 = without integration).
  function taxOn(ti, agri, rg, age, res) {
    var slabs = X.slabsFor(rg, age, res, YEAR), nil = slabs[0].to;
    var integ = agri > AGRI_MIN && ti > nil;
    var xa = integ ? slab(ti + agri, slabs) : slab(ti, slabs);
    var ya = integ ? slab(agri + nil, slabs) : 0;
    var z = xa - ya, rebate = 0;
    if (res) {
      if (rg === "new") {
        var rb = X.rebateFor(YEAR);
        if (ti <= rb.upto) rebate = Math.min(z, rb.max);
        else if (z > ti - rb.upto) rebate = z - (ti - rb.upto);
      } else if (ti <= X.L.rebateOld) rebate = Math.min(z, X.L.rebateOldMax);
    }
    var after = z - rebate;
    var rate = X.compute({ regime: rg, other: ti, age: age, resident: res, year: YEAR }).surRate;
    var sur = after * rate, relief = 0;
    var th = LINES[rg].filter(function (x) { return ti > x; }).pop();
    if (rate && th) {
      var u = taxOn(th, agri, rg, age, res);
      relief = Math.max(0, after + sur - (u.beforeCess + (ti - th)));
    }
    var beforeCess = after + sur - relief, cess = beforeCess * X.L.cess;
    return { nil: nil, integ: integ, xa: xa, ya: ya, z: z, rebate: rebate, rate: rate, sur: sur, relief: relief,
      beforeCess: beforeCess, cess: cess, total: r0(beforeCess + cess) };
  }

  TB.tool({
    calc: function (v) {
      var age = +v.age || 0, res = v.res !== "nr", agri = Math.max(0, v.agri || 0);
      var pick = v.regime === "old" ? "old" : "new";
      var base = { salary: v.salary || 0, other: v.other || 0, age: age, resident: res, year: YEAR };
      var tiOf = function (rg) {
        return X.compute(Object.assign({}, base, { regime: rg, ded: rg === "old" ? (v.ded || 0) : 0 })).normal;
      };
      if (!(v.salary || v.other) && !agri) return { empty: true, emptySub: "Enter your other income and your farm income to see the tax." };
      var R = {};
      ["new", "old"].forEach(function (rg) {
        var ti = tiOf(rg), w = taxOn(ti, agri, rg, age, res), wo = taxOn(ti, 0, rg, age, res);
        R[rg] = { ti: ti, w: w, wo: wo, extra: w.total - wo.total };
      });
      var P = R[pick], name = { "new": "new", old: "old" }, Name = { "new": "New regime", old: "Old regime" };
      var verdict, sub;
      if (P.extra > 0) {
        verdict = "Your farm income adds <em>" + M(P.extra) + "</em> to your tax";
        sub = "In the " + name[pick] + " regime: " + M(P.w.total) + " instead of " + M(P.wo.total) + ". The farm income itself is not taxed; it pushes your other income into higher slabs.";
      } else {
        verdict = "Your farm income adds <em>nothing</em> to your tax";
        sub = agri <= AGRI_MIN ? "Net agricultural income of " + M(AGRI_MIN) + " or less is never added in."
          : !P.w.integ ? "Your other income of " + M(P.ti) + " is not above " + M(P.w.nil) + " in the " + name[pick] + " regime, so the farm income is not added in."
          : "It is added in, but in the " + name[pick] + " regime the result is the same: " + M(P.w.total) + ".";
      }
      var other = pick === "new" ? "old" : "new";
      if (R[other].w.total < P.w.total) sub += " The " + name[other] + " regime costs " + M(P.w.total - R[other].w.total) + " less on these figures.";

      var box = function (rg) {
        var x = R[rg];
        return { label: Name[rg], value: x.w.total, win: x.w.total <= R[rg === "new" ? "old" : "new"].w.total,
          rows: [["Other income (total income)", x.ti], ["Tax without farm income", x.wo.total], ["Extra from farm income", x.extra]] };
      };
      var w = P.w, work = [
        ["Total income", "Your taxable income other than farm income, " + name[pick] + " regime", P.ti],
        ["Net agricultural income", w.integ ? "More than " + M(AGRI_MIN) + " and total income above " + M(w.nil) + ": added in for the rate" : "Not added in", agri]
      ];
      if (w.integ) {
        work.push(["Tax on " + M(P.ti + agri), "Total income + farm income, at slab rates", r0(w.xa)]);
        work.push(["Tax on " + M(agri + w.nil), "Farm income + " + M(w.nil) + " (the amount not taxed)", -r0(w.ya)]);
        work.push(["Tax on your total income", "The difference (section 3(2)(b))", r0(w.z)]);
      } else work.push(["Tax at slab rates", "On total income", r0(w.z)]);
      if (w.rebate) work.push(["Rebate", "Section 156 (old 87A), on total income of " + M(P.ti), -r0(w.rebate)]);
      if (w.sur) work.push(["Surcharge, " + r0(w.rate * 100) + "%", "Rate set by total income alone", r0(w.sur)]);
      if (w.relief) work.push(["Marginal relief", "Tax and surcharge can’t rise by more than the income over the surcharge line", -r0(w.relief)]);
      work.push(["Cess, 4%", "Health and education cess", r0(w.cess)]);
      work.push(["Total tax", "With farm income", w.total]);
      work.push(["Without farm income", "Same steps on total income alone", P.wo.total]);

      var notes = [
        "Agricultural income is not in your total income (Income-tax Act, 2025, Schedule II, serial 1). Above ₹5,000 it only sets the rate (Finance Act, 2026, section 3(2)).",
        "The rebate, surcharge and its marginal relief are applied after integration, on the basis of your total income alone. That order is our reading of the Act: have a chartered accountant check it if a large amount turns on it.",
        "Grow tea, coffee or rubber? Split the income first: <a href=\"../tea-coffee-and-rubber-growers/\">only part of it is agricultural</a>."
      ];
      if (!res) notes.push("Non-residents get no rebate and no higher exemption at 60 or 80 in the old regime.");
      return {
        verdict: verdict, sub: sub,
        cmp: [box("new"), box("old")],
        work: work, notes: notes,
        hint: "Information, not advice. Capital gains at special rates, crypto and winnings are not included.",
        n: { tiNew: R["new"].ti, tiOld: R.old.ti,
          newWith: R["new"].w.total, newWithout: R["new"].wo.total, newExtra: R["new"].extra,
          oldWith: R.old.w.total, oldWithout: R.old.wo.total, oldExtra: R.old.extra,
          extra: P.extra, total: P.w.total, integrated: w.integ ? 1 : 0, relief: r0(w.relief), rebate: r0(w.rebate) },
        text: "Farm income " + M(agri) + ": tax " + M(P.w.total) + " in the " + name[pick] + " regime, " + M(P.extra) + " more than without it.",
        csv: [["", "New regime", "Old regime"], ["Total income", R["new"].ti, R.old.ti], ["Net agricultural income", agri, agri],
          ["Tax with farm income", R["new"].w.total, R.old.w.total], ["Tax without farm income", R["new"].wo.total, R.old.wo.total],
          ["Extra tax", R["new"].extra, R.old.extra]]
      };
    }
  });
})();
