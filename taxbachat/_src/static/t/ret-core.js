/* Returns and refunds: the sums for the four calculators in the "filing" group (refund estimator, late filing fee,
   updated return, revised return checker). Each page loads this file and then a one-line script that hands its own
   function to TB.tool. Everything here is a pure function of the form values, so the tests call it directly.

   Rules used (checked on 2026-12-09):
   - Late fee: section 428(a) of the Income-tax Act, 2025 (234F of the 1961 Act): Rs 1,000 if total income is up to
     Rs 5 lakh, Rs 5,000 otherwise. Only a person "required to furnish a return of income under section 263" pays it
     (section 428(a) as substituted by the Finance Act, 2026, section 96), so with total income not above the basic
     exemption (TB.tax.slabsFor, new regime) and no other reason to file ticked (v.must), the fee is nil. Revised
     returns after nine months from the end of the tax year: section 428(b), same amounts for anyone (234I of the 1961 Act for tax year 2025-26).
   - Interest on unpaid tax: 1% a month or part of a month from the day after the due date (234A, now 423).
   - Months: ONE counter for every page, TB.itax.months (itax-lib.js, which these pages load first). A month or part
     of a month is counted from the start date: 31 August to 30 September is one month, 1 October starts the second.
   - Amounts: interest under sections 423 and 424 (234A, 234B), here and in an updated return (section 267), is worked
     on the amount rounded down to a multiple of Rs 100, rule 269(c) of the Income-tax Rules, 2026 (rule 119A of the
     1962 Rules): R.down100, which is TB.itax.down100.
   - Interest on a refund: 0.5% a month or part of a month (244A, now 437), from 1 April after the tax year if the
     return is on time, from the date of filing if late. None if the refund is under 10% of the tax.
   - Updated return: section 263(6); extra tax of 25%, 50%, 60% or 70% of tax plus interest, section 267(5), plus
     10% more if filed in reply to a section 280 notice (Finance Act, 2026). Up to 48 months from the end of the
     financial year after the tax year. */
