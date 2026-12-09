/* Is it an export of services (section 2(6) of the IGST Act: five conditions), and under a LUT or with IGST paid?
   Exports of goods in outline. */
(function () {
  var T = TB.T, G = TB.gstb, m = G.m2, r2 = G.r2;
  var COND = [["c1", "You are located in India"], ["c2", "Your client is located outside India"], ["c3", "The place of supply is outside India"],
    ["c4", "Payment comes in convertible foreign exchange (or in rupees where the RBI allows it)"],
    ["c5", "You and the client are not merely two establishments of the same person"]];

  TB.tool({
    calc: function (v) {
      var val = Math.max(0, +v.val || 0), rate = Math.max(0, +v.rate || 0), igst = r2(val * rate / 100);
      var goods = v.kind === "goods";
      if (goods) {
        var left = !!v.gleft;
        var h = left ? "Zero-rated: an export of goods" : "Not an export yet: the goods stay in India";
        var w = [["Goods taken out of India", "Section 2(5) of the IGST Act", left ? "Yes" : "No"]];
        if (val) w.push(["Value of the shipment", "", val]);
        if (left && val) w.push(["IGST if you paid it", "Value × " + G.pc(rate), igst]);
        return {
          verdict: "<em>" + h + "</em>", work: w, n: { export: left ? 1 : 0, igst: left ? igst : 0 },
          sub: left ? "Ship either under a LUT, without paying IGST, or pay IGST and claim it back. With IGST paid, the refund comes through the shipping bill once the export general manifest and your GSTR-1 and GSTR-3B match, usually without a separate claim. Keep the shipping bill, the invoice, the bill of lading or airway bill and the bank realisation certificate." :
            "Supplies to a buyer in India, even one who then exports, are ordinary supplies with GST. A sale to an SEZ unit is a separate case: it is also zero-rated, with its own conditions.",
          notes: ["Goods exports have more rules: export of goods that are exempt or under duty drawback, e-way bills to the port, and the shipping bill. A CA or a freight forwarder can confirm yours."]
        };
      }
      var no = COND.filter(function (c) { return !v[c[0]]; }), ok = !no.length;
      var work = COND.map(function (c) { return [c[1], "Section 2(6)(i) to (v) of the IGST Act", v[c[0]] ? "Yes" : "No"]; });
      var reg = v.reg !== false, lut = !!v.lut;
      var verdict, sub, hint = "";
      if (!ok) {
        verdict = "<em>Not an export of services</em>";
        sub = "These fail: " + no.map(function (c) { return c[1].charAt(0).toLowerCase() + c[1].slice(1); }).join("; ") + ". The supply is treated as a normal supply, and GST applies unless another exemption fits. Rules such as place of supply for the particular service decide it, so ask a CA if you are unsure.";
      } else {
        verdict = "<em>An export of services</em>: zero-rated";
        sub = "You can bill the client without IGST under a LUT, or charge IGST and claim a refund.";
        if (val) work.push(["IGST at " + G.pc(rate) + " if you paid it", "Value × rate; this is cash tied up until the refund", igst]);
        if (!reg) hint = "<b>Registration.</b> Exporting a service is an inter-state supply, so you must register unless your yearly turnover is within ₹20 lakh (₹10 lakh in some states) and you supply only services. Check which side of that line you are on.";
        else if (!lut) hint = "<b>File a LUT first.</b> Without a LUT for 2026-27 you must pay IGST on each export invoice (" + (val ? m(igst) + " on this one" : "18% on the invoice") + ") and claim it back. File Form RFD-11 on the GST portal before the first export invoice of the year.";
        else hint = "<b>With a LUT</b> you charge no IGST on the invoice and write “supply meant for export under LUT without payment of IGST”. The LUT runs for the financial year; file the next one by the start of the next year.";
      }
      return {
        verdict: verdict, sub: sub, hint: hint, work: work,
        rows: ok && val ? [["Invoice value", val], ["IGST if you paid it", igst], ["IGST with a LUT", 0]] : null,
        n: { export: ok ? 1 : 0, failed: no.length, igst: ok ? igst : 0 },
        notes: ["Keep the proof: the invoice, the foreign inward remittance certificate or bank advice for each export invoice, and the LUT acknowledgement. If the money doesn’t come in within the time allowed, IGST becomes payable with interest."],
        share: ok ? "My services count as an export under the IGST Act." : "My supply fails the export test."
      };
    }
  });
})();
