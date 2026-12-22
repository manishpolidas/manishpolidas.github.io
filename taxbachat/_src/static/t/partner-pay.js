/* Partner salary and interest a firm can deduct: section 35(e) of the Income-tax Act, 2025 (old section 40(b)).
   The limits (first slab of book profit, the floor, 90% and 60%, 12% interest) and the firm's rate come from
   tools/partner_pay.py (RULE, FIRM) through TB.T.data(). */
(function () {
  var T = TB.T, D = T.data(), R = D.rule, F = D.firm;

  // The firm's tax: flat rate, surcharge above the limit with marginal relief, then cess.
  function firmTax(x) {
    if (!(x > 0)) return 0;
    var base = x * F.rate / 100, tot = base;
    if (x > F.surFrom) tot = Math.min(base * (1 + F.sur / 100), F.surFrom * F.rate / 100 + (x - F.surFrom));
    return Math.round(tot * (1 + F.cess / 100));
  }

  // The most the firm can deduct for all working partners' pay, on this book profit (section 35(e)(iii)).
  function payLimit(book) {
    if (book <= R.slab) return Math.max(R.floor, book * R.pct1 / 100);
    return Math.max(R.floor, R.slab * R.pct1 / 100) + (book - R.slab) * R.pct2 / 100;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      if (!g.bp && !v.wpay && !v.npay && !v.cap) return { empty: true, emptySub: "Enter the firm’s net profit before partners’ pay." };
      var bp = Math.round(v.bp || 0), wpay = Math.max(0, Math.round(v.wpay || 0)), npay = Math.max(0, Math.round(v.npay || 0));
      var cap = Math.max(0, v.cap || 0), rate = Math.max(0, +v.rate || 0), deed = v.deed !== false;

      var intPaid = Math.round(cap * rate / 100);
      var intOk = deed ? Math.round(cap * Math.min(rate, R.intMax) / 100) : 0, intNo = intPaid - intOk;
      var book = bp + intNo;                     // net profit worked out under the business rules, partners' pay added back
      var lim = Math.round(payLimit(book));
      var payOk = deed ? Math.min(wpay, lim) : 0, payNo = wpay - payOk;
      var taxable = book - payOk;                // pay to non-working partners is in book profit and stays there
      var asBooked = bp - wpay - npay;           // what the books show if every rupee were deducted
      var tax = firmTax(taxable), extra = tax - firmTax(asBooked);
      var added = intNo + payNo + npay;

      var work = [
        ["Interest paid", T.money(cap) + " × " + rate + "%", intPaid],
        ["Interest allowed", deed ? "Up to " + R.intMax + "% simple a year" : "Not authorised by the deed: nothing allowed", intOk],
        ["Interest added back", "Paid less allowed", intNo],
        ["Book profit", "Net profit before partners’ pay " + T.money(bp) + " plus interest added back", book],
        ["Limit on working partners’ pay", book <= R.slab
          ? "Higher of " + T.money(R.floor) + " or " + R.pct1 + "% of " + T.money(book)
          : "Higher of " + T.money(R.floor) + " or " + R.pct1 + "% of " + T.money(R.slab) + ", plus " + R.pct2 + "% of " + T.money(book - R.slab), lim],
        ["Working partners’ pay allowed", deed ? "Lower of the pay " + T.money(wpay) + " and the limit" : "Not authorised by the deed: nothing allowed", payOk],
        npay ? ["Pay to other partners", "Never allowed: not working partners", 0] : null,
        ["Firm’s taxable profit", "Book profit less pay allowed", taxable],
        ["Firm’s tax", "At " + F.rate + "% with " + F.cess + "% cess" + (taxable > F.surFrom ? ", " + F.sur + "% surcharge and marginal relief" : ""), tax]
      ].filter(Boolean);

      var verdict = added > 0
        ? "The firm can’t deduct <em>" + T.money(added) + "</em> of what it paid partners"
        : (wpay || intPaid ? "The firm can deduct <em>all</em> it paid partners" : "Taxable profit <em>" + T.money(Math.max(0, taxable)) + "</em>");
      var notes = ["Section 35(e) of the Income-tax Act, 2025 (old section 40(b)). Information, not advice; not the Income Tax Department."];
      if (!deed) notes.unshift("Without the deed’s authority, none of the pay or interest is deductible (section 35(e)(ii)).");
      if (rate > R.intMax && deed) notes.unshift("Interest above " + R.intMax + "% a year is added back to the firm’s profit; partners are taxed only on the " + R.intMax + "%.");
      if (taxable < 0) notes.unshift("The firm has a loss of " + T.money(-taxable) + " after the allowed pay: no tax this year.");

      return {
        verdict: verdict,
        sub: "Taxable profit " + T.money(Math.max(0, taxable)) + (taxable < 0 ? " (a loss of " + T.money(-taxable) + ")" : "") + ", tax " + T.money(tax),
        cmp: [
          { label: "Allowed", value: T.money(payOk + intOk), win: true, rows: [["Working partners’ pay", payOk], ["Interest", intOk]] },
          { label: "Added back", value: T.money(added), rows: [["Working partners’ pay", payNo], ["Other partners’ pay", npay], ["Interest", intNo]] }
        ],
        rows: [["Book profit", book], ["Limit on working partners’ pay", lim], ["Firm’s taxable profit", taxable], ["Firm’s tax", tax],
               ["Extra tax from what is added back", extra]],
        work: work,
        notes: notes,
        n: { intPaid: intPaid, intOk: intOk, intNo: intNo, book: book, lim: lim, payOk: payOk, payNo: payNo, npay: npay,
             added: added, taxable: taxable, tax: tax, extra: extra },
        csv: [["Item", "Amount"]].concat(work.map(function (w) { return [w[0], w[2]]; }))
      };
    }
  });
})();
