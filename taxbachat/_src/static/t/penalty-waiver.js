/* Penalty for under-reporting or misreporting income and the waiver route in its place. Income-tax Act, 2025 (tax year
   2026-27 onwards): section 439(9) 50%, 439(10) 200% for the misreporting cases of 439(11); section 440 as substituted by
   the Finance Act, 2026: waiver if the tax and interest are paid by the demand date, additional income-tax of 100%
   (439(11)(a) to (f)) or 120% (439(11)(g)) of the tax is paid in lieu, no appeal is filed, and the application is made
   within one month from the end of the month the order was received. Income-tax Act, 1961 (earlier years): section 270A
   and section 270AA as substituted from 1 March 2026 (100% for 270A(9) misreporting). Tax on the under-reported income:
   section 439(12), at the year's slab rates through TB.tax.total. Rates are in tools/penalty_waiver.py (RULE). */
(function () {
  var T = TB.T, M = T.money;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var p2 = function (n) { return (n < 10 ? "0" : "") + n; };
  var ok = function (s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return false;
    var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
    return d.getUTCFullYear() === +m[1] && d.getUTCMonth() === +m[2] - 1 && d.getUTCDate() === +m[3] && +m[1] >= 1990 && +m[1] <= 2200;
  };
  var words = function (iso) { var m = iso.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  // The last day of the month after the month the order was received: "within one month from the end of the month".
  var lastDay = function (iso) {
    var y = +iso.slice(0, 4), m = +iso.slice(5, 7) + 1;
    if (m > 12) { m = 1; y++; }
    return y + "-" + p2(m) + "-" + p2(new Date(Date.UTC(y, m, 0)).getUTCDate());
  };
  var pc = function (x) { return Math.round(x * 100) + "%"; };

  TB.tool({
    calc: function (v) {
      var D = T.data(), R = D.rule, U = D.ux, CESS = TB.tax.L.cess;
      var yrs = TB.tax.YEARS, yr = yrs.indexOf(v.yr) >= 0 ? v.yr : R.act_from;
      var act = yr >= R.act_from ? 2025 : 1961;
      var kind = v.kind === "mis" || v.kind === "g" ? v.kind : "under";
      var gOld = act === 1961 && kind === "g";
      if (gOld) kind = "mis";
      var rg = v.rg === "old" ? "old" : "new", ret = v.ret !== "no";
      var inc = Math.max(0, v.inc || 0), ass = Math.max(0, v.ass || 0);
      var z = { ur: 0, tax: 0, pen: 0, lieu: 0, save: 0, ok: 0 };
      if (!ass) return { empty: true, emptySub: "Enter the income in the order to see the penalty.", n: z };

      // Section 439(3) and (12): with a return, the excess over the income in it; with none (or a first return only after a
      // reassessment notice), the excess over the basic exemption, and the tax on it as part of the whole income.
      var basic = TB.tax.slabsFor(rg, 0, true, yr)[0].to;
      var from = ret ? inc : Math.min(basic, ass);
      var ur = Math.max(0, ass - (ret ? inc : basic));
      if (!ur) return {
        verdict: "No under-reported income on these figures",
        sub: "The income in the order is not more than the income in your return (or the basic exemption, with no return).",
        notes: ["Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you."],
        n: z
      };
      var tax = kind === "g" ? Math.round(ur * U.rate * (1 + U.sur) * (1 + CESS))
        : TB.tax.total(from + ur, rg, 0, yr) - TB.tax.total(from, rg, 0, yr);
      var rate = kind === "under" ? R.under : R.mis;
      var pen = Math.round(tax * rate);
      var lr = kind === "under" ? 0 : kind === "g" ? R.lieu_g : act === 2025 ? R.lieu : R.old_lieu;
      var lieu = Math.round(tax * lr), save = Math.max(0, pen - lieu);

      var got = ok(v.got) ? v.got : "", last = got ? lastDay(got) : "", today = v._today || TB.todayIST();
      var why = v.app === "yes" ? "An appeal has been filed; the waiver needs no appeal."
        : v.paid === "no" ? "The tax and interest were not paid in time."
        : last && today > last ? "The last day to apply was " + words(last) + "." : "";
      var open = !why;
      var sec = act === 2025 ? "440" : "270AA";

      var verdict = "Penalty: <em>" + M(pen) + "</em>. " + (!open ? "Waiver route closed"
        : lieu ? "Waiver route: <em>" + M(lieu) + "</em> instead" : "Waiver route: no extra tax");
      var sub = why || (last ? "Apply to the Assessing Officer by " + words(last) + " (section " + sec + " of the Income-tax Act, " + act + ")."
        : "Enter the date you received the order to see the last day to apply.");

      var rows = [["Under-reported income", ur], ["Tax on under-reported income", tax], ["Penalty, " + pc(rate) + " of that tax", pen],
        [lr ? "Additional income-tax in lieu, " + pc(lr) + " of that tax" : "Additional income-tax in lieu", lieu],
        ["Saved by the waiver route", save]];
      if (last) rows.push(["Last day to apply", words(last)]);

      var notes = [];
      if (act === 2025) {
        notes.push("Section 439 of the Income-tax Act, 2025: the penalty is " + pc(R.under) + " of the tax payable on under-reported income (sub-section (9)), or " + pc(R.mis) + " where it is misreported (sub-sections (10) and (11)).");
        notes.push("Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.");
        notes.push("It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.");
        if (kind === "g") notes.push("Income under section 195(1)(b) is misreporting under section 439(11)(g), added by the Finance Act, 2026: the additional income-tax is " + pc(R.lieu_g) + ". Its tax here is at the section 195 rate with its surcharge and cess.");
      } else {
        notes.push("Section 270A of the Income-tax Act, 1961 has the same " + pc(R.under) + " and " + pc(R.mis) + " rates. This page could not check that text; confirm the rate in your penalty notice.");
        notes.push("Section 270AA, as substituted from " + words(R.old_from) + " by the Finance Act, 2026: the same conditions, with additional income-tax of " + pc(R.old_lieu) + " for misreporting under section 270A(9).");
        notes.push("It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.");
        if (gOld) notes.push("Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.");
        if (got && got < R.old_from && kind === "mis") notes.push("The new section 270AA applies from " + words(R.old_from) + ". For an order received before that, ask a tax professional which text applies.");
      }
      notes.push("No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).");
      notes.push("Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.");
      notes.push("Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.");
      notes.push("Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.");

      return {
        verdict: verdict, sub: sub, rows: rows, notes: notes,
        hint: "The figures are an estimate; the penalty order and the demand notice decide the amounts.",
        n: { ur: ur, tax: tax, pen: pen, lieu: lieu, save: save, ok: open ? 1 : 0, act: act, last: last },
        csv: [["Item", "Amount"]].concat(rows.map(function (r) { return [r[0], r[1]]; }))
      };
    }
  });
})();
