/* Form 123 perquisite statement checker: which form is due (Income-tax Rules, 2026, rule 204(2)), the sum on each line,
   the statement against the payslips and against Form 130, the tax on the gap (TB.tax.compute) and a letter to the
   employer. Figures from tools/form_123.py through TB.T.data(). Free text is escaped before it is shown. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, K = D.kinds, esc = TB.esc;
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var P = function (x) { return T.strip(M(x)); };
  var ul = function (a) { return '<ul class="ff-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };

  function calc(v) {
    var G = v._given || {}, has = function (id) { return !!G[id]; };
    var sal = amt(v.salary), n = { due: 0, bad: 0, st: 0, ps: 0, gap: 0, extra: 0 };
    if (!sal) return { empty: true, emptySub: "Enter your salary for the year, as rule 15 counts it.", n: n };
    var over = sal > R.limit, form = /^(f130|f12|none)$/.test(v.form) ? v.form : "f123", Y = D.year;
    n.due = over ? 123 : 130;
    var bad = [], ask = [], notes = [], formLine, formOk = true;

    // 1. The form
    if (over) {
      if (form === "f123") formLine = "Form 123, as due: your salary is over " + M(R.limit);
      else {
        formOk = false;
        formLine = "Form 123 is due: your salary is over " + M(R.limit);
        ask.push((form === "none" ? "I have not received a statement of my perquisites." : form === "f12" ? "The statement I received is in Form 12BA, the form used under the earlier rules." : "My perquisites are shown only in the columns of Form 130.") +
          " As my salary for the year is more than " + P(R.limit) + ", rule 204(2)(b) of the Income-tax Rules, 2026 asks for the statement in Form No. 123. Please issue it.");
      }
    } else if (form === "f130") formLine = "The columns of Form 130, as due: your salary is " + M(R.limit) + " or less";
    else if (form === "f123") formLine = "Form 130 columns are due at " + M(R.limit) + " or less; a Form 123 is more than you need";
    else {
      formOk = false;
      formLine = "The columns of Form 130 are due: your salary is " + M(R.limit) + " or less";
      ask.push((form === "f12" ? "The statement I received is in Form 12BA, the form used under the earlier rules." : "I have not received the particulars of my perquisites.") +
        " Rule 204(2)(a) of the Income-tax Rules, 2026 asks for them in the relevant columns of Form No. 130. Please issue it with those columns filled in.");
    }

    // 2. The lines
    var rows = [], work = [], links = {}, st = 0, ps = 0, cs = 0, compared = 0, seen = 0;
    T.list(v, "pq").forEach(function (r) {
      var i = r._i, hV = has("val_" + i), hR = has("rec_" + i), hT = has("tax_" + i), hP = has("pay_" + i), hQ = has("cut_" + i);
      if (!hV && !hT && !hP) return;
      seen++;
      var k = K[r.kind] ? r.kind : "other", nm = K[k][0] + (String(r.name || "").trim() ? " (" + String(r.name).trim().slice(0, 60) + ")" : "");
      var val = amt(r.val), rec = amt(r.rec), want = Math.max(0, val - rec), on = hV || hT, tax = hT ? amt(r.tax) : on ? want : 0, say = [];
      if (hV && hT && Math.abs(want - tax) > R.near) {
        say.push("the sum is off by " + P(Math.abs(want - tax)));
        ask.push(nm + ": value " + P(val) + " less " + P(rec) + " recovered from me is " + P(want) + ", but the taxable amount shown is " + P(tax) + ".");
      }
      if (hP) {
        var pay = amt(r.pay); compared++; ps += pay; cs += tax;
        if (!on) { say.push("on your payslips, not on the statement"); ask.push(nm + ": my payslips show " + P(pay) + " as taxable for the year, but it is not on the statement."); }
        else if (Math.abs(tax - pay) > R.near) {
          say.push("statement " + (tax > pay ? "higher" : "lower") + " by " + P(Math.abs(tax - pay)));
          ask.push(nm + ": the statement shows " + P(tax) + " as taxable, but my payslips add up to " + P(pay) + ".");
        }
      }
      if (hQ && on && Math.abs(amt(r.cut) - rec) > R.near) {
        say.push("payslips show " + P(amt(r.cut)) + " cut from pay");
        ask.push(nm + ": my payslips show " + P(amt(r.cut)) + " recovered from my pay, but the statement shows " + P(rec) + ".");
      }
      st += tax;
      if (say.length) { bad.push(nm); links[k] = 1; }
      rows.push({ cls: say.length ? "hi" : "", cells: [esc(nm), on ? val : "-", on ? rec : "-", on ? tax : "-", hP ? amt(r.pay) : "-", say.length ? esc(say.join("; ")) : hP ? "Matches" : "Sum is right; not compared"] });
      work.push([esc(nm), hV ? M(val) + " less " + M(rec) + " recovered" : "As typed", tax]);
    });
    if (!seen && formOk) return { empty: true, emptySub: "Enter at least one line from the statement or your payslips.", n: n };

    // 3. The totals
    var tot = [];
    if (has("stot") && seen) {
      if (Math.abs(amt(v.stot) - st) > R.near) {
        tot.push("Total on the statement"); bad.push("Total");
        ask.push("The total taxable value on the statement is " + P(amt(v.stot)) + ", but its lines add up to " + P(st) + ".");
      }
    }
    var ref = has("stot") ? amt(v.stot) : st;
    if (has("f130") && (seen || has("stot"))) {
      if (Math.abs(amt(v.f130) - ref) > R.near) {
        tot.push("Form 130"); bad.push("Form 130");
        ask.push("Form No. 130 shows perquisites of " + P(amt(v.f130)) + ", but the statement comes to " + P(ref) + ".");
      }
    }
    work.push(["Taxable value, all lines", "", st]);
    if (has("stot")) work.push(["Total printed on the statement", "", amt(v.stot)]);
    if (has("f130")) work.push(["Perquisites on Form 130", "", amt(v.f130)]);

    // 4. The tax on the gap, for the lines that have a payslip figure
    var gap = cs - ps, rg = v.regime === "old" ? "old" : "new";
    if (compared) {
      var o = { regime: rg, year: TB.year() }, tx = function (x) { return TB.tax.compute(Object.assign({ salary: sal + x }, o)).total; };
      n.extra = tx(cs) - tx(ps);
      work.push(["Taxable on the statement, lines compared", "", cs], ["Taxable on your payslips", "", ps], ["Gap", "", gap],
        [n.extra < 0 ? "Less tax on the gap" : "Tax on the gap", rg === "old" ? "Old regime" : "New regime", n.extra]);
      if (gap > R.near) notes.push("If the statement is right, your payslips left out " + M(gap) + ". TDS may be short by about " + M(n.extra) + ", which you would pay with your return.");
      if (gap < -R.near) notes.push("If the statement is right, your payslips counted " + M(-gap) + " too much. Tax on it is about " + M(-n.extra) + "; extra TDS comes back as a refund when you file.");
    }
    if (seen > compared) notes.push("Lines with no payslip figure are checked for the sum only. Many payslips leave perks out: ask payroll for its perquisite working.");
    notes.push("A gap of up to " + M(R.near) + " is treated as rounding. This page checks the sums and the match, not whether each perk was valued correctly.");
    notes.push("Information, not advice.");

    n.bad = bad.length; n.st = st; n.ps = ps; n.gap = gap; n.asks = ask.length; n.formOk = formOk ? 1 : 0;
    var verdict = !ask.length ? "The form is right and <em>every line adds up</em>" : (!formOk && !bad.length) ? (over ? "Ask for <em>Form 123</em>" : "Ask for the perk columns of <em>Form 130</em>")
      : "<em>" + bad.length + (bad.length === 1 ? " mismatch" : " mismatches") + "</em> to ask your employer about";
    var html = "";
    if (ask.length) {
      var letter = "To: Payroll / HR\nSubject: Statement of perquisites for tax year " + Y + "\n\nDear Sir or Madam,\n\n" +
        "I have checked the statement of my perquisites for tax year " + Y + " with my payslips. Please look at the following:\n\n" +
        ask.map(function (x, i) { return (i + 1) + ". " + x; }).join("\n") +
        "\n\nSection 392(5)(a) of the Income-tax Act, 2025 asks for correct and complete particulars of perquisites and their value. " +
        "Please send me a corrected statement, or the working for each line, and correct Form No. 130 and the TDS statement if they are affected.\n\nThank you.\n\n[Your name]\n[Employee code]\n[Date]";
      html = '<p><b>Letter to your employer</b></p><textarea id="ff-letter" class="ff-m" readonly aria-label="Letter to your employer">' + esc(letter) + "</textarea>" +
        '<p class="ff-k"><button type="button" class="btn ghost small" data-copy-from="ff-letter">Copy letter</button></p>';
    }
    var nx = [];
    Object.keys(links).forEach(function (k) { if (K[k][1]) nx.push('Work out the value: <a href="' + TB.base + K[k][1] + '/">' + esc(K[k][2]) + "</a>"); });
    nx.push(ask.length ? "Send the letter before you file, and keep the reply with your payslips." : "Keep the statement with your payslips and Form 130.");
    nx.push('Then check the rest of the certificate with the <a href="' + TB.base + 'form-16-reader/">Form 16 reader</a>.');
    return {
      n: n, verdict: verdict,
      sub: formLine + "." + (tot.length ? " Totals to check: " + tot.join(", ") + "." : ""),
      rows: [["Form due", over ? "Form 123" : "Form 130 columns"], ["Taxable value on the statement", st], compared ? ["Taxable value on your payslips", ps] : null, compared ? ["Gap", gap] : null],
      table: seen ? { head: ["Perk", "Value", "Recovered", "Taxable", "Payslips", "Result"], rows: rows, foot: ["Total", "", "", st, compared ? ps : "-", ""] } : null,
      html: html, work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(nx) + "</div>",
      share: ask.length ? "Perquisite statement check: " + ask.length + (ask.length === 1 ? " point" : " points") + " to raise with payroll." : "Perquisite statement check: everything matches."
    };
  }

  TB.calc["form-123-perquisite-statement-checker"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "form-123-perquisite-statement-checker") TB.tool({ calc: calc });
})();
