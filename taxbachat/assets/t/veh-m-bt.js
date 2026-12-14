/* Vehicle loan balance transfer calculator: moving what you owe to a new lender, and whether the saving beats the costs.
   Loan sums in loan-lib.js, shared helpers in veh-m-lib.js. */
(function () {
  var T = TB.T, L = TB.loan, rt = TB.vm.pct;
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var E = function (m) { return { empty: true, emptySub: m }; };

  // The whole move for one new rate: EMIs, costs, total saving and the month the saving has paid the costs back.
  function move(o, nr) {
    var g = 1 + o.gst / 100;
    var fc = o.out * o.fc / 100 * g, pf = o.out * o.pf / 100 * g, costs = fc + pf + o.oth;
    var Pn = o.out + (o.added ? costs : 0), upfront = o.added ? 0 : costs;
    var e0 = L.emi(o.out, o.rate, o.left), e1 = L.emi(Pn, nr, o.nn), e1s = L.emi(Pn, nr, o.left);
    var totalOld = e0 * o.left, totalNew = e1 * o.nn + upfront, saving = totalOld - totalNew;
    var horizon = Math.max(o.left, o.nn), cum = 0, lastBelow = 0;
    for (var m = 1; m <= horizon; m++) {
      cum += (m <= o.left ? e0 : 0) - (m <= o.nn ? e1 : 0);
      if (cum - upfront < -0.005) lastBelow = m;
    }
    var be = saving > 0 && lastBelow < horizon ? lastBelow + 1 : null;
    return { fc: fc, pf: pf, costs: costs, Pn: Pn, upfront: upfront, e0: e0, e1: e1, e1s: e1s, totalOld: totalOld, totalNew: totalNew, saving: saving, be: be };
  }

  TB.tool({
    calc: function (v) {
      if (!v.out) return E("Enter what you still owe, the months left and your current rate, then the new offer.");
      if (!v._given.rate) return E("Enter your current interest rate, such as 11.");
      var left = Math.round(v.left || 0);
      if (left < 2 || left > 240) return E("Enter the months left on your loan, between 2 and 240.");
      if (!v._given.nrate) return E("Enter the new lender’s rate, such as 9.5.");
      if (v.rate > 50 || v.nrate > 50) return E("A rate looks too high: enter the yearly rate in per cent, such as 9.5.");
      var nn = v.nten ? Math.round(v.nten) : left;
      if (nn < 2 || nn > 240) return E("Enter the new loan’s tenure in months, between 2 and 240, or leave it blank to keep the months left.");
      if (v.pf > 10 || v.fc > 20) return E("A charge looks too high: enter processing fee and foreclosure charge as a percentage, such as 1 or 3.");
      var o = { out: v.out, rate: v.rate, left: left, nn: nn, pf: v.pf || 0, fc: v.fc || 0, oth: v.oth || 0, gst: v._given.gst ? v.gst : 18, added: v.fin === "added" };
      var r = move(o, v.nrate), longer = nn > left;

      // The rate gap needed: the most the new rate can be, with these costs and tenure, for the move to save anything.
      var need = null;
      if (move(o, 0).saving > 0) {
        var lo = 0, hi = o.rate;
        if (move(o, hi).saving > 0) need = 0;
        else { for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if (move(o, mid).saving > 0) lo = mid; else hi = mid; } need = o.rate - lo; }
      }
      var gaps = [0.25, 0.5, 0.75, 1, 1.5, 2, 3];
      var sens = gaps.map(function (d) {
        var nr = Math.max(0, o.rate - d), x = move(o, nr);
        return { cls: x.saving > 0 ? "" : "mu", cells: [rt(d) + " lower (" + rt(nr) + ")", x.e0 - x.e1, x.saving, x.be ? "Month " + x.be : "Never", x.saving > 0 ? "Worth it" : "Not worth it"] };
      });
      var sh = ["New rate", "Monthly saving", "Total saving", "Break-even", "Verdict"];
      var sensT = T.table({ head: sh, rows: sens });

      // Year by year, old loan against new.
      var s0 = L.schedule({ P: o.out, pct: o.rate, n: left }), s1 = L.schedule({ P: r.Pn, pct: v.nrate, n: nn });
      var y0 = L.years(s0.rows), y1 = L.years(s1.rows), ny = Math.max(y0.length, y1.length), rows = [];
      for (var y = 0; y < ny; y++) {
        var a = y0[y], b = y1[y];
        rows.push([ "Year " + (y + 1), a ? a.paid : "", a ? a.interest : "", a ? a.close : "", b ? b.paid : "", b ? b.interest : "", b ? b.close : ""]);
      }
      var head = ["Year", "Paid, old loan", "Interest, old", "Left, old", "Paid, new loan", "Interest, new", "Left, new"];
      var foot = ["Total", s0.paid, s0.interest, "", s1.paid, s1.interest, ""];

      var win = r.saving > 0, mon = r.e0 - r.e1, same = r.e0 - r.e1s;
      var verdict = win ? "Moving saves <em>" + T.money(r.saving) + "</em> over the loan" : "Moving costs <em>" + T.money(-r.saving) + "</em> more than staying";
      var sub = win ? "The saving has paid back the " + T.money(r.costs) + " of costs by month " + r.be + "." :
        r.saving === 0 ? "No difference." : "The costs of " + T.money(r.costs) + " or the longer tenure outweigh the lower rate.";
      var hint = "";
      if (longer) hint = "<b>A lower EMI is not a saving.</b> The new loan runs " + L.span(nn - left) + " longer, which lowers the EMI to " + T.money(r.e1) +
        " but means more months of interest. At the same " + left + " months the EMI would be " + T.money(r.e1s) + " (" + T.money(same) + " a month less than now). Judge the move by the total saving, " + T.money(r.saving) + ".";
      else if (mon > 0 && !win) hint = "<b>The EMI is lower but the move still loses.</b> Costs of " + T.money(r.costs) + " are more than the " + T.money(r.totalOld - r.e1 * nn) + " the lower rate saves.";
      else hint = "<b>A lower EMI is not by itself a saving.</b> Check the total: a longer tenure can lower the EMI and still cost more.";
      if (need != null) hint += " With these costs and this tenure, the new rate must be about <b>" + rt(need) + " lower</b> than your " + rt(o.rate) + " for the move to save anything.";

      var work = [
        ["Your EMI now", T.money(o.out) + " over " + left + " months at " + rt(o.rate) + ": the standard EMI formula", r.e0],
        ["What you would still pay", "Your EMI times " + left + " months", r.totalOld],
        ["Foreclosure charge on the old loan", rt(o.fc) + " of " + T.money(o.out) + ", plus GST at " + rt(o.gst) + " (your inputs: check your loan agreement)", r.fc],
        ["Processing fee on the new loan", rt(o.pf) + " of " + T.money(o.out) + ", plus GST at " + rt(o.gst), r.pf],
        ["Other costs", "Valuation, stamping, papers and the like", o.oth],
        ["Costs, " + (o.added ? "added to the new loan" : "paid now"), "", r.costs],
        ["New loan", T.money(r.Pn) + " over " + nn + " months at " + rt(v.nrate), r.e1],
        ["What you would pay", "New EMI times " + nn + " months" + (o.added ? "" : ", plus the costs paid now"), r.totalNew],
        ["Total saving", "What you would still pay, less what you would pay", r.saving]
      ];
      var notes = [
        "Foreclosure charges, processing fees and other costs are set by the lenders: check your loan agreement and the new offer’s sanction letter. The percentages and GST here are your inputs, not rates we know.",
        "We treat both rates as fixed for the rest of the loan, and ignore the value of money over time: a saving later is worth a little less than a saving now.",
        "Some lenders do not refinance older vehicles or small balances. If yours won’t, " + link("vehicle-loan-prepayment-calculator", "prepaying") + " from savings may be the other way to cut interest.",
        "Compare more than one new offer in the " + link("vehicle-loan-offer-comparison", "vehicle loan offer comparison") + "."
      ];
      var csv = [head].concat(rows.map(function (q) { return q.map(function (c) { return typeof c === "number" ? Math.round(c) : c; }); }));
      csv.push([], sh);
      sens.forEach(function (q) { csv.push(q.cells.map(function (c) { return typeof c === "number" ? Math.round(c) : c; })); });

      return {
        verdict: verdict, sub: sub,
        cmp: [
          { label: "Stay: what you pay", value: r.totalOld, win: !win, rows: [["EMI", r.e0], ["Months", String(left)]] },
          { label: "Move: what you pay", value: r.totalNew, win: win, rows: [["EMI", r.e1], ["Months", String(nn)]] }
        ],
        rows: [
          ["Monthly saving (EMI now less new EMI)", mon],
          ["Monthly saving at the same tenure", same],
          ["Costs of moving", r.costs],
          ["Total saving", r.saving],
          ["Break-even", win ? "Month " + r.be : "Never"],
          ["Rate gap needed to make it worth it", need == null ? "None at these costs" : rt(need)]
        ],
        hint: hint,
        table: { head: head, rows: rows, foot: foot },
        html: "<h3>How much lower must the new rate be?</h3>" + sensT,
        work: work, notes: notes,
        n: { e0: Math.round(r.e0), e1: Math.round(r.e1), e1s: Math.round(r.e1s), costs: Math.round(r.costs), fc: Math.round(r.fc), pf: Math.round(r.pf),
          totalOld: Math.round(r.totalOld), totalNew: Math.round(r.totalNew), saving: Math.round(r.saving), monthly: Math.round(mon), be: r.be == null ? -1 : r.be,
          need: need == null ? -1 : Math.round(need * 100) / 100, sens: sens.map(function (q) { return Math.round(q.cells[2]); }) },
        share: "Moving my vehicle loan " + (win ? "saves " + T.money(r.saving) : "does not pay") + " after costs.",
        csv: csv
      };
    }
  });
})();
