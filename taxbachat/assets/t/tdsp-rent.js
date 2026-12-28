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
      // round-95 F26: mout is the move-out date (last month of tenancy, section 393(1) Table Sl. 2 Note 1). It sets the last month;
      // blank leaves every older link as it was. Months left blank: to the move-out month, or March.
      var mo = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v.mout || ""), end = 11, moved = false;
      if (mo) {
        var idx = (+mo[1] - fy) * 12 + (+mo[2] - 4);
        if (idx < start && (v.rent > 0 || rows.length)) return { verdict: "Check the move-out date", sub: idx < 0 ? "This page covers rent from 1 April " + fy + " to 31 March " + (fy + 1) + "." : "It is before your first month of rent, " + MN[start] + ".",
          notes: ["Information, not advice."], n: { rent_total: 0, months: 0, tds: 0, applies: 0, rate: 0, net: 0, shortfall: 0, cap: 0 } };
        if (idx <= 11) { end = idx; moved = true; }
      }
      var given = String(v.months == null ? "" : v.months) !== "" && (!v._given || v._given.months), grew = 0;
      if (!rows.length && (moved || !given)) for (i = start; i <= end; i++) plan.push(v.rent || 0);
      else if (!rows.length) { var n = Math.min(MAXM, Math.round(v.months || 0)); for (i = 0; i < n; i++) plan.push(v.rent || 0); }
      if (!plan.length || !plan.some(function (x) { return x > 0; })) return { empty: true, emptySub: "Enter the rent you pay each month." };
      if (moved && rows.length) {
        plan = plan.slice(0, end - start + 1);
        while (plan.length < end - start + 1) { plan.push(plan[plan.length - 1]); grew++; }
      }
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
        return Object.assign(base, { verdict: "This tool covers individuals and HUFs only", sub: "A company, firm or person under tax audit follows the business rule: 10% once the rent crosses the limit (₹50,000 for a month or part of a month; the TDS rate finder checks only the yearly total of ₹6 lakh, so check each month’s rent too), with a TAN and quarterly statements. See the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      if (v.res === "nri")
        return Object.assign(base, { verdict: "An NRI landlord is a different rule", sub: "Rent to a non-resident is under the non-resident rules, at higher rates, with a TAN. See the " + a("rent-to-nri-landlord-tds-calculator", "rent to NRI landlord TDS calculator") + " and the " + a("tds-rate-finder", "TDS rate finder") + ".", notes: ["Information, not advice."] });
      var applies = h.applies;
      var why = applies ? "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is above ₹50,000 a month"
        : "the rent" + (owners > 1 ? " share of each landlord (" + M(share) + " a month)" : " (" + M(maxm) + " a month)") + " is not above ₹50,000 a month";
      if (!applies)
        return Object.assign(base, {
          verdict: "No TDS on this rent", sub: "Because " + why + (share === LIM ? ". Exactly ₹50,000 is not above the limit." : "."),
          table: { head: ["Month", "Rent", ""], rows: tbl }, notes: ["Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB). Information, not advice."], csv: null,
          n: Object.assign(base.n, { share: share })
        });
      var noPan = v.pan === "n", rate = h.rate;
      var tds = h.tds, tds2 = h.tds2;
      var cap = Math.min(tds, lastRent), net = Math.max(0, lastRent - tds), short = Math.max(0, tds - lastRent);
      var due = P.due(calYear(last), calMon(last));
      // No PAN and 20% of the year's rent is more than the last month's rent: section 397(2)(e) limits the deduction to that rent.
      var capQ = h.capQ;
      var work = [["Rent for the year", months + " month" + (months > 1 ? "s" : "") + " in this tax year", total], ["Why TDS applies", why, ""],
        ["Rate", noPan ? "No PAN or inoperative PAN, section 397" : "Section 393(1) item 2(i)", T.pct(rate, 0)], [capQ ? "20% of the rent" : "TDS", "", h.full], capQ ? ["TDS, limited to the last month’s rent", "Section 397(2)(e)", tds] : null,
        ["Month of deduction", months + start < 12 ? "The last month of the tenancy" : "March, the last month of the tax year", MN[last]]].filter(Boolean);
      // round-95 F26: Form 132 is due 15 days after the Form 141 due date (rule 215(1), Table Sl. 3); a message the tenant can send.
      var cert = new Date(+due + 15 * 86400000), late = TB.todayIST && due.toISOString().slice(0, 10) < TB.todayIST();
      var mon = MN[last] + " " + calYear(last), first = MN[start] + " " + calYear(start);
      var msg = "Hello,\n\n" + (owners > 1 ? "Each owner’s share of the rent" : "The rent") + (Math.min.apply(null, plan) / owners > LIM ? " is above " + M(LIM) + " a month" : " went above " + M(LIM) + " in at least one month") + ", so the tax law asks me to deduct TDS once, from the " + mon + " rent.\n\n" +
        "Rent for " + (months > 1 ? first + " to " + mon : mon) + ": " + M(total) + "\nTDS: " + M(tds) + (noPan ? "" : " (" + T.pct(rate, 0) + ")") + (owners > 1 ? ", or " + M(tds / owners) + " for each owner if shared equally" : "") +
        "\nRent I will pay you for " + MN[last] + ": " + M(net) + "\n\n" +
        (noPan ? "This is the higher deduction for a missing or inoperative PAN. With a valid PAN it would be " + M(tds2) + ". Please send me your PAN before then.\n\n" : "Please send me your PAN and your name as printed on the PAN card.\n\n") +
        "The tax is paid in your name, by " + P.fmt(due) + ". I will send you the certificate, Form 132. You can count the TDS in your own tax return.\n\nThank you,\n[Your name]";
      var letter = '<details class="opt2"><summary>Message to your landlord <small>Copy and send</small></summary><textarea id="rt-msg" class="rt-m" readonly aria-label="Message to your landlord">' + TB.esc(msg) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="rt-msg">Copy</button></p></details>';
      var r = {
        verdict: "Deduct <em>" + M(tds) + "</em> in " + MN[last],
        sub: capQ ? "20% of the rent is " + M(h.full) + ", but with no PAN the deduction cannot be more than the last month’s rent. Keep all of the " + MN[last] + " rent and deposit it by " + P.fmt(due) + "."
          : "Pay the landlord " + M(net) + " for " + MN[last] + " and deposit " + M(tds) + " by " + P.fmt(due) + ".",
        rows: [["Rent for the year", total], [capQ ? "20% of the rent" : "TDS at " + T.pct(rate, 0), h.full], capQ ? ["TDS, limited to " + MN[last] + "’s rent", tds] : null, ["Rent for " + MN[last] + "", lastRent], ["Net rent to pay in " + MN[last], net],
          ["Form 141 due date", P.fmt(due)]],
        work: work, table: { head: ["Month", "Rent", ""], rows: tbl },
        hint: (late ? "<p><b>" + P.fmt(due) + " has passed.</b> If you have not paid it, pay it now and see the " + a("tds-late-interest-fee-calculator", "interest and fee for being late") + ".</p>" : "") + "<b>What to do.</b><ol><li>Ask the landlord for a valid PAN" + (noPan ? " (20% is deducted without it)" : "") + ".</li>" + (capQ ? "<li>In " + MN[last] + ", keep the whole rent of " + M(tds) + " as TDS.</li>" : "<li>In " + MN[last] + ", pay " + M(net) + " and keep " + M(tds) + " as TDS. Do it when you pay that month’s rent, not after.</li>") +
          "<li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal by " + P.fmt(due) + ". No TAN is needed.</li><li>Give the landlord the certificate, Form 132, by " + P.fmt(cert) + ".</li></ol>",
        html: letter,
        notes: [
          grew ? "Your rent-changes rows stop before the move-out month: the last rent is used for " + grew + " more month" + (grew > 1 ? "s" : "") + "." : "",
          moved && !rows.length && given ? "The move-out date sets the last month; the months typed below are not used." : "",
          moved ? "If you pay less than a full month’s rent in " + MN[last] + ", add it as its own row under rent changes." : "",
          short ? "The TDS is more than " + MN[last] + "’s rent by " + M(short) + ": you would pay that part from your own pocket or deduct earlier. Check the rule." : "",
          capQ ? "With a valid PAN it would be 2%: " + M(tds2) + "." : noPan ? "The 20% figure is not more than " + MN[last] + "’s rent, so the limit at the last month’s rent does not change it. With a valid PAN it would be 2%: " + M(tds2) + "." : "",
          !h.yearApplies ? h.notes[0] : "",
          owners > 1 ? "Rent is shared by " + owners + " landlords, " + M(tds / owners) + " of TDS each at an equal split. Whether each share is tested separately is not confirmed: check." : "",
          capped ? "More months than remain before 31 March were entered: only the months to March are counted." : "",
          "Section 393(1) item 2(i) of the Income-tax Act, 2025 (old 194IB), for tax year 2026-27. Late-deduction and late-deposit interest and fee are not worked out here. Information, not advice."].filter(Boolean),
        n: { rent_total: total, months: months, tds: tds, applies: 1, rate: rate, net: net, shortfall: short, cap: cap, tds2: tds2, last: last, due_m: due.getUTCMonth() + 1, due_d: due.getUTCDate(), due_y: due.getUTCFullYear(), share: share, capq: capQ ? 1 : 0 },
        text: capQ ? "Rent TDS without PAN: 20% is " + M(h.full) + ", limited to the last month’s rent, " + M(tds) + ". Deposit by " + P.fmt(due) + "." : "Rent TDS: " + M(tds) + " on " + M(total) + " of rent, deduct in " + MN[last] + ", deposit by " + P.fmt(due) + "."
      };
      return P.csv(r);
    }
  });
})();
