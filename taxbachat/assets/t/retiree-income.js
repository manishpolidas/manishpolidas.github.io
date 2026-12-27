/* Monthly income in retirement from the visitor's own split across SCSS, the Post Office Monthly Income Scheme, RBI floating
   rate bonds and bank FDs. It never picks a split. SCSS interest is TB.ssav.scss (static/t/ssav-calc.js, the SCSS page's
   engine); the monthly scheme and the bond use the sums of static/t/pomis.js and smore-rfrb.js, and tests/retiree_income.json
   holds them to those pages. Rates and caps are the page's data, from tools/schemes_save.py and tools/schemes_more.py.
   Tax: TB.tax.compute with the interest, less without it; 80TTB is TB.tax.L.ttb. */
(function () {
  var T = TB.T, money = T.money, L = TB.tax.L;
  var MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January", "February", "March"];
  function steps(a) { return "<ul class=\"bullets\">" + a.map(function (x) { return "<li>" + x + "</li>"; }).join("") + "</ul>"; }
  function stop(s) { return { empty: true, emptySub: s }; }
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }
  function pc(x) { return +(+x).toFixed(2) + "%"; }

  TB.tool({
    calc: function (v) {
      var d = T.data() || {}, g = v._given || {}, S = d.scss || {}, P = d.mis || {}, B = d.bond || {};
      function a(k) { return Math.max(0, +v[k] || 0); }
      var corpus = a("ri_corpus"), age = a("ri_age"), couple = !!g.ri_age2, age2 = a("ri_age2");
      if (!corpus) return stop("Enter the total money you have to invest.");
      if (!g.ri_age) return stop("Enter your age.");
      if (!(a("ri_scss") + a("ri_scss2") + a("ri_mis") + a("ri_bond") + a("ri_fd"))) return stop("Enter how much you would put in each place. The split is yours to choose.");
      if (a("ri_fd") && !g.ri_fdr) return stop("Enter the interest rate your bank offers on the FD.");
      var rs = g.ri_rs ? a("ri_rs") : d.rates.scss, rm = g.ri_rm ? a("ri_rm") : d.rates.mis, rb = g.ri_rb ? a("ri_rb") : B.rate, rf = a("ri_fdr");
      if ([rs, rm, rb, rf].some(function (x) { return x > 20; })) return stop("Enter each rate as a yearly percentage, 20 or less.");

      var hints = [], notes = [];
      // The amount that can really go in: within the cap, in the scheme's multiples, and only if the age allows it.
      function fit(name, asked, cap, step) {
        var x = Math.floor(Math.min(asked, cap) / step) * step;
        if (asked > cap) hints.push("<b>" + name + ":</b> " + (cap ? "the most is " + money(cap) + ", so " + money(asked - cap) + " is not counted." : "not open at that age, so " + money(asked) + " is not counted."));
        else if (x < asked) notes.push(name + " takes multiples of " + money(step) + ", so " + money(x) + " is used.");
        return x;
      }
      function scssCap(y) { return y >= 55 ? S.max : 0; }
      if (a("ri_scss2") && !couple) hints.push("<b>Add your husband’s or wife’s age</b> to count their SCSS account.");
      var s1 = fit("SCSS, yours", a("ri_scss"), scssCap(age), S.step);
      var s2 = couple ? fit("SCSS, husband or wife", a("ri_scss2"), scssCap(age2), S.step) : 0;
      var m = fit("Post office monthly scheme", a("ri_mis"), couple ? P.joint : P.single, P.step);
      var b = fit("RBI floating rate bonds", a("ri_bond"), Infinity, B.min), f = a("ri_fd");
      var asked = a("ri_scss") + a("ri_scss2") + a("ri_mis") + a("ri_bond") + f, put = s1 + s2 + m + b + f;
      if (asked > corpus + 0.5) return stop("Enter a split that fits your money. It adds up to " + money(asked) + ", which is " + money(asked - corpus) + " more than " + money(corpus) + ".");
      if (!put) return stop("Enter an amount that one of these can take. SCSS needs age 60, or 55 in some cases.");
      if ((s1 && age < 60) || (s2 && age2 < 60)) hints.push("<b>SCSS under 60:</b> open from 55 only if you have retired, and only within a short time of getting your retirement money. Ask the bank or post office first.");

      function q(amt, who) {
        if (!amt) return 0;
        var o = TB.ssav.scss({ amt: amt, rate: rs, age: who, regime: "new", _given: { amt: true, rate: true, age: true } });
        return o.n ? o.n.q : 0;
      }
      var q1 = q(s1, age), q2 = q(s2, age2), mm = Math.round(m * rm / 100 / 12), half = Math.round(b * rb / 200);
      var per = v.ri_fdp === "q" ? 4 : v.ri_fdp === "y" ? 1 : 12, fp = Math.round(f * rf / 100 / per);
      var cal = MONTHS.map(function (name, i) {
        var r = { name: name, scss: i % 3 === 0 ? q1 + q2 : 0, mis: mm, bond: i === 3 || i === 9 ? half : 0, fd: per === 12 || (per === 4 && i % 3 === 2) || (per === 1 && i === 11) ? fp : 0 };
        r.total = r.scss + r.mis + r.bond + r.fd; return r;
      });
      var year = sum(cal.map(function (x) { return x.total; })), month = year / 12;

      // Tax, person by person. Bonds are not a deposit with a bank or post office, so they stay out of 80TTB.
      var own = couple && v.ri_own === "each", old = v.regime === "old", misY = mm * 12, bondY = half * 2, fdY = fp * per;
      var dep2 = own ? q2 * 4 + misY / 2 : 0, dep1 = (q1 + q2) * 4 + misY + fdY - dep2;
      function tax(who, pension, oth, dep, more) {
        function t(x, y) { return TB.tax.compute({ regime: old ? "old" : "new", age: who, year: TB.year(), salary: pension, other: oth + x + y,
          dedOld: old && who >= 60 ? Math.min(L.ttb, x) : 0, dedNew: 0 }).total; }
        return Math.max(0, t(dep, more) - t(0, 0));
      }
      var t1 = tax(age, a("ri_pen"), a("ri_oth"), dep1, bondY), t2 = own ? tax(age2, a("ri_pen2"), 0, dep2, 0) : 0, tx = t1 + t2;
      var net = Math.round((year - tx) / 12), rest = corpus - put, need = a("ri_need");

      var low = Math.min.apply(null, cal.map(function (x) { return x.total; })), high = Math.max.apply(null, cal.map(function (x) { return x.total; }));
      if (low < high) hints.push("<b>The money is not even.</b> The leanest month brings " + money(low) + " and the best " + money(high) + ". Keep some of the big months for the lean ones.");
      if (need) hints.push(net >= need ? "<b>You need " + money(need) + " a month.</b> This covers it on average, with " + money(net - need) + " to spare."
        : "<b>You need " + money(need) + " a month.</b> This is " + money(need - net) + " short, before any pension you get.");
      if (rest > 0.5) hints.push("<b>" + money(rest) + " is not placed</b> and earns nothing in this sum.");
      if (f > d.insured) hints.push("<b>FD safety limit:</b> deposit insurance covers up to " + money(d.insured) + " for each person in each bank, interest included.");
      if (couple && !own && tx > 0) notes.push("All the interest is taxed as yours, because you said all the money is yours.");
      if (own) notes.push("Your spouse is taxed on their own SCSS and half the monthly scheme; the rest is taxed as yours. This holds only if each of you put in your own money.");
      if (g.ri_rs || g.ri_rm || g.ri_rb) notes.push("Uses the rates you typed: SCSS " + pc(rs) + ", monthly scheme " + pc(rm) + ", bonds " + pc(rb) + ".");
      else notes.push("Rates for " + d.quarter + ": SCSS " + pc(rs) + " and monthly scheme " + pc(rm) + ", each fixed for five years once opened. Bonds " + pc(rb) + ", reset every six months.");
      notes.push("A full year of payouts is shown. SCSS and bond dates are fixed; the FD months depend on the day you open it.");
      notes.push("TDS may be cut from some payouts. It counts towards your tax. Any 80C benefit on SCSS is left out.");

      var head = ["Month", "SCSS", "Monthly scheme", "Bonds", "FD", "Total"];
      var body = cal.map(function (x) { return [x.name, x.scss, x.mis, x.bond, x.fd, x.total]; });
      var work = [];
      if (s1 + s2) work.push(["SCSS", money(s1 + s2) + " × " + pc(rs) + " ÷ 4, four times a year", (q1 + q2) * 4]);
      if (m) work.push(["Monthly scheme", money(m) + " × " + pc(rm) + " ÷ 12, every month", misY]);
      if (b) work.push(["RBI bonds", money(b) + " × " + pc(rb) + " ÷ 2, twice a year", bondY]);
      if (f) work.push(["Bank FD", money(f) + " × " + pc(rf) + " ÷ " + per + ", " + (per === 1 ? "once a year" : per + " times a year"), fdY]);
      work.push(["Interest in a year", "", year], ["Tax on it", "Your tax with this interest, less your tax without it", -tx], ["After tax, a month", "(Interest − tax) ÷ 12", net]);

      return {
        verdict: "About <em>" + money(net) + "</em> a month after tax",
        sub: money(Math.round(month)) + " a month before tax, on average, from " + money(put) + " split the way you chose." + (tx ? "" : " No extra tax on it at your income."),
        rows: [["Money placed", put], ["Not placed", rest], ["Interest in a year", year], ["Tax on it", tx], ["A month, before tax", Math.round(month)], ["A month, after tax", net]],
        table: { head: head, rows: body.map(function (r) { return { cells: r }; }), foot: ["Year", (q1 + q2) * 4, misY, bondY, fdY, year] },
        hint: hints.map(function (x) { return "<p>" + x + "</p>"; }).join(""), notes: notes, work: work,
        next: steps(["Check today’s rates with the post office and your bank. The post office rates can change every quarter.",
          "Keep a few months’ expenses where you can reach them at once. Closing these early costs money, and the bonds are locked in.",
          "If your total tax is nil, ask about Form 121 (the old 15G and 15H) so that TDS is not cut.",
          "Prices rise but this income mostly does not. Look at your plan again each year."]),
        n: { put: put, rest: rest, year: year, month: Math.round(month), tax: tx, tax1: t1, tax2: t2, net: net, low: low, high: high,
          scss: (q1 + q2) * 4, mis: misY, bond: bondY, fd: fdY },
        text: "My retirement split: about " + money(net) + " a month after tax from " + money(put) + ".",
        csv: [head].concat(body)
      };
    }
  });
})();
