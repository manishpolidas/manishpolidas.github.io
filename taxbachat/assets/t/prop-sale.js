/* Property capital gains calculator: tax on selling land or a building, for sales from 23 July 2024 to 31 March 2027.
   Sums: cost (or the 1 April 2001 value), improvements, the stamp duty value rule, indexation against 12.5%, the
   buyer's TDS. Tax comes from TB.tax.compute through TB.prop.extra. Needs prop-lib.js. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M;
  var CUT = "2024-07-23", Y2001 = "2001-04-01";

  // Download CSV / Excel: the result's own figures, one row each.
  function addCsv(r) {
    if (!r || r.empty || r.csv) return r;
    var T = TB.T, out = [["Item", "Value"]], add = function (x) { if (x) out.push([T.strip(String(x[0])), typeof x[1] === "number" ? x[1] : T.strip(String(x[1] == null ? "" : x[1]))]); };
    (r.rows || []).forEach(add);
    if (!(r.rows || []).length && r.table && r.table.rows) { out = [r.table.head.map(function (h) { return T.strip(String(h)); })]; r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); }); }
    if (out.length > 1) r.csv = out;
    return r;
  }
  var cfg = {
    calc: function (v) {
      var need = [];
      if (!P.valid(v.pdate)) need.push("the date you bought it");
      if (!(v.pcost > 0)) need.push("what you paid");
      if (!P.valid(v.sdate)) need.push("the date you sold it");
      if (!(v.sprice > 0)) need.push("the sale price");
      if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + " to see the tax." };
      if (v.sdate < v.pdate) return { empty: true, emptySub: "The sale date is before the purchase date. Check both dates." };
      if (v.sdate < CUT) return { empty: true, emptySub: "This calculator is for sales on or after 23 July 2024, when the current rates began. Before that, long-term gains were taxed at 20% with indexation." };
      var sfy = P.fy(v.sdate);
      if (sfy > P.LATEST) return { empty: true, emptySub: "This calculator covers sales up to 31 March 2027 (tax year 2026-27)." };
      var year = P.yearName(sfy), inh = v.acq === "inh", res = v.res !== "nr";
      var lt = P.longer(v.pdate, v.sdate, 24);

      // What counts as the sale price: the stamp duty value if it is more than 110% of the price.
      var price = v.sprice, stamp = v.stamp, useStamp = stamp > 0 && stamp * 10 > price * 11;
      var full = useStamp ? stamp : price;

      // Cost: what was paid, or the 1 April 2001 value (capped at the stamp duty value then) if higher.
      var pre01 = v.pdate < Y2001, cost = v.pcost, fmv = 0, usedFmv = false;
      if (pre01 && v.fmv01 > 0) {
        fmv = v.stamp01 > 0 ? Math.min(v.fmv01, v.stamp01) : v.fmv01;
        if (fmv > cost) { cost = fmv; usedFmv = true; }
      }

      // Improvements, each indexed by its own year.
      var imps = [], impSum = 0, skipped = 0, bad = "";
      T.list(v, "imp").forEach(function (r, k) {
        if (!(r.impa > 0)) return;
        if (!P.valid(r.impd)) { bad = bad || "Give improvement " + (k + 1) + " a date."; return; }
        if (r.impd < v.pdate) { bad = bad || "Improvement " + (k + 1) + " is dated before the purchase."; return; }
        if (r.impd > v.sdate) { bad = bad || "Improvement " + (k + 1) + " is dated after the sale."; return; }
        if (pre01 && r.impd < Y2001) { skipped += r.impa; return; }
        imps.push({ d: r.impd, a: r.impa, fy: P.fy(r.impd) });
        impSum += r.impa;
      });
      if (bad) return { empty: true, emptySub: bad };

      var sell = v.tcost || 0;
      var gain = full - cost - impSum - sell;

      // Indexation: residents only, for property acquired before 23 July 2024.
      var acq = inh && P.valid(v.idate) ? v.idate : v.pdate;
      var elig = res && acq < CUT;
      var fromD = inh && v.ixfrom === "mine" && P.valid(v.idate) ? v.idate : v.pdate;
      var baseFy = Math.max(2001, P.fy(fromD)), ciiB = P.CII[baseFy], ciiS = P.CII[sfy];
      var idxCost = cost * ciiS / ciiB, idxImp = 0;
      imps.forEach(function (i) { idxImp += i.a * ciiS / P.CII[i.fy]; });
      var gainIdx = full - idxCost - idxImp - sell;

      var base = P.income(v, year), tds = v.tds || 0;
      var out = { n: { consideration: full, cost: cost, improvements: impSum, gain: Math.round(gain), lt: lt ? 1 : 0, tds: tds } };
      var work = [["Sale price used", useStamp ? "The stamp duty value, because it is more than 110% of the price" : "The price in the deed", full]];
      if (usedFmv) work.push(["Cost: the 1 April 2001 value", "Higher than what was paid" + (v.stamp01 > 0 && v.fmv01 > v.stamp01 ? ", held to the stamp duty value on that date" : ""), -cost]);
      else work.push(["Cost of buying", inh ? "The previous owner’s cost" : "What you paid, with stamp duty and registration", -cost]);
      if (impSum) work.push(["Improvements", imps.length + (imps.length > 1 ? " items" : " item"), -impSum]);
      if (sell) work.push(["Selling costs", "Brokerage and transfer costs", -sell]);

      var hint = "";
      if (useStamp) hint = "<b>The stamp duty value counts.</b> It is " + M(stamp) + ", more than 110% of the " + M(price) + " in your deed, so your gain is worked out on " + M(stamp) + ". The buyer is taxed on the difference.";
      else if (stamp > price) hint = "<b>Within the 10% margin.</b> The stamp duty value is above your price by no more than 10%, so your price is used.";
      var notes = [];
      if (skipped) notes.push("Improvements made before 1 April 2001 (" + M(skipped) + ") are left out: they are already in the 2001 value.");
      if (pre01 && !fmv) notes.push("You bought before 1 April 2001. Its value on that date can replace what you paid and cut the gain: add it in the 2001 box.");
      if (inh) notes.push("For inherited or gifted property the calculator uses the previous owner’s cost and purchase date, as the law does." + (elig && lt ? " Indexation starts from " + (fromD === v.pdate ? "the year the previous owner first held it" : "the year you received it") + ". Courts and the department have not always agreed on that year, so see a chartered accountant if the difference is large." : ""));
      if (!res) notes.push("Non-residents get no indexation choice, and the buyer deducts tax under section 195 at a higher rate: use the " + P.link("nri-property-tds-calculator", "NRI property TDS calculator") + ".");
      notes.push("The tax shown is the extra tax this sale adds to your other income, with cess. No exemption is applied: " + P.link("capital-gains-exemption-calculator", "see what a house, bonds or land could save") + ".");
      out.notes = notes;
      out.n.method = "none"; out.n.tax = 0;

      var effGain = elig && lt ? Math.min(gain, gainIdx) : gain;
      if (effGain <= 0 && gain <= 0) {
        out.verdict = gain === 0 ? "No tax: no gain on this sale" : "No tax: a loss of <em>" + M(-gain) + "</em>";
        out.sub = gain < 0 ? "A " + (lt ? "long-term loss can be set off against long-term gains only" : "short-term loss can be set off against any capital gain") + ", and carried forward for 8 years if your return is filed on time." : "";
        out.rows = [["Sale price used", full], ["Cost, improvements and selling costs", cost + impSum + sell], [gain < 0 ? "Loss" : "Gain", gain]];
        out.work = work.concat([[gain < 0 ? "Loss" : "Gain", "", gain]]);
        out.hint = hint;
        return out;
      }

      var tax, rows, work2 = work.slice();
      if (!lt) {
        var e = P.extra(base, { other: Math.max(0, gain) });
        tax = e.tax;
        rows = [["Sale price used", full], ["Cost, improvements and selling costs", cost + impSum + sell], ["Short-term gain", gain], ["Extra tax at your slab rates", tax]];
        work2.push(["Short-term gain", "Held 24 months or less, so it is added to your other income", gain]);
        work2.push(["Extra tax from the gain", "Tax on your income with the gain, less tax without it, with cess", tax]);
        out.verdict = "Tax on this sale: <em>" + M(tax) + "</em>";
        out.sub = "A short-term gain of " + M(gain) + ", taxed at your slab rates because you held it 24 months or less.";
        out.n.method = "slab";
        out.n.taxSlab = tax;
      } else {
        var eN = P.extra(base, { ltcg112: Math.max(0, gain) });
        var eI = elig ? P.extra(base, { ltcg112idx: Math.max(0, gainIdx) }) : null;
        var useIdx = !!eI && eI.tax < eN.tax;
        tax = useIdx ? eI.tax : eN.tax;
        var useG = Math.max(0, useIdx ? gainIdx : gain);
        out.n.tax125 = eN.tax; out.n.gainIdx = Math.round(gainIdx); out.n.idxCost = Math.round(idxCost + idxImp);
        out.n.idx = useIdx ? 1 : 0; out.n.method = useIdx ? "idx" : "flat";
        work2.push(["Long-term gain, no indexation", "Held more than 24 months", gain]);
        if (eI) {
          out.n.taxIdx = eI.tax;
          out.cmp = [
            { label: "12.5%, no indexation", value: M(eN.tax), win: !useIdx, rows: [["Gain", Math.max(0, gain)], ["Extra tax, with cess", eN.tax]] },
            { label: "20%, with indexation", value: M(eI.tax), win: useIdx, rows: [["Indexed cost", Math.round(idxCost + idxImp)], ["Gain", Math.max(0, gainIdx)], ["Extra tax, with cess", eI.tax]] }
          ];
          work2.push(["Index the cost", "Cost × " + ciiS + " ÷ " + ciiB + ": the index for " + P.yearName(sfy) + " over " + (baseFy === 2001 ? "2001-02, the base year" : P.yearName(baseFy)), -Math.round(idxCost)]);
          imps.forEach(function (i) { work2.push(["Index an improvement", M(i.a) + " × " + ciiS + " ÷ " + P.CII[i.fy] + " (" + P.yearName(i.fy) + ")", -Math.round(i.a * ciiS / P.CII[i.fy])]); });
          work2.push(["Long-term gain with indexation", "Sale price, less indexed cost and improvements, less selling costs", gainIdx]);
          work2.push(["Extra tax at 12.5% without indexation", "With cess", eN.tax]);
          work2.push(["Extra tax at 20% with indexation", "With cess", eI.tax]);
          work2.push(["You pay the lower", useIdx ? "20% with indexation" : "12.5% without indexation", tax]);
        } else {
          work2.push(["Extra tax at 12.5%", "Tax on your income with the gain, less tax without it, with cess", tax]);
        }
        rows = [["Sale price used", full], ["Cost, improvements and selling costs" + (useIdx ? ", indexed" : ""), Math.round(full - sell + sell - useG) > 0 ? Math.round(full - useG) : 0], ["Long-term gain", useG], ["Extra tax, with cess", tax]];
        out.verdict = "Tax on this sale: <em>" + M(tax) + "</em>";
        out.sub = "A long-term gain of " + M(useG) + (useIdx ? ", taxed at 20% with indexation: the lower of your two options." : eI ? ", taxed at 12.5% without indexation: the lower of your two options." : ", taxed at 12.5%.") + (eI && Math.abs(eN.tax - eI.tax) < 1 ? " Both options give the same tax." : "");
        if (res && !elig) notes.push("Indexation is only for property acquired before 23 July 2024.");
      }
      out.n.tax = tax;
      // The "Advance tax on the gain" link takes this sale to the advance tax page (tax year TB.tax.YEAR only), with the
      // gain in the box for the rate used here: 20% with indexation when that wins, 12.5% otherwise, slab income if
      // short-term. Your other figures go with it; the buyer's TDS goes in as TDS.
      if (year === TB.tax.YEAR) {
        var q = { how: "inc", regime: base.regime, res: res ? "res" : "nr", salary: base.salary, other: base.other, tds: tds };
        if (v.age > 0) q.age = v.age;
        if (base.regime === "old" && base.dedOld) q.ded = base.dedOld;
        if (!lt) q.other = base.other + Math.max(0, gain);
        else q[useIdx ? "ltcg112idx" : "ltcg112"] = Math.max(0, useG);
        out.adv = Object.keys(q).filter(function (k) { return q[k] !== "" && q[k] != null && q[k] !== 0; })
          .map(function (k) { return k + "=" + encodeURIComponent(typeof q[k] === "number" ? Math.round(q[k]) : q[k]); }).join("&");
      }
      var pay = tax - tds;
      out.n.pay = pay;
      if (tds) rows.push(["Less TDS the buyer deducted", -tds]);
      rows.push(pay < 0 ? ["Refundable, from the TDS", -pay] : ["Left to pay in your return", pay]);
      out.rows = rows;
      // With no TDS the working ends on the tax, the headline figure; TDS, when entered, is settled after it.
      if (tds) {
        work2.push(["Less the buyer’s TDS", "Section 194-IA TDS paid on your PAN, a credit", -tds]);
        work2.push([pay < 0 ? "Refund" : "Tax left to pay", "", Math.abs(pay)]);
      }
      out.work = work2;
      var tdsHint = "";
      var tdsBase = Math.max(price, stamp > 0 ? stamp : 0);
      if (!tds && tdsBase >= 5e6 && res) tdsHint = "<b>Buyer’s TDS.</b> For a price or stamp duty value of ₹50 lakh or more the buyer pays 1% of the price (or of the stamp duty value, if more) to the government: about " + M(Math.round(tdsBase / 100)) + " here. Find it in Form 26AS or the AIS and enter it above.";
      out.hint = hint + (hint && tdsHint ? " " : "") + tdsHint;
      out.share = "Tax on my property sale: " + M(tax) + ".";
      return out;
    }
  };
  // Point "Advance tax on the gain" at the advance tax page with this sale filled in (out.adv), or back to the plain page.
  cfg.render = function (r) {
    var a = document.querySelector('#tnext a[href$="/advance-tax-calculator/"], #tnext a[data-href0]');
    if (!a) return;
    if (!a.hasAttribute("data-href0")) a.setAttribute("data-href0", a.getAttribute("href"));
    a.setAttribute("href", a.getAttribute("data-href0") + (r && !r.empty && r.adv ? "?" + r.adv : ""));
  };
  var calc0 = cfg.calc;
  cfg.calc = function (v) { return addCsv(calc0(v)); };
  P.add("property-capital-gains-calculator", cfg);
})();
