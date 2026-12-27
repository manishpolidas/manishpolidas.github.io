/* Advance salary relief: section 157(1)(a) of the Income-tax Act, 2025 (old section 89) by rule 73(1) Table Sl. No. 1
   of the Income-tax Rules, 2026. Relief = A - B, if A exceeds B. A = C - D: tax this year with and without the advance.
   B = sum of E = F - G: for each later year the advance belongs to, tax with and without its share. Same steps as the
   arrears page (static/t/leave-arrears.js), run forwards. Later years' slabs are not known: the current year's slabs
   from static/tax.js are used, age one year higher each year. Tax is compared before the 4% cess. */
(function () {
  var T = TB.T, M = T.money;
  var Y0 = "2026-27";
  function yl(k) { var a = +Y0.slice(0, 4) + k - 1; return a + "-" + String(a + 1).slice(2); }

  function pre(rg, age, inc) {
    inc = Math.max(0, inc);
    var r = TB.tax.compute({ regime: rg, year: Y0, age: Math.max(0, age), other: inc, std: 0 });
    return r.total - r.cess;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, age = v.age || 0, list = [], total = 0, k;
      for (k = 2; k <= 3; k++) {
        var a = v["adv" + k] || 0;
        if (a > 0) { list.push({ year: yl(k), k: k, adv: a, inc: v["inc" + k] || 0, rg: v["rg" + k] === "old" ? "old" : "new", given: !!g["inc" + k] }); total += a; }
      }
      if (!total) return { empty: true, emptySub: "Enter the advance salary and the later year it belongs to." };
      if (!v.sal) return { empty: true, emptySub: "Enter your salary for " + Y0 + ", without the advance." };
      var rg = v.regime === "old" ? "old" : "new";
      var o = { regime: rg, year: Y0, age: age, salary: v.sal, dedOld: v.ded || 0, dedNew: 0 };
      var w0 = TB.tax.compute(o), w1 = TB.tax.compute(Object.assign({}, o, { salary: v.sal + total }));
      var C = w1.total - w1.cess, D = w0.total - w0.cess, A = C - D;

      var B = 0, lines = [], blank = [];
      list.forEach(function (r) {
        var G = pre(r.rg, age + r.k - 1, r.inc), F = pre(r.rg, age + r.k - 1, r.inc + r.adv), E = F - G;
        B += E;
        if (!r.given) blank.push(r.year);
        lines.push({ cells: [r.year + (r.rg === "old" ? " (old)" : ""), r.adv, r.inc, Math.round(G), Math.round(F), Math.round(E)] });
      });
      var relief = Math.round(Math.max(0, A - B)), saving = Math.round(relief * 1.04), after = w1.total - saving;

      var work = [["Salary for " + Y0 + " with the advance", M(v.sal) + " + " + M(total), v.sal + total],
        ["C: tax with the advance", "Before cess", Math.round(C)], ["D: tax without the advance", "Before cess", Math.round(D)],
        ["A = C − D: tax this year on the advance", "", Math.round(A)]];
      lines.forEach(function (l) { work.push(["E for " + l.cells[0], "F: tax on " + M(l.cells[2] + l.cells[1]) + " less G: tax on " + M(l.cells[2]), l.cells[5]]); });
      work.push(["B: total of E", "The later years above", Math.round(B)],
        ["Relief", "A − B, never below nil", relief],
        ["Saving with cess", "Relief plus 4% cess on it", saving]);

      var html = relief > 0 ? "<p><b>Form 39 first.</b> Rule 73(3): furnish Form 39 on or before the due date of your return " +
        "(section 263(1)(c)), then claim the relief in the return. Rule 73(4): an employee of the Government, a company, a " +
        "co-operative society, a local authority, a university or a similar body may give Form 39 to the employer, who can " +
        "allow for the relief when deducting tax on salary (section 392(1)).</p>" :
        "<p>The advance does not cost more tax this year than it would in the years it belongs to, so rule 73 gives no relief and Form 39 will not help.</p>";
      if (blank.length) html += "<p><small>No income entered for " + blank.join(", ") + ": taken as nil. Enter your expected total income for each year.</small></p>";

      return {
        verdict: relief > 0 ? "Your relief: <em>" + M(relief) + "</em>" : "No relief: <em>nil</em>",
        sub: relief > 0 ? "Claim it with Form 39 and it cuts your tax by about " + M(saving) + " with cess, from " + M(w1.total) + " to " + M(after) + "." :
          "A (" + M(Math.round(A)) + ") is not more than B (" + M(Math.round(B)) + ").",
        html: html,
        cmp: [{ label: "Tax this year with the advance", value: w1.total, rows: [["Without the advance", w0.total], ["Extra tax from the advance", w1.total - w0.total]] },
          { label: "After relief", value: after, win: relief > 0, rows: [["Saving", saving]] }],
        table: { head: ["Year", "Advance", "Income that year", "Tax without (G)", "Tax with (F)", "Extra tax (E)"], rows: lines,
          foot: ["Later years", total, "", "", "", Math.round(B)] },
        work: work,
        hint: "Information, not advice. Method from rule 73 of the Income-tax Rules, 2026 under section 157 of the Income-tax Act, 2025. Nothing you enter leaves this browser.",
        notes: ["The slabs for later years are not known yet: this page uses the " + Y0 + " slabs for them, with your age one year higher each year. Check again once that year's slabs are out.",
          "Section 15(3): the advance is not taxed again in the year it falls due, so leave it out of that year's income."],
        n: { A: Math.round(A), B: Math.round(B), relief: relief, saving: saving, taxWith: w1.total, taxWithout: w0.total, total: total },
        csv: [["Year", "Advance", "Income that year", "Tax without (G)", "Tax with (F)", "Extra tax (E)"]].concat(lines.map(function (l) { return l.cells; }))
      };
    }
  });
})();
