/* FD and RD calculator: maturity, interest in each tax year (split at 31 March), bank TDS, tax at the slab and the return
   after tax. The sums shared with the deposit return calculator (FD factor, RD value and yield, TDS rule, tax on the
   interest) are in static/t/dep-common.js (TB.dep); see tools/fd_rd.py for the Act sections checked. */
(function () {
  var T = TB.T, M = T.money, P = TB.dep;
  var NPY = { q: 4, m: 12, h: 2, y: 1, s: 0 };
  var CNAME = { q: "quarterly", m: "monthly", h: "half-yearly", y: "yearly", s: "simple interest" };
  var MN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var DAY = 864e5;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };

  // Dates are UTC midnights. Adding months keeps the day, or the month's last day if it is shorter (31 Jan + 1 month = 28 Feb).
  function addMonths(d, m) {
    var y = d.getUTCFullYear(), mo = d.getUTCMonth() + m, last = new Date(Date.UTC(y, mo + 1, 0)).getUTCDate();
    return new Date(Date.UTC(y, mo, Math.min(d.getUTCDate(), last)));
  }
  function fmt(d) { return d.getUTCDate() + " " + MN[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function tyOf(d) { var y = d.getUTCFullYear() - (d.getUTCMonth() < 3 ? 1 : 0); return y + "-" + String((y + 1) % 100).padStart(2, "0"); }
  // Elapsed time from start to date D, in years: whole months ÷ 12 plus the days left ÷ 365, capped by the tenure's own
  // months and days so that the maturity date gives exactly the tenure (months, then days, as the tenure was entered).
  function elapsed(start, M0, D) {
    var mEnd = addMonths(start, M0);
    if (D >= mEnd) return M0 / 12 + (D - mEnd) / DAY / 365;
    var w = 0;
    while (w < M0 && addMonths(start, w + 1) <= D) w++;
    return w / 12 + (D - addMonths(start, w)) / DAY / 365;
  }

  TB.tool({
    render: function (r, v) {   // round-107 H23: the income box is folded, so say what the tax assumes when it is blank
      var p = document.getElementById("fr-tip"), on = !r.empty && !v._given.inc;
      if (!p) return;
      p.hidden = !on;
      p.textContent = on ? "The tax shown counts no other income, so it may be too low for you. Add your income under “Your tax and the bank’s TDS”." : "";
    },
    calc: function (v) {
      var rd = v.mode === "rd", amt = v.amt || 0, r = (v.rate || 0) / 100, cmp = NPY[v.cmp] != null ? v.cmp : "q", n = NPY[cmp];
      var months = Math.round((v.yrs || 0) * 12 + (v.mon || 0)), days = rd ? 0 : Math.round(v.days || 0);
      if (amt <= 0) return { empty: true, emptySub: rd ? "Enter the monthly instalment." : "Enter the amount you deposit." };
      if (!(v._given && v._given.rate)) return { empty: true, emptySub: "Enter the interest rate your bank quotes." };
      if (r < 0 || r > 0.5) return { empty: true, emptySub: "Enter a rate between 0% and 50% a year." };
      if (months < 0 || days < 0) return { empty: true, emptySub: "Enter the tenure in years, months and days." };
      if (rd ? months < 1 : months * 30 + days < 7) return { empty: true, emptySub: rd ? "Enter an RD tenure of at least one month." : "Enter an FD tenure of at least 7 days." };
      if (months + days / 30 > 360) return { empty: true, emptySub: "Enter a tenure of 30 years or less." };
      if (amt > 1e11) return { empty: true, emptySub: "Enter an amount up to ₹10,000 crore." };

      var yr = TB.year(), start = /^\d{4}-\d\d-\d\d$/.test(v.start || "") ? new Date(v.start + "T00:00:00Z") : null;
      var startGiven = !!(start && !isNaN(start));
      if (!startGiven) start = new Date(Date.UTC(+yr.slice(0, 4), 3, 1));
      var mat = new Date(addMonths(start, months).getTime() + days * DAY), tm = months / 12 + days / 365;
      var payout = !rd && v.pay === "out";
      var senior = v.sen === "y" || v.sen === "y80", noPan = v.pan === "n", old = v.regime === "old";
      var age = v.sen === "y80" ? 80 : senior ? 65 : 30, inc = v.inc || 0;

      // Value of the deposit at elapsed time x years (RD: of the instalments made by then), and money put in by then.
      var val, putIn;
      if (rd) { val = function (x) { return P.rdAt(amt, r, n, months, x * 12); }; putIn = function (x) { return amt * Math.min(months, Math.ceil(x * 12 - 1e-9)); }; }
      else if (payout) { val = function (x) { return amt * (1 + r * x); }; putIn = function () { return amt; }; }
      else { val = function (x) { return amt * P.fdFactor(r, n, x); }; putIn = function () { return amt; }; }
      var invested = rd ? amt * months : amt, accrued = Math.round(val(tm)), interest = accrued - invested;
      var maturity = payout ? amt : accrued;

      // Tax years: from the start to each 1 April, then to maturity.
      var cuts = [start], y0 = start.getUTCFullYear() + (start.getUTCMonth() >= 3 ? 1 : 0);
      for (var y = y0; ; y++) { var b = new Date(Date.UTC(y, 3, 1)); if (b >= mat) break; cuts.push(b); }
      cuts.push(mat);
      var rule = P.tdsRule(senior, noPan), rows = [], csv = [["Tax year", "From", "To", "Interest", "TDS (this bank)", "Tax on the interest", "Total tax nil?"]];
      var totTds = 0, totTax = 0, prev = 0, nilYears = [], tdsYears = 0, otherSlab = false, sum = 0;
      for (var k = 0; k + 1 < cuts.length; k++) {
        // Interest built up to the end of this tax year (to maturity for the last), less what was counted before.
        var x2 = k + 2 === cuts.length ? tm : elapsed(start, months, cuts[k + 1]);
        var cum = k + 2 === cuts.length ? interest : Math.round(val(x2) - putIn(x2));
        var iy = cum - prev; prev = cum;
        var ty = tyOf(cuts[k]), tyCalc = TB.tax.YEARS.indexOf(ty) >= 0 ? ty : TB.tax.YEAR;
        if (tyCalc !== ty) otherSlab = true;
        var base = { regime: v.regime, age: age, year: tyCalc, other: inc, std: 0 };
        var tx = P.taxer(base, senior)(iy), tds = iy > rule.limit ? P.tdsOf(iy, rule.rate) : 0;
        var nil = iy > 0 && P.totalWith(base, senior, iy) === 0;
        if (nil) nilYears.push(ty);
        if (tds) tdsYears++;
        totTds += tds; totTax += tx; sum += iy;
        var to = new Date(cuts[k + 1].getTime() - (k + 2 === cuts.length ? 0 : DAY));
        rows.push({ cls: tds ? "hi" : "", cells: [ty + (tyCalc !== ty ? " *" : ""), fmt(cuts[k]) + " to " + fmt(to), iy, tds ? tds : "None", tx, nil ? "Yes" : "No"] });
        csv.push([ty, fmt(cuts[k]), fmt(to), iy, tds, tx, nil ? "Yes" : "No"]);
      }

      var post = accrued - totTax, postInt = interest - totTax, ypre, ypost;
      if (rd) { ypre = P.rdYield(amt, months, accrued); ypost = P.rdYield(amt, months, post); }
      else if (payout) { ypre = r; ypost = postInt / amt / tm; }
      else { ypre = Math.pow(accrued / amt, 1 / tm) - 1; ypost = Math.pow(post / amt, 1 / tm) - 1; }
      var perPay = payout ? Math.round(amt * r / (n || 1 / tm)) : 0;
      var payWord = { q: "a quarter", m: "a month", h: "every six months", y: "a year", s: "at maturity" }[cmp];

      var verdict = payout ? "Interest paid out: <em>" + M(interest) + "</em> over the tenure"
        : (rd ? "Your RD grows to <em>" : "Your FD grows to <em>") + M(maturity) + "</em> by " + fmt(mat);
      var sub = (payout ? M(perPay) + " " + payWord + "; the " + M(amt) + " comes back on " + fmt(mat) + ". " : "Interest " + M(interest) + ". ") +
        "Tax on it about " + M(totTax) + "; return after tax about <b>" + T.pct(ypost, 2) + "</b> a year against " + T.pct(ypre, 2) + " before tax.";

      var notes = [];
      if (!payout && rows.length > 1) notes.push("The interest is taxed each tax year as it builds up, not only at maturity, even though you get it only at the end. " +
        "That is the usual practice and the bank deducts TDS that way; the Act also allows a cash basis regularly followed (section 276(1)), so ask a tax professional before you leave it all for the last year.");
      notes.push((rd ? "RD: instalments at the start of each month, " : "FD: ") + (n ? "compounded " + CNAME[cmp] + (rd ? "" : ", any part period at simple interest") : "simple interest") +
        (cmp === "q" ? ", the common bank method." : ". Most banks compound quarterly; check yours.") + " Banks round differently, so the passbook may differ by a few rupees.");
      if (!startGiven) notes.push("No opening date given, so the deposit is taken to start on " + fmt(start) + ", the first day of tax year " + yr + ". Enter the date to split the interest into the right tax years.");
      if (rd && days) notes.push("An RD runs in whole months, so the days were left out.");
      if (otherSlab) notes.push("* The site has slabs up to tax year " + TB.tax.YEAR + "; later years use them too, and the slabs may change.");
      if (totTds > 0) notes.push("TDS: " + (noPan ? T.pct(rule.rate, 0) + " (no valid PAN)" : T.pct(rule.rate, 0)) + " of a tax year’s interest once it is above " + M(rule.limit) +
        " at one bank (section 393(1) of the Income-tax Act, 2025). The limit counts all your deposits at that bank, so the bank may deduct even when this deposit alone is under it.");
      else notes.push("No TDS on this deposit alone: a tax year’s interest stays at or under " + M(rule.limit) + ". With other deposits at the same bank, the total counts.");
      if (nilYears.length) notes.push("Your total tax works out to nil in " + nilYears.join(", ") + ": a Form 121 declaration (old 15G/15H) under section 393(6) can ask the bank not to deduct TDS." + (senior ? "" : " Under 60, the interest it covers must also be within the basic exemption limit, even if the rebate makes your tax nil.") + " Check you qualify in the " + a("form-15g-15h-checker", "Form 121 checker") + ".");
      else if (totTds > 0) notes.push("Your tax is not nil, so Form 121 (old 15G/15H) is not for you; TDS counts towards your tax and you pay any rest with advance tax or your return.");
      if (old && senior) notes.push("Old regime, 60 or over: up to " + M(TB.tax.L.ttb) + " a year of deposit interest is deducted (80TTB, now section 153), counting all your bank and post office interest.");
      if (!old && senior) notes.push("The new regime has no 80TTB deduction, so all the interest is taxed.");
      notes.push("Other deposits and savings interest: the " + a("deposit-interest-tax-calculator", "interest income and TDS planner") + ". Compare with a fund: the " + a("fd-vs-debt-fund-calculator", "FD or debt fund calculator") + ".");

      var out = [["Put in", invested], ["Maturity value", maturity], payout ? ["Each payout (" + payWord + ")", perPay] : null, ["Total interest", interest],
        ["TDS by the bank (this deposit)", totTds], ["Tax on the interest, with cess", totTax], ["After tax you get", post],
        ["Return before tax, a year", T.pct(ypre, 2)], ["Return after tax, a year", T.pct(ypost, 2)], ["Matures on", fmt(mat)]];
      return {
        verdict: verdict, sub: sub, rows: out,
        table: { head: ["Tax year", "Period", "Interest", "TDS (this bank)", "Tax on it", "Total tax nil?"], rows: rows, foot: ["Total", "", sum, totTds, totTax, ""], cls: "fr-t" },
        work: [["Deposit", (rd ? "RD of " + M(amt) + " a month for " + months + " months" : "FD of " + M(amt) + " for " + (months ? months + " months" : "") + (months && days ? " and " : "") + (days ? days + " days" : "")) + ", " + (payout ? "interest paid out" : (n ? "compounded " + CNAME[cmp] : "simple interest")), invested],
          ["Maturity", rd ? "sum of instalment × (1 + rate ÷ n)^(n × years left)" : payout ? "amount back; interest = amount × rate × years" : n ? "amount × (1 + rate ÷ n)^(whole periods) × (1 + rate × part period)" : "amount × (1 + rate × years)", payout ? amt : accrued],
          ["Interest", "Maturity less the money put in", interest],
          ["Split by tax year", "Value on 31 March less value at the start of the tax year (or the opening date)", sum],
          ["TDS", T.pct(rule.rate, 0) + " of a tax year’s interest above " + M(rule.limit), totTds],
          ["Tax on the interest", "Tax with the interest less tax without it, each tax year", totTax],
          ["After tax", (payout ? "Deposit plus interest" : "Maturity") + " less the tax", post],
          ["Return after tax", rd ? "yearly rate on the instalments" : payout ? "interest after tax ÷ amount ÷ years" : "(after tax ÷ amount)^(1 ÷ years) − 1", T.pct(ypost, 2)]],
        notes: notes,
        hint: "Information, not advice. The rate is the one you enter. Check each figure against the bank’s interest certificate and your AIS.",
        n: { maturity: maturity, accrued: accrued, interest: interest, invested: invested, tds: totTds, tax: totTax, post: post, ypre: ypre, ypost: ypost,
             years: rows.length, payout: perPay, y1: rows[0].cells[2], y2: rows.length > 1 ? rows[1].cells[2] : 0, nil: nilYears.length,
             tds1: rows[0].cells[3] === "None" ? 0 : rows[0].cells[3], tdsYears: tdsYears },
        text: (rd ? "RD" : "FD") + ": maturity " + M(maturity) + " on " + fmt(mat) + ", interest " + M(interest) + ", TDS " + M(totTds) + ", tax " + M(totTax) + ", return after tax " + T.pct(ypost, 2) + " a year.",
        csv: [[rd ? "Recurring deposit" : "Fixed deposit", payout ? "payout" : "cumulative"], ["Amount", amt], ["Rate %", v.rate], ["Compounding", CNAME[cmp]],
          ["Opened", fmt(start)], ["Matures", fmt(mat)], []].concat(csv).concat([[], ["Maturity", maturity], ["Interest", interest], ["TDS", totTds], ["Tax", totTax], ["After tax", post]])
      };
    }
  });
})();
