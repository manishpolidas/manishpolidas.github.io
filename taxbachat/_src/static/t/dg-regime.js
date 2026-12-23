/* Which regime quiz: eight answers become round rupee figures, TB.tax works out the tax in both regimes, and the
   gap decides Old, New or Close. Nothing here re-implements a slab. */
(function () {
  var T = TB.T, L = TB.tax.L;
  var KEYS = ["band", "age", "rent", "loan", "c80", "health", "nps", "enps"];
  var CLOSE = 10000;                                   // a gap this small or smaller is Close
  var base = function (slug) { return TB.base + slug + "/"; };

  // The old-regime deductions, beyond the standard deduction, at which the old regime costs the same as the new.
  function breakeven(S, age, newTax) {
    var old = function (b) { return TB.tax.compute({ regime: "old", salary: S, age: age, dedOld: b }).total; };
    if (old(0) <= newTax) return 0;
    if (old(S) > newTax) return null;
    var lo = 0, hi = S;
    for (var i = 0; i < 40; i++) { var mid = (lo + hi) / 2; if (old(mid) > newTax) lo = mid; else hi = mid; }
    return Math.ceil(hi / 1000 - 1e-6) * 1000;
  }

  function calc(v) {
    var left = KEYS.filter(function (k) { return v[k] === "" || v[k] == null; });
    if (left.length) return { empty: true, emptySub: "Pick an answer to " + left.length + (left.length === 1 ? " more question" : " more questions") + " to see your verdict." };
    var S = +v.band, age = +v.age, basic = S * 0.5, rentYear = (+v.rent) * 12;
    // HRA is taken as half of basic: tax-free up to the lowest of HRA, rent over 10% of basic, and 50% of basic.
    var hra = rentYear ? Math.max(0, Math.min(basic * 0.5, rentYear - basic * 0.1, basic * 0.5)) : 0;
    var enpsN = +v.enps ? Math.round(basic * L.enpsNew) : 0, enpsO = +v.enps ? Math.round(basic * L.enpsOld) : 0;
    var oldDed = Math.round(hra) + (+v.loan) + (+v.c80) + (+v.health) + (+v.nps) + enpsO;
    var t = TB.tax.both({ salary: S, age: age, dedOld: oldDed, dedNew: enpsN });
    var oT = t.old.total, nT = t.new.total, diff = oT - nT;
    var verdict = nT === 0 ? "new" : diff >= CLOSE ? "new" : diff <= -CLOSE ? "old" : "close";
    var be = breakeven(S, age, nT);
    var m = T.money;
    var why;
    if (verdict === "new" && nT === 0) why = "You would pay no tax in the new regime, because income up to ₹12 lakh is cleared by the rebate. Nothing in the old regime can beat nil, and you keep no receipts.";
    else if (verdict === "new") why = "The new regime costs about " + m(diff) + " a year less. The old regime needs about " + (be == null ? "more than your whole pay" : m(be)) +
      " of deductions beyond the standard deduction to win; your answers add up to about " + m(oldDed) + ".";
    else if (verdict === "old") why = "The old regime costs about " + m(-diff) + " a year less. It starts to win once deductions beyond the standard deduction pass about " + m(be) +
      "; your answers add up to about " + m(oldDed) + ".";
    else why = "The two cost within " + m(CLOSE) + " of each other (about " + m(oT) + " in the old regime and " + m(nT) + " in the new). Your deductions of about " + m(oldDed) +
      " sit close to the " + (be == null ? "break-even" : m(be) + " break-even") + ", and the answers are ranges, so put in exact figures.";
    var head = verdict === "old" ? "Old" : verdict === "new" ? "New" : "Close, check with numbers";
    var card = TB.dg.regimeCard(verdict);
    return {
      verdict: "Your verdict: <em>" + head + "</em>",
      sub: why,
      cmp: [
        { label: "Old regime", value: oT, win: verdict === "old", rows: [["Deductions beyond the standard deduction", oldDed]] },
        { label: "New regime", value: nT, win: verdict === "new", rows: [["Employer NPS", enpsN]] }
      ],
      hint: "<b>An estimate.</b> Each answer stands for a round figure inside its range. For your own figures, use the <a href=\"" + base("regime-breakeven-finder") + "\">regime breakeven finder</a>" +
        (verdict === "close" ? ", which is the next step here." : "."),
      html: TB.dg.cardHtml(),
      n: { oldTax: oT, newTax: nT, diff: diff, oldDed: oldDed, be: be == null ? -1 : be, hra: Math.round(hra), v: verdict === "new" ? 1 : verdict === "old" ? 2 : 3 },
      card: card,
      text: "Which regime? The quiz says: " + head + ". Worked out on TaxBachat, free and private.",
      share: card.text + ". Try it:"
    };
  }

  TB.tool({ calc: calc, init: TB.dg.wire });
})();
