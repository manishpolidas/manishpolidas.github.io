/* Alternate minimum tax (AMT) for a person other than a company, tax year 2026-27: section 206(2) of the Income-tax
   Act, 2025 (old 115JC). Adjusted total income = total income + Chapter VIII-C deductions (sections 138 to 152, not
   149) + the section 46 deduction less the depreciation the assets would have got. AMT = rate x adjusted total
   income, with surcharge (marginal relief at each line) and cess; it is paid when regular tax is less. The excess is
   a credit, set off in a later year up to regular tax less AMT. Rates, lines and the credit period: TB.tax.AMT
   (static/tax.js); a firm's rate: TB.tax.ENTITY.firm; individuals' regular tax: TB.tax.total (old regime). */
(function () {
  var T = TB.T, M = T.money;
  var amt = function (x) { return Math.max(0, Math.round(+x || 0)); };
  var pc = function (x) { return String(Math.round(x * 1000) / 10) + "%"; };

  // Tax before surcharge on x by slabs [[top, rate], ...] (top Infinity for the last).
  function slab(x, s) {
    var t = 0, prev = 0;
    s.forEach(function (b) { if (x > prev) t += (Math.min(x, b[0]) - prev) * b[1]; prev = b[0]; });
    return t;
  }
  // base(x) plus surcharge by the highest line passed, with marginal relief at each line, then cess.
  function withSur(x, base, sur) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(x) * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  TB.tool({
    calc: function (v) {
      var A = TB.tax.AMT, F = TB.tax.ENTITY.firm, L = TB.tax.L;
      var who = ({ huf: 1, firm: 1, coop: 1 })[v.who] ? v.who : "ind";
      var ti = amt(v.ti), ded = amt(v.ded), s46 = amt(v.s46), dep = amt(v.dep), cr = amt(v.cr);
      var age = +v.age || 0, ifsc = v.ifsc === "yes", newRg = v.rg === "new" && (who === "ind" || who === "huf");
      if (!ti && !ded && !s46) return { empty: true, emptySub: "Enter your total income and the deductions you claimed." };

      var add46 = Math.max(0, s46 - dep), ati = ti + ded + add46;

      // Regular tax on total income.
      var Y = TB.tax.YEAR, rg = newRg ? "new" : "old", reg;
      if (who === "ind") reg = TB.tax.total(ti, rg, age, Y);
      else if (who === "huf") {
        // No rebate for an HUF (section 156 is for individuals): slab tax and cess where total() would give one.
        var lim = rg === "new" ? TB.tax.reliefEnd(Y) : L.rebateOld;
        reg = ti <= lim ? Math.round(slab(ti, TB.tax.slabsFor(rg, 0, true, Y).map(function (b) { return [b.to, b.rate]; })) * (1 + L.cess)) : TB.tax.total(ti, rg, 0, Y);
      } else if (who === "firm") reg = withSur(ti, function (x) { return x * F.rate; }, F.sur);
      else reg = withSur(ti, function (x) { return slab(x, A.coopSlabs); }, A.coopSur);

      // AMT on adjusted total income.
      var rate = ifsc ? A.ifsc : who === "coop" ? A.coop : A.rate;
      var sur = who === "firm" ? F.sur : who === "coop" ? A.coopSur : A.indSur;
      var at = withSur(ati, function (x) { return x * rate; }, sur);

      var why = "";
      if (!ded && !s46) why = "none";
      else if (newRg) why = "new";
      else if ((who === "ind" || who === "huf") && ati <= A.freeUpto) why = "small";
      var applies = !why, payAmt = applies && at > reg;
      var made = payAmt ? at - reg : 0;
      var used = payAmt ? 0 : Math.min(cr, Math.max(0, reg - at));
      var pay = payAmt ? at : reg - used, left = cr - used + made;

      var verdict, sub;
      if (payAmt) {
        verdict = "You pay alternate minimum tax: <em>" + M(at) + "</em>";
        sub = "That is " + M(made) + " more than your regular tax of " + M(reg) + ". The " + M(made) + " is a credit for later years, when regular tax is more than AMT, for up to " + A.carryYears + " tax years.";
      } else {
        verdict = "You pay regular tax: <em>" + M(pay) + "</em>";
        if (why === "none") sub = "AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).";
        else if (why === "new") sub = "AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).";
        else if (why === "small") sub = "AMT doesn’t apply: your adjusted total income is not more than " + M(A.freeUpto) + " (section 206(2)(d)(iii)).";
        else sub = "Regular tax of " + M(reg) + " is not less than AMT of " + M(at) + ", so AMT is not due.";
      }

      var rows = [["Adjusted total income", ati], ["Regular tax", reg], ["AMT at " + pc(rate), at], ["Tax payable", pay]];
      if (made) rows.push(["AMT credit made this year", made]);
      if (cr) rows.push(["AMT credit set off this year", used]);
      if (cr || made) rows.push(["AMT credit carried forward", left]);

      var work = [["Total income", "As you entered", ti]];
      if (ded) work.push(["Add: deductions under sections 138 to 152", "Section 206(2)(b)(i)(I)", ded]);
      if (s46) work.push(["Add: section 46 deduction less depreciation", M(s46) + " − " + M(Math.min(dep, s46)), add46]);
      work.push(["Adjusted total income", "Section 206(2)(b)(i)", ati]);
      work.push(["Regular tax, with surcharge and cess", "On total income", reg]);
      work.push(["AMT, with surcharge and cess", pc(rate) + " of adjusted total income", at]);
      if (used) work.push(["Less: AMT credit set off", "Up to regular tax less AMT, section 206(2)(g)", -used]);
      work.push(["Tax payable", payAmt ? "AMT, section 206(2)(a)" : "Regular tax", pay]);

      var notes = [];
      if (applies) notes.push("You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).");
      if (cr && !used) notes.push("No credit can be set off this year: regular tax is not more than AMT.");
      if ((who === "ind" || who === "huf") && !newRg) notes.push("Regular tax is worked out in the old regime, at slab rates.");
      notes.push("No interest is paid on AMT credit (section 206(2)(f)).");

      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
        n: { ati: ati, reg: reg, amt: at, pay: pay, made: made, used: used, left: left, applies: applies ? 1 : 0, rate: rate },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
