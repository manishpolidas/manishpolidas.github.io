/* 8th Pay Commission what-if (tools/pay_commission.py). The factor, the new DA, the new HRA rate and both dates are the visitor's guesses.
   HRA today: 30%, 20%, 10% for X, Y, Z cities, the rates once DA crosses 50% (PIB, PRID 1494113). Tax from TB.tax.compute. */
(function () {
  var M = TB.T.money, D = TB.DA, B = TB.biz, HRA = { x: 30, y: 20, z: 10, none: 0 };
  var FIRST = "2026-01-01", MAX_MONTHS = 60;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var num = function (x) { return (+x).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var ask = function (s) { return { empty: true, emptySub: s }; };
  var yl = function (y) { return y + "-" + String(y + 1).slice(2); };

  TB.tool({
    calc: function (v) {
      var g = function (k) { return v._given ? !!v._given[k] : v[k] != null; };
      var basic = n0(v.basic), fit = n0(v.fit), oth = n0(v.oth);
      if (!basic) return ask("Enter your basic pay for one month.");
      if (!g("da")) return ask("Enter the DA you get now, in %.");
      if (!fit) return ask("Enter your own guess of the fitment factor. No official figure exists.");
      if (fit < 1 || fit > 5) return ask("Enter a fitment factor between 1 and 5.");
      if (!g("nda")) return ask("Enter your guess of the DA after the change. Type 0 if you think it starts again from zero.");
      var da = n0(v.da), nda = n0(v.nda), h = HRA[v.city] != null ? HRA[v.city] : HRA.x, nh = h ? (g("nhra") ? n0(v.nhra) : h) : 0;
      if (da > 200 || nda > 200) return ask("Enter a DA of 200% or less.");
      if (nh > 100) return ask("Enter an HRA rate of 100% or less.");
      var s = B.day(v.start) == null ? null : v.start, p = B.day(v.paid) == null ? null : v.paid;
      if (s && s < FIRST) return ask("Choose a start date on or after 1 January 2026.");
      if (s && p && D.idx(p) < D.idx(s)) return ask("Choose a first payday that is not before the start month.");
      if (s && p && D.idx(p) - D.idx(s) > MAX_MONTHS) return ask("Choose dates that are at most five years apart.");

      var nb = basic * fit;
      var core = function (r) { return basic * (1 + r / 100); };                 // basic and DA today
      var hNow = basic * h / 100, hNew = nb * nh / 100, cNew = nb * (1 + nda / 100);
      var now = core(da) + hNow + oth, neu = cNew + hNew + oth, up = neu - now;
      var tax = function (sal, y) {
        return TB.tax.compute({ regime: v.rg === "old" ? "old" : "new", year: y || TB.tax.YEAR, salary: Math.max(0, sal), dedOld: n0(v.ded), dedNew: 0 }).total;
      };
      var tNow = tax(now * 12), tNew = tax(neu * 12), upNet = up - (tNew - tNow) / 12;

      var W = [["New basic pay", M(basic) + " × " + num(fit) + " (your guess)", M(nb)], ["Basic and DA today", "DA at " + num(da) + "%", M(core(da))],
        ["Basic and DA in the what-if", "DA at " + num(nda) + "% (your guess)", M(cNew)], ["HRA today", num(h) + "% of basic", M(hNow)],
        ["HRA in the what-if", num(nh) + "% of the new basic" + (g("nhra") && h ? " (your guess)" : ""), M(hNew)]];
      if (oth) W.push(["Other allowances", "Kept the same", M(oth)]);
      W.push(["Tax on a full year today", "12 months, " + (v.rg === "old" ? "old" : "new") + " regime", M(tNow)], ["Tax on a full year in the what-if", "12 months", M(tNew)]);

      var rows = [["Pay a month today", M(now)], ["Pay a month in your what-if", M(neu)], ["Change a month, before tax", M(up)], ["Change a month, after tax", M(upNet)]];
      var hint = [], arr = 0, tArr = 0, rel = 0, months = 0;
      if (s && p) {
        var a = D.idx(s), b = D.idx(p), ry = D.taxYear(b), by = {}, i;
        var one = function (m) { return cNew - core(D.at(m, da)) + (v.hraarr ? hNew - hNow : 0); };
        var oldPay = function (m) { return core(D.at(m, da)) + hNow + oth; };
        months = b - a;
        for (i = a; i < b; i++) { var y = D.taxYear(i); by[y] = (by[y] || 0) + one(i); arr += one(i); }
        if (arr > 0) {
          var cur = 0, first = ry * 12 + 3, own = 0, early = 0;                    // April of the year the arrears come in
          for (i = first; i < first + 12; i++) cur += i < b ? oldPay(i) : neu;
          var same = by[ry] || 0;
          Object.keys(by).sort().forEach(function (k) {
            W.push(["Arrears for " + yl(+k), v.hraarr ? "Basic, DA and HRA" : "Basic and DA", M(by[k])]);
            if (+k === ry) return;
            var pay = 0;
            for (var j = +k * 12 + 3; j < +k * 12 + 15; j++) pay += oldPay(j);
            var yr = yl(+k) < TB.tax.YEAR ? yl(+k) : TB.tax.YEAR;
            own += tax(pay + by[k], yr) - tax(pay, yr); early += by[k];
          });
          tArr = tax(cur + arr) - tax(cur);
          if (early) rel = Math.max(0, tax(cur + arr) - tax(cur + same) - own);
          rows.push(["Arrears, " + months + (months === 1 ? " month" : " months"), M(arr)], ["Tax on the arrears", M(tArr)]);
          if (rel) rows.push(["Rough relief you could claim", M(rel)]);
          rows.push(["Arrears after tax", M(arr - tArr + rel)]);
          W.push(["Tax the arrears add", "Taxed in " + yl(ry) + ", when they are paid", M(tArr)]);
          if (early) W.push(["Relief for earlier years", "Extra tax now, less the tax each earlier year would have had", M(rel)]);
        } else if (months) hint.push("On these guesses there are no arrears: basic and DA would not be higher than what you were paid.");
        else hint.push("The new pay starts and is paid in the same month, so there are no arrears.");
      } else if (s || p) hint.push("Add both dates to see the arrears.");
      if (up <= 0) hint.push("On these guesses your pay does not go up. Your DA today is already " + num(da) + "% of basic, and the what-if folds it in.");
      if (arr > 0 && !v.hraarr && h) hint.push("HRA is left out of the arrears. Tick the box to add it.");

      return {
        verdict: "If your guesses came true: <em>" + M(neu) + "</em> a month",
        sub: "What-if only. Nothing here has been announced. Today you get " + M(now) + ", so that is " + (up >= 0 ? M(up) + " more" : M(-up) + " less") + " before tax" +
          (arr > 0 ? ", with arrears of " + M(arr) : "") + ".",
        rows: rows, work: W, hint: hint.join(" "),
        notes: ["The factor, the new DA and the dates are your guesses, not ours and not the government’s.", "NPS and other cuts are not taken off."],
        csv: [["Item", "Figure"], ["What-if on my own guesses, not an announcement", ""]].concat(rows),
        share: "I tried a what-if for the 8th Pay Commission on TaxBachat. It is a guess, not an announcement.",
        n: { now: Math.round(now), neu: Math.round(neu), up: Math.round(up), upNet: Math.round(upNet), arr: Math.round(arr), months: months, tax: Math.round(tArr), rel: Math.round(rel) }
      };
    }
  });
})();
