// Credit card reward calculator (tools/credit_card.py). Every rate is the visitor's own; none is preset here.
(function () {
  var T = TB.T;
  var link = function (slug, text) { return '<a href="' + TB.base + slug + '/">' + text + "</a>"; };
  var NOREW = { fuel: "fuel", rent: "rent", util: "utility bills", ins: "insurance", tax: "tax payments", emi: "EMI conversions" };
  var r2 = function (x) { return Math.round(x * 100) / 100; };

  TB.tool({
    calc: function (v) {
      var amt = v.amt, cat = v.cat || "std", mode = v.mode || "pts";
      if (!(amt > 0)) return { empty: true, emptySub: "Enter the purchase amount and your card’s reward terms." };
      var pts = 0, reward = 0, work = [];
      if (v.excl) work.push(["Rewards", "Your card gives none on this kind of payment", 0]);
      else if (mode === "cb") {
        reward = amt * v.cb / 100;
        work.push(["Cashback", T.money(amt) + " × " + v.cb + "%", r2(reward)]);
      } else if (v.per > 0) {
        pts = Math.floor(amt / v.per) * v.pts;
        reward = pts * v.pval;
        work.push(["Points", "Full blocks of ₹" + v.per + " in " + T.money(amt) + " × " + v.pts, ""]);
        work.push(["Reward value", pts + " points × ₹" + v.pval, r2(reward)]);
      }
      var capped = v._given && v._given.cap && v.cap >= 0 && reward > v.cap;
      if (capped) { reward = v.cap; work.push(["Cap", "Your card’s cap on rewards", r2(reward)]); }
      var fee = amt * v.fee / 100, fx = cat === "fx" ? amt * v.fx / 100 : 0, net = reward - fee - fx;
      if (fee) work.push(["Surcharge or fee", T.money(amt) + " × " + v.fee + "%", -r2(fee)]);
      if (fx) work.push(["Forex markup", T.money(amt) + " × " + v.fx + "%", -r2(fx)]);
      work.push(["Net gain", "Rewards less what paying by card costs", r2(net)]);
      var pct = reward / amt * 100, npct = net / amt * 100;

      var rows = [["Reward value", r2(reward)], ["Effective back", T.pct(pct / 100, 2)]];
      if (fee) rows.push(["Surcharge or fee", -r2(fee)]);
      if (fx) rows.push(["Forex markup", -r2(fx)]);
      rows.push(["Net gain after costs", r2(net)], ["Net % back", T.pct(npct / 100, 2)]);

      var left = 0, waiverMsg = "";
      if (v.tgt > 0) {
        var after = v.sofar + amt;
        left = Math.max(0, v.tgt - after);
        rows.push(["Spend towards the fee waiver", T.money(Math.min(after, v.tgt)) + " of " + T.money(v.tgt)]);
        waiverMsg = left ? "You need " + T.money(left) + " more spend this card year for the fee waiver."
                         : "This purchase takes you to the fee-waiver spend" + (v.af > 0 ? ", saving the " + T.money(v.af) + " annual fee" : "") + ", if your card counts this kind of payment.";
      }

      var interest = v.mrate > 0 ? amt * v.mrate / 100 * Math.max(1, v.mo || 1) : 0;
      if (interest) rows.push(["Interest if not paid in full", -r2(interest)]);

      var warn = ["<b>Pay the full bill by the due date.</b> Interest on a carried balance wipes out the rewards" +
                  (interest ? ": here " + T.money(interest) + " against " + T.money(reward) + " earned." : ".")];
      if (cat === "tax") warn.push(fee ? "<b>Do not pay tax by card just for points.</b> The " + v.fee + "% fee " + (net < 0 ? "costs more than the card pays back." : "eats most of the reward.")
                                       : "Check whether the payment page or your bank charges a fee for tax paid by card before you count on the points.");
      if (NOREW[cat] && !v.excl) warn.push("Many cards give no or fewer rewards on " + NOREW[cat] + ". Check your card’s terms, and tick the box above if yours gives none.");
      if (cat === "emi") warn.push("An EMI conversion usually adds interest or a processing fee. Compare it with the " + link("emi-calculator", "EMI calculator") + ".");
      if (cat === "fx" && !(v._given && v._given.fx)) warn.push("Add your card’s forex markup: most cards charge one on foreign currency spends.");
      if (cat === "fx") warn.push("Spending abroad: see whether tax is collected at source with the " + link("tcs-calculator", "TCS calculator") + ".");

      var verdict = net < 0 ? "Paying by card <em>costs you " + T.money(-net) + "</em> here"
                            : "You get back <em>" + T.money(net) + "</em> (" + T.pct(npct / 100, 2) + ")";
      return {
        verdict: verdict,
        sub: "Rewards " + T.money(reward) + (fee || fx ? ", less " + T.money(fee + fx) + " in fees and markup" : "") + ". " + waiverMsg,
        rows: rows,
        hint: '<div class="cr-warn">' + warn.join("<br>") + "</div>",
        work: work,
        notes: ["Every rate here is the one you typed: no bank or card terms are built in.",
                "Rewards on personal spending are generally treated as a discount, not income. See " + link("credit-card", "credit card: rewards, costs and tax") + "."],
        next: "Big card bills are reported to the tax department: " + link("high-value-transaction-report-checker", "check yours") + ".",
        share: "I checked what a card purchase really earns back on TaxBachat. Nothing leaves the browser.",
        n: { reward: r2(reward), points: pts, fee: r2(fee), fx: r2(fx), net: r2(net), pct: r2(pct), left: left, interest: r2(interest), warnings: warn.length }
      };
    }
  });
})();
