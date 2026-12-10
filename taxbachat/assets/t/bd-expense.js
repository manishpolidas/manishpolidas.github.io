/* Business expense calculator: allowed expenses, depreciation, taxable profit, tax in both regimes, presumptive comparison. */
(function () {
  var T = TB.T;
  var RATE = { comp: 0.4, furn: 0.1, car: 0.15, hire: 0.3 };
  var CATN = { rent: "Rent", staff: "Staff", net: "Internet and phone", travel: "Travel", soft: "Software", prof: "Professional fees",
    home: "Home office", int: "Interest", oth: "Other costs", cap: "Capital purchase", pen: "Penalties and personal" };
  var r0 = function (x) { return Math.round(x); };

  function taxOn(profit, v) {
    var other = (v.oth || 0) + profit;           // a business loss is set off against other income, not salary
    other = Math.max(0, other);
    var b = TB.tax.both({ salary: v.sal || 0, other: other, dedOld: v.ded || 0, age: v.age || 30 });
    return b;
  }

  TB.tool({
    calc: function (v) {
      var rows = T.list(v, "exp").filter(function (x) { return x.amt; });
      var assets = T.list(v, "ast").filter(function (x) { return x.open || x.add; });
      if (!v.rec) return { empty: true, emptySub: "Enter your receipts for the year to start." };
      if (!rows.length && !assets.length) return { empty: true, emptySub: "Add at least one expense or asset." };

      var tot = 0, allowed = 0, flags = [], table = [], work = [], dis = { pers: 0, cash: 0, tds: 0, msme: 0, cap: 0, pen: 0 };
      rows.forEach(function (x, n) {
        var cat = x.cat || "oth", amt = x.amt, name = (CATN[cat] || "Cost") + " " + (n + 1);
        tot += amt;
        if (cat === "cap") { dis.cap += amt; flags.push(name + ": a capital purchase is not an expense. Add it under assets for depreciation."); table.push([name, amt, 0, "Capital: use depreciation"]); return; }
        if (cat === "pen") { dis.pen += amt; flags.push(name + ": fines, penalties, tax and personal spending are never allowed."); table.push([name, amt, 0, "Never allowed"]); return; }
        var pp = Math.min(100, Math.max(0, x.pers || 0));
        var pers = r0(amt * pp / 100), left = amt - pers, why = [];
        if (pers) { why.push("personal share " + pp + "%"); }
        var cash = Math.min(x.cash || 0, left);
        if (cash) { left -= cash; dis.cash += cash; why.push("cash above the limit"); flags.push(name + ": " + T.money(cash) + " paid in cash above the limit is not allowed (section 36(4))."); }
        var ms = 0, td = 0;
        if (x.msme) { ms = left; left = 0; dis.msme += ms; why.push("MSME bill unpaid"); flags.push(name + ": allowed only in the year you pay the micro or small supplier (section 37(2)(g)). See the MSME payment tracker."); }
        else if (x.tds) { td = r0(left * 0.3); left -= td; dis.tds += td; why.push("30% for missed TDS"); flags.push(name + ": 30% (" + T.money(td) + ") disallowed until the TDS is deducted and deposited (section 35(b)(i))."); }
        dis.pers += pers;
        allowed += left;
        table.push([name, amt, left, why.length ? why.join(", ") : "Allowed"]);
      });

      var dep = 0, depRows = [];
      assets.forEach(function (a, n) {
        var rate = RATE[a.at || "comp"] || 0.4;
        var base = (a.open || 0) + (a.add || 0);
        var full = (a.open || 0) * rate + (a.add || 0) * rate * (a.half ? 0.5 : 1);
        var pp = Math.min(100, Math.max(0, a.ap || 0));
        var d = r0(full * (100 - pp) / 100);
        dep += d;
        depRows.push(["Asset group " + (n + 1) + ": " + T.pct(rate) + (a.half ? ", half on additions" : "") + (pp ? ", " + pp + "% personal" : ""), d]);
        work.push(["Depreciation, asset group " + (n + 1), T.pct(rate) + " of " + T.money(base) + (a.half ? " (additions at half the rate)" : "") + (pp ? ", less " + pp + "% personal use" : ""), d]);
      });

      var profit = v.rec - allowed - dep;
      var other = (v.oth || 0);
      var tx = taxOn(profit, v);
      var best = tx[tx.best], other_ = tx[tx.best === "new" ? "old" : "new"];

      // presumptive comparison
      var cashr = Math.min(v.cash || 0, v.rec), lowCash = v.rec > 0 && cashr <= v.rec * 0.05;
      var pres = null;
      if (v.kind === "prof") {
        var lim = lowCash ? 7500000 : 5000000;
        if (v.rec <= lim) pres = v.rec * 0.5;
      } else {
        var lim2 = lowCash ? 30000000 : 20000000;
        if (v.rec <= lim2) pres = (v.rec - cashr) * 0.06 + cashr * 0.08;
      }
      var ptax = null, pbest = null;
      if (pres !== null) { var t2 = taxOn(pres, v); pbest = t2[t2.best]; ptax = pbest.total; }

      var disTotal = dis.pers + dis.cash + dis.tds + dis.msme + dis.cap + dis.pen;
      work.unshift(["Receipts", "", v.rec], ["Expenses you listed", "", tot],
        ["Less amounts not allowed", "Personal, cash, TDS, MSME, capital, penalties", -disTotal],
        ["Allowed expenses", "", allowed]);
      work.push(["Taxable business profit", "Receipts less allowed expenses less depreciation", profit]);
      (best.lines || []).forEach(function (l) { work.push([l[0], "", l[1]]); });

      var cmp = [
        { label: "Your books", value: tx.best === "new" ? tx.new.total : tx.old.total, win: pres === null || best.total <= ptax, rows: [["Profit", profit], ["Regime", tx.best === "new" ? "New" : "Old"]] }
      ];
      if (pres !== null) cmp.push({ label: "Presumptive tax", value: ptax, win: ptax < best.total, rows: [["Deemed profit", r0(pres)], ["Regime", pbest && ptax === pbest.total ? "Cheaper of both" : ""]] });

      var verdict = profit < 0 ? "Your business makes a loss of <em>" + T.money(-profit) + "</em>" : "Your taxable profit is <em>" + T.money(profit) + "</em>";
      var sub = "Tax " + T.money(best.total) + " in the " + (tx.best === "new" ? "new" : "old") + " regime";
      if (pres !== null) sub += ptax < best.total ? ". Presumptive tax would cost " + T.money(ptax) + ", " + T.money(best.total - ptax) + " less." : ". Presumptive tax would cost " + T.money(ptax) + "; books save " + T.money(ptax - best.total) + ".";
      else sub += ". Your receipts are above the presumptive limit, so books are required.";
      if (profit < 0) sub += " Set against other income but not salary.";

      var html = flags.length ? "<ul class=\"bd-flag\">" + flags.map(function (f) { return "<li>" + TB.esc(f) + "</li>"; }).join("") + "</ul>" : "";
      return {
        verdict: verdict, sub: sub, cmp: cmp,
        table: { head: ["Expense", "Paid", "Allowed", "Note"], rows: table.map(function (r) { return { cells: r }; }),
          foot: ["Total", tot, allowed, ""] },
        rows: [["Allowed expenses", allowed], ["Depreciation", dep], ["Not allowed", disTotal], ["Tax, new regime", tx.new.total], ["Tax, old regime", tx.old.total]].concat(depRows.length ? [] : []),
        html: html,
        hint: disTotal ? "<b>" + T.money(disTotal) + " of your expenses is not allowed this year.</b> Fixing cash payments, TDS and MSME bills can bring it back." : "",
        work: work,
        notes: ["Depreciation is the group’s rate on its written-down value, with half the rate on additions used for under 180 days. Sales of assets and additional depreciation are not counted."],
        n: { allowed: allowed, dis: disTotal, disPers: dis.pers, disCash: dis.cash, disTds: dis.tds, disMsme: dis.msme, dep: dep, profit: profit,
          taxNew: tx.new.total, taxOld: tx.old.total, pres: pres === null ? -1 : r0(pres), ptax: ptax === null ? -1 : ptax },
        csv: [["Expense", "Paid", "Allowed", "Note"]].concat(table)
      };
    }
  });
})();
