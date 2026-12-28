/* TDS for a buyer of property from a resident seller (section 393(1) item 3(i) of the Income-tax Act, 2025; old 194IA).
   1% of the consideration or the stamp duty value, whichever is higher (Table item 3(i), column D, Gazette page 399);
   TDS applies where either is ₹50 lakh or more (Note 3, page 400, which reads "serial number 3(i)" from 1 April 2026 by
   section 84(a) of the Finance Act, 2026). The limit is tested on the price paid by all buyers to all sellers (Note 1). */
(function () {
  var T = TB.T, M = T.money, P = TB.tdsp;
  var LIM = 5000000, RATE = 0.01, NOPAN = 0.20;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  function shares(list, key) {
    var s = list.map(function (x) { return Math.max(0, +x[key] || 0); }), tot = s.reduce(function (p, q) { return p + q; }, 0);
    if (!tot) return { w: s.map(function () { return 1 / s.length; }), off: false };
    return { w: s.map(function (x) { return x / tot; }), off: Math.abs(tot - 100) > 0.01 };
  }

  // Registered as TB.calc["property-purchase-tds-calculator"]; the form is wired only on its own page, so the home sale
  // net proceeds calculator can load this script and use the same TDS sums.
  // round-108 H33: a fold with a second seller, buyer or payment opens when the row appears (saved figures, or another tab), even if
  // the row is still blank: it splits the TDS. It can be shut again.
  var seen = {};
  var cfg = {
    render: function () {
      document.querySelectorAll("#tf details [data-rep]").forEach(function (fs) {
        var k = fs.getAttribute("data-rep"), n = fs.querySelectorAll(".reprow").length;
        if (n > 1 && n !== seen[k]) fs.closest("details").open = true;
        seen[k] = n;
      });
    },
    calc: function (v) {
      var price = v.price || 0;
      if (!price) return { empty: true, emptySub: "Enter the price you pay." };
      var n0 = { tds: 0, applies: 0, rate: 0, net: 0, price: price, base: 0, buyers: 0, sellers: 0, paid: 0 };
      if (v.land === "agri") return { verdict: "No TDS on agricultural land in a rural area", sub: "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.", n: n0, notes: ["Information, not advice."] };
      if (v.res === "nri") return { verdict: "An NRI seller is a different rule", sub: "Deduct at the capital gains rate, not 1%. See the " + a("nri-property-tds-calculator", "NRI property TDS calculator") + ".", n: n0, notes: ["Information, not advice."] };
      var sdv = Math.max(0, +v.sdv || 0), high = sdv > price;   // always the higher of the two (v.basis is no longer read)
      var base = high ? sdv : price, factor = base / price;
      var sell = T.list(v, "sell"), buy = T.list(v, "buy");
      if (!sell.length) sell = [{ sp: v.sp }];   // called from a page with no seller or buyer rows: one of each; sp "n" = no PAN
      if (!buy.length) buy = [{}];
      var S = shares(sell, "ss"), B = shares(buy, "bs");
      var ins = T.list(v, "inst").filter(function (x) { return (+x.am || 0) > 0; });
      var dated = ins.length && ins.every(function (x) { return x.dt; });
      if (!ins.length) ins = [{ am: price, dt: "" }];
      var paid = ins.reduce(function (s, x) { return s + (+x.am); }, 0);
      var hedge = [];
      if (base < LIM) {
        return { verdict: "No TDS: the price " + (sdv ? "and the stamp duty value are" : "is") + " under ₹50 lakh",
          sub: "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.", n: Object.assign(n0, { base: base }),
          notes: ["Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice."] };
      }
      if (high) hedge.push("The stamp duty value, " + M(sdv) + ", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + M(sdv) + ". The seller still receives the price less this TDS.");
      var shareHedge = "";
      if (buy.length > 1 && B.w.some(function (w) { return base * w < LIM; }))
        shareHedge = "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.";
      var capped = false;
      var head = ["Payment", "Date", "Amount", "TDS"].concat(buy.length > 1 ? buy.map(function (x, i) { return "Buyer " + (i + 1) + " TDS"; }) : []).concat(["Paid to seller", "Form 141 due"]);
      var rows = [], totT = 0, totN = 0, d0 = null, buyT = buy.map(function () { return 0; }), sellT = sell.map(function () { return 0; }), sellN = sell.map(function () { return 0; });
      ins.forEach(function (x, k) {
        var t = 0;
        S.w.forEach(function (w, j) {
          var pj = Math.round(+x.am * w), tj = Math.round(+x.am * w * factor * (sell[j].sp === "n" ? NOPAN : RATE));
          if (tj > pj) { tj = pj; capped = true; }   // a stamp duty value far above the price: no more TDS than the payment
          t += tj; sellT[j] += tj; sellN[j] += pj - tj; });
        var net = +x.am - t, due = "";
        if (x.dt) { var d = new Date(x.dt + "T00:00:00Z"); if (!isNaN(d)) { due = P.fmt(P.due(d.getUTCFullYear(), d.getUTCMonth())); if (!d0) d0 = due; } }
        var row = [String(k + 1), x.dt ? P.fmt(new Date(x.dt + "T00:00:00Z")) : "", +x.am, t];
        B.w.forEach(function (w, b) { var tb = Math.round(t * w); buyT[b] += tb; if (buy.length > 1) row.push(tb); });
        row.push(net, due || "Add the date");
        rows.push(row); totT += t; totN += net;
      });
      var foot = ["Total", "", paid, totT]; if (buy.length > 1) buyT.forEach(function (b) { foot.push(b); }); foot.push(totN, "");
      var noPan = sell.some(function (s) { return s.sp === "n"; });
      var r = {
        verdict: "TDS in all: <em>" + M(totT) + "</em>",
        sub: ins.length + " payment" + (ins.length > 1 ? "s" : "") + " totalling " + M(paid) + ": the seller gets " + M(totN) + ". " + (noPan ? "20% on a seller with no PAN, 1% on the rest" : "1% of each payment") + (high ? ", scaled up to the stamp duty value." : "."),
        rows: [["Price", price]].concat(high ? [["Stamp duty value (TDS worked on this)", sdv]] : []).concat([["TDS rate", noPan ? "1% (20% for a seller with no PAN)" : "1%"], ["Total TDS", totT], ["Net paid to seller", totN]]).concat(buy.length > 1 ? buy.map(function (b, i) { return ["Buyer " + (i + 1) + " TDS (" + T.pct(B.w[i], 1) + ")", buyT[i]]; }) : []).concat(sell.length > 1 ? sell.map(function (s, i) { return ["Seller " + (i + 1) + " receives (" + T.pct(S.w[i], 1) + ")", sellN[i]]; }) : []),
        table: { head: head, rows: rows, foot: foot },
        work: [["Test", "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the " + (high ? "stamp duty value" : "price"), base],
          ["Rate", noPan ? "1%, 20% where the seller gave no PAN (section 397)" : "Section 393(1) item 3(i)", noPan ? "1% / 20%" : "1%"], ["TDS", "Each payment, each seller’s share", totT]],
        hint: "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>",
        notes: hedge.concat(shareHedge ? [shareHedge] : []).concat([
          Math.abs(paid - price) > 1 ? "The payments add up to " + M(paid) + ", not the price " + M(price) + ": check." : "",
          S.off || B.off ? "Shares do not add to 100%: they are scaled to 100%." : "",
          capped ? "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered." : "",
          !dated && ins.length > 1 ? "Add the date of each payment to see the Form 141 due dates." : "",
          "Interest and fee for late deduction or deposit are not worked out here. Information, not advice."]).filter(Boolean),
        n: { tds: totT, applies: 1, rate: noPan ? NOPAN : RATE, net: totN, price: price, base: base, buyers: buy.length, sellers: sell.length, paid: paid,
          first: rows[0][3], buyer1: buyT[0], seller1_net: sellN[0], payments: ins.length },
        text: "Property TDS: " + M(totT) + " on a price of " + M(price) + (high ? " (stamp duty value " + M(sdv) + ")" : "") + ". Seller receives " + M(totN) + "."
      };
      return P.csv(r);
    }
  };
  TB.calc["property-purchase-tds-calculator"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "property-purchase-tds-calculator") TB.tool(cfg);
})();
