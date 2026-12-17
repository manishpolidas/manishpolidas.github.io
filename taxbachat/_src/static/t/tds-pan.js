/* PAN-Aadhaar link guide: who must link, the steps, the fee and what an inoperative PAN costs. Never asks for a number. */
(function () {
  var T = TB.T;
  var EXEMPT = { area: "you live in Assam, Jammu and Kashmir or Meghalaya", nr: "you are a non-resident for tax", o80: "you are 80 or older", noc: "you are not an Indian citizen" };

  TB.tool({
    calc: function (v) {
      var must = !EXEMPT[v.sit];
      var steps = [], fee = 0, verdict, sub, cost = "";
      if (!must) {
        verdict = "You are <em>not required</em> to link";
        sub = "Because " + EXEMPT[v.sit] + ". Exemptions can change, so check the portal. You can still link voluntarily, which carries a fee.";
        if (v.st === "i") steps.push("Your PAN shows inoperative. That is unusual for an exempt person: link on the e-filing portal and pay the fee, or contact your Assessing Officer.");
      } else if (v.st === "y") {
        verdict = "You are <em>set</em>: your PAN is linked";
        sub = "Nothing to pay. Check once on the portal that it still shows as linked.";
      } else {
        var late = v.st === "n" || v.st === "i" || v.src === "enr";
        var inop = v.st === "i" || (v.st === "n" && v.src === "enr");
        fee = v.st === "u" && v.src !== "enr" ? 0 : 1000;
        if (v.st === "u") {
          verdict = "<em>Check</em> your link status first";
          sub = "Check on the e-filing portal. If it isn’t linked, linking now costs ₹1,000.";
          fee = 0;
        } else {
          verdict = "Link now: it costs <em>" + T.money(fee) + "</em>";
          sub = inop ? "Your PAN is or will be treated as inoperative until you link and the Department updates it." : "The deadline has passed, so a ₹1,000 fee applies.";
        }
        steps.push("Open the e-filing portal (www.incometax.gov.in) and choose Link Aadhaar on the home page. You need no login.");
        if (fee) steps.push("Pay the ₹1,000 fee as the e-filing portal directs (e-Pay Tax, minor head 500, fee for delay in linking PAN with Aadhaar). Keep the challan copy: you need it at a biometric centre.");
        steps.push("Submit the link request with your PAN and Aadhaar, entering them on the portal only. Paying the fee alone doesn’t link them.");
        steps.push("If your name, date of birth or other details don’t match, correct PAN details with Protean or UTIITSL, or Aadhaar details with UIDAI. If linking still fails, go to a biometric centre of Protean or UTIITSL with your PAN, Aadhaar and the fee challan copy.");
        steps.push("Check the portal for when your PAN shows as operative again.");
        if (v.tds === "y" && (v.st === "i" || v.st === "n")) cost = "Until it is operative, TDS and TCS are cut at higher rates (at least 20% on most TDS), and refunds are held with no interest for that period. On ₹1,00,000 of interest, that is ₹20,000 instead of ₹10,000.";
      }
      var html = "<ol>" + steps.map(function (s) { return "<li>" + s + "</li>"; }).join("") + "</ol>";
      return {
        verdict: verdict, sub: sub, html: html,
        hint: cost,
        rows: [["Late fee if you link now", fee ? fee : "None"], ["Must you link?", must ? "Yes" : "No (exempt)"]],
        notes: ["Never type your PAN or Aadhaar number into a site other than the e-filing portal, and never share an OTP."],
        n: { must: must ? 1 : 0, fee: fee }
      };
    }
  });
})();
