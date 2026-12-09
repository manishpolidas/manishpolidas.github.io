/* Intimation 143(1) checker: compares the return's figures with the intimation's, line by line, and explains each difference. */
(function () {
  var T = TB.T, TOL = 10;
  var ne = function (a, b) { return Math.abs(a - b) > TOL; };
  var sg = function (n) { return (n > 0 ? "+" : n < 0 ? "-" : "") + T.money(Math.abs(n)); };

  TB.tool({
    calc: function (v) {
      var keys = ["gi", "ded", "ti", "tax", "int", "fee", "paid"];
      if (!keys.some(function (k) { return v[k + "_r"] || v[k + "_i"]; })) return { empty: true, emptySub: "Enter the figures from your return and the intimation." };
      var d = {}, f = [];
      keys.forEach(function (k) { d[k] = (v[k + "_i"] || 0) - (v[k + "_r"] || 0); });
      var netR = v.tax_r + v.int_r + v.fee_r - v.paid_r, netI = v.tax_i + v.int_i + v.fee_i - v.paid_i;
      var stated = v.res === "demand" ? v.amt : v.res === "refund" ? -(v.amt - v.i244) : 0;
      var gap = netI - stated;
      var add = function (title, why, fix) { f.push({ t: title, w: why, x: fix }); };
      var RECT = "ask for rectification (Services, then Rectification on the portal; four years from the end of the financial year of the order)";

      if (v.rg === "diff") add("The regime is different", "The intimation used another regime. Often old-regime deductions were claimed while the new regime applied (the default), or the form choosing the old regime was not filed in time.", "If you chose the other regime and filed in time, " + RECT + ". If not, a revised or updated return may be the only way; a CA can tell you.");
      if (ne(v.gi_i, v.gi_r) && d.gi > 0) add("Income is " + T.money(d.gi) + " higher", "Something in AIS or Form 26AS (interest, dividend, a sale, rent) was added that your return left out, or a figure was mis-read.", "If it is yours, pay the tax or file an updated return. If it is wrong or not yours, disagree on the portal with proof, or " + RECT + ".");
      if (ne(v.gi_i, v.gi_r) && d.gi < 0) add("Income is " + T.money(-d.gi) + " lower", "Unusual. A head may have been dropped, or a figure mis-read.", "Check the computation page. If it is the department’s slip, " + RECT + ".");
      if (ne(v.ded_i, v.ded_r) && d.ded < 0 && v.rg !== "diff") add("Deductions are " + T.money(-d.ded) + " lower", "A claim was cut: above its limit, not allowed in the new regime, a late return, or the proof did not match.", "If the papers support it, " + RECT + " or reply to the notice. If you claimed too much, agree.");
      if (ne(v.ded_i, v.ded_r) && d.ded > 0) add("Deductions are " + T.money(d.ded) + " higher", "More than you claimed. Check that the return was read correctly.", "Ask a CA if it affects your refund.");
      if (v.ti_i && ne(v.ti_i, v.gi_i - v.ded_i)) add("Total income on the intimation is not income minus deductions", "Brought-forward losses may have been set off, or it is an arithmetic slip.", "If no loss was claimed, " + RECT + ".");
      if (v.ti_r && ne(v.ti_r, v.gi_r - v.ded_r)) add("Your own total income is not income minus deductions", "Check the figures you typed. A loss set-off can explain it.", "No action if you set off a loss.");
      if (ne(v.tax_i, v.tax_r) && !ne(v.ti_i, v.ti_r)) add("Tax is " + T.money(Math.abs(d.tax)) + (d.tax > 0 ? " higher" : " lower") + " on the same total income", "A different regime, a rebate not given, a special rate (capital gains) or surcharge, or an arithmetic slip.", "Recompute with the income tax calculator. If the department is wrong, " + RECT + ".");
      if (d.int > TOL) add("Interest is " + T.money(d.int) + " higher", "Section 234A for a late return, 234B or 234C for advance tax paid short or late. These follow a formula.", "Recompute with the interest calculator. If the dates or payments are wrong in the intimation, " + RECT + ".");
      if (d.fee > TOL) add("A late fee of " + T.money(d.fee) + " was added", "Section 234F: the return was filed after the due date (₹1,000 if income is up to ₹5 lakh, else ₹5,000).", "Unavoidable if it was late. If it was filed on time, " + RECT + ".");
      if (ne(v.paid_i, v.paid_r) && d.paid < 0) add("Credit for taxes paid is " + T.money(-d.paid) + " lower", "TDS not in Form 26AS or AIS (the deductor did not file or filed wrongly), or a challan was keyed with the wrong details or year.", "Ask the deductor to correct their TDS return, then " + RECT + ". For a challan, give its CIN with the request.");
      if (ne(v.paid_i, v.paid_r) && d.paid > 0) add("Credit for taxes paid is " + T.money(d.paid) + " higher", "More credit than you claimed.", "Check your return for taxes you forgot to claim.");
      if (v.amt && ne(gap, 0)) add("The demand or refund does not equal the sum of its parts", "The figures above make " + (netI >= 0 ? "a demand of " + T.money(netI) : "a refund of " + T.money(-netI)) + " but the intimation states " + (stated >= 0 ? "a demand of " + T.money(stated) : "a refund of " + T.money(-stated)) + ". Likely reasons: set-off of an older demand under 245, interest on refund, rounding, or a mis-typed figure.", "Check Outstanding Demand on the portal and your earlier years.");

      var tag = function (g) { return '<div class="notice-find"><h4>' + g.t + "</h4><p>" + g.w + "</p><p><b>What to do:</b> " + g.x + "</p></div>"; };
      var html = f.length ? f.map(tag).join("") + "<p>If the department is right, pay through e-Pay Tax. If you disagree with a demand, respond under Pending Actions, then Response to Outstanding Demand. If nothing helps, use the portal’s grievance service. The notice explainer has the steps.</p>" : "";
      var rows = [["Gross total income", v.gi_r, v.gi_i, d.gi], ["Deductions", v.ded_r, v.ded_i, d.ded], ["Total income", v.ti_r, v.ti_i, d.ti],
        ["Tax", v.tax_r, v.tax_i, d.tax], ["Interest 234A, B, C", v.int_r, v.int_i, d.int], ["Late fee 234F", v.fee_r, v.fee_i, d.fee], ["Taxes paid", v.paid_r, v.paid_i, d.paid]]
        .map(function (r) { return { cls: ne(r[1], r[2]) ? "hi" : "", cells: [r[0], r[1], r[2], sg(r[3])] }; });
      rows.push({ cls: "hi", cells: ["Payable (tax + interest + fee − taxes paid)", netR, netI, sg(netI - netR)] });
      return {
        verdict: f.length ? "<em>" + f.length + (f.length === 1 ? " difference" : " differences") + "</em> found" : "The figures <em>agree</em>",
        sub: netI > TOL ? "The intimation’s figures leave " + T.money(netI) + " to pay." : netI < -TOL ? "The intimation’s figures give a refund of " + T.money(-netI) + "." : "Nothing is left to pay on these figures.",
        table: { head: ["Line", "Your return", "Intimation", "Difference"], rows: rows },
        html: html,
        hint: f.length ? "" : "No line differs by more than ₹10. If the intimation still shows a demand, check interest and any set-off of an older demand.",
        n: { found: f.length, dGross: d.gi, dDed: d.ded, dTi: d.ti, dTax: d.tax, dInt: d.int, dFee: d.fee, dPaid: d.paid, netRet: netR, netInt: netI, stated: stated, gap: gap },
        share: "Checked my intimation: " + f.length + " difference(s) found."
      };
    }
  });
})();
