/* Couple tax split optimiser (tools/couple_split.py has the sources, read in the Gazette text of the Income-tax Act, 2025
   and the Income-tax Rules, 2026). Tries every split, in steps of 10%, of four shared items between two spouses:
   a joint home loan (section 22(1)(b), (2) interest on a self-occupied home, TB.tax.L.home24b each, old regime only;
   section 24 co-owners; principal in section 123 within TB.tax.L.c80), rent paid to parents (HRA, rule 279: least of
   the HRA, rent less a tenth of salary, 50% or 40% of salary), the family health premium (section 126(2)(a),
   TB.tax.L.d80 or d80Senior) and 80C investments still to make. Each spouse's tax from TB.tax.compute, in the regime
   they chose or the cheaper one. Income from money one spouse gave the other is moved to the giver first (section
   99(1)(a)(ii)). Keeps the cheapest split for the household, the one nearest today's split on a tie. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var pc = function (x) { return R(x * 100) + "%"; };
  var share = function (v, k, dflt) { return v._given[k] ? Math.max(0, Math.min(100, v[k])) / 100 : dflt; };
  var STEPS = [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1];

  function person(v, k) {
    var g = function (f) { return v[k + "_" + f] || 0; };
    return { sal: g("sal"), oth: g("oth"), age: g("age"), basic: g("basic"), hra: g("hra"), c80: g("c80"),
      club: Math.min(g("club"), g("oth")), reg: v[k + "_reg"] === "new" || v[k + "_reg"] === "old" ? v[k + "_reg"] : "auto" };
  }

  // Tax for one spouse taking share s (0 to 1) of each item; nw is that spouse's new-regime result (no deductions).
  function taxOf(p, oth, c, s, nw) {
    var intr = c.int * s.h, prin = c.prin * s.h, rent = c.rent * s.r;
    var hraEx = rent > 0 && p.hra > 0 ? Math.max(0, Math.min(p.hra, rent - 0.1 * p.basic, (c.metro ? 0.5 : 0.4) * p.basic, p.sal)) : 0;
    var c80 = Math.min(L.c80, p.c80 + prin + c.inv * s.i);
    var d80 = Math.min(c.cap, c.hp * s.p);
    var hp = -Math.min(L.home24b, intr);
    var od = TB.tax.compute({ regime: "old", age: p.age, salary: p.sal - hraEx, other: oth, hp: hp, dedOld: c80 + d80 });
    var pick = p.reg === "new" ? nw : p.reg === "old" ? od : (od.total < nw.total ? od : nw);
    return { od: od, nw: nw, pick: pick, reg: pick === od ? "old" : "new", total: pick.total, hraEx: R(hraEx), c80: R(c80), d80: R(d80), intr: R(-hp), intAll: R(intr) };
  }

  TB.tool({
    calc: function (v) {
      var A = person(v, "a"), B = person(v, "b");
      if (!A.sal && !A.oth) return { empty: true, emptySub: "Enter the first spouse’s salary or other income." };
      if (!B.sal && !B.oth) return { empty: true, emptySub: "Enter the second spouse’s salary or other income." };
      var c = { int: v.hl_int || 0, prin: v.hl_prin || 0, rent: v.rent || 0, metro: v.city !== "other", hp: v.hp || 0,
        inv: v.inv || 0, cap: v.hp_sr ? L.d80Senior : L.d80 };
      // Clubbing first: income from money the other spouse gave moves to the giver.
      var othA = A.oth - A.club + B.club, othB = B.oth - B.club + A.club;
      var nwA = TB.tax.compute({ regime: "new", age: A.age, salary: A.sal, other: othA });
      var nwB = TB.tax.compute({ regime: "new", age: B.age, salary: B.sal, other: othB });
      var own = share(v, "hl_own", 0.5), pay = share(v, "hl_pay", own);
      var now = { h: own, r: share(v, "rent_a", 1), p: share(v, "hp_a", 1), i: share(v, "inv_a", 1) };
      var inv = function (s) { return { h: 1 - s.h, r: 1 - s.r, p: 1 - s.p, i: 1 - s.i }; };
      var run = function (s) {
        var x = taxOf(A, othA, c, s, nwA), y = taxOf(B, othB, c, inv(s), nwB);
        return { s: s, A: x, B: y, total: x.total + y.total };
      };
      var cur = run(now), best = cur;
      var dist = function (s) { return Math.abs(s.h - now.h) + Math.abs(s.r - now.r) + Math.abs(s.p - now.p) + Math.abs(s.i - now.i); };
      var hs = v.hl_flex && (c.int || c.prin) ? STEPS : [now.h], rs = c.rent ? STEPS : [now.r], ps = c.hp ? STEPS : [now.p], is = c.inv ? STEPS : [now.i];
      hs.forEach(function (h) { rs.forEach(function (r) { ps.forEach(function (p) { is.forEach(function (i) {
        var t = run({ h: h, r: r, p: p, i: i });
        if (t.total < best.total - 0.5 || (Math.abs(t.total - best.total) <= 0.5 && dist(t.s) < dist(best.s) - 1e-9)) best = t;
      }); }); }); });
      var save = cur.total - best.total, bs = best.s;

      var line = function (lbl, k, amt) { return amt ? [lbl, pc(now[k]) + " / " + pc(1 - now[k]), pc(bs[k]) + " / " + pc(1 - bs[k])] : null; };
      var split = [line("Home loan: ownership and claim", "h", c.int + c.prin), line("Rent paid to parents", "r", c.rent),
        line("Family health premium", "p", c.hp), line("80C investments still to make", "i", c.inv)].filter(Boolean);

      var warn = [];
      if (c.int || c.prin) {
        if (Math.abs(pay - own) > 0.005) warn.push("<b>Home loan: ownership and payment differ.</b> The first spouse owns " + pc(own) + " but pays " + pc(pay) + " of the EMIs. Co-owners are taxed on their own share (section 24), and a co-owner commonly claims interest and principal only in the share they both own and pay. Make the payments match the deed, from each one’s own account.");
        if (v.hl_flex && Math.abs(bs.h - own) > 0.005) warn.push("<b>Home loan split.</b> The best split needs the first spouse to own and pay " + pc(bs.h) + " (the second " + pc(1 - bs.h) + "). That works only for a new home or loan where both are co-owners on the deed and co-borrowers on the loan, each paying their share of the EMIs from their own account.");
        [["First spouse", best.A], ["Second spouse", best.B]].forEach(function (x) {
          if (x[1].intAll > L.home24b) warn.push(x[0] + "’s share of the interest, " + M(x[1].intAll) + ", is over the " + M(L.home24b) + " limit for a home you live in; the rest is lost.");
        });
        if (c.int && best.A.reg === "new" && best.B.reg === "new") warn.push("Both of you are in the new regime, where interest on a home you live in is not deducted.");
      }
      if (c.rent) {
        warn.push("<b>Rent to parents.</b> The spouse who claims HRA must pay the rent from their own account to a parent who owns the house, and the parent shows it as their income. Give the employer the landlord’s PAN and relationship when the year’s rent passes the limit in rule 205. See the " + a("rent-to-parents-calculator", "rent to parents calculator") + ".");
        if (c.int) warn.push("Claiming HRA and interest on a home you live in at the same time is usually questioned unless your own home is in another place; check before you claim both.");
        if (bs.r > 0 && bs.r < 1) warn.push("The best split shares the rent. Each of you can claim only the rent you actually pay; keep separate transfers.");
      }
      if (c.hp) warn.push("<b>Health premium.</b> Whoever pays claims it, up to " + M(c.cap) + " each for self, spouse and children; pay it from that spouse’s own account, not in cash.");
      if (c.inv && Math.abs(bs.i - now.i) > 0.005) warn.push("<b>Investments.</b> Moving 80C investments works only if the spouse invests their own money. If one gives the other money to invest, the income it earns is taxed as the giver’s (section 99(1)(a)(ii)); see the " + a("whose-income-is-it-clubbing-checker", "clubbing checker") + ".");
      if (A.club || B.club) warn.push("<b>Clubbing.</b> " + M(A.club + B.club) + " of income from money one spouse gave the other is taxed in the giver’s hands here.");

      var who = function (r, nm) { return [nm + ": " + r.reg + " regime", r.total]; };
      var work = [];
      [["First spouse", best.A, A], ["Second spouse", best.B, B]].forEach(function (x) {
        var r = x[1];
        work.push([x[0] + ", new regime", "Salary less the standard deduction, plus other income", r.nw.total]);
        work.push([x[0] + ", old regime", "HRA exempt " + M(r.hraEx) + ", interest " + M(r.intr) + ", 80C " + M(r.c80) + ", health " + M(r.d80), r.od.total]);
      });

      var res = {
        verdict: save > 0 ? "The best split saves the household <em>" + M(save) + "</em>" : "Your split is already the cheapest: <em>" + M(cur.total) + "</em>",
        sub: "Household tax now " + M(cur.total) + "; with the best split " + M(best.total) + ".",
        cmp: [
          { label: "Now", value: cur.total, win: save <= 0, rows: [who(cur.A, "First"), who(cur.B, "Second")] },
          { label: "Best split", value: best.total, win: save > 0, rows: [who(best.A, "First"), who(best.B, "Second")] }
        ],
        rows: [["First spouse’s tax with the best split", best.A.total], ["Second spouse’s tax with the best split", best.B.total], ["Household saving", save]],
        hint: warn.join("<br>"),
        work: work,
        notes: ["Splits are tried in steps of 10%. Each spouse is put in the regime chosen, or the cheaper one if left on “Either”. The home is taken as one you live in, bought with a loan both of you are on.",
          "The tax figures are from this site’s tables for tax year 2026-27 and count only the items on this page. Check the paperwork (deed, loan, payments) before changing who claims what."],
        n: { now: cur.total, best: best.total, save: save, h: R(bs.h * 100), r: R(bs.r * 100), p: R(bs.p * 100), i: R(bs.i * 100),
          aBest: best.A.total, bBest: best.B.total, aNow: cur.A.total, bNow: cur.B.total },
        share: "Our household tax for 2026-27: " + M(cur.total) + " now, " + M(best.total) + " with the best split.",
        csv: [["Item", "Now (first spouse share)", "Best (first spouse share)"]].concat(split.map(function (r) { return [r[0], r[1], r[2]]; }))
          .concat([["Household tax", cur.total, best.total]])
      };
      if (split.length) res.table = { head: ["Item (first / second spouse)", "Now", "Best"], rows: split };
      return res;
    }
  });
})();
