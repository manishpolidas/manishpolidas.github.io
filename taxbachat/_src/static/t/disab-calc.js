/* Disability and serious illness deductions: 80U (your disability, section 154), 80DD (a dependant's, section 127) and
   80DDB (listed serious diseases, section 128), per person, the total and the tax saved in the old regime. */
(function () {
  var T = TB.T, M = T.money, R = Math.round;
  var RELS = { spouse: "spouse", child: "child", parent: "parent", sibling: "brother or sister" };

  TB.tool({
    calc: function (v) {
      var resident = String(v.res) !== "0", old = v.reg !== "new";
      var people = [], i;
      for (i = 0; i < 4; i++) {
        if (i > 0 && !v["inc" + i]) continue;
        people.push({
          i: i, label: i === 0 ? "You" : "Dependant " + i + " (" + (RELS[v["rel" + i]] || "dependant") + ")",
          dis: !!v["dis" + i], pct: +v["pct" + i] || 0, u: i > 0 && !!v["u" + i],
          ill: !!v["ill" + i], age: +v["age" + i] || 0, sp: +v["sp" + i] || 0, re: +v["re" + i] || 0
        });
      }
      var any = people.some(function (p) { return p.dis || p.ill; });
      if (!any) return { empty: true, emptySub: "Choose a disability or a serious disease for yourself or a dependant." };

      var total = 0, d80u = 0, d80dd = 0, d80ddb = 0, rows = [], work = [], notes = [], flags = [];
      people.forEach(function (p) {
        var a = 0, b = 0, c = 0, why = [];
        if (p.dis) {
          var flat = p.pct >= 80 ? 125000 : p.pct >= 40 ? 75000 : 0;
          if (!flat) why.push("a disability under 40% earns nothing");
          else if (p.i === 0) { a = flat; }
          else if (p.u) why.push("80DD is not allowed when the dependant claims 80U themselves");
          else { b = flat; }
          if (flat && p.i === 0) work.push([p.label + ": 80U", (p.pct >= 80 ? "At 80% or more" : "At 40% or more, under 80%") + ", flat, no bills", a]);
          if (flat && p.i > 0 && !p.u) work.push([p.label + ": 80DD", (p.pct >= 80 ? "At 80% or more" : "At 40% or more, under 80%") + ", up to this amount (section 127(1)): keep the bills", b]);
        }
        if (p.ill) {
          var lim = p.age >= 60 ? 100000 : 40000, most = Math.min(lim, p.sp);
          c = Math.max(0, most - p.re); // 128(3): the deduction itself is reduced by what was reimbursed
          work.push([p.label + ": 80DDB", "Spent " + M(p.sp) + ", limit " + M(lim) + (p.age >= 60 ? " (60 or older)" : "") + (p.re ? ", less " + M(p.re) + " reimbursed" : ""), c]);
          if (p.re && p.re >= most) why.push("the reimbursement is as much as the deduction or more, so nothing is left under 80DDB");
        }
        if (!resident) { a = b = c = 0; }
        d80u += a; d80dd += b; d80ddb += c;
        var sum = a + b + c; total += sum;
        rows.push({ label: p.label, value: sum, rows: [["80U", a], ["80DD", b], ["80DDB", c]] });
        if (why.length && resident) flags.push(p.label + ": " + why.join("; ") + ".");
      });

      var tax = null, ded = old ? total : 0;
      if (v.inc) tax = TB.care.save(v.inc, ded, v.age);
      var verdict, sub, hint = "";
      if (!resident) {
        verdict = "Nothing counts for a non-resident";
        sub = "The guides state all three deductions for a resident of India.";
      } else if (!old) {
        verdict = "The new regime gives you none of this";
        sub = "These would be worth <em>" + M(R(total)) + "</em> in the old regime. Compare the two in the old vs new regime calculator.";
      } else {
        verdict = "Your deduction: <em>" + M(R(total)) + "</em>";
        sub = tax ? "That saves you about " + M(tax.saved) + " in tax (old regime)." : "Enter your income to see the tax it saves.";
      }
      if (flags.length) hint = "<b>Check this.</b> " + flags.join(" ");
      if (tax && old && resident && total && tax.saved === 0) hint += " Your income is too low for the deduction to cut your tax.";

      work.push(["Total deduction", old && resident ? "Old regime, resident" : "Not allowed: " + (!resident ? "non-resident" : "new regime"), R(ded)]);
      if (tax) {
        work.push(["Your tax without it", "Old regime on " + M(v.inc), tax.before]);
        work.push(["Your tax with it", "Old regime on " + M(Math.max(0, v.inc - ded)), tax.after]);
        work.push(["Tax saved", "", tax.saved]);
      }
      notes.push("Old regime only, and only for a resident in India. Keep the disability certificate, a specialist's prescription naming the disease, and the treatment bills.");
      if (d80dd) notes.push("80DD: section 127(1) of the Income-tax Act, 2025 says a deduction “up to ₹75,000” (₹1,25,000 for severe disability), where the old 80DD gave a flat sum. We count the full amount; whether it is now limited to what you spent is not confirmed, so keep the bills and receipts.");
      notes.push("Not stated in the site's guides, so check first: whether one person can bring both 80DD and 80DDB, whether a HUF can claim, and the exact test for who is dependent.");

      return {
        verdict: verdict, sub: sub, cmp: rows.slice(0, 4).map(function (r) { return { label: r.label, value: R(r.value), rows: r.rows }; }),
        rows: [["80U (you)", d80u], ["80DD (dependants)", d80dd], ["80DDB (serious disease)", d80ddb], ["Total deduction", R(ded)], tax ? ["Tax saved", tax.saved] : null],
        hint: hint, work: work, notes: notes,
        n: { d80u: R(d80u), d80dd: R(d80dd), d80ddb: R(d80ddb), total: R(total), ded: R(ded), saved: tax ? tax.saved : 0, tax0: tax ? tax.before : 0, tax1: tax ? tax.after : 0 },
        share: "My disability and serious illness deduction: " + M(R(ded)) + (tax ? ", saving " + M(tax.saved) + " in tax." : "."),
        csv: [["Item", "Amount"], ["80U", d80u], ["80DD", d80dd], ["80DDB", d80ddb], ["Total", R(ded)], ["Tax saved", tax ? tax.saved : 0]]
      };
    }
  });
})();
