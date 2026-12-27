/* TDS on rent paid to an NRI landlord (tools/rent_nri_tds.py). Income-tax Act, 2025, section 393(2) Table Sl. No. 17
   (old 195): rates in force on every payment, no threshold. Rate, surcharge lines (on the year's rent), the section
   202 cap, the no-PAN floor (section 397(2)(b)(i)) and the 30% house property deduction come from TB.tax.NR_TDS; cess
   from TB.tax.L.cess. A lower deduction certificate (section 395) replaces the rate with the one on it. Deadlines:
   rules 218 (deposit), 219 (Form 144) and 215 (Form 131) of the Income-tax Rules, 2026. No figure is typed here. */
(function () {
  var T = TB.T, M = T.money, esc = TB.esc, SLUG = "rent-to-nri-landlord-tds-calculator", X = TB.tax.NR_TDS, CESS = TB.tax.L.cess;
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var PER = { m: 12, q: 4, y: 1 };
  function pd(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || "")); if (!m) return null;
    var t = Date.UTC(+m[1], +m[2] - 1, +m[3]), d = new Date(t);
    return d.getUTCMonth() === +m[2] - 1 ? d : null;
  }
  function words(d) { return d.getUTCDate() + " " + MON[d.getUTCMonth()] + " " + d.getUTCFullYear(); }
  function num(d) { return d ? +d.toISOString().slice(0, 10).replace(/-/g, "") : 0; }
  function pct(x) { return (Math.round(x * 10000) / 100) + "%"; }

  // Surcharge on the year's rent: Finance Act, 2026, First Schedule, Part II, surcharge Table Sl. No. 1 (old regime)
  // or Sl. No. 2 (section 202, new regime: no higher than the 25% line).
  function surcharge(year, reg) {
    var s = 0;
    X.sur.forEach(function (r) { if (year > r[0]) s = r[1]; });
    return reg === "old" ? s : Math.min(s, X.cap202);
  }

  function calc(v) {
    var rent = v.rent;
    if (!(rent > 0)) return { empty: true, emptySub: "Enter the rent for each payment to see the TDS." };
    var per = PER[v.freq] || 12, n = v.n > 0 ? Math.round(v.n) : per;
    if (n > per) return { verdict: "Check the number of payments", sub: "At most " + per + " payments in a tax year at this frequency." };
    var year = rent * n, reg = v.reg === "old" ? "old" : "new";
    var sur = surcharge(year, reg), full = X.other * (1 + sur) * (1 + CESS);
    var cert = !!v.cert && v.crate > 0, rate = full, why = "";
    if (cert) { rate = v.crate / 100; why = "the rate on the landlord’s certificate (section 395, old 197)"; }
    else if (v.nopan && X.noPan > full) { rate = X.noPan; why = "the no-PAN rate (section 397(2), old 206AA)"; }
    else why = "30% plus " + (sur ? pct(sur) + " surcharge and " : "") + "cess";
    if (v.cert && !(v.crate > 0)) return { verdict: "Enter the rate on the certificate", sub: "Or untick the certificate box to use the full rate." };
    if (rate > 1) return { verdict: "Check the certificate rate", sub: "A rate above 100% is not possible." };

    var tds = Math.round(rent * rate), net = rent - tds, ytds = tds * n, ynet = year - ytds;

    // The landlord's own tax on this rent: a rough estimate (section 22(1): 30% of the annual value, loan interest).
    var nav = Math.max(0, year - (v.mtax || 0)), hp = Math.max(0, Math.round(nav * (1 - X.hpStd)) - (v.hint || 0));
    var o = { regime: reg, resident: false, other: v.oinc || 0, age: 0 };
    var own = Math.max(0, TB.tax.compute(Object.assign({}, o, { other: (v.oinc || 0) + hp })).total - TB.tax.compute(o).total);
    var refund = Math.max(0, ytds - own);

    var r = {
      verdict: "Deduct <em>" + M(tds) + "</em> from each payment",
      sub: "That is " + pct(rate) + " of the rent: " + why + ". The landlord gets " + M(net) + ".",
      rows: [["Rent for each payment", rent], ["TDS on each payment", tds], ["Rent the landlord gets", net],
        ["Payments this tax year", String(n)], ["Rent for the year", year], ["TDS for the year", ytds], ["Rent in hand for the year", ynet]],
      n: { tds: tds, net: net, ytds: ytds, ynet: ynet, rate: Math.round(rate * 10000) / 100, sur: Math.round(sur * 100), own: own, refund: refund }
    };
    if (v.nopan && !cert) r.rows.push(["Without a PAN", "Same rate: the rate in force is above 20%"]);

    var h = "";
    if (!cert && refund > 0) h += "<p>The landlord’s own tax on this rent is roughly <b>" + M(own) + "</b> (" + (reg === "new" ? "new" : "old") +
      " regime, after the 30% deduction). The TDS is " + M(refund) + " more: a lower deduction certificate in Form 128 would keep that with the landlord now instead of as a refund later.</p>";
    else if (cert) h += "<p>Deduct at the certificate rate only for the payments and the period it covers, and only for you as the payer it names. Whether that rate already includes surcharge and cess depends on how the certificate is worded: check it.</p>";

    // Deadlines for one payment.
    var d = pd(v.pd);
    if (d) {
      var m = d.getUTCMonth() + 1, y = d.getUTCFullYear();
      var dep = m === 3 ? new Date(Date.UTC(y, 3, 30)) : new Date(Date.UTC(y, m, 7));
      var st = m >= 4 && m <= 6 ? new Date(Date.UTC(y, 6, 31)) : m >= 7 && m <= 9 ? new Date(Date.UTC(y, 9, 31)) : m >= 10 ? new Date(Date.UTC(y + 1, 0, 31)) : new Date(Date.UTC(y, 4, 31));
      var c131 = new Date(st.getTime() + 15 * 864e5);
      h += "<p><b>For the payment of " + esc(words(d)) + "</b></p><ul class=\"rn-d\"><li>Deposit the TDS with your TAN by <b>" + words(dep) + "</b> (rule 218).</li>" +
        "<li>Quarterly statement in Form 144 by <b>" + words(st) + "</b> (rule 219).</li>" +
        "<li>Give the landlord Form 131 by <b>" + words(c131) + "</b> (rule 215).</li></ul>";
      r.n.dep = num(dep); r.n.st = num(st); r.n.cert = num(c131);
    }
    if (v.acct === "abroad") {
      var F = (T.data() || {}).f145 || 0;
      h += "<p>Paying into an account abroad: the bank will ask for Form 145 (rule 220)" + (F ? (year > F ? ", Part C with a chartered accountant’s Form 146, or Part B if the landlord has an order from the Assessing Officer, because the year’s payments pass " + M(F) : ", Part A, because the year’s payments stay within " + M(F)) : "") + ".</p>";
    }
    r.html = h;
    r.work = [["Rate in force", "Finance Act, 2026, First Schedule, Part II: other income of a non-resident individual", pct(X.other)],
      ["Surcharge", sur ? "On the year’s rent of " + M(year) : "None: the year’s rent is within the first surcharge line", pct(sur)],
      ["Cess", "On the tax and surcharge", pct(CESS)],
      ["Rate used", cert ? "The certificate rate" : "30% with surcharge and cess", pct(rate)],
      ["TDS on each payment", "Rent × rate, rounded to the rupee", tds]];

    var nx = ["Get a TAN in Form 135 before you deduct, if you don’t have one; then deposit, file Form 144 and issue Form 131 each quarter."];
    if (!cert && refund > 0) nx.push("Tell the landlord about a lower deduction certificate; see the <a href=\"" + TB.base + "lower-tds-certificate-calculator/\">lower TDS certificate calculator</a>.");
    nx.push("Check other payments on the <a href=\"" + TB.base + "tds-rate-finder/\">TDS rate finder</a>.");
    r.next = "<div class=\"nx\"><p><b>Next steps</b></p><ul class=\"rn-n\">" + nx.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul></div>";
    r.notes = ["Information, not advice. Section 393(2) Table Sl. No. 17, sections 395 and 397 of the Income-tax Act, 2025; rates from the Finance Act, 2026.",
      "The landlord’s own tax is a rough estimate: it ignores losses, other deductions and any tax treaty."];
    r.share = "I checked the TDS on rent I pay to an NRI landlord.";
    r.csv = [["Item", "Amount"]].concat(r.rows);
    return r;
  }

  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
