/* Tax on a forfeited property advance (section 92(2)(h) of the Income-tax Act, 2025; 56(2)(ix) of the 1961 Act):
   income from other sources in the tax year it is forfeited, at slab rates. The extra tax is TB.tax.compute with and
   without the sum; the advance tax step uses TB.itax.plan (t/itax-lib.js). */
(function () {
  var T = TB.T, M = T.money, X = TB.itax;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var MIN_ADV = 10000; // section 404: advance tax only when the year's tax, less TDS and TCS, is ₹10,000 or more

  // "2026-11-10" -> "2026-27": the tax year runs 1 April to 31 March.
  var yearOf = function (iso) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7), s = m >= 4 ? y : y - 1;
    return s + "-" + String(s + 1).slice(2);
  };

  TB.tool({
    calc: function (v) {
      var amt = v.amt || 0;
      if (amt <= 0) return { empty: true, emptySub: "Enter the amount you kept and the date to see the tax.", n: { extra: 0 } };
      var dt = X.ok(v.dt) ? v.dt : "";
      if (!dt) return { empty: true, emptySub: "Enter the date the advance was forfeited: it decides the tax year.", n: { extra: 0 } };
      var year = yearOf(dt);
      if (TB.tax.YEARS.indexOf(year) < 0)
        return { empty: true, emptySub: "This page works out tax years " + TB.tax.YEARS[0] + " to " + TB.tax.YEARS[TB.tax.YEARS.length - 1] +
          ". The date you entered falls in tax year " + year + ".", n: { extra: 0 } };

      var regime = v.regime === "old" ? "old" : "new", age = v.age || 0, res = v.res !== "nr";
      var base = { regime: regime, year: year, age: age, resident: res, salary: v.salary || 0, other: v.other || 0, dedOld: v.ded || 0, dedNew: 0 };
      var t0 = TB.tax.compute(base), t1 = TB.tax.compute(Object.assign({}, base, { other: (v.other || 0) + amt }));
      var extra = t1.total - t0.total, eff = extra / amt;
      var oldAct = year < "2026-27";

      // Advance tax for the year with the sum in it.
      var tds = v.tds || 0, net = Math.max(0, t1.total - tds), pl = X.plan(year);
      var noAdv = X.noAdvance(res, age, !!v.biz), adv = !noAdv && net >= MIN_ADV && extra > 0;
      var rows = [], earlier = [], interest = 0, next = null;
      if (adv) {
        pl.inst.forEach(function (d) {
          var need = Math.round(d.pct * extra);
          if (d.iso < dt) {
            var i = X.down100(d.pct * extra) * 0.01 * d.months;
            interest += i;
            earlier.push(d);
            rows.push({ cls: "mu", cells: [X.words(d.iso) + " (before the date)", Math.round(d.pct * 100) + "%", need, i ? i : "None"] });
          } else {
            if (!next) next = { iso: d.iso, need: need };
            rows.push({ cls: next.iso === d.iso ? "hi" : "", cells: [X.words(d.iso), Math.round(d.pct * 100) + "%", need, "None if paid"] });
          }
        });
        if (!next && dt <= pl.last) next = { iso: pl.last, need: extra, late: true };
      }

      var verdict = "Extra tax on the " + M(amt) + " you kept: <em>" + M(extra) + "</em>";
      var sub = "Income from other sources in tax year " + year + ", at your slab rates in the " + regime + " regime" +
        (extra > 0 ? ": about " + T.pct(eff) + " of the sum." : ". On these figures it adds no tax.");

      var step;
      if (extra <= 0) step = "No extra tax, so no advance tax for this sum.";
      else if (noAdv) step = "As a resident aged 60 or more with no business or professional income, you pay no advance tax. Pay the tax as self-assessment tax before you file.";
      else if (!adv) step = "Your tax for the year, less TDS and TCS, is " + M(net) + ", under " + M(MIN_ADV) + ", so no advance tax is due (section 404). Pay what is due before you file.";
      else if (next && !next.late) step = "By " + X.words(next.iso) + ", pay at least <b>" + M(next.need) + "</b> of this extra tax as advance tax, and the rest by the later dates.";
      else if (next) step = "The last instalment date has passed. Pay the <b>" + M(extra) + "</b> by " + X.words(pl.last) + ": it still counts as advance tax for the 90% test.";
      else step = "The tax year has ended, so advance tax dates are gone. Pay the tax as self-assessment tax before you file, with any interest due.";

      var notes = [];
      notes.push("Section 92(2)(h) of the Income-tax Act, 2025 taxes an advance received during negotiations to transfer a capital asset if “such sum is forfeited” and the transfer does not happen." +
        (oldAct ? " For a tax year before 2026-27 the same rule is in section 56(2)(ix) of the Income-tax Act, 1961." : ""));
      notes.push("When you later sell the property, this sum is not taken off its cost, because it has been taxed as income (section 81(b), old section 51).");
      if (adv && earlier.length) notes.push("The relief for income that comes late in the year (section 425(4)) covers capital gains, dividends, winnings and new business income, not a forfeited advance. So interest for the instalments before the date may be charged. The figure here assumes the rest of your advance tax was paid on time and is at most this; the 12% and 36% rules can bring it down. Check your whole year with the " + a("interest-234-calculator", "interest calculator") + ".");
      if (adv) notes.push("This is the advance tax for the forfeited sum alone. Plan the whole year with the " + a("advance-tax-calculator", "advance tax calculator") + ".");
      notes.push("The buyer who lost the advance: the Act has no rule allowing it as a deduction and whether it is a capital loss is not settled. This page does not work that out.");

      var work = [["Tax without the forfeited sum", "Your other income, " + regime + " regime, tax year " + year, t0.total],
        ["Forfeited sum", "Added to other income at slab rates", amt],
        ["Tax with it", "Same income plus the forfeited sum; rebate, surcharge and cess included", t1.total],
        ["Extra tax", "The difference", extra],
        ["TDS and TCS for the year", "As you entered", tds],
        ["Tax for the year less TDS and TCS", noAdv ? "No advance tax: resident aged 60 or more, no business income" : "Advance tax if " + M(MIN_ADV) + " or more", net]];
      if (adv && earlier.length) work.push(["Possible interest for earlier instalments", "1% a month on the shortfall rounded down to ₹100: 3 months each for June, September and December, 1 for March (section 425)", interest]);

      var r = {
        verdict: verdict, sub: sub, hint: step,
        rows: [["Amount forfeited", amt], ["Tax year", year], ["Tax without it", t0.total], ["Tax with it", t1.total], ["Extra tax", extra],
          adv && earlier.length ? ["Possible interest for earlier dates", interest] : null],
        work: work, notes: notes,
        n: { extra: extra, without: t0.total, with: t1.total, net: net, advance: adv ? 1 : 0, nextNeed: next ? next.need : 0, interest: interest, earlier: earlier.length },
        text: "Forfeited advance " + M(amt) + " in tax year " + year + " (" + regime + " regime): extra tax " + M(extra) + "." +
          (next ? " Advance tax for it: " + M(next.need) + " by " + X.words(next.iso) + "." : ""),
        csv: [["Item", "Amount"], ["Amount forfeited", amt], ["Tax year", year], ["Tax without it", t0.total], ["Tax with it", t1.total], ["Extra tax", extra]]
          .concat(rows.length ? [[], ["Pay by", "Share of the year", "For this sum", "Interest if missed"]].concat(rows.map(function (x) { return x.cells; })) : [])
      };
      if (rows.length) r.table = { head: ["Pay by", "Share of the year", "For this sum, in all", "Interest"], rows: rows };
      return r;
    }
  });
})();
