/* First job tax calculator: the month you joined to salary earned this tax year, tax, TDS, and whether to file a return. */
(function () {
  var T = TB.T, P = TB.pay, M = T.money;
  // Dated text: true once an India-time date is past (site.js TB.daysLeft); the wording switches the day after.
  var gone = function (iso) { return !!(TB.daysLeft && TB.daysLeft(iso) < 0); };
  var LATE = "a late return is possible until 31 December 2027, with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh";

  // ---- BEGIN round-103 first-job-tax-calculator: joining from April 2027. Months "0" to "11" are April 2026 to March 2027, as
  // before; "12" to "23" are April 2027 to March 2028. The new months are worked on 2026-27 rates, called an estimate, until
  // the BUDGET block of static/tax.js is filled; then on its rates (year "next"), called proposed until it says enacted.
  // New words are English only, so they carry lang="en-IN" on every language version.
  var EN = function (x) { return '<span lang="en-IN">' + x + "</span>"; };
  // "2026-27" -> "2027-28", "April 2026" -> "April 2027": the page's own words, in its own language, a year on.
  var later = function (s) { return s.replace(/\b(20\d\d)(?:-(\d\d))?\b/g, function (m, y, z) { return +y + 1 + (z ? "-" + (+z + 1) : ""); }); };
  function rates() {
    var X = TB.tax.NEXT, was = TB.tax.YEAR;
    if (X) return X.status === "proposed"
      ? ["An estimate on the proposed " + X.year + " rates.", "They are not law yet: Parliament can change them, and your tax with them."]
      : ["Worked on " + X.year + " rates.", ""];
    return ["An estimate on " + was + " rates.", TB.daysLeft("2027-02-01") > 0
      ? "The rates for 2027-28 are not known until the February 2027 Budget, so your tax can change."
      : "This page does not have the 2027-28 rates yet. If the February 2027 Budget changed them, your tax will differ."];
  }
  // The new months go at the end of the list. From 1 April 2027 a fresh visit starts on July 2027, as it started on July 2026
  // before; a link that names no month still means July 2026, and links made from then on always name it (data-dated).
  function months() {
    var s = document.getElementById("month"), old = s ? [].slice.call(s.options) : [];
    if (old.length !== 12) return;
    old.forEach(function (o, i) { var n = o.cloneNode(true); n.value = String(12 + i); n.removeAttribute("selected"); n.textContent = later(o.textContent); s.appendChild(n); });
    if (TB.daysLeft("2027-04-01") > 0) return;
    s.setAttribute("data-dated", "");
    if (/[?&](ctc|join|other|state|regime|basicPct|pf|city|rent|other80c|dedOther)=/.test(location.search) && !/[?&]month=/.test(location.search)) return;
    [].forEach.call(s.options, function (o) { if (o.value === "15") o.setAttribute("selected", ""); else o.removeAttribute("selected"); });
    s.value = "15";
  }
  // The words round the answer that name the year (the box label, the heading, the small print) follow the month picked.
  var kept = null;
  function words(r) {
    var nx = !!r.nx, on = kept && kept.on;
    if (nx === !!on) return;
    if (!kept) {
      kept = { t: [] };
      var lab = document.querySelector('label[for="month"]'), add = function (el) {
        if (!el) return;
        for (var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n; (n = w.nextNode());) if (/20\d\d/.test(n.nodeValue)) kept.t.push(n);
      };
      add(lab); add(document.querySelector("#tout h2"));
      [].forEach.call(document.querySelectorAll("#tout > p.small:not([id])"), add);
      kept.w = kept.t.map(function (n) { return n.nodeValue; });
    }
    kept.on = nx;
    kept.t.forEach(function (n, i) { n.nodeValue = nx ? later(kept.w[i]) : kept.w[i]; });
  }
  // ---- END round-103 first-job-tax-calculator

  // Round 90: a life-path page borrows this sum, so away from its own page the script only registers it.
  var own = document.querySelector('#tf[data-tool="first-job-tax-calculator"]');
  if (own) months();   // round-103
  (own || !document.getElementById("tf") ? TB.tool : function (c) { TB.calc["first-job-tax-calculator"] = c.calc; })({
    render: words,   // round-103
    calc: function (v) {
      if (!v.ctc) return { empty: true, emptySub: "Enter your yearly CTC from the offer letter." };
      var o = P.opts(v);
      o.basic = 0;
      var s = P.run(o);
      if (s.err) return { empty: true, emptySub: s.err };
      // round-103: nx is a job that starts from April 2027; Y1 is the calendar year its tax year ends in.
      var mi = +v.month || 0, nx = mi >= 12 && mi < 24, Y1 = nx ? 2028 : 2027, w = nx ? EN : function (x) { return x; }, est = nx ? rates() : null;
      var due = "31 July " + Y1, late = nx ? later(LATE) + " (going by the 2026-27 rules; check them again before you file)" : LATE, past = gone(Y1 + "-07-31");
      var m0 = nx ? mi - 12 : mi, months = 12 - m0, f = months / 12;
      var rg = v.regime === "old" ? "old" : "new", nm = rg === "new" ? "new regime" : "old regime";
      var earned = Math.round(s.gross * f), join = v.join || 0, other = v.other || 0;
      var pf = Math.round(s.eePf * f), pt = Math.round(s.pt.annual * f);
      var hraEx = P.hra(s.basic * f, s.hra * f, (v.rent || 0) * f, v.city === "metro");

      var yk = nx ? (TB.tax.NEXT ? "next" : TB.tax.YEAR) : undefined, lim = nx ? TB.tax.limitsFor(yk) : TB.tax.L;
      function tax(k) {
        var d = k === "old" ? Math.min(lim.c80, pf + (v.other80c || 0)) + pt + (v.dedOther || 0) : 0;
        return TB.tax.compute({ year: yk, regime: k, salary: Math.max(0, earned + join - (k === "old" ? hraEx : 0)), other: other, dedOld: d });
      }
      var tN = tax("new"), tO = tax("old"), t = rg === "new" ? tN : tO, q = rg === "new" ? tO : tN;
      // The return is compulsory when income before Chapter VI-A deductions is above the basic exemption.
      var before = function (k) { var x = k === "new" ? tN : tO; return Math.max(0, x.ti + (k === "old" ? x.ded : 0)); };
      var limit = TB.tax.slabsFor(rg, 0, true, yk || t.year)[0].to, must = before(rg) > limit;
      var tdsM = t.total / months;
      var joined = P.MONTHS[m0] + " " + (m0 < 9 ? Y1 - 1 : Y1);

      var verdict = t.total ? "You owe about <em>" + M(t.total) + "</em> in tax this year" : "You owe <em>no tax</em> this year";
      var sub = "You work " + months + " month" + (months > 1 ? "s" : "") + " of tax year " + (nx ? "2027-28" : "2026-27") + ", from " + joined + ", and earn " + M(earned + join) + " in that time. " +
        (t.total ? "Your employer should cut about " + M(tdsM) + " a month." : "Your employer should cut no tax from your salary.");
      if (nx) sub = w("<b>" + est[0] + "</b> " + (est[1] ? est[1] + " " : "") + sub);

      var hint = must ?
        "<b>File a return.</b> Your income before deductions, " + M(before(rg)) + ", is above the " + M(limit) + " the " + nm + " lets you earn tax-free, so filing is compulsory, even if you owe nothing. " + (past ? "The due date, " + due + ", has passed: " + late + "." : "The deadline is " + due + ".") :
        "<b>File anyway.</b> Your income, " + M(before(rg)) + ", is under the " + M(limit) + " limit, so the law does not force you. File a return all the same if TDS was cut (to get it back), and because an ITR is the proof of income that visa officers and banks ask for.";
      if (!must && tN.total === 0 && tO.total === 0) hint += " With no tax due, any TDS on your payslips comes back as a refund.";
      if (q.total < t.total) hint += " <b>The " + (rg === "new" ? "old" : "new") + " regime</b> would leave you " + M(t.total - q.total) + " better off here.";
      if (nx) hint = w(hint);
      if (!v.state) hint += " Choose your state so professional tax is counted.";

      var rows = [
        ["Months you work this tax year", months + " of 12"],
        ["Salary earned this year", earned],
        join ? ["Joining bonus", join] : null,
        other ? ["Other income", other] : null,
        ["Standard deduction", -t.std],
        rg === "old" && hraEx ? ["HRA exemption", -hraEx] : null,
        rg === "old" && t.ded ? ["Deductions: PF, professional tax and others", -t.ded] : null,
        ["Taxable income", t.ti],
        ["Tax, " + nm + ", with cess", t.total],
        ["Tax, " + (rg === "new" ? "old" : "new") + " regime", q.total],
        ["TDS your employer should cut a month", tdsM],
        ["In your bank a month, after PF, professional tax and TDS", (s.gross - s.eePf - s.pt.annual) / 12 - tdsM]
      ];
      var cmp = [{ label: "New regime", value: tN.total, win: tN.total < tO.total, rows: [["Taxable income", tN.ti]] }, { label: "Old regime", value: tO.total, win: tO.total < tN.total, rows: [["Taxable income", tO.ti]] }];

      var work = [
        ["Fixed pay for a full year", "CTC " + M(s.ctc) + " less employer PF " + M(s.inPf) + " and gratuity " + M(s.inGr), s.gross],
        ["Salary earned this year", w(months + " ÷ 12 of the year, as you join in " + joined), earned]
      ];
      if (join) work.push(["Add the joining bonus", "Taxed as salary in the year you get it", join]);
      (t.lines || []).forEach(function (l) { if (!/^Salary$/.test(l[0])) work.push([l[0], "", l[1]]); });
      work.push(["TDS a month", "Your employer spreads the year’s tax over the " + months + " month" + (months > 1 ? "s" : "") + " you are employed", tdsM]);

      var list = '<h3>Your starter checklist</h3><ul class="bullets">' + [
        "<b>PAN.</b> Your employer needs it for TDS. Without one, TDS is cut at a much higher rate. Link it to Aadhaar.",
        "<b>UAN and PF.</b> Your employer creates your Universal Account Number. Activate it and keep it for life: your PF moves with you from job to job.",
        "<b>Choose your regime.</b> The new regime is the default. If your savings, rent and loans add up to a lot, tell payroll you want the old one, with your investment declaration (Form 124).",
        "<b>Bank account.</b> Give payroll the account you want to be paid in and keep it active.",
        "<b>Form 130.</b> After the year ends, your employer gives you Form 130 (earlier Form 16), the certificate of salary and TDS. Check it against the AIS in the e-filing portal.",
        (past ? "<b>File your return</b>, even if you owe nothing. The due date, " + due + ", has passed: " + late + "." : "<b>File your return</b> by " + due + ", even if you owe nothing.")
      ].map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>";
      if (nx) list = '<div lang="en-IN">' + list + "</div>";

      return {
        nx: nx, verdict: verdict, sub: sub, cmp: cmp,
        rows: rows, hint: hint, html: list, work: work,
        notes: [w("The sum assumes you earn only this salary, a CTC with employer PF and gratuity inside, and that you stay employed to 31 March " + Y1 + "."),
          "TDS is an estimate: your employer works it on the pay you will earn in the year, and the standard deduction and rebate apply in full even in a part year."],
        n: { months: months, earned: earned, taxNew: tN.total, taxOld: tO.total, ti: t.ti, tdsMonth: Math.round(tdsM * 100) / 100, must: must ? 1 : 0,
          pf: pf, pt: pt, std: t.std, hraEx: hraEx, before: Math.round(before(rg)), inhandMonth: Math.round(((s.gross - s.eePf - s.pt.annual) / 12 - tdsM) * 100) / 100 },
        share: "My first job: " + (nx ? "estimated tax in 2027-28 " : "tax this year ") + M(t.total) + (must ? ", and I need to file a return." : ", return optional but worth filing."),
        csv: [["Item", "Amount"]].concat(nx ? [["Tax year 2027-28", est.join(" ").trim()]] : []).concat(rows.filter(Boolean).map(function (r) { return [r[0], typeof r[1] === "number" ? Math.round(r[1]) : r[1]]; }))
      };
    }
  });
})();
