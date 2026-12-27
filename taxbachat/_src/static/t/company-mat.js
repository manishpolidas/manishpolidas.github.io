/* Minimum alternate tax (MAT) on a domestic company's book profit, tax year 2026-27: section 206(1) of the
   Income-tax Act, 2025 (old 115JB) as amended by the Finance Act, 2026 (rate 14%, credit clauses (m) to (p) omitted),
   and section 206(3) as substituted (old 115JAA credit of a company under section 200 or 201: set off up to 25% of
   its tax). Book profit = net profit + additions (206(1)(c)(i) to (x)) - reductions ((xi) to (xvi)), as entered.
   MAT = rate x book profit, with the section 206 surcharge for a domestic company (marginal relief at each line) and
   cess; paid when normal tax is less. Rates: TB.tax.MAT; normal rates and surcharge: TB.tax.ENTITY (static/tax.js).
   See tools/company_mat.py for the quotes. */
(function () {
  var T = TB.T, M = T.money;
  var amt = function (x) { return Math.max(0, Math.round(+x || 0)); };
  var pc = function (x) { return String(Math.round(x * 1000) / 10) + "%"; };

  // base(x) plus surcharge by the highest line passed, with marginal relief at each line above 0, then cess.
  function withSur(x, base, sur) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(x) * (1 + surAt(x));
    sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, base(l[0]) * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  TB.tool({
    calc: function (v) {
      var MT = TB.tax.MAT, E = TB.tax.ENTITY;
      var rg = ({ s200: 1, s201: 1 })[v.rg] ? v.rg : "reg";
      var big = v.big === "yes", ifsc = v.ifsc === "yes";
      var ti = amt(v.ti), np = Math.round(+v.np || 0);
      var txGiven = v._given && ("ntax" in v._given) ? !!v._given.ntax : (v.ntax != null && v.ntax !== "");
      var tx = amt(v.ntax);
      var aTax = amt(v.a_tax), aDep = amt(v.a_dep), rv = Math.min(amt(v.rv), aDep), aOth = amt(v.a_oth);
      var lLoss = amt(v.l_loss), lOth = amt(v.l_oth), cr = amt(v.cr);

      if (!ti && !np && !txGiven && !aTax && !aDep && !aOth)
        return { empty: true, emptySub: "Enter the company’s total income and the net profit in its accounts." };
      if (rg === "s201" && !txGiven)
        return { empty: true, emptySub: "For a section 201 company, enter its normal tax: the rates depend on the kind of income." };

      // Book profit, section 206(1)(c).
      var lDep = aDep - rv;
      var bp = np + aTax + aDep + aOth - lDep - lLoss - lOth;
      var bpTax = Math.max(0, bp);

      // Normal tax on total income.
      var nrate = rg === "s200" ? E.company200.rate : big ? E.company.rateBig : E.company.rate;
      var nsur = rg === "reg" ? E.company.sur : E.company200.sur;
      var norm = txGiven ? tx : withSur(ti, function (x) { return x * nrate; }, nsur);

      // MAT, section 206(1)(a) and (b); not for a section 200 or 201 company, 206(1)(q)(ii).
      var rate = ifsc ? MT.ifsc : MT.rate;
      var applies = rg === "reg";
      var mat = applies ? withSur(bpTax, function (x) { return x * rate; }, E.company.sur) : 0;
      var payMat = applies && mat > norm;
      var due = payMat ? mat : norm;

      // Old MAT credit, section 206(3) as substituted: only a domestic company under section 200 or 201.
      var cap = applies ? 0 : Math.round(norm * MT.setoff);
      var used = applies ? 0 : Math.min(cr, cap);
      var pay = due - used, left = cr - used;

      // The section 200 route on the same total income, for a company on normal rates.
      var alt = null;
      if (applies && !txGiven && ti > 0) {
        var t200 = withSur(ti, function (x) { return x * E.company200.rate; }, E.company200.sur);
        var u200 = Math.min(cr, Math.round(t200 * MT.setoff));
        alt = { tax: t200, used: u200, pay: t200 - u200 };
      }

      var verdict, sub;
      if (payMat) {
        verdict = "The company pays MAT: <em>" + M(pay) + "</em>";
        sub = "MAT of " + pc(rate) + " on book profit of " + M(bpTax) + " is " + M(mat - norm) + " more than normal tax of " + M(norm) + ". From 2026-27 the extra creates no MAT credit.";
      } else {
        verdict = "The company pays normal tax: <em>" + M(pay) + "</em>";
        if (!applies) sub = "MAT doesn’t apply to a company that has opted for section " + (rg === "s200" ? "200" : "201") + " (section 206(1)(q)(ii))." + (used ? " Old MAT credit of " + M(used) + " is set off." : "");
        else sub = "Normal tax of " + M(norm) + " is not less than MAT of " + M(mat) + ", so MAT is not due.";
      }

      var rows = [["Book profit", bp], ["Normal tax", norm]];
      if (applies) rows.push(["MAT at " + pc(rate), mat]);
      if (used) rows.push(["Old MAT credit set off", used]);
      rows.push(["Tax payable", pay]);
      if (cr) rows.push(["MAT credit carried forward", left]);
      if (alt) rows.push(["If taxed under section 200 instead", alt.pay]);

      var work = [["Net profit in the statement of profit and loss", "As you entered", np]];
      if (aTax) work.push(["Add: income-tax and deferred tax debited", "Section 206(1)(c)(i), (viii)", aTax]);
      if (aDep) work.push(["Add: depreciation debited", "Section 206(1)(c)(vii)", aDep]);
      if (aOth) work.push(["Add: other amounts", "Section 206(1)(c)(ii) to (vi), (ix), (x)", aOth]);
      if (lDep) work.push(["Less: depreciation other than on revalued assets", M(aDep) + " − " + M(rv) + ", section 206(1)(c)(xiii)", -lDep]);
      if (lLoss) work.push(["Less: lower of loss or unabsorbed depreciation", "Section 206(1)(c)(xvi)", -lLoss]);
      if (lOth) work.push(["Less: other amounts", "Section 206(1)(c)(xi), (xii), (xiv), (xv)", -lOth]);
      work.push(["Book profit", "Section 206(1)(c)", bp]);
      work.push(["Normal tax, with surcharge and cess", txGiven ? "As you entered" : pc(nrate) + " of total income of " + M(ti), norm]);
      if (applies) work.push(["MAT, with surcharge and cess", pc(rate) + " of book profit, section 206(1)(b)", mat]);
      if (!applies && cr) work.push(["Less: old MAT credit set off", "Up to " + pc(MT.setoff) + " of " + M(norm) + " = " + M(cap) + ", section 206(3)(b)", -used]);
      work.push(["Tax payable", payMat ? "MAT, section 206(1)(a)" : "Normal tax", pay]);

      var notes = [];
      if (applies) notes.push("The company needs an accountant’s report on book profit in Form No. 66 (rule 137) before the specified date (section 206(1)(s)).");
      if (bp < 0 && applies) notes.push("Book profit is a loss, so MAT is nil.");
      if (applies && cr) notes.push("Old MAT credit of " + M(cr) + " is not set off: section 206(3) as substituted lets only a domestic company that has opted for section 200 or 201 use it, and we found no other route for a company on normal rates. Check with a chartered accountant.");
      if (!applies && cr) notes.push("The rest, " + M(left) + ", is carried forward, but not beyond the " + MT.carryYears + "th tax year after the year it first became allowable under section 115JAA (section 206(3)(b)(iii)).");
      if (alt) notes.push("Under section 200 (" + pc(E.company200.rate) + " plus surcharge and cess) on the same total income the tax would be " + M(alt.tax) + (alt.used ? ", less old credit of " + M(alt.used) : "") + ": " + M(alt.pay) + ". The option gives up most deductions (section 200(1)(a)), so total income may be higher, and it can’t be withdrawn.");
      if (ifsc && applies) notes.push("The " + pc(MT.ifsc) + " rate is for a unit in an International Financial Services Centre whose income is solely in convertible foreign exchange.");
      if (applies) notes.push("Advance tax is worked out on the tax payable, MAT if it is higher (section 206(5), as we read it).");

      return {
        verdict: verdict, sub: sub, rows: rows, work: work, notes: notes,
        n: { bp: bp, norm: norm, mat: mat, pay: pay, used: used, left: left, applies: applies ? 1 : 0, payMat: payMat ? 1 : 0, rate: rate, alt: alt ? alt.pay : null },
        csv: [["Item", "Value"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
