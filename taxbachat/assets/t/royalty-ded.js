/* Royalty deduction calculator: book royalty of a resident author (section 151, old 80QQB) or patent royalty of a
   resident patentee (section 152, old 80RRB), Income-tax Act, 2025. The part that counts: royalty from India, plus
   foreign royalty brought in within six months (151(4), 152(4)); for a book not sold outright, not above 15% of the
   value of copies sold (151(3)); under a compulsory licence, not above the Controller's terms (152(3)). Expenses are
   spread in proportion. Deduction: the lower of that income and the cap (151(2), 152(2)); old regime only
   (202(2)(a)(xii)). Tax from TB.tax.total. Figures from tools/royalty_deduction.py through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc;
  var on = function (x) { return x === true || x === "1" || x === 1 || x === "on"; };
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var ul = function (a) { return '<ul class="rd-l">' + a.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var book = v.kind !== "patent", rin = amt(v.rin), rfx = amt(v.rfx), fxin = Math.min(amt(v.fxin), rfx), exp = amt(v.exp);
    var gross = rin + rfx;
    if (!gross) return { empty: true, emptySub: "Enter the royalty you received for the year." };
    var age = +v.age || 0, oth = amt(v.oth), sec = book ? "151" : "152", old = book ? "80QQB" : "80RRB";
    var net = Math.max(0, gross - exp);                         // the royalty in your income either way
    var why = [];
    if (v.res === "nr") why.push("Only a resident in India can claim it (section " + sec + "(1)).");
    if (book && on(v.excl)) why.push("School text-books, guides, journals, magazines, diaries, commentaries and the like are not “books” for this deduction (section 151(8)(b)).");
    if (!book && !on(v.p03)) why.push("The patent must be registered on or after 1 April 2003 under the Patents Act, 1970 (section 152(1)(c)).");
    if (!book && !on(v.inv)) why.push("Only the true and first inventor recorded as patentee, or a joint one, can claim it (section 152(8)(d)).");

    var work = [["Royalty from India", "Gross", rin]];
    if (rfx) work.push(["Royalty earned abroad", "Gross", rfx]);
    var base = rin + fxin, cut = [];
    if (rfx > fxin) { work.push(["Less: foreign royalty not brought in", "Within " + R.fxMonths + " months after the year (section " + sec + "(4))", -(rfx - fxin)]); cut.push("foreign royalty not brought in"); }
    var lim = null;
    if (book && v.lump !== "all") {
      var sales = amt(v.sales);
      if (!sales && !why.length) return { empty: true, emptySub: "Enter the value of copies sold in the year: royalty above " + R.bookPct + "% of it is ignored (section 151(3))." };
      lim = Math.round(sales * R.bookPct / 100);
      if (base > lim) { work.push(["Less: royalty above " + R.bookPct + "% of copies sold", M(sales) + " × " + R.bookPct + "% = " + M(lim) + " (section 151(3))", -(base - lim)]); base = lim; cut.push("royalty above " + R.bookPct + "% of copies sold"); }
    }
    if (!book && on(v.comp)) {
      var ctrl = amt(v.ctrl);
      if (ctrl && base > ctrl) { work.push(["Less: above the Controller’s licence terms", "Section 152(3)", -(base - ctrl)]); base = ctrl; cut.push("royalty above the Controller’s terms"); }
    }
    var expShare = gross ? Math.round(exp * base / gross) : 0;
    if (exp) work.push(["Less: expenses on the part that counts", M(exp) + " × " + M(base) + " ÷ " + M(gross), -expShare]);
    var counts = Math.max(0, base - expShare);
    work.push(["Royalty income that counts", "", counts]);
    var ded = why.length ? 0 : Math.min(counts, R.cap);
    if (!why.length) work.push(["Deduction", "The lower of " + M(counts) + " and " + M(R.cap) + " (section " + sec + "(2))", ded]);

    var inc = oth + net;
    var oldW = TB.tax.total(inc, "old", age), oldD = TB.tax.total(Math.max(0, inc - ded), "old", age), nw = TB.tax.total(inc, "new", age);
    var saved = oldW - oldD, best = oldD < nw ? "old" : nw < oldD ? "new" : "same";

    var o = { n: { gross: gross, counts: counts, ded: ded, saved: saved, oldTax: oldD, newTax: nw, best: best, lim: lim } };
    if (why.length) {
      o.verdict = "No deduction under section " + sec;
      o.sub = "On your answers this royalty does not qualify. It is still taxed with your other income.";
    } else {
      o.verdict = "Deduction under section " + sec + ": <em>" + M(ded) + "</em>";
      o.sub = (saved ? "Saves " + M(saved) + " of tax in the old regime. " : "No tax saved: your income is already below the taxable level in the old regime. ") +
        "Not allowed in the new regime (section 202(2)(a)(xii)).";
    }
    o.rows = [["Royalty in your income, after expenses", net], ["Part that counts", counts], ["Deduction (section " + sec + ", old " + old + ")", ded],
      ["Tax, old regime, with the deduction", oldD], ["Tax, new regime (no deduction)", nw],
      ["Lower tax", best === "same" ? "Same in both" : best === "old" ? "Old regime, by " + M(nw - oldD) : "New regime, by " + M(oldD - nw)]];
    o.work = work;
    var notes = [];
    if (why.length) notes = notes.concat(why);
    if (cut.length) notes.push("Left out of the deduction (still taxed): " + cut.join("; ") + ".");
    if (counts > R.cap && !why.length) notes.push("Only " + M(R.cap) + " can be deducted in a year; the rest is taxed as usual.");
    if (exp) notes.push("The Act does not say how expenses are split when part of the royalty is left out; they are spread here in proportion. Check with your tax adviser.");
    notes.push("Tax at slab rates with cess on your other income plus the royalty after expenses; special-rate income such as capital gains is left out.");
    notes.push("Information, not advice. Whether a book or a patent qualifies is for you to check.");
    o.notes = notes;
    var steps = [];
    if (!why.length) {
      steps.push(book ? "Get Form No. 36 from your publisher or whoever paid you, verified by them (rule 70)." : "Get Form No. 37 from the Controller of Patents (rule 71).");
      if (fxin) steps.push("For the royalty from abroad, get Form No. 38 from the Reserve Bank of India or another authorised authority (rule 72).");
      steps.push(best === "new" ? "The new regime costs less even with the deduction: compare before you choose." : "Choose the old regime in your return to claim it; with business or professional income, the switch has limits (section 202(4)).");
      if (rfx > fxin) steps.push("Foreign royalty not yet brought in still counts if it comes in within " + R.fxMonths + " months after 31 March 2027, or a longer time allowed.");
    }
    steps.push("Keep the royalty statements and certificates with your return papers.");
    o.next = '<div class="nx"><p><b>Next steps</b></p>' + ul(steps) + "</div>";
    o.share = why.length ? "My royalty does not qualify for the section " + sec + " deduction." : "Royalty deduction under section " + sec + ": " + T.strip(M(ded)) + ".";
    o.csv = [["Item", "Value"]].concat(o.rows.map(function (r) { return [r[0], r[1]]; }));
    return o;
  }

  TB.calc["royalty-deduction-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "royalty-deduction-calculator") TB.tool({ calc: calc });
})();
