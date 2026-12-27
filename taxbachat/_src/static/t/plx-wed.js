/* Marriage expense planner: budget grown to the wedding date, monthly saving, and the gift rules. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, P = window.PLX;
  var ITEMS = [["venue", "Venue and decoration"], ["food", "Food and catering"], ["clothes", "Clothes and make-up"], ["jewel", "Jewellery"], ["travel", "Travel and stay for guests"], ["other", "Other"]];

  // Download CSV / Excel: the result's own figures, one row each.
  function addCsv(r) {
    if (!r || r.empty || r.csv) return r;
    var T = TB.T, out = [["Item", "Value"]], add = function (x) { if (x) out.push([T.strip(String(x[0])), typeof x[1] === "number" ? x[1] : T.strip(String(x[1] == null ? "" : x[1]))]); };
    (r.rows || []).forEach(add);
    if (!(r.rows || []).length && r.table && r.table.rows) { out = [r.table.head.map(function (h) { return T.strip(String(h)); })]; r.table.rows.forEach(function (row) { out.push(row.map(function (c) { return typeof c === "number" ? c : T.strip(String(c == null ? "" : c)); })); }); }
    if (out.length > 1) r.csv = out;
    return r;
  }
  var cfg = {
    calc: function (v) {
      var today = 0;
      ITEMS.forEach(function (i) { today += v[i[0]] || 0; });
      if (!today) return { empty: true, emptySub: "Enter at least one cost, such as the venue or the food, at today’s prices." };
      var yrs = Math.min(100, Math.max(0, +v.years || 0)), infl = Math.min(1, P.pick(v, "infl", 6) / 100), r = Math.min(1, P.pick(v, "ret", 7) / 100);
      var g = Math.pow(1 + infl, yrs), fut = today * g;
      var months = R(yrs * 12), sv = v.save, grown = sv * Math.pow(1 + r, yrs);
      var short = Math.max(0, fut - grown), monthly = months >= 1 ? P.sip(short, r, months) : 0, lump = months >= 1 ? 0 : short;
      var rows = ITEMS.filter(function (i) { return v[i[0]]; }).map(function (i) { return [i[1], v[i[0]], R(v[i[0]] * g)]; });
      // Gifts from relatives or on the occasion of the marriage are exempt; other money gifts over ₹50,000 in the year are taxable in full
      // (jewellery, shares and other property have their own ₹50,000 test, section 92(2)(m)).
      var oth = v.gother || 0, taxable = oth > 50000 ? oth : 0, cash = v.gcash || 0;
      var verdict = short ? "Save about <em>" + (months >= 1 ? M(R(monthly)) + "</em> a month" : M(R(short)) + "</em> now") : "Your savings already cover the budget";
      var work = [
        ["Budget at today’s prices", rows.length + " items added up", today],
        ["Grown for " + yrs + " years at " + T.pct(infl, 1), "Wedding inflation is an estimate: × " + g.toFixed(4), R(fut)],
        ["Less your savings grown to then", M(sv) + " × " + Math.pow(1 + r, yrs).toFixed(4) + " at " + T.pct(r, 1), -R(grown)],
        ["Still to build", "", R(short)]
      ];
      if (months >= 1 && short) work.push(["Monthly saving", months + " months at " + T.pct(r, 1) + " a year", R(monthly)]);
      var hints = [];
      if (taxable) hints.push("<b>" + M(taxable) + " of gifts is taxable.</b> Money gifts from people who are not relatives, at times other than the wedding itself, are taxed in full once they pass ₹50,000 in the year. Jewellery, shares and other gifts are tested against ₹50,000 on their own. Work out the tax with the <a href=\"../gift-tax-calculator/\">gift tax calculator</a>.");
      if (cash >= 200000) hints.push("<b>A cash gift of ₹2 lakh or more from one person in a day can draw a penalty equal to the amount,</b> even when the gift itself is tax-free. Ask for a bank transfer or cheque.");
      return {
        verdict: verdict, sub: "The budget comes to about " + M(R(fut)) + " at the wedding date, against " + M(today) + " today.",
        table: { head: ["Item", "Today", "At the wedding"], rows: rows, foot: ["Total", today, R(fut)] },
        hint: hints.join("<br>"), work: work,
        rows: [["Budget today", today], ["Budget at the wedding", R(fut)], ["Your savings grown", R(grown)], ["Still to build", R(short)], monthly ? ["Monthly saving", R(monthly)] : null],
        notes: ["Inflation and return are assumptions. Gifts received on the occasion of your marriage are tax-free whatever the amount and from anyone; keep a gift list as a record."],
        n: { today: today, future: R(fut), short: R(short), monthly: R(monthly), lump: R(lump), taxableGifts: taxable, jewelFuture: R((v.jewel || 0) * g) }
      };
    }
  };
  var calc0 = cfg.calc;
  cfg.calc = function (v) { return addCsv(calc0(v)); };
  // Round 91: a life-path page borrows this sum, so away from its own page the script only registers it.
  if (document.getElementById("tf") && !document.querySelector('#tf[data-tool="marriage-expense-planner"]')) TB.calc["marriage-expense-planner"] = cfg.calc;
  else TB.tool(cfg);
})();
