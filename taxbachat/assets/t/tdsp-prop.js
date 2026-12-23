/* TDS for a buyer of property from a resident seller (section 393(1) item 3(i) of the Income-tax Act, 2025; old 194IA). */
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
  var cfg = {
    calc: function (v) {
      var price = v.price || 0;
      if (!price) return { empty: true, emptySub: "Enter the price you pay." };
      var n0 = { tds: 0, applies: 0, rate: 0, net: 0, price: price, base: 0, buyers: 0, sellers: 0, paid: 0 };
      if (v.land === "agri") return { verdict: "No TDS on agricultural land in a rural area", sub: "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.", n: n0, notes: ["Information, not advice."] };
      if (v.res === "nri") return { verdict: "An NRI seller is a different rule", sub: "Deduct at the capital gains rate, not 1%. See the " + a("nri-property-tds-calculator", "NRI property TDS calculator") + ".", n: n0, notes: ["Information, not advice."] };
      var sdv = v.sdv || 0, high = v.basis === "high" && sdv > price;
      var base = high ? sdv : price, factor = base / price;
      var sell = T.list(v, "sell"), buy = T.list(v, "buy");
      if (!sell.length) sell = [{}];   // called from a page with no seller or buyer rows: one of each, with a PAN
      if (!buy.length) buy = [{}];
      var S = shares(sell, "ss"), B = shares(buy, "bs");
      var ins = T.list(v, "inst").filter(function (x) { return (+x.am || 0) > 0; });
      var dated = ins.length && ins.every(function (x) { return x.dt; });
      if (!ins.length) ins = [{ am: price, dt: "" }];
      var paid = ins.reduce(function (s, x) { return s + (+x.am); }, 0);
      var hedge = [];
      if (base < LIM) {
        if (sdv >= LIM && price < LIM && v.basis !== "high") hedge.push("The price is under ₹50 lakh but the stamp duty value is " + M(sdv) + ". The rate finder states the limit on the price, so no TDS here. If the stamp duty value counts, TDS would apply: switch “Work TDS on” above to see it, and check with a chartered accountant.");
        return { verdict: "No TDS: the price is under ₹50 lakh", sub: "TDS applies at ₹50 lakh or more, on the whole price.", n: Object.assign(n0, { base: base }), notes: hedge.concat(["Section 393(1) item 3(i) of the Income-tax Act, 2025 (old 194IA). Information, not advice."]) };
      }
      var shareHedge = "";
      if (buy.length > 1 && B.w.some(function (w) { return base * w < LIM; }))
        shareHedge = "Each buyer’s share is under ₹50 lakh, but the whole price is above it. The rate finder says TDS is on the whole price, so TDS applies to every buyer here. Whether the test is per buyer is not confirmed: check.";
      var head = ["Payment", "Date", "Amount", "TDS"].concat(buy.length > 1 ? buy.map(function (x, i) { return "Buyer " + (i + 1) + " TDS"; }) : []).concat(["Paid to seller", "Form 141 due"]);
      var rows = [], totT = 0, totN = 0, d0 = null, buyT = buy.map(function () { return 0; }), sellT = sell.map(function () { return 0; }), sellN = sell.map(function () { return 0; });
      ins.forEach(function (x, k) {
        var t = 0;
        S.w.forEach(function (w, j) { var tj = Math.round(+x.am * w * factor * (sell[j].sp === "n" ? NOPAN : RATE)); t += tj; sellT[j] += tj; sellN[j] += Math.round(+x.am * w) - tj; });
        var net = +x.am - t, due = "";
        if (x.dt) { var d = new Date(x.dt + "T00:00:00Z"); if (!isNaN(d)) { due = P.fmt(P.due(d.getUTCFullYear(), d.getUTCMonth())); if (!d0) d0 = due; } }
        var row = [k + 1, x.dt ? P.fmt(new Date(x.dt + "T00:00:00Z")) : "", +x.am, t];
        B.w.forEach(function (w, b) { var tb = Math.round(t * w); buyT[b] += tb; if (buy.length > 1) row.push(tb); });
        row.push(net, due || "Add the date");
        rows.push(row); totT += t; totN += net;
      });
      var foot = ["Total", "", paid, totT]; if (buy.length > 1) buyT.forEach(function (b) { foot.push(b); }); foot.push(totN, "");
      var noPan = sell.some(function (s) { return s.sp === "n"; });
      var r = {
        verdict: "TDS in all: <em>" + M(totT) + "</em>",
        sub: ins.length + " payment" + (ins.length > 1 ? "s" : "") + " totalling " + M(paid) + ": the seller gets " + M(totN) + ". " + (noPan ? "20% on a seller with no PAN, 1% on the rest." : "1% of each payment."),
        rows: [["Price", price], ["TDS rate", noPan ? "1% (20% for a seller with no PAN)" : "1%"], ["Total TDS", totT], ["Net paid to seller", totN]].concat(buy.length > 1 ? buy.map(function (b, i) { return ["Buyer " + (i + 1) + " TDS (" + T.pct(B.w[i], 1) + ")", buyT[i]]; }) : []).concat(sell.length > 1 ? sell.map(function (s, i) { return ["Seller " + (i + 1) + " receives (" + T.pct(S.w[i], 1) + ")", sellN[i]]; }) : []),
        table: { head: head, rows: rows, foot: foot },
        work: [["Test", "Price of ₹50 lakh or more, on the whole price" + (high ? " (higher of price and stamp duty value " + M(sdv) + ")" : ""), base],
          ["Rate", noPan ? "1%, 20% where the seller gave no PAN (section 397)" : "Section 393(1) item 3(i)", noPan ? "1% / 20%" : "1%"], ["TDS", "Each payment, each seller’s share", totT]],
        hint: "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>",
        notes: hedge.concat(shareHedge ? [shareHedge] : []).concat([
          Math.abs(paid - price) > 1 ? "The payments add up to " + M(paid) + ", not the price " + M(price) + ": check." : "",
          S.off || B.off ? "Shares do not add to 100%: they are scaled to 100%." : "",
          !dated && ins.length > 1 ? "Add the date of each payment to see the Form 141 due dates." : "",
          "Interest and fee for late deduction or deposit are not worked out here. Information, not advice."]).filter(Boolean),
        n: { tds: totT, applies: 1, rate: noPan ? NOPAN : RATE, net: totN, price: price, base: base, buyers: buy.length, sellers: sell.length, paid: paid,
          first: rows[0][3], buyer1: buyT[0], seller1_net: sellN[0], payments: ins.length },
        text: "Property TDS: " + M(totT) + " on a price of " + M(price) + ". Seller receives " + M(totN) + "."
      };
      return P.csv(r);
    }
  };
  TB.calc["property-purchase-tds-calculator"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "property-purchase-tds-calculator") TB.tool(cfg);
})();
