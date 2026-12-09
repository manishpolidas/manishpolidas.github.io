/* Does e-invoicing apply, does an e-way bill apply, and how long is it valid. Thresholds are read from the page data. */
(function () {
  var T = TB.T, G = TB.gstb, m = G.m2;
  var CAT = { bank: "an insurer, bank or financial institution including an NBFC", gta: "a goods transport agency", pax: "a passenger transport service",
    cine: "a multiplex cinema selling admission tickets", sez: "an SEZ unit", govt: "a government department or local authority", comp: "a composition taxpayer" };
  var SUP = { b2b: "business to business sales", exp: "exports", sezs: "supplies to an SEZ unit or developer", b2c: "sales to consumers or unregistered buyers" };

  TB.tool({
    calc: function (v) {
      var aato = Math.max(0, +v.aato || 0), val = Math.max(0, +v.val || 0), dist = Math.max(0, +v.dist || 0);
      if (!aato && !val) return { empty: true, emptySub: "Enter your highest yearly turnover to check e-invoicing, or the value of the goods to check the e-way bill." };
      var lines = [], work = [], n = {}, cat = v.cat || "none", sup = v.sup || "b2b", head = [];

      if (aato) {
        var over = aato > 5e7, exempt = cat !== "none", covered = sup !== "b2c", must = over && !exempt && covered;
        n.einvoice = must ? 1 : 0;
        n.thirty = must && aato >= 1e8 ? 1 : 0;
        work.push(["Highest aggregate turnover in any year from 2017-18", "All GSTINs under one PAN together", aato]);
        work.push(["Is it above ₹5 crore?", "The e-invoice limit since 1 August 2023", over ? "Yes" : "No"]);
        if (over && exempt) work.push(["Exempt category", "You are " + CAT[cat], "Exempt"]);
        if (over && !exempt) work.push(["Kind of sale", SUP[sup], covered ? "Covered" : "Not covered"]);
        var ev = must ? "E-invoicing applies to your " + SUP[sup] : !over ? "E-invoicing does not apply yet" : exempt ? "You are exempt from e-invoicing" : "E-invoicing does not apply to sales to consumers";
        head.push("<em>" + ev + "</em>");
        lines.push(must ? "Generate an invoice reference number (IRN) on the invoice registration portal before you give the invoice to the buyer. Do the same for credit and debit notes." :
          !over ? "Keep watching your turnover: once any year from 2017-18 goes above ₹5 crore you are in, even if turnover falls later." :
            "Without an e-invoice you still issue a normal tax invoice and report it in GSTR-1.");
        if (must && aato >= 1e8) lines.push("Your turnover is ₹10 crore or more, so the portal refuses to report an invoice, credit note or debit note more than 30 days old. Report each one within 30 days of its date.");
        else if (must) lines.push("The 30-day reporting limit applies from ₹10 crore of turnover, so it doesn’t bind you yet. Report invoices promptly anyway.");
      }
      if (val) {
        var exg = !!v.exg, inter = v.mv !== "intra", need = !exg && val > 5e4;
        n.ewb = need ? 1 : 0;
        var odc = !!v.odc, per = odc ? 20 : 200, nd = dist ? Math.max(1, Math.ceil(dist / per)) : 0;
        n.days = need ? nd : 0;
        work.push(["Value of the consignment", "Invoice value including GST", val]);
        work.push(["Over ₹50,000?", "Rule 138 of the CGST Rules", val > 5e4 ? "Yes" : "No"]);
        if (exg) work.push(["Goods on the exempt list", "Some goods never need an e-way bill", "Exempt"]);
        if (need && dist) work.push(["Validity", odc ? "20 km a day for over-dimensional cargo: " + dist + " ÷ 20, rounded up" : "200 km a day: " + dist + " ÷ 200, rounded up, at least 1", nd + (nd === 1 ? " day" : " days")]);
        head.push(need ? "<em>An e-way bill is needed</em>" + (dist ? ", valid for " + nd + (nd === 1 ? " day" : " days") : "") : exg ? "<em>No e-way bill</em>: the goods are exempt" : "<em>No e-way bill needed</em> at this value");
        if (need && !inter) lines.push("For a move within one state, each state sets its own rules and some use a higher limit (₹1 lakh or more) or exempt more goods. Check your state’s notice on the e-way bill portal before you rely on the ₹50,000 figure.");
        if (!need && !exg && inter) lines.push("Some inter-state moves need a bill whatever the value, for example goods sent for job work and some handicrafts. Check that yours is not one of them.");
        if (!need && !exg && !inter) lines.push("Below the limit you may still raise an e-way bill voluntarily.");
        if (need) lines.push("Generate it before the goods move, with the transporter’s details in Part B. The validity runs to midnight of the last day, and it can be extended close to expiry if goods are delayed.");
      }
      return {
        verdict: head.join(". ") + ".", sub: lines.join(" "), work: work, n: n,
        notes: ["Rules change by notification. Check the invoice registration portal and the e-way bill portal for the latest before you rely on a limit."],
        share: head.join(". ").replace(/<[^>]+>/g, "") + "."
      };
    }
  });
})();
