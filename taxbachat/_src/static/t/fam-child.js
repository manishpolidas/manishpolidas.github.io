/* Child income clubbing: a minor child's income goes into one parent's return (section 99(1)(c)), ₹1,500 per child is
   exempt in the old regime (Schedule III item 17). The extra tax is TB.tax.compute with the child's income less without. */
(function () {
  var T = TB.T;

  // Tax for one parent, with the child's income added.
  function taxWith(reg, inc, i) {
    return TB.tax.compute({ regime: reg, other: inc + i.intr, div: i.div, stcg111a: i.st, ltcg112a: i.lt });
  }

  TB.tool({
    calc: function (v) {
      var intr = v.c_int || 0, dv = v.c_div || 0, st = v.c_stcg || 0, lt = v.c_ltcg || 0, work = v.c_work || 0, ppf = v.c_exempt || 0;
      var clubbable = intr + dv + st + lt;
      if (!clubbable && !work && !ppf) return { empty: true, emptySub: "Enter the child’s interest, dividends or gains to see whose return they go in." };
      var kids = Math.max(1, Math.round(v.kids || 1));
      var inc1 = v.p1inc || 0, inc2 = v.p2inc || 0;
      var who = v.whose === "p1" || v.whose === "p2" ? v.whose : (inc2 > inc1 ? "p2" : "p1");
      var reg = (who === "p1" ? v.p1reg : v.p2reg) === "old" ? "old" : "new", pinc = who === "p1" ? inc1 : inc2;
      var pname = who === "p1" ? "Parent 1" : "Parent 2";
      var active = !v.adult && !v.disab;

      // At 18 the same income is the child's own: tax in a return of their own (new regime, resident, no ₹1,500).
      var own = function (x) { return TB.tax.compute({ regime: "new", other: x.i + x.d, stcg111a: x.s, ltcg112a: x.l }).total; };
      var atEighteen = own({ i: intr, d: dv, s: st, l: lt });
      var ownNow = own({ i: work + (active ? 0 : intr), d: active ? 0 : dv, s: active ? 0 : st, l: active ? 0 : lt });

      var why = v.adult ? "The child is 18 or older, so the income is the child’s own and goes in the child’s return."
        : "The child has a disability under section 154, so none of the income is clubbed: it is the child’s own.";
      var exempt = 0, clubbed = 0, extra = 0, r = null, w0 = null, rest = { intr: 0, div: 0, st: 0, lt: 0 };
      if (active) {
        exempt = reg === "old" ? Math.min(clubbable, 1500 * kids) : 0;
        var left = exempt, take = function (x) { var u = Math.min(x, left); left -= u; return x - u; };
        rest = { intr: take(intr), div: take(dv), st: take(st), lt: take(lt) };
        clubbed = rest.intr + rest.div + rest.st + rest.lt;
        w0 = TB.tax.compute({ regime: reg, other: pinc });
        r = taxWith(reg, pinc, rest);
        extra = r.total - w0.total;
      }

      var verdict, sub;
      if (!active) {
        verdict = "None of it is added to a parent: <em>₹0</em> extra tax";
        sub = why;
      } else if (!clubbable) {
        verdict = "Nothing to club: <em>₹0</em> extra tax";
        sub = "PPF and Sukanya interest is exempt, and the child’s own work or skill income is the child’s.";
      } else {
        verdict = "Add <em>" + T.money(clubbed) + "</em> to " + pname + "’s return: <em>" + T.money(extra) + "</em> more tax";
        sub = (v.whose === "auto" || !v.whose ? pname + (inc1 === inc2 ? " (equal incomes, so Parent 1)" : " has the higher income") : pname + " maintains the child") +
          (exempt ? ", and ₹1,500 per child is exempt" : reg === "new" ? ", in the new regime where there is no ₹1,500 exemption" : "") + ".";
      }

      var rows = [];
      if (active) rows = [["Child’s income that is clubbed", clubbable], exempt ? ["Less the exemption, ₹1,500 per child", -exempt] : null,
        ["Added to " + pname, clubbed], ["Extra tax, with 4% cess", extra]];
      if (work) rows.push(["Child’s own-work income (the child’s return)", work]);
      if (ppf) rows.push(["PPF and Sukanya interest: exempt", ppf]);
      rows.push(["At 18, tax on the same income in the child’s own return", atEighteen]);

      var work2 = [];
      if (active) {
        work2.push(["Child’s interest, dividends and gains", "Each is clubbed with the parent", clubbable]);
        if (exempt) work2.push(["Less exemption", "₹1,500 for each of " + kids + " child" + (kids > 1 ? "ren" : "") + ", old regime, up to the income", -exempt]);
        work2.push([pname + "’s tax without it", T.money(pinc) + " in the " + reg + " regime", w0.total]);
        work2.push([pname + "’s tax with it", T.money(pinc + rest.intr + rest.div) + " at slab rates" + (rest.st + rest.lt ? " plus gains at special rates" : ""), r.total]);
        work2.push(["Extra tax", "With less without", extra]);
      }
      work2.push(["Tax if the child filed alone (at 18)", "New regime, resident, ₹4 lakh untaxed and the rebate", atEighteen]);

      return {
        verdict: verdict, sub: sub, rows: rows, work: work2,
        hint: reg === "new" && active && clubbable ? "<b>New regime:</b> the ₹1,500 per child is not allowed, so all the child’s income is added." : "",
        notes: ["A child’s own earnings from work, skill or talent are not clubbed. Interest on PPF and Sukanya Samriddhi is exempt in anyone’s hands.",
          "If the income is spread unevenly across children, a child with under ₹1,500 gets only that much exempt."],
        n: { clubbed: clubbed, exempt: exempt, extra: extra, parent: active ? who : "none", childTax: atEighteen, own: ownNow, clubbable: clubbable },
        share: "My child’s income of " + T.money(clubbable) + " adds " + T.money(extra) + " to my tax."
      };
    }
  });
})();
