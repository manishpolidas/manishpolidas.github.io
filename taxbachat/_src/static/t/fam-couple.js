/* Couple tax planner: two incomes, each person in the regime that costs them less, and the moves that cut the household's
   total: who invests under 80C, who pays the family health premium, how a joint home loan is split, who pays the rent.
   All tax comes from TB.tax.compute; this file only decides who claims what. */
(function () {
  var T = TB.T, CAP80C = TB.tax.L.c80, INT_CAP = TB.tax.L.home24b, D80 = TB.tax.L.d80, D80SR = TB.tax.L.d80Senior;

  function person(v, k) {
    var g = function (f) { return v[k + "_" + f] || 0; };
    return { sal: g("sal"), oth: g("oth"), gift: Math.min(g("gift"), g("oth")), basic: g("basic"), hra: g("hra"),
      f80: g("c80f"), i80: g("c80i"), dself: g("dself"), dpar: g("dpar"), psr: !!v[k + "_psr"] };
  }

  // One person's tax in both regimes, given what they claim in this plan, and the cheaper one.
  function tax(p, c) {
    var hraEx = 0;
    if (c.rent > 0 && p.hra > 0) hraEx = Math.max(0, Math.min(p.hra, c.rent - 0.1 * p.basic, (c.metro ? 0.5 : 0.4) * p.basic, p.sal));
    var c80 = Math.min(CAP80C, p.f80 + c.prin + c.i80);
    var d80 = Math.min(D80, c.dself) + Math.min(p.psr ? D80SR : D80, p.dpar);
    var oth = p.oth + c.club;
    var nw = TB.tax.compute({ regime: "new", salary: p.sal, other: oth });
    var od = TB.tax.compute({ regime: "old", salary: p.sal - hraEx, other: oth, hp: c.intr > 0 ? -Math.min(INT_CAP, c.intr) : 0, ded: c80 + d80 });
    var best = od.total < nw.total ? od : nw;
    return { nw: nw, od: od, best: best, reg: best === od ? "old" : "new", total: best.total, hraEx: hraEx, c80: c80, d80: d80 };
  }

  function make(v) {
    var A = person(v, "a"), B = person(v, "b");
    var P = A.i80 + B.i80, F = A.dself + B.dself, rent = v.rent || 0, metro = v.city !== "other";
    var hli = v.hl_int || 0, hlp = v.hl_prin || 0;
    var run = function (s) {
      var a = tax(A, { i80: s.x, dself: s.y, rent: s.rb === "a" ? rent : 0, metro: metro, intr: hli * s.sh / 100, prin: hlp * s.sh / 100, club: B.gift - A.gift });
      var b = tax(B, { i80: P - s.x, dself: F - s.y, rent: s.rb === "b" ? rent : 0, metro: metro, intr: hli * (100 - s.sh) / 100, prin: hlp * (100 - s.sh) / 100, club: A.gift - B.gift });
      return { a: a, b: b, total: a.total + b.total, s: s };
    };
    return { A: A, B: B, P: P, F: F, rent: rent, hli: hli, hlp: hlp, run: run };
  }

  // Try each lever in turn, nearest values to the current one first so a tie keeps things as they are.
  function plan(m, start, flexLoan) {
    var cur = Object.assign({}, start), best = m.run(cur);
    var near = function (list, at) { return list.slice().sort(function (p, q) { return Math.abs(p - at) - Math.abs(q - at); }); };
    var uniq = function (list) { var o = {}; return list.filter(function (x) { return !o[x] && (o[x] = 1); }); };
    var tryAll = function (key, cands) {
      near(uniq(cands), cur[key]).forEach(function (c) {
        if (c === cur[key]) return;
        var s = Object.assign({}, cur); s[key] = c;
        var r = m.run(s);
        if (r.total < best.total - 0.5) { best = r; cur = s; }
      });
    };
    for (var pass = 0; pass < 3; pass++) {
      var xs = [0, m.P], ys = [0, m.F, D80, D80SR], i;
      var sx = Math.max(5000, Math.ceil(m.P / 100 / 1000) * 1000), sy = Math.max(1000, Math.ceil(m.F / 100 / 1000) * 1000);
      for (i = 0; i <= m.P; i += sx) xs.push(i);
      xs.push(Math.max(0, Math.min(m.P, CAP80C - m.A.f80)), Math.max(0, Math.min(m.P, m.P - (CAP80C - m.B.f80))));
      for (i = 0; i <= m.F; i += sy) ys.push(i);
      ys = ys.filter(function (y) { return y >= 0 && y <= m.F; });
      tryAll("x", xs);
      tryAll("y", ys);
      if (flexLoan && (m.hli || m.hlp)) { var hs = []; for (i = 0; i <= 100; i += 10) hs.push(i); tryAll("sh", hs); }
      if (m.rent) tryAll("rb", ["a", "b"]);
    }
    return best;
  }

  var regName = function (r) { return r === "old" ? "old regime" : "new regime"; };

  TB.tool({
    calc: function (v) {
      var m = make(v);
      if (!m.A.sal && !m.A.oth && !m.B.sal && !m.B.oth) return { empty: true, emptySub: "Enter at least one salary or other income to start." };
      if (v.hl_sa > 100) return { empty: true, emptySub: "Your share of the home loan can’t be more than 100%." };
      var sh0 = v._given.hl_sa ? v.hl_sa : 50;
      var start = { x: m.A.i80, y: m.A.dself, sh: sh0, rb: v.rentby === "b" ? "b" : "a" };
      var before = m.run(start), after = plan(m, start, !!v.hl_flex), saving = before.total - after.total;
      var A = after.a, B = after.b, s = after.s;

      var verdict = saving > 0 ?
        "Planned this way, you save <em>" + T.money(saving) + "</em> a year as a couple" :
        "Your split is already the cheapest: <em>" + T.money(before.total) + "</em> in tax together";
      var sub = saving > 0 ? "The household pays " + T.money(after.total) + " instead of " + T.money(before.total) + ", with each of you in the regime that costs you less." :
        "Moving 80C, health premiums, the loan share or the rent between you doesn’t lower the total. " +
        (before.a.reg === "new" && before.b.reg === "new" ? "Both of you pay less in the new regime, where none of these claims apply." : "");

      var side = function (r) {
        return [["You", T.money(r.a.total) + ", " + regName(r.a.reg)], ["Your partner", T.money(r.b.total) + ", " + regName(r.b.reg)]];
      };
      var cmp = [{ label: "As you have it", value: T.money(before.total), rows: side(before), bar: Math.min(1, before.total / Math.max(before.total, 1)) },
        { label: "Planned", value: T.money(after.total), rows: side(after), win: saving > 0, bar: before.total ? after.total / before.total : 0 }];

      var moves = [];
      if (m.P) moves.push(["80C investments (ELSS, PPF, tax-saver FD)", "You " + T.money(start.x) + ", partner " + T.money(m.P - start.x),
        "You " + T.money(s.x) + ", partner " + T.money(m.P - s.x)]);
      if (m.F) moves.push(["Health premium for the family", "You " + T.money(start.y) + ", partner " + T.money(m.F - start.y),
        "You " + T.money(s.y) + ", partner " + T.money(m.F - s.y)]);
      if (m.hli || m.hlp) moves.push(["Home loan share", "You " + start.sh + "%, partner " + (100 - start.sh) + "%",
        "You " + s.sh + "%, partner " + (100 - s.sh) + "%" + (v.hl_flex ? "" : " (fixed: your deed and loan)")]);
      if (m.rent) moves.push(["Who pays the rent", start.rb === "a" ? "You" : "Your partner", s.rb === "a" ? "You" : "Your partner"]);
      var changed = moves.filter(function (r) { return r[1] !== r[2]; });

      var tbl = { head: ["Tax this year", "New regime", "Old regime", "Cheaper"],
        rows: [["You", A.nw.total, A.od.total, regName(A.reg)], ["Your partner", B.nw.total, B.od.total, regName(B.reg)]],
        foot: ["Together, cheaper regime each", A.nw.total + B.nw.total, A.od.total + B.od.total, after.total] };

      var html = "";
      if (moves.length) html += "<h3>The moves</h3><ul class=\"bullets\">" + moves.map(function (r) {
        return "<li><b>" + r[0] + ":</b> " + r[2] + (r[1] !== r[2] ? " (now: " + r[1] + ")" : " (unchanged)") + "</li>"; }).join("") + "</ul>";
      var notes = [];
      if (m.A.gift || m.B.gift) notes.push("Income from money your partner gave you is taxed in your partner’s hands (section 99), so " + T.money(m.A.gift) +
        " of yours is counted with your partner and " + T.money(m.B.gift) + " of your partner’s with you.");
      var over = function (p, r, who) {
        var want = p.f80 + r.prin + r.i80;
        return want > CAP80C ? who + " would put " + T.money(want) + " under 80C, which is more than the " + T.money(CAP80C) + " limit; the extra earns no deduction." : "";
      };
      [over(m.A, { prin: m.hlp * s.sh / 100, i80: s.x }, "You"), over(m.B, { prin: m.hlp * (100 - s.sh) / 100, i80: m.P - s.x }, "Your partner")]
        .forEach(function (x) { if (x) notes.push(x); });
      if (m.rent && (s.rb === "a" ? m.A.hra : m.B.hra) === 0) notes.push("The person paying the rent gets no HRA, so the rent gives no exemption. Rent paid to your spouse for a home you share is usually disallowed.");
      notes = notes.filter(Boolean);

      var work = [];
      [["You", A], ["Your partner", B]].forEach(function (pr) {
        work.push([pr[0] + ": " + regName(pr[1].reg) + " is cheaper", "New " + T.money(pr[1].nw.total) + ", old " + T.money(pr[1].od.total), ""]);
        if (pr[1].reg === "old" && pr[1].hraEx) work.push(["HRA exemption", "Least of HRA, rent less 10% of basic, 50% or 40% of basic", -pr[1].hraEx]);
        pr[1].best.lines.forEach(function (l) { work.push([l[0], "", l[1]]); });
      });
      work.push(["Household tax", "You plus your partner", after.total], ["Before the plan", "", before.total]);

      return { verdict: verdict, sub: sub, cmp: cmp, table: tbl, html: html, hint: changed.length ? "<b>What changes:</b> " + changed.map(function (r) { return r[0].toLowerCase() + " (" + r[2] + ")"; }).join("; ") + "." : "",
        notes: notes, work: work,
        n: { before: before.total, after: after.total, saving: saving, beforeA: before.a.total, beforeB: before.b.total, afterA: A.total, afterB: B.total,
          regA: A.reg, regB: B.reg, x: s.x, y: s.y, sh: s.sh, rb: s.rb, clubA: m.B.gift, clubB: m.A.gift },
        share: "Planned across two incomes, our household tax comes to " + T.money(after.total) + " (" + T.money(saving) + " less)." };
    }
  });
})();
