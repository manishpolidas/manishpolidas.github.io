/* Old advance kept, cost adjuster (tools/old_advance_cost.py): Income-tax Act, 2025, section 81 (old 51). An advance kept in an
   earlier failed deal comes off the cost (or the 1 April 2001 value), unless it was included in total income. Gain and tax:
   TB.calc["property-capital-gains-calculator"] (prop-sale.js), run on the full cost and on the reduced cost. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, FROM = "2014-04-01", CAP = 1e13;
  var pos = function (x) { return x > 0 && x <= CAP ? Math.round(x) : 0; };
  var NIL = 1e-12;   // the property calculator needs a cost above zero; this one is lost in rounding

  function run(v, cost, reduced) {
    var o = {}, k;
    for (k in v) o[k] = v[k];
    o.acq = "buy"; o.idate = ""; o.tds = 0;
    if (reduced) { o.pcost = cost || NIL; o.fmv01 = 0; o.stamp01 = 0; }
    var r = TB.calc["property-capital-gains-calculator"](o);
    return r.empty ? { bad: r.emptySub } : { cost: Math.round(r.n.cost), gain: r.n.idx ? r.n.gainIdx : r.n.gain, tax: r.n.tax, how: r.n.method };
  }

  P.add("old-advance-kept-cost-adjuster", {
    calc: function (v) {
      var list = [], bad = "", off = 0, kept = 0, notes = [], late = false, unsure = false, prev = false;
      T.list(v, "av").forEach(function (r) {
        var a = pos(r.ava), k = r.avk || "nt", d = P.valid(r.avd) ? r.avd : "", no = list.length + 1;
        if (!a) return;
        if (d && P.valid(v.sdate) && d > v.sdate) bad = bad || "Enter a date before the sale for advance " + no + ".";
        if (d && k !== "prev" && P.valid(v.pdate) && d < v.pdate) bad = bad || "Advance " + no + " is dated before you bought the property. Enter a later date, or choose “A previous owner kept it”.";
        var x = { a: a, d: d, off: k === "nt" || k === "ns" ? a : 0 };
        x.why = k === "tx" ? "Already taxed as income" : k === "back" ? "Not kept from a failed deal" : k === "prev" ? "Kept by someone else" : k === "ns" ? "Taken off, as tax on it is not certain" : "Never taxed";
        if (k !== "back" && k !== "prev") kept += a;
        if (x.off && d >= FROM) late = true;
        if (k === "tx" && d && d < FROM) notes.push("Advance " + no + " was kept before 1 April 2014, when it was normally not taxed as income. Check the return for that year.");
        if (k === "ns") unsure = true;
        if (k === "prev") prev = true;
        off += x.off;
        list.push(x);
      });
      if (!list.length) return { empty: true, emptySub: "Enter the advance you kept, what the property cost and the sale." };
      if (bad) return { empty: true, emptySub: bad };
      if (v.pcost > CAP || v.sprice > CAP) return { empty: true, emptySub: "Enter smaller amounts. One of these is too large to work with." };
      var g0 = run(v);
      if (g0.bad) return { empty: true, emptySub: g0.bad };

      var cut = Math.min(off, g0.cost), over = off - cut, cost = g0.cost - cut, g1 = cut ? run(v, cost, true) : g0, extra = g1.tax - g0.tax;
      var is2001 = v.pdate < "2001-04-01" && g0.cost > pos(v.pcost), base = is2001 ? "1 April 2001 value" : "What you paid";
      var gl = function (g) { return g < 0 ? "a loss of " + M(-g) : M(g); };

      var verdict, sub, hint = [], todo = [];
      if (!off) {
        verdict = "Your cost stays at <em>" + M(g0.cost) + "</em>";
        sub = kept ? "The money you kept was already taxed as income, so it does not come off the cost." : "None of this money comes off your cost.";
      } else {
        verdict = "Your cost falls to <em>" + M(cost) + "</em>";
        sub = M(cut) + " of old advances comes off, " + (extra > 0 ? "which adds " + M(extra) + " of tax on this sale." : "but it adds no tax on these figures.");
      }
      if (late) hint.push("<b>Check the earlier year.</b> An advance kept from 1 April 2014 should normally have been taxed as income in that year. If your return shows it, choose that option and your cost goes back up.");
      else if (unsure) hint.push("<b>Find out if it was taxed.</b> If it was shown as income, it does not come off your cost.");
      if (over) hint.push("<b>The advances are bigger than the cost.</b> The cost is taken as nil. What happens to the other " + M(over) + " is not in the section, so get advice.");
      if (prev) notes.push("An advance kept by a previous owner is left out, because the Act speaks of money kept by the person now taxed.");
      if (is2001 && cut) notes.push("You use the 1 April 2001 value, so the advance comes off that value.");
      if (g1.how === "idx" && cut) notes.push("The reduced cost is indexed, so the gain goes up by more than the advance.");
      if (v.sdate < "2026-04-01") notes.push("The sale was before 1 April 2026, so the 1961 Act applies: section 51 (now section 81).");

      var HOW = { flat: "12.5% without indexation", idx: "20% with indexation", slab: "At your slab rates", none: "No taxable gain" };
      var rows = [["Cost before the adjustment", g0.cost], ["Old advances taken off", cut], ["Adjusted cost", cost], [g1.gain < 0 ? "Loss on the sale" : "Gain on the sale", Math.abs(g1.gain)],
        ["Tax on the gain", g1.tax], ["Extra tax because of the old advances", extra]];
      var head = ["Advance", "Date kept", "Taken off the cost", "Why"];
      var trows = list.map(function (x, i) { return { cls: x.off ? "hi" : "", cells: [(i + 1) + ". " + M(x.a), x.d ? P.day(x.d) : "Not given", M(x.off), x.why] }; });
      var work = [[base, is2001 ? "Higher than what you paid" : "The full cost", g0.cost], ["Old advances", over ? "Held to the cost" : "Kept and not taxed", -cut], ["Adjusted cost", "Used for the gain", cost],
        ["Tax on the full cost", HOW[g0.how] + ", on " + (g0.gain < 0 ? "" : "a gain of ") + gl(g0.gain), g0.tax], ["Tax on the adjusted cost", HOW[g1.how] + ", on " + (g1.gain < 0 ? "" : "a gain of ") + gl(g1.gain), g1.tax], ["Extra tax", "The difference", extra]];
      if (off) todo.push("Use the adjusted cost of " + M(cost) + " in the capital gains part of your return.");
      if (late || unsure) todo.push("Look for the advance in your return for the year the deal was called off, under income from other sources.");
      if (kept > off) todo.push("Keep the return that shows the advance as income. It is your proof for the full cost.");
      todo.push("Keep the old agreement, the cancellation papers and the bank entry for each advance.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { cost0: g0.cost, off: cut, over: over, cost: cost, gain: g1.gain, tax: g1.tax, tax0: g0.tax, extra: extra },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
