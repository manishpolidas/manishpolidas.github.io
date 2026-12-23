/* Relocation allowance calculator: which parts of a transfer or relocation package are tax-free and which are taxed.
   Travel, goods and insurance on a transfer are exempt to the extent actually spent (Schedule III of the Income-tax Act, 2025
   with rule 280); hotel stays over 15 days, brokerage, lump sums without bills, interest-free deposits and a joining bonus are taxed. */
(function () {
  var T = TB.T, R = Math.round, M = T.money;
  // An employer's interest-free loans are not valued up to ₹2,00,000 in the aggregate: Income-tax Rules, 2026, rule 15(5),
  // Table IV, Sl. No. 1, column D(a) (the old rule 3(7)(i) had ₹20,000). employer-perks-tax-checker uses the same limit.
  var DEP_FREE = 200000;

  TB.tool({
    calc: function (v) {
      var rg = v.regime === "old" ? "old" : "new", join = v.kind === "join", mode = v.mode || "bills";
      var tr = v.travel, gd = v.goods, ins = v.insur, hc = v.hotel, hd = v.hotel_days, lump = v.lump, ls = Math.min(v.lump_spent, v.lump), bro = v.brok, dep = v.deposit, bon = v.bonus;
      var total = tr + gd + ins + hc + lump + bro + dep + bon;
      if (!total) return { empty: true, emptySub: "Enter at least one part of your package: fares, goods, hotel, a lump sum, brokerage, a deposit or a joining bonus." };
      if (v.lump_spent > v.lump) return { empty: true, emptySub: "The part of the lump sum you can show bills for is more than the lump sum. Lower it." };
      if (hc && !hd) return { empty: true, emptySub: "You entered a hotel cost: enter the number of days you stayed too." };
      if (hd > 365 || v.deposit_months > 12) return { empty: true, emptySub: "Check the days or months: a hotel stay or a deposit year can’t be longer than a year." };
      if (v.repaid > v.bonus) return { empty: true, emptySub: "The bonus you repay is more than the bonus you got. Lower it." };

      var proof = mode !== "cash" || v.bills; // bills in hand, or the employer paid or reimbursed them
      var rows = [], work = [], free = 0, tax = 0, S = v.salary;
      var add = function (name, amt, taxable, why) {
        if (!amt) return;
        taxable = Math.max(0, Math.min(amt, R(taxable)));
        free += amt - taxable; tax += taxable;
        rows.push({ cls: taxable ? "" : "mu", cells: [name, amt, amt - taxable, taxable, why] });
      };
      var moveWhy = join ? "Taxable. A move for a new job is not a transfer, so the transfer exemption may not apply; some employers still treat it as exempt, so ask payroll."
        : (proof ? "Tax-free to the extent actually spent, as expenses on transfer (Schedule III, rule 280)." : "Taxable until you show bills: the exemption covers only what you actually spent.");
      var moving = join || !proof;
      add("Travel and fares for you and family", tr, moving ? tr : 0, moveWhy);
      add("Packing and moving goods", gd, moving ? gd : 0, moveWhy);
      add("Insurance of goods in transit", ins, moving ? ins : 0, join || !proof ? moveWhy : "Part of the cost of moving goods, so tax-free with the bill. Payroll practice varies: confirm with your employer.");
      var hotel = 0, hv = 0;
      if (hc) {
        hv = R(0.24 * S * hd / 365);
        if (!join && hd <= 15) add("Temporary hotel stay, " + hd + " days", hc, 0, "Tax-free: hotel accommodation on transfer for up to 15 days in all is not valued as a perquisite (rule 15).");
        else {
          hotel = S ? Math.min(hc, hv) : hc;
          add("Temporary hotel stay, " + hd + " days", hc, hotel, (join ? "Taxable at the lower of the hotel bill and 24% of salary for the days (rule 15); the 15-day relief is for a transfer." : "Over 15 days, so the whole stay is valued: the lower of the hotel bill and 24% of salary for the days (rule 15).") + (S ? "" : " Enter your salary for the 24% test; until then the full bill is counted."));
        }
      }
      if (lump) {
        var lf = moving ? 0 : ls;
        add("Lump-sum relocation or settling-in allowance", lump, lump - lf, join ? "Taxable as salary." : (lf ? "Tax-free up to the " + M(lf) + " you spent on the move and can show bills for; the rest is salary." : "Taxable as salary: an allowance with no bills for the move is not exempt."));
      }
      add("Brokerage paid for you", bro, bro, "Taxable: your employer is meeting a personal bill of yours (perquisite).");
      var di = 0;
      if (dep) {
        var rate = v.rate / 100, mo = v._given.deposit_months ? v.deposit_months : 12;
        if (dep <= DEP_FREE) add("Rent deposit paid for you", dep, 0, "Not taxed: interest-free loans from your employer of ₹2 lakh or less in all are not valued (rule 15). Count any other loan from your employer towards the ₹2 lakh.");
        else if (!v._given.rate) add("Rent deposit paid for you", dep, 0, "Interest-free loan: the taxable part is notional interest at the SBI rate. Enter that rate to count it.");
        else { di = R(dep * rate * mo / 12); add("Rent deposit paid for you", dep, di, "A deposit you will get back or repay is an interest-free loan: the notional interest at the SBI rate (" + T.pct(rate, 2) + " for " + mo + " months) is taxed, not the deposit."); }
      }
      add("Joining or relocation bonus", bon, bon, "Taxable as salary, however it is paid.");

      var base = S ? TB.tax.compute({ regime: rg, salary: S, age: v.age, dedOld: v.ded }) : null;
      var withR = S ? TB.tax.compute({ regime: rg, salary: S + tax, age: v.age, dedOld: v.ded }) : null;
      var extra = S ? withR.total - base.total : 0;
      var rep = Math.min(v.repaid, bon), claw = 0;
      if (rep && S) claw = withR.total - TB.tax.compute({ regime: rg, salary: S + tax - rep, age: v.age, dedOld: v.ded }).total;

      work.push(["Your package", "All items added", total], ["Tax-free", "Items exempt under the transfer rules or not valued", free], ["Taxable", "Added to your salary for the year", tax]);
      if (S) work.push(["Tax on salary alone", "Gross salary " + M(S) + " in the " + rg + " regime", base.total], ["Tax with the taxable part", "Salary plus " + M(tax), withR.total], ["Extra tax", "Difference, cess included", extra]);
      if (rep && S) work.push(["Tax saved if you repay " + M(rep) + " in the same tax year", "The taxable amount falls by the bonus repaid", -claw]);

      var papers = ["Offer or transfer letter and the relocation policy, which show whether it is a transfer.", "Original bills and tickets, with dates and the old and new city.",
        "Packers and movers invoice and the transit insurance policy.", "Hotel invoices and the check-in and check-out dates.", "Rent agreement and brokerage receipt, if your employer paid them.",
        "Your claim form, and the Form 130 or payslip line that shows what payroll treated as taxable."];
      if (bon) papers.push("The bonus repayment clause, and the bank record and receipt if you repay it.");
      var html = "<h3 class=\"sx-h\">Papers to keep</h3><ul class=\"bullets\">" + papers.map(function (p) { return "<li>" + p + "</li>"; }).join("") + "</ul>";
      if (bon) html += "<h3 class=\"sx-h\">If you leave early and repay the bonus</h3><p>Tax was deducted when the bonus was paid. If you repay it in the same tax year, your employer can adjust your salary and TDS" + (claw ? ": that is worth about " + M(claw) + " here" : "") + ". If you repay it in a later year, the law has no simple provision to take that tax back, so keep the receipt and ask a chartered accountant before you claim anything. Check whether your agreement asks for the gross or the after-tax amount.</p>";

      var hint = "";
      if (join) hint = "<b>New job, not a transfer.</b> The tax-free rules are written for employees transferred by an employer. For a move on joining, this page counts the moving costs as taxable, the cautious reading. Many employers still pay them tax-free: ask payroll on what basis.";
      else if (!proof) hint = "<b>No bills yet.</b> An allowance you can’t back with bills is taxed. Keep the bills, and your employer or your return can treat what you spent as exempt.";
      else if (hc && hd > 15) hint = "<b>Hotel over 15 days.</b> The 15-day relief is lost for the whole stay, not just the days after day 15.";

      return {
        verdict: tax ? "<em>" + M(tax) + "</em> of your " + M(total) + " package is taxable" : "All of your <em>" + M(total) + "</em> package is tax-free",
        sub: (S ? (extra ? "That adds about " + M(extra) + " to your tax for the year, cess included." : "It adds no tax at your income.") : "Enter your gross salary to see the extra tax.") + " Tax-free: " + M(free) + ".",
        table: { head: ["Item", "Amount", "Tax-free", "Taxable", "Why"], rows: rows, foot: ["Total", total, free, tax, ""] },
        rows: [["Tax-free", free], ["Taxable", tax], S ? ["Extra tax this year", extra] : null],
        hint: hint, html: html, work: work,
        notes: ["Rule numbers are from the Income-tax Rules, 2026 as listed under sources; the hotel valuation and the 15-day relief should be checked against the notified text. See a chartered accountant for a large package or a mix of direct and cash payments."],
        n: { total: total, free: free, taxable: tax, extra: extra, claw: claw, hotel: hotel, hv: hv, deposit: di },
        share: "My relocation package: " + M(tax) + " taxable, " + M(free) + " tax-free.",
        csv: [["Item", "Amount", "Tax-free", "Taxable"]].concat(rows.map(function (x) { return x.cells.slice(0, 4); }))
      };
    }
  });
})();
