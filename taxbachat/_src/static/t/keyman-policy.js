/* Keyman policy receipt tax checker (tools/keyman_policy.py). Income-tax Act, 2025: Schedule II Note 1(c) (Gazette
   page 502) defines a keyman policy, including one later assigned; Sl. No. 2 condition (c)(ii) (page 499) gives it no
   exemption. Head: business 26(2)(i) (page 50); employee or former one, profits in lieu of salary 18(1)(c)(iii)
   (page 41); anyone else, other sources 92(2)(d) (page 138). TDS 393(1) Sl. No. 8(i) (page 402): 2% of the income
   part when the payout is above Rs 1 lakh. The whole sum is taxed here; premium set-off is hedged on the page. */
(function () {
  var T = TB.T, M = T.money, SLUG = "keyman-policy-receipt-tax-checker";
  var TDS_LIMIT = 100000, TDS_RATE = 0.02;
  var HEAD = { emp: "Salaries (profits in lieu of salary)", biz: "Profits and gains of business", oth: "Income from other sources" };
  var SEC = { emp: "section 18(1)(c)(iii)", biz: "section 26(2)(i)", oth: "section 92(2)(d)" };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function calc(v) {
    var pay = v.pay > 0 ? v.pay : 0, paid = v.paid > 0 ? v.paid : 0;
    if (v.taker === "self") return {
      verdict: "Not a keyman policy",
      sub: "A policy you took on your own or your family's life is an ordinary life insurance policy. Its payout may be exempt under Schedule II.",
      notes: ["Check it with the " + a("life-insurance-maturity-tax-calculator", "life insurance payout calculator") + "."],
      n: { keyman: 0, taxable: 0, tds: 0, extra: 0 }
    };
    if (!(pay > 0)) return { empty: true, emptySub: "Enter the amount received.", n: { keyman: 1, taxable: 0, tds: 0, extra: 0 } };
    var who = HEAD[v.who] ? v.who : "emp", ev = v.event || "mat";
    var part = Math.max(0, pay - paid), tds = pay > TDS_LIMIT ? Math.round(part * TDS_RATE) : 0;
    var yr = TB.year(), inc = v.inc > 0 ? v.inc : 0;
    var base = { regime: v.regime, age: 30, year: yr, dedOld: 0, dedNew: 0, std: 0 };
    var without = TB.tax.compute(Object.assign({}, base, { other: inc }));
    var withI = TB.tax.compute(Object.assign({}, base, { other: inc + pay }));
    var extra = Math.max(0, withI.total - without.total);

    var notes = ["Schedule II, Sl. No. 2 leaves out any sum under a keyman policy, so the life insurance exemption does not apply, whatever the premium or the event."];
    if (who === "emp") notes.push("Taxed as salary, though the insurer, not your employer, pays it. Your standard deduction is not given again here: enter your other income after deductions.");
    if (who === "biz") notes.push("This works out the tax for a proprietor. A firm or company adds the sum to its profits and pays its own rate. Premiums the business claimed as an expense earlier are not looked at here.");
    if (who === "oth") notes.push("Other income, because you are not the business that took the policy and not its employee. Whether premiums you paid after buying the policy can be set off is not confirmed here.");
    if (ev === "dth" && who !== "biz") notes.push("A death payout to the family under an assigned keyman policy: how it is treated is not confirmed here. Check with a chartered accountant.");
    if (ev === "sur") notes.push("A surrender is a sum received under the policy too, so it is shown as taxable in the same way.");
    if (tds > 0) notes.push("The insurer may cut 2% TDS on the income part (payout less premiums), " + M(tds) + ". What the insurer counts as the income part is its call; check your TDS certificate and AIS. Claim it in your return.");
    else notes.push(pay <= TDS_LIMIT ? "The payout is not above ₹1 lakh, so TDS is not expected." : "The payout is not more than the premiums, so no TDS is expected; the sum is still income.");

    var nx = [["income-heads-finder", "Which head is each of your incomes under?"], ["advance-tax-calculator", "Pay advance tax on it"]];
    if (who === "emp") nx.unshift(["income-tax-calculator", "Your whole tax for the year"]);
    return {
      verdict: "Taxable: <em>" + M(pay) + "</em> under " + HEAD[who],
      sub: "Not exempt as life insurance money. Extra tax for " + yr + ": " + M(extra) + " at your slab rates with cess (" + SEC[who] + ").",
      rows: [["Amount received", pay], ["Taxable", pay], ["TDS the insurer may cut", tds], ["Extra tax", extra]],
      work: [["Amount received", "With bonus", pay], ["Exempt part", "None: keyman policy", 0], ["Taxable", HEAD[who], pay],
        ["Income part for TDS", "Payout less premiums " + M(paid), part], ["TDS", pay > TDS_LIMIT ? "2% of the income part" : "Payout not above ₹1 lakh", tds],
        ["Tax without it", "Other income " + M(inc), without.total], ["Tax with it", "Other income plus the sum", withI.total], ["Extra tax", "The difference", extra]],
      notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { keyman: 1, taxable: pay, head: who, tds: tds, part: part, extra: extra, taxWith: withI.total, taxWithout: without.total },
      text: "Keyman policy sum " + M(pay) + ": taxable under " + HEAD[who] + "; TDS " + M(tds) + "; extra tax " + M(extra) + ".",
      csv: [["Item", "Amount"], ["Amount received", pay], ["Taxable", pay], ["TDS", tds], ["Extra tax", extra]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
