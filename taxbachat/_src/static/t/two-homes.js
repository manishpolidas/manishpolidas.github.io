/* Two employer homes after a transfer: Income-tax Rules, 2026, rule 15(2)(a) Table I, 15(2)(c) (lower value for up to
   90 days, then both), 15(2)(e) (furniture) and Table I serial 3 (hotel, 15 days or less on a transfer). Worked day by
   day (each home has one value a day), shown by month. Extra tax from TB.tax.compute. Figures from tools/two_homes.py
   through TB.T.data(). */
(function () {
  var T = TB.T, M = T.money, D = T.data(), R = D.rule, esc = TB.esc, DAY = 864e5;
  var MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  var amt = function (x) { return Math.max(0, Math.round(TB.tax.parse(x, {}) || 0)); };
  var day = function (s) {
    var m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(s || "");
    return m ? Date.UTC(+m[1], +m[2] - 1, +m[3]) / DAY : null;
  };
  var words = function (d) { var t = new Date(d * DAY); return t.getUTCDate() + " " + MON[t.getUTCMonth()] + " " + t.getUTCFullYear(); };
  var Y0 = Date.UTC(D.y0, 3, 1) / DAY, Y1 = Date.UTC(D.y0 + 1, 2, 31) / DAY, N = Y1 - Y0 + 1;
  var none = function (m) { return { empty: true, emptySub: m, n: { total: 0, both: 0, saved: 0, extra: 0 } }; };
  var days = function (n) { return n + (n === 1 ? " day" : " days"); };

  // One house's value for a day: {v, how}, or a string saying what is missing.
  function house(v, p, name, govt, sal) {
    var raw, how, rent = amt(v[p + "rent"]) * 12, furn = Math.round(R.furn * amt(v[p + "furn"]));
    if (govt) {
      raw = amt(v[p + "lic"]) * 12;
      if (!raw) return "Enter the monthly licence fee for the " + name + ".";
      how = "Licence fee " + M(raw) + " a year";
    } else if (v[p + "kind"] === "lease") {
      var l = amt(v[p + "lease"]) * 12, ten = Math.round(R.lease * sal);
      if (!l) return "Enter the monthly rent your employer pays for the " + name + ".";
      raw = Math.min(l, ten);
      how = (l <= ten ? "Lease rent " : T.pct(R.lease) + " of salary ") + M(raw) + " a year, the lower of the two";
    } else {
      var pc = R.own[v[p + "pop"]] || R.own["40"];
      raw = Math.round(pc * sal);
      how = T.pct(pc) + " of salary, " + M(raw) + " a year";
    }
    var net = Math.max(0, raw - rent);
    if (rent) how += ", less " + M(Math.min(rent, raw)) + " rent you pay";
    if (furn) how += ", plus " + M(furn) + " for furniture";
    return { v: (net + furn) / N, year: net + furn, how: how };
  }

  function calc(v) {
    var sal = amt(v.salary), govt = v.emp === "govt", tr = v.why !== "other";
    if (!sal) return none("Enter your salary a year, as rule 15 counts it.");
    var of = day(v.ofrom), ot = day(v.oto), wf = day(v.wfrom), wt = day(v.wto), hf = day(v.hfrom), ht = day(v.hto);
    if (wf === null && hf === null) return none("Enter the day you got the new home, or your hotel dates.");
    if (hf !== null && ht === null) return none("Enter your last day in the hotel.");
    if (hf === null && ht !== null) return none("Enter your first day in the hotel.");
    if ((hf !== null && ht < hf) || (wf !== null && wt !== null && wt < wf) || (of !== null && ot !== null && ot < of))
      return none("Enter a last day that is on or after the first day.");
    var o = house(v, "o", "old home", govt, sal), w = wf === null ? null : house(v, "w", "new home", govt, sal);
    if (typeof o === "string") return none(o);
    if (typeof w === "string") return none(w);

    var h = null, hd = 0, free = false;
    if (hf !== null) {
      hd = ht - hf + 1;
      free = tr && hd + amt(v.hmore) <= R.hotelDays;
      var cost = amt(v.hcost), cap = R.hotel * sal / N * hd, use = cost ? Math.min(cost, cap) : cap;
      var pay = Math.min(use, amt(v.hrent));
      h = { v: (use - pay) / hd, how: (cost && cost <= cap ? "Hotel charges " : T.pct(R.hotel) + " of salary for " + days(hd) + ", ") + M(Math.round(use)) + (pay ? ", less " + M(Math.round(pay)) + " you pay" : "") };
    }
    var oOn = function (d) { return (of === null || d >= of) && (ot === null || d <= ot); };
    var wOn = function (d) { return w && d >= wf && (wt === null || d <= wt); };
    var hOn = function (d) { return h && d >= hf && d <= ht && !wOn(d); };
    // First day on which the old home is held with a home at the new place. hot: count an exempt hotel stay too.
    var first = function (hot) {
      var c = [];
      if (w) c.push([wf, wt === null ? Y1 : wt]);
      if (h && (hot || !free)) c.push([hf, ht]);
      c = c.map(function (x) { var a = of === null ? x[0] : Math.max(x[0], of), b = ot === null ? x[1] : Math.min(x[1], ot); return a <= b ? a : null; })
        .filter(function (x) { return x !== null; });
      return c.length ? Math.min.apply(null, c) : null;
    };
    // s: the first of the 90 days, or null when both count throughout.
    function run(s) {
      var out = { m: [], total: 0, old: 0, nw: 0, one: 0, two: 0 }, cum = [0, 0, 0], last = [0, 0, 0], cur = null;
      for (var d = Y0; d <= Y1; d++) {
        var t = new Date(d * DAY), k = MON[t.getUTCMonth()] + " " + t.getUTCFullYear();
        if (!cur || cur.k !== k) out.m.push(cur = { k: k, d: [0, 0, 0], one: 0, two: 0 });
        var a = oOn(d), wo = wOn(d), ho = hOn(d) && !free, b = wo ? w.v : ho ? h.v : 0, x = a ? o.v : 0, y = b;
        if (a && (wo || ho)) {
          if (s !== null && d < s + R.days) { if (o.v <= b) y = 0; else x = 0; cur.one++; out.one++; }
          else { cur.two++; out.two++; }
        }
        cum[0] += x; cum[1] += y; cum[2] += x + y;
        cur.d = cum.slice();
      }
      out.m.forEach(function (q) {   // rounded so that the months add up to the total
        var c0 = Math.round(q.d[0]), c2 = Math.round(q.d[2]);
        q.all = c2 - last[2]; q.old = c0 - last[0]; q.nw = q.all - q.old; last = [c0, 0, c2];
      });
      out.old = Math.round(cum[0]); out.total = Math.round(cum[2]); out.nw = out.total - out.old;
      return out;
    }
    var s = tr ? first(false) : null, r = run(s), both = run(null).total, end = s === null ? null : s + R.days - 1;
    var n = { total: r.total, both: both, saved: both - r.total, old: r.old, nw: r.nw, one: r.one, two: r.two, hotelFree: free, extra: 0, alt: r.total };

    var work = [["Old home", o.how, o.year]], notes = [], steps = [];
    if (w) work.push(["New home", w.how, w.year]);
    if (h) work.push(free ? ["Hotel", days(hd + amt(v.hmore)) + " on a transfer: not valued (Table I, serial 3)", 0] : ["Hotel", h.how, Math.round(h.v * hd)]);
    work.push(["Old home, days counted this year", "", r.old], ["New place, days counted this year", "", r.nw], ["Taxable value", "", r.total]);
    if (n.saved) work.push(["If both counted from the first day", "The 90-day rule takes " + M(n.saved) + " off", both]);

    var rg = v.regime === "old" ? "old" : "new", gross = amt(v.gross) || sal, comp = { regime: rg, year: TB.year() };
    var t0 = TB.tax.compute(Object.assign({ salary: gross }, comp)).total, t1 = TB.tax.compute(Object.assign({ salary: gross + r.total }, comp)).total;
    n.extra = Math.max(0, t1 - t0);
    work.push(["Your tax without the homes", rg === "old" ? "Old regime" : "New regime", t0], ["Your tax with them", "", t1], ["Extra tax", "The difference", n.extra]);

    if (free) {
      var alt = run(first(true)).total;
      n.alt = alt;
      if (alt !== r.total) notes.push("The rule does not say whether a tax-free hotel stay uses up some of the 90 days. This page starts them after it, on the first day of the new home. Counted from the first hotel day, the value is " + M(alt) + ".");
    } else if (h && tr) notes.push("The hotel stay is over " + R.hotelDays + " days in all, so this page values every day of it, not only the days past " + R.hotelDays + ".");
    if (!tr) notes.push("The 90-day rule and the 15-day hotel exception are for a transfer from one place to another. Without one, both homes count from the first day.");
    if (!govt) notes.push("A house you have had for more than one tax year has a cap linked to the Cost Inflation Index (rule 15(2)(d)). It is not applied here and can lower the value.");
    if (s !== null && s < Y0) notes.push("The " + R.days + " days began in the last tax year, so only the days left are used here.");
    notes.push("Information, not advice. Your employer's payroll values the homes and shows the perk on Form 123.");

    var sub;
    if (end !== null) {
      sub = r.two ? "Only the lower-value home counts up to " + words(end) + ", day " + R.days + ". After that both do, for " + days(r.two) + " this year."
        : "The two homes never overlap for more than " + R.days + " days this year, so both are never taxed together.";
      if (r.two) steps.push("Handing back one home by " + words(end) + " would avoid both being counted together.");
    } else sub = r.two ? "Both homes count for the " + days(r.two) + " you hold them together." : "You never hold two valued homes on the same day, so each counts for its own days.";
    sub += " Extra tax: about " + M(n.extra) + ".";
    steps.push("Keep the transfer order, and the letters giving you and taking back each home, with dates.");
    steps.push("Ask payroll which " + R.days + " days it used, and match its figure with the months above.");

    var rows = r.m.map(function (q) {
      return [q.k, q.old, q.nw, q.all, q.one && q.two ? "Lower for " + days(q.one) + ", both for " + q.two : q.one ? "Lower one for " + days(q.one) : q.two ? "Both for " + days(q.two) : "One home at a time"];
    });
    var last = null;
    if (end !== null) { last = new Date(end * DAY); last = MON[last.getUTCMonth()] + " " + last.getUTCFullYear(); }
    return {
      n: n,
      verdict: "Taxable value of your homes: <em>" + M(r.total) + "</em>",
      sub: sub,
      rows: [["Taxable value this year", r.total], end !== null ? ["Day " + R.days, words(end)] : null, ["Taken off by the 90-day rule", n.saved], ["Extra tax", n.extra]],
      table: { head: ["Month", "Old home", "New place", "Taxable", "What counts"],
        rows: rows.map(function (q) { return { cls: q[0] === last ? "hi" : "", cells: q }; }), foot: ["Total", r.old, r.nw, r.total, ""] },
      work: work, notes: notes,
      next: '<div class="nx"><p><b>Next steps</b></p><ul class="th-l">' + steps.map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("") + "</ul></div>",
      share: "Taxable value of two employer homes after a transfer: " + T.strip(M(r.total)) + ".",
      csv: [["Month", "Old home", "New place", "Taxable", "What counts"]].concat(rows, [["Total", r.old, r.nw, r.total, ""]])
    };
  }

  TB.calc["transfer-double-accommodation-perk-calculator"] = calc;
  var f = document.getElementById("tf");
  if (f && f.getAttribute("data-tool") === "transfer-double-accommodation-perk-calculator")
    TB.tool({ calc: calc, render: function (r, v) { TB.allow.toggle(v); } });
})();
