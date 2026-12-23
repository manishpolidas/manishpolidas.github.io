/* GST composition scheme calculator: eligibility, the tax under composition and under the regular scheme, which is lower. */
(function () {
  var T = TB.T, G = TB.gstb;
  var RATE = { trader: 1, maker: 1, rest: 5, svc: 6 };
  var NAME = { trader: "Trader", maker: "Manufacturer", rest: "Restaurant", svc: "Service provider" };
  TB.tool({
    calc: function (v) {
      var type = RATE[v.type] ? v.type : "trader";
      var turn = +v.turn || 0;
      if (!turn) return { empty: true, emptySub: "Enter your sales for the year to compare the two schemes." };
      var prev = v.prev ? +v.prev : turn;
      var small = ((T.data() || {}).low || []).indexOf(v.state) >= 0;
      var lim = type === "svc" ? 50e5 : small ? 75e5 : 150e5;
      var cr = RATE[type], comp = G.r2(turn * cr / 100);
      var rr = +v.rate || 0, br = +v.brate || 0, buy = +v.buy || 0;
      var top = v.pass === "top";
      var noItc = type === "rest" && rr === 5; // a restaurant at 5% under the regular scheme gets no input tax credit
      var itc = noItc ? 0 : G.r2(buy * br / 100);
      var itcNeg = Math.abs(itc) < 0.5 ? 0 : -itc; // under half a rupee shows as ₹0, not −₹0
      var out = top ? G.r2(turn * rr / 100) : G.r2(turn - turn * 100 / (100 + rr));
      var net = Math.max(0, G.r2(out - itc)), carry = Math.max(0, G.r2(itc - out));
      var why = [];
      if (prev > lim) why.push("Last year’s turnover of " + (Math.abs(prev - lim) < 1e5 ? T.money(prev) : T.lakh(prev)) + " is above the " + T.lakh(lim) + " limit.");
      if (v.inter && type !== "svc") why.push("You sell goods to other states. Composition dealers cannot make inter-state supplies of goods.");
      if (v.ecom) why.push("You supply through an e-commerce operator. Composition dealers generally cannot.");
      if (v.ice) why.push("You make ice cream, pan masala or tobacco products, which are excluded.");
      var elig = !why.length;
      // With prices fixed, regular net payable (output less credit) is compared with the composition tax: the GST paid
      // on purchases is the same cash either way, recovered only under the regular scheme.
      var regBear = top ? 0 : net;
      var compBear = top ? G.r2(comp + itc) : comp;
      var diff = G.r2(regBear - compBear); // positive: composition cheaper
      var win = diff > 0 ? "comp" : diff < 0 ? "reg" : "tie";
      var verdict;
      if (!elig) verdict = "<em>You can’t use composition</em> this year";
      else if (win === "comp") verdict = "Composition saves you <em>" + T.money(diff) + "</em> a year";
      else if (win === "reg") verdict = "The regular scheme is cheaper by <em>" + T.money(-diff) + "</em> a year";
      else verdict = "The two schemes cost the same";
      var sub = elig ? (top
        ? "Under the regular scheme GST is added to your prices, so customers pay " + T.money(out) + " more and you bear none. Under composition you bear " + T.money(compBear) + ": tax of " + T.money(comp) + " plus " + T.money(itc) + " of GST on purchases you can no longer claim back."
        : "With prices fixed, you pay the government " + T.money(net) + " under the regular scheme and " + T.money(comp) + " under composition.") : why.join(" ");
      var cmp = [
        { label: "Composition scheme", value: T.money(compBear), win: elig && win === "comp", rows: [["Rate on turnover", G.pc(cr)], ["Tax on " + T.money(turn), comp]].concat(top ? [["GST on purchases you can’t claim", itc]] : []) },
        { label: "Regular scheme", value: T.money(regBear), win: elig && win === "reg", rows: [["Output tax", out], ["Less input tax credit", itcNeg], ["Net payable", net]].concat(carry ? [["Credit carried forward", carry]] : []) }
      ];
      var work = [["Turnover", "Your sales for the year", turn],
        ["Composition tax", G.pc(cr) + " of " + T.money(turn) + " (" + NAME[type].toLowerCase() + ")", comp],
        ["Output tax, regular scheme", top ? G.pc(rr) + " added on " + T.money(turn) : "GST inside your prices: " + T.money(turn) + " − " + T.money(turn) + " ÷ " + String(+(1 + rr / 100).toFixed(4)), out],
        ["Input tax credit", T.money(buy) + " of purchases × " + G.pc(br), itcNeg],
        ["Net payable, regular scheme", "Output tax less credit, not below nil", net]];
      var html = "<h3 class=\"gstb-h\">What you give up under composition</h3>" + G.ul([
        "No input tax credit on purchases.", "You can’t charge GST on your invoices: you issue a bill of supply, so your business customers get no credit.",
        "No inter-state sales of goods, and generally no selling through e-commerce operators.",
        "Returns: CMP-08 each quarter (payment) and GSTR-4 once a year, instead of monthly or quarterly GSTR-1 and GSTR-3B."]);
      return {
        verdict: verdict, sub: sub, cmp: cmp, work: work,
        hint: elig ? "" : "<b>Not eligible:</b> " + why.join(" "),
        html: html,
        notes: [].concat(["The comparison uses one rate for all your sales and one for all your purchases. If you sell at several rates, work out each and add them.",
          noItc ? "A restaurant charging 5% under the regular scheme gets no input tax credit, so none is counted for the regular scheme here. Check with a CA which rate applies to you." : "",
          carry && !top ? "Your credit is more than your output tax by " + T.money(carry) + ". The excess carries forward to later months; it is not a refund, so it is not counted as a saving." : "",
          "If most of your buyers are businesses that claim input credit, composition can cost you customers even where the tax is lower. The limit for some special-category states is lower; confirm yours on the GST portal."]).filter(Boolean),
        n: { comp: comp, out: out, itc: itc, net: net, diff: diff, elig: elig ? 1 : 0, limit: lim, regBear: regBear, compBear: compBear },
        share: "GST composition check: " + (elig ? (win === "comp" ? "composition saves " + T.money(diff) : "regular scheme is cheaper") : "not eligible") + "."
      };
    }
  });
})();
