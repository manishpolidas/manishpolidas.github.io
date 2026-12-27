/* Overtime and per-day salary calculator (tools/overtime_pay.py). One day = monthly pay ÷ the days the visitor picks; one hour =
   one day ÷ the normal hours. The law read for this page: Code on Wages, 2019, section 14 (overtime at not less than twice the
   normal rate) and section 20(2) (a cut for absence can't be a larger share of the pay than the time missed). */
(function () {
  var T = TB.T, m2 = TB.gstb.m2, r2 = TB.gstb.r2;
  var OT_TIMES = 2; // Code on Wages, 2019, section 14
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var num = function (x) { return (+x).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var pl = function (x, w) { return num(x) + " " + w + (x === 1 ? "" : "s"); };
  var ask = function (s) { return { empty: true, emptySub: s }; };

  TB.tool({
    calc: function (v) {
      var what = v.what === "cut" || v.what === "part" ? v.what : "ot", pay = n0(v.pay);
      if (!pay) return ask("Enter your monthly pay.");
      var D = v.basis === "own" ? n0(v.own) : +v.basis || 26;
      if (!D) return ask("Enter the number of days your employer divides the month by.");
      if (D > 31) return ask("Enter 31 days or fewer: a month has no more.");
      var day = pay / D, sal = m2(pay), W = [["Pay for one day", sal + " ÷ " + pl(D, "day"), m2(day)]], rows, hint = [], notes = [], tab = [], n;
      var bases = [26, 30]; if (bases.indexOf(D) < 0) bases.push(D);
      var got = !!(v._given ? v._given.got : v.got != null), G = n0(v.got);
      var csvHead = [["Item", "Figure"]];

      if (what === "ot") {
        var h = n0(v.hrs), H = n0(v.normal);
        if (!H) return ask("Enter the hours in your normal working day.");
        if (H > 24) return ask("Enter 24 hours or fewer for a normal day.");
        if (!h) return ask("Enter the extra hours you worked.");
        var hour = day / H, rate = hour * OT_TIMES, amt = r2(rate * h), gap = got ? r2(amt - G) : 0;
        W.push(["Pay for one hour", m2(day) + " ÷ " + pl(H, "hour"), m2(hour)], ["Overtime rate", m2(hour) + " × " + OT_TIMES, m2(rate)],
          ["Overtime pay", m2(rate) + " × " + pl(h, "hour"), m2(amt)]);
        rows = [["Pay for one day", m2(day)], ["Pay for one normal hour", m2(hour)], ["Overtime rate for one hour", m2(rate)], ["Extra hours", num(h)], ["Overtime pay", m2(amt)]];
        if (got) rows.push(["Overtime you were paid", m2(G)], [gap >= 0 ? "Short by" : "More than this by", m2(Math.abs(gap))]);
        tab = bases.map(function (b) { return ["÷ " + num(b), m2(pay / b / H), m2(pay / b / H * OT_TIMES), m2(pay / b / H * OT_TIMES * h)]; });
        if (got && gap > 0.5) hint.push("Ask your employer for the working: which pay, which divisor and how many hours. A different divisor alone can explain a gap.");
        if (H > 8) hint.push("You typed a normal day of more than 8 hours. Check that some of those hours are not overtime too.");
        n = { day: r2(day), hour: r2(hour), rate: r2(rate), amt: amt, gap: gap };
        return done("Overtime pay: <em>" + m2(amt) + "</em>", pl(h, "extra hour") + " at " + m2(rate) + " each, twice your normal " + m2(hour) + " an hour."
          + (got ? gap > 0.5 ? " You were paid " + m2(G) + ", so you may be short by " + m2(gap) + "." : " You were paid " + m2(G) + ", which is not less than this." : ""),
        { head: ["Month divided by", "One hour", "Overtime hour", "Your overtime"], rows: tab });
      }

      if (what === "cut") {
        var a = n0(v.away), req = n0(v.due);
        if (!a) return ask("Enter the days of unpaid leave.");
        if (a > 31) return ask("Enter 31 days or fewer: this page works on one month.");
        if (req > 31) return ask("Enter 31 or fewer days you were due to work.");
        if (req && a > req) return ask("Enter fewer unpaid days: you can’t miss more days than you were due to work.");
        var cut = r2(Math.min(pay, day * a)), max = req ? r2(pay * a / req) : 0, act = got ? G : cut, over = req ? r2(act - max) : 0;
        W.push(["Cut for unpaid leave", m2(day) + " × " + pl(a, "day") + (day * a > pay ? ", but not more than the month’s pay" : ""), m2(cut)]);
        if (req) W.push(["Most the law lets them cut", sal + " × " + num(a) + " ÷ " + num(req) + " days due", m2(max)]);
        W.push(["Pay left", sal + " − " + m2(cut), m2(pay - cut)]);
        rows = [["Pay for one day", m2(day)], ["Unpaid days", num(a)], ["Cut from your pay", m2(cut)], ["Pay left before PF and tax", m2(pay - cut)]];
        if (req) rows.push(["Most the law lets them cut", m2(max)]);
        if (got) rows.push(["What your employer cut", m2(G)]);
        tab = bases.map(function (b) { var c = Math.min(pay, pay / b * a); return ["÷ " + num(b), m2(pay / b), m2(c), m2(pay - c)]; });
        if (!req) hint.push("Add the days you were due to work this month to check the cut against the legal limit.");
        else if (over > 0.5) hint.push("Being away " + num(a) + " of " + num(req) + " working days is " + T.pct(a / req, 1) + " of the month, so the cut should not be a bigger share of your pay than that. Ask for the working in writing.");
        n = { day: r2(day), cut: cut, left: r2(pay - cut), max: max, over: over };
        return done("Salary cut: <em>" + m2(cut) + "</em>", "For " + pl(a, "unpaid day") + " at " + m2(day) + " a day. You are left with " + m2(pay - cut) + " before PF, tax and other deductions."
          + (req ? over > 0.5 ? " " + (got ? "The cut you typed" : "This") + " is " + m2(over) + " more than the law seems to allow." : " " + (got ? "The cut you typed" : "This") + " is within the legal limit of " + m2(max) + "." : ""),
        { head: ["Month divided by", "One day", "Cut", "Pay left"], rows: tab });
      }

      var p = n0(v.worked);
      if (!p) return ask("Enter the days you are to be paid for.");
      if (p > D) return ask("Enter " + num(D) + " or fewer days to pay for, or change the number the month is divided by. Count both the same way.");
      var got2 = r2(day * p), gp = got ? r2(got2 - G) : 0;
      W.push(["Pay for part of the month", m2(day) + " × " + pl(p, "day"), m2(got2)]);
      rows = [["Pay for one day", m2(day)], ["Days to pay for", num(p)], ["Pay for the part month", m2(got2)]];
      if (got) rows.push(["What you were paid", m2(G)], [gp >= 0 ? "Short by" : "More than this by", m2(Math.abs(gp))]);
      tab = bases.filter(function (b) { return p <= b; }).map(function (b) { return ["÷ " + num(b), m2(pay / b), m2(pay / b * p)]; });
      hint.push("Count both numbers the same way. If you divide by 30, count weekly offs in the days to pay for. If you divide by 26, leave them out.");
      n = { day: r2(day), part: got2, gap: gp };
      return done("Pay for the part month: <em>" + m2(got2) + "</em>", pl(p, "day") + " at " + m2(day) + " a day, before PF, tax and other deductions."
        + (got ? gp > 0.5 ? " You were paid " + m2(G) + ", so ask about the " + m2(gp) + " difference." : " You were paid " + m2(G) + ", which is not less than this." : ""),
      { head: ["Month divided by", "One day", "Part-month pay"], rows: tab });

      function done(verdict, sub, table) {
        notes.push("The law we read does not fix 26 or 30 days for a monthly salary. Your appointment letter, company policy or state rules may.");
        if (what === "ot") notes.push("Hours, limits and who is covered can differ by state and by job.");
        return {
          verdict: verdict, sub: sub, rows: rows, work: W, table: table, hint: hint.join(" "), notes: notes,
          next: what === "part" ? "Leaving the job? <a href=\"../full-and-final-settlement-calculator/\">Work out the whole final settlement</a>."
            : "Low paid and in a firm with 20 or more people? <a href=\"../statutory-bonus-calculator/\">Check your yearly bonus</a>.",
          csv: csvHead.concat(rows), share: "I worked out overtime and per-day pay on TaxBachat. Nothing leaves the browser.", n: n
        };
      }
    },
    render: function (r, v, ctx) {
      var on = [v.what === "cut" || v.what === "part" ? v.what : "ot", v.basis === "own" ? "own" : ""];
      if (ctx.form) ctx.form.querySelectorAll(".otp-k").forEach(function (el) { el.hidden = on.indexOf(el.getAttribute("data-k")) < 0; });
    }
  });
})();
