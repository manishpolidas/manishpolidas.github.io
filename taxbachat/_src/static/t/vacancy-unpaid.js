/* Vacancy and unpaid rent: the annual value of a let property under section 21 of the Income-tax Act, 2025, with the
   unpaid rent left out (rule 21 met) and counted (not met), and the tax on rent recovered later (section 23). The
   annual value and the income come from TB.calc["rental-income-tax-calculator"] (rent-let.js, loaded by this page).
   Section 21(2) gives relief where the rent is lower "owing to such vacancy". If the rent would have been lower even
   with no empty months, that is open to two readings, and both are shown. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, RENTAL = "rental-income-tax-calculator", D = (T.data() || {}).r || {};
  var pos = function (x) { return Math.max(0, +x || 0); };
  var stop = function (t) { return { empty: true, emptySub: t }; };
  // Rule 21: [field, condition, answers that meet it]
  var COND = [
    ["qbona", "The tenancy was genuine", ["yes"]],
    ["qleft", "The tenant has left, or you acted to make them leave", ["left", "steps"]],
    ["qoth", "The tenant is not in another property of yours", ["no"]],
    ["qlegal", "You took steps to sue, or suing would be futile", ["steps", "futile"]],
    ["qlost", "The rent is shown to be lost for good", ["yes"]]
  ];

  TB.tool({
    calc: function (v) {
      var exp = pos(v.exp), rent = pos(v.rent) || exp, vac = pos(v.vac), unp = pos(v.unp), rec = pos(v.rec);
      if (!exp) return pos(v.rent) ? stop("Enter the rent it could fetch a month, even if it is the same as your rent. It decides whether empty months or unpaid rent lower your tax.") : { empty: true };
      if (vac > 12) return stop("Enter between 0 and 12 empty months.");
      var due = rent * (12 - vac);
      if (unp > due + 0.5) return stop("The unpaid rent is more than the " + M(R(due)) + " due for the months it was let. Enter this year’s unpaid rent only.");
      if (rec > unp) return stop("The rent recovered is more than the unpaid rent. Enter only what you recovered of this year’s unpaid rent.");
      var never = vac === 12 && v.vlet === "no", E = R(exp * 12);

      function run(o) {
        var r = TB.calc[RENTAL]({ rent: o.rent, months: o.months, exp: exp, unreal: o.unreal, mtax: pos(v.mtax), "int": pos(v["int"]), salary: 0, other: 0, ded: 0, bf: 0, pre: 0, age: 0,
          _given: { months: true, exp: true } }).n;
        return { av: r.av, nav: r.nav, std: r.std, inc: r.hp };
      }
      var full = run({ rent: 0, months: 12, unreal: 0 });      // annual value = the rent it could fetch
      // One case: u is the unpaid rent left out. lo: relief given; hi: the stricter reading of "owing to such vacancy".
      function caseOf(u) {
        if (never) return { lo: full, hi: full, relief: false, strict: false, got: 0 };
        var lo = run({ rent: rent, months: 12 - vac, unreal: u }), relief = vac > 0 && due - u < exp * 12;
        var strict = relief && rent * 12 - u < exp * 12;
        return { lo: lo, hi: strict ? full : lo, relief: relief, strict: strict, got: R(due - u) };
      }
      var left = caseOf(unp), inn = caseOf(0);
      var c = COND.map(function (q) { var a = v[q[0]]; return { t: q[1], a: a, ok: q[2].indexOf(a) >= 0 }; });
      var open = c.filter(function (q) { return !q.a; }).length, okN = c.filter(function (q) { return q.ok; }).length;
      var met = unp > 0 && okN === c.length, x = met ? left : inn, cut = inn.lo.av - left.lo.av;
      var later = met ? rec - R(rec * D.ded) : 0;

      var verdict = "Annual value: <em>" + M(x.lo.av) + "</em>" + (x.strict ? ", or <em>" + M(x.hi.av) + "</em> on a stricter reading" : "");
      var inc = function (r) { return r.inc < 0 ? "a loss of " + M(-r.inc) : M(r.inc); };
      var sub = "Income from the property: " + inc(x.lo) + (x.strict ? ", or " + inc(x.hi) : "") + ". ";
      if (unp) sub += met ? "On your answers, the unpaid rent meets all " + c.length + " conditions and is left out."
        : "The unpaid rent is counted: " + okN + " of " + c.length + " conditions are met" + (open ? ", " + open + " not answered" : "") + ".";
      else sub += x.relief ? "The empty months lower it below the " + M(E) + " the property could fetch." : "The empty months do not lower it.";
      if (!unp && !vac) sub = "Income from the property: " + inc(x.lo) + ". Enter empty months or unpaid rent to see their effect.";

      var hint = [];
      if (x.strict) hint.push("<b>Two readings.</b> Relief is for rent that is lower “owing to such vacancy”. Here it would be below " + M(E) + " even with no empty months, so an officer could say vacancy isn’t the reason. Get advice before you use the lower figure.");
      if (unp && !cut) hint.push("<b>Leaving the unpaid rent out changes nothing here.</b> The property could fetch " + M(E) + ", and the annual value can’t go below that unless empty months lower it.");
      else if (unp && !met) hint.push("<b>Worth up to " + M(cut) + ".</b> If every condition is met, the annual value falls to " + M(left.lo.av) + (left.strict ? ", though a stricter reading keeps it at " + M(left.hi.av) : "") + ".");
      if (never) hint.push("<b>Empty all year and never let.</b> The vacancy rule speaks of a property that is let, so this page uses the rent it could fetch. If you could treat it as one of your two self-occupied homes, its value may be nil.");
      else if (vac === 12) hint.push("<b>Empty all year.</b> The Act covers a let property vacant for the whole year, but whether an earlier letting is enough can be argued. Without relief the annual value is " + M(E) + ".");
      if (met && v.qlegal === "futile") hint.push("<b>Futile to sue?</b> The rule asks you to satisfy the Assessing Officer of that. Keep the reasons and papers.");
      if (rec && met) hint.push("<b>When you recover " + M(rec) + ":</b> " + M(later) + " is taxed in the year you get it, after 30% off.");
      if (rec && met && cut < unp) hint.push("<b>Check before you pay tax twice.</b> Leaving the unpaid rent out lowered your annual value by only " + M(cut) + ", yet section 23 taxes what you recover with no exception for this. Ask an adviser.");
      if (rec && unp && !met) hint.push("<b>If you recover it later:</b> it was already counted this year, so it should not be counted again. Keep this working with your papers.");

      var rows = [["Rent the property could fetch", E], ["Rent for the months it was let", never ? 0 : R(due)]];
      if (unp) rows.push(["Annual value, unpaid rent left out", left.lo.av], ["Annual value, unpaid rent counted", inn.lo.av]);
      if (x.strict) rows.push(["Annual value on the stricter reading", x.hi.av]);
      if (rec) rows.push(["Taxed later, when the rent is recovered", later]);

      var work = [["Rent it could fetch", M(exp) + " × 12", E]];
      if (!never) {
        work.push(["Rent due", M(rent) + " × " + (12 - vac) + " months let", R(due)]);
        if (unp) work.push(["Unpaid rent", met ? "Left out: every condition is met" : "Not left out: conditions not all met", met ? -R(unp) : 0]);
      }
      work.push(["Annual value", x.relief ? "Empty for part or all of the year and the rent is lower: the rent received or due" : never ? "Never let: the rent it could fetch" : "The higher of the two", x.lo.av]);
      if (x.lo.av > x.lo.nav) work.push(["Less property tax you paid", "Up to the annual value", x.lo.nav - x.lo.av]);
      work.push(["Less 30%", "Flat, no bills needed", -x.lo.std]);
      if (pos(v["int"])) work.push(["Less loan interest", "In full for a let property", -R(pos(v["int"]))]);
      work.push(["Income from the property", "A minus sign is a loss", x.lo.inc]);
      if (rec) work.push(["Recovered later", met ? M(rec) + " less 30%" : "Already counted this year", later]);

      var ans = c.map(function (q) { return [q.t, q.ok ? "Met" : q.a ? "Not met" : "Not answered"]; });
      var nx = [];
      if (unp && !met) nx.push("<li>Look at each condition marked not met or not answered. Steps you take during the tax year may still count.</li>");
      if (rec) nx.push("<li>See the tax on rent you recover with the <a href=\"../rent-arrears-calculator/\">rent arrears tax calculator</a>.</li>");
      nx.push("<li>See the tax for the year with the <a href=\"../" + RENTAL + "/\">rental income tax calculator</a>" + (met || !unp ? "." : ". Do not enter the unpaid rent there unless every condition is met.") + "</li>");
      return {
        verdict: verdict, sub: sub, rows: rows, table: unp ? { head: ["Condition for unpaid rent", "Your answer"], rows: ans } : null,
        hint: hint.join("<br>"), work: work,
        notes: ["Rent you expected but had no tenant for is not unpaid rent. It is dealt with by the vacancy rule."],
        next: "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.join("") + "</ul></div>",
        csv: [["Item", "Amount"]].concat(rows, [["Income from the property", x.lo.inc]], unp ? ans : []),
        n: { av: x.lo.av, avHi: x.hi.av, inc: x.lo.inc, incHi: x.hi.inc, avLeft: left.lo.av, avIn: inn.lo.av, met: met ? 1 : 0, ok: okN,
          relief: x.relief ? 1 : 0, strict: x.strict ? 1 : 0, later: later }
      };
    }
  });
})();