(function () {
  var T = TB.T, R = (TB.ret = {});
  var DAY = 86400000;
  var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

  // ---------- dates (all UTC midnight, as milliseconds)
  R.pd = function (s) {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) : null;
  };
  R.today = function () { return Date.parse(TB.todayIST() + "T00:00:00Z"); };
  R.words = function (ms) { var d = new Date(ms); return d.getUTCDate() + " " + MONTHS[d.getUTCMonth()] + " " + d.getUTCFullYear(); };
  // Months, counting a part of a month as a whole one, from the first day (counted) to the last day (counted). The
  // one counter is TB.itax.months (itax-lib.js); this only turns the milliseconds into dates for it.
  R.iso = function (ms) { return new Date(ms).toISOString().slice(0, 10); };
  R.months = function (start, end) { return end < start ? 0 : TB.itax.months(R.iso(start), R.iso(end)); };
  // The amount interest is worked on: rounded down to a multiple of Rs 100 (rule 269(c)), the same helper as TB.itax.
  R.down100 = function (n) { return TB.itax.down100(n); };
  var round = Math.round;
  var money = T.money;

  // ---------- 1. Refund estimator
  R.refund = function (v) {
    var yr = v.yr === "2026-27" ? "2026-27" : "2025-26", yEnd = yr === "2026-27" ? 2027 : 2026;
    var rg = v.regime === "old" ? "old" : "new";
    var tax = 0, comp = null, how;
    if (v._given.tax) { tax = v.tax; how = "You entered your tax"; }
    else if (v.sal || v.oth) {
      comp = TB.tax.compute({ regime: rg, year: yr, age: v.age, salary: v.sal, other: v.oth, dedOld: v.ded });
      tax = comp.total; how = "Worked out in the " + (rg === "new" ? "new" : "old") + " regime";
    }
    var tds = v.tds + v.tds2, pre = tds + v.tcs + v.adv, paid = pre + v.sat;
    if (!v._given.tax && !v.sal && !v.oth) {
      return { empty: true, emptySub: "Enter your tax for the year, or your income so the tax can be worked out, and then what has already been paid." };
    }
    var fd = R.pd(v.fdate), rd = R.pd(v.rdate);
    if (v.filed === "late" && fd && rd && rd < fd) return { empty: true, emptySub: "The refund date comes before the date you filed. Check the two dates." };
    var net = paid - tax, refund = Math.max(0, net), due = Math.max(0, -net);

    var start = null, startWhy = "";
    if (v.filed === "late") { start = fd; startWhy = "the date you filed"; }
    else { start = Date.UTC(yEnd, 3, 1); startWhy = "1 April " + yEnd; }
    var base = Math.min(refund, pre), thresholdMiss = tax > 0 && refund < tax * 0.1;
    var months = 0, interest = 0, perMonth = round(base * 0.005);
    if (refund > 0 && start && rd) {
      if (rd < start) return { empty: true, emptySub: "The refund date is before interest starts (" + R.words(start) + "). Check the dates." };
      months = R.months(start, rd);
      if (!thresholdMiss) interest = round(base * 0.005 * months);
    }

    var r = { n: { tax: tax, paid: paid, pre: pre, refund: refund, due: due, interest: interest, months: months, perMonth: perMonth, base: base } };
    if (refund > 0) {
      r.verdict = "Your refund: <em>" + money(refund) + "</em>";
      r.sub = "You have paid " + money(paid) + " against tax of " + money(tax) + ". " +
        (thresholdMiss ? "The refund is under 10% of your tax, so no interest is added." :
          interest ? "Interest at 0.5% a month for " + months + " month" + (months > 1 ? "s" : "") + " adds " + money(interest) + "." :
            perMonth ? "Interest adds about " + money(perMonth) + " for every month it takes, counted from " + startWhy + "." : "");
    } else if (due > 0) {
      r.verdict = "You owe <em>" + money(due) + "</em> more";
      r.sub = "Tax of " + money(tax) + " is more than the " + money(paid) + " already paid. Pay the rest before you file.";
    } else {
      r.verdict = "No refund and no tax to pay";
      r.sub = "What you have paid, " + money(paid) + ", matches your tax of " + money(tax) + ".";
    }
    r.rows = [["Tax for the year, with cess", tax], tds ? ["TDS (Form 16 / 130, Form 26AS)", tds] : null, v.tcs ? ["TCS", v.tcs] : null,
      v.adv ? ["Advance tax", v.adv] : null, v.sat ? ["Self-assessment tax", v.sat] : null, ["Total already paid", paid],
      refund > 0 ? ["Refund before interest", refund] : null, due > 0 ? ["Tax still to pay", due] : null,
      interest ? ["Interest on the refund", interest] : null, interest ? ["Refund with interest", refund + interest] : null];
    if (refund > 0 && !rd && !thresholdMiss) r.hint = "<b>Add the dates to see the interest.</b> Interest is 0.5% for every month or part of a month, so each month adds about " + money(perMonth) + ".";
    if (refund > 0 && v.filed === "late" && !fd) r.hint = "<b>Add the date you filed.</b> For a late return, interest is counted only from that date.";
    if (due > 0) r.hint = "<b>Pay before you file.</b> Pay the balance through e-Pay Tax as self-assessment tax and put the challan in your return. If ₹10,000 or more is due after TDS, interest under sections 234B and 234C may apply: try the " + TB.ret.link("interest-234-calculator", "interest 234 calculator") + ".";
    r.work = [["Tax for the year", how + (comp ? ": taxable income " + money(comp.ti) : ""), tax],
      ["Add up what is already paid", "TDS, TCS, advance tax and self-assessment tax", paid],
      [refund > 0 ? "Paid more than the tax: refund" : due > 0 ? "Paid less than the tax: balance due" : "Paid exactly the tax", "Paid " + money(paid) + " less tax " + money(tax), refund > 0 ? refund : due]];
    if (refund > 0) {
      r.work.push(["Interest starts", "A return filed " + (v.filed === "late" ? "late counts from the day you filed it" : "by the due date counts from 1 April after the tax year, here " + R.words(start || Date.UTC(yEnd, 3, 1))), ""]);
      if (thresholdMiss) r.work.push(["No interest", "The refund is under 10% of the tax (" + money(round(tax * 0.1)) + ")", 0]);
      else if (interest) {
        r.work.push(["Refund that earns interest", "Only TDS, TCS and advance tax are counted here", base]);
        r.work.push(["Interest", "0.5% × " + months + " months × " + money(base), interest]);
      }
      // The last step is the headline figure: the refund, with any interest on top of it.
      r.work.push(["Your refund", "Paid less tax" + (interest ? "; the " + money(interest) + " of interest comes on top" : ""), refund]);
    }
    r.notes = ["Interest on a refund is taxable in the year you receive it. Check your refund status on the " + TB.ret.out("https://www.incometax.gov.in/iec/foportal/", "e-filing portal") + " under e-File, Income Tax Returns, View Filed Returns; never share your password or OTP with anyone who calls about a refund."];
    r.share = refund > 0 ? "My estimated income tax refund for " + yr + ": " + money(refund) + "." : "My income tax for " + yr + ": " + (due > 0 ? money(due) + " to pay." : "nothing to pay or get back.");
    r.csv = [["Item", "Amount"], ["Tax for the year", tax], ["TDS", tds], ["TCS", v.tcs], ["Advance tax", v.adv], ["Self-assessment tax", v.sat], ["Refund", refund], ["Tax due", due], ["Interest", interest]];
    return r;
  };
  R.link = function (slug, text) { return '<a href="/taxbachat/' + slug + '/">' + text + "</a>"; };
  R.out = function (href, text) { return '<a href="' + href + '" rel="noopener">' + text + "</a>"; };

  // The year a page starts on, by India's date (round 97, G19 and G26). open: the first year whose belated window
  // (31 December after the tax year) is still open; else the latest year whose window has shut, the first an updated
  // return can be for. The select is marked data-dated, so a shared link always names its year (tools.js link()). A link
  // made before that left out the year the page is built with, so a link with figures and no year keeps that one.
  R.startYear = function (years, open, today) {
    var shut = function (y) { return (+y.slice(0, 4) + 1) + "-12-31" < today; }, ys = years.slice().sort();
    if (open) return ys.filter(function (y) { return !shut(y); })[0] || ys[ys.length - 1];
    return ys.filter(shut).pop() || ys[0];
  };
  R.startOn = function (open) {
    var s = document.getElementById("yr");
    if (!s || s.tagName !== "SELECT") return;
    s.setAttribute("data-dated", "");
    if (/[?&](inc|unpaid|fdate|kind|extra|base|when|taxk|rate)=/.test(location.search) && !/[?&]yr=/.test(location.search)) return;
    var y = R.startYear([].map.call(s.options, function (o) { return o.value; }), open, TB.todayIST());
    [].forEach.call(s.options, function (o) { if (o.value === y) o.setAttribute("selected", ""); else o.removeAttribute("selected"); });
    s.value = y;
  };

  // ---------- 2. Late filing fee
  // Due dates for a tax year, by kind of filer. 2025-26 is under the 1961 Act, 2026-27 under the 2025 Act.
  R.dates = function (yr, kind) {
    var Y = yr === "2026-27" ? 2027 : 2026, due;
    if (kind === "biz") due = Date.UTC(Y, 7, 31);
    else if (kind === "aud") due = Y === 2026 ? Date.UTC(2026, 10, 21) : Date.UTC(Y, 9, 31);
    else due = Date.UTC(Y, 6, 31);
    return { due: due, belated: Date.UTC(Y, 11, 31), revised: Date.UTC(Y + 1, 2, 31), nine: Date.UTC(Y, 11, 31), Y: Y };
  };
  // 1% a month or part, on the tax unpaid at the due date, less self-assessment tax from the day it was paid.
  R.interest423 = function (due, until, unpaid, paid, paidOn) {
    var start = due + DAY;
    if (until < start) return { months: 0, interest: 0 };
    var tot = R.months(start, until), m1 = tot, rem = unpaid;
    if (unpaid <= 0) return { months: tot, interest: 0 };
    if (paid > 0 && paidOn != null && paidOn <= until) {
      if (paidOn < start) { rem = Math.max(0, unpaid - paid); m1 = 0; }
      else { m1 = Math.min(tot, R.months(start, paidOn)); rem = Math.max(0, unpaid - paid); }
    }
    return { months: tot, interest: round(R.down100(unpaid) * 0.01 * m1 + R.down100(rem) * 0.01 * (tot - m1)) };
  };
  // No fee for a person who was not required to file (section 428(a): "required to furnish a return of income under
  // section 263"): total income not above the basic exemption of the new regime and no other reason to file ticked.
  // The other reasons (a loss to carry forward, a foreign asset, the money triggers) are on the must-I-file checker.
  R.noFee = function (yr, inc, must) {
    var ex = TB.tax.slabsFor("new", 30, true, yr)[0].to, none = !must && (inc || 0) <= ex;
    return { none: none, ex: ex, why: "total income of " + money(inc || 0) + " is not above the basic exemption of " + money(ex) +
      " and you ticked no other reason to file, so you were not required to file (section 428(a))" };
  };
  R.late = function (v) {
    var yr = v.yr === "2026-27" ? "2026-27" : "2025-26", kind = v.kind === "biz" || v.kind === "aud" ? v.kind : "sal";
    var D = R.dates(yr, kind), fd = R.pd(v.fdate) || R.today();
    if (!v._given.inc) return { empty: true, emptySub: "Enter your total income for " + yr + ". It decides whether the fee is ₹1,000 or ₹5,000." };
    var nf = R.noFee(yr, v.inc, v.must), fee = nf.none ? 0 : v.inc > 5e5 ? 5000 : 1000, paidOn = R.pd(v.payon);
    var kindName = kind === "sal" ? "salary, pension, interest or gains" : kind === "biz" ? "business income without audit" : "business income with audit";
    var feeTxt = nf.none ? "₹0, because " + nf.why : v.inc > 5e5 ? "₹5,000, because your income is above ₹5 lakh" : "₹1,000, because your income is ₹5 lakh or less";
    var r = { n: { due: D.due, belated: D.belated, noFee: nf.none ? 1 : 0, exemption: nf.ex } };

    if (fd <= D.due) {
      r.verdict = "You are on time: <em>no late fee and no interest</em>";
      r.sub = "The due date for " + kindName + " in " + yr + " is " + R.words(D.due) + ". Filing by then also keeps the old regime open, keeps your loss carry-forward and starts refund interest on 1 April.";
      r.n.fee = 0; r.n.interest = 0; r.n.total = 0; r.n.months = 0; r.n.status = "ontime";
      r.rows = [["Due date", R.words(D.due)], ["Late fee", 0], ["Interest on unpaid tax", 0]];
      return r;
    }
    var closed = fd > D.belated, until = closed ? D.belated : fd;
    var iA = R.interest423(D.due, until, v.unpaid, v.pay, paidOn);
    var iL = R.interest423(D.due, D.belated, v.unpaid, v.pay, paidOn);
    var total = fee + iA.interest, lastTotal = fee + iL.interest;
    Object.assign(r.n, { fee: fee, interest: iA.interest, months: iA.months, total: total, lastTotal: lastTotal, lastInterest: iL.interest, status: closed ? "closed" : "belated" });

    if (closed) {
      r.verdict = "A belated return is <em>no longer possible</em> for " + yr;
      r.sub = "The last date was " + R.words(D.belated) + ". After it, the way to file is an updated return, with 25% or more of the tax and interest on top: use the " + R.link("updated-return-calculator", "updated return calculator") + ".";
      r.rows = [["Due date", R.words(D.due)], ["Last date for a belated return", R.words(D.belated)],
        ["Late fee if you had filed on that last date", fee], ["Interest to that date", iL.interest], ["Total on that last date", lastTotal]];
      r.hint = "<b>Check first.</b> If you already filed a return for " + yr + " and want to correct it, a revised return may still be open: use the " + R.link("revised-return-checker", "revised return checker") + ".";
      r.work = [["Return is after " + R.words(D.belated), "A belated return must be filed by the last date", ""]];
      return r;
    }
    r.verdict = nf.none && !total ? "Filing on " + R.words(fd) + ": <em>no late fee</em> if you were not required to file" :
      "Filing on " + R.words(fd) + " costs <em>" + money(total) + "</em> in late fee and interest";
    if (nf.none) r.hint = "<b>No fee only if nothing else made filing compulsory.</b> A loss you want to carry forward, an asset or account abroad, "
      + "deposits, electricity bills, foreign travel or TDS above the reported limits make the return compulsory even below the exemption, and "
      + "then the fee is ₹1,000. Tick “I had to file anyway” if one applies, and check with the " + R.link("must-i-file-itr-checker", "must I file checker")
      + ". The exemption test is on income before deductions such as 80C and 80D.";
    var intTxt = money(iA.interest) + " interest for " + iA.months + " month" + (iA.months > 1 ? "s" : "") + " on unpaid tax.";
    r.sub = (nf.none ? "No late fee: your " + nf.why + "." + (iA.interest ? " Interest: " + intTxt : "") :
      "Late fee " + money(fee) + (iA.interest ? " plus " + intTxt : ". No interest, because no tax is unpaid.")) +
      " You can file a belated return until " + R.words(D.belated) + ".";
    r.cmp = [{ label: "Filed by " + R.words(D.due), value: 0, rows: [["Late fee", 0], ["Interest", 0]], win: true },
      { label: "Filing on " + R.words(fd), value: total, rows: [["Late fee", fee], ["Interest", iA.interest]] },
      { label: "On the last date, " + R.words(D.belated), value: lastTotal, rows: [["Late fee", fee], ["Interest", iL.interest]] }];
    r.rows = [["Due date", R.words(D.due)], ["Last date for a belated return", R.words(D.belated)], ["Months late", iA.months + ""],
      ["Late fee", fee], ["Interest at 1% a month", iA.interest], ["Total cost of filing late", total]];
    var lost = [];
    lost.push("<b>Refund interest</b> counts only from the day you file, not from 1 April.");
    if (v.loss > 0) lost.push("<b>Your loss of " + money(v.loss) + " cannot be carried forward</b> if it is a business or capital loss. A loss on house property still can.");
    if (kind === "sal") lost.push(v.oldr ? "<b>The old regime is gone.</b> You wanted to claim deductions, but without business income the old regime has to be chosen in a return filed on time. This return will be taxed in the new regime: compare them with the " + R.link("old-vs-new", "old vs new calculator") + "." :
      "<b>The old regime is gone</b> if you wanted it: without business income it has to be chosen in a return filed on time.");
    else lost.push("<b>The old regime</b> for business income is chosen in a return filed by the due date (Form 10-IEA under the old rules), so a late return is taxed in the new regime.");
    r.notes = lost;
    r.work = [["Due date", yr + " for " + kindName, R.words(D.due)],
      ["Late fee", "Total income " + money(v.inc) + ": " + feeTxt, fee],
      ["Months late", "From the day after " + R.words(D.due) + " to " + R.words(fd) + ", a part of a month counts as a month", iA.months + " months"],
      ["Tax unpaid at the due date", v.pay ? "After TDS and advance tax, less " + money(v.pay) + " paid on " + (paidOn ? R.words(paidOn) : "an unknown date, so not counted") : "After TDS and advance tax", v.unpaid],
      ["Interest", "1% × " + iA.months + " months on the unpaid tax", iA.interest], ["Total", "Late fee plus interest", total]];
    if (fd - D.due > 0 && D.belated - fd < 30 * DAY) r.hint = "<b>The last date is close.</b> After " + R.words(D.belated) + " a belated return is not possible." + (r.hint ? " " + r.hint : "");
    r.share = "Filing my " + yr + " return on " + R.words(fd) + " costs " + money(total) + " in late fee and interest.";
    r.csv = [["Item", "Amount"], ["Late fee", fee], ["Interest", iA.interest], ["Total", total]];
    return r;
  };

  // ---------- 3. Updated return (ITR-U)
  R.TIERS = [0.25, 0.5, 0.6, 0.7];
  R.updated = function (v) {
    var yr = /^20\d\d-\d\d$/.test(v.yr) ? v.yr : "2021-22", y0 = +yr.slice(0, 4), Y = y0 + 1;
    var fd = R.pd(v.when) || R.today();
    var belated = Date.UTC(Y, 11, 31), ends = [1, 2, 3, 4].map(function (k) { return Date.UTC(Y + k + 1, 2, 31); });
    var hasRate = v._given.rate && v.rate > 0;
    if (!v._given.extra && !v._given.taxk) return { empty: true, emptySub: "Enter the income you left out of the return, or the extra tax on it." };
    var tax, how;
    if (v._given.taxk) { tax = v.taxk; how = "The extra tax you entered"; }
    else if (hasRate) { tax = round(v.extra * v.rate / 100 * 1.04); how = v.rate + "% on the income left out, plus 4% cess"; }
    else if (y0 >= 2023) {
      var rg = v.regime === "old" ? "old" : "new", o = { regime: rg, year: yr, age: v.age, std: 0 };
      var a = TB.tax.compute(Object.assign({ other: v.base + v.extra }, o)).total, b = TB.tax.compute(Object.assign({ other: v.base }, o)).total;
      tax = a - b; how = "Tax on " + money(v.base + v.extra) + " less tax on " + money(v.base) + " in the " + (rg === "new" ? "new" : "old") + " regime";
    } else return { empty: true, emptySub: "For " + yr + " the calculator cannot work out the tax itself. Enter the tax rate on the income you left out, or the extra tax if you know it." };

    var r = { n: { tax: tax } };
    if (fd <= belated) {
      r.verdict = "Not yet: for " + yr + " you can <em>still file a belated or revised return</em>, with no extra tax";
      r.sub = "An updated return starts after the belated return window ends on " + R.words(belated) + ". Before then, file a belated return if you haven’t filed, or a revised one if you have.";
      r.hint = "A belated return costs a late fee and 1% a month on unpaid tax: see the " + R.link("late-filing-fee-calculator", "late filing fee calculator") + ". To correct a return you filed, see the " + R.link("revised-return-checker", "revised return checker") + ".";
      r.n.pct = 0; r.n.tier = 0;
      return r;
    }
    var tier = 0;
    ends.forEach(function (e, i) { if (!tier && fd <= e) tier = i + 1; });
    if (!tier) {
      r.verdict = "The updated return window for " + yr + " <em>has closed</em>";
      r.sub = "It ran until " + R.words(ends[3]) + ", 48 months after the end of the financial year that follows the tax year. After that, the department can still reassess; speak to a chartered accountant.";
      r.n.pct = 0; r.n.tier = 0;
      return r;
    }
    var pct = R.TIERS[tier - 1] + (v.notice ? 0.1 : 0);
    // Section 267(1)(a): no earlier return, interest and fee for the late return too. Section 267(3)(a): earlier return filed, only advance-tax interest.
    var filed = v.filed !== "no", fee = filed || !(tax > 0) ? 0 : v._given.extra && v.extra > 0 && v.base + v.extra <= 5e5 ? 1000 : 5000;
    var m234a = filed ? 0 : R.months(Date.UTC(Y, 7, 1), fd), m234b = v.nob ? 0 : R.months(Date.UTC(Y, 3, 1), fd);
    // Interest on the extra tax rounded down to ₹100 (rule 269(c)), as on the interest and late-fee calculators.
    var on = R.down100(tax), i234a = round(on * 0.01 * m234a), i234b = round(on * 0.01 * m234b);
    var interest = i234a + i234b, extra = round(pct * (tax + interest)), total = tax + interest + extra + fee;
    var pen50 = round(tax * 0.5), pen200 = round(tax * 2);
    var foundA = tax + interest + pen50 + fee, foundB = tax + interest + pen200 + fee;
    var next = tier < 4 ? ends[tier - 1] : null;
    Object.assign(r.n, { pct: pct, tier: tier, fee: fee, interest: interest, extra: extra, total: total, m234a: m234a, m234b: m234b, pen50: pen50, pen200: pen200, foundA: foundA, foundB: foundB });
    r.verdict = "An updated return for " + yr + " costs about <em>" + money(total) + "</em>";
    r.sub = "That is the tax " + money(tax) + ", interest " + money(interest) + " and extra tax of " + T.pct(pct) + " (" + money(extra) + "), filed on " + R.words(fd) + "." +
      (next ? " Wait past " + R.words(next) + " and the extra tax rises to " + T.pct(R.TIERS[tier] + (v.notice ? 0.1 : 0)) + "." : " This is the last band; the window closes on " + R.words(ends[3]) + ".") +
      (fee ? " The total also has the late fee of " + money(fee) + "." : "");
    r.cmp = [{ label: "Updated return, filed on " + R.words(fd), value: total, win: true, rows: [["Tax", tax], ["Interest", interest], ["Extra tax, " + T.pct(pct), extra]] },
      { label: "If the department finds it: under-reporting, 50%", value: foundA, rows: [["Tax", tax], ["Interest, at least", interest], ["Penalty, 50% of tax", pen50]] },
      { label: "If the department finds it: misreporting, 200%", value: foundB, rows: [["Tax", tax], ["Interest, at least", interest], ["Penalty, 200% of tax", pen200]] }];
    r.rows = [["Extra tax on the income left out", tax], [filed ? "Interest, section 234B (estimate)" : "Interest, sections 234A and 234B (estimate)", interest], ["Extra tax of " + T.pct(pct) + " on tax plus interest", extra], ["Total to pay before you file", total]];
    if (fee) {
      r.rows.splice(3, 0, ["Late filing fee", fee]);
      r.cmp.forEach(function (c) { c.rows.push(["Late filing fee", fee]); });
    }
    r.work = [["Extra tax", how, tax],
      ["Interest, 234A", filed ? "None: you filed a return for the year" : "1% × " + m234a + " months from 1 August " + Y + " (day after the original due date) to " + R.words(fd) + " on " + money(on) + " (the tax rounded down to ₹100)", i234a],
      ["Interest, 234B", v.nob ? "Left out: you said advance tax or TDS covered most of the tax" : "1% × " + m234b + " months from 1 April " + Y + " to " + R.words(fd) + " on " + money(on), i234b],
      ["Tax plus interest", "", tax + interest],
      ["Extra tax at " + T.pct(pct), "Filed in the " + ["first", "second", "third", "fourth"][tier - 1] + " year after the financial year that follows the tax year" + (v.notice ? ", plus 10% because it replies to a section 280 notice" : ""), extra],
      ["Total payable with the return", "", total]];
    if (fee) r.work.splice(5, 0, ["Late filing fee", "", fee]);
    if (y0 >= 2025 && fd <= Date.UTC(Y + 1, 2, 31)) r.hint = "<b>If you filed a return for " + yr + ", revise it instead.</b> A revised return is open until " + R.words(Date.UTC(Y + 1, 2, 31)) +
      " with no extra tax. The 25% band starts “after the expiry of the time available” for belated and revised returns (section 267(5)(a); 140B(3) of the 1961 Act), so for a filed return the updated return may not open before then: check the portal. See the " + R.link("revised-return-checker", "revised return checker") + ".";
    r.notes = [filed ? "You said you filed a return for the year, so interest for filing late (234A, now section 423) is left out: section 267(3) lists only the interest on advance tax. If the portal adds it, pay what the portal shows." : "You said you never filed for the year, so interest for filing late (234A) and the late fee (234F, now section 428) are added: ₹1,000 if total income is ₹5 lakh or less, otherwise ₹5,000. There is no fee if your income was below the basic exemption.",
      "Interest is an estimate, on the extra tax rounded down to ₹100 (rule 269(c) of the Income-tax Rules, 2026). The portal works out sections 234A, 234B and 234C itself when you prepare the return, and the challan must match it. Section 234C is not counted here.",
      "The penalty boxes assume the same tax and interest. If the department finds the income later, interest keeps running until it is paid, so those totals would be higher."];
    r.share = "An updated return for " + yr + " would cost about " + money(total) + ", against " + money(foundA) + " or more if the department finds the income.";
    r.csv = [["Item", "Amount"], ["Extra tax", tax], ["Interest", interest], ["Extra tax at " + T.pct(pct), extra]].concat(fee ? [["Late filing fee", fee]] : [], [["Total", total]]);
    return r;
  };

  // ---------- 4. Revised return checker
  R.checker = function (v) {
    var yr = /^20\d\d-\d\d$/.test(v.yr) ? v.yr : "2025-26", y0 = +yr.slice(0, 4), Y = y0 + 1, now = R.pd(v.when) || R.today();
    var belated = Date.UTC(Y, 11, 31), nine = belated;
    // Revised returns: twelve months from the end of the tax year from 2025-26 on (Finance Act, 2026), else the belated date.
    var revised = y0 >= 2025 ? Date.UTC(Y + 1, 2, 31) : belated;
    var updEnd = Date.UTC(Y + 5, 2, 31);
    var st = v.status || "filed", fix = v.fix || "less", sit = v.sit || "none";
    var yrName = yr === "2020-21" ? "2020-21 or earlier" : yr;
    var reviseOpen = now <= revised, belatedOpen = now <= belated;
    var afterNine = now > nine;
    var updOpen = now > belated && now <= updEnd;
    var updNoteEarly = now <= belated;
    // Section 267(5)(a) (140B(3) of the 1961 Act) starts the 25% band "after the expiry of the time available under
    // section 263(4) or (5)". From 2025-26 the revised window (263(5)) ends three months after the belated one, so for a
    // return that was filed the updated return may open only after the revised window: not settled, VERIFY.md row 51.
    var updAfterRev = y0 >= 2025 && st !== "none" && now > belated && now <= revised;
    var updRevTxt = "if you filed a return, it may open only after the revised window closes on " + R.words(revised) + ": check the portal";
    var routes = [], steps = [], head, sub, key;
    var feeTxt = afterNine ? "₹1,000 if income is ₹5 lakh or less, otherwise ₹5,000" : "None until " + R.words(nine) + "; ₹1,000 or ₹5,000 after";
    function state(open, when) { return open ? "<b class=\"ok\">Open</b> until " + when : "<span class=\"bad\">Closed</span> since " + when; }

    // A row per route.
    var rows = [
      { id: "revise", cells: ["Revised return", "Any mistake or omission in a return you filed: income, deductions, TDS credits, details",
        "A year with no return; a year after the deadline", reviseOpen ? state(true, R.words(revised)) : state(false, R.words(revised)), feeTxt] },
      { id: "belated", cells: ["Belated return", "A year with no return filed", "Anything once the date has passed",
        belatedOpen ? state(true, R.words(belated)) : state(false, R.words(belated)), "₹1,000 or ₹5,000 fee, interest 1% a month"] },
      { id: "update", cells: ["Updated return (ITR-U)", "Income left out; any error that raises your tax", "A lower tax, a bigger refund or a loss; a year under assessment, search or survey",
        updOpen ? (updAfterRev ? "<b class=\"ok\">Open</b> for a year with no return (" + updRevTxt + ") until " + R.words(updEnd) : state(true, R.words(updEnd))) :
          (updNoteEarly ? "Not yet: starts after " + R.words(belated) + (y0 >= 2025 && st !== "none" ? " (" + updRevTxt + ")" : "") : state(false, R.words(updEnd))), "25% to 70% extra tax on tax plus interest"] },
      { id: "rectify", cells: ["Rectification of an intimation (section 154, now 287)", "A mistake in the department’s processing: a TDS credit missed, a deduction you claimed left out",
        "New claims you didn’t make in the return; income you left out", "On the e-filing portal after you get the intimation; limits are in the Act (check)", "Free"] },
      { id: "reply", cells: ["Reply to a notice or intimation", "Differences the department points out", "A different return: it is a reply, not a new return (except an updated return when a section 280 notice allows it)",
        "The date in the notice: 30 days for an adjustment proposal, 15 days for a defective return", "Free; tax and interest if you agree"] }
    ];

    var inProc = sit === "scrutiny" || sit === "reassess";
    if (sit === "defect") {
      key = "reply"; head = "Reply to the defective return notice <em>within 15 days</em>";
      sub = "A notice that your return is defective asks you to fix the defect on the portal within 15 days (you can ask for more time). If you miss it, the return can be treated as never filed" + (belatedOpen ? ", and a belated return is still open until " + R.words(belated) + "." : ", and the belated window for " + yrName + " has passed.");
      steps = [["Open the notice", "On the e-filing portal, under Pending Actions, e-Proceedings or Worklist"], ["Correct what it names", "Upload the corrected return from the same page; don’t file a fresh one"], ["Verify it", "E-verify within 30 days of filing"]];
    } else if (sit === "reassess") {
      key = "reply"; head = "Reply to the notice; an updated return may be allowed <em>within the time it gives</em>";
      sub = "For a section 280 notice (section 148 in the 1961 Act), the Finance Act, 2026 lets you file an updated return within the period the notice specifies, with 10% more additional tax. It does not end the reassessment. Take a chartered accountant’s advice.";
      steps = [["Read the notice and its date", "Note the date by which the return or reply is due"], ["Choose the route", "A reply with a return in answer to the notice, or an updated return with the extra 10% (the Finance Act, 2026)"], ["Pay and file", "Pay tax, interest and extra tax first, then file and verify"]];
    } else if (sit === "scrutiny") {
      key = "reply"; head = "Reply to the notice: <em>no new return</em> while the department is examining it";
      sub = "Once a return is under assessment, an updated return is not allowed, and a revised return is possible only before the assessment is complete. Answer the notice by its date with proof.";
      steps = [["Read what is asked", "Notices under sections 143(2) and 142(1) name the date and the points"], ["Reply on the portal", "Upload documents under e-Proceedings; ask for time in writing if you need it"], ["Keep the acknowledgement", "Take advice if tax is likely to rise"]];
    } else if (sit === "intim") {
      if (fix === "more") {
        key = reviseOpen ? "revise" : "update";
        head = reviseOpen ? "Revise the return: the intimation is based on a return that can still be corrected" : "File an updated return for the income left out";
        sub = reviseOpen ? "Revising costs no extra tax, only the fee after " + R.words(nine) + ". An updated return is for when the revised window has closed." : "The revised return window for " + yrName + " has closed. An updated return costs extra tax: see the calculator.";
      } else {
        key = "rectify"; head = "Ask for rectification: the intimation differs from your return";
        sub = "If the department made the mistake (for example it ignored a TDS credit or a deduction you claimed correctly), ask for rectification of the intimation, section 154 and now 287. If your return was wrong, " + (reviseOpen ? "revise it before " + R.words(revised) + " instead." : "the revised window for " + yrName + " has closed.");
      }
      steps = key === "rectify" ? [["Compare the intimation with your return", "Look at the figures the department changed and its reasons"], ["Choose Disagree or request rectification", "On the portal under Pending Actions, e-Proceedings (Disagree) or Services, Rectification"], ["Attach proof", "Form 16 / 130, Form 26AS or AIS, challans, certificates"]] : null;
    } else if (st === "none") {
      key = belatedOpen ? "belated" : "update";
      head = belatedOpen ? "File a belated return <em>by " + R.words(belated) + "</em>" : "File an updated return: <em>no belated return is possible</em>";
      sub = belatedOpen ? "A belated return costs a late fee and 1% a month on unpaid tax, and loses the old regime and loss carry-forward. After " + R.words(belated) + " only an updated return is left." :
        "The belated window for " + yrName + " closed on " + R.words(belated) + ". An updated return is the way to file, with extra tax of 25% to 70% (and it must show tax payable: it cannot be a return of loss or a refund claim).";
    } else if (fix === "less") {
      if (reviseOpen) {
        key = "revise"; head = "File a revised return <em>by " + R.words(revised) + "</em>";
        sub = "A revised return can claim a missed deduction, correct a figure or add a TDS credit. It replaces the original" + (afterNine ? ", and since " + R.words(nine) + " it carries a ₹1,000 or ₹5,000 fee." : ". After " + R.words(nine) + " it carries a ₹1,000 or ₹5,000 fee.");
      } else {
        key = "none"; head = "<em>No return route is open</em> to lower your tax for " + yrName;
        sub = "The revised window has closed, and an updated return can’t reduce tax or raise a refund. If a department order is wrong, ask for rectification (section 154, now 287), or ask a chartered accountant about a revision application to the Commissioner (section 264 of the 1961 Act, which has its own time limit).";
      }
    } else if (fix === "more") {
      if (reviseOpen) {
        key = "revise"; head = "File a revised return <em>by " + R.words(revised) + "</em>: it adds the income at no extra tax";
        sub = "Revising is cheaper than an updated return: you pay the tax and interest" + (afterNine ? " and the ₹1,000 or ₹5,000 fee" : ", with a fee only after " + R.words(nine)) + ".";
      } else {
        key = "update"; head = updOpen ? "File an updated return <em>by " + R.words(updEnd) + "</em>" : "The updated return window is <em>closed or not open yet</em>";
        sub = updOpen ? "The revised window has closed. An updated return lets you declare the income with 25% to 70% extra tax on the tax and interest." : "Check the dates in the table below.";
      }
    } else {
      key = reviseOpen ? "revise" : "none";
      head = reviseOpen ? "A revised return can fix it <em>until " + R.words(revised) + "</em>" : "<em>Check the portal</em>: a revised return is closed for " + yrName;
      sub = reviseOpen ? "Details that don’t change tax, such as a wrong schedule, bank account or personal detail, can be corrected by revising. A bank account for the refund is added in your profile, not through the return." : "Some details (bank account, address, contact) can be changed in your profile on the portal without any return.";
    }
    if (!steps || !steps.length) {
      if (key === "revise") steps = [["Find the mistake", "Compare your return with the AIS and Form 26AS"], ["Choose Revised return", "On the portal: e-File, Income Tax Returns, File Income Tax Return; give the acknowledgement number and date of the original"], ["Pay any extra tax and fee", "Through e-Pay Tax first, with the challan details in the return"], ["Verify within 30 days", "E-verify; the revised return replaces the original"]];
      else if (key === "update") steps = [["Work out the extra tax", "Use the updated return calculator for tax, interest and the 25% to 70%"], ["Pay first", "Pay tax, interest and extra tax through e-Pay Tax"], ["File the ITR-U", "Choose Updated return, give the reason, the challan and the income"], ["Verify within 30 days", "E-verify, or it does not count"]];
      else if (key === "belated") steps = [["Pay fee, tax and interest", "Through e-Pay Tax"], ["File the return", "Choose the return under the belated section"], ["Verify within 30 days", "E-verify"]];
      else steps = [["Don’t file anything new yet", "Read the department’s letter or the portal order"], ["Ask a chartered accountant", "If tax or interest is at stake"]];
    }
    var order = { revise: 0, belated: 1, update: 2, rectify: 3, reply: 4 };
    rows.sort(function (a, b) { return (a.id === key ? -1 : 0) - (b.id === key ? -1 : 0) || order[a.id] - order[b.id]; });
    var table = { head: ["Route", "What it can fix", "What it can’t", "Last date for " + yrName, "Cost"],
      rows: rows.map(function (x) { return { cls: x.id === key ? "hi" : "", cells: x.cells }; }) };
    var r = { verdict: head, sub: sub, table: table, work: steps.map(function (s) { return [s[0], s[1], ""]; }),
      n: { route: key, reviseOpen: reviseOpen ? 1 : 0, belatedOpen: belatedOpen ? 1 : 0, updOpen: updOpen ? 1 : 0, revised: revised, belated: belated, updEnd: updEnd, afterNine: afterNine ? 1 : 0 } };
    r.notes = ["Dates for tax year 2025-26 follow the Finance Act, 2026 (revised returns until 31 March 2027); tax year 2026-27 returns follow the Income-tax Act, 2025, section 263 (revised returns within twelve months of the year end). Not for a return where an assessment is under way: speak to a chartered accountant.",
      "Before any of this, check that the return was e-verified: an unverified return is treated as not filed."];
    if (y0 >= 2025 && st !== "none" && now <= revised) r.notes.push("An updated return’s first band (25%) starts “after the expiry of the time available” for a belated or revised return (section 267(5)(a) of the Act; section 140B(3) of the 1961 Act for 2025-26). For a return you filed, the revised window now runs to " + R.words(revised) + ", so whether an updated return can be filed before then is not settled here. Until then, revise: it costs no extra tax.");
    if (y0 === 2026) r.hint = "Tax year 2026-27 ends on 31 March 2027, so a return for it cannot be filed until 1 April 2027. These are the dates that will apply.";
    r.share = "Which fix for my " + yrName + " return? " + T.strip(head);
    return r;
  };
})();
