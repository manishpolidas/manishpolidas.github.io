/* Credit card minimum due calculator (tools/debt_cost.py): a card balance month by month on the minimum due, on a fixed
   payment, and the payment that clears it in N months (TB.loan.emi). Each month: interest and GST are added, then you pay. */
(function () {
  var T = TB.T, L = TB.loan, M = T.money, R = Math.round, CAP = 1200;
  var stop = function (s) { return { empty: true, emptySub: s }; };

  // pay(balance with this month's charge, the charge, the balance before it) -> payment. months is Infinity if it never clears.
  function run(bal, k, pay) {
    var o = { months: 0, cost: 0, paid: 0, first: 0, rows: [] };
    while (bal > 0.005) {
      var c = bal * k, p = Math.min(bal + c, pay(bal + c, c, bal)), left = bal + c - p;
      if (!o.months) o.first = p;
      if (left >= bal - 1e-9 || o.months >= CAP) { o.never = true; o.grows = left > bal + 0.005; o.months = Infinity; return o; }
      o.months++; o.cost += c; o.paid += p; bal = left < 0.005 ? 0 : left;
      o.rows.push({ m: o.months, emi: p, interest: c, principal: p - c, extra: 0, close: bal });
    }
    return o;
  }
  var how = function (n) { return n === Infinity ? "Never" : L.span(n); };

  TB.tool({
    calc: function (v) {
      if (!(v.bal > 0)) return stop("Enter what you owe on the card.");
      if (!v._given.mr) return stop("Enter the monthly interest rate from your statement. Type 0 if there is none.");
      if (v.mr > 10) return stop("Enter the interest for one month. If " + v.mr + "% is the yearly rate, divide it by 12.");
      if (v.gst > 100) return stop("Enter GST as a percentage of the interest, not in rupees.");
      if (!(v.mp > 0)) return stop("Enter the share of the bill your card asks for as the minimum, such as 5.");
      if (v.mp > 100) return stop("Enter a minimum share of 100% or less.");
      var B = v.bal, k = v.mr / 100 * (1 + (v.gst || 0) / 100), low = v.low > 0 ? v.low : 100, share = v.mp / 100, plus = v.how === "plus";
      var goal = v._given.goal ? R(v.goal) : 12;
      if (goal < 1 || goal > 600) return stop("Enter a goal of 1 to 600 months.");
      var min = run(B, k, function (bill, c, bal) { return Math.max(low, plus ? c + bal * share : bill * share); });
      var own = v.fix > 0, amt = own ? v.fix : Math.ceil(min.first - 1e-6), fix = run(B, k, function () { return amt; });
      var need = L.emi(B, k * 1200, goal), needCost = need * goal - B, charge = B * k;

      var verdict = min.never ? "Paying only the minimum, this <em>never ends</em>" : "Paying only the minimum takes <em>" + L.span(min.months) + "</em>";
      var sub = min.never ? "The first month’s interest and GST are " + M(charge) + ", but the minimum is only " + M(min.first) + "."
        : min.cost < 0.5 ? "There is no interest, so you pay back just what you owe."
        : "You would pay " + M(min.cost) + " in interest and GST on a debt of " + M(B) + ".";
      var hint = [];
      if (min.never) hint.push("<b>Check the minimum on your statement.</b> Cards usually ask for enough to cover the interest, so the share or the method you chose may not match your card.");
      if (fix.never) hint.push("<b>" + M(amt) + " a month is not enough.</b> You need to pay more than " + M(charge) + " a month for the debt to fall at all.");
      else if (!min.never && fix.months < min.months) hint.push("<b>Pay " + M(amt) + " every month and you finish " + L.span(min.months - fix.months) + " sooner.</b> You save " + M(min.cost - fix.cost) + (own ? "." : ", for about the same as your first minimum."));

      if (own && amt < min.first - 0.5 && !fix.never) hint.push("<b>" + M(amt) + " is less than your first minimum of " + M(min.first) + ".</b> Pay at least the minimum each month, or the card company can charge a late fee.");

      var block = function (label, o, pay, win) {
        return { label: label, value: how(o.months), win: win, rows: [["You pay", pay], ["Interest and GST", o.never ? "No end" : o.cost], ["Total paid", o.never ? "No end" : o.paid]] };
      };
      var r = {
        verdict: verdict, sub: sub, hint: hint.join("<br>"),
        cmp: [block("Only the minimum", min, M(min.first) + (min.never || min.months < 2 ? "" : ", then less")), block("The same amount every month", fix, M(amt)),
          block("Clear it in " + L.span(goal), { months: goal, cost: needCost, paid: need * goal }, M(need), true)],
        work: [["Interest and GST in a month", M(B) + " × " + v.mr + "%" + (v.gst > 0 ? ", plus " + v.gst + "% GST on it" : ""), charge],
          ["First minimum", (plus ? "Interest and GST, plus " + v.mp + "% of " + M(B) : v.mp + "% of " + M(B + charge)) + ", and not under " + M(low), min.first],
          ["Taken off your debt the first month", "The minimum, less interest and GST", min.first - charge],
          ["To clear it in " + L.span(goal), "The equal payment that brings the debt to zero", need]],
        notes: ["This assumes you buy nothing more on the card and never pay late."],
        next: "<p><b>What to do</b></p><ul><li>" + ["Set up an automatic payment of " + M(fix.never ? need : Math.max(amt, min.first)) + " or more a month, and keep it the same.",
          "Stop spending on this card until the debt is gone.", "Ask your bank about a cheaper loan for the balance, and check its fees first."].join("</li><li>") + "</li></ul>",
        n: { min: min.never ? -1 : min.months, minCost: R(min.cost), first: R(min.first), fix: fix.never ? -1 : fix.months, fixCost: R(fix.cost), amt: R(amt),
          need: R(need), needCost: R(needCost), charge: R(charge) },
        share: T.strip(verdict) + "."
      };
      if (!min.never) {
        var yrs = L.years(min.rows, "");
        r.table = { head: ["Paying the minimum", "Paid", "Interest and GST", "Still owed"],
          rows: yrs.slice(0, 40).map(function (y) { return [y.label, y.paid, y.interest, y.close]; }), foot: ["Total", min.paid, min.cost, ""] };
        if (yrs.length > 40) r.notes.push("The table shows the first 40 years. The download has every month.");
        r.csv = [["Month", "Paid", "Interest and GST", "Still owed"]].concat(min.rows.map(function (x) { return [x.m, +x.emi.toFixed(2), +x.interest.toFixed(2), +x.close.toFixed(2)]; }));
      }
      return r;
    }
  });
})();
