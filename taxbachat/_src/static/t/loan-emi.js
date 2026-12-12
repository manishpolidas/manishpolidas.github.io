/* EMI calculator: the EMI, the interest, a year-by-year table, and what a rate change or a prepayment does.
   The sums are in loan-lib.js (monthly reducing balance, as banks work it). */
(function () {
  var T = TB.T, L = TB.loan;
  var rt = function (x) { return +(+x).toFixed(2) + "%"; };
  var lk = function (n) { return n >= 1e5 ? T.lakh(n) : T.money(n); };
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };

  TB.tool({
    calc: function (v) {
      if (!v.amt) return { empty: true, emptySub: "Enter the loan amount, the interest rate and the tenure." };
      if (v.amt < 1000) return { empty: true, emptySub: "Enter a loan amount of at least ₹1,000." };
      if (!v.ten) return { empty: true, emptySub: "Enter the tenure: how many years (or months) you have to repay." };
      var n = Math.round(v.unit === "m" ? v.ten : v.ten * 12);
      if (n < 1) return { empty: true, emptySub: "That tenure is under a month: enter at least 1 month." };
      if (n > 480) return { empty: true, emptySub: "Enter a tenure of 40 years (480 months) or less." };
      if (!v._given.rate) return { empty: true, emptySub: "Enter the interest rate, such as 8.5 (0 for an interest-free loan)." };
      if (v.rate > 50) return { empty: true, emptySub: "That rate looks too high: enter the yearly rate in per cent, such as 8.5." };

      var P = v.amt, s0 = L.schedule({ P: P, pct: v.rate, n: n });
      var ch = null, extra = null, from = v.nfrom >= 1 ? Math.round(v.nfrom) : 2, py = v.prey >= 1 ? Math.round(v.prey) : 1;
      if (v._given.nrate && v.nrate !== v.rate && v.nrate <= 50) ch = { at: (from - 1) * 12 + 1, pct: v.nrate, keep: v.keep === "ten" ? "ten" : "emi" };
      if (v.pre > 0 || v.pyr > 0) {
        extra = function (m) {
          var a = 0;
          if (v.pre > 0 && m === py * 12) a += v.pre;
          if (v.pyr > 0 && m > 0 && m % 12 === 0) a += v.pyr;
          return a;
        };
      }
      var changed = !!(ch || extra);
      var s = changed ? L.schedule({ P: P, pct: v.rate, n: n, change: ch, extra: extra, mode: v.pmode === "emi" ? "emi" : "ten" }) : s0;
      var lastFull = s.rows[Math.max(0, s.months - 2)].emi;
      var hasStart = !!L.ym0(v.start);

      // Year by year, by tax year when the first EMI's date is given.
      var ys = L.years(s.rows, v.start), anyExtra = s.extra > 0;
      var head = [hasStart ? "Tax year" : "Year", "Paid in EMIs", "Principal", "Interest"].concat(anyExtra ? ["Prepaid"] : [], ["Loan left"]);
      var rows = ys.map(function (g) {
        return [g.label, g.paid, g.principal, g.interest].concat(anyExtra ? [g.extra] : [], [g.close]);
      });
      var foot = ["Total", s.paid, P - s.extra, s.interest].concat(anyExtra ? [s.extra] : [], [""]);

      var i = v.rate / 1200, f = Math.pow(1 + i, n);
      var work = [
        ["Monthly rate", rt(v.rate) + " a year ÷ 12", +(v.rate / 12).toFixed(4) + "%"],
        ["Number of EMIs", v.unit === "m" ? n + " months" : +v.ten + " years × 12", String(n)]
      ];
      if (i) {
        work.push(["Growth factor", "(1 + the monthly rate), multiplied by itself once for each EMI", f.toFixed(4)],
          ["EMI", "Loan × monthly rate × factor ÷ (factor − 1)", s0.emi]);
      } else work.push(["EMI", "At 0% the EMI is the loan ÷ the number of EMIs", s0.emi]);
      work.push(["All the EMIs", T.money(s0.emi) + " × " + n, s0.paid], ["Interest", "All the EMIs − the loan", s0.interest]);

      var r = {
        verdict: "Your EMI: <em>" + T.money(s.emi) + "</em>",
        rows: [["Loan", P], ["Tenure", n + (n === 1 ? " EMI (" : " EMIs (") + L.span(n) + ")"], ["Interest in your first EMI", s.rows[0].interest],
          ["Total interest", s.interest], ["Total you repay", P + s.interest],
          hasStart ? ["Last EMI", L.monthOf(v.start, s.months)] : null],
        html: T.bars([["Borrowed", P, P / (P + s.interest)], ["Interest", s.interest, s.interest / (P + s.interest), "acc"]]),
        table: { head: head, rows: rows, foot: foot },
        work: work,
        notes: [
          "Your lender may round the EMI or charge interest by the day, so its figures can differ by a few rupees.",
          "Interest on a loan for the home you live in cuts your tax in the old regime: see the " + link("home-loan-tax-calculator", "home loan tax calculator") +
          ". Education loans: the " + link("education-loan-80e-calculator", "education loan (80E) calculator") + ". Electric vehicles: the " +
          link("ev-tax-benefit-calculator", "EV tax benefit calculator") + ". Cars: the " + link("car-loan-tax-calculator", "car loan tax calculator") +
          ". To weigh prepaying against investing, try the " + link("home-loan-prepayment-calculator", "home loan prepayment calculator") + "."
        ],
        n: { emi: Math.round(s.emi), interest: Math.round(s.interest), total: Math.round(P + s.interest), months: s.months,
          emi0: Math.round(s0.emi), interest0: Math.round(s0.interest), months0: s0.months, saved: Math.round(s0.interest - s.interest),
          emiEnd: Math.round(lastFull) },
        share: "My EMI on a " + lk(P) + " loan at " + rt(v.rate) + " over " + L.span(n) + ": " + T.money(s.emi) + "."
      };
      r.sub = i ? "You repay " + lk(P + s.interest) + " in all, and " + lk(s.interest) + " of it is interest." :
        "At 0% you repay exactly what you borrow, " + lk(P) + ", in " + n + (n === 1 ? " EMI." : " EMIs.");

      if (changed) {
        var d = s0.interest - s.interest, dm = s0.months - s.months, bits = [];
        if (ch && ch.at > s.months) bits.push("The loan is repaid before year " + from + ", so the new rate makes no difference.");
        else if (ch) {
          bits.push("At " + rt(ch.pct) + " from year " + from + ", " + (ch.keep === "ten" || s.stuck ?
            "your EMI becomes " + T.money(s.rows[ch.at - 1].emi) : "your EMI stays at " + T.money(s.rows[ch.at - 1].emi)) + ".");
          if (s.stuck) bits.push("Kept the same, the EMI wouldn’t even cover the interest at the new rate, so the bank would have to raise it; we’ve raised it to keep the tenure.");
        }
        if (extra) bits.push("You prepay " + lk(s.extra) + " in all" + (v.pmode === "emi" && s.extra ? ", and each prepayment lowers the EMI (to " + T.money(lastFull) + " by the end)" : "") + ".");
        bits.push(d >= 0 ? "Together that saves <b>" + T.money(d) + "</b> of interest" : "Together that adds <b>" + T.money(-d) + "</b> of interest");
        bits[bits.length - 1] += dm > 0 ? " and ends the loan " + L.span(dm) + " sooner." : dm < 0 ? " and the loan runs " + L.span(-dm) + " longer." : ", with the loan ending on time.";
        r.hint = bits.join(" ");
        r.cmp = [
          { label: "Interest as planned", value: s0.interest, rows: [["EMI", s0.emi], ["EMIs", String(s0.months)], ["Repaid in", L.span(s0.months)]] },
          { label: "Interest with your changes", value: s.interest, win: s.interest < s0.interest - 0.5,
            rows: [["EMI at the start", s.emi], ["EMIs", String(s.months)], ["Repaid in", L.span(s.months)]] }
        ];
        r.sub = Math.abs(d) < 0.5 ? "With your changes the interest stays at " + lk(s0.interest) + ", the same as planned." : d >= 0 ? "With your changes you pay " + lk(s.interest) + " of interest, " + lk(d) + " less than the " + lk(s0.interest) + " as planned." :
          "With your changes you pay " + lk(s.interest) + " of interest, " + lk(-d) + " more than the " + lk(s0.interest) + " as planned.";
        work.push(["With your changes", r.hint.replace(/<[^>]+>/g, ""), ""], ["Interest with your changes", "Added up month by month", s.interest]);
      }

      var csvHead = ["EMI number"].concat(hasStart ? ["Month"] : [], ["Rate %", "Opening balance", "EMI", "Interest", "Principal", "Prepayment", "Closing balance"]);
      var c2 = function (x) { return Math.round(x * 100) / 100; };
      r.csv = [csvHead].concat(s.rows.map(function (x) {
        return [x.m].concat(hasStart ? [L.monthOf(v.start, x.m)] : [], [x.pct, c2(x.open), c2(x.emi), c2(x.interest), c2(x.principal), c2(x.extra), c2(x.close)]);
      }));
      return r;
    }
  });
})();
