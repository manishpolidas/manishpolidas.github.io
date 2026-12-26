/* Creator tax kit. Income-tax Act, 2025: ad revenue, brand fees, free products (section 26(2)(f)) and affiliate income
   as business income; depreciation at the Appendix I rate, half if used under 180 days (section 33(4)); running costs
   (section 34(1)); the 6%/8% scheme (section 58(2) Table Sl. No. 1, profit the higher of that and actual), open to a
   resident who earns no commission (58(11)(a)(iv): affiliate income may be commission, so the scheme is flagged, not
   offered, when there is any); TDS on a business benefit (section 393(1) Table Sl. No. 8(iv), rate and limit from the
   TDS rate finder's row, page data); foreign tax credit (sections 159 and 160, rule 76), an estimate. Tax:
   TB.tax.compute in both regimes; audit test: TB.auditRule; instalments: TB.biz.advance; GST limit: TB.gstb.regLimit.
   See tools/creator_tax_kit.py for the quotes and what is hedged. */
(function () {
  var T = TB.T, B = TB.biz, G = TB.gstb, M = T.money, D = T.data() || {};
  var R = Math.round, FY = String(D.fy || "2026-27");
  var EQ = {}; (D.equip || []).forEach(function (e) { EQ[e.k] = e; });
  var BEN = D.ben || { rate: 0, thr: 0, sec: "", old: "" };
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var li = function (xs) { return "<ul class=\"ctk-l\">" + xs.filter(Boolean).map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };

  TB.tool({
    calc: function (v) {
      var res = v.res !== "nr", age = +v.age || 0, sal = n0(v.sal), oth = n0(v.oth);
      var ads = n0(v.ads), fwt = n0(v.fwt), brand = n0(v.brand), brandab = n0(v.brandab), barter = n0(v.barter), aff = n0(v.aff);
      var gross = ads + brand + brandab + barter + aff;
      if (!gross) return { empty: true, emptySub: "Enter what your channel earned: ad revenue, brand deals, free products or affiliate income." };
      var cash = Math.min(gross, n0(v.cash)), tds = n0(v.tds);
      // A non-resident is taxed here only on income from India: foreign ad revenue and foreign brand fees are left out.
      var taxed = res ? gross : brand + barter + aff;
      var eqk = EQ[v.eqk] || EQ.comp40 || { rate: 0, name: "" }, r = (eqk.rate || 0) / 100;
      var half = v.eqh === "half", depNew = R(n0(v.eq) * r * (half ? (D.half || 50) / 100 : 1)), depOld = R(n0(v.eqold) * r);
      var dep = depNew + depOld, run = n0(v.run), actual = taxed - dep - run;

      var taxOf = function (profit) {
        var o = { year: FY, age: age, resident: res, salary: sal, other: oth + Math.max(0, profit), dedOld: 0, dedNew: 0 };
        var nw = TB.tax.compute(Object.assign({ regime: "new" }, o)), od = TB.tax.compute(Object.assign({ regime: "old" }, o));
        return od.total < nw.total ? { total: od.total, rg: "old" } : { total: nw.total, rg: "new" };
      };
      // Section 58(2) Sl. No. 1: 6% of receipts by bank or online, 8% of the rest (cash; free products, not received by bank).
      var AR = TB.auditRule({ kind: "biz", turnover: gross, cash: Math.min(gross, cash + barter) });
      var deemed = AR.deemed, open = res && AR.scope, affBlock = aff > 0, pres = open && !affBlock;
      var A = taxOf(actual), P = open ? taxOf(Math.max(deemed, actual)) : null, none = taxOf(0);
      var ti = sal + oth + Math.max(0, actual), basic = B.basic(A.rg, age, res);
      var AR2 = TB.auditRule({ kind: "biz", turnover: gross, cash: Math.min(gross, cash + barter), profit: actual, ti: ti, basic: basic });
      var C = pres ? P : A, profit = pres ? Math.max(deemed, actual) : Math.max(0, actual), tax = C.total;

      // Foreign tax credit (rule 76): the lower of the tax paid abroad and the Indian tax on that income (an estimate:
      // the tax times the ad revenue's share of total income).
      var adsInc = res && gross ? profit * ads / gross : 0, totInc = sal + oth + profit;
      var ftc = res && fwt ? Math.min(fwt, R(totInc ? tax * adsInc / totInc : 0)) : 0;
      var due = Math.max(0, tax - tds - ftc), refund = Math.max(0, tds + ftc - tax);
      var plan = B.advance(due, pres);

      var GL = G.regLimit("services", v.state), glim = GL.limit, reg = !!v.gstreg;
      var notes = [], pos = [], fileL = [], warn = [];
      if (!res) notes.push("Non-resident: ad revenue and brand fees from abroad, earned and received outside India, are generally not taxed in India and are left out here; the presumptive scheme is for residents only. Check your status with the " + a("residential-status-calculator", "residential status calculator") + ".");
      if (actual < 0) notes.push("Your costs and depreciation are more than your income: a business loss of " + M(-actual) + ". It can be carried forward only if you file by the due date" + (pres ? "; declaring it instead of the scheme's profit needs books of account" : "") + ".");
      if (affBlock && open) warn.push("<b>Affiliate income and the 6% scheme.</b> Section 58(11)(a)(iv) shuts the presumptive scheme to anyone who earns income in the nature of commission or brokerage. Affiliate income may be read as commission, so this kit taxes your actual profit and does not offer the scheme. Ask a CA if your affiliate terms are a sale or a commission.");
      if (barter > 0) warn.push("<b>Free products.</b> Their value is your income (section 26(2)(f)). A brand that gives you benefits worth more than " + M(BEN.thr) + " in the year must see tax of " + T.pct(BEN.rate) + " of their value paid before handing them over (section " + BEN.sec + ", old " + BEN.old + "); that TDS shows in your AIS and counts as tax paid by you.");
      if (!reg) {
        if (gross > glim) warn.push("<b>GST registration.</b> Your receipts of " + B.near(gross, glim) + " are over the limit of " + B.lim(glim) + (v.state ? "" : " (pick your state: some have a lower limit)") + ", counting money from abroad (CGST Act section 22). See the " + a("gst-registration-checker", "GST registration checker") + ".");
        else if (gross > 0.9 * glim) warn.push("<b>Close to the GST registration limit</b> of " + B.lim(glim) + ": receipts of " + B.near(gross, glim) + ", counting money from abroad.");
      }

      var route = pres ? "the presumptive scheme: the higher of 6% and 8% of receipts and your actual profit, " + M(profit) : "your actual profit, " + M(Math.max(0, actual));
      pos.push("<b>Income:</b> business income of " + M(profit) + ", on " + route + ". Receipts of " + M(gross) + (res ? "" : " (" + M(taxed) + " taxed in India)") + "; depreciation " + M(dep) + " and running costs " + M(run) + " taken off for actual profit.");
      if (open && !affBlock) pos.push("Declaring actual profit instead would " + (A.total < P.total ? "save " + M(P.total - A.total) + " of tax but needs books of account" + (AR2.level ? ", and " + (AR2.level === 2 ? "a tax audit" : "probably a tax audit") + " as it is below the scheme's profit" : "") : "not lower the tax") + ".");
      pos.push("<b>Tax:</b> " + M(tax) + " in the " + C.rg + " regime" + (sal || oth ? ", of which your channel adds " + M(Math.max(0, tax - none.total)) : "") + ". TDS " + M(tds) + (ftc ? ", foreign tax credit about " + M(ftc) : "") + ". " + (due ? "Still to pay: " + M(due) + "." : refund ? "Refund due: about " + M(refund) + "." : "Nothing more to pay."));
      if (plan.length) pos.push("<b>Advance tax:</b> " + plan.map(function (p) { return p[0] + " " + M(p[2]); }).join("; ") + (pres ? " (under the scheme all of it by 15 March, section 408(2))." : ", running totals (section 408)."));
      else pos.push("<b>Advance tax:</b> none, as what is left to pay is under ₹10,000.");
      pos.push("<b>GST:</b> " + (reg ? "registered: charge GST on Indian brand deals; work for clients abroad may be an export under LUT if it meets the IGST Act's conditions (check with a GST practitioner)." : gross > glim ? "registration needed: see the warning above." : "not needed yet on these receipts."));

      fileL.push((pres ? "ITR-4 if you meet its conditions, else ITR-3" : "ITR-3") + ", with the channel as business income: see " + a("which-itr-form", "which ITR form") + ".");
      if (ftc || fwt) fileL.push("Form No. 44 (old Form 67) for the foreign tax credit, before you file (rule 76), and the foreign income schedules: " + a("foreign-tax-credit-calculator", "foreign tax credit calculator") + ".");
      if (ads || brandab) fileL.push("Keep the bank's inward remittance advice (FIRC or FIRA) for each foreign payment, and the platform's payment reports: " + a("foreign-income-rupee-converter", "foreign income rupee converter") + ".");
      fileL.push("Match brands' TDS and any foreign payments with your AIS before filing: " + a("ais-matcher", "AIS matcher") + ".");
      if (dep) fileL.push("Gear: " + a("business-capex-tax-calculator", "business capex tax calculator") + " for depreciation over the years.");
      fileL.push("Track each payment and what to keep aside: " + a("freelancer-tax-set-aside", "tax set-aside ledger") + "; log advance tax on the " + a("advance-tax-payment-log", "advance tax payment log") + ".");

      var html = (warn.length ? li(warn) : "") + "<p><b>Your position</b></p>" + li(pos) + "<p><b>What to file and keep</b></p>" + li(fileL);
      var n = { gross: gross, taxed: taxed, dep: dep, actual: actual, deemed: deemed, open: open ? 1 : 0, pres: pres ? 1 : 0,
        profit: profit, taxA: A.total, taxP: P ? P.total : 0, tax: tax, ftc: ftc, due: due, refund: refund, glim: glim,
        gstOver: !reg && gross > glim ? 1 : 0, inst: plan.length };
      return {
        verdict: due ? "Tax to pay: <em>" + M(due) + "</em>" : refund ? "Refund due: <em>" + M(refund) + "</em>" : "<em>Nothing more</em> to pay",
        sub: "Tax of " + M(tax) + " on " + (pres ? "presumptive" : "actual") + " profit of " + M(profit) + " from " + M(gross) + " of receipts, less TDS" + (ftc ? " and foreign tax credit" : "") + ".",
        rows: [
          ["Receipts", gross],
          ["Depreciation on gear", dep],
          ["Running costs", run],
          ["Actual profit", actual],
          open ? ["Presumptive profit (6% and 8%)", deemed] : null,
          ["Profit taxed", profit],
          ["Income tax for the year", tax],
          ["TDS", tds],
          ftc ? ["Foreign tax credit (estimate)", ftc] : null,
          due ? ["Still to pay", due] : ["Refund", refund]
        ],
        html: html,
        work: [
          ["Depreciation", eqk.name + " at " + (eqk.rate || 0) + "%" + (half ? ", half on this year's buy" : ""), dep],
          ["Actual profit", "Receipts taxed in India less depreciation and running costs", actual],
          ["Presumptive profit", "6% of receipts by bank, 8% of cash and free products", deemed],
          ["Foreign tax credit", "Lower of tax withheld abroad and the Indian tax on that share of income", ftc]
        ],
        notes: notes,
        hint: "Information, not advice. Nothing you enter leaves this browser.",
        n: n
      };
    }
  });
})();
