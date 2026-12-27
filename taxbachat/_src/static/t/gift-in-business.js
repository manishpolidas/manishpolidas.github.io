/* Gift to a son's wife or spouse put into a business or firm (tools/gift_in_business.py). Income-tax Act, 2025, section
   99(2): A = B x C / D, C the gift's capital and D all the receiver's capital, both on the first day of the tax year. A
   firm's profit share is exempt (Schedule III, Sl. No. 2), its interest is taxed (26(2)(g)); income of gift money kept
   outside is clubbed whole (99(1)). Tax is TB.tax.compute for both people, clubbed less not clubbed. */
(function () {
  var T = TB.T, M = T.money, SLUG = "daughter-in-law-and-reinvested-gift-checker";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  function calc(v) {
    var g = v._given || {}, dil = v.to !== "sp", firm = v.kind === "firm", none = { mine: 0, exempt: 0, pct: 0, extra: 0 };
    var Who = dil ? "Your son’s wife" : "Your spouse";
    var gift = pos(v.gift), late = Math.min(gift, pos(v.late)), fd = pos(v.fd);
    var taxed = firm ? pos(v.fint) : +v.prof || 0, free = firm ? pos(v.fshare) : 0;
    if (!gift) return { empty: true, emptySub: "Enter the gift money put into the business or firm.", n: none };
    var C = gift - late, D = pos(v.tot);
    if (C && !D) return { empty: true, emptySub: "Enter the receiver’s total capital in the business or firm on 1 April 2026.", n: none };
    if (!taxed && !free && !fd) return { empty: true, emptySub: firm ? "Enter the interest or share of profit from the firm." : "Enter the profit of the business for the year.", n: none };

    var out = v.cons === "full" || (v.cons === "apart" && !dil), rule = dil ? "99(1)(b)" : "99(1)(a)(ii)";
    var capped = C > D, frac = out || !C ? 0 : capped ? 1 : C / D, pct = Math.round(frac * 10000) / 100;
    var mb = Math.round(taxed * frac), mf = Math.round(free * frac), mo = out ? 0 : fd, mine = mb + mo;

    var yr = TB.year(), rm = v.merg === "old" ? "old" : "new", rs = v.sprg === "old" ? "old" : "new";
    var tax = function (rg, inc) { return TB.tax.compute({ regime: rg, year: yr, other: inc, std: 0 }).total; };
    var me = pos(v.me), sp = pos(v.sp), loss = taxed < 0, m0 = 0, m1 = 0, s0 = 0, s1 = 0;
    if (!loss) { m0 = tax(rm, me); m1 = tax(rm, me + mine); s0 = tax(rs, sp + taxed + fd); s1 = tax(rs, sp + taxed + fd - mine); }
    var extra = m1 - m0, both = extra + s1 - s0;

    var verdict, sub, sum = M(Math.abs(taxed)) + " × " + M(capped ? D : C) + " ÷ " + M(D);
    if (out) {
      verdict = "<em>None of it</em> is taxed as yours";
      sub = v.cons === "full" ? "You got its full value, so it was not given “otherwise than for adequate consideration” (section " + rule + ")."
        : "Assets given to a wife or husband under an agreement to live apart are left out of section " + rule + ".";
    } else if (loss) {
      verdict = mb ? "A loss of <em>" + M(-mb) + "</em> is yours" + (mo ? ", and " + M(mo) + " of other income" : "") : mo ? "<em>" + M(mo) + "</em> is taxed as yours" : "<em>None of the loss</em> is yours this year";
      sub = (mb ? pct + "% of the business loss: " + sum + ". " : "") + "How a loss is set off depends on the rest of the income, so no tax is shown.";
    } else if (mine) {
      verdict = "<em>" + M(mine) + "</em> is taxed as yours: " + (extra ? M(extra) + " more tax for you" : "no more tax for you");
      sub = (mb ? pct + "% of the " + (firm ? "firm’s interest" : "profit") + ": " + sum + "." : "This is the income of the gift money kept outside the business.") +
        (mb && mo ? " Add " + M(mo) + " from the gift money kept outside." : "");
    } else if (mf) {
      verdict = "<em>No more tax</em>: the share that is yours is tax-free";
      sub = pct + "% of the profit share, " + M(mf) + ", goes in your return as exempt income.";
    } else {
      verdict = "<em>Nothing</em> is taxed as yours this year";
      sub = "None of the gift was in the " + (firm ? "firm" : "business") + " on 1 April 2026, so the formula gives nil. It counts from 1 April 2027.";
    }

    var rows = [];
    if (taxed) rows.push([firm ? "Interest from the firm" : loss ? "Business loss" : "Business profit", taxed, mb, taxed - mb]);
    if (free) rows.push(["Share of the firm’s profit (tax-free)", free, mf, free - mf]);
    if (fd) rows.push(["Income of gift money kept outside", fd, mo, fd - mo]);

    var hint = capped && !out ? "<b>Total capital on 1 April is less than the gift money.</b> Check the two figures; the page capped the share at 100%." : "";
    if (pos(v.late) > gift) hint = "<b>The part put in after 1 April is more than the whole gift.</b> Check it; the page used the whole gift.";
    var notes = [];
    if (late && !out) notes.push(M(late) + " went in after 1 April, so it adds nothing under the formula this year. That is a literal reading; ask a chartered accountant if the sum is large.");
    if (mf) notes.push("The tax-free share is shown apart. This page treats it as exempt in your return too; the Act does not say so in words.");
    if (dil && v.cons === "apart") notes.push("Living apart makes no difference for a son’s wife: that exception is for a wife or husband only.");
    if (v.cons === "full") notes.push("“Adequate” is not defined. Keep the valuation and proof of payment.");
    if (dil && !out) notes.push("A gift made before 1 June 1973 is outside the rule for a son’s wife.");

    var work = [["B: income from the " + (firm ? "firm" : "business"), firm ? "Interest " + M(taxed) + ", share of profit " + M(free) : loss ? "A loss" : "Profit", taxed + free],
      ["C: gift money in it on 1 April", late ? M(gift) + " less " + M(late) + " put in later" : "Section 99(2)", C], ["D: total capital on 1 April", "Section 99(2)", D],
      ["C ÷ D", out ? "Not needed: not clubbed" : "The share that is yours", pct + "%"]];
    if (!loss) work.push(["Your tax before and after", M(m0) + " and " + M(m1), extra], [Who + ": tax before and after", M(s0) + " and " + M(s1), s1 - s0]);

    var nx = mine || mf ? [["tds-credit-in-other-name-helper", "TDS cut on the receiver’s PAN? Move the credit"], ["advance-tax-calculator", "Check your advance tax with this income added"]] : [["gift-tax-calculator", "Check whether the gift itself is taxed"]];
    nx.push(["whose-income-is-it-clubbing-checker", "Gave something else? Check whose income it is"]);
    var head = ["Income", "Total", "Yours", "Theirs"];
    return {
      verdict: verdict, sub: sub,
      table: { head: head, rows: rows },
      rows: [["Share that is yours", pct + "%"], ["Added to your taxed income", mine]].concat(loss ? [] : [["Your extra tax", extra], ["Change in tax for the two of you", both]]),
      work: work, notes: notes, hint: hint,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>",
      n: { mine: mine, exempt: mf, pct: pct, extra: extra, both: both, theirs: taxed + free + fd - mine - mf },
      text: "Gift put into a " + (firm ? "firm" : "business") + ": " + M(mine) + " (" + pct + "% of the business income" + (mo ? ", plus income outside it" : "") + ") is taxed as mine" + (loss ? "." : ", " + M(extra) + " more tax."),
      csv: [head].concat(rows, [[], ["Share", pct + "%"], ["Your extra tax", loss ? "" : extra]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
