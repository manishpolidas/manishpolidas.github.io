/* Medical bill from employer checker: Income-tax Act, 2025, section 17(2)(a) to (d) and (f), 17(3), Schedule III
   Note 2 (family); Income-tax Rules, 2026, rules 18 and 19. Bill by bill: left out of the perquisite or taxed as
   salary; treatment and stay abroad less the part above the RBI limit; travel abroad only within the rule 19 gross
   total income. Extra tax from TB.tax.compute. Figures from tools/medical_bill_check.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="mb-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };
  var LBL = { ehosp: "Hospital your employer runs", ghosp: "Government or Government-approved hospital",
    lhosp: "Listed illness, approved hospital", other: "Other treatment or medicines", prem: "Premium your employer pays",
    prem2: "Premium your employer repays", abt: "Treatment and stay abroad", abtr: "Travel abroad for treatment",
    allow: "Fixed medical allowance" };
  var WHO = { me: "you", fam: "family", oth: "someone else" };

  function calc(v) {
    var bills = T.list(v, "bl").map(function (r) {
      return { kind: LBL[r.kind] ? r.kind : "other", who: WHO[r.who] ? r.who : "me", amt: amt(r.amt) };
    }).filter(function (b) { return b.amt > 0; });
    if (!bills.length) return { empty: true, emptySub: "Enter each medical bill your employer paid or repaid.", n: { total: 0, extra: 0, exempt: 0 } };

    var sal = amt(v.salary), gtiIn = amt(v.gti), gti = gtiIn || sal, rbi = amt(v.rbi);
    var rows = [], work = [], notes = [], n = { total: 0, exempt: 0 }, t = 0, ex = 0;
    var abroadLeft = bills.filter(function (b) { return b.kind === "abt" && b.who !== "oth"; }).reduce(function (s, b) { return s + b.amt; }, 0);
    var rbiLeft = Math.min(rbi, abroadLeft), travelNoGti = false, famPrem = false;

    bills.forEach(function (b, i) {
      var tax = 0, why;
      if (b.kind === "allow") { tax = b.amt; why = "A fixed allowance is salary"; }
      else if (b.who === "oth") { tax = b.amt; why = "Not family as the Act defines it (Schedule III, Note 2)"; }
      else if (b.kind === "ehosp") why = "Hospital your employer runs (section 17(2)(a))";
      else if (b.kind === "ghosp") why = "Government or approved hospital (section 17(2)(b)(i))";
      else if (b.kind === "lhosp") why = "Listed illness, approved hospital (section 17(2)(b)(ii), rule 18)";
      else if (b.kind === "other") { tax = b.amt; why = "Your own bill paid for you: taxed as salary"; }
      else if (b.kind === "prem") {
        if (b.who === "fam") { tax = b.amt; famPrem = true; why = "Section 17(2)(c) names only your own health"; }
        else why = "Approved scheme, your own health (section 17(2)(c))";
      }
      else if (b.kind === "prem2") why = "Approved scheme, repaid (section 17(2)(d))";
      else if (b.kind === "abt") {
        tax = Math.min(b.amt, rbiLeft); rbiLeft -= tax;
        why = tax ? "Above what the Reserve Bank permits (section 17(3)(a))" : "Within what the Reserve Bank permits (section 17(2)(f))";
      }
      else if (b.kind === "abtr") {
        if (!gti) { tax = b.amt; travelNoGti = true; why = "Taken as taxed: enter your gross total income"; }
        else if (gti > R.gti) { tax = b.amt; why = "Gross total income over " + M(R.gti) + " (rule 19)"; }
        else why = "Gross total income " + M(R.gti) + " or less (section 17(3)(b), rule 19)";
      }
      var free = b.amt - tax;
      rows.push([LBL[b.kind] + " (" + WHO[b.who] + ")", b.amt, free, tax, why]);
      work.push(["Bill " + (i + 1) + ": " + LBL[b.kind], M(b.amt) + (free && tax ? ", of which " + M(free) + " left out" : free ? ", left out" : ", taxed"), tax]);
      t += tax; ex += free;
      n["b" + (i + 1)] = tax;
    });
    work.push(["Taxable", "", t], ["Left out of salary", "", ex]);

    var rg = v.regime === "old" ? "old" : "new", extra = 0, t0, t1;
    if (sal > 0 && t > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + t }, o)).total;
      extra = Math.max(0, t1 - t0);
      work.push(["Your tax without the taxable bills", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with them", "", t1], ["Extra tax", "The difference", extra]);
    }
    if (rbi > abroadLeft) notes.push("The part above the Reserve Bank limit is more than the treatment and stay abroad you entered; only " + M(abroadLeft) + " is counted.");
    if (abroadLeft && !rbi) notes.push("Treatment and stay abroad are left out only up to what the Reserve Bank permits. Ask your bank, and enter any part above it.");
    if (travelNoGti) notes.push("Enter your gross total income or salary: travel abroad for treatment is left out only when it is " + M(R.gti) + " or less before the travel cost.");
    else if (!gtiIn && bills.some(function (b) { return b.kind === "abtr"; })) notes.push("Your salary is used as your gross total income. Enter the real figure (all heads, before deductions) if it differs.");
    if (bills.some(function (b) { return b.kind === "abtr"; })) notes.push("Travel and stay abroad are left out for the patient and one attendant only; a second attendant's costs are taxed.");
    if (famPrem) notes.push("Section 17(2)(c) speaks of the employee's own health, so a family share of a premium your employer pays is shown as taxable. Check with payroll how they treat it.");
    if (bills.some(function (b) { return b.kind === "lhosp"; })) notes.push("The hospital must hold the Chief Commissioner's approval, and the illness must be on the rule 18 list, some only after three or seven days in hospital.");
    notes.push("Information, not advice. Your employer's payroll decides how each bill shows on Form 16.");

    n.total = t; n.exempt = ex; n.extra = extra;
    var steps = ["Keep each bill and, for an approved hospital, its approval details.",
      "Check the taxable bills appear on your Form 16 and that TDS was cut on them."];
    return {
      n: n,
      verdict: t ? "Taxable medical bills: <em>" + M(t) + "</em>" : "Nothing taxable: <em>" + M(0) + "</em>",
      sub: (ex ? M(ex) + " is left out of your salary. " : "") + (t ? (sal ? "The rest adds about " + M(extra) + " to your tax." : "Enter your salary to see the extra tax.") : "On your figures no bill is a taxable perk."),
      table: { head: ["Bill", "Amount", "Left out", "Taxable", "Why"],
        rows: rows.map(function (r) { return { cls: r[3] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", ex + t, ex, t, ""] },
      rows: [["Left out of salary", ex], ["Taxable", t], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Medical bills from employer: " + T.strip(M(t)) + " taxable, " + T.strip(M(ex)) + " left out.",
      csv: [["Bill", "Amount", "Left out", "Taxable", "Why"]].concat(rows)
    };
  }

  TB.calc["medical-bill-from-employer-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "medical-bill-from-employer-checker") TB.tool({ calc: calc });
})();
