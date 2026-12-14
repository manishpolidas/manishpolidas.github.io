/* Vehicle loan offer comparison: up to four offers side by side, with the effective yearly cost worked out from the
   actual cash flows (what you receive against every payment), so flat rates, fees and forgone discounts all count. */
(function () {
  var T = TB.T, L = TB.loan, V = TB.vm, rt = V.pct;
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var E = function (m) { return { empty: true, emptySub: m }; };
  var IDS = ["a", "b", "c", "d"];

  // One offer: its loan, EMI, and the cash flows from your side (flows[0] is what the loan nets you today).
  function offer(v, p, i, maxDisc, hold, gst) {
    var rate = v[p + "_rate"], n = Math.round(v[p + "_ten"] || 0);
    var flat = v[p + "_rt"] === "flat", disc = v[p + "_disc"] || 0, pf = v[p + "_pf"] || 0, df = v[p + "_df"] || 0;
    var ins = v[p + "_ins"] || 0, insFin = v[p + "_insm"] === "paid" ? 0 : ins, insPaid = ins - insFin, pc = (v[p + "_pc"] || 0) / 100;
    var loan = v.price - disc - (v.down || 0) + insFin;
    if (!(loan > 0)) return { bad: "the loan comes to nothing or less: the discount and down payment cover the price" };
    var emi = flat ? (loan + loan * rate / 100 * n / 12) / n : L.emi(loan, rate, n);
    var rl = V.irr([loan].concat(new Array(n).fill(-emi)));       // the loan's own monthly rate, before fees
    if (rl == null) rl = 0;
    var H = hold && hold < n ? hold : n, owedH = H < n ? V.owed(emi, rl, n, H) : 0, charge = H < n ? owedH * pc * (1 + gst / 100) : 0;
    var flows = [v.price - maxDisc - (v.down || 0) + insFin - pf - df];
    for (var k = 1; k <= H; k++) flows.push(-emi - (k === H ? owedH + charge : 0));
    var r = V.irr(flows);
    var paid = emi * H + owedH + charge;
    var outgo = (v.down || 0) + pf + df + insPaid + paid;
    return { name: v[p + "_name"] || "Offer " + (i + 1), flat: flat, rate: rate, n: n, H: H, loan: loan, emi: emi, rl: rl, disc: disc, pf: pf, df: df, ins: ins, insPaid: insPaid,
      charge: charge, owedH: owedH, apr: r == null ? null : V.yearly(r) * 100, nom: r == null ? null : r * 1200, outgo: outgo, paid: paid,
      interest: outgo - (v.price - disc) - ins, forgone: maxDisc - disc };
  }

  TB.tool({
    calc: function (v) {
      if (!v.price) return E("Enter the price you pay for the vehicle, then the rate and tenure of at least two offers.");
      var used = IDS.filter(function (p) { return v._given[p + "_rate"] && v[p + "_ten"]; });
      if (used.length < 2) return E("Enter the rate and tenure (in months) for at least two offers to compare them.");
      var bad = used.filter(function (p) { return v[p + "_rate"] > 50 || v[p + "_ten"] > 240 || v[p + "_ten"] < 2; });
      if (bad.length) return E("Check offer " + (IDS.indexOf(bad[0]) + 1) + ": the rate is a yearly per cent, such as 9, and the tenure is 2 to 240 months.");
      var gst = v._given.gst ? v.gst : 18, hold = v._given.hold ? Math.round(v.hold) : 0;
      var maxDisc = Math.max.apply(null, used.map(function (p) { return v[p + "_disc"] || 0; }));
      var os = used.map(function (p) { return offer(v, p, IDS.indexOf(p), maxDisc, hold, gst); });
      var broken = os.filter(function (o) { return o.bad; });
      if (broken.length) return E("An offer’s " + broken[0].bad + ".");
      if (os.some(function (o) { return o.apr == null; })) return E("An offer’s cash flows don’t give a yearly cost: check the amounts and tenures.");

      var byApr = os.slice().sort(function (a, b) { return a.apr - b.apr; }), byOut = os.slice().sort(function (a, b) { return a.outgo - b.outgo; });
      var best = byApr[0], cheap = byOut[0];
      var gapApr = byApr[1].apr - best.apr;
      var tie = byApr.filter(function (o) { return Math.abs(o.apr - best.apr) < 0.00005 && Math.abs(o.outgo - best.outgo) < 1; });
      var verdict = "<em>" + best.name + "</em> is the cheapest at " + rt(best.apr) + " a year";
      var sub = cheap === best ? "It also has the lowest total outgo, " + T.money(cheap.outgo) + "." :
        "But " + cheap.name + " has the lowest total outgo, " + T.money(cheap.outgo) + ": a shorter tenure or a bigger discount can win on rupees even at a higher yearly cost.";
      if (tie.length > 1) { var nm = tie.map(function (o) { return o.name; }); verdict = (nm.length > 2 ? nm.slice(0, -1).join(", ") + " and " + nm[nm.length - 1] : nm.join(" and ")) + " <em>cost the same</em>: " + rt(best.apr) + " a year";
        sub = "Their yearly cost and total outgo match, so choose on service, prepayment terms or anything else that matters to you."; }
      var spread = byOut[os.length - 1].outgo - cheap.outgo;

      var cols = os.map(function (o) { return o.name; });
      var head = [""].concat(cols);
      var row = function (label, fn) { return [label].concat(os.map(fn)); };
      var tbl = [
        row("Rate", function (o) { return rt(o.rate) + (o.flat ? " flat" : " reducing"); }),
        row("Tenure, months", function (o) { return String(o.n); }),
        row("Loan amount", function (o) { return o.loan; }),
        row("EMI", function (o) { return o.emi; }),
        row("Processing and documentation fees", function (o) { return o.pf + o.df; }),
        row("Insurance bundled in", function (o) { return o.ins ? o.ins : "None"; }),
        row("Discount with this offer", function (o) { return o.disc; }),
        row("Forgone discount against the best offer", function (o) { return o.forgone; }),
        row("Interest, fees and charges", function (o) { return o.interest; }),
        row("Total outgo", function (o) { return o.outgo; }),
        row("Effective yearly cost", function (o) { return rt(o.apr); }),
        row("Same, as a monthly-compounded rate", function (o) { return rt(o.nom); })
      ];
      tbl.forEach(function (r) { var i = r[0] === "Total outgo" ? cheap : r[0] === "Effective yearly cost" ? best : null; if (i) r[os.indexOf(i) + 1] = "<b>" + T.val(r[os.indexOf(i) + 1]) + "</b>"; });
      var tableT = { head: head, rows: tbl };

      // Loan left at each year end, and paid in the year.
      var ny = Math.max.apply(null, os.map(function (o) { return Math.ceil(o.H / 12); })), yr = [], yh = [""];
      os.forEach(function (o) { yh.push(o.name + ": paid", o.name + ": left"); });
      var tot = os.map(function () { return 0; });
      for (var y = 1; y <= ny; y++) {
        var cells = ["Year " + y];
        os.forEach(function (o, i) {
          var a = Math.min(o.H, 12 * (y - 1)), b = Math.min(o.H, 12 * y);
          var paid = (b - a) * o.emi + (b === o.H && b > a ? o.owedH + o.charge : 0);
          tot[i] += paid;
          cells.push(b > a ? paid : "", b > a ? (b === o.H ? 0 : V.owed(o.emi, o.rl, o.n, b)) : "");
        });
        yr.push(cells);
      }
      var yf = ["Total"]; tot.forEach(function (t) { yf.push(t, ""); });
      var yearT = T.table({ head: yh, rows: yr, foot: yf });

      var zero = os.filter(function (o) { return o.rate === 0 && o.forgone > 0; });
      var notes = [];
      zero.forEach(function (o) {
        notes.push("<b>" + o.name + " is “0%” but costs " + rt(o.apr) + " a year.</b> It gives up " + T.money(o.forgone) + " of discount that another offer gives, and that is interest in another form: you borrow " +
          T.money(o.loan) + " for a vehicle you could have had for " + T.money(o.loan - o.forgone) + " borrowed.");
      });
      notes.push("The effective yearly cost is the rate at which what the loan nets you today (the price after the best discount, less your down payment, any financed insurance, less the fees) equals every payment you make. It counts flat rates, fees, financed insurance and a forgone discount as cost, which the quoted rate alone does not.");
      notes.push("Fees, prepayment charges, bundled insurance and discount terms differ by lender and by day: take them from each offer’s sanction letter. A flat rate charges interest on the original loan for the whole tenure, so its reducing-rate equivalent is much higher than the quoted figure.");
      notes.push("Insurance is a cost only if you wouldn’t buy it anyway: enter the same premium in every offer if you would, or only the extra over what you’d pay elsewhere. We count it in total outgo but not in the cost of credit.");
      notes.push("Work out each loan on its own: " + link("vehicle-loan-emi-calculator", "EMI calculator") + ", " + link("flat-vs-reducing-rate-calculator", "flat versus reducing rate") + ". Already have a loan? See the " + link("vehicle-loan-balance-transfer-calculator", "balance transfer calculator") + ".");

      var work = [];
      os.forEach(function (o) {
        work.push([o.name + ": the loan", T.money(v.price) + " price, less " + T.money(o.disc) + " discount, less " + T.money(v.down || 0) + " down payment" + (o.ins && o.ins !== o.insPaid ? ", plus " + T.money(o.ins - o.insPaid) + " financed insurance" : ""), o.loan]);
        work.push([o.name + ": the EMI", o.flat ? "Flat: (loan + loan × " + rt(o.rate) + " × " + o.n + "/12 years) ÷ " + o.n + " months" : "Reducing balance: the standard EMI formula at " + rt(o.rate) + " over " + o.n + " months", o.emi]);
        work.push([o.name + ": the effective cost", "Rate that equates " + T.money(v.price - maxDisc - (v.down || 0) + (o.ins - o.insPaid) - o.pf - o.df) + " received today with " + o.H + " EMIs" + (o.H < o.n ? " and the payoff at month " + o.H : ""), rt(o.apr) + " a year"]);
      });

      var csv = [head].concat(tbl.map(function (r) { return r.map(function (c) { return typeof c === "number" ? Math.round(c) : T.strip(String(c)); }); }));
      csv.push([], yh);
      yr.forEach(function (r) { csv.push(r.map(function (c) { return typeof c === "number" ? Math.round(c) : c; })); });
      return {
        verdict: verdict, sub: sub,
        rows: [["Cheapest by effective yearly cost", best.name], ["Lowest total outgo", cheap.name], ["Gap in total outgo, dearest to cheapest", spread],
          ["Next cheapest is", byApr[1].name + ", " + rt(gapApr) + " a year more"]],
        hint: "<b>Compare the yearly cost, not the quoted rate.</b> " + (hold ? "These figures assume you close the loan after month " + hold + "." : "These figures assume you keep each loan to its end.") +
          " Enter a closing month to see prepayment charges in the cost.",
        table: tableT,
        html: "<h3>Year by year</h3>" + yearT,
        work: work, notes: notes,
        n: { best: IDS.indexOf(used[os.indexOf(best)]) + 1, cheap: IDS.indexOf(used[os.indexOf(cheap)]) + 1, count: os.length,
          apr: os.map(function (o) { return Math.round(o.apr * 100) / 100; }), emi: os.map(function (o) { return Math.round(o.emi); }), outgo: os.map(function (o) { return Math.round(o.outgo); }),
          loan: os.map(function (o) { return Math.round(o.loan); }), interest: os.map(function (o) { return Math.round(o.interest); }), spread: Math.round(spread) },
        share: "Cheapest vehicle loan offer: " + best.name + " at " + rt(best.apr) + " a year effective.",
        csv: csv
      };
    }
  });
})();
