/* Health insurance (80D, now section 126): premiums for you, your spouse and children, and for your parents, the
   ₹5,000 preventive check-up inside those limits, medical bills of an uninsured senior, multi-year premiums spread
   over the years of cover, and the tax saved in the old regime. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L;

  TB.tool({
    calc: function (v) {
      var yS = Math.max(1, +v.yself || 1), yP = Math.max(1, +v.ypar || 1);
      var any = v.pself || v.cself || v.bself || v.ppar || v.cpar || v.bpar;
      if (!any) return { empty: true, emptySub: "Enter a premium, a check-up bill or the medical bills of an uninsured senior, for you or your parents." };
      var limS = v.selfsr ? L.d80Senior : L.d80, limP = v.parsr ? L.d80Senior : L.d80;
      var premS = v.pself / yS, premP = v.ppar / yP;
      var billS = v.selfsr ? v.bself : 0, billP = v.parsr ? v.bpar : 0;
      var ignored = (!v.selfsr && v.bself) || (!v.parsr && v.bpar);

      var baseS = Math.min(limS, premS + billS), baseP = Math.min(limP, premP + billP);
      // The ₹5,000 check-up is one limit for everyone together and sits inside the two limits above.
      var cS = Math.min(v.cself, L.checkup, limS - baseS);
      var cP = Math.min(v.cpar, L.checkup - cS, limP - baseP);
      cS = Math.max(0, cS); cP = Math.max(0, cP);
      var dS = baseS + cS, dP = baseP + cP, D = dS + dP;
      var spare = (limS - dS) + (limP - dP);
      var rawS = premS + billS + v.cself, rawP = premP + billP + v.cpar;
      var lostS = Math.max(0, rawS - dS), lostP = Math.max(0, rawP - dP);

      var res = { empty: false };
      var tax = null;
      if (v.inc) {
        tax = TB.care.save(v.inc, D, v.age);
      }
      var verdict = D ? "Your 80D deduction: <em>" + M(R(D)) + "</em>" : "Nothing counts under 80D yet";
      var sub = tax ? "That saves you about " + M(tax.saved) + " in the old regime. The new regime has no health insurance deduction." :
        "Enter your income to see the tax it saves. It counts in the old regime only.";
      var hint = "";
      if (ignored) hint = "<b>Medical bills count only for a senior citizen with no health insurance.</b> Tick “60 or older” for that group if it applies; otherwise the bills are left out.";
      else if (lostS + lostP > 0) hint = "<b>Over the limit.</b> " + M(R(lostS + lostP)) + " of what you entered is above the 80D limits and earns no deduction.";
      else if (spare > 0 && D) hint = "<b>Room left.</b> You can still claim " + M(R(spare)) + " more under 80D: " + M(R(limS - dS)) + " for you and your family and " + M(R(limP - dP)) + " for your parents.";
      if (tax && tax.saved === 0 && D) hint += " Your income is too low for the deduction to cut your tax in the old regime.";

      var work = [
        ["Limit for you, your spouse and children", v.selfsr ? M(L.d80Senior) + " because you or your spouse is 60 or older" : M(L.d80) + ": nobody covered is 60 or older", limS],
        ["Premium counted this year", yS > 1 ? M(v.pself) + " spread over " + yS + " years" : "Paid by card, UPI, net banking or cheque", R(premS)]
      ];
      if (billS) work.push(["Medical bills of an uninsured senior", "In place of a premium", billS]);
      if (v.cself) work.push(["Preventive check-up counted", "Up to " + M(L.checkup) + " for the whole family, inside the limit", R(cS)]);
      work.push(["Deduction for you and your family", "The smaller of what you spent and the limit", R(dS)]);
      work.push(["Limit for your parents", v.parsr ? M(L.d80Senior) + " because a parent is 60 or older" : M(L.d80) + ": neither parent is 60 or older", limP]);
      work.push(["Premium counted this year", yP > 1 ? M(v.ppar) + " spread over " + yP + " years" : "", R(premP)]);
      if (billP) work.push(["Medical bills of an uninsured senior parent", "In place of a premium", billP]);
      if (v.cpar) work.push(["Preventive check-up counted", "What is left of the " + M(L.checkup) + " after yours", R(cP)]);
      work.push(["Deduction for your parents", "The smaller of what you spent and the limit", R(dP)]);
      work.push(["Total 80D deduction", "", R(D)]);
      if (tax) {
        work.push(["Your tax without it", "Old regime on " + M(v.inc), tax.before]);
        work.push(["Your tax with it", "Old regime on " + M(Math.max(0, v.inc - D)), tax.after]);
        work.push(["Tax saved", "", tax.saved]);
      }

      return {
        verdict: verdict, sub: sub,
        cmp: [{ label: "You and family", value: R(dS), rows: [["Limit", limS]] }, { label: "Your parents", value: R(dP), rows: [["Limit", limP]] }],
        rows: [["Total deduction", R(D)], tax ? ["Tax saved", tax.saved] : null, ["Room still left", R(spare)]],
        hint: hint, work: work,
        notes: [(v.pself && v.bself) || (v.ppar && v.bpar) ? "Medical bills count only for a senior with no health insurance. If the same person has a policy, only the premium counts." : "",
          "Premiums count only if paid by a mode other than cash. Only the preventive check-up can be paid in cash.",
          "A senior is 60 or older at any time in the year and resident in India. Parents-in-law don’t count for you; your spouse claims for their own parents."].filter(Boolean),
        n: { dS: R(dS), dP: R(dP), ded: R(D), saved: tax ? tax.saved : 0, cS: R(cS), cP: R(cP), spare: R(spare), tax0: tax ? tax.before : 0, tax1: tax ? tax.after : 0 },
        share: "My health insurance deduction under 80D: " + M(R(D)) + (tax ? ", saving " + M(tax.saved) + " in tax." : "."),
        csv: [["Item", "Amount"], ["You and family", R(dS)], ["Parents", R(dP)], ["Total 80D", R(D)], ["Tax saved", tax ? tax.saved : 0]]
      };
    }
  });
})();
