/* Rent TDS for a tenant who is an individual or HUF (section 393(1) item 2(i) of the Income-tax Act, 2025; old 194IB). */
(function () {
  var T = TB.T, M = T.money, P = TB.tdsp;
  var MN = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];
  var LIM = P.RENT.LIM;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  TB.tool({
    calc: function (v) {
      var fy = parseInt(TB.year(), 10), start = Math.min(11, Math.max(0, parseInt(v.start, 10) || 0));
      var rows = T.list(v, "per").filter(function (x) { return (+x.pm || 0) > 0 && (+x.pr || 0) > 0; });
      // The plan is one tax year, at most 12 months: stop at 13 entries (one past the year, so the "more months than
      // remain" note still shows) before any loop, so a huge months figure can't build a huge array or freeze the page.
      var plan = [], i, MAXM = 13;
      if (rows.length) rows.forEach(function (x) { for (i = 0; i < Math.min(MAXM, Math.round(+x.pm)) && plan.length < MAXM; i++) plan.push(+x.pr); });
      else { var n = Math.min(MAXM, Math.round(v.months || 0)); for (i = 0; i < n; i++) plan.push(v.rent || 0); }
      if (!plan.length || !plan.some(function (x) { return x > 0; })) return { empty: true, emptySub: "Enter the monthly rent and the months you pay it." };
      var capped = plan.length > 12 - start;
      plan = plan.slice(0, 12 - start);
      var total = plan.reduce(function (s, x) { return s + x; }, 0), months = plan.length, owners = Math.max(1, Math.round(v.owners || 1));
      // The test, the amount and the no-PAN cap come from TB.tdsp.rentInd (shared with the TDS rate finder).
      var h = P.rentInd(plan, v.pan === "n", owners);
      var maxm = h.maxm, share = h.share;
      var last = start + months - 1, lastRent = h.lastRent;
      var calYear = function (m) { return fy + (m >= 9 ? 1 : 0); }, calMon = function (m) { return (m + 3) % 12; };
      var tbl = plan.map(function (r, k) {
        var m = start + k;
        return [MN[m] + " " + calYear(m), r, m === last ? "Deduct here" : ""];
      });
      var base = { n: { rent_total: total, months: months, tds: 0, applies: 0, rate: 0, net: 0, shortfall: 0, cap: 0 } };
      if (v.payer === "biz")
        return Object.assign(base, { verdict: "This tool covers individuals and HUFs only", sub: "A company, firm or person under tax audit follows the business rule: 10% once the rent crosses the limit (the official wording is ₹50,000 for a month or part of a month; the TDS rate finder checks the yearly total of ₹6 lakh, so check before relying on it), with a TAN and quarterly statements. See the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      if (v.res === "nri")
        return Object.assign(base, { verdict: "An NRI landlord is a different rule", sub: "Rent to a non-resident is under the non-resident rules, at higher rates, with a TAN. See the " + a("nri-property-tds-calculator", "NRI property TDS calculator") + " and the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      var applies = h.applies;
      var why = applies ? "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is above ₹50,000 a month"
        : "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is not above ₹50,000 a month";
      if (!applies)
        return Object.assign(base, {
          verdict: "No TDS on this rent", sub: "Because " + why + (share === LIM ? ". Exactly ₹50,000 is not above the limit as the rate finder states it; check the wording of the current Act." : "."),
          table: { head: ["Month", "Rent", ""], rows: tbl }, notes: ["Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB). Information, not advice."], csv: null,
          n: Object.assign(base.n, { share: share })
        });
      var noPan = v.pan === "n", rate = h.rate;
      var tds = h.tds, tds2 = h.tds2;
      var cap = Math.min(tds, lastRent), net = Math.max(0, lastRent - tds), short = Math.max(0, tds - lastRent);
      var due = P.due(calYear(last), calMon(last));
      // No PAN and 20% of the year's rent is more than the last month's rent: the old 194-IB capped the deduction at that
      // month's rent. Whether the 2025 Act carries the cap over is not confirmed, so both figures are shown, not one.
      var capQ = h.capQ;
      var work = [["Rent for the year", months + " month" + (months > 1 ? "s" : "") + " in this tax year", total], ["Why TDS applies", why, ""],
        ["Rate", noPan ? "No PAN or inoperative PAN, section 397" : "Section 393(1) item 2(i)", T.pct(rate, 0)], ["TDS", "", tds],
        ["Month of deduction", months + start < 12 ? "The last month of the tenancy" : "March, the last month of the tax year", MN[last]]];
      var r = {
        verdict: capQ ? "Deduct <em>" + M(lastRent) + " to " + M(tds) + "</em> in " + MN[last] : "Deduct <em>" + M(tds) + "</em> in " + MN[last],
        sub: capQ ? "20% of the rent: " + M(tds) + ". Under the old law (194-IB) this was capped at the last month’s rent, " + M(lastRent) +
          "; the 2025 Act’s wording on the cap is not confirmed here, so check before you deduct. Deposit the TDS by " + P.fmt(due) + "."
          : "Pay the landlord " + M(net) + " for " + MN[last] + " and deposit " + M(tds) + " by " + P.fmt(due) + ".",
        rows: [["Rent for the year", total], ["TDS at " + T.pct(rate, 0), tds], capQ ? ["Old-law cap: " + MN[last] + "’s rent (not confirmed for the 2025 Act)", lastRent] : null, ["Rent for " + MN[last] + "", lastRent], ["Net rent to pay in " + MN[last], net],
          ["Form 141 due date", P.fmt(due)]],
        work: work, table: { head: ["Month", "Rent", ""], rows: tbl },
        hint: "<b>What to do.</b><ol><li>Ask the landlord for a valid PAN" + (noPan ? " (20% is deducted without it)" : "") + ".</li>" + (capQ ? "<li>Check whether the cap at the last month’s rent still applies: it decides whether you keep " + M(lastRent) + " or " + M(tds) + " as TDS in " + MN[last] + ".</li>" : "<li>In " + MN[last] + ", pay " + M(net) + " and keep " + M(tds) + " as TDS.</li>") +
          "<li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal by " + P.fmt(due) + ". No TAN is needed.</li><li>Give the landlord the certificate from the portal.</li></ol>",
        notes: [
          short ? (capQ ? "If the cap does not apply, the" : "The") + " TDS is more than " + MN[last] + "’s rent by " + M(short) + ": you would pay that part from your own pocket or deduct earlier. Check the rule." : "",
          capQ ? "With a valid PAN it would be 2%: " + M(tds2) + "." : noPan ? "The 20% figure is not more than " + MN[last] + "’s rent, so the old cap at the last month’s rent would not change it. With a valid PAN it would be 2%: " + M(tds2) + "." : "",
          !h.yearApplies ? h.notes[0] : "",
          owners > 1 ? "Rent is shared by " + owners + " landlords, " + M(tds / owners) + " of TDS each at an equal split. Whether each share is tested separately is not confirmed: check." : "",
          capped ? "More months than remain before 31 March were entered: only the months to March are counted." : "",
          "Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB), for tax year 2026-27. Late-deduction and late-deposit interest and fee are not worked out here. Information, not advice."].filter(Boolean),
        n: { rent_total: total, months: months, tds: tds, applies: 1, rate: rate, net: net, shortfall: short, cap: cap, tds2: tds2, last: last, due_m: due.getUTCMonth() + 1, due_d: due.getUTCDate(), due_y: due.getUTCFullYear(), share: share, capq: capQ ? 1 : 0 },
        text: capQ ? "Rent TDS without PAN: 20% is " + M(tds) + "; under the old law capped at the last month’s rent, " + M(lastRent) + " (not confirmed for the 2025 Act). Deposit by " + P.fmt(due) + "." : "Rent TDS: " + M(tds) + " on " + M(total) + " of rent, deduct in " + MN[last] + ", deposit by " + P.fmt(due) + "."
      };
      return P.csv(r);
    }
  });
})();
