/* Safe harbour for IT services to a group company abroad (tools/safe_harbour_it.py). Rules 86 to 93 of the Income-tax Rules, 2026: operating profit
   is at least 15.5% of operating expense. Shortfall = cost x 1.155 - revenue. Tax on it: TB.tax.ENTITY, surcharge with marginal relief, and cess, as the
   tax with the shortfall less the tax without it. */
(function () {
  var T = TB.T, M = T.money, SLUG = "safe-harbour-it-services-checker";

  // As tds-disallow.js entTax: rates and surcharge lines from TB.tax.ENTITY.
  function entTax(x, e) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; e.sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * e.rate * (1 + surAt(x));
    e.sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * e.rate * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }
  // Two decimals, cut and not rounded, so 15.499% never reads as 15.5%.
  function pct2(x) { var y = Math.floor(x * 10000 + 1e-7) / 100; return (y < 0 ? "−" : "") + String(Math.abs(y)) + "%"; }

  function calc(v) {
    var D = T.data(), g = v._given || {}, no = function (s) { return { empty: true, emptySub: s }; };
    if (!v.svc) return no("Choose the work you do for the group.");
    if (!v.cl) return no("Choose whether the client is a related business outside India.");
    var stop = v.svc === "oth" ? "It covers software, back-office, knowledge work and contract research for software only."
      : v.cl === "no" ? "It covers only work for a related business that is not resident in India."
      : v.low === "yes" ? "It leaves out clients in a notified country, or one with top income tax below 15%."
      : v.risk === "no" ? "It is only for work done at the client’s direction, cost and risk, where the client owns the results." : "";
    if (stop) return {
      verdict: "This safe harbour does <em>not fit</em>", sub: stop, rows: [], notes: v.cl === "no" ? [] : ["The transfer pricing rules can still apply. You would support your price with a comparison study instead."],
      next: '<p><b>What to do</b></p><ul class="sh-l"><li>' + (v.cl === "no" ? "Check whether you are linked in another way the law lists." : "Ask a chartered accountant about a comparison study or an advance pricing agreement.") + "</li></ul>",
      n: { state: "no" }, text: "This safe harbour does not fit. " + stop
    };
    if (!g.rev) return no("Enter the revenue from the client.");
    if (!g.cost) return no("Enter the cost of doing the work.");
    var rev0 = Math.round(v.rev || 0), cost0 = Math.round(v.cost || 0), xc = Math.max(0, Math.round(v.xc || 0)), xr = Math.max(0, Math.round(v.xr || 0));
    if (rev0 < 0 || cost0 < 0) return no("Enter amounts of zero or more.");
    var rev = rev0 - xr, cost = cost0 - xc;
    if (cost <= 0) return no("Enter a cost above the items you leave out.");
    if (rev < 0) return no("Enter revenue no smaller than the income you leave out.");
    var need = Math.ceil(cost * (1000 + D.margin10) / 1000 - 1e-6), short = Math.max(0, need - rev), profit = rev - cost, m = profit / cost, line = D.margin10 / 10 + "%";
    var E = TB.tax.ENTITY, e = { firm: E.firm, cobig: { rate: E.company.rateBig, sur: E.company.sur }, co200: E.company200 }[v.ent] || E.company;
    var ti = g.ti ? Math.max(0, Math.round(v.ti || 0)) : profit, tax = short ? entTax(ti + short, e) - entTax(ti, e) : 0;
    var unsure = [];
    if (v.cl === "un") unsure.push("whether the client is a related business outside India");
    if (v.low !== "no") unsure.push("the client’s country");
    if (v.risk !== "yes") unsure.push("who directs the work and bears the risk");

    var rows = [["Profit from this work", profit], ["Your margin on cost", pct2(m)], ["Margin needed", line], ["Revenue needed", need]];
    if (short) rows.push(["Shortfall to add to income", short], ["Extra tax on it", tax]);
    else rows.push(["Room above the line", rev - need]);
    var notes = [];
    if (unsure.length) notes.push("Still to settle: " + unsure.join("; ") + ". The safe harbour fits only if every condition is met.");
    if (short && !g.ti) notes.push("The extra tax assumes this work is your only income. Enter your total taxable income for the right surcharge.");
    if (short >= D.sec) notes.push("The shortfall is " + M(D.sec) + " or more. If you add it only in the tax return, the money must also be brought to India within the time allowed (section 170), or interest or extra tax follows.");
    if (short) notes.push("Paying tax on the shortfall is the price of certainty, not a debt. You may instead defend your own margin with a comparison study.");
    notes.push("Opting in ties you to this for five tax years, so test the margin on your plans for the later years too.");
    notes.push("The figures follow the rules as first notified in March 2026. Check for later changes before you opt in.");
    var acts = short ? ["Before 31 March, see if the client will agree to a further invoice of " + M(short) + ".", "If not, compare " + M(tax) + " of extra tax with the cost and risk of defending a lower margin."]
      : ["Recheck once the year’s costs are final. Bonus and stock awards can pull the margin down."];
    acts.push("To opt in, file Form 49 and your return by " + D.ret + ".", "Get the accountant’s report, Form 48, a month before that.");
    var verdict = short ? "You are <em>" + M(short) + "</em> short of the safe harbour" : unsure.length ? "Your margin <em>clears " + line + "</em>, with conditions to check" : "Your margin <em>clears " + line + "</em>";
    var sub = (short ? "Your margin is " + pct2(m) + " of cost. It must be at least " + line + "." : "Your margin is " + pct2(m) + " of cost." + (unsure.length ? "" : " On your answers, you can opt for the safe harbour."));
    return {
      verdict: verdict, sub: sub, rows: rows, notes: notes,
      work: [["Revenue that counts", M(rev0) + " − " + M(xr), rev], ["Cost that counts", M(cost0) + " − " + M(xc), cost], ["Revenue needed", M(cost) + " + " + line, need],
        ["Shortfall", short ? M(need) + " − " + M(rev) : "None", short]].concat(short ? [["Extra tax", "Tax on " + M(Math.max(0, ti + short)) + " less tax on " + M(Math.max(0, ti)) + ", at " + T.pct(e.rate) + ", surcharge where due, and cess", tax]] : []),
      next: '<p><b>What to do</b></p><ul class="sh-l"><li>' + acts.join("</li><li>") + "</li></ul>",
      n: { state: short ? "short" : unsure.length ? "check" : "ok", need: need, short: short, tax: tax, profit: profit },
      text: T.strip(verdict) + ". " + sub,
      csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
