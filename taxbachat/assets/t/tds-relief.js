/* Missed TDS, payee already paid the tax (tools/tds_relief.py): section 398(2) of the Income-tax Act, 2025 (old 201(1), first
   proviso) and 398(3)(c). The three conditions and the accountant's certificate, then interest to the payee's filing date against
   interest to the day the TDS would otherwise be deposited. Both come from TB.calc["tds-late-interest-fee-calculator"] (tds-late.js). */
(function () {
  var T = TB.T, D = T.data(), L = TB.tdsLate, M = T.money, W = L.words;
  var mo = function (n) { return n + (n === 1 ? " month" : " months"); };

  TB.tool({
    render: function (r, v, ctx) {
      ctx.form.querySelectorAll(".tr-k").forEach(function (el) { el.hidden = v.st === "ded" || (el.getAttribute("data-k") === "ret" && v.pret === "no"); });
    },
    calc: function (v) {
      var amt = v.amt, due = v.due_on;
      if (!(amt > 0)) return { empty: true, emptySub: "Enter the TDS you missed and the date it was due." };
      if (!L.valid(due)) return { empty: true, emptySub: "Enter the date the TDS was due: the date you paid or credited the amount, whichever came first." };
      if (due < D.r.start) return { empty: true, emptySub: "Enter a date from " + W(D.r.start) + ". Earlier TDS is under the 1961 Act (section 201, now section 398)." };
      var comp = L.valid(v.comp) ? v.comp : "", today = TB.todayIST ? TB.todayIST() : "";
      if (comp && comp < due) return { empty: true, emptySub: "Enter a deposit date on or after the date the TDS was due." };
      // Interest when the 1% part ends on `end`.
      var run = function (end) { return TB.calc["tds-late-interest-fee-calculator"]({ amt: amt, _given: { amt: true }, due_on: due, st: "none", paid_on: end, form: "140", mc: v.mc }).n; };

      if (v.st === "ded") return {
        verdict: "This relief <em>does not cover</em> TDS you deducted and kept", sub: "It is for tax that was not deducted. TDS you took from the payee must be deposited, with interest.",
        rows: [["TDS to deposit", amt]], next: "<p><b>What to do</b></p><ul><li>Deposit the TDS now. Interest runs until you do.</li><li>Work out the interest with the TDS late interest and fee calculator.</li></ul>",
        n: { ok: -1, rel: -1, full: -1, saved: -1 }, text: "The relief does not cover TDS deducted but not deposited."
      };

      var filed = v.pret !== "no", payee = "";
      if (filed) {
        var yEnd = (+due.slice(5, 7) >= 4 ? +due.slice(0, 4) + 1 : +due.slice(0, 4)) + "-03-31";
        if (!L.valid(v.payee)) return { empty: true, emptySub: "Enter the date the payee filed the return, or choose “Not yet”." };
        if (v.payee <= yEnd) return { empty: true, emptySub: "Enter the date of the payee’s return for the year of this payment. It can be filed only after " + W(yEnd) + "." };
        payee = v.payee;
      }
      if (!comp && payee && today > payee) comp = today;

      var A = { yes: ["Yes", 1], no: ["No", -1], ns: ["Not sure", 0], can: ["Not yet", 0] };
      var tests = [["Filed a return under section 263", filed ? "yes" : "no"], ["Counted this amount in that return", v.pcnt], ["Paid the tax due on that return", v.ptax], ["Accountant’s certificate in Form 149", v.cert]]
        .map(function (t) { var a = A[t[1]] || A.ns; return { name: t[0], ans: a[0], s: a[1] }; });
      var fails = tests.filter(function (t) { return t.s < 0; }), opens = tests.filter(function (t) { return !t.s; }), ok = fails.length ? -1 : opens.length ? 0 : 1;

      var rel = payee ? run(payee) : null, full = comp ? run(comp) : null, saved = ok >= 0 && rel && full ? Math.max(0, full.intA - rel.intA) : null;
      var verdict, sub, hint = [], notes = [], todo = [], future = payee && today && payee > today;
      if (ok > 0) { verdict = "You are <em>not treated as in default</em>"; sub = "You do not have to pay the TDS itself. Interest of " + M(rel.intA) + " is still due, up to the payee’s return on " + W(payee) + "."; }
      else if (!ok) { verdict = "You <em>may qualify</em>, with " + opens.length + (opens.length === 1 ? " point" : " points") + " still open"; sub = "If " + (opens.length === 1 ? "it is" : "they are") + " settled, interest stops at the payee’s return: " + M(rel.intA) + "."; }
      else { verdict = "The relief <em>does not apply</em> on these answers"; sub = "You remain in default for " + M(amt) + (full ? ", and interest to " + W(comp) + " is " + M(full.intA) + "." : ", and interest runs until the TDS is paid."); }
      if (saved) sub += " That is " + M(saved) + " less than paying the TDS on " + W(comp) + ".";

      if (ok >= 0 && !full) hint.push("Add the date you would otherwise deposit the TDS to see the interest saved.");
      else if (ok >= 0 && !saved) hint.push("<b>No interest is saved.</b> Depositing the TDS on " + W(comp) + " stops the interest no later than the payee’s return does.");
      if (fails.length) hint.push("<b>What is missing:</b> " + fails.map(function (t) { return t.name.charAt(0).toLowerCase() + t.name.slice(1); }).join("; ") + ".");
      if (future) notes.push("The payee’s return date is in the future, so this is a plan. The relief starts only once the return is filed.");
      var other = v.mc === "date" ? "cal" : "date", mc0 = v.mc;
      if (ok >= 0) {
        v.mc = other; var ra = run(payee); v.mc = mc0;
        if (ra.intA !== rel.intA) notes.push("With " + (other === "cal" ? "calendar months" : "months counted from the start date") + ", interest to the payee’s return is " + M(ra.intA) + ". The Act does not say which month it means.");
      }

      var rows = [["TDS missed", amt], ["TDS itself payable", ok > 0 ? "No" : !ok ? "No, if you qualify" : "Yes"]];
      if (ok >= 0) rows.push(["Interest with the relief", rel.intA]);
      if (full) rows.push(["Interest without the relief", full.intA]);
      if (saved != null) rows.push(["Interest saved", saved]);
      rows.push(["Certificate needed", "Form 149, from an accountant"]);
      var work = [], step = function (label, end, n) { work.push([label, W(due) + " to " + W(end) + ": " + mo(n.mA) + ". " + M(amt) + " × " + T.pct(D.r.late_deduct) + " × " + n.mA, n.intA]); };
      if (ok >= 0) step("Interest to the payee’s return", payee, rel);
      if (full) step("Interest to the day you would deposit", comp, full);
      if (saved != null) work.push(["Interest saved", "The difference, not below zero", saved]);

      if (!filed) todo.push("Ask the payee when they will file, and if they will count this amount.");
      if (tests[1].s <= 0 || tests[2].s <= 0) todo.push("Ask the payee for the return acknowledgement, the income working and proof that the tax was paid.");
      if (ok < 0) todo.push("If the payee can’t meet the conditions, deposit the TDS with interest. Each month adds more.");
      else {
        if (v.cert !== "yes") todo.push("Ask a chartered accountant for the certificate in Form 149. It is furnished online to the tax department.");
        todo.push("Pay the interest of " + M(rel.intA) + " before you file the TDS statement.");
        todo.push("If this was a business cost, check how much of it is disallowed and when it comes back.");
      }
      var head = ["Condition", "Your answer", "Met"], trows = tests.map(function (t) { return { cls: t.s > 0 ? "" : "hi", cells: [t.name, t.ans, t.s > 0 ? "Yes" : t.s ? "No" : "Open"] }; });
      return {
        verdict: verdict, sub: sub, hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { ok: ok, rel: rel ? rel.intA : -1, full: full ? full.intA : -1, saved: saved == null ? -1 : saved },
        text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
