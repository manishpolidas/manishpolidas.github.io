/* Shop price and margin calculator (tools/shop_price.py). With S the price before GST, g the GST rate and f the % fees:
   the customer pays P = S(1 + g); the fee taken from S is S × k, k = f(1 + g) when it is charged on P, f when on S;
   profit on one unit = S − cost − flat fee − S × k. Margin = profit ÷ S; markup = profit ÷ cost.
   Every rate is the visitor's own. The price is rounded up, then every figure is worked again from the rounded price. */
(function () {
  var T = TB.T, G = TB.gstb, m2 = G.m2, r2 = G.r2, M = T.money;
  var n0 = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return "<a href=\"../" + s + "/\">" + t + "</a>"; };
  var sg = function (x) { return x < 0 ? "−" + m2(-x) : m2(x); };
  var pc = function (x) { return (x < 0 ? "−" : "") + (Math.round(Math.abs(x) * 1000) / 10).toLocaleString("en-IN", { maximumFractionDigits: 1 }) + "%"; };
  var up = function (x, step) { return r2(Math.ceil(x / step - 1e-7) * step); };
  var units = function (n) { return n.toLocaleString("en-IN") + (n === 1 ? " unit" : " units"); };
  var ASK = { margin: ["mg", "Enter the margin you want, as a % of the price."], markup: ["mk", "Enter the markup you want, as a % of your cost."],
    rupees: ["pr", "Enter the profit you want on one unit, in rupees."], own: ["own", "Enter the price you charge now."] };

  TB.tool({
    calc: function (v) {
      var how = ASK[v.how] ? v.how : "margin", buy = n0(v.buy), pack = n0(v.pack), cost = r2(buy + pack);
      if (!cost) return { empty: true, emptySub: "Enter what one unit costs you to buy or make." };
      if (!(v._given ? v._given[ASK[how][0]] : v[ASK[how][0]] != null)) return { empty: true, emptySub: ASK[how][1] };
      var g = n0(v.gst) / 100, f = n0(v.fee) / 100, flat = n0(v.flat), oh = n0(v.oh), exp = Math.round(n0(v.exp));
      var k = v.base === "ex" ? f : f * (1 + g), t = n0(v[ASK[how][0]]), step = +v.round || 1;
      if (how === "own" && !t) return { empty: true, emptySub: ASK.own[1] };

      // Room: the share of the before-GST price left for cost and flat fee once % fees (and a % margin) are out.
      var room = 1 - k - (how === "margin" ? t / 100 : 0);
      if (how !== "own" && room <= 1e-9) return {
        verdict: "<em>No price works</em> for this",
        sub: "Fees take " + pc(k) + " of the price before GST" + (how === "margin" ? " and you want to keep " + pc(t / 100) : "") + ". That leaves nothing to pay for the product, however high the price.",
        hint: how === "margin" ? "Pick a lower margin, or a lower fee. A margin is a share of the price, so it is always under 100%. If you meant a % of your cost, choose markup." : "Pick a lower fee.",
        n: { ok: 0 }
      };
      var S0 = how === "own" ? t / (1 + g) : (cost * (how === "markup" ? 1 + t / 100 : 1) + flat + (how === "rupees" ? t : 0)) / room;
      var at = function (P) {
        var s = P / (1 + g), fee = s * k, pr = s - cost - flat - fee;
        if (Math.abs(pr) < 1e-7) pr = 0;
        return { P: P, s: s, gst: P - s, fee: fee, pr: pr, be: oh ? (pr > 0 ? Math.ceil(oh / pr - 1e-7) : -1) : 0 };
      };
      var X = at(how === "own" ? t : up(S0 * (1 + g), step)), margin = X.pr / X.s, markup = X.pr / cost;
      var month = exp ? X.pr * exp - oh : 0;
      // The price that covers the monthly costs at the units expected.
      var need = exp && oh && month < -0.005 && k < 1 ? up((cost + flat + oh / exp) / (1 - k) * (1 + g), step) : 0;

      var verdict = how === "own" ? (X.pr < 0 ? "You lose <em>" + m2(-X.pr) + "</em> on each unit" : "You make <em>" + m2(X.pr) + "</em> on each unit")
        : "Sell it at <em>" + m2(X.P) + "</em>";
      var sub = (how === "own" ? "At " + m2(X.P) + (g ? " with GST" : "") + ", " : (g ? "GST is included. " : "") + "You make " + sg(X.pr) + " on each unit: ") +
        "a margin of " + pc(margin) + ", or a markup of " + pc(markup) + "." +
        (!oh ? "" : X.be < 0 ? " With no profit on a unit, no number of sales covers your monthly costs." : " Sell " + units(X.be) + " a month to cover your monthly costs.");

      var rows = [["Customer pays", m2(X.P)], g ? ["GST in it", "−" + m2(X.gst)] : null, g ? ["Price before GST", m2(X.s)] : null,
        ["Your cost for one unit", "−" + m2(cost)], X.fee ? ["Fees as a % of price", "−" + m2(X.fee)] : null, flat ? ["Flat fee per order", "−" + m2(flat)] : null,
        ["Profit on one unit", sg(X.pr)], ["Margin (profit ÷ price before GST)", pc(margin)], ["Markup (profit ÷ your cost)", pc(markup)],
        oh ? ["Units a month to break even", X.be < 0 ? "Never at this price" : units(X.be)] : null,
        exp ? ["Month’s profit at " + units(exp), sg(month)] : null].filter(Boolean);

      var hint = [];
      if (need) hint.push("At " + units(exp) + " a month you are " + m2(-month) + " short of your monthly costs. To cover them at that number, the price would have to be " + m2(need) + ".");
      if (!oh) hint.push("Add rent, wages and other monthly costs to see how many you must sell to break even.");
      var off = [0, 10, 20].map(function (d) {
        var y = at(r2(X.P * (100 - d) / 100));
        return [d ? d + "% off" : "Full price", m2(y.P), sg(y.pr)].concat(oh ? [y.be < 0 ? "Never" : units(y.be)] : []);
      });

      var W = [["Your cost for one unit", m2(buy) + " + " + m2(pack), m2(cost)]];
      if (how !== "own") W.push(["Price before GST", how === "margin" ? "(Cost + flat fee) ÷ (100% − fees " + pc(k) + " − margin " + pc(t / 100) + ")"
        : how === "markup" ? "(Cost + " + pc(t / 100) + " of cost + flat fee) ÷ (100% − fees " + pc(k) + ")"
        : "(Cost + flat fee + " + m2(t) + " profit) ÷ (100% − fees " + pc(k) + ")", m2(S0)],
        ["Price the customer pays", (g ? "Add GST at " + G.pc(g * 100) + ", then round" : "Round") + " up to the next ₹" + step, m2(X.P)]);
      if (g) W.push(["Take GST out", m2(X.P) + " ÷ " + +(1 + g).toFixed(4), m2(X.s)]);
      W.push(["Profit on one unit", m2(X.s) + " − " + m2(cost) + (flat ? " − " + m2(flat) : "") + (X.fee ? " − " + m2(X.fee) + " fees" : ""), sg(X.pr)]);
      if (oh && X.be > 0) W.push(["Units to break even", M(oh) + " ÷ " + m2(X.pr) + ", rounded up", units(X.be)]);

      return {
        verdict: verdict, sub: sub, rows: rows, hint: hint.join(" "), work: W,
        table: { head: ["If you give a discount", "Price", "Profit on one"].concat(oh ? ["Break even"] : []), rows: off },
        notes: ["Every cost, fee and GST rate here is the one you typed. Check the GST rate for your own product.",
          "Profit is before your own pay (unless you put it in monthly costs) and before income tax."],
        next: "Not sure if you must charge GST? " + a("gst-registration-checker", "Check if you need to register") + ".",
        csv: [["Item", "Figure"]].concat(rows),
        share: "I worked out a selling price, margin and break-even on TaxBachat. Nothing leaves the browser.",
        n: { ok: 1, price: X.P, ex: r2(X.s), gst: r2(X.gst), fee: r2(X.fee), profit: r2(X.pr), margin: Math.round(margin * 1e4) / 1e4, markup: Math.round(markup * 1e4) / 1e4,
          be: X.be, month: r2(month), need: need }
      };
    },
    render: function (r, v, ctx) { TB.biz.show(ctx.form, ASK[v.how] ? v.how : "margin"); }
  });
})();
