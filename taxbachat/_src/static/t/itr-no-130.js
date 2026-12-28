/* File without Form 130 or Form 16 (tools/itr_no_130.py): adds up salary and TDS from payslips, compares them with the tax department's statement,
   lists what is missing and drafts a request to the employer to edit and send. No tax is worked out here. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), SLUG = "itr-without-form-130", NEAR = D.near, esc = TB.esc;
  var P = function (x) { return T.strip(M(x)); };
  var amt = function (x) { return Math.max(0, Math.round(+x || 0)); };
  var ul = function (a) { return '<ul class="n130-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var mon = function (k) { return k + (k === 1 ? " month" : " months"); };

  function calc(v) {
    var G = v._given || {}, y = +v.yr || 0, n = { sal: 0, tds: 0, months: 0, todo: 0 };
    if (!y) return { empty: true, emptySub: "Choose the year of the salary.", n: n };
    var bad = function (s) { return { n: n, verdict: "Check the payslips", sub: s }; };
    var Y = y + "-" + String(y + 1).slice(2), isNew = y >= 2026, form = isNew ? "Form 130" : "Form 16", stmt = isNew ? "Form 168" : "Form 26AS";
    var now = String(v._today || TB.todayIST()), over = now > (y + 1) + "-03-31", due = "15 June " + (y + 1), late = !isNew || now > (y + 1) + "-06-15";

    var groups = T.list(v, "ps").filter(function (r) { return amt(r.pg) || amt(r.pt); }), work = [], i, r, k;
    for (i = 0; i < groups.length; i++) {
      r = groups[i]; k = G["pn_" + r._i] ? amt(r.pn) : 1;
      if (!k || k > 12) return bad("In each group, the number of months must be from 1 to 12.");
      if (amt(r.pt) > amt(r.pg)) return bad("In one group the TDS is more than the pay. Look at those two figures again.");
      n.months += k; n.sal += k * amt(r.pg); n.tds += k * amt(r.pt);
      work.push([mon(k) + " of pay", k + " × " + M(amt(r.pg)) + " gross, with " + k + " × " + M(amt(r.pt)) + " of TDS", k * amt(r.pg)]);
    }
    var bon = amt(v.bon), bont = amt(v.bont);
    if (bont > bon) return bad("The TDS on the bonus is more than the bonus. Look at those two figures again.");
    if (!n.months && !bon) return { empty: true, emptySub: "Add the gross pay and TDS from your payslips.", n: n };
    if (n.months > 12) return bad("Your groups add up to " + n.months + " months. A tax year has 12, April to March, so one month may be counted twice.");
    var wk = G.wk ? amt(v.wk) : 0;
    if (G.wk && (!wk || wk > 12)) return bad("The months you worked must be from 1 to 12.");
    if (wk && n.months > wk) return bad("You worked " + mon(wk) + ", but the groups add up to " + n.months + ". One of the two needs a change.");
    n.sal += bon; n.tds += bont;
    if (bon) work.push(["Bonus and other pay", bont ? "With " + M(bont) + " of TDS" : "", bon]);
    work.push(["Salary for the year", "", n.sal], ["TDS for the year", "", n.tds]);

    // What is missing or does not match: `todo` is shown, `ask` goes in the request.
    var todo = [], ask = [], notes = [], rows = [], hasS = !!G.ss, hasT = !!G.st, ss = amt(v.ss), st = amt(v.st);
    var lost = wk ? wk - n.months : over ? 12 - n.months : 0;
    n.lost = lost;
    n.noTds = !n.tds && !(hasT && st) ? 1 : 0;

    if (n.noTds) ask.push("No tax seems to have been cut from my salary. Please confirm this, and send me a salary statement for " + Y + " that shows my total pay.");
    else if (late) ask.push("Please send me my " + form + " for " + Y + ".");
    else ask.push("Please send me my " + form + " for " + Y + " when it is ready. It is due by " + due + ".");

    if (lost > 0) {
      todo.push("<b>Payslips for " + mon(lost) + ".</b> You entered " + n.months + " of " + (wk || 12) + ". Your totals are too low until you add them." + (wk ? "" : " If you worked for only part of the year, type the months at the top."));
      ask.push("I do not have my payslips for " + (lost === 1 ? "[month]" : "[months]") + ". Please send me copies.");
    }
    var sGap = ss - n.sal, tGap = st - n.tds;
    if (hasS) rows.push({ cls: Math.abs(sGap) > NEAR ? "hi" : "", cells: ["Salary", n.sal, ss, sGap] });
    if (hasT) rows.push({ cls: Math.abs(tGap) > NEAR ? "hi" : "", cells: ["TDS", n.tds, st, tGap] });
    if (!hasS || !hasT) todo.push("<b>The " + (!hasS && !hasT ? "figures" : !hasT ? "TDS" : "salary") + " in the statement.</b> Open " + stmt + " on incometax.gov.in and type what it shows from this employer.");
    var soon = lost > 0 ? " The missing payslips may explain it." : "";
    if (hasT && tGap < -NEAR) {
      n.short = -tGap;
      todo.push("<b>" + M(-tGap) + " of TDS is not in the statement.</b> Credit normally follows the statement, so ask the employer to put it right before you file." +
        (now < (y + 1) + "-06-01" ? " January to March may simply not be there yet: that quarter is reported by the end of May." : ""));
      ask.push("My payslips show " + P(n.tds) + " of TDS, but " + stmt + " shows " + P(st) + ". Please check that all of it was paid in and reported, and correct your TDS statement if needed.");
    } else if (hasT && tGap > NEAR) {
      todo.push("<b>The statement shows " + M(tGap) + " more TDS than your payslips.</b>" + (soon || " Look for a payslip or bonus slip you missed."));
      if (!soon) ask.push(stmt + " shows " + P(st) + " of TDS, but my payslips add up to " + P(n.tds) + ". Please tell me which months the difference is from.");
    }
    if (hasS && sGap > NEAR) {
      todo.push("<b>The statement shows " + M(sGap) + " more salary than your payslips.</b>" + (soon || " Look for a bonus, arrears, leave pay or a perk. Do not leave it out of your return."));
      if (!soon) ask.push(stmt + " shows " + P(ss) + " of salary, but my payslips add up to " + P(n.sal) + ". Please tell me what the difference is.");
    } else if (hasS && sGap < -NEAR) {
      todo.push("<b>Your payslips show " + M(-sGap) + " more salary than the statement.</b> Use the higher figure if you were really paid it, or it was due to you.");
      ask.push("My payslips add up to " + P(n.sal) + " of salary, but " + stmt + " shows " + P(ss) + ". Please check what you reported.");
    }
    if (v.perk) { todo.push("<b>The value of your perk.</b> It is taxed as salary, and payslips often leave it out."); ask.push("Please tell me the value you counted for [car, house or other perk], and whether it is part of the salary you reported."); }
    if (v.job2) todo.push("<b>Your other employer.</b> These totals are for one employer. Add the other one’s salary and TDS in your return too.");
    n.todo = todo.length; n.ask = ask.length;

    if (!over) notes.push("Tax year " + Y + " runs to 31 March " + (y + 1) + ", so these are your totals so far. You file after it ends.");
    if (over && !wk && !lost) notes.push("We took it that you worked for this employer all year.");
    if (!isNew) notes.push("For " + Y + " the paper is Form 16, under the 1961 Act. Employers usually give it by the middle of June after the year ends.");
    else if (!late) notes.push("Your employer is not late yet: Form 130 is due by " + due + ".");
    if (n.noTds) notes.push("The law asks for a certificate from a person who cut tax. If none was cut, a yearly salary statement does the job.");

    var t = "Subject: " + (n.noTds ? "My salary statement for " : form + " for ") + Y + "\n\nHello [name of payroll or HR person],\n\nI worked for you as [job title] from [start date] to [end date]. " +
      (late && !n.noTds ? "I have not received my " + form + " for " + Y + ", and I need it to file my income tax return." : "I need this to file my income tax return.") + "\n\n" +
      ask.map(function (x, j) { return ask.length > 1 ? j + 1 + ". " + x : x; }).join("\n") + "\n\nPlease reply by [date]. If someone else handles this, please tell me whom to write to.\n\nThank you,\n[Your name]\n[Employee number]";
    var html = (todo.length ? "<p><b>Missing, or does not match</b></p>" + ul(todo) : "") +
      '<p><b><label for="n130-req">Your request. Change any words, and fill the [blanks]</label></b></p><textarea id="n130-req" class="n130-t">' + esc(t) + "</textarea>" +
      '<p><button type="button" class="btn ghost small" data-copy-from="n130-req">Copy the request</button></p>';

    // The tax page takes the salary, and the TDS the statement shows when that is lower.
    var useT = hasT ? Math.min(st, n.tds) : n.tds, a = function (h, x) { return '<a href="' + TB.base + h + '">' + x + "</a>"; };
    var nx = ["Send the request, and keep a copy. Leave your PAN out of the email."];
    if (n.short) nx.push("Look at " + stmt + " again after the employer replies.");
    nx.push(a("income-tax-calculator/#?year=" + Y + "&salary=" + n.sal + (useT ? "&tds=" + useT : ""), "Work out your tax") + " on this salary" + (n.short ? ", with the TDS the statement shows" : "") + ".",
      over ? "File by " + a("tax-time-limits-checker/", "your last date") + ", even if the certificate has not come." : "Keep every payslip until March, then add them up again.",
      "Keep the payslips and bank statements that prove these figures.");
    return {
      n: n, verdict: "Salary <em>" + M(n.sal) + "</em>, TDS <em>" + M(n.tds) + "</em>",
      sub: !todo.length ? "Your payslips and the statement match. You can use these figures in your return without the certificate." :
        (todo.length === 1 ? "One thing" : todo.length + " things") + " to sort out before you rely on these figures.",
      table: rows.length ? { head: ["For " + Y, "Payslips", "Statement", "Gap"], rows: rows } : null,
      html: html, notes: notes, work: work,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(nx) + "</div>"
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
