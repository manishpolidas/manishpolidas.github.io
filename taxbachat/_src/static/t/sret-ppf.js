/* PPF calculator: a Public Provident Fund account tax year by tax year. Each month earns a twelfth of the yearly rate
   on the lowest balance between the 5th and the month end, and the year's interest is added on 31 March. Shows the
   loans (years 3 to 6) and withdrawals (from year 7) open each year, extensions, and what paying by 5 April is worth. */
(function () {
  var T = TB.T, D = T.data() || {};
  var NOW = D.now || 2026, RATE = D.rate || 7.1, MAX = D.max || 150000, MIN = D.min || 500;
  var fy = function (y) { return y + "-" + ("0" + ((y + 1) % 100)).slice(-2); };
  var MONTHS = ["", "April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];

  // One tax year. b: balance on 1 April; dep: the year's deposit; m0: the first month the account is open (1 is April).
  function year(b, dep, when, m0, r) {
    var low = b, sum = 0, paid = 0;
    for (var m = 1; m <= 12; m++) {
      if (m >= m0 && when === "apr" && m === m0) { low += dep; paid += dep; }
      if (m >= m0 && when === "mon") { low += dep / (13 - m0); paid += dep / (13 - m0); } // the same yearly amount, spread over the months the account is open
      sum += low * r / 12;
    }
    if (when === "mar") paid = dep; // in after 5 March: no interest until the next year
    var i = Math.round(sum);
    return { paid: paid, int: i, end: b + paid + i };
  }

  // The whole account from the first year we project to the end of the term.
  function project(o) {
    var start = Math.max(o.open, NOW), mat = o.open + 15, last = mat + o.keep;
    var b = o.open < NOW ? o.bal : 0, ends = {}, rows = [], dTot = 0, iTot = 0, block = null;
    if (o.open < NOW) ends[NOW - 1] = b;
    for (var y = start; y <= last; y++) {
      var ext = y > mat;
      if (ext && (y - mat - 1) % 5 === 0) block = b; // the balance when each five-year extension starts
      var x = year(b, ext && o.ext === "none" ? 0 : o.dep, o.when, y === o.open ? o.omon : 1, o.r);
      rows.push({ y: y, k: y - o.open + 1, paid: x.paid, int: x.int, end: x.end, ext: ext, block: block });
      dTot += x.paid; iTot += x.int; b = x.end; ends[y] = b;
    }
    return { rows: rows, ends: ends, dep: dTot, int: iTot, end: b, mat: mat, last: last };
  }

  // What can come out in a year: loans in years 3 to 6, withdrawals from year 7, the extension rules after that.
  function access(row, p, o) {
    var y = row.y, k = row.k, at = function (z) { return p.ends[z] != null ? p.ends[z] : null; };
    if (row.ext) return o.ext === "none" ? "Any amount, once a year" : "Up to 60% of " + T.money(row.block) + " over the five years";
    if (k >= 3 && k <= 6) {
      var base = at(y - 2);
      return base != null ? "Loan up to " + T.money(Math.floor(base * 0.25)) : "Loan up to 25% of your balance on 31 March " + (y - 1);
    }
    if (k >= 7) {
      var a = at(y - 4), b = at(y - 1);
      if (a != null && b != null) return "Withdraw up to " + T.money(Math.floor(Math.min(a, b) / 2));
      return "Withdraw up to half the lower of your balances on 31 March " + (y - 3) + " and 31 March " + y;
    }
    return "";
  }

  TB.tool({
    calc: function (v) {
      var open = parseInt(v.open, 10) || NOW, has = open < NOW;
      var r = v._given.rate ? v.rate : RATE;
      if (!v.dep && !(has && v.bal)) return { empty: true, emptySub: "Enter what you will deposit each year, from ₹500 to ₹1,50,000." };
      if (r <= 0 || r > 20) return { empty: true, emptySub: "Check the interest rate: PPF pays " + RATE + "% a year now." };
      if (has && !v.bal) return { empty: true, emptySub: "Enter your balance on 1 April 2026, from your passbook, to see what an account opened in " + fy(open) + " grows to." };
      var dep = Math.min(Math.max(0, v.dep), MAX);
      // The month select holds calendar months (4 is April); the tax year counts April as month 1 and March as 12.
      var cal = parseInt(v.omon, 10) || 4, omon = has ? 1 : (cal >= 4 ? cal - 3 : cal + 9);
      var o = { dep: dep, when: v.when || "apr", r: r / 100, open: open, omon: omon, bal: has ? v.bal : 0,
        keep: parseInt(v.keep, 10) || 0, ext: v.ext === "none" ? "none" : "dep" };
      var p = project(o);
      var end = p.end, matBal = p.ends[p.mat], first = p.rows[0];
      var alt = {};
      ["apr", "mon", "mar"].forEach(function (w) { alt[w] = project(Object.assign({}, o, { when: w })).end; });
      var best = Math.max(alt.apr, alt.mon, alt.mar);

      var rows = p.rows.map(function (x) {
        var note = access(x, p, o);
        if (x.y === p.mat) note = "Matures 1 April " + (x.y + 1) + (note ? ". " + note : "");
        return { cls: x.y === p.mat ? "hi" : "", cells: [fy(x.y) + (x.ext ? ", extended" : ""), x.paid, x.int, x.end, note] };
      });

      // Tax: 80C in the old regime, and the rate a taxed deposit would need to match this one.
      var rg = v.regime === "old" ? "old" : "new", saved = null, eq = null, L = TB.tax.L;
      var dep1 = first.paid, c80 = Math.min(Math.max(0, v.c80), L.c80);
      if (v.salary > 0) {
        var dedWith = Math.min(L.c80, c80 + dep1);
        saved = rg === "old" ? TB.tax.compute({ regime: "old", salary: v.salary, ded: c80 }).total - TB.tax.compute({ regime: "old", salary: v.salary, ded: dedWith }).total : 0;
        var mr = TB.tax.marginal({ regime: rg, salary: v.salary, ded: rg === "old" ? dedWith : 0 }, 10000);
        if (mr > 0 && mr < 0.5) eq = (r / 100) / (1 - mr);
      }

      var yrs = p.rows.length, endDate = "1 April " + (p.last + 1);
      var hint = "";
      if (v.dep > MAX) hint = "<b>Only ₹1,50,000 a year counts.</b> Anything above it, across your own and your children’s accounts, earns no interest and gets no deduction, so we used ₹1,50,000.";
      else if (v.dep > 0 && v.dep < MIN) hint = "<b>₹500 is the least you can deposit in a year.</b> Below it the account is discontinued and you pay a ₹50 fee for each year missed to revive it.";
      else if (dep && o.when !== "apr") hint = "<b>Pay by 5 April.</b> Paying each year’s " + T.money(dep) + " by 5 April instead would give you " + T.money(alt.apr - end) + " more by " + endDate + ".";
      else if (dep) hint = "<b>Good timing.</b> Paying by 5 April gets you the most: " + T.money(alt.apr - alt.mar) + " more by " + endDate + " than paying in late March.";
      if (!has && v.bal) hint += (hint ? " " : "") + "We left out the balance: an account opened in " + fy(open) + " starts from nothing.";

      var firstHow = has ? "Your " + T.money(o.bal) + " balance earns 12 months" + (dep ? ", and this year’s deposit " + (o.when === "apr" ? "12 months too" : o.when === "mon" ? "a twelfth at a time from each 5th" : "nothing until next year") : "") :
        o.when === "apr" ? T.money(dep) + " paid in by the 5th of " + MONTHS[o.omon] + " earns " + (13 - o.omon) + (13 - o.omon === 1 ? " month" : " months") :
        o.when === "mon" ? (o.omon > 1 ? "The year’s " + T.money(dep) + " in equal parts, " + T.money(dep / (13 - o.omon)) + ", by each 5th from " : "A twelfth, " + T.money(dep / 12) + ", by each 5th from ") + MONTHS[o.omon] + ": each earns the months left in the year" :
        "Paid after 5 March, it earns nothing in its first year";
      var work = [
        ["Each year’s deposit", v.dep > MAX ? "Capped at ₹1,50,000" : o.keep && o.ext === "none" ? "Until it matures; none in the extra years" : "", dep],
        ["Interest rate", r + "% a year, so " + T.pct(r / 1200, 4) + " a month on the lowest balance between the 5th and the month end", ""],
        ["First year’s interest, " + fy(first.y), firstHow, first.int],
        ["Added on 31 March each year", "The interest joins the balance and earns interest itself from April", ""],
        [has ? "Balance on 1 April 2026" : null, "", has ? o.bal : ""],
        ["Your deposits", "Over " + yrs + " tax years", p.dep],
        ["Interest", "Tax-free in both regimes", p.int],
        ["Balance on " + endDate, "", end]
      ].filter(function (w) { return w[0]; });
      if (saved != null) work.push(["Tax saved this year", rg === "old" ? "Old regime: the tax on your salary with and without this deposit under 80C" : "The new regime has no 80C deduction", saved]);

      var res = [
        has ? ["Balance on 1 April 2026", o.bal] : null,
        ["You put in", p.dep],
        ["Interest, tax-free", p.int],
        o.keep ? ["At maturity, 1 April " + (p.mat + 1), matBal] : null,
        ["On " + endDate, end],
        saved != null ? [rg === "old" ? "Tax saved by this year’s deposit" : "Tax saved: the new regime has no 80C", saved] : null,
        eq ? ["A taxed deposit would need to pay", T.pct(eq, 2) + " a year"] : null
      ];
      var lab = { apr: "By 5 April", mon: "Monthly, by the 5th", mar: "Late March" };
      return {
        verdict: "Your PPF on " + endDate + ": <em>" + T.money(end) + "</em>",
        sub: (has ? "On top of your " + T.money(o.bal) + " balance you put in " : "You put in ") + T.money(p.dep) + " over " + yrs + " tax years; " +
          T.money(p.int) + " is interest. All of it is tax-free." + (o.keep ? " It matures on 1 April " + (p.mat + 1) + " with " + T.money(matBal) + "." : ""),
        cmp: ["apr", "mon", "mar"].map(function (w) {
          return { label: lab[w] + (w === o.when ? " (yours)" : ""), value: alt[w], win: alt[w] === best, bar: best ? alt[w] / best : 0 };
        }),
        rows: res,
        table: { head: ["Tax year", "Deposit", "Interest", "Balance on 31 March", "Loan or withdrawal you could take"], rows: rows },
        hint: hint,
        work: work,
        notes: ["Rates are set each quarter: " + RATE + "% for " + (D.rate_for || "this quarter") + ". " + (D.next && !(D.next_until && TB.daysLeft(D.next_until) < 0) ? D.next + " " : D.next_until && TB.daysLeft(D.next_until) < 0 ? "The next quarter’s rate is not on this site yet. " : "") + "This assumes " + r + "% every year.",
          "We round each year’s interest to the rupee; the post office may differ by a rupee or two.",
          "A loan or withdrawal shrinks what is left to grow; the figures assume you take none."],
        n: { end: Math.round(end), deposits: Math.round(p.dep), interest: Math.round(p.int), int1: first.int, mat: Math.round(matBal), apr: Math.round(alt.apr),
          mon: Math.round(alt.mon), mar: Math.round(alt.mar), years: yrs, saved: saved == null ? -1 : saved, eq: eq ? Math.round(eq * 1e5) / 1e5 : 0 },
        share: "My PPF will be worth " + T.money(end) + " on " + endDate + ", tax-free.",
        csv: [["Tax year", "Deposit", "Interest", "Balance on 31 March", "Loan or withdrawal you could take"]].concat(rows.map(function (x) {
          return [x.cells[0], Math.round(x.cells[1]), x.cells[2], Math.round(x.cells[3]), x.cells[4]];
        }))
      };
    }
  });
})();
