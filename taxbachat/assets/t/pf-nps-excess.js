/* Employer PF, NPS and superannuation over the yearly limit: Income-tax Act, 2025, section 17(1)(h) (the employer's
   contributions above TB.tax.L.retireCap in a tax year are a perquisite) and 17(1)(i) with rule 16 of the
   Income-tax Rules, 2026: TP = (PC/2) x R + (PC1 + TP1) x R, R = I / ((balance on the first day + balance on the
   last day) / 2); 16(2)(b): PC1 + TP1 above the first-day balance is ignored. Tax: TB.tax.total. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var pctv = function (x) { var n = parseFloat(String(x == null ? "" : x).replace(/[%,\s]/g, "")); return n > 0 ? Math.min(100, n) : 0; };
  var ul = function (a) { return '<ul class="px-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var L = TB.tax.L, cap = L.retireCap;
    var epf = amt(v.epf), nps = amt(v.nps), saf = amt(v.saf), pc1 = amt(v.pc1), tp1 = amt(v.tp1);
    var opn = amt(v.opn), cls = amt(v.cls), inc = amt(v.inc), ret = pctv(v.ret), ti = amt(v.ti), rg = v.rg === "old" ? "old" : "new";
    var tot = epf + nps + saf;
    if (!tot && !pc1 && !tp1) return { empty: true, emptySub: "Enter your employer's PF, NPS and superannuation contributions to see the taxable excess.", n: { pc: 0, tp: 0, perk: 0 } };

    var pc = Math.max(0, tot - cap), work = [], notes = [];
    work.push(["Employer's PF + NPS + superannuation", M(epf) + " + " + M(nps) + " + " + M(saf), tot],
      ["Less the yearly limit", "Section 17(1)(h)", -Math.min(cap, tot)],
      ["Excess this year (PC)", "Taxed as a perquisite", pc]);

    // R: income credited over the average balance; else the return entered (an estimate).
    var avg = (opn + cls) / 2, R = 0, rWhy;
    if (inc && avg > 0) { R = inc / avg; rWhy = M(inc) + " ÷ average balance " + M(Math.round(avg)); }
    else if (ret) { R = ret / 100; rWhy = "The return you entered, an estimate"; notes.push("R is the return you entered, not the funds' own figures: an estimate. Enter the income credited and both balances for rule 16's R."); }
    else rWhy = "Enter the income credited and the balances, or a return";
    work.push(["Rate of return (R)", rWhy, Math.round(R * 10000) / 100 + "%"]);

    // Rule 16(2)(b): PC1 + TP1 above the balance on the first day is ignored.
    var old = pc1 + tp1, oldUsed = old;
    if (opn && old > opn) { oldUsed = opn; notes.push("Your earlier excess and accretion (" + M(old) + ") are above the balance on 1 April, so only " + M(opn) + " is used (rule 16(2)(b))."); }
    else if (!opn && old) notes.push("Enter the balance on 1 April: if the earlier excess and accretion are above it, the part above is ignored (rule 16(2)(b)).");

    var tpNow = Math.round(pc / 2 * R), tpOld = Math.round(oldUsed * R), tp = tpNow + tpOld, perk = pc + tp;
    work.push(["Accretion on this year's excess", "(" + M(pc) + " ÷ 2) × R", tpNow],
      ["Accretion on earlier excess and accretion", "(" + M(oldUsed) + ") × R", tpOld],
      ["Accretion taxed this year (TP)", "Section 17(1)(i), rule 16", tp],
      ["Perquisite this year", "Excess + accretion", perk]);

    var extra = null;
    if (ti && perk) { extra = TB.tax.total(ti + perk, rg, 30, TB.year()) - TB.tax.total(ti, rg, 30, TB.year()); work.push(["Extra tax on it", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(perk) + ", with surcharge and cess", extra]); }

    if (!pc) notes.unshift("Your employer's contributions this year are within " + M(cap) + ", so nothing new is added for this year" + (old ? "; the earlier excess still earns a taxable accretion." : "."));
    if (nps) notes.push("The employer's NPS still comes off your income under section 124(1) up to its own limit (" + Math.round(L.enpsNew * 100) + "% of basic pay and DA in the new regime); that is separate from this.");
    notes.push("Information, not advice. Not the Income Tax Department.");

    var steps = ["Note for next year: earlier excess " + M(pc1 + pc) + " and accretion taxed " + M(tp1 + tp) + " (if your employer's figures match).",
      "Check that Form 16 (Form 130 from 2026-27) shows " + M(perk) + " as perquisites; if not, ask payroll or add it in your return."];
    if (pc) steps.push("Ask whether some of the employer's NPS or superannuation can be paid as salary instead next year.");

    return {
      n: { pc: pc, tp: tp, perk: perk, R: Math.round(R * 10000) / 10000, extra: extra == null ? 0 : extra },
      verdict: perk ? "Taxable perquisite: <em>" + M(perk) + "</em>" : "Nothing taxable",
      sub: perk ? M(pc) + " excess this year and " + M(tp) + " accretion on the excess" + (extra != null ? "; about " + M(extra) + " extra tax." : ".")
        : "Your employer's contributions are within " + M(cap) + " and there is no earlier excess.",
      rows: [["Excess this year", pc], ["Accretion", tp], ["Perquisite", perk]].concat(extra != null ? [["Extra tax", extra]] : []),
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Employer PF/NPS excess: " + T.strip(M(perk)) + " taxable perquisite.",
      csv: [["Item", "Amount"], ["Excess this year (PC)", pc], ["Accretion (TP)", tp], ["Perquisite", perk], ["R", Math.round(R * 10000) / 10000]]
    };
  }

  TB.calc["employer-pf-nps-excess-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "employer-pf-nps-excess-calculator") TB.tool({ calc: calc });
})();
