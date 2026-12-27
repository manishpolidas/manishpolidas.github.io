/* Loan interest double-claim checker (tools/loan_interest_cost.py): Income-tax Act, 2025, section 72(3) bars interest claimed as a
   deduction, and STT, from a capital gain; section 90(2) keeps deductible house property expenses out of the cost of improvement.
   Unclaimed interest is split into "could have been claimed" and "no deduction allowed" with the yearly limit in TB.tax.L.home24b. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, CAP = 1e12, LIM = TB.tax.L.home24b;
  var pos = function (x) { return x > 0 ? Math.round(x) : 0; };
  var name = function (y) { return y ? P.yearName(y) : "Before 2014-15"; };
  var stop = function (s) { return { empty: true, emptySub: s }; };

  P.add("loan-interest-double-claim-checker", {
    calc: function (v) {
      var list = [], bad = "", paid = 0, claimed = 0, none = 0, could = 0, uc = 0, over = 0, selfCap = {}, early = false;
      T.list(v, "iy").forEach(function (r) {
        var p = pos(r.iyp), c = pos(r.iyc), y = +r.iyy || 0, reg = r.iyr === "old" ? "old" : "new", use = r.iyu === "let" || r.iyu === "uc" ? r.iyu : "self";
        if (!p && !c) return;
        if (p > CAP || c > CAP) bad = bad || "Enter smaller amounts. One of these is too large to work with.";
        if (reg === "new" && y < 2020) bad = bad || "Choose the old regime for " + (y ? name(y) : "years before 2014-15") + ". The new regime began in 2020-21.";
        list.push({ p: p, c: c, y: y, reg: reg, use: use });
        // The yearly limit covers all loans on lived-in homes together, so claims on every row of a year use it up.
        if (use === "self" && reg === "old" && y) selfCap[y] = (y in selfCap ? selfCap[y] : LIM) - c;
      });
      if (!list.length) return stop("Enter the interest for at least one year.");
      if (bad) return stop(bad);
      list.forEach(function (x) {
        var left = Math.max(0, x.p - x.c), a = 0, b = 0;
        paid += x.p; claimed += x.c; over += Math.max(0, x.c - x.p);
        if (!left) x.why = x.c > x.p ? "Includes instalments of earlier interest" : "All of it was claimed";
        else if (x.use === "uc") { uc += left; x.why = "Before the home was ready: claimable later in five yearly parts"; }
        else if (x.use === "let") { b = left; x.why = "Let out: it could have been claimed"; }
        else if (x.reg === "new") { a = left; x.why = "Lived in, new regime: no deduction allowed"; }
        else if (!x.y) { b = left; early = true; x.why = "May have been claimable, up to that year’s limit"; }
        else {
          b = Math.min(left, Math.max(0, selfCap[x.y])); a = left - b; selfCap[x.y] -= b;
          x.why = a && b ? M(b) + " was within the yearly limit, " + M(a) + " above it" : a ? "Above the yearly limit" : "Within the yearly limit: it could have been claimed";
        }
        x.left = left; none += a; could += b;
      });
      if (over > uc) return stop("Enter the interest from before the home was ready as well. You claimed " + M(over - uc) + " more than the interest entered here.");
      could += uc - over;
      var open = none + could, cost = pos(v.pcost), inc = pos(v.inc), stt = pos(v.stt);
      if (cost > CAP) return stop("Enter a smaller cost. This one is too large to work with.");
      if ((inc || stt) && !cost) return stop("Enter your total cost, so the interest and securities transaction tax can be taken out of it.");
      if (inc + stt > cost) return stop("Enter a total cost that is more than the interest and securities transaction tax inside it.");
      if (inc > paid) return stop("Enter every year of interest. Your cost includes " + M(inc) + " of interest, but only " + M(paid) + " is listed here.");
      var safe = cost - inc - stt, must = Math.max(0, inc - open) + stt, hint = [], notes = [];

      var verdict = claimed ? "<em>" + M(claimed) + "</em> of interest can’t go into your cost" : "None of this interest was claimed, but <em>it may still not count</em>";
      var sub = (claimed ? "You already claimed it as a deduction. " : "") + (open ? M(open) + " was never claimed. Whether it can be added is not settled." : "Nothing is left to add.");
      if (inc > open) hint.push("<b>Take out at least " + M(inc - open) + ".</b> Your cost includes more interest than you left unclaimed, so some of it is counted twice.");
      else if (inc) hint.push("<b>Your cost relies on an open question.</b> It includes " + M(inc) + " of interest. The safest figure leaves all of it out.");
      if (stt) hint.push("<b>Take out the securities transaction tax.</b> It is never allowed against a capital gain.");
      if (could) notes.push(M(could) + " could be, or could have been, claimed under house property. That makes it harder to add to the cost, and it can’t go in as an improvement.");
      if (uc - over > 0) notes.push("Interest from before the home was ready is claimed in five equal yearly parts. If any part is still to come and you claim it, it moves to the barred group.");
      if (over) notes.push("Instalments of earlier interest are treated as barred once claimed. The section names only the yearly interest, but using the same money twice is hard to defend.");
      if (early) notes.push("The yearly limit was different before 2014-15, so all unclaimed interest from then is placed in the “could have been claimed” group.");
      notes.push("The higher yearly limit of " + M(LIM) + " is used for a home you lived in. If only the lower limit applied to you, more of the interest had no deduction.");

      var rows = [["Interest listed", paid], ["Claimed: barred from the cost", claimed], ["Not claimed, though it could be", could], ["Not claimed, no deduction allowed", none]];
      if (cost) rows.push(["Safest cost, with no interest in it", safe]);
      if (cost && open) rows.push(["Cost if all unclaimed interest were accepted", safe + open]);
      var head = ["Tax year", "Interest", "Claimed", "Not claimed", "Why"];
      var trows = list.map(function (x) { return { cells: [name(x.y), M(x.p), M(x.c), M(x.left), x.why] }; });
      var work = cost ? [["Your total cost", "As you entered it", cost], ["Loan interest inside it", "All taken out", -inc], ["Securities transaction tax inside it", "Never allowed", -stt], ["Safest cost", "Use this if you want no dispute over interest", safe]] : null;
      var todo = [cost ? "Use " + M(safe) + " as the cost if you want to stay clear of a dispute." : "Leave the claimed interest out of your cost."];
      if (open) todo.push("Ask a chartered accountant before adding any of the " + M(open) + " you did not claim.");
      todo.push("Keep the lender’s yearly interest certificates and the returns that show what you claimed.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { paid: paid, claimed: claimed, could: could, none: none, open: open, safe: safe, high: safe + open, must: must },
        text: T.strip(verdict) + ". " + T.strip(sub), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
