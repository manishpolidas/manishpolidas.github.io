/* Stamp duty value dispute helper (tools/stamp_dispute.py): Income-tax Act, 2025, section 78 (old 50C), seller's side. Picks the
   stamp duty value, applies the margin (page data), checks the Valuation Officer conditions in 78(2), and shows the tax at each
   figure the officer might reach. Gain and tax: TB.calc["property-capital-gains-calculator"] (prop-sale.js), once a value. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, CAP = 1e13;
  var pos = function (x) { return x > 0 && x <= CAP ? Math.round(x) : 0; };

  // The property calculator's answer when `full` is the sale price, with no stamp duty value to apply again.
  function gainAt(v, full) {
    var o = {}, k;
    for (k in v) o[k] = v[k];
    o.sprice = full; o.stamp = 0; o.tds = 0; o.acq = "buy"; o.idate = "";
    var r = TB.calc["property-capital-gains-calculator"](o);
    return r.empty ? { bad: r.emptySub } : { gain: r.n.idx ? r.n.gainIdx : r.n.gain, tax: r.n.tax, how: r.n.method };
  }

  P.add("stamp-value-dispute-helper", {
    calc: function (v) {
      var PCT = 100 + (T.data() || {}).margin_pct, price = pos(v.price), reg = pos(v.sdvreg), agr = pos(v.sdvagr), own = pos(v.own);
      if (v.price > CAP || v.sdvreg > CAP || v.sdvagr > CAP || v.own > CAP) return { empty: true, emptySub: "Enter smaller amounts. One of these is too large to work with." };
      if (!price || !reg) return { empty: true, emptySub: "Enter the sale price and the stamp duty value." };
      var sd = P.valid(v.sdate) ? v.sdate : "", ad = P.valid(v.adate) ? v.adate : "";
      if (sd && ad && ad > sd) return { empty: true, emptySub: "Enter an agreement date before the registration date. Check both dates." };

      var notes = [], hint = [], todo = [], bank = v.pay === "bank";
      var useAgr = !!(ad && sd && ad < sd && bank && agr), sdv = useAgr ? agr : reg;
      if ((ad || agr) && !useAgr) {
        var why = !ad ? "enter the agreement date" : !sd ? "enter the registration date" : ad === sd ? "the agreement and the registration are on the same day" : !agr ? "enter the stamp duty value on that date" : "no part of the price came through a bank by that date";
        notes.push("The agreement-date value is not used: " + why + ".");
      }
      if (useAgr && agr > reg) notes.push("The agreement-date value is higher than the registration-date value. The Act says it “may be taken”, so whether you can use the lower one is a question for a chartered accountant.");

      var limit = Math.round(price * PCT / 100), deemed = sdv * 100 > price * PCT, full = deemed ? sdv : price;
      var claim = own > 0 && own < sdv, clear = v.disp !== "yes", open = deemed && claim && clear;
      var at = function (x) { return x >= sdv ? sdv : Math.max(x, price); };   // the price counted if the officer says x
      var target = claim ? at(own) : 0;

      // Tax, when the purchase details are there.
      var haveCost = P.valid(v.pdate) && v.pcost > 0 && sd, g0 = haveCost ? gainAt(v, full) : null, bad = g0 && g0.bad;
      if (bad) { notes.push("The tax is not shown. " + bad); g0 = null; }
      else if (!haveCost) notes.push("Add the registration date, the date you bought it and what you paid to see the tax at stake.");
      var gP = g0 && deemed ? gainAt(v, price) : null, gT = g0 && deemed && claim ? gainAt(v, target) : null;
      var stake = gP ? g0.tax - gP.tax : 0, save = gT ? g0.tax - gT.tax : 0;

      var verdict, sub;
      if (!deemed) {
        verdict = "Nothing to dispute: your price of <em>" + M(price) + "</em> counts";
        sub = sdv > price ? "The stamp duty value of " + M(sdv) + " is within " + PCT + "% of your price." : "The stamp duty value is not above your price.";
      } else if (!own) {
        verdict = "The stamp duty value of <em>" + M(sdv) + "</em> counts as your price";
        sub = "It is more than " + PCT + "% of your " + M(price) + "." + (gP ? " Up to " + M(stake) + " of tax depends on it." : "");
        hint.push("<b>Next, get a market value.</b> Without one there is no claim that the stamp duty value is too high.");
      } else if (!claim) {
        verdict = "Your own valuation <em>does not support</em> a dispute";
        sub = "It is " + M(own) + ", not below the stamp duty value of " + M(sdv) + ", which counts as your price.";
      } else if (!clear) {
        verdict = "The Valuation Officer route <em>may be closed</em>";
        sub = "The stamp duty value has already been disputed elsewhere, so " + M(sdv) + " counts unless that dispute lowers it.";
        hint.push("<b>Take advice before you claim.</b> The Act links this route to there being no other dispute about the value.");
      } else {
        verdict = gT ? "A valuation of " + M(own) + " could save <em>" + M(save) + "</em> of tax" : "You can ask for a <em>Valuation Officer</em>";
        sub = "The stamp duty value of " + M(sdv) + " counts as your price for now, because it is more than " + PCT + "% of " + M(price) + ".";
        hint.push("<b>The tax officer decides whether to refer it.</b> The Valuation Officer may not agree with your figure.");
        if (gT && !save) hint.push("<b>No tax is at stake on these figures</b>, so a dispute may not be worth the cost.");
      }
      if (open && own < price) notes.push("Your valuation is below the price you got. The rule only ever raises the price, so the page counts " + M(price) + ".");
      if (open && own > price && own * 100 <= price * PCT) notes.push("Your valuation is within " + PCT + "% of your price. Whether your price would then count is not spelled out in the Act. The page counts the valuation, which gives the higher tax.");
      if (open && useAgr) notes.push("The market value to compare is the one on the date of the sale, even though the stamp duty value used is from the agreement date.");
      if (sd && sd < "2026-04-01") notes.push("The sale was before 1 April 2026, so the 1961 Act applies: section 50C (now section 78).");

      // What each figure from the officer would mean.
      var head = ["If the Valuation Officer says", "Price counted"].concat(g0 ? ["Gain", "Tax", "Tax saved"] : []), trows = [];
      var add = function (label, x, cls) {
        var g = g0 ? gainAt(v, x) : null;
        trows.push({ cls: cls || "", cells: [label, M(x)].concat(g ? [M(g.gain), M(g.tax), M(g0.tax - g.tax)] : []) });
      };
      if (open) {
        add("More than " + M(sdv), sdv);
        if (own > price) add("Halfway, " + M(Math.round((sdv + own) / 2)), at(Math.round((sdv + own) / 2)));
        add("Your valuation, " + M(own), target, "hi");
        if (own > price) add(M(price) + " or less", price);
      }

      var rows = [["Sale price", price], ["Stamp duty value on the " + (useAgr ? "agreement" : "registration") + " date", sdv], [PCT + "% of the price", limit], ["Price counted for now", full]];
      if (g0) rows.push(["Tax on the gain at that value", g0.tax]);
      if (gP) rows.push(["Tax if your price counted", gP.tax]);
      if (deemed) rows.push(["Value claimed too high", !own ? "No valuation yet" : claim ? "Yes, by " + M(sdv - own) : "No"], ["Disputed elsewhere", clear ? "No" : "Yes"]);

      var HOW = { flat: "12.5% without indexation", idx: "20% with indexation", slab: "At your slab rates", none: "No taxable gain" };
      var work = [["Stamp duty value used", useAgr ? "Agreement date: signed earlier, part paid through a bank" : "Registration date", sdv],
        [PCT + "% of the price", M(price) + " × " + PCT + "%", limit], ["Price counted", deemed ? "The stamp duty value is above the margin" : "The stamp duty value is within the margin", full]];
      if (g0) work.push(["Tax at that value", HOW[g0.how] + ", on a gain of " + M(g0.gain), g0.tax]);
      if (gT) work.push(["Tax at your valuation", HOW[gT.how] + ", on a gain of " + M(gT.gain), gT.tax], ["Tax saved", "If the officer agrees with you", save]);

      if (!deemed) todo.push("Keep the registrar’s value for the date used, in case you are asked.");
      else {
        if (!own) todo.push("Get a report from a registered valuer for the date of the sale.");
        if (open) todo.push("Tell the Assessing Officer in writing that the stamp duty value is above the market value, and ask for a reference to a Valuation Officer.");
        if (claim) todo.push("Gather evidence: the valuer’s report, sale prices nearby, and papers on any defect, tenant or legal dispute.");
        if (!useAgr) todo.push("If you signed an agreement earlier, check the stamp duty value on that date and how the first payment was made.");
        todo.push("Speak to a chartered accountant before you file with a price below the stamp duty value.");
      }
      var csv = [["Item", "Value"]].concat(rows);
      if (trows.length) csv = csv.concat([head], trows.map(function (r) { return r.cells; }));
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: trows.length ? { head: head, rows: trows } : null, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { sdv: sdv, agr: useAgr ? 1 : 0, deemed: deemed ? 1 : 0, full: full, open: open ? 1 : 0, target: target, tax: g0 ? g0.tax : -1, stake: stake, save: save },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: csv
      };
    }
  });
})();
