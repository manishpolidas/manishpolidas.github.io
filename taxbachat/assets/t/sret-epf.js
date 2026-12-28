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

  // ---- BEGIN round-88 epf-calculator (the ceiling, before and after)
  // One month's PF at a basic of w: was "cap" (PF held to the old ceiling), "full" (PF on full basic) or "none" (not in PF).
  // PIB 2314111: capped members move to "₹25,000 per month or the actual salary/wages, whichever is lower"; people left out
  // only for earning above ₹15,000 are to be enrolled up to ₹25,000; the most to EPS becomes "8.33% of ₹25,000".
  function ceilPart(w, lim, was, pens) {
    var pfw = was === "full" ? w : Math.min(w, lim), ee = Math.round(pfw * 0.12), eps = pens ? Math.round(Math.min(w, lim) * EPS) : 0;
    return { ee: ee, eps: eps, er: Math.max(0, ee - eps) };
  }
  function ceilDiff(w, was, pens, ctc) {
    var zero = { ee: 0, eps: 0, er: 0 }, a, b;
    if (was === "none") { a = zero; b = w > OLD && w <= CEIL ? ceilPart(w, CEIL, "cap", pens) : zero; }
    else { a = ceilPart(w, OLD, was, pens); b = ceilPart(w, CEIL, was, pens); }
    var d = { a: a, b: b, ee: b.ee - a.ee, eps: b.eps - a.eps, er: b.er - a.er };
    d.cut = d.ee + (ctc ? d.er + d.eps : 0);                 // fall in monthly pay, before tax
    d.pf = d.ee + d.er;                                      // extra into the EPF balance
    // Pension a month for each later year of service: from nothing extra to the new ceiling's figure (not confirmed which).
    d.penHi = pens && d.eps ? Math.round((Math.min(w, CEIL) - (was === "none" ? 0 : Math.min(w, OLD))) / 70) : 0;
    d.penLo = pens && was === "none" && d.eps ? Math.round(Math.min(w, OLD) / 70) : 0;
    return d;
  }
  function ceilHtml(d, w, was, pens, ctc) {
    var M = T.money, h, p = [], from = D.ceil_from || "17 September 2026";
    var way = function (n) { return n < 0 ? "−" + M(-n) : M(n); };
    if (!d.ee && !d.eps) {
      h = "The ₹25,000 ceiling changes nothing for you";
      p.push(w <= OLD ? "Your basic and DA of " + M(w) + " a month is within the old " + M(OLD) + " ceiling." :
        was === "none" ? "Your basic and DA of " + M(w) + " a month is above " + M(CEIL) + ", so the new ceiling does not bring you into PF by itself." :
        "You are not in the pension scheme and PF is already paid on your full basic.");
      return '<div lang="en-IN"><h3>' + h + "</h3><p>" + p[0] + "</p></div>";
    }
    h = d.cut ? "The new ceiling: " + M(d.cut) + " a month less in hand, " + M(d.ee + d.er + d.eps) + " more into PF and pension" :
      "The new ceiling: the same pay in hand, but " + M(d.eps) + " a month moves from PF to pension";
    var t = T.table({ head: ["Each month", "Before", "From " + from, "Change"], rows: [
      ["Your PF, cut from pay", d.a.ee, d.b.ee, way(d.ee)],
      ["Employer’s money to your PF", d.a.er, d.b.er, way(d.er)],
      ["Employer’s money to the pension scheme", d.a.eps, d.b.eps, way(d.eps)],
      { cls: "hi", cells: ["Total for your retirement", d.a.ee + d.a.er + d.a.eps, d.b.ee + d.b.er + d.b.eps, way(d.ee + d.er + d.eps)] }] });
    if (d.cut) p.push(ctc ? "Your employer’s share is inside your CTC, so its rise is counted as coming out of your pay too." :
      "This assumes your employer pays its bigger share on top. If the employer’s PF is inside your CTC, tick the box to see the bigger cut.");
    if (d.cut) p.push("The fall in pay is before tax. Your tax may fall a little too.");
    if (d.penHi) p.push("<b>Pension: not confirmed.</b> Each later year of service could add " + (d.penLo ? M(d.penLo) + " to " + M(d.penHi) : "up to " + M(d.penHi) + ", or nothing,") +
      (was === "none" ? " a month to your pension from 58" : " extra a month to your pension from 58") +
      ". It depends on whether the 2026 scheme values those years at " + M(CEIL) + " or " + M(OLD) + ". We could not read that rule, and the ÷ 70 formula is from the 1995 scheme. You also need ten years of service. Ask EPFO.");
    if (was === "full" && pens) p.push("This assumes you were already in the pension scheme before " + from + ".");
    if (was === "none") p.push("This applies if you were left out only because you earned more than " + M(OLD) + ", and you meet EPFO’s other conditions.");
    return '<div lang="en-IN"><h3>' + h + "</h3>" + t + '<ul class="bullets">' + p.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
  }
  // ---- END round-88 epf-calculator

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

      // round-88: only when the visitor says how PF was paid before the ceiling rose
      var was = v.cwas === "cap" || v.cwas === "full" || v.cwas === "none" ? v.cwas : "", inP = member && v.age < EPS_AGE;
      var cd = was ? ceilDiff(W0, was, inP, !!v.cctc) : null;

      var head = ["Age", "Basic and DA a month", "You put in", "Employer to EPF", "To EPS", "Interest", "Balance"].concat(anyTax ? ["Taxable interest"] : []);
      var big = function (x) { return x >= 1e7 ? T.short(x) : T.money(x); };
      return {
        verdict: "Your EPF at " + ageTxt(ret) + ": <em>" + big(Math.round(b)) + "</em>",
        sub: "You put in " + T.money(ownT) + ", your employer " + T.money(erT) + ", and interest adds " + T.money(intT) + "." +
          (!member ? " You aren’t in EPS, so there is no EPS pension." : pension ? " Plus an EPS pension of about " + pTxt + " a month from 58." : " Less than 10 years in EPS, so no EPS pension: you get a lump sum instead.") +
          // round-109 H34: the rate is in a fold, so the answer names it and the year it was declared for
          (r === D.rate / 100 ? " Interest is taken at " + D.rate + "%, the rate declared for " + D.rate_for + ", for every year." : " Interest is taken at " + T.pct(r, 2) + " for every year, as you entered."),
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
        html: cd ? ceilHtml(cd, W0, was, inP, !!v.cctc) : "",
        table: { head: head, rows: rows },
        hint: hint,
        work: work,
        notes: ["EPFO declares the rate after each year: " + D.rate + "% for " + D.rate_for + ". This assumes " + T.pct(r, 2) + " every year.",
          "The wage ceiling is ₹" + CEIL.toLocaleString("en-IN") + " a month from " + (D.ceil_from || "17 September 2026") + "; this assumes it stays there.",
          "Withdraw before five years of continuous service and the payout is taxed, with TDS of 10% if it is ₹50,000 or more.",
          member && v.age + n < EPS_AGE ? "You retire before 58: the EPS pension can start at 58, or from 50 at 4% less for each year short of 58. The 4% is the 1995 scheme’s figure; we could not confirm it for the 2026 scheme." : ""].filter(Boolean),
        n: { corpus: Math.round(b), own: ownT, er: erT, int: intT, eps: epsT, int1: y1.int, tot1: y1.tot, ee1: y1.ee, er1: y1.er, eps1: y1.eps,
          pension: pension, pensionLow: low, service: svc, bonus: bonus, ps: Math.round(ps), tint: tintT, tint1: y1.tint, capEx: capEx, emp1: empYear, years: n,
          cCut: cd ? cd.cut : 0, cPf: cd ? cd.pf : 0, cEps: cd ? cd.eps : 0, cPenLo: cd ? cd.penLo : 0, cPenHi: cd ? cd.penHi : 0 },
        share: "My EPF at " + ageTxt(ret) + ": about " + big(Math.round(b)) + (pension ? ", plus an EPS pension of about " + pTxt + " a month." : "."),
        csv: [head].concat(rows)
      };
    }
  });
})();
