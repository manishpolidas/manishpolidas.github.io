/* Life insurance payout tax check: the premium tests, the income part, 2% TDS, and the slab tax through TB.tax. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var TDS_LIMIT = 100000, TRAD_CAP = 500000, ULIP_CAP = 250000;

  TB.tool({
    calc: function (v) {
      var kind = v.pay_kind || "mat", pay = v.pay || 0, paid = v.paid || 0, ulip = v.ptype === "ulip";
      var prem = v.prem || 0, sa = v.sa || 0, oth = v.oth || 0, issue = v.issue || "";
      if (pay <= 0) return { empty: true, n: { exempt: 0, income: 0, tds: 0, extra: 0 } };
      if (kind !== "dth" && !/^\d{4}-\d{2}-\d{2}$/.test(issue))
        return { empty: true, emptySub: "Add the date the policy was issued (it is on the policy schedule).", n: { exempt: 0, income: 0, tds: 0, extra: 0 } };

      var income = Math.max(0, pay - paid);
      var status = "exempt", reason = "", unknown = false, capGains = false, tested = [];
      if (kind === "dth") {
        reason = "A payout on the death of the insured person is exempt whatever the premium. The one exception is a keyman policy, which a business takes on the life of an employee or someone connected with it.";
      } else {
        // Schedule II, Sl. No. 2 (Gazette pp. 498-499): no premium test for a policy issued before 1 April 2003; 20% from
        // 1 April 2003 to 31 March 2012; 10% from 1 April 2012, or 15% for a special policy issued from 1 April 2013.
        var pre2003 = issue < "2003-04-01", pre2012 = issue < "2012-04-01";
        var pct = pre2012 ? 0.20 : (v.dis && issue >= "2013-04-01") ? 0.15 : 0.10;
        if (pre2003) {
          tested.push("no premium-to-sum-assured test for a policy issued before 1 April 2003");
        } else if (sa > 0 && prem > sa * pct) {
          status = "taxable";
          reason = "The yearly premium " + M(prem) + " is above " + Math.round(pct * 100) + "% of the sum assured (" + M(Math.round(sa * pct)) + ").";
        } else {
          tested.push("premium within " + Math.round(pct * 100) + "% of the sum assured" + (sa > 0 ? "" : " (no sum assured entered, so not tested)"));
        }
        if (status === "exempt" && !unknown) {
          if (ulip && issue >= "2021-02-01") {
            if (prem + oth > ULIP_CAP) {
              status = "taxable"; capGains = true;
              reason = "Yearly premiums on ULIPs issued from 1 February 2021 total " + M(prem + oth) + ", above " + M(ULIP_CAP) + ".";
            } else tested.push("ULIP premiums total " + M(prem + oth) + ", within " + M(ULIP_CAP));
          } else if (!ulip && issue >= "2023-04-01") {
            if (prem + oth > TRAD_CAP) {
              status = "taxable";
              reason = "Yearly premiums on policies issued from 1 April 2023 total " + M(prem + oth) + ", above " + M(TRAD_CAP) + ".";
            } else tested.push("premiums on policies from 1 April 2023 total " + M(prem + oth) + ", within " + M(TRAD_CAP));
          }
          if (status === "exempt") reason = "Passes the tests checked here: " + tested.join("; ") + ".";
        }
        if (ulip && !capGains && status === "taxable") capGains = true;
      }

      var taxable = status === "taxable";
      var yr = TB.year(), inc = v.inc || 0, old = v.regime === "old";
      var base = { regime: v.regime, age: 30, year: yr, dedOld: 0, dedNew: 0, std: 0 };
      var extra = 0, without = null, withI = null;
      if (taxable && !ulip) {
        without = TB.tax.compute(Object.assign({}, base, { other: inc }));
        withI = TB.tax.compute(Object.assign({}, base, { other: inc + income }));
        extra = Math.max(0, withI.total - without.total);
      }
      var tds = (taxable && !ulip && pay > TDS_LIMIT) ? Math.round(income * 0.02) : 0;

      var verdict = unknown ? "Cannot tell from the limits checked here"
        : taxable ? (capGains ? "Likely <em>taxable</em>, as capital gains" : "Likely <em>taxable</em>: " + M(income) + " added to your income")
        : "Likely <em>exempt</em>";
      var sub = reason;
      var notes = [];
      if (unknown) notes.push("The income part would be " + M(income) + " if it turns out to be taxable.");
      if (kind === "sur") notes.push("This is a surrender before maturity. The same tests are shown as a guide, but the rules for a surrender are not confirmed here. Check with your insurer.");
      if (taxable && capGains) notes.push("A taxable ULIP payout is taxed as capital gains. The split between equity and debt and the holding period are not worked out here. See the " +
        a("mutual-fund-tax-calculator", "mutual fund tax calculator") + ". The gain is about " + M(income) + " (payout less premiums paid).");
      if (taxable && !ulip) {
        notes.push("Where premiums on several policies cross " + M(TRAD_CAP) + ", which of them is taxed is not confirmed here. This shows the result as if this policy is taxed.");
        if (tds > 0) notes.push("The insurer may cut 2% TDS on the income part, " + M(tds) + ", because the payout is above ₹1 lakh. See the " + a("tds-rate-finder", "TDS rate finder") + ".");
        else if (pay <= TDS_LIMIT) notes.push("The payout is not above about ₹1 lakh, so TDS is not expected.");
        else if (income === 0) notes.push("The payout is less than the premiums paid, so there is no income part and no TDS.");
      }
      if (!taxable && !unknown) notes.push("Exempt money is still worth showing in your return where the form asks for exempt income. Compare with your AIS.");
      notes.push("See also the " + a("life-insurance-cover-calculator", "life insurance cover calculator") + ".");

      var rowsOut = [["Payout", pay], ["Premiums paid", paid], ["Income part", income]];
      if (taxable && !ulip) rowsOut.push(["Extra tax at your slab, with cess", extra], ["TDS the insurer may cut", tds]);
      var work = [["Payout", "Amount received", pay],
        ["Premiums paid", "Total over the years", -paid],
        ["Income part", "Payout less premiums, not below 0", income]];
      if (withI) work.push(["Tax without the income part", "Your other income, " + yr, without.total],
        ["Tax with the income part", "Other income plus the income part", withI.total], ["Extra tax", "The difference", extra]);
      work.push(["TDS", taxable && !ulip ? "2% of the income part, payout above ₹1 lakh" : "Not expected on these facts", tds]);

      return {
        verdict: verdict, sub: sub, rows: rowsOut, work: work, notes: notes,
        hint: "Information, not advice. Your policy document and insurer's statement decide the real position.",
        n: { exempt: unknown ? -1 : (taxable ? 0 : 1), taxable: taxable ? 1 : 0, capGains: capGains ? 1 : 0, income: income, tds: tds,
             extra: extra, taxWith: withI ? withI.total : 0, taxWithout: without ? without.total : 0 },
        text: "Payout " + M(pay) + ": " + T.strip(verdict) + ". Income part " + M(income) + "; TDS " + M(tds) + "; extra tax " + M(extra) + ".",
        csv: [["Item", "Amount"], ["Payout", pay], ["Premiums paid", paid], ["Income part", income], ["Extra tax", extra], ["TDS", tds]]
      };
    }
  });
})();
