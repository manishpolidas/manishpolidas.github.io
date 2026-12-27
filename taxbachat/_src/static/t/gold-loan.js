/* Gold loan: the most RBI's loan-to-value table allows, the repayment, and the room if gold falls (tools/gold_loan.py).
   Limits come from the page's data (GOLD_RULE); price, rate and fee are the visitor's. EMI is TB.loan.emi (loan-lib.js).
     value   = grams × price × carat ÷ 24 (the carat step only when the price is for 24 carat)
     counted = the loan, or for a bullet loan the loan plus its interest at maturity (what RBI's limit is measured on)
     fall    = 1 − counted ÷ (limit % × value) */
(function () {
  var TB = window.TB, T = TB.T, money = T.money, R = T.data() || {}, SLUG = "gold-loan-calculator";
  function pc(x) { return Math.round(x * 100) / 100 + "%"; }
  function down(x) { return Math.floor(x * 1000 + 1e-6) / 10; }   // a fraction as %, one decimal, never rounded up
  function mo(n) { return n + (n === 1 ? " month" : " months"); }

  function calc(v) {
    var g = v._given || {};
    function a(k) { return Math.max(0, +v[k] || 0); }
    function stop(s) { return { empty: true, emptySub: s }; }
    if (v.kind === "bar") return stop("Choose jewellery or coins. RBI does not let lenders accept gold bars or biscuits for a loan.");
    var grams = a("grams"), price = a("price"), carat = +v.carat || 22, r = a("rate"), m = Math.round(a("mon")), way = v.way || "bullet", biz = v.use === "biz";
    if (!grams) return stop("Enter the weight of your gold in grams.");
    if (!price) return stop("Enter the gold price for 1 gram.");
    if (!g.rate) return stop("Enter the interest rate the lender quotes.");
    if (r > 100) return stop("Enter the interest rate as a yearly percentage, 100 or less.");
    if (!m) return stop("Enter for how many months you want the loan.");
    if (m > 360) return stop("Enter the time in months, 360 or less.");
    if (way === "bullet" && !biz && m > R.bullet) return stop("Enter " + R.bullet + " months or less. RBI allows no longer for a personal loan repaid all at the end. You can also choose EMIs.");
    var own = a("ltv");
    if (own > 100) return stop("Enter the lender’s limit as a percentage, 100 or less.");
    if (biz && !own) return stop("Enter the lender’s own limit under More details. RBI’s table covers personal loans only.");

    var used = v.kind === "coin" ? Math.min(grams, R.coin) : grams, other = biz ? 0 : a("other");
    var gram = v.basis === "pure" ? price * carat / 24 : price, V = used * gram;
    var tiers = (biz ? [[null, own]] : R.tiers).map(function (x) { return [x[0] == null ? Infinity : x[0], own ? Math.min(own, x[1]) : x[1]]; });
    // The most that can be owed on gold worth val, and the limit % for an amount owed.
    function most(val) {
      var best = 0, lo = 0;
      tiers.forEach(function (x) {
        var c = Math.min(val * x[1] / 100, x[0] - other);
        if (c > 0 && c + other > lo && c > best) best = c;
        lo = x[0];
      });
      return best;
    }
    function cap(c) { return tiers.filter(function (x) { return c + other <= x[0] + 0.5; })[0][1]; }

    var f = way !== "bullet" ? 1 : v.comp === "m" ? Math.pow(1 + r / 1200, m) : 1 + r / 100 * m / 12;
    var top = most(V), max = top / f, want = a("want"), over = want > max + 0.5, P = want && !over ? want : max, C = P * f, lim = cap(C);
    var fee = a("fee"), emi = way === "emi" ? TB.loan.emi(P, r, m) : 0, mi = way === "int" ? P * r / 1200 : 0;
    var interest = way === "bullet" ? C - P : way === "emi" ? emi * m - P : mi * m, pay = P + interest;
    var fall = Math.max(0, 1 - C / (V * lim / 100)), fp = down(fall), zero = down(1 - C / V);

    var verdict = "You could borrow up to about <em>" + money(max) + "</em>", sub;
    if (over) sub = "That is less than the " + money(want) + " you want. The figures below are for " + money(max) + ".";
    else if (want) sub = "The " + money(want) + " you want is within that. ";
    else sub = "";
    sub += (over ? " " : "") + (way === "bullet" ? "You would repay " + money(pay) + " after " + mo(m) + "." : way === "emi" ? "You would repay " + money(emi) + " a month for " + mo(m) + "."
      : "You would pay " + money(mi) + " a month, and " + money(P) + " at the end.");

    var need = function (d) { return Math.max(0, C - most(V * (1 - d / 100))) / f; };
    var table = { head: ["If gold falls by", "Your gold is worth", "You may have to pay in"], rows: [5, 10, 20, 30].map(function (d) {
      var x = need(d);
      return { cells: [d + "%", money(V * (1 - d / 100)), x > 0.5 ? money(x) : "Nothing"] };
    }) };
    var hint = fp >= 0.1 ? "<p><b>Room if gold falls: about " + fp + "%.</b> Beyond that, below about " + money(gram * (1 - fall)) + " a gram, the lender may ask you to pay in or add gold.</p>"
      : "<p><b>No room if gold falls.</b> At the full amount, even a small fall takes you past the limit. Borrowing less gives you room.</p>";
    if (way === "emi") hint += "<p>Each EMI lowers what you owe, so the room grows month by month.</p>";

    var rows = [["Value of your gold", V], ["Interest", interest]];
    if (fee) rows.push(["Fees", fee]);
    rows.push(["You pay back in all", pay + fee]);

    var work = [["Value of the gold", used + " g × " + money(gram) + (v.basis === "pure" ? " (" + money(price) + " × " + carat + " ÷ 24)" : ""), V]];
    var tl = cap(top);
    work.push(["Limit on what you owe", top < V * tl / 100 - 0.5 ? "The " + pc(tl) + " limit stops at this amount" : money(V) + " × " + pc(tl), top]);
    if (way === "bullet") work.push(["Most in hand", money(top) + " less " + mo(m) + "’ interest at " + pc(r), max],
      ["To repay at the end", money(P) + " + " + money(interest) + " interest", C]);
    if (way === "emi") work.push(["EMI", money(P) + " over " + mo(m) + " at " + pc(r), emi]);
    if (way === "int") work.push(["Interest each month", money(P) + " × " + pc(r) + " ÷ 12", mi]);
    work.push(["Your loan’s share of the gold’s value", money(C) + " ÷ " + money(V), pc(C / V * 100) + ", limit " + pc(lim)],
      ["Gold worth less than you owe", "After a fall of", zero + "%"]);
    var spare = V * R.reserve / 100 - C;
    work.push(["If auctioned today at " + R.reserve + "% of value", money(V * R.reserve / 100) + " less " + money(C) + ", before charges", spare < 0 ? money(-spare) + " short" : money(spare) + " back to you"]);

    var notes = [];
    if (v.kind === "coin" && grams > R.coin) notes.push("Only " + R.coin + " grams of coins are counted. RBI allows no more for one borrower.");
    if (v.kind !== "coin" && grams > R.orn) notes.push("RBI limits pledged gold ornaments to 1 kg for one borrower. Ask the lender how it counts yours.");
    if (C + other > R.check + 0.5) notes.push("Above " + money(R.check) + " in all, the lender must check that you can repay.");
    if (!own) notes.push("This is RBI’s ceiling. Your lender may offer less, so ask for its own limit.");
    if (biz) notes.push("For a business or farm loan, the limit is the lender’s own, the one you typed.");
    if (way === "bullet" && v.comp !== "m") notes.push("Interest is taken as simple. If the lender adds it to the loan every month, you repay more. Change it under More details.");
    if (way === "int") notes.push("If a month’s interest is missed, it adds to what you owe and the room shrinks.");

    return {
      verdict: verdict, sub: sub, rows: rows, table: table, hint: hint, work: work, notes: notes,
      csv: [["Item", "Amount"], ["Value of the gold", Math.round(V)], ["Most you could borrow", Math.round(max)], ["Loan worked out", Math.round(P)], ["Interest", Math.round(interest)], ["Fees", Math.round(fee)],
        ["Pay back in all", Math.round(pay + fee)], ["Room if gold falls, %", fp]],
      n: { val: Math.round(V), max: Math.round(max), top: Math.round(top), loan: Math.round(P), owed: Math.round(C), cap: lim, emi: Math.round(emi), mi: Math.round(mi),
        interest: Math.round(interest), total: Math.round(pay + fee), fall: fp, zero: zero, pay10: Math.round(need(10)), pay20: Math.round(need(20)), over: over, spare: Math.round(spare) }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
