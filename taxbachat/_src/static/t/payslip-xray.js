/* Payslip X-ray. One month's payslip times 12 (plus any bonus) through TB.tax.compute in both regimes; the TDS paid so
   far plus this month's TDS for each month left against the tax in the regime given to payroll (section 392(1) of the
   Income-tax Act, 2025: TDS at the average rate on the estimated salary for the year; 392(5)(c): the employer may
   adjust a shortfall in the months left). Old regime: HRA by TB.allow.hra (Schedule III item 11, rule 279),
   professional tax (section 19(1) Sl. No. 1), PF and other section 123 items up to TB.tax.L.c80. Both: employer NPS
   within section 124(1)-(2) (TB.tax.L.enpsOld / enpsNew of basic). See tools/payslip_xray.py for quotes and hedges. */
(function () {
  var T = TB.T, M = T.money, L = TB.tax.L, R = Math.round, D = T.data() || { months: [], year: "" };
  var mailText = "", copyBox = null, copyMsg = null;

  function tax(o, rg, k) {
    var sal = o.sal, nps = Math.min(o.enps, (rg === "old" ? L.enpsOld : L.enpsNew) * o.basic);
    if (rg === "new") return TB.tax.compute({ regime: "new", year: D.year, age: o.age, salary: sal, other: o.oth, dedNew: nps }).total;
    var hra = k.noHra ? 0 : o.hraEx, c80 = k.noProof ? o.pf : o.pf + o.c80, dx = k.noProof ? 0 : o.dedx;
    return TB.tax.compute({ regime: "old", year: D.year, age: o.age, salary: Math.max(0, sal - hra - o.pt), other: o.oth,
      dedOld: Math.min(L.c80, c80) + dx + nps }).total;
  }

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      if (!(v.basic > 0)) return { empty: true, emptySub: "Enter your basic pay for the month." };
      var m = Math.min(12, Math.max(1, parseInt(v.m, 10) || 1)), left = 12 - m;
      var rg = v.regime === "old" ? "old" : "new", ot = rg === "old" ? "new" : "old";
      var basic = 12 * v.basic, hraY = 12 * (v.hra || 0), rentY = 12 * (v.rent || 0);
      var o = { basic: basic, age: v.age || 0, oth: v.oth || 0, enps: 12 * (v.enps || 0), pf: 12 * (v.pf || 0),
        pt: 12 * (v.pt || 0), c80: v.c80 || 0, dedx: v.dedx || 0,
        sal: basic + hraY + 12 * (v.special || 0) + 12 * (v.enps || 0) + (v.bonus || 0) };
      o.hraEx = rentY > 0 && hraY > 0 ? R(TB.allow.hra(basic, hraY, rentY, v.city === "other" ? "other" : "metro").ex) : 0;
      var t = { new: tax(o, "new", {}), old: tax(o, "old", {}) }, tx = t[rg];
      var tds = v.tds || 0, paid = g.paid ? v.paid : tds * m;
      var expect = paid + tds * left, gap = tx - expect, need = left > 0 ? R(Math.max(0, tx - paid) / left) : 0;
      var month = D.months[m - 1] || "", nextM = left > 0 ? D.months[m] : "";
      var n = { sal: o.sal, tax: tx, taxNew: t.new, taxOld: t.old, paid: paid, expect: expect, gap: gap, need: need,
        hraEx: o.hraEx, hraFlag: 0, regimeFlag: 0, cheaper: 0, proofRisk: 0, flags: 0 };
      var flags = [], asks = [], notes = [];

      if (rg === "old" && o.hraEx > 0) {
        var tNo = tax(o, "old", { noHra: true });
        if (tNo - tx > 1000 && Math.abs(expect - tNo) < Math.abs(expect - tx)) {
          n.hraFlag = 1;
          flags.push("<b>HRA may not be applied.</b> Your TDS for the year (" + M(expect) + ") is closer to the tax without the HRA exemption (" + M(tNo) + ") than with it (" + M(tx) + ").");
          asks.push("Please check that my rent of " + M(v.rent) + " a month is recorded, so the HRA exemption is applied to my TDS.");
        }
      }
      if (Math.abs(t[ot] - tx) > 2000 && Math.abs(expect - t[ot]) < Math.abs(expect - tx)) {
        n.regimeFlag = 1;
        flags.push("<b>Regime mismatch?</b> Your TDS (" + M(expect) + " for the year) fits the " + ot + " regime's tax (" + M(t[ot]) + ") better than the " + rg + " regime you gave (" + M(tx) + ").");
        asks.push("Please confirm which regime my TDS is worked out under; I opted for the " + rg + " regime.");
      }
      if (t[ot] < tx - 1000) {
        n.cheaper = tx - t[ot];
        notes.push("The " + ot + " regime would cost " + M(tx - t[ot]) + " less on these figures. Without business income you choose the regime when you file your return (section 202(4)(b)), so TDS under the other regime is not final. Compare in " + "<a href=\"../old-vs-new/\">Old regime or new?</a>.");
      }
      if (rg === "old" && v.proof !== "yes" && (o.c80 + o.dedx + o.hraEx) > 0) {
        n.proofRisk = Math.max(0, tax(o, "old", { noHra: true, noProof: true }) - tx);
        if (n.proofRisk > 0) {
          flags.push("<b>Proofs not given yet.</b> If payroll drops the HRA and deductions you declared, the year's tax used for TDS rises by " + M(n.proofRisk) + (m >= 10 ? ", landing in the months left." : ". Give the proofs (Form 124) when payroll asks."));
          asks.push("Please let me know the last date and the format for submitting proofs (Form 124) for my declared deductions and rent.");
        }
      }
      if (tds <= 0 && tx > 0) flags.push("<b>No TDS this month</b> although your estimated tax is " + M(tx) + ".");
      if (rg === "new" && o.pt > 0) notes.push("Professional tax is not deducted from income in the new regime (section 202(2)(a)(iv)); it still comes off your pay.");
      if (o.enps > (rg === "old" ? L.enpsOld : L.enpsNew) * basic) notes.push("Employer NPS above " + R((rg === "old" ? L.enpsOld : L.enpsNew) * 100) + "% of basic is taxed as salary (section 124).");
      if (o.enps + o.pf > L.retireCap) notes.push("Employer contributions to PF, NPS and superannuation above " + M(L.retireCap) + " a year are a taxable perquisite (section 17(1)(h)); this page does not add that.");

      var verdict, sub;
      if (left === 0) {
        verdict = gap > 500 ? "<em>" + M(gap) + "</em> still to pay yourself" : gap < -500 ? "<em>" + M(-gap) + "</em> more TDS than tax" : "TDS <em>matches</em> your tax";
        sub = gap > 500 ? "March was the last payslip: pay the balance as self-assessment tax before you file." : gap < -500 ? "The extra comes back as a refund after you file." : "Within a few hundred rupees.";
      } else if (gap > 500) {
        verdict = "March shock: TDS short by <em>" + M(gap) + "</em>";
        sub = "At " + M(tds) + " a month you will have paid " + M(expect) + " against tax of " + M(tx) + ". To close the gap, TDS from " + nextM + " needs to be about " + M(need) + " a month (" + M(need - tds) + " more).";
        asks.push("By my estimate my tax for the year is about " + M(tx) + " and TDS at the current rate would reach " + M(expect) + ". Could you spread the difference over the remaining months rather than in March?");
      } else if (gap < -500) {
        verdict = "TDS ahead by <em>" + M(-gap) + "</em>";
        sub = "At " + M(tds) + " a month you will have paid " + M(expect) + " against tax of " + M(tx) + ". About " + M(need) + " a month from " + nextM + " would be enough; the rest comes back as a refund after you file.";
        if (!n.hraFlag && !n.regimeFlag) asks.push("By my estimate my tax for the year is about " + M(tx) + ", below the " + M(expect) + " my TDS will reach. Could you review the TDS for the remaining months?");
      } else {
        verdict = "On track: TDS <em>matches</em> your tax";
        sub = "At " + M(tds) + " a month you will have paid " + M(expect) + " against tax of " + M(tx) + ".";
      }
      n.flags = flags.length;

      var rows = [
        ["Salary for the year (this month × 12" + (v.bonus ? " + bonus" : "") + ")", o.sal],
        ["Tax for the year, new regime", t.new],
        ["Tax for the year, old regime", t.old],
        ["TDS paid so far, April to " + month, paid],
        ["TDS still to come at this month's rate (" + left + " months)", tds * left],
        [gap >= 0 ? "Shortfall by the end of the year" : "Excess by the end of the year", Math.abs(gap)],
        left > 0 ? ["TDS a month from " + nextM + " that matches the tax", need] : null
      ];
      var work = [
        ["Salary", "(Basic " + M(v.basic) + " + HRA + other allowances + employer NPS) × 12 + bonus", o.sal],
        ["HRA exemption, old regime", rentY > 0 ? "Least of HRA, rent less 10% of basic, and the city share of basic (rule 279)" : "No rent entered", o.hraEx],
        ["Tax, " + rg + " regime (the one payroll uses)", "This site's slab data, with 4% cess", tx],
        ["TDS for the year", M(paid) + " paid + " + M(tds) + " × " + left, expect]
      ];
      var html = "";
      if (flags.length) html += "<p><b>Worth asking payroll about</b></p><ul class=\"px-l\"><li>" + flags.join("</li><li>") + "</li></ul>";
      mailText = asks.length ? ["Subject: Request to review my TDS for tax year " + D.year, "",
        "Dear Payroll team,", "",
        "I have checked my " + month + " payslip against my estimated tax for tax year " + D.year + ". Could you please help with the following:", ""]
        .concat(asks.map(function (a, i) { return (i + 1) + ". " + a; }))
        .concat(["", "I understand the final figure depends on your records and policy. Thank you for your help.", "", "Regards,", "[Your name]", "[Employee ID]"]).join("\n") : "";
      if (mailText) html += "<p><b>A polite email to payroll</b></p><pre class=\"px-mail\">" + TB.esc(mailText) + "</pre>";
      return {
        verdict: verdict, sub: sub, rows: rows, work: work, html: html, notes: notes, n: n,
        hint: "Information, not advice. Your employer works out TDS on its own records (section 392 of the Income-tax Act, 2025, old 192). Nothing you enter leaves this browser.",
        csv: [["Item", "Amount"]].concat(rows.filter(Boolean)),
        mailText: mailText
      };
    },
    render: function (r) {
      mailText = r && !r.empty ? r.mailText || "" : "";
      if (copyBox) { copyBox.hidden = !mailText; copyMsg.textContent = ""; }
    },
    init: function () {
      var slot = document.getElementById("tx");
      if (!slot) return;
      copyBox = document.createElement("p"); copyBox.className = "px-copy"; copyBox.hidden = true;
      var b = document.createElement("button"); b.type = "button"; b.className = "btn ghost"; b.textContent = "Copy the email";
      copyMsg = document.createElement("span");
      copyBox.appendChild(b); copyBox.appendChild(document.createTextNode(" ")); copyBox.appendChild(copyMsg);
      slot.parentNode.insertBefore(copyBox, slot.nextSibling);
      b.addEventListener("click", function () {
        var done = function (ok) { copyMsg.textContent = ok ? "Copied." : "Could not copy: select the email and copy it."; };
        try { navigator.clipboard.writeText(mailText).then(function () { done(true); }, function () { done(false); }); }
        catch (e) { done(false); }
      });
    }
  });
})();
