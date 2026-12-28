/* RSU tax calculator: each vest is salary worth shares × price × the SBI telegraphic transfer buying rate (TTBR), taxed at
   slab rates by TDS from your employer. Foreign shares sold after more than 24 months are long-term (12.5%); sooner,
   slab rates. A vesting calendar for the next 12 months, and foreign tax credit on US dividends. Tax from TB.tax. */
(function () {
  var T = TB.T, G = TB.gle, M = G.M, pos = G.pos;

  function today() {
    var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }
  var rate = function (r) { return Math.round(r * 1000) / 1000; };
  var FTC_NOTE = "Rule 76(7)(a) of the Income-tax Rules, 2026 (old rule 128) caps the credit at “the tax payable under the Act on such income”. It doesn’t say how to work that out; this takes your average rate of Indian tax on income at slab rates times the dividend, as section 160 does for countries with no treaty and as the foreign tax credit calculator does. That is often less than what the dividend adds to your tax, so some foreign tax may go uncredited. Check with a CA if the amount matters.";

  TB.tool({
    init: function (ctx) {
      document.addEventListener("click", function (e) {
        var b = e.target.closest && e.target.closest("[data-gle-ics]");
        if (b && ctx.last && ctx.last.ics && ctx.last.ics.length) G.ics(ctx.last.ics, "rsu-vesting-reminders.ics");
      });
    },
    calc: function (v) {
      var cur = String(v.cur || "USD").toUpperCase().slice(0, 3), common = pos(v.rate), vests = [];
      var bad = "";
      T.list(v, "vests").forEach(function (r) {
        var sh = pos(r.vs), pr = pos(r.vp);
        if (!sh && !pr && !r.vd) return;
        if (!sh || !pr) { bad = bad || "Vest " + r._i + " needs both the shares and the price on the vest date."; return; }
        var d = G.date(r.vd), rt = pos(r.vr) || common;
        if (!d) { bad = bad || "Vest " + r._i + " needs a date: it decides the tax year."; return; }
        if (!rt) { bad = bad || "Enter the exchange rate (rupees per " + cur + "): either one rate for all vests or one for each vest."; return; }
        var wh = Math.min(sh, pos(r.vw)), perq = sh * pr * rt;
        vests.push({ i: r._i, iso: G.iso(d), d: d, sh: sh, pr: pr, rt: rt, wh: wh, perq: perq, fy: G.fy(G.iso(d)), whVal: wh * pr * rt });
      });
      if (!vests.length) return { empty: true, emptySub: bad || "Add each vest: its date, the shares that vested, the price on that day and the exchange rate. Shares your employer withheld for tax are optional." };
      if (bad) return { empty: true, emptySub: bad };
      vests.sort(function (a, z) { return a.d - z.d; });
      var b = G.base(v), asof = G.date(v.asof) || G.date(today());

      // Tax year by tax year; each vest gets its share by running total.
      var byFy = {}, order = [];
      vests.forEach(function (x) {
        if (!byFy[x.fy]) { byFy[x.fy] = { fy: x.fy, perq: 0, wh: 0, list: [] }; order.push(x.fy); }
        var g = byFy[x.fy], before = G.extra(b, { salary: g.perq }, x.fy);
        g.perq += x.perq; g.wh += x.whVal; g.list.push(x);
        x.tax = G.extra(b, { salary: g.perq }, x.fy) - before;
      });
      order.sort();
      var perqAll = 0, taxAll = 0, whAll = 0;
      order.forEach(function (f) { var g = byFy[f]; g.tax = G.extra(b, { salary: g.perq }, f); perqAll += g.perq; taxAll += g.tax; whAll += g.wh; });
      var mr = G.marginal({ regime: b.regime, age: b.age, salary: b.salary + (byFy["2026-27"] ? byFy["2026-27"].perq : perqAll), other: b.other, ded: b.ded }, "2026-27");

      var work = [], rows = [];
      vests.forEach(function (x) {
        work.push(["Vest on " + G.words(x.iso), x.sh + " shares × " + G.usd(x.pr, cur === "USD" ? "$" : cur + " ") + " × ₹" + rate(x.rt) + " = ", x.perq]);
        rows.push({ cells: [G.words(x.iso), x.sh + (x.wh ? " (" + x.wh + " withheld)" : ""), G.usd(x.pr, cur === "USD" ? "$" : cur + " "), "₹" + rate(x.rt), x.perq, Math.round(x.tax)] });
      });
      order.forEach(function (f) {
        var g = byFy[f];
        work.push(["Tax year " + f + ": perquisites " + M(g.perq), "Your tax with them as salary, less your tax without them" + (G.engineYear(f) !== f ? " (worked at 2026-27 rates)" : ""), g.tax]);
        if (g.wh) work.push(["Value of shares withheld in " + f, g.wh >= g.tax ? "Covers the tax above" : "Less than the tax: the rest is paid through your salary TDS or at filing", g.wh]);
      });

      // Calendar: vests in the next 12 months from the as-of date.
      var end = G.addMonths(asof, 12), cal = [], ics = [];
      vests.forEach(function (x) {
        if (x.d >= asof && x.d <= end) {
          cal.push({ cells: [G.words(x.iso), x.sh + " shares", x.perq, Math.round(x.tax), x.wh ? x.whVal : 0] });
          ics.push({ iso: x.iso, slug: "rsu-tax-calculator", name: "RSU vest: " + x.sh + " shares, tax about " + M(x.tax),
            line: "Expected perquisite " + M(x.perq) + " and tax about " + M(x.tax) + ". Check the price and exchange rate on the day. " + TB.site + "/rsu-tax-calculator/" });
        }
      });
      var calTotal = 0; cal.forEach(function (c) { calTotal += c.cells[3]; });

      // Sale
      var ss = pos(v.ss), sp = pos(v.sp), saleTax = 0, gain = 0, lt = null, saleWork = [], hintSale = "", ltOn = "";
      if (ss && sp) {
        var sd = G.date(v.sdt), sr = pos(v.sr), vi = Math.round(pos(v.srow)) || 1, lot = vests.filter(function (x) { return x.i === vi; })[0];
        if (!lot) return { empty: true, emptySub: "The sale refers to vest " + vi + ", but there is no complete vest in that row. Enter the row number of a vest you filled in above." };
        if (!sd || !sr) return { empty: true, emptySub: "To tax the sale, enter its date and the exchange rate for the sale." };
        if (sd < lot.d) return { empty: true, emptySub: "The sale date is before the vest date of the lot you are selling." };
        if (ss > lot.sh) return { empty: true, emptySub: "You are selling more shares (" + ss + ") than the " + lot.sh + " in vest " + lot.i + ". Sell from one vest at a time." };
        var sell = ss * sp * sr - pos(v.scost), cost = ss * lot.perq / lot.sh;
        gain = sell - cost; lt = G.longTerm(lot.d, sd, 24);
        ltOn = G.words(G.iso(G.ltFrom(lot.d, 24)));
        var fyS = G.fy(G.iso(sd)), add = gain > 0 ? (lt ? { ltcg112: gain } : { other: gain }) : {};
        saleTax = gain > 0 ? G.extra(b, add, fyS) : 0;
        saleWork = [["Sale value", ss + " shares × " + sp + " × ₹" + rate(sr) + (pos(v.scost) ? " less " + M(pos(v.scost)) + " costs" : ""), sell],
          ["Cost: the perquisite taxed at the vest", ss + " of the " + lot.sh + " shares in vest " + lot.i, -cost],
          [gain >= 0 ? "Capital gain" : "Capital loss", lt ? "Long-term: held more than 24 months" : "Short-term: held 24 months or less", gain],
          ["Tax on the gain", lt ? "12.5% with no indexation" : "Your slab rate", saleTax]];
        if (gain > 0 && !lt) {
          var tl = G.extra(b, { ltcg112: gain }, fyS);
          hintSale = "<b>Waiting pays.</b> From " + ltOn + " this gain would be long-term and the tax " + M(tl) + " instead of " + M(saleTax) + ".";
        }
      }

      // Dividends and foreign tax credit
      var dv = pos(v.dv), dr = pos(v.dr) || common, dt = pos(v.dt), ftc = 0, divInr = 0, ftTax = 0, indTax = 0, fc = null;
      if (dv) {
        // Dividends are taken as this tax year's (2026-27), on top of the year's perquisites from vests.
        var bD = Object.assign({}, b, { salary: b.salary + (byFy["2026-27"] ? byFy["2026-27"].perq : 0) });
        divInr = dv * dr; ftTax = dt * dr; indTax = G.extra(bD, { div: divInr });
        fc = G.ftcDiv(bD, {}, divInr, ftTax); ftc = fc.credit;
        saleWork.push(["Dividends in rupees", dv + " × ₹" + rate(dr), divInr]);
        saleWork.push(["Indian tax on the dividends", "What they add to your tax at slab rates; the surcharge is capped at 15%", indTax]);
        saleWork.push(["Foreign tax credit", "The lower of the foreign tax " + M(ftTax) + " and the Indian tax on that income at your average rate, " +
          (fc.avg * 100).toFixed(2) + "% × " + M(divInr) + " = " + M(fc.india), -ftc]);
      }
      var tot = taxAll + saleTax + (dv ? indTax - ftc : 0);
      var verdict = "Tax on your RSUs at vesting: <em>" + M(taxAll) + "</em>";
      var by = order.length > 1 ? "across " + order.length + " tax years" : "for tax year " + order[0];
      var notes = ["The perquisite is the value of all the shares that vested, including shares withheld to pay tax. Your employer deducts TDS on it as salary.",
        "Use the exchange rate the rules require. For the perquisite it is the State Bank of India’s TTBR on the last day of the month before the vest; for the sale, that rate on the last day of the month before the month of sale (rule 206 of the Income-tax Rules, 2026, old rule 115). Check the notified text, and your employer’s Form 130, before filing.",
        "Tax years other than 2023-24 to 2026-27 are worked at 2026-27 rates. Your other income is taken to be the same every year."];
      if (dv) notes.push(FTC_NOTE);
      if (!cal.length) notes.push("No vests fall in the 12 months from " + G.words(G.iso(asof)) + ". Add your future vests, with the price you expect, to see the calendar.");
      return {
        verdict: verdict,
        sub: "Perquisites of " + M(perqAll) + " " + by + ", taxed at your slab rates. Your top slab is about " + (mr * 100).toFixed(1).replace(/\.0$/, "") + "% including cess." +
          (whAll ? " The shares withheld were worth " + M(whAll) + "." : "") + ((ss && sp) || dv ? " With the sale and dividends you entered, the total tax is " + M(tot) + "." : ""),
        table: { head: ["Vest date", "Shares", "Price", "Rate", "Perquisite", "Tax"], rows: rows, foot: ["Total", "", "", "", perqAll, Math.round(taxAll)] },
        html: (cal.length ? '<h3 class="gle-h">Vesting calendar: the next 12 months</h3>' + T.table({ head: ["Vest date", "Shares", "Perquisite", "Expected tax", "Withheld"], rows: cal,
          foot: ["Expected tax in 12 months", "", "", Math.round(calTotal), ""] }) +
          '<p class="gle-cal"><button class="btn ghost" type="button" data-gle-ics>Add the vests to my calendar</button><small>A calendar file with a reminder a week and a day before each vest. It is made in this browser.</small></p>' : ""),
        hint: hintSale,
        rows: [["Perquisites", perqAll], ["Tax on perquisites", taxAll], ss && sp ? ["Capital gain", gain] : null, ss && sp ? ["Tax on the sale", saleTax] : null,
          dv ? ["Foreign tax credit on dividends", -ftc] : null, ["Total tax", tot]],
        work: work.concat(saleWork), notes: notes, ics: ics,
        n: { perq: perqAll, tax: taxAll, mr: Math.round(mr * 1000) / 1000, gain: gain, saleTax: saleTax, lt: lt ? 1 : 0, ftc: ftc, divInr: divInr, divTax: indTax, divIndia: fc ? fc.india : 0,
          cal: cal.length, calTax: Math.round(calTotal), wh: whAll, vests: vests.length, tax2627: byFy["2026-27"] ? byFy["2026-27"].tax : 0 },
        share: "My RSU tax: " + M(taxAll) + " on " + M(perqAll) + " of perquisites.",
        csv: [["Vest date", "Shares", "Price", "Rate", "Perquisite", "Tax"]].concat(rows.map(function (x) { return x.cells; }))
      };
    }
  });
})();
