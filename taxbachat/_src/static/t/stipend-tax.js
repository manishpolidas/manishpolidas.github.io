/* Scholarship or stipend (tools/stipend_tax.py quotes Schedule II Sl. No. 9 and the heads of income). Three answers are sorted
   into "points to study" and "points to work"; anything mixed is called unclear, never guessed. Tax both ways is TB.tax's. */
(function () {
  var T = TB.T, M = T.money, SLUG = "scholarship-and-stipend-tax-checker";
  var a = function (s, t) { return '<a href="../' + s + '/">' + t + "</a>"; };
  var HEAD = { salary: "salary", fee: "a professional fee", other: "other income" };
  var KIND = {
    phd: "A fellowship can sit on either side. Look at what you must do for it, and whether the research is for your own degree.",
    int: "A college rule that you must do an internship does not by itself make the stipend a scholarship.",
    app: "Read your apprentice or training contract. It should say if you are an employee.",
    med: "House job and residency pay often covers treating patients as well as training. Check if the hospital shows it as salary."
  };

  function calc(v) {
    var none = function (s) { return { empty: true, emptySub: s, n: { status: "" } }; };
    if (!v.use || !v.duty || !v.paper) return none("Choose an answer to each of the three questions about the money.");
    if (!(v.amt > 0)) return none("Enter the scholarship or stipend you got this year.");
    var pos = function (x) { return x > 0 ? x : 0; };
    var work = (v.use === "work") + (v.duty === "staff") + (v.paper === "job" || v.paper === "fee");
    var study = (v.use === "study") + (v.duty === "own") + (v.paper === "award");
    var status = v.use === "study" && v.duty === "own" && (v.paper === "award" || v.paper === "none") ? "free"
      : (work >= 2 && v.use !== "study") || (v.use === "work" && study === 0) ? "taxed" : "unclear";
    var head = v.paper === "fee" ? "fee" : v.paper === "job" || v.duty === "staff" ? "salary" : "other";

    var amt = v.amt, sal = pos(v.sal), inc = pos(v.inc), cost = head === "fee" ? Math.min(amt, pos(v.cost)) : 0, tds = pos(v.tds) + pos(v.tdso);
    var run = function (taxed) {
      var t = TB.tax.compute({ regime: "new", salary: sal + (taxed && head === "salary" ? amt : 0), other: inc + (taxed && head !== "salary" ? amt - cost : 0) });
      return { ti: t.ti, tax: t.total, back: tds - t.total };
    };
    var s0 = TB.tax.slabsFor("new", 30, true)[0], ex = s0.rate === 0 ? s0.to : 0, F = run(false), X = run(true), L = status === "free" ? F : X;
    var must = L.ti > ex, file = must ? "must" : L.back > 0 ? "refund" : "maybe";
    var box = function (label, r, win) {
      return { label: label, value: r.tax, win: win, rows: [["Income taxed", r.ti], ["TDS already cut", tds], [r.back >= 0 ? "Refund" : "Still to pay", Math.abs(r.back)]] };
    };

    var verdict = status === "free" ? "It looks <em>tax-free</em>" : status === "taxed" ? "It looks <em>taxable</em>, as " + HEAD[head] : "<em>Not clear</em>: your facts point both ways";
    var sub = status === "free" ? "Your answers fit a scholarship given to meet the cost of education, which is left out of your income."
      : status === "taxed" ? "Your answers say the money is for work, so the scholarship rule should not cover it."
      : "Part of what you say fits a scholarship and part fits pay for work. Compare the two results below, and settle it with the payer’s papers.";
    var lead = status === "unclear" ? "If it is taxable, y" : "Y";
    var hint = file === "must" ? lead + "ou must file a return, because your income is above " + M(ex) + "." + (L.back > 0 ? " It also gets back " + M(L.back) + "." : "")
      : file === "refund" ? "File a return to get back " + M(L.back) + ". It does not come back by itself."
      : lead + "our income is not above " + M(ex) + ", so you may not have to file. A few other rules can still require it.";
    var steps = [];
    if (status === "free") {
      steps.push(v.paper === "award" ? "Keep the award letter and your fee receipts." : "Ask the payer for a letter saying the money is to meet the cost of your education.");
      if (pos(v.tds)) steps.push("TDS was cut even so. Show the scholarship as exempt income in your return and claim the TDS.");
    } else if (status === "unclear") {
      steps.push("Ask the payer in writing: is this a scholarship for my studies, or pay for work?", "Check Form 26AS and your AIS to see how they reported it.", "For a large sum, ask a chartered accountant before you call it tax-free.");
    } else {
      steps.push("Check Form 26AS and your AIS to see how they reported it, and use the same kind of income unless it is wrong.");
      if (L.back < 0) steps.push("Tax may be due before you file. See " + a("advance-tax-calculator", "advance tax") + ".");
    }
    if (file === "maybe") steps.push("See the " + a("must-i-file-itr-checker", "other reasons you may have to file") + ".");
    else steps.push("Find your form: " + a("which-itr-form", "which ITR form") + ".");
    var notes = [];
    if (KIND[v.kind]) notes.push(KIND[v.kind]);
    if (status !== "free" && head === "salary") notes.push("Salary gets the standard deduction, which is taken off here.");
    if (cost) notes.push("Costs of " + M(cost) + " are taken off the fee. Keep the bills.");
    if (head !== "fee" && pos(v.cost)) notes.push("Costs are not taken off, because only a professional fee allows that here.");
    return {
      verdict: verdict, sub: sub, hint: hint, notes: notes,
      cmp: [box("Tax if it is tax-free", F, status === "free"), box("Tax if it is taxable", X, status === "taxed")],
      next: '<p><b>What to do</b></p><ul class="sp-l"><li>' + steps.join("</li><li>") + "</li></ul>",
      n: { status: status, head: head, file: file, tax0: F.tax, tax1: X.tax, ti1: X.ti, back: L.back },
      text: T.strip(verdict) + ". Tax if tax-free: " + M(F.tax) + "; tax if taxable: " + M(X.tax) + ". " + hint,
      csv: [["Item", "If tax-free", "If taxable"], ["Income taxed", F.ti, X.ti], ["Tax", F.tax, X.tax], ["TDS already cut", tds, tds], ["Refund (minus: to pay)", F.back, X.back]]
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
