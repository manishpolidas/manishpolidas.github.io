/* Employee tax briefing pack: a printable briefing for an employer's staff. No personal data goes in.
   The three worked examples come from TB.tax.compute; the break-even figure is found by trying deductions until
   the old regime's tax is no more than the new regime's.   TB.pt.brief(v, today) returns the HTML. */
(function () {
  var T = TB.T, PT = (TB.pt = TB.pt || {}), esc = TB.esc;
  var SALARIES = [800000, 1500000, 3000000];
  var TYPICAL = 175000; // 80C at ₹1.5 lakh and 80D at ₹25,000

  function localToday() {
    var d = new Date();
    return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2);
  }
  var MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  function fmt(iso) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || ""); return m ? +m[3] + " " + MON[+m[2] - 1] + " " + m[1] : ""; }

  // The salary examples: tax in each regime, and the deductions and exemptions (beyond the standard deduction) the old
  // regime needs before it costs no more than the new one.
  PT.examples = function () {
    return SALARIES.map(function (g) {
      var nw = TB.tax.compute({ regime: "new", salary: g });
      var od = function (d) { return TB.tax.compute({ regime: "old", salary: g, dedOld: d }); };
      var lo = 0, hi = g;
      while (lo < hi) { var mid = Math.floor((lo + hi) / 2); if (od(mid).total <= nw.total) hi = mid; else lo = mid + 1; }
      return { gross: g, newTax: nw.total, oldTax: od(TYPICAL).total, need: lo, newTI: nw.ti };
    });
  };

  PT.brief = function (v, today) {
    today = today || PT.now || localToday();
    var co = (v.company || "").trim(), who = (v.contact || "").trim();
    var X = PT.examples(), site = TB.site || "";
    var link = function (slug, text) { return '<a href="' + site + "/" + slug + '/">' + text + "</a>"; };
    var when = function (iso, fallback) { return iso ? "<b>" + fmt(iso) + "</b>" : fallback; };
    var H = "";
    H += "<h2>" + (co ? esc(co) + ": " : "") + "your income tax briefing</h2>";
    H += '<p class="pt-k">Tax year 2026-27 (1 April 2026 to 31 March 2027, returns filed in 2027)' + (who ? ". Questions: " + esc(who) : "") + ".</p>";

    H += '<div class="pt-box"><b>The short version.</b> You can have your tax worked out in the <b>new regime</b> or the <b>old regime</b>. ' +
      "If you tell payroll nothing, you are in the new regime. Tell payroll your choice and your declarations by " +
      when(v.declare, "the date HR announces") + ", and hand in proofs by " + when(v.proofs, "the date HR announces") +
      ". Miss the proofs and payroll cuts more tax from the last salaries of the year.</div>";

    H += "<h3>Old regime and new regime, in plain words</h3>";
    H += "<table><thead><tr><th></th><th>New regime (the default)</th><th>Old regime</th></tr></thead><tbody>" +
      "<tr><td>Tax rates</td><td>Lower. Nothing up to ₹4 lakh, then 5% steps every ₹4 lakh to 30% above ₹24 lakh.</td><td>Higher. Nothing up to ₹2.5 lakh, then 5%, 20% and 30%.</td></tr>" +
      "<tr><td>Tax-free income</td><td>No tax if your taxable income is ₹12 lakh or less. For a salary, that is ₹12.75 lakh after the ₹75,000 standard deduction.</td><td>Rebate only up to ₹5 lakh of taxable income.</td></tr>" +
      "<tr><td>Standard deduction</td><td>₹75,000</td><td>₹50,000</td></tr>" +
      "<tr><td>Deductions and exemptions</td><td>Almost none. Employer NPS (up to 14% of basic pay) still counts" + (v.meal ? ", and so do meal cards" : "") + ".</td><td>HRA, LTA, 80C (₹1.5 lakh), 80D, your own NPS (₹50,000 more), home loan interest (₹2 lakh), and more.</td></tr>" +
      "<tr><td>Paperwork</td><td>Little. Nothing to prove.</td><td>Proofs for everything you claim.</td></tr>" +
      "<tr><td>Best for</td><td>Most people, especially with few investments.</td><td>People with big HRA, a home loan and full 80C, 80D and NPS.</td></tr>" +
      "</tbody></table>";
    H += "<p>Your choice at work only decides how much <b>TDS</b> (tax cut from your salary) is deducted. When you file your return you can choose again " +
      "if you have no business income, and any extra TDS comes back as a refund.</p>";

    H += "<h3>Three examples</h3>";
    H += "<p>These are for someone under 60 whose only income is salary. “Old regime with ₹1.75 lakh” means ₹1,50,000 under 80C and ₹25,000 under 80D, " +
      "with no HRA or home loan. The last column is how much of deductions and exemptions, on top of the standard deduction, the old regime needs before it " +
      "costs no more than the new one.</p>";
    H += "<table><thead><tr><th>Gross salary</th><th class=\"r\">New regime tax</th><th class=\"r\">Old regime tax, ₹1.75 lakh claimed</th><th class=\"r\">Old regime needs about</th></tr></thead><tbody>" +
      X.map(function (x) {
        return "<tr><td>" + T.lakh(x.gross) + "</td><td class=\"r\">" + T.money(x.newTax) + "</td><td class=\"r\">" + T.money(x.oldTax) + "</td><td class=\"r\">" +
          T.money(Math.ceil(x.need / 1000) * 1000) + "</td></tr>";
      }).join("") + "</tbody></table>";
    H += "<p>Rule of thumb: if your claims are well below the last column, the new regime costs you less. Work out your own numbers with the " +
      link("old-vs-new", "old vs new regime calculator") + ".</p>";

    H += '<h3 class="pt-pb">What to declare, and by when</h3><ol>' +
      "<li><b>Choose your regime, by " + when(v.declare, "the date HR announces") + ".</b> Tell payroll through the employee portal. You can change your mind for the next year.</li>" +
      "<li><b>Declare what you plan to claim</b> in the declaration form (Form 124, which replaced Form 12BB): rent and landlord details, investments, insurance, home loan interest. " +
      "Payroll uses it to spread your tax over twelve months.</li>" +
      "<li><b>Hand in proofs by " + when(v.proofs, "the date HR announces") + ".</b> Without proof, a claim is dropped and the tax is recovered from the last salaries.</li>" +
      "<li><b>Check your Form 130</b> (the new name for Form 16) after the year ends, against the AIS and Form 26AS on the e-filing portal, before you file your return.</li></ol>";
    var offers = [];
    if (v.enps) offers.push("<li><b>Employer NPS.</b> What your employer pays into your NPS comes off your taxable income up to 14% of basic pay and DA in the new regime, and 10% in the old (14% for government staff). " +
      "Decide the amount with payroll early in the year. The money is locked in until retirement. " + link("employer-nps-calculator", "Employer NPS calculator") + ".</li>");
    if (v.meal) offers.push("<li><b>Meal card.</b> Meal vouchers usable only at places that sell food are tax-free up to ₹200 a meal, in both regimes. Opt in with payroll and use the card only for food.</li>");
    if (v.lta) offers.push("<li><b>LTA.</b> The fare for trips within India while on leave, for you and your family, is tax-free twice in each four-year block, in the old regime only. Keep tickets and boarding passes and hand them in with your proofs.</li>");
    if (v.car) offers.push("<li><b>Car lease through salary.</b> You are taxed on a fixed perquisite value set by the rules, not on the lease rental. Ask payroll how it is shown on your payslip. " +
      link("company-car-perquisite-calculator", "Company car perquisite calculator") + ".</li>");
    if (offers.length) H += "<p><b>What " + (co ? esc(co) : "your company") + " offers</b></p><ul>" + offers.join("") + "</ul>";
    else H += "<p>Ask HR which benefits your salary structure offers, such as employer NPS, meal cards, LTA or a car lease.</p>";

    H += "<h3>Documents checklist</h3><ul class=\"pt-ck\">" +
      "<li>PAN and Aadhaar, with PAN linked to Aadhaar</li>" +
      "<li>Rent agreement and rent receipts, or bank records of rent paid; landlord’s PAN if rent is above ₹1 lakh a year (old regime, if you claim HRA)</li>" +
      "<li>80C payments: PF, PPF, ELSS, life insurance premium, tuition fees, tax-saver FD (old regime)</li>" +
      "<li>Health insurance premium receipts for you, your family and parents (80D, old regime)</li>" +
      "<li>Home loan interest certificate from the lender (old regime)</li>" +
      "<li>NPS contribution statement for your own extra ₹50,000 (old regime)</li>" +
      (v.lta ? "<li>LTA: tickets, boarding passes or fare invoices for the trip</li>" : "") +
      "<li>If you joined mid-year: salary and TDS details from your previous employer</li>" +
      "<li>Donation receipts and education loan interest certificate, if you claim them (old regime)</li></ul>";

    var items = ((T.data() || {}).deadlines || []).filter(function (d) { return d.iso >= today; }).slice(0, 5);
    var rowsD = [];
    if (v.declare) rowsD.push([v.declare, "Choose your regime and make your declarations (set by " + (co ? esc(co) : "your employer") + ")"]);
    if (v.proofs) rowsD.push([v.proofs, "Last day to submit proofs to payroll (set by " + (co ? esc(co) : "your employer") + ")"]);
    items.forEach(function (d) { rowsD.push([d.iso, esc(d.t)]); });
    rowsD.sort(function (a, b) { return a[0] < b[0] ? -1 : a[0] > b[0] ? 1 : 0; });
    H += "<h3>Key dates</h3><table><thead><tr><th>Date</th><th>What</th></tr></thead><tbody>" +
      rowsD.map(function (r) { return "<tr><td>" + fmt(r[0]) + "</td><td>" + r[1] + "</td></tr>"; }).join("") + "</tbody></table>" +
      "<p>Government dates are from the " + link("calendar", "TaxBachat tax calendar") + ", which is updated when dates change.</p>";

    H += "<h3>Free tools to check your own numbers</h3><ul>" +
      "<li>" + link("old-vs-new", "Old vs new regime calculator") + "</li>" +
      "<li>" + link("hra-calculator", "HRA calculator") + "</li>" +
      "<li>" + link("in-hand-salary-calculator", "In-hand salary calculator") + "</li>" +
      "<li>" + link("documents-checklist", "Documents checklist") + "</li>" +
      "<li>" + link("form-16-reader", "Form 130 (Form 16) reader") + "</li>" +
      "<li>" + link("salary-simulator", "Salary tax-saving simulator") + "</li></ul>";

    H += '<p class="pt-foot">Information, not advice. This briefing explains the rules for tax year 2026-27 in general terms. Your tax depends on your own income and ' +
      "the proofs you give, so check with HR, the Income Tax Department or a chartered accountant before you decide. The examples are illustrations, not a figure for any one person. " +
      "Made with the free tools at " + esc((TB.site || "").replace(/^https?:\/\//, "")) + "/. No employee data was used.</p>";
    return H;
  };

  TB.tool({
    calc: function (v) {
      var H = PT.brief(v), X = PT.examples();
      return {
        verdict: "Your briefing is ready: " + (v.company ? esc(v.company) : "your company"),
        sub: "Press Print, then choose Save as PDF or print on A4. Check the dates and wording first.",
        html: '<div class="pt-brief" id="pt-brief">' + H + "</div>",
        n: { new8: X[0].newTax, old8: X[0].oldTax, need8: X[0].need, new15: X[1].newTax, old15: X[1].oldTax, need15: X[1].need,
          new30: X[2].newTax, old30: X[2].oldTax, need30: X[2].need },
        text: "Employee tax briefing for " + (v.company || "our company") + ", tax year 2026-27."
      };
    }
  });
})();
