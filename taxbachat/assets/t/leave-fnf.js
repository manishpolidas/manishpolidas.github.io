/* Full and final settlement calculator: what you are owed, what may be recovered, tax and the net amount. */
(function () {
  var T = TB.T, LV = TB.leave;

  TB.tool({
    calc: function (v) {
      if (!v.gross && !v.basic) return { empty: true, emptySub: "Enter your monthly gross pay and basic pay." };
      var govt = v.emp === "govt", dm = v.dmonth > 0 ? v.dmonth : 30;
      if (v.dpaid > dm) return { empty: true, emptySub: "Days paid in the last month can’t be more than the days in that month." };
      if (v.nserved < 0 || v.nreq < 0) return { empty: true, emptySub: "Notice days can’t be negative." };
      var basic = v.basic || 0, yrs = v.years || 0;
      var lastPay = (v.gross || 0) * (v.dpaid || 0) / dm;
      var rate = v.leaveRate > 0 ? v.leaveRate : basic / 30;
      var leaveAmt = (v.leaveD || 0) * rate;
      var grat = v.grat || 0, bonus = v.bonus || 0, npay = v.npay || 0;
      var sepAmt = v.sep === "none" ? 0 : (v.sepAmt || 0);

      // Tax-free parts
      var leaveEx = govt ? leaveAmt : Math.min(leaveAmt, 2500000, 10 * basic, (v.leaveD || 0) / 30 * basic);
      var gratEx = govt ? grat : Math.min(grat, 2000000, basic * 15 / 26 * yrs);
      var sepEx = 0;
      if (v.sep === "retr") sepEx = Math.min(sepAmt, 500000, basic * 15 / 30 * yrs);
      else if (v.sep === "vrs") sepEx = Math.min(sepAmt, 500000);
      var exempt = leaveEx + gratEx + sepEx;

      // Recoveries
      var shortDays = Math.max(0, (v.nreq || 0) - (v.nserved || 0));
      var base = v.nbasis === "gross" ? (v.gross || 0) : basic;
      var noticeRec = shortDays / 30 * base;
      var claw = v.claw || 0;

      var gross = lastPay + leaveAmt + grat + bonus + npay + sepAmt;
      var taxable = Math.max(0, gross - exempt - noticeRec);
      var o = LV.extraTax(v, taxable);
      var yearTax = o.withIt.total;
      var tds = Math.max(0, yearTax - (v.tds || 0));
      var net = gross - noticeRec - claw - (v.pf || 0) - (v.pt || 0) - tds;

      var due = null;
      if (v.lastday) { var d = LV.addWorking(v.lastday, 2); if (d != null) due = d; }

      var work = [["Salary for the last month", T.money(v.gross || 0) + " × " + (v.dpaid || 0) + " ÷ " + dm + " days", lastPay]];
      if (leaveAmt) work.push(["Leave encashment", (v.leaveD || 0) + " days × " + T.money(rate), leaveAmt]);
      if (grat) work.push(["Gratuity", "As you entered it", grat]);
      if (bonus) work.push(["Bonus and other dues", "", bonus]);
      if (npay) work.push(["Notice pay from the employer", "", npay]);
      if (sepAmt) work.push([v.sep === "retr" ? "Retrenchment compensation" : "Voluntary retirement compensation", "", sepAmt]);
      work.push(["Total you are owed", "", gross]);
      if (noticeRec) work.push(["Less notice shortfall", shortDays + " days ÷ 30 × " + T.money(base) + (v.nbasis === "gross" ? " gross pay" : " basic pay"), -noticeRec]);
      if (claw) work.push(["Less joining or retention bonus repaid", "", -claw]);
      if (v.pf) work.push(["Less PF", "", -v.pf]);
      if (v.pt) work.push(["Less professional tax", "", -v.pt]);
      work.push(["Tax-free parts", "Leave " + T.money(leaveEx) + ", gratuity " + T.money(gratEx) + ", compensation " + T.money(sepEx), -exempt]);
      work.push(["Taxable settlement", "Total owed less tax-free parts and the notice shortfall", taxable]);
      work.push(["Tax on the year", "Your salary " + T.money(v.sal || 0) + " plus the taxable settlement, " + TB.year() + " " + (v.regime === "old" ? "old" : "new") + " regime", yearTax]);
      work.push(["Less tax already deducted this year", "", -(v.tds || 0)]);
      work.push(["TDS to deduct now", "Never below nil", tds]);
      work.push(["Net amount to your bank", "", net]);

      var hint = "";
      if (net < 0) hint = "<b>You may owe your employer.</b> The deductions are more than the payment, by " + T.money(-net) + ". The Code on Wages limits deductions from wages (section 18); ask HR how a shortfall will be settled and get it in writing.";
      else if (noticeRec) hint = "<b>Notice period.</b> You are " + shortDays + " days short of the " + (v.nreq || 0) + "-day notice, which costs " + T.money(noticeRec) + " on " + (v.nbasis === "gross" ? "gross" : "basic") + " pay. Check your contract, and ask for a waiver or to adjust it against leave.";
      var sub = due != null ? "Due by " + LV.fmtDate(due) + " (two working days after your last day, weekends skipped). " : "";
      sub += "Total owed " + T.money(gross) + "; tax on it about " + T.money(tds) + ".";

      return {
        verdict: net >= 0 ? "You receive <em>" + T.money(net) + "</em>" : "You owe about <em>" + T.money(-net) + "</em>",
        sub: sub,
        rows: [["Total you are owed", gross], noticeRec ? ["Notice shortfall", -noticeRec] : null, claw ? ["Bonus repaid", -claw] : null,
          v.pf ? ["PF", -v.pf] : null, v.pt ? ["Professional tax", -v.pt] : null, ["Tax (TDS) now", -tds], ["Net amount", net]],
        hint: hint, work: work,
        notes: ["Check each line against the statement from HR. Ask for Form 130 (the salary tax certificate) and your relieving letter.",
          "Salary paid earlier in the year was entered as " + T.money(v.sal || 0) + "; leave it at 0 and the tax shown will be wrong if you earned before this month."],
        n: { lastPay: Math.round(lastPay), leaveAmt: Math.round(leaveAmt), leaveEx: Math.round(leaveEx), gratEx: Math.round(gratEx), sepEx: Math.round(sepEx),
          gross: Math.round(gross), noticeRec: Math.round(noticeRec), taxable: Math.round(taxable), tds: tds, net: Math.round(net),
          due: due == null ? 0 : (function (t) { var d = new Date(t); return d.getUTCFullYear() * 10000 + (d.getUTCMonth() + 1) * 100 + d.getUTCDate(); })(due) },
        share: "My full and final settlement works out at " + T.money(net) + " after tax and recoveries."
      };
    }
  });
})();
