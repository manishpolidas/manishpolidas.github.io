/* Tax notice risk checker: lists the common triggers that apply to the facts entered. Not a prediction. */
(function () {
  var T = TB.T, M = T.money, LIM = TB.tax.L;
  var heads = [["sal", "Salary", "salary"], ["int", "Interest", "interest"], ["div", "Dividends", "dividends"],
    ["rent", "Rent", "rent"], ["cg", "Capital gains", "capital gains"], ["biz", "Business receipts", "business receipts"]];
  var L = ["", "Low", "Medium", "High"], K = ["", "low", "med", "high"];
  var a = function (s) { return "<a href=\"../" + s + "/\">"; };

  TB.tool({
    calc: function (v) {
      var g = v._given || {}, F = [];
      var add = function (id, lvl, title, why, next) { F.push({ id: id, lvl: lvl, title: title, why: why, next: next || "" }); };
      var any = Object.keys(g).some(function (k) { return g[k]; }) ||
        ["proof", "lpan", "g_cash", "g_unv", "fa", "fa_sched", "iea", "late", "prior", "std2"].some(function (k) { return v[k]; });
      if (!any) return { empty: true, emptySub: "Enter your planned income to start." };
      var plan = v.p_sal + v.p_int + v.p_div + v.p_rent + v.p_cg + v.p_biz;
      var old = v.regime === "old";

      heads.forEach(function (h) {
        var p = v["p_" + h[0]], s = v["a_" + h[0]];
        if (!g["a_" + h[0]] || !s) return;
        var gap = s - p;
        if (gap <= Math.max(1000, 0.01 * s)) return;
        var pc = gap / s, lvl = (p === 0 || (gap >= 10000 && pc >= 0.1)) ? 3 : 2;
        var why = "Your AIS shows " + M(s) + " of " + h[2] + " and you plan to report " + M(p) + ": " + M(gap) + " lower (" + T.pct(pc, 0) + "). " +
          "The department matches the return against the AIS and can adjust the income.";
        if (h[0] === "int" && p === 0) why = "Your AIS shows " + M(s) + " of interest and you report none. Banks report interest, so this one is matched automatically.";
        if (h[0] === "cg" && p === 0) why = "Your AIS shows " + M(s) + " of share, fund or property sales and you report no capital gains. Sales are reported by brokers and registrars.";
        add("h_" + h[0], lvl, h[1] + " lower than AIS", why,
          "Add it, or give feedback on the AIS entry if it is wrong. " + a("check-ais-and-form-26as") + "Checking AIS</a>.");
      });

      if (g.t_26as && v.t_claim - v.t_26as > 100) {
        var ex = v.t_claim - v.t_26as;
        add("tds", ex >= 1000 ? 3 : 2, "TDS claimed above Form 26AS",
          "You claim " + M(v.t_claim) + " but Form 26AS shows " + M(v.t_26as) + ": " + M(ex) + " more. Credit is allowed only for tax that shows against your PAN.",
          "Ask the deductor to file a correction, or claim only what shows. " + a("tds-reconciliation") + "TDS reconciliation</a>.");
      }

      var nonNew = v.d80c + v.d80d + v.d_home + v.d80g + v.d80e + v.d_oth + v.hra;
      if (!old && nonNew > 0)
        add("newreg", 3, "Old-regime claims in the new regime", "You entered " + M(nonNew) + " of deductions or HRA but chose the new regime, which allows almost none of them. The return will be adjusted.",
          "Switch to the old regime if it is cheaper, or drop the claims.");
      var claimed = v.d80c + v.d80d + v.d_home + v.d80g + v.d80e + v.d_oth;
      if (old && g.f16 && claimed > v.f16) {
        var xs = claimed - v.f16;
        if (v.proof) add("ded", 1, "Deductions above Form 16, with proof", "You claim " + M(xs) + " more than Form 16 shows. That is fine with proof.", "Keep receipts and certificates for several years.");
        else add("ded", xs >= 50000 ? 3 : 2, "Deductions above Form 16 with no proof", "You claim " + M(xs) + " more than Form 16 shows and have no proof ready. Claims made only in the return are the ones asked about.", "Collect the receipts, or claim only what you can prove.");
      }
      if (old && v.hra > 0 && v.rent > 100000 && !v.lpan)
        add("lpan", 3, "HRA with rent over ₹1 lakh and no landlord PAN", "Rent of " + M(v.rent) + " a year needs the landlord’s PAN. Without it the HRA claim is easily questioned.",
          "Get the PAN, or a declaration from the landlord if there is none. Check the rule on the HRA page.");
      if (v.g_cash) add("g_cash", 3, "80G donation paid in cash over ₹2,000", "A cash gift above ₹2,000 gets no deduction.", "Leave that gift out of the claim.");
      if (v.g_unv && v.d80g > 0) add("g_unv", 2, "Donations to bodies not checked for 80G", "A gift to a body without 80G approval, or one not reported under your PAN, can be disallowed.", "Check the charity’s registration and ask for its certificate.");

      // Claims above what the rules allow at all
      if (v.d80c > LIM.c80)
        add("c80", 3, "80C claimed above " + T.lakh(LIM.c80), "You entered " + M(v.d80c) + " under 80C, and the limit is " + T.lakh(LIM.c80) + " a year in total. The extra " + M(v.d80c - LIM.c80) + " will not be allowed.", "Claim up to " + T.lakh(LIM.c80) + ". NPS (80CCD(1B)) and health insurance (80D) have their own limits.");
      var d80max = 2 * LIM.d80Senior;
      if (old && v.d80d > LIM.d80Senior)
        add("d80d", v.d80d > d80max ? 3 : 2, "80D above the usual limits", "You entered " + M(v.d80d) + " under 80D. The limits are " + M(LIM.d80) + " for you and " + M(LIM.d80) + " for parents, or " + M(LIM.d80Senior) + " each where that person is a senior citizen, so " + (v.d80d > d80max ? "more than " + T.lakh(d80max) + " is not allowed." : "this fits only if you or a parent is a senior citizen. Check with your policy papers."), "Claim only the premium you can show, within the limit for each person.");
      if (old && v.hra > 0 && ((g.rent && v.hra > v.rent) || (g.p_sal && v.p_sal > 0 && v.hra > v.p_sal) || (g.p_sal && v.p_sal > 0 && v.rent > v.p_sal)))
        add("hra", 3, "HRA or rent looks too high", v.hra > v.rent && g.rent ? "You claim " + M(v.hra) + " of HRA against rent of " + M(v.rent) + ". HRA exemption cannot be more than the rent you actually pay, and is limited by your pay." : "HRA or rent above your salary of " + M(v.p_sal) + " is not possible to justify.", "Check the figures against your rent receipts and payslips. The HRA page shows the three-way limit.");

      var tds = v.t_claim;
      if (g.refund && v.refund > 0 && tds > 0 && v.refund > tds)
        add("refund", 3, "Refund larger than the TDS claimed", "Your refund of " + M(v.refund) + " is more than the " + M(tds) + " of TDS you claim. A refund cannot exceed the tax you have paid, so check your figures. It can be right only if you also paid advance or self-assessment tax.", "Re-check the TDS and any advance tax in Form 26AS and your challans. " + a("refund-estimator") + "Refund estimator</a>.");
      else if (g.refund && v.refund >= 50000 && v.refund >= 0.5 * tds) {
        var big = v.refund >= 100000 && v.refund >= 0.8 * tds;
        add("refund", big ? 3 : 2, "Large refund against TDS", "Your refund of " + M(v.refund) + " is " + (tds ? T.pct(v.refund / tds, 0) + " of the " + M(tds) + " TDS" : "large with no TDS claimed") + ". Big refunds are looked at more closely before they are paid.",
          "Be ready to show the claims behind it. " + a("refund-estimator") + "Refund estimator</a>.");
      }

      var tx = [["x_cash", "cash deposits", 1e6], ["x_prop", "property", 45e5], ["x_forex", "foreign travel or remittance", 1e6], ["x_card", "credit-card spend", 1e6], ["x_inv", "share and fund purchases", 1e6]], hv = [], sum = 0;
      tx.forEach(function (t) { if (v[t[0]] >= t[2]) { hv.push(t[1] + " " + M(v[t[0]])); sum += v[t[0]]; } });
      if (hv.length) add("hv", sum > plan ? 3 : 2, "Big transactions", "These are reported to the department: " + hv.join(", ") + (sum > plan ? ". Together they are more than the " + M(plan) + " of income and business receipts you plan to report." : ". Your reported figure of " + M(plan) + " covers them."),
        "Be ready to say where the money came from (savings, sale, loan, gift).");

      if (v.fa && !v.fa_sched) add("fa", 3, "Foreign assets without Schedule FA", "Foreign assets or income must be disclosed in Schedule FA even when no tax is due. Leaving it out can bring a notice and a penalty.", "Fill it in. " + a("schedule-fa-helper") + "Schedule FA helper</a>.");
      if (v.p_biz > 0 && old && !v.iea) add("iea", 3, "Old regime for business income without choosing it in the return", "A person with business income is in the new regime unless they chose the old regime in a return filed by the due date (Form 10-IEA under the old rules; under rule 136 of the 2026 Rules the choice is made in the return itself). The old-regime claims can be refused.", "Check that your return, filed by the due date, makes the choice. If not, plan on the new regime.");
      if (v.late) add("late", 1, "Filing after the due date", "A late return pays a fee and interest, and some benefits, such as carrying forward a loss, may be lost.", "See " + a("late-filing-fee-calculator") + "late filing fee</a> and the " + a("updated-return") + "updated return</a>.");
      if (v.prior) add("prior", 2, "Earlier notice or demand not closed", "An open demand can be set off against this year’s refund, and the file may be looked at again.", "Close it first. " + a("reply-to-a-mismatch-notice") + "Replying to a notice</a>.");
      if (v.emp >= 2) {
        if (v.std2) add("emp", 3, "Two employers: standard deduction or rebate counted twice", "The standard deduction is allowed once, and the rebate once, on your total income.", "Combine both salaries first. " + a("two-employers-tax-calculator") + "Two employers calculator</a>.");
        else add("emp", 1, "Two employers", "Each employer deducts tax as if it paid you alone, so tax is often short. Add both Form 16s together.", a("two-employers-tax-calculator") + "Two employers calculator</a>.");
      }

      var n = { high: 0, med: 0, low: 0 }, lv = {};
      ["c80", "d80d", "hra", "h_sal", "h_int", "h_div", "h_rent", "h_cg", "h_biz", "tds", "newreg", "ded", "lpan", "g_cash", "g_unv", "refund", "hv", "fa", "iea", "late", "prior", "emp"].forEach(function (k) { lv["l_" + k] = 0; });
      F.forEach(function (f) { n[K[f.lvl]]++; lv["l_" + f.id] = f.lvl; });
      F.sort(function (x, y) { return y.lvl - x.lvl; });
      var vd = F.length ? "<em>" + n.high + " High, " + n.med + " Medium, " + n.low + " Low</em>" : "<em>No common triggers</em> found in what you entered";
      var html = F.map(function (f) {
        return "<div class=\"nr-f nr-" + f.lvl + "\"><p><span class=\"nr-l\">" + L[f.lvl] + "</span><b>" + f.title + "</b></p><p>" + f.why + "</p>" + (f.next ? "<p><b>Next:</b> " + f.next + "</p>" : "") + "</div>";
      }).join("");
      return {
        verdict: vd,
        sub: F.length ? "Common triggers for the facts you entered, most serious first. This is a count, not a chance of getting a notice." : "That is not a guarantee: the checks cover only what you entered. Compare each figure with your AIS.",
        html: html,
        hint: "Information, not advice. Verify each figure against your AIS and the e-filing portal before you file.",
        n: Object.assign({ total: F.length }, n, lv),
        text: "Notice risk check: " + n.high + " High, " + n.med + " Medium, " + n.low + " Low.\n" + F.map(function (f) { return L[f.lvl] + ": " + f.title; }).join("\n"),
        csv: [["Level", "Trigger", "Why"]].concat(F.map(function (f) { return [L[f.lvl], f.title, T.strip(f.why)]; }))
      };
    }
  });
})();
