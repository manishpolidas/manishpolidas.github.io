/* Domestic help: this month's pay, a slip and the year's cash (tools/domestic_help.py).
   day = pay / 30 or 26; unpaid days = days off beyond the paid ones; pay = full pay - cut - advance taken back + extra days + gift. */
(function () {
  var TB = window.TB, T = TB.T, G = TB.gstb, m2 = G.m2, r2 = G.r2, D = T.data() || {}, SLUG = "domestic-help-salary-planner";
  var days = function (x) { x = r2(x); return x + (x === 1 ? " day" : " days"); };

  function calc(v) {
    var stop = function (s) { return { empty: true, emptySub: s }; };
    var N = function (k) { return Math.max(0, +v[k] || 0); };
    var pay = N("pay"), off = N("leave"), free = N("free"), adv = N("adv"), rec = N("rec"), extra = N("extra"), gift = N("gift"), bonus = N("bonus"), min = N("min"), basis = v.basis === "26" ? 26 : 30;
    if (!pay) return stop("Enter the monthly pay.");
    if (off > 31 || free > 31 || extra > 31) return stop("Enter days for one month, up to 31.");
    if (rec > adv) return stop(adv ? "Enter an amount to take back that is not more than the advance." : "Enter the advance still to be paid back.");

    var day = pay / basis, un = r2(Math.max(0, off - free)), cut = r2(Math.min(pay, day * un)), plus = r2(day * extra), earned = r2(pay - cut), net = r2(earned + plus + gift - rec);
    if (net < 0) return stop("Enter a smaller amount to take back. It is more than this month’s pay.");
    var left = r2(adv - rec), more = left && rec ? Math.ceil(r2(left / rec)) : 0, year = r2(pay * 12 + bonus), month = r2(year / 12), short_ = min ? r2(Math.max(0, min - pay)) : 0;
    var high = rec > 0 && cut + rec > pay * D.half + 0.005;

    var W = [["Pay for a full month", "", m2(pay)]];
    if (off) W.push(["Cut for unpaid days off", un ? days(un) + " × " + m2(day) : days(off) + " off, all paid", m2(cut)]);
    if (extra) W.push(["Extra days worked", days(extra) + " × " + m2(day), m2(plus)]);
    if (gift) W.push(["Bonus or gift", "", m2(gift)]);
    if (rec) W.push(["Advance taken back", m2(adv) + " − " + m2(rec) + " = " + m2(left) + " left", m2(rec)]);
    W.push(["Pay this month", "", m2(net)]);

    var rows = [["One day’s pay", m2(day)]];
    if (cut) rows.push(["Cut for " + days(un) + " off", m2(cut)]);
    if (adv) rows.push(["Advance left", m2(left) + (more ? ", about " + more + (more === 1 ? " more month" : " more months") : "")]);
    rows.push(["Cost for a year", m2(year)], [bonus ? "Set aside each month, bonus included" : "Set aside each month", m2(month)]);
    if (min) rows.push(["Against the minimum you typed", short_ ? m2(short_) + " a month less" : "Not below it"]);

    var notes = [];
    if (high) notes.push("The cuts come to more than half of the month’s pay. Take back less this month: " + (cut < pay * D.half ? m2(pay * D.half - cut) + " or less keeps it within half." : "the days off alone reach half."));
    if (short_) notes.push("The pay is below the minimum you typed. Check that the figure is for the same hours. If it is, raise the pay.");
    if (adv && !rec) notes.push("Nothing is taken back this month, so the advance stays at " + m2(adv) + ".");
    if (min) notes.push("This page has not checked the minimum you typed.");

    var L = ["PAY NOTE FOR [MONTH AND YEAR]", "", "Worker: [name]", "Paid by: [name]", "", "Full month’s pay: " + m2(pay)];
    if (off) L.push("Days off: " + r2(off) + " (paid " + r2(off - un) + ", unpaid " + un + ")");
    if (cut) L.push("Cut for unpaid days: " + m2(cut));
    if (extra) L.push("Extra days worked (" + r2(extra) + "): " + m2(plus));
    if (gift) L.push("Bonus or gift: " + m2(gift));
    if (rec) L.push("Advance taken back: " + m2(rec));
    L.push("PAID: " + m2(net));
    if (adv) L.push("Advance left: " + m2(left));
    L.push("", "Paid on: [date]   By: [cash / UPI / bank]", "", "Signed: [worker]      [paid by]");
    var slip = L.join("\n");

    return {
      verdict: "Pay <em>" + m2(net) + "</em> this month",
      sub: net === pay ? "That is the full month’s pay." : "The full month’s pay is " + m2(pay) + "." + (un ? " " + days(un) + " off " + (un === 1 ? "is" : "are") + " unpaid." : ""),
      rows: rows, work: W, notes: notes,
      html: '<p><b>A pay note you can copy</b></p><p>Keep one copy each. It proves the payment.</p><textarea id="dhs-slip" class="dhs-m" readonly aria-label="Pay note you can copy">' + TB.esc(slip) +
        '</textarea><p><button type="button" class="btn ghost small" data-copy-from="dhs-slip">Copy the pay note</button></p>',
      next: '<p><b>What to do</b></p><ul class="dhs-l"><li>' + ["Show your worker the sum before you pay.", "Pay by the 7th of next month. UPI or bank leaves a record.", "Get the note signed if you pay in cash."].join("</li><li>") + "</li></ul>",
      csv: [["Step", "How", "Amount"]].concat(W, [[], ["Item", "", "Value"]], rows.map(function (r) { return [r[0], "", r[1]]; })),
      share: "I worked out my house help’s pay on TaxBachat. Nothing leaves the browser.",
      n: { net: net, day: r2(day), un: un, cut: cut, plus: plus, left: left, more: more, year: year, month: month, short: short_, high: high ? 1 : 0, slip: slip }
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
