/* HUF tax calculator: a Hindu Undivided Family is a taxpayer of its own. Tax comes from TB.tax.compute with the rebate left out, because section 156
   gives the rebate to resident individuals only; the HUF has no standard deduction and no age-based exemption. */
(function () {
  var T = TB.T, L = TB.tax.L;

  // Slab tax plus surcharge less marginal relief, then cess: the engine's figure without the rebate.
  function noRebate(r) { return Math.round((r.slabTax + r.surcharge - r.relief) * 1.04); }

  TB.tool({
    calc: function (v) {
      var g = function (k) { return v[k] || 0; };
      var rent = g("rent"), nav = Math.max(0, rent - g("munic")), hli = g("hli");
      var hp = rent ? nav * 0.7 - hli : (hli ? -hli : 0);
      var oth = g("oth"), div = g("div");
      if (!rent && !oth && !div) return { empty: true, emptySub: "Enter the HUF’s rent, interest or dividends to see its tax." };
      var member = v.src === "member", k = g("k_inc"), kreg = v.k_reg === "old" ? "old" : "new";

      var c80 = Math.min(L.c80, g("c80")), d80 = Math.min(v.sr ? L.d80Senior : L.d80, g("d80"));
      var hn = TB.tax.compute({ regime: "new", hp: hp, other: oth, div: div });
      var ho = TB.tax.compute({ regime: "old", hp: hp, other: oth, div: div, ded: c80 + d80 });
      var tn = noRebate(hn), to = noRebate(ho), best = to < tn ? "old" : "new", huf = Math.min(tn, to);
      var bestR = best === "old" ? ho : hn;
      var income = Math.max(0, (hp > 0 ? hp : 0) + oth + div);

      // In the karta's hands: the same income, at his rates, without the HUF's own deductions.
      var kBase = TB.tax.compute({ regime: kreg, other: k }), kWith = TB.tax.compute({ regime: kreg, other: k + oth, hp: hp, div: div });
      var kExtra = kWith.total - kBase.total;
      var hufPays = member ? 0 : huf, saving = member ? 0 : kExtra - huf;

      var verdict, sub;
      if (member) {
        verdict = "No saving: this income is taxed as the member’s, about <em>" + T.money(kExtra) + "</em>";
        sub = "Property a member puts into the HUF without adequate return stays taxed as theirs (section 99(3)). The HUF pays nothing on it, and neither side gains.";
      } else {
        verdict = "The HUF pays <em>" + T.money(huf) + "</em>; in the karta’s hands it would cost <em>" + T.money(kExtra) + "</em>";
        sub = saving > 0 ? "A saving of " + T.money(saving) + " a year, with the HUF in the " + best + " regime." :
          saving < 0 ? "The karta’s rates are lower here, so the HUF costs " + T.money(-saving) + " more." : "No difference.";
      }

      var cmp = [{ label: "HUF, new regime", value: T.money(tn), win: !member && best === "new", rows: [["Taxable income", hn.ti], ["Tax with cess, no rebate", tn]] },
        { label: "HUF, old regime", value: T.money(to), win: !member && best === "old", rows: [["Taxable income", ho.ti], ["80C and 80D", c80 + d80], ["Tax with cess, no rebate", to]] }];

      var work = [["HUF income at slab rates", "Rent after municipal tax and the 30% deduction, plus other income", income]];
      bestR.lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      work.push(["Add back the rebate", "Section 156 is for resident individuals only; an HUF gets none", bestR.rebate],
        ["HUF tax", "Cheaper regime, with cess", huf],
        ["Karta’s tax without it", T.money(k) + " in the " + kreg + " regime", kBase.total], ["Karta’s tax with it", "", kWith.total]);

      return {
        verdict: verdict, sub: sub, cmp: cmp,
        rows: [["HUF’s tax", hufPays], ["Karta’s extra tax if it were his income", kExtra], saving < 0 ? ["Extra tax with the HUF", -saving] : ["Tax saved by the HUF", saving]],
        hint: member ? "" : "<b>No rebate for an HUF.</b> A resident individual with income up to ₹12 lakh pays nothing in the new regime. An HUF pays tax above its ₹4 lakh basic exemption (₹2.5 lakh in the old regime).",
        work: work,
        notes: ["Only income that truly belongs to the HUF saves tax: ancestral or inherited property and what it earns. Your own salary can’t go through it."],
        n: { hufNew: tn, hufOld: to, huf: hufPays, karta: kExtra, saving: saving, income: Math.round(income), reg: best },
        share: "My HUF’s tax: " + T.money(hufPays) + (saving < 0 ? " (costs " + T.money(-saving) + " more than in my hands)." : " (saves " + T.money(saving) + ").")
      };
    }
  });
})();
