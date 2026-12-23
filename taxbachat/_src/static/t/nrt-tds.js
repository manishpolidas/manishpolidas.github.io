/* TDS when you buy property from a non-resident (section 393(2) of the Income-tax Act, 2025, old section 195): the
   capital gains rate on the whole price, with surcharge by the amount paid and 4% cess, what a lower deduction
   certificate (Form 128, section 395) would cut it to, and the buyer's deadlines. */
(function () {
  var TB = window.TB, T = TB.T, N = TB.nrt;
  var NEW_RULES = N.ymd(2026, 10, 1);
  // The long-term rate (section 112, other assets) and cess, from tax.js.
  var LT = TB.tax.SPECIAL.filter(function (s) { return s.key === "ltcg112"; })[0].rate, CESS = 1 + TB.tax.L.cess;

  // Surcharge on the amount paid, for an individual seller: 10% above 50 lakh, 15% above 1 crore, 25% above 2 crore,
  // 37% above 5 crore (25% if the seller is in the new regime). Long-term gains: never above 15%.
  function surcharge(amount, lt, regime) {
    var s = amount > 5e7 ? (regime === "old" ? 0.37 : 0.25) : amount > 2e7 ? 0.25 : amount > 1e7 ? 0.15 :
      amount > 5e6 ? 0.1 : 0;
    return lt ? Math.min(s, 0.15) : s;
  }

  // Quarter statement due dates: 31 July, 31 October, 31 January, 31 May.
  function statementDue(d) {
    var m = d.getUTCMonth() + 1, y = d.getUTCFullYear();
    if (m >= 4 && m <= 6) return N.ymd(y, 7, 31);
    if (m >= 7 && m <= 9) return N.ymd(y, 10, 31);
    if (m >= 10) return N.ymd(y + 1, 1, 31);
    return N.ymd(y, 5, 31);
  }

  function calc(v) {
    var price = N.amt(v.price);
    if (!price) return { empty: true, emptySub: "Enter the sale price: what you pay the seller in all." };
    var lt = v.term !== "st", regime = v.sreg === "old" ? "old" : "new", co = v.buyer === "co";
    var cost = N.amt(v.cost), exp = N.amt(v.exp), ex = N.amt(v.ex), sdv = N.amt(v.sdv), oinc = N.amt(v.oinc);
    var base = lt ? LT : 0.3;
    var sur = surcharge(price, lt, regime);
    var rate = base * (1 + sur) * CESS;
    var tds = Math.round(price * rate);
    var net = price - tds;

    // The seller's own tax on the gain, if the cost is known.
    var cons = sdv > price * 1.1 ? sdv : price;
    var gain = cost ? Math.max(0, cons - cost - exp - ex) : 0;
    var cert = null;
    if (cost) {
      var o = { regime: regime, resident: false, other: oinc, age: 0 };
      var before = TB.tax.compute(o);
      var after = TB.tax.compute(lt ? Object.assign({}, o, { ltcg112: gain }) : Object.assign({}, o, { other: oinc + gain }));
      var taxG = Math.max(0, after.total - before.total);
      var certTds = Math.min(tds, taxG);
      cert = { tax: taxG, tds: certTds, saved: tds - certTds, rate: certTds / price, ti: after.ti };
    }

    var due = null, d = N.date(v.pd);
    if (d) {
      var simple = !co && d.getTime() >= NEW_RULES.getTime();
      if (simple) {
        var dep = N.days(N.monthEnd(d), 30);
        due = { simple: true, deposit: dep, cert: N.days(dep, 15) };
      } else {
        var m = d.getUTCMonth() + 1, y = d.getUTCFullYear();
        var dep2 = m === 3 ? N.ymd(y, 4, 30) : m === 12 ? N.ymd(y + 1, 1, 7) : N.ymd(y, m + 1, 7);
        var st = statementDue(d);
        due = { simple: false, deposit: dep2, stmt: st, cert: N.days(st, 15) };
      }
    }

    var pct = N.rate(rate);
    var work = [
      ["What you pay the seller", "The whole price: you can’t safely work out the seller’s gain", price],
      ["Rate", lt ? "Long-term gain, owned over 24 months: " + N.rate(LT) : "Short-term gain, 24 months or less: 30%", N.rate(base)],
      ["Surcharge", sur ? "On the " + T.money(price) + " you pay" + (lt && sur >= 0.15 ? " (capped at 15% for long-term gains)" : "") :
        "None up to ₹50 lakh", N.rate(sur)],
      ["Cess", "Health and education cess on tax and surcharge", N.rate(TB.tax.L.cess)],
      ["All-in rate", N.rate(base) + " × (1 + " + N.rate(sur) + ") × " + CESS, pct],
      ["TDS to deduct", T.money(price) + " × " + pct, tds],
      ["You pay the seller", "Price less TDS", net]
    ];
    if (cert) {
      work.push(["Seller’s gain", "Price" + (cons !== price ? " (stamp duty value, as it’s over 110% of the price)" : "") +
        " less cost, selling costs and the gain reinvested", gain]);
      work.push(["Seller’s tax on that gain", (lt ? N.rate(LT) : "Slab rates") + ", with surcharge by the seller’s total income, and cess", cert.tax]);
      work.push(["TDS with a certificate", "The lower of that tax and the TDS above, our estimate", cert.tds]);
    }

    var notes = [];
    if (v.nopan) notes.push("<b>The seller has no PAN.</b> A higher rate, at least 20% before surcharge and cess, applies unless " +
      "they give you their name, e-mail, contact number, address abroad, tax residency certificate and tax identification " +
      "number abroad (Rule 217). Ask for these in writing.");
    if (sdv && sdv > price * 1.1) notes.push("The stamp duty value is more than 110% of the price, so the seller’s gain is worked " +
      "out on " + T.money(sdv) + ". TDS is still on what you pay.");
    if (cost && cost >= cons - exp - ex) notes.push("The seller shows no gain, so a certificate could ask for no deduction at all.");
    notes.push("Assumes the seller is an individual who is non-resident for the year. If they are resident, 1% TDS on the " +
      "price or the stamp duty value, whichever is higher, applies instead, when either is ₹50 lakh or more.");
    if (lt) notes.push("Long-term means owned for more than 24 months before the sale.");

    var dates = "";
    if (due) {
      dates = due.simple ?
        "<b>Your dates:</b> deposit " + T.money(tds) + " with Form 141 (Schedule E) by <b>" + N.words(due.deposit) +
        "</b> and give the seller Form 132 by <b>" + N.words(due.cert) + "</b>." :
        "<b>Your dates:</b> deposit " + T.money(tds) + " by <b>" + N.words(due.deposit) + "</b>, file Form 144 by <b>" +
        N.words(due.stmt) + "</b> and give the seller Form 131 by <b>" + N.words(due.cert) + "</b>.";
    }

    var hint = cert && cert.saved > 0 ?
      "<b>A lower deduction certificate would leave about " + T.money(cert.saved) + " more with the seller</b> at the sale: " +
      "TDS of about " + T.money(cert.tds) + " instead of " + T.money(tds) + "." :
      cert ? "<b>A certificate wouldn’t lower this.</b> The seller’s tax on the gain is at least the TDS." : "";

    return {
      verdict: "TDS to deduct: <em>" + T.money(tds) + "</em>",
      sub: pct + " of " + T.money(price) + ": " + N.rate(base) + (lt ? " long-term" : " short-term") + " rate" +
        (sur ? ", " + N.rate(sur) + " surcharge" : "") + " and 4% cess. You pay the seller " + T.money(net) + ".",
      cmp: cert ? [
        { label: "Without a certificate", value: tds, rows: [["Rate", pct], ["On", price]] },
        { label: "With a certificate (estimate)", value: cert.tds, win: cert.saved > 0,
          rows: [["Rate on the price", N.rate(cert.rate)], ["Seller keeps", cert.saved]] }
      ] : null,
      rows: [["Rate with surcharge and cess", pct], ["TDS to deduct", tds], ["Paid to the seller", net],
        cert ? ["Seller’s gain", gain] : null, cert ? ["TDS with a certificate (estimate)", cert.tds] : null,
        cert ? ["More the seller keeps", cert.saved] : null],
      hint: hint,
      html: dates ? '<p class="nrt-sub" style="font-weight:400">' + dates + "</p>" : "",
      work: work,
      notes: notes,
      n: { tds: tds, rate: Math.round(rate * 1e6) / 1e6, net: net, sur: sur, gain: cert ? gain : 0,
        taxOnGain: cert ? cert.tax : 0, certTds: cert ? cert.tds : 0, saved: cert ? cert.saved : 0,
        deposit: due ? N.iso(due.deposit) : "", cert: due ? N.iso(due.cert) : "", stmt: due && due.stmt ? N.iso(due.stmt) : "",
        simple: due ? (due.simple ? 1 : 0) : -1 },
      share: "TDS on buying property from an NRI for " + T.money(price) + ": " + T.money(tds) + " (" + pct + ").",
      csv: [["Item", "Amount"], ["Sale price", price], ["Rate", pct], ["TDS to deduct", tds], ["Paid to the seller", net]]
        .concat(cert ? [["Seller’s gain", gain], ["TDS with a certificate (estimate)", cert.tds], ["Seller keeps", cert.saved]] : [])
    };
  }

  N.add("nri-property-tds-calculator", { calc: calc });
})();
