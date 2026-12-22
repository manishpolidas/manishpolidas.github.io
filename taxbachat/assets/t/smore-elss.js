/* ELSS calculator: a SIP or lump sum in an equity-linked savings scheme, with each instalment's three-year lock-in, the 80C
   tax saved (old regime), the 12.5% tax on long-term gains above ₹1.25 lakh, and the same money in PPF and a tax-saver FD. */
(function () {
  var T = TB.T, D = T.data() || {};
  var LOCK = D.lock || 36, EXEMPT = D.exempt || 125000, LT = D.ltRate || 0.125, CESS = 0.04, C80 = D.c80 || 150000;
  // The most PPF and a tax-saver FD take in a year (tools/schemes_retire.py PPF max, tools/schemes_save.py DATA fd max).
  var PPF_MAX = D.ppfMax || C80, FD_MAX = D.fdMax || C80;
  var fy = function (y) { return (2026 + y - 1) + "-" + ("0" + ((2026 + y) % 100)).slice(-2); };
  var tax = function (v, c) {
    return TB.tax.compute({ regime: "old", age: v.age || 30, salary: v.salary, dedOld: c }).total;
  };

  // The ELSS side: instalments (month index, amount) grown at a monthly rate to month t.
  function elss(inst, mr, t) {
    var all = 0, free = 0, locked = 0;
    inst.forEach(function (x) {
      if (x.i >= t) return;
      var val = x.a * Math.pow(1 + mr, t - x.i);
      all += val;
      if (x.i + LOCK <= t) free += val; else locked += val;
    });
    return { all: all, free: free, locked: locked };
  }

  // Each year's total at most max (months 0 to 11 are year 1, and so on), spread like the ELSS money: a ₹20,000 SIP
  // (₹2.4 lakh a year) puts ₹12,500 a month, ₹1.5 lakh a year, into PPF.
  function capByYear(inst, max) {
    var tot = {}, dep = {};
    inst.forEach(function (x) { var y = Math.floor(x.i / 12); tot[y] = (tot[y] || 0) + x.a; });
    inst.forEach(function (x) { var t = tot[Math.floor(x.i / 12)]; dep[x.i] = (dep[x.i] || 0) + (t > max ? x.a * max / t : x.a); });
    return dep;
  }

  // PPF: deposit by the 5th, a twelfth of the yearly rate on each month's balance, interest added each 31 March.
  function ppf(inst, months, rate) {
    var bal = 0, acc = 0, dep = capByYear(inst, PPF_MAX);
    for (var m = 0; m < months; m++) {
      bal += dep[m] || 0;
      acc += bal * rate / 12;
      if ((m + 1) % 12 === 0) { bal += acc; acc = 0; }
    }
    return bal + acc;
  }

  // Tax-saver FD: interest added every quarter; the tax on each month's interest comes out of the growth.
  function fd(inst, months, rate, t) {
    var bal = 0, tx = 0, g = Math.pow(1 + rate / 4, 1 / 3) - 1, dep = capByYear(inst, FD_MAX);
    for (var m = 0; m < months; m++) {
      bal += dep[m] || 0;
      var gain = bal * g;
      tx += gain * t;
      bal += gain * (1 - t);
    }
    return { v: bal, tax: tx };
  }

  TB.tool({
    calc: function (v) {
      var sip = v.mode !== "lump", amt = v.amt || 0;
      var r = v._given.rate ? v.rate : (D.ret || 10);
      var s = sip ? Math.round(v.sipYears || 0) : 0, H = Math.round(v.hold || 0);
      if (!amt) return { empty: true, emptySub: sip ? "Enter what you will put in each month, from ₹500." : "Enter the lump sum you will invest." };
      if (sip && amt < 500) return { empty: true, emptySub: "Most ELSS funds take SIPs from ₹500 a month. Enter ₹500 or more." };
      if (sip && (s < 1 || s > 40)) return { empty: true, emptySub: "Enter how many years you will keep the SIP going, from 1 to 40." };
      var need = sip ? s + 3 : 3;
      if (H < need) return { empty: true, emptySub: (sip ? "The last instalment of a " + s + "-year SIP unlocks " + need + " years after you start. " : "A lump sum is locked in for three years. ") + "Enter " + need + " or more years to sell everything." };
      if (H > 40) return { empty: true, emptySub: "Enter 40 years or fewer." };
      if (r < -20 || r > 30) return { empty: true, emptySub: "Check the expected return: " + (D.ret || 10) + "% a year is a sober figure for an equity fund over a long time." };
      var pr = v._given.pr ? v.pr : (D.ppf || 7.1), fr = v._given.fr ? v.fr : (D.fd || 7);
      var mr = Math.pow(1 + r / 100, 1 / 12) - 1, months = H * 12;
      var inst = [];
      if (sip) for (var i = 0; i < s * 12; i++) inst.push({ i: i, a: amt }); else inst.push({ i: 0, a: amt });
      var P = sip ? amt * 12 * s : amt;

      var fin = elss(inst, mr, months), V = fin.all, gain = V - P;
      var other = Math.max(0, v.gains || 0), room = Math.max(0, EXEMPT - other);
      var taxable = Math.max(0, gain - room), ltcg = Math.round(taxable * LT * (1 + CESS)), post = V - ltcg;

      // 80C, old regime only: each tax year's investment up to the room left under ₹1.5 lakh.
      var old = v.regime === "old", c0 = Math.max(0, v.c80 || 0), roomC = Math.max(0, C80 - c0);
      var annual = sip ? Math.min(amt * 12, roomC) : Math.min(amt, roomC), yrs = sip ? s : 1;
      var perYear = 0, save = 0;
      if (old && v.salary) perYear = tax(v, c0) - tax(v, c0 + annual);
      save = old ? Math.round(perYear * yrs) : 0;

      var mg = v.salary ? TB.tax.marginal({ regime: old ? "old" : "new", age: v.age || 30, salary: v.salary }, 10000) : 0;
      var pv = ppf(inst, months, pr / 100), pP = 0, fP = 0, pd = capByYear(inst, PPF_MAX), fdd = capByYear(inst, FD_MAX);
      Object.keys(pd).forEach(function (k) { pP += pd[k]; });
      Object.keys(fdd).forEach(function (k) { fP += fdd[k]; });
      var f = fd(inst, months, fr / 100, mg);
      var capped = (sip ? amt * 12 : amt) > Math.min(PPF_MAX, FD_MAX);

      var rows = [], csv = [["Year", "Tax year", "Put in", "Still locked in", "Free to sell", "Fund value"]];
      for (var y = 1; y <= H; y++) {
        var e = elss(inst, mr, y * 12), put = sip ? (y <= s ? amt * 12 : 0) : (y === 1 ? amt : 0);
        var first = e.free > 0 && elss(inst, mr, (y - 1) * 12).free <= 0;
        rows.push({ cls: first ? "hi" : "", cells: ["Year " + y + " (" + fy(y) + ")", put, Math.round(e.locked), Math.round(e.free), Math.round(e.all)] });
        csv.push([y, fy(y), Math.round(put), Math.round(e.locked), Math.round(e.free), Math.round(e.all)]);
      }
      var unlock = sip
        ? "Money put in during year 1 unlocks in year 4, year 2’s in year 5, and so on: each instalment is free to sell three years after its own date. The last of your " + s + " years unlocks in year " + (s + 3) + "."
        : "The whole amount unlocks after three years, in year 4.";

      var best = Math.max(post, pv, f.v);
      var cmp = [
        { label: "ELSS at " + r + "%", value: post, win: post === best, bar: post / best, rows: [["Put in", P], ["Growth", gain], ["Tax on gains", -ltcg]] },
        { label: "PPF at " + pr + "%", value: pv, win: pv === best, bar: pv / best, rows: [["Put in", pP], ["Growth, tax-free", pv - pP], ["Tax on gains", 0]] },
        { label: "Tax-saver FD at " + fr + "%", value: f.v, win: f.v === best, bar: f.v / best, rows: [["Put in", fP], ["Interest after tax", f.v - fP], ["Tax on interest paid", -Math.round(f.tax)]] }
      ];

      var hint = "";
      if (!old) hint = "<b>No 80C in the new regime.</b> Your ELSS money gets no deduction, so ELSS is then only a market investment with a three-year lock-in. The figures leave out any tax saved.";
      else if (!v.salary) hint = "<b>Add your salary</b> under “Your tax” to see what the 80C deduction saves you in the old regime.";
      else if (roomC < (sip ? amt * 12 : amt)) hint = "<b>Only " + T.money(roomC) + " a year counts for 80C</b> after the " + T.money(c0) + " you already claim: the ₹1.5 lakh limit is shared with EPF, PPF, life cover and the rest.";
      if (capped) hint += (hint ? " " : "") + "PPF and a tax-saver FD take at most " + T.money(Math.min(PPF_MAX, FD_MAX)) + " a year, so the comparison puts in no more than that each year, spread over the year like your ELSS money.";

      var work = [
        ["Money you put in", sip ? T.money(amt) + " a month × " + s * 12 + " months" : "One lump sum", P],
        ["Fund value after " + H + " years", "Each instalment grows at " + r + "% a year, from its own date to the day you sell", Math.round(V)],
        ["Gain", "Value less what you put in", Math.round(gain)],
        ["Tax-free part of the gain", "₹1.25 lakh a year of long-term equity gains is exempt, less " + T.money(other) + " of other gains you expect that year", Math.min(Math.round(Math.max(gain, 0)), room)],
        ["Taxable gain", "Gain above the exemption", Math.round(taxable)],
        ["Tax on it", "12.5% plus 4% cess, which is 13%", -ltcg],
        ["Value after tax", "", Math.round(post)]
      ];
      if (old && v.salary) work.push(["80C tax saved", T.money(Math.round(perYear)) + " a year × " + yrs + " " + (yrs > 1 ? "years" : "year") + ": your tax without and with " + T.money(annual) + " under 80C", save]);

      return {
        verdict: "Your ELSS is worth <em>" + T.money(post) + "</em> after " + H + " years",
        sub: "You put in " + T.money(P) + ", it grows by " + T.money(gain) + " and tax on the gains is " + T.money(ltcg) + (save ? ". The old regime saves you " + T.money(save) + " of tax on top." : "."),
        cmp: cmp,
        rows: [["You put in", P], ["Fund value", Math.round(V)], ["Tax on long-term gains", -ltcg], old && v.salary ? ["80C tax saved (old regime)", save] : null,
          old && v.salary ? ["Gain plus tax saved", Math.round(post - P + save)] : null],
        table: { head: ["Year", "Put in", "Still locked in", "Free to sell", "Fund value"], rows: rows },
        hint: hint,
        notes: ["<b>When it unlocks.</b> " + unlock,
          "Returns of an equity fund are not guaranteed and can be negative: " + r + "% is the figure you typed, not a promise. PPF and the tax-saver FD use the rates under “Compare with”.",
          "PPF holds the money for 15 years (a part can come out from year 7) and a tax-saver FD for five; the values are what each would hold on the day you sell ELSS."],
        work: work,
        n: { invested: Math.round(P), value: Math.round(V), gain: Math.round(gain), tax: ltcg, post: Math.round(post), save: save, perYear: Math.round(perYear), ppf: Math.round(pv), fd: Math.round(f.v), fdTax: Math.round(f.tax), exempt: room, lastUnlock: need },
        share: "Investing " + (sip ? T.money(amt) + " a month in ELSS" : T.money(amt) + " in ELSS") + " for " + H + " years at " + r + "% leaves " + T.money(post) + " after tax.",
        csv: csv
      };
    }
  });
})();
