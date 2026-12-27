/* Rent and bills between flatmates: each person's fair share, and the payments that settle up.
   Results say "Person 1", never a name: names are put on the page alone, through TB.labelSwap (label-swap.js), so they
   are not in what is saved, linked, copied or downloaded. Whole rupees throughout; shares always add up to the bill. */
(function () {
  var T = TB.T, M = T.money;
  var pos = function (x) { return Math.max(0, +x || 0); };
  var stop = function (t) { return { empty: true, emptySub: t }; };
  var sum = function (a) { return a.reduce(function (x, y) { return x + y; }, 0); };
  var P = function (k) { return "Person " + (k + 1); };

  // total shared by weight in whole rupees; the odd rupees go to the largest fractions, so the parts add up to total.
  function split(total, w) {
    var W = sum(w), raw = w.map(function (x) { return total * x / W; }), out = raw.map(function (x) { return Math.floor(x + 1e-9); });
    var left = Math.round(total - sum(out));
    raw.map(function (x, k) { return [x - out[k], k]; }).sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; })
      .slice(0, left).forEach(function (x) { out[x[1]] += 1; });
    return out;
  }
  // bal: paid less share. The one who owes most pays the one who is owed most, until all are at zero.
  function settle(bal) {
    var b = bal.slice(), out = [];
    for (var guard = 0; guard < 100; guard++) {
      var hi = 0, lo = 0;
      b.forEach(function (x, k) { if (x > b[hi]) hi = k; if (x < b[lo]) lo = k; });
      var amt = Math.min(b[hi], -b[lo]);
      if (!(amt > 0)) break;
      b[hi] -= amt; b[lo] += amt; out.push({ from: lo, to: hi, amt: amt });
    }
    return out;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, rent = Math.round(pos(v.rent)), use = Math.round(pos(v.use)), fix = Math.round(pos(v.fix)), total = rent + use + fix;
      if (!total) return stop("Enter the rent or a bill, then a row for each person.");
      var ps = T.list(v, "pp"), n = ps.length, mode = v.how || "size", md = g.mdays ? v.mdays : 30, com = pos(v.common);
      if (!(md >= 1 && md <= 366)) return stop("Check the days in the period: enter 1 to 366, such as 30.");
      if (com > 100) return stop("Check the part of the rent for shared rooms: enter 0 to 100 per cent.");
      var days = ps.map(function (p) { return g["days_" + p._i] ? pos(p.days) : md; }), size = ps.map(function (p) { return pos(p.size); }), paid = ps.map(function (p) { return Math.round(pos(p.paid)); });
      for (var k = 0; k < n; k++) if (days[k] > md) return stop("Check " + P(k) + ": days stayed can’t be more than the " + md + " days in the period.");
      if (rent && mode !== "eq") {
        var no = size.findIndex(function (s) { return !s; });
        if (no >= 0) return stop("Enter the room size for " + P(no) + ", or choose to split the rent equally.");
      }
      if (!sum(days) && (use || (rent && mode === "both"))) return stop("Enter the days stayed for at least one person: nobody is shown as staying.");

      var one = ps.map(function () { return 1; }), both = mode === "both";
      var comAmt = mode === "eq" ? 0 : Math.round(rent * com / 100);
      var zero = ps.map(function () { return 0; });
      var rRoom = !rent ? zero : split(rent - comAmt, mode === "eq" ? one : size.map(function (s, k) { return both ? s * days[k] : s; }));
      var rCom = comAmt ? split(comAmt, both ? days : one) : zero;
      var sUse = use ? split(use, days) : zero, sFix = fix ? split(fix, one) : zero;
      var share = ps.map(function (p, k) { return rRoom[k] + rCom[k] + sUse[k] + sFix[k]; });
      var got = sum(paid), due = total - got;
      if (due < 0) return stop("Check the amounts paid: together they are " + M(got) + ", more than the " + M(total) + " of rent and bills. Add the missing bill, or lower what someone paid.");

      // Anything not paid yet is owed to the landlord or the biller: one more place for money to go.
      var bal = ps.map(function (p, k) { return paid[k] - share[k]; });
      var pay = settle(bal.concat([due])), to = function (x) { return x === n ? "Rent or bills still unpaid" : P(x); };
      var say = function (x) { return P(x.from) + " pays " + (x.to === n ? "the unpaid bills" : P(x.to)) + " " + M(x.amt); };
      var verdict, sub;
      if (!got) {
        verdict = n <= 3 ? "Fair shares: " + share.map(function (s, k) { return P(k) + " <em>" + M(s) + "</em>"; }).join(", ") : "Fair shares run from <em>" + M(Math.min.apply(null, share)) + "</em> to <em>" + M(Math.max.apply(null, share)) + "</em>";
        sub = "Nothing is marked as paid yet. Enter what each person has paid to see who pays whom.";
      } else if (!pay.length) {
        verdict = "<em>All settled</em>: nobody owes anything";
        sub = "Each person has paid exactly their share of " + M(total) + ".";
      } else {
        verdict = pay.length <= 2 ? "<em>" + pay.map(say).join("</em>, and <em>") + "</em>" : "<em>" + pay.length + " payments</em> settle everything";
        sub = (pay.length > 2 ? "They are listed below. " : "") + (due ? M(due) + " of the rent and bills is not paid yet, so part of this goes to the landlord or the biller." : "After that, everyone has paid their fair share of " + M(total) + ".");
      }

      var head = ["", "Rent", "Bills by days", "Bills split equally", "Fair share", "Paid", "Balance"];
      var bl = function (b) { return b > 0 ? "Gets " + M(b) : b < 0 ? "Pays " + M(-b) : "Settled"; };
      var rows = ps.map(function (p, k) { return [P(k), rRoom[k] + rCom[k], sUse[k], sFix[k], share[k], paid[k], bl(bal[k])]; });
      var foot = ["Total", rent, use, fix, total, got, due ? M(due) + " unpaid" : ""];
      var ptab = { head: ["Who pays", "To", "Amount"], rows: pay.map(function (x) { return [P(x.from), to(x.to), x.amt]; }) };

      var work = [];
      ps.forEach(function (p, k) {
        var how = [];
        if (rent) how.push("rent " + M(rRoom[k] + rCom[k]) + (mode === "eq" ? " (equal)" : " (room " + size[k] + " of " + sum(size) + " sq ft" + (both ? ", " + days[k] + " days" : "") + (comAmt ? ", plus " + M(rCom[k]) + " for shared rooms" : "") + ")"));
        if (use) how.push("bills by days " + M(sUse[k]) + " (" + days[k] + " of " + sum(days) + " days)");
        if (fix) how.push("equal bills " + M(sFix[k]));
        work.push([P(k) + ": fair share", how.join(" + "), share[k]]);
      });
      if (got) ps.forEach(function (p, k) { work.push([P(k) + ": balance", M(paid[k]) + " paid, share " + M(share[k]), bl(bal[k])]); });

      var csv = [head].concat(rows, [foot]);
      if (pay.length) csv = csv.concat([[], ptab.head], ptab.rows);
      return {
        verdict: verdict, sub: sub,
        table: got && pay.length ? ptab : null,
        html: "<h3>Each person’s share</h3>" + T.table({ head: head, rows: rows, foot: foot }),
        work: work,
        notes: ["Shares are in whole rupees and always add up to the bill, so one person may carry an odd rupee.",
          "Names show only on this page. Links, saved figures, copied text and downloads use a number for each person instead."],
        n: { people: n, total: total, share: share, bal: bal, due: due, count: pay.length, from: pay.map(function (x) { return x.from + 1; }), to: pay.map(function (x) { return x.to === n ? 0 : x.to + 1; }), amt: pay.map(function (x) { return x.amt; }) },
        csv: csv
      };
    },
    render: function (r, v) { TB.labelSwap("Person", T.list(v, "pp").map(function (p) { return p.nm; })); }
  });
})();
