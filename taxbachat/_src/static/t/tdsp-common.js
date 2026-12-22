/* Shared by the two TDS-payer calculators: Form 141 due date (30 days from the end of the month of deduction) and CSV. */
(function () {
  var MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var P = (TB.tdsp = {});
  P.fmt = function (d) { return d.getUTCDate() + " " + MN[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  // y, m (0-11): the month the TDS is deducted -> 30 days after that month ends
  P.due = function (y, m) { return new Date(Date.UTC(y, m + 1, 0) + 30 * 86400000); };
  // Rent paid by an individual or HUF not under audit (section 393(1) item 2(i), old 194-IB), shared by the rent TDS calculator
  // and the TDS rate finder so both give the same figures. plan: the rent for each month of the tax year, in order; owners:
  // landlords sharing it (each share tested). The limit is worded as ₹50,000 for a month or part of a month (VERIFY row 38):
  // TDS is worked out on that reading, and yearTds is what a yearly ₹6 lakh test would give. With no PAN, 20% may be capped
  // at the last month's rent as under the old 194-IB (VERIFY row 37): capQ says both figures (lastRent to tds) are shown.
  P.RENT = { LIM: 50000, YLIM: 600000, RATE: 0.02, NOPAN: 0.20 };
  P.rentInd = function (plan, noPan, owners) {
    var R = P.RENT, M = TB.T.money;
    owners = Math.max(1, Math.round(owners || 1));
    var total = 0, maxm = 0, i;
    for (i = 0; i < plan.length; i++) { total += plan[i]; if (plan[i] > maxm) maxm = plan[i]; }
    var lastRent = plan.length ? plan[plan.length - 1] : 0, share = maxm / owners;
    var applies = share > R.LIM, yearApplies = total / owners > R.YLIM, rate = noPan ? R.NOPAN : R.RATE;
    var tds = applies ? Math.round(total * rate) : 0, tds2 = applies ? Math.round(total * R.RATE) : 0;
    var capQ = applies && noPan && tds > lastRent;
    var o = { total: total, maxm: maxm, share: share, lastRent: lastRent, applies: applies, yearApplies: yearApplies, rate: rate,
      tds: tds, tds2: tds2, low: capQ ? Math.round(lastRent) : tds, capQ: capQ, yearTds: yearApplies ? tds : 0, notes: [] };
    if (applies && !yearApplies)
      o.notes.push("The rent is above ₹50,000 in a month, but the year’s total" + (owners > 1 ? " for each landlord" : "") + " (" + M(total / owners) +
        ") is not above ₹6 lakh. The limit is worded as ₹50,000 for a month or part of a month, so TDS is shown; if it is read as ₹6 lakh for the year, " +
        "there would be no TDS. Which reading applies is not confirmed: check before you deduct.");
    if (capQ)
      o.notes.push("No PAN: 20% of the rent is " + M(tds) + ". Under the old law (194-IB) this was capped at the last month’s rent, " + M(lastRent) +
        "; the 2025 Act’s wording on the cap is not confirmed here, so check before you deduct.");
    return o;
  };
  P.csv = function (r) {
    var T = TB.T;
    if (r && r.table) {
      var out = [r.table.head.map(function (h) { return T.strip(String(h)); })];
      r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); });
      r.csv = out;
    }
    return r;
  };
})();
