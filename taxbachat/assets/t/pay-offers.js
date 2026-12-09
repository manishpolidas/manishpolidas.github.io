/* Compare job offers: two or three offers, each worked to take-home after tax, in the first year and in later years.
   Fixed pay, variable pay at the payout you expect, a joining bonus, stock grants as you value them, and benefits. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;

  TB.tool({
    calc: function (v) {
      var rg = v.regime === "old" ? "old" : "new", incl = v.incl !== false;
      var rows = T.list(v, "offers").filter(function (r) { return r.fixed > 0; });
      if (rows.length < 2) return { empty: true, emptySub: rows.length ? "Fill in a second offer with its fixed pay to compare." : "Enter the fixed pay of at least two offers." };
      rows.forEach(function (r) { r._p = !!(v._given && v._given["pay_" + r._i]); });
      var bp = v.basicPct > 0 ? v.basicPct : 50, res = [], err = null;

      rows.forEach(function (r, k) {
        var o = {
          ctc: r.fixed + (r.vr || 0), varT: r.vr || 0, varPct: r._p ? r.pay : 100, basic: Math.round(r.fixed * bp / 100), basicPct: bp,
          pfCapped: r.pf === "cap", pfIn: incl, gratIn: incl, state: r.state, rent: r.rent, metro: r.city === "metro", other80c: v.other80c, dedOther: v.dedOther
        };
        var later = P.run(Object.assign({}, o, { extra: r.stock || 0 }));
        if (later.err) { err = (r.name ? r.name : "Offer " + (k + 1)) + ": " + later.err; return; }
        var withJoin = P.run(Object.assign({}, o, { extra: (r.stock || 0) + (r.join || 0) }));
        var L = later.rg[rg], J = withJoin.rg[rg];
        var stockNet = (r.stock || 0) - L.taxExtra;
        var cash = L.yearly - stockNet;                         // cash after tax in later years
        var joinTax = J.taxAll - L.taxAll, joinNet = (r.join || 0) - joinTax;
        var value = cash + stockNet + (r.ben || 0);
        var year1 = value + joinNet;
        var shaky = (later.varPaid ? later.varPaid * 1 : 0) + (r.stock || 0);
        res.push({ i: k, name: r.name ? TB.esc(r.name) : "Offer " + (k + 1), r: r, run: later, cash: cash, cashMonth: cash / 12, fixedMonth: L.monthly, stockNet: stockNet,
          joinNet: joinNet, joinTax: joinTax, ben: r.ben || 0, value: value, year1: year1, tax: L.taxAll - L.taxExtra, claw: r.claw || 0, join: r.join || 0,
          varPaid: later.varPaid, shaky: shaky, taxFixed: L.taxFixed });
      });
      if (err) return { empty: true, emptySub: err };

      var best = res.slice().sort(function (a, b) { return b.value - a.value; }), win = best[0], second = best[1];
      var best1 = res.slice().sort(function (a, b) { return b.year1 - a.year1; })[0];
      var maxV = Math.max.apply(null, res.map(function (x) { return x.value; }));
      var cmp = res.map(function (x) {
        return { label: x.name, value: x.cashMonth, win: x === win, bar: x.value / maxV,
          rows: [["Fixed pay in hand a month", x.fixedMonth], ["Cash a year, later years", x.cash], ["Cash a year, first year", x.cash + x.joinNet],
            x.stockNet ? ["Stock after tax a year", x.stockNet] : null, x.ben ? ["Benefits a year", x.ben] : null, ["Total value a year", x.value]] };
      });

      var tab = [
        ["Fixed pay a year (CTC)"].concat(res.map(function (x) { return x.r.fixed; })),
        ["Variable pay at target"].concat(res.map(function (x) { return x.r.vr || 0; })),
        ["Variable pay you expect"].concat(res.map(function (x) { return x.varPaid; })),
        ["Tax a year on salary, " + (rg === "new" ? "new" : "old") + " regime"].concat(res.map(function (x) { return -x.tax; })),
        ["Fixed pay in hand a month"].concat(res.map(function (x) { return x.fixedMonth; })),
        { cls: "hi", cells: ["Cash in hand a month, with variable pay"].concat(res.map(function (x) { return x.cashMonth; })) },
        ["Cash in hand a year, later years"].concat(res.map(function (x) { return x.cash; })),
        ["Joining bonus after tax"].concat(res.map(function (x) { return x.join ? x.joinNet : "none"; })),
        { cls: "hi", cells: ["Cash in hand, first year"].concat(res.map(function (x) { return x.cash + x.joinNet; })) },
        ["Stock after tax a year"].concat(res.map(function (x) { return x.r.stock ? x.stockNet : "none"; })),
        ["Benefits a year"].concat(res.map(function (x) { return x.ben || "none"; })),
        { cls: "hi", cells: ["Total value a year, later years"].concat(res.map(function (x) { return x.value; })) },
        { cls: "hi", cells: ["Total value, first year"].concat(res.map(function (x) { return x.year1; })) }
      ];

      // Why the winner wins.
      var reasons = [], d = win.value - second.value;
      var dCash = win.cash - second.cash, dStock = win.stockNet - second.stockNet, dBen = win.ben - second.ben;
      reasons.push(win.name + " is worth " + M(d) + " a year more than " + second.name + " in later years: " + M(win.value) + " against " + M(second.value) + ".");
      if (Math.abs(dCash) > 1) reasons.push("Cash after tax is " + M(Math.abs(dCash)) + " a year " + (dCash > 0 ? "higher" : "lower") + " (" + M(Math.abs(dCash) / 12) + " a month).");
      if (Math.abs(dStock) > 1) reasons.push("Stock after tax is " + M(Math.abs(dStock)) + " a year " + (dStock > 0 ? "higher" : "lower") + ", but its value is your own estimate and can fall.");
      if (Math.abs(dBen) > 1) reasons.push("Benefits are worth " + M(Math.abs(dBen)) + " a year " + (dBen > 0 ? "more" : "less") + ".");
      if (win.shaky > second.shaky + 1) reasons.push("More of " + win.name + " depends on variable pay and stock: " + T.pct(win.shaky / (win.cash + win.stockNet + win.tax), 0) + " of its pay before tax, against " + T.pct(second.shaky / (second.cash + second.stockNet + second.tax), 0) + ". Fixed pay in hand is " + M(win.fixedMonth) + " a month against " + M(second.fixedMonth) + ".");
      if (win.fixedMonth < second.fixedMonth) reasons.push("The other offer pays more every month in fixed pay (" + M(second.fixedMonth) + " against " + M(win.fixedMonth) + "), so " + win.name + " only wins if you receive the variable pay and stock you expect.");
      if (best1 !== win) reasons.push("In the first year " + best1.name + " is ahead by " + M(best1.year1 - win.year1) + " because of its joining bonus.");
      var claws = res.filter(function (x) { return x.join && x.claw; });
      var risk = claws.length ? "<b>Joining bonus.</b> " + claws.map(function (x) { return x.name + ": you repay " + M(x.join) + " if you leave within " + x.claw + " months"; }).join("; ") + ". The first-year figures assume you stay." : "";

      var verdict = best.length > 1 && d < 1 ? "The offers are about equal" : win.name + " wins by <em>" + M(d) + "</em> a year";
      var work = [];
      res.forEach(function (x) {
        work.push([x.name, "Fixed pay " + M(x.r.fixed) + (x.r.vr ? " + variable " + M(x.r.vr) + " at " + (x.r._p ? x.r.pay : 100) + "%" : "") + ": taxable fixed pay " + M(x.run.gross) + ", your PF " + M(x.run.eePf) + (x.run.pt.annual ? ", professional tax " + M(x.run.pt.annual) : "") + ", tax " + M(x.tax), x.cash]);
        if (x.r.stock) work.push([x.name + ": stock", "Taxed as salary when it vests, at your slab: tax on it " + M(x.r.stock - x.stockNet), x.stockNet]);
        if (x.join) work.push([x.name + ": joining bonus", "Tax on it " + M(x.joinTax), x.joinNet]);
      });
      work.push(["Total value a year", "Cash after tax + stock after tax + benefits you listed. Joining bonus is counted only in the first year", win.value]);

      var hint = risk;
      var capd = res.filter(function (x) { return x.r.pf === "cap"; });
      if (capd.length && capd.length < res.length) hint += " <b>PF.</b> " + capd.map(function (x) { return x.name; }).join(", ") + " pay" + (capd.length === 1 ? "s" : "") + " PF on the wage ceiling only, which puts more cash in hand and less into your PF account. The money in your PF account is not counted here.";

      var out = {
        verdict: verdict,
        sub: res.map(function (x) { return x.name + ": " + M(x.cashMonth) + " a month in cash"; }).join(". ") + ". Value counts cash after tax, stock after tax and benefits, in the " + (rg === "new" ? "new" : "old") + " regime.",
        cmp: cmp,
        table: { head: [""].concat(res.map(function (x) { return x.name; })), rows: tab },
        html: "<ul class=\"bullets\">" + reasons.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>",
        hint: hint, work: work,
        notes: ["Stock is taxed as salary when it vests; any later gain or loss on selling the shares is not counted. Variable pay is counted at the payout you typed.",
          "Benefits are worth what you say they are worth: insurance you would otherwise buy, meal cards, and so on. They are not taxed here."],
        n: { win: win.i + 1, winValue: Math.round(win.value), gap: Math.round(d), best1: best1.i + 1 },
        share: "Comparing job offers: " + win.name + " is worth " + M(d) + " a year more after tax.",
        csv: [[""].concat(res.map(function (x) { return T.strip(x.name); }))].concat(tab.map(function (r) { var c = r.cells || r; return c.map(function (x) { return typeof x === "number" ? Math.round(x) : x; }); }))
      };
      res.forEach(function (x, k) {
        var s = "_" + (k + 1);
        out.n["cash" + s] = Math.round(x.cash); out.n["fixedM" + s] = Math.round(x.fixedMonth * 100) / 100; out.n["value" + s] = Math.round(x.value);
        out.n["year1" + s] = Math.round(x.year1); out.n["stockNet" + s] = Math.round(x.stockNet); out.n["joinNet" + s] = Math.round(x.joinNet); out.n["tax" + s] = x.tax;
        out.n["cashM" + s] = Math.round(x.cashMonth * 100) / 100;
      });
      return out;
    }
  });
})();
