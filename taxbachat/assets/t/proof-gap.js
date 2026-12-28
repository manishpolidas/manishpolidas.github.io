/* Proof-gap rescue: declared deductions against what is proven, January to March. Tax for the year from TB.tax.compute
   (old regime) with what was declared and with what is proven; the difference is spread over the payslips left the way
   tds-rest.js does (months left from today's date in India, this month included). Limits from TB.tax.L. No Budget
   figure is typed here. Each item's own effect is the tax with only that item's gap left out. */
(function () {
  var T = TB.T, M = T.money, R = Math.round, L = TB.tax.L, esc = TB.esc;
  var ITEMS = [
    ["c80", "80C items", "buy", "invest or pay"],
    ["nps", "Your own NPS, 80CCD(1B) (now section 124)", "buy", "put into NPS"],
    ["d80", "80D: you and your family", "buy", "pay the premium of"],
    ["d80p", "80D: your parents", "buy", "pay the premium of"],
    ["hra", "HRA", "proof", "rent receipts (and the landlord’s PAN if the rent is over ₹1 lakh a year)"],
    ["home", "Home-loan interest", "proof", "the lender’s interest certificate"],
    ["lta", "Leave travel allowance", "lta", "tickets and bills"]
  ];
  // As tds-rest.js: January 3, February 2, March 1; April to December, the months to March.
  function monthsLeft(iso) { var m = +String(iso).slice(5, 7); return m >= 4 ? 16 - m : 4 - m; }
  function nice(iso) {
    var p = String(iso).split("-"), MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    return +p[2] + " " + MN[+p[1] - 1] + " " + p[0];
  }

  function calc(v) {
    if (!v._given.salary) return { empty: true, emptySub: "Enter your gross salary to see the answer. Leave “You can prove” blank where you have nothing yet." };
    var year = TB.year(), y1 = parseInt(year, 10) + 1, end = y1 + "-03-31", today = v._today || TB.todayIST();
    var left = v._given.months ? v.months : monthsLeft(today);
    if (today > end && !v._given.months) left = 0;
    if (!(left >= 0) || left > 12 || left !== Math.floor(left))
      return { verdict: "Check the payslips left", sub: "Payslips left is a whole number from 0 to 12. Leave it blank to count from today’s date in India." };
    var salary = v.salary, age = v.age, old = v.regime !== "new";
    var lim80 = age >= 60 ? L.d80Senior : L.d80, lim80p = v.srp ? L.d80Senior : L.d80;
    var D = {}, P = {}, gapAll = 0;
    ITEMS.forEach(function (it) { var k = it[0]; D[k] = v["d_" + k] || 0; P[k] = v["p_" + k] || 0; gapAll += Math.max(0, D[k] - P[k]); });

    function tax(a) {
      if (!old) return TB.tax.compute({ year: year, regime: "new", salary: salary, age: age }).total;
      var ded = Math.min(L.c80, v.epf + a.c80) + Math.min(L.nps1b, a.nps) + Math.min(lim80, a.d80) + Math.min(lim80p, a.d80p);
      return TB.tax.compute({ year: year, regime: "old", salary: Math.max(0, salary - a.hra - a.lta), age: age, dedOld: ded,
        hp: -Math.min(L.home24b, a.home) }).total;
    }
    var tD = tax(D), proven = {};
    ITEMS.forEach(function (it) { proven[it[0]] = Math.min(D[it[0]], P[it[0]]); });
    // Proven: what is declared and proven (more proven than declared counts in the return, not in payroll's plan).
    var tP = tax(proven), extra = Math.max(0, tP - tD);
    var tds = v.tds || 0, given = v._given.tds;
    var planned = left ? R(Math.max(0, tD - tds) / left) : 0, after = left ? R(Math.max(0, tP - tds) / left) : 0;
    var extraM = given ? after - planned : (left ? R(extra / left) : 0);
    var cut = /^\d{4}-\d{2}-\d{2}$/.test(String(v.cutoff || "")) ? v.cutoff : "";
    var phase = today > end ? "over" : cut ? (today <= cut ? "before" : "after") : "unknown";
    var endW = "31 March " + y1;

    // round-110 I1: how much of the extra tax the return can still give back: everything short but leave travel, and after
    // 31 March only what was already paid (rent, home-loan interest).
    var fil = {};
    ITEMS.forEach(function (it) { var k = it[0]; fil[k] = it[2] === "proof" || it[2] === "buy" && phase !== "over" ? Math.max(D[k], proven[k]) : proven[k]; });
    var claim = extra ? Math.max(0, tP - tax(fil)) : 0;

    var acts = [], trows = [];
    ITEMS.forEach(function (it) {
      var k = it[0], gap = Math.max(0, D[k] - P[k]);
      if (!D[k] && !P[k]) return;
      var one = {}; ITEMS.forEach(function (x) { one[x[0]] = D[x[0]]; }); one[k] = proven[k];
      var eff = Math.max(0, tax(one) - tD), what;
      if (!gap) what = "Proven: nothing to do";
      else if (!old) what = "No effect in the new regime";
      else if (it[2] === "buy") {
        what = phase === "over" ? "Too late to buy: only what you paid by " + endW + " counts"
          : phase === "before" ? "Can still " + it[3] + " " + M(gap) + " and prove it by " + nice(cut)
          : "Can still " + it[3] + " " + M(gap) + " by " + endW + (phase === "after" ? "; claim it in your return" : "");
      } else if (it[2] === "proof") {
        what = phase === "before" ? "Nothing to buy: get " + it[3] + " to payroll by " + nice(cut) : "Nothing to buy: claim it in your return with " + it[3];
      } else what = phase === "before" ? "Give payroll your " + it[3] + " by " + nice(cut) : "Usually only through your employer: ask payroll";
      trows.push([it[1], D[k], P[k], gap, old ? eff : 0, what]);
      if (!gap || !old) return;
      var a;
      if (it[2] === "buy") {
        a = phase === "over" ? "<b>" + it[1] + "</b>: the tax year has ended, so a payment now counts for next year. Claim in your return what you did pay by " + endW + "."
          : phase === "before" ? "<b>" + it[1] + "</b>: " + it[3] + " " + M(gap) + " and give payroll the proof by " + nice(cut) + ". Your TDS then stays as planned" + (eff ? " (saves about " + M(eff) + " for the year)" : "") + "."
          : "<b>" + it[1] + "</b>: you can still " + it[3] + " " + M(gap) + " by " + endW + ". " + (phase === "after" ? "Your employer’s date has passed, so payroll will likely deduct the extra TDS; claim the deduction in your return and it comes back as a refund"
            : "Give payroll the proof if its date has not passed; if it has, claim it in your return") + (eff ? " (about " + M(eff) + " for the year)" : "") + ".";
      } else if (it[2] === "proof") {
        a = "<b>" + it[1] + "</b>: the money was already paid; only the proof is missing. " + (phase === "before" ? "Get " + it[3] + " to payroll by " + nice(cut) + "."
          : "If payroll won’t take it now, claim it in your return with " + it[3] + ".");
      } else a = "<b>" + it[1] + "</b>: " + (phase === "before" ? "give payroll your " + it[3] + " by " + nice(cut) + ". " : "") +
        "LTA is usually allowed only through your employer, so it may not be possible to claim it in your return. Ask payroll.";
      if (gap && !eff && it[2] === "buy") a += " On these figures the gap changes no tax: the limit is already full.";
      acts.push("<li>" + a + "</li>");
    });

    var o = { n: { tD: tD, tP: tP, extra: extra, left: left, planned: planned, after: after, extraM: extraM, gap: gapAll, claim: claim } };
    var back = !extra ? "" : claim ? " You can still get back about " + M(claim) + " of it when you file, if you " +
      (phase === "over" ? "have the papers for the rent or loan interest you already paid." : "have paid, or pay by " + endW + ", and keep the proofs.")
      : " Little of it can be claimed back when you file, on these figures.";
    if (!old) {
      o.verdict = "In the new regime, these proofs don’t change your TDS";
      o.sub = "The new regime doesn’t allow 80C (now section 123), 80D (now section 126), HRA, LTA or home-loan interest on a home you live in. Check the old regime only if you told payroll you chose it.";
    } else if (!acts.length && !trows.length) {
      o.verdict = "Now add what you declared";
      o.sub = "Tick what you told payroll you would claim, then type what you declared and what you can prove.";
    } else if (!gapAll) {
      o.verdict = "Your proofs cover what you declared";
      o.sub = "Nothing more to buy or prove on these figures. Send the proofs to payroll by its date.";
    } else if (!extra) {
      o.verdict = "Gap of " + M(gapAll) + ", but no extra tax";
      o.sub = "On these figures the items you can’t prove change no tax, for example because the 80C limit is already full.";
    } else if (left) {
      o.verdict = "About <em>" + M(extraM) + "</em> more TDS a payslip if the gap stays";
      o.sub = M(extra) + " more tax for the year, over " + left + " payslip" + (left === 1 ? "" : "s") + " left." + back + " Typical; your employer’s payroll may differ.";
    } else {
      o.verdict = "<em>" + M(extra) + "</em> more tax for the year";
      o.sub = "No payslips are left this year: pay it yourself before you file, or claim what you can prove in your return." + back;
    }
    o.rows = [["Tax for the year on what you declared", tD], ["Tax for the year on what you have proven", tP], ["More tax if the gap stays", extra]];
    if (extra) o.rows.push(["Of that, you can still claim back when you file", claim]);
    if (left) {
      if (given) o.rows.push(["TDS a payslip on what you declared", planned], ["TDS a payslip on what you have proven", after]);
      o.rows.push(["Extra TDS on each payslip left", extraM]);
    }
    if (v._given.net && left) {
      o.n.netAfter = v.net - extraM;
      o.cmp = [{ label: "Take-home a month now", value: v.net }, { label: "Take-home if the gap stays", value: v.net - extraM, win: extraM <= 0 }];
      o.rows.push(["Take-home a month if the gap stays", v.net - extraM]);
    }
    if (trows.length) o.table = { head: ["Item", "Declared", "Proven", "Gap", "Tax if not proven", "What you can do"], rows: trows, cls: "pg-t" };
    var h = "";
    if (acts.length) h += "<p><b>Action list</b>" + (cut ? " (employer’s date " + esc(nice(cut)) + ")" : " (add your employer’s date for exact steps)") + "</p><ol class=\"pg-l\">" + acts.join("") + "</ol>";
    if (old && gapAll && phase !== "over") h += "<p class=\"small\">Buy only what suits you anyway: a lock-in or a policy you don’t need costs more than a few months’ TDS.</p>";
    o.html = h;
    o.work = [["Tax on what you declared", "Old regime, from the site’s tax engine", tD], ["Tax on what you have proven", "Same, with each item at the smaller of declared and proven", tP],
      ["More tax", "Proven minus declared", extra]];
    if (left) o.work.push(["Each payslip", given ? "(" + M(tP) + " − " + M(tds) + ") ÷ " + left + " less (" + M(tD) + " − " + M(tds) + ") ÷ " + left : M(extra) + " ÷ " + left, extraM]);
    o.notes = ["Information, not advice. Payslips left, this month included: January 3, February 2, March 1. Rounded to the nearest rupee.",
      "What you prove above what you declared is not in payroll’s plan here; claim it in your return."];
    o.share = extra ? "My proof gap: about " + M(extraM) + " more TDS a payslip unless I invest or prove it." : "I checked my investment proofs against my declaration.";
    o.csv = [["Item", "Declared", "Proven", "Gap", "Tax if not proven", "What you can do"]].concat(trows);
    return o;
  }

  TB.calc["proof-gap-rescue"] = calc;
  // ---- BEGIN round-98 G4: only the boxes of the ticked items; G6: figures for the other two January pages. No sums here.
  var J = TB.jan;
  J.carry(function (slug, v, r) {
    var g = v._given, o = {}, n = r.n || {};
    if (slug === "march-tax-saver") {   // what is proven is what is already invested; HRA and leave travel are other deductions
      if (g.salary) o.sal = v.salary;
      if (g.age) o.age = v.age;
      if (g.epf) o.epf = v.epf;
      o.regime = v.regime; o.psen = v.srp;
      o.c80 = v.p_c80 || ""; o.nps = v.p_nps || ""; o.d80s = v.p_d80 || ""; o.d80p = v.p_d80p || ""; o.home = v.p_home || "";
      o.other = (v.p_hra || 0) + (v.p_lta || 0) || "";
    } else {   // the year's tax if the gap stays, as worked out here
      if (n.tP != null) o.tax = n.tP;
      if (g.tds) o.tds = v.tds;
      if (g.months) o.months = v.months;
    }
    return o;
  });
  TB.tool({
    calc: calc,
    init: function () {   // figures from a link or an earlier visit: tick what they belong to
      ITEMS.forEach(function (it) {
        var q = document.getElementById("q_" + it[0]);
        if (J.holds(q.form.querySelector('.pg-i[data-if="' + it[0] + '"]'))) q.checked = true;
      });
    },
    render: function (r, v) {
      var on = v.regime === "new" ? [] : ["old"].concat(ITEMS.map(function (it) { return it[0]; }).filter(function (k) { return v["q_" + k]; }));
      if (on.length > 1) on.push("any");
      J.show(on); J.keep(r, v);
    }
  });
  // ---- END round-98
})();
