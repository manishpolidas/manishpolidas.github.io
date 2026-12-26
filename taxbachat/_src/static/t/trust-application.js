/* Trust income application calculator. Income-tax Act, 2025 (Gazette text):
   section 336: taxable regular income is "(a) nil, where 85% or more of the regular income of such tax year has been
   applied as per provisions of section 341 or accumulated under section 342 ...; and (b) in any other case, 85% of the
   regular income for such tax year as reduced by its application ... or accumulation thereof".
   section 341(1)(b): "85% of the sum paid by way of donation made to any other registered non-profit organisation".
   section 341(5)-(6): a shortfall below 85% may be treated as deemed application, to be applied in the next tax year
   (or, where the income was not received, in the year it is received or the next one).
   section 342(1): accumulation for a "period, not exceeding five years".
   section 343(1): what is left after application and accumulation, "to the extent of 15% of regular income", is deemed
   accumulated income.
   The percentages come from the page data (tools/trust_application.py). No tax is worked out. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || {};
  var AP = +D.applyPct / 100, AC = +D.accPct / 100, SR = +D.specRate, MAXY = +D.maxYears;
  var pos = function (x) { x = +x; return x > 0 ? x : 0; };
  var r0 = function (x) { return Math.round(x); };
  var yr = function (y) { return y + "-" + String((y + 1) % 100).padStart(2, "0"); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  TB.tool({
    calc: function (v) {
      var reg = pos(v.reg);
      if (!(reg > 0)) return { empty: true, emptySub: "Enter the trust’s regular income for the year." };
      var y0 = parseInt(String(v.ty || "2026-27").slice(0, 4), 10);
      if (!(y0 >= 2026)) y0 = 2026;
      var ty = yr(y0);
      var app = pos(v.app), don = pos(v.don), acc = pos(v.acc), dap = pos(v.dap);
      var yrs = Math.min(MAXY, Math.max(1, parseInt(v.yrs, 10) || MAXY));
      if (acc > reg) return { empty: true, emptySub: "The amount set apart can’t be more than the regular income: section 342(1) lets you accumulate part of the year’s income. Check it." };

      var need = r0(reg * AP);
      var donApp = r0(don * AP);
      var applied = app + donApp;
      var gap341 = Math.max(0, need - applied);           // shortfall in application, section 341(5)
      var deemed = Math.min(dap, gap341);
      var total = applied + deemed + acc;
      var taxable = total >= need ? 0 : need - total;     // section 336
      var left = Math.max(0, reg - applied - deemed - acc);
      var dacc = Math.min(left, r0(reg * AC));            // section 343(1)
      var short = Math.max(0, need - applied - acc);      // before any deemed application

      var work = [
        ["Regular income", "Section 335", reg],
        ["85% of it", "What must be applied or accumulated (section 336)", need],
        ["Spent on your objects in India", "Section 341(1)(a)", app]
      ];
      if (don > 0) work.push(["Donations to other registered charities: 85% counts", M(don) + " × 85% (section 341(1)(b))", donApp]);
      if (deemed > 0) work.push(["Deemed application (Form No. 108)", dap > gap341 ? "Limited to the shortfall in application, " + M(gap341) + " (section 341(5))" : "Section 341(5)", deemed]);
      if (acc > 0) work.push(["Set apart (Form No. 109)", "Section 342(1)", acc]);
      work.push(["Applied and accumulated", "", total]);
      work.push(["Taxable regular income", taxable > 0 ? "85% of regular income less what was applied and accumulated (section 336(b))" : "Nil: 85% or more applied or accumulated (section 336(a))", taxable]);
      work.push(["Deemed accumulated income", "What is left, up to 15% of regular income (section 343(1))", dacc]);

      var notes = [], rows = [];
      rows.push(["85% of regular income", need]);
      rows.push(["Applied and accumulated", total]);
      if (short > 0) rows.push(["Shortfall before deemed application", short]);
      rows.push(["Taxable regular income", taxable]);
      rows.push(["Deemed accumulated income (section 343)", dacc]);

      var table = null;
      if (acc > 0) {
        var late = y0 + yrs, early = y0 + yrs - 1;
        rows.push(["Spend the money set apart by", "31 March " + (early + 1) + " (safe date)"]);
        notes.push("Money set apart for " + yrs + (yrs === 1 ? " year" : " years") + ": section 342(1) does not say whether the period counts tax year " + ty + " itself. Counted from " + ty + ", the last year is " + yr(early) + " (by 31 March " + (early + 1) + "); counted from the next year, " + yr(late) + " (by 31 March " + (late + 1) + "). Whatever is not used in time is specified income of the last year (section 337, Table: Sl. No. 8), taxed at " + SR + "%. The page treats the earlier date as safe.");
        notes.push("File Form No. 109 by the due date of the return under section 263(1) (rule 185), and keep the money in the modes of section 350 (section 342(4)). Time lost to a court order or injunction is not counted (section 342(3)).");
        table = { head: ["Tax year", "What happens"], rows: [] };
        for (var k = 1; k <= yrs; k++) {
          var yy = y0 + k;
          table.rows.push([yr(yy), k === yrs - 1 ? "Last year if the period counts " + ty : k === yrs ? "Last year if the period starts the next year" : "Spend for the stated purpose"]);
        }
        if (yrs === 1) table.rows.unshift([ty, "Last year if the period counts " + ty]);
        else table.rows.unshift([ty, "Year of accumulation"]);
      }
      if (deemed > 0) {
        var by = v.why === "unrec" ? "in the tax year the income is received or the one after (section 341(6)(a))" : "in tax year " + yr(y0 + 1) + " (section 341(6)(b))";
        notes.push("Deemed application of " + M(deemed) + " must actually be spent on your objects in India " + by + ". If not, it is specified income (section 337, Table: Sl. No. 13), taxed at " + SR + "%. File Form No. 108 by the due date of the return (rule 184).");
        if (dap > gap341) notes.push("You entered " + M(dap) + " of deemed application; only the shortfall in application, " + M(gap341) + ", can be treated so.");
      }
      if (dacc > 0) notes.push("Deemed accumulated income is not accumulated income under section 342 (section 343(2)), but it must be invested or deposited in section 350 modes.");
      if (applied + acc > reg) notes.push("Applied and set apart add up to more than the regular income. Any excess application can’t be set off in a later year (section 341(3)(b)).");
      notes.push("Information, not advice. The page takes your figures as regular income and application; it does not work out the tax, whose rate on taxable regular income depends on the organisation’s legal form (section 334(1)(b)).");

      var verdict, sub;
      if (taxable === 0) {
        verdict = "<em>85% test met</em>: taxable regular income is nil";
        sub = "Of " + M(reg) + " regular income, " + M(total) + " was applied" + (acc > 0 ? " or set apart" : "") + (deemed > 0 ? ", with deemed application" : "") + ", at least 85% (" + M(need) + "). Section 336(a).";
      } else {
        verdict = "<em>" + M(taxable) + "</em> short of 85%: taxable regular income";
        sub = "85% of " + M(reg) + " is " + M(need) + "; " + M(total) + " was applied" + (acc > 0 ? " or set apart" : "") + ". The gap is taxable regular income under section 336(b)" + (gap341 - deemed > 0 ? ", unless you treat up to " + M(Math.min(taxable, gap341 - deemed)) + " more as deemed application with Form No. 108" : "") + ".";
      }
      return {
        verdict: verdict, sub: sub, rows: rows, table: table, work: work, notes: notes,
        n: { need: need, applied: applied + deemed, acc: acc, total: total, short: short, deemed: deemed, taxable: taxable, dacc: dacc,
             lastEarly: acc > 0 ? y0 + yrs : 0, lastLate: acc > 0 ? y0 + yrs + 1 : 0 },
        next: "<p class=\"nx\"><b>Next:</b> " + a("books-of-account-checker", "books to keep") + " · " + a("tax-time-limits-checker", "time limits for notices") + "</p>",
        share: "Trust 85% test, tax year " + ty + ": taxable regular income " + M(taxable) + ".",
        text: T.strip(verdict) + ". " + sub
      };
    }
  });
})();
