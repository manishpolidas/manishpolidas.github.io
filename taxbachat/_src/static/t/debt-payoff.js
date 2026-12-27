/* Debt payoff planner: several loans, their EMIs and some spare money each month. Compares paying off the highest rate
   first ("avalanche"), the smallest balance first ("snowball") and paying only the EMIs. The EMI of a loan that has
   ended moves to the next loan. Interest is monthly on the balance, as in loan-lib.js. The visitor picks each loan from a
   list, so no typed text reaches the result. Pure: no storage, no requests. */
(function () {
  var T = TB.T, L = TB.loan, M = T.money, R = Math.round, CAP = 1200;
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var KIND = { cc: "Credit card", pl: "Personal loan", app: "Loan app", gold: "Gold loan", two: "Two-wheeler loan", car: "Car loan",
    edu: "Education loan", home: "Home loan", shop: "Shop or phone EMI", fam: "Family or friend", oth: "Other loan" };

  // Pays the loans month by month. order: loans in the order extra money goes to them, or null for EMIs only.
  // Returns {months, interest, done: {loan id: month it ends}, stuck}. Month 0 is today, when a lump sum goes in.
  function run(loans, order, extra, lump) {
    var bal = {}, out = { months: 0, interest: 0, done: {}, stuck: false };
    loans.forEach(function (l) { bal[l.id] = l.bal; });
    var push = function (money, m) {
      (order || []).forEach(function (l) {
        var x = Math.min(money, bal[l.id]);
        bal[l.id] -= x; money -= x;
      });
      loans.forEach(function (l) {
        if (bal[l.id] < 0.005) { bal[l.id] = 0; if (out.done[l.id] == null) out.done[l.id] = m; }
      });
    };
    var open = function () { return loans.some(function (l) { return bal[l.id] > 0; }); };
    push(lump, 0);
    while (open() && out.months < CAP) {
      var pool = order ? extra : 0;
      out.months++;
      loans.forEach(function (l) {
        var int = (bal[l.id] * l.pct) / 1200, pay = Math.min(l.emi, bal[l.id] + int);
        out.interest += int;
        bal[l.id] += int - pay;
        if (order) pool += l.emi - pay;
      });
      push(pool, out.months);
    }
    out.stuck = open();
    return out;
  }

  TB.tool({
    calc: function (v) {
      var loans = [], seen = {}, bad = "";
      T.list(v, "loans").forEach(function (o, k) {
        var g = function (f) { return v._given[f + "_" + o._i]; }, who = "loan " + (k + 1);
        if (!g("bal") && !g("rate") && !g("emi")) return;
        if (!(o.bal > 0)) bad = bad || "Enter how much is still left to pay on " + who + ".";
        else if (!g("rate") || !(o.rate >= 0)) bad = bad || "Enter the yearly interest rate on " + who + " (0 if there is none).";
        else if (o.rate > 100) bad = bad || "Enter the yearly rate on " + who + " as 100 or less. If yours is a monthly rate, multiply it by 12.";
        else if (!g("emi") || !(o.emi >= 0)) bad = bad || "Enter what you pay each month on " + who + " (0 if nothing is fixed).";
        else {
          seen[o.kind] = (seen[o.kind] || 0) + 1;
          loans.push({ id: o._i, kind: o.kind, no: seen[o.kind], bal: o.bal, pct: o.rate, emi: o.emi });
        }
      });
      if (bad) return { empty: true, emptySub: bad };
      if (!loans.length) return { empty: true, emptySub: "Enter each loan: what is left to pay, the yearly rate and what you pay each month." };
      loans.forEach(function (l) { l.name = (KIND[l.kind] || KIND.oth) + (seen[l.kind] > 1 ? " " + l.no : ""); });

      var extra = Math.max(0, v.spare || 0), lump = Math.max(0, v.lump || 0), one = loans.length === 1;
      var byRate = loans.slice().sort(function (a, b) { return b.pct - a.pct || a.bal - b.bal; });
      var bySize = loans.slice().sort(function (a, b) { return a.bal - b.bal || b.pct - a.pct; });
      var av = run(loans, byRate, extra, lump), sn = run(loans, bySize, extra, lump), base = run(loans, null, 0, 0);
      var owe = 0, emis = 0, int1 = 0;
      loans.forEach(function (l) { owe += l.bal; emis += l.emi; int1 += (l.bal * l.pct) / 1200; });
      var start = TB.todayIST().slice(0, 7) + "-01";
      // Month 1 is next month.
      var when = function (m) { return m ? L.monthOf(start, m + 1) : "Today"; };
      var span = function (x) { return x.stuck ? "Not within 100 years" : x.months ? L.span(x.months) : "Today"; };
      var cost = function (x) { return x.stuck ? "Keeps growing" : R(x.interest); };
      var n = { owe: R(owe), emis: R(emis), first: byRate[0].id, firstSmall: bySize[0].id, monthsRate: av.stuck ? null : av.months,
        monthsSmall: sn.stuck ? null : sn.months, monthsEmi: base.stuck ? null : base.months, intRate: av.stuck ? null : R(av.interest),
        intSmall: sn.stuck ? null : R(sn.interest), intEmi: base.stuck ? null : R(base.interest),
        saved: av.stuck || base.stuck ? null : R(base.interest - av.interest) };

      if (av.stuck) {
        return { verdict: "These payments <em>will not clear</em> your loans",
          sub: "You pay " + M(emis + extra) + " a month, and the interest alone is about " + M(int1) + " a month. To get out of debt you have to pay clearly more than the interest.",
          rows: [["Total you owe", owe], ["Interest this month", int1], ["You pay each month", emis + extra]],
          hint: "Ask each lender about a lower rate or a longer plan before you miss a payment.", n: n };
      }

      var top = byRate.filter(function (l) { return av.done[l.id] !== 0; })[0];
      var saved = base.stuck ? null : base.interest - av.interest, gap = sn.stuck ? null : sn.interest - av.interest;
      var firstEnd = function (x) { return Math.min.apply(null, loans.map(function (l) { return x.done[l.id] == null ? Infinity : x.done[l.id]; })); };
      var sooner = sn.stuck ? 0 : firstEnd(av) - firstEnd(sn);
      var flatAll = byRate[0].pct === byRate[byRate.length - 1].pct;
      var same = byRate.every(function (l, k) { return l.id === bySize[k].id; });

      var r = { n: n };
      if (!top) {
        r.verdict = "You can clear everything <em>today</em>";
        r.sub = "The " + M(lump) + " you have now covers all " + M(owe) + " you owe. Keep some money aside for emergencies first.";
      } else {
        r.verdict = one ? "Debt-free in <em>" + L.span(av.months) + "</em>" : "Close the <em>" + top.name.charAt(0).toLowerCase() + top.name.slice(1) + "</em> first";
        r.sub = (one ? "Your last payment would be in " + when(av.months) + ". " :
          (flatAll ? "All your loans have the same rate, so start with the smallest. " : "It has the highest rate" + (lump ? " of the loans left" : "") + ", " + top.pct + "% a year. ") + "Keep paying every other EMI, and put all spare money here. You would be debt-free in " +
          L.span(av.months) + ", by " + when(av.months) + ". ") +
          (saved == null ? "With only your EMIs, the debt would never clear." : saved >= 1 ? "You save about " + M(saved) + " of interest against paying only the EMIs." : "");
      }
      var row = function (x) { return [["Time to clear all", span(x)], ["Debt-free by", x.stuck ? "Never" : when(x.months)]]; };
      r.cmp = one ? [{ label: "With your spare money", value: cost(av), win: true, rows: row(av) }, { label: "EMI only", value: cost(base), rows: row(base) }] :
        [{ label: "Highest rate first: interest", value: cost(av), win: true, rows: row(av) },
          { label: "Smallest loan first: interest", value: cost(sn), rows: row(sn) },
          { label: "EMIs only: interest", value: cost(base), rows: row(base) }];
      r.rows = [["Total you owe now", owe], ["EMIs each month", emis], ["Spare money each month", extra], lump ? ["Extra money today", lump] : null,
        saved == null ? null : ["Interest saved", saved], saved == null ? null : ["Time saved", base.months > av.months ? L.span(base.months - av.months) : "None"]];
      r.table = { head: ["Pay off in this order", "Rate a year", "Left to pay", "Ends", "Ends if smallest first"],
        rows: byRate.map(function (l) {
          return [l.name, l.pct + "%", l.bal, when(av.done[l.id]), sn.done[l.id] == null ? "Never" : when(sn.done[l.id])];
        }) };
      if (!one) {
        r.hint = same ? "Both ways give the same order here: it costs the least and also clears the small loans first." :
          gap == null ? "Smallest first does not work here: the costly loan grows faster than you can pay it." :
          gap < 1 ? "Both ways cost the same here. Pick the one you find easier to stick to." :
          "Smallest loan first costs " + M(gap) + " more interest" + (sooner > 0 ? ", but you finish your first loan " + L.span(sooner) + " sooner. Some people find that easier to stick to." : ".");
      }
      r.work = [["Interest each month", "What is left × yearly rate ÷ 12, for each loan", int1],
        ["What you pay each month", M(emis) + " of EMIs + " + M(extra) + " spare", emis + extra],
        ["Where spare money goes", "All of it to the first loan in the list. When a loan ends, its EMI moves to the next one", "Until all are clear"],
        ["Interest, highest rate first", "Added up over " + (av.months || 0) + " months", av.interest],
        ["Interest, EMIs only", base.stuck ? "At least one EMI does not cover its interest" : "Added up over " + base.months + " months; an EMI stops when its loan ends", cost(base)]];
      if (saved != null) r.work.push(["Interest saved", M(base.interest) + " − " + M(av.interest), saved]);
      r.notes = ["Before you close a loan early, ask the lender for the closing amount and any charge for paying early. The charge is not counted here.",
        "The first payment is taken as next month, rates stay the same, and you borrow nothing new."];
      if (loans.some(function (l) { return l.kind === "home" || l.kind === "edu"; }))
        r.notes.push("A home or education loan may lower your tax, which makes it cost less than its rate. Check with the " + link("home-loan-tax-calculator", "home loan tax calculator") +
          " or the " + link("education-loan-80e-calculator", "education loan calculator") + ".");
      r.csv = [["Loan", "Rate % a year", "Left to pay", "EMI", "Ends: highest rate first", "Ends: smallest first"]].concat(byRate.map(function (l) {
        return [l.name, l.pct, R(l.bal), R(l.emi), when(av.done[l.id]), sn.done[l.id] == null ? "Never" : when(sn.done[l.id])];
      }));
      return r;
    }
  });
})();
