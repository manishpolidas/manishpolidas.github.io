/* Salary structure optimiser: a pay structure to ask HR for, from CTC, in each regime.
   Components are added one at a time, free ones first, and kept only if they cut tax. */
(function () {
  var T = TB.T, S = TB.struct, money = T.money;
  var K = function (n) { return Math.round(n); };

  var PT_MAX = 2500;   // Article 276 of the Constitution: professional tax is at most Rs 2,500 a year

  function inputs(v) {
    var pct = v.basicpct || 0;
    return {
      ctc: v.ctc, regime: v.regime === "old" ? "old" : "new", metro: v.city !== "other", rent: v.rent,
      basicPct: pct, pfFull: v.pf === "full", other: v.other, pt: Math.min(v.pt, PT_MAX), ptCapped: v.pt > PT_MAX, c80: v.c80, ded: v.ded,
      basic0: v.basic0, hra0: v.hra0, hra0Given: !!(v._given && v._given.hra0),
      meals: Math.min(31, v.meals), phone: v.phone * 12, books: v.books, lta: v.lta,
      car: v.car * 12, big: v.carsz === "b", driver: !!v.driver, npsMax: !!v.npsmax
    };
  }

  function pfOf(c, basic) { return K(S.PF_RATE * (c.pfFull ? basic : Math.min(basic, 12 * S.PF_CEIL))); }

  // Tax for a regime, given salary before the standard deduction and the employer NPS deducted.
  function taxOf(c, rg, G, nps, eePF) {
    var o = { regime: rg, salary: Math.max(0, G) };
    var d = nps;
    if (rg === "old") d += Math.min(TB.tax.L.c80, eePF + c.c80) + c.ded + Math.min(2500, c.pt);
    o[rg === "old" ? "dedOld" : "dedNew"] = d;
    return TB.tax.compute(o);
  }

  // The structure for one regime. Returns the steps, the figures and the tax before and after.
  function plan(c, rg) {
    var basic = K(c.ctc * c.basicPct / 100), erPF = pfOf(c, basic), eePF = erPF;
    var pool = c.ctc - c.other - erPF - basic, left = pool;
    var hraPct = c.metro ? 0.5 : 0.4;
    var rentYr = c.rent;
    // The usual structure: your current basic and HRA, or half of CTC with HRA at the usual share of basic.
    var basic0 = c.basic0 > 0 ? Math.min(c.basic0, c.ctc) : basic;
    var erPF0 = pfOf(c, basic0), eePF0 = erPF0;
    var hra0 = c.hra0Given ? c.hra0 : K(hraPct * basic0);
    hra0 = Math.min(hra0, Math.max(0, c.ctc - c.other - erPF0 - basic0));
    var exempt0 = rg === "old" ? K(S.hraExempt(basic0, hra0, rentYr, c.metro)) : 0;
    var G0 = c.ctc - c.other - erPF0 - exempt0;
    var before = taxOf(c, rg, G0, 0, eePF0);

    // Baseline for the steps: the new basic with your usual HRA.
    var hraBase = c.hra0Given ? Math.min(c.hra0, Math.max(0, pool)) : K(hraPct * basic);
    var exBase = rg === "old" ? K(S.hraExempt(basic, hraBase, rentYr, c.metro)) : 0;
    var G = c.ctc - c.other - erPF - exBase, nps = 0;
    var start = taxOf(c, rg, G, 0, eePF);
    var tax = start, steps = [];
    var carPerq = c.car ? 12 * ((c.big ? S.CAR.big : S.CAR.small) + (c.driver ? S.CAR.driver : 0)) : 0;

    function run(s) {
      s.a = Math.max(0, Math.min(s.a, left));
      if (s.a <= 0) { s.on = false; s.why = s.why || "Nothing left in your pay to move"; steps.push(s); return; }
      var cut = s.k === "car" ? s.a - carPerq : s.cut == null ? s.a : s.cut, ded = s.ded || 0;
      var t = taxOf(c, rg, G - cut, nps + ded, eePF);
      s.saved = tax.total - t.total;
      s.on = s.keep || s.saved > 0;
      if (!s.on) s.why = s.why || (tax.total === 0 ? "Your tax is already nil" : "It saves no tax here");
      if (s.on) { G -= cut; nps += ded; tax = t; left -= s.a; }
      steps.push(s);
    }

    if (rg === "old") {
      var E = c.rent > 0 ? K(Math.max(0, Math.min(c.rent - 0.1 * basic, hraPct * basic))) : 0;
      if (E > 0 || hraBase > 0) {
        run({ k: "hra", name: "HRA", a: E, cut: E - exBase, keep: true, usual: hraBase,
          note: "Enough to cover the tax-free part, " + money(E) + ". More HRA than this is taxed like any allowance." });
      }
    }
    if (c.meals > 0) run({ k: "meal", name: "Meal cards", a: S.MEAL * c.meals * 12, usual: 0,
      note: c.meals + " meals a month at ₹200, the tax-free limit per meal" });
    if (c.phone > 0) run({ k: "phone", name: "Phone and internet bills", a: c.phone, usual: 0, note: "Repaid against bills" });
    run({ k: "gifts", name: "Gift vouchers", a: S.GIFT, usual: 0, note: "Under ₹15,000 for the year, in vouchers or goods, not cash" });
    if (c.books > 0) run({ k: "books", name: "Books and periodicals", a: c.books, usual: 0, note: "Repaid against bills. Check that your employer treats this as tax-free" });
    if (rg === "old" && c.lta > 0) run({ k: "lta", name: "Leave travel allowance", a: c.lta, usual: 0, note: "For a trip in India this year, with tickets" });
    if (c.car > 0) run({ k: "car", name: "Car lease", a: c.car, cut: c.car - carPerq, usual: 0,
      note: "You are taxed on " + money(carPerq) + " a year, not on the lease" });
    var maxN = Math.min(K(S.ENPS[rg] * basic), Math.max(0, S.RET_CAP - erPF));
    if (maxN > 0) {
      var a = maxN;
      if (!c.npsMax) {
        var tmax = taxOf(c, rg, G, nps + maxN, eePF).total;
        if (taxOf(c, rg, G, nps, eePF).total <= tmax) a = 0;
        else {
          var lo = 0, hi = maxN;
          while (hi - lo > 1) { var mid = Math.floor((lo + hi) / 2); if (taxOf(c, rg, G, nps + mid, eePF).total <= tmax) hi = mid; else lo = mid; }
          a = Math.min(maxN, Math.ceil(hi / 100) * 100);
        }
      }
      run({ k: "nps", name: "Employer NPS", a: a, ded: a, cut: 0, usual: 0, keep: c.npsMax,
        note: (c.npsMax ? "The most allowed" : "The least that gives the full saving") + ": " + K(S.ENPS[rg] * 100) + "% of basic is " + money(maxN) +
          (maxN < K(S.ENPS[rg] * basic) ? ", held down by the ₹7.5 lakh limit on employer PF and NPS" : "") + ". Locked until 60" });
    }
    var used = 0, byk = {};
    steps.forEach(function (s) { if (s.on) { used += s.a; byk[s.k] = s; } });
    var special = pool - used;
    var lease = byk.car ? byk.car.a : 0, npsA = byk.nps ? byk.nps.a : 0;
    var take = function (tx, er, ee, extra) { return c.ctc - c.other - er - extra - ee - c.pt - tx.total; };
    var out = {
      rg: rg, basic: basic, erPF: erPF, eePF: eePF, pool: pool, special: special, steps: steps, byk: byk,
      before: before, start: start, after: tax, basic0: basic0, hra0: hra0, erPF0: erPF0, special0: c.ctc - c.other - erPF0 - basic0 - hra0,
      G: G, nps: npsA, lease: lease, carPerq: carPerq,
      takeBefore: take(before, erPF0, eePF0, 0), takeAfter: take(tax, erPF, eePF, npsA + lease),
      rest: before.total - start.total
    };
    out.saved = before.total - tax.total;
    out.retire = erPF + eePF + npsA;
    return out;
  }

  function comps(p, c) {
    // Rows of the structure table: [name, usual, ask, a month, tax saved, note]
    var rows = [];
    var tick = function (k) { return p.byk[k]; };
    rows.push(["Basic pay", p.basic0, p.basic, K(p.basic / 12), "", "At least " + c.basicPct + "% of CTC as you set"]);
    var hra = tick("hra");
    if (p.rg === "old") {
      rows.push(["HRA", p.hra0, hra ? hra.a : 0, hra ? K(hra.a / 12) : 0, hra && hra.saved > 0 ? hra.saved : "same as usual", hra ? hra.note : (c.rent > 0 ? "" : "No rent, so no HRA exemption")]);
    } else {
      rows.push(["HRA", p.hra0, 0, 0, "none", "HRA is fully taxed in the new regime, so it earns nothing; keep it inside the special allowance"]);
    }
    rows.push(["Employer PF", p.erPF0, p.erPF, K(p.erPF / 12), "", c.pfFull ? "12% of basic" : "12% of the ₹25,000 monthly wage ceiling, or of basic if lower"]);
    var order = ["nps", "meal", "phone", "gifts", "books", "lta", "car"];
    var seen = {};
    p.steps.forEach(function (s) { seen[s.k] = s; });
    order.forEach(function (k) {
      var s = seen[k];
      if (!s) return;
      if (s.on) rows.push([s.name, s.usual, s.a, K(s.a / 12), s.saved, s.note]);
      else rows.push({ cls: "mu", cells: [s.name, "–", "Left out", "–", "–"], why: s.why });
    });
    rows.push(["Special allowance", p.special0, p.special, K(p.special / 12), "", "What is left: fully taxable"]);
    return rows;
  }

  TB.tool({
    calc: function (v) {
      var c = inputs(v);
      if (!v.ctc) return { empty: true, emptySub: "Enter your CTC, the yearly total on your offer letter." };
      if (c.basicPct < 1 || c.basicPct > 100) return { empty: true, emptySub: "Basic pay must be between 1% and 100% of CTC. Most employers use 40% to 50%." };
      if (c.other >= c.ctc) return { empty: true, emptySub: "The other employer costs you entered are as big as your CTC. Check that figure." };
      var P = { "new": plan(c, "new"), old: plan(c, "old") };
      var p = P[c.regime], o = c.regime === "new" ? P.old : P["new"];
      if (p.pool < 0) return { empty: true, emptySub: "Basic pay and employer PF are already more than your CTC. Lower the basic share." };
      var rg = c.regime, name = rg === "new" ? "new regime" : "old regime";
      var mb = K(p.takeBefore / 12), ma = K(p.takeAfter / 12);

      var verdict, sub;
      if (p.before.total === 0 && p.after.total === 0) {
        verdict = "Your tax is already <em>nil</em> in the " + name;
        sub = "At this pay the rebate leaves nothing to save, so a plain structure does as well as any. Take-home is " + money(mb) + " a month.";
      } else if (p.saved > 0) {
        verdict = "This structure cuts your tax by <em>" + money(p.saved) + "</em> a year";
        sub = "Tax in the " + name + " falls from " + money(p.before.total) + " to " + money(p.after.total) + ". Take-home is " + money(ma) + " a month, against " + money(mb) +
          " with the usual structure" + (p.nps + p.lease > 0 ? "; " + money(K((p.nps + p.lease) / 12)) + " a month of the difference goes into " +
            (p.nps && p.lease ? "NPS and the car" : p.nps ? "your NPS account" : "the car lease") + " rather than your account" : "") + ".";
      } else {
        verdict = "No structure change cuts your tax in the <em>" + name + "</em>";
        sub = "Your tax stays at " + money(p.after.total) + " a year. Take-home is " + money(ma) + " a month.";
      }

      var cmp = ["new", "old"].map(function (k) {
        var q = P[k];
        return { label: (k === "new" ? "New regime" : "Old regime") + ", tax a year", value: q.after.total, win: q.takeAfter >= P[k === "new" ? "old" : "new"].takeAfter,
          rows: [["Usual structure", q.before.total], ["Saved", q.saved], ["Take-home a month", K(q.takeAfter / 12)]] };
      });
      var better = P.old.takeAfter - P["new"].takeAfter;
      var hint = Math.abs(better) < 12 ? "Both regimes leave you the same take-home with these structures." :
        better > 0 ? "<b>The old regime leaves you " + money(K(better / 12)) + " a month more</b> with the structure built for it" + (c.rent > 0 || c.c80 > 0 ? "" : ", but you have not entered rent or 80C investments, which the old regime needs") + ". Switch the regime above to see it."
          : "<b>The new regime leaves you " + money(K(-better / 12)) + " a month more</b> with the structure built for it.";
      if (p.pool < 0) hint = "";

      var table = comps(p, c);
      var rowsOut = table.map(function (r) { return r.cells ? r : r.slice(0, 5); });
      var tbl = { head: ["Component", "Usual structure", "Ask HR for", "A month", "Tax it saves"], rows: rowsOut.map(function (r) {
        if (r.cells) return r;
        return r.map(function (x) { return x === 0 ? "–" : x; });
      }), foot: ["Total (your CTC)", "", c.ctc, K(c.ctc / 12), p.saved] };
      // The total row should add up: other employer costs are part of CTC too.
      var sum = p.basic + p.erPF + p.special + c.other;
      p.steps.forEach(function (s) { if (s.on) sum += s.a; });

      if (c.other > 0) tbl.rows.splice(tbl.rows.length - 1, 0, ["Gratuity, insurance and other employer costs", c.other, c.other, K(c.other / 12), "", "Not paid to you and not taxed"]);

      var rowsList = [
        ["Take-home a month, usual structure", mb],
        ["Take-home a month, this structure", ma],
        ["Goes to PF and NPS each month", K(p.retire / 12)],
        ["Tax a year, usual structure", p.before.total],
        ["Tax a year, this structure", p.after.total]
      ];

      var work = [
        ["Your CTC", "The yearly total on your offer letter", c.ctc],
        c.other ? ["Less employer costs that never reach you", "Gratuity, insurance and the like", -c.other] : null,
        ["Less employer PF", c.pfFull ? "12% of basic" : "12% of basic or of the ₹25,000 monthly wage ceiling, whichever is less", -p.erPF],
        ["Basic pay", c.basicPct + "% of CTC", p.basic]
      ].filter(Boolean);
      p.steps.forEach(function (s) {
        if (s.on) work.push([s.name, s.note, s.a]);
      });
      work.push(["Special allowance", "What is left of your CTC after the rows above", p.special]);
      var tl = p.after.lines || [];
      tl.forEach(function (l) { work.push(["Tax: " + l[0], "", l[1]]); });
      work.push(["Take-home a year", "CTC less employer-only costs, your PF, professional tax and tax", p.takeAfter]);

      var notes = [];
      if (c.ptCapped) notes.push("Professional tax is at most ₹2,500 a year, so we counted ₹2,500.");
      p.steps.forEach(function (s) { if (!s.on && s.why) notes.push("<b>" + s.name + " left out.</b> " + s.why + "."); });
      if (c.npsMax !== true && p.byk.nps && p.nps < Math.min(K(S.ENPS[rg] * p.basic), Math.max(0, S.RET_CAP - p.erPF))) {
        notes.push("<b>Employer NPS is set at " + money(p.nps) + ".</b> More would not lower your tax further, so the rest stays in your pay. Tick the box to use the full limit anyway.");
      }
      if (p.erPF + (p.byk.nps ? p.byk.nps.a : 0) > S.RET_CAP) notes.push("Your employer’s PF and NPS together pass ₹7.5 lakh, so the excess is taxed as a perk.");
      if (rg === "new" && c.rent > 0) notes.push("The new regime gives no exemption for HRA or LTA. Your rent only counts in the old regime.");
      if (rg === "old" && !(c.rent > 0)) notes.push("You entered no rent, so no HRA exemption is planned. Without HRA, rent can come off under section 80GG, up to ₹60,000 a year, in the old regime.");

      var csv = [["Component", "Usual structure a year", "Ask HR for a year", "A month", "Tax it saves"]].concat(tbl.rows.map(function (r) {
        var x = r.cells || r; return x.map(function (y) { return typeof y === "string" ? T.strip(y) : y; });
      }));

      return {
        verdict: verdict, sub: sub, cmp: cmp, table: tbl, rows: rowsList, hint: hint, work: work, notes: notes, csv: csv,
        n: {
          taxBeforeNew: P["new"].before.total, taxAfterNew: P["new"].after.total, taxBeforeOld: P.old.before.total, taxAfterOld: P.old.after.total,
          basic: p.basic, erPF: p.erPF, enps: p.nps, hra: p.byk.hra ? p.byk.hra.a : 0, meal: p.byk.meal ? p.byk.meal.a : 0,
          phone: p.byk.phone ? p.byk.phone.a : 0, gifts: p.byk.gifts ? p.byk.gifts.a : 0, lta: p.byk.lta ? p.byk.lta.a : 0,
          lease: p.lease, carPerq: p.carPerq, special: p.special, saved: p.saved,
          takeBefore: mb, takeAfter: ma, sum: sum, rest: p.rest
        },
        share: "Asking HR for a tax-efficient pay structure could cut my tax by " + money(p.saved) + " a year in the " + name + "."
      };
    }
  });
})();
