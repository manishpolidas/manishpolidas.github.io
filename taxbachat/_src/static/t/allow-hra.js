/* HRA calculator: the tax-free part of house rent allowance, period by period when the rent or the city changes,
   what it is worth in each regime, and the deduction for rent under section 80GG (now section 134) when there is
   no HRA. Uses TB.allow from allow-common.js. */
(function () {
  var T = TB.T, A = TB.allow, R = Math.round, M = T.money;

  function periods(v) {
    var sal = v.basic + v.da, out = [], months = 0;
    if (v.how === "rows") {
      var list = T.list(v, "per");
      for (var k = 0; k < list.length; k++) {
        var p = list[k];
        if (!p.pr && !p.pm && !p.pb && !p.ph) continue;
        if (!p.pm) return { err: "Enter how many months period " + (k + 1) + " lasted." };
        if (p.pm < 0 || p.pm > 12) return { err: "Period " + (k + 1) + " should be 1 to 12 months." };
        out.push({ n: k + 1, m: p.pm, rent: (p.pr || 0) * p.pm, sal: (p.pb ? p.pb : sal / 12) * p.pm,
          hra: (p.ph ? p.ph : v.hra / 12) * p.pm, city: p.pc === "other" ? "other" : "metro" });
        months += p.pm;
      }
      if (months > 12.001) return { err: "Your periods add up to " + (+months.toFixed(1)) + " months, but a tax year has 12." };
    } else if (v.rent || v.hra) {
      var m = v._given.months ? v.months : 12;
      if (!(m > 0) || m > 12) return { err: "Months you paid rent should be from 1 to 12." };
      out.push({ n: 1, m: m, rent: v.rent, sal: sal * m / 12, hra: v.hra * m / 12, city: v.city === "other" ? "other" : "metro" });
      months = m;
    }
    return { list: out, months: months };
  }

  function gg(v, P, rentY) {
    // Section 80GG, now section 134: the least of rent over 10% of total income, ₹5,000 a month and 25% of
    // total income, where total income is before this deduction. Old regime only.
    if (!v.salary && !v.other) return { empty: true, emptySub: "You get no HRA, so this works out the deduction for rent under 80GG instead. Enter your salary or other income: it depends on your total income." };
    var base = { salary: v.salary, other: v.other, age: v.age };
    var o0 = TB.tax.compute(Object.assign({ regime: "old", dedOld: v.ded }, base)), ti = o0.normal;
    var l1 = Math.max(0, rentY - 0.1 * ti), l2 = 5000 * P.months, l3 = 0.25 * ti;
    var d = R(Math.max(0, Math.min(l1, l2, l3)));
    var o1 = TB.tax.compute(Object.assign({ regime: "old", dedOld: v.ded + d }, base));
    var nw = TB.tax.compute(Object.assign({ regime: "new" }, base));
    var saved = o0.total - o1.total, best = o1.total < nw.total ? "old" : "new", least = Math.min(l1, l2, l3);
    var mo = +P.months.toFixed(1);
    return {
      verdict: "You can deduct <em>" + M(d) + "</em> under 80GG",
      sub: "You pay rent and get no HRA, so section 80GG (section 134 of the 2025 Act) applies, in the old regime only. " +
        (saved ? "It cuts your old-regime tax by " + M(saved) + ". " : "") + "With it the old regime costs " + M(o1.total) +
        " and the new " + M(nw.total) + ": the " + A.name(best) + " is cheaper" + (o1.total !== nw.total ? " by " + M(Math.abs(o1.total - nw.total)) : "") + ".",
      cmp: [
        { label: "Rent minus 10% of income", value: R(l1), win: least === l1 },
        { label: "₹5,000 a month" + (mo !== 12 ? ", for " + mo + " months" : ""), value: l2, win: least === l2 && least !== l1 },
        { label: "25% of income", value: R(l3), win: least === l3 && least !== l1 && least !== l2 }
      ],
      rows: [["Deduction under 80GG", d], ["Old regime tax with it", o1.total], ["New regime tax", nw.total], ["Tax saved in the old regime", saved]],
      hint: (d === l2 && l2 < l1 ? "<b>The ₹5,000 a month cap applies.</b> 80GG never gives more than ₹60,000 a year, however high the rent. " : "") +
        "To claim it, you, your spouse and your minor children must not own a home where you live or work, and you file Form No. 31 (it replaced Form 10BA) on the e-filing portal and enter its acknowledgement number in Schedule 80GG of your return.",
      work: [
        ["Total income before 80GG", "Old regime: salary less the ₹50,000 standard deduction, plus other income, less your other deductions", ti],
        ["Limit 1: rent minus 10% of that income", M(rentY) + " − " + M(R(0.1 * ti)), R(l1)],
        ["Limit 2: ₹5,000 a month", mo + " months of rent", l2],
        ["Limit 3: 25% of that income", "", R(l3)],
        ["Old regime tax without it", "", o0.total], ["Old regime tax with it", "", o1.total],
        ["New regime tax", "80GG isn’t allowed in the new regime", nw.total],
        ["Deduction", "The least of the three", d]
      ],
      notes: ["80GG is for anyone who pays rent and has no HRA in their pay, salaried or self-employed.",
        "If you own a home elsewhere, you can still claim 80GG only if you don’t treat that home as one you live in."],
      n: { gg: d, l1: R(l1), l2: l2, l3: R(l3), ti: ti, saved: saved, oldTax: o1.total, newTax: nw.total, ex: 0, months: P.months },
      share: "I can deduct " + M(d) + " of rent under 80GG this tax year.",
      csv: [["Item", "Amount"], ["Total income before 80GG", ti], ["Rent minus 10% of income", R(l1)], ["₹5,000 a month", l2],
        ["25% of income", R(l3)], ["Deduction", d], ["Old regime tax with it", o1.total], ["New regime tax", nw.total]]
    };
  }

  // ---- round-90 E17: the proof list, shown only once a landlord is chosen. In English on every language version.
  // Rule 205(2) of the Income-tax Rules, 2026, Table Sl. No. 1: "Name, address and Permanent Account Number of the
  // landlord or landlords, where the aggregate rent paid during the tax year exceeds ₹ 100000 and relationship with the
  // landlord, if any." Receipts, agreement and bank records are what employers usually ask for, not in the rule.
  var REL = { none: "not related", parent: "parent", spouse: "husband or wife", other: "relative" }, PAN_RENT = 100000;
  function proofs(v, r) {
    var gg = r.n.gg > 0 || !r.n.hra, rent = gg ? 0 : r.n.rent, pan = rent > PAN_RENT, L = [], link = function (s, t) { return '<a href="' + TB.base + s + '/">' + t + "</a>"; };
    if (gg) L.push("<b>No HRA in your pay.</b> Your claim is for rent under 80GG (now section 134), so the landlord’s PAN rule for HRA is not the one that applies. Keep the rent agreement, receipts and bank records.");
    else if (!r.n.ex) L.push("<b>Nothing to claim.</b> On these figures no HRA is tax-free, so no HRA proof is needed.");
    else {
      L.push(pan ? "<b>Landlord’s name, address and PAN.</b> The rule asks for these because your rent of " + M(rent) + " is over " + M(PAN_RENT) + " for the year. If your landlord has no PAN, ask payroll what it accepts."
        : "<b>Landlord’s PAN: not asked for by the rule.</b> Your rent of " + M(rent) + " is not over " + M(PAN_RENT) + " for the year. Your employer may still want the name and address.");
      L.push("<b>Relationship:</b> " + REL[v.rel] + "." + (v.rel === "none" ? "" : " Say so on the form" + (pan ? "." : " if it asks.")));
      L.push("<b>Rent receipts or the rent agreement</b> for the months you claim. " + link("rent-receipt-generator", "Make rent receipts") + ".");
      L.push("<b>Bank records</b> showing the rent leaving your account.");
    }
    if (v.rel === "parent" && (gg || r.n.ex)) L.push("<b>Rent to a parent can count</b> if your parent owns the home, you do not, you live there, and the money really moves. Your parent must show the rent in their own return. " + link("rent-to-parents-calculator", "See what your family keeps") + ".");
    if (v.rel === "spouse" && (gg || r.n.ex)) L.push("<b>Rent to your husband or wife is often refused</b>, because you share the home. Take advice before you claim it.");
    if (v.rel === "other" && (gg || r.n.ex)) L.push("<b>Rent to a relative must be real:</b> they own the home, you do not, and the money moves every month.");
    r.n.panNeeded = pan && r.n.ex ? 1 : 0;
    return '<div lang="en-IN"><h3>What to give your employer</h3><ul class="bullets">' + L.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>" +
      (gg || !r.n.ex ? "" : '<p class="small">HRA proof goes with Form 124 (rule 205 of the Income-tax Rules, 2026) and helps only in the old regime. Your employer sets the date and may ask for more. ' +
        link("payroll-investment-declaration", "Make a worksheet with all your proofs") + ".</p>") + "</div>";
  }
  // ---- end round-90 E17

  var asked = false;   // round-99 G8
  TB.tool({
    render: function (r, v) {
      A.toggle(v);
      // round-99 G8: rent but no HRA asks for the salary (80GG), which is in the "Compare" fold: open it, once each time it is asked
      var ask = !!r.empty && v.how !== "rows" && v.rent > 0 && !v.hra && !v.salary && !v.other, e = document.getElementById("salary"), d = e && e.closest("details");
      if (ask && !asked && d) d.open = true;
      asked = ask;
      if (TB.giveBack) TB.giveBack.offer(!r.empty && r.n.hra ? { hraex: r.n.ex } : null);   // round 116 J3
    },
    calc: function (v) {
      var r = work0(v);
      if (REL[v.rel] && !r.empty) r.html = proofs(v, r);
      return r;
    }
  });
  function work0(v) {
    var sal = v.basic + v.da;
    if (!sal && !v.hra && !v.rent && v.how !== "rows") return { empty: true, emptySub: "Enter your basic pay, the HRA in your salary and the rent you pay." };
    if (v.salary && v.salary < v.basic + v.da + v.hra) return { empty: true, emptySub: "Your gross salary is less than your basic pay, DA and HRA together. Gross salary includes all three: check the figures." };
    var P = periods(v);
    if (P.err) return { empty: true, emptySub: P.err };
    if (!P.list.length) return { empty: true, emptySub: v.how === "rows" ? "Enter the months and the rent for each period." : "Enter the rent you pay." };
    var rentY = 0, hraIn = 0, salIn = 0, ex = 0, a = 0, b = 0, c = 0;
    P.list.forEach(function (p) {
      var h = A.hra(p.sal, p.hra, p.rent, p.city);
      p.h = h; p.ex = R(h.ex);
      rentY += p.rent; hraIn += p.hra; salIn += p.sal; ex += p.ex; a += h.a; b += h.b; c += h.c;
    });
    var hraY = R(hraIn + Math.max(0, 12 - P.months) * v.hra / 12);
    rentY = R(rentY);
    if (!hraY) return gg(v, P, rentY);
    if (!salIn) return { empty: true, emptySub: "Enter your basic pay: two of the three limits are worked out on basic pay and DA." };
    var taxed = hraY - ex, one = P.list.length === 1 ? P.list[0] : null, rows = v.how === "rows";

    var t = null, base = { salary: v.salary, other: v.other, age: v.age };
    if (v.salary) {
      var oNo = TB.tax.compute(Object.assign({}, base, { regime: "old", dedOld: v.ded }));
      var oW = TB.tax.compute(Object.assign({}, base, { regime: "old", salary: v.salary - ex, dedOld: v.ded }));
      var nw = TB.tax.compute(Object.assign({}, base, { regime: "new" }));
      t = { oNo: oNo.total, oW: oW.total, nw: nw.total, saved: oNo.total - oW.total, best: oW.total < nw.total ? "old" : "new" };
    }

    var sub = (taxed ? M(taxed) + " of your " + M(hraY) + " HRA is taxed. " : "All of your HRA is tax-free. ") + "HRA is tax-free only in the old regime.";
    if (t) sub += " There it cuts your tax by " + M(t.saved) + ". With it the old regime costs " + M(t.oW) + " and the new " + M(t.nw) +
      ": the " + A.name(t.best) + " is cheaper" + (t.oW !== t.nw ? " by " + M(Math.abs(t.oW - t.nw)) : "") + ".";
    else sub += " Add your gross salary to compare the two regimes.";

    var hint = "";
    if (!rentY) hint = "<b>No rent, no exemption.</b> HRA is tax-free only for rent you actually pay for the home you live in, so all of it is taxed.";
    else if (one && one.h.by === "rent" && one.rent <= 0.1 * one.sal) hint = "<b>Your rent is below 10% of your salary.</b> The first " + M(R(0.1 * one.sal)) + " of rent (10% of basic pay and DA" + (one.m < 12 ? " for those months" : "") + ") earns no exemption.";
    else if (one && one.h.by === "rent") hint = "<b>Your rent sets the limit.</b> Rent minus 10% of salary is the smallest of the three. Each extra ₹100 of rent would add ₹100 to the exemption, until rent reached " + M(R(Math.min(one.h.a, one.h.c) + 0.1 * one.sal)) + (one.m < 12 ? " for those months." : " a year.");
    else if (one && one.h.by === "hra") hint = "<b>All your HRA is tax-free.</b> The HRA itself is the smallest of the three limits.";
    else if (one) hint = "<b>The city limit applies.</b> " + A.pct(one.city) + " of salary is the smallest of the three" + (one.city === "other" ? "; in one of the eight big cities it would be 50%." : ".");
    if (rentY > 100000) hint += (hint ? " " : "") + "Your rent is over ₹1 lakh a year, so give your employer your landlord’s name, address and PAN in Form No. 124 (it replaced Form 12BB), and say whether the landlord is a relative.";

    var work = [], table = null;
    if (one && !rows) {
      var mo = one.m !== 12 ? " for the " + (+one.m.toFixed(1)) + " months you rented" : "";
      work.push(["Salary for HRA", "Basic pay plus DA that your terms of employment count as salary" + mo, R(one.sal)],
        ["Limit 1: HRA received", mo ? "HRA" + mo : "", R(one.h.a)],
        ["Limit 2: rent minus 10% of salary", M(one.rent) + " − " + M(R(0.1 * one.sal)), R(one.h.b)],
        ["Limit 3: " + A.pct(one.city) + " of salary", A.where(one.city), R(one.h.c)]);
    } else {
      P.list.forEach(function (p) {
        work.push(["Period " + p.n + ": " + (+p.m.toFixed(1)) + " months", "Least of HRA " + M(R(p.h.a)) + ", rent minus 10% of salary " + M(R(p.h.b)) + " and " + A.pct(p.city) + " of salary " + M(R(p.h.c)), p.ex]);
      });
      table = { head: ["Period", "Months", "Rent", "HRA", "Rent − 10%", "50% or 40%", "Tax-free"],
        rows: P.list.map(function (p) { return [String(p.n), String(+p.m.toFixed(1)), R(p.rent), R(p.hra), R(p.h.b), R(p.h.c), p.ex]; }),
        foot: ["Total", String(+P.months.toFixed(1)), rentY, R(hraIn), R(b), R(c), ex] };
    }
    work.push(["Taxed HRA", "HRA for the year" + (P.months < 12 ? ", including months without rent," : "") + " minus the tax-free part", taxed]);
    if (t) work.push(["Old regime tax without the exemption", "", t.oNo], ["Old regime tax with it", "", t.oW], ["New regime tax", "HRA fully taxed", t.nw]);
    // The last step is the headline figure.
    work.push(["Tax-free HRA", one && !rows ? "The least of the three" : "Each period worked out on its own and added up", ex]);

    return {
      verdict: "Tax-free HRA: <em>" + M(ex) + "</em> a year",
      sub: sub,
      cmp: one && !rows ? [
        { label: "HRA you get", value: R(one.h.a), win: one.h.by === "hra", bar: 1 },
        { label: "Rent minus 10% of salary", value: R(one.h.b), win: one.h.by === "rent", bar: one.h.a ? Math.min(1, one.h.b / one.h.a) : 0 },
        { label: A.pct(one.city) + " of salary", value: R(one.h.c), win: one.h.by === "city", bar: one.h.a ? Math.min(1, one.h.c / one.h.a) : 0 }
      ] : null,
      table: table,
      rows: [["Tax-free HRA", ex], ["Taxed HRA", taxed], ["Rent for the year", rentY],
        t ? ["Tax saved in the old regime", t.saved] : null, t ? ["Old regime tax with it", t.oW] : null, t ? ["New regime tax", t.nw] : null],
      hint: hint,
      work: work,
      notes: ["The smallest of the three limits is the tax-free part; the box in green is the one that applies.",
        "In the new regime all HRA is taxed. You can choose the old regime in your return, filed by the due date, even if your employer used the new one.",
        "You can’t claim HRA for a home you own and live in. Keep the rent agreement and rent receipts or bank records."],
      n: { ex: ex, taxed: taxed, hra: hraY, rent: rentY, a: R(a), b: R(b), c: R(c), months: P.months,
        saved: t ? t.saved : 0, oldTax: t ? t.oW : 0, newTax: t ? t.nw : 0, oldNo: t ? t.oNo : 0, gg: 0 },
      share: "My tax-free HRA for 2026-27: " + M(ex) + " a year.",
      csv: [["Item", "Amount"], ["HRA for the year", hraY], ["Rent for the year", rentY], ["Limit: HRA received", R(a)],
        ["Limit: rent minus 10% of salary", R(b)], ["Limit: 50% or 40% of salary", R(c)], ["Tax-free HRA", ex], ["Taxed HRA", taxed]]
        .concat(t ? [["Old regime tax with it", t.oW], ["New regime tax", t.nw]] : [])
    };
  }
})();
