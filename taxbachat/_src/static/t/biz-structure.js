/* Sole proprietor, firm (or LLP) or small private company: the tax on the same business profit, tax year 2026-27.
   Entity rates: TB.tax.ENTITY (static/tax.js, Finance Act, 2026 and section 200 of the Income-tax Act, 2025).
   Partners' pay limit: section 35(e), the RULE of tools/partner_pay.py through TB.T.data().
   Presumptive scheme: TB.auditRule (t/audit-rule.js), the helper the presumptive and audit pages share.
   Personal tax: TB.tax.both, the cheaper regime for each owner. */
(function () {
  var T = TB.T, D = T.data(), R = D.rule;
  var pos = function (x) { return Math.max(0, +x || 0); };

  // Tax on an entity's income: flat rate, surcharge by the highest line passed, marginal relief at each line above 0,
  // then cess. e: { rate, sur: [[line, rate], ...] }.
  function entTax(x, e) {
    if (!(x > 0)) return 0;
    var r = e.rate;
    var surAt = function (y) { var s = 0; e.sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * r * (1 + surAt(x));
    e.sur.forEach(function (l) {
      if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * r * (1 + surAt(l[0])) + (x - l[0]));
    });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }

  // The most a firm can deduct for all working partners' pay on this book profit (section 35(e)(iii)).
  function payLimit(book) {
    if (book <= R.slab) return Math.max(R.floor, book * R.pct1 / 100);
    return Math.max(R.floor, R.slab * R.pct1 / 100) + (book - R.slab) * R.pct2 / 100;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, E = TB.tax.ENTITY;
      var P = Math.round(pos(v.pr));
      if (!P) return { empty: true, emptySub: "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero." };
      var n = Math.min(50, Math.max(1, Math.round(+v.own || 1)));
      var oth = pos(v.oth), ded = pos(v.ded), age = +v.age || 0;

      // One owner's tax, the cheaper regime, and the extra over their tax on other income alone.
      var cache = {};
      function own(sal, biz, div) {
        var k = sal + "|" + biz + "|" + div;
        if (cache[k] == null) {
          var b = TB.tax.both({ age: age, resident: true, salary: sal, other: oth + biz, div: div, dedOld: ded, dedNew: 0 });
          cache[k] = { tax: b[b.best].total, best: b.best };
        }
        return cache[k];
      }
      var base = own(0, 0, 0).tax;
      var extra = function (sal, biz, div) { return own(sal, biz, div).tax - base; };
      var rg = function (x) { return x === "new" ? "new regime" : "old regime"; };
      var hints = [], notes = [], work = [];

      // ---- (a) sole proprietor: one owner, the whole profit
      var sole = extra(0, P, 0), soleRg = own(0, P, 0).best;
      work.push(["Sole proprietor: business income", "The whole profit, taxed to one owner", P]);
      work.push(["Sole proprietor: tax", "Slab rates, " + rg(soleRg) + ", over the tax on other income alone", sole]);
      var pres = null, deemed = 0, turn = pos(v.turn), cash = Math.min(turn, pos(v.cash));
      if (turn) {
        var kind = v.kind === "prof" ? "prof" : "biz";
        var ar = TB.auditRule({ kind: kind, turnover: turn, cash: cash, listed: true });
        deemed = ar.deemed;
        if (!ar.scope) hints.push("<b>Presumptive tax isn’t open.</b> " + (kind === "biz" ? "Turnover" : "Receipts") + " of " + T.lakh(turn) + " is over the scheme’s " + T.lakh(ar.plim) + " limit.");
        else if (deemed >= P) hints.push("<b>Presumptive tax doesn’t help here.</b> The scheme takes your profit as at least " + T.money(deemed) + ", more than your " + T.money(P) + ". Declaring less needs books of account, and possibly an audit.");
        else {
          pres = extra(0, deemed, 0);
          work.push(["Sole proprietor, presumptive: profit taken", kind === "biz" ? "6% of receipts by bank or UPI, 8% of cash" : "50% of gross receipts", deemed]);
          work.push(["Sole proprietor, presumptive: tax", "Slab rates, " + rg(own(0, deemed, 0).best), pres]);
        }
        if (turn < P) hints.push("Your turnover is less than your profit. Check the two figures.");
      }

      // ---- (b) firm or LLP: needs two or more partners
      var F = null;
      if (n >= 2) {
        var cap = pos(v.cap), ir = g.ir ? pos(v.ir) : R.intMax, irUse = Math.min(ir, R.intMax);
        var intr = Math.round(cap * irUse / 100);
        if (intr > P) { notes.push("Interest of " + T.money(intr) + " on the capital is more than the profit; only " + T.money(P) + " is taken as paid."); intr = P; }
        if (ir > R.intMax) notes.push("Interest above " + R.intMax + "% a year isn’t deductible by the firm, so " + R.intMax + "% is used.");
        var book = P - intr, lim = Math.round(payLimit(book));
        var remIn = g.rem ? Math.round(pos(v.rem)) : null;
        var rem = remIn == null ? Math.max(0, Math.min(lim, book)) : Math.min(remIn, lim);
        if (remIn != null && remIn > lim) notes.push("Partners’ pay of " + T.money(remIn) + " is over the " + T.money(lim) + " limit: the firm deducts " + T.money(lim) + ", and the rest is taxed in the firm.");
        var ftx = book - rem, fTax = entTax(ftx, E.firm);
        var each = (rem + intr) / n, pEach = extra(0, Math.round(each), 0), pTax = pEach * n;
        var share = P - intr - rem - fTax;
        F = { intr: intr, book: book, lim: lim, rem: rem, taxable: ftx, tax: fTax, pTax: pTax, total: fTax + pTax, rg: own(0, Math.round(each), 0).best };
        work.push(["Firm: interest on capital", T.money(cap) + " × " + irUse + "%", intr]);
        work.push(["Firm: book profit", "Profit less interest", book]);
        work.push(["Firm: limit on partners’ pay", book <= R.slab ? "Higher of " + T.money(R.floor) + " or " + R.pct1 + "% of book profit" : "Higher of " + T.money(R.floor) + " or " + R.pct1 + "% of " + T.money(R.slab) + ", plus " + R.pct2 + "% of the rest", lim]);
        work.push(["Firm: partners’ pay deducted", remIn == null ? "The most it can deduct, up to the book profit" : "What you entered, up to the limit", rem]);
        work.push(["Firm: taxable profit", "Book profit less partners’ pay", ftx]);
        work.push(["Firm: tax", Math.round(E.firm.rate * 100) + "%" + (ftx > E.firm.sur[0][0] ? " with surcharge and marginal relief" : "") + ", with cess", fTax]);
        work.push(["Partners: tax on pay and interest", n + " × " + T.money(pEach) + " (each taxed on " + T.money(Math.round(each)) + ", " + rg(F.rg) + ")", pTax]);
        if (share > 0) work.push(["Partners: share of profit", "Tax-free in their hands", share]);
        if (ftx < 0) notes.push("The firm has a loss of " + T.money(-ftx) + " after partners’ pay: no tax for it this year; the loss can be carried forward.");
      } else hints.push("<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.");

      // ---- (c) company: salary S (deducted), section 200 or normal rate on the rest, dividend or kept
      var keepIn = v.pay === "none";
      function company(S) {
        var ti = P - S, t200 = entTax(ti, E.company200), tN = entTax(ti, E.company);
        var ct = Math.min(t200, tN), after = Math.max(0, ti - ct), dv = keepIn ? 0 : after;
        var s1 = Math.round(S / n), d1 = Math.round(dv / n), dirE = extra(s1, 0, d1);
        return { S: S, ti: ti, t200: t200, tN: tN, ct: ct, use200: t200 <= tN, div: dv, kept: keepIn ? after : 0,
          dEach: dirE, dTax: dirE * n, total: ct + dirE * n, rg: own(s1, 0, d1).best, s1: s1, d1: d1 };
      }
      var C, searched = false;
      if (g.csal) {
        var S0 = Math.round(pos(v.csal));
        if (S0 > P) notes.push("Salary of " + T.money(S0) + " is more than the profit; " + T.money(P) + " is used, so the company has no taxable profit.");
        C = company(Math.min(S0, P));
      } else if (keepIn) C = company(0);
      else {
        searched = true;
        for (var k = 0; k <= 100; k++) {
          var c = company(Math.round(P * k / 100));
          if (!C || c.total < C.total) C = c;
        }
      }
      work.push(["Company: directors’ salary", searched ? "The split with the least tax, of every 1% step" : (g.csal ? "What you entered" : "None"), C.S]);
      work.push(["Company: taxable profit", "Profit less salary", C.ti]);
      work.push(["Company: tax", C.use200 ? "Section 200: " + Math.round(E.company200.rate * 100) + "% with a flat " + Math.round(E.company200.sur[0][1] * 100) + "% surcharge and cess" : "Normal rate with cess", C.ct]);
      if (C.ti > 0) work.push(["Company: tax at the normal rate, for comparison", Math.round(E.company.rate * 100) + "% for turnover up to ₹400 crore, with cess", C.tN]);
      work.push([keepIn ? "Company: profit kept after its tax" : "Company: dividend paid out", keepIn ? "Not paid out this year" : "All the profit left after its tax", keepIn ? C.kept : C.div]);
      work.push(["Directors: tax on salary and dividend", n + " × " + T.money(C.dEach) + " (each " + T.money(C.s1) + " salary, " + T.money(C.d1) + " dividend, " + rg(C.rg) + ")", C.dTax]);

      // ---- compare
      var soleBest = pres != null && pres < sole ? pres : sole;
      var list = [["Sole proprietor" + (pres != null && pres < sole ? " (presumptive)" : ""), soleBest, "sole"]];
      if (F) list.push(["Firm or LLP", F.total, "firm"]);
      list.push(["Private company", C.total, "co"]);
      var ranked = list.filter(function (x) { return !(x[2] === "co" && C.kept > 0); }).sort(function (a, b) { return a[1] - b[1]; });
      var win = ranked[0], next = ranked[1];
      var verdict = next ? win[0] + " pays the least tax: <em>" + T.money(win[1]) + "</em>" : "Tax as a " + win[0].toLowerCase() + ": <em>" + T.money(win[1]) + "</em>";
      var sub = next ? T.money(next[1] - win[1]) + " a year less than " + next[0].toLowerCase().replace("llp", "LLP") + ", on a profit of " + T.money(P) + "." : "";
      if (C.kept > 0) hints.push("<b>The company keeps " + T.money(C.kept) + ".</b> Its tax so far is " + T.money(C.total) + ", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates. So the company isn’t ranked here.");
      if (C.S > 0) hints.push("<b>Directors’ salary must be reasonable.</b> " + T.money(C.s1) + " each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed (section 36(2)).");
      if (n > 1) hints.push("A sole proprietorship has one owner, so its figure is the whole profit taxed to one person. Part of the difference from the firm or company is the profit being split between " + n + " owners.");
      notes.push("Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.");
      notes.push("Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.");

      var cmp = [{ label: "Sole proprietor", value: T.money(soleBest), win: win[2] === "sole",
        rows: [["Business income", pres != null && pres < sole ? deemed : P], ["Tax", soleBest], ["Money with you", P - soleBest]] }];
      if (F) cmp.push({ label: "Firm or LLP", value: T.money(F.total), win: win[2] === "firm",
        rows: [["Firm’s tax", F.tax], ["Partners’ tax", F.pTax], ["Money with partners", P - F.total]] });
      cmp.push({ label: "Private company", value: T.money(C.total), win: win[2] === "co",
        rows: [["Company’s tax", C.ct], ["Directors’ tax", C.dTax], [keepIn ? "Kept in the company" : "Money with directors", keepIn ? C.kept : P - C.total]] });
      var max = Math.max.apply(null, cmp.map(function (x) { return +String(x.value).replace(/[^\d]/g, "") || 0; })) || 1;
      cmp.forEach(function (x) { x.bar = (+String(x.value).replace(/[^\d]/g, "") || 0) / max; });

      var rows = [["Profit", P], ["Owners", String(n)], ["Sole proprietor, on actual profit", sole]];
      if (pres != null) rows.push(["Sole proprietor, presumptive", pres]);
      rows.push(F ? ["Firm or LLP, firm and partners together", F.total] : null);
      rows.push(["Private company, company and directors together", C.total]);
      if (C.kept > 0) rows.push(["Kept in the company, taxed once", C.kept]);

      return {
        verdict: verdict, sub: sub, cmp: cmp, rows: rows, work: work,
        hint: hints.length ? hints.join(" ") : undefined, notes: notes,
        n: { profit: P, owners: n, sole: sole, pres: pres == null ? -1 : pres, deemed: deemed,
             firmOk: F ? 1 : 0, intr: F ? F.intr : 0, book: F ? F.book : 0, lim: F ? F.lim : 0, rem: F ? F.rem : 0,
             firmTaxable: F ? F.taxable : 0, firmTax: F ? F.tax : 0, partnersTax: F ? F.pTax : 0, firm: F ? F.total : -1,
             csal: C.S, ctax: C.ct, ctax200: C.t200, ctaxNormal: C.tN, div: C.div, kept: C.kept, dirTax: C.dTax, company: C.total },
        csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [w[0], w[1], w[2]]; }))
      };
    }
  });
})();
