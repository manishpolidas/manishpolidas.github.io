/* Income tax calculator: income by head, both regimes side by side, the cheaper one and why, and the tax still to
   pay or the refund. TB.tax does the tax itself; this script works out each head and what each regime lets you
   take off, then finds the old-regime deductions at which the two regimes cost the same. */
(function () {
  var T = TB.T, money = T.money;
  var sum = function (a) { return a.reduce(function (s, x) { return s + (x ? x[1] : 0); }, 0); };
  var list = function (a) {
    return a.filter(function (x) { return x && x[1]; }).map(function (x) { return x[0] + " " + money(x[1]); }).join(", ");
  };
  var SP = ["stcg111a", "ltcg112a", "ltcg112", "ltcg112idx", "vda", "lottery"];

  // ---- BEGIN round 116 J6: one next action, only once some tax paid is typed (0 counts). TB.itax.nextStep decides.
  function nextHtml(s, biz) {
    var by = TB.itax.words(s.by), pay = "<b>Pay <em>" + money(s.amt) + "</em> by " + by + "</b>";
    var adv = '<br><a href="../advance-tax-calculator/">Work out your advance tax</a>', p = "";
    if (s.k === "refund") p = "<b>File your return by " + by + " to get " + money(s.amt) + " back.</b>";
    else if (s.k === "done") p = "<b>Nothing more to pay. File your return by " + by + ".</b>";
    else if (s.k === "senior") p = "<span>Residents aged 60 or more with no business or professional income don’t pay advance tax. Pay the " + money(s.amt) + " as self-assessment tax before you file, by " + by + ", and no interest runs.</span>";
    else if (s.k === "adv") p = pay + adv;
    else if (s.k === "late") p = pay + "<br><span>The last instalment was due on 15 March, but tax paid by 31 March still counts as advance tax, which keeps interest under 234B away.</span>";
    else p = pay + "<br><span>Pay it as self-assessment tax before you file</span>";
    return "<p>" + p + "</p>" + (s.k === "adv" && biz && s.by.slice(5) !== "03-15" ?
      '<p class="small">Presumptive means 44AD or 44ADA (now section 58): all of it is paid in one go by 15 March</p>' : "");
  }
  // ---- END round 116 J6

  var ctx = TB.tool({
    followYear: true,
    calc: function (v) {
      var g = function (k) { return Math.max(0, +v[k] || 0); };
      // yk is the engine's key for the year: "next" once static/tax.js holds the Budget's figures and that year is picked.
      var X = TB.tax.NEXT, nx = !!X && v.year === X.year;
      var year = nx || TB.tax.YEARS.indexOf(v.year) >= 0 ? v.year : TB.tax.YEAR, y0 = +year.slice(0, 4), yk = TB.tax.yearKey(year), yl = nx ? X.label : year;
      var L = TB.tax.limitsFor(yk), reb = TB.tax.rebateFor(yk), stdN = TB.tax.stdFor(yk), cess = T.pct(L.cess);
      var age = Math.round(g("age")), res = v.res !== "nr", senior = res && age >= 60, fix = [];

      // Salary. Tax-free allowances and professional tax count only in the old regime.
      var sal = g("salary"), exRaw = g("hraex") + g("lta") + g("oexempt"), exempt = Math.min(sal, exRaw);
      if (exRaw > sal) fix.push("Your tax-free allowances came to more than your salary, so we counted " + money(exempt) + ".");
      var pt = Math.min(g("pt"), 2500, sal - exempt);
      if (g("pt") > 2500) fix.push("Professional tax is at most ₹2,500 a year, so we counted ₹2,500.");
      // Employer NPS, 80CCD(2) (now 124): 14% of basic and DA in the new regime (10% for private employers before
      // 2024-25), 10% in the old (14% for government staff). With no basic pay given, basic is taken as half the salary.
      var govt = v.emp === "govt", basic = g("basic"), enps = Math.min(g("enps"), sal);
      var rN = y0 >= 2024 || govt ? 0.14 : 0.1, rO = govt ? 0.14 : 0.1;
      var basicGuess = !basic && enps > 0;
      if (basicGuess) basic = Math.round(sal * 0.5);
      var npsN = Math.min(enps, Math.round(basic * rN)), npsO = Math.min(enps, Math.round(basic * rO));
      if (basicGuess) fix.push("You left basic pay blank, so we took it as half your salary (" + money(basic) + ") to cap your employer’s NPS. Type the figure from your payslip for an exact answer.");
      if (g("enps") > sal) fix.push("Your employer’s NPS contribution is part of your gross salary, so it can’t be more than it.");

      // House property. A let-out home: rent less municipal tax, less 30%, less all the interest (a loss is
      // possible). The home you live in: interest up to ₹2 lakh, old regime only.
      var lrent = g("lrent"), mtax = g("mtax"), lint = g("lint"), home = g("home");
      var nav = Math.max(0, lrent - mtax), r30 = Math.round(nav * 0.3), letOut = nav - r30 - lint, soi = Math.min(home, L.home24b);
      if (mtax > lrent && lrent) fix.push("Municipal tax is more than the rent, so the let-out home’s value is nil before interest.");

      // Other income at slab rates. Family pension: a third comes off, up to ₹25,000 new (₹15,000 before
      // 2024-25) and ₹15,000 old.
      var sav = g("sav"), fd = g("fd"), div = g("div"), fpen = g("fpen"), biz = g("biz"), stslab = g("stcgslab"), oth = g("oth");
      var third = Math.round(fpen / 3), fpN = Math.min(third, y0 >= 2024 ? 25000 : 15000), fpO = Math.min(third, 15000);
      var parts = function (fp) {
        return [["interest", sav + fd], ["family pension after its deduction of " + money(fp), fpen - fp], ["business or profession", biz],
          ["short-term gains at slab rates", stslab], ["other income", oth], ["dividends", div]];
      };
      var slabN = sav + fd + fpen - fpN + biz + stslab + oth, slabO = sav + fd + fpen - fpO + biz + stslab + oth;

      var sp = {}, spSum = 0;
      SP.forEach(function (k) { sp[k] = g(k); spSum += sp[k]; });
      var income = sal + lrent + sav + fd + div + fpen + biz + stslab + oth + spSum;
      var anyDed = ["c80", "nps1b", "d80", "d80p", "e80", "g80", "odd", "dboth", "home", "hraex", "lta", "pt", "lint"].some(g);
      if (!income) return { empty: true, emptySub: anyDed ? "Add your income first: deductions only come off income." :
        "Enter your gross salary, or open a group below for other income." };

      // Deductions. Old regime: 80C and the rest, within their limits. Both regimes: employer NPS, 80CCH, 80JJAA.
      var tta = senior ? 0 : Math.min(sav, L.tta), ttb = senior ? Math.min(sav + fd, L.ttb) : 0;
      // 80D for you and your family: ₹50,000 if anyone it covers is a senior citizen, you or your spouse (126(8)(a))
      var d80 = Math.min(g("d80"), (res && age >= 60) || v.spsen ? L.d80Senior : L.d80) + Math.min(g("d80p"), v.parsen ? L.d80Senior : L.d80);
      // Your own NPS: ₹50,000 under 80CCD(1B); above that, 80CCD(1) inside the ₹1.5 lakh 80C limit, up to 10% of basic pay
      // (half the salary if basic is blank) or, with no salary, 20% of gross income (TB.tax.npsOwn, shared with the other pages).
      var nb = sal ? (v._given && v._given.basic || basic ? basic : Math.round(sal * 0.5)) : 0;
      var npsSp = TB.tax.npsOwn(g("nps1b"), sal ? 0.1 * nb : 0.2 * income, g("c80"), null, L);
      var DO = [["80C", Math.min(g("c80"), L.c80)], ["80CCD(1)", npsSp.ccd1In], ["80CCD(1B)", npsSp.b1], ["80D", d80], ["80E", g("e80")],
        ["80G", g("g80")], [senior ? "80TTB" : "80TTA", tta + ttb], ["other deductions", g("odd")], ["employer NPS", npsO],
        ["80CCH and 80JJAA", g("dboth")]];
      var DN = [["employer NPS", npsN], ["80CCH and 80JJAA", g("dboth")]];
      if (g("c80") > L.c80) fix.push("80C is capped at " + T.lakh(L.c80) + ", so we counted " + money(L.c80) + ".");
      if (g("nps1b") > L.nps1b) {
        if (npsSp.ccd1In) fix.push("Your own NPS over " + money(L.nps1b) + " counts under 80CCD(1), inside the " + T.lakh(L.c80) + " 80C limit: we counted " + money(npsSp.b1) + " under 80CCD(1B) and " + money(npsSp.ccd1In) + " under 80CCD(1).");
        else if (npsSp.ccd1) fix.push("80CCD(1B) is capped at " + money(L.nps1b) + ". Your NPS above it counts under 80CCD(1), but that shares the " + T.lakh(L.c80) + " 80C limit, which is already full.");
        else fix.push("80CCD(1B) is capped at " + money(L.nps1b) + ". NPS above it counts under 80CCD(1) only up to 10% of basic pay, which leaves nothing here.");
      }

      var base = { year: yk, age: age, resident: res, div: div };
      SP.forEach(function (k) { base[k] = sp[k]; });
      var run = function (o) { return TB.tax.compute(Object.assign({}, base, o)); };
      var N = run({ regime: "new", salary: sal, hp: letOut, other: slabN, dedNew: sum(DN) });
      var O = run({ regime: "old", salary: sal - exempt - pt, hp: letOut - soi, other: slabO, dedOld: sum(DO) });

      // Break-even: slab income in the old regime with none of its own deductions and exemptions (X0), and the
      // amount of them at which its tax comes down to the new regime's.
      var O0 = run({ regime: "old", salary: sal, hp: Math.max(0, letOut), other: slabO, dedOld: npsO + g("dboth") });
      var X0 = O0.normal, claim = Math.max(0, X0 - O.normal), NT = N.total, be = null;
      var oldAt = function (D) {
        return run({ regime: "old", salary: 0, std: 0, hp: 0, other: O0.gross - Math.min(div, O0.gross), div: Math.min(div, O0.gross),
          dedOld: O0.ded + D }).total;
      };
      if (oldAt(0) <= NT) be = 0;
      else if (oldAt(X0) <= NT) {
        var lo = 0, hi = X0;
        while (hi - lo > 1) { var mid = Math.floor((lo + hi) / 2); if (oldAt(mid) > NT) lo = mid; else hi = mid; }
        be = hi;
        if (be % 1000 === 999) be += 1;   // a rupee short of a round figure: show the round figure, as the salary pages do
      }
      var beR = be; // exact rupee, as on the salary pages

      var best = O.total < N.total ? "old" : "new", diff = Math.abs(N.total - O.total), W = best === "old" ? O : N;
      var paid = g("tds") + g("tcs") + g("adv"), due = W.total - paid;
      var rg = function (k) { return k === "old" ? "old regime" : "new regime"; };

      // The headline and why.
      var verdict, sub, hint;
      if (!N.total && !O.total) {
        verdict = "Your tax: <em>nil</em>";
        sub = "Neither regime charges tax on this income for " + year + "." + (paid ? " The " + money(paid) + " of tax you’ve paid comes back as a refund when you file." : "");
        hint = res && N.ti <= reb.upto && N.ti > TB.tax.slabsFor("new", age, res, yk)[0].to ? "<b>Why it’s nil.</b> Your taxable income is " + money(N.ti) + " in the new regime: the rebate covers the tax on income up to " + T.lakh(reb.upto) + " for residents." : "";
      } else {
        verdict = "Your tax: <em>" + money(W.total) + "</em>" + (diff ? " in the " + rg(best) : " in either regime");
        sub = (diff ? "The " + rg(best) + " costs " + money(diff) + " less than the " + rg(best === "old" ? "new" : "old") + ". " : "Both regimes cost the same. ") +
          (!paid ? "That is " + T.pct(W.total / Math.max(1, W.ti), 1) + " of your total income of " + money(W.ti) + "." :
            due > 0 ? "After the " + money(paid) + " of TDS, TCS and advance tax you’ve paid, " + money(due) + " is still to pay." :
              due < 0 ? "You’ve paid " + money(paid) + " in TDS, TCS and advance tax, so " + money(-due) + " comes back as a refund." :
                "The TDS, TCS and advance tax you’ve paid covers it exactly.");
        var you = claim ? "Your old-regime deductions and exemptions take " + money(claim) + " off your income" : "You claim nothing that only the old regime allows";
        if (!diff) hint = "<b>A tie.</b> The new regime is the default, so you needn’t do anything to stay in it.";
        else if (best === "old") hint = "<b>Why the old regime wins.</b> " + you + ". At your income the old regime starts to win once they pass " +
          money(beR) + (claim - beR >= 1 ? ", and you’re " + money(claim - beR) + " past that." : ".") +
          " To use it, pick the old regime in a return filed by the due date" + (biz ? ", and opt out of the new regime in the form the e-filing portal gives you, before that date" : "") + ".";
        else if (!NT) hint = "<b>Why the new regime wins.</b> It charges you nothing" + (res && N.ti <= reb.upto ? ": the rebate covers the tax on taxable income up to " + T.lakh(reb.upto) : "") +
          ". The old regime could at best match it, however much you claim.";
        else if (be == null) hint = "<b>Why the new regime wins.</b> " + you + (claim ? ", but at" : ". At") + " your income the old regime can’t catch up however much you claim: most of your tax is on income the deductions can’t touch.";
        else hint = "<b>Why the new regime wins.</b> " + you + (claim ? ", but at your income the old regime wins only once they pass " + money(beR) +
          ": " + money(Math.max(0, beR - claim)) + " more than you have." : ". At your income the old regime wins only once HRA, 80C, 80D, home-loan interest and the like come to more than " + money(beR) + ".") +
          " The new regime’s lower rates" + (sal ? " and " + money(stdN) + " standard deduction" : "") + " are worth more to you.";
      }

      // Both regimes, side by side.
      var mx = Math.max(N.total, O.total, 1);
      var box = function (r, k) {
        var d = r.total - paid;
        return { label: k === "new" ? "New regime" : "Old regime", value: r.total, win: diff > 0 && best === k, bar: r.total / mx,
          rows: [["Taxable income", r.ti], ["Deductions", r.std + r.ded + (k === "old" ? exempt + pt : 0)],
            paid ? [d >= 0 ? "Still to pay" : "Refund", Math.abs(d)] : ["Share of income", T.pct(r.total / Math.max(1, r.ti), 1)]] };
      };
      var line = function (label, a, b, keep) { return keep || a || b ? [label, a, b] : null; };
      var trows = [
        line("Salary, after what comes off it", N.salary - N.std, O.salary - O.std, sal),
        line("House property", N.hp, O.hp),
        line("Other income at slab rates", N.other, O.other),
        line("Deductions", N.ded ? -N.ded : 0, O.ded ? -O.ded : 0),
        line("Income at slab rates", N.normal, O.normal, true),
        line("Gains and winnings at special rates", spSum, spSum),
        line("Total income", N.ti, O.ti, true),
        line("Tax at slab rates", N.slabTax, O.slabTax, true),
        line("Tax at special rates", N.specialTax, O.specialTax),
        line("Rebate", N.rebate ? -N.rebate : 0, O.rebate ? -O.rebate : 0),
        line("Surcharge", N.surcharge - N.relief, O.surcharge - O.relief),
        line("Cess, " + cess, N.cess, O.cess, true),
        paid ? line("Less TDS, TCS and advance tax", -paid, -paid) : null
      ].filter(Boolean);
      var foot = paid ? ["To pay (refund if below zero)", N.total - paid, O.total - paid] : ["Total tax", N.total, O.total];
      if (paid) trows.push(["Total tax", N.total, O.total]);

      // How we worked it out: each head, then the engine's own lines, for each regime.
      var hpHow = function (k) {
        var s = [];
        if (lrent || lint) s.push("Let-out home: rent " + money(lrent) + (mtax ? " less municipal tax " + money(mtax) : "") + ", less 30% (" + money(r30) + ") and loan interest " + money(lint));
        if (home && k === "old") s.push("less interest on the home you live in, " + money(soi) + (home > L.home24b ? " (capped at " + T.lakh(L.home24b) + ")" : ""));
        if (home && k === "new") s.push("interest on the home you live in doesn’t count in the new regime");
        if (letOut < 0 && k === "new") s.push("a loss can’t reduce other income in the new regime");
        return s.join("; ");
      };
      var work = function (r, k) {
        var out = [[k === "new" ? "New regime" : "Old regime", "Tax year " + yl + (res ? "" : ", non-resident"), ""]];
        if (k === "old" && sal && (exempt || pt)) {
          out.push(["Gross salary", "", sal]);
          if (exempt) out.push(["Less tax-free allowances", list([["HRA", Math.min(g("hraex"), sal)], ["LTA", g("lta")], ["others", g("oexempt")]]), -exempt]);
          if (pt) out.push(["Less professional tax", "Up to ₹2,500", -pt]);
        }
        r.lines.forEach(function (l) {
          var lab = l[0], how = "";
          if (lab === "Salary") { lab = k === "old" && (exempt || pt) ? "Salary after allowances and professional tax" : "Gross salary"; if (k === "old" && (exempt || pt)) return out.push([lab, "", l[1]]); }
          else if (lab === "Standard deduction") how = money(k === "new" ? stdN : L.stdOld) + " on salary or pension";
          else if (/house property/.test(lab)) how = hpHow(k);
          else if (lab === "Other income taxed at slab rates") how = list(parts(k === "new" ? fpN : fpO).map(function (p) { return [p[0][0].toUpperCase() + p[0].slice(1), p[1]]; }));
          else if (lab === "Deductions") how = list(k === "new" ? DN : DO) + (r.ded < sum(k === "new" ? DN : DO) ? ", limited to your income at slab rates" : "");
          out.push([lab, how, l[1]]);
        });
        return out;
      };
      var steps = work(N, "new").concat(work(O, "old"));
      if (paid) steps.push(["Paid so far", list([["TDS", g("tds")], ["TCS", g("tcs")], ["advance and self-assessment tax", g("adv")]]), paid],
        [due >= 0 ? "Still to pay" : "Refund due", due >= 0 ? "Pay it as self-assessment tax before you file" : "Claim it in your return", Math.abs(due)]);
      // The last step is the headline figure: the tax in the cheaper regime.
      steps.push(["Tax in the " + rg(best), diff ? "The cheaper regime" : "The same in either regime", W.total]);

      // Small print.
      var notes = fix.map(function (f) { return "<b>Note.</b> " + f; });
      if ((year === "2023-24" || year === "2024-25") && (sp.stcg111a || sp.ltcg112a || sp.ltcg112 || sp.ltcg112idx))
        notes.push("<b>Check the gains.</b> Before 23 July 2024, short-term gains on shares were taxed at 15%, long-term gains on shares at 10% (over ₹1 lakh in 2023-24) and other long-term gains at 20% with indexation. This calculator uses today’s rates, so for " + year + " the tax on gains may be off.");
      if (biz) notes.push("With business or professional income you can leave the new regime, and come back to it, only once. A chartered accountant can check your accounts and the right return form.");
      if (!res) notes.push("Non-residents get no rebate, no higher exemption at 60 or 80 and no 80TTB, and pay tax only on income earned in India. A tax treaty may cut the rate: see a chartered accountant.");
      if (due >= 10000 && !g("adv") && year === "2026-27" && !(paid || (v._given || {}).tds || (v._given || {}).tcs)) notes.push(TB.itax.noAdvance(res, age, biz > 0)
        ? "As a resident aged 60 or more with no business or professional income, you pay no advance tax: pay what is left as self-assessment tax before you file. See the <a href=\"" + TB.base + "advance-tax-calculator/\">advance tax calculator</a>."
        : "With ₹10,000 or more still to pay after TDS, advance tax may be due: see the <a href=\"" + TB.base + "advance-tax-calculator/\">advance tax calculator</a>.");
      if (lint > L.hpLoss && letOut < -L.hpLoss && best === "old") notes.push("In the old regime only " + T.lakh(L.hpLoss) + " of a house property loss comes off other income this year. The rest can be carried forward for eight years if you file on time.");

      // ---- BEGIN round-90: salary is the only income and no tax is entered as paid: the tax spread over 12 months.
      // Shown beside the answer; nothing above changes.
      var tdsMonth = sal && income === sal && !paid && W.total && year === TB.tax.YEAR ? Math.round(W.total / 12) : 0;
      // ---- END round-90
      var csv = [["", "New regime", "Old regime"]].concat(trows.map(function (x) { return [T.strip(x[0]), x[1], x[2]]; }), [foot]);
      if (nx) { verdict = "<span>" + verdict + "</span>" + X.mark; sub = X.note + " <span>" + sub + "</span>"; csv.unshift(["Tax year " + X.label, "", ""]); }
      var gv = v._given || {}, step = paid || gv.tds || gv.tcs || gv.adv ? TB.itax.nextStep({ year: year, total: W.total, tds: g("tds"), tcs: g("tcs"), adv: g("adv"),
        res: res, age: age, biz: biz > 0 }) : null;   // round 116 J6
      return {
        verdict: verdict, sub: sub, hint: hint, step: step, act: step ? nextHtml(step, biz > 0) : "",
        cmp: [box(N, "new"), box(O, "old")],
        rows: tdsMonth ? [["About this much TDS a month, if your employer spreads it over 12 months" +
          (best === "old" ? " and you have told them you want the old regime" : ""), tdsMonth]] : null,
        table: { head: ["", "New regime", "Old regime"], rows: trows, foot: foot },
        work: steps, notes: notes,
        n: { newTax: N.total, oldTax: O.total, bestOld: best === "old" ? 1 : 0, diff: diff, due: due, tiNew: N.ti, tiOld: O.ti,
          dedNew: N.ded, dedOld: O.ded, hpNew: N.hp, hpOld: O.hp, claim: claim, be: be == null ? -1 : be, paid: paid, tdsMonth: tdsMonth },
        text: T.strip(verdict) + "\n" + T.strip(sub) + "\nNew regime: " + money(N.total) + "\nOld regime: " + money(O.total),
        share: "My income tax for " + yl + ": " + money(W.total) + (diff ? " in the " + rg(best) + ", " + money(diff) + " less than the other." : "."),
        csv: csv
      };
    }
  });
  // round 116 J3: "Work it out" on the HRA and share gains boxes, and the result that comes back
  if (ctx && TB.giveBack) TB.giveBack.home(ctx, ["hra-calculator", "share-capital-gains-calculator"]);
})();
