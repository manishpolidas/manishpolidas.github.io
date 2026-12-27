/* Rooftop solar payback: cost after subsidy, saving a month, and the month the savings cover the cost and loan interest.
   The central subsidy rates and the scheme's status come from tools/rooftop_solar.py (PIB releases) through TB.T.data();
   everything else is what the visitor typed. EMI from loan-lib.js. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {}, S = D.sub;
  var stop = function (t) { return { empty: true, emptySub: t }; };
  var r1 = function (x) { return (Math.round(x * 10) / 10).toLocaleString("en-IN"); };

  function central(kw, special) {
    var a = special ? S.first_sp : S.first, b = special ? S.next_sp : S.next;
    return Math.round(Math.min(kw, S.firstKw) * a + Math.max(0, Math.min(kw, S.maxKw) - S.firstKw) * b);
  }
  function span(m) {
    var y = Math.floor(m / 12), k = m % 12;
    return (y ? y + (y === 1 ? " year" : " years") : "") + (y && k ? " " : "") + (k || !y ? k + (k === 1 ? " month" : " months") : "");
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, kw = v.s_kw, N = D.life * 12;
      if (!(kw > 0)) return stop("Enter the size of the system in kW, such as 3.");
      if (kw > 100) return stop("Check the size: this page is for one home. Enter it in kW, such as 3, not in watts.");
      if (!(v.s_cost > 0)) return stop("Enter the price for each kW: the full price divided by the size.");
      if (!(v.s_gen > 0)) return stop("Enter the units made a month for each kW, such as 100.");
      if (v.s_gen > 250) return stop("Check the units made for each kW: enter one month’s figure for 1 kW, such as 100.");
      if (!(v.s_use > 0)) return stop("Enter the units you use in a month. They are on your electricity bill.");
      if (!(v.s_rate > 0)) return stop("Enter what a unit of electricity costs you, such as 7.");
      if (v.s_fall > 20 || v.s_rise > 20) return stop("Check the yearly changes: enter 0 to 20 per cent.");

      var gross = Math.round(kw * v.s_cost), due = Math.min(central(kw, v.s_hill), gross), mode = v.s_sub || "no";
      var cen = mode === "yes" ? due : mode === "own" ? Math.round(v.s_own || 0) : 0, st = Math.round(v.s_state || 0);
      if (cen + st > gross) return stop("Check the subsidy: it comes to more than the price of " + M(gross) + ".");
      var net = gross - cen - st;

      var loan = v.s_loan || 0, emi = 0, int = 0, n = 0;
      if (loan > 0) {
        if (loan > gross) return stop("Check the loan: it is more than the price of " + M(gross) + ".");
        if (!g.s_lrate) return stop("Enter the loan’s interest rate, such as 8.");
        if (v.s_lrate > 50) return stop("Check the loan rate: enter the yearly rate in per cent, such as 8.");
        n = Math.round((v.s_lyrs || 0) * 12);
        if (n < 1 || n > 240) return stop("Enter the years to repay the loan, up to 20.");
        emi = TB.loan.emi(loan, v.s_lrate, n); int = emi * n - loan;
      }

      var made = kw * v.s_gen, used = Math.min(made, v.s_use), extra = made - used, up = (v.s_up || 0) / 12;
      // Saving in month m (from 1): output and the price of a unit change once a year.
      function save(m) {
        var y = Math.floor((m - 1) / 12), gen = made * Math.pow(1 - (v.s_fall || 0) / 100, y), u = Math.min(gen, v.s_use);
        return u * v.s_rate * Math.pow(1 + (v.s_rise || 0) / 100, y) + (gen - u) * (v.s_exp || 0) - up;
      }
      function back(cost) {   // the first month the savings cover the cost; 0 if it costs nothing, null if not within the life
        if (cost <= 0) return 0;
        for (var m = 1, c = 0; m <= N; m++) { c += save(m); if (c >= cost - 0.005) return m; }
        return null;
      }
      var first = save(1), total = 0, m;
      for (m = 1; m <= N; m++) total += save(m);
      var out = net + int, pay = back(out), gain = total - out;
      var say = function (x) { return x === null ? "Not within " + D.life + " years" : x === 0 ? "Nothing to recover" : span(x); };

      var verdict, sub;
      if (first <= 0) {
        verdict = "At these figures, solar <em>saves nothing</em>: upkeep takes all of it";
        sub = "The electricity saved is worth " + M(first + up) + " a month, and upkeep costs " + M(up) + ".";
      } else if (pay === null) {
        verdict = "You would <em>not get your money back</em> in " + D.life + " years";
        sub = "It saves about " + M(first) + " a month at first, against " + M(out) + " to recover.";
      } else if (pay === 0) {
        verdict = "The subsidy covers the whole price, and you save <em>" + M(first) + "</em> a month";
        sub = "Check that figure: a subsidy that pays for everything is unusual.";
      } else {
        verdict = "You get your money back in about <em>" + span(pay) + "</em>";
        sub = "You pay " + M(net) + (int ? ", plus " + M(int) + " of loan interest," : "") + " and save about " + M(first) + " a month" + (v.s_fall || v.s_rise ? " in the first year." : ".");
      }

      var hints = [];
      if (mode === "yes") hints.push("<b>The subsidy is not certain.</b> New applications were paused as of " + D.paused + ", and the scheme is due to end on " + D.ends + ". Count it only if your application is already in. Without it you would pay " + M(gross - st) + ".");
      else if (mode === "no") hints.push("<b>No central subsidy is counted.</b> New applications were paused as of " + D.paused + ". If slots open and you get one, this system could get " + M(due) + ".");
      if (extra > 0.05 && !v.s_exp) hints.push("<b>You would make " + r1(extra) + " units a month more than you use.</b> They are counted as worth nothing. Ask your electricity company what it pays, or look at a smaller size.");
      if (emi && emi > first && first > 0) hints.push("<b>The EMI is " + M(emi - first) + " a month more than the saving.</b> You need that much from your pocket until the loan ends.");

      // The same system with and without the central subsidy, at the same loan.
      var a = gross - st + int, b = Math.max(0, gross - st - due) + int;
      var table = { head: ["", "Without central subsidy", "With " + M(due)], rows: [
        ["You pay", gross - st, Math.max(0, gross - st - due)], ["Money back in", first > 0 ? say(back(a)) : "Never", first > 0 ? say(back(b)) : "Never"]] };

      var work = [["Full price", r1(kw) + " kW × " + M(v.s_cost), gross]];
      if (mode === "yes") work.push(["Central subsidy", v.s_hill ? "Special category rate, up to " + S.maxKw + " kW" : "First " + S.firstKw + " kW at " + M(S.first) + ", the third at " + M(S.next), -cen]);
      if (mode === "own") work.push(["Central subsidy", "Your own figure", -cen]);
      if (st) work.push(["State subsidy", "Your figure", -st]);
      work.push(["You pay", "", net]);
      if (loan) work.push(["Loan interest", "EMI " + M(emi) + " × " + n + " months − " + M(loan), int]);
      work.push(["Units made a month", r1(kw) + " kW × " + r1(v.s_gen), r1(made) + " units"],
        ["Bill saved a month", r1(used) + " units × ₹" + v.s_rate, used * v.s_rate]);
      if (extra > 0.05) work.push(["Extra units a month", r1(extra) + " units × ₹" + (v.s_exp || 0), extra * (v.s_exp || 0)]);
      if (up) work.push(["Upkeep a month", M(v.s_up) + " ÷ 12", -up]);
      work.push(["Saving a month, first year", "", first]);

      return {
        verdict: verdict, sub: sub,
        rows: [["Full price", gross], cen ? ["Central subsidy", cen] : null, st ? ["State subsidy", st] : null, ["You pay", net],
          ["Saving a month" + (v.s_fall || v.s_rise ? ", first year" : ""), first], emi ? ["Loan EMI", emi] : null, emi ? ["Loan interest in all", int] : null,
          [gain >= 0 ? "Ahead after " + D.life + " years" : "Still short after " + D.life + " years", Math.abs(gain)]].filter(Boolean),
        table: mode === "own" ? undefined : table, hint: hints.map(function (h) { return "<p>" + h + "</p>"; }).join("") || undefined, work: work,
        notes: ["Your roof, the weather and your electricity company’s rules can change these figures.", "Fixed charges on the bill are not counted as saved."],
        n: { gross: gross, due: due, cen: cen, net: net, made: made, extra: extra, first: first, emi: emi, int: int, pay: pay, gain: gain }
      };
    }
  });
})();
