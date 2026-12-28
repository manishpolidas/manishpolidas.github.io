/* Lower TDS certificate calculator. Section 395(1) of the Income-tax Act, 2025 (old 197): the payee may apply for
   deduction at a lower rate or none; rule 213 of the Income-tax Rules, 2026: Form 128, the certificate names each payer
   and runs for the period of the tax year written in it. This page puts the year's TDS (rates and limits from the TDS
   rate finder's rows, tools/tds_tcs.py, passed as page data) against the tax from TB.tax.compute, and works out the
   overall rate that would match the tax from the month a certificate could start. Receipts are spread evenly over the
   year. Rent of a building counts at 70% (section 22(1)(a): 30% of the annual value comes off). See
   tools/lower_tds_cert.py for the quotes and what is hedged. */
(function () {
  var T = TB.T, M = T.money, D = T.data() || { kinds: [], months: [] };
  var K = {};
  D.kinds.forEach(function (k) { K[k.id] = k; });
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var R = Math.round;
  var HP_SHARE = 0.7; // rent less the 30% deduction of section 22(1)(a)
  var pc = function (x) { return (Math.round(x * 10000) / 100).toLocaleString("en-IN", { maximumFractionDigits: 2 }) + "%"; };

  TB.tool({
    calc: function (v) {
      var g = v._given || {};
      var rows = T.list(v, "rc").filter(function (x) { return x.amt > 0; });
      if (!rows.length) return { empty: true, emptySub: "Enter at least one receipt that has TDS cut." };
      var m0 = Math.min(12, Math.max(1, parseInt(v.from, 10) || 1)), before = (m0 - 1) / 12, after = 1 - before;
      var res = v.res !== "nr", regime = v.regime === "old" ? "old" : "new", age = v.age || 0;
      var bad = null, notes = [], seen = {};
      var hp = 0, biz = 0, oth = 0, tdsAll = 0, tdsBefore = 0, tdsAfter = 0, baseAfter = 0;
      var table = [];
      rows.forEach(function (x) {
        var k = K[x.kind] || K.other, given = g["rate_" + x._i];
        var rate = given ? (x.rate || 0) / 100 : k.rate;
        if (rate == null) { bad = "Type the TDS rate for “" + k.name + "”."; return; }
        if (rate < 0 || rate > 1) { bad = "Check the TDS rate: it should be a percentage between 0 and 100."; return; }
        var amt = x.amt, exp = Math.max(0, x.exp || 0);
        if (k.head === "hp") hp += amt * HP_SHARE;
        else if (k.head === "biz") biz += amt - exp;
        else oth += Math.max(0, amt - (k.id === "other" ? exp : 0));
        var under = k.thr > 0 && amt <= k.thr && k.mode !== "none";
        if (under && !seen.thr) { seen.thr = 1; notes.push("A receipt at or below its yearly TDS limit is shown with no TDS. A single contract payment above ₹30,000 has TDS even if the year’s total is within ₹1 lakh. Check the limit on the " + a("tds-rate-finder", "TDS rate finder") + "."); }
        var r = under ? 0 : rate, t = amt * r;
        tdsAll += t; tdsBefore += t * before; tdsAfter += t * after;
        if (r > 0) baseAfter += amt * after;
        if (/^int-bank/.test(k.id) && !seen.bank) { seen.bank = 1; notes.push("Bank interest: if your tax is nil and you are eligible, a Form 121 declaration (old 15G or 15H) to the bank is simpler. " + a("form-15g-15h-checker", "Form 121 checker") + "."); }
        table.push([k.name + (k.sec ? " (section " + k.sec + ", old " + k.old + ")" : ""), amt, under ? "Below the limit" : pc(r), R(t)]);
      });
      if (bad) return { empty: true, emptySub: bad };
      if (biz < 0) notes.push("Your expenses are more than the fees: the loss is not set against other income here.");

      var o = { regime: regime, year: "2026-27", age: age, resident: res, salary: v.salary || 0, hp: hp,
        other: Math.max(0, biz) + oth + (v.other || 0), dedOld: v.ded || 0, dedNew: 0 };
      var tx = TB.tax.compute(o), tax = tx.total, paid = v.paid || 0;
      tdsAll = R(tdsAll); tdsBefore = R(tdsBefore); tdsAfter = tdsAll - tdsBefore;
      var credits = paid + tdsAll, held = Math.max(0, credits - tax), due = Math.max(0, tax - credits);
      var need = Math.max(0, tax - paid - tdsBefore), certAfter = Math.min(tdsAfter, need);
      var freed = tdsAfter - certAfter, heldWith = Math.max(0, paid + tdsBefore + certAfter - tax);
      var mrate = baseAfter > 0 ? need / baseAfter : 0, month = D.months[m0 - 1] || "April";
      var n = { tds: tdsAll, tax: tax, held: held, due: due, before: tdsBefore, after: tdsAfter, need: need,
        freed: freed, heldWith: heldWith, rate: Math.round(mrate * 10000) / 10000, nil: 0, worth: 0, cost: 0 };

      var verdict, sub;
      if (tdsAll <= 0) {
        verdict = "<em>No TDS</em> on these receipts";
        sub = "Every receipt is below its TDS limit or has a nil rate, so there is nothing for a certificate to lower.";
      } else if (held <= 0) {
        verdict = "<em>Not needed</em>: your TDS is not more than your tax";
        sub = "TDS and other payments of " + M(credits) + " against tax of " + M(tax) + "." + (due > 0 ? " You still pay " + M(due) + " yourself, as advance tax." : "");
      } else {
        n.worth = 1;
        n.nil = need === 0 ? 1 : 0;
        verdict = (need === 0 ? "A <em>nil</em> certificate" : "A rate of about <em>" + pc(mrate) + "</em>") + " would free " + M(freed);
        sub = "Without a certificate, " + M(held) + " more than your tax of " + M(tax) + " is cut in the year and comes back only as a refund after you file. " +
          "From " + month + ", " + (need === 0 ? "what is already paid covers the tax" + (heldWith > 0 ? "; " + M(heldWith) + " cut before then still comes back as a refund." : ".") : M(need) + " of TDS on the " + M(R(baseAfter)) + " still to come would match it.");
      }

      var out = [
        ["TDS on these receipts for the year", tdsAll],
        ["Other TDS and advance tax", paid],
        ["Your tax for the year, " + (regime === "new" ? "new" : "old") + " regime", tax],
        [held > 0 ? "Held back until a refund, without a certificate" : "Tax still to pay yourself", held > 0 ? held : due],
        ["TDS already cut before " + month, tdsBefore],
        ["TDS from " + month + " without a certificate", tdsAfter],
        ["TDS from " + month + " at the matching rate", certAfter],
        ["Cash a certificate would free", freed],
        heldWith > 0 ? ["Still to come back as a refund", heldWith] : null
      ];
      if (n.worth && v.wait > 0 && v.earn > 0) {
        n.cost = R(freed * v.earn / 100 * v.wait / 12);
        out.push(["What the freed cash could earn while you wait (" + v.wait + " months at " + v.earn + "%)", n.cost]);
      }
      var work = [
        ["Income from these receipts", "Rent at 70%, fees and commission less expenses, interest in full", R(hp + Math.max(0, biz) + oth)],
        ["Tax", "With salary, other income and deductions, through this site's slab data", tax],
        ["TDS for the year", "Each receipt times its rate, if above its limit", tdsAll],
        ["Cut before the certificate", "Months before " + month + ": " + (m0 - 1) + " of 12", tdsBefore],
        ["Tax still to cover", "Tax less other payments less TDS already cut, not below nil", need],
        ["Matching rate", "That amount ÷ receipts from " + month + " (" + M(R(baseAfter)) + ")", pc(mrate)]
      ];
      var html = "";
      if (n.worth) html += "<p><b>To apply</b></p><ul class=\"ltc-l\">" +
        "<li>File Form 128 (rule 213(1), old Form 13): the e-filing portal says through TRACES or the e-filing portal (Income Tax Forms FAQ 8).</li>" +
        "<li>List each payer with their TAN and the amount you expect: the certificate names them, and payers left out still deduct the full rate (rule 213(8)).</li>" +
        "<li>The Assessing Officer decides the rate, looking at your estimated tax, the last four years, tax you owe and tax already paid (rule 213(3)). The rate here is an estimate.</li>" +
        "<li>It lowers TDS, not tax: pay any balance as advance tax.</li></ul>";
      if (!res) notes.push("Non-resident: TDS on payments to you is under section 393(2), often with surcharge and cess; type the rate your payer uses. Selling property? See " + a("nri-property-tds-calculator", "TDS on property bought from an NRI") + ".");
      if (held > 0 && !n.worth) notes.push("Check the refund with the " + a("refund-estimator", "refund estimator") + ".");
      var csv = [["Receipt", "Amount", "TDS rate", "TDS for the year"]].concat(table.map(function (r) { return [r[0], r[1], r[2], r[3]]; }));
      return {
        verdict: verdict,
        sub: sub,
        rows: out,
        table: { head: ["Receipt", "Amount", "TDS rate", "TDS for the year"], rows: table },
        html: html,
        work: work,
        notes: notes,
        hint: "Information, not advice. A certificate under section 395(1) of the Income-tax Act, 2025 (old 197) changes the TDS, not your tax. Nothing you enter leaves this browser.",
        csv: csv,
        n: n
      };
    }
  });
})();
