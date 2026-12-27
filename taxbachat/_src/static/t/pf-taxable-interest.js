/* Taxable PF interest, year by year (tools/pf_taxable_interest.py). Income-tax Act, 2025, Schedule II Sl. Nos. 3 and 4
   (Gazette page 500) and Income-tax Rules, 2026, rule 277: a taxable contribution account holds each year's own
   contributions above the threshold and the interest on them, less withdrawals from it; its interest is taxed.
   Interest within a year follows the EPF calculator (sret-epf.js): the contribution goes in equal months, each month's
   money earns from the next month, so the excess earns r/12 x sum over m of max(0, (m - 1) x monthly - threshold). */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {}, YRS = D.years, SLUG = "pf-taxable-interest-calculator";
  var pos = function (x) { return +x > 0 ? +x : 0; };
  var r2 = function (x) { return Math.round(x * 100) / 100 + "%"; };
  var li = function (s, t) { return '<li><a href="../' + s + '/">' + t + "</a></li>"; };
  var key = function (y) { return y.slice(2, 4); };  // "2021-22" -> "21": fields c21, r21

  function calc(v) {
    var thr = v.noer === "yes" ? D.thr2 : D.thr, op = pos(v.op), rt = pos(v.rt), wd = pos(v.wd);
    var none = { first: "", last: 0, total: 0, close: 0, extra: 0, thr: thr };
    var empty = function (t) { return { empty: true, emptySub: t, n: none }; };
    var any = YRS.some(function (y) { return pos(v["c" + key(y)]); });
    if (!any && !op) return empty("Enter your own PF and VPF contributions for at least one year.");
    var from = op ? Math.max(0, YRS.indexOf(v.oy)) : 0, skipped = false, wdLeft = false;
    if (op) YRS.slice(0, from).forEach(function (y) { if (pos(v["c" + key(y)])) skipped = true; });

    var tb = op, rows = [], cum = 0, first = "", usedRt = [], blank = [], by = {}, bad = "";
    for (var i = from; i < YRS.length; i++) {
      var y = YRS[i], k = key(y), c = pos(v["c" + k]), own = pos(v["r" + k]), rp = own || rt;
      if (!c && !tb) { if (rows.length) rows.push([y, 0, 0, 0, 0, 0]); by[y] = 0; continue; }
      if (!rp) { bad = bad || y; continue; }
      if (rp > 20) return empty("Enter interest rates as a yearly %, up to 20.");
      if (!own) usedRt.push(y);
      if (!c) blank.push(y);
      var ex = Math.max(0, c - thr), sum = 0;
      for (var m = 1; m <= 12; m++) sum += Math.max(0, (m - 1) * c / 12 - thr);
      var tint = Math.round(rp / 1200 * (12 * tb + sum)), out = 0;
      if (wd && v.wy === y) { out = Math.min(wd, tb + ex + tint); wdLeft = wd > out; }
      var o = tb;
      tb = Math.round(tb + ex + tint - out);
      cum += tint; by[y] = tint;
      if (tint && !first) first = y;
      rows.push([y, c, Math.round(o), Math.round(ex), tint, tb]);
      if (y === YRS[YRS.length - 1] || y === TB.year()) by["r" + y] = [o, ex, sum, rp, tint];
    }
    if (bad) return empty("Enter an interest rate for " + bad + ", or one rate for every year.");

    var last = YRS[YRS.length - 1], ty = by[TB.year()] != null ? TB.year() : last, cur = by[ty] || 0;
    var rg = v.rg === "old" ? "old" : "new", age = pos(v.age) || 30, ti = pos(v.ti), extra = null;
    if (ti && cur) extra = TB.tax.total(ti + cur, rg, age, ty) - TB.tax.total(ti, rg, age, ty);

    var d = by["r" + ty], work = [["Yearly limit on your own contributions", v.noer === "yes" ? "No employer contribution" : "Your employer contributes too", thr]];
    if (d) work.push(["Taxable account on 1 April " + ty.slice(0, 4), op && YRS[from] === ty ? "The balance you entered" : "Earlier excess and its interest", Math.round(d[0])],
      ["Contributions above the limit", "Added to the taxable account in " + ty, Math.round(d[1])],
      ["Interest on the opening balance", M(Math.round(d[0])) + " × " + r2(d[3]), Math.round(d[0] * d[3] / 100)],
      ["Interest on this year's excess", "Equal months; money above the limit earns from the next month", Math.round(d[2] * d[3] / 1200)]);
    work.push(["Taxable interest, " + ty, "Rule 277(1)", cur]);
    if (extra != null) work.push(["Extra tax on it", (rg === "new" ? "New" : "Old") + " regime, on " + M(ti) + " + " + M(cur) + ", with surcharge and cess", extra]);

    var notes = [];
    if (usedRt.length) notes.push("Your one rate, " + r2(rt) + ", is used for " + usedRt.join(", ") + (usedRt.indexOf(last) >= 0 ? ". A year's rate is set after it ends, so " + last + " is an estimate." : "."));
    if (blank.length) notes.push("No contribution entered for " + blank.join(", ") + ", so only the earlier taxable balance earns in those years.");
    if (skipped) notes.push("Contributions before 1 April " + YRS[from].slice(0, 4) + " are left out: your opening taxable balance already covers them.");
    if (wd) notes.push("The withdrawal is taken off at the end of " + v.wy + ", after that year's interest" + (wdLeft ? ", and only up to the taxable balance." : "."));
    if (cur) notes.push("Compare this with the split in your PF statement. If they differ, ask for the fund's working: it uses the actual month of each payment.");
    if (cur && !ti) notes.push("Enter your taxable income to see the extra tax.");
    if (cum && first !== last) notes.push("The interest is taxed in the year it accrues, not when you withdraw it.");

    var nx = [];
    if (cur) nx.push("<li>Report " + M(cur) + " as interest in your " + ty + " return, after checking the PF statement and your Annual Information Statement.</li>");
    nx.push(li("recognised-pf-excess-salary-checker", "PF run by a company trust? Interest above the notified rate"), li("epf-calculator", "Project your EPF to retirement"));

    return {
      n: { first: first, last: by[last] || 0, cur: cur, total: cum, close: tb, extra: extra || 0, thr: thr },
      verdict: cur ? "Taxable interest for " + ty + ": <em>" + M(cur) + "</em>" : cum ? "No taxable interest for " + ty : "No taxable interest",
      sub: cum ? M(cum) + " over the years shown" + (first ? ", from " + first : "") + "; the taxable account ends " + last + " at " + M(tb) + (extra != null ? ". About " + M(extra) + " extra tax for " + ty + "." : ".")
        : tb ? "Your excess so far, " + M(tb) + ", starts earning taxable interest from next year." : "Your own contributions stay within " + M(thr) + " in each year you entered.",
      rows: [["Taxable interest, " + ty, cur], ["Taxable interest, all years shown", cum], ["Taxable account at the end of " + last, tb]].concat(extra != null ? [["Extra tax, " + ty, extra]] : []),
      table: { head: ["Tax year", "You put in", "Taxable account, 1 April", "Above the limit", "Taxable interest", "Taxable account, 31 March"], rows: rows },
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p><ul>' + nx.join("") + "</ul></div>",
      share: "Taxable PF interest, " + ty + ": " + T.strip(M(cur)) + ".",
      csv: [["Tax year", "Own contribution", "Taxable account 1 April", "Above the limit", "Taxable interest", "Taxable account 31 March"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
