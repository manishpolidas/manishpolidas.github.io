/* Personal loan true cost calculator (tools/debt_cost.py): the yearly rate at which the instalments repay the money really
   received (loan less fees, GST on them and insurance), or the cash price given up in a no-cost EMI (TB.vehb.solveRate). A loan
   for a few days, repaid once: extra / received x 365 / days. */
(function () {
  var T = TB.T, V = TB.vehb, M = T.money, R = Math.round, TOP = 999;
  var stop = function (s) { return { empty: true, emptySub: s }; };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  // A loan for a few days, repaid in one go.
  function short(v) {
    var got = v.dgot, back = v.dback, d = R(v.ddays);
    if (!(got > 0)) return stop("Enter the amount that reached your bank.");
    if (!(back > 0)) return stop("Enter the amount you must repay.");
    if (!(d >= 1)) return stop("Enter the number of days, 1 or more.");
    if (d > 365) return stop("Enter 365 days or fewer. For a longer loan paid monthly, choose “A loan paid to me”.");
    if (back < got) return stop("Enter the two amounts again. You repay " + M(back) + ", less than the " + M(got) + " you got.");
    var extra = back - got, rate = extra / got * 365 / d * 100, day = extra / got * 100 / d, free = extra === 0;
    var comp = (Math.pow(back / got, 365 / d) - 1) * 100, show = !free && comp <= 1000;
    var pc = function (x) { return x.toLocaleString("en-IN", { maximumFractionDigits: 2 }) + "%"; };
    var days = d + (d === 1 ? " day" : " days"), per = day > 0 && day < 0.005 ? "Under ₹0.01" : "₹" + day.toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    var rows = [["Simple yearly rate", pc(rate)]];
    if (show) rows.push(["Yearly rate with interest on interest", pc(comp)]);
    rows.push(["Extra you pay", extra], ["Cost per ₹100 per day", per], ["Money you really get", got], ["Amount to repay", back]);
    var work = [["Extra you pay", M(back) + " − " + M(got), extra], ["Cost per ₹100 per day", M(extra) + " ÷ " + M(got) + " × 100 ÷ " + d, per],
      ["Simple yearly rate", M(extra) + " ÷ " + M(got) + " × 365 ÷ " + d, pc(rate)]];
    if (show) work.push(["With interest on interest", "If you borrowed again on the same terms all year, adding the cost each time", pc(comp)]);
    var verdict = free ? "This costs you <em>nothing extra</em>" : "Your loan really costs <em>" + pc(rate) + " a year</em>";
    var todo = free ? ["Check for a fee that is not in the amount to repay.", "Repay on time, so it stays free."]
      : ["Ask the app for its APR and every charge in writing.", "Compare this with a bank loan, or an advance from your employer.", "Try not to take a new loan to repay this one."];
    return {
      verdict: verdict, sub: free ? "You repay just what you got." : "You get " + M(got) + " and repay " + M(back) + " in " + days + ": " + M(extra) + " extra.",
      rows: rows, work: work, html: free ? "" : T.bars([["Money you really get", got, got / back], ["Extra you pay", extra, extra / back, "acc"]]),
      notes: ["This assumes you repay on the due date. Late charges would make it cost more."],
      next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
      n: { rate: +rate.toFixed(2), comp: show ? +comp.toFixed(2) : -1, day: +day.toFixed(4), extra: R(extra) },
      share: T.strip(verdict) + "."
    };
  }

  TB.tool({
    render: function (r, v) {
      var k = v.kind || "loan", on = { "lt-loan": k === "loan", "lt-shop": k === "shop", "lt-days": k === "days", "lt-emi": k !== "days" };
      Object.keys(on).forEach(function (id) { var el = document.getElementById(id); if (el) el.hidden = !on[id]; });
    },
    calc: function (v) {
      if (v.kind === "days") return short(v);
      var shop = v.kind === "shop", start = shop ? v.cash : v.amt, n = R(v.mon), emi = v.emi;
      if (!(start > 0)) return stop(shop ? "Enter the price if you pay in full today." : "Enter the loan amount.");
      if (!(emi > 0)) return stop("Enter the monthly instalment.");
      if (!(n >= 1)) return stop("Enter the number of monthly instalments, 1 or more.");
      if (n > 360) return stop("Enter 360 instalments or fewer.");
      if (v.gst > 100) return stop("Enter GST as a percentage of the fee, not in rupees.");
      var fee = v.fee || 0, tax = fee * (v.gst || 0) / 100, ins = v.ins || 0, down = shop ? v.down || 0 : 0, cut = fee + tax + ins;
      if (down >= start) return stop("Enter a down payment smaller than the price.");
      var net = start - down - cut, paid = emi * n, extra = paid - net;
      if (net <= 0) return stop("Enter smaller fees. These are as large as the " + (shop ? "amount you are borrowing." : "loan itself."));
      if (!shop && extra < -1) return stop("Enter the instalment and number of months again. Together they pay back " + M(paid) + ", less than the " + M(net) + " you get.");

      var rate = V.solveRate(net, emi, n), over = rate > TOP, free = extra <= 1;
      if (free) rate = 0;
      var words = over ? "over 1,000%" : V.rt(rate, 1), quo = !shop && v._given.quo ? v.quo : null;
      var getName = shop ? "What the EMI really lends you" : "Money you really get";
      var rows = [["True yearly rate", over ? "Over 1,000%" : V.rt(rate)]];
      if (quo != null) rows.push(["Rate you were told", V.rt(quo)]);
      rows.push([getName, net], ["Total of your instalments", paid], [extra < 0 ? "You save" : "Extra you pay", Math.abs(extra)]);
      if (cut) rows.push(["Of which fees, GST and insurance", cut]);

      var hint = [];
      if (quo != null && !free) {
        var flat = (paid - start) / start / (n / 12) * 100, red = V.solveRate(start, emi, n);
        if (n > 1 && quo > 0 && Math.abs(flat - quo) < 0.3 && red > quo + 1)
          hint.push("<b>The rate you were told looks like a flat rate.</b> It charges interest on the full loan even after you have repaid part of it. " + link("flat-vs-reducing-rate-calculator", "See how flat rates work") + ".");
        else if (rate > quo + 0.5) hint.push("<b>The true rate is higher than the " + V.rt(quo) + " you were told.</b> " + (red > quo + 0.5 ? "The instalments themselves are higher than that rate needs. Ask the lender why." : "The money taken at the start makes the difference."));
      }
      var verdict = free ? (extra < -1 ? "This EMI is <em>cheaper than paying today</em>" : "This costs you <em>nothing extra</em>")
        : (shop ? "This EMI really costs <em>" : "Your loan really costs <em>") + words + " a year</em>";
      var sub = free ? (extra < -1 ? "You pay " + M(-extra) + " less than the price today, fees included." : "You pay back what you got, with no interest or fees.")
        : shop ? "You pay " + M(extra) + " more than if you paid today." : "You get " + M(net) + " and pay back " + M(paid) + ": " + M(extra) + " extra.";
      var work = [[shop ? "Price if you pay today" : "Loan amount", "As you entered it", start]];
      if (down) work.push(["Down payment", "Paid on day one, so not borrowed", -down]);
      if (fee) work.push(["Fees", "Taken at the start", -fee]);
      if (tax) work.push(["GST on the fees", M(fee) + " × " + v.gst + "%", -tax]);
      if (ins) work.push(["Insurance or add-ons", "Taken at the start", -ins]);
      work.push([getName, "What is left", net], ["Total of your instalments", M(emi) + " × " + n, paid]);
      work.push(["True yearly rate", free ? "Nothing extra is paid, so there is no interest" : "The monthly rate at which " + n + " payments of " + M(emi) + " repay " + M(net) + ", times 12", over ? "Over 1,000%" : V.rt(rate)]);
      if (!free && !over) work.push(["With interest on interest", "The same rate, compounded every month for a year", V.rt(V.eff(rate))]);

      var todo = free ? ["Check the papers for fees that are not in this sum.", "Pay every instalment on time, so it stays free."]
        : ["Ask the lender for its APR in writing, and compare it with " + words + ".",
          ins ? "Ask if you can refuse the insurance or add-ons." : "Ask if any fee can be dropped.",
          shop ? "If you have the money, compare with paying in full today." : "Get another offer for the same number of months, and compare the true rates."];
      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint.join("<br>"), work: work,
        html: extra > 0 ? T.bars([[getName, net, net / paid], ["Extra you pay", extra, Math.min(1, extra / paid), "acc"]]) : "",
        notes: ["This counts the first instalment one month after you get the money. If it is taken sooner, the true rate is higher."],
        next: "<p><b>What to do</b></p><ul><li>" + todo.join("</li><li>") + "</li></ul>",
        n: { rate: +rate.toFixed(2), net: R(net), paid: R(paid), extra: R(extra), cut: R(cut), over: over },
        share: T.strip(verdict) + "."
      };
    }
  });
})();
