/* Last-minute tax saver: room left in each old-regime limit, the tax lost by leaving it unused, and whether the old
   regime then beats the new. Tax comes from TB.tax; the countdown reads today's date (window.TB_NOW can override it). */
(function () {
  var T = TB.T, QW = TB.qw, L = TB.tax.L;
  var END = "2027-03-31T23:59:59+05:30";
  var daysLeft = function () {
    return TB.daysLeft(END.slice(0, 10), window.TB_NOW ? new Date(window.TB_NOW).getTime() : undefined);
  };
  var EVENTS = [
    { iso: "2027-03-15", slug: "march-tax-saver", name: "Finish tax-saving investments for 2026-27 (reminder)", line: "Two weeks left to fill 80C, 80D and NPS." },
    { iso: "2027-03-31", slug: "march-tax-saver", name: "Tax-saving investments for 2026-27", line: "Money must be paid, deposited or invested by today to count for 2026-27." }
  ];

  var WAYS = {
    c80: ["80C room", "ELSS fund: 3-year lock-in, market risk, you can start with ₹500. PPF: deposit by 31 March (cheque cleared or online) in an existing account, 15-year lock-in. Tax-saver FD: 5-year lock-in, interest is taxed."],
    ds: ["80D for you", "Pay the health-insurance premium by 31 March through a bank, card or UPI. Cash does not count (except the ₹5,000 preventive check-up). Renew a policy you already need; do not buy cover only for the tax."],
    dp: ["80D for parents", "Pay a premium for a health policy on your parents by non-cash mode. ₹50,000 if either parent is 60 or older."],
    nps: ["NPS 80CCD(1B)", "Pay into your NPS Tier I account by 31 March. The money stays locked until 60, so put in only what you can leave alone."]
  };

  TB.tool({
    calc: function (v) {
      if (!v.sal) return { empty: true, emptySub: "Enter your gross salary for the year to see what you can still save." };
      if (v.sal < 5e4) return { empty: true, emptySub: "Enter your gross salary for the whole year, not a month." };
      var age = v.age || 30, days = daysLeft();
      var epf = v._given && v._given.epf ? v.epf : Math.round((v.basic || 0) * 0.12);
      // Your own NPS over ₹50,000 counts under 80CCD(1), up to 10% of basic (half the salary if basic is blank), inside
      // the 80C limit (TB.tax.npsOwn, the rule the other pages share).
      var basicN = v._given && v._given.basic ? v.basic : Math.round(v.sal * 0.5);
      var sp = TB.tax.npsOwn(v.nps, 0.1 * basicN, epf + v.c80);
      var c80in = sp.c80, room80 = L.c80 - c80in;
      var limS = QW.d80Self(age), limP = QW.d80Par(v.psen);
      var dS = Math.min(limS, v.d80s), roomS = limS - dS;
      var parents = v.par || v.d80p > 0;
      var dP = Math.min(limP, v.d80p), roomP = parents ? limP - dP : 0;
      var nps = sp.b1, roomN = L.nps1b - nps;
      var home = Math.min(L.home24b, v.home), other = v.other || 0;
      var have = c80in + dS + dP + nps + home + other;
      var oldT = function (extra) { return QW.tax("old", v.sal, age, have + extra); };
      var cur = oldT(0), full = oldT(room80 + roomS + roomP + roomN), newT = QW.tax("new", v.sal, age, 0);
      var parts = [["c80", "80C", room80], ["ds", "80D for you", roomS], ["dp", "80D for parents", roomP], ["nps", "NPS 80CCD(1B)", roomN]];
      var rows = parts.map(function (p) { return { k: p[0], name: p[1], room: p[2], lose: cur - oldT(p[2]) }; });
      var total = cur - full, fillable = room80 + roomS + roomP + roomN;
      var oldWins = full < newT, closed = days < 0;
      var gap = newT - full;
      var verdict, sub;
      if (closed) {
        verdict = "The window for 2026-27 has <em>closed</em>";
        sub = "Investments for tax year 2026-27 had to be made by 31 March 2027.";
      } else if (!total && !oldWins) {
        verdict = "The new regime is <em>cheaper</em> for you";
        sub = gap === 0 ? "Filling every limit would leave the old regime costing the same as the new." : "Filling every limit would still leave the old regime " + T.money(-gap) + " dearer.";
      } else if (!oldWins) {
        verdict = gap === 0 ? "Even filled up, the old regime <em>costs the same</em> as the new" : "Even filled up, the old regime costs <em>" + T.money(-gap) + " more</em>";
        sub = "The new regime is cheaper, so investing only to save tax is pointless. Do it only if you want the investment.";
      } else if (!fillable) {
        verdict = "You have used every limit";
        sub = "Nothing is left to fill. The old regime is " + T.money(gap) + " cheaper than the new.";
      } else {
        verdict = "Leaving the gaps unfilled costs you <em>" + T.money(total) + "</em> in tax";
        sub = "Filled up, the old regime costs " + T.money(full) + " against " + T.money(newT) + " in the new regime, " + T.money(gap) + " less." + (v.regime === "new" ? " You said the new regime: switch your choice when you file or tell your employer." : "");
      }
      var count = closed
        ? "<p class=\"qw-cd\"><b>31 March 2027 has passed.</b> Money paid or invested by 31 March counts even if you tell your employer late: claim it in your return (" + (TB.daysLeft && TB.daysLeft("2027-07-31") < 0 ? "due 31 July 2027; a late return is possible until 31 December 2027, with a fee" : "usually due 31 July 2027") + "), with the receipts. Nothing paid in April or later counts for 2026-27. Start the next year’s plan in April.</p>"
        : "<p class=\"qw-cd\"><b>" + (days === 0 ? "Last day today" : days + " day" + (days === 1 ? "" : "s") + " left") + "</b> until 31 March 2027, the last day for tax year 2026-27.</p>";
      var ways = rows.filter(function (r) { return r.room > 0; }).map(function (r) {
        return "<li><b>" + WAYS[r.k][0] + " (" + T.money(r.room) + " left).</b> " + WAYS[r.k][1] + "</li>";
      }).join("");
      var ex = "";
      if (ways && !closed) ex = '<h4 class="qw-h">Fastest legitimate ways to fill each gap</h4><ul class="bullets">' + ways + "</ul>";
      var html = count + ex + '<p class="qw-btns"><button type="button" class="btn" id="qw-ics">Add 15 and 31 March reminders (.ics)</button> <button type="button" class="btn ghost" id="qw-card" hidden>Make a share card</button></p>';
      return {
        verdict: verdict, sub: sub,
        table: { head: ["Limit", "Used", "Room left", "Tax you lose if unused"], rows: [
          [sp.ccd1In ? "80C (EPF and your NPS over ₹50,000 counted)" : "80C (EPF counted)", c80in, room80, rows[0].lose],
          ["80D for you", dS, roomS, rows[1].lose],
          { cls: parents ? "" : "mu", cells: ["80D for parents" + (parents ? "" : " (not counted)"), dP, roomP, rows[2].lose] },
          ["NPS 80CCD(1B)", nps, roomN, rows[3].lose]
        ], foot: ["All four together", c80in + dS + dP + nps, fillable, total] },
        cmp: [{ label: "Old regime, on what you have claimed so far", value: cur }, { label: "Old regime, all gaps filled", value: full, win: oldWins }, { label: "New regime", value: newT, win: !oldWins }],
        html: html,
        hint: oldWins ? "" : "<b>Do not invest only for the tax.</b> A 5-year lock-in or a policy you do not need costs more than the tax it saves.",
        work: [["Old-regime tax now", "Salary less ₹50,000 and your deductions of " + T.money(have), cur], ["Room left in the four limits", "80C, 80D, NPS", fillable],
          ["Old-regime tax with all filled", "", full], ["New-regime tax", "₹75,000 standard deduction", newT]],
        notes: ["Each row is worked on its own, so the rows can add up to a little more than the total (the tax rate falls as you fill). Home-loan interest (capped at ₹2 lakh) and other deductions you enter stay counted in every case."],
        n: { days: days, closed: closed ? 1 : 0, cur: cur, full: full, newT: newT, total: total, room80: room80, roomS: roomS, roomP: roomP, roomN: roomN,
          lose80: rows[0].lose, loseS: rows[1].lose, loseP: rows[2].lose, loseN: rows[3].lose, oldWins: oldWins ? 1 : 0, epf: epf },
        share: closed ? "TaxBachat: the 2026-27 tax-saving window has closed. Check this year’s plan:" :
          (oldWins && total ? "I can still save " + T.money(total) + " in tax before 31 March with the old regime. Check yours:" : "I checked my last-minute tax saving before 31 March. Check yours:"),
        card: oldWins && total ? { title: "Before 31 March I can still save", big: T.money(total), sub: "in tax by filling my deduction limits", regime: "old" } : null,
        csv: [["Limit", "Used", "Room left", "Tax you lose if unused"]].concat(rows.map(function (r, i) { return [r.name, [c80in, dS, dP, nps][i], r.room, r.lose]; }))
      };
    },
    init: function () {
      document.addEventListener("click", function (e) {
        var b = e.target.closest ? e.target.closest("#qw-ics, #qw-card") : null;
        if (!b) return;
        if (b.id === "qw-ics") TB.ics(EVENTS, "tax-saving-reminders-2026-27.ics");
        else if (TB.card) {
          var r = TB.calc["march-tax-saver"] && TB.T.read(document.getElementById("tf"));
          var res = r && TB.calc["march-tax-saver"](r);
          if (res && res.card) TB.card(res.card);
        }
      });
    },
    render: function (r) {
      var b = document.getElementById("qw-card");
      if (b) b.hidden = !(window.TB && TB.card) || !!r.empty || !r.card;
    }
  });
})();
