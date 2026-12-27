/* Micro, small or medium: the class of a business from its investment and its turnover without exports
   (tools/udyam_class.py quotes the notifications and holds the limits, passed in as page data).
   Both figures must be at or under a class's limits ("does not exceed"), so the class is the higher of the two. */
(function () {
  var T = TB.T, M = T.money, Q = TB.eq, K = T.data(), SLUG = "udyam-msme-category-checker";
  var NAME = ["Micro", "Small", "Medium", "Above the MSME limits"], KEY = { micro: 0, small: 1, medium: 2 };
  var pos = function (x) { return Math.max(0, +x || 0); };
  var a = function (s, t) { return '<a href="../' + s + '/">' + t + "</a>"; };
  var cls = function (x, i) { for (var k = 0; k < 3; k++) if (x <= K.lim[k][i]) return k; return 3; };

  function calc(v) {
    var none = { cls: -1, inv: -1, to: -1, net: 0, move: "", until: "", roomInv: 0, roomTo: 0, pay: "", gov: "" };
    var no = function (s) { return { empty: true, emptySub: s, n: none }; };
    var inv = pos(v.inv), to = pos(v.to), ex = pos(v.exp), chg = v.chg || "", today = Q.today(), g = v._given || {};
    if (!inv && !to) return no("Enter your investment and yearly turnover.");
    if (ex > to) return no("Check the exports: they are part of the turnover, so they can’t be more than it.");
    if (chg && !Q.valid(chg)) return no("Check the date.");
    if (chg && Q.before(today, chg)) return no("Check the date: it is in the future.");
    var net = to - ex, ci = cls(inv, 0), ct = cls(net, 1), c = Math.max(ci, ct), notes = [], hint = [];
    var has = v.now in KEY, now = has ? KEY[v.now] : -1, uap = v.now === "uap", reg = has || uap, trade = v.kind === "trade";
    var move = "", until = "", eff = c;   // eff: the class whose non-tax benefits apply today

    if (has && c > now) {
      move = "up";
      if (chg) {
        until = Q.addMonths(chg, K.keep * 12);
        if (!Q.before(until, today)) { eff = now; hint.push("You moved up from " + NAME[now].toLowerCase() + ". You keep the non-tax benefits of that class until about " + Q.words(until) + ", three years from the change."); }
        else { until = ""; hint.push("The three years of keeping your old class’s non-tax benefits look to be over."); }
      } else { eff = now; hint.push("You are moving up from " + NAME[now].toLowerCase() + ". You keep that class’s non-tax benefits for three years from the change. Add its date to see until when."); }
    } else if (has && c < now) {
      move = "down"; eff = now;
      var d = chg || today, fy = +d.slice(0, 4) - (+d.slice(5, 7) < 4 ? 1 : 0), from = (fy + 1) + "-04-01";
      if (!Q.before(today, from)) eff = c;
      until = from;
      hint.push("You are now under both limits of the lower class. It counts from " + Q.words(from) + ", the 1 April after the change" + (chg ? "." : ", taking the change as this year."));
    }
    if (!reg) hint.push("Not on Udyam yet? Registration is online. The 2020 rules charge no fee and need no papers uploaded.");
    else hint.push("Update your Udyam record with your latest income tax and GST returns each year.");

    var mse = eff <= 1, ask = "Ask first", yes = "Yes", nope = "No", need = "After you register";
    var onlyKept = move === "up" && eff !== c && c > 1;
    var pay = !mse ? nope : trade ? ask : uap ? ask : !reg ? need : onlyKept ? ask : yes;
    var gov = !mse ? nope : trade || uap ? ask : !reg ? need : yes;
    var free = !mse ? nope : trade || uap ? ask : !reg ? need : yes;
    var psl = eff > 2 ? nope : reg ? yes : need;
    var rows = [
      ["Buyers must pay you within 45 days at most", pay],
      ["No security on a bank loan up to " + T.lakh(K.free), free],
      ["Counts towards a bank’s priority lending", psl],
      ["Share of central government buying", gov]
    ];
    if (trade) notes.push("Shops and traders can register on Udyam, but only for priority sector lending. The other benefits may not apply to you.");
    if (uap) notes.push("An Udyam Assist certificate is treated like Udyam registration for priority sector lending. Check before you count on it for anything else.");
    if (onlyKept && pay === ask) notes.push("It is not settled on this page whether the 45-day payment rule is one of the “non-tax benefits” you keep after moving up.");
    if (g.inv === false) notes.push("Investment was left blank, so it counts as zero.");
    if (g.to === false) notes.push("Turnover was left blank, so it counts as zero.");
    notes.push("Add up every unit that shares your PAN: they count as one business. Your Udyam certificate, not this page, is what banks and buyers go by.");

    var why = c === 3 ? (ci === 3 && ct === 3 ? "Both figures are" : ci === 3 ? "Your investment is" : "Your turnover is") + " above the medium limit."
      : ci === ct ? "Both your investment and your turnover fall in this class."
      : ci > ct ? "Your turnover alone would be " + NAME[ct].toLowerCase() + ", but your investment decides." : "Your investment alone would be " + NAME[ci].toLowerCase() + ", but your turnover decides.";
    var ri = c < 3 ? K.lim[c][0] - inv : 0, rt = c < 3 ? K.lim[c][1] - net : 0;
    var html = '<div class="tw"><table class="tt ud-t"><thead><tr><th>Benefit</th><th>For you</th></tr></thead><tbody>' +
      rows.map(function (r) { return "<tr><td>" + r[0] + "</td><td>" + r[1] + "</td></tr>"; }).join("") + "</tbody></table></div>";
    var R = [["Investment in machinery and equipment", inv], ["Turnover without exports", net], ["Class by investment", NAME[ci]], ["Class by turnover", NAME[ct]]];
    if (c < 3) R.push(["Room before the next class: investment", ri], ["Room before the next class: turnover", rt]);
    return {
      verdict: c < 3 ? "You are a <em>" + NAME[c].toLowerCase() + "</em> enterprise" : "You are <em>above the MSME limits</em>",
      sub: why, rows: R, html: html, hint: hint.join(" "), notes: notes,
      work: [["Turnover counted", M(to) + " − " + M(ex) + " exports", net]],
      next: pay === yes ? "<p><b>A buyer is late?</b> You can claim compound interest with monthly rests at three times the RBI’s bank rate. A business buyer may also lose the deduction for now: the " + a("msme-payment-tracker", "MSME payment tracker") + " shows how.</p>" : "",
      n: { cls: c, inv: ci, to: ct, net: net, move: move, until: until, roomInv: ri, roomTo: rt, pay: pay, gov: gov },
      text: (c < 3 ? NAME[c] + " enterprise. " : "Above the MSME limits. ") + why,
      csv: [["Item", "Result"]].concat(R, rows)
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc });
})();
