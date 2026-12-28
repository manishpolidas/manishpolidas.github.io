/* Salary TDS certificate against payslips (tools/salary_certificate.py): the gaps, who can put each right, the employer's last date for a correction
   statement (Income-tax Act, 2025, section 397(3)(f): two years from the end of the tax year the statement was due in) and a request to edit and send. */
(function () {
  var T = TB.T, M = T.money, D = T.data(), SLUG = "salary-certificate-correction", NEAR = D.near, esc = TB.esc;
  var P = function (x) { return T.strip(M(x)); };
  var amt = function (x) { return Math.max(0, Math.round(+x || 0)); };
  var ul = function (a) { return '<ul class="sc-l">' + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; };
  var join = function (a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; };
  var DET = [
    ["d_pan", "PAN", "The PAN on the certificate is not mine. Please check it against your records. I will confirm my PAN through [HR system / in person]."],
    ["d_name", "name", "My name is not spelt correctly. It should be [your name as on your PAN]."],
    ["d_emp", "employer details", "Your name or TAN on the certificate does not look right. Please check it."],
    ["d_per", "dates worked", "The period of employment should be [start date] to [end date]."]
  ];

  function calc(v) {
    var G = v._given || {}, has = function (id) { return !!G[id]; };
    var y = +v.cy || 0, n = { emp: 0, own: 0, gaps: 0 };
    if (!y) return { empty: true, emptySub: "Choose the year on the certificate.", n: n };
    var form = y >= 2026 ? "Form 130" : "Form 16", Y = y + "-" + String(y + 1).slice(2), newR = v.creg === "new";
    var emp = [], own = [], ask = [], askOwn = [], rows = [], why = [], notes = [], half = [], stated = 0, checked = 0, qBad = [], perkIn = false;

    // The TDS total: as typed, or the four quarters added up.
    var c = {}, p = {}, both = {};
    var sumQ = function (s) { return D.q.reduce(function (a, q) { return a + amt(v[s + "_" + q[0]]); }, 0); };
    var allQ = function (s) { return D.q.every(function (q) { return has(s + "_" + q[0]); }); };
    D.rows.forEach(function (r) {
      var k = r[0], hc = has("c_" + k), hp = has("p_" + k);
      c[k] = amt(v["c_" + k]); p[k] = amt(v["p_" + k]);
      if (k === "tds") { if (!hc && allQ("c")) { c.tds = sumQ("c"); hc = true; } if (!hp && allQ("p")) { p.tds = sumQ("p"); hp = true; } }
      both[k] = hc && hp;
      if (hc !== hp) half.push(r[1]);
    });

    D.rows.forEach(function (r) {
      var k = r[0], nm = r[1], low = k === "tds" ? nm : nm.charAt(0).toLowerCase() + nm.slice(1);
      if (!both[k]) return;
      checked++;
      var gap = c[k] - p[k], off = Math.abs(gap) > NEAR, act = "Matches";
      if (off) {
        n.gaps++;
        if (r[2] === "emp") {
          emp.push(low); act = "Only your employer";
          ask.push(nm + ": the certificate shows " + P(c[k]) + ", but my payslips add up to " + P(p[k]) + ".");
        } else if (newR && gap < 0) act = "Normally left out in the new regime";
        else if (gap < 0) {
          own.push(low); act = "You, in your return";
          askOwn.push(nm + ": the certificate shows " + P(c[k]) + ", but my figure is " + P(p[k]) + ".");
        } else { own.push(low); act = "Claim only what you can prove"; askOwn.push(nm + ": the certificate shows " + P(c[k]) + ", which is more than my figure of " + P(p[k]) + "."); }
      }
      rows.push({ cls: off ? "hi" : "", cells: [esc(nm), c[k], p[k], gap, act] });
      if (off && k === "sal") {
        if (gap > 0 && has("c_perk") && c.perk > 0 && Math.abs(gap - c.perk) <= NEAR) { perkIn = true; why.push("<b>Salary:</b> the gap equals the perks. Check that you typed the salary line, not the total with perks."); }
        else if (Math.abs(Math.abs(gap) - Math.max(c.sal, p.sal) / 12) <= Math.max(c.sal, p.sal) / 1200) why.push("<b>Salary:</b> the gap is about one month’s pay. Check that both cover the same months, and look at March.");
        else why.push(gap > 0 ? "<b>Salary:</b> look for a bonus, arrears, leave pay or a perk that is not in your payslip total." : "<b>Salary:</b> look for a month, a bonus or arrears the employer left out. Pay from another employer is not on this certificate.");
      }
      if (off && k === "tds") why.push(gap < 0 ? "<b>TDS:</b> some tax cut from your pay may not be reported under your PAN. Look at Form 26AS first." : "<b>TDS:</b> look for a payslip you missed, often March or a bonus slip. Claim only tax that was cut and shows in Form 26AS.");
      if (off && k === "hra") why.push('<b>Tax-free allowances:</b> only part of the HRA you are paid is free of tax. Work it out with the <a href="' + TB.base + 'hra-calculator/">HRA calculator</a> before you ask.');
      if (off && k === "perk") why.push("<b>Perks:</b> many payslips leave perks out. Ask payroll how it valued each one.");
    });

    // Quarters: which statement is wrong, and whether each side adds up.
    var qRows = [];
    D.q.forEach(function (q, i) {
      if (!has("c_" + q[0]) || !has("p_" + q[0])) return;
      checked++;
      var a = amt(v["c_" + q[0]]), b = amt(v["p_" + q[0]]), g = a - b, off = Math.abs(g) > NEAR;
      if (off) { qBad.push(i); ask.push("TDS for " + q[1] + ": the certificate shows " + P(a) + ", but my payslips show " + P(b) + "."); }
      rows.push({ cls: off ? "hi" : "", cells: ["TDS, " + q[1], a, b, g, off ? "Only your employer" : "Matches"] });
    });
    if (qBad.length && emp.indexOf("TDS") < 0) emp.push("TDS by quarter");
    if (has("c_tds") && allQ("c") && Math.abs(sumQ("c") - c.tds) > NEAR) {
      if (emp.indexOf("TDS") < 0) emp.push("TDS total");
      ask.push("The four quarters of TDS on the certificate add up to " + P(sumQ("c")) + ", but its total is " + P(c.tds) + ".");
    }
    if (has("p_tds") && allQ("p") && Math.abs(sumQ("p") - p.tds) > NEAR) notes.push("Your own four quarters add up to " + M(sumQ("p")) + ", not " + M(p.tds) + ". Check your payslip figures first.");

    // Details
    DET.forEach(function (d) { if (v[d[0]]) { stated++; emp.push(d[1]); ask.push(d[2]); } });
    if (v.d_reg) { stated++; own.push("regime"); askOwn.push("The certificate uses the [new / old] regime, but I told you I had picked the [old / new] regime."); why.push("<b>Regime:</b> with no business income, you make the choice in your return, filed by the due date."); }

    if (!checked && !stated) return { empty: true, emptySub: half.length ? "Enter both the certificate and the payslip figure for: " + join(half) + "." : "Enter the salary and TDS from both papers, or pick the detail that is wrong.", n: n };
    n.emp = emp.length; n.own = own.length; n.ask = ask.length;

    // The employer's last date. A quarter's statement is due inside the tax year, except January to March: due the next May.
    var now = String(v._today || TB.todayIST()), end = [y + 3, y + 4], late = function (i) { return end[i] + "-03-31" < now; };
    var day = function (i) { return "31 March " + end[i] + (late(i) ? " (passed)" : ""); };
    n.last13 = end[0]; n.last4 = end[1];
    var q13 = !qBad.length || qBad.some(function (i) { return i < 3; }), q4 = !qBad.length || qBad.indexOf(3) >= 0;
    var res = [];
    if (emp.length) {
      if (q13) res.push(["Last date to correct April to December", day(0)]);
      if (q4) res.push(["Last date to correct January to March", day(1)]);
      if ((q13 && late(0)) || (q4 && late(1))) notes.push("Where the last date has passed, the Act has no late route for a correction statement. Keep your payslips and speak to a chartered accountant.");
    }

    var verdict, sub, th = function (k) { return k + (k === 1 ? " thing" : " things"); };
    if (emp.length) { verdict = "Ask your employer to correct <em>" + th(emp.length) + "</em>"; sub = "Only your employer can correct: " + join(emp) + "." + (own.length ? " You can deal with this in your return: " + join(own) + "." : ""); }
    else if (own.length) { verdict = "You can deal with <em>" + th(own.length) + "</em> in your return"; sub = join(own).replace(/^./, function (x) { return x.toUpperCase(); }) + ". You need not wait for a new certificate, if you are entitled and have proof."; }
    else if (n.gaps) { verdict = "<em>Nothing to correct</em>, from these figures"; sub = "The new regime normally leaves out the allowances and deductions that differ."; }
    else { verdict = "What you entered <em>matches</em>"; sub = "No gap between the certificate and your payslips. Now check that Form 26AS shows the same TDS."; }

    if (half.length) notes.push("Not compared, because one figure is blank: " + join(half) + ". Type 0 if it is missing from the certificate.");
    if (own.length) notes.push("Most of these allowances and deductions need the old regime. Tax can still be lower in the new one, so compare first.");
    if (y < 2026) notes.push("For " + Y + " the 1961 Act’s forms and steps still apply. The last date uses the 2025 Act, which names old statements too; ask payroll to check it on the TDS portal.");
    notes.push("Never change a figure on the certificate yourself.");

    var html = why.length ? "<p><b>What may explain it</b></p>" + ul(why) : "";
    if (ask.length || askOwn.length) {
      var all = ask.concat(askOwn), t = "Subject: Please correct my " + form + " for " + Y + "\n\nHello [name of payroll or HR person],\n\n" +
        "I compared my " + form + " for " + Y + " with my payslips. Please check " + (all.length > 1 ? "these points" : "this point") + ":\n\n" + all.map(function (x, i) { return (i + 1) + ". " + x; }).join("\n") + "\n\n" +
        (ask.length ? "If your quarterly TDS statement is wrong, please file a correction statement and then send me a fresh " + form + ". " : "Please send me a fresh " + form + " if this can still be changed. ") +
        "If you think the certificate is right, please send me the working.\n\nMy payslips for [months] are attached. Please tell me by [date] when this will be done.\n\nThank you,\n[Your name]\n[Employee number]";
      html += '<p><b><label for="sc-req">Your request. Change any words, and fill the [blanks]</label></b></p><textarea id="sc-req" class="sc-t">' + esc(t) + "</textarea>" +
        '<p><button type="button" class="btn ghost small" data-copy-from="sc-req">Copy the request</button></p>';
    }
    var nx = [];
    if (perkIn) nx.push("Check the salary line again before you send anything.");
    if (emp.length) nx.push("Send the request with your payslips. Leave your PAN out of the email.", "Check Form 26AS after the employer says it is done.", "Do not miss your return’s due date. File with your correct income, and keep your payslips.");
    else if (own.length) nx.push("Keep the proof for each claim.", "Put the right figures in your return, by the due date.");
    else nx.push("Look at Form 26AS and match the TDS.", "Keep your payslips with the certificate.");
    return {
      n: n, verdict: verdict, sub: sub, rows: res, html: html, notes: notes,
      table: rows.length ? { head: ["Item", "Certificate", "Your figure", "Gap", "Who puts it right"], rows: rows } : null,
      next: '<div class="nx"><p><b>Next steps</b></p>' + ul(nx) + "</div>"
    };
  }

  TB.calc[SLUG] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === SLUG) TB.tool({ calc: calc });
})();
