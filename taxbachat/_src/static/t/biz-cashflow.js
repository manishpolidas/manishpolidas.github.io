/* Business cash-flow planner: month by month, the GST you collect, the income tax you will owe less the TDS clients
   deduct, what is safe to spend, the advance tax dates and a lower TDS worksheet. Income tax comes from TB.tax; the
   profit rules, limits and advance tax percentages are those of the freelancer, presumptive and advance tax
   calculators (biz-freelancer.js, biz-presumptive.js, biz-common.js). */
(function () {
  var T = TB.T, B = TB.biz;
  var MON = ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"];
  // GST registration limit in rupees for services (or goods and services) by state group: ₹20 lakh, or ₹10 lakh in
  // Manipur, Mizoram, Nagaland and Tripura; goods ₹40 lakh, ₹20 lakh in the lower-limit states. Same figures as
  // gstb-reg.js (LIM), from the GST Council registration guide; state groups come from the page data.
  var LIM = { normal: [40, 20], g20s10: [20, 20], ne4: [20, 10], p20: [20, 20] };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var group = function (state) {
    var d = T.data() || {}, g = d.groups || {}, k;
    for (k in g) if (g[k].indexOf(state) >= 0) return k;
    return "normal";
  };

  TB.tool({
    render: function (r, v, ctx) {
      var K = v.books === "reg" ? "reg" : "pres";
      ctx.form.querySelectorAll(".biz-k").forEach(function (el) {
        var d = " " + el.getAttribute("data-k") + " ";
        el.hidden = d.indexOf(" yes ") >= 0 ? v.gst !== "yes" : d.indexOf(" " + K + " ") < 0;
      });
    },
    calc: function (v) {
      var yr = TB.year(), y0 = +String(yr).slice(0, 4) || 2026;
      var rec = [], avg = n0(v.avg), any = false, i;
      for (i = 1; i <= 12; i++) { var x = n0(v["m" + i]); rec.push(x); if (x) any = true; }
      if (!any && avg) rec = rec.map(function () { return avg; });
      var total = rec.reduce(function (a, b) { return a + b; }, 0);
      if (!total) return { empty: true, emptySub: "Enter what you receive each month for " + yr + ", or an average a month." };

      var prof = v.kind !== "biz", pres = v.books !== "reg";
      var cash = Math.min(100, n0(v.cashr)) / 100, low = cash <= 0.05;
      var exp = n0(v.exp), oth = n0(v.oth), ded = n0(v.ded), rg = v.regime === "old" ? "old" : "new";
      var hints = [], work = [];

      // Profit: 50% of receipts for a profession; 6% of digital and 8% of cash receipts for a business (biz-presumptive.js).
      // Limits: profession ₹75 lakh (₹50 lakh if cash is over 5%); business ₹3 crore (₹2 crore).
      var limit = prof ? (low ? 75e5 : 50e5) : (low ? 3e7 : 2e7);
      var route = pres && total <= limit ? "pres" : "books";
      if (pres && total > limit) hints.push("<b>Over the presumptive limit.</b> Receipts of " + B.near(total, limit) + " are over " + T.lakh(limit) + ", so this plan uses regular books: receipts less your expenses.");
      var deemed = prof ? Math.round(total / 2) : Math.round(total * (0.06 * (1 - cash) + 0.08 * cash));
      var profit = route === "pres" ? deemed : Math.max(0, total - exp);
      var calc = TB.tax.both({ age: 0, salary: 0, other: oth + profit, dedOld: ded, dedNew: 0 });
      var t = calc[rg], tax = t.total, other = calc[rg === "new" ? "old" : "new"];

      // TDS: the rate chosen, month by month, on fees before GST.
      var rate = { "10": 0.1, "2": 0.02, "0": 0 }[v.tdsr]; if (rate == null) rate = 0.1;
      var tds = rec.map(function (x) { return Math.round(x * rate); });
      var tdsT = tds.reduce(function (a, b) { return a + b; }, 0);
      var due = tax - tdsT, excess = Math.max(0, -due);

      // GST.
      var reg = v.gst === "yes", gr = (+v.grate || 18) / 100, gin = n0(v.gin);
      var grp = group(v.state), lim = (LIM[grp] || LIM.normal)[v.sup === "goods" ? 0 : 1] * 1e5;
      var out = rec.map(function (x) { return reg ? Math.round(x * gr) : 0; });
      var gstP = rec.map(function (x, k) { return reg ? out[k] - gin : 0; });
      var gstT = gstP.reduce(function (a, b) { return a + b; }, 0);
      var cross = 0, run = 0;
      rec.forEach(function (x, k) { run += x; if (!cross && run > lim) cross = k + 1; });
      if (!reg && cross) hints.push("<b>GST registration limit crossed in " + MON[cross - 1] + ".</b> Your running receipts pass " + T.lakh(lim) + " that month. Registration is due within 30 days of crossing; see the <a href=\"" + TB.base + "gst-registration-checker/\">GST registration checker</a> and confirm the limit for your state" + (v.state ? "" : " (pick your state above)") + ".");
      if (!reg && !cross && total >= lim * 0.9) hints.push("Your receipts for the year are close to the " + T.lakh(lim) + " GST registration limit.");
      if (reg && gstT < 0) hints.push("Input GST is more than the GST you collect over the year, so you carry a credit forward; a negative figure means credit, not money owed.");

      // Set aside: the year's tax shared by receipts, less that month's TDS; none when TDS covers it.
      var aside = rec.map(function (x, k) { return Math.max(0, Math.round(tax * x / total) - tds[k]); });
      var asideT = aside.reduce(function (a, b) { return a + b; }, 0);
      // The tax shared out includes the tax on other income, so with large other income the set-aside can be more than
      // a month's receipts after TDS. Safe to spend never goes below 0; the shortfall has to come from elsewhere.
      var safe = rec.map(function (x, k) { return Math.max(0, x - tds[k] - aside[k]); });
      var safeT = safe.reduce(function (a, b) { return a + b; }, 0);
      var shortBy = rec.reduce(function (a, x, k) { return a + Math.max(0, tds[k] + aside[k] - x); }, 0);
      if (shortBy >= 0.5) hints.push("<b>Nothing is safe to spend " + (safeT ? "in some months" : "this year") + ".</b> The tax to set aside is more than your receipts after TDS by " + T.money(shortBy) +
        (oth ? ", because the tax includes the tax on your other income of " + T.money(oth) + ". Plan to pay that part from the other income or your savings." : ". Plan to pay the rest from your savings."));

      var head = ["Month", "Receipts"].concat(reg ? ["GST to pay"] : []).concat(["TDS deducted", "Tax to set aside", "Safe to spend"]);
      var body = rec.map(function (x, k) {
        var yy = k < 9 ? y0 : y0 + 1;
        return [MON[k] + " " + yy, x].concat(reg ? [gstP[k]] : []).concat([tds[k], aside[k], safe[k]]);
      });
      var foot = ["Year", total].concat(reg ? [gstT] : []).concat([tdsT, asideT, safeT]);

      // Advance tax on the tax left after TDS (percentages and dates from biz-common.js; one payment by 15 March on the presumptive scheme).
      var plan = B.advance(due, route === "pres", Date.UTC(y0, 3, 1)), sched = [], prev = 0;
      plan.forEach(function (p) {
        var lab = String(p[0]);
        sched.push([lab, p[1], p[2], p[2] - prev]); prev = p[2];
      });
      var html = "";
      if (plan.length) html += "<h3>Advance tax, after TDS</h3>" + T.table({ head: ["Due", "Cumulative share", "Cumulative amount", "This instalment"], rows: sched });
      else html += "<p>" + (due > 0 ? "Tax after TDS is under ₹10,000, so no advance tax is due; pay it with your return." : due < 0 ? "TDS is more than your tax, so no advance tax is due." : "No tax is left to pay after TDS.") + "</p>";

      // Lower TDS panel.
      var cert = excess >= 10000 ? 1 : 0, shortf = due >= 10000 ? 1 : 0, msg;
      if (cert) msg = "<b>A lower TDS certificate may help.</b> Clients are likely to deduct about " + T.money(excess) + " more than your tax for the year. That money stays locked up until the refund after you file your return. A certificate in Form 128, applied for on TRACES, can ask named clients to deduct less or nothing. (The ₹10,000 mark used here is this tool's rule of thumb, not a legal limit.)";
      else if (shortf) msg = "<b>Pay advance tax instead.</b> TDS is less than your tax by " + T.money(due) + ", so a lower deduction would only add to what you pay in instalments.";
      else msg = "<b>TDS roughly covers your tax.</b> There is little excess to recover, so a certificate is unlikely to be worth the effort.";
      html += '<div class="cf-pan"><h3>Is a lower TDS certificate worth it?</h3>' +
        "<p>Full-year tax: <b>" + T.money(tax) + "</b>. TDS clients will deduct: <b>" + T.money(tdsT) + "</b>. " +
        (excess ? "Excess locked up until the refund: <b>" + T.money(excess) + "</b>." : "Tax left after TDS: <b>" + T.money(Math.max(0, due)) + "</b>.") + "</p>" +
        "<p>" + msg + "</p><p>Form 128 replaced Form 13 from April 2026. You list each client with their TAN and the amount you expect from them. The Finance Act, 2026 added a simpler online route for small taxpayers; the certificate is issued when conditions set in the rules are met, so check the current rules. A certificate covers only payments made after it is issued, and it lowers TDS, not tax. Information, not advice.</p></div>";

      // Client worksheet (for your own planning; not an official form).
      var cl = T.list(v, "cl").map(function (c) {
        var f = n0(c.cfee), rr = c.crate === "" || c.crate == null || isNaN(+c.crate) ? rate * 100 : n0(c.crate);
        return { name: String(c.cname || "").trim(), tan: String(c.ctan || "").trim().toUpperCase(), fee: f, rate: rr, tds: Math.round(f * rr / 100) };
      }).filter(function (c) { return c.name || c.fee; });
      var wsT = 0, wsF = 0;
      if (cl.length) {
        cl.forEach(function (c) { wsT += c.tds; wsF += c.fee; });
        html += '<div class="cf-ws"><h3>Client worksheet</h3><p>Your own planning list for a certificate application. Not an official form.</p><table><thead><tr><th>Client</th><th>TAN</th><th class="n">Expected fees</th><th class="n">TDS rate</th><th class="n">TDS expected</th></tr></thead><tbody>' +
          cl.map(function (c) { return "<tr><td>" + esc(c.name) + "</td><td>" + esc(c.tan) + '</td><td class="n">' + T.money(c.fee) + '</td><td class="n">' + T.pct(c.rate / 100, c.rate % 1 ? 2 : 0) + '</td><td class="n">' + T.money(c.tds) + "</td></tr>"; }).join("") +
          '</tbody><tfoot><tr><td colspan="2">Total</td><td class="n">' + T.money(wsF) + '</td><td></td><td class="n">' + T.money(wsT) + "</td></tr></tfoot></table></div>";
      }

      work.push(["Receipts for the year", "Before GST and TDS", total]);
      work.push([route === "pres" ? (prof ? "Presumptive profit" : "Presumptive profit") : "Profit from books",
        route === "pres" ? (prof ? "50% of receipts" : "6% of digital and 8% of cash receipts") : "Receipts less " + T.money(exp) + " of expenses", profit]);
      if (oth) work.push(["Other income", "", oth]);
      work.push(["Income tax, " + (rg === "new" ? "new" : "old") + " regime", "Through the same tax engine as the calculators", tax]);
      work.push(["Less TDS clients deduct", T.pct(rate, 0) + " of receipts", -tdsT]);
      work.push([due >= 0 ? "Left to pay" : "Excess TDS, refundable", "", Math.abs(due)]);
      if (reg) work.push(["GST to pay for the year", "GST collected at " + T.pct(gr, gr * 100 % 1 ? 1 : 0) + " less input GST of " + T.money(gin) + " a month", gstT]);

      var csv = [["Month", "Receipts", "GST to pay", "TDS deducted", "Tax to set aside", "Safe to spend"]]
        .concat(body.map(function (b) { return [b[0], b[1], reg ? b[2] : 0].concat(b.slice(reg ? 3 : 2)); }))
        .concat([["Year", total, reg ? gstT : 0, tdsT, asideT, safeT]]);

      return {
        verdict: "Set aside <em>" + T.money(asideT) + "</em> for tax",
        sub: "Of " + T.money(total) + " received in " + yr + ", " + T.money(tdsT) + " is TDS clients deduct and " + (safeT ? T.money(safeT) + " is safe to spend" : "nothing is safe to spend, as the tax to set aside is more than what is left after TDS" + (oth ? " (it includes the tax on your other income)" : "")) + (reg ? ", with GST of " + T.money(gstT) + " passed on separately" : "") + ". Income tax for the year is " + T.money(tax) + " in the " + (rg === "new" ? "new" : "old") + " regime" + (other.total < tax ? "; the " + (rg === "new" ? "old" : "new") + " regime would cost " + T.money(tax - other.total) + " less." : "."),
        table: { head: head, rows: body, foot: foot },
        html: html,
        hint: hints.join(" "),
        work: work,
        notes: ["Planning figures for information, not advice. The site is not the Income Tax Department or any official body; confirm dates and limits on the official portals.",
          "Fees are taken before GST. Business costs are not subtracted from the safe-to-spend figure."],
        n: { receipts: total, profit: profit, tax: tax, tds: tdsT, due: Math.max(0, due), excess: excess, aside: asideT, safe: safeT,
          gst: gstT, gstRows: reg ? 1 : 0, cross: cross, inst: plan.length, adv: plan.length ? due : 0, cert: cert, payAdv: shortf,
          route: route === "pres" ? 1 : 0, otherTax: other.total, wsTds: wsT,
          m1: aside[0], m8: aside[7], s1: safe[0], short: shortBy },
        share: "My tax set-aside plan for " + yr + ": " + T.money(asideT) + " for income tax.",
        csv: csv
      };
    }
  });
})();
