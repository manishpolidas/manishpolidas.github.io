/* Compulsory acquisition compensation calculator (tools/compulsory_acquisition.py). Income-tax Act, 2025:
   section 67(12) and (13) (Gazette page 107): the gain on the first award is income of the tax year in which any of it
   is first received; each enhancement is income of the year received (of the year of the final order if paid under
   an interim order), with a cost of nil. Section 72 and 197 (pages 117, 221 to 222): 12.5%, or for a resident
   individual or HUF with land or a building acquired before 23 July 2024 the lower of that and 20% with indexation.
   Sections 92(2)(i), 93(1)(f), 278(1) (pages 138, 142, 315): interest is other income of the year received, 50% of it
   deducted. Schedule III Sl. No. 18 (pages 507 to 508): urban farmland farmed for 2 years, gain exempt. Finance Act,
   2026, Schedule III serial 38C: an award under the 2013 law, exempt (applied from tax year 2026-27 only). Section 89
   and 85(1) (pages 134, 129): the reinvestment clock runs from receipt. Tax: TB.prop.extra (prop-lib.js). */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, SLUG = "compulsory-acquisition-compensation-calculator";
  var CUT = "2024-07-23", TAXED = { 2025: 1, 2026: 1 };

  function calc(v) {
    var need = [];
    if (!P.valid(v.pdate)) need.push("the date you bought it");
    if (!(v.pcost > 0)) need.push("what you paid");
    if (!P.valid(v.tdate)) need.push("the date of transfer");
    if (!(v.award > 0)) need.push("the first award");
    if (!P.valid(v.arec)) need.push("the date you first received it");
    if (need.length) return { empty: true, emptySub: "Enter " + need.join(", ") + "." };
    if (v.tdate < v.pdate) return { empty: true, emptySub: "The date of transfer is before the purchase date. Check both dates." };
    if (v.arec < v.pdate) return { empty: true, emptySub: "The award is dated before the purchase. Check the dates." };
    if (P.fy(v.tdate) > P.LATEST) return { empty: true, emptySub: "This page covers transfers up to 31 March 2027." };
    var res = v.res !== "nr", lt = P.longer(v.pdate, v.tdate, 24), farm = v.farm || "no", law13 = v.law === "2013";
    var items = [], bad = "";
    T.list(v, "enh").forEach(function (r, k) {
      if (!(r.enha > 0)) return;
      if (!P.valid(r.enhd)) { bad = bad || "Enter the date increase " + (k + 1) + " was received."; return; }
      var fin = P.valid(r.enhf) ? r.enhf : "";
      items.push({ kind: "enh", label: "Increase " + (k + 1) + (fin ? " (interim order; final order " + P.day(fin) + ")" : ""), amt: r.enha, d: fin || r.enhd, flat: r.enha, idx: r.enha });
    });
    T.list(v, "int").forEach(function (r, k) {
      if (!(r.inta > 0)) return;
      if (!P.valid(r.intd)) { bad = bad || "Enter the date interest " + (k + 1) + " was received."; return; }
      items.push({ kind: "int", label: "Interest " + (k + 1), amt: r.inta, d: r.intd, taxable: r.inta / 2 });
    });
    if (bad) return { empty: true, emptySub: bad };

    // The first award: cost and improvements, indexed to the year of transfer when that option is open.
    var imp = v.imp > 0 ? v.imp : 0, sell = v.tcost > 0 ? v.tcost : 0, tfy = P.fy(v.tdate);
    var cfy = Math.max(2001, P.fy(v.pdate)), ifyr = P.valid(v.impd) ? Math.max(2001, P.fy(v.impd)) : cfy;
    var idxCost = v.pcost * P.CII[tfy] / P.CII[cfy] + imp * P.CII[tfy] / P.CII[ifyr];
    var gain = v.award - v.pcost - imp - sell, gainIdx = v.award - idxCost - sell;
    var idxOk = res && lt && v.pdate < CUT;
    items.unshift({ kind: "award", label: "First award", amt: v.award, d: v.arec, flat: gain, idx: idxOk ? gainIdx : gain });

    // Exempt capital gains: rural farmland (not a capital asset), urban farmland farmed 2 years, a 2013-law award (2026-27 on).
    items.forEach(function (it) {
      it.fy = P.fy(it.d);
      if (it.kind === "int") { it.head = "Other sources"; it.why = "Half of it, after the 50% deduction"; return; }
      it.head = "Capital gains, " + (lt ? "long-term" : "short-term");
      it.ex = farm === "rural" ? "Rural farmland is not a capital asset" : farm === "urban" ? "Exempt: urban farmland farmed for 2 years"
        : law13 && it.fy >= 2026 ? "Exempt: an award under the 2013 law (serial 38C)" : "";
      it.taxable = it.ex ? 0 : Math.max(0, it.flat);
      it.why = it.ex || (it.kind === "award" ? (it.flat < 0 ? "A loss: the award is less than the cost" : "Award less cost" + (imp ? ", improvements" : "") + (sell ? " and transfer costs" : "")) : "Cost taken as nil");
    });

    // Tax, year by year: other income the same each year; 2025-26 only for transfers from 23 July 2024.
    var years = {}, order = [];
    items.forEach(function (it) { if (!years[it.fy]) { years[it.fy] = []; order.push(it.fy); } years[it.fy].push(it); });
    order.sort();
    var totTax = 0, rows = [], untaxed = [], ixWin = 0;
    order.forEach(function (fy) {
      var its = years[fy], other = 0, flat = 0, idx = 0, lts = 0, sts = 0, n = 0;
      its.forEach(function (it) {
        if (it.kind === "int") { other += it.taxable; n += it.taxable; return; }
        if (!it.taxable) return;
        n += it.taxable;
        if (!lt) sts += it.taxable; else { flat += it.taxable; idx += Math.max(0, it.idx); lts += 1; }
      });
      var tax = null, how = "";
      if (n > 0 && TAXED[fy] && (fy === 2026 || v.tdate >= CUT || !flat)) {
        var base = P.income(v, P.yearName(fy));
        var eF = P.extra(base, { other: other + sts, ltcg112: flat });
        tax = eF.tax; how = lt && flat ? "12.5%" : "";
        if (lt && flat && idxOk) {
          var award = its.filter(function (x) { return x.kind === "award" && x.taxable; })[0];
          if (award) {
            var eI = P.extra(base, { other: other, ltcg112: flat - award.taxable, ltcg112idx: Math.max(0, award.idx) });
            if (eI.tax < tax) { tax = eI.tax; how = "20% with indexation on the award"; ixWin = 1; }
          }
        }
        totTax += tax;
      } else if (n > 0) untaxed.push(P.yearName(fy));
      rows.push({ fy: fy, its: its, n: n, tax: tax, how: how });
    });

    var gainTaxable = 0, intTaxable = 0, exempt = 0;
    items.forEach(function (it) { if (it.kind === "int") intTaxable += it.taxable; else if (it.ex) exempt += Math.max(0, it.flat); else gainTaxable += it.taxable; });
    var table = { head: ["Tax year", "Item", "Received", "Head", "Taxable", "Extra tax for the year"], rows: [] };
    rows.forEach(function (r) {
      r.its.forEach(function (it, k) {
        table.rows.push({ cls: it.ex ? "" : "hi", cells: [k ? "" : P.yearName(r.fy), it.label + ": " + it.why, M(it.amt), it.head, it.ex ? "Exempt" : M(Math.round(it.taxable)),
          k ? "" : r.tax == null ? (r.n ? "Not worked out" : "Nil") : M(r.tax) + (r.how ? " (" + r.how + ")" : "")] });
      });
    });

    var vd, sub;
    if (!gainTaxable && !intTaxable) { vd = "<em>Nothing taxable</em> on what you entered"; sub = exempt ? "The gain of " + M(exempt) + " is exempt." : "The award is less than your cost."; }
    else {
      vd = "Taxable: <em>" + M(Math.round(gainTaxable)) + "</em> of gains and <em>" + M(Math.round(intTaxable)) + "</em> of interest";
      sub = "Spread over " + order.length + (order.length > 1 ? " tax years" : " tax year") + (totTax ? ". Extra tax worked out: " + M(totTax) + "." : ".");
    }
    var notes = [];
    if (untaxed.length) notes.push("Tax for " + untaxed.join(", ") + " is not worked out here: this page uses the rates for 2025-26 (long-term gains on transfers from 23 July 2024) and 2026-27 only.");
    if (law13) notes.push("Serial 38C of Schedule III, added by the Finance Act, 2026, is applied from tax year 2026-27. The date it applies from, and whether it covers interest, are not confirmed here: check before you file.");
    if (farm === "urban") notes.push("The exemption needs farming by you, a parent or your HUF for the 2 years just before the transfer, and land within the town limits or distances in section 2(22)(iii). Keep the land records.");
    if (!lt && gainTaxable) notes.push("Held 24 months or less up to the date of transfer, so the gain is short-term and taxed at your slab rates.");
    if (!res) notes.push("Non-residents get no indexation choice.");
    notes.push("Interest is taxed in the year you receive it, even if it covers many years; 50% of it is deducted and nothing else.");

    var nx = [["reinvestment-deadline-tracker", "Track the dates to reinvest the gain"]];
    var hint = "";
    if (gainTaxable && lt) {
      hint = "<b>Reinvest to save the tax.</b> Because the compensation came after the transfer, the time to buy 54EC bonds (section 85), a house (section 82) or farmland (section 83) runs from the day you received it (section 89, the old 54H). For bonds that is 6 months: by " + P.day(P.addMonths(v.arec, 6)) + " for the first award.";
      nx.push(["capital-gains-exemption-calculator", "Work out what a house or bonds could save"]);
    }
    if (farm !== "no") nx.push(["farmland-sale-checker", "Check whether the farmland is a capital asset"]);
    nx.push(["interest-on-enhanced-compensation", "Interest on compensation: the rule"]);

    return {
      verdict: vd, sub: sub, table: table, hint: hint, notes: notes,
      next: "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"ca-l\">" + nx.map(function (x) { return "<li><a href=\"../" + x[0] + "/\">" + x[1] + "</a></li>"; }).join("") + "</ul></div>",
      work: [["Held", lt ? "More than 24 months up to the transfer: long-term" : "24 months or less up to the transfer: short-term", ""],
        ["Gain on the award", M(v.award) + " less cost " + M(v.pcost) + (imp ? ", improvements " + M(imp) : "") + (sell ? ", transfer costs " + M(sell) : ""), Math.round(gain)]]
        .concat(idxOk ? [["Indexed gain on the award", "Cost indexed " + P.CII[tfy] + " ÷ " + P.CII[cfy] + " to " + P.yearName(tfy) + ", the year of transfer", Math.round(gainIdx)]] : [])
        .concat([["Enhanced compensation", "Cost nil (section 67(13))", items.filter(function (x) { return x.kind === "enh"; }).reduce(function (s, x) { return s + x.amt; }, 0)],
          ["Interest, taxable half", "Section 93(1)(f): 50% deducted", Math.round(intTaxable)]]),
      n: { gain: Math.round(gain), gainIdx: idxOk ? Math.round(gainIdx) : 0, lt: lt ? 1 : 0, gainTaxable: Math.round(gainTaxable), intTaxable: Math.round(intTaxable),
        exempt: Math.round(exempt), tax: totTax, years: order.length, idx: ixWin, firstYear: P.yearName(order[0]) },
      text: "Compulsory acquisition: taxable gains " + M(Math.round(gainTaxable)) + ", taxable interest " + M(Math.round(intTaxable)) + (totTax ? ", extra tax " + M(totTax) : "") + ".",
      csv: [["Tax year", "Item", "Received", "Head", "Taxable"]].concat(items.map(function (it) {
        return [P.yearName(it.fy), it.label, it.amt, it.head, it.ex ? 0 : Math.round(it.taxable)];
      })).concat([[], ["Extra tax worked out", totTax]])
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
