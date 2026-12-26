/* Lock-in break tax checker (tools/lock_in_break.py). Schedule XV, paragraphs 4 and 5, of the Income-tax Act, 2025:
   a house sold, a policy or ULIP stopped, eligible shares sold, an SCSS or five-year post office deposit broken too
   early, and every receipt from an insurer's pension plan; sections 82 and 86: a new house sold within three years.
   The periods come from the page data (RULES); the tax from TB.tax.compute with and without the amount, each regime. */
(function () {
  var T = TB.T, M = T.money;
  var R = (T.data() || {}).r || {};
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var valid = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1900 && +m[1] <= 2200;
  };
  var fmt = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var dim = function (y, mo) { return new Date(Date.UTC(y, mo, 0)).getUTCDate(); };
  // Same day n years on; 29 February in a year without one becomes 1 March (the later day).
  function addYears(iso, n) {
    var m = iso.split("-"), y = +m[0] + n, mo = +m[1], d = +m[2];
    if (d > dim(y, mo)) { d = 1; mo += 1; if (mo > 12) { mo = 1; y += 1; } }
    return y + "-" + p2(mo) + "-" + p2(d);
  }
  // The tax year (1 April to 31 March) a date falls in, as "2026-27", and the year it starts in.
  var startY = function (iso) { var m = iso.split("-"); return +m[1] >= 4 ? +m[0] : +m[0] - 1; };
  var tyOf = function (iso) { var s = startY(iso); return s + "-" + String(s + 1).slice(2); };

  var CLAW = { house: 1, life: 1, life1: 1, ulip: 1, shares: 1 }, DEP = { scss: 1, potd: 1 }, CG = { cg82: 1, cg86: 1 };
  var PAID = { life: 1, ulip: 1 };

  TB.tool({
    calc: function (v) {
      var it = v.item || "house";
      if (!(R.house > 0)) return { empty: true, emptySub: "The rules did not load. Reload the page.", n: { added: 0 } };
      var start = valid(v.start) ? v.start : "", given = valid(v.end), end = given ? v.end : TB.todayIST();
      var dated = !PAID[it] && it !== "annuity";
      if (dated && !start) return { empty: true, emptySub: "Enter the start date.", n: { added: 0 } };
      if (start && end < start) return { empty: true, emptySub: "The date you sold, stopped or withdrew is before the start date.", n: { added: 0 } };
      var claimed = v.claimed || 0, got = v.got || 0, intx = v.intx || 0, paid = v.paid || 0;
      if (claimed < 0 || got < 0 || intx < 0 || paid < 0) return { empty: true, emptySub: "The amount can’t be below zero.", n: { added: 0 } };
      if ((CLAW[it] || CG[it]) && !claimed) return { empty: true, emptySub: "Enter the deduction or exemption you claimed on it.", n: { added: 0 } };
      if ((DEP[it] || it === "annuity") && !got) return { empty: true, emptySub: "Enter the amount you received or withdrew.", n: { added: 0 } };

      // The safe date (or, for regular premiums, the years of premiums) and whether this sale is past it.
      var safe = "", safeOk = false, need = 0;
      if (it === "house") { safe = (startY(start) + 1 + R.house) + "-04-01"; safeOk = end >= safe; }
      else if (PAID[it]) { need = R[it]; safeOk = paid >= need; }
      else if (it !== "annuity") { safe = addYears(start, R[it]); safeOk = end >= safe; }

      var ty = tyOf(end), year = TB.tax.YEARS.indexOf(ty) >= 0 ? ty : TB.tax.YEAR;
      var notes = [];
      if (!given) notes.push("No date entered for the sale or withdrawal, so today’s date is used.");
      var rows = [], kind = "slab", added = 0;
      if (DEP[it] || it === "annuity") {
        if (v.took === "no") safeOk = true;
        added = DEP[it] ? Math.max(0, got - intx) : got;
        rows.push(["Amount you received", got]);
        if (DEP[it] && intx) rows.push(["Less interest already taxed", -Math.min(intx, got)]);
      } else {
        added = claimed;
        rows.push(["Deduction or exemption you claimed", claimed]);
        if (CG[it]) {
          kind = "ltcg";
          if (it === "cg82" && end <= addYears(start, R.short / 12)) kind = "slab";
        }
      }
      if (safeOk) added = 0;

      var safeRow = safe ? ["Safe date", fmt(safe)] : need ? ["Safe after", need + " years of premiums"] : null;
      if (it === "annuity") notes.push("There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.");

      if (!added) {
        var why = v.took === "no" && (DEP[it] || it === "annuity") ? "Nothing is taxed back: you claimed no deduction on what you put in."
          : DEP[it] && !safeOk ? "Nothing is taxed back: the interest already taxed covers the amount."
          : "Nothing is taxed back: you are past the safe date.";
        if (DEP[it] && safeOk && v.took !== "no") notes.push("The interest is taxed each year as usual; only an early withdrawal is taxed this way.");
        return {
          verdict: why, sub: safe ? "Safe from " + fmt(safe) + "." : need ? "Safe once premiums for " + need + " years are paid. Years paid so far: " + paid + "." : "",
          rows: rows.concat([safeRow]), notes: notes,
          n: { added: 0, newExtra: 0, oldExtra: 0, safeOk: 1 }
        };
      }

      var base = { year: year, age: v.age || 0, salary: v.salary || 0, other: v.other || 0, dedOld: v.oded || 0, dedNew: 0 };
      var X = {};
      ["new", "old"].forEach(function (g) {
        var b = Object.assign({}, base, { regime: g });
        var w = kind === "ltcg" ? Object.assign({}, b, { ltcg112: added }) : Object.assign({}, b, { other: base.other + added });
        var t0 = TB.tax.compute(b), t1 = TB.tax.compute(w);
        X[g] = { without: t0.total, with: t1.total, extra: t1.total - t0.total };
      });

      var cg = !!CG[it], lt = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0];
      var verdict = (cg ? "Added to your capital gains: <em>" : "Added back to your income: <em>") + M(added) + "</em>";
      var sub = "Tax year " + ty + ". Extra tax: " + M(X["new"].extra) + " in the new regime, " + M(X.old.extra) + " in the old regime.";
      if (it === "house") notes.push("Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.");
      if (it === "ulip") notes.push("This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.");
      if (it === "shares") notes.push("The three years run from the day your name is entered in the register of members or debenture-holders.");
      if (DEP[it]) notes.push("Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.");
      if (it === "cg82") notes.push(kind === "slab" ? "You held the new house for " + R.short + " months or less, so the gain is short-term and taxed at slab rates."
        : "You held the new house for more than " + R.short + " months, so the gain is long-term, taxed at " + Math.round(lt.rate * 1000) / 10 + "%.");
      if (it === "cg82") notes.push("Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.");
      if (it === "cg86") notes.push("Section 86(7) taxes the exemption as long-term capital gains of the year you sell the new house, at " + Math.round(lt.rate * 1000) / 10 + "%.");
      notes.push("The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.");
      if (ty !== year) notes.push("Tax worked out with " + year + " rates; the rates for tax year " + ty + " are not on this site.");
      if (ty < "2026-27") notes.push("For a tax year before 2026-27, the same rules were in the Income-tax Act, 1961.");

      rows.push([cg ? "Added to your capital gains" : "Added back to your income", added], safeRow,
        ["Extra tax, new regime", X["new"].extra], ["Extra tax, old regime", X.old.extra]);
      return {
        verdict: verdict, sub: sub, rows: rows,
        table: { head: ["Tax for the year", "New regime", "Old regime"],
          rows: [{ cells: ["Without it", X["new"].without, X.old.without] }, { cells: ["With it", X["new"].with, X.old.with] },
            { cls: "hi", cells: ["Extra tax", X["new"].extra, X.old.extra] }] },
        notes: notes,
        n: { added: added, newExtra: X["new"].extra, oldExtra: X.old.extra, newWith: X["new"].with, oldWith: X.old.with, safeOk: 0 },
        csv: [["Item", "Amount"]].concat(rows.filter(Boolean).map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
