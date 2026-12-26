/* Partner exit capital gain calculator. Income-tax Act, 2025 (Gazette text), section 67(10): when a specified person
   (partner or member) receives money or a capital asset from a specified entity (firm, LLP, AOP, BOI) in connection with
   its reconstitution, the entity's capital gain is "A = B + C – D": B the money, C the fair market value of the asset,
   D the balance in the capital account "without considering any increase ... due to revaluation of any asset or due to
   self-generated goodwill or any other self-generated asset"; "if the value of 'A' as computed is negative, such value
   shall be deemed to be zero". Section 67(10)(d): section 8 (deemed transfer of an asset handed over, at fair market
   value) is worked out separately. Income-tax Rules, 2026, rule 6(3): long-term or short-term by attribution (the user
   gives the long-term share); rule 50(2): amount attributed to assets remaining = A x C / D (revaluation increases).
   Rates: TB.tax.ENTITY.firm (rate, surcharge), the 12.5% long-term rate from TB.tax.SPECIAL (ltcg112, section 197),
   cess TB.tax.L.cess. Sources and the hedges: tools/partner_exit_gain.py. */
(function () {
  var T = TB.T, M = T.money, X = TB.tax, F = X.ENTITY.firm, CESS = X.L.cess;
  var LT = (X.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0] || {}).rate;
  var YEAR = "2026-27";
  var pos = function (x) { return Math.max(0, +x || 0); };
  var pc = function (x) { return Math.round(x * 100) + "%"; };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // The firm's tax: normal income at the firm's rate, long-term gains at 12.5% (section 197), surcharge by the highest
  // line passed, marginal relief at each line (worked by cutting the normal income first), then cess.
  function firmTax(normal, lt) {
    normal = pos(normal); lt = pos(lt);
    var ti = normal + lt;
    if (!(ti > 0)) return 0;
    var base = function (y) { var l = Math.min(lt, y); return Math.max(0, y - l) * F.rate + l * LT; };
    var surAt = function (y) { var s = 0; F.sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = base(ti) * (1 + surAt(ti));
    F.sur.forEach(function (l) {
      if (l[0] > 0 && ti > l[0]) tot = Math.min(tot, base(l[0]) * (1 + surAt(l[0])) + (ti - l[0]));
    });
    return Math.round(tot * (1 + CESS));
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, ent = v.ent || "firm", ev = v.ev || "retire";
      var money = pos(v.money), fmv = pos(v.fmv), cap = Math.round(+v.cap || 0), reval = pos(v.reval), sg = pos(v.sg);
      var notes = [], work = [];
      var s8 = fmv > 0 && g.acost ? fmv - pos(v.acost) : null;
      var s8note = fmv > 0
        ? "Section 8 also treats the firm as having sold the asset handed over at its fair market value of " + M(fmv) +
          (s8 !== null ? ": a rough gain of " + M(s8) + " over the cost you entered" : "") +
          ". That charge is separate (section 67(10)(d)); its head (business or capital gains), holding period and block rules depend on the asset, so it is not taxed on this page."
        : null;
      var info = "Information, not advice. Sections 67(10) and 8 of the Income-tax Act, 2025; rules 6 and 50 of the Income-tax Rules, 2026.";

      if (ev === "dissolve") {
        if (s8note) notes.push(s8note);
        notes.push(info);
        return {
          verdict: "<em>Section 67(10) does not apply</em>: the firm was dissolved, not reconstituted",
          sub: "Section 67(10) covers a reconstitution only. On dissolution, section 8 treats the firm as having sold any capital asset or stock-in-trade handed to a partner, at its fair market value on the day it is received.",
          n: { d: 0, gain: 0, st: 0, lt: 0, tax: 0, attr: 0, s8: s8 === null ? 0 : s8 },
          rows: s8 !== null ? [["Rough section 8 gain on the asset (fair value less cost)", s8]] : null,
          notes: notes,
          text: "Firm dissolved: section 67(10) does not apply; section 8 applies to assets handed over."
        };
      }
      if (!g.cap) return { empty: true, emptySub: "Enter the balance in the partner’s capital account at the reconstitution." };
      if (!money && !fmv) return { empty: true, emptySub: "Enter the money paid or the fair value of the asset the partner got." };
      if (cap >= 0 && reval + sg > cap) {
        return { empty: true, emptySub: "The revaluation and goodwill credits can’t be more than the capital balance. Check them." };
      }
      var ltpct = pos(v.ltpct);
      if (ltpct > 100) return { empty: true, emptySub: "The long-term share can’t be more than 100%. Check it." };

      var d = cap - reval - sg, raw = money + fmv - d, gain = Math.max(0, raw);
      work.push(["B: money received", "", money]);
      work.push(["C: fair market value of the asset received", "On the day it is received", fmv]);
      work.push(["Capital account at the reconstitution", "As in the books", cap]);
      if (reval) work.push(["Less: increase from revaluing assets", "Left out (section 67(10)(c)(ii))", -reval]);
      if (sg) work.push(["Less: increase from self-generated goodwill or assets", "Left out (section 67(10)(c)(ii))", -sg]);
      work.push(["D: capital balance that counts", "", d]);
      work.push(["A = B + C – D", raw < 0 ? "Negative, so taken as zero (section 67(10)(c)(i))" : "The firm’s capital gain", gain]);

      var ltAmt = Math.round(gain * ltpct / 100), stAmt = gain - ltAmt;
      if (gain > 0) {
        work.push(["Short-term part", "Taxed at the firm’s rate (rule 6(3)(a))", stAmt]);
        work.push(["Long-term part", ltpct + "% you entered, taxed at " + pc(LT) + " (rule 6(3)(b), section 197)", ltAmt]);
      }

      var tax = null, oth = pos(v.oth);
      if (ent === "firm" && gain > 0) {
        tax = firmTax(oth + stAmt, ltAmt) - firmTax(oth, 0);
        var over = oth + gain > F.sur[0][0];
        work.push(["Extra tax for the firm", "Short-term at " + pc(F.rate) + ", long-term at " + pc(LT) + (over ? ", surcharge with marginal relief" : "") + ", " + pc(CESS) + " cess; tax with the gain less tax without it", tax]);
        if (over) notes.push("The gain takes the firm over the surcharge line. Marginal relief is worked here by cutting the firm’s normal income first; check the figure near the line.");
      }

      // Rule 50: the part attributed to assets the firm keeps, deducted when it sells them later (section 72(5)).
      var attr = 0, cinc = pos(v.cinc), dinc = pos(v.dinc);
      if (gain > 0 && dinc > 0) {
        if (cinc > dinc) return { empty: true, emptySub: "The increase on assets the firm keeps can’t be more than the increase on all assets. Check them." };
        if (v.valuer) {
          attr = Math.round(gain * cinc / dinc);
          work.push(["Attributed to assets the firm keeps", "A × " + M(cinc) + " ÷ " + M(dinc) + " (rule 50(2))", attr]);
          notes.push("The " + M(attr) + " attributed to assets the firm keeps is deducted when it later sells them (section 72(5)). Report it in Form No. 27 by the due date of the firm’s return (rule 50(5) and (7)). No depreciation on the revalued part (rule 50(8)(b)).");
        } else {
          notes.push("Without a registered valuer’s report, the revaluation does not count for rule 50 (rule 50(8)(a)), so nothing is attributed to the assets the firm keeps.");
        }
      } else if (gain > 0 && reval + sg > 0) {
        notes.push("If the excess comes from revaluing assets the firm keeps, part of the gain may be deducted when it sells them later (rule 50, section 72(5)). Open “Attribution to assets the firm keeps” to work it out.");
      }
      if (s8note) notes.push(s8note);
      if (ent === "aop" && gain > 0) notes.push("An AOP or BOI is taxed at rates that depend on its members, so the tax is not worked out here.");
      notes.push("The gain is the firm’s income of the tax year the partner receives the money or asset, here " + YEAR + ". How the partner is taxed on what they get is not worked out here.");
      notes.push(info);

      var n = { d: d, gain: gain, st: stAmt, lt: ltAmt, tax: tax === null ? 0 : tax, attr: attr, s8: s8 === null ? 0 : s8 };
      if (gain <= 0) {
        return {
          verdict: "<em>No gain</em> for the firm under section 67(10)",
          sub: "The partner got " + M(money + fmv) + ", not more than the capital balance that counts, " + M(d) + ". A negative figure is taken as zero: no gain and no loss.",
          n: n, work: work, notes: notes,
          rows: [["Received (money and asset)", money + fmv], ["Capital balance that counts", d], ["Firm’s gain", 0]],
          text: "No section 67(10) gain: received " + M(money + fmv) + ", capital " + M(d) + "."
        };
      }
      var rows = [["Received (money and asset)", money + fmv], ["Capital balance that counts", d], ["Firm’s capital gain", gain]];
      if (tax !== null) rows.push(["Extra tax for the firm, with cess", tax]);
      if (attr) rows.push(["Of the gain, attributed to assets the firm keeps", attr]);
      return {
        verdict: "The firm’s capital gain: <em>" + M(gain) + "</em>" + (tax !== null ? ", extra tax <em>" + M(tax) + "</em>" : ""),
        sub: "The partner got " + M(money + fmv) + " against a capital balance of " + M(d) + " that counts" +
          (reval + sg ? " (revaluation and goodwill credits left out)" : "") + ". Section 67(10) taxes the excess as the firm’s capital gain in tax year " + YEAR + ".",
        n: n, rows: rows, work: work, notes: notes,
        next: "<p class=\"nx\"><b>Next:</b> " + a("advance-tax-calculator", "advance tax on it") + " · " + a("capital-gain-type-finder", "short-term or long-term?") + "</p>",
        share: "Partner exit: firm’s capital gain " + M(gain) + (tax !== null ? ", extra tax " + M(tax) : "") + ".",
        text: "Firm’s capital gain " + M(gain) + (tax !== null ? ", extra tax " + M(tax) : "") + ".",
        csv: [["Item", "Amount"]].concat(work.map(function (w) { return [w[0], w[2]]; }))
      };
    }
  });
})();
