/* TDS credit year mismatch helper (tools/tds_year_split.py): rule 203(5) to (7) of the Income-tax Rules, 2026. Credit goes to the tax year
   the income is taxed in, in proportion over years; TDS on cash withdrawals and the listed TCS stay in the year they were cut. Tax cut in a
   later year than the income: section 288(1) Table Sl. No. 11 and Form 102, two years from the end of the year of deduction. */
(function () {
  var T = TB.T, P = TB.prop, M = P.M, CAP = 1e12, NEW = 2026;
  var pos = function (x) { return x > 0 ? Math.round(x) : 0; };
  var stop = function (s) { return { empty: true, emptySub: s }; };
  // Shares of total in the ratio of w; the last share takes the rounding, so they add up to the total.
  var split = function (total, w) {
    var sum = w.reduce(function (a, b) { return a + b; }, 0), cum = 0, used = 0;
    return w.map(function (x) { cum += x; var to = Math.round(total * cum / sum), r = to - used; used = to; return r; });
  };

  P.add("tds-credit-year-mismatch-helper", {
    calc: function (v) {
      var tds = pos(v.tds), kind = v.kind === "cash" || v.kind === "tcs" ? v.kind : "inc", basis = /^(cash|sal|sale)$/.test(v.basis) ? v.basis : "acc";
      if (!tds) return stop("Enter the tax that was cut, its date and the income.");
      if (tds > CAP) return stop("Enter a smaller amount. This one is too large to work with.");
      if (!P.valid(v.dd)) return stop("Choose the date the tax was cut.");
      var dy = P.fy(v.dd), dn = P.yearName(dy), word = kind === "tcs" ? "TCS" : "TDS";
      if (kind !== "inc") {
        var nt = ["This is so even if you share the account or the purchase, or the money belongs to another year. The credit goes to the person " + (kind === "cash" ? "whose account it was cut from." : "it was collected from.")];
        if (kind === "cash") nt.push("ITR-1 can’t be used by a person with TDS on a cash withdrawal, under the rules for 2026-27.");
        if (dy < NEW) nt.push("Tax cut before 1 April 2026 falls under the 1961 Act and its rules. Check the rule for that year.");
        return { verdict: "Claim all <em>" + M(tds) + "</em> in your " + dn + " return", sub: "For this " + word + ", the year it was cut decides, not any income.",
          rows: [[word + " cut", tds], ["Claim in " + dn, tds]], notes: nt, n: { shown: dy, now: tds, later: 0, earlier: 0, mine: tds },
          next: "<p><b>What to do</b></p><ul><li>Claim it in the " + dn + " return, matched to Form 26AS.</li></ul>", text: "Claim " + word + " of " + T.strip(M(tds)) + " in the " + dn + " return." };
      }

      var bad = "", total = 0, wait = 0, by = {};
      T.list(v, "i").forEach(function (r, i) {
        var a = pos(r.ia), e = P.valid(r.ie) ? r.ie : "", c = P.valid(r.ir) ? r.ir : "", on = "", n = "part " + (i + 1);
        if (!a) { if (e || c) bad = bad || "Enter the income for " + n + "."; return; }
        if (a > CAP) bad = bad || "Enter a smaller income. This one is too large to work with.";
        if (basis === "cash") on = c;
        else if (basis === "sal") on = e && c ? (e < c ? e : c) : e || c;
        else on = e;
        if (!on && basis !== "cash") bad = bad || "Choose the date " + n + " was " + (basis === "sale" ? "transferred." : basis === "sal" ? "due or paid." : "earned or due.");
        total += a;
        if (on) { var y = P.fy(on); by[y] = (by[y] || 0) + a; } else wait += a;
      });
      if (bad) return stop(bad);
      if (!total) return stop("Enter the income this TDS was cut on.");
      if (tds > total) return stop("Enter income that is at least the TDS. Use the amount before TDS.");
      var mine = v.myshare > 0 ? v.myshare : v.myshare === 0 && v._given && v._given.myshare ? 0 : 100;
      if (mine > 100) return stop("Enter a share of 100% or less.");
      var oth = mine < 100 ? Math.min(6, Math.max(1, Math.round(+v.others) || 1)) : 0;

      var ys = Object.keys(by).map(Number).sort(function (a, b) { return a - b; }), w = ys.map(function (y) { return by[y]; });
      if (wait) w.push(wait);
      var cr = split(tds, w), now = 0, later = 0, early = 0, my = 0, notes = [], hint = [], todo = [], lines = [], ey = [];
      var head = ["Tax year", "Income taxed", "TDS credit", "Your part"].concat(oth ? [oth > 1 ? "Each other owner, about" : "The other owner"] : [], ["Against Form 26AS"]);
      var row = function (label, inc, c, y) {
        var m = Math.round(c * mine / 100), st;
        my += m;
        if (y === null) { later += c; st = "Carry forward until the money comes in"; }
        else if (y === dy) { now += c; st = "Same year"; }
        else if (y > dy) { later += c; st = "Shown earlier, in " + dn; }
        else { early += c; ey.push(y); st = "Shown later, in " + dn; }
        if (y !== null) lines.push("Tax year " + label + ": income " + M(inc) + ", TDS credit " + M(c) + (oth ? ", my part " + M(m) : "") + ".");
        return { cells: [label, M(inc), M(c), M(m)].concat(oth ? [M(Math.round((c - m) / oth))] : [], [st]) };
      };
      var trows = ys.map(function (y, i) { return row(P.yearName(y), by[y], cr[i], y); });
      if (wait) trows.push(row("Not taxed yet", wait, cr[cr.length - 1], null));

      var one = ys.length === 1 && !wait, verdict, sub, end = "31 March " + (dy + 3);
      if (one) verdict = "Claim the credit in <em>tax year " + P.yearName(ys[0]) + "</em>";
      else if (!ys.length) verdict = "<em>Do not claim it yet</em>: the income is not taxed so far";
      else verdict = "Split the credit over <em>" + (ys.length + (wait ? 1 : 0)) + " periods</em>";
      sub = "Form 26AS shows " + M(tds) + " in " + dn + ". " + (now === tds ? "The income is taxed in the same year, so they match." : now ? "Only " + M(now) + " of it belongs to that year’s return." : "None of it belongs to that year’s return.");
      if (oth) sub += " Your own part is " + M(my) + ".";
      if (early) hint.push("<b>" + M(early) + " belongs to an earlier year than the TDS.</b> " + (ey.some(function (y) { return y >= NEW; }) ? "If that year’s return is already done, apply in Form 102 by " + end + "." : "That year falls under the 1961 Act, so check its own form and time limit."));
      if (oth && v.decl !== "yes") hint.push("<b>Tell the deductor about the split.</b> Until it reports each owner’s share, all the credit stays on the PAN it used.");

      if (now) todo.push("In the " + dn + " return, claim " + M(Math.round(now * mine / 100)) + " with that year’s income.");
      if (later) todo.push("In the " + dn + " return, show " + M(Math.round(later * mine / 100)) + " as TDS carried forward, not claimed. Claim it with the income later.");
      if (early) todo.push("For the earlier income, claim the credit in that year’s return if you can still file or revise it once the TDS shows.");
      if (oth) todo.push(v.decl === "yes" ? "Check that each owner’s Form 26AS shows their share." : "Give the deductor a declaration with the other owner’s name, address, PAN and the reason.");
      todo.push("Keep the invoice, contract or interest statement that shows the dates.");

      if (ys.some(function (y) { return y < NEW; }) || dy < NEW) notes.push("Tax years before 2026-27 fall under the 1961 Act. This page uses the 2026 rules throughout. The earlier rule is understood to work the same way, but check it for that year.");
      if (basis === "acc" || basis === "cash") notes.push("Use the accounting method you follow regularly. You can’t choose it for one payment to suit the TDS.");
      if (basis === "sale") notes.push("TDS on an advance for a sale waits for the year of transfer, because the gain is taxed then.");
      if (oth) notes.push("Under the rules for 2026-27, an owner whose income had TDS cut on someone else’s PAN can’t use ITR-1.");
      if (later) notes.push("If the return form for " + dn + " has no place to carry TDS forward, keep the note below and ask a professional before you file.");

      var note = ["TDS of " + M(tds) + " was cut on " + P.day(v.dd) + " and appears in Form 26AS for tax year " + dn + ".",
        "The income of " + M(total) + " is counted " + { acc: "when earned or due (mercantile accounts)", cash: "when received (cash accounts)", sal: "when due or paid, whichever is first (salary)", sale: "on the date of transfer" }[basis] + "."].concat(lines);
      if (wait) note.push("Income of " + M(wait) + " is not taxed yet; its TDS of " + M(cr[cr.length - 1]) + " is carried forward.");
      if (oth) note.push("My share of the income is " + mine + "%.");
      note.push("Credit is claimed under rule 203(5) and (6) of the Income-tax Rules, 2026.");
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"),
        rows: [["TDS cut", tds], ["Credit for " + dn, now], ["Credit for a later year", later], ["Credit for an earlier year", early]].concat(oth ? [["Your part, all years", my], ["Other owners’ part", tds - my]] : []),
        table: { head: head, rows: trows }, notes: notes,
        html: '<p><b>Note to keep with your return</b></p><ul class="ty-n"><li>' + note.join("</li><li>") + "</li></ul>",
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { shown: dy, now: now, later: later, earlier: early, mine: my, others: tds - my, by: early ? (dy + 3) * 10000 + 331 : 0 },
        text: T.strip(verdict) + ". " + T.strip(sub) + "\n" + T.strip(note.join(" ")),
        csv: [["Item", "Value"], ["TDS cut", tds], head].concat(trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
