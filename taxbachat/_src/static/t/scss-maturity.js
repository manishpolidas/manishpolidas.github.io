/* SCSS at maturity (tools/scss_maturity.py quotes the scheme).
     matures = opening date + 5 years, + 3 for each extension already taken; last day for Form 4 = one year after that
     an extension runs from the maturity date, at the SCSS rate on that day (page data "known", or the visitor's figure)
     closing early: rule.y1, y2 and ext1 of the deposit. Interest, tax and TDS: TB.ssav.scss, the SCSS calculator's own sum. */
(function () {
  var TB = window.TB, T = TB.T, Q = TB.eq, M = T.money, SLUG = "scss-maturity-choices";
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };
  var le = function (a, b) { return !Q.before(b, a); };

  function calc(v) {
    var d = T.data() || {}, R = d.rule || {}, S = d.scss || {}, g = v._given || {};
    var n = { state: "", mat: "", last: "", end: "", rate: null, q: null, cut: null };
    var no = function (s) { return { empty: true, emptySub: s, n: n }; };
    var today = Q.today(), od = v.sm_od || "", amt = v.sm_amt || 0, ext = +(v.sm_ext || 0), cl = v.sm_cl || "";
    if (!od) return no("Enter the date you opened the account.");
    if (!Q.valid(od)) return no("Enter the opening date again: it does not exist.");
    if (Q.before(today, od)) return no("Enter an opening date that is not in the future.");
    if (Q.before(od, "2004-01-01")) return no("Enter the opening date again: the scheme did not exist that early.");
    if (!(amt > 0)) return no("Enter the amount in the account.");
    if (amt < S.min || amt % S.step) return no("Enter the amount in thousands: SCSS takes ₹1,000 or a multiple of it.");
    if (amt > S.max) return no("Enter ₹30 lakh or less: that is the most for all your SCSS accounts.");
    if (g.sm_rate && !(v.sm_rate > 0 && v.sm_rate <= 20)) return no("Enter the rate as a yearly percentage, such as " + d.rates.scss + ".");
    if (cl && !Q.valid(cl)) return no("Enter the closing day again: it does not exist.");
    if (cl && Q.before(cl, od)) return no("Enter a closing day after the day you opened the account.");

    var add = function (y) { return Q.addMonths(od, 12 * y); };
    var first = add(R.years), mat = add(R.years + R.block * ext), last = add(R.years + R.block * ext + 1), end = add(R.years + R.block * (ext + 1));
    if (ext && Q.before(today, add(R.years + R.block * (ext - 1)))) return no("Choose fewer extensions: that one has not started yet.");
    n.mat = mat; n.last = last; n.end = end;

    // The rate on the maturity day: the visitor's, or the site's if that day is in a period it has. Never guessed.
    var K = (d.known || []).filter(function (k) { return le(k[0], mat) && le(mat, k[1]); })[0];
    var rate = g.sm_rate ? v.sm_rate : K ? K[2] : null, now = d.rates.scss, use = rate == null ? now : rate;
    var o = TB.ssav.scss({ amt: amt, rate: use, age: v.age, salary: v.salary, oinc: v.oinc, regime: v.regime, _given: { amt: true, rate: true, age: g.age } }).n;
    n.rate = rate; n.q = rate == null ? null : o.q; n.q3 = rate == null ? null : o.year * R.block; n.shown = o.q; n.tds = o.tds; n.tax = o.tax;

    var rows = [["Opened on", Q.words(od)], [ext ? "First 5 years ended on" : "Matures on", Q.words(first)]], notes = [], hint = "", ev = [], next, verdict, sub;
    if (ext) rows.push(["Your extension ends on", Q.words(mat)]);
    rows.push(["Last day to give Form 4 to extend", Q.words(last)], ["If you extend, it runs to", Q.words(end)]);
    var early = add(R.years + R.block * ext + 1), extCut = Math.round(amt * R.ext1);

    if (rate != null) {
      rows.push(["Rate if you extend", rate + "%" + (g.sm_rate ? " (yours)" : "")], ["Interest every three months", o.q], ["Interest in 3 years", n.q3]);
    } else {
      rows.push(["Rate if you extend", "Not on this site yet"], ["For comparison: every three months at " + now + "%", o.q]);
      notes.push("The rate is the one in force on " + Q.words(mat) + ". " + (Q.before(mat, d.known[0][0]) ? "This site does not hold SCSS rates that far back." : "This site has rates only up to " + Q.words(d.known[d.known.length - 1][1]) + ", and we do not guess.") +
        " Ask your branch, then type it above. The figure at " + now + "% (" + d.quarter + ") only shows the scale.");
    }
    var taxed = v.salary > 0 || v.oinc > 0;
    if (taxed) rows.push(["Tax on a year’s interest", o.tax]);
    else notes.push("The interest is taxed at your slab rate. Add your pension under “Tax, or a rate from your branch” to see the tax.");
    if (o.tds) { rows.push(["TDS a year, 10% (not extra tax)", o.tds]); if (taxed && !o.withI) notes.push("Your tax works out to nil, so Form 121 (the old 15H) can stop the TDS."); }
    if (g.age && v.age < 60) notes.push("Under 60, TDS starts at a lower amount of interest, and a new account needs you to meet the early-retirement conditions.");
    rows.push(["Cut if you extend, then close before " + Q.words(early), extCut]);

    var form4 = "Extend: give Form 4 by " + Q.words(last) + ". Go early and keep a stamped copy.";
    var fresh = "Open a new one: close this first, then open it at the rate on that day, for 5 years.";
    if (Q.before(today, mat)) {
      var left = Q.day(mat) - Q.day(today);
      n.state = ext ? "extended" : "running"; n.left = left;
      verdict = (ext ? "Your extension ends on <em>" : "Your SCSS matures on <em>") + Q.words(mat) + "</em>";
      sub = "That is " + days(left) + " away. From that day you can take the money, extend for 3 years, or open a new account. The form to extend is due by " + Q.words(last) + ".";
      next = ["Take the money: give Form 3 on or after " + Q.words(mat) + ".", form4, fresh];
      ev.push({ iso: mat, slug: SLUG, name: "SCSS account matures", line: "Take the money, give Form 4 to extend, or open a new account." });
      if (ext) {
        var free = add(R.years + R.block * (ext - 1) + 1);
        next.unshift(Q.before(today, free) ? "Need it sooner? Closing before " + Q.words(free) + " costs " + M(extCut) + ". From then on nothing is cut." : "Need it sooner? Your extension is over a year old, so you can close it with nothing cut.");
      }
    } else if (le(today, last)) {
      var l2 = Q.day(last) - Q.day(today);
      n.state = "window"; n.left = l2;
      verdict = "Choose by <em>" + Q.words(last) + "</em>";
      sub = (ext ? "Your extension ended on " : "Your SCSS matured on ") + Q.words(mat) + ". " + (l2 ? "You have " + days(l2) + " left to extend it." : "Today is the last day to extend it.");
      hint = (l2 <= 30 ? "<b>Go to your bank or post office now</b> if you want to extend. " : "") + "If you do nothing, the money earns only the lower savings account rate.";
      next = ["Take the money: give Form 3 any time now.", form4 + " It still counts from " + Q.words(mat) + ".", fresh];
    } else {
      n.state = "over";
      verdict = "The time to extend <em>ended on " + Q.words(last) + "</em>";
      sub = "Your money is safe, but it now earns only the savings account rate. Take it out, or move it to a new account.";
      hint = "Did you give Form 4 in time? Then open “Already extended it once or more?” above and choose how many times.";
      rows = rows.slice(0, ext ? 3 : 2).concat([["Last day to extend was", Q.words(last)]]); notes = [];
      n.rate = n.q = n.q3 = null;
      next = ["Take the money: give Form 3.", fresh + " Today’s rate on this site is " + now + "% (" + d.quarter + ")."];
    }
    if (n.state !== "over") ev.push({ iso: last, slug: SLUG, name: "Last day to extend SCSS", line: "Give Form 4 before this day if you want 3 more years. Confirm the last day with your branch." });

    if (cl) {   // paragraph 6: which stretch of the account the closing day falls in
      var cut = 0, why, two = add(2), j = 0;
      if (Q.before(cl, add(1))) { cut = null; why = "within 1 year: the interest you were paid is taken back from the deposit"; }
      else if (Q.before(cl, two)) { cut = R.y1; why = "between 1 and 2 years: 1.5% of the deposit"; }
      else if (Q.before(cl, first)) { cut = R.y2; why = "between 2 and 5 years: 1% of the deposit"; }
      else {
        while (j < ext && le(add(R.years + R.block * (j + 1)), cl)) j++;      // extensions finished by that day
        if (j < ext && Q.before(cl, add(R.years + R.block * j + 1))) { cut = R.ext1; why = "in the first year of an extension: 1% of the deposit"; }
        else why = j < ext ? "more than a year into an extension: nothing is cut" : "it has matured by then: nothing is cut";
      }
      n.cut = cut == null ? -1 : Math.round(amt * cut); n.back = cut == null ? -1 : amt - n.cut;
      rows.push(["Closing on " + Q.words(cl), cut == null ? "All interest taken back" : cut ? n.cut : "Nothing cut"]);
      if (cut) rows.push(["You get back", n.back]);
      hint = "<b>Closing on " + Q.words(cl) + ":</b> " + why + "." + (Q.before(cl, first) ? " If you claimed 80C on the deposit, that is taxed back too." : "") +
        (!cut && cut !== null && j === ext && n.state !== "over" ? " If you extend first and close before " + Q.words(early) + ", " + M(extCut) + " is cut." : "") + (hint ? "<br>" + hint : "");
    }
    if (Q.before(od, "2019-12-12")) notes.push("You opened it before 12 December 2019, under an older scheme. Ask the branch which rules apply.");
    notes.push("Confirm the last day, the rate and any cut with your bank or post office. We could not open their official pages.");

    return {
      verdict: verdict, sub: sub, rows: rows, hint: hint, notes: notes,
      html: ev.length ? "<p>" + ev.map(function (e) {
        return '<button type="button" class="btn ghost small" data-ics-one="' + TB.esc(JSON.stringify(e)) + '" data-file="scss-' + e.iso + '.ics">Add ' + Q.words(e.iso) + " to my calendar</button>";
      }).join(" ") + "</p>" : "",
      next: '<p><b>What you can do</b></p><ul class="scm-l"><li>' + next.join("</li><li>") + "</li></ul>",
      n: n, text: T.strip(verdict) + ". " + sub, csv: [["Item", "Value"]].concat(rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
