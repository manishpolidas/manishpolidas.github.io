/* Rent TDS for a tenant who is an individual or HUF (section 393(1) item 2(i) of the Income-tax Act, 2025; old 194IB). */
(function () {
  var T = TB.T, M = T.money, P = TB.tdsp;
  var MN = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];
  var LIM = 50000, RATE = 0.02, NOPAN = 0.20;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  TB.tool({
    calc: function (v) {
      var fy = parseInt(TB.year(), 10), start = Math.min(11, Math.max(0, parseInt(v.start, 10) || 0));
      var rows = T.list(v, "per").filter(function (x) { return (+x.pm || 0) > 0 && (+x.pr || 0) > 0; });
      var plan = [], i;
      if (rows.length) rows.forEach(function (x) { for (i = 0; i < Math.round(+x.pm); i++) plan.push(+x.pr); });
      else { var n = Math.round(v.months || 0); for (i = 0; i < n; i++) plan.push(v.rent || 0); }
      if (!plan.length || !plan.some(function (x) { return x > 0; })) return { empty: true, emptySub: "Enter the monthly rent and the months you pay it." };
      var capped = plan.length > 12 - start;
      plan = plan.slice(0, 12 - start);
      var total = plan.reduce(function (s, x) { return s + x; }, 0), months = plan.length, owners = Math.max(1, Math.round(v.owners || 1));
      var maxm = Math.max.apply(null, plan), share = maxm / owners;
      var last = start + months - 1, lastRent = plan[months - 1];
      var calYear = function (m) { return fy + (m >= 9 ? 1 : 0); }, calMon = function (m) { return (m + 3) % 12; };
      var tbl = plan.map(function (r, k) {
        var m = start + k;
        return [MN[m] + " " + calYear(m), r, m === last ? "Deduct here" : ""];
      });
      var base = { n: { rent_total: total, months: months, tds: 0, applies: 0, rate: 0, net: 0, shortfall: 0, cap: 0 } };
      if (v.payer === "biz")
        return Object.assign(base, { verdict: "This tool covers individuals and HUFs only", sub: "A company, firm or person under tax audit follows the business rule: 10% once the rent is above ₹6 lakh a year, with a TAN and quarterly statements. See the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      if (v.res === "nri")
        return Object.assign(base, { verdict: "An NRI landlord is a different rule", sub: "Rent to a non-resident is under the non-resident rules, at higher rates, with a TAN. See the " + a("nri-property-tds-calculator", "NRI property TDS calculator") + " and the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      var applies = share > LIM;
      var why = applies ? "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is above ₹50,000 a month"
        : "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is not above ₹50,000 a month";
      if (!applies)
        return Object.assign(base, {
          verdict: "No TDS on this rent", sub: "Because " + why + (share === LIM ? ". Exactly ₹50,000 is not above the limit as the rate finder states it; check the wording of the current Act." : "."),
          table: { head: ["Month", "Rent", ""], rows: tbl }, notes: ["Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB). Information, not advice."], csv: null,
          n: Object.assign(base.n, { share: share })
        });
      var noPan = v.pan === "n", rate = noPan ? NOPAN : RATE;
      var tds = Math.round(total * rate), tds2 = Math.round(total * RATE);
      var cap = Math.min(tds, lastRent), net = Math.max(0, lastRent - tds), short = Math.max(0, tds - lastRent);
      var due = P.due(calYear(last), calMon(last));
      var work = [["Rent for the year", months + " month" + (months > 1 ? "s" : "") + " in this tax year", total], ["Why TDS applies", why, ""],
        ["Rate", noPan ? "No PAN or inoperative PAN, section 397" : "Section 393(1) item 2(i)", T.pct(rate, 0)], ["TDS", "", tds],
        ["Month of deduction", months + start < 12 ? "The last month of the tenancy" : "March, the last month of the tax year", MN[last]]];
      var r = {
        verdict: "Deduct <em>" + M(tds) + "</em> in " + MN[last],
        sub: "Pay the landlord " + M(net) + " for " + MN[last] + " and deposit " + M(tds) + " by " + P.fmt(due) + ".",
        rows: [["Rent for the year", total], ["TDS at " + T.pct(rate, 0), tds], ["Rent for " + MN[last] + "", lastRent], ["Net rent to pay in " + MN[last], net],
          ["Form 141 due date", P.fmt(due)]],
        work: work, table: { head: ["Month", "Rent", ""], rows: tbl },
        hint: "<b>What to do.</b><ol><li>Ask the landlord for a valid PAN" + (noPan ? " (20% is deducted without it)" : "") + ".</li><li>In " + MN[last] + ", pay " + M(net) + " and keep " + M(tds) + " as TDS.</li>" +
          "<li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal by " + P.fmt(due) + ". No TAN is needed.</li><li>Give the landlord the certificate from the portal.</li></ol>",
        notes: [
          short ? "The TDS is more than " + MN[last] + "’s rent by " + M(short) + ": you would pay that part from your own pocket or deduct earlier. Check the rule." : "",
          noPan ? "Under the old law the no-PAN deduction was limited to the last month’s rent, which would be " + M(cap) + " here. Check the current rule. At 2% it would be " + M(tds2) + "." : "",
          owners > 1 ? "Rent is shared by " + owners + " landlords, " + M(tds / owners) + " of TDS each at an equal split. Whether each share is tested separately is not confirmed: check." : "",
          capped ? "More months than remain before 31 March were entered: only the months to March are counted." : "",
          "Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB), for tax year 2026-27. Late-deduction and late-deposit interest and fee are not worked out here. Information, not advice."].filter(Boolean),
        n: { rent_total: total, months: months, tds: tds, applies: 1, rate: rate, net: net, shortfall: short, cap: cap, tds2: tds2, last: last, due_m: due.getUTCMonth() + 1, due_d: due.getUTCDate(), due_y: due.getUTCFullYear(), share: share },
        text: "Rent TDS: " + M(tds) + " on " + M(total) + " of rent, deduct in " + MN[last] + ", deposit by " + P.fmt(due) + "."
      };
      return P.csv(r);
    }
  });
})();
