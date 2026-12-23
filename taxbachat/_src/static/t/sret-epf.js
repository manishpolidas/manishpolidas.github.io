/* EPF calculator: the provident fund year by year to retirement, the share that goes to the pension scheme (EPS), the
   EPS pension, interest that becomes taxable above ₹2.5 lakh a year of your own contributions, and the ₹7.5 lakh
   limit on an employer's retirement contributions. Interest: each month's money earns from the month after it goes
   in, and the year's interest is added at the end of the year. */
(function () {
  var T = TB.T, D = T.data() || {};
  var CEIL = D.ceil || 25000, OLD = D.old_ceil || 15000, EPS = D.eps || 0.0833, THR0 = D.thr || 250000, THR2 = D.thr2 || 500000, CAP = D.cap || 750000;
  var EPS_AGE = D.eps_age || 58, MINP = D.min_pension || 1000;
  var yrs = function (n) { return n === 1 ? "1 year" : (Math.round(n * 10) / 10) + " years"; };
  var ageTxt = function (a) { return String(Math.round(a * 10) / 10); };

  TB.tool({
    calc: function (v) {
      if (!v.basic) return { empty: true, emptySub: "Enter your basic pay and DA for the year." };
      if (!v._given.age || v.age < 15 || v.age > 75) return { empty: true, emptySub: "Enter your age, from 15 to 75." };
      var ret = v._given.ret ? v.ret : EPS_AGE;
      if (ret <= v.age) return { empty: true, emptySub: "The age you retire has to be more than your age now." };
      if (ret > 80) return { empty: true, emptySub: "Enter a retirement age up to 80." };
      var r = (v._given.rate ? v.rate : D.rate) / 100;
      if (r <= 0 || r > 0.2) return { empty: true, emptySub: "Check the interest rate: EPF paid " + D.rate + "% for " + D.rate_for + "." };
      var g = v.grow / 100, vp = v.vpf / 100;
      if (g < -0.2 || g > 0.5) return { empty: true, emptySub: "Enter a yearly pay rise between 0% and 50%." };
      if (vp < 0 || vp > 1) return { empty: true, emptySub: "VPF can be up to 100% of your basic pay and DA." };

      var THR = v.noer ? THR2 : THR0;
      var n = Math.max(1, Math.round(ret - v.age)), W0 = v.basic / 12, cap = v.base === "cap", member = v.eps !== "no";
      var b = Math.max(0, v.bal || 0), tb = 0, ownT = 0, erT = 0, epsT = 0, intT = 0, tintT = 0, firstTax = 0;
      var rows = [], epsYears = 0, epsWages = [], y1 = null;
      for (var i = 0; i < n; i++) {
        var a = v.age + i, w = W0 * Math.pow(1 + g, i), pfw = cap ? Math.min(w, CEIL) : w;
        var ee = Math.round(pfw * 0.12), vpm = Math.round(w * vp);
        var inEps = member && a < EPS_AGE;
        var epsm = inEps ? Math.round(Math.min(w, CEIL) * EPS) : 0;
        var er = Math.max(0, Math.round(pfw * 0.12) - epsm), own = ee + vpm, tot = own + er;
        // The EPF rule, shared with the other retirement pages (grow-lib.js): April's money earns 11 months, March's none.
        var int = TB.grow.epfYear(b, tot, r).int;
        // Rule 9D: the part of a year's own contributions above ₹2.5 lakh, and the interest on it from then on, is taxed.
        var exSum = 0;
        for (var m = 1; m <= 12; m++) exSum += Math.max(0, (m - 1) * own - THR);
        var tint = Math.round(r / 12 * (12 * tb + exSum));
        if (tint && !firstTax) firstTax = i + 1;
        tb += Math.max(0, 12 * own - THR) + tint;
        b += 12 * tot + int;
        ownT += 12 * own; erT += 12 * er; epsT += 12 * epsm; intT += int; tintT += tint;
        if (inEps) { epsYears++; epsWages.push(Math.min(w, CEIL)); }
        if (!y1) y1 = { w: w, ee: ee, vp: vpm, eps: epsm, er: er, tot: tot, int: int, tint: tint, own: own };
        rows.push([ageTxt(a), Math.round(w), 12 * own, 12 * er, 12 * epsm, int, Math.round(b), tint]);
      }
      var anyTax = tintT > 0;
      if (!anyTax) rows.forEach(function (x) { x.pop(); });

      // EPS pension: pensionable salary (the last 60 months' average, capped) × service ÷ 70, from 58.
      var past = Math.max(0, v.epsy || 0), svc = past + epsYears, pension = 0, low = 0, ps = 0, bonus = 0;
      var last5 = epsWages.slice(-5);
      ps = last5.length ? last5.reduce(function (s, x) { return s + x; }, 0) / last5.length : Math.min(W0, CEIL);
      if (member && svc >= (D.eps_min_years || 10)) {
        bonus = svc >= (D.bonus_after || 20) ? 2 : 0;
        pension = Math.max(MINP, Math.round(ps * (svc + bonus) / 70));
        low = Math.max(MINP, Math.round((Math.min(ps, OLD) * past + ps * (epsYears + bonus)) / 70));
      }
      var range = pension && low < pension;
      var pTxt = !member ? "Not in EPS" : !pension ? "None" : range ? T.money(low) + " to " + T.money(pension) : T.money(pension);

      // Employer's retirement money this year against the ₹7.5 lakh limit (EPF, EPS, NPS and superannuation).
      var empYear = 12 * (y1.er + y1.eps) + Math.max(0, v.enps || 0), capEx = Math.max(0, empYear - CAP);
      var rg = v.regime === "old" ? "old" : "new", mr = v.salary > 0 ? TB.tax.marginal({ regime: rg, salary: v.salary }, 10000) : 0;
      var taxOnInt = anyTax && v.salary > 0 ? Math.round(tintT * mr) : 0;

      var hint = "";
      if (capEx) hint = "<b>Over the ₹7.5 lakh limit.</b> Your employer’s PF, EPS, NPS and superannuation come to " + T.money(empYear) + " this year, so " + T.money(capEx) + " is taxed as a perk, and so are the returns on it.";
      else if (anyTax) hint = "<b>Some interest is taxed.</b> Your own contributions pass " + T.money(THR) + " a year" + (firstTax > 1 ? " from year " + firstTax : "") + ". The interest on the part above, " + T.money(tintT) + " over the years, is taxed at your slab rate each year" + (taxOnInt ? ", about " + T.money(taxOnInt) + " at your current rate" : "") + ".";
      else if (!member) hint = "<b>Not in EPS.</b> Your employer’s whole 12% goes to your EPF, so the lump sum is bigger, but there is no EPS pension.";
      else if (range) hint = "<b>Your pension depends on a rule not yet clear.</b> " + T.money(pension) + " a month if all your service counts at the ₹" + CEIL.toLocaleString("en-IN") + " ceiling, " + T.money(low) + " if your years before " + (D.ceil_from || "17 September 2026") + " count at ₹15,000.";
      else hint = "<b>Changing jobs?</b> Transfer your PF to the new employer instead of withdrawing it. That keeps the five-year count going for tax and keeps it compounding.";

      var work = [
        ["Basic and DA a month", T.money(v.basic) + " ÷ 12", Math.round(W0)],
        ["You put in 12%", cap && W0 > CEIL ? "Of wages up to ₹" + CEIL.toLocaleString("en-IN") + " a month" : "Of your basic and DA", y1.ee],
        y1.vp ? ["Plus VPF at " + T.pct(vp, 2), "Your employer doesn’t match it", y1.vp] : null,
        ["Your employer’s 12%", "", y1.er + y1.eps],
        y1.eps ? ["Less 8.33% to EPS", "8.33% of " + T.money(Math.min(W0, CEIL)) + "; it goes to the pension scheme until you are 58", -y1.eps] : null,
        ["Into your EPF each month", "Yours and your employer’s", y1.tot],
        ["First year’s interest", T.money(y1.tot) + " × 66 months × " + T.pct(r, 2) + " ÷ 12" + (b && v.bal ? ", plus 12 months on your " + T.money(v.bal) + " balance" : "") + ": each month’s money earns from the month after", y1.int],
        ["Each year after", (g ? "Pay rises " + T.pct(g, 1) + " a year and contributions with it. " : "") + "Interest on the opening balance for 12 months, and on the new money from the month after", ""],
        ["EPF at " + ageTxt(ret), "Your " + T.money(ownT) + ", your employer’s " + T.money(erT) + (v.bal ? ", your " + T.money(v.bal) + " now" : "") + " and " + T.money(intT) + " interest", Math.round(b)]
      ].filter(Boolean);
      if (member && pension) work.push(["EPS pension from 58, a month", T.money(ps) + " × " + yrs(svc) + (bonus ? " plus 2 for 20 years’ service" : "") + " ÷ 70" +
        (range ? ". If your " + yrs(past) + " before " + (D.ceil_from || "17 September 2026") + " count at ₹15,000: " + T.money(low) : ""), pension]);
      else if (member) work.push(["EPS pension", "Less than 10 years in EPS (" + yrs(svc) + "): a lump sum withdrawal benefit instead", ""]);

      var head = ["Age", "Basic and DA a month", "You put in", "Employer to EPF", "To EPS", "Interest", "Balance"].concat(anyTax ? ["Taxable interest"] : []);
      var big = function (x) { return x >= 1e7 ? T.short(x) : T.money(x); };
      return {
        verdict: "Your EPF at " + ageTxt(ret) + ": <em>" + big(Math.round(b)) + "</em>",
        sub: "You put in " + T.money(ownT) + ", your employer " + T.money(erT) + ", and interest adds " + T.money(intT) + "." +
          (!member ? " You aren’t in EPS, so there is no EPS pension." : pension ? " Plus an EPS pension of about " + pTxt + " a month from 58." : " Less than 10 years in EPS, so no EPS pension: you get a lump sum instead."),
        cmp: [
          { label: "EPF lump sum at " + ageTxt(ret), value: Math.round(b), rows: [["Your contributions", ownT], ["Employer’s", erT], ["Interest", intT]].concat(v.bal ? [["Balance now", v.bal]] : []) },
          { label: "EPS pension from 58, a month", value: pTxt, rows: member ? [["Service in EPS", yrs(svc + bonus)], ["Pensionable salary", Math.round(ps)], ["Your employer’s EPS share", epsT]] : [["Joined after 1 September 2014 above the ceiling", "No EPS"]] }
        ],
        rows: [
          ["Counts for 80C this year, old regime", Math.min(12 * y1.own, TB.tax.L.c80)],
          anyTax ? ["Interest taxed over the years", tintT] : null,
          taxOnInt ? ["Tax on it at your current rate", taxOnInt] : null,
          ["Employer’s retirement money this year", empYear],
          capEx ? ["Taxed as a perk (above ₹7.5 lakh)", capEx] : null
        ],
        table: { head: head, rows: rows },
        hint: hint,
        work: work,
        notes: ["EPFO declares the rate after each year: " + D.rate + "% for " + D.rate_for + ". This assumes " + T.pct(r, 2) + " every year.",
          "The wage ceiling is ₹" + CEIL.toLocaleString("en-IN") + " a month from " + (D.ceil_from || "17 September 2026") + "; this assumes it stays there.",
          "Withdraw before five years of continuous service and the payout is taxed, with TDS of 10% if it is ₹50,000 or more.",
          member && v.age + n < EPS_AGE ? "You retire before 58: the EPS pension can start at 58, or from 50 at 4% less for each year short of 58." : ""].filter(Boolean),
        n: { corpus: Math.round(b), own: ownT, er: erT, int: intT, eps: epsT, int1: y1.int, tot1: y1.tot, ee1: y1.ee, er1: y1.er, eps1: y1.eps,
          pension: pension, pensionLow: low, service: svc, bonus: bonus, ps: Math.round(ps), tint: tintT, tint1: y1.tint, capEx: capEx, emp1: empYear, years: n },
        share: "My EPF at " + ageTxt(ret) + ": about " + big(Math.round(b)) + (pension ? ", plus an EPS pension of about " + pTxt + " a month." : "."),
        csv: [head].concat(rows)
      };
    }
  });
})();
