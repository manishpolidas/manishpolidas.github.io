/* NRI special regime vs the normal rules (round 64, English only): sections 212 to 216 of the Income-tax Act, 2025
   (old 115C to 115H) against the usual rules, for an NRI (a citizen or person of Indian origin who is not resident)
   with income from "foreign exchange assets": shares in an Indian company, debentures of or deposits with an Indian
   company that is not private, and central government securities, bought with convertible foreign exchange
   (section 212(a) and (e), Gazette pages 248-249).

   Special route (section 214, page 249): investment income (interest and dividends on those assets) at 20%, long-term
   gains on them at 12.5%, the rest of the income at the rates in force; no expense against investment income and
   Chapter VIII deductions only against the rest (section 213). Section 215 (pages 249-250): the long-term gain is not
   charged in proportion to the net sale price reinvested in a specified asset "within six months after the date of
   such transfer". Section 216 (page 250): no return if the income is only that and TDS was deducted on it.
   Normal route (opting out for the year in the return, section 217(2) as substituted by the Finance Act, 2026,
   section 60): interest at slab rates; dividends at 20% under section 207(1) (Table Sl. No. 1, page 242) all the
   same; long-term gains under section 198 (listed equity with STT, over the yearly exemption) or section 197; no
   section 215 exemption.

   Both are worked out by TB.tax.compute with resident: false (no rebate, no basic exemption against gains). The 20%
   income goes in the 20% bucket (stcg111a) and the 12.5% gains in the 12.5% bucket that has no exemption (ltcg112),
   so the rates come from static/tax.js. That bucket's surcharge is capped at 15%, which the Finance Act, 2026 gives
   to dividends and gains under sections 196 to 198; above ₹2 crore the special route's figure may be low (said on
   the page). */
