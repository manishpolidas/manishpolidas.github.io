/* Debentures, bonds or preference shares turned into shares (tools/convertible_cost.py): Income-tax Act, 2025, sections 70(1)(z), (zb), 73(1)
   Table Sl. No. 3 and 9, 2(101)(c), 76; Income-tax Rules, 2026, rule 6(2). Cost carried = cost x part converted; the new shares are shared
   over the lots by number held. Shares of another company: a taxed exchange at the value typed. Dates from TB.eq (eq-common.js). */
(function () {
  var T = TB.T, Q = TB.eq, M = T.money, SLUG = "convertible-to-shares-cost-calculator";
  var stop = function (m) { return { empty: true, emptySub: m, n: { st: -1 } }; };
  var num = function (x) { return (Math.round(x * 1000) / 1000).toLocaleString("en-IN", { maximumFractionDigits: 3 }); };
  var per = function (x) { return "₹" + x.toLocaleString("en-IN", { maximumFractionDigits: 2 }); };

  function calc(v) {
    var g = v._given || {}, pref = v.inst === "pref", got = pref ? "eq" : v.got || "eq", tx = v.same === "no", listed = v.lst !== "no", lots = [], notes = [], miss = 0, late = 0;
    var oldN = pref ? "preference shares" : "debentures", newN = got === "db" ? "debentures" : "shares", one = got === "db" ? "debenture" : "share";
    T.list(v, "lot").forEach(function (r) {
      if (!r.bd && !g["qn_" + r._i] && !g["am_" + r._i]) return;
      if (!Q.valid(r.bd) || !(r.qn > 0) || !g["am_" + r._i]) { miss++; return; }
      lots.push({ no: r._i, bd: r.bd, q: +r.qn, c: Math.max(0, +r.am || 0) });
    });
    if (!Q.valid(v.ad)) return stop("Enter the date of conversion.");
    if (!(v.sh > 0)) return stop("Enter how many new " + newN + " you got.");
    if (!lots.length) return stop("Enter what you held before: the date you got it, how many and what you paid.");
    lots = lots.filter(function (l) { if (Q.before(v.ad, l.bd)) { late++; return false; } return true; });
    if (!lots.length) return stop("Enter a lot you got on or before the conversion date.");
    if (g.pct && !(v.pct > 0 && v.pct <= 100)) return stop("Enter the part converted as a figure above 0 and up to 100.");
    if (tx && !(v.fv > 0)) return stop("Enter the value of one new " + one + " on the conversion date. This conversion is taxed, so that value is needed.");
    if (tx && Q.before(v.ad, Q.NEWRATES)) return stop("Enter a conversion date on or after 23 July 2024. This page does not cover the older rates on a taxed exchange.");
    var sd = Q.valid(v.sd) ? v.sd : Q.today(), sell = v.sp > 0, p = g.pct ? v.pct / 100 : 1;
    if (sell && Q.before(sd, v.ad)) return stop("Enter a sale date on or after the conversion date.");
    if (sell && Q.before(sd, Q.NEWRATES)) return stop("Enter a sale date on or after 23 July 2024. Today’s rates began that day.");
    lots.sort(function (a, b) { return Q.day(a.bd) - Q.day(b.bd) || a.no - b.no; });

    // Unlisted debentures never turn long-term (section 76); otherwise 12 months for a listed security, 24 for the rest.
    var never = got === "db" && !listed, months = listed ? 12 : 24, qty = Q.sum(lots.map(function (l) { return l.q; }));
    var n = { st: tx ? 0 : 1, cost: 0, kept: 0, gain: 0, glt: 0, gst: 0, plt: 0, pst: 0 };
    lots.forEach(function (l) {
      l.n = v.sh * l.q / qty; l.oc = l.c * p; l.nc = l.oc; l.from = l.bd;
      n.kept += l.c - l.oc;
      if (tx) {
        l.nc = l.n * v.fv; l.from = v.ad; l.gain = l.nc - l.oc;
        l.long = !(!pref && v.ols === "no") && Q.isLong(l.bd, v.ad, v.ols === "no" ? 24 : 12);
        n.gain += l.gain; n[l.long ? "glt" : "gst"] += l.gain;
      }
      l.per = l.nc / l.n; l.lf = never ? "" : Q.longFrom(l.from, months); n.cost += l.nc;
      if (sell) { l.pg = l.n * v.sp - l.nc; l.pl = !!l.lf && !Q.before(sd, l.lf); n[l.pl ? "plt" : "pst"] += l.pg; }
    });
    n.per = n.cost / v.sh; n.first = lots[0].lf;

    var verdict, sub;
    if (tx) {
      verdict = "This conversion is <em>taxed</em>: a " + (n.gain < 0 ? "loss" : "gain") + " of <em>" + M(Math.abs(n.gain)) + "</em>";
      sub = "The relief covers only a conversion into " + (pref ? "equity shares" : "shares or debentures") + " of the same company. Your new " + newN + " start afresh on " + Q.words(v.ad) + ".";
    } else {
      verdict = "The conversion is <em>not taxed</em>. Each new " + one + " cost you <em>" + per(n.per) + "</em>" + (lots.length > 1 ? " on average" : "");
      sub = "Your old cost moves to the new " + newN + ", and the time you held the " + oldN + " counts.";
    }
    var rows = [[tx ? "Cost of the new " + newN : "Cost moved to the new " + newN, n.cost]];
    if (p < 1) rows.push(["Cost left with the part not converted", n.kept]);
    if (tx) rows.push(["Long-term " + (n.glt < 0 ? "loss" : "gain") + " on the conversion", n.glt], ["Short-term " + (n.gst < 0 ? "loss" : "gain") + " on the conversion", n.gst]);
    if (lots.length === 1) rows.push(["Held from", Q.words(lots[0].from)], ["Long-term from", lots[0].lf ? Q.words(lots[0].lf) : "Never: slab rate"]);
    if (sell) {
      rows.push(["If you sell on " + Q.words(sd) + ": long-term " + (n.plt < 0 ? "loss" : "gain"), n.plt], ["Short-term " + (n.pst < 0 ? "loss" : "gain"), n.pst]);
      var A = got === "eq" && listed;
      if (n.plt > 0) notes.push("The long-term gain is taxed at " + Q.pc(A ? Q.SP.ltcg112a : Q.SP.ltcg112) + (A ? " on what is above " + Q.exL() + " a year, counting your other gains on listed shares and equity funds." : "."));
      if (n.pst > 0) notes.push("The short-term gain is taxed at " + (A ? Q.pc(Q.SP.stcg111a) + "." : "your slab rate."));
      if (A) notes.push("The rates for listed shares assume you sell on a stock exchange and pay securities transaction tax.");
    }

    var head = ["You got the old ones", "How many", "New " + newN, "Cost", "Cost a " + one, "Held from", "Long-term from"].concat(sell ? ["Gain if sold"] : []);
    var trs = lots.map(function (l) {
      return { cls: "", cells: [Q.words(l.bd), num(l.q), num(l.n), Math.round(l.nc), per(l.per), Q.words(l.from), l.lf ? Q.words(l.lf) : "Never: slab rate"].concat(sell ? [Math.round(l.pg)] : []) };
    });
    var work = [];
    lots.forEach(function (l) {
      var w = "Lot of " + Q.words(l.bd);
      if (lots.length > 1) work.push([w + ": new " + newN, num(+v.sh) + " × " + num(l.q) + " ÷ " + num(qty), num(l.n)]);
      if (p < 1) work.push([w + ": cost of the part converted", M(l.c) + " × " + num(p * 100) + "%", Math.round(l.oc)]);
      if (tx) work.push([w + ": " + (l.long ? "long-term" : "short-term") + (l.gain < 0 ? " loss" : " gain"), num(l.n) + " × " + per(+v.fv) + ", less cost " + M(l.oc), Math.round(l.gain)]);
      else work.push([w + ": cost of one " + one, M(l.oc) + " ÷ " + num(l.n), per(l.per)]);
    });

    if (miss) notes.push(miss + (miss === 1 ? " lot is" : " lots are") + " left out: each needs a date, a number and what you paid.");
    if (late) notes.push(late + (late === 1 ? " lot" : " lots") + " got after the conversion date " + (late === 1 ? "is" : "are") + " left out.");
    if (p < 1) notes.push("If the part not converted was paid back in cash, that is a redemption with its own gain or loss, against the cost left with it.");
    if (!pref) notes.push("Interest due up to the conversion is income of its own. If some shares were given for unpaid interest, leave them out here and ask how the company treated them.");
    if (never) notes.push("An unlisted debenture is always short-term when it is sold or paid back (section 76, old 50AA).");
    if (tx) notes.push("Taking the value on the conversion date as the cost of the new " + newN + " is the usual reading for an exchange. The Act has no line for this case.");
    if (tx && !pref) notes.push("Some foreign-currency bonds sold to non-residents may be converted into shares of any company without tax (section 70(1)(za)).");
    if (!tx && got === "eq" && listed && Q.before(lots[0].bd, Q.GF)) notes.push(Q.before(v.ad, Q.GF) ? "Listed shares got before 1 February 2018 can use the 31 January 2018 price as their cost (section 90(7)). This page uses what you paid; the share capital gains calculator takes that price."
      : "The 31 January 2018 price is not used, because the shares were allotted after 31 January 2018. The Act does not say how it works for shares converted later.");
    if (Q.before(v.ad, "2026-04-01")) notes.push("The conversion was before 1 April 2026, when the 2025 Act began. The earlier Act had the same relief in sections 47(x) and 47(xb) (now 70(1)(z) and (zb)).");
    if (!listed && got !== "db") notes.push("If you sell unlisted shares below their fair market value, that value can count as the price (section 79).");
    var next = ["Keep the allotment letter and your papers for the old " + oldN + " together. You need both to prove the cost and the date.", "Check that your demat statement shows this cost, and ask your broker to correct it if not."];
    if (tx) next.unshift("Report the gain or loss in your return for " + Q.taxYear(v.ad) + ".");
    if (sell && n.pst > 0) {
      var w = lots.filter(function (l) { return !l.pl && l.lf; });
      if (w.length) next.push("The next lot turns long-term on " + Q.words(w[0].lf) + ".");
    }
    return {
      verdict: verdict, sub: sub, rows: rows, work: work, notes: notes, n: n, table: { head: head, rows: trs },
      next: "<p><b>Next steps</b></p><ul><li>" + next.join("</li><li>") + "</li></ul>",
      text: T.strip(verdict) + ". " + sub,
      csv: [head].concat(lots.map(function (l) { return [l.bd, l.q, Math.round(l.n * 1000) / 1000, Math.round(l.nc * 100) / 100, Math.round(l.per * 100) / 100, l.from, l.lf || "Never"].concat(sell ? [Math.round(l.pg)] : []); }))
    };
  }
  TB.calc[SLUG] = calc;
  TB.tool({ calc: calc, render: function (r, v, ctx) {
    if (!ctx || !ctx.form) return;
    var on = [v.inst === "pref" ? "pref" : "deb", v.same === "no" ? "taxed" : ""];
    ctx.form.querySelectorAll(".cv-k").forEach(function (el) { el.hidden = on.indexOf(el.getAttribute("data-k")) < 0; });
  } });
})();
