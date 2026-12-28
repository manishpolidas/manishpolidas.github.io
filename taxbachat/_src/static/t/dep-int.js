/* Interest income tax and TDS planner: TDS bank by bank, 80TTA/80TTB, and tax on the interest through TB.tax. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L;
  var ELIG_TTB = { sav: 1, fd: 1, rd: 1, po: 1 };
  var NAME = { sav: "Savings", fd: "Fixed deposit", rd: "Recurring deposit", po: "Post office deposit", oth: "Other" };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // TDS as the TDS rate finder rounds it: to the paisa, then to the rupee.
  function tdsOf(base, rate) { return Math.round(Math.round(base * rate * 100) / 100); }

  TB.tool({
    calc: function (v) {
      var senior = v.age === "s60" || v.age === "s80", old = v.regime === "old", noPan = v.pan === "n";
      var rows = [], banks = [], idx = {}, total = 0, sav = 0, ttb = 0, other = 0;
      if (v.res === "nr")
        return { empty: true, emptySub: "NRO and NRE accounts are not covered here. See the NRE and NRO calculator." };
      // round-105 H27: one total for the tax, used only when no bank row has an amount. It is one fixed deposit to the sums below; its TDS is not shown.
      var list = T.list(v, "b"), one = v.tot > 0 && !list.some(function (r) { return r.am > 0; });
      if (one) list = [{ _i: 1, nm: "", ty: "fd", am: v.tot }];
      list.forEach(function (r) {
        var amt = r.am || 0;
        if (amt <= 0) return;
        var ty = NAME[r.ty] ? r.ty : "sav", nm = (r.nm || "").trim();
        var key = nm ? "n:" + nm.toLowerCase() : "r:" + r._i;
        total += amt;
        if (ty === "sav") sav += amt;
        if (ELIG_TTB[ty]) ttb += amt;
        if (ty === "oth") { other += amt; return; }
        var b = idx[key];
        if (!b) { b = idx[key] = { name: nm || "Account " + (banks.length + 1), amt: 0, cnt: 0, types: {} }; banks.push(b); }
        b.amt += amt; b.types[ty] = 1;
        // settled-tds: no TDS on deposits other than time deposits with a banking company (393(4) Table Sl. 7(c)(iii), Gazette page 413)
        if (ty !== "sav") b.cnt += amt;
      });
      if (total <= 0) return { empty: true, emptySub: "Add the interest you earn to see the TDS and the tax.", n: { total: 0, tds: 0, banks: 0, deduction: 0, taxable: 0 } };

      var limit = senior ? 100000 : 50000, rate = noPan ? 0.20 : 0.10, tds = 0, nTds = 0, altTds = 0;
      banks.forEach(function (b) {
        b.tds = b.cnt > limit ? tdsOf(b.cnt, rate) : 0;
        altTds += b.amt > limit ? tdsOf(b.amt, rate) : 0; // if savings interest did count: a large co-operative bank, perhaps the post office
        tds += b.tds; if (b.tds) nTds++;
      });

      var ded = 0, dname = "";
      if (old) {
        if (senior) { ded = Math.min(L.ttb, ttb); dname = "80TTB"; }
        else { ded = Math.min(L.tta, sav); dname = "80TTA"; }
      }
      var taxable = total - ded;
      var yr = TB.year(), inc = v.inc || 0, d0 = old ? (v.ded || 0) : 0;
      var base = { regime: v.regime, age: v.age === "s80" ? 80 : senior ? 65 : 30, year: yr, other: inc, std: 0 };
      var without = TB.tax.compute(Object.assign({}, base, { dedOld: d0, dedNew: 0 }));
      var withI = TB.tax.compute(Object.assign({}, base, { other: inc + total, dedOld: d0 + ded, dedNew: 0 }));
      var extra = Math.max(0, withI.total - without.total), bal = extra - tds;
      var eff = taxable > 0 ? extra / taxable : 0;

      if (one) return oneTotal();
      var verdict = tds > 0 ? "TDS expected: <em>" + M(tds) + "</em>" : "No TDS expected from any bank";
      var sub = (bal > 0 ? "Extra tax on the interest " + M(extra) + ", so about <b>" + M(bal) + "</b> still to pay as advance or self-assessment tax."
        : tds > extra && tds > 0 ? "TDS is " + M(tds - extra) + " more than the tax on the interest, so that much can be claimed back in your return."
        : extra > 0 ? "Extra tax on the interest is " + M(extra) + ", covered by the TDS."
        : "The interest adds no tax at your income, so nothing is due on it.");
      if (v.tot > 0 && v.tot !== total) sub += " <b>The bank rows add up to " + M(total) + " and are used here, not the one total of " + M(v.tot) + ".</b>";

      var tbl = { head: ["Bank or post office", "Interest", "Counted for TDS", "Limit", "TDS expected"],
        rows: banks.map(function (b) {
          return { cls: b.tds ? "hi" : "", cells: [TB.esc(b.name), b.amt, b.cnt, limit, b.tds ? b.tds : "None"] };
        }), foot: ["Total", total - other, total - other - sav, "", tds] };
      var notes = [];
      if (other > 0) notes.push("Other interest of " + M(other) + " is counted as income, but its TDS rules differ from a bank's, so no TDS is worked out for it. Use the " + a("tds-rate-finder", "TDS rate finder") + ".");
      if (!old && total > 0) notes.push("The new regime has no 80TTA or 80TTB deduction, so all the interest is taxed.");
      if (old && !senior && sav < total) notes.push("Fixed and recurring deposit interest does not count for 80TTA; only the " + M(sav) + " from savings accounts does.");
      if (sav > 0) notes.push("Savings account interest is taxed, but it is left out of the TDS: a banking company deducts none on it (section 393(4) of the Income-tax Act, 2025)." +
        (altTds > tds ? " If the savings account is with a co-operative bank whose turnover last year was above ₹50 crore, it does count, and the TDS here could be " + M(altTds) + ". For a post office savings account the Act is not clear, so ask the post office." : ""));
      if (tds > 0) notes.push("If your tax for the year will be nil, a Form 121 (the old 15G and 15H) to each bank may stop this TDS. Check with the " + a("form-15g-15h-checker", "Form 121 checker") +
        (withI.total === 0 ? ". Your estimated tax with this interest is nil, so it is worth checking." : "."));
      notes.push("The interest shows in your AIS. Match it with your passbooks: " + a("ais-matcher", "AIS matcher") + ". Banks decide the TDS from their own records, so it may differ from this estimate.");

      var rowsOut = [["Interest, all accounts", total]];
      if (ded) rowsOut.push([dname + " deduction (old regime)", -ded]);
      rowsOut.push(["Taxable interest", taxable], ["Tax on the interest, with cess", extra], ["TDS expected", tds],
        [bal >= 0 ? "Still to pay" : "Refund from TDS", Math.abs(bal)]);

      return {
        verdict: verdict, sub: sub, table: tbl, rows: rowsOut,
        work: [["Interest", "All accounts added", total],
          ["Deduction", old ? dname + ": " + (senior ? "up to " + M(L.ttb) + " of savings, fixed, recurring and post office deposit interest" : "up to " + M(L.tta) + " of savings interest") : "None in the new regime", -ded],
          ["Taxable interest", "Interest less deduction", taxable],
          ["Tax without the interest", "Your other income, " + yr, without.total],
          ["Tax with the interest", "Other income plus the taxable interest", withI.total],
          ["Extra tax", "The difference", extra],
          ["TDS expected", (noPan ? "20% (no PAN)" : "10%") + " where fixed, recurring and time deposit interest at a bank is above " + M(limit), tds],
          [bal >= 0 ? "Still to pay" : "Refund", "Extra tax less TDS", Math.abs(bal)]],
        notes: notes,
        hint: "Information, not advice. Check each figure against your bank's TDS certificate and your AIS.",
        n: { total: total, tds: tds, banks: banks.length, nTds: nTds, deduction: ded, taxable: taxable, extra: extra, balance: bal, taxWith: withI.total, taxWithout: without.total, eff: eff },
        text: "Interest " + M(total) + "; TDS expected " + M(tds) + "; " + (ded ? dname + " " + M(ded) + "; " : "") + "taxable interest " + M(taxable) + "; extra tax " + M(extra) + ".",
        csv: [["Bank or post office", "Types", "Interest", "Counted for TDS", "TDS limit", "TDS expected"]].concat(banks.map(function (b) {
          return [b.name, Object.keys(b.types).map(function (k) { return NAME[k]; }).join(" + "), b.amt, b.cnt, limit, b.tds];
        })).concat([["Total", "", total - other, total - other - sav, "", tds], [], ["Deduction", dname, ded], ["Taxable interest", "", taxable], ["Extra tax", "", extra],
          ["Balance after TDS", bal >= 0 ? "to pay" : "refund", Math.abs(bal)]])
      };

      // round-105 H27: the answer for one total. No TDS figure anywhere, as the limit is for each bank.
      function oneTotal() {
        var ns = ["TDS is not worked out from one total, because the limit of " + M(limit) + " a year is for each bank. Fill in the bank-by-bank rows to check it."];
        if (!old) ns.push("The new regime has no 80TTA or 80TTB deduction, so all the interest is taxed.");
        else if (senior) ns.push("80TTB counts interest from banks, co-operative banks and the post office. If part of the total is from a company deposit, a bond or a loan, use the rows.");
        else ns.push("The total is treated as fixed deposit interest, which gets no 80TTA. If some of it is from a savings account, up to " + M(L.tta) + " of that can come off in the old regime: use the rows.");
        ns.push("The interest shows in your AIS. Match it with your passbooks: " + a("ais-matcher", "AIS matcher") + ".");
        return {
          verdict: extra > 0 ? "Tax on your interest: <em>" + M(extra) + "</em>" : "No extra tax on your interest",
          sub: (extra > 0 ? "Any TDS already cut comes off this." : "The interest adds no tax at your income. If a bank cut TDS on it, you can claim that back in your return.") +
            " <b>TDS is not shown</b>: the limit is for each bank, so it needs the bank-by-bank rows.",
          rows: [["Interest, all accounts", total], ded ? [dname + " deduction (old regime)", -ded] : null, ["Taxable interest", taxable], ["Tax on the interest, with cess", extra], ["TDS", "Not worked out"]],
          work: [["Interest", "Your one total", total],
            ["Deduction", old ? dname + ": " + (senior ? "up to " + M(L.ttb) + " of savings, fixed, recurring and post office deposit interest" : "none on fixed deposit interest") : "None in the new regime", -ded],
            ["Taxable interest", "Interest less deduction", taxable],
            ["Tax without the interest", "Your other income, " + yr, without.total],
            ["Tax with the interest", "Other income plus the taxable interest", withI.total],
            ["Extra tax", "The difference", extra]],
          notes: ns,
          hint: "Information, not advice. Check the interest against your bank's certificate and your AIS.",
          n: { one: 1, total: total, deduction: ded, taxable: taxable, extra: extra, taxWith: withI.total, taxWithout: without.total, eff: eff },
          text: "Interest " + M(total) + "; " + (ded ? dname + " " + M(ded) + "; " : "") + "taxable interest " + M(taxable) + "; extra tax " + M(extra) + "; TDS not worked out.",
          csv: [["Item", "Amount"], ["Interest", total], ["Deduction", ded], ["Taxable interest", taxable], ["Extra tax", extra], ["TDS", "not worked out"]]
        };
      }
    }
  });
})();
