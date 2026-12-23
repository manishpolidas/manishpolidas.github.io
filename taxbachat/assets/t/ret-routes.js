/* 2025-26 return routes: which of belated, revised, updated return or condonation is open on a date. The dates, fees
   and hedged notes come from the page's data (config.DEADLINES and data/basics.py, through the build). */
(function () {
  var R = TB.ret;
  var calc = function (v) {
    var d = TB.T.data() || {}, now = R.pd(v.when) || R.today(), B = R.pd(d.belated), RV = R.pd(d.revised);
    var filed = v.filed === "yes", fix = v.fix === "yes", days = Math.round((B - now) / 864e5);
    var bW = R.words(B), rW = R.words(RV), r = {}, key;
    var left = days > 1 ? days + " days left" : days === 1 ? "1 day left" : "today is the last day";
    var upd = "An updated return (ITR-U) for 2025-26 is open until " + d.updEnd + ". It must add tax: it can’t lower your tax, raise a refund or add a loss, and there is one per year. On top of the tax and interest it costs additional tax: " + d.pct + " The percentages are taken from the Act’s text; check them on the portal before you pay. See the " + R.link("updated-return-calculator", "updated return calculator") + ".";
    var cond = "Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved. See " + R.link("itr-filing-guide/#after-condonation", "filing after condonation") + " in the return filing guide.";
    if (!filed) {
      if (now <= B) {
        key = "belated";
        r.verdict = "A belated return is still open: <em>" + left + "</em>";
        r.sub = "File your 2025-26 return by " + bW + ", with a late fee of " + d.fee + ", plus 1% a month interest on unpaid tax. See the " + R.link("late-filing-fee-calculator", "late filing fee calculator") + " and the " + R.link("belated-return-2025-26", "belated return page") + ".";
        r.hint = "After " + bW + " the belated window closes, and only an updated return or filing after condonation is left.";
      } else {
        key = "closed";
        r.verdict = "The belated window closed on " + bW + ": <em>updated return or condonation</em>";
        r.sub = upd;
        r.hint = cond;
      }
    } else if (fix) {
      if (now <= RV) {
        key = "revise";
        r.verdict = "Revise your return: <em>open until " + rW + "</em>";
        r.sub = "A revised return replaces the one you filed: income, deductions, TDS credits or details. See the " + R.link("revised-return-checker", "revised return checker") + ".";
        if (now > B) r.hint = d.revFee;
      } else {
        key = "update";
        r.verdict = "Revision closed on " + rW + ": <em>updated return</em>";
        r.sub = upd;
        r.hint = "An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.";
      }
    } else {
      key = "none";
      r.verdict = "Nothing to file: <em>your return stands</em>";
      r.sub = now <= RV ? "If you find a mistake, a revised return is open until " + rW + ". See the " + R.link("revised-return-checker", "revised return checker") + "."
        : "Revision closed on " + rW + ". If you find income you left out, an updated return is open until " + d.updEnd + ".";
    }
    var st = function (open, when) { return open ? "Open until " + when : "Closed since " + when; };
    r.table = { head: ["Route", "On this date"], rows: [
      { cls: key === "belated" ? "hi" : "", cells: ["Belated return (not filed)", st(now <= B, bW)] },
      { cls: key === "revise" ? "hi" : "", cells: ["Revised return (filed)", st(now <= RV, rW)] },
      { cls: key === "closed" || key === "update" ? "hi" : "", cells: ["Updated return", now > B ? "Open until " + d.updEnd + (filed && now <= RV ? " (after a filed return, possibly only from the day after " + rW + ": check the portal)" : "") : "From the day after " + bW] }] };
    r.notes = ["Checked as on " + R.words(now) + ". E-verify any return within 30 days, or it counts as not filed. Information, not advice: for a year under assessment, ask a chartered accountant."];
    r.n = { route: key, daysLeft: !filed && now <= B ? days : -1, fee: r.hint === d.revFee ? 1 : 0 };
    r.share = "My 2025-26 return options: " + TB.T.strip(r.verdict);
    return r;
  };
  TB.tool({ calc: calc });
})();
