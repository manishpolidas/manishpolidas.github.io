/* Company loan to shareholder checker. Income-tax Act, 2025 (Gazette text), section 2(40)(e): "dividend" includes any
   payment by a company, "not being a company in which the public are substantially interested", "(i) as an advance or
   loan to a shareholder, being a person who is the beneficial owner of shares (not being shares entitled to a fixed rate
   of dividend ...) holding not less than 10% of the voting power; or (ii) as an advance or loan to any concern in which
   such shareholder is a member or a partner and in which he has a substantial interest ...; or (iii) made on behalf, or
   for the individual benefit, of any such shareholder, to the extent to which the company in either case possesses
   accumulated profits". Exclusion (ii): a loan "in the ordinary course of its business, where the lending of money is a
   substantial part of the business of the company". Explanation (D): substantial interest in a concern other than a
   company, "not less than 20% of the income"; section 2(79): in a company, "not less than 20% of the voting power".
   The thresholds come from the page data (tools/company_loan_dividend.py). Tax: the extra tax the dividend adds at slab
   rates (TB.prop.extra, other income). Needs cii.js and prop-lib.js. */
(function () {
  var T = TB.T, P = TB.prop, M = T.money, D = T.data() || {};
  var VMIN = +D.voteMin, SUB = +D.subInt;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var YEAR = "2026-27";
  var pc = function (x) { return (Math.round(x * 100) / 100) + "%"; };

  function no(verdict, why, work, extra) {
    var out = {
      verdict: verdict, sub: why, n: { deemed: 0, dd: 0, tax: 0 }, work: work,
      notes: (extra || []).concat(["Information, not advice. The answer rests on your answers about the company and your shares."]),
      text: T.strip(verdict) + ". " + why
    };
    return out;
  }

  TB.tool({
    calc: function (v) {
      var rec = v.rec || "me", co = v.co || "pvt", amt = P.pos(v.amt), vote = P.pos(v.vote);
      var work = [];
      var who = rec === "concern" ? "the loan to the concern" : rec === "behalf" ? "the payment for your benefit" : "the loan";

      // 1. The company
      if (co === "pub") {
        work.push(["Closely held company?", "No: the public are substantially interested in it (section 2(29))", ""]);
        return no("<em>Not a deemed dividend</em>: the company is not closely held",
          "Section 2(40)(e) applies only to a company in which the public are not substantially interested, such as a private company. A listed, Government or section 8 company is outside it.", work);
      }
      work.push(["Closely held company?", "Yes: section 2(40)(e) can apply", ""]);

      // 2. The shareholder: beneficial owner of at least 10% of the votes
      if (!v._given || !v._given.vote) return { empty: true, emptySub: "Enter your voting power in the company, as a %." };
      if (vote > 100) return { empty: true, emptySub: "Voting power can’t be more than 100%. Check it." };
      if (v.own === "nom") {
        work.push(["Beneficial owner?", "No: the shares are held for someone else", ""]);
        return no("<em>Not a deemed dividend in your hands</em>: you don’t own the shares",
          "Sub-clause (e) needs a shareholder who is “the beneficial owner of shares”. Shares held in your name for someone else don’t count. The person who owns them may be caught instead.", work);
      }
      if (vote < VMIN) {
        work.push(["At least " + VMIN + "% of the votes?", "No: " + pc(vote), ""]);
        return no("<em>Not a deemed dividend</em>: under " + VMIN + "% of the voting power",
          "Sub-clause (e) needs a shareholder holding “not less than " + VMIN + "% of the voting power”. You hold " + pc(vote) + ".", work,
          ["Shares held by relatives are not added to yours on the Act’s words. If the holding is near the line, check the date of the loan."]);
      }
      work.push(["At least " + VMIN + "% of the votes?", "Yes: " + pc(vote), ""]);

      // 3. Who got the money
      if (rec === "concern") {
        var ct = v.ctype === "oth" ? "oth" : "co", cint = P.pos(v.cint);
        if (!v._given || !v._given.cint) return { empty: true, emptySub: "Enter your share in the concern that got the loan, as a %." };
        if (cint > 100) return { empty: true, emptySub: "Your share in the concern can’t be more than 100%. Check it." };
        var test = ct === "co" ? "voting power in that company (section 2(79))" : "share of the concern’s income (Explanation (D))";
        if (cint < SUB) {
          work.push(["Substantial interest in the concern?", "No: " + pc(cint) + " " + test.replace(/ \(.*/, "") + ", under " + SUB + "%", ""]);
          return no("<em>Not a deemed dividend</em>: no substantial interest in the concern",
            "A loan to a concern counts only if you have a substantial interest in it: at least " + SUB + "% of its " + test + ". Yours is " + pc(cint) + ".", work);
        }
        work.push(["Substantial interest in the concern?", "Yes: " + pc(cint) + " of its " + test, ""]);
      } else {
        work.push(["What was paid", rec === "behalf" ? "A payment on your behalf or for your benefit (sub-clause (e)(iii))" : "An advance or loan to you (sub-clause (e)(i))", ""]);
      }

      // 4. Lending company in the ordinary course
      if (v.lend && rec !== "behalf") {
        work.push(["Lending business?", "Yes: an ordinary loan of a company whose business is largely lending", ""]);
        return no("<em>Not a deemed dividend</em>: a lending company’s ordinary loan",
          "Exclusion (ii) leaves out an advance or loan made “in the ordinary course of its business, where the lending of money is a substantial part of the business of the company”.", work,
          ["Keep proof that the loan was on the same terms as the company gives its other borrowers."]);
      }
      if (v.lend) work.push(["Lending business?", "Exclusion (ii) covers loans only, not payments made for your benefit", ""]);

      // 5. Amount and accumulated profits
      if (!(amt > 0)) return { empty: true, emptySub: "Caught by section 2(40)(e) so far. Enter the amount lent or paid to see how much is a dividend." };
      if (!v._given || !v._given.acc) return { empty: true, emptySub: "Caught by section 2(40)(e) so far. Enter the company’s accumulated profits up to the date of the loan: only that much is a dividend." };
      var acc = P.pos(v.acc), dd = Math.min(amt, acc);
      work.push(["Amount lent or paid", "", amt]);
      work.push(["Accumulated profits up to that date", "All profits up to the date of payment (Explanation (A))", acc]);
      work.push(["Deemed dividend", "The smaller of the two", dd]);
      var notes = [];
      if (rec === "concern") notes.push("The Act does not say in whose hands a loan to a concern is taxed. Court rulings under the old 2(22)(e) taxed the shareholder, not the concern; this page shows it as your income.");
      notes.push("A deemed dividend is income of the tax year it is paid in (section 7(2)(a)), here " + YEAR + ". Repaying the loan later does not undo it on the Act’s words; a later dividend set off against the loan is not taxed again to that extent (exclusion (iii)).");
      notes.push("Real business dealings, such as an advance for goods, were held not to be a loan or advance by courts under the old Act. Keep the papers if that is your case.");
      notes.push("Whether the company must deduct dividend TDS on it (section 393(1), Table: Sl. No. 7, written for a dividend “declared”) is not confirmed here.");
      if (v.res === "nr") notes.push("Non-resident: a special rate for dividends or a tax treaty may apply instead of slab rates. This page uses slab rates.");
      if (dd <= 0) {
        return {
          verdict: "<em>No deemed dividend</em>: the company has no accumulated profits",
          sub: "Section 2(40)(e) applies only “to the extent to which the company ... possesses accumulated profits”. With none up to the date of payment, nothing is a dividend.",
          n: { deemed: 1, dd: 0, tax: 0 }, work: work, notes: notes,
          text: "No deemed dividend: no accumulated profits."
        };
      }
      var e = P.extra(P.income(v, YEAR), { other: dd }), tax = e.tax;
      work.push(["Extra tax at slab rates", "Tax on your income with the dividend, less tax without it, with cess", tax]);
      var part = dd < amt;
      return {
        verdict: (part ? "<em>" + M(dd) + " of " + M(amt) + "</em> is" : "<em>All " + M(dd) + "</em> is") + " a deemed dividend: <em>" + M(tax) + "</em> extra tax",
        sub: "You hold at least " + VMIN + "% of the votes in a closely held company, so " + who + " is a dividend under section 2(40)(e)" + (part ? ", but only up to the accumulated profits of " + M(acc) : "") + ". It is taxed at your slab rates as income from other sources in tax year " + YEAR + ".",
        n: { deemed: 1, dd: dd, tax: tax },
        rows: [["Amount lent or paid", amt], ["Deemed dividend", dd], ["Extra tax, with cess", tax]],
        work: work, notes: notes,
        next: "<p class=\"nx\"><b>Next:</b> " + a("advance-tax-calculator", "advance tax on it") + " · " + a("dividend-tax-calculator", "your other dividends") + "</p>",
        share: "Loan from my company: " + M(dd) + " deemed dividend, " + M(tax) + " extra tax.",
        text: "Deemed dividend " + M(dd) + ", extra tax " + M(tax) + "."
      };
    }
  });
})();
