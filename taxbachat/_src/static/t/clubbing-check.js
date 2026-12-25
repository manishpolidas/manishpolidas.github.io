/* Whose income is it? Clubbing checker. Income from an asset given to a spouse (section 99(1)(a)(ii)), a son's wife
   (99(1)(b)) or an HUF (99(3)) otherwise than for adequate consideration goes in the giver's return; income given away
   without the asset (section 96) or from a revocable transfer (97(1), 98) too. Capital put into a business or firm:
   only income × capital from the gift ÷ total capital, both on the first day of the tax year (99(2), as amended by the
   Finance Act, 2026, section 45). A minor child's income is left to child-income-clubbing-calculator. The giver's
   extra tax is TB.tax.compute with the clubbed income less without. */
(function () {
  var T = TB.T;
  var WHO = { spouse: "your spouse", sonwife: "your son’s wife", huf: "the HUF", other: "the receiver" };

  // Is the income from the asset itself the giver's? Returns [clubbed, rule, why].
  function decide(v) {
    var to = v.to, cons = v.cons || "gift", when = v.when || "married";
    var paid = cons === "full" || cons === "loan";
    if (v.inconly) return [true, "Section 96", "You gave the income and kept the asset, so the income is still yours."];
    if (v.rev) return [true, "Sections 97(1) and 98", "You can take the asset or its income back, so the transfer is revocable and the income is yours."];
    if (to === "other") return [false, "No clubbing rule", "No clubbing rule covers an adult child, a parent, a brother or sister or a friend: the income is theirs."];
    if (paid) return [false, to === "huf" ? "Section 99(3)" : to === "sonwife" ? "Section 99(1)(b)" : "Section 99(1)(a)(ii)",
      cons === "loan" ? "A genuine loan at a fair interest, actually paid, is commonly treated as not a transfer of the asset, so the income is the borrower’s."
        : "You got adequate consideration for it, so the clubbing rule does not apply."];
    if (to === "huf") {
      if (v.pre69) return [false, "Section 99(4)", "Property put into the HUF on or before 31 December 1969 is outside section 99(3)."];
      return [true, "Section 99(3)(i)", "You put your own property into the HUF without adequate consideration, so its income is yours."];
    }
    var rule = to === "sonwife" ? "Section 99(1)(b)" : "Section 99(1)(a)(ii)";
    if (when === "before") return [false, rule, "It was given before the marriage, when the receiver was not yet " + (to === "sonwife" ? "your son’s wife" : "your spouse") + ". This is the common reading; the Act does not say so in words."];
    if (when === "ended") return [false, rule, "The marriage has ended, so the receiver is no longer " + (to === "sonwife" ? "your son’s wife" : "your spouse") + ". Income before the divorce was clubbed; check the year of the divorce with a chartered accountant."];
    if (when === "apart" && to === "spouse") return [false, rule, "Assets given under an agreement to live apart are left out of section 99(1)(a)(ii)."];
    return [true, rule, "Given to " + WHO[to] + " " + (cons === "freeloan" ? "as a loan without fair interest, which the tool treats as" : cons === "part" ? "for less than its value, which is" : "as a gift, which is") +
      " a transfer “otherwise than for adequate consideration”, so the income is yours."];
  }

  TB.tool({
    calc: function (v) {
      var to = v.to || "spouse";
      if (to === "minor") return {
        verdict: "A minor child’s income has its own rule",
        sub: "It goes to the parent who earns more, with ₹1,500 per child exempt in the old regime (section 99(1)(c)). Use the " +
          '<a href="' + TB.base + 'child-income-clubbing-calculator/">child income clubbing calculator</a>.',
        n: { toGiver: 0, toReceiver: 0, extra: 0, clubbed: false, rule: "Section 99(1)(c)", frac: 0 }
      };
      var inc = v.inc || 0, dv = v.div || 0, st = v.st || 0, lt = v.lt || 0, reinv = v.reinv || 0;
      var B = v.b_inc || 0, C = v.b_cap || 0, D = v.b_tot || 0;
      var hsp = to === "huf" ? v.h_sp || 0 : 0, hoth = to === "huf" ? v.h_oth || 0 : 0;
      if (!inc && !dv && !st && !lt && !reinv && !B && !hsp && !hoth)
        return { empty: true, emptySub: "Enter what the money or property earned to see whose return it goes in." };

      var d = decide(v), clubbed = d[0], rule = d[1], why = d[2];
      var them = WHO[to], Them = them.charAt(0).toUpperCase() + them.slice(1);
      var mine = "Your return", theirs = Them + "’s return";
      var table = [], work = [], hint = "";
      var g = { slab: 0, st: 0, lt: 0 }, r = 0;
      function line(label, amt, toMe, why2) {
        if (!amt) return;
        table.push([label, amt, toMe ? mine : theirs, why2]);
        if (!toMe) r += amt;
      }
      line("Interest, rent and other slab-rate income", inc, clubbed, rule);
      line("Dividends", dv, clubbed, rule);
      line("Short-term gains on shares and equity funds", st, clubbed, rule);
      line("Long-term gains on shares and equity funds", lt, clubbed, rule);
      if (clubbed) { g.slab += inc + dv; g.st += st; g.lt += lt; }

      // Business or firm: 99(2) for a spouse or son's wife under 99(1)(a)(ii) or (b); otherwise all of it follows the rule.
      var frac = 0, A = 0;
      if (B) {
        var pro = clubbed && (rule === "Section 99(1)(a)(ii)" || rule === "Section 99(1)(b)");
        if (pro) {
          if (D < C) { hint = "<b>Total capital</b> can’t be less than the capital from your gift, so the tool used the gift’s capital as the total."; D = C; }
          frac = D > 0 ? C / D : 0;
          A = Math.round(B * frac);
          work.push(["Business share that is yours", "Section 99(2): " + T.money(B) + " × " + T.money(C) + " ÷ " + T.money(D), A]);
          line("Business or firm income from your gift’s capital", A, true, "Section 99(2)");
          line("The rest of the business or firm income", B - A, false, "Their own capital");
          if (!C) hint = "<b>No capital from your gift on 1 April:</b> enter it to see your share. Without it, none of the business income is yours.";
        } else {
          A = clubbed ? B : 0;
          frac = clubbed ? 1 : 0;
          line("Business or firm income", B, clubbed, rule);
        }
        g.slab += A;
      }

      // HUF partition: the spouse's share of converted property is clubbed (99(3)(ii)); other members' is theirs.
      if (hsp) { var sp = clubbed; line("After partition: your spouse’s share", hsp, sp, sp ? "Section 99(3)(ii)" : rule); if (sp) g.slab += hsp; }
      if (hoth) table.push(["After partition: other members’ shares", hoth, "Each member’s own return", "Not your spouse"]);
      line("Income from income reinvested earlier", reinv, false, "Not from the asset you gave");

      var toMe = g.slab + g.st + g.lt;
      var gi = v.g_inc || 0, reg = v.g_reg === "old" ? "old" : "new";
      var extra = 0, w0 = null, w1 = null, loss = g.slab < 0;
      if (toMe > 0 && !loss) {
        w0 = TB.tax.compute({ regime: reg, other: gi });
        w1 = TB.tax.compute({ regime: reg, other: gi + g.slab, stcg111a: g.st, ltcg112a: g.lt });
        extra = Math.max(0, w1.total - w0.total);
      }

      var verdict, sub;
      if (loss) {
        verdict = "A loss of <em>" + T.money(-g.slab) + "</em> goes in your return";
        sub = "“Income” includes loss (section 99(5)(d)). How you set it off depends on the rest of your income, so no tax figure is shown.";
      } else if (toMe > 0) {
        verdict = "<em>" + T.money(toMe) + "</em> goes in your return: <em>" + T.money(extra) + "</em> more tax";
        sub = why + (r ? " " + T.money(r) + " stays in " + theirs.charAt(0).toLowerCase() + theirs.slice(1) + "." : "");
      } else {
        verdict = "None of it is yours: <em>" + T.money(r + hoth) + "</em> goes in " + (hoth && !r ? "the members’ returns" : theirs.charAt(0).toLowerCase() + theirs.slice(1));
        sub = why;
      }

      work.unshift(["The rule", rule + ". " + why, ""]);
      if (w0) {
        work.push(["Your tax without it", T.money(gi) + " in the " + reg + " regime, with cess", w0.total]);
        work.push(["Your tax with it", T.money(gi + g.slab) + " at slab rates" + (g.st + g.lt ? " plus gains at their own rates" : ""), w1.total]);
        work.push(["Extra tax", "With less without", extra]);
      }

      var notes = ["The person in whose name the asset stands can be asked to pay the part of your tax that comes from this income (section 100)."];
      if (reinv) notes.push("Income earned on reinvested income is commonly treated as the receiver’s own; the Act does not say so in words.");
      if (v.cons === "part" && clubbed) notes.push("Paid less than its value: the tool clubs all the income. Whether only a part should be clubbed is not settled.");
      if (v.cons === "freeloan" && clubbed) notes.push("An interest-free loan: the tool treats it as clubbed, the cautious view. A loan at a fair interest, actually paid, is usually not.");
      if (to === "sonwife" && v.when === "apart") notes.push("The live-apart exception is for a spouse only; section 99(1)(b) for a son’s wife has none.");

      return {
        verdict: verdict, sub: sub,
        table: { head: ["Income", "Amount", "Goes in", "Why"], rows: table },
        rows: [["Goes in your return", toMe], ["Goes in " + (to === "huf" ? "the HUF’s or members’ returns" : them + "’s return"), r + hoth],
          toMe > 0 && !loss ? ["Your extra tax, with 4% cess", extra] : null, B && frac && frac < 1 ? ["Your share of the business income", Math.round(frac * 1000) / 10 + "%"] : null],
        work: work, hint: hint, notes: notes,
        n: { toGiver: toMe, toReceiver: r + hoth, extra: extra, clubbed: clubbed, rule: rule, frac: Math.round(frac * 10000) / 10000, bizMine: A },
        share: "Clubbing check: " + T.money(toMe) + " of this income goes in my return, " + T.money(extra) + " more tax."
      };
    }
  });
})();