(function () {
  var T = TB.T, Q = TB.eq, money = T.money;
  var YEAR = TB.tax.YEAR;
  var pos = function (x) { return Math.max(0, +x || 0); };

  function tax(regime, o) {
    return TB.tax.compute(Object.assign({ regime: regime, age: 0, resident: false, year: YEAR, std: 0 }, o));
  }

  TB.tool({
    calc: function (v) {
      var gv = v._given || {};
      var any = ["intr", "div", "ltl", "lto", "oth"].some(function (k) { return gv[k] && v[k]; });
      if (!any) return { empty: true };
      var regime = v.regime === "old" ? "old" : "new";
      var intr = pos(v.intr), div = pos(v.div), ltl = pos(v.ltl), lto = pos(v.lto), oth = pos(v.oth), ded = pos(v.ded);
      var lt = ltl + lto;

      // Section 215: the share of the long-term gain spared by reinvesting within six months.
      var net = pos(v.net), rein = pos(v.rein), spared = 0, share = 0;
      if (lt > 0 && net > 0 && rein > 0) {
        share = Math.min(1, rein / net);
        spared = Math.round(lt * share);
      }
      var ltTaxed = lt - spared;

      var sp = tax(regime, { other: oth, ded: ded, stcg111a: intr + div, ltcg112: ltTaxed });
      var nm = tax(regime, { other: oth + intr, ded: ded, stcg111a: div, ltcg112a: ltl, ltcg112: lto });
      var save = Math.abs(sp.total - nm.total), best = nm.total < sp.total ? "normal" : "special";

      // Section 216: no return under the special route if the income is only investment income and long-term gains on
      // these assets and TDS was deducted on it.
      var onlyFea = oth === 0 && (intr + div + lt) > 0;
      var tdsAll = v.tds === "yes";
      var noReturn = onlyFea && tdsAll;

      var verdict, sub;
      if (best === "special" && save > 0) {
        verdict = "Stay with the special NRI rules: they cost <em>" + money(save) + "</em> less";
        sub = "Sections 212 to 216 apply by themselves; you do nothing to use them.";
      } else if (best === "normal") {
        verdict = "Opting out to the normal rules saves <em>" + money(save) + "</em>";
        sub = "You opt out for the year by declaring it in your return (section 217(2)), so you must file one.";
      } else {
        verdict = "Both routes cost the same: <em>" + money(sp.total) + "</em>";
        sub = "The special rules apply unless you opt out in your return.";
      }

      var cmp = [
        { label: "Special NRI rules (sections 212 to 216)", value: sp.total, win: best === "special" && save > 0,
          rows: [["Taxed at 20%", intr + div], ["Long-term gains taxed at 12.5%", ltTaxed], ["Tax with cess", sp.total]] },
        { label: "Normal rules (opt out, section 217(2))", value: nm.total, win: best === "normal",
          rows: [["Interest at slab rates", intr], ["Dividends at 20%", div], ["Long-term gains", lt], ["Tax with cess", nm.total]] }
      ];

      var rows = [
        ["Return needed, special rules?", noReturn ? "No (section 216)" : onlyFea ? "Yes, unless TDS covered it" : "Yes"],
        ["Return needed, normal rules?", "Yes (section 217(2))"]
      ];
      if (spared > 0) rows.push(["Long-term gain spared by reinvesting (section 215)", spared]);

      var sale = v.sold, hasDate = Q.valid(sale), last = hasDate ? Q.addMonths(sale, 6) : "";
      if (lt > 0 && hasDate) rows.push(["Reinvest by (six months after the sale)", Q.words(last)]);

      var hint = [];
      hint.push("<b>Filing.</b> " + (noReturn ? "Under the special rules you need not file a return, since this is all your Indian income and TDS was deducted on it (section 216); file anyway to claim a refund. "
        : onlyFea ? "Under the special rules you need not file only if TDS was deducted on all of this income (section 216). "
        : "Your other Indian income means a return under the usual rules. ") + "To use the normal rules you must file: the opt-out is a declaration in the return (section 217(2)).");
      if (ltl > 0) hint.push("<b>The yearly exemption.</b> Under the normal rules the first " + Q.exL() + " of long-term gains on listed shares and equity funds is tax-free (section 198). Section 214 names no such limit, so this page taxes the whole gain at the special rate; that is one reason opting out can win.");
      if (intr > 0) hint.push("<b>Interest.</b> The special route taxes it at a flat rate from the first rupee; the normal route puts it in your slabs, with the nil slab first. A small income usually does better under the normal rules, a large one under the special rules.");
      if (lt > 0 && spared === 0) hint.push("<b>Reinvesting.</b> Only the special route spares a long-term gain whose net sale price goes into shares, public-company debentures or deposits, or central government securities within six months (section 215). Enter the net sale price and the amount reinvested to see the effect.");
      if (spared > 0) hint.push("<b>Hold the new asset three years.</b> Sell it or turn it into money within three years of buying it and the spared " + money(spared) + " is taxed as a long-term gain in that year (section 215(3)).");
      if (best === "normal" && spared > 0) hint.push("<b>Opting out gives up the reinvestment relief</b> for the year, and the section 216 freedom from filing.");
      if (sp.ti > 2e7 && intr > 0) hint.push("<b>Above ₹2 crore</b> the surcharge on interest under the special route may be higher than shown: the 15% cap is written for dividends and gains under sections 196 to 198. Ask a chartered accountant.");

      var work = [
        ["Special route: income at slab rates", "Other Indian income less deductions (only against this income, section 213)", sp.normal],
        ["Special route: tax", "20% on interest and dividends, 12.5% on long-term gains" + (spared ? " after the reinvested share" : "") + ", slabs on the rest, cess", sp.total],
        ["Normal route: income at slab rates", "Other Indian income plus the interest, less deductions", nm.normal],
        ["Normal route: tax", "Dividends at 20% (section 207), long-term gains at 12.5% (listed shares over " + Q.exL() + "), slabs on the rest, cess", nm.total],
        ["Difference", "The cheaper route saves", save]
      ];
      if (spared) work.splice(1, 0, ["Gain spared (section 215)", money(lt) + " × " + money(Math.min(rein, net)) + " ÷ " + money(net), -spared]);

      return {
        verdict: verdict, sub: sub, cmp: cmp, rows: rows, hint: hint.join("<br><br>") || undefined, work: work,
        notes: ["Information, not advice. A non-resident gets no rebate under section 156 and, in the old regime, no higher exemption at 60 or 80. Short-term gains are taxed the same way under both routes and are left out here.",
                "Interest on NRE accounts and FCNR deposits is tax-free while you are non-resident; leave it out."],
        n: { special: sp.total, normal: nm.total, save: save, best: best === "normal" ? 1 : 0, spared: spared,
             noReturn: noReturn ? 1 : 0, ltTaxed: ltTaxed },
        csv: [["Item", "Special NRI rules", "Normal rules"], ["Tax with cess", sp.total, nm.total],
              ["Long-term gain spared by reinvesting", spared, 0], ["Saving with the cheaper route", save, ""]],
        share: "NRI tax on foreign-exchange assets for " + YEAR + ": special rules " + money(sp.total) + ", normal rules " + money(nm.total) + "."
      };
    }
  });
})();
