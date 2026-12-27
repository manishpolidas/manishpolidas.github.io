/* Yearly bonus under the Code on Wages, 2019 (tools/statutory_bonus.py). Sections read: 2(a), 2(y), 26, 27, 29, 37, 39, 41.
   Minimum = 8⅓% of the wages earned, or ₹100 (reduced for days not worked, section 27), whichever is higher; maximum = 20%.
   The two monthly limits (who is covered, and the wage the bonus is worked on) are fixed by notification: the visitor types them. */
(function () {
  var T = TB.T, M = T.money, B = TB.biz;
  var MIN_SHARE = 1 / 12, MAX_SHARE = 0.2, FLOOR = 100, MIN_DAYS = 30; // section 26(1) and (3)
  var DUE = { "2025-26": "2026-11-30", "2026-27": "2027-11-30" };      // section 39(1): eight months from 31 March
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var num = function (x) { return (+x).toLocaleString("en-IN", { maximumFractionDigits: 2 }); };
  var ask = function (s) { return { empty: true, emptySub: s }; };
  var PLACE = {
    small: ["Fewer than 20 people work there", "The bonus chapter covers a place where 20 or more people work, or worked on any day of the year. Your contract, a settlement or another law may still give you a bonus."],
    govt: ["You work for a government office or local body", "The bonus chapter leaves these out. Government staff may get a bonus under separate orders."],
    out: ["Your employer is on the list the law leaves out", "Schools, colleges, universities, hospitals not run for profit, LIC and RBI are outside the bonus chapter. Your contract or a settlement may still give you a bonus."]
  };

  TB.tool({
    calc: function (v) {
      var g = function (k) { return v._given ? !!v._given[k] : v[k] != null; };
      var basic = n0(v.basic), total = n0(v.total);
      if (!basic) return ask("Enter your basic pay and DA for one month.");
      if (total && total < basic) return ask("Enter a total pay that is not below your basic pay and DA.");
      var days = n0(v.days), full = n0(v.full);
      if (!full) return ask("Enter the working days in the full year.");
      if (full > 366) return ask("Enter 366 or fewer working days in the year.");
      if (!g("days")) return ask("Enter the days you worked in the year.");
      if (days > full) return ask("Enter fewer days worked: they can’t be more than the working days in the year.");

      var stop = function (why, more) {
        return { verdict: "The law may <em>not give you</em> this bonus", sub: why + ". " + more, notes: ["A “no” here is about the bonus in the Code on Wages only, not about any bonus you were promised."],
          next: "Got a bonus anyway? <a href=\"../bonus-tax-calculator/\">See the tax on it</a>.", n: { ok: 0 } };
      };
      if (PLACE[v.place]) return stop(PLACE[v.place][0], PLACE[v.place][1]);
      if (v.fired) return stop("You were dismissed for one of the listed reasons", "The law takes the bonus away for fraud, violence at work, theft or damage, or a conviction for sexual harassment.");
      if (days < MIN_DAYS) return stop("You worked fewer than " + MIN_DAYS + " days in the year", "The law asks for at least " + MIN_DAYS + " days’ work in the year.");

      var wage = Math.max(basic, total / 2), lim = n0(v.lim), cap = n0(v.cap), minw = n0(v.minw);
      if (lim && wage > lim) return stop("Your wages of " + M(wage) + " a month are above the " + M(lim) + " limit you typed", "Above the limit your government has fixed, a bonus depends on your contract or your employer.");
      var base = cap && wage > cap ? Math.min(wage, Math.max(cap, minw)) : wage;
      var part = days / full, earned = base * 12 * part;
      var min = Math.max(earned * MIN_SHARE, FLOOR * part), max = Math.max(min, earned * MAX_SHARE);
      var said = g("rate") && n0(v.rate) > 0, rate = n0(v.rate), use = said ? Math.min(max, Math.max(min, earned * rate / 100)) : min;
      var had = Math.min(use, n0(v.had)), left = use - had;

      var y = DUE[v.year] ? v.year : "2025-26", due = DUE[y], dueW = B.words(B.day(due)), past = B.gone(due);
      var W = [["Your monthly wages under the law", total / 2 > basic ? "Half of total pay " + M(total) + ", as basic and DA are less than half" : "Basic pay and DA", M(wage)]];
      if (base !== wage) W.push(["Wage the bonus is worked on", "The higher of " + M(cap) + " and " + (minw ? "the minimum wage " + M(minw) : "the minimum wage (not typed)"), M(base)]);
      W.push(["Wages for the year", M(base) + " × 12" + (part < 1 ? " × " + num(days) + " ÷ " + num(full) : ""), M(earned)],
        ["Least bonus", min > earned * MIN_SHARE ? "₹" + FLOOR + (part < 1 ? ", cut for the days not worked" : "") : "8.33% (one-twelfth)", M(min)], ["Most under the law", "20%", M(max)]);
      if (said) W.push(["At the declared rate", num(rate) + "%" + (rate > 20 ? ", held at 20%" : earned * rate / 100 < min ? ", raised to the least bonus" : ""), M(use)]);
      if (had) W.push(["Less festival bonus already paid", M(use) + " − " + M(had), M(left)]);

      var rows = [["Least bonus for the year", M(min)], ["Most under the law", M(max)], said ? ["Bonus at the declared rate", M(use)] : null, had ? ["Already paid this year", M(had)] : null,
        had ? ["Still to come", M(left)] : null, ["To be paid by", dueW]].filter(Boolean);
      var hint = [];
      if (!lim) hint.push("This holds only if your wages are within the monthly limit fixed by your government. Ask HR for the current limit and add it.");
      if (!cap) hint.push("If a lower wage is fixed for working out the bonus, your bonus will be smaller. Add it if you know it.");
      else if (wage > cap && !minw) hint.push("Add the minimum wage for your work: if it is higher than " + M(cap) + ", the bonus is worked on it and is bigger.");
      if (minw && wage < minw) hint.push("Your wages look lower than the minimum wage you typed. Check that first: you may be underpaid.");
      if (said && rate > 20) hint.push("The law’s bonus stops at 20%. Anything more is your employer’s own extra.");
      if (said && rate < 8.33) hint.push("The rate you typed is below the legal least of 8.33%, so the least bonus is shown.");
      if (past && left > 0) hint.push("The usual last date, " + dueW + ", has passed. The government can give an employer more time, so ask in writing if they have it.");

      return {
        verdict: had ? "Still to come: " + (said ? "" : "at least ") + "<em>" + M(left) + "</em>" : said ? "Your bonus: <em>" + M(use) + "</em>" : "Your bonus is at least <em>" + M(min) + "</em>",
        sub: (had ? "That is " + M(use) + " less the " + M(had) + " you already got. " : "") + "The law’s range is " + M(min) + " to " + M(max) + " for " + y + ", if you are covered. " + (past ? "It was due by " : "It is due by ") + dueW + ".",
        rows: rows, work: W, hint: hint.join(" "),
        notes: ["More than the least is due only when the employer’s profits, worked out under the law, allow it.", "A new business may owe no bonus for a year without profit in its first five years.",
          y === "2025-26" ? "The Code began on 21 November 2025, part-way through 2025-26. The old bonus law covered the months before it." : ""].filter(Boolean),
        next: "A bonus is taxed as salary: <a href=\"../bonus-tax-calculator/\">see the tax on it</a>.",
        csv: [["Item", "Figure"]].concat(rows),
        share: "I checked my yearly bonus under the wages law on TaxBachat. Nothing leaves the browser.",
        n: { ok: 1, wage: Math.round(wage), base: Math.round(base), earned: Math.round(earned), min: Math.round(min), max: Math.round(max), bonus: Math.round(use), left: Math.round(left) }
      };
    }
  });
})();
