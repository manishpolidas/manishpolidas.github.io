/* Gift tax calculator: what a person receives is taxed as income from other sources when it is over ₹50,000 and does not come from a
   relative, a marriage, a will or an inheritance (Income-tax Act, 2025, section 92(2)(m) and (3)). The tax comes from TB.tax.compute. */
(function () {
  var T = TB.T, LIM = TB.tax.L.giftFree;

  TB.tool({
    calc: function (v) {
      var g = function (k) { return v[k] || 0; };
      var any = g("m_rel") + g("m_oth") + g("i_rel") + g("i_oth") + g("i_cons") + g("i_sdv") + g("o_rel") + g("o_oth") + g("o_cons") + g("o_fmv") + g("g_sp") + g("g_dil");
      if (!any) return { empty: true, emptySub: "Enter a gift you received, or money you gave your spouse, to see what is taxable." };
      if (g("g_sprate") > 100 || g("g_dilrate") > 100) return { empty: true, emptySub: "A yearly return can’t be more than 100%." };

      var lines = [], exempt = g("m_rel") + g("i_rel") + g("o_rel"), taxable = 0;
      var add = function (what, got, tx, why) { if (got) lines.push({ cls: tx ? "hi" : "", cells: [what + "<br><small>" + why + "</small>", got, tx] }); taxable += tx; };

      add("Money from others", g("m_oth"), g("m_oth") > LIM ? g("m_oth") : 0,
        g("m_oth") > LIM ? "Over ₹50,000 in the year: all of it" : "₹50,000 or less: not taxed");
      add("Land or a house, free, from others", g("i_oth"), g("i_oth") > LIM ? g("i_oth") : 0,
        g("i_oth") > LIM ? "Stamp duty value over ₹50,000" : "₹50,000 or less");

      var cons = g("i_cons"), sdv = g("i_sdv");
      if (sdv) {
        if (v.i_brel) { exempt += Math.max(0, sdv - cons); add("House or land bought from a relative", sdv, 0, "Relative: exempt"); }
        else if (!cons) add("Land or a house received free", sdv, sdv > LIM ? sdv : 0, sdv > LIM ? "No price paid, value over ₹50,000" : "₹50,000 or less");
        else {
          var gap = sdv - cons, tol = Math.max(LIM, 0.1 * cons);
          add("House or land bought below stamp duty value", sdv, gap > tol ? gap : 0,
            gap > tol ? "Shortfall " + T.money(gap) + " is over " + T.money(tol) + " (the higher of ₹50,000 and 10% of the price): taxed on the shortfall"
              : gap > 0 ? "Shortfall " + T.money(gap) + " is within " + T.money(tol) + ": not taxed" : "Paid at least the stamp duty value");
        }
      }
      add("Shares, jewellery, art or other property, free, from others", g("o_oth"), g("o_oth") > LIM ? g("o_oth") : 0,
        g("o_oth") > LIM ? "Market value over ₹50,000: all of it" : "₹50,000 or less");
      var oc = g("o_cons"), of = g("o_fmv");
      if (of) {
        if (v.o_brel) { exempt += Math.max(0, of - oc); add("Property bought from a relative", of, 0, "Relative: exempt"); }
        else if (!oc) add("Property received free", of, of > LIM ? of : 0, of > LIM ? "No price paid, value over ₹50,000" : "₹50,000 or less");
        else {
          var gp = of - oc;
          add("Property bought below market value", of, gp > LIM ? gp : 0,
            gp > LIM ? "Shortfall " + T.money(gp) + " is over ₹50,000: taxed on the shortfall" : "Shortfall " + T.money(Math.max(0, gp)) + " is ₹50,000 or less: not taxed");
        }
      }
      if (g("o_rel")) lines.unshift({ cls: "mu", cells: ["Other property from relatives, marriage, will or inheritance<br><small>"+"Exempt"+"</small>", g("o_rel"), 0] });
      if (g("i_rel")) lines.unshift({ cls: "mu", cells: ["Land or a house from relatives, marriage, will or inheritance<br><small>"+"Exempt"+"</small>", g("i_rel"), 0] });
      if (g("m_rel")) lines.unshift({ cls: "mu", cells: ["Money from relatives, marriage, will or inheritance<br><small>Exempt, whatever the amount</small>", g("m_rel"), 0] });

      var reg = v.regime === "old" ? "old" : "new", res = !v.nr, inc = g("inc");
      var base = TB.tax.compute({ regime: reg, other: inc, resident: res }), withG = TB.tax.compute({ regime: reg, other: inc + taxable, resident: res });
      var extra = withG.total - base.total;

      var clubbed = (g("g_sp") * g("g_sprate") + g("g_dil") * g("g_dilrate")) / 100;
      var clubTax = 0;
      if (clubbed) clubTax = TB.tax.compute({ regime: reg, other: inc + clubbed, resident: res }).total - base.total;

      var received = g("m_oth") + g("i_oth") + g("o_oth") + sdv + of;
      var verdict = taxable ?
        "<em>" + T.money(taxable) + "</em> of your gifts is taxable, adding <em>" + T.money(extra) + "</em> of tax" :
        (received ? "None of your gifts is taxable: <em>₹0</em> tax" : exempt ? "Everything you received is exempt: <em>₹0</em> tax" : "No gift received: <em>₹0</em> tax");
      var sub = taxable ? (extra ? "It is added to your income and taxed at your slab rates." :
        res && reg === "new" ? "Your total income stays within what the rebate covers, so no tax is due." : "Your total income is within the basic exemption, so no tax is due.") :
        "From relatives, at marriage, by will or inheritance, a gift is exempt whatever its size.";

      var hints = [];
      if (v.nr) hints.push("<b>Non-resident.</b> Section 5(2) taxes you in India only on income received in India or arising here. A gift paid into an Indian account or of property in India counts. So does a taxable gift from a person resident in India, even if you receive it abroad (section 9(8)); a tax treaty may change this. A non-resident gets no rebate. Check with a chartered accountant.");
      if (clubbed) hints.push("<b>Clubbing.</b> What you give your spouse or son’s wife earns about " + T.money(clubbed) + " a year, which is taxed in your hands, costing " + T.money(clubTax) + " in tax.");

      var rows = [["Exempt gifts", exempt], ["Taxable gifts", taxable], ["Your tax without them", base.total], ["Your tax with them", withG.total], ["Extra tax", extra]];
      if (clubbed) rows.push(["Income clubbed with yours from gifts you give", clubbed], ["Extra tax from clubbing", clubTax]);

      var work = [["Taxable gifts", "Added up from the table", taxable], ["Your income taxed at slab rates", "Before the gifts", inc]];
      withG.lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      work.push(["Tax without the gifts", "", base.total], ["Extra tax", "With less without", extra]);

      var out = {
        verdict: verdict, sub: sub, rows: rows, hint: hints.join("<br>"), work: work,
        notes: ["India has no inheritance tax. An inherited asset’s cost for a later sale is the previous owner’s cost.",
          "Each kind of gift is judged as one lot, and each house or plot as one property. If you received several houses, test each."],
        n: { taxable: taxable, exempt: exempt, extra: extra, base: base.total, clubbed: clubbed, clubTax: clubTax },
        share: "Taxable gifts " + T.money(taxable) + ", tax " + T.money(extra) + "."
      };
      if (lines.length) out.table = { head: ["Gift", "Value", "Taxable"], rows: lines };
      return out;
    }
  });
})();
