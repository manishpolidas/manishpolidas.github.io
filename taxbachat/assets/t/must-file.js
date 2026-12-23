/* Must I file an ITR checker. Lists every filing trigger that applies. The basic exemption comes from TB.tax.slabsFor
   (the site's slab data). The money levels are the 1961 Act's seventh proviso to section 139(1) and Rule 12AB as reported;
   not confirmed for the 2025 Act (section 263) and Rules, 2026, so each is labelled. See tools/must_file.py, VERIFY.md row 35. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var REP = "<small>(reported threshold, check the e-filing portal)</small>";
  var AGE = { u60: 30, "60": 65, "80": 85 };

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      var any = ["inc", "dsav", "dcur", "elec", "trav", "tds", "turn", "prof"].some(function (k) { return g[k]; }) ||
        ["fa", "dir", "unl", "refund", "loss"].some(function (k) { return v[k]; });
      if (!any) return { empty: true, emptySub: "Enter your income or a fact about the year." };
      var res = v.res !== "nr", age = AGE[v.age] || 30, rg = v.regime === "old" ? "old" : "new";
      var s0 = TB.tax.slabsFor(rg, age, res)[0], ex = s0.rate === 0 ? s0.to : 0;
      var senior = res && age >= 60, tdsLvl = senior ? 50000 : 25000;
      var F = [], n = {};
      function add(id, tier, title, why) { F.push({ id: id, tier: tier, title: title, why: why }); n["t_" + id] = 1; }
      ["inc", "dsav", "dcur", "elec", "trav", "tds", "turn", "prof", "fa", "dir", "unl", "refund", "loss", "tdsback"].forEach(function (k) { n["t_" + k] = 0; });

      if (v.inc > ex) add("inc", "must", "Income above the basic exemption",
        "Your income before deductions, " + M(v.inc) + ", is above the basic exemption of " + M(ex) + " (" + rg + " regime, " +
        (res ? "resident" : "non-resident") + (rg === "old" && res && age >= 60 ? ", age " + (age >= 80 ? "80 or more" : "60 to 79") : "") +
        "). A rebate that makes the tax nil does not remove the duty to file.");
      if (v.dsav >= 5e6) add("dsav", "must", "Savings account deposits of ₹50 lakh or more", "You deposited " + M(v.dsav) + " in savings accounts. Level: ₹50 lakh or more in the year " + REP + ".");
      if (v.dcur > 1e7) add("dcur", "must", "Current account deposits above ₹1 crore", "You deposited " + M(v.dcur) + " in current accounts. Level: more than ₹1 crore in the year " + REP + ".");
      if (v.elec > 1e5) add("elec", "must", "Electricity bills above ₹1 lakh", "You paid " + M(v.elec) + " for electricity. Level: more than ₹1 lakh in the year " + REP + ".");
      if (v.trav > 2e5) add("trav", "must", "Foreign travel above ₹2 lakh", "You spent " + M(v.trav) + " on foreign travel, for yourself or another person. Level: more than ₹2 lakh " + REP + ".");
      if (v.tds >= tdsLvl) add("tds", "must", "TDS and TCS of " + M(tdsLvl) + " or more", "Tax of " + M(v.tds) + " was deducted or collected. Level: " + M(tdsLvl) +
        " or more" + (senior ? " for a resident aged 60 or more" : " (₹50,000 for a resident aged 60 or more)") + " " + REP + ".");
      if (v.turn > 6e6) add("turn", "must", "Business turnover above ₹60 lakh", "Your turnover was " + M(v.turn) + ". Level: more than ₹60 lakh " + REP + ".");
      if (v.prof > 1e6) add("prof", "must", "Professional receipts above ₹10 lakh", "Your gross receipts were " + M(v.prof) + ". Level: more than ₹10 lakh " + REP + ".");
      if (v.fa && res) add("fa", "must", "Foreign asset or signing authority", "A resident with an asset outside India, or signing authority for a foreign account, must file and fill Schedule FA, whatever the income " +
        "<small>(reported, check the e-filing portal; not ordinarily residents may be outside this)</small>. " + a("schedule-fa-helper", "Schedule FA helper") + ".");
      // ITR-1 bars confirmed on the e-filing portal's ITR applicability page (17 Dec 2026); the duty to file is not.
      var itr1 = " <b>You cannot use ITR-1 (the simplest form)</b>; see " + a("which-itr-form", "which ITR form") + " <small>(confirmed: e-filing portal, ITR applicability page)</small>.";
      if (v.fa && res) F[F.length - 1].why += itr1;
      n.itr1 = ((v.fa && res) || v.dir || v.unl) ? 1 : 0;
      if (v.dir) add("dir", "check", "Director of a company", "Worth checking: as far as this page can confirm, this alone does not make filing compulsory." + itr1 + " It also rules out ITR-4.");
      if (v.unl) add("unl", "check", "Unlisted equity shares", "Worth checking: as far as this page can confirm, this alone does not make filing compulsory." + itr1 + " It also rules out ITR-4.");
      if (v.refund) add("refund", "worth", "You want a refund", "Tax deducted comes back only through a return. " + a("refund-estimator", "Refund estimator") + " and " + a("claim-a-tds-refund", "claiming a TDS refund") + ".");
      else if (v.tds > 0 && !n.t_tds) add("tdsback", "worth", "Tax was deducted", "If more tax was deducted (" + M(v.tds) + ") than you owe, a return is the only way to get it back. " + a("refund-estimator", "Refund estimator") + ".");
      if (v.loss) add("loss", "worth", "A loss to carry forward", "A loss carries forward only in a return filed by the due date. " + a("loss-carry-forward-register", "Loss carry-forward register") + ".");

      var must = F.filter(function (f) { return f.tier === "must"; }), worth = F.filter(function (f) { return f.tier !== "must"; });
      var status = must.length ? "must" : worth.length ? "worth" : "none";
      var vd = status === "must" ? "<em>You must file</em>" : status === "worth" ? "<em>Filing is still worth it</em>" : "<em>You probably don't have to</em> file";
      var sub = status === "must" ? must.length + " trigger" + (must.length > 1 ? "s" : "") + " for a compulsory return apply." :
        status === "worth" ? "No compulsory trigger found in what you entered, but a return helps you." :
        "No trigger found in what you entered" + (res ? "." : ". As a non-resident, the foreign-asset trigger does not apply; check other Indian income or tax deducted on the e-filing portal.");
      var head = { must: "You must file because", worth: "Worth filing, or worth checking", check: "" };
      function list(xs) { return "<ul>" + xs.map(function (f) { return "<li><b>" + f.title + "</b>: " + f.why + "</li>"; }).join("") + "</ul>"; }
      var html = (must.length ? "<p><b>" + head.must + "</b></p>" + list(must) : "") + (worth.length ? "<p><b>" + head.worth + "</b></p>" + list(worth) : "");
      var next = "<p class=\"nx\"><b>Next:</b> " + a("which-itr-form", "which ITR form") + ", " + a("pre-filing-checklist", "pre-filing checklist") + ", " + a("tax-notice-risk-checker", "tax notice risk checker") +
        ", " + a("first-job-tax-calculator", "first job tax calculator") + ". Missed the due date? " + a("belated-return-2025-26", "Belated return") + " and the " + a("late-filing-fee-calculator", "late filing fee") + ".</p>";
      n.status = status; n.ex = ex; n.tdsLvl = tdsLvl; n.must = must.length; n.worth = worth.length;
      return {
        verdict: vd,
        sub: sub,
        rows: [["Basic exemption used", M(ex)], ["Income before deductions", M(v.inc)], ["Compulsory triggers", String(must.length)]],
        html: html,
        next: next,
        hint: "Information, not advice. Levels marked \"reported threshold\" are not confirmed for the Income-tax Act, 2025; check the e-filing portal. Nothing you enter leaves this browser.",
        n: n
      };
    }
  });
})();
