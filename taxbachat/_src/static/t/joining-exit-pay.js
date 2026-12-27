/* Joining and exit payment head checker: section 18(1) of the Income-tax Act, 2025, "profits in lieu of salary"
   ((a) compensation on termination or change of terms, (b) amounts before joining or after leaving employment with
   the payer, (c) other payments from an employer or a fund), section 18(2) exclusions (Schedule II Sl. No. 3, 4, 8 and
   Schedule III Sl. No. 11), and section 26(2)(h)(i) for a non-compete sum from someone who never employed you.
   Tax estimate: extra slab tax with cess on the payment over the other income (TB.tax.compute), no section 19 limits.
   See tools/joining_exit_pay.py for the quotes. */
(function () {
  var T = TB.T, M = T.money;
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var NAME = { join: "joining bonus", noncomp: "non-compete payment", term: "compensation for the job ending",
    modif: "compensation for a change in the terms", exit: "payment after leaving", fund: "fund payment" };
  var FUNDX = { spf: ["Schedule II Sl. No. 3", "a payment from a statutory or Central Government provident fund"],
    rpf: ["Schedule II Sl. No. 4", "the accumulated balance of a recognised provident fund"],
    saf: ["Schedule II Sl. No. 8", "a payment from an approved superannuation fund"] };

  function tax(rg, age, inc) {
    var r = TB.tax.compute({ regime: rg, year: "2026-27", age: Math.max(0, age), other: Math.max(0, inc), std: 0 });
    return r.total;
  }

  TB.tool({
    calc: function (v) {
      var kind = NAME[v.kind] ? v.kind : "", payer = v.payer === "other" ? "other" : "emp",
        when = v.when === "during" || v.when === "after" ? v.when : "before", amt = v.amt || 0;
      if (!kind) return { empty: true, emptySub: "Choose the kind of payment." };
      if (kind === "fund" && !v.fund) return { empty: true, emptySub: "Choose which fund pays it." };
      var head = "Salaries", where = "", why = "", lieu = 1, notes = [], nx = [];

      if (kind === "fund") {
        if (FUNDX[v.fund]) {
          lieu = 0; head = "Not profits in lieu of salary";
          where = "Section 18(2)(" + ({ spf: "a", rpf: "b", saf: "c" })[v.fund] + ")";
          why = "Section 18(2) leaves out " + FUNDX[v.fund][1] + " (" + FUNDX[v.fund][0] + "). Whether it is fully tax-free " +
            "depends on the conditions in that Schedule entry.";
          nx.push(["epf-withdrawal-tax-calculator", "EPF withdrawal: is it taxed?"]);
        } else if (v.fund === "own") {
          lieu = 0; head = "Not profits in lieu of salary";
          where = "Section 18(1)(c)(ii)";
          why = "Only the part of a fund payment that is not your own contributions or the interest on them is profits in " +
            "lieu of salary. How your own part and its interest are taxed is not worked out here.";
        } else {
          where = "Section 18(1)(c)(ii)";
          why = "A payment from a provident or other fund, to the extent it is not your own contributions or the interest on them.";
        }
      } else if (payer === "other") {
        lieu = 0;
        if (kind === "noncomp") {
          head = "Business income or capital gains, not salary";
          where = "Section 26(2)(h)(i)";
          why = "Section 18(1)(b) covers amounts from a person whose employment you join or left. A sum for not carrying " +
            "on an activity in relation to a business or profession is business income under section 26(2)(h)(i), unless " +
            "it is for transferring the right to carry on the business, which is taxed under \"Capital gains\".";
          nx.push(["income-heads-finder", "Which head is each of your incomes under?"]);
        } else {
          head = "Not salary under section 18";
          where = "Section 18(1)";
          why = "Each part of section 18(1) needs the payer to be your employer, your former employer, or the person whose " +
            "employment you are joining or left. A payment from someone else falls under another head, or none.";
          nx.push(["income-heads-finder", "Find the head of this income"]);
        }
      } else if (kind === "term" || kind === "modif") {
        where = "Section 18(1)(a)(" + (kind === "term" ? "i" : "ii") + ")";
        why = "Compensation from your employer or former employer at or in connection with the " +
          (kind === "term" ? "termination of your employment" : "modification of the terms and conditions of your employment") + ".";
        if (kind === "term") notes.push("Retrenchment compensation and voluntary retirement payments: section 19(1) Table Sl. No. 10 and 12 take part off, up to the limits there. The estimate below does not.");
      } else if (when === "before") {
        where = "Section 18(1)(b)(i)";
        why = "Any amount received from a person before joining employment with that person.";
      } else if (when === "after") {
        where = "Section 18(1)(b)(ii)";
        why = "Any amount received from a person after your employment with that person ends.";
      } else {
        where = "Section 18(1)(c)(i)";
        why = "A payment from your employer while you work there: profits in lieu of, or in addition to, salary (section 16(f)), taxed with the rest of your salary.";
      }

      var n = { lieu: lieu, salary: head === "Salaries" ? 1 : 0, tax: 0 };
      var rows = [["Payment", NAME[kind]], ["Where in the Act", where], ["Head", head]];
      var work = [["Payment", NAME[kind] + (payer === "other" ? ", from someone you never worked for" : ""), amt]];
      var taxed = head === "Salaries" || /^Business/.test(head), extra = 0;
      if (taxed && amt) {
        var rg = v.regime === "old" ? "old" : "new", age = v.age || 0, inc = v.inc || 0;
        var t0 = tax(rg, age, inc), t1 = tax(rg, age, inc + amt);
        extra = t1 - t0;
        n.tax = Math.round(extra); n.t0 = Math.round(t0); n.t1 = Math.round(t1);
        work.push(["Tax on your other income", M(inc) + ", " + rg + " regime, with cess", Math.round(t0)],
          ["Tax with the payment added", M(inc + amt), Math.round(t1)],
          ["Extra tax from the payment", "Estimate", Math.round(extra)]);
        rows.push(["Estimated extra tax", Math.round(extra)]);
      }
      if (head === "Salaries") {
        notes.push("Relief under section 157(1)(c) is open where profits in lieu of salary push the year into a higher rate. Rule 73 has a formula only for compensation on termination; for other receipts, rule 73(2) leaves it to the Board.");
        if (kind === "term") nx.push(["retirement-lumpsum-relief-calculator", "Relief on compensation on termination (rule 73)"]);
        nx.push(["advance-salary-relief-calculator", "Salary paid in advance: relief calculator"]);
        if (kind === "join") notes.push("A joining bonus you must repay if you leave early: section 18 does not deal with the refund, and this page does not work it out.");
      }
      if (!taxed) notes.push("No tax estimate: the payment is not taxed as salary here, and its own head is not worked out on this page.");

      var verdict = head === "Salaries" ? "Taxed as <em>salary</em>: profits in lieu of salary" :
        /^Business/.test(head) ? "<em>Not salary</em>: business income or capital gains" : "<em>Not</em> profits in lieu of salary";
      var sub = where + ". " + (taxed && amt ? "About " + M(Math.round(extra)) + " extra tax with cess on " + M(amt) + "." : "");
      return {
        verdict: verdict,
        sub: sub,
        html: "<p>" + why + "</p>",
        rows: rows,
        work: work,
        notes: notes,
        hint: "Information, not advice. Reads section 18 of the Income-tax Act, 2025. The estimate ignores the section 19 limits and any relief. Nothing you enter leaves this browser.",
        next: nx.length ? "<div class=\"nx\"><p><b>Next steps</b></p><ul>" + nx.map(function (x) { return "<li>" + a(x[0], x[1]) + "</li>"; }).join("") + "</ul></div>" : "",
        n: n
      };
    }
  });
})();
