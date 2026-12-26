/* No return at 75 checker. The conditions of section 402(39) of the Income-tax Act, 2025 (resident, 75 or more at any time
   in the tax year, pension and no other income except interest from accounts in the same specified bank, a declaration in
   Form 125 under rule 208), and section 263(8)(b): no return for the year in which that bank deducted the tax under
   section 393(1) Table serial 8(iii). The tax estimate uses TB.tax.compute (the site's slab data) and TB.tax.L.ttb.
   See tools/senior_75.py for the quotes and what is hedged. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var OTHER = [
    ["iob", "interest from another bank, the post office or a co-operative bank"],
    ["rent", "rent"], ["cg", "capital gains"], ["div", "dividends"],
    ["biz", "business or professional income"], ["oth", "other income"]
  ];

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      if (!g.age || !v.age) return { empty: true, emptySub: "Enter the age on 31 March 2027." };
      if (v.age > 120) return { empty: true, emptySub: "Check the age: it should be in years." };
      var par = v.who === "par", you = par ? "your parent" : "you", You = par ? "Your parent" : "You";
      var has = par ? "has" : "have", is = par ? "is" : "are";
      var no = [], chk = [], n = {};

      if (v.age < 75) no.push(["age", "Under 75", You + " must be 75 or more at any time in the tax year (section 402(39)(a)); " +
        "the age on 31 March 2027 is " + v.age + "."]);
      if (v.res === "nr") no.push(["res", "Non-resident", "Only an individual resident in India qualifies (section 402(39))."]);
      if (v.pk === "none") no.push(["pen", "No pension", "The route needs pension income (section 402(39)(b)). Without it, the usual rules on filing apply."]);
      var oth = OTHER.filter(function (o) { return v[o[0]]; });
      if (oth.length) no.push(["oth", "Other income", You + " " + has + " " + oth.map(function (o) { return o[1]; }).join(", ") +
        ". The only income allowed besides the pension is interest from accounts in the bank that pays the pension (section 402(39)(b))."]);
      if (v.sb === "no") no.push(["bank", "The bank does not take Form 125", "Only a specified bank, notified by the Central Government, " +
        "can take the declaration and deduct the tax (sections 402(35) and 393(1) Table serial 8(iii))."]);

      if (v.pk === "fam") chk.push(["fam", "Family pension", "The Act says \"pension income\" and does not say whether a family pension counts. " +
        "This page does not confirm it; ask the bank."]);
      if (v.pb === "more") chk.push(["two", "Pension in more than one bank", "The interest must be from \"the same specified bank in which he is " +
        "receiving his pension income\". With two banks this page cannot confirm the route applies; ask the bank or a chartered accountant."]);
      if (v.sb === "ns") chk.push(["ask", "Ask the bank", "Ask the branch that credits the pension whether it is a specified bank and takes Form 125. " +
        "This page does not hold the list of notified banks."]);

      var status = no.length ? "no" : chk.length ? "check" : "yes";
      var verdict = status === "yes" ? "<em>No return needed</em> once the bank deducts the tax" :
        status === "check" ? "<em>Likely</em>, but check " + (chk.length === 1 ? "one point" : chk.length + " points") :
        "<em>Not eligible</em>: " + (par ? "your parent files" : "file") + " as usual";
      var sub = status === "yes" ? You + " meet" + (par ? "s" : "") + " the conditions of section 402(39). Give the pension bank Form 125; for the year in which it deducts the tax, no return is required (section 263(8)(b))." :
        status === "check" ? "Nothing you entered rules it out, but " + (chk.length === 1 ? "this needs" : "these need") + " checking first." :
        (no.length === 1 ? "One condition is" : no.length + " conditions are") + " not met. Whether a return is due then depends on the usual rules.";

      function list(xs) { return "<ul class=\"s75-r\">" + xs.map(function (x) { return "<li><b>" + x[1] + "</b>: " + x[2] + "</li>"; }).join("") + "</ul>"; }
      var html = "";
      if (no.length) html += "<p><b>Why not</b></p>" + list(no);
      if (chk.length) html += "<p><b>Check first</b></p>" + list(chk);
      if (status !== "no") html += "<p><b>Form 125 steps</b></p><ol class=\"s75-r\">" +
        "<li>Ask the pension bank whether it is a specified bank and takes Form 125.</li>" +
        "<li>Give it the Form 125 declaration for the tax year (rule 208(1)).</li>" +
        "<li>Give it proof of the deductions claimed, such as 80C, 80D or 80TTB (now sections 123, 126 and 153), during the year (rule 208(3)).</li>" +
        "<li>The bank works out the tax after deductions and rebate and deducts it (rule 208(2)).</li>" +
        "<li>Keep the declaration, the proofs and the bank's TDS certificate.</li></ol>";
      else html += "<p>Check whether a return is due with the " + a("must-i-file-itr-checker", "must I file an ITR checker") +
        ", and work out the tax with the " + a("senior-citizen-tax-calculator", "senior citizen tax calculator") + ".</p>";
      if (v.ref) html += "<p><b>A refund.</b> As we read it, tax deducted in excess comes back only through a return, so " + you + " would file to claim it. " +
        a("refund-estimator", "Refund estimator") + ".</p>";

      // The tax the bank may deduct: pension as salary (standard deduction), interest at slab rates, 80TTB in the old regime.
      var rows = [["Conditions not met", String(no.length)], ["Points to check", String(chk.length)]];
      n.est = 0; n.newTax = 0; n.oldTax = 0; n.ttb = 0;
      if (status !== "no" && v.pk === "own" && (v.pen || v.int)) {
        var res = v.res !== "nr", ttb = Math.min(L.ttb, v.int || 0);
        var base = { salary: v.pen || 0, other: v.int || 0, age: v.age, resident: res };
        var nw = TB.tax.compute(Object.assign({}, base, { regime: "new" }));
        var od = TB.tax.compute(Object.assign({}, base, { regime: "old", dedOld: (v.ded || 0) + ttb }));
        n.est = 1; n.newTax = nw.total; n.oldTax = od.total; n.ttb = ttb;
        rows.push(["Tax the bank may deduct, new regime", M(nw.total)]);
        rows.push(["Tax the bank may deduct, old regime", M(od.total)]);
        html += "<p><small>Estimate: pension taxed as salary with the standard deduction, interest at slab rates, and in the old regime " +
          M(ttb) + " of 80TTB (now section 153) plus the deductions entered. The bank works out the actual tax; rule 208 does not say which regime it uses, and the new regime is the default.</small></p>";
      }
      n.status = status; n.no = no.length; n.chk = chk.length;
      no.forEach(function (x) { n["no_" + x[0]] = 1; });
      chk.forEach(function (x) { n["ck_" + x[0]] = 1; });
      return {
        verdict: verdict,
        sub: sub,
        rows: rows,
        html: html,
        hint: "Information, not advice. Conditions from section 402(39) of the Income-tax Act, 2025 and rule 208 of the Income-tax Rules, 2026. " +
          You + " " + is + " the one who gives the declaration. Nothing you enter leaves this browser.",
        n: n
      };
    }
  });
})();
