/* Child income clubbing: a minor child's income goes into one parent's return (section 99(1)(c)), ₹1,500 per child is
   exempt in the old regime (Schedule III item 17). The extra tax is TB.tax.compute with the child's income less without. */
(function () {
  var T = TB.T;

  // Tax for one parent, with the child's income added.
  function taxWith(reg, inc, i) {
    return TB.tax.compute({ regime: reg, other: inc + i.intr, div: i.div, stcg111a: i.st, ltcg112a: i.lt });
  }

  // round-96 F29: one answer from three questions: whose name it is in, who gave it, what it earns. Returns null when the
  // tax sum below should answer (no holder chosen, or a child under 18 with amounts typed in).
  var NAMES = { child: "your child", spouse: "your wife or husband", adult: "your son or daughter", sonwife: "your son’s wife", other: "that person", huf: "the HUF" };
  var L = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
  function quick(v, amounts) {
    var h = v.holder, g = v.giver || "me", k = v.kind || "int";
    if (!NAMES[h] || h === "child" && amounts && k !== "rent") return null;
    var they = NAMES[h], They = they.charAt(0).toUpperCase() + they.slice(1);
    var giver = g === "sp" ? "Your wife or husband" : "You", gift = g === "me" || g === "sp";
    var a = function (who, code, sub, rule, next) {
      return { verdict: who === "none" ? "<em>No one</em> pays tax on it" : "<em>" + (who === "giver" ? giver : who === "parent" ? "A parent" : They) + "</em> " + (who === "giver" && g !== "sp" ? "pay" : "pays") + " the tax",
        sub: sub, rows: [["The rule", rule]], next: next ? "<p><b>Next step:</b> " + next + "</p>" : "",
        notes: h === "adult" || h === "other" || h === "huf" || !gift ? [] : ["This is about a gift. If you were paid its full value, or lent it at a fair interest that is really paid, the answer can change."],
        n: { clubbed: 0, exempt: 0, extra: 0, parent: "none", childTax: 0, own: 0, clubbable: 0, payer: code } };
    };
    if (k === "ppf") return a("none", "none", "Interest on PPF and Sukanya Samriddhi is tax-free, whoever’s name it is in.", "Exempt income");
    if (h === "child") {
      var more = L("minor-disabled-or-talent-income-checker", "Check a child’s pay, disability or house");
      if (v.adult) return a("holder", "holder", "You ticked that the child is 18 or older all year, so the income is the child’s own.", "Section 99(1)(c) covers a minor child only");
      if (v.disab && k !== "rent") return a("holder", "holder", "You ticked that the child has a disability under section 154, so the income is the child’s own.", "Section 99(1)(c)(iii)", more);
      if (k === "work") return a("holder", "holder", "What a child earns from work, skill or talent is the child’s own. A parent files the return for the child if one is needed.", "Section 99(1)(c)(i) and (ii)", more);
      if (k === "rent" && gift) return a("giver", "giver", "A parent who gives a house to a child under 18 is still treated as its owner, so the rent is taxed as that parent’s. A married daughter is left out of this rule.", "Section 25(a)", more);
      return a("parent", "parent", "It is added to the income of the parent who earns more, " + (g === "own" ? "even on the child’s own savings (the cautious reading)" : "whoever gave the money") +
        ". If the marriage has ended, it goes to the parent who maintains the child. A child with a disability under section 154 is left out.", "Section 99(1)(c)",
        k === "rent" ? more : "open “Child under 18: work out the extra tax” in the form and type what the money earned.");
    }
    var self = function (sub, rule, next) { return a("holder", "holder", sub, rule, next); };
    if (k === "work") return self("Pay, fees and prizes are taxed as the income of the person who earned them." + (h === "spouse" ? " One exception: pay from a business in which you hold a big share." : ""),
      h === "spouse" ? "Section 99(1)(a)(i) is the exception" : "Their own income", h === "spouse" ? L("spouse-salary-from-family-business-checker", "Does your own business pay your spouse?") : "");
    if (g === "own") return self("It is their own money, so what it earns is theirs too.", "No clubbing rule");
    if (h === "adult" || h === "other") return self("You can give money to " + (h === "adult" ? "a son or daughter of 18 or older" : "a parent, brother, sister or friend") +
      ", and what it earns is theirs. This changes if the giver can take the money back, or gave only the income.", "No clubbing rule; sections 96 to 98 are the exceptions", L("gift-tax-calculator", "Is the gift itself taxed?"));
    if (g === "rel") return self("The gift came from someone else, so what it earns is not added to your income. If the money came from you and was only passed through them, it is still yours.",
      "Section 99(1) covers gifts made directly or indirectly", L("gift-tax-calculator", "Is the gift itself taxed?"));
    if (h === "spouse" && g === "sp") return self("It is in the name of the person whose money it was, so it is their own income.", "No clubbing rule");
    var own = g === "sp" ? "their" : "your";
    return a("giver", "giver", "A gift to " + (h === "spouse" ? "a wife or husband" : h === "huf" ? "one’s own HUF" : "a son’s wife") + " does not move the tax. What it earns is added to " + own + " income" +
      (h === "spouse" ? ", unless you live apart under an agreement" : "") + ".",
      h === "huf" ? "Section 99(3)" : h === "sonwife" ? "Section 99(1)(b)" : k === "rent" ? "Sections 25(a) and 99(1)(a)(ii)" : "Section 99(1)(a)(ii)",
      L("whose-income-is-it-clubbing-checker", "Work out how much more tax"));
  }

  TB.tool({
    render: function (r, v) {
      var m = document.getElementById("fc-more");
      if (m) m.hidden = !!v.holder && (v.holder !== "child" || v.kind === "rent");
    },
    calc: function (v) {
      var intr = v.c_int || 0, dv = v.c_div || 0, st = v.c_stcg || 0, lt = v.c_ltcg || 0, work = v.c_work || 0, ppf = v.c_exempt || 0;
      var clubbable = intr + dv + st + lt;
      var q = quick(v, clubbable || work || ppf);
      if (q) return q;
      if (!clubbable && !work && !ppf) return { empty: true, emptySub: "" };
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
