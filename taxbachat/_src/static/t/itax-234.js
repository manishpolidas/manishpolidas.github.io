/* Interest calculator: 234A for a late return, 234B when advance tax was under 90% of the tax, 234C for each short
   instalment (now sections 423, 424 and 425 of the Income-tax Act, 2025), worked from the dates you paid and
   filed. The sums are in itax-lib.js. */
(function () {
  var T = TB.T, X = TB.itax, money = T.money;
  var mo = function (n) { return n + (n === 1 ? " month" : " months"); };

  TB.tool({
    calc: function (v) {
      var g = function (k) { return Math.max(0, +v[k] || 0); };
      var year = v.year === "2025-26" ? "2025-26" : "2026-27", newAct = year === "2026-27";
      var sec = function (old, now) { return newAct ? old + " (now " + now + ")" : old; };
      var age = Math.round(g("age")), res = v.res !== "nr", business = v.bt === "yes" || v.bt === "pres", single = v.bt === "pres";
      var pl = X.plan(year, single), tax = g("tax"), tds = g("tds"), fix = [];
      if (!tax) return { empty: true, emptySub: "Enter the tax on your income for the year: the total tax in your return." };
      var given = X.ok(v.due), due = given ? v.due : business ? pl.dueBiz : pl.due, filed = X.ok(v.filed) ? v.filed : due;
      if (due < pl.april) return { empty: true, emptySub: "The due date for " + year + " can’t be before 1 April " + pl.april.slice(0, 4) + "." };
      if (filed < pl.april) return { empty: true, emptySub: "A return for " + year + " can only be filed from 1 April " + pl.april.slice(0, 4) + "." };
      var paid = [g("p1"), g("p2"), g("p3"), g("p4"), g("p5")], sat = g("sat"), satd = X.ok(v.satd) ? v.satd : sat ? filed : "";
      if (sat && satd < pl.april) {
        var wi = satd <= pl.all[0].iso ? 0 : satd <= pl.all[1].iso ? 1 : satd <= pl.all[2].iso ? 2 : satd <= pl.all[3].iso ? 3 : 4;
        paid[wi] += sat;
        fix.push("Tax paid by 31 March counts as advance tax, so we’ve counted the " + money(sat) + " you paid on " + X.words(satd) + " as paid " + X.windows(year)[wi] + ".");
        sat = 0; satd = "";
      }
      var adv = X.sum(paid), net = Math.max(0, tax - tds), liable = net >= 10000 && !X.noAdvance(res, age, business);
      var later = [0, g("g2"), g("g3"), g("g4"), g("g5")];

      var c = liable ? X.i234c({ year: year, due: net, paid: paid, single: single, later: later }) : { rows: [], total: 0 };
      var b = liable ? X.i234b({ year: year, assessed: net, adv: adv, sat: sat, satDate: satd, end: filed }) : { total: 0, parts: [], unpaid: 0 };
      var satBefore = sat && satd <= due ? sat : 0, satLate = sat && satd > due && satd <= filed ? sat : 0, owed = Math.max(0, net - adv);
      var a = X.i234a({ tax: owed, satBefore: satBefore, due: due, filed: filed, paid: satLate, paidOn: satLate ? satd : "" });
      var total = a.total + b.total + c.total;

      // How we worked it out.
      var work = [["Tax on your income", "", tax], ["Less TDS, TCS and relief", "", -tds], ["Tax after TDS and TCS", "The base for 234B and 234C", net]];
      if (!liable) work.push(["Advance tax due?", net < 10000 ? "No: the tax after TDS and TCS is under ₹10,000" : "No: you’re a resident aged 60 or more with no business income", "No"]);
      c.rows.forEach(function (x) {
        work.push([sec("234C", "425") + ": " + X.words(x.iso), T.pct(x.pct) + " of " + money(x.base) + (x.after ? " (leaving out " + money(x.after) + " of tax on later gains)" : "") +
          " = " + money(Math.round(x.need)) + "; paid by then " + money(x.paid) + (x.free ? ": at least " + T.pct(x.tol) + ", so nothing is charged" :
            x.short ? "; " + money(x.amt) + " short, rounded down to ₹100, × 1% × " + mo(x.months) : ": nothing short"), x.interest]);
      });
      if (liable) {
        if (!b.applies) work.push([sec("234B", "424"), "Advance tax of " + money(adv) + " is at least 90% of " + money(net) + ", so nothing is charged", 0]);
        else b.parts.forEach(function (p) {
          work.push([sec("234B", "424") + ": " + X.words(p.from) + " to " + X.words(p.to), money(p.amt) + " (" + (p.from === pl.april ? "tax less advance tax" : "what was still unpaid") +
            ", rounded down to ₹100) × 1% × " + mo(p.months), p.interest]);
        });
      }
      work.push(a.months ? [sec("234A", "423") + ": " + X.words(X.next(due)) + " to " + X.words(filed), money(a.amt) + " unpaid on the due date, rounded down to ₹100, × 1% × " + mo(a.months) +
          (a.m1 < a.months ? "; " + mo(a.m1) + " on the full amount, then " + mo(a.months - a.m1) + " on " + money(a.rem) + " after the " + money(satLate) + " you paid on " + X.words(satd) : ""), a.total] :
        [sec("234A", "423"), filed <= due ? "Filed by the due date, " + X.words(due) + ", so nothing is charged" : "Nothing was unpaid on the due date", 0]);
      work.push(["Interest in all", "", total]);

      // What to do about it.
      var hint = "", left = Math.max(0, net - adv - sat);
      if (left >= 100 && liable) hint = "<b>Pay what’s left now.</b> " + money(left) + " of tax is still unpaid, and 234B adds about " + money(X.down100(left) * 0.01) +
        " for each month or part of a month until you pay it.";
      else if (a.months) hint = "<b>Filing late costs a fee too.</b> On top of this interest there’s a late fee under 234F: see the " +
        '<a href="' + TB.base + 'late-filing-fee-calculator/">late filing fee calculator</a>.';
      else if (!total && liable) hint = "<b>No interest.</b> You paid enough by each date and filed on time.";
      // ---- BEGIN round-110 I23: how to stop it growing. Same sums (itax-lib.js) with the balance paid today; no figure above changes.
      var today = v._today || TB.todayIST(), need90 = Math.ceil(0.9 * net - adv), save = 0;
      if (liable && need90 > 0 && !sat && today <= pl.last && today >= pl.start) hint = "<b>You can still stop 234B.</b> Pay at least " + money(need90) + " more by " + X.words(pl.last) +
        " and none is charged. If you don’t, it adds about " + money(X.down100(left) * 0.01) + " for each month or part of a month from " + X.words(pl.april) + ".";
      else if (left >= 100 && !sat && today >= pl.april && today < filed) {
        var b2 = liable ? X.i234b({ year: year, assessed: net, adv: adv, sat: left, satDate: today, end: filed }).total : 0;
        var a2 = X.i234a({ tax: owed, satBefore: today <= due ? left : 0, due: due, filed: filed, paid: today > due ? left : 0, paidOn: today > due ? today : "" }).total;
        save = a.total + b.total - a2 - b2;
        if (save > 0) hint = (hint ? hint + " " : "") + "Pay it today, " + X.words(today) + ", instead of on " + X.words(filed) + " and you save about " + money(save) + ".";
      }
      if (a.months && a.rem) hint += (hint ? " " : "") + "The late-return interest (234A) grows by about " + money(a.rem * 0.01) + " a month until you file.";
      // ---- END round-110 I23
      var notes = fix.map(function (f) { return "<b>Note.</b> " + f; }).concat([
        "Interest is 1% a month, and part of a month counts as a whole one. Each amount is rounded down to a multiple of ₹100 first.",
        "We take the self-assessment tax you enter as tax alone. The interest and any fee paid with it don’t reduce the tax still due.",
        "The department works out the final figure when it processes your return; if tax is still unpaid then, 234B runs to that date."
      ]);
      if (business && !given) notes.unshift("We took " + X.words(due) + " as the due date of your return: the date for business or professional income without an audit. With an audit it is 31 October (21 November 2026 for 2025-26). Enter your own due date to change it.");
      if (liable && !adv && ![1, 2, 3, 4, 5].some(function (i) { return v._given["p" + i]; })) notes.unshift("We counted no advance tax. If you paid any, add it above: the interest comes down.");
      if (!X.ok(v.filed) && due < today) notes.unshift("We counted to " + X.words(due) + ", the due date, and that has passed. Not filed yet? Type the date you will file.");
      if (single) notes.unshift("With presumptive income under 44AD or 44ADA, only the 15 March instalment counts for 234C.");
      if (a.months && !hint) notes.unshift("A late return also costs a fee under 234F: see the <a href=\"" + TB.base + "late-filing-fee-calculator/\">late filing fee calculator</a>.");

      var box = function (label, amt, rows) { return { label: label, value: amt, rows: rows }; };
      var n = { total: total, a: a.total, b: b.total, c: c.total, net: net, adv: adv, aMonths: a.months, left: left, save: save };
      c.rows.forEach(function (x) { n["c" + (x.k + 1)] = x.interest; });
      b.parts.forEach(function (p, i) { n["bMonths" + (i + 1)] = p.months; });
      return {
        verdict: total ? "Interest you owe: <em>" + money(total) + "</em>" : "No interest <em>to pay</em>",
        sub: total ? [a.total ? money(a.total) + " for filing late under " + sec("234A", "423") : "", b.total ? money(b.total) + " for too little advance tax under " + sec("234B", "424") : "",
          c.total ? money(c.total) + " for late instalments under " + sec("234C", "425") : ""].filter(Boolean).join(", ").replace(/, ([^,]*)$/, " and $1") + ", for tax year " + year + "." :
          "For tax year " + year + ", on these dates and payments.",
        cmp: [box("Filing late, " + sec("234A", "423"), a.total, [["Months", a.months ? String(a.months) : "None"]]),
          box("Too little advance tax, " + sec("234B", "424"), b.total, [["Months", b.parts.length ? b.parts.map(function (p) { return p.months; }).join(" + ") : "None"]]),
          box("Late instalments, " + sec("234C", "425"), c.total, [["Instalments short", String(c.rows.filter(function (x) { return x.interest; }).length)]])],
        table: c.rows.length ? { head: ["Instalment", "Due by then", "Paid by then", "Short", "Interest"], rows: c.rows.map(function (x) {
          return { cls: x.interest ? "" : "mu", cells: [X.words(x.iso) + " (" + T.pct(x.pct) + ")", Math.round(x.need), x.paid, x.free ? "None (" + T.pct(x.tol) + " rule)" : Math.round(x.short), x.interest] };
        }), foot: ["234C in all", "", "", "", c.total] } : null,
        hint: hint, work: work, notes: notes, n: n,
        share: "Interest on my tax for " + year + ": " + money(total) + ".",
        csv: [["Step", "How", "Amount"]].concat(work.map(function (w) { return [w[0], T.strip(w[1]), w[2]]; }))
      };
    }
  });
})();
