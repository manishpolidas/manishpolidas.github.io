/* Stop or keep a traditional life policy (tools/policy_stop.py). Sums on the visitor's own figures; it never says which to choose.
   Time runs in whole years. The next premium is due today (t = 0), then once a year; maturity is n years from today; past premiums
   were paid 1 to k years ago. The same money goes out each way: today's surrender value and every premium left.
     keep:    M at year n
     stop:    S(1+r)^n + Σ premium left × (1+r)^(n−t) − Σ term plan cost × (1+r)^(n−t), t = 0 … n−1
     paid-up: paid-up amount at year n + Σ premium left × (1+r)^(n−t)
   A return is the yearly rate that makes the flows add up to nothing; money goes out first and comes back once, so there is one. */
(function () {
  var T = TB.T, M = T.money;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var ask = function (s) { return { empty: true, emptySub: s }; };
  var yr = function (n) { return n + (n === 1 ? " year" : " years"); };
  var pct = function (r) { return r == null ? "Can’t be worked out" : r <= -0.99999 ? "All of it is lost" : r >= 9.99 ? "More than 999%" : (r * 100).toFixed(1).replace(/^-(0\.0)$/, "$1").replace(/^-/, "−") + "%"; };

  // out: [[year, amount]] paid; back: received at year n.
  function rate(out, back, n) {
    var tot = out.reduce(function (s, f) { return s + f[1]; }, 0);
    if (!(tot > 0)) return null;
    if (!(back > 0)) return -1;
    var f = function (r) { return out.reduce(function (s, x) { return s + x[1] * Math.pow(1 + r, n - x[0]); }, 0) - back; };
    var lo = -0.999999, hi = 10;
    if (f(lo) > 0) return -1;
    if (f(hi) < 0) return 10;
    for (var i = 0; i < 200; i++) { var m = (lo + hi) / 2; if (f(m) > 0) hi = m; else lo = m; }
    return (lo + hi) / 2;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      var has = function (k) { return g[k] != null ? !!g[k] : v[k] != null && v[k] !== ""; };
      var P = n0(v.ps_prem), k = Math.round(n0(v.ps_paid)), m = Math.round(n0(v.ps_left)), S = n0(v.ps_sv), F = n0(v.ps_mat);
      if (!P) return ask("Enter the premium you pay in a year.");
      if (!k) return ask("Enter how many yearly premiums you have paid, 1 or more.");
      if (!has("ps_left")) return ask("Enter how many yearly premiums are left. Enter 0 if you have paid them all.");
      var n = has("ps_years") ? Math.round(n0(v.ps_years)) : m;
      if (!n) return ask("Enter the years until the policy matures.");
      if (n < m) return ask("Enter years to maturity that are not fewer than the premiums left.");
      if (k > 60 || n > 60) return ask("Enter 60 years or fewer.");
      if (!has("ps_sv")) return ask("Enter the surrender value today. Ask your insurer for it in writing; enter 0 if there is none.");
      if (!F) return ask("Enter the amount you expect at maturity.");
      if (!has("ps_rate")) return ask("Enter the yearly return you expect if you invest the money instead.");
      if (n0(v.ps_rate) > 50) return ask("Enter a yearly return of 50% or less.");
      var r = n0(v.ps_rate) / 100, cover = n0(v.ps_cover), term = n0(v.ps_term), tax = Math.min(S, n0(v.ps_tax)), net = S - tax;

      var grow = function (a, t) { return a * Math.pow(1 + r, n - t); };
      var fromS = grow(net, 0), fromP = 0, fromT = 0, t;
      for (t = 0; t < n; t++) { if (t < m) fromP += grow(P, t); fromT += grow(term, t); }
      var stop = fromS + fromP - fromT, short = stop < 0;
      var paidup = has("ps_pu") ? n0(v.ps_pu) + fromP : null, diff = stop - F;

      var fwd = [[0, net]], past = [], whole = [];
      for (t = 0; t < m; t++) fwd.push([t, P]);
      for (t = 0; t < k; t++) past.push([t, P]);
      for (t = 0; t < k + m; t++) whole.push([t, P]);
      var rKeep = rate(fwd, F, n), rStop = rate(fwd, Math.max(0, stop), n), rPu = paidup == null ? null : rate(fwd, paidup, n);
      var rWhole = rate(whole, F, k + n), rPast = rate(past, net, k);

      var lost = cover ? M(cover) + " of life cover" : "your life cover";
      var rows = [["If you keep it: at maturity", F], ["If you stop and invest: same day", stop], [diff < 0 ? "Stopping comes to less by" : "Stopping comes to more by", Math.abs(diff)],
        ["Return on the whole policy if you keep it", pct(rWhole) + " a year"], ["Return so far if you surrender today", rPast <= -0.99999 ? pct(rPast) : pct(rPast) + " a year"]];
      var cells = [["Keep paying", M(F), pct(rKeep), cover ? M(cover) : "Stays"],
        ["Surrender, invest the money", M(stop), pct(rStop), term ? "Ends. A term plan replaces it" : "Ends"]];
      if (paidup != null) cells.push(["Stop paying, keep it paid-up", M(paidup), pct(rPu), "Smaller. Ask how much"]);

      var hint = ["<b>If you surrender, you lose " + lost + ".</b> Your family would get only what you had saved. " +
        (term ? "We took off " + M(term) + " a year for a term plan. Get the new cover in place before you give up the old one." : "If anyone depends on your income, find out what new cover would cost and enter it above. Health and age can make it dearer, or hard to get.")];
      if (rKeep != null) hint.push("<b>The rate to beat: " + pct(rKeep) + " a year.</b> That is what your surrender value and the premiums left earn if you keep the policy. Stopping comes out ahead only if you earn more than that after tax" + (term ? " and after paying for new cover" : "") + ", every year" + (m ? ", and really do invest each premium" : "") + ".");
      var low = has("ps_gmat") ? n0(v.ps_gmat) : null, rLow = low == null ? null : rate(fwd, low, n);
      if (low != null) hint.push("<b>If only the guaranteed amount comes:</b> keeping the policy gives " + M(low) + (rLow == null ? "" : rLow <= -0.99999 ? "" : ", or " + pct(rLow) + " a year from today") + ".");
      else hint.push("<b>Is the maturity amount promised?</b> Future bonuses usually are not. Enter the guaranteed amount to see the lower case.");
      if (paidup == null) hint.push("<b>There may be a middle way.</b> You may be able to stop paying and keep the policy with a smaller, “paid-up” amount. Ask the insurer for that figure and add it.");
      if (k < 2) hint.push("<b>Fewer than two years of premiums paid.</b> If you claimed a tax deduction on them in the old regime, stopping now can bring it back into your income.");
      if (short) hint.push("<b>The term plan costs more than the money you would invest.</b> The figure for stopping is below zero, so you would have to add money of your own.");

      var notes = ["Premiums are taken as paid once a year, with the next one due today. A policy paid monthly or half-yearly will differ a little.",
        "The return on investing is your guess, used for every year. Real returns go up and down, and an investment can lose money."];
      if (!tax) notes.push("Tax on the surrender money is taken as nil. It is not always nil, so check before you act.");
      if (!has("ps_years")) notes.push("Years to maturity were left blank, so we used the " + m + " you entered for premiums left.");

      var work = [["Surrender value invested", M(net) + (tax ? " after " + M(tax) + " tax" : "") + " for " + yr(n) + " at " + pct(r), fromS]];
      if (m) work.push(["Premiums left, invested instead", M(P) + " a year, " + m + (m === 1 ? " time" : " times"), fromP]);
      if (term) work.push(["Less: term plan", M(term) + " a year for " + yr(n) + ", with the growth it would have earned", fromT]);
      work.push(["If you stop and invest", "At the policy’s maturity date", stop], ["If you keep it", "Maturity amount you entered", F]);
      if (paidup != null) work.push(["Paid-up policy", M(n0(v.ps_pu)) + " paid-up amount, plus the premiums left invested", paidup]);
      work.push(["Premiums paid so far", M(P) + " × " + k, P * k]);

      return {
        verdict: "Keep it: about <em>" + M(F) + "</em>. Stop and invest: about <em>" + M(stop) + "</em>",
        sub: (Math.abs(diff) < 0.5 ? "The two come to the same" : "At " + pct(r) + " a year, stopping comes to " + M(Math.abs(diff)) + (diff > 0 ? " more" : " less")) + " in " + yr(n) + ". If you surrender, you also lose " + lost + ".",
        rows: rows, table: { head: ["Way", "In " + yr(n), "Return a year, from today", "Life cover"], rows: cells },
        hint: hint.map(function (x) { return "<p>" + x + "</p>"; }).join(""), work: work, notes: notes,
        csv: [["Way", "In " + yr(n), "Return a year from today"]].concat(cells.map(function (c, i) { return [c[0], Math.round([F, stop, paidup][i]), c[2]]; })),
        n: { keep: F, stop: stop, paidup: paidup, diff: diff, rKeep: rKeep == null ? null : rKeep * 100, rStop: rStop == null ? null : rStop * 100, rPu: rPu == null ? null : rPu * 100,
          rWhole: rWhole * 100, rPast: rPast * 100, rLow: rLow == null ? null : rLow * 100, years: n }
      };
    }
  });
})();
