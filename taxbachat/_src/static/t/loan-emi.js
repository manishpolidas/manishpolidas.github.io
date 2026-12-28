/* EMI calculator: the EMI, the interest, a year-by-year table, and what a rate change or a prepayment does.
   The sums are in loan-lib.js (monthly reducing balance, as banks work it). */
(function () {
  var T = TB.T, L = TB.loan;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var lk = function (n) { return n >= 1e5 ? T.lakh(n) : T.money(n); };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  // ---- BEGIN round-87 emi-calculator: a loan already running (blank section: nothing below runs)
  var stop = function (s) { return { empty: true, emptySub: s }; };
  // The yearly rate at which n EMIs of e exactly repay B (0 when they add up to B or a rounding under it).
  function rateOf(B, e, n) {
    if (e * n <= B) return 0;
    var lo = 0, hi = 101;
    for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if (L.emi(B, mid, n) < e) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }
  function running(v) {
    var B = v.rbal, e = v.remi, n = Math.round(v.rleft), M = T.money;
    if (!(B > 0)) return stop("Enter what you still owe on the running loan. To work out a new loan instead, clear the running-loan section.");
    if (B < 1000) return stop("Enter a balance of at least ₹1,000 for the running loan.");
    if (!(e > 0)) return stop("Enter the EMI you pay now on the running loan.");
    if (!(n >= 1)) return stop("Enter how many EMIs are left on the running loan.");
    if (n > 600) return stop("Enter 600 EMIs or fewer for the running loan (50 years).");
    // Lenders round the EMI, so allow ₹1 an EMI before calling the figures wrong.
    if (e * n < B - n) return stop("Enter the three running-loan figures again: " + n + " EMIs of " + M(e) + " come to " + M(e * n) + ", less than the " + M(B) + " you owe.");
    if (v._given.rnew && v.rnew > 50) return stop("Enter the new rate as a yearly rate in per cent, such as 9.25.");
    var pct = rateOf(B, e, n), int = Math.max(0, e * n - B);
    if (pct > 100) return stop("Enter the three running-loan figures again: they work out to more than 100% a year, so one of them may be wrong.");
    var r = {
      verdict: "You are paying about <em>" + rt(pct) + "</em> a year",
      sub: "That is the rate at which " + n + (n === 1 ? " EMI" : " EMIs") + " of " + M(e) + " clear the " + M(B) + " you owe.",
      rows: [["You still owe", B], ["EMI now", e], ["EMIs left", n + " (" + L.span(n) + ")"], ["Interest still to pay at today’s rate", int]],
      hint: "Compare this with the yearly rate on your latest loan statement. A small gap can come from rounding or from the days since your last EMI. If the gap is large, ask your lender to explain it in writing.",
      work: [["All the EMIs left", M(e) + " × " + n, e * n], ["Interest still to pay", "All the EMIs left − what you owe", int],
        ["The rate", "We try rates until the EMI on " + M(B) + " over " + n + " months comes to " + M(e), rt(pct)]],
      notes: ["This answer uses only the running-loan section. Clear that section to go back to the EMI on a new loan.",
        "All three figures should be from the same day. If an EMI is overdue, or charges were added to your loan, the rate shown here will be off."],
      n: { rate: Math.round(pct * 100) / 100, left: n, leftInt: Math.round(int) },
      share: "My running loan works out to about " + rt(pct) + " a year."
    };
    if (!v._given.rnew) return r;
    var to = v.rnew;
    if (Math.abs(to - pct) < 0.02) {
      r.sub += " The new rate you typed is the same, so nothing changes.";
      return r;
    }
    var up = to > pct, long = L.nper(B, to, e), can = long <= 1200;
    var run = function (keep) { return L.schedule({ P: B, pct: pct, n: n, change: { at: 1, pct: to, keep: keep } }); };
    var b = run("ten"), eb = L.emi(B, to, n), a = can ? run("emi") : null, de = Math.abs(eb - e);
    r.verdict = "At " + rt(to) + ": pay <em>" + M(eb) + "</em> a month to finish on time";
    r.sub = "You are paying about " + rt(pct) + " a year now. ";
    r.rows.unshift(["Rate you pay now", "about " + rt(pct) + " a year"]);
    r.work.push(["Same end date", "EMI on " + M(B) + " at " + rt(to) + " over " + n + " months", eb]);
    r.n.emiB = Math.round(eb); r.n.intB = Math.round(b.interest);
    if (can) {
      var dm = a.months - n, di = Math.abs(a.interest - b.interest);
      r.sub += "Or keep paying " + M(e) + (dm ? " and finish " + L.span(Math.abs(dm)) + (dm > 0 ? " later." : " sooner.") : ", with the same number of EMIs.");
      r.cmp = [
        { label: "Interest if the EMI stays the same", value: a.interest, win: a.interest < b.interest - 0.5,
          rows: [["EMI", e], ["EMIs left", String(a.months)], ["Repaid in", L.span(a.months)]] },
        { label: "Interest if the end date stays the same", value: b.interest, win: b.interest < a.interest - 0.5,
          rows: [["EMI", eb], ["EMIs left", String(n)], ["Repaid in", L.span(n)]] }
      ];
      r.hint = up ? "Paying " + M(de) + " more a month keeps your end date and costs " + M(di) + " less interest than keeping the EMI." :
        "Keeping the EMI costs " + M(di) + " less interest. Taking the lower EMI leaves you " + M(de) + " more each month.";
      r.work.push(["Same EMI", "Months to clear " + M(B) + " at " + rt(to) + " paying " + M(e), a.months + " EMIs"],
        ["Interest, same EMI", "Added up month by month", a.interest]);
      r.n.monthsA = a.months; r.n.intA = Math.round(a.interest);
    } else {
      r.sub += "The same EMI would not clear the loan.";
      r.hint = "One month’s interest at " + rt(to) + " is " + M(B * to / 1200) + ". Your EMI of " + M(e) + " is too small to clear the loan in any sensible time, so the EMI has to go up, or you prepay part of the loan.";
      r.n.monthsA = 0;
    }
    r.work.push(["Interest, same end date", "Added up month by month", b.interest]);
    r.notes.push("You can also mix the two: a slightly higher EMI and a few more months. Your lender may not allow the loan to run past a certain age or number of years.");
    r.share = "My loan at " + rt(to) + ": " + M(eb) + " a month to finish on time.";
    return r;
  }
  // ---- END round-87 emi-calculator

  // ---- BEGIN round-96 emi-calculator (F20): the kind of loan picks the notes; one line if the rate was a flat rate
  var KIND = {
    home: function () { return "Interest on a loan for the home you live in cuts your tax in the old regime: see the " + link("home-loan-tax-calculator", "home loan tax calculator") +
      ". To weigh prepaying against investing, try the " + link("home-loan-prepayment-calculator", "home loan prepayment calculator") + "."; },
    car: function () { return "To start from the on-road price and down payment, use the " + link("vehicle-loan-emi-calculator", "vehicle loan EMI calculator") +
      ". For tax, see the " + link("car-loan-tax-calculator", "car loan tax calculator") + " or, for an electric vehicle, the " + link("ev-tax-benefit-calculator", "EV tax benefit calculator") + "."; },
    pers: function () { return "Fees make a loan cost more than its rate: see the " + link("personal-loan-true-cost-calculator", "personal loan true cost calculator") + "."; },
    edu: function () { return "If EMIs start only after the course, use the " + link("education-loan-emi-calculator", "education loan EMI calculator") +
      ". For the tax deduction on the interest in the old regime, see the " + link("education-loan-80e-calculator", "education loan (80E) calculator") + "."; }
  };
  // Flat rates are quoted on vehicle and personal loans; the page linked to takes up to 120 months.
  function flat(v, n) {
    if (v.loan === "home" || v.loan === "edu" || !(v.rate > 0) || n < 2 || n > 120) return null;
    var e = v.amt * (1 + (v.rate / 100) * (n / 12)) / n, real = rateOf(v.amt, e, n);
    return { emi: Math.round(e), real: Math.round(real * 100) / 100,
      html: '<p class="small">Told ' + rt(v.rate) + " is a <b>flat</b> rate? Then the EMI is " + T.money(e) + " and you really pay about " + rt(real) + ' a year. <a href="' + TB.base +
        "flat-vs-reducing-rate-calculator/?mode=flat&amp;amt=" + v.amt + "&amp;rate=" + v.rate + "&amp;ten=" + n + '&amp;unit=m">Compare flat and reducing</a></p>' };
  }
  // ---- END round-96 emi-calculator

  // ---- BEGIN round 116 J25: after the EMI, three choices that carry this loan (behind "#?", see static/site.js)
  function choices(v, P, n, s0) {
    var k = v.loan, R = Math.round, emi = R(s0.emi), yrs = +(n / 12).toFixed(4), int = 0, prin = 0, ten = { rate: v.rate, ten: n, unit: "m" };
    s0.rows.slice(0, 12).forEach(function (x) { int += x.interest; prin += x.principal; });
    var go = function (slug, text, q) {
      return '<a href="' + TB.base + slug + "/#?" + Object.keys(q).map(function (i) { return i + "=" + encodeURIComponent(q[i]); }).join("&amp;") + '">' + text + "</a>";
    };
    var debt = function (kind) { return go("debt-payoff-planner", "Pay it off early", { kind_1: kind, bal_1: P, rate_1: v.rate, emi_1: emi }); };
    var fits = go("household-budget-planner", "Can I afford it?", { b_emi: emi }), a;
    if (k === "car") a = [go("vehicle-loan-eligibility-calculator", "Can I afford it?", ten), go("vehicle-loan-prepayment-calculator", "Pay it off early", { out: P, left: n, rate: v.rate }),
      go("car-loan-tax-calculator", "Any tax benefit?", { rate: v.rate, ten: yrs })];
    else if (k === "pers") a = [fits, debt("pl"), go("personal-loan-true-cost-calculator", "No tax benefit: see its true cost", { kind: "loan", amt: P, quo: v.rate, emi: emi, mon: n })];
    else if (k === "edu") a = [fits, debt("edu"), go("education-loan-80e-calculator", "Tax benefit", { loan: P, rate: v.rate, years: yrs })];
    else a = [go("home-loan-eligibility-calculator", "Can I afford it?", ten), go("home-loan-prepayment-calculator", "Pay it off early", { out: P, rate: v.rate, left: yrs }),
      go("home-loan-tax-calculator", k === "home" ? "Tax benefit" : "Tax benefit on a home loan", { home: R(int), prin: R(prin) })];
    return '<p class="nx"><b>What next:</b> ' + a.join(" · ") + "</p>";
  }
  // ---- END round 116 J25

  TB.tool({
    calc: function (v) {
      if (v._given.rbal || v._given.remi || v._given.rleft || v._given.rnew) return running(v); // round-87
      if (!v.amt) return { empty: true, emptySub: "Enter the loan amount, the interest rate and the tenure." };
      if (v.amt < 1000) return { empty: true, emptySub: "Enter a loan amount of at least ₹1,000." };
      if (!v.ten) return { empty: true, emptySub: "Enter the tenure: how many years (or months) you have to repay." };
      var n = Math.round(v.unit === "m" ? v.ten : v.ten * 12);
      if (n < 1) return { empty: true, emptySub: "That tenure is under a month: enter at least 1 month." };
      if (n > 480) return { empty: true, emptySub: "Enter a tenure of 40 years (480 months) or less." };
      if (!v._given.rate) return { empty: true, emptySub: "Enter the interest rate, such as 8.5 (0 for an interest-free loan)." };
      if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 8.5." };

      var P = v.amt, s0 = L.schedule({ P: P, pct: v.rate, n: n });
      var ch = null, extra = null, from = v.nfrom >= 1 ? Math.round(v.nfrom) : 2, py = v.prey >= 1 ? Math.round(v.prey) : 1;
      if (v._given.nrate && v.nrate !== v.rate && v.nrate <= 50) ch = { at: (from - 1) * 12 + 1, pct: v.nrate, keep: v.keep === "ten" ? "ten" : "emi" };
      if (v.pre > 0 || v.pyr > 0) {
        extra = function (m) {
          var a = 0;
          if (v.pre > 0 && m === py * 12) a += v.pre;
          if (v.pyr > 0 && m > 0 && m % 12 === 0) a += v.pyr;
          return a;
        };
      }
      var changed = !!(ch || extra);
      var s = changed ? L.schedule({ P: P, pct: v.rate, n: n, change: ch, extra: extra, mode: v.pmode === "emi" ? "emi" : "ten" }) : s0;
      var lastFull = s.rows[Math.max(0, s.months - 2)].emi;
      var hasStart = !!L.ym0(v.start);

      // Year by year, by tax year when the first EMI's date is given.
      var ys = L.years(s.rows, v.start), anyExtra = s.extra > 0;
      var head = [hasStart ? "Tax year" : "Year", "Paid in EMIs", "Principal", "Interest"].concat(anyExtra ? ["Prepaid"] : [], ["Loan left"]);
      var rows = ys.map(function (g) {
        return [g.label, g.paid, g.principal, g.interest].concat(anyExtra ? [g.extra] : [], [g.close]);
      });
      var foot = ["Total", s.paid, P - s.extra, s.interest].concat(anyExtra ? [s.extra] : [], [""]);

      var i = v.rate / 1200, f = Math.pow(1 + i, n);
      var work = [
        ["Monthly rate", rt(v.rate) + " a year ÷ 12", +(v.rate / 12).toFixed(4) + "%"],
        ["Number of EMIs", v.unit === "m" ? n + " months" : +v.ten + " years × 12", String(n)]
      ];
      if (i) {
        work.push(["Growth factor", "(1 + the monthly rate), multiplied by itself once for each EMI", f.toFixed(4)],
          ["EMI", "Loan × monthly rate × factor ÷ (factor − 1)", s0.emi]);
      } else work.push(["EMI", "At 0% the EMI is the loan ÷ the number of EMIs", s0.emi]);
      work.push(["All the EMIs", T.money(s0.emi) + " × " + n, s0.paid], ["Interest", "All the EMIs − the loan", s0.interest]);

      var r = {
        verdict: "Your EMI: <em>" + T.money(s.emi) + "</em>",
        rows: [["Loan", P], ["Tenure", n + (n === 1 ? " EMI (" : " EMIs (") + L.span(n) + ")"], ["Interest in your first EMI", s.rows[0].interest],
          ["Total interest", s.interest], ["Total you repay", P + s.interest],
          hasStart ? ["Last EMI", L.monthOf(v.start, s.months)] : null],
        html: T.bars([["Borrowed", P, P / (P + s.interest)], ["Interest", s.interest, s.interest / (P + s.interest), "acc"]]),
        table: { head: head, rows: rows, foot: foot },
        work: work,
        notes: [
          "Your lender may round the EMI or charge interest by the day, so its figures can differ by a few rupees.",
          KIND[v.loan] ? KIND[v.loan]() : "Interest on a loan for the home you live in cuts your tax in the old regime: see the " + link("home-loan-tax-calculator", "home loan tax calculator") +
          ". Education loans: the " + link("education-loan-80e-calculator", "education loan (80E) calculator") + ". Electric vehicles: the " +
          link("ev-tax-benefit-calculator", "EV tax benefit calculator") + ". Cars: the " + link("car-loan-tax-calculator", "car loan tax calculator") +
          ". To weigh prepaying against investing, try the " + link("home-loan-prepayment-calculator", "home loan prepayment calculator") + "."
        ],
        n: { emi: Math.round(s.emi), interest: Math.round(s.interest), total: Math.round(P + s.interest), months: s.months,
          emi0: Math.round(s0.emi), interest0: Math.round(s0.interest), months0: s0.months, saved: Math.round(s0.interest - s.interest),
          emiEnd: Math.round(lastFull) },
        share: "My EMI on a " + lk(P) + " loan at " + rt(v.rate) + " over " + L.span(n) + ": " + T.money(s.emi) + "."
      };
      r.next = choices(v, P, n, s0);   // round 116 J25
      var fl = flat(v, n);   // round-96
      if (fl) { r.html = fl.html + r.html; r.n.flatEmi = fl.emi; r.n.flatReal = fl.real; }
      r.sub = i ? "You repay " + lk(P + s.interest) + " in all, and " + lk(s.interest) + " of it is interest." :
        "At 0% you repay exactly what you borrow, " + lk(P) + ", in " + n + (n === 1 ? " EMI." : " EMIs.");

      if (changed) {
        var d = s0.interest - s.interest, dm = s0.months - s.months, bits = [];
        if (ch && ch.at > s.months) bits.push("The loan is repaid before year " + from + ", so the new rate makes no difference.");
        else if (ch) {
          bits.push("At " + rt(ch.pct) + " from year " + from + ", " + (ch.keep === "ten" || s.stuck ?
            "your EMI becomes " + T.money(s.rows[ch.at - 1].emi) : "your EMI stays at " + T.money(s.rows[ch.at - 1].emi)) + ".");
          if (s.stuck) bits.push("Kept the same, the EMI wouldn’t even cover the interest at the new rate, so the bank would have to raise it; we’ve raised it to keep the tenure.");
        }
        if (extra) bits.push("You prepay " + lk(s.extra) + " in all" + (v.pmode === "emi" && s.extra ? ", and each prepayment lowers the EMI (to " + T.money(lastFull) + " by the end)" : "") + ".");
        bits.push(d >= 0 ? "Together that saves <b>" + T.money(d) + "</b> of interest" : "Together that adds <b>" + T.money(-d) + "</b> of interest");
        bits[bits.length - 1] += dm > 0 ? " and ends the loan " + L.span(dm) + " sooner." : dm < 0 ? " and the loan runs " + L.span(-dm) + " longer." : ", with the loan ending on time.";
        r.hint = bits.join(" ");
        r.cmp = [
          { label: "Interest as planned", value: s0.interest, rows: [["EMI", s0.emi], ["EMIs", String(s0.months)], ["Repaid in", L.span(s0.months)]] },
          { label: "Interest with your changes", value: s.interest, win: s.interest < s0.interest - 0.5,
            rows: [["EMI at the start", s.emi], ["EMIs", String(s.months)], ["Repaid in", L.span(s.months)]] }
        ];
        r.sub = Math.abs(d) < 0.5 ? "With your changes the interest stays at " + lk(s0.interest) + ", the same as planned." : d >= 0 ? "With your changes you pay " + lk(s.interest) + " of interest, " + lk(d) + " less than the " + lk(s0.interest) + " as planned." :
          "With your changes you pay " + lk(s.interest) + " of interest, " + lk(-d) + " more than the " + lk(s0.interest) + " as planned.";
        work.push(["With your changes", r.hint.replace(/<[^>]+>/g, ""), ""], ["Interest with your changes", "Added up month by month", s.interest]);
      }

      var csvHead = ["EMI number"].concat(hasStart ? ["Month"] : [], ["Rate %", "Opening balance", "EMI", "Interest", "Principal", "Prepayment", "Closing balance"]);
      var c2 = function (x) { return Math.round(x * 100) / 100; };
      r.csv = [csvHead].concat(s.rows.map(function (x) {
        return [x.m].concat(hasStart ? [L.monthOf(v.start, x.m)] : [], [x.pct, c2(x.open), c2(x.emi), c2(x.interest), c2(x.principal), c2(x.extra), c2(x.close)]);
      }));
      return r;
    }
  });
})();
