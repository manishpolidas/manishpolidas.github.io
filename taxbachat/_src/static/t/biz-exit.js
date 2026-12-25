/* Leaving presumptive tax: the five-year rule. If you declared the presumptive profit (6% or 8%) in any of the five
   tax years before this one and now declare less, section 58(7) of the Income-tax Act, 2025 shuts you out of the
   scheme for the next five tax years, and section 58(8) asks for books and a tax audit if your total income is above
   the basic exemption. Whether this year's profit is below the scheme's, and the audit itself, come from TB.auditRule
   (audit-rule.js), the same rule as the tax audit checker, so the two pages give one answer for the same facts.
   The years before 2026-27 were under section 44AD of the 1961 Act: whether they count is read two ways (see the page). */
(function () {
  var T = TB.T, B = TB.biz;
  var NOW = 2026, PAST = [2021, 2022, 2023, 2024, 2025];
  var yr = function (y) { return y + "-" + String(y + 1).slice(2); };
  var span = function (a, b) { return a === b ? yr(a) : yr(a) + " to " + yr(b); };

  TB.tool({
    calc: function (v) {
      var turn = Math.max(0, v.turn || 0);
      if (!turn) return { empty: true, emptySub: "Enter your turnover for 2026-27, then the profit you plan to declare." };
      var cash = Math.min(turn, Math.max(0, v.cash || 0));
      var used = PAST.filter(function (y) { return !!v["u" + y]; });
      var left = +v.left || 0;                                   // a year you already came off the scheme, or 0
      var barNow = left >= NOW - 5 && left < NOW;                // its five-year bar reaches 2026-27
      var regime = v.regime === "old" ? "old" : "new", ex = B.basic(regime, +v.age || 0, true);
      var hasP = !!(v._given && v._given.profit);
      var base = { kind: "biz", turnover: turn, cash: cash, used: used.length > 0, basic: ex };
      var deemed = TB.auditRule(base).deemed;
      var profit = hasP ? +v.profit || 0 : deemed;
      var ti = v._given && v._given.ti ? Math.max(0, v.ti || 0) : Math.max(0, profit);
      var A = TB.auditRule(Object.assign(base, { profit: profit, ti: ti }));
      var scope = A.scope, lower = A.lower, aboveEx = A.aboveEx;

      var verdict, sub, hints = [], notes = [], barFrom = 0, barTo = 0, books = 0, audit = A.level, state;
      var lim = T.lakh(A.plim), deemedM = T.money(deemed);
      if (barNow) {
        state = "barred";
        barFrom = left + 1; barTo = left + 5;
        books = aboveEx ? 1 : 0;
        audit = Math.max(A.why === "turnover" ? 2 : 0, aboveEx ? 1 : 0);
        verdict = "You are <em>already out</em> of the scheme this year";
        sub = "You came off it in " + yr(left) + " after using it, so you can’t use it for " + span(barFrom, barTo) + ". Declare the profit your books show" +
          (aboveEx ? ", and keep books and get an audit: your total income of " + T.money(ti) + " is above the " + T.money(ex) + " basic exemption." : ".");
        hints.push("<b>A bar from the 1961 Act.</b> This bar began under section 44AD(4). The 2025 Act keeps rights and obligations that arose under the old Act (section 536(2)(b)), and most expect the bar to run its course, with books and an audit as under 44AD(5). This is not spelt out for presumptive tax, so confirm with a CA.");
      } else if (!scope) {
        state = "outside";
        verdict = "The scheme <em>isn’t open</em> to you at this turnover";
        sub = "Your turnover of " + B.near(turn, A.plim) + " is over the scheme’s " + lim + " limit" + (A.lowR ? "" : ", which applies because more than 5% of it came in cash") +
          ". Declaring your actual profit in a year like this is not usually read as leaving the scheme, so the five-year rule shouldn’t start.";
        hints.push("<b>Read both ways.</b> Section 58(7) bars someone who “declares profit … in contravention” of the scheme. Most read that as an eligible person choosing to declare less, not someone whose turnover has outgrown the scheme, but the Act doesn’t say so. Confirm with a CA if you will fall back within the limit later.");
      } else if (!lower) {
        state = "stay";
        verdict = "<em>No bar</em>: you declare at least the presumptive profit";
        sub = "Declaring " + T.money(profit) + " (the scheme’s profit is " + deemedM + ") keeps you in the scheme: no books, no audit on this business, and no five-year bar.";
        notes.push("Declaring the presumptive profit in 2026-27 starts a new count: declaring less in any of " + span(NOW + 1, NOW + 5) + " would bar you for the five years after that year.");
      } else if (used.length) {
        state = "exit";
        barFrom = NOW + 1; barTo = NOW + 5;
        books = aboveEx ? 1 : 0;
        verdict = "Declaring less <em>shuts you out</em> for " + span(barFrom, barTo);
        sub = "You used the scheme in " + used.map(yr).join(", ") + ". Declaring " + T.money(profit) + ", below its " + deemedM + ", bars you from it for the next five tax years" +
          (aboveEx ? ", and with total income of " + T.money(ti) + " above the " + T.money(ex) + " basic exemption you keep books and get a tax audit for 2026-27." :
            ". Your total income of " + T.money(ti) + " is within the " + T.money(ex) + " basic exemption, so section 58(8) doesn’t ask for books or an audit this year.");
        hints.push("<b>Do years under section 44AD count?</b> Your earlier years were under the 1961 Act’s section 44AD. Read literally, section 58(7) counts years in which profit was declared under section 58(2), which began on 1 April 2026, so some argue no one can be barred before 2027-28. Others point to section 536(2)(b), which keeps obligations from the old Act, and expect 44AD years to count as they would have under 44AD(4). The Act and the Finance Act, 2026 don’t settle it and there is no CBDT clarification yet. Plan as if they count, and ask a CA.");
        if (aboveEx) hints.push("<b>The audit probably doesn’t turn on that answer.</b> Even if the 44AD years don’t count, section 58(3), read plainly, asks anyone in the scheme who declares less, with income above the basic exemption, to keep books and get an audit (the tax audit checker explains the two readings).");
      } else {
        state = "first";
        books = aboveEx ? 1 : 0;
        verdict = "<em>No five-year bar</em>: you haven’t used the scheme in the last five years";
        sub = "Section 58(7) bars only someone who declared the presumptive profit in one of the five years before. " +
          (aboveEx ? "But your total income of " + T.money(ti) + " is above the " + T.money(ex) + " basic exemption, so section 58(3) probably asks for books and a tax audit." :
            "Your total income of " + T.money(ti) + " is within the " + T.money(ex) + " basic exemption, so no books or audit are asked for on that ground.");
        if (aboveEx) hints.push(TB.auditRule.caveat("turnover", deemedM, false));
      }
      if (A.why === "turnover" && state !== "barred") hints.push("<b>Your turnover needs an audit anyway.</b> It is over the " + A.limWords + " tax audit limit in section 63(1).");

      var verdictAudit = audit === 2 ? "Needed" : audit === 1 ? "Probably needed" : "Not on these grounds";
      var rows = [
        ["Presumptive profit (6% of bank and UPI receipts, 8% of cash)", deemed],
        ["Profit you declare", profit],
        ["Total income", ti],
        ["Basic exemption (" + (regime === "old" ? "old" : "new") + " regime)", ex],
        ["Barred from the scheme", barFrom ? span(barFrom, barTo) : "No"],
        ["Books of account for 2026-27", books ? "Needed" : state === "stay" ? "Not needed on the scheme" : "Only if section 62’s limits are crossed"],
        ["Tax audit for 2026-27", verdictAudit]
      ];
      var table = { head: ["Tax year", "Presumptive scheme"], rows: PAST.concat([NOW, NOW + 1, NOW + 2, NOW + 3, NOW + 4, NOW + 5]).map(function (y) {
        var s;
        if (y < NOW) s = barNow && y > left ? "Barred (1961 Act)" : left === y ? "Declared less" : v["u" + y] ? "Used" : "Not used";
        else if (y === NOW) s = barNow ? "Barred" : !scope ? "Outside the limit" : lower ? "Declared less" : "Used";
        else s = barFrom && y >= barFrom && y <= barTo ? (state === "exit" ? "Barred" : "Barred (1961 Act)") : "Open, if you qualify";
        return { cls: y === NOW ? "hi" : "", cells: [yr(y) + (y === NOW ? " (this year)" : ""), s] };
      }) };

      var work = [["Turnover", "Cash is " + T.pct(turn ? cash / turn : 0) + " of it", turn],
        ["Presumptive profit", "6% of " + T.money(turn - cash) + " plus 8% of " + T.money(cash), deemed],
        ["Profit you declare", hasP ? (lower ? "Below the presumptive profit" : "At least the presumptive profit") : "Not entered: the presumptive profit is assumed", profit],
        ["Years you used the scheme, 2021-22 to 2025-26", used.length ? used.map(yr).join(", ") : "None", ""],
        ["Total income", "Against the " + T.money(ex) + " basic exemption: " + (aboveEx ? "above it" : "within it"), ti],
        ["Result", T.strip(verdict), ""]];
      if (!hasP) notes.push("Enter the profit you plan to declare; until then the presumptive " + deemedM + " is assumed.");
      notes.push("The bar is on the 6% or 8% business scheme only. It doesn’t stop a profession using the 50% scheme or a transporter using the vehicle scheme.");

      return {
        verdict: verdict, sub: sub, rows: rows, table: table, hint: hints.join(" "), notes: notes, work: work,
        n: { barred: barFrom ? 1 : 0, from: barFrom, to: barTo, now: barNow ? 1 : 0, books: books, audit: audit, deemed: deemed, ti: ti, scope: scope ? 1 : 0 },
        share: T.strip(verdict) + ". " + T.strip(sub),
        csv: [["Tax year", "Presumptive scheme"]].concat(table.rows.map(function (r) { return r.cells; }))
      };
    }
  });
})();
