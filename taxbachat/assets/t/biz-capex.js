/* Tax saved on new machinery or business capital spending: normal depreciation (section 33(3), (4)), additional
   depreciation (section 33(8), (9)) and the specified-business write-off (section 46) of the Income-tax Act, 2025.
   Every figure of the law (20%, 10%, 180 days, 50%, the 40% new-regime cap, the block rates and the firm's rate)
   comes from tools/business_capex.py through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), R = D.rule, F = D.firm, BL = {};
  D.blocks.forEach(function (b) { BL[b.k] = b; });

  function utc(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : NaN;
  }

  // The firm's tax: flat rate, surcharge above the limit with marginal relief, then cess (as partner-pay.js).
  function firmTax(x) {
    if (!(x > 0)) return 0;
    var base = x * F.rate / 100, tot = base;
    if (x > F.surFrom) tot = Math.min(base * (1 + F.sur / 100), F.surFrom * F.rate / 100 + (x - F.surFrom));
    return Math.round(tot * (1 + F.cess / 100));
  }

  // Deductions each year, before the profit limit. kind: "norm", "add" or "s46".
  function schedule(kind, cost, rate, half) {
    var out = [], wdv = cost;
    for (var y = 0; y < R.years.length; y++) {
      if (kind === "s46") { out.push({ dep: 0, add: 0, ded: y === 0 ? cost : 0 }); continue; }
      var dep = Math.round(wdv * rate / 100 * (y === 0 && half ? R.halfPct / 100 : 1));
      var add = 0;
      if (kind === "add") {
        if (y === 0) add = Math.round(cost * (half ? R.addHalf : R.addFull) / 100);
        else if (y === 1 && half) add = Math.round(cost * R.addHalf / 100);
      }
      dep = Math.min(dep, wdv);
      add = Math.min(add, wdv - dep);
      wdv -= dep + add;                       // section 41(1): less depreciation allowed
      out.push({ dep: dep, add: add, ded: dep + add });
    }
    return out;
  }

  // Claimed each year up to the profit, the rest carried forward (section 33(11); section 114 for section 46).
  function run(sch, profit, taxOn) {
    var carry = 0, base = taxOn(profit), saved = 0, sum = 0;
    var rows = sch.map(function (s) {
      var avail = s.ded + carry, claim = profit > 0 ? Math.min(profit, avail) : 0;
      carry = avail - claim;
      var sv = base - taxOn(profit - claim);
      saved += sv; sum += claim;
      return { ded: s.ded, dep: s.dep, add: s.add, claim: claim, carry: carry, saved: sv };
    });
    return { rows: rows, saved: saved, claimed: sum, carry: carry };
  }

  TB.tool({
    calc: function (v) {
      var cost = Math.max(0, Math.round(v.cost || 0));
      if (!cost) return { empty: true, emptySub: "Enter what the machine or asset cost." };
      if (!v.put) return { empty: true, emptySub: "Enter the date you first put it to use." };
      var d = utc(v.put), d0 = utc(R.yFrom), d1 = utc(R.yTo);
      if (isNaN(d) || d < d0 || d > d1)
        return { empty: true, emptySub: "This works out tax year 2026-27: enter a date from 1 April 2026 to 31 March 2027." };
      var b = BL[v.block] || BL.pm15, own = b.k === "own";
      var rate = own ? Math.max(0, +v.rate || 0) : b.rate;
      if (own && !(rate > 0)) return { empty: true, emptySub: "Type the depreciation rate for your machinery or plant." };
      rate = Math.min(rate, 100);

      var firm = v.who === "firm", oldReg = firm || v.regime !== "new";
      var capped = false;
      if (!firm && !oldReg && rate > R.newCap) { rate = R.newCap; capped = true; }   // rule 25(2)
      var days = Math.round((d1 - d) / 86400000) + 1, half = days < R.halfDays;
      var profit = Math.max(0, Math.round(v.profit || 0)), oth = Math.max(0, Math.round(v.oth || 0));
      var age = v.age || 30;
      var taxOn = firm ? firmTax : function (x) {
        return TB.tax.compute({ regime: oldReg ? "old" : "new", age: age, other: Math.max(0, x) + oth }).total;
      };

      var addType = b.pm && v.mfg && v.newm !== false, s46Type = !!v.spec;
      var addOk = addType && oldReg, s46Ok = s46Type && oldReg;
      var N = run(schedule("norm", cost, rate, half), profit, taxOn);
      var A = addOk ? run(schedule("add", cost, rate, half), profit, taxOn) : null;
      var S = s46Ok ? run(schedule("s46", cost, rate, half), profit, taxOn) : null;

      function why(kind) {
        if (kind === "add") {
          if (!b.pm) return "Only plant or machinery, not this kind of asset (section 33(8))";
          if (!v.mfg) return "Only for manufacturing or power (section 33(8)(a))";
          if (v.newm === false) return "Only for new machinery meeting section 33(8)(d)";
          return "Not in the new regime (section 202(2)(a)(vi))";
        }
        if (!s46Type) return "Only for a specified business (section 46)";
        return "Not in the new regime (section 202(2)(a)(x))";
      }
      function box(label, P, kind) {
        if (!P) return { label: label, value: "Not available", rows: [[why(kind), ""]] };
        return { label: label, value: P.rows[0].saved, rows: [
          ["Deduction in 2026-27", P.rows[0].ded],
          ["Claimed against profit", P.rows[0].claim],
          ["Tax saved over five years", P.saved]] };
      }
      var opts = [["Normal depreciation", N, "norm"], ["With additional depreciation", A, "add"], ["Section 46 write-off", S, "s46"]];
      var best = opts.filter(function (o) { return o[1]; }).reduce(function (a, o) { return o[1].rows[0].saved > a[1].rows[0].saved ? o : a; });
      var cmp = opts.map(function (o) { var c = box(o[0], o[1], o[2]); if (o === best && (A || S)) c.win = true; return c; });

      var addExtra = A ? A.rows[0].saved - N.rows[0].saved : 0, s46Extra = S ? S.rows[0].saved - N.rows[0].saved : 0;
      var verdict, sub;
      if (!profit) {
        verdict = "No tax saved in 2026-27 with no profit: the deduction of <em>" + T.money(best[1].rows[0].ded) + "</em> carries forward";
        sub = "Depreciation above the year’s profit carries forward (section 33(11)); so does a section 46 loss (section 114).";
      } else if (best[2] === "norm") {
        verdict = "Normal depreciation saves <em>" + T.money(N.rows[0].saved) + "</em> of tax in 2026-27";
        sub = !firm && !oldReg && (addType || s46Type)
          ? "In the new regime, additional depreciation and section 46 give nothing more: both are old-regime only (section 202(2)(a)(vi) and (x))."
          : "Additional depreciation and section 46 don’t apply here; see why below.";
      } else {
        verdict = (best[2] === "add" ? "Additional depreciation" : "The section 46 write-off") + " saves <em>" +
          T.money(best[1].rows[0].saved) + "</em> of tax in 2026-27";
        sub = T.money(best[2] === "add" ? addExtra : s46Extra) + " more than normal depreciation alone this year.";
      }

      var head = ["Tax year"], cols = [];
      opts.forEach(function (o) { if (o[1]) { head.push(o[0] + ": claimed", "Tax saved"); cols.push(o[1]); } });
      var trows = R.years.map(function (y, i) {
        var r = [y];
        cols.forEach(function (P) { r.push(P.rows[i].claim, P.rows[i].saved); });
        return r;
      });
      var foot = ["Five years"];
      cols.forEach(function (P) { foot.push(P.claimed, P.saved); });

      var hf = half ? R.halfPct / 100 : 1;
      var work = [
        ["Days used in 2026-27", "From " + v.put + " to 31 March 2027, both days counted", days + " days"],
        ["Rate this year", rate + "%" + (half ? " × " + R.halfPct + "% (under " + R.halfDays + " days, section 33(4))" : "") +
          (capped ? "; capped at " + R.newCap + "% in the new regime (rule 25(2))" : ""), (rate * hf) + "%"],
        ["Normal depreciation", T.money(cost) + " × " + (rate * hf) + "%", N.rows[0].ded]
      ];
      if (A) {
        work.push(["Additional depreciation", T.money(cost) + " × " + (half ? R.addHalf : R.addFull) + "%" +
          (half ? ", another " + R.addHalf + "% in 2027-28 (section 33(9)(b))" : " (section 33(9)(a))"), A.rows[0].add]);
        work.push(["Normal and additional", "", A.rows[0].ded]);
      }
      if (S) work.push(["Section 46 write-off", "The whole capital spending (section 46(1))", S.rows[0].ded]);
      work.push(["Profit before the write-off", firm ? "Firm" : "Plus other income of " + T.money(oth) + " for the slab", profit]);
      work.push(["Tax on it, 2026-27", firm ? F.rate + "% with " + F.cess + "% cess" : (oldReg ? "Old" : "New") + " regime slabs with cess", taxOn(profit)]);

      var notes = [];
      if (half && A) notes.push("Used under " + R.halfDays + " days: the other " + R.addHalf + "% of additional depreciation comes in 2027-28 (section 33(9)(b)).");
      [N, A, S].forEach(function (P) { if (P && P.rows[0].carry > 0) notes.push("Above the profit, " + T.money(P.rows[0].carry) + " carries forward from 2026-27."); });
      if (S) notes.push("Section 46: use the assets only for this business for eight years, or the deduction less normal depreciation is taxed back (section 46(9)). No depreciation on them later (section 46(5)).");
      if (firm) notes.push("A firm or LLP isn’t covered by the new regime’s section 202, so both breaks are open to it.");
      else if (!oldReg) notes.push("New regime: normal depreciation stays (not above " + R.newCap + "% for an individual or HUF, rule 25(2)); section 33(8) and section 46 are left out (section 202(2)(a)(vi) and (x)).");

      var csv = [head].concat(trows).concat([foot]);
      return {
        verdict: verdict, sub: sub, cmp: cmp,
        table: { head: head, rows: trows, foot: foot },
        work: work, notes: notes, csv: csv,
        n: {
          days: days, half: half ? 1 : 0, rate: rate,
          dep1: N.rows[0].ded, add1: A ? A.rows[0].add : 0, addDed1: A ? A.rows[0].ded : 0, addDed2: A ? A.rows[1].ded : 0,
          s46Ded1: S ? S.rows[0].ded : 0,
          normSaved1: N.rows[0].saved, addSaved1: A ? A.rows[0].saved : 0, s46Saved1: S ? S.rows[0].saved : 0,
          addExtra1: addExtra, s46Extra1: s46Extra,
          norm5: N.saved, add5: A ? A.saved : 0, s46_5: S ? S.saved : 0,
          normClaim5: N.claimed, s46Claim2: S ? S.rows[1].claim : 0, carry1: best[1].rows[0].carry, s46Carry1: S ? S.rows[0].carry : 0,
          addOk: A ? 1 : 0, s46Ok: S ? 1 : 0
        }
      };
    }
  });
})();
