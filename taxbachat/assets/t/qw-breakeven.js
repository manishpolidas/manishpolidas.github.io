/* Old vs new regime breakeven finder: the old-regime deductions at which both regimes cost the same. */
(function () {
  var T = TB.T, QW = TB.qw, L = TB.tax.L;
  var ageOf = function (v) { return v.age === "80" ? 80 : v.age === "60" ? 60 : 30; };

  function table(age) {
    var usual = L.c80 + QW.d80Self(age);
    return [8, 10, 12, 12.75, 15, 18, 20, 25, 30, 40, 50].map(function (lk) {
      var sal = Math.round(lk * 1e5), b = QW.breakeven(sal, age, 0);
      if (b.nil) return [T.lakh(sal), 0, "None: no tax in the new regime", "New regime"];
      return [T.lakh(sal), b.newT, b.d, b.d <= usual ? "Old can win with 80C and 80D" :
        b.d <= usual + L.nps1b + L.home24b ? "Old needs NPS and a home loan too" : "New regime"];
    });
  }
  var HEAD = ["Gross salary", "New-regime tax", "Old-regime deductions needed", "Verdict"];

  TB.tool({
    calc: function (v) {
      if (!v.sal) return { empty: true, emptySub: "Enter your gross salary for the year to find your breakeven." };
      if (v.sal < 5e4) return { empty: true, emptySub: "Enter your gross salary for the whole year, not a month." };
      var age = ageOf(v), metro = v.city !== "other", bp = v.bp > 0 && v.bp <= 100 ? v.bp : 50;
      var basic = v.sal * bp / 100, rentY = v.rent * 12, enps = Math.max(0, v.enps || 0);
      var enpsNew = Math.min(enps, Math.round(basic * L.enpsNew)), enpsOld = Math.min(enps, Math.round(basic * L.enpsOld));
      var b = QW.breakeven(v.sal, age, enpsNew);
      var byTable = '<h4 class="qw-h">Breakeven by salary</h4><p class="qw-s">For your age band, with no rent and no employer NPS.</p>' + T.table({ head: HEAD, rows: table(age) });
      if (b.nil) {
        return {
          verdict: "The new regime wins: <em>no tax</em> to beat",
          sub: "At " + T.money(v.sal) + " your new-regime tax is nil, so no deduction can make the old regime cheaper.",
          rows: [["New-regime tax", 0]],
          html: byTable,
          hint: "<b>No breakeven.</b> A resident with taxable income up to ₹12 lakh pays nothing in the new regime (a salary up to ₹12.75 lakh, after the ₹75,000 standard deduction). The old regime cannot do better than nil.",
          n: { nil: 1, newT: 0, d: 0 },
          share: "At my salary the new regime has no tax, so the old regime cannot beat it. Check yours:"
        };
      }
      var hra = QW.hra(basic, rentY, metro);
      var items = [
        ["HRA exemption", hra, rentY ? "Least of HRA, rent over 10% of basic, and " + (metro ? "50%" : "40%") + " of basic" : "Enter your rent to include this"],
        ["80C (section 123 of the 2025 Act)", L.c80, "EPF, PPF, ELSS, tax-saver FD, life insurance"],
        ["80D health insurance for you", QW.d80Self(age), age >= 60 ? "Senior citizen limit" : "₹50,000 if you are 60 or older"],
        ["Employer NPS, 80CCD(2)", enpsOld, enps ? "Capped at 10% of basic in the old regime" : "Only if your employer pays into NPS"],
        ["NPS you pay yourself, 80CCD(1B)", L.nps1b, "On top of 80C"],
        ["80D health insurance for parents", QW.d80Par(v.psen), v.psen ? "A parent is 60 or older" : "₹50,000 if a parent is 60 or older"],
        ["Home-loan interest, section 24(b)", L.home24b, "Self-occupied house, only if you have a loan"]
      ];
      var usual = L.c80 + QW.d80Self(age), max = 0, acc = 0, cross = -1;
      items.forEach(function (x) { max += x[1]; });
      var trows = items.map(function (x, i) {
        acc += x[1];
        if (cross < 0 && b.d > 0 && acc >= b.d) cross = i;
        return { cls: x[1] ? "" : "mu", cells: [x[0] + "<br><small>" + x[2] + "</small>", x[1], acc] };
      });
      var extra = (rentY ? hra : 0) + enpsOld, have = usual + extra;   // what you can already count: 80C and 80D, plus HRA and employer NPS if you entered them
      var reach = b.d <= max, need = b.d - have, msg;
      if (b.d === 0) msg = "The old regime is already cheaper or equal with no deductions at all.";
      else if (!reach) msg = "Even if you claimed every item below (" + T.money(max) + "), the old regime would cost more. The new regime wins at every deduction level the law allows.";
      else if (need <= 0) msg = "The usual 80C and 80D" + (extra ? " with your HRA and employer NPS" : "") + " (" + T.money(have) + ") already gets you past the breakeven.";
      else msg = "You need " + T.money(need) + " more than the usual 80C and 80D" + (extra ? " with your HRA and employer NPS" : "") + " (" + T.money(have) + ")." + (cross >= 0 ? " You get there once you add: " + items[cross][0] + "." : "");
      var verdict = b.d === 0 ? "The old regime is already <em>cheaper</em>" : reach
        ? "The old regime wins only above <em>" + T.money(b.d) + "</em> of deductions" : "Old regime needs <em>" + T.money(b.d) + "</em> of deductions: more than you can claim";
      var newWin = !reach;
      return {
        verdict: verdict,
        sub: msg,
        cmp: [
          { label: "New regime tax" + (enpsNew ? " (with employer NPS)" : ""), value: b.newT, win: newWin },
          { label: "Old regime tax at " + T.money(b.d) + " of deductions", value: b.oldT, win: !newWin }
        ],
        html: '<h4 class="qw-h">How you could reach it</h4>' + T.table({ head: ["Where it can come from", "Most you can claim", "Running total"], rows: trows, foot: ["Breakeven", "", b.d] }) +
          byTable + '<p><button type="button" class="btn ghost" id="qw-card" hidden>Make a share card</button></p>',
        hint: reach ? "<b>Is this you?</b> If what you can really claim adds up to less than " + T.money(b.d) + ", the new regime costs you less. Do not buy anything only for the tax." : "",
        work: [["Gross salary", "", v.sal],
          ["New-regime tax", "₹75,000 standard deduction, rebate, cess" + (enpsNew ? ", employer NPS " + T.money(enpsNew) : ""), b.newT],
          ["Old-regime deductions that match it", "Found by bisection, with the ₹50,000 old standard deduction", b.d],
          ["Old-regime tax at that point", "", b.oldT]],
        notes: ["Tax comes from the same engine as the slab calculator (rebate, surcharge, marginal relief, cess). HRA assumes your HRA is the full " + (metro ? "50%" : "40%") + " of basic. Old-regime deductions beyond these (80E education loan, 80G donations) lower the breakeven further."],
        n: { d: b.d, newT: b.newT, oldT: b.oldT, usual: usual, have: have, need: need, max: max, hra: hra, reach: reach ? 1 : 0, nil: 0 },
        share: "At a salary of " + T.lakh(v.sal) + ", the old regime beats the new only if I claim " + T.money(b.d) + " in deductions. Check yours:",
        csv: [["Item", "Most you can claim"]].concat(items.map(function (x) { return [x[0], x[1]]; }), [["Breakeven", b.d]]),
        card: reach ? { title: "My old vs new regime breakeven", big: T.money(b.d), sub: "of deductions before the old regime beats the new one", regime: "new" }
          : { title: "Old vs new regime", big: "New regime", sub: "wins for me at every realistic level of deductions", regime: "new" }
      };
    },
    render: function (r) {
      var b = document.getElementById("qw-card");
      if (!b) return;
      b.hidden = !(window.TB && TB.card) || !!r.empty;
      b.onclick = function () { if (TB.card && r.card) TB.card(r.card); };
    }
  });
})();
