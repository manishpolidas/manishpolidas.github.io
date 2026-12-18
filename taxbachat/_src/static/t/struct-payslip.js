/* Payslip checker: PF, professional tax, TDS, HRA and net pay on one month's payslip. */
(function () {
  var T = TB.T, S = TB.struct, money = T.money;
  var K = function (n) { return Math.round(n); };

  // Professional tax where we could match several sources: the usual monthly amount at a salary above the top band.
  // from: gross a month above which it applies; feb: the February amount where it differs. Everything else gets the general check.
  var PT = {
    MH: { name: "Maharashtra", from: 25000, amt: 200, feb: 300 },
    KA: { name: "Karnataka", from: 25000, amt: 200, feb: 300 },
    GJ: { name: "Gujarat", from: 12000, amt: 200 },
    TG: { name: "Telangana", from: 20001, amt: 200 },
    AP: { name: "Andhra Pradesh", from: 20001, amt: 200 }
  };
  var NONE = { DL: "Delhi", HR: "Haryana", RJ: "Rajasthan", UP: "Uttar Pradesh" };
  var HALF = { TN: "Tamil Nadu", KL: "Kerala" };

  function ceilFor(m) { return m < "2026-09" ? S.PF_CEIL_OLD : m === "2026-09" ? null : S.PF_CEIL; }

  function annual(v, rg, withHra) {
    var months = v.months > 0 ? v.months : 12;
    var gross = (v.basic + v.hra + v.special + v.oth) * months + v.bonus;
    var o = { regime: rg, salary: gross };
    var ex = 0;
    if (rg === "old") {
      if (withHra && v.hra > 0 && v.rent > 0) ex = S.hraExempt(v.basic * months, v.hra * months, v.rent * months / 12, v.city !== "other");
      o.salary = Math.max(0, gross - ex);
      o.dedOld = Math.min(TB.tax.L.c80, v.pf * months) + v.ded + Math.min(2500, v.pt * months);
    }
    var r = TB.tax.compute(o);
    return { tax: r.total, ex: ex, months: months, gross: gross, r: r };
  }

  var LABEL = { ok: "OK", check: "Check", flag: "Flag", skip: "Skipped" };
  function item(st, title, found, todo) { return { st: st, title: title, found: found, todo: todo }; }

  TB.tool({
    calc: function (v) {
      var gross = v.basic + v.hra + v.special + v.oth;
      if (!v.basic || !gross) return { empty: true, emptySub: "Enter at least your basic pay and the other pay lines from one payslip." };
      var rg = v.regime === "old" ? "old" : "new", m = v.month || "2026-11", items = [], n = {};

      // 1. Provident fund
      var ceil = ceilFor(m), cl = ceil == null ? S.PF_CEIL_OLD : ceil;
      var minPF = K(S.PF_RATE * Math.min(v.basic, cl)), fullPF = K(S.PF_RATE * v.basic);
      n.pfMin = minPF; n.pfFull = fullPF;
      var near = function (a, b) { return Math.abs(a - b) <= 2; };
      if (ceil == null) {
        var hiPF = K(S.PF_RATE * Math.min(v.basic, S.PF_CEIL)), loPF = minPF;
        n.pfMin = loPF;
        if (v.pf >= loPF - 2 && v.pf <= Math.max(hiPF, fullPF) + 2) items.push(item("ok", "Provident fund", "Your PF of " + money(v.pf) + " is in the range for September 2026, a split month: " + money(loPF) + " at the old ceiling of ₹15,000 to " + money(hiPF) + " at the new ₹25,000, or up to " + money(fullPF) + " on full basic.", "Nothing to do."));
        else items.push(item("check", "Provident fund", "September 2026 is a split month: the PF wage ceiling rose from ₹15,000 to ₹25,000 on 17 September. For your basic, PF of " + money(v.pf) + " is outside " + money(loPF) + " to " + money(Math.max(hiPF, fullPF)) + ".", "Ask HR how it worked out September’s PF."));
      } else if (!v.pf) {
        items.push(item("check", "Provident fund", "No PF is deducted. 12% of your basic, or of the " + money(cl) + " ceiling, would be " + money(minPF) + " a month.", "Ask HR whether you are covered by the PF scheme or have opted out. Most employees of firms with 20 or more staff are covered."));
      } else if (near(v.pf, minPF) && near(v.pf, fullPF)) {
        items.push(item("ok", "Provident fund", "Your PF of " + money(v.pf) + " is 12% of your basic pay, which is also within the wage ceiling of " + money(cl) + " a month.", "Nothing to do."));
      } else if (near(v.pf, minPF)) {
        items.push(item("ok", "Provident fund", "Your PF of " + money(v.pf) + " is 12% of the wage ceiling (" + money(cl) + " a month), the legal minimum for your basic.", "Nothing to do. Ask HR if you want PF on full basic instead (" + money(fullPF) + "): your take-home falls and your PF savings rise."));
      } else if (near(v.pf, fullPF)) {
        items.push(item("ok", "Provident fund", "Your PF of " + money(v.pf) + " is 12% of your full basic pay, more than the minimum of " + money(minPF) + ".", "Nothing to do. This is your choice with your employer; it raises your PF savings and lowers take-home."));
      } else if (m >= "2026-10" && v.basic > S.PF_CEIL_OLD && near(v.pf, K(S.PF_RATE * S.PF_CEIL_OLD))) {
        items.push(item("check", "Provident fund", "Your PF of " + money(v.pf) + " is 12% of ₹15,000, the old wage ceiling. Since 17 September 2026 the ceiling is ₹25,000, so 12% of it is " + money(K(S.PF_RATE * S.PF_CEIL)) + " for your basic.", "Ask HR whether payroll has applied the new ceiling, and whether the difference will be made up."));
      } else {
        items.push(item("check", "Provident fund", "Your PF of " + money(v.pf) + " is neither 12% of basic (" + money(fullPF) + ") nor 12% of the " + money(cl) + " ceiling (" + money(minPF) + ").", "Check what your payslip calls basic. PF is worked out on basic pay plus dearness allowance; ask HR for the PF wage."));
      }

      // 2. Professional tax
      var st = v.state || "", mon = m.slice(5), pt = v.pt, rule = PT[st], ptItem;
      n.ptExpected = -1;
      if (NONE[st]) {
        n.ptExpected = 0;
        ptItem = pt === 0 ? item("ok", "Professional tax", NONE[st] + " does not charge professional tax, and none is deducted.", "Nothing to do.")
          : item("flag", "Professional tax", NONE[st] + " does not charge professional tax, but " + money(pt) + " is deducted.", "Ask HR why. Money taken for a tax that does not apply in your state should be refunded.");
      } else if (rule) {
        var want = gross >= rule.from ? (rule.feb && mon === "02" ? rule.feb : rule.amt) : null;
        if (want == null) ptItem = item("check", "Professional tax", rule.name + " has lower bands below ₹" + rule.from.toLocaleString("en-IN") + " a month, and your pay is under that. You show " + money(pt) + ".", "Compare it with " + rule.name + "’s professional tax schedule or ask HR.");
        else {
          n.ptExpected = want;
          ptItem = pt === want ? item("ok", "Professional tax", rule.name + " charges " + money(want) + " a month at your pay" + (rule.feb ? " (₹300 in February)" : "") + ", and that is what is deducted.", "Nothing to do. The total is at most ₹2,500 a year.")
            : item("check", "Professional tax", rule.name + " usually charges " + money(want) + " a month at your pay, but your payslip shows " + money(pt) + ".", "Ask HR which slab it used. States set the schedule, and rates have changed recently.");
        }
      } else if (pt > 2500) {
        ptItem = item("flag", "Professional tax", money(pt) + " in a month is more than the ₹2,500 a year that is the most a state can charge.", "Ask HR to correct it.");
      } else if (pt * 12 > 2500 && pt > 0) {
        ptItem = item("check", "Professional tax", money(pt) + " every month would come to " + money(pt * 12) + " a year, over the ₹2,500 limit. " + (HALF[st] ? HALF[st] + " collects it twice a year, so a larger amount in some months can be right." : "Some states collect it in only some months, or a higher amount in February."), "Check the year’s total in your Form 130; it should not pass ₹2,500.");
      } else {
        ptItem = item(st ? "ok" : "check", "Professional tax", pt ? money(pt) + " is deducted, within the ₹2,500 a year limit." : "No professional tax is deducted.", st ? "Nothing to do." : "Pick your state to check it against the state’s usual amount.");
      }
      items.push(ptItem);

      // 3. TDS against the projection
      var A = annual(v, rg, true), B = annual(v, rg === "new" ? "old" : "new", true), W = annual(v, rg, false);
      var exp = K(A.tax / A.months), alt = K(B.tax / A.months), tol = Math.max(500, 0.1 * exp);
      n.tdsExpected = exp; n.tdsAlt = alt; n.annualTax = A.tax;
      var other = rg === "new" ? "old" : "new";
      if (Math.abs(v.tds - exp) <= tol) {
        items.push(item("ok", "Tax deducted (TDS)", "Your TDS of " + money(v.tds) + " is close to " + money(exp) + " a month, your projected tax of " + money(A.tax) + " for the year over " + A.months + " months in the " + rg + " regime.", "Nothing to do. Tell HR about any raise, bonus or new deduction so the rest of the year is adjusted."));
      } else if (v.tds < exp) {
        var matches = Math.abs(v.tds - alt) <= tol && alt !== exp;
        items.push(item(matches ? "check" : "flag", "Tax deducted (TDS)", "Your TDS of " + money(v.tds) + " is below " + money(exp) + " a month, the " + money(A.tax) + " of projected yearly tax spread over " + A.months + " months." + (matches ? " It is close to what the " + other + " regime gives (" + money(alt) + "), so HR may be using that regime." : ""),
          (matches ? "Tell HR which regime you want so TDS follows it. " : "") + "If TDS stays this low you may owe tax when you file, with interest if it is " + money(10000) + " or more. Ask HR for a larger deduction, or pay advance tax."));
      } else if (exp === 0) {
        items.push(item("check", "Tax deducted (TDS)", "On this slip your projected tax for the year is nil in the " + rg + " regime, so no TDS is expected, but " + money(v.tds) + " is deducted." + (Math.abs(v.tds - alt) <= tol ? " That is close to what the " + other + " regime gives (" + money(alt) + "), so HR may be using that regime." : ""),
          "Tell HR which regime you want and ask whether the rebate has been counted. " + (rg === "old" ? "Submit your investment, rent and loan proofs in Form 124. " : "") + "Any extra deducted comes back as a refund when you file, but it is your money in the meantime."));
      } else {
        var matches2 = Math.abs(v.tds - alt) <= tol && alt !== exp;
        items.push(item("check", "Tax deducted (TDS)", "Your TDS of " + money(v.tds) + " is above " + money(exp) + " a month, the " + money(A.tax) + " of projected yearly tax spread over " + A.months + " months." + (matches2 ? " It is close to what the " + other + " regime gives (" + money(alt) + "), so HR may be using that regime." : ""),
          (matches2 ? "Tell HR which regime you want. " : "") + (rg === "old" ? "Submit your investment, rent and loan proofs in Form 124 so HR counts them. " : "") + "Any extra deducted comes back as a refund when you file, but it is your money in the meantime."));
      }

      // 4. HRA
      var diffMonth = (W.tax - A.tax) / A.months;
      if (rg === "new") {
        items.push(item("ok", "HRA exemption", v.hra ? "In the new regime HRA is fully taxable, so no exemption is expected." : "No HRA on the slip, and the new regime gives no exemption anyway.", "Nothing to do. HRA saves tax only in the old regime."));
      } else if (!v.hra) {
        items.push(item("check", "HRA exemption", "Your payslip has no HRA. In the old regime rent can still come off under section 80GG, up to ₹60,000 a year, if you get no HRA at all.", "Claim 80GG in your return if you pay rent; it is not worked out here."));
      } else if (!v.rent) {
        items.push(item("check", "HRA exemption", "You get HRA but entered no rent, so none of it is tax-free in this check.", "If you pay rent, give HR your rent details in Form 124 with receipts, and your landlord’s PAN if rent is over ₹1 lakh a year."));
      } else {
        n.hraEx = K(A.ex);
        if (A.ex <= 0) items.push(item("check", "HRA exemption", "Your rent is under 10% of your basic pay, so none of your HRA is tax-free.", "Nothing to claim; check your rent figure."));
        else if (diffMonth >= 300 && Math.abs(v.tds - W.tax / A.months) < Math.abs(v.tds - exp)) {
          items.push(item("flag", "HRA exemption", "Your TDS of " + money(v.tds) + " matches a calculation with no HRA exemption (" + money(K(W.tax / A.months)) + "). With your rent about " + money(K(A.ex)) + " a year of HRA should be tax-free, which gives " + money(exp) + ".", "Give HR your rent details in Form 124 with receipts, so it counts the exemption. If it is missed, claim it in your return."));
        } else {
          items.push(item("ok", "HRA exemption", "About " + money(K(A.ex)) + " of your HRA is tax-free in a year, the least of your HRA, rent less 10% of basic, and " + (v.city === "other" ? "40%" : "50%") + " of basic. Your TDS is consistent with it being applied.", "Keep rent receipts and the landlord’s details ready for HR’s proof deadline."));
        }
      }

      // 5. Net pay
      var net = gross - v.pf - v.pt - v.tds - v.odd;
      n.netExpected = net;
      var dedAll = v.pf + v.pt + v.tds + v.odd;
      if (net < 0) items.push(item("flag", "Net pay adds up", "The deductions you entered (PF, professional tax, TDS and other deductions, " + money(dedAll) + ") are more than the gross pay of " + money(gross) + ", by " + money(-net) + ". A payslip cannot take more than it pays.",
        "Check each deduction for a typing slip, such as a yearly figure in a monthly line, or an amount entered twice."));
      else if (!v.net) items.push(item("skip", "Net pay adds up", "Add the net pay from your payslip to check the sum. The lines you entered give " + money(net) + ".", "Enter the net pay."));
      else if (Math.abs(v.net - net) <= 1) items.push(item("ok", "Net pay adds up", "Gross " + money(gross) + " less PF, professional tax, TDS and other deductions of " + money(v.pf + v.pt + v.tds + v.odd) + " is " + money(net) + ", as on your slip.", "Nothing to do."));
      else items.push(item("flag", "Net pay adds up", "The lines give " + money(net) + " but the slip shows " + money(v.net) + ", a difference of " + money(Math.abs(v.net - net)) + (v.net < net ? " less" : " more") + ".", "Look for a deduction you did not enter (a loan, an advance, insurance, a reimbursement), or ask HR for a breakdown."));

      // 6. Basic share
      if (v.basic < 0.5 * gross) {
        items.push(item("check", "Basic pay share", "Basic pay is " + T.pct(v.basic / gross, 0) + " of your gross pay. The labour codes expect wages (basic and DA) to be at least half of total pay, and PF and gratuity are worked out on wages.", "Ask HR how it counts wages. Lower basic means less PF and gratuity, but more take-home."));
      } else {
        items.push(item("ok", "Basic pay share", "Basic pay is " + T.pct(v.basic / gross, 0) + " of your gross pay, at least the half the labour codes expect.", "Nothing to do."));
      }

      var cnt = { ok: 0, check: 0, flag: 0, skip: 0 };
      items.forEach(function (x) { cnt[x.st]++; });
      n.ok = cnt.ok; n.check = cnt.check; n.flag = cnt.flag; n.skip = cnt.skip; n.items = items.length;
      var problems = cnt.check + cnt.flag;
      var verdict = problems ? "<em>" + problems + " of " + items.length + "</em> checks need a look" : "<em>All " + (items.length - cnt.skip) + "</em> checks pass";
      var sub = cnt.flag ? cnt.flag + " flagged, " + cnt.check + " to check. The list below says what to do about each." : problems ? cnt.check + " to check. The list below says what to do about each." : "Your payslip looks consistent with the rules for tax year 2026-27.";

      var html = '<ul class="struct-chk">' + items.map(function (x) {
        return '<li class="struct-' + x.st + '"><span class="struct-st">' + LABEL[x.st] + "</span><div><b>" + x.title + "</b><p>" + x.found + '</p><p class="struct-do"><i>What to do:</i> ' + x.todo + "</p></div></li>";
      }).join("") + "</ul>";

      var work = [
        ["Gross pay this month", "Basic, HRA, special and other allowances", gross],
        ["Projected pay for the year", gross > 0 ? "This month’s gross times " + A.months + " months, plus bonus and extras" : "", A.gross]
      ];
      A.r.lines.forEach(function (l) { if (l[0] !== "Salary") work.push(["Tax: " + l[0], "", l[1]]); });
      work.push(["Tax a month", "Total tax divided by " + A.months, exp]);

      return {
        verdict: verdict, sub: sub, html: html,
        rows: [["Projected tax for the year", A.tax], ["Tax a month, " + rg + " regime", exp], ["Tax a month, " + other + " regime", alt], net < 0 ? ["Deductions more than gross pay by", -net] : ["Net pay from the lines you entered", net]],
        work: work, n: n,
        notes: ["A guide from the lines you entered. Payroll also counts perks, other income and deductions it knows of, so a small gap is normal."],
        csv: [["Check", "Result", "Finding", "What to do"]].concat(items.map(function (x) { return [x.title, LABEL[x.st], T.strip(x.found), T.strip(x.todo)]; })),
        share: "I checked my payslip: " + (problems ? problems + " of " + items.length + " checks need a look." : "all checks pass.")
      };
    }
  });
})();
