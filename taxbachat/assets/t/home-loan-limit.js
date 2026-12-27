/* Home loan interest limit (tools/home_loan_limit.py): Income-tax Act, 2025, section 22(2), (4), (5), old 24(b). Each loan gets the
   higher limit (bought or built, finished within five years from the end of the tax year of borrowing, certificate) or the
   lower one; then one combined cap. Finance Act, 2026, section 38: the five-part interest is inside it. Limits: TB.tax.L. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, HI = L.home24b, LO = L.home24bLow, YEARS = 5, PARTS = 5;
  var SLUG = "home-loan-2-lakh-eligibility";
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var date = function (s) { return /^(19|20|21)\d\d-\d\d-\d\d$/.test(s || "") ? s : ""; };
  var words = function (s) { var m = s.split("-"); return +m[2] + " " + MON[+m[1] - 1] + " " + m[0]; };
  var ty = function (s) { return +s.slice(0, 4) - (+s.slice(5, 7) < 4 ? 1 : 0); };   // the year a tax year starts in
  var HOME = { a: "Home 1", b: "Home 2", let: "Let out" }, WHAT = { buy: "buying", build: "building", fix: "repairs" };

  function calc(v) {
    var y0 = +TB.year().slice(0, 4), isNew = v.regime === "new", rows = [], loans = [], notes = [], hint = [], todo = [];
    var none = { limit: -1, ded: 0, lost: 0, high: 0, low: 0 }, ask = 0, typed = 0;

    T.list(v, "ln").forEach(function (r) {
      var x = { no: loans.length + 1, home: HOME[r.lnh] ? r.lnh : "a", what: WHAT[r.lnp] ? r.lnp : "buy", b: date(r.lnb), c: date(r.lnc),
        cert: r.lnq !== "no", moved: r.lnr === "yes", q: amt(r.lni), pre: amt(r.lnx), by: "", now: true, part: 0 };
      if (!x.b && !x.c && !x.q && !x.pre) return;
      typed++;
      if (x.home === "let") { x.st = "let"; x.why = "Let out: this limit does not apply"; }
      else if (x.what === "fix") { x.st = "low"; x.why = "Borrowed for repairs or rebuilding"; }
      else if (!x.b) { ask++; return; }
      else {
        x.by = (ty(x.b) + 1 + YEARS) + "-03-31";
        x.now = !!x.c && ty(x.c) <= y0;
        if (x.c ? x.c > x.by : x.by < y0 + "-04-01") { x.st = "low"; x.why = x.c ? "Finished after the last day" : "The last day has passed"; x.late = true; }
        else if (!x.cert) { x.st = "low"; x.why = "No certificate from the lender"; x.paper = true; }
        else if (!x.c) { x.st = "open"; x.why = "If it is finished in time"; }
        else { x.st = "ok"; x.why = "Bought or built, in time, with a certificate"; }
        var k = x.c ? y0 - ty(x.c) + 1 : 0;
        if (x.pre && x.now && ty(x.b) < ty(x.c) && k >= 1 && k <= PARTS) { x.part = x.pre / PARTS; x.k = k; }
        if (x.pre && x.c && ty(x.b) >= ty(x.c)) notes.push("Loan " + x.no + ": you borrowed in the year the home was bought or completed, or later, so there is no interest from before that year to spread.");
        else if (x.pre && k > PARTS) notes.push("Loan " + x.no + ": the five yearly parts of the earlier interest are over.");
      }
      if (x.what === "fix" && x.pre && x.home !== "let") notes.push("Loan " + x.no + ": interest from before completion is spread only for a home bought or built with the loan, so it is left out.");
      x.sum = x.now ? x.q + x.part : 0;
      loans.push(x);
    });
    if (!loans.length || ask) return { empty: true, emptySub: ask ? "Enter the date you borrowed for each loan to buy or build." : "Enter what you borrowed for, the date and this year’s interest.", n: none };

    var is = function (s) { return loans.filter(function (x) { return x.st === s; }); };
    var ok = is("ok"), open = is("open"), low = is("low"), let_ = is("let"), own = loans.length - let_.length;
    var add = function (a) { return a.reduce(function (s, x) { return s + x.sum; }, 0); };
    var high = add(ok), lowSum = add(low), a1 = Math.min(high, HI), a2 = Math.min(lowSum, LO), cap = ok.length ? HI : LO;
    var old = Math.round(Math.min(HI, a1 + a2)), ded = isNew ? 0 : old, total = Math.round(high + lowSum), lost = total - old;
    var limit = ok.length ? 2 : open.length ? 1 : low.length ? 0 : 3;
    var waits = loans.filter(function (x) { return x.st !== "let" && !x.now; });

    var verdict, sub;
    if (limit === 2) {
      verdict = "You get the <em>" + M(HI) + "</em> limit";
      sub = low.length ? "Loan " + low.map(function (x) { return x.no; }).join(" and ") + " gets only " + M(LO) + ", inside the same " + M(HI) + " total."
        : ok.length > 1 ? "It is one limit for all these loans together, not one each." : "You borrowed to buy or build, it is finished in time and you have the certificate.";
    } else if (limit === 1) {
      var first = open.map(function (x) { return x.by; }).sort()[0];
      verdict = "You get <em>" + M(HI) + "</em> if the home is finished by " + words(first);
      sub = "After that day the limit for the loan is " + M(LO) + " a year.";
    } else if (limit === 0) {
      verdict = "Only the <em>" + M(LO) + "</em> limit applies";
      sub = low.length === 1 ? low[0].why + "." : "None of these loans passes every test for " + M(HI) + ".";
    } else {
      verdict = "The " + M(HI) + " limit <em>does not apply</em> to a home you let out";
      sub = "Its interest comes off the rent. A separate limit applies to how much of a loss you can use against other income.";
    }
    if (isNew && own) sub += " That is in the old regime. In the new regime, interest on a home you don’t let out gets no deduction.";

    low.forEach(function (x) {
      if (x.paper) hint.push("<b>Loan " + x.no + " can still get " + M(HI) + ".</b> Get the interest certificate from the lender" + (x.c ? "." : ", and finish by " + words(x.by) + "."));
    });
    if (waits.length) hint.push("<b>Nothing to deduct yet on loan " + waits.map(function (x) { return x.no; }).join(" and ") + ".</b> The deduction starts in the tax year the home is bought or completed. Keep each year’s interest figure until then.");
    if (lost > 0 && !isNew) hint.push("<b>" + M(lost) + " of interest is over the limit</b> and is not carried forward.");

    ok.concat(open).forEach(function (x) { if (x.moved) todo.push("Loan " + x.no + ": ask for a certificate that also shows the interest on the new loan, and keep papers showing it repaid the old one."); });
    open.forEach(function (x) { todo.push("Loan " + x.no + ": get written proof of completion dated on or before " + words(x.by) + "."); });
    if (ok.length) todo.push("Keep the completion or possession papers with the loan papers. The date decides the limit every year.");
    if (own) todo.push("Get this year’s interest certificate before you file, and give it to your employer if you claim through salary.");

    if (loans.some(function (x) { return x.moved && x.what !== "fix"; })) notes.push("The five years are counted from the first loan. The Act accepts interest on a new loan that repaid it, but does not say which date counts. Extra money borrowed on top is a separate loan: add it as one.");
    if (loans.some(function (x) { return x.what === "build" && x.st !== "let"; })) notes.push("For a loan paid out in parts, this page counts from the first payout. Later payouts could have a later last day.");
    if (loans.some(function (x) { return x.c && x.b && x.c < x.b && x.what !== "fix" && x.st !== "let"; })) notes.push("You borrowed after the home was bought or completed. Keep proof that the loan paid for the home itself, or the higher limit could be questioned.");
    if (low.length > 1) notes.push("Loans at the lower limit share one " + M(LO) + " here, because the Act caps the combined amount.");
    if (let_.length) notes.push("Loans on a home you let out are left out of the total.");
    if (isNew && loans.some(function (x) { return x.part; })) notes.push("The new regime’s list names the year’s interest and not the five-part interest. This page allows neither, the careful reading.");

    loans.forEach(function (x) {
      rows.push({ cls: x.st === "low" ? "hi" : "", cells: ["Loan " + x.no + " (" + HOME[x.home] + ", " + WHAT[x.what] + ")",
        x.st === "let" ? "No limit here" : x.st === "low" ? M(LO) : M(HI), x.why, x.by ? words(x.by) : "Not needed", x.st === "let" ? "Left out" : M(Math.round(x.sum))] });
    });
    var work = [];
    loans.forEach(function (x) {
      if (x.by) work.push(["Loan " + x.no + ": last day to finish", "Borrowed " + words(x.b) + ", in the year that ended 31 March " + (ty(x.b) + 1) + ", plus five years", words(x.by)]);
      if (x.part) work.push(["Loan " + x.no + ": earlier interest", M(x.pre) + " ÷ 5, part " + x.k + " of 5", Math.round(x.part)]);
    });
    if (ok.length) work.push(["Loans at the higher limit", M(Math.round(high)) + ", up to " + M(HI), Math.round(a1)]);
    if (low.length) work.push(["Loans at the lower limit", M(Math.round(lowSum)) + ", up to " + M(LO), Math.round(a2)]);
    if (own) work.push(["Both together, old regime", "Up to " + M(HI) + " for all homes you don’t let out", old]);

    var head = ["Loan", "Limit", "Why", "Finish by", "Interest counted this year"];
    return {
      verdict: verdict, sub: sub, hint: hint.join("<br>"),
      rows: own ? [["Interest counted this year", total], ["You can deduct, old regime", old], isNew ? ["You can deduct, new regime", 0] : null, lost ? ["Over the limit", lost] : null].filter(Boolean) : [],
      table: { head: head, rows: rows }, work: work, notes: notes,
      next: todo.length ? '<p><b>What to do</b></p><ul class="hl-l"><li>' + todo.join("</li><li>") + "</li></ul>" : "",
      n: { limit: limit, ded: ded, old: old, lost: lost, high: Math.round(high), low: Math.round(lowSum), cap: cap },
      text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(rows.map(function (r) { return r.cells; }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
