/* Bond and debenture tax calculator (tools/bond_debenture.py). Section 2(101)(b) of the Income-tax Act, 2025: a listed
   security or zero-coupon bond is long-term after 12 months; section 76: a market-linked debenture, and an unlisted bond
   or debenture sold, redeemed or matured from 23 July 2024, is always short-term; section 197: long-term at the
   TB.tax.SPECIAL rate, no indexation. The year's interest is added at slab rates; TDS on it from the page data (the TDS
   rate finder's row for interest on securities). Tax from TB.tax.compute without, with the gain, then with the
   interest, in each regime. */
(function () {
  var T = TB.T, M = T.money;
  var R = (T.data() || {}).r || {};
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1900 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  // The same day n months on (the last day of the month if it has no such day).
  function addMonths(iso, n) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7) - 1 + n, d = +iso.slice(8, 10);
    y += Math.floor(m / 12); m = ((m % 12) + 12) % 12;
    return y + "-" + p2(m + 1) + "-" + p2(Math.min(d, new Date(Date.UTC(y, m + 1, 0)).getUTCDate()));
  }
  var startY = function (iso) { var m = iso.split("-"); return +m[1] >= 4 ? +m[0] : +m[0] - 1; };
  var tyOf = function (iso) { var s = startY(iso); return s + "-" + String(s + 1).slice(2); };
  var pct = function (r) { return Math.round(r * 1000) / 10 + "%"; };
  var ALWAYS = { unlisted: 1, zcbu: 1, mld: 1 }, ZCB = { zcb: 1, zcbu: 1 };

  TB.tool({
    calc: function (v) {
      if (!(R.listed > 0)) return { empty: true, emptySub: "The rules did not load. Reload the page.", n: { gain: 0 } };
      var k = { listed: 1, unlisted: 1, mld: 1, zcb: 1, zcbu: 1 }[v.kind] ? v.kind : "listed";
      var cost = v.cost || 0, got = v.proceeds || 0, sell = v.scost || 0, intr = v.intr || 0;
      if (cost < 0 || got < 0 || sell < 0 || intr < 0) return { empty: true, emptySub: "The amount can’t be below zero.", n: { gain: 0 } };
      if (!valid(v.bdate) || !valid(v.sdate) || !cost || !got) return { empty: true, emptySub: "Enter both dates, what you paid and what you got.", n: { gain: 0 } };
      if (v.sdate < v.bdate) return { empty: true, emptySub: "The sale date is before the purchase date. Check both dates.", n: { gain: 0 } };
      if (v.sdate < R.cut) return { empty: true, emptySub: "This calculator is for sales from " + fmt(R.cut) + ", when the current rules began.", n: { gain: 0 } };
      var last = TB.tax.YEARS.slice().sort().pop(), ty = tyOf(v.sdate);
      if (ty > last) return { empty: true, emptySub: "This calculator covers sales up to the end of tax year " + last + ".", n: { gain: 0 } };

      var gain = got - cost - sell;
      var lt = !ALWAYS[k] && v.sdate > addMonths(v.bdate, R.listed);
      var ltr = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0].rate;
      var why = k === "mld" ? "A market-linked debenture’s gain is always short-term (section 76)."
        : ALWAYS[k] ? "An unlisted bond or debenture sold or redeemed from " + fmt(R.cut) + " is always short-term (section 76)."
        : lt ? "Held more than " + R.listed + " months, so long-term (section 2(101))."
        : "Held " + R.listed + " months or less, so short-term (section 2(101)).";

      // Tax for the year without the bond, with the gain, then with the interest as well, in each regime.
      var base = { year: ty, age: v.age || 0, salary: v.salary || 0, other: v.other || 0, dedOld: v.oded || 0, dedNew: 0 };
      var g = Math.max(0, gain), X = {};
      ["new", "old"].forEach(function (rg) {
        var b = Object.assign({}, base, { regime: rg });
        var w = lt ? Object.assign({}, b, { ltcg112: g }) : Object.assign({}, b, { other: base.other + g });
        var wi = Object.assign({}, w, { other: w.other + intr });
        var t0 = TB.tax.compute(b).total, t1 = TB.tax.compute(w).total, t2 = TB.tax.compute(wi).total;
        X[rg] = { gain: t1 - t0, intr: t2 - t1, total: t2 - t0 };
      });
      var tds = intr > R.thr ? Math.round(intr * R.tds) : 0;

      var notes = [];
      if (gain > 0) notes.push(lt ? "A long-term gain on a bond or debenture gets no indexation; it is taxed at " + pct(ltr) + " (section 197)."
        : "A short-term gain is added to your income and taxed at your slab rates.");
      if (gain < 0) notes.push("A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains. What is left is carried forward for up to " + R.carry + " tax years (sections 108 and 111).");
      if (ZCB[k]) notes.push("A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).");
      if (k === "zcbu") notes.push("This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.");
      if (intr) notes.push("TDS on interest from one payer is " + pct(R.tds) + " once it is above " + M(R.thr) + " in the year (section 393(1)), " + pct(R.np) + " without a PAN. It is part of your tax, not extra: claim it in your return.");
      if (ty < "2026-27") notes.push("For a tax year before 2026-27, the same rules were in the Income-tax Act, 1961.");

      var label = (lt ? "Long-term " : "Short-term ") + (gain < 0 ? "loss" : "gain");
      var verdict = gain === 0 ? "No gain and no loss" : label + ": <em>" + M(Math.abs(gain)) + "</em>";
      var rows = [["Tax year", ty], [gain < 0 ? "Loss" : "Gain", gain], ["Tax on the gain, new regime", X["new"].gain], ["Tax on the gain, old regime", X.old.gain]];
      if (intr) rows.push(["Interest", intr], ["Tax on the interest, new regime", X["new"].intr], ["Tax on the interest, old regime", X.old.intr], ["TDS on the interest", tds]);
      return {
        verdict: verdict, sub: why, rows: rows,
        table: { head: ["Extra tax", "New regime", "Old regime"],
          rows: [{ cells: ["On the gain", X["new"].gain, X.old.gain] }, { cells: ["On the interest", X["new"].intr, X.old.intr] },
            { cls: "hi", cells: ["Total", X["new"].total, X.old.total] }] },
        notes: notes,
        n: { gain: gain, lt: lt ? 1 : 0, newGain: X["new"].gain, oldGain: X.old.gain, newInt: X["new"].intr, oldInt: X.old.intr,
          newTotal: X["new"].total, oldTotal: X.old.total, tds: tds }
      };
    }
  });
})();
