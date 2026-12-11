/* MSME payment tracker: section 43B(h) of the 1961 Act, now section 37(2)(g) of the Income-tax Act, 2025. A bill from
   a micro or small enterprise on Udyam that is paid after the MSMED Act's time (the agreed days, at most 45, or 15
   with no written agreement, from acceptance) and after 31 March is deductible only in the year it is paid. Works out
   what is lost for tax year 2026-27, the extra tax, and which bills to pay first. */
(function () {
  var T = TB.T, B = TB.biz;
  var TYPE = { micro: "Micro", small: "Small", medium: "Medium", trader: "Trader", none: "Not on Udyam" };
  var RULE_START = B.day("2023-04-01");  // the rule applies from tax year 2023-24

  // Extra tax on `extra` rupees of income, at the business's rate.
  function extraTax(v, net) {
    var inc = Math.max(0, v.inc || 0), given = !!(v._given && v._given.inc);
    if (v.ent === "co22") return { tax: Math.round(net * 0.25168), how: "At 25.168%: 22% with a flat 10% surcharge and 4% cess" };
    if (v.ent === "firm") {
      var f = function (x) {
        var base = 0.30 * x, tot = base;
        if (x > 1e7) tot = Math.min(base * 1.12, 0.30 * 1e7 + (x - 1e7));  // 12% surcharge above ₹1 crore, less marginal relief
        return tot * 1.04;
      };
      var t0 = Math.round(f(inc)), t1 = Math.round(f(inc + net));
      return { tax: t1 - t0, how: "Tax on " + T.money(Math.max(0, inc + net)) + " less tax on " + T.money(inc) + ", at 30% with 4% cess" +
        (inc + net > 1e7 ? ", 12% surcharge above ₹1 crore and marginal relief" : "") + (given ? "" : " (enter your taxable income for the surcharge test)") };
    }
    if (v.ent === "rate") {
      var r = Math.max(0, Math.min(100, +v.rate || 0)) / 100;
      return r ? { tax: Math.round(net * r), how: "At the " + T.pct(r, 2) + " you entered" } : { tax: null, how: "Enter your tax rate to see the extra tax." };
    }
    if (!given) return { tax: null, how: "Enter your taxable income to see the extra tax at your slab rate." };
    var rg = v.regime === "old" ? "old" : "new";
    var a = TB.tax.compute({ regime: rg, other: inc, std: 0 }), b = TB.tax.compute({ regime: rg, other: Math.max(0, inc + net), std: 0 });
    return { tax: b.total - a.total, how: "Tax on " + T.money(Math.max(0, inc + net)) + " less tax on " + T.money(inc) + ", " + (rg === "new" ? "new" : "old") + " regime" };
  }

  TB.tool({
    render: function (r, v, ctx) { B.show(ctx.form, ["ind", "firm", "co22", "rate"].indexOf(v.ent) >= 0 ? v.ent : "ind"); },
    calc: function (v) {
      var bills = T.list(v, "bills").filter(function (b) { return (+b.amt || 0) > 0 || b.inv || b.acc || b.paid || String(b.sup || "").trim(); });
      if (!bills.length) return { empty: true, emptySub: "Add a bill: the supplier, the amount and the date you received the goods or services." };
      var rows = [], work = [], pay = [], probs = [];
      var dis = 0, lost = 0, overdue = 0, risk = 0, carried = 0, claim = 0, covered = 0, outside = 0, late = 0;

      bills.forEach(function (b, k) {
        var name = TB.esc(String(b.sup || "").trim() || "Bill " + (k + 1)), amt = Math.max(0, Math.round(+b.amt || 0));
        var A = B.day(b.acc) != null ? B.day(b.acc) : B.day(b.inv), P = B.day(b.paid), typ = TYPE[b.typ] ? b.typ : "micro";
        if (!amt) { probs.push("Enter the amount of " + name + "."); return; }
        if (A == null) { probs.push("Enter the invoice date or the date you received the goods or services for " + name + "."); return; }
        var cov = typ === "micro" || typ === "small";
        var agreed = (+b.days || 0) > 0, days = agreed ? Math.min(45, Math.round(+b.days)) : 15, D = A + days;
        var yA = B.yearOf(A), status = "", hi = false, inYear = "";
        if (!cov) {
          outside += amt; status = typ === "trader" ? "Not covered: traders are outside the rule" : typ === "medium" ? "Not covered: medium enterprises are outside the rule" : "Not covered: the supplier isn’t on Udyam";
          inYear = "Deductible";
        } else if (A < RULE_START) {
          status = "Before the rule began in 2023-24"; inYear = "Not affected";
        } else if (yA > 2026) {
          status = "A 2027-28 bill: received after 31 March 2027"; inYear = "Next year";
        } else if (yA === 2026) {
          covered += amt;
          // The test is made on 31 March: only a bill whose time to pay has run out by then, and is still unpaid or was paid
          // after it, loses its deduction for this year.
          if (P != null && P <= D) { status = "Paid on time"; inYear = "Deductible"; }
          else if (D >= B.END) {
            status = (D === B.END ? "Due on 31 March 2027, not before it, so deductible this year" : "Not due until " + B.words(D) + ", so deductible this year") + (P != null ? " (paid late, on " + B.words(P) + ")" : ""); inYear = "Deductible"; risk += amt;
            if (P == null) pay.push({ name: name, amt: amt, by: D, due: D, why: "Due by " + B.words(D) + ". Not yet overdue on 31 March 2027, so the deduction stays in 2026-27; pay by then to avoid interest." });
          }
          else if (P != null && P <= B.END) { status = "Paid late, but by 31 March 2027: interest is owed and isn’t deductible"; inYear = "Deductible"; late += amt; }
          else if (P != null) { status = "Paid late and after 31 March 2027: deductible in 2027-28"; inYear = "Not deductible"; dis += amt; lost += amt; hi = true; }
          else {
            status = "Unpaid, due by " + B.words(D) + ": pay by 31 March 2027 to keep the deduction"; inYear = "Not deductible if unpaid on 31 March"; dis += amt; overdue += amt; hi = true;
            pay.push({ name: name, amt: amt, by: B.END, due: D, why: "Due by " + B.words(D) + " under the MSMED Act, so interest runs after that. Paid by 31 March 2027, it stays deductible this year." });
          }
        } else {
          // A bill from an earlier year. If its time to pay ran out before that year ended and it was still unpaid then, it
          // lost its deduction there, and is deductible in the year it is paid.
          var E = B.day((yA + 1) + "-03-31"), lostThen = D < E && !(P != null && P <= E);
          if (lostThen && P != null && P >= B.START && P <= B.END) { status = "Last year’s late bill, paid this year: deductible in 2026-27"; inYear = "Deductible now"; carried += amt; }
          else if (lostThen && P != null && P > B.END) { status = "From " + yA + "-" + String(yA + 1).slice(2) + ", paid after 31 March 2027: deductible in the year paid"; inYear = "Not this year"; }
          else if (lostThen && P != null && P < B.START) { var yP = B.yearOf(P); status = "From " + yA + "-" + String(yA + 1).slice(2) + ", paid on " + B.words(P) + ": deductible in " + yP + "-" + String(yP + 1).slice(2) + ", the year paid"; inYear = "Not this year"; }
          else if (!lostThen) { status = "From " + yA + "-" + String(yA + 1).slice(2) + ": deductible in its own year"; inYear = "Not this year"; }
          else {
            status = "From " + yA + "-" + String(yA + 1).slice(2) + ", unpaid: pay by 31 March 2027 to deduct it this year"; inYear = "Deductible if paid by 31 March"; claim += amt;
            pay.push({ name: name, amt: amt, by: B.END, due: D, why: "Overdue since " + B.words(D) + ". It lost its deduction in its own year; paid by 31 March 2027, it comes off 2026-27’s income." });
          }
        }
        if (cov && agreed && +b.days > 45) probs.push("The agreed time for " + name + " is capped at 45 days.");
        rows.push({ cls: hi ? "hi" : "", cells: [name, TYPE[typ], amt, cov ? B.words(D) : "", P != null ? B.words(P) : "Unpaid", inYear] });
        work.push([name + ", " + T.money(amt), (cov ? TYPE[typ] + ", accepted " + B.words(A) + ", " + (agreed ? days + " days agreed" : "no written agreement: 15 days") + ", due by " + B.words(D) + ". " : "") + status, ""]);
      });

      if (!rows.length) return { empty: true, emptySub: probs[0] || "Add a bill: the supplier, the amount and the date you received the goods or services." };

      var net = dis - carried, ex = extraTax(v, net);
      var verdict;
      if (dis) verdict = "<em>" + T.money(dis) + "</em> won’t be deductible in 2026-27";
      else if (covered) verdict = "All your bills are <em>deductible</em> in 2026-27";
      else verdict = "<em>No</em> bills here are hit by the rule";
      var sub = [];
      if (ex.tax != null && net) sub.push((net > 0 ? "That adds " + T.money(ex.tax) + " to your tax" : "Your tax falls by " + T.money(-ex.tax)) + " for 2026-27.");
      if (!dis && risk) sub.push(T.money(risk) + " falls due after 31 March 2027, so it stays deductible this year. Pay by its date to avoid interest.");
      if (overdue) sub.push("Pay " + T.money(overdue) + " by 31 March 2027 to keep " + (overdue === dis ? "all of it" : "most of it") + ".");
      if (carried) sub.push(T.money(carried) + " of last year’s late bills, paid this year, is deductible now.");
      if (!sub.length && !dis && !risk) sub.push(covered ? "Every bill from a micro or small supplier was paid on time or by 31 March 2027." : "Medium enterprises, traders and suppliers not on Udyam are outside section 43B(h).");

      pay.sort(function (a, b) { return a.by - b.by || a.due - b.due || b.amt - a.amt; });
      var html = pay.length ? "<h3 class=\"biz-h\">Pay these first</h3><ol class=\"biz-pay\">" + pay.map(function (p) {
        return "<li><b>" + p.name + ": " + T.money(p.amt) + " by " + B.words(p.by) + "</b><span>" + p.why + "</span></li>";
      }).join("") + "</ol>" : "";

      var hints = [];
      if (late) hints.push("<b>Interest on late bills.</b> " + T.money(late) + " was paid late but within the year, so it stays deductible. The supplier can claim compound interest at three times the RBI bank rate for the delay (section 16 of the MSMED Act), and that interest is never deductible (section 23).");
      if (risk) hints.push("<b>Bills falling due after 31 March.</b> The rule is tested on 31 March: a bill whose time to pay hasn’t run out by then is not caught, whether or not it is paid by its date. Some advisers are more cautious, so pay these on time.");
      if (probs.length) hints.push(probs.join(" "));

      work.push(["Not deductible in 2026-27", "Paid late after 31 March, or unpaid and overdue on 31 March", dis]);
      if (carried) work.push(["Less last year’s bills paid this year", "Deductible in the year paid", -carried]);
      work.push(["Added to your income", "", net]);
      work.push(["Extra tax", ex.how, ex.tax == null ? "" : ex.tax]);

      return {
        verdict: verdict,
        sub: sub.join(" "),
        rows: [
          ["Bills from micro and small suppliers this year", covered],
          ["Not deductible in 2026-27", dis],
          overdue ? ["Of which unpaid: deductible if paid by 31 March 2027", overdue] : null,
          risk ? ["Not due until after 31 March 2027: deductible this year", risk] : null,
          carried ? ["Last year’s bills paid this year: deductible now", -carried] : null,
          claim ? ["Last year’s unpaid bills: deductible if paid by 31 March 2027", claim] : null,
          ["Extra tax for 2026-27", ex.tax == null ? "Add your income" : ex.tax],
          outside ? ["Bills outside the rule", outside] : null
        ].filter(Boolean),
        table: { head: ["Supplier", "Udyam", "Amount", "Pay by", "Paid", "2026-27"], rows: rows },
        html: html,
        hint: hints.join(" "),
        work: work,
        notes: ["Presumptive taxpayers, who don’t claim expenses, aren’t affected. Bills from medium enterprises, traders and suppliers not on Udyam are outside the rule.",
          ex.tax == null ? ex.how : "Extra tax: " + ex.how.charAt(0).toLowerCase() + ex.how.slice(1) + "."],
        n: { dis: dis, lost: lost, unpaid: overdue, risk: risk, carried: carried, claim: claim, covered: covered, outside: outside,
          net: net, extra: ex.tax == null ? -1 : ex.tax, pay: pay.length },
        share: dis ? T.money(dis) + " of my MSME bills won’t be deductible in 2026-27 unless I pay them by 31 March." : "My MSME bills are all deductible in 2026-27.",
        csv: [["Supplier", "Udyam", "Amount", "Pay by", "Paid", "2026-27"]].concat(rows.map(function (r) { return r.cells.map(function (c) { return typeof c === "number" ? c : T.strip(String(c)); }); }))
      };
    }
  });
})();
