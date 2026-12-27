/* TDS missed on a business cost (tools/tds_disallow.py): section 35(b)(i) and (ii) of the Income-tax Act, 2025 (old 40(a)(ia) and
   (i)). 30% of a sum payable to a resident, or all of one payable to a non-resident, is not deductible for the year when the tax was
   not deducted in the year, or not paid by the return's due date (263(1)); it is deductible in the year the tax is paid. Where the
   payee has filed and 398(2) applies, the tax counts as deducted and paid on the payee's filing date. Interest on the TDS:
   TB.calc["tds-late-interest-fee-calculator"] (tds-late.js). Rates: TB.tax.compute and TB.tax.ENTITY. */
(function () {
  var T = TB.T, D = T.data(), L = TB.tdsLate, M = T.money, W = L.words, Y0 = D.year.from, Y1 = D.year.to;
  var yearOf = function (s) { var y = +s.slice(0, 4); return +s.slice(5, 7) >= 4 ? y : y - 1; };
  var ty = function (y) { return y + "-" + String(y + 1).slice(2); };
  var NOW = yearOf(Y0);

  // A firm's or company's tax: flat rate, surcharge with marginal relief, cess (as new-employee.js, on TB.tax.ENTITY).
  function entTax(x, e) {
    if (!(x > 0)) return 0;
    var surAt = function (y) { var s = 0; e.sur.forEach(function (l) { if (y > l[0]) s = l[1]; }); return s; };
    var tot = x * e.rate * (1 + surAt(x));
    e.sur.forEach(function (l) { if (l[0] > 0 && x > l[0]) tot = Math.min(tot, l[0] * e.rate * (1 + surAt(l[0])) + (x - l[0])); });
    return Math.round(tot * (1 + TB.tax.L.cess));
  }
  function added(v, net) {
    if (!(v._given && v._given.inc)) return { tax: null, how: "Enter your taxable income to see the added tax." };
    var E = TB.tax.ENTITY, inc = Math.max(0, v.inc || 0), rg = v.regime === "old" ? "old" : "new";
    var e = { firm: E.firm, co: E.company, cobig: { rate: E.company.rateBig, sur: E.company.sur }, co200: E.company200 }[v.ent];
    var f = e ? function (x) { return entTax(x, e); } : function (x) { return TB.tax.compute({ regime: rg, other: x, std: 0 }).total; };
    return { tax: f(inc + net) - f(inc), how: "Tax on " + M(inc + net) + " less tax on " + M(inc) + ", " + (e ? "at " + T.pct(e.rate) + " with surcharge where due and cess" : rg + " regime") };
  }

  TB.tool({
    render: function (r, v, ctx) {
      ctx.form.querySelectorAll(".td-k").forEach(function (el) { el.hidden = (v.ent || "ind") !== "ind"; });
    },
    calc: function (v) {
      var list = T.list(v, "costs").filter(function (x) { return x.amt > 0 || x.due || x.ded || x.paid || x.payee; });
      if (!list.length) return { empty: true, emptySub: "Add a cost: the amount and the date its TDS was due." };
      var DUE = D.due[v.rdue] || D.due.aug, today = TB.todayIST ? TB.todayIST() : "", bad = "";
      var tot = 0, dis = 0, alt = 0, save = 0, open = 0, interest = 0, running = 0, noTds = 0, own = 0, viaPayee = 0, back = {}, trows = [], work = [], acts = {};

      list.forEach(function (x, i) {
        if (bad) return;
        var no = i + 1, amt = Math.round(x.amt || 0), nr = x.res === "n", name = no + ". " + (D.kinds[x.kind] || D.kinds.other);
        var fail = function (s) { bad = bad || s; };
        if (!(amt > 0)) return fail("Enter the amount of cost " + no + ".");
        if (!L.valid(x.due)) return fail("Enter the date the TDS was due for cost " + no + ": the date you paid or credited it, whichever came first.");
        if (x.due < Y0 || x.due > Y1) return fail("Enter only costs of " + ty(NOW) + ". The TDS on cost " + no + " was due on " + W(x.due) + ".");
        var ded = L.valid(x.ded) ? x.ded : "", paid = L.valid(x.paid) ? x.paid : "", payee = !ded && L.valid(x.payee) ? x.payee : "";
        if (ded && paid && paid < ded) return fail("Enter a deposit date on or after the date you deducted the TDS for cost " + no + ".");
        if (!ded && paid && paid < x.due) return fail("Enter a deposit date on or after the date the TDS was due for cost " + no + ".");
        if (payee && payee <= Y1) return fail("Enter the date of the payee’s return for " + ty(NOW) + " for cost " + no + ". It can be filed only after " + W(Y1) + ".");
        if (payee && paid && paid <= payee) payee = "";   // as the interest calculator: the earlier of the two ends it
        if (payee) viaPayee = 1;
        if (!ded && paid && !payee) own = 1;

        // The dates the tax counts as deducted (d) and paid (p).
        var d = ded || payee || paid, p = payee || paid, part = Math.round(amt * D.pct[nr ? "n" : "r"] / 100), st, when = "", off = part;
        if (d && d <= Y1 && p && p <= DUE) { off = 0; st = "Deducted in the year and paid by " + W(DUE) + ": all deductible"; when = "Not needed"; }
        else if (p) {
          when = ty(yearOf(p)); back[when] = (back[when] || 0) + part;
          st = payee ? "The tax counts as deducted and paid on the payee’s return date, " + W(payee) : d > Y1 ? "Deducted after " + W(Y1) + ", paid on " + W(p) : "Paid on " + W(p) + ", after " + W(DUE);
          if (p <= DUE) alt += part;
        } else {
          open += part; when = "Year the TDS is paid";
          st = d ? "Deducted, not yet deposited" : "TDS not deducted";
          if (d && d <= Y1 && today <= DUE) { save += part; acts.pay = (acts.pay || 0) + part; when = "Deposit by " + W(DUE) + " to keep it"; }
          else if (!d && today <= Y1) { save += part; acts.ded = (acts.ded || 0) + part; when = "Deduct by " + W(Y1) + " to keep it"; }
          else acts.late = 1;
        }
        tot += amt; dis += off;

        // Interest on the TDS, from the TDS late interest calculator.
        var tds = Math.round(x.tds || 0), it = null;
        if (!(tds > 0)) noTds = 1;
        else if (!p) running = 1;
        else {
          var early = ded && ded <= x.due;
          var r = TB.calc["tds-late-interest-fee-calculator"]({ amt: tds, _given: { amt: true }, due_on: early ? ded : x.due, st: early ? "time" : ded ? "late" : "none",
            ded_on: ded, paid_on: p, form: nr ? "144" : "140", mc: v.mc });
          if (r.empty) return fail("Check the TDS dates for cost " + no + ". " + r.emptySub);
          it = r.n.intA + r.n.intB; interest += it;
        }
        trows.push({ cls: off ? "hi" : "", cells: [name, amt, off, when, it == null ? (tds > 0 ? "Still running" : "Add the TDS") : it] });
        work.push([name + ", " + M(amt), st + ". " + (off ? D.pct[nr ? "n" : "r"] + "% is not deductible for " + ty(NOW) : ""), off]);
      });
      if (bad) return { empty: true, emptySub: bad };

      var ex = added(v, dis), sub = [], notes = [], hint = [], todo = [], years = Object.keys(back).sort();
      var verdict = dis ? "<em>" + M(dis) + "</em> is not deductible for " + ty(NOW) + " as things stand" : "<em>Nothing</em> is disallowed for " + ty(NOW);
      if (!dis) sub.push("The TDS on every cost was deducted in the year and paid by your return’s due date.");
      if (dis && ex.tax != null) sub.push("That adds " + M(ex.tax) + " to your tax for " + ty(NOW) + ".");
      years.forEach(function (y) { sub.push(M(back[y]) + " comes back as a deduction in " + y + "."); });
      if (open) sub.push(M(open) + " comes back only in the year the TDS is paid.");

      if (save) hint.push("<b>You can still keep " + M(save) + " in " + ty(NOW) + ".</b> " + (acts.ded ? "Deduct the TDS by " + W(Y1) + " and deposit it by " + W(DUE) + "." : "Deposit the TDS by " + W(DUE) + "."));
      if (alt) hint.push("<b>There may be another reading for " + M(alt) + ".</b> The tax was deducted, or counts as deducted, after " + W(Y1) + " but paid by " + W(DUE) + ". We follow the words “during the tax year” and move it to the year of payment. Ask a chartered accountant if it can stay in " + ty(NOW) + ".");
      if (viaPayee) notes.push("The payee’s return helps only if the payee counted this income, paid the tax and an accountant certifies it in Form 149.");
      if (own) notes.push("Where you deposited TDS you never deducted, this page treats the deposit date as the date of deduction too. The Act does not say so directly.");
      if (noTds) notes.push("Enter the TDS on each cost to see the interest on it.");
      if (running) notes.push("Interest on TDS not yet paid is still running, so it is not in the total.");
      if (ex.tax == null && dis) notes.push(ex.how);

      var rows = [["Costs checked", tot], ["Not deductible for " + ty(NOW), dis], ["Added tax for " + ty(NOW), !dis ? 0 : ex.tax == null ? "Add your income" : ex.tax]];
      years.forEach(function (y) { rows.push(["Deductible in " + y, back[y]]); });
      if (open) rows.push(["Deductible in the year the TDS is paid", open]);
      rows.push(["Last date to deduct", W(Y1)], ["Last date to deposit", W(DUE)]);
      if (!noTds || interest) rows.push(["Interest on the TDS", interest]);
      work.push(["Not deductible for " + ty(NOW), "All costs together", dis]);
      if (dis) work.push(["Added tax", ex.how, ex.tax == null ? "" : ex.tax]);

      if (acts.ded) todo.push("Deduct the missing TDS by " + W(Y1) + " and deposit it by " + W(DUE) + ". Its normal deposit date is earlier, so interest may still be due.");
      if (acts.pay) todo.push("Deposit the TDS you already deducted by " + W(DUE) + ". Interest runs until you do.");
      if (acts.late) todo.push("Pay the TDS soon, or check if the payee has already filed and paid the tax. The deduction waits until then.");
      if (dis) todo.push("Add " + M(dis) + " back to your business profit in the " + ty(NOW) + " return.");
      if (years.length || open) todo.push("Keep a note of the amount that comes back, so you claim it in the right year.");
      todo.push("Keep the TDS challans" + (viaPayee ? ", the payee’s return acknowledgement and the Form 149 certificate." : " and the bill for each cost."));

      var head = ["Cost", "Amount", "Not deductible for " + ty(NOW), "When it comes back", "Interest on TDS"];
      return {
        verdict: verdict, sub: sub.join(" "), hint: hint.join("<br>"), rows: rows, table: { head: head, rows: trows }, work: work, notes: notes,
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { tot: tot, dis: dis, tax: ex.tax == null ? -1 : ex.tax, open: open, alt: alt, save: save, back: years.reduce(function (s, y) { return s + back[y]; }, 0), interest: interest },
        text: T.strip(verdict) + ". " + sub.join(" "), csv: [["Item", "Value"]].concat(rows, [head], trows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
