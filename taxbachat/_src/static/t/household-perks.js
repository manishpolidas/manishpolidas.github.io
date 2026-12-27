/* Household perks perquisite: Income-tax Rules, 2026, rule 15(4), Table III (household staff; gas, electricity and
   water) and rule 15(5)(a), Table IV, serials 5 (credit card) and 6 (club). Staff and utilities in the employer's name
   are taken as a section 17(1)(c) benefit: taxed for a director, a 20% holder (section 2(79)) or salary in money over
   the rule 17 amount; in the employee's own name, paid by the employer, as section 17(1)(f). Club: less the corporate
   initial fee and business spending; a health club for all employees nil. Card: less official spending. Extra tax
   from TB.tax.compute. Figures from tools/household_perks.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="hp-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var staff = amt(v.staff), util = amt(v.util), club = amt(v.club), card = amt(v.card);
    if (!staff && !util && !club && !card) return { empty: true, emptySub: "Enter what your employer pays for staff, utilities, a club or a card.", n: { total: 0, extra: 0 } };
    var sal = amt(v.salary), dir = on(v.dir), spec = dir || !sal || sal > R.specSal;
    var rows = [], work = [], notes = [], n = {};

    function household(key, label, paid, back, mine) {
      if (!paid) return 0;
      var net = Math.max(0, paid - back), perk, why;
      if (mine) { perk = net; why = "Your own bill paid for you (section 17(1)(f))"; }
      else if (spec) { perk = net; why = dir ? "You are a director or 20% holder (section 17(1)(c))" : sal ? "Salary in money over " + M(R.specSal) + " (rule 17)" : "Taken as over " + M(R.specSal) + ": enter your salary to check"; }
      else { perk = 0; why = "Salary in money " + M(R.specSal) + " or less, not a director: not taxed (section 17(1)(c))"; }
      work.push([label, M(paid) + (back ? " less " + M(back) + " you pay" : ""), perk]);
      rows.push([label, paid, back, perk, why]);
      n[key] = perk;
      return perk;
    }
    var t = household("staff", "Household staff", staff, amt(v.staffr), v.staffw === "me")
      + household("util", "Gas, electricity and water", util, amt(v.utilr), v.utilw === "me");

    if (club) {
      var fee = Math.min(club, amt(v.clubfee)), biz = Math.min(club - fee, amt(v.clubbiz)), back = amt(v.clubr), hc = on(v.hclub);
      var cp = hc ? 0 : Math.max(0, club - fee - biz - back);
      var cw = M(club) + (fee ? " less " + M(fee) + " initial corporate fee" : "") + (biz ? " less " + M(biz) + " business" : "") + (back ? " less " + M(back) + " you pay" : "");
      work.push(["Club", hc ? "Health club or sports facility for all employees: nil" : cw, cp]);
      rows.push(["Club", club, back, cp, hc ? "Given to all employees alike" : fee || biz ? "Corporate fee and business spending left out" : "What your employer pays, less what you pay"]);
      n.club = cp; t += cp;
      if (hc) notes.push("A health club or sports facility given to all employees alike is taken as nil here. The rule joins this with the business-use test by “and”: check with payroll.");
      if (biz) notes.push("Club spending left out as business needs your employer to keep its date and nature and certify it was wholly for business (rule 15(5)(b)).");
    }
    if (card) {
      var cb = Math.min(card, amt(v.cardbiz)), cr = amt(v.cardr), kp = Math.max(0, card - cb - cr);
      work.push(["Credit card", M(card) + (cb ? " less " + M(cb) + " official" : "") + (cr ? " less " + M(cr) + " you pay" : ""), kp]);
      rows.push(["Credit card", card, cr, kp, cb ? "Official spending left out" : "Spends and fees, less what you pay"]);
      n.card = kp; t += kp;
      if (cb) notes.push("Card spending left out as official needs your employer to keep its details and certify it was wholly for official duties (rule 15(5)(b)).");
    }
    work.push(["Taxable perquisites", "", t]);

    var rg = v.regime === "old" ? "old" : "new", extra = 0, t0 = null, t1 = null;
    if (sal > 0) {
      var o = { regime: rg, year: TB.year() };
      t0 = TB.tax.compute(Object.assign({ salary: sal }, o)).total;
      t1 = TB.tax.compute(Object.assign({ salary: sal + t }, o)).total;
      extra = Math.max(0, t1 - t0);
      work.push(["Your tax without the perks", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with them", "", t1], ["Extra tax", "The difference", extra]);
    }
    if ((staff || util) && !dir && !sal) notes.push("Enter your salary in money: staff and utilities in your employer's name are taxed only above " + M(R.specSal) + ", or for a director or 20% holder. They are counted as taxed until you do.");
    if (staff || util) notes.push("Rule 15(4) does not name the clause of section 17(1) it values; this page takes staff and utilities in your employer's name as a section 17(1)(c) benefit. Check with payroll.");
    notes.push("Information, not advice. Your employer's payroll values the perks and shows them on Form 16.");

    var steps = ["Ask payroll whose name the staff and connections are in, and which club and card spends they certify as official.",
      "Check each perk appears on your Form 16 and that TDS was cut on it."];
    n.total = t; n.extra = extra; n.spec = spec;

    return {
      n: n,
      verdict: t ? "Taxable perquisites: <em>" + M(t) + "</em>" : "No taxable perquisite: <em>" + M(0) + "</em>",
      sub: t ? (sal ? "They add about " + M(extra) + " to your tax for the year." : "Enter your salary to see the extra tax.") : "On your figures nothing here is a taxable perk.",
      table: { head: ["Perk", "Employer pays", "You pay", "Perquisite", "Why"],
        rows: rows.map(function (r) { return { cls: r[3] > 0 ? "hi" : "", cells: r }; }),
        foot: ["Total", "", "", t, ""] },
      rows: [["Taxable perquisites", t], ["Extra tax", sal ? extra : "Enter your salary"]],
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>",
      share: "Household perks perquisite: " + T.strip(M(t)) + ".",
      csv: [["Perk", "Employer pays", "You pay", "Perquisite", "Why"]].concat(rows)
    };
  }

  TB.calc["household-perks-perquisite-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "household-perks-perquisite-calculator") TB.tool({ calc: calc });
})();
