/* Hook of marriage-path (tools/marriage_path.py): splits money gifts into tax-free and taxed (section 92(2)(m) and (3) of the
   2025 Act, limit TB.tax.L.giftFree), and asks the marriage expense planner (t/plx-wed.js) what to save each month. */
(function () {
  var M = TB.T.money;
  (TB.path = TB.path || {})["marriage-path"] = function (v, U, D, today) {
    var d = U.num(v.wed) - U.num(today), ahead = d > 0, pos = function (x) { return Math.max(0, Math.round(+x || 0)); };
    if (d > 1830) return { empty: true, emptySub: "Check the date: it is more than five years away." };
    if (today >= U.addMonths(v.wed, 24)) return { empty: true, emptySub: "Check the date: this list is for a wedding in the last two years, or one to come." };
    var L = TB.tax.L.giftFree, gw = pos(v.gw), go = pos(v.go), cost = pos(v.cost), taxed = go > L ? go : 0, free = gw + go - taxed;
    var years = ahead ? Math.round(d / 365.25 * 100) / 100 : 0;
    var plan = ahead && cost ? TB.calc["marriage-expense-planner"]({ other: cost, years: years, save: 0, _given: { other: true, years: true } }).n : null;
    var y = U.taxYear(v.wed), r = taxed ? U.returnBy(y, false, today) : null;
    var o = {
      vals: { ahead: ahead, years: ahead ? String(years) : "", ret: !!r, retIso: r ? r.iso : "", ty: U.tyWords(y), taxed: M(taxed),
        retNote: r && r.late ? " The usual date has passed; this is the last date for a late return." : "" },
      n: { free: free, taxed: taxed, monthly: plan ? plan.monthly : 0, lump: plan ? plan.lump : 0, future: plan ? plan.future : 0, ret: r ? r.iso : "" }
    };
    var rows = [], notes = [];
    if (gw || go) {
      o.verdict = taxed ? "<em>" + M(taxed) + "</em> of your gifts is taxed" + (free ? ", " + M(free) + " is tax-free" : "") : "All <em>" + M(free) + "</em> of your gifts is tax-free";
      o.sub = taxed ? "Money from people who are not relatives, away from the wedding, passed " + M(L) + " in the year. So all of it is added to your income."
        : go ? "Gifts at the wedding and from relatives are tax-free. The other " + M(go) + " is not over " + M(L) + " for the year." : "Gifts at your own wedding, and from relatives at any time, are not taxed. Keep a list of who gave what.";
      rows.push(["Tax-free gifts", free], ["Gifts added to your income", taxed]);
      notes.push("This counts money only, given to you, with the other gifts all in one tax year. Your partner’s gifts are checked on their own.");
      if (y < +TB.tax.YEAR.slice(0, 4)) notes.push("Your wedding was in " + U.tyWords(y) + ", a year under the 1961 Act. This test was then in its section 56(2)(x) (now section 92 of the 2025 Act).");
      if (taxed && !r) notes.push("Show the taxed gifts in your return for " + U.tyWords(y) + ". We do not have an open return date for that year here.");
    }
    if (plan) {
      if (!rows.length) {
        o.verdict = plan.monthly ? "Save about <em>" + M(plan.monthly) + "</em> a month for the wedding" : "Keep about <em>" + M(plan.lump) + "</em> ready for the wedding";
        o.sub = "Then take the steps below one at a time. Add your gifts to see which are tax-free.";
      }
      rows.push(["Likely cost by the wedding", plan.future], plan.monthly ? ["To save each month, if you start now", plan.monthly] : ["To keep ready now", plan.lump]);
    }
    if (rows.length) o.rows = rows;
    o.notes = notes;
    return o;
  };
})();
