/* Marginal relief: the new-regime rebate just above ₹12 lakh and the surcharge lines at ₹50 lakh, ₹1 crore, ₹2 crore (and ₹5 crore, old regime). */
(function () {
  var T = TB.T, S = TB.struct, money = T.money;
  var K = function (n) { return Math.round(n); };

  // The rebate limit follows the tax year picked in the header: 12 lakh from 2025-26, 7 lakh before.
  function rebateTh() { return TB.tax.rebateFor().upto; }
  function lk(th) { return "₹" + (th >= 1e7 ? +(th / 1e7).toFixed(2) + " crore" : +(th / 1e5).toFixed(2) + " lakh"); }
  var ZONES = {
    get "new"() {
      var t = rebateTh();
      return [{ th: t, kind: "rebate", name: "the " + lk(t) + " rebate" }, { th: 5e6, kind: "sur", name: "the ₹50 lakh surcharge line" },
        { th: 1e7, kind: "sur", name: "the ₹1 crore surcharge line" }, { th: 2e7, kind: "sur", name: "the ₹2 crore surcharge line" }];
    },
    old: [{ th: 5e6, kind: "sur", name: "the ₹50 lakh surcharge line" }, { th: 1e7, kind: "sur", name: "the ₹1 crore surcharge line" },
      { th: 2e7, kind: "sur", name: "the ₹2 crore surcharge line" }, { th: 5e7, kind: "sur", name: "the ₹5 crore surcharge line" }]
  };

  function comp(rg, x) { return TB.tax.compute({ regime: rg, other: x, std: 0 }); }
  // Tax if there were no marginal relief at all: above the line, the full surcharge or no rebate.
  function noRelief(rg, th, x) {
    var c = comp(rg, x);
    return x <= th ? c.total : Math.round((c.slabTax + c.surcharge) * 1.04);
  }
  function reliefAt(rg, z, x) { return noRelief(rg, z.th, x) - comp(rg, x).total; }
  // Where relief stops: the first income at which it is under a rupee.
  function endOf(rg, z) {
    if (z.kind === "rebate") {   // where the slab tax stops being more than the income above the limit
      var a = z.th, b = z.th * 1.5;
      for (var j = 0; j < 60; j++) { var m = (a + b) / 2; if (comp(rg, m).slabTax > m - z.th) a = m; else b = m; }
      return b;
    }
    var lo = z.th, hi = z.th * 1.3;
    for (var i = 0; i < 60; i++) { var mid = (lo + hi) / 2; if (comp(rg, mid).relief >= 1) lo = mid; else hi = mid; }
    return hi;
  }

  function chart(rg, z, end, x) {
    var W = 360, H = 200, L = 52, R = 10, Tp = 12, B = 34;
    var span = end - z.th, lo = z.th - span * 0.3, hi = end + span * 0.4, N = 80, a = [], b = [], max = 0;
    for (var i = 0; i <= N; i++) {
      var xx = lo + (hi - lo) * i / N, n1 = noRelief(rg, z.th, xx), n2 = comp(rg, xx).total;
      a.push([xx, n1]); b.push([xx, n2]); max = Math.max(max, n1, n2);
    }
    // Add the jump at the line so the dashed line shows the cliff.
    var sx = function (u) { return L + (W - L - R) * (u - lo) / (hi - lo); };
    var sy = function (u) { return H - B - (H - B - Tp) * (max ? u / max : 0); };
    var path = function (pts) { return pts.map(function (p, k) { return (k ? "L" : "M") + sx(p[0]).toFixed(1) + " " + sy(p[1]).toFixed(1); }).join(""); };
    var tick = function (u, label, anchor) {
      return '<line x1="' + sx(u).toFixed(1) + '" x2="' + sx(u).toFixed(1) + '" y1="' + (H - B) + '" y2="' + (H - B + 4) + '" class="struct-ax"/>' +
        '<text x="' + sx(u).toFixed(1) + '" y="' + (H - B + 16) + '" text-anchor="' + (anchor || "middle") + '" class="struct-tx">' + label + "</text>";
    };
    var lk = function (u) { return u >= 1e7 ? "₹" + (+(u / 1e7).toFixed(2)) + " cr" : "₹" + (+(u / 1e5).toFixed(2)) + " L"; };
    var right = x > (lo + hi) / 2;
    var mark = x >= lo && x <= hi ? '<line x1="' + sx(x).toFixed(1) + '" x2="' + sx(x).toFixed(1) + '" y1="' + Tp + '" y2="' + (H - B) + '" class="struct-mk"/>' +
      '<text x="' + (sx(x) + (right ? -4 : 4)).toFixed(1) + '" y="' + (Tp + 9) + '" text-anchor="' + (right ? "end" : "start") + '" class="struct-tx">You</text>' : "";
    return '<svg class="struct-svg" viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Tax with and without marginal relief near ' + lk(z.th) + '">' +
      '<line x1="' + L + '" x2="' + L + '" y1="' + Tp + '" y2="' + (H - B) + '" class="struct-ax"/><line x1="' + L + '" x2="' + (W - R) + '" y1="' + (H - B) + '" y2="' + (H - B) + '" class="struct-ax"/>' +
      '<text x="' + (L - 5) + '" y="' + (Tp + 4) + '" text-anchor="end" class="struct-tx">' + T.lakh(max) + '</text><text x="' + (L - 5) + '" y="' + (H - B + 4) + '" text-anchor="end" class="struct-tx">₹0</text>' +
      '<path d="' + path(a) + '" class="struct-l1"/><path d="' + path(b) + '" class="struct-l2"/>' + mark +
      tick(z.th, lk(z.th), "middle") + tick(end, lk(end), "middle") +
      '<text x="' + (W - R) + '" y="' + (H - 4) + '" text-anchor="end" class="struct-tx">Taxable income</text></svg>' +
      '<p class="struct-key"><span class="struct-k1">Dashed: tax if there were no relief</span><span class="struct-k2">Solid: your tax with relief</span></p>';
  }

  TB.tool({
    calc: function (v) {
      var rg = v.regime === "old" ? "old" : "new", sal = v.kind === "sal";
      if (!v.inc) return { empty: true, emptySub: sal ? "Enter your gross salary for the year." : "Enter your taxable income, the amount after deductions." };
      var std = sal ? Math.min(v.inc, S.STD[rg]) : 0, ded = sal ? v.ded : 0;
      var ti = Math.max(0, v.inc - std - ded);
      var r = comp(rg, ti);
      var zs = ZONES[rg].map(function (z) { return Object.assign({ end: endOf(rg, z) }, z); });
      var inZone = null;
      zs.forEach(function (z) { if (ti > z.th && ti < z.end) inZone = z; });
      var without = inZone ? noRelief(rg, inZone.th, ti) : r.total, relief = without - r.total;
      var near = inZone || zs.filter(function (z) { return ti <= z.th; })[0] || zs[zs.length - 1];

      var verdict, sub, hint = "";
      var next = TB.tax.marginal({ regime: rg, other: ti, std: 0 }, 10000);
      if (inZone) {
        verdict = "Marginal relief cuts your tax by <em>" + money(relief) + "</em>";
        sub = "Without relief you would pay " + money(without) + "; with it, " + money(r.total) + ". Relief fades out at " + T.lakh(K(inZone.end)) + " of taxable income.";
        var cut = K(ti - inZone.th), saveTo = r.total - comp(rg, inZone.th).total;
        hint = "<b>In this band, extra pay is taxed at about " + T.pct(next, 0) + ".</b> Cutting " + money(cut) + " of taxable income, to " + money(inZone.th) + ", would save " + money(saveTo) + " of tax. " +
          (rg === "new" ? "Employer NPS comes off in the new regime: " + money(cut) + " needs basic pay of at least " + money(Math.ceil(cut / 0.14)) + " a year. Meal cards (up to ₹200 a meal) and other tax-free pay also lower it."
            : "In the old regime, employer NPS (10% of basic), 80C, 80D and the other deductions lower it.");
      } else if (rg === "new" && ti <= zs[0].th) {
        verdict = "No tax: the rebate covers <em>" + money(r.slabTax) + "</em>";
        sub = ti ? "Taxable income of " + money(ti) + " is at or under " + lk(zs[0].th) + ", so a resident pays nothing. Relief starts above " + lk(zs[0].th) + " and runs out at " + T.lakh(K(zs[0].end)) + "." : "No income taxed.";
        if (ti) hint = "<b>You have " + money(zs[0].th - ti) + " of room</b> before the rebate stops covering your tax.";
      } else if (rg === "old" && ti <= TB.tax.L.rebateOld) {
        var oldUpto = TB.tax.L.rebateOld;
        verdict = "No tax after the old-regime rebate";
        sub = "The rebate takes off up to " + money(TB.tax.L.rebateOldMax) + " for taxable income up to " + lk(oldUpto) + ". There is no marginal relief in the old regime: at " + money(oldUpto + 1) + " the tax is " + money(comp("old", oldUpto + 1).total) + ".";
      } else {
        verdict = "No marginal relief applies at <em>" + money(ti) + "</em>";
        sub = "Your tax is " + money(r.total) + ". Marginal relief applies only in a band just above " + (rg === "new" ? lk(zs[0].th) + ", ₹50 lakh, ₹1 crore and ₹2 crore" : "₹50 lakh, ₹1 crore, ₹2 crore and ₹5 crore") + " of taxable income.";
      }

      var zrows = zs.map(function (z) {
        var rel = reliefAt(rg, z, z.th + 1);
        return { cls: inZone === z ? "hi" : "", cells: [z.kind === "rebate" ? "Above " + lk(z.th) : "Above " + T.lakh(z.th), T.lakh(K(z.end)), K(rel)] };
      });
      var rows = [["Taxable income", ti], ["Tax without relief", without], ["Marginal relief", -relief], ["Tax with relief", r.total]];
      var work = [["Taxable income", sal ? "Salary less the standard deduction" + (ded ? " and deductions" : "") : "As you entered it", ti], ["Tax at slab rates", "", r.slabTax]];
      if (rg === "new" && ti > zs[0].th && inZone && r.rebate) work.push(["Less rebate after marginal relief", "Tax is limited to the income above " + lk(zs[0].th), -r.rebate]);
      else if (r.rebate) work.push(["Less rebate", "", -r.rebate]);
      if (r.surcharge) work.push(["Add surcharge at " + T.pct(r.surRate), "", r.surcharge]);
      if (r.relief) work.push(["Less marginal relief on surcharge", "Tax and surcharge can rise only by the income above the line", -r.relief]);
      work.push(["Add cess at 4%", "", r.cess], ["Total tax", "", r.total]);

      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint,
        html: chart(rg, near, near.end, ti),
        table: { head: ["Band", "Relief runs out at", "Relief at the start"], rows: zrows },
        work: work,
        notes: ["Salary and other income at slab rates only. Capital gains and dividends have their own surcharge cap of 15%, so use the income tax calculator for them."],
        n: { ti: ti, without: without, relief: relief, total: r.total, end: Math.round(near.end), inZone: inZone ? 1 : 0, cut: inZone ? K(ti - inZone.th) : 0, next: Math.round(next * 1000) / 1000 },
        csv: [["Item", "Amount"]].concat(rows),
        share: inZone ? "Marginal relief cuts my tax by " + money(relief) + " this year." : "Marginal relief check for taxable income of " + money(ti) + "."
      };
    }
  });
})();
