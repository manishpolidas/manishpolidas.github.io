/* Leave encashment calculator: the four limits, the tax-free part and the tax on the rest. */
(function () {
  var T = TB.T, LV = TB.leave, CAP = 2500000;

  TB.tool({
    calc: function (v) {
      var leaving = v.when !== "work", govt = v.sector === "govt";
      var days = v.credit || 0;
      if (!v.avg) return { empty: true, emptySub: "Enter your average monthly salary (basic pay plus DA) for the last 10 months." };
      if (!days && !v.recv) return { empty: true, emptySub: "Enter the days of leave at credit, or the amount you received." };
      if (leaving && !govt && days && !(v.years > 0)) return { empty: true, emptySub: "Enter your years of service. The limit on leave you are entitled to counts 30 days for each year, so it can’t be worked out without it." };
      var recv = v.recv > 0 ? v.recv : days / 30 * v.avg;
      var perYear = Math.min(v.perYear || 30, 30);
      var maxDays = Math.max(0, perYear * (v.years || 0) - (v.availed || 0));
      var allowedDays = Math.min(days, maxDays);
      var lim = {
        cash: recv,
        cap: Math.max(0, CAP - (v.prior || 0)),
        ten: 10 * v.avg,
        due: days ? allowedDays / 30 * v.avg : Infinity
      };
      var exempt = 0, why = "";
      if (leaving) {
        if (govt) { exempt = recv; why = "Government employees pay no tax on leave encashment at retirement or resignation."; }
        else {
          exempt = Math.min(lim.cash, lim.cap, lim.ten, lim.due);
          var names = { cash: "the cash received", cap: "the ₹25 lakh career limit", ten: "10 months’ average salary", due: "the leave you are entitled to" };
          var low = Object.keys(lim).filter(function (k) { return lim[k] === exempt; })[0];
          why = "The lowest of the four limits is " + names[low] + ".";
        }
      } else why = "Leave encashed while you are still working is fully taxed.";
      var taxable = Math.max(0, recv - exempt);
      var tx = LV.extraTax(v, taxable);

      var work = [["Leave encashed", v.recv > 0 ? "The amount you entered" : days + " days ÷ 30 × " + T.money(v.avg), recv]];
      if (leaving && !govt) {
        work.push(["Limit 1: cash received", "", lim.cash],
          ["Limit 2: career limit", "₹25 lakh" + (v.prior ? " less " + T.money(v.prior) + " used earlier" : ""), lim.cap],
          ["Limit 3: 10 months’ average salary", "10 × " + T.money(v.avg), lim.ten],
          ["Limit 4: leave you are entitled to", !days ? "Not applied: you did not enter days of leave at credit. Check your leave record, as the cash value of leave at credit can lower the tax-free part" : allowedDays + " days ÷ 30 × " + T.money(v.avg) +
            " (at most " + perYear + " days × " + (v.years || 0) + " years, less " + (v.availed || 0) + " days used = " + maxDays + " days)", lim.due]);
      }
      work.push(["Tax-free part", leaving ? (govt ? "All of it" : "The lowest of the four limits") : "None while you are working", exempt],
        ["Taxable part", "Added to your salary", taxable],
        ["Extra tax", "Tax with it less tax without it, cess included", tx.tax]);

      var rows = null;
      if (leaving && !govt) rows = [["Cash received", lim.cash], ["Career limit left", lim.cap], ["10 months’ average salary", lim.ten]].concat(days ? [["Leave you are entitled to", lim.due]] : []);
      return {
        verdict: taxable ? "<em>" + T.money(exempt) + "</em> of your " + T.money(recv) + " is tax-free" : "All <em>" + T.money(recv) + "</em> is tax-free",
        sub: (taxable ? T.money(taxable) + " is taxed as salary, costing about " + T.money(tx.tax) + ". " : "You pay no tax on it. ") + why,
        table: rows ? { head: ["The four limits", "Amount"], rows: rows.map(function (r) { return { cls: r[1] === exempt ? "hi" : "", cells: [r[0] + (r[1] === exempt ? " (lowest)" : ""), r[1]] }; }) } : undefined,
        rows: [["Leave encashed", recv], ["Tax-free", exempt], ["Taxable", taxable], ["Extra tax this year", tx.tax], ["You keep", recv - tx.tax]],
        hint: (leaving && !govt && !days ? "<b>Leave at credit not entered.</b> We applied three limits only. Add your days of leave at credit, since the cash value of that leave (at most 30 days a year of service) can lower the tax-free part." : "") + (leaving && !govt && days > maxDays ? "<b>More leave than the law counts.</b> You have " + days + " days at credit, but only " + maxDays + " days count for the tax-free limit (" + perYear + " days a year of service, less leave used)." : ""),
        work: work,
        notes: ["Rules: section 10(10AA) of the old Act, now section 19 of the Income-tax Act, 2025, for " + TB.year() + "."],
        n: { recv: Math.round(recv), exempt: Math.round(exempt), taxable: Math.round(taxable), tax: tx.tax, ten: lim.ten, due: days ? Math.round(lim.due) : null, cap: lim.cap, allowedDays: allowedDays },
        share: "Of my leave encashment of " + T.money(recv) + ", " + T.money(exempt) + " is tax-free."
      };
    }
  });
})();
