/* Death benefits to family: tax sorter (tools/family_dues.py, with the Act text read). Splits what a family receives after
   an employee's death into tax-free, taxed and "check first", and says whose return each goes in. Gratuity: Schedule III
   Sl. No. 38, up to section 19(1) Table Sl. Nos. 3 to 6; government and local authority also section 93(1)(h).
   Superannuation: Schedule II Sl. No. 8(a), (c). Family pension: section 93(1)(d). Career limit from TB.leave.CAP. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = Math.round, SLUG = "death-benefits-to-family-tax-sorter";
  var amt = function (x) { return +x > 0 ? R(+x) : 0; };
  var ul = function (a) { return '<ul class="fdu-l"><li>' + a.join("</li><li>") + "</li></ul>"; };
  var MINE = "Receiver's return", FINAL = "The employee's final return";

  function calc(v) {
    var g = amt(v.grat), sup = amt(v.sup), pen = amt(v.pen), lv = amt(v.leave), sal = amt(v.sal), misc = amt(v.misc);
    var total = g + sup + pen + lv + sal + misc, zero = { total: 0, exempt: 0, mine: 0, fin: 0, check: 0 };
    if (!total) return { empty: true, emptySub: "Enter at least one amount the family received.", n: zero };
    var pay = amt(v.pay), yrs = +v.yrs > 0 ? +v.yrs : 0, full = v.emp === "govt" || v.emp === "loc" || v.emp === "def";
    var named = v.who !== "hus" && v.who !== "oth", cov = String(v.cov) !== "0";
    if (g && !full && named && !(pay && yrs)) return { empty: true, emptySub: "Enter the last monthly pay and years of service to work out the tax-free gratuity.", n: zero };

    var rows = [], work = [], notes = [], steps = [], gEx = 0;
    // each row: name, received, tax-free, taxed, check first, whose return, why
    var add = function (name, a, ex, tx, ck, whose, why) { if (a) rows.push([name, a, ex, tx, ck, whose, why]); };

    if (g) {
      var why;
      if (full && (named || v.emp !== "def")) {
        gEx = g;
        why = named ? "Schedule III Sl. No. 38: the whole amount" : "Section 93(1)(h): all of it is deducted, whoever receives it";
      } else if (!named) why = "Schedule III Sl. No. 38 names only the widow, children and dependants";
      else {
        var n = TB.leave.yearsCounted(yrs, cov), f = cov ? pay * 15 / 26 * n : pay / 2 * n, lim = TB.leave.CAP.gratuity;
        gEx = R(Math.min(g, f, lim));
        why = "Schedule III Sl. No. 38, up to the limit in section 19(1) Table Sl. No. " + (cov ? "5" : "6");
        work.push(["Gratuity formula", cov ? M(pay) + " × 15 ÷ 26 × " + n + " years" : "Half of " + M(pay) + " × " + n + " completed years", R(f)],
          ["Notified limit", "Over the employee's career", lim], ["Gratuity received", "", g], ["Tax-free gratuity", "The least of the three", gEx]);
        notes.push("If the employee had tax-free gratuity from an earlier job, the limit left is smaller.");
      }
      add("Gratuity", g, gEx, g - gEx, 0, MINE, why);
      if (g > gEx) notes.push("The taxed part of the gratuity is our reading: the exemption stops there, so the rest is taken as the receiver's other income. The Act does not say so in words. Check with a tax adviser.");
      if (v.who === "hus") notes.push("The gratuity entry names the widow, not the widower. A husband counts if he depended on the employee.");
    }
    var ap = String(v.appr) !== "0";
    add("Superannuation fund", sup, ap ? sup : 0, 0, ap ? 0 : sup, MINE, ap ? "Schedule II Sl. No. 8: paid on the member's death" : "The exemption is only for an approved fund");

    var cap = D.cap[v.rg === "old" ? "old" : "new"], ded = 0;
    if (pen && !v.duty) {
      ded = R(Math.min(pen / 3, cap));
      work.push(["Family pension", "", pen], ["Less: deduction", "A third or " + M(cap) + ", whichever is less (" + (v.rg === "old" ? "old" : "new") + " regime)", -ded], ["Taxed family pension", "", pen - ded]);
    }
    add("Family pension", pen, v.duty ? pen : ded, v.duty ? 0 : pen - ded, 0, MINE, v.duty ? "Schedule III Sl. Nos. 15 and 16, if the conditions are met" : "Other income, less the section 93(1)(d) deduction");
    add("Leave pay", lv, 0, 0, lv, "Check first", "The exemption covers an employee at retirement; the Act is silent on the family");
    add("Unpaid salary", sal, 0, sal, 0, FINAL, "Salary due before the death (section 15(1)(a)), filed by the legal heir (section 302)");
    add("Anything else", misc, 0, 0, misc, "Check first", "Not covered on this page");

    var sum = function (i, whose) { return rows.reduce(function (s, r) { return s + (!whose || r[5] === whose ? r[i] : 0); }, 0); };
    var ex = sum(2), mine = sum(3, MINE), fin = sum(3, FINAL), ck = sum(4);

    if (pen && v.duty) steps.push("Check the tax-free family pension on the defence gallantry and operational pension checker, and keep the certificate.");
    if (mine) steps.push("Show " + M(mine) + " as other income in the receiver's own return.");
    if (ex) steps.push("Show the tax-free amounts as exempt income, and keep the employer's and trustees' statements.");
    if (sal) steps.push("Register as legal heir on the e-filing portal and put the unpaid salary in the final return.");
    if (lv) steps.push("Ask the employer in writing how it treated the leave pay for tax.");
    if (misc) steps.push("Keep the letter for each other payment: provident fund, insurance and ex gratia money follow different rules.");
    if (sup && !ap) steps.push("Ask the trustees whether the superannuation fund is approved.");
    notes.push("Information, not advice.");

    var bits = [];
    if (mine) bits.push(M(mine) + " is taxed in the receiver's return");
    if (fin) bits.push(M(fin) + " goes in the employee's final return");
    if (ck) bits.push(M(ck) + " needs checking first");
    return {
      n: { total: total, exempt: ex, mine: mine, fin: fin, check: ck, grat: gEx, ded: ded },
      verdict: "Tax-free: <em>" + M(ex) + "</em> of " + M(total),
      sub: bits.length ? bits.join("; ") + "." : "Nothing you entered is taxed.",
      rows: [["Received", total], ["Tax-free", ex], ["Taxed, receiver", mine], ["Taxed, final return", fin], ["Check first", ck]],
      html: "<h3>Each amount</h3>" + T.table({ head: ["Amount", "Received", "Tax-free", "Taxed", "Check first", "Whose return", "Why"], rows: rows.map(function (r) { return { cells: r }; }) }),
      work: work, notes: notes,
      next: "<p><b>Next steps</b></p>" + ul(steps),
      share: "Money paid to the family after a death, " + TB.year() + ": " + T.strip(M(ex)) + " of " + T.strip(M(total)) + " is tax-free.",
      csv: [["Amount", "Received", "Tax-free", "Taxed", "Check first", "Whose return", "Why"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
