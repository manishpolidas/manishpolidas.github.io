/* NPS calculator: Tier I contributions (yours and your employer's) grown month by month to the age you leave, the
   lump sum and annuity split under PFRDA's exit rules, the pension the annuity buys, how each part is taxed, and the
   tax your contributions save this year (80CCD(1), 80CCD(1B), 80CCD(2)) worked out with TB.tax. */
(function () {
  var T = TB.T, D = T.data() || {};
  var SMALL = D.small || 800000, FREE = D.tax_free || 0.6, B1 = D.b1 || 50000, CAP = D.cap || 750000;
  var big = function (x) { return x >= 1e7 ? T.short(x) : T.money(x); };
  var ageTxt = function (a) { return String(Math.round(a * 10) / 10); };

  TB.tool({
    calc: function (v) {
      var who = v.who === "govt" || v.who === "self" ? v.who : "pvt";
      var emp = who === "self" ? 0 : Math.max(0, v.emp), own = Math.max(0, v.own || 0) + 12 * Math.max(0, v.mon || 0), bal = Math.max(0, v.bal || 0);
      if (!own && !emp && !bal) return { empty: true, emptySub: (v._given.age ? "Now enter " : "Enter ") + (who === "self" ? "what you put into NPS each month." : "what you put into NPS each month, or your employer’s share.") };
      if (!v._given.age || v.age < 18 || v.age > 84) return { empty: true, emptySub: "Enter your age: NPS is for people from 18." };
      var ex = v._given.exit ? v.exit : 60;
      if (ex < 60) return { empty: true, emptySub: "This works out NPS at 60 or later. Outside government you can also leave after 15 years in NPS; before both, most of the money goes into an annuity." };
      if (ex > 85) return { empty: true, emptySub: "NPS lets you stay invested up to 85." };
      if (ex <= v.age) return { empty: true, emptySub: "The age you leave NPS has to be more than your age now." };
      if (v.eq < 0 || v.eq > 100) return { empty: true, emptySub: "The equity share is a percentage from 0 to 100." };
      var e = v.eq / 100, rate = (e * v.req + (1 - e) * v.rdebt) / 100, s = v.step / 100;
      if (rate <= -0.5 || rate > 0.3) return { empty: true, emptySub: "Check the returns: enter yearly returns as percentages, like 10 and 7." };
      if (s < -0.5 || s > 0.5) return { empty: true, emptySub: "Enter a yearly increase from 0% to 50%." };

      var n = Math.max(1, Math.round(ex - v.age));
      var B = bal, ownT = 0, empT = 0, rows = [];
      for (var t = 0; t < n; t++) {
        var co = own * Math.pow(1 + s, t), ce = emp * Math.pow(1 + s, t), b0 = B;
        B = TB.grow.npsYear(B, co + ce, rate);   // a twelfth at each month's end, grown month by month (grow-lib.js)
        ownT += co; empT += ce;
        rows.push([ageTxt(v.age + t), Math.round(co), Math.round(ce), Math.round(B - b0 - co - ce), Math.round(B)]);
      }
      var P = B, gain = P - bal - ownT - empT;

      // Exit: the lump sum you choose, within PFRDA's limit; the rest buys an annuity.
      var maxL = (D.lump_max || {})[who] || (who === "govt" ? 0.6 : 0.8), small = P <= SMALL;
      var want = (parseInt(v.lump, 10) || 0) / 100, share = small ? want : Math.min(want, maxL);
      var L = P * share, A = P - L, ann = v._given.ann ? v.ann / 100 : 0.06, pen = A * ann / 12;
      var freeL = Math.min(L, P * FREE), taxL = L - freeL, inf = v.inf / 100, real = pen / Math.pow(1 + inf, n);

      // round-111 I37: the pension as a range: the same years and split with both returns `band` points lower and higher.
      var band = v._given.band ? Math.min(10, Math.max(0, v.band)) / 100 : 0.02, capR = function (x) { return Math.min(0.3, Math.max(-0.5, x)); };
      var at = function (q) {
        var b = bal;
        for (var k = 0; k < n; k++) b = TB.grow.npsYear(b, (own + emp) * Math.pow(1 + s, k), q);
        var w = b <= SMALL ? want : Math.min(want, maxL);
        return { P: b, pen: b * (1 - w) * ann / 12 };
      };
      var rLo = capR(rate - band), rHi = capR(rate + band), lo = at(rLo), hi = at(rHi), defl = Math.pow(1 + inf, n);
      var ranged = band > 0 && hi.pen >= 1, span = function (a, b) { return a >= 1 ? T.money(a) + " to " + T.money(b) : "Up to " + T.money(b); };

      // Tax this year.
      var rg = v.regime === "old" ? "old" : "new", tax = null;
      if (v.salary > 0) {
        var inc = who === "self" ? { other: v.salary } : { salary: v.salary };
        var basic = who === "self" ? 0 : (v.basic > 0 ? v.basic : v.salary / 2);
        var r2 = rg === "new" ? (D.ccd2 || {}).new || 0.14 : who === "govt" ? (D.ccd2 || {}).old_govt || 0.14 : (D.ccd2 || {}).old_pvt || 0.1;
        var ccd2 = Math.min(emp, r2 * basic), c80 = Math.min(Math.max(0, v.c80), TB.tax.L.c80), b1 = 0, ccd1 = 0, base, with2;
        var calc = function (ded) { return TB.tax.compute(Object.assign({ regime: rg, ded: ded }, inc)).total; };
        if (rg === "new") { base = calc(0); with2 = calc(ccd2); }
        else {
          b1 = Math.min(own, B1);
          var c1 = D.ccd1 || {}, lim1 = who === "self" ? (c1.self || 0.2) * v.salary : (c1[who] || 0.1) * basic;
          ccd1 = Math.max(0, Math.min(own - b1, lim1, TB.tax.L.c80 - c80));
          base = calc(c80); with2 = calc(c80 + ccd1 + b1 + ccd2);
        }
        tax = { basic: basic, r2: r2, ccd2: ccd2, ccd1: ccd1, b1: b1, saved: base - with2, over: Math.max(0, emp - ccd2), guess: who !== "self" && !(v.basic > 0) };
      }
      var empAll = emp + Math.max(0, v.epfemp || 0), capEx = Math.max(0, empAll - CAP);

      var hint = "";
      if (capEx) hint = "<b>Over the ₹7.5 lakh limit.</b> Your employer’s NPS, PF and superannuation come to " + T.money(empAll) + " this year, so " + T.money(capEx) + " is taxed as a perk, with the returns on it.";
      else if (want > maxL && !small) hint = "<b>" + (who === "govt" ? "Government subscribers can take up to 60%" : "80% is the most") + " as a lump sum,</b> so we used " + T.pct(maxL) + ".";
      else if (small) hint = "<b>Small corpus.</b> At " + T.money(P) + ", ₹8 lakh or less, you can take all of it as a lump sum" + (want < 1 ? " if you like" : "") + ". Only 60% of it is tax-free.";
      else if (taxL > 0) hint = "<b>The part above 60% is taxed.</b> Taking " + T.pct(share) + " as a lump sum makes " + T.money(taxL) + " of it taxable at your slab rate, as we read the law.";
      else if (tax && tax.over) hint = "<b>Employer contribution above the limit.</b> Only " + T.money(tax.ccd2) + " (" + T.pct(tax.r2) + " of basic and DA) comes off your income; the other " + T.money(tax.over) + " is taxed as salary.";
      else if (tax && rg === "old" && own < B1) hint = "<b>Room for more.</b> Another " + T.money(B1 - own) + " of your own would use the full ₹50,000 under 80CCD(1B).";

      var work = [
        ["Average return", T.pct(e, 1) + " in equity at " + v.req + "% and " + T.pct(1 - e, 1) + " in bonds at " + v.rdebt + "%", T.pct(rate, 2) + " a year"],
        ["Contributions", "A twelfth at the end of each month" + (s ? ", rising " + T.pct(s, 1) + " a year" : "") + "; each grows month by month from then", ""],
        ["You put in", "Over " + n + " years", Math.round(ownT)],
        emp ? ["Your employer puts in", "", Math.round(empT)] : null,
        bal ? ["Balance now", "Grows " + n + " years", bal] : null,
        ["Growth", "", Math.round(gain)],
        ["NPS at " + ageTxt(ex), "", Math.round(P)],
        ["Lump sum, " + T.pct(share), "Up to 60% of the corpus is tax-free" + (taxL > 0 ? "; " + T.money(taxL) + " is taxed" : ""), Math.round(L)],
        ["Annuity", "The rest buys a pension for life", Math.round(A)],
        ["Pension a month", T.money(A) + " × " + T.pct(ann, 2) + " ÷ 12, taxed as income", Math.round(pen)],
        ["In today’s money", "After " + T.pct(inf, 1) + " inflation for " + n + " years", Math.round(real)]
      ].filter(Boolean);
      var trows = [];
      if (tax) {
        if (who !== "self") work.push(["80CCD(2): your employer’s share", "Up to " + T.pct(tax.r2) + " of basic and DA of " + T.money(tax.basic) + (tax.guess ? " (half your salary, as you left it blank)" : ""), Math.round(tax.ccd2)]);
        if (rg === "old") {
          work.push(["80CCD(1B): your first ₹50,000", "On top of 80C", Math.round(tax.b1)]);
          work.push(["80CCD(1): the rest of yours", "Up to " + (who === "self" ? "20% of your income" : "10% of basic and DA") + ", inside the ₹1.5 lakh 80C limit", Math.round(tax.ccd1)]);
        }
        work.push(["Tax saved this year", "Your tax with and without these, " + (rg === "old" ? "old" : "new") + " regime", tax.saved]);
        trows = [who !== "self" ? ["80CCD(2), your employer’s", Math.round(tax.ccd2)] : null, rg === "old" ? ["80CCD(1B)", tax.b1] : null,
          rg === "old" ? ["80CCD(1), inside 80C", Math.round(tax.ccd1)] : null, ["Tax saved this year, " + rg + " regime", tax.saved]];
      }

      // The last step is the headline figure, so the working ends where the result starts.
      work.push(["Your NPS at " + ageTxt(ex), "Lump sum plus annuity: the corpus above", Math.round(P)]);

      if (ranged) work.push(["Pension a month, as a range", "The same sums at " + T.pct(rLo, 2) + " and at " + T.pct(rHi, 2) + " a year", span(lo.pen, hi.pen)]);

      return {
        verdict: ranged ? "Your pension could be <em>" + span(lo.pen, hi.pen).replace("Up", "up") + "</em> a month" :
          "Your NPS at " + ageTxt(ex) + ": <em>" + big(Math.round(P)) + "</em>",
        sub: (ranged ? "That is if the money grows " + T.pct(rLo, 1) + " to " + T.pct(rHi, 1) + " a year, not a promise; in today’s money, " + span(lo.pen / defl, hi.pen / defl).replace("Up", "up") + ". At " +
          T.pct(rate, 1) + ", your NPS at " + ageTxt(ex) + " is " + big(Math.round(P)) + ". " : "") + (L ? "Take " + big(Math.round(L)) + " as a lump sum" + (taxL > 0 ? " (" + big(Math.round(freeL)) + " of it tax-free)" : ", tax-free") + "; " : "") +
          (A > 0 ? (L ? "the other " : "all ") + big(Math.round(A)) + " buys a pension of about " + T.money(pen) + " a month." : "no annuity."),
        cmp: [
          { label: "Pension a month" + (ranged ? ", at " + T.pct(rate, 1) : ""), value: Math.round(pen), rows: [["Annuity bought", Math.round(A)], ["Annuity rate", T.pct(ann, 2)], ["In today’s money", Math.round(real)]] },
          { label: "Lump sum, " + T.pct(share), value: Math.round(L), rows: [["Tax-free", Math.round(freeL)], ["Taxed at your slab rate", Math.round(taxL)]] }
        ],
        rows: [ranged ? ["NPS at " + ageTxt(ex), Math.round(P)] : null, ["You put in", Math.round(ownT)], emp ? ["Your employer puts in", Math.round(empT)] : null, bal ? ["Balance now", bal] : null, ["Growth", Math.round(gain)]].concat(trows,
          [capEx ? ["Employer’s money above ₹7.5 lakh, taxed", capEx] : null]),
        table: { head: ["Age", "You put in", "Employer", "Growth", "Balance"], rows: rows },
        hint: hint,
        work: work,
        notes: ["Returns aren’t guaranteed: NPS funds rise and fall with the markets. Try a lower return to see a careful case.",
          "Annuity rates change; compare quotes from the insurers PFRDA lists when you retire.",
          (who === "govt" ? "Government subscribers: up to 60% as a lump sum, at least 40% buys an annuity" : "Non-government subscribers: up to 80% as a lump sum since " + (D.exit_from || "December 2025") + ", at least 20% buys an annuity") +
            ", unless the corpus is ₹8 lakh or less. From ₹8 lakh to ₹12 lakh you can instead take ₹6 lakh and draw the rest in instalments over at least six years, or buy an annuity."],
        n: { corpus: Math.round(P), own: Math.round(ownT), emp: Math.round(empT), gain: Math.round(gain), lump: Math.round(L), free: Math.round(freeL),
          taxable: Math.round(taxL), annuity: Math.round(A), pension: Math.round(pen), real: Math.round(real), share: share, rate: Math.round(rate * 1e6) / 1e6,
          saved: tax ? tax.saved : -1, ccd2: tax ? Math.round(tax.ccd2) : -1, ccd1: tax ? Math.round(tax.ccd1) : -1, b1: tax ? tax.b1 : -1, capEx: capEx, years: n,
          penLo: Math.round(lo.pen), penHi: Math.round(hi.pen), corpusLo: Math.round(lo.P), corpusHi: Math.round(hi.P) },
        share: "My NPS at " + ageTxt(ex) + ": about " + big(Math.round(P)) + ", with a pension of about " + T.money(pen) + " a month.",
        csv: [["Age", "You put in", "Employer", "Growth", "Balance"]].concat(rows)
      };
    }
  });
})();
