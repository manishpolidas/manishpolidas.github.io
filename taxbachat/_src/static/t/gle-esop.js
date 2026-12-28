/* ESOP tax calculator: at exercise the value over the exercise price is salary, taxed at slab rates; an eligible startup
   employee can defer paying it. At sale the gain over the exercise-date value is a capital gain: listed Indian shares
   long-term after 12 months, unlisted and foreign-listed after 24. Tax comes from TB.tax.compute via TB.gle. */
(function () {
  var T = TB.T, G = TB.gle, M = G.M, pos = G.pos;

  // ---- BEGIN round-96 F22: one timeline for options, RSUs, foreign shares and Schedule FA. No sums here: x holds what calc found.
  function line(stage, x) {
    var here = { grant: 0, rsu: 1, held: 3, sold: 4 }[stage], rsu = stage === "rsu", fo = rsu || x.fo;
    var L = [["Given to you", "No tax."],
      ["Vested (yours to take)", rsu ? "Taxed as salary that day, on the full value of the shares." : "Options: no tax yet."],
      rsu ? null : ["You use the option", x.ex || "Taxed as salary: the share’s value that day, less what you pay."],
      ["You keep the shares", "No tax just for keeping them; dividends are taxed." + (x.lt || "") + (fo ? (rsu ? " Shares of a foreign company" : " Foreign shares") +
        " go in Schedule FA of your return for every calendar year you held them, if you are ordinarily resident in India." : "")],
      ["You sell", x.sale || "Only the rise since " + (rsu ? "vesting" : "you used the option") + " is taxed, as a capital gain."]];
    return '<h3 class="gle-h">Your shares, step by step</h3><ol class="gle-tl">' + L.map(function (s, i) {
      return s ? "<li><b>" + s[0] + (i === here && !(rsu && i === 1) ? " (you are here)" : "") + ".</b> " + s[1] + "</li>" : "";
    }).join("") + "</ol>";
  }
  function go(a) {
    return '<div class="nx"><p><b>Next steps</b></p><ul>' + a.map(function (x) { return '<li><a href="../' + x[0] + '/">' + x[1] + "</a></li>"; }).join("") + "</ul></div>";
  }
  // ---- END round-96 F22

  TB.tool({
    render: function (r, v) {   // round-96 F22
      G.only(v.stage, { sold: ["sp"] });
      document.getElementById("ge-fo").hidden = v.list !== "fo";
    },
    // ---- BEGIN round-71 K7: calendar file for the deferred startup ESOP tax date (section 289(3), old 156(2))
    init: function (ctx) {
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-gle-ics]");
        if (b && ctx.last && ctx.last.ics && ctx.last.ics.length) G.ics(ctx.last.ics, "esop-deferred-tax-due.ics");
      });
    },
    // ---- END round-71 K7
    calc: function (v) {
      var n = pos(v.shares), ex = pos(v.exp), fmv = pos(v.fmv);
      // ---- BEGIN round-96 F22: answers that need no figures
      var stage = v.stage || "held";
      if (stage === "rsu") return { verdict: "RSUs are taxed as salary on the day they <em>vest</em>", sub: "Nothing is due before that. When you sell, only the rise after vesting is taxed. The RSU tax calculator works out both.",
        html: line("rsu", {}), n: { stage: 1 }, share: "RSUs are taxed as salary on the day they vest.",
        next: go([["rsu-tax-calculator", "Work out the tax on your RSUs"], ["foreign-shares-tax-calculator", "Tax when you sell foreign shares"], ["schedule-fa-helper", "List foreign shares in Schedule FA"]]) };
      if (stage === "grant" && (!n || !fmv)) return { verdict: "<em>No tax yet</em> on your options", sub: "Being given options is not taxed, and nor is vesting. Tax starts when you use them to get shares. Fill in the boxes to see that tax.",
        html: line("grant", { fo: v.list === "fo" }), n: { stage: 0 }, share: "No tax yet on my stock options." };
      // ---- END round-96 F22
      if (!n || !fmv) return { empty: true, emptySub: "Enter how many options you exercised and the fair market value of a share on the day you exercised." };
      var exd = G.date(v.exd), perq = Math.max(0, (fmv - ex) * n);
      var b = G.base(v), fyEx = exd ? G.fy(G.iso(exd)) : "2026-27";
      var kind = v.list === "un" || v.list === "fo" ? v.list : "in";
      var months = kind === "in" ? 12 : 24;
      var kindName = { "in": "listed on an Indian exchange", un: "unlisted", fo: "listed abroad" }[kind];

      // Step 1: exercise
      var t0 = G.tax(b, {}, fyEx).total, tEx = G.tax(b, { salary: perq }, fyEx).total - t0;
      var mr = perq ? G.marginal({ regime: b.regime, age: b.age, salary: b.salary + perq, other: b.other, ded: b.ded }, fyEx) : 0;
      var cost = fmv * n; // cost of the shares for capital gains is the exercise-date value
      var work = [["Fair market value less exercise price", M(fmv) + " − " + M(ex) + " = " + M(fmv - ex) + " a share × " + n + " shares", perq]];
      work.push(["Tax on it at slab rates", "Your tax with the perquisite as salary, less your tax without it", tEx]);

      // Deferral
      var defer = !!v.startup, dueIso = "", dueWhy = "", dueTxt = "";
      if (defer && perq) {
        var mm = 60, c = []; // 48 months from the end of the assessment year = 60 months from the end of the tax year
        if (exd) {
          var yEnd = +G.fy(G.iso(exd)).slice(0, 4) + 1;
          c.push([G.addMonths(new Date(Date.UTC(yEnd, 2, 31)), mm), mm + " months after the end of the tax year of exercise"]);
        }
        var sd0 = G.date(v.sd), lv = G.date(v.leave);
        if (sd0 && pos(v.sp)) c.push([sd0, "the date you sell the shares"]);
        if (lv) c.push([lv, "the day you leave the company"]);
        if (c.length) {
          c.sort(function (a, z) { return a[0] - z[0]; });
          var due = G.addDays(c[0][0], 14);
          dueIso = G.iso(due); dueWhy = c[0][1];
          dueTxt = "Tax is due within 14 days of the earliest trigger: " + c[0][1] + " (" + G.words(G.iso(c[0][0])) + "), so by about " + G.words(dueIso) + ".";
        }
      }

      // Step 2: sale
      var sp = pos(v.sp), sd = G.date(v.sd), sold = pos(v.sold) || n;
      var res = { n: { perq: perq, taxEx: tEx, gain: 0, taxSale: 0, taxTotal: tEx, lt: 0, cost: cost, sold: sold } };
      var gain = 0, taxSale = 0, saleLines = [], lt = null, hintSale = "", rows2 = [], ltDate = "";
      if (sp) {
        if (sold > n) return { empty: true, emptySub: "You are selling more shares (" + sold + ") than you exercised (" + n + "). Check the number sold." };
        if (!exd || !sd) return { empty: true, emptySub: "To tax the sale, enter both the exercise date and the sale date. They decide whether the gain is short-term or long-term." };
        if (sd < exd) return { empty: true, emptySub: "The sale date is before the exercise date. Check both dates." };
        var sell = sp * sold - pos(v.scost), basis = fmv * sold;
        gain = sell - basis;
        lt = G.longTerm(exd, sd, months);
        ltDate = G.words(G.iso(G.ltFrom(exd, months)));
        var fySale = G.fy(G.iso(sd)), add = {};
        if (gain > 0) {
          if (lt) add = kind === "in" ? { ltcg112a: gain } : { ltcg112: gain };
          else add = kind === "in" ? { stcg111a: gain } : { other: gain };
        }
        taxSale = gain > 0 ? G.extra(b, add, fySale) : 0;
        saleLines.push(["Sale value", M(sp) + " × " + sold + " shares" + (pos(v.scost) ? " less " + M(pos(v.scost)) + " costs" : ""), sell]);
        saleLines.push(["Cost: the value taxed at exercise", M(fmv) + " × " + sold + " shares", -basis]);
        saleLines.push([gain >= 0 ? "Capital gain" : "Capital loss", (lt ? "Long-term" : "Short-term") + ": long-term needs more than " + months + " months for shares " + kindName, gain]);
        if (gain > 0) saleLines.push(["Tax on the gain", lt ? (kind === "in" ? "12.5% on the part above ₹1.25 lakh a year" : "12.5%, no indexation") :
          (kind === "in" ? "20%" : "Your slab rate"), taxSale]);
        else saleLines.push(["No tax on a loss", "A capital loss is set off against other capital gains and carried forward eight years if you file on time", 0]);
        if (!lt && gain > 0) {
          var addLt = kind === "in" ? { ltcg112a: gain } : { ltcg112: gain }, tl = G.extra(b, addLt, fySale);
          if (tl < taxSale) hintSale = "<b>Waiting pays.</b> Sold on or after " + ltDate + " at the same price, the gain would be long-term and the tax " + M(tl) + ", not " + M(taxSale) + ": " + M(taxSale - tl) + " less.";
        }
        res.n.gain = gain; res.n.taxSale = taxSale; res.n.lt = lt ? 1 : 0;
      }
      var total = tEx + taxSale;
      res.n.taxTotal = total;
      var dm = exd && !sp ? G.words(G.iso(G.ltFrom(exd, months))) : "";

      var cmp = [{ label: "At exercise" + (defer ? " (can wait)" : ""), value: M(tEx), rows: [["Perquisite", perq], ["Marginal rate", (mr * 100).toFixed(1).replace(/\.0$/, "") + "%"]] }];
      if (sp) cmp.push({ label: "At sale", value: M(taxSale), rows: [["Gain", gain], ["Holding", lt ? "Long-term" : "Short-term"]] });
      var verdict = "Tax on your ESOPs: <em>" + M(total) + "</em>";
      var sub = perq ? (defer ? "The " + M(tEx) + " on the " + M(perq) + " perquisite can wait" + (dueIso ? " until about " + G.words(dueIso) : " until a trigger") + "; your employer deducts nothing at exercise. " :
        "Your employer deducts about " + M(tEx) + " as TDS on the " + M(perq) + " perquisite when you exercise. ") : "No perquisite: the shares were worth no more than you paid. ";
      if (sp) sub += "The sale adds " + M(taxSale) + (lt ? " (long-term)." : " (short-term).");
      // ---- BEGIN round-96 F22
      if (stage === "grant") sub = "Nothing is due until you use the options. This is the tax if you use them at this value. " + sub;
      if (stage === "sold" && !sp) sub += " Enter the sale price and both dates to add the tax on the sale.";
      var steps = line(stage === "held" && sp ? "sold" : stage, { fo: kind === "fo",
        ex: perq ? "Taxed as salary: about " + M(tEx) + (defer ? ", which can wait" + (dueIso ? " until about " + G.words(dueIso) : "") : "") + "." : "No tax: the shares were worth no more than you paid.",
        lt: exd ? " From " + G.words(G.iso(G.ltFrom(exd, months))) + " a gain is long-term." : "",
        sale: sp ? (gain > 0 ? "A gain of " + M(gain) + ", taxed at about " + M(taxSale) + "." : "No gain, so no tax on the sale.") : "" });
      // ---- END round-96 F22
      var notes = ["The perquisite is salary in the year you exercise, even if you keep the shares. Use the fair market value your employer reports on the exercise date: for shares listed in India, the average of the day’s opening and closing prices; for others, a merchant banker’s valuation.",
        "The sale year is taken to have the same other income as you entered. A gain and a perquisite in the same year would be taxed together, which can cost more.",
        "Exercise price and fees you paid are not extra deductions: the perquisite is already the value less what you paid."];
      notes.push("The tax year is taken from the exercise date you enter, not from the year picker in the header.");
      if (dueTxt) notes.unshift(dueTxt);
      if (!/^(2023-24|2024-25|2025-26|2026-27)$/.test(fyEx)) notes.push("Tax years other than 2023-24 to 2026-27 are worked at 2026-27 rates. Check the rates for " + fyEx + ", and your other income is taken to be the same every year.");
      if (defer) notes.push("Deferral applies only if your employer is an eligible startup holding the Inter-Ministerial Board certificate. The period is 60 months from the end of the tax year of exercise (section 289(3) of the 2025 Act); ask payroll for your exact date.");
      if (dm) notes.push("Shares " + kindName + " become long-term after " + months + " months: a sale on or after " + dm + " is taxed at the lower long-term rate.");
      // ---- BEGIN round-71 K7: offer the due date as a calendar file
      var ics = dueIso && tEx ? [{ iso: dueIso, slug: "esop-tax-calculator", name: "Pay the deferred ESOP tax of about " + M(tEx),
        line: "Deferred tax on the ESOP perquisite from an eligible startup: due within 14 days of " + dueWhy + " (section 289(3) of the Income-tax Act, 2025). Check the exact amount and date with your employer." }] : [];
      var calHtml = ics.length ? '<p class="gle-cal"><button class="btn ghost" type="button" data-gle-ics>Add the due date to my calendar</button><small>A calendar file for ' + G.words(dueIso) +
        ', with a reminder a week and a day before. It is made in this browser.</small></p>' : "";
      // ---- END round-71 K7
      return {
        verdict: verdict, sub: sub, cmp: cmp, hint: hintSale, html: calHtml + steps, ics: ics,
        rows: [["Perquisite at exercise", perq], ["Tax at exercise", tEx], sp ? ["Capital gain at sale", gain] : null, sp ? ["Tax at sale", taxSale] : null, ["Total tax", total]],
        work: work.concat(saleLines, [["Total tax across both steps", "", total]]),
        notes: notes, n: Object.assign(res.n, { mr: Math.round(mr * 1000) / 1000, deferred: defer && perq ? 1 : 0, due: dueIso ? +dueIso.replace(/-/g, "") : 0 }),
        share: "My ESOP tax: " + M(tEx) + " at exercise" + (sp ? " and " + M(taxSale) + " at sale." : "."),
        csv: [["Step", "Amount"], ["Perquisite", perq], ["Tax at exercise", tEx], ["Capital gain", gain], ["Tax at sale", taxSale], ["Total", total]]
      };
    }
  });
})();
