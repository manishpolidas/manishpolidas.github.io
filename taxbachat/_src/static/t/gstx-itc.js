/* GST input tax credit calculator for one month: output tax, credit from GSTR-2B, blocked credit (section 17(5)),
   reversals under rules 42, 43 and the 180-day rule, then the set-off order (section 49, rule 88A) and cash to pay. */
(function () {
  var T = TB.T, G = TB.gstb, m = G.m2, r2 = G.r2;
  var CATS = { veh: "Motor vehicles (not for resale, transport or driving training)", food: "Food, drink, outdoor catering",
    club: "Club membership, health or fitness", cosm: "Beauty treatment, cosmetic or plastic surgery", cab: "Rent-a-cab, life or health insurance (where blocked)",
    works: "Works contract or construction of a building", pers: "Personal use or consumption", gift: "Free gifts, samples, lost or written-off goods",
    trav: "Employee holiday or home-travel benefits", dem: "Tax paid on a demand for fraud or wilful misstatement", oth: "Other blocked credit" };
  var H = ["i", "c", "s"], NAME = { i: "IGST", c: "CGST", s: "SGST" };
  var z = function () { return { i: 0, c: 0, s: 0 }; };
  var sum = function (o) { return o.i + o.c + o.s; };

  // Set-off: IGST credit first on IGST, then on CGST and SGST in the order given; CGST and SGST credit on their own
  // head, then what is left on IGST (CGST credit never pays SGST and the other way round).
  function setoff(A, L, order) {
    var cr = { i: A.i, c: A.c, s: A.s }, li = { i: L.i, c: L.c, s: L.s }, use = [], take = function (from, to) {
      var x = Math.min(cr[from], li[to]);
      if (x > 0) { cr[from] = r2(cr[from] - x); li[to] = r2(li[to] - x); use.push([from, to, x]); }
    };
    take("i", "i"); take("i", order[0]); take("i", order[1]); take("c", "c"); take("s", "s"); take("c", "i"); take("s", "i");
    return { cash: li, left: cr, use: use, total: sum(li) };
  }

  TB.tool({
    calc: function (v) {
      var g = function (k) { return Math.max(0, +v[k] || 0); };
      var out = z(), taxable = 0, outRows = [];
      T.list(v, "out").forEach(function (r) {
        var val = Math.max(0, +r.val || 0), rate = +r.rate || 0;
        if (!val) return;
        var tax = r2(val * rate / 100);
        taxable += val;
        if (r.typ === "inter") out.i = r2(out.i + tax); else { var oc = r2(tax / 2); out.c = r2(out.c + oc); out.s = r2(out.s + r2(tax - oc)); }
        outRows.push([G.pc(rate) + (r.typ === "inter" ? " to another state (IGST)" : " in your state (CGST and SGST)") + " on " + m(val), "", tax]);
      });
      var b2 = { i: g("i2b"), c: g("c2b"), s: g("s2b") }, op = { i: g("oi"), c: g("oc"), s: g("os") };
      var blk = z(), blkRows = [];
      T.list(v, "blk").forEach(function (r) {
        var a = Math.max(0, +r.amt || 0);
        if (!a) return;
        if (r.bt === "igst") blk.i += a; else { blk.c += a / 2; blk.s += a / 2; }
        blkRows.push([CATS[r.cat] || CATS.oth, "Section 17(5): no credit", -a]);
      });
      var E = g("exempt"), F = g("total");
      if (E > F) return { empty: true, emptySub: "Your exempt turnover can’t be more than your total turnover for the month." };
      var ratio = F ? E / F : 0;
      var ex = { i: g("xi"), c: g("xc"), s: g("xs") }, cm = { i: g("ci"), c: g("cc"), s: g("cs") };
      var r42 = { i: r2(cm.i * ratio), c: r2(cm.c * ratio), s: r2(cm.s * ratio) };
      var blkEff = { i: Math.min(b2.i, blk.i), c: Math.min(b2.c, blk.c), s: Math.min(b2.s, blk.s) }, blkOver = r2(sum(blk) - sum(blkEff));
      var net = { i: Math.max(0, b2.i - blk.i), c: Math.max(0, b2.c - blk.c), s: Math.max(0, b2.s - blk.s) }, nt = sum(net);
      var split = function (amt) {
        if (!amt) return z();
        if (nt) return { i: r2(amt * net.i / nt), c: r2(amt * net.c / nt), s: r2(amt * net.s / nt) };
        return { i: 0, c: r2(amt / 2), s: r2(amt / 2) };
      };
      var cap = g("cap"), r43 = split(r2(cap / 60 * ratio));
      var unpaid = g("unp"), dys = Math.round(g("udays")), u180 = split(unpaid), int180 = r2(unpaid * 0.18 * dys / 365);
      if (!sum(out) && !sum(b2) && !sum(op)) return { empty: true, emptySub: "Enter your sales for the month, or the credit shown in your GSTR-2B, to see the set-off." };
      var A = z(), revTot = 0;
      H.forEach(function (h) {
        var rev = ex[h] + r42[h] + r43[h] + u180[h];
        A[h] = r2(Math.max(0, b2[h] - blkEff[h] - rev + op[h]));
        revTot += rev;
      });
      var s1 = setoff(A, out, ["c", "s"]), s2 = setoff(A, out, ["s", "c"]), s = s2.total < s1.total ? s2 : s1;
      var cash = sum(s.cash), carry = sum(s.left), outT = sum(out), blkT = sum(blkEff), b2T = sum(b2);
      var min86 = taxable > 5e6 ? r2(outT * 0.01) : 0;

      var work = [["Output tax for the month", "Value × rate; CGST and SGST are half each", outT]].concat(outRows);
      work.push(["Credit in GSTR-2B", "IGST " + m(b2.i) + ", CGST " + m(b2.c) + ", SGST " + m(b2.s), b2T]);
      if (sum(op)) work.push(["Add credit brought forward", "Balance in your electronic credit ledger", sum(op)]);
      work = work.concat(blkRows);
      if (sum(ex)) work.push(["Less credit used only for exempt supplies", "Rule 42: reverse all of it", -sum(ex)]);
      if (sum(cm)) work.push(["Less rule 42 share of common credit", "Common credit " + m(sum(cm)) + " × exempt " + m(E) + " ÷ total " + m(F) + " turnover (" + G.pc(ratio * 100) + ")", -sum(r42)]);
      if (cap) work.push(["Less rule 43 share of capital goods credit", m(cap) + " ÷ 60 months × " + G.pc(ratio * 100) + " exempt share", -sum(r43)]);
      if (unpaid) work.push(["Less credit on bills unpaid beyond 180 days", "Reverse it; take it again when you pay the supplier", -sum(u180)]);
      work.push(["Credit you can use", "IGST " + m(A.i) + ", CGST " + m(A.c) + ", SGST " + m(A.s), sum(A)]);
      s.use.forEach(function (u) {
        work.push(["Set off " + NAME[u[0]] + " credit against " + NAME[u[1]] + " tax",
          u[0] === "i" && u[1] === "i" ? "IGST credit goes first, on IGST" : u[0] === u[1] ? "Credit on its own head" :
            u[0] === "i" ? "Left-over IGST credit may go against CGST and SGST in any order; this order leaves you least cash" :
              "Left-over " + NAME[u[0]] + " credit may pay IGST", -u[2]]);
      });
      work.push(["Cash to pay", "Tax left after credit: IGST " + m(s.cash.i) + ", CGST " + m(s.cash.c) + ", SGST " + m(s.cash.s), cash]);
      if (int180) work.push(["Interest on the 180-day reversal", "18% a year on " + m(unpaid) + " for " + dys + " days", int180]);

      if (blkOver > 0.005) work.push(["Blocked credit above the credit in GSTR-2B", "Only the credit you have can be blocked here; the " + m(blkOver) + " extra is not taken off", blkOver]);
      var rows = H.map(function (h) { return { cells: [NAME[h], out[h], A[h], r2(out[h] - s.cash[h]), s.cash[h]] }; });
      var hint = "";
      if (min86 && cash < min86) hint = "<b>Rule 86B.</b> With taxable sales above ₹50 lakh in the month, at least 1% of the output tax (" + m(min86) + ") usually has to be paid in cash, even when credit could cover it. There are exceptions, such as a large refund in the past year or income tax paid. Check this before you file.";
      else if (min86) hint = "<b>Rule 86B.</b> Taxable sales above ₹50 lakh: at least 1% of output tax (" + m(min86) + ") usually has to be paid in cash. Your cash payment covers it.";
      if (blkOver > 0.005) hint = "<b>Blocked credit is more than your GSTR-2B credit.</b> You entered " + m(sum(blk)) + " of blocked credit but GSTR-2B shows " + m(b2T) + ", so only " + m(blkT) + " is taken off here. Check the figures and the heads (IGST, or CGST and SGST). " + hint;
      return {
        verdict: min86 && cash < min86 ? "Cash to pay: <em>" + m(cash) + "</em> from the set-off, but usually at least <em>" + m(min86) + "</em> under rule 86B" : cash ? "Cash to pay: <em>" + m(cash) + "</em>" : "No cash to pay: <em>credit covers it</em>",
        sub: "IGST " + m(s.cash.i) + ", CGST " + m(s.cash.c) + ", SGST " + m(s.cash.s) + ". Credit carried forward: " + m(carry) + (int180 ? ". Interest on the 180-day reversal: " + m(int180) + "." : "."),
        table: { head: ["Head", "Output tax", "Credit you can use", "Paid by credit", "Cash to pay"], rows: rows, foot: ["Total", outT, sum(A), r2(outT - cash), cash] },
        rows: [["Blocked credit (section 17(5))", blkT ? -blkT : 0], ["Credit reversed (rules 42, 43, 180 days)", -revTot], ["Credit carried forward", carry]],
        hint: hint, work: work,
        notes: ["Blocked credit, reversals and interest are worked on the figures you typed. Check them against your records and your GSTR-2B.",
          "Rule 42 is worked monthly here; it is trued up for the whole year, and a short reversal carries 18% interest. Rule 43 is simplified to the monthly share on one total."],
        n: { outI: out.i, outC: out.c, outS: out.s, outT: outT, availI: A.i, availC: A.c, availS: A.s, availT: sum(A), blocked: blkT, reversed: revTot,
          cashI: s.cash.i, cashC: s.cash.c, cashS: s.cash.s, cash: cash, carry: carry, interest: int180, rule42: sum(r42), rule43: sum(r43), min86b: min86, blockedOver: blkOver },
        share: "My GST for the month: " + m(cash) + " in cash after input tax credit."
      };
    }
  });
})();
