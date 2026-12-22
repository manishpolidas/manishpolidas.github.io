/* NPS Vatsalya calculator: a child's NPS account grown month by month to 18, what partial withdrawals allow along
   the way (25% of what was put in, after three years), the choices at 18, what the money becomes if left alone until
   60, and the tax a parent saves under 80CCD(1B), shared with their own NPS, worked out with TB.tax. */
(function () {
  var T = TB.T, D = T.data() || {};
  var MIN = D.min || 250, SMALL = D.small || 800000, B1 = D.b1 || 50000, WD = D.wd || 0.25, AFTER = D.wd_after || 3;
  var big = function (x) { return x >= 1e7 ? T.short(x) : T.money(x); };

  TB.tool({
    calc: function (v) {
      var amt = Math.max(0, v.amt), bal = Math.max(0, v.bal || 0);
      if (!amt && !bal) return { empty: true, emptySub: "Enter what you will put in each year, from ₹" + MIN + "." };
      if (v.cage < 0) return { empty: true, emptySub: "Enter your child’s age, from 0 to 17." };
      if (v.cage >= 18) return { empty: true, emptySub: "NPS Vatsalya is for children under 18. From 18 your child can have their own NPS account: try the NPS calculator." };
      if (v.eq < 0 || v.eq > 100) return { empty: true, emptySub: "The equity share is a percentage from 0 to 100." };
      var e = v.eq / 100, rate = (e * v.req + (1 - e) * v.rdebt) / 100, s = v.step / 100;
      if (rate <= -0.5 || rate > 0.3) return { empty: true, emptySub: "Check the returns: enter yearly returns as percentages, like 10 and 7." };
      if (s < -0.5 || s > 0.5) return { empty: true, emptySub: "Enter a yearly increase from 0% to 50%." };

      var age0 = Math.floor(v.cage), n = 18 - age0;
      var i = Math.pow(1 + rate, 1 / 12) - 1, f = Math.abs(i) < 1e-12 ? 12 : (Math.pow(1 + i, 12) - 1) / i;
      var B = bal, put = 0, rows = [], wd3 = 0;
      for (var t = 0; t < n; t++) {
        var c = amt * Math.pow(1 + s, t), b0 = B;
        B = B * (1 + rate) + c / 12 * f;
        put += c;
        // After three full years from opening, up to 25% of what was put in (not the returns) can come out.
        if (t + 1 === AFTER) wd3 = Math.floor(put * WD);
        rows.push([String(age0 + t), Math.round(c), Math.round(B - b0 - c), Math.round(B), t + 1 >= AFTER ? Math.floor(put * WD) : ""]);
      }
      var P = B, gain = P - bal - put, at60 = P * Math.pow(1 + rate, 42);
      var smallP = P <= SMALL, lump = smallP ? P : P * (D.lump_max || 0.8), ann = v._given.ann ? v.ann / 100 : 0.06;
      var pen = (P - lump) * ann / 12;

      // Tax: 80CCD(1B) in the old regime, one ₹50,000 shared with the parent's own NPS.
      var rg = v.regime === "old" ? "old" : "new", tax = null;
      if (v.salary > 0) {
        var used = Math.min(Math.max(0, v.own1b), B1), room = B1 - used, ded = rg === "old" ? Math.min(amt, room) : 0;
        var oded = Math.max(0, v.oded);
        var saved = rg === "old" ? TB.tax.compute({ regime: "old", salary: v.salary, ded: oded + used }).total - TB.tax.compute({ regime: "old", salary: v.salary, ded: oded + used + ded }).total : 0;
        tax = { used: used, room: room, ded: ded, saved: saved };
      }

      var hint = "";
      if (amt && amt < MIN) hint = "<b>₹" + MIN + " a year is the minimum.</b> Put in at least that each tax year to keep the account active.";
      else if (tax && rg === "new") hint = "<b>No deduction in the new regime.</b> Contributions to NPS Vatsalya count only in the old regime, within the ₹50,000 under 80CCD(1B).";
      else if (tax && !tax.room) hint = "<b>No more tax to save.</b> Your own NPS already uses the full ₹50,000 under 80CCD(1B), which Vatsalya shares.";
      else if (tax && amt > tax.room) hint = "<b>Only " + T.money(tax.room) + " counts.</b> The ₹50,000 under 80CCD(1B) is shared with your own NPS" + (tax.used ? ", which uses " + T.money(tax.used) : "") + ".";
      else if (!smallP) hint = "<b>Over ₹8 lakh at 18.</b> To exit then, at least 20% must buy an annuity; or your child can carry on in NPS and let it grow.";
      else hint = "<b>₹8 lakh or less at 18.</b> If your child exits then, all of it can come out as a lump sum.";

      var work = [
        ["Years to 18", "Your child is " + age0 + " now", n + " years"],
        ["Average return", T.pct(e, 1) + " in equity at " + v.req + "% and " + T.pct(1 - e, 1) + " in bonds at " + v.rdebt + "%", T.pct(rate, 2) + " a year"],
        ["You put in", "A twelfth each month" + (s ? ", rising " + T.pct(s, 1) + " a year" : ""), Math.round(put)],
        bal ? ["Balance now", "Grows " + n + " years", bal] : null,
        ["Growth", "", Math.round(gain)],
        ["At 18", "", Math.round(P)],
        ["If your child exits at 18", smallP ? "₹8 lakh or less: all of it can come out" : "Up to 80% as a lump sum; at least 20% buys a pension of about " + T.money(pen) + " a month", Math.round(lump)],
        ["Left alone until 60", "42 more years at " + T.pct(rate, 2) + ", with nothing more put in; in rupees of that time, before inflation", Math.round(at60)]
      ].filter(Boolean);
      if (tax) work.push(["Tax saved this year", rg === "old" ? "Old regime: your own NPS uses " + T.money(tax.used) + " of the ₹50,000 under 80CCD(1B), leaving " + T.money(tax.room) +
        ", so " + T.money(tax.ded) + " of what you put in counts" : "The new regime has no deduction for it", tax.saved]);

      return {
        verdict: "Your child’s NPS at 18: <em>" + big(Math.round(P)) + "</em>",
        sub: "You put in " + T.money(put) + (bal ? " on top of " + T.money(bal) : "") + " over " + n + (n === 1 ? " year" : " years") + "; growth adds " + T.money(gain) +
          ". Left alone until 60, it could be " + big(Math.round(at60)) + " before inflation.",
        cmp: [
          { label: "At 18", value: Math.round(P), rows: [["You put in", Math.round(put)], ["Growth", Math.round(gain)]] },
          { label: "Exit at 18: lump sum", value: Math.round(lump), rows: smallP ? [["₹8 lakh or less", "All of it"]] : [["Buys a pension of", Math.round(pen)], ["a month, for life", ""]] },
          { label: "Left until 60", value: Math.round(at60), win: true, rows: [["No more money in", ""]] }
        ],
        rows: tax ? [["Your own NPS under 80CCD(1B)", tax.used], ["Room left for Vatsalya", tax.room], ["Tax saved this year, " + rg + " regime", tax.saved]] : null,
        table: { head: ["Child’s age", "You put in", "Growth", "Balance", "Could take out, from year " + AFTER], rows: rows },
        hint: hint,
        work: work,
        notes: ["Returns aren’t guaranteed: the money is invested partly in shares. Try a lower return to see a careful case.",
          "Withdrawals before 18: at most two, after three years, for education, treatment of a specified illness or a disability over 75%." +
            (bal ? " The amounts in the table count only what you put in from now: add a quarter of what you put in before." : ""),
          "How withdrawals and the exit are taxed is something to check with a chartered accountant before you take money out."],
        n: { at18: Math.round(P), put: Math.round(put), gain: Math.round(gain), at60: Math.round(at60), lump: Math.round(lump), pension: Math.round(pen),
          years: n, rate: Math.round(rate * 1e6) / 1e6, saved: tax ? tax.saved : -1, room: tax ? tax.room : -1, wd3: wd3 },
        share: "My child’s NPS Vatsalya could be " + big(Math.round(P)) + " at 18.",
        csv: [["Child’s age", "You put in", "Growth", "Balance", "Could take out"]].concat(rows)
      };
    }
  });
})();
