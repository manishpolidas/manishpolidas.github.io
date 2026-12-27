/* Break the FD or borrow against it: what each way of raising the money costs by the day it is put back.
   Growth of the FD is TB.dep.fdFactor (static/t/dep-common.js), the same sum as the FD and RD calculator. Every rate,
   penalty, limit and fee is the visitor's. Loans: simple interest, paid as it falls due, the loan repaid in one go.
     break: (FD left alone) − (what is left after taking the money, in a new FD) − (the money put back)
     loan:  need × rate × months ÷ 12 + one-time fee
   Both are taken to the same day: the end of the months entered, or the FD's maturity if that comes first. */
(function () {
  var TB = window.TB, T = TB.T, D = TB.dep, money = T.money;
  var CMP = { q: 4, m: 12, h: 2, y: 1, s: 0 };
  function mo(n) { return n + (n === 1 ? " month" : " months"); }
  function pc(x) { return Math.round(x * 100) / 100 + "%"; }

  function calc(v) {
    var g = v._given || {};
    function a(k) { return Math.max(0, +v[k] || 0); }
    function stop(s) { return { empty: true, emptySub: s }; }
    var P = a("fd_amt"), R = a("fd_rate"), N = Math.round(a("fd_len")), t = Math.round(a("fd_run")), need = a("fd_need"), M = Math.round(a("fd_mon"));
    if (!P) return stop("Enter the amount in your FD.");
    if (!g.fd_rate) return stop("Enter the interest rate on your FD.");
    if (!N) return stop("Enter the full length of the FD in months.");
    if (N > 600) return stop("Enter the FD’s length in months, 600 or less.");
    if (t >= N) return stop("Enter a time already run that is shorter than the FD’s full length. If the FD has matured, you can take the money without breaking it.");
    if (!need) return stop("Enter how much money you need.");
    if (!M) return stop("Enter for how many months you need the money.");
    if (["fd_rate", "fd_card", "fd_pen", "fd_new", "l_rate", "l_share", "p_rate", "i_rate"].some(function (k) { return a(k) > 100; })) return stop("Enter each rate as a yearly percentage, 100 or less.");

    var n = CMP[v.fd_cmp] == null ? 4 : CMP[v.fd_cmp];
    var card = g.fd_card ? a("fd_card") : R, pen = a("fd_pen"), eff = Math.max(0, card - pen), fresh = g.fd_new ? a("fd_new") : R;
    var f = function (pct, m) { return D.fdFactor(pct / 100, n, m / 12); };
    var rest = N - t, h = Math.min(M, rest), V = P * f(eff, t), today = P * f(R, t), spare = V - need, okBreak = spare >= -0.5;
    function breakAt(m) { return P * f(R, t + m) - Math.max(0, spare) * f(fresh, m) - need; }

    var opts = [{ id: "break", name: "Break the FD", low: "breaking the FD", raise: V, ok: okBreak, cost: okBreak ? breakAt(h) : null, at: breakAt }];
    [["l", "Loan against the FD", "the loan against the FD", g.l_share ? P * a("l_share") / 100 : null],
      ["p", "Loan from PPF", "the PPF loan", g.p_max ? a("p_max") : null],
      ["i", "Loan on a life policy", "the policy loan", g.i_max ? a("i_max") : null]].forEach(function (x) {
      if (!g[x[0] + "_rate"]) return;
      var r = a(x[0] + "_rate"), fee = a(x[0] + "_fee"), ok = x[3] == null || x[3] >= need - 0.5;
      var at = function (m) { return need * r / 100 * m / 12 + fee; };
      opts.push({ id: x[0], name: x[1], low: x[2], r: r, fee: fee, raise: x[3], ok: ok, cost: ok ? at(h) : null, at: at });
    });
    var brk = opts[0], loans = opts.slice(1);
    var can = opts.filter(function (o) { return o.ok; }).sort(function (x, y) { return x.cost - y.cost; });
    var best = can[0], second = can[1], loan = can.filter(function (o) { return o.id !== "break"; })[0];
    var tie = !!second && Math.abs(best.cost - second.cost) < 0.5, diff = second ? second.cost - best.cost : 0;
    function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

    var verdict, sub;
    if (!best) {
      verdict = "None of these raises <em>" + money(need) + "</em> on its own";
      sub = "Breaking the FD would give you about " + money(V) + ". You could look at a smaller amount, or at using two of them together.";
    } else if (!loans.length) {
      verdict = "Breaking the FD costs you about <em>" + money(best.cost) + "</em>";
      sub = "To compare, add the interest rate your bank quotes for a loan against the FD.";
    } else if (!second) {
      verdict = cap(best.low) + " is the only one here that raises " + money(need) + ", at a cost of about <em>" + money(best.cost) + "</em>";
      sub = "The others fall short of the amount you need.";
    } else if (tie) {
      verdict = cap(best.low) + " and " + second.low + " cost <em>about the same</em>";
      sub = "Each costs about " + money(best.cost) + " over " + mo(h) + ". Pick the one that is easier for you.";
    } else {
      verdict = cap(best.low) + " costs less, by about <em>" + money(diff) + "</em>";
      sub = "About " + money(best.cost) + ", against " + money(second.cost) + " for " + second.low + ", over " + mo(h) + ".";
    }

    // How long the cheapest loan stays cheaper than breaking: said only when it is one unbroken run of months.
    var keep = null, months = null;
    if (loan && okBreak) {
      var k = 0, later = false;
      for (var m = 1; m <= rest; m++) {
        var less = loan.at(m) < brk.at(m) - 0.5;
        if (less && k === m - 1) k = m; else if (less) later = true;
      }
      if (!later) {
        months = k;
        keep = k === 0 ? "Breaking the FD costs the same or less, however soon you repay." : k === rest ? cap(loan.low) + " costs less for any time up to the FD’s maturity." : cap(loan.low) + " costs less if you repay within " + mo(k) + ". After that, breaking does.";
      }
    }

    var table = { head: ["Way", "Raises", "Cost over " + mo(h)], rows: opts.map(function (o) {
      return { cls: o === best && !tie && second ? "hi" : "", cells: [o.name, o.raise == null ? "Ask the lender" : money(o.raise), o.ok ? money(o.cost) : money(need - o.raise) + " short"] };
    }) };
    var hints = [];
    if (keep) hints.push("<b>How long will you need it?</b> " + keep);
    if (M > rest) hints.push("<b>Your FD matures in " + mo(rest) + ", before the " + mo(M) + " are over.</b> The costs are compared up to that day, when the matured FD can repay a loan.");
    if (loans.some(function (o) { return o.id === "l" && !g.l_share; })) hints.push("<b>Ask how much the bank will lend.</b> You left that blank, so we took it that the loan covers " + money(need) + ".");
    if (best && best.id !== "break" && loans.length) hints.push("<b>This holds only if you repay on time.</b> If the loan runs longer or is not repaid, the cost grows and the lender can recover it from the FD, the PPF account or the policy.");

    var work = [["Rate if you break it", pc(card) + " − " + pc(pen) + " penalty" + (card - pen < 0 ? ", not below 0%" : ""), pc(eff)],
      ["You get today", money(P) + " for " + mo(t) + " at " + pc(eff), V],
      ["Interest lost already", "Value today at " + pc(R) + ", less what you get", today - V]];
    if (okBreak) work.push(["FD left alone", money(P) + " for " + mo(t + h) + " at " + pc(R), P * f(R, t + h)],
      ["If you break it", money(Math.max(0, spare)) + " left over, " + mo(h) + " in a new FD at " + pc(fresh) + ", plus " + money(need) + " put back", Math.max(0, spare) * f(fresh, h) + need],
      ["Cost of breaking", "The first less the second", brk.cost]);
    loans.forEach(function (o) { if (o.ok) work.push(["Cost: " + o.low, money(need) + " × " + pc(o.r) + " × " + h + " ÷ 12" + (o.fee ? " + " + money(o.fee) + " fee" : ""), o.cost]); });

    var notes = [];
    if (!g.fd_pen) notes.push("You left the penalty blank, so none is counted. Your FD receipt or bank branch can tell you.");
    if (!g.fd_card) notes.push("The rate for the time already run is taken as your FD’s own rate. Banks often pay their rate for the shorter period, which can be lower.");
    if (okBreak && spare > 0.5 && !g.fd_new) notes.push("The money left over is taken to go into a new FD at your present rate of " + pc(R) + ".");
    notes.push("Loan interest is paid as it falls due and the loan is repaid in one go at the end. If unpaid interest is added to the loan, it costs a little more.");
    notes.push("Income tax on FD interest is left out.");

    return {
      verdict: verdict, sub: sub,
      rows: [["Break it: you get today", V], ["Interest lost at once", today - V]],
      table: table, hint: hints.map(function (x) { return "<p>" + x + "</p>"; }).join(""), work: work, notes: notes,
      csv: [["Way", "Raises", "Cost"]].concat(opts.map(function (o) { return [o.name, o.raise == null ? "" : Math.round(o.raise), o.ok ? Math.round(o.cost) : "Not enough"]; })),
      n: { get: Math.round(V), lost: Math.round(today - V), months: h, breakCost: okBreak ? Math.round(brk.cost) : null, best: best ? best.id : "none", tie: tie,
        diff: Math.round(diff), loanCost: loan ? Math.round(loan.cost) : null, cheaperFor: months }
    };
  }

  TB.tool({ calc: calc });
})();
