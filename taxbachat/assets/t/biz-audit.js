/* Tax audit checker: does section 63 of the Income-tax Act, 2025 (the old 44AB) call for a tax audit in 2026-27?
   Turnover limits, the presumptive scheme's exemption (section 63(2)), declaring less than the presumptive profit
   (section 58(3)), the five-year rule (section 58(7) and (8)), F&O turnover, due dates and the fee for missing them. */
(function () {
  var T = TB.T, B = TB.biz;
  var KINDS = ["biz", "prof", "fo", "veh"];
  var pct = function (x) { return T.pct(x, Math.abs(x * 100 - Math.round(x * 100)) < 0.005 ? 0 : 2); };

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, KINDS.indexOf(v.kind) >= 0 ? v.kind : "biz"); },
    calc: function (v) {
      var K = KINDS.indexOf(v.kind) >= 0 ? v.kind : "biz";
      var turn = Math.max(0, v.turn || 0);
      if (!turn && !(K === "veh" && v.deemed)) return { empty: true, emptySub: K === "fo" ?
        "Enter your trading turnover for 2026-27: the total of the profit or loss on each trade, ignoring minus signs." :
        "Enter your turnover or gross receipts for 2026-27." };
      var prof = K === "prof", biz = K === "biz" || K === "fo";
      var cash = K === "fo" ? 0 : Math.min(turn, Math.max(0, v.cash || 0)), share = turn ? cash / turn : 0;
      var lowR = share <= 0.05, lowP = prof || v.cpay !== "high";
      var hasP = !!(v._given && v._given.profit), profit = +v.profit || 0;
      var regime = v.regime === "old" ? "old" : "new", age = +v.age || 0, ex = B.basic(regime, age, true);
      var oth = Math.max(0, v.oth || 0);

      // Section 63(1): ₹1 crore of business turnover (₹10 crore with 5% or less cash both ways); ₹50 lakh for a profession.
      var lim = prof ? 5e6 : lowR && lowP ? 1e8 : 1e7, overT = turn > lim;
      // Section 58(2): the presumptive scheme's own limits, and the profit it takes.
      var scope, plim = 0, deemed;
      if (prof) { plim = lowR ? 75e5 : 5e6; scope = !!v.listed && turn <= plim; deemed = Math.round(turn * 0.5); }
      else if (biz) { plim = lowR ? 3e7 : 2e7; scope = turn <= plim; deemed = Math.round(0.06 * (turn - cash) + 0.08 * cash); }
      else { scope = true; deemed = Math.max(0, v.deemed || 0); }
      if (K === "veh" && !deemed) return { empty: true, emptySub: "Enter the presumptive profit for your vehicles: ₹1,000 a tonne a month for each heavy one, ₹7,500 a month for others. The presumptive tax calculator works it out." };
      if (!hasP) profit = deemed;
      var ti = oth + Math.max(0, profit), lower = scope && profit < deemed, aboveEx = ti > ex;

      // Levels: 2 needed, 1 probably needed (the law is read both ways), 0 not needed.
      var turnLevel = overT && !(scope && !lower) ? 2 : 0;
      var lowLevel = 0;
      if (lower && aboveEx) lowLevel = prof || K === "veh" || v.used ? 2 : 1;
      var level = Math.max(turnLevel, lowLevel);

      var what = prof ? "gross receipts" : "turnover", hints = [], notes = [];
      var reason = "";
      if (turnLevel) reason = "Your " + what + " of " + B.near(turn, lim) + " is over the " + T.lakh(lim) + " limit" +
        (!prof && !(lowR && lowP) ? ", which applies because more than 5% of your " + (lowR ? "payments" : "receipts") + " are in cash." : ".");
      else if (lowLevel === 2) reason = "You declare less than the presumptive " + T.money(deemed) + " and your total income of " + T.money(ti) +
        " is above the " + T.money(ex) + " basic exemption" + (v.used && biz ? ", after using the scheme in the last five years." : ".");
      else if (lowLevel === 1) reason = "Your " + what + " fits the presumptive scheme, you declare less than its " + T.money(deemed) +
        " and your total income of " + T.money(ti) + " is above the " + T.money(ex) + " basic exemption.";
      else if (scope && !lower) reason = hasP ? "You declare at least the presumptive profit of " + T.money(deemed) + ", so the scheme’s exemption applies." :
        "As long as you declare at least the presumptive profit of " + T.money(deemed) + ".";
      else if (lower) reason = "You declare less than the presumptive profit, but your total income of " + T.money(ti) + " is within the " + T.money(ex) + " basic exemption.";
      else reason = "Your " + what + " of " + T.lakh(turn) + " is within the " + T.lakh(lim) + " limit.";

      var verdict = level === 2 ? "Yes, you need a <em>tax audit</em>" : level === 1 ? "You <em>probably</em> need a tax audit" : "<em>No</em> tax audit needed";

      if (level === 1) hints.push("<b>The law is read two ways here.</b> Section 58(3) and the table in section 63 say that if your " + what +
        " fits the presumptive scheme and you declare less than its profit, with income above the basic exemption, you need books and an audit. Under the 1961 Act this applied only if you had used 44AD in the last five years, and some experts argue the turnover limits should still decide. Until it is clarified, the safe course is an audit, or declaring at least " +
        T.money(deemed) + ". Ask a CA.");
      if (prof && scope && !lower && turn > 5e6) hints.push("<b>Between ₹50 lakh and ₹75 lakh.</b> Declaring at least 50% under the presumptive scheme with cash at 5% or less is read as excusing the audit (section 63(2)), but some read the ₹50 lakh limit strictly. Confirm with a CA.");
      if (prof && !v.listed) hints.push("<b>Not a listed profession.</b> The 50% scheme isn’t open to you, so only the ₹50 lakh limit applies. Ask a CA whether the 6% or 8% business scheme can be used for your work.");
      if (biz && v.used && lower) hints.push("<b>The five-year rule.</b> Declaring less after using the scheme in any of the last five years also shuts you out of it for the next five years (section 58(7)).");
      if (K === "fo") notes.push("F&O turnover is the total of the profit or loss on each trade, ignoring minus signs. File by the due date to carry a loss forward.");
      if (!hasP && scope) notes.push("Enter the profit you will declare to check the lower-profit rule; until then the presumptive " + T.money(deemed) + " is assumed.");

      var was = function (iso) { return B.gone(iso) ? " was due" : " due"; };
      var rows = level ? [["Audit report (Form 26)" + was("2027-09-30"), "30 September 2027"], ["Return" + was("2027-10-31"), "31 October 2027"],
        ["Fee if the report is up to a month late", 75000], ["Fee after that", 150000]] :
        [["Return" + was("2027-08-31"), "31 August 2027"], ["Books of account", lower ? "Needed for what you declare" : scope ? "Not needed on the presumptive scheme" : "Check section 62’s limits"]];

      var table = { head: ["Test", "You", "Rule", "Result"], rows: [
        [prof ? "Gross receipts" : "Turnover", turn, "Audit above " + T.lakh(lim), overT ? "Over" : "Within"],
        K === "fo" ? null : ["Cash received", pct(share), "At most 5%", lowR ? "Within" : "Over"],
        biz && K !== "fo" ? ["Cash paid", lowP ? "5% or less" : "Over 5%", "At most 5%", lowP ? "Within" : "Over"] : null,
        [K === "veh" ? "Presumptive scheme" : "Presumptive scheme limit", K === "veh" ? "Up to 10 vehicles" : turn, K === "veh" ? "No turnover limit" : (prof && !v.listed ? "Listed professions only" : "Up to " + T.lakh(plim)), scope ? "You fit it" : "Outside it"],
        scope ? ["Profit you declare", profit, "At least " + T.money(deemed), lower ? "Below it" : "At least that"] : null,
        lower ? ["Total income", ti, "Exempt up to " + T.money(ex), aboveEx ? "Above it" : "Within it"] : null
      ].filter(Boolean).map(function (r) { return r; }) };

      var work = [[prof ? "Gross receipts" : "Turnover", K === "fo" ? "Profit or loss on each trade, signs ignored" : "Cash is " + pct(share) + " of it", turn],
        ["Audit limit", prof ? "₹50 lakh for a profession" : lowR && lowP ? "₹10 crore: cash receipts and payments each 5% or less" : "₹1 crore: more than 5% in cash", lim]];
      if (scope) work.push(["Presumptive profit", prof ? "50% of receipts" : K === "veh" ? "From your vehicles" : "6% of receipts by bank or UPI, 8% of cash", deemed]);
      else work.push(["Presumptive scheme", prof && !v.listed ? "Not a listed profession" : "Over its " + T.lakh(plim) + " limit", ""]);
      if (scope) work.push(["Profit you declare", lower ? "Below the presumptive profit" : "At least the presumptive profit: section 63(2) excuses the audit", profit]);
      if (lower) work.push(["Total income", "Other income plus any profit, against the " + T.money(ex) + " basic exemption", ti]);
      work.push(["Result", T.strip(verdict), ""]);

      return {
        verdict: verdict,
        sub: reason,
        rows: rows,
        table: table,
        hint: hints.join(" "),
        notes: notes.concat([level ? "The audit is by a chartered accountant in practice, filed on the e-filing portal before your return." :
          (B.gone("2027-08-31") ? "A return for a business or profession without an audit was due by 31 August 2027; " + B.LATE + "." : "A return for a business or profession without an audit is due by 31 August 2027.")]),
        work: work,
        n: { audit: level, over: overT ? 1 : 0, scope: scope ? 1 : 0, deemed: deemed, ti: ti, limit: lim },
        share: (level === 2 ? "I need a tax audit for 2026-27." : level === 1 ? "I probably need a tax audit for 2026-27." : "I don’t need a tax audit for 2026-27.") + " " + T.strip(reason),
        csv: [["Test", "You", "Rule", "Result"]].concat(table.rows.map(function (r) { return r.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }))
      };
    }
  });
})();
