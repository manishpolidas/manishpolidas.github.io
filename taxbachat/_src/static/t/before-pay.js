/* Before-you-pay checker: TCS (from the TCS calculator's engine, TB.TCS in t/tds-tcs.js), PAN (rule 159), cash
   (sections 185 and 186) and reporting (rule 237) for one purchase. Every figure comes from TB.TCS or from
   tools/before_pay.py through TB.T.data(), which reads pan_quoting.py, cash_rules.py and sft_report.py. */
(function () {
  var T = TB.T, D = T.data(), BY = {};
  D.buys.forEach(function (b) { BY[b.k] = b; });
  var tool = function (slug, label) { return '<a href="../' + slug + '/">' + label + "</a>"; };
  var ul = function (a) { return '<ul class="bp-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };

  var cfg = {
    calc: function (v) {
      var b = BY[v.buy] || BY.tour, amt = v.amt || 0, prior = v.prior || 0, cash = v.mode === "cash", noPan = v.pan === "n";
      if (!amt) return { empty: true, emptySub: "Enter the amount you are about to pay." };
      var lrs = b.tcs === "oth" || b.tcs === "edu";
      if (!lrs) prior = 0;
      var n = { tcs: 0, base: 0, rate: 0, pan: 0, cashbad: 0, report: 0, total: amt };
      var o = { n: n, rows: [], notes: [] }, h = "";

      // 1. TCS
      var tcsTxt;
      if (b.tcs && TB.TCS) {
        var r = TB.TCS.calc({ kind: b.tcs, amt: amt, prior: prior, pan: noPan ? "n" : "y", tax: 0, sal: "s" });
        n.tcs = r.n.tcs; n.base = r.n.base; n.rate = r.n.rate; n.total = amt + n.tcs;
        tcsTxt = n.tcs ? "<b>TCS of " + T.money(n.tcs) + "</b> is added (" + T.pct(n.rate, 1).replace(/\.0%/, "%") + " of " + T.money(n.base) + "). " +
          "It is credited against your PAN: claim it back against your tax, through your employer or in your return."
          : b.tcs === "loan" ? "No TCS on a remittance paid from an education loan from a bank or financial institution (section 394(4)(b))."
          : lrs ? "No TCS yet: your LRS payments this year are within " + T.money(TB.TCS.LRS_LIMIT) + ". Above that, TCS starts."
          : "No TCS at this price: for a motor vehicle it applies when the price is more than " + T.money(TB.TCS.LRS_LIMIT) + ".";
        if (noPan && n.tcs) o.notes.push("With no PAN, or an inoperative one, TCS is collected at a higher rate (section 397(2)). Link your PAN to Aadhaar first.");
      } else tcsTxt = "No TCS: the section 394 Table has no item for " + (b.k === "prop" ? "buying property (the buyer deducts TDS instead; see the property buyer checklist)" : b.k === "gold" ? "jewellery or bullion" : "this purchase") + ".";
      o.rows.push(["TCS", n.tcs]);
      if (n.tcs) o.rows.push(["You pay in all", n.total]);
      h += "<p><b>1. TCS.</b> " + tcsTxt + "</p>";

      // 2. PAN
      var panTxt, p = b.pan ? D.pan[b.pan] : null;
      if (p) {
        var lim = p.thr === "prop" ? D.panlaw.prop : p.lim;
        n.pan = amt > lim ? 1 : 0;
        panTxt = n.pan ? "<b>Needed.</b> Rule 159 item " + p.sl + " needs your PAN above " + T.money(lim) + "; " + p.who + " checks it." +
          (noPan ? (p.sl >= 11 ? " With no PAN, an individual gives Form No. 97 instead" + (p.thr === "prop" && amt > D.panlaw.prop_apply ? ", and above " + T.money(D.panlaw.prop_apply) + " must also apply for a PAN" : "") + "." : " With no PAN, you must apply for one first.") : "")
          : "Not needed under rule 159 at this amount (item " + p.sl + ": more than " + T.money(lim) + ").";
      } else {
        panTxt = "Rule 159 has no item for this, but the bank handling a remittance abroad asks for your PAN under its own rules (not checked here).";
      }
      o.rows.push(["PAN needed", n.pan ? "Yes" : p ? "No" : "Bank asks"]);
      h += "<p><b>2. PAN.</b> " + panTxt + " " + tool("pan-quoting-checker", "PAN quoting checker") + ".</p>";

      // 3. Cash
      var cashTxt;
      if (b.cash === "recv") {
        n.cashbad = cash && amt >= D.cash.recv ? 1 : 0;
        cashTxt = n.cashbad ? "<b>Not allowed.</b> The seller cannot receive " + T.money(D.cash.recv) + " or more in cash for one deal (section 186), and splitting the bill does not help. Pay through a bank."
          : cash ? "Cash under " + T.money(D.cash.recv) + " for the whole deal is allowed, but a bank payment leaves a clear trail." : "Paying through a bank: no cash limit to worry about.";
      } else if (b.cash === "take") {
        n.cashbad = cash && amt >= D.cash.take ? 1 : 0;
        cashTxt = n.cashbad ? "<b>Not allowed.</b> A seller cannot take an advance or price for property of " + T.money(D.cash.take) + " or more in cash (section 185). Pay through a bank."
          : cash ? "A small cash amount is allowed below " + T.money(D.cash.take) + ", but pay through a bank." : "Paying through a bank: no cash limit to worry about.";
      } else {
        n.cashbad = cash ? 1 : 0;
        cashTxt = cash ? "Money sent abroad goes through a bank; it cannot be paid in cash." : "Goes through your bank.";
      }
      o.rows.push(["Cash allowed", n.cashbad ? "No" : "Yes"]);
      h += "<p><b>3. Cash.</b> " + cashTxt + " " + tool("cash-rules-checker", "Cash rules checker") + ".</p>";

      // 4. Reporting
      var rep = [];
      b.sft.forEach(function (k) {
        var s = D.sft[k];
        if (!s) return;
        if (k === "cash" && !cash) return;
        if (k === "cco" && cash) return;
        var one = s.flags.indexOf("one") >= 0, gt = s.flags.indexOf("gt") >= 0, over = gt ? amt > s.lim : amt >= s.lim;
        if (k === "fx") over = amt + prior >= s.lim;
        if (over) n.report = 1;
        rep.push((over ? "<b>Reported:</b> " : "Reported once you reach " + T.money(s.lim) + (one ? " in one deal" : " in the year") + ": ") +
          s.what.charAt(0).toLowerCase() + s.what.slice(1) + " (rule 237 item " + s.item + "), by " + s.who.charAt(0).toLowerCase() + s.who.slice(1) + ".");
      });
      o.rows.push(["Reported to the department", n.report ? "Yes" : "Not at this amount"]);
      h += "<p><b>4. Reporting.</b> " + (rep.length ? "" : "Nothing in rule 237 for this way of paying.") + "</p>" + (rep.length ? ul(rep) : "") +
        "<p>Reported deals show in your Annual Information Statement (AIS): make sure your return matches. " + tool("high-value-transaction-report-checker", "High-value transaction report checker") + ".</p>";

      // Verdict
      if (n.cashbad) { o.verdict = "Do <em>not</em> pay this in cash"; o.sub = "Pay through a bank. " + (n.tcs ? "TCS of " + T.money(n.tcs) + " is also added." : ""); }
      else if (n.tcs) { o.verdict = "TCS of <em>" + T.money(n.tcs) + "</em> will be added"; o.sub = "You get it back against your tax or as a refund." + (n.pan ? " Keep your PAN ready." : ""); }
      else if (n.pan) { o.verdict = "Keep your <em>PAN</em> ready"; o.sub = "No TCS, but the seller must take your PAN."; }
      else { o.verdict = "No TCS, PAN or cash issue at this amount"; o.sub = "Pay through a bank and keep the bill."; }
      if (n.report) o.sub += " The deal is reported and shows in your AIS.";
      o.html = h;
      if (b.k === "fstock") o.notes.push("Foreign shares are shown in your return as foreign assets; see the foreign shares tax calculator for the tax on their gains.");
      if (lrs) o.notes.push("The " + T.money(TB.TCS ? TB.TCS.LRS_LIMIT : 0) + " LRS limit is taken as one limit per person for the financial year across education, medical and other purposes, as on the TCS calculator.");
      return o;
    },
    render: function (r, v, ctx) {
      if (!ctx.form) return;
      var k = BY[v.buy] ? v.buy : "tour";
      ctx.form.querySelectorAll(".bp-k").forEach(function (el) {
        el.hidden = (" " + el.getAttribute("data-k") + " ").indexOf(" " + k + " ") < 0;
      });
    }
  };
  TB.calc["before-you-pay-checker"] = cfg.calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "before-you-pay-checker") TB.tool(cfg);
})();
